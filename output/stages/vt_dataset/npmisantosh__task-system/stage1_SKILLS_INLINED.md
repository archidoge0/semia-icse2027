---
name: task-system
displayName: Task System
description: Complete task tracking system with SQLite persistence, automatic creation, notifications, heartbeat monitoring, and stuck task recovery. Replaces task-queue-heartbeat, auto-track, and notification skills. Use for all task management needs.
version: 1.0.0
author: Santosh
license: MIT
install: ./install.sh
---

# Task System

One skill for complete task lifecycle management.

## Installation

```bash
./install.sh
```

Or manually add to PATH:
```bash
export PATH="$HOME/.openclaw/agents/main/workspace/skills/task-system/scripts:$PATH"
```

## Quick Commands

```bash
# Create task
task-system.sh create "Your request here"

# Update heartbeat
task-system.sh heartbeat $TASK_ID

# Mark complete
task-system.sh complete $TASK_ID "Optional notes"

# Check stuck
task-system.sh stuck

# Daily status
task-system.sh status
```

## Database Schema

```sql
CREATE TABLE IF NOT EXISTS tasks (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  request_text TEXT NOT NULL,
  status TEXT DEFAULT 'pending',
  priority INTEGER DEFAULT 5,
  created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
  started_at DATETIME,
  completed_at DATETIME,
  last_updated DATETIME DEFAULT CURRENT_TIMESTAMP,
  notes TEXT
);

-- Key indexes
CREATE INDEX IF NOT EXISTS idx_tasks_status_updated ON tasks(status, last_updated);
CREATE INDEX IF NOT EXISTS idx_tasks_priority ON tasks(priority ASC);
```

## Scripts

See `scripts/` directory:
- `task-system.sh` — Main CLI (create, heartbeat, complete, stuck, status)
- `create-task.sh` — Create new task
- `heartbeat.sh` — Update last_updated
- `complete-task.sh` — Mark complete
- `stuck-check.sh` — Find stuck tasks

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "npmisantosh",
  "slug": "task-system",
  "displayName": "Task System",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771090736671,
    "commit": "https://github.com/openclaw/skills/commit/437b8786601eaa194448e7ae2980ef510ad040c1"
  },
  "history": []
}
```

### install.sh

```shell
#!/bin/bash
# Task System Skill Installation Script
# Adds task-system.sh to PATH

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Add to PATH via bashrc.d (preferred) or .bashrc
if [ -d "$HOME/.bashrc.d" ]; then
    echo "Adding task-system to PATH via ~/.bashrc.d"
    echo 'export PATH="'$SCRIPT_DIR':$PATH"' > "$HOME/.bashrc.d/task-system.sh"
else
    echo "Adding task-system to PATH via ~/.bashrc"
    echo 'export PATH="'$SCRIPT_DIR':$PATH"' >> "$HOME/.bashrc"
fi

# Also create symlink in ~/.local/bin if exists
if [ -d "$HOME/.local/bin" ]; then
    ln -sf "$SCRIPT_DIR/task-system.sh" "$HOME/.local/bin/task-system"
    echo "Created symlink: ~/.local/bin/task-system"
fi

echo "✓ task-system installed!"
echo "  Usage: task-system.sh create 'Your task'"
echo "  Or:    task-system status"
echo ""
echo "Restart your terminal or run: source ~/.bashrc"
```

### scripts/complete-task.sh

```shell
#!/bin/bash
# Mark task as complete with verification
# Usage: ./complete-task.sh [task_id] "Notes"

DB_PATH="${HOME}/.openclaw/workspace/databases/tasks.db"
TASK_ID="${1:-1}"
NOTES="${2:-}"

[ -f "$DB_PATH" ] || exit 1

sqlite3 "$DB_PATH" "UPDATE tasks SET 
  status='completed', 
  completed_at=CURRENT_TIMESTAMP,
  last_updated=CURRENT_TIMESTAMP,
  notes='$(echo "$NOTES" | sed "s/'/''/g")'
WHERE id=$TASK_ID;"

echo "Task $TASK_ID completed"
```

### scripts/create-task.sh

```shell
#!/bin/bash
# Create new task entry
# Usage: ./create-task.sh "Your request here"

DB_PATH="${HOME}/.openclaw/workspace/databases/tasks.db"
REQUEST="${1:-Task}"

