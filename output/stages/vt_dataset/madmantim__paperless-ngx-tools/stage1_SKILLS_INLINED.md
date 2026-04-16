---
name: paperless-ngx
description: Manage documents in Paperless-ngx - search, upload, tag, and retrieve.
homepage: https://github.com/paperless-ngx/paperless-ngx
metadata: {"clawdbot":{"requires":{"env":["PAPERLESS_URL","PAPERLESS_TOKEN"]},"primaryEnv":"PAPERLESS_TOKEN"}}
---

# Paperless-ngx

Document management via Paperless-ngx REST API.

## Configuration

Set environment variables in `~/.clawdbot/clawdbot.json`:

```json
{
  "env": {
    "PAPERLESS_URL": "http://your-paperless-host:8000",
    "PAPERLESS_TOKEN": "your-api-token"
  }
}
```

Or configure via the skills entry (allows using `apiKey` shorthand):

```json
{
  "skills": {
    "entries": {
      "paperless-ngx": {
        "env": { "PAPERLESS_URL": "http://your-paperless-host:8000" },
        "apiKey": "your-api-token"
      }
    }
  }
}
```

Get your API token from Paperless web UI: Settings → Users & Groups → [user] → Generate Token.

## Quick Reference

| Task | Command |
|------|---------|
| Search documents | `node {baseDir}/scripts/search.mjs "query"` |
| List recent | `node {baseDir}/scripts/list.mjs [--limit N]` |
| Get document | `node {baseDir}/scripts/get.mjs <id> [--content]` |
| Upload document | `node {baseDir}/scripts/upload.mjs <file> [--title "..."] [--tags "a,b"]` |
| Download PDF | `node {baseDir}/scripts/download.mjs <id> [--output path]` |
| List tags | `node {baseDir}/scripts/tags.mjs` |
| List types | `node {baseDir}/scripts/types.mjs` |
| List correspondents | `node {baseDir}/scripts/correspondents.mjs` |

All scripts are in `{baseDir}/scripts/`.

## Common Workflows

### Find a document

```bash
# Full-text search
node {baseDir}/scripts/search.mjs "electricity bill december"

# Filter by tag
node {baseDir}/scripts/search.mjs --tag "tax-deductible"

# Filter by document type
node {baseDir}/scripts/search.mjs --type "Invoice"

# Filter by correspondent
node {baseDir}/scripts/search.mjs --correspondent "AGL"

# Combine filters
node {baseDir}/scripts/search.mjs "2025" --tag "unpaid" --type "Invoice"
```

### Get document details

```bash
# Metadata only
node {baseDir}/scripts/get.mjs 28

# Include OCR text content
node {baseDir}/scripts/get.mjs 28 --content

# Full content (no truncation)
node {baseDir}/scripts/get.mjs 28 --content --full
```

### Upload a document

```bash
# Basic upload (title auto-detected)
node {baseDir}/scripts/upload.mjs /path/to/invoice.pdf

# With metadata
node {baseDir}/scripts/upload.mjs /path/to/invoice.pdf \
  --title "AGL Electricity Jan 2026" \
  --tags "unpaid,utility" \
  --type "Invoice" \
  --correspondent "AGL" \
  --created "2026-01-15"
```

### Download a document

```bash
# Download to current directory
node {baseDir}/scripts/download.mjs 28

# Specify output path
node {baseDir}/scripts/download.mjs 28 --output ~/Downloads/document.pdf

# Get original (not archived/OCR'd version)
node {baseDir}/scripts/download.mjs 28 --original
```

### Manage metadata

```bash
# List all tags
node {baseDir}/scripts/tags.mjs

# List document types
node {baseDir}/scripts/types.mjs

# List correspondents
node {baseDir}/scripts/correspondents.mjs

# Create new tag
node {baseDir}/scripts/tags.mjs --create "new-tag-name"

# Create new correspondent
node {baseDir}/scripts/correspondents.mjs --create "New Company Name"
```

## Output Format

All scripts output JSON for easy parsing. Use `jq` for formatting:

```bash
node {baseDir}/scripts/search.mjs "invoice" | jq '.results[] | {id, title, created}'
```

## Advanced Usage

For complex queries or bulk operations, see [references/api.md](references/api.md) for direct API access patterns.

