---
name: todoist
description: Integrate with Todoist task management using natural language. Use when the user wants to manage Todoist tasks or projects through conversational commands like "show my tasks for today", "add 'call dentist' to my todo list", "complete my task about the meeting", or any mention of Todoist, tasks, due dates, or project management.
credentials:
  - name: TODOIST_API_KEY
    description: Todoist API token from https://todoist.com/app/settings/integrations/developer
    required: true
    sensitive: true
---

# Todoist Skill — Natural Language Task Management

Manage your Todoist tasks conversationally. No need to remember CLI syntax — just talk naturally about your tasks.

## Natural Language Examples

This skill understands conversational requests:

**List tasks:**
- "What tasks do I have today?"
- "Show me my Todoist list for this week"
- "What do I have overdue?"
- "Show priority 1 tasks"

**Add tasks:**
- "Add 'buy milk' to my todo list"
- "Create a task to call the dentist tomorrow"
- "I need to review the Q4 report by Friday"
- "Add 'weekly standup' due every Monday"

**Complete tasks:**
- "Complete my task about the dentist"
- "Mark the milk task as done"
- "I finished the report"

**Manage projects:**
- "What projects do I have in Todoist?"
- "Show tasks from my Work project"

## Prerequisites

- `TODOIST_API_KEY` environment variable must be set with your Todoist API token
- Get your token at: https://todoist.com/app/settings/integrations/developer

## Technical Usage

If you prefer CLI commands or need to script operations, use the Python script directly:

```bash
# List today's tasks
python3 todoist/scripts/todoist.py list --filter "today"

# Add a task
python3 todoist/scripts/todoist.py add "Buy milk" --due "tomorrow" --priority 2

# Complete a task by ID
python3 todoist/scripts/todoist.py complete "TASK_ID"

# List all projects
python3 todoist/scripts/todoist.py projects
```

## Filter Syntax

When filtering tasks (via natural language or CLI):

- `today` — tasks due today
- `overdue` — overdue tasks
- `tomorrow` — tasks due tomorrow
- `p1`, `p2`, `p3`, `p4` — priority filters
- `7 days` — tasks due in next 7 days
- `@label` — tasks with specific label
- `#project` — tasks in project
- Combine with `&` (and) and `|` (or): `today & p1`

## Priority Levels

- `1` — Urgent (red)
- `2` — High (orange)
- `3` — Medium (blue)
- `4` — Low (white/gray, default)

## Features

- ✅ Natural language task management
- ✅ Timezone-aware "today" filtering
- ✅ Smart filtering (excludes completed tasks)
- ✅ Recurring task support
- ✅ Full Todoist API v1 coverage

## Response Format

The script outputs JSON for programmatic use. See `references/api.md` for full API documentation.

## Notes

- The skill automatically filters out completed tasks
- "Today" uses your local timezone (set `TZ` environment variable if needed)
- Natural language dates ("tomorrow", "next Friday") use Todoist's built-in parsing

## [Additional Markdown]

### README.md

# Todoist Skill for OpenClaw

Manage your Todoist tasks directly from OpenClaw. Add tasks, check your list, complete items — all through natural language or CLI commands.

## Features

- ✅ List tasks with filters (today, overdue, by project, by priority)
- ✅ Add new tasks with natural language due dates
- ✅ Complete tasks
- ✅ List all projects
- ✅ Full timezone support (respects your local time)
- ✅ Smart filtering — "today" actually shows today's tasks, not future recurring ones

## Prerequisites

1. **Todoist API Token**
   - Go to https://todoist.com/app/settings/integrations/developer
   - Copy your API token
   - Set it as an environment variable:
     ```bash
     export TODOIST_API_KEY="your_token_here"
     ```

2. **OpenClaw** (if using as a skill)
   - OpenClaw must be installed and running

## Installation

### Option A: Install as OpenClaw Skill (Recommended)

1. Download the latest `.skill` file from [Releases](../../releases)

2. Install to OpenClaw:
   ```bash
   # Copy to OpenClaw skills directory
   sudo cp todoist.skill /usr/lib/node_modules/openclaw/skills/
   
   # Or unzip manually
   sudo unzip todoist.skill -d /usr/lib/node_modules/openclaw/skills/
   ```

3. Restart OpenClaw

4. Done! Now you can say things like:
   - "Show me my tasks for today"
   - "Add 'call dentist' to my todo list for tomorrow"
   - "Complete my task about the meeting"

### Option B: Standalone CLI

