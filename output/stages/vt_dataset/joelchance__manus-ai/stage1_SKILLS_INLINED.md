---
name: manus
description: Create and manage AI agent tasks via Manus API. Manus is an autonomous AI agent that can browse the web, use tools, and deliver complete work products.
homepage: https://manus.im
user-invocable: true
disable-model-invocation: true
metadata:
  clawdbot:
    emoji: "🤖"
    primaryEnv: MANUS_API_KEY
    requires:
      bins: [curl, jq]
      env: [MANUS_API_KEY]
---

# Manus AI Agent

Create tasks for Manus, an autonomous AI agent, and retrieve completed work products.

## Authentication

Set `MANUS_API_KEY` env var with your key from [manus.im](https://manus.im).

---

## Commands

All commands use `scripts/manus.sh`.

### Create a Task

```bash
{baseDir}/scripts/manus.sh create "Your task description here"
{baseDir}/scripts/manus.sh create "Deep research on topic" manus-1.6-max
```

Profiles: `manus-1.6` (default), `manus-1.6-lite` (fast), `manus-1.6-max` (thorough).

### Check Status

```bash
{baseDir}/scripts/manus.sh status <task_id>
```

Returns: `pending`, `running`, `completed`, or `failed`.

### Wait for Completion

```bash
{baseDir}/scripts/manus.sh wait <task_id>
{baseDir}/scripts/manus.sh wait <task_id> 300  # custom timeout in seconds
```

Polls until task completes or times out (default: 600s).

### Get Task Details

```bash
{baseDir}/scripts/manus.sh get <task_id>
```

Returns full task JSON including status and output.

### List Output Files

```bash
{baseDir}/scripts/manus.sh files <task_id>
```

Shows filename and download URL for each output file.

### Download Output Files

```bash
{baseDir}/scripts/manus.sh download <task_id>
{baseDir}/scripts/manus.sh download <task_id> ./output-folder
```

Downloads all output files to the specified directory (default: current directory).

### List Tasks

```bash
{baseDir}/scripts/manus.sh list
```

---

## Typical Workflow

1. **Create task**: `manus.sh create "your prompt"`
2. **Wait for completion**: `manus.sh wait <task_id>`
3. **Download results**: `manus.sh download <task_id>`

---

## Advanced API Features

For file attachments, webhooks, connectors, projects, multi-turn conversations, and interactive mode, see the full Manus API documentation:

- API Reference: https://open.manus.ai/docs
- Main Docs: https://manus.im/docs

---

## Security & Permissions

**What this skill does:**
- Sends task prompts to the Manus API at `api.manus.ai`
- Polls for task completion and downloads output files from Manus CDN
- API key is sent only in the `API_KEY` header to `api.manus.ai`

**What this skill does NOT do:**
- Does not upload local files (file upload is an advanced API feature not implemented in the bundled script)
- Does not register webhooks or connect external accounts
- Does not send your API key to any endpoint other than `api.manus.ai`
- Does not modify local system configuration
- Cannot be invoked autonomously by the agent (`disable-model-invocation: true`)
- You must explicitly trigger every Manus task

**Bundled scripts:** `scripts/manus.sh` (Bash — uses `curl` and `jq`)

Review `scripts/manus.sh` before first use to verify behavior.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "joelchance",
  "slug": "manus-ai",
  "displayName": "Manus AI Agent",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771621910597,
    "commit": "https://github.com/openclaw/skills/commit/cb51dded86ba5b84fda4bdffe1b5a9e3f8b773da"
  },
  "history": []
}
```

### scripts/manus.sh

```shell
#!/bin/bash
# Manus API helper script
# Usage: manus.sh <action> [args]

API_BASE="https://api.manus.ai/v1"

if [ -z "$MANUS_API_KEY" ]; then
  echo "Error: MANUS_API_KEY not set" >&2
  exit 1
fi

action="$1"
shift

