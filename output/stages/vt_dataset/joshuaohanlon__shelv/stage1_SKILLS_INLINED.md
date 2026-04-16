---
name: shelv
description: Convert PDFs into structured Markdown filesystems and hydrate them into your workspace for exploration with standard Unix tools
version: 1.0.3
metadata:
  openclaw:
    requires:
      env: [SHELV_API_KEY]
      bins: [curl, tar, jq, shasum]
    primaryEnv: SHELV_API_KEY
    emoji: "📚"
    homepage: https://shelv.dev
    os: [macos, linux]
---

# Shelv

Shelv converts PDF documents (contracts, books, research papers, regulations) into structured Markdown filesystems. Upload a PDF, wait for processing, then hydrate the result into your workspace as real files you can explore with `ls`, `cat`, `grep`, and `find`.

**API base URL:** `https://api.shelv.dev`
**Auth:** `Authorization: Bearer $SHELV_API_KEY` on every request.

Get your API key at [shelv.dev](https://shelv.dev) → Settings → API Keys.

## Core Workflows

### 1. Upload a document

Upload a PDF to create a new shelf. Processing runs asynchronously.

```bash
SHELF_ID=$({baseDir}/scripts/shelv-upload.sh /path/to/document.pdf --name "My Document")
```

With options:

```bash
# Use a structuring template
SHELF_ID=$({baseDir}/scripts/shelv-upload.sh document.pdf --name "Q4 Contract" --template legal-contract)

# Enable review mode (pause before finalizing)
SHELF_ID=$({baseDir}/scripts/shelv-upload.sh document.pdf --review)

# Upload and wait for processing to complete
SHELF_ID=$({baseDir}/scripts/shelv-upload.sh document.pdf --wait)
```

The script prints the shelf public ID (e.g. `shf_0123456789abcdef01234567`) to stdout.

**Available templates:** `book`, `legal-contract`, `academic-paper`. Omit to let Shelv auto-detect structure.

**Inline alternative** (without the script):

```bash
curl -X POST "https://api.shelv.dev/v1/shelves" \
  -H "Authorization: Bearer $SHELV_API_KEY" \
  -F "file=@document.pdf" \
  -F "name=My Document"
```

Response (201):

```json
{
  "publicId": "shf_0123456789abcdef01234567",
  "name": "My Document",
  "status": "uploading",
  "template": null,
  "reviewMode": false,
  "pageCount": null,
  "createdAt": "2025-01-15T10:30:00.000Z",
  "updatedAt": "2025-01-15T10:30:00.000Z"
}
```

### 2. Poll for processing completion

Wait for a shelf to finish processing:

```bash
{baseDir}/scripts/shelv-poll-status.sh shf_0123456789abcdef01234567
```

The script polls `GET /v1/shelves/{id}` every 5 seconds and prints the current status. It exits 0 when the shelf reaches `ready` or `review`, and exits 1 on `failed` (with error details) or timeout (10 minutes).

**Processing flow:** `uploading` → `parsing` → `structuring` → `verifying` → `ready`

If `review` mode is enabled, the flow pauses at `review` instead of `ready`.

**Inline alternative:**

```bash
curl -s "https://api.shelv.dev/v1/shelves/$SHELF_ID" \
  -H "Authorization: Bearer $SHELV_API_KEY" | jq '.status'
```

### 3. Hydrate a shelf into the workspace

Download and extract the shelf's Markdown filesystem into your workspace:

```bash
{baseDir}/scripts/shelv-hydrate.sh shf_0123456789abcdef01234567
```

This downloads the archive, verifies its checksum, and extracts it to `~/.openclaw/workspace/shelves/<name>/`. The script prints a file listing after extraction.

Override the directory name:

```bash
{baseDir}/scripts/shelv-hydrate.sh shf_0123456789abcdef01234567 --name my-contract
```

Replace an existing shelf (required if the directory already exists):

```bash
{baseDir}/scripts/shelv-hydrate.sh shf_0123456789abcdef01234567 --force
```

After hydration, explore the files:

```bash
ls ~/.openclaw/workspace/shelves/my-contract/
cat ~/.openclaw/workspace/shelves/my-contract/README.md
find ~/.openclaw/workspace/shelves/my-contract/ -name "*.md"
grep -r "force majeure" ~/.openclaw/workspace/shelves/my-contract/
```

### 4. List and browse existing shelves

List all shelves:

```bash
curl -s "https://api.shelv.dev/v1/shelves?page=1&limit=20" \
  -H "Authorization: Bearer $SHELV_API_KEY" | jq '.data[] | {publicId, name, status}'
```

Get the file tree (flat JSON map of path → content):

```bash
curl -s "https://api.shelv.dev/v1/shelves/$SHELF_ID/tree" \
  -H "Authorization: Bearer $SHELV_API_KEY" | jq '.files | keys[]'
```

Response shape:

```json
{
  "shelfPublicId": "shf_0123456789abcdef01234567",
  "name": "My Contract",
  "fileCount": 8,
  "files": {
    "README.md": "# My Contract\n...",
    "clauses/force-majeure.md": "# Force Majeure\n..."
  }
}
```

### 5. Read individual files without hydration

Read a single file by path (useful for targeted lookups without downloading the full archive):

```bash
curl -s "https://api.shelv.dev/v1/shelves/$SHELF_ID/files/README.md" \
  -H "Authorization: Bearer $SHELV_API_KEY"
```

```bash
curl -s "https://api.shelv.dev/v1/shelves/$SHELF_ID/files/clauses/force-majeure.md" \
  -H "Authorization: Bearer $SHELV_API_KEY"
```

Returns raw Markdown content (`text/markdown`).

## Workspace Conventions

Hydrated shelves live at:

```
~/.openclaw/workspace/shelves/{name}/
```

The `{name}` is derived from the shelf's display name (lowercased, spaces and special characters replaced with hyphens). Override with `--name` when hydrating.

If a directory already exists at the target path, the script will refuse to overwrite it unless `--force` is passed.

After hydration, use standard Unix tools to explore:

```bash
# List all files
find ~/.openclaw/workspace/shelves/{name}/ -type f

# Read a specific file
cat ~/.openclaw/workspace/shelves/{name}/README.md

# Search across all files
grep -r "keyword" ~/.openclaw/workspace/shelves/{name}/

# Count files
find ~/.openclaw/workspace/shelves/{name}/ -type f | wc -l
```

## Async Operations

Shelf processing is asynchronous. After uploading, the shelf progresses through:

```
uploading → parsing → structuring → verifying → ready
```

Use the poll script to wait for completion:

```bash
{baseDir}/scripts/shelv-poll-status.sh $SHELF_ID
```

If the shelf reaches `failed`, the error message and failed step are printed. You can retry:

```bash
curl -X POST "https://api.shelv.dev/v1/shelves/$SHELF_ID/retry" \
  -H "Authorization: Bearer $SHELV_API_KEY"
```

For `review` mode shelves, approve to finalize:

```bash
curl -X POST "https://api.shelv.dev/v1/shelves/$SHELF_ID/approve" \
  -H "Authorization: Bearer $SHELV_API_KEY"
```

Or regenerate the structure:

```bash
curl -X POST "https://api.shelv.dev/v1/shelves/$SHELF_ID/regenerate" \
  -H "Authorization: Bearer $SHELV_API_KEY"
```

## Status-Gated Endpoint Matrix

Not all endpoints are available in every status. The archive, tree, and file endpoints require `ready` or `review`:

| Endpoint               | Processing | `review` | `ready` | `failed` |
| ---------------------- | ---------- | -------- | ------- | -------- |
| `GET /v1/shelves/{id}` | Yes        | Yes      | Yes     | Yes      |
| `GET .../tree`         | No         | Yes      | Yes     | No       |
| `GET .../files/*`      | No         | Yes      | Yes     | No       |
| `GET .../archive-url`  | No         | Yes      | Yes     | No       |
| `POST .../approve`     | No         | Yes      | No      | No       |
| `POST .../regenerate`  | No         | Yes      | No      | No       |
| `POST .../retry`       | No         | No       | No      | Yes      |

A `409 Conflict` is returned if you call an endpoint outside its allowed statuses.

## Rate Limits

| Scope                | Limit              |
| -------------------- | ------------------ |
| Reads (GET)          | 120 requests / min |
| Writes (POST/DELETE) | 20 requests / min  |
| Shelf creation       | 10 / hour          |

On `429 Too Many Requests`, back off and retry after the indicated period.

## Reference Pointers

For detailed API documentation, error codes, and lifecycle diagrams, see:

- `{baseDir}/references/api-reference.md` — Full endpoint docs and response shapes
- `{baseDir}/references/shelf-lifecycle.md` — Status flow, review mode, template behavior
- `{baseDir}/references/error-handling.md` — Error codes, retry strategies

## [Additional Markdown]

### README.md

# shelv

Convert PDFs into structured Markdown filesystems and hydrate them into your workspace for exploration with standard Unix tools.

## What it does

Shelv takes any PDF document — contracts, books, research papers, regulations — and converts it into a well-organized Markdown filesystem. Upload a PDF, wait for processing, then hydrate the result into your OpenClaw workspace as real files you can explore with `ls`, `cat`, `grep`, and `find`.

## Setup

1. Create a Shelv account at [shelv.dev](https://shelv.dev)
2. Generate an API key at **Settings > API Keys**
3. Set the `SHELV_API_KEY` environment variable before running any commands:

```bash
export SHELV_API_KEY="sk_..."
```

## Quick example

```
Upload contract.pdf, wait for it to process, then hydrate it into my workspace so I can search through the clauses.
```

The agent will:

1. Upload the PDF to Shelv
2. Poll until processing completes
3. Download and extract the structured Markdown into `~/.openclaw/workspace/shelves/contract/`
4. Use `find`, `cat`, and `grep` to explore the result

## Requirements

- `curl`, `tar`, `jq`, and `shasum` (or `sha256sum`) must be available on the system
- macOS or Linux

## Links

- [Shelv](https://shelv.dev) — Dashboard and account management
- [Documentation](https://docs.shelv.dev) — Full API docs and guides

### references/api-reference.md

# API Reference

Base URL: `https://api.shelv.dev`

All requests require `Authorization: Bearer $SHELV_API_KEY`.

## Endpoints

### Create a shelf

```
POST /v1/shelves
Content-Type: multipart/form-data
```

| Field      | Type   | Required | Description                                           |
| ---------- | ------ | -------- | ----------------------------------------------------- |
| `file`     | File   | Yes      | PDF file to process (max 300 MB)                      |
| `name`     | string | No       | Display name (defaults to filename without extension) |
| `template` | string | No       | `book`, `legal-contract`, or `academic-paper`         |
| `review`   | string | No       | `"true"` to pause in review before finalizing         |

**Response (201):**

```json
{
  "publicId": "shf_0123456789abcdef01234567",
  "userId": "user_abc123",
  "name": "My Contract",
  "status": "uploading",
  "template": "legal-contract",
  "pageCount": null,
  "storageSizeBytes": null,
  "originalFileName": "contract.pdf",
  "mimeType": "application/pdf",
  "errorMessage": null,
  "failedAtStep": null,
  "reviewMode": false,
  "createdAt": "2025-01-15T10:30:00.000Z",
  "updatedAt": "2025-01-15T10:30:00.000Z"
}
```

### List shelves

```
GET /v1/shelves?page=1&limit=20
```

| Param   | Type   | Default | Description             |
| ------- | ------ | ------- | ----------------------- |
| `page`  | number | 1       | Page number             |
| `limit` | number | 20      | Items per page (max 50) |

**Response (200):**

```json
{
  "data": [ShelfResponse, ...],
  "pagination": {
    "page": 1,
    "limit": 20,
    "total": 42,
    "totalPages": 3
  }
}
```

### Get a shelf

```
GET /v1/shelves/{shelfPublicId}
```

**Response (200):** `ShelfResponse` (see shape above)

### Delete a shelf

```
DELETE /v1/shelves/{shelfPublicId}
```

**Response (200):**

```json
{ "success": true }
```

### Get shelf file tree

```
GET /v1/shelves/{shelfPublicId}/tree
```

Requires status `ready` or `review`.

**Response (200):**

```json
{
  "shelfPublicId": "shf_0123456789abcdef01234567",
  "name": "My Contract",
  "fileCount": 8,
  "files": {
    "README.md": "# My Contract\n...",
    "clauses/force-majeure.md": "# Force Majeure\n...",
    "metadata.json": "{\"title\":\"Voyage Charter\"}"
  }
}
```

### Read a single file

```
GET /v1/shelves/{shelfPublicId}/files/{path}
```

Requires status `ready` or `review`. The `{path}` is the relative file path within the shelf (e.g. `clauses/force-majeure.md`).

**Response (200):** Raw file content with appropriate `Content-Type` (`text/markdown`, `application/json`, or `text/plain`).

### Get presigned archive URL

```
GET /v1/shelves/{shelfPublicId}/archive-url?ttl=300
```

Requires status `ready` or `review`.

| Param | Type   | Default | Description                        |
| ----- | ------ | ------- | ---------------------------------- |
| `ttl` | number | 300     | URL expiry in seconds (60 to 3600) |

**Response (200) — archive ready:**

```json
{
  "url": "https://...",
  "expiresAt": "2025-01-15T10:35:00.000Z",
  "sha256": "abc123...",
  "sizeBytes": 102400,
  "version": "2025-01-15T10:30:00.000Z"
}
```

**Response (202) — archive generating:**

```json
{
  "status": "generating",
  "retryAfter": 5
}
```

Poll after `retryAfter` seconds until you get a 200.

### Approve a shelf

```
POST /v1/shelves/{shelfPublicId}/approve
Content-Type: application/json (optional)
```

Requires status `review`. Transitions the shelf to `ready`.

Optional body with file operations to apply before finalizing:

```json
{
  "operations": [
    { "type": "rename", "from": "old-name.md", "to": "new-name.md" },
    { "type": "delete", "path": "unwanted-file.md" },
    { "type": "mkdir", "path": "new-directory" },
    { "type": "write", "path": "notes.md", "content": "# Notes\n..." }
  ]
}
```

**Response (200):** `ShelfResponse` with `status: "ready"`

### Regenerate shelf structure

```
POST /v1/shelves/{shelfPublicId}/regenerate
```

Requires status `review`. Re-runs structuring and verification.

**Response (200):** `ShelfResponse` with `status: "structuring"`

### Retry a failed shelf

```
POST /v1/shelves/{shelfPublicId}/retry
```

Requires status `failed`. Re-triggers the full processing pipeline.

**Response (200):** `ShelfResponse` with `status: "uploading"`

### Download helper script

```
GET /v1/helpers/download.sh
```

Returns a portable shell script for downloading and verifying shelf archives. No auth required for the script itself.

## ShelfResponse Shape

Every shelf endpoint returns or includes this shape:

```json
{
  "publicId": "shf_0123456789abcdef01234567",
  "userId": "user_abc123",
  "name": "My Contract",
  "status": "ready",
  "template": "legal-contract",
  "pageCount": 24,
  "storageSizeBytes": 102400,
  "originalFileName": "contract.pdf",
  "mimeType": "application/pdf",
  "errorMessage": null,
  "failedAtStep": null,
  "reviewMode": false,
  "createdAt": "2025-01-15T10:30:00.000Z",
  "updatedAt": "2025-01-15T10:32:00.000Z"
}
```

| Field              | Type        | Description                                                                     |
| ------------------ | ----------- | ------------------------------------------------------------------------------- |
| `publicId`         | string      | Unique shelf ID (prefix `shf_`)                                                 |
| `userId`           | string      | Owner user ID                                                                   |
| `name`             | string      | Display name                                                                    |
| `status`           | string      | `uploading`, `parsing`, `structuring`, `verifying`, `review`, `ready`, `failed` |
| `template`         | string/null | Template used for structuring                                                   |
| `pageCount`        | number/null | PDF page count (set after parsing)                                              |
| `storageSizeBytes` | number/null | Total storage size of generated files                                           |
| `originalFileName` | string      | Original uploaded filename                                                      |
| `mimeType`         | string      | MIME type of uploaded file                                                      |
| `errorMessage`     | string/null | Error details (only when `failed`)                                              |
| `failedAtStep`     | string/null | Pipeline step that failed                                                       |
| `reviewMode`       | boolean     | Whether review mode was enabled                                                 |
| `createdAt`        | string      | ISO 8601 timestamp                                                              |
| `updatedAt`        | string      | ISO 8601 timestamp                                                              |

### references/error-handling.md

# Error Handling

## Error Response Shape

All errors follow this format:

```json
{
  "code": "ERROR_CODE",
  "message": "Human-readable description"
}
```

## Error Codes

| HTTP Status | Code               | Meaning                                         |
| ----------- | ------------------ | ----------------------------------------------- |
| 400         | `VALIDATION_ERROR` | Invalid request body, params, or file format    |
| 401         | `UNAUTHORIZED`     | Missing, invalid, or revoked API key            |
| 402         | `PAYMENT_REQUIRED` | Usage limit reached, upgrade required           |
| 404         | `NOT_FOUND`        | Shelf or resource does not exist                |
| 409         | `CONFLICT`         | Endpoint not available for current shelf status |
| 429         | `RATE_LIMITED`     | Too many requests                               |

## Retry Strategies

### Transient errors (retry)

| Code           | Strategy                                          |
| -------------- | ------------------------------------------------- |
| `RATE_LIMITED` | Back off, respect `Retry-After` header if present |
| HTTP 5xx       | Retry with exponential backoff (max 3 attempts)   |
| Network errors | Retry with exponential backoff (max 3 attempts)   |

### Permanent errors (do not retry)

| Code               | Action                              |
| ------------------ | ----------------------------------- |
| `UNAUTHORIZED`     | Check API key, re-authenticate      |
| `PAYMENT_REQUIRED` | User must upgrade plan at shelv.dev |
| `NOT_FOUND`        | Verify the shelf ID is correct      |
| `VALIDATION_ERROR` | Fix the request payload             |

### Status-gated errors

`CONFLICT` (409) means the shelf isn't in the right status for the requested endpoint.

- If you need `tree`, `files`, or `archive-url`: poll until status is `ready` or `review`
- If you need `approve` or `regenerate`: shelf must be in `review`
- If you need `retry`: shelf must be in `failed`

## Rate Limits

| Scope                | Limit              |
| -------------------- | ------------------ |
| Reads (GET)          | 120 requests / min |
| Writes (POST/DELETE) | 20 requests / min  |
| Shelf creation       | 10 / hour          |

When rate limited, the response includes:

```json
{
  "code": "RATE_LIMITED",
  "message": "Too many requests, please try again later."
}
```

Back off for at least 5 seconds before retrying.

### references/shelf-lifecycle.md

# Shelf Lifecycle

## Status Flow

```
                    ┌──────────┐
                    │ uploading│
                    └────┬─────┘
                         │
                    ┌────▼─────┐
                    │ parsing  │
                    └────┬─────┘
                         │
                    ┌────▼──────────┐
                    │ structuring   │
                    └────┬──────────┘
                         │
                    ┌────▼──────────┐
                    │ verifying     │
                    └────┬──────┬───┘
                         │      │
              (review    │      │  (no review)
               mode)     │      │
                    ┌────▼───┐  │
                    │ review │  │
                    └──┬──┬──┘  │
                       │  │     │
            (approve)  │  │     │
                    ┌──▼──┘     │
                    │           │
                    ▼           ▼
               ┌────────┐
               │ ready  │
               └────────┘

  Any step can fail:
               ┌────────┐    retry     ┌───────────┐
               │ failed │ ──────────►  │ uploading  │
               └────────┘              └───────────┘
```

## Status Definitions

| Status        | Meaning                                  |
| ------------- | ---------------------------------------- |
| `uploading`   | Upload accepted and queued               |
| `parsing`     | Source content extraction in progress    |
| `structuring` | Filesystem layout generation in progress |
| `verifying`   | Output checks in progress                |
| `review`      | Waiting for approval (review mode only)  |
| `ready`       | Finalized and available                  |
| `failed`      | Processing failed; retry available       |

## Review Mode

- **Dashboard uploads:** review mode enabled by default
- **API uploads:** review mode disabled unless `review=true` is passed

In `review` status, you can:

- **Approve** (`POST /v1/shelves/{id}/approve`): optionally apply file operations (rename, delete, mkdir, write), then transition to `ready`
- **Regenerate** (`POST /v1/shelves/{id}/regenerate`): re-run structuring and verification from scratch

## Failed Shelves

When processing fails, the response includes:

- `errorMessage`: human-readable description of what went wrong
- `failedAtStep`: which pipeline step failed (`parsing`, `structuring`, `verifying`)

Retry with `POST /v1/shelves/{id}/retry` to re-trigger the full pipeline.

## Templates

Templates guide how Shelv organizes the document. They improve consistency but don't guarantee identical output across different source documents.

| Template         | Typical use                                 |
| ---------------- | ------------------------------------------- |
| `book`           | Books, manuals, long-form publications      |
| `legal-contract` | Contracts and legal agreements              |
| `academic-paper` | Research papers and journal-style documents |

### Example: `book` output structure

```
README.md
metadata.json
parts/
  part-1-foundations/
    chapter-01-introduction.md
    chapter-02-background.md
  part-2-analysis/
    chapter-03-methodology.md
    chapter-04-results.md
```

### Example: `legal-contract` output structure

```
README.md
metadata.json
clauses/
  definitions.md
  scope-of-work.md
  payment-terms.md
  force-majeure.md
  termination.md
schedules/
  schedule-a-pricing.md
  schedule-b-sla.md
```

### Example: `academic-paper` output structure

```
README.md
metadata.json
sections/
  abstract.md
  introduction.md
  methodology.md
  results.md
  discussion.md
  conclusion.md
references.md
```

Exact file names and directory depth vary by source document. Always discover paths at runtime using `tree` or `find` rather than hardcoding.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "joshuaohanlon",
  "slug": "shelv",
  "displayName": "Openclaw Skill",
  "latest": {
    "version": "1.0.3",
    "publishedAt": 1771742352173,
    "commit": "https://github.com/openclaw/skills/commit/9b2c668ad8504a438bcd8c30cebaae14a942a402"
  },
  "history": []
}
```

### scripts/shelv-hydrate.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# shelv-hydrate.sh — Download a shelf archive and extract it into the OpenClaw workspace
# Usage:
#   shelv-hydrate.sh <shelf-public-id> [--name <name>] [--force]
#
# Environment:
#   SHELV_API_KEY   (required) API key from shelv.dev

SHELV_API_KEY="${SHELV_API_KEY:-}"
API_URL="https://api.shelv.dev"
WORKSPACE="${HOME}/.openclaw/workspace/shelves"

SHELF_ID=""
SHELF_NAME=""
FORCE=false

usage() {
  cat >&2 <<'EOF'
Usage: shelv-hydrate.sh <shelf-public-id> [--name <name>] [--force]

Downloads a shelf archive and extracts it into ~/.openclaw/workspace/shelves/<name>/

Options:
  --name <name>   Override the directory name (default: derived from shelf metadata)
  --force         Replace existing directory if it already exists

Environment:
  SHELV_API_KEY   Required. Your Shelv API key.
EOF
  exit 1
}

# Parse arguments
while [ $# -gt 0 ]; do
  case "$1" in
    --name)
      SHELF_NAME="$2"
      shift 2
      ;;
    --force)
      FORCE=true
      shift
      ;;
    --help|-h)
      usage
      ;;
    -*)
      echo "Error: Unknown flag: $1" >&2
      usage
      ;;
    *)
      if [ -z "$SHELF_ID" ]; then
        SHELF_ID="$1"
      else
        echo "Error: Unexpected argument: $1" >&2
        usage
      fi
      shift
      ;;
  esac
done

if [ -z "$SHELF_ID" ]; then
  echo "Error: shelf-public-id is required" >&2
  usage
fi

if [ -z "$SHELV_API_KEY" ]; then
  echo "Error: SHELV_API_KEY environment variable is required" >&2
  echo "Get your API key at https://shelv.dev -> Settings -> API Keys" >&2
  exit 1
fi

# Preflight checks
for cmd in curl tar jq; do
  if ! command -v "$cmd" >/dev/null 2>&1; then
    echo "Error: $cmd is required but not found" >&2
    exit 1
  fi
done

# Require sha256 tool
SHA256_CMD=""
if command -v sha256sum >/dev/null 2>&1; then
  SHA256_CMD="sha256sum"
elif command -v shasum >/dev/null 2>&1; then
  SHA256_CMD="shasum -a 256"
else
  echo "Error: sha256sum or shasum is required but not found" >&2
  exit 1
fi

# If no name provided, fetch shelf metadata to derive one
if [ -z "$SHELF_NAME" ]; then
  echo "Fetching shelf metadata..." >&2
  META_RESPONSE=$(curl -sS -w "\n%{http_code}" \
    -H "Authorization: Bearer $SHELV_API_KEY" \
    -- "$API_URL/v1/shelves/$SHELF_ID")

  META_HTTP=$(echo "$META_RESPONSE" | tail -n1)
  META_BODY=$(echo "$META_RESPONSE" | sed '$d')

  if [ "$META_HTTP" != "200" ]; then
    echo "Error: Failed to fetch shelf metadata (HTTP $META_HTTP)" >&2
    echo "$META_BODY" >&2
    exit 1
  fi

  # Derive name from shelf metadata
  RAW_NAME=$(echo "$META_BODY" | jq -r '.name // empty')
  if [ -z "$RAW_NAME" ]; then
    RAW_NAME="$SHELF_ID"
  fi

  # Sanitize: lowercase, replace spaces/special chars with hyphens, strip leading/trailing hyphens
  SHELF_NAME=$(echo "$RAW_NAME" | tr '[:upper:]' '[:lower:]' | sed 's/[^a-z0-9-]/-/g' | sed 's/--*/-/g' | sed 's/^-//;s/-$//')
fi

# Sanitize --name override (same rules as API-derived name)
SHELF_NAME=$(echo "$SHELF_NAME" | tr '[:upper:]' '[:lower:]' | sed 's/[^a-z0-9-]/-/g' | sed 's/--*/-/g' | sed 's/^-//;s/-$//')

if [ -z "$SHELF_NAME" ]; then
  echo "Error: Shelf name is empty after sanitization" >&2
  exit 1
fi

TARGET="$WORKSPACE/$SHELF_NAME"

# Verify target is inside workspace (prevent path traversal)
mkdir -p "$WORKSPACE"
REAL_WORKSPACE=$(cd "$WORKSPACE" 2>/dev/null && pwd)
case "$TARGET" in
  "$REAL_WORKSPACE"/*) ;; # safe
  *) echo "Error: Target path escapes workspace" >&2; exit 1 ;;
esac

# Handle collision
if [ -d "$TARGET" ]; then
  if [ "$FORCE" != true ]; then
    echo "Error: $TARGET already exists. Use --force to replace it." >&2
    exit 1
  fi
  echo "Warning: $TARGET already exists, replacing (--force)..." >&2
  rm -rf "${TARGET:?}"
fi

# Temp dir with cleanup trap
TMPDIR_DOWNLOAD="$(mktemp -d)"
trap 'rm -rf "$TMPDIR_DOWNLOAD"' EXIT

# Fetch archive URL with retry loop for 202
MAX_RETRIES=30
RETRY_COUNT=0

echo "Requesting archive URL..." >&2
while true; do
  RESPONSE=$(curl -sS -w "\n%{http_code}" \
    -H "Authorization: Bearer $SHELV_API_KEY" \
    -- "$API_URL/v1/shelves/$SHELF_ID/archive-url")

  HTTP_CODE=$(echo "$RESPONSE" | tail -n1)
  BODY=$(echo "$RESPONSE" | sed '$d')

  if [ "$HTTP_CODE" = "200" ]; then
    break
  elif [ "$HTTP_CODE" = "202" ]; then
    RETRY_COUNT=$((RETRY_COUNT + 1))
    if [ "$RETRY_COUNT" -ge "$MAX_RETRIES" ]; then
      echo "Error: Archive generation timed out after $MAX_RETRIES retries" >&2
      exit 1
    fi
    RETRY_AFTER=$(echo "$BODY" | jq -r '.retryAfter // 5')
    echo "Archive generating, retrying in ${RETRY_AFTER}s..." >&2
    sleep "$RETRY_AFTER"
  else
    echo "Error: API returned HTTP $HTTP_CODE" >&2
    echo "$BODY" >&2
    exit 1
  fi
done

# Extract fields from JSON response
ARCHIVE_URL=$(echo "$BODY" | jq -r '.url')
EXPECTED_SHA=$(echo "$BODY" | jq -r '.sha256 // empty')

if [ -z "$ARCHIVE_URL" ] || [ "$ARCHIVE_URL" = "null" ]; then
  echo "Error: Could not parse archive URL from response" >&2
  exit 1
fi

# Download archive
ARCHIVE_FILE="$TMPDIR_DOWNLOAD/archive.tar.gz"
echo "Downloading archive..." >&2
curl -sS --retry 3 --retry-delay 2 --max-time 120 -o "$ARCHIVE_FILE" -- "$ARCHIVE_URL"

# Verify checksum (mandatory)
if [ -z "$EXPECTED_SHA" ]; then
  echo "Error: API response missing required sha256 checksum" >&2
  exit 1
fi

ACTUAL_SHA=$($SHA256_CMD "$ARCHIVE_FILE" | cut -d' ' -f1)
if [ "$ACTUAL_SHA" != "$EXPECTED_SHA" ]; then
  echo "Error: Checksum mismatch" >&2
  echo "  Expected: $EXPECTED_SHA" >&2
  echo "  Actual:   $ACTUAL_SHA" >&2
  exit 1
fi
echo "Checksum verified." >&2

# Extract to temp, then move to target
EXTRACT_DIR="$TMPDIR_DOWNLOAD/extract"
mkdir -p "$EXTRACT_DIR"

# Check for path traversal in archive entries
if tar tzf "$ARCHIVE_FILE" | grep -qE '(^|/)\.\.(/|$)|^/'; then
  echo "Error: Archive contains unsafe path entries" >&2
  exit 1
fi

# Reject archives containing symlinks (symlinks could point outside workspace)
if tar tvf "$ARCHIVE_FILE" | grep -q '^l'; then
  echo "Error: Archive contains symlinks, which are not allowed" >&2
  exit 1
fi

tar xzf "$ARCHIVE_FILE" -C "$EXTRACT_DIR"

# Move to workspace
mkdir -p "$WORKSPACE"
mv "$EXTRACT_DIR" "$TARGET"

echo "" >&2
echo "Shelf hydrated to $TARGET" >&2
echo "" >&2

# Print file listing so the agent sees the structure
echo "Files:"
find "$TARGET" -type f | sort | while read -r f; do
  echo "  ${f#"$TARGET"/}"
done
```

### scripts/shelv-poll-status.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# shelv-poll-status.sh — Poll a shelf until it reaches a terminal status
# Usage:
#   shelv-poll-status.sh <shelf-public-id>
#
# Environment:
#   SHELV_API_KEY   (required) API key from shelv.dev

SHELV_API_KEY="${SHELV_API_KEY:-}"
API_URL="https://api.shelv.dev"

SHELF_ID=""
INTERVAL=5
MAX_ATTEMPTS=120

usage() {
  cat >&2 <<'EOF'
Usage: shelv-poll-status.sh <shelf-public-id>

Polls GET /v1/shelves/{id} every 5 seconds until the shelf reaches a
terminal status (ready, review, or failed).

Exit codes:
  0   Shelf reached "ready" or "review"
  1   Shelf reached "failed" or polling timed out

Environment:
  SHELV_API_KEY   Required. Your Shelv API key.
EOF
  exit 1
}

# Parse arguments
while [ $# -gt 0 ]; do
  case "$1" in
    --help|-h)
      usage
      ;;
    -*)
      echo "Error: Unknown flag: $1" >&2
      usage
      ;;
    *)
      if [ -z "$SHELF_ID" ]; then
        SHELF_ID="$1"
      else
        echo "Error: Unexpected argument: $1" >&2
        usage
      fi
      shift
      ;;
  esac
done

if [ -z "$SHELF_ID" ]; then
  echo "Error: shelf-public-id is required" >&2
  usage
fi

if [ -z "$SHELV_API_KEY" ]; then
  echo "Error: SHELV_API_KEY environment variable is required" >&2
  echo "Get your API key at https://shelv.dev -> Settings -> API Keys" >&2
  exit 1
fi

for cmd in curl jq; do
  if ! command -v "$cmd" >/dev/null 2>&1; then
    echo "Error: $cmd is required but not found" >&2
    exit 1
  fi
done

ATTEMPT=0

while true; do
  ATTEMPT=$((ATTEMPT + 1))

  if [ "$ATTEMPT" -gt "$MAX_ATTEMPTS" ]; then
    echo "Error: Timed out after $MAX_ATTEMPTS attempts ($((MAX_ATTEMPTS * INTERVAL))s)" >&2
    exit 1
  fi

  RESPONSE=$(curl -sS -w "\n%{http_code}" \
    -H "Authorization: Bearer $SHELV_API_KEY" \
    -- "$API_URL/v1/shelves/$SHELF_ID")

  HTTP_CODE=$(echo "$RESPONSE" | tail -n1)
  BODY=$(echo "$RESPONSE" | sed '$d')

  if [ "$HTTP_CODE" != "200" ]; then
    echo "Error: API returned HTTP $HTTP_CODE" >&2
    echo "$BODY" >&2
    exit 1
  fi

  STATUS=$(echo "$BODY" | jq -r '.status')
  NAME=$(echo "$BODY" | jq -r '.name // empty')

  case "$STATUS" in
    ready)
      echo "Status: ready"
      echo "Shelf \"$NAME\" is ready."
      exit 0
      ;;
    review)
      echo "Status: review"
      echo "Shelf \"$NAME\" is in review mode. Approve or regenerate to continue."
      exit 0
      ;;
    failed)
      ERROR_MSG=$(echo "$BODY" | jq -r '.errorMessage // "Unknown error"')
      FAILED_STEP=$(echo "$BODY" | jq -r '.failedAtStep // "unknown"')
      echo "Status: failed" >&2
      echo "Shelf \"$NAME\" failed at step: $FAILED_STEP" >&2
      echo "Error: $ERROR_MSG" >&2
      exit 1
      ;;
    *)
      echo "Status: $STATUS (attempt $ATTEMPT/$MAX_ATTEMPTS)" >&2
      sleep "$INTERVAL"
      ;;
  esac
