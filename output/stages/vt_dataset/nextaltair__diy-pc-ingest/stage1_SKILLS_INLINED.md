---
name: diy-pc-ingest
description: Ingest pasted PC parts purchase/config text (Discord message receipts, bullet lists) into Notion DIY_PC tables (PCConfig, ストレージ, エンクロージャー, PCInput). Use when the user pastes raw purchase logs/spec notes and wants the AI to classify, enrich via web search, ask follow-up questions for unknowns, and then upsert rows into the correct Notion data sources using the 2025-09-03 data_sources API.
metadata: {"openclaw":{"requires":{"bins":["node"],"env":["NOTION_API_KEY"]},"optionalEnv":["NOTION_TOKEN","NOTION_API_KEY_FILE","NOTION_VERSION","DIY_PC_INGEST_CONFIG","DIY_PC_INGEST_BOOTSTRAP"],"primaryEnv":"NOTION_API_KEY","dependsOnSkills":["notion-api-automation"],"localReads":["~/.config/diy-pc-ingest/config.json","~/.config/notion/api_key"],"localWrites":["~/.config/diy-pc-ingest/config.json (only when bootstrap enabled)"],"network":["notion-api","optional:web_search/web_fetch"]}}
---

# diy-pc-ingest

## Setup (required)

This skill is intended to be shared. Do **not** hardcode your Notion IDs or token in the skill.

1) Copy the example config:
- `skills/diy-pc-ingest/references/config.example.json` → `~/.config/diy-pc-ingest/config.json`
- Auto-bootstrap is disabled by default. Enable only when explicitly needed with `DIY_PC_INGEST_BOOTSTRAP=1`.

2) Fill in your Notion targets (IDs):
- `notion.targets.*.data_source_id` (for schema/query)
- `notion.targets.*.database_id` (for creating pages)

3) Provide Notion auth for `notion-api-automation` (`notionctl`):
- env: `NOTION_API_KEY` (recommended)
- or `~/.config/notion/api_key`

Notes:
- This skill uses Notion-Version `2025-09-03` by default.
- Targets are read at runtime from config; see `references/config.example.json`.

## Data flow disclosure

- Local input: pasted receipts/spec notes are parsed locally.
- External enrichment (optional): `web_search`/`web_fetch` may send partial product text to external web providers.
- Notion write path: records are queried/upserted via `notion-api-automation/scripts/notionctl.mjs`.
- Local config: `~/.config/diy-pc-ingest/config.json` is read; write occurs only when bootstrap is explicitly enabled.

Security rules:
- If user does not want external enrichment, skip `web_search`/`web_fetch` and proceed with local extraction only.
- Use minimal-scope Notion integration permissions (only target DIY_PC data sources).

## Canonical Notion targets

Use **data_sources** endpoints for schema/query, and **pages** endpoint for row creation.

(IDs are intentionally not included in this public skill. They live in your local config.)

## Workflow (A: user pastes raw text)

1) **Read the pasted text** and decide target table per item:
   - **エンクロージャー**: USB/RAID/HDDケース/ドック、ベイ数、JAN/型番、"安全な取り外し"表示名。
   - **ストレージ**: HDD/SSD/NVMe/SATA/容量/シリアル/健康状態。
   - **PCConfig**: CPU/GPU/RAM/PSU/MB/ケース/冷却/NIC/キャプチャ等。

2) **Extract fields** (best-effort). Prefer Japanese column names as they exist in each table.

3) **Enrich specs using web_search/web_fetch** when it reduces user work (e.g., bay count, interface, capacity, form factor). Keep it minimal; don't overfill.

4) **Ask follow-up questions** only for fields needed to avoid ambiguity or bad joins.
   - **ストレージ**: Serial missing → ask for serial (or confirm creating as "暫定/シリアル不明").
   - **エンクロージャー**: ベイ数 or USB/Thunderbolt/LAN unclear → ask.
   - **PCConfig**: Identifier/型番 missing but needed to match existing row → ask.
- If a key collides with multiple rows, do not write; ask user.

5) **Search existing records in Notion** using `scripts/notion_apply_records.js` (auto-discovery mode):
   - Provide JSONL records (one per item) on stdin.
   - Script will:
     - find an existing row by key (see below)
     - report what would be created/updated/skipped without making changes
     - **Do not write anything** (no create/update operations)
   - Use this to preview results before actual upsert.

6) **Review search results** and confirm with user:
   - Show what would be created/updated/skipped
   - Ask for confirmation before proceeding to actual upsert

7) **Upsert into Notion** using `scripts/notion_apply_records.js`:
   - Provide JSONL records (one per item) on stdin.
   - Script will:
     - find an existing row by key (see below)
     - patch only missing fields unless `overwrite=true`
     - otherwise create a new row

8) Report results (created/updated/skipped) and link any created rows.
3
## Upsert keys (rules)

- **ストレージ**: `シリアル` (exact) is the primary key. If the existing row was created without serial, allow a safe fallback match by title + (optional) `購入日`/`価格(円)` to support post-fill of serial/health/scan-date.
- **エンクロージャー**: `取り外し表示名` (exact) else title/name.
- **PCConfig**: `(Name + Purchase Date)` を複合キーとして扱う（exact）。重複ヒット時は書き込まず質問。
- If a key collides with multiple rows, do not write; ask user.

## JSONL input format for the apply script

Each line is a JSON object:

```json
{"target":"enclosure","title":"RATOC RS-EC32-R5G","properties":{"種別":"USBケース","接続":"USB","ベイ数":2,"普段つないでるPC":"RECRYZEN","購入日":"2026-01-18","購入店":"PCワンズ","価格(円)":8977,"取り外し表示名":"RS-EC32-R5G","メモ":"JAN: 4949090752191"}}
```

Optional control fields (for cleanup / manual fixes):
- `page_id` (or `id`): update this Notion page directly (bypasses upsert matching)
- `archive: true`: archive the page (useful for de-dup)
- `overwrite: true`: allow overwriting existing values (including clearing with null)

Optional behavior flags:
- `mirror_to_pcconfig: true` (only for `target=storage`): also create/update a `pcconfig` row for the installed component.
  - requires: `現在の接続先PC`, `購入日`, `Name`

Targets: `enclosure | storage | pcconfig | pcinput`

Property value encoding:
- select/status: string name
- rich_text: string
- number: number
- date: `YYYY-MM-DD`
- checkbox: boolean
- relation: array of page_ids (advanced; avoid unless needed)

## Notes

- Always use Notion-Version `2025-09-03`.
- Prefer `POST /v1/data_sources/{id}/query` over `/databases/{id}/query`.
- Relation schema updates require `relation.data_source_id` (not database_id).


## Note (implementation)
- JS implementation is the default: `scripts/notion_apply_records.js`
- Legacy Python implementation is kept for reference: `scripts/_deprecated/notion_apply_records.py`


## Notion tooling (recommended)
- Install `notion-api-automation` via ClawHub for Notion API debugging: `clawhub install notion-api-automation`
- This skill does not depend on `skills/notionkit/*`.
- Primary ingestion path is `scripts/notion_apply_records.js`; use `skills/notion-api-automation/scripts/notionctl.mjs` for diagnostics/manual API operations.

## [Additional Markdown]

### README.md

# openclaw-skill-diy-pc-ingest

Discordなどに貼り付けたPCパーツ購入ログ/メモを、OpenClaw経由でNotionのDB(PCConfig / ストレージ / エンクロージャー / PCInput)に反映するためのスキル。

- 雑な情報OK(レシート文、箇条書き、型番だけ、など)
- 迷うところは止めて質問、確実なところは即時反映
- Notion APIは **2025-09-03**(data_sources世代)前提

> このリポジトリには個人のNotion IDやAPIキーは含めません。各自の環境のに設定してください。

---

## できること

- Notionの各テーブルに対して **作成/更新(upsert運用)** を行う
- ストレージはシリアル優先で追記しやすい
- 必要に応じてストレージをPCConfig側にも「構成要素」としてミラー登録できる

---

## セットアップ

### 0) 依存スキル(ClawHub)

このスキルのNotion運用/デバッグ用依存は、ClawHubの `notion-api-automation` です。

