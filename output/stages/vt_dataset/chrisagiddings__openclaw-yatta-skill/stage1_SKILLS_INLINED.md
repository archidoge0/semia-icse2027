---
name: yatta
description: Personal productivity system for task and capacity management. Create and organize tasks with rich attributes (priority, effort, complexity, tags), track time and streaks, manage capacity across projects and contexts, view Eisenhower Matrix prioritization, sync calendar subscriptions, handle delegation and follow-ups, and get AI-powered insights. Supports batch operations, multi-project workflows, and real-time capacity planning to prevent overcommitment.
homepage: https://github.com/chrisagiddings/openclaw-yatta-skill
metadata: {"openclaw":{"emoji":"✅","requires":{"env":["YATTA_API_KEY","YATTA_API_URL"],"bins":["curl","jq"]},"primaryEnv":"YATTA_API_KEY","disable-model-invocation":true,"capabilities":["task-management","project-management","context-management","comment-management","calendar-management","destructive-operations"],"credentials":{"type":"env","variables":[{"name":"YATTA_API_KEY","description":"Yatta! API key (yatta_...)","required":true},{"name":"YATTA_API_URL","description":"Yatta! API base URL","required":false,"default":"https://zunahvofybvxpptjkwxk.supabase.co/functions/v1"}]}}}
---

# Yatta! Skill

Interact with Yatta! task management system via API. Requires an API key from your Yatta! account.

## ⚠️ Security Warning

**This skill can perform DESTRUCTIVE operations on your Yatta! account:**

- **Task Management:** Create, update, archive, and batch-modify tasks
- **Project Management:** Create, update, and archive projects
- **Context Management:** Create contexts and assign them to tasks
- **Comment Management:** Add, update, and delete task comments
- **Calendar Management:** Create, sync, and modify calendar subscriptions
- **Follow-Up Management:** Update delegation schedules and mark complete
- **Capacity Management:** Trigger capacity computations

**Operation Types:**

**Read-Only Operations** (✅ Safe):
- List tasks, projects, contexts, comments
- Get analytics, insights, streaks
- View capacity and calendar data
- Get Eisenhower Matrix view
- All GET requests

**Destructive Operations** (⚠️ Modify or delete data):
- Create/update/archive tasks (POST, PUT, DELETE)
- Batch update tasks
- Create/update projects
- Create/assign contexts
- Add/update/delete comments
- Add/sync calendar subscriptions
- Update follow-up schedules
- All POST, PUT, DELETE requests

**Best Practices:**
1. **Review commands before running** - Check what the API call will do
2. **No undo for deletions** - Archived tasks can be recovered, but some operations are permanent
3. **Test on non-critical data first** - Create test tasks/projects to verify behavior
4. **Batch operations affect multiple items** - Be extra careful with batch updates
5. **Real-time sync** - Changes appear in Yatta! UI immediately

For detailed API operation documentation, see [API-REFERENCE.md](API-REFERENCE.md).

## Setup

### ⚠️ API Key Security

**Your Yatta! API key provides FULL access to your account:**
- Can create, read, update, and delete ALL tasks, projects, contexts
- Can modify calendar subscriptions and follow-up schedules
- Can archive data and trigger computations
- **No read-only scopes available** - keys have full permissions

**Security Best Practices:**
- Store keys in a secure password manager (1Password CLI recommended)
- Use environment variables, never hardcode keys in scripts
- Rotate keys regularly (every 90 days recommended)
- Create separate keys for different integrations
- Revoke unused keys immediately
- **Never commit keys to version control**

### 1. Get Your API Key

1. Log into Yatta! app
2. Go to Settings → API Keys
3. Create new key (e.g., "OpenClaw Integration")
4. Copy the `yatta_...` key
5. Store it securely

### 2. Configure the Skill

**Option A: Environment Variables (Recommended)**
```bash
# Add to your shell profile (~/.zshrc, ~/.bashrc)
export YATTA_API_KEY="yatta_your_key_here"
export YATTA_API_URL="https://zunahvofybvxpptjkwxk.supabase.co/functions/v1"  # Default
```

**Option B: 1Password CLI (Most Secure)**
```bash
# Store key in 1Password
op item create --category=API_CREDENTIAL \
  --title="Yatta API Key" \
  api_key[password]="yatta_your_key_here"

# Use in commands
export YATTA_API_KEY=$(op read "op://Private/Yatta API Key/api_key")
```

**Note:** Currently using direct Supabase URL. Clean branded URLs (yattadone.com/api) coming soon.

### 3. Test Connection
   ```bash
   curl -s "$YATTA_API_URL/tasks" \
     -H "Authorization: Bearer $YATTA_API_KEY" \
     | jq '.[:3]'  # Show first 3 tasks
   ```

## Tasks API

### List Tasks

**All tasks:**
```bash
curl -s "$YATTA_API_URL/tasks" \
  -H "Authorization: Bearer $YATTA_API_KEY" \
  | jq '.'
```

**Filter by status:**
```bash
# TODO tasks only
curl -s "$YATTA_API_URL/tasks?status=todo" \
  -H "Authorization: Bearer $YATTA_API_KEY" \
  | jq '.'

# Doing (active) tasks
curl -s "$YATTA_API_URL/tasks?status=doing" \
  -H "Authorization: Bearer $YATTA_API_KEY" \
  | jq '.'

# Completed tasks
curl -s "$YATTA_API_URL/tasks?status=done" \
  -H "Authorization: Bearer $YATTA_API_KEY" \
  | jq '.'
```

**Filter by priority:**
```bash
# High priority tasks
curl -s "$YATTA_API_URL/tasks?priority=high" \
  -H "Authorization: Bearer $YATTA_API_KEY" \
  | jq '.[] | {title, due_date, priority}'
```

**Filter by project:**
```bash
# Get project ID first
PROJECT_ID=$(curl -s "$YATTA_API_URL/projects" \
  -H "Authorization: Bearer $YATTA_API_KEY" \
  | jq -r '.[] | select(.name=="Website Redesign") | .id')

# Get tasks for that project
curl -s "$YATTA_API_URL/tasks?project_id=$PROJECT_ID" \
  -H "Authorization: Bearer $YATTA_API_KEY" \
  | jq '.'
```

**Filter by matrix state:**
```bash
# Delegated tasks
curl -s "$YATTA_API_URL/tasks?matrix_state=delegated" \
  -H "Authorization: Bearer $YATTA_API_KEY" \
  | jq '.[] | {title, delegated_to, follow_up_date}'

# Waiting tasks
curl -s "$YATTA_API_URL/tasks?matrix_state=waiting" \
  -H "Authorization: Bearer $YATTA_API_KEY" \
  | jq '.'
```

**Date range queries:**
```bash
# Tasks due this week
WEEK_END=$(date -v+7d "+%Y-%m-%d")
curl -s "$YATTA_API_URL/tasks?due_date_lte=$WEEK_END" \
  -H "Authorization: Bearer $YATTA_API_KEY" \
  | jq '.[] | {title, due_date}'

# Overdue tasks
TODAY=$(date "+%Y-%m-%d")
curl -s "$YATTA_API_URL/tasks?due_date_lte=$TODAY&status=todo" \
  -H "Authorization: Bearer $YATTA_API_KEY" \
  | jq '.[] | {title, due_date}'
```

