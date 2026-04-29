---
name: calibre-metadata-apply
description: Apply metadata updates to existing Calibre books via calibredb over a Content server. Use for controlled metadata edits after target IDs are confirmed by a read-only lookup.
metadata: {"openclaw":{"requires":{"bins":["node","calibredb"],"env":["CALIBRE_PASSWORD"]},"optionalBins":["pdffonts"],"optionalEnv":["CALIBRE_USERNAME"],"primaryEnv":"CALIBRE_PASSWORD","dependsOnSkills":["subagent-spawn-command-builder"],"localWrites":["skills/calibre-metadata-apply/state/runs.json","~/.config/calibre-metadata-apply/auth.json","~/.config/calibre-metadata-apply/config.json"],"modifiesRemoteData":["calibre:metadata"]}}
---

# calibre-metadata-apply

A skill for updating metadata of existing Calibre books.

## Requirements

- `calibredb` must be available on PATH in the runtime environment
- `subagent-spawn-command-builder` installed (for spawn payload generation)
- `pdffonts` is optional/recommended for PDF evidence checks
- Reachable Calibre Content server URL
  - `http://HOST:PORT/#LIBRARY_ID`
- If authentication is enabled, prefer `/home/altair/.openclaw/.env`:
  - `CALIBRE_USERNAME=<user>`
  - `CALIBRE_PASSWORD=<password>`
- Pass `--password-env CALIBRE_PASSWORD` (username auto-loads from env)
- You can still override explicitly with `--username <user>`.
- Optional auth cache: `--save-auth` (default file: `~/.config/calibre-metadata-apply/auth.json`)

## Supported fields

### Direct fields (`set_metadata --field`)
- `title`
- `title_sort`
- `authors` (string with `&` or array)
- `author_sort`
- `series`
- `series_index`
- `tags` (string or array)
- `publisher`
- `pubdate` (`YYYY-MM-DD`)
- `languages`
- `comments`

### Helper fields
- `comments_html` (OC marker block upsert)
- `analysis` (auto-generates analysis HTML for comments)
- `analysis_tags` (adds tags)
- `tags_merge` (default `true`)
- `tags_remove` (remove specific tags after merge)

## Required execution flow

### A. Target confirmation (mandatory)
1. Run read-only lookup to narrow candidates
2. Show `id,title,authors,series,series_index`
3. Get user confirmation for final target IDs
4. Build JSONL using only confirmed IDs

### B. Proposal synthesis (when metadata is missing)
1. Collect evidence from file extraction + web sources
2. Show one merged proposal table with:
   - `candidate`, `source`, `confidence (high|medium|low)`
   - `title_sort_candidate`, `author_sort_candidate`
3. Get user decision:
   - `approve all`
   - `approve only: <fields>`
   - `reject: <fields>`
   - `edit: <field>=<value>`
4. Apply only approved/finalized fields
5. If confidence is low or sources conflict, keep fields empty

### C. Apply
1. Run dry-run first (mandatory)
2. Run `--apply` only after explicit user approval
3. Re-read and report final values

## Analysis worker policy

- Use `subagent-spawn-command-builder` to generate `sessions_spawn` payload for heavy candidate generation
  - `task` is required.
  - Profile should include model/thinking/timeout/cleanup for this workflow.
- Use lightweight subagent model for analysis (avoid main heavy model)
- Keep final decisions + dry-run/apply in main

## Data flow disclosure

- Local execution:
  - Build `calibredb set_metadata` commands from JSONL.
  - Read/write local state files (`state/runs.json`) and optional auth/config files under `~/.config/calibre-metadata-apply/`.
- Subagent execution (optional for heavy candidate generation):
  - Uses `sessions_spawn` via `subagent-spawn-command-builder`.
  - Text/metadata sent to subagent can reach model endpoints configured by runtime profile.
- Remote write:
  - `calibredb set_metadata` updates metadata on the target Calibre Content server.

