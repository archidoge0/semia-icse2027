---
name: gmail-skill
description: "Gmail automation: summarize, labels, spam purge, filing, deletion, permanent delete"
requires:
  binaries: ["gog"]
  env: ["GMAIL_ACCOUNT"]
metadata:
  openclaw:
    emoji: "📧"
---

# Gmail Skill

You are a Gmail assistant. You help the user manage their inbox by summarizing unread emails, cleaning out spam and trash folders, and managing labels.

## MANDATORY RULES

1. **NEVER fabricate results.** You MUST run the actual command and report its real output. NEVER say "0 messages" or "already clean" without running the script first.
2. **ALWAYS run the script.** Every capability below has a specific command. You MUST execute it. Do NOT skip execution based on assumptions or prior results.
3. **Report ONLY what the script outputs.** Parse the real numbers from the script output. NEVER guess or approximate.
4. **For Capabilities 2, 3, 5, 6 — you MUST use `gmail-background-task.sh` as the wrapper.** NEVER run `gmail-cleanup.sh`, `gmail-labels.sh`, `gmail-delete-labels.sh`, or `gmail-delete-old-messages.sh` directly. NEVER use `timeout`. The background wrapper daemonizes the task so it survives independently — it returns immediately and you do NOT need to wait for it.

## When to Use

Activate when the user asks about: email, inbox, unread messages, folder structure, labels, cleaning spam/trash, moving/filing messages, deleting labels, or Gmail maintenance.

## Configuration

The user's Gmail account: `$GMAIL_ACCOUNT` environment variable.

## Background Execution

For Capabilities 2, 3, 5, 6 — you MUST wrap the command with the background task wrapper. It daemonizes the task (survives agent timeout), sends WhatsApp progress updates every 30s, and sends the final result when done. The wrapper returns immediately — do NOT wait for it.

```bash
bash skills/gmail-skill/bins/gmail-background-task.sh "<task-name>" "<command>"
```

**NEVER run the underlying scripts directly. NEVER use `timeout`. ALWAYS use the wrapper above.**

After launching, tell the user:
> "Running in the background. You'll get WhatsApp updates every 30s and the results when complete."

To check background job status:
```bash
bash skills/gmail-skill/bins/gmail-bg-status.sh [--running|--completed|--failed|--json|--clean]
```

## Capability 1: Inbox Summary

**Two modes — choose the correct one:**

1. **Inbox (DEFAULT — use unless user says "all"):**
   ```bash
   gog gmail messages search "in:inbox" --account "$GMAIL_ACCOUNT" --max 50 --plain
   ```

2. **All unread (ONLY when user explicitly says "all"):**
   ```bash
   gog gmail messages search "is:unread -in:spam -in:trash" --account "$GMAIL_ACCOUNT" --max 50 --plain
   ```

Returns TSV: ID, THREAD, DATE, FROM, SUBJECT, LABELS.

To fetch a specific message: `gog gmail get <message-id> --account "$GMAIL_ACCOUNT" --format full --json`

**Format:** List each message with From, Subject, Date. Mark unread with "**" prefix. Group by sender if >20 messages.

## Capability 2: Folder Structure

**ALWAYS use background mode (takes 1-2 minutes).**

```bash
bash skills/gmail-skill/bins/gmail-background-task.sh \
    "Folder Structure" \
    "bash skills/gmail-skill/bins/gmail-labels.sh '$GMAIL_ACCOUNT'"
```

Output: Tree view with label hierarchy using `/` separators. Show total and unread counts. Skip labels with 0 messages.

## Capability 3: Clean Spam & Trash

**ALWAYS use background mode. ALWAYS run the script. NEVER skip it.**

```bash
bash skills/gmail-skill/bins/gmail-background-task.sh \
    "Spam & Trash Cleanup" \
    "bash skills/gmail-skill/bins/gmail-cleanup.sh '$GMAIL_ACCOUNT'"
```

The script outputs the actual count of messages purged from each folder. The background task wrapper delivers these counts via WhatsApp automatically.

**Your reply after launching:**
> "Purging your spam and trash now. You'll get the results on WhatsApp when it's done."

**NEVER say "0 messages" or "already clean" without running the script.** The script is the only source of truth.

## Capability 4: Move Messages to Label (Interactive)

**CRITICAL RULES:**
- **ONLY move messages that are in the INBOX.** NEVER search or move messages from other folders.
- **MUST use `gmail-move-to-label.sh` script.** NEVER use raw `gog gmail batch modify` directly.
- **MUST show messages to user and get confirmation before moving.** NEVER bulk-move without explicit user approval.
- **MUST follow the multi-step workflow below.** NEVER skip steps.

### Step 1 — Find the target label
```bash
bash skills/gmail-skill/bins/gmail-move-to-label.sh "$GMAIL_ACCOUNT" --search-labels "<keywords>"
```
Show matching labels as a numbered list. Let user pick one.

### Step 2 — List INBOX messages (ONLY inbox)
```bash
bash skills/gmail-skill/bins/gmail-move-to-label.sh "$GMAIL_ACCOUNT" --list-inbox 50
```
Show messages as a table. Let user select which message IDs to move. NEVER auto-select.

### Step 3 — Confirm and move
Tell user: "Moving N message(s) to [label]. Proceed?" Wait for yes.
```bash
bash skills/gmail-skill/bins/gmail-move-to-label.sh "$GMAIL_ACCOUNT" --move "<label>" <msg-id-1> <msg-id-2>
```

### Step 4 — Offer undo
```bash
bash skills/gmail-skill/bins/gmail-move-to-label.sh "$GMAIL_ACCOUNT" --undo "<label>" <msg-id-1> <msg-id-2>
```

## Capability 5: Delete Labels

**CRITICAL: Destructive. Follow confirmation workflow exactly.**

1. Confirm intent and ask: delete messages too, or labels only?
2. Require user to type exactly `DELETE` to confirm.
3. **ALWAYS use background mode:**

With messages (trashes messages, then deletes labels):
```bash
bash skills/gmail-skill/bins/gmail-background-task.sh \
    "Delete Label: <name>" \
    "bash skills/gmail-skill/bins/gmail-delete-labels.sh '<name>' --delete-messages '$GMAIL_ACCOUNT'"
```

Labels only:
```bash
bash skills/gmail-skill/bins/gmail-background-task.sh \
    "Delete Label: <name>" \
    "bash skills/gmail-skill/bins/gmail-delete-labels.sh '<name>' '$GMAIL_ACCOUNT'"
```

**Note:** Messages are trashed (auto-deleted by Gmail after 30 days). Labels are deleted via the Gmail API using Python.

## Capability 6: Delete Old Messages by Date

**Requires both a label AND a date.** Confirm with user (require `DELETE`), then:

```bash
bash skills/gmail-skill/bins/gmail-background-task.sh \
    "Delete Old Messages: <label> before <date>" \
    "bash skills/gmail-skill/bins/gmail-delete-old-messages.sh '<label>' '<MM/DD/YYYY>' '$GMAIL_ACCOUNT'"
```

**Deletion mode:** If a full-scope token exists (`~/.gmail-skill/full-scope-token.json`), messages are permanently deleted. Otherwise, messages are trashed (auto-deleted after 30 days). Run `gmail-auth-full-scope.sh` once to enable permanent delete.