**Pagination:**
```bash
# First 50 tasks
curl -s "$YATTA_API_URL/tasks?limit=50&offset=0" \
  -H "Authorization: Bearer $YATTA_API_KEY" \
  | jq '.'

# Next 50 tasks
curl -s "$YATTA_API_URL/tasks?limit=50&offset=50" \
  -H "Authorization: Bearer $YATTA_API_KEY" \
  | jq '.'
```

**Archived tasks:**
```bash
curl -s "$YATTA_API_URL/tasks?archived=true" \
  -H "Authorization: Bearer $YATTA_API_KEY" \
  | jq '.'
```

### Create Task

**Simple task:**
```bash
curl -s "$YATTA_API_URL/tasks" \
  -H "Authorization: Bearer $YATTA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Finish report",
    "priority": "high"
  }' \
  | jq '.'
```

**Task with full details:**
```bash
curl -s "$YATTA_API_URL/tasks" \
  -H "Authorization: Bearer $YATTA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Review Q1 numbers",
    "description": "Go through revenue, costs, and projections",
    "priority": "high",
    "due_date": "2026-02-15",
    "effort_points": 5,
    "project_id": "uuid-of-project",
    "matrix_state": "active"
  }' \
  | jq '.'
```

**Delegated task with follow-up:**
```bash
curl -s "$YATTA_API_URL/tasks" \
  -H "Authorization: Bearer $YATTA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Website redesign",
    "delegated_to": "Dev Team",
    "matrix_state": "delegated",
    "follow_up_schedule": {
      "type": "weekly",
      "day_of_week": "monday",
      "next_follow_up": "2026-02-17"
    }
  }' \
  | jq '.'
```

**Recurring task:**
```bash
curl -s "$YATTA_API_URL/tasks" \
  -H "Authorization: Bearer $YATTA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Team standup",
    "recurrence_rule": {
      "frequency": "daily",
      "interval": 1,
      "days_of_week": ["monday", "tuesday", "wednesday", "thursday", "friday"]
    },
    "effort_points": 1
  }' \
  | jq '.'
```

### Update Task

**Update single task:**
```bash
TASK_ID="uuid-of-task"
curl -s -X PUT "$YATTA_API_URL/tasks" \
  -H "Authorization: Bearer $YATTA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "id": "'$TASK_ID'",
    "status": "done",
    "completed_at": "'$(date -u +"%Y-%m-%dT%H:%M:%SZ")'"
  }' \
  | jq '.'
```

**Batch update tasks:**
```bash
curl -s -X PUT "$YATTA_API_URL/tasks" \
  -H "Authorization: Bearer $YATTA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "ids": ["uuid-1", "uuid-2", "uuid-3"],
    "priority": "high",
    "project_id": "project-uuid"
  }' \
  | jq '.'
```

### Archive Task

```bash
TASK_ID="uuid-of-task"
curl -s -X DELETE "$YATTA_API_URL/tasks" \
  -H "Authorization: Bearer $YATTA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "id": "'$TASK_ID'"
  }' \
  | jq '.'
```

## Projects API

### List Projects

```bash
# All projects
curl -s "$YATTA_API_URL/projects" \
  -H "Authorization: Bearer $YATTA_API_KEY" \
  | jq '.'

# With task counts
curl -s "$YATTA_API_URL/projects?with_counts=true" \
  -H "Authorization: Bearer $YATTA_API_KEY" \
  | jq '.[] | {name, task_count, open_count}'
```

### Create Project

```bash
curl -s "$YATTA_API_URL/projects" \
  -H "Authorization: Bearer $YATTA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Website Redesign",
    "description": "Complete overhaul of company site",
    "color": "#3b82f6",
    "icon": "🌐"
  }' \
  | jq '.'
```

### Update Project

```bash
PROJECT_ID="uuid-of-project"
curl -s -X PUT "$YATTA_API_URL/projects" \
  -H "Authorization: Bearer $YATTA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "id": "'$PROJECT_ID'",
    "name": "Website Redesign v2",
    "archived": false
  }' \
  | jq '.'
```

### Get Project Tasks

```bash
PROJECT_ID="uuid-of-project"
curl -s "$YATTA_API_URL/projects/$PROJECT_ID/tasks" \
  -H "Authorization: Bearer $YATTA_API_KEY" \
  | jq '.'
```

## Contexts API

### List Contexts

```bash
# All contexts
curl -s "$YATTA_API_URL/contexts" \
  -H "Authorization: Bearer $YATTA_API_KEY" \
  | jq '.'

# With task counts
curl -s "$YATTA_API_URL/contexts?with_counts=true" \
  -H "Authorization: Bearer $YATTA_API_KEY" \
  | jq '.[] | {name, task_count}'
```

### Create Context

```bash
curl -s "$YATTA_API_URL/contexts" \
  -H "Authorization: Bearer $YATTA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "@deep-focus",
    "color": "#8b5cf6",
    "icon": "🧠"
  }' \
  | jq '.'
```

### Assign Context to Task

```bash
TASK_ID="uuid-of-task"
CONTEXT_ID="uuid-of-context"

curl -s -X POST "$YATTA_API_URL/contexts/assign" \
  -H "Authorization: Bearer $YATTA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "task_id": "'$TASK_ID'",
    "context_ids": ["'$CONTEXT_ID'"]
  }' \
  | jq '.'
```

### Get Task Contexts

```bash
TASK_ID="uuid-of-task"
curl -s "$YATTA_API_URL/tasks/$TASK_ID/contexts" \
  -H "Authorization: Bearer $YATTA_API_KEY" \
  | jq '.'
```

### Get Context Tasks

```bash
CONTEXT_ID="uuid-of-context"
curl -s "$YATTA_API_URL/contexts/$CONTEXT_ID/tasks" \
  -H "Authorization: Bearer $YATTA_API_KEY" \
  | jq '.'
```

## Comments API

### List Task Comments

```bash
TASK_ID="uuid-of-task"
curl -s "$YATTA_API_URL/tasks/$TASK_ID/comments" \
  -H "Authorization: Bearer $YATTA_API_KEY" \
  | jq '.'
```

### Add Comment

```bash
TASK_ID="uuid-of-task"
curl -s -X POST "$YATTA_API_URL/tasks/$TASK_ID/comments" \
  -H "Authorization: Bearer $YATTA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "content": "Waiting on client feedback before proceeding"
  }' \
  | jq '.'
```

### Update Comment

```bash
COMMENT_ID="uuid-of-comment"
curl -s -X PUT "$YATTA_API_URL/task-comments" \
  -H "Authorization: Bearer $YATTA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "id": "'$COMMENT_ID'",
    "content": "Client responded, moving forward"
  }' \
  | jq '.'
```

### Delete Comment

```bash
COMMENT_ID="uuid-of-comment"
curl -s -X DELETE "$YATTA_API_URL/task-comments" \
  -H "Authorization: Bearer $YATTA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "id": "'$COMMENT_ID'"
  }' \
  | jq '.'
```

## Follow-Ups API

### Get Today's Follow-Ups