If you just want the Python script without OpenClaw integration:

1. Clone this repo:
   ```bash
   git clone https://github.com/YOUR_USERNAME/openclaw-skill-todoist.git
   cd openclaw-skill-todoist
   ```

2. Make sure `TODOIST_API_KEY` is set in your environment

3. Run directly:
   ```bash
   python3 scripts/todoist.py list --filter today
   ```

## Usage

### Natural Language (with OpenClaw)

Once installed, just talk to OpenClaw naturally:

| What you say | What happens |
|-------------|--------------|
| "What tasks do I have today?" | Lists today's open tasks |
| "Add 'buy milk' to my todo list" | Creates task in Inbox |
| "Add 'review PR' due tomorrow priority 2" | Creates task with due date and priority |
| "Complete my task about the dentist" | Completes the matching task |
| "Show my Todoist projects" | Lists all your projects |

### CLI Commands

If running the script directly:

```bash
# List tasks
python3 scripts/todoist.py list
python3 scripts/todoist.py list --filter "today"
python3 scripts/todoist.py list --filter "overdue"
python3 scripts/todoist.py list --project "PROJECT_ID" --limit 10

# Add a task
python3 scripts/todoist.py add "Buy milk"
python3 scripts/todoist.py add "Review PR" --due "tomorrow" --priority 2
python3 scripts/todoist.py add "Weekly report" --due "every Friday"

# Complete a task
python3 scripts/todoist.py complete "TASK_ID"

# List projects
python3 scripts/todoist.py projects
```

### Filter Syntax

When listing tasks, you can use Todoist's powerful filter syntax:

- `today` — Tasks due today
- `tomorrow` — Tasks due tomorrow
- `overdue` — Overdue tasks
- `p1`, `p2`, `p3`, `p4` — Priority filters
- `7 days` — Tasks due in next 7 days
- `@label` — Tasks with specific label
- `#project` — Tasks in project
- `today & p1` — Today's urgent tasks
- `overdue | today` — Overdue or today's tasks

### Priority Levels

- `1` — Urgent (red)
- `2` — High (orange)
- `3` — Medium (blue)
- `4` — Low (white/gray, default)

## Project Structure

```
todoist/
├── SKILL.md              # Instructions for OpenClaw AI
├── scripts/
│   └── todoist.py        # Main CLI script (Python 3)
└── references/
    └── api.md            # Full Todoist API reference
```

## Environment Variables

| Variable | Required | Description |
|----------|----------|-------------|
| `TODOIST_API_KEY` | Yes | Your Todoist API token |
| `TZ` | No | Your timezone (e.g., `America/Chicago`). Used for accurate "today" filtering |

## Troubleshooting

**"TODOIST_API_KEY environment variable not set"**
- Make sure you've exported the API key: `export TODOIST_API_KEY="..."`
- For persistent setup, add it to your `~/.bashrc` or `~/.zshrc`

**Tasks showing wrong date for "today"**
- Set your timezone: `export TZ="America/Chicago"` (or your timezone)

**Permission denied when running script**
- Make it executable: `chmod +x scripts/todoist.py`

## API Reference

See [references/api.md](references/api.md) for complete Todoist API v1 documentation.

Official docs: https://developer.todoist.com/api/v1/

## License

MIT — Do what you want with it.

## Contributing

This is a personal skill, but feel free to fork and modify for your own use.

---

Built for OpenClaw. Works anywhere Python 3 runs.

### references/api.md

# Todoist API v1 Reference

Full REST API documentation for Todoist.

Base URL: `https://api.todoist.com/api/v1`

Authentication: Bearer token in `Authorization` header

## Tasks

### List Tasks
```
GET /tasks
```

Query parameters:
- `project_id` — Filter by project
- `section_id` — Filter by section
- `label` — Filter by label name
- `filter` — Todoist filter string
- `ids` — Comma-separated task IDs
- `limit` — Max results (default: 30)

### Get Task
```
GET /tasks/{task_id}
```

### Create Task
```
POST /tasks
```

Body fields:
- `content` (required) — Task text
- `description` — Task description
- `project_id` — Project to add to (defaults to Inbox)
- `section_id` — Section ID
- `parent_id` — Parent task ID (for subtasks)
- `order` — Position in list
- `labels` — Array of label names
- `priority` — 1 (urgent) to 4 (low)
- `due_string` — Natural language due date
- `due_date` — YYYY-MM-DD format
- `due_datetime` — ISO 8601 datetime
- `due_lang` — Language for parsing due_string
- `assignee_id` — User ID to assign
- `duration` — Object with `amount` and `unit` (minute/day)

