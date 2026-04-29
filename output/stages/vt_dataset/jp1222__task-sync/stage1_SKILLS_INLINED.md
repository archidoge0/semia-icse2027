---
name: task-sync
description: Synchronize TickTick (Dida) and Google Tasks bidirectionally, including list/project mapping, task content sync, completion sync, and smart-list export (Today, Next 7 Days, All). Use when users ask to set up OAuth, run or schedule sync, fix mismatched/deleted/completed tasks, or troubleshoot Google Calendar duplicate behavior caused by due-date handling.
---

# Task Sync

Operate and troubleshoot bidirectional task sync between TickTick and Google Tasks.

## Run

```bash
python {baseDir}/sync.py
```

## Setup Checklist

1. Python 3.10+ with: `google-auth google-auth-oauthlib google-api-python-client requests`
2. Enable Google Tasks API and run:
   ```bash
   python {baseDir}/scripts/setup_google_tasks.py
   ```
3. Create TickTick developer app and run:
   ```bash
   python {baseDir}/scripts/setup_ticktick.py
   ```
4. Configure `{baseDir}/config.json` token and data paths.

## Expected Behavior

- Sync Google Task Lists `<->` TickTick Projects by same name.
- Sync task title, completion status, and notes/content bidirectionally.
- Map TickTick priority to Google title prefix: `[★]` high, `[!]` medium.
- Export TickTick smart lists (Today, Next 7 Days, All) to Google Tasks one-way.

## Due-Date Rule (Calendar Duplicates)

- Keep due dates only in the "All" smart list.
- For other synced lists, forward date to TickTick then clear Google due date.
- Treat this as the source-of-truth rule when debugging duplicate Calendar items.

## Automation

```bash
# Cron: every 10 minutes
*/10 * * * * /path/to/python {baseDir}/sync.py >> /path/to/sync.log 2>&1
```

Use OpenClaw cron if available.

## Troubleshooting Workflow

1. Re-run both OAuth setup scripts if auth errors appear.
2. Verify `config.json` paths point to existing token files.
3. Run `python {baseDir}/sync.py` and inspect `{baseDir}/data/sync_log.json` and `{baseDir}/data/sync_db.json`.
4. Check API wrappers:
   - `{baseDir}/utils/google_api.py`
   - `{baseDir}/utils/ticktick_api.py`

## [Additional Markdown]

### README.md

English | [中文](README_CN.md)

# Task Sync

Bidirectional sync between **TickTick** and **Google Tasks** with smart list support.