## Troubleshooting

**"PAPERLESS_URL not set"** — Add to `~/.clawdbot/clawdbot.json` env section or export in shell.

**"401 Unauthorized"** — Check PAPERLESS_TOKEN is valid. Regenerate in Paperless UI if needed.

**"Connection refused"** — Verify Paperless is running and URL is correct (include port).

**Upload fails silently** — Check Paperless logs; file may be duplicate or unsupported format.

## [Additional Markdown]

### references/api.md

# Paperless-ngx API Reference

Direct API access for advanced operations not covered by the convenience scripts.

## Authentication

All requests require the `Authorization` header:

```
Authorization: Token YOUR_API_TOKEN
```

## Base URL

```
${PAPERLESS_URL}/api/
```

## Core Endpoints

### Documents

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/documents/` | List documents (paginated) |
| GET | `/api/documents/{id}/` | Get document details |
| POST | `/api/documents/post_document/` | Upload new document |
| PATCH | `/api/documents/{id}/` | Update document metadata |
| DELETE | `/api/documents/{id}/` | Delete document |
| GET | `/api/documents/{id}/download/` | Download archived PDF |
| GET | `/api/documents/{id}/original/` | Download original file |
| GET | `/api/documents/{id}/preview/` | Get document preview |
| GET | `/api/documents/{id}/thumb/` | Get thumbnail |

### Query Parameters for Documents

| Parameter | Description | Example |
|-----------|-------------|---------|
| `query` | Full-text search | `?query=invoice electricity` |
| `tags__id__in` | Filter by tag IDs (comma-sep) | `?tags__id__in=1,2,3` |
| `document_type__id` | Filter by type ID | `?document_type__id=2` |
| `correspondent__id` | Filter by correspondent ID | `?correspondent__id=5` |
| `created__date__gte` | Created on or after | `?created__date__gte=2025-01-01` |
| `created__date__lte` | Created on or before | `?created__date__lte=2025-12-31` |
| `added__date__gte` | Added on or after | `?added__date__gte=2025-01-01` |
| `ordering` | Sort field (prefix `-` for desc) | `?ordering=-created` |
| `page_size` | Results per page | `?page_size=25` |
| `page` | Page number | `?page=2` |

### Tags

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/tags/` | List all tags |
| POST | `/api/tags/` | Create tag |
| GET | `/api/tags/{id}/` | Get tag details |
| PATCH | `/api/tags/{id}/` | Update tag |
| DELETE | `/api/tags/{id}/` | Delete tag |

### Document Types

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/document_types/` | List all types |
| POST | `/api/document_types/` | Create type |
| GET | `/api/document_types/{id}/` | Get type details |
| PATCH | `/api/document_types/{id}/` | Update type |
| DELETE | `/api/document_types/{id}/` | Delete type |

### Correspondents

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/correspondents/` | List all correspondents |
| POST | `/api/correspondents/` | Create correspondent |
| GET | `/api/correspondents/{id}/` | Get correspondent details |
| PATCH | `/api/correspondents/{id}/` | Update correspondent |
| DELETE | `/api/correspondents/{id}/` | Delete correspondent |

### Mail

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/mail_accounts/` | List email accounts |
| GET | `/api/mail_rules/` | List mail rules |
| POST | `/api/mail_accounts/{id}/test/` | Test email connection |

### Saved Views

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/saved_views/` | List saved views |
| POST | `/api/saved_views/` | Create saved view |

## Examples

### Update document metadata

```bash
curl -X PATCH \
  -H "Authorization: Token $PAPERLESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"title": "New Title", "correspondent": 5, "tags": [1, 2]}' \
  "$PAPERLESS_URL/api/documents/28/"
```

### Bulk edit documents

```bash
curl -X POST \
  -H "Authorization: Token $PAPERLESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"documents": [1, 2, 3], "method": "modify_tags", "parameters": {"add_tags": [5]}}' \
  "$PAPERLESS_URL/api/documents/bulk_edit/"
```

### Search with date range

```bash
curl -H "Authorization: Token $PAPERLESS_TOKEN" \
  "$PAPERLESS_URL/api/documents/?query=invoice&created__date__gte=2025-01-01&created__date__lte=2025-12-31"
```

