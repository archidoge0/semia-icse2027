---
name: sophiie
description: Manage your Sophiie sales pipeline — leads, inquiries, appointments, FAQs, policies, SMS, and calls via the Sophiie REST API.
metadata:
  openclaw:
    requires:
      env:
        - SOPHIIE_API_KEY
      bins:
        - curl
        - jq
    primaryEnv: SOPHIIE_API_KEY
    emoji: "📞"
    homepage: https://docs.sophiie.ai
    files:
      - SKILL.md
      - README.md
      - scripts/sophiie.sh
---

# Sophiie — Sales Pipeline Management

Sophiie is a B2B SaaS platform for sales pipeline management. Organizations get AI-powered virtual assistant agents that handle calls, SMS, and lead management. This skill lets you manage your Sophiie pipeline via natural language.

## Authentication

All requests use `Authorization: Bearer <key>` where the key is `SOPHIIE_API_KEY`. Keys are prefixed `sk_live_*` (production) or `sk_test_*` (sandbox).

- **Base URL**: `https://api.sophiie.ai`
- **Rate limit**: 60 requests/minute
- **All responses**: JSON

## External Endpoints

| Method | URL | Data Sent |
|--------|-----|-----------|
| GET | `https://api.sophiie.ai/v1/leads` | Query: page, limit |
| GET | `https://api.sophiie.ai/v1/leads/{id}` | None |
| POST | `https://api.sophiie.ai/v1/leads` | Body: firstName, lastName, email, phone, suburb, businessName, socials |
| PUT | `https://api.sophiie.ai/v1/leads/{id}` | Body: firstName, lastName, email, phone, suburb, businessName, socials |
| DELETE | `https://api.sophiie.ai/v1/leads/{id}` | None |
| GET | `https://api.sophiie.ai/v1/leads/{id}/notes` | Query: page, limit |
| GET | `https://api.sophiie.ai/v1/leads/{id}/activities` | Query: page, limit |
| GET | `https://api.sophiie.ai/v1/inquiries` | Query: page, limit, leadId, expand |
| GET | `https://api.sophiie.ai/v1/inquiries/{id}` | None |
| GET | `https://api.sophiie.ai/v1/appointments` | Query: page, limit, leadId |
| POST | `https://api.sophiie.ai/v1/calls` | Body: name, phoneNumber, mode, custom_instructions |
| POST | `https://api.sophiie.ai/v1/sms` | Body: userId, leadId, message, messageThreadId |
| GET | `https://api.sophiie.ai/v1/faqs` | Query: page, limit |
| POST | `https://api.sophiie.ai/v1/faqs` | Body: question, answer, isActive |
| PUT | `https://api.sophiie.ai/v1/faqs/{id}` | Body: question, answer, isActive |
| DELETE | `https://api.sophiie.ai/v1/faqs/{id}` | None |
| GET | `https://api.sophiie.ai/v1/policies` | Query: page, limit |
| POST | `https://api.sophiie.ai/v1/policies` | Body: title, content, isActive |
| PUT | `https://api.sophiie.ai/v1/policies/{id}` | Body: title, content, isActive |
| DELETE | `https://api.sophiie.ai/v1/policies/{id}` | None |
| GET | `https://api.sophiie.ai/v1/members` | Query: page, limit |
| GET | `https://api.sophiie.ai/v1/organization` | None |
| GET | `https://api.sophiie.ai/v1/organization/availability` | None |
| GET | `https://api.sophiie.ai/v1/organization/members` | Query: page, limit |
| GET | `https://api.sophiie.ai/v1/organization/services` | None |
| GET | `https://api.sophiie.ai/v1/organization/products` | None |

## Security & Privacy

- The `SOPHIIE_API_KEY` is **never** logged, printed, or echoed in output
- All requests use **HTTPS only**
- No data is cached locally — every command fetches live from the API
- All user input is sanitized via `jq -n` (never string-interpolated into JSON bodies)
- The skill has **read-only access** to `SOPHIIE_API_KEY` — it cannot modify or delete the environment variable

## Command Reference

All commands are run via `scripts/sophiie.sh <domain> <action> [options]`.

### Leads

**`leads list`** — List all leads in the pipeline
```
--page <n>    Page number (default: 1)
--limit <n>   Items per page (default: 50, max: 100)
```
Use when the user wants to see their pipeline, check leads, or browse contacts.

