---
name: crisp
description: Customer support via Crisp API. Use when the user asks to check, read, search, or respond to Crisp inbox messages. Requires Crisp website ID and plugin token (authenticated via environment variables CRISP_WEBSITE_ID, CRISP_TOKEN_ID, and CRISP_TOKEN_KEY).
---

# Crisp Customer Support

Crisp is a customer support platform. Use this skill when the user needs to:
- Check for new messages in the inbox
- Read conversation history
- Search conversations
- Send replies to customers
- Check conversation status

## Credentials

Crisp requires authentication via HTTP headers with a token identifier and key (Basic Auth), plus the website ID for the API URL.

Set these as environment variables (stored securely, never logged):
- `CRISP_WEBSITE_ID` - Your website identifier (e.g., `0f4c...`)
- `CRISP_TOKEN_ID` - Your Plugin Token Identifier (e.g., `e47d...`)
- `CRISP_TOKEN_KEY` - Your Plugin Token Key (e.g., `a7d7...`)

## Common Workflows

### Check Inbox Status
```bash
scripts/crisp.py inbox list --page 1
```

### Read Conversation
```bash
scripts/crisp.py conversation get <session_id>
```

### Get Messages in Conversation
```bash
scripts/crisp.py messages get <session_id>
```

### Send a Reply
```bash
scripts/crisp.py message send <session_id> "Your reply text here"
```

### Search Conversations
```bash
scripts/crisp.py conversations search "query terms" --filter unresolved --max 10
```

### Mark as Read
```bash
scripts/crisp.py conversation read <session_id>
```

### Resolve Conversation
```bash
scripts/crisp.py conversation resolve <session_id>
```

## API Reference

Key endpoints used:
- `GET /v1/website/{website_id}/conversations/{page}` - List conversations
- `GET /v1/website/{website_id}/conversation/{session_id}` - Get conversation details
- `GET /v1/website/{website_id}/conversation/{session_id}/messages` - Get messages
- `POST /v1/website/{website_id}/conversation/{session_id}/message` - Send message
- `PATCH /v1/website/{website_id}/conversation/{session_id}/read` - Mark as read
- `PATCH /v1/website/{website_id}/conversation/{session_id}` - Update/resolve

Base URL: `https://api.crisp.chat`

## Notes

- Always ask before sending customer replies to confirm tone/content
- Check for `meta.email` in conversation for customer email
- Verify `CRISP_WEBSITE_ID`, `CRISP_TOKEN_ID`, and `CRISP_TOKEN_KEY` are set before running commands
- Use `--json` flag for script output when parsing programmatically

## [Additional Markdown]

### README.md

# Crisp Skill for Clawdbot

This skill allows your AI agent to interact with Crisp customer support directly (read inbox, reply to customers, search history).

## Setup

### 1. Copy the folder
Place the `crisp` folder into your Clawdbot skills directory (e.g., `~/clawd/skills/crisp`).

### 2. Get Your Crisp Credentials

You need to create a **Crisp Plugin Token** to authenticate with the API.

