---
name: no-nonsense-tasks
description: No-nonsense task manager using SQLite. Track tasks with statuses (backlog, todo, in-progress, done), descriptions, and tags. Use when managing personal tasks, to-do items, project tracking, or any workflow that needs status-based task organization. Supports adding, listing, filtering, updating, moving, and deleting tasks.
---

# No Nonsense Tasks

Simple SQLite-backed task tracking. No fluff, no complexity, just tasks that get done.

## Prerequisites

- `sqlite3` CLI tool must be installed

## Quick Start

Initialize the database:

```bash
./scripts/init_db.sh
```

Add your first task:

```bash
./scripts/task_add.sh "Build task tracker skill" \
  --description "Create a SQLite-based task manager" \
  --tags "work,urgent" \
  --status todo
```

List all tasks:

```bash
./scripts/task_list.sh
```

## Task Statuses

Tasks flow through four statuses:

- **backlog** - Ideas and future tasks
- **todo** - Ready to work on
- **in-progress** - Currently being worked on
- **done** - Completed tasks

## Commands

### Initialize Database

```bash
./scripts/init_db.sh
```

Default location: `~/.no-nonsense/tasks.db`  
Override with: `export NO_NONSENSE_TASKS_DB=/path/to/tasks.db`

### Add Task

```bash
./scripts/task_add.sh <title> [options]
```

**Options:**
- `-d, --description TEXT` - Task description
- `-t, --tags TAGS` - Comma-separated tags
- `-s, --status STATUS` - Task status (default: backlog)

**Example:**
```bash
./scripts/task_add.sh "Deploy to prod" --description "Deploy v2.0" --tags "deploy,critical" --status todo
```

### List Tasks

```bash
./scripts/task_list.sh [--status STATUS]
```

**Examples:**
```bash
./scripts/task_list.sh              # All tasks
./scripts/task_list.sh --status todo
```

### Show Task Details

```bash
./scripts/task_show.sh <task_id>
```

### Move Task to Different Status

```bash
./scripts/task_move.sh <task_id> --status <STATUS>
```

**Example:**
```bash
./scripts/task_move.sh 7 --status in-progress
```

### Update Task Fields

```bash
./scripts/task_update.sh <task_id> [options]
```

**Options:**
- `--title TEXT` - Update title
- `-d, --description TEXT` - Update description
- `-t, --tags TAGS` - Update tags (comma-separated)
- `-s, --status STATUS` - Update status

### Update Tags (Shortcut)

```bash
./scripts/task_tag.sh <task_id> --tags <TAGS>
```

**Example:**
```bash
./scripts/task_tag.sh 8 --tags "urgent,bug,frontend"
```

### Filter by Tag

```bash
./scripts/task_filter.sh <tag>
```

### Delete Task

```bash
./scripts/task_delete.sh <task_id>
```

### View Statistics

```bash
./scripts/task_stats.sh
```

Shows count of tasks by status and total.

## Usage Tips

**Typical workflow:**

1. Add new ideas to backlog: `task_add.sh "Task idea" --status backlog`
2. Move tasks to todo when ready: `task_move.sh <id> --status todo`
3. Start work: `task_move.sh <id> --status in-progress`
4. Complete: `task_move.sh <id> --status done`

**Tag organization:**

- Use tags for categories: `work`, `personal`, `urgent`, `bug`, `feature`
- Combine tags: `urgent,work,api` or `personal,home,shopping`
- Filter by any tag: `task_filter.sh urgent`

**Status filtering:**

- Focus on current work: `task_list.sh --status in-progress`
- Plan your day: `task_list.sh --status todo`
- Review completed: `task_list.sh --status done`

## [Additional Markdown]

### AGENT.md

# AGENT.md - Development Guide

This file is for AI agents and developers working on the no-nonsense-tasks skill.

## Architecture

**Components:**

- `scripts/lib.sh` - Common functions and variables
- `scripts/*.sh` - Individual command scripts
- `migrations/*.sql` - Database schema migrations

**Database:**

- SQLite3 at `~/.no-nonsense/tasks.db` (default)
- Override with `NO_NONSENSE_DB` environment variable

