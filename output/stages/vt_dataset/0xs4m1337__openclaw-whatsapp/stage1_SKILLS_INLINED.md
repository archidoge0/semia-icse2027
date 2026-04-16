---
name: openclaw-whatsapp
description: WhatsApp bridge for OpenClaw — send/receive messages, auto-reply agents, QR pairing, message search, contact sync
---

# openclaw-whatsapp

WhatsApp bridge that connects OpenClaw agents to WhatsApp. Send messages, auto-reply to DMs with AI, search message history, and sync contacts — all from a single Go binary.

## Quick Reference

```bash
# Check status
openclaw-whatsapp status

# Send a message
openclaw-whatsapp send "NUMBER@s.whatsapp.net" "Your message"

# View logs (if running as service)
journalctl --user -u openclaw-whatsapp.service -f

# View worker logs
tail -f /tmp/openclaw-wa-agent/worker.log
```

## Full Setup (Self-Service)

Follow these steps to set up WhatsApp auto-reply from scratch.

### Step 1: Install the binary

```bash
curl -fsSL https://raw.githubusercontent.com/0xs4m1337/openclaw-whatsapp/main/install.sh | bash
```

Verify installation:
```bash
openclaw-whatsapp version
```

### Step 2: Find your openclaw binary path

```bash
which openclaw
# Example output: /home/USER/.nvm/versions/node/v22.22.0/bin/openclaw
```

Save this path — you'll need it in Step 4.

### Step 3: Install relay scripts

Copy scripts from this skill directory:

```bash
SKILL_DIR="$(dirname "$(realpath "$0")")"  # or use absolute path to skill

# Copy scripts
sudo cp "$SKILL_DIR/scripts/wa-notify.sh" /usr/local/bin/wa-notify.sh
sudo cp "$SKILL_DIR/scripts/wa-notify-worker.sh" /usr/local/bin/wa-notify-worker.sh
sudo chmod +x /usr/local/bin/wa-notify.sh /usr/local/bin/wa-notify-worker.sh
```

Or if running as agent, use the skill directory path directly:
```bash
cp ~/clawd/skills/openclaw-whatsapp/scripts/wa-notify.sh /usr/local/bin/
cp ~/clawd/skills/openclaw-whatsapp/scripts/wa-notify-worker.sh /usr/local/bin/
chmod +x /usr/local/bin/wa-notify.sh /usr/local/bin/wa-notify-worker.sh
```

### Step 4: Configure the worker script

Edit `/usr/local/bin/wa-notify-worker.sh` and update the PATH line with your openclaw binary path from Step 2:

```bash
# Find this line near the top:
export PATH="/home/oussama/.nvm/versions/node/v22.22.0/bin:$PATH"

# Change it to your actual path:
export PATH="/home/YOUR_USER/.nvm/versions/node/vXX.XX.X/bin:$PATH"
```

Also update the worker script path in `/usr/local/bin/wa-notify.sh`:
```bash
# Find this line near the bottom:
nohup /home/oussama/dev/openclaw-whatsapp/scripts/wa-notify-worker.sh

# Change to:
nohup /usr/local/bin/wa-notify-worker.sh
```

### Step 5: Create config file

```bash
mkdir -p ~/.openclaw-whatsapp
cat > ~/.openclaw-whatsapp/config.yaml << 'EOF'
port: 8555
data_dir: ~/.openclaw-whatsapp
auto_reconnect: true
reconnect_interval: 30s
log_level: info

agent:
  enabled: true
  mode: "command"
  command: "/usr/local/bin/wa-notify.sh '{name}' '{message}' '{chat_jid}' '{message_id}'"
  ignore_from_me: true
  dm_only: true
  timeout: 30s
  system_prompt: |
    You are a helpful WhatsApp assistant. Be concise and natural.
EOF
```

### Step 6: Create systemd service (recommended)

```bash
mkdir -p ~/.config/systemd/user

cat > ~/.config/systemd/user/openclaw-whatsapp.service << 'EOF'
[Unit]
Description=OpenClaw WhatsApp Bridge
After=network.target

[Service]
Type=simple
ExecStart=/usr/local/bin/openclaw-whatsapp start -c %h/.openclaw-whatsapp/config.yaml
Restart=always
RestartSec=5

[Install]
WantedBy=default.target
EOF

systemctl --user daemon-reload
systemctl --user enable openclaw-whatsapp.service
systemctl --user start openclaw-whatsapp.service
```