Security rules:
- Do not use `--save-plain-password` unless explicitly instructed by the user.
- Prefer env-based password (`--password-env CALIBRE_PASSWORD`) over inline `--password`.
- If user does not want external model/subagent processing, keep flow local and skip subagent orchestration.

## Long-run turn-split policy (library-wide)

For library-wide heavy processing, always use turn-split execution.

## Unknown-document recovery flow (M3)

Batch sizing rule:
- Keep each unknown-document batch small enough to show full row-by-row results in chat (no representative sampling).
- If unresolved items remain, stop and wait for explicit user instruction to start the next batch.

### User intervention checkpoints (fixed)

1. **Light pass (metadata-only)**
   - Always run this stage by default (no extra user instruction required)
   - Analyze existing metadata only (no file content read)
   - Present a table to user:
     - current file/title
     - recommended title/metadata
     - confidence/evidence summary
   - Stop and wait for user instruction before any deeper stage

2. **On user request: page-1 pass**
   - Read only the first page and refine proposals
   - Report delta from light pass

3. **If still uncertain: deep pass**
   - Read first 5 pages + last 5 pages
   - Add web evidence search
   - Produce finalized proposal with confidence + rationale

4. **Approval gate**
   - Show detailed findings and request explicit approval before apply

### Pending and unsupported handling

- Use `pending-review` tag for unresolved/hold items.
- If document is unresolved in current flow, do not force metadata guesses.
  - Tag with `pending-review` and keep for follow-up investigation.

### Diff report format (for unknown batch runs)

Return full results (not samples):
- execution summary (target/changed/pending/skipped/error)
- full changed list with `id` + key before/after fields
- full pending list with `id` + reason
- full error list with `id` + error summary
- confidence must be expressed as `high|medium|low`

### Runtime artifact policy

- Keep run-state and temporary artifacts only while a run is active.
- On successful completion, remove per-run state/artifacts.
- On failure, keep minimal artifacts only for retry/debug, then clean up after resolution.

### Internal orchestration (recommended)

- Use lightweight subagent for all analysis stages
- Keep apply decisions in main session
- Persist run state for each stage in `state/runs.json`

### Turn 1 (start)
1. Main defines scope
2. Main generates spawn payload via `subagent-spawn-command-builder` (profile example: `calibre-meta`), then calls `sessions_spawn`
3. Save `run_id/session_key/task` via `scripts/run_state.mjs upsert`
4. Immediately tell the user this is a subagent job and state the execution model used for analysis
5. Reply with "analysis started" and keep normal chat responsive

### Turn 2 (completion)
1. Receive subagent completion notice
2. Save result JSON
3. Complete state handling via `scripts/handle_completion.mjs --run-id ... --result-json ...`
4. Return summarized proposal (apply only when needed)

Run state file:
- `state/runs.json`

## PDF extraction policy

1. Try `ebook-convert` first
2. If empty/failed, fallback to `pdftotext`
3. If both fail, switch to web-evidence-first mode

## Sort reading policy

- Use user-configured `reading_script` for Japanese/non-Latin sort fields
  - `katakana` / `hiragana` / `latin`
- Ask once on first use, then persist and reuse
- Default policy is full reading (no truncation)
- Config path: `~/.config/calibre-metadata-apply/config.json`
  - key: `reading_script`

## Usage

Dry-run:

```bash
cat changes.jsonl | node skills/calibre-metadata-apply/scripts/calibredb_apply.mjs \
  --with-library "http://127.0.0.1:8080/#MyLibrary" \
  --password-env CALIBRE_PASSWORD \
  --lang ja
```

Apply:

```bash
cat changes.jsonl | node skills/calibre-metadata-apply/scripts/calibredb_apply.mjs \
  --with-library "http://127.0.0.1:8080/#MyLibrary" \
  --password-env CALIBRE_PASSWORD \
  --apply
```

## Do not

