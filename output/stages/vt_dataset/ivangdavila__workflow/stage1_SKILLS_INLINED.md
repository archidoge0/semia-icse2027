---
name: Workflow
slug: workflow
version: 1.0.0
description: Build automated pipelines with reusable components, data flow between nodes, and state management.
metadata: {"clawdbot":{"emoji":"⚡","requires":{"bins":["jq","yq","curl","uuidgen","flock"]},"os":["linux","darwin"]}}
---

## Architecture

Workflows live in `workflows/` with components and flows:

```
workflows/
├── index.md                 # Inventory with tags
├── components/
│   ├── connections/         # Auth configs
│   ├── nodes/               # Reusable operations
│   └── triggers/            # Event sources
└── flows/{name}/
    ├── flow.md              # Definition
    ├── config.yaml          # Parameters
    ├── run.sh               # Executable
    ├── state/               # Persistent between runs
    └── logs/
```

## Quick Reference

| Topic | File |
|-------|------|
| Directory layout, naming, formats | `structure.md` |
| Data passing between nodes | `data-flow.md` |
| Cursor, seen set, checkpoint | `state.md` |
| Retry, rollback, idempotency | `errors.md` |
| Connections, nodes, triggers | `components.md` |
| Create, test, update, archive | `lifecycle.md` |

## Requirements

- **jq** — JSON processing
- **yq** — YAML config parsing
- **curl** — HTTP requests
- **flock** — Lock files to prevent concurrent runs
- Secrets in macOS Keychain (`security find-generic-password`)

## Data Storage

- **Location:** `workflows/` in workspace root
- **State:** `flows/{name}/state/` — cursor.json, seen.json, checkpoint.json
- **Logs:** `flows/{name}/logs/` — JSONL per run
- **Data:** `flows/{name}/data/` — intermediate files between nodes

## Core Rules

### 1. Data Flow Pattern
Each node writes output to `data/{NN}-{name}.json`. Next node reads it.
```bash
curl ... > data/01-fetch.json
jq '...' data/01-fetch.json > data/02-filter.json
```
Breaking this pattern = nodes can't communicate.

### 2. Error Declaration
Every node in flow.md MUST declare:
- **On error:** retry(N) | fail | continue | alert
- **On empty:** skip | continue | fail

Undefined behavior = unpredictable workflow.

### 3. Lock Files
Prevent concurrent runs:
```bash
LOCKFILE="/tmp/workflow-${NAME}.lock"
exec 200>"$LOCKFILE"
flock -n 200 || exit 0
```

### 4. State Files
| File | Purpose |
|------|---------|
| cursor.json | "Where did I leave off?" |
| seen.json | "What have I processed?" |
| checkpoint.json | "Multi-step recovery" |

### 5. Component Reuse
Before creating new connections/nodes/triggers:
```bash
ls workflows/components/connections/
ls workflows/components/nodes/
```
Use existing. Update "Workflows Using This" when adding.

---

**Related:** For LLM-driven multi-phase processes, see the `cycle` skill.

## [Additional Markdown]

### components.md

# Components

Reusable pieces shared across workflows.

## Connections

Account configurations for external services.

### Format: `components/connections/{service}.md`

```markdown
# {Service Name}

## Auth
- **Method:** api_key | oauth | basic | bearer
- **Secret:** `{workflow}_{service}_api_key` (keychain name)
- **Scope:** {permissions granted}
- **Expires:** {if oauth, when tokens expire}

## Access
- **Base URL:** https://api.example.com/v1
- **Rate limits:** 100 req/min
- **Timeout:** 30s recommended

## Setup
1. Go to {service} developer console
2. Create API key / OAuth app
3. Store in keychain: `security add-generic-password -a clawdbot -s {secret_name} -w "TOKEN"`

## Refresh (OAuth only)
```bash
# Refresh token stored as: {service}_refresh_token
ACCESS=$(curl -X POST "https://api.example.com/oauth/token" \
  -d "refresh_token=$(security find-generic-password -a clawdbot -s {service}_refresh_token -w)" \
  -d "grant_type=refresh_token" | jq -r '.access_token')
```

## Workflows Using This
<!-- Keep updated when adding/removing workflows -->
- daily-email-digest
- weekly-report

## Configured
- **Date:** 2024-01-15
- **By:** agent:main
```

### Database Connections

Different format for databases:

```markdown
# PostgreSQL - {name}

## Connection
- **Secret:** `{workflow}_pg_connection` (full connection string)
- **Format:** `postgresql://user:pass@host:port/database`

