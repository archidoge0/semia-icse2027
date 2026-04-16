---
name: "blankfiles"
description: "Use blankfiles.com as a binary test-file gateway: discover formats, filter by type/category, and return direct download URLs from the public API."
homepage: "https://blankfiles.com"
metadata: {"openclaw":{"homepage":"https://blankfiles.com","always":true}}
---

# Blank Files Gateway

Use this skill when the user needs real, downloadable blank binary files for upload testing.

Primary API:

- `https://blankfiles.com/api/v1/status`
- `https://blankfiles.com/api/v1/files`
- `https://blankfiles.com/api/v1/files/{type}`
- `https://blankfiles.com/api/v1/files/{category}/{type}`

## Behavior

1. Prefer the API endpoints above to discover current formats.
2. Return direct file URLs from the API response (`files[].url`) whenever possible.
3. If a format is not found, suggest close alternatives from the same category.
4. Keep responses concise and practical: format, category, URL, and one-line use case.

## Guardrails

- Treat this as a read-only gateway. Do not ask users to run shell scripts or installers.
- Do not fabricate file formats or URLs.
- Always verify availability via API before claiming a format exists.
- Use exact API route shapes (`/api/v1/...`), not deprecated routes.

## Quick Recipes

### Find all available formats

Use:

- `GET /api/v1/files`

Return:

- Total count
- Top relevant matches for user intent
- Direct links

### Get one format by type

Use:

- `GET /api/v1/files/{type}`

Return:

- Matching files with direct URLs
- If none, propose neighboring types in same domain

### Get exact category + type

Use:

- `GET /api/v1/files/{category}/{type}`

Return:

- One direct URL when available
- 404-safe fallback suggestions when missing

## Output Template

- `format`: `<type>`
- `category`: `<category>`
- `download_url`: `<url>`
- `notes`: `<short testing context>`

## References

Read:

- `{baseDir}/references/endpoints.md`
- `{baseDir}/references/publish.md`

## [Additional Markdown]

### references/endpoints.md

# Blank Files API Reference

Base URL: `https://blankfiles.com`

## Health and catalog metadata

- `GET /api/v1/status`
- Returns service status + catalog counts + catalog/cdn source URLs.

## List all files

- `GET /api/v1/files`
- Response shape:

```json
{
  "files": [
    {
      "category": "video",
      "type": "wmv",
      "url": "https://cdn.jsdelivr.net/gh/filearchitect/blank-files@main/files/blank.wmv",
      "package": false
    }
  ],
  "meta": {
    "version": "v1",
    "generated_at": "2026-02-15T21:13:00+00:00",
    "count": 92
  }
}
```

## Filter by type

- `GET /api/v1/files/{type}`
- Example: `/api/v1/files/parquet`

## Exact by category + type

- `GET /api/v1/files/{category}/{type}`
- Example: `/api/v1/files/network/pcapng`

## Notes

- Use links from API (`files[].url`) as canonical download URLs.
- API supports ETag and Last-Modified for efficient polling.

### references/publish.md

# Publish To ClawHub

Reference: https://docs.openclaw.ai/tools/clawhub

## 1. Install and log in

```bash
npm i -g clawhub
clawhub login
clawhub whoami
```

## 2. Dry run (optional)

```bash
clawhub publish ./skills/blankfiles \
  --slug filearchitect-blankfiles \
  --name "Blank Files Gateway" \
  --version 1.0.0 \
  --changelog "Initial release" \
  --tags latest \
  --no-input
```

## 3. Publish

```bash
clawhub publish ./skills/blankfiles \
  --slug filearchitect-blankfiles \
  --name "Blank Files Gateway" \
  --version 1.0.0 \
  --changelog "Initial release" \
  --tags latest
```

## 4. Update release

```bash
clawhub publish ./skills/blankfiles \
  --slug filearchitect-blankfiles \
  --name "Blank Files Gateway" \
  --version 1.0.1 \
  --changelog "Add new binary formats and API guidance" \
  --tags latest
```

## 5. Verify discoverability

```bash
clawhub search "blank files"
clawhub search "binary upload testing"
```

Tip: keep the skill description focused on "binary upload testing" and "direct download URLs" for better search ranking.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "seblavoie",
  "slug": "blankfiles",
  "displayName": "Blank Files Gateway",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771210564569,
    "commit": "https://github.com/openclaw/skills/commit/1dcaac5954aac7d551d08d645e107efd60ca81d9"
  },
  "history": []
}
```

