---
name: posthog
description: >
  Interact with PostHog analytics via its REST API. Capture events, evaluate feature flags,
  query data with HogQL, manage persons, insights, dashboards, experiments, surveys, cohorts,
  annotations, and session recordings. Use when the user mentions "PostHog", "PostHog API",
  "PostHog events", "PostHog feature flags", "PostHog insights", "PostHog query", "HogQL",
  "PostHog persons", "PostHog dashboards", "PostHog experiments", "PostHog surveys",
  "PostHog cohorts", "PostHog recordings", "capture events PostHog", or "PostHog analytics".
metadata:
  env:
    - POSTHOG_API_KEY (required): "Personal API key — create at https://us.posthog.com/settings/user-api-keys"
    - POSTHOG_PROJECT_ID (required): "Project ID — find at https://us.posthog.com/settings/project#variables"
    - POSTHOG_PROJECT_API_KEY: "Project API key (for public capture/flags endpoints)"
    - POSTHOG_HOST: "API host (default: https://us.posthog.com)"
    - POSTHOG_INGEST_HOST: "Ingest host (default: https://us.i.posthog.com)"
---

# PostHog API Skill

Interact with PostHog via its REST API. Two types of endpoints:
- **Public** (POST-only, project API key): capture events, evaluate flags — no rate limits
- **Private** (personal API key): query, CRUD for all resources — rate limited

## Setup

1. Get personal API key: https://us.posthog.com/settings/user-api-keys
2. Get project ID: https://us.posthog.com/settings/project#variables
3. Set env vars:
   ```bash
   export POSTHOG_API_KEY="phx_..."
   export POSTHOG_PROJECT_ID="12345"
   export POSTHOG_PROJECT_API_KEY="phc_..."  # optional, for capture/flags
   # For EU Cloud:
   # export POSTHOG_HOST="https://eu.posthog.com"
   # export POSTHOG_INGEST_HOST="https://eu.i.posthog.com"
   ```
4. Verify: `bash scripts/posthog.sh whoami`

## Helper Script

`scripts/posthog.sh` wraps common operations. Run `bash scripts/posthog.sh help` for full usage.

### Examples

```bash
# Capture an event
bash scripts/posthog.sh capture "signup" "user_123" '{"plan":"pro"}'

# Evaluate feature flags
bash scripts/posthog.sh evaluate-flags "user_123"

# HogQL query — top events last 7 days
bash scripts/posthog.sh query "SELECT event, count() FROM events WHERE timestamp >= now() - INTERVAL 7 DAY GROUP BY event ORDER BY count() DESC LIMIT 20"

# List persons
bash scripts/posthog.sh list-persons 10 | jq '.results[] | {name, distinct_ids}'

# List feature flags
bash scripts/posthog.sh list-flags | jq '.results[] | {id, key, active}'

# Create a feature flag
echo '{"key":"new-dashboard","name":"New Dashboard","active":true,"filters":{"groups":[{"rollout_percentage":50}]}}' | \
  bash scripts/posthog.sh create-flag

# List dashboards
bash scripts/posthog.sh list-dashboards | jq '.results[] | {id, name}'
```

## Key Concepts

### Two API types
- **Public endpoints** (`/i/v0/e/`, `/batch/`, `/flags`): Use project API key in body. No auth header. No rate limits.
- **Private endpoints** (`/api/projects/:project_id/...`): Use personal API key via `Authorization: Bearer`. Rate limited.

### HogQL Queries
The query endpoint (`POST /api/projects/:project_id/query/`) is the most powerful way to extract data. Uses SQL-like HogQL syntax against tables: `events`, `persons`, `sessions`, `groups`, plus data warehouse tables.

Always include time ranges and LIMIT. Use timestamp-based pagination for large exports.

### Rate Limits (private endpoints)
| Type | Limit |
|------|-------|
| Analytics (insights, persons, recordings) | 240/min, 1200/hr |
| Query endpoint | 2400/hr |
| Feature flag local evaluation | 600/min |
| Other CRUD | 480/min, 4800/hr |