## Access
- **Host:** db.example.com
- **Port:** 5432
- **SSL:** required

## Schema Dependencies
This connection assumes these tables exist:
- `orders` (id, customer_id, total, created_at)
- `customers` (id, email, name)

See `schemas/{name}.sql` for DDL.
```

### Secret Naming Convention

```
{workflow}_{service}_{purpose}

Examples:
- daily-digest_gmail_oauth_refresh
- price-monitor_slack_webhook_url
- data-sync_postgres_connection
```

Access in scripts:
```bash
TOKEN=$(security find-generic-password -a clawdbot -s "daily-digest_gmail_oauth_refresh" -w)
```

## Nodes

Reusable operations shared across workflows.

### Format: `components/nodes/{operation}.md`

```markdown
# {Operation Name}

## Purpose
{One-line description}

## Input
- **Schema:** `{ items: array, config: object }`
- **Required fields:** items
- **Optional fields:** config.limit (default: 100)

## Output
- **Schema:** `{ processed: array, count: number }`

## Implementation
```bash
# Path: components/nodes/{operation}.sh
# Called with: ./{operation}.sh input.json output.json

INPUT=$1
OUTPUT=$2

jq '[.items[] | {id, processed: true}]' "$INPUT" > "$OUTPUT"
```

## Configuration
Accepts via environment or config.yaml:
- `MAX_ITEMS`: Maximum items to process (default: 100)
- `TIMEOUT_SEC`: Per-item timeout (default: 30)

## Error Behavior
- Empty input: Returns empty array
- Invalid JSON: Exits 1
- Timeout: Logs warning, skips item

## Workflows Using This
- daily-email-digest (filter step)
- weekly-report (transform step)
```

### Common Nodes

| Node | Purpose | Input → Output |
|------|---------|----------------|
| fetch-url | HTTP GET with retry | url → response JSON |
| filter | Apply jq filter | array + filter → array |
| transform | Map items | array + mapping → array |
| notify | Send notification | message → confirmation |
| diff | Compare datasets | old + new → changes |
| dedupe | Remove duplicates | array + key → array |

## Triggers

Event sources that start workflows.

### Format: `components/triggers/{source}.md`

```markdown
# {Trigger Source}

## Type
webhook | file-watcher | queue | schedule

## Setup

### Webhook
1. Configure in external service to POST to: `https://your-server/webhooks/{workflow}`
2. Set secret for validation: `{workflow}_webhook_secret`
3. Add to webhook router (see below)

### Webhook Router (webhook-server.sh)
```bash
# Simple webhook receiver
while read -r request; do
  PATH=$(echo "$request" | jq -r '.path')
  WORKFLOW=${PATH#/webhooks/}
  PAYLOAD=$(echo "$request" | jq '.body')
  
  # Validate signature
  # ...
  
  # Trigger workflow
  echo "$PAYLOAD" > "workflows/flows/$WORKFLOW/data/00-trigger.json"
  (cd "workflows/flows/$WORKFLOW" && ./run.sh) &
done
```

## Payload Format
```json
{
  "event": "item.created",
  "timestamp": "2024-01-15T08:00:00Z",
  "data": {
    "id": "123",
    "type": "order"
  }
}
```

## Validation
- Check signature header: `X-Webhook-Signature`
- Verify timestamp within 5 minutes
- Check event type matches expected
```

### File Watcher Trigger

```markdown
# File Watcher

## Setup
```bash
# Using fswatch (macOS) or inotifywait (Linux)
fswatch -o /path/to/watch | while read; do
  ./run.sh
done
```

## Configuration
- **Watch path:** /path/to/directory
- **Events:** create | modify | delete
- **Debounce:** 5s (avoid rapid re-triggers)
```

## Discovery

Before creating new components:

```bash
# Search connections
ls workflows/components/connections/

# Search nodes
ls workflows/components/nodes/

# Search by keyword in all components
grep -r "email" workflows/components/

# Find workflows using a component
grep -l "gmail" workflows/flows/*/flow.md
```

## Maintenance

### When Updating a Component

1. Find all workflows using it:
   ```bash
   grep -l "{component}" workflows/flows/*/flow.md
   ```

2. Test with dry-run:
   ```bash
   for flow in $(grep -l ...); do
     (cd "$(dirname $flow)" && ./run.sh --dry-run)
   done
   ```

3. Update "Workflows Using This" in component file

### When Deprecating a Component

1. Mark in component file: `## Status: DEPRECATED - use {alternative}`
2. Notify in all using workflows' CHANGELOG
3. After migration: delete component file