### Update Task
```
POST /tasks/{task_id}
```

Same fields as Create Task. Only provided fields are updated.

### Complete Task
```
POST /tasks/{task_id}/close
```

### Reopen Task
```
POST /tasks/{task_id}/reopen
```

### Delete Task
```
DELETE /tasks/{task_id}
```

## Projects

### List Projects
```
GET /projects
```

### Get Project
```
GET /projects/{project_id}
```

### Create Project
```
POST /projects
```

Body:
- `name` (required)
- `parent_id` — Parent project ID
- `color` — Color ID or name
- `is_favorite` — boolean
- `view_style` — "list" or "board"

### Update Project
```
POST /projects/{project_id}
```

### Delete Project
```
DELETE /projects/{project_id}
```

## Sections

Sections are groupings within projects.

### List Sections
```
GET /sections?project_id={project_id}
```

### Create Section
```
POST /sections
```

Body:
- `name` (required)
- `project_id` (required)
- `order` — Position

## Labels

### List Labels
```
GET /labels
```

### Create Label
```
POST /labels
```

Body:
- `name` (required)
- `color` — Color ID
- `is_favorite` — boolean

## Comments

Comments can be on tasks or projects.

### List Comments
```
GET /comments?task_id={task_id}
GET /comments?project_id={project_id}
```

### Create Comment
```
POST /comments
```

Body:
- `task_id` OR `project_id` (required)
- `content` (required) — Text or markdown
- `attachment` — Object with file info

## Shared Labels

### Rename Shared Label
```
POST /labels/shared/rename
```

Body:
- `name` (old name)
- `new_name` (new name)

### Remove Shared Label
```
POST /labels/shared/remove
```

Body:
- `name` — Label name to remove from all tasks

## Quick Add (Natural Language)

```
POST /quick/add
```

Parses natural language task strings:
- `text` (required) — Full task string
- `note` — Additional description
- `reminder` — Reminder string

Example: "Buy milk tomorrow at 5pm p1 #shopping"

## Sync API (Advanced)

For real-time sync, use the Sync API:
- Endpoint: `https://api.todoist.com/sync/v9/sync`
- Supports commands, sync tokens, incremental sync
- See: https://developer.todoist.com/sync/v9/

## Error Responses

HTTP status codes:
- `200` — Success
- `400` — Bad request (invalid params)
- `401` — Unauthorized (bad token)
- `403` — Forbidden (no access)
- `404` — Not found
- `422` — Unprocessable entity
- `429` — Rate limited
- `500` — Server error

Error body:
```json
{
  "error": "Error message",
  "error_code": 20,
  "error_extra": { ... },
  "http_code": 400
}
```

## Rate Limits

- 450 requests per 15 minutes per token
- Rate limit headers included in responses
- Backoff on 429 responses

## Colors

Color IDs for projects/labels:
- 30: Light red
- 31: Light orange
- 32: Light yellow
- 33: Light green
- 34: Light teal
- 35: Light blue
- 36: Light purple
- 37: Light gray
- 38: Dark red
- 39: Dark orange
- 40: Dark yellow
- 41: Dark green
- 42: Dark teal
- 43: Dark blue
- 44: Dark purple
- 45: Dark gray
- 46: Red
- 47: Orange
- 48: Yellow
- 49: Green
- 50: Teal
- 51: Blue
- 52: Purple
- 53: Gray


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "hail2skins",
  "slug": "todoist-natural-language",
  "displayName": "Todoist Natural Language",
  "latest": {
    "version": "1.0.8",
    "publishedAt": 1771647028479,
    "commit": "https://github.com/openclaw/skills/commit/7dd3bd586365cab379320f7fc1d0389cdd30f1db"
  },
  "history": [
    {
      "version": "1.0.6",
      "publishedAt": 1771550832109,
      "commit": "https://github.com/openclaw/skills/commit/bf6049a1a5876f32ee1a0d130692157926dd61c9"
    },
    {
      "version": "1.0.5",
      "publishedAt": 1771476846370,
      "commit": "https://github.com/openclaw/skills/commit/b18bed14a0e84ddbc3dc00ad19ee76aaec04349a"
    },
    {
      "version": "1.0.4",
      "publishedAt": 1770095616839,
      "commit": "https://github.com/clawdbot/skills/commit/f24e7925bf7859df66134b81c0c2d9b257f669d2"
    }
  ]
}
```

### scripts/todoist.py

```python
#!/usr/bin/env python3
"""
Todoist API client for OpenClaw.
Uses TODOIST_API_KEY environment variable for authentication.
API: https://developer.todoist.com/api/v1/
"""