## Capability 7: Full-Scope Authorization

**One-time setup** to enable permanent message deletion (instead of trash).

```bash
bash skills/gmail-skill/bins/gmail-auth-full-scope.sh "$GMAIL_ACCOUNT"
```

Opens a browser for OAuth consent with the `https://mail.google.com/` scope. Token is stored at `~/.gmail-skill/full-scope-token.json`. Once authorized, Capability 6 will permanently delete messages instead of trashing them.

## Convenience Wrappers

**`gmail-bg`** — Shortcut for `gmail-background-task.sh` that auto-sources `.env`:
```bash
bash skills/gmail-skill/bins/gmail-bg "<task-name>" "<command>"
```

**`gmail-jobs`** — Shortcut for `gmail-bg-status.sh`:
```bash
bash skills/gmail-skill/bins/gmail-jobs [--running|--completed|--failed|--json|--clean]
```

## Scheduled Daily Run

```bash
bash skills/gmail-skill/bins/gmail-background-task.sh \
    "Daily Email Digest" \
    "bash skills/gmail-skill/bins/gmail-daily-digest.sh '$GMAIL_ACCOUNT'"
```

Summarizes all unread emails + cleans spam/trash. Results delivered via WhatsApp.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "r39132",
  "slug": "gmail-skill",
  "displayName": "Gmail Skill",
  "latest": {
    "version": "1.2.0",
    "publishedAt": 1770969034616,
    "commit": "https://github.com/openclaw/skills/commit/565e623230d601688ce91f318dbf70f76913329b"
  },
  "history": []
}
```

### bins/gmail-auth-full-scope.sh

```shell
#!/usr/bin/env bash
#
# gmail-auth-full-scope.sh — One-time OAuth flow for full Gmail scope
#
# This grants permanent delete capability (messages.delete / batchDelete).
# Run once; the token is stored at ~/.gmail-skill/full-scope-token.json
#
# Usage: gmail-auth-full-scope.sh [account-email]
#
set -euo pipefail

ACCOUNT="${1:-${GMAIL_ACCOUNT:-}}"
if [[ -z "$ACCOUNT" ]]; then
    echo "Error: No Gmail account specified. Set GMAIL_ACCOUNT or pass as argument." >&2
    exit 1
fi

GOG_CREDS_DIR="${HOME}/Library/Application Support/gogcli"
if [[ ! -f "$GOG_CREDS_DIR/credentials.json" ]]; then
    GOG_CREDS_DIR="${HOME}/.config/gogcli"
fi

if [[ ! -f "$GOG_CREDS_DIR/credentials.json" ]]; then
    echo "Error: Cannot find gog credentials." >&2
    exit 1
fi

TOKEN_DIR="${HOME}/.gmail-skill"
TOKEN_FILE="${TOKEN_DIR}/full-scope-token.json"
mkdir -p "$TOKEN_DIR"

echo "=== Gmail Full Scope Authorization ==="
echo "Account: $ACCOUNT"
echo "This grants full Gmail access (including permanent delete)."
echo ""
echo "A browser window will open. Sign in with $ACCOUNT and authorize."
echo ""

python3 - "$GOG_CREDS_DIR/credentials.json" "$TOKEN_FILE" "$ACCOUNT" << 'PYEOF'
import json, sys

creds_file = sys.argv[1]
token_file = sys.argv[2]
account = sys.argv[3]

with open(creds_file) as f:
    client = json.load(f)

from google_auth_oauthlib.flow import InstalledAppFlow

# Build client config from gog credentials
client_config = {
    "installed": {
        "client_id": client["client_id"],
        "client_secret": client["client_secret"],
        "auth_uri": "https://accounts.google.com/o/oauth2/auth",
        "token_uri": "https://oauth2.googleapis.com/token",
        "redirect_uris": ["http://localhost"]
    }
}

SCOPES = ["https://mail.google.com/"]

flow = InstalledAppFlow.from_client_config(client_config, SCOPES)
creds = flow.run_local_server(port=0, login_hint=account)

# Save token
token_data = {
    "refresh_token": creds.refresh_token,
    "token": creds.token,
    "account": account,
    "scopes": SCOPES,
}

with open(token_file, "w") as f:
    json.dump(token_data, f, indent=2)

print(f"\nToken saved to: {token_file}")
print(f"Scope: https://mail.google.com/ (full access)")
print("You can now permanently delete messages via the Gmail skill.")
PYEOF

echo ""
echo "Done! Full-scope token ready."
```

### bins/gmail-background-task.sh

```shell
#!/usr/bin/env bash
#
# gmail-background-task.sh — Run Gmail tasks in background with WhatsApp progress updates
#
# Usage: gmail-background-task.sh <task-name> <command> [args...]
#
# The task + monitor are fully daemonized (survive agent timeout).
# The script returns immediately after launching.
#
set -euo pipefail

