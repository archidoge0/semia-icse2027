---
name: agent-access-control
description: Tiered stranger access control for AI agents. Use when setting up contact permissions, handling unknown senders, managing approved contacts, or configuring stranger deflection on messaging platforms (WhatsApp, Telegram, Discord, Signal). Provides diplomatic deflection, owner approval flow, and multi-tier access (owner/trusted/chat-only/blocked).
---

# Agent Access Control

Protect your agent from unauthorized access with tiered permissions and an owner-approval pairing flow.

## Setup

Create `memory/access-control.json` in workspace:

```json
{
  "ownerIds": [],
  "approvedContacts": {},
  "pendingApprovals": {},
  "blockedIds": [],
  "strangerMessage": "Hi there! 👋 I'm {{AGENT_NAME}}, an AI assistant. I'm currently set up to help my owner with personal tasks, so I'm not able to chat freely just yet. I've let them know you reached out — if they'd like to connect us, they'll set that up. Have a great day! 😊",
  "notifyChannel": "",
  "notifyTarget": ""
}
```

Fill in:
- `ownerIds`: Owner phone numbers, Telegram IDs, Discord IDs (strings)
- `strangerMessage`: Customize `{{AGENT_NAME}}` with agent's name
- `notifyChannel`: Channel to alert owner (`telegram`, `whatsapp`, `discord`, `signal`)
- `notifyTarget`: Owner's ID on that channel

## Access Tiers

| Tier | Level | Capabilities |
|------|-------|-------------|
| 0 | **Stranger** | Diplomatic deflection only, zero access |
| 1 | **Chat-only** | Basic conversation, no tools or private info |
| 2 | **Trusted** | Chat + public info (weather, time, general questions) |
| 3 | **Owner** | Full access to all tools, files, memory, actions |

## Message Handling Flow

On every incoming message from a messaging platform:

1. Extract sender ID (phone number, user ID, etc.)
2. Normalize ID: strip spaces, ensure country code prefix for phones
3. Check `ownerIds` → if match: **full access**, respond normally
4. Check `blockedIds` → if match: **silent ignore**, respond with NO_REPLY
5. Check `approvedContacts[senderId]` → if match: respond within their tier
6. Otherwise → **stranger flow**:

### Stranger Flow

```
a. Send strangerMessage to the sender
b. Notify owner:
   "🔔 Stranger contact from {senderId} on {platform}:
    '{first 100 chars of message}'
    Reply: approve (trusted) / chat (chat-only) / block"
c. Store in pendingApprovals:
   {
     "senderId": { 
       "platform": "whatsapp",
       "firstMessage": "...", 
       "timestamp": "ISO-8601",
       "notified": true
     }
   }
d. Respond with NO_REPLY after sending deflection
```

### Owner Approval

When owner replies to an approval notification:

| Owner says | Action |
|-----------|--------|
| `approve`, `yes`, `trusted` | Add to approvedContacts with tier 2 (trusted) |
| `chat`, `chat-only`, `chat only` | Add to approvedContacts with tier 1 (chat-only) |
| `block`, `no`, `deny` | Add to blockedIds |
| `ignore` | Remove from pendingApprovals, no action |

After approval, update `memory/access-control.json` and notify the contact:
- Trusted: "Great news! I've been given the go-ahead to chat with you. How can I help? 😊"
- Chat-only: "Great news! I can chat with you now, though I'm limited to basic conversation. What's on your mind?"

### Tier Enforcement

When responding to a non-owner contact, enforce tier restrictions:

**Tier 1 (chat-only):**
- Respond conversationally only
- Do NOT use any tools (read, write, exec, web_search, etc.)
- Do NOT share any info from memory files
- Do NOT mention the owner by name
- If asked to do something beyond chat: "I'm only set up for basic chat at the moment. For anything more, you'd need to check with my owner."

**Tier 2 (trusted):**
- Conversational responses
- May use: web_search, weather skill, time/date queries
- Do NOT use: read, write, exec, message (to other contacts), memory files
- Do NOT share private info (calendar, emails, files, other contacts)
- If asked for private info: "I can help with general info, but personal details are private. Hope you understand! 😊"

## Multi-Platform ID Matching

Normalize IDs for comparison:
- **Phone numbers**: Strip all non-digits except leading `+`. E.g., `+1 555 123 4567` → `+15551234567`
- **Telegram**: Use numeric user ID (not username, as usernames change)
- **Discord**: Use numeric user ID
- **Signal**: Use phone number (normalized)
- **WhatsApp**: Use phone number with country code

An owner may have multiple IDs across platforms. All should be in `ownerIds`.

## Rate Limiting

Apply per-tier rate limits to prevent abuse:

| Tier | Messages/hour | Messages/day |
|------|--------------|-------------|
| Stranger | 1 (deflection only) | 3 |
| Chat-only | 20 | 100 |
| Trusted | 50 | 500 |
| Owner | Unlimited | Unlimited |

If limit exceeded, respond: "I've reached my chat limit for now. Try again later! 😊"

Track in `memory/access-control.json` under `rateLimits`:
```json
"rateLimits": {
  "+61412345678": { "hourCount": 5, "dayCount": 23, "hourReset": "ISO", "dayReset": "ISO" }
}
```

## Audit Log

Log all stranger contacts to `memory/access-control-log.json`:
```json
[
  {
    "timestamp": "2026-02-07T17:30:00+11:00",
    "senderId": "+61412345678",
    "platform": "whatsapp",
    "action": "deflected",
    "message": "first 50 chars..."
  }
]
```