**`leads get <id>`** — Get full details for a specific lead
Use when the user asks about a specific lead by name or ID. Lead IDs start with `ld_`.

**`leads create`** — Create a new lead
```
--firstName <name>      Required (min 2 chars)
--suburb <suburb>       Required
--lastName <name>       Optional
--email <email>         Optional (valid email)
--phone <number>        Optional (E.164 format, e.g. +61412345678)
--businessName <name>   Optional
--instagram <handle>    Optional
--facebook <handle>     Optional
```
Use when the user wants to add a new contact or lead to their pipeline.

**`leads update <id>`** — Update an existing lead
Same options as create, but all are optional. At least one field must be provided.
Use when the user wants to change lead details.

**`leads delete <id>`** — Delete a lead (soft delete)
Use when the user explicitly asks to remove a lead. **Always confirm before deleting.**

**`leads notes <id>`** — List notes for a lead
```
--page <n>    Page number (default: 1)
--limit <n>   Items per page (default: 50, max: 100)
```
Use when the user asks about notes or history on a specific lead.

**`leads activities <id>`** — List activity log for a lead
```
--page <n>    Page number (default: 1)
--limit <n>   Items per page (default: 50, max: 100)
```
Use when the user wants to see what happened with a lead (timeline, events).

### Inquiries

**`inquiries list`** — List all inquiries
```
--page <n>       Page number (default: 1)
--limit <n>      Items per page (default: 50, max: 100)
--leadId <id>    Filter by lead ID (ld_...)
--expand <type>  Expand related data: "external", "lead", or "both"
```
Use when the user asks about incoming inquiries, messages, or calls received.

**`inquiries get <id>`** — Get full inquiry details with source data
Returns the inquiry with expanded source data (call transcripts, SMS messages, webform submissions, etc.) depending on the inquiry source type (CALL, SMS, EMAIL, CHATBOT, WEBFORM).
Use when the user wants details on a specific inquiry.

### FAQs

**`faqs list`** — List all FAQs
```
--page <n>    Page number (default: 1)
--limit <n>   Items per page (default: 50, max: 100)
```
Use when the user wants to see their knowledge base or FAQ entries.

**`faqs create`** — Create a new FAQ
```
--question <text>    Required (max 255 chars)
--answer <text>      Required
--isActive <bool>    Optional (true/false)
```
Use when the user wants to add to their AI agent's knowledge base.

**`faqs update <id>`** — Update an FAQ (ID is a number)
Same options as create, all optional.
Use when the user wants to change an existing FAQ entry.

**`faqs delete <id>`** — Delete an FAQ (soft delete)
**Always confirm before deleting.**

### Policies

**`policies list`** — List all policies
```
--page <n>    Page number (default: 1)
--limit <n>   Items per page (default: 50, max: 100)
```
Use when the user asks about their business policies.

**`policies create`** — Create a new policy
```
--title <text>      Required (min 2, max 255 chars)
--content <text>    Required (min 2 chars)
--isActive <bool>   Optional (true/false)
```
Use when the user wants to add a business policy for their AI agent.

**`policies update <id>`** — Update a policy (ID is a number)
Same options as create, all optional.

**`policies delete <id>`** — Delete a policy (soft delete)
**Always confirm before deleting.**

### Communication

**`calls send`** — Initiate an outbound AI call
```
--name <name>                 Required — name of person being called
--phoneNumber <number>        Required — E.164 format (e.g. +61412345678)
--mode <mode>                 Optional — "normal" (default) or "transfer_only"
--custom_instructions <text>  Optional — required when mode is "transfer_only"
```
Use when the user wants to call someone. **Always confirm the phone number before calling.**

**`sms send`** — Send an SMS message
```
--userId <id>             Required — sender user ID (usr_...)
--leadId <id>             Required — recipient lead ID (ld_...)
--message <text>          Required — message text (min 2 chars)
--messageThreadId <n>     Optional — existing thread ID (number); omit to start new thread
```
Use when the user wants to text a lead. You need to know the userId — use `members list` first if needed.

### Appointments

**`appointments list`** — List all appointments
```
--page <n>       Page number (default: 1)
--limit <n>      Items per page (default: 50, max: 100)
--leadId <id>    Filter by lead ID (ld_...)
```
Use when the user asks about upcoming appointments or scheduled meetings.