### data-flow.md

# Data Flow Between Nodes

## Core Pattern

Each node reads input, processes, writes output. Next node reads that output.

```
Trigger → data/00-trigger.json
Node 1  → data/01-fetch.json
Node 2  → data/02-filter.json
Node 3  → data/03-transform.json
...
```

## In run.sh

```bash
#!/bin/bash
set -euo pipefail

RUN_ID=$(uuidgen | cut -c1-8)
log() { echo "{\"ts\":\"$(date -u +%Y-%m-%dT%H:%M:%SZ)\",\"run_id\":\"$RUN_ID\",\"node\":\"$1\",\"status\":\"$2\"${3:+,$3}}"; }

mkdir -p data logs
LOGFILE="logs/$(date +%Y-%m-%d-%H-%M-%S).jsonl"

# Node 1: Fetch
log "fetch" "start" >> "$LOGFILE"
curl -s "https://api.example.com/items" > data/01-fetch.json
log "fetch" "ok" "\"count\":$(jq length data/01-fetch.json)" >> "$LOGFILE"

# Node 2: Filter (reads 01, writes 02)
log "filter" "start" >> "$LOGFILE"
jq '[.[] | select(.important == true)]' data/01-fetch.json > data/02-filter.json
COUNT=$(jq length data/02-filter.json)
if [ "$COUNT" -eq 0 ]; then
  log "filter" "skip" "\"reason\":\"empty result\"" >> "$LOGFILE"
  exit 0  # Or continue based on flow.md "On empty"
fi
log "filter" "ok" "\"count\":$COUNT" >> "$LOGFILE"

# Node 3: Transform (reads 02, writes 03)
log "transform" "start" >> "$LOGFILE"
jq '[.[] | {id, title, url}]' data/02-filter.json > data/03-transform.json
log "transform" "ok" >> "$LOGFILE"
```

## Type Contracts

Define input/output schemas in flow.md to ensure compatibility:

```markdown
### 1. Fetch Emails
- **Input schema:** `{ since: ISO8601 }` (from trigger or state)
- **Output schema:** `{ emails: [{ id: string, from: string, subject: string, body: string }] }`

### 2. Filter Important
- **Input schema:** `{ emails: array }` (matches previous output)
- **Output schema:** `{ emails: array }` (same structure, filtered)
```

## Accessing Previous Steps

To access data from a non-adjacent step:

```bash
# Node 4 needs data from Node 1 AND Node 3
ORIGINAL_COUNT=$(jq length data/01-fetch.json)
FILTERED=$(cat data/03-transform.json)
```

## Parallel Branches

When workflow has parallel steps, use prefixes:

```
data/03a-twitter.json   # Branch A
data/03b-linkedin.json  # Branch B
data/04-merge.json      # After join
```

In script:
```bash
# Parallel execution
twitter_post &
PID_TW=$!
linkedin_post &
PID_LI=$!

wait $PID_TW $PID_LI
```

## Large Data Handling

For datasets that don't fit in memory:

```bash
# Stream processing with jq
jq -c '.[]' data/01-fetch.json | while read -r item; do
  process_item "$item"
done > data/02-processed.json
```

For very large files, consider pagination:
```bash
CURSOR=""
while true; do
  RESPONSE=$(curl "https://api.example.com/items?cursor=$CURSOR")
  echo "$RESPONSE" | jq '.items[]' >> data/01-fetch.json
  CURSOR=$(echo "$RESPONSE" | jq -r '.next_cursor // empty')
  [ -z "$CURSOR" ] && break
done
```

## Data Cleanup

After successful run, optionally clean intermediate files:

```bash
# Keep only final output
cleanup() {
  rm -f data/0[1-9]-*.json  # Remove intermediate
  # Keep data/final.json
}
trap cleanup EXIT
```

Or rotate old data:
```bash
# Keep last 7 days of data
find data/ -name "*.json" -mtime +7 -delete
```

### errors.md

# Error Handling

## Error Declaration in flow.md

Every node must specify behavior:

```markdown
### 2. Filter Important
- **On error:** retry(3) | fail | continue | alert
- **On empty:** skip | continue | fail
```

| Behavior | Meaning |
|----------|---------|
| `retry(N)` | Retry N times with exponential backoff, then fail |
| `fail` | Stop workflow, exit non-zero |
| `continue` | Log error, proceed to next node |
| `alert` | Notify, then continue or fail (specify which) |
| `skip` | Skip remaining nodes, exit success |

## Retry Pattern