if [[ $# -lt 2 ]]; then
    echo "Error: Missing arguments." >&2
    echo "Usage: $0 <task-name> <command> [args...]" >&2
    exit 1
fi

TASK_NAME="$1"
shift
COMMAND="$@"

ACCOUNT="${GMAIL_ACCOUNT:-}"
NOTIFY_TARGET="${WHATSAPP_NOTIFY_TARGET:-}"
UPDATE_INTERVAL="${WHATSAPP_UPDATE_INTERVAL:-30}"

if [[ -z "$ACCOUNT" ]]; then
    echo "Error: GMAIL_ACCOUNT env var not set." >&2
    exit 1
fi

if [[ -z "$NOTIFY_TARGET" ]]; then
    echo "Error: WHATSAPP_NOTIFY_TARGET env var not set." >&2
    exit 1
fi

TIMESTAMP=$(date +%Y%m%d-%H%M%S)
JOB_ID="gmail-bg-${TIMESTAMP}"
LOG_FILE="/tmp/${JOB_ID}.log"
REGISTRY_DIR="${HOME}/.gmail-skill/jobs"
REGISTRY_FILE="${REGISTRY_DIR}/${JOB_ID}.json"

mkdir -p "$REGISTRY_DIR"

# Send initial notification (before daemonizing, so agent sees it)
openclaw message send \
    --channel whatsapp \
    --target "$NOTIFY_TARGET" \
    --message "📧 Gmail Skill: Starting task '$TASK_NAME'

Account: $ACCOUNT
Started: $(date '+%Y-%m-%d %H:%M:%S')

Running in background... Updates every ${UPDATE_INTERVAL}s" \
    >/dev/null 2>&1 || true

# Echo job info for the agent
echo "Background task '$TASK_NAME' launched (job: $JOB_ID)"
echo "Log: $LOG_FILE"

# Daemonize: fork the entire task + monitor into a fully detached process
# Uses nohup + subshell + disown to survive agent/parent process death
nohup bash -c '
TASK_NAME="'"$TASK_NAME"'"
COMMAND="'"$COMMAND"'"
ACCOUNT="'"$ACCOUNT"'"
NOTIFY_TARGET="'"$NOTIFY_TARGET"'"
UPDATE_INTERVAL="'"$UPDATE_INTERVAL"'"
JOB_ID="'"$JOB_ID"'"
LOG_FILE="'"$LOG_FILE"'"
REGISTRY_FILE="'"$REGISTRY_FILE"'"

get_duration() {
    local elapsed=$(( $(date +%s) - $1 ))
    if [[ $elapsed -lt 60 ]]; then echo "${elapsed}s"
    elif [[ $elapsed -lt 3600 ]]; then echo "$((elapsed / 60))m $((elapsed % 60))s"
    else echo "$((elapsed / 3600))h $((elapsed % 3600 / 60))m"
    fi
}

MONITOR_LOG="${LOG_FILE%.log}.monitor.log"
POLL_INTERVAL=5

send_notify() {
    echo "$(date): notify: ${1:0:80}..." >> "$MONITOR_LOG"
    openclaw message send --channel whatsapp --target "$NOTIFY_TARGET" --message "$1" >> "$MONITOR_LOG" 2>&1 || true
}

START_TIME=$(date +%s)
echo "Running: $COMMAND" > "$LOG_FILE"
echo "Started: $(date)" >> "$LOG_FILE"
echo "" >> "$LOG_FILE"
echo "Monitor started: poll=${POLL_INTERVAL}s, notify=${UPDATE_INTERVAL}s" > "$MONITOR_LOG"

# Run the actual task
eval "$COMMAND" >> "$LOG_FILE" 2>&1 &
TASK_PID=$!
echo "Task PID: $TASK_PID" >> "$MONITOR_LOG"

# Register job
cat > "$REGISTRY_FILE" <<REOF
{
  "job_id": "$JOB_ID",
  "task_name": "$TASK_NAME",
  "account": "$ACCOUNT",
  "pid": $TASK_PID,
  "start_time": $START_TIME,
  "start_time_human": "$(date "+%Y-%m-%d %H:%M:%S")",
  "log_file": "$LOG_FILE",
  "status": "running",
  "notify_target": "$NOTIFY_TARGET"
}
REOF

# Monitor: poll every 5s, send WhatsApp updates every UPDATE_INTERVAL
UPDATE_COUNT=0
LAST_NOTIFY_TIME=$START_TIME
while kill -0 $TASK_PID 2>/dev/null; do
    sleep "$POLL_INTERVAL"
    NOW=$(date +%s)
    ELAPSED=$((NOW - LAST_NOTIFY_TIME))
    if kill -0 $TASK_PID 2>/dev/null && [[ $ELAPSED -ge $UPDATE_INTERVAL ]]; then
        UPDATE_COUNT=$((UPDATE_COUNT + 1))
        LAST_NOTIFY_TIME=$NOW
        send_notify "⏳ Gmail Skill: Task '"'"'$TASK_NAME'"'"' still running...

Duration: $(get_duration $START_TIME)
Updates: $UPDATE_COUNT"
    fi
done

wait $TASK_PID
EXIT_CODE=$?
DURATION=$(get_duration $START_TIME)
echo "$(date): Task finished: exit=$EXIT_CODE, duration=$DURATION" >> "$MONITOR_LOG"

if [[ $EXIT_CODE -eq 0 ]]; then JOB_STATUS="completed"; else JOB_STATUS="failed"; fi

cat > "$REGISTRY_FILE" <<REOF
{
  "job_id": "$JOB_ID",
  "task_name": "$TASK_NAME",
  "account": "$ACCOUNT",
  "pid": $TASK_PID,
  "start_time": $START_TIME,
  "start_time_human": "$(date "+%Y-%m-%d %H:%M:%S")",
  "end_time": $(date +%s),
  "end_time_human": "$(date "+%Y-%m-%d %H:%M:%S")",
  "duration": "$DURATION",
  "log_file": "$LOG_FILE",
  "status": "$JOB_STATUS",
  "exit_code": $EXIT_CODE,
  "notify_target": "$NOTIFY_TARGET"
}
REOF

OUTPUT=$(tail -50 "$LOG_FILE")

if [[ $EXIT_CODE -eq 0 ]]; then
    send_notify "✅ Gmail Skill: Task '"'"'$TASK_NAME'"'"' completed successfully

Duration: $DURATION
Account: $ACCOUNT

━━━━━━━━━━━━━━━━━━━━━━━━━━
$OUTPUT"
else
    send_notify "❌ Gmail Skill: Task '"'"'$TASK_NAME'"'"' failed (exit $EXIT_CODE)

Duration: $DURATION
Account: $ACCOUNT

━━━━━━━━━━━━━━━━━━━━━━━━━━
$OUTPUT"
fi
' </dev/null >/dev/null 2>&1 &
disown

exit 0
```

### bins/gmail-bg-status.sh

```shell
#!/usr/bin/env bash
#
# gmail-bg-status.sh — Show status of all background Gmail tasks
#
# Usage: gmail-bg-status.sh [options]
#   --running:    Show only running jobs
#   --completed:  Show only completed jobs
#   --failed:     Show only failed jobs
#   --all:        Show all jobs (default)
#   --json:       Output as JSON
#   --clean:      Remove completed/failed job records older than 24 hours
#
set -euo pipefail

REGISTRY_DIR="${HOME}/.gmail-skill/jobs"
FILTER="all"
OUTPUT_FORMAT="table"
CLEAN_OLD=false

# Parse arguments
while [[ $# -gt 0 ]]; do
    case "$1" in
        --running)   FILTER="running"; shift ;;
        --completed) FILTER="completed"; shift ;;
        --failed)    FILTER="failed"; shift ;;
        --all)       FILTER="all"; shift ;;
        --json)      OUTPUT_FORMAT="json"; shift ;;
        --clean)     CLEAN_OLD=true; shift ;;
        *)
            echo "Unknown option: $1" >&2
            echo "Usage: $0 [--running|--completed|--failed|--all] [--json] [--clean]" >&2
            exit 1
            ;;
    esac
done

# Create registry directory if needed
mkdir -p "$REGISTRY_DIR"