### Get document statistics

```bash
curl -H "Authorization: Token $PAPERLESS_TOKEN" \
  "$PAPERLESS_URL/api/statistics/"
```

## Response Format

All endpoints return JSON. List endpoints use pagination:

```json
{
  "count": 100,
  "next": "http://host/api/documents/?page=2",
  "previous": null,
  "all": [1, 2, 3, ...],
  "results": [...]
}
```

## Error Handling

| Status | Meaning |
|--------|---------|
| 200 | Success |
| 201 | Created |
| 400 | Bad request (validation error) |
| 401 | Unauthorized (bad/missing token) |
| 404 | Not found |
| 500 | Server error |

Error responses include a message:

```json
{
  "detail": "Error description"
}
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "madmantim",
  "slug": "paperless-ngx-tools",
  "displayName": "paperless-ngx-tools",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1769402099552,
    "commit": "https://github.com/clawdbot/skills/commit/ec7138f5b554bfc4fc74496f3b4d7a838b2ccf34"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1769401410327,
      "commit": "https://github.com/clawdbot/skills/commit/3677e2cfb1bed70c883c0b815d759c634824e7d3"
    }
  ]
}
```

### scripts/correspondents.mjs

```
#!/usr/bin/env node
/**
 * List or create correspondents in Paperless-ngx
 * Usage: node correspondents.mjs [--create "name"]
 */

import { parseArgs } from 'node:util';

const PAPERLESS_URL = process.env.PAPERLESS_URL;
const PAPERLESS_TOKEN = process.env.PAPERLESS_TOKEN;

if (!PAPERLESS_URL || !PAPERLESS_TOKEN) {
  console.error(JSON.stringify({ error: 'PAPERLESS_URL and PAPERLESS_TOKEN must be set' }));
  process.exit(1);
}

const { values } = parseArgs({
  options: {
    create: { type: 'string', short: 'c' },
    help: { type: 'boolean', short: 'h' }
  }
});

if (values.help) {
  console.log(`Usage: correspondents.mjs [options]
  
Options:
  -c, --create <name>  Create a new correspondent
  -h, --help           Show this help`);
  process.exit(0);
}

const baseUrl = PAPERLESS_URL.replace(/\/$/, '');

async function run() {
  if (values.create) {
    const res = await fetch(`${baseUrl}/api/correspondents/`, {
      method: 'POST',
      headers: {
        'Authorization': `Token ${PAPERLESS_TOKEN}`,
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({ name: values.create })
    });
    
    if (!res.ok) {
      const text = await res.text();
      throw new Error(`HTTP ${res.status}: ${text}`);
    }
    
    const correspondent = await res.json();
    console.log(JSON.stringify({ created: true, correspondent }, null, 2));
  } else {
    const res = await fetch(`${baseUrl}/api/correspondents/`, {
      headers: { 'Authorization': `Token ${PAPERLESS_TOKEN}` }
    });
    
    if (!res.ok) throw new Error(`HTTP ${res.status}: ${res.statusText}`);
    
    const data = await res.json();
    const correspondents = data.results.map(c => ({
      id: c.id,
      name: c.name,
      document_count: c.document_count
    }));
    
    console.log(JSON.stringify({ count: data.count, correspondents }, null, 2));
  }
}

run().catch(err => {
  console.error(JSON.stringify({ error: err.message }));
  process.exit(1);
});
```

### scripts/download.mjs

```
#!/usr/bin/env node
/**
 * Download document from Paperless-ngx
 * Usage: node download.mjs <id> [--output path] [--original]
 */

import { parseArgs } from 'node:util';
import { writeFile } from 'node:fs/promises';
import { join } from 'node:path';

const PAPERLESS_URL = process.env.PAPERLESS_URL;
const PAPERLESS_TOKEN = process.env.PAPERLESS_TOKEN;

if (!PAPERLESS_URL || !PAPERLESS_TOKEN) {
  console.error(JSON.stringify({ error: 'PAPERLESS_URL and PAPERLESS_TOKEN must be set' }));
  process.exit(1);
}

const { values, positionals } = parseArgs({
  allowPositionals: true,
  options: {
    output: { type: 'string', short: 'o' },
    original: { type: 'boolean' },
    help: { type: 'boolean', short: 'h' }
  }
});

if (values.help || positionals.length === 0) {
  console.log(`Usage: download.mjs <document-id> [options]
  