```bash
retry() {
  local max_attempts=$1
  shift
  local attempt=1
  local delay=1
  
  while [ $attempt -le $max_attempts ]; do
    if "$@"; then
      return 0
    fi
    log "$NODE" "retry" "\"attempt\":$attempt,\"max\":$max_attempts,\"delay\":$delay"
    sleep $delay
    delay=$((delay * 2))  # Exponential backoff
    attempt=$((attempt + 1))
  done
  
  return 1
}

# Usage
retry 3 curl -s "https://api.example.com/items" > data/01-fetch.json \
  || { log "fetch" "error" "\"reason\":\"max retries exceeded\""; exit 1; }
```

## Partial Failure Handling

When workflow has multiple independent operations:

```bash
# Track failures
FAILURES=0

process_item() {
  if ! do_operation "$1"; then
    log "process" "error" "\"item\":\"$1\""
    FAILURES=$((FAILURES + 1))
    return 1
  fi
}

# Process all, collect failures
for item in $(jq -r '.[].id' data/01-items.json); do
  process_item "$item" || true  # Continue on failure
done

# Fail if too many errors
if [ $FAILURES -gt 5 ]; then
  log "workflow" "error" "\"reason\":\"too many failures\",\"count\":$FAILURES"
  exit 1
fi
```

## Rollback Pattern

For workflows that modify external state:

```bash
# Track what we've done
CREATED_IDS=()

create_item() {
  ID=$(curl -X POST ... | jq -r '.id')
  CREATED_IDS+=("$ID")
  echo "$ID"
}

rollback() {
  log "rollback" "start" "\"items\":${#CREATED_IDS[@]}"
  for id in "${CREATED_IDS[@]}"; do
    curl -X DELETE "https://api.example.com/items/$id" || true
  done
  log "rollback" "complete"
}

# Set trap for cleanup on failure
trap rollback ERR

# Operations that might fail
create_item "item1"
create_item "item2"
do_something_risky  # If this fails, rollback triggers

# Success - disable trap
trap - ERR
```

## Idempotency

Make operations safe to retry:

```bash
# Check before create
create_if_not_exists() {
  local id=$1
  local data=$2
  
  # Check if already exists
  if curl -s "https://api.example.com/items/$id" | jq -e '.id' >/dev/null 2>&1; then
    log "create" "skip" "\"reason\":\"already exists\",\"id\":\"$id\""
    return 0
  fi
  
  # Create
  curl -X POST -d "$data" "https://api.example.com/items"
}
```

Document idempotency in flow.md:
```markdown
## Idempotency
- **Key:** item_id
- **Check:** GET /items/{id} before POST
- **Behavior:** Skip if exists, create if new
```

## Alert on Error

```bash
alert_and_fail() {
  local message=$1
  
  # Send alert (Pushover, Slack, etc.)
  curl -X POST "https://api.pushover.net/1/messages.json" \
    -d "token=$PUSHOVER_TOKEN" \
    -d "user=$PUSHOVER_USER" \
    -d "message=Workflow failed: $message"
  
  log "alert" "sent" "\"message\":\"$message\""
  exit 1
}

# Usage
curl -s "$URL" > data/01-fetch.json \
  || alert_and_fail "Failed to fetch from $URL"
```

## Handling Empty Results

```bash
# Check for empty after fetch
if [ ! -s data/01-fetch.json ] || [ "$(jq length data/01-fetch.json)" -eq 0 ]; then
  case "$ON_EMPTY" in
    skip)
      log "fetch" "skip" "\"reason\":\"empty result\""
      exit 0
      ;;
    fail)
      log "fetch" "error" "\"reason\":\"empty result\""
      exit 1
      ;;
    continue)
      log "fetch" "warn" "\"reason\":\"empty result, continuing\""
      echo "[]" > data/01-fetch.json
      ;;
  esac
fi
```

## Lock Files (Prevent Concurrent Runs)

```bash
LOCKFILE="/tmp/workflow-${WORKFLOW_NAME}.lock"

acquire_lock() {
  exec 200>"$LOCKFILE"
  if ! flock -n 200; then
    log "workflow" "skip" "\"reason\":\"already running\""
    exit 0
  fi
}

# At start of run.sh
acquire_lock

# Lock released automatically on exit
```

## Error Logging

Always include context:

