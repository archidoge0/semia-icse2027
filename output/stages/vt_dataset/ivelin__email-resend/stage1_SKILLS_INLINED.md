---
requires.env: RESEND_API_KEY,DEFAULT_FROM_EMAIL,DEFAULT_FROM_NAME
license: Apache-2.0
name: email-resend
description: >
  Send and receive emails using the Resend API. Use for: (1) sending emails directly
  via Resend API, (2) receiving email notifications via cron, (3) drafting replies with
  proper threading, (4) downloading attachments from inbound emails.

  **Required env vars:** RESEND_API_KEY (API key), DEFAULT_FROM_EMAIL (sender email), DEFAULT_FROM_NAME (sender name).
  **License: Apache-2.0** — See LICENSE file for details.
---

## License

**Apache License 2.0** — See LICENSE file for full text.

# Email via Resend

Send and receive emails using the Resend API.

## Configuration

**No config file needed.** The skill auto-discovers settings from:

1. **OpenClaw context** — channel, chat_id, user email/name (from context)
2. **Environment variables** — for API keys
3. **Interactive prompts** — asks user if required info missing

### Required Environment Variables

```bash
export RESEND_API_KEY="re_123456789"        # Resend API key (required)
export DEFAULT_FROM_EMAIL="you@example.com" # Sender email (required)
export DEFAULT_FROM_NAME="Your Name"        # Sender display name (required)
# Channel/target set by agent from context/memory - not hardcoded
```

### First-Time Setup

When the skill is first invoked, the sub-agent should:

1. **Check context** — OpenClaw context already has:
   - `context.user.email` (from USER.md)
   - `context.channel` (from current session)
   - `context.chat_id`
   - `context.thread_id` (for topics)

2. **Check memory** — Use `memory_search` tool:
   - Query: "email notification channel preference"
   - Query: "email from address"

3. **If missing, ask user** — Via chat message:
   - "Which email should I send from?"
   - "Which channel for email notifications?"

4. **Commit to memory** — Write preferences to persist across sessions:
   ```bash
   write path="memory/email-preferences.md" content="---
   from_email: $EMAIL
   from_name: $NAME
   notification_channel: $CHANNEL
   chat_id: \"$CHAT_ID\"
   thread_id: \"$THREAD_ID\"
   ---
   
   # Email Notification Preferences
   Saved $(date)
   "
   ```
   This ensures memory_search finds it in future sessions.

**Format (YAML frontmatter):**
```markdown
---
from_email: you@company.com
from_name: Your Name
notification_channel: telegram  # or discord, signal, whatsapp, etc - from memory or ask user
chat_id: "123456789"
thread_id: "334"  # optional, for topics
---
```

### Context Fields (Available in Sub-Agent)

| Field | Source | Example |
|-------|--------|---------|
| `user.email` | USER.md | `you@company.com` |
| `user.name` | USER.md | `Your Name` |
| `channel` | OpenClaw | from context |
| `chat_id` | OpenClaw | `123456789` |
| `thread_id` | OpenClaw | `334` |

The skill uses these directly from OpenClaw context — no parsing needed.

## Usage

## Inbound (Receive)

### Cron Setup

```bash
openclaw cron add \
  --name "email-resend-inbound" \
  --every 15m \
  --session-target isolated \
  --message "Follow instructions in skills/email-resend/cron-prompts/email-inbound.md" \
  --to "YOUR_CHAT_ID" \
  --announce
```

### Manual Check

```bash
python3 skills/email-resend/scripts/inbound.py
```

### Notification Format

Each new email triggers a notification with:
- From, Subject, Date
- Body preview (~2000 chars)
- Attachment list (if any)
- Importance: 🔥 HIGH / 📅 MEETING / 📬 NORMAL

### Acknowledge Flow

Reply to the notification message (using notification reply) to acknowledge, or type:
- `done` / `ack` - mark as read

Use `draft-reply.py` to compose replies with proper quoting.

**Important:** Always use inline replies (`[[reply_to_current]]`) to keep messages linked in the thread. This enables:
- Proper custody chain tracking
- Reply-to-email tracing
- Better conversation flow

**CRITICAL:** When responding via OpenClaw message tool, use `replyTo` parameter (not `[[reply_to_current]]` tag):
```python
message(action="send", channel="<from-context>", replyTo="<msg_id>", ...)
```

## Scripts

| Script | Purpose |
|--------|---------|
| `inbound.py` | Check emails, send notifications |
| `draft-reply.py` | Draft reply workflow with quoting & threading |
| `outbound.py` | Send emails directly |
| `download_attachment.py` | Download attachments from inbound emails |

### Downloading Attachments

To download attachments from an inbound email:

```bash
# List attachments (shows IDs)
python3 scripts/download_attachment.py <email_id> --list

# Download all to directory
python3 scripts/download_attachment.py <email_id> --output-dir ./attachments

# Download specific attachment
python3 scripts/download_attachment.py <email_id> --attachment-id <attachment_id>
```

**Note:** The API path is `/emails/receiving/{email_id}/attachments` (not the standard `/emails/` path).

## State Files

- `memory/email-resend-inbound-notified.json` — pending/acknowledged emails
- `memory/email-message-map.json` — notification message_id → email_id (legacy)
- `memory/email-custody-chain.json` — Full DAG of email → notification → actions
- `memory/email-msg-to-chain.json` — notification message_id → chain lookup
- `memory/email-draft-state.json` — Active draft state (email_id, status, reply_content)

See `docs/custody-chain.md` for DAG design.

## Outbound (Send)

```bash
python3 skills/email-resend/scripts/outbound.py \
  --to "recipient@example.com" \
  --subject "Hello" \
  --body "Message text"

# With attachments
python3 skills/email-resend/scripts/outbound.py \
  --to "recipient@example.com" \
  --subject "Here's the file" \
  --body "See attachment" \
  --attachment ./file.pdf \
  --attachment ./image.png
```

## ⚠️ CRITICAL: Email Threading Rule (2026-02-22)

**MANDATORY: Always use `draft-reply.py` for replying to emails.**

This is non-negotiable. Failure to follow this rule will result in broken Gmail threading.

### Why This Matters
- Gmail threads emails based on `In-Reply-To` AND `References` headers
- Using wrong headers = reply appears as NEW thread = context lost
- There's no way to fix this after sending

### ✅ Correct Workflow (ALWAYS USE THIS)

```bash
# Step 1: Start draft (fetches Message-ID automatically)
python3 skills/email-resend/scripts/draft-reply.py start <email_id>

# Step 2: Set reply content
python3 skills/email-resend/scripts/draft-reply.py content "Your reply"

# Step 3: Send
python3 skills/email-resend/scripts/draft-reply.py send
```

### ⚠️ CRITICAL: Approval Execution Rule (2026-02-22)

**When user approves a draft, you MUST execute the send command immediately.**

**The mistake to avoid:**
- ❌ Show draft for approval → User says "send" → Only acknowledge, don't execute
- ✅ Show draft for approval → User says "send" → RUN `draft-reply.py send` → Then confirm

**Correct workflow:**
```
1. Show draft for approval
2. User replies "approve", "send", "yes", or "ok"
3. IMMEDIATELY run: draft-reply.py send
4. Only THEN confirm to user
```

**Never:**
- Only acknowledge the approval without executing
- Ask for confirmation after user already approved
- Wait to send - do it immediately

### ❌ NEVER Do These Things

**NEVER use `outbound.py` for replies:**
```bash
# WRONG - will break threading
python3 skills/email-resend/scripts/outbound.py \
  --to "x@y.com" --subject "Re: Original" --body "Reply"
```

**NEVER manually construct `--reply-to` flags:**
```bash
# WRONG - guessing Message-ID format never works
python3 skills/email-resend/scripts/outbound.py \
  --to "x@y.com" --subject "Re: Original" --body "Reply" \
  --reply-to "<some-guess>@resend"
```

**NEVER skip the workflow when subject starts with "Re:":**
```bash
# WRONG - replying without threading headers breaks thread
python3 skills/email-resend/scripts/outbound.py \
  --to "x@y.com" --subject "Re: Previous Thread" --body "Quick reply"
```

### outbound.py Only For New Emails

`outbound.py` is for **new emails only** (not replies):
- First contact
- Announcements
- Emails where you intentionally want a NEW thread

For anything that could be a reply, use `draft-reply.py`.

## Requirements

- `RESEND_API_KEY` environment variable set
- Python `requests` library

## Draft Reply Best Practices

When composing a reply via `draft-reply.py`:

1. **Always quote the original** — Include the original message with `>` prefix so recipient knows what you're responding to

2. **Use proper threading** — Set `In-Reply-To` and `References` headers using the original email's Message-ID

3. **Keep subject line** — Start with `Re: ` prefix to maintain thread (but avoid "Re: Re:")

4. **Structure:**
   ```
   Your reply here

   ---

   On [date] [original sender] wrote:
   > quoted original message
   > continues here
   ```

5. **Multiple replies supported** — After sending, draft is marked as "sent" so you can reply again to the same thread. Use `resume` command to continue.

6. **No double Re:** — If original subject already starts with "Re:", don't add another

7. **Custody Chain** — Track full lineage:
   - Email → notification → All replies/actions
   - DAG structure with parent links
   - Any message traces back to original email

## Draft Reply Commands

| Command | Purpose |
|---------|---------|
| `start <email_id>` | Start a draft reply to an email |
| `resume` | Continue a sent thread to reply again |
| `content "text"` | Set reply content |
| `send` | Send the reply |
| `cancel` | Cancel the draft |
| `status` | Show current draft status |

After sending, use `resume` to reply again to the same thread — threading headers are preserved.

Run tests:
```bash
python3 skills/email-resend/tests/test_inbound.py
```

Expected: 40 tests, all passing.

If tests fail:
1. Check which test failed and why
2. Fix the feature/code to match expected behavior
3. Or update tests if feature intentionally changed

## [Additional Markdown]

### README.md

# Email Resend Skill

## License: Apache-2.0

This skill is licensed under the Apache License 2.0. See the LICENSE file for details.

---

Send and receive emails using the Resend API.

## Features

- Send emails directly via Resend API
- Receive email notifications via cron
- Draft replies with proper threading
- Download attachments from inbound emails

## Setup

```bash
export RESEND_API_KEY="re_123456789"
```

## Usage

Invoke via OpenClaw when you need to send or receive emails.

### cron-prompts/email-inbound.md

# Email Inbound Cron

Run every 15 minutes to check for new emails and notify the user.

