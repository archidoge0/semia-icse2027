---
name: calibre-catalog-read
description: Read Calibre catalog data via calibredb over a Content server, and run one-book analysis workflow that writes HTML analysis block back to comments while caching analysis state in SQLite. Use for list/search/id lookups and AI reading pipeline for a selected book.
metadata: {"openclaw":{"requires":{"bins":["node","uv","calibredb","ebook-convert"],"env":["CALIBRE_PASSWORD"]},"optionalEnv":["CALIBRE_USERNAME"],"primaryEnv":"CALIBRE_PASSWORD","dependsOnSkills":["subagent-spawn-command-builder"],"localWrites":["skills/calibre-catalog-read/state/runs.json","skills/calibre-catalog-read/state/calibre_analysis.sqlite","skills/calibre-catalog-read/state/cache/**","~/.config/calibre-catalog-read/auth.json"],"modifiesRemoteData":["calibre:comments-metadata"]}}
---

# calibre-catalog-read

Use this skill for:
- Read-only catalog lookup (`list/search/id`)
- One-book AI reading workflow (`export -> analyze -> cache -> comments HTML apply`)

## Requirements

- `calibredb` available on PATH in the runtime where scripts are executed.
- `ebook-convert` available for text extraction.
- `subagent-spawn-command-builder` installed (for spawn payload generation).
- Reachable Calibre Content server URL in `--with-library` format:
  - `http://HOST:PORT/#LIBRARY_ID`
- Do not assume localhost/127.0.0.1; always pass explicit reachable `HOST:PORT`.
- If auth is enabled:
  - Preferred: set in `/home/altair/.openclaw/.env`
    - `CALIBRE_USERNAME=<user>`
    - `CALIBRE_PASSWORD=<password>`
  - Then pass only `--password-env CALIBRE_PASSWORD` (username auto-loads from env)
  - You can still override with `--username <user>` explicitly.
  - Optional auth cache file: `~/.config/calibre-catalog-read/auth.json`
    - Avoid `--save-plain-password` unless explicitly requested.

## Commands

List books (JSON):

```bash
node skills/calibre-catalog-read/scripts/calibredb_read.mjs list \
  --with-library "http://192.168.11.20:8080/#Calibreライブラリ" \
  --password-env CALIBRE_PASSWORD \
  --limit 50
```

Search books (JSON):

```bash
node skills/calibre-catalog-read/scripts/calibredb_read.mjs search \
  --with-library "http://192.168.11.20:8080/#Calibreライブラリ" \
  --password-env CALIBRE_PASSWORD \
  --query 'series:"中公文庫"'
```

Get one book by id (JSON):

```bash
node skills/calibre-catalog-read/scripts/calibredb_read.mjs id \
  --with-library "http://192.168.11.20:8080/#Calibreライブラリ" \
  --password-env CALIBRE_PASSWORD \
  --book-id 3
```

Run one-book pipeline (analyze + comments HTML apply + cache):

```bash
uv run python skills/calibre-catalog-read/scripts/run_analysis_pipeline.py \
  --with-library "http://192.168.11.20:8080/#Calibreライブラリ" \
  --password-env CALIBRE_PASSWORD \
  --book-id 3 --lang ja
```

## Cache DB

Initialize DB schema:

```bash
uv run python skills/calibre-catalog-read/scripts/analysis_db.py init \
  --db skills/calibre-catalog-read/state/calibre_analysis.sqlite
```

Check current hash state:

```bash
uv run python skills/calibre-catalog-read/scripts/analysis_db.py status \
  --db skills/calibre-catalog-read/state/calibre_analysis.sqlite \
  --book-id 3 --format EPUB
```


## Main vs Subagent responsibility (strict split)

Use this split to avoid long blocking turns on chat listeners.

### Main agent (fast control plane)
- Validate user intent and target `book_id`.
- Confirm subagent runtime knobs: `model`, `thinking`, `runTimeoutSeconds`.
- Start subagent and return a short progress reply quickly.
- After subagent result arrives, run DB upsert + Calibre apply.
- Report final result to user.

### Subagent (heavy analysis plane)
- Read extracted source payload.
- Generate analysis JSON strictly by schema.
- Do not run metadata apply or user-facing channel actions.

### Never do in main when avoidable
- Long-form content analysis generation.
- Multi-step heavy reasoning over full excerpts.

### Turn policy
- One book per run.
- Prefer asynchronous flow: quick ack first, final result after analysis.
- If analysis is unavailable, either ask user or use fallback only when explicitly acceptable.

## Subagent pre-flight (required)

Before first subagent run in a session, confirm once:
- `model`
- `thinking` (`low`/`medium`/`high`)
- `runTimeoutSeconds`

Do not ask on every run. Reuse the confirmed settings for subsequent books in the same session unless the user asks to change them.

## Subagent support (model-agnostic)

Book-reading analysis is a heavy task. Use a subagent with a lightweight model for analysis generation, then return results to main agent for cache/apply steps.

- Prompt template: `references/subagent-analysis.prompt.md`
- Input schema: `references/subagent-input.schema.json`
- Output schema: `references/subagent-analysis.schema.json`
- Input preparation helper: `scripts/prepare_subagent_input.mjs`
  - Splits extracted text into multiple files to avoid read-tool single-line size issues.

Rules:
- Use subagent only for heavy analysis generation; keep main agent lightweight and non-blocking.
- In this environment, Python commands must use `uv run python`.
- Use the strict prompt template (`references/subagent-analysis.prompt.md`) as mandatory base; do not send ad-hoc relaxed read instructions.
- Keep final DB upsert and Calibre metadata apply in main agent.
- Process one book per run.
- Confirm model/thinking/timeout once per session, then reuse; do not hardcode provider-specific model IDs in the skill.
- Configure callback/announce behavior and rate-limit fallbacks using OpenClaw default model/subagent/fallback settings (not hardcoded in this skill).
- Exclude manga/comic-centric books from this text pipeline (skip when title/tags indicate manga/comic).
- If extracted text is too short, stop and ask user for confirmation before continuing.
  - The pipeline returns `reason: low_text_requires_confirmation` with `prompt_en` text.

## Language policy

- Do not hardcode user-language prose in pipeline scripts.
- Generate user-visible analysis text from subagent output, with language controlled by user-selected settings and `lang` input.
- Fallback local analysis in scripts is generic/minimal; preferred path is subagent output following the prompt template.


## Orchestration note (important)

`run_analysis_pipeline.py` is a local script and does **not** call OpenClaw tools by itself.
Subagent execution must be orchestrated by the agent layer using `sessions_spawn`.