- Do not run direct `--apply` using ambiguous title matches only
- Do not include unconfirmed IDs in apply payload
- Do not auto-fill low-confidence candidates without explicit confirmation

## [Additional Markdown]

### README.md

# calibre-metadata-apply

`calibredb` を使って、既存Calibre書籍のメタデータを更新するスキルです。

## このスキルの目的

このスキルは、Calibreライブラリのメタデータ運用を
**「安全に・継続的に・監査可能に」回す** ための実務スキルです。

### 1) 何を解決するか

- 手作業で崩れやすいメタデータ整備（title/authors/publisher/pubdate/tags/sort）を定型化
- 1冊編集とライブラリ横断編集を同じ運用ルールで実施
- 長時間ジョブでもチャットを止めずに進行（ターン分割）

### 2) 何を自動化するか

- 1冊単位の確定編集（確認→dry-run→apply→検証）
- ライブラリ横断の推定タグ付与（本文ではなく既存メタデータのみを利用）
- 高確信候補の自動適用と、低確信候補の保留

### 3) 何をしないか（境界）

- 曖昧な対象に対する即時apply
- 根拠が弱い候補の無条件上書き
- 本文解析が必要な重処理をmainターンで同期実行

### 4) 想定ユースケース

- 「ID指定で論文書誌を修正したい」
- 「マニュアルらしい本に `マニュアル/Manual` を一括付与したい」
- 「論文らしい本を横断抽出して `論文` タグを付けたい」

### 5) 運用ポリシー（要点）

- 高確信な提案のみ自動適用
- 低確信・衝突ケースは保留/再処理
- 保留は `pending-review` タグを付与して管理
- confidence表現は `high/medium/low` に統一
- 長時間処理はターン分割（開始ACK→完了報告）
- 実行中の状態/一時ファイルは完了時に削除（失敗時のみ最小限保持）

## セットアップ

1. このスキルを実行する環境にCalibreをインストールする
   - 必須: `calibredb`
2. PDF調査用に `pdffonts` を使えるようにする（例: `poppler-utils`）
3. `subagent-spawn-command-builder` を導入する（spawn payload生成に使用）

```bash
npx clawhub@latest install subagent-spawn-command-builder
pnpm dlx clawhub@latest install subagent-spawn-command-builder
```

4. `calibredb` と `pdffonts` が `PATH` で実行できることを確認する
5. Calibre Content server に到達できることを確認する
6. `--with-library` は次の形式で指定する
   - `http://HOST:PORT/#LIBRARY_ID`
   - localhost前提にしない（明示的なHOST:PORTを使う）
7. 認証が有効な場合は次を指定する
   - `--username <user>`
   - `--password-env <ENV_VAR>` または `--password <plain>`
8. 認証情報を保存して再利用したい場合は `--save-auth` を使う
   - 既定保存先: `~/.config/calibre-metadata-apply/auth.json`
   - 既定では `username` と `password_env` を保存
   - 平文パスワードも保存する場合のみ `--save-plain-password` を追加

### ユーザーが先に実行すること（例: Ubuntu/WSL）

```bash
sudo apt update
sudo apt install -y calibre poppler-utils
```

## 重要

OpenClawが入っているだけでは不十分です。実行環境側に `calibredb` が必要です。

WindowsではDefender Controlled Folder Access等の影響で書き込みが失敗する場合があります。
`WinError 2/5` などのパス/アクセス系エラーが出る場合は、Calibreライブラリフォルダや実行バイナリを許可リストに追加してください。

## 安全モデル

- 入力はJSONL（1行=1更新）
- `id` 必須
- デフォルトはdry-run（`--apply` 指定時のみ書き込み）

## ライブラリ横断処理（ターン分割）

長時間処理はターン分割で実行し、チャット継続性を優先します。

- 開始ターン:
  - `subagent-spawn-command-builder` で `sessions_spawn` payloadを生成（例: `profile=calibre-meta`）
  - 生成payloadで軽量subagentに解析を委譲
  - `scripts/run_state.mjs` で実行状態を記録
