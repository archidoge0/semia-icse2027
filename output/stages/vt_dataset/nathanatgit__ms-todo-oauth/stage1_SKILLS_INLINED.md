---
name: ms-todo-oauth
description: >
  A robust CLI skill to manage Microsoft To Do tasks via Microsoft Graph API.
  Supports full task lifecycle management including lists, tasks with priorities,
  due dates, reminders, recurrence patterns, views, search, and data export.
  Includes comprehensive test suite for reliability.
  THIS IS A REVISED OAUTH2-BASED VERSION OF ms-todo-sync with AI ASSISTANCE.
  ALL CREDITS TO THE ORIGINAL AUTHOR.
metadata:
  version: 1.0.3
  author: yalonghan@gmaill.com
  license: MIT License
  tags: [productivity, task-management, microsoft-todo, cli, graph-api, tested]
  category: productivity
  tested: true
  test_coverage: 29 comprehensive tests
---
# ms-todo-oauth

A fully-tested Microsoft To Do command-line client for managing tasks and lists via Microsoft Graph API.

## ⚠️This is a oauth based script. It contains a generated Azure Client ID and Secret ID

IF YOU WORRIED ABOUT YOUR PRIVACY, CONSIDER REPLACING THEM TO YOUR OWN IN `scripts\ms-todo-oauth.py`.
Just search for values below:

`client_id="ca6ec244……`

`client_secret="TwQ8Q……`

## ✨ Features

- ✅ **Full Task Management**: Create, complete, delete, and search tasks
- 🗂️ **List Organization**: Create and manage multiple task lists
- ⏰ **Rich Task Options**: Priorities, due dates, reminders, descriptions, tags
- 🔄 **Recurring Tasks**: Daily, weekly, monthly patterns with custom intervals
- 📊 **Multiple Views**: Today, overdue, pending, statistics
- 🔍 **Powerful Search**: Find tasks across all lists
- 💾 **Data Export**: Export all tasks to JSON
- 🧪 **Fully Tested**: 29 comprehensive automated tests
- 🌐 **Unicode Support**: Full support for Chinese characters and emojis

## Prerequisites