**Steps:**
1. Go to [Crisp Marketplace](https://marketplace.crisp.chat/)
2. Click **"Create a Private Plugin"**
3. Choose a name for your plugin (e.g., "My Clawdbot Integration")
4. Request a **Development Token** (instant) or **Production Token** (requires approval)
5. Required scopes when creating the token:
   - ✅ `website:conversation:sessions` (Read)
   - ✅ `website:conversation:messages` (Read/Write)
   - ✅ `website:conversation:actions` (Read/Write)
6. Copy your **Token Identifier** and **Token Key**
7. Get your **Website ID** from the Crisp dashboard URL (e.g., `https://app.crisp.chat/website/YOUR_WEBSITE_ID/...`)

### 3. Configure Environment Variables

Add these to your shell profile (`.zshrc` or `.bashrc`) or export them before running Clawdbot:

```bash
export CRISP_WEBSITE_ID='YOUR_WEBSITE_ID'
export CRISP_TOKEN_ID='YOUR_TOKEN_IDENTIFIER'
export CRISP_TOKEN_KEY='YOUR_TOKEN_KEY'
```

**Example:**
```bash
export CRISP_WEBSITE_ID='abc12345-1234-5678-90ab-cdef12345678'
export CRISP_TOKEN_ID='e47d4438-f169-4487-86fc-fe2406a382b3'
export CRISP_TOKEN_KEY='a7d7103c3352683d0cdf7bf17f782facb6e41583a8906da1e05aaf9b91fcc40e'
```

### 4. Install Dependencies

The script uses Python 3 and the `requests` library.

```bash
pip3 install requests
```

## Usage

Once set up, you can ask your agent:
- "Check my Crisp inbox"
- "Draft a reply to the customer about X"
- "What was the last conversation with [email]?"
- "Show me unresolved conversations"
- "Send a message to session_xyz saying 'Thanks for reaching out!'"

## Troubleshooting

**❌ "CRISP_WEBSITE_ID, CRISP_TOKEN_ID, and CRISP_TOKEN_KEY environment variables required"**
- Make sure you've exported the environment variables in your current shell session
- Run `echo $CRISP_WEBSITE_ID` to verify it's set

**❌ "Error: invalid_data"**
- Check that your Website ID is correct
- Verify your token has the required scopes

**❌ "Error: unauthorized" or "Error: forbidden"**
- Your token may have expired or been revoked
- Regenerate a new token in the Crisp Marketplace

## Manual Testing

You can test the CLI directly:

```bash
# List inbox
python3 /path/to/skills/crisp/scripts/crisp.py inbox list --page 1 --max 5

# Search conversations
python3 /path/to/skills/crisp/scripts/crisp.py conversations search "email@example.com" --max 3

# Get messages from a conversation
python3 /path/to/skills/crisp/scripts/crisp.py messages get session_abc123 --max 10
```

### references/api.md

# Crisp REST API Reference

## Base URL
```
https://api.crisp.chat/v1/website/{website_id}
```

## Authentication
```
Authorization: Basic <base64(token_identifier:token_key)>
X-Crisp-Tier: plugin
```

Set via environment variables:
- `CRISP_WEBSITE_ID` - Website ID (used in URL)
- `CRISP_TOKEN_ID` - Plugin Token Identifier (used in Auth)
- `CRISP_TOKEN_KEY` - Plugin Token Key (used in Auth)

## Key Endpoints

### Conversations

#### List Conversations
```
GET /v1/website/{website_id}/conversations/{page_number}
```

Query Parameters:
- `per_page` (20-50, default: 20)
- `search_query` - Search text
- `search_type` - "text", "segment", or "filter"
- `filter_unread` (0/1) - Only unread
- `filter_not_resolved` (0/1) - Only unresolved
- `filter_resolved` (0/1) - Only resolved
- `filter_assigned` - Only assigned to user ID
- `filter_unassigned` (0/1) - Only unassigned
- `filter_mention` (0/1) - Only where mentioned
- `order_date_updated` (0/1) - Sort by update time

Response: Array of conversation objects

#### Get Conversation
```
GET /v1/website/{website_id}/conversation/{session_id}
```

Response: Conversation object with:
- `session_id` - Unique ID
- `state` - "pending", "unresolved", "resolved"
- `meta` - Visitor info (nickname, email, phone, etc.)
- `meta.email` - Visitor email (verified)
- `last_message` - Latest message excerpt
- `updated_at` - Last update timestamp
- `created_at` - Creation timestamp

#### Update Conversation Meta
```
PATCH /v1/website/{website_id}/conversation/{session_id}/meta
```

Body: `{ "state": "resolved" }` or `{ "state": "unresolved" }`

### Messages

#### Get Messages
```
GET /v1/website/{website_id}/conversation/{session_id}/messages
```

Query Parameters:
- `timestamp_before` - Paginate from this timestamp

Response: Array of message objects with:
- `type` - "text", "note", "file", "audio", etc.
- `from` - "user" or "operator"
- `content` - Message content (string or object)
- `timestamp` - When sent
- `edited` - Whether edited
- `read` - Delivery status ("chat", "email", "urn:*")

#### Send Message
```
POST /v1/website/{website_id}/conversation/{session_id}/message
```

Body:
```json
{
  "type": "text",
  "content": "Your message here",
  "from": "operator"
}
```

#### Mark as Read
```
PATCH /v1/website/{website_id}/conversation/{session_id}/read
```

Body:
```json
{
  "from": "operator"
  "read": true
}
```

## Conversation States

| State | Status | Description |
|--------|---------|-------------|
| pending | 0 | New conversation, no activity |
| unresolved | 1 | Active conversation |
| resolved | 2 | Closed conversation |

## Visitor Metadata

Available in `conversation.meta`:
- `nickname` - Display name
- `email` - Verified email (may be empty)
- `phone` - Phone number
- `subject` - Conversation subject (if set)
- `origin` - "chat", "email", or "urn:*"
- `ip` - Visitor IP address
- `device` - Browser, OS, geolocation
- `timezone` - UTC offset


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "paul-phan",
  "slug": "crisp",
  "displayName": "Crisp Skill",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769662464974,
    "commit": "https://github.com/clawdbot/skills/commit/47eea9fa70953b1ed5f939dbb7e1769443d8ee6f"
  },
  "history": []
}
```

### scripts/crisp.py

```python
#!/usr/bin/env python3
"""
Crisp API CLI - Customer Support Interface

Usage:
  python3 crisp.py inbox list [--page N] [--max N] [--filter FILTER]
  python3 crisp.py conversation get <session_id>
  python3 crisp.py messages get <session_id> [--max N]
  python3 crisp.py message send <session_id> "message text"
  python3 crisp.py conversation read <session_id>
  python3 crisp.py conversation resolve <session_id>
  python3 crisp.py conversations search "query" [--filter FILTER] [--max N]
"""