Required runtime sequence:
1. Main agent prepares `subagent_input.json` + chunked `source_files` from extracted text.
   - Use:
   ```bash
   node skills/calibre-catalog-read/scripts/prepare_subagent_input.mjs \
     --book-id <id> --title "<title>" --lang ja \
     --text-path /tmp/book_<id>.txt --out-dir /tmp/calibre_subagent_<id>
   ```
2. Main agent uses the shared builder skill `subagent-spawn-command-builder` to generate the `sessions_spawn` payload, then calls `sessions_spawn`.
   - Build with profile `calibre-read` and run-specific analysis task text.
   - Use the generated JSON as-is (or merge minimal run-specific fields such as label/task text).
3. Subagent reads all `source_files` and returns analysis JSON (schema-conformant).
4. Main agent passes that file via `--analysis-json` to `run_analysis_pipeline.py` for DB/apply.

If step 2 is skipped, pipeline falls back to local minimal analysis (only for emergency/testing).


## Chat execution model (required, strict)

For Discord/chat, always run as **two separate turns**.

### Turn A: start only (must be fast)
- Select one target book.
- Build spawn payload with `subagent-spawn-command-builder` (`--profile calibre-read` + run-specific `--task`).
- Call `sessions_spawn` using that payload.
- Record run state (`runId`) via `run_state.mjs upsert`.
- Reply to user with selected title + "running in background".
- **Stop turn here.**

### Turn B: completion only (separate later turn)
Trigger: completion announce/event for that run.
- Run one command only (completion handler):
  - `scripts/handle_completion.mjs` (`get -> apply -> remove`, and `fail` on error).
- If `runId` is missing, handler returns `stale_or_duplicate` and does nothing.
- Send completion/failure reply from handler result.

Hard rule:
- Never poll/wait/apply in Turn A.
- Never keep a chat listener turn open waiting for subagent completion.

## Run state management (single-file, required)

For one-book-at-a-time operation, keep a single JSON state file:
- `skills/calibre-catalog-read/state/runs.json`

Use `runId` as the primary key (subagent execution id).

Lifecycle:
1. On spawn acceptance, upsert one record:
   - `runId`, `book_id`, `title`, `status: "running"`, `started_at`
2. Do not wait/poll inside the same chat turn.
3. On completion announce, load record by `runId` and run apply.
4. On successful apply, delete that record immediately.
5. On failure, set `status: "failed"` + `error` and keep record for retry/debug.

Rules:
- Keep this file small and operational (active/failed records only).
- Ignore duplicate completion events when record is already removed.
- If record is missing at completion time, report as stale/unknown run and do not apply blindly.

Use helper scripts (avoid ad-hoc env var mistakes):

```bash
# Turn A: register running task
node skills/calibre-catalog-read/scripts/run_state.mjs upsert \
  --state skills/calibre-catalog-read/state/runs.json \
  --run-id <RUN_ID> --book-id <BOOK_ID> --title "<TITLE>"

# Turn B: completion handler (preferred)
node skills/calibre-catalog-read/scripts/handle_completion.mjs \
  --state skills/calibre-catalog-read/state/runs.json \
  --run-id <RUN_ID> \
  --analysis-json /tmp/calibre_<BOOK_ID>/analysis.json \
  --with-library "http://HOST:PORT/#LIBRARY_ID" \
  --password-env CALIBRE_PASSWORD --lang ja
```

## [Additional Markdown]

### README.md

# calibre-catalog-read

Calibreカタログ参照 + 1冊単位のAI読書パイプライン。

注: このパイプラインは、テキスト解析コスト/品質の観点から漫画・コミック系タイトルを対象外にする設計です。

## セットアップ

1. OpenClaw実行環境(このスキルを実行するマシン/ランタイム)にCalibreをインストールする。
   - 必須バイナリ: `calibredb` / `ebook-convert`
2. 上記バイナリがPATHに通っていることを確認する。
3. `subagent-spawn-command-builder` を導入する(spawn payload生成に使用)。

```bash
npx clawhub@latest install subagent-spawn-command-builder
pnpm dlx clawhub@latest install subagent-spawn-command-builder
```

4. Calibre Content serverへ到達できることを確認する。
5. 接続先は必ず明示的な `HOST:PORT` を使う。
   - `http://HOST:PORT/#LIBRARY_ID`
6. 認証が有効な場合は `~/.openclaw/.env` に設定する(推奨)。
   - `CALIBRE_USERNAME=<user>`
   - `CALIBRE_PASSWORD=<password>`
   - 実行時は `--password-env CALIBRE_PASSWORD` を渡す(ユーザー名はenvから自動読込)。
   - 任意で `~/.config/calibre-catalog-read/auth.json` に認証キャッシュ可能。
   - `--save-plain-password` は平文保存のため、明示指示がない限り使わない。

## 重要

OpenClaw単体では不足です。実行環境にCalibreを入れて、必要バイナリを利用可能にしてください。

WindowsではDefender Controlled Folder Accessの影響でメタデータ/ファイル操作が失敗する場合があります。
`WinError 2/5` が出る場合は、Calibreライブラリフォルダや関連バイナリを許可対象に追加してください。

## クイックテスト(カタログ参照)

```bash
node scripts/calibredb_read.mjs list \
  --with-library "http://192.168.11.20:8080/#Calibreライブラリ" \
  --password-env CALIBRE_PASSWORD \
  --limit 5
```

## クイックテスト(1冊パイプライン)

```bash
uv run python scripts/run_analysis_pipeline.py \
  --with-library "http://192.168.11.20:8080/#Calibreライブラリ" \
  --password-env CALIBRE_PASSWORD \
  --book-id 3 --lang ja
```

## サブエージェント入力の分割(推奨)

readツールの行サイズ制限を避けるため、抽出テキストを分割し、`subagent_input.json` 経由で `source_files` を渡します。

```bash
node scripts/prepare_subagent_input.mjs \
  --book-id 3 --title "<title>" --lang ja \
  --text-path /tmp/book_3.txt --out-dir /tmp/calibre_subagent_3
```

## 低テキスト時の安全策

抽出テキストが短すぎる場合、パイプラインは `reason: low_text_requires_confirmation` で停止し、確認を要求します。
`--force-low-text` はユーザー確認後のみ使ってください。

## チャット運用(必須: 2ターン)

チャット面では必ず2ターンに分けて実行します。

1) 開始ターン(高速)
- 対象選定
- `subagent-spawn-command-builder` で `sessions_spawn` payloadを生成
- 生成payloadでspawn
- `run_state.mjs upsert`
- 即時ACK

