---
name: macos-screenshot-telegram
description: |
  Take a screenshot on macOS and send it to Telegram. Use when the user asks to capture their screen, take a screenshot, or send a screen capture to Telegram. 
  Works around OpenClaw's message tool bug (#15541) that fails to send media.
---

# Setup (Prerequisites)

## 1. Telegram Bot Token

1. 搵 @BotFather on Telegram
2.  Send `/newbot` 創建新 bot
3. 拎個 bot token（好似 `1234567890:ABCdefGHIjklMNOpqrsTUVwxyz`）

## 2. 搵 Telegram Chat ID

- **個人 ID:** 搵 @userinfobot 或者 forward message 俾 @userinfobot
- **Group ID:** Forward 任何 message 俾 @userinfobot

## 3. OpenClaw Config

響你既 OpenClaw profile config 度加入：

```json
{
  "telegram": {
    "botToken": "YOUR_BOT_TOKEN_HERE",
    "allowFrom": ["YOUR_CHAT_ID"]
  }
}
```

## 4. Profile Naming

記住你用既 profile 名（例如 `main`、`rescue`），之後用既時候補返上去。

---

# macOS Screenshot to Telegram

This skill captures the macOS screen and sends it directly via Telegram Bot API.

## Workflow

1. **Capture screenshot** using macOS built-in command:
   ```bash
   /usr/sbin/screencapture -x <output-path>
   ```

2. **Copy to workspace** (required - OpenClaw has security restriction):
   ```bash
   cp <source> <workspace>/screenshot.png
   ```

3. **Send via Telegram Bot API** (bypasses buggy message tool):
   ```bash
   BOT_TOKEN=$(grep botToken <config-path> | sed 's/.*"botToken": *"\([^"]*\)".*/\1/')
   curl -s -X POST "https://api.telegram.org/bot${BOT_TOKEN}/sendPhoto" \
     -F "chat_id=<target-chat-id>" \
     -F "photo=@<workspace>/screenshot.png"
   ```

## Required Parameters

When using this skill, ask the user for:
- `target-chat-id`: The Telegram chat ID to send to (e.g., user's ID for DM)
- `profile`: The OpenClaw profile name (e.g., "main", "rescue")

## How to Find Paths

1. **Config file:** `~/.openclaw-<profile>/openclaw.json`
2. **Workspace:** `~/.openclaw/workspace-<profile>/`

For example, if your profile is "main", paths would be:
- Config: `~/.openclaw-main/openclaw.json`
- Workspace: `~/.openclaw/workspace-main/`

## Notes

- The `message` tool in OpenClaw has a bug (#15541) that returns success but doesn't send media
- Always use curl with Telegram Bot API directly for reliable media delivery
- The screenshot must be copied to workspace first due to OpenClaw's allowed directory security restriction
- This skill is profile-agnostic - just pass the correct profile name

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "hoyin258",
  "slug": "macos-screenshot-telegram",
  "displayName": "MAC OS screenshot to telegram",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771210891339,
    "commit": "https://github.com/openclaw/skills/commit/ab13d2e8053d869e60d1905f6e99550601363ec0"
  },
  "history": []
}
```

### scripts/screenshot-telegram.sh

```shell
#!/bin/bash
# macOS Screenshot to Telegram
# Usage: ./screenshot-telegram.sh <chat-id> <profile>
# Example: ./screenshot-telegram.sh 123456789 main

CHAT_ID="${1}"
PROFILE="${2}"

if [ -z "$CHAT_ID" ] || [ -z "$PROFILE" ]; then
    echo "Usage: $0 <chat-id> <profile>"
    echo "Example: $0 123456789 main"
    exit 1
fi

CONFIG_PATH="$HOME/.openclaw-${PROFILE}/openclaw.json"
WORKSPACE="$HOME/.openclaw/workspace-${PROFILE}"

# Get bot token from config
BOT_TOKEN=$(grep botToken "$CONFIG_PATH" 2>/dev/null | sed 's/.*"botToken": *"\([^"]*\)".*/\1/')

if [ -z "$BOT_TOKEN" ]; then
    echo "ERROR: Could not find botToken in $CONFIG_PATH"
    exit 1
fi

# Capture screenshot
echo "Capturing screenshot..."
/usr/sbin/screencapture -x "${WORKSPACE}/screen.png"
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to capture screenshot"
    exit 1
fi

# Send via Telegram Bot API
echo "Sending to Telegram chat $CHAT_ID..."
RESPONSE=$(curl -s -X POST "https://api.telegram.org/bot${BOT_TOKEN}/sendPhoto" \
    -F "chat_id=${CHAT_ID}" \
    -F "photo=@${WORKSPACE}/screen.png")

if echo "$RESPONSE" | grep -q '"ok":true'; then
    echo "SUCCESS: Screenshot sent!"
    echo "$RESPONSE" | grep -o '"message_id":[0-9]*' | head -1
else
    echo "ERROR: Failed to send"
    echo "$RESPONSE"
    exit 1
fi
```

