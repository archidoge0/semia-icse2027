---
name: zulip
description: Interact with Zulip chat platform via REST API and Python client. Use when you need to read messages from streams/topics, send messages to channels or users, manage DM conversations, list users, or integrate with Zulip organizations for team communication workflows.
---

# Zulip Integration

Interact with Zulip chat platform for team communication.

## Setup

### 1. Install Python Client

```bash
pip install zulip
```

### 2. Create Configuration File

Create `~/.config/zulip/zuliprc`:

```ini
[api]
email=bot@example.zulipchat.com
key=YOUR_API_KEY_HERE
site=https://example.zulipchat.com
```

Get credentials from Zulip admin panel (Settings → Bots).

### 3. Verify Connection

```bash
python scripts/zulip_client.py streams
```

## Quick Start

### Using the Helper Script

The `scripts/zulip_client.py` provides common operations:

**List streams:**
```bash
python scripts/zulip_client.py streams
python scripts/zulip_client.py streams --json
```

**Read messages:**
```bash
# Recent stream messages (by name)
python scripts/zulip_client.py messages --stream "General" --num 10

# By stream ID (more reliable, use 'streams' to find IDs)
python scripts/zulip_client.py messages --stream-id 42 --num 10

# Specific topic
python scripts/zulip_client.py messages --stream "General" --topic "Updates"

# Private messages
python scripts/zulip_client.py messages --type private --num 5

# Mentions
python scripts/zulip_client.py messages --type mentioned
```

**Note:** Stream names may have descriptions that look like part of the name. Use `--stream-id` for unambiguous identification.

**Send messages:**
```bash
# To stream
python scripts/zulip_client.py send --type stream --to "General" --topic "Updates" --content "Hello!"

# Private message (user_id)
python scripts/zulip_client.py send --type private --to 123 --content "Hi there"
```

**List users:**
```bash
python scripts/zulip_client.py users
python scripts/zulip_client.py users --json
```

### Using Python Client Directly

```python
import zulip

client = zulip.Client(config_file="~/.config/zulip/zuliprc")

# Read messages
result = client.get_messages({
    "anchor": "newest",
    "num_before": 10,
    "num_after": 0,
    "narrow": [{"operator": "stream", "operand": "General"}]
})

# Send to stream
client.send_message({
    "type": "stream",
    "to": "General",
    "topic": "Updates",
    "content": "Message text"
})

# Send DM
client.send_message({
    "type": "private",
    "to": [user_id],
    "content": "Private message"
})
```

### Using curl

```bash
# List streams
curl -u "bot@example.com:KEY" https://example.zulipchat.com/api/v1/streams

# Get messages
curl -u "bot@example.com:KEY" -G \
  "https://example.zulipchat.com/api/v1/messages" \
  --data-urlencode 'anchor=newest' \
  --data-urlencode 'num_before=20' \
  --data-urlencode 'num_after=0' \
  --data-urlencode 'narrow=[{"operator":"stream","operand":"General"}]'

# Send message
curl -X POST "https://example.zulipchat.com/api/v1/messages" \
  -u "bot@example.com:KEY" \
  --data-urlencode 'type=stream' \
  --data-urlencode 'to=General' \
  --data-urlencode 'topic=Updates' \
  --data-urlencode 'content=Hello!'
```

## Common Workflows

### Monitor Stream for New Messages

```python
def get_latest_messages(client, stream_name, last_seen_id=None):
    narrow = [{"operator": "stream", "operand": stream_name}]
    
    if last_seen_id:
        # Get only messages after last seen
        request = {
            "anchor": last_seen_id,
            "num_before": 0,
            "num_after": 100,
            "narrow": narrow
        }
    else:
        # Get recent messages
        request = {
            "anchor": "newest",
            "num_before": 20,
            "num_after": 0,
            "narrow": narrow
        }
    
    result = client.get_messages(request)
    return result["messages"]
```

### Reply to Topic

```python
def reply_to_message(client, original_message, reply_text):
    """Reply in the same stream/topic as original message."""
    client.send_message({
        "type": "stream",
        "to": original_message["display_recipient"],
        "topic": original_message["subject"],
        "content": reply_text
    })
```

### Search Messages