### Organization

**`org get`** — Get organization details (name, timezone, currency, etc.)
Use when the user asks about their org settings or business info.

**`org availability`** — Get business hours / availability schedules
Use when the user asks about working hours or availability.

**`org members`** — List organization members with roles
```
--page <n>    Page number (default: 1)
--limit <n>   Items per page (default: 50, max: 100)
```
Use when the user asks about team members (returns membership-level data with positions/avatars).

**`org services`** — List services offered (grouped by category)
Use when the user asks about their service offerings.

**`org products`** — List products offered (grouped by category)
Use when the user asks about their product catalog.

### Members

**`members list`** — List all organization members
```
--page <n>    Page number (default: 1)
--limit <n>   Items per page (default: 50, max: 100)
```
Use when you need user IDs (usr_...) for operations like sending SMS. Returns user-level data with roles.

## Decision Guide

| User intent | Command(s) |
|-------------|-----------|
| "Check my pipeline" / "Show leads" | `leads list` |
| "Tell me about [lead name]" | `leads list` → find by name → `leads get <id>` |
| "Add a new lead" / "New contact" | `leads create` |
| "Update [lead]'s phone number" | `leads update <id> --phone <number>` |
| "Remove this lead" | `leads delete <id>` (confirm first) |
| "What inquiries came in?" | `inquiries list` |
| "Show me that call transcript" | `inquiries get <id>` |
| "Any appointments today?" | `appointments list` |
| "Call [person]" / "Ring [number]" | `calls send` (confirm number first) |
| "Text [lead] about [topic]" | `members list` → get userId → `sms send` |
| "Update the knowledge base" | `faqs list` → then `faqs create` or `faqs update` |
| "Add a refund policy" | `policies create` |
| "What are our business hours?" | `org availability` |
| "Who's on the team?" | `members list` or `org members` |
| "What services do we offer?" | `org services` |

## Pagination

All list endpoints return paginated responses:
```json
{
  "items": [...],
  "totalPages": 5,
  "currentPage": 1,
  "totalCount": 237
}
```

- Default: page 1, 50 items per page
- Maximum: 100 items per page
- **Always check `totalPages`** — if there are more pages, tell the user and offer to fetch the next page

## Error Reference

| Code | Meaning | What to tell the user |
|------|---------|----------------------|
| 401 | Invalid or missing API key | "Your API key appears to be invalid. Check SOPHIIE_API_KEY." |
| 404 | Resource not found | "That [lead/inquiry/etc.] wasn't found. Double-check the ID." |
| 409 | Conflict (duplicate lead) | "A lead with that info already exists." |
| 429 | Rate limited | "Too many requests. Wait a moment and try again." |
| 500 | Server error | "Something went wrong on Sophiie's end. Try again shortly." |

Error responses have this shape:
```json
{
  "success": false,
  "message": "...",
  "error": { "status": 401, "message": "..." }
}
```

## [Additional Markdown]

### README.md

# Sophiie — OpenClaw Skill