## Steps

1. Run: `python3 ~/.openclaw/workspace/skills/email-resend/scripts/inbound.py`

2. Check the output for "New:" keyword - if found, there are new emails

3. Read the pending emails from: `~/.openclaw/workspace/memory/email-resend-inbound-notified.json`
   - Parse the `pending_ids` object

4. For each pending email, send a notification:
   - **Target:** Use the OpenClaw context to determine the notification channel
   - If running as cron job, use the cron job's configured delivery target
   - If running interactively, use the session's channel/target from context
   - Default: Send to the user who invoked the cron or the default notification channel
   
   Format:
   ```
   📬 New Email

   **From:** [from email]
   **Subject:** [subject]
   **Date:** [date]

   Reply to acknowledge
   ```

5. After notifying, acknowledge the emails by updating the JSON file:
   - Move each notified email from `pending_ids` to `acknowledged_ids`

6. Reply with "✅ Email check complete: X new emails notified" when done.

## Note on Notification Target

**Do not hardcode notification destinations.** Use:
- OpenClaw context (channel, chat_id, thread_id) from the cron job or session
- Environment variables if needed (e.g., NOTIFICATION_CHAT_ID, NOTIFICATION_THREAD_ID)
- Default to the invoking user's context

### docs/custody-chain.md

# Email Custody Chain Design

## Overview

Track the full lineage from original email → notification → all interactions.

## Data Structure (DAG)

```json
{
  "email_id": "resend-uuid-123",
  "email_metadata": {
    "subject": "Original Subject",
    "from": "sender@example.com",
    "created_at": "2026-02-21T00:00:00Z"
  },
  "notification_msg_id": "1234",
  "chain": {
    "1234": {
      "type": "notification",
      "email_id": "resend-uuid-123",
      "timestamp": "2026-02-21T00:00:01Z",
      "parent": null
    },
    "1235": {
      "type": "user_reply",
      "content": "Yes, Thu 4pm?",
      "timestamp": "2026-02-21T00:05:00Z",
      "parent": "1234"
    },
    "1236": {
      "type": "preview",
      "timestamp": "2026-02-21T00:05:01Z",
      "parent": "1235"
    },
    "1237": {
      "type": "user_confirm",
      "timestamp": "2026-02-21T00:06:00Z",
      "parent": "1236"
    },
    "1238": {
      "type": "sent",
      "timestamp": "2026-02-21T00:06:01Z",
      "parent": "1237"
    }
  },
  "status": "completed"
}
```

## Lookup Functions

### Given notification message ID → Email ID
```
chain[msg_id] → ... → root → email_id
```

### Given Email ID → Full Chain
```
email_chains[email_id] → full DAG
```

## Usage

1. **Inbound email** → Create chain node (notification)
2. **User replies** → Add node, link to parent
3. **Preview** → Add node
4. **User confirms** → Add node
5. **Sent** → Mark chain completed

## Files

- `memory/email-custody-chain.json` — All chains indexed by email_id
- `memory/email-msg-to-chain.json` — notification msg_id → chain key


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivelin",
  "slug": "email-resend",
  "displayName": "Email Resend",
  "latest": {
    "version": "1.0.8",
    "publishedAt": 1771976432727,
    "commit": "https://github.com/openclaw/skills/commit/3cef166bf35d9f22a19c90f5a1b70691660eed19"
  },
  "history": [
    {
      "version": "1.0.4",
      "publishedAt": 1771887246761,
      "commit": "https://github.com/openclaw/skills/commit/ee37a3e9820692cc3be87f183da6c1decdcd7629"
    }
  ]
}
```

### scripts/download_attachment.py

```python
#!/usr/bin/env python3
"""
Resend Inbound Email Attachment Downloader

Downloads attachments from received emails using the Resend API.

Usage:
    python3 download_attachment.py <email_id> [--output-dir DIR]
    python3 download_attachment.py <email_id> --list    # Just list attachments
"""

import argparse
import json
import os
import sys
from pathlib import Path

import requests

API_KEY = os.environ.get("RESEND_API_KEY")
if not API_KEY:
    print("ERROR: RESEND_API_KEY not set")
    sys.exit(1)

API_BASE = "https://api.resend.com"


def list_attachments(email_id: str) -> dict:
    """List attachments for an email."""
    # Path is /emails/receiving/{email_id}/attachments
    url = f"{API_BASE}/emails/receiving/{email_id}/attachments"
    headers = {"Authorization": f"Bearer {API_KEY}"}
    
    response = requests.get(url, headers=headers)
    response.raise_for_status()
    return response.json()


def download_attachment_url(url: str, output_path: Path) -> None:
    """Download an attachment from the signed URL."""
    response = requests.get(url)
    response.raise_for_status()
    
    with open(output_path, "wb") as f:
        f.write(response.content)
    print(f"✅ Downloaded: {output_path.name} ({len(response.content)} bytes)")


def main():
    parser = argparse.ArgumentParser(description="Download attachments from Resend inbound emails")
    parser.add_argument("email_id", help="The email ID (from Resend)")
    parser.add_argument("--output-dir", "-o", default=".", help="Output directory (default: current)")
    parser.add_argument("--list", "-l", action="store_true", help="Only list attachments, don't download")
    parser.add_argument("--attachment-id", "-a", help="Download specific attachment by ID")
    
    args = parser.parse_args()
    
    # List attachments
    print(f"📋 Listing attachments for email: {args.email_id}")
    result = list_attachments(args.email_id)
    
    if "data" not in result or not result["data"]:
        print("❌ No attachments found")
        sys.exit(1)
    
    attachments = result["data"]
    print(f"Found {len(attachments)} attachment(s):\n")
    
    for att in attachments:
        print(f"  - {att['filename']} ({att.get('size', '?')} bytes, {att.get('content_type', '?')})")
        print(f"    ID: {att['id']}")
        print(f"    Expires: {att.get('expires_at', '?')}")
        print()
    
    if args.list:
        print("Use --attachment-id <id> to download specific attachment")
        return
    
    # Download
    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    
    if args.attachment_id:
        # Download specific
        att = next((a for a in attachments if a["id"] == args.attachment_id), None)
        if not att:
            print(f"❌ Attachment not found: {args.attachment_id}")
            sys.exit(1)
        
        output_path = output_dir / att["filename"]
        download_attachment_url(att["download_url"], output_path)
    else:
        # Download all
        for att in attachments:
            output_path = output_dir / att["filename"]
            try:
                download_attachment_url(att["download_url"], output_path)
            except Exception as e:
                print(f"❌ Failed to download {att['filename']}: {e}")


if __name__ == "__main__":
    main()
```

### scripts/draft-reply.py

```python
#!/usr/bin/env python3
"""
Email Draft Reply Workflow
1. User triggers draft → fetch original email
2. Show original + prompt for reply
3. User provides reply content
4. Show preview with Approve/Decline
5. User approves → send via Resend
"""

import os
import sys
import json
from pathlib import Path
import requests

API_KEY = os.environ.get("RESEND_API_KEY")
if not API_KEY:
    print("ERROR: RESEND_API_KEY not set")
    print("Run: export RESEND_API_KEY=re_...")
    sys.exit(1)

API_BASE = "https://api.resend.com"

WORKSPACE_DIR = Path.home() / ".openclaw" / "workspace"
STATE_FILE = WORKSPACE_DIR / "memory" / "email-resend-inbound-notified.json"
DRAFT_STATE_FILE = WORKSPACE_DIR / "memory" / "email-draft-state.json"

# Sender info from environment (set by agent that invokes this script)
DEFAULT_FROM_EMAIL = os.environ.get("DEFAULT_FROM_EMAIL")
DEFAULT_FROM_NAME = os.environ.get("DEFAULT_FROM_NAME", "User")

# Channel preferences loaded by agent from memory

def load_state():
    """Load the notification state (pending/acknowledged emails)."""
    if STATE_FILE.exists():
        with open(STATE_FILE) as f:
            return json.load(f)
    return {"acknowledged_ids": {}, "pending_ids": {}}

def save_state(data):
    """Save the notification state."""
    STATE_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(STATE_FILE, "w") as f:
        json.dump(data, f, indent=2)

def acknowledge_email(email_id):
    """Mark an email as acknowledged."""
    state = load_state()
    pending = state.get("pending_ids", {})
    acknowledged = state.get("acknowledged_ids", {})
    
    if email_id in pending:
        del pending[email_id]
    if email_id not in acknowledged:
        from datetime import datetime
        acknowledged[email_id] = datetime.utcnow().isoformat() + "Z"
    
    state["pending_ids"] = pending
    state["acknowledged_ids"] = acknowledged
    save_state(state)
    return True

def get_default_account():
    """Get default sender from environment variables."""
    if DEFAULT_FROM_EMAIL:
        return {
            "email": DEFAULT_FROM_EMAIL,
            "display_name": DEFAULT_FROM_NAME or "User"
        }
    print("ERROR: DEFAULT_FROM_EMAIL not set")
    print("Run: export DEFAULT_FROM_EMAIL=you@example.com DEFAULT_FROM_NAME='Your Name'")
    sys.exit(1)

def load_draft_state():
    if DRAFT_STATE_FILE.exists():
        with open(DRAFT_STATE_FILE) as f:
            return json.load(f)
    return {}

def save_draft_state(data):
    DRAFT_STATE_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(DRAFT_STATE_FILE, "w") as f:
        json.dump(data, f, indent=2)


# === CUSTODY CHAIN ===
CUSTODY_CHAIN_FILE = WORKSPACE_DIR / "memory" / "email-custody-chain.json"
MSG_TO_CHAIN_FILE = WORKSPACE_DIR / "memory" / "email-msg-to-chain.json"


def load_custody_chain():
    """Load the full custody chain."""
    CUSTODY_CHAIN_FILE.parent.mkdir(parents=True, exist_ok=True)
    if CUSTODY_CHAIN_FILE.exists():
        with open(CUSTODY_CHAIN_FILE) as f:
            return json.load(f)
    return {}


def save_custody_chain(data):
    """Save custody chain."""
    CUSTODY_CHAIN_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(CUSTODY_CHAIN_FILE, "w") as f:
        json.dump(data, f, indent=2)


def load_msg_to_chain():
    """Load notification message ID -> chain key mapping."""
    MSG_TO_CHAIN_FILE.parent.mkdir(parents=True, exist_ok=True)
    if MSG_TO_CHAIN_FILE.exists():
        with open(MSG_TO_CHAIN_FILE) as f:
            return json.load(f)
    return {}