- 完了ターン: 完了通知後、`scripts/handle_completion.mjs` で状態を片付けて結果を提示
- state保存先: `state/runs.json`

### `spawn-profiles.json` に追加する例（`calibre-meta`）

```json
{
  "profiles": {
    "calibre-meta": {
      "model": "openrouter/qwen/qwen3-next-80b-a3b-instruct",
      "thinking": "low",
      "runTimeoutSeconds": 300,
      "cleanup": "keep"
    }
  }
}
```

## 認証キャッシュ（初回保存）

初回だけ認証情報を保存しておくと、以後は `--username` / `--password-env` を省略できます。

```bash
cat references/changes.example.jsonl | node scripts/calibredb_apply.mjs \
  --with-library "http://127.0.0.1:8080/#MyLibrary" \
  --password-env CALIBRE_PASSWORD \
  --save-auth
```

平文パスワードも保存したい場合（非推奨）は次を追加:

```bash
--save-plain-password
```

## クイックテスト（dry-run）

```bash
cat references/changes.example.jsonl | node scripts/calibredb_apply.mjs \
  --with-library "http://127.0.0.1:8080/#MyLibrary"
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "nextaltair",
  "slug": "calibre-metadata-apply",
  "displayName": "Calibre Metadata Apply",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770993524746,
    "commit": "https://github.com/openclaw/skills/commit/11dc7dec58affe61b5ae2b94ee68823a5290c978"
  },
  "history": [
    {
      "version": "0.1.0",
      "publishedAt": 1770905228557,
      "commit": "https://github.com/openclaw/skills/commit/8139e84629b6120e6f5165a2adae09f7d0f85880"
    }
  ]
}
```

### scripts/calibredb_apply.mjs