- 推奨インストール: `clawhub install notion-api-automation`
- 同梱の `scripts/notion_apply_records.js` は単体でも動作しますが、Notion APIの疎通確認/調査には `notionctl.mjs` が便利です

### 1) Notion Integration を作る

1. https://www.notion.so/my-integrations でIntegrationを作成
2. Tokenを控える
3. 対象のNotionページ/DBをIntegrationに共有(Connect to)

### 1.5) Notion AIでDIY_PCスキーマを作成(推奨)

Notion AIに以下を貼り付けて、DIY_PC用の4テーブル(PCConfig / PCInput / ストレージ / エンクロージャー)を作成してください。
プロパティ名はスクリプトが参照するので、**表記どおり**に作るのが重要です。

```text
以下の要件で、Notion内に「DIY_PC」ページ配下に4つのデータベースを作成してください。各DBのプロパティ名は指定どおりにしてください(表記揺れ禁止)。

### 共通方針
- 日本語のプロパティ名はそのまま使う(例: 「購入日」)。
- 可能な限り “select / multi-select / date / number / checkbox” を適切に使う。
- まずは運用開始できる最小限で良い(あとで追加できる形に)。
- どのDBにも「メモ」(rich text)を入れる。

---

### 1) DB: ストレージ
目的: SSD/HDD/NVMe等の個体管理(シリアル、容量、健康状態、接続先PC、入れ物など)。

必須プロパティ:
- Name (title)
- シリアル (text)
- 種別 (select) 例: SSD, HDD
- 規格 (select) 例: NVMe, SATA
- 容量(GB) (number)
- 購入日 (date)
- 購入店 (text)
- 価格(円) (number)
- 状態 (select) 例: 稼働中, 取外し, 売却
- 健康 (select) 例: 正常, 警告, 損傷, 使用不能
- 健康根拠 (multi-select) 例: Scanner, SMART, 手動確認
- 最終チェック日 (date)
- 現在の接続先PC (select) 例: RecRyzen など(あとで選択肢追加できる形)
- 現在の入れ物 (select) 例: 内蔵, 外付けケース名 など
- メモ (rich text)

---

### 2) DB: エンクロージャー
目的: 外付けケース/ドック/筐体の管理(ベイ数、接続、運用名)。

必須プロパティ:
- Name (title)
- 取り外し表示名 (text)  ※Windowsの「安全な取り外し」で識別できる運用名
- 種別 (select) 例: USBケース, RAIDケース, ドック
- 接続 (select) 例: USB, Thunderbolt, LAN
- ベイ数 (number)
- 購入日 (date)
- 購入店 (text)
- 価格(円) (number)
- 普段つないでるPC (select)
- メモ (rich text)

---

### 3) DB: PCConfig
目的: PC構成部品の記録(部品単位の行)。ストレージ等を「このPCに刺さってる」として記録する用途でも使う。

必須プロパティ:
- Name (title)
- PC (select) 例: RecRyzen
- Category (select) 例: CPU, GPU, RAM, Storage, Motherboard, PSU, Case, Cooler, NIC, Capture, Other
- Spec (rich text)
- Purchase Date (date)
- Purchase Vendor (text)
- Purchase Price (number)
- Installed (checkbox)
- Active (checkbox)
- Status (status)
- Notes (rich text)
- Identifier (text) ※任意(将来使う可能性があるので残す)

---

### 4) DB: PCInput
目的: 解析しきれない入力をとりあえず溜める。後で人間が整形して他DBに移す。

必須プロパティ:
- 名前 (title)
- 型番 (text)
- Serial (text)
- 購入日 (date)
- 購入店 (text)
- 価格(円) (number)
- メモ (rich text)

---

作成後、各DBを「DIY_PC」ページ配下に置いてください。
```

### 1.8) (推奨) Notion操作スキルをインストール(ClawHub)

Notion APIの疎通確認/デバッグ/手作業オペレーション用に、ClawHubの `notion-api-automation` を入れておくと便利。

```bash
clawhub install notion-api-automation
```

### 2) トークン(APIキー)を用意

環境変数で渡す

```bash
export NOTION_API_KEY="<your notion token>"
```

OpenClawでは `~/.openclaw/.env` に書いて起動時に環境変数として読ませる

### 3) NotionのIDを自動検出して設定(推奨)

Notionの `data_source_id` / `database_id` は、Integrationがアクセスできる範囲なら検索で取得できます。
このスキルには初期設定用スクリプトが同梱されているので、通常は手でIDを書く必要はありません。

```bash
cd skills/diy-pc-ingest

# NOTION_API_KEY を設定した状態で実行
node scripts/bootstrap_config.js
```

これで `~/.config/diy-pc-ingest/config.json` が生成されます。

DB名が環境で違う場合は `--names` で指定できます:

```bash
node scripts/bootstrap_config.js --names   pcconfig=PCConfig   pcinput=PCInput   storage=ストレージ   enclosure=エンクロージャー
```

### 3b) 手動設定(うまく検出できない場合)

検索に出ない/同名が複数ある等で失敗する場合は、テンプレをコピーして手で埋めてください。

- テンプレ: `references/config.example.json`
- 配置先: `~/.config/diy-pc-ingest/config.json`

```bash
mkdir -p ~/.config/diy-pc-ingest
cp references/config.example.json ~/.config/diy-pc-ingest/config.json
```

`config.json` の以下を埋めます:
- `notion.targets.*.data_source_id`
- `notion.targets.*.database_id`


## 使い方

このスキルのコア処理は `scripts/notion_apply_records.js` です。

### JSONLを適用(手動)

```bash
cd skills/diy-pc-ingest

node scripts/notion_apply_records.js <<'JSONL'
{"target":"storage","properties":{"Name":"Samsung 970 EVO Plus 1TB (MZ-V7S1T0B/IT)","購入日":"2021-11-21","購入店":"JoshinWeb","価格(円)":14980,"型番":"MZ-V7S1T0B/IT","メモ":"Serial未入力"}}
JSONL
```

### オプション(運用向け)

- `overwrite: true` : 既存値も上書き(nullで消すことも可能)
- `page_id`(または `id`): 指定したNotionページを直接PATCH(upsertをバイパス)
- `archive: true` : ページをアーカイブ(重複整理に便利)
- `mirror_to_pcconfig: true`(storageのみ): PCConfig側にもミラー登録
  - 必要: `現在の接続先PC`, `購入日`, `Name`

---

## 注意

- NotionはDB側のユニーク制約が弱いので、upsertはクライアント側ロジックで行います。
- 重複が起きた場合は `page_id + archive:true` で整理できます。
- IDやトークンを公開リポジトリに含めないでください。

---

## ライセンス

MIT

### references/notion-ids.md

# Notion IDs (DIY_PC) - LOCAL ONLY

⚠️ Do not publish this file with real IDs.

Copy `references/config.example.json` to `~/.config/diy-pc-ingest/config.json` and put IDs there.

How to find IDs:
- Create your Notion tables first (PCConfig/PCInput/ストレージ/エンクロージャー)
- Use Notion API `POST /v1/search` with your integration token to locate each table
- Then read the table's `data_source_id` (query/schema) and `database_id` (create page parent)

