---
name: ringg-voice-agent
description: >
  Integrate Ringg AI voice agents with OpenClaw for making, receiving, and managing phone calls
  powered by Ringg's Voice OS. Use this skill when the user wants to: (1) make outbound voice calls
  via Ringg AI agents, (2) trigger Ringg AI campaigns from OpenClaw, (3) check call status or
  retrieve call history/analytics from Ringg, (4) manage Ringg AI assistants (list, create, update),
  (5) connect OpenClaw to Ringg's voice platform for automated phone interactions like lead
  qualification, feedback collection, appointment reminders, or order confirmations, (6) set up
  Ringg AI as a voice provider for the OpenClaw agent. Triggers on mentions of "ringg", "voice call",
  "phone call via ringg", "ringg agent", "ringg campaign", "voice AI call", or any request to
  initiate/manage calls through the Ringg AI platform.
---

# Ringg Voice Agent Skill for OpenClaw

This skill connects OpenClaw to [Ringg AI](https://www.ringg.ai) — a Voice OS for enterprises
that provides low-latency (<337ms), multilingual (20+ languages) AI voice agents for phone
interactions including lead qualification, feedback collection, confirmations, and more.

## Prerequisites

- A Ringg AI account with API access
- `RINGG_API_KEY` environment variable set (obtain from Ringg AI dashboard)
- `RINGG_WORKSPACE_ID` environment variable set
- Optional: `RINGG_DEFAULT_ASSISTANT_ID` for a default voice agent
- Optional: `RINGG_DEFAULT_FROM_NUMBER` for outbound calls

## Configuration

Add to `openclaw.json` under `skills.entries`:

```json
{
  "skills": {
    "entries": {
      "ringg-voice-agent": {
        "enabled": true,
        "apiKey": "RINGG_API_KEY",
        "env": {
          "RINGG_API_KEY": "<your-ringg-api-key>",
          "RINGG_WORKSPACE_ID": "<your-workspace-id>",
          "RINGG_DEFAULT_ASSISTANT_ID": "<optional-default-assistant-id>",
          "RINGG_DEFAULT_FROM_NUMBER": "<optional-default-number>"
        }
      }
    }
  }
}
```

## Available Actions

### 1. Make an Outbound Call

Initiate a call from a Ringg AI assistant to a phone number.

```bash
# Basic outbound call
curl -X POST "https://api.ringg.ai/v1/calls/outbound" \
  -H "Authorization: Bearer $RINGG_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "assistant_id": "<assistant-id>",
    "to_number": "+919876543210",
    "from_number": "+918001234567",
    "dynamic_variables": {
      "customer_name": "Rahul",
      "order_id": "ORD-12345"
    }
  }'
```

**Parameters:**
- `assistant_id` — ID of the Ringg voice agent to use (falls back to `RINGG_DEFAULT_ASSISTANT_ID`)
- `to_number` — Destination phone number in E.164 format
- `from_number` — Caller ID number (falls back to `RINGG_DEFAULT_FROM_NUMBER`)
- `dynamic_variables` — Key-value pairs passed into the agent's conversation context

When the user says "call +91XXXXXXXXXX" or "make a call to [name/number]", use this action.
If no assistant_id is specified, use `RINGG_DEFAULT_ASSISTANT_ID`. If no from_number is specified,
use `RINGG_DEFAULT_FROM_NUMBER`.

### 2. Launch a Campaign

Trigger a batch calling campaign for multiple contacts.

```bash
curl -X POST "https://api.ringg.ai/v1/campaigns/launch" \
  -H "Authorization: Bearer $RINGG_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "campaign_id": "<campaign-id>",
    "contacts": [
      {"phone": "+919876543210", "name": "Rahul", "custom_field": "value"},
      {"phone": "+919876543211", "name": "Priya", "custom_field": "value"}
    ]
  }'
```

When the user asks to "launch a campaign", "start calling a list", or "run outbound calls for
[list/segment]", use this action.

### 3. Check Call Status

```bash
curl -X GET "https://api.ringg.ai/v1/calls/{call_id}/status" \
  -H "Authorization: Bearer $RINGG_API_KEY"
```

Returns: call status (ringing, in-progress, completed, failed), duration, transcript summary,
and disposition.

### 4. Get Call History & Analytics

```bash
# Recent call history
curl -X GET "https://api.ringg.ai/v1/calls/history?limit=20" \
  -H "Authorization: Bearer $RINGG_API_KEY"

# Analytics for a time range
curl -X GET "https://api.ringg.ai/v1/analytics?from=2026-02-01&to=2026-02-06" \
  -H "Authorization: Bearer $RINGG_API_KEY"
```

When the user asks "how did the calls go", "show me call analytics", or "what happened on
yesterday's calls", use these endpoints.

### 5. List Assistants

```bash
curl -X GET "https://api.ringg.ai/v1/assistants" \
  -H "Authorization: Bearer $RINGG_API_KEY"
```

When the user asks "which agents do I have", "list my ringg assistants", or needs to select
an assistant before making a call, use this.

### 6. Get Call Transcript

```bash
curl -X GET "https://api.ringg.ai/v1/calls/{call_id}/transcript" \
  -H "Authorization: Bearer $RINGG_API_KEY"
```

When the user asks "what was said on the call" or "get the transcript", use this.

## Webhook Integration (Inbound Events)

Ringg AI can push real-time call events to OpenClaw via webhooks. To receive call status
updates, transcripts, and dispositions:

1. Expose OpenClaw's webhook endpoint:
   ```bash
   ngrok http 18789
   ```

2. Configure the webhook URL in Ringg AI dashboard or via API:
   ```bash
   curl -X POST "https://api.ringg.ai/v1/webhooks" \
     -H "Authorization: Bearer $RINGG_API_KEY" \
     -H "Content-Type: application/json" \
     -d '{
       "url": "https://your-ngrok-url.ngrok.io/webhook/ringg",
       "events": ["call.completed", "call.failed", "call.transcript_ready"]
     }'
   ```

3. OpenClaw will receive POST payloads with call events that can trigger agent actions.

## Usage Patterns

**Natural language triggers → actions:**

| User says | Action |
|-----------|--------|
| "Call Rahul at +919876543210" | Outbound call with default assistant |
| "Use the PolicyBazaar agent to call this lead" | Outbound call with specific assistant |
| "Launch the feedback campaign" | Campaign launch |
| "How did the last 10 calls go?" | Call history |
| "Get the transcript for call XYZ" | Call transcript |
| "What agents do I have in Ringg?" | List assistants |
| "Show me today's call analytics" | Analytics |

## Error Handling

- **401 Unauthorized**: Check `RINGG_API_KEY` is valid
- **404 Not Found**: Verify assistant_id, call_id, or campaign_id exists
- **429 Rate Limited**: Back off and retry after the indicated interval
- **Phone number format**: Always use E.164 format (e.g., +919876543210 for India)

## API Reference

For full API details, see `references/api_reference.md` in this skill directory, or
visit the [Ringg AI API Docs](https://docs.ringg.ai).

## [Additional Markdown]

### references/api_reference.md

# Ringg AI API Reference

Base URL: `https://api.ringg.ai/v1`

Authentication: Bearer token via `Authorization: Bearer <RINGG_API_KEY>` header.

---

## Workspace

### Get Workspace Info
```
GET /workspace
```
Returns workspace details including ID, name, plan, and usage.

---

## Assistants

### List Assistants
```
GET /assistants
```
Returns all voice assistants in the workspace.

**Response:**
```json
{
  "assistants": [
    {
      "id": "asst_abc123",
      "name": "PolicyBazaar Health",
      "language": "en-hi",
      "status": "active",
      "created_at": "2026-01-15T10:00:00Z"
    }
  ]
}
```

### Get Assistant Details
```
GET /assistants/{assistant_id}
```

### Create Assistant
```
POST /assistants
```
**Body:**
```json
{
  "name": "My Voice Agent",
  "language": "en",
  "prompt": "You are a helpful customer service agent for...",
  "voice": "female-1",
  "first_message": "Hello! Thank you for your time today."
}
```

### Update Assistant
```
PATCH /assistants/{assistant_id}
```
Same body fields as create; only include fields to update.

---

## Numbers

### List Numbers
```
GET /numbers
```
Returns phone numbers associated with the workspace.

### Assign Number to Assistant
```
POST /numbers/{number_id}/assign
```
**Body:**
```json
{
  "assistant_id": "asst_abc123"
}
```

---

## Calling

### Initiate Outbound Call
```
POST /calls/outbound
```
**Body:**
```json
{
  "assistant_id": "asst_abc123",
  "to_number": "+919876543210",
  "from_number": "+918001234567",
  "dynamic_variables": {
    "customer_name": "Rahul",
    "order_id": "ORD-12345",
    "product": "Health Insurance Premium"
  },
  "webhook_url": "https://optional-per-call-webhook.example.com/callback"
}
```

**Response:**
```json
{
  "call_id": "call_xyz789",
  "status": "initiated",
  "to_number": "+919876543210",
  "from_number": "+918001234567",
  "assistant_id": "asst_abc123",
  "created_at": "2026-02-06T14:30:00Z"
}
```

### Get Call Status
```
GET /calls/{call_id}/status
```
**Response:**
```json
{
  "call_id": "call_xyz789",
  "status": "completed",
  "duration_seconds": 145,
  "disposition": "interested",
  "summary": "Customer expressed interest in health insurance renewal.",
  "ended_at": "2026-02-06T14:32:25Z"
}
```

Possible `status` values: `initiated`, `ringing`, `in-progress`, `completed`, `failed`, `no-answer`, `busy`.

### Get Call Transcript
```
GET /calls/{call_id}/transcript
```
**Response:**
```json
{
  "call_id": "call_xyz789",
  "transcript": [
    {"role": "agent", "text": "Hello Rahul, I'm calling from..."},
    {"role": "customer", "text": "Yes, tell me more..."}
  ],
  "language": "en-hi"
}
```

### End Call
```
POST /calls/{call_id}/end
```

---

## Campaigns

### List Campaigns
```
GET /campaigns
```

### Launch Campaign
```
POST /campaigns/launch
```
**Body:**
```json
{
  "campaign_id": "camp_abc123",
  "contacts": [
    {
      "phone": "+919876543210",
      "name": "Rahul",
      "email": "rahul@example.com",
      "custom_fields": {"policy_number": "POL-456"}
    }
  ],
  "schedule": {
    "start_time": "2026-02-07T09:00:00+05:30",
    "end_time": "2026-02-07T18:00:00+05:30",
    "timezone": "Asia/Kolkata"
  }
}
```

### Get Campaign Status
```
GET /campaigns/{campaign_id}/status
```

---

## History

### Get Call History
```
GET /calls/history?limit=20&offset=0&from=2026-02-01&to=2026-02-06
```

Query parameters:
- `limit` — Max results (default 20, max 100)
- `offset` — Pagination offset
- `from` / `to` — Date range (ISO 8601)
- `assistant_id` — Filter by assistant
- `status` — Filter by status (completed, failed, etc.)
- `disposition` — Filter by disposition

---

## Analytics

### Get Analytics
```
GET /analytics?from=2026-02-01&to=2026-02-06
```

**Response:**
```json
{
  "total_calls": 1250,
  "completed": 980,
  "failed": 45,
  "no_answer": 225,
  "avg_duration_seconds": 132,
  "dispositions": {
    "interested": 420,
    "not_interested": 310,
    "callback_requested": 150,
    "other": 100
  }
}
```

---

## Webhooks

### Register Webhook
```
POST /webhooks
```
**Body:**
```json
{
  "url": "https://your-endpoint.example.com/webhook/ringg",
  "events": ["call.completed", "call.failed", "call.transcript_ready", "campaign.completed"],
  "secret": "optional-signing-secret"
}
```

### Webhook Event Payload (call.completed)
```json
{
  "event": "call.completed",
  "call_id": "call_xyz789",
  "assistant_id": "asst_abc123",
  "to_number": "+919876543210",
  "status": "completed",
  "duration_seconds": 145,
  "disposition": "interested",
  "summary": "Customer expressed interest.",
  "transcript_available": true,
  "timestamp": "2026-02-06T14:32:25Z"
}
```

Available webhook events:
- `call.initiated`
- `call.ringing`
- `call.answered`
- `call.completed`
- `call.failed`
- `call.transcript_ready`
- `campaign.started`
- `campaign.completed`

### List Webhooks
```
GET /webhooks
```

### Delete Webhook
```
DELETE /webhooks/{webhook_id}
```

---

## Web Call (Embeddable)

### Get Web Call Embed Token
```
POST /webcall/token
```
**Body:**
```json
{
  "assistant_id": "asst_abc123",
  "visitor_info": {
    "name": "Website Visitor",
    "page_url": "https://example.com/pricing"
  }
}
```

Returns a short-lived token for the JavaScript embed widget.

---

## Rate Limits

- Standard: 60 requests/minute per API key
- Outbound calls: Subject to workspace plan limits
- Campaign launches: 1 concurrent campaign per assistant (configurable)

## Error Codes

| Code | Meaning |
|------|---------|
| 400  | Bad request — check body format and required fields |
| 401  | Invalid or expired API key |
| 403  | Insufficient permissions for this workspace |
| 404  | Resource not found (assistant, call, campaign) |
| 429  | Rate limited — retry after `Retry-After` header value |
| 500  | Internal server error — retry with backoff |


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "siddharthpilani",
  "slug": "ringg-voice-agent",
  "displayName": "Ringg Voice Agent",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770402670753,
    "commit": "https://github.com/openclaw/skills/commit/f814249e903ff682aee04e4a6510cd5563047aae"
  },
  "history": []
}
```