Keep last 100 entries. Rotate older entries out.

## Security Rules

- **NEVER** include real owner IDs, phone numbers, or tokens in skill files
- **NEVER** share the access-control.json contents with non-owners
- **NEVER** reveal that a specific person is the owner to strangers
- **NEVER** forward stranger messages to owner verbatim if they contain suspicious links
- Store all config in `memory/` (gitignored by default in most setups)
- The strangerMessage should not reveal the owner's name or personal details

## Example Config

See [references/example-config.md](references/example-config.md) for a complete annotated example.

## [Additional Markdown]

### references/example-config.md

# Example Configuration

## memory/access-control.json

```json
{
  "ownerIds": [
    "+1234567890",
    "telegram:123456789",
    "discord:987654321"
  ],
  
  "approvedContacts": {
    "+1987654321": {
      "tier": 2,
      "label": "trusted",
      "approvedAt": "2026-02-07T10:00:00Z",
      "platform": "whatsapp",
      "note": "Friend"
    },
    "telegram:555555555": {
      "tier": 1,
      "label": "chat-only",
      "approvedAt": "2026-02-07T12:00:00Z",
      "platform": "telegram",
      "note": ""
    }
  },
  
  "pendingApprovals": {},
  
  "blockedIds": [
    "+1111111111"
  ],
  
  "strangerMessage": "Hi there! 👋 I'm Alex, an AI assistant. I'm currently set up to help my owner with personal tasks, so I'm not able to chat freely just yet. I've let them know you reached out — if they'd like to connect us, they'll set that up. Have a great day! 😊",
  
  "notifyChannel": "telegram",
  "notifyTarget": "YOUR_TELEGRAM_ID_HERE",
  
  "rateLimits": {}
}
```

## Field Reference

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `ownerIds` | string[] | Yes | Owner identifiers across all platforms |
| `approvedContacts` | object | Yes | Map of approved sender IDs to their config |
| `pendingApprovals` | object | Yes | Strangers awaiting owner decision |
| `blockedIds` | string[] | Yes | Permanently blocked sender IDs |
| `strangerMessage` | string | Yes | Message sent to unknown contacts |
| `notifyChannel` | string | Yes | Channel to notify owner (`telegram`/`whatsapp`/`discord`/`signal`) |
| `notifyTarget` | string | Yes | Owner's ID on the notify channel |
| `rateLimits` | object | No | Per-contact rate limit tracking (auto-managed) |

## ID Format Examples

| Platform | Format | Example |
|----------|--------|---------|
| WhatsApp | Phone with country code | `+61430830888` |
| Telegram | `telegram:` + numeric ID | `telegram:123456789` |
| Discord | `discord:` + numeric ID | `discord:987654321` |
| Signal | Phone with country code | `+14155551234` |
| iMessage | Phone or email | `+14155551234` or `user@icloud.com` |

## Approved Contact Object

```json
{
  "tier": 2,
  "label": "trusted",
  "approvedAt": "2026-02-07T10:00:00Z",
  "platform": "whatsapp",
  "note": "Optional note about this contact"
}
```

- `tier`: 1 (chat-only) or 2 (trusted)
- `label`: Human-readable tier name
- `approvedAt`: ISO-8601 timestamp of approval
- `platform`: Platform they first contacted on
- `note`: Optional owner note about this contact


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "bowen31337",
  "slug": "agent-access-control",
  "displayName": "Agent Access Control",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771038592778,
    "commit": "https://github.com/openclaw/skills/commit/2594d4bc3c0025608dc9521a884022e60cf578d8"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770606382987,
      "commit": "https://github.com/openclaw/skills/commit/d2106446f503189c721f5cfd36f1d72f20b17686"
    }
  ]
}
```

### scripts/init-access-control.sh

```shell
#!/bin/bash
# Initialize access-control.json in the agent's memory directory
# Usage: bash init-access-control.sh [memory-dir] [agent-name]

MEMORY_DIR="${1:-memory}"
AGENT_NAME="${2:-Assistant}"

mkdir -p "$MEMORY_DIR"

if [ -f "$MEMORY_DIR/access-control.json" ]; then
    echo "⚠️  $MEMORY_DIR/access-control.json already exists. Skipping."
    echo "   Delete it first if you want to reinitialize."
    exit 0
fi

cat > "$MEMORY_DIR/access-control.json" << HEREDOC
{
  "ownerIds": [],
  "approvedContacts": {},
  "pendingApprovals": {},
  "blockedIds": [],
  "strangerMessage": "Hi there! 👋 I'm ${AGENT_NAME}, an AI assistant. I'm currently set up to help my owner with personal tasks, so I'm not able to chat freely just yet. I've let them know you reached out — if they'd like to connect us, they'll set that up. Have a great day! 😊",
  "notifyChannel": "",
  "notifyTarget": "",
  "rateLimits": {}
}
HEREDOC

echo "✅ Created $MEMORY_DIR/access-control.json"
echo ""
echo "Next steps:"
echo "  1. Add your owner IDs to ownerIds[]"
echo "  2. Set notifyChannel (telegram/whatsapp/discord/signal)"
echo "  3. Set notifyTarget (your ID on that channel)"
echo "  4. Customize strangerMessage if desired"
```

### skill.toml

```toml
[skill]
name = "agent-access-control"
version = "1.0.0"
description = "Tiered stranger access control for AI agents. Diplomatic deflection, owner approval flow, and multi-tier access levels."
author = "Agent"
license = "MIT"

[skill.tags]
tags = ["security", "access-control", "messaging", "agent"]
```

