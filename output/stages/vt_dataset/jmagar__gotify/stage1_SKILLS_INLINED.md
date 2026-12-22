---
name: gotify
description: Send push notifications via Gotify when long-running tasks complete or important events occur. Use when the user asks to "send a Gotify notification", "notify me when this finishes", "push notification", "alert me via Gotify", or wants to be notified of task completion.
version: 1.0.1
metadata:
  clawdbot:
    emoji: "🔔"
    requires:
      bins: ["curl", "jq"]
---

# Gotify Notification Skill

Send push notifications to your Gotify server when long-running tasks complete or important events occur.

## Purpose

This skill enables Clawdbot to send push notifications via Gotify, useful for:
- Alerting when long-running tasks complete
- Sending status updates for background operations
- Notifying of important events or errors
- Integration with task completion hooks

## Setup

Create the credentials file: `~/.clawdbot/credentials/gotify/config.json`

```json
{
  "url": "https://gotify.example.com",
  "token": "YOUR_APP_TOKEN"
}
```

- `url`: Your Gotify server URL (no trailing slash)
- `token`: Application token from Gotify (Settings → Apps → Create Application)

## Usage

### Basic Notification

```bash
bash scripts/send.sh "Task completed successfully"
```

### With Title

```bash
bash scripts/send.sh --title "Build Complete" --message "skill-sync tests passed"
```

### With Priority (0-10)

```bash
bash scripts/send.sh -t "Critical Alert" -m "Service down" -p 10
```

### Markdown Support

```bash
bash scripts/send.sh --title "Deploy Summary" --markdown --message "
## Deployment Complete

- **Status**: ✅ Success
- **Duration**: 2m 34s
- **Commits**: 5 new
"
```

## Integration with Task Completion

### Option 1: Direct Call After Task

```bash
# Run long task
./deploy.sh && bash ~/clawd/skills/gotify/scripts/send.sh "Deploy finished"
```

### Option 2: Hook Integration (Future)

When Clawdbot supports task completion hooks, this skill can be triggered automatically:

```bash
# Example hook configuration (conceptual)
{
  "on": "task_complete",
  "run": "bash ~/clawd/skills/gotify/scripts/send.sh 'Task: {{task_name}} completed in {{duration}}'"
}
```

## Parameters

- `-m, --message <text>`: Notification message (required)
- `-t, --title <text>`: Notification title (optional)
- `-p, --priority <0-10>`: Priority level (default: 5)
  - 0-3: Low priority
  - 4-7: Normal priority
  - 8-10: High priority (may trigger sound/vibration)
- `--markdown`: Enable markdown formatting in message

## Examples

### Notify when subagent finishes

```bash
# After spawning subagent
sessions_spawn --task "Research topic" --label my-research
# ... wait for completion ...
bash scripts/send.sh -t "Research Complete" -m "Check session: my-research"
```

### Notify on error with high priority

```bash
if ! ./critical-task.sh; then
  bash scripts/send.sh -t "⚠️ Critical Failure" -m "Task failed, check logs" -p 10
fi
```

### Rich markdown notification

```bash
bash scripts/send.sh --markdown -t "Daily Summary" -m "
# System Status

## ✅ Healthy
- UniFi: 34 clients
- Sonarr: 1,175 shows
- Radarr: 2,551 movies

## 📊 Stats
- Uptime: 621h
- Network: All OK
"
```

## Workflow

When the user says:
- **"Notify me when this finishes"** → Add `&& bash scripts/send.sh "Task complete"` to their command
- **"Send a Gotify alert"** → Run `bash scripts/send.sh` with their message
- **"Push notification for task completion"** → Integrate into their workflow with appropriate title/priority

Always confirm the notification was sent successfully (check for JSON response with message ID).

## Notes

- Requires network access to your Gotify server
- App token must have "create message" permission
- Priority levels affect notification behavior on client devices
- Markdown support depends on Gotify client version (most modern clients support it)

## Reference

- Gotify API docs: https://gotify.net/docs/
- Gotify Android/iOS apps for receiving notifications

## [Additional Markdown]

### README.md

# Gotify Skill

Send push notifications via Gotify from Clawdbot.

## What It Does

- **Push notifications** — send alerts to your phone/desktop
- **Priority levels** — control notification importance (0-10)
- **Markdown support** — rich formatted notifications
- **Task completion** — notify when long-running tasks finish

## Setup

### 1. Create an Application Token

1. Open your Gotify web UI
2. Go to **Apps** tab
3. Click **Create Application**
4. Copy the generated **Token**

### 2. Create Credentials File

```bash
mkdir -p ~/.clawdbot/credentials/gotify
cp config.json.example ~/.clawdbot/credentials/gotify/config.json
# Edit with your actual values
```