done
```

### scripts/shelv-upload.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# shelv-upload.sh — Upload a PDF to Shelv and create a new shelf
# Usage:
#   shelv-upload.sh <file> [--name <name>] [--template <template>] [--review] [--wait]
#
# Environment:
#   SHELV_API_KEY   (required) API key from shelv.dev

SHELV_API_KEY="${SHELV_API_KEY:-}"
API_URL="https://api.shelv.dev"

FILE_PATH=""
SHELF_NAME=""
TEMPLATE=""
REVIEW=""
WAIT=false
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"

usage() {
  cat >&2 <<'EOF'
Usage: shelv-upload.sh <file> [options]

Upload a PDF document to create a new shelf.

Options:
  --name <name>         Display name for the shelf
  --template <template> Structuring template: book, legal-contract, academic-paper
  --review              Pause in review status before finalizing
  --wait                Wait for processing to complete (chains into shelv-poll-status.sh)

Environment:
  SHELV_API_KEY   Required. Your Shelv API key.
EOF
  exit 1
}

# Parse arguments
while [ $# -gt 0 ]; do
  case "$1" in
    --name)
      SHELF_NAME="$2"
      shift 2
      ;;
    --template)
      TEMPLATE="$2"
      shift 2
      ;;
    --review)
      REVIEW="true"
      shift
      ;;
    --wait)
      WAIT=true
      shift
      ;;
    --help|-h)
      usage
      ;;
    -*)
      echo "Error: Unknown flag: $1" >&2
      usage
      ;;
    *)
      if [ -z "$FILE_PATH" ]; then
        FILE_PATH="$1"
      else
        echo "Error: Unexpected argument: $1" >&2
        usage
      fi
      shift
      ;;
  esac
done

if [ -z "$FILE_PATH" ]; then
  echo "Error: file path is required" >&2
  usage
fi

if [ ! -f "$FILE_PATH" ]; then
  echo "Error: File not found: $FILE_PATH" >&2
  exit 1
fi

if [ -z "$SHELV_API_KEY" ]; then
  echo "Error: SHELV_API_KEY environment variable is required" >&2
  echo "Get your API key at https://shelv.dev -> Settings -> API Keys" >&2
  exit 1
fi

for cmd in curl jq; do
  if ! command -v "$cmd" >/dev/null 2>&1; then
    echo "Error: $cmd is required but not found" >&2
    exit 1
  fi
done

# Build curl arguments
CURL_ARGS=(-sS -w "\n%{http_code}" \
  -X POST \
  -H "Authorization: Bearer $SHELV_API_KEY" \
  -F "file=@$FILE_PATH")

if [ -n "$SHELF_NAME" ]; then
  CURL_ARGS+=(-F "name=$SHELF_NAME")
fi

if [ -n "$TEMPLATE" ]; then
  CURL_ARGS+=(-F "template=$TEMPLATE")
fi

if [ -n "$REVIEW" ]; then
  CURL_ARGS+=(-F "review=true")
fi

echo "Uploading $(basename "$FILE_PATH")..." >&2
RESPONSE=$(curl "${CURL_ARGS[@]}" -- "$API_URL/v1/shelves")

HTTP_CODE=$(echo "$RESPONSE" | tail -n1)
BODY=$(echo "$RESPONSE" | sed '$d')

if [ "$HTTP_CODE" != "201" ]; then
  echo "Error: Upload failed (HTTP $HTTP_CODE)" >&2
  echo "$BODY" >&2
  exit 1
fi

PUBLIC_ID=$(echo "$BODY" | jq -r '.publicId')
NAME=$(echo "$BODY" | jq -r '.name')

echo "Shelf created: $PUBLIC_ID ($NAME)" >&2
echo "$PUBLIC_ID"

# Optionally wait for processing
if [ "$WAIT" = true ]; then
  echo "" >&2
  echo "Waiting for processing to complete..." >&2
  exec "$SCRIPT_DIR/shelv-poll-status.sh" "$PUBLIC_ID"
fi
```