case "$action" in
  create)
    # Create a task: manus.sh create "your prompt here" [profile]
    prompt="$1"
    profile="${2:-manus-1.6}"
    curl -s -X POST "$API_BASE/tasks" \
      -H "API_KEY: $MANUS_API_KEY" \
      -H "Content-Type: application/json" \
      -d "{\"prompt\": $(echo "$prompt" | jq -Rs .), \"agentProfile\": \"$profile\", \"taskMode\": \"agent\", \"createShareableLink\": false}"
    ;;
  
  get)
    # Get task: manus.sh get <task_id>
    task_id="$1"
    curl -s "$API_BASE/tasks/$task_id" \
      -H "API_KEY: $MANUS_API_KEY"
    ;;
  
  status)
    # Get task status only: manus.sh status <task_id>
    task_id="$1"
    curl -s "$API_BASE/tasks/$task_id" \
      -H "API_KEY: $MANUS_API_KEY" | jq -r '.status // "unknown"'
    ;;
  
  wait)
    # Wait for task completion: manus.sh wait <task_id> [timeout_seconds]
    task_id="$1"
    timeout="${2:-600}"
    elapsed=0
    interval=10
    
    while [ $elapsed -lt $timeout ]; do
      status=$(curl -s "$API_BASE/tasks/$task_id" -H "API_KEY: $MANUS_API_KEY" | jq -r '.status // "unknown"')
      
      if [ "$status" = "completed" ]; then
        echo "completed"
        exit 0
      elif [ "$status" = "failed" ]; then
        echo "failed"
        exit 1
      fi
      
      sleep $interval
      elapsed=$((elapsed + interval))
      echo "waiting... ($elapsed/$timeout sec, status: $status)" >&2
    done
    
    echo "timeout"
    exit 1
    ;;
  
  files)
    # List output files: manus.sh files <task_id>
    task_id="$1"
    curl -s "$API_BASE/tasks/$task_id" \
      -H "API_KEY: $MANUS_API_KEY" | jq -r '.output[]?.content[]? | select(.type == "output_file") | "\(.fileName)\t\(.fileUrl)"'
    ;;
  
  download)
    # Download output files: manus.sh download <task_id> [output_dir]
    task_id="$1"
    output_dir="${2:-.}"
    mkdir -p "$output_dir"
    
    curl -s "$API_BASE/tasks/$task_id" \
      -H "API_KEY: $MANUS_API_KEY" | jq -r '.output[]?.content[]? | select(.type == "output_file") | "\(.fileName)\t\(.fileUrl)"' | \
    while IFS=$'\t' read -r filename url; do
      if [ -n "$filename" ] && [ -n "$url" ]; then
        # Sanitize filename
        safe_name=$(echo "$filename" | tr -cd '[:alnum:]._-' | head -c 100)
        [ -z "$safe_name" ] && safe_name="output_file"
        echo "Downloading: $safe_name" >&2
        curl -sL "$url" -o "$output_dir/$safe_name"
        echo "$output_dir/$safe_name"
      fi
    done
    ;;
  
  list)
    # List tasks: manus.sh list
    curl -s "$API_BASE/tasks" \
      -H "API_KEY: $MANUS_API_KEY"
    ;;
  
  *)
    echo "Usage: manus.sh <command> [args]"
    echo ""
    echo "Commands:"
    echo "  create \"prompt\" [profile]  - Create a new task (default: manus-1.6)"
    echo "  get <task_id>              - Get full task details"
    echo "  status <task_id>           - Get task status (pending/running/completed/failed)"
    echo "  wait <task_id> [timeout]   - Wait for task completion (default: 600s)"
    echo "  files <task_id>            - List output files"
    echo "  download <task_id> [dir]   - Download all output files"
    echo "  list                       - List all tasks"
    echo ""
    echo "Profiles: manus-1.6 (default), manus-1.6-lite, manus-1.6-max"
    exit 1
    ;;
esac
```

