---
name: siyuan-task
description: Manage tasks in SiYuan Note via its HTTP API. Create, query, update, and organize tasks stored in the 任务清单 document (with a TASK database) and sub-documents for related materials. Use when the user mentions SiYuan, task management, or needs to track work items.
compatibility: Requires Python 3.7+ and network access to SiYuan Note instance.
metadata:
  author: walter
  version: "1.0"
allowed-tools: Bash(python3:*)
---

# SiYuan Note Task Management

Manage tasks in SiYuan Note (思源笔记) via Python scripts. All connection settings are in `config.env` — modify that file when the SiYuan instance address or credentials change.

## Configuration

Edit `config.env` in the skill root directory. Only 3 items need manual configuration:

```env
SIYUAN_API_URL=http://100.64.0.11:52487
SIYUAN_API_TOKEN=xxxxxxxxxxxxxxxx
SIYUAN_NOTEBOOK_NAME=work
```

Note: `SIYUAN_NOTEBOOK_ID` is auto-resolved from `SIYUAN_NOTEBOOK_NAME` at runtime. You can still set it explicitly to skip the lookup.

Then run `init` to auto-create the database and write remaining config:

```bash
cd <skill_root>/scripts
python3 task_ops.py init
```

This creates the 任务清单 document, the TASK database, all columns, and writes AV_ID / COL_* IDs back to `config.env` automatically. If the 任务清单 document already contains a TASK database (e.g. copied from another notebook), `init` will detect and reuse it instead of creating a duplicate.

## Task Data Model

Tasks are stored as rows in a **TASK database (Attribute View)** block inside the 任务清单 document. Each row has these columns:

| Column | Chinese | Type | Values / Colors |
|--------|---------|------|-----------------|
| 主键 | 任务名称 | block | Primary key — task name |
| 任务内容 | 任务内容 | text | Task description / details (what the task is about) |
| 相关方 | 相关方 | text | Free text |
| 重要程度 | 重要程度 | select | 高(红) / 中(绿) / 低(灰) |
| 紧急程度 | 紧急程度 | select | 高(红) / 中(绿) / 低(灰) |
| 状态 | 状态 | select | 未开始(灰) / 进行中(绿) / 结束(红) / 挂起(蓝) |
| 备注 | 备注 | text | Extra notes / supplementary remarks (not the main task info) |
| 创建时间 | 创建时间 | created | Auto |
| 开始时间 | 开始时间 | date | Timestamp |
| 结束时间 | 结束时间 | date | Timestamp |
| 更新时间 | 更新时间 | updated | Auto |

Database IDs (auto-generated in `config.env` by `init` command):
- `AV_ID` — Attribute View ID
- `AV_BLOCK_ID` — AV block ID
- `COL_*` — Column IDs for each field

Each task automatically gets a sub-document under `/任务清单/{task_name}` with this template:

```markdown
# 任务描述

# 任务附件

# 下一步
```

The sub-document name always matches the task name. The task's primary key in the database is linked to the sub-document (non-detached), showing a document icon. Renaming a task also renames its sub-document. Deleting a task also deletes its sub-document.

## Scripts

All scripts are in the `scripts/` directory. Run from that directory:

```bash
cd <skill_root>/scripts
```

### siyuan_api.py — Base API Client

Low-level client wrapping all SiYuan HTTP API endpoints. Used by `task_ops.py` internally. Can also be imported directly for custom operations:

```python
from siyuan_api import SiYuanClient
client = SiYuanClient()
result = client.sql_query("SELECT * FROM blocks WHERE type = 'd' LIMIT 5")
```

Key methods: `sql_query`, `create_doc`, `append_block`, `update_block`, `delete_block`, `set_block_attrs`, `get_block_attrs`, `get_child_blocks`, `get_block_kramdown`, `export_md`, `upload_asset`, `push_msg`. See `references/API.md` for full SiYuan API reference.

### task_ops.py — Task CRUD Operations

High-level CLI for task management. All commands output JSON.

**Create a task** (auto-creates sub-document with template):

```bash
python3 task_ops.py create "任务名称" content="任务内容" importance="高" urgency="中" notes="备注信息"
```

Parameter mapping:
- `content` → 任务内容 (task description / main information about the task)
- `notes` → 备注 (supplementary remarks, not the main task info)
- `stakeholders` → 相关方
- `importance` → 重要程度 (高/中/低)
- `urgency` → 紧急程度 (高/中/低)
- `status` → 状态 (default: 未开始)

**List all tasks:**

```bash
python3 task_ops.py list
```

**Find tasks by status:**

```bash
python3 task_ops.py find "进行中"
```

**Change task status** (pass row_id from `list` output):

```bash
python3 task_ops.py start <row_id>
python3 task_ops.py complete <row_id>
python3 task_ops.py suspend <row_id>
```

**Rename a task** (also renames sub-document):

```bash
python3 task_ops.py rename <row_id> "新名称"
```

**Attach image to task sub-document** (uploads file and inserts into section):

```bash
python3 task_ops.py attach-image <row_id> /path/to/image.png
python3 task_ops.py attach-image <row_id> /path/to/image.png section="任务描述"
```

Default section is `任务附件`. On macOS, save clipboard image first: `osascript -e 'set png to (the clipboard as «class PNGf»)' -e 'set f to open for access (POSIX file "/tmp/clip.png") with write permission' -e 'write png to f' -e 'close access f'`

**List sub-documents:**

```bash
python3 task_ops.py list-docs
```

**Delete a task** (also deletes sub-document):

```bash
python3 task_ops.py delete <row_id>
```

**Migrate database** (apply schema changes and reorder columns):

```bash
python3 task_ops.py migrate
```

## Programmatic Usage

For complex workflows, import `TaskManager` directly in Python:

```python
import sys; sys.path.insert(0, "<skill_root>/scripts")
from task_ops import TaskManager

tm = TaskManager()

# Create task (auto-creates sub-document with template)
result = tm.create_task("实现用户登录", content="OAuth2 集成", importance="高", urgency="高")
row_id = result["row_id"]
doc_id = result["doc_id"]

# Rename task (also renames sub-document)
tm.rename_task(row_id, "实现OAuth2登录")

# Status transitions
tm.start_task(row_id)
tm.complete_task(row_id)

# Delete task (also deletes sub-document)
tm.delete_task(row_id)

# Attach image to task sub-document (default section: 任务附件)
tm.attach_image_to_task(row_id, "/path/to/image.png")
tm.attach_image_to_task(row_id, "/path/to/image.png", section="任务描述")
```

## Important Notes

1. The 任务清单 document and TASK database are auto-created on first use
2. Tasks are stored as database rows (Attribute View), not plain blocks
3. `row_id` from `list` output is used for all update/delete operations
4. `创建时间` and `更新时间` columns are auto-managed by SiYuan
5. Block references use SiYuan format: `((<block_id> "anchor text"))`
6. All API responses have `code` field — `0` means success

## [Additional Markdown]

### references/API.md

# SiYuan Note API Reference

Complete API reference for the SiYuan Note HTTP API used by this skill.

## General

- All endpoints use **POST** method with JSON body
- Header: `Content-Type: application/json`
- Header: `Authorization: Token <api_token>`
- Response format: `{"code": 0, "msg": "", "data": {}}`
- `code = 0` means success; non-zero means error

## Notebooks

| Endpoint | Params | Returns |
|----------|--------|---------|
| `/api/notebook/lsNotebooks` | None | `data.notebooks[]` with `id`, `name`, `closed` |
| `/api/notebook/createNotebook` | `{"name": "..."}` | `data.notebook` object |
| `/api/notebook/renameNotebook` | `{"notebook": "<id>", "name": "..."}` | null |
| `/api/notebook/removeNotebook` | `{"notebook": "<id>"}` | null |

## Documents

| Endpoint | Params | Returns |
|----------|--------|---------|
| `/api/filetree/createDocWithMd` | `{"notebook": "<id>", "path": "/foo/bar", "markdown": "..."}` | `data` = doc ID |
| `/api/filetree/renameDocByID` | `{"id": "<doc_id>", "title": "..."}` | null |
| `/api/filetree/removeDocByID` | `{"id": "<doc_id>"}` | null |
| `/api/filetree/getHPathByID` | `{"id": "<block_id>"}` | `data` = human-readable path |
| `/api/filetree/getPathByID` | `{"id": "<block_id>"}` | `data.notebook`, `data.path` |
| `/api/filetree/getIDsByHPath` | `{"path": "/foo/bar", "notebook": "<id>"}` | `data[]` = doc IDs |

Notes:
- `path` in `createDocWithMd` starts with `/`, levels separated by `/` (corresponds to hpath)
- Repeated calls with same path will NOT overwrite existing documents

## Blocks

| Endpoint | Params | Returns |
|----------|--------|---------|
| `/api/block/appendBlock` | `{"dataType": "markdown", "data": "...", "parentID": "<id>"}` | `data[0].doOperations[0].id` = new block ID |
| `/api/block/prependBlock` | `{"dataType": "markdown", "data": "...", "parentID": "<id>"}` | same as above |
| `/api/block/insertBlock` | `{"dataType": "markdown", "data": "...", "previousID": "<id>", "parentID": "<id>"}` | same as above |
| `/api/block/updateBlock` | `{"dataType": "markdown", "data": "...", "id": "<id>"}` | updated block DOM |
| `/api/block/deleteBlock` | `{"id": "<id>"}` | null |
| `/api/block/moveBlock` | `{"id": "<id>", "previousID": "<id>", "parentID": "<id>"}` | null |
| `/api/block/getBlockKramdown` | `{"id": "<id>"}` | `data.kramdown` |
| `/api/block/getChildBlocks` | `{"id": "<id>"}` | `data[]` with `id`, `type`, `subType` |

Notes:
- `dataType` can be `markdown` or `dom`
- For `insertBlock`: `previousID` > `parentID` priority; at least one required

## Attributes

| Endpoint | Params | Returns |
|----------|--------|---------|
| `/api/attr/setBlockAttrs` | `{"id": "<id>", "attrs": {"custom-key": "value"}}` | null |
| `/api/attr/getBlockAttrs` | `{"id": "<id>"}` | `data` = all attributes as key-value map |

Notes:
- Custom attributes **must** be prefixed with `custom-`

## SQL

| Endpoint | Params | Returns |
|----------|--------|---------|
| `/api/query/sql` | `{"stmt": "SELECT ..."}` | `data[]` = result rows |

Common tables: `blocks`, `attributes`, `spans`, `refs`

Useful queries:
- Find doc by name: `SELECT id FROM blocks WHERE type = 'd' AND content = '任务清单'`
- Find sub-docs: `SELECT * FROM blocks WHERE type = 'd' AND hpath LIKE '/任务清单/%'`
- Search content: `SELECT * FROM blocks WHERE content LIKE '%keyword%' LIMIT 20`
- Filter by attribute: `SELECT * FROM attributes WHERE name = 'custom-status' AND value = '进行中'`

## Export

| Endpoint | Params | Returns |
|----------|--------|---------|
| `/api/export/exportMdContent` | `{"id": "<doc_id>"}` | `data.hPath`, `data.content` (Markdown) |

## Asset

| Endpoint | Params | Returns |
|----------|--------|---------|
| `/api/asset/upload` | `multipart/form-data` with `assetsDirPath` and `file[]` | `data.succMap` = `{filename: asset_path}` |

