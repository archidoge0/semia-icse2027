---
name: jules
description: Create and manage Google Jules AI coding sessions via the Jules REST API. Start tasks, monitor progress, approve plans, send messages, list sources/repos, and retrieve session activities/artifacts.
metadata: {"openclaw":{"requires":{"env":["JULES_API_KEY"],"bins":["curl"]},"primaryEnv":"JULES_API_KEY","emoji":"🤖","homepage":"https://jules.google/docs/api/reference/"}}
---

# Jules API Skill

Interact with the [Google Jules](https://jules.google) AI coding agent via its REST API. Jules can autonomously execute coding tasks on your GitHub repositories — writing code, fixing bugs, adding tests, and creating pull requests.

**Base URL:** `https://jules.googleapis.com/v1alpha`
**Auth:** Pass your API key via the `x-goog-api-key` header. Get one at [jules.google.com/settings](https://jules.google.com/settings).

---

## List Sources (Connected Repositories)

Discover which GitHub repos are connected to your Jules account:

```bash
curl -s -H "x-goog-api-key: $JULES_API_KEY" \
  "https://jules.googleapis.com/v1alpha/sources?pageSize=30"
```

With pagination:

```bash
curl -s -H "x-goog-api-key: $JULES_API_KEY" \
  "https://jules.googleapis.com/v1alpha/sources?pageSize=10&pageToken=PAGE_TOKEN"
```

Filter specific sources:

```bash
curl -s -H "x-goog-api-key: $JULES_API_KEY" \
  "https://jules.googleapis.com/v1alpha/sources?filter=name%3Dsources%2Fgithub-owner-repo"
```

## Get a Source

Get details and branches for a specific repo:

```bash
curl -s -H "x-goog-api-key: $JULES_API_KEY" \
  "https://jules.googleapis.com/v1alpha/sources/SOURCE_ID"
```

Example: `sources/github-myorg-myrepo` — replace with your actual source ID from List Sources.

---

## Create a Session (Start a Coding Task)

Create a new Jules session to execute a coding task on a repo:

```bash
curl -s -X POST \
  -H "x-goog-api-key: $JULES_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "prompt": "TASK_DESCRIPTION",
    "title": "OPTIONAL_TITLE",
    "sourceContext": {
      "source": "sources/github-OWNER-REPO",
      "githubRepoContext": {
        "startingBranch": "main"
      }
    },
    "requirePlanApproval": true
  }' \
  "https://jules.googleapis.com/v1alpha/sessions"
```

### Parameters

| Parameter | Required | Description |
|---|---|---|
| `prompt` | Yes | The task description for Jules to execute |
| `title` | No | Optional title (auto-generated if omitted) |
| `sourceContext.source` | Yes | Source resource name (e.g. `sources/github-owner-repo`) |
| `sourceContext.githubRepoContext.startingBranch` | Yes | Branch to start from (e.g. `main`, `develop`) |
| `requirePlanApproval` | No | If `true`, plans need explicit approval before execution |
| `automationMode` | No | Set to `AUTO_CREATE_PR` to auto-create PRs when done |

### Auto-approve + Auto-PR example

```bash
curl -s -X POST \
  -H "x-goog-api-key: $JULES_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "prompt": "Add comprehensive unit tests for the auth module",
    "sourceContext": {
      "source": "sources/github-myorg-myrepo",
      "githubRepoContext": { "startingBranch": "main" }
    },
    "automationMode": "AUTO_CREATE_PR"
  }' \
  "https://jules.googleapis.com/v1alpha/sessions"
```

---

## List Sessions

List all your Jules sessions:

```bash
curl -s -H "x-goog-api-key: $JULES_API_KEY" \
  "https://jules.googleapis.com/v1alpha/sessions?pageSize=10"
```

Paginate with `pageToken`:

```bash
curl -s -H "x-goog-api-key: $JULES_API_KEY" \
  "https://jules.googleapis.com/v1alpha/sessions?pageSize=10&pageToken=NEXT_PAGE_TOKEN"
```

## Get a Session

Retrieve a single session by ID (includes outputs like PRs if completed):

```bash
curl -s -H "x-goog-api-key: $JULES_API_KEY" \
  "https://jules.googleapis.com/v1alpha/sessions/SESSION_ID"
```

### Session States

| State | Meaning |
|---|---|
| `QUEUED` | Waiting to be processed |
| `PLANNING` | Jules is analyzing and creating a plan |
| `AWAITING_PLAN_APPROVAL` | Plan ready, waiting for user approval |
| `AWAITING_USER_FEEDBACK` | Jules needs additional input |
| `IN_PROGRESS` | Jules is actively working |
| `PAUSED` | Session is paused |
| `COMPLETED` | Task completed successfully |
| `FAILED` | Task failed to complete |

---

## Approve a Plan

When a session is in `AWAITING_PLAN_APPROVAL` state, approve the plan:

```bash
curl -s -X POST \
  -H "x-goog-api-key: $JULES_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}' \
  "https://jules.googleapis.com/v1alpha/sessions/SESSION_ID:approvePlan"
```

## Send a Message

Send feedback, answer questions, or give additional instructions to an active session:

```bash
curl -s -X POST \
  -H "x-goog-api-key: $JULES_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "prompt": "YOUR_MESSAGE_HERE"
  }' \
  "https://jules.googleapis.com/v1alpha/sessions/SESSION_ID:sendMessage"
```

Use this when session state is `AWAITING_USER_FEEDBACK` or to provide additional guidance during `IN_PROGRESS`.

---

## List Activities (Monitor Progress)

Get all events/progress for a session:

```bash
curl -s -H "x-goog-api-key: $JULES_API_KEY" \
  "https://jules.googleapis.com/v1alpha/sessions/SESSION_ID/activities?pageSize=50"
```

Get activities after a specific timestamp (for polling):

```bash
curl -s -H "x-goog-api-key: $JULES_API_KEY" \
  "https://jules.googleapis.com/v1alpha/sessions/SESSION_ID/activities?createTime=2026-01-17T00:03:53Z"
```

### Activity Types

Activities will contain exactly one of these event fields:

| Event | Description |
|---|---|
| `planGenerated` | Jules created a plan (contains `plan.steps[]`) |
| `planApproved` | A plan was approved |
| `userMessaged` | User sent a message |
| `agentMessaged` | Jules sent a message |
| `progressUpdated` | Status update during execution |
| `sessionCompleted` | Session finished successfully |
| `sessionFailed` | Session encountered an error (contains `reason`) |

### Artifacts

Activities may include artifacts:

- **ChangeSet**: Code changes with `gitPatch` (unified diff, base commit, suggested commit message)
- **BashOutput**: Command output with `command`, `output`, `exitCode`
- **Media**: Binary output with `mimeType` and base64 `data`

## Get a Single Activity

```bash
curl -s -H "x-goog-api-key: $JULES_API_KEY" \
  "https://jules.googleapis.com/v1alpha/sessions/SESSION_ID/activities/ACTIVITY_ID"
```

---

## Delete a Session

```bash
curl -s -X DELETE \
  -H "x-goog-api-key: $JULES_API_KEY" \
  "https://jules.googleapis.com/v1alpha/sessions/SESSION_ID"
```

---

## Typical Workflow

1. **List sources** to find the repo resource name
2. **Create a session** with a prompt describing the task
3. **Poll the session** (Get Session) to track state changes
4. **List activities** to monitor progress and read Jules' messages
5. If `requirePlanApproval` was set, **approve the plan** when state is `AWAITING_PLAN_APPROVAL`
6. If state is `AWAITING_USER_FEEDBACK`, **send a message** with your response
7. When `COMPLETED`, **get the session** to find the output PR URL

## Error Handling

| Code | Meaning |
|---|---|
| 200 | Success |
| 400 | Bad request (invalid parameters) |
| 401 | Unauthorized (invalid/missing API key) |
| 403 | Forbidden (insufficient permissions) |
| 404 | Not found |
| 429 | Rate limited |
| 500 | Server error |

Error responses return:

```json
{
  "error": {
    "code": 400,
    "message": "Invalid session ID format",
    "status": "INVALID_ARGUMENT"
  }
}
```

## Notes

- Get your API key from [jules.google.com/settings](https://jules.google.com/settings)
- Store it as the `JULES_API_KEY` environment variable
- Sources (repos) are connected via the Jules web UI at [jules.google](https://jules.google) — the API is read-only for sources
- Session resource names follow the pattern `sessions/{sessionId}`
- Activity resource names follow `sessions/{sessionId}/activities/{activityId}`
- All list endpoints support `pageSize` (1-100) and `pageToken` for pagination

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "arthbhalodiya",
  "slug": "jules-api",
  "displayName": "Jules API",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771059346549,
    "commit": "https://github.com/openclaw/skills/commit/ec2402dc991577962c66504294e5ea417460ed5f"
  },
  "history": []
}
```

### scripts/jules.sh

```shell
#!/usr/bin/env bash
# Jules API helper script for OpenClaw
# Usage: bash jules.sh <command> [args...]
#
# Commands:
#   sources [pageSize]                         - List connected repos
#   source <sourceId>                          - Get source details
#   create <sourceId> <branch> <prompt> [title] [--approve] [--auto-pr] - Create session
#   sessions [pageSize]                        - List sessions
#   session <sessionId>                        - Get session details
#   approve <sessionId>                        - Approve a pending plan
#   message <sessionId> <message>              - Send message to session
#   activities <sessionId> [pageSize]          - List session activities
#   activity <sessionId> <activityId>          - Get single activity
#   delete <sessionId>                         - Delete a session
#   poll <sessionId> [interval]               - Poll session until terminal state

set -euo pipefail

BASE_URL="https://jules.googleapis.com/v1alpha"

if [ -z "${JULES_API_KEY:-}" ]; then
  echo "Error: JULES_API_KEY environment variable is not set." >&2
  echo "Get your API key from https://jules.google.com/settings" >&2
  exit 1
fi

AUTH_HEADER="x-goog-api-key: $JULES_API_KEY"

# Helper: make GET request
get() {
  curl -s -H "$AUTH_HEADER" "$1"
}

# Helper: make POST request with JSON body
post() {
  curl -s -X POST -H "$AUTH_HEADER" -H "Content-Type: application/json" -d "$2" "$1"
}

# Helper: make DELETE request
delete_req() {
  curl -s -X DELETE -H "$AUTH_HEADER" "$1"
}

# Helper: pretty print JSON if jq is available
pretty() {
  if command -v jq &>/dev/null; then
    jq .
  else
    cat
  fi
}

case "${1:-help}" in

  sources)
    PAGE_SIZE="${2:-30}"
    get "$BASE_URL/sources?pageSize=$PAGE_SIZE" | pretty
    ;;

  source)
    if [ -z "${2:-}" ]; then
      echo "Usage: jules.sh source <sourceId>" >&2
      exit 1
    fi
    get "$BASE_URL/sources/$2" | pretty
    ;;

  create)
    if [ -z "${2:-}" ] || [ -z "${3:-}" ] || [ -z "${4:-}" ]; then
      echo "Usage: jules.sh create <sourceId> <branch> <prompt> [title] [--approve] [--auto-pr]" >&2
      echo "  sourceId: e.g. github-owner-repo" >&2
      echo "  branch:   e.g. main" >&2
      echo "  --approve: require plan approval (default: auto-approve)" >&2
      echo "  --auto-pr: auto-create PR when done" >&2
      exit 1
    fi
    SOURCE_ID="$2"
    BRANCH="$3"
    PROMPT="$4"
    TITLE="${5:-}"
    REQUIRE_APPROVAL="false"
    AUTOMATION_MODE=""

    shift 4
    for arg in "$@"; do
      case "$arg" in
        --approve) REQUIRE_APPROVAL="true" ;;
        --auto-pr) AUTOMATION_MODE="AUTO_CREATE_PR" ;;
        *) TITLE="$arg" ;;
      esac
    done

    # Build JSON body
    BODY="{\"prompt\":$(echo "$PROMPT" | jq -Rs .),\"sourceContext\":{\"source\":\"sources/$SOURCE_ID\",\"githubRepoContext\":{\"startingBranch\":\"$BRANCH\"}},\"requirePlanApproval\":$REQUIRE_APPROVAL"
    if [ -n "$TITLE" ] && [ "$TITLE" != "--approve" ] && [ "$TITLE" != "--auto-pr" ]; then
      BODY="$BODY,\"title\":$(echo "$TITLE" | jq -Rs .)"
    fi
    if [ -n "$AUTOMATION_MODE" ]; then
      BODY="$BODY,\"automationMode\":\"$AUTOMATION_MODE\""
    fi
    BODY="$BODY}"

    post "$BASE_URL/sessions" "$BODY" | pretty
    ;;

  sessions)
    PAGE_SIZE="${2:-30}"
    get "$BASE_URL/sessions?pageSize=$PAGE_SIZE" | pretty
    ;;

  session)
    if [ -z "${2:-}" ]; then
      echo "Usage: jules.sh session <sessionId>" >&2
      exit 1
    fi
    get "$BASE_URL/sessions/$2" | pretty
    ;;

  approve)
    if [ -z "${2:-}" ]; then
      echo "Usage: jules.sh approve <sessionId>" >&2
      exit 1
    fi
    post "$BASE_URL/sessions/$2:approvePlan" "{}" | pretty
    ;;

  message)
    if [ -z "${2:-}" ] || [ -z "${3:-}" ]; then
      echo "Usage: jules.sh message <sessionId> <message>" >&2
      exit 1
    fi
    SESSION_ID="$2"
    shift 2
    MSG="$*"
    post "$BASE_URL/sessions/$SESSION_ID:sendMessage" "{\"prompt\":$(echo "$MSG" | jq -Rs .)}" | pretty
    ;;

  activities)
    if [ -z "${2:-}" ]; then
      echo "Usage: jules.sh activities <sessionId> [pageSize]" >&2
      exit 1
    fi
    PAGE_SIZE="${3:-50}"
    get "$BASE_URL/sessions/$2/activities?pageSize=$PAGE_SIZE" | pretty
    ;;

  activity)
    if [ -z "${2:-}" ] || [ -z "${3:-}" ]; then
      echo "Usage: jules.sh activity <sessionId> <activityId>" >&2
      exit 1
    fi
    get "$BASE_URL/sessions/$2/activities/$3" | pretty
    ;;

  delete)
    if [ -z "${2:-}" ]; then
      echo "Usage: jules.sh delete <sessionId>" >&2
      exit 1
    fi
    delete_req "$BASE_URL/sessions/$2" | pretty
    ;;

  poll)
    if [ -z "${2:-}" ]; then
      echo "Usage: jules.sh poll <sessionId> [interval_seconds]" >&2
      exit 1
    fi
    SESSION_ID="$2"
    INTERVAL="${3:-10}"
    echo "Polling session $SESSION_ID every ${INTERVAL}s..."
    while true; do
      RESPONSE=$(get "$BASE_URL/sessions/$SESSION_ID")
      STATE=$(echo "$RESPONSE" | jq -r '.state // "UNKNOWN"' 2>/dev/null || echo "UNKNOWN")
      TITLE_VAL=$(echo "$RESPONSE" | jq -r '.title // "untitled"' 2>/dev/null || echo "untitled")
      echo "[$(date '+%H:%M:%S')] $TITLE_VAL — state: $STATE"

      case "$STATE" in
        COMPLETED|FAILED)
          echo ""
          echo "$RESPONSE" | pretty
          break
          ;;
        AWAITING_PLAN_APPROVAL)
          echo "  → Plan is waiting for approval. Run: jules.sh approve $SESSION_ID"
          ;;
        AWAITING_USER_FEEDBACK)
          echo "  → Jules needs your input. Run: jules.sh message $SESSION_ID \"your response\""
          ;;
      esac
      sleep "$INTERVAL"
    done
    ;;

  help|--help|-h|*)
    echo "Jules API CLI — Google Jules AI coding agent"
    echo ""
    echo "Usage: bash {baseDir}/scripts/jules.sh <command> [args...]"
    echo ""
    echo "Commands:"
    echo "  sources [pageSize]                                          List connected repos"
    echo "  source <sourceId>                                           Get source details & branches"
    echo "  create <sourceId> <branch> <prompt> [title] [--approve] [--auto-pr]"
    echo "                                                              Create a new coding session"
    echo "  sessions [pageSize]                                         List all sessions"
    echo "  session <sessionId>                                         Get session details + outputs"
    echo "  approve <sessionId>                                         Approve a pending plan"
    echo "  message <sessionId> <message>                               Send message to active session"
    echo "  activities <sessionId> [pageSize]                           List session activities"
    echo "  activity <sessionId> <activityId>                           Get a single activity"
    echo "  delete <sessionId>                                          Delete a session"
    echo "  poll <sessionId> [interval_seconds]                         Poll until complete/failed"
    echo ""
    echo "Environment: JULES_API_KEY must be set (get it from https://jules.google.com/settings)"
    ;;
esac
```