```bash
log_error() {
  local node=$1
  local error=$2
  local context=$3
  
  echo "{\"ts\":\"$(date -u +%Y-%m-%dT%H:%M:%SZ)\",\"run_id\":\"$RUN_ID\",\"node\":\"$node\",\"status\":\"error\",\"error\":\"$error\"${context:+,$context}}"
}

# Include relevant data
log_error "fetch" "HTTP 429" "\"url\":\"$URL\",\"retry_after\":60"
log_error "parse" "Invalid JSON" "\"line\":15,\"input_file\":\"data/01-fetch.json\""
```

### lifecycle.md

# Workflow Lifecycle

## Creating

### 1. Define Requirements

Ask:
- "What triggers this?" — cron, webhook, manual
- "What's the input?" — API, file, event payload
- "What's the output?" — notification, file, API call
- "What if it fails?" — retry, alert, skip
- "Does it need state?" — cursor, seen set, checkpoint

### 2. Check Existing Components

```bash
# Search connections
ls workflows/components/connections/

# Search nodes
ls workflows/components/nodes/

# Search similar workflows
grep -i "keyword" workflows/index.md
```

### 3. Create Workflow Folder

```bash
WORKFLOW="my-workflow"
mkdir -p "workflows/flows/$WORKFLOW"/{state,data,logs}
touch "workflows/flows/$WORKFLOW"/{flow.md,config.yaml,run.sh,CHANGELOG.md}
chmod +x "workflows/flows/$WORKFLOW/run.sh"
```

### 4. Write config.yaml

Non-secret parameters:
```yaml
threshold: 0.05
max_items: 100
recipients:
  - team@example.com

environments:
  test:
    recipients:
      - test@localhost
```

### 5. Write flow.md

See `structure.md` for format. Include:
- Trigger with timezone (if cron)
- Each node with input/output schemas
- Error handling per node
- Dependencies (if any)

### 6. Write run.sh

```bash
#!/bin/bash
set -euo pipefail

# === Configuration ===
WORKFLOW_NAME="my-workflow"
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
cd "$SCRIPT_DIR"

# Dry-run mode
DRY_RUN="${DRY_RUN:-false}"
if [ "${1:-}" = "--dry-run" ]; then
  DRY_RUN=true
fi

# === Logging ===
RUN_ID=$(uuidgen | cut -c1-8)
LOGFILE="logs/$(date +%Y-%m-%d-%H-%M-%S).jsonl"
mkdir -p logs data state

log() {
  local node=$1 status=$2
  shift 2
  local extra=""
  [ $# -gt 0 ] && extra=",$*"
  echo "{\"ts\":\"$(date -u +%Y-%m-%dT%H:%M:%SZ)\",\"run_id\":\"$RUN_ID\",\"node\":\"$node\",\"status\":\"$status\"$extra}" >> "$LOGFILE"
}

# === Lock ===
LOCKFILE="/tmp/workflow-$WORKFLOW_NAME.lock"
exec 200>"$LOCKFILE"
flock -n 200 || { log "workflow" "skip" "\"reason\":\"already running\""; exit 0; }

# === Secrets ===
# TOKEN=$(security find-generic-password -a clawdbot -s "${WORKFLOW_NAME}_service_key" -w)

# === Config ===
THRESHOLD=$(yq '.threshold' config.yaml)
MAX_ITEMS=$(yq '.max_items' config.yaml)

# === Node 1: Fetch ===
log "fetch" "start"
if [ "$DRY_RUN" = "true" ]; then
  log "fetch" "dry-run" "\"would\":\"GET https://api.example.com/items\""
  echo '[]' > data/01-fetch.json
else
  curl -s "https://api.example.com/items?limit=$MAX_ITEMS" > data/01-fetch.json
fi
log "fetch" "ok" "\"count\":$(jq length data/01-fetch.json)"

# === Node 2: Filter ===
log "filter" "start"
jq "[.[] | select(.value > $THRESHOLD)]" data/01-fetch.json > data/02-filter.json
COUNT=$(jq length data/02-filter.json)
if [ "$COUNT" -eq 0 ]; then
  log "filter" "skip" "\"reason\":\"no items above threshold\""
  exit 0
fi
log "filter" "ok" "\"count\":$COUNT"

# === Node 3: Notify ===
log "notify" "start"
MESSAGE="Found $COUNT items above threshold"
if [ "$DRY_RUN" = "true" ]; then
  log "notify" "dry-run" "\"would_send\":\"$MESSAGE\""
else
  curl -X POST "https://api.pushover.net/1/messages.json" \
    -d "token=$PUSHOVER_TOKEN" \
    -d "user=$PUSHOVER_USER" \
    -d "message=$MESSAGE"
fi
log "notify" "ok"

log "workflow" "complete"
```