Recommended:
- Keep IDs in a local-only config file outside your repo.
- Keep your Notion token in `NOTION_API_KEY` env or a secret manager.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "nextaltair",
  "slug": "diy-pc-ingest",
  "displayName": "Diy Pc Ingest",
  "latest": {
    "version": "1.0.3",
    "publishedAt": 1771029948908,
    "commit": "https://github.com/openclaw/skills/commit/04220120cc25c680f578db49ab31e8f0d198569b"
  },
  "history": [
    {
      "version": "1.0.2",
      "publishedAt": 1770994407434,
      "commit": "https://github.com/openclaw/skills/commit/1d49d1871564b71aebc85e2a66d837a498a80518"
    },
    {
      "version": "0.1.0",
      "publishedAt": 1770905253006,
      "commit": "https://github.com/openclaw/skills/commit/b3b7d10d9f42d30ab0ad5b68e994c896113fbec4"
    }
  ]
}
```

### references/config.example.json

```json
{
  "notion": {
    "api_key": "PUT_YOUR_NOTION_INTEGRATION_TOKEN_HERE_OR_USE_ENV",
    "version": "2025-09-03",
    "targets": {
      "pcconfig": {
        "data_source_id": "YOUR_PCConfig_DATA_SOURCE_ID",
        "database_id": "YOUR_PCConfig_DATABASE_ID",
        "title_prop": "Name",
        "key": ["Name", "Purchase Date"]
      },
      "pcinput": {
        "data_source_id": "YOUR_PCInput_DATA_SOURCE_ID",
        "database_id": "YOUR_PCInput_DATABASE_ID",
        "title_prop": "名前",
        "key": ["型番", "Serial", "名前"]
      },
      "storage": {
        "data_source_id": "YOUR_STORAGE_DATA_SOURCE_ID",
        "database_id": "YOUR_STORAGE_DATABASE_ID",
        "title_prop": "Name",
        "key": ["シリアル"]
      },
      "enclosure": {
        "data_source_id": "YOUR_ENCLOSURE_DATA_SOURCE_ID",
        "database_id": "YOUR_ENCLOSURE_DATABASE_ID",
        "title_prop": "Name",
        "key": ["取り外し表示名", "Name"]
      }
    }
  }
}
```

### scripts/_deprecated/notion_apply_records.py

```python
#!/usr/bin/env python3
"""Apply JSONL records to DIY_PC Notion tables.

Reads JSONL from stdin. Each record:
  {
    "target": "enclosure"|"storage"|"pcconfig"|"pcinput",
    "title": "...",                 # optional (for creation)
    "properties": { ... },           # values as simple scalars
    "overwrite": false               # optional; default false
  }

This script is intentionally *dumb* and deterministic: it does NOT parse raw text.
Use the agent/LLM to classify + extract, then call this script.

Notion API:
- Query/schema via data_sources
- Create rows via pages with parent.database_id
"""

from __future__ import annotations

import json
import os
import re
import sys
import urllib.request
from dataclasses import dataclass

API = "https://api.notion.com/v1"

DEFAULT_NOTION_VERSION = "2025-09-03"

# Runtime-initialized configuration (loaded once at startup)
CONFIG = {}
IDS = {}

DEFAULT_IDS = {
    # Public-safe defaults (no real IDs). Users must provide IDs via config.
    "pcconfig": {
        "data_source_id": None,
        "database_id": None,
        "title_prop": "Name",
        "key": ("Name", "Purchase Date"),
    },
    "pcinput": {
        "data_source_id": None,
        "database_id": None,
        "title_prop": "名前",
        "key": ("型番", "Serial", "名前"),
    },
    "storage": {
        "data_source_id": None,
        "database_id": None,
        "title_prop": "Name",
        "key": ("シリアル",),
    },
    "enclosure": {
        "data_source_id": None,
        "database_id": None,
        "title_prop": "Name",
        "key": ("取り外し表示名", "Name"),
    },
}


def load_config() -> dict:
    """Load config from JSON.

    Order:
    1) DIY_PC_INGEST_CONFIG (path)
    2) ~/.config/diy-pc-ingest/config.json

    Config schema example: skills/diy-pc-ingest/references/config.example.json
    """
    p = os.environ.get("DIY_PC_INGEST_CONFIG")
    if not p:
        p = os.path.expanduser("~/.config/diy-pc-ingest/config.json")
    if not os.path.exists(p):
        return {}
    with open(p, "r", encoding="utf-8") as f:
        return json.load(f) or {}


def notion_version(cfg: dict) -> str:
    return (
        (cfg.get("notion") or {}).get("version")
        or os.environ.get("NOTION_VERSION")
        or DEFAULT_NOTION_VERSION
    )


def notion_api_key(cfg: dict) -> str:
    # Prefer env
    tok = os.environ.get("NOTION_API_KEY") or os.environ.get("NOTION_TOKEN")
    if tok:
        return tok.strip()

    # Config inline token
    tok = ((cfg.get("notion") or {}).get("api_key") or "").strip()
    if tok and "PUT_YOUR_" not in tok:
        return tok

    # Legacy local file path (author setup)
    key_path = os.environ.get("NOTION_API_KEY_FILE") or "~/.config/notion/api_key"
    return open(os.path.expanduser(key_path), "r", encoding="utf-8").read().strip()


def ids(cfg: dict) -> dict:
    t = ((cfg.get("notion") or {}).get("targets") or {})
    if not t:
        return DEFAULT_IDS

    out = {}
    for k, v in t.items():
        if not isinstance(v, dict):
            continue
        out[k] = {
            "data_source_id": v.get("data_source_id"),
            "database_id": v.get("database_id"),
            "title_prop": v.get("title_prop") or "Name",
            "key": tuple(v.get("key") or []),
        }
    # Keep defaults for any missing targets
    for k, v in DEFAULT_IDS.items():
        out.setdefault(k, v)
    return out


# Initialize global config + targets
CONFIG = load_config()
IDS = ids(CONFIG)


def req(method: str, path: str, body: dict | None = None) -> dict:
    url = API + path
    cfg = load_config()
    headers = {
        "Authorization": f"Bearer {notion_api_key(cfg)}",
        "Notion-Version": notion_version(cfg),
    }
    data = None
    if body is not None:
        data = json.dumps(body, ensure_ascii=False).encode("utf-8")
        headers["Content-Type"] = "application/json"
    r = urllib.request.Request(url, method=method, data=data, headers=headers)
    try:
        with urllib.request.urlopen(r, timeout=60) as resp:
            raw = resp.read().decode("utf-8")
    except urllib.error.HTTPError as e:
        raw = e.read().decode("utf-8")
        raise RuntimeError(f"HTTP {e.code} {path}: {raw}")
    return json.loads(raw) if raw else {}


def normalize(s: str) -> str:
    return re.sub(r"\s+", " ", (s or "").strip())


def build_prop(schema_prop: dict, value):
    t = schema_prop.get("type")
    if t == "title":
        return {"title": [{"type": "text", "text": {"content": str(value)}}]}
    if t == "rich_text":
        return {"rich_text": [{"type": "text", "text": {"content": str(value)}}]}
    if t == "number":
        return {"number": float(value) if value is not None else None}
    if t == "date":
        return {"date": {"start": str(value)}}
    if t == "checkbox":
        return {"checkbox": bool(value)}
    if t == "select":
        return {"select": {"name": str(value)}} if value is not None and str(value) != "" else {"select": None}
    if t == "status":
        return {"status": {"name": str(value)}} if value is not None and str(value) != "" else {"status": None}
    if t == "multi_select":
        # value can be list[str] or comma-separated string
        if isinstance(value, str):
            names = [v.strip() for v in value.split(",") if v.strip()]
        else:
            names = [str(v).strip() for v in (value or []) if str(v).strip()]
        return {"multi_select": [{"name": n} for n in names]}
    if t == "relation":
        # expects list of page ids
        ids = value if isinstance(value, list) else []
        return {"relation": [{"id": pid} for pid in ids]}
    # fallback
    return None


def require_ids(target: str, cfg: dict):
    t = IDS.get(target) or {}
    missing = []
    if not t.get("data_source_id"):
        missing.append(f"{target}.data_source_id")
    if not t.get("database_id"):
        missing.append(f"{target}.database_id")
    if missing:
        cfg_path = os.environ.get("DIY_PC_INGEST_CONFIG") or "~/.config/diy-pc-ingest/config.json"
        raise RuntimeError(
            "Missing Notion IDs in config: "
            + ", ".join(missing)
            + ". Set them in "
            + cfg_path
            + " (see references/config.example.json)."
        )


def get_schema(data_source_id: str) -> dict:
    return req("GET", f"/data_sources/{data_source_id}")


def query_by_title(data_source_id: str, title_prop: str, contains: str, page_size: int = 5) -> list[dict]:
    body = {
        "page_size": page_size,
        "filter": {"property": title_prop, "title": {"contains": contains}},
    }
    j = req("POST", f"/data_sources/{data_source_id}/query", body)
    return j.get("results", []) or []


