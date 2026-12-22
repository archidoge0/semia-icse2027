---
name: coda
description: >
  Interact with Coda.io docs, tables, rows, pages, and automations via the Coda REST API v1.
  Use when the user wants to read, write, update, or delete data in Coda docs. Also use when
  they mention "Coda", "Coda doc", "Coda table", "Coda rows", "Coda API", "sync to Coda",
  "read from Coda", "write to Coda", "Coda automation", "Coda pages", "Coda formulas",
  "share Coda doc", or "Coda permissions". Covers docs, pages, tables, columns, rows,
  formulas, controls, folders, permissions, publishing, automations, and analytics.
metadata:
  env:
    - CODA_API_TOKEN (required): "Coda API token — get at https://coda.io/account → API settings"
---

# Coda API Skill

Interact with Coda.io via its REST API v1. Base URL: `https://coda.io/apis/v1`

## Setup

1. Get API token at https://coda.io/account → "API settings" → "Generate API token"
2. Set env var: `export CODA_API_TOKEN="<token>"`
3. Verify: `bash scripts/coda.sh whoami`

## Helper Script

`scripts/coda.sh` wraps common operations. Run `bash scripts/coda.sh help` for usage.

Examples:
```bash
# List docs
bash scripts/coda.sh list-docs | jq '.items[].name'

# List tables in a doc
bash scripts/coda.sh list-tables AbCDeFGH | jq '.items[] | {id, name}'

# List columns (discover IDs before writing)
bash scripts/coda.sh list-columns AbCDeFGH grid-abc | jq '.items[] | {id, name}'

# Read rows with column names
bash scripts/coda.sh list-rows AbCDeFGH grid-abc 10 true | jq '.items'

# Insert rows
echo '{"rows":[{"cells":[{"column":"c-abc","value":"Hello"}]}]}' | \
  bash scripts/coda.sh insert-rows AbCDeFGH grid-abc

# Upsert rows (match on key column)
echo '{"rows":[{"cells":[{"column":"c-abc","value":"Hello"},{"column":"c-def","value":42}]}],"keyColumns":["c-abc"]}' | \
  bash scripts/coda.sh upsert-rows AbCDeFGH grid-abc

# Share doc
bash scripts/coda.sh share-doc AbCDeFGH user@example.com write
```

## Workflow: Reading Data

1. `list-docs` → find the doc ID
2. `list-tables <docId>` → find the table ID
3. `list-columns <docId> <tableId>` → discover column IDs/names
4. `list-rows <docId> <tableId>` → read data

## Workflow: Writing Data

1. Discover column IDs first (step 3 above)
2. Build row JSON with `cells` array using column IDs
3. `insert-rows` (new data) or `upsert-rows` (with `keyColumns` for idempotent writes)
4. Write ops return HTTP 202 + `requestId` → poll with `mutation-status` if confirmation needed

## Key Concepts

- **IDs over names**: Use resource IDs (stable) rather than names (user-editable)
- **Eventual consistency**: Writes are async (HTTP 202). Poll `mutation-status` to confirm.
- **Pagination**: List endpoints return `nextPageToken`. Pass as `pageToken` for next page.
- **Rate limits**: Read 100/6s, Write 10/6s, Doc content write 5/10s. Respect 429 with backoff.
- **Fresh reads**: Add header `X-Coda-Doc-Version: latest` to ensure non-stale data (may 400).
- **valueFormat**: `simple` (default), `simpleWithArrays`, `rich` for structured data.
- **Doc ID from URL**: `https://coda.io/d/Title_d<DOC_ID>` → the part after `_d` is the doc ID.

## Direct curl (when script doesn't cover it)

```bash
curl -s -H "Authorization: Bearer $CODA_API_TOKEN" \
  "https://coda.io/apis/v1/docs/{docId}/tables/{tableId}/rows?useColumnNames=true&limit=50"
```

For writes:
```bash
curl -s -H "Authorization: Bearer $CODA_API_TOKEN" \
  -H "Content-Type: application/json" \
  -X POST -d '{"rows":[...]}' \
  "https://coda.io/apis/v1/docs/{docId}/tables/{tableId}/rows"
```

## Full API Reference

See [references/api-endpoints.md](references/api-endpoints.md) for complete endpoint listing with parameters, body schemas, and response details.

Searchable by section: Account, Folders, Docs, Pages, Tables, Columns, Rows, Formulas, Controls, Permissions, Publishing, Automations, Analytics, Miscellaneous.

## [Additional Markdown]

### references/api-endpoints.md