Built as an [OpenClaw](https://openclaw.ai/) skill — runs automatically via cron or manually on demand.

## Features

- **Bidirectional list sync** — Google Task Lists and TickTick Projects are auto-matched by name or created as needed
- **Bidirectional task sync** — titles, completion status, notes/content
- **Priority mapping** — TickTick priority levels appear as Google task title prefixes (`[★]` high, `[!]` medium)
- **Smart lists** (one-way, TickTick → Google):
  - **Today** — overdue + today's tasks
  - **Next 7 Days** — upcoming week
  - **All** — every active task (with dates)
- **Date strategy** that prevents Google Calendar duplicates (see below)
- **Idempotent** — safe to run repeatedly without creating duplicates

## Date Strategy

Google Tasks with due dates automatically appear in Google Calendar. To prevent duplicates across lists, dates are handled carefully:

| List Type | Dates in Google | Reason |
|-----------|:-:|--------|
| Regular lists | No | Dates forwarded to TickTick, then cleared from Google |
| "All" smart list | Yes | Single Calendar source of truth |
| "Today" / "Next 7 Days" | No | Filtered views only |

## Architecture

```
sync.py                        Main sync orchestrator
utils/
  google_api.py                Google Tasks API wrapper (pagination, token refresh)
  ticktick_api.py              TickTick Open API wrapper
scripts/
  setup_google_tasks.py        Google OAuth setup
  setup_ticktick.py            TickTick OAuth setup
config.json                    Paths to tokens and data files
data/sync_db.json              Task/list mapping database (auto-generated)
data/sync_log.json             Sync statistics log (auto-generated)
e2e_test.py                    End-to-end test suite (15 tests)
```

### Sync Flow

```
1. List Sync (bidirectional)
   Google Lists <──────────> TickTick Projects
   - Match by name (case-insensitive)
   - "My Tasks" <-> "Inbox" (special case)
   - Unmatched lists create counterparts

2. Task Sync (bidirectional, per list pair)
   Google Tasks <──────────> TickTick Tasks
   - New tasks synced both ways
   - Completion propagated both ways
   - Dates: Google → TickTick (forwarded), then cleared from Google
   - Priority: TickTick → Google (title prefix)
   - Notes/content synced on creation

3. Smart Lists (one-way: TickTick → Google)
   TickTick ──────────────> Google "Today" / "Next 7 Days" / "All"
   - Stale tasks auto-removed when no longer matching
```

## Setup

### Prerequisites

- Python 3.10+
- Google Cloud project with Tasks API enabled
- TickTick developer app (from [developer.ticktick.com](https://developer.ticktick.com/))

### 1. Install dependencies

```bash
pip install google-auth google-auth-oauthlib google-api-python-client requests
```

### 2. Configure Google Tasks

```bash
python scripts/setup_google_tasks.py
```

Place your Google OAuth desktop client JSON at `config/google_credentials.json`
(or set `GOOGLE_CREDENTIALS_FILE`), then follow the OAuth flow.
The token is written to `config.json`'s `google_token` path when configured,
or `data/google_token.json` by default.

### 3. Configure TickTick

```bash
python scripts/setup_ticktick.py
```

Create `config/ticktick_creds.json` from `config/ticktick_creds.json.example`
(or set `TICKTICK_CREDENTIALS_FILE`), then follow the OAuth flow.
The token is written to `config.json`'s `ticktick_token` path when configured,
or `data/ticktick_token.json` by default.

### 4. Edit config.json

```json
{
  "google_token": "/path/to/google/token.json",
  "ticktick_token": "/path/to/ticktick/token.json",
  "sync_db": "/path/to/data/sync_db.json",
  "sync_log": "/path/to/data/sync_log.json",
  "ticktick_api_base": "https://api.ticktick.com/open/v1"
}
```

### 5. Run

```bash
python sync.py
```

## Automation

Set up a cron job for periodic sync:

```bash
# Every 10 minutes
*/10 * * * * /path/to/python /path/to/sync.py >> /path/to/sync.log 2>&1
```

Or use OpenClaw's built-in cron system for managed scheduling.

## Testing

The project includes a comprehensive end-to-end test suite that tests against live APIs:

```bash
python e2e_test.py
```

### Test Coverage (15 tests)

| # | Test | Direction |
|---|------|-----------|
| 1 | New task sync | Google → TickTick |
| 2 | New task sync | TickTick → Google |
| 3 | Completion sync | Google → TickTick |
| 4 | Completion sync | TickTick → Google |
| 5 | Due date forward & clear | Google → TickTick |
| 6 | Due date in "All" list only | TickTick → Google |
| 7 | "Today" smart list population | TickTick → Google |
| 8 | "Next 7 Days" smart list population | TickTick → Google |
| 9 | High priority `[★]` prefix | TickTick → Google |
| 10 | Smart list names don't leak to TickTick | Guard |
| 11 | Medium priority `[!]` prefix | TickTick → Google |
| 12 | Notes/content sync | Google → TickTick |
| 13 | Idempotency (no duplicates) | Both |
| 14 | New list → project creation | Google → TickTick |
| 15 | Stale smart list task removal | Cleanup |

## API References

- [Google Tasks REST API](https://developers.google.com/workspace/tasks/reference/rest)
- [TickTick Open API](https://developer.ticktick.com/)

## License

MIT

### README_CN.md

[English](README.md) | 中文

# Task Sync

**滴答清单** 与 **Google Tasks** 双向同步工具，支持智能列表。

基于 [OpenClaw](https://openclaw.ai/) 技能构建，可通过 cron 自动运行或手动执行。

## 功能特性

- **双向列表同步**：Google 任务列表与滴答清单项目按名称自动匹配或创建
- **双向任务同步**：标题、完成状态、备注/内容
- **优先级映射**：滴答清单优先级映射为 Google 任务标题前缀（`[★]` 高优先级、`[!]` 中优先级）
- **智能列表**（单向，滴答清单 -> Google）：
  - **Today**：已过期 + 今日任务
  - **Next 7 Days**：未来一周任务
  - **All**：所有活跃任务（含日期）
- **日期策略**：防止 Google Calendar 出现重复任务
- **幂等运行**：可重复执行，不会产生重复数据

## 日期策略

Google Tasks 中带日期的任务会自动显示在 Google Calendar。为防止跨列表重复，日期处理如下：

| 列表类型 | Google 中是否保留日期 | 原因 |
|----------|:--------------------:|------|
| 常规列表 | 否 | 日期转发到滴答清单后从 Google 清除 |
| "All" 智能列表 | 是 | 作为 Calendar 唯一日期来源 |
| "Today" / "Next 7 Days" | 否 | 仅作为过滤视图 |

## 架构

```text
sync.py                        主同步脚本
utils/
  google_api.py                Google Tasks API 封装（分页、Token 自动刷新）
  ticktick_api.py              滴答清单 Open API 封装
scripts/
  setup_google_tasks.py        Google OAuth 授权设置
  setup_ticktick.py            滴答清单 OAuth 授权设置
config.json                    配置文件（Token 与数据路径）
data/sync_db.json              任务/列表映射数据库（自动生成）
data/sync_log.json             同步统计日志（自动生成）
e2e_test.py                    端到端测试（15 个用例）
```

### 同步流程

```text
1. 列表同步（双向）
   Google Lists <----------> TickTick Projects
   - 按名称匹配（不区分大小写）
   - "My Tasks" <-> "Inbox"（特殊映射）
   - 未匹配列表自动创建对应项

2. 任务同步（双向，按列表对）
   Google Tasks <----------> TickTick Tasks
   - 新任务双向同步
   - 完成状态双向传播
   - 日期：Google -> TickTick（转发后清除 Google 日期）
   - 优先级：TickTick -> Google（标题前缀）
   - 备注/内容在创建时同步

3. 智能列表（单向：TickTick -> Google）
   TickTick ---------------> Google "Today" / "Next 7 Days" / "All"
   - 不再匹配的任务会自动移除
```

## 安装配置

### 前置要求

- Python 3.10+
- 已启用 Tasks API 的 Google Cloud 项目
- 滴答清单开发者应用（[developer.ticktick.com](https://developer.ticktick.com/)）

### 1. 安装依赖

```bash
pip install google-auth google-auth-oauthlib google-api-python-client requests
```

### 2. 配置 Google Tasks

```bash
python scripts/setup_google_tasks.py
```

将 Google OAuth desktop client JSON 放到 `config/google_credentials.json`
（或设置 `GOOGLE_CREDENTIALS_FILE`），按提示完成授权。
Token 会写入 `config.json` 的 `google_token` 路径；未配置时默认写入 `data/google_token.json`。

### 3. 配置滴答清单

```bash
python scripts/setup_ticktick.py
```

先用 `config/ticktick_creds.json.example` 生成 `config/ticktick_creds.json`
（或设置 `TICKTICK_CREDENTIALS_FILE`），按提示完成授权。
Token 会写入 `config.json` 的 `ticktick_token` 路径；未配置时默认写入 `data/ticktick_token.json`。

### 4. 编辑 config.json

```json
{
  "google_token": "/path/to/google/token.json",
  "ticktick_token": "/path/to/ticktick/token.json",
  "sync_db": "/path/to/data/sync_db.json",
  "sync_log": "/path/to/data/sync_log.json",
  "ticktick_api_base": "https://api.ticktick.com/open/v1"
}
```

### 5. 运行

```bash
python sync.py
```

## 自动化

配置 cron 定时同步：

```bash
# 每 10 分钟执行一次
*/10 * * * * /path/to/python /path/to/sync.py >> /path/to/sync.log 2>&1
```

也可使用 OpenClaw 内置 cron 系统。

## 测试

项目包含基于真实 API 的端到端测试：

```bash
python e2e_test.py
```

## API 参考

- [Google Tasks REST API](https://developers.google.com/workspace/tasks/reference/rest)
- [TickTick Open API](https://developer.ticktick.com/)

## 许可证

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "jp1222",
  "slug": "task-sync",
  "displayName": "Task Sync",
  "latest": {
    "version": "2.0.4",
    "publishedAt": 1770710450457,
    "commit": "https://github.com/openclaw/skills/commit/671d97f4f2d75d80c69982e25e6fc5cb1db224ae"
  },
  "history": [
    {
      "version": "2.0.2",
      "publishedAt": 1770709440249,
      "commit": "https://github.com/openclaw/skills/commit/e2f2c726c0dc211a3db5fc91224c8c03e7368d3e"
    },
    {
      "version": "1.0.2",
      "publishedAt": 1770669828329,
      "commit": "https://github.com/openclaw/skills/commit/11b4e9d73862cff4ed17cf582e0c8d88653d07e5"
    }
  ]
}
```

### e2e_test.py

```python
#!/usr/bin/env python3
"""
Comprehensive E2E test for TickTick <-> Google Tasks bidirectional sync.

Tests 1-10 as specified in the test plan.
"""

import json
import os
import subprocess
import sys
import time
from datetime import datetime, timedelta

# ── Setup paths ──
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PYTHON_BIN = os.environ.get("PYTHON_BIN", sys.executable or "python3")
SYNC_SCRIPT = os.path.join(BASE_DIR, "sync.py")

sys.path.insert(0, BASE_DIR)
from utils.google_api import GoogleAPI
from utils.ticktick_api import TickTickAPI

# ── Load config ──
with open(os.path.join(BASE_DIR, "config.json")) as f:
    cfg = json.load(f)

google = GoogleAPI(cfg["google_token"])
ticktick = TickTickAPI(cfg["ticktick_token"], cfg["ticktick_api_base"])

TIMESTAMP = int(time.time())
MY_TASKS_CN = "\u6211\u7684\u4efb\u52a1"

# TickTick project ID to test with. Override via TT_PROJECT_ID if needed.
TT_PROJECT_ID = os.environ.get("TT_PROJECT_ID", "69896b6a8f08b86b38c8e5a7")

# Google "My Tasks" list ID (from sync_db: maps to TT_PROJECT_ID)
G_MY_TASKS_LIST_ID = None
for gid, tid in json.load(open(cfg["sync_db"])).get("lists", {}).items():
    if tid == TT_PROJECT_ID:
        G_MY_TASKS_LIST_ID = gid
        break

if not G_MY_TASKS_LIST_ID:
    # Fallback: find by name
    for l in google.get_lists():
        if MY_TASKS_CN in l.get("title", "") or l.get("title", "").lower() == "my tasks":
            G_MY_TASKS_LIST_ID = l["id"]
            break

assert G_MY_TASKS_LIST_ID, "Could not find Google My Tasks list ID"

print(f"Google My Tasks list ID: {G_MY_TASKS_LIST_ID}")
print(f"TickTick project ID: {TT_PROJECT_ID}")
print(f"Timestamp: {TIMESTAMP}")
print()


# ── Helpers ──

def run_sync():
    """Run sync.py and return output."""
    result = subprocess.run(
        [PYTHON_BIN, SYNC_SCRIPT],
        capture_output=True, text=True, cwd=BASE_DIR, timeout=120,
    )
    if result.returncode != 0:
        print(f"  SYNC STDERR: {result.stderr[:500]}")
    return result.returncode == 0


def wait_api(seconds=2):
    """Give APIs time to propagate."""
    time.sleep(seconds)


def find_tt_task_by_title(project_id, title_substring):
    """Find a TickTick task by partial title match."""
    tasks = ticktick.get_tasks(project_id) or []
    for t in tasks:
        if title_substring in t.get("title", ""):
            return t
    return None


def find_g_task_by_title(list_id, title_substring, show_completed=False):
    """Find a Google task by partial title match."""
    tasks = google.get_tasks(list_id, show_completed=show_completed)
    for t in tasks:
        if title_substring in t.get("title", ""):
            return t
    return None


def find_g_list_by_name(name):
    """Find a Google list by exact name."""
    for l in google.get_lists():
        if l.get("title") == name:
            return l
    return None


# ── Test tracking ──
results = []
cleanup_tasks = []  # (service, list/project_id, task_id) for cleanup


def record(test_num, description, passed, notes=""):
    status = "PASS" if passed else "FAIL"
    results.append((test_num, description, status, notes))
    print(f"  => Test {test_num}: {status} {f'- {notes}' if notes else ''}")
    print()


# ═══════════════════════════════════════════════════════════════
# TEST 1: New task created in Google -> syncs to TickTick
# ═══════════════════════════════════════════════════════════════
print("=" * 60)
print("TEST 1: Google -> TickTick (new task)")
print("=" * 60)

test1_title = f"Test_G2T_{TIMESTAMP}"
print(f"  Creating Google task: {test1_title}")
g_task_1 = google.create_task(G_MY_TASKS_LIST_ID, test1_title)
assert g_task_1, "Failed to create Google task for Test 1"
print(f"  Google task ID: {g_task_1['id']}")
cleanup_tasks.append(("google", G_MY_TASKS_LIST_ID, g_task_1["id"]))

wait_api()
print("  Running sync...")
sync_ok = run_sync()
wait_api()

# Verify task appears in TickTick
tt_task_1 = find_tt_task_by_title(TT_PROJECT_ID, test1_title)
if tt_task_1:
    print(f"  Found in TickTick: {tt_task_1['title']} (id: {tt_task_1['id']})")
    cleanup_tasks.append(("ticktick", TT_PROJECT_ID, tt_task_1["id"]))
    record(1, "Google -> TickTick new task", True)
else:
    # Check all projects
    projects = ticktick.get_projects()
    found_in = None
    for p in projects:
        t = find_tt_task_by_title(p["id"], test1_title)
        if t:
            found_in = p
            tt_task_1 = t
            break
    # Also check inbox
    if not tt_task_1:
        t = find_tt_task_by_title("inbox", test1_title)
        if t:
            tt_task_1 = t
            found_in = {"id": "inbox", "name": "Inbox"}

    if tt_task_1:
        cleanup_tasks.append(("ticktick", found_in["id"], tt_task_1["id"]))
        record(1, "Google -> TickTick new task", True,
               f"Found in project '{found_in.get('name', found_in['id'])}'")
    else:
        record(1, "Google -> TickTick new task", False, "Task not found in TickTick")


# ═══════════════════════════════════════════════════════════════
# TEST 2: New task created in TickTick -> syncs to Google
# ═══════════════════════════════════════════════════════════════
print("=" * 60)
print("TEST 2: TickTick -> Google (new task)")
print("=" * 60)

test2_title = f"Test_T2G_{TIMESTAMP}"
print(f"  Creating TickTick task: {test2_title}")
tt_task_2 = ticktick.create_task(TT_PROJECT_ID, test2_title)
assert tt_task_2 and "id" in tt_task_2, "Failed to create TickTick task for Test 2"
print(f"  TickTick task ID: {tt_task_2['id']}")
cleanup_tasks.append(("ticktick", TT_PROJECT_ID, tt_task_2["id"]))

wait_api()
print("  Running sync...")
sync_ok = run_sync()
wait_api()

# Verify task appears in Google
g_task_2 = find_g_task_by_title(G_MY_TASKS_LIST_ID, test2_title)
if g_task_2:
    print(f"  Found in Google: {g_task_2['title']} (id: {g_task_2['id']})")
    cleanup_tasks.append(("google", G_MY_TASKS_LIST_ID, g_task_2["id"]))
    record(2, "TickTick -> Google new task", True)
else:
    record(2, "TickTick -> Google new task", False, "Task not found in Google")


# ═══════════════════════════════════════════════════════════════
# TEST 3: Complete task in Google -> completes in TickTick
# ═══════════════════════════════════════════════════════════════
print("=" * 60)
print("TEST 3: Complete in Google -> TickTick")
print("=" * 60)

if g_task_1 and tt_task_1:
    print(f"  Completing Google task: {test1_title}")
    google.update_task(G_MY_TASKS_LIST_ID, g_task_1["id"], status="completed")
    wait_api()

    print("  Running sync...")
    sync_ok = run_sync()
    wait_api()

    # Verify: task should be gone from TickTick active tasks
    tt_check = find_tt_task_by_title(TT_PROJECT_ID, test1_title)
    if tt_check is None:
        record(3, "Complete Google -> TickTick", True, "Task gone from TickTick active")
    else:
        # Check if status changed
        status = tt_check.get("status", 0)
        if status == 2:  # completed in TickTick
            record(3, "Complete Google -> TickTick", True, "Task marked completed in TickTick")
        else:
            record(3, "Complete Google -> TickTick", False,
                   f"Task still active in TickTick (status={status})")
else:
    record(3, "Complete Google -> TickTick", False, "Prerequisite tasks missing")


# ═══════════════════════════════════════════════════════════════
# TEST 4: Complete task in TickTick -> completes in Google
# ═══════════════════════════════════════════════════════════════
print("=" * 60)
print("TEST 4: Complete in TickTick -> Google")
print("=" * 60)

if tt_task_2 and g_task_2:
    print(f"  Completing TickTick task: {test2_title}")
    ticktick.complete_task(TT_PROJECT_ID, tt_task_2["id"])
    wait_api()

    print("  Running sync...")
    sync_ok = run_sync()
    wait_api()

    # Verify: Google task should be completed
    g_check = find_g_task_by_title(G_MY_TASKS_LIST_ID, test2_title, show_completed=True)
    if g_check and g_check.get("status") == "completed":
        record(4, "Complete TickTick -> Google", True, "Google task status=completed")
    elif g_check:
        record(4, "Complete TickTick -> Google", False,
               f"Google task status={g_check.get('status')}")
    else:
        record(4, "Complete TickTick -> Google", False, "Task not found in Google")
else:
    record(4, "Complete TickTick -> Google", False, "Prerequisite tasks missing")


# ═══════════════════════════════════════════════════════════════
# TEST 5: Task with due date in Google -> date forwarded to
#          TickTick, cleared from Google
# ═══════════════════════════════════════════════════════════════
print("=" * 60)
print("TEST 5: Due date Google -> TickTick (forward & clear)")
print("=" * 60)

test5_title = f"Test_DueDate_G_{TIMESTAMP}"
test5_due = "2026-03-01T00:00:00.000Z"
print(f"  Creating Google task with due date: {test5_title} (due: {test5_due})")
g_task_5 = google.create_task(G_MY_TASKS_LIST_ID, test5_title, due_date=test5_due)
assert g_task_5, "Failed to create Google task for Test 5"
print(f"  Google task ID: {g_task_5['id']}, due: {g_task_5.get('due')}")
cleanup_tasks.append(("google", G_MY_TASKS_LIST_ID, g_task_5["id"]))

wait_api()
print("  Running sync...")
sync_ok = run_sync()
wait_api(3)

# Verify: TickTick task has the date
tt_task_5 = find_tt_task_by_title(TT_PROJECT_ID, test5_title)
test5_tt_ok = False
test5_g_ok = False

if tt_task_5:
    tt_due = tt_task_5.get("dueDate", "")
    print(f"  TickTick task dueDate: {tt_due}")
    cleanup_tasks.append(("ticktick", TT_PROJECT_ID, tt_task_5["id"]))
    if "2026-03-01" in str(tt_due):
        test5_tt_ok = True
    else:
        print(f"  WARNING: Expected 2026-03-01 in dueDate, got: {tt_due}")
else:
    # Check inbox too
    tt_task_5 = find_tt_task_by_title("inbox", test5_title)
    if tt_task_5:
        tt_due = tt_task_5.get("dueDate", "")
        print(f"  TickTick task dueDate: {tt_due}")
        cleanup_tasks.append(("ticktick", "inbox", tt_task_5["id"]))
        if "2026-03-01" in str(tt_due):
            test5_tt_ok = True

# Verify: Google task date is cleared
g_task_5_after = find_g_task_by_title(G_MY_TASKS_LIST_ID, test5_title)
if g_task_5_after:
    g_due_after = g_task_5_after.get("due")
    print(f"  Google task due after sync: {g_due_after}")
    if g_due_after is None:
        test5_g_ok = True
    else:
        print(f"  WARNING: Google due date not cleared: {g_due_after}")

if test5_tt_ok and test5_g_ok:
    record(5, "Due date forwarded to TickTick, cleared from Google", True)
elif test5_tt_ok:
    record(5, "Due date forwarded to TickTick, cleared from Google", False,
           "Date in TickTick OK but not cleared from Google")
elif test5_g_ok:
    record(5, "Due date forwarded to TickTick, cleared from Google", False,
           "Date cleared from Google but not found in TickTick")
else:
    record(5, "Due date forwarded to TickTick, cleared from Google", False,
           f"TT task found: {tt_task_5 is not None}, G date cleared: {test5_g_ok}")


# ═══════════════════════════════════════════════════════════════
# TEST 6: Task with due date in TickTick -> "All" list WITH
#          date, regular list WITHOUT date
# ═══════════════════════════════════════════════════════════════
print("=" * 60)
print("TEST 6: TickTick due date -> All list WITH date, regular WITHOUT")
print("=" * 60)

test6_title = f"Test_DueDate_T_{TIMESTAMP}"
test6_due = "2026-03-05T00:00:00+0000"
print(f"  Creating TickTick task with due date: {test6_title} (due: {test6_due})")
tt_task_6 = ticktick.create_task(TT_PROJECT_ID, test6_title, due_date=test6_due)
assert tt_task_6 and "id" in tt_task_6, "Failed to create TickTick task for Test 6"
print(f"  TickTick task ID: {tt_task_6['id']}")
cleanup_tasks.append(("ticktick", TT_PROJECT_ID, tt_task_6["id"]))

wait_api()
print("  Running sync...")
sync_ok = run_sync()
wait_api(3)

# Find "All" list
all_list = find_g_list_by_name("All")
test6_regular_ok = False
test6_all_ok = False

# Check regular list: should have NO date
g_task_6_regular = find_g_task_by_title(G_MY_TASKS_LIST_ID, test6_title)
if g_task_6_regular:
    g_due_regular = g_task_6_regular.get("due")
    print(f"  Regular list task due: {g_due_regular}")
    cleanup_tasks.append(("google", G_MY_TASKS_LIST_ID, g_task_6_regular["id"]))
    if g_due_regular is None:
        test6_regular_ok = True
    else:
        print(f"  WARNING: Regular list should have NO date, got: {g_due_regular}")
else:
    print("  WARNING: Task not found in Google regular list")

# Check "All" list: should have the date
if all_list:
    g_task_6_all = find_g_task_by_title(all_list["id"], test6_title)
    if g_task_6_all:
        g_due_all = g_task_6_all.get("due")
        print(f"  'All' list task due: {g_due_all}")
        cleanup_tasks.append(("google", all_list["id"], g_task_6_all["id"]))
        if g_due_all and "2026-03-05" in g_due_all:
            test6_all_ok = True
        else:
            print(f"  WARNING: 'All' list should have date, got: {g_due_all}")
    else:
        print("  WARNING: Task not found in 'All' list")
else:
    print("  WARNING: 'All' list not found")

if test6_regular_ok and test6_all_ok:
    record(6, "TickTick date -> All WITH date, regular WITHOUT", True)
elif test6_regular_ok:
    record(6, "TickTick date -> All WITH date, regular WITHOUT", False,
           "Regular list OK (no date), but All list date missing")
elif test6_all_ok:
    record(6, "TickTick date -> All WITH date, regular WITHOUT", False,
           "All list OK (has date), but regular list has unexpected date")
else:
    record(6, "TickTick date -> All WITH date, regular WITHOUT", False,
           f"Regular found: {g_task_6_regular is not None}, All list found: {all_list is not None}")


# ═══════════════════════════════════════════════════════════════
# TEST 7: Smart list "Today" contains overdue/today tasks
# ═══════════════════════════════════════════════════════════════
print("=" * 60)
print("TEST 7: Smart list 'Today' contains overdue/today tasks")
print("=" * 60)

# Create a TickTick task with today's date
test7_title = f"Test_Today_{TIMESTAMP}"
today_str = datetime.now().strftime("%Y-%m-%dT00:00:00+0000")
print(f"  Creating TickTick task with today's date: {test7_title} (due: {today_str})")
tt_task_7 = ticktick.create_task(TT_PROJECT_ID, test7_title, due_date=today_str)
assert tt_task_7 and "id" in tt_task_7, "Failed to create TickTick task for Test 7"
print(f"  TickTick task ID: {tt_task_7['id']}")
cleanup_tasks.append(("ticktick", TT_PROJECT_ID, tt_task_7["id"]))

wait_api()
print("  Running sync...")
sync_ok = run_sync()
wait_api(3)

today_list = find_g_list_by_name("Today")
if today_list:
    g_task_7 = find_g_task_by_title(today_list["id"], test7_title)
    if g_task_7:
        print(f"  Found in 'Today' list: {g_task_7['title']}")
        cleanup_tasks.append(("google", today_list["id"], g_task_7["id"]))
        record(7, "Smart list 'Today' contains today's tasks", True)
    else:
        # List all tasks in Today list for debugging
        all_today = google.get_tasks(today_list["id"])
        print(f"  Tasks in Today list ({len(all_today)}):")
        for t in all_today[:5]:
            print(f"    - {t['title']}")
        record(7, "Smart list 'Today' contains today's tasks", False,
               "Task not found in Today list")
else:
    record(7, "Smart list 'Today' contains today's tasks", False,
           "Today list not found")


# ═══════════════════════════════════════════════════════════════
# TEST 8: Smart list "Next 7 Days" contains upcoming tasks
# ═══════════════════════════════════════════════════════════════
print("=" * 60)
print("TEST 8: Smart list 'Next 7 Days' contains upcoming tasks")
print("=" * 60)

# Create a TickTick task with date 3 days from now
test8_title = f"Test_Next7_{TIMESTAMP}"
next3_str = (datetime.now() + timedelta(days=3)).strftime("%Y-%m-%dT00:00:00+0000")
print(f"  Creating TickTick task 3 days out: {test8_title} (due: {next3_str})")
tt_task_8 = ticktick.create_task(TT_PROJECT_ID, test8_title, due_date=next3_str)
assert tt_task_8 and "id" in tt_task_8, "Failed to create TickTick task for Test 8"
print(f"  TickTick task ID: {tt_task_8['id']}")
cleanup_tasks.append(("ticktick", TT_PROJECT_ID, tt_task_8["id"]))

wait_api()
print("  Running sync...")
sync_ok = run_sync()
wait_api(3)

next7_list = find_g_list_by_name("Next 7 Days")
if next7_list:
    g_task_8 = find_g_task_by_title(next7_list["id"], test8_title)
    if g_task_8:
        print(f"  Found in 'Next 7 Days' list: {g_task_8['title']}")
        cleanup_tasks.append(("google", next7_list["id"], g_task_8["id"]))
        record(8, "Smart list 'Next 7 Days' contains upcoming tasks", True)
    else:
        all_next7 = google.get_tasks(next7_list["id"])
        print(f"  Tasks in Next 7 Days list ({len(all_next7)}):")
        for t in all_next7[:5]:
            print(f"    - {t['title']}")
        record(8, "Smart list 'Next 7 Days' contains upcoming tasks", False,
               "Task not found in Next 7 Days list")
else:
    record(8, "Smart list 'Next 7 Days' contains upcoming tasks", False,
           "Next 7 Days list not found")


# ═══════════════════════════════════════════════════════════════
# TEST 9: Priority sync - TickTick high priority -> Google [★]
# ═══════════════════════════════════════════════════════════════
print("=" * 60)
print("TEST 9: Priority sync - TickTick priority=5 -> Google [★]")
print("=" * 60)

test9_title = f"Test_Priority_{TIMESTAMP}"
print(f"  Creating TickTick task with priority=5: {test9_title}")
tt_task_9_body = {
    "title": test9_title,
    "projectId": TT_PROJECT_ID,
    "priority": 5,
}
# Use the raw _request to set priority
tt_task_9 = ticktick._request("/task", "POST", tt_task_9_body)
assert tt_task_9 and "id" in tt_task_9, "Failed to create TickTick task for Test 9"
print(f"  TickTick task ID: {tt_task_9['id']}, priority: {tt_task_9.get('priority')}")
cleanup_tasks.append(("ticktick", TT_PROJECT_ID, tt_task_9["id"]))

wait_api()
print("  Running sync...")
sync_ok = run_sync()
wait_api(3)

# Find the Google task - should have [★] prefix
g_task_9 = find_g_task_by_title(G_MY_TASKS_LIST_ID, test9_title)
if not g_task_9:
    # Try with prefix
    g_task_9 = find_g_task_by_title(G_MY_TASKS_LIST_ID, f"[★] {test9_title}")

if g_task_9:
    print(f"  Found in Google: '{g_task_9['title']}'")
    cleanup_tasks.append(("google", G_MY_TASKS_LIST_ID, g_task_9["id"]))
    if g_task_9["title"].startswith("[★]"):
        record(9, "Priority 5 -> [★] prefix", True)
    else:
        record(9, "Priority 5 -> [★] prefix", False,
               f"Title is '{g_task_9['title']}', expected [★] prefix")
else:
    record(9, "Priority 5 -> [★] prefix", False, "Task not found in Google")


# ═══════════════════════════════════════════════════════════════
# TEST 10: No smart list names create TickTick projects
# ═══════════════════════════════════════════════════════════════
print("=" * 60)
print("TEST 10: No smart list names create TickTick projects")
print("=" * 60)

projects = ticktick.get_projects()
project_names = [p.get("name", "") for p in projects]
print(f"  TickTick projects: {project_names}")

bad_names = [n for n in project_names if n in ("Today", "Next 7 Days", "All")]
if not bad_names:
    record(10, "No smart list names in TickTick projects", True,
           f"Projects: {project_names}")
else:
    record(10, "No smart list names in TickTick projects", False,
           f"Found unwanted projects: {bad_names}")


# ═══════════════════════════════════════════════════════════════
# TEST 11: Medium priority (priority=3) -> Google [!] prefix
# ═══════════════════════════════════════════════════════════════
print("=" * 60)
print("TEST 11: Priority sync - TickTick priority=3 -> Google [!]")
print("=" * 60)

test11_title = f"Test_MedPriority_{TIMESTAMP}"
print(f"  Creating TickTick task with priority=3: {test11_title}")
tt_task_11_body = {
    "title": test11_title,
    "projectId": TT_PROJECT_ID,
    "priority": 3,
}
tt_task_11 = ticktick._request("/task", "POST", tt_task_11_body)
assert tt_task_11 and "id" in tt_task_11, "Failed to create TickTick task for Test 11"
print(f"  TickTick task ID: {tt_task_11['id']}, priority: {tt_task_11.get('priority')}")
cleanup_tasks.append(("ticktick", TT_PROJECT_ID, tt_task_11["id"]))

wait_api()
print("  Running sync...")
sync_ok = run_sync()
wait_api(3)

g_task_11 = find_g_task_by_title(G_MY_TASKS_LIST_ID, test11_title)
if not g_task_11:
    g_task_11 = find_g_task_by_title(G_MY_TASKS_LIST_ID, f"[!] {test11_title}")

if g_task_11:
    print(f"  Found in Google: '{g_task_11['title']}'")
    cleanup_tasks.append(("google", G_MY_TASKS_LIST_ID, g_task_11["id"]))
    if g_task_11["title"].startswith("[!]"):
        record(11, "Priority 3 -> [!] prefix", True)
    else:
        record(11, "Priority 3 -> [!] prefix", False,
               f"Title is '{g_task_11['title']}', expected [!] prefix")
else:
    record(11, "Priority 3 -> [!] prefix", False, "Task not found in Google")


# ═══════════════════════════════════════════════════════════════
# TEST 12: Task with notes/content sync (Google -> TickTick)
# ═══════════════════════════════════════════════════════════════
print("=" * 60)
print("TEST 12: Task with notes sync (Google -> TickTick)")
print("=" * 60)

test12_title = f"Test_Notes_{TIMESTAMP}"
test12_notes = f"Test notes content {TIMESTAMP}"
print(f"  Creating Google task with notes: {test12_title}")
g_task_12 = google.create_task(G_MY_TASKS_LIST_ID, test12_title, notes=test12_notes)
assert g_task_12, "Failed to create Google task for Test 12"
print(f"  Google task ID: {g_task_12['id']}")
cleanup_tasks.append(("google", G_MY_TASKS_LIST_ID, g_task_12["id"]))

wait_api()
print("  Running sync...")
sync_ok = run_sync()
wait_api(3)

tt_task_12 = find_tt_task_by_title(TT_PROJECT_ID, test12_title)
if not tt_task_12:
    tt_task_12 = find_tt_task_by_title("inbox", test12_title)

if tt_task_12:
    tt_content = tt_task_12.get("content", "")
    print(f"  TickTick task content: '{tt_content}'")
    cleanup_tasks.append(("ticktick", TT_PROJECT_ID, tt_task_12["id"]))
    if test12_notes in tt_content:
        record(12, "Notes sync Google -> TickTick", True)
    else:
        record(12, "Notes sync Google -> TickTick", False,
               f"Expected '{test12_notes}', got '{tt_content}'")
else:
    record(12, "Notes sync Google -> TickTick", False, "Task not found in TickTick")


# ═══════════════════════════════════════════════════════════════
# TEST 13: Idempotency - running sync twice creates no duplicates
# ═══════════════════════════════════════════════════════════════
print("=" * 60)
print("TEST 13: Idempotency - sync twice, no duplicates")
print("=" * 60)

# Count current tasks in Google and TickTick
g_tasks_before = google.get_tasks(G_MY_TASKS_LIST_ID)
tt_tasks_before = ticktick.get_tasks(TT_PROJECT_ID) or []
g_count_before = len(g_tasks_before)
tt_count_before = len(tt_tasks_before)
print(f"  Before: Google={g_count_before}, TickTick={tt_count_before}")

print("  Running sync (1st)...")
run_sync()
wait_api(2)
print("  Running sync (2nd)...")
run_sync()
wait_api(2)

g_tasks_after = google.get_tasks(G_MY_TASKS_LIST_ID)
tt_tasks_after = ticktick.get_tasks(TT_PROJECT_ID) or []
g_count_after = len(g_tasks_after)
tt_count_after = len(tt_tasks_after)
print(f"  After:  Google={g_count_after}, TickTick={tt_count_after}")

if g_count_after == g_count_before and tt_count_after == tt_count_before:
    record(13, "Idempotency - no duplicates after double sync", True)
else:
    record(13, "Idempotency - no duplicates after double sync", False,
           f"Google {g_count_before}->{g_count_after}, TT {tt_count_before}->{tt_count_after}")


# ═══════════════════════════════════════════════════════════════
# TEST 14: New list creation (Google -> TickTick project)
# ═══════════════════════════════════════════════════════════════
print("=" * 60)
print("TEST 14: New Google list -> creates TickTick project")
print("=" * 60)

test14_list_name = f"TestList_{TIMESTAMP}"
print(f"  Creating Google list: {test14_list_name}")
g_list_14 = google.create_list(test14_list_name)
assert g_list_14, "Failed to create Google list for Test 14"
print(f"  Google list ID: {g_list_14['id']}")

wait_api()
print("  Running sync...")
sync_ok = run_sync()
wait_api(3)

# Check if TickTick project was created
projects_after = ticktick.get_projects()
tt_proj_14 = next((p for p in projects_after if p.get("name") == test14_list_name), None)
if tt_proj_14:
    print(f"  Found TickTick project: {tt_proj_14['name']} ({tt_proj_14['id']})")
    record(14, "New Google list -> TickTick project", True)
else:
    project_names = [p.get("name", "") for p in projects_after]
    record(14, "New Google list -> TickTick project", False,
           f"Project not found. Existing: {project_names}")


# ═══════════════════════════════════════════════════════════════
# TEST 15: Stale smart list task removal after completion
# ═══════════════════════════════════════════════════════════════
print("=" * 60)
print("TEST 15: Stale smart list task removed after completion")
print("=" * 60)

# Test 7 created a task with today's date that should be in "Today" list
# Complete that task in TickTick, then verify it's removed from "Today"
if tt_task_7 and today_list:
    print(f"  Completing TickTick task: {test7_title}")
    ticktick.complete_task(TT_PROJECT_ID, tt_task_7["id"])
    wait_api()

    print("  Running sync...")
    sync_ok = run_sync()
    wait_api(3)

    # Task should be gone from "Today" smart list
    g_stale = find_g_task_by_title(today_list["id"], test7_title)
    if g_stale is None:
        record(15, "Stale task removed from smart list", True)
    else:
        g_stale_status = g_stale.get("status", "")
        if g_stale_status == "completed":
            record(15, "Stale task removed from smart list", True,
                   "Task completed (not deleted) in smart list")
        else:
            record(15, "Stale task removed from smart list", False,
                   f"Task still active in Today list (status={g_stale_status})")
else:
    record(15, "Stale task removed from smart list", False,
           f"Prerequisites missing: tt_task_7={tt_task_7 is not None}, today_list={today_list is not None}")


# ═══════════════════════════════════════════════════════════════
# CLEANUP: Complete all test tasks
# ═══════════════════════════════════════════════════════════════
print()
print("=" * 60)
print("CLEANUP: Completing test tasks")
print("=" * 60)

for service, list_id, task_id in cleanup_tasks:
    try:
        if service == "google":
            google.update_task(list_id, task_id, status="completed")
            print(f"  Completed Google task {task_id[:20]}...")
        elif service == "ticktick":
            ticktick.complete_task(list_id, task_id)
            print(f"  Completed TickTick task {task_id[:20]}...")
    except Exception as e:
        print(f"  Cleanup error ({service} {task_id[:20]}): {e}")

# Clean up test list from Test 14
if g_list_14:
    try:
        google.service.tasklists().delete(tasklist=g_list_14["id"]).execute()
        print(f"  Deleted Google list: {test14_list_name}")
    except Exception as e:
        print(f"  Cleanup error (delete list): {e}")

# Final sync to propagate completions
wait_api()
print("  Running final sync to propagate completions...")
run_sync()


# ═══════════════════════════════════════════════════════════════
# RESULTS TABLE
# ═══════════════════════════════════════════════════════════════
print()
print()
print("=" * 80)
print("TEST RESULTS")
print("=" * 80)
print(f"{'Test':<6} {'Description':<55} {'Result':<7} {'Notes'}")
print("-" * 80)
for test_num, desc, status, notes in results:
    print(f"{test_num:<6} {desc:<55} {status:<7} {notes}")
print("-" * 80)

passed = sum(1 for _, _, s, _ in results if s == "PASS")
failed = sum(1 for _, _, s, _ in results if s == "FAIL")
print(f"\nTotal: {passed} PASS, {failed} FAIL out of {len(results)} tests")
```

### scripts/setup_google_tasks.py

```python
#!/usr/bin/env python3
"""
Set up or refresh Google Tasks OAuth credentials.
"""

import json
import os
from pathlib import Path

from google_auth_oauthlib.flow import InstalledAppFlow

SCOPES = ["https://www.googleapis.com/auth/tasks"]
BASE_DIR = Path(__file__).resolve().parent.parent
DEFAULT_CONFIG_FILE = BASE_DIR / "config.json"
DEFAULT_CREDENTIALS_FILE = BASE_DIR / "config" / "google_credentials.json"
DEFAULT_TOKEN_FILE = BASE_DIR / "data" / "google_token.json"


def to_abs_path(path_value):
    path = Path(path_value).expanduser()
    if path.is_absolute():
        return path
    return (BASE_DIR / path).resolve()


def load_config():
    if not DEFAULT_CONFIG_FILE.exists():
        return {}
    try:
        with open(DEFAULT_CONFIG_FILE) as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError):
        return {}


def resolve_paths():
    config = load_config()

    credentials_raw = os.environ.get(
        "GOOGLE_CREDENTIALS_FILE", str(DEFAULT_CREDENTIALS_FILE)
    )
    token_raw = os.environ.get("GOOGLE_TOKEN_FILE", config.get("google_token", ""))
    if not token_raw:
        token_raw = str(DEFAULT_TOKEN_FILE)

    return to_abs_path(credentials_raw), to_abs_path(token_raw)


def main():
    credentials_file, token_file = resolve_paths()

    print("\nGoogle Tasks OAuth setup\n")
    print(f"Credentials file: {credentials_file}")
    print(f"Token output:     {token_file}\n")

    if not credentials_file.exists():
        print("Credentials file was not found.")
        print(
            "Create a Google OAuth desktop client JSON at "
            f"{credentials_file}, or set GOOGLE_CREDENTIALS_FILE."
        )
        return

    if token_file.exists():
        print("Removing existing token file...")
        token_file.unlink()

    flow = InstalledAppFlow.from_client_secrets_file(str(credentials_file), SCOPES)

    auth_url, _ = flow.authorization_url(prompt="consent")

    print("=" * 80)
    print("Open this URL in your browser and approve access:")
    print("=" * 80)
    print(auth_url)
    print("=" * 80)
    print("\nAfter authorization, copy the code from the redirect page.\n")

    code = input("Paste authorization code: ").strip()
    if not code:
        print("No authorization code provided.")
        return

    flow.fetch_token(code=code)
    creds = flow.credentials

    token_file.parent.mkdir(parents=True, exist_ok=True)
    token_data = {
        "token": creds.token,
        "refresh_token": creds.refresh_token,
        "token_uri": creds.token_uri,
        "client_id": creds.client_id,
        "client_secret": creds.client_secret,
        "scopes": creds.scopes,
        "expiry": creds.expiry.isoformat() if creds.expiry else None,
    }

    with open(token_file, "w") as f:
        json.dump(token_data, f, indent=2)

    print(f"\nOAuth setup completed. Token saved to: {token_file}")


if __name__ == "__main__":
    main()
```

### scripts/setup_ticktick.py

```python
#!/usr/bin/env python3
"""
Set up or refresh TickTick OAuth credentials.
"""

from datetime import datetime, timezone
import json
import os
from pathlib import Path

import requests
from urllib.parse import urlencode

BASE_DIR = Path(__file__).resolve().parent.parent
DEFAULT_CONFIG_FILE = BASE_DIR / "config.json"
DEFAULT_CREDENTIALS_FILE = BASE_DIR / "config" / "ticktick_creds.json"
DEFAULT_TOKEN_FILE = BASE_DIR / "data" / "ticktick_token.json"


def to_abs_path(path_value):
    path = Path(path_value).expanduser()
    if path.is_absolute():
        return path
    return (BASE_DIR / path).resolve()


def load_repo_config():
    if not DEFAULT_CONFIG_FILE.exists():
        return {}
    try:
        with open(DEFAULT_CONFIG_FILE) as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError):
        return {}


def resolve_paths():
    config = load_repo_config()
    credentials_raw = os.environ.get(
        "TICKTICK_CREDENTIALS_FILE", str(DEFAULT_CREDENTIALS_FILE)
    )
    token_raw = os.environ.get("TICKTICK_TOKEN_FILE", config.get("ticktick_token", ""))
    if not token_raw:
        token_raw = str(DEFAULT_TOKEN_FILE)
    return to_abs_path(credentials_raw), to_abs_path(token_raw)


def load_credentials(credentials_file):
    with open(credentials_file) as f:
        return json.load(f)


def save_token(token_data, token_file):
    token_file.parent.mkdir(parents=True, exist_ok=True)
    with open(token_file, "w") as f:
        json.dump(token_data, f, indent=2)
    print(f"Token saved to: {token_file}")


def get_authorization_code(creds):
    auth_url = "https://ticktick.com/oauth/authorize"
    params = {
        "client_id": creds["client_id"],
        "response_type": "code",
        "scope": "tasks:read tasks:write",
        "redirect_uri": creds["redirect_uri"],
    }

    full_url = f"{auth_url}?{urlencode(params)}"

    print("\n" + "=" * 80)
    print("Open this URL in your browser and approve access:")
    print("=" * 80)
    print(full_url)
    print("=" * 80)
    print("\nAfter authorization, copy the value of `code` from the redirect URL.")
    print(f"Example: {creds['redirect_uri']}?code=YOUR_CODE\n")

    auth_code = input("Paste authorization code: ").strip()
    return auth_code


def exchange_code_for_token(creds, auth_code):
    token_url = "https://ticktick.com/oauth/token"

    data = {
        "client_id": creds["client_id"],
        "client_secret": creds["client_secret"],
        "code": auth_code,
        "grant_type": "authorization_code",
        "redirect_uri": creds["redirect_uri"],
        "scope": "tasks:read tasks:write",
    }

    print("\nRequesting access token...")
    response = requests.post(token_url, data=data, timeout=30)

    if response.status_code == 200:
        token_data = response.json()
        print("Access token received.")
        return token_data

    print(f"Failed to get token ({response.status_code}): {response.text}")
    return None


def main():
    credentials_file, token_file = resolve_paths()

    print("\nTickTick OAuth setup\n")
    print(f"Credentials file: {credentials_file}")
    print(f"Token output:     {token_file}\n")

    if not credentials_file.exists():
        print("Credentials file was not found.")
        print(
            "Create config/ticktick_creds.json from the example file, "
            "or set TICKTICK_CREDENTIALS_FILE."
        )
        return

    creds = load_credentials(credentials_file)
    required = {"client_id", "client_secret", "redirect_uri"}
    missing = sorted(required - set(creds))
    if missing:
        print(f"Credentials file is missing fields: {', '.join(missing)}")
        return

    if token_file.exists():
        choice = input("Existing token found. Re-authorize? (y/N): ").strip().lower()
        if choice != "y":
            print("Keeping existing token file.")
            return

    auth_code = get_authorization_code(creds)
    if not auth_code:
        print("No authorization code provided.")
        return

    token_data = exchange_code_for_token(creds, auth_code)
    if token_data:
        token_data["created_at"] = datetime.now(timezone.utc).isoformat()
        save_token(token_data, token_file)
        print("\nSetup completed. You can run `python sync.py` now.")
        return
    print("\nSetup failed. Check credentials and network access.")


if __name__ == "__main__":
    main()
```

### sync.py

```python
#!/home/ubuntu/.openclaw/workspace/venv/bin/python3
"""
TickTick <-> Google Tasks Bidirectional Sync

Date strategy (prevents Google Calendar duplicates):
- Regular lists: NO dates. Dates forwarded to TickTick then cleared from Google.
- "All" smart list: WITH dates. Single Calendar source of truth.
- "Today" / "Next 7 Days" smart lists: NO dates. Filtered views only.
"""

import json
import logging
import os
from datetime import datetime, timedelta

from utils.google_api import GoogleAPI
from utils.ticktick_api import TickTickAPI

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
    datefmt="%H:%M:%S",
)
log = logging.getLogger("sync")

SMART_LIST_NAMES = {"Today", "Next 7 Days", "All"}
PRIORITY_PREFIX = {5: "[★] ", 3: "[!] "}


# ── Helpers ──────────────────────────────────────────────────

def load_json(path, default=None):
    if os.path.exists(path):
        try:
            with open(path) as f:
                return json.load(f)
        except (json.JSONDecodeError, IOError):
            log.warning("Failed to load %s", path)
    return default if default is not None else {}


def save_json(data, path):
    with open(path, "w") as f:
        json.dump(data, f, indent=2)


def apply_priority(title, priority):
    """Add priority prefix, stripping any existing one first."""
    clean = title.replace("[★] ", "").replace("[!] ", "")
    return PRIORITY_PREFIX.get(priority, "") + clean


def strip_priority(title):
    return title.replace("[★] ", "").replace("[!] ", "")


def to_ticktick_date(rfc3339):
    """Convert Google RFC 3339 date to TickTick ISO format."""
    return rfc3339.replace("Z", "+0000") if rfc3339 else None


def to_google_date(ticktick_date):
    """Convert TickTick date to Google RFC 3339 format."""
    if not ticktick_date:
        return None
    # TickTick: "2026-03-01T00:00:00.000+0000" -> Google: "2026-03-01T00:00:00.000Z"
    return ticktick_date.replace("+0000", "Z").replace("+00:00", "Z")


def parse_date(s):
    """Parse date string to date-only datetime."""
    if not s:
        return None
    try:
        return datetime.strptime(s[:10], "%Y-%m-%d")
    except ValueError:
        return None


# ── Main Sync Class ──────────────────────────────────────────

class TaskSync:
    def __init__(self):
        self.cfg = load_json(os.path.join(BASE_DIR, "config.json"))
        self.db = load_json(
            self.cfg["sync_db"],
            {"lists": {}, "tasks": {}, "smart_lists": {}},
        )
        self.google = GoogleAPI(self.cfg["google_token"])
        self.ticktick = TickTickAPI(self.cfg["ticktick_token"], self.cfg["ticktick_api_base"])
        self.stats = {"created": 0, "updated": 0, "completed": 0, "errors": 0}
        self._tt_task_cache = {}  # project_id -> [tasks], populated during _sync_tasks

    def run(self):
        log.info("Starting sync")

        if not self.google.is_authenticated():
            log.error("Google not authenticated"); return
        if not self.ticktick.is_authenticated():
            log.error("TickTick not authenticated"); return

        # 1. Bidirectional list sync
        list_pairs = self._sync_lists()

        # 2. Bidirectional task sync per list pair (no dates)
        for g_list, t_proj in list_pairs:
            log.info("--- %s <-> %s ---", g_list["title"], t_proj["name"])
            self._sync_tasks(g_list, t_proj)

        # 3. One-way smart list sync (TickTick -> Google)
        self._sync_smart_lists()

        # Save state
        save_json(self.db, self.cfg["sync_db"])
        save_json(
            {"timestamp": datetime.now().isoformat(), "stats": self.stats},
            self.cfg["sync_log"],
        )
        log.info(
            "Done | created=%d updated=%d completed=%d errors=%d",
            self.stats["created"], self.stats["updated"],
            self.stats["completed"], self.stats["errors"],
        )

    # ── List Sync ────────────────────────────────────────────

    def _sync_lists(self):
        """Bidirectional list matching: Google Lists <-> TickTick Projects."""
        g_lists = self.google.get_lists()
        t_projects = self.ticktick.get_projects()

        # TickTick API often omits Inbox
        if not any(p["id"] == "inbox" for p in t_projects):
            t_projects.append({"id": "inbox", "name": "Inbox"})

        g_idx = {l["id"]: l for l in g_lists}
        t_idx = {p["id"]: p for p in t_projects}

        pairs = []
        used_g, used_t = set(), set()

        # Validate existing DB mappings
        for gid in list(self.db["lists"]):
            tid = self.db["lists"][gid]
            if gid not in g_idx or tid not in t_idx or g_idx[gid]["title"] in SMART_LIST_NAMES:
                # TickTick project deleted -> delete the Google list and its task mappings
                if gid in g_idx and tid not in t_idx:
                    log.info("TickTick project deleted, removing Google list: %s", g_idx[gid]["title"])
                    # Clean up task mappings before deleting list
                    for gt in self.google.get_tasks(gid, show_completed=True):
                        self.db["tasks"].pop(gt["id"], None)
                    self.google.delete_list(gid)
                # Mark as used so unlinked-matching loop won't re-create it
                used_g.add(gid)
                del self.db["lists"][gid]
            else:
                pairs.append((g_idx[gid], t_idx[tid]))
                used_g.add(gid)
                used_t.add(tid)

        # Match unlinked Google lists by name
        for g in g_lists:
            if g["id"] in used_g or g["title"] in SMART_LIST_NAMES:
                continue

            name = g["title"].strip().lower()

            # Special case: Google "My Tasks" <-> TickTick "Inbox"
            match = None
            if name == "my tasks":
                match = next(
                    (p for p in t_projects if p["id"] == "inbox" and p["id"] not in used_t),
                    None,
                )
            if not match:
                match = next(
                    (p for p in t_projects
                     if p.get("name", "").strip().lower() == name and p["id"] not in used_t),
                    None,
                )

            if match:
                self.db["lists"][g["id"]] = match["id"]
                pairs.append((g, match))
                used_g.add(g["id"])
                used_t.add(match["id"])
                log.info("Linked: %s <-> %s", g["title"], match["name"])
            else:
                new = self.ticktick.create_project(g["title"])
                if new and "id" in new:
                    self.db["lists"][g["id"]] = new["id"]
                    pairs.append((g, new))
                    used_t.add(new["id"])
                    log.info("Created in TickTick: %s", g["title"])

        # Create Google lists for unmatched TickTick projects
        for t in t_projects:
            if t["id"] in used_t or t.get("name", "") in SMART_LIST_NAMES:
                continue
            new = self.google.create_list(t["name"])
            if new:
                self.db["lists"][new["id"]] = t["id"]
                pairs.append((new, t))
                log.info("Created in Google: %s", t["name"])

        return pairs

    # ── Task Sync (per list pair) ────────────────────────────

    def _sync_tasks(self, g_list, t_proj):
        """Bidirectional task sync. Dates forwarded to TickTick, cleared from Google."""
        g_tasks = self.google.get_tasks(g_list["id"], show_completed=True)
        t_tasks = self.ticktick.get_tasks(t_proj["id"]) or []

        # Cache for smart list reuse (avoids re-fetching)
        self._tt_task_cache[t_proj["id"]] = t_tasks

        t_idx = {t["id"]: t for t in t_tasks}
        task_db = self.db["tasks"]
        done_t = set()

        # Build reverse index tid->gid once (O(n) total instead of O(n) per lookup)
        rev_idx = {}
        for gid, tid in task_db.items():
            rev_idx.setdefault(tid, gid)

        # ── Phase 1: Process Google tasks ──

        for g in g_tasks:
            gid = g["id"]
            g_done = g["status"] == "completed"

            if gid in task_db:
                tid = task_db[gid]

                if tid in t_idx:
                    t = t_idx[tid]

                    if g_done:
                        # Completion: Google -> TickTick
                        log.info("Complete -> TickTick: %s", t["title"])
                        self.ticktick.complete_task(t_proj["id"], tid)
                        self.stats["completed"] += 1
                        done_t.add(tid)
                        continue

                    # Batch updates to minimize API calls
                    updates = {}

                    # Date: forward to TickTick, then clear from Google
                    g_due = g.get("due")
                    if g_due and not t.get("dueDate"):
                        t["dueDate"] = to_ticktick_date(g_due)
                        self.ticktick.update_task(t)
                        log.info("Date -> TickTick: %s", t["title"])
                    if g_due:
                        updates["due"] = None

                    # Priority: TickTick -> Google (via title prefix)
                    expected = apply_priority(strip_priority(g["title"]), t.get("priority", 0))
                    if g["title"] != expected:
                        updates["title"] = expected

                    if updates:
                        self.google.update_task(g_list["id"], gid, **updates)
                        self.stats["updated"] += 1

                    done_t.add(tid)

                else:
                    # TickTick partner gone from active list
                    # Check if completed (still exists) or deleted (404)
                    tt_task = self.ticktick.get_task(t_proj["id"], tid)
                    if tt_task:
                        # Task still exists -> completed in TickTick
                        if not g_done:
                            log.info("Completed in TickTick: %s", g["title"])
                            self.google.update_task(g_list["id"], gid, status="completed")
                            self.stats["completed"] += 1
                    else:
                        # Task truly deleted -> delete from Google
                        if not g_done:
                            log.info("Deleted in TickTick, deleting from Google: %s", g["title"])
                            self.google.delete_task(g_list["id"], gid)
                        del task_db[gid]
                        self.stats["completed"] += 1

            elif not g_done:
                # Unmapped active Google task -> match by title or create in TickTick
                clean = strip_priority(g["title"]).strip().lower()
                match = next(
                    (t for t in t_tasks
                     if t["title"].strip().lower() == clean and t["id"] not in done_t),
                    None,
                )

                if match:
                    task_db[gid] = match["id"]
                    rev_idx.setdefault(match["id"], gid)
                    done_t.add(match["id"])
                    log.info("Linked task: %s", g["title"])
                else:
                    # Create in TickTick (with date if present)
                    new_t = self.ticktick.create_task(
                        t_proj["id"],
                        strip_priority(g["title"]),
                        g.get("notes", ""),
                        to_ticktick_date(g.get("due")),
                    )
                    if new_t and "id" in new_t:
                        task_db[gid] = new_t["id"]
                        rev_idx[new_t["id"]] = gid
                        done_t.add(new_t["id"])
                        self.stats["created"] += 1

                    # Clear date from Google (dates only on "All" list)
                    if g.get("due"):
                        self.google.update_task(g_list["id"], gid, due=None)

        # ── Phase 2: Unmatched TickTick tasks ──

        for t in t_tasks:
            tid = t["id"]
            if tid in done_t:
                continue

            # O(1) lookup via reverse index instead of O(n) scan
            known_gid = rev_idx.get(tid)

            if known_gid:
                # Mapped partner missing from this Google list -> deleted
                log.info("Google partner gone, deleting: %s", t["title"])
                self.ticktick.delete_task(t_proj["id"], tid)
                task_db.pop(known_gid, None)
                self.stats["completed"] += 1
            else:
                # New TickTick task -> create in Google (NO date)
                title = apply_priority(t["title"], t.get("priority", 0))
                new_g = self.google.create_task(
                    g_list["id"], title, t.get("content", ""),
                )
                if new_g:
                    task_db[new_g["id"]] = tid
                    rev_idx[tid] = new_g["id"]
                    self.stats["created"] += 1

    # ── Smart Lists (one-way: TickTick -> Google) ────────────

    def _sync_smart_lists(self):
        log.info("--- Smart Lists ---")

        # Use cached tasks from _sync_tasks where possible, fetch only uncached projects
        projects = self.ticktick.get_projects()
        if not any(p["id"] == "inbox" for p in projects):
            projects.append({"id": "inbox", "name": "Inbox"})

        all_tasks = []
        seen = set()
        for p in projects:
            pid = p["id"]
            tasks = self._tt_task_cache.get(pid)
            if tasks is None:
                tasks = self.ticktick.get_tasks(pid) or []
            for t in tasks:
                if t["id"] not in seen:
                    all_tasks.append(t)
                    seen.add(t["id"])

        # Filter by date
        now = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
        week_end = now + timedelta(days=7)

        today_tasks = []
        next7_tasks = []

        for t in all_tasks:
            dt = parse_date(t.get("dueDate"))
            if dt is None:
                continue
            if dt <= now:
                today_tasks.append(t)
                next7_tasks.append(t)
            elif dt <= week_end:
                next7_tasks.append(t)

        # Cache Google lists to avoid redundant API calls
        g_lists = self.google.get_lists()

        self._push_smart(g_lists, "Today", today_tasks, "today", with_dates=False)
        self._push_smart(g_lists, "Next 7 Days", next7_tasks, "next7", with_dates=False)
        self._push_smart(g_lists, "All", all_tasks, "all", with_dates=True)

    def _push_smart(self, g_lists, name, t_tasks, key, with_dates):
        """Push TickTick tasks to a Google smart list."""

        # Find or create the target Google list
        target = next((l for l in g_lists if l["title"] == name), None)

        if not target:
            target = self.google.create_list(name)

        if not target:
            log.error("Cannot access smart list: %s", name)
            return

        log.info("%s: %d tasks", name, len(t_tasks))

        # Fetch current Google tasks in this list
        g_tasks = self.google.get_tasks(target["id"], show_completed=True)
        g_idx = {t["id"]: t for t in g_tasks}

        # Smart list mapping: tid -> gid (separate from main task_db)
        mapping = self.db.setdefault("smart_lists", {}).setdefault(key, {})
        current_tids = {t["id"] for t in t_tasks}

        # Sync each TickTick task
        for t in t_tasks:
            tid = t["id"]
            gid = mapping.get(tid)

            # Validate mapping
            if gid and gid not in g_idx:
                gid = None

            title = apply_priority(t["title"], t.get("priority", 0))
            due = to_google_date(t.get("dueDate")) if with_dates else None

            if gid:
                g = g_idx[gid]
                updates = {}

                if g["status"] == "completed":
                    updates["status"] = "needsAction"
                if g["title"] != title:
                    updates["title"] = title

                # Date handling
                if with_dates:
                    if due and g.get("due") != due:
                        updates["due"] = due
                    elif not due and g.get("due"):
                        updates["due"] = None
                elif g.get("due"):
                    # Non-date lists: always clear dates
                    updates["due"] = None

                if updates:
                    self.google.update_task(target["id"], gid, **updates)
                    self.stats["updated"] += 1
            else:
                # Create new Google task
                new_g = self.google.create_task(
                    target["id"], title, t.get("content", ""), due,
                )
                if new_g:
                    mapping[tid] = new_g["id"]
                    self.db["tasks"][new_g["id"]] = tid
                    self.stats["created"] += 1

        # Remove tasks no longer in this smart view
        stale = [tid for tid in mapping if tid not in current_tids]
        for tid in stale:
            gid = mapping[tid]
            if gid in g_idx and g_idx[gid]["status"] != "completed":
                self.google.delete_task(target["id"], gid)
            del mapping[tid]

        # Clean up orphan tasks (in Google but never mapped from TickTick)
        mapped_gids = set(mapping.values())
        for gid, g in g_idx.items():
            if gid not in mapped_gids and g["status"] != "completed":
                log.info("Removing orphan from %s: %s", name, g["title"])
                self.google.delete_task(target["id"], gid)
                self.stats["completed"] += 1

        # Clean up completed tasks in smart lists (no purpose in one-way view)
        for gid, g in g_idx.items():
            if g["status"] == "completed":
                log.info("Removing completed from %s: %s", name, g["title"])
                self.google.delete_task(target["id"], gid)
                # Also remove from mapping if present
                tid_to_remove = next((t for t, gi in mapping.items() if gi == gid), None)
                if tid_to_remove:
                    del mapping[tid_to_remove]


if __name__ == "__main__":
    TaskSync().run()
```

### utils/__init__.py

```python
```

### utils/google_api.py

```python
import logging
import os

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

log = logging.getLogger(__name__)


class GoogleAPI:
    def __init__(self, token_path):
        self.token_path = token_path
        self.service = self._build_service()

    def _build_service(self):
        if not os.path.exists(self.token_path):
            return None
        try:
            creds = Credentials.from_authorized_user_file(self.token_path)
            if creds.expired and creds.refresh_token:
                log.info("Refreshing Google token")
                creds.refresh(Request())
                with open(self.token_path, "w") as f:
                    f.write(creds.to_json())
            return build("tasks", "v1", credentials=creds)
        except Exception as e:
            log.error("Google service init failed: %s", e)
            return None

    def is_authenticated(self):
        return self.service is not None

    # ── Task Lists ──

    def get_lists(self):
        try:
            return self.service.tasklists().list(maxResults=100).execute().get("items", [])
        except Exception as e:
            log.error("get_lists: %s", e)
            return []

    def create_list(self, title):
        try:
            return self.service.tasklists().insert(body={"title": title}).execute()
        except Exception as e:
            log.error("create_list '%s': %s", title, e)
            return None

    def update_list(self, list_id, title):
        try:
            return self.service.tasklists().update(
                tasklist=list_id, body={"title": title, "id": list_id}
            ).execute()
        except Exception as e:
            log.error("update_list: %s", e)
            return None

    def delete_list(self, list_id):
        try:
            self.service.tasklists().delete(tasklist=list_id).execute()
            return True
        except Exception as e:
            log.error("delete_list %s: %s", list_id, e)
            return False

    # ── Tasks ──

    def get_tasks(self, list_id, show_completed=False):
        """Fetch all tasks with pagination."""
        all_tasks = []
        page_token = None
        try:
            while True:
                params = {
                    "tasklist": list_id,
                    "maxResults": 100,
                    "showCompleted": show_completed,
                    "showHidden": show_completed,
                }
                if page_token:
                    params["pageToken"] = page_token
                result = self.service.tasks().list(**params).execute()
                all_tasks.extend(result.get("items", []))
                page_token = result.get("nextPageToken")
                if not page_token:
                    break
        except Exception as e:
            log.error("get_tasks list=%s: %s", list_id, e)
        return all_tasks

    def create_task(self, list_id, title, notes="", due_date=None):
        try:
            body = {"title": title}
            if notes:
                body["notes"] = notes
            if due_date:
                body["due"] = due_date
            return self.service.tasks().insert(tasklist=list_id, body=body).execute()
        except Exception as e:
            log.error("create_task '%s': %s", title, e)
            return None

    def update_task(self, list_id, task_id, **fields):
        """Update task fields (title, notes, due, status, etc.).

        Pass due=None to clear the due date.
        Pass status='completed' or status='needsAction' to change completion.
        """
        try:
            task = self.service.tasks().get(tasklist=list_id, task=task_id).execute()
            changed = False
            for key, value in fields.items():
                if task.get(key) != value:
                    task[key] = value
                    changed = True
            if changed:
                return self.service.tasks().update(
                    tasklist=list_id, task=task_id, body=task
                ).execute()
            return task
        except Exception as e:
            log.error("update_task %s: %s", task_id, e)
            return None

    def delete_task(self, list_id, task_id):
        try:
            self.service.tasks().delete(tasklist=list_id, task=task_id).execute()
            return True
        except Exception as e:
            log.error("delete_task %s: %s", task_id, e)
            return False
```

### utils/ticktick_api.py

```python
import json
import logging
import os

import requests

log = logging.getLogger(__name__)


class TickTickAPI:
    def __init__(self, token_path, api_base):
        self.api_base = api_base
        self.token = self._load_token(token_path)

    def _load_token(self, path):
        if not os.path.exists(path):
            return None
        try:
            with open(path) as f:
                return json.load(f).get("access_token")
        except (json.JSONDecodeError, IOError) as e:
            log.error("Failed to load TickTick token: %s", e)
            return None

    def is_authenticated(self):
        return self.token is not None

    def _request(self, endpoint, method="GET", data=None):
        if not self.token:
            return None
        headers = {
            "Authorization": f"Bearer {self.token}",
            "Content-Type": "application/json",
        }
        url = f"{self.api_base}{endpoint}"
        try:
            resp = requests.request(
                method, url, headers=headers,
                json=data if data else None, timeout=30,
            )
            if resp.ok:
                return resp.json() if resp.content else {}
            log.error("TickTick %s %s -> %d: %s", method, endpoint, resp.status_code, resp.text[:200])
            return None
        except requests.RequestException as e:
            log.error("TickTick request error: %s", e)
            return None

    # ── Projects ──

    def get_projects(self):
        return self._request("/project") or []

    def create_project(self, name):
        return self._request("/project", "POST", {"name": name})

    # ── Tasks ──

    def get_tasks(self, project_id):
        data = self._request(f"/project/{project_id}/data")
        if data and "tasks" in data:
            return data["tasks"]
        return []

    def get_task(self, project_id, task_id):
        """Get a single task by ID. Returns task dict or None if deleted/not found."""
        return self._request(f"/project/{project_id}/task/{task_id}")

    def create_task(self, project_id, title, content="", due_date=None):
        body = {"title": title, "projectId": project_id}
        if content:
            body["content"] = content
        if due_date:
            body["dueDate"] = due_date
        return self._request("/task", "POST", body)

    def update_task(self, task):
        """Update a task. Pass the full task object."""
        return self._request(f"/task/{task['id']}", "POST", task)

    def complete_task(self, project_id, task_id):
        return self._request(f"/project/{project_id}/task/{task_id}/complete", "POST")

    def delete_task(self, project_id, task_id):
        return self._request(f"/project/{project_id}/task/{task_id}", "DELETE")
```