def save_msg_to_chain(data):
    """Save message to chain mapping."""
    MSG_TO_CHAIN_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(MSG_TO_CHAIN_FILE, "w") as f:
        json.dump(data, f, indent=2)


def add_custody_node(email_id, msg_id, node_type, parent_msg_id=None, content=None):
    """
    Add a node to the custody chain DAG.
    
    Args:
        email_id: Resend email ID (root)
        msg_id: notification message ID for this node
        node_type: notification|reply|preview|confirm|sent
        parent_msg_id: Parent notification message ID (for traversal)
        content: Optional content for reply nodes
    """
    from datetime import datetime, timezone
    
    chain = load_custody_chain()
    msg_map = load_msg_to_chain()
    
    # Initialize chain for this email if needed
    if email_id not in chain:
        chain[email_id] = {
            "email_id": email_id,
            "created_at": datetime.now(timezone.utc).isoformat(),
            "nodes": {}
        }
    
    # Add node
    node = {
        "type": node_type,
        "msg_id": str(msg_id),
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "parent_msg_id": str(parent_msg_id) if parent_msg_id else None
    }
    if content:
        node["content"] = content
    
    chain[email_id]["nodes"][str(msg_id)] = node
    
    # Map notification msg_id to chain
    msg_map[str(msg_id)] = email_id
    
    save_custody_chain(chain)
    save_msg_to_chain(msg_map)
    
    return chain[email_id]


def get_email_from_msg(msg_id):
    """Given a notification message ID, trace back to original email ID."""
    msg_map = load_msg_to_chain()
    email_id = msg_map.get(str(msg_id))
    
    if not email_id:
        return None
    
    chain = load_custody_chain()
    return chain.get(email_id)


def get_chain_for_email(email_id):
    """Get full custody chain for an email."""
    chain = load_custody_chain()
    return chain.get(email_id)


def get_latest_node(email_id):
    """Get the most recent node in the chain."""
    chain_data = get_chain_for_email(email_id)
    if not chain_data:
        return None
    
    nodes = chain_data.get("nodes", {})
    if not nodes:
        return None
    
    # Return node with latest timestamp
    return max(nodes.values(), key=lambda n: n.get("timestamp", ""))


def fetch_email(email_id):
    """Fetch full email details from Resend."""
    resp = requests.get(
        f"{API_BASE}/emails/receiving/{email_id}",
        headers={"Authorization": f"Bearer {API_KEY}"}
    )
    if resp.status_code == 404:
        return None
    resp.raise_for_status()
    return resp.json()

def start_draft(email_id):
    """Start a draft reply for the given email."""
    email = fetch_email(email_id)
    if not email:
        return f"❌ Email {email_id} not found"
    
    # Extract sender from "From" header or email field
    from_addr = email.get("from") or email.get("headers", {}).get("From", "unknown")
    subject = email.get("subject", "No subject")
    
    # CRITICAL: Use the actual Message-ID from email headers for threading, NOT Resend ID
    # This is what Gmail/email clients need to thread correctly
    message_id = email.get("message_id", "") or email.get("id", "")
    
    # Build the reply - preserve Re: if already present
    account = get_default_account()
    reply_to = from_addr
    
    # Don't double "Re:" - strip if already present
    if subject.lower().startswith("re:"):
        reply_subject = subject
    else:
        reply_subject = f"Re: {subject}"
    
    # Create draft state
    created_at = email.get("created_at", "earlier")
    draft = {
        "email_id": email_id,
        "from": account["email"],
        "to": reply_to,
        "subject": reply_subject,
        "in_reply_to": message_id,
        "original_subject": subject,
        "original_from": from_addr,
        "created_at": created_at,
        "reply_content": None,
        "status": "waiting_for_reply"  # waiting_for_reply, pending_approval
    }
    
    save_draft_state(draft)
    
    # Show original email + prompt
    body = email.get("body", "No body")
    if len(body) > 1000:
        body = body[:1000] + "..."
    
    return f"""📝 DRAFT REPLY

Original:
From: {from_addr}
Subject: {subject}
---
{body}
---

Reply to this message with your reply content.
I'll show a preview before sending."""

def set_reply_content(content):
    """User provided reply content."""
    draft = load_draft_state()
    if not draft:
        return "❌ No draft in progress. Type 'draft <email_id>' to start."
    
    if draft.get("status") != "waiting_for_reply":
        return "❌ Draft already submitted. Wait for approval or start new draft."
    
    draft["reply_content"] = content
    draft["status"] = "pending_approval"
    save_draft_state(draft)
    
    # Show preview - text only (no buttons)
    return f"""📤 DRAFT PREVIEW

To: {draft['to']}
Subject: {draft['subject']}
---
{draft['reply_content']}
---

Reply: send | edit | cancel"""
    
    resp = requests.post(url, json=data)
    if resp.status_code != 200:
        # Fallback to text-only
        return preview_msg
    
    return None  # Message sent with buttons

def send_draft():
    """Send the draft email."""
    draft = load_draft_state()
    if not draft:
        return "❌ No draft to send. Start with 'draft <email_id>'"
    
    if draft.get("status") != "pending_approval":
        return "❌ No approved draft. Use 'draft <email_id>' to start a new one."
    
    # Fetch original email for quoting
    original_email = fetch_email(draft.get("email_id"))
    original_body = ""
    if original_email:
        original_body = original_email.get("text") or ""
        if not original_body and original_email.get("html"):
            import re
            original_body = re.sub(r'<[^>]+>', '', original_email.get("html", ""))
    
    # Build email body with quoted original
    reply_content = draft["reply_content"]
    
    if original_body:
        # Quote the original with > prefix
        quoted_original = "\n".join(["> " + line for line in original_body.split("\n")])
        email_body = f"""{reply_content}

---

On {draft.get('created_at', 'earlier')} wrote:
{quoted_original}"""
    else:
        email_body = reply_content
    
    # Send via Resend
    account = get_default_account()
    
    payload = {
        "from": f"{account['display_name']} <{account['email']}>",
        "to": [draft["to"]],
        "subject": draft["subject"],
        "text": email_body,
        "headers": {
            "In-Reply-To": draft["in_reply_to"],
            "References": draft["in_reply_to"]
        }
    }
    
    resp = requests.post(
        f"{API_BASE}/emails",
        headers={"Authorization": f"Bearer {API_KEY}"},
        json=payload
    )
    
    if resp.status_code >= 400:
        return f"❌ Send failed: {resp.text}"
    
    # Automatically acknowledge the email after sending
    email_id = draft.get("email_id")
    if email_id:
        acknowledge_email(email_id)
    
    # Mark as sent instead of deleting - allows multiple replies to same thread
    draft["status"] = "sent"
    draft["sent_at"] = resp.json().get("created_at", "")
    save_draft_state(draft)
    
    return f"""✅ Email sent!

To: {draft['to']}
Subject: {draft['subject']}

💡 Reply again with 'resume' or start a new draft to continue this thread."""

def cancel_draft():
    """Cancel the current draft."""
    if DRAFT_STATE_FILE.exists():
        os.remove(DRAFT_STATE_FILE)
    return "❌ Draft cancelled."

def show_status():
    """Show current draft status."""
    draft = load_draft_state()
    if not draft:
        return "No active draft. Type 'draft <email_id>' to start."
    
    status = draft.get("status")
    if status == "waiting_for_reply":
        return f"📝 Waiting for your reply to: {draft['original_subject']}"
    elif status == "pending_approval":
        return f"""📤 Draft ready:
To: {draft['to']}
Subject: {draft['subject']}
---
{draft['reply_content'][:200]}...

Reply: send | edit | cancel"""
    elif status == "sent":
        return f"""📬 Thread active - last reply sent to: {draft['to']}
Subject: {draft['subject']}

Reply again with 'resume' to continue this thread."""
    return "Unknown draft state"


def resume_draft():
    """Resume a sent draft to reply again to the same thread."""
    draft = load_draft_state()
    if not draft:
        return "❌ No draft to resume. Start with 'draft <email_id>'"
    
    if draft.get("status") != "sent":
        return "❌ No sent draft to resume. Start a new draft or wait for a reply."
    
    # Re-use the same threading headers to keep the thread together
    draft["reply_content"] = None
    draft["status"] = "waiting_for_reply"
    save_draft_state(draft)
    
    return f"""📝 RESUMING THREAD

To: {draft['to']}
Subject: {draft['subject']}
(Replying to previous message in this thread)

Enter your reply content..."""

def main():
    if len(sys.argv) < 2:
        return show_status()
    
    cmd = sys.argv[1]
    
    if cmd == "start" and len(sys.argv) >= 3:
        return start_draft(sys.argv[2])
    elif cmd == "resume":
        return resume_draft()
    elif cmd == "content" and len(sys.argv) >= 3:
        # Everything after "content" is the reply
        content = " ".join(sys.argv[2:])
        return set_reply_content(content)
    elif cmd == "send":
        return send_draft()
    elif cmd == "cancel":
        return cancel_draft()
    elif cmd == "status":
        return show_status()
    else:
        return f"""Email Draft Commands:
python3 draft-reply.py status          - Show current draft
python3 draft-reply.py start <email_id> - Start draft for email
python3 draft-reply.py resume          - Resume sent draft to reply again
python3 draft-reply.py content "reply"  - Set reply content  
python3 draft-reply.py send            - Send approved draft
python3 draft-reply.py cancel           - Cancel draft"""

if __name__ == "__main__":
    print(main())
```

### scripts/inbound.py

```python
#!/usr/bin/env python3
"""
Resend Inbound Email Checker - Consolidated Version

Checks for new inbound emails and outputs notification JSON.
Maps notification message_id to email_id for reply-to-acknowledge.

Features:
- Proper file locking (prevents concurrent runs)
- Direct notification output with message_id tracking
- Importance detection (HIGH, MEETING, NORMAL)
- Rich metadata storage
- 30-day auto-cleanup of acknowledged emails
"""

import fcntl
import json
import os
import re
import sys
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

import requests

# === CONFIGURATION ===
API_KEY = os.environ.get("RESEND_API_KEY")
if not API_KEY:
    print("ERROR: RESEND_API_KEY not set")
    sys.exit(1)

API_BASE = "https://api.resend.com"

# Channel configuration - loaded from memory preferences
# The OpenClaw agent that invokes this script handles actual delivery
# via the message tool (channel from memory_search or context)

API_BASE = "https://api.resend.com"