Options:
  -o, --output <path>  Output file path (default: original filename in cwd)
  --original           Download original file instead of archived/OCR'd version
  -h, --help           Show this help`);
  process.exit(values.help ? 0 : 1);
}

const headers = { 'Authorization': `Token ${PAPERLESS_TOKEN}` };
const baseUrl = PAPERLESS_URL.replace(/\/$/, '');

async function download() {
  const docId = positionals[0];
  
  // Get document metadata first
  const metaRes = await fetch(`${baseUrl}/api/documents/${docId}/`, { headers });
  if (!metaRes.ok) throw new Error(`HTTP ${metaRes.status}: ${metaRes.statusText}`);
  const meta = await metaRes.json();
  
  // Determine which file to download
  const endpoint = values.original ? 'original' : 'download';
  const filename = values.original ? meta.original_file_name : (meta.archived_file_name || meta.original_file_name);
  
  // Download the file
  const res = await fetch(`${baseUrl}/api/documents/${docId}/${endpoint}/`, { headers });
  if (!res.ok) throw new Error(`HTTP ${res.status}: ${res.statusText}`);
  
  const buffer = Buffer.from(await res.arrayBuffer());
  
  // Determine output path
  const outputPath = values.output || join(process.cwd(), filename);
  
  await writeFile(outputPath, buffer);
  
  console.log(JSON.stringify({
    success: true,
    document_id: docId,
    title: meta.title,
    file: outputPath,
    size_bytes: buffer.length
  }, null, 2));
}

download().catch(err => {
  console.error(JSON.stringify({ error: err.message }));
  process.exit(1);
});
```

### scripts/get.mjs

```
#!/usr/bin/env node
/**
 * Get document details from Paperless-ngx
 * Usage: node get.mjs <id> [--content] [--full]
 */

import { parseArgs } from 'node:util';

const PAPERLESS_URL = process.env.PAPERLESS_URL;
const PAPERLESS_TOKEN = process.env.PAPERLESS_TOKEN;

if (!PAPERLESS_URL || !PAPERLESS_TOKEN) {
  console.error(JSON.stringify({ error: 'PAPERLESS_URL and PAPERLESS_TOKEN must be set' }));
  process.exit(1);
}

const { values, positionals } = parseArgs({
  allowPositionals: true,
  options: {
    content: { type: 'boolean', short: 'c' },
    full: { type: 'boolean', short: 'f' },
    help: { type: 'boolean', short: 'h' }
  }
});

if (values.help || positionals.length === 0) {
  console.log(`Usage: get.mjs <document-id> [options]
  
Options:
  -c, --content  Include OCR text content
  -f, --full     Don't truncate content (default: 2000 chars)
  -h, --help     Show this help`);
  process.exit(values.help ? 0 : 1);
}

const headers = { 'Authorization': `Token ${PAPERLESS_TOKEN}` };
const baseUrl = PAPERLESS_URL.replace(/\/$/, '');

async function fetchJson(url) {
  const res = await fetch(url, { headers });
  if (!res.ok) throw new Error(`HTTP ${res.status}: ${res.statusText}`);
  return res.json();
}

async function get() {
  const docId = positionals[0];
  
  const doc = await fetchJson(`${baseUrl}/api/documents/${docId}/`);
  
  // Fetch metadata for names
  const [tags, types, correspondents] = await Promise.all([
    fetchJson(`${baseUrl}/api/tags/`),
    fetchJson(`${baseUrl}/api/document_types/`),
    fetchJson(`${baseUrl}/api/correspondents/`)
  ]);
  
  const tagMap = Object.fromEntries(tags.results.map(t => [t.id, t.name]));
  const typeMap = Object.fromEntries(types.results.map(t => [t.id, t.name]));
  const corrMap = Object.fromEntries(correspondents.results.map(c => [c.id, c.name]));
  
  const result = {
    id: doc.id,
    title: doc.title,
    created: doc.created,
    added: doc.added,
    modified: doc.modified,
    correspondent: doc.correspondent ? corrMap[doc.correspondent] : null,
    document_type: doc.document_type ? typeMap[doc.document_type] : null,
    tags: doc.tags.map(tid => tagMap[tid] || tid),
    archive_serial_number: doc.archive_serial_number,
    original_file_name: doc.original_file_name,
    archived_file_name: doc.archived_file_name
  };
  
  if (values.content) {
    let content = doc.content || '';
    if (!values.full && content.length > 2000) {
      content = content.substring(0, 2000) + '\n... [truncated, use --full for complete content]';
    }
    result.content = content;
  }
  
  console.log(JSON.stringify(result, null, 2));
}

get().catch(err => {
  console.error(JSON.stringify({ error: err.message }));
  process.exit(1);
});
```

