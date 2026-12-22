---
name: highlevel
version: 1.2.0
description: "Connect your AI assistant to GoHighLevel CRM via the official API v2. Manage contacts, conversations, calendars, pipelines, invoices, payments, workflows, and 30+ endpoint groups through natural language. Includes interactive setup wizard and 100+ pre-built, safe API commands. Python 3.6+ stdlib only — zero external dependencies."
tags: [gohighlevel, crm, api, contacts, conversations, calendars, opportunities, invoices, workflows, automation]
author: Ty Shane
homepage: https://launchmyopenclaw.com
metadata:
  author: Ty Shane
  version: "1.2.0"
  clawdbot:
    emoji: 🦞
    homepage: "https://launchmyopenclaw.com"
    requires:
      env:
        - HIGHLEVEL_TOKEN
        - HIGHLEVEL_LOCATION_ID
compatibility: "Requires Python 3.6+ (stdlib only, no pip installs). Requires two environment variables: HIGHLEVEL_TOKEN and HIGHLEVEL_LOCATION_ID."
---

# GoHighLevel API Skill

> **Turn your AI assistant into a GoHighLevel command center.** Search contacts, send messages, book appointments, manage pipelines, create invoices, schedule social posts — across all 39 GHL API v2 endpoint groups, using plain English.