```python
def search_messages(client, keyword, stream=None):
    narrow = [{"operator": "search", "operand": keyword}]
    
    if stream:
        narrow.append({"operator": "stream", "operand": stream})
    
    result = client.get_messages({
        "anchor": "newest",
        "num_before": 50,
        "num_after": 0,
        "narrow": narrow
    })
    
    return result["messages"]
```

### Get User ID by Email

```python
def get_user_id(client, email):
    """Find user_id by email address."""
    result = client.get_members()
    
    for user in result["members"]:
        if user["email"] == email:
            return user["user_id"]
    
    return None
```

## Message Formatting

Zulip uses Markdown:

- **Bold:** `**text**`
- **Italic:** `*text*`
- **Code:** `` `code` ``
- **Code block:** ` ```language\ncode\n``` `
- **Quote:** `> quoted text`
- **Mention user:** `@**Full Name**`
- **Link stream:** `#**stream-name**`
- **Link:** `[text](url)`

## Advanced Features

### Upload and Share Files

```python
with open("file.pdf", "rb") as f:
    result = client.upload_file(f)
    file_url = result["uri"]

# Share in message
client.send_message({
    "type": "stream",
    "to": "General",
    "topic": "Files",
    "content": f"Check out [this file]({file_url})"
})
```

### React to Messages

```python
# Add reaction
client.add_reaction({
    "message_id": 123,
    "emoji_name": "thumbs_up"
})

# Remove reaction
client.remove_reaction({
    "message_id": 123,
    "emoji_name": "thumbs_up"
})
```

## Reference

See `references/api-quick-reference.md` for complete API documentation, endpoints, and examples.

## Troubleshooting

**Config file not found:**
- Ensure `~/.config/zulip/zuliprc` exists with correct format
- Check file permissions (should be readable)

**Authentication failed:**
- Verify API key is correct
- Check bot is active in Zulip admin panel
- Ensure site URL matches organization URL

**Empty messages array:**
- Bot might not be subscribed to the stream
- Use `client.get_subscriptions()` to check subscriptions
- Admin may need to add bot to private streams

**Rate limit errors:**
- Standard limit: 200 requests/minute
- Message limit: ~20-30/minute
- Add delays between bulk operations
- Check `Retry-After` header on 429 responses

## [Additional Markdown]

### references/api-quick-reference.md

# Zulip API Quick Reference

## Core Concepts

- **Streams** - Public or private channels (like Discord channels or Slack channels)
- **Topics** - Conversation threads within streams
- **Messages** - Individual messages within topics
- **Direct Messages (DM)** - Private 1-on-1 or group conversations

## Authentication

HTTP Basic Auth: `bot-email:api-key`

```bash
curl -u "bot@example.zulipchat.com:API_KEY" https://example.zulipchat.com/api/v1/...
```

## Common Endpoints

### List Streams

```bash
GET /api/v1/streams
```

Response: Array of streams with metadata (name, ID, description, subscriber count)

### Get Messages

```bash
GET /api/v1/messages?anchor=newest&num_before=20&num_after=0&narrow=[...]
```

**Narrow filters (JSON array):**
- Stream: `[{"operator":"stream","operand":"General"}]`
- Topic: `[{"operator":"topic","operand":"Bug fixes"}]`
- Private: `[{"operator":"is","operand":"private"}]`
- Mentioned: `[{"operator":"is","operand":"mentioned"}]`
- Search: `[{"operator":"search","operand":"keyword"}]`

### Send Message

```bash
POST /api/v1/messages
```

**Stream message:**
```json
{
  "type": "stream",
  "to": "General",
  "topic": "Updates",
  "content": "Message text"
}
```

**Private message:**
```json
{
  "type": "private",
  "to": [user_id1, user_id2],
  "content": "Private message"
}
```

### List Users

```bash
GET /api/v1/users
```

Response: Array of users with user_id, full_name, email

### Upload File

```bash
POST /api/v1/user_uploads
```

Returns file URL that can be embedded in messages:
```markdown
[filename](uploaded_file_url)
```

## Message Formatting

Zulip uses Markdown:

```markdown
**bold** *italic* ~~strikethrough~~
[link](url)
`code` ```code block```
> quote
- list
1. numbered list
@**username** - mention user
#**stream-name** - link to stream
```

## Rate Limits

- Standard: 200 requests/minute
- Messages: ~20-30/minute
- Respect `Retry-After` header on 429 responses

## Python Client Example

```python
import zulip

client = zulip.Client(config_file="~/.config/zulip/zuliprc")

# Get messages
result = client.get_messages({
    "anchor": "newest",
    "num_before": 10,
    "num_after": 0,
    "narrow": [{"operator": "stream", "operand": "General"}]
})

# Send message
result = client.send_message({
    "type": "stream",
    "to": "General",
    "topic": "Updates",
    "content": "Hello!"
})

# List users
result = client.get_members()
```

## Common Workflows

### Read latest messages from stream
```bash
curl -u "bot@example.com:KEY" -G \
  "https://example.zulipchat.com/api/v1/messages" \
  --data-urlencode 'anchor=newest' \
  --data-urlencode 'num_before=20' \
  --data-urlencode 'num_after=0' \
  --data-urlencode 'narrow=[{"operator":"stream","operand":"General"}]'
```

### Send DM to user
```bash
curl -X POST "https://example.zulipchat.com/api/v1/messages" \
  -u "bot@example.com:KEY" \
  --data-urlencode 'type=private' \
  --data-urlencode 'to=[123]' \
  --data-urlencode 'content=Hello!'
```

### Reply in topic
```bash
curl -X POST "https://example.zulipchat.com/api/v1/messages" \
  -u "bot@example.com:KEY" \
  --data-urlencode 'type=stream' \
  --data-urlencode 'to=General' \
  --data-urlencode 'topic=Discussion' \
  --data-urlencode 'content=My reply'
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "suky57",
  "slug": "zulip",
  "displayName": "Zulip",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1771232728314,
    "commit": "https://github.com/openclaw/skills/commit/f2e9654a7c7cd2cd1b878c64491e66202073b61b"
  },
  "history": []
}
```

### scripts/zulip_client.py