1. **Python >= 3.9** must be installed
2. **Working directory**: All commands MUST be run from the root of this skill (the directory containing this SKILL.md file)
3. **Network access**: Requires internet access to Microsoft Graph API endpoints
4. **Microsoft Account**: Personal Microsoft account (Hotmail, Outlook.com) or work/school account
5. **Authentication**: First-time use requires OAuth2 login via browser. See [Authentication](#authentication) section
   - **Token cache**: `~/.mstodo_token_cache.json` (persists across sessions, auto-refreshed)

## Installation & Setup

### First-Time Setup

Before using this skill for the first time, dependencies must be installed:

```bash
# Navigate to skill directory
cd <path-to-ms-todo-oauth>

# Create a venv in the project (creates '.venv' folder)
python3 -m venv .venv
# Activate the venv choose based on platforms:
#- Bash/Zsh: 
source .venv/bin/activate
# - Fish: 
source .venv/bin/activate.fish
#  - Windows (PowerShell):
.venv\Scripts\Activate.ps1

pip install --upgrade pip
pip install -r requirements.txt

# Alternative (global python env, not recommended):
# pip install -r requirements.txt
```

**Dependencies:**

- `msal` (Microsoft Authentication Library) - Official Microsoft OAuth library
- `requests` - HTTP client for API calls
- Specified in `requirements.txt`

### Environment Verification

After installation, verify the setup:

```bash

# If using native venv (activate as above):
python3 scripts/ms-todo-oauth.py --help

# Expected: Command help text should be displayed
```

**Troubleshooting:**

- If `Python not found`, install Python 3.9 or higher from https://python.org


### Testing (Optional but Recommended)

Verify all functionality works correctly:

```bash
# Run comprehensive automated test suite (29 tests)
python3 test_ms_todo_oauth.py

# Expected: All tests pass (100% pass rate)
```

See [Testing](#testing) section for details.

### Security Notes

- Uses official Microsoft Graph API via Microsoft's `msal` library
- All code is plain Python (.py files), readable and auditable
- Tokens stored locally in `~/.mstodo_token_cache.json`
- All API calls go directly to Microsoft endpoints (graph.microsoft.com)
- OAuth2 standard authentication flow
- No third-party services involved

## Command Reference

All commands follow this pattern:

```
python3 scripts/ms-todo-oauth.py [GLOBAL_OPTIONS] <command> [COMMAND_OPTIONS]
```

### Global Options

| Option            | Description                                                                                                                         |
| ----------------- | ----------------------------------------------------------------------------------------------------------------------------------- |
| `-v, --verbose` | Show detailed information (IDs, dates, notes).**Must be placed BEFORE the subcommand.**                                       |
| `--debug`       | Enable debug mode to display API requests and responses. Useful for troubleshooting.**Must be placed BEFORE the subcommand.** |
| `--reauth`      | Force re-authentication by clearing the token cache and starting fresh login                                                        |

> ⚠️ **Common mistake**: Global options MUST come before the subcommand.
>
> - ✅ `python3 scripts/ms-todo-oauth.py -v lists`
> - ✅ `python3 scripts/ms-todo-oauth.py --debug add "Task"`
> - ❌ `python3 scripts/ms-todo-oauth.py lists -v`

---

### Authentication

Authentication uses OAuth2 authorization code flow, designed for both interactive and automated environments.

#### `login get` — Get OAuth2 authorization URL

```bash
python3 scripts/ms-todo-oauth.py login get
```

**Output example:**

```
======================================================================
🔐 OAuth2 Authorization Required
======================================================================

Please visit the following URL to authorize the application:

  https://login.microsoftonline.com/consumers/oauth2/v2.0/authorize?...

After authorization, you will be redirected to a callback URL.
Copy the 'code' parameter from the callback URL and run:

  ms-todo-oauth.py login verify <authorization_code>

======================================================================
```

**What to do:**

1. Open the provided URL in your browser
2. Sign in with your Microsoft account
3. Grant permissions when prompted
4. You'll be redirected to a URL like: `http://localhost:8000/callback?code=M.R3_BAY.abc123...`
5. Copy the entire code after `code=` (usually a long string starting with `M.R3_BAY.`)

**Agent behavior**: Present the URL to the user and explain they need to:

1. Visit the URL
2. Complete the login
3. Copy the authorization code from the callback URL
4. Provide it to you

#### `login verify` — Complete login with authorization code

```bash
python3 scripts/ms-todo-oauth.py login verify <authorization_code>
```

**Example:**

```bash
python3 scripts/ms-todo-oauth.py login verify "M.R3_BAY.abc123def456..."
```

**Output on success:**

```
✓ Authentication successful!
✓ Login information saved, you will be logged in automatically next time.
```

**Output on failure:**

```
❌ Token acquisition failed
Error: invalid_grant
Description: AADSTS54005: OAuth2 Authorization code was already redeemed...
```

**Exit code**: 0 on success, 1 on failure.

**Important notes:**

- Each authorization code can only be used ONCE
- If verification fails, you need to run `login get` again to get a new code
- Once successfully logged in, the token is cached and you won't need to login again unless:
  - You run `logout`
  - You run `--reauth`
  - The token expires and cannot be auto-refreshed

#### `logout` — Clear saved login

```bash
python3 scripts/ms-todo-oauth.py logout
```

Output: `✓ Login information cleared`

Only use when the user explicitly asks to switch accounts or clear login data. Under normal circumstances, the token is cached and login is automatic.

---

### List Management

#### `lists` — List all task lists

```bash
python3 scripts/ms-todo-oauth.py lists
python3 scripts/ms-todo-oauth.py -v lists  # with IDs and creation dates
```

**Output example:**

```
📋 Task Lists (3 total):

1. 任务
   ID: AQMkADAwATYwMAItYTQwZC04OThhLTAwAi0wMAoALgAAA0QJKpxW32BIsIlHaM...
   Created: 2024-12-15T08:30:00Z
2. Work
3. Shopping
```

#### `create-list` — Create a new list

```bash
python3 scripts/ms-todo-oauth.py create-list "<name>"
```

| Argument | Required | Description                                     |
| -------- | -------- | ----------------------------------------------- |
| `name` | Yes      | Name of the new list (supports Unicode/Chinese) |

**Example:**

```bash
python3 scripts/ms-todo-oauth.py create-list "项目 A"
```

Output: `✓ List created: 项目 A`

#### `delete-list` — Delete a list

```bash
python3 scripts/ms-todo-oauth.py delete-list "<name>" [-y]
```

| Argument/Option | Required | Description                |
| --------------- | -------- | -------------------------- |
| `name`        | Yes      | Name of the list to delete |
| `-y, --yes`   | No       | Skip confirmation prompt   |

> ⚠️ **This is a destructive operation**. Without `-y`, the command will prompt for confirmation. All tasks in the list will be deleted. Consider asking the user before deleting important lists.

Output: `✓ List deleted: <name>`

**Exit code**: 1 if list not found, 0 on success

---

### Task Operations

#### `add` — Add a new task

```bash
python3 scripts/ms-todo-oauth.py add "<title>" [options]
```

| Option                | Required | Default        | Description                                                                                                                                                                                                                             |
| --------------------- | -------- | -------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `title`             | Yes      | —             | Task title (positional argument, supports Unicode/Chinese/emojis)                                                                                                                                                                       |
| `-l, --list`        | No       | (default list) | Target list name. If not specified, uses your Microsoft To Do default list.                                                                                                                                                             |
| `-p, --priority`    | No       | `normal`     | Priority:`low`, `normal`, `high`                                                                                                                                                                                                  |
| `-d, --due`         | No       | —             | Due date. Accepts days from now (`3` or `3d`) or date (`2026-02-15`). **Note:** Only date is supported by Microsoft To Do API, not time.                                                                                    |
| `-r, --reminder`    | No       | —             | Reminder datetime. Formats:`3h` (hours from now), `2d` (days from now), `2026-02-15 14:30` (date+time with space, needs quotes), `2026-02-15T14:30:00` (ISO format), `2026-02-15` (date only, defaults to 09:00).             |
| `-R, --recurrence`  | No       | —             | Recurrence pattern. Formats:`daily` (every day), `weekdays` (Mon-Fri), `weekly` (every week), `monthly` (every month). With interval: `daily:2` (every 2 days), `weekly:3` (every 3 weeks), `monthly:2` (every 2 months). |
| `-D, --description` | No       | —             | Task description/notes (supports multiline with quotes)                                                                                                                                                                                 |
| `-t, --tags`        | No       | —             | Comma-separated tags/categories (e.g.,`"work,urgent"`)                                                                                                                                                                                |
| `--create-list`     | No       | False          | Create the list if it doesn't exist (deprecated, lists auto-create now)                                                                                                                                                                 |

**Auto-created lists**: If the specified list doesn't exist, it will be automatically created.

**Output example:**

```
✓ Task added: Complete report
```

**With recurrence:**

```
✓ Task added: Daily standup
🔄 Recurring task created
```

**Examples:**

```bash
# Simple task
python3 scripts/ms-todo-oauth.py add "Buy milk" -l "Shopping"

# High priority task due in 3 days
python3 scripts/ms-todo-oauth.py add "Submit report" -l "Work" -p high -d 3

# Task with reminder in 2 hours
python3 scripts/ms-todo-oauth.py add "Call client" -r 2h

# Task with specific date and time reminder
python3 scripts/ms-todo-oauth.py add "Meeting" -d 2026-03-15 -r "2026-03-15 14:30"

# Daily recurring task
python3 scripts/ms-todo-oauth.py add "Daily standup" -l "Work" -R daily

# Weekday recurring task  
python3 scripts/ms-todo-oauth.py add "Gym" -R weekdays -l "Personal"

# Task with all options
python3 scripts/ms-todo-oauth.py add "Project Review" \
  -l "Work" \
  -p high \
  -d 7 \
  -r "2026-02-20 14:00" \
  -D "Review Q1 deliverables and prepare presentation" \
  -t "work,important,meeting"

# Chinese task with emoji
python3 scripts/ms-todo-oauth.py add "🎉 完成项目" -l "任务" -p high
```

#### `complete` — Mark a task as completed

```bash
python3 scripts/ms-todo-oauth.py complete "<title>" [-l "<list>"]
```

| Option         | Required | Default        | Description                      |
| -------------- | -------- | -------------- | -------------------------------- |
| `title`      | Yes      | —             | **Exact** task title       |
| `-l, --list` | No       | (default list) | List name where the task resides |

**Title matching**: Requires **exact match**. If unsure of exact title, use `search` first.

Output: `✓ Task completed: <title>`

**Exit code**: 1 if task not found, 0 on success

#### `delete` — Delete a task

```bash
python3 scripts/ms-todo-oauth.py delete "<title>" [-l "<list>"] [-y]
```

| Option         | Required | Default        | Description                      |
| -------------- | -------- | -------------- | -------------------------------- |
| `title`      | Yes      | —             | **Exact** task title       |
| `-l, --list` | No       | (default list) | List name where the task resides |
| `-y, --yes`  | No       | —             | Skip confirmation prompt         |

> ⚠️ **Destructive operation**. Without `-y`, will prompt for confirmation.

Output: `✓ Task deleted: <title>`

**Exit code**: 1 if task not found, 0 on success

---

### Task Views

#### `tasks` — List tasks in a specific list

```bash
python3 scripts/ms-todo-oauth.py tasks "<list>" [-a]
```

| Option        | Required | Description                                        |
| ------------- | -------- | -------------------------------------------------- |
| `list`      | Yes      | List name (exact match)                            |
| `-a, --all` | No       | Include completed tasks (default: incomplete only) |

**Output example:**

```
📋 Tasks in list "Work" (2 total):

1. [In Progress] Write documentation ⭐
2. [In Progress] Review PR
```

**With `-a` flag:**

```
📋 Tasks in list "Work" (3 total):

1. [In Progress] Write documentation ⭐
2. [Completed] Submit report
3. [In Progress] Review PR
```

**Exit code**: 1 if list not found, 0 on success

#### `pending` — All incomplete tasks across all lists

```bash
python3 scripts/ms-todo-oauth.py pending [-g]
```

| Option          | Required | Description           |
| --------------- | -------- | --------------------- |
| `-g, --group` | No       | Group results by list |

**Output example (with `-g`):**

```
📋 All incomplete tasks (3 total):

📂 Work:
  [In Progress] Write documentation ⭐
  [In Progress] Review PR

📂 Shopping:
  [In Progress] Buy groceries
```

**Without `-g`:**

```
📋 All incomplete tasks (3 total):

[In Progress] Write documentation ⭐
   List: Work
[In Progress] Review PR
   List: Work
[In Progress] Buy groceries
   List: Shopping
```

#### `today` — Tasks due today

```bash
python3 scripts/ms-todo-oauth.py today
```

Lists incomplete tasks with due date matching today's date.

**Output example:**

```
📅 Tasks due today (2 total):

[In Progress] Submit report ⭐
   List: Work
[In Progress] Buy groceries
   List: Shopping
```

If no tasks: `📅 No tasks due today`

#### `overdue` — Overdue tasks

```bash
python3 scripts/ms-todo-oauth.py overdue
```

Lists incomplete tasks past their due date, sorted by days overdue.

**Output example:**

```
⚠️  Overdue tasks (1 total):

[In Progress] Submit report ⭐
   List: Work
   Overdue: 3 days
```

If no overdue tasks: `✓ No overdue tasks`

#### `detail` — View full task details

```bash
python3 scripts/ms-todo-oauth.py detail "<title>" [-l "<list>"]
```

| Option         | Required | Default        | Description                                        |
| -------------- | -------- | -------------- | -------------------------------------------------- |
| `title`      | Yes      | —             | Task title (supports**partial/fuzzy match**) |
| `-l, --list` | No       | (default list) | List name                                          |

**Fuzzy matching**: Matches tasks containing the search string (case-insensitive).

When multiple tasks match:

- Prefers **incomplete** tasks over completed
- Returns most recently modified task

**Output example:**

```
============================================================
📌 Task Details
============================================================

📋 Title: Complete Q1 Report
🔖 Status: [In Progress]
⚡ Priority: ⭐ High
📅 Created: 2026-01-15 08:30:00
📝 Modified: 2026-02-10 14:22:00
⏰ Due: 2026-02-20 00:00:00
🔔 Reminder: 2026-02-20 09:00:00

📝 Notes:
- Review sales figures
- Include charts
- Prepare for board meeting

🏷️  Categories: work, important, Q1

🔄 Recurrence:
   Every week on Monday
   Start date: 2026-02-17
   No end date

============================================================
```

#### `search` — Search tasks by keyword

```bash
python3 scripts/ms-todo-oauth.py search "<keyword>"
```

Searches across **all lists** in both task titles and descriptions (case-insensitive).

**Output example:**

```
🔍 Search results for "report" (2 found):

[In Progress] Complete Q1 Report ⭐
   List: Work
   Notes: Review sales figures...

[Completed] Submit weekly report
   List: Work
```

#### `stats` — Task statistics

```bash
python3 scripts/ms-todo-oauth.py stats
```

Shows aggregate statistics across all lists.

**Output example:**

```
📊 Task Statistics:

  Total lists: 3
  Total tasks: 15
  Completed: 10
  Pending: 5
  High priority: 2
  Overdue: 1

  Completion rate: 66.7%
```

#### `export` — Export all tasks to JSON

```bash
python3 scripts/ms-todo-oauth.py export [-o "<filename>"]
```

| Option           | Required | Default              | Description      |
| ---------------- | -------- | -------------------- | ---------------- |
| `-o, --output` | No       | `todo_export.json` | Output file path |

Exports complete task data from all lists in JSON format.

**Output:** `✓ Tasks exported to: <filename>`

**JSON structure:**

```json
{
  "Work": [
    {
      "id": "AQMkADAwATYwMAItYTQw...",
      "title": "Complete report",
      "status": "notStarted",
      "importance": "high",
      "createdDateTime": "2026-01-15T08:30:00Z",
      "dueDateTime": {
        "dateTime": "2026-02-20T00:00:00.0000000",
        "timeZone": "UTC"
      },
      "body": {
        "content": "Review Q1 numbers",
        "contentType": "text"
      },
      "categories": ["work", "important"]
    }
  ],
  "Shopping": [...]
}
```

---

## Error Handling

### Exit Codes

| Code  | Meaning                                                                   |
| ----- | ------------------------------------------------------------------------- |
| `0` | Success                                                                   |
| `1` | Failure (not logged in, API error, invalid arguments, resource not found) |
| `2` | Invalid command-line arguments                                            |

### Common Error Messages

| Error                                           | Cause                             | Resolution                                                                  |
| ----------------------------------------------- | --------------------------------- | --------------------------------------------------------------------------- |
| `❌ Not logged in`                            | No cached token or token expired  | Run `login get` then `login verify <code>`                              |
| `ModuleNotFoundError: No module named 'msal'` | Dependencies not installed        | Run `pip install -r requirements.txt`                      |
| `❌ List not found: <name>`                   | Specified list does not exist     | Check list name with `lists` command. Note: exact match required.         |
| `❌ Task not found: <name>`                   | No task with exact matching title | Use `search` to find exact title, or `tasks "<list>"` to list all tasks |
| `❌ Error: Invalid isoformat string`          | DateTime parsing error            | This should not occur in v1.1.0+. If you see this, report as bug.           |
| `❌ Error: Unsupported HTTP method`           | Internal API error                | This should not occur in v1.1.0+. If you see this, report as bug.           |
| `❌ Error: <API error message>`               | Microsoft Graph API error         | Retry; check network; use `--debug` for full details                      |
| `Network error` / `Connection timeout`      | No internet or API unreachable    | Check network connection; verify access to graph.microsoft.com              |

---

## Testing

This skill includes a comprehensive test suite to ensure reliability.

### Automated Testing

Run the full test suite:

```bash
cd <skill-directory>
python3 test_ms_todo_oauth.py
```

**Prerequisites:**

- Must be authenticated (logged in) before running tests
- Internet connection required
- Approximately 2-3 minutes to complete

**Test Coverage** (29 tests):

- ✅ Authentication (login/logout)
- ✅ List management (create, delete, list)
- ✅ Basic task operations (add, complete, delete, list)
- ✅ Task options (priorities, due dates, reminders, descriptions, tags)
- ✅ Recurring tasks (daily, weekly, weekdays, monthly, custom intervals)
- ✅ Task views (today, overdue, pending, search, stats)
- ✅ Data export and validation
- ✅ Error handling (non-existent resources)
- ✅ Unicode support (Chinese characters, emojis)

**Expected output:**

```
========================================================================
TEST SUMMARY
========================================================================

Total tests: 29
Passed: 29
Failed: 0
Pass rate: 100.0%

========================================================================
🎉 ALL TESTS PASSED! 🎉
========================================================================
```

### Manual Testing

For manual verification, see `MANUAL_TEST_CHECKLIST.txt` which provides:

- Step-by-step test procedures
- Expected outcomes
- 9 test categories covering all functionality

### Test Cleanup

The automated test suite:

- Creates a temporary test list (e.g., `🧪 Test List 14:23:45`)
- Runs all tests in isolation
- Deletes the test list on completion
- Cleans up any temporary files

If tests are interrupted, you may need to manually delete leftover test lists.

---

## Agent Usage Guidelines

### Critical Rules

1. **Working directory**: Always `cd` to the directory containing this SKILL.md before running commands.
2. **Dependency installation**: Before first use or when encountering import errors, ensure all dependencies are installed.
3. **Check authentication first**: Before any operation, verify authentication status:

   ```bash
   python3 scripts/ms-todo-oauth.py lists
   ```

   If this returns "Not logged in" error (exit code 1), initiate the login flow.
4. **Task list organization**: When adding tasks:

   - First, run `lists` to see available task lists
   - If user doesn't specify a list, tasks will be added to their **default list** (usually "Tasks" or "任务")
   - Intelligently categorize tasks into appropriate lists:
     - Work tasks → "Work" list
     - Personal errands → "Personal" or default list
     - Shopping → "Shopping" list
     - Project-specific → Use project name as list
   - Lists will be auto-created if they don't exist
   - Support Chinese list names and Unicode characters
5. **Destructive operations**: For `delete` and `delete-list`:

   - These commands prompt for confirmation by default (blocking behavior)
   - Use `-y` flag ONLY when:
     - User has explicitly requested to delete without confirmation
     - The deletion intent is unambiguous and confirmed through conversation
   - When in doubt, ask the user for confirmation instead of using `-y`
   - These operations return exit code 1 on failure (resource not found)
6. **Global option placement**: `-v`, `--debug`, and `--reauth` must come BEFORE the subcommand:

   - ✅ `python3 scripts/ms-todo-oauth.py -v lists`
   - ❌ `python3 scripts/ms-todo-oauth.py lists -v`
7. **Login flow**:

   - Do NOT call `login verify` until user confirms they've completed browser authentication
   - Each authorization code can only be used once
   - If verify fails, you must run `login get` again for a new code
8. **Error handling**:

   - Check exit codes: 0 = success, 1 = failure, 2 = invalid arguments
   - Parse error messages to provide helpful guidance
   - Use `--debug` flag when troubleshooting API issues

### Recommended Workflow for Agents

```
Step 1: Setup and Authentication Check
---------------------------------------
cd <skill_directory>

python3 scripts/ms-todo-oauth.py lists          # Test auth & see available lists

If exit code is 1 and output contains "Not logged in":
  a. python3 scripts/ms-todo-oauth.py login get
  b. Present URL to user
  c. Explain: "Visit this URL, login, and copy the 'code' parameter from callback URL"
  d. Wait for user to provide authorization code
  e. python3 scripts/ms-todo-oauth.py login verify "<code>"
  f. Verify success (exit code 0)

Step 2: Task Analysis and List Selection
-----------------------------------------
When user requests to add task(s):
  a. Analyze task context from user's description
  b. Review available lists (from Step 1 output)
  c. Choose appropriate list or use default:
     - Work-related → "Work"
     - Personal errands → "Personal" or default
     - Shopping items → "Shopping"
     - Project-specific → "<ProjectName>"
  d. If list doesn't exist, it will be auto-created

Step 3: Execute Operation
--------------------------
Add task with appropriate options:
  python3 scripts/ms-todo-oauth.py add "Task Title" \
    -l "Work" \
    -p high \
    -d 3 \
    -r 2h \
    -D "Detailed description" \
    -t "tag1,tag2"

Step 4: Verify and Report
--------------------------
Check exit code:
  - 0: Success → Confirm to user
  - 1: Failure → Parse error, provide guidance
  - 2: Invalid args → Fix command syntax

Optionally verify:
  python3 scripts/ms-todo-oauth.py tasks "<list>"  # Show updated list
```

### Task Title Matching Rules

- **Exact match required**: `complete`, `delete` commands
- **Partial/fuzzy match supported**: `detail`, `search` commands
- **Case-insensitive**: All search operations
- **Best practice**: Use `search` first to find exact title, then use it in subsequent commands

**Example workflow:**

```bash
# Find task with fuzzy search
python3 scripts/ms-todo-oauth.py search "report"
# Output shows: "Complete Q1 Report"

# Use exact title from search results
python3 scripts/ms-todo-oauth.py complete "Complete Q1 Report" -l "Work"
```

### Default List Behavior

- When `-l` is not specified, operations use the Microsoft To Do default list
- The default list is typically named "Tasks" (English) or "任务" (Chinese)
- To target a specific list, always provide `-l "<ListName>"`

### Example Task Categorization

**User request:** "Add these tasks: buy milk, finish report, call dentist"

**Agent approach:**

```bash
# First check available lists
python3 scripts/ms-todo-oauth.py lists

# Categorize intelligently:
python3 scripts/ms-todo-oauth.py add "Buy milk" -l "Shopping"
python3 scripts/ms-todo-oauth.py add "Finish report" -l "Work" -p high -d 2
python3 scripts/ms-todo-oauth.py add "Call dentist" -l "Personal"
# Or use default list if no specific context: add "Call dentist"
```

---

## Quick Reference

### Common Workflows

**Daily task review:**

```bash
python3 scripts/ms-todo-oauth.py today          # Check today's tasks
python3 scripts/ms-todo-oauth.py overdue        # Check overdue tasks
python3 scripts/ms-todo-oauth.py -v pending -g  # Review all pending, grouped
```

**Adding various task types:**

```bash
# Simple task (default list)
python3 scripts/ms-todo-oauth.py add "Buy milk"

# Work task with priority and deadline
python3 scripts/ms-todo-oauth.py add "Quarterly review" -l "Work" -p high -d 7

# Task with reminder
python3 scripts/ms-todo-oauth.py add "Call client" -r 3h

# Detailed task with all options
python3 scripts/ms-todo-oauth.py add "Project meeting" \
  -l "Work" \
  -p high \
  -d 2026-03-15 \
  -r "2026-03-15 14:30" \
  -D "Discuss Q1 goals and resource allocation" \
  -t "meeting,important,Q1"

# Recurring tasks
python3 scripts/ms-todo-oauth.py add "Daily standup" -R daily -l "Work"
python3 scripts/ms-todo-oauth.py add "Weekly review" -R weekly -d 7
python3 scripts/ms-todo-oauth.py add "Gym" -R weekdays -l "Personal"
python3 scripts/ms-todo-oauth.py add "Monthly report" -R monthly -p high
```

**Task completion workflow:**

```bash
# Search for task
python3 scripts/ms-todo-oauth.py search "report"

# Complete using exact title from search results
python3 scripts/ms-todo-oauth.py complete "Quarterly review" -l "Work"
```

**Data management:**

```bash
# Export for backup
python3 scripts/ms-todo-oauth.py export -o "backup_$(date +%Y%m%d).json"

# View statistics
python3 scripts/ms-todo-oauth.py stats
```

---

## Changelog

### Version 1.1.0 (Current)

- ✅ **Fixed**: DateTime parsing errors (Microsoft's 7-decimal format)
- ✅ **Fixed**: HTTP method parameter order bugs
- ✅ **Fixed**: Missing `start_date` parameter in `create_task()`
- ✅ **Fixed**: Missing `complete_task()` method
- ✅ **Fixed**: Error exit codes now correctly return 1 on failure
- ✅ **Added**: Comprehensive test suite (29 automated tests)
- ✅ **Added**: Better error messages and troubleshooting
- ✅ **Improved**: OAuth2 authentication flow documentation
- ✅ **Improved**: Unicode and emoji support documentation
- ✅ **Improved**: Agent usage guidelines

### Version 1.0.2 (Previous)

- Initial release with OAuth2 authentication
- Basic task and list management
- Recurring task support
- Multiple task views
- Data export functionality

---

## Troubleshooting

### Authentication Issues

**Problem:** `❌ Not logged in`

- **Solution**: Run `login get`, complete browser flow, then `login verify <code>`

**Problem:** `❌ Token acquisition failed: invalid_grant`

- **Cause**: Authorization code already used or expired
- **Solution**: Run `login get` again to get a fresh code

**Problem:** Login worked but now getting "Not logged in" again

- **Cause**: Token expired and auto-refresh failed
- **Solution**: Run `--reauth` to force fresh login:
  ```bash
  python3 scripts/ms-todo-oauth.py --reauth lists
  ```

### Import/Dependency Issues

**Problem:** `ModuleNotFoundError: No module named 'msal'`

- **Solution**: Install dependencies: `pip install -r requirements.txt`

### API/Network Issues

**Problem:** Connection timeout or network errors

- **Check**: Internet connection
- **Check**: Can you access https://graph.microsoft.com in browser?
- **Try**: Using `--debug` flag to see full API request/response

**Problem:** Unexpected API errors

- **Try**: Re-authenticate: `python3 scripts/ms-todo-oauth.py --reauth lists`
- **Try**: Debug mode: `python3 scripts/ms-todo-oauth.py --debug <command>`

### Task/List Not Found

**Problem:** `❌ Task not found: <title>`

- **Solution**: Use `search` to find exact title
- **Note**: `complete` and `delete` require exact title match

**Problem:** `❌ List not found: <name>`

- **Solution**: Run `lists` to see exact list names
- **Note**: List names are case-sensitive

### Test Failures

**Problem:** Tests failing with datetime errors

- **Solution**: Ensure you've applied all v1.1.0 fixes
- **Check**: Verify `_parse_ms_datetime()` helper function exists

**Problem:** Tests failing with "Not logged in"

- **Solution**: Authenticate before running tests:
  ```bash
  python3 scripts/ms-todo-oauth.py login get
  # Complete browser flow
  python3 scripts/ms-todo-oauth.py login verify <code>
  # Then run tests
  python3 test_ms_todo_oauth.py
  ```

---

## Additional Resources

- **Test Suite**: `test_ms_todo_oauth.py` - Automated tests
- **Manual Tests**: `MANUAL_TEST_CHECKLIST.txt` - Step-by-step testing guide
- **Quick Reference**: `QUICK_REFERENCE.txt` - Command cheat sheet
- **Bug Fixes**: `COMPLETE_FIX_PATCH.txt` - Documentation of v1.1.0 fixes

---

## Support & Contributing

**Reporting Issues:**

- Provide error message and command used
- Include output from `--debug` flag if applicable
- Note your Python version: `python3 --version`
- Note your OS: Windows/Mac/Linux

**Testing New Features:**

- Always run the test suite after code changes
- Add new test cases to `test_ms_todo_oauth.py` for new features
- Update `MANUAL_TEST_CHECKLIST.txt` with manual test procedures

---

## License

MIT License - See LICENSE file for details

---

**Version**: 1.1.0
**Last Updated**: 2026-02-13
**Status**: ✅ Fully Tested & Production Ready

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "nathanatgit",
  "slug": "ms-todo-oauth",
  "displayName": "Ms Todo Oauth",
  "latest": {
    "version": "1.0.4",
    "publishedAt": 1770972049060,
    "commit": "https://github.com/openclaw/skills/commit/236f7c411ff67834800e654bcc13918595bbc7b7"
  },
  "history": []
}
```

### requirements.txt

```text
# Microsoft To Do Sync Dependencies
# These are the minimum required versions for this skill to function properly
# For reproducible builds, consider using 'pip freeze' or 'uv lock' to generate exact versions

# Microsoft Authentication Library (MSAL) - for Azure AD authentication
msal>=1.34.0

# HTTP library for API requests
requests>=2.32.5
```

### scripts/MANUAL_TEST_CHECKLIST.txt

```text
MANUAL TEST CHECKLIST FOR ms-todo-oauth
======================================

Use this checklist to manually verify all functionality works correctly.
Check off each item as you test it.

PREREQUISITES:
--------------
[ ] Authenticated (uv run scripts/ms-todo-oauth.py lists works)

TEST CATEGORY 1: LIST MANAGEMENT
---------------------------------
[ ] List all task lists
    Command: uv run scripts/ms-todo-oauth.py lists
    Expected: Shows all your task lists

[ ] List with verbose mode
    Command: uv run scripts/ms-todo-oauth.py lists -v
    Expected: Shows list IDs and creation dates

[ ] Create a new list
    Command: uv run scripts/ms-todo-oauth.py create-list "Test List"
    Expected: ✓ List created: Test List

[ ] Delete a list
    Command: uv run scripts/ms-todo-oauth.py delete-list "Test List" -y
    Expected: ✓ List deleted: Test List


TEST CATEGORY 2: BASIC TASK OPERATIONS
---------------------------------------
[ ] Add simple task
    Command: uv run scripts/ms-todo-oauth.py add -l "任务" "Simple task"
    Expected: ✓ Task added: Simple task

[ ] List tasks
    Command: uv run scripts/ms-todo-oauth.py tasks "任务"
    Expected: Shows all incomplete tasks in the list

[ ] List all tasks (including completed)
    Command: uv run scripts/ms-todo-oauth.py tasks "任务" -a
    Expected: Shows both complete and incomplete tasks

[ ] View task details
    Command: uv run scripts/ms-todo-oauth.py detail -l "任务" "Simple task"
    Expected: Shows detailed task information

[ ] Complete a task
    Command: uv run scripts/ms-todo-oauth.py complete -l "任务" "Simple task"
    Expected: ✓ Task completed: Simple task

[ ] Delete a task
    Command: uv run scripts/ms-todo-oauth.py delete -l "任务" "Simple task" -y
    Expected: ✓ Task deleted: Simple task


TEST CATEGORY 3: TASK WITH OPTIONS
-----------------------------------
[ ] Add task with high priority
    Command: uv run scripts/ms-todo-oauth.py add -l "任务" "Urgent task" -p high
    Expected: ✓ Task added (shows ⭐ in task list)

[ ] Add task with low priority
    Command: uv run scripts/ms-todo-oauth.py add -l "任务" "Low priority" -p low
    Expected: ✓ Task added

[ ] Add task due in 3 days
    Command: uv run scripts/ms-todo-oauth.py add -l "任务" "Due in 3 days" -d 3
    Expected: ✓ Task added

[ ] Add task with specific date
    Command: uv run scripts/ms-todo-oauth.py add -l "任务" "Specific date" -d 2026-03-15
    Expected: ✓ Task added

[ ] Add task with reminder (3 hours)
    Command: uv run scripts/ms-todo-oauth.py add -l "任务" "Reminder test" -r 3h
    Expected: ✓ Task added

[ ] Add task with reminder (specific datetime)
    Command: uv run scripts/ms-todo-oauth.py add -l "任务" "Specific reminder" -r "2026-03-15 14:30"
    Expected: ✓ Task added

[ ] Add task with description
    Command: uv run scripts/ms-todo-oauth.py add -l "任务" "With notes" -D "Detailed description here"
    Expected: ✓ Task added

[ ] Add task with tags
    Command: uv run scripts/ms-todo-oauth.py add -l "任务" "Tagged task" -t "work,important,urgent"
    Expected: ✓ Task added


TEST CATEGORY 4: RECURRING TASKS
---------------------------------
[ ] Add daily recurring task
    Command: uv run scripts/ms-todo-oauth.py add -l "任务" "Daily task" -R daily
    Expected: ✓ Task added, 🔄 Recurring task created

[ ] Add weekly recurring task
    Command: uv run scripts/ms-todo-oauth.py add -l "任务" "Weekly task" -R weekly
    Expected: ✓ Task added, 🔄 Recurring task created

[ ] Add weekdays recurring task
    Command: uv run scripts/ms-todo-oauth.py add -l "任务" "Weekday task" -R weekdays
    Expected: ✓ Task added, 🔄 Recurring task created

[ ] Add monthly recurring task
    Command: uv run scripts/ms-todo-oauth.py add -l "任务" "Monthly task" -R monthly
    Expected: ✓ Task added, 🔄 Recurring task created

[ ] Add recurring with interval (every 2 days)
    Command: uv run scripts/ms-todo-oauth.py add -l "任务" "Every 2 days" -R daily:2
    Expected: ✓ Task added, 🔄 Recurring task created


TEST CATEGORY 5: TASK VIEWS
----------------------------
[ ] View today's tasks
    Command: uv run scripts/ms-todo-oauth.py today
    Expected: Shows tasks due today

[ ] View overdue tasks
    Command: uv run scripts/ms-todo-oauth.py overdue
    Expected: Shows overdue tasks

[ ] View all pending tasks
    Command: uv run scripts/ms-todo-oauth.py pending
    Expected: Shows all incomplete tasks

[ ] View pending tasks grouped by list
    Command: uv run scripts/ms-todo-oauth.py pending -g
    Expected: Shows incomplete tasks organized by list


TEST CATEGORY 6: SEARCH AND STATS
----------------------------------
[ ] Search for tasks
    Command: uv run scripts/ms-todo-oauth.py search "test"
    Expected: Shows tasks matching "test"

[ ] View statistics
    Command: uv run scripts/ms-todo-oauth.py stats
    Expected: Shows task statistics (total, completed, pending, etc.)


TEST CATEGORY 7: DATA MANAGEMENT
---------------------------------
[ ] Export tasks to JSON
    Command: uv run scripts/ms-todo-oauth.py export -o my_tasks.json
    Expected: ✓ Tasks exported to: my_tasks.json

[ ] Verify export file exists and is valid JSON
    Command: cat my_tasks.json | python -m json.tool
    Expected: Pretty-printed JSON without errors


TEST CATEGORY 8: EDGE CASES
----------------------------
[ ] Add task to non-existent list (should create it)
    Command: uv run scripts/ms-todo-oauth.py add -l "New List" "Task in new list" --create-list
    Expected: Creates list and adds task

[ ] Try to complete non-existent task
    Command: uv run scripts/ms-todo-oauth.py complete -l "任务" "NonExistentTask"
    Expected: ❌ Task not found: NonExistentTask

[ ] Try to delete non-existent list
    Command: uv run scripts/ms-todo-oauth.py delete-list "NonExistentList" -y
    Expected: ❌ List not found: NonExistentList

[ ] Task with Chinese/Unicode characters
    Command: uv run scripts/ms-todo-oauth.py add -l "任务" "中文任务测试"
    Expected: ✓ Task added: 中文任务测试

[ ] Task with emojis
    Command: uv run scripts/ms-todo-oauth.py add -l "任务" "🎉 Emoji task 🚀"
    Expected: ✓ Task added


TEST CATEGORY 9: AUTHENTICATION
--------------------------------
[ ] View current authentication status
    Command: uv run scripts/ms-todo-oauth.py lists
    Expected: Shows lists (if authenticated) or error message (if not)

[ ] Logout
    Command: uv run scripts/ms-todo-oauth.py logout
    Expected: ✓ Login information cleared

[ ] Login - Get authorization URL
    Command: uv run scripts/ms-todo-oauth.py login get
    Expected: Shows OAuth2 URL to visit

[ ] Login - Verify with code
    Command: uv run scripts/ms-todo-oauth.py login verify <code>
    Expected: ✓ Authentication successful!


COMPLETION CHECKLIST
---------------------
Total categories: 9
Categories completed: [ ] / 9

Notes:
- Any failed tests? List them here:


- Any unexpected behavior? List here:


- Overall assessment: [ ] PASS  [ ] FAIL


Date tested: _______________
Tested by: _______________
```

### scripts/QUICK_REFERENCE.txt

```text
MS-TODO-OAUTH QUICK REFERENCE
============================

QUICK START
-----------
1. Login:
   uv run scripts/ms-todo-oauth login get
   uv run scripts/ms-todo-oauth login verify <code>

2. List your task lists:
   uv run scripts/ms-todo-oauth lists

3. Add a task:
   uv run scripts/ms-todo-oauth add -l "任务" "My task"

4. List tasks:
   uv run scripts/ms-todo-oauth tasks "任务"


COMMON COMMANDS
===============

Authentication:
---------------
Login:                  ms-todo-oauth login get
Complete login:         ms-todo-oauth login verify <code>
Logout:                 ms-todo-oauth logout

List Management:
----------------
List all lists:         ms-todo-oauth lists
Create list:            ms-todo-oauth create-list "List Name"
Delete list:            ms-todo-oauth delete-list "List Name" -y

Basic Tasks:
------------
Add task:               ms-todo-oauth add -l "List" "Task Title"
List tasks:             ms-todo-oauth tasks "List"
List all (+ completed): ms-todo-oauth tasks "List" -a
Complete task:          ms-todo-oauth complete -l "List" "Task Title"
Delete task:            ms-todo-oauth delete -l "List" "Task Title" -y
View details:           ms-todo-oauth detail -l "List" "Task Title"

Task Options:
-------------
Priority:               -p high|normal|low
Due date (days):        -d 3                    (3 days from now)
Due date (specific):    -d 2026-12-31
Reminder (hours):       -r 3h
Reminder (days):        -r 2d
Reminder (specific):    -r "2026-12-31 14:30"
Description:            -D "Task description"
Tags:                   -t "tag1,tag2,tag3"
Recurrence:             -R daily|weekly|weekdays|monthly
Recurrence interval:    -R daily:2              (every 2 days)

Task Views:
-----------
Today's tasks:          ms-todo-oauth today
Overdue tasks:          ms-todo-oauth overdue
All pending:            ms-todo-oauth pending
Pending (grouped):      ms-todo-oauth pending -g
Search:                 ms-todo-oauth search "keyword"
Statistics:             ms-todo-oauth stats

Data Management:
----------------
Export:                 ms-todo-oauth export -o filename.json

Other Options:
--------------
Verbose output:         -v
Debug mode:             --debug
Skip confirmation:      -y


EXAMPLES
========

1. Add high priority task due tomorrow with reminder:
   ms-todo-oauth add -l "Work" "Finish report" -p high -d 1 -r 3h

2. Add weekly meeting reminder:
   ms-todo-oauth add -l "Work" "Team meeting" -R weekly -r "2026-02-17 09:00"

3. Add task with all features:
   ms-todo-oauth add -l "Work" "Project Review" \
     -p high \
     -d 7 \
     -r "2026-02-20 14:00" \
     -D "Review Q1 project deliverables and prepare presentation" \
     -t "work,important,meeting"

4. Create daily habit tracking:
   ms-todo-oauth add -l "Habits" "Morning exercise" -R daily -r 8h

5. Search across all lists:
   ms-todo-oauth search "meeting"

6. View all work tasks:
   ms-todo-oauth tasks "Work" -a

7. Export everything:
   ms-todo-oauth export -o backup_$(date +%Y%m%d).json


TIPS & TRICKS
=============

1. Default list:
   If you omit -l, the command uses your default list (usually "任务")

2. Partial matching:
   Task titles support partial matching for detail/complete/delete commands

3. Chinese characters:
   Fully supported in titles, descriptions, and tags

4. Confirmation prompts:
   Use -y flag to skip confirmation for delete operations

5. Verbose mode:
   Add -v to any command to see more details (IDs, timestamps, etc.)

6. Date formats:
   - Relative: "3" or "3d" (days from now)
   - Absolute: "2026-12-31"
   - With time: "2026-12-31 14:30"

7. Recurring patterns:
   - Simple: daily, weekly, weekdays, monthly
   - With interval: daily:2, weekly:3, monthly:2

8. Tags for organization:
   Use tags to categorize tasks: -t "work,urgent,client-a"


COMMON WORKFLOWS
================

Daily Review:
-------------
1. ms-todo-oauth today            # Check today's tasks
2. ms-todo-oauth overdue          # Check overdue tasks
3. ms-todo-oauth pending -g       # Review all pending by list

Weekly Planning:
----------------
1. ms-todo-oauth pending -g       # Review all pending
2. ms-todo-oauth add ...          # Add new tasks for the week
3. ms-todo-oauth stats            # Check overall progress

Task Management:
----------------
1. ms-todo-oauth tasks "任务"     # See what's active
2. ms-todo-oauth complete ...     # Complete finished tasks
3. ms-todo-oauth add ...          # Add new tasks
4. ms-todo-oauth export -o backup.json  # Weekly backup


TESTING
=======

Run comprehensive tests:
  python3 test_ms_todo_sync.py

Manual testing:
  See MANUAL_TEST_CHECKLIST.txt


TROUBLESHOOTING
===============

"Not logged in":
  uv run scripts/ms-todo-oauth login get
  uv run scripts/ms-todo-oauth login verify <code>

"List not found":
  Check exact list name: ms-todo-oauth lists
  Use quotes for names with spaces

"Task not found":
  Use exact or partial match
  Check with: ms-todo-oauth tasks "List" -a

"Unsupported HTTP method":
  This bug should be fixed - verify you applied all fixes

Connection errors:
  Check internet connection
  Verify Microsoft services are accessible


FOR MORE HELP
=============

- Detailed command help: ms-todo-oauth <command> -h
- Full documentation: See main README
- Test suite: See TEST_README.txt
- Manual checklist: See MANUAL_TEST_CHECKLIST.txt
```

### scripts/TEST_README.txt

```text
MS-TODO-OAUTH TEST SUITE
=======================

This package contains comprehensive testing tools for ms-todo-oauth.py to verify
all functionality works correctly after fixes or updates.

FILES INCLUDED:
---------------
1. test_ms_todo_sync.py         - Automated test script (29 tests)
2. MANUAL_TEST_CHECKLIST.txt    - Manual testing checklist
3. TEST_README.txt              - This file


OPTION 1: AUTOMATED TESTING (RECOMMENDED)
==========================================

Prerequisites:
--------------
1. You must be authenticated (logged in) before running tests
2. The script will create and delete a test list automatically
3. Requires Python 3.7+ and the same dependencies as ms-todo-oauth.py

How to Run:
-----------
1. Navigate to your project directory:
   cd ~/clawd/skills/ms-todo-oauth

2. Make the test script executable:
   chmod +x test_ms_todo_sync.py

3. Run the automated tests:
   python3 test_ms_todo_sync.py

   OR if using uv:
   uv run test_ms_todo_sync.py

What It Tests:
--------------
The automated script runs 29 comprehensive tests covering:

✓ List Management (3 tests)
  - List all task lists
  - Create new list
  - Delete list

✓ Basic Task Operations (6 tests)
  - Add simple task
  - List tasks
  - View task details
  - Search tasks
  - Complete task
  - Delete task

✓ Tasks with Options (7 tests)
  - High/low priority tasks
  - Tasks with due dates (relative and absolute)
  - Tasks with reminders
  - Tasks with descriptions
  - Tasks with tags/categories
  - Combined options

✓ Recurring Tasks (4 tests)
  - Daily recurring
  - Weekly recurring
  - Weekdays recurring
  - Custom intervals

✓ Task Views (5 tests)
  - Today's tasks
  - Overdue tasks
  - Pending tasks
  - Grouped views
  - Statistics

✓ Data Management (2 tests)
  - Export to JSON
  - JSON validation

✓ Error Handling (2 tests)
  - Non-existent tasks
  - Non-existent lists

Expected Output:
----------------
The script will show:
- Progress for each test
- ✓ PASSED in green for successful tests
- ✗ FAILED in red for failed tests
- Final summary with pass rate

Example:
========================================================================
Testing: Add simple task
  Command: ms-todo-oauth.py add -l 🧪 Test List 14:23:45 Simple test task
  ✓ PASSED

Testing: Add high priority task
  Command: ms-todo-oauth.py add -l 🧪 Test List 14:23:45 High priority task -p high
  ✓ PASSED
...
========================================================================
TEST SUMMARY
========================================================================

Total tests: 29
Passed: 29
Failed: 0
Pass rate: 100.0%

========================================================================
🎉 ALL TESTS PASSED! 🎉
========================================================================


OPTION 2: MANUAL TESTING
=========================

If you prefer to test manually or want to test specific features:

1. Open MANUAL_TEST_CHECKLIST.txt
2. Follow the commands listed for each test category
3. Check off each test as you complete it
4. Note any failures or unexpected behavior

Manual testing is recommended when:
- You want to verify specific functionality
- You want to test edge cases not covered by automation
- You're debugging a specific issue
- You want to understand how each command works


TROUBLESHOOTING
===============

Test fails with "Not logged in":
---------------------------------
You need to authenticate first:
  uv run scripts/ms-todo-oauth.py login get
  uv run scripts/ms-todo-oauth.py login verify <code>

Test fails with "Module not found":
------------------------------------
Ensure all dependencies are installed:
  uv sync

Tests timeout or hang:
----------------------
- Check your internet connection
- Verify you can access Microsoft Graph API
- Try running with debug mode: --debug flag

Some tests fail but others pass:
---------------------------------
This is normal during development. Check which tests failed and review:
1. The specific error messages
2. Whether it's a script bug or API issue
3. The MANUAL_TEST_CHECKLIST for that specific feature


INTERPRETING RESULTS
====================

100% Pass Rate:
- All functionality working correctly
- Safe to use in production
- All features tested and verified

90-99% Pass Rate:
- Most functionality working
- Review failed tests
- May be acceptable depending on features you use

Below 90%:
- Significant issues present
- Review all failed tests carefully
- Do not use in production until fixed


CONTINUOUS TESTING
==================

Run this test suite:
- After every code change
- Before committing changes
- After pulling updates
- When switching between environments
- When you notice unexpected behavior


CONTRIBUTING TEST CASES
========================

If you find a bug that isn't caught by these tests:
1. Document the steps to reproduce
2. Add it to MANUAL_TEST_CHECKLIST.txt
3. Consider contributing it to the automated test suite


SUPPORT
=======

If tests fail unexpectedly:
1. Check that ms-todo-oauth.py has all the fixes applied
2. Verify you're authenticated
3. Check your internet connection
4. Review the error messages carefully
5. Run individual commands manually to isolate the issue


CLEANUP
=======

The automated test script:
- Creates a test list with timestamp (e.g., "🧪 Test List 14:23:45")
- Deletes the test list after tests complete
- Cleans up export files

If tests crash or are interrupted:
- You may have leftover test lists in your account
- Delete them manually: uv run scripts/ms-todo-oauth.py delete-list "<list_name>" -y
```

### scripts/ms-todo-oauth.py

```python
# -*- coding: utf-8 -*-
"""
Microsoft To Do API Access Script
Access To Do lists and tasks using Microsoft Graph API
"""

# type: ignore  # Ignore missing type hints in msal library

import requests
import json
import os
import atexit
import argparse
import sys
import io

# --- Set default encoding to UTF-8 ---
if sys.stdout.encoding != 'utf-8':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
if sys.stderr.encoding != 'utf-8':
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')
if sys.stdin.encoding != 'utf-8':
    sys.stdin = io.TextIOWrapper(sys.stdin.buffer, encoding='utf-8')
# ------------------------------------

from typing import List, Dict, Optional, Any
from pathlib import Path
from datetime import datetime, timedelta
import msal  # type: ignore


class MicrosoftTodoClient:
    """Microsoft To Do Client"""

    # Default client ID (built-in)
    DEFAULT_CLIENT_ID = "ca6ec244-002c-435b-bafd-06e470d37edc"

    def __init__(self, client_id: Optional[str] = None, client_secret: Optional[str] = None, tenant_id: str = "common", redirect_uri: str = "http://localhost:8000/callback", cache_file: Optional[str] = None, debug: bool = False):
        """
        Initialize the client

        Args:
            client_id: Azure application client ID (optional, uses built-in ID by default)
            client_secret: Client secret (required for confidential client flow)
            tenant_id: Tenant ID, default is "common"
            redirect_uri: OAuth2 redirect URI (default: http://localhost:8000/callback)
            cache_file: Token cache file path (optional, default: ~/.mstodo_token_cache.json)
            debug: Enable debug mode to print API requests and responses (default: False)
        """
        self.client_id = client_id or self.DEFAULT_CLIENT_ID
        self.client_secret = client_secret
        self.tenant_id = tenant_id  # Use the provided tenant_id (consumers, common, or specific tenant)
        self.redirect_uri = redirect_uri
        self.authority = f"https://login.microsoftonline.com/{self.tenant_id}"
        self.scopes = ["Tasks.ReadWrite"]
        self.graph_endpoint = "https://graph.microsoft.com/v1.0"
        self.access_token = None
        self.debug = debug

        # Set cache file path
        if cache_file is None:
            cache_file = os.path.join(Path.home(), ".mstodo_token_cache.json")
        self.cache_file = cache_file

        # Initialize token cache
        self.cache = msal.SerializableTokenCache()
        if os.path.exists(self.cache_file):
            with open(self.cache_file, "r") as f:
                self.cache.deserialize(f.read())

        # Register cache saving on exit
        atexit.register(self._save_cache)

    def _save_cache(self):
        """Save token cache to file"""
        if self.cache.has_state_changed:
            with open(self.cache_file, "w") as f:
                f.write(self.cache.serialize())

    def authenticate(self, force_refresh: bool = False):
        """
        Automatic authentication (prioritize cache, return False if no valid token)

        Args:
            force_refresh: Force re-authentication, ignore cache (default: False)

        Returns:
            True if authentication is successful, False if no valid token in cache
        """
        app = msal.ConfidentialClientApplication(
            self.client_id,
            client_credential=self.client_secret,
            authority=self.authority,
            token_cache=self.cache
        )

        # If not forcing refresh, try to get token from cache first
        if not force_refresh:
            accounts = app.get_accounts()
            if accounts:
                # Try to silently acquire token
                result = app.acquire_token_silent(self.scopes, account=accounts[0])
                if result and "access_token" in result:
                    self.access_token = result["access_token"]
                    return True

        # No valid token found, return False and let caller handle it
        return False

    def get_authorization_url(self) -> str:
        """
        Get OAuth2 authorization URL (Step 1: Generate login link)

        Returns:
            Authorization URL for user to visit
        """
        app = msal.ConfidentialClientApplication(
            self.client_id,
            client_credential=self.client_secret,
            authority=self.authority,
            token_cache=self.cache
        )
        
        auth_uri = app.get_authorization_request_url(
            scopes=self.scopes,
            redirect_uri=self.redirect_uri
        )
        
        return auth_uri

    def acquire_token_by_auth_code(self, auth_code: str) -> bool:
        """
        Exchange authorization code for access token (Step 2: Complete login)

        Args:
            auth_code: Authorization code from redirect URI

        Returns:
            True if token acquisition is successful
        """
        app = msal.ConfidentialClientApplication(
            self.client_id,
            client_credential=self.client_secret,
            authority=self.authority,
            token_cache=self.cache
        )

        try:
            result = app.acquire_token_by_authorization_code(
                code=auth_code,
                scopes=self.scopes,
                redirect_uri=self.redirect_uri
            )

            if "access_token" in result:
                self.access_token = result["access_token"]
                self._save_cache()
                return True
            else:
                error_msg = result.get("error", "Unknown error")
                error_desc = result.get("error_description", "No details")
                print(f"❌ Token acquisition failed")
                print(f"Error: {error_msg}")
                print(f"Description: {error_desc}")
                return False
        except Exception as e:
            print(f"❌ Failed to acquire token: {e}")
            return False

    def get_device_code_flow(self) -> Optional[Dict[str, Any]]:
        """
        Get device code flow information (DEPRECATED - Use OAuth2 instead)
        
        This method is kept for backward compatibility but OAuth2 is recommended.
        """
        print("⚠️  Device code flow is deprecated. Use OAuth2 instead:")
        print("  ms-todo-oauth.py login get")
        return None

    def verify_device_code_flow(self) -> bool:
        """
        Verify device code flow (DEPRECATED - Use OAuth2 instead)
        
        This method is kept for backward compatibility but OAuth2 is recommended.
        """
        print("⚠️  Device code flow is deprecated. Use OAuth2 instead:")
        print("  ms-todo-oauth.py login verify")
        return False

    def logout(self):
        """
        Logout and clear cached tokens
        """
        self.access_token = None
        self.cache = msal.SerializableTokenCache()
        if os.path.exists(self.cache_file):
            os.remove(self.cache_file)
            print("✓ Login information cleared")
        else:
            print("⚠️  No cached login information found")

    def is_authenticated(self) -> bool:
        """
        Check if authentication is successful

        Returns:
            True if authenticated
        """
        return self.access_token is not None

    def _make_request(self, endpoint: str, method: str = "GET", data: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Send API request"""
        if not self.access_token:
            raise ValueError("Not authenticated, please call authenticate method first")

        headers = {"Authorization": f"Bearer {self.access_token}", "Content-Type": "application/json"}

        url = f"{self.graph_endpoint}{endpoint}"

        if self.debug:
            print(f"\n🔍 [DEBUG] API Request:")
            print(f"  Method: {method}")
            print(f"  URL: {url}")
            if data:
                print(f"  Request Body: {json.dumps(data, indent=2, ensure_ascii=False)}")

        if method == "GET":
            response = requests.get(url, headers=headers)
        elif method == "POST":
            response = requests.post(url, headers=headers, json=data)
        elif method == "PATCH":
            response = requests.patch(url, headers=headers, json=data)
        elif method == "DELETE":
            response = requests.delete(url, headers=headers)
        else:
            raise ValueError(f"Unsupported HTTP method: {method}")

        if self.debug:
            print(f"\n🔍 [DEBUG] API Response:")
            print(f"  Status Code: {response.status_code}")
            print(f"  Headers: {dict(response.headers)}")

        if response.status_code >= 400:
            # Try to parse error response
            try:
                error_data = response.json()
                if self.debug:
                    print(f"  Error Body: {json.dumps(error_data, indent=2, ensure_ascii=False)}\n")
            except:
                pass
        
        response.raise_for_status()

        if response.status_code == 204:  # No Content
            if self.debug:
                print(f"  Body: (No Content)\n")
            return {}

        response_data = response.json()
        if self.debug:
            print(f"  Body: {json.dumps(response_data, indent=2, ensure_ascii=False)}\n")
        
        return response_data

    # ==================== Task List Management ====================

# ==================== Task List Management ====================

    def get_task_lists(self) -> List[Dict[str, Any]]:
        """
        Get all task lists

        Returns:
            List containing all task list information
        """
        result = self._make_request("/me/todo/lists")
        return result.get("value", [])

    def create_task_list(self, display_name: str) -> Dict[str, Any]:
        """
        Create a new task list

        Args:
            display_name: List display name

        Returns:
            Created task list information
        """
        data = {"displayName": display_name}
        return self._make_request("/me/todo/lists", method="POST", data=data)

    def delete_task_list(self, list_id: str) -> bool:
        """
        Delete task list

        Args:
            list_id: Task list ID

        Returns:
            True if deletion is successful
        """
        self._make_request(f"/me/todo/lists/{list_id}", method="DELETE")
        return True

    # ==================== Task Management ====================

    def get_tasks(self, list_id: str) -> List[Dict[str, Any]]:
        """Get tasks in a specific list"""
        result = self._make_request(f"/me/todo/lists/{list_id}/tasks")
        return result.get("value", [])

    def create_task(
        self,
        list_id: str,
        title: str,
        body: Optional[str] = None,
        start_date: Optional[str] = None,
        due_date: Optional[str] = None,
        reminder_date: Optional[str] = None,
        importance: str = "normal",
        categories: Optional[List[str]] = None,
        recurrence: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        """
        Create a new task with specified parameters
        
        Args:
            list_id: Task list ID
            title: Task title
            body: Task description/notes (optional)
            start_date: Start date in ISO format (optional)
            due_date: Due date in ISO format (optional)
            reminder_date: Reminder date/time in ISO format (optional)
            importance: Priority level - "low", "normal", or "high" (default: "normal")
            categories: List of category/tag strings (optional)
            recurrence: Recurrence pattern dict from Graph API format (optional)
        
        Returns:
            Created task information
        """
        task_data = {
            "title": title,
            "importance": importance,
        }
        
        # Add optional fields
        if body:
            task_data["body"] = {
                "content": body,
                "contentType": "text"
            }
        
        if start_date:
            task_data["startDateTime"] = {
                "dateTime": start_date,
                "timeZone": "UTC"
            }
        
        if due_date:
            task_data["dueDateTime"] = {
                "dateTime": due_date,
                "timeZone": "UTC"
            }
        
        if reminder_date:
            task_data["isReminderOn"] = True
            task_data["reminderDateTime"] = {
                "dateTime": reminder_date,
                "timeZone": "UTC"
            }
        
        if categories:
            task_data["categories"] = categories
        
        if recurrence:
            task_data["recurrence"] = recurrence
        
        return self._make_request(f"/me/todo/lists/{list_id}/tasks", method="POST", data=task_data)

    def complete_task(self, list_id: str, task_id: str) -> Dict[str, Any]:
        """
        Mark a task as completed
        
        Args:
            list_id: Task list ID
            task_id: Task ID
        
        Returns:
            Updated task information
        """
        task_data = {
            "status": "completed"
        }
        return self._make_request(f"/me/todo/lists/{list_id}/tasks/{task_id}", method="PATCH", data=task_data)

    def update_task(self, list_id: str, task_id: str, task_data: Dict) -> Dict[str, Any]:
        """Update a task"""
        return self._make_request(f"/me/todo/lists/{list_id}/tasks/{task_id}", method="PATCH", data=task_data)

    def delete_task(self, list_id: str, task_id: str) -> bool:
        """Delete a task"""
        self._make_request(f"/me/todo/lists/{list_id}/tasks/{task_id}", method="DELETE")
        return True

    # ==================== Helper Methods ====================

    def get_all_tasks(self) -> Dict[str, List[Dict[str, Any]]]:
        """Get all tasks from all lists"""
        all_tasks = {}

        lists = self.get_task_lists()
        for task_list in lists:
            list_name = task_list.get("displayName")
            list_id = task_list.get("id")

            tasks = self.get_tasks(list_id)
            all_tasks[list_name] = tasks

        return all_tasks

    def get_default_list(self) -> Optional[Dict[str, Any]]:
        """
        Get the default task list (wellknownListName: defaultList)

        Returns:
            Default list information, returns None if not found
        """
        lists = self.get_task_lists()
        for task_list in lists:
            if task_list.get("wellknownListName") == "defaultList":
                return task_list
        # Fallback: return first list if no default found
        return lists[0] if lists else None

    def find_list_by_name(self, name: str) -> Optional[Dict[str, Any]]:
        """
        Find task list by name

        Args:
            name: List name

        Returns:
            Found list information, returns None if not found
        """
        lists = self.get_task_lists()
        for task_list in lists:
            if task_list.get("displayName") == name:
                return task_list
        return None

    def find_task_by_title(self, list_id: str, title: str) -> Optional[Dict[str, Any]]:
        """
        Find task by title

        Args:
            list_id: Task list ID
            title: Task title

        Returns:
            Found task information, returns None if not found
        """
        tasks = self.get_tasks(list_id)
        for task in tasks:
            if task.get("title") == title:
                return task
        return None

    def get_lists(self) -> List[Dict[str, Any]]:
        """Get all To Do lists"""
        if self.debug:
            print(f"🔍 DEBUG: Fetching lists")
        result = self._make_request("/me/todo/lists")
        return result.get("value", [])
# ==================== Command Line Interface ====================


def _parse_recurrence(recurrence_str: str, start_date: datetime) -> Optional[Dict[str, Any]]:
    """
    Parse recurrence string to Microsoft Graph API recurrence object
    
    Supported formats:
    - daily: Repeat every day
    - weekdays: Repeat on weekdays (Mon-Fri)
    - weekly: Repeat every week
    - monthly: Repeat every month
    - daily:N: Repeat every N days
    - weekly:N: Repeat every N weeks
    - monthly:N: Repeat every N months
    
    Args:
        recurrence_str: Recurrence string
        start_date: Start date for recurrence (required)
    
    Returns:
        Recurrence object for Graph API, or None if invalid format
    """
    if not recurrence_str:
        return None
    
    parts = recurrence_str.lower().split(":")
    pattern_type = parts[0]
    interval = int(parts[1]) if len(parts) > 1 else 1
    
    # Base recurrence structure
    recurrence = {
        "pattern": {
            "interval": interval
        },
        "range": {
            "type": "noEnd",
            "startDate": start_date.strftime("%Y-%m-%d")
        }
    }
    
    # Map pattern types
    if pattern_type == "daily":
        recurrence["pattern"]["type"] = "daily"
    elif pattern_type == "weekdays":
        recurrence["pattern"]["type"] = "weekly"
        recurrence["pattern"]["daysOfWeek"] = ["monday", "tuesday", "wednesday", "thursday", "friday"]
        recurrence["pattern"]["interval"] = 1
        recurrence["pattern"]["firstDayOfWeek"] = "sunday"
    elif pattern_type == "weekly":
        recurrence["pattern"]["type"] = "weekly"
        recurrence["pattern"]["daysOfWeek"] = [start_date.strftime("%A").lower()]
        recurrence["pattern"]["firstDayOfWeek"] = "sunday"
    elif pattern_type == "monthly":
        recurrence["pattern"]["type"] = "absoluteMonthly"
        recurrence["pattern"]["dayOfMonth"] = start_date.day
    else:
        print(f"❌ Invalid recurrence pattern: {pattern_type}")
        print("   Supported: daily, weekdays, weekly, monthly")
        print("   With interval: daily:2, weekly:3, monthly:2")
        return None
    
    return recurrence

def _parse_ms_datetime(date_string: str) -> datetime:
    """
    Parse Microsoft Graph API datetime strings
    
    Microsoft returns dates like: 2026-02-20T00:00:00.0000000
    Python's fromisoformat() only handles up to 6 decimal places
    
    Args:
        date_string: Datetime string from Microsoft Graph API
    
    Returns:
        datetime object
    """
    if not date_string:
        return None
    
    # Remove 'Z' timezone indicator if present
    date_string = date_string.replace("Z", "+00:00")
    
    # Handle 7 decimal places (Microsoft format) by truncating to 6
    # Pattern: YYYY-MM-DDTHH:MM:SS.0000000
    if '.' in date_string:
        # Split on decimal point
        parts = date_string.split('.')
        base = parts[0]
        
        # Get fractional seconds and timezone
        remaining = parts[1]
        
        # Find timezone separator (+ or -)
        tz_sep_pos = -1
        for i, char in enumerate(remaining):
            if char in ('+', '-'):
                tz_sep_pos = i
                break
        
        if tz_sep_pos > 0:
            frac = remaining[:tz_sep_pos]
            tz = remaining[tz_sep_pos:]
            if len(frac) > 6:
                frac = frac[:6]  # Truncate to 6 decimal places
            date_string = f"{base}.{frac}{tz}"
        else:
            # No timezone
            frac = remaining
            if len(frac) > 6:
                frac = frac[:6]  # Truncate to 6 decimal places
            date_string = f"{base}.{frac}"
    
    return datetime.fromisoformat(date_string)

def _error_list_not_found(list_name: str):
    """Helper function to display list not found error"""
    print(f"❌ List not found: {list_name}")
    sys.exit(1)


def _error_task_not_found(task_name: str):
    """Helper function to display task not found error"""
    print(f"❌ Task not found: {task_name}")
    sys.exit(1)


def _get_list_or_error(client, list_name: str) -> Optional[Dict[str, Any]]:
    """Find list by name, display error if not found"""
    task_list = client.find_list_by_name(list_name)
    if not task_list:
        _error_list_not_found(list_name)
    return task_list


def _get_task_or_error(client, list_id: str, task_name: str) -> Optional[Dict[str, Any]]:
    """Find task by title, display error if not found"""
    task = client.find_task_by_title(list_id, task_name)
    if not task:
        _error_task_not_found(task_name)
    return task


def cmd_lists(args, client):
    """List all task lists"""
    lists = client.get_task_lists()

    if not lists:
        print("No task lists found")
        return

    print(f"\n📋 Task Lists ({len(lists)} total):\n")
    for i, lst in enumerate(lists, 1):
        print(f"{i}. {lst['displayName']}")
        if args.verbose:
            print(f"   ID: {lst['id']}")
            print(f"   Created: {lst.get('createdDateTime', 'N/A')}")



def cmd_tasks(args, client):
    """List tasks in a specified list"""
    task_list = _get_list_or_error(client, args.list)
    if not task_list:
        return

    tasks = client.get_tasks(task_list["id"])

    # Filter completed tasks
    if not args.all:
        tasks = [t for t in tasks if t.get("status") != "completed"]

    if not tasks:
        print(f'\n📋 No tasks in list "{args.list}"')
        return

    print(f'\n📋 Tasks in list "{args.list}" ({len(tasks)} total):\n')

    for i, task in enumerate(tasks, 1):
        title = task.get("title", "Untitled")
        status = "[Completed]" if task.get("status") == "completed" else "[In Progress]"
        priority = task.get("importance", "normal")
        priority_icon = "⭐" if priority == "high" else ""

        print(f"{i}. {status} {title} {priority_icon}")

        if args.verbose:
            if task.get("body", {}).get("content"):
                print(f"   Notes: {task['body']['content'][:100]}")
            if task.get("dueDateTime"):
                print(f"   Due: {task['dueDateTime']['dateTime']}")
            if task.get("categories"):
                print(f"   Categories: {', '.join(task['categories'])}")



def cmd_add(args, client):
    """Add a new task"""
    # Determine which list to use
    if args.list:
        # User specified a list
        task_list = client.find_list_by_name(args.list)
        if not task_list:
            # Auto-create list if it doesn't exist
            task_list = client.create_task_list(args.list)
            print(f"✓ List created: {args.list}")
    else:
        # No list specified, use default list
        task_list = client.get_default_list()
        if not task_list:
            print("❌ No task lists found. Please create a list first.")
            return

    # Calculate due date (Microsoft To Do API only supports date, not time)
    due_date = None
    if args.due:
        # Handle relative dates like "2d" (2 days) or plain number
        if args.due.endswith("d"):
            try:
                days = int(args.due[:-1])
                due_datetime = datetime.now() + timedelta(days=days)
            except ValueError:
                print(f"❌ Invalid format for due date days: {args.due}")
                return
        elif args.due.isdigit():
            # Plain number means days
            days = int(args.due)
            due_datetime = datetime.now() + timedelta(days=days)
        else:
            # Assume it's a date string (YYYY-MM-DD)
            try:
                due_datetime = datetime.fromisoformat(args.due)
            except ValueError:
                print(f"❌ Invalid date format for due date: {args.due}")
                print("   Use YYYY-MM-DD, or relative format like '2d' or just '3'.")
                return
        
        # Format as date-only (API requirement: time is ignored)
        due_date = due_datetime.strftime("%Y-%m-%d") + "T00:00:00"

    # Calculate reminder date/time (supports precise time)
    reminder_date = None
    if args.reminder:
        # Handle relative times like "2d" (2 days) or "3h" (3 hours)
        if args.reminder.endswith("h"):
            try:
                hours = int(args.reminder[:-1])
                reminder_datetime = datetime.now() + timedelta(hours=hours)
            except ValueError:
                print(f"❌ Invalid format for reminder hours: {args.reminder}")
                return
        elif args.reminder.endswith("d"):
            try:
                days = int(args.reminder[:-1])
                reminder_datetime = datetime.now() + timedelta(days=days)
            except ValueError:
                print(f"❌ Invalid format for reminder days: {args.reminder}")
                return
        else:
            # Try to parse as datetime string
            # Support formats: YYYY-MM-DD HH:MM, YYYY-MM-DDTHH:MM:SS, YYYY-MM-DD
            try:
                # First try ISO format
                reminder_datetime = datetime.fromisoformat(args.reminder)
            except ValueError:
                # Try space-separated date and time: "2026-03-15 14:30"
                try:
                    reminder_datetime = datetime.strptime(args.reminder, "%Y-%m-%d %H:%M")
                except ValueError:
                    # Try date only: "2026-03-15" (will default to 09:00)
                    try:
                        date_only = datetime.strptime(args.reminder, "%Y-%m-%d")
                        reminder_datetime = date_only.replace(hour=9, minute=0, second=0)
                    except ValueError:
                        print(f"❌ Invalid datetime format for reminder: {args.reminder}")
                        print("   Supported formats:")
                        print("   - Relative: '3h' (3 hours), '2d' (2 days)")
                        print("   - Date+Time: '2026-12-31 14:30' or '2026-12-31T14:30:00'")
                        print("   - Date only: '2026-12-31' (defaults to 09:00)")
                        return
        
        reminder_date = reminder_datetime.isoformat()

    # Parse recurrence pattern and prepare start date
    recurrence = None
    start_date = None
    
    if args.recurrence:
        # For recurring tasks, we need both start date and due date
        # Use due date if provided, otherwise default to 7 days from start
        if due_date:
            start_datetime = datetime.fromisoformat(due_date.replace("T00:00:00", ""))
        else:
            start_datetime = datetime.now()
            # Set default due date to 7 days from start for recurring tasks
            due_date = (start_datetime + timedelta(days=7)).strftime("%Y-%m-%dT00:00:00")
        
        recurrence = _parse_recurrence(args.recurrence, start_datetime)
        if recurrence is None:
            return  # Error already printed in _parse_recurrence
        
        # Set start date for recurring tasks (required)
        start_date = start_datetime.strftime("%Y-%m-%dT09:00:00")

    # Create task
    task = client.create_task(
        list_id=task_list["id"],
        title=args.title,
        body=args.description,
        start_date=start_date,
        due_date=due_date,
        reminder_date=reminder_date,
        importance=args.priority,
        categories=args.tags.split(",") if args.tags else None,
        recurrence=recurrence,
    )

    print(f"\n✓ Task added: {task['title']}")
    if recurrence:
        print("  🔄 Recurring task created")
    if args.verbose:
        print(f"  ID: {task['id']}")
        print(f"  Priority: {task['importance']}")
        if task.get("startDateTime"):
            print(f"  Start date: {task['startDateTime']['dateTime']}")
        if task.get("dueDateTime"):
            print(f"  Due date: {task['dueDateTime']['dateTime']}")
        if task.get("reminderDateTime"):
            print(f"  Reminder: {task['reminderDateTime']['dateTime']}")
        if task.get("recurrence"):
            pattern = task['recurrence']['pattern']
            print(f"  Recurrence: {pattern.get('type', 'unknown')} (interval: {pattern.get('interval', 1)})")


def cmd_complete(args, client):
    """Mark task as completed"""
    # Determine which list to use
    if args.list:
        task_list = _get_list_or_error(client, args.list)
    else:
        task_list = client.get_default_list()
    
    if not task_list:
        print("❌ No task lists found")
        return

    task = _get_task_or_error(client, task_list["id"], args.title)
    if not task:
        return

    client.complete_task(task_list["id"], task["id"])
    print(f"✓ Task completed: {args.title}")


def cmd_delete(args, client):
    """Delete a task"""
    # Determine which list to use
    if args.list:
        task_list = _get_list_or_error(client, args.list)
    else:
        task_list = client.get_default_list()
    
    if not task_list:
        print("❌ No task lists found")
        return

    task = _get_task_or_error(client, task_list["id"], args.title)
    if not task:
        return

    if not args.yes:
        confirm = input(f'Confirm delete task "{args.title}"? (y/n): ')
        if confirm.lower() != "y":
            print("Cancelled")
            return

    client.delete_task(task_list["id"], task["id"])
    print(f"✓ Task deleted: {args.title}")


def cmd_search(args, client):
    """Search for tasks"""
    all_tasks = client.get_all_tasks()
    keyword = args.keyword.lower()

    results = []
    for list_name, tasks in all_tasks.items():
        for task in tasks:
            title = task.get("title", "").lower()
            body = task.get("body", {}).get("content", "").lower()

            if keyword in title or keyword in body:
                results.append((list_name, task))

    if not results:
        print(f'\n🔍 No tasks found containing "{args.keyword}"')
        return

    print(f"\n🔍 Search results ({len(results)} found):\n")

    for list_name, task in results:
        status = "[Completed]" if task.get("status") == "completed" else "[In Progress]"
        priority = "⭐" if task.get("importance") == "high" else ""
        print(f"{status} {task['title']} {priority}")
        print(f"   List: {list_name}")
        if args.verbose and task.get("body", {}).get("content"):
            print(f"   Notes: {task['body']['content'][:100]}")


def cmd_today(args, client):
    """View tasks due today"""
    all_tasks = client.get_all_tasks()
    today = datetime.now().date()

    today_tasks = []
    for list_name, tasks in all_tasks.items():
        for task in tasks:
            if task.get("status") == "completed":
                continue

            due_date = task.get("dueDateTime", {}).get("dateTime")
            if due_date:
                task_date = _parse_ms_datetime(due_date).date()
                if task_date == today:
                    today_tasks.append((list_name, task))

    if not today_tasks:
        print("\n📅 No tasks due today")
        return

    print(f"\n📅 Tasks due today ({len(today_tasks)} total):\n")

    for list_name, task in today_tasks:
        priority = "⭐" if task.get("importance") == "high" else ""
        print(f"[In Progress] {task['title']} {priority}")
        print(f"   List: {list_name}")


def cmd_overdue(args, client):
    """View overdue tasks"""
    all_tasks = client.get_all_tasks()
    now = datetime.now()

    overdue_tasks = []
    for list_name, tasks in all_tasks.items():
        for task in tasks:
            if task.get("status") == "completed":
                continue

            due_date = task.get("dueDateTime", {}).get("dateTime")
            if due_date:
                task_date = _parse_ms_datetime(due_date)
                if task_date < now:
                    overdue_tasks.append((list_name, task, (now - task_date).days))

    if not overdue_tasks:
        print("\n✓ No overdue tasks")
        return

    # Sort by overdue days
    overdue_tasks.sort(key=lambda x: x[2], reverse=True)

    print(f"\n⚠️  Overdue tasks ({len(overdue_tasks)} total):\n")

    for list_name, task, days in overdue_tasks:
        priority = "⭐" if task.get("importance") == "high" else ""
        print(f"[In Progress] {task['title']} {priority}")
        print(f"   List: {list_name}")
        print(f"   Overdue: {days} days")


def cmd_pending(args, client):
    """Display incomplete tasks from all lists"""
    all_tasks = client.get_all_tasks()

    pending_tasks = []
    for list_name, tasks in all_tasks.items():
        for task in tasks:
            if task.get("status") != "completed":
                pending_tasks.append((list_name, task))

    if not pending_tasks:
        print("\n✓ No incomplete tasks")
        return

    # Group by list display
    if args.group:
        print(f"\n📋 All incomplete tasks ({len(pending_tasks)} total):\n")
        current_list = None
        for list_name, task in pending_tasks:
            if current_list != list_name:
                current_list = list_name
                print(f"\n📂 {list_name}:")

            priority = "⭐" if task.get("importance") == "high" else ""
            print(f"  [In Progress] {task['title']} {priority}")

            if args.verbose:
                if task.get("dueDateTime"):
                    due = task["dueDateTime"]["dateTime"].replace("T", " ")
                    print(f"      Due: {due}")
                if task.get("body", {}).get("content"):
                    print(f"      Notes: {task['body']['content'][:50]}...")
    else:
        # Flat display
        print(f"\n📋 All incomplete tasks ({len(pending_tasks)} total):\n")
        for list_name, task in pending_tasks:
            priority = "⭐" if task.get("importance") == "high" else ""
            print(f"[In Progress] {task['title']} {priority}")
            print(f"   List: {list_name}")
            if args.verbose and task.get("dueDateTime"):
                due = task["dueDateTime"]["dateTime"].replace("T", " ")
                print(f"   Due: {due}")


def cmd_stats(args, client):
    """Display statistics"""
    all_tasks = client.get_all_tasks()

    total_lists = len(all_tasks)
    total_tasks = 0
    completed = 0
    pending = 0
    high_priority = 0
    overdue_count = 0

    now = datetime.now()

    for tasks in all_tasks.values():
        for task in tasks:
            total_tasks += 1

            if task.get("status") == "completed":
                completed += 1
            else:
                pending += 1

                if task.get("importance") == "high":
                    high_priority += 1

                due_date = task.get("dueDateTime", {}).get("dateTime")
                if due_date:
                    task_date = _parse_ms_datetime(due_date)
                    if task_date < now:
                        overdue_count += 1

    print("\n📊 Task Statistics:\n")
    print(f"  Total lists: {total_lists}")
    print(f"  Total tasks: {total_tasks}")
    print(f"  Completed: {completed}")
    print(f"  Pending: {pending}")
    print(f"  High priority: {high_priority}")
    print(f"  Overdue: {overdue_count}")

    if total_tasks > 0:
        completion_rate = (completed / total_tasks) * 100
        print(f"\n  Completion rate: {completion_rate:.1f}%")


def cmd_export(args, client):
    """Export tasks"""
    all_tasks = client.get_all_tasks()

    with open(args.output, "w", encoding="utf-8") as f:
        json.dump(all_tasks, f, ensure_ascii=False, indent=2)

    print(f"✓ Tasks exported to: {args.output}")


def cmd_create_list(args, client):
    """Create a new list"""
    task_list = client.create_task_list(args.name)
    print(f"✓ List created: {task_list['displayName']}")
    if args.verbose:
        print(f"  ID: {task_list['id']}")


def cmd_delete_list(args, client):
    """Delete a list"""
    task_list = _get_list_or_error(client, args.name)
    if not task_list:
        return

    if not args.yes:
        confirm = input(f'Confirm delete list "{args.name}" and all its tasks? (y/n): ')
        if confirm.lower() != "y":
            print("Cancelled")
            return

    client.delete_task_list(task_list["id"])
    print(f"✓ List deleted: {args.name}")


def cmd_detail(args, client):
    """View task details"""
    # Determine which list to use
    if args.list:
        task_list = _get_list_or_error(client, args.list)
    else:
        task_list = client.get_default_list()
    
    if not task_list:
        print("❌ No task lists found")
        return

    tasks = client.get_tasks(task_list["id"])
    matched = [t for t in tasks if args.title.lower() in t.get("title", "").lower()]

    if not matched:
        _error_task_not_found(args.title)
        return

    # Select task (prefer incomplete tasks, use latest modified)
    if len(matched) > 1:
        pending = [t for t in matched if t.get("status") != "completed"]
        if pending:
            pending.sort(key=lambda x: x.get("lastModifiedDateTime", ""), reverse=True)
            task = pending[0]
            print(f"ℹ️  Found {len(matched)} matching tasks ({len(pending)} incomplete), showing latest incomplete")
        else:
            matched.sort(key=lambda x: x.get("lastModifiedDateTime", ""), reverse=True)
            task = matched[0]
            print(f"ℹ️  Found {len(matched)} matching tasks (all completed), showing latest completed")
    else:
        task = matched[0]

    # Display task details
    print("\n" + "=" * 60)
    print("📌 Task Details")
    print("=" * 60 + "\n")

    # Basic info
    print(f"📋 Title: {task.get('title', 'Untitled')}")
    status = "[Completed]" if task.get("status") == "completed" else "[In Progress]"
    print(f"🔖 Status: {status}")

    # Priority
    importance = task.get("importance", "normal")
    importance_map = {"high": "⭐ High", "normal": "Normal", "low": "Low"}
    print(f"⚡ Priority: {importance_map.get(importance, importance)}")

    # Dates
    if task.get("createdDateTime"):
        created = task["createdDateTime"].replace("T", " ").replace("Z", "")
        print(f"📅 Created: {created}")

    if task.get("lastModifiedDateTime"):
        modified = task["lastModifiedDateTime"].replace("T", " ").replace("Z", "")
        print(f"📝 Modified: {modified}")

    if task.get("dueDateTime"):
        due = task["dueDateTime"]["dateTime"].replace("T", " ")
        print(f"⏰ Due: {due}")

    if task.get("reminderDateTime"):
        reminder = task["reminderDateTime"]["dateTime"].replace("T", " ")
        print(f"🔔 Reminder: {reminder}")

    if task.get("completedDateTime"):
        completed = task["completedDateTime"]["dateTime"].replace("T", " ")
        print(f"✅ Completed: {completed}")

    # Notes
    if task.get("body", {}).get("content"):
        print(f"\n📝 Notes:\n{task['body']['content']}")

    # Categories
    if task.get("categories"):
        print(f"\n🏷️  Categories: {', '.join(task['categories'])}")

    # Recurrence info
    if task.get("recurrence"):
        pattern = task["recurrence"]["pattern"]
        pattern_type = pattern.get("type", "unknown")
        interval = pattern.get("interval", 1)
        
        print(f"\n🔄 Recurrence:")
        if pattern_type == "daily":
            if interval == 1:
                print("   Every day")
            else:
                print(f"   Every {interval} days")
        elif pattern_type == "weekly":
            days = pattern.get("daysOfWeek", [])
            if interval == 1:
                print(f"   Every week on {', '.join(days).title()}")
            else:
                print(f"   Every {interval} weeks on {', '.join(days).title()}")
        elif pattern_type == "absoluteMonthly":
            day = pattern.get("dayOfMonth", 1)
            if interval == 1:
                print(f"   Every month on day {day}")
            else:
                print(f"   Every {interval} months on day {day}")
        
        rec_range = task["recurrence"].get("range", {})
        range_type = rec_range.get("type")
        if range_type == "noEnd":
            print(f"   Start date: {rec_range.get('startDate', 'N/A')}")
            print("   No end date")
        elif range_type == "endDate":
            print(f"   Start: {rec_range.get('startDate', 'N/A')}")
            print(f"   End: {rec_range.get('endDate', 'N/A')}")

    # Technical info
    if args.verbose:
        print("\n" + "─" * 60)
        print("🔧 Technical Info")
        print("─" * 60)
        print(f"ID: {task.get('id', 'N/A')}")
        print(f"List ID: {task_list['id']}")
        if task.get("isReminderOn"):
            print(f"Reminder: {'On' if task['isReminderOn'] else 'Off'}")

    print("\n" + "=" * 60 + "\n")


def cmd_logout(args, client):
    """Logout and clear cached tokens"""
    client.logout()


def cmd_login_get(args, client):
    """Get OAuth2 authorization URL"""
    auth_url = client.get_authorization_url()
    
    print("\n" + "=" * 70)
    print("🔐 OAuth2 Authorization Required")
    print("=" * 70 + "\n")
    print("Please visit the following URL to authorize the application:\n")
    print(f"  {auth_url}\n")
    print("After authorization, you will be redirected to a callback URL.")
    print("Copy the 'code' parameter from the callback URL and run:\n")
    print("  ms-todo-oauth.py login verify <authorization_code>\n")
    print("=" * 70 + "\n")


def cmd_login_verify(args, client):
    """Exchange authorization code for access token"""
    if not args.code:
        print("❌ Authorization code not provided")
        print("Usage: ms-todo-oauth.py login verify <authorization_code>")
        sys.exit(1)
    
    if client.acquire_token_by_auth_code(args.code):
        print("\n✓ Authentication successful!")
        print("✓ Login information saved, you will be logged in automatically next time.")
    else:
        print("\n❌ Authentication failed")
        sys.exit(1)


def create_parser():
    """Create command line argument parser"""
    parser = argparse.ArgumentParser(
        prog="ms-todo-oauth.py",
        description="Microsoft To Do command line tool",
        epilog='Example: ms-todo-oauth.py add "Complete report" -l work -p high -d 3',
    )

    parser.add_argument("-v", "--verbose", action="store_true", help="Show detailed information")
    parser.add_argument("--debug", action="store_true", help="Enable debug mode (show API requests and responses)")
    parser.add_argument("--reauth", action="store_true", help="Force re-authentication by clearing the token cache")

    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # List management
    subparsers.add_parser("lists", help="List all task lists")
    
    tasks_parser = subparsers.add_parser("tasks", help="List tasks in a list")
    tasks_parser.add_argument("list", help="List name")
    tasks_parser.add_argument("-a", "--all", action="store_true", help="Include completed tasks")

    # Task operations
    add_parser = subparsers.add_parser("add", help="Add a new task")
    add_parser.add_argument("title", help="Task title")
    add_parser.add_argument("-l", "--list", help="List name (if not specified, uses your default list)")
    add_parser.add_argument("-d", "--due", help="Due date (e.g., '3' or '2d' for 2 days, '2026-12-31' for specific date). Note: Time is not supported for due dates.")
    add_parser.add_argument("-r", "--reminder",
                           help="Reminder time. Formats: '3h' (hours), '2d' (days), "
                                "'2026-12-31 14:30' (date+time), '2026-12-31T14:30:00' (ISO), "
                                "'2026-12-31' (date only, defaults to 09:00)")
    add_parser.add_argument("-R", "--recurrence",
                           help="Recurrence pattern. Formats: 'daily', 'weekdays', 'weekly', "
                                "'monthly', or with interval like 'daily:2' (every 2 days), "
                                "'weekly:3' (every 3 weeks)")
    add_parser.add_argument("-p", "--priority", choices=["low", "normal", "high"], default="normal", help="Priority")
    add_parser.add_argument("-D", "--description", help="Task description")
    add_parser.add_argument("-t", "--tags", help="Tags (comma separated)")
    add_parser.add_argument("--create-list", action="store_true", help="Create list if not exists")

    complete_parser = subparsers.add_parser("complete", help="Mark task as completed")
    complete_parser.add_argument("title", help="Task title")
    complete_parser.add_argument("-l", "--list", help="List name (if not specified, uses your default list)")

    delete_parser = subparsers.add_parser("delete", help="Delete task")
    delete_parser.add_argument("title", help="Task title")
    delete_parser.add_argument("-l", "--list", help="List name (if not specified, uses your default list)")
    delete_parser.add_argument("-y", "--yes", action="store_true", help="Skip confirmation")

    detail_parser = subparsers.add_parser("detail", help="View task details")
    detail_parser.add_argument("title", help="Task title (supports partial match)")
    detail_parser.add_argument("-l", "--list", help="List name (if not specified, uses your default list)")

    search_parser = subparsers.add_parser("search", help="Search for tasks")
    search_parser.add_argument("keyword", help="Search keyword")

    # Task views
    subparsers.add_parser("today", help="View tasks due today")
    subparsers.add_parser("overdue", help="View overdue tasks")
    
    pending_parser = subparsers.add_parser("pending", help="Show all incomplete tasks")
    pending_parser.add_argument("-g", "--group", action="store_true", help="Group by list")

    subparsers.add_parser("stats", help="Show statistics")

    # Data management
    export_parser = subparsers.add_parser("export", help="Export tasks to JSON file")
    export_parser.add_argument("-o", "--output", default="todo_export.json", help="Output file name")

    # List management (advanced)
    create_list_parser = subparsers.add_parser("create-list", help="Create a new list")
    create_list_parser.add_argument("name", help="List name")

    delete_list_parser = subparsers.add_parser("delete-list", help="Delete list")
    delete_list_parser.add_argument("name", help="List name")
    delete_list_parser.add_argument("-y", "--yes", action="store_true", help="Skip confirmation")

    # Authentication
    login_parser = subparsers.add_parser("login", help="Authentication management")
    login_subparsers = login_parser.add_subparsers(dest="login_action", help="Login operation")
    login_subparsers.add_parser("get", help="Get OAuth2 authorization URL")
    verify_parser = login_subparsers.add_parser("verify", help="Verify authorization code and complete login")
    verify_parser.add_argument("code", help="Authorization code from redirect URI")

    subparsers.add_parser("logout", help="Logout and clear cache")

    return parser


def main():
    """Main function"""
    parser = create_parser()
    args = parser.parse_args()

    # If no command provided, show help
    if not args.command:
        parser.print_help()
        return

    # Create client
    client = MicrosoftTodoClient(
        client_id="ca6ec244-002c-435b-bafd-06e470d37edc",
        client_secret="TwQ8Q~mHv6C_scYqI7PC2dZKWFeM931.8AczhasR",  # 从 Azure 复制的 secret
        tenant_id="consumers",  # Use "consumers" for personal Microsoft accounts
        debug=args.debug
    )

    # Handle re-authentication
    if args.reauth:
        print("Force re-authentication: Clearing token cache...")
        client.logout()
    
    # Logout and login commands don't need authentication
    if args.command == "logout":
        cmd_logout(args, client)
        return

    if args.command == "login":
        if not args.login_action:
            print("Please specify login operation: get (get auth info) or verify (verify auth)")
            sys.exit(1)

        try:
            if args.login_action == "get":
                cmd_login_get(args, client)
            elif args.login_action == "verify":
                cmd_login_verify(args, client)
        except Exception as e:
            print(f"❌ Error: {e}")
            if args.verbose:
                import traceback

                traceback.print_exc()
            sys.exit(1)
        return

    # Other commands need authentication
    if not client.authenticate():
        print("\n❌ Not logged in")
        print("\nPlease use the following commands to login:")
        print("  Step 1: Get authentication info")
        print("    ms-todo-oauth.py login get")
        print("\n  Step 2: Verify authentication code (login)")
        print("    ms-todo-oauth.py login verify")
        sys.exit(1)

    # Execute command
    commands = {
        "lists": cmd_lists,
        "tasks": cmd_tasks,
        "add": cmd_add,
        "complete": cmd_complete,
        "delete": cmd_delete,
        "detail": cmd_detail,
        "search": cmd_search,
        "today": cmd_today,
        "overdue": cmd_overdue,
        "pending": cmd_pending,
        "stats": cmd_stats,
        "export": cmd_export,
        "create-list": cmd_create_list,
        "delete-list": cmd_delete_list,
    }

    if args.command in commands:
        try:
            commands[args.command](args, client)
        except Exception as e:
            print(f"❌ Error: {e}")
            if args.verbose:
                import traceback

                traceback.print_exc()
            sys.exit(1)
    else:
        print(f"Unknown command: {args.command}")
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### test_ms_todo_oauth.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Comprehensive Test Suite for ms-todo-oauth.py
Tests all commands and features to ensure they work properly
"""

import subprocess
import time
import json
import sys
from datetime import datetime, timedelta

# ANSI colors for better output
GREEN = "\033[92m"
RED = "\033[91m"
YELLOW = "\033[93m"
BLUE = "\033[94m"
RESET = "\033[0m"

class TestRunner:
    def __init__(self, script_path="scripts/ms-todo-oauth.py"):
        self.script_path = script_path
        self.test_list_name = f"🧪 Test List {datetime.now().strftime('%H:%M:%S')}"
        self.passed = 0
        self.failed = 0
        self.test_results = []
        
    def run_command(self, *args):
        """Run a ms-todo-oauth.py command and return output"""
        cmd = ["uv", "run", self.script_path] + list(args)
        try:
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                encoding='utf-8'
            )
            return result.returncode, result.stdout, result.stderr
        except Exception as e:
            return -1, "", str(e)
    
    def test(self, name, *args, expect_success=True, check_output=None):
        """Run a test case"""
        print(f"\n{BLUE}Testing:{RESET} {name}")
        print(f"  Command: ms-todo-oauth.py {' '.join(args)}")
        
        returncode, stdout, stderr = self.run_command(*args)
        
        # Check return code
        success = (returncode == 0) if expect_success else (returncode != 0)
        
        # Check output if specified
        if success and check_output:
            if isinstance(check_output, str):
                success = check_output in stdout
            elif callable(check_output):
                success = check_output(stdout)
        
        # Record result
        if success:
            print(f"  {GREEN}✓ PASSED{RESET}")
            self.passed += 1
            self.test_results.append(("PASS", name))
        else:
            print(f"  {RED}✗ FAILED{RESET}")
            print(f"  Return code: {returncode}")
            if stdout:
                print(f"  Output: {stdout[:200]}")
            if stderr:
                print(f"  Error: {stderr[:200]}")
            self.failed += 1
            self.test_results.append(("FAIL", name))
        
        time.sleep(0.5)  # Small delay between tests
        return success
    
    def run_all_tests(self):
        """Run comprehensive test suite"""
        print("\n" + "="*70)
        print(f"{YELLOW}ms-todo-oauth comprehensive test suite{RESET}")
        print("="*70)
        
        # Test 1: List all task lists
        self.test(
            "List all task lists",
            "lists",
            check_output=lambda x: "Task Lists" in x or "No task lists" in x
        )
        
        # Test 2: Create a test list
        self.test(
            "Create a new task list",
            "create-list",
            self.test_list_name,
            check_output=f"✓ List created: {self.test_list_name}"
        )
        
        # Test 3: Add simple task
        self.test(
            "Add simple task",
            "add",
            "-l", self.test_list_name,
            "Simple test task",
            check_output="✓ Task added"
        )
        
        # Test 4: Add task with high priority
        self.test(
            "Add high priority task",
            "add",
            "-l", self.test_list_name,
            "High priority task",
            "-p", "high",
            check_output="✓ Task added"
        )
        
        # Test 5: Add task with due date (tomorrow)
        self.test(
            "Add task with due date (1 day)",
            "add",
            "-l", self.test_list_name,
            "Task due tomorrow",
            "-d", "1",
            check_output="✓ Task added"
        )
        
        # Test 6: Add task with specific date
        future_date = (datetime.now() + timedelta(days=7)).strftime("%Y-%m-%d")
        self.test(
            "Add task with specific due date",
            "add",
            "-l", self.test_list_name,
            "Task due next week",
            "-d", future_date,
            check_output="✓ Task added"
        )
        
        # Test 7: Add task with reminder (3 hours)
        self.test(
            "Add task with reminder",
            "add",
            "-l", self.test_list_name,
            "Task with reminder",
            "-r", "3h",
            check_output="✓ Task added"
        )
        
        # Test 8: Add task with description
        self.test(
            "Add task with description",
            "add",
            "-l", self.test_list_name,
            "Task with notes",
            "-D", "This is a detailed description of the task",
            check_output="✓ Task added"
        )
        
        # Test 9: Add task with tags/categories
        self.test(
            "Add task with tags",
            "add",
            "-l", self.test_list_name,
            "Task with tags",
            "-t", "work,important,urgent",
            check_output="✓ Task added"
        )
        
        # Test 10: Add daily recurring task
        self.test(
            "Add daily recurring task",
            "add",
            "-l", self.test_list_name,
            "Daily recurring task",
            "-R", "daily",
            check_output="✓ Task added"
        )
        
        # Test 11: Add weekly recurring task
        self.test(
            "Add weekly recurring task",
            "add",
            "-l", self.test_list_name,
            "Weekly recurring task",
            "-R", "weekly",
            check_output="✓ Task added"
        )
        
        # Test 12: Add weekdays recurring task
        self.test(
            "Add weekdays recurring task",
            "add",
            "-l", self.test_list_name,
            "Weekday recurring task",
            "-R", "weekdays",
            check_output="✓ Task added"
        )
        
        # Test 13: Add task with all options combined
        self.test(
            "Add task with all options",
            "add",
            "-l", self.test_list_name,
            "Complete featured task",
            "-p", "high",
            "-d", "3",
            "-D", "Task with all features enabled",
            "-t", "test,comprehensive",
            check_output="✓ Task added"
        )
        
        # Test 14: List tasks in the test list
        self.test(
            "List tasks in test list",
            "tasks",
            self.test_list_name,
            check_output=lambda x: "Tasks in list" in x and self.test_list_name in x
        )
        
        # Test 15: List tasks including completed
        self.test(
            "List all tasks including completed",
            "tasks",
            self.test_list_name,
            "-a",
            check_output="Tasks in list"
        )
        
        # Test 16: View task details
        self.test(
            "View task details",
            "detail",
            "-l", self.test_list_name,
            "Simple test task",
            check_output="Task Details"
        )
        
        # Test 17: Search for tasks
        self.test(
            "Search for tasks",
            "search",
            "test task",
            check_output=lambda x: "Search results" in x or "Tasks found" in x or "Simple test task" in x
        )
        
        # Test 18: Complete a task
        self.test(
            "Complete a task",
            "complete",
            "-l", self.test_list_name,
            "Simple test task",
            check_output="✓ Task completed"
        )
        
        # Test 19: View statistics
        self.test(
            "View statistics",
            "stats",
            check_output="Task Statistics"
        )
        
        # Test 20: View pending tasks
        self.test(
            "View pending tasks",
            "pending",
            check_output=lambda x: "incomplete task" in x.lower() or "pending" in x.lower()
        )
        
        # Test 21: View pending tasks grouped
        self.test(
            "View pending tasks grouped by list",
            "pending",
            "-g",
            check_output=self.test_list_name
        )
        
        # Test 22: View today's tasks
        self.test(
            "View today's tasks",
            "today",
            check_output=lambda x: "due today" in x.lower() or "no tasks" in x.lower()
        )
        
        # Test 23: View overdue tasks
        self.test(
            "View overdue tasks",
            "overdue",
            check_output=lambda x: "overdue" in x.lower() or "no overdue" in x.lower()
        )
        
        # Test 24: Export tasks to JSON
        export_file = f"test_export_{int(time.time())}.json"
        if self.test(
            "Export tasks to JSON",
            "export",
            "-o", export_file,
            check_output=f"✓ Tasks exported to: {export_file}"
        ):
            # Verify the export file exists and is valid JSON
            try:
                import os
                if os.path.exists(export_file):
                    with open(export_file, 'r', encoding='utf-8') as f:
                        json.load(f)
                    print(f"  {GREEN}✓ Export file is valid JSON{RESET}")
                    os.remove(export_file)  # Clean up
            except Exception as e:
                print(f"  {RED}✗ Export file validation failed: {e}{RESET}")
        
        # Test 25: Delete a task
        self.test(
            "Delete a task",
            "delete",
            "-l", self.test_list_name,
            "Task with tags",
            "-y",  # Skip confirmation
            check_output="✓ Task deleted"
        )
        
        # Test 26: Try to delete non-existent task
        self.test(
            "Attempt to delete non-existent task",
            "delete",
            "-l", self.test_list_name,
            "This task does not exist",
            "-y",
            expect_success=False,
            check_output="Task not found"
        )
        
        # Test 27: Delete the test list
        self.test(
            "Delete test list",
            "delete-list",
            self.test_list_name,
            "-y",  # Skip confirmation
            check_output="✓ List deleted"
        )
        
        # Test 28: Verify list was deleted
        returncode, stdout, stderr = self.run_command("lists")
        if self.test_list_name not in stdout:
            print(f"\n{BLUE}Testing:{RESET} Verify list deletion")
            print(f"  {GREEN}✓ PASSED{RESET} - Test list no longer exists")
            self.passed += 1
            self.test_results.append(("PASS", "Verify list deletion"))
        else:
            print(f"\n{BLUE}Testing:{RESET} Verify list deletion")
            print(f"  {RED}✗ FAILED{RESET} - Test list still exists")
            self.failed += 1
            self.test_results.append(("FAIL", "Verify list deletion"))
        
        # Test 29: Verbose mode
        self.test(
            "Verbose mode with lists",
            "-v",
            "lists",
            check_output="ID:"
        )
        
        # Print summary
        self.print_summary()
    
    def print_summary(self):
        """Print test summary"""
        print("\n" + "="*70)
        print(f"{YELLOW}TEST SUMMARY{RESET}")
        print("="*70)
        
        total = self.passed + self.failed
        pass_rate = (self.passed / total * 100) if total > 0 else 0
        
        print(f"\nTotal tests: {total}")
        print(f"{GREEN}Passed: {self.passed}{RESET}")
        print(f"{RED}Failed: {self.failed}{RESET}")
        print(f"Pass rate: {pass_rate:.1f}%")
        
        if self.failed > 0:
            print(f"\n{RED}Failed tests:{RESET}")
            for status, name in self.test_results:
                if status == "FAIL":
                    print(f"  ✗ {name}")
        
        print("\n" + "="*70)
        
        if self.failed == 0:
            print(f"{GREEN}🎉 ALL TESTS PASSED! 🎉{RESET}")
        else:
            print(f"{YELLOW}⚠️  Some tests failed. Please review the output above.{RESET}")
        
        print("="*70 + "\n")

def main():
    """Main function"""
    print(f"\n{BLUE}Starting comprehensive test suite...{RESET}\n")
    
    # Check if authenticated
    runner = TestRunner()
    returncode, stdout, stderr = runner.run_command("lists")
    
    if returncode != 0 and "Not logged in" in (stdout + stderr):
        print(f"{RED}ERROR: Not authenticated!{RESET}")
        print("\nPlease authenticate first:")
        print("  1. uv run scripts/ms-todo-oauth.py login get")
        print("  2. uv run scripts/ms-todo-oauth.py login verify <code>")
        sys.exit(1)
    
    # Run all tests
    runner.run_all_tests()
    
    sys.exit(0 if runner.failed == 0 else 1)

if __name__ == "__main__":
    main()
```