Limits apply per organization. On 429: back off and retry.

### Domains
| Cloud | Public | Private |
|-------|--------|---------|
| US | `us.i.posthog.com` | `us.posthog.com` |
| EU | `eu.i.posthog.com` | `eu.posthog.com` |

### Events API (deprecated)
The `/api/projects/:project_id/events/` endpoint is deprecated. Use HogQL queries or batch exports instead.

## Direct curl

```bash
# Private endpoint
curl -H "Authorization: Bearer $POSTHOG_API_KEY" \
  "$POSTHOG_HOST/api/projects/$POSTHOG_PROJECT_ID/feature_flags/"

# HogQL query
curl -H "Authorization: Bearer $POSTHOG_API_KEY" \
  -H "Content-Type: application/json" \
  -X POST -d '{"query":{"kind":"HogQLQuery","query":"SELECT count() FROM events WHERE timestamp >= now() - INTERVAL 1 DAY"}}' \
  "$POSTHOG_HOST/api/projects/$POSTHOG_PROJECT_ID/query/"

# Capture event (public)
curl -H "Content-Type: application/json" \
  -X POST -d '{"api_key":"'$POSTHOG_PROJECT_API_KEY'","event":"test","distinct_id":"u1"}' \
  "$POSTHOG_INGEST_HOST/i/v0/e/"
```

## Full API Reference

See [references/api-endpoints.md](references/api-endpoints.md) for complete endpoint listing with parameters, body schemas, scopes, and response formats.

Sections: Public Endpoints (Capture, Batch, Flags), Private Endpoints (Persons, Feature Flags, Insights, Dashboards, Annotations, Cohorts, Experiments, Surveys, Actions, Session Recordings, Users, Definitions), Query API (HogQL).

## [Additional Markdown]

### references/api-endpoints.md

# PostHog API — Endpoint Reference

## Table of Contents