```bash
curl -s "$YATTA_API_URL/follow-ups" \
  -H "Authorization: Bearer $YATTA_API_KEY" \
  | jq '.[] | {title, delegated_to, follow_up_date}'
```

### Get Follow-Ups for Date

```bash
DATE="2026-02-15"
curl -s "$YATTA_API_URL/follow-ups?date=$DATE" \
  -H "Authorization: Bearer $YATTA_API_KEY" \
  | jq '.'
```

### Mark Follow-Up Complete

```bash
TASK_ID="uuid-of-task"
curl -s -X POST "$YATTA_API_URL/tasks/$TASK_ID/follow-up" \
  -H "Authorization: Bearer $YATTA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}' \
  | jq '.'
```

### Update Follow-Up Schedule

```bash
TASK_ID="uuid-of-task"
curl -s -X PUT "$YATTA_API_URL/tasks/$TASK_ID/follow-up-schedule" \
  -H "Authorization: Bearer $YATTA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "type": "every_n_days",
    "interval": 3,
    "next_follow_up": "2026-02-12"
  }' \
  | jq '.'
```

## Calendar API

### List Calendar Subscriptions

```bash
curl -s "$YATTA_API_URL/calendar/subscriptions" \
  -H "Authorization: Bearer $YATTA_API_KEY" \
  | jq '.'
```

### Add Calendar Subscription

```bash
curl -s -X POST "$YATTA_API_URL/calendar/subscriptions" \
  -H "Authorization: Bearer $YATTA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Work Calendar",
    "ical_url": "https://calendar.google.com/calendar/ical/...",
    "default_context_id": "context-uuid"
  }' \
  | jq '.'
```

### Trigger Calendar Sync

```bash
SUBSCRIPTION_ID="uuid-of-subscription"
curl -s -X POST "$YATTA_API_URL/calendar/subscriptions/$SUBSCRIPTION_ID/sync" \
  -H "Authorization: Bearer $YATTA_API_KEY" \
  | jq '.'
```

### List Calendar Events

```bash
# Events for date range
START="2026-02-10"
END="2026-02-17"
curl -s "$YATTA_API_URL/calendar/events?start=$START&end=$END" \
  -H "Authorization: Bearer $YATTA_API_KEY" \
  | jq '.'
```

## Capacity API

### Get Today's Capacity

```bash
curl -s "$YATTA_API_URL/capacity/today" \
  -H "Authorization: Bearer $YATTA_API_KEY" \
  | jq '{date, utilization_percent, status, used_minutes, total_minutes}'
```

### Get Capacity for Date Range

```bash
START="2026-02-10"
END="2026-02-17"
curl -s "$YATTA_API_URL/capacity?start=$START&end=$END" \
  -H "Authorization: Bearer $YATTA_API_KEY" \
  | jq '.[] | {date, status, utilization_percent}'
```

### Trigger Capacity Computation

```bash
curl -s -X POST "$YATTA_API_URL/capacity/compute" \
  -H "Authorization: Bearer $YATTA_API_KEY" \
  | jq '.'
```

## Analytics API

### Get Summary Insights

```bash
curl -s "$YATTA_API_URL/analytics/summary" \
  -H "Authorization: Bearer $YATTA_API_KEY" \
  | jq '.'
```

### Get Velocity Metrics

```bash
curl -s "$YATTA_API_URL/analytics/velocity" \
  -H "Authorization: Bearer $YATTA_API_KEY" \
  | jq '.'
```

### Get Task Distribution

```bash
curl -s "$YATTA_API_URL/analytics/distribution" \
  -H "Authorization: Bearer $YATTA_API_KEY" \
  | jq '{by_status, by_priority, by_matrix_state}'
```

### Get Streaks

```bash
curl -s "$YATTA_API_URL/analytics/streaks" \
  -H "Authorization: Bearer $YATTA_API_KEY" \
  | jq '.'
```

### Get AI Insights

```bash
curl -s "$YATTA_API_URL/analytics/insights" \
  -H "Authorization: Bearer $YATTA_API_KEY" \
  | jq '.'
```

## Matrix Endpoint

### Get Eisenhower Matrix View

```bash
curl -s "$YATTA_API_URL/tasks/matrix" \
  -H "Authorization: Bearer $YATTA_API_KEY" \
  | jq '{do_first, schedule, delegate, eliminate}'
```

## Common Patterns

### Daily Workflow Automation

**Morning briefing:**
```bash
#!/bin/bash
echo "=== Today's Tasks ==="
curl -s "$YATTA_API_URL/tasks?status=todo&due_date_lte=$(date +%Y-%m-%d)" \
  -H "Authorization: Bearer $YATTA_API_KEY" \
  | jq -r '.[] | "- [\(.priority)] \(.title)"'

echo ""
echo "=== Follow-Ups Due ==="
curl -s "$YATTA_API_URL/follow-ups" \
  -H "Authorization: Bearer $YATTA_API_KEY" \
  | jq -r '.[] | "- \(.title) (delegated to: \(.delegated_to))"'

echo ""
echo "=== Capacity Status ==="
curl -s "$YATTA_API_URL/capacity/today" \
  -H "Authorization: Bearer $YATTA_API_KEY" \
  | jq -r '"Utilization: \(.utilization_percent)% - \(.status)"'
```

### Create Task from Email

```bash
#!/bin/bash
# Extract email subject and body
SUBJECT="$1"
BODY="$2"

curl -s "$YATTA_API_URL/tasks" \
  -H "Authorization: Bearer $YATTA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "'"$SUBJECT"'",
    "description": "'"$BODY"'",
    "priority": "medium",
    "import_source": "email"
  }' \
  | jq -r '"Task created: \(.title)"'
```

### Weekly Planning Report

```bash
#!/bin/bash
WEEK_START=$(date -v+mon "+%Y-%m-%d")
WEEK_END=$(date -v+sun "+%Y-%m-%d")

echo "=== Week of $WEEK_START ==="
curl -s "$YATTA_API_URL/capacity?start=$WEEK_START&end=$WEEK_END" \
  -H "Authorization: Bearer $YATTA_API_KEY" \
  | jq -r '.[] | "\(.date): \(.status) (\(.utilization_percent)%)"'

echo ""
echo "=== Tasks Due This Week ==="
curl -s "$YATTA_API_URL/tasks?due_date_gte=$WEEK_START&due_date_lte=$WEEK_END" \
  -H "Authorization: Bearer $YATTA_API_KEY" \
  | jq -r '.[] | "[\(.due_date)] \(.title)"'
```

## Error Handling

**Check response status:**
```bash
RESPONSE=$(curl -s -w "\n%{http_code}" "$YATTA_API_URL/tasks" \
  -H "Authorization: Bearer $YATTA_API_KEY")

STATUS=$(echo "$RESPONSE" | tail -n1)
BODY=$(echo "$RESPONSE" | sed '$d')

if [ "$STATUS" -eq 200 ]; then
  echo "$BODY" | jq '.'
else
  echo "Error: HTTP $STATUS"
  echo "$BODY" | jq '.error'
fi
```