Manage your [Sophiie](https://sophiie.ai) sales pipeline from any OpenClaw-compatible AI agent. Create and manage leads, view inquiries, send SMS and calls, manage FAQs and policies, and more — all via natural language.

## Setup

1. **Get your API key** from Sophiie Dashboard → Settings → API Keys
2. **Set the environment variable**:
   ```bash
   export SOPHIIE_API_KEY="sk_live_your_key_here"
   ```
3. **Install the skill**:
   ```bash
   clawhub install sophiie
   ```

## Requirements

- `curl` and `jq` (pre-installed on most systems)
- A valid Sophiie API key (Pro or Enterprise plan)

## Quick Examples

```
> Show me my leads
# Fetches your lead pipeline

> Add a new lead: John Smith from Sydney, email john@example.com
# Creates a lead with the provided details

> What inquiries came in today?
# Lists recent inquiries

> Text lead ld_abc123 "Hi, following up on your inquiry"
# Sends an SMS to the lead

> Update our refund policy to include a 30-day window
# Creates or updates a business policy

> What are our business hours?
# Shows availability schedules
```

## Commands

| Domain | Actions |
|--------|---------|
| **leads** | `list`, `get`, `create`, `update`, `delete`, `notes`, `activities` |
| **inquiries** | `list`, `get` |
| **faqs** | `list`, `create`, `update`, `delete` |
| **policies** | `list`, `create`, `update`, `delete` |
| **calls** | `send` |
| **sms** | `send` |
| **appointments** | `list` |
| **org** | `get`, `availability`, `members`, `services`, `products` |
| **members** | `list` |

**26 endpoints** covering the full Sophiie REST API (v1).

## Rate Limits

60 requests per minute. The skill handles pagination automatically — list endpoints default to 50 items per page (max 100).

## Links

- [Sophiie Documentation](https://docs.sophiie.ai)
- [Sophiie Dashboard](https://app.sophiie.ai)
- [API Reference](https://docs.sophiie.ai/api)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "tomc98",
  "slug": "sophiie",
  "displayName": "Sophiie AI Office Manager",
  "latest": {
    "version": "0.0.3",
    "publishedAt": 1771395667351,
    "commit": "https://github.com/openclaw/skills/commit/ac271fb8c45de368f468d1e0901512c9f1f8e5db"
  },
  "history": []
}
```

### scripts/sophiie.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

BASE_URL="https://api.sophiie.ai"

# --- Env validation ---
if [[ -z "${SOPHIIE_API_KEY:-}" ]]; then
  echo '{"error":"SOPHIIE_API_KEY is not set. Get your key from Sophiie Dashboard → Settings → API Keys."}' >&2
  exit 1
fi

# --- HTTP helpers ---
_auth_header="Authorization: Bearer ${SOPHIIE_API_KEY}"

_get() {
  local path="$1"; shift
  curl -s --fail-with-body -H "$_auth_header" "$@" "${BASE_URL}${path}"
}

_post() {
  local path="$1" body="$2"
  curl -s --fail-with-body -X POST \
    -H "$_auth_header" \
    -H "Content-Type: application/json" \
    -d "$body" \
    "${BASE_URL}${path}"
}

_put() {
  local path="$1" body="$2"
  curl -s --fail-with-body -X PUT \
    -H "$_auth_header" \
    -H "Content-Type: application/json" \
    -d "$body" \
    "${BASE_URL}${path}"
}

_delete() {
  local path="$1"
  curl -s --fail-with-body -X DELETE \
    -H "$_auth_header" \
    "${BASE_URL}${path}"
}

_usage() {
  cat <<'EOF'
Usage: sophiie.sh <domain> <action> [options]

Domains & actions:
  leads        list | get <id> | create | update <id> | delete <id> | notes <id> | activities <id>
  inquiries    list | get <id>
  faqs         list | create | update <id> | delete <id>
  policies     list | create | update <id> | delete <id>
  calls        send
  sms          send
  appointments list
  org          get | availability | members | services | products
  members      list

Run with --help after any action for option details.
EOF
  exit 1
}

# --- Pagination query string builder ---
_pagination_qs() {
  local page="${1:-}" limit="${2:-}"
  local qs=""
  [[ -n "$page" ]] && qs="page=${page}"
  [[ -n "$limit" ]] && { [[ -n "$qs" ]] && qs="${qs}&limit=${limit}" || qs="limit=${limit}"; }
  echo "$qs"
}

# ============================================================
# LEADS
# ============================================================

cmd_leads_list() {
  local page="" limit=""
  while [[ $# -gt 0 ]]; do
    case "$1" in
      --page)  page="$2"; shift 2 ;;
      --limit) limit="$2"; shift 2 ;;
      *) echo "Unknown option: $1" >&2; exit 1 ;;
    esac
  done
  local qs; qs=$(_pagination_qs "$page" "$limit")
  _get "/v1/leads${qs:+?$qs}"
}

cmd_leads_get() {
  local id="${1:?Lead ID required (ld_...)}"
  _get "/v1/leads/${id}"
}

cmd_leads_create() {
  local first_name="" last_name="" email="" phone="" suburb="" business_name="" instagram="" facebook=""
  while [[ $# -gt 0 ]]; do
    case "$1" in
      --firstName)    first_name="$2"; shift 2 ;;
      --lastName)     last_name="$2"; shift 2 ;;
      --email)        email="$2"; shift 2 ;;
      --phone)        phone="$2"; shift 2 ;;
      --suburb)       suburb="$2"; shift 2 ;;
      --businessName) business_name="$2"; shift 2 ;;
      --instagram)    instagram="$2"; shift 2 ;;
      --facebook)     facebook="$2"; shift 2 ;;
      *) echo "Unknown option: $1" >&2; exit 1 ;;
    esac
  done

  [[ -z "$first_name" ]] && { echo '{"error":"--firstName is required"}' >&2; exit 1; }
  [[ -z "$suburb" ]] && { echo '{"error":"--suburb is required"}' >&2; exit 1; }

  local body
  body=$(jq -n \
    --arg fn "$first_name" \
    --arg ln "$last_name" \
    --arg em "$email" \
    --arg ph "$phone" \
    --arg sb "$suburb" \
    --arg bn "$business_name" \
    --arg ig "$instagram" \
    --arg fb "$facebook" \
    '{firstName: $fn, suburb: $sb}
     + (if $ln != "" then {lastName: $ln} else {} end)
     + (if $em != "" then {email: $em} else {} end)
     + (if $ph != "" then {phone: $ph} else {} end)
     + (if $bn != "" then {businessName: $bn} else {} end)
     + (if ($ig != "" or $fb != "") then {socials:
         ((if $ig != "" then {instagram: $ig} else {} end)
        + (if $fb != "" then {facebook: $fb} else {} end))
       } else {} end)')

  _post "/v1/leads" "$body"
}

cmd_leads_update() {
  local id="${1:?Lead ID required (ld_...)}"; shift
  local first_name="" last_name="" email="" phone="" suburb="" business_name="" instagram="" facebook=""
  local has_field=false
  while [[ $# -gt 0 ]]; do
    has_field=true
    case "$1" in
      --firstName)    first_name="$2"; shift 2 ;;
      --lastName)     last_name="$2"; shift 2 ;;
      --email)        email="$2"; shift 2 ;;
      --phone)        phone="$2"; shift 2 ;;
      --suburb)       suburb="$2"; shift 2 ;;
      --businessName) business_name="$2"; shift 2 ;;
      --instagram)    instagram="$2"; shift 2 ;;
      --facebook)     facebook="$2"; shift 2 ;;
      *) echo "Unknown option: $1" >&2; exit 1 ;;
    esac
  done

  [[ "$has_field" == "false" ]] && { echo '{"error":"At least one field is required for update"}' >&2; exit 1; }

  local body
  body=$(jq -n \
    --arg fn "$first_name" \
    --arg ln "$last_name" \
    --arg em "$email" \
    --arg ph "$phone" \
    --arg sb "$suburb" \
    --arg bn "$business_name" \
    --arg ig "$instagram" \
    --arg fb "$facebook" \
    '(if $fn != "" then {firstName: $fn} else {} end)
     + (if $ln != "" then {lastName: $ln} else {} end)
     + (if $em != "" then {email: $em} else {} end)
     + (if $ph != "" then {phone: $ph} else {} end)
     + (if $sb != "" then {suburb: $sb} else {} end)
     + (if $bn != "" then {businessName: $bn} else {} end)
     + (if ($ig != "" or $fb != "") then {socials:
         ((if $ig != "" then {instagram: $ig} else {} end)
        + (if $fb != "" then {facebook: $fb} else {} end))
       } else {} end)')

  _put "/v1/leads/${id}" "$body"
}

cmd_leads_delete() {
  local id="${1:?Lead ID required (ld_...)}"
  _delete "/v1/leads/${id}"
}

cmd_leads_notes() {
  local id="${1:?Lead ID required (ld_...)}"; shift
  local page="" limit=""
  while [[ $# -gt 0 ]]; do
    case "$1" in
      --page)  page="$2"; shift 2 ;;
      --limit) limit="$2"; shift 2 ;;
      *) echo "Unknown option: $1" >&2; exit 1 ;;
    esac
  done
  local qs; qs=$(_pagination_qs "$page" "$limit")
  _get "/v1/leads/${id}/notes${qs:+?$qs}"
}

cmd_leads_activities() {
  local id="${1:?Lead ID required (ld_...)}"; shift
  local page="" limit=""
  while [[ $# -gt 0 ]]; do
    case "$1" in
      --page)  page="$2"; shift 2 ;;
      --limit) limit="$2"; shift 2 ;;
      *) echo "Unknown option: $1" >&2; exit 1 ;;
    esac
  done
  local qs; qs=$(_pagination_qs "$page" "$limit")
  _get "/v1/leads/${id}/activities${qs:+?$qs}"
}

# ============================================================
# INQUIRIES
# ============================================================

cmd_inquiries_list() {
  local page="" limit="" lead_id="" expand=""
  while [[ $# -gt 0 ]]; do
    case "$1" in
      --page)   page="$2"; shift 2 ;;
      --limit)  limit="$2"; shift 2 ;;
      --leadId) lead_id="$2"; shift 2 ;;
      --expand) expand="$2"; shift 2 ;;
      *) echo "Unknown option: $1" >&2; exit 1 ;;
    esac
  done
  local qs; qs=$(_pagination_qs "$page" "$limit")
  [[ -n "$lead_id" ]] && { [[ -n "$qs" ]] && qs="${qs}&leadId=${lead_id}" || qs="leadId=${lead_id}"; }
  [[ -n "$expand" ]] && { [[ -n "$qs" ]] && qs="${qs}&expand=${expand}" || qs="expand=${expand}"; }
  _get "/v1/inquiries${qs:+?$qs}"
}

cmd_inquiries_get() {
  local id="${1:?Inquiry ID required}"
  _get "/v1/inquiries/${id}"
}

# ============================================================
# FAQS
# ============================================================

cmd_faqs_list() {
  local page="" limit=""
  while [[ $# -gt 0 ]]; do
    case "$1" in
      --page)  page="$2"; shift 2 ;;
      --limit) limit="$2"; shift 2 ;;
      *) echo "Unknown option: $1" >&2; exit 1 ;;
    esac
  done
  local qs; qs=$(_pagination_qs "$page" "$limit")
  _get "/v1/faqs${qs:+?$qs}"
}

cmd_faqs_create() {
  local question="" answer="" is_active=""
  while [[ $# -gt 0 ]]; do
    case "$1" in
      --question) question="$2"; shift 2 ;;
      --answer)   answer="$2"; shift 2 ;;
      --isActive) is_active="$2"; shift 2 ;;
      *) echo "Unknown option: $1" >&2; exit 1 ;;
    esac
  done

  [[ -z "$question" ]] && { echo '{"error":"--question is required"}' >&2; exit 1; }
  [[ -z "$answer" ]] && { echo '{"error":"--answer is required"}' >&2; exit 1; }

  local body
  body=$(jq -n \
    --arg q "$question" \
    --arg a "$answer" \
    --arg ia "$is_active" \
    '{question: $q, answer: $a}
     + (if $ia == "true" then {isActive: true}
        elif $ia == "false" then {isActive: false}
        else {} end)')

  _post "/v1/faqs" "$body"
}

cmd_faqs_update() {
  local id="${1:?FAQ ID required (number)}"; shift
  local question="" answer="" is_active=""
  while [[ $# -gt 0 ]]; do
    case "$1" in
      --question) question="$2"; shift 2 ;;
      --answer)   answer="$2"; shift 2 ;;
      --isActive) is_active="$2"; shift 2 ;;
      *) echo "Unknown option: $1" >&2; exit 1 ;;
    esac
  done

  local body
  body=$(jq -n \
    --arg q "$question" \
    --arg a "$answer" \
    --arg ia "$is_active" \
    '(if $q != "" then {question: $q} else {} end)
     + (if $a != "" then {answer: $a} else {} end)
     + (if $ia == "true" then {isActive: true}
        elif $ia == "false" then {isActive: false}
        else {} end)')

  _put "/v1/faqs/${id}" "$body"
}

cmd_faqs_delete() {
  local id="${1:?FAQ ID required (number)}"
  _delete "/v1/faqs/${id}"
}

# ============================================================
# POLICIES
# ============================================================

cmd_policies_list() {
  local page="" limit=""
  while [[ $# -gt 0 ]]; do
    case "$1" in
      --page)  page="$2"; shift 2 ;;
      --limit) limit="$2"; shift 2 ;;
      *) echo "Unknown option: $1" >&2; exit 1 ;;
    esac
  done
  local qs; qs=$(_pagination_qs "$page" "$limit")
  _get "/v1/policies${qs:+?$qs}"
}

cmd_policies_create() {
  local title="" content="" is_active=""
  while [[ $# -gt 0 ]]; do
    case "$1" in
      --title)    title="$2"; shift 2 ;;
      --content)  content="$2"; shift 2 ;;
      --isActive) is_active="$2"; shift 2 ;;
      *) echo "Unknown option: $1" >&2; exit 1 ;;
    esac
  done

  [[ -z "$title" ]] && { echo '{"error":"--title is required"}' >&2; exit 1; }
  [[ -z "$content" ]] && { echo '{"error":"--content is required"}' >&2; exit 1; }

  local body
  body=$(jq -n \
    --arg t "$title" \
    --arg c "$content" \
    --arg ia "$is_active" \
    '{title: $t, content: $c}
     + (if $ia == "true" then {isActive: true}
        elif $ia == "false" then {isActive: false}
        else {} end)')

  _post "/v1/policies" "$body"
}

cmd_policies_update() {
  local id="${1:?Policy ID required (number)}"; shift
  local title="" content="" is_active=""
  while [[ $# -gt 0 ]]; do
    case "$1" in
      --title)    title="$2"; shift 2 ;;
      --content)  content="$2"; shift 2 ;;
      --isActive) is_active="$2"; shift 2 ;;
      *) echo "Unknown option: $1" >&2; exit 1 ;;
    esac
  done

  local body
  body=$(jq -n \
    --arg t "$title" \
    --arg c "$content" \
    --arg ia "$is_active" \
    '(if $t != "" then {title: $t} else {} end)
     + (if $c != "" then {content: $c} else {} end)
     + (if $ia == "true" then {isActive: true}
        elif $ia == "false" then {isActive: false}
        else {} end)')

  _put "/v1/policies/${id}" "$body"
}

cmd_policies_delete() {
  local id="${1:?Policy ID required (number)}"
  _delete "/v1/policies/${id}"
}

# ============================================================
# CALLS
# ============================================================

cmd_calls_send() {
  local name="" phone="" mode="" instructions=""
  while [[ $# -gt 0 ]]; do
    case "$1" in
      --name)                name="$2"; shift 2 ;;
      --phoneNumber)         phone="$2"; shift 2 ;;
      --mode)                mode="$2"; shift 2 ;;
      --custom_instructions) instructions="$2"; shift 2 ;;
      *) echo "Unknown option: $1" >&2; exit 1 ;;
    esac
  done

  [[ -z "$name" ]] && { echo '{"error":"--name is required"}' >&2; exit 1; }
  [[ -z "$phone" ]] && { echo '{"error":"--phoneNumber is required"}' >&2; exit 1; }

  local body
  body=$(jq -n \
    --arg n "$name" \
    --arg p "$phone" \
    --arg m "$mode" \
    --arg ci "$instructions" \
    '{name: $n, phoneNumber: $p}
     + (if $m != "" then {mode: $m} else {} end)
     + (if $ci != "" then {custom_instructions: $ci} else {} end)')

  _post "/v1/calls" "$body"
}

# ============================================================
# SMS
# ============================================================

cmd_sms_send() {
  local user_id="" lead_id="" message="" thread_id=""
  while [[ $# -gt 0 ]]; do
    case "$1" in
      --userId)          user_id="$2"; shift 2 ;;
      --leadId)          lead_id="$2"; shift 2 ;;
      --message)         message="$2"; shift 2 ;;
      --messageThreadId) thread_id="$2"; shift 2 ;;
      *) echo "Unknown option: $1" >&2; exit 1 ;;
    esac
  done

  [[ -z "$user_id" ]] && { echo '{"error":"--userId is required (usr_...)"}' >&2; exit 1; }
  [[ -z "$lead_id" ]] && { echo '{"error":"--leadId is required (ld_...)"}' >&2; exit 1; }
  [[ -z "$message" ]] && { echo '{"error":"--message is required"}' >&2; exit 1; }

  local body
  body=$(jq -n \
    --arg uid "$user_id" \
    --arg lid "$lead_id" \
    --arg msg "$message" \
    --arg tid "$thread_id" \
    '{userId: $uid, leadId: $lid, message: $msg}
     + (if $tid != "" then {messageThreadId: ($tid | tonumber)} else {} end)')

  _post "/v1/sms" "$body"
}

# ============================================================
# APPOINTMENTS
# ============================================================

cmd_appointments_list() {
  local page="" limit="" lead_id=""
  while [[ $# -gt 0 ]]; do
    case "$1" in
      --page)   page="$2"; shift 2 ;;
      --limit)  limit="$2"; shift 2 ;;
      --leadId) lead_id="$2"; shift 2 ;;
      *) echo "Unknown option: $1" >&2; exit 1 ;;
    esac
  done
  local qs; qs=$(_pagination_qs "$page" "$limit")
  [[ -n "$lead_id" ]] && { [[ -n "$qs" ]] && qs="${qs}&leadId=${lead_id}" || qs="leadId=${lead_id}"; }
  _get "/v1/appointments${qs:+?$qs}"
}

# ============================================================
# ORGANIZATION
# ============================================================

cmd_org_get() {
  _get "/v1/organization"
}

cmd_org_availability() {
  _get "/v1/organization/availability"
}

cmd_org_members() {
  local page="" limit=""
  while [[ $# -gt 0 ]]; do
    case "$1" in
      --page)  page="$2"; shift 2 ;;
      --limit) limit="$2"; shift 2 ;;
      *) echo "Unknown option: $1" >&2; exit 1 ;;
    esac
  done
  local qs; qs=$(_pagination_qs "$page" "$limit")
  _get "/v1/organization/members${qs:+?$qs}"
}

cmd_org_services() {
  _get "/v1/organization/services"
}

cmd_org_products() {
  _get "/v1/organization/products"
}

# ============================================================
# MEMBERS
# ============================================================

cmd_members_list() {
  local page="" limit=""
  while [[ $# -gt 0 ]]; do
    case "$1" in
      --page)  page="$2"; shift 2 ;;
      --limit) limit="$2"; shift 2 ;;
      *) echo "Unknown option: $1" >&2; exit 1 ;;
    esac
  done
  local qs; qs=$(_pagination_qs "$page" "$limit")
  _get "/v1/members${qs:+?$qs}"
}

# ============================================================
# MAIN ROUTER
# ============================================================

main() {
  [[ $# -lt 2 ]] && _usage

  local domain="$1" action="$2"; shift 2

  case "$domain" in
    leads)
      case "$action" in
        list)       cmd_leads_list "$@" ;;
        get)        cmd_leads_get "$@" ;;
        create)     cmd_leads_create "$@" ;;
        update)     cmd_leads_update "$@" ;;
        delete)     cmd_leads_delete "$@" ;;
        notes)      cmd_leads_notes "$@" ;;
        activities) cmd_leads_activities "$@" ;;
        *) echo "Unknown leads action: $action" >&2; _usage ;;
      esac
      ;;
    inquiries)
      case "$action" in
        list) cmd_inquiries_list "$@" ;;
        get)  cmd_inquiries_get "$@" ;;
        *) echo "Unknown inquiries action: $action" >&2; _usage ;;
      esac
      ;;
    faqs)
      case "$action" in
        list)   cmd_faqs_list "$@" ;;
        create) cmd_faqs_create "$@" ;;
        update) cmd_faqs_update "$@" ;;
        delete) cmd_faqs_delete "$@" ;;
        *) echo "Unknown faqs action: $action" >&2; _usage ;;
      esac
      ;;
    policies)
      case "$action" in
        list)   cmd_policies_list "$@" ;;
        create) cmd_policies_create "$@" ;;
        update) cmd_policies_update "$@" ;;
        delete) cmd_policies_delete "$@" ;;
        *) echo "Unknown policies action: $action" >&2; _usage ;;
      esac
      ;;
    calls)
      case "$action" in
        send) cmd_calls_send "$@" ;;
        *) echo "Unknown calls action: $action" >&2; _usage ;;
      esac
      ;;
    sms)
      case "$action" in
        send) cmd_sms_send "$@" ;;
        *) echo "Unknown sms action: $action" >&2; _usage ;;
      esac
      ;;
    appointments)
      case "$action" in
        list) cmd_appointments_list "$@" ;;
        *) echo "Unknown appointments action: $action" >&2; _usage ;;
      esac
      ;;
    org)
      case "$action" in
        get)          cmd_org_get ;;
        availability) cmd_org_availability ;;
        members)      cmd_org_members "$@" ;;
        services)     cmd_org_services ;;
        products)     cmd_org_products ;;
        *) echo "Unknown org action: $action" >&2; _usage ;;
      esac
      ;;
    members)
      case "$action" in
        list) cmd_members_list "$@" ;;
        *) echo "Unknown members action: $action" >&2; _usage ;;
      esac
      ;;
    *)
      _usage
      ;;
  esac
}

main "$@"
```