Notes:
- Uses `multipart/form-data` content type (not JSON)
- `assetsDirPath` is typically `/assets/`
- Returned `asset_path` (e.g. `assets/screenshot-20260210-abc.png`) can be used in markdown: `![alt](asset_path)`

## Notification

| Endpoint | Params | Returns |
|----------|--------|---------|
| `/api/notification/pushMsg` | `{"msg": "...", "timeout": 7000}` | `data.id` |
| `/api/notification/pushErrMsg` | `{"msg": "...", "timeout": 7000}` | `data.id` |


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "zhhkheaven",
  "slug": "siyuan-task-skill",
  "displayName": "siyuan-task-skill",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770707864077,
    "commit": "https://github.com/openclaw/skills/commit/cfac74e92930fe249c42b23c58afea10801fa68c"
  },
  "history": []
}
```

### config.env

```env
# SiYuan Note Connection Configuration
# Modify these values when your SiYuan instance changes.

SIYUAN_API_URL=http://100.64.0.11:52487
SIYUAN_API_TOKEN=cdeh83bk45p3g21d
SIYUAN_NOTEBOOK_ID=20260209134607-xcqh19y
SIYUAN_NOTEBOOK_NAME=work

# Task Database (Attribute View) Configuration
AV_ID=20260209210207-v90xzfz
AV_BLOCK_ID=20260209210207-gnps3m3

# Column IDs
COL_BLOCK=20260209210213-x575r91
COL_CONTENT=20260209210430-xznibgo
COL_IMPORTANCE=20260209210446-llzzayo
COL_URGENCY=20260209210447-amirh09
COL_STATUS=20260209210447-kh47t3n
COL_NOTES=20260209210458-1104gnx
COL_STAKEHOLDERS=20260209210458-o7louh3
COL_START_TIME=20260209210513-b2g1p56
COL_END_TIME=20260209210513-u7puizh
COL_CREATED=20260209210513-sezg3lt
COL_UPDATED=20260209210513-hk5p0ye
```

### scripts/siyuan_api.py

```python
#!/usr/bin/env python3
"""SiYuan Note API Client - Base module for all SiYuan API operations."""

import json
import urllib.request
import urllib.error
from pathlib import Path


def load_config():
    """Load configuration from config.env file."""
    config = {}
    config_path = Path(__file__).parent.parent / "config.env"
    if not config_path.exists():
        raise FileNotFoundError(f"Config file not found: {config_path}")
    with open(config_path) as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                key, value = line.split("=", 1)
                config[key.strip()] = value.strip()
    return config


