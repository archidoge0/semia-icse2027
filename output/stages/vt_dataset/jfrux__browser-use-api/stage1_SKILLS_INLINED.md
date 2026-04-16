---
name: browser-use
version: 1.0.0
description: Cloud browser automation via Browser Use API. Use when you need AI-driven web browsing, scraping, form filling, or multi-step web tasks without local browser control. Triggers on "browser use", "cloud browser", "scrape website", "automate web task", or when local browser isn't available/suitable.
metadata: {"clawdbot":{"emoji":"🌐","requires":{"env":["BROWSER_USE_API_KEY"]}}}
---

# Browser Use

Cloud-based AI browser automation. Send a task in plain English, get structured results.

## Quick Start

```bash
# Submit task
curl -s -X POST https://api.browser-use.com/api/v2/tasks \
  -H "X-Browser-Use-API-Key: $BROWSER_USE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"task": "Go to example.com and extract the main heading"}'

# Poll for result (replace TASK_ID)
curl -s "https://api.browser-use.com/api/v2/tasks/TASK_ID" \
  -H "X-Browser-Use-API-Key: $BROWSER_USE_API_KEY"
```

## Helper Script

Use `scripts/browser-use.sh` for simpler execution:

```bash
# Run task and wait for result
./scripts/browser-use.sh "Go to hacker news and get the top 3 stories"

# Just submit (don't wait)
./scripts/browser-use.sh --no-wait "Search Google for AI news"
```

## API Reference

### Create Task
```
POST https://api.browser-use.com/api/v2/tasks
```

Body:
```json
{
  "task": "Plain English description of what to do",
  "llm": "gemini-3-flash-preview"  // optional, default is fast model
}
```

Response:
```json
{
  "id": "task-uuid",
  "sessionId": "session-uuid"
}
```

### Get Task Status
```
GET https://api.browser-use.com/api/v2/tasks/{taskId}
```

Response fields:
- `status`: `pending` | `started` | `finished` | `failed`
- `output`: Result text when finished
- `steps`: Array of actions taken (with screenshots)
- `cost`: Cost in dollars (e.g., "0.02")
- `isSuccess`: Boolean result

### Stop Task
```
POST https://api.browser-use.com/api/v2/tasks/{taskId}/stop
```

## Pricing

~$0.01-0.05 per task depending on complexity. Check balance:
```bash
curl -s https://api.browser-use.com/api/v2/credits \
  -H "X-Browser-Use-API-Key: $BROWSER_USE_API_KEY"
```

## When to Use

- Complex multi-step web workflows
- Sites that block simple scraping
- Form filling and submissions
- When you need screenshots of steps
- When local browser control isn't available

## When NOT to Use

- Simple page fetches (use `web_fetch` instead)
- When you have local browser access (use `browser` tool)
- Rapid/high-volume scraping (use Code Use or local scraping)

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "jfrux",
  "slug": "browser-use-api",
  "displayName": "Browser Use API",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1769389334215,
    "commit": "https://github.com/clawdbot/skills/commit/fe116550fa42ead0da8c24c29cd25664d99e4824"
  },
  "history": []
}
```

### scripts/browser-use.sh

```shell
#!/bin/bash
# Browser Use API helper
# Usage: browser-use.sh [--no-wait] "task description"

set -euo pipefail

API_URL="https://api.browser-use.com/api/v2"
POLL_INTERVAL=5
MAX_WAIT=300

if [[ -z "${BROWSER_USE_API_KEY:-}" ]]; then
  echo "Error: BROWSER_USE_API_KEY not set" >&2
  exit 1
fi

NO_WAIT=false
if [[ "${1:-}" == "--no-wait" ]]; then
  NO_WAIT=true
  shift
fi

TASK="${1:-}"
if [[ -z "$TASK" ]]; then
  echo "Usage: browser-use.sh [--no-wait] \"task description\"" >&2
  exit 1
fi

# Submit task
RESPONSE=$(curl -s -X POST "$API_URL/tasks" \
  -H "X-Browser-Use-API-Key: $BROWSER_USE_API_KEY" \
  -H "Content-Type: application/json" \
  -d "{\"task\": $(echo "$TASK" | python3 -c 'import json,sys; print(json.dumps(sys.stdin.read().strip()))')}")

TASK_ID=$(echo "$RESPONSE" | python3 -c "import sys,json; print(json.load(sys.stdin).get('id',''))" 2>/dev/null || echo "")

if [[ -z "$TASK_ID" ]]; then
  echo "Error submitting task: $RESPONSE" >&2
  exit 1
fi

echo "Task ID: $TASK_ID" >&2

if $NO_WAIT; then
  echo "$TASK_ID"
  exit 0
fi

# Poll for completion
ELAPSED=0
while [[ $ELAPSED -lt $MAX_WAIT ]]; do
  RESULT=$(curl -s "$API_URL/tasks/$TASK_ID" \
    -H "X-Browser-Use-API-Key: $BROWSER_USE_API_KEY")
  
  STATUS=$(echo "$RESULT" | python3 -c "import sys,json; print(json.load(sys.stdin).get('status',''))" 2>/dev/null || echo "")
  
  case "$STATUS" in
    finished)
      echo "$RESULT" | python3 -c "
import sys, json
data = json.load(sys.stdin)
print('Status: SUCCESS' if data.get('isSuccess') else 'Status: FAILED')
print(f\"Cost: \${data.get('cost', '?')}\")
print('---')
print(data.get('output', 'No output'))
"
      exit 0
      ;;
    failed)
      echo "Task failed" >&2
      echo "$RESULT"
      exit 1
      ;;
    created|pending|started)
      echo "Status: $STATUS (${ELAPSED}s)" >&2
      sleep $POLL_INTERVAL
      ELAPSED=$((ELAPSED + POLL_INTERVAL))
      ;;
    *)
      echo "Unknown status: $STATUS" >&2
      echo "$RESULT"
      exit 1
      ;;
  esac
done

echo "Timeout after ${MAX_WAIT}s" >&2
exit 1
```