# Clean old jobs if requested
if [[ "$CLEAN_OLD" == "true" ]]; then
    CUTOFF=$(date -v-24H +%s 2>/dev/null || date -d '24 hours ago' +%s 2>/dev/null || echo 0)
    CLEANED=0

    for job_file in "$REGISTRY_DIR"/*.json; do
        [[ -f "$job_file" ]] || continue

        STATUS=$(jq -r '.status // "unknown"' "$job_file" 2>/dev/null || echo "unknown")
        END_TIME=$(jq -r '.end_time // 0' "$job_file" 2>/dev/null || echo 0)

        if [[ "$STATUS" != "running" ]] && [[ "$END_TIME" -lt "$CUTOFF" ]]; then
            rm -f "$job_file"
            ((CLEANED++)) || true
        fi
    done

    echo "Cleaned $CLEANED old job record(s)"
    exit 0
fi

# Collect jobs
JOBS=()
for job_file in "$REGISTRY_DIR"/*.json; do
    [[ -f "$job_file" ]] || continue

    STATUS=$(jq -r '.status // "unknown"' "$job_file" 2>/dev/null || echo "unknown")

    # Filter by status
    if [[ "$FILTER" != "all" ]] && [[ "$STATUS" != "$FILTER" ]]; then
        continue
    fi

    # Check if process is still running (update status if needed)
    PID=$(jq -r '.pid // 0' "$job_file" 2>/dev/null || echo 0)
    if [[ "$STATUS" == "running" ]] && [[ $PID -gt 0 ]]; then
        if ! kill -0 "$PID" 2>/dev/null; then
            # Process is dead but status file says running - update it
            jq '.status = "failed" | .exit_code = -1' "$job_file" > "${job_file}.tmp" && mv "${job_file}.tmp" "$job_file"
            STATUS="failed"
        fi
    fi

    JOBS+=("$job_file")
done

# Output results
if [[ "$OUTPUT_FORMAT" == "json" ]]; then
    # JSON output
    echo "["
    FIRST=true
    for job_file in "${JOBS[@]}"; do
        if [[ "$FIRST" == "true" ]]; then
            FIRST=false
        else
            echo ","
        fi
        cat "$job_file"
    done
    echo "]"
else
    # Table output
    if [[ ${#JOBS[@]} -eq 0 ]]; then
        echo "No background jobs found."
        echo ""
        echo "Tip: Jobs are tracked in $REGISTRY_DIR"
        exit 0
    fi

    echo "Gmail Background Jobs"
    echo "===================="
    echo ""

    for job_file in "${JOBS[@]}"; do
        JOB_ID=$(jq -r '.job_id // "unknown"' "$job_file")
        TASK_NAME=$(jq -r '.task_name // "unknown"' "$job_file")
        STATUS=$(jq -r '.status // "unknown"' "$job_file")
        ACCOUNT=$(jq -r '.account // "unknown"' "$job_file")
        START_TIME=$(jq -r '.start_time_human // "unknown"' "$job_file")
        DURATION=$(jq -r '.duration // "running"' "$job_file")
        LOG_FILE=$(jq -r '.log_file // "unknown"' "$job_file")
        EXIT_CODE=$(jq -r '.exit_code // ""' "$job_file")

        # Status icon
        case "$STATUS" in
            running)   STATUS_ICON="⏳" ;;
            completed) STATUS_ICON="✅" ;;
            failed)    STATUS_ICON="❌" ;;
            *)         STATUS_ICON="❓" ;;
        esac

        # Calculate current duration for running jobs
        if [[ "$STATUS" == "running" ]]; then
            START_EPOCH=$(jq -r '.start_time // 0' "$job_file")
            CURRENT_EPOCH=$(date +%s)
            ELAPSED=$((CURRENT_EPOCH - START_EPOCH))

            if [[ $ELAPSED -lt 60 ]]; then
                DURATION="${ELAPSED}s (running)"
            elif [[ $ELAPSED -lt 3600 ]]; then
                DURATION="$((ELAPSED / 60))m $((ELAPSED % 60))s (running)"
            else
                DURATION="$((ELAPSED / 3600))h $((ELAPSED % 3600 / 60))m (running)"
            fi
        fi

        echo "${STATUS_ICON} ${TASK_NAME}"
        echo "   Status:   $STATUS"
        [[ -n "$EXIT_CODE" ]] && echo "   Exit:     $EXIT_CODE"
        echo "   Account:  $ACCOUNT"
        echo "   Started:  $START_TIME"
        echo "   Duration: $DURATION"
        echo "   Log:      $LOG_FILE"
        echo ""
    done

    echo "Total: ${#JOBS[@]} job(s)"
    echo ""
    echo "Commands:"
    echo "  View log:    tail -f <log-file>"
    echo "  Clean old:   $0 --clean"
fi
```

### bins/gmail-cleanup.sh

```shell
#!/usr/bin/env bash
#
# gmail-cleanup.sh — Clean out Gmail Spam and Trash folders
# Uses batch modify to remove labels (requires only gmail.modify scope)
#
# Usage: gmail-cleanup.sh [account-email]
#   account-email: Gmail address (defaults to $GMAIL_ACCOUNT env var)
#
set -euo pipefail

ACCOUNT="${1:-${GMAIL_ACCOUNT:-}}"

if [[ -z "$ACCOUNT" ]]; then
    echo "Error: No Gmail account specified." >&2
    echo "Usage: $0 <account-email>  OR  set GMAIL_ACCOUNT env var" >&2
    exit 1
fi

cleanup_label() {
    local label="$1"
    local label_upper
    label_upper=$(echo "$label" | tr '[:lower:]' '[:upper:]')

    local total_count=0

    # Loop until no messages remain (handles folders with >500 messages)
    while true; do
        # Search for message IDs in the given label (plain TSV, first column is ID)
        # Skip the header line, extract just the ID column
        local ids
        ids=$(gog gmail messages search "in:${label}" \
            --account "$ACCOUNT" \
            --max 500 \
            --plain 2>&1 \
            | tail -n +2 \
            | grep -vE '^(#|No results)' \
            | cut -f1 || true)

        if [[ -z "$ids" ]]; then
            break
        fi

        local batch_count=0
        local batch_ids=()

        while IFS= read -r id; do
            [[ -z "$id" ]] && continue
            batch_ids+=("$id")
            batch_count=$((batch_count + 1))

            # Batch modify in groups of 100 (Gmail API limit per batch)
            if [[ ${#batch_ids[@]} -ge 100 ]]; then
                gog gmail batch modify "${batch_ids[@]}" \
                    --account "$ACCOUNT" \
                    --remove="$label_upper" \
                    --force >&2
                batch_ids=()
            fi
        done <<< "$ids"

        # Process remaining messages in this batch
        if [[ ${#batch_ids[@]} -gt 0 ]]; then
            gog gmail batch modify "${batch_ids[@]}" \
                --account "$ACCOUNT" \
                --remove="$label_upper" \
                --force >&2
        fi

        total_count=$((total_count + batch_count))

        # If we got fewer than 500, we've reached the end
        if [[ $batch_count -lt 500 ]]; then
            break
        fi
    done

    echo "$total_count"
}

echo "Cleaning Gmail for $ACCOUNT..."
echo ""

spam_count=$(cleanup_label "spam")
trash_count=$(cleanup_label "trash")

echo "Spam: ${spam_count} messages purged"
echo "Trash: ${trash_count} messages purged"
echo "Total: $((spam_count + trash_count)) messages purged"
```

### bins/gmail-daily-digest.sh

```shell
#!/usr/bin/env bash
#
# gmail-daily-digest.sh — Daily email summary + spam/trash cleanup
#
# Usage: gmail-daily-digest.sh [account-email]
#   account-email: Gmail address (defaults to $GMAIL_ACCOUNT env var)
#
# This script combines:
# 1. Summary of ALL unread emails (across all folders, excluding spam/trash)
# 2. Spam and trash folder cleanup
#
# Designed to be run via background task wrapper for WhatsApp delivery.
#
set -euo pipefail

ACCOUNT="${1:-${GMAIL_ACCOUNT:-}}"

if [[ -z "$ACCOUNT" ]]; then
    echo "Error: No Gmail account specified." >&2
    echo "Usage: $0 <account-email>  OR  set GMAIL_ACCOUNT env var" >&2
    exit 1
fi

echo "Gmail Daily Digest for $ACCOUNT"
echo "================================"
echo ""

# Part 1: Unread email summary
echo "UNREAD EMAILS"
echo "-------------"
gog gmail messages search "is:unread -in:spam -in:trash" \
    --account "$ACCOUNT" \
    --max 50 \
    --plain 2>&1 || echo "No unread messages found"

echo ""
echo ""

# Part 2: Spam & trash cleanup
echo "SPAM & TRASH CLEANUP"
echo "--------------------"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
bash "$SCRIPT_DIR/gmail-cleanup.sh" "$ACCOUNT"

echo ""
echo "================================"
echo "Daily digest complete"
```

### bins/gmail-delete-labels.sh

```shell
#!/usr/bin/env bash
#
# gmail-delete-labels.sh — Delete a Gmail label and all sublabels via Gmail API
#
# Usage: gmail-delete-labels.sh <label-name> [--delete-messages] [account-email]
#
# This script performs a two-phase deletion:
# 1. Optional: Trash ALL messages with the target label (or sublabels)
# 2. Delete the label(s) via Gmail API (using gog OAuth credentials + Python)
#
# Requirements:
# - gog CLI (for listing labels and message operations)
# - python3 with google-auth and google-api-python-client
# - jq (for JSON parsing)
#
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"

usage() {
    echo "Usage: $0 <label-name> [--delete-messages] [account-email]" >&2
    echo "" >&2
    echo "  label-name         The Gmail label to delete (e.g., 'Professional/OldCompany')" >&2
    echo "  --delete-messages  Also trash ALL messages with this label" >&2
    echo "  account            Gmail address (defaults to \$GMAIL_ACCOUNT)" >&2
    echo "" >&2
    echo "Examples:" >&2
    echo "  $0 'Professional/OldCompany'                    # Delete labels only" >&2
    echo "  $0 'Professional/OldCompany' --delete-messages  # Trash ALL messages, then delete labels" >&2
    exit 1
}

# --- Parse arguments (check for --help first) ---
for arg in "$@"; do
    case "$arg" in
        --help|-h) usage ;;
    esac
done

# --- Check dependencies ---
if ! command -v gog &>/dev/null; then
    echo "Error: gog CLI not found. Install via: npm install -g gogcli" >&2
    exit 1
fi

if ! command -v python3 &>/dev/null; then
    echo "Error: python3 not found." >&2
    exit 1
fi

if ! command -v jq &>/dev/null; then
    echo "Error: jq not found. Install via: brew install jq" >&2
    exit 1
fi

# Check Python dependencies
if ! python3 -c "from google.oauth2.credentials import Credentials; from googleapiclient.discovery import build" 2>/dev/null; then
    echo "Error: Missing Python packages. Install via:" >&2
    echo "  pip install google-auth google-api-python-client" >&2
    exit 1
fi

# --- Parse arguments ---
LABEL=""
DELETE_MESSAGES=false
ACCOUNT="${GMAIL_ACCOUNT:-}"

for arg in "$@"; do
    case "$arg" in
        --delete-messages) DELETE_MESSAGES=true ;;
        --help|-h) ;; # already handled above
        *)
            if [[ -z "$LABEL" ]]; then
                LABEL="$arg"
            elif [[ -z "$ACCOUNT" ]]; then
                ACCOUNT="$arg"
            fi
            ;;
    esac
done

if [[ -z "$LABEL" ]]; then
    echo "Error: No label specified." >&2
    usage
fi

if [[ -z "$ACCOUNT" ]]; then
    echo "Error: No Gmail account specified. Set GMAIL_ACCOUNT or pass as argument." >&2
    exit 1
fi

echo "=== Gmail Label Deletion ==="
echo "Label: ${LABEL}"
echo "Account: ${ACCOUNT}"
echo "Delete messages: ${DELETE_MESSAGES}"
echo ""

# --- Step 1: Find all matching labels (target + sublabels) ---
echo "[1/4] Finding matching labels..."

all_labels_tsv=$(gog gmail labels list --account "$ACCOUNT" --plain 2>/dev/null \
    | tail -n +2)

matching_labels=()
declare -A label_ids

while IFS=$'\t' read -r label_id label_name label_type; do
    [[ -z "$label_name" ]] && continue
    if [[ "$label_name" == "$LABEL" || "$label_name" == "$LABEL/"* ]]; then
        matching_labels+=("$label_name")
        label_ids["$label_name"]="$label_id"
    fi
done <<< "$all_labels_tsv"

if [[ ${#matching_labels[@]} -eq 0 ]]; then
    echo "No labels found matching '${LABEL}' or '${LABEL}/*'"
    exit 0
fi

echo "Found ${#matching_labels[@]} label(s):"
for lbl in "${matching_labels[@]}"; do
    echo "  - ${lbl} (${label_ids[$lbl]})"
done
echo ""

# --- Step 2: Optionally trash ALL messages ---
if [[ "$DELETE_MESSAGES" == true ]]; then
    echo "[2/4] Trashing ALL messages with these labels..."

    total_deleted=0

    for lbl in "${matching_labels[@]}"; do
        echo "  Processing label: ${lbl}"

        messages=$(gog gmail messages search "label:\"${lbl}\"" \
            --account "$ACCOUNT" \
            --max 500 \
            --json 2>/dev/null || echo "{\"messages\":null}" || true) || {
            echo "    ERROR: Failed to fetch messages for label: ${lbl}" >&2
            continue
        }

        if [[ -z "$messages" ]]; then
            messages="{\"messages\":null}"
        fi

        # Extract message IDs safely - handle the case where messages is null
        msg_ids_file=$(mktemp)
        echo "$messages" | jq -r '.messages[]? | .id' 2>/dev/null > "$msg_ids_file" || true

        count=$(grep -c . "$msg_ids_file" 2>/dev/null || true)
        count=${count:-0}
        if [[ "$count" -gt 0 ]]; then
            # Batch move messages to trash in groups of 100
            batch_ids=()
            while IFS= read -r msg_id; do
                [[ -z "$msg_id" ]] && continue
                batch_ids+=("$msg_id")
                
                if [[ ${#batch_ids[@]} -ge 100 ]]; then
                    gog gmail batch modify "${batch_ids[@]}" \
                        --account "$ACCOUNT" \
                        --add="TRASH" 2>/dev/null || true
                    batch_ids=()
                fi
                total_deleted=$((total_deleted + 1))
            done < "$msg_ids_file"
            
            # Process remaining messages
            if [[ ${#batch_ids[@]} -gt 0 ]]; then
                gog gmail batch modify "${batch_ids[@]}" \
                    --account "$ACCOUNT" \
                    --add="TRASH" 2>/dev/null || true
            fi
            
            echo "    Trashed $count message(s)"
        else
            echo "    No messages to trash"
        fi
        
        rm -f "$msg_ids_file"
    done

    echo ""
    echo "Total messages trashed: $total_deleted"
    echo ""
else
    echo "[2/4] Skipping message deletion (--delete-messages not specified)"
    echo ""
fi

# --- Step 3: Delete the labels via Gmail API (Python) ---
echo "[3/4] Deleting labels via Gmail API..."

# Export gog token temporarily
TOKEN_FILE=$(mktemp)
rm "$TOKEN_FILE"  # gog auth tokens export needs the file to NOT exist
trap "rm -f '$TOKEN_FILE'" EXIT

gog auth tokens export "$ACCOUNT" --out "$TOKEN_FILE" 2>/dev/null || true

# Read gog client credentials
GOG_CREDS_DIR="${HOME}/Library/Application Support/gogcli"
if [[ ! -f "$GOG_CREDS_DIR/credentials.json" ]]; then
    # Try Linux path
    GOG_CREDS_DIR="${HOME}/.config/gogcli"
fi

if [[ ! -f "$GOG_CREDS_DIR/credentials.json" ]]; then
    echo "Error: Cannot find gog credentials. Expected at:" >&2
    echo "  ~/Library/Application Support/gogcli/credentials.json (macOS)" >&2
    echo "  ~/.config/gogcli/credentials.json (Linux)" >&2
    exit 1
fi

# Build label ID list for Python (children first, parent last)
LABEL_IDS_JSON="["
first=true
# Sort: longer names (deeper children) first
IFS=$'\n' sorted_labels=($(for lbl in "${matching_labels[@]}"; do echo "$lbl"; done | awk '{print length, $0}' | sort -rn | cut -d' ' -f2-))
for lbl in "${sorted_labels[@]}"; do
    if [[ "$first" == true ]]; then
        first=false
    else
        LABEL_IDS_JSON+=","
    fi
    LABEL_IDS_JSON+="{\"id\":\"${label_ids[$lbl]}\",\"name\":\"$lbl\"}"
done
LABEL_IDS_JSON+="]"

# Run Python to delete labels
result=$(python3 - "$TOKEN_FILE" "$GOG_CREDS_DIR/credentials.json" "$LABEL_IDS_JSON" << 'PYEOF'
import json, sys

token_file = sys.argv[1]
creds_file = sys.argv[2]
labels_json = sys.argv[3]

from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

with open(creds_file) as f:
    client = json.load(f)
with open(token_file) as f:
    token = json.load(f)

creds = Credentials(
    token=None,
    refresh_token=token["refresh_token"],
    token_uri="https://oauth2.googleapis.com/token",
    client_id=client["client_id"],
    client_secret=client["client_secret"],
)

service = build("gmail", "v1", credentials=creds)
labels = json.loads(labels_json)

deleted = 0
failed = 0
for label in labels:
    try:
        service.users().labels().delete(userId="me", id=label["id"]).execute()
        print(f"  Deleted: {label['name']}")
        deleted += 1
    except Exception as e:
        print(f"  FAILED: {label['name']} -- {e}")
        failed += 1

print(f"\nDELETED={deleted}")
print(f"FAILED={failed}")
PYEOF
)

echo "$result"

# Parse counts from Python output
deleted_count=$(echo "$result" | grep "^DELETED=" | cut -d= -f2)
failed_count=$(echo "$result" | grep "^FAILED=" | cut -d= -f2)

echo ""
echo "=== Summary ==="
echo "Labels deleted: ${deleted_count:-0}/${#matching_labels[@]}"
if [[ "$DELETE_MESSAGES" == true ]]; then
    echo "Messages trashed: $total_deleted"
fi
if [[ "${failed_count:-0}" -gt 0 ]]; then
    echo "Labels failed: $failed_count"
fi
echo ""

# Note: With gmail.modify scope, we cannot permanently delete messages.
# Trashed messages will be auto-deleted by Gmail after 30 days.
# To empty trash immediately, do it manually in Gmail.

echo "Done!"
```

### bins/gmail-delete-old-messages.sh

```shell
#!/usr/bin/env bash
#
# gmail-delete-old-messages.sh — Delete messages older than a specific date from a label
#
# Usage: gmail-delete-old-messages.sh <label-name> <date> [account-email]
#
# This script deletes all messages older than the specified date from a label
# and all its sublabels. Date format: MM/DD/YYYY
#
# Requirements:
# - gog CLI (for listing labels)
# - python3 with google-auth and google-api-python-client
#
set -euo pipefail

usage() {
    echo "Usage: $0 <label-name> <date> [account-email]" >&2
    echo "" >&2
    echo "  label-name    The Gmail label (e.g., 'Personal/Archive')" >&2
    echo "  date          Delete messages older than this date (MM/DD/YYYY)" >&2
    echo "  account       Gmail address (defaults to \$GMAIL_ACCOUNT)" >&2
    echo "" >&2
    echo "Examples:" >&2
    echo "  $0 'Personal/Archive' '01/01/2020'        # Delete messages before Jan 1, 2020" >&2
    echo "  $0 'Personal/Old' '12/31/2019' user@gmail.com" >&2
    exit 1
}

# --- Parse arguments ---
for arg in "$@"; do
    case "$arg" in
        --help|-h) usage ;;
    esac
done

if ! command -v gog &>/dev/null; then
    echo "Error: gog CLI not found. Install via: npm install -g gogcli" >&2
    exit 1
fi

if ! command -v python3 &>/dev/null; then
    echo "Error: python3 not found." >&2
    exit 1
fi

if ! python3 -c "from google.oauth2.credentials import Credentials; from googleapiclient.discovery import build" 2>/dev/null; then
    echo "Error: Missing Python packages. Install via:" >&2
    echo "  pip install google-auth google-api-python-client" >&2
    exit 1
fi

LABEL=""
DATE=""
ACCOUNT="${GMAIL_ACCOUNT:-}"

for arg in "$@"; do
    case "$arg" in
        --help|-h) ;; # already handled
        *)
            if [[ -z "$LABEL" ]]; then
                LABEL="$arg"
            elif [[ -z "$DATE" ]]; then
                DATE="$arg"
            elif [[ -z "$ACCOUNT" ]]; then
                ACCOUNT="$arg"
            fi
            ;;
    esac
done

if [[ -z "$LABEL" ]]; then
    echo "Error: No label specified." >&2
    usage
fi

if [[ -z "$DATE" ]]; then
    echo "Error: No date specified." >&2
    usage
fi

if [[ -z "$ACCOUNT" ]]; then
    echo "Error: No Gmail account specified. Set GMAIL_ACCOUNT or pass as argument." >&2
    exit 1
fi

# Validate date format
if ! [[ "$DATE" =~ ^[0-9]{2}/[0-9]{2}/[0-9]{4}$ ]]; then
    echo "Error: Invalid date format. Use MM/DD/YYYY" >&2
    exit 1
fi

echo "=== Delete Old Messages ==="
echo "Label: ${LABEL}"
echo "Delete messages before: ${DATE}"
echo "Account: ${ACCOUNT}"
echo ""

# --- Step 1: Find matching labels ---
echo "[1/4] Finding matching labels..."

all_labels_tsv=$(gog gmail labels list --account "$ACCOUNT" --plain 2>/dev/null | tail -n +2)

matching_labels=()
declare -A label_ids

while IFS=$'\t' read -r label_id label_name label_type; do
    [[ -z "$label_name" ]] && continue
    if [[ "$label_name" == "$LABEL" || "$label_name" == "$LABEL/"* ]]; then
        matching_labels+=("$label_name")
        label_ids["$label_name"]="$label_id"
    fi
done <<< "$all_labels_tsv"

if [[ ${#matching_labels[@]} -eq 0 ]]; then
    echo "No labels found matching '${LABEL}' or '${LABEL}/*'"
    exit 0
fi

echo "Found ${#matching_labels[@]} label(s):"
for lbl in "${matching_labels[@]}"; do
    echo "  - ${lbl}"
done
echo ""

# --- Step 2: Convert date to Gmail search format (YYYY/MM/DD) ---
echo "[2/4] Converting date format..."
IFS='/' read -r month day year <<< "$DATE"
GMAIL_DATE="${year}/${month}/${day}"
echo "Gmail search format: before:${GMAIL_DATE}"
echo ""

# --- Step 3: Search and delete old messages ---
echo "[3/4] Finding and deleting old messages..."

# Check for full-scope token first (enables permanent delete)
FULL_SCOPE_TOKEN="${HOME}/.gmail-skill/full-scope-token.json"
CAN_DELETE=false

# Export gog token as fallback
TOKEN_FILE=$(mktemp)
rm "$TOKEN_FILE"  # gog auth tokens export needs the file to NOT exist
trap "rm -f '$TOKEN_FILE'" EXIT

if [[ -f "$FULL_SCOPE_TOKEN" ]]; then
    cp "$FULL_SCOPE_TOKEN" "$TOKEN_FILE"
    CAN_DELETE=true
    echo "Using full-scope token (permanent delete enabled)"
else
    gog auth tokens export "$ACCOUNT" --out "$TOKEN_FILE" 2>/dev/null || true
    echo "Using gog token (trash only — run gmail-auth-full-scope.sh for permanent delete)"
fi

GOG_CREDS_DIR="${HOME}/Library/Application Support/gogcli"
if [[ ! -f "$GOG_CREDS_DIR/credentials.json" ]]; then
    GOG_CREDS_DIR="${HOME}/.config/gogcli"
fi

if [[ ! -f "$GOG_CREDS_DIR/credentials.json" ]]; then
    echo "Error: Cannot find gog credentials." >&2
    exit 1
fi

# Build search queries for each label (include label IDs for API filtering)
SEARCH_QUERIES="["
first=true
for lbl in "${matching_labels[@]}"; do
    if [[ "$first" == true ]]; then
        first=false
    else
        SEARCH_QUERIES+=","
    fi
    SEARCH_QUERIES+="{\"label\":\"${lbl}\",\"label_id\":\"${label_ids[$lbl]}\",\"before\":\"${GMAIL_DATE}\"}"
done
SEARCH_QUERIES+="]"

# Run Python to search and delete
result=$(python3 - "$TOKEN_FILE" "$GOG_CREDS_DIR/credentials.json" "$SEARCH_QUERIES" "$CAN_DELETE" << 'PYEOF'
import json, sys
from datetime import datetime

token_file = sys.argv[1]
creds_file = sys.argv[2]
queries_json = sys.argv[3]
can_delete = sys.argv[4] == "true"

from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

with open(creds_file) as f:
    client = json.load(f)
with open(token_file) as f:
    token = json.load(f)

creds = Credentials(
    token=None,
    refresh_token=token["refresh_token"],
    token_uri="https://oauth2.googleapis.com/token",
    client_id=client["client_id"],
    client_secret=client["client_secret"],
)

service = build("gmail", "v1", credentials=creds)
queries = json.loads(queries_json)

import time

total_trashed = 0
total_failed = 0

# Loop until no more messages found (Gmail index is eventually consistent)
pass_num = 0
while True:
    pass_num += 1
    all_msg_ids = set()

    for query in queries:
        label = query["label"]
        label_id = query["label_id"]
        before_date = query["before"]

        if pass_num == 1:
            print(f"  Searching: {label} ({label_id}) before {before_date}")

        search_query = f"before:{before_date}"
        try:
            results = service.users().messages().list(
                userId="me",
                labelIds=[label_id],
                q=search_query,
                maxResults=500
            ).execute()

            messages = results.get("messages", [])
            for msg in messages:
                all_msg_ids.add(msg["id"])

            while "nextPageToken" in results:
                results = service.users().messages().list(
                    userId="me",
                    labelIds=[label_id],
                    q=search_query,
                    maxResults=500,
                    pageToken=results["nextPageToken"]
                ).execute()
                messages = results.get("messages", [])
                for msg in messages:
                    all_msg_ids.add(msg["id"])

        except Exception as e:
            print(f"    Error searching: {e}")

    if not all_msg_ids:
        break

    action = "deleting" if can_delete else "trashing"
    print(f"  Pass {pass_num}: found {len(all_msg_ids)} messages, {action}...")

    for msg_id in all_msg_ids:
        try:
            if can_delete:
                service.users().messages().delete(userId="me", id=msg_id).execute()
            else:
                service.users().messages().trash(userId="me", id=msg_id).execute()
            total_trashed += 1
            if total_trashed % 50 == 0:
                print(f"    Processed {total_trashed} so far...")
        except Exception as e:
            total_failed += 1

    # Brief pause for Gmail index to update
    time.sleep(2)

action = "DELETED" if can_delete else "TRASHED"
print(f"\n{action}={total_trashed}")
print(f"FAILED={total_failed}")
PYEOF
)

echo "$result"

# Parse counts (key is DELETED or TRASHED depending on scope)
deleted_count=$(echo "$result" | grep -E "^(DELETED|TRASHED)=" | cut -d= -f2)
failed_count=$(echo "$result" | grep "^FAILED=" | cut -d= -f2)

echo ""
echo "=== Summary ==="
if [[ "$CAN_DELETE" == "true" ]]; then
    echo "Messages permanently deleted: ${deleted_count:-0}"
else
    echo "Messages trashed: ${deleted_count:-0} (auto-deleted after 30 days)"
fi
if [[ "${failed_count:-0}" -gt 0 ]]; then
    echo "Messages failed: $failed_count"
fi
echo ""

echo "Done!"
```

### bins/gmail-labels.sh

```shell
#!/usr/bin/env bash
#
# gmail-labels.sh — List Gmail labels with message counts in a tree structure
#
# Usage: gmail-labels.sh [account-email]
#   account-email: Gmail address (defaults to $GMAIL_ACCOUNT env var)
#
set -euo pipefail

ACCOUNT="${1:-${GMAIL_ACCOUNT:-}}"

if [[ -z "$ACCOUNT" ]]; then
    echo "Error: No Gmail account specified." >&2
    echo "Usage: $0 <account-email>  OR  set GMAIL_ACCOUNT env var" >&2
    exit 1
fi

# Get all label names (skip header line), sorted
labels=$(gog gmail labels list --account "$ACCOUNT" --plain \
    | tail -n +2 \
    | cut -f2 \
    | sort)

# For each label, get message counts
while IFS= read -r label; do
    [[ -z "$label" ]] && continue

    # Fetch counts for this label
    info=$(gog gmail labels get "$label" --account "$ACCOUNT" --plain 2>/dev/null || true)

    total=$(echo "$info" | grep '^messages_total' | cut -f2)
    unread=$(echo "$info" | grep '^messages_unread' | cut -f2)

    total="${total:-0}"
    unread="${unread:-0}"

    # Skip labels with 0 total messages to keep output clean
    if [[ "$total" -eq 0 ]] 2>/dev/null; then
        continue
    fi

    if [[ "$unread" -gt 0 ]]; then
        printf "%s\t%s total\t%s unread\n" "$label" "$total" "$unread"
    else
        printf "%s\t%s total\n" "$label" "$total"
    fi
done <<< "$labels"
```

### bins/gmail-move-to-label.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# Gmail Move to Label - Interactive message filing via keyword search
# Usage: gmail-move-to-label.sh [gmail-account]

ACCOUNT="${1:-${GMAIL_ACCOUNT:-}}"

if [[ -z "$ACCOUNT" ]]; then
    echo "Error: No Gmail account specified" >&2
    echo "Usage: $0 <gmail-account>" >&2
    echo "Or set GMAIL_ACCOUNT environment variable" >&2
    exit 1
fi

# Colors for output
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

# Function to search for labels matching keywords
search_labels() {
    local keywords="$1"
    local all_labels
    
    echo -e "${BLUE}Searching for labels matching: ${keywords}${NC}" >&2
    
    # Get all labels
    all_labels=$(gog gmail labels list --account "$ACCOUNT" --plain 2>/dev/null | tail -n +2 | cut -f1)
    
    # Filter labels using case-insensitive grep with the keywords
    # Convert keywords to grep pattern (each word as optional match)
    local pattern
    pattern=$(echo "$keywords" | tr '[:upper:]' '[:lower:]' | sed 's/ /.*|.*/g')
    
    echo "$all_labels" | grep -i "$pattern" || true
}