# Coda API v1 — Endpoint Reference

Base URL: `https://coda.io/apis/v1`

Auth header: `Authorization: Bearer <token>`

## Table of Contents

- [Account](#account)
- [Folders](#folders)
- [Docs](#docs)
- [Pages](#pages)
- [Tables and Views](#tables-and-views)
- [Columns](#columns)
- [Rows](#rows)
- [Formulas](#formulas)
- [Controls](#controls)
- [Permissions](#permissions)
- [Publishing](#publishing)
- [Automations](#automations)
- [Analytics](#analytics)
- [Miscellaneous](#miscellaneous)

---

## Account

| Method | Path | Description |
|--------|------|-------------|
| GET | `/whoami` | Get info about the API token owner |

## Folders

| Method | Path | Description |
|--------|------|-------------|
| GET | `/folders` | List folders (query: `workspaceId`, `isStarred`, `limit`, `pageToken`) |
| POST | `/folders` | Create folder (body: `name`, `workspaceId`, `description`) |
| GET | `/folders/{folderId}` | Get folder |
| PATCH | `/folders/{folderId}` | Update folder (body: `name`, `description`) |
| DELETE | `/folders/{folderId}` | Delete folder (must be empty) |

## Docs

| Method | Path | Description |
|--------|------|-------------|
| GET | `/docs` | List docs (query: `isOwner`, `isPublished`, `query`, `sourceDoc`, `isStarred`, `inGallery`, `workspaceId`, `folderId`, `limit`, `pageToken`) |
| POST | `/docs` | Create doc (body: `title`, `sourceDoc`, `timezone`, `folderId`, `initialPage`) |
| GET | `/docs/{docId}` | Get doc metadata |
| PATCH | `/docs/{docId}` | Update doc (body: `title`, `iconName`) |
| DELETE | `/docs/{docId}` | Delete doc |

## Pages

| Method | Path | Description |
|--------|------|-------------|
| GET | `/docs/{docId}/pages` | List pages (query: `limit`, `pageToken`) |
| POST | `/docs/{docId}/pages` | Create page (body: `name`, `subtitle`, `iconName`, `parentPageId`, `pageContent`) |
| GET | `/docs/{docId}/pages/{pageIdOrName}` | Get page |
| PATCH | `/docs/{docId}/pages/{pageIdOrName}` | Update page (body: `name`, `subtitle`, `iconName`, `imageUrl`, `contentUpdate`) |
| DELETE | `/docs/{docId}/pages/{pageIdOrName}` | Delete page |
| PUT | `/docs/{docId}/pages/{pageIdOrName}/export` | Begin page content export (body: `outputFormat`: html/markdown) |
| GET | `/docs/{docId}/pages/{pageIdOrName}/export/{requestId}` | Get page content export status |

## Tables and Views

| Method | Path | Description |
|--------|------|-------------|
| GET | `/docs/{docId}/tables` | List tables (query: `limit`, `pageToken`, `sortBy`, `tableTypes`) |
| GET | `/docs/{docId}/tables/{tableIdOrName}` | Get table |

## Columns

| Method | Path | Description |
|--------|------|-------------|
| GET | `/docs/{docId}/tables/{tableIdOrName}/columns` | List columns (query: `limit`, `pageToken`, `visibleOnly`) |
| GET | `/docs/{docId}/tables/{tableIdOrName}/columns/{columnIdOrName}` | Get column |

## Rows

Most-used endpoints. Insert/upsert only work on base tables (not views).

| Method | Path | Description |
|--------|------|-------------|
| GET | `/docs/{docId}/tables/{tableIdOrName}/rows` | List rows (query: `query`, `sortBy`, `useColumnNames`, `valueFormat`, `visibleOnly`, `limit`, `pageToken`) |
| POST | `/docs/{docId}/tables/{tableIdOrName}/rows` | Insert/upsert rows (body: `rows`, `keyColumns`, `disableParsing`) |
| DELETE | `/docs/{docId}/tables/{tableIdOrName}/rows` | Delete multiple rows (body: `rowIds`) |
| GET | `/docs/{docId}/tables/{tableIdOrName}/rows/{rowIdOrName}` | Get row (query: `useColumnNames`, `valueFormat`) |
| PUT | `/docs/{docId}/tables/{tableIdOrName}/rows/{rowIdOrName}` | Update row (body: `row.cells`) |
| DELETE | `/docs/{docId}/tables/{tableIdOrName}/rows/{rowIdOrName}` | Delete row |
| POST | `/docs/{docId}/tables/{tableIdOrName}/rows/{rowIdOrName}/buttons/{columnIdOrName}` | Push button |

### Row body format (insert/upsert)

```json
{
  "rows": [
    {
      "cells": [
        {"column": "c-abc123", "value": "Hello"},
        {"column": "c-def456", "value": 42}
      ]
    }
  ],
  "keyColumns": ["c-abc123"]
}
```

- With `keyColumns`: upsert (update if match, insert if not)
- Without `keyColumns`: always insert

### valueFormat options

- `simple` (default): Plain values
- `simpleWithArrays`: Arrays for list columns
- `rich`: Full structured objects

### useColumnNames

Set `useColumnNames=true` to use column names instead of IDs in row cell keys.

## Formulas

| Method | Path | Description |
|--------|------|-------------|
| GET | `/docs/{docId}/formulas` | List formulas (query: `limit`, `pageToken`) |
| GET | `/docs/{docId}/formulas/{formulaIdOrName}` | Get formula (includes current `value`) |

## Controls

| Method | Path | Description |
|--------|------|-------------|
| GET | `/docs/{docId}/controls` | List controls (query: `limit`, `pageToken`) |
| GET | `/docs/{docId}/controls/{controlIdOrName}` | Get control (includes current `value`) |

## Permissions

| Method | Path | Description |
|--------|------|-------------|
| GET | `/docs/{docId}/acl/metadata` | Get sharing metadata |
| GET | `/docs/{docId}/acl/permissions` | List permissions |
| POST | `/docs/{docId}/acl/permissions` | Add permission (body: `access`, `principal`, `suppressEmail`) |
| DELETE | `/docs/{docId}/acl/permissions/{permissionId}` | Delete permission |
| GET | `/docs/{docId}/acl/principals/search` | Search principals (query: `query`) |
| GET | `/docs/{docId}/acl/settings` | Get ACL settings |
| PATCH | `/docs/{docId}/acl/settings` | Update ACL settings |

### Permission body

```json
{
  "access": "write",
  "principal": {"type": "email", "email": "user@example.com"},
  "suppressEmail": false
}
```

Access levels: `readonly`, `write`, `comment`, `none`

## Publishing

| Method | Path | Description |
|--------|------|-------------|
| GET | `/categories` | List doc categories |
| PUT | `/docs/{docId}/publish` | Publish doc (body: `slug`, `discoverable`, `description`, `mode`, `categories`) |
| DELETE | `/docs/{docId}/publish` | Unpublish doc |

## Automations

| Method | Path | Description |
|--------|------|-------------|
| GET | `/docs/{docId}/hooks/automation/{ruleId}` | Get automation info |
| POST | `/docs/{docId}/hooks/automation/{ruleId}` | Trigger automation (body: optional payload) |

## Analytics

| Method | Path | Description |
|--------|------|-------------|
| GET | `/analytics/docs` | List doc analytics (query: `docIds`, `workspaceId`, `isPublished`, `sinceDate`, `untilDate`, `scale`, `limit`, `pageToken`) |
| GET | `/analytics/docs/{docId}/pages` | List page analytics |
| GET | `/analytics/packs` | List Pack analytics |
| GET | `/analytics/packs/{packId}/formulas` | List Pack formula analytics |
| GET | `/analytics/updated` | Get analytics last-updated day |

## Miscellaneous

| Method | Path | Description |
|--------|------|-------------|
| GET | `/mutationStatus/{requestId}` | Get mutation status (for async write operations) |
| GET | `/docs/{docId}/tables/{tableIdOrName}/rows/resolve` | Resolve browser link to row ID |
| POST | `/docs/{docId}/hooks/automation/{ruleId}` | Trigger automation |

---

## Pagination

All list endpoints support `limit` and `pageToken`. Response includes `nextPageToken` if more results exist.

## Rate Limits

- Reading: 100 req / 6 sec
- Writing (POST/PUT/PATCH): 10 req / 6 sec
- Writing doc content: 5 req / 10 sec
- Listing docs: 4 req / 6 sec
- Analytics: 100 req / 6 sec

On HTTP 429: back off and retry.

## Eventual Consistency

Write operations return HTTP 202 with a `requestId`. Poll `/mutationStatus/{requestId}` to confirm.

For fresh reads: add header `X-Coda-Doc-Version: latest` (returns 400 if stale).

## OpenAPI Spec

- YAML: https://coda.io/apis/v1/openapi.yaml
- JSON: https://coda.io/apis/v1/openapi.json


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "simonfunk",
  "slug": "coda-io",
  "displayName": "Coda.io",
  "latest": {
    "version": "1.2.0",
    "publishedAt": 1771273463818,
    "commit": "https://github.com/openclaw/skills/commit/f808be99593510e68c66b7f6b2c8758d247acc44"
  },
  "history": []
}
```

### scripts/coda.sh

```shell
#!/usr/bin/env bash
# coda.sh — Coda API helper for common operations
# Usage: bash coda.sh <command> [args...]
#
# Requires: CODA_API_TOKEN environment variable
# Base URL: https://coda.io/apis/v1

set -euo pipefail

BASE="https://coda.io/apis/v1"

if [[ -z "${CODA_API_TOKEN:-}" ]]; then
  echo "Error: CODA_API_TOKEN not set." >&2
  echo "Get your token at: https://coda.io/account → API settings" >&2
  exit 1
fi

AUTH="Authorization: Bearer ${CODA_API_TOKEN}"

_get()  { curl -sf -H "$AUTH" "$@"; }
_post() { curl -sf -H "$AUTH" -H "Content-Type: application/json" -X POST "$@"; }
_put()  { curl -sf -H "$AUTH" -H "Content-Type: application/json" -X PUT "$@"; }
_patch(){ curl -sf -H "$AUTH" -H "Content-Type: application/json" -X PATCH "$@"; }
_del()  { curl -sf -H "$AUTH" -X DELETE "$@"; }

cmd="${1:-help}"
shift || true

case "$cmd" in

  # ── Account ──
  whoami)
    _get "$BASE/whoami"
    ;;

  # ── Docs ──
  list-docs)
    _get "$BASE/docs?limit=${1:-25}"
    ;;

  get-doc)
    [[ -z "${1:-}" ]] && { echo "Usage: coda.sh get-doc <docId>" >&2; exit 1; }
    _get "$BASE/docs/$1"
    ;;

  create-doc)
    [[ -z "${1:-}" ]] && { echo "Usage: coda.sh create-doc <title> [folderId]" >&2; exit 1; }
    body="{\"title\":\"$1\"}"
    [[ -n "${2:-}" ]] && body="{\"title\":\"$1\",\"folderId\":\"$2\"}"
    _post -d "$body" "$BASE/docs"
    ;;

  delete-doc)
    [[ -z "${1:-}" ]] && { echo "Usage: coda.sh delete-doc <docId>" >&2; exit 1; }
    _del "$BASE/docs/$1"
    ;;

  # ── Pages ──
  list-pages)
    [[ -z "${1:-}" ]] && { echo "Usage: coda.sh list-pages <docId>" >&2; exit 1; }
    _get "$BASE/docs/$1/pages"
    ;;

  get-page)
    [[ -z "${2:-}" ]] && { echo "Usage: coda.sh get-page <docId> <pageId>" >&2; exit 1; }
    _get "$BASE/docs/$1/pages/$2"
    ;;

  # ── Tables ──
  list-tables)
    [[ -z "${1:-}" ]] && { echo "Usage: coda.sh list-tables <docId>" >&2; exit 1; }
    _get "$BASE/docs/$1/tables"
    ;;

  # ── Columns ──
  list-columns)
    [[ -z "${2:-}" ]] && { echo "Usage: coda.sh list-columns <docId> <tableId>" >&2; exit 1; }
    _get "$BASE/docs/$1/tables/$2/columns"
    ;;

  # ── Rows ──
  list-rows)
    [[ -z "${2:-}" ]] && { echo "Usage: coda.sh list-rows <docId> <tableId> [limit] [useColumnNames]" >&2; exit 1; }
    params="limit=${3:-25}"
    [[ "${4:-}" == "true" ]] && params="$params&useColumnNames=true"
    _get "$BASE/docs/$1/tables/$2/rows?$params"
    ;;

  get-row)
    [[ -z "${3:-}" ]] && { echo "Usage: coda.sh get-row <docId> <tableId> <rowId>" >&2; exit 1; }
    _get "$BASE/docs/$1/tables/$2/rows/$3?useColumnNames=true"
    ;;

  insert-rows)
    # Reads JSON body from stdin
    [[ -z "${2:-}" ]] && { echo "Usage: echo '{\"rows\":[...]}' | coda.sh insert-rows <docId> <tableId>" >&2; exit 1; }
    _post -d @- "$BASE/docs/$1/tables/$2/rows"
    ;;

  upsert-rows)
    # Reads JSON body from stdin (must include keyColumns)
    [[ -z "${2:-}" ]] && { echo "Usage: echo '{\"rows\":[...],\"keyColumns\":[...]}' | coda.sh upsert-rows <docId> <tableId>" >&2; exit 1; }
    _post -d @- "$BASE/docs/$1/tables/$2/rows"
    ;;

  update-row)
    # Reads JSON body from stdin
    [[ -z "${3:-}" ]] && { echo "Usage: echo '{\"row\":{\"cells\":[...]}}' | coda.sh update-row <docId> <tableId> <rowId>" >&2; exit 1; }
    _put -d @- "$BASE/docs/$1/tables/$2/rows/$3"
    ;;

  delete-row)
    [[ -z "${3:-}" ]] && { echo "Usage: coda.sh delete-row <docId> <tableId> <rowId>" >&2; exit 1; }
    _del "$BASE/docs/$1/tables/$2/rows/$3"
    ;;

  delete-rows)
    # Reads JSON body from stdin: {"rowIds":["i-...","i-..."]}
    [[ -z "${2:-}" ]] && { echo "Usage: echo '{\"rowIds\":[...]}' | coda.sh delete-rows <docId> <tableId>" >&2; exit 1; }
    _del -d @- "$BASE/docs/$1/tables/$2/rows" -H "Content-Type: application/json"
    ;;

  # ── Formulas ──
  list-formulas)
    [[ -z "${1:-}" ]] && { echo "Usage: coda.sh list-formulas <docId>" >&2; exit 1; }
    _get "$BASE/docs/$1/formulas"
    ;;

  # ── Controls ──
  list-controls)
    [[ -z "${1:-}" ]] && { echo "Usage: coda.sh list-controls <docId>" >&2; exit 1; }
    _get "$BASE/docs/$1/controls"
    ;;

  # ── Mutation Status ──
  mutation-status)
    [[ -z "${1:-}" ]] && { echo "Usage: coda.sh mutation-status <requestId>" >&2; exit 1; }
    _get "$BASE/mutationStatus/$1"
    ;;

  # ── Folders ──
  list-folders)
    _get "$BASE/folders?limit=${1:-25}"
    ;;

  create-folder)
    [[ -z "${2:-}" ]] && { echo "Usage: coda.sh create-folder <name> <workspaceId>" >&2; exit 1; }
    _post -d "{\"name\":\"$1\",\"workspaceId\":\"$2\"}" "$BASE/folders"
    ;;

  # ── Permissions ──
  share-doc)
    [[ -z "${3:-}" ]] && { echo "Usage: coda.sh share-doc <docId> <email> <access:readonly|write|comment>" >&2; exit 1; }
    _post -d "{\"access\":\"$3\",\"principal\":{\"type\":\"email\",\"email\":\"$2\"}}" "$BASE/docs/$1/acl/permissions"
    ;;

  # ── Automations ──
  trigger-automation)
    [[ -z "${2:-}" ]] && { echo "Usage: coda.sh trigger-automation <docId> <ruleId> [payloadJson]" >&2; exit 1; }
    body="${3:-{}}"
    _post -d "$body" "$BASE/docs/$1/hooks/automation/$2"
    ;;

  help|*)
    cat <<EOF