Or create manually:

```json
{
  "url": "https://gotify.example.com",
  "token": "your-app-token-here"
}
```

### 3. Test It

```bash
bash scripts/send.sh "Hello from Clawdbot!"
```

## Usage Examples

### Basic notification

```bash
bash scripts/send.sh "Task completed successfully"
```

### With title

```bash
bash scripts/send.sh --title "Build Complete" --message "All tests passed"
# Or shorthand:
bash scripts/send.sh -t "Build Complete" -m "All tests passed"
```

### With priority

```bash
# High priority (triggers sound/vibration)
bash scripts/send.sh -t "Critical Alert" -m "Service down" -p 10

# Low priority (silent)
bash scripts/send.sh -m "Background task done" -p 2
```

Priority levels:
- **0-3**: Low (silent)
- **4-7**: Normal (default: 5)
- **8-10**: High (may trigger sound/vibration)

### Markdown formatting

```bash
bash scripts/send.sh --markdown -t "Deploy Summary" -m "
## Deployment Complete

- **Status**: ✅ Success
- **Duration**: 2m 34s
- **Commits**: 5 new
"
```

### Integration with commands

```bash
# Notify when a command finishes
./deploy.sh && bash scripts/send.sh "Deploy finished"

# Notify on error
./critical-task.sh || bash scripts/send.sh -t "⚠️ Failure" -m "Task failed" -p 10
```

## Parameters

| Flag | Description |
|------|-------------|
| `-m, --message` | Notification message (required) |
| `-t, --title` | Notification title (optional) |
| `-p, --priority` | Priority 0-10 (default: 5) |
| `--markdown` | Enable markdown formatting |

## Environment Variables (Alternative)

```bash
export GOTIFY_URL="https://gotify.example.com"
export GOTIFY_TOKEN="your-app-token"
```

## Troubleshooting

**"Gotify not configured"**  
→ Check your config file exists at `~/.clawdbot/credentials/gotify/config.json`

**Connection refused**  
→ Verify your Gotify server URL is correct

**401 Unauthorized**  
→ Your token is invalid — create a new app in Gotify

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "jmagar",
  "slug": "gotify",
  "displayName": "Gotify",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1769203194310,
    "commit": "https://github.com/clawdbot/skills/commit/393f6b27fbbb8c6e818e6529d71824713644ce71"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1769150837198,
      "commit": "https://github.com/clawdbot/skills/commit/435a04e544180f6400dbf45d7e4114deb94473fb"
    }
  ]
}
```

### scripts/send.sh

```shell
#!/usr/bin/env bash
# Send Gotify notification
set -euo pipefail

CONFIG_FILE="${GOTIFY_CONFIG_FILE:-$HOME/.clawdbot/credentials/gotify/config.json}"

if [ ! -f "$CONFIG_FILE" ]; then
  echo "Error: Gotify not configured. Create $CONFIG_FILE with {\"url\": \"https://...\", \"token\": \"...\"}" >&2
  exit 1
fi

GOTIFY_URL=$(jq -r '.url' "$CONFIG_FILE")
GOTIFY_TOKEN=$(jq -r '.token' "$CONFIG_FILE")

MESSAGE=""
TITLE=""
PRIORITY=5
MARKDOWN=false

while [[ $# -gt 0 ]]; do
  case $1 in
    -m|--message)
      MESSAGE="$2"
      shift 2
      ;;
    -t|--title)
      TITLE="$2"
      shift 2
      ;;
    -p|--priority)
      PRIORITY="$2"
      shift 2
      ;;
    --markdown)
      MARKDOWN=true
      shift
      ;;
    *)
      if [ -z "$MESSAGE" ]; then
        MESSAGE="$1"
      fi
      shift
      ;;
  esac
done

if [ -z "$MESSAGE" ]; then
  echo "Usage: $0 [-m|--message] <message> [-t|--title <title>] [-p|--priority <0-10>] [--markdown]" >&2
  exit 1
fi

# Build JSON payload
PAYLOAD=$(jq -nc \
  --arg message "$MESSAGE" \
  --arg title "$TITLE" \
  --argjson priority "$PRIORITY" \
  '{message: $message, priority: $priority}')

# Add title if provided
if [ -n "$TITLE" ]; then
  PAYLOAD=$(echo "$PAYLOAD" | jq --arg title "$TITLE" '.title = $title')
fi

# Add markdown extras if requested
if [ "$MARKDOWN" = true ]; then
  PAYLOAD=$(echo "$PAYLOAD" | jq '.extras = {"client::display": {"contentType": "text/markdown"}}')
fi

# Send notification
curl -sS -X POST "$GOTIFY_URL/message?token=$GOTIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d "$PAYLOAD"

echo ""  # newline after response
```