### scripts/list.mjs

```
#!/usr/bin/env node
/**
 * List recent documents in Paperless-ngx
 * Usage: node list.mjs [--limit N] [--ordering field]
 */

import { parseArgs } from 'node:util';

const PAPERLESS_URL = process.env.PAPERLESS_URL;
const PAPERLESS_TOKEN = process.env.PAPERLESS_TOKEN;

if (!PAPERLESS_URL || !PAPERLESS_TOKEN) {
  console.error(JSON.stringify({ error: 'PAPERLESS_URL and PAPERLESS_TOKEN must be set' }));
  process.exit(1);
}

const { values } = parseArgs({
  options: {
    limit: { type: 'string', short: 'l', default: '10' },
    ordering: { type: 'string', short: 'o', default: '-added' },
    help: { type: 'boolean', short: 'h' }
  }
});

if (values.help) {
  console.log(`Usage: list.mjs [options]
  
Options:
  -l, --limit <n>       Max results (default: 10)
  -o, --ordering <field> Sort field (default: -added, use - prefix for descending)
                        Fields: added, created, title, correspondent, document_type
  -h, --help            Show this help`);
  process.exit(0);
}

const headers = { 'Authorization': `Token ${PAPERLESS_TOKEN}` };
const baseUrl = PAPERLESS_URL.replace(/\/$/, '');

async function fetchJson(url) {
  const res = await fetch(url, { headers });
  if (!res.ok) throw new Error(`HTTP ${res.status}: ${res.statusText}`);
  return res.json();
}

async function list() {
  const limit = parseInt(values.limit) || 10;
  const ordering = values.ordering;
  
  const params = new URLSearchParams();
  params.set('page_size', limit.toString());
  params.set('ordering', ordering);
  
  const data = await fetchJson(`${baseUrl}/api/documents/?${params}`);
  
  // Fetch metadata for names
  const [tags, types, correspondents] = await Promise.all([
    fetchJson(`${baseUrl}/api/tags/`),
    fetchJson(`${baseUrl}/api/document_types/`),
    fetchJson(`${baseUrl}/api/correspondents/`)
  ]);
  
  const tagMap = Object.fromEntries(tags.results.map(t => [t.id, t.name]));
  const typeMap = Object.fromEntries(types.results.map(t => [t.id, t.name]));
  const corrMap = Object.fromEntries(correspondents.results.map(c => [c.id, c.name]));
  
  const results = data.results.map(doc => ({
    id: doc.id,
    title: doc.title,
    created: doc.created,
    added: doc.added,
    correspondent: doc.correspondent ? corrMap[doc.correspondent] : null,
    document_type: doc.document_type ? typeMap[doc.document_type] : null,
    tags: doc.tags.map(tid => tagMap[tid] || tid)
  }));
  
  console.log(JSON.stringify({ count: data.count, results }, null, 2));
}

list().catch(err => {
  console.error(JSON.stringify({ error: err.message }));
  process.exit(1);
});
```

### scripts/search.mjs