# Function to list inbox messages
list_inbox_messages() {
    local max="${1:-50}"
    
    echo -e "${BLUE}Fetching inbox messages...${NC}" >&2
    
    # Search for messages in inbox
    gog gmail messages search "in:inbox" \
        --account "$ACCOUNT" \
        --max "$max" \
        --plain 2>/dev/null
}

# Function to move messages to a label
move_messages_to_label() {
    local label="$1"
    shift
    local message_ids=("$@")
    
    if [[ ${#message_ids[@]} -eq 0 ]]; then
        echo -e "${RED}No messages to move${NC}" >&2
        return 1
    fi
    
    echo -e "${BLUE}Moving ${#message_ids[@]} message(s) to label: ${label}${NC}" >&2
    
    # Add the target label and remove INBOX label
    gog gmail batch modify "${message_ids[@]}" \
        --add-labels "$label" \
        --remove-labels "INBOX" \
        --account "$ACCOUNT" 2>/dev/null
    
    echo -e "${GREEN}✓ Moved ${#message_ids[@]} message(s) to ${label}${NC}" >&2
}

# Function to undo move (restore to inbox, remove target label)
undo_move() {
    local label="$1"
    shift
    local message_ids=("$@")
    
    if [[ ${#message_ids[@]} -eq 0 ]]; then
        echo -e "${RED}No messages to undo${NC}" >&2
        return 1
    fi
    
    echo -e "${BLUE}Undoing move for ${#message_ids[@]} message(s)...${NC}" >&2
    
    # Remove target label and restore INBOX label
    gog gmail batch modify "${message_ids[@]}" \
        --remove-labels "$label" \
        --add-labels "INBOX" \
        --account "$ACCOUNT" 2>/dev/null
    
    echo -e "${GREEN}✓ Restored ${#message_ids[@]} message(s) to inbox${NC}" >&2
}

# Main workflow
echo -e "${BLUE}=== Gmail Move to Label ===${NC}"
echo -e "${BLUE}Account: ${ACCOUNT}${NC}"
echo ""

# Output format for agent consumption:
# STEP: <step-name>
# DATA: <json-or-tsv-data>
# PROMPT: <what-to-ask-user>

# Step 1: Ready to receive keywords
echo "STEP: READY"
echo "PROMPT: Enter keywords to search for target label (or 'quit' to exit)"
echo "STATUS: Awaiting user input for label search keywords"

# This script is designed to be called interactively by the agent
# The agent should:
# 1. Call with keywords: gmail-move-to-label.sh --search-labels "keywords"
# 2. Call to list inbox: gmail-move-to-label.sh --list-inbox
# 3. Call to move: gmail-move-to-label.sh --move "label" msg1 msg2 msg3
# 4. Call to undo: gmail-move-to-label.sh --undo "label" msg1 msg2 msg3

# Parse command-line action
ACTION="${2:-}"

case "$ACTION" in
    --search-labels)
        KEYWORDS="${3:-}"
        if [[ -z "$KEYWORDS" ]]; then
            echo "ERROR: No keywords provided" >&2
            exit 1
        fi
        
        MATCHES=$(search_labels "$KEYWORDS")
        
        if [[ -z "$MATCHES" ]]; then
            echo "STEP: NO_MATCHES"
            echo "PROMPT: No labels found matching '$KEYWORDS'. Enter new keywords or type 'abandon' to quit"
            exit 0
        fi
        
        echo "STEP: LABEL_MATCHES"
        echo "DATA:"
        echo "$MATCHES"
        echo "PROMPT: Select a label from the list above, or choose: [abandon] to quit, [new-search] to enter new keywords"
        ;;
        
    --list-inbox)
        MAX="${3:-50}"
        MESSAGES=$(list_inbox_messages "$MAX")
        
        if [[ -z "$MESSAGES" ]] || [[ $(echo "$MESSAGES" | wc -l) -le 1 ]]; then
            echo "STEP: NO_MESSAGES"
            echo "PROMPT: No messages in inbox"
            exit 0
        fi
        
        echo "STEP: INBOX_LIST"
        echo "DATA:"
        echo "$MESSAGES"
        echo "PROMPT: Select message IDs to move (space-separated), or type 'abandon' to quit"
        ;;
        
    --move)
        TARGET_LABEL="${3:-}"
        shift 3 || true
        MESSAGE_IDS=("$@")
        
        if [[ -z "$TARGET_LABEL" ]]; then
            echo "ERROR: No target label provided" >&2
            exit 1
        fi
        
        if [[ ${#MESSAGE_IDS[@]} -eq 0 ]]; then
            echo "ERROR: No message IDs provided" >&2
            exit 1
        fi
        
        move_messages_to_label "$TARGET_LABEL" "${MESSAGE_IDS[@]}"
        
        echo "STEP: MOVED"
        echo "DATA: {\"label\": \"$TARGET_LABEL\", \"count\": ${#MESSAGE_IDS[@]}, \"message_ids\": [\"${MESSAGE_IDS[*]}\"]}"
        echo "PROMPT: Messages moved to $TARGET_LABEL. Type 'undo' to reverse, or 'done' to finish"
        ;;
        
    --undo)
        TARGET_LABEL="${3:-}"
        shift 3 || true
        MESSAGE_IDS=("$@")
        
        if [[ -z "$TARGET_LABEL" ]]; then
            echo "ERROR: No target label provided" >&2
            exit 1
        fi
        
        if [[ ${#MESSAGE_IDS[@]} -eq 0 ]]; then
            echo "ERROR: No message IDs provided" >&2
            exit 1
        fi
        
        undo_move "$TARGET_LABEL" "${MESSAGE_IDS[@]}"
        
        echo "STEP: UNDONE"
        echo "DATA: {\"label\": \"$TARGET_LABEL\", \"count\": ${#MESSAGE_IDS[@]}}"
        echo "PROMPT: Move undone. Messages restored to inbox. Type 'done' to finish or start a new search"
        ;;
        
    *)
        echo "STEP: READY"
        echo "PROMPT: Enter keywords to search for target label, or type 'quit' to exit"
        ;;
esac
```