import sys
import os
import json
import base64
from typing import Optional

try:
    import requests
except ImportError:
    print("Error: requests library not found. Install with: pip install requests")
    sys.exit(1)

# Configuration
API_BASE = "https://api.crisp.chat/v1/website"
WEBSITE_ID = os.environ.get("CRISP_WEBSITE_ID")
TOKEN_ID = os.environ.get("CRISP_TOKEN_ID")
TOKEN_KEY = os.environ.get("CRISP_TOKEN_KEY")

if not WEBSITE_ID or not TOKEN_ID or not TOKEN_KEY:
    print("❌ Error: CRISP_WEBSITE_ID, CRISP_TOKEN_ID, and CRISP_TOKEN_KEY environment variables required")
    print("Set them with:")
    print("  export CRISP_WEBSITE_ID='your_website_id'")
    print("  export CRISP_TOKEN_ID='your_token_identifier'")
    print("  export CRISP_TOKEN_KEY='your_token_key'")
    sys.exit(1)

# Create basic auth header
auth_str = f"{TOKEN_ID}:{TOKEN_KEY}"
auth_bytes = auth_str.encode('utf-8')
auth_b64 = base64.b64encode(auth_bytes).decode('utf-8')
headers = {
    "Authorization": f"Basic {auth_b64}",
    "Content-Type": "application/json",
    "X-Crisp-Tier": "plugin"
}

def api_request(method: str, endpoint: str, data=None):
    """Make authenticated request to Crisp API."""
    url = f"{API_BASE}/{WEBSITE_ID}/{endpoint}"
    try:
        if method == "GET":
            resp = requests.get(url, headers=headers, params=data, timeout=10)
        elif method == "POST":
            resp = requests.post(url, headers=headers, json=data, timeout=10)
        elif method == "PATCH":
            resp = requests.patch(url, headers=headers, json=data, timeout=10)
        elif method == "DELETE":
            resp = requests.delete(url, headers=headers, timeout=10)
        else:
            return {"error": True, "reason": f"Unknown method: {method}"}
        
        return resp.json()
    except requests.exceptions.RequestException as e:
        return {"error": True, "reason": str(e)}
    except json.JSONDecodeError as e:
        return {"error": True, "reason": f"Invalid JSON response: {e}"}

def inbox_list(page=1, per_page=20, filter_type=None):
    """List conversations in inbox."""
    endpoint = f"conversations/{page}"
    params = {"per_page": min(max(20, per_page), 50)}
    
    if filter_type:
        if filter_type == "unread":
            params["filter_unread"] = "1"
        elif filter_type == "unresolved":
            params["filter_not_resolved"] = "1"
        elif filter_type == "resolved":
            params["filter_resolved"] = "1"
        elif filter_type == "assigned":
            # params["filter_assigned"] = ACCOUNT_ID  # Disabled as we don't have user ID
            pass
        elif filter_type == "unassigned":
            params["filter_unassigned"] = "1"
    
    result = api_request("GET", endpoint, params)
    
    if result.get("error"):
        print(f"❌ API Error: {result.get('reason')}")
        print(f"🔗 URL: {API_BASE}/{WEBSITE_ID}/{endpoint}")
        return []
    
    return result.get("data", [])

