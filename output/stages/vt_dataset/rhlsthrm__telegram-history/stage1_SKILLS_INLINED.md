---
name: telegram-history
description: Fetch Telegram chat message history via MTProto user API (Telethon). Use when needing to read old messages from any Telegram chat, group, or forum topic that the bot API can't access. Supports fetching by chat ID, forum topic/thread, message count, pagination, and JSON output. Requires one-time user login with phone number + 2FA.
---

# Telegram History

Fetch message history from any Telegram chat using MTProto (Telethon). The Bot API cannot read chat history — this skill uses the user API instead.

## Setup

### 1. Install Telethon
```bash
pip3 install telethon
```

### 2. Get API credentials
Go to https://my.telegram.org/apps and create an app. Save credentials in the skill directory:
```bash
cat > <skill-dir>/api_credentials.json << 'EOF'
{"api_id": YOUR_API_ID, "api_hash": "YOUR_API_HASH"}
EOF
```

### 3. Login (one-time)

All paths below are relative to the skill directory.

```bash
# Step 1: Request a login code (sent to your Telegram app)
python3 scripts/login.py send +1234567890

# Output: Code sent! phone_code_hash: abc123
# Output: Run: python3 login.py verify +1234567890 <code> abc123

# Step 2: Verify with the code you received
# IMPORTANT: Do NOT send the code via Telegram — Telegram detects shared codes and blocks login.
# Use a file, another messenger, or run the command directly in terminal.
python3 scripts/login.py verify +1234567890 <CODE> <PHONE_CODE_HASH>

# If 2FA is enabled, append your password:
python3 scripts/login.py verify +1234567890 <CODE> <PHONE_CODE_HASH> <2FA_PASSWORD>

# Check login status:
python3 scripts/login.py check +1234567890
```

Session persists in `session/` — no need to re-login after initial setup.

## Usage

```bash
# Fetch last 50 messages from a chat
python3 scripts/tg_history.py history <chat_id> --limit 50

# Fetch from a forum topic
python3 scripts/tg_history.py history <chat_id> --topic <topic_id> --limit 30

# JSON output
python3 scripts/tg_history.py history <chat_id> --json

# Paginate (messages before a specific ID)
python3 scripts/tg_history.py history <chat_id> --offset-id <msg_id> --limit 50
```

## Notes

- Group chat IDs use `-100` prefix (e.g., `-1001234567890`)
- Forum topic IDs = the thread/topic message ID
- Sender names are resolved automatically
- All paths (session, credentials) are resolved relative to the skill directory — works regardless of install location

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "rhlsthrm",
  "slug": "telegram-history",
  "displayName": "Telegram History",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1771336295051,
    "commit": "https://github.com/openclaw/skills/commit/bb7190cdd5520600241aa41151fb42bd13ba7bf1"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1771323205081,
      "commit": "https://github.com/openclaw/skills/commit/da17b2f886132980a2b63f55b29fc45611a0550e"
    }
  ]
}
```

### scripts/login.py

```python
#!/usr/bin/env python3
"""Simple login script - pass phone and code as args."""
import asyncio
import json
import os
import sys

from telethon import TelegramClient

SKILL_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SESSION_PATH = os.path.join(SKILL_DIR, "session", "user")
CREDS_PATH = os.path.join(SKILL_DIR, "api_credentials.json")

async def main():
    with open(CREDS_PATH) as f:
        creds = json.load(f)
    
    os.makedirs(os.path.dirname(SESSION_PATH), exist_ok=True)
    client = TelegramClient(SESSION_PATH, int(creds["api_id"]), creds["api_hash"])
    
    if len(sys.argv) >= 3 and sys.argv[1] == "check":
        phone = sys.argv[2]
        await client.connect()
        if await client.is_user_authorized():
            me = await client.get_me()
            print(f"Already logged in as {me.first_name} ({me.phone})")
        else:
            print("Not logged in. Sending code...")
            await client.send_code_request(phone)
            print("Code sent! Run: python3 login.py verify <phone> <code> <phone_code_hash>")
        await client.disconnect()
        return
    
    if len(sys.argv) >= 3 and sys.argv[1] == "send":
        phone = sys.argv[2]
        await client.connect()
        result = await client.send_code_request(phone)
        print(f"Code sent! phone_code_hash: {result.phone_code_hash}")
        print(f"Run: python3 login.py verify {phone} <code> {result.phone_code_hash}")
        await client.disconnect()
        return
    
    if len(sys.argv) >= 5 and sys.argv[1] == "verify":
        phone = sys.argv[2]
        code = sys.argv[3]
        phone_code_hash = sys.argv[4]
        password = sys.argv[5] if len(sys.argv) > 5 else None
        await client.connect()
        try:
            await client.sign_in(phone, code, phone_code_hash=phone_code_hash)
        except Exception as e:
            if "Two-steps" in str(e) and password:
                await client.sign_in(password=password)
            elif "Two-steps" in str(e):
                print("2FA required. Run: python3 login.py verify <phone> <code> <hash> <2fa_password>")
                await client.disconnect()
                return
            else:
                print(f"Error: {e}")
                await client.disconnect()
                return
        me = await client.get_me()
        print(f"Logged in as {me.first_name} ({me.phone})")
        await client.disconnect()
        return
    
    print("Usage:")
    print("  python3 login.py send <phone>              - Send verification code")
    print("  python3 login.py check <phone>             - Check if logged in")
    print("  python3 login.py verify <phone> <code> <hash> [2fa_password]  - Complete login")