## Code Standards

**Shell scripts:**

- Use `#!/usr/bin/env bash` shebang
- Source `lib.sh` for common functions
- All user input must be validated/escaped before SQL use

**SQL Injection Protection:**

- Use `sql_escape()` for string inputs
- Use `validate_task_id()` for numeric IDs
- Use `validate_status()` for status enums

**Error Handling:**

- Always check if DB exists with `check_db_exists()`
- Handle zero-result cases with friendly messages
- Validate all user input before processing

**Common Functions (lib.sh):**

- `check_db_exists()` - Verify DB file exists
- `sql_escape()` - Escape single quotes for SQL
- `validate_task_id()` - Ensure ID is numeric
- `validate_status()` - Validate status enum
- `STATUS_ORDER_CASE` - Standard status sorting

## Migrations

**How it works:**

1. Migrations live in `migrations/*.sql`
2. Named with format: `001_description.sql`, `002_another.sql`, etc.
3. `init_db.sh` tracks which migrations have been applied
4. Safe to run `init_db.sh` multiple times - skips already-applied migrations

**Adding a new migration:**

1. Create `migrations/00X_description.sql` (next number in sequence)
2. Write SQL schema changes
3. Run `./scripts/init_db.sh` to apply
4. Migration is tracked in `schema_migrations` table

**Example migration:**

```sql
-- migrations/002_add_priority.sql
ALTER TABLE tasks ADD COLUMN priority TEXT DEFAULT 'medium' 
    CHECK(priority IN ('low', 'medium', 'high'));
CREATE INDEX IF NOT EXISTS idx_priority ON tasks(priority);
```

**Important:**

- Migrations are forward-only (no rollback mechanism)
- Test migrations on a copy of the DB first
- Use `IF NOT EXISTS` for idempotent operations when possible

## Environment Variables

- `NO_NONSENSE_TASKS_DB` - Database file path (default: `~/.no-nonsense/tasks.db`)

## Testing

**Manual testing checklist:**

- [ ] Add task with quotes/special chars in title
- [ ] List with zero tasks
- [ ] Filter by non-existent tag
- [ ] Show non-existent task ID
- [ ] Move task with invalid status
- [ ] Update with invalid field name
- [ ] Delete non-existent task

**SQL injection test cases:**

```bash
# These should NOT break or execute arbitrary SQL
./scripts/task_add.sh "'; DROP TABLE tasks; --"
./scripts/task_tag.sh 1 "'; DELETE FROM tasks; --"
./scripts/task_filter.sh "' OR '1'='1"
```

## Common Patterns

**Adding a new command:**

1. Create `scripts/task_newcmd.sh`
2. Start with standard template:

```bash
#!/usr/bin/env bash
# Description of command

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/lib.sh"

check_db_exists

# Your logic here
```

3. Validate inputs
4. Escape SQL strings
5. Handle zero-result cases
6. Update SKILL.md with usage examples

## Known Limitations

- Tag search uses LIKE pattern (matches partial strings)
- No task archiving/soft delete
- No due dates or priorities (yet - see migration example)
- No multi-user support
- No task dependencies or subtasks

### README.md

# No Nonsense Tasks Skill