import os
import sys
import json
import argparse
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode

API_BASE = "https://api.todoist.com/api/v1"

def get_auth_headers():
    """Get authorization headers with API token."""
    token = os.environ.get("TODOIST_API_KEY")
    if not token:
        print(json.dumps({"error": "TODOIST_API_KEY environment variable not set"}), file=sys.stderr)
        sys.exit(1)
    return {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }

def make_request(endpoint, method="GET", data=None, params=None):
    """Make an API request to Todoist."""
    url = f"{API_BASE}{endpoint}"
    if params:
        url += "?" + urlencode(params)
    
    headers = get_auth_headers()
    
    try:
        req = Request(url, method=method, headers=headers)
        if data:
            req.data = json.dumps(data).encode("utf-8")
        
        with urlopen(req, timeout=30) as response:
            body = response.read().decode("utf-8")
            # Handle empty responses (e.g., 204 No Content from close/reopen)
            if not body:
                return {"success": True}
            return json.loads(body)
    except HTTPError as e:
        error_body = e.read().decode("utf-8")
        try:
            error_json = json.loads(error_body)
            print(json.dumps({"error": error_json}), file=sys.stderr)
        except:
            print(json.dumps({"error": f"HTTP {e.code}: {error_body}"}), file=sys.stderr)
        sys.exit(1)
    except URLError as e:
        print(json.dumps({"error": f"Request failed: {e.reason}"}), file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(json.dumps({"error": str(e)}), file=sys.stderr)
        sys.exit(1)

# --- Task Operations ---

def list_tasks(filter_str=None, project_id=None, label=None, priority=None, limit=50):
    """List tasks with optional filters."""
    from datetime import datetime
    import os
    
    params = {"limit": limit}
    if filter_str:
        params["filter"] = filter_str
    if project_id:
        params["project_id"] = project_id
    if label:
        params["label"] = label
    
    response = make_request("/tasks", params=params)
    tasks = response.get("results", []) if isinstance(response, dict) else response
    
    # Always filter out completed tasks
    tasks = [t for t in tasks if not t.get("checked", False)]
    
    # Client-side filter: when using "today" filter, API returns recurring tasks too
    # Filter to only tasks actually due today (respecting user's timezone)
    if filter_str and filter_str.lower() == "today":
        # Use US/Central timezone (from USER.md) or fallback to local
        tz = os.environ.get("TZ", "America/Chicago")
        try:
            from zoneinfo import ZoneInfo
            now = datetime.now(ZoneInfo(tz))
        except:
            now = datetime.now()
        today_str = now.strftime("%Y-%m-%d")
        tasks = [t for t in tasks if t.get("due", {}).get("date") == today_str]
    
    # Client-side priority filter since API doesn't support it directly
    if priority:
        tasks = [t for t in tasks if t.get("priority") == int(priority)]
    
    return tasks

def get_task(task_id):
    """Get a specific task by ID."""
    return make_request(f"/tasks/{task_id}")

def resolve_project(project_ref):
    """Resolve a project name or ID to a project ID."""
    if not project_ref:
        return None
    # If it looks like an ID (alphanumeric string), return as-is
    if len(project_ref) > 10 and all(c.isalnum() or c in '-_' for c in project_ref):
        return project_ref
    # Otherwise, look up by name (case-insensitive)
    projects = list_projects()
    if isinstance(projects, dict):
        projects = projects.get('results', [])
    project_ref_lower = project_ref.lower()
    for p in projects:
        if p.get('name', '').lower() == project_ref_lower:
            return p.get('id')
    # Not found, return original (will fail later with clearer error)
    return project_ref

def create_task(content, project_id=None, due_string=None, priority=None, labels=None, description=None, duration_amount=None, duration_unit=None):
    """Create a new task."""
    data = {"content": content}
    if project_id:
        data["project_id"] = project_id
    if due_string:
        data["due_string"] = due_string
    if priority:
        data["priority"] = int(priority)
    if labels:
        data["labels"] = labels if isinstance(labels, list) else [labels]
    if description:
        data["description"] = description
    if duration_amount is not None and duration_unit:
        # REST API v2 uses duration_amount and duration_unit as separate fields
        data["duration_amount"] = int(duration_amount)
        data["duration_unit"] = duration_unit
    
    return make_request("/tasks", method="POST", data=data)

def complete_task(task_id):
    """Mark a task as completed."""
    return make_request(f"/tasks/{task_id}/close", method="POST")

def uncomplete_task(task_id):
    """Reopen a completed task."""
    return make_request(f"/tasks/{task_id}/reopen", method="POST")

def update_task(task_id, content=None, due_string=None, priority=None, labels=None, description=None, duration_amount=None, duration_unit=None):
    """Update an existing task."""
    data = {}
    if content:
        data["content"] = content
    if due_string:
        data["due_string"] = due_string
    if priority:
        data["priority"] = int(priority)
    if labels:
        data["labels"] = labels if isinstance(labels, list) else [labels]
    if description is not None:
        data["description"] = description
    if duration_amount is not None and duration_unit:
        # REST API v2 uses duration_amount and duration_unit as separate fields
        data["duration_amount"] = int(duration_amount)
        data["duration_unit"] = duration_unit
    
    return make_request(f"/tasks/{task_id}", method="POST", data=data)

def delete_task(task_id):
    """Delete a task permanently."""
    make_request(f"/tasks/{task_id}", method="DELETE")
    return {"success": True, "message": f"Task {task_id} deleted"}

def create_task_with_duration_sync(content, due_string=None, duration_amount=None, duration_unit=None, project_id=None, priority=None):
    """Create a task using Sync API to support duration (workaround for REST API limitation)."""
    import uuid
    
    command = {
        "type": "item_add",
        "temp_id": str(uuid.uuid4()),
        "uuid": str(uuid.uuid4()),
        "args": {
            "content": content
        }
    }
    
    if due_string:
        command["args"]["due"] = {"string": due_string}
    if project_id:
        command["args"]["project_id"] = project_id
    if priority:
        command["args"]["priority"] = priority
    if duration_amount and duration_unit:
        command["args"]["duration"] = {"amount": int(duration_amount), "unit": duration_unit}
    
    # Use Sync API endpoint
    sync_url = "https://api.todoist.com/sync/v9/sync"
    headers = get_auth_headers()
    headers["Content-Type"] = "application/x-www-form-urlencoded"
    
    data = {
        "commands": json.dumps([command]),
        "sync_token": "*"
    }
    
    try:
        from urllib.parse import urlencode
        req = Request(sync_url, method="POST", headers=headers, data=urlencode(data).encode("utf-8"))
        with urlopen(req, timeout=30) as response:
            body = response.read().decode("utf-8")
            result = json.loads(body)
            
            # Check for errors
            cmd_uuid = command["uuid"]
            if "sync_status" in result and cmd_uuid in result["sync_status"]:
                status = result["sync_status"][cmd_uuid]
                if status == "ok":
                    # Return the created task info
                    return {
                        "success": True,
                        "content": content,
                        "due": due_string,
                        "duration": {"amount": duration_amount, "unit": duration_unit} if duration_amount else None
                    }
                else:
                    return {"error": status}
            return result
    except HTTPError as e:
        error_body = e.read().decode("utf-8")
        return {"error": f"HTTP {e.code}: {error_body}"}
    except Exception as e:
        return {"error": str(e)}

# --- Project Operations ---

def list_projects():
    """List all projects."""
    return make_request("/projects")

def get_project(project_id):
    """Get a specific project."""
    return make_request(f"/projects/{project_id}")

# --- Main CLI ---

def main():
    parser = argparse.ArgumentParser(description="Todoist CLI for OpenClaw")
    subparsers = parser.add_subparsers(dest="command", help="Commands")
    
    # List tasks
    list_parser = subparsers.add_parser("list", help="List tasks")
    list_parser.add_argument("--filter", "-f", help="Todoist filter string (e.g., 'today', 'overdue', 'p1')")
    list_parser.add_argument("--project", "-p", help="Project name or ID (e.g., 'Personal', 'Work')")
    list_parser.add_argument("--label", "-l", help="Label name")
    list_parser.add_argument("--priority", type=int, choices=[1, 2, 3, 4], help="Priority (1=urgent, 4=low)")
    list_parser.add_argument("--limit", type=int, default=50, help="Max results")
    
    # Get task
    get_parser = subparsers.add_parser("get", help="Get a specific task")
    get_parser.add_argument("task_id", help="Task ID")
    
    # Add task
    add_parser = subparsers.add_parser("add", help="Add a new task")
    add_parser.add_argument("content", help="Task content")
    add_parser.add_argument("--project", "-p", help="Project name or ID (e.g., 'Personal', 'Work')")
    add_parser.add_argument("--due", "-d", help="Due date (natural language: 'tomorrow', 'next Monday')")
    add_parser.add_argument("--priority", type=int, choices=[1, 2, 3, 4], default=4, help="Priority (1=urgent, 4=low)")
    add_parser.add_argument("--label", "-l", action="append", help="Label (can use multiple)")
    add_parser.add_argument("--description", help="Task description")
    add_parser.add_argument("--duration-amount", type=int, help="Duration amount (e.g., 30, 60)")
    add_parser.add_argument("--duration-unit", choices=["minute", "min", "day"], help="Duration unit (minute/min or day)")
    
    # Complete task
    complete_parser = subparsers.add_parser("complete", help="Complete a task")
    complete_parser.add_argument("task_id", help="Task ID")
    
    # Uncomplete task
    uncomplete_parser = subparsers.add_parser("uncomplete", help="Reopen a completed task")
    uncomplete_parser.add_argument("task_id", help="Task ID")
    
    # Update task
    update_parser = subparsers.add_parser("update", help="Update a task")
    update_parser.add_argument("task_id", help="Task ID")
    update_parser.add_argument("--content", "-c", help="New task content")
    update_parser.add_argument("--due", "-d", help="New due date")
    update_parser.add_argument("--priority", type=int, choices=[1, 2, 3, 4], help="Priority")
    update_parser.add_argument("--label", "-l", action="append", help="Labels (replaces existing)")
    update_parser.add_argument("--description", help="Task description")
    update_parser.add_argument("--duration-amount", type=int, help="Duration amount (e.g., 30, 60)")
    update_parser.add_argument("--duration-unit", choices=["minute", "min", "day"], help="Duration unit (minute/min or day)")
    
    # Delete task
    delete_parser = subparsers.add_parser("delete", help="Delete a task permanently")
    delete_parser.add_argument("task_id", help="Task ID")
    
    # List projects
    subparsers.add_parser("projects", help="List all projects")
    
    # Get project
    get_project_parser = subparsers.add_parser("project", help="Get a project")
    get_project_parser.add_argument("project_id", help="Project ID")
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        sys.exit(1)
    
    # Execute command
    result = None
    
    if args.command == "list":
        result = list_tasks(
            filter_str=args.filter,
            project_id=resolve_project(args.project),
            label=args.label,
            priority=args.priority,
            limit=args.limit
        )
    elif args.command == "get":
        result = get_task(args.task_id)
    elif args.command == "add":
        # Use Sync API if duration is specified (REST API has issues with duration)
        if args.duration_amount and args.duration_unit:
            result = create_task_with_duration_sync(
                content=args.content,
                due_string=args.due,
                duration_amount=args.duration_amount,
                duration_unit=args.duration_unit,
                project_id=resolve_project(args.project),
                priority=args.priority
            )
        else:
            result = create_task(
                content=args.content,
                project_id=resolve_project(args.project),
                due_string=args.due,
                priority=args.priority,
                labels=args.label,
                description=args.description
            )
    elif args.command == "complete":
        result = complete_task(args.task_id)
    elif args.command == "uncomplete":
        result = uncomplete_task(args.task_id)
    elif args.command == "update":
        result = update_task(
            task_id=args.task_id,
            content=args.content,
            due_string=args.due,
            priority=args.priority,
            labels=args.label,
            description=args.description,
            duration_amount=args.duration_amount,
            duration_unit=args.duration_unit
        )
    elif args.command == "delete":
        result = delete_task(args.task_id)
    elif args.command == "projects":
        result = list_projects()
    elif args.command == "project":
        result = get_project(args.project_id)
    
    if result is not None:
        print(json.dumps(result, indent=2))

if __name__ == "__main__":
    main()
```

### skill.json

```json
{
  "name": "todoist",
  "description": "Integrate with Todoist task management using natural language",
  "version": "1.0.4",
  "credentials": [
    {
      "name": "TODOIST_API_KEY",
      "description": "Todoist API token from https://todoist.com/app/settings/integrations/developer",
      "required": true,
      "sensitive": true
    }
  ],
  "optional_env": ["TZ"],
  "install": {
    "type": "manual",
    "note": "Copy to ~/.openclaw/skills/todoist/ — no sudo required for user install"
  }
}
```