**Rate limit handling:**
```bash
RESPONSE=$(curl -s -i "$YATTA_API_URL/tasks" \
  -H "Authorization: Bearer $YATTA_API_KEY")

# Check X-RateLimit headers
REMAINING=$(echo "$RESPONSE" | grep -i "X-RateLimit-Remaining" | cut -d' ' -f2)
RESET=$(echo "$RESPONSE" | grep -i "X-RateLimit-Reset" | cut -d' ' -f2)

if [ "$REMAINING" -lt 10 ]; then
  echo "Warning: Only $REMAINING requests remaining"
  echo "Rate limit resets at: $(date -r $RESET)"
fi
```

## Tips

- **Store API key securely:** Use 1Password CLI, env vars, or secrets manager
- **Use jq for filtering:** Pipe responses through `jq` for clean output
- **Batch operations:** Update multiple tasks at once when possible
- **Rate limits:** 100 requests/minute per API key
- **Date formats:** Always use ISO 8601 (YYYY-MM-DD for dates, YYYY-MM-DDTHH:MM:SSZ for timestamps)
- **Error responses:** Include `error` field with description

## Resources

- **API Documentation:** [Yatta! API Docs](https://yattadone.com/docs/api) (coming soon)
- **GitHub Repo:** https://github.com/chrisagiddings/openclaw-yatta-skill
- **Report Issues:** https://github.com/chrisagiddings/openclaw-yatta-skill/issues

## API URL Note

Currently using the direct Supabase Edge Functions URL for reliability:
```
https://zunahvofybvxpptjkwxk.supabase.co/functions/v1
```

Branded URLs (`yattadone.com/api`) will be available in a future release once proxy configuration is resolved with the hosting provider.

## [Additional Markdown]

### API-REFERENCE.md

# Yatta! API Reference

Complete documentation of all API operations, their behaviors, network calls, and security implications.

## Quick Reference

| API | Endpoints | Read-Only | Destructive | Real-time Sync |
|-----|-----------|-----------|-------------|----------------|
| **Tasks** | 6 | List, Get | Create, Update, Archive, Batch | ✅ |
| **Projects** | 4 | List, Get Tasks | Create, Update | ✅ |
| **Contexts** | 5 | List, Get Tasks | Create, Assign | ✅ |
| **Comments** | 4 | List | Create, Update, Delete | ✅ |
| **Follow-Ups** | 4 | List, Get by Date | Mark Complete, Update Schedule | ✅ |
| **Calendar** | 4 | List Subscriptions, List Events | Create, Sync | ✅ |
| **Capacity** | 3 | Get Today, Get Range | Trigger Compute | ✅ |
| **Analytics** | 5 | All (read-only) | None | N/A |
| **Matrix** | 1 | Get View | None | N/A |

**Total:** 36 operations (24 read-only, 12 destructive)

---

## Operation Details

### Tasks API (6 operations)

#### 1. List Tasks (Read-Only) ✅

**Endpoint:** `GET /tasks`

**Purpose:** Retrieve tasks with optional filtering

**Network Call:**
```bash
curl -s "$YATTA_API_URL/tasks?status=todo&priority=high" \
  -H "Authorization: Bearer $YATTA_API_KEY"
```

**Side Effects:** None

**Query Parameters:**
- `status` - Filter by status (todo, doing, done)
- `priority` - Filter by priority (high, medium, low, none)
- `project_id` - Filter by project UUID
- `context_id` - Filter by context UUID
- `matrix_state` - Filter by Eisenhower state (active, delegated, waiting, someday)
- `due_date_gte/lte` - Date range filters
- `archived` - Include archived tasks (true/false)
- `limit` - Pagination limit (default: 100)
- `offset` - Pagination offset (default: 0)

**Response:** Array of task objects

---

#### 2. Get Task (Read-Only) ✅

**Endpoint:** `GET /tasks/:id`

**Purpose:** Get single task by ID

**Network Call:**
```bash
curl -s "$YATTA_API_URL/tasks/$TASK_ID" \
  -H "Authorization: Bearer $YATTA_API_KEY"
```

**Side Effects:** None

**Response:** Single task object with all fields

---

#### 3. Create Task (Destructive) ⚠️

**Endpoint:** `POST /tasks`

**Purpose:** Create new task

**Network Call:**
```bash
curl -s "$YATTA_API_URL/tasks" \
  -H "Authorization: Bearer $YATTA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"title":"Task name","priority":"high"}'
```

**Side Effects:**
- ⚠️ Creates new task in your account
- ⚠️ Appears in UI immediately
- ⚠️ Affects capacity calculations
- ⚠️ Can trigger notifications

**Required Fields:** `title`

**Optional Fields:** `description`, `priority`, `status`, `due_date`, `effort_points`, `project_id`, `matrix_state`, `delegated_to`, `follow_up_schedule`, `recurrence_rule`

**Undo:** Archive the task

---

#### 4. Update Task (Destructive) ⚠️

**Endpoint:** `PUT /tasks`

**Purpose:** Update existing task

**Network Call:**
```bash
curl -s -X PUT "$YATTA_API_URL/tasks" \
  -H "Authorization: Bearer $YATTA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id":"'$TASK_ID'","status":"done"}'
```

**Side Effects:**
- ⚠️ Modifies task data
- ⚠️ Changes appear in UI immediately
- ⚠️ Affects analytics and capacity
- ⚠️ Updating status to "done" marks task complete
- ⚠️ Can trigger recurrence if task has recurrence rule

**Required Fields:** `id`

**Updateable Fields:** Any task field except `id`, `created_at`, `user_id`

**Undo:** Update again with previous values (no version history)

---

#### 5. Batch Update Tasks (Destructive) ⚠️

**Endpoint:** `PUT /tasks` (with `ids` array)

**Purpose:** Update multiple tasks at once

**Network Call:**
```bash
curl -s -X PUT "$YATTA_API_URL/tasks" \
  -H "Authorization: Bearer $YATTA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"ids":["uuid1","uuid2"],"priority":"high"}'
```

**Side Effects:**
- ⚠️ **AFFECTS MULTIPLE TASKS** - Be very careful
- ⚠️ All specified tasks updated with same values
- ⚠️ Changes appear in UI immediately
- ⚠️ Can accidentally change many tasks if IDs wrong

**Required Fields:** `ids` (array of UUIDs)

**Updateable Fields:** Same as single update

**Undo:** Batch update again with previous values (tedious)

---

#### 6. Archive Task (Destructive) ⚠️

**Endpoint:** `DELETE /tasks`

**Purpose:** Archive (soft-delete) a task

**Network Call:**
```bash
curl -s -X DELETE "$YATTA_API_URL/tasks" \
  -H "Authorization: Bearer $YATTA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id":"'$TASK_ID'"}'
```

**Side Effects:**
- ⚠️ Archives the task (sets `archived=true`)
- ⚠️ Removes from active views
- ⚠️ Affects analytics (completion metrics)
- ⚠️ Can be recovered via UI

**Required Fields:** `id`

**Undo:** Update task with `archived=false`

---

### Projects API (4 operations)

#### 1. List Projects (Read-Only) ✅

**Endpoint:** `GET /projects`

**Purpose:** Get all projects

**Network Call:**
```bash
curl -s "$YATTA_API_URL/projects?with_counts=true" \
  -H "Authorization: Bearer $YATTA_API_KEY"
```

**Side Effects:** None

**Query Parameters:**
- `with_counts` - Include task counts (true/false)
- `archived` - Include archived projects (true/false)

**Response:** Array of project objects

---

#### 2. Create Project (Destructive) ⚠️

**Endpoint:** `POST /projects`

**Purpose:** Create new project

**Network Call:**
```bash
curl -s "$YATTA_API_URL/projects" \
  -H "Authorization: Bearer $YATTA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"name":"Project Name","color":"#3b82f6"}'
```

**Side Effects:**
- ⚠️ Creates new project
- ⚠️ Appears in UI immediately
- ⚠️ Can be assigned to tasks

**Required Fields:** `name`

**Optional Fields:** `description`, `color`, `icon`, `archived`

**Undo:** Archive the project

---

#### 3. Update Project (Destructive) ⚠️

**Endpoint:** `PUT /projects`

**Purpose:** Update existing project

**Network Call:**
```bash
curl -s -X PUT "$YATTA_API_URL/projects" \
  -H "Authorization: Bearer $YATTA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id":"'$PROJECT_ID'","name":"New Name"}'
```

**Side Effects:**
- ⚠️ Modifies project data
- ⚠️ Changes appear in UI and all associated tasks
- ⚠️ Renaming affects task organization

**Required Fields:** `id`

**Updateable Fields:** `name`, `description`, `color`, `icon`, `archived`

**Undo:** Update again with previous values

---

#### 4. Get Project Tasks (Read-Only) ✅

**Endpoint:** `GET /projects/:id/tasks`

**Purpose:** Get all tasks in a project

**Network Call:**
```bash
curl -s "$YATTA_API_URL/projects/$PROJECT_ID/tasks" \
  -H "Authorization: Bearer $YATTA_API_KEY"
```

**Side Effects:** None

**Response:** Array of task objects

---

### Contexts API (5 operations)

#### 1. List Contexts (Read-Only) ✅

**Endpoint:** `GET /contexts`

**Purpose:** Get all contexts

**Network Call:**
```bash
curl -s "$YATTA_API_URL/contexts?with_counts=true" \
  -H "Authorization: Bearer $YATTA_API_KEY"
```

**Side Effects:** None

**Query Parameters:**
- `with_counts` - Include task counts (true/false)

**Response:** Array of context objects

---

#### 2. Create Context (Destructive) ⚠️

**Endpoint:** `POST /contexts`

**Purpose:** Create new context tag

**Network Call:**
```bash
curl -s "$YATTA_API_URL/contexts" \
  -H "Authorization: Bearer $YATTA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"name":"@office","color":"#8b5cf6"}'
```

**Side Effects:**
- ⚠️ Creates new context
- ⚠️ Appears in UI immediately
- ⚠️ Can be assigned to tasks

**Required Fields:** `name`

**Optional Fields:** `color`, `icon`

**Undo:** Delete context (not implemented in API yet)

---

#### 3. Assign Context to Task (Destructive) ⚠️

**Endpoint:** `POST /contexts/assign`

**Purpose:** Tag task(s) with context(s)

**Network Call:**
```bash
curl -s -X POST "$YATTA_API_URL/contexts/assign" \
  -H "Authorization: Bearer $YATTA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"task_id":"'$TASK_ID'","context_ids":["'$CONTEXT_ID'"]}'
```

**Side Effects:**
- ⚠️ Adds context tags to task
- ⚠️ Affects task filtering and organization
- ⚠️ Changes appear in UI immediately

**Required Fields:** `task_id`, `context_ids` (array)

**Undo:** Manually remove context assignments (via UI)

---

#### 4. Get Task Contexts (Read-Only) ✅

**Endpoint:** `GET /tasks/:id/contexts`

**Purpose:** Get contexts assigned to a task

**Network Call:**
```bash
curl -s "$YATTA_API_URL/tasks/$TASK_ID/contexts" \
  -H "Authorization: Bearer $YATTA_API_KEY"
```

**Side Effects:** None

**Response:** Array of context objects

---

#### 5. Get Context Tasks (Read-Only) ✅

**Endpoint:** `GET /contexts/:id/tasks`

**Purpose:** Get all tasks with a context

**Network Call:**
```bash
curl -s "$YATTA_API_URL/contexts/$CONTEXT_ID/tasks" \
  -H "Authorization: Bearer $YATTA_API_KEY"
```

**Side Effects:** None

**Response:** Array of task objects

---

### Comments API (4 operations)

#### 1. List Task Comments (Read-Only) ✅

**Endpoint:** `GET /tasks/:id/comments`

**Purpose:** Get all comments on a task

**Network Call:**
```bash
curl -s "$YATTA_API_URL/tasks/$TASK_ID/comments" \
  -H "Authorization: Bearer $YATTA_API_KEY"
```

**Side Effects:** None

**Response:** Array of comment objects

---

#### 2. Create Comment (Destructive) ⚠️

**Endpoint:** `POST /tasks/:id/comments`

**Purpose:** Add comment to task

**Network Call:**
```bash
curl -s -X POST "$YATTA_API_URL/tasks/$TASK_ID/comments" \
  -H "Authorization: Bearer $YATTA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"content":"Progress note"}'
```

**Side Effects:**
- ⚠️ Adds comment to task
- ⚠️ Appears in UI immediately
- ⚠️ Helps track task progress

**Required Fields:** `content`

**Undo:** Delete the comment

---

#### 3. Update Comment (Destructive) ⚠️

**Endpoint:** `PUT /task-comments`

**Purpose:** Edit existing comment

**Network Call:**
```bash
curl -s -X PUT "$YATTA_API_URL/task-comments" \
  -H "Authorization: Bearer $YATTA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id":"'$COMMENT_ID'","content":"Updated text"}'
```

**Side Effects:**
- ⚠️ Modifies comment text
- ⚠️ Changes appear in UI immediately
- ⚠️ No edit history (overwrites previous content)

**Required Fields:** `id`, `content`

**Undo:** Update again with previous content (if you saved it)

---

#### 4. Delete Comment (Destructive) ⚠️

**Endpoint:** `DELETE /task-comments`

**Purpose:** Remove comment from task

**Network Call:**
```bash
curl -s -X DELETE "$YATTA_API_URL/task-comments" \
  -H "Authorization: Bearer $YATTA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id":"'$COMMENT_ID'"}'
```

**Side Effects:**
- ⚠️ **PERMANENTLY DELETES COMMENT**
- ⚠️ Cannot be recovered
- ⚠️ Removes from UI immediately

**Required Fields:** `id`

**Undo:** None - deletion is permanent

---

### Follow-Ups API (4 operations)

#### 1. Get Today's Follow-Ups (Read-Only) ✅

**Endpoint:** `GET /follow-ups`

**Purpose:** Get delegated tasks due for follow-up today

**Network Call:**
```bash
curl -s "$YATTA_API_URL/follow-ups" \
  -H "Authorization: Bearer $YATTA_API_KEY"
```

**Side Effects:** None

**Response:** Array of tasks with follow-ups due today

---

#### 2. Get Follow-Ups by Date (Read-Only) ✅

**Endpoint:** `GET /follow-ups?date=YYYY-MM-DD`

**Purpose:** Get follow-ups for specific date

**Network Call:**
```bash
curl -s "$YATTA_API_URL/follow-ups?date=2026-02-15" \
  -H "Authorization: Bearer $YATTA_API_KEY"
```

**Side Effects:** None

**Response:** Array of tasks with follow-ups due on date

---

#### 3. Mark Follow-Up Complete (Destructive) ⚠️

**Endpoint:** `POST /tasks/:id/follow-up`

**Purpose:** Mark follow-up as done, schedule next

**Network Call:**
```bash
curl -s -X POST "$YATTA_API_URL/tasks/$TASK_ID/follow-up" \
  -H "Authorization: Bearer $YATTA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

**Side Effects:**
- ⚠️ Marks current follow-up complete
- ⚠️ Schedules next follow-up based on recurrence rule
- ⚠️ Updates task's `next_follow_up` date
- ⚠️ Changes appear in UI immediately

**Required Fields:** None (empty JSON object)

**Undo:** Manually update follow-up schedule

---

#### 4. Update Follow-Up Schedule (Destructive) ⚠️

**Endpoint:** `PUT /tasks/:id/follow-up-schedule`

**Purpose:** Change how often to follow up

**Network Call:**
```bash
curl -s -X PUT "$YATTA_API_URL/tasks/$TASK_ID/follow-up-schedule" \
  -H "Authorization: Bearer $YATTA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"type":"weekly","day_of_week":"monday","next_follow_up":"2026-02-17"}'
```

**Side Effects:**
- ⚠️ Changes follow-up recurrence pattern
- ⚠️ Affects when task appears in follow-up list
- ⚠️ Updates next follow-up date

**Required Fields:** `type`, schedule fields depend on type

**Schedule Types:**
- `once` - Single follow-up (requires `next_follow_up`)
- `daily` - Every day
- `weekly` - Specific day of week (requires `day_of_week`)
- `every_n_days` - Every N days (requires `interval`)

**Undo:** Update schedule again with previous values

---

### Calendar API (4 operations)

#### 1. List Calendar Subscriptions (Read-Only) ✅

**Endpoint:** `GET /calendar/subscriptions`

**Purpose:** Get all calendar integrations

**Network Call:**
```bash
curl -s "$YATTA_API_URL/calendar/subscriptions" \
  -H "Authorization: Bearer $YATTA_API_KEY"
```

**Side Effects:** None

**Response:** Array of calendar subscription objects

---

#### 2. Add Calendar Subscription (Destructive) ⚠️

**Endpoint:** `POST /calendar/subscriptions`

**Purpose:** Connect external calendar (iCal/Google)

**Network Call:**
```bash
curl -s -X POST "$YATTA_API_URL/calendar/subscriptions" \
  -H "Authorization: Bearer $YATTA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"name":"Work Cal","ical_url":"https://..."}'
```

**Side Effects:**
- ⚠️ Creates calendar integration
- ⚠️ Fetches events from external calendar
- ⚠️ Can create tasks from calendar events
- ⚠️ May trigger initial sync

**Required Fields:** `name`, `ical_url`

**Optional Fields:** `default_context_id`, `auto_create_tasks`

**Undo:** Delete subscription (not in API yet, use UI)

---

#### 3. Trigger Calendar Sync (Destructive) ⚠️

**Endpoint:** `POST /calendar/subscriptions/:id/sync`

**Purpose:** Force sync with external calendar

**Network Call:**
```bash
curl -s -X POST "$YATTA_API_URL/calendar/subscriptions/$SUB_ID/sync" \
  -H "Authorization: Bearer $YATTA_API_KEY"
```

**Side Effects:**
- ⚠️ Fetches latest events from external calendar
- ⚠️ May create new tasks from events
- ⚠️ May update existing calendar-linked tasks
- ⚠️ Changes appear in UI immediately

**Required Fields:** None

**Undo:** Delete auto-created tasks manually

---

#### 4. List Calendar Events (Read-Only) ✅

**Endpoint:** `GET /calendar/events?start=YYYY-MM-DD&end=YYYY-MM-DD`

**Purpose:** Get calendar events for date range

**Network Call:**
```bash
curl -s "$YATTA_API_URL/calendar/events?start=2026-02-10&end=2026-02-17" \
  -H "Authorization: Bearer $YATTA_API_KEY"
```

**Side Effects:** None

**Response:** Array of calendar event objects

---

### Capacity API (3 operations)

#### 1. Get Today's Capacity (Read-Only) ✅

**Endpoint:** `GET /capacity/today`

**Purpose:** Check today's capacity status

**Network Call:**
```bash
curl -s "$YATTA_API_URL/capacity/today" \
  -H "Authorization: Bearer $YATTA_API_KEY"
```

**Side Effects:** None

**Response:** Capacity object (utilization, status, minutes used/total)

---

#### 2. Get Capacity for Date Range (Read-Only) ✅

**Endpoint:** `GET /capacity?start=YYYY-MM-DD&end=YYYY-MM-DD`

**Purpose:** Check capacity for multiple days

**Network Call:**
```bash
curl -s "$YATTA_API_URL/capacity?start=2026-02-10&end=2026-02-17" \
  -H "Authorization: Bearer $YATTA_API_KEY"
```

**Side Effects:** None

**Response:** Array of capacity objects (one per day)

---

#### 3. Trigger Capacity Computation (Destructive) ⚠️

**Endpoint:** `POST /capacity/compute`

**Purpose:** Recalculate capacity for all days

**Network Call:**
```bash
curl -s -X POST "$YATTA_API_URL/capacity/compute" \
  -H "Authorization: Bearer $YATTA_API_KEY"
```

**Side Effects:**
- ⚠️ Recalculates capacity metrics
- ⚠️ Updates capacity status for all days
- ⚠️ Changes appear in UI immediately
- ⚠️ May affect capacity bar colors/percentages

**Required Fields:** None

**Undo:** None needed (recomputation is safe)

---

### Analytics API (5 operations - All Read-Only) ✅

#### 1. Get Summary Insights

**Endpoint:** `GET /analytics/summary`

**Purpose:** Overview of tasks, completion rate, priorities

**Network Call:**
```bash
curl -s "$YATTA_API_URL/analytics/summary" \
  -H "Authorization: Bearer $YATTA_API_KEY"
```

**Side Effects:** None

---

#### 2. Get Velocity Metrics

**Endpoint:** `GET /analytics/velocity`

**Purpose:** Task completion rate over time

**Network Call:**
```bash
curl -s "$YATTA_API_URL/analytics/velocity" \
  -H "Authorization: Bearer $YATTA_API_KEY"
```

**Side Effects:** None

---

#### 3. Get Task Distribution

**Endpoint:** `GET /analytics/distribution`

**Purpose:** Task breakdown by status, priority, matrix state, effort

**Network Call:**
```bash
curl -s "$YATTA_API_URL/analytics/distribution" \
  -H "Authorization: Bearer $YATTA_API_KEY"
```

**Side Effects:** None

---

#### 4. Get Streaks

**Endpoint:** `GET /analytics/streaks`

**Purpose:** Completion streak tracking

**Network Call:**
```bash
curl -s "$YATTA_API_URL/analytics/streaks" \
  -H "Authorization: Bearer $YATTA_API_KEY"
```

**Side Effects:** None

---

#### 5. Get AI Insights

**Endpoint:** `GET /analytics/insights`

**Purpose:** AI-generated productivity insights

**Network Call:**
```bash
curl -s "$YATTA_API_URL/analytics/insights" \
  -H "Authorization: Bearer $YATTA_API_KEY"
```

**Side Effects:** None

---

### Matrix API (1 operation - Read-Only) ✅

#### 1. Get Eisenhower Matrix View

**Endpoint:** `GET /tasks/matrix`

**Purpose:** Get tasks organized by urgent/important quadrants

**Network Call:**
```bash
curl -s "$YATTA_API_URL/tasks/matrix" \
  -H "Authorization: Bearer $YATTA_API_KEY"
```

**Side Effects:** None

**Response:** Object with quadrants: `do_first`, `schedule`, `delegate`, `eliminate`

---

## Security Best Practices

### Before Running ANY API Call:

1. **Read the operation type** - Is it read-only or destructive?
2. **Check what will change** - Understand side effects
3. **Verify task/project IDs** - Make sure you're modifying the right thing
4. **Test with non-critical data** - Try on test tasks first
5. **Be extra careful with batch operations** - Affects multiple items
6. **Remember real-time sync** - Changes appear immediately

### Safe Workflow:

```bash
# 1. Get task details first (read-only)
curl -s "$YATTA_API_URL/tasks/$TASK_ID" \
  -H "Authorization: Bearer $YATTA_API_KEY" | jq '.'

# 2. Review what you'll change
echo "About to update task: $TASK_ID to status: done"

# 3. Make the change (destructive)
curl -s -X PUT "$YATTA_API_URL/tasks" \
  -H "Authorization: Bearer $YATTA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id":"'$TASK_ID'","status":"done"}'

