---
name: telegram-groupchat-setup
description: >
  Configure a MoltBot agent to participate in a Telegram group chat.
  Automates adding the group to the allowlist, setting mention patterns,
  and configuring sender permissions — all via a single gateway config patch.
  Use when the user wants to set up their bot in a Telegram group,
  enable cross-bot communication, or configure group mention gating.

---

# Telegram Group Chat Setup

Automate the configuration needed for a MoltBot agent to work in a Telegram group.

## What this skill does

1. Adds a Telegram group to the gateway allowlist with `requireMention: true`
2. Configures `groupAllowFrom` with specified user IDs / @usernames
3. Auto-detects the bot's name and @username via the Telegram Bot API
4. Sets `mentionPatterns` so the bot responds to its name and @username
5. Applies the config patch and restarts the gateway

## Prerequisites (manual steps)

Before running this skill, the user must:

1. **Create the Telegram group** and **add the bot** to it
2. **Disable privacy mode** in @BotFather:
   `/mybots` → select bot → Bot Settings → Group Privacy → Turn off
   (See `references/telegram-privacy-mode.md` for details)
3. Know the **group ID** (negative number for Telegram groups)
4. Know the **user IDs or @usernames** of people allowed to trigger the bot

## Usage

The user provides:
- `group_id`: Telegram group ID (e.g., `-1001234567890`)
- `allowed_users`: List of Telegram user IDs or @usernames who can trigger the bot

Example prompt:
> "Set up my bot in Telegram group -1001234567890. Allow users 123456789 and @some_user to ping me."

## Implementation Steps

### Step 1: Detect bot info

Run the detection script to get the bot's name and username:

```bash
bash skills/groupchat-setup/scripts/detect_bot_info.sh
```

This reads the bot token from the gateway config and returns the bot's `name` and `username`.
If the script is unavailable, extract the bot token from `channels.telegram.botToken` in the
gateway config and call `https://api.telegram.org/bot<TOKEN>/getMe`.

### Step 2: Build mention patterns

From the detected bot info, construct mention patterns:
- `@<username>` (e.g., `@my_awesome_bot`)
- `<name>` lowercase (e.g., `mybot`)
- `@<name>` lowercase (e.g., `@mybot`)

Remove duplicates. Patterns are case-insensitive regexes.

### Step 3: Apply config patch

Use the `gateway` tool with `action: "config.patch"` to apply:

```json
{
  "channels": {
    "telegram": {
      "groups": {
        "<group_id>": {
          "requireMention": true
        }
      },
      "groupAllowFrom": ["<user1>", "<user2>"]
    }
  },
  "messages": {
    "groupChat": {
      "mentionPatterns": ["@bot_username", "bot_name", "@bot_name"]
    }
  }
}
```

**Important:** If `groupAllowFrom` or `mentionPatterns` already have values, merge them
(do not overwrite). Read the current config first with `gateway action: "config.get"`,
merge arrays, then patch.

### Step 4: Confirm

After the gateway restarts, send a test message to the group confirming the setup:

> "✅ Bot configured for this group! I'll respond when someone mentions my name. Allowed users: [list]."

## Notes

- `requireMention: true` means the bot only responds when explicitly mentioned — it won't spam every message.
- `groupAllowFrom` restricts which senders can trigger the bot. Without it, messages from unknown senders may be dropped.
- `groupPolicy: "allowlist"` is the Telegram default — only explicitly listed groups are active.
- Privacy mode is a Telegram-side setting that cannot be changed via API. The user must do this in @BotFather.
- For multi-bot groups (e.g., two MoltBot agents), each bot must run this setup independently on its own gateway.

## [Additional Markdown]

### references/telegram-privacy-mode.md

# Telegram Bot Privacy Mode

## What is it?

Privacy mode controls whether a bot receives ALL messages in a group or only specific ones.

- **ON (default):** Bot receives only messages that @mention it, replies to its messages, or commands (/).
- **OFF:** Bot receives all messages in the group.

## Why disable it?

With privacy mode ON, the bot cannot see conversational context. If users mention the bot by name (e.g., "Hey Botname") instead of using @username, the message won't be delivered at all.

With privacy mode OFF + `requireMention: true` in MoltBot config, the bot sees all messages (for context) but only responds when mentioned. Best of both worlds.

## How to disable

1. Open Telegram, message **@BotFather**
2. Send `/mybots`
3. Select your bot
4. Tap **Bot Settings**
5. Tap **Group Privacy**
6. Tap **Turn off**

BotFather confirms: "Privacy mode is **disabled** for [bot]."

## Important notes

- This is a Telegram-side setting — cannot be changed via API
- After changing, you may need to **re-add the bot** to existing groups for the change to take effect
- Privacy mode is per-bot, not per-group
- Disabling privacy mode does NOT make the bot respond to everything — MoltBot's `requireMention` controls that


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "arekqq",
  "slug": "tg-groupchat-setup",
  "displayName": "Telegram Group Chat Setup",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770157402879,
    "commit": "https://github.com/clawdbot/skills/commit/4851810232aebd8aa57e015ec358b67092ed2ca3"
  },
  "history": []
}
```

### scripts/detect_bot_info.sh

```shell
#!/bin/bash
# detect_bot_info.sh — Detect Telegram bot name and username from gateway config
# Output: JSON with "name" and "username" fields
# Requires: curl, python3 (for JSON parsing)

set -euo pipefail

CONFIG_PATH="${CLAWDBOT_CONFIG_PATH:-$HOME/.clawdbot/moltbot.json}"

if [ ! -f "$CONFIG_PATH" ]; then
  echo '{"error": "Config file not found at '"$CONFIG_PATH"'"}' >&2
  exit 1
fi

# Extract bot token from config
BOT_TOKEN=$(python3 -c "
import json, sys
with open('$CONFIG_PATH') as f:
    cfg = json.load(f)
# Support single account or multi-account
tg = cfg.get('channels', {}).get('telegram', {})
token = tg.get('botToken', '')
if not token:
    # Try first account
    accounts = tg.get('accounts', {})
    for acc in accounts.values():
        token = acc.get('botToken', '')
        if token:
            break
if not token:
    print(json.dumps({'error': 'No Telegram bot token found in config'}), file=sys.stderr)
    sys.exit(1)
print(token)
")

# Call Telegram getMe API
RESPONSE=$(curl -s "https://api.telegram.org/bot${BOT_TOKEN}/getMe")

# Parse and output
python3 -c "
import json, sys
data = json.loads('''$RESPONSE''')
if not data.get('ok'):
    print(json.dumps({'error': 'Telegram API error', 'details': data}), file=sys.stderr)
    sys.exit(1)
result = data['result']
print(json.dumps({
    'id': result['id'],
    'name': result.get('first_name', ''),
    'username': result.get('username', ''),
    'can_join_groups': result.get('can_join_groups', False),
    'can_read_all_group_messages': result.get('can_read_all_group_messages', False)
}))
"
```