Coda API Helper — Usage: coda.sh <command> [args...]

Account:
  whoami                                    Get current user info

Docs:
  list-docs [limit]                         List accessible docs
  get-doc <docId>                           Get doc metadata
  create-doc <title> [folderId]             Create new doc
  delete-doc <docId>                        Delete doc

Pages:
  list-pages <docId>                        List pages in doc
  get-page <docId> <pageId>                 Get page details

Tables:
  list-tables <docId>                       List tables/views

Columns:
  list-columns <docId> <tableId>            List columns

Rows:
  list-rows <docId> <tableId> [limit] [useColumnNames]
  get-row <docId> <tableId> <rowId>
  insert-rows <docId> <tableId>             (reads JSON from stdin)
  upsert-rows <docId> <tableId>             (reads JSON from stdin)
  update-row <docId> <tableId> <rowId>      (reads JSON from stdin)
  delete-row <docId> <tableId> <rowId>
  delete-rows <docId> <tableId>             (reads JSON from stdin)

Formulas & Controls:
  list-formulas <docId>
  list-controls <docId>

Folders:
  list-folders [limit]
  create-folder <name> <workspaceId>

Permissions:
  share-doc <docId> <email> <access>

Automations:
  trigger-automation <docId> <ruleId> [payloadJson]

Misc:
  mutation-status <requestId>

Env: CODA_API_TOKEN (required) — get at https://coda.io/account
EOF
    ;;
esac
```

