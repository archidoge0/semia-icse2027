---
name: clickup
description: Interact with ClickUp project management platform via REST API. Use when working with tasks, spaces, lists, assignees, or any ClickUp workflow automation. Handles pagination, subtasks, and common query patterns. Use for task management, reporting, automation, or any ClickUp-related queries.
---

# ClickUp Skill

Interact with ClickUp's REST API for task management, reporting, and workflow automation.

## Configuration

Before using this skill, ensure the following are configured in `TOOLS.md`:

- **API Token:** `CLICKUP_API_KEY`
- **Team/Workspace ID:** `CLICKUP_TEAM_ID`
- **Space IDs** (optional, for filtering)
- **List IDs** (optional, for creating tasks)

## Quick Start

### Using the Helper Script

The fastest way to query ClickUp:

```bash
# Set environment variables
export CLICKUP_API_KEY="pk_..."
export CLICKUP_TEAM_ID="90161392624"

# Get all open tasks
./scripts/clickup-query.sh tasks

# Get task counts (parent vs subtasks)
./scripts/clickup-query.sh task-count

# Get assignee breakdown
./scripts/clickup-query.sh assignees

# Get specific task
./scripts/clickup-query.sh task <task-id>
```

### Direct API Calls

For custom queries or operations not covered by the helper script:

```bash
# Get all open tasks (with subtasks and pagination)
curl "https://api.clickup.com/api/v2/team/{team_id}/task?include_closed=false&subtasks=true" \
  -H "Authorization: {api_key}"
```

## Critical Rules

### 1. ALWAYS Include Subtasks

**Never** query tasks without `subtasks=true`:

```bash
# ✅ CORRECT
?subtasks=true

# ❌ WRONG
(no subtasks parameter)
```

**Why:** Without this parameter, you miss potentially 70%+ of actual tasks. Parent tasks are just containers; real work happens in subtasks.

### 2. Handle Pagination

ClickUp API returns max 100 tasks per page. **Always** loop until `last_page: true`:

```bash
page=0
while true; do
    result=$(curl -s "...&page=$page" -H "Authorization: $CLICKUP_API_KEY")
    
    # Process tasks
    echo "$result" | jq '.tasks[]'
    
    # Check if done
    is_last=$(echo "$result" | jq -r '.last_page')
    [ "$is_last" = "true" ] && break
    
    ((page++))
done
```

**Why:** Workspaces with 300+ tasks need 3-4 pages. Missing pages = incomplete data.

### 3. Distinguish Parent Tasks vs Subtasks

```bash
# Parent tasks have parent=null
jq '.tasks[] | select(.parent == null)'

# Subtasks have parent != null
jq '.tasks[] | select(.parent != null)'
```

## Common Operations

### Get Task Counts

```bash
# Using helper script (recommended)
./scripts/clickup-query.sh task-count

# Direct API with jq
curl -s "https://api.clickup.com/api/v2/team/{team_id}/task?subtasks=true" \
  -H "Authorization: {api_key}" | \
jq '{
    total: (.tasks | length),
    parents: ([.tasks[] | select(.parent == null)] | length),
    subtasks: ([.tasks[] | select(.parent != null)] | length)
}'
```

### Get Assignee Breakdown

```bash
# Using helper script (recommended)
./scripts/clickup-query.sh assignees

# Direct API
curl -s "https://api.clickup.com/api/v2/team/{team_id}/task?subtasks=true" \
  -H "Authorization: {api_key}" | \
jq -r '.tasks[] | 
    if .assignees and (.assignees | length) > 0 
    then .assignees[0].username 
    else "Unassigned" 
    end' | sort | uniq -c | sort -rn
```

### Create a Task

```bash
curl "https://api.clickup.com/api/v2/list/{list_id}/task" \
  -X POST \
  -H "Authorization: {api_key}" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Task Name",
    "description": "Description here",
    "assignees": [user_id],
    "status": "to do",
    "priority": 3
  }'
```

### Update a Task

```bash
curl "https://api.clickup.com/api/v2/task/{task_id}" \
  -X PUT \
  -H "Authorization: {api_key}" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Updated Name",
    "status": "in progress",
    "priority": 2
  }'
```

### Get Specific Task