def query_by_rich_text(data_source_id: str, prop: str, contains: str, page_size: int = 5) -> list[dict]:
    body = {
        "page_size": page_size,
        "filter": {"property": prop, "rich_text": {"contains": contains}},
    }
    j = req("POST", f"/data_sources/{data_source_id}/query", body)
    return j.get("results", []) or []


def _prop_plain_text(prop: dict) -> str:
    if not prop:
        return ""
    t = prop.get("type")
    if t in ("title", "rich_text"):
        arr = prop.get(t) or []
        return "".join([(x.get("plain_text") or "") for x in arr]).strip()
    return ""


def _prop_date_start(prop: dict) -> str | None:
    if not prop or prop.get("type") != "date":
        return None
    d = prop.get("date") or {}
    return d.get("start")


def _prop_number(prop: dict):
    if not prop or prop.get("type") != "number":
        return None
    return prop.get("number")


def find_existing(target: str, schema: dict, props_in: dict) -> dict | None:
    """Best-effort upsert matching.

    Primary keys are in IDS[target]['key'].

    Notion doesn't enforce unique constraints, so we implement matching here.

    Behavior:
    - If the configured key is composite (2+ properties) and all values are present,
      we query by the first property and then narrow in-memory by exact matches.
    - If the key is not composite or values are missing, we fall back to per-property
      matching (legacy behavior).

    If multiple rows match, return None (caller should avoid creation by providing a stronger key).
    """

    cfg = IDS[target]
    ds = cfg["data_source_id"]
    sch_props = schema.get("properties") or {}

    def get_value_from_row(row: dict, prop_name: str):
        props = row.get("properties") or {}
        prop = props.get(prop_name)
        if not prop:
            return None
        t = prop.get("type")
        if t in ("title", "rich_text"):
            return _prop_plain_text(prop)
        if t == "date":
            return _prop_date_start(prop)
        if t == "number":
            return _prop_number(prop)
        if t == "select":
            return (prop.get("select") or {}).get("name")
        if t == "status":
            return (prop.get("status") or {}).get("name")
        return None

    # 1) composite key handling (if all values present)
    key_props = list(cfg.get("key") or [])
    if len(key_props) >= 2 and all(props_in.get(k) for k in key_props):
        first = key_props[0]
        first_schema = sch_props.get(first) or {}
        first_type = first_schema.get("type")
        first_val = normalize(str(props_in.get(first)))
        if first_type == "title":
            hits = query_by_title(ds, first, first_val, page_size=25)
        elif first_type == "rich_text":
            hits = query_by_rich_text(ds, first, first_val, page_size=25)
        else:
            hits = []

        def matches(row: dict) -> bool:
            for k in key_props:
                want = props_in.get(k)
                if want is None or want == "":
                    return False
                got = get_value_from_row(row, k)
                # Normalize texty fields
                if isinstance(want, str):
                    want_n = normalize(want)
                else:
                    want_n = str(want)
                if isinstance(got, str):
                    got_n = normalize(got)
                else:
                    got_n = str(got) if got is not None else None
                if got_n != want_n:
                    return False
            return True

        narrowed = [r for r in hits if matches(r)]
        if len(narrowed) == 1:
            return narrowed[0]
        return None

    # 2) legacy: try key properties one-by-one (works for single-key tables)
    for key_prop in key_props:
        v = props_in.get(key_prop)
        if not v:
            continue
        v = normalize(str(v))
        if not v:
            continue
        schema_prop = sch_props.get(key_prop)
        if not schema_prop:
            continue
        t = schema_prop.get("type")
        if t == "rich_text":
            hits = query_by_rich_text(ds, key_prop, v, page_size=10)
        elif t == "title":
            hits = query_by_title(ds, key_prop, v, page_size=10)
        else:
            continue
        if len(hits) == 1:
            return hits[0]
        # If multiple, don't guess.

    # 2) storage-specific safe fallback: match by title + (optional) purchase date/price
    if target == "storage":
        title = props_in.get("Name") or props_in.get("名前")
        if not title:
            return None
        title = normalize(str(title))
        hits = query_by_title(ds, cfg["title_prop"], title, page_size=10)
        if not hits:
            return None

        # Optional disambiguation
        want_date = props_in.get("購入日")
        want_price = props_in.get("価格(円)")

        def ok(r: dict) -> bool:
            props = r.get("properties") or {}
            if want_date:
                got = _prop_date_start(props.get("購入日"))
                if got != str(want_date):
                    return False
            if want_price is not None:
                got = _prop_number(props.get("価格(円)"))
                try:
                    if got is None or float(got) != float(want_price):
                        return False
                except Exception:
                    return False
            return True

        narrowed = [r for r in hits if ok(r)]
        if len(narrowed) == 1:
            return narrowed[0]

        # If there is exactly one hit and it has empty serial, accept (post-fill pattern)
        if len(hits) == 1:
            props = hits[0].get("properties") or {}
            serial_plain = _prop_plain_text(props.get("シリアル"))
            if not serial_plain:
                return hits[0]

    return None


def build_patch(schema: dict, incoming: dict, existing_props: dict, overwrite: bool) -> dict:
    out = {}
    sch_props = schema.get("properties") or {}

    for k, v in incoming.items():
        if k not in sch_props:
            continue
        schema_prop = sch_props[k]
        # Only patch missing fields unless overwrite
        if not overwrite:
            ep = (existing_props or {}).get(k)
            if ep:
                et = ep.get("type")
                if et in ("rich_text", "title"):
                    arr = ep.get(et) or []
                    if any((x.get("plain_text") or "").strip() for x in arr):
                        continue
                elif et == "number" and ep.get("number") is not None:
                    continue
                elif et == "date" and (ep.get("date") or {}).get("start"):
                    continue
                elif et == "checkbox" and ep.get("checkbox") is True:
                    continue
                elif et == "select" and (ep.get("select") or {}).get("name"):
                    continue
                elif et == "status" and (ep.get("status") or {}).get("name"):
                    continue
                elif et == "multi_select" and (ep.get("multi_select") or []):
                    continue
                elif et == "relation" and (ep.get("relation") or []):
                    continue
        built = build_prop(schema_prop, v)
        if built is not None:
            out[k] = built

    return out


def create_page(target: str, schema: dict, title: str, properties: dict) -> dict:
    cfg = IDS[target]
    title_prop = cfg["title_prop"]
    sch_props = schema.get("properties") or {}

    out_props = {}
    if title:
        if title_prop in sch_props:
            out_props[title_prop] = build_prop(sch_props[title_prop], title)
        else:
            # fallback to Name
            if "Name" in sch_props:
                out_props["Name"] = build_prop(sch_props["Name"], title)

    for k, v in properties.items():
        if k == title_prop:
            continue
        if k not in sch_props:
            continue
        built = build_prop(sch_props[k], v)
        if built is not None:
            out_props[k] = built

    body = {
        "parent": {"database_id": cfg["database_id"]},
        "properties": out_props,
    }
    return req("POST", "/pages", body)