```
#!/usr/bin/env node
/**
 * Search documents in Paperless-ngx
 * Usage: node search.mjs "query" [--tag X] [--type X] [--correspondent X] [--limit N]
 */

import { parseArgs } from 'node:util';

const PAPERLESS_URL = process.env.PAPERLESS_URL;
const PAPERLESS_TOKEN = process.env.PAPERLESS_TOKEN;

if (!PAPERLESS_URL || !PAPERLESS_TOKEN) {
  console.error(JSON.stringify({ error: 'PAPERLESS_URL and PAPERLESS_TOKEN must be set' }));
  process.exit(1);
}

const { values, positionals } = parseArgs({
  allowPositionals: true,
  options: {
    tag: { type: 'string', short: 't' },
    type: { type: 'string', short: 'T' },
    correspondent: { type: 'string', short: 'c' },
    limit: { type: 'string', short: 'l', default: '20' },
    help: { type: 'boolean', short: 'h' }
  }
});

if (values.help) {
  console.log(`Usage: search.mjs [query] [options]
  
Options:
  -t, --tag <name>           Filter by tag name
  -T, --type <name>          Filter by document type name
  -c, --correspondent <name> Filter by correspondent name
  -l, --limit <n>            Max results (default: 20)
  -h, --help                 Show this help`);
  process.exit(0);
}

const headers = { 'Authorization': `Token ${PAPERLESS_TOKEN}` };
const baseUrl = PAPERLESS_URL.replace(/\/$/, '');

async function fetchJson(url) {
  const res = await fetch(url, { headers });
  if (!res.ok) throw new Error(`HTTP ${res.status}: ${res.statusText}`);
  return res.json();
}

async function resolveId(endpoint, name) {
  if (!name) return null;
  const data = await fetchJson(`${baseUrl}/api/${endpoint}/`);
  const match = data.results.find(r => r.name.toLowerCase() === name.toLowerCase());
  return match?.id || null;
}

async function search() {
  const query = positionals[0] || '';
  const limit = parseInt(values.limit) || 20;
  
  // Build query params
  const params = new URLSearchParams();
  params.set('page_size', limit.toString());
  if (query) params.set('query', query);
  
  // Resolve names to IDs
  if (values.tag) {
    const tagId = await resolveId('tags', values.tag);
    if (tagId) params.set('tags__id__in', tagId.toString());
    else console.error(`Warning: Tag "${values.tag}" not found`);
  }
  
  if (values.type) {
    const typeId = await resolveId('document_types', values.type);
    if (typeId) params.set('document_type__id', typeId.toString());
    else console.error(`Warning: Type "${values.type}" not found`);
  }
  
  if (values.correspondent) {
    const corrId = await resolveId('correspondents', values.correspondent);
    if (corrId) params.set('correspondent__id', corrId.toString());
    else console.error(`Warning: Correspondent "${values.correspondent}" not found`);
  }
  
  // Fetch documents
  const data = await fetchJson(`${baseUrl}/api/documents/?${params}`);
  
  // Fetch tag/type/correspondent names for display
  const [tags, types, correspondents] = await Promise.all([
    fetchJson(`${baseUrl}/api/tags/`),
    fetchJson(`${baseUrl}/api/document_types/`),
    fetchJson(`${baseUrl}/api/correspondents/`)
  ]);
  
  const tagMap = Object.fromEntries(tags.results.map(t => [t.id, t.name]));
  const typeMap = Object.fromEntries(types.results.map(t => [t.id, t.name]));
  const corrMap = Object.fromEntries(correspondents.results.map(c => [c.id, c.name]));
  
  // Format results
  const results = data.results.map(doc => ({
    id: doc.id,
    title: doc.title,
    created: doc.created,
    added: doc.added,
    correspondent: doc.correspondent ? corrMap[doc.correspondent] : null,
    document_type: doc.document_type ? typeMap[doc.document_type] : null,
    tags: doc.tags.map(tid => tagMap[tid] || tid),
    archive_serial_number: doc.archive_serial_number
  }));
  
  console.log(JSON.stringify({ count: data.count, results }, null, 2));
}

search().catch(err => {
  console.error(JSON.stringify({ error: err.message }));
  process.exit(1);
});
```

### scripts/tags.mjs

```
#!/usr/bin/env node
/**
 * List or create tags in Paperless-ngx
 * Usage: node tags.mjs [--create "name"]
 */

import { parseArgs } from 'node:util';

const PAPERLESS_URL = process.env.PAPERLESS_URL;
const PAPERLESS_TOKEN = process.env.PAPERLESS_TOKEN;

if (!PAPERLESS_URL || !PAPERLESS_TOKEN) {
  console.error(JSON.stringify({ error: 'PAPERLESS_URL and PAPERLESS_TOKEN must be set' }));
  process.exit(1);
}

const { values } = parseArgs({
  options: {
    create: { type: 'string', short: 'c' },
    help: { type: 'boolean', short: 'h' }
  }
});

if (values.help) {
  console.log(`Usage: tags.mjs [options]
  