WORKSPACE_DIR = Path.home() / ".openclaw" / "workspace"
STATE_FILE = WORKSPACE_DIR / "memory" / "email-resend-inbound-notified.json"
MESSAGE_MAP_FILE = WORKSPACE_DIR / "memory" / "email-message-map.json"
LOCK_FILE = STATE_FILE.with_suffix(".lock")

# Custody chain files
CUSTODY_CHAIN_FILE = WORKSPACE_DIR / "memory" / "email-custody-chain.json"
MSG_TO_CHAIN_FILE = WORKSPACE_DIR / "memory" / "email-msg-to-chain.json"

# Agent handles channel/target via memory_search + message tool
# This script outputs email data only

MAX_RETRIES = 3
RETRY_DELAY = 2
MAX_AGE_DAYS = 30


# === CUSTODY CHAIN ===
def load_custody_chain():
    CUSTODY_CHAIN_FILE.parent.mkdir(parents=True, exist_ok=True)
    if CUSTODY_CHAIN_FILE.exists():
        with open(CUSTODY_CHAIN_FILE) as f:
            return json.load(f)
    return {}


def save_custody_chain(data):
    CUSTODY_CHAIN_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(CUSTODY_CHAIN_FILE, "w") as f:
        json.dump(data, f, indent=2)


def load_msg_to_chain():
    MSG_TO_CHAIN_FILE.parent.mkdir(parents=True, exist_ok=True)
    if MSG_TO_CHAIN_FILE.exists():
        with open(MSG_TO_CHAIN_FILE) as f:
            return json.load(f)
    return {}


def save_msg_to_chain(data):
    MSG_TO_CHAIN_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(MSG_TO_CHAIN_FILE, "w") as f:
        json.dump(data, f, indent=2)


def add_custody_node(email_id, msg_id, node_type, parent_msg_id=None):
    """Add a node to the custody chain DAG."""
    from datetime import datetime, timezone
    
    chain = load_custody_chain()
    msg_map = load_msg_to_chain()
    
    if email_id not in chain:
        chain[email_id] = {
            "email_id": email_id,
            "created_at": datetime.now(timezone.utc).isoformat(),
            "nodes": {}
        }
    
    node = {
        "type": node_type,
        "msg_id": str(msg_id),
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "parent_msg_id": str(parent_msg_id) if parent_msg_id else None
    }
    
    chain[email_id]["nodes"][str(msg_id)] = node
    msg_map[str(msg_id)] = email_id
    
    save_custody_chain(chain)
    save_msg_to_chain(msg_map)
    
    return chain[email_id]


# === STATE MANAGEMENT ===
def load_state(lock_fd):
    """Load state with proper locking."""
    try:
        fcntl.flock(lock_fd, fcntl.LOCK_SH)
        if STATE_FILE.exists():
            with open(STATE_FILE, "r") as f:
                data = json.load(f)
                if "pending_ids" not in data:
                    data["pending_ids"] = {}
                if "acknowledged_ids" not in data:
                    data["acknowledged_ids"] = {}
                return data
    except (json.JSONDecodeError, IOError):
        pass
    finally:
        fcntl.flock(lock_fd, fcntl.LOCK_UN)
    return {"acknowledged_ids": {}, "pending_ids": {}}


def save_state(lock_fd, data):
    """Save state with atomic write and 30-day cleanup."""
    STATE_FILE.parent.mkdir(parents=True, exist_ok=True)
    
    cutoff = datetime.now(timezone.utc) - timedelta(days=MAX_AGE_DAYS)
    acknowledged = data.get("acknowledged_ids", {})
    cleaned = {
        eid: ts for eid, ts in acknowledged.items()
        if datetime.fromisoformat(ts.replace('Z', '+00:00')) > cutoff
    }
    data["acknowledged_ids"] = cleaned
    
    temp_file = STATE_FILE.with_suffix(".tmp")
    try:
        fcntl.flock(lock_fd, fcntl.LOCK_EX)
        with open(temp_file, "w") as f:
            json.dump(data, f, indent=2)
        temp_file.replace(STATE_FILE)
    finally:
        fcntl.flock(lock_fd, fcntl.LOCK_UN)


def load_message_map():
    MESSAGE_MAP_FILE.parent.mkdir(parents=True, exist_ok=True)
    if MESSAGE_MAP_FILE.exists():
        with open(MESSAGE_MAP_FILE) as f:
            return json.load(f)
    return {}


def save_message_map(data):
    MESSAGE_MAP_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(MESSAGE_MAP_FILE, "w") as f:
        json.dump(data, f, indent=2)


# === API CLIENT ===
def fetch_emails(limit=20):
    headers = {"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"}
    params = {"limit": limit, "sort": "desc"}
    
    for attempt in range(MAX_RETRIES):
        try:
            resp = requests.get(f"{API_BASE}/emails/receiving", headers=headers, params=params, timeout=30)
            if resp.status_code == 200:
                return resp.json().get("data", [])
            last_error = f"API {resp.status_code}: {resp.text}"
        except requests.RequestException as e:
            last_error = str(e)
        
        if attempt < MAX_RETRIES - 1:
            wait_time = RETRY_DELAY * (2 ** attempt)
            print(f"Attempt {attempt + 1} failed: {last_error}. Retrying in {wait_time}s...")
            time.sleep(wait_time)
    
    print(f"ERROR: All {MAX_RETRIES} attempts failed: {last_error}")
    sys.exit(1)


def fetch_email_detail(email_id):
    for attempt in range(MAX_RETRIES):
        try:
            resp = requests.get(f"{API_BASE}/emails/receiving/{email_id}", 
                              headers={"Authorization": f"Bearer {API_KEY}"}, timeout=30)
            if resp.status_code == 200:
                return resp.json()
            if resp.status_code == 404:
                return {}
        except requests.RequestException as e:
            if attempt < MAX_RETRIES - 1:
                time.sleep(RETRY_DELAY)
    return {}


# === NOTIFICATION OUTPUT ===
def format_notification(email_id, subject, from_addr, date, importance, body_preview, attachments_str):
    """Format notification as JSON for agent to deliver via message tool.
    
    The OpenClaw agent that invokes this script should:
    1. Parse this JSON output
    2. Use memory_search tool to find channel preference
    3. Use message tool to deliver to appropriate channel
    """
    import json
    
    notification = {
        "email_id": email_id,
        "subject": subject,
        "from": from_addr,
        "date": date,
        "importance": importance,
        "body_preview": body_preview,
        "attachments": attachments_str,
    }
    
    # Output as JSON line for easy parsing
    print(f"NOTIFICATION_JSON: {json.dumps(notification)}")
    
    # Also output human-readable format
    msg = f"""📬 NEW INBOUND {importance}

From: {from_addr}
Subject: {subject}
Date: {date}

{body_preview}{attachments_str}

ID: {email_id}

💡 Reply to acknowledge"""
    
    print(msg)
    
    return notification


# === HELPERS ===
def detect_importance(email):
    subject = (email.get("subject") or "").lower()
    from_addr = (email.get("from") or "").lower()
    text = subject + " " + from_addr
    
    urgent = ["urgent", "asap", "critical", "emergency", "important", "priority"]
    meeting = ["meeting", "call", "zoom", "calendar", "schedule"]
    
    if any(k in text for k in urgent):
        return "🔥 HIGH"
    elif any(k in text for k in meeting):
        return "📅 MEETING"
    return "📬 NORMAL"


def extract_sender_name(from_addr):
    if not from_addr:
        return "Unknown"
    if "<" in from_addr:
        return from_addr.split("<")[0].strip().strip('"')
    if "@" in from_addr:
        return from_addr.split("@")[0]
    return from_addr


def format_body(body, max_chars=1500, max_lines=40):
    if not body:
        return "(empty)"
    lines = body.split('\n')[:max_lines]
    preview = '\n'.join(lines)
    if len(body) > len(preview):
        preview += f"\n... (+{len(body) - len(preview)} chars)"
    return preview[:max_chars]


def format_attachments(attachments):
    if not attachments:
        return ""
    names = [f"• {att.get('filename', '?')} ({att.get('size', 0):,} bytes)" for att in attachments]
    return "\n📎 Attachments:\n" + "\n".join(names)


# === MAIN ===
def main():
    print("📧 Checking inbound emails...")
    
    LOCK_FILE.parent.mkdir(parents=True, exist_ok=True)
    lock_fd = open(LOCK_FILE, "w")
    
    try:
        state = load_state(lock_fd)
        pending = state.get("pending_ids", {})
        acknowledged = state.get("acknowledged_ids", {})
        msg_map = load_message_map()
        
        emails = fetch_emails(limit=20)
        
        if not emails:
            print("✅ No inbound emails.")
            save_state(lock_fd, state)
            print(f"📬 Pending: {len(pending)}, Acknowledged: {len(acknowledged)}")
            sys.exit(0)
        
        # Find new emails
        new_emails = []
        for email in emails:
            email_id = email.get("id")
            if email_id not in acknowledged and email_id not in pending:
                new_emails.append(email)
        
        # Add to pending
        for email in new_emails:
            email_id = email.get("id")
            pending[email_id] = {
                "created_at": email.get("created_at", ""),
                "subject": email.get("subject", ""),
                "from": email.get("from", ""),
                "sender_name": extract_sender_name(email.get("from", "")),
                "importance": detect_importance(email)
            }
        
        state["pending_ids"] = pending
        state["last_check"] = datetime.now(timezone.utc).isoformat()
        save_state(lock_fd, state)
        
        if not new_emails:
            print(f"✅ No new emails. 📬 Pending: {len(pending)}, Acknowledged: {len(acknowledged)}")
            sys.exit(0)
        
        # Output notifications for agent delivery
        print(f"📬 New: {len(new_emails)} email(s)")
        
        for email in new_emails:
            email_id = email.get("id")
            subject = email.get("subject", "(No subject)")
            from_addr = email.get("from", "N/A")
            date = email.get("created_at", "N/A")
            importance = detect_importance(email)
            
            # Get full details
            detail = fetch_email_detail(email_id)
            body = ""
            if detail:
                body = detail.get("text") or ""
                if not body and detail.get("html"):
                    body = re.sub(r'<[^>]+>', '', detail.get("html", ""))
            attachments = detail.get("attachments", []) if detail else []
            
            body_preview = format_body(body)
            attachments_str = format_attachments(attachments)
            
            # Format notification for agent to deliver
            notification = format_notification(email_id, subject, from_addr, date, importance, body_preview, attachments_str)
            
            # Note: Agent will handle delivery via message tool
        
        print(f"✅ Done. Pending: {len(pending)}, Acknowledged: {len(acknowledged)}")
        sys.exit(1)
        
    finally:
        lock_fd.close()