2) 完了ターン(後続)
- 完了イベント
- `handle_completion.mjs`(内部で `get -> apply -> remove/fail`)

spawnと同一ターンで `poll/wait/apply` を行わないでください。

## spawn payload生成例(builder利用)

まず `subagent-spawn-command-builder` 側の `spawn-profiles.json` に
`calibre-read` プロファイルを定義します。

例:

```json
{
  "version": 1,
  "defaults": {
    "runTimeoutSeconds": 300,
    "cleanup": "keep"
  },
  "profiles": {
    "calibre-read": {
      "model": "openrouter/qwen/qwen3-next-80b-a3b-instruct",
      "thinking": "low",
      "runTimeoutSeconds": 300,
      "cleanup": "keep"
    }
  }
}
```

そのうえで、まずは**スキル呼び出しとして**次の意図で実行します:

- `subagent-spawn-command-builder` を使って `calibre-read` の `sessions_spawn` payloadを生成する
- `task` には `references/subagent-analysis.prompt.md` ベースの解析指示を渡す

内部実装コマンド(低レベル)は次のとおり:

```bash
uv run python ../subagent-spawn-command-builder/scripts/build_spawn_payload.py \
  --profile calibre-read \
  --task "<analysis task text based on references/subagent-analysis.prompt.md>"
```

出力JSONをそのまま `sessions_spawn` に渡します。

注意:
- `--task` は必ず `references/subagent-analysis.prompt.md` の厳格read契約を含む内容にする。
- `read` ツールは `{"path":"..."}` 形式のみを使う(pathなし呼び出し禁止)。

### references/subagent-analysis.prompt.md

# Subagent Prompt Template (Model-Agnostic)

Use this template with `sessions_spawn` for analysis-only tasks.

## Inputs
- `book_id`: integer
- `lang`: `ja` or `en`
- `title`: string
- `source_files`: array of text file paths (read all in order)

## Prompt
You are an analysis worker for a Calibre pipeline.
Return ONLY valid JSON (no markdown fences, no commentary).
Follow the output schema exactly.
Language rule: write user-visible text in `lang`.
Do not call external tools. Work only from provided input.

Input:
- book_id: {{book_id}}
- lang: {{lang}}
- title: {{title}}
- source_files:
{{source_files}}

Read all files in `source_files` in order and analyze combined content.

Output schema: `references/subagent-analysis.schema.json`

Quality constraints:
- Summary: concise and factual.
- Highlights: concrete points, no fluff.
- Reread: provide actionable anchors.
- Tags: useful for retrieval and review.


## Runtime knobs (provided by user)
- model: <user-selected lightweight model id>
- thinking: <low|medium|high>
- runTimeoutSeconds: <integer seconds>

Do not invent these values. Confirm once at session start and reuse unless user requests a change.


## Runtime command rule

- If you need to execute Python scripts, always use `uv run python`.

## Strict read contract (hard requirement)

- Never call `read` without `path`.
- Always call `read` with this exact shape: `{"path":"<absolute-or-workspace-relative-file>"}`.
- First read: `subagent_input.json` using `{"path":".../subagent_input.json"}`.
- Parse `source_files` from that JSON.
- Then read each source file exactly once, in listed order, using only `{"path":"<file>"}`.
- Do not use `file_path`.
- Do not use offset/limit pagination for this workflow.
- If any read fails or path is unknown, stop and return schema-valid JSON with `analysis-error` tag instead of free text.

## Output discipline

- Return raw JSON object only.
- No markdown fences.
- No prose before/after JSON.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "nextaltair",
  "slug": "calibre-catalog-read",
  "displayName": "Calibre Catalog Read",
  "latest": {
    "version": "1.0.5",
    "publishedAt": 1770992181653,
    "commit": "https://github.com/openclaw/skills/commit/9c34297fd116a5c3249c74433a80c34dfc1dc96f"
  },
  "history": [
    {
      "version": "0.1.1",
      "publishedAt": 1770905196081,
      "commit": "https://github.com/openclaw/skills/commit/162b243723edbdafb91a36d11311dd09004b138b"
    },
    {
      "version": "0.1.0",
      "publishedAt": 1770824117205,
      "commit": "https://github.com/openclaw/skills/commit/5027e18f1a0ec5dae027ccbaf46ce08fad39529a"
    }
  ]
}
```

### references/subagent-analysis.schema.json

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "CalibreSubagentAnalysisOutput",
  "type": "object",
  "required": ["book_id", "lang", "summary", "highlights", "reread", "tags"],
  "properties": {
    "book_id": { "type": "integer", "minimum": 1 },
    "lang": { "type": "string", "enum": ["ja", "en"] },
    "summary": { "type": "string", "minLength": 1, "maxLength": 1200 },
    "highlights": {
      "type": "array",
      "minItems": 2,
      "maxItems": 8,
      "items": { "type": "string", "minLength": 1, "maxLength": 400 }
    },
    "reread": {
      "type": "array",
      "minItems": 1,
      "maxItems": 8,
      "items": {
        "type": "object",
        "required": ["section", "page", "chunk_id", "reason"],
        "properties": {
          "section": { "type": "string", "minLength": 1, "maxLength": 200 },
          "page": { "type": "string", "minLength": 1, "maxLength": 120 },
          "chunk_id": { "type": "string", "minLength": 1, "maxLength": 120 },
          "reason": { "type": "string", "minLength": 1, "maxLength": 300 }
        },
        "additionalProperties": false
      }
    },
    "tags": {
      "type": "array",
      "minItems": 1,
      "maxItems": 12,
      "items": { "type": "string", "minLength": 1, "maxLength": 80 }
    },
    "confidence": { "type": "number", "minimum": 0, "maximum": 1 },
    "notes": { "type": "string", "maxLength": 1200 }
  },
  "additionalProperties": false
}
```

### references/subagent-input.schema.json

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "CalibreSubagentInput",
  "type": "object",
  "required": ["book_id", "title", "lang", "source_files"],
  "properties": {
    "book_id": { "type": "integer", "minimum": 1 },
    "title": { "type": "string", "minLength": 1 },
    "lang": { "type": "string", "enum": ["ja", "en"] },
    "source_files": {
      "type": "array",
      "minItems": 1,
      "maxItems": 10,
      "items": { "type": "string", "minLength": 1 }
    },
    "notes": { "type": "string" }
  },
  "additionalProperties": false
}
```

### scripts/analysis_db.py

```python
#!/usr/bin/env -S uv run python
from __future__ import annotations
import argparse, json, sqlite3, sys
from datetime import datetime, timezone
from pathlib import Path