# 4. Verify the change
curl -s "$YATTA_API_URL/tasks/$TASK_ID" \
  -H "Authorization: Bearer $YATTA_API_KEY" | jq '.status'
```

### Batch Operations - Extra Caution:

```bash
# ⚠️ DANGER: This updates ALL tasks with these IDs
# Always list the tasks first to verify what you're changing

# 1. Get the tasks
curl -s "$YATTA_API_URL/tasks?project_id=$PROJECT_ID" \
  -H "Authorization: Bearer $YATTA_API_KEY" \
  | jq -r '.[].id' > task_ids.txt

# 2. Review the IDs
echo "About to update $(wc -l < task_ids.txt) tasks"
cat task_ids.txt

# 3. Only proceed if correct
IDS=$(cat task_ids.txt | jq -R . | jq -s .)
curl -s -X PUT "$YATTA_API_URL/tasks" \
  -H "Authorization: Bearer $YATTA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"ids":'$IDS',"priority":"high"}'
```

---

## Error Handling

**HTTP Status Codes:**
- `200` - Success
- `400` - Bad request (invalid parameters)
- `401` - Unauthorized (invalid API key)
- `404` - Not found (task/project doesn't exist)
- `429` - Rate limit exceeded (100 req/min)
- `500` - Server error

**Error Response Format:**
```json
{
  "error": "Description of what went wrong",
  "code": "ERROR_CODE",
  "details": {}
}
```

**Rate Limiting:**
- **Limit:** 100 requests per minute per API key
- **Headers:** Check `X-RateLimit-Remaining` and `X-RateLimit-Reset`
- **Handling:** Implement exponential backoff

---

## Network Operations Summary

**All API calls go to:**
- `$YATTA_API_URL` (environment variable)
- Default: `https://zunahvofybvxpptjkwxk.supabase.co/functions/v1`
- HTTPS only (encrypted)
- Authenticated with Bearer token (YATTA_API_KEY)