Options:
  -c, --create <name>  Create a new tag
  -h, --help           Show this help`);
  process.exit(0);
}

const baseUrl = PAPERLESS_URL.replace(/\/$/, '');

async function run() {
  if (values.create) {
    // Create new tag
    const res = await fetch(`${baseUrl}/api/tags/`, {
      method: 'POST',
      headers: {
        'Authorization': `Token ${PAPERLESS_TOKEN}`,
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({ name: values.create })
    });
    
    if (!res.ok) {
      const text = await res.text();
      throw new Error(`HTTP ${res.status}: ${text}`);
    }
    
    const tag = await res.json();
    console.log(JSON.stringify({ created: true, tag }, null, 2));
  } else {
    // List all tags
    const res = await fetch(`${baseUrl}/api/tags/`, {
      headers: { 'Authorization': `Token ${PAPERLESS_TOKEN}` }
    });
    
    if (!res.ok) throw new Error(`HTTP ${res.status}: ${res.statusText}`);
    
    const data = await res.json();
    const tags = data.results.map(t => ({
      id: t.id,
      name: t.name,
      document_count: t.document_count,
      color: t.color
    }));
    
    console.log(JSON.stringify({ count: data.count, tags }, null, 2));
  }
}

run().catch(err => {
  console.error(JSON.stringify({ error: err.message }));
  process.exit(1);
});
```

### scripts/types.mjs

```
#!/usr/bin/env node
/**
 * List or create document types in Paperless-ngx
 * Usage: node types.mjs [--create "name"]
 */

import { parseArgs } from 'node:util';

const PAPERLESS_URL = process.env.PAPERLESS_URL;
const PAPERLESS_TOKEN = process.env.PAPERLESS_TOKEN;

if (!PAPERLESS_URL || !PAPERLESS_TOKEN) {
  console.error(JSON.stringify({ error: 'PAPERLESS_URL and PAPERLESS_TOKEN must be set' }));
  process.exit(1);
}

const { values } = parseArgs({
  options: {
    create: { type: 'string', short: 'c' },
    help: { type: 'boolean', short: 'h' }
  }
});

if (values.help) {
  console.log(`Usage: types.mjs [options]
  
Options:
  -c, --create <name>  Create a new document type
  -h, --help           Show this help`);
  process.exit(0);
}

const baseUrl = PAPERLESS_URL.replace(/\/$/, '');

async function run() {
  if (values.create) {
    const res = await fetch(`${baseUrl}/api/document_types/`, {
      method: 'POST',
      headers: {
        'Authorization': `Token ${PAPERLESS_TOKEN}`,
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({ name: values.create })
    });
    
    if (!res.ok) {
      const text = await res.text();
      throw new Error(`HTTP ${res.status}: ${text}`);
    }
    
    const docType = await res.json();
    console.log(JSON.stringify({ created: true, document_type: docType }, null, 2));
  } else {
    const res = await fetch(`${baseUrl}/api/document_types/`, {
      headers: { 'Authorization': `Token ${PAPERLESS_TOKEN}` }
    });
    
    if (!res.ok) throw new Error(`HTTP ${res.status}: ${res.statusText}`);
    
    const data = await res.json();
    const types = data.results.map(t => ({
      id: t.id,
      name: t.name,
      document_count: t.document_count
    }));
    
    console.log(JSON.stringify({ count: data.count, types }, null, 2));
  }
}

run().catch(err => {
  console.error(JSON.stringify({ error: err.message }));
  process.exit(1);
});
```

### scripts/upload.mjs