```bash
# Using helper script
./scripts/clickup-query.sh task {task_id}

# Direct API
curl "https://api.clickup.com/api/v2/task/{task_id}" \
  -H "Authorization: {api_key}"
```

## Advanced Queries

### Filter by Space

```bash
curl "https://api.clickup.com/api/v2/team/{team_id}/task?space_ids[]={space_id}&subtasks=true" \
  -H "Authorization: {api_key}"
```

### Filter by List

```bash
curl "https://api.clickup.com/api/v2/list/{list_id}/task?subtasks=true" \
  -H "Authorization: {api_key}"
```

### Include Closed Tasks

```bash
curl "https://api.clickup.com/api/v2/team/{team_id}/task?include_closed=true&subtasks=true" \
  -H "Authorization: {api_key}"
```

## Reference Documentation

For detailed API documentation, query patterns, and troubleshooting:

**Read:** `references/api-guide.md`

Covers:
- Full API endpoint reference
- Response structure details
- Common gotchas and solutions
- Rate limits and best practices
- Task object schema

## Workflow Patterns

### Daily Standup Report

```bash
# Get all open tasks grouped by assignee
./scripts/clickup-query.sh assignees

# Get specific team member's tasks (use user ID, not username!)
curl "https://api.clickup.com/api/v2/team/{team_id}/task?subtasks=true&assignees[]={user_id}" \
  -H "Authorization: {api_key}"
```

### Task Audit

```bash
# Count tasks by status
./scripts/clickup-query.sh tasks | \
  jq -r '.tasks[].status.status' | sort | uniq -c | sort -rn

# Find unassigned tasks
./scripts/clickup-query.sh tasks | \
  jq '.tasks[] | select(.assignees | length == 0)'
```

### Priority Analysis

```bash
# Count by priority
./scripts/clickup-query.sh tasks | \
  jq -r '.tasks[] | .priority.priority // "none"' | sort | uniq -c | sort -rn
```

## Tips

- **Helper script first:** Use `scripts/clickup-query.sh` for common operations
- **Direct API for custom:** Use curl when you need specific filters or updates
- **Always read api-guide.md:** Contains full endpoint reference and troubleshooting
- **Check TOOLS.md:** For workspace-specific IDs and configuration
- **Test with small queries:** When unsure, test with `| head -n 5` first
- **Filter by user ID:** Use `assignees[]={user_id}` parameter, not jq username matching

## Troubleshooting

- **Missing tasks?** → Add `subtasks=true`
- **Only 100 tasks returned?** → Implement pagination loop
- **401 Unauthorized?** → Check `CLICKUP_API_KEY` is set correctly
- **Rate limit error?** → Wait 1 minute (100 requests/min limit)
- **Empty assignees array?** → Task is unassigned (not an error)
- **Assignee filter returns fewer tasks than expected?** → Use user ID in `assignees[]` param, not jq text matching

## [Additional Markdown]

### references/api-guide.md

# ClickUp API Reference

## Critical Best Practices

### ALWAYS Include Subtasks

**Rule:** ALWAYS add `subtasks=true` to task queries

```bash
# ✅ CORRECT
curl "https://api.clickup.com/api/v2/team/{team_id}/task?subtasks=true" \
  -H "Authorization: {api_key}"

# ❌ WRONG - Missing subtasks parameter
curl "https://api.clickup.com/api/v2/team/{team_id}/task" \
  -H "Authorization: {api_key}"
```

**Why:** Without `subtasks=true`, you only get parent tasks, missing potentially 70%+ of actual work items.

### Handle Pagination

**Rule:** ClickUp API returns max 100 tasks per page - loop until `last_page: true`

```bash
page=0
while true; do
    result=$(curl -s "https://api.clickup.com/api/v2/team/{team_id}/task?subtasks=true&page=$page" \
        -H "Authorization: {api_key}")
    
    # Process tasks...
    echo "$result" | jq '.tasks[]'
    
    # Check if last page
    is_last=$(echo "$result" | jq -r '.last_page')
    if [ "$is_last" = "true" ]; then
        break
    fi
    
    ((page++))
done
```

**Why:** Large workspaces can have 300+ tasks. One page only shows first 100.

### Parent vs Subtask Detection

