---
name: bitrix24-agent
description: Design, implement, debug, and harden integrations between AI agents and Bitrix24 REST API (webhooks, OAuth 2.0, scopes, events, batch, limits, and REST 3.0). Use when asked to connect AI assistants/agents to Bitrix24, automate CRM/tasks/chats, process Bitrix24 events, choose an auth model, or resolve Bitrix24 API errors and performance issues.
---

# Bitrix24 Agent (Lean + Reliable)

Use this skill to deliver correct Bitrix24 integrations with minimal token usage.

## Default Mode: Lean

Apply these limits unless the user asks for deep detail:

- Load at most 2 reference files before first actionable step.
- Start from `references/packs.md`.
- Then open only one target file: `references/catalog-<pack>.md`.
- Open `references/chains-<pack>.md` only if user asks for workflow/chain.
- Open `references/bitrix24.md` only for auth architecture, limits, events reliability, or unknown errors.

Response format limits:

- Use concise output (goal + next action + one command).
- Do not retell documentation.
- Do not dump large JSON unless explicitly requested.
- Avoid repeating already provided guidance; return only delta.

## Routing Workflow

1. Determine intent:
- method call,
- troubleshooting,
- architecture decision,
- event/reliability setup.

Term normalization (product vocabulary):

- "collabs", "workgroups", "projects", "social network groups" -> `collab` (and `boards` for scrum).
- "Copilot", "CoPilot", "BitrixGPT", "AI prompts" -> `platform` (`ai.*`).
- "open lines", "contact center connectors", "line connectors" -> `comms` (`imopenlines.*`, `imconnector.*`).
- "feed", "live feed", "news feed" -> `collab` (`log.*`).
- "sites", "landing pages", "landing" -> `sites` (`landing.*`).
- "booking", "calendar", "work time", "time tracking" -> `services` (`booking.*`, `calendar.*`, `timeman.*`).
- "orders", "payments", "catalog", "products" -> `commerce` (`sale.*`, `catalog.*`).
- "consents", "consent", "e-signature", "sign" -> `compliance` (`userconsent.*`, `sign.*`).

2. Choose auth quickly:
- one portal/internal: incoming webhook.
- app/multi-portal/lifecycle features: OAuth.

3. Select minimal packs:
- default `core`.
- add only required packs: `comms`, `automation`, `collab`, `content`, `boards`, `commerce`, `services`, `platform`, `sites`, `compliance`, `diagnostics`.

4. Execute with guardrails:
- prefer `scripts/bitrix24_client.py` and `scripts/offline_sync_worker.py`,
- enforce allowlist + `--confirm-write` / `--confirm-destructive`,
- keep writes idempotent when possible.

5. Escalate to deep reference only on trigger:
- `WRONG_AUTH_TYPE`, `insufficient_scope`, `QUERY_LIMIT_EXCEEDED`, `expired_token`,
- offline event loss concerns,
- OAuth refresh race or tenant isolation issues.

## Quality Guardrails

- Never expose webhook/OAuth secrets.
- Scope and permissions must be least-privilege.
- No nested `batch`.
- Online events are not guaranteed delivery; use offline flow for no-loss processing.
- Prefer REST 3.0 where compatible; fallback to v2 where needed.

## Reference Loading Map

1. `references/packs.md` for pack and loading strategy.
2. `references/catalog-<pack>.md` for method shortlist.
3. `references/chains-<pack>.md` for implementation chains.
4. `references/bitrix24.md` only when deeper protocol detail is required.

Useful search shortcuts:

```bash
rg -n "^# Catalog|^# Chains" references/catalog-*.md references/chains-*.md
rg -n "WRONG_AUTH_TYPE|insufficient_scope|QUERY_LIMIT_EXCEEDED|expired_token" references/bitrix24.md
rg -n "offline|event\\.bind|event\\.offline|application_token" references/bitrix24.md
```

## Scripts

- `scripts/bitrix24_client.py`: method calls, packs, allowlist, confirmations, audit.
- `scripts/offline_sync_worker.py`: offline queue processing with retries and DLQ.

## [Additional Markdown]

### README.md

# Bitrix24 Agent Skill Pack

Compact, production-oriented skill pack for connecting AI agents to Bitrix24 REST.

## Why this pack

- Fast start for real API calls.
- Safe-by-default execution with allowlist, risk confirmations, and audit log.
- Modular capability packs instead of one oversized monolith.
- Works with webhook and OAuth flows.

## Official docs source

- Main documentation repo: https://github.com/bitrix24/b24restdocs
- MCP docs: https://github.com/bitrix24/b24restdocs/blob/main/sdk/mcp.md

## Project layout

```text
skills/bitrix24-agent/
  SKILL.md
  references/
    bitrix24.md
    packs.md
    catalog-*.md
    chains-*.md
  scripts/
    bitrix24_client.py
    offline_sync_worker.py
  agents/openai.yaml
```

## Auth model: when to use what

| Option | Use when | Not ideal when |
|---|---|---|
| Incoming webhook | One portal, quick internal automation | Multi-tenant app model, app-context-only methods |
| OAuth app | Multi-portal scaling, app lifecycle, controlled token rotation | Very small one-portal scripts where setup speed matters most |
| Outgoing webhook | Need push trigger from portal events to your handler | You need guaranteed retry/replay out of the box |
| MCP server | Need better method/field discovery for agent generation quality | You treat MCP as transactional runtime for business writes |

Short rule:
- Runtime writes: webhook or OAuth.
- Cross-portal product: OAuth.
- Event trigger entrypoint: outgoing webhook + your queue.
- Better agent method accuracy: MCP.

## Bitrix24 setup for external systems (quick admin manual)

Source: https://helpdesk.bitrix24.com/open/25866707/
Additional setup reference: https://helpdesk.bitrix24.com/open/21133100/

1. Enable external AI connections in Bitrix24 (admin only):
- Open account menu -> `Settings` -> `MCP servers`.
- Turn on `Allow connection of external AIs to Bitrix24`.
- Save.

2. Connect an external assistant:
- OAuth path (assistant supports OAuth): create connector/app in assistant UI, set MCP URL `https://mcp.bitrix24.com/mcp/`, choose `OAuth`.
- Token path (assistant has no OAuth): in Bitrix24 open `Apps` -> `MCP connections` -> `Get connection token`, copy token to assistant connector, use MCP URL `https://mcp.bitrix24.com/mcp/`.

3. Validate access model:
- Commands run on explicit user request.
- Actions follow the connected user's Bitrix24 permissions.

4. Disable or revoke when needed:
- Admin can disable global toggle in `Settings` -> `MCP servers`.
- Users can revoke specific connections via `Apps` -> `MCP connections` -> `My tokens`.

5. Configure Developer resources for REST/webhook integrations:
- Open `Developer resources` in your Bitrix24 account.
- Confirm your plan includes webhooks/local apps.
- Any user can create webhooks.
- Only administrators can create local applications.
- Assign minimum required permissions for each webhook/app.

6. Webhook safety and ownership rules:
- Keep webhook secret key confidential (do not place it in frontend/public code).
- Webhook URL includes portal, `/rest`, creator user id, secret key, method, and params.
- If an admin edits another user's webhook, the secret key is reset and ownership moves to that admin.

7. Operations visibility and REST load checks:
- Use the `Integrations` tab to see created webhooks/apps, their events, access, and owner.
- Admins can see all integrations; regular users can see only their own.
- Use the `Statistics` tab to inspect request volume and REST load.
- Statistics filters support up to 14 days window.
- REST load article: https://helpdesk.bitrix24.com/open/21001036/

## Capability packs (recommended model)

Instead of one giant allowlist, this repo uses packs.
Each pack is a small method set + short recipes.

| Pack | Focus |
|---|---|
| `core` | CRM + tasks.task + user + events + batch |
| `comms` | Chats, chat-bots, messaging, telephony |
| `automation` | Bizproc/robots/templates |
| `collab` | Workgroups/socialnetwork/feed-style collaboration |
| `content` | Disk/files/document flows |
| `boards` | Scrum/board methods |
| `commerce` | Sale/catalog: orders, payments, deliveries, products |
| `services` | Booking/calendar/timeman operations |
| `platform` | AI, entity storage, biconnector |
| `sites` | Landing/site/page management |
| `compliance` | User consent and sign-b2e document tails |
| `diagnostics` | Method/scope/feature/events compatibility checks |

Pack docs:
- Index: `skills/bitrix24-agent/references/packs.md`
- Catalogs: `skills/bitrix24-agent/references/catalog-*.md`
- Chains: `skills/bitrix24-agent/references/chains-*.md`

### Quick pack selection matrix

| Goal | Pack |
|---|---|
| CRM leads/deals/tasks/events | `core` |
| Chats, bots, messaging, telephony | `comms` |
| Bizproc/robots/templates | `automation` |
| Workgroups/feed collaboration | `collab` |
| Files/disk/doc generation | `content` |
| Scrum/board actions | `boards` |
| Orders/payments/products/catalog | `commerce` |
| Booking/calendar/time tracking | `services` |
| AI engines/entity/biconnector | `platform` |
| Landing/site/page management | `sites` |
| Consent and sign-b2e tails | `compliance` |
| Method/scope/events diagnostics | `diagnostics` |

## Token-efficient usage with agents

For best quality/cost ratio, tell your agent to follow this mode:

1. Start with `core` pack only.
2. Read `references/packs.md` and one `catalog-<pack>.md` first.
3. Open `chains-<pack>.md` only when implementation flow is required.
4. Open `references/bitrix24.md` only for auth/limits/error deep-dive.
5. Return concise answers first, then expand only on request.

## If the skill does not cover a Bitrix24 function

1. Verify method in official docs (`bitrix24/b24restdocs`) and required scope.
2. Run it once in controlled mode:

```bash
python3 skills/bitrix24-agent/scripts/bitrix24_client.py <method> \
  --params '<json>' \
  --allow-unlisted \
  --confirm-write
```

3. If it is stable and useful, add it to the right pack:
- update `skills/bitrix24-agent/references/catalog-<pack>.md`
- add/update a recipe in `skills/bitrix24-agent/references/chains-<pack>.md`
- extend allowlist patterns in `skills/bitrix24-agent/scripts/bitrix24_client.py` (`PACK_METHOD_ALLOWLIST`)
4. Re-run smoke checks and commit.

## Safer execution mode (recommended)

Two-phase write flow:

```bash
python3 skills/bitrix24-agent/scripts/bitrix24_client.py crm.lead.add \
  --params '{"fields":{"TITLE":"Plan demo"}}' \
  --packs core \
  --plan-only

python3 skills/bitrix24-agent/scripts/bitrix24_client.py \
  --execute-plan <plan_id_from_previous_output> \
  --confirm-write
```

Strictly require plan for write/destructive calls:

```bash
export B24_REQUIRE_PLAN="1"
```

Idempotent write replay protection:

```bash
python3 skills/bitrix24-agent/scripts/bitrix24_client.py crm.lead.add \
  --params '{"fields":{"TITLE":"Idempotent lead"}}' \
  --confirm-write \
  --idempotency-key "lead-source-123"
```

Shared portal limiter (file-backed, default):

```bash
export B24_RATE_LIMITER="file"
export B24_RATE_LIMITER_RATE="2.0"
export B24_RATE_LIMITER_BURST="10"
```

## Quick start

1. Create env:

```bash
cp .env.example .env
source .env
```

2. Fill `.env`.

Webhook example:

```bash
export B24_DOMAIN="your-portal.example"
export B24_AUTH_MODE="webhook"
export B24_WEBHOOK_USER_ID="1"
export B24_WEBHOOK_CODE="your_webhook_secret_without_user_id_prefix"
```

OAuth example:

```bash
export B24_DOMAIN="your-portal.example"
export B24_AUTH_MODE="oauth"
export B24_ACCESS_TOKEN="your_access_token"
export B24_REFRESH_TOKEN="your_refresh_token"
export B24_CLIENT_ID="your_client_id"
export B24_CLIENT_SECRET="your_client_secret"
```

3. Smoke tests:

```bash
python3 skills/bitrix24-agent/scripts/bitrix24_client.py user.current --params '{}'
python3 skills/bitrix24-agent/scripts/bitrix24_client.py crm.lead.list --params '{"select":["ID","TITLE"],"start":0}'
```

## Pack-enabled CLI usage

Default active pack: `core`.

List packs:

```bash
python3 skills/bitrix24-agent/scripts/bitrix24_client.py user.current --params '{}' --list-packs
```

Enable additional packs for current call:

```bash
python3 skills/bitrix24-agent/scripts/bitrix24_client.py im.message.add \
  --params '{"DIALOG_ID":"chat1","MESSAGE":"hello"}' \
  --packs core,comms \
  --confirm-write
```

Enable packs globally in env:

```bash
export B24_PACKS="core,comms"
```

Disable packs and rely only on explicit allowlist:

```bash
python3 skills/bitrix24-agent/scripts/bitrix24_client.py user.current --params '{}' --packs none --method-allowlist 'user.*'
```

Diagnostics pack example:

```bash
python3 skills/bitrix24-agent/scripts/bitrix24_client.py method.get \
  --params '{"name":"crm.lead.add"}' \
  --packs core,diagnostics
```

## Practical API examples

Create lead:

```bash
python3 skills/bitrix24-agent/scripts/bitrix24_client.py crm.lead.add \
  --params '{"fields":{"TITLE":"Skill Demo Lead","NAME":"Agent"}}' \
  --confirm-write
```

Update lead:

```bash
python3 skills/bitrix24-agent/scripts/bitrix24_client.py crm.lead.update \
  --params '{"id":1,"fields":{"COMMENTS":"Updated by agent"}}' \
  --confirm-write
```

Batch call:

```bash
python3 skills/bitrix24-agent/scripts/bitrix24_client.py batch --params '{
  "halt":0,
  "cmd":{
    "lead_list":"crm.lead.list?select[0]=ID&select[1]=TITLE",
    "user":"user.current"
  }
}' --confirm-write
```

Offline events worker:

```bash
python3 skills/bitrix24-agent/scripts/offline_sync_worker.py --once
```

## Integration smoke tests

Run env-gated live tests against your test portal:

```bash
export B24_RUN_INTEGRATION="1"
python3 -m unittest tests.test_integration_smoke -v
```

Enable write smoke flow (`crm.lead.add` + `crm.lead.update`):

```bash
export B24_SMOKE_WRITE="1"
python3 -m unittest tests.test_integration_smoke -v
```

## OpenClaw / Moltbot

Skill path in this repo:

```text
skills/bitrix24-agent
```

OpenClaw:

```bash
mkdir -p ~/.openclaw/skills
cp -R skills/bitrix24-agent ~/.openclaw/skills/bitrix24-agent
```

Moltbot:

```bash
mkdir -p ~/.moltbot/skills
cp -R skills/bitrix24-agent ~/.moltbot/skills/bitrix24-agent
```

Restart runtime or refresh skill cache.

## User scenarios (20 examples)