- [Domains & Authentication](#domains--authentication)
- [Public Endpoints (Project API Key)](#public-endpoints-project-api-key)
- [Private Endpoints (Personal API Key)](#private-endpoints-personal-api-key)
- [Query API (HogQL)](#query-api-hogql)
- [Rate Limits](#rate-limits)
- [Pagination](#pagination)

---

## Domains & Authentication

| Cloud | Public endpoints | Private endpoints |
|-------|-----------------|-------------------|
| US | `https://us.i.posthog.com` | `https://us.posthog.com` |
| EU | `https://eu.i.posthog.com` | `https://eu.posthog.com` |
| Self-hosted | Your domain | Your domain |

### Public endpoints (no auth needed)
Use project API key in request body as `api_key`.

### Private endpoints
Use personal API key via `Authorization: Bearer <key>` header.

---

## Public Endpoints (Project API Key)

These are POST-only, no rate limits, no sensitive data returned.

### Capture — `/i/v0/e/`

Single event capture:
```json
{
  "api_key": "<project_api_key>",
  "event": "event_name",
  "distinct_id": "user_123",
  "properties": {"plan": "pro"},
  "timestamp": "2024-01-15T10:30:00Z"
}
```

Special event types (same endpoint, different `event` field):
- `$identify` — Set person properties via `$set` / `$set_once`
- `$create_alias` — Merge distinct IDs (property: `alias`)
- `$groupidentify` — Create/update group (properties: `$group_type`, `$group_key`, `$group_set`)
- `$pageview` — Page view (properties: `$current_url`, `$session_id`)
- `$screen` — Mobile screen view (property: `$screen_name`)
- `survey sent` / `survey shown` / `survey dismissed` — Survey events (property: `$survey_id`)

Anonymous events: Set `"$process_person_profile": false` in properties.

### Batch — `/batch/`

Multiple events in one request (body < 20MB):
```json
{
  "api_key": "<project_api_key>",
  "historical_migration": false,
  "batch": [
    {"event": "evt1", "properties": {"distinct_id": "u1"}, "timestamp": "..."},
    {"event": "evt2", "properties": {"distinct_id": "u1"}}
  ]
}
```

Set `historical_migration: true` for data migrations.

### Feature Flags — `/flags?v=2`

Evaluate flags for a user:
```json
{
  "api_key": "<project_api_key>",
  "distinct_id": "user_123",
  "groups": {"company": "acme_inc"}
}
```

Add `&config=true` for PostHog config alongside flags.

Response includes `flags` object with `enabled`, `variant`, `reason`, `metadata` per flag.

---

## Private Endpoints (Personal API Key)

Base path: `/api/projects/:project_id/` (or `/api/environments/:project_id/` for some)

### Persons

| Method | Path | Scope | Description |
|--------|------|-------|-------------|
| GET | `/api/environments/:project_id/persons/` | person:read | List persons (query: `distinct_id`, `email`, `search`, `properties`, `limit`, `offset`) |
| GET | `/api/environments/:project_id/persons/:id/` | person:read | Get person |
| PATCH | `/api/environments/:project_id/persons/:id/` | person:write | Update person properties |
| POST | `/api/environments/:project_id/persons/:id/delete_property/` | person:write | Delete property |
| POST | `/api/environments/:project_id/persons/:id/split/` | person:write | Split person |
| POST | `/api/environments/:project_id/persons/bulk_delete/` | person:write | Bulk delete persons |
| POST | `/api/environments/:project_id/persons/batch_by_distinct_ids/` | person:read | Batch lookup by distinct IDs |
| GET | `/api/environments/:project_id/persons/cohorts/` | person:read | List person cohorts |

### Feature Flags

| Method | Path | Scope | Description |
|--------|------|-------|-------------|
| GET | `/api/projects/:project_id/feature_flags/` | feature_flag:read | List flags (query: `active`, `type`, `search`, `tags`) |
| POST | `/api/projects/:project_id/feature_flags/` | feature_flag:write | Create flag (body: `key`, `name`, `filters`, `active`) |
| GET | `/api/projects/:project_id/feature_flags/:id/` | feature_flag:read | Get flag |
| PATCH | `/api/projects/:project_id/feature_flags/:id/` | feature_flag:write | Update flag |
| DELETE | `/api/projects/:project_id/feature_flags/:id/` | feature_flag:write | Delete flag |

### Insights

| Method | Path | Scope | Description |
|--------|------|-------|-------------|
| GET | `/api/projects/:project_id/insights/` | insight:read | List insights |
| POST | `/api/projects/:project_id/insights/` | insight:write | Create insight (body: `name`, `query`, `dashboards`) |
| GET | `/api/projects/:project_id/insights/:id/` | insight:read | Get insight |
| PATCH | `/api/projects/:project_id/insights/:id/` | insight:write | Update insight |
| DELETE | `/api/projects/:project_id/insights/:id/` | insight:write | Delete insight |

### Dashboards

| Method | Path | Scope | Description |
|--------|------|-------|-------------|
| GET | `/api/projects/:project_id/dashboards/` | dashboard:read | List dashboards |
| POST | `/api/projects/:project_id/dashboards/` | dashboard:write | Create dashboard |
| GET | `/api/projects/:project_id/dashboards/:id/` | dashboard:read | Get dashboard |
| PATCH | `/api/projects/:project_id/dashboards/:id/` | dashboard:write | Update dashboard |
| DELETE | `/api/projects/:project_id/dashboards/:id/` | dashboard:write | Delete dashboard |

### Annotations

| Method | Path | Scope | Description |
|--------|------|-------|-------------|
| GET | `/api/projects/:project_id/annotations/` | annotation:read | List annotations |
| POST | `/api/projects/:project_id/annotations/` | annotation:write | Create annotation (body: `content`, `date_marker`, `scope`) |
| GET | `/api/projects/:project_id/annotations/:id/` | annotation:read | Get annotation |
| PATCH | `/api/projects/:project_id/annotations/:id/` | annotation:write | Update annotation |

### Cohorts

| Method | Path | Scope | Description |
|--------|------|-------|-------------|
| GET | `/api/projects/:project_id/cohorts/` | cohort:read | List cohorts |
| POST | `/api/projects/:project_id/cohorts/` | cohort:write | Create cohort |
| GET | `/api/projects/:project_id/cohorts/:id/` | cohort:read | Get cohort |
| PATCH | `/api/projects/:project_id/cohorts/:id/` | cohort:write | Update cohort |

### Experiments

| Method | Path | Scope | Description |
|--------|------|-------|-------------|
| GET | `/api/projects/:project_id/experiments/` | experiment:read | List experiments |
| POST | `/api/projects/:project_id/experiments/` | experiment:write | Create experiment |
| GET | `/api/projects/:project_id/experiments/:id/` | experiment:read | Get experiment |
| PATCH | `/api/projects/:project_id/experiments/:id/` | experiment:write | Update experiment |
| DELETE | `/api/projects/:project_id/experiments/:id/` | experiment:write | Delete experiment |

### Surveys

| Method | Path | Scope | Description |
|--------|------|-------|-------------|
| GET | `/api/projects/:project_id/surveys/` | survey:read | List surveys |
| POST | `/api/projects/:project_id/surveys/` | survey:write | Create survey |
| GET | `/api/projects/:project_id/surveys/:id/` | survey:read | Get survey |
| PATCH | `/api/projects/:project_id/surveys/:id/` | survey:write | Update survey |
| DELETE | `/api/projects/:project_id/surveys/:id/` | survey:write | Delete survey |

### Actions

| Method | Path | Scope | Description |
|--------|------|-------|-------------|
| GET | `/api/projects/:project_id/actions/` | action:read | List actions |
| POST | `/api/projects/:project_id/actions/` | action:write | Create action |
| GET | `/api/projects/:project_id/actions/:id/` | action:read | Get action |
| PATCH | `/api/projects/:project_id/actions/:id/` | action:write | Update action |
| DELETE | `/api/projects/:project_id/actions/:id/` | action:write | Delete action |

### Session Recordings

| Method | Path | Scope | Description |
|--------|------|-------|-------------|
| GET | `/api/projects/:project_id/session_recordings/` | session_recording:read | List recordings |
| GET | `/api/projects/:project_id/session_recordings/:id/` | session_recording:read | Get recording |
| DELETE | `/api/projects/:project_id/session_recordings/:id/` | session_recording:write | Delete recording |

### Users

| Method | Path | Scope | Description |
|--------|------|-------|-------------|
| GET | `/api/users/` | user:read | List users |
| GET | `/api/users/:uuid/` | user:read | Get user |
| GET | `/api/users/@me/` | — | Get current user info |

### Event/Property Definitions

| Method | Path | Description |
|--------|------|-------------|
| GET | `/api/projects/:project_id/event_definitions/` | List event definitions |
| GET | `/api/projects/:project_id/property_definitions/` | List property definitions |

---

## Query API (HogQL)

**Endpoint**: `POST /api/projects/:project_id/query/`

The most powerful way to query PostHog data. Uses HogQL (SQL-like).

```json
{
  "query": {
    "kind": "HogQLQuery",
    "query": "SELECT event, count() FROM events WHERE timestamp >= now() - INTERVAL 7 DAY GROUP BY event ORDER BY count() DESC LIMIT 100"
  },
  "name": "top_events_last_7_days"
}
```

### Available tables
- `events` — All captured events
- `persons` — All persons
- `sessions` — Session data
- `groups` — Group analytics data
- Data warehouse tables and materialized views

### Query kinds
- `HogQLQuery` — Raw SQL queries (most common)
- `EventsQuery` — Structured event queries
- `PersonsQuery` — Structured person queries

### Best practices
1. Always include time ranges (`WHERE timestamp >= now() - INTERVAL 7 DAY`)
2. Use `LIMIT` (default 100, max 50k)
3. Use timestamp-based pagination, not OFFSET
4. Name queries for debugging via `query_log`
5. Use materialized views for repeated heavy queries
6. Don't scan same table multiple times — use materialized views

### Async queries
For long-running queries, add `"async": true`. Response includes `query_status` with `id` to poll.

---

## Rate Limits

Private endpoints only (personal API key). Public endpoints are not rate limited.

| Endpoint type | Limit |
|---------------|-------|
| Analytics (insights, persons, recordings) | 240/min, 1200/hr |
| Query endpoint | 2400/hr |
| Feature flag local evaluation | 600/min |
| All other CRUD | 480/min, 4800/hr |

Limits apply per organization (all users combined).

---

## Pagination

List endpoints return:
```json
{
  "count": 400,
  "next": "https://us.posthog.com/api/projects/.../endpoint/?offset=200&limit=100",
  "previous": "...",
  "results": [...]
}
```

Follow the `next` URL for subsequent pages. Default limit: 100.

For HogQL queries: use timestamp-based pagination (not OFFSET).

---

## OpenAPI Spec

Available when logged in:
- Download: `https://app.posthog.com/api/schema/`
- Swagger UI: `https://app.posthog.com/api/schema/swagger-ui/`
- Redoc: `https://app.posthog.com/api/schema/redoc/`


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "simonfunk",
  "slug": "posthog",
  "displayName": "PostHog",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771273448266,
    "commit": "https://github.com/openclaw/skills/commit/b4b54ce746e0c6fdee58b36c318e9f369b6ac14f"
  },
  "history": []
}
```

### scripts/posthog.sh

```shell
#!/usr/bin/env bash
# posthog.sh — PostHog API helper for common operations
# Usage: bash posthog.sh <command> [args...]
#
# Required env vars:
#   POSTHOG_API_KEY      — Personal API key (for private endpoints)
#   POSTHOG_PROJECT_ID   — Project ID (from project settings)
#   POSTHOG_HOST         — API host (default: https://us.posthog.com)
#
# For public endpoints (capture/flags):
#   POSTHOG_PROJECT_API_KEY — Project API key
#   POSTHOG_INGEST_HOST     — Ingest host (default: https://us.i.posthog.com)

set -euo pipefail

HOST="${POSTHOG_HOST:-https://us.posthog.com}"
INGEST="${POSTHOG_INGEST_HOST:-https://us.i.posthog.com}"
PROJECT="${POSTHOG_PROJECT_ID:-}"
API_KEY="${POSTHOG_API_KEY:-}"
PROJECT_KEY="${POSTHOG_PROJECT_API_KEY:-}"

_auth_check() {
  if [[ -z "$API_KEY" ]]; then
    echo "Error: POSTHOG_API_KEY not set." >&2
    echo "Create at: https://us.posthog.com/settings/user-api-keys" >&2
    exit 1
  fi
  if [[ -z "$PROJECT" ]]; then
    echo "Error: POSTHOG_PROJECT_ID not set." >&2
    echo "Find at: https://us.posthog.com/settings/project#variables" >&2
    exit 1
  fi
}

_project_key_check() {
  if [[ -z "$PROJECT_KEY" ]]; then
    echo "Error: POSTHOG_PROJECT_API_KEY not set." >&2
    echo "Find at: https://us.posthog.com/settings/project" >&2
    exit 1
  fi
}

AUTH="Authorization: Bearer ${API_KEY}"
CT="Content-Type: application/json"

_get()  { curl -sf -H "$AUTH" -H "$CT" "$@"; }
_post() { curl -sf -H "$AUTH" -H "$CT" -X POST "$@"; }
_patch(){ curl -sf -H "$AUTH" -H "$CT" -X PATCH "$@"; }
_del()  { curl -sf -H "$AUTH" -H "$CT" -X DELETE "$@"; }

cmd="${1:-help}"
shift || true

case "$cmd" in

  # ── Public: Capture ──
  capture)
    _project_key_check
    [[ -z "${2:-}" ]] && { echo "Usage: posthog.sh capture <event> <distinct_id> [propertiesJson]" >&2; exit 1; }
    props="${3:-{}}"
    curl -sf -H "$CT" -X POST -d "{\"api_key\":\"$PROJECT_KEY\",\"event\":\"$1\",\"distinct_id\":\"$2\",\"properties\":$props}" "$INGEST/i/v0/e/"
    ;;

  batch)
    _project_key_check
    # Reads JSON body from stdin (must include batch array)
    echo "Wrapping with api_key..." >&2
    jq --arg key "$PROJECT_KEY" '. + {api_key: $key}' | curl -sf -H "$CT" -X POST -d @- "$INGEST/batch/"
    ;;

  # ── Public: Feature Flags ──
  evaluate-flags)
    _project_key_check
    [[ -z "${1:-}" ]] && { echo "Usage: posthog.sh evaluate-flags <distinct_id> [groupsJson]" >&2; exit 1; }
    groups="${2:-{}}"
    curl -sf -H "$CT" -X POST -d "{\"api_key\":\"$PROJECT_KEY\",\"distinct_id\":\"$1\",\"groups\":$groups}" "$INGEST/flags?v=2"
    ;;

  # ── Private: Current User ──
  whoami)
    _auth_check
    _get "$HOST/api/users/@me/"
    ;;

  # ── Private: Query (HogQL) ──
  query)
    _auth_check
    # Reads HogQL SQL from argument or stdin
    if [[ -n "${1:-}" ]]; then
      sql="$1"
      name="${2:-api_query}"
    else
      sql=$(cat)
      name="${1:-api_query}"
    fi
    _post -d "{\"query\":{\"kind\":\"HogQLQuery\",\"query\":$(echo "$sql" | jq -Rs .)},\"name\":\"$name\"}" "$HOST/api/projects/$PROJECT/query/"
    ;;

  # ── Private: Persons ──
  list-persons)
    _auth_check
    params="limit=${1:-100}"
    [[ -n "${2:-}" ]] && params="$params&search=$2"
    _get "$HOST/api/environments/$PROJECT/persons/?$params"
    ;;

  get-person)
    _auth_check
    [[ -z "${1:-}" ]] && { echo "Usage: posthog.sh get-person <person_id>" >&2; exit 1; }
    _get "$HOST/api/environments/$PROJECT/persons/$1/"
    ;;

  # ── Private: Feature Flags (CRUD) ──
  list-flags)
    _auth_check
    _get "$HOST/api/projects/$PROJECT/feature_flags/?limit=${1:-100}"
    ;;

  get-flag)
    _auth_check
    [[ -z "${1:-}" ]] && { echo "Usage: posthog.sh get-flag <flag_id>" >&2; exit 1; }
    _get "$HOST/api/projects/$PROJECT/feature_flags/$1/"
    ;;

  create-flag)
    _auth_check
    # Reads JSON body from stdin
    _post -d @- "$HOST/api/projects/$PROJECT/feature_flags/"
    ;;

  update-flag)
    _auth_check
    [[ -z "${1:-}" ]] && { echo "Usage: echo '{...}' | posthog.sh update-flag <flag_id>" >&2; exit 1; }
    _patch -d @- "$HOST/api/projects/$PROJECT/feature_flags/$1/"
    ;;

  delete-flag)
    _auth_check
    [[ -z "${1:-}" ]] && { echo "Usage: posthog.sh delete-flag <flag_id>" >&2; exit 1; }
    _del "$HOST/api/projects/$PROJECT/feature_flags/$1/"
    ;;

  # ── Private: Insights ──
  list-insights)
    _auth_check
    _get "$HOST/api/projects/$PROJECT/insights/?limit=${1:-100}"
    ;;

  get-insight)
    _auth_check
    [[ -z "${1:-}" ]] && { echo "Usage: posthog.sh get-insight <insight_id>" >&2; exit 1; }
    _get "$HOST/api/projects/$PROJECT/insights/$1/"
    ;;

  # ── Private: Dashboards ──
  list-dashboards)
    _auth_check
    _get "$HOST/api/projects/$PROJECT/dashboards/?limit=${1:-100}"
    ;;

  get-dashboard)
    _auth_check
    [[ -z "${1:-}" ]] && { echo "Usage: posthog.sh get-dashboard <dashboard_id>" >&2; exit 1; }
    _get "$HOST/api/projects/$PROJECT/dashboards/$1/"
    ;;

  # ── Private: Experiments ──
  list-experiments)
    _auth_check
    _get "$HOST/api/projects/$PROJECT/experiments/?limit=${1:-100}"
    ;;

  # ── Private: Surveys ──
  list-surveys)
    _auth_check
    _get "$HOST/api/projects/$PROJECT/surveys/?limit=${1:-100}"
    ;;

  # ── Private: Cohorts ──
  list-cohorts)
    _auth_check
    _get "$HOST/api/projects/$PROJECT/cohorts/?limit=${1:-100}"
    ;;

  # ── Private: Annotations ──
  list-annotations)
    _auth_check
    _get "$HOST/api/projects/$PROJECT/annotations/?limit=${1:-100}"
    ;;

  create-annotation)
    _auth_check
    [[ -z "${2:-}" ]] && { echo "Usage: posthog.sh create-annotation <content> <date_marker_iso>" >&2; exit 1; }
    _post -d "{\"content\":\"$1\",\"date_marker\":\"$2\",\"scope\":\"organization\"}" "$HOST/api/projects/$PROJECT/annotations/"
    ;;

  # ── Private: Actions ──
  list-actions)
    _auth_check
    _get "$HOST/api/projects/$PROJECT/actions/?limit=${1:-100}"
    ;;

  # ── Private: Session Recordings ──
  list-recordings)
    _auth_check
    _get "$HOST/api/projects/$PROJECT/session_recordings/?limit=${1:-100}"
    ;;

  # ── Private: Event/Property Definitions ──
  list-event-definitions)
    _auth_check
    _get "$HOST/api/projects/$PROJECT/event_definitions/?limit=${1:-100}"
    ;;

  list-property-definitions)
    _auth_check
    _get "$HOST/api/projects/$PROJECT/property_definitions/?limit=${1:-100}"
    ;;

  help|*)
    cat <<EOF