```bash
# Get parent tasks only
jq '.tasks[] | select(.parent == null)'

# Get subtasks only
jq '.tasks[] | select(.parent != null)'

# Count breakdown
jq '{
    total: (.tasks | length),
    parents: ([.tasks[] | select(.parent == null)] | length),
    subtasks: ([.tasks[] | select(.parent != null)] | length)
}'
```

## Common Query Patterns

### Get All Open Tasks

```bash
curl "https://api.clickup.com/api/v2/team/{team_id}/task?include_closed=false&subtasks=true" \
  -H "Authorization: {api_key}"
```

### Get Task Count by Assignee

```bash
curl -s "https://api.clickup.com/api/v2/team/{team_id}/task?include_closed=false&subtasks=true" \
  -H "Authorization: {api_key}" | \
jq -r '.tasks[] | 
    if .assignees and (.assignees | length) > 0 
    then .assignees[0].username 
    else "Unassigned" 
    end' | sort | uniq -c | sort -rn
```

### Get Specific Task Details

```bash
curl "https://api.clickup.com/api/v2/task/{task_id}" \
  -H "Authorization: {api_key}"
```

### List Spaces

```bash
curl "https://api.clickup.com/api/v2/team/{team_id}/space" \
  -H "Authorization: {api_key}" | jq '.spaces'
```

### List Lists in a Space

```bash
curl "https://api.clickup.com/api/v2/space/{space_id}/list" \
  -H "Authorization: {api_key}" | jq '.lists'
```

### Create a Task

```bash
curl "https://api.clickup.com/api/v2/list/{list_id}/task" \
  -X POST \
  -H "Authorization: {api_key}" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Task Name",
    "description": "Task description",
    "assignees": [user_id],
    "status": "to do",
    "priority": 3
  }'
```

### Update a Task

```bash
curl "https://api.clickup.com/api/v2/task/{task_id}" \
  -X PUT \
  -H "Authorization: {api_key}" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Updated Name",
    "status": "in progress"
  }'
```

## API Endpoints Quick Reference

| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/team/{team_id}/task` | GET | Get all tasks (with pagination) |
| `/task/{task_id}` | GET | Get specific task |
| `/task/{task_id}` | PUT | Update task |
| `/task/{task_id}` | DELETE | Delete task |
| `/list/{list_id}/task` | POST | Create task |
| `/team/{team_id}/space` | GET | List spaces |
| `/space/{space_id}/list` | GET | List lists |
| `/list/{list_id}` | GET | Get list details |

## Response Structure

### Task Object

```json
{
  "id": "task_id",
  "name": "Task name",
  "description": "Task description",
  "status": {
    "status": "to do",
    "color": "#d3d3d3"
  },
  "assignees": [
    {
      "id": 123,
      "username": "user@example.com",
      "email": "user@example.com"
    }
  ],
  "parent": "parent_task_id",  // null if parent task
  "priority": {
    "priority": "urgent",
    "color": "#f50000"
  },
  "due_date": "1609459200000",  // Unix timestamp in ms
  "list": {
    "id": "list_id",
    "name": "List Name"
  },
  "url": "https://app.clickup.com/t/task_id"
}
```

## Common Gotchas

1. **Pagination:** Don't forget to loop through all pages
2. **Subtasks:** Always include `subtasks=true` for accurate counts
3. **Timestamps:** ClickUp uses Unix timestamps in milliseconds (not seconds)
4. **Parent field:** `null` means it's a parent task, not empty string
5. **Rate limits:** 100 requests per minute per API token

## Helper Script

Use `scripts/clickup-query.sh` for common operations:

```bash
# Set environment variables first
export CLICKUP_API_KEY="pk_..."
export CLICKUP_TEAM_ID="90161392624"

# Get all tasks
./scripts/clickup-query.sh tasks

# Count tasks
./scripts/clickup-query.sh task-count

# Get assignee breakdown
./scripts/clickup-query.sh assignees

# Get specific task
./scripts/clickup-query.sh task 901612795398
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "shubhs0707",
  "slug": "clickup",
  "displayName": "ClickUp",
  "latest": {
    "version": "1.2.0",
    "publishedAt": 1769841388807,
    "commit": "https://github.com/clawdbot/skills/commit/334b62bace9f2c7f2fd3b77593cdb41e2f2beccd"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1769716227716,
      "commit": "https://github.com/clawdbot/skills/commit/2bf7ee58db45ebcdd836e8a5c764adce79656fb5"
    }
  ]
}
```

### scripts/clickup-query.sh

```shell
#!/bin/bash
# ClickUp API Query Helper
# Handles pagination, subtasks, and common query patterns