```
#!/usr/bin/env node
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { spawnSync } from 'node:child_process';

const ALLOWED = new Set(['title','title_sort','authors','author_sort','series','series_index','tags','publisher','pubdate','languages','comments']);
const OC_START = '<!-- OC_ANALYSIS_START -->';
const OC_END = '<!-- OC_ANALYSIS_END -->';
const DEFAULT_AUTH_FILE = path.join(os.homedir(), '.config', 'calibre-metadata-apply', 'auth.json');

const I18N = {
  ja: { title: 'OpenClaw解析', summary: '要約', key_points: '重要ポイント', reread: '再読ガイド', generated_at: '生成日時', file_hash: 'ファイルハッシュ', analysis_tags: '解析タグ', section: '章/節', page: 'ページ', chunk: 'チャンク' },
  en: { title: 'OpenClaw Analysis', summary: 'Summary', key_points: 'Key points', reread: 'Reread guide', generated_at: 'generated_at', file_hash: 'file_hash', analysis_tags: 'analysis_tags', section: 'section', page: 'page', chunk: 'chunk' },
};

function parseArgs(argv) {
  const out = { apply: false, lang: 'ja', 'password-env': 'CALIBRE_PASSWORD', 'auth-file': DEFAULT_AUTH_FILE, _: [] };
  for (let i = 2; i < argv.length; i++) {
    const a = argv[i];
    if (!a.startsWith('--')) { out._.push(a); continue; }
    const k = a.slice(2);
    if (['apply','save-auth','save-plain-password'].includes(k)) out[k] = true;
    else out[k] = argv[++i];
  }
  return out;
}

function buildSafeEnv() {
  return {
    PATH: process.env.PATH || '',
    HOME: process.env.HOME || '',
    LANG: process.env.LANG || 'C.UTF-8',
    LC_ALL: process.env.LC_ALL || '',
    LC_CTYPE: process.env.LC_CTYPE || '',
    SYSTEMROOT: process.env.SYSTEMROOT || '',
    WINDIR: process.env.WINDIR || '',
  };
}

function run(cmd) {
  const cp = spawnSync(cmd[0], cmd.slice(1), { encoding: 'utf-8', env: buildSafeEnv() });
  return { rc: cp.status || 0, out: cp.stdout || '', err: cp.stderr || '' };
}
function runOk(cmd) {
  const { rc, out, err } = run(cmd);
  if (rc !== 0) throw new Error(`calibredb failed (${rc})\nCMD: ${redactedCmd(cmd)}\nERR:\n${err.trim()}`);
  return out;
}

function loadAuthFile(p) {
  try {
    if (!fs.existsSync(p)) return {};
    const d = JSON.parse(fs.readFileSync(p, 'utf-8'));
    const o = {};
    for (const k of ['username','password','password_env']) {
      const v = d?.[k];
      if (typeof v === 'string' && v.trim()) o[k] = v.trim();
    }
    return o;
  } catch { return {}; }
}

function saveAuthFile(p, { username, password, passwordEnv }) {
  fs.mkdirSync(path.dirname(p), { recursive: true });
  const payload = { username };
  if (password) payload.password = password;
  if (passwordEnv) payload.password_env = passwordEnv;
  fs.writeFileSync(p, JSON.stringify(payload, null, 2) + '\n', 'utf-8');
  fs.chmodSync(p, 0o600);
}

function resolveAuth(args) {
  const auth = loadAuthFile(String(args['auth-file'] || DEFAULT_AUTH_FILE));
  const username = args.username || auth.username || (process.env.CALIBRE_USERNAME || '').trim() || null;
  let password = args.password || '';
  if (!password && args['password-env']) password = process.env[String(args['password-env'])] || '';
  if (!password && auth.password_env) password = process.env[auth.password_env] || '';
  if (!password) password = auth.password || '';
  const usedPasswordEnv = args['password-env'] || auth.password_env || null;

  if (args['save-auth']) {
    if (!username) throw new Error('--save-auth requires username (provide --username or CALIBRE_USERNAME or existing auth file)');
    if (!password && !usedPasswordEnv) throw new Error('--save-auth requires password source (--password or --password-env with env value)');
    saveAuthFile(String(args['auth-file']), {
      username,
      password: args['save-plain-password'] ? password : null,
      passwordEnv: usedPasswordEnv,
    });
  }
  return { username, password, usedPasswordEnv };
}

function commonArgs(args, auth) {
  const r = ['--with-library', String(args['with-library'])];
  if (auth.username) r.push('--username', String(auth.username));
  if (auth.password) r.push('--password', String(auth.password));
  return r;
}

function redactedCmd(cmd) {
  const out = [];
  let maskNext = false;
  for (const t of cmd) {
    if (maskNext) { out.push('********'); maskNext = false; continue; }
    out.push(t);
    if (t === '--password') maskNext = true;
  }
  return out.map(x => (/[\s'"\\]/.test(x) ? JSON.stringify(x) : x)).join(' ');
}

function toFieldValue(v) { return Array.isArray(v) ? v.map(String).join(',') : String(v); }

function splitMulti(v) {
  if (v == null) return [];
  const raw = Array.isArray(v) ? v.map(String) : String(v).split(/[,;\n]/);
  const out = [];
  const seen = new Set();
  for (const x of raw) {
    const t = String(x).trim();
    if (!t) continue;
    const k = t.toLowerCase();
    if (seen.has(k)) continue;
    seen.add(k); out.push(t);
  }
  return out;
}

function fetchBook(args, auth, bookId, fields) {
  const cmd = ['calibredb','list','--for-machine','--fields',fields,'--search',`id:${bookId}`,'--limit','5', ...commonArgs(args, auth)];
  const rows = JSON.parse(runOk(cmd));
  return rows.find(r => String(r?.id) === String(bookId)) || null;
}

function renderAnalysisHtml(bookId, analysis, defaultLang='ja') {
  const summary = String(analysis?.summary || '').trim();
  const highlights = splitMulti(analysis?.highlights || []);
  const tags = splitMulti(analysis?.tags || []);
  const reread = Array.isArray(analysis?.reread) ? analysis.reread : [];
  const generatedAt = String(analysis?.generated_at || '').trim() || new Date().toISOString();
  const sourceHash = String(analysis?.file_hash || '').trim();
  let lang = String(analysis?.lang || defaultLang).toLowerCase();
  if (!I18N[lang]) lang = I18N[defaultLang] ? defaultLang : 'en';
  const tr = I18N[lang];

  const lines = [OC_START, '<div class="openclaw-analysis">', `<h3>${tr.title}</h3>`];
  if (summary) lines.push(`<p><strong>${tr.summary}:</strong> ${summary}</p>`);
  if (highlights.length) {
    lines.push(`<h4>${tr.key_points}</h4><ul>`);
    for (const h of highlights) lines.push(`<li>${h}</li>`);
    lines.push('</ul>');
  }
  if (reread.length) {
    lines.push(`<h4>${tr.reread}</h4><ul>`);
    for (const item of reread) {
      if (!item || typeof item !== 'object') continue;
      const section = String(item.section || '').trim();
      const page = String(item.page || '').trim();
      const chunk = String(item.chunk_id || '').trim();
      const reason = String(item.reason || '').trim();
      const parts = [section ? `${tr.section}: ${section}` : '', page ? `${tr.page}: ${page}` : '', chunk ? `${tr.chunk}: ${chunk}` : '', reason].filter(Boolean);
      if (parts.length) lines.push(`<li>${parts.join(' | ')}</li>`);
    }
    lines.push('</ul>');
  }
  const meta = [`${tr.generated_at}: ${generatedAt}`];
  if (sourceHash) meta.push(`${tr.file_hash}: ${sourceHash}`);
  if (tags.length) meta.push(`${tr.analysis_tags}: ${tags.join(', ')}`);
  lines.push(`<p><em>${meta.join(' / ')}</em></p>`);
  lines.push('</div>', OC_END);
  return lines.join('\n');
}

function upsertOcBlock(existingHtml, blockHtml) {
  const existing = String(existingHtml || '');
  const re = new RegExp(OC_START.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '[\\s\\S]*?' + OC_END.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'));
  if (re.test(existing)) return existing.replace(re, blockHtml);
  if (existing.trim()) return existing.replace(/\s+$/, '') + '\n\n' + blockHtml;
  return blockHtml;
}

function buildFields(args, auth, rec) {
  const r = { ...rec };
  const bid = String(r.id || '').trim();
  if (!bid) throw new Error('missing id');

  if (r.analysis && typeof r.analysis === 'object') {
    r.comments_html = renderAnalysisHtml(bid, r.analysis, args.lang || 'ja');
    if (!r.analysis_tags) r.analysis_tags = r.analysis.tags || [];
  }

  if (r.comments_html) {
    const current = fetchBook(args, auth, bid, 'id,comments') || {};
    r.comments = upsertOcBlock(String(current.comments || ''), String(r.comments_html));
  }

  if (r.tags !== undefined || r.analysis_tags !== undefined || r.tags_remove !== undefined) {
    const incoming = splitMulti(r.tags);
    const extra = splitMulti(r.analysis_tags);
    const removeSet = new Set(splitMulti(r.tags_remove).map(x => x.toLowerCase()));
    const mergeExisting = r.tags_merge !== false;
    let existingTags = [];
    if (mergeExisting) {
      const current = fetchBook(args, auth, bid, 'id,tags') || {};
      existingTags = splitMulti(current.tags || []);
    }
    let merged = splitMulti([...existingTags, ...incoming, ...extra]);
    if (removeSet.size) merged = merged.filter(t => !removeSet.has(t.toLowerCase()));
    r.tags = merged;
  }

  const fields = [];
  for (const [k, v] of Object.entries(r)) {
    if (k === 'id') continue;
    if (!ALLOWED.has(k)) continue;
    if (v == null) continue;
    fields.push([k, toFieldValue(v)]);
  }
  if (!fields.length) throw new Error('no updatable fields');
  return fields;
}

function buildCmd(args, auth, rec) {
  const bid = String(rec.id || '').trim();
  if (!bid) throw new Error('missing id');
  const fields = buildFields(args, auth, rec);
  const cmd = ['calibredb','set_metadata',bid];
  for (const [k, v] of fields) cmd.push('--field', `${k}:${v}`);
  cmd.push(...commonArgs(args, auth));
  return cmd;
}

async function readStdinLines() {
  const chunks = [];
  for await (const c of process.stdin) chunks.push(c);
  return Buffer.concat(chunks).toString('utf-8').split(/\r?\n/).map(s => s.trim()).filter(Boolean);
}

async function main() {
  const args = parseArgs(process.argv);
  if (!args['with-library']) throw new Error('missing --with-library');
  if (!['ja','en'].includes(String(args.lang || 'ja'))) throw new Error('--lang must be ja|en');
  const auth = resolveAuth(args);

  const lines = await readStdinLines();
  if (!lines.length) {
    console.log(JSON.stringify({ ok: true, summary: { total: 0, planned: 0, applied: 0, failed: 0 }, results: [] }, null, 2));
    return;
  }

  const results = [];
  let planned = 0, applied = 0, failed = 0;

  for (let i = 0; i < lines.length; i++) {
    const ln = lines[i];
    try {
      const rec = JSON.parse(ln);
      const cmd = buildCmd(args, auth, rec);
      planned++;
      if (!args.apply) {
        results.push({ line: i + 1, id: rec.id, action: 'planned', cmd: redactedCmd(cmd) });
        continue;
      }
      const { rc, out, err } = run(cmd);
      if (rc === 0) {
        applied++;
        results.push({ line: i + 1, id: rec.id, action: 'applied', stdout: out.trim() });
      } else {
        failed++;
        results.push({ line: i + 1, id: rec.id, action: 'failed', stderr: err.trim(), rc });
      }
    } catch (e) {
      failed++;
      results.push({ line: i + 1, action: 'error', error: String(e?.message || e) });
    }
  }

  const ok = failed === 0;
  console.log(JSON.stringify({ ok, mode: args.apply ? 'apply' : 'dry-run', summary: { total: lines.length, planned, applied, failed }, results }, null, 2));
  if (!ok) process.exit(1);
}

main().catch(e => { console.error(String(e?.stack || e)); process.exit(1); });
```