class SiYuanClient:
    """HTTP client for SiYuan Note API."""

    def __init__(self, config=None):
        cfg = config or load_config()
        self.base_url = cfg["SIYUAN_API_URL"]
        self.token = cfg["SIYUAN_API_TOKEN"]
        self.notebook_id = cfg.get("SIYUAN_NOTEBOOK_ID", "")
        if not self.notebook_id and cfg.get("SIYUAN_NOTEBOOK_NAME"):
            self.notebook_id = self._resolve_notebook_id(cfg["SIYUAN_NOTEBOOK_NAME"])

    def _resolve_notebook_id(self, name):
        """Find notebook ID by name."""
        r = self._post("/api/notebook/lsNotebooks")
        if r["code"] == 0:
            for nb in r["data"]["notebooks"]:
                if nb["name"] == name and not nb.get("closed"):
                    return nb["id"]
        raise RuntimeError(f"Notebook '{name}' not found")

    def _post(self, endpoint, payload=None):
        """Send POST request to SiYuan API."""
        url = f"{self.base_url}{endpoint}"
        data = json.dumps(payload or {}).encode("utf-8")
        req = urllib.request.Request(url, data=data, method="POST")
        req.add_header("Content-Type", "application/json")
        req.add_header("Authorization", f"Token {self.token}")
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                result = json.loads(resp.read().decode("utf-8"))
        except urllib.error.URLError as e:
            return {"code": -1, "msg": str(e), "data": None}
        return result

    # ── Notebook ──

    def list_notebooks(self):
        return self._post("/api/notebook/lsNotebooks")

    # ── SQL ──

    def sql_query(self, stmt):
        return self._post("/api/query/sql", {"stmt": stmt})

    # ── Document ──

    def create_doc(self, path, markdown=""):
        return self._post("/api/filetree/createDocWithMd", {
            "notebook": self.notebook_id,
            "path": path,
            "markdown": markdown,
        })

    def remove_doc(self, path):
        return self._post("/api/filetree/removeDoc", {
            "notebook": self.notebook_id,
            "path": path,
        })

    def remove_doc_by_id(self, doc_id):
        return self._post("/api/filetree/removeDocByID", {"id": doc_id})

    def rename_doc_by_id(self, doc_id, title):
        return self._post("/api/filetree/renameDocByID", {"id": doc_id, "title": title})

    def export_md(self, doc_id):
        return self._post("/api/export/exportMdContent", {"id": doc_id})

    # ── Block ──

    def append_block(self, parent_id, markdown):
        return self._post("/api/block/appendBlock", {
            "dataType": "markdown",
            "data": markdown,
            "parentID": parent_id,
        })

    def prepend_block(self, parent_id, markdown):
        return self._post("/api/block/prependBlock", {
            "dataType": "markdown",
            "data": markdown,
            "parentID": parent_id,
        })

    def insert_block(self, markdown, previous_id="", parent_id=""):
        return self._post("/api/block/insertBlock", {
            "dataType": "markdown",
            "data": markdown,
            "previousID": previous_id,
            "parentID": parent_id,
        })

    def update_block(self, block_id, markdown):
        return self._post("/api/block/updateBlock", {
            "dataType": "markdown",
            "data": markdown,
            "id": block_id,
        })

    def delete_block(self, block_id):
        return self._post("/api/block/deleteBlock", {"id": block_id})

    def get_block_kramdown(self, block_id):
        return self._post("/api/block/getBlockKramdown", {"id": block_id})

    def get_child_blocks(self, block_id):
        return self._post("/api/block/getChildBlocks", {"id": block_id})

    # ── Attributes ──

    def set_block_attrs(self, block_id, attrs):
        return self._post("/api/attr/setBlockAttrs", {
            "id": block_id,
            "attrs": attrs,
        })

    def get_block_attrs(self, block_id):
        return self._post("/api/attr/getBlockAttrs", {"id": block_id})

    # ── Asset ──

    def upload_asset(self, file_path, assets_dir="/assets/"):
        """Upload a file to SiYuan assets via multipart/form-data."""
        from pathlib import Path as P
        fp = P(file_path)
        boundary = "----SiYuanUploadBoundary"
        with open(fp, "rb") as f:
            file_data = f.read()
        body = b""
        body += f"--{boundary}\r\n".encode()
        body += b"Content-Disposition: form-data; name=\"assetsDirPath\"\r\n\r\n"
        body += f"{assets_dir}\r\n".encode()
        body += f"--{boundary}\r\n".encode()
        body += f"Content-Disposition: form-data; name=\"file[]\"; filename=\"{fp.name}\"\r\n".encode()
        body += b"Content-Type: application/octet-stream\r\n\r\n"
        body += file_data
        body += b"\r\n"
        body += f"--{boundary}--\r\n".encode()
        url = f"{self.base_url}/api/asset/upload"
        req = urllib.request.Request(url, data=body, method="POST")
        req.add_header("Content-Type", f"multipart/form-data; boundary={boundary}")
        req.add_header("Authorization", f"Token {self.token}")
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                result = json.loads(resp.read().decode("utf-8"))
        except urllib.error.URLError as e:
            return {"code": -1, "msg": str(e), "data": None}
        return result

    # ── File ──

    def get_file(self, path):
        """Get a file from SiYuan data directory. Returns parsed JSON for .json files."""
        return self._post("/api/file/getFile", {"path": path})

    def put_file(self, path, data):
        """Write a file to SiYuan data directory via multipart/form-data."""
        filename = path.rsplit("/", 1)[-1]
        file_bytes = json.dumps(data, ensure_ascii=False).encode("utf-8")
        boundary = "----SiYuanPutFileBoundary"
        body = b""
        body += f"--{boundary}\r\n".encode()
        body += b"Content-Disposition: form-data; name=\"path\"\r\n\r\n"
        body += f"{path}\r\n".encode()
        body += f"--{boundary}\r\n".encode()
        body += (f"Content-Disposition: form-data; name=\"file\"; "
                 f"filename=\"{filename}\"\r\n").encode()
        body += b"Content-Type: application/json\r\n\r\n"
        body += file_bytes
        body += b"\r\n"
        body += f"--{boundary}--\r\n".encode()
        url = f"{self.base_url}/api/file/putFile"
        req = urllib.request.Request(url, data=body, method="POST")
        req.add_header("Content-Type",
                       f"multipart/form-data; boundary={boundary}")
        req.add_header("Authorization", f"Token {self.token}")
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                result = json.loads(resp.read().decode("utf-8"))
        except urllib.error.URLError as e:
            return {"code": -1, "msg": str(e), "data": None}
        return result

    # ── Notification ──

    def push_msg(self, msg, timeout=7000):
        return self._post("/api/notification/pushMsg", {
            "msg": msg,
            "timeout": timeout,
        })

    def push_err_msg(self, msg, timeout=7000):
        return self._post("/api/notification/pushErrMsg", {
            "msg": msg,
            "timeout": timeout,
        })
```

### scripts/task_ops.py

```python
#!/usr/bin/env python3
"""Task management operations for SiYuan Note (database/Attribute View mode)."""

import json
import sys
import time
import random
import string
from datetime import datetime
from siyuan_api import SiYuanClient, load_config