asyncio.run(main())
```

### scripts/tg_history.py

```python
#!/usr/bin/env python3
"""Fetch Telegram chat/topic message history via MTProto (Telethon)."""

import argparse
import asyncio
import json
import os
import sys

from telethon import TelegramClient
from telethon.tl.types import Message

SKILL_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SESSION_PATH = os.path.join(SKILL_DIR, "session", "user")
API_ID_PATH = os.path.join(SKILL_DIR, "api_credentials.json")


def load_credentials():
    if not os.path.exists(API_ID_PATH):
        print(f"ERROR: No credentials file at {API_ID_PATH}", file=sys.stderr)
        print("Create it with: {\"api_id\": YOUR_ID, \"api_hash\": \"YOUR_HASH\"}", file=sys.stderr)
        sys.exit(1)
    with open(API_ID_PATH) as f:
        creds = json.load(f)
    return int(creds["api_id"]), creds["api_hash"]


async def main():
    parser = argparse.ArgumentParser(description="Fetch Telegram message history")
    sub = parser.add_subparsers(dest="command")

    # login
    sub.add_parser("login", help="Interactive login (run in TTY)")

    # history
    hist = sub.add_parser("history", help="Fetch message history")
    hist.add_argument("chat_id", help="Chat ID (numeric, with - prefix for groups)")
    hist.add_argument("--topic", type=int, help="Forum topic/thread ID")
    hist.add_argument("--limit", type=int, default=50, help="Number of messages (default 50)")
    hist.add_argument("--offset-id", type=int, default=0, help="Fetch messages before this ID")
    hist.add_argument("--json", action="store_true", help="Output as JSON")

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        sys.exit(1)

    api_id, api_hash = load_credentials()
    os.makedirs(os.path.dirname(SESSION_PATH), exist_ok=True)
    client = TelegramClient(SESSION_PATH, api_id, api_hash)

    if args.command == "login":
        await client.start()
        me = await client.get_me()
        print(f"Logged in as {me.first_name} ({me.phone})")
        await client.disconnect()
        return

    if args.command == "history":
        await client.connect()
        if not await client.is_user_authorized():
            print("ERROR: Not logged in. Run with 'login' first.", file=sys.stderr)
            sys.exit(1)

        try:
            chat_id = int(args.chat_id)
        except ValueError:
            chat_id = args.chat_id

        # For forum topics, use reply_to parameter
        kwargs = {
            "entity": chat_id,
            "limit": args.limit,
            "offset_id": args.offset_id,
        }
        if args.topic:
            kwargs["reply_to"] = args.topic

        messages = []
        async for msg in client.iter_messages(**kwargs):
            if not isinstance(msg, Message):
                continue
            entry = {
                "id": msg.id,
                "date": msg.date.isoformat(),
                "sender_id": msg.sender_id,
                "text": msg.text or "",
                "reply_to_msg_id": msg.reply_to.reply_to_msg_id if msg.reply_to else None,
            }
            # Try to get sender name
            if msg.sender:
                name = getattr(msg.sender, "first_name", "") or ""
                last = getattr(msg.sender, "last_name", "") or ""
                username = getattr(msg.sender, "username", "") or ""
                entry["sender_name"] = f"{name} {last}".strip()
                entry["sender_username"] = username
            messages.append(entry)

        messages.reverse()  # chronological order

        if args.json:
            print(json.dumps(messages, indent=2, ensure_ascii=False))
        else:
            for m in messages:
                sender = m.get("sender_name", str(m["sender_id"]))
                reply = f" [reply to {m['reply_to_msg_id']}]" if m.get("reply_to_msg_id") else ""
                print(f"[{m['date']}] {sender}{reply}: {m['text']}")

        await client.disconnect()


if __name__ == "__main__":
    asyncio.run(main())
```

