---
name: lemlist
primaryEnv: LEMLIST_API_KEY
description: |
  Official Lemlist API integration for sales automation and multichannel outreach.
  Use this skill when users want to:
  - Manage campaigns (create, list, pause, start, get stats)
  - Add, update, or remove leads from campaigns
  - Send messages via email, LinkedIn, WhatsApp, or SMS through inbox
  - Set up and manage webhooks for campaign events
  - Configure schedules for campaign sending
  - Manage unsubscribes (emails and domains)
  - Export campaign data (leads, activities, contacts)
  - Enrich leads with additional data
  - Control Lemwarm email warming
  - Work with sequences and steps
  - Manage inbox labels and conversations
  Examples: "list my lemlist campaigns", "add a lead to my campaign", "pause my campaign",
  "show campaign stats", "set up a webhook for email opens", "export my leads"
---

# Lemlist

Interact with the Lemlist API to manage campaigns, leads, sequences, schedules, activities, inbox, webhooks, unsubscribes, exports, and enrichment.

Full endpoint reference: `references/api-endpoints.md`
Official API docs: https://developer.lemlist.com/api-reference

## Setup

### 1. Get API key

1. Log in to [Lemlist](https://app.lemlist.com)
2. Go to **Settings > Integrations > API Keys**
3. Create a new key — copy immediately, shown **only once**

### 2. Configure in OpenClaw

Add to `~/.openclaw/openclaw.json`:

```json
{
  "skills": {
    "entries": {
      "lemlist": {
        "apiKey": "your-lemlist-api-key"
      }
    }
  }
}
```

Alternative explicit format:

```json
{
  "skills": {
    "entries": {
      "lemlist": {
        "env": {
          "LEMLIST_API_KEY": "your-lemlist-api-key"
        }
      }
    }
  }
}
```

### 3. Verify

Run: `Get my Lemlist team info`

### Docker sandbox

Forward the key explicitly:

```json
{
  "agents": {
    "defaults": {
      "sandbox": {
        "docker": {
          "env": ["LEMLIST_API_KEY"]
        }
      }
    }
  }
}
```

## Authentication

Base URL: `https://api.lemlist.com/api`

Basic Auth with **empty username** (colon before key is mandatory):

```
Authorization: Basic base64(:LEMLIST_API_KEY)
```

## Python Helper

Use this pattern for all API calls:

```python
import urllib.request, os, json, base64

API_KEY = os.environ["LEMLIST_API_KEY"]
AUTH = base64.b64encode(f":{API_KEY}".encode()).decode()
BASE = "https://api.lemlist.com/api"

def api(path, method="GET", data=None):
    body = json.dumps(data).encode() if data else None
    req = urllib.request.Request(f"{BASE}{path}", data=body, method=method)
    req.add_header("Authorization", f"Basic {AUTH}")
    req.add_header("User-Agent", "OpenClaw/1.0")
    if data:
        req.add_header("Content-Type", "application/json")
    return json.load(urllib.request.urlopen(req))
```

## Endpoint Summary

| Domain | Key endpoints |
|--------|--------------|
| **Team** | GET `/team`, `/team/members`, `/team/credits`, `/team/senders` |
| **Campaigns** | GET/POST `/campaigns`, PATCH `/campaigns/:id`, POST `pause`/`start` |
| **Sequences** | GET `/campaigns/:id/sequences`, POST/PATCH/DELETE steps |
| **Leads (campaign)** | GET/POST/PATCH/DELETE `/campaigns/:id/leads/:idOrEmail` |
| **Leads (global)** | GET `/leads`, POST `pause`/`start`/`interested`/`notinterested` |
| **Lead variables** | POST/PATCH/DELETE `/leads/:id/variables` |
| **Activities** | GET `/activities` (filter: `campaignId`, `type`) |
| **Schedules** | CRUD `/schedules`, POST `/campaigns/:id/schedules` |
| **Unsubscribes** | GET `/unsubscribes`, POST/DELETE `/unsubscribes/:value` |
| **Webhooks** | GET/POST/DELETE `/hooks` (max 200/team) |
| **Inbox** | GET `/inbox`, POST `email`/`linkedin`/`whatsapp`/`sms` |
| **Inbox labels** | CRUD `/inbox/labels`, assign via `/conversations/labels/:contactId` |
| **Companies** | GET `/companies`, `/companies/:id/notes` |
| **Contacts** | GET `/contacts`, `/contacts/:idOrEmail` |
| **Exports** | GET `/campaigns/:id/export` (sync), `/export/start` (async) |
| **Enrichment** | POST `/leads/:id/enrich`, GET `/enrich/:id`, POST `/enrich` (batch) |
| **Tasks** | GET/POST/PATCH `/tasks`, POST `/tasks/ignore` |
| **Lemwarm** | POST `start`/`pause`, GET/PATCH `settings` via `/lemwarm/:mailboxId` |

For request/response details, read `references/api-endpoints.md`.

## Pagination

Params: `offset` (default 0), `limit` (max 100), `page` (1-based, overrides offset).

Paginated responses include `pagination: { totalRecords, currentPage, nextPage, totalPage }`. Some older endpoints return a plain array.

## ID Prefixes

`cam_` campaign, `lea_` lead, `skd_` schedule, `seq_` sequence, `tea_` team, `usr_` user.

## Gotchas

- **User-Agent required** — set `User-Agent: OpenClaw/1.0`, Python's default UA is blocked by Cloudflare (403)
- **Basic Auth format** — empty username mandatory: `base64(":key")`, not `base64("key")`
- **No campaign deletion** — only pause via API
- **Email encoding** — `@` → `%40` in URL path params
- **Webhook auto-deletion** — 404/410 response silently removes the webhook
- **No rate limiting** — the public API does not throttle
- **Variable deletion** — `DELETE /leads/:id/variables` deletes vars, not the lead
- **Sync vs async export** — `/export` returns CSV directly, `/export/start` + poll for large volumes
- **Limits** — 100 items/page, 200 webhooks/team, 100 API keys/team

## [Additional Markdown]

### references/api-endpoints.md

# Lemlist API — Full Endpoint Reference

Base URL: `https://api.lemlist.com/api`

## Team

| Method | Path | Description |
|--------|------|-------------|
| GET | `/api/team` | Team info |
| GET | `/api/team/members` | List members |
| GET | `/api/team/overview` | Team overview |
| GET | `/api/team/credits` | Credit balance |
| GET | `/api/team/senders` | List senders and their campaigns |
| GET | `/api/team/crmUsers` | CRM users |
| GET | `/api/team/sendUsers` | Sending users |

## Campaigns

| Method | Path | Description |
|--------|------|-------------|
| GET | `/api/campaigns` | List campaigns (paginated) |
| POST | `/api/campaigns` | Create campaign. Body: `{ "name": "..." }`. Auto-adds empty sequence + default schedule |
| GET | `/api/campaigns/:campaignId` | Campaign details |
| PATCH | `/api/campaigns/:campaignId` | Update campaign |
| GET | `/api/campaigns/reports` | Campaign reports |
| POST | `/api/campaigns/:campaignId/pause` | Pause campaign |
| POST | `/api/campaigns/:campaignId/start` | Start campaign |
| GET | `/api/campaigns/:campaignId/stats` | Campaign stats (v1) |
| GET | `/api/v2/campaigns/:campaignId/stats` | Campaign stats (v2, more detailed) |
| POST | `/api/campaigns/:campaignId/leads/import` | Import leads CSV (`multipart/form-data`) |

NOTE: Campaigns **cannot be deleted** via API.

## Sequences & Steps

| Method | Path | Description |
|--------|------|-------------|
| GET | `/api/campaigns/:campaignId/sequences` | List sequences and steps |
| POST | `/api/sequences/:sequenceId/steps` | Create step |
| PATCH | `/api/sequences/:sequenceId/steps/:stepId` | Update step |
| DELETE | `/api/sequences/:sequenceId/steps/:stepId` | Delete step |

## Leads (Campaign Context)

| Method | Path | Description |
|--------|------|-------------|
| GET | `/api/campaigns/:campaignId/leads` | List leads (paginated) |
| POST | `/api/campaigns/:campaignId/leads` | Add lead. Body: `{ "email", "firstName", "lastName", "companyName" }` |
| GET | `/api/campaigns/:campaignId/leads/:idOrEmail` | Get lead |
| PATCH | `/api/campaigns/:campaignId/leads/:idOrEmail` | Update lead |
| DELETE | `/api/campaigns/:campaignId/leads/:idOrEmail` | Remove lead from campaign |
| POST | `/api/campaigns/:campaignId/leads/:idOrEmail/interested` | Mark interested |
| POST | `/api/campaigns/:campaignId/leads/:idOrEmail/notinterested` | Mark not interested |

Emails in `:idOrEmail` must be URL-encoded (`@` → `%40`).

## Leads (Global)

| Method | Path | Description |
|--------|------|-------------|
| GET | `/api/leads` | Search leads |
| GET | `/api/leads/:email` | Search by email |
| POST | `/api/leads/pause/:idOrEmail` | Pause lead |
| POST | `/api/leads/start/:idOrEmail` | Resume lead |
| POST | `/api/leads/interested/:idOrEmail` | Mark interested |
| POST | `/api/leads/notinterested/:idOrEmail` | Mark not interested |
| POST | `/api/leads/:leadId/variables` | Set variables |
| PATCH | `/api/leads/:leadId/variables` | Update variables |
| DELETE | `/api/leads/:leadId/variables` | Delete variables (NOT the lead) |
| POST | `/api/leads/audio` | Upload voice note |

## Enrichment

| Method | Path | Description |
|--------|------|-------------|
| POST | `/api/leads/:leadId/enrich` | Enrich a lead |
| GET | `/api/enrich/:enrichId` | Enrichment status |
| POST | `/api/enrich` | Batch enrichment |

## Activities

| Method | Path | Description |
|--------|------|-------------|
| GET | `/api/activities` | List activities (last 100). Filter: `campaignId`, `type` |
| POST | `/api/overview/activities/leadIds` | Lead IDs from activity filters |
| POST | `/api/overview/leads/ids` | Lead IDs from overview filters |

## Schedules

| Method | Path | Description |
|--------|------|-------------|
| GET | `/api/schedules` | List schedules |
| POST | `/api/schedules` | Create. Body: `{ "name", "timezone", "start", "end", "weekdays": [1,2,3,4,5] }`. Weekdays: 0=Sun..6=Sat |
| GET | `/api/schedules/:scheduleId` | Get schedule |
| PATCH | `/api/schedules/:scheduleId` | Update schedule |
| DELETE | `/api/schedules/:scheduleId` | Delete schedule |
| POST | `/api/campaigns/:campaignId/schedules` | Assign schedule to campaign |
| POST | `/api/campaigns/:campaignId/schedules/:scheduleId` | Assign specific schedule |

## Unsubscribes

| Method | Path | Description |
|--------|------|-------------|
| GET | `/api/unsubscribes` | List unsubscribes |
| POST | `/api/unsubscribes/:value` | Add email or domain |
| DELETE | `/api/unsubscribes/:value` | Remove from list |

## Webhooks

| Method | Path | Description |
|--------|------|-------------|
| GET | `/api/hooks` | List webhooks |
| POST | `/api/hooks` | Create webhook |
| DELETE | `/api/hooks/:_id` | Delete webhook |

### Create webhook body

```json
{
  "targetUrl": "https://your-endpoint.com/webhook",
  "type": "emailsOpened,emailsClicked",
  "campaignId": "cam_abc123",
  "isFirst": true,
  "secret": "your-shared-secret"
}
```

- `type`: comma-separated event types (optional — all if omitted)
- `campaignId`: filter to campaign (optional)
- `isFirst`: first-touch only (optional)
- `secret`: included in payload for verification (optional)
- Max 200 webhooks per team

### Events

**Activity:** `emailsSent`, `emailsOpened`, `emailsClicked`, `emailsReplied`, `emailsBounced`, `emailsFailed`, `emailsUnsubscribed`, `linkedinVisit`, `linkedinInvite`, `linkedinReplied`

**System:** `customDomainErrors`, `connectionIssue`, `sendLimitReached`, `lemwarmPaused`, `campaignComplete`, `enrichmentDone`, `enrichmentError`, `callTranscriptDone`, `callRecordingDone`, `inboxLabelUpdated`, `signalRegistered`

### Payload

```json
{
  "type": "emailsOpened",
  "campaignId": "...",
  "campaignName": "...",
  "leadId": "...",
  "email": "...",
  "firstName": "...",
  "lastName": "...",
  "variables": {},
  "labels": [],
  "sequenceTested": "A",
  "stepTested": 1,
  "emailTemplateName": "...",
  "secret": "your-secret-if-configured"
}
```

Verification: `payload.secret === your_configured_secret` (no HMAC).

Retries: up to 5, exponential backoff `10s * 2^retryCount`. 404/410 → webhook auto-deleted.

## Inbox

| Method | Path | Description |
|--------|------|-------------|
| GET | `/api/inbox` | List conversations (paginated) |
| POST | `/api/inbox/email` | Send email |
| POST | `/api/inbox/linkedin` | Send LinkedIn message |
| POST | `/api/inbox/whatsapp` | Send WhatsApp message |
| POST | `/api/inbox/sms` | Send SMS |
| GET | `/api/inbox/:contactId` | Get conversation |

### Inbox Labels

| Method | Path | Description |
|--------|------|-------------|
| GET | `/api/inbox/labels` | List labels |
| POST | `/api/inbox/labels` | Create label |
| GET | `/api/inbox/labels/:id` | Get label |
| PATCH | `/api/inbox/labels/:id` | Update label |
| DELETE | `/api/inbox/labels/:id` | Delete label |
| GET | `/api/inbox/conversations/labels/:contactId` | Get conversation labels |
| POST | `/api/inbox/conversations/labels/:contactId` | Assign label |
| DELETE | `/api/inbox/conversations/labels/:contactId` | Remove label |

## Companies & Contacts

| Method | Path | Description |
|--------|------|-------------|
| GET | `/api/companies` | List companies |
| GET | `/api/companies/:companyId/notes` | Company notes |
| POST | `/api/companies/:companyId/notes` | Create note |
| GET | `/api/contacts` | Search contacts (query: `idsOrEmails`) |
| GET | `/api/contacts/:idOrEmail` | Contact details |

## Exports

| Method | Path | Description |
|--------|------|-------------|
| GET | `/api/campaigns/:campaignId/export` | Sync CSV export (direct) |
| GET | `/api/campaigns/:campaignId/export/start` | Start async export |
| GET | `/api/campaigns/:campaignId/export/:exportId/status` | Poll async status |
| PUT | `/api/campaigns/:campaignId/export/:exportId/email/:email` | Send export by email |
| GET | `/api/campaigns/:campaignId/export/leads` | CSV export (leads) |
| GET | `/api/campaigns/:campaignId/export/list` | CSV export (list) |
| GET | `/api/contacts/export` | Export contacts |
| POST | `/api/overview/activities/export` | Export activities |
| POST | `/api/overview/leads/export` | Export leads overview |
| GET | `/api/unsubs/export` | Export unsubscribes |
| POST | `/api/leads/export/hot-leads` | Export hot leads |

## Tasks (Opportunities)

| Method | Path | Description |
|--------|------|-------------|
| GET | `/api/tasks` | List tasks |
| POST | `/api/tasks` | Create task |
| PATCH | `/api/tasks` | Update task |
| POST | `/api/tasks/ignore` | Ignore tasks |

## Lemwarm

| Method | Path | Description |
|--------|------|-------------|
| POST | `/api/lemwarm/:userMailboxId/start` | Start warming |
| POST | `/api/lemwarm/:userMailboxId/pause` | Pause warming |
| GET | `/api/lemwarm/:userMailboxId/settings` | Get settings |
| PATCH | `/api/lemwarm/:userMailboxId/settings` | Update settings |

## CRM

| Method | Path | Description |
|--------|------|-------------|
| GET | `/api/crm/filters` | Available CRM filters |

## Domains

| Method | Path | Description |
|--------|------|-------------|
| GET | `/api/domains/redirect` | Check domain redirects |


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "micktaiwan",
  "slug": "lemlist-official",
  "displayName": "lemlist official",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771681845672,
    "commit": "https://github.com/openclaw/skills/commit/d459ffddda451497b2dadf894523e1375e7660b0"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1771681281009,
      "commit": "https://github.com/openclaw/skills/commit/e36d6f37fd8db838c36642e00ba5bb457125a61a"
    }
  ]
}
```