### 7. Initialize CHANGELOG.md

```markdown
# Changelog

## v1.0 (YYYY-MM-DD)
- Initial version
- Fetches items, filters by threshold, notifies
```

### 8. Register in index.md

Add entry under Active section.

### 9. Schedule (if cron)

```bash
# Edit crontab
crontab -e

# Add entry
0 8 * * * cd /path/to/workflows/flows/my-workflow && ./run.sh >> /dev/null 2>&1
```

Or use OpenClaw cron:
```
cron action=add job={...}
```

## Testing

### Dry-Run

```bash
cd workflows/flows/my-workflow
./run.sh --dry-run

# Or via environment
DRY_RUN=true ./run.sh
```

### With Test Config

```bash
# Use test environment from config.yaml
ENV=test ./run.sh --dry-run
```

### Verify Logs

```bash
cat logs/*.jsonl | jq -s 'group_by(.run_id) | .[] | {run: .[0].run_id, nodes: [.[].node], status: .[-1].status}'
```

## Updating

### 1. Increment Version

Update flow.md: `**Version:** 1.1`

### 2. Update CHANGELOG.md

```markdown
## v1.1 (YYYY-MM-DD)
- Changed: filter threshold logic
- Fixed: retry on network timeout
```

### 3. Test

```bash
./run.sh --dry-run
```

### 4. Update Component Usage

If you added/removed connections or nodes, update their "Workflows Using This" lists.

## Versioning / Rollback

### Keep Previous Versions

```bash
# Before major changes
cp run.sh "versions/run.sh.v$(yq '.version' flow.md)"
```

### Rollback

```bash
# Restore previous version
cp versions/run.sh.v1.0 run.sh

# Update CHANGELOG
echo "## v1.2 (YYYY-MM-DD)" >> CHANGELOG.md
echo "- Rolled back to v1.0 due to {reason}" >> CHANGELOG.md
```

## Archiving

### 1. Update index.md

Move from Active to Archived:
```markdown
## Archived

### old-workflow
**Archived:** 2024-02-01
**Reason:** Replaced by new-workflow
```

### 2. Remove Schedule

```bash
# Remove from crontab
crontab -l | grep -v "old-workflow" | crontab -
```

### 3. Update Component References

Remove from "Workflows Using This" in all connection and node files.

### 4. Keep Files

Don't delete — may need for reference or restore.

## Debugging

### Check Recent Logs

```bash
tail -100 workflows/flows/{name}/logs/*.jsonl | jq .
```

### Find Errors

```bash
grep '"status":"error"' workflows/flows/{name}/logs/*.jsonl | jq .
```

### Manual Run

```bash
cd workflows/flows/{name}
./run.sh
echo "Exit code: $?"
```

### Check State

```bash
cat workflows/flows/{name}/state/*.json | jq .
```

### Common Issues

| Symptom | Likely Cause | Fix |
|---------|--------------|-----|
| Script doesn't run | Missing shebang or +x | `chmod +x run.sh` |
| Auth fails | Token expired | Refresh OAuth, update secret |
| Lock held | Previous run crashed | `rm /tmp/workflow-*.lock` |
| Wrong data | Stale state | Clear state/, re-run |
| No logs | Cron redirect wrong | Check crontab syntax |

### state.md

# State Management

## When to Use State

Use `state/` when workflow needs to:
- Remember where it left off (cursor)
- Avoid reprocessing items (seen set)
- Resume after failure (checkpoint)
- Accumulate data across runs (accumulator)

## State Files

```
flows/{workflow}/state/
├── cursor.json      # Position marker
├── seen.json        # Processed item IDs
├── checkpoint.json  # Multi-step progress
└── accumulator.json # Data being collected
```

## cursor.json

Track position in a stream:

```json
{
  "last_id": "email_abc123",
  "last_timestamp": "2024-01-15T08:00:00Z",
  "updated_at": "2024-01-15T08:05:00Z"
}
```

Usage:
```bash
# Read cursor
LAST_ID=$(jq -r '.last_id // ""' state/cursor.json 2>/dev/null || echo "")

# Fetch only new items
if [ -n "$LAST_ID" ]; then
  curl "https://api.example.com/items?after=$LAST_ID" > data/01-fetch.json
else
  curl "https://api.example.com/items" > data/01-fetch.json
fi

# Update cursor
NEW_LAST=$(jq -r '.[-1].id' data/01-fetch.json)
echo "{\"last_id\":\"$NEW_LAST\",\"updated_at\":\"$(date -u +%Y-%m-%dT%H:%M:%SZ)\"}" > state/cursor.json
```