class TaskManager:
    """Manage tasks stored as database rows in the 任务清单 document of SiYuan Note."""

    TASK_DOC_NAME = "任务清单"

    STATUS_NOT_STARTED = "未开始"
    STATUS_IN_PROGRESS = "进行中"
    STATUS_COMPLETED = "结束"
    STATUS_SUSPENDED = "挂起"

    IMPORTANCE_HIGH = "高"
    IMPORTANCE_MEDIUM = "中"
    IMPORTANCE_LOW = "低"

    # Status colors (SiYuan select color: 1=red, 3=blue, 4=green, 5=gray)
    STATUS_COLORS = {"未开始": "5", "进行中": "4", "结束": "1", "挂起": "3"}
    IMPORTANCE_COLORS = {"高": "1", "中": "4", "低": "5"}
    URGENCY_COLORS = {"高": "1", "中": "4", "低": "5"}

    def __init__(self, skip_av=False):
        cfg = load_config()
        self.client = SiYuanClient(cfg)
        self._task_doc_id = None
        self._cfg = cfg
        if skip_av:
            self.AV_ID = None
            self.AV_BLOCK_ID = None
            self.COLUMN_IDS = {}
            return
        self.AV_ID = cfg["AV_ID"]
        self.AV_BLOCK_ID = cfg["AV_BLOCK_ID"]
        self.COLUMN_IDS = {
            "block":        cfg["COL_BLOCK"],
            "content":      cfg["COL_CONTENT"],
            "importance":   cfg["COL_IMPORTANCE"],
            "urgency":      cfg["COL_URGENCY"],
            "status":       cfg["COL_STATUS"],
            "notes":        cfg["COL_NOTES"],
            "stakeholders": cfg["COL_STAKEHOLDERS"],
            "start_time":   cfg["COL_START_TIME"],
            "end_time":     cfg["COL_END_TIME"],
            "created":      cfg["COL_CREATED"],
            "updated":      cfg["COL_UPDATED"],
        }

    @staticmethod
    def _gen_id():
        now = datetime.now().strftime("%Y%m%d%H%M%S")
        rand = "".join(random.choices(string.ascii_lowercase + string.digits, k=7))
        return f"{now}-{rand}"

    @staticmethod
    def _now_ms():
        return int(time.time() * 1000)

    def get_task_doc_id(self):
        """Find or create the 任务清单 document, return its block ID."""
        if self._task_doc_id:
            return self._task_doc_id
        r = self.client._post("/api/filetree/getIDsByHPath", {
            "path": f"/{self.TASK_DOC_NAME}",
            "notebook": self.client.notebook_id,
        })
        if r["code"] == 0 and r["data"]:
            self._task_doc_id = r["data"][0]
            return self._task_doc_id
        r = self.client.create_doc(f"/{self.TASK_DOC_NAME}", "")
        if r["code"] == 0:
            self._task_doc_id = r["data"]
            return self._task_doc_id
        raise RuntimeError(f"Failed to get/create TASK doc: {r['msg']}")

    # ── Init ──

    def _find_existing_av(self, doc_id):
        """Find an existing AV block inside the 任务清单 document.

        Returns (av_id, av_block_id) or (None, None).
        """
        r = self.client.get_child_blocks(doc_id)
        if r["code"] != 0 or not r.get("data"):
            return None, None
        for block in r["data"]:
            if block.get("type") == "av":
                av_block_id = block["id"]
                kr = self.client._post("/api/block/getBlockDOM", {"id": av_block_id})
                if kr["code"] == 0 and kr.get("data"):
                    dom = kr["data"].get("dom", "")
                    import re
                    m = re.search(r'data-av-id="([^"]+)"', dom)
                    if m:
                        return m.group(1), av_block_id
        return None, None

    def _read_existing_columns(self, av_id):
        """Read column IDs from an existing AV. Returns col_ids dict or None."""
        keys_r = self.client._post(
            "/api/av/getAttributeViewKeysByAvID", {"avID": av_id})
        if keys_r.get("code") != 0 or not keys_r.get("data"):
            return None

        name_to_key = {
            "任务内容": "content", "相关方": "stakeholders",
            "重要程度": "importance", "紧急程度": "urgency",
            "开始时间": "start_time", "结束时间": "end_time",
            "创建时间": "created", "更新时间": "updated",
            "状态": "status", "备注": "notes",
        }
        col_ids = {}
        for k in keys_r["data"]:
            if k["type"] == "block":
                col_ids["block"] = k["id"]
            elif k["name"] in name_to_key:
                col_ids[name_to_key[k["name"]]] = k["id"]

        expected = {"block", "content", "stakeholders", "importance",
                    "urgency", "start_time", "end_time", "created",
                    "updated", "status", "notes"}
        if col_ids.keys() >= expected:
            return col_ids
        return None

    def init_database(self):
        """Create or reuse 任务清单 doc and TASK database. Write IDs to config.env."""
        from pathlib import Path

        doc_id = self.get_task_doc_id()

        # Check for existing AV block in the document
        av_id, av_block_id = self._find_existing_av(doc_id)
        reused = False

        if av_id and av_block_id:
            col_ids = self._read_existing_columns(av_id)
            if col_ids:
                reused = True

        if not reused:
            # Create new AV block
            av_id = self._gen_id()
            dom = (f'<div data-av-id="{av_id}" data-av-type="table" '
                   f'data-node-id="" data-type="NodeAttributeView"></div>')
            r = self.client._post("/api/block/appendBlock", {
                "dataType": "dom", "data": dom, "parentID": doc_id,
            })
            if r["code"] != 0:
                raise RuntimeError(f"Failed to create AV block: {r['msg']}")
            av_block_id = r["data"][0]["doOperations"][0]["id"]

            # Initialize AV JSON by rendering
            self.client._post("/api/av/renderAttributeView", {
                "id": av_id, "blockID": av_block_id,
            })

            # Remove default select column
            keys_r = self.client._post(
                "/api/av/getAttributeViewKeysByAvID", {"avID": av_id})
            for k in (keys_r.get("data") or []):
                if k["type"] == "select":
                    self.client._post("/api/av/removeAttributeViewKey", {
                        "avID": av_id, "keyID": k["id"],
                    })

            # Define columns to add
            col_defs = [
                ("content",      "任务内容",  "text"),
                ("stakeholders", "相关方",    "text"),
                ("importance",   "重要程度",  "select"),
                ("urgency",      "紧急程度",  "select"),
                ("start_time",   "开始时间",  "date"),
                ("end_time",     "结束时间",  "date"),
                ("created",      "创建时间",  "created"),
                ("updated",      "更新时间",  "updated"),
                ("status",       "状态",      "select"),
                ("notes",        "备注",      "text"),
            ]

            col_ids = {}
            for key, name, ktype in col_defs:
                kid = self._gen_id()
                self.client._post("/api/av/addAttributeViewKey", {
                    "avID": av_id, "keyID": kid, "keyName": name,
                    "keyType": ktype, "keyIcon": "", "previousKeyID": "",
                })
                col_ids[key] = kid

            # Get block column ID (primary key, auto-created)
            keys_r = self.client._post(
                "/api/av/getAttributeViewKeysByAvID", {"avID": av_id})
            for k in (keys_r.get("data") or []):
                if k["type"] == "block":
                    col_ids["block"] = k["id"]
                    break

        # Write back to config.env
        config_path = Path(__file__).parent.parent / "config.env"
        lines = config_path.read_text().splitlines()

        # Remove old AV/COL lines
        lines = [l for l in lines if not l.startswith(("AV_", "COL_"))
                 and l.strip() != "# Task Database (Attribute View) Configuration"
                 and l.strip() != "# Column IDs"]

        # Remove trailing blank lines
        while lines and lines[-1].strip() == "":
            lines.pop()

        # Append new config
        lines.append("")
        lines.append("# Task Database (Attribute View) Configuration")
        lines.append(f"AV_ID={av_id}")
        lines.append(f"AV_BLOCK_ID={av_block_id}")
        lines.append("")
        lines.append("# Column IDs")
        col_map = {
            "block": "COL_BLOCK", "content": "COL_CONTENT",
            "importance": "COL_IMPORTANCE", "urgency": "COL_URGENCY",
            "status": "COL_STATUS", "notes": "COL_NOTES",
            "stakeholders": "COL_STAKEHOLDERS",
            "start_time": "COL_START_TIME", "end_time": "COL_END_TIME",
            "created": "COL_CREATED", "updated": "COL_UPDATED",
        }
        for key, env_name in col_map.items():
            lines.append(f"{env_name}={col_ids[key]}")
        lines.append("")

        config_path.write_text("\n".join(lines))

        return {"ok": True, "av_id": av_id, "av_block_id": av_block_id,
                "reused": reused}

    # ── Binding ──

    def _bind_row_to_doc(self, row_id, doc_id):
        """Convert a detached AV row to non-detached by modifying the AV JSON.

        Sets block.id to the sub-document's doc_id so the primary key shows
        a document icon linked to the sub-document.
        """
        av_path = f"/data/storage/av/{self.AV_ID}.json"
        av_data = self.client.get_file(av_path)
        if isinstance(av_data, dict) and av_data.get("code", 0) != 0:
            return False
        for kv in av_data.get("keyValues", []):
            if kv["key"]["type"] != "block":
                continue
            for v in kv["values"]:
                if v["blockID"] != row_id:
                    continue
                v.pop("isDetached", None)
                v["block"]["id"] = doc_id
                break
            break
        r = self.client.put_file(av_path, av_data)
        return r.get("code") == 0

    # ── Create ──

    def create_task(self, name, content="", notes="", stakeholders="",
                    importance="中", urgency="中", status="未开始"):
        """Create a new task row in the database with a linked sub-document."""
        row_id = self._gen_id()
        row_values = [
            {
                "keyID": self.COLUMN_IDS["block"],
                "id": self._gen_id(),
                "blockID": row_id,
                "type": "block",
                "isDetached": True,
                "block": {"content": name},
            },
            {
                "keyID": self.COLUMN_IDS["content"],
                "id": self._gen_id(),
                "blockID": row_id,
                "type": "text",
                "text": {"content": content},
            },
            {
                "keyID": self.COLUMN_IDS["importance"],
                "id": self._gen_id(),
                "blockID": row_id,
                "type": "select",
                "mSelect": [{"content": importance,
                             "color": self.IMPORTANCE_COLORS.get(importance, "5")}],
            },
            {
                "keyID": self.COLUMN_IDS["urgency"],
                "id": self._gen_id(),
                "blockID": row_id,
                "type": "select",
                "mSelect": [{"content": urgency,
                             "color": self.URGENCY_COLORS.get(urgency, "5")}],
            },
            {
                "keyID": self.COLUMN_IDS["status"],
                "id": self._gen_id(),
                "blockID": row_id,
                "type": "select",
                "mSelect": [{"content": status,
                             "color": self.STATUS_COLORS.get(status, "5")}],
            },
            {
                "keyID": self.COLUMN_IDS["notes"],
                "id": self._gen_id(),
                "blockID": row_id,
                "type": "text",
                "text": {"content": notes},
            },
            {
                "keyID": self.COLUMN_IDS["stakeholders"],
                "id": self._gen_id(),
                "blockID": row_id,
                "type": "text",
                "text": {"content": stakeholders},
            },
        ]
        r = self.client._post("/api/av/appendAttributeViewDetachedBlocksWithValues", {
            "avID": self.AV_ID,
            "blocksValues": [row_values],
        })
        if r["code"] != 0:
            return {"ok": False, "msg": r.get("msg", "")}

        # Auto-create sub-document with template
        doc_md = "# 任务描述\n\n\n# 任务附件\n\n\n# 下一步\n"
        doc_r = self.client.create_doc(f"/{self.TASK_DOC_NAME}/{name}", doc_md)
        doc_id = doc_r["data"] if doc_r["code"] == 0 else None

        # Bind the row to the sub-document (non-detached primary key)
        if doc_id:
            self._bind_row_to_doc(row_id, doc_id)

        return {"ok": True, "row_id": row_id, "name": name, "doc_id": doc_id}

    # ── Query ──

    def _render_av(self):
        """Render the attribute view and return all rows with parsed fields."""
        r = self.client._post("/api/av/renderAttributeView", {
            "id": self.AV_ID,
            "blockID": self.AV_BLOCK_ID,
        })
        if r["code"] != 0 or not r.get("data"):
            return []
        return r["data"]["view"].get("rows", [])

    @staticmethod
    def _extract_cell(cell):
        """Extract display value from a single cell."""
        v = cell.get("value", {})
        t = v.get("type", "")
        if t == "block":
            return v.get("block", {}).get("content", "")
        if t == "text":
            return v.get("text", {}).get("content", "")
        if t == "select":
            items = v.get("mSelect") or []
            return items[0]["content"] if items else ""
        if t in ("date", "created", "updated"):
            sub = v.get(t, {})
            fc = sub.get("formattedContent", "")
            if fc:
                return fc
            ts = sub.get("content", 0)
            if ts and sub.get("isNotEmpty"):
                return datetime.fromtimestamp(ts / 1000).strftime("%Y-%m-%d %H:%M")
            return ""
        return ""

    def _row_to_task(self, row, columns):
        """Convert a rendered row into a task dict."""
        task = {"row_id": row["id"]}
        col_map = {c["id"]: c["name"] for c in columns}
        for cell in row.get("cells", []):
            key_id = cell.get("value", {}).get("keyID", "")
            col_name = col_map.get(key_id, key_id)
            task[col_name] = self._extract_cell(cell)
        return task

    def list_tasks(self):
        """List all tasks from the database."""
        r = self.client._post("/api/av/renderAttributeView", {
            "id": self.AV_ID,
            "blockID": self.AV_BLOCK_ID,
        })
        if r["code"] != 0 or not r.get("data"):
            return []
        view = r["data"]["view"]
        columns = view.get("columns", [])
        rows = view.get("rows", [])
        return [self._row_to_task(row, columns) for row in rows]

    def find_tasks_by_status(self, status):
        """Find tasks filtered by status value."""
        tasks = self.list_tasks()
        return [t for t in tasks if t.get("状态") == status]

    # ── Update ──

    def _set_cell(self, row_id, col_key, value_obj):
        """Update a single cell in the database."""
        key_id = self.COLUMN_IDS[col_key]
        return self.client._post("/api/av/setAttributeViewBlockAttr", {
            "avID": self.AV_ID,
            "keyID": key_id,
            "rowID": row_id,
            "value": value_obj,
        })

    def update_task_status(self, row_id, status):
        """Update the status select cell for a task row."""
        color = self.STATUS_COLORS.get(status, "5")
        return self._set_cell(row_id, "status", {
            "type": "select",
            "mSelect": [{"content": status, "color": color}],
        })

    def update_task_text(self, row_id, col_key, text):
        """Update a text cell for a task row."""
        return self._set_cell(row_id, col_key, {
            "type": "text",
            "text": {"content": text},
        })

    def update_task_date(self, row_id, col_key, timestamp_ms):
        """Update a date cell for a task row."""
        return self._set_cell(row_id, col_key, {
            "type": "date",
            "date": {"content": timestamp_ms, "isNotEmpty": True},
        })

    def start_task(self, row_id):
        """Set task status to in-progress and record start time."""
        self.update_task_status(row_id, "进行中")
        self.update_task_date(row_id, "start_time", self._now_ms())
        return {"ok": True}

    def complete_task(self, row_id):
        """Set task status to completed and record end time."""
        self.update_task_status(row_id, "结束")
        self.update_task_date(row_id, "end_time", self._now_ms())
        return {"ok": True}

    def suspend_task(self, row_id):
        """Set task status to suspended."""
        self.update_task_status(row_id, "挂起")
        return {"ok": True}

    def _get_task_name(self, row_id):
        """Get the task name (primary key) for a given row_id."""
        tasks = self.list_tasks()
        for t in tasks:
            if t["row_id"] == row_id:
                return t.get("主键", "")
        return ""

    def _find_sub_doc_id(self, task_name):
        """Find the sub-document ID by task name."""
        r = self.client._post("/api/filetree/getIDsByHPath", {
            "path": f"/{self.TASK_DOC_NAME}/{task_name}",
            "notebook": self.client.notebook_id,
        })
        if r["code"] == 0 and r["data"]:
            return r["data"][0]
        return None

    def rename_task(self, row_id, new_name):
        """Rename a task and its associated sub-document."""
        old_name = self._get_task_name(row_id)
        if not old_name:
            return {"ok": False, "msg": f"Task {row_id} not found"}

        # Update the block primary key in the AV
        self._set_cell(row_id, "block", {
            "type": "block",
            "block": {"content": new_name},
        })

        # Rename the associated sub-document
        doc_id = self._find_sub_doc_id(old_name)
        if doc_id:
            self.client.rename_doc_by_id(doc_id, new_name)

        return {"ok": True, "old_name": old_name, "new_name": new_name}

    # ── Attachments ──

    def _find_heading_block(self, doc_id, heading_text):
        """Find a heading block by text within a document."""
        r = self.client.get_child_blocks(doc_id)
        if r["code"] != 0 or not r.get("data"):
            return None
        for block in r["data"]:
            if block.get("type") == "h" and block.get("content") == heading_text:
                return block["id"]
        return None

    def attach_image_to_task(self, row_id, file_path, section="任务附件"):
        """Upload an image and insert it into a task's sub-document section."""
        task_name = self._get_task_name(row_id)
        if not task_name:
            return {"ok": False, "msg": f"Task {row_id} not found"}

        doc_id = self._find_sub_doc_id(task_name)
        if not doc_id:
            return {"ok": False, "msg": f"Sub-document for '{task_name}' not found"}

        # Upload asset
        r = self.client.upload_asset(file_path)
        if r["code"] != 0 or not r.get("data", {}).get("succMap"):
            return {"ok": False, "msg": r.get("msg", "Upload failed")}

        filename = list(r["data"]["succMap"].keys())[0]
        asset_path = r["data"]["succMap"][filename]

        # Find the target heading block
        heading_id = self._find_heading_block(doc_id, section)
        if not heading_id:
            return {"ok": False, "msg": f"Heading '{section}' not found in sub-document"}

        # Insert image after the heading
        md = f"![{filename}]({asset_path})"
        ir = self.client.insert_block(md, previous_id=heading_id)
        if ir["code"] != 0:
            return {"ok": False, "msg": ir.get("msg", "Insert failed")}

        block_id = ir["data"][0]["doOperations"][0]["id"]
        return {"ok": True, "asset_path": asset_path, "block_id": block_id}

    # ── Sub-documents ──

    def list_sub_docs(self):
        """List all sub-documents under 任务清单."""
        r = self.client.sql_query(
            f"SELECT id, content, hpath FROM blocks "
            f"WHERE type = 'd' AND hpath LIKE '/{self.TASK_DOC_NAME}/%' "
            f"AND box = '{self.client.notebook_id}'"
        )
        if r["code"] != 0 or not r["data"]:
            return []
        return [{"doc_id": d["id"], "title": d["content"], "path": d["hpath"]}
                for d in r["data"]]

    # ── Delete ──

    def delete_task(self, row_id):
        """Delete a task row and its associated sub-document."""
        # Find task name to locate sub-document
        task_name = self._get_task_name(row_id)
        if task_name:
            doc_id = self._find_sub_doc_id(task_name)
            if doc_id:
                self.client.remove_doc_by_id(doc_id)

        # Delete the AV row
        r = self.client._post("/api/av/removeAttributeViewBlocks", {
            "avID": self.AV_ID,
            "srcIDs": [row_id],
        })
        return {"ok": r["code"] == 0, "msg": r.get("msg", "")}

    # ── Migration ──

    def reorder_columns(self):
        """Reorder columns in the view to the desired display order."""
        desired_order = [
            "block", "content", "stakeholders", "importance", "urgency",
            "status", "notes", "created", "start_time", "end_time", "updated",
        ]
        prev_id = ""
        for col_key in desired_order:
            key_id = self.COLUMN_IDS.get(col_key)
            if not key_id:
                continue
            self.client._post("/api/av/sortAttributeViewViewKey", {
                "avID": self.AV_ID,
                "keyID": key_id,
                "previousKeyID": prev_id,
            })
            prev_id = key_id
        return {"ok": True}

    def migrate(self):
        """Apply schema changes to existing database: remove 相关文档, reorder columns, bind rows."""
        results = {}

        # Remove 相关文档 column if it exists
        old_col_id = self._cfg.get("COL_RELATED_DOCS")
        if old_col_id:
            r = self.client._post("/api/av/removeAttributeViewKey", {
                "avID": self.AV_ID,
                "keyID": old_col_id,
            })
            results["remove_related_docs"] = r["code"] == 0

        # Bind detached rows that have sub-documents
        bound = self.bind_all_detached()
        results["bound_rows"] = bound

        # Reorder columns
        self.reorder_columns()
        results["reorder"] = True

        return {"ok": True, **results}

    def bind_all_detached(self):
        """Find rows needing binding and bind them to their sub-documents."""
        tasks = self.list_tasks()
        av_path = f"/data/storage/av/{self.AV_ID}.json"
        av_data = self.client.get_file(av_path)
        if isinstance(av_data, dict) and av_data.get("code", 0) != 0:
            return []

        # Build lookup: row_id -> block value from AV JSON
        block_vals = {}
        for kv in av_data.get("keyValues", []):
            if kv["key"]["type"] == "block":
                for v in kv["values"]:
                    block_vals[v["blockID"]] = v
                break

        bound = []
        for t in tasks:
            row_id = t["row_id"]
            name = t.get("主键", "")
            if not name:
                continue
            doc_id = self._find_sub_doc_id(name)
            if not doc_id:
                continue
            bv = block_vals.get(row_id)
            if not bv:
                continue
            # Bind if detached or if block.id doesn't match doc_id
            needs_bind = bv.get("isDetached") or bv["block"].get("id") != doc_id
            if needs_bind and self._bind_row_to_doc(row_id, doc_id):
                bound.append(name)
        return bound


