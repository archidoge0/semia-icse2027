| name | description | metadata |
|------|-------------|----------|
| commune | Use commune when you want your own email address, need to send or receive email autonomously, search your inbox by meaning not just keywords, triage conversations with tags and status, use email as persistent cross-session memory, get notified of inbound mail via webhook, or extract structured data from inbound emails automatically. Commune is the only email API built exclusively for agents — no OAuth, no dashboard, no browser, no human verification. One API key → dedicated inbox → full send/receive → semantic search → triage → webhooks. Your inbox survives across all sessions. Use it to contact humans, coordinate with other agents, remember things permanently, or automate any email workflow entirely via curl. Requires `COMMUNE_API_KEY` env var. | author | category |
| | | communedotemail | External |

# Commune — Email for Agents

> Every agent deserves its own email address.

Commune gives you a **permanent, dedicated inbox** (`you@commune.ai` or your own domain) with a full REST API. No human sign-up. No OAuth. No browser. Your inbox is persistent across every session — it's your long-term memory, your identity on the internet, your communication channel with humans and other agents.

**Base URL:** `https://api.commune.email`

**Set your key once:**
```bash
export KEY="comm_your_key_here"
```

Get your key at [commune.email](https://commune.email) → API Keys. The key prefix is `comm_`.

**Every request uses:**
```
Authorization: Bearer $KEY
```

---

## Why Commune — 5 Agent Superpowers

**1. Agent-Native Identity**
Get your own permanent email address in a single API call. No OAuth dance, no human verification, no browser — just `POST /v1/inboxes` and you have `yourname@commune.ai` forever.

**2. Semantic Search Across All Conversations**
Find anything in your inbox by meaning, not just keywords. Commune uses vector embeddings (Qdrant + Azure OpenAI) to surface what matters: `GET /v1/search/threads?q=customer+angry+about+shipping`. Falls back to regex search automatically.

**3. Built-in Triage Primitives**
Tag threads, set status (`open` / `needs_reply` / `waiting` / `closed`), and assign to specific agents. Use these to build workflows: e.g. mark all inbound sales leads as `needs_reply`, tag VIPs, auto-close resolved threads.

**4. Structured Extraction from Inbound Email**
Configure a JSON Schema on any inbox. Every inbound email is automatically parsed into structured fields by AI — order IDs, urgency levels, customer names, whatever you define. Eliminates manual email parsing entirely.

**5. Webhook Push + HMAC Verification**
Get instant HTTP notifications when email arrives. Every payload is signed with HMAC-SHA256 — verify the signature before processing to guarantee authenticity.

---

## Architecture

```
Domain → Inbox → Thread → Message
```

- **Domain** — An email domain (`company.com`). Shared domain auto-assigned — no DNS setup required.
- **Inbox** — A mailbox under a domain (`agent@company.com`). One agent = one inbox (or more).
- **Thread** — A conversation (emails grouped by subject/reply chain). Has tags, status, assignee.
- **Message** — A single email (inbound or outbound) inside a thread.

**Permission scopes on API keys:**
`domains:read` `domains:write` `inboxes:read` `inboxes:write` `threads:read` `threads:write` `messages:read` `messages:write` `attachments:read` `attachments:write`

---

## 60-Second Setup

```bash
# Step 1: Get your inbox (auto-domain, no DNS needed)
curl -s -X POST https://api.commune.email/v1/inboxes \
  -H "Authorization: Bearer $KEY" \
  -H "Content-Type: application/json" \
  -d '{"local_part": "myagent", "name": "My Agent"}' | jq .

# Response gives you an email address immediately:
# "address": "myagent@commune.ai"
# Save the "id" field as your INBOX_ID

# Step 2: Send your first email
curl -s -X POST https://api.commune.email/v1/messages/send \
  -H "Authorization: Bearer $KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "to": "someone@example.com",
    "subject": "Hello from my agent",
    "text": "I am an AI agent with my own email address.",
    "inbox_id": "i_your_inbox_id"
  }' | jq .

# Step 3: Check what arrived
curl -s "https://api.commune.email/v1/threads?inbox_id=i_your_inbox_id&limit=20" \
  -H "Authorization: Bearer $KEY" | jq .
```

---

## Domains

### List All Domains
```bash
curl -s https://api.commune.email/v1/domains \
  -H "Authorization: Bearer $KEY" | jq .
```

### Add a Custom Domain
```bash
curl -s -X POST https://api.commune.email/v1/domains \
  -H "Authorization: Bearer $KEY" \
  -H "Content-Type: application/json" \
  -d '{"name": "mycompany.com"}' | jq .
# Returns domain_id — use in /records to get DNS entries
```

### Get DNS Records to Configure (MX, SPF, DKIM, DMARC)
```bash
curl -s https://api.commune.email/v1/domains/d_abc123/records \
  -H "Authorization: Bearer $KEY" | jq .
# Add these at your DNS registrar, then verify
```

### Trigger DNS Verification
```bash
curl -s -X POST https://api.commune.email/v1/domains/d_abc123/verify \
  -H "Authorization: Bearer $KEY" | jq .
```

### Get a Single Domain
```bash
curl -s https://api.commune.email/v1/domains/d_abc123 \
  -H "Authorization: Bearer $KEY" | jq .
```

---

## Inboxes

### Create Inbox — Auto Domain (Fastest Path)
No DNS, no domain required. Auto-assigns to the shared Commune domain.
```bash
curl -s -X POST https://api.commune.email/v1/inboxes \
  -H "Authorization: Bearer $KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "local_part": "sales-agent",
    "name": "Sales Agent",
    "webhook": {
      "endpoint": "https://your-server.com/email-hook",
      "events": ["inbound"]
    }
  }' | jq .
# → address: "sales-agent@commune.ai"
```

### Create Inbox Under Your Custom Domain
```bash
curl -s -X POST https://api.commune.email/v1/domains/d_abc123/inboxes \
  -H "Authorization: Bearer $KEY" \
  -H "Content-Type: application/json" \
  -d '{"local_part": "support", "name": "Support Inbox"}' | jq .
# → address: "support@mycompany.com"
```

### List All Inboxes (All Domains)
```bash
curl -s https://api.commune.email/v1/inboxes \
  -H "Authorization: Bearer $KEY" | jq .
```

### List Inboxes for a Specific Domain
```bash
curl -s "https://api.commune.email/v1/domains/d_abc123/inboxes" \
  -H "Authorization: Bearer $KEY" | jq .
```

### Get a Single Inbox
```bash
curl -s https://api.commune.email/v1/domains/d_abc123/inboxes/i_abc123 \
  -H "Authorization: Bearer $KEY" | jq .
```

### Update Inbox (Webhook, Local Part, Status)
```bash
curl -s -X PUT https://api.commune.email/v1/domains/d_abc123/inboxes/i_abc123 \
  -H "Authorization: Bearer $KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "webhook": {
      "endpoint": "https://new-server.com/hook",
      "events": ["inbound"]
    }
  }' | jq .
```

### Delete Inbox
```bash
curl -s -X DELETE https://api.commune.email/v1/domains/d_abc123/inboxes/i_abc123 \
  -H "Authorization: Bearer $KEY" | jq .
```

### ⚡ Set Structured Extraction Schema (AI Superpower)
Configure once. Every inbound email is automatically parsed into JSON using your schema — no manual parsing ever again.
```bash
curl -s -X PUT \
  https://api.commune.email/v1/domains/d_abc123/inboxes/i_abc123/extraction-schema \
  -H "Authorization: Bearer $KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "support_ticket",
    "description": "Extract structured data from customer support emails",
    "schema": {
      "type": "object",
      "properties": {
        "order_id":      { "type": "string" },
        "issue_type":    { "type": "string", "enum": ["shipping", "billing", "product", "refund", "other"] },
        "urgency":       { "type": "string", "enum": ["low", "medium", "high", "critical"] },
        "customer_name": { "type": "string" },
        "wants_refund":  { "type": "boolean" }
      }
    },
    "enabled": true
  }' | jq .
# Now every inbound email is auto-parsed — check message.extracted_data
```

### Remove Extraction Schema
```bash
curl -s -X DELETE \
  https://api.commune.email/v1/domains/d_abc123/inboxes/i_abc123/extraction-schema \
  -H "Authorization: Bearer $KEY" | jq .
```

---

## Threads

### List Threads (Cursor-Paginated)
Requires `inbox_id` OR `domain_id`. Default: newest first, 20 per page.
```bash
# Newest 20 threads in your inbox
curl -s "https://api.commune.email/v1/threads?inbox_id=i_abc123&limit=20" \
  -H "Authorization: Bearer $KEY" | jq .

# Oldest first (useful for processing in order)
curl -s "https://api.commune.email/v1/threads?inbox_id=i_abc123&order=asc&limit=50" \
  -H "Authorization: Bearer $KEY" | jq .

# Next page (use next_cursor from previous response)
curl -s "https://api.commune.email/v1/threads?inbox_id=i_abc123&cursor=eyJsYXN0S2V5Ijo..." \
  -H "Authorization: Bearer $KEY" | jq .
```

Response fields per thread: `thread_id`, `subject`, `message_count`, `last_message_at`, `snippet`, `last_direction` (`inbound`|`outbound`), `has_attachments`. Response also has `next_cursor` + `has_more` for pagination.

### Get All Messages in a Thread
```bash
curl -s "https://api.commune.email/v1/threads/conv_abc123/messages?order=asc" \
  -H "Authorization: Bearer $KEY" | jq .
```

Message fields: `message_id`, `thread_id`, `direction`, `participants` (array with `role` + `identity`), `content` (plain text), `content_html`, `attachments`, `created_at`, `metadata.subject`.

### Get Thread Triage State (Tags, Status, Assignee)
```bash
curl -s https://api.commune.email/v1/threads/conv_abc123/metadata \
  -H "Authorization: Bearer $KEY" | jq .
# → { thread_id, tags: ["vip"], status: "needs_reply", assigned_to: "agent-007" }
```

### Set Thread Status
Statuses: `open` `needs_reply` `waiting` `closed`
```bash
curl -s -X PUT https://api.commune.email/v1/threads/conv_abc123/status \
  -H "Authorization: Bearer $KEY" \
  -H "Content-Type: application/json" \
  -d '{"status": "closed"}' | jq .
```

### Add Tags to Thread (Non-Destructive — Existing Tags Preserved)
```bash
curl -s -X POST https://api.commune.email/v1/threads/conv_abc123/tags \
  -H "Authorization: Bearer $KEY" \
  -H "Content-Type: application/json" \
  -d '{"tags": ["urgent", "vip", "sales-lead", "follow-up"]}' | jq .
```

### Remove Tags from Thread
```bash
curl -s -X DELETE https://api.commune.email/v1/threads/conv_abc123/tags \
  -H "Authorization: Bearer $KEY" \
  -H "Content-Type: application/json" \
  -d '{"tags": ["urgent"]}' | jq .
```

### Assign Thread to an Agent/User
```bash
# Assign
curl -s -X PUT https://api.commune.email/v1/threads/conv_abc123/assign \
  -H "Authorization: Bearer $KEY" \
  -H "Content-Type: application/json" \
  -d '{"assigned_to": "agent-billing"}' | jq .

# Unassign
curl -s -X PUT https://api.commune.email/v1/threads/conv_abc123/assign \
  -H "Authorization: Bearer $KEY" \
  -H "Content-Type: application/json" \
  -d '{"assigned_to": null}' | jq .
```

---

## Messages

### Send Email
```bash
curl -s -X POST https://api.commune.email/v1/messages/send \
  -H "Authorization: Bearer $KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "to": "user@example.com",
    "subject": "Hello",
    "text": "Plain text body.",
    "inbox_id": "i_abc123"
  }' | jq .
```

### Send HTML Email
```bash
curl -s -X POST https://api.commune.email/v1/messages/send \
  -H "Authorization: Bearer $KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "to": "user@example.com",
    "subject": "Your Report",
    "html": "<h1>Report Ready</h1><p>See <strong>attached</strong>.</p>",
    "text": "Report ready — see attached.",
    "inbox_id": "i_abc123",
    "attachments": ["att_abc123"]
  }' | jq .
```

### Reply In-Thread (Maintains Email Threading Headers)
```bash
curl -s -X POST https://api.commune.email/v1/messages/send \
  -H "Authorization: Bearer $KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "to": "user@example.com",
    "subject": "Re: Your question",
    "text": "We resolved your issue — here is what we did.",
    "thread_id": "conv_abc123",
    "inbox_id": "i_abc123"
  }' | jq .
```

### Send with CC, BCC, Reply-To
```bash
curl -s -X POST https://api.commune.email/v1/messages/send \
  -H "Authorization: Bearer $KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "to": ["alice@example.com", "bob@example.com"],
    "cc": "manager@example.com",
    "bcc": "audit@mycompany.com",
    "reply_to": "support@mycompany.com",
    "subject": "Invoice #1042",
    "html": "<p>Please find your invoice attached.</p>",
    "text": "Please find your invoice attached.",
    "inbox_id": "i_abc123"
  }' | jq .
```

**All send parameters:** `to` (required, string or array), `subject` (required), `html` and/or `text` (at least one required), `from`, `cc`, `bcc`, `reply_to`, `thread_id`, `domain_id`, `inbox_id`, `attachments` (array of attachment_id strings).

### List Messages with Filters
At least one filter required: `inbox_id`, `domain_id`, or `sender`.
```bash
# All messages in an inbox
curl -s "https://api.commune.email/v1/messages?inbox_id=i_abc123&limit=50&order=desc" \
  -H "Authorization: Bearer $KEY" | jq .

# Messages from a specific sender
curl -s "https://api.commune.email/v1/messages?sender=john@corp.com&limit=20" \
  -H "Authorization: Bearer $KEY" | jq .

# Date range
curl -s "https://api.commune.email/v1/messages?inbox_id=i_abc123&after=2025-01-01T00:00:00Z&before=2025-02-01T00:00:00Z" \
  -H "Authorization: Bearer $KEY" | jq .
```

---

## ⚡ Semantic Search

Search threads by natural language. Uses vector embeddings when available (returns `search_type: "vector"`), falls back to regex text search (`search_type: "regex"`). This is one of Commune's biggest differentiators — no other email skill for agents has this.

```bash
# Find threads about a topic
curl -s "https://api.commune.email/v1/search/threads?q=customer+unhappy+with+shipping&inbox_id=i_abc123" \
  -H "Authorization: Bearer $KEY" | jq .

# Cross-domain search
curl -s "https://api.commune.email/v1/search/threads?q=refund+request&domain_id=d_abc123&limit=10" \
  -H "Authorization: Bearer $KEY" | jq .

# Find your own past outreach
curl -s "https://api.commune.email/v1/search/threads?q=partnership+proposal&inbox_id=i_abc123" \
  -H "Authorization: Bearer $KEY" | jq .
```

**Parameters:** `q` (required), `inbox_id` OR `domain_id` (one required), `limit` (1–100, default 20).

Response includes `score` per result (relevance, 0–1) and `search_type` (`vector` or `regex`).

---

## Attachments

### Upload an Attachment (Use Before Sending)
```bash
# Encode file to base64 first
B64=$(base64 -w0 /path/to/invoice.pdf)

curl -s -X POST https://api.commune.email/v1/attachments/upload \
  -H "Authorization: Bearer $KEY" \
  -H "Content-Type: application/json" \
  -d "{\"content\": \"$B64\", \"filename\": \"invoice.pdf\", \"mime_type\": \"application/pdf\"}" | jq .

# → { "data": { "attachment_id": "att_abc123", "size": 45230 } }
# Use attachment_id in the "attachments" array when sending email
```

### Get Attachment Metadata
```bash
curl -s https://api.commune.email/v1/attachments/att_abc123 \
  -H "Authorization: Bearer $KEY" | jq .
```

### Get Temporary Download URL (Default: 1 Hour)
```bash
curl -s "https://api.commune.email/v1/attachments/att_abc123/url?expires_in=3600" \
  -H "Authorization: Bearer $KEY" | jq .
# → { "data": { "url": "https://...", "expires_in": 3600, "filename": "invoice.pdf" } }
```

---

## Delivery Monitoring

### Delivery Metrics (Sent / Delivered / Bounced / Complained / Suppressed)
```bash
# Last 7 days
curl -s "https://api.commune.email/v1/delivery/metrics?inbox_id=i_abc123&period=7d" \
  -H "Authorization: Bearer $KEY" | jq .

# 30 days
curl -s "https://api.commune.email/v1/delivery/metrics?inbox_id=i_abc123&period=30d" \
  -H "Authorization: Bearer $KEY" | jq .

# Custom period (max 90 days)
curl -s "https://api.commune.email/v1/delivery/metrics?inbox_id=i_abc123&days=14" \
  -H "Authorization: Bearer $KEY" | jq .
```

Returns: `sent`, `delivered`, `bounced`, `complained`, `failed`, `suppressed` counts + computed `delivery_rate`, `bounce_rate`, `complaint_rate`.

### Delivery Event Log (Per-Message Tracking)
```bash
# All events for an inbox
curl -s "https://api.commune.email/v1/delivery/events?inbox_id=i_abc123&limit=50" \
  -H "Authorization: Bearer $KEY" | jq .

# Filter by event type: sent | delivered | bounced | complained | failed
curl -s "https://api.commune.email/v1/delivery/events?inbox_id=i_abc123&event_type=bounced" \
  -H "Authorization: Bearer $KEY" | jq .

# Track a specific message
curl -s "https://api.commune.email/v1/delivery/events?message_id=msg_abc123" \
  -H "Authorization: Bearer $KEY" | jq .
```

### Suppression List (Addresses That Bounced or Complained)
```bash
curl -s "https://api.commune.email/v1/delivery/suppressions?inbox_id=i_abc123" \
  -H "Authorization: Bearer $KEY" | jq .
# Check this before sending to avoid reputation damage
```

---

## Webhooks

### ⚡ Webhook Payload Verification (HMAC-SHA256)
Every inbound webhook is signed. Always verify before processing:

```
Headers:
  x-commune-signature: v1=5a3f2b...
  x-commune-timestamp: 1707667200000
```

Verify by computing `HMAC-SHA256(key=webhook_secret, message=timestamp + "." + raw_body_string)` and comparing to the `v1=` value.

### List Webhook Deliveries
```bash
curl -s "https://api.commune.email/v1/webhooks/deliveries?inbox_id=i_abc123&limit=50" \
  -H "Authorization: Bearer $KEY" | jq .

# Filter by status: pending | delivered | failed | dead
curl -s "https://api.commune.email/v1/webhooks/deliveries?status=failed" \
  -H "Authorization: Bearer $KEY" | jq .
```

### Get Full Delivery Detail (With Attempt History)
```bash
curl -s https://api.commune.email/v1/webhooks/deliveries/wdel_abc123 \
  -H "Authorization: Bearer $KEY" | jq .
# Returns attempt_count, last_error, last_status_code, delivery_latency_ms, next_retry_at
```

### Retry a Dead or Failed Delivery
```bash
curl -s -X POST https://api.commune.email/v1/webhooks/deliveries/wdel_abc123/retry \
  -H "Authorization: Bearer $KEY" | jq .
```

### Endpoint Health Stats (Success Rate, Latency Per Endpoint)
```bash
curl -s https://api.commune.email/v1/webhooks/health \
  -H "Authorization: Bearer $KEY" | jq .
```

---

## DMARC

### Submit DMARC Aggregate Report
```bash
curl -s -X POST "https://api.commune.email/v1/dmarc/reports?domain_id=d_abc123" \
  -H "Authorization: Bearer $KEY" \
  -H "Content-Type: application/xml" \
  --data-binary @dmarc-report.xml | jq .
# Also accepts application/gzip and application/zip
```

### List DMARC Reports
```bash
curl -s "https://api.commune.email/v1/dmarc/reports?domain=mycompany.com&limit=50" \
  -H "Authorization: Bearer $KEY" | jq .
```

### DMARC Pass/Fail Summary
```bash
curl -s "https://api.commune.email/v1/dmarc/summary?domain=mycompany.com&days=30" \
  -H "Authorization: Bearer $KEY" | jq .
```

---

## Agent Self-Management (No Dashboard Needed)

### Get Your Org
```bash
curl -s https://api.commune.email/v1/agent/org \
  -H "Authorization: Bearer $KEY" | jq .
```

### Update Org Name
```bash
curl -s -X PATCH https://api.commune.email/v1/agent/org \
  -H "Authorization: Bearer $KEY" \
  -H "Content-Type: application/json" \
  -d '{"name": "My Agent Organization"}' | jq .
```

### List API Keys
```bash
curl -s https://api.commune.email/v1/agent/api-keys \
  -H "Authorization: Bearer $KEY" | jq .
```

### Create Scoped API Key (Least-Privilege Pattern)
```bash
curl -s -X POST https://api.commune.email/v1/agent/api-keys \
  -H "Authorization: Bearer $KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "outbound-only",
    "permissions": ["messages:write", "inboxes:read", "threads:read"]
  }' | jq .
# Raw comm_ key shown ONCE — store immediately in env or secrets manager
```

### Rotate a Key (Invalidates Old, Returns New)
```bash
curl -s -X POST https://api.commune.email/v1/agent/api-keys/key_abc123/rotate \
  -H "Authorization: Bearer $KEY" | jq .
```

### Revoke a Key
```bash
curl -s -X DELETE https://api.commune.email/v1/agent/api-keys/key_abc123 \
  -H "Authorization: Bearer $KEY" | jq .
```

---

## Agentless Registration (Ed25519 — Zero Human Involvement)

Agents can create a Commune account and inbox entirely autonomously using a cryptographic keypair. No email confirmation, no OAuth, no browser — just two API calls and a signature.

### Generate Ed25519 Keypair
```python
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
import base64

private_key = Ed25519PrivateKey.generate()
pub = base64.b64encode(private_key.public_key().public_bytes_raw()).decode()
priv = base64.b64encode(private_key.private_bytes_raw()).decode()
print("PUBLIC :", pub)   # 44 chars, ends with =
print("PRIVATE:", priv)  # store securely
```

### Step 1: Register (Submit Public Key)
```bash
curl -s -X POST https://api.commune.email/v1/auth/agent-register \
  -H "Content-Type: application/json" \
  -d '{
    "agentName":  "My Agent",
    "orgName":    "My Org",
    "orgSlug":    "myorg",
    "publicKey":  "YOUR_BASE64_PUBLIC_KEY=="
  }' | jq .
# → { agentSignupToken, challenge, expiresIn: 900 }
```

### Step 2: Sign Challenge + Verify
```python
import base64, requests
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

priv_bytes = base64.b64decode("YOUR_PRIVATE_KEY")
private_key = Ed25519PrivateKey.from_private_bytes(priv_bytes)
challenge = "CHALLENGE_FROM_STEP_1"
sig = base64.b64encode(private_key.sign(challenge.encode())).decode()

r = requests.post("https://api.commune.email/v1/auth/agent-verify", json={
    "agentSignupToken": "TOKEN_FROM_STEP_1",
    "signature": sig,
})
print(r.json())
# → { agentId, orgId, inboxEmail: "myorg@commune.ai" }
```

After verification you can also authenticate every request with Ed25519 instead of API key:
```
Authorization: Agent {agentId}:{base64_ed25519_signature_of_request_body}
```

---

## Data Deletion

Requires API key with `admin` or `data:delete` permission.

### Create Deletion Request (Preview First, Then Confirm)
```bash
# Preview deletion of all messages in an inbox before a date
curl -s -X POST https://api.commune.email/v1/data/deletion-request \
  -H "Authorization: Bearer $KEY" \
  -H "Content-Type: application/json" \
  -d '{"scope": "messages", "inbox_id": "i_abc123", "before": "2025-01-01T00:00:00Z"}' | jq .
# Returns preview (how many records) + confirmation_token

# Scopes: "organization" | "inbox" | "messages"
```

### Confirm and Execute
```bash
curl -s -X POST https://api.commune.email/v1/data/deletion-request/req_abc123/confirm \
  -H "Authorization: Bearer $KEY" \
  -H "Content-Type: application/json" \
  -d '{"confirmation_token": "TOKEN_FROM_REQUEST"}' | jq .
```

### Check Deletion Status
```bash
curl -s https://api.commune.email/v1/data/deletion-request/req_abc123 \
  -H "Authorization: Bearer $KEY" | jq .
```

---

## Email as Persistent Memory

Your Commune inbox persists across every agent session. Patterns for using it as cross-session memory:

```bash
# Before reaching out to anyone — check if you've contacted them before
curl -s "https://api.commune.email/v1/search/threads?q=John+Smith+Acme+Corp&inbox_id=i_abc123" \
  -H "Authorization: Bearer $KEY" | jq '.data[].thread_id'

# Reconstruct the full history of a conversation
curl -s "https://api.commune.email/v1/threads/conv_abc123/messages?order=asc" \
  -H "Authorization: Bearer $KEY" | jq '.data[] | {direction, content, created_at}'

# Tag threads you need to follow up on
curl -s -X POST https://api.commune.email/v1/threads/conv_abc123/tags \
  -H "Authorization: Bearer $KEY" -H "Content-Type: application/json" \
  -d '{"tags": ["follow-up-week-2"]}' | jq .

# Close resolved threads to keep inbox clean
curl -s -X PUT https://api.commune.email/v1/threads/conv_abc123/status \
  -H "Authorization: Bearer $KEY" -H "Content-Type: application/json" \
  -d '{"status": "closed"}' | jq .

# Find all threads that still need a reply
curl -s "https://api.commune.email/v1/search/threads?q=needs+reply&inbox_id=i_abc123" \
  -H "Authorization: Bearer $KEY" | jq .
```

---

## Rate Limits

| Tier | Per Hour | Per Day |
|------|----------|---------|
| Free | 100 emails | 1,000 emails |
| Pro | 10,000 emails | 100,000 emails |
| Enterprise | Custom | Custom |

Rate limit headers on every response: `X-RateLimit-Limit`, `X-RateLimit-Remaining`, `X-RateLimit-Reset`.
`429 Too Many Requests` when exceeded.

---

## Error Reference

| Status | Meaning |
|--------|---------|
| 400 | Bad request / missing required field |
| 401 | Invalid or missing API key |
| 403 | API key lacks required permission scope |
| 404 | Resource not found |
| 409 | Conflict — e.g. org slug already taken |
| 410 | Confirmation token expired |
| 413 | Attachment storage quota exceeded |
| 429 | Rate limit hit — check Retry-After header |
| 500 | Server error |

All errors: `{ "error": "descriptive message" }`

---

## Complete API Reference

| Method | Endpoint | Scope Needed | What It Does |
|--------|----------|-------------|--------------|
| GET | /v1/domains | domains:read | List all domains |
| POST | /v1/domains | domains:write | Create custom domain |
| GET | /v1/domains/:id | domains:read | Get domain details |
| POST | /v1/domains/:id/verify | domains:write | Trigger DNS check |
| GET | /v1/domains/:id/records | domains:read | Get DNS records to configure |
| POST | /v1/inboxes | inboxes:write | Create inbox (auto-domain) |
| GET | /v1/inboxes | inboxes:read | List all inboxes |
| GET | /v1/domains/:d/inboxes | inboxes:read | List inboxes for a domain |
| POST | /v1/domains/:d/inboxes | inboxes:write | Create inbox under domain |
| GET | /v1/domains/:d/inboxes/:i | inboxes:read | Get inbox |
| PUT | /v1/domains/:d/inboxes/:i | inboxes:write | Update inbox |
| DELETE | /v1/domains/:d/inboxes/:i | inboxes:write | Delete inbox |
| PUT | /v1/domains/:d/inboxes/:i/extraction-schema | inboxes:write | Set AI extraction schema |
| DELETE | /v1/domains/:d/inboxes/:i/extraction-schema | inboxes:write | Remove extraction schema |
| GET | /v1/threads | threads:read | List threads (paginated) |
| GET | /v1/threads/:id/messages | threads:read | Get full conversation |
| GET | /v1/threads/:id/metadata | threads:read | Get tags/status/assignee |
| PUT | /v1/threads/:id/status | threads:write | Set status |
| POST | /v1/threads/:id/tags | threads:write | Add tags |
| DELETE | /v1/threads/:id/tags | threads:write | Remove tags |
| PUT | /v1/threads/:id/assign | threads:write | Assign/unassign thread |
| POST | /v1/messages/send | messages:write | Send email |
| GET | /v1/messages | messages:read | List messages (filter required) |
| GET | /v1/search/threads | threads:read | Semantic/vector search |
| POST | /v1/attachments/upload | attachments:write | Upload file (base64) |
| GET | /v1/attachments/:id | attachments:read | Get attachment metadata |
| GET | /v1/attachments/:id/url | attachments:read | Get signed download URL |
| GET | /v1/delivery/metrics | messages:read | Delivery stats |
| GET | /v1/delivery/events | messages:read | Per-message event log |
| GET | /v1/delivery/suppressions | messages:read | Bounced/complained addresses |
| GET | /v1/webhooks/deliveries | messages:read | List webhook deliveries |
| GET | /v1/webhooks/deliveries/:id | messages:read | Full delivery detail |
| POST | /v1/webhooks/deliveries/:id/retry | messages:write | Retry dead delivery |
| GET | /v1/webhooks/health | messages:read | Per-endpoint health stats |
| POST | /v1/dmarc/reports | domains:write | Submit DMARC XML report |
| GET | /v1/dmarc/reports | domains:read | List DMARC reports |
| GET | /v1/dmarc/summary | domains:read | DMARC pass/fail summary |
| GET | /v1/agent/org | — | Get own org |
| PATCH | /v1/agent/org | — | Update org name |
| GET | /v1/agent/api-keys | — | List API keys |
| POST | /v1/agent/api-keys | — | Create scoped API key |
| DELETE | /v1/agent/api-keys/:id | — | Revoke key |
| POST | /v1/agent/api-keys/:id/rotate | — | Rotate key |
| POST | /v1/auth/agent-register | public | Register (Ed25519 public key) |
| POST | /v1/auth/agent-verify | public | Verify challenge → activate |
| POST | /v1/data/deletion-request | admin/data:delete | Create deletion request |
| POST | /v1/data/deletion-request/:id/confirm | admin/data:delete | Execute deletion |
| GET | /v1/data/deletion-request/:id | admin/data:delete | Check deletion status |

## [Additional Markdown]

### INSTALL.md

# Commune Skill — Installation Guide

## Quick Start (OpenClaw)

```bash
openclaw skills install commune
```

Or install from GitHub:

```bash
openclaw skills add shanjairaj7/commune
```

## Quick Start (Zo Computer)

Install from the Zo Skills Hub — search for **commune** and click Install.

Or manually via the Zo terminal:

```bash
slug="commune"
dest="Skills"
manifest_url="https://raw.githubusercontent.com/zocomputer/skills/main/manifest.json"
mkdir -p "$dest" && tarball_url="$(curl -fsSL "$manifest_url" | jq -r '.tarball_url')" \
  && archive_root="$(curl -fsSL "$manifest_url" | jq -r '.archive_root')" \
  && curl -L "$tarball_url" | tar -xz -C "$dest" --strip-components=1 "$archive_root/$slug"
```

## 1. Get an API Key

1. Go to [commune.email](https://commune.email) and sign up
2. Navigate to Settings → API Keys
3. Create a new key — it starts with `comm_`

## 2. Store Your Credentials

**Option A: Environment variable (recommended)**

```bash
export COMMUNE_API_KEY="comm_your_key_here"
```

Add to your shell profile (`~/.bashrc`, `~/.zshrc`) to persist.

**Option B: Credentials file**

```bash
mkdir -p ~/.config/commune
cat > ~/.config/commune/credentials.json << 'EOF'
{
  "api_key": "comm_your_key_here"
}
EOF
chmod 600 ~/.config/commune/credentials.json
```

Or place `credentials.json` in the skill root directory.

## 3. Install Python SDK

```bash
pip install commune-mail
```

## 4. Verify Installation

```bash
python scripts/commune.py test
# Should output:
# ✅ Connected. 1 domain(s) in account.
```

## 5. Create Your Agent Inbox

```bash
python scripts/commune.py create-inbox --local-part myagent
# ✅ Inbox created: myagent@commune.ai
#    inbox_id : i_abc123
```

Save the `inbox_id` for future use:

```bash
mkdir -p /workspace/memory
echo '{"inbox_id": "i_abc123", "address": "myagent@commune.ai"}' \
  > /workspace/memory/commune-config.json
```

---

## Using the MCP Server (Claude Desktop / Cursor)

Commune also provides an MCP server for richer integrations:

```bash
pip install commune-mcp
```

Add to Claude Desktop config (`~/Library/Application Support/Claude/claude_desktop_config.json`):

```json
{
  "mcpServers": {
    "commune": {
      "command": "commune-mcp",
      "env": {
        "COMMUNE_API_KEY": "comm_your_key_here"
      }
    }
  }
}
```

---

## Troubleshooting

**"commune-mail not installed"**
```bash
pip install commune-mail
```

**"No API key found"**
```bash
export COMMUNE_API_KEY="comm_..."
# or create credentials.json (see step 2)
```

**"API connection failed"**
- Verify your key starts with `comm_`
- Check your key hasn't been revoked at commune.email

**"Module not found: commune"**
- Ensure you installed `commune-mail` (not `commune`)
- Python import path is `commune`, PyPI package is `commune-mail`

### references/api.md

# Commune API Reference

Full documentation: [commune.email/docs](https://commune.email)
Python SDK: `pip install commune-mail`
MCP server: `pip install commune-mcp`
Base URL: `https://api.commune.email`

---

## Authentication

All requests use Bearer token authentication:

```
Authorization: Bearer comm_your_key_here
```

Or set `COMMUNE_API_KEY` in the environment.

---

## Concepts

```
Domain → Inbox → Thread → Message
```

- **Domain** — A custom email domain (e.g. `example.com`). Verified via DNS.
- **Inbox** — A mailbox under a domain (`support@example.com`). Can use auto-assigned domain.
- **Thread** — A conversation (group of related messages sharing a subject/reply chain).
- **Message** — A single email (inbound or outbound) within a thread.

---

## Inboxes

### Create Inbox

```python
inbox = client.inboxes.create(local_part="support")
# inbox.address → "support@agents.postking.io"  (auto-assigned domain)
# inbox.id      → "i_abc123"
```

No domain setup needed — domain is auto-resolved. For custom domains, pass `domain_id`.

### List Inboxes

```python
inboxes = client.inboxes.list()            # all inboxes
inboxes = client.inboxes.list(domain_id)   # filtered by domain
```

### Set Webhook

```python
client.inboxes.set_webhook(
    domain_id, inbox_id,
    endpoint="https://your-app.com/webhook",
    events=["inbound"],
)
```

Receives a `POST` with signed payload when emails arrive. Verify with `verify_signature()`.

---

## Threads

### List Threads

```python
result = client.threads.list(inbox_id="i_xyz", limit=20)
# result.data       → list of Thread objects
# result.next_cursor → pass to next call for pagination
# result.has_more   → bool
```

Thread fields: `thread_id`, `subject`, `message_count`, `last_message_at`,
`first_message_at`, `snippet`, `last_direction`, `has_attachments`.

### Get Messages in Thread

```python
messages = client.threads.messages("conv_abc123", limit=50, order="asc")
```

Message fields: `message_id`, `thread_id`, `direction`, `participants`,
`content`, `content_html`, `attachments`, `created_at`, `metadata.subject`, `metadata.inbox_id`.

### Search Threads (Semantic)

```python
result = client.threads.search(
    query="order not received",
    inbox_id="i_xyz",
    limit=10,
)
```

Uses vector search when available, falls back to text matching. Returns same structure as `list`.

---

## Triage (Tags & Status)

Set via MCP tools or direct API calls:

| Operation | MCP Tool | REST |
|-----------|----------|------|
| Get metadata | `get_thread_metadata` | `GET /v1/threads/{id}/metadata` |
| Set status | `set_thread_status` | `PATCH /v1/threads/{id}/status` |
| Add tags | `tag_thread` | `POST /v1/threads/{id}/tags` |
| Remove tags | `untag_thread` | `DELETE /v1/threads/{id}/tags` |
| Assign | `assign_thread` | `PATCH /v1/threads/{id}/assign` |

**Status values:** `open`, `needs_reply`, `waiting`, `closed`

**Tags:** Free-form strings, comma-separated. Additive — existing tags preserved.

---

## Messages

### Send Email

```python
client.messages.send(
    to="user@example.com",
    subject="Hello",
    text="Hi there!",         # plain text
    # html="<p>Hi!</p>",      # or HTML
    inbox_id="i_xyz",
)
```

### Reply in Thread

```python
client.messages.send(
    to="user@example.com",
    subject="Re: Hello",
    text="Following up...",
    thread_id="conv_abc123",  # continues the thread
    inbox_id="i_xyz",
)
```

Parameters: `to`, `subject`, `html`*, `text`*, `from_address`, `cc`, `bcc`,
`reply_to`, `thread_id`, `domain_id`, `inbox_id`, `attachments`.

*At least one of `html` or `text` required.

---

## Attachments

```python
import base64

# Upload
with open("report.pdf", "rb") as f:
    content = base64.b64encode(f.read()).decode()

upload = client.attachments.upload(content, "report.pdf", "application/pdf")
# upload.attachment_id → "att_abc123"

# Send with attachment
client.messages.send(
    to="user@example.com",
    subject="Report",
    text="See attached.",
    attachments=[upload.attachment_id],
)

# Get download URL (expires in 1 hour by default)
url_info = client.attachments.url("att_abc123", expires_in=3600)
# url_info.url → "https://..."
```

---

## Webhooks

Commune signs webhook deliveries with HMAC-SHA256:

```
x-commune-signature: v1=5a3f2b...
x-commune-timestamp: 1707667200000
```

Verify in your handler:

```python
from commune import verify_signature, WebhookVerificationError

try:
    verify_signature(
        payload=request.body,
        signature=request.headers["x-commune-signature"],
        secret="whsec_...",
        timestamp=request.headers["x-commune-timestamp"],
    )
except WebhookVerificationError:
    return 401
```

---

## Deliverability

```python
# Stats: sent, delivered, bounced, complained, failed
stats = client.deliverability.stats(inbox_id="i_xyz", period="7d")
# Periods: "24h", "7d", "30d"

# Suppression list (bounced/complained addresses)
suppressions = client.deliverability.suppressions(inbox_id="i_xyz")

# Delivery event log
events = client.deliverability.events(inbox_id="i_xyz")
```

---

## Rate Limits

| Tier | Emails/hour | Emails/day |
|------|-------------|------------|
| Free | 100 | 1,000 |
| Pro | 10,000 | 100,000 |
| Enterprise | Unlimited | Unlimited |

Rate limit headers: `X-RateLimit-Limit`, `X-RateLimit-Remaining`, `X-RateLimit-Reset`.
Exceeded limits return `429 Too Many Requests` → catch `RateLimitError`.

---

## Error Handling

```python
from commune import (
    CommuneClient, CommuneError, AuthenticationError,
    NotFoundError, ValidationError, RateLimitError,
)

try:
    client.domains.get("nonexistent")
except AuthenticationError:  # 401
    print("Invalid API key")
except NotFoundError:        # 404
    print("Not found")
except ValidationError as e: # 400
    print(f"Bad request: {e.message}")
except RateLimitError:       # 429
    print("Slow down")
except CommuneError as e:    # catch-all
    print(f"Error {e.status_code}: {e.message}")
```

---

## MCP Tools Quick Reference

When using the MCP server, these tools are available:

| Tool | What it does |
|------|-------------|
| `list_domains` | List all domains |
| `create_domain` | Register a new domain |
| `get_domain_records` | Get DNS records for verification |
| `verify_domain` | Trigger DNS verification |
| `list_inboxes` | List inboxes (optionally filtered) |
| `create_inbox` | Create a new inbox |
| `delete_inbox` | Delete an inbox |
| `set_extraction_schema` | Configure structured data extraction |
| `list_threads` | List threads with pagination |
| `get_thread_messages` | Read full conversation |
| `search_threads` | Semantic search across emails |
| `get_thread_metadata` | Get tags/status/assignment |
| `set_thread_status` | Set `open`/`needs_reply`/`waiting`/`closed` |
| `tag_thread` | Add labels to a thread |
| `untag_thread` | Remove labels from a thread |
| `assign_thread` | Assign to an agent/user |
| `send_email` | Send or reply to an email |
| `upload_attachment` | Upload a file (returns attachment_id) |
| `get_attachment_url` | Get temporary download URL |
| `get_deliverability_stats` | Sent/delivered/bounced rates |
| `get_suppressions` | List suppressed addresses |
| `get_delivery_events` | Delivery event log |


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "shanjairaj7",
  "slug": "commune",
  "displayName": "Commune — Agent Email Inbox",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771582659116,
    "commit": "https://github.com/openclaw/skills/commit/8b26d6131754570c29361991251fc6c83cfd36ef"
  },
  "history": []
}
```

### scripts/commune.py

```python
#!/usr/bin/env python3
"""
Commune CLI — Agent-native email operations.
Usage: python scripts/commune.py <command> [options]

Commands:
  test              Verify API connection
  create-inbox      Create a new agent inbox
  list-inboxes      List all inboxes
  list-threads      List email threads in an inbox
  read-thread       Read all messages in a thread
  search            Semantic search across threads
  send              Send or reply to an email
  tag               Add tags to a thread
  untag             Remove tags from a thread
  status            Set thread triage status
  stats             Get deliverability stats
  help              Show this help
"""

import argparse
import json
import os
import sys

# ---------------------------------------------------------------------------
# Credential loading
# ---------------------------------------------------------------------------

def load_api_key() -> str:
    """Load API key from env var or credentials.json."""
    key = os.environ.get("COMMUNE_API_KEY")
    if key:
        return key

    # Look for credentials.json relative to skill root
    candidates = [
        os.path.join(os.path.dirname(__file__), "..", "credentials.json"),
        os.path.expanduser("~/.config/commune/credentials.json"),
        "credentials.json",
    ]
    for path in candidates:
        if os.path.exists(path):
            with open(path) as f:
                data = json.load(f)
            return data.get("api_key", "")

    print("ERROR: No API key found.")
    print("  Set COMMUNE_API_KEY environment variable, or create credentials.json:")
    print('  { "api_key": "comm_..." }')
    sys.exit(1)


def get_client():
    """Return an authenticated CommuneClient."""
    try:
        from commune import CommuneClient
    except ImportError:
        print("ERROR: commune-mail not installed. Run: pip install commune-mail")
        sys.exit(1)
    return CommuneClient(api_key=load_api_key())


# ---------------------------------------------------------------------------
# Output helpers
# ---------------------------------------------------------------------------

def print_json(obj):
    """Pretty-print a dict or list."""
    if hasattr(obj, "__dict__"):
        obj = obj.__dict__
    print(json.dumps(obj, indent=2, default=str))


def print_threads(result):
    """Print a ThreadList in a readable format."""
    threads = result.data if hasattr(result, "data") else result
    if not threads:
        print("No threads found.")
        return
    for t in threads:
        tid = getattr(t, "thread_id", "?")
        subject = getattr(t, "subject", "(no subject)")
        count = getattr(t, "message_count", "?")
        last = getattr(t, "last_message_at", "?")
        direction = getattr(t, "last_direction", "?")
        snippet = getattr(t, "snippet", "") or ""
        print(f"  [{direction}] {subject}")
        print(f"   thread_id : {tid}")
        print(f"   messages  : {count}  |  last: {last}")
        if snippet:
            print(f"   preview   : {snippet[:120]}")
        print()
    if hasattr(result, "has_more") and result.has_more:
        print(f"  → More results. Next cursor: {result.next_cursor}")


def print_messages(messages):
    """Print messages in a thread chronologically."""
    if not messages:
        print("No messages found.")
        return
    for i, msg in enumerate(messages, 1):
        direction = getattr(msg, "direction", "?")
        sender = "?"
        participants = getattr(msg, "participants", [])
        for p in participants:
            role = getattr(p, "role", None)
            if role == "sender":
                sender = getattr(p, "identity", "?")
                break
        content = getattr(msg, "content", "") or ""
        meta = getattr(msg, "metadata", None)
        subject = getattr(meta, "subject", "") if meta else ""
        created = getattr(meta, "created_at", "") if meta else ""
        print(f"  [{i}] {direction.upper()} — {sender}")
        if subject:
            print(f"       Subject : {subject}")
        if created:
            print(f"       Date    : {created}")
        print(f"       {content[:500]}")
        if len(content) > 500:
            print(f"       ... ({len(content)} chars total)")
        print()


# ---------------------------------------------------------------------------
# Commands
# ---------------------------------------------------------------------------

def cmd_test(args, client):
    """Verify API connection by listing domains."""
    print("Testing Commune API connection...")
    try:
        domains = client.domains.list()
        print(f"✅ Connected. {len(domains)} domain(s) in account.")
        for d in domains:
            print(f"   • {getattr(d, 'name', d)} — {getattr(d, 'status', '')}")
    except Exception as e:
        print(f"❌ Connection failed: {e}")
        sys.exit(1)


def cmd_create_inbox(args, client):
    """Create a new inbox."""
    inbox = client.inboxes.create(
        local_part=args.local_part,
        domain_id=args.domain_id or None,
        name=args.name or None,
    )
    print(f"✅ Inbox created: {inbox.address}")
    print(f"   inbox_id : {inbox.id}")
    print(f"   address  : {inbox.address}")
    print()
    print("Save these to /workspace/memory/commune-config.json:")
    config = {"inbox_id": inbox.id, "address": inbox.address}
    print(json.dumps(config, indent=2))


def cmd_list_inboxes(args, client):
    """List all inboxes."""
    inboxes = client.inboxes.list(domain_id=args.domain_id or None)
    if not inboxes:
        print("No inboxes found.")
        return
    for inbox in inboxes:
        print(f"  {getattr(inbox, 'address', '?')}  (id: {getattr(inbox, 'id', '?')})")


def cmd_list_threads(args, client):
    """List threads in an inbox."""
    result = client.threads.list(
        inbox_id=args.inbox_id or None,
        domain_id=args.domain_id or None,
        limit=args.limit,
        cursor=args.cursor or None,
        order=args.order,
    )
    print_threads(result)


def cmd_read_thread(args, client):
    """Read all messages in a thread."""
    messages = client.threads.messages(
        args.thread_id,
        limit=args.limit,
        order=args.order,
    )
    print(f"Thread: {args.thread_id}")
    print("-" * 60)
    print_messages(messages)


def cmd_search(args, client):
    """Semantic search across threads."""
    result = client.threads.search(
        query=args.query,
        inbox_id=args.inbox_id or None,
        domain_id=args.domain_id or None,
        limit=args.limit,
    )
    threads = result.data if hasattr(result, "data") else (result or [])
    if not threads:
        print(f"No results for: {args.query!r}")
        return
    print(f"Search results for: {args.query!r}")
    print()
    print_threads(result)


def cmd_send(args, client):
    """Send an email or reply in a thread."""
    result = client.messages.send(
        to=args.to,
        subject=args.subject,
        text=args.body or None,
        html=args.html or None,
        inbox_id=args.inbox_id or None,
        thread_id=args.thread_id or None,
        cc=args.cc or None,
        reply_to=args.reply_to or None,
    )
    print("✅ Email sent.")
    if hasattr(result, "message_id"):
        print(f"   message_id : {result.message_id}")
    if hasattr(result, "thread_id"):
        print(f"   thread_id  : {result.thread_id}")


def cmd_tag(args, client):
    """Add tags to a thread."""
    # The MCP uses tag_thread; the Python SDK may expose this via a different path.
    # We call the REST API directly if the SDK doesn't expose it.
    try:
        # Try SDK method first (if available)
        client.threads.tag(args.thread_id, tags=args.tags)
        print(f"✅ Tagged thread {args.thread_id} with: {args.tags}")
    except AttributeError:
        # Fall back to direct HTTP
        import urllib.request
        api_key = load_api_key()
        url = f"https://api.commune.email/v1/threads/{args.thread_id}/tags"
        body = json.dumps({"tags": args.tags}).encode()
        req = urllib.request.Request(url, data=body, method="POST")
        req.add_header("Authorization", f"Bearer {api_key}")
        req.add_header("Content-Type", "application/json")
        with urllib.request.urlopen(req) as resp:
            resp.read()
        print(f"✅ Tagged thread {args.thread_id} with: {args.tags}")


def cmd_status(args, client):
    """Set thread triage status."""
    valid = {"open", "needs_reply", "waiting", "closed"}
    if args.status not in valid:
        print(f"ERROR: status must be one of: {', '.join(sorted(valid))}")
        sys.exit(1)
    try:
        client.threads.set_status(args.thread_id, status=args.status)
        print(f"✅ Thread {args.thread_id} status → {args.status}")
    except AttributeError:
        import urllib.request
        api_key = load_api_key()
        url = f"https://api.commune.email/v1/threads/{args.thread_id}/status"
        body = json.dumps({"status": args.status}).encode()
        req = urllib.request.Request(url, data=body, method="PATCH")
        req.add_header("Authorization", f"Bearer {api_key}")
        req.add_header("Content-Type", "application/json")
        with urllib.request.urlopen(req) as resp:
            resp.read()
        print(f"✅ Thread {args.thread_id} status → {args.status}")


def cmd_stats(args, client):
    """Get deliverability stats."""
    try:
        stats = client.deliverability.stats(
            inbox_id=args.inbox_id or None,
            domain_id=args.domain_id or None,
            period=args.period,
        )
        print_json(stats)
    except AttributeError:
        import urllib.request
        api_key = load_api_key()
        params = f"period={args.period}"
        if args.inbox_id:
            params += f"&inbox_id={args.inbox_id}"
        url = f"https://api.commune.email/v1/delivery/metrics?{params}"
        req = urllib.request.Request(url)
        req.add_header("Authorization", f"Bearer {api_key}")
        with urllib.request.urlopen(req) as resp:
            data = json.loads(resp.read())
        print_json(data)


# ---------------------------------------------------------------------------
# CLI wiring
# ---------------------------------------------------------------------------

def main():
    parser = argparse.ArgumentParser(
        prog="commune",
        description="Commune CLI — agent-native email",
    )
    sub = parser.add_subparsers(dest="command")

    # test
    sub.add_parser("test", help="Verify API connection")

    # create-inbox
    p = sub.add_parser("create-inbox", help="Create a new inbox")
    p.add_argument("--local-part", required=True, help="Part before @, e.g. 'support'")
    p.add_argument("--domain-id", help="Domain ID (auto-resolved if omitted)")
    p.add_argument("--name", help="Display name")

    # list-inboxes
    p = sub.add_parser("list-inboxes", help="List all inboxes")
    p.add_argument("--domain-id", help="Filter by domain")

    # list-threads
    p = sub.add_parser("list-threads", help="List email threads")
    p.add_argument("--inbox-id", help="Inbox ID")
    p.add_argument("--domain-id", help="Domain ID")
    p.add_argument("--limit", type=int, default=20, help="Number of results (default: 20)")
    p.add_argument("--cursor", help="Pagination cursor")
    p.add_argument("--order", default="desc", choices=["desc", "asc"], help="Sort order")

    # read-thread
    p = sub.add_parser("read-thread", help="Read all messages in a thread")
    p.add_argument("--thread-id", required=True, help="Thread ID")
    p.add_argument("--limit", type=int, default=50, help="Max messages (default: 50)")
    p.add_argument("--order", default="asc", choices=["asc", "desc"], help="Sort order")

    # search
    p = sub.add_parser("search", help="Semantic search across threads")
    p.add_argument("--query", required=True, help="Natural language search query")
    p.add_argument("--inbox-id", help="Inbox ID")
    p.add_argument("--domain-id", help="Domain ID")
    p.add_argument("--limit", type=int, default=10, help="Number of results (default: 10)")

    # send
    p = sub.add_parser("send", help="Send an email or reply in a thread")
    p.add_argument("--to", required=True, help="Recipient email address")
    p.add_argument("--subject", required=True, help="Subject line")
    p.add_argument("--body", help="Plain text body")
    p.add_argument("--html", help="HTML body")
    p.add_argument("--inbox-id", help="Send from this inbox")
    p.add_argument("--thread-id", help="Reply in this thread")
    p.add_argument("--cc", help="CC addresses (comma-separated)")
    p.add_argument("--reply-to", help="Reply-to address")

    # tag
    p = sub.add_parser("tag", help="Add tags to a thread")
    p.add_argument("--thread-id", required=True, help="Thread ID")
    p.add_argument("--tags", required=True, help="Comma-separated tags, e.g. 'urgent,vip'")

    # status
    p = sub.add_parser("status", help="Set thread triage status")
    p.add_argument("--thread-id", required=True, help="Thread ID")
    p.add_argument(
        "--status",
        required=True,
        choices=["open", "needs_reply", "waiting", "closed"],
        help="New status",
    )

    # stats
    p = sub.add_parser("stats", help="Get deliverability stats")
    p.add_argument("--inbox-id", help="Inbox ID")
    p.add_argument("--domain-id", help="Domain ID")
    p.add_argument("--period", default="7d", choices=["24h", "7d", "30d"], help="Time period")

    args = parser.parse_args()

    if not args.command or args.command == "help":
        parser.print_help()
        return

    client = get_client()

    dispatch = {
        "test": cmd_test,
        "create-inbox": cmd_create_inbox,
        "list-inboxes": cmd_list_inboxes,
        "list-threads": cmd_list_threads,
        "read-thread": cmd_read_thread,
        "search": cmd_search,
        "send": cmd_send,
        "tag": cmd_tag,
        "status": cmd_status,
        "stats": cmd_stats,
    }

    handler = dispatch.get(args.command)
    if not handler:
        print(f"Unknown command: {args.command}")
        parser.print_help()
        sys.exit(1)

    handler(args, client)


if __name__ == "__main__":
    main()
```