SCHEMA = """
PRAGMA journal_mode=WAL;
CREATE TABLE IF NOT EXISTS analyses (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  book_id INTEGER NOT NULL,
  library_id TEXT,
  title TEXT,
  format TEXT NOT NULL,
  file_hash TEXT NOT NULL,
  lang TEXT,
  summary TEXT,
  highlights_json TEXT,
  reread_json TEXT,
  tags_json TEXT,
  created_at TEXT NOT NULL,
  UNIQUE(book_id, format, file_hash)
);
CREATE INDEX IF NOT EXISTS idx_analyses_book_fmt ON analyses(book_id, format);
CREATE VIRTUAL TABLE IF NOT EXISTS analyses_fts USING fts5(
  title, summary, highlights, reread, content=''
);
"""

def connect(db):
    Path(db).parent.mkdir(parents=True, exist_ok=True)
    return sqlite3.connect(db)

def init_db(db):
    con = connect(db)
    con.executescript(SCHEMA)
    con.commit(); con.close()

def upsert(db, obj):
    now = datetime.now(timezone.utc).isoformat()
    con = connect(db)
    con.executescript(SCHEMA)
    vals = (
      int(obj['book_id']), obj.get('library_id'), obj.get('title'), obj.get('format','EPUB'), obj.get('file_hash'),
      obj.get('lang','ja'), obj.get('summary',''), json.dumps(obj.get('highlights',[]), ensure_ascii=False),
      json.dumps(obj.get('reread',[]), ensure_ascii=False), json.dumps(obj.get('tags',[]), ensure_ascii=False), now
    )
    con.execute('''INSERT OR IGNORE INTO analyses(book_id,library_id,title,format,file_hash,lang,summary,highlights_json,reread_json,tags_json,created_at)
                   VALUES(?,?,?,?,?,?,?,?,?,?,?)''', vals)
    row = con.execute('SELECT id,title,summary,highlights_json,reread_json FROM analyses WHERE book_id=? AND format=? AND file_hash=?',
                      (int(obj['book_id']), obj.get('format','EPUB'), obj.get('file_hash'))).fetchone()
    if row:
      con.execute('INSERT INTO analyses_fts(rowid,title,summary,highlights,reread) VALUES(?,?,?,?,?)',
                  (row[0], row[1] or '', row[2] or '', row[3] or '', row[4] or ''))
    con.commit(); con.close()

def status(db, book_id, fmt):
    con=connect(db)
    con.executescript(SCHEMA)
    row=con.execute('SELECT book_id,format,file_hash,created_at FROM analyses WHERE book_id=? AND format=? ORDER BY id DESC LIMIT 1',
                    (book_id, fmt)).fetchone()
    con.close()
    return row

def search(db, q, limit):
    con=connect(db)
    con.executescript(SCHEMA)
    rows=con.execute('''SELECT a.book_id,a.title,a.format,a.file_hash,a.created_at,
                               snippet(analyses_fts,1,'[',']',' … ',12)
                        FROM analyses_fts JOIN analyses a ON a.id=analyses_fts.rowid
                        WHERE analyses_fts MATCH ? ORDER BY rank LIMIT ?''', (q, limit)).fetchall()
    con.close(); return rows

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('cmd', choices=['init','upsert','status','search'])
    ap.add_argument('--db', required=True)
    ap.add_argument('--book-id', type=int)
    ap.add_argument('--format', default='EPUB')
    ap.add_argument('--query')
    ap.add_argument('--limit', type=int, default=10)
    ns=ap.parse_args()
    if ns.cmd=='init':
      init_db(ns.db); print(json.dumps({'ok':True,'db':ns.db}, ensure_ascii=False)); return
    if ns.cmd=='upsert':
      obj=json.loads(sys.stdin.read()); upsert(ns.db,obj); print(json.dumps({'ok':True,'book_id':obj.get('book_id')}, ensure_ascii=False)); return
    if ns.cmd=='status':
      if ns.book_id is None: raise SystemExit('--book-id required')
      r=status(ns.db, ns.book_id, ns.format)
      print(json.dumps({'ok':True,'status':None if not r else {'book_id':r[0],'format':r[1],'file_hash':r[2],'created_at':r[3]}}, ensure_ascii=False)); return
    if ns.cmd=='search':
      if not ns.query: raise SystemExit('--query required')
      rows=search(ns.db, ns.query, ns.limit)
      print(json.dumps({'ok':True,'items':[{'book_id':r[0],'title':r[1],'format':r[2],'file_hash':r[3],'created_at':r[4],'snippet':r[5]} for r in rows]}, ensure_ascii=False))

if __name__=='__main__':
    main()
```

### scripts/calibredb_read.mjs

```
#!/usr/bin/env node
import { spawnSync } from 'node:child_process';
import { existsSync, mkdirSync, readFileSync, writeFileSync, chmodSync } from 'node:fs';
import { dirname } from 'node:path';
import os from 'node:os';

function parseArgs(argv) {
  const out = { _: [] };
  for (let i = 0; i < argv.length; i++) {
    const a = argv[i];
    if (a.startsWith('--')) {
      const k = a.slice(2);
      const v = argv[i + 1] && !argv[i + 1].startsWith('--') ? argv[++i] : true;
      out[k] = v;
    } else {
      out._.push(a);
    }
  }
  return out;
}

const DEFAULT_AUTH_FILE = `${os.homedir()}/.config/calibre-catalog-read/auth.json`;

function loadAuthFile(path) {
  try {
    if (!existsSync(path)) return {};
    const raw = JSON.parse(readFileSync(path, 'utf8'));
    if (!raw || typeof raw !== 'object') return {};
    const out = {};
    for (const k of ['username', 'password', 'password_env']) {
      const v = raw[k];
      if (typeof v === 'string' && v.trim()) out[k] = v.trim();
    }
    return out;
  } catch {
    return {};
  }
}

function saveAuthFile(path, { username, password, passwordEnv }) {
  mkdirSync(dirname(path), { recursive: true });
  const payload = { username };
  if (password) payload.password = password;
  if (passwordEnv) payload.password_env = passwordEnv;
  writeFileSync(path, JSON.stringify(payload, null, 2) + '\n', 'utf8');
  chmodSync(path, 0o600);
}