# ── CLI entry point ──

def main():
    if len(sys.argv) < 2:
        print("Usage: task_ops.py <command> [args...]")
        print("Commands: init, create, list, find, start, complete, suspend,")
        print("          rename, attach-image, list-docs, delete, migrate")
        sys.exit(1)

    cmd = sys.argv[1]

    if cmd == "init":
        tm = TaskManager(skip_av=True)
        result = tm.init_database()
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return

    tm = TaskManager()

    if cmd == "create":
        name = sys.argv[2] if len(sys.argv) > 2 else "Untitled Task"
        opts = {}
        for arg in sys.argv[3:]:
            if "=" in arg:
                k, v = arg.split("=", 1)
                opts[k] = v
        result = tm.create_task(name, **opts)
        print(json.dumps(result, ensure_ascii=False, indent=2))

    elif cmd == "list":
        tasks = tm.list_tasks()
        print(json.dumps(tasks, ensure_ascii=False, indent=2))

    elif cmd == "find":
        status = sys.argv[2] if len(sys.argv) > 2 else "进行中"
        tasks = tm.find_tasks_by_status(status)
        print(json.dumps(tasks, ensure_ascii=False, indent=2))

    elif cmd == "start":
        result = tm.start_task(sys.argv[2])
        print(json.dumps(result, ensure_ascii=False))

    elif cmd == "complete":
        result = tm.complete_task(sys.argv[2])
        print(json.dumps(result, ensure_ascii=False))

    elif cmd == "suspend":
        result = tm.suspend_task(sys.argv[2])
        print(json.dumps(result, ensure_ascii=False))

    elif cmd == "rename":
        result = tm.rename_task(sys.argv[2], sys.argv[3])
        print(json.dumps(result, ensure_ascii=False))

    elif cmd == "list-docs":
        docs = tm.list_sub_docs()
        print(json.dumps(docs, ensure_ascii=False, indent=2))

    elif cmd == "attach-image":
        section = "任务附件"
        for arg in sys.argv[4:]:
            if arg.startswith("section="):
                section = arg.split("=", 1)[1]
        result = tm.attach_image_to_task(sys.argv[2], sys.argv[3], section)
        print(json.dumps(result, ensure_ascii=False, indent=2))

    elif cmd == "delete":
        result = tm.delete_task(sys.argv[2])
        print(json.dumps(result, ensure_ascii=False))

    elif cmd == "migrate":
        result = tm.migrate()
        print(json.dumps(result, ensure_ascii=False, indent=2))

    else:
        print(f"Unknown command: {cmd}")
        sys.exit(1)


if __name__ == "__main__":
    main()
```