**No other external services:**
- No analytics sent to third parties
- No telemetry
- All data stays in your Yatta! account

---

## Undo/Recovery Guide

| Operation | Undo Method |
|-----------|-------------|
| Create task | Archive the task |
| Update task | Update again with old values (no history) |
| Batch update | Update each task individually (tedious) |
| Archive task | Update with `archived=false` |
| Create project | Archive the project |
| Update project | Update again with old values |
| Create context | Delete via UI (not in API) |
| Assign context | Remove via UI (not in API) |
| Create comment | Delete the comment |
| Update comment | Update with old text (if saved) |
| Delete comment | **Cannot undo** - permanent |
| Calendar sync | Delete auto-created tasks |
| Follow-up complete | Update follow-up schedule manually |

**Important:** Most operations have no version history. Save data before modifying if you might need to revert!

---

## Tips for Safe API Usage

1. **Store responses before updates:** `curl ... | tee before.json | jq '.'`
2. **Use jq for safety:** Filter and verify before piping to destructive operations
3. **Start with read-only:** Get comfortable with List/Get operations first
4. **Test IDs:** Always verify UUIDs before using in updates/deletes
5. **Batch operations last:** Master single operations before trying batch
6. **Monitor rate limits:** Check response headers, implement delays
7. **Handle errors:** Check HTTP status codes, don't assume success