### Step 7: Link WhatsApp

1. Check bridge is running: `openclaw-whatsapp status`
2. Open QR page: `http://localhost:8555/qr`
3. On your phone: WhatsApp → Settings → Linked Devices → Link a Device
4. Scan the QR code

### Step 8: Test

Send a WhatsApp message to the linked number from another phone. Check:
```bash
# Bridge logs
journalctl --user -u openclaw-whatsapp.service -n 20

# Worker logs
cat /tmp/openclaw-wa-agent/worker.log
```

## Architecture

```
WhatsApp DM → Bridge → wa-notify.sh (enqueue)
  → wa-notify-worker.sh (background, file-locked)
  → Fetches last 10 messages for context
  → openclaw agent (processes message)
  → openclaw-whatsapp send <JID> <reply>
  → WhatsApp reply sent
```

Key features:
- **Fast enqueue** — bridge doesn't wait for agent processing
- **Deduplication** — message IDs tracked to prevent double-replies
- **Single worker** — file-locked, sequential processing, no race conditions
- **Crash resilience** — queue persists across restarts

## Customizing System Prompt

Edit `~/.openclaw-whatsapp/config.yaml` and update the `system_prompt` field:

```yaml
agent:
  system_prompt: |
    You are a sales assistant for Acme Corp.
    Be friendly and professional.
    When someone wants to book a demo:
    - Book via: mcporter call composio.GOOGLECALENDAR_CREATE_EVENT ...
    - Notify team via: message action=send channel=telegram target=CHAT_ID ...
```

Restart after changes:
```bash
systemctl --user restart openclaw-whatsapp.service
```

## Allowlist / Blocklist

Restrict which numbers the agent responds to:

```yaml
agent:
  allowlist: ["971586971337"]  # only these (empty = all)
  blocklist: ["spammer123"]     # never these
```

## CLI Reference

```bash
openclaw-whatsapp start [-c config.yaml]  # Start the bridge
openclaw-whatsapp status [--addr URL]      # Check connection status
openclaw-whatsapp send NUMBER MESSAGE      # Send a message
openclaw-whatsapp stop                     # Stop the bridge
openclaw-whatsapp version                  # Print version
```

## Troubleshooting

| Problem | Solution |
|---------|----------|
| QR expired | Refresh http://localhost:8555/qr — auto-refreshes every 3s |
| Bridge disconnected | `openclaw-whatsapp status`; auto-reconnects by default |
| Agent not replying | Check `/tmp/openclaw-wa-agent/worker.log` for errors |
| "stream replaced" errors | Multiple bridge instances — ensure only one runs (`systemctl --user status openclaw-whatsapp` + `pgrep openclaw-whatsapp`) |
| "openclaw: not found" | Edit wa-notify-worker.sh PATH to include openclaw binary |
| "not logged in" | Scan QR again — session expired |

## Files

| Path | Description |
|------|-------------|
| `~/.openclaw-whatsapp/config.yaml` | Bridge configuration |
| `~/.openclaw-whatsapp/messages.db` | SQLite message store |
| `~/.openclaw-whatsapp/sessions/` | WhatsApp session data |
| `/tmp/openclaw-wa-agent/queue.jsonl` | Message queue |
| `/tmp/openclaw-wa-agent/worker.log` | Worker logs |
| `/tmp/openclaw-wa-agent/seen_message_ids.txt` | Deduplication list |

## API Endpoints

| Method | Path | Description |
|--------|------|-------------|
| `GET` | `/status` | Connection status |
| `GET` | `/qr` | QR code page |
| `POST` | `/send/text` | Send message `{"to": "...", "message": "..."}` |
| `GET` | `/chats` | List all chats |
| `GET` | `/chats/{jid}/messages?limit=10` | Messages for a chat |
| `GET` | `/messages/search?q=keyword` | Full-text search |

See [references/api-reference.md](references/api-reference.md) for full API docs.

## [Additional Markdown]

### references/api-reference.md

# openclaw-whatsapp API Reference

Base URL: `http://localhost:8555`

## Status & Auth

### GET /status
Connection status, uptime, and version.

### GET /qr
QR code web page for WhatsApp device linking. Auto-refreshes every 3s.

### GET /qr/data
QR code as base64 PNG in JSON: `{"qr": "data:image/png;base64,..."}`