PostHog API Helper — Usage: posthog.sh <command> [args...]

Public Endpoints (POSTHOG_PROJECT_API_KEY):
  capture <event> <distinct_id> [propsJson]   Capture single event
  batch                                        Batch events (JSON from stdin)
  evaluate-flags <distinct_id> [groupsJson]    Evaluate feature flags

Private Endpoints (POSTHOG_API_KEY + POSTHOG_PROJECT_ID):
  whoami                                       Current user info

  query <sql> [name]                           HogQL query (or SQL from stdin)

  list-persons [limit] [search]                List persons
  get-person <id>                              Get person

  list-flags [limit]                           List feature flags
  get-flag <id>                                Get feature flag
  create-flag                                  Create flag (JSON from stdin)
  update-flag <id>                             Update flag (JSON from stdin)
  delete-flag <id>                             Delete flag

  list-insights [limit]                        List insights
  get-insight <id>                             Get insight

  list-dashboards [limit]                      List dashboards
  get-dashboard <id>                           Get dashboard

  list-experiments [limit]                     List experiments
  list-surveys [limit]                         List surveys
  list-cohorts [limit]                         List cohorts
  list-annotations [limit]                     List annotations
  create-annotation <text> <date_iso>          Create annotation
  list-actions [limit]                         List actions
  list-recordings [limit]                      List session recordings
  list-event-definitions [limit]               List event definitions
  list-property-definitions [limit]            List property definitions

Env vars:
  POSTHOG_API_KEY           Personal API key (private endpoints)
  POSTHOG_PROJECT_ID        Project ID
  POSTHOG_HOST              API host (default: https://us.posthog.com)
  POSTHOG_PROJECT_API_KEY   Project API key (public endpoints)
  POSTHOG_INGEST_HOST       Ingest host (default: https://us.i.posthog.com)
EOF
    ;;
esac
```