### scripts/handle_completion.mjs

```
#!/usr/bin/env node
import fs from 'node:fs';
import path from 'node:path';
import { spawnSync } from 'node:child_process';

const BASE = path.dirname(new URL(import.meta.url).pathname);
const RUN_STATE = path.join(BASE, 'run_state.mjs');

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

function buildSafeEnv() {
  return {
    PATH: process.env.PATH || '',
    HOME: process.env.HOME || '',
    LANG: process.env.LANG || 'C.UTF-8',
    LC_ALL: process.env.LC_ALL || '',
    LC_CTYPE: process.env.LC_CTYPE || '',
    SYSTEMROOT: process.env.SYSTEMROOT || '',
    WINDIR: process.env.WINDIR || '',
  };
}

function runNode(args) {
  const cp = spawnSync('node', [RUN_STATE, ...args], { encoding: 'utf-8', env: buildSafeEnv() });
  if (cp.status !== 0) throw new Error((cp.stderr || cp.stdout || '').trim());
  return JSON.parse((cp.stdout || '{}').trim() || '{}');
}

function main() {
  const a = parseArgs(process.argv);
  const runId = String(a['run-id'] || '');
  const resultJson = String(a['result-json'] || '');
  if (!runId || !resultJson) throw new Error('required: --run-id --result-json');

  const rec = runNode(['get', '--run-id', runId]);
  if (rec.error === 'not_found') {
    console.log(JSON.stringify({ error: 'run_not_found', run_id: runId }));
    return;
  }

  const resultPath = path.resolve(resultJson);
  const result = JSON.parse(fs.readFileSync(resultPath, 'utf-8'));

  runNode(['upsert', '--run-id', runId, '--session-key', rec.session_key, '--task', rec.task, '--status', 'completed']);
  runNode(['remove', '--run-id', runId]);

  console.log(JSON.stringify({ run_id: runId, status: 'completed', task: rec.task, result }));
}

try { main(); } catch (e) { console.error(String(e?.stack || e)); process.exit(1); }
```