set -euo pipefail

# Check for required environment variables
if [ -z "${CLICKUP_API_KEY:-}" ]; then
    echo "Error: CLICKUP_API_KEY not set" >&2
    exit 1
fi

if [ -z "${CLICKUP_TEAM_ID:-}" ]; then
    echo "Error: CLICKUP_TEAM_ID not set" >&2
    exit 1
fi

# Usage function
usage() {
    cat << EOF
Usage: $0 <command> [options]

Commands:
  tasks              Get all open tasks (with pagination)
  task-count         Count open tasks (parent vs subtasks)
  assignees          List task count by assignee
  task <task-id>     Get specific task details
  spaces             List all spaces
  lists              List all lists in a space
  
Options:
  --include-closed   Include closed tasks
  --space <id>       Filter by space ID
  --list <id>        Filter by list ID
  
Examples:
  $0 tasks
  $0 task-count
  $0 assignees
  $0 task 901612795398
  $0 tasks --space 90165825353

Environment variables required:
  CLICKUP_API_KEY    Your ClickUp API token
  CLICKUP_TEAM_ID    Your team/workspace ID
EOF
    exit 1
}

# API call helper
clickup_api() {
    local endpoint="$1"
    curl -s "https://api.clickup.com/api/v2${endpoint}" \
        -H "Authorization: ${CLICKUP_API_KEY}"
}

# Get all tasks with pagination
get_all_tasks() {
    local include_closed="${1:-false}"
    local all_tasks="[]"
    local page=0
    local last_page="false"
    
    while [ "$last_page" = "false" ]; do
        local result=$(clickup_api "/team/${CLICKUP_TEAM_ID}/task?include_closed=${include_closed}&subtasks=true&page=${page}")
        
        # Merge tasks
        all_tasks=$(echo "$all_tasks $result" | jq -s '.[0] + .[1].tasks')
        
        # Check if last page
        last_page=$(echo "$result" | jq -r '.last_page')
        
        if [ "$last_page" = "true" ]; then
            break
        fi
        
        ((page++))
    done
    
    echo "{\"tasks\": $all_tasks, \"total\": $(echo "$all_tasks" | jq 'length')}"
}

# Count tasks by type
task_count() {
    local tasks=$(get_all_tasks false)
    
    echo "$tasks" | jq '{
        total: .total,
        parent_tasks: ([.tasks[] | select(.parent == null)] | length),
        subtasks: ([.tasks[] | select(.parent != null)] | length)
    }'
}

# Get assignee breakdown
assignee_breakdown() {
    local tasks=$(get_all_tasks false)
    
    echo "$tasks" | jq -r '.tasks[] | 
        if .assignees and (.assignees | length) > 0 
        then .assignees[0].username 
        else "Unassigned" 
        end' | sort | uniq -c | sort -rn | \
        awk '{printf "{\"assignee\": \"%s\", \"count\": %d}\n", substr($0, index($0,$2)), $1}'
}

# Get specific task
get_task() {
    local task_id="$1"
    clickup_api "/task/${task_id}"
}

# List spaces
list_spaces() {
    clickup_api "/team/${CLICKUP_TEAM_ID}/space" | jq '.spaces'
}

# List lists in a space
list_lists() {
    local space_id="$1"
    clickup_api "/space/${space_id}/list" | jq '.lists'
}

# Main command routing
case "${1:-}" in
    tasks)
        shift
        include_closed="false"
        if [ "${1:-}" = "--include-closed" ]; then
            include_closed="true"
        fi
        get_all_tasks "$include_closed"
        ;;
    task-count)
        task_count
        ;;
    assignees)
        assignee_breakdown
        ;;
    task)
        if [ -z "${2:-}" ]; then
            echo "Error: task ID required" >&2
            usage
        fi
        get_task "$2"
        ;;
    spaces)
        list_spaces
        ;;
    lists)
        if [ -z "${2:-}" ]; then
            echo "Error: space ID required" >&2
            usage
        fi
        list_lists "$2"
        ;;
    *)
        usage
        ;;
esac
```