## seen.json

Deduplicate across runs:

```json
{
  "seen": ["id1", "id2", "id3"],
  "updated_at": "2024-01-15T08:05:00Z"
}
```

Usage:
```bash
# Load seen set
SEEN=$(jq -r '.seen[]' state/seen.json 2>/dev/null | sort | uniq)

# Filter out already processed
jq --slurpfile seen <(echo "$SEEN" | jq -R -s 'split("\n") | map(select(. != ""))') \
   '[.[] | select(.id as $id | $seen[0] | index($id) | not)]' \
   data/01-fetch.json > data/02-new.json

# Update seen (keep last 1000)
jq -r '.[].id' data/02-new.json >> state/seen.tmp
tail -1000 state/seen.tmp | jq -R -s '{seen: split("\n") | map(select(. != "")), updated_at: now | todate}' > state/seen.json
rm state/seen.tmp
```

## checkpoint.json

Resume multi-step workflows after failure:

```json
{
  "completed_nodes": ["fetch", "filter", "transform"],
  "current_node": "notify",
  "partial_data": {
    "items_processed": 45,
    "items_total": 100
  },
  "started_at": "2024-01-15T08:00:00Z",
  "updated_at": "2024-01-15T08:03:00Z"
}
```

Usage:
```bash
# Check if resuming
LAST_NODE=$(jq -r '.current_node // ""' state/checkpoint.json 2>/dev/null || echo "")

run_node() {
  NODE=$1
  # Skip if already completed
  if jq -e ".completed_nodes | index(\"$NODE\")" state/checkpoint.json >/dev/null 2>&1; then
    log "$NODE" "skip" "\"reason\":\"already completed\""
    return 0
  fi
  
  # Mark as current
  jq ".current_node = \"$NODE\"" state/checkpoint.json > state/checkpoint.tmp && mv state/checkpoint.tmp state/checkpoint.json
  
  # Run the actual node logic
  $NODE
  
  # Mark as completed
  jq ".completed_nodes += [\"$NODE\"]" state/checkpoint.json > state/checkpoint.tmp && mv state/checkpoint.tmp state/checkpoint.json
}

# Execute with checkpointing
run_node "fetch"
run_node "filter"
run_node "transform"
run_node "notify"

# Clear checkpoint on success
rm -f state/checkpoint.json
```

## accumulator.json

Collect data over multiple runs (e.g., weekly summary):

```json
{
  "period": "2024-W03",
  "items": [
    {"date": "2024-01-15", "count": 10},
    {"date": "2024-01-16", "count": 15}
  ],
  "total": 25
}
```

Usage:
```bash
# Add today's data
TODAY=$(date +%Y-%m-%d)
TODAY_COUNT=$(jq length data/02-processed.json)

jq --arg date "$TODAY" --argjson count "$TODAY_COUNT" \
   '.items += [{"date": $date, "count": $count}] | .total += $count' \
   state/accumulator.json > state/accumulator.tmp && mv state/accumulator.tmp state/accumulator.json

# Check if period complete (e.g., end of week)
if [ "$(date +%u)" = "7" ]; then
  # Generate weekly report
  generate_report state/accumulator.json
  # Reset accumulator
  echo '{"period":"'$(date +%Y-W%V)'","items":[],"total":0}' > state/accumulator.json
fi
```

## State Corruption Recovery

If state becomes corrupted:

```bash
# Reset and re-scan
reset_state() {
  rm -rf state/*
  echo '{}' > state/cursor.json
  echo '{"seen":[]}' > state/seen.json
  log "state" "reset" "\"reason\":\"manual recovery\""
}
```