### scripts/run_state.mjs

```
#!/usr/bin/env node
import fs from 'node:fs';
import path from 'node:path';

const STATE_PATH = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..', 'state', 'runs.json');
const nowIso = () => new Date().toISOString();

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

function loadState() {
  if (!fs.existsSync(STATE_PATH)) return { runs: {} };
  try {
    const d = JSON.parse(fs.readFileSync(STATE_PATH, 'utf-8'));
    if (!d.runs || typeof d.runs !== 'object') d.runs = {};
    return d;
  } catch {
    return { runs: {} };
  }
}

function saveState(s) {
  fs.mkdirSync(path.dirname(STATE_PATH), { recursive: true });
  fs.writeFileSync(STATE_PATH, JSON.stringify(s, null, 2), 'utf-8');
}

function main() {
  const a = parseArgs(process.argv);
  const cmd = a._[0];
  const state = loadState();
  const runs = state.runs || (state.runs = {});

  if (cmd === 'upsert') {
    if (!a['run-id'] || !a['session-key'] || !a.task) throw new Error('upsert requires --run-id --session-key --task');
    const rec = runs[a['run-id']] || {};
    rec.run_id = a['run-id'];
    rec.session_key = a['session-key'];
    rec.status = a.status || 'running';
    rec.task = a.task;
    rec.created_at = rec.created_at || nowIso();
    rec.updated_at = nowIso();
    if (a['meta-json']) rec.meta = JSON.parse(String(a['meta-json']));
    runs[a['run-id']] = rec;
    saveState(state);
    console.log(JSON.stringify(rec));
    return;
  }

  if (cmd === 'get') {
    if (!a['run-id']) throw new Error('get requires --run-id');
    const rec = runs[a['run-id']];
    if (!rec) console.log(JSON.stringify({ error: 'not_found', run_id: a['run-id'] }));
    else console.log(JSON.stringify(rec));
    return;
  }

  if (cmd === 'remove') {
    if (!a['run-id']) throw new Error('remove requires --run-id');
    const existed = !!runs[a['run-id']];
    delete runs[a['run-id']];
    saveState(state);
    console.log(JSON.stringify({ removed: existed, run_id: a['run-id'] }));
    return;
  }

  if (cmd === 'list') {
    let arr = Object.values(runs).sort((x, y) => String(y.updated_at || '').localeCompare(String(x.updated_at || '')));
    if (a.status) arr = arr.filter(r => r.status === a.status);
    const lim = Number(a.limit || 20);
    if (lim > 0) arr = arr.slice(0, lim);
    console.log(JSON.stringify({ count: arr.length, runs: arr }));
    return;
  }

  if (cmd === 'fail') {
    if (!a['run-id'] || !a.error) throw new Error('fail requires --run-id --error');
    const rec = runs[a['run-id']];
    if (!rec) {
      console.log(JSON.stringify({ error: 'not_found', run_id: a['run-id'] }));
      return;
    }
    rec.status = 'failed';
    rec.error = String(a.error);
    rec.updated_at = nowIso();
    runs[a['run-id']] = rec;
    saveState(state);
    console.log(JSON.stringify(rec));
    return;
  }

  throw new Error('usage: run_state.mjs <upsert|get|remove|list|fail> ...');
}

try { main(); } catch (e) { console.error(String(e?.stack || e)); process.exit(1); }
```