```python
#!/usr/bin/env python3
"""
Zulip API client wrapper for common operations.
Requires: pip install zulip
Config: ~/.config/zulip/zuliprc
"""

import os
import sys
import json
import argparse
from pathlib import Path

try:
    import zulip
except ImportError:
    print("Error: zulip module not found. Install with: pip install zulip", file=sys.stderr)
    sys.exit(1)


def get_client(config_file=None):
    """Initialize Zulip client from config file."""
    if config_file is None:
        config_file = os.path.expanduser("~/.config/zulip/zuliprc")
    
    if not os.path.exists(config_file):
        print(f"Error: Config file not found: {config_file}", file=sys.stderr)
        print("Create it with:", file=sys.stderr)
        print(f"  [api]", file=sys.stderr)
        print(f"  email=bot@example.zulipchat.com", file=sys.stderr)
        print(f"  key=YOUR_API_KEY", file=sys.stderr)
        print(f"  site=https://example.zulipchat.com", file=sys.stderr)
        sys.exit(1)
    
    return zulip.Client(config_file=config_file)


def list_streams(client, include_archived=False):
    """List all streams."""
    result = client.get_streams(include_public=True, include_subscribed=True)
    
    if result["result"] != "success":
        print(f"Error: {result.get('msg', 'Unknown error')}", file=sys.stderr)
        sys.exit(1)
    
    streams = result["streams"]
    if not include_archived:
        streams = [s for s in streams if not s.get("is_archived", False)]
    
    return streams


def get_messages(client, stream=None, topic=None, num=20, narrow_type="stream", stream_id=None):
    """Get recent messages with optional filtering."""
    narrow = []
    
    if narrow_type == "private":
        narrow.append({"operator": "is", "operand": "private"})
    elif narrow_type == "mentioned":
        narrow.append({"operator": "is", "operand": "mentioned"})
    elif stream_id:
        # Use stream ID (more reliable)
        narrow.append({"operator": "stream", "operand": int(stream_id)})
        if topic:
            narrow.append({"operator": "topic", "operand": topic})
    elif stream:
        narrow.append({"operator": "stream", "operand": stream})
        if topic:
            narrow.append({"operator": "topic", "operand": topic})
    
    request = {
        "anchor": "newest",
        "num_before": num,
        "num_after": 0,
        "narrow": narrow
    }
    
    result = client.get_messages(request)
    
    if result["result"] != "success":
        print(f"Error: {result.get('msg', 'Unknown error')}", file=sys.stderr)
        sys.exit(1)
    
    return result["messages"]


def send_message(client, msg_type, to, content, topic=None):
    """Send a message to stream or private."""
    message = {
        "type": msg_type,
        "content": content
    }
    
    if msg_type == "stream":
        message["to"] = to
        message["topic"] = topic or "General"
    else:  # private
        # Convert to list if single user_id
        if isinstance(to, int):
            to = [to]
        elif isinstance(to, str):
            try:
                to = [int(to)]
            except ValueError:
                pass
        message["to"] = to
    
    result = client.send_message(message)
    
    if result["result"] != "success":
        print(f"Error: {result.get('msg', 'Unknown error')}", file=sys.stderr)
        sys.exit(1)
    
    return result


def list_users(client):
    """Get all users in the organization."""
    result = client.get_members()
    
    if result["result"] != "success":
        print(f"Error: {result.get('msg', 'Unknown error')}", file=sys.stderr)
        sys.exit(1)
    
    return result["members"]


def main():
    parser = argparse.ArgumentParser(description="Zulip CLI client")
    parser.add_argument("--config", help="Path to zuliprc config file")
    
    subparsers = parser.add_subparsers(dest="command", help="Command to execute")
    
    # List streams
    stream_parser = subparsers.add_parser("streams", help="List all streams")
    stream_parser.add_argument("--archived", action="store_true", help="Include archived streams")
    stream_parser.add_argument("--json", action="store_true", help="Output as JSON")
    
    # Get messages
    msg_parser = subparsers.add_parser("messages", help="Get recent messages")
    msg_parser.add_argument("--stream", help="Filter by stream name")
    msg_parser.add_argument("--stream-id", type=int, help="Filter by stream ID (more reliable than name)")
    msg_parser.add_argument("--topic", help="Filter by topic")
    msg_parser.add_argument("--num", type=int, default=20, help="Number of messages")
    msg_parser.add_argument("--type", choices=["stream", "private", "mentioned"], 
                           default="stream", help="Message type filter")
    msg_parser.add_argument("--json", action="store_true", help="Output as JSON")
    
    # Send message
    send_parser = subparsers.add_parser("send", help="Send a message")
    send_parser.add_argument("--type", choices=["stream", "private"], required=True)
    send_parser.add_argument("--to", required=True, help="Stream name or user ID(s)")
    send_parser.add_argument("--topic", help="Topic (for stream messages)")
    send_parser.add_argument("--content", required=True, help="Message content")
    
    # List users
    user_parser = subparsers.add_parser("users", help="List all users")
    user_parser.add_argument("--json", action="store_true", help="Output as JSON")
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        sys.exit(1)
    
    client = get_client(args.config)
    
    if args.command == "streams":
        streams = list_streams(client, args.archived)
        if args.json:
            print(json.dumps(streams, indent=2))
        else:
            for s in streams:
                desc = f"\n    Description: {s['description']}" if s.get('description') else ""
                print(f"[{s['stream_id']}] {s['name']}{desc}")
    
    elif args.command == "messages":
        stream_id = getattr(args, 'stream_id', None)
        messages = get_messages(client, args.stream, args.topic, args.num, args.type, stream_id)
        if args.json:
            print(json.dumps(messages, indent=2))
        else:
            for m in messages:
                sender = m.get("sender_full_name", "Unknown")
                content = m.get("content", "").replace("<p>", "").replace("</p>", "")
                print(f"{sender}: {content}")
    
    elif args.command == "send":
        result = send_message(client, args.type, args.to, args.content, args.topic)
        print(f"Message sent successfully. ID: {result['id']}")
    
    elif args.command == "users":
        users = list_users(client)
        if args.json:
            print(json.dumps(users, indent=2))
        else:
            for u in users:
                print(f"[{u['user_id']}] {u['full_name']} ({u['email']})")


if __name__ == "__main__":
    main()
```