---

**Last Updated:** February 10, 2026  
**Skill Version:** 0.1.0  
**API Coverage:** 9/9 APIs (100%)

### README.md

# Yatta! Skill for OpenClaw

> Manage Yatta! tasks, projects, contexts, and productivity tracking from OpenClaw (Clawdbot/Moltbot)

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

## Overview

This skill enables OpenClaw agents to interact with [Yatta!](https://yattadone.com), a time-aware task management system. Manage tasks, track delegation, monitor capacity, and get productivity insights—all via API.

**Status:** ✅ **Tested and Verified** (Feb 10, 2026)  
**Real-time Sync:** ✅ API changes appear in UI immediately

## Features

✅ **Full Task Management** - Create, update, complete, and archive tasks  
✅ **Project Organization** - Group related tasks into projects  
✅ **Context Tagging** - Tag tasks with contexts (@work, @home, etc.)  
✅ **Delegation Tracking** - Delegate tasks with automated follow-up reminders  
✅ **Calendar Integration** - View calendar events and capacity  
✅ **Capacity Monitoring** - Track daily capacity and avoid overbooking  
✅ **Analytics** - Get productivity insights, velocity metrics, and streaks  
✅ **Matrix View** - Eisenhower Matrix (do-first, schedule, delegate, eliminate)

## Security

**This skill includes comprehensive security controls:**

- **🔒 Autonomous invocation disabled** - Requires explicit user commands
- **📋 Capability declarations** - Clear documentation of destructive operations
- **🔑 Credential documentation** - API key requirements and security best practices
- **📚 Operation classification** - 24 read-only, 12 destructive operations documented
- **⚠️ Security warnings** - Prominent warnings about data-modifying operations
- **📖 Comprehensive docs** - [API-REFERENCE.md](API-REFERENCE.md) with side effects, undo procedures

**API Key Access:**
- Your Yatta! API key provides full account access
- Store securely (1Password CLI, environment variables)
- Rotate regularly (every 90 days recommended)
- Never commit keys to version control

See [SKILL.md](SKILL.md) for detailed security information and [API-REFERENCE.md](API-REFERENCE.md) for operation-by-operation documentation.

## Installation

### Via ClawdHub (Recommended) ✅

```bash
clawdhub install yatta
```

**Published:** February 10, 2026  
**Version:** 0.1.0  
**Status:** Production-ready

### Manual Installation

```bash
# Clone the repo
git clone https://github.com/chrisagiddings/openclaw-yatta-skill.git
cd openclaw-yatta-skill

# Copy to OpenClaw skills directory
cp -r . ~/.local/share/mise/installs/node/*/lib/node_modules/clawdbot/skills/yatta/
```

## Setup

1. **Get your Yatta! API key:**
   - Log into [Yatta! app](https://app.yatta.com)
   - Go to Settings → API Keys
   - Create new key (e.g., "OpenClaw Integration")
   - Copy the `yatta_...` key

2. **Configure environment variables:**
   ```bash
   export YATTA_API_KEY="yatta_your_key_here"
   export YATTA_API_URL="https://zunahvofybvxpptjkwxk.supabase.co/functions/v1"  # Default
   ```
   
   > **Note:** Currently using direct Supabase URL for reliability. Branded URLs coming in future release.

3. **Test the connection:**
   ```bash
   curl -s "$YATTA_API_URL/tasks" \
     -H "Authorization: Bearer $YATTA_API_KEY" \
     | jq '.[:3]'
   ```

## Quick Start

### List Tasks

```bash
# All tasks
curl -s "$YATTA_API_URL/tasks" \
  -H "Authorization: Bearer $YATTA_API_KEY"

# Filter by priority
curl -s "$YATTA_API_URL/tasks?priority=high" \
  -H "Authorization: Bearer $YATTA_API_KEY"

# Filter by status
curl -s "$YATTA_API_URL/tasks?status=todo" \
  -H "Authorization: Bearer $YATTA_API_KEY"
```

### Create Task

```bash
curl -s "$YATTA_API_URL/tasks" \
  -H "Authorization: Bearer $YATTA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Finish report",
    "priority": "high",
    "due_date": "2026-02-15",
    "effort_points": 5
  }'
```

### Get Today's Follow-Ups

```bash
curl -s "$YATTA_API_URL/follow-ups" \
  -H "Authorization: Bearer $YATTA_API_KEY"
```

### Check Capacity

```bash
curl -s "$YATTA_API_URL/capacity/today" \
  -H "Authorization: Bearer $YATTA_API_KEY"
```

## API Coverage

### ✅ All APIs Fully Functional (9/9)

- [x] **Tasks API** - Full CRUD, filtering, pagination, batch operations ✅
- [x] **Projects API** - Manage projects and project tasks ✅
- [x] **Contexts API** - Tag tasks with contexts ✅
- [x] **Comments API** - Add progress notes to tasks ✅
- [x] **Follow-Ups API** - Track delegated tasks with reminders ✅
- [x] **Calendar API** - Manage calendar subscriptions and events ✅
- [x] **Capacity API** - Monitor daily capacity and utilization ✅
- [x] **Analytics API** - Get insights, velocity, distribution, streaks ✅
- [x] **Matrix API** - Eisenhower Matrix view ✅

**Status:** 100% API coverage verified (Feb 10, 2026)

**Documentation:** 36 operations documented (24 read-only, 12 destructive) - see [API-REFERENCE.md](API-REFERENCE.md)

### Future Enhancements 🚧

- [ ] **Batch Operations** - Batch create, batch assign contexts
- [ ] **API Key Scopes** - Read-only keys, resource-level permissions
- [ ] **Webhooks** - Real-time notifications for task events
- [ ] **Rate Limit Tiers** - Custom rate limits per key

## Documentation

Full documentation available in [`SKILL.md`](./SKILL.md), including:

- Complete API reference for all endpoints
- Request/response examples with `curl` and `jq`
- Common automation patterns
- Error handling and rate limits
- Tips and best practices

## Use Cases

### Daily Briefing

Get your morning overview:
```bash
echo "=== Today's Tasks ==="
curl -s "$YATTA_API_URL/tasks?status=todo&due_date_lte=$(date +%Y-%m-%d)" \
  -H "Authorization: Bearer $YATTA_API_KEY" \
  | jq -r '.[] | "- [\(.priority)] \(.title)"'

echo ""
echo "=== Follow-Ups Due ==="
curl -s "$YATTA_API_URL/follow-ups" \
  -H "Authorization: Bearer $YATTA_API_KEY" \
  | jq -r '.[] | "- \(.title) (delegated to: \(.delegated_to))"'

echo ""
echo "=== Capacity Status ==="
curl -s "$YATTA_API_URL/capacity/today" \
  -H "Authorization: Bearer $YATTA_API_KEY" \
  | jq -r '"Utilization: \(.utilization_percent)% - \(.status)"'
```

### Weekly Planning

Review your week:
```bash
WEEK_START=$(date -v+mon "+%Y-%m-%d")
WEEK_END=$(date -v+sun "+%Y-%m-%d")

curl -s "$YATTA_API_URL/capacity?start=$WEEK_START&end=$WEEK_END" \
  -H "Authorization: Bearer $YATTA_API_KEY" \
  | jq -r '.[] | "\(.date): \(.status) (\(.utilization_percent)%)"'
```

### Task Import

Bulk import from CSV or other systems using the API.

## Contributing

Contributions welcome! Please:

1. Fork the repo
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## Issues

Found a bug or have a feature request?

- **GitHub Issues:** https://github.com/chrisagiddings/openclaw-yatta-skill/issues
- **Yatta! API Issues:** https://github.com/chrisagiddings/yatta-71c3065c/issues

## License

MIT License - see [LICENSE](./LICENSE) for details

## Links

- **Yatta! App:** https://yattadone.com
- **Yatta! API Docs:** https://yattadone.com/docs/api
- **ClawdHub:** https://clawdhub.com
- **OpenClaw (Clawdbot):** https://github.com/clawdbot/clawdbot

---

**Made with ✅ for OpenClaw**


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "chrisagiddings",
  "slug": "openclaw-yatta-skill",
  "displayName": "Yatta! - Task & Capacity Management",
  "latest": {
    "version": "0.1.3",
    "publishedAt": 1770785318293,
    "commit": "https://github.com/openclaw/skills/commit/a673f6dd56b806513837ce584990bfc5a50efa05"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "@openclaw/skill-yatta",
  "version": "0.1.3",
  "description": "OpenClaw skill for managing Yatta! tasks, projects, and productivity",
  "main": "SKILL.md",
  "scripts": {
    "test": "echo \"Error: no test specified\" && exit 1"
  },
  "keywords": [
    "openclaw",
    "clawdbot",
    "moltbot",
    "skill",
    "yatta",
    "tasks",
    "productivity",
    "time-management",
    "api"
  ],
  "author": "Chris Giddings <chris@chrisgiddings.net>",
  "license": "MIT",
  "repository": {
    "type": "git",
    "url": "git+https://github.com/chrisagiddings/openclaw-yatta-skill.git"
  },
  "bugs": {
    "url": "https://github.com/chrisagiddings/openclaw-yatta-skill/issues"
  },
  "homepage": "https://github.com/chrisagiddings/openclaw-yatta-skill#readme",
  "engines": {
    "node": ">=18.0.0"
  },
  "openclaw": {
    "skillName": "yatta",
    "emoji": "✅",
    "requires": {
      "bins": [
        "curl",
        "jq"
      ]
    }
  }
}
```