def conversation_get(session_id: str):
    """Get conversation details."""
    endpoint = f"conversation/{session_id}"
    result = api_request("GET", endpoint)
    
    if result.get("error"):
        print(f"❌ Error: {result.get('reason')}")
        return None
    
    return result.get("data")

def messages_get(session_id: str, max_results: int = 20):
    """Get messages in conversation."""
    endpoint = f"conversation/{session_id}/messages"
    params = {} if max_results == 0 else {"timestamp_before": None}  # Simplified
    
    result = api_request("GET", endpoint, params)
    
    if result.get("error"):
        print(f"❌ Error: {result.get('reason')}")
        return None
    
    messages = result.get("data", [])
    if max_results > 0:
        messages = messages[:max_results]
    return messages

def message_send(session_id: str, text: str):
    """Send a text message to conversation."""
    endpoint = f"conversation/{session_id}/message"
    
    payload = {
        "type": "text",
        "content": text,
        "from": "operator",
        "origin": "chat"
    }
    
    result = api_request("POST", endpoint, payload)
    
    if result.get("error"):
        print(f"❌ Error: {result.get('reason')}")
        return False
    
    print(f"✅ Message sent to conversation {session_id}")
    return True

def conversation_mark_read(session_id: str):
    """Mark conversation as read."""
    endpoint = f"conversation/{session_id}/read"
    
    payload = {
        "from": "operator",
        "read": True
    }
    
    result = api_request("PATCH", endpoint, payload)
    
    if result.get("error"):
        print(f"❌ Error: {result.get('reason')}")
        return False
    
    print(f"✅ Conversation {session_id} marked as read")
    return True

def conversation_resolve(session_id: str):
    """Resolve conversation."""
    endpoint = f"conversation/{session_id}/meta"
    
    payload = {
        "state": "resolved"
    }
    
    result = api_request("PATCH", endpoint, payload)
    
    if result.get("error"):
        print(f"❌ Error: {result.get('reason')}")
        return False
    
    print(f"✅ Conversation {session_id} resolved")
    return True

def conversations_search(query: str, filter_type: Optional[str] = None, max_results: int = 10):
    """Search conversations."""
    endpoint = f"conversations/1"
    params = {
        "per_page": min(max(20, max_results), 50),
        "search_query": query,
        "search_type": "text"
    }
    
    if filter_type:
        if filter_type == "unresolved":
            params["filter_not_resolved"] = "1"
        elif filter_type == "resolved":
            params["filter_resolved"] = "1"
    
    result = api_request("GET", endpoint, params)
    
    if result.get("error"):
        print(f"❌ Error: {result.get('reason')}")
        return None
    
    conversations = result.get("data", [])
    if max_results > 0:
        conversations = conversations[:max_results]
    return conversations

def format_conversation(conv, brief=False):
    """Format conversation for display."""
    session_id = conv.get("session_id", "N/A")
    state = conv.get("state", "unknown")
    
    # Get message excerpt safely
    preview = conv.get("preview_message", {})
    if preview and isinstance(preview, dict):
        last_msg = preview.get("excerpt", "No messages")
    else:
        last_msg = conv.get("last_message", "No messages")
        
    meta = conv.get("meta", {})
    email = meta.get("email", "N/A")
    nickname = meta.get("nickname", "Visitor")
    
    status_emoji = "🟢" if state == "unresolved" else "✅"
    
    if brief:
        return f"{status_emoji} {session_id}: {nickname} ({email or 'Guest'}) - {last_msg[:50]}"
    
    return f"""
{'─'*60}
📋 Conversation: {session_id}
   State: {status_emoji} {state}
   Visitor: {nickname}
   Email: {email}
   Last message: {last_msg[:100]}
   Created: {conv.get('created_at', 'N/A')}
   Updated: {conv.get('updated_at', 'N/A')}
"""

