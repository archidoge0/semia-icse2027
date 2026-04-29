---
name: gtasks-cli
description: Manage Google Tasks from the command line - view, create, update, delete tasks and task lists. Use when the user asks to interact with Google Tasks, manage to-do items, create task lists, mark tasks complete, or check their Google Tasks.
license: MIT
compatibility: Requires gtasks CLI tool to be installed and authenticated
metadata:
  author: BRO3886
  version: "1.0"
allowed-tools: Bash(gtasks:*)
---

# Google Tasks CLI Skill

This skill enables you to manage Google Tasks directly from the command line using the `gtasks` CLI tool.

## Prerequisites

Before using any commands, ensure the following requirements are met:

### 1. GTasks Installation

Check if gtasks is installed on the system:

```bash
# Cross-platform check (works on macOS, Linux, Windows Git Bash)
gtasks --version 2>/dev/null || gtasks.exe --version 2>/dev/null || echo "gtasks not found"

# Or use which/where commands
# macOS/Linux:
which gtasks

# Windows (Command Prompt):
where gtasks

# Windows (PowerShell):
Get-Command gtasks
```

**If gtasks is not installed:**

1. Download the binary for your system from [GitHub Releases](https://github.com/BRO3886/gtasks/releases)
2. Install it:
   - **macOS/Linux**: Move to `/usr/local/bin` or add to PATH
   - **Windows**: Add to a folder in your PATH environment variable
3. Verify installation: `gtasks --version`

**IMPORTANT for Agents:** Always check if gtasks is installed before attempting to use it. If the command is not found, inform the user and provide installation instructions.

### 2. Environment Variables

Set up Google OAuth2 credentials as environment variables:

```bash
export GTASKS_CLIENT_ID="your-client-id.apps.googleusercontent.com"
export GTASKS_CLIENT_SECRET="your-client-secret"
```

**How to get credentials:**
1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project or select an existing one
3. Enable the Google Tasks API
4. Create OAuth2 credentials (Application type: "Web application")
5. Add authorized redirect URIs:
   - `http://localhost:8080/callback`
   - `http://localhost:8081/callback`
   - `http://localhost:8082/callback`
   - `http://localhost:9090/callback`
   - `http://localhost:9091/callback`

**For persistent setup**, add these to your shell profile (`~/.bashrc`, `~/.zshrc`, etc.):

```bash
echo 'export GTASKS_CLIENT_ID="your-client-id"' >> ~/.bashrc
echo 'export GTASKS_CLIENT_SECRET="your-client-secret"' >> ~/.bashrc
source ~/.bashrc
```

### 2. Authentication

Once environment variables are set, authenticate with Google:

```bash
gtasks login
```

This will open a browser for OAuth2 authentication. The token is stored in `~/.gtasks/token.json`.

## Core Concepts

- **Task Lists**: Containers that hold tasks (like "Work", "Personal", "Shopping")
- **Tasks**: Individual to-do items within a task list
- **Task Properties**: Title (required), notes/description (optional), due date (optional), status (pending/completed)

## Command Structure

All commands follow this pattern:
```
gtasks [command] [subcommand] [flags] [arguments]
```

## Authentication

### Login
```bash
gtasks login
```
Opens browser for Google OAuth2 authentication. Required before using any other commands.

### Logout
```bash
gtasks logout
```
Removes stored credentials from `~/.gtasks/token.json`.

## Task List Management

### View All Task Lists
```bash
gtasks tasklists view
```
Displays all task lists with numbered indices.

**Output Example:**
```
[1] My Tasks
[2] Work
[3] Personal
```

### Create a Task List
```bash
gtasks tasklists add -t "Work Projects"
gtasks tasklists add --title "Shopping List"
```
Creates a new task list with the specified title.

**Flags:**
- `-t, --title`: Task list title (required)

### Delete a Task List
```bash
gtasks tasklists rm
```
Interactive prompt to select and delete a task list.

### Update Task List Title
```bash
gtasks tasklists update -t "New Title"
```
Interactive prompt to select a task list and update its title.

**Flags:**
- `-t, --title`: New title for the task list (required)

## Task Management

All task commands can optionally specify a task list using the `-l` flag. If omitted, you'll be prompted to select one interactively.

### View Tasks

**Basic view:**
```bash
gtasks tasks view
gtasks tasks view -l "Work"
```

**Include completed tasks:**
```bash
gtasks tasks view --include-completed
gtasks tasks view -i
```

**Show only completed tasks:**
```bash
gtasks tasks view --completed
```

**Sort tasks:**
```bash
gtasks tasks view --sort=due        # Sort by due date
gtasks tasks view --sort=title      # Sort by title
gtasks tasks view --sort=position   # Sort by position (default)
```

**Output formats:**
```bash
gtasks tasks view --format=table    # Table format (default)
gtasks tasks view --format=json     # JSON output
gtasks tasks view --format=csv      # CSV output
```

**Table Output Example:**
```
Tasks in Work:
No  Title              Description         Status     Due
1   Finish report      Q4 analysis         pending    25 December 2024
2   Team meeting       Weekly sync         pending    -
3   Code review        PR #123            completed  20 December 2024
```

**JSON Output Example:**
```json
[
  {
    "number": 1,
    "title": "Finish report",
    "description": "Q4 analysis",
    "status": "pending",
    "due": "2024-12-25"
  }
]
```

### Create a Task

**Interactive mode:**
```bash
gtasks tasks add
gtasks tasks add -l "Work"
```
Prompts for title, notes, and due date.

**Flag mode:**
```bash
gtasks tasks add -t "Buy groceries"
gtasks tasks add -t "Finish report" -n "Q4 analysis" -d "2024-12-25"
gtasks tasks add -t "Call dentist" -d "tomorrow"
gtasks tasks add -t "Team meeting" -d "Dec 25"
```

**Flags:**
- `-t, --title`: Task title (required for non-interactive mode)
- `-n, --note`: Task notes/description (optional)
- `-d, --due`: Due date (optional, flexible format)

**Date Format Examples:**
The date parser supports many formats:
- `2024-12-25` (ISO format)
- `Dec 25, 2024`
- `December 25`
- `tomorrow`
- `next Friday`
- `12/25/2024`

See [dateparse examples](https://github.com/araddon/dateparse#extended-example) for all supported formats.

### Mark Task as Complete

**With task number:**
```bash
gtasks tasks done 1
gtasks tasks done 3 -l "Work"
```

**Interactive mode:**
```bash
gtasks tasks done
gtasks tasks done -l "Personal"
```
Prompts to select a task from the list.

### Delete a Task

**With task number:**
```bash
gtasks tasks rm 2
gtasks tasks rm 1 -l "Shopping"
```

**Interactive mode:**
```bash
gtasks tasks rm
gtasks tasks rm -l "Work"
```
Prompts to select a task to delete.

### View Task Details

**With task number:**
```bash
gtasks tasks info 1
gtasks tasks info 3 -l "Work"
```

**Interactive mode:**
```bash
gtasks tasks info
gtasks tasks info -l "Personal"
```

**Output Example:**
```
Task: Finish report
Status: Needs action
Due: 25 December 2024
Notes: Complete Q4 analysis and submit to manager

Links:
  - https://docs.google.com/document/d/...

View in Google Tasks: https://tasks.google.com/...
```

## Common Workflows

### Quick Task Creation
When a user says "add a task to my work list":
```bash
gtasks tasks add -l "Work" -t "Task title"
```

### Check Today's Tasks
```bash
gtasks tasks view --sort=due
```

### Complete Multiple Tasks
```bash
gtasks tasks done -l "Work"
# Interactive prompt appears, select task
gtasks tasks done -l "Work"
# Repeat as needed
```

### View All Tasks Across Lists
Run view command multiple times for each list, or first list all task lists:
```bash
gtasks tasklists view
gtasks tasks view -l "Work"
gtasks tasks view -l "Personal"
```

### Export Tasks
```bash
gtasks tasks view --format=json > tasks.json
gtasks tasks view --format=csv > tasks.csv
```

## Best Practices

1. **Always check authentication first**: If commands fail with authentication errors, run `gtasks login`

2. **Use task list flag for automation**: When scripting or when the user specifies a list name, use `-l` flag to avoid interactive prompts

3. **Leverage flexible date parsing**: The `--due` flag accepts natural language dates like "tomorrow", "next week", etc.

4. **Use appropriate output format**:
   - Table format for human-readable output
   - JSON for parsing/integration with other tools
   - CSV for spreadsheet import

5. **Task numbers are ephemeral**: Task numbers change when tasks are added, completed, or deleted. Always view the list first to get current numbers.

6. **Handle missing lists gracefully**: If a user specifies a non-existent list name, the command will error. Always verify list names first with `gtasks tasklists view`.

## Error Handling

Common errors and solutions:

- **"Failed to get service"** or **Authentication errors**:
  - First, ensure environment variables are set: `echo $GTASKS_CLIENT_ID`
  - If variables are not set, export them (see Prerequisites section)
  - Then run `gtasks login` to authenticate
- **"incorrect task-list name"**: The specified list name doesn't exist. Use `gtasks tasklists view` to see available lists
- **"Incorrect task number"**: The task number is invalid. Use `gtasks tasks view` to see current task numbers
- **"Date format incorrect"**: The date string couldn't be parsed. Use formats like "2024-12-25", "tomorrow", or "Dec 25"

## Examples

### Example 1: Create a shopping list and add items
```bash
gtasks tasklists add -t "Shopping"
gtasks tasks add -l "Shopping" -t "Milk"
gtasks tasks add -l "Shopping" -t "Bread"
gtasks tasks add -l "Shopping" -t "Eggs"
```

### Example 2: Review and complete work tasks
```bash
gtasks tasks view -l "Work" --sort=due
gtasks tasks done 1 -l "Work"
```

### Example 3: Add task with deadline
```bash
gtasks tasks add -l "Work" -t "Submit proposal" -n "Include budget and timeline" -d "next Friday"
```

### Example 4: Export completed tasks
```bash
gtasks tasks view --completed --format=json -l "Work" > completed_work.json
```

## Tips for Agents

### Before Running Any Commands

1. **Check gtasks installation first**:
   ```bash
   # Try to run gtasks version check
   gtasks --version 2>/dev/null || gtasks.exe --version 2>/dev/null
   ```
   If this fails, inform the user that gtasks is not installed and provide installation instructions from the Prerequisites section.

2. **Verify environment variables are set**:
   ```bash
   # Check if variables exist (macOS/Linux)
   [ -n "$GTASKS_CLIENT_ID" ] && echo "GTASKS_CLIENT_ID is set" || echo "GTASKS_CLIENT_ID is not set"
   [ -n "$GTASKS_CLIENT_SECRET" ] && echo "GTASKS_CLIENT_SECRET is set" || echo "GTASKS_CLIENT_SECRET is not set"

   # Windows PowerShell
   if ($env:GTASKS_CLIENT_ID) { "GTASKS_CLIENT_ID is set" } else { "GTASKS_CLIENT_ID is not set" }
   if ($env:GTASKS_CLIENT_SECRET) { "GTASKS_CLIENT_SECRET is set" } else { "GTASKS_CLIENT_SECRET is not set" }
   ```

3. **Check authentication status**:
   ```bash
   gtasks tasklists view &>/dev/null && echo "Authenticated" || echo "Not authenticated - run 'gtasks login'"
   ```

### General Tips

- When the user mentions "tasks" without specifying a tool, ask if they want to use Google Tasks
- If the user asks about their tasks, first run `gtasks tasklists view` to see available lists
- Always confirm which task list to use if not specified by the user
- When creating tasks with dates, prefer explicit date formats (YYYY-MM-DD) over relative terms for clarity
- Remember that task numbers are 1-indexed and change after modifications
- If a command requires interaction but you're running non-interactively, use flags to provide all required information

## [Additional Markdown]

### references/ADVANCED.md

# Advanced Usage and Integration

This reference covers advanced usage patterns, scripting, and integration scenarios for gtasks CLI.

## Scripting and Automation

### Batch Task Creation from File

Create multiple tasks from a text file:

```bash
# tasks.txt format:
# Task title | Notes | Due date

while IFS='|' read -r title notes due; do
  gtasks tasks add -l "Work" -t "$title" -n "$notes" -d "$due"
done < tasks.txt
```

### Task Completion Script

Mark all tasks containing a keyword as complete:

```bash
#!/bin/bash
KEYWORD="meeting"
LIST="Work"

# Get tasks as JSON
TASKS=$(gtasks tasks view -l "$LIST" --format=json)

# Find matching task numbers and mark complete
echo "$TASKS" | jq -r ".[] | select(.title | contains(\"$KEYWORD\")) | .number" | while read num; do
  gtasks tasks done "$num" -l "$LIST"
done
```

## Output Parsing

### JSON Processing with jq

Extract specific information:

```bash
# Get all overdue tasks
gtasks tasks view --format=json -l "Work" | jq '[.[] | select(.due != "" and .status == "pending") | select(.due < (now | strftime("%Y-%m-%d")))]'

# Count pending vs completed
gtasks tasks view -i --format=json -l "Work" | jq 'group_by(.status) | map({status: .[0].status, count: length})'

# Get tasks due this week
gtasks tasks view --format=json -l "Work" --sort=due | jq '[.[] | select(.due != "") | select(.due <= (now + 604800 | strftime("%Y-%m-%d")))]'
```

### CSV Processing

Import to spreadsheet tools:

```bash
# Export all lists to separate CSV files
for list in $(gtasks tasklists view | grep -oP '\[\d+\] \K.*'); do
  filename="${list// /_}.csv"
  gtasks tasks view -l "$list" --format=csv > "$filename"
done
```

## Integration Patterns

### Calendar Integration

Create calendar events for tasks with due dates:

```bash
# Pseudocode - integrate with calendar tool
gtasks tasks view --format=json -l "Work" | jq -r '.[] | select(.due != "") | "\(.title),\(.due),\(.description)"' | while IFS=',' read -r title date desc; do
  # Add to calendar using your calendar CLI tool
  # cal add "$title" "$date" --description "$desc"
done
```

### Notification System

Set up notifications for tasks due soon:

```bash
#!/bin/bash
# Add to crontab: 0 9 * * * /path/to/task-reminder.sh

TOMORROW=$(date -d '+1 day' +%Y-%m-%d)

gtasks tasks view --format=json -l "Work" | jq -r ".[] | select(.due == \"$TOMORROW\") | .title" | while read task; do
  # Send notification
  notify-send "Task Due Tomorrow" "$task"
done
```

### Sync with Other Task Managers

Export and import pattern:

```bash
# Export from gtasks
gtasks tasks view --format=json -l "Work" > gtasks_export.json

# Transform data (example for generic task manager)
jq '[.[] | {
  title: .title,
  description: .description,
  due_date: .due,
  completed: (.status == "completed")
}]' gtasks_export.json > transformed.json
```

## Performance Optimization

### Caching Task Lists

For scripts that run frequently, cache task list names:

```bash
# Cache task lists for 1 hour
CACHE_FILE="/tmp/gtasks_lists_cache"
CACHE_DURATION=3600

if [ ! -f "$CACHE_FILE" ] || [ $(( $(date +%s) - $(stat -f %m "$CACHE_FILE") )) -gt $CACHE_DURATION ]; then
  gtasks tasklists view > "$CACHE_FILE"
fi

cat "$CACHE_FILE"
```

### Parallel Operations

Process multiple lists concurrently:

```bash
#!/bin/bash
# Process each list in parallel
gtasks tasklists view | grep -oP '\[\d+\] \K.*' | xargs -P 4 -I {} bash -c 'gtasks tasks view -l "{}" --format=json > "$(echo {} | tr " " "_").json"'
```

## API Rate Limiting

Google Tasks API has rate limits. For bulk operations:

1. **Add delays between requests:**
```bash
for task in task1 task2 task3; do
  gtasks tasks add -l "Work" -t "$task"
  sleep 1  # 1 second delay
done
```

2. **Batch operations where possible:**
```bash
# Instead of multiple view commands, store the result
TASKS=$(gtasks tasks view -l "Work" --format=json)
# Then process locally using jq
```

## Error Handling in Scripts

Robust error handling:

```bash
#!/bin/bash
set -e  # Exit on error

# Check if authenticated
if ! gtasks tasklists view &> /dev/null; then
  echo "Error: Not authenticated. Run 'gtasks login'" >&2
  exit 1
fi

# Check if task list exists
if ! gtasks tasks view -l "Work" &> /dev/null; then
  echo "Error: Task list 'Work' not found" >&2
  exit 1
fi

# Proceed with operations
gtasks tasks add -l "Work" -t "New Task" || {
  echo "Error: Failed to create task" >&2
  exit 1
}
```

## Cross-Platform Considerations

### Date Commands

Different platforms have different `date` command syntax:

```bash
# Linux
TOMORROW=$(date -d '+1 day' +%Y-%m-%d)

# macOS
TOMORROW=$(date -v+1d +%Y-%m-%d)

# Cross-platform using gtasks native date parsing
gtasks tasks add -l "Work" -t "Task" -d "tomorrow"  # Works everywhere
```

### File Paths

Use HOME instead of ~ in scripts:

```bash
# Good
TOKEN_FILE="$HOME/.gtasks/token.json"

# Avoid
TOKEN_FILE="~/.gtasks/token.json"  # May not expand in all contexts
```

## Debugging

Enable verbose output for troubleshooting:

```bash
# Check if token file exists
ls -la ~/.gtasks/token.json

# Verify token is valid (login again if expired)
gtasks login

# Test API connectivity
gtasks tasklists view

# Check command output
gtasks tasks view -l "Work" --format=json | jq '.'
```

## Security Considerations

1. **Protect token file:**
```bash
chmod 600 ~/.gtasks/token.json
```

2. **Don't commit tokens to version control:**
```bash
echo ".gtasks/" >> .gitignore
```

3. **Use environment variables for sensitive data:**
```bash
# If scripting login automation (not recommended)
export GTASKS_CLIENT_ID="..."
export GTASKS_CLIENT_SECRET="..."
```

4. **Regularly rotate credentials:**
```bash
gtasks logout
gtasks login
```

## Monitoring and Logging

Add logging to automation scripts:

```bash
#!/bin/bash
LOG_FILE="$HOME/.gtasks/automation.log"

log() {
  echo "[$(date '+%Y-%m-%d %H:%M:%S')] $*" | tee -a "$LOG_FILE"
}

log "Starting task sync"
gtasks tasks view -l "Work" > /dev/null && log "Success" || log "Failed"
```

## Testing

Test script template:

```bash
#!/bin/bash
# test_gtasks.sh

test_auth() {
  gtasks tasklists view &> /dev/null
  if [ $? -eq 0 ]; then
    echo "✓ Authentication working"
    return 0
  else
    echo "✗ Authentication failed"
    return 1
  fi
}

test_list_creation() {
  TEST_LIST="Test_$(date +%s)"
  gtasks tasklists add -t "$TEST_LIST"

  if gtasks tasks view -l "$TEST_LIST" &> /dev/null; then
    echo "✓ List creation working"
    gtasks tasklists rm <<< "1"  # Cleanup
    return 0
  else
    echo "✗ List creation failed"
    return 1
  fi
}

# Run tests
test_auth
test_list_creation
```

### references/QUICK-REFERENCE.md

# Quick Reference Card

Fast lookup for common gtasks commands. For detailed explanations, see the main SKILL.md file.

## System Checks (Run First!)

```bash
# Check if gtasks is installed (cross-platform)
gtasks --version 2>/dev/null || gtasks.exe --version 2>/dev/null

# macOS/Linux: which command
which gtasks

# Windows: where command
where gtasks

# Check environment variables (macOS/Linux)
echo $GTASKS_CLIENT_ID
echo $GTASKS_CLIENT_SECRET

# Check environment variables (Windows PowerShell)
echo $env:GTASKS_CLIENT_ID
echo $env:GTASKS_CLIENT_SECRET

# Check authentication status
gtasks tasklists view &>/dev/null && echo "✓ Authenticated" || echo "✗ Not authenticated"
```

## Authentication

```bash
gtasks login                    # Authenticate with Google
gtasks logout                   # Remove credentials
```

## Task Lists

```bash
gtasks tasklists view                    # List all task lists
gtasks tasklists add -t "List Name"      # Create task list
gtasks tasklists rm                      # Delete task list (interactive)
gtasks tasklists update -t "New Name"    # Rename task list (interactive)
```

## View Tasks

```bash
gtasks tasks view                        # View tasks (interactive list selection)
gtasks tasks view -l "Work"              # View tasks in specific list
gtasks tasks view -i                     # Include completed tasks
gtasks tasks view --completed            # Show only completed tasks
gtasks tasks view --sort=due             # Sort by due date
gtasks tasks view --sort=title           # Sort by title
gtasks tasks view --format=json          # JSON output
gtasks tasks view --format=csv           # CSV output
```

## Create Tasks

```bash
gtasks tasks add                                          # Interactive mode
gtasks tasks add -t "Title"                               # With title only
gtasks tasks add -t "Title" -n "Notes"                    # With notes
gtasks tasks add -t "Title" -d "2024-12-25"              # With due date
gtasks tasks add -t "Title" -n "Notes" -d "tomorrow"     # All fields
gtasks tasks add -l "Work" -t "Title"                    # Specify list
```

## Complete Tasks

```bash
gtasks tasks done                   # Interactive selection
gtasks tasks done 1                 # Complete task #1
gtasks tasks done 3 -l "Work"       # Complete task #3 in Work list
```

## Delete Tasks

```bash
gtasks tasks rm                     # Interactive selection
gtasks tasks rm 2                   # Delete task #2
gtasks tasks rm 1 -l "Personal"     # Delete task #1 in Personal list
```

## Task Details

```bash
gtasks tasks info                   # Interactive selection
gtasks tasks info 1                 # Show details for task #1
gtasks tasks info 2 -l "Work"       # Show details for task #2 in Work list
```

## Date Format Examples

All these work with the `-d` flag:

```
2024-12-25          # ISO format
Dec 25, 2024        # Month day, year
December 25         # Month day (current year)
12/25/2024          # US format
tomorrow            # Relative day
next Friday         # Relative named day
in 3 days           # Relative duration
```

## Common Workflows

### Add task with deadline
```bash
gtasks tasks add -l "Work" -t "Submit proposal" -d "next Friday"
```

### Check today's tasks
```bash
gtasks tasks view -l "Work" --sort=due
```

### Complete multiple tasks
```bash
gtasks tasks done -l "Work"    # Select first task
gtasks tasks done -l "Work"    # Select next task
```

### Export tasks
```bash
gtasks tasks view --format=json > tasks.json
gtasks tasks view --format=csv > tasks.csv
```

### Create shopping list
```bash
gtasks tasklists add -t "Shopping"
gtasks tasks add -l "Shopping" -t "Milk"
gtasks tasks add -l "Shopping" -t "Bread"
gtasks tasks add -l "Shopping" -t "Eggs"
```

## Flags Reference

### Global Flags

| Flag | Shorthand | Description |
|------|-----------|-------------|
| `--tasklist` | `-l` | Specify task list by name |

### View Tasks Flags

| Flag | Shorthand | Description |
|------|-----------|-------------|
| `--include-completed` | `-i` | Include completed tasks |
| `--completed` | | Show only completed tasks |
| `--sort` | | Sort by: due, title, position |
| `--format` | | Output format: table, json, csv |

### Add Task Flags

| Flag | Shorthand | Description |
|------|-----------|-------------|
| `--title` | `-t` | Task title (required in flag mode) |
| `--note` | `-n` | Task notes/description |
| `--due` | `-d` | Due date (flexible format) |

### Add Task List Flags

| Flag | Shorthand | Description |
|------|-----------|-------------|
| `--title` | `-t` | Task list title (required) |

## Output Formats

### Table (Default)
```
No  Title              Description         Status     Due
1   Finish report      Q4 analysis         pending    25 December 2024
2   Team meeting       Weekly sync         pending    -
```

### JSON
```json
[
  {
    "number": 1,
    "title": "Finish report",
    "description": "Q4 analysis",
    "status": "pending",
    "due": "2024-12-25"
  }
]
```

### CSV
```
No,Title,Description,Status,Due
1,Finish report,Q4 analysis,pending,25 December 2024
2,Team meeting,Weekly sync,pending,-
```

## Task Numbering

- Tasks are numbered starting from 1
- Task numbers are shown in view/list output
- Task numbers can change when tasks are added/deleted/sorted
- Always view the list first to get current numbers

## Status Values

- `pending` - Task needs action (not completed)
- `completed` - Task is marked as done

## Error Messages

| Error | Cause | Solution |
|-------|-------|----------|
| "command not found: gtasks" | GTasks not installed | Download from [releases](https://github.com/BRO3886/gtasks/releases) and add to PATH |
| "Failed to get service" | Not authenticated or missing env vars | Check env vars, then run `gtasks login` |
| Missing GTASKS_CLIENT_ID/SECRET | Environment variables not set | Export GTASKS_CLIENT_ID and GTASKS_CLIENT_SECRET |
| "incorrect task-list name" | List doesn't exist | Check with `gtasks tasklists view` |
| "Incorrect task number" | Invalid task number | Run `gtasks tasks view` to see valid numbers |
| "Date format incorrect" | Unparseable date | Use format like "2024-12-25" or "tomorrow" |

## Tips

1. **Task numbers change** - Always view list before using numbers
2. **Use -l flag** - Avoid interactive prompts in scripts
3. **Flexible dates** - Natural language works: "tomorrow", "next week"
4. **JSON for parsing** - Use `--format=json` when processing with jq
5. **Include completed** - Use `-i` to see full task history

## Getting Help

```bash
gtasks --help                  # General help
gtasks tasks --help            # Tasks command help
gtasks tasklists --help        # Task lists command help
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "bro3886",
  "slug": "gtasks-cli",
  "displayName": "gtasks-cli",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770273967553,
    "commit": "https://github.com/clawdbot/skills/commit/3c3aff298492444b6f606a15e8de6d90ddf21da5"
  },
  "history": []
}
```