### POST /logout
Unlink the WhatsApp device.

## Messaging

### POST /send/text
Send a text message.
```json
{"to": "+971558762351", "message": "Hello!"}
```

### POST /send/file
Send a file (multipart form data).
- `file` — the file
- `to` — recipient phone number
- `caption` — optional caption

### POST /reply
Agent reply endpoint. Used by agents to send replies back through WhatsApp.
```json
{
  "to": "971558762351@s.whatsapp.net",
  "message": "Hello!",
  "quote_message_id": "ABC123"
}
```
- `to` (required) — recipient JID
- `message` (required) — reply text
- `quote_message_id` (optional) — message ID to quote-reply

## Messages

### GET /messages?chat=JID&limit=50
Get messages for a chat. Parameters:
- `chat` — JID of the chat
- `limit` — max messages to return (default 50)

### GET /messages/search?q=keyword
Full-text search across all messages using SQLite FTS5.

### GET /chats
List all chats with their last message.

### GET /chats/{jid}/messages
Get messages for a specific chat by JID. Supports `?limit=N`.

## Contacts

### GET /contacts
List all synced contacts with names and phone numbers.

## Webhook Payload

When `webhook_url` is configured, incoming messages are POSTed as:

```json
{
  "from": "971558762351@s.whatsapp.net",
  "name": "Sam",
  "message": "Hey!",
  "timestamp": 1708387200,
  "type": "text",
  "media_url": "",
  "chat_type": "dm",
  "group_name": "",
  "message_id": "ABC123"
}
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "0xs4m1337",
  "slug": "openclaw-whatsapp",
  "displayName": "OpenClaw WhatsApp",
  "latest": {
    "version": "0.3.0",
    "publishedAt": 1771703554964,
    "commit": "https://github.com/openclaw/skills/commit/7dda1faa7ab1ba00ab36987726827e4809d07ea0"
  },
  "history": []
}
```

### scripts/wa-notify-worker.sh

```shell
#!/bin/bash
# Queue worker for WhatsApp -> OpenClaw auto-replies.
set -u

# Ensure PATH includes node/openclaw binaries
# Override with OC_WA_OPENCLAW_PATH if openclaw is in a non-standard location
if [ -n "${OC_WA_OPENCLAW_PATH:-}" ]; then
  export PATH="$OC_WA_OPENCLAW_PATH:$PATH"
elif [ -d "$HOME/.nvm/versions/node" ]; then
  # Auto-detect nvm node path
  NODE_BIN=$(ls -d "$HOME"/.nvm/versions/node/*/bin 2>/dev/null | tail -1)
  [ -n "$NODE_BIN" ] && export PATH="$NODE_BIN:$PATH"
fi

# Verify openclaw is available
if ! command -v openclaw &>/dev/null; then
  echo "[$(date -Iseconds)] ERROR: openclaw not found in PATH. Set OC_WA_OPENCLAW_PATH." >> "${OC_WA_AGENT_DATA_DIR:-/tmp/openclaw-wa-agent}/worker.log"
  exit 1
fi

DATA_DIR="${OC_WA_AGENT_DATA_DIR:-/tmp/openclaw-wa-agent}"
QUEUE="$DATA_DIR/queue.jsonl"
LOCK="$DATA_DIR/worker.lock"
LOG_FILE="$DATA_DIR/worker.log"
mkdir -p "$DATA_DIR"
touch "$QUEUE" "$LOCK" "$LOG_FILE"

process_one() {
  local line="$1"

  local name msg jid message_id system_prompt
  name=$(python3 -c 'import json,sys; print(json.loads(sys.argv[1]).get("name","Unknown"))' "$line" 2>/dev/null)
  msg=$(python3 -c 'import json,sys; print(json.loads(sys.argv[1]).get("message",""))' "$line" 2>/dev/null)
  jid=$(python3 -c 'import json,sys; print(json.loads(sys.argv[1]).get("jid",""))' "$line" 2>/dev/null)
  message_id=$(python3 -c 'import json,sys; print(json.loads(sys.argv[1]).get("message_id",""))' "$line" 2>/dev/null)
  system_prompt=$(python3 -c 'import json,sys; print(json.loads(sys.argv[1]).get("system_prompt",""))' "$line" 2>/dev/null)

  [ -z "$jid" ] && return 0

  local history
  history=$(curl -s "http://localhost:8555/chats/${jid}/messages?limit=10" | python3 - <<'PY'
import json,sys
try:
    data=json.loads(sys.stdin.read())
except Exception:
    print("")
    raise SystemExit
lines=[]
for m in reversed(data if isinstance(data,list) else []):
    sender="You" if not m.get("from") else "Customer"
    content=(m.get("content") or "").strip().replace("\n"," ")
    if content:
        lines.append(f"{sender}: {content}")
print("\n".join(lines[-10:]))
PY
  )

  local sid
  sid="wa-auto-$(printf '%s' "$jid" | sha1sum | awk '{print $1}' | cut -c1-12)"

  local prompt
  prompt=$(cat <<EOF
$system_prompt

You are replying to a WhatsApp contact.
Contact name: $name
Contact JID: $jid
Message ID: $message_id

Recent conversation (latest 10):
$history

Latest incoming message:
"$msg"

Task:
1) Write a concise, natural reply.
2) Send it by executing exactly:
   openclaw-whatsapp send "$jid" "<your reply>"
3) After sending, stop.
Do not call cron.add. Do not spawn background loops.
EOF
)

  # Hard timeout avoids stuck workers.
  timeout 45s openclaw agent \
    --agent main \
    --session-id "$sid" \
    --message "$prompt" \
    --timeout 35 \
    --json \
    >>"$LOG_FILE" 2>&1 || echo "[$(date -Iseconds)] Agent failed for $jid" >> "$LOG_FILE"
}

# Single worker globally.
exec 9>"$LOCK"
flock -n 9 || exit 0

while true; do
  line=$(head -n 1 "$QUEUE")
  [ -z "$line" ] && break

  tail -n +2 "$QUEUE" > "$QUEUE.tmp" && mv "$QUEUE.tmp" "$QUEUE"
  process_one "$line"
done

exit 0
```

