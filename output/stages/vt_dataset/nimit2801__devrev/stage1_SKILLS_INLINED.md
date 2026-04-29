---
name: devrev
description: Interact with DevRev to create/update issues and tickets, and search/query works and parts. Use when asked to create a DevRev issue or ticket, update an existing work item, search for issues or tickets, list open/closed works, get details about a specific work item by ID, or perform any DevRev API operations. Requires DEVREV_TOKEN environment variable.
---

# DevRev Skill

Interact with DevRev via its REST API to manage issues, tickets, and parts.

## Setup

Requires a DevRev PAT token. Read from env var `DEVREV_TOKEN` or ask the user to provide it.

```bash
export DEVREV_TOKEN=<your-pat-token>
```

Base URL: `https://api.devrev.ai`
Auth header: `Authorization: <token>` (no "Bearer" prefix needed)

## Common Operations

### List Works (issues + tickets)
```bash
curl -s "https://api.devrev.ai/works.list" \
  -H "Authorization: $DEVREV_TOKEN" | python3 -m json.tool
```

Filter by type:
```bash
# Only issues
curl -s "https://api.devrev.ai/works.list?type[]=issue" \
  -H "Authorization: $DEVREV_TOKEN"

# Only tickets  
curl -s "https://api.devrev.ai/works.list?type[]=ticket" \
  -H "Authorization: $DEVREV_TOKEN"
```

### Get a Specific Work Item
```bash
# Get by DON ID
curl -s -X POST "https://api.devrev.ai/works.get" \
  -H "Authorization: $DEVREV_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"id": "don:core:dvrv-us-1:devo/XXXX:issue/72"}'
```

### Create an Issue
```bash
curl -s -X POST "https://api.devrev.ai/works.create" \
  -H "Authorization: $DEVREV_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "type": "issue",
    "title": "Issue title",
    "body": "Description here",
    "applies_to_part": "don:core:...:product/X",
    "owned_by": ["don:identity:...:devu/1"]
  }'
```

### Create a Ticket
```bash
curl -s -X POST "https://api.devrev.ai/works.create" \
  -H "Authorization: $DEVREV_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "type": "ticket",
    "title": "Ticket title",
    "body": "Description here",
    "applies_to_part": "don:core:...:product/X",
    "severity": "medium"
  }'
```

Severity options: `blocker`, `high`, `medium`, `low`

### Update a Work Item
```bash
curl -s -X POST "https://api.devrev.ai/works.update" \
  -H "Authorization: $DEVREV_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "id": "don:core:...:issue/72",
    "title": "Updated title",
    "body": "Updated description"
  }'
```

### Search Works
```bash
curl -s -X POST "https://api.devrev.ai/works.list" \
  -H "Authorization: $DEVREV_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "type": ["issue"],
    "stage": {"name": ["triage", "in_development"]}
  }'
```

### List Parts (products, features, enhancements)
```bash
curl -s "https://api.devrev.ai/parts.list" \
  -H "Authorization: $DEVREV_TOKEN"
```

## Key Data Structures

See `references/api.md` for full field details and DON ID format.

## Tips

- **DON IDs** are the full `don:core:...` identifiers used for all references
- **display_id** (e.g. `ISS-72`, `TKT-29`) is human-readable but use the DON ID for API calls
- To get parts (products) for creating works, call `parts.list` first
- Priority for issues: `p0` (critical) → `p1` → `p2` → `p3`
- Stage names for issues: `triage`, `in_development`, `completed`
- Stage names for tickets: `queued`, `work_in_progress`, `resolved`

## [Additional Markdown]

### references/api.md

# DevRev API Reference

## Authentication

DevRev uses PAT (Personal Access Token) for authentication.

```
Header: Authorization: <token>
```

No "Bearer" prefix required. Token format: `eyJhbGciOiJSUzI1NiIs...`

Generate at: https://app.devrev.ai/settings/tokens

## Base URL

```
https://api.devrev.ai
```

## DON ID Format

All objects use DevRev Object Notation (DON) IDs:
```
don:core:dvrv-us-1:devo/<org-id>:<object-type>/<id>
```

Examples:
- Issue: `don:core:dvrv-us-1:devo/1zf8bJRDJJ:issue/72`
- Ticket: `don:core:dvrv-us-1:devo/1zf8bJRDJJ:ticket/29`
- Product: `don:core:dvrv-us-1:devo/1zf8bJRDJJ:product/2`
- User: `don:identity:dvrv-us-1:devo/1zf8bJRDJJ:devu/1`

## Key Endpoints

### Works (Issues & Tickets)

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET/POST | `/works.list` | List works with optional filters |
| POST | `/works.get` | Get a single work by ID |
| POST | `/works.create` | Create a new work item |
| POST | `/works.update` | Update an existing work item |
| POST | `/works.delete` | Delete a work item |

### Parts

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/parts.list` | List parts (products, features, etc.) |
| POST | `/parts.get` | Get a single part |
| POST | `/parts.create` | Create a part |
| POST | `/parts.update` | Update a part |

### Dev Users

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/dev-users.list` | List dev users |
| POST | `/dev-users.get` | Get a single user |

## Works Fields

### Common Fields (both issue and ticket)

```json
{
  "type": "issue" | "ticket",
  "title": "string (required)",
  "body": "string (markdown)",
  "applies_to_part": "don:...:product/X (required)",
  "owned_by": ["don:...:devu/1"],
  "tags": [{"id": "don:...:tag/X"}],
  "stage": { "name": "stage-name" }
}
```

### Issue-specific Fields

```json
{
  "type": "issue",
  "priority": "p0" | "p1" | "p2" | "p3",
  "target_close_date": "2025-12-31T00:00:00Z"
}
```

Issue stages: `triage` → `in_development` → `completed`

### Ticket-specific Fields

```json
{
  "type": "ticket",
  "severity": "blocker" | "high" | "medium" | "low",
  "visibility": "external" | "internal"
}
```

Ticket stages: `queued` → `work_in_progress` → `resolved`

## works.list Filters

```json
{
  "type": ["issue", "ticket"],
  "stage": {"name": ["triage"]},
  "owned_by": ["don:...:devu/1"],
  "applies_to_part": ["don:...:product/2"],
  "limit": 10,
  "cursor": "next_cursor_value"
}
```

## Response Format

Successful list:
```json
{
  "works": [...],
  "next_cursor": "abc123"
}
```

Successful single object:
```json
{
  "work": { ... }
}
```

Error:
```json
{
  "type": "error_type",
  "message": "error message"
}
```

## Pagination

Use `next_cursor` from response in subsequent requests:
```bash
curl "https://api.devrev.ai/works.list?cursor=<next_cursor>" \
  -H "Authorization: $DEVREV_TOKEN"
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "nimit2801",
  "slug": "devrev",
  "displayName": "DevRev",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771425435159,
    "commit": "https://github.com/openclaw/skills/commit/fed31f4d2cc658541cc51c799f8fb339a2e0e641"
  },
  "history": []
}
```