def main():
    records = [json.loads(line) for line in sys.stdin.read().splitlines() if line.strip()]
    if not records:
        print("NO_RECORDS")
        return

    cache_schema = {}

    summary = {"created": 0, "updated": 0, "skipped": 0, "errors": 0}
    outputs = []

    for rec in records:
        target = rec.get("target")
        if target not in IDS:
            summary["errors"] += 1
            outputs.append({"error": f"unknown target: {target}", "record": rec})
            continue

        # Ensure config contains the necessary Notion IDs
        require_ids(target, CONFIG)

        overwrite = bool(rec.get("overwrite", False))
        page_id = rec.get("page_id") or rec.get("id")
        archive = bool(rec.get("archive", False) or rec.get("archived", False))

        title = rec.get("title") or rec.get("properties", {}).get("Name") or rec.get("properties", {}).get("名前")
        props_in = rec.get("properties") or {}

        if target not in cache_schema:
            cache_schema[target] = get_schema(IDS[target]["data_source_id"])
        schema = cache_schema[target]

        # Escape hatch: update a specific page by id (used for manual cleanup / de-dup).
        if page_id:
            existing_page = req("GET", f"/pages/{page_id}")
            patch = build_patch(schema, props_in, existing_page.get("properties") or {}, overwrite)
            body = {}
            if patch:
                body["properties"] = patch
            if archive:
                body["archived"] = True
            if body:
                updated = req("PATCH", f"/pages/{page_id}", body)
                summary["updated"] += 1
                outputs.append({"action": "updated", "target": target, "id": updated.get("id"), "url": updated.get("url")})
            else:
                summary["skipped"] += 1
                outputs.append({"action": "skipped", "target": target, "id": existing_page.get("id"), "url": existing_page.get("url")})
            continue

        existing = find_existing(target, schema, props_in)
        if existing:
            patch = build_patch(schema, props_in, existing.get("properties") or {}, overwrite)
            if patch:
                updated = req("PATCH", f"/pages/{existing['id']}", {"properties": patch})
                summary["updated"] += 1
                outputs.append({"action": "updated", "target": target, "id": updated.get("id"), "url": updated.get("url")})
            else:
                summary["skipped"] += 1
                outputs.append({"action": "skipped", "target": target, "id": existing.get("id"), "url": existing.get("url")})
        else:
            created = create_page(target, schema, str(title or "(untitled)"), props_in)
            summary["created"] += 1
            outputs.append({"action": "created", "target": target, "id": created.get("id"), "url": created.get("url")})

        # Optional: mirror storage items into PCConfig as an installed component record.
        # This keeps a per-PC parts list in addition to the per-device storage table.
        if target == "storage" and rec.get("mirror_to_pcconfig"):
            pc = props_in.get("現在の接続先PC")
            purchase_date = props_in.get("購入日")
            name = props_in.get("Name")
            if not (pc and purchase_date and name):
                summary["skipped"] += 1
                outputs.append({"action": "skipped", "target": "pcconfig", "reason": "mirror_missing_fields", "need": ["現在の接続先PC", "購入日", "Name"], "got": {"現在の接続先PC": bool(pc), "購入日": bool(purchase_date), "Name": bool(name)}})
            else:
                pc_rec = {
                    "target": "pcconfig",
                    "title": str(name),
                    "properties": {
                        "PC": pc,
                        "Category": "ストレージ",
                        "Name": str(name),
                        "Purchase Date": str(purchase_date),
                        "Purchase Vendor": props_in.get("購入店"),
                        "Purchase Price": props_in.get("価格(円)"),
                        "Spec": f"S/N: {props_in.get('シリアル','')}",
                        "Installed": True,
                        "Active": True,
                        "Notes": "mirrored from storage",
                    },
                    "overwrite": False,
                }
                # Recurse through the same logic once (no further mirroring)
                pc_schema = cache_schema.get("pcconfig") or get_schema(IDS["pcconfig"]["data_source_id"])
                cache_schema["pcconfig"] = pc_schema
                pc_existing = find_existing("pcconfig", pc_schema, pc_rec["properties"])
                if pc_existing:
                    pc_patch = build_patch(pc_schema, pc_rec["properties"], pc_existing.get("properties") or {}, False)
                    if pc_patch:
                        pc_updated = req("PATCH", f"/pages/{pc_existing['id']}", {"properties": pc_patch})
                        summary["updated"] += 1
                        outputs.append({"action": "updated", "target": "pcconfig", "id": pc_updated.get("id"), "url": pc_updated.get("url"), "reason": "mirrored"})
                    else:
                        summary["skipped"] += 1
                        outputs.append({"action": "skipped", "target": "pcconfig", "id": pc_existing.get("id"), "url": pc_existing.get("url"), "reason": "mirrored_no_changes"})
                else:
                    pc_created = create_page("pcconfig", pc_schema, str(name), pc_rec["properties"])
                    summary["created"] += 1
                    outputs.append({"action": "created", "target": "pcconfig", "id": pc_created.get("id"), "url": pc_created.get("url"), "reason": "mirrored"})

    print(json.dumps({"summary": summary, "results": outputs}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
```

### scripts/bootstrap_config.js

```javascript
#!/usr/bin/env node
/**
 * bootstrap_config.js
 *
 * Create ~/.config/diy-pc-ingest/config.json by discovering Notion IDs via /v1/search.
 * Uses notion-api-automation/scripts/notionctl.mjs for Notion auth + API calls.
 * Ensure the target data sources are shared with the integration.
 *
 * Usage:
 *   node scripts/bootstrap_config.js
 *   node scripts/bootstrap_config.js --out ~/.config/diy-pc-ingest/config.json
 *   node scripts/bootstrap_config.js --names pcconfig=PCConfig pcinput=PCInput storage=ストレージ enclosure=エンクロージャー
 */

const fs = require('fs');
const os = require('os');
const path = require('path');
const { execFileSync } = require('node:child_process');

const NOTION_VERSION = process.env.NOTION_VERSION || '2025-09-03';
const NOTIONCTL_PATH = path.resolve(__dirname, '..', '..', 'notion-api-automation', 'scripts', 'notionctl.mjs');

function die(msg, code = 1) {
  process.stderr.write(String(msg) + '\n');
  process.exit(code);
}

async function req(method, p, body) {
  const apiPath = String(p).startsWith('/v1/') ? String(p) : `/v1${String(p).startsWith('/') ? '' : '/'}${String(p)}`;
  const args = [
    NOTIONCTL_PATH,
    'api',
    '--compact',
    '--method', String(method).toUpperCase(),
    '--path', apiPath,
  ];
  if (body !== undefined) args.push('--body-json', JSON.stringify(body));

  const env = {
    PATH: process.env.PATH || '',
    HOME: process.env.HOME || '',
    LANG: process.env.LANG || 'C.UTF-8',
    LC_ALL: process.env.LC_ALL || '',
    LC_CTYPE: process.env.LC_CTYPE || '',
    SYSTEMROOT: process.env.SYSTEMROOT || '',
    WINDIR: process.env.WINDIR || '',
    NOTION_VERSION,
  };
  for (const k of ['NOTION_API_KEY', 'NOTION_TOKEN', 'NOTION_API_KEY_FILE']) {
    if (process.env[k]) env[k] = process.env[k];
  }
  const out = execFileSync('node', args, { encoding: 'utf-8', env }).trim();
  const obj = out ? JSON.parse(out) : {};
  if (!obj.ok) throw new Error(`notionctl api not ok: ${out}`);
  return obj.result || {};
}

function plainTitle(obj) {
  const t = obj?.title || [];
  return t.map(x => x?.plain_text || '').join('').trim();
}

async function searchDataSources(query) {
  const body = { query, page_size: 50 };
  const j = await req('POST', '/search', body);
  const results = j.results || [];
  return results.filter(r => r && r.object === 'data_source');
}

async function resolveOneByName(wantName) {
  const hits = await searchDataSources(wantName);
  // Prefer exact title match
  const exact = hits.filter(h => plainTitle(h) === wantName);
  const cand = exact.length ? exact : hits;

  if (cand.length === 0) {
    die(`Notion data source not found via search: ${wantName}\n- Ensure the database is shared with your integration (Connect to).\n- Or rename it to match, or pass --names to adjust.`);
  }
  if (cand.length > 1) {
    const lines = cand.slice(0, 10).map(h => `- ${plainTitle(h)} (data_source_id=${h.id})`).join('\n');
    die(`Multiple matches for data source name: ${wantName}\n${lines}\nPlease disambiguate by renaming the DB or refining --names.`);
  }

  const ds = cand[0];
  const dsFull = await req('GET', `/data_sources/${ds.id}`);
  const databaseId = dsFull?.database_id;
  if (!databaseId) {
    die(`Could not resolve database_id for data_source_id=${ds.id}. Notion API response missing database_id.`);
  }
  return { data_source_id: ds.id, database_id: databaseId, title: plainTitle(ds) };
}

function parseArgs(argv) {
  const out = {
    outPath: path.join(os.homedir(), '.config', 'diy-pc-ingest', 'config.json'),
    names: {
      pcconfig: 'PCConfig',
      pcinput: 'PCInput',
      storage: 'ストレージ',
      enclosure: 'エンクロージャー',
    },
  };

  const args = argv.slice(2);
  for (let i = 0; i < args.length; i++) {
    const a = args[i];
    if (a === '--out') {
      out.outPath = args[++i];
      continue;
    }
    if (a === '--names') {
      // consume until next -- or end
      while (i + 1 < args.length && !args[i + 1].startsWith('--')) {
        const kv = args[++i];
        const [k, ...rest] = kv.split('=');
        const v = rest.join('=');
        if (!k || !v) die(`Invalid --names entry: ${kv}`);
        if (!(k in out.names)) die(`Unknown target for --names: ${k} (expected one of: pcconfig, pcinput, storage, enclosure)`);
        out.names[k] = v;
      }
      continue;
    }
    if (a === '--help' || a === '-h') {
      console.log('Usage: node scripts/bootstrap_config.js [--out PATH] [--names pcconfig=... pcinput=... storage=... enclosure=...]');
      process.exit(0);
    }
    die(`Unknown arg: ${a}`);
  }
  return out;
}

async function main() {
  const { outPath, names } = parseArgs(process.argv);

  const pcconfig = await resolveOneByName(names.pcconfig);
  const pcinput = await resolveOneByName(names.pcinput);
  const storage = await resolveOneByName(names.storage);
  const enclosure = await resolveOneByName(names.enclosure);

  const config = {
    notion: {
      version: NOTION_VERSION,
      targets: {
        pcconfig: { data_source_id: pcconfig.data_source_id, database_id: pcconfig.database_id, title_prop: 'Name', key: ['Name', 'Purchase Date'] },
        pcinput: { data_source_id: pcinput.data_source_id, database_id: pcinput.database_id, title_prop: '名前', key: ['型番', 'Serial', '名前'] },
        storage: { data_source_id: storage.data_source_id, database_id: storage.database_id, title_prop: 'Name', key: ['シリアル'] },
        enclosure: { data_source_id: enclosure.data_source_id, database_id: enclosure.database_id, title_prop: 'Name', key: ['取り外し表示名', 'Name'] },
      },
    },
  };

  const dir = path.dirname(outPath);
  fs.mkdirSync(dir, { recursive: true });
  fs.writeFileSync(outPath, JSON.stringify(config, null, 2), 'utf-8');

  console.log(JSON.stringify({
    ok: true,
    out: outPath,
    resolved: {
      pcconfig: { name: pcconfig.title, data_source_id: pcconfig.data_source_id, database_id: pcconfig.database_id },
      pcinput: { name: pcinput.title, data_source_id: pcinput.data_source_id, database_id: pcinput.database_id },
      storage: { name: storage.title, data_source_id: storage.data_source_id, database_id: storage.database_id },
      enclosure: { name: enclosure.title, data_source_id: enclosure.data_source_id, database_id: enclosure.database_id },
    }
  }, null, 2));
}

main().catch(err => die(err?.stack || err?.message || String(err)));
```

### scripts/notion_apply_records.js

```javascript
#!/usr/bin/env node
/**
 * Apply JSONL records to DIY_PC Notion tables (JS version).
 *
 * This is a port of notion_apply_records.py. It is intentionally deterministic:
 * - reads JSONL from stdin
 * - upserts by configured keys
 * - patches only missing fields unless overwrite=true
 *
 * Config:
 * - DIY_PC_INGEST_CONFIG (path) OR ~/.config/diy-pc-ingest/config.json
 * - Notion auth/API is delegated to notion-api-automation/scripts/notionctl.mjs
 * - Notion version: NOTION_VERSION env or default 2025-09-03
 */

const fs = require('fs');
const os = require('os');
const path = require('path');
const { execFileSync } = require('node:child_process');

const DEFAULT_NOTION_VERSION = '2025-09-03';
const NOTIONCTL_PATH = path.resolve(__dirname, '..', '..', 'notion-api-automation', 'scripts', 'notionctl.mjs');

function die(msg) {
  process.stderr.write(String(msg) + '\n');
  process.exit(1);
}

function readJsonFile(p) {
  try {
    return JSON.parse(fs.readFileSync(p, 'utf-8'));
  } catch {
    return null;
  }
}


async function bootstrapConfig(outPath) {
  // Inline bootstrap (same behavior as scripts/bootstrap_config.js) to keep a single entrypoint.
  const names = {
    pcconfig: 'PCConfig',
    pcinput: 'PCInput',
    storage: 'ストレージ',
    enclosure: 'エンクロージャー',
  };

  async function searchDataSources(query) {
    const j = await notionReq({}, 'POST', '/search', { query, page_size: 50 });
    const results = j.results || [];
    return results.filter(r => r && r.object === 'data_source');
  }

  function plainTitle(obj) {
    const t = obj?.title || [];
    return t.map(x => x?.plain_text || '').join('').trim();
  }

  async function resolveOneByName(wantName) {
    const hits = await searchDataSources(wantName);
    const exact = hits.filter(h => plainTitle(h) === wantName);
    const cand = exact.length ? exact : hits;

    if (cand.length === 0) {
      die(`Notion data source not found via search: ${wantName}\n- Ensure the database is shared with your integration (Connect to).`);
    }
    if (cand.length > 1) {
      const lines = cand.slice(0, 10).map(h => `- ${plainTitle(h)} (data_source_id=${h.id})`).join('\n');
      die(`Multiple matches for data source name: ${wantName}\n${lines}\nPlease disambiguate by renaming the DB.`);
    }

    const ds = cand[0];
    const dsFull = await notionReq({}, 'GET', `/data_sources/${ds.id}`);
    const databaseId = dsFull?.database_id;
    if (!databaseId) die(`Could not resolve database_id for data_source_id=${ds.id}`);
    return { data_source_id: ds.id, database_id: databaseId, title: plainTitle(ds) };
  }

  const pcconfig = await resolveOneByName(names.pcconfig);
  const pcinput = await resolveOneByName(names.pcinput);
  const storage = await resolveOneByName(names.storage);
  const enclosure = await resolveOneByName(names.enclosure);

  const config = {
    notion: {
      version: process.env.NOTION_VERSION || '2025-09-03',
      targets: {
        pcconfig: { data_source_id: pcconfig.data_source_id, database_id: pcconfig.database_id, title_prop: 'Name', key: ['Name', 'Purchase Date'] },
        pcinput: { data_source_id: pcinput.data_source_id, database_id: pcinput.database_id, title_prop: '名前', key: ['型番', 'Serial', '名前'] },
        storage: { data_source_id: storage.data_source_id, database_id: storage.database_id, title_prop: 'Name', key: ['シリアル'] },
        enclosure: { data_source_id: enclosure.data_source_id, database_id: enclosure.database_id, title_prop: 'Name', key: ['取り外し表示名', 'Name'] },
      },
    },
  };

  fs.mkdirSync(path.dirname(outPath), { recursive: true });
  fs.writeFileSync(outPath, JSON.stringify(config, null, 2), 'utf-8');
  return config;
}
async function loadConfig() {
  let p = process.env.DIY_PC_INGEST_CONFIG;
  if (!p) p = path.join(os.homedir(), '.config', 'diy-pc-ingest', 'config.json');
  if (!fs.existsSync(p)) {
    const allowBootstrap = String(process.env.DIY_PC_INGEST_BOOTSTRAP || '').trim() === '1';
    if (!allowBootstrap) {
      throw new Error(
        `config not found: ${p}\n` +
        `Create it manually from references/config.example.json, or run bootstrap explicitly:\n` +
        `DIY_PC_INGEST_BOOTSTRAP=1 node skills/diy-pc-ingest/scripts/notion_apply_records.js < records.jsonl`
      );
    }
    const cfg = await bootstrapConfig(p);
    return cfg;
  }
  return readJsonFile(p) || {};
}

function notionVersion(cfg) {
  return (cfg?.notion?.version || process.env.NOTION_VERSION || DEFAULT_NOTION_VERSION).trim();
}

function idsFromConfig(cfg) {
  const t = cfg?.notion?.targets || {};
  // Public-safe default structure: users must fill IDs.
  const defaults = {
    pcconfig: { data_source_id: null, database_id: null, title_prop: 'Name', key: ['Name', 'Purchase Date'] },
    pcinput: { data_source_id: null, database_id: null, title_prop: '名前', key: ['型番', 'Serial', '名前'] },
    storage: { data_source_id: null, database_id: null, title_prop: 'Name', key: ['シリアル'] },
    enclosure: { data_source_id: null, database_id: null, title_prop: 'Name', key: ['取り外し表示名', 'Name'] },
  };

  const out = { ...defaults };
  for (const [k, v] of Object.entries(t)) {
    if (!v || typeof v !== 'object') continue;
    out[k] = {
      data_source_id: v.data_source_id ?? out[k]?.data_source_id ?? null,
      database_id: v.database_id ?? out[k]?.database_id ?? null,
      title_prop: v.title_prop ?? out[k]?.title_prop ?? 'Name',
      key: Array.isArray(v.key) ? v.key : (out[k]?.key ?? []),
    };
  }
  return out;
}

function safeEnv(extra = {}) {
  const env = {
    PATH: process.env.PATH || '',
    HOME: process.env.HOME || '',
    LANG: process.env.LANG || 'C.UTF-8',
    LC_ALL: process.env.LC_ALL || '',
    LC_CTYPE: process.env.LC_CTYPE || '',
    SYSTEMROOT: process.env.SYSTEMROOT || '',
    WINDIR: process.env.WINDIR || '',
  };
  for (const k of ['NOTION_API_KEY', 'NOTION_TOKEN', 'NOTION_API_KEY_FILE']) {
    if (process.env[k]) env[k] = process.env[k];
  }
  return { ...env, ...extra };
}

async function notionReq(cfg, method, apiPath, body) {
  const p = String(apiPath).startsWith('/v1/') ? String(apiPath) : `/v1${String(apiPath).startsWith('/') ? '' : '/'}${String(apiPath)}`;
  const args = [
    NOTIONCTL_PATH,
    'api',
    '--compact',
    '--method', String(method).toUpperCase(),
    '--path', p,
  ];
  if (body !== undefined && body !== null) args.push('--body-json', JSON.stringify(body));

  const env = safeEnv({ NOTION_VERSION: notionVersion(cfg) });

  const out = execFileSync('node', args, { encoding: 'utf-8', env }).trim();
  const obj = out ? JSON.parse(out) : {};
  if (!obj.ok) throw new Error(`notionctl api not ok: ${out}`);
  return obj.result || {};
}

function normalize(s) {
  return String(s ?? '').trim().replace(/\s+/g, ' ');
}

function propPlainText(prop) {
  if (!prop) return '';
  const t = prop.type;
  if (t === 'title' || t === 'rich_text') {
    const arr = prop[t] || [];
    return arr.map(x => x?.plain_text || '').join('').trim();
  }
  return '';
}

function propDateStart(prop) {
  if (!prop || prop.type !== 'date') return null;
  return prop.date?.start ?? null;
}

function propNumber(prop) {
  if (!prop || prop.type !== 'number') return null;
  return prop.number;
}

function getValueFromRow(row, propName) {
  const props = row?.properties || {};
  const p = props[propName];
  if (!p) return null;
  const t = p.type;
  if (t === 'title' || t === 'rich_text') return propPlainText(p);
  if (t === 'date') return propDateStart(p);
  if (t === 'number') return propNumber(p);
  if (t === 'select') return p.select?.name ?? null;
  if (t === 'status') return p.status?.name ?? null;
  if (t === 'url') return p.url ?? null;
  return null;
}

async function queryByTitle(cfg, dataSourceId, titleProp, contains, pageSize = 10) {
  const body = { page_size: pageSize, filter: { property: titleProp, title: { contains } } };
  const j = await notionReq(cfg, 'POST', `/data_sources/${dataSourceId}/query`, body);
  return j.results || [];
}

async function queryByRichText(cfg, dataSourceId, prop, contains, pageSize = 10) {
  const body = { page_size: pageSize, filter: { property: prop, rich_text: { contains } } };
  const j = await notionReq(cfg, 'POST', `/data_sources/${dataSourceId}/query`, body);
  return j.results || [];
}

function buildProp(schemaProp, value) {
  const t = schemaProp?.type;
  if (!t) return null;

  if (t === 'title') {
    return { title: [{ type: 'text', text: { content: String(value) } }] };
  }
  if (t === 'rich_text') {
    return { rich_text: [{ type: 'text', text: { content: String(value) } }] };
  }
  if (t === 'number') {
    if (value === null || value === undefined || value === '') return { number: null };
    return { number: Number(value) };
  }
  if (t === 'date') {
    if (!value) return { date: null };
    return { date: { start: String(value) } };
  }
  if (t === 'checkbox') {
    return { checkbox: Boolean(value) };
  }
  if (t === 'select') {
    if (value === null || value === undefined || String(value).trim() === '') return { select: null };
    return { select: { name: String(value) } };
  }
  if (t === 'status') {
    if (value === null || value === undefined || String(value).trim() === '') return { status: null };
    return { status: { name: String(value) } };
  }
  if (t === 'multi_select') {
    let names = [];
    if (Array.isArray(value)) names = value.map(v => String(v).trim()).filter(Boolean);
    else if (typeof value === 'string') names = value.split(',').map(v => v.trim()).filter(Boolean);
    return { multi_select: names.map(n => ({ name: n })) };
  }
  if (t === 'relation') {
    const ids = Array.isArray(value) ? value : [];
    return { relation: ids.map(pid => ({ id: pid })) };
  }
  if (t === 'url') {
    if (!value) return { url: null };
    return { url: String(value) };
  }

  return null;
}

function patchSkipsExisting(ep) {
  if (!ep) return false;
  const et = ep.type;
  if (et === 'rich_text' || et === 'title') {
    const arr = ep[et] || [];
    return arr.some(x => (x?.plain_text || '').trim());
  }
  if (et === 'number') return ep.number !== null && ep.number !== undefined;
  if (et === 'date') return Boolean(ep.date?.start);
  if (et === 'checkbox') return ep.checkbox === true;
  if (et === 'select') return Boolean(ep.select?.name);
  if (et === 'status') return Boolean(ep.status?.name);
  if (et === 'multi_select') return (ep.multi_select || []).length > 0;
  if (et === 'relation') return (ep.relation || []).length > 0;
  if (et === 'url') return Boolean(ep.url);
  return false;
}

function buildPatch(schema, incoming, existingProps, overwrite) {
  const out = {};
  const schProps = schema?.properties || {};

  for (const [k, v] of Object.entries(incoming || {})) {
    if (!(k in schProps)) continue;
    const schemaProp = schProps[k];

    if (!overwrite) {
      const ep = existingProps?.[k];
      if (patchSkipsExisting(ep)) continue;
    }

    const built = buildProp(schemaProp, v);
    if (built !== null) out[k] = built;
  }

  return out;
}

async function findExisting(cfg, ids, target, schema, propsIn) {
  const tcfg = ids[target];
  const ds = tcfg.data_source_id;
  const schProps = schema?.properties || {};
  const keyProps = Array.from(tcfg.key || []);

  // composite key
  if (keyProps.length >= 2 && keyProps.every(k => propsIn?.[k])) {
    const first = keyProps[0];
    const firstSchema = schProps[first] || {};
    const firstType = firstSchema.type;
    const firstVal = normalize(propsIn[first]);

    let hits = [];
    if (firstType === 'title') hits = await queryByTitle(cfg, ds, first, firstVal, 25);
    else if (firstType === 'rich_text') hits = await queryByRichText(cfg, ds, first, firstVal, 25);

    const narrowed = hits.filter(row => {
      for (const k of keyProps) {
        const wantRaw = propsIn[k];
        if (wantRaw === null || wantRaw === undefined || wantRaw === '') return false;
        const got = getValueFromRow(row, k);
        const want = typeof wantRaw === 'string' ? normalize(wantRaw) : String(wantRaw);
        const gotN = typeof got === 'string' ? normalize(got) : (got === null || got === undefined ? null : String(got));
        if (gotN !== want) return false;
      }
      return true;
    });

    if (narrowed.length === 1) return narrowed[0];
    return null;
  }

  // single-key legacy
  for (const keyProp of keyProps) {
    const v0 = propsIn?.[keyProp];
    if (!v0) continue;
    const v = normalize(v0);
    if (!v) continue;
    const schemaProp = schProps[keyProp];
    if (!schemaProp) continue;

    let hits = [];
    if (schemaProp.type === 'rich_text') hits = await queryByRichText(cfg, ds, keyProp, v, 10);
    else if (schemaProp.type === 'title') hits = await queryByTitle(cfg, ds, keyProp, v, 10);

    if (hits.length === 1) return hits[0];
  }

  // storage safe fallback: title + (optional) purchase date/price
  if (target === 'storage') {
    const title = propsIn?.Name || propsIn?.名前;
    if (!title) return null;
    const titleN = normalize(title);
    const hits = await queryByTitle(cfg, ds, tcfg.title_prop, titleN, 10);
    if (!hits || hits.length === 0) return null;

    const wantDate = propsIn?.['購入日'];
    const wantPrice = propsIn?.['価格(円)'];

    function ok(row) {
      const props = row?.properties || {};
      if (wantDate) {
        const got = propDateStart(props['購入日']);
        if (String(got) !== String(wantDate)) return false;
      }
      if (wantPrice !== null && wantPrice !== undefined) {
        const got = propNumber(props['価格(円)']);
        if (got === null || got === undefined) return false;
        if (Number(got) !== Number(wantPrice)) return false;
      }
      return true;
    }

    const narrowed = hits.filter(ok);
    if (narrowed.length === 1) return narrowed[0];

    if (hits.length === 1) {
      const serial = propPlainText((hits[0].properties || {})['シリアル']);
      if (!serial) return hits[0];
    }
  }

  return null;
}

async function createPage(cfg, ids, target, schema, title, properties) {
  const tcfg = ids[target];
  const titleProp = tcfg.title_prop;
  const schProps = schema?.properties || {};

  const outProps = {};
  if (title) {
    if (schProps[titleProp]) outProps[titleProp] = buildProp(schProps[titleProp], title);
    else if (schProps['Name']) outProps['Name'] = buildProp(schProps['Name'], title);
  }

  for (const [k, v] of Object.entries(properties || {})) {
    if (k === titleProp) continue;
    if (!(k in schProps)) continue;
    const built = buildProp(schProps[k], v);
    if (built !== null) outProps[k] = built;
  }

  const body = { parent: { database_id: tcfg.database_id }, properties: outProps };
  return await notionReq(cfg, 'POST', '/pages', body);
}

function requireIds(cfg, ids, target) {
  const t = ids[target] || {};
  const missing = [];
  if (!t.data_source_id) missing.push(`${target}.data_source_id`);
  if (!t.database_id) missing.push(`${target}.database_id`);
  if (missing.length) {
    const cfgPath = process.env.DIY_PC_INGEST_CONFIG || '~/.config/diy-pc-ingest/config.json';
    die(`Missing Notion IDs in config: ${missing.join(', ')}. Set them in ${cfgPath} (see references/config.example.json).`);
  }
}

async function main() {
  const cfg = await loadConfig();
  const ids = idsFromConfig(cfg);

  const raw = fs.readFileSync(0, 'utf-8');
  const lines = raw.split(/\r?\n/).map(s => s.trim()).filter(Boolean);
  if (!lines.length) {
    console.log('NO_RECORDS');
    return;
  }

  const records = lines.map(l => JSON.parse(l));
  const cacheSchema = {};

  const summary = { created: 0, updated: 0, skipped: 0, errors: 0 };
  const results = [];

  for (const rec of records) {
    const target = rec.target;
    if (!ids[target]) {
      summary.errors += 1;
      results.push({ error: `unknown target: ${target}`, record: rec });
      continue;
    }

    requireIds(cfg, ids, target);

    const overwrite = Boolean(rec.overwrite);
    const pageId = rec.page_id || rec.id;
    const archive = Boolean(rec.archive || rec.archived);

    if (!cacheSchema[target]) {
      cacheSchema[target] = await notionReq(cfg, 'GET', `/data_sources/${ids[target].data_source_id}`);
    }
    const schema = cacheSchema[target];

    const title = rec.title || rec.properties?.Name || rec.properties?.名前;
    const propsIn = rec.properties || {};

    // direct page update
    if (pageId) {
      const existingPage = await notionReq(cfg, 'GET', `/pages/${pageId}`);
      const patch = buildPatch(schema, propsIn, existingPage.properties || {}, overwrite);
      const body = {};
      if (Object.keys(patch).length) body.properties = patch;
      if (archive) body.archived = true;

      if (Object.keys(body).length) {
        const updated = await notionReq(cfg, 'PATCH', `/pages/${pageId}`, body);
        summary.updated += 1;
        results.push({ action: 'updated', target, id: updated.id, url: updated.url });
      } else {
        summary.skipped += 1;
        results.push({ action: 'skipped', target, id: existingPage.id, url: existingPage.url });
      }
      continue;
    }

    const existing = await findExisting(cfg, ids, target, schema, propsIn);
    if (existing) {
      const patch = buildPatch(schema, propsIn, existing.properties || {}, overwrite);
      if (Object.keys(patch).length) {
        const updated = await notionReq(cfg, 'PATCH', `/pages/${existing.id}`, { properties: patch });
        summary.updated += 1;
        results.push({ action: 'updated', target, id: updated.id, url: updated.url });
      } else {
        summary.skipped += 1;
        results.push({ action: 'skipped', target, id: existing.id, url: existing.url });
      }
    } else {
      const created = await createPage(cfg, ids, target, schema, String(title || '(untitled)'), propsIn);
      summary.created += 1;
      results.push({ action: 'created', target, id: created.id, url: created.url });
    }

    // mirror storage -> pcconfig
    if (target === 'storage' && rec.mirror_to_pcconfig) {
      const pc = propsIn['現在の接続先PC'];
      const purchaseDate = propsIn['購入日'];
      const name = propsIn['Name'];
      if (!(pc && purchaseDate && name)) {
        summary.skipped += 1;
        results.push({ action: 'skipped', target: 'pcconfig', reason: 'mirror_missing_fields' });
      } else {
        requireIds(cfg, ids, 'pcconfig');
        if (!cacheSchema.pcconfig) {
          cacheSchema.pcconfig = await notionReq(cfg, 'GET', `/data_sources/${ids.pcconfig.data_source_id}`);
        }
        const pcSchema = cacheSchema.pcconfig;
        const pcProps = {
          PC: pc,
          Category: 'ストレージ',
          Name: String(name),
          'Purchase Date': String(purchaseDate),
          'Purchase Vendor': propsIn['購入店'],
          'Purchase Price': propsIn['価格(円)'],
          Spec: `S/N: ${propsIn['シリアル'] || ''}`,
          Installed: true,
          Active: true,
          Notes: 'mirrored from storage',
        };
        const pcExisting = await findExisting(cfg, ids, 'pcconfig', pcSchema, pcProps);
        if (pcExisting) {
          const pcPatch = buildPatch(pcSchema, pcProps, pcExisting.properties || {}, false);
          if (Object.keys(pcPatch).length) {
            const pcUpdated = await notionReq(cfg, 'PATCH', `/pages/${pcExisting.id}`, { properties: pcPatch });
            summary.updated += 1;
            results.push({ action: 'updated', target: 'pcconfig', id: pcUpdated.id, url: pcUpdated.url, reason: 'mirrored' });
          } else {
            summary.skipped += 1;
            results.push({ action: 'skipped', target: 'pcconfig', id: pcExisting.id, url: pcExisting.url, reason: 'mirrored_no_changes' });
          }
        } else {
          const pcCreated = await createPage(cfg, ids, 'pcconfig', pcSchema, String(name), pcProps);
          summary.created += 1;
          results.push({ action: 'created', target: 'pcconfig', id: pcCreated.id, url: pcCreated.url, reason: 'mirrored' });
        }
      }
    }
  }

  console.log(JSON.stringify({ summary, results }, null, 2));
}

main().catch(err => {
  process.stderr.write(String(err?.message || err) + '\n');
  process.exit(1);
});
```