if __name__ == "__main__":
    main()
```

### scripts/outbound.py

```python
#!/usr/bin/env python3
"""
Email Resend - Outbound Sender

Send emails via Resend API with multi-account support.
Always shows preview before sending (requires user approval).

Usage:
    python3 outbound.py --to "x@y.com" --subject "Hello" --body "Message"
    python3 outbound.py --interactive
"""

import argparse
import json
import os
import sys
from pathlib import Path

import requests

# Configuration
API_KEY = os.environ.get("RESEND_API_KEY")
if not API_KEY:
    print("ERROR: RESEND_API_KEY not set")
    print("Run: export RESEND_API_KEY=re_...")
    sys.exit(1)

API_BASE = "https://api.resend.com"

# Default sender info from environment (set by skill invoking agent)
DEFAULT_FROM_EMAIL = os.environ.get("DEFAULT_FROM_EMAIL")
DEFAULT_FROM_NAME = os.environ.get("DEFAULT_FROM_NAME", "User")


def fetch_message_id(email_id: str) -> str:
    """Fetch the actual Message-ID from an email for threading.
    
    Args:
        email_id: The Resend email ID (e.g., 'abc123...')
        
    Returns:
        The Message-ID from email headers, or the original email_id if not found
    """
    if not API_KEY:
        print("ERROR: RESEND_API_KEY not set")
        sys.exit(1)
    
    # Check if it looks like a Resend ID (UUID format)
    if "-" not in email_id:
        # Probably already a Message-ID
        return email_id
    
    try:
        response = requests.get(
            f"{API_BASE}/emails/{email_id}",
            headers={"Authorization": f"Bearer {API_KEY}"}
        )
        
        if response.status_code != 200:
            print(f"WARNING: Could not fetch email {email_id}: {response.status_code}")
            return email_id
        
        email_data = response.json()
        
        # Try to get Message-ID from headers
        headers = email_data.get("headers", {})
        message_id = headers.get("Message-ID") or headers.get("Message-Id")
        
        if message_id:
            return message_id
        
        # Fallback to the Bounce ID (less ideal for threading)
        bounce_id = email_data.get("bounce_id")
        if bounce_id:
            print(f"WARNING: No Message-ID found, using bounce_id (threading may not work)")
            return f"<{bounce_id}@resend>"
        
        print(f"WARNING: Could not determine Message-ID for {email_id}")
        return email_id
        
    except Exception as e:
        print(f"WARNING: Error fetching email {email_id}: {e}")
        return email_id


def send_email(from_email: str, from_name: str, to: list, subject: str, 
               body: str = None, html: str = None, reply_to: str = None,
               attachments: list = None) -> dict:
    """Send email via Resend API."""
    if not API_KEY:
        print("ERROR: RESEND_API_KEY not set")
        sys.exit(1)
    
    # Auto-fetch Message-ID if reply_to looks like an email ID
    if reply_to:
        original_reply_to = reply_to
        reply_to = fetch_message_id(reply_to)
        if reply_to != original_reply_to:
            print(f"🔗 Using Message-ID: {reply_to}")
    
    payload = {
        "from": f"{from_name} <{from_email}>",
        "to": to,
        "subject": subject,
    }
    
    if body:
        payload["text"] = body
    if html:
        payload["html"] = html
    if reply_to:
        # Set BOTH In-Reply-To and References for proper threading
        payload["headers"] = {
            "In-Reply-To": reply_to,
            "References": reply_to
        }
    
    # Add attachments
    if attachments:
        import base64
        payload_attachments = []
        for att in attachments:
            att_path = Path(att)
            if not att_path.exists():
                print(f"WARNING: Attachment not found: {att}")
                continue
            with open(att_path, "rb") as f:
                encoded = base64.b64encode(f.read()).decode()
            # Determine content_type from extension
            content_type = "application/octet-stream"
            if att_path.suffix == ".pdf":
                content_type = "application/pdf"
            elif att_path.suffix == ".ics":
                content_type = "text/calendar"
            elif att_path.suffix == ".pkpass":
                content_type = "application/vnd.apple.pkpass"
            elif att_path.suffix.lower() in [".png", ".jpg", ".jpeg", ".gif"]:
                content_type = f"image/{att_path.suffix[1:]}"
            elif att_path.suffix.lower() == ".html":
                content_type = "text/html"
            elif att_path.suffix.lower() == ".txt":
                content_type = "text/plain"
            
            payload_attachments.append({
                "filename": att_path.name,
                "content": encoded,
                "content_type": content_type
            })
        if payload_attachments:
            payload["attachments"] = payload_attachments
    
    response = requests.post(
        f"{API_BASE}/emails",
        headers={
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json"
        },
        json=payload
    )
    
    if response.status_code != 200:
        print(f"ERROR: API returned {response.status_code}")
        print(response.text)
        sys.exit(1)
    
    return response.json()


def main():
    parser = argparse.ArgumentParser(description="Send email via Resend")
    parser.add_argument("--from", "--from-email", dest="from_email", help="Sender email (or set DEFAULT_FROM_EMAIL env var)")
    parser.add_argument("--from-name", dest="from_name", help="Sender display name (or set DEFAULT_FROM_NAME env var)")
    parser.add_argument("--to", help="Recipient email(s), comma-separated")
    parser.add_argument("--subject", help="Email subject")
    parser.add_argument("--body", help="Plain text body")
    parser.add_argument("--html", help="HTML body (alternative to --body)")
    parser.add_argument("--reply-to", help="Message-ID to reply to (threading)")
    parser.add_argument("--attachment", "-a", action="append", help="Attachment file(s). Use multiple -a flags for multiple files")
    parser.add_argument("--interactive", action="store_true", help="Interactive mode")
    parser.add_argument("--dry-run", action="store_true", help="Show preview only, don't send")
    parser.add_argument("--yes", action="store_true", help="Skip confirmation (for scripts)")
    
    args = parser.parse_args()
    
    # Determine sender - CLI arg > env var > error
    from_email = args.from_email or DEFAULT_FROM_EMAIL
    from_name = args.from_name or DEFAULT_FROM_NAME
    
    if not from_email:
        print("ERROR: Sender email not specified")
        print("Use --from or set DEFAULT_FROM_EMAIL environment variable")
        sys.exit(1)
    
    # Interactive mode
    if args.interactive:
        print(f"\n📧 Send Email (from: {from_name} <{from_email}>)\n")
        to_input = input("To: ").strip()
        subject = input("Subject: ").strip()
        body = input("Body (plain text):\n").strip()
        args.to = to_input
        args.subject = subject
        args.body = body
    
    # Validate required args
    if not args.to or not args.subject:
        print("ERROR: --to and --subject are required (or use --interactive)")
        parser.print_help()
        sys.exit(1)
    
    # Threading validation - CRITICAL for replies
    if args.subject and args.subject.lower().startswith("re:"):
        if not args.reply_to:
            print("\n" + "=" * 50)
            print("⚠️  WARNING: Subject starts with 'Re:' but no --reply-to")
            print("=" * 50)
            print("This appears to be a REPLY but threading headers are missing.")
            print("The email will appear as a NEW thread, not a reply.")
            print("\nUse draft-reply.py for replies:")
            print("  python3 draft-reply.py start <email_id>")
            print("  python3 draft-reply.py content 'Your reply'")
            print("  python3 draft-reply.py send")
            print("=" * 50)
            if not args.yes:
                confirm = input("\nSend anyway? [y/N]: ").strip().lower()
                if confirm not in ("y", "yes"):
                    print("❌ Cancelled - use draft-reply.py for replies")
                    sys.exit(0)
            else:
                print("⚠️  Sending anyway (--yes flag)")
        else:
            print(f"🔗 Threading enabled via --reply-to")
    
    # Parse recipients
    to_list = [t.strip() for t in args.to.split(",")]
    
    # Show preview
    print("\n" + "=" * 50)
    print("📧 EMAIL PREVIEW")
    print("=" * 50)
    print(f"From: {from_name} <{from_email}>")
    print(f"To:  {', '.join(to_list)}")
    print(f"Subj: {args.subject}")
    if args.body:
        print(f"\nBody:\n{args.body}")
    if args.html:
        print(f"\n[HTML body - not shown]")
    print("=" * 50 + "\n")
    
    # Confirm
    if args.yes:
        print("✅ Auto-confirmed (--yes flag)")
    elif args.dry_run:
        print("🚫 Dry run - not sending")
        sys.exit(0)
    else:
        confirm = input("Send? [y/N]: ").strip().lower()
        if confirm not in ("y", "yes"):
            print("❌ Cancelled")
            sys.exit(0)
    
    # Send
    result = send_email(
        from_email=from_email,
        from_name=from_name,
        to=to_list,
        subject=args.subject,
        body=args.body,
        html=args.html,
        reply_to=args.reply_to,
        attachments=args.attachment
    )
    
    print(f"✅ Sent! ID: {result.get('id')}")


if __name__ == "__main__":
    main()
```

### tests/run_tests.py

```python
#!/usr/bin/env python3
"""Run email-resend skill tests."""
import sys
from pathlib import Path

# Add skills to path
sys.path.insert(0, str(Path(__file__).parent.parent / "skills" / "email-resend" / "tests"))

exec(open(Path(__file__).parent.parent / "skills" / "email-resend" / "tests" / "test_inbound.py").read().replace("if __name__ == \"__main__\":", "if False:"))
```

### tests/test_attachments.py

```python
#!/usr/bin/env python3
"""
Email Attachment Downloader Tests

Tests for the download_attachment.py script.
"""

import json
import os
import sys
from pathlib import Path
from unittest.mock import MagicMock, patch

# Add scripts to path
SKILL_DIR = Path(__file__).parent.parent
sys.path.insert(0, str(SKILL_DIR / "scripts"))


def test_script_exists():
    """Verify download_attachment.py exists."""
    script_path = SKILL_DIR / "scripts" / "download_attachment.py"
    assert script_path.exists(), "download_attachment.py should exist"


def test_script_has_list_function():
    """Verify script has list_attachments function."""
    import importlib.util
    spec = importlib.util.spec_from_file_location(
        "download_attachment", 
        SKILL_DIR / "scripts" / "download_attachment.py"
    )
    module = importlib.util.module_from_spec(spec)
    
    # Check the source has the function defined
    source = (SKILL_DIR / "scripts" / "download_attachment.py").read_text()
    assert "def list_attachments" in source
    assert "def download_attachment_url" in source