### scripts/wa-notify.sh

```shell
#!/bin/bash
# WhatsApp -> OpenClaw relay (safe mode)
# Enqueue fast, process with single detached worker.
# Args: name, message, chat_jid, message_id(optional)

set -u

NAME="${1:-Unknown}"
MSG="${2:-}"
JID="${3:-}"
MESSAGE_ID="${4:-}"
SYSTEM_PROMPT="${OC_WA_SYSTEM_PROMPT:-You are a helpful WhatsApp assistant. Be concise and natural.}"

[ -z "$JID" ] && exit 0
[ -z "$MSG" ] && exit 0

DATA_DIR="${OC_WA_AGENT_DATA_DIR:-/tmp/openclaw-wa-agent}"
QUEUE="$DATA_DIR/queue.jsonl"
SEEN_IDS="$DATA_DIR/seen_message_ids.txt"
mkdir -p "$DATA_DIR"
touch "$QUEUE" "$SEEN_IDS"

# Dedupe by message id (if provided)
if [ -n "$MESSAGE_ID" ]; then
  if grep -Fqx "$MESSAGE_ID" "$SEEN_IDS" 2>/dev/null; then
    exit 0
  fi
  echo "$MESSAGE_ID" >> "$SEEN_IDS"
  tail -n 5000 "$SEEN_IDS" > "$SEEN_IDS.tmp" && mv "$SEEN_IDS.tmp" "$SEEN_IDS"
fi

# Append one JSON event to queue.
python3 - "$NAME" "$MSG" "$JID" "$MESSAGE_ID" "$SYSTEM_PROMPT" >> "$QUEUE" <<'PY'
import json,sys,time
name,msg,jid,message_id,system_prompt = sys.argv[1:]
print(json.dumps({
  "ts": int(time.time()),
  "name": name,
  "message": msg,
  "jid": jid,
  "message_id": message_id,
  "system_prompt": system_prompt,
}, ensure_ascii=False))
PY

# Detach worker. It self-locks, so parallel launches are safe.
# Worker path: configurable via OC_WA_WORKER_PATH, or same directory as this script
WORKER_PATH="${OC_WA_WORKER_PATH:-$(dirname "$(realpath "$0")")/wa-notify-worker.sh}"
[ ! -x "$WORKER_PATH" ] && WORKER_PATH="/usr/local/bin/wa-notify-worker.sh"
nohup "$WORKER_PATH" >/dev/null 2>&1 &

exit 0
```