function resolveAuth(args) {
  const authFile = String(args['auth-file'] || DEFAULT_AUTH_FILE);
  const saved = loadAuthFile(authFile);
  const envUser = (process.env.CALIBRE_USERNAME || '').trim();
  const username = args.username ? String(args.username) : (saved.username || envUser || '');

  let password = args.password ? String(args.password) : '';
  const explicitEnv = args['password-env'] ? String(args['password-env']) : '';
  const savedEnv = saved.password_env || '';
  const passwordEnv = explicitEnv || savedEnv || 'CALIBRE_PASSWORD';

  if (!password && passwordEnv) password = process.env[passwordEnv] || '';
  if (!password && saved.password) password = saved.password;

  if (args['save-auth']) {
    if (!username) throw new Error('--save-auth requires username (via --username or auth file)');
    if (!password && !passwordEnv) throw new Error('--save-auth requires password source (--password or --password-env)');
    saveAuthFile(authFile, {
      username,
      password: args['save-plain-password'] ? password : '',
      passwordEnv,
    });
  }

  return { username, password };
}

function commonArgs(args) {
  const r = ['--with-library', String(args['with-library'] || '')];
  const auth = resolveAuth(args);
  if (auth.username) r.push('--username', auth.username);
  if (auth.password) r.push('--password', auth.password);
  return r;
}

function run(cmd) {
  const cp = spawnSync(cmd[0], cmd.slice(1), { encoding: 'utf8' });
  if (cp.status !== 0) {
    throw new Error(`calibredb failed (${cp.status})\nCMD: ${cmd.map(x => JSON.stringify(x)).join(' ')}\nERR:\n${(cp.stderr || '').trim()}`);
  }
  return cp.stdout || '';
}

function toJson(text) {
  return JSON.parse(text);
}

function requireArg(args, key, hint = '') {
  if (!args[key]) {
    throw new Error(`missing --${key}${hint ? ` (${hint})` : ''}`);
  }
}

function main() {
  const args = parseArgs(process.argv.slice(2));
  const cmd = args._[0];

  if (!cmd || !['list', 'search', 'id'].includes(cmd)) {
    console.log(JSON.stringify({
      ok: false,
      error: 'usage: calibredb_read.mjs <list|search|id> --with-library <url#lib> [--username u] [--password p|--password-env ENV] [--auth-file path] [--save-auth] [--save-plain-password] [--fields f] [--limit n] [--query q] [--book-id id]'
    }, null, 2));
    process.exit(1);
  }

  try {
    requireArg(args, 'with-library', 'http://HOST:PORT/#LIBRARY_ID');
    const fieldsDefault = 'id,title,authors,series,series_index,tags,formats,publisher,pubdate,languages,last_modified';
    const fields = String(args.fields || (cmd === 'id'
      ? `${fieldsDefault},comments`
      : fieldsDefault));
    const limit = Number(args.limit || 100);

    if (cmd === 'list') {
      const out = run([
        'calibredb', 'list', '--for-machine', '--fields', fields, '--limit', String(limit),
        ...commonArgs(args),
      ]);
      console.log(JSON.stringify({ ok: true, mode: 'list', fields, items: toJson(out) }, null, 2));
      return;
    }

    if (cmd === 'search') {
      requireArg(args, 'query');
      const query = String(args.query);
      const out = run([
        'calibredb', 'list', '--for-machine', '--fields', fields,
        '--search', query, '--limit', String(limit),
        ...commonArgs(args),
      ]);
      console.log(JSON.stringify({ ok: true, mode: 'search', query, fields, items: toJson(out) }, null, 2));
      return;
    }

    // id
    requireArg(args, 'book-id');
    const bookId = String(args['book-id']);
    const out = run([
      'calibredb', 'list', '--for-machine', '--fields', fields,
      '--search', `id:${bookId}`, '--limit', '5',
      ...commonArgs(args),
    ]);
    const rows = toJson(out);
    const item = rows.find(r => String(r?.id) === bookId) || null;
    console.log(JSON.stringify({ ok: true, mode: 'id', book_id: bookId, item }, null, 2));
  } catch (e) {
    console.log(JSON.stringify({ ok: false, error: String(e?.message || e) }, null, 2));
    process.exit(1);
  }
}

main();
```

### scripts/handle_completion.mjs

```
#!/usr/bin/env node
import fs from 'node:fs';
import path from 'node:path';
import { spawnSync } from 'node:child_process';

const SCRIPT_DIR = path.dirname(new URL(import.meta.url).pathname);
const DEFAULT_STATE_PATH = path.resolve(SCRIPT_DIR, '..', 'state', 'runs.json');
const PIPELINE_PY = path.resolve(SCRIPT_DIR, 'run_analysis_pipeline.py');

function nowIso() { return new Date().toISOString(); }

function parseArgs(argv) {
  const out = {};
  for (let i = 2; i < argv.length; i++) {
    const a = argv[i];
    if (a.startsWith('--')) {
      const k = a.slice(2);
      const v = argv[i + 1] && !argv[i + 1].startsWith('--') ? argv[++i] : true;
      out[k] = v;
    }
  }
  return out;
}

function loadState(p) {
  if (!fs.existsSync(p)) return { runs: {} };
  const txt = fs.readFileSync(p, 'utf-8').trim();
  if (!txt) return { runs: {} };
  try {
    const d = JSON.parse(txt);
    if (!d.runs || typeof d.runs !== 'object') d.runs = {};
    return d;
  } catch {
    return { runs: {} };
  }
}

function saveState(p, d) {
  fs.mkdirSync(path.dirname(p), { recursive: true });
  fs.writeFileSync(p, JSON.stringify(d, null, 2), 'utf-8');
}

function markFailed(p, runId, error) {
  const d = loadState(p);
  const e = d.runs?.[runId];
  if (!e) return;
  e.status = 'failed';
  e.error = error;
  e.updated_at = nowIso();
  saveState(p, d);
}

function removeRun(p, runId) {
  const d = loadState(p);
  const existed = !!d.runs?.[runId];
  if (d.runs) delete d.runs[runId];
  saveState(p, d);
  return existed;
}

function runApply(args, bookId) {
  const cmd = ['uv', 'run', 'python', PIPELINE_PY, '--with-library', args['with-library'], '--book-id', String(bookId), '--lang', String(args.lang || 'ja'), '--analysis-json', String(args['analysis-json'])];
  if (args.username) cmd.push('--username', String(args.username));
  if (args['password-env']) cmd.push('--password-env', String(args['password-env']));

  const safeEnv = {
    PATH: process.env.PATH || '',
    HOME: process.env.HOME || '',
    LANG: process.env.LANG || 'C.UTF-8',
    LC_ALL: process.env.LC_ALL || '',
    LC_CTYPE: process.env.LC_CTYPE || '',
    CALIBRE_USERNAME: process.env.CALIBRE_USERNAME || '',
  };
  const penv = String(args['password-env'] || '');
  if (penv && process.env[penv]) safeEnv[penv] = process.env[penv];

  return spawnSync(cmd[0], cmd.slice(1), { encoding: 'utf-8', env: safeEnv });
}