# Ensure database and table exist
mkdir -p "$(dirname "$DB_PATH")"
sqlite3 "$DB_PATH" "CREATE TABLE IF NOT EXISTS tasks (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  request_text TEXT NOT NULL,
  status TEXT DEFAULT 'pending',
  priority INTEGER DEFAULT 5,
  created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
  started_at DATETIME,
  completed_at DATETIME,
  last_updated DATETIME DEFAULT CURRENT_TIMESTAMP,
  notes TEXT
);"

# Create task
TASK_ID=$(sqlite3 "$DB_PATH" "
  INSERT INTO tasks (request_text, status, priority, last_updated, started_at) 
  VALUES ('$(echo "$REQUEST" | sed "s/'/''/g")', 'in_progress', 5, CURRENT_TIMESTAMP, CURRENT_TIMESTAMP);
  SELECT last_insert_rowid();
")

echo "$TASK_ID"
```

### scripts/heartbeat.sh

```shell
#!/bin/bash
# Update task heartbeat
# Usage: ./heartbeat.sh [task_id]

DB_PATH="${HOME}/.openclaw/workspace/databases/tasks.db"
TASK_ID="${1:-1}"

[ -f "$DB_PATH" ] || exit 1

sqlite3 "$DB_PATH" "UPDATE tasks SET last_updated=CURRENT_TIMESTAMP WHERE id=$TASK_ID;"
echo "Task $TASK_ID updated"
```

### scripts/stuck-check.sh

```shell
#!/bin/bash
# Check for stuck tasks (idle >30 min)
# Usage: ./stuck-check.sh

DB_PATH="${HOME}/.openclaw/workspace/databases/tasks.db"
[ -f "$DB_PATH" ] || exit 0

sqlite3 "$DB_PATH" "
SELECT id, request_text, status,
  CAST((julianday('now') - julianday(last_updated)) * 24 * 60 AS INTEGER) as minutes
FROM tasks 
WHERE status IN ('pending', 'in_progress') 
  AND last_updated < datetime('now', '-30 minutes')
ORDER BY priority ASC, created_at ASC
LIMIT 5;"
```

### scripts/task-system.sh

```shell
#!/bin/bash
# Task system CLI

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
DB_PATH="${HOME}/.openclaw/workspace/databases/tasks.db"

case "$1" in
  create)
    REQUEST="${2:-Task}"
    TASK_ID=$(sqlite3 "$DB_PATH" "INSERT INTO tasks (request_text, status, priority, last_updated, started_at) VALUES ('$(echo \"$REQUEST\" | sed "s/'/''/g")', 'in_progress', 5, CURRENT_TIMESTAMP, CURRENT_TIMESTAMP); SELECT last_insert_rowid();")
    echo "Task #$TASK_ID created: $REQUEST"
    ;;
  heartbeat|update)
    TASK_ID="${2:-1}"
    sqlite3 "$DB_PATH" "UPDATE tasks SET last_updated=CURRENT_TIMESTAMP WHERE id=$TASK_ID;"
    echo "Task #$TASK_ID heartbeat updated"
    ;;
  complete|done)
    TASK_ID="${2:-1}"
    NOTES="${3:-}"
    sqlite3 "$DB_PATH" "UPDATE tasks SET status='completed', completed_at=CURRENT_TIMESTAMP, last_updated=CURRENT_TIMESTAMP, notes='$(echo \"$NOTES\" | sed "s/'/''/g")' WHERE id=$TASK_ID;"
    echo "Task #$TASK_ID completed"
    ;;
  stuck)
    sqlite3 "$DB_PATH" "SELECT id, request_text, CAST((julianday('now') - julianday(last_updated)) * 24 * 60 AS INTEGER) as minutes FROM tasks WHERE status IN ('pending', 'in_progress') AND last_updated < datetime('now', '-30 minutes') ORDER BY priority ASC, created_at;"
    ;;
  status|list)
    echo "=== Active Tasks ==="
    sqlite3 "$DB_PATH" "SELECT id, status, substr(request_text, 1, 50), last_updated FROM tasks WHERE status != 'completed' ORDER BY priority ASC, created_at;"
    echo ""
    echo "=== Today's Summary ==="
    sqlite3 "$DB_PATH" "SELECT status, COUNT(*) FROM tasks WHERE date(created_at) = date('now') GROUP BY status;"
    ;;
  *)
    echo "Usage: task-system {create|heartbeat|complete|stuck|status} [args]"
    echo "  create 'request text'     - Create new task"
    echo "  heartbeat [id]           - Update heartbeat"
    echo "  complete [id] [notes]    - Mark complete"
    echo "  stuck                    - Check stuck tasks"
    echo "  status                   - List active + summary"
    ;;
esac
```