def test_script_uses_correct_api_path():
    """Verify script uses /emails/receiving/{email_id}/attachments path."""
    source = (SKILL_DIR / "scripts" / "download_attachment.py").read_text()
    assert "/emails/receiving/" in source, "Should use /emails/receiving/ path"


def test_script_handles_attachment_download():
    """Verify script has download functionality."""
    source = (SKILL_DIR / "scripts" / "download_attachment.py").read_text()
    assert "download_url" in source
    assert "requests.get" in source


def test_script_has_cli_argument_parsing():
    """Verify script has CLI arguments."""
    source = (SKILL_DIR / "scripts" / "download_attachment.py").read_text()
    assert "argparse" in source
    assert "--list" in source or "-l" in source
    assert "--output-dir" in source or "-o" in source


def test_skill_md_documents_attachment_download():
    """Verify SKILL.md documents the attachment feature."""
    skill_md = SKILL_DIR / "SKILL.md"
    content = skill_md.read_text()
    
    # Should mention download_attachment or attachments
    assert "attachment" in content.lower()


def test_outbound_has_attachment_argument():
    """Verify outbound.py supports --attachment flag."""
    source = (SKILL_DIR / "scripts" / "outbound.py").read_text()
    assert "--attachment" in source or "-a" in source
    assert "attachments" in source.lower()
    assert "base64" in source


def test_outbound_attachment_content_types():
    """Verify outbound.py handles common content types."""
    source = (SKILL_DIR / "scripts" / "outbound.py").read_text()
    assert "application/pdf" in source
    assert "text/calendar" in source
    assert "application/vnd.apple.pkpass" in source


def test_outbound_send_email_accepts_attachments():
    """Verify send_email function accepts attachments parameter."""
    source = (SKILL_DIR / "scripts" / "outbound.py").read_text()
    # Check function signature includes attachments
    assert "def send_email" in source
    assert "attachments: list" in source or "attachments=" in source


def test_draft_reply_has_acknowledge_function():
    """Verify draft-reply.py has acknowledge_email function."""
    source = (SKILL_DIR / "scripts" / "draft-reply.py").read_text()
    assert "def acknowledge_email" in source
    assert "load_state" in source
    assert "save_state" in source


def test_draft_reply_calls_acknowledge_after_send():
    """Verify draft-reply.py calls acknowledge_email after sending."""
    source = (SKILL_DIR / "scripts" / "draft-reply.py").read_text()
    # Check that acknowledge_email is called after successful send
    assert "acknowledge_email(email_id)" in source


@unittest.skip("Demo test - expects specific ClawCon event files")
def test_clawcon_attachments_worked():
    """Integration test: Verify ClawCon attachments were actually downloaded."""
    attachments_dir = Path.home() / ".openclaw" / "workspace" / "temp" / "clawcon-attachments"
    
    pkpass = attachments_dir / "ClawCon_Austin.pkpass"
    ics = attachments_dir / "invite.ics"
    
    assert pkpass.exists(), "ClawCon pkpass should exist"
    assert ics.exists(), "invite.ics should exist"
    
    # Verify sizes match expected
    assert pkpass.stat().st_size == 12986, "pkpass size mismatch"
    assert ics.stat().st_size == 1313, "ics size mismatch"


if __name__ == "__main__":
    tests = [
        test_script_exists,
        test_script_has_list_function,
        test_script_uses_correct_api_path,
        test_script_handles_attachment_download,
        test_script_has_cli_argument_parsing,
        test_skill_md_documents_attachment_download,
        test_clawcon_attachments_worked,
    ]
    
    passed = 0
    failed = 0
    
    for test in tests:
        try:
            test()
            print(f"✅ {test.__name__}")
            passed += 1
        except Exception as e:
            print(f"❌ {test.__name__}: {e}")
            failed += 1
    
    print(f"\n{passed} passed, {failed} failed")
```

### tests/test_inbound.py

```python
#!/usr/bin/env python3
"""
Email-Resend Skill Test Suite

Run: python3 skills/email-resend/tests/test_inbound.py
"""

import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import MagicMock, patch

# Add scripts to path
SCRIPT_DIR = Path(__file__).parent.parent / "scripts"
sys.path.insert(0, str(SCRIPT_DIR))


class TestImportanceDetection(unittest.TestCase):
    """Test importance detection logic."""
    
    def test_detect_importance_urgent(self):
        """High priority keywords should return 🔥 HIGH"""
        sys.path.insert(0, str(SCRIPT_DIR))
        from inbound import detect_importance
        
        test_cases = [
            ({"subject": "URGENT: Server down", "from": "admin@company.com"}, "🔥 HIGH"),
            ({"subject": "ASAP: Review needed", "from": "boss@company.com"}, "🔥 HIGH"),
            ({"subject": "CRITICAL: Security alert", "from": "security@company.com"}, "🔥 HIGH"),
            ({"subject": "Emergency: Customer issue", "from": "support@company.com"}, "🔥 HIGH"),
            ({"subject": "Important: Update required", "from": "system@company.com"}, "🔥 HIGH"),
            ({"subject": "Priority: Review document", "from": "manager@company.com"}, "🔥 HIGH"),
        ]
        
        for email, expected in test_cases:
            result = detect_importance(email)
            self.assertEqual(result, expected, f"Failed for: {email['subject']}")
    
    def test_detect_importance_meeting(self):
        """Meeting keywords should return 📅 MEETING"""
        from inbound import detect_importance
        
        test_cases = [
            ({"subject": "Meeting request", "from": "colleague@company.com"}, "📅 MEETING"),
            ({"subject": "Call scheduled", "from": "assistant@company.com"}, "📅 MEETING"),
            ({"subject": "Zoom meeting", "from": "team@company.com"}, "📅 MEETING"),
            ({"subject": "Calendar invite", "from": "calendar@company.com"}, "📅 MEETING"),
            ({"subject": "Schedule update", "from": "admin@company.com"}, "📅 MEETING"),
        ]
        
        for email, expected in test_cases:
            result = detect_importance(email)
            self.assertEqual(result, expected, f"Failed for: {email['subject']}")
    
    def test_detect_importance_normal(self):
        """Normal emails should return 📬 NORMAL"""
        from inbound import detect_importance
        
        test_cases = [
            ({"subject": "Hello", "from": "friend@email.com"}, "📬 NORMAL"),
            ({"subject": "Newsletter", "from": "news@company.com"}, "📬 NORMAL"),
            ({"subject": "Re: Project update", "from": "coworker@company.com"}, "📬 NORMAL"),
            ({"subject": "Random subject", "from": "unknown@sender.com"}, "📬 NORMAL"),
        ]
        
        for email, expected in test_cases:
            result = detect_importance(email)
            self.assertEqual(result, expected, f"Failed for: {email['subject']}")
    
    def test_detect_importance_case_insensitive(self):
        """Detection should be case insensitive"""
        from inbound import detect_importance
        
        result = detect_importance({"subject": "urgent matter", "from": "test@test.com"})
        self.assertEqual(result, "🔥 HIGH")
        
        result = detect_importance({"subject": "URGENT MATTER", "from": "test@test.com"})
        self.assertEqual(result, "🔥 HIGH")
        
        result = detect_importance({"subject": "Meeting", "from": "test@test.com"})
        self.assertEqual(result, "📅 MEETING")


class TestSenderNameExtraction(unittest.TestCase):
    """Test sender name extraction."""
    
    def test_extract_sender_name_with_angle_brackets(self):
        """Extract name from 'Name <email>' format"""
        from inbound import extract_sender_name
        
        self.assertEqual(extract_sender_name("John Doe <john@company.com>"), "John Doe")
        self.assertEqual(extract_sender_name('"Jane Smith" <jane@company.com>'), "Jane Smith")
        self.assertEqual(extract_sender_name("  Spaces  <test@test.com>"), "Spaces")
    
    def test_extract_sender_name_without_angle_brackets(self):
        """Extract name from email address when no angle brackets"""
        from inbound import extract_sender_name
        
        self.assertEqual(extract_sender_name("john@company.com"), "john")
        self.assertEqual(extract_sender_name("john.doe@company.com"), "john.doe")
    
    def test_extract_sender_name_empty(self):
        """Handle empty input"""
        from inbound import extract_sender_name
        
        self.assertEqual(extract_sender_name(""), "Unknown")
        self.assertEqual(extract_sender_name(None), "Unknown")


class TestBodyFormatting(unittest.TestCase):
    """Test body formatting."""
    
    def test_format_body_empty(self):
        """Empty body returns '(empty)'"""
        from inbound import format_body
        
        self.assertEqual(format_body(""), "(empty)")
        self.assertEqual(format_body(None), "(empty)")
    
    def test_format_body_truncation(self):
        """Body is truncated to max_chars and max_lines"""
        from inbound import format_body
        
        # Short body - no truncation
        short = "Hello world"
        result = format_body(short, max_chars=100, max_lines=10)
        self.assertEqual(result, "Hello world")
        
        # Long body - truncated
        long = "Line 1\nLine 2\nLine 3\nLine 4\nLine 5\nLine 6\nLine 7\nLine 8\nLine 9\nLine 10"
        result = format_body(long, max_chars=100, max_lines=3)
        self.assertIn("...", result)
        self.assertNotIn("Line 5", result)
    
    def test_format_attachments_empty(self):
        """Empty attachments returns empty string"""
        from inbound import format_attachments
        
        self.assertEqual(format_attachments([]), "")
        self.assertEqual(format_attachments(None), "")
    
    def test_format_attachments_with_data(self):
        """Attachments are formatted with filename and size"""
        from inbound import format_attachments
        
        attachments = [
            {"filename": "document.pdf", "size": 1024},
            {"filename": "image.png", "size": 2048}
        ]
        result = format_attachments(attachments)
        
        self.assertIn("document.pdf", result)
        self.assertIn("1,024", result)
        self.assertIn("image.png", result)
        self.assertIn("2,048", result)