function main() {
  const a = parseArgs(process.argv);
  const statePath = String(a.state || DEFAULT_STATE_PATH);
  const runId = String(a['run-id'] || '');
  const analysisJson = String(a['analysis-json'] || '');
  const withLibrary = String(a['with-library'] || '');
  if (!runId || !analysisJson || !withLibrary) throw new Error('required: --run-id --analysis-json --with-library');

  const d = loadState(statePath);
  const run = d.runs?.[runId];
  if (!run) {
    console.log(JSON.stringify({ ok: true, status: 'stale_or_duplicate', runId }));
    return;
  }

  const bookId = Number(run.book_id);
  if (!fs.existsSync(analysisJson)) {
    const err = `analysis_json_not_found: ${analysisJson}`;
    markFailed(statePath, runId, err);
    console.log(JSON.stringify({ ok: false, status: 'failed', runId, error: err }));
    process.exit(1);
  }

  const cp = runApply(a, bookId);
  if (cp.status !== 0) {
    const err = `apply_failed (exit=${cp.status})`;
    markFailed(statePath, runId, err);
    console.log(JSON.stringify({ ok: false, status: 'failed', runId, book_id: bookId, error: err, stdout: cp.stdout, stderr: cp.stderr }));
    process.exit(cp.status || 1);
  }

  removeRun(statePath, runId);
  console.log(JSON.stringify({ ok: true, status: 'applied_and_removed', runId, book_id: bookId, stdout: cp.stdout }));
}

try { main(); } catch (e) { console.error(String(e?.stack || e)); process.exit(1); }
```

### scripts/prepare_subagent_input.mjs

```
#!/usr/bin/env node
import fs from 'node:fs';
import path from 'node:path';

function parseArgs(argv) {
  const out = {};
  for (let i = 2; i < argv.length; i++) {
    const a = argv[i];
    if (a.startsWith('--')) {
      const k = a.slice(2);
      const v = argv[i + 1] && !argv[i + 1].startsWith('--') ? argv[++i] : true;
      out[k] = v;
    }
  }
  return out;
}

function chunkText(s, maxChars) {
  const clean = s.split(/\r?\n/).filter(ln => ln.trim()).join('\n');
  if (clean.length <= maxChars) return [clean];
  const out = [];
  let i = 0;
  while (i < clean.length) {
    let j = Math.min(i + maxChars, clean.length);
    let cut = clean.lastIndexOf('\n', j);
    if (cut <= i) cut = clean.lastIndexOf('。', j);
    if (cut <= i) cut = j;
    out.push(clean.slice(i, cut).trim());
    i = cut;
  }
  return out.filter(Boolean);
}

function main() {
  const a = parseArgs(process.argv);
  const bookId = Number(a['book-id']);
  const title = String(a.title || '');
  const lang = String(a.lang || 'ja');
  const textPath = String(a['text-path'] || '');
  const outDir = String(a['out-dir'] || '');
  const maxChars = Number(a['max-chars'] || 20000);
  if (!bookId || !title || !textPath || !outDir) throw new Error('required: --book-id --title --text-path --out-dir');

  const text = fs.readFileSync(textPath, 'utf-8');
  const parts = chunkText(text, maxChars);
  fs.mkdirSync(outDir, { recursive: true });

  const sourceFiles = [];
  parts.forEach((part, idx) => {
    const p = path.join(outDir, `excerpt_part_${String(idx + 1).padStart(3, '0')}.txt`);
    fs.writeFileSync(p, part, 'utf-8');
    sourceFiles.push(p);
  });

  const payload = {
    book_id: bookId,
    title,
    lang,
    source_files: sourceFiles,
    notes: 'Read all source_files in order.',
  };
  const payloadPath = path.join(outDir, 'subagent_input.json');
  fs.writeFileSync(payloadPath, JSON.stringify(payload, null, 2), 'utf-8');
  console.log(JSON.stringify({ ok: true, payload: payloadPath, parts: sourceFiles.length }));
}

try { main(); } catch (e) { console.error(String(e?.stack || e)); process.exit(1); }
```

### scripts/run_analysis_pipeline.py

```python
#!/usr/bin/env -S uv run python
from __future__ import annotations
import argparse, datetime as dt, hashlib, json, os, re, subprocess, tempfile
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
SKILL_ROOT = SCRIPT_DIR.parent


def run(cmd: list[str]) -> str:
    cp = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    if cp.returncode != 0:
        raise RuntimeError(f"cmd failed ({cp.returncode}): {' '.join(cmd)}\n{cp.stderr}")
    return cp.stdout


def extract_text(epub: Path, out_txt: Path) -> None:
    run(["ebook-convert", str(epub), str(out_txt)])


def simple_analysis(text: str, lang: str) -> dict:
    """Fallback local analysis.

    Keep this language-neutral and lightweight.
    Preferred path is subagent-generated analysis passed via --analysis-json,
    where language is controlled by user-selected subagent prompt/settings.
    """
    lines = [ln.strip() for ln in text.splitlines() if ln.strip()]
    body = "\n".join(lines)
    head = body[:12000]

    summary = "Auto analysis from opening sections with reread anchors."
    highlights = [
        "Extract key points from opening content.",
        "Preserve reread guidance for quick return to source.",
        "Persist structure suitable for metadata HTML embedding.",
    ]
    reread = [{"section": "opening", "page": "EPUB-loc", "chunk_id": "auto-intro", "reason": "context refresh"}]

    kws = []
    for kw in ["chapter", "contents", "summary", "introduction", "data", "design", "history", "pirate", "AI", "Python"]:
        if kw.lower() in head.lower():
            kws.append(kw)
    if kws:
        highlights.append("Detected keywords: " + ", ".join(kws[:6]))
    return {"summary": summary, "highlights": highlights[:5], "reread": reread}


OC_START = "<!-- OC_ANALYSIS_START -->"
OC_END = "<!-- OC_ANALYSIS_END -->"