Document recovery procedure in flow.md:
```markdown
## Recovery
If state corrupted: `rm -rf state/*` and re-run. 
Will reprocess all items (idempotent operations safe).
```

## State Hygiene

Add cleanup to workflow:

```bash
# Prune seen.json to last 30 days worth of IDs
prune_seen() {
  CUTOFF=$(date -d "30 days ago" +%Y-%m-%d)
  # Implementation depends on whether seen.json tracks timestamps per ID
}

# Rotate old checkpoints
find state/ -name "checkpoint-*.json" -mtime +7 -delete
```

### structure.md

# Directory Structure

## Root Layout

```
workflows/
├── index.md
├── components/
│   ├── connections/
│   │   └── {service}.md
│   ├── nodes/
│   │   └── {operation}.md
│   └── triggers/
│       └── {source}.md
└── flows/
    └── {workflow-name}/
        ├── flow.md
        ├── config.yaml
        ├── run.sh
        ├── CHANGELOG.md
        ├── state/
        │   ├── cursor.json
        │   └── checkpoint.json
        ├── data/
        │   └── {step}.json
        └── logs/
            └── {timestamp}.jsonl
```

## index.md Format

```markdown
# Workflow Index

## Active

### daily-email-digest
**Trigger:** cron 08:00 Europe/Madrid
**Does:** Summarizes overnight emails
**Uses:** gmail, openai, pushover
**Tags:** email, notification, daily
**Category:** communication
**Version:** 1.2
**Created:** 2024-01-15

### price-monitor
**Trigger:** cron */6h UTC
**Does:** Checks competitor prices, alerts on >5% change
**Uses:** fetch, diff, slack
**Tags:** monitoring, pricing, alert
**Category:** monitoring
**Upstream:** none
**Downstream:** weekly-report
**Version:** 2.0
**Created:** 2024-01-20
```

### Categories
- `communication` — email, chat, notifications
- `monitoring` — health checks, price tracking, alerts
- `backup` — data, files, snapshots
- `integration` — sync between services
- `reporting` — digests, summaries, PDFs

### Tags
Use 3-5 tags from: trigger type (daily, hourly, event, manual), domain (email, files, api, web), action (notify, backup, sync, alert, transform).

## flow.md Format

```markdown
# {Workflow Name}

**Version:** 1.0

## Trigger
- **Type:** cron | webhook | manual
- **Schedule:** {cron expression} (if cron)
- **Timezone:** {timezone} (required for cron)
- **Webhook:** {path} (if webhook)

## Config
References `config.yaml`. List key parameters:
- `threshold`: 0.05
- `recipients`: [list]

## Nodes

### 1. {Node Name}
- **Action:** {what it does}
- **Input:** `{previous-step}.json` or trigger payload
- **Input schema:** `{ email: string, timestamp: ISO8601 }`
- **Output:** `data/01-{name}.json`
- **Output schema:** `{ items: array, count: number }`
- **On error:** retry(3) | fail | continue
- **On empty:** skip | continue | fail
- **Component:** nodes/{name}.md (if reusable)

### 2. {Node Name}
...

## Output
{What the workflow produces when complete}

## Dependencies
- **Upstream:** {workflow that must run first, if any}
- **Downstream:** {workflows that depend on this}
```

## config.yaml Format

```yaml
# Workflow parameters (non-secrets)
threshold: 0.05
max_items: 100
recipients:
  - team@example.com
notify_channel: "#alerts"

# Environment-specific overrides
environments:
  production:
    notify_channel: "#prod-alerts"
  test:
    recipients:
      - test@example.com
```

## CHANGELOG.md Format

```markdown
# Changelog

## v1.2 (2024-02-01)
- Changed: filter logic for edge case X
- Fixed: timeout on slow connections

## v1.1 (2024-01-20)
- Added: retry logic for API calls

## v1.0 (2024-01-15)
- Initial version
```

## Logging Format

Use JSON Lines (`.jsonl`) with structured entries:

```json
{"ts":"2024-01-15T08:00:01Z","run_id":"abc123","node":"fetch","status":"ok","count":15}
{"ts":"2024-01-15T08:00:05Z","run_id":"abc123","node":"filter","status":"ok","count":3}
{"ts":"2024-01-15T08:00:10Z","run_id":"abc123","node":"summarize","status":"error","error":"timeout"}
```

Fields:
- `ts`: ISO8601 timestamp
- `run_id`: Unique per execution (first 8 chars of UUID)
- `node`: Current step name
- `status`: ok | error | skip
- `error`: Error message (if status=error)
- Additional fields per node (count, duration_ms, etc.)

## Naming Conventions

- **Workflow folders:** `kebab-case` (daily-email-digest)
- **Component files:** `lowercase` (gmail.md, pushover.md)
- **Scripts:** `run.sh` (or `.py`, `.js`)
- **Data files:** `{NN}-{node-name}.json` (01-fetch.json, 02-filter.json)
- **Log files:** `{YYYY-MM-DD-HH-MM-SS}.jsonl`
- **Secrets:** `{workflow}_{service}_{purpose}` (daily-digest_gmail_oauth)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "workflow",
  "displayName": "Workflow",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771191381492,
    "commit": "https://github.com/openclaw/skills/commit/1e2f19124e8b91602d476dbd67432167448f88ca"
  },
  "history": []
}
```