A lightweight SQLite-based task manager designed for AI agents like [molt.bot](https://molt.bot).

## Quick Start

```bash
# Initialize database
./scripts/init_db.sh

# Add a task
./scripts/task_add.sh "Fix bug" --tags "urgent" --status todo

# List tasks
./scripts/task_list.sh

# Move to in-progress
./scripts/task_move.sh 1 --status in-progress

# Mark as done
./scripts/task_move.sh 1 --status done
```

## Features

- Four task statuses: backlog → todo → in-progress → done
- Tag filtering with exact match
- SQLite database (no external dependencies)
- Migration system for schema evolution
- SQL injection protection
- Designed for AI agent automation

## Commands

```bash
task_add.sh      # Create tasks
task_list.sh     # List and filter by status
task_show.sh     # Show task details
task_move.sh     # Change status
task_update.sh   # Update fields
task_tag.sh      # Manage tags
task_filter.sh   # Filter by tag
task_delete.sh   # Delete tasks
task_stats.sh    # Show statistics
```

Run any command with `--help` for usage details.

## Configuration

Database location: `~/.no-nonsense/tasks.db`

Override with environment variable:

```bash
export NO_NONSENSE_TASKS_DB=/path/to/tasks.db
```

## Documentation

- [SKILL.md](SKILL.md) - Complete usage guide
- [AGENT.md](AGENT.md) - Development documentation

## Requirements

- `bash`
- `sqlite3`

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "dvjn",
  "slug": "no-nonsense-tasks",
  "displayName": "Tasks Skill",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1769609482887,
    "commit": "https://github.com/clawdbot/skills/commit/499fed8e295b146b4806b88e0bf203c3de3d9351"
  },
  "history": []
}
```

### migrations/001_initial_schema.sql

```sql
-- Initial schema
CREATE TABLE IF NOT EXISTS tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    description TEXT,
    tags TEXT,
    status TEXT DEFAULT 'backlog' CHECK(status IN ('backlog', 'todo', 'in-progress', 'done')),
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_status ON tasks(status);
CREATE INDEX IF NOT EXISTS idx_created_at ON tasks(created_at);

CREATE TRIGGER IF NOT EXISTS update_timestamp 
AFTER UPDATE ON tasks
BEGIN
    UPDATE tasks SET updated_at = CURRENT_TIMESTAMP WHERE id = NEW.id;
END;
```

### mise.toml

```toml
[tools]
shfmt = "3.12.0"
shellcheck = "0.11.0"
rumdl = "0.1.2"
```

### scripts/init_db.sh

```shell
#!/usr/bin/env bash
# Initialize the task tracker database with migration support

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=scripts/lib.sh
source "$SCRIPT_DIR/lib.sh"

DB_DIR=$(dirname "$DB_PATH")
MIGRATIONS_DIR="$SCRIPT_DIR/../migrations"

# Create directory if it doesn't exist
mkdir -p "$DB_DIR"

# Create migrations tracking table if it doesn't exist
sqlite3 "$DB_PATH" <<EOF
CREATE TABLE IF NOT EXISTS schema_migrations (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    migration_name TEXT NOT NULL UNIQUE,
    applied_at DATETIME DEFAULT CURRENT_TIMESTAMP
);
EOF

echo "Database location: $DB_PATH"
echo "Checking for migrations..."
echo ""

# Apply each migration in order
applied_count=0
skipped_count=0