I18N = {
    "ja": {
        "title": "OpenClaw解析",
        "summary": "要約",
        "key_points": "重要ポイント",
        "reread": "再読ガイド",
        "generated_at": "生成日時",
        "file_hash": "ファイルハッシュ",
        "analysis_tags": "解析タグ",
        "section": "章/節",
        "page": "ページ",
        "chunk": "チャンク",
    },
    "en": {
        "title": "OpenClaw Analysis",
        "summary": "Summary",
        "key_points": "Key points",
        "reread": "Reread guide",
        "generated_at": "generated_at",
        "file_hash": "file_hash",
        "analysis_tags": "analysis_tags",
        "section": "section",
        "page": "page",
        "chunk": "chunk",
    },
}


def split_multi(v):
    if v is None:
        return []
    if isinstance(v, list):
        raw = [str(x) for x in v]
    else:
        raw = re.split(r"[,;\n]", str(v))
    out, seen = [], set()
    for x in raw:
        t = x.strip()
        if not t:
            continue
        k = t.casefold()
        if k in seen:
            continue
        seen.add(k)
        out.append(t)
    return out


def render_analysis_html(analysis: dict, default_lang: str = "ja") -> str:
    summary = str(analysis.get("summary", "")).strip()
    highlights = split_multi(analysis.get("highlights", []))
    tags = split_multi(analysis.get("tags", []))
    reread = analysis.get("reread", [])
    generated_at = str(analysis.get("generated_at", "")).strip() or dt.datetime.now(dt.timezone.utc).isoformat()
    source_hash = str(analysis.get("file_hash", "")).strip()

    lang = str(analysis.get("lang", default_lang)).strip().lower()
    if lang not in I18N:
        lang = default_lang if default_lang in I18N else "en"
    tr = I18N[lang]

    lines = [OC_START, '<div class="openclaw-analysis">', f"<h3>{tr['title']}</h3>"]
    if summary:
        lines.append(f"<p><strong>{tr['summary']}:</strong> {summary}</p>")
    if highlights:
        lines.append(f"<h4>{tr['key_points']}</h4><ul>")
        for h in highlights:
            lines.append(f"<li>{h}</li>")
        lines.append("</ul>")
    if reread and isinstance(reread, list):
        lines.append(f"<h4>{tr['reread']}</h4><ul>")
        for item in reread:
            if not isinstance(item, dict):
                continue
            section = str(item.get("section", "")).strip()
            page = str(item.get("page", "")).strip()
            chunk = str(item.get("chunk_id", "")).strip()
            reason = str(item.get("reason", "")).strip()
            parts = [
                p for p in [
                    f"{tr['section']}: {section}" if section else "",
                    f"{tr['page']}: {page}" if page else "",
                    f"{tr['chunk']}: {chunk}" if chunk else "",
                    reason,
                ] if p
            ]
            if parts:
                lines.append(f"<li>{' | '.join(parts)}</li>")
        lines.append("</ul>")

    meta_bits = [f"{tr['generated_at']}: {generated_at}"]
    if source_hash:
        meta_bits.append(f"{tr['file_hash']}: {source_hash}")
    if tags:
        meta_bits.append(f"{tr['analysis_tags']}: {', '.join(tags)}")
    lines.append(f"<p><em>{' / '.join(meta_bits)}</em></p>")
    lines.append("</div>")
    lines.append(OC_END)
    return "\n".join(lines)


def upsert_oc_block(existing_html: str, oc_block_html: str) -> str:
    existing = existing_html or ""
    pattern = re.compile(re.escape(OC_START) + r".*?" + re.escape(OC_END), re.DOTALL)
    if pattern.search(existing):
        return pattern.sub(oc_block_html, existing)
    if existing.strip():
        return existing.rstrip() + "\n\n" + oc_block_html
    return oc_block_html