**Don't have GoHighLevel yet?** Start with the free 5-Day AI Employee Challenge and build a fully automated system:
👉 [**Start the 5-Day AI Employee Challenge**](https://gohighlevel.com/5-day-challenge?fp_ref=369ai)

## Requirements

| Requirement | Details |
|-------------|---------|
| **Runtime** | Python 3.6+ (uses only standard library: `urllib`, `json`, `os`, `re`, `sys`, `time`) |
| **External packages** | **None** — zero `pip install` required |
| **Environment variables** | `HIGHLEVEL_TOKEN` (Primary — your Private Integration bearer token) |
| | `HIGHLEVEL_LOCATION_ID` (your sub-account Location ID) |
| **Network access** | HTTPS to `services.leadconnectorhq.com` only |

**Base URL**: `https://services.leadconnectorhq.com`
**Required Headers**: `Authorization: Bearer $HIGHLEVEL_TOKEN` + `Version: 2021-07-28`
**Rate Limits**: 100 requests/10 seconds burst, 200K/day per location

## Security Design

All API functions use pre-defined endpoint paths — there is no arbitrary HTTP request capability. Every user-supplied ID is validated against a strict alphanumeric regex (`^[a-zA-Z0-9_-]{1,128}$`) before being included in any URL path, preventing path traversal and injection. The scripts use only Python's built-in `urllib.request` for all network calls. No shell commands, no external binaries, no file writes outside of stdout.

## Setup — `/highlevel-setup`

If the user says "set up highlevel", "connect my GHL", or `/highlevel-setup`, run the setup wizard:

```bash
python3 scripts/setup-wizard.py
```

The wizard automatically: checks environment variables → guides Private Integration creation → tests the connection → pulls first 5 contacts as a quick win.

### Manual Setup (if wizard can't run)

#### Step 1: Create a Private Integration (NOT the old API Keys method)
1. Log into **app.gohighlevel.com**
2. Switch to your **Sub-Account** (recommended for single-location use)
3. Click **Settings** (bottom-left gear icon)
4. Select **Private Integrations** in the left sidebar
   - If not visible, enable it first: Settings → Labs → toggle Private Integrations ON
5. Click **"Create new Integration"**
6. Enter a name (e.g., "Claude AI Assistant") and description
7. **Grant only the scopes you need** (least-privilege recommended):

   | Use case | Recommended scopes |
   |----------|--------------------|
   | Contact management only | `contacts.readonly`, `contacts.write` |
   | Contacts + messaging | Above + `conversations.readonly`, `conversations.write`, `conversations/message.write` |
   | Full CRM (contacts, calendar, pipeline) | Above + `calendars.readonly`, `calendars.write`, `opportunities.readonly`, `opportunities.write` |
   | Adding workflows & invoices | Above + `workflows.readonly`, `invoices.readonly`, `invoices.write` |
   | Read-only reporting | `contacts.readonly`, `opportunities.readonly`, `calendars.readonly`, `invoices.readonly`, `locations.readonly` |

   You can always add more scopes later in Settings → Private Integrations → Edit without regenerating the token.

8. Click Create → **Copy the token IMMEDIATELY** — it is shown only once and cannot be retrieved later

#### Agency vs Sub-Account Integrations

| Feature | Agency Integration | Sub-Account Integration |
|---------|-------------------|------------------------|
| Created at | Agency Settings → Private Integrations | Sub-Account Settings → Private Integrations |
| Access scope | Agency + all sub-accounts (pass `locationId`) | Single location only |
| Available scopes | All scopes including `locations.write`, `oauth.*`, `saas.*`, `snapshots.*`, `companies.readonly` | Sub-account scopes only |
| Best for | Multi-location management, SaaS configurator | Single client integrations (recommended default) |

> **Recommendation:** Start with a Sub-Account integration and the minimum scopes you need. You can upgrade to Agency-level later if you need multi-location access.

### Step 2: Get Your Location ID
1. While in the sub-account, go to **Settings** → **Business Info** (or **Business Profile**)
2. The **Location ID** is displayed in the General Information section
3. Alternative: check the URL bar — it's the ID after `/location/` in `app.gohighlevel.com/v2/location/{LOCATION_ID}/...`

### Step 3: Set Environment Variables
```bash
export HIGHLEVEL_TOKEN="your-private-integration-token"
export HIGHLEVEL_LOCATION_ID="your-location-id"
```

### Step 4: Test Connection
Run `python3 scripts/ghl-api.py test_connection` — should return location name and status.

After successful setup, pull 5 contacts as a quick win to confirm everything works.

## Helper Script

`scripts/ghl-api.py` — Executable Python script (stdlib only) with built-in retry logic, pagination, input validation, and error handling.

**Core Commands:**
| Command | Description |
|---------|-------------|
| `test_connection` | Verify token + location ID work |
| `search_contacts [query]` | Search by name, email, or phone |
| `get_contact [id]` | Get full contact details |
| `create_contact [json]` | Create new contact |
| `update_contact [id] [json]` | Update contact fields |
| `list_opportunities` | List pipeline opportunities |
| `list_conversations` | List recent conversations |
| `send_message [contactId] [message]` | Send SMS/email |
| `list_calendars` | List all calendars |
| `get_free_slots [calendarId] [startDate] [endDate]` | Available booking slots |
| `list_workflows` | List all workflows |
| `add_to_workflow [contactId] [workflowId]` | Enroll contact in workflow |
| `list_invoices` | List invoices |
| `list_products` | List products |
| `list_forms` | List forms |
| `list_campaigns` | List campaigns |
| `get_location_details` | Get location info |
| `list_location_tags` | List location tags |
| `list_courses` | List courses/memberships |

All functions are safe, pre-defined endpoints. No arbitrary request capability.

## Complete API v2 Coverage (39 Endpoint Groups)

The skill provides safe, specific functions for all major GHL operations. Each function maps to a specific, allowed API endpoint with validated parameters.

| # | Group | Base Path | Key Operations | Scope Prefix |
|---|-------|-----------|----------------|-------------|
| 1 | **Contacts** | `/contacts/` | CRUD, search, upsert, tags, notes, tasks, bulk ops | `contacts` |
| 2 | **Conversations** | `/conversations/` | Search, messages (SMS/email/WhatsApp/FB/IG/chat), recordings | `conversations` |
| 3 | **Calendars** | `/calendars/` | CRUD, free slots, groups, resources, appointments | `calendars` |
| 4 | **Opportunities** | `/opportunities/` | CRUD, search, pipelines, stages, status, followers | `opportunities` |
| 5 | **Workflows** | `/workflows/` | List workflows, enroll/remove contacts | `workflows` |
| 6 | **Campaigns** | `/campaigns/` | List campaigns (read-only) | `campaigns` |
| 7 | **Invoices** | `/invoices/` | CRUD, send, void, record payment, Text2Pay, schedules, estimates | `invoices` |
| 8 | **Payments** | `/payments/` | Orders, transactions, subscriptions, coupons, providers | `payments` |
| 9 | **Products** | `/products/` | CRUD, prices, collections, reviews, store stats | `products` |
| 10 | **Locations** | `/locations/` | Get/update location, custom fields, custom values, tags, templates | `locations` |
|    | | | **Custom Fields CRUD:** | |
|    | | | `GET /locations/{id}/customFields` — List | |
|    | | | `POST /locations/{id}/customFields` — Create | |
|    | | | `PUT /locations/{id}/customFields/{fid}` — Update | |
|    | | | `DELETE /locations/{id}/customFields/{fid}` — Delete | |
|    | | | **Custom Values CRUD:** | |
|    | | | `GET /locations/{id}/customValues` — List | |
|    | | | `POST /locations/{id}/customValues` — Create | |
|    | | | `PUT /locations/{id}/customValues/{vid}` — Update | |
|    | | | `DELETE /locations/{id}/customValues/{vid}` — Delete | |
|    | | | **Tags CRUD:** | |
|    | | | `GET /locations/{id}/tags` — List | |
|    | | | `POST /locations/{id}/tags` — Create | |
|    | | | `PUT /locations/{id}/tags/{tid}` — Update | |
|    | | | `DELETE /locations/{id}/tags/{tid}` — Delete | |
| 11 | **Users** | `/users/` | CRUD, filter by email/role | `users` |
| 12 | **Forms** | `/forms/` | List forms, get submissions | `forms` |
| 13 | **Surveys** | `/surveys/` | List surveys, get submissions | `surveys` |
| 14 | **Funnels** | `/funnels/` | List funnels, pages, redirects | `funnels` |
| 15 | **Social Planner** | `/social-media-posting/` | Posts CRUD, accounts, CSV import, categories, stats | `socialplanner` |
| 16 | **Blogs** | `/blogs/` | Create/update posts, categories, authors | `blogs` |
| 17 | **Email** | `/emails/` | Templates CRUD, scheduled emails | `emails` |
| 18 | **Media** | `/medias/` | Upload, list, delete files | `medias` |
| 19 | **Trigger Links** | `/links/` | CRUD trigger links | `links` |
| 20 | **Businesses** | `/businesses/` | CRUD businesses | `businesses` |
| 21 | **Companies** | `/companies/` | Get company details (Agency) | `companies` |
| 22 | **Custom Objects** | `/objects/` | Schema CRUD, record CRUD | `objects` |
| 23 | **Associations** | `/associations/` | CRUD associations and relations | `associations` |
| 24 | **Proposals/Docs** | `/proposals/` | Documents, contracts, templates | `documents_contracts` |
| 25 | **Snapshots** | `/snapshots/` | List, status, share links (Agency) | `snapshots` |
| 26 | **SaaS** | `/saas/` | Subscription mgmt, plans, bulk ops (Agency $497) | `saas` |
| 27 | **Courses** | `/courses/` | Import courses/memberships | `courses` |
| 28 | **Voice AI** | `/voice-ai/` | Call logs, agent CRUD, actions, goals | `voice-ai` |
| 29 | **Phone System** | `/phone-system/` | Phone numbers, number pools | `phonenumbers` |
| 30 | **Custom Menus** | `/custom-menus/` | CRUD custom menu links (Agency) | `custom-menu-link` |
| 31 | **OAuth** | `/oauth/` | Token exchange, installed locations | `oauth` |
| 32 | **Marketplace** | `/marketplace/` | Installations, billing, charges | `marketplace` |
| 33 | **Conversation AI** | `/conversation-ai/` | AI chatbot configuration | — |
| 34 | **Knowledge Base** | `/knowledge-base/` | Knowledge base for AI features | — |
| 35 | **AI Agent Studio** | `/agent-studio/` | Custom AI agent CRUD | — |
| 36 | **Brand Boards** | `/brand-boards/` | Brand board management | — |
| 37 | **Store** | `/store/` | E-commerce store management | — |
| 38 | **LC Email** | `/lc-email/` | Email infrastructure (ISV) | — |
| 39 | **Custom Fields** | `/locations/:id/customFields/` | Custom field CRUD | `locations/customFields` |

## Reference Docs (load on demand)

For detailed endpoint paths, parameters, and examples for each group:

- `references/contacts.md` — Contact CRUD, search, tags, notes, tasks, bulk operations
- `references/conversations.md` — Messaging across all channels, recordings, transcriptions
- `references/calendars.md` — Calendar CRUD, free slots, appointments, groups, resources
- `references/opportunities.md` — Pipeline management, stages, status updates
- `references/invoices-payments.md` — Invoices, payments, orders, subscriptions, products
- `references/locations-users.md` — Location settings, custom fields/values, users, tags
- `references/social-media.md` — Social planner posts, accounts, OAuth connections
- `references/forms-surveys-funnels.md` — Forms, surveys, funnels, trigger links
- `references/advanced.md` — Custom objects, associations, snapshots, SaaS, Voice AI, blogs, courses
- `references/troubleshooting.md` — Common errors, rate limits, token rotation, debugging

## Important Notes

- **Private Integrations are required** — the old Settings → API Keys method is deprecated/EOL
- **Token rotation**: Tokens don't auto-expire but GHL recommends 90-day rotation. Unused tokens auto-expire after 90 days inactivity
  - **"Rotate and expire later"** — new token generated, old token stays active for 7-day grace period
  - **"Rotate and expire now"** — old token invalidated immediately (use for compromised credentials)
  - You can edit scopes without regenerating the token
- **OAuth tokens** (marketplace apps only): Access tokens expire in 24 hours (86,399s); refresh tokens last up to 1 year
- Agency tokens can access sub-account data by passing `locationId` parameter
- **Rate limits are per-resource** — each sub-account independently gets 100/10s burst + 200K/day. SaaS endpoints: 10 req/sec global
- All list endpoints default to 20 records, max 100 per page via `limit` param
- Use cursor pagination with `startAfter` / `startAfterId` for large datasets
- Monitor rate limits via response headers: `X-RateLimit-Limit-Daily`, `X-RateLimit-Daily-Remaining`, `X-RateLimit-Max`, `X-RateLimit-Remaining`, `X-RateLimit-Interval-Milliseconds`
- **$497 Agency Pro plan** required for: SaaS Configurator, Snapshots, full agency management APIs

## Webhook Events

50+ webhook event types for real-time notifications. Key events: `ContactCreate`, `ContactDelete`, `ContactTagUpdate`, `InboundMessage`, `OutboundMessage`, `OpportunityCreate`, `OpportunityStageUpdate`, `OpportunityStatusUpdate`, appointment events, payment events, form submission events. Webhooks continue firing even if access token expires. Config is per marketplace app.
Docs: https://marketplace.gohighlevel.com/docs/webhook/WebhookIntegrationGuide

## Official SDKs & Developer Resources

- **Node.js**: `@gohighlevel/api-client` (npm) — supports `privateIntegrationToken` config, auto 401 retry
- **Python**: `gohighlevel-api-client` (PyPI) — session storage, auto token refresh, webhook middleware
- **PHP SDK** also available
- All SDKs use `apiVersion: '2021-07-28'`
- **OpenAPI Specs**: https://github.com/GoHighLevel/highlevel-api-docs
- **API Docs**: https://marketplace.gohighlevel.com/docs/
- **Developer Slack**: https://developers.gohighlevel.com/join-dev-community

---

### Built by Ty Shane

[🌐 LaunchMyOpenClaw.com](https://launchmyopenclaw.com) • [🌐 MyFBLeads.com](https://myfbleads.com)
[▶️ YouTube @10xcoldleads](https://youtube.com/@10xcoldleads) • [📘 Facebook](https://facebook.com/ty.shane.howell.2025) • [💼 LinkedIn](https://linkedin.com/in/ty-shane/)
📧 ty@10xcoldleads.com

**No GoHighLevel account yet?** → [Start the free 5-Day AI Employee Challenge](https://gohighlevel.com/5-day-challenge?fp_ref=369ai)

## [Additional Markdown]

### references/advanced.md

# Advanced API Reference

## Custom Objects — `/objects/`
| Method | Path | Description |
|--------|------|-------------|
| GET | `/objects/` | List object schemas |
| GET | `/objects/{key}` | Get schema by key |
| PUT | `/objects/{key}` | Update schema |
| GET | `/objects/{schemaKey}/records?locationId={id}` | List records |
| POST | `/objects/{schemaKey}/records` | Create record |
| GET | `/objects/{schemaKey}/records/{id}` | Get record |
| PUT | `/objects/{schemaKey}/records/{id}` | Update record |
| DELETE | `/objects/{schemaKey}/records/{id}` | Delete record |

**Scopes**: `objects/schema.*`, `objects/record.*`

## Associations — `/associations/`
| Method | Path | Description |
|--------|------|-------------|
| GET | `/associations/?locationId={id}` | List associations |
| POST | `/associations/` | Create association |
| GET | `/associations/{associationId}` | Get association |
| PUT | `/associations/{associationId}` | Update association |
| DELETE | `/associations/{associationId}` | Delete association |
| GET | `/associations/key/{key_name}` | Get by key name |
| POST | `/associations/relations/` | Create relation |
| GET | `/associations/relations/{objectKey}` | Get relations |

**Scopes**: `associations.*`, `associations/relation.*`

## Proposals/Documents — `/proposals/`
| Method | Path | Description |
|--------|------|-------------|
| GET | `/proposals/document?locationId={id}` | List documents |
| POST | `/proposals/document/send` | Send document |
| GET | `/proposals/templates?locationId={id}` | List templates |
| POST | `/proposals/templates/send` | Send template |

**Scopes**: `documents_contracts/list.readonly`, `documents_contracts/sendlink.write`, `documents_contracts_templates/list.readonly`, `documents_contracts_templates/sendlink.write`

## Snapshots — `/snapshots/` (Agency Only)
| Method | Path | Description |
|--------|------|-------------|
| GET | `/snapshots/` | List snapshots |
| GET | `/snapshots/snapshot-status/{snapshotId}` | Snapshot status |
| POST | `/snapshots/share/link` | Create share link |

**Scopes**: `snapshots.readonly`, `snapshots.write`

## SaaS — `/saas/` (Agency $497 Plan)
| Method | Path | Description |
|--------|------|-------------|
| PUT | `/update-saas-subscription/{locationId}` | Update subscription |
| POST | `/enable-saas/{locationId}` | Enable SaaS |
| POST | `/bulk-disable-saas/{companyId}` | Bulk disable |
| POST | `/saas/bulk-enable` | Bulk enable |
| GET | `/saas/agency/plans` | List agency plans |
| GET | `/saas/location/{locationId}/subscription` | Location subscription |

**Rate Limit**: 10 req/sec (global). **Scopes**: `saas/location.*`, `saas/company.write`

## Voice AI — `/voice-ai/`
| Method | Path | Description |
|--------|------|-------------|
| GET | `/voice-ai/dashboard/call-logs` | Call logs |
| GET/POST/PATCH/DELETE | `/voice-ai/agents/...` | Agent CRUD |
| GET/POST/PUT/DELETE | `/voice-ai/actions/...` | Actions CRUD |
| GET/POST/PUT/DELETE | `/voice-ai/goals/...` | Goals CRUD |

**Scopes**: `voice-ai-dashboard.readonly`, `voice-ai-agents.*`, `voice-ai-agent-goals.*`

## Blogs — `/blogs/`
| Method | Path | Description |
|--------|------|-------------|
| POST | `/blogs/posts/{postId}` | Create blog post |
| PUT | `/blogs/posts/{postId}` | Update blog post |
| GET | `/blogs/posts/url-slug-exists` | Check slug availability |
| GET | `/blogs/categories?locationId={id}` | List categories |
| GET | `/blogs/authors?locationId={id}` | List authors |

**Scopes**: `blogs/post.write`, `blogs/post-update.write`, `blogs/check-slug.readonly`, `blogs/category.readonly`, `blogs/author.readonly`

## Courses — `/courses/`
| Method | Path | Description |
|--------|------|-------------|
| POST | `/courses/courses-exporter/public/import` | Import course |

**Scopes**: `courses.write` — Note: Currently limited to import only

## Businesses — `/businesses/`
| Method | Path | Description |
|--------|------|-------------|
| GET | `/businesses/?locationId={id}` | List businesses |
| GET/POST/PUT/DELETE | `/businesses/{businessId}` | Business CRUD |

**Scopes**: `businesses.readonly`, `businesses.write`

## Marketplace — `/marketplace/`
| Method | Path | Description |
|--------|------|-------------|
| GET | `/marketplace/app/{appId}/installations` | List installations |
| DELETE | `/marketplace/app/{appId}/installations` | Delete installation |
| GET/POST/DELETE | `/marketplace/billing/charges/...` | Billing CRUD |

**Scopes**: `marketplace-installer-details.readonly`, `charges.*`

## Other Groups (Newer/Limited Documentation)
- **Email** (`/emails/`) — Template CRUD, scheduled emails
- **Media** (`/medias/`) — File upload/list/delete
- **Custom Menus** (`/custom-menus/`) — Agency menu link CRUD
- **Phone System** (`/phone-system/`) — Phone numbers, number pools
- **Conversation AI** (`/conversation-ai/`) — Chatbot config
- **Knowledge Base** (`/knowledge-base/`) — AI knowledge base
- **AI Agent Studio** (`/agent-studio/`) — Custom AI agents
- **Brand Boards** (`/brand-boards/`) — Brand management
- **Store** (`/store/`) — E-commerce store
- **LC Email** (`/lc-email/`) — Email ISV infrastructure

### references/calendars.md

# Calendars & Appointments API Reference

Base: `https://services.leadconnectorhq.com/calendars/`

## Endpoints

| Method | Path | Description |
|--------|------|-------------|
| GET | `/calendars/?locationId={id}` | List calendars |
| POST | `/calendars/` | Create calendar |
| GET | `/calendars/{calendarId}` | Get calendar |
| PUT | `/calendars/{calendarId}` | Update calendar |
| DELETE | `/calendars/{calendarId}` | Delete calendar |
| GET | `/calendars/{calendarId}/free-slots?startDate={}&endDate={}` | Get free slots |
| GET | `/calendars/blocked-slots?locationId={id}` | Get blocked slots |
| GET | `/calendars/events?locationId={id}` | List appointments |
| POST | `/calendars/events` | Create appointment |
| GET | `/calendars/events/{eventId}` | Get appointment |
| PUT | `/calendars/events/{eventId}` | Update appointment |
| DELETE | `/calendars/events/{eventId}` | Delete appointment |
| GET | `/calendars/groups?locationId={id}` | List calendar groups |
| POST | `/calendars/groups` | Create group |
| GET | `/calendars/resources?locationId={id}` | List resources |
| POST | `/calendars/resources` | Create resource |

## Free Slots Parameters
- `startDate` — YYYY-MM-DD (required)
- `endDate` — YYYY-MM-DD (required)
- `timezone` — e.g., "America/New_York" (optional, defaults to location TZ)

## Create Appointment Body
```json
{
  "calendarId": "calendar_id",
  "locationId": "location_id",
  "contactId": "contact_id",
  "startTime": "2026-03-15T10:00:00-05:00",
  "endTime": "2026-03-15T11:00:00-05:00",
  "title": "Strategy Call",
  "appointmentStatus": "confirmed",
  "assignedUserId": "user_id"
}
```

## Scopes Required
`calendars.readonly`, `calendars.write`, `calendars/events.readonly`, `calendars/events.write`, `calendars/groups.readonly`, `calendars/groups.write`, `calendars/resources.readonly`, `calendars/resources.write`

### references/contacts.md

# Contacts API Reference

Base: `https://services.leadconnectorhq.com/contacts/`

## Endpoints

| Method | Path | Description |
|--------|------|-------------|
| GET | `/contacts/?locationId={id}&query={q}&limit={n}` | Search contacts |
| GET | `/contacts/{contactId}` | Get contact by ID |
| POST | `/contacts/` | Create contact (requires `locationId` in body) |
| PUT | `/contacts/{contactId}` | Update contact fields |
| DELETE | `/contacts/{contactId}` | Delete contact |
| POST | `/contacts/upsert` | Create or update by email/phone match |
| GET | `/contacts/business/{businessId}` | Get contacts by business |
| POST | `/contacts/{contactId}/tags` | Add tags (`{"tags": ["tag1","tag2"]}`) |
| DELETE | `/contacts/{contactId}/tags` | Remove tags |
| GET | `/contacts/{contactId}/notes` | List notes |
| POST | `/contacts/{contactId}/notes` | Create note (`{"body": "..."}`) |
| PUT | `/contacts/{contactId}/notes/{noteId}` | Update note |
| DELETE | `/contacts/{contactId}/notes/{noteId}` | Delete note |
| GET | `/contacts/{contactId}/tasks` | List tasks |
| POST | `/contacts/{contactId}/tasks` | Create task |
| PUT | `/contacts/{contactId}/tasks/{taskId}` | Update task |
| DELETE | `/contacts/{contactId}/tasks/{taskId}` | Delete task |
| GET | `/contacts/{contactId}/appointments` | Get appointments |
| POST | `/contacts/{contactId}/campaigns/{campaignId}` | Add to campaign |
| DELETE | `/contacts/{contactId}/campaigns/{campaignId}` | Remove from campaign |
| POST | `/contacts/{contactId}/workflow/{workflowId}` | Add to workflow |
| DELETE | `/contacts/{contactId}/workflow/{workflowId}` | Remove from workflow |

## Create/Update Contact Fields

```json
{
  "locationId": "required",
  "firstName": "John",
  "lastName": "Doe",
  "email": "john@example.com",
  "phone": "+15551234567",
  "companyName": "Acme Inc",
  "address1": "123 Main St",
  "city": "Austin",
  "state": "TX",
  "postalCode": "73301",
  "country": "US",
  "source": "API",
  "tags": ["customer", "vip"],
  "customFields": [{"id": "field_id", "value": "field_value"}]
}
```

## Search Parameters
- `query` — Search by name, email, phone, company
- `limit` — 1-100, default 20
- `startAfter` / `startAfterId` — Cursor pagination
- `sortBy` — Field to sort by
- `sortOrder` — `asc` or `desc`

## Scopes Required
`contacts.readonly`, `contacts.write`

### references/conversations.md

# Conversations & Messaging API Reference

Base: `https://services.leadconnectorhq.com/conversations/`

## Endpoints

| Method | Path | Description |
|--------|------|-------------|
| GET | `/conversations/search?locationId={id}&limit={n}` | Search conversations |
| GET | `/conversations/{conversationId}` | Get conversation |
| POST | `/conversations/` | Create conversation |
| PUT | `/conversations/{conversationId}` | Update conversation |
| DELETE | `/conversations/{conversationId}` | Delete conversation |
| POST | `/conversations/messages` | Send message |
| POST | `/conversations/messages/inbound` | Add inbound message |
| POST | `/conversations/messages/upload` | Upload attachment |
| PUT | `/conversations/messages/{messageId}/status` | Update message status |
| DELETE | `/conversations/messages/{messageId}/schedule` | Cancel scheduled message |
| GET | `/conversations/messages/{messageId}/recording` | Get call recording |
| GET | `/conversations/messages/{messageId}/transcription` | Get call transcription |

## Send Message Body

```json
{
  "type": "SMS",
  "contactId": "contact_id",
  "message": "Hello from Claude!"
}
```

**Supported message types**: `SMS`, `Email`, `WhatsApp`, `FB` (Facebook Messenger), `IG` (Instagram DM), `Live_Chat`, `Custom`

For Email type, include:
```json
{
  "type": "Email",
  "contactId": "contact_id",
  "subject": "Email Subject",
  "message": "<p>HTML email body</p>",
  "emailFrom": "sender@domain.com"
}
```

## Scopes Required
`conversations.readonly`, `conversations.write`, `conversations/message.readonly`, `conversations/message.write`

### references/forms-surveys-funnels.md

# Forms, Surveys & Funnels API Reference

## Forms — `/forms/`
| Method | Path | Description |
|--------|------|-------------|
| GET | `/forms/?locationId={id}` | List forms |
| GET | `/forms/submissions?locationId={id}&formId={id}` | Get submissions |
| POST | `/forms/upload-custom-files` | Upload custom files |

**Scopes**: `forms.readonly`, `forms.write`

## Surveys — `/surveys/`
| Method | Path | Description |
|--------|------|-------------|
| GET | `/surveys/?locationId={id}` | List surveys |
| GET | `/surveys/submissions?locationId={id}&surveyId={id}` | Get submissions |

**Scopes**: `surveys.readonly`

## Funnels — `/funnels/`
| Method | Path | Description |
|--------|------|-------------|
| GET | `/funnels/funnel/list?locationId={id}` | List funnels |
| GET | `/funnels/page?locationId={id}&funnelId={id}` | Get funnel pages |
| GET | `/funnels/page/count?locationId={id}&funnelId={id}` | Page count |
| GET | `/funnels/lookup/redirect/list?locationId={id}` | List redirects |
| POST | `/funnels/lookup/redirect` | Create redirect |
| PATCH | `/funnels/lookup/redirect/{id}` | Update redirect |
| DELETE | `/funnels/lookup/redirect/{id}` | Delete redirect |

**Scopes**: `funnels/funnel.readonly`, `funnels/page.readonly`, `funnels/redirect.*`

## Trigger Links — `/links/`
| Method | Path | Description |
|--------|------|-------------|
| GET | `/links/?locationId={id}` | List trigger links |
| POST | `/links/` | Create link |
| PUT | `/links/{linkId}` | Update link |
| DELETE | `/links/{linkId}` | Delete link |

**Scopes**: `links.readonly`, `links.write`

### references/invoices-payments.md

# Invoices, Payments & Products API Reference

## Invoices — `/invoices/`

| Method | Path | Description |
|--------|------|-------------|
| GET | `/invoices/?locationId={id}&limit={n}` | List invoices |
| GET | `/invoices/{invoiceId}` | Get invoice |
| POST | `/invoices/` | Create invoice |
| PUT | `/invoices/{invoiceId}` | Update invoice |
| DELETE | `/invoices/{invoiceId}` | Delete invoice |
| POST | `/invoices/{invoiceId}/send` | Send invoice |
| POST | `/invoices/{invoiceId}/void` | Void invoice |
| POST | `/invoices/{invoiceId}/record-payment` | Record payment |
| POST | `/invoices/text2pay` | Send Text2Pay link |
| GET | `/invoices/generate-invoice-number?locationId={id}` | Generate invoice number |
| GET/POST/PUT/DELETE | `/invoices/schedule/...` | Schedule CRUD |
| GET/POST/PUT/DELETE | `/invoices/template/...` | Template CRUD |
| GET/POST/PUT/DELETE | `/invoices/estimate/...` | Estimate CRUD |

**Scopes**: `invoices.readonly`, `invoices.write`, `invoices/schedule.*`, `invoices/template.*`, `invoices/estimate.*`

## Payments — `/payments/`

| Method | Path | Description |
|--------|------|-------------|
| GET | `/payments/orders/?locationId={id}` | List orders |
| GET | `/payments/orders/{orderId}` | Get order |
| GET/POST | `/payments/orders/{orderId}/fulfillments` | Order fulfillments |
| GET | `/payments/transactions/?locationId={id}` | List transactions |
| GET | `/payments/transactions/{transactionId}` | Get transaction |
| GET | `/payments/subscriptions/?locationId={id}` | List subscriptions |
| GET | `/payments/subscriptions/{subscriptionId}` | Get subscription |
| GET/POST/PUT/DELETE | `/payments/coupon/...` | Coupon management |
| GET/POST | `/payments/integrations/provider/whitelabel` | Integration providers |
| GET/POST/PUT/DELETE | `/payments/custom-provider/...` | Custom payment providers |

**Scopes**: `payments/orders.*`, `payments/transactions.readonly`, `payments/subscriptions.readonly`, `payments/coupons.*`, `payments/custom-provider.*`

## Products — `/products/`

| Method | Path | Description |
|--------|------|-------------|
| GET | `/products/?locationId={id}&limit={n}` | List products |
| GET | `/products/{productId}` | Get product |
| POST | `/products/` | Create product |
| PUT | `/products/{productId}` | Update product |
| DELETE | `/products/{productId}` | Delete product |
| POST | `/products/bulk-update` | Bulk update |
| GET/POST/PUT/DELETE | `/products/{id}/price/...` | Price CRUD |
| GET/POST/PUT/DELETE | `/products/collections/...` | Collection CRUD |
| GET/POST/PUT/DELETE | `/products/reviews/...` | Review CRUD |
| GET | `/products/store/{storeId}/stats` | Store statistics |

**Scopes**: `products.readonly`, `products.write`, `products/prices.*`, `products/collection.*`

### references/locations-users.md

# Locations & Users API Reference

## Locations — `/locations/`

| Method | Path | Description |
|--------|------|-------------|
| GET | `/locations/{locationId}` | Get location details |
| PUT | `/locations/{locationId}` | Update location |
| GET | `/locations/search?companyId={id}` | Search locations (Agency) |
| POST | `/locations/` | Create sub-account (Agency) |
| DELETE | `/locations/{locationId}` | Delete sub-account (Agency) |
| GET | `/locations/timeZones` | List all time zones |

### Custom Fields CRUD
| Method | Path | Description |
|--------|------|-------------|
| GET | `/locations/{id}/customFields` | List custom fields |
| POST | `/locations/{id}/customFields` | Create custom field |
| PUT | `/locations/{id}/customFields/{fieldId}` | Update custom field |
| DELETE | `/locations/{id}/customFields/{fieldId}` | Delete custom field |

### Custom Values CRUD
| Method | Path | Description |
|--------|------|-------------|
| GET | `/locations/{id}/customValues` | List custom values |
| POST | `/locations/{id}/customValues` | Create custom value |
| PUT | `/locations/{id}/customValues/{valueId}` | Update custom value |
| DELETE | `/locations/{id}/customValues/{valueId}` | Delete custom value |

### Tags CRUD
| Method | Path | Description |
|--------|------|-------------|
| GET | `/locations/{id}/tags` | List tags |
| POST | `/locations/{id}/tags` | Create tag |
| PUT | `/locations/{id}/tags/{tagId}` | Update tag |
| DELETE | `/locations/{id}/tags/{tagId}` | Delete tag |

| GET | `/locations/{id}/templates` | List templates |
| GET | `/locations/{id}/tasks/search` | Search location tasks |

**Scopes**: `locations.readonly`, `locations.write` (Agency), `locations/customValues.*`, `locations/customFields.*`, `locations/tags.*`, `locations/templates.readonly`, `locations/tasks.readonly`

## Users — `/users/`

| Method | Path | Description |
|--------|------|-------------|
| GET | `/users/?locationId={id}` | List users |
| GET | `/users/{userId}` | Get user |
| POST | `/users/` | Create user |
| PUT | `/users/{userId}` | Update user |
| DELETE | `/users/{userId}` | Delete user |

**Filters**: companyId, email, status
**Note**: Agency users cannot be created via API

**Scopes**: `users.readonly`, `users.write`

### references/opportunities.md

# Opportunities & Pipelines API Reference

Base: `https://services.leadconnectorhq.com/opportunities/`

## Endpoints

| Method | Path | Description |
|--------|------|-------------|
| GET | `/opportunities/search?locationId={id}` | Search opportunities |
| GET | `/opportunities/{opportunityId}` | Get opportunity |
| POST | `/opportunities/` | Create opportunity |
| PUT | `/opportunities/{opportunityId}` | Update opportunity |
| DELETE | `/opportunities/{opportunityId}` | Delete opportunity |
| PUT | `/opportunities/{opportunityId}/status` | Update status (won/lost/open/abandoned) |
| GET | `/opportunities/pipelines?locationId={id}` | List pipelines + stages |
| POST | `/opportunities/{opportunityId}/followers` | Add follower |
| DELETE | `/opportunities/{opportunityId}/followers` | Remove follower |

## Create Opportunity Body
```json
{
  "locationId": "location_id",
  "pipelineId": "pipeline_id",
  "pipelineStageId": "stage_id",
  "contactId": "contact_id",
  "name": "Deal Name",
  "monetaryValue": 5000,
  "status": "open",
  "source": "API",
  "assignedTo": "user_id"
}
```

## Search Parameters
- `pipelineId` — Filter by pipeline
- `pipelineStageId` — Filter by stage
- `contactId` — Filter by contact
- `status` — `open`, `won`, `lost`, `abandoned`
- `assignedTo` — Filter by user
- `q` — Text search
- `limit` — 1-100, default 20

## Scopes Required
`opportunities.readonly`, `opportunities.write`

### references/social-media.md

# Social Media Planner API Reference

Base: `https://services.leadconnectorhq.com/social-media-posting/`

## Endpoints

| Method | Path | Description |
|--------|------|-------------|
| GET | `/social-media-posting/{locationId}/accounts` | List connected accounts |
| POST | `/social-media-posting/{locationId}/posts/list` | List posts (POST with filters) |
| POST | `/social-media-posting/{locationId}/posts` | Create post |
| PUT | `/social-media-posting/{locationId}/posts/{postId}` | Update post |
| DELETE | `/social-media-posting/{locationId}/posts/{postId}` | Delete post |
| POST | `/social-media-posting/{locationId}/csv` | Import CSV |
| GET | `/social-media-posting/{locationId}/categories` | List categories |
| GET | `/social-media-posting/{locationId}/tags` | List tags |
| GET | `/social-media-posting/{locationId}/stats` | Get statistics |

### OAuth Connections
| Platform | GET Endpoint |
|----------|-------------|
| Facebook | `/social-media-posting/oauth/facebook/start?locationId={id}` |
| Google | `/social-media-posting/oauth/google/start?locationId={id}` |
| Instagram | `/social-media-posting/oauth/instagram/start?locationId={id}` |
| LinkedIn | `/social-media-posting/oauth/linkedin/start?locationId={id}` |
| TikTok | `/social-media-posting/oauth/tiktok/start?locationId={id}` |
| Twitter | `/social-media-posting/oauth/twitter/start?locationId={id}` |

## Create Post Body
```json
{
  "accountIds": ["social_account_id"],
  "post": "Check out our latest offer! 🎉",
  "mediaUrls": ["https://example.com/image.jpg"],
  "scheduleDate": "2026-03-15T14:00:00Z",
  "status": "scheduled",
  "type": "post"
}
```

**Scopes**: `socialplanner/post.*`, `socialplanner/account.*`, `socialplanner/csv.*`, `socialplanner/category.readonly`, `socialplanner/oauth.*`, `socialplanner/tag.readonly`, `socialplanner/statistics.readonly`

### references/troubleshooting.md

# Troubleshooting Reference

## Common Errors

| HTTP Code | Cause | Fix |
|-----------|-------|-----|
| 401 | Invalid/expired token | Regenerate token via Settings → Private Integrations |
| 401 | Missing Version header | Add `Version: 2021-07-28` to all requests |
| 403 | Missing scope | Edit integration → enable required scopes → rotate token |
| 404 | Invalid endpoint or ID | Verify path and resource IDs |
| 422 | Validation error | Check required fields (locationId, etc.) |
| 429 | Rate limited | Wait and retry with exponential backoff |
| 500+ | GHL server error | Retry after 2-5 seconds |

## Environment Variable Checklist
```bash
# Both must be set:
echo $HIGHLEVEL_TOKEN      # Should show your private integration token
echo $HIGHLEVEL_LOCATION_ID # Should show your location ID

# Test GET — Retrieve location:
curl -s --request GET \
  --url "https://services.leadconnectorhq.com/locations/$HIGHLEVEL_LOCATION_ID" \
  --header "Accept: application/json" \
  --header "Authorization: Bearer $HIGHLEVEL_TOKEN" \
  --header "Version: 2021-07-28" | head -c 200

# Test POST — Create a contact:
curl --request POST \
  --url https://services.leadconnectorhq.com/contacts/ \
  --header "Authorization: Bearer $HIGHLEVEL_TOKEN" \
  --header "Content-Type: application/json" \
  --header "Version: 2021-07-28" \
  --data '{"firstName":"Test","lastName":"User","email":"test@example.com","locationId":"'$HIGHLEVEL_LOCATION_ID'"}'
```

## OAuth Token Lifecycle (Marketplace Apps Only)
- Access tokens expire in **24 hours** (86,399 seconds)
- Refresh tokens last up to **1 year**
- Private Integration tokens do NOT expire (but 90-day rotation recommended)
- `/oauth/token` is the ONLY endpoint that does NOT require the `Version` header

## Rate Limits

**Burst**: 100 requests per 10 seconds per app per resource
**Daily**: 200,000 requests per day per app per resource
**SaaS endpoints**: 10 requests per second (global)

Rate limits are **per-resource** — if an app is installed on Sub-account A and Sub-account B, each sub-account independently gets its own 100/10s and 200K/day allocation.

**Monitor via response headers**:
- `X-RateLimit-Limit-Daily` — Daily limit
- `X-RateLimit-Daily-Remaining` — Remaining daily
- `X-RateLimit-Max` — Burst max
- `X-RateLimit-Remaining` — Remaining burst
- `X-RateLimit-Interval-Milliseconds` — Reset interval

## Token Rotation

Tokens don't auto-expire, but GHL recommends rotating every 90 days. Unused tokens expire after 90 days inactivity.

**To rotate**: Settings → Private Integrations → click integration → Rotate Token

Two methods:
- **"Rotate and expire later"** — generates new token, old stays active for **7-day grace period**. You can cancel rotation or force immediate expiry during this window
- **"Rotate and expire now"** — immediately invalidates old token (use for compromised credentials)

You can edit name, description, and scopes **without generating a new token**. Permission to manage Private Integrations can be restricted per user at Settings → Team → Edit user → Roles & Permissions.

## Pagination

**Default**: 20 records per request, max 100 via `limit` parameter
**Cursor-based**: Use `startAfter` / `startAfterId` from previous response

```python
# Paginate through all contacts
all_contacts = []
start_after = None
while True:
    params = f"locationId={LOC_ID}&limit=100"
    if start_after:
        params += f"&startAfterId={start_after}"
    result = _get(f"/contacts/?{params}")
    contacts = result.get("contacts", [])
    all_contacts.extend(contacts)
    if len(contacts) < 100:
        break
    start_after = contacts[-1]["id"]
```

## Webhook Debugging

50+ event types available. Webhooks fire regardless of token expiry.
Webhook config is per marketplace app, not per private integration.

**Key webhook events:**
- Contact: `ContactCreate`, `ContactDelete`, `ContactDndUpdate`, `ContactTagUpdate`
- Conversation: `InboundMessage`, `OutboundMessage`, `ConversationUnreadUpdate`
- Opportunity: `OpportunityCreate`, `OpportunityStageUpdate`, `OpportunityStatusUpdate`, `OpportunityDelete`
- Appointment: `AppointmentCreate`, `AppointmentUpdate`, `AppointmentDelete`
- Payment: `InvoiceSent`, `InvoicePaid`, `PaymentReceived`
- Forms: `FormSubmission`, `SurveySubmission`
- Location: `LocationCreate`, `LocationUpdate`

Docs: https://marketplace.gohighlevel.com/docs/webhook/WebhookIntegrationGuide

## Official Resources
- **API Docs**: https://marketplace.gohighlevel.com/docs/
- **OpenAPI Specs**: https://github.com/GoHighLevel/highlevel-api-docs
- **Setup Video**: https://youtu.be/ssDO6tz6b1w
- **Developer Slack**: https://developers.gohighlevel.com/join-dev-community


## [Inlined Source Files]

### .clawhub/origin.json

```json
{
  "version": 1,
  "registry": "https://clawhub.ai",
  "slug": "highlevel",
  "installedVersion": "1.0.5",
  "installedAt": 1771132297778
}
```

### _meta.json

```json
{
  "owner": "10xcoldleads",
  "slug": "highlevel",
  "displayName": "GoHighLevel",
  "latest": {
    "version": "1.0.7",
    "publishedAt": 1771182887671,
    "commit": "https://github.com/openclaw/skills/commit/1b8cb348e260806f67d664d851fe6bff6303f118"
  },
  "history": [
    {
      "version": "1.0.5",
      "publishedAt": 1770747981497,
      "commit": "https://github.com/openclaw/skills/commit/7ecffb070c262600046d2e199a719aff55a08175"
    },
    {
      "version": "1.0.3",
      "publishedAt": 1770731774993,
      "commit": "https://github.com/openclaw/skills/commit/3cf4e38d540d53cec478f29c78d7db619b1b16fe"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1770610999282,
      "commit": "https://github.com/openclaw/skills/commit/15484e1bd44ba7d24dc948b301c67a03573e89cc"
    }
  ]
}
```

### scripts/ghl-api.py

```python
#!/usr/bin/env python3
"""GoHighLevel API v2 Helper — supports all 39 endpoint groups.
Usage: python3 ghl-api.py <command> [args...]

Environment:
  HIGHLEVEL_TOKEN       — Private Integration Bearer token (required)
  HIGHLEVEL_LOCATION_ID — Sub-account Location ID (required)

Base URL: https://services.leadconnectorhq.com
All requests include: Authorization: Bearer <token>, Version: 2021-07-28
"""

import json, os, re, sys, time, urllib.request, urllib.error, urllib.parse

BASE = "https://services.leadconnectorhq.com"
VERSION = "2021-07-28"
MAX_RETRIES = 3

# ──────────────────────────────────────────────
# Credentials & Validation
# ──────────────────────────────────────────────

# Strict pattern for GHL IDs (alphanumeric, no path traversal)
_SAFE_ID = re.compile(r"^[a-zA-Z0-9_-]{1,128}$")


def _validate_id(value, name="ID"):
    """Validate that a value is a safe GHL identifier (alphanumeric, hyphens, underscores).
    Prevents path traversal and injection via URL path segments."""
    if not value or not _SAFE_ID.match(str(value)):
        raise ValueError(
            f"Invalid {name}: must be 1-128 alphanumeric/hyphen/underscore characters. Got: {repr(value)}"
        )
    return str(value)


def _load_creds():
    """Load credentials from environment variables."""
    return (
        os.environ.get("HIGHLEVEL_TOKEN", "").strip(),
        os.environ.get("HIGHLEVEL_LOCATION_ID", "").strip(),
    )


TOKEN, LOC_ID = _load_creds()


# ──────────────────────────────────────────────
# HTTP Client (native urllib.request)
# ──────────────────────────────────────────────

def _headers():
    return {
        "Authorization": f"Bearer {TOKEN}",
        "Version": VERSION,
        "Content-Type": "application/json",
        "Accept": "application/json",
        "User-Agent": "OpenClaw-GHL-Skill/1.1.0 (stdlib-only)",
    }


def _request(method, path, body=None, retries=MAX_RETRIES):
    """Make API request using native urllib with retry logic for 429/5xx errors."""
    url = f"{BASE}{path}" if path.startswith("/") else f"{BASE}/{path}"
    data = json.dumps(body).encode() if body else None

    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, data=data, headers=_headers(), method=method)
            with urllib.request.urlopen(req, timeout=30) as resp:
                raw = resp.read().decode()
                return json.loads(raw) if raw else {"status": resp.status}
        except urllib.error.HTTPError as e:
            err_body = ""
            try:
                err_body = e.read().decode() if e.fp else ""
            except Exception:
                pass

            # Retry on rate-limit (429) with exponential backoff
            if e.code == 429 and attempt < retries - 1:
                retry_after = e.headers.get("Retry-After")
                wait = int(retry_after) if retry_after and retry_after.isdigit() else 2 ** (attempt + 1)
                print(f"Rate limited (429). Retrying in {wait}s...", file=sys.stderr)
                time.sleep(wait)
                continue

            # Retry on server errors (5xx)
            if e.code >= 500 and attempt < retries - 1:
                time.sleep(2 ** attempt)
                continue

            return {"error": e.code, "message": err_body}
        except urllib.error.URLError as e:
            if attempt < retries - 1:
                time.sleep(2)
                continue
            return {"error": "connection_failed", "message": str(e.reason)}
        except Exception as ex:
            return {"error": "unexpected", "message": str(ex)}

    return {"error": "max_retries_exceeded"}


def _get(path):
    return _request("GET", path)


def _post(path, body=None):
    return _request("POST", path, body)


def _put(path, body=None):
    return _request("PUT", path, body)


def _delete(path):
    return _request("DELETE", path)


def _get_paginated(endpoint_base, params=None, max_pages=50):
    """Automatically paginate through all results using cursor pagination.

    Args:
        endpoint_base: API endpoint path (e.g., "/contacts/")
        params: Dict of query parameters (locationId added automatically)
        max_pages: Safety limit (default 50 = 5000 records max)

    Returns:
        Dict with all results, total count, and pages fetched
    """
    all_items = []
    start_after = None
    start_after_id = None
    page = 1
    item_key = None

    base_params = {"locationId": LOC_ID, "limit": "100"}
    if params:
        base_params.update({k: str(v) for k, v in params.items()})

    while page <= max_pages:
        url_params = base_params.copy()
        if start_after and start_after_id:
            url_params["startAfter"] = start_after
            url_params["startAfterId"] = start_after_id

        query_string = urllib.parse.urlencode(url_params)
        path = f"{endpoint_base}?{query_string}"
        data = _get(path)

        if "error" in data:
            break

        # Detect item key from first response
        if item_key is None:
            for key in data:
                if key not in ("meta", "traceId") and isinstance(data[key], list):
                    item_key = key
                    break

        if item_key:
            items = data.get(item_key, [])
            all_items.extend(items)

        # Check for next page
        meta = data.get("meta", {})
        if not meta.get("nextPageUrl"):
            break

        start_after = meta.get("startAfter")
        start_after_id = meta.get("startAfterId")
        if not start_after or not start_after_id:
            break
        page += 1

    return {
        item_key or "items": all_items,
        "total": len(all_items),
        "pages": page,
        "endpoint": endpoint_base,
    }


def _out(data):
    print(json.dumps(data, indent=2))


# ──────────────────────────────────────────────
# Setup & Connection
# ──────────────────────────────────────────────

def test_connection():
    """Verify token and location ID are working using contacts endpoint."""
    if not TOKEN:
        return {"error": "HIGHLEVEL_TOKEN not set. Set the environment variable or run /highlevel-setup"}
    if not LOC_ID:
        return {"error": "HIGHLEVEL_LOCATION_ID not set. Set the environment variable or run /highlevel-setup"}

    result = _get(f"/contacts/?locationId={urllib.parse.quote(LOC_ID, safe='')}&limit=1")

    if "error" in result:
        error_code = result.get("error")
        if error_code == 403:
            return {
                "error": 403,
                "message": "Token needs scopes enabled in GHL",
                "fix": [
                    "1. Go to app.gohighlevel.com",
                    "2. Settings → Private Integrations",
                    "3. Find your 'Claude AI Assistant' integration",
                    "4. Click 'Edit Scopes'",
                    "5. ENABLE: contacts.readonly (and others needed)",
                    "6. Save - no need to regenerate token",
                ],
            }
        return result

    total = result.get("total", 0)
    return {
        "status": "connected",
        "locationId": LOC_ID,
        "totalContacts": total,
        "message": f"Successfully connected! Found {total} contacts.",
    }


# ──────────────────────────────────────────────
# Contacts
# ──────────────────────────────────────────────

def search_contacts(query="", limit=20, paginate=True):
    """Search contacts by name, email, phone, or company.

    Args:
        query: Search term
        limit: Max results per page (default 20, max 100) — only used if paginate=False
        paginate: If True (default), fetch ALL contacts across all pages
    """
    if not paginate:
        params = urllib.parse.urlencode({"locationId": LOC_ID, "query": query, "limit": limit})
        return _get(f"/contacts/?{params}")

    search_params = {"query": query} if query else {}
    return _get_paginated("/contacts/", search_params)


def list_all_contacts():
    """Get ALL contacts with automatic pagination."""
    return search_contacts(query="", limit=100, paginate=True)


def get_contact(contact_id):
    """Get full contact details by ID."""
    cid = _validate_id(contact_id, "contact_id")
    return _get(f"/contacts/{cid}")


def get_contacts_by_business(business_id):
    """Get all contacts for a business."""
    bid = _validate_id(business_id, "business_id")
    return _get(f"/contacts/business/{bid}")


def get_contact_appointments(contact_id):
    """Get all appointments for a contact."""
    cid = _validate_id(contact_id, "contact_id")
    return _get(f"/contacts/{cid}/appointments")


def create_contact(data):
    """Create a new contact. data = JSON with firstName, lastName, email, phone, etc."""
    if isinstance(data, str):
        data = json.loads(data)
    data["locationId"] = LOC_ID
    return _post("/contacts/", data)


def update_contact(contact_id, data):
    """Update contact fields. data = JSON with fields to update."""
    cid = _validate_id(contact_id, "contact_id")
    if isinstance(data, str):
        data = json.loads(data)
    return _put(f"/contacts/{cid}", data)


def delete_contact(contact_id):
    """Delete a contact by ID."""
    cid = _validate_id(contact_id, "contact_id")
    return _delete(f"/contacts/{cid}")


def upsert_contact(data):
    """Create or update contact by email/phone match."""
    if isinstance(data, str):
        data = json.loads(data)
    data["locationId"] = LOC_ID
    return _post("/contacts/upsert", data)


def add_contact_tags(contact_id, tags):
    """Add tags to a contact. tags = JSON array of tag strings."""
    cid = _validate_id(contact_id, "contact_id")
    if isinstance(tags, str):
        tags = json.loads(tags)
    return _post(f"/contacts/{cid}/tags", {"tags": tags})


def remove_contact_tags(contact_id, tags):
    """Remove tags from a contact."""
    cid = _validate_id(contact_id, "contact_id")
    if isinstance(tags, str):
        tags = json.loads(tags)
    return _delete(f"/contacts/{cid}/tags")


# ──────────────────────────────────────────────
# Contact Notes
# ──────────────────────────────────────────────

def list_contact_notes(contact_id):
    """List all notes for a contact."""
    cid = _validate_id(contact_id, "contact_id")
    return _get(f"/contacts/{cid}/notes")


def create_contact_note(contact_id, body):
    """Create a note for a contact.
    body: The note content as string or dict {"body": "...", "type": "NOTE"}
    """
    cid = _validate_id(contact_id, "contact_id")
    if isinstance(body, str):
        body = {"body": body}
    return _post(f"/contacts/{cid}/notes", body)


def update_contact_note(contact_id, note_id, body):
    """Update a note on a contact."""
    cid = _validate_id(contact_id, "contact_id")
    nid = _validate_id(note_id, "note_id")
    if isinstance(body, str):
        body = {"body": body}
    return _put(f"/contacts/{cid}/notes/{nid}", body)


def delete_contact_note(contact_id, note_id):
    """Delete a note from a contact."""
    cid = _validate_id(contact_id, "contact_id")
    nid = _validate_id(note_id, "note_id")
    return _delete(f"/contacts/{cid}/notes/{nid}")


# ──────────────────────────────────────────────
# Contact Tasks
# ──────────────────────────────────────────────

def list_contact_tasks(contact_id):
    """List all tasks for a contact."""
    cid = _validate_id(contact_id, "contact_id")
    return _get(f"/contacts/{cid}/tasks")


def create_contact_task(contact_id, data):
    """Create a task for a contact.
    data: dict with task details (title, dueDate, etc.)
    """
    cid = _validate_id(contact_id, "contact_id")
    if isinstance(data, str):
        data = json.loads(data)
    return _post(f"/contacts/{cid}/tasks", data)


def update_contact_task(contact_id, task_id, data):
    """Update a task on a contact."""
    cid = _validate_id(contact_id, "contact_id")
    tid = _validate_id(task_id, "task_id")
    if isinstance(data, str):
        data = json.loads(data)
    return _put(f"/contacts/{cid}/tasks/{tid}", data)


def delete_contact_task(contact_id, task_id):
    """Delete a task from a contact."""
    cid = _validate_id(contact_id, "contact_id")
    tid = _validate_id(task_id, "task_id")
    return _delete(f"/contacts/{cid}/tasks/{tid}")


# ──────────────────────────────────────────────
# Conversations & Messaging
# ──────────────────────────────────────────────

def list_conversations(limit=20):
    """List recent conversations."""
    params = urllib.parse.urlencode({"locationId": LOC_ID, "limit": limit})
    return _get(f"/conversations/search?{params}")


def get_conversation(conversation_id):
    """Get a specific conversation."""
    cid = _validate_id(conversation_id, "conversation_id")
    return _get(f"/conversations/{cid}")


def send_message(contact_id, message, msg_type="SMS"):
    """Send a message to a contact. msg_type: SMS, Email, WhatsApp, FB, IG, Live_Chat."""
    _validate_id(contact_id, "contact_id")
    body = {
        "type": msg_type,
        "contactId": contact_id,
        "message": message,
    }
    return _post("/conversations/messages", body)


def create_conversation(data):
    """Create a new conversation."""
    if isinstance(data, str):
        data = json.loads(data)
    return _post("/conversations/", data)


def update_conversation(conversation_id, data):
    """Update a conversation."""
    cid = _validate_id(conversation_id, "conversation_id")
    if isinstance(data, str):
        data = json.loads(data)
    return _put(f"/conversations/{cid}", data)


def delete_conversation(conversation_id):
    """Delete a conversation."""
    cid = _validate_id(conversation_id, "conversation_id")
    return _delete(f"/conversations/{cid}")


def add_inbound_message(data):
    """Add an inbound message to a conversation."""
    if isinstance(data, str):
        data = json.loads(data)
    return _post("/conversations/messages/inbound", data)


def upload_conversation_attachment(conversation_id, file_url):
    """Upload an attachment to a conversation."""
    cid = _validate_id(conversation_id, "conversation_id")
    return _post(f"/conversations/messages/upload", {
        "conversationId": cid,
        "url": file_url
    })


def get_message_recording(message_id):
    """Get call recording for a message."""
    mid = _validate_id(message_id, "message_id")
    return _get(f"/conversations/messages/{mid}/recording")


def get_message_transcription(message_id):
    """Get call transcription for a message."""
    mid = _validate_id(message_id, "message_id")
    return _get(f"/conversations/messages/{mid}/transcription")


# ──────────────────────────────────────────────
# Calendars & Appointments
# ──────────────────────────────────────────────

def list_calendars():
    """List all calendars for this location."""
    params = urllib.parse.urlencode({"locationId": LOC_ID})
    return _get(f"/calendars/?{params}")


def get_free_slots(calendar_id, start_date, end_date):
    """Get available booking slots. Dates in YYYY-MM-DD format."""
    cal_id = _validate_id(calendar_id, "calendar_id")
    params = urllib.parse.urlencode({
        "startDate": start_date,
        "endDate": end_date,
    })
    return _get(f"/calendars/{cal_id}/free-slots?{params}")


def create_appointment(calendar_id, data):
    """Create a calendar appointment."""
    cal_id = _validate_id(calendar_id, "calendar_id")
    if isinstance(data, str):
        data = json.loads(data)
    data["calendarId"] = cal_id
    data["locationId"] = LOC_ID
    return _post("/calendars/events", data)


# ──────────────────────────────────────────────
# Opportunities & Pipelines
# ──────────────────────────────────────────────

def list_opportunities(pipeline_id=None, limit=20, paginate=True):
    """List opportunities. Optionally filter by pipeline.

    Args:
        pipeline_id: Filter by specific pipeline
        limit: Max per page (only if paginate=False)
        paginate: If True (default), fetch ALL opportunities
    """
    if not paginate:
        params = {"locationId": LOC_ID, "limit": limit}
        if pipeline_id:
            params["pipelineId"] = _validate_id(pipeline_id, "pipeline_id")
        return _get(f"/opportunities/search?{urllib.parse.urlencode(params)}")

    search_params = {}
    if pipeline_id:
        search_params["pipelineId"] = _validate_id(pipeline_id, "pipeline_id")
    return _get_paginated("/opportunities/search", search_params)


def get_opportunity(opp_id):
    """Get opportunity by ID."""
    oid = _validate_id(opp_id, "opportunity_id")
    return _get(f"/opportunities/{oid}")


def create_opportunity(data):
    """Create a new opportunity."""
    if isinstance(data, str):
        data = json.loads(data)
    data["locationId"] = LOC_ID
    return _post("/opportunities/", data)


def update_opportunity(opp_id, data):
    """Update an opportunity."""
    oid = _validate_id(opp_id, "opportunity_id")
    if isinstance(data, str):
        data = json.loads(data)
    return _put(f"/opportunities/{oid}", data)


def delete_opportunity(opp_id):
    """Delete an opportunity."""
    oid = _validate_id(opp_id, "opportunity_id")
    return _delete(f"/opportunities/{oid}")


def update_opportunity_stage(opp_id, stage_id):
    """Update opportunity stage."""
    oid = _validate_id(opp_id, "opportunity_id")
    return _put(f"/opportunities/{oid}/stage", {"stageId": stage_id})


def update_opportunity_status(opp_id, status):
    """Update opportunity status (open, won, lost)."""
    oid = _validate_id(opp_id, "opportunity_id")
    return _put(f"/opportunities/{oid}/status", {"status": status})


def add_opportunity_follower(opp_id, user_id):
    """Add a follower to an opportunity."""
    oid = _validate_id(opp_id, "opportunity_id")
    return _post(f"/opportunities/{oid}/followers", {"userId": user_id})


def remove_opportunity_follower(opp_id, user_id):
    """Remove a follower from an opportunity."""
    oid = _validate_id(opp_id, "opportunity_id")
    return _delete(f"/opportunities/{oid}/followers?userId={user_id}")


def list_pipelines():
    """List all pipelines and their stages."""
    return _get(f"/opportunities/pipelines?locationId={urllib.parse.quote(LOC_ID, safe='')}")


# ──────────────────────────────────────────────
# Workflows & Campaigns
# ──────────────────────────────────────────────

def list_workflows(paginate=True):
    """List all workflows.

    Args:
        paginate: If True (default), fetch ALL workflows
    """
    if not paginate:
        return _get(f"/workflows/?locationId={urllib.parse.quote(LOC_ID, safe='')}")
    return _get_paginated("/workflows/")


def add_to_workflow(contact_id, workflow_id):
    """Add a contact to a workflow."""
    cid = _validate_id(contact_id, "contact_id")
    wid = _validate_id(workflow_id, "workflow_id")
    return _post(f"/contacts/{cid}/workflow/{wid}", {"eventStartTime": ""})


def remove_from_workflow(contact_id, workflow_id):
    """Remove a contact from a workflow."""
    cid = _validate_id(contact_id, "contact_id")
    wid = _validate_id(workflow_id, "workflow_id")
    return _delete(f"/contacts/{cid}/workflow/{wid}")


def list_campaigns(paginate=True):
    """List all campaigns.

    Args:
        paginate: If True (default), fetch ALL campaigns
    """
    if not paginate:
        return _get(f"/campaigns/?locationId={urllib.parse.quote(LOC_ID, safe='')}")
    return _get_paginated("/campaigns/")


# ──────────────────────────────────────────────
# Invoices
# ──────────────────────────────────────────────

def list_invoices(limit=20, paginate=True):
    """List invoices."""
    if not paginate:
        params = urllib.parse.urlencode({"locationId": LOC_ID, "limit": limit})
        return _get(f"/invoices/?{params}")
    return _get_paginated("/invoices/")


def get_invoice(invoice_id):
    """Get invoice details."""
    iid = _validate_id(invoice_id, "invoice_id")
    return _get(f"/invoices/{iid}")


def create_invoice(data):
    """Create a new invoice."""
    if isinstance(data, str):
        data = json.loads(data)
    data["altId"] = LOC_ID
    data["altType"] = "location"
    return _post("/invoices/", data)


# ──────────────────────────────────────────────
# Payments
# ──────────────────────────────────────────────

def list_orders(limit=20, paginate=True):
    """List payment orders."""
    if not paginate:
        params = urllib.parse.urlencode({"locationId": LOC_ID, "limit": limit})
        return _get(f"/payments/orders/?{params}")
    return _get_paginated("/payments/orders/")


def list_transactions(limit=20, paginate=True):
    """List payment transactions."""
    if not paginate:
        params = urllib.parse.urlencode({"locationId": LOC_ID, "limit": limit})
        return _get(f"/payments/transactions/?{params}")
    return _get_paginated("/payments/transactions/")


def list_subscriptions(limit=20, paginate=True):
    """List payment subscriptions."""
    if not paginate:
        params = urllib.parse.urlencode({"locationId": LOC_ID, "limit": limit})
        return _get(f"/payments/subscriptions/?{params}")
    return _get_paginated("/payments/subscriptions/")


# ──────────────────────────────────────────────
# Products
# ──────────────────────────────────────────────

def list_products(limit=20, paginate=True):
    """List products."""
    if not paginate:
        params = urllib.parse.urlencode({"locationId": LOC_ID, "limit": limit})
        return _get(f"/products/?{params}")
    return _get_paginated("/products/")


def get_product(product_id):
    """Get product details."""
    pid = _validate_id(product_id, "product_id")
    return _get(f"/products/{pid}")


# ──────────────────────────────────────────────
# Forms, Surveys, Funnels
# ──────────────────────────────────────────────

def list_forms(paginate=True):
    """List all forms."""
    if not paginate:
        return _get(f"/forms/?locationId={urllib.parse.quote(LOC_ID, safe='')}")
    return _get_paginated("/forms/")


def list_form_submissions(form_id, limit=20, paginate=True):
    """Get form submissions."""
    fid = _validate_id(form_id, "form_id")
    if not paginate:
        params = urllib.parse.urlencode({"locationId": LOC_ID, "limit": limit, "formId": fid})
        return _get(f"/forms/submissions?{params}")
    return _get_paginated("/forms/submissions", {"formId": fid})


def list_surveys(paginate=True):
    """List all surveys."""
    if not paginate:
        return _get(f"/surveys/?locationId={urllib.parse.quote(LOC_ID, safe='')}")
    return _get_paginated("/surveys/")


def list_funnels(paginate=True):
    """List all funnels."""
    if not paginate:
        return _get(f"/funnels/funnel/list?locationId={urllib.parse.quote(LOC_ID, safe='')}")
    return _get_paginated("/funnels/funnel/list")


# ──────────────────────────────────────────────
# Social Media Planner
# ──────────────────────────────────────────────

def list_social_posts(limit=20):
    """List social media posts."""
    loc = _validate_id(LOC_ID, "location_id")
    return _post(f"/social-media-posting/{loc}/posts/list", {
        "limit": limit, "skip": 0,
    })


def create_social_post(data):
    """Create a social media post."""
    loc = _validate_id(LOC_ID, "location_id")
    if isinstance(data, str):
        data = json.loads(data)
    return _post(f"/social-media-posting/{loc}/posts", data)


# ──────────────────────────────────────────────
# Media, Users, Links
# ──────────────────────────────────────────────

def list_media():
    """List media files."""
    return _get(f"/medias/files?locationId={urllib.parse.quote(LOC_ID, safe='')}")


def list_users():
    """List users for this location."""
    return _get(f"/users/?locationId={urllib.parse.quote(LOC_ID, safe='')}")


def list_trigger_links():
    """List trigger links."""
    return _get(f"/links/?locationId={urllib.parse.quote(LOC_ID, safe='')}")


# ──────────────────────────────────────────────
# Location & Settings
# ──────────────────────────────────────────────


# ──────────────────────────────────────────────
# Custom Objects
# ──────────────────────────────────────────────

def list_object_schemas():
    """List all custom object schemas."""
    return _get("/objects/")


def get_object_schema(schema_key):
    """Get custom object schema by key."""
    key = _validate_id(schema_key, "schema_key")
    return _get(f"/objects/{key}")


def update_object_schema(schema_key, data):
    """Update custom object schema."""
    key = _validate_id(schema_key, "schema_key")
    if isinstance(data, str):
        data = json.loads(data)
    return _put(f"/objects/{key}", data)


def list_object_records(schema_key):
    """List records for a custom object."""
    key = _validate_id(schema_key, "schema_key")
    return _get(f"/objects/{key}/records?locationId={urllib.parse.quote(LOC_ID, safe='')}")


def get_object_record(schema_key, record_id):
    """Get a custom object record."""
    key = _validate_id(schema_key, "schema_key")
    rid = _validate_id(record_id, "record_id")
    return _get(f"/objects/{key}/records/{rid}")


def create_object_record(schema_key, data):
    """Create a custom object record."""
    key = _validate_id(schema_key, "schema_key")
    if isinstance(data, str):
        data = json.loads(data)
    data["locationId"] = LOC_ID
    return _post(f"/objects/{key}/records", data)


def update_object_record(schema_key, record_id, data):
    """Update a custom object record."""
    key = _validate_id(schema_key, "schema_key")
    rid = _validate_id(record_id, "record_id")
    if isinstance(data, str):
        data = json.loads(data)
    return _put(f"/objects/{key}/records/{rid}", data)


def delete_object_record(schema_key, record_id):
    """Delete a custom object record."""
    key = _validate_id(schema_key, "schema_key")
    rid = _validate_id(record_id, "record_id")
    return _delete(f"/objects/{key}/records/{rid}")


# ──────────────────────────────────────────────
# Businesses
# ──────────────────────────────────────────────

def list_businesses():
    """List all businesses."""
    return _get(f"/businesses/?locationId={urllib.parse.quote(LOC_ID, safe='')}")


def get_business(business_id):
    """Get a business by ID."""
    bid = _validate_id(business_id, "business_id")
    return _get(f"/businesses/{bid}")


def create_business(data):
    """Create a new business."""
    if isinstance(data, str):
        data = json.loads(data)
    return _post("/businesses/", data)


def update_business(business_id, data):
    """Update a business."""
    bid = _validate_id(business_id, "business_id")
    if isinstance(data, str):
        data = json.loads(data)
    return _put(f"/businesses/{bid}", data)


def delete_business(business_id):
    """Delete a business."""
    bid = _validate_id(business_id, "business_id")
    return _delete(f"/businesses/{bid}")


def get_location_details():
    """Get current location details."""
    loc = _validate_id(LOC_ID, "location_id")
    return _get(f"/locations/{loc}")


def list_location_custom_fields():
    """List custom fields for this location."""
    loc = _validate_id(LOC_ID, "location_id")
    return _get(f"/locations/{loc}/customFields")


def create_location_custom_field(data):
    """Create a custom field for this location.
    data = JSON with name, dataType, and other field properties.
    Example: {"name": "Test Field", "dataType": "TEXT", "position": 0}
    """
    loc = _validate_id(LOC_ID, "location_id")
    if isinstance(data, str):
        data = json.loads(data)
    return _post(f"/locations/{loc}/customFields", data)


def update_location_custom_field(field_id, data):
    """Update a custom field."""
    loc = _validate_id(LOC_ID, "location_id")
    fid = _validate_id(field_id, "field_id")
    if isinstance(data, str):
        data = json.loads(data)
    return _put(f"/locations/{loc}/customFields/{fid}", data)


def delete_location_custom_field(field_id):
    """Delete a custom field."""
    loc = _validate_id(LOC_ID, "location_id")
    fid = _validate_id(field_id, "field_id")
    return _delete(f"/locations/{loc}/customFields/{fid}")


def list_location_tags():
    """List tags for this location."""
    loc = _validate_id(LOC_ID, "location_id")
    return _get(f"/locations/{loc}/tags")


def create_location_tag(name):
    """Create a new tag for this location."""
    loc = _validate_id(LOC_ID, "location_id")
    body = {"name": name} if isinstance(name, str) else name
    return _post(f"/locations/{loc}/tags", body)


def update_location_tag(tag_id, name):
    """Update a tag name."""
    loc = _validate_id(LOC_ID, "location_id")
    tid = _validate_id(tag_id, "tag_id")
    body = {"name": name} if isinstance(name, str) else name
    return _put(f"/locations/{loc}/tags/{tid}", body)


def delete_location_tag(tag_id):
    """Delete a tag."""
    loc = _validate_id(LOC_ID, "location_id")
    tid = _validate_id(tag_id, "tag_id")
    return _delete(f"/locations/{loc}/tags/{tid}")


def list_location_custom_values():
    """List custom values for this location."""
    loc = _validate_id(LOC_ID, "location_id")
    return _get(f"/locations/{loc}/customValues")


def create_location_custom_value(data):
    """Create a custom value for this location.
    data = JSON with name and value.
    Example: {"name": "Company Name", "value": "Acme Inc"}
    """
    loc = _validate_id(LOC_ID, "location_id")
    if isinstance(data, str):
        data = json.loads(data)
    return _post(f"/locations/{loc}/customValues", data)


def update_location_custom_value(value_id, data):
    """Update a custom value."""
    loc = _validate_id(LOC_ID, "location_id")
    vid = _validate_id(value_id, "value_id")
    if isinstance(data, str):
        data = json.loads(data)
    return _put(f"/locations/{loc}/customValues/{vid}", data)


def delete_location_custom_value(value_id):
    """Delete a custom value."""
    loc = _validate_id(LOC_ID, "location_id")
    vid = _validate_id(value_id, "value_id")
    return _delete(f"/locations/{loc}/customValues/{vid}")


def list_courses():
    """List courses/memberships."""
    return _get(f"/courses/?locationId={urllib.parse.quote(LOC_ID, safe='')}")


def list_snapshots():
    """List available snapshots (Agency only)."""
    return _get("/snapshots/")


def get_snapshot_status(snapshot_id):
    """Get snapshot installation status."""
    sid = _validate_id(snapshot_id, "snapshot_id")
    return _get(f"/snapshots/{sid}/status")


# ──────────────────────────────────────────────
# CLI Router
# ──────────────────────────────────────────────

COMMANDS = {
    "test_connection": lambda: test_connection(),
    "search_contacts": lambda: search_contacts(sys.argv[2] if len(sys.argv) > 2 else ""),
    "list_all_contacts": lambda: list_all_contacts(),
    "get_contact": lambda: get_contact(sys.argv[2]),
    "get_contacts_by_business": lambda: get_contacts_by_business(sys.argv[2]),
    "get_contact_appointments": lambda: get_contact_appointments(sys.argv[2]),
    "create_contact": lambda: create_contact(sys.argv[2]),
    "update_contact": lambda: update_contact(sys.argv[2], sys.argv[3]),
    "delete_contact": lambda: delete_contact(sys.argv[2]),
    "upsert_contact": lambda: upsert_contact(sys.argv[2]),
    "add_contact_tags": lambda: add_contact_tags(sys.argv[2], sys.argv[3]),
    "list_contact_notes": lambda: list_contact_notes(sys.argv[2]),
    "create_contact_note": lambda: create_contact_note(sys.argv[2], sys.argv[3]),
    "update_contact_note": lambda: update_contact_note(sys.argv[2], sys.argv[3], sys.argv[4]),
    "delete_contact_note": lambda: delete_contact_note(sys.argv[2], sys.argv[3]),
    "list_contact_tasks": lambda: list_contact_tasks(sys.argv[2]),
    "create_contact_task": lambda: create_contact_task(sys.argv[2], sys.argv[3]),
    "update_contact_task": lambda: update_contact_task(sys.argv[2], sys.argv[3], sys.argv[4]),
    "delete_contact_task": lambda: delete_contact_task(sys.argv[2], sys.argv[3]),
    "list_conversations": lambda: list_conversations(),
    "get_conversation": lambda: get_conversation(sys.argv[2]),
    "send_message": lambda: send_message(sys.argv[2], sys.argv[3], sys.argv[4] if len(sys.argv) > 4 else "SMS"),
    "create_conversation": lambda: create_conversation(sys.argv[2]),
    "update_conversation": lambda: update_conversation(sys.argv[2], sys.argv[3]),
    "delete_conversation": lambda: delete_conversation(sys.argv[2]),
    "add_inbound_message": lambda: add_inbound_message(sys.argv[2]),
    "upload_conversation_attachment": lambda: upload_conversation_attachment(sys.argv[2], sys.argv[3]),
    "get_message_recording": lambda: get_message_recording(sys.argv[2]),
    "get_message_transcription": lambda: get_message_transcription(sys.argv[2]),
    "list_calendars": lambda: list_calendars(),
    "get_free_slots": lambda: get_free_slots(sys.argv[2], sys.argv[3], sys.argv[4]),
    "create_appointment": lambda: create_appointment(sys.argv[2], sys.argv[3]),
    "list_opportunities": lambda: list_opportunities(),
    "get_opportunity": lambda: get_opportunity(sys.argv[2]),
    "create_opportunity": lambda: create_opportunity(sys.argv[2]),
    "update_opportunity": lambda: update_opportunity(sys.argv[2], sys.argv[3]),
    "delete_opportunity": lambda: delete_opportunity(sys.argv[2]),
    "update_opportunity_stage": lambda: update_opportunity_stage(sys.argv[2], sys.argv[3]),
    "update_opportunity_status": lambda: update_opportunity_status(sys.argv[2], sys.argv[3]),
    "add_opportunity_follower": lambda: add_opportunity_follower(sys.argv[2], sys.argv[3]),
    "remove_opportunity_follower": lambda: remove_opportunity_follower(sys.argv[2], sys.argv[3]),
    "list_pipelines": lambda: list_pipelines(),
    "list_workflows": lambda: list_workflows(),
    "add_to_workflow": lambda: add_to_workflow(sys.argv[2], sys.argv[3]),
    "remove_from_workflow": lambda: remove_from_workflow(sys.argv[2], sys.argv[3]),
    "list_campaigns": lambda: list_campaigns(),
    "list_invoices": lambda: list_invoices(),
    "get_invoice": lambda: get_invoice(sys.argv[2]),
    "create_invoice": lambda: create_invoice(sys.argv[2]),
    "list_orders": lambda: list_orders(),
    "list_transactions": lambda: list_transactions(),
    "list_subscriptions": lambda: list_subscriptions(),
    "list_products": lambda: list_products(),
    "get_product": lambda: get_product(sys.argv[2]),
    "list_forms": lambda: list_forms(),
    "list_form_submissions": lambda: list_form_submissions(sys.argv[2]),
    "list_surveys": lambda: list_surveys(),
    "list_funnels": lambda: list_funnels(),
    "list_social_posts": lambda: list_social_posts(),
    "create_social_post": lambda: create_social_post(sys.argv[2]),
    "list_media": lambda: list_media(),
    "list_users": lambda: list_users(),
    "list_trigger_links": lambda: list_trigger_links(),
    "get_location_details": lambda: get_location_details(),
    # Custom Objects
    "list_object_schemas": lambda: list_object_schemas(),
    "get_object_schema": lambda: get_object_schema(sys.argv[2]),
    "update_object_schema": lambda: update_object_schema(sys.argv[2], sys.argv[3]),
    "list_object_records": lambda: list_object_records(sys.argv[2]),
    "get_object_record": lambda: get_object_record(sys.argv[2], sys.argv[3]),
    "create_object_record": lambda: create_object_record(sys.argv[2], sys.argv[3]),
    "update_object_record": lambda: update_object_record(sys.argv[2], sys.argv[3], sys.argv[4]),
    "delete_object_record": lambda: delete_object_record(sys.argv[2], sys.argv[3]),
    # Businesses
    "list_businesses": lambda: list_businesses(),
    "get_business": lambda: get_business(sys.argv[2]),
    "create_business": lambda: create_business(sys.argv[2]),
    "update_business": lambda: update_business(sys.argv[2], sys.argv[3]),
    "delete_business": lambda: delete_business(sys.argv[2]),
    "list_location_custom_fields": lambda: list_location_custom_fields(),
    "create_location_custom_field": lambda: create_location_custom_field(sys.argv[2]),
    "update_location_custom_field": lambda: update_location_custom_field(sys.argv[2], sys.argv[3]),
    "delete_location_custom_field": lambda: delete_location_custom_field(sys.argv[2]),
    "list_location_tags": lambda: list_location_tags(),
    "create_location_tag": lambda: create_location_tag(sys.argv[2]),
    "update_location_tag": lambda: update_location_tag(sys.argv[2], sys.argv[3]),
    "delete_location_tag": lambda: delete_location_tag(sys.argv[2]),
    "list_location_custom_values": lambda: list_location_custom_values(),
    "create_location_custom_value": lambda: create_location_custom_value(sys.argv[2]),
    "update_location_custom_value": lambda: update_location_custom_value(sys.argv[2], sys.argv[3]),
    "delete_location_custom_value": lambda: delete_location_custom_value(sys.argv[2]),
    "list_courses": lambda: list_courses(),
    "list_snapshots": lambda: list_snapshots(),
    "get_snapshot_status": lambda: get_snapshot_status(sys.argv[2]),
}

if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] not in COMMANDS:
        print(f"Commands: {', '.join(sorted(COMMANDS.keys()))}")
        sys.exit(1)
    try:
        _out(COMMANDS[sys.argv[1]]())
    except ValueError as e:
        _out({"error": "validation_failed", "message": str(e)})
        sys.exit(1)
    except IndexError:
        _out({"error": "missing_argument", "message": f"Command '{sys.argv[1]}' requires additional arguments."})
        sys.exit(1)
```

### scripts/setup-wizard.py

```python
#!/usr/bin/env python3
"""GoHighLevel Setup Wizard — Interactive onboarding for new users.

Usage: python3 setup-wizard.py

Walks through:
  1. Check if HIGHLEVEL_TOKEN and HIGHLEVEL_LOCATION_ID are set
  2. Guide user through Private Integration creation (correct 2025-2026 method)
  3. Test the connection
  4. Pull first 5 contacts as a quick win
"""

import json, os, sys, urllib.request, urllib.error

BASE = "https://services.leadconnectorhq.com"
VERSION = "2021-07-28"

# ── Colors for terminal output ──────────────────────────
GREEN = "\033[92m"
RED = "\033[91m"
YELLOW = "\033[93m"
CYAN = "\033[96m"
BOLD = "\033[1m"
RESET = "\033[0m"


def p(msg, color="", **kwargs):
    """Print with optional color."""
    print(f"{color}{msg}{RESET}", **kwargs)


def header(title):
    p(f"\n{'─' * 50}", CYAN)
    p(f"  {title}", BOLD)
    p(f"{'─' * 50}", CYAN)


def check_mark():
    return f"{GREEN}✓{RESET}"


def x_mark():
    return f"{RED}✗{RESET}"


def api_request(token, path):
    """Make a GET request to the GHL API."""
    url = f"{BASE}{path}"
    headers = {
        "Authorization": f"Bearer {token}",
        "Version": VERSION,
        "Accept": "application/json",
        "User-Agent": "OpenClaw-GHL-Skill/1.1.0",
    }
    try:
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, timeout=15) as resp:
            return json.loads(resp.read().decode()), None
    except urllib.error.HTTPError as e:
        body = ""
        try:
            body = e.read().decode() if e.fp else ""
        except Exception:
            pass
        return None, f"HTTP {e.code}: {body[:200]}"
    except Exception as ex:
        return None, str(ex)


def step1_check_env():
    """Check if environment variables are already set."""
    header("Step 1: Checking Environment Variables")

    token = os.environ.get("HIGHLEVEL_TOKEN", "").strip()
    loc_id = os.environ.get("HIGHLEVEL_LOCATION_ID", "").strip()

    token_ok = bool(token)
    loc_ok = bool(loc_id)

    if token_ok:
        masked = token[:8] + "..." + token[-4:] if len(token) > 12 else "***"
        p(f"  {check_mark()} HIGHLEVEL_TOKEN is set ({masked})")
    else:
        p(f"  {x_mark()} HIGHLEVEL_TOKEN is NOT set")

    if loc_ok:
        p(f"  {check_mark()} HIGHLEVEL_LOCATION_ID is set ({loc_id})")
    else:
        p(f"  {x_mark()} HIGHLEVEL_LOCATION_ID is NOT set")

    return token, loc_id, token_ok, loc_ok


def step2_guide_setup(token_ok, loc_ok):
    """Guide user through getting their token and location ID - with interactive input."""
    if token_ok and loc_ok:
        p(f"\n  {check_mark()} Both variables are set! Skipping to connection test.", GREEN)
        return None, None

    header("Step 2: Setting Up Your Private Integration")

    # If token not set, show instructions then prompt
    if not token_ok:
        p(f"""
  {BOLD}How to get your Private Integration token:{RESET}

  1. Log into {CYAN}app.gohighlevel.com{RESET}
  2. Switch to your {BOLD}Sub-Account{RESET} (recommended for single-location use)
  3. Click {BOLD}Settings{RESET} (bottom-left gear icon)
  4. Select {BOLD}Private Integrations{RESET} in the left sidebar
     {YELLOW}→ Not visible? Enable it: Settings → Labs → toggle ON{RESET}
  5. Click {BOLD}"Create new Integration"{RESET}
  6. Name it (e.g., "Claude AI Assistant")
  7. Select only the scopes you need (e.g., contacts, conversations, calendars)
     {YELLOW}→ Start minimal — you can add more scopes later without regenerating the token{RESET}
  8. Click Create → {RED}COPY THE TOKEN IMMEDIATELY{RESET}
     {YELLOW}→ It is shown ONLY ONCE and cannot be retrieved later!{RESET}

  {BOLD}⚠️  DO NOT use Settings → API Keys — that's the old V1 method (deprecated){RESET}
""")
        token = input(f"{CYAN}  Enter your Private Integration token: {RESET}").strip()
        os.environ["HIGHLEVEL_TOKEN"] = token
        token_ok = bool(token)

    # If location ID not set, show instructions then prompt
    if not loc_ok:
        p(f"""
  {BOLD}How to find your Location ID:{RESET}

  {BOLD}Method 1 — URL bar:{RESET}
  While in your sub-account, check the browser URL:
  {CYAN}app.gohighlevel.com/v2/location/{YELLOW}THIS-IS-YOUR-LOCATION-ID{CYAN}/...{RESET}

  {BOLD}Method 2 — Business Profile:{RESET}
  Sub-account → {BOLD}Settings{RESET} → {BOLD}Business Info{RESET} (or Business Profile)
  → Location ID is in the General Information section
""")
        loc_id = input(f"{CYAN}  Enter your Location ID: {RESET}").strip()
        os.environ["HIGHLEVEL_LOCATION_ID"] = loc_id
        loc_ok = bool(loc_id)

    if token_ok and loc_ok:
        p(f"\n  {check_mark()} Credentials captured! Moving to connection test...", GREEN)

    return os.environ.get("HIGHLEVEL_TOKEN", ""), os.environ.get("HIGHLEVEL_LOCATION_ID", "")


def step3_test_connection(token, loc_id):
    """Test the API connection."""
    header("Step 3: Testing Connection")

    p("  Connecting to GoHighLevel API v2...")
    p(f"  Base URL: {CYAN}{BASE}{RESET}")
    p(f"  Version:  {CYAN}{VERSION}{RESET}")
    print()

    # Test: Token + Location validity
    p("  Testing token...", end="")
    data, err = api_request(token, f"/locations/{loc_id}")

    if err:
        p(f" {x_mark()}")
        print()
        if "401" in str(err):
            p("  ❌ Authentication failed — your token is invalid or expired.", RED)
            p("  Fix: Go to Settings → Private Integrations → create a new one")
            p("  or rotate your existing token.")
        elif "403" in str(err):
            p("  ❌ Permission denied — your token is missing required scopes.", RED)
            p("  Fix: Edit your Private Integration → add the needed scopes.")
            p("  (You can add scopes without regenerating the token)")
        elif "404" in str(err):
            p("  ❌ Location not found — your HIGHLEVEL_LOCATION_ID is wrong.", RED)
            p("  Fix: Check the URL bar in your sub-account or Settings → Business Info")
        elif "422" in str(err):
            p("  ❌ Invalid request — check your Location ID format.", RED)
        else:
            p(f"  ❌ Unexpected error: {err}", RED)
        return False

    p(f" {check_mark()}")

    # Extract location info
    loc = data.get("location", data)
    name = loc.get("name", "Unknown")
    address = loc.get("address", "")
    tz = loc.get("timezone", "")
    phone = loc.get("phone", "")
    email = loc.get("email", "")

    print()
    p(f"  {check_mark()} {GREEN}Connected successfully!{RESET}")
    print()
    p(f"  {BOLD}Location:{RESET}  {name}")
    if address:
        p(f"  {BOLD}Address:{RESET}   {address}")
    if tz:
        p(f"  {BOLD}Timezone:{RESET}  {tz}")
    if phone:
        p(f"  {BOLD}Phone:{RESET}     {phone}")
    if email:
        p(f"  {BOLD}Email:{RESET}     {email}")

    return True


def step4_quick_win(token, loc_id):
    """Pull first 5 contacts as a quick win to show it works."""
    header("Step 4: Quick Win — Your First 5 Contacts")

    p("  Fetching contacts...")
    params = f"locationId={loc_id}&limit=5"
    data, err = api_request(token, f"/contacts/?{params}")

    if err:
        p(f"  {x_mark()} Could not fetch contacts: {err}", RED)
        if "403" in str(err):
            p("  Your token may be missing the 'contacts.readonly' scope.", YELLOW)
            p("  Edit your Private Integration to add it.")
        return

    contacts = data.get("contacts", [])
    total = data.get("total", data.get("meta", {}).get("total", len(contacts)))

    if not contacts:
        p(f"  No contacts found yet. This sub-account might be empty.", YELLOW)
        p(f"  Try creating a test contact in GHL or via the API.")
        return

    print()
    p(f"  {GREEN}Found {total} total contacts. Here are the first {len(contacts)}:{RESET}")
    print()

    for i, c in enumerate(contacts, 1):
        name = f"{c.get('firstName', '')} {c.get('lastName', '')}".strip() or "No Name"
        email = c.get("email", "—")
        phone = c.get("phone", "—")
        tags = ", ".join(c.get("tags", [])) if c.get("tags") else "—"
        p(f"  {BOLD}{i}.{RESET} {name}")
        p(f"     Email: {email}")
        p(f"     Phone: {phone}")
        p(f"     Tags:  {tags}")
        print()


def print_next_steps():
    """Show what the user can do next."""
    header("🎉 Setup Complete!")
    p(f"""
  You're all set! Here's what you can do now:

  {BOLD}Ask Claude things like:{RESET}
  • "Search my contacts for John"
  • "Show me my upcoming appointments"
  • "List my pipeline opportunities"
  • "Send an SMS to [contact] saying..."
  • "Create a new contact for Jane Doe at jane@example.com"
  • "What workflows do I have?"
  • "Show me my recent invoices"

  {BOLD}Helper script commands:{RESET}
  {CYAN}python3 scripts/ghl-api.py search_contacts "john"
  python3 scripts/ghl-api.py list_calendars
  python3 scripts/ghl-api.py list_opportunities
  python3 scripts/ghl-api.py list_workflows{RESET}

  {BOLD}─── Connect with us ───{RESET}
  🌐  {CYAN}https://launchmyopenclaw.com{RESET}
  🌐  {CYAN}https://myfbleads.com{RESET}
  ▶️   {CYAN}https://youtube.com/@10xcoldleads{RESET}
  📘  {CYAN}https://facebook.com/ty.shane.howell.2025{RESET}
  💼  {CYAN}https://linkedin.com/in/ty-shane/{RESET}
  📧  ty@10xcoldleads.com

  {BOLD}Don't have GoHighLevel yet?{RESET}
  Start with the free 5-Day AI Employee Challenge:
  👉  {CYAN}https://gohighlevel.com/5-day-challenge?fp_ref=369ai{RESET}
""")


def main():
    p(f"""
{BOLD}{CYAN}╔══════════════════════════════════════════════════╗
║        GoHighLevel API — Setup Wizard            ║
║        by Ty Shane · @10xcoldleads               ║
║        launchmyopenclaw.com · myfbleads.com      ║
╚══════════════════════════════════════════════════╝{RESET}
""")

    # Step 1: Check environment
    token, loc_id, token_ok, loc_ok = step1_check_env()

    # Step 2: Guide setup if needed (interactive)
    if not token_ok or not loc_ok:
        token, loc_id = step2_guide_setup(token_ok, loc_ok)
        if token and loc_id:
            token_ok = True
            loc_ok = True
        else:
            p("\n  Missing required credentials. Exiting.", RED)
            sys.exit(1)

    # Step 3: Test connection
    connected = step3_test_connection(token, loc_id)
    if not connected:
        print()
        p("  Fix the issue above and run this wizard again.", YELLOW)
        sys.exit(1)

    # Step 4: Quick win
    step4_quick_win(token, loc_id)

    # Done!
    print_next_steps()


if __name__ == "__main__":
    main()
```