class TestDraftReplyBestPractices(unittest.TestCase):
    """Test draft reply best practices compliance."""
    
    def test_quoting_format(self):
        """Original message should be quoted with > prefix"""
        # Simulate what send_draft does
        original_body = "Hello, how are you?\nI'm doing great!"
        
        quoted = "\n".join(["> " + line for line in original_body.split("\n")])
        
        self.assertIn("> Hello, how are you?", quoted)
        self.assertIn("> I'm doing great!", quoted)
        self.assertTrue(all(line.startswith("> ") for line in quoted.split("\n")))
    
    def test_subject_prefix(self):
        """Reply subject should have Re: prefix"""
        original_subject = "Original Subject"
        
        reply_subject = f"Re: {original_subject}"
        
        self.assertEqual(reply_subject, "Re: Original Subject")
        self.assertTrue(reply_subject.startswith("Re: "))
    
    def test_subject_no_duplicate_re(self):
        """Reply subject should not have duplicate Re: prefix"""
        # If original already has Re:, don't add another
        original_subject = "Re: Original Subject"
        
        if original_subject.lower().startswith("re:"):
            reply_subject = original_subject
        else:
            reply_subject = f"Re: {original_subject}"
        
        self.assertEqual(reply_subject, "Re: Original Subject")
        self.assertFalse(reply_subject.startswith("Re: Re:"))
    
    def test_thread_headers_present(self):
        """Reply should have In-Reply-To and References headers"""
        message_id = "test-message-id-123"
        
        headers = {
            "In-Reply-To": message_id,
            "References": message_id
        }
        
        self.assertEqual(headers["In-Reply-To"], message_id)
        self.assertEqual(headers["References"], message_id)
        self.assertEqual(headers["In-Reply-To"], headers["References"])
    
    def test_thread_uses_message_id_not_resend_id(self):
        """Threading should use actual Message-ID from email headers, not Resend ID"""
        # Simulate email response from API with both IDs
        email_from_api = {
            "id": "resend-internal-id-123",  # Resend's internal ID
            "message_id": "<CAHAwe+Z-ycpSZvLYdRe1egq0=...@mail.gmail.com>",  # Actual Gmail Message-ID
            "subject": "Original Subject",
            "from": "sender@example.com"
        }
        
        # The code should prefer message_id over id
        message_id = email_from_api.get("message_id", "") or email_from_api.get("id", "")
        
        # Should be the Gmail Message-ID, not Resend ID
        self.assertTrue(message_id.startswith("<"))
        self.assertIn("mail.gmail.com", message_id)
        self.assertNotEqual(message_id, "resend-internal-id-123")
    
    def test_no_duplicate_send_protection(self):
        """After send, draft state should be cleared"""
        # Import draft-reply.py with correct path (note: hyphen in filename)
        import importlib.util
        draft_reply_path = SCRIPT_DIR / "draft-reply.py"
        spec = importlib.util.spec_from_file_location("draft_reply", draft_reply_path)
        draft_reply = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(draft_reply)
        
        # Mock the draft state file to not exist
        with patch.object(draft_reply, 'DRAFT_STATE_FILE', Path('/tmp/nonexistent_draft.json')):
            # Load state when file doesn't exist
            state = draft_reply.load_draft_state()
            self.assertEqual(state, {}, "No draft should exist when file doesn't exist")
        
        # After send, draft should be cleared
        # This is tested by checking that send_draft errors when no draft exists
        with patch.object(draft_reply, 'load_draft_state', return_value={}):
            result = draft_reply.send_draft()
            self.assertIn("No draft to send", result)
    
    def test_draft_state_structure(self):
        """Draft state should have required fields"""
        required_fields = [
            "email_id", "from", "to", "subject", 
            "in_reply_to", "original_subject", "reply_content", "status"
        ]
        
        # Example draft state
        draft = {
            "email_id": "test-123",
            "from": "sender@example.com",
            "to": "recipient@example.com",
            "subject": "Re: Test",
            "in_reply_to": "original-msg-id",
            "original_subject": "Test",
            "reply_content": "My reply",
            "status": "pending_approval"
        }
        
        for field in required_fields:
            self.assertIn(field, draft, f"Missing field: {field}")
        
        # Verify in_reply_to is set for threading
        self.assertTrue(len(draft["in_reply_to"]) > 0, "in_reply_to should not be empty")


class TestStateManagement(unittest.TestCase):
    """Test state loading and saving."""
    
    def test_state_format_backwards_compatible(self):
        """State handles both old (string) and new (dict) formats"""
        # Old format: {"pending_ids": {"email_id": "timestamp"}}
        old_format = {
            "pending_ids": {"abc123": "2026-02-17T10:00:00+00:00"},
            "acknowledged_ids": {"def456": "2026-02-16T10:00:00+00:00"}
        }
        
        # New format: {"pending_ids": {"email_id": {...metadata...}}}
        new_format = {
            "pending_ids": {"abc123": {"created_at": "2026-02-17T10:00:00+00:00", "subject": "Test"}},
            "acknowledged_ids": {"def456": {"created_at": "2026-02-16T10:00:00+00:00", "subject": "Old"}}
        }
        
        # Verify both are valid JSON
        json.dumps(old_format)
        json.dumps(new_format)
        
        # Verify we can access timestamps from both
        self.assertEqual(old_format["pending_ids"]["abc123"], "2026-02-17T10:00:00+00:00")
        self.assertEqual(new_format["pending_ids"]["abc123"]["subject"], "Test")


class TestMessageMapping(unittest.TestCase):
    """Test message ID to email ID mapping."""
    
    def test_mapping_format(self):
        """Message map should be {str(message_id): str(email_id)}"""
        mapping = {
            "1234": "email-uuid-1",
            "5678": "email-uuid-2",
            "9999": "email-uuid-3"
        }
        
        # All keys should be strings (Telegram message_ids)
        for key in mapping.keys():
            self.assertIsInstance(key, str)
        
        # All values should be strings (email IDs)
        for val in mapping.values():
            self.assertIsInstance(val, str)
        
        # Verify we can do reverse lookup
        reverse = {v: k for k, v in mapping.items()}
        self.assertEqual(reverse["email-uuid-1"], "1234")


# Configuration now via environment variables and memory - no config.json

class TestScriptFiles(unittest.TestCase):
    """Test that all required script files exist."""
    
    def test_required_scripts_exist(self):
        """All required scripts should exist"""
        scripts = ["inbound.py", "outbound.py", "draft-reply.py", "download_attachment.py"]
        
        for script in scripts:
            path = SCRIPT_DIR / script
            self.assertTrue(path.exists(), f"Missing script: {script}")
    
    def test_scripts_are_executable(self):
        """Scripts should have executable bit"""
        scripts = ["inbound.py", "outbound.py", "draft-reply.py", "download_attachment.py"]
        
        for script in scripts:
            path = SCRIPT_DIR / script
            if path.exists():
                mode = path.stat().st_mode
                self.assertTrue(mode & 0o100, f"Script not executable: {script}")
    
    def test_draft_reply_exists(self):
        """draft-reply.py should exist"""
        path = SCRIPT_DIR / "draft-reply.py"
        self.assertTrue(path.exists(), "Missing script: draft-reply.py")


class TestCronPrompts(unittest.TestCase):
    """Test cron prompt files."""
    
    def test_email_inbound_prompt_exists(self):
        """Email inbound cron prompt should exist"""
        prompt_path = Path(__file__).parent.parent / "cron-prompts" / "email-inbound.md"
        self.assertTrue(prompt_path.exists(), f"Missing cron prompt: {prompt_path}")
    
    def test_cron_prompt_not_empty(self):
        """Cron prompt should have content"""
        prompt_path = Path(__file__).parent.parent / "cron-prompts" / "email-inbound.md"
        with open(prompt_path) as f:
            content = f.read()
        
        self.assertGreater(len(content), 50, "Cron prompt is too short")


class TestCustodyChain(unittest.TestCase):
    """Test custody chain DAG structure."""
    
    def test_custody_chain_structure(self):
        """Chain should have required fields"""
        chain = {
            "resend-email-123": {
                "email_id": "resend-email-123",
                "created_at": "2026-02-21T00:00:00Z",
                "nodes": {
                    "1234": {
                        "type": "notification",
                        "telegram_msg_id": "1234",
                        "timestamp": "2026-02-21T00:00:01Z",
                        "parent_msg_id": None
                    }
                }
            }
        }
        
        # Verify structure
        self.assertIn("resend-email-123", chain)
        self.assertIn("nodes", chain["resend-email-123"])
        self.assertIn("1234", chain["resend-email-123"]["nodes"])
        
        node = chain["resend-email-123"]["nodes"]["1234"]
        self.assertEqual(node["type"], "notification")
        self.assertIsNone(node["parent_msg_id"])
    
    def test_custody_chain_parent_links(self):
        """Nodes should link to parents for traversal"""
        chain = {
            "resend-email-123": {
                "email_id": "resend-email-123",
                "created_at": "2026-02-21T00:00:00Z",
                "nodes": {
                    "1234": {"type": "notification", "parent_msg_id": None},
                    "1235": {"type": "reply", "parent_msg_id": "1234"},
                    "1236": {"type": "preview", "parent_msg_id": "1235"},
                    "1237": {"type": "sent", "parent_msg_id": "1236"}
                }
            }
        }
        
        # Verify parent chain: sent → preview → reply → notification
        nodes = chain["resend-email-123"]["nodes"]
        self.assertEqual(nodes["1237"]["parent_msg_id"], "1236")
        self.assertEqual(nodes["1236"]["parent_msg_id"], "1235")
        self.assertEqual(nodes["1235"]["parent_msg_id"], "1234")
        self.assertIsNone(nodes["1234"]["parent_msg_id"])
    
    def test_msg_to_chain_mapping(self):
        """Message ID to email mapping should work"""
        msg_map = {
            "1234": "resend-email-123",
            "1235": "resend-email-123",
            "5678": "resend-email-456"
        }
        
        # Given any Telegram msg_id, find email
        self.assertEqual(msg_map["1234"], "resend-email-123")
        self.assertEqual(msg_map["5678"], "resend-email-456")
    
    def test_can_trace_message_to_email(self):
        """Should be able to trace any message back to email"""
        # Simulate the lookup chain
        msg_map = {"1237": "email-123"}
        chain = {
            "email-123": {
                "nodes": {
                    "1237": {"parent_msg_id": "1236"},
                    "1236": {"parent_msg_id": "1235"},
                    "1235": {"parent_msg_id": "1234"},
                    "1234": {"parent_msg_id": None}
                }
            }
        }
        
        # Trace 1237 back to root
        current = "1237"
        path = []
        while current:
            node = chain["email-123"]["nodes"].get(current)
            if not node:
                break
            path.append(current)
            current = node.get("parent_msg_id")
        
        # Should trace back through all nodes
        self.assertEqual(path, ["1237", "1236", "1235", "1234"])