```
#!/usr/bin/env node
/**
 * Upload document to Paperless-ngx
 * Usage: node upload.mjs <file> [--title "..."] [--tags "a,b"] [--type X] [--correspondent X]
 */

import { parseArgs } from 'node:util';
import { createReadStream, statSync } from 'node:fs';
import { basename } from 'node:path';

const PAPERLESS_URL = process.env.PAPERLESS_URL;
const PAPERLESS_TOKEN = process.env.PAPERLESS_TOKEN;

if (!PAPERLESS_URL || !PAPERLESS_TOKEN) {
  console.error(JSON.stringify({ error: 'PAPERLESS_URL and PAPERLESS_TOKEN must be set' }));
  process.exit(1);
}

const { values, positionals } = parseArgs({
  allowPositionals: true,
  options: {
    title: { type: 'string', short: 't' },
    tags: { type: 'string', short: 'T' },
    type: { type: 'string' },
    correspondent: { type: 'string', short: 'c' },
    created: { type: 'string', short: 'd' },
    help: { type: 'boolean', short: 'h' }
  }
});

if (values.help || positionals.length === 0) {
  console.log(`Usage: upload.mjs <file> [options]
  
Options:
  -t, --title <title>        Document title
  -T, --tags <a,b,c>         Comma-separated tag names
  --type <name>              Document type name
  -c, --correspondent <name> Correspondent name
  -d, --created <YYYY-MM-DD> Document date
  -h, --help                 Show this help`);
  process.exit(values.help ? 0 : 1);
}

const baseUrl = PAPERLESS_URL.replace(/\/$/, '');

async function fetchJson(url, options = {}) {
  const res = await fetch(url, {
    ...options,
    headers: { 'Authorization': `Token ${PAPERLESS_TOKEN}`, ...options.headers }
  });
  if (!res.ok) {
    const text = await res.text();
    throw new Error(`HTTP ${res.status}: ${text}`);
  }
  return res.json();
}

async function resolveOrCreateId(endpoint, name) {
  if (!name) return null;
  
  // Try to find existing
  const data = await fetchJson(`${baseUrl}/api/${endpoint}/`);
  const match = data.results.find(r => r.name.toLowerCase() === name.toLowerCase());
  if (match) return match.id;
  
  // Create new
  const created = await fetchJson(`${baseUrl}/api/${endpoint}/`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ name })
  });
  return created.id;
}

async function resolveTagIds(tagString) {
  if (!tagString) return [];
  const tagNames = tagString.split(',').map(t => t.trim()).filter(Boolean);
  const ids = await Promise.all(tagNames.map(name => resolveOrCreateId('tags', name)));
  return ids.filter(Boolean);
}

async function upload() {
  const filePath = positionals[0];
  
  // Verify file exists
  try {
    statSync(filePath);
  } catch {
    throw new Error(`File not found: ${filePath}`);
  }
  
  // Build form data
  const formData = new FormData();
  
  // Read file as blob
  const fileBuffer = await import('node:fs/promises').then(fs => fs.readFile(filePath));
  const blob = new Blob([fileBuffer]);
  formData.append('document', blob, basename(filePath));
  
  if (values.title) {
    formData.append('title', values.title);
  }
  
  if (values.created) {
    formData.append('created', values.created);
  }
  
  // Resolve correspondent and type
  if (values.correspondent) {
    const corrId = await resolveOrCreateId('correspondents', values.correspondent);
    if (corrId) formData.append('correspondent', corrId.toString());
  }
  
  if (values.type) {
    const typeId = await resolveOrCreateId('document_types', values.type);
    if (typeId) formData.append('document_type', typeId.toString());
  }
  
  // Resolve tags
  if (values.tags) {
    const tagIds = await resolveTagIds(values.tags);
    tagIds.forEach(id => formData.append('tags', id.toString()));
  }
  
  // Upload
  const res = await fetch(`${baseUrl}/api/documents/post_document/`, {
    method: 'POST',
    headers: { 'Authorization': `Token ${PAPERLESS_TOKEN}` },
    body: formData
  });
  
  if (!res.ok) {
    const text = await res.text();
    throw new Error(`Upload failed: HTTP ${res.status}: ${text}`);
  }
  
  // The response is just a task ID string
  const taskId = await res.text();
  
  console.log(JSON.stringify({
    success: true,
    message: 'Document queued for processing',
    task_id: taskId.replace(/"/g, ''),
    file: basename(filePath)
  }, null, 2));
}

upload().catch(err => {
  console.error(JSON.stringify({ error: err.message }));
  process.exit(1);
});
```