def format_message(msg):
    """Format message for display."""
    from_user = msg.get("from", "user")
    sender = "👤 Visitor" if from_user == "user" else "💬 Operator"
    content = msg.get("content", "")
    
    if isinstance(content, str):
        text = content
    else:
        # Handle different message types
        text = content.get("text", str(content))
    
    timestamp = msg.get("timestamp", "N/A")
    
    return f"""
{sender} [{timestamp}]:
{text[:200]}
"""

def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    
    command = sys.argv[1]
    
    if command == "websites":
        """List websites available to this token."""
        endpoint = "conversations/1"
        result = api_request("GET", endpoint, {"per_page": 1})
        
        if result.get("error"):
            print(f"❌ API Error: {result.get('reason')}")
            return
        
        data = result.get("data", {})
        print(f"🌐 Websites:")
        print(f"  Website ID: {WEBSITE_ID}")
        if result.get("data"):
            print(f"  Response data structure: {json.dumps(result, indent=2)}")
        else:
            print(f"  Raw response: {json.dumps(result, indent=2)}")
        return
    
    if command == "inbox":
        if len(sys.argv) < 3 or sys.argv[2] != "list":
            print(__doc__)
            sys.exit(1)
        
        page = 1
        max_results = 20
        filter_type = None
        
        for i in range(3, len(sys.argv)):
            arg = sys.argv[i]
            if arg.startswith("--page="):
                page = int(arg.split("=")[1])
            elif arg.startswith("--max="):
                max_results = int(arg.split("=")[1])
            elif arg.startswith("--filter="):
                filter_type = arg.split("=")[1]
            elif arg == "--json":
                # Output JSON
                convs = inbox_list(page, max_results, filter_type)
                print(json.dumps(convs, indent=2))
                return
        
        conversations = inbox_list(page, max_results, filter_type)
        print(f"\n📬 Inbox (page {page}) - {len(conversations)} conversations")
        for conv in conversations:
            print(format_conversation(conv, brief=True))
    
    elif command == "conversation":
        if len(sys.argv) < 4:
            print(__doc__)
            sys.exit(1)
        
        action = sys.argv[2]
        session_id = sys.argv[3]
        
        if action == "get":
            conv = conversation_get(session_id)
            if conv:
                print(json.dumps(conv, indent=2))
        
        elif action == "read":
            conversation_mark_read(session_id)
        
        elif action == "resolve":
            conversation_resolve(session_id)
        
        else:
            print(f"❌ Unknown conversation action: {action}")
            print(__doc__)
    
    elif command == "messages":
        if len(sys.argv) < 4 or sys.argv[2] != "get":
            print(__doc__)
            sys.exit(1)
        
        session_id = sys.argv[3]
        max_results = 20
        
        for i in range(4, len(sys.argv)):
            arg = sys.argv[i]
            if arg.startswith("--max="):
                max_results = int(arg.split("=")[1])
            elif arg == "--json":
                msgs = messages_get(session_id, max_results)
                print(json.dumps(msgs, indent=2))
                return
        
        messages = messages_get(session_id, max_results)
        if messages:
            print(f"\n💬 Messages in conversation {session_id}")
            for msg in messages:
                print(format_message(msg))
    
    elif command == "message":
        if len(sys.argv) < 4 or sys.argv[2] != "send":
            print(__doc__)
            sys.exit(1)
        
        session_id = sys.argv[3]
        message_text = " ".join(sys.argv[4:])
        message_send(session_id, message_text)
    
    elif command == "conversations":
        if len(sys.argv) < 4 or sys.argv[2] != "search":
            print(__doc__)
            sys.exit(1)
        
        query = sys.argv[3]
        filter_type = None
        max_results = 10
        
        for i in range(4, len(sys.argv)):
            arg = sys.argv[i]
            if arg.startswith("--filter="):
                filter_type = arg.split("=")[1]
            elif arg.startswith("--max="):
                max_results = int(arg.split("=")[1])
            elif arg == "--json":
                convs = conversations_search(query, filter_type, max_results)
                print(json.dumps(convs, indent=2))
                return
        
        conversations = conversations_search(query, filter_type, max_results)
        print(f"\n🔍 Search results for '{query}' - {len(conversations)} found")
        for conv in conversations:
            print(format_conversation(conv, brief=True))
    
    else:
        print(f"❌ Unknown command: {command}")
        print(__doc__)
        sys.exit(1)

if __name__ == "__main__":
    main()
```