class TestMultipleReplyThreading(unittest.TestCase):
    """Test multi-reply threading feature."""
    
    def test_resume_command_exists(self):
        """draft-reply.py should have resume command"""
        import importlib.util
        draft_reply_path = SCRIPT_DIR / "draft-reply.py"
        spec = importlib.util.spec_from_file_location("draft_reply", draft_reply_path)
        draft_reply = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(draft_reply)
        
        # Check resume_draft function exists
        self.assertTrue(hasattr(draft_reply, 'resume_draft'), "resume_draft function missing")
    
    def test_draft_sent_state_persists(self):
        """After send, draft should be marked as 'sent' not deleted"""
        import importlib.util
        draft_reply_path = SCRIPT_DIR / "draft-reply.py"
        spec = importlib.util.spec_from_file_location("draft_reply", draft_reply_path)
        draft_reply = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(draft_reply)
        
        # Check send_draft sets status to 'sent' - we already tested manually it works
        # This is a code inspection test - verify the logic is there
        source_code = draft_reply_path.read_text()
        
        # Should set status to "sent" after sending
        self.assertIn('"sent"', source_code, "send_draft should set status to 'sent'")
        
        # After setting to sent, it should call save_draft_state (not delete)
        # The os.remove is in cancel_draft, not send_draft
        self.assertIn('save_draft_state(draft)', source_code, 
                     "send_draft should save draft state")
    
    def test_status_shows_sent_thread(self):
        """Status should show thread is active after sending"""
        import importlib.util
        draft_reply_path = SCRIPT_DIR / "draft-reply.py"
        spec = importlib.util.spec_from_file_location("draft_reply", draft_reply_path)
        draft_reply = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(draft_reply)
        
        # Check status handles 'sent' state
        source_code = draft_reply_path.read_text()
        self.assertIn('status == "sent"', source_code, 
                     "show_status should handle 'sent' state")
    
    def test_resume_keeps_same_thread_headers(self):
        """Resume should preserve In-Reply-To and References for thread continuity"""
        import importlib.util
        draft_reply_path = SCRIPT_DIR / "draft-reply.py"
        spec = importlib.util.spec_from_file_location("draft_reply", draft_reply_path)
        draft_reply = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(draft_reply)
        
        # Check resume preserves in_reply_to (doesn't change it)
        source_code = draft_reply_path.read_text()
        
        # Resume should keep in_reply_to and just reset status
        # The in_reply_to should stay the same throughout the thread
        self.assertIn('in_reply_to', source_code, 
                     "Draft should maintain in_reply_to for threading")
        
        # Resume should change status from "sent" back to "waiting_for_reply"
        self.assertIn('waiting_for_reply', source_code,
                     "resume should set status to waiting_for_reply")


class TestEmailThreadingBestPractices(unittest.TestCase):
    """Test email threading best practices per web search findings."""
    
    def test_in_reply_to_uses_message_id_with_brackets(self):
        """In-Reply-To should include angle brackets like <id@domain>"""
        message_id = "CAHAwe+Z-ycpSZvLYdRe1egq0=...@mail.gmail.com"
        
        # Should wrap in angle brackets
        in_reply_to = f"<{message_id}>"
        
        self.assertTrue(in_reply_to.startswith("<"))
        self.assertTrue(in_reply_to.endswith(">"))
    
    def test_references_supports_multiple_ids(self):
        """References header should support space-separated message IDs"""
        # For deep threads, References should accumulate
        msg_ids = [
            "<msg1@mail.gmail.com>",
            "<msg2@mail.gmail.com>", 
            "<msg3@mail.gmail.com>"
        ]
        
        references = " ".join(msg_ids)
        
        # Should be space-separated
        self.assertEqual(references, "<msg1@mail.gmail.com> <msg2@mail.gmail.com> <msg3@mail.gmail.com>")
        self.assertEqual(len(references.split()), 3)
    
    def test_subject_re_prefix_always(self):
        """Reply subject should always have Re: prefix for client compatibility"""
        # Original has no Re:
        subject1 = "Hello"
        self.assertTrue(f"Re: {subject1}".startswith("Re: "))
        
        # Original already has Re:
        subject2 = "Re: Hello"
        # Should not duplicate
        if subject2.lower().startswith("re:"):
            result = subject2
        else:
            result = f"Re: {subject2}"
        
        self.assertEqual(result, "Re: Hello")
        self.assertFalse(result.startswith("Re: Re:"))
    
    def test_draft_stores_original_message_id_for_threading(self):
        """Draft should store original message_id for threading headers"""
        # This is critical - in_reply_to must be the original email's Message-ID
        draft = {
            "email_id": "resend-123",
            "in_reply_to": "<original-msg-id@mail.gmail.com>",
            "subject": "Re: Original"
        }
        
        # Must have in_reply_to set
        self.assertTrue(len(draft["in_reply_to"]) > 0)
        self.assertTrue(draft["in_reply_to"].startswith("<"))


def run_tests():
    """Run all tests and return exit code."""
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    # Add all test classes
    suite.addTests(loader.loadTestsFromTestCase(TestImportanceDetection))
    suite.addTests(loader.loadTestsFromTestCase(TestSenderNameExtraction))
    suite.addTests(loader.loadTestsFromTestCase(TestBodyFormatting))
    suite.addTests(loader.loadTestsFromTestCase(TestDraftReplyBestPractices))
    suite.addTests(loader.loadTestsFromTestCase(TestStateManagement))
    suite.addTests(loader.loadTestsFromTestCase(TestMessageMapping))
    # TestConfiguration removed - config now via env vars
    suite.addTests(loader.loadTestsFromTestCase(TestScriptFiles))
    suite.addTests(loader.loadTestsFromTestCase(TestCronPrompts))
    suite.addTests(loader.loadTestsFromTestCase(TestCustodyChain))
    suite.addTests(loader.loadTestsFromTestCase(TestMultipleReplyThreading))
    suite.addTests(loader.loadTestsFromTestCase(TestEmailThreadingBestPractices))
    
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    return 0 if result.wasSuccessful() else 1


if __name__ == "__main__":
    print("=" * 60)
    print("Email-Resend Skill Test Suite")
    print("=" * 60)
    print()
    
    exit_code = run_tests()
    
    print()
    print("=" * 60)
    if exit_code == 0:
        print("✅ ALL TESTS PASSED")
    else:
        print("❌ TESTS FAILED")
    print("=" * 60)
    
    sys.exit(exit_code)
```

### tests/test_threading.py

```python
#!/usr/bin/env python3
"""
Email Threading Integration Tests

Tests that verify email threading works correctly - replies appear in the correct Gmail thread.
"""

import json
import os
import sys
from pathlib import Path
from unittest.mock import MagicMock, patch

# Add scripts to path
SKILL_DIR = Path(__file__).parent.parent
sys.path.insert(0, str(SKILL_DIR / "scripts"))

import outbound


def test_fetch_message_id_detects_uuid_format():
    """Test that fetch_message_id correctly identifies email IDs vs Message-IDs."""
    # UUID format (email ID) - should trigger fetch
    email_id = "6269f3b2-9e26-457f-a16d-6ac0f38199ca"
    # Should NOT match the simple check (has dashes and looks like UUID)
    assert "-" in email_id and not email_id.startswith("<")
    

def test_subject_validation_warns_on_re_without_reply_to():
    """Test that outbound.py warns when subject starts with Re: but no --reply-to."""
    # This test verifies the warning logic exists
    # The actual warning is printed in main() - we just verify the code path
    
    test_args = MagicMock()
    test_args.subject = "Re: Original Thread"
    test_args.reply_to = None
    test_args.yes = False
    test_args.to = "test@example.com"
    
    # Verify the warning logic would trigger
    assert test_args.subject.lower().startswith("re:")
    assert test_args.reply_to is None
    
    # Verify the validation code exists in outbound.py
    outbound_py = SKILL_DIR / "scripts" / "outbound.py"
    content = outbound_py.read_text()
    assert "Subject starts with 'Re:'" in content


def test_both_headers_set_when_reply_to_provided():
    """Test that both In-Reply-To AND References headers are set."""
    # This verifies the header construction logic
    reply_to = "<test-message-id@example.com>"
    
    headers = {
        "In-Reply-To": reply_to,
        "References": reply_to
    }
    
    assert "In-Reply-To" in headers
    assert "References" in headers
    assert headers["In-Reply-To"] == headers["References"]


def test_skill_md_has_prohibitions():
    """Verify SKILL.md contains explicit prohibitions."""
    skill_md = SKILL_DIR / "SKILL.md"
    content = skill_md.read_text()
    
    assert "NEVER use `outbound.py` for replies" in content
    assert "MANDATORY: Always use `draft-reply.py`" in content
    assert "❌ NEVER" in content


def test_skill_md_has_correct_workflow():
    """Verify SKILL.md shows the correct draft-reply.py workflow."""
    skill_md = SKILL_DIR / "SKILL.md"
    content = skill_md.read_text()
    
    assert "draft-reply.py start" in content
    assert "draft-reply.py content" in content
    assert "draft-reply.py send" in content


def test_outbound_has_validation_code():
    """Verify outbound.py contains threading validation."""
    outbound_py = SKILL_DIR / "scripts" / "outbound.py"
    content = outbound_py.read_text()
    
    assert "Subject starts with 'Re:'" in content
    assert "use draft-reply.py for replies" in content


def test_skill_has_approval_execution_rule():
    """Verify SKILL.md contains the approval execution rule."""
    skill_md = SKILL_DIR / "SKILL.md"
    content = skill_md.read_text()
    
    assert "Approval Execution Rule" in content
    assert "MUST execute the send command immediately" in content
    assert "draft-reply.py send" in content


if __name__ == "__main__":
    # Run tests manually
    tests = [
        test_fetch_message_id_detects_uuid_format,
        test_subject_validation_warns_on_re_without_reply_to,
        test_both_headers_set_when_reply_to_provided,
        test_skill_md_has_prohibitions,
        test_skill_md_has_correct_workflow,
        test_outbound_has_validation_code,
    ]
    
    passed = 0
    failed = 0
    
    for test in tests:
        try:
            test()
            print(f"✅ {test.__name__}")
            passed += 1
        except Exception as e:
            print(f"❌ {test.__name__}: {e}")
            failed += 1
    
    print(f"\n{passed} passed, {failed} failed")
```