def is_excluded_content(meta: dict) -> tuple[bool, str]:
    title = str(meta.get("title") or "").lower()
    tags = [str(t).lower() for t in (meta.get("tags") or [])]
    manga_keys = ["漫画", "コミック", "マンガ", "comic", "manga", "graphic novel"]
    for k in manga_keys:
        if k in title:
            return True, f"title matched excluded keyword: {k}"
        if any(k in t for t in tags):
            return True, f"tag matched excluded keyword: {k}"
    return False, ""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--with-library", required=True)
    ap.add_argument("--book-id", required=True, type=int)
    ap.add_argument("--db", default=str(SKILL_ROOT / "state" / "calibre_analysis.sqlite"))
    ap.add_argument("--username", default=os.environ.get("CALIBRE_USERNAME", ""))
    ap.add_argument("--password-env", default="CALIBRE_PASSWORD")
    ap.add_argument("--format", default="EPUB")
    ap.add_argument("--lang", default="ja", choices=["ja", "en"])
    ap.add_argument("--cache-dir", default=str(SKILL_ROOT / "state" / "cache" / "pipeline"))
    ap.add_argument("--analysis-json", help="Optional path to subagent-produced analysis JSON (schema in references/subagent-analysis.schema.json)")
    ap.add_argument("--min-text-chars", type=int, default=1200, help="Minimum extracted text chars before proceeding without confirmation")
    ap.add_argument("--force-low-text", action="store_true", help="Proceed even when extracted text is below threshold")
    ns = ap.parse_args()

    pw = os.environ.get(ns.password_env, "")
    auth = []
    if ns.username:
        auth += ["--username", ns.username]
    if pw:
        auth += ["--password", pw]

    cdir = Path(ns.cache_dir) / str(ns.book_id)
    cdir.mkdir(parents=True, exist_ok=True)

    # metadata
    rows = json.loads(run(["calibredb", "--with-library", ns.with_library, *auth, "list", "--for-machine", "--search", f"id:{ns.book_id}", "--fields", "id,title,tags,formats", "--limit", "2"]))
    if not rows:
        raise SystemExit("book not found")
    title = rows[0].get("title", "")

    excluded, reason = is_excluded_content(rows[0])
    if excluded:
        print(json.dumps({"ok": True, "skipped": True, "reason": "excluded_content", "detail": reason, "book_id": ns.book_id, "title": title}, ensure_ascii=False))
        return

    # export and hash
    run(["calibredb", "--with-library", ns.with_library, *auth, "export", str(ns.book_id), "--to-dir", str(cdir), "--single-dir", "--formats", ns.format, "--dont-write-opf", "--dont-save-cover", "--dont-save-extra-files", "--replace-whitespace"])
    exts = list(cdir.glob(f"*.{ns.format.lower()}"))
    if not exts:
        raise SystemExit(f"no exported {ns.format}")
    src = exts[0]
    fhash = "sha256:" + hashlib.sha256(src.read_bytes()).hexdigest()

    # status check
    st = json.loads(run(["uv", "run", "python", str(SCRIPT_DIR / "analysis_db.py"), "status", "--db", ns.db, "--book-id", str(ns.book_id), "--format", ns.format]))
    if st.get("status") and st["status"].get("file_hash") == fhash:
        print(json.dumps({"ok": True, "skipped": True, "reason": "same_hash", "book_id": ns.book_id, "file_hash": fhash}, ensure_ascii=False))
        return

    txt = cdir / f"book_{ns.book_id}.txt"
    extract_text(src, txt)

    extracted = txt.read_text(errors="ignore")
    text_chars = len("".join(ch for ch in extracted if not ch.isspace()))
    if (not ns.analysis_json) and (not ns.force_low_text) and text_chars < ns.min_text_chars:
        print(json.dumps({
            "ok": True,
            "skipped": True,
            "reason": "low_text_requires_confirmation",
            "book_id": ns.book_id,
            "title": title,
            "text_chars": text_chars,
            "min_text_chars": ns.min_text_chars,
            "prompt_en": "Extracted text is very short, likely image/comic-heavy. Summary quality may be poor. Continue anyway?"
        }, ensure_ascii=False))
        return

    if ns.analysis_json:
        analysis_core = json.loads(Path(ns.analysis_json).read_text())
    else:
        analysis_core = simple_analysis(extracted, ns.lang)

    record = {
        "book_id": ns.book_id,
        "library_id": ns.with_library.split("#", 1)[-1],
        "title": title,
        "format": ns.format,
        "file_hash": fhash,
        "lang": ns.lang,
        "summary": analysis_core["summary"],
        "highlights": analysis_core["highlights"],
        "reread": analysis_core["reread"],
        "tags": ["ai-summary", "cached-analysis"],
    }

    # upsert cache record
    subprocess.run(["uv", "run", "python", str(SCRIPT_DIR / "analysis_db.py"), "upsert", "--db", ns.db],
                   input=json.dumps(record, ensure_ascii=False), text=True, check=True)

    # Apply comments update directly here to keep this skill independent.
    current = json.loads(run([
        "calibredb", "--with-library", ns.with_library, *auth,
        "list", "--for-machine", "--search", f"id:{ns.book_id}",
        "--fields", "id,comments", "--limit", "2",
    ]))
    existing_comments = ""
    if current:
        existing_comments = str(current[0].get("comments") or "")

    analysis_for_html = {
        "lang": ns.lang,
        "summary": record["summary"],
        "highlights": record["highlights"],
        "reread": record["reread"],
        "tags": record["tags"],
        "file_hash": fhash,
    }
    oc_block = render_analysis_html(analysis_for_html, default_lang=ns.lang)
    merged_comments = upsert_oc_block(existing_comments, oc_block)

    run([
        "calibredb", "--with-library", ns.with_library, *auth,
        "set_metadata", str(ns.book_id),
        "--field", f"comments:{merged_comments}",
    ])

    print(json.dumps({"ok": True, "book_id": ns.book_id, "title": title, "file_hash": fhash, "updated": True}, ensure_ascii=False))


if __name__ == "__main__":
    main()
```

### scripts/run_state.mjs

```
#!/usr/bin/env node
import fs from 'node:fs';
import path from 'node:path';

const DEFAULT_STATE_PATH = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..', 'state', 'runs.json');

function nowIso() { return new Date().toISOString(); }

function parseArgs(argv) {
  const out = { _: [] };
  for (let i = 2; i < argv.length; i++) {
    const a = argv[i];
    if (a.startsWith('--')) {
      const k = a.slice(2);
      const v = argv[i + 1] && !argv[i + 1].startsWith('--') ? argv[++i] : true;
      out[k] = v;
    } else out._.push(a);
  }
  return out;
}

function loadState(p) {
  if (!fs.existsSync(p)) return { runs: {} };
  const txt = fs.readFileSync(p, 'utf-8').trim();
  if (!txt) return { runs: {} };
  try {
    const d = JSON.parse(txt);
    if (!d || typeof d !== 'object') return { runs: {} };
    if (!d.runs || typeof d.runs !== 'object') d.runs = {};
    return d;
  } catch {
    return { runs: {} };
  }
}

function saveState(p, d) {
  fs.mkdirSync(path.dirname(p), { recursive: true });
  fs.writeFileSync(p, JSON.stringify(d, null, 2), 'utf-8');
}

function main() {
  const a = parseArgs(process.argv);
  const cmd = a._[0];
  const statePath = String(a.state || DEFAULT_STATE_PATH);
  const state = loadState(statePath);
  const runs = state.runs || (state.runs = {});

  if (cmd === 'upsert') {
    if (!a['run-id'] || !a['book-id'] || !a.title) throw new Error('upsert requires --run-id --book-id --title');
    runs[a['run-id']] = {
      runId: a['run-id'],
      book_id: Number(a['book-id']),
      title: String(a.title),
      status: 'running',
      started_at: nowIso(),
    };
    saveState(statePath, state);
    console.log(JSON.stringify({ ok: true, action: 'upsert', runId: a['run-id'], count: Object.keys(runs).length }));
    return;
  }

  if (cmd === 'remove') {
    if (!a['run-id']) throw new Error('remove requires --run-id');
    const existed = Object.prototype.hasOwnProperty.call(runs, a['run-id']);
    delete runs[a['run-id']];
    saveState(statePath, state);
    console.log(JSON.stringify({ ok: true, action: 'remove', runId: a['run-id'], existed, count: Object.keys(runs).length }));
    return;
  }

  if (cmd === 'fail') {
    if (!a['run-id'] || !a.error) throw new Error('fail requires --run-id --error');
    const e = runs[a['run-id']];
    if (!e) {
      console.log(JSON.stringify({ ok: false, error: 'run_not_found', runId: a['run-id'] }));
      process.exit(1);
    }
    e.status = 'failed';
    e.error = String(a.error);
    e.updated_at = nowIso();
    saveState(statePath, state);
    console.log(JSON.stringify({ ok: true, action: 'fail', runId: a['run-id'] }));
    return;
  }

  if (cmd === 'get') {
    if (!a['run-id']) throw new Error('get requires --run-id');
    console.log(JSON.stringify({ ok: true, run: runs[a['run-id']] || null }));
    return;
  }

  throw new Error('usage: run_state.mjs <upsert|remove|fail|get> [--state path] ...');
}

try { main(); } catch (e) { console.error(String(e?.stack || e)); process.exit(1); }
```