1. Create a lead from website form payload and attach source metadata.
2. Enrich a lead with normalized phone/email and external profile signals.
3. Convert high-score leads into prioritized follow-up tasks.
4. Create a deal when a lead reaches qualification threshold.
5. Update deal stage and push a notification to the responsible user.
6. Add automatic task escalation when deal stays in stage too long.
7. Build a daily list of deals without active tasks.
8. Write AI-generated call summary into CRM entity comments.
9. Create a meeting in Calendar with attendees and reminder settings.
10. Add a checklist to a task and assign item owners.
11. Create team chat for a campaign and post kickoff message.
12. Send system notifications for SLA breaches or missed deadlines.
13. Publish a News Feed post for release announcements.
14. Create a workgroup/project and attach execution tasks.
15. Start a business process for document approval (when template is configured).
16. Attach contact to deal and keep contact links synchronized.
17. Export selected CRM slices for BI/reporting pipeline.
18. Run guarded bulk updates via `batch` for operational cleanup.
19. Validate method availability/scopes before rollout using diagnostics pack.
20. Recover missed event handling through offline events polling and replay.
10. Trigger bizproc workflow from CRM event.
11. Send notification to chat on task changes.
12. Register bot command and return structured answer.
13. Manage workgroup metadata and members flow.
14. Upload and attach files to process entities.
15. Run scrum board updates from external triggers.

## Reliability and safety

- Schema validation for method + params.
- Allowlist + capability packs.
- Risk gate flags:
  - `--confirm-write`
  - `--confirm-destructive`
- Retry/backoff for transient API overload.
- Optional OAuth auto-refresh callback.
- JSONL audit trail (default: `.runtime/bitrix24_audit.jsonl`).

## Security checklist

- Keep `.env` out of git.
- Never expose webhook/OAuth secrets in client-side code.
- Verify `application_token` in inbound handlers.
- Keep scopes minimal.
- Use `--allow-unlisted` only as controlled exception.

## Common errors

- `Method not found`: wrong method/path/auth URL format.
- `WRONG_AUTH_TYPE`: method requires a different auth context.
- `QUERY_LIMIT_EXCEEDED`: too much request intensity.
- `insufficient_scope`: missing scopes/permissions.
- `expired_token`: refresh OAuth token and retry.

### references/bitrix24.md

# Bitrix24 REST for AI Agents (Ultimate Guide)

Last reviewed against `bitrix24/b24restdocs` commit `66a5c0e8420a78c40b7fe7c7cf474d8bac8cb2be` (2026-02-14).

## Table of Contents