for migration_file in "$MIGRATIONS_DIR"/*.sql; do
	if [ ! -f "$migration_file" ]; then
		continue
	fi

	migration_name=$(basename "$migration_file")

	# Escape single quotes for SQL
	migration_name_esc=$(sql_escape "$migration_name")

	# Check if migration has already been applied
	already_applied=$(sqlite3 "$DB_PATH" "SELECT COUNT(*) FROM schema_migrations WHERE migration_name = '$migration_name_esc';")

	if [ "$already_applied" -eq 1 ]; then
		echo "⊘ Skipped: $migration_name (already applied)"
		((skipped_count++))
	else
		echo "→ Applying: $migration_name"

		# Apply the migration
		if sqlite3 "$DB_PATH" <"$migration_file"; then
			# Record successful migration
			sqlite3 "$DB_PATH" "INSERT INTO schema_migrations (migration_name) VALUES ('$migration_name_esc');"
			echo "✓ Applied: $migration_name"
			((applied_count++))
		else
			echo "✗ Failed: $migration_name"
			exit 1
		fi
	fi
done

echo ""
echo "Migration summary:"
echo "  Applied: $applied_count"
echo "  Skipped: $skipped_count"
echo ""
echo "✓ Database ready at: $DB_PATH"
```

### scripts/lib.sh

```shell
#!/usr/bin/env bash
# Common functions and variables for no-nonsense-tasks

# Database configuration
DB_PATH="${NO_NONSENSE_TASKS_DB:-$HOME/.no-nonsense/tasks.db}"

# Check if database exists
check_db_exists() {
	if [ ! -f "$DB_PATH" ]; then
		echo "Error: Database not initialized. Run init_db.sh first."
		exit 1
	fi
}

# Escape single quotes for SQL
sql_escape() {
	local input="$1"
	echo "${input//\'/\'\'}"
}

# Validate task ID is numeric
validate_task_id() {
	local task_id="$1"
	if ! [[ "$task_id" =~ ^[0-9]+$ ]]; then
		echo "Error: Task ID must be a number"
		exit 1
	fi
}

# Validate status
validate_status() {
	local status="$1"
	case "$status" in
	backlog | todo | in-progress | done)
		return 0
		;;
	*)
		echo "Error: Invalid status '$status'. Must be: backlog, todo, in-progress, or done"
		exit 1
		;;
	esac
}

# Standard status ordering for queries (used in SQL ORDER BY clauses)
# shellcheck disable=SC2034
STATUS_ORDER_CASE="
    CASE status
        WHEN 'in-progress' THEN 1
        WHEN 'todo' THEN 2
        WHEN 'backlog' THEN 3
        WHEN 'done' THEN 4
    END
"
```

### scripts/task_add.sh

```shell
#!/usr/bin/env bash
# Add a new task

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=scripts/lib.sh
source "$SCRIPT_DIR/lib.sh"

# Parse arguments
TITLE=""
DESCRIPTION=""
TAGS=""
STATUS="backlog"

while [[ $# -gt 0 ]]; do
	case $1 in
	--description | -d)
		DESCRIPTION="$2"
		shift 2
		;;
	--tags | -t)
		TAGS="$2"
		shift 2
		;;
	--status | -s)
		STATUS="$2"
		shift 2
		;;
	--help | -h)
		echo "Usage: task_add.sh <title> [options]"
		echo ""
		echo "Options:"
		echo "  -d, --description TEXT   Task description"
		echo "  -t, --tags TAGS          Comma-separated tags"
		echo "  -s, --status STATUS      Task status (backlog, todo, in-progress, done)"
		echo "                           Default: backlog"
		echo ""
		echo "Examples:"
		echo "  task_add.sh \"Fix bug\""
		echo "  task_add.sh \"Review PR\" --description \"Check auth changes\" --tags \"urgent,review\""
		echo "  task_add.sh \"Deploy\" --status todo --tags \"critical\""
		exit 0
		;;
	-*)
		echo "Error: Unknown option: $1"
		echo "Run with --help for usage information"
		exit 1
		;;
	*)
		if [ -z "$TITLE" ]; then
			TITLE="$1"
		else
			echo "Error: Unexpected argument: $1"
			echo "Run with --help for usage information"
			exit 1
		fi
		shift
		;;
	esac
done

if [ -z "$TITLE" ]; then
	echo "Error: Title is required"
	echo "Run with --help for usage information"
	exit 1
fi

check_db_exists

validate_status "$STATUS"

# Escape for SQL
TITLE_ESC=$(sql_escape "$TITLE")
DESCRIPTION_ESC=$(sql_escape "$DESCRIPTION")
TAGS_ESC=$(sql_escape "$TAGS")

# Insert task
sqlite3 "$DB_PATH" <<EOF
INSERT INTO tasks (title, description, tags, status) 
VALUES ('$TITLE_ESC', '$DESCRIPTION_ESC', '$TAGS_ESC', '$STATUS');
SELECT 'Task added with ID: ' || last_insert_rowid();
EOF
```

### scripts/task_delete.sh

```shell
#!/usr/bin/env bash
# Delete a task

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=scripts/lib.sh
source "$SCRIPT_DIR/lib.sh"

check_db_exists

TASK_ID="$1"

if [ -z "$TASK_ID" ]; then
	echo "Usage: task_delete.sh <task_id>"
	exit 1
fi

validate_task_id "$TASK_ID"

# Get task title before deleting
TITLE=$(sqlite3 "$DB_PATH" "SELECT title FROM tasks WHERE id = $TASK_ID;")

if [ -z "$TITLE" ]; then
	echo "Error: Task #$TASK_ID not found"
	exit 1
fi

# Delete task
sqlite3 "$DB_PATH" "DELETE FROM tasks WHERE id = $TASK_ID;"
echo "✓ Task #$TASK_ID deleted: $TITLE"
```

### scripts/task_filter.sh

```shell
#!/usr/bin/env bash
# Filter tasks by tag

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=scripts/lib.sh
source "$SCRIPT_DIR/lib.sh"

check_db_exists

TAG="$1"

if [ -z "$TAG" ]; then
	echo "Usage: task_filter.sh <tag>"
	exit 1
fi

# Escape for SQL
TAG_ESC=$(sql_escape "$TAG")

# Match exact tags in comma-separated list
# We use a CASE statement to handle exact matching:
# - Match if tags column equals the tag exactly
# - Match if tags starts with "tag,"
# - Match if tags ends with ",tag"
# - Match if tags contains ",tag,"
RESULT=$(
	sqlite3 -header -column "$DB_PATH" <<EOF
SELECT 
    id as ID,
    status as Status,
    title as Title,
    tags as Tags,
    substr(created_at, 1, 10) as Created
FROM tasks 
WHERE tags = '$TAG_ESC'
   OR tags LIKE '$TAG_ESC,%'
   OR tags LIKE '%,$TAG_ESC'
   OR tags LIKE '%,$TAG_ESC,%'
ORDER BY $STATUS_ORDER_CASE, created_at DESC;
EOF
)

if [ -z "$RESULT" ]; then
	echo "No tasks found with tag: $TAG"
	exit 0
fi

echo "$RESULT"
```

### scripts/task_list.sh

```shell
#!/usr/bin/env bash
# List tasks with optional status filter

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=scripts/lib.sh
source "$SCRIPT_DIR/lib.sh"

check_db_exists

STATUS_FILTER=""

while [[ $# -gt 0 ]]; do
	case $1 in
	--status | -s)
		STATUS_FILTER="$2"
		shift 2
		;;
	--help | -h)
		echo "Usage: task_list.sh [options]"
		echo ""
		echo "Options:"
		echo "  -s, --status STATUS   Filter by status (backlog, todo, in-progress, done)"
		echo ""
		echo "Examples:"
		echo "  task_list.sh                    # List all tasks"
		echo "  task_list.sh --status todo      # List only todo tasks"
		echo "  task_list.sh -s in-progress     # List in-progress tasks"
		exit 0
		;;
	-*)
		echo "Error: Unknown option: $1"
		echo "Run with --help for usage information"
		exit 1
		;;
	*)
		# Support old positional argument style for backwards compatibility
		if [ -z "$STATUS_FILTER" ]; then
			STATUS_FILTER="$1"
		else
			echo "Error: Unexpected argument: $1"
			exit 1
		fi
		shift
		;;
	esac
done

if [ -z "$STATUS_FILTER" ]; then
	# List all tasks
	RESULT=$(
		sqlite3 -header -column "$DB_PATH" <<EOF
SELECT 
    id as ID,
    status as Status,
    title as Title,
    tags as Tags,
    substr(created_at, 1, 10) as Created
FROM tasks 
ORDER BY $STATUS_ORDER_CASE, created_at DESC;
EOF
	)
	if [ -z "$RESULT" ]; then
		echo "No tasks found. Add one with task_add.sh"
		exit 0
	fi
	echo "$RESULT"
else
	# Escape for SQL
	STATUS_FILTER_ESC=$(sql_escape "$STATUS_FILTER")

	# List tasks by status
	RESULT=$(
		sqlite3 -header -column "$DB_PATH" <<EOF
SELECT 
    id as ID,
    title as Title,
    tags as Tags,
    substr(created_at, 1, 10) as Created
FROM tasks 
WHERE status = '$STATUS_FILTER_ESC'
ORDER BY created_at DESC;
EOF
	)
	if [ -z "$RESULT" ]; then
		echo "No tasks found with status: $STATUS_FILTER"
		exit 0
	fi
	echo "$RESULT"
fi
```

### scripts/task_move.sh

```shell
#!/usr/bin/env bash
# Move task to a different status

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=scripts/lib.sh
source "$SCRIPT_DIR/lib.sh"

check_db_exists

TASK_ID=""
NEW_STATUS=""

while [[ $# -gt 0 ]]; do
	case $1 in
	--status | -s)
		NEW_STATUS="$2"
		shift 2
		;;
	--help | -h)
		echo "Usage: task_move.sh <task_id> <options>"
		echo ""
		echo "Options:"
		echo "  -s, --status STATUS   New status (backlog, todo, in-progress, done)"
		echo ""
		echo "Examples:"
		echo "  task_move.sh 3 --status todo"
		echo "  task_move.sh 7 -s in-progress"
		echo "  task_move.sh 12 --status done"
		exit 0
		;;
	-*)
		echo "Error: Unknown option: $1"
		echo "Run with --help for usage information"
		exit 1
		;;
	*)
		if [ -z "$TASK_ID" ]; then
			TASK_ID="$1"
		elif [ -z "$NEW_STATUS" ]; then
			# Support old positional argument for backwards compatibility
			NEW_STATUS="$1"
		else
			echo "Error: Unexpected argument: $1"
			exit 1
		fi
		shift
		;;
	esac
done

if [ -z "$TASK_ID" ] || [ -z "$NEW_STATUS" ]; then
	echo "Error: Task ID and status are required"
	echo "Run with --help for usage information"
	exit 1
fi

validate_task_id "$TASK_ID"
validate_status "$NEW_STATUS"

# Update status (NEW_STATUS is validated, so safe to use)
RESULT=$(sqlite3 "$DB_PATH" "UPDATE tasks SET status = '$NEW_STATUS' WHERE id = $TASK_ID; SELECT changes();")

if [ "$RESULT" -eq 0 ]; then
	echo "Error: Task #$TASK_ID not found"
	exit 1
else
	echo "✓ Task #$TASK_ID moved to '$NEW_STATUS'"
fi
```

### scripts/task_show.sh

```shell
#!/usr/bin/env bash
# Show details of a specific task

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=scripts/lib.sh
source "$SCRIPT_DIR/lib.sh"

check_db_exists

TASK_ID="$1"

if [ -z "$TASK_ID" ]; then
	echo "Usage: task_show.sh <task_id>"
	exit 1
fi

validate_task_id "$TASK_ID"

RESULT=$(
	sqlite3 "$DB_PATH" <<EOF
.mode line
SELECT 
    id as 'ID',
    title as 'Title',
    description as 'Description',
    tags as 'Tags',
    status as 'Status',
    created_at as 'Created',
    updated_at as 'Updated'
FROM tasks 
WHERE id = $TASK_ID;
EOF
)

if [ -z "$RESULT" ]; then
	echo "Error: Task #$TASK_ID not found"
	exit 1
fi

echo "$RESULT"
```

### scripts/task_stats.sh

```shell
#!/usr/bin/env bash
# Show task statistics

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=scripts/lib.sh
source "$SCRIPT_DIR/lib.sh"

check_db_exists

echo "=== Task Statistics ==="
echo ""

TOTAL=$(sqlite3 "$DB_PATH" "SELECT COUNT(*) FROM tasks;")

if [ "$TOTAL" -eq 0 ]; then
	echo "No tasks found."
	echo ""
	echo "Total tasks: 0"
	exit 0
fi

sqlite3 -header -column "$DB_PATH" <<EOF
SELECT 
    status as Status,
    COUNT(*) as Count
FROM tasks 
GROUP BY status
ORDER BY $STATUS_ORDER_CASE;
EOF

echo ""
echo "Total tasks: $TOTAL"
```

### scripts/task_tag.sh

```shell
#!/usr/bin/env bash
# Add or update tags for a task

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=scripts/lib.sh
source "$SCRIPT_DIR/lib.sh"

check_db_exists

TASK_ID=""
TAGS=""

while [[ $# -gt 0 ]]; do
	case $1 in
	--tags | -t)
		TAGS="$2"
		shift 2
		;;
	--help | -h)
		echo "Usage: task_tag.sh <task_id> <options>"
		echo ""
		echo "Options:"
		echo "  -t, --tags TAGS   Comma-separated tags"
		echo ""
		echo "Examples:"
		echo "  task_tag.sh 1 --tags \"urgent,work,api\""
		echo "  task_tag.sh 8 -t \"bug,frontend\""
		exit 0
		;;
	-*)
		echo "Error: Unknown option: $1"
		echo "Run with --help for usage information"
		exit 1
		;;
	*)
		if [ -z "$TASK_ID" ]; then
			TASK_ID="$1"
		elif [ -z "$TAGS" ]; then
			# Support old positional argument for backwards compatibility
			TAGS="$1"
		else
			echo "Error: Unexpected argument: $1"
			exit 1
		fi
		shift
		;;
	esac
done

if [ -z "$TASK_ID" ] || [ -z "$TAGS" ]; then
	echo "Error: Task ID and tags are required"
	echo "Run with --help for usage information"
	exit 1
fi

validate_task_id "$TASK_ID"

TAGS_ESC=$(sql_escape "$TAGS")

# Update tags
RESULT=$(sqlite3 "$DB_PATH" "UPDATE tasks SET tags = '$TAGS_ESC' WHERE id = $TASK_ID; SELECT changes();")

if [ "$RESULT" -eq 0 ]; then
	echo "Error: Task #$TASK_ID not found"
	exit 1
else
	echo "✓ Task #$TASK_ID tags updated: $TAGS"
fi
```

### scripts/task_update.sh

```shell
#!/usr/bin/env bash
# Update task fields

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=scripts/lib.sh
source "$SCRIPT_DIR/lib.sh"

check_db_exists

TASK_ID=""
FIELD=""
VALUE=""

# Parse arguments
while [[ $# -gt 0 ]]; do
	case $1 in
	--title)
		FIELD="title"
		VALUE="$2"
		shift 2
		;;
	--description | -d)
		FIELD="description"
		VALUE="$2"
		shift 2
		;;
	--tags | -t)
		FIELD="tags"
		VALUE="$2"
		shift 2
		;;
	--status | -s)
		FIELD="status"
		VALUE="$2"
		shift 2
		;;
	--help | -h)
		echo "Usage: task_update.sh <task_id> <options>"
		echo ""
		echo "Options:"
		echo "  --title TEXT           Update title"
		echo "  -d, --description TEXT Update description"
		echo "  -t, --tags TAGS        Update tags (comma-separated)"
		echo "  -s, --status STATUS    Update status (backlog, todo, in-progress, done)"
		echo ""
		echo "Examples:"
		echo "  task_update.sh 5 --title \"New title\""
		echo "  task_update.sh 5 --description \"Updated description\""
		echo "  task_update.sh 5 --tags \"urgent,bug\""
		echo "  task_update.sh 5 --status in-progress"
		exit 0
		;;
	-*)
		echo "Error: Unknown option: $1"
		echo "Run with --help for usage information"
		exit 1
		;;
	*)
		if [ -z "$TASK_ID" ]; then
			TASK_ID="$1"
		else
			echo "Error: Unexpected argument: $1"
			echo "Run with --help for usage information"
			exit 1
		fi
		shift
		;;
	esac
done

if [ -z "$TASK_ID" ] || [ -z "$FIELD" ] || [ -z "$VALUE" ]; then
	echo "Error: Task ID and at least one field to update are required"
	echo "Run with --help for usage information"
	exit 1
fi

validate_task_id "$TASK_ID"

# Validate and escape based on field type
case "$FIELD" in
title | description | tags)
	VALUE_ESC=$(sql_escape "$VALUE")
	;;
status)
	validate_status "$VALUE"
	VALUE_ESC="$VALUE" # Status is validated, safe to use
	;;
*)
	echo "Error: Invalid field '$FIELD'. Must be: title, description, tags, or status"
	exit 1
	;;
esac

# Update field
RESULT=$(sqlite3 "$DB_PATH" "UPDATE tasks SET $FIELD = '$VALUE_ESC' WHERE id = $TASK_ID; SELECT changes();")

if [ "$RESULT" -eq 0 ]; then
	echo "Error: Task #$TASK_ID not found"
	exit 1
else
	echo "✓ Task #$TASK_ID updated: $FIELD = '$VALUE'"
fi
```