- [1. Scope of This Reference](#1-scope-of-this-reference)
- [2. Quick Architecture Decisions](#2-quick-architecture-decisions)
- [3. Auth, Identity, and Access](#3-auth-identity-and-access)
- [4. Request Patterns and Protocol](#4-request-patterns-and-protocol)
- [5. Scopes Strategy (Least Privilege)](#5-scopes-strategy-least-privilege)
- [6. High-Value Method Playbook](#6-high-value-method-playbook)
- [7. batch Without Shooting Yourself in the Foot](#7-batch-without-shooting-yourself-in-the-foot)
- [8. Limits and Throughput Engineering](#8-limits-and-throughput-engineering)
- [9. Error Handling Matrix](#9-error-handling-matrix)
- [10. Events: Reliability Patterns](#10-events-reliability-patterns)
- [11. Security Hardening Checklist](#11-security-hardening-checklist)
- [12. AI-Agent Design Patterns for Bitrix24](#12-ai-agent-design-patterns-for-bitrix24)
- [13. REST 3.0 for Agentic Integrations](#13-rest-30-for-agentic-integrations)
- [14. Production Runbook Templates](#14-production-runbook-templates)
- [15. Common Failure Modes and Fixes](#15-common-failure-modes-and-fixes)
- [16. Recommended Build Sequence for New Integrations](#16-recommended-build-sequence-for-new-integrations)
- [17. Contract Test Checklist](#17-contract-test-checklist)
- [18. Scripts Included in This Skill](#18-scripts-included-in-this-skill)
- [19. Primary Sources](#19-primary-sources)
- [20. Notes About External Recommendations](#20-notes-about-external-recommendations)

## 1. Scope of This Reference

Use this guide when building AI-agent integrations with Bitrix24 for:
- CRM operations (leads/deals/contacts/companies/activities),
- task automation,
- event-driven sync,
- robust webhook/OAuth pipelines,
- performance and reliability hardening.

This is an implementation guide, not a full API catalog.
For exact fields and method schemas, use official API method pages and OpenAPI (REST 3.0).

## 2. Quick Architecture Decisions

### 2.1 Auth model selection

| Scenario | Recommended model | Why |
|---|---|---|
| One portal, internal integration | Incoming webhook | Fastest setup, no OAuth dance |
| Multi-tenant app or marketplace app | OAuth 2.0 | Required for scalable app installs |
| Embedded local app with UI | OAuth 2.0 | App context + placements/events |
| Backend-only service for one portal | Webhook or OAuth | Choose webhook for simplicity, OAuth for stricter governance |

### 2.2 Event model selection

| Requirement | Use | Notes |
|---|---|---|
| React quickly to user actions | Online events | Delivery is async via queue; no retries |
| Guarantee recoverable sync | Offline events | Pull queue with `event.offline.get` and clear processed items |
| Hybrid wake-up + reliable fetch | `ONOFFLINEEVENT` + offline queue | Efficient and resilient |

### 2.3 REST version selection

| Need | Prefer |
|---|---|
| Stable broad coverage and SDK compatibility | REST v2 (`/rest/...`) |
| Unified response format, relations, OpenAPI endpoint | REST v3 (`/rest/api/...`) |

Important: official docs indicate SDKs may not fully support `/rest/api/` paths yet.

## 3. Auth, Identity, and Access

### 3.1 Incoming webhook

Webhook URL format:

```text
https://{portal}/rest/{user_id}/{webhook_code}/{method}
```

Key properties:
- bound to permissions of the user who created it,
- scopes configured at webhook creation time,
- no expiration by default (treat as long-lived secret),
- not suitable for broad marketplace distribution.

### 3.2 OAuth 2.0

Use for local and marketplace apps:
1. Redirect user to portal authorization endpoint with `client_id`.
2. Receive temporary `code` on `redirect_uri`.
3. Exchange `code` for `access_token` and `refresh_token` at `https://oauth.bitrix24.tech/oauth/token/`.
4. Refresh tokens on expiry.

Critical detail:
- authorization code lifetime is very short (30 seconds in docs), exchange immediately.

### 3.3 Effective permissions model

Request execution is constrained by:
1. auth mechanism (webhook or OAuth token),
2. granted scopes,
3. permissions of the acting Bitrix24 user.

If UI user cannot access entity X, API calls under that user context also fail.

### 3.4 Multi-tenant token and secret model

Never keep one global token or one global `application_token`.
Store credentials per tenant (portal/member) and per auth model.

Minimum schema:
- `tenant_id` (internal id),
- `member_id`,
- `domain`,
- `auth_mode` (`webhook` or `oauth`),
- `webhook_url` or OAuth token bundle,
- `application_token`,
- `scope`,
- `updated_at`.

Hard rules:
- resolve tenant from verified request context before calling Bitrix,
- use tenant-scoped encryption key or KMS envelope keying,
- rotate webhook/secret per tenant independently.

### 3.5 OAuth refresh race control (singleflight/lock)

In multi-worker systems, concurrent token refresh causes hard-to-debug auth flapping.
Use a lock keyed by tenant:
- lock key example: `b24:refresh:{tenant_id}`,
- only one worker calls refresh endpoint,
- others wait and then read updated tokens from storage.

Pseudo-flow:
1. request fails with `expired_token`/401,
2. attempt tenant lock acquisition,
3. if lock acquired: refresh token, persist, release lock,
4. if lock not acquired: wait briefly, reload token, retry once.

### 3.6 OAuth endpoint canonical source

Use `https://oauth.bitrix24.tech/oauth/token/` as the canonical OAuth token endpoint.
If you see `oauth.bitrix.info` in old snippets, treat it as legacy and verify against current official docs.

## 4. Request Patterns and Protocol

### 4.1 Endpoints

REST v2:
- Webhook: `https://{portal}/rest/{user_id}/{webhook}/{method}`
- OAuth: `https://{portal}/rest/{method}` with `"auth": "{access_token}"` in payload

REST v3:
- Webhook: `https://{portal}/rest/api/{user_id}/{webhook}/{method}`
- OAuth: `https://{portal}/rest/api/{method}` with `"auth": "{access_token}"`

### 4.2 Content and format

- Use HTTPS only.
- Prefer JSON request body for POST where supported.
- Default response format is JSON.

### 4.3 Example: webhook call

```bash
curl -X POST \
  -H "Content-Type: application/json" \
  -d '{"fields":{"TITLE":"Lead from AI agent"}}' \
  "https://{portal}/rest/{user_id}/{webhook}/crm.lead.add"
```

### 4.4 Example: OAuth call

```bash
curl -X POST \
  -H "Content-Type: application/json" \
  -d '{"fields":{"TITLE":"Lead from AI agent"},"auth":"{access_token}"}' \
  "https://{portal}/rest/crm.lead.add"
```

## 5. Scopes Strategy (Least Privilege)

Build scope list from required methods, not from guesswork.

Common scopes:
- `crm` for CRM methods,
- `task` for tasks (prefer this current scope; old `tasks*` scopes are legacy),
- `im`, `imbot`, `imopenlines` for chat/bot/open lines scenarios,
- `user` (`user_brief`, `user_basic`) for user data,
- `bizproc`, `catalog`, `sale`, `telephony`, etc. by module.

Failure signal for insufficient permissions:
- `insufficient_scope` or `INVALID_CREDENTIALS` depending on context.

## 6. High-Value Method Playbook

Use this as a practical starting set.

### 6.1 Core utility

- `user.current`
- `user.get`
- `department.get`

### 6.2 CRM (examples)

- `crm.lead.add`
- `crm.lead.list`
- `crm.lead.update`
- `crm.deal.add`
- `crm.deal.list`
- `crm.deal.update`

### 6.3 Tasks (examples)

- `tasks.task.add`
- `tasks.task.get`
- `tasks.task.list`
- `tasks.task.update`
- `tasks.task.complete`

### 6.4 Events and sync

- `event.bind`
- `event.get`
- `event.unbind`
- `event.offline.list`
- `event.offline.get`
- `event.offline.clear`
- `event.offline.error`

### 6.5 Dynamic event discovery (`events`)

Do not hardcode event catalogs for long-lived apps.
Use method `events` in app authorization context:
- `SCOPE` for module-specific events,
- `FULL=true` for broad inventory.

This reduces drift between environments (cloud/on-prem, app scopes, version differences).

### 6.6 Chat-bot integration constraints (high impact)

When implementing `imbot` flows, enforce these constraints:
- `imbot.command.register`: `COMMAND` must follow platform command format restrictions (no spaces/special chars).
- command localization payload must satisfy current platform validation rules.
- For multiple bot commands in one app, handler endpoint must be shared; route internally by event payload.
- `imbot.message.add` and `imbot.command.answer`: `ATTACH`, `KEYBOARD`, `MENU` have 30 KB limits each.
- `ONIMBOTMESSAGEADD`: auth tokens may be missing in some callbacks; keep previously stored app tokens.

### 6.7 Capability packs (thin skill model)

Keep runtime policy thin and expand by packs:
- `core`
- `comms`
- `automation`
- `collab`
- `content`
- `boards`
- `commerce`
- `services`
- `platform`
- `sites`
- `compliance`
- `diagnostics`

Companion docs in this skill:
- `references/packs.md`
- `references/catalog-core.md`
- `references/catalog-comms.md`
- `references/catalog-automation.md`
- `references/catalog-collab.md`
- `references/catalog-content.md`
- `references/catalog-boards.md`
- `references/catalog-commerce.md`
- `references/catalog-services.md`
- `references/catalog-platform.md`
- `references/catalog-sites.md`
- `references/catalog-compliance.md`
- `references/catalog-diagnostics.md`
- `references/chains-core.md`
- `references/chains-comms.md`
- `references/chains-automation.md`
- `references/chains-collab.md`
- `references/chains-content.md`
- `references/chains-boards.md`
- `references/chains-commerce.md`
- `references/chains-services.md`
- `references/chains-platform.md`
- `references/chains-sites.md`
- `references/chains-compliance.md`
- `references/chains-diagnostics.md`

## 7. `batch` Without Shooting Yourself in the Foot

`batch` lets you execute multiple method calls in one request.

Constraints and rules:
- max 50 commands per batch,
- nested `batch` calls are disallowed in modern REST versions,
- use `halt=1` for transactional-like stop-on-first-error behavior,
- for `cmd` URL fragments, apply proper URL encoding (can require double encoding in edge cases).

Template:

```json
{
  "halt": 1,
  "cmd": {
    "get_user": "user.current",
    "get_department": "department.get?ID=$result[get_user][UF_DEPARTMENT][0]"
  }
}
```

Response parsing checklist:
- `result.result` for successful command outputs,
- `result.result_error` for per-command errors,
- `result.result_total` and `result.result_next` for list pagination metadata,
- `time` and `result.result_time` for latency telemetry.

### 7.1 Pagination and full-sync safety

Do not stop after first page from `*.list` methods.
Always iterate until pagination cursor is exhausted.

Safe full-sync pattern:
1. initialize `start` (or equivalent cursor) to `0`,
2. request page with deterministic ordering,
3. append results,
4. continue while next cursor exists,
5. store checkpoint only after successful page persistence.

For large exports:
- split by date windows plus pagination,
- combine with `batch` only when you can still debug failures cleanly.

## 8. Limits and Throughput Engineering

### 8.1 Intensity limits (cloud)

Docs describe a leaky-bucket model with tariff-dependent parameters:
- Enterprise: drain ~5 req/s, block threshold ~250.
- Other plans: drain ~2 req/s, block threshold ~50.

On excess:
- HTTP `503`, error `QUERY_LIMIT_EXCEEDED`.

### 8.2 Resource/operating limits

Bitrix24 returns timing metadata under `time`.
For cloud, docs describe a method-level operating budget over a 10-minute window.
When exceeded, that method can be temporarily blocked.

Important fields:
- `time.operating`,
- `time.operating_reset_at`.

### 8.3 Backoff policy (recommended)

For transient overload (`503`, `QUERY_LIMIT_EXCEEDED`, `5xx`):
1. exponential backoff with jitter,
2. bounded retries,
3. circuit breaker on sustained overload.

Pseudo-policy:
- retry delays: `0.5s`, `1s`, `2s`, `4s`, `8s` + random jitter,
- cap total retries (for example, 5),
- log each retry with correlation id.

### 8.4 Distributed rate limiter for multi-worker deployments

Backoff alone is not enough when many workers share one portal quota.
Use a shared limiter (Redis/token bucket/leaky bucket) keyed by portal:
- limiter key example: `b24:rate:{domain}`,
- reserve token before call,
- release/adjust on response and error class.

Recommended behavior:
- soft budget below published threshold (for headroom),
- separate limits for heavy methods,
- dynamic slowdown after repeated `QUERY_LIMIT_EXCEEDED`.

## 9. Error Handling Matrix

| Error code | Typical reason | Action |
|---|---|---|
| `NO_AUTH_FOUND` | bad webhook/access token | verify secret/token source and env |
| `INVALID_CREDENTIALS` | user lacks permissions | adjust user role or run under correct account |
| `insufficient_scope` | missing scope | add scope and reinstall/reissue auth |
| `expired_token` | OAuth token expired | refresh via OAuth token endpoint |
| `QUERY_LIMIT_EXCEEDED` | request burst too high | backoff, queue, batch optimization |
| `ERROR_BATCH_LENGTH_EXCEEDED` | oversized batch payload | split batch |
| `ERROR_BATCH_METHOD_NOT_ALLOWED` | disallowed method in batch | call method directly |
| `OVERLOAD_LIMIT` | manual overload block | escalate to Bitrix24 support |
| `ACCESS_DENIED` | non-commercial plan limits | verify portal plan/subscription |
| `PAYMENT_REQUIRED` | app/payment status issue | verify subscription and app status |

## 10. Events: Reliability Patterns

### 10.1 Online events

Properties:
- asynchronous delivery via Bitrix queue server,
- can arrive with delay,
- no retry on failed handler response.

Implication:
- do not treat online event delivery as guaranteed exactly-once flow.

### 10.2 Offline events

Offline events are queue records consumed by your app.

Reliable pattern:
1. call `event.offline.get` with `clear=0`,
2. process batch,
3. call `event.offline.clear` with `process_id` (and optional message ids),
4. on processing failure, report via `event.offline.error` as needed.

Poison-message handling:
- keep bounded retry count per event/object key,
- after retry budget exhaustion, move item to DLQ,
- continue pipeline instead of blocking entire sync loop.

Minimum DLQ record:
- tenant/domain,
- event name,
- object id,
- payload hash,
- last error code/message,
- retry count,
- first_seen/last_seen timestamps.

Benefits:
- deduplicated object-level changes in queue,
- better control for sync pipelines.

### 10.3 Avoiding feedback loops

When your integration updates Bitrix after receiving Bitrix-originated changes, use `auth_connector` where supported:
- bind offline handler with `auth_connector`,
- send modifying calls with the same connector,
- this suppresses self-originated event noise.

Docs note tariff constraints for parts of this mechanism (for example, Pro+ conditions).

### 10.4 Event handler security

Always validate `application_token` against value stored at install time.
This is critical especially for uninstall callbacks where OAuth auth data may not be usable.

### 10.5 Installation completion gate (`installFinish`)

For apps with UI/install wizard flow:
- `event.bind`/placements may appear successful before finalization,
- but event delivery and app UI behavior can stay blocked until installation is finished.

Use `installFinish` from the install page flow where required and verify with `app.info`.

## 11. Security Hardening Checklist

- Store webhook URLs and OAuth secrets in secret manager/env, never in frontend bundles.
- Enforce TLS.
- Mask secrets in logs.
- Rotate compromised webhook immediately.
- Verify `application_token` on each event callback.
- Validate callback source using signed/token checks and strict parsing.
- Deny destructive operations without explicit user confirmation and audit trail.

For on-prem/networked installations, account for required outbound/inbound access:
- `oauth.bitrix24.tech`,
- Bitrix24 developer/market infrastructure domains listed in your official deployment docs,
- dynamic webhook source IP list from the official Bitrix24 webhook IP feed endpoint documented for your installation.

Operational note:
- some third-party guides cite other IP feed URLs; prefer the URL documented in official Bitrix24 network-access docs.

## 12. AI-Agent Design Patterns for Bitrix24

### 12.1 Recommended role split

- Planner: chooses methods, scopes, and fallback plan.
- Executor: performs API calls with retries, token refresh, and rate controls.
- Reconciler: handles offline sync queue and idempotent replay.

### 12.2 Write safety protocol

Before mutating operations:
1. fetch current object (`get/list`) and validate preconditions,
2. compute intended delta,
3. (optional but recommended) ask for confirmation if destructive/high-impact,
4. execute update,
5. re-read object to verify final state.

Add optimistic concurrency where possible:
- compare last known update timestamp/version before write,
- if object changed since read, abort and re-plan update,
- never blindly overwrite fields from stale snapshots.

### 12.3 Idempotency approach

Bitrix methods may not provide generic idempotency keys.
Implement idempotency in your service layer:
- external operation id,
- dedup table with TTL,
- replay-safe update semantics.

### 12.4 Observability minimum

Log fields per request:
- `portal`,
- `method`,
- `auth_mode` (`webhook`/`oauth`),
- `attempt`,
- `duration_ms`,
- `http_status`,
- `error_code`,
- entity id(s),
- correlation id.

Track SLO metrics:
- success rate per method,
- p95 latency,
- rate-limit incidents,
- token refresh failures,
- event lag and queue depth.

### 12.5 Policy enforcement layer (method allowlist)

AI agents must call Bitrix only through a policy gateway.
Enforce:
- method allowlist per tenant and environment,
- optional denylist for destructive endpoints,
- parameter validation (required/forbidden fields),
- confirmation gate for dangerous actions.

Example policy classes:
- `read_only`: only `*.get`, `*.list`, `user.current`,
- `crm_writer`: allow CRM create/update but block delete,
- `admin_ops`: explicit manual approval required.

## 13. REST 3.0 for Agentic Integrations

Highlights:
- endpoint prefix `/rest/api/`,
- unified result/error shape,
- relation selection in response,
- OpenAPI endpoint (`documentation` / `rest.documentation.openapi`).

Practical value for agents:
- simpler parsing logic,
- fewer follow-up calls for related entities,
- easier automatic tool generation from OpenAPI.

Adoption strategy:
1. prefer v3 where method exists,
2. use v2 fallback for unsupported areas,
3. isolate transport layer so version switch is configuration-driven.

## 14. Production Runbook Templates

### 14.1 Health check flow

1. `user.current` smoke test.
2. one read call in each critical module (`crm`, `task`, etc.).
3. one small write in sandbox/test entity.
4. event callback probe endpoint validation.
5. offline queue poll + clear cycle test.

### 14.2 Retry wrapper pseudocode (TypeScript)

```ts
async function callBitrixWithRetry(callFn: () => Promise<any>) {
  const maxAttempts = 5;
  for (let attempt = 1; attempt <= maxAttempts; attempt++) {
    try {
      return await callFn();
    } catch (err: any) {
      const code = err?.error || err?.code;
      const retryable = code === "QUERY_LIMIT_EXCEEDED" || err?.status >= 500;
      if (!retryable || attempt === maxAttempts) throw err;
      const base = 500 * Math.pow(2, attempt - 1);
      const jitter = Math.floor(Math.random() * 250);
      await new Promise((r) => setTimeout(r, base + jitter));
    }
  }
}
```

### 14.3 Event callback skeleton (Node.js/Express)

```js
app.post("/bitrix/events", express.urlencoded({ extended: true }), (req, res) => {
  const event = req.body?.event;
  const auth = req.body?.auth || {};
  const appToken = auth.application_token;
  const memberId = auth.member_id;

  const tenant = tenantStore.findByMemberId(memberId);
  if (!tenant) {
    return res.status(404).json({ ok: false, reason: "unknown_tenant" });
  }

  if (!appToken || appToken !== tenant.applicationToken) {
    return res.status(403).json({ ok: false, reason: "invalid_application_token" });
  }

  // enqueue event for async processing
  queue.push({ tenantId: tenant.id, event, payload: req.body });
  return res.json({ ok: true });
});
```

### 14.4 Offline sync loop skeleton

```text
loop:
  batch = event.offline.get(clear=0)
  if empty -> sleep
  process every item idempotently with retry budget
  if retries exhausted -> move to DLQ
  on success -> event.offline.clear(process_id)
  on failure -> event.offline.error(...) and retry policy
```

### 14.5 OAuth refresh lock skeleton

```text
on request failure with expired token:
  if acquire(lock: tenant_refresh_lock):
    refreshed = oauth.refresh(refresh_token)
    save refreshed tokens
    release lock
  else:
    wait short delay
    reload tokens from store
  retry request once with latest token
```

## 15. Common Failure Modes and Fixes

1. Agent writes from frontend with webhook:
- Fix: move Bitrix calls to backend only.

2. Random 403 despite valid token:
- Fix: re-check user rights and scope grants separately.

3. Event losses under high burst:
- Fix: do not rely on online events only; shift to offline queue model.

4. Slow sync jobs timing out:
- Fix: reduce per-request payload, use list methods and controlled batch, honor operating limits.

5. Self-triggered infinite update loops:
- Fix: use `auth_connector` strategy and state-diff guard.

## 16. Recommended Build Sequence for New Integrations

1. Define business operations and required entities.
2. Map operations to exact Bitrix methods.
3. Derive minimal scopes.
4. Choose auth model.
5. Implement resilient API client (retry, refresh, metrics).
6. Add write safety protocol.
7. Add events/offline sync pipeline.
8. Add audit logs and dashboards.
9. Run load tests respecting limit model.
10. Roll out gradually with feature flags.

## 17. Contract Test Checklist

Run these tests before production rollout:

1. Auth isolation:
- tenant A token cannot access tenant B routes/state.

2. OAuth refresh race:
- N parallel expired-token requests produce one refresh call.

3. Scope enforcement:
- method outside allowlist is blocked before hitting Bitrix.

4. Pagination completeness:
- full-sync test fixture returns expected total count across pages.

5. Rate limit behavior:
- synthetic burst triggers limiter slowdown, not cascading failures.

6. Offline event reliability:
- crash after `event.offline.get(clear=0)` does not lose events.

7. DLQ flow:
- poison event lands in DLQ after bounded retries and does not block queue.

8. Idempotent writes:
- replayed command does not create duplicate side effects.

9. Observability:
- logs include tenant id, method, status, error code, correlation id.

## 18. Scripts Included in This Skill

- `scripts/bitrix24_client.py`:
  HTTP client with webhook/OAuth support, retries, and token-refresh hook.
- `scripts/offline_sync_worker.py`:
  Offline events worker with bounded retries, DLQ output, and safe clear flow.

Use them as a baseline; adapt storage, queues, and locks to your runtime.

## 19. Primary Sources

- Main docs repository: https://github.com/bitrix24/b24restdocs
- First call and webhook basics: https://github.com/bitrix24/b24restdocs/blob/main/first-steps/first-rest-api-call.md
- Access and scopes overview: https://github.com/bitrix24/b24restdocs/blob/main/first-steps/access-to-rest-api.md
- OAuth protocol: https://github.com/bitrix24/b24restdocs/blob/main/settings/oauth/index.md
- Limits and throttling: https://github.com/bitrix24/b24restdocs/blob/main/limits.md
- General call principles: https://github.com/bitrix24/b24restdocs/blob/main/settings/how-to-call-rest-api/general-principles.md
- Batch: https://github.com/bitrix24/b24restdocs/blob/main/settings/how-to-call-rest-api/batch.md
- System errors: https://github.com/bitrix24/b24restdocs/blob/main/_includes/system-errors.md
- Events overview: https://github.com/bitrix24/b24restdocs/blob/main/api-reference/events/index.md
- Event bind: https://github.com/bitrix24/b24restdocs/blob/main/api-reference/events/event-bind.md
- Offline events: https://github.com/bitrix24/b24restdocs/blob/main/api-reference/events/offline-events.md
- Event handler security: https://github.com/bitrix24/b24restdocs/blob/main/api-reference/events/safe-event-handlers.md
- REST 3.0 overview: https://github.com/bitrix24/b24restdocs/blob/main/api-reference/rest-v3/index.md
- Scopes list: https://github.com/bitrix24/b24restdocs/blob/main/api-reference/scopes/permissions.md
- Network access: https://github.com/bitrix24/b24restdocs/blob/main/settings/cloud-and-on-premise/network-access.md
- MCP for Bitrix24 docs access:
  - https://github.com/bitrix24/b24restdocs/blob/main/sdk/mcp.md

## 20. Notes About External Recommendations

When importing guidance from blogs/chats/slides:
- verify OAuth/token endpoint hostnames against official docs,
- verify webhook source IP feed URL against official docs,
- treat chat-bot pages marked as "docs are being updated" as useful but validate on live methods/events,
- avoid assuming non-Bitrix "skills.md" fields are supported by this Codex skill runtime.

### references/catalog-automation.md

# Catalog: automation

Scope: business process execution, robots, workflow templates.

| Method | Risk | Docs |
|---|---|---|
| `bizproc.workflow.start` | write | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/bizproc/bizproc-workflow-start.md |
| `bizproc.workflow.terminate` | destructive | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/bizproc/bizproc-workflow-terminate.md |
| `bizproc.workflow.kill` | destructive | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/bizproc/bizproc-workflow-kill.md |
| `bizproc.task.list` | read | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/bizproc/bizproc-task/bizproc-task-list.md |
| `bizproc.task.complete` | write | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/bizproc/bizproc-task/bizproc-task-complete.md |
| `bizproc.robot.list` | read | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/bizproc/bizproc-robot/bizproc-robot-list.md |
| `bizproc.robot.add` | write | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/bizproc/bizproc-robot/bizproc-robot-add.md |
| `bizproc.robot.update` | write | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/bizproc/bizproc-robot/bizproc-robot-update.md |
| `bizproc.workflow.template.list` | read | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/bizproc/template/bizproc-workflow-template-list.md |
| `bizproc.workflow.template.update` | write | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/bizproc/template/bizproc-workflow-template-update.md |

### references/catalog-boards.md

# Catalog: boards

Scope: scrum and board methods.

| Method | Risk | Docs |
|---|---|---|
| `tasks.api.scrum.sprint.list` | read | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/sonet-group/scrum/sprint/tasks-api-scrum-sprint-list.md |
| `tasks.api.scrum.sprint.add` | write | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/sonet-group/scrum/sprint/tasks-api-scrum-sprint-add.md |
| `tasks.api.scrum.sprint.start` | write | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/sonet-group/scrum/sprint/tasks-api-scrum-sprint-start.md |
| `tasks.api.scrum.sprint.complete` | write | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/sonet-group/scrum/sprint/tasks-api-scrum-sprint-complete.md |
| `tasks.api.scrum.kanban.getStages` | read | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/sonet-group/scrum/kanban/tasks-api-scrum-kanban-get-stages.md |
| `tasks.api.scrum.kanban.addTask` | write | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/sonet-group/scrum/kanban/tasks-api-scrum-kanban-add-task.md |
| `tasks.api.scrum.kanban.deleteTask` | destructive | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/sonet-group/scrum/kanban/tasks-api-scrum-kanban-delete-task.md |
| `tasks.api.scrum.epic.list` | read | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/sonet-group/scrum/epic/tasks-api-scrum-epic-list.md |
| `tasks.api.scrum.epic.add` | write | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/sonet-group/scrum/epic/tasks-api-scrum-epic-add.md |
| `tasks.api.scrum.backlog.add` | write | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/sonet-group/scrum/backlog/tasks-api-scrum-backlog-add.md |

### references/catalog-collab.md

# Catalog: collab

Scope: workgroups and collaboration streams.

| Method | Risk | Docs |
|---|---|---|
| `sonet_group.list` | read | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/sonet-group/socialnetwork-api-workgroup-list.md |
| `sonet_group.get` | read | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/sonet-group/sonet-group-get.md |
| `sonet_group.create` | write | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/sonet-group/sonet-group-create.md |
| `sonet_group.update` | write | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/sonet-group/sonet-group-update.md |
| `sonet_group.delete` | destructive | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/sonet-group/sonet-group-delete.md |
| `log.blogpost.add` | write | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/log/log-blogpost-add.md |
| `log.blogpost.update` | write | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/log/log-blogpost-update.md |
| `log.blogpost.delete` | destructive | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/log/log-blogpost-delete.md |
| `log.blogcomment.add` | write | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/log/blogcomment/log-blogcomment-add.md |
| `log.blogcomment.delete` | destructive | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/log/blogcomment/log-blogcomment-delete.md |

### references/catalog-commerce.md

# Catalog: commerce

Scope: sales and catalog operations.

| Method | Risk | Docs |
|---|---|---|
| `sale.order.list` | read | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/sale/order/sale-order-list.md |
| `sale.order.add` | write | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/sale/order/sale-order-add.md |
| `sale.order.update` | write | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/sale/order/sale-order-update.md |
| `sale.payment.list` | read | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/sale/payment/sale-payment-list.md |
| `sale.payment.add` | write | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/sale/payment/sale-payment-add.md |
| `sale.delivery.getlist` | read | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/sale/delivery/delivery/sale-delivery-get-list.md |
| `catalog.product.list` | read | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/catalog/product/catalog-product-list.md |
| `catalog.product.add` | write | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/catalog/product/catalog-product-add.md |
| `catalog.product.update` | write | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/catalog/product/catalog-product-update.md |
| `catalog.price.list` | read | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/catalog/price/catalog-price-list.md |
| `catalog.price.add` | write | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/catalog/price/catalog-price-add.md |

### references/catalog-comms.md

# Catalog: comms

Scope: chats, chat-bots, messaging, telephony.

| Method | Risk | Docs |
|---|---|---|
| `im.message.add` | write | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/chats/messages/im-message-add.md |
| `im.message.update` | write | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/chats/messages/im-message-update.md |
| `im.message.delete` | destructive | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/chats/messages/im-message-delete.md |
| `im.dialog.messages.get` | read | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/chats/messages/im-dialog-messages-get.md |
| `imbot.register` | write | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/chat-bots/imbot-register.md |
| `imbot.command.register` | write | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/chat-bots/commands/imbot-command-register.md |
| `imbot.command.answer` | write | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/chat-bots/commands/imbot-command-answer.md |
| `telephony.externalCall.register` | write | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/telephony/telephony-external-call-register.md |
| `telephony.externalCall.finish` | write | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/telephony/telephony-external-call-finish.md |
| `messageservice.sender.list` | read | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/messageservice/messageservice-sender-list.md |
| `imconnector.list` | read | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/imopenlines/imconnector/imconnector-list.md |
| `mailservice.list` | read | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/mailservice/mailservice-list.md |

Event docs:
- https://github.com/bitrix24/b24restdocs/blob/main/api-reference/chat-bots/messages/events/on-imbot-message-add.md
- https://github.com/bitrix24/b24restdocs/blob/main/api-reference/chat-bots/commands/events/on-im-command-add.md

### references/catalog-compliance.md

# Catalog: compliance

Scope: consents and signed document tails.

| Method | Risk | Docs |
|---|---|---|
| `userconsent.agreement.list` | read | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/user-consent/user-consent-agreement-list.md |
| `userconsent.agreement.text` | read | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/user-consent/user-consent-agreement-text.md |
| `userconsent.consent.add` | write | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/user-consent/user-consent-consent-add.md |
| `sign.b2e.personal.tail` | read | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/sign/sign-b2e-personal-tail.md |
| `sign.b2e.mysafe.tail` | read | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/sign/sign-b2e-mysafe-tail.md |

### references/catalog-content.md

# Catalog: content

Scope: file and document operations.

| Method | Risk | Docs |
|---|---|---|
| `disk.storage.getlist` | read | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/disk/storage/disk-storage-get-list.md |
| `disk.storage.getchildren` | read | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/disk/storage/disk-storage-get-children.md |
| `disk.folder.getchildren` | read | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/disk/folder/disk-folder-get-children.md |
| `disk.folder.addsubfolder` | write | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/disk/folder/disk-folder-add-subfolder.md |
| `disk.folder.uploadfile` | write | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/disk/folder/disk-folder-upload-file.md |
| `disk.file.get` | read | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/disk/file/disk-file-get.md |
| `disk.file.copyto` | write | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/disk/file/disk-file-copy-to.md |
| `disk.file.moveto` | write | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/disk/file/disk-file-move-to.md |
| `disk.file.delete` | destructive | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/disk/file/disk-file-delete.md |
| `documentgenerator.document.add` | write | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/document-generator/document-generator-document-add.md |

### references/catalog-core.md

# Catalog: core

Scope: baseline CRM/tasks/events operations.

| Method | Risk | Docs |
|---|---|---|
| `user.current` | read | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/user/user-current.md |
| `user.get` | read | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/user/user-get.md |
| `department.get` | read | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/departments/department-get.md |
| `crm.lead.add` | write | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/crm/leads/crm-lead-add.md |
| `crm.lead.list` | read | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/crm/leads/crm-lead-list.md |
| `crm.lead.update` | write | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/crm/leads/crm-lead-update.md |
| `crm.deal.add` | write | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/crm/deals/crm-deal-add.md |
| `crm.deal.list` | read | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/crm/deals/crm-deal-list.md |
| `crm.deal.update` | write | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/crm/deals/crm-deal-update.md |
| `tasks.task.add` | write | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/tasks/tasks-task-add.md |
| `tasks.task.list` | read | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/tasks/tasks-task-list.md |
| `tasks.task.update` | write | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/tasks/tasks-task-update.md |
| `tasks.task.complete` | write | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/tasks/tasks-task-complete.md |
| `event.bind` | write | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/events/event-bind.md |
| `event.get` | read | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/events/event-get.md |
| `event.unbind` | destructive | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/events/event-unbind.md |
| `event.offline.list` | read | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/events/event-offline-list.md |
| `event.offline.get` | read | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/events/event-offline-get.md |
| `event.offline.clear` | destructive | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/events/event-offline-clear.md |
| `event.offline.error` | write | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/events/event-offline-error.md |
| `batch` | mixed | https://github.com/bitrix24/b24restdocs/blob/main/settings/how-to-call-rest-api/batch.md |

### references/catalog-diagnostics.md

# Catalog: diagnostics

Scope: runtime compatibility and permission diagnostics.

| Method | Risk | Docs |
|---|---|---|
| `method.get` | read | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/common/system/method-get.md |
| `methods` | read | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/common/system/methods.md |
| `events` | read | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/events/events.md |
| `scope` | read | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/common/system/scope.md |
| `feature.get` | read | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/common/system/feature-get.md |
| `server.time` | read | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/common/system/server-time.md |

### references/catalog-platform.md

# Catalog: platform

Scope: AI engines, entity storage, and biconnector layer.

| Method | Risk | Docs |
|---|---|---|
| `ai.engine.list` | read | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/ai/ai-engine-list.md |
| `ai.engine.register` | write | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/ai/ai-engine-register.md |
| `ai.engine.unregister` | destructive | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/ai/ai-engine-unregister.md |
| `entity.get` | read | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/entity/entities/entity-get.md |
| `entity.add` | write | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/entity/entities/entity-add.md |
| `entity.update` | write | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/entity/entities/entity-update.md |
| `entity.item.get` | read | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/entity/items/entity-item-get.md |
| `entity.item.add` | write | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/entity/items/entity-item-add.md |
| `biconnector.source.list` | read | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/biconnector/source/biconnector-source-list.md |
| `biconnector.source.add` | write | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/biconnector/source/biconnector-source-add.md |
| `biconnector.connector.list` | read | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/biconnector/connector/biconnector-connector-list.md |

### references/catalog-services.md

# Catalog: services

Scope: booking, calendar, and time-management.

| Method | Risk | Docs |
|---|---|---|
| `booking.v1.booking.list` | read | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/booking/booking/booking-v1-booking-list.md |
| `booking.v1.booking.add` | write | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/booking/booking/booking-v1-booking-add.md |
| `booking.v1.booking.update` | write | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/booking/booking/booking-v1-booking-update.md |
| `booking.v1.resource.list` | read | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/booking/resource/booking-v1-resource-list.md |
| `calendar.event.get` | read | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/calendar/calendar-event/calendar-event-get.md |
| `calendar.event.add` | write | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/calendar/calendar-event/calendar-event-add.md |
| `calendar.event.update` | write | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/calendar/calendar-event/calendar-event-update.md |
| `calendar.section.get` | read | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/calendar/calendar-section-get.md |
| `timeman.status` | read | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/timeman/base/timeman-status.md |
| `timeman.open` | write | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/timeman/base/timeman-open.md |
| `timeman.close` | write | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/timeman/base/timeman-close.md |

### references/catalog-sites.md

# Catalog: sites

Scope: landing pages and sites.

| Method | Risk | Docs |
|---|---|---|
| `landing.site.getList` | read | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/landing/site/landing-site-get-list.md |
| `landing.site.add` | write | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/landing/site/landing-site-add.md |
| `landing.site.update` | write | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/landing/site/landing-site-update.md |
| `landing.site.delete` | destructive | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/landing/site/landing-site-delete.md |
| `landing.landing.getList` | read | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/landing/page/methods/landing-landing-get-list.md |
| `landing.landing.add` | write | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/landing/page/methods/landing-landing-add.md |
| `landing.landing.update` | write | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/landing/page/methods/landing-landing-update.md |
| `landing.landing.delete` | destructive | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/landing/page/methods/landing-landing-delete.md |
| `landing.block.getList` | read | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/landing/block/methods/landing-block-get-list.md |
| `landing.block.addCard` | write | https://github.com/bitrix24/b24restdocs/blob/main/api-reference/landing/block/methods/landing-block-add-card.md |

### references/chains-automation.md

# Chains: automation

## 1) Start workflow from CRM event

1. `event.bind` on deal/lead update
2. `bizproc.workflow.start`
3. Track state through workflow/task methods

## 2) Robot configuration rollout

1. `bizproc.robot.list`
2. `bizproc.robot.add` or `bizproc.robot.update`
3. Validate on test entity before broader rollout

## 3) Controlled stop path

1. Read active workflow identifiers
2. `bizproc.workflow.terminate` for normal stop
3. `bizproc.workflow.kill` only for emergency cleanup

### references/chains-boards.md

# Chains: boards

## 1) Sprint kickoff

1. `tasks.api.scrum.sprint.add`
2. `tasks.api.scrum.sprint.start`
3. `tasks.api.scrum.kanban.getStages`

## 2) Backlog to sprint move

1. `tasks.api.scrum.backlog.get`
2. `tasks.api.scrum.kanban.addTask`
3. `tasks.api.scrum.task.update`

## 3) Sprint completion

1. `tasks.api.scrum.sprint.complete`
2. `tasks.api.scrum.epic.list`
3. Export final status to reporting storage

### references/chains-collab.md

# Chains: collab

## 1) Workgroup provisioning

1. `sonet_group.create`
2. `sonet_group.update`
3. Persist group mapping in your app store

## 2) Feed post lifecycle

1. `log.blogpost.add`
2. `log.blogcomment.add`
3. `log.blogpost.update` when status changes

## 3) Controlled cleanup

1. `sonet_group.get` and dependency checks
2. `sonet_group.delete` only with explicit destructive confirmation

### references/chains-commerce.md

# Chains: commerce

## 1) Order intake to payment

1. `sale.order.add`
2. `sale.payment.add`
3. `sale.order.update` (status/metadata)

## 2) Product and price sync

1. `catalog.product.list`
2. `catalog.price.list`
3. `catalog.product.update` or `catalog.price.add`

## 3) Delivery assignment

1. `sale.delivery.getlist`
2. choose delivery service id
3. update order shipment/payment context

### references/chains-comms.md

# Chains: comms

## 1) Chat notification from CRM trigger

1. `event.bind` on CRM update
2. Build message text in worker
3. `im.message.add` to target dialog

## 2) Chat-bot command loop

1. `imbot.register`
2. `imbot.command.register`
3. Handle `ONIMCOMMANDADD`
4. `imbot.command.answer`

## 3) Telephony record flow

1. `telephony.externalCall.register`
2. `telephony.externalCall.finish`
3. Optional record/transcription attach methods

### references/chains-compliance.md

# Chains: compliance

## 1) Consent capture flow

1. `userconsent.agreement.list`
2. `userconsent.agreement.text`
3. `userconsent.consent.add`

## 2) Signed documents tail monitor

1. `sign.b2e.personal.tail`
2. `sign.b2e.mysafe.tail`
3. persist checkpoints for periodic polling

### references/chains-content.md

# Chains: content

## 1) Upload file to process folder

1. `disk.storage.getlist`
2. `disk.folder.getchildren`
3. `disk.folder.uploadfile`
4. Store resulting file ID in CRM/task entity

## 2) Versioned replacement flow

1. `disk.file.get`
2. `disk.file.uploadversion`
3. Keep previous version reference for rollback

## 3) Move-and-archive pattern

1. `disk.file.moveto`
2. `disk.file.copyto` for backup
3. `disk.file.delete` only with explicit destructive confirmation

### references/chains-core.md

# Chains: core

## 1) Lead intake and qualification

1. `crm.lead.add`
2. `crm.lead.list` (verify/lookup duplicates)
3. `crm.lead.update` (score, owner, comment)

Guardrails:
- use `--confirm-write`
- keep deterministic `filter` for list checks

## 2) Deal change to task assignment

1. `crm.deal.list` with stage filter
2. `tasks.task.add` linked to deal context
3. `crm.deal.update` with task reference

## 3) Event bootstrap for reliable sync

1. `event.bind` for chosen CRM event
2. `event.offline.list`
3. `event.offline.get` with safe processing
4. `event.offline.clear` only after successful persist

### references/chains-diagnostics.md

# Chains: diagnostics

## 1) Method compatibility check

1. `method.get` with target method name.
2. If unavailable, call `scope` and compare with required scopes.
3. Use `methods` to inspect environment-specific method surface.

## 2) Event capability check

1. `feature.get` to verify offline-events support in current context.
2. `events` to fetch currently available events.
3. Continue with `event.bind` only when event appears in catalog and scope is valid.

## 3) Runtime sanity check

1. `server.time` to validate endpoint latency and clock response.
2. `user.current` from `core` pack to validate auth context.

### references/chains-platform.md

# Chains: platform

## 1) Custom storage flow

1. `entity.add`
2. `entity.item.add`
3. `entity.item.get`

## 2) Biconnector source rollout

1. `biconnector.source.list`
2. `biconnector.source.add`
3. `biconnector.connector.list`

## 3) AI engine registration

1. `ai.engine.list`
2. `ai.engine.register`
3. `ai.engine.unregister` only for controlled cleanup

### references/chains-services.md

# Chains: services

## 1) Booking lifecycle

1. `booking.v1.resource.list`
2. `booking.v1.booking.add`
3. `booking.v1.booking.update`

## 2) Calendar event orchestration

1. `calendar.section.get`
2. `calendar.event.add`
3. `calendar.event.update` or `calendar.event.get`

## 3) Workday automation

1. `timeman.status`
2. `timeman.open`
3. `timeman.close`

### references/chains-sites.md

# Chains: sites

## 1) Site and page bootstrap

1. `landing.site.add`
2. `landing.landing.add`
3. `landing.block.getList`

## 2) Content update flow

1. `landing.landing.getList`
2. `landing.landing.update`
3. optional block-level card update methods

## 3) Controlled cleanup

1. `landing.landing.getList`
2. validate dependencies/publication state
3. `landing.landing.delete` or `landing.site.delete` with destructive confirmation

### references/packs.md

# Capability Packs

This skill stays thin by default and expands safely via packs.

## Token-Efficient Loading Order

Use this exact order:

1. Open this file (`packs.md`).
2. Open one `catalog-<pack>.md`.
3. Open `chains-<pack>.md` only if workflow detail is needed.
4. Open `bitrix24.md` only for protocol-level troubleshooting.

Context budget:

- default: max 2 files before first action,
- max 1 active pack unless task explicitly spans multiple domains,
- keep `core` as default pack.

## Packs

- `core`: crm + tasks.task + user + events + batch
- `comms`: chats, chat-bots, notifications, telephony
- `automation`: bizproc, robots, workflow templates
- `collab`: workgroups, social feed, collaboration layer
- `content`: disk/files/document flows
- `boards`: scrum/board flows
- `commerce`: orders, payments, deliveries, product catalog
- `services`: booking, calendar, time-management
- `platform`: ai, entity storage, biconnector data layer
- `sites`: landing/site/page operations
- `compliance`: user consents and sign-b2e document tails
- `diagnostics`: method availability, scopes, features, event catalog checks

## Runtime usage

- Default pack: `core`
- Add packs for a call: `--packs core,comms`
- Set global packs: `B24_PACKS="core,commerce"`
- Disable packs and use only explicit allowlist: `--packs none --method-allowlist 'user.*'`

## Design rules for new pack entries

1. Add only frequent methods.
2. Keep high-risk write methods explicit and documented.
3. Include at least one read-first chain before write chain.
4. Link every method to official docs.
5. Keep each catalog short; move detail to chains.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "vrtalex",
  "slug": "bitrix24-apiskill",
  "displayName": "Bitrix24 Skill",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771095418045,
    "commit": "https://github.com/openclaw/skills/commit/243baec49b3a84a0c6af44f75ff5dbdee7099e53"
  },
  "history": []
}
```

### agents/openai.yaml

```yaml
interface:
  display_name: "Bitrix24 Agent"
  short_description: "Bitrix24 REST with modular capability packs for AI agents"
  default_prompt: "Help me build or debug a robust Bitrix24 integration for AI agents using correct auth, scopes, modular packs, retries, and reliable event handling."
```

### scripts/bitrix24_client.py

```python
#!/usr/bin/env python3
"""Bitrix24 REST client baseline for skills/bitrix24-agent.

Features:
- webhook and OAuth auth modes,
- REST v2 and REST v3 URL support,
- retry with jitter for transient failures,
- optional OAuth refresh callback with thread-safe locking,
- optional shared limiter hook,
- circuit breaker for fatal errors,
- secrets masking in output,
- pagination and batch helpers.
"""

from __future__ import annotations

import argparse
import fnmatch
import hashlib
import hmac
import json
import os
import pathlib
import random
import re
import sys
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
import uuid
from dataclasses import dataclass, field
from typing import Any, Callable, Dict, Iterator, List, Optional, Sequence, Set, Tuple

try:
    import fcntl
except ImportError:  # pragma: no cover
    fcntl = None  # type: ignore[assignment]

# Maximum backoff delay in milliseconds to prevent overflow
MAX_BACKOFF_MS = 30_000

# Secrets patterns to mask in output
_SECRETS_PATTERNS = [
    re.compile(r'"(access_token|refresh_token|auth|webhook_code|client_secret)"\s*:\s*"[^"]*"', re.IGNORECASE),
    re.compile(r'(access_token|refresh_token|auth)=[^&\s"]+', re.IGNORECASE),
]

# Fatal error codes that should not be retried
FATAL_ERROR_CODES: Set[str] = frozenset({
    "WRONG_AUTH_TYPE",
    "insufficient_scope",
    "INVALID_CREDENTIALS",
    "NO_AUTH_FOUND",
    "METHOD_NOT_FOUND",
    "ERROR_METHOD_NOT_FOUND",
    "INVALID_REQUEST",
    "ACCESS_DENIED",
    "PAYMENT_REQUIRED",
})

DEFAULT_METHOD_ALLOWLIST: Tuple[str, ...] = (
    # Base allowlist is intentionally narrow; packs expand it.
    "batch",
)

PACK_METHOD_ALLOWLIST: Dict[str, Tuple[str, ...]] = {
    "core": (
        "batch",
        "user.*",
        "department.*",
        "crm.*",
        "tasks.task.*",
        "task.*",
        "event.*",
    ),
    "comms": (
        "im.*",
        "imbot.*",
        "imopenlines.*",
        "imconnector.*",
        "messageservice.*",
        "mailservice.*",
        "telephony.*",
    ),
    "automation": (
        "bizproc.*",
        "crm.automation.*",
        "lists.*",
    ),
    "collab": (
        "sonet_group.*",
        "socialnetwork.*",
        "log.*",
        "calendar.*",
        "vote.*",
    ),
    "content": (
        "disk.*",
        "file.*",
        "files.*",
        "documentgenerator.*",
    ),
    "boards": (
        "tasks.api.scrum.*",
        "tasks.scrum.*",
    ),
    "commerce": (
        "sale.*",
        "catalog.*",
    ),
    "services": (
        "booking.*",
        "calendar.*",
        "timeman.*",
    ),
    "platform": (
        "entity.*",
        "biconnector.*",
        "ai.*",
    ),
    "sites": (
        "landing.*",
    ),
    "compliance": (
        "userconsent.*",
        "sign.*",
    ),
    "diagnostics": (
        "method.get",
        "methods",
        "events",
        "feature.get",
        "scope",
        "server.time",
    ),
}

DEFAULT_PACKS: Tuple[str, ...] = ("core",)

METHOD_NAME_SCHEMA: Dict[str, Any] = {
    "type": "string",
    "pattern": r"^[a-z0-9_]+(?:\.[a-z0-9_]+)*$",
    "minLength": 3,
}

GENERIC_PARAMS_SCHEMA: Dict[str, Any] = {
    "type": "object",
    "additionalProperties": True,
}

BATCH_PARAMS_SCHEMA: Dict[str, Any] = {
    "type": "object",
    "required": ["cmd"],
    "additionalProperties": True,
    "properties": {
        "cmd": {
            "type": "object",
            "minProperties": 1,
            "maxProperties": 50,
            "additionalProperties": {"type": "string"},
        },
        "halt": {
            "anyOf": [
                {"type": "boolean"},
                {"type": "integer", "enum": [0, 1]},
            ]
        },
    },
}

EVENT_OFFLINE_GET_SCHEMA: Dict[str, Any] = {
    "type": "object",
    "additionalProperties": True,
    "properties": {
        "clear": {
            "anyOf": [
                {"type": "integer", "enum": [0, 1]},
                {"type": "string", "enum": ["0", "1"]},
            ]
        }
    },
}

WRITE_METHOD_RE = re.compile(r"(?:^|\.)(add|update|set|register|bind|import|complete|start|stop|move|clear)$")
DESTRUCTIVE_METHOD_RE = re.compile(r"(?:^|\.)(delete|remove|recyclebin|unregister|unbind)$")


def mask_secrets(text: str) -> str:
    """Mask sensitive values in text for safe logging."""
    result = text
    for pattern in _SECRETS_PATTERNS:
        result = pattern.sub(lambda m: m.group(0).split(":")[0] + ':"***"' if ":" in m.group(0) else m.group(0).split("=")[0] + "=***", result)
    return result


def parse_bool_env(name: str, default: bool = False) -> bool:
    raw = os.getenv(name)
    if raw is None:
        return default
    return raw.strip().lower() in {"1", "true", "yes", "on"}


def _lock_handle(fh: Any) -> None:
    if fcntl is None:
        return
    fcntl.flock(fh.fileno(), fcntl.LOCK_EX)


def _unlock_handle(fh: Any) -> None:
    if fcntl is None:
        return
    fcntl.flock(fh.fileno(), fcntl.LOCK_UN)


def _read_json_state(path: pathlib.Path) -> Dict[str, Any]:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a+", encoding="utf-8") as fh:
        _lock_handle(fh)
        try:
            fh.seek(0)
            raw = fh.read().strip()
            if not raw:
                return {}
            state = json.loads(raw)
            if not isinstance(state, dict):
                return {}
            return state
        except Exception:
            return {}
        finally:
            _unlock_handle(fh)


def _mutate_json_state(path: pathlib.Path, mutator: Callable[[Dict[str, Any]], Tuple[Dict[str, Any], Any]]) -> Any:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a+", encoding="utf-8") as fh:
        _lock_handle(fh)
        try:
            fh.seek(0)
            raw = fh.read().strip()
            try:
                state = json.loads(raw) if raw else {}
            except Exception:
                state = {}
            if not isinstance(state, dict):
                state = {}

            new_state, result = mutator(state)
            if not isinstance(new_state, dict):
                new_state = {}

            fh.seek(0)
            fh.truncate(0)
            fh.write(json.dumps(new_state, ensure_ascii=True, sort_keys=True))
            fh.flush()
            try:
                os.fsync(fh.fileno())
            except OSError:
                pass
            return result
        finally:
            _unlock_handle(fh)


def secure_compare(a: Optional[str], b: Optional[str]) -> bool:
    """Constant-time string comparison to prevent timing attacks."""
    if a is None or b is None:
        return False
    return hmac.compare_digest(a.encode("utf-8"), b.encode("utf-8"))


def _matches_type(value: Any, expected: str) -> bool:
    if expected == "object":
        return isinstance(value, dict)
    if expected == "array":
        return isinstance(value, list)
    if expected == "string":
        return isinstance(value, str)
    if expected == "integer":
        return isinstance(value, int) and not isinstance(value, bool)
    if expected == "number":
        return isinstance(value, (int, float)) and not isinstance(value, bool)
    if expected == "boolean":
        return isinstance(value, bool)
    if expected == "null":
        return value is None
    return False


def validate_json_schema(value: Any, schema: Dict[str, Any], path: str = "$") -> None:
    if "anyOf" in schema:
        sub_errors: List[str] = []
        for sub_schema in schema["anyOf"]:
            try:
                validate_json_schema(value, sub_schema, path=path)
                return
            except ValueError as exc:
                sub_errors.append(str(exc))
        raise ValueError(f"{path}: value does not match any allowed schema ({'; '.join(sub_errors)})")

    expected_type = schema.get("type")
    if expected_type and not _matches_type(value, expected_type):
        raise ValueError(f"{path}: expected type {expected_type}")

    if "enum" in schema and value not in schema["enum"]:
        raise ValueError(f"{path}: value {value!r} not in enum {schema['enum']}")

    if isinstance(value, str):
        if "minLength" in schema and len(value) < schema["minLength"]:
            raise ValueError(f"{path}: string shorter than minLength={schema['minLength']}")
        if "maxLength" in schema and len(value) > schema["maxLength"]:
            raise ValueError(f"{path}: string longer than maxLength={schema['maxLength']}")
        if "pattern" in schema and not re.match(schema["pattern"], value):
            raise ValueError(f"{path}: string does not match required pattern")

    if isinstance(value, (int, float)) and not isinstance(value, bool):
        if "minimum" in schema and value < schema["minimum"]:
            raise ValueError(f"{path}: number less than minimum={schema['minimum']}")
        if "maximum" in schema and value > schema["maximum"]:
            raise ValueError(f"{path}: number greater than maximum={schema['maximum']}")

    if isinstance(value, list):
        if "minItems" in schema and len(value) < schema["minItems"]:
            raise ValueError(f"{path}: array shorter than minItems={schema['minItems']}")
        if "maxItems" in schema and len(value) > schema["maxItems"]:
            raise ValueError(f"{path}: array longer than maxItems={schema['maxItems']}")
        items_schema = schema.get("items")
        if items_schema:
            for idx, item in enumerate(value):
                validate_json_schema(item, items_schema, path=f"{path}[{idx}]")

    if isinstance(value, dict):
        required = schema.get("required", [])
        for key in required:
            if key not in value:
                raise ValueError(f"{path}: missing required field '{key}'")

        properties = schema.get("properties", {})
        for key, item in value.items():
            if key in properties:
                validate_json_schema(item, properties[key], path=f"{path}.{key}")
            else:
                additional = schema.get("additionalProperties", True)
                if additional is False:
                    raise ValueError(f"{path}: unexpected field '{key}'")
                if isinstance(additional, dict):
                    validate_json_schema(item, additional, path=f"{path}.{key}")

        if "minProperties" in schema and len(value) < schema["minProperties"]:
            raise ValueError(f"{path}: object has fewer fields than minProperties={schema['minProperties']}")
        if "maxProperties" in schema and len(value) > schema["maxProperties"]:
            raise ValueError(f"{path}: object has more fields than maxProperties={schema['maxProperties']}")


def parse_method_allowlist(raw: Optional[str]) -> List[str]:
    if not raw:
        return list(DEFAULT_METHOD_ALLOWLIST)
    patterns = [pattern.strip().lower() for pattern in raw.split(",") if pattern.strip()]
    return patterns or list(DEFAULT_METHOD_ALLOWLIST)


def parse_pack_list(raw: Optional[str]) -> List[str]:
    if raw is None or not raw.strip():
        return list(DEFAULT_PACKS)
    pack_names = [name.strip().lower() for name in raw.split(",") if name.strip()]
    if pack_names == ["none"]:
        return []

    deduped: List[str] = []
    seen: Set[str] = set()
    for name in pack_names:
        if name not in PACK_METHOD_ALLOWLIST:
            available = ", ".join(sorted(PACK_METHOD_ALLOWLIST.keys()))
            raise ValueError(f"unknown pack '{name}', available packs: {available}")
        if name in seen:
            continue
        seen.add(name)
        deduped.append(name)
    return deduped


def expand_allowlist_with_packs(base_patterns: Sequence[str], packs: Sequence[str]) -> List[str]:
    merged: List[str] = []
    seen: Set[str] = set()
    for pattern in list(base_patterns):
        key = pattern.lower()
        if key in seen:
            continue
        seen.add(key)
        merged.append(key)

    for pack in packs:
        for pattern in PACK_METHOD_ALLOWLIST[pack]:
            key = pattern.lower()
            if key in seen:
                continue
            seen.add(key)
            merged.append(key)
    return merged


def is_method_allowed(method: str, patterns: Sequence[str]) -> bool:
    method_l = method.lower()
    return any(fnmatch.fnmatchcase(method_l, pattern) for pattern in patterns)


def batch_command_method(command: str) -> str:
    method = command.split("?", 1)[0].strip().lower()
    return method


def classify_method_risk(method: str, params: Optional[Dict[str, Any]] = None) -> str:
    method_l = method.lower()
    if method_l == "batch":
        cmd = (params or {}).get("cmd", {})
        if isinstance(cmd, dict):
            batch_risks = [classify_method_risk(batch_command_method(v), None) for v in cmd.values() if isinstance(v, str)]
            if "destructive" in batch_risks:
                return "destructive"
            if "write" in batch_risks:
                return "write"
        return "read"

    if DESTRUCTIVE_METHOD_RE.search(method_l):
        return "destructive"
    if WRITE_METHOD_RE.search(method_l):
        return "write"
    return "read"


def validate_method_and_params(method: str, params: Dict[str, Any]) -> None:
    validate_json_schema(method, METHOD_NAME_SCHEMA, path="method")
    validate_json_schema(params, GENERIC_PARAMS_SCHEMA, path="params")
    if method == "batch":
        validate_json_schema(params, BATCH_PARAMS_SCHEMA, path="params")
    elif method == "event.offline.get":
        validate_json_schema(params, EVENT_OFFLINE_GET_SCHEMA, path="params")


def get_audit_file_path(cli_value: Optional[str]) -> Optional[pathlib.Path]:
    if cli_value is not None:
        raw = cli_value.strip()
    else:
        raw = os.getenv("B24_AUDIT_FILE", ".runtime/bitrix24_audit.jsonl").strip()
    if not raw:
        return None
    return pathlib.Path(raw)


def write_audit_row(audit_file: Optional[pathlib.Path], row: Dict[str, Any]) -> None:
    if audit_file is None:
        return
    audit_file.parent.mkdir(parents=True, exist_ok=True)
    with audit_file.open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(row, ensure_ascii=True) + "\n")


@dataclass(frozen=True)
class TenantConfig:
    """Immutable tenant configuration."""
    domain: str
    auth_mode: str  # "webhook" or "oauth"
    webhook_user_id: Optional[str] = None
    webhook_code: Optional[str] = None
    # Note: tokens are stored in TokenStore, not here for OAuth mode


@dataclass
class TokenStore:
    """Thread-safe mutable token storage for OAuth mode."""
    access_token: Optional[str] = None
    refresh_token: Optional[str] = None
    _lock: threading.Lock = field(default_factory=threading.Lock, repr=False)

    def get_tokens(self) -> Tuple[Optional[str], Optional[str]]:
        with self._lock:
            return self.access_token, self.refresh_token

    def set_tokens(self, access_token: str, refresh_token: Optional[str] = None) -> None:
        with self._lock:
            self.access_token = access_token
            if refresh_token is not None:
                self.refresh_token = refresh_token


class BitrixAPIError(RuntimeError):
    def __init__(
        self,
        message: str,
        *,
        status: int = 0,
        code: str = "",
        payload: Optional[Dict[str, Any]] = None,
    ) -> None:
        super().__init__(message)
        self.status = status
        self.code = code
        self.payload = payload or {}

    @property
    def retryable(self) -> bool:
        """Check if error is retryable (transient)."""
        if self.code in FATAL_ERROR_CODES:
            return False
        return self.code in {"QUERY_LIMIT_EXCEEDED"} or self.status >= 500

    @property
    def fatal(self) -> bool:
        """Check if error is fatal and should stop retry loops entirely."""
        return self.code in FATAL_ERROR_CODES


class NoopRateLimiter:
    def acquire(self, key: str) -> None:
        _ = key
        return


class FileRateLimiter:
    """Cross-process file-backed token bucket limiter keyed by tenant domain."""

    def __init__(
        self,
        state_file: pathlib.Path,
        *,
        rate_per_sec: float = 2.0,
        burst: float = 10.0,
        state_ttl_sec: int = 3600,
    ) -> None:
        self.state_file = state_file
        self.rate_per_sec = max(rate_per_sec, 0.1)
        self.burst = max(burst, 1.0)
        self.state_ttl_sec = max(state_ttl_sec, 60)

    def acquire(self, key: str) -> None:
        while True:
            wait_sec = self._reserve(key)
            if wait_sec <= 0:
                return
            time.sleep(wait_sec)

    def _reserve(self, key: str) -> float:
        now = time.time()

        def mutate(state: Dict[str, Any]) -> Tuple[Dict[str, Any], float]:
            per_key = state.get(key, {})
            last = float(per_key.get("last", now))
            tokens = float(per_key.get("tokens", self.burst))

            elapsed = max(0.0, now - last)
            tokens = min(self.burst, tokens + elapsed * self.rate_per_sec)

            wait = 0.0
            if tokens >= 1.0:
                tokens -= 1.0
            else:
                wait = (1.0 - tokens) / self.rate_per_sec

            per_key["last"] = now
            per_key["tokens"] = tokens
            state[key] = per_key

            stale_keys = []
            for candidate, candidate_val in state.items():
                if not isinstance(candidate_val, dict):
                    stale_keys.append(candidate)
                    continue
                candidate_last = float(candidate_val.get("last", now))
                if (now - candidate_last) > self.state_ttl_sec:
                    stale_keys.append(candidate)
            for stale in stale_keys:
                state.pop(stale, None)

            return state, wait

        return float(_mutate_json_state(self.state_file, mutate))


class PlanStore:
    def __init__(self, state_file: pathlib.Path, ttl_sec: int = 1800) -> None:
        self.state_file = state_file
        self.ttl_sec = max(ttl_sec, 60)

    def create(
        self,
        *,
        tenant: str,
        method: str,
        params: Dict[str, Any],
        risk: str,
        allowlisted: bool,
        packs: Sequence[str],
    ) -> Dict[str, Any]:
        now = int(time.time())
        params_json = json.dumps(params, ensure_ascii=True, sort_keys=True, separators=(",", ":"))
        seed = f"{tenant}|{method}|{risk}|{params_json}|{now}|{uuid.uuid4().hex}"
        plan_id = hashlib.sha256(seed.encode("utf-8")).hexdigest()[:20]

        plan = {
            "plan_id": plan_id,
            "tenant": tenant,
            "method": method,
            "params": params,
            "risk": risk,
            "allowlisted": bool(allowlisted),
            "packs": list(packs),
            "created_at": now,
            "expires_at": now + self.ttl_sec,
            "executed": False,
        }

        def mutate(state: Dict[str, Any]) -> Tuple[Dict[str, Any], Dict[str, Any]]:
            plans = state.get("plans")
            if not isinstance(plans, dict):
                plans = {}
            plans = self._cleanup_plans(plans, now)
            plans[plan_id] = plan
            state["plans"] = plans
            return state, plan

        return dict(_mutate_json_state(self.state_file, mutate))

    def consume(self, plan_id: str, *, tenant: str) -> Dict[str, Any]:
        now = int(time.time())

        def mutate(state: Dict[str, Any]) -> Tuple[Dict[str, Any], Dict[str, Any]]:
            plans = state.get("plans")
            if not isinstance(plans, dict):
                plans = {}
            plans = self._cleanup_plans(plans, now)
            plan = plans.get(plan_id)
            if not isinstance(plan, dict):
                raise ValueError(f"plan '{plan_id}' not found or expired")
            if plan.get("tenant") != tenant:
                raise ValueError("plan tenant mismatch")
            if plan.get("executed"):
                raise ValueError(f"plan '{plan_id}' already executed")
            plan["executed"] = True
            plan["executed_at"] = now
            plans[plan_id] = plan
            state["plans"] = plans
            return state, plan

        return dict(_mutate_json_state(self.state_file, mutate))

    @staticmethod
    def _cleanup_plans(plans: Dict[str, Any], now: int) -> Dict[str, Any]:
        cleaned: Dict[str, Any] = {}
        for pid, payload in plans.items():
            if not isinstance(payload, dict):
                continue
            expires_at = int(payload.get("expires_at", 0))
            if expires_at and expires_at < now:
                continue
            cleaned[pid] = payload
        return cleaned


class IdempotencyStore:
    def __init__(self, state_file: pathlib.Path, ttl_sec: int = 86400) -> None:
        self.state_file = state_file
        self.ttl_sec = max(ttl_sec, 60)

    def key_for(
        self,
        *,
        tenant: str,
        method: str,
        params: Dict[str, Any],
        explicit_key: Optional[str] = None,
    ) -> str:
        if explicit_key:
            raw_key = explicit_key.strip()
            if raw_key:
                return f"{tenant}|{method}|{raw_key}"

        for candidate in (
            "idempotency_key",
            "IDEMPOTENCY_KEY",
            "origin_id",
            "ORIGIN_ID",
            "external_id",
            "EXTERNAL_ID",
        ):
            value = params.get(candidate)
            if isinstance(value, (str, int)):
                return f"{tenant}|{method}|{candidate}:{value}"

        payload = json.dumps(params, ensure_ascii=True, sort_keys=True, separators=(",", ":"))
        digest = hashlib.sha256(f"{tenant}|{method}|{payload}".encode("utf-8")).hexdigest()[:24]
        return f"{tenant}|{method}|auto:{digest}"

    def check_replay(self, key: str) -> Optional[Dict[str, Any]]:
        state = _read_json_state(self.state_file)
        now = int(time.time())
        entries = state.get("entries")
        if not isinstance(entries, dict):
            return None
        payload = entries.get(key)
        if not isinstance(payload, dict):
            return None
        if int(payload.get("expires_at", 0)) < now:
            return None
        if payload.get("status") != "done":
            return None
        response = payload.get("response")
        if isinstance(response, dict):
            return response
        return None

    def start(self, key: str) -> None:
        now = int(time.time())
        expires_at = now + self.ttl_sec

        def mutate(state: Dict[str, Any]) -> Tuple[Dict[str, Any], None]:
            entries = state.get("entries")
            if not isinstance(entries, dict):
                entries = {}
            entries = self._cleanup(entries, now)
            entries[key] = {
                "status": "in_progress",
                "updated_at": now,
                "expires_at": expires_at,
            }
            state["entries"] = entries
            return state, None

        _mutate_json_state(self.state_file, mutate)

    def done(self, key: str, response: Dict[str, Any]) -> None:
        now = int(time.time())
        expires_at = now + self.ttl_sec

        def mutate(state: Dict[str, Any]) -> Tuple[Dict[str, Any], None]:
            entries = state.get("entries")
            if not isinstance(entries, dict):
                entries = {}
            entries = self._cleanup(entries, now)
            entries[key] = {
                "status": "done",
                "updated_at": now,
                "expires_at": expires_at,
                "response": response,
            }
            state["entries"] = entries
            return state, None

        _mutate_json_state(self.state_file, mutate)

    def clear(self, key: str) -> None:
        now = int(time.time())

        def mutate(state: Dict[str, Any]) -> Tuple[Dict[str, Any], None]:
            entries = state.get("entries")
            if not isinstance(entries, dict):
                entries = {}
            entries = self._cleanup(entries, now)
            entries.pop(key, None)
            state["entries"] = entries
            return state, None

        _mutate_json_state(self.state_file, mutate)

    @staticmethod
    def _cleanup(entries: Dict[str, Any], now: int) -> Dict[str, Any]:
        cleaned: Dict[str, Any] = {}
        for key, payload in entries.items():
            if not isinstance(payload, dict):
                continue
            expires_at = int(payload.get("expires_at", 0))
            if expires_at and expires_at < now:
                continue
            cleaned[key] = payload
        return cleaned


def build_rate_limiter_from_env() -> Any:
    mode = os.getenv("B24_RATE_LIMITER", "file").strip().lower()
    if mode in {"", "off", "none", "noop"}:
        return NoopRateLimiter()
    state_file = pathlib.Path(os.getenv("B24_RATE_LIMITER_FILE", ".runtime/bitrix24_rate_limiter.json"))
    rate = float(os.getenv("B24_RATE_LIMITER_RATE", "2.0"))
    burst = float(os.getenv("B24_RATE_LIMITER_BURST", "10.0"))
    ttl_sec = int(os.getenv("B24_RATE_LIMITER_TTL_SEC", "3600"))
    return FileRateLimiter(state_file, rate_per_sec=rate, burst=burst, state_ttl_sec=ttl_sec)


RefreshCallback = Callable[[TenantConfig, TokenStore], Tuple[str, Optional[str]]]


class Bitrix24Client:
    def __init__(
        self,
        tenant: TenantConfig,
        *,
        token_store: Optional[TokenStore] = None,
        timeout: int = 30,
        max_attempts: int = 5,
        rate_limiter: Optional[Any] = None,
        refresh_callback: Optional[RefreshCallback] = None,
    ) -> None:
        self.tenant = tenant
        self.token_store = token_store or TokenStore()
        self.timeout = timeout
        self.max_attempts = max_attempts
        self.rate_limiter = rate_limiter or NoopRateLimiter()
        self.refresh_callback = refresh_callback
        self._refresh_lock = threading.Lock()

    def call(
        self,
        method: str,
        params: Optional[Dict[str, Any]] = None,
        *,
        rest_v3: bool = False,
    ) -> Dict[str, Any]:
        payload = dict(params or {})
        url = self._build_url(method=method, rest_v3=rest_v3)

        refreshed = False
        for attempt in range(1, self.max_attempts + 1):
            self.rate_limiter.acquire(self.tenant.domain)
            if self.tenant.auth_mode == "oauth":
                access_token, _ = self.token_store.get_tokens()
                payload["auth"] = access_token

            try:
                result = self._post_json(url, payload)
                self._raise_for_api_error(result, status=200)
                return result
            except BitrixAPIError as exc:
                # Handle expired token with thread-safe refresh
                if (
                    exc.code == "expired_token"
                    and not refreshed
                    and self.tenant.auth_mode == "oauth"
                    and self.refresh_callback
                ):
                    refreshed = self._try_refresh_token()
                    if refreshed:
                        continue

                # Fatal errors should not be retried
                if exc.fatal:
                    raise

                if not exc.retryable or attempt == self.max_attempts:
                    raise

                self._backoff(attempt)
            except urllib.error.HTTPError as exc:
                status, body = self._read_http_error(exc)
                parsed = self._safe_json_parse(body)
                api_exc = self._to_api_error(status=status, body=parsed or {})

                # Handle expired token with thread-safe refresh
                if (
                    api_exc.code == "expired_token"
                    and not refreshed
                    and self.tenant.auth_mode == "oauth"
                    and self.refresh_callback
                ):
                    refreshed = self._try_refresh_token()
                    if refreshed:
                        continue

                # Fatal errors should not be retried
                if api_exc.fatal:
                    raise api_exc

                if not api_exc.retryable or attempt == self.max_attempts:
                    raise api_exc
                self._backoff(attempt)
            except urllib.error.URLError as exc:
                if attempt == self.max_attempts:
                    raise BitrixAPIError(
                        f"Network error: {exc}",
                        status=0,
                        code="NETWORK_ERROR",
                    ) from exc
                self._backoff(attempt)

        raise BitrixAPIError("Retries exhausted", code="RETRIES_EXHAUSTED")

    def _try_refresh_token(self) -> bool:
        """Thread-safe token refresh using singleflight pattern."""
        acquired = self._refresh_lock.acquire(blocking=False)
        if acquired:
            try:
                access_token, refresh_token = self.refresh_callback(self.tenant, self.token_store)
                self.token_store.set_tokens(access_token, refresh_token)
                return True
            except Exception:
                # Refresh failed, let caller handle retry
                return False
            finally:
                self._refresh_lock.release()
        else:
            # Another thread is refreshing, wait for it
            with self._refresh_lock:
                # Lock acquired means refresh is done, tokens should be updated
                pass
            return True

    def iter_list(
        self,
        method: str,
        params: Optional[Dict[str, Any]] = None,
        *,
        rest_v3: bool = False,
        page_size: int = 50,
    ) -> Iterator[Dict[str, Any]]:
        """Iterate over all items from a paginated list method.

        Yields individual items from result list. Automatically handles pagination.
        """
        start = 0
        base_params = dict(params or {})

        while True:
            page_params = {**base_params, "start": start}
            response = self.call(method, params=page_params, rest_v3=rest_v3)

            result = response.get("result", [])
            if isinstance(result, list):
                for item in result:
                    yield item
            elif isinstance(result, dict):
                # Some methods return dict with items
                for item in result.values():
                    if isinstance(item, dict):
                        yield item

            # Check for next page
            next_start = response.get("next")
            if next_start is None:
                break
            start = next_start

    def batch(
        self,
        commands: Dict[str, str],
        *,
        halt: bool = True,
        rest_v3: bool = False,
    ) -> Dict[str, Any]:
        """Execute batch request with multiple commands.

        Args:
            commands: Dict of {name: "method?param=value"} command strings
            halt: Stop on first error if True
            rest_v3: Use REST v3 endpoint

        Returns:
            Full batch response with result, result_error, result_total, etc.
        """
        if len(commands) > 50:
            raise ValueError("Batch is limited to 50 commands")

        params = {
            "halt": 1 if halt else 0,
            "cmd": commands,
        }
        return self.call("batch", params=params, rest_v3=rest_v3)

    def _build_url(self, *, method: str, rest_v3: bool) -> str:
        domain = self.tenant.domain.strip().rstrip("/")
        if not domain.startswith("http://") and not domain.startswith("https://"):
            domain = f"https://{domain}"

        if self.tenant.auth_mode == "webhook":
            if not self.tenant.webhook_user_id or not self.tenant.webhook_code:
                raise ValueError("webhook_user_id and webhook_code are required for webhook mode")
            # REST v3 for webhooks uses same path structure as v2
            # The /rest/api/ prefix is for OAuth mode only per Bitrix24 docs
            return (
                f"{domain}/rest/"
                f"{self.tenant.webhook_user_id}/{self.tenant.webhook_code}/{method}"
            )

        # OAuth mode
        if rest_v3:
            return f"{domain}/rest/api/{method}"
        return f"{domain}/rest/{method}"

    def _post_json(self, url: str, payload: Dict[str, Any]) -> Dict[str, Any]:
        req = urllib.request.Request(
            url=url,
            method="POST",
            headers={
                "Content-Type": "application/json",
                "Accept": "application/json",
            },
            data=json.dumps(payload).encode("utf-8"),
        )
        with urllib.request.urlopen(req, timeout=self.timeout) as resp:
            raw = resp.read().decode("utf-8")
            parsed = self._safe_json_parse(raw)
            if parsed is None:
                raise BitrixAPIError("Invalid JSON response", code="INVALID_JSON")
            return parsed

    def _raise_for_api_error(self, body: Dict[str, Any], *, status: int) -> None:
        api_error = self._to_api_error(status=status, body=body)
        if api_error.code:
            raise api_error

    def _to_api_error(self, *, status: int, body: Dict[str, Any]) -> BitrixAPIError:
        # REST v2 format
        if "error" in body and isinstance(body["error"], str):
            code = body.get("error", "")
            msg = body.get("error_description", code) or code
            return BitrixAPIError(msg, status=status, code=code, payload=body)

        # REST v3 format
        if isinstance(body.get("error"), dict):
            err = body["error"]
            code = err.get("code", "")
            msg = err.get("message", code) or code
            return BitrixAPIError(msg, status=status, code=code, payload=body)

        return BitrixAPIError("", status=status, code="", payload=body)

    @staticmethod
    def _read_http_error(exc: urllib.error.HTTPError) -> Tuple[int, str]:
        try:
            body = exc.read().decode("utf-8")
        except Exception:
            body = ""
        return exc.code, body

    @staticmethod
    def _safe_json_parse(raw: str) -> Optional[Dict[str, Any]]:
        try:
            data = json.loads(raw)
        except json.JSONDecodeError:
            return None
        if not isinstance(data, dict):
            return {"result": data}
        return data

    @staticmethod
    def _backoff(attempt: int) -> None:
        # Exponential backoff with jitter, capped to prevent overflow
        base_ms = min(500 * (2 ** (attempt - 1)), MAX_BACKOFF_MS)
        jitter_ms = random.randint(0, 250)
        time.sleep((base_ms + jitter_ms) / 1000.0)


def refresh_via_oauth_server(tenant: TenantConfig, token_store: TokenStore) -> Tuple[str, Optional[str]]:
    """Refresh OAuth token using oauth.bitrix24.tech.

    Required env:
    - B24_CLIENT_ID
    - B24_CLIENT_SECRET
    """
    _, refresh_token = token_store.get_tokens()
    if not refresh_token:
        raise BitrixAPIError("refresh_token missing", code="MISSING_REFRESH_TOKEN")

    client_id = os.getenv("B24_CLIENT_ID", "")
    client_secret = os.getenv("B24_CLIENT_SECRET", "")
    if not client_id or not client_secret:
        raise BitrixAPIError(
            "B24_CLIENT_ID and B24_CLIENT_SECRET are required for refresh",
            code="MISSING_CLIENT_CREDENTIALS",
        )

    query = urllib.parse.urlencode(
        {
            "grant_type": "refresh_token",
            "client_id": client_id,
            "client_secret": client_secret,
            "refresh_token": refresh_token,
        }
    )
    url = f"https://oauth.bitrix24.tech/oauth/token/?{query}"
    req = urllib.request.Request(url=url, method="GET", headers={"Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        body = json.loads(resp.read().decode("utf-8"))

    if "error" in body:
        raise BitrixAPIError(
            body.get("error_description", body["error"]),
            code=body["error"],
            payload=body,
        )

    access_token = body.get("access_token")
    new_refresh_token = body.get("refresh_token")
    if not access_token:
        raise BitrixAPIError("OAuth refresh returned no access_token", code="INVALID_REFRESH_RESPONSE")
    return access_token, new_refresh_token


def load_tenant_config_from_env() -> Tuple[TenantConfig, TokenStore]:
    """Load tenant configuration and token store from environment variables."""
    domain = os.getenv("B24_DOMAIN", "").strip()
    auth_mode = os.getenv("B24_AUTH_MODE", "webhook").strip().lower()
    if not domain:
        raise ValueError("B24_DOMAIN is required")
    if auth_mode not in {"webhook", "oauth"}:
        raise ValueError("B24_AUTH_MODE must be 'webhook' or 'oauth'")

    if auth_mode == "webhook":
        tenant = TenantConfig(
            domain=domain,
            auth_mode="webhook",
            webhook_user_id=os.getenv("B24_WEBHOOK_USER_ID", "").strip() or None,
            webhook_code=os.getenv("B24_WEBHOOK_CODE", "").strip() or None,
        )
        return tenant, TokenStore()

    tenant = TenantConfig(
        domain=domain,
        auth_mode="oauth",
    )
    token_store = TokenStore(
        access_token=os.getenv("B24_ACCESS_TOKEN", "").strip() or None,
        refresh_token=os.getenv("B24_REFRESH_TOKEN", "").strip() or None,
    )
    return tenant, token_store


def main() -> None:
    parser = argparse.ArgumentParser(description="Bitrix24 REST call helper")
    parser.add_argument("method", nargs="?", help="Bitrix24 method, e.g. crm.lead.list")
    parser.add_argument(
        "--params",
        default="{}",
        help="JSON object with method params",
    )
    parser.add_argument(
        "--rest-v3",
        action="store_true",
        help="Use /rest/api/ path (OAuth mode only)",
    )
    parser.add_argument(
        "--auto-refresh",
        action="store_true",
        help="Enable token refresh via oauth.bitrix24.tech (OAuth mode only)",
    )
    parser.add_argument(
        "--mask-secrets",
        action="store_true",
        default=True,
        help="Mask sensitive values in output (default: true)",
    )
    parser.add_argument(
        "--no-mask-secrets",
        action="store_false",
        dest="mask_secrets",
        help="Disable secrets masking in output",
    )
    parser.add_argument(
        "--method-allowlist",
        default=os.getenv("B24_METHOD_ALLOWLIST", ""),
        help="Comma-separated method allowlist patterns, e.g. 'user.*,crm.*,batch'",
    )
    parser.add_argument(
        "--packs",
        default=os.getenv("B24_PACKS", ",".join(DEFAULT_PACKS)),
        help=(
            "Comma-separated capability packs: "
            "core,comms,automation,collab,content,boards,commerce,services,platform,sites,compliance,diagnostics. "
            "Use 'none' to disable packs."
        ),
    )
    parser.add_argument(
        "--list-packs",
        action="store_true",
        help="Print available packs and exit.",
    )
    parser.add_argument(
        "--allow-unlisted",
        action="store_true",
        help="Allow methods outside allowlist for this call",
    )
    parser.add_argument(
        "--plan-only",
        action="store_true",
        help="Create and persist execution plan, print plan payload, do not execute API call",
    )
    parser.add_argument(
        "--execute-plan",
        default="",
        help="Execute previously created plan id from plan store",
    )
    parser.add_argument(
        "--plan-file",
        default=os.getenv("B24_PLAN_FILE", ".runtime/bitrix24_plans.json"),
        help="Path to persisted plan store JSON (default: B24_PLAN_FILE or .runtime/bitrix24_plans.json)",
    )
    parser.add_argument(
        "--plan-ttl-sec",
        type=int,
        default=int(os.getenv("B24_PLAN_TTL_SEC", "1800")),
        help="Plan expiration time in seconds (default: B24_PLAN_TTL_SEC or 1800)",
    )
    parser.add_argument(
        "--require-plan",
        action="store_true",
        default=parse_bool_env("B24_REQUIRE_PLAN", default=False),
        help="Require plan->execute for write/destructive operations (default from B24_REQUIRE_PLAN)",
    )
    parser.add_argument(
        "--confirm-write",
        action="store_true",
        help="Required for write methods and write batch commands",
    )
    parser.add_argument(
        "--confirm-destructive",
        action="store_true",
        help="Required for destructive methods (delete/remove/unbind/unregister)",
    )
    parser.add_argument(
        "--audit-file",
        default=None,
        help="Path to JSONL audit file (default: B24_AUDIT_FILE or .runtime/bitrix24_audit.jsonl)",
    )
    parser.add_argument(
        "--no-audit",
        action="store_true",
        help="Disable audit logging for this call",
    )
    parser.add_argument(
        "--idempotency-key",
        default="",
        help="Explicit idempotency key for write/destructive operations",
    )
    parser.add_argument(
        "--idempotency-file",
        default=os.getenv("B24_IDEMPOTENCY_FILE", ".runtime/bitrix24_idempotency.json"),
        help="Path to idempotency store JSON (default: B24_IDEMPOTENCY_FILE or .runtime/bitrix24_idempotency.json)",
    )
    parser.add_argument(
        "--idempotency-ttl-sec",
        type=int,
        default=int(os.getenv("B24_IDEMPOTENCY_TTL_SEC", "86400")),
        help="TTL for idempotency records in seconds (default: B24_IDEMPOTENCY_TTL_SEC or 86400)",
    )
    parser.add_argument(
        "--no-idempotency",
        action="store_true",
        help="Disable idempotency layer for write/destructive operations",
    )
    args = parser.parse_args()

    try:
        params = json.loads(args.params)
    except json.JSONDecodeError as e:
        print(f"Error: Invalid JSON in --params: {e}", file=sys.stderr)
        raise SystemExit(1)

    if not isinstance(params, dict):
        print("Error: --params must decode to a JSON object", file=sys.stderr)
        raise SystemExit(1)

    tenant, token_store = load_tenant_config_from_env()
    method = (args.method or "").strip().lower()

    if args.execute_plan:
        plan_store = PlanStore(pathlib.Path(args.plan_file), ttl_sec=args.plan_ttl_sec)
        try:
            plan = plan_store.consume(args.execute_plan.strip(), tenant=tenant.domain)
        except ValueError as exc:
            print(f"Error: {exc}", file=sys.stderr)
            raise SystemExit(2)

        planned_method = str(plan.get("method", "")).strip().lower()
        planned_params = plan.get("params", {})
        if not isinstance(planned_params, dict):
            print("Error: stored plan payload is invalid", file=sys.stderr)
            raise SystemExit(2)
        if method and method != planned_method:
            print(
                f"Error: CLI method '{method}' does not match planned method '{planned_method}'",
                file=sys.stderr,
            )
            raise SystemExit(2)
        method = planned_method
        params = planned_params

    if args.list_packs and not method:
        # list-packs can work without method
        pass
    elif not method:
        print("Error: method is required (or use --execute-plan)", file=sys.stderr)
        raise SystemExit(2)

    try:
        if method:
            validate_method_and_params(method, params)
    except ValueError as exc:
        print(f"Error: Schema validation failed: {exc}", file=sys.stderr)
        raise SystemExit(2)

    allowlist_patterns = parse_method_allowlist(args.method_allowlist)
    try:
        selected_packs = parse_pack_list(args.packs)
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        raise SystemExit(2)

    if args.list_packs:
        print(
            json.dumps(
                {
                    "default_packs": list(DEFAULT_PACKS),
                    "available_packs": PACK_METHOD_ALLOWLIST,
                    "selected_packs": selected_packs,
                },
                ensure_ascii=False,
                indent=2,
            )
        )
        raise SystemExit(0)

    allowlist_patterns = expand_allowlist_with_packs(allowlist_patterns, selected_packs)
    method_allowed = is_method_allowed(method, allowlist_patterns)
    if not method_allowed and not args.allow_unlisted:
        print(
            f"Error: method '{method}' is outside allowlist. "
            "Use --allow-unlisted to bypass or extend --method-allowlist/--packs.",
            file=sys.stderr,
        )
        raise SystemExit(2)

    if method == "batch":
        batch_cmd = params.get("cmd", {})
        if isinstance(batch_cmd, dict):
            for name, command in batch_cmd.items():
                if not isinstance(command, str):
                    continue
                command_method = batch_command_method(command)
                if not is_method_allowed(command_method, allowlist_patterns) and not args.allow_unlisted:
                    print(
                        f"Error: batch command '{name}' uses non-allowlisted method '{command_method}'. "
                        "Use --allow-unlisted to bypass.",
                        file=sys.stderr,
                    )
                    raise SystemExit(2)

    method_risk = classify_method_risk(method, params=params)

    if args.plan_only:
        plan_store = PlanStore(pathlib.Path(args.plan_file), ttl_sec=args.plan_ttl_sec)
        plan = plan_store.create(
            tenant=tenant.domain,
            method=method,
            params=params,
            risk=method_risk,
            allowlisted=method_allowed,
            packs=selected_packs,
        )
        plan_result = {
            "plan": plan,
            "next": {
                "execute_command": f"python3 skills/bitrix24-agent/scripts/bitrix24_client.py --execute-plan {plan['plan_id']}"
            },
        }
        print(json.dumps(plan_result, ensure_ascii=False, indent=2))
        raise SystemExit(0)

    if args.require_plan and method_risk in {"write", "destructive"} and not args.execute_plan:
        print(
            "Error: plan is required for write/destructive operation. "
            "Run with --plan-only, then execute with --execute-plan <plan_id>.",
            file=sys.stderr,
        )
        raise SystemExit(2)

    if method_risk == "write" and not args.confirm_write:
        print(
            "Error: write method detected. Add --confirm-write to execute.",
            file=sys.stderr,
        )
        raise SystemExit(2)
    if method_risk == "destructive" and not args.confirm_destructive:
        print(
            "Error: destructive method detected. Add --confirm-destructive to execute.",
            file=sys.stderr,
        )
        raise SystemExit(2)

    refresh_callback = refresh_via_oauth_server if args.auto_refresh else None
    client = Bitrix24Client(
        tenant,
        token_store=token_store,
        refresh_callback=refresh_callback,
        rate_limiter=build_rate_limiter_from_env(),
    )
    request_id = uuid.uuid4().hex[:12]
    started = time.time()
    audit_file = None if args.no_audit else get_audit_file_path(args.audit_file)
    idempotency_enabled = method_risk in {"write", "destructive"} and not args.no_idempotency
    idempotency_store = None
    idempotency_key = ""
    replayed = False

    if idempotency_enabled:
        idempotency_store = IdempotencyStore(
            pathlib.Path(args.idempotency_file),
            ttl_sec=args.idempotency_ttl_sec,
        )
        idempotency_key = idempotency_store.key_for(
            tenant=tenant.domain,
            method=method,
            params=params,
            explicit_key=args.idempotency_key,
        )
        cached = idempotency_store.check_replay(idempotency_key)
        if isinstance(cached, dict):
            replayed = True
            write_audit_row(
                audit_file,
                {
                    "ts": int(time.time()),
                    "request_id": request_id,
                    "tenant": tenant.domain,
                    "method": method,
                    "risk": method_risk,
                    "status": "idempotent_replay",
                    "duration_ms": int((time.time() - started) * 1000),
                    "allowlisted": method_allowed,
                    "packs": selected_packs,
                    "rest_v3": args.rest_v3,
                    "param_keys": sorted(params.keys()),
                    "plan_id": args.execute_plan or "",
                    "idempotency_key": idempotency_key,
                },
            )
            output = json.dumps(cached, ensure_ascii=False, indent=2)
            if args.mask_secrets:
                output = mask_secrets(output)
            print(output)
            raise SystemExit(0)
        idempotency_store.start(idempotency_key)

    try:
        response = client.call(method, params=params, rest_v3=args.rest_v3)
    except BitrixAPIError as exc:
        if idempotency_store and idempotency_key:
            idempotency_store.clear(idempotency_key)
        write_audit_row(
            audit_file,
            {
                "ts": int(time.time()),
                "request_id": request_id,
                "tenant": tenant.domain,
                "method": method,
                "risk": method_risk,
                "status": "error",
                "error_code": exc.code,
                "error_message": str(exc),
                "duration_ms": int((time.time() - started) * 1000),
                "allowlisted": method_allowed,
                "packs": selected_packs,
                "rest_v3": args.rest_v3,
                "param_keys": sorted(params.keys()),
                "plan_id": args.execute_plan or "",
                "idempotency_key": idempotency_key,
                "idempotent_replay": replayed,
            },
        )
        print(f"Bitrix API error: code={exc.code} status={exc.status} msg={exc}", file=sys.stderr)
        raise SystemExit(1)

    if idempotency_store and idempotency_key:
        idempotency_store.done(idempotency_key, response)

    write_audit_row(
        audit_file,
        {
            "ts": int(time.time()),
            "request_id": request_id,
            "tenant": tenant.domain,
            "method": method,
            "risk": method_risk,
            "status": "ok",
            "duration_ms": int((time.time() - started) * 1000),
            "allowlisted": method_allowed,
            "packs": selected_packs,
            "rest_v3": args.rest_v3,
            "param_keys": sorted(params.keys()),
            "plan_id": args.execute_plan or "",
            "idempotency_key": idempotency_key,
            "idempotent_replay": replayed,
        },
    )

    output = json.dumps(response, ensure_ascii=False, indent=2)
    if args.mask_secrets:
        output = mask_secrets(output)
    print(output)


if __name__ == "__main__":
    main()
```

### scripts/offline_sync_worker.py

```python
#!/usr/bin/env python3
"""Offline event worker baseline for Bitrix24.

This worker:
- pulls offline events via event.offline.get(clear=0),
- retries failed records with bounded budget,
- sends exhausted records to DLQ jsonl with file locking,
- clears only successfully processed (or DLQ'ed) records,
- supports graceful shutdown via SIGTERM/SIGINT.
"""

from __future__ import annotations

import argparse
import fcntl
import hashlib
import json
import pathlib
import signal
import sys
import time
from typing import Any, Dict, List, Optional, Tuple

THIS_DIR = pathlib.Path(__file__).resolve().parent
if str(THIS_DIR) not in sys.path:
    sys.path.insert(0, str(THIS_DIR))

from bitrix24_client import (
    Bitrix24Client,
    BitrixAPIError,
    load_tenant_config_from_env,
    secure_compare,
)


class GracefulShutdown:
    """Handle graceful shutdown on SIGTERM/SIGINT."""

    def __init__(self) -> None:
        self._shutdown_requested = False
        signal.signal(signal.SIGTERM, self._handle_signal)
        signal.signal(signal.SIGINT, self._handle_signal)

    def _handle_signal(self, signum: int, frame: Any) -> None:
        print(f"\nReceived signal {signum}, shutting down gracefully...")
        self._shutdown_requested = True

    @property
    def should_stop(self) -> bool:
        return self._shutdown_requested


def parse_offline_get(response: Dict[str, Any]) -> Tuple[Optional[str], List[Dict[str, Any]]]:
    result = response.get("result", {})
    process_id = result.get("process_id")

    candidates = (
        result.get("events"),
        result.get("items"),
        result.get("result"),
    )
    events: List[Dict[str, Any]] = []
    for candidate in candidates:
        if isinstance(candidate, list):
            events = [item for item in candidate if isinstance(item, dict)]
            break
        if isinstance(candidate, dict):
            events = [value for value in candidate.values() if isinstance(value, dict)]
            break

    return process_id, events


def validate_offline_get_response_schema(response: Dict[str, Any]) -> Optional[str]:
    if not isinstance(response, dict):
        return "response is not an object"
    result = response.get("result")
    if result is None:
        return "missing result field"
    if not isinstance(result, dict):
        return "result is not an object"
    process_id = result.get("process_id")
    if process_id is not None and not isinstance(process_id, str):
        return "result.process_id must be string when present"
    return None


def event_message_id(event_item: Dict[str, Any]) -> Optional[str]:
    for key in ("message_id", "MESSAGE_ID", "id", "ID"):
        value = event_item.get(key)
        if value is not None:
            return str(value)
    return None


def event_dedup_key(event_item: Dict[str, Any]) -> str:
    event_name = str(event_item.get("event") or event_item.get("EVENT") or "unknown")
    payload = event_item.get("data") or event_item.get("DATA") or {}
    stable = json.dumps(payload, sort_keys=True, ensure_ascii=True)
    digest = hashlib.sha256(stable.encode("utf-8")).hexdigest()[:16]
    return f"{event_name}:{digest}"


def validate_event_item_schema(event_item: Dict[str, Any]) -> Optional[str]:
    if not isinstance(event_item, dict):
        return "event item is not an object"
    event_name = event_item.get("event") or event_item.get("EVENT")
    if event_name is not None and not isinstance(event_name, str):
        return "event field must be a string"
    data = event_item.get("data") or event_item.get("DATA")
    if data is not None and not isinstance(data, dict):
        return "data field must be an object"
    auth = event_item.get("auth") or event_item.get("AUTH")
    if auth is not None and not isinstance(auth, dict):
        return "auth field must be an object"
    return None


def validate_application_token(
    event_auth: Dict[str, Any],
    expected_token: Optional[str],
) -> bool:
    """Validate application_token from event using constant-time comparison."""
    if expected_token is None:
        return True  # No validation configured
    received_token = event_auth.get("application_token")
    return secure_compare(received_token, expected_token)


class RetryBudget:
    def __init__(self, state_file: pathlib.Path, max_retries: int) -> None:
        self.state_file = state_file
        self.max_retries = max_retries
        self._state: Dict[str, int] = {}
        self._load()

    def _load(self) -> None:
        if not self.state_file.exists():
            self._state = {}
            return
        try:
            self._state = json.loads(self.state_file.read_text(encoding="utf-8"))
        except Exception:
            self._state = {}

    def save(self) -> None:
        self.state_file.parent.mkdir(parents=True, exist_ok=True)
        # Use atomic write with temp file
        temp_file = self.state_file.with_suffix(".tmp")
        temp_file.write_text(json.dumps(self._state, ensure_ascii=True, indent=2), encoding="utf-8")
        temp_file.rename(self.state_file)

    def fail(self, key: str) -> int:
        count = self._state.get(key, 0) + 1
        self._state[key] = count
        return count

    def clear(self, key: str) -> None:
        if key in self._state:
            del self._state[key]

    def exhausted(self, key: str) -> bool:
        return self._state.get(key, 0) >= self.max_retries


def write_dlq(
    dlq_path: pathlib.Path,
    *,
    tenant: str,
    event_item: Dict[str, Any],
    error: str,
    retries: int,
) -> None:
    """Write to DLQ with file locking to prevent corruption from concurrent writes."""
    dlq_path.parent.mkdir(parents=True, exist_ok=True)
    row = {
        "tenant": tenant,
        "event": event_item.get("event") or event_item.get("EVENT"),
        "message_id": event_message_id(event_item),
        "retry_count": retries,
        "error": error,
        "payload": event_item,
        "ts": int(time.time()),
    }
    row_json = json.dumps(row, ensure_ascii=True) + "\n"

    # Open with append mode and use exclusive lock for the write
    with dlq_path.open("a", encoding="utf-8") as fh:
        fcntl.flock(fh.fileno(), fcntl.LOCK_EX)
        try:
            fh.write(row_json)
            fh.flush()
        finally:
            fcntl.flock(fh.fileno(), fcntl.LOCK_UN)


def process_event_default(event_item: Dict[str, Any]) -> None:
    """Replace this with domain-specific processing."""
    _ = event_item
    return


def clear_processed(
    client: Bitrix24Client,
    *,
    process_id: str,
    message_ids: List[str],
) -> None:
    params: Dict[str, Any] = {"process_id": process_id}
    if message_ids:
        params["message_id"] = message_ids
    client.call("event.offline.clear", params=params)


def report_offline_error(
    client: Bitrix24Client,
    *,
    process_id: str,
    message_ids: List[str],
) -> None:
    if not message_ids:
        return
    try:
        client.call(
            "event.offline.error",
            params={
                "process_id": process_id,
                "message_id": message_ids,
            },
        )
    except BitrixAPIError as exc:
        print(f"Warning: failed to report event.offline.error ({exc.code}): {exc}")


def run_once(
    client: Bitrix24Client,
    *,
    tenant_key: str,
    retry_budget: RetryBudget,
    dlq_path: pathlib.Path,
    application_token: Optional[str] = None,
) -> int:
    response = client.call("event.offline.get", params={"clear": "0"})
    response_error = validate_offline_get_response_schema(response)
    if response_error:
        raise BitrixAPIError(
            f"Invalid offline response schema: {response_error}",
            code="INVALID_OFFLINE_RESPONSE_SCHEMA",
            payload={"raw": response},
        )
    process_id, events = parse_offline_get(response)
    if not process_id or not events:
        return 0

    clear_ids: List[str] = []
    error_ids: List[str] = []
    has_pending_failures = False
    for event_item in events:
        event_schema_error = validate_event_item_schema(event_item)
        if event_schema_error:
            msg_id = event_message_id(event_item)
            write_dlq(
                dlq_path,
                tenant=tenant_key,
                event_item=event_item,
                error=f"INVALID_EVENT_SCHEMA: {event_schema_error}",
                retries=0,
            )
            if msg_id:
                clear_ids.append(msg_id)
                error_ids.append(msg_id)
            else:
                has_pending_failures = True
            continue

        # Validate application_token if configured
        event_auth = event_item.get("auth") or {}
        if not validate_application_token(event_auth, application_token):
            # Log security event and skip (don't clear - might be injection attempt)
            print(f"SECURITY: Invalid application_token for event {event_message_id(event_item)}")
            has_pending_failures = True
            continue

        dedup = event_dedup_key(event_item)
        msg_id = event_message_id(event_item)
        try:
            process_event_default(event_item)
            retry_budget.clear(dedup)
            if msg_id:
                clear_ids.append(msg_id)
        except Exception as exc:  # noqa: BLE001
            retries = retry_budget.fail(dedup)
            if retry_budget.exhausted(dedup):
                write_dlq(
                    dlq_path,
                    tenant=tenant_key,
                    event_item=event_item,
                    error=str(exc),
                    retries=retries,
                )
                retry_budget.clear(dedup)
                if msg_id:
                    clear_ids.append(msg_id)
                    error_ids.append(msg_id)
            else:
                has_pending_failures = True

    if error_ids:
        report_offline_error(client, process_id=process_id, message_ids=error_ids)

    # If there are no pending failures, clear whole process_id even when message IDs are absent.
    # If there are pending failures, clear only explicitly successful/DLQ'ed message IDs.
    if (not has_pending_failures) or clear_ids:
        clear_processed(client, process_id=process_id, message_ids=clear_ids)
    retry_budget.save()
    return len(events)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Bitrix24 offline events worker")
    parser.add_argument("--sleep", type=float, default=3.0, help="Sleep seconds between polling cycles")
    parser.add_argument("--once", action="store_true", help="Run one polling iteration and exit")
    parser.add_argument("--max-retries", type=int, default=5, help="Retry budget per dedup event key")
    parser.add_argument(
        "--state-file",
        default=".runtime/offline_retry_state.json",
        help="Path to retry state JSON",
    )
    parser.add_argument(
        "--dlq-file",
        default=".runtime/offline_dlq.jsonl",
        help="Path to DLQ jsonl output",
    )
    parser.add_argument(
        "--application-token",
        default=None,
        help="Expected application_token for event validation (optional)",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()

    # Setup graceful shutdown handler
    shutdown = GracefulShutdown()

    tenant, token_store = load_tenant_config_from_env()
    tenant_key = tenant.domain
    client = Bitrix24Client(tenant, token_store=token_store)
    retry_budget = RetryBudget(pathlib.Path(args.state_file), max_retries=args.max_retries)
    dlq_path = pathlib.Path(args.dlq_file)

    consecutive_errors = 0
    max_consecutive_errors = 10

    while not shutdown.should_stop:
        try:
            count = run_once(
                client,
                tenant_key=tenant_key,
                retry_budget=retry_budget,
                dlq_path=dlq_path,
                application_token=args.application_token,
            )
            consecutive_errors = 0  # Reset on success

            if args.once:
                print(f"Processed batch size: {count}")
                return
            if count == 0:
                time.sleep(args.sleep)
        except BitrixAPIError as exc:
            consecutive_errors += 1
            print(f"Bitrix API error: code={exc.code} status={exc.status} msg={exc}")

            # Circuit breaker for fatal errors
            if exc.fatal:
                print(f"FATAL: Error code {exc.code} is not recoverable. Exiting.")
                sys.exit(1)

            if args.once:
                return

            # Circuit breaker for too many consecutive errors
            if consecutive_errors >= max_consecutive_errors:
                print(f"FATAL: {consecutive_errors} consecutive errors. Exiting to prevent infinite loop.")
                sys.exit(1)

            time.sleep(args.sleep)
        except KeyboardInterrupt:
            print("\nInterrupted by user")
            break

    print("Worker stopped gracefully")


if __name__ == "__main__":
    main()
```

