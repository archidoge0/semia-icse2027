---
name: notion-sync
description: Bi-directional sync and management for Notion pages and databases. Use when working with Notion workspaces for collaborative editing, research tracking, project management, or when you need to sync markdown files to/from Notion pages or monitor Notion pages for changes.
homepage: https://github.com/robansuini/agent-skills
repository: https://github.com/robansuini/agent-skills/tree/main/productivity/notion-sync
license: MIT
metadata:
  clawdis:
    requires:
      env: [NOTION_API_KEY]
      bins: [node]
---

# Notion Sync

Bi-directional sync between markdown files and Notion pages, plus database management utilities for research tracking and project management.

## Upgrading

**From v2.0:** Replace `--token "ntn_..."` with `--token-file`, `--token-stdin`, or `NOTION_API_KEY` env var. Bare `--token` is no longer accepted (credentials should never appear in process listings).

**From v1.x:** See v2.0 changelog for migration details.

## Requirements

- **Node.js** v18 or later
- A **Notion integration token** (starts with `ntn_` or `secret_`)

## Setup

1. Go to https://www.notion.so/my-integrations
2. Create a new integration (or use an existing one)
3. Copy the "Internal Integration Token"
4. Pass the token using one of these methods (priority order used by scripts):

   **Option A — Token file (recommended):**
   ```bash
   echo "ntn_your_token" > ~/.notion-token && chmod 600 ~/.notion-token
   node scripts/search-notion.js "query" --token-file ~/.notion-token
   ```

   **Option B — Stdin pipe:**
   ```bash
   echo "$NOTION_API_KEY" | node scripts/search-notion.js "query" --token-stdin
   ```

   **Option C — Environment variable:**
   ```bash
   export NOTION_API_KEY="ntn_your_token"
   node scripts/search-notion.js "query"
   ```

   **Auto default:** If `~/.notion-token` exists, scripts use it automatically even without `--token-file`.

5. Share your Notion pages/databases with the integration:
   - Open the page/database in Notion
   - Click "Share" → "Invite"
   - Select your integration


## JSON Output Mode

All scripts support a global `--json` flag.

- Suppresses progress logs written to stderr
- Keeps stdout machine-readable for automation
- Errors are emitted as JSON: `{ "error": "..." }`

Example:
```bash
node scripts/query-database.js <db-id> --limit 5 --json
```

## Core Operations

### 1. Search Pages and Databases

Search across your Notion workspace by title or content.

```bash
node scripts/search-notion.js "<query>" [--filter page|database] [--limit 10] [--json]
```

**Examples:**
```bash
# Search for newsletter-related pages
node scripts/search-notion.js "newsletter"

# Find only databases
node scripts/search-notion.js "research" --filter database

# Limit results
node scripts/search-notion.js "AI" --limit 5
```

**Output:**
```json
[
  {
    "id": "page-id-here",
    "object": "page",
    "title": "Newsletter Draft",
    "url": "https://notion.so/...",
    "lastEdited": "2026-02-01T09:00:00.000Z"
  }
]
```

### 2. Query Databases with Filters

Query database contents with advanced filters and sorting.

```bash
node scripts/query-database.js <database-id> [--filter <json>] [--sort <json>] [--limit 10] [--json]
```

**Examples:**
```bash
# Get all items
node scripts/query-database.js xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx

# Filter by Status = "Complete"
node scripts/query-database.js <db-id> \
  --filter '{"property": "Status", "select": {"equals": "Complete"}}'

# Filter by Tags containing "AI"
node scripts/query-database.js <db-id> \
  --filter '{"property": "Tags", "multi_select": {"contains": "AI"}}'

# Sort by Date descending
node scripts/query-database.js <db-id> \
  --sort '[{"property": "Date", "direction": "descending"}]'

# Combine filter + sort
node scripts/query-database.js <db-id> \
  --filter '{"property": "Status", "select": {"equals": "Complete"}}' \
  --sort '[{"property": "Date", "direction": "descending"}]'
```

**Common filter patterns:**
- Select equals: `{"property": "Status", "select": {"equals": "Done"}}`
- Multi-select contains: `{"property": "Tags", "multi_select": {"contains": "AI"}}`
- Date after: `{"property": "Date", "date": {"after": "2024-01-01"}}`
- Checkbox is true: `{"property": "Published", "checkbox": {"equals": true}}`
- Number greater than: `{"property": "Count", "number": {"greater_than": 100}}`

### 3. Update Page Properties

Update properties for database pages (status, tags, dates, etc.).

```bash
node scripts/update-page-properties.js <page-id> <property-name> <value> [--type <type>] [--json]
```

**Supported types:** select, multi_select, checkbox, number, url, email, date, rich_text

**Examples:**
```bash
# Set status
node scripts/update-page-properties.js <page-id> Status "Complete" --type select

# Add multiple tags
node scripts/update-page-properties.js <page-id> Tags "AI,Leadership,Research" --type multi_select

# Set checkbox
node scripts/update-page-properties.js <page-id> Published true --type checkbox

# Set date
node scripts/update-page-properties.js <page-id> "Publish Date" "2024-02-01" --type date

# Set URL
node scripts/update-page-properties.js <page-id> "Source URL" "https://example.com" --type url

# Set number
node scripts/update-page-properties.js <page-id> "Word Count" 1200 --type number
```

### 4. Batch Update

Batch update a single property across multiple pages in one command.

**Mode 1 — Query + Update:**
```bash
node scripts/batch-update.js <database-id> <property-name> <value> --filter '<json>' [--type select] [--dry-run] [--limit 100]
```

**Example:**
```bash
node scripts/batch-update.js <db-id> Status Review \
  --filter '{"property":"Status","select":{"equals":"Draft"}}' \
  --type select
```

**Mode 2 — Page IDs from stdin:**
```bash
echo "page-id-1\npage-id-2\npage-id-3" | \
  node scripts/batch-update.js --stdin <property-name> <value> [--type select] [--dry-run]
```

**Features:**
- `--dry-run`: prints pages that would be updated (with current property value) without writing
- `--limit <n>`: max pages to process (default `100`)
- Pagination in query mode (`has_more`/`next_cursor`) up to limit
- Rate-limit friendly updates (300ms between page updates)
- Progress and summary on stderr, JSON result array on stdout

### 5. Markdown → Notion Sync

Push markdown content to Notion with full formatting support.

```bash
node scripts/md-to-notion.js \
  "<markdown-file-path>" \
  "<notion-parent-page-id>" \
  "<page-title>" [--json]
```

**Example:**
```bash
node scripts/md-to-notion.js \
  "projects/newsletter-draft.md" \
  "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx" \
  "Newsletter Draft - Feb 2026"
```

**Supported formatting:**
- Headings (H1-H3)
- Bold/italic text
- Links
- Bullet lists
- Code blocks with syntax highlighting
- Horizontal dividers
- Paragraphs

**Features:**
- Batched uploads (100 blocks per request)
- Automatic rate limiting (350ms between batches)
- Returns Notion page URL and ID

**Output:**
```
Parsed 294 blocks from markdown
✓ Created page: https://www.notion.so/[title-and-id]
✓ Appended 100 blocks (100-200)
✓ Appended 94 blocks (200-294)

✅ Successfully created Notion page!
```

### 6. Notion → Markdown Sync

Pull Notion page content and convert to markdown.

```bash
node scripts/notion-to-md.js <page-id> [output-file] [--json]
```

**Example:**
```bash
node scripts/notion-to-md.js \
  "abc123-example-page-id-456def" \
  "newsletter-updated.md"
```

**Features:**
- Converts Notion blocks to markdown
- Preserves formatting (headings, lists, code, quotes)
- Optional file output (writes to file or stdout)

### 7. Change Detection & Monitoring

Monitor Notion pages for edits and compare with local markdown files.

```bash
node scripts/watch-notion.js "<page-id>" "<local-markdown-path>" [--state-file <path>] [--json]
```

**Example:**
```bash
node scripts/watch-notion.js \
  "abc123-example-page-id-456def" \
  "projects/newsletter-draft.md"
```

**State tracking:** By default maintains state in `memory/notion-watch-state.json` (relative to current working directory). You can override with `--state-file <path>` (supports `~` expansion):

```bash
node scripts/watch-notion.js "<page-id>" "<local-path>" --state-file ~/.cache/notion-watch-state.json
```

Default state schema:
```json
{
  "pages": {
    "<page-id>": {
      "lastEditedTime": "2026-01-30T08:57:00.000Z",
      "lastChecked": "2026-01-31T19:41:54.000Z",
      "title": "Your Page Title"
    }
  }
}
```

**Output:**
```json
{
  "pageId": "<page-id>",
  "title": "Your Page Title",
  "lastEditedTime": "2026-01-30T08:57:00.000Z",
  "hasChanges": false,
  "localPath": "/path/to/your-draft.md",
  "actions": ["✓ No changes since last check"]
}
```

**Automated monitoring:** Schedule periodic checks using cron, CI pipelines, or any task scheduler:
```bash
# Example: cron job every 2 hours during work hours
0 9-21/2 * * * cd /path/to/workspace && node scripts/watch-notion.js "<page-id>" "<local-path>"
```

The script outputs JSON — pipe it to any notification system when `hasChanges` is `true`.

### 8. Database Management

#### Add Markdown Content to Database

Add a markdown file as a new page in any Notion database.

```bash
node scripts/add-to-database.js <database-id> "<page-title>" <markdown-file-path> [--json]
```

**Examples:**
```bash
# Add research output
node scripts/add-to-database.js \
  xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx \
  "Research Report - Feb 2026" \
  projects/research-insights.md

# Add project notes
node scripts/add-to-database.js \
  <project-db-id> \
  "Sprint Retrospective" \
  docs/retro-2026-02.md

# Add meeting notes
node scripts/add-to-database.js \
  <notes-db-id> \
  "Weekly Team Sync" \
  notes/sync-2026-02-06.md
```

**Features:**
- Creates database page with title property
- Converts markdown to Notion blocks (headings, paragraphs, dividers)
- Handles large files with batched uploads
- Returns page URL for immediate access

**Note:** Additional properties (Type, Tags, Status, etc.) must be set manually in Notion UI after creation.

#### Inspect Database Schema

```bash
node scripts/get-database-schema.js <database-id> [--json]
```

**Example output:**
```json
{
  "object": "database",
  "id": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx",
  "title": [{"plain_text": "Ax Resources"}],
  "properties": {
    "Name": {"type": "title"},
    "Type": {"type": "select"},
    "Tags": {"type": "multi_select"}
  }
}
```

**Use when:**
- Setting up new database integrations
- Debugging property names/types
- Understanding database structure

#### Archive Pages

```bash
node scripts/delete-notion-page.js <page-id> [--json]
```

**Note:** This archives the page (sets `archived: true`), not permanent deletion.

## Common Workflows

### Collaborative Editing Workflow

1. **Push local draft to Notion:**
   ```bash
   node scripts/md-to-notion.js draft.md <parent-id> "Draft Title"
   ```

2. **User edits in Notion** (anywhere, any device)

3. **Monitor for changes:**
   ```bash
   node scripts/watch-notion.js <page-id> <local-path>
   # Returns hasChanges: true when edited
   ```

4. **Pull updates back:**
   ```bash
   node scripts/notion-to-md.js <page-id> draft-updated.md
   ```

5. **Repeat as needed** (update same page, don't create v2/v3/etc.)

### Research Output Tracking

1. **Generate research locally** (e.g., via sub-agent)

2. **Sync to Notion database:**
   ```bash
   node scripts/add-research-to-db.js
   ```

3. **User adds metadata in Notion UI** (Type, Tags, Status properties)

4. **Access from anywhere** via Notion web/mobile

### Page ID Extraction

From Notion URL: `https://notion.so/Page-Title-abc123-example-page-id-456def`

Extract: `abc123-example-page-id-456def` (last part after title)

Or use the 32-char format: `abc123examplepageid456def` (hyphens optional)

## Limitations

- **Property updates:** Database properties (Type, Tags, Status) must be added manually in Notion UI after page creation. API property updates can be temperamental with inline databases.
- **Block limits:** Very large markdown files (>1000 blocks) may take several minutes to sync due to rate limiting.
- **Formatting:** Some complex markdown (tables, nested lists >3 levels) may not convert perfectly.

## Troubleshooting

**"Could not find page" error:**
- Ensure page/database is shared with your integration
- Check page ID format (32 chars, alphanumeric + hyphens)

**"Module not found" error:**
- Scripts use built-in Node.js https module (no npm install needed)
- Ensure running from the skill's directory (where scripts/ lives)

**Rate limiting:**
- Notion API has rate limits (~3 requests/second)
- Scripts handle this automatically with 350ms delays between batches

## Resources

### scripts/

**Core Sync:**
- **md-to-notion.js** - Markdown → Notion sync with full formatting
- **notion-to-md.js** - Notion → Markdown conversion
- **watch-notion.js** - Change detection and monitoring

**Search & Query:**
- **search-notion.js** - Search pages and databases by query
- **query-database.js** - Query databases with filters and sorting
- **update-page-properties.js** - Update database page properties
- **batch-update.js** - Batch update one property across many pages (query or stdin IDs)

**Database Management:**
- **add-to-database.js** - Add markdown files as database pages
- **get-database-schema.js** - Inspect database structure
- **delete-notion-page.js** - Archive pages

**Utilities:**
- **notion-utils.js** - Shared utilities (error handling, property formatting, API requests)

All scripts use only built-in Node.js modules (https, fs) - no external dependencies required.

### references/

- **database-patterns.md** - Common database schemas and property patterns

## [Additional Markdown]

### references/API-REFERENCE.md

# Notion Sync API Reference

Detailed technical reference for all Notion sync scripts and utilities.

## Environment Setup

### Notion Token

All scripts require a Notion integration token. Supported sources (priority order):

1. `--token-file <path>` (supports `~` expansion)
2. `--token-stdin` (pipe token through stdin)
3. `~/.notion-token` (auto-detected if present)
4. `NOTION_API_KEY` env var

```bash
node scripts/search-notion.js "query" --token-file ~/.notion-token
# or

echo "$NOTION_API_KEY" | node scripts/search-notion.js "query" --token-stdin
```

## JSON Output Mode

All scripts accept `--json` to emit machine-readable output and suppress stderr progress logs.

- Success output is JSON
- Errors are JSON objects: `{ "error": "..." }`

## Scripts Reference

### search-notion.js

Search pages and databases by title or content.

**Signature:**
```bash
node scripts/search-notion.js "<query>" [--filter page|database] [--limit 10] [--json]
```

**Options:**
- `query` (required): Search term
- `--filter`: Restrict to `page` or `database`
- `--limit`: Max results (default: 10)

**Returns:** JSON array of matching pages/databases with id, title, url, lastEdited

### query-database.js

Query database contents with advanced filters and sorting.

**Signature:**
```bash
node scripts/query-database.js <database-id> [--filter <json>] [--sort <json>] [--limit 10] [--json]
```

**Filter Patterns:**

| Type | Example |
|------|---------|
| Select equals | `{"property": "Status", "select": {"equals": "Done"}}` |
| Multi-select contains | `{"property": "Tags", "multi_select": {"contains": "AI"}}` |
| Date after | `{"property": "Date", "date": {"after": "2024-01-01"}}` |
| Checkbox | `{"property": "Published", "checkbox": {"equals": true}}` |
| Number | `{"property": "Count", "number": {"greater_than": 100}}` |

**Sort Format:**
```json
[{"property": "Date", "direction": "descending"}]
```

### update-page-properties.js

Update database page properties.

**Signature:**
```bash
node scripts/update-page-properties.js <page-id> <property-name> <value> [--type <type>] [--json]
```

**Property Types:**
- `select`: Single selection (e.g., Status)
- `multi_select`: Multiple tags (comma-separated)
- `checkbox`: Boolean (true/false)
- `number`: Numeric value
- `url`: URL string
- `email`: Email address
- `date`: ISO date (YYYY-MM-DD)
- `rich_text`: Plain text

### batch-update.js

Batch update a property across multiple pages.

**Signatures:**
```bash
# Query + update
node scripts/batch-update.js <database-id> <property-name> <value> --filter '<json>' [--type <type>] [--dry-run] [--limit 100]

# IDs from stdin
echo "page-id-1\npage-id-2" | node scripts/batch-update.js --stdin <property-name> <value> [--type <type>] [--dry-run] [--limit 100]
```

**Options:**
- `--filter <json>`: Notion database query filter (required in query mode)
- `--stdin`: read page IDs (one per line) from stdin instead of querying a database
- `--type <type>`: `select`, `multi_select`, `checkbox`, `number`, `url`, `email`, `date`, `rich_text`
- `--dry-run`: no writes; prints page IDs + current values to stderr and returns preview JSON
- `--limit <n>`: max pages to process (default: 100)

**Behavior:**
- Uses database `data_source_id` when available
- Supports query pagination (`has_more` + `next_cursor`) up to `--limit`
- Adds 300ms delay between updates to reduce 429 rate limits
- Emits progress to stderr and JSON results to stdout (`[{id, url, updated}]`)

### md-to-notion.js

Convert markdown to Notion page.

**Signature:**
```bash
node scripts/md-to-notion.js "<markdown-file>" "<parent-page-id>" "<title>" [--json]
```

**Supported Markdown:**
- Headings: `#`, `##`, `###`
- Bold: `**text**`
- Italic: `*text*`
- Links: `[text](url)`
- Lists: `- item`
- Code: ` ```lang ... ``` `
- Dividers: `---`

**Output:** Notion page URL and ID

**Rate Limiting:** 350ms between batch uploads (100 blocks per batch)

### notion-to-md.js

Convert Notion page to markdown.

**Signature:**
```bash
node scripts/notion-to-md.js <page-id> [output-file] [--json]
```

**Output:** Writes markdown to file or stdout

### watch-notion.js

Monitor page for changes.

**Signature:**
```bash
node scripts/watch-notion.js [--state-file <path>] <page-id> <local-path> [--json]
```

**State File:** Default `memory/notion-watch-state.json` (relative to cwd), overridable with `--state-file` (supports `~` expansion)

**State Schema:**
```json
{
  "pages": {
    "<page-id>": {
      "lastEditedTime": "ISO timestamp",
      "lastChecked": "ISO timestamp",
      "title": "Page Title"
    }
  }
}
```

**Returns:** JSON with `hasChanges`, `localDiffers`, `actions`

### get-database-schema.js

Inspect database structure.

**Signature:**
```bash
node scripts/get-database-schema.js <database-id> [--json]
```

**Returns:** JSON with database properties and their types

### delete-notion-page.js

Archive page (soft delete).

**Signature:**
```bash
node scripts/delete-notion-page.js <page-id> [--json]
```

**Note:** Sets `archived: true`, doesn't permanently delete

## Notion API Utilities

### notion-utils.js

Shared utilities for all scripts.

**Exports:**

#### `notionRequest(path, method, body)`
Makes authenticated API requests to Notion.

**Parameters:**
- `path`: API endpoint (e.g., `/v1/pages`)
- `method`: HTTP method (GET, POST, PATCH, DELETE)
- `body`: Optional request body (object)

**Returns:** Promise resolving to response JSON

**Error Handling:** Throws actionable messages for common failures:
- Missing token: guidance for `--token-file`, `--token-stdin`, and `NOTION_API_KEY`
- 401: authentication/access guidance
- 404: page/database access/id guidance
- Network errors: connectivity guidance

#### `formatPropertyValue(type, value)`
Formats property values for Notion API write operations.

**Supported Types:**
- select, multi_select, checkbox, number, url, email, date, rich_text, title

**Returns:** Notion API property object

#### `normalizeId(id)`
Normalizes a Notion page/block ID to UUID format with hyphens.

**Input Formats:**
- With hyphens: `abc12345-6789-0123-4567-890abcdef012` (passes through)
- Without hyphens: `abc12345678901234567890abcdef012` (adds hyphens)
- Invalid length: returned as-is

**Returns:** UUID string with hyphens

## Rate Limits

Notion API limits:
- ~3 requests/second
- Scripts implement 350ms delays between batches
- Large operations (>100 blocks) auto-batch with delays

## Common Issues

### Authentication Errors

**Error:** `"Could not find page"`

**Solutions:**
1. Verify page/database is shared with your integration
2. Check page ID format (32 chars, no extra characters)
3. Confirm your integration token is valid and available via --token-file, --token-stdin, ~/.notion-token, or NOTION_API_KEY

### Property Update Failures

**Issue:** Property updates don't persist

**Cause:** Database is inline (embedded in a page) rather than standalone

**Solution:** Create standalone database or update properties manually in Notion UI

### Module Not Found

**Error:** `Cannot find module 'https'`

**Solution:** Ensure using Node.js v18+ (built-in modules)

## Page ID Extraction

From Notion URL:
```
https://notion.so/Page-Title-abc123-example-page-id-456def
                            └─────────── Extract this part ──────────┘
```

Both formats work:
- With hyphens: `abc123-example-page-id-456def`
- Without hyphens: `abc123examplepageid456def`

## Integration Permissions

Required Notion integration capabilities:
- ✓ Read content
- ✓ Update content
- ✓ Insert content
- ✓ Read comments (optional)

Share settings:
- Must explicitly share each page/database with the integration
- Child pages inherit parent permissions
- Databases require explicit sharing even if parent is shared


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "robansuini",
  "slug": "notion-sync",
  "displayName": "Notion Sync",
  "latest": {
    "version": "2.5.0",
    "publishedAt": 1771195747071,
    "commit": "https://github.com/openclaw/skills/commit/5d4d1808b8d9a49e9b590c8e5e806d4c353a69e2"
  },
  "history": [
    {
      "version": "2.4.0",
      "publishedAt": 1770980849307,
      "commit": "https://github.com/openclaw/skills/commit/15cc3451d09071666544f8b3ac811f1476ba01f9"
    },
    {
      "version": "2.2.0",
      "publishedAt": 1770938462987,
      "commit": "https://github.com/openclaw/skills/commit/ef96ca081c3134dba3c8a132f1c839925f4ead3f"
    },
    {
      "version": "1.0.6",
      "publishedAt": 1770934851305,
      "commit": "https://github.com/openclaw/skills/commit/dc5328c9fbba56088297122fb22175182782465d"
    },
    {
      "version": "1.0.2",
      "publishedAt": 1770389821908,
      "commit": "https://github.com/openclaw/skills/commit/204b236e10d1231d8c7fd40d508d41c76339ad68"
    }
  ]
}
```

### scripts/add-to-database.js

```javascript
#!/usr/bin/env node
/**
 * Add a markdown file as a page in a Notion database
 *
 * Usage: add-to-database.js <database-id> <page-title> <markdown-file-path>
 */

const fs = require('fs');
const {
  checkApiKey,
  notionRequest,
  parseMarkdownToBlocks,
  appendBlocksBatched,
  stripTokenArg,
  hasJsonFlag,
  log,
} = require('./notion-utils.js');

checkApiKey();

async function main() {
  const args = stripTokenArg(process.argv.slice(2));

  if (args.length < 3 || args[0] === '--help') {
    console.log('Usage: add-to-database.js <database-id> <page-title> <markdown-file-path> [--json]');
    console.log('');
    console.log('Example:');
    console.log('  add-to-database.js <db-id> "Research Report" research.md --json');
    process.exit(args[0] === '--help' ? 0 : 1);
  }

  const [dbId, title, mdPath] = args;

  if (!fs.existsSync(mdPath)) {
    const message = `File not found: ${mdPath}`;
    if (hasJsonFlag()) console.log(JSON.stringify({ error: message }, null, 2));
    else log(`Error: ${message}`);
    process.exit(1);
  }

  try {
    log('Adding page to database...');
    log(`  Database: ${dbId}`);
    log(`  Title: ${title}`);
    log(`  Source: ${mdPath}`);

    const page = await notionRequest('/v1/pages', 'POST', {
      parent: { type: 'database_id', database_id: dbId },
      properties: {
        'Name': { title: [{ text: { content: title } }] }
      }
    });

    const markdown = fs.readFileSync(mdPath, 'utf8');
    const blocks = parseMarkdownToBlocks(markdown);
    log(`Parsed ${blocks.length} blocks from markdown`);

    await appendBlocksBatched(page.id, blocks);

    const result = {
      id: page.id,
      url: `https://notion.so/${page.id.replace(/-/g, '')}`,
      title,
      blockCount: blocks.length,
    };

    if (hasJsonFlag()) {
      console.log(JSON.stringify(result, null, 2));
    } else {
      console.log(`✓ Page created: ${page.id}`);
      console.log(`  URL: ${result.url}`);
      console.log('\n✅ Successfully added to database!');
      console.log(`📄 URL: ${result.url}`);
      console.log('\n💡 Add additional properties (Type, Tags, Status) manually in Notion');
    }
  } catch (error) {
    if (hasJsonFlag()) {
      console.log(JSON.stringify({ error: error.message }, null, 2));
    } else {
      log(`Error: ${error.message}`);
    }
    process.exit(1);
  }
}

main();
```

### scripts/batch-update.js

```javascript
#!/usr/bin/env node
/**
 * Batch update Notion database page properties
 *
 * Modes:
 * 1) Query + Update:
 *    batch-update.js <database-id> <property-name> <value> --filter '<json>' [--type select] [--dry-run] [--limit 100]
 *
 * 2) Stdin page IDs:
 *    echo "page-id-1\npage-id-2" | batch-update.js --stdin <property-name> <value> [--type select] [--dry-run]
 */

const {
  checkApiKey,
  notionRequest,
  formatPropertyValue,
  extractPropertyValue,
  stripTokenArg,
  hasJsonFlag,
  log,
} = require('./notion-utils.js');

const DEFAULT_LIMIT = 100;
const UPDATE_DELAY_MS = 300;

function sleep(ms) {
  return new Promise(resolve => setTimeout(resolve, ms));
}

function parseBatchUpdateArgs(args) {
  const options = {
    stdinMode: false,
    dryRun: false,
    propertyType: 'select',
    limit: DEFAULT_LIMIT,
    filter: null,
  };

  const positional = [];

  for (let i = 0; i < args.length; i++) {
    const arg = args[i];

    if (arg === '--stdin') {
      options.stdinMode = true;
      continue;
    }

    if (arg === '--dry-run') {
      options.dryRun = true;
      continue;
    }

    if (arg === '--type' && args[i + 1]) {
      options.propertyType = args[++i];
      continue;
    }

    if (arg === '--limit' && args[i + 1]) {
      options.limit = parseInt(args[++i], 10);
      continue;
    }

    if (arg === '--filter' && args[i + 1]) {
      try {
        options.filter = JSON.parse(args[++i]);
      } catch (err) {
        throw new Error(`Invalid JSON for --filter: ${err.message}`);
      }
      continue;
    }

    positional.push(arg);
  }

  if (!Number.isInteger(options.limit) || options.limit <= 0) {
    throw new Error('--limit must be a positive integer');
  }

  if (options.stdinMode) {
    return {
      ...options,
      propertyName: positional[0],
      value: positional[1],
    };
  }

  return {
    ...options,
    databaseId: positional[0],
    propertyName: positional[1],
    value: positional[2],
  };
}

async function queryMatchingPages(databaseId, filter, limit) {
  log(`Fetching database info: ${databaseId}`);
  const dbInfo = await notionRequest(`/v1/databases/${databaseId}`, 'GET');

  const dataSourceId = dbInfo.data_sources && dbInfo.data_sources.length > 0
    ? dbInfo.data_sources[0].id
    : databaseId;

  log(`Querying data source: ${dataSourceId}`);

  let results = [];
  let cursor = null;

  do {
    const remaining = limit - results.length;
    const payload = {
      page_size: Math.min(100, remaining),
    };

    if (filter) payload.filter = filter;
    if (cursor) payload.start_cursor = cursor;

    const response = await notionRequest(`/v1/data_sources/${dataSourceId}/query`, 'POST', payload);
    results = results.concat(response.results || []);

    if (results.length >= limit) break;
    cursor = response.has_more ? response.next_cursor : null;
  } while (cursor);

  return results.slice(0, limit);
}

function readStdinIds() {
  const input = require('fs').readFileSync(0, 'utf8');
  return input
    .split(/\r?\n/)
    .map(line => line.trim())
    .filter(Boolean);
}

async function updatePage(pageId, propertyName, value, propertyType) {
  const properties = {
    [propertyName]: formatPropertyValue(propertyType, value),
  };

  const result = await notionRequest(`/v1/pages/${pageId}`, 'PATCH', { properties });
  return {
    id: result.id,
    url: result.url,
    updated: result.last_edited_time,
  };
}

async function runBatchUpdate(parsed) {
  let pages = [];

  if (parsed.stdinMode) {
    const pageIds = readStdinIds().slice(0, parsed.limit);
    pages = await Promise.all(pageIds.map(async (id) => {
      const page = await notionRequest(`/v1/pages/${id}`, 'GET');
      return page;
    }));
  } else {
    pages = await queryMatchingPages(parsed.databaseId, parsed.filter, parsed.limit);
  }

  const total = pages.length;
  const results = [];

  for (let i = 0; i < total; i++) {
    const page = pages[i];
    const currentValue = page.properties && page.properties[parsed.propertyName]
      ? extractPropertyValue(page.properties[parsed.propertyName])
      : null;

    if (parsed.dryRun) {
      log(`Would update page ${i + 1}/${total}: ${page.id} (current: ${JSON.stringify(currentValue)})`);
      results.push({ id: page.id, url: page.url, updated: false });
      continue;
    }

    log(`Updating page ${i + 1}/${total}...`);
    const updated = await updatePage(page.id, parsed.propertyName, parsed.value, parsed.propertyType);
    results.push(updated);

    if (i < total - 1) {
      await sleep(UPDATE_DELAY_MS);
    }
  }

  if (parsed.dryRun) {
    log(`✓ Dry run: would update ${total} pages`);
  } else {
    log(`✓ Updated ${total} pages`);
  }

  return results;
}

function printHelp() {
  console.log('Usage:');
  console.log('  batch-update.js <database-id> <property-name> <value> --filter <json> [--type <type>] [--dry-run] [--limit 100] [--json]');
  console.log('  batch-update.js --stdin <property-name> <value> [--type <type>] [--dry-run] [--limit 100] [--json]');
  console.log('');
  console.log('Supported types: select, multi_select, checkbox, number, url, email, date, rich_text');
}

async function main() {
  const args = stripTokenArg(process.argv.slice(2));

  if (args.length === 0 || args.includes('--help')) {
    printHelp();
    process.exit(0);
  }

  let parsed;
  try {
    parsed = parseBatchUpdateArgs(args);
  } catch (error) {
    if (hasJsonFlag()) {
      console.log(JSON.stringify({ error: error.message }, null, 2));
    } else {
      log(`Error: ${error.message}`);
    }
    process.exit(1);
  }

  if (parsed.stdinMode) {
    if (!parsed.propertyName || parsed.value === undefined) {
      printHelp();
      process.exit(1);
    }
  } else if (!parsed.databaseId || !parsed.propertyName || parsed.value === undefined) {
    printHelp();
    process.exit(1);
  }

  try {
    const results = await runBatchUpdate(parsed);
    console.log(JSON.stringify(results, null, 2));
  } catch (error) {
    if (hasJsonFlag()) {
      console.log(JSON.stringify({ error: error.message }, null, 2));
    } else {
      log(`Error: ${error.message}`);
    }
    process.exit(1);
  }
}

if (require.main === module) {
  checkApiKey();
  main();
} else {
  module.exports = {
    parseBatchUpdateArgs,
    runBatchUpdate,
    queryMatchingPages,
    DEFAULT_LIMIT,
  };
}
```

### scripts/delete-notion-page.js

```javascript
#!/usr/bin/env node
/**
 * Archive (soft-delete) a Notion page
 *
 * Usage: delete-notion-page.js <page-id>
 */

const { checkApiKey, notionRequest, stripTokenArg, hasJsonFlag, log } = require('./notion-utils.js');

checkApiKey();

async function main() {
  const args = stripTokenArg(process.argv.slice(2));
  const pageId = args[0];

  if (!pageId || pageId === '--help') {
    console.log('Usage: delete-notion-page.js <page-id> [--json]');
    console.log('');
    console.log('Note: This archives the page (sets archived: true), not permanent deletion.');
    process.exit(pageId === '--help' ? 0 : 1);
  }

  try {
    log(`Archiving page: ${pageId}`);
    const result = await notionRequest(`/v1/pages/${pageId}`, 'PATCH', { archived: true });

    const output = {
      id: result.id,
      archived: result.archived,
      url: result.url,
    };

    if (hasJsonFlag()) {
      console.log(JSON.stringify(output, null, 2));
    } else {
      console.log('✓ Page archived successfully');
      console.log(`  Page ID: ${result.id}`);
      console.log(`  Archived: ${result.archived}`);
    }
  } catch (error) {
    if (hasJsonFlag()) {
      console.log(JSON.stringify({ error: error.message }, null, 2));
    } else {
      log(`Error: ${error.message}`);
    }
    process.exit(1);
  }
}

main();
```

### scripts/get-database-schema.js

```javascript
#!/usr/bin/env node
/**
 * Inspect a Notion database schema (properties and types)
 *
 * Usage: get-database-schema.js <database-id>
 */

const { checkApiKey, notionRequest, stripTokenArg, hasJsonFlag } = require('./notion-utils.js');

checkApiKey();

async function main() {
  const args = stripTokenArg(process.argv.slice(2));
  const dbId = args[0];

  if (!dbId || dbId === '--help') {
    console.log('Usage: get-database-schema.js <database-id> [--json]');
    process.exit(dbId === '--help' ? 0 : 1);
  }

  try {
    const db = await notionRequest(`/v1/databases/${dbId}`, 'GET');
    console.log(JSON.stringify(db, null, 2));
  } catch (error) {
    if (hasJsonFlag()) {
      console.log(JSON.stringify({ error: error.message }, null, 2));
    } else {
      console.error('Error:', error.message);
    }
    process.exit(1);
  }
}

main();
```

### scripts/md-to-notion.js

```javascript
#!/usr/bin/env node
/**
 * Markdown to Notion page converter
 * Parses markdown and creates a Notion page with formatted blocks
 *
 * Usage: md-to-notion.js <markdown-file> <parent-page-id> <page-title>
 */

const fs = require('fs');
const {
  checkApiKey,
  notionRequest,
  parseMarkdownToBlocks,
  appendBlocksBatched,
  stripTokenArg,
  hasJsonFlag,
  log,
} = require('./notion-utils.js');

checkApiKey();

async function main() {
  const args = stripTokenArg(process.argv.slice(2));

  if (args.length < 3 || args[0] === '--help') {
    console.log('Usage: md-to-notion.js <markdown-file> <parent-page-id> <page-title> [--json]');
    console.log('');
    console.log('Example:');
    console.log('  md-to-notion.js draft.md "abc123..." "Newsletter Draft" --json');
    process.exit(args[0] === '--help' ? 0 : 1);
  }

  const [mdFile, parentId, pageTitle] = args;

  if (!fs.existsSync(mdFile)) {
    const message = `File not found: ${mdFile}`;
    if (hasJsonFlag()) console.log(JSON.stringify({ error: message }, null, 2));
    else log(`Error: ${message}`);
    process.exit(1);
  }

  try {
    const markdown = fs.readFileSync(mdFile, 'utf8');
    const blocks = parseMarkdownToBlocks(markdown, { richText: 'markdown' });

    log(`Parsed ${blocks.length} blocks from markdown`);

    const page = await notionRequest('/v1/pages', 'POST', {
      parent: { page_id: parentId },
      properties: {
        title: { title: [{ text: { content: pageTitle } }] }
      },
      children: blocks.slice(0, 100)
    });
    log(`✓ Created page: ${page.url}`);

    if (blocks.length > 100) {
      await appendBlocksBatched(page.id, blocks.slice(100));
      log(`✓ Appended ${blocks.length - 100} remaining blocks`);
    }

    const result = {
      url: page.url,
      pageId: page.id,
      title: pageTitle,
      blockCount: blocks.length,
    };

    if (hasJsonFlag()) {
      console.log(JSON.stringify(result, null, 2));
    } else {
      console.log('\n✅ Successfully created Notion page!');
      console.log(`📄 URL: ${page.url}`);
      console.log(`🆔 Page ID: ${page.id}`);
    }
  } catch (error) {
    if (hasJsonFlag()) {
      console.log(JSON.stringify({ error: error.message }, null, 2));
    } else {
      log(`Error: ${error.message}`);
    }
    process.exit(1);
  }
}

main();
```

### scripts/notion-to-md.js

```javascript
#!/usr/bin/env node
/**
 * Notion page to Markdown converter
 * Fetches a Notion page and converts blocks to markdown
 *
 * Usage: notion-to-md.js <page-id> [output-file]
 */

const {
  checkApiKey,
  notionRequest,
  normalizeId,
  getAllBlocks,
  blocksToMarkdown,
  stripTokenArg,
  hasJsonFlag,
  log,
} = require('./notion-utils.js');

/**
 * Fetch page metadata
 */
async function getPage(pageId) {
  const id = normalizeId(pageId);
  return notionRequest(`/v1/pages/${encodeURIComponent(id)}`, 'GET');
}

async function main() {
  const args = stripTokenArg(process.argv.slice(2));

  if (args.length < 1 || args[0] === '--help') {
    console.log('Usage: notion-to-md.js <page-id> [output-file] [--json]');
    console.log('');
    console.log('Example:');
    console.log('  notion-to-md.js "abc123..." newsletter.md --json');
    process.exit(args[0] === '--help' ? 0 : 1);
  }

  const pageId = normalizeId(args[0]);
  const outputFile = args[1] || null;

  try {
    const page = await getPage(pageId);
    const title = page.properties?.title?.title?.[0]?.plain_text || 'Untitled';

    const blocks = await getAllBlocks(pageId);
    const markdown = blocksToMarkdown(blocks);

    if (outputFile) {
      const fs = require('fs');
      fs.writeFileSync(outputFile, `# ${title}\n\n${markdown}`, 'utf8');
      if (!hasJsonFlag()) {
        log(`✓ Saved to ${outputFile}`);
      }
    } else if (!hasJsonFlag()) {
      console.log(markdown);
    }

    const result = {
      markdown,
      pageId,
      title,
      lastEditedTime: page.last_edited_time,
      blockCount: blocks.length,
    };

    if (hasJsonFlag()) {
      console.log(JSON.stringify({ markdown, pageId }, null, 2));
    }

    return result;
  } catch (error) {
    if (hasJsonFlag()) {
      console.log(JSON.stringify({ error: error.message }, null, 2));
    } else {
      log(`Error: ${error.message}`);
    }
    process.exit(1);
  }
}

if (require.main === module) {
  checkApiKey();
  main();
} else {
  // Re-export utilities for backwards compatibility (v1.0.x)
  // Prefer importing from notion-utils.js directly for new code
  module.exports = { getPage, main, getAllBlocks, blocksToMarkdown, normalizeId };
}
```

### scripts/notion-utils.js

```javascript
/**
 * Shared utilities for Notion API scripts
 * Common functions for HTTP requests, error handling, and data extraction
 */

const https = require('https');
const fs = require('fs');
const os = require('os');
const path = require('path');

const NOTION_VERSION = '2025-09-03';

// Cached token (resolved once per process)
let _cachedToken = undefined;

/**
 * Resolve the Notion API token from multiple sources (in priority order):
 *
 * 1. --token-file <path>    Read from a file (recommended for automation)
 * 2. --token-stdin           Read from stdin (recommended for pipes)
 * 3. ~/.notion-token         Auto-detected default token file
 * 4. NOTION_API_KEY env var  Environment variable fallback
 *
 * Credentials are never accepted as bare command-line arguments to avoid
 * exposure in process listings and shell history.
 */
function resolveToken() {
  if (_cachedToken !== undefined) return _cachedToken;

  const args = process.argv;

  for (let i = 2; i < args.length; i++) {
    // --token-file <path>
    if (args[i] === '--token-file' && args[i + 1]) {
      try {
        const tokenPath = expandHomePath(args[i + 1]);
        _cachedToken = fs.readFileSync(tokenPath, 'utf8').trim();
        return _cachedToken;
      } catch (err) {
        console.error(`Error reading token file "${args[i + 1]}": ${err.message}`);
        process.exit(1);
      }
    }
    // --token-stdin
    if (args[i] === '--token-stdin') {
      try {
        _cachedToken = fs.readFileSync(0, 'utf8').trim(); // fd 0 = stdin
        return _cachedToken;
      } catch (err) {
        console.error(`Error reading token from stdin: ${err.message}`);
        process.exit(1);
      }
    }
  }

  // Auto-check default token file
  const defaultTokenPath = path.join(os.homedir(), '.notion-token');
  if (fs.existsSync(defaultTokenPath)) {
    try {
      _cachedToken = fs.readFileSync(defaultTokenPath, 'utf8').trim();
      return _cachedToken;
    } catch (err) {
      console.error(`Error reading default token file "${defaultTokenPath}": ${err.message}`);
      process.exit(1);
    }
  }

  // Env var fallback
  if (process.env.NOTION_API_KEY) {
    _cachedToken = process.env.NOTION_API_KEY;
    return _cachedToken;
  }

  _cachedToken = null;
  return null;
}

/**
 * Expand a path that starts with ~ to the user's home directory
 */
function expandHomePath(inputPath) {
  if (!inputPath) return inputPath;
  if (inputPath === '~') return os.homedir();
  if (inputPath.startsWith('~/')) return path.join(os.homedir(), inputPath.slice(2));
  return inputPath;
}

/**
 * Normalize network-level request errors into user-friendly guidance
 */
function wrapNetworkError(err) {
  const networkCodes = new Set(['ENOTFOUND', 'ECONNREFUSED', 'ETIMEDOUT', 'ECONNRESET', 'EAI_AGAIN']);
  if (networkCodes.has(err.code)) {
    return new Error('Could not reach Notion API. Check your internet connection.');
  }
  return new Error(`Could not reach Notion API. ${err.message}`);
}

/**
 * Get the Notion API key (resolves from all supported sources)
 */
function getApiKey() {
  return resolveToken();
}

/**
 * Check if a Notion API token was provided, exit with helpful message if not
 */
function checkApiKey() {
  if (!getApiKey()) {
    const message = 'No Notion API token found. Provide one via: --token-file <path>, --token-stdin (pipe), or NOTION_API_KEY env var.';
    if (hasJsonFlag()) {
      console.log(JSON.stringify({ error: message }, null, 2));
    } else {
      console.error('Error: No Notion API token provided');
      console.error('');
      console.error(message);
      console.error('');
      console.error('Usage (pick one):');
      console.error('  node scripts/<script>.js --token-file ~/.notion-token [args]');
      console.error('  echo "$NOTION_API_KEY" | node scripts/<script>.js --token-stdin [args]');
      console.error('  NOTION_API_KEY=ntn_... node scripts/<script>.js [args]');
      console.error('');
      console.error('Default: if ~/.notion-token exists, it is used automatically.');
      console.error('');
      console.error('Credentials are never passed as bare CLI arguments (security best practice).');
      console.error('Create an integration at https://www.notion.so/my-integrations');
    }
    process.exit(1);
  }
}

/**
 * Strip token-related flags from an args array so scripts don't parse them as their own args
 */
function hasJsonFlag() {
  return process.argv.includes('--json');
}

function log(msg) {
  if (!hasJsonFlag()) console.error(msg);
}

function stripTokenArg(args) {
  const result = [];
  for (let i = 0; i < args.length; i++) {
    if (args[i] === '--token-file' && i + 1 < args.length) {
      i++; // skip value
    } else if (args[i] === '--token-stdin') {
      // skip flag only (no value)
    } else if (args[i] === '--json') {
      // skip flag only (no value)
    } else {
      result.push(args[i]);
    }
  }
  return result;
}

/**
 * Make a Notion API request with proper error handling
 */
function notionRequest(path, method, data = null) {
  const apiKey = getApiKey();
  if (!apiKey) {
    return Promise.reject(new Error('No Notion API token found. Provide one via: --token-file <path>, --token-stdin (pipe), or NOTION_API_KEY env var.'));
  }

  return new Promise((resolve, reject) => {
    const requestData = data ? JSON.stringify(data) : null;

    const options = {
      hostname: 'api.notion.com',
      port: 443,
      path: path,
      method: method,
      headers: {
        'Authorization': `Bearer ${apiKey}`,
        'Notion-Version': NOTION_VERSION,
        'Content-Type': 'application/json'
      }
    };

    if (requestData) {
      options.headers['Content-Length'] = Buffer.byteLength(requestData);
    }

    const req = https.request(options, (res) => {
      let body = '';
      res.on('data', (chunk) => body += chunk);
      res.on('end', () => {
        if (res.statusCode >= 200 && res.statusCode < 300) {
          try {
            resolve(JSON.parse(body));
          } catch (e) {
            resolve(body);
          }
        } else {
          reject(createDetailedError(res.statusCode, body));
        }
      });
    });

    req.on('error', (err) => {
      reject(wrapNetworkError(err));
    });
    if (requestData) {
      req.write(requestData);
    }
    req.end();
  });
}

/**
 * Create detailed error message based on status code and response
 */
function createDetailedError(statusCode, body) {
  let error;
  try {
    error = JSON.parse(body);
  } catch (e) {
    return new Error(`API error (${statusCode}): ${body}`);
  }

  const errorCode = error.code;
  const errorMessage = error.message;

  switch (statusCode) {
    case 400:
      if (errorCode === 'validation_error') {
        return new Error(`Validation error: ${errorMessage}. Check your input data.`);
      }
      return new Error(`Bad request: ${errorMessage}`);

    case 401:
      return new Error('Authentication failed. Check that your token is valid and has access to this resource.');

    case 404:
      if (errorCode === 'object_not_found') {
        return new Error('Page/database not found. Verify the ID and that your integration has access.');
      }
      return new Error(`Not found: ${errorMessage}`);

    case 429:
      return new Error('Rate limit exceeded. Wait a moment and try again.');

    case 500:
    case 503:
      return new Error(`Notion server error (${statusCode}). Try again later.`);

    default:
      return new Error(`API error (${statusCode}): ${errorMessage || body}`);
  }
}

// --- ID Utilities ---

/**
 * Normalize a Notion page/block ID to UUID format with hyphens
 */
function normalizeId(id) {
  const clean = id.replace(/-/g, '');
  if (clean.length === 32) {
    return `${clean.slice(0, 8)}-${clean.slice(8, 12)}-${clean.slice(12, 16)}-${clean.slice(16, 20)}-${clean.slice(20)}`;
  }
  return id;
}

// --- Property Utilities ---

/**
 * Extract title from a page or database object
 */
function extractTitle(item) {
  if (item.object === 'page') {
    const titleProp = Object.values(item.properties || {}).find(p => p.type === 'title');
    if (titleProp && titleProp.title && titleProp.title.length > 0) {
      return titleProp.title.map(t => t.plain_text).join('');
    }
  } else if (item.object === 'database' || item.object === 'data_source') {
    if (item.title && item.title.length > 0) {
      return item.title.map(t => t.plain_text).join('');
    }
  }
  return '(Untitled)';
}

/**
 * Extract value from a property based on its type
 */
function extractPropertyValue(property) {
  switch (property.type) {
    case 'title':
      return property.title.map(t => t.plain_text).join('');
    case 'rich_text':
      return property.rich_text.map(t => t.plain_text).join('');
    case 'number':
      return property.number;
    case 'select':
      return property.select?.name || null;
    case 'multi_select':
      return property.multi_select.map(s => s.name);
    case 'date':
      return property.date ? { start: property.date.start, end: property.date.end } : null;
    case 'checkbox':
      return property.checkbox;
    case 'url':
      return property.url;
    case 'email':
      return property.email;
    case 'phone_number':
      return property.phone_number;
    case 'relation':
      return property.relation.map(r => r.id);
    case 'created_time':
      return property.created_time;
    case 'last_edited_time':
      return property.last_edited_time;
    default:
      return property[property.type];
  }
}

/**
 * Format property value for Notion API write operations
 */
function formatPropertyValue(propertyType, value) {
  switch (propertyType) {
    case 'select':
      return { select: { name: value } };

    case 'multi_select': {
      const tags = Array.isArray(value) ? value : value.split(',').map(t => t.trim());
      return { multi_select: tags.map(name => ({ name })) };
    }

    case 'checkbox': {
      const boolValue = typeof value === 'boolean' ? value :
        (String(value).toLowerCase() === 'true' || value === '1');
      return { checkbox: boolValue };
    }

    case 'number':
      return { number: typeof value === 'number' ? value : parseFloat(value) };

    case 'url':
      return { url: value };

    case 'email':
      return { email: value };

    case 'date': {
      if (typeof value === 'string') {
        const dates = value.split(',').map(d => d.trim());
        return { date: { start: dates[0], end: dates[1] || null } };
      }
      return { date: value };
    }

    case 'rich_text':
      return { rich_text: [{ type: 'text', text: { content: value } }] };

    case 'title':
      return { title: [{ type: 'text', text: { content: value } }] };

    default:
      throw new Error(`Unsupported property type: ${propertyType}. Supported: select, multi_select, checkbox, number, url, email, date, rich_text, title`);
  }
}

// --- Rich Text Utilities ---

/**
 * Parse plain text into Notion rich_text array, handling the 2000-char limit
 */
function parseRichText(text) {
  const maxLength = 2000;
  const richText = [];

  for (let i = 0; i < text.length; i += maxLength) {
    richText.push({
      type: 'text',
      text: { content: text.substring(i, i + maxLength) }
    });
  }

  return richText.length > 0 ? richText : [{ type: 'text', text: { content: '' } }];
}

/**
 * Parse markdown-formatted text into Notion rich_text with annotations
 */
function parseMarkdownRichText(text) {
  const richText = [];
  const parts = text.split(/(\*\*.*?\*\*|\*.*?\*|\[.*?\]\(.*?\))/);

  for (const part of parts) {
    if (!part) continue;

    if (part.startsWith('**') && part.endsWith('**')) {
      richText.push({
        type: 'text',
        text: { content: part.slice(2, -2) },
        annotations: { bold: true }
      });
    } else if (part.startsWith('*') && part.endsWith('*') && !part.startsWith('**')) {
      richText.push({
        type: 'text',
        text: { content: part.slice(1, -1) },
        annotations: { italic: true }
      });
    } else {
      const linkMatch = part.match(/\[(.*?)\]\((.*?)\)/);
      if (linkMatch) {
        richText.push({
          type: 'text',
          text: { content: linkMatch[1], link: { url: linkMatch[2] } }
        });
      } else {
        richText.push({
          type: 'text',
          text: { content: part }
        });
      }
    }
  }

  return richText.length > 0 ? richText : [{ type: 'text', text: { content: text } }];
}

// --- Markdown Parsing ---

/**
 * Parse markdown string into Notion block array
 * @param {string} markdown - Markdown content
 * @param {object} options - { richText: 'plain' | 'markdown' }
 */
function parseMarkdownToBlocks(markdown, options = {}) {
  const useMarkdownRichText = options.richText === 'markdown';
  const toRichText = useMarkdownRichText ? parseMarkdownRichText : parseRichText;

  const lines = markdown.split('\n');
  const blocks = [];
  let currentParagraph = [];
  let inCodeBlock = false;
  let codeLanguage = '';
  let codeContent = [];

  const flushParagraph = () => {
    if (currentParagraph.length > 0) {
      const text = currentParagraph.join('\n').trim();
      if (text) {
        blocks.push({
          type: 'paragraph',
          paragraph: { rich_text: toRichText(text) }
        });
      }
      currentParagraph = [];
    }
  };

  for (const line of lines) {
    // Code blocks
    if (line.startsWith('```')) {
      if (!inCodeBlock) {
        flushParagraph();
        inCodeBlock = true;
        codeLanguage = line.slice(3).trim() || 'plain text';
        codeContent = [];
      } else {
        blocks.push({
          type: 'code',
          code: {
            language: codeLanguage,
            rich_text: [{ type: 'text', text: { content: codeContent.join('\n') } }]
          }
        });
        inCodeBlock = false;
        codeLanguage = '';
        codeContent = [];
      }
      continue;
    }

    if (inCodeBlock) {
      codeContent.push(line);
      continue;
    }

    // Headings (check ### before ## before #)
    const headingMatch = line.match(/^(#{1,3})\s+(.*)/);
    if (headingMatch) {
      flushParagraph();
      const level = headingMatch[1].length;
      const text = headingMatch[2].trim();
      const type = `heading_${level}`;
      blocks.push({ type, [type]: { rich_text: toRichText(text) } });
      continue;
    }

    // Horizontal rules
    if (/^---+$/.test(line)) {
      flushParagraph();
      blocks.push({ type: 'divider', divider: {} });
      continue;
    }

    // Bullet lists
    if (/^[-*]\s+/.test(line)) {
      flushParagraph();
      const text = line.replace(/^[-*]\s+/, '').trim();
      blocks.push({
        type: 'bulleted_list_item',
        bulleted_list_item: { rich_text: toRichText(text) }
      });
      continue;
    }

    // Empty lines
    if (line.trim() === '') {
      flushParagraph();
      continue;
    }

    currentParagraph.push(line);
  }

  flushParagraph();
  return blocks;
}

// --- Block to Markdown ---

/**
 * Extract plain text from rich_text array
 */
function richTextToPlain(richText) {
  if (!richText || richText.length === 0) return '';
  return richText.map(rt => rt.plain_text || '').join('');
}

/**
 * Extract markdown-formatted text from rich_text array
 */
function richTextToMarkdown(richText) {
  if (!richText || richText.length === 0) return '';

  return richText.map(rt => {
    let text = rt.plain_text || '';
    const ann = rt.annotations || {};

    if (ann.code) text = `\`${text}\``;
    if (ann.bold) text = `**${text}**`;
    if (ann.italic) text = `*${text}*`;
    if (ann.strikethrough) text = `~~${text}~~`;

    if (rt.href) {
      text = `[${text}](${rt.href})`;
    } else if (rt.text && rt.text.link) {
      text = `[${text}](${rt.text.link.url})`;
    }

    return text;
  }).join('');
}

/**
 * Convert Notion blocks to markdown string
 */
function blocksToMarkdown(blocks) {
  const lines = [];

  for (const block of blocks) {
    const type = block.type;
    const content = block[type];

    switch (type) {
      case 'heading_1':
        lines.push(`# ${richTextToMarkdown(content.rich_text)}`, '');
        break;
      case 'heading_2':
        lines.push(`## ${richTextToMarkdown(content.rich_text)}`, '');
        break;
      case 'heading_3':
        lines.push(`### ${richTextToMarkdown(content.rich_text)}`, '');
        break;
      case 'paragraph': {
        const text = richTextToMarkdown(content.rich_text);
        if (text.trim()) lines.push(text, '');
        break;
      }
      case 'bulleted_list_item':
        lines.push(`- ${richTextToMarkdown(content.rich_text)}`);
        break;
      case 'numbered_list_item':
        lines.push(`1. ${richTextToMarkdown(content.rich_text)}`);
        break;
      case 'code': {
        const code = richTextToPlain(content.rich_text);
        const lang = content.language || 'plain text';
        lines.push(`\`\`\`${lang}`, code, '```', '');
        break;
      }
      case 'divider':
        lines.push('---', '');
        break;
      case 'quote':
        lines.push(`> ${richTextToMarkdown(content.rich_text)}`, '');
        break;
      case 'callout': {
        const emoji = content.icon?.emoji || '📌';
        lines.push(`${emoji} ${richTextToMarkdown(content.rich_text)}`, '');
        break;
      }
      default:
        break;
    }
  }

  return lines.join('\n');
}

// --- Notion Page Helpers ---

/**
 * Fetch all blocks from a page/block, handling pagination
 */
async function getAllBlocks(blockId) {
  const normalizedId = normalizeId(blockId);
  let allBlocks = [];
  let cursor = null;

  do {
    const encodedId = encodeURIComponent(normalizedId);
    const path = `/v1/blocks/${encodedId}/children${cursor ? `?start_cursor=${encodeURIComponent(cursor)}` : ''}`;
    const response = await notionRequest(path, 'GET');
    allBlocks = allBlocks.concat(response.results);
    cursor = response.has_more ? response.next_cursor : null;
  } while (cursor);

  return allBlocks;
}

/**
 * Append blocks to a page in batches with rate limiting
 */
async function appendBlocksBatched(pageId, blocks, batchSize = 100, delayMs = 350) {
  for (let i = 0; i < blocks.length; i += batchSize) {
    const batch = blocks.slice(i, i + batchSize);
    await notionRequest(`/v1/blocks/${pageId}/children`, 'PATCH', { children: batch });

    if (i + batchSize < blocks.length) {
      await new Promise(resolve => setTimeout(resolve, delayMs));
    }
  }
}

module.exports = {
  // Config
  NOTION_VERSION,
  getApiKey,
  resolveToken,
  checkApiKey,
  stripTokenArg,
  hasJsonFlag,
  log,
  expandHomePath,
  wrapNetworkError,

  // HTTP
  notionRequest,
  createDetailedError,

  // IDs
  normalizeId,

  // Properties
  extractTitle,
  extractPropertyValue,
  formatPropertyValue,

  // Rich text
  parseRichText,
  parseMarkdownRichText,
  richTextToPlain,
  richTextToMarkdown,

  // Markdown conversion
  parseMarkdownToBlocks,
  blocksToMarkdown,

  // Page helpers
  getAllBlocks,
  appendBlocksBatched,

  // Testing
  _resetTokenCache: () => { _cachedToken = undefined; },
};
```

### scripts/query-database.js

```javascript
#!/usr/bin/env node
/**
 * Query Notion database with filters and sorting
 *
 * Usage: query-database.js <database-id> [--filter <json>] [--sort <json>] [--limit 10]
 */

const {
  checkApiKey,
  notionRequest,
  extractPropertyValue,
  stripTokenArg,
  hasJsonFlag,
  log,
} = require('./notion-utils.js');

checkApiKey();

async function queryDatabase(databaseId, filter = null, sorts = null, pageSize = 10) {
  log(`Fetching database info: ${databaseId}`);
  const dbInfo = await notionRequest(`/v1/databases/${databaseId}`, 'GET');

  // Use data_source_id if available (Notion API 2025-09-03)
  const dataSourceId = dbInfo.data_sources && dbInfo.data_sources.length > 0
    ? dbInfo.data_sources[0].id
    : databaseId;

  log(`Querying data source: ${dataSourceId}`);

  const payload = { page_size: pageSize };
  if (filter) {
    payload.filter = filter;
    log(`Filter: ${JSON.stringify(filter, null, 2)}`);
  }
  if (sorts) {
    payload.sorts = sorts;
    log(`Sort: ${JSON.stringify(sorts, null, 2)}`);
  }

  const result = await notionRequest(`/v1/data_sources/${dataSourceId}/query`, 'POST', payload);

  return result.results.map(page => {
    const properties = {};
    for (const [key, value] of Object.entries(page.properties)) {
      properties[key] = extractPropertyValue(value);
    }
    return {
      id: page.id,
      url: page.url,
      lastEdited: page.last_edited_time,
      properties
    };
  });
}

async function main() {
  const args = stripTokenArg(process.argv.slice(2));

  if (args.length === 0 || args[0] === '--help') {
    console.log('Usage: query-database.js <database-id> [options]');
    console.log('');
    console.log('Options:');
    console.log('  --filter <json>  Filter expression (JSON)');
    console.log('  --sort <json>    Sort expression (JSON)');
    console.log('  --limit <num>    Maximum results (default: 10)');
    console.log('  --json           Output JSON only (suppress stderr logs)');
    console.log('');
    console.log('Examples:');
    console.log('  query-database.js <db-id>');
    console.log('  query-database.js <db-id> --filter \'{"property":"Status","select":{"equals":"Complete"}}\'');
    console.log('  query-database.js <db-id> --sort \'[{"property":"Date","direction":"descending"}]\'');
    process.exit(0);
  }

  const databaseId = args[0];
  let filter = null;
  let sorts = null;
  let limit = 10;

  for (let i = 1; i < args.length; i++) {
    if (args[i] === '--filter' && args[i + 1]) { filter = JSON.parse(args[++i]); }
    else if (args[i] === '--sort' && args[i + 1]) { sorts = JSON.parse(args[++i]); }
    else if (args[i] === '--limit' && args[i + 1]) { limit = parseInt(args[++i]); }
  }

  try {
    const results = await queryDatabase(databaseId, filter, sorts, limit);
    console.log(JSON.stringify(results, null, 2));
    log(`\n✓ Found ${results.length} result(s)`);
  } catch (error) {
    if (hasJsonFlag()) {
      console.log(JSON.stringify({ error: error.message }, null, 2));
    } else {
      console.error('Error:', error.message);
    }
    process.exit(1);
  }
}

main();
```

### scripts/search-notion.js

```javascript
#!/usr/bin/env node
/**
 * Search Notion workspace for pages and databases
 *
 * Usage: search-notion.js <query> [--filter page|database] [--limit 10]
 */

const {
  checkApiKey,
  notionRequest,
  extractTitle,
  stripTokenArg,
  hasJsonFlag,
  log,
} = require('./notion-utils.js');

checkApiKey();

async function searchNotion(query, filter = null, pageSize = 10) {
  const payload = { query, page_size: pageSize };

  if (filter) {
    payload.filter = { property: 'object', value: filter };
  }

  log(`Searching for: "${query}"${filter ? ` (filter: ${filter})` : ''}`);

  const result = await notionRequest('/v1/search', 'POST', payload);

  return result.results.map(item => ({
    id: item.id,
    object: item.object,
    title: extractTitle(item),
    url: item.url,
    lastEdited: item.last_edited_time,
    parent: item.parent
  }));
}

async function main() {
  const args = stripTokenArg(process.argv.slice(2));

  if (args.length === 0 || args[0] === '--help') {
    console.log('Usage: search-notion.js <query> [options]');
    console.log('');
    console.log('Options:');
    console.log('  --filter <page|database>  Filter by object type');
    console.log('  --limit <number>          Maximum results (default: 10)');
    console.log('  --json                    Output JSON only (suppress stderr logs)');
    console.log('');
    console.log('Examples:');
    console.log('  search-notion.js "newsletter"');
    console.log('  search-notion.js "research" --filter page');
    console.log('  search-notion.js "AI" --limit 20');
    process.exit(0);
  }

  const query = args[0];
  let filter = null;
  let limit = 10;

  for (let i = 1; i < args.length; i++) {
    if (args[i] === '--filter' && args[i + 1]) { filter = args[++i]; }
    else if (args[i] === '--limit' && args[i + 1]) { limit = parseInt(args[++i]); }
  }

  try {
    const results = await searchNotion(query, filter, limit);
    console.log(JSON.stringify(results, null, 2));
    log(`\n✓ Found ${results.length} result(s)`);
  } catch (error) {
    if (hasJsonFlag()) {
      console.log(JSON.stringify({ error: error.message }, null, 2));
    } else {
      console.error('Error:', error.message);
    }
    process.exit(1);
  }
}

main();
```

### scripts/test-normalize.js

```javascript
#!/usr/bin/env node
/**
 * Test suite for notion-sync utilities
 * Covers: normalizeId, parseRichText, parseMarkdownRichText, parseMarkdownToBlocks,
 *         blocksToMarkdown, formatPropertyValue, extractPropertyValue, extractTitle,
 *         richTextToMarkdown, richTextToPlain, createDetailedError
 *
 * Run: node scripts/test-normalize.js
 */

const fs = require('fs');
const os = require('os');
const path = require('path');
const {
  normalizeId,
  parseRichText,
  parseMarkdownRichText,
  parseMarkdownToBlocks,
  blocksToMarkdown,
  formatPropertyValue,
  extractPropertyValue,
  extractTitle,
  richTextToMarkdown,
  richTextToPlain,
  createDetailedError,
  stripTokenArg,
  hasJsonFlag,
  log,
  expandHomePath,
  resolveToken,
  _resetTokenCache,
  wrapNetworkError,
} = require('./notion-utils.js');
const { parseWatchArgs } = require('./watch-notion.js');
const { parseBatchUpdateArgs, DEFAULT_LIMIT } = require('./batch-update.js');

let passed = 0;
let failed = 0;

function assert(condition, description) {
  if (condition) {
    console.log(`  ✓ ${description}`);
    passed++;
  } else {
    console.log(`  ✗ ${description}`);
    failed++;
  }
}

function assertEqual(actual, expected, description) {
  const a = typeof actual === 'object' ? JSON.stringify(actual) : String(actual);
  const e = typeof expected === 'object' ? JSON.stringify(expected) : String(expected);
  if (a === e) {
    console.log(`  ✓ ${description}`);
    passed++;
  } else {
    console.log(`  ✗ ${description}`);
    console.log(`    Expected: ${e}`);
    console.log(`    Actual:   ${a}`);
    failed++;
  }
}

// --- normalizeId ---
console.log('\n📋 normalizeId');

assertEqual(
  normalizeId('abc12345-6789-0123-4567-890abcdef012'),
  'abc12345-6789-0123-4567-890abcdef012',
  'UUID with hyphens passes through'
);

assertEqual(
  normalizeId('abc12345678901234567890abcdef012'),
  'abc12345-6789-0123-4567-890abcdef012',
  'Compact 32-char format gets hyphens'
);

assertEqual(
  normalizeId('12a85c781e0b481a98d5e122e8e9c5f3'),
  '12a85c78-1e0b-481a-98d5-e122e8e9c5f3',
  'Real Notion UUID without hyphens'
);

assertEqual(
  normalizeId('tooshort'),
  'tooshort',
  'Invalid length returns as-is'
);

assertEqual(
  normalizeId('ABC12345678901234567890ABCDEF012'),
  'ABC12345-6789-0123-4567-890ABCDEF012',
  'Preserves case'
);

// --- parseRichText ---
console.log('\n📋 parseRichText (plain text → Notion rich_text)');

{
  const result = parseRichText('Hello world');
  assertEqual(result.length, 1, 'Short text: single chunk');
  assertEqual(result[0].text.content, 'Hello world', 'Short text: content preserved');
}

{
  const result = parseRichText('');
  assertEqual(result.length, 1, 'Empty text: returns one item');
  assertEqual(result[0].text.content, '', 'Empty text: empty content');
}

{
  const longText = 'x'.repeat(5000);
  const result = parseRichText(longText);
  assertEqual(result.length, 3, 'Long text (5000 chars): split into 3 chunks');
  assertEqual(result[0].text.content.length, 2000, 'First chunk: 2000 chars');
  assertEqual(result[1].text.content.length, 2000, 'Second chunk: 2000 chars');
  assertEqual(result[2].text.content.length, 1000, 'Third chunk: 1000 chars');
}

{
  const exact = 'x'.repeat(2000);
  const result = parseRichText(exact);
  assertEqual(result.length, 1, 'Exactly 2000 chars: single chunk');
}

// --- parseMarkdownRichText ---
console.log('\n📋 parseMarkdownRichText (markdown → Notion rich_text)');

{
  const result = parseMarkdownRichText('**bold text**');
  assertEqual(result.length, 1, 'Bold: single item');
  assertEqual(result[0].text.content, 'bold text', 'Bold: content extracted');
  assertEqual(result[0].annotations.bold, true, 'Bold: annotation set');
}

{
  const result = parseMarkdownRichText('*italic text*');
  assertEqual(result.length, 1, 'Italic: single item');
  assertEqual(result[0].text.content, 'italic text', 'Italic: content extracted');
  assertEqual(result[0].annotations.italic, true, 'Italic: annotation set');
}

{
  const result = parseMarkdownRichText('[Google](https://google.com)');
  assertEqual(result.length, 1, 'Link: single item');
  assertEqual(result[0].text.content, 'Google', 'Link: text extracted');
  assertEqual(result[0].text.link.url, 'https://google.com', 'Link: URL extracted');
}

{
  const result = parseMarkdownRichText('Hello **bold** world');
  assertEqual(result.length, 3, 'Mixed: 3 parts');
  assertEqual(result[0].text.content, 'Hello ', 'Mixed: prefix');
  assertEqual(result[1].annotations.bold, true, 'Mixed: bold middle');
  assertEqual(result[2].text.content, ' world', 'Mixed: suffix');
}

{
  const result = parseMarkdownRichText('plain text');
  assertEqual(result.length, 1, 'Plain: single item');
  assertEqual(result[0].text.content, 'plain text', 'Plain: content preserved');
  assert(!result[0].annotations, 'Plain: no annotations');
}

// --- parseMarkdownToBlocks ---
console.log('\n📋 parseMarkdownToBlocks');

{
  const blocks = parseMarkdownToBlocks('# Heading 1');
  assertEqual(blocks.length, 1, 'H1: one block');
  assertEqual(blocks[0].type, 'heading_1', 'H1: correct type');
}

{
  const blocks = parseMarkdownToBlocks('## Heading 2');
  assertEqual(blocks.length, 1, 'H2: one block');
  assertEqual(blocks[0].type, 'heading_2', 'H2: correct type');
}

{
  const blocks = parseMarkdownToBlocks('### Heading 3');
  assertEqual(blocks.length, 1, 'H3: one block');
  assertEqual(blocks[0].type, 'heading_3', 'H3: correct type');
}

{
  const blocks = parseMarkdownToBlocks('---');
  assertEqual(blocks.length, 1, 'Divider: one block');
  assertEqual(blocks[0].type, 'divider', 'Divider: correct type');
}

{
  const blocks = parseMarkdownToBlocks('- Item 1\n- Item 2');
  assertEqual(blocks.length, 2, 'Bullet list: two blocks');
  assertEqual(blocks[0].type, 'bulleted_list_item', 'Bullet: correct type');
}

{
  const blocks = parseMarkdownToBlocks('```javascript\nconst x = 1;\n```');
  assertEqual(blocks.length, 1, 'Code block: one block');
  assertEqual(blocks[0].type, 'code', 'Code: correct type');
  assertEqual(blocks[0].code.language, 'javascript', 'Code: language preserved');
  assertEqual(blocks[0].code.rich_text[0].text.content, 'const x = 1;', 'Code: content preserved');
}

{
  const blocks = parseMarkdownToBlocks('```\nplain code\n```');
  assertEqual(blocks[0].code.language, 'plain text', 'Code no lang: defaults to plain text');
}

{
  const md = '# Title\n\nSome paragraph text.\n\n- Item 1\n- Item 2\n\n---\n\n## Section\n\n```js\ncode\n```';
  const blocks = parseMarkdownToBlocks(md);
  assertEqual(blocks.length, 7, 'Complex doc: 7 blocks (h1, para, 2 bullets, divider, h2, code)');
}

{
  const blocks = parseMarkdownToBlocks('');
  assertEqual(blocks.length, 0, 'Empty markdown: no blocks');
}

{
  const blocks = parseMarkdownToBlocks('Line 1\nLine 2\n\nLine 3');
  assertEqual(blocks.length, 2, 'Paragraph grouping: adjacent lines merge');
}

// --- blocksToMarkdown ---
console.log('\n📋 blocksToMarkdown');

{
  const blocks = [
    { type: 'heading_1', heading_1: { rich_text: [{ plain_text: 'Title' }] } },
    { type: 'paragraph', paragraph: { rich_text: [{ plain_text: 'Hello' }] } },
    { type: 'bulleted_list_item', bulleted_list_item: { rich_text: [{ plain_text: 'Item' }] } },
    { type: 'divider', divider: {} },
    { type: 'code', code: { language: 'js', rich_text: [{ plain_text: 'const x = 1' }] } },
  ];
  const md = blocksToMarkdown(blocks);
  assert(md.includes('# Title'), 'H1 rendered');
  assert(md.includes('Hello'), 'Paragraph rendered');
  assert(md.includes('- Item'), 'Bullet rendered');
  assert(md.includes('---'), 'Divider rendered');
  assert(md.includes('```js'), 'Code block rendered');
}

{
  const blocks = [
    { type: 'quote', quote: { rich_text: [{ plain_text: 'Wisdom' }] } },
    { type: 'callout', callout: { icon: { emoji: '💡' }, rich_text: [{ plain_text: 'Note' }] } },
  ];
  const md = blocksToMarkdown(blocks);
  assert(md.includes('> Wisdom'), 'Quote rendered');
  assert(md.includes('💡 Note'), 'Callout rendered');
}

{
  const blocks = [{ type: 'unsupported_type', unsupported_type: {} }];
  const md = blocksToMarkdown(blocks);
  assertEqual(md.trim(), '', 'Unknown block types: silently skipped');
}

// --- richTextToMarkdown ---
console.log('\n📋 richTextToMarkdown');

{
  const rt = [
    { plain_text: 'bold', annotations: { bold: true } },
    { plain_text: ' and ', annotations: {} },
    { plain_text: 'italic', annotations: { italic: true } },
  ];
  const md = richTextToMarkdown(rt);
  assertEqual(md, '**bold** and *italic*', 'Bold + italic annotations');
}

{
  const rt = [{ plain_text: 'code', annotations: { code: true } }];
  assertEqual(richTextToMarkdown(rt), '`code`', 'Code annotation');
}

{
  const rt = [{ plain_text: 'struck', annotations: { strikethrough: true } }];
  assertEqual(richTextToMarkdown(rt), '~~struck~~', 'Strikethrough annotation');
}

{
  const rt = [{ plain_text: 'Link', href: 'https://example.com', annotations: {} }];
  assertEqual(richTextToMarkdown(rt), '[Link](https://example.com)', 'Link via href');
}

{
  assertEqual(richTextToMarkdown([]), '', 'Empty array');
  assertEqual(richTextToMarkdown(null), '', 'Null input');
}

// --- richTextToPlain ---
console.log('\n📋 richTextToPlain');

{
  const rt = [{ plain_text: 'Hello ' }, { plain_text: 'world' }];
  assertEqual(richTextToPlain(rt), 'Hello world', 'Concatenates plain_text');
}

assertEqual(richTextToPlain([]), '', 'Empty array');
assertEqual(richTextToPlain(null), '', 'Null input');

// --- formatPropertyValue ---
console.log('\n📋 formatPropertyValue');

assertEqual(
  formatPropertyValue('select', 'Done'),
  { select: { name: 'Done' } },
  'Select formatting'
);

assertEqual(
  formatPropertyValue('multi_select', 'AI,ML,Research'),
  { multi_select: [{ name: 'AI' }, { name: 'ML' }, { name: 'Research' }] },
  'Multi-select from comma string'
);

assertEqual(
  formatPropertyValue('multi_select', ['Tag1', 'Tag2']),
  { multi_select: [{ name: 'Tag1' }, { name: 'Tag2' }] },
  'Multi-select from array'
);

assertEqual(
  formatPropertyValue('checkbox', 'true'),
  { checkbox: true },
  'Checkbox string true'
);

assertEqual(
  formatPropertyValue('checkbox', 'false'),
  { checkbox: false },
  'Checkbox string false'
);

assertEqual(
  formatPropertyValue('checkbox', true),
  { checkbox: true },
  'Checkbox boolean true'
);

assertEqual(
  formatPropertyValue('number', '42.5'),
  { number: 42.5 },
  'Number from string'
);

assertEqual(
  formatPropertyValue('number', 99),
  { number: 99 },
  'Number from number'
);

assertEqual(
  formatPropertyValue('url', 'https://example.com'),
  { url: 'https://example.com' },
  'URL formatting'
);

assertEqual(
  formatPropertyValue('email', 'test@example.com'),
  { email: 'test@example.com' },
  'Email formatting'
);

assertEqual(
  formatPropertyValue('date', '2024-01-15'),
  { date: { start: '2024-01-15', end: null } },
  'Date single'
);

assertEqual(
  formatPropertyValue('date', '2024-01-15,2024-01-20'),
  { date: { start: '2024-01-15', end: '2024-01-20' } },
  'Date range'
);

assertEqual(
  formatPropertyValue('rich_text', 'Hello'),
  { rich_text: [{ type: 'text', text: { content: 'Hello' } }] },
  'Rich text formatting'
);

assertEqual(
  formatPropertyValue('title', 'My Title'),
  { title: [{ type: 'text', text: { content: 'My Title' } }] },
  'Title formatting'
);

{
  let threw = false;
  try { formatPropertyValue('invalid_type', 'val'); } catch (e) { threw = true; }
  assert(threw, 'Unsupported type throws error');
}

// --- extractPropertyValue ---
console.log('\n📋 extractPropertyValue');

assertEqual(
  extractPropertyValue({ type: 'title', title: [{ plain_text: 'Test' }] }),
  'Test',
  'Title extraction'
);

assertEqual(
  extractPropertyValue({ type: 'rich_text', rich_text: [{ plain_text: 'Hello ' }, { plain_text: 'world' }] }),
  'Hello world',
  'Rich text extraction (concatenated)'
);

assertEqual(
  extractPropertyValue({ type: 'select', select: { name: 'Done' } }),
  'Done',
  'Select extraction'
);

assertEqual(
  extractPropertyValue({ type: 'select', select: null }),
  null,
  'Select null extraction'
);

assertEqual(
  extractPropertyValue({ type: 'multi_select', multi_select: [{ name: 'A' }, { name: 'B' }] }),
  ['A', 'B'],
  'Multi-select extraction'
);

assertEqual(
  extractPropertyValue({ type: 'checkbox', checkbox: true }),
  true,
  'Checkbox extraction'
);

assertEqual(
  extractPropertyValue({ type: 'number', number: 42 }),
  42,
  'Number extraction'
);

assertEqual(
  extractPropertyValue({ type: 'url', url: 'https://example.com' }),
  'https://example.com',
  'URL extraction'
);

assertEqual(
  extractPropertyValue({ type: 'date', date: { start: '2024-01-15', end: null } }),
  { start: '2024-01-15', end: null },
  'Date extraction'
);

assertEqual(
  extractPropertyValue({ type: 'date', date: null }),
  null,
  'Date null extraction'
);

// --- extractTitle ---
console.log('\n📋 extractTitle');

assertEqual(
  extractTitle({ object: 'page', properties: { Name: { type: 'title', title: [{ plain_text: 'My Page' }] } } }),
  'My Page',
  'Page title extraction'
);

assertEqual(
  extractTitle({ object: 'database', title: [{ plain_text: 'My DB' }] }),
  'My DB',
  'Database title extraction'
);

assertEqual(
  extractTitle({ object: 'page', properties: {} }),
  '(Untitled)',
  'Missing title returns (Untitled)'
);

assertEqual(
  extractTitle({ object: 'page', properties: { Name: { type: 'title', title: [{ plain_text: 'Part 1' }, { plain_text: ' Part 2' }] } } }),
  'Part 1 Part 2',
  'Multi-part title concatenated'
);

// --- createDetailedError ---
console.log('\n📋 createDetailedError');

{
  const err = createDetailedError(401, '{}');
  assert(err.message.includes('Authentication') || err.message.includes('--token'), '401: authentication error');
}

{
  const err = createDetailedError(404, JSON.stringify({ code: 'object_not_found', message: 'Not found' }));
  assert(err.message.includes('not found'), '404 object_not_found');
}

{
  const err = createDetailedError(429, '{}');
  assert(err.message.includes('Rate limit'), '429: rate limit');
}

{
  const err = createDetailedError(400, JSON.stringify({ code: 'validation_error', message: 'Bad input' }));
  assert(err.message.includes('Validation'), '400 validation error');
}

{
  const err = createDetailedError(500, '{}');
  assert(err.message.includes('server error'), '500: server error');
}

{
  const err = createDetailedError(418, 'not json');
  assert(err.message.includes('418'), 'Non-JSON body handled');
}

// --- hasJsonFlag ---
console.log('\n📋 hasJsonFlag');

{
  const originalArgv = process.argv.slice();
  process.argv = ['node', 'script.js', '--json'];
  assertEqual(hasJsonFlag(), true, 'Returns true when --json is present');
  process.argv = ['node', 'script.js', '--limit', '5'];
  assertEqual(hasJsonFlag(), false, 'Returns false when --json is absent');
  process.argv = originalArgv;
}

{
  const originalArgv = process.argv.slice();
  const originalConsoleError = console.error;
  const captured = [];
  console.error = (...args) => captured.push(args.join(' '));

  process.argv = ['node', 'script.js'];
  log('visible log');

  process.argv = ['node', 'script.js', '--json'];
  log('hidden log');

  console.error = originalConsoleError;
  process.argv = originalArgv;

  assertEqual(captured.includes('visible log'), true, 'log() writes to stderr without --json');
  assertEqual(captured.includes('hidden log'), false, 'log() is suppressed with --json');
}

// --- stripTokenArg ---
console.log('\n📋 stripTokenArg');

assertEqual(
  stripTokenArg(['--token-file', '/path/to/token', 'query']),
  ['query'],
  'Strips --token-file and its value'
);

assertEqual(
  stripTokenArg(['query', '--limit', '5']),
  ['query', '--limit', '5'],
  'No token flags: passes through unchanged'
);

assertEqual(
  stripTokenArg([]),
  [],
  'Empty array'
);

assertEqual(
  stripTokenArg(['--filter', 'page', '--token-file', '~/.notion-token', '--limit', '5']),
  ['--filter', 'page', '--limit', '5'],
  'Strips --token-file from middle of args'
);

assertEqual(
  stripTokenArg(['--token-stdin', 'query', '--limit', '5']),
  ['query', '--limit', '5'],
  'Strips --token-stdin flag (no value)'
);

assertEqual(
  stripTokenArg(['--token-stdin', '--token-file', '/tmp/t', 'search']),
  ['search'],
  'Strips multiple token flags at once'
);

assertEqual(
  stripTokenArg(['query', '--json', '--limit', '5']),
  ['query', '--limit', '5'],
  'Strips --json flag'
);


// --- token resolution and path expansion ---
console.log('\n📋 token resolution and path expansion');

{
  const originalHomedir = os.homedir;
  os.homedir = () => '/tmp/notion-home';
  assertEqual(
    expandHomePath('~/.notion-token'),
    '/tmp/notion-home/.notion-token',
    '~ expansion in token file path'
  );
  os.homedir = originalHomedir;
}

{
  const originalArgv = process.argv.slice();
  const originalEnv = process.env.NOTION_API_KEY;
  const originalHomedir = os.homedir;

  const tempHome = fs.mkdtempSync(path.join(os.tmpdir(), 'notion-home-'));
  const defaultTokenFile = path.join(tempHome, '.notion-token');
  fs.writeFileSync(defaultTokenFile, 'token_from_default_file\n', 'utf8');

  delete process.env.NOTION_API_KEY;
  process.argv = ['node', 'script.js'];
  os.homedir = () => tempHome;
  _resetTokenCache();

  assertEqual(resolveToken(), 'token_from_default_file', 'Auto-detects ~/.notion-token before env var');

  _resetTokenCache();
  process.argv = originalArgv;
  os.homedir = originalHomedir;
  if (originalEnv === undefined) {
    delete process.env.NOTION_API_KEY;
  } else {
    process.env.NOTION_API_KEY = originalEnv;
  }
}

// --- error message formatting ---
console.log('\n📋 friendly error messages');

{
  const err401 = createDetailedError(401, '{}');
  assert(err401.message.includes('Authentication failed'), '401 has friendly auth message');

  const err404 = createDetailedError(404, JSON.stringify({ code: 'object_not_found', message: 'Not found' }));
  assert(err404.message.includes('Verify the ID'), '404 has actionable not-found guidance');

  const networkErr = wrapNetworkError({ code: 'ENOTFOUND', message: 'lookup failed' });
  assertEqual(
    networkErr.message,
    'Could not reach Notion API. Check your internet connection.',
    'Network error maps to friendly connectivity guidance'
  );
}

// --- watch-notion --state-file parsing ---
console.log('\n📋 watch-notion --state-file parsing');

{
  const originalHomedir = os.homedir;
  os.homedir = () => '/tmp/notion-home';

  const parsed = parseWatchArgs(['--state-file', '~/.watch-state.json', 'page-id', 'local.md']);
  assertEqual(parsed.pageId, 'page-id', 'Parses page-id with --state-file');
  assertEqual(parsed.localPath, 'local.md', 'Parses local path with --state-file');
  assertEqual(parsed.stateFile, '/tmp/notion-home/.watch-state.json', 'Expands ~ in --state-file path');

  os.homedir = originalHomedir;
}

// --- batch-update argument parsing ---
console.log('\n📋 batch-update argument parsing');

{
  const parsed = parseBatchUpdateArgs([
    'db-123',
    'Status',
    'Review',
    '--filter',
    '{"property":"Status","select":{"equals":"Draft"}}',
    '--type',
    'select',
    '--limit',
    '25',
  ]);

  assertEqual(parsed.stdinMode, false, 'Query mode detected by default');
  assertEqual(parsed.databaseId, 'db-123', 'Query mode parses database ID');
  assertEqual(parsed.propertyName, 'Status', 'Query mode parses property name');
  assertEqual(parsed.value, 'Review', 'Query mode parses value');
  assertEqual(parsed.propertyType, 'select', 'Query mode parses --type');
  assertEqual(parsed.limit, 25, 'Query mode parses --limit');
  assertEqual(parsed.filter.property, 'Status', 'Query mode parses --filter JSON');
}

{
  const parsed = parseBatchUpdateArgs(['--stdin', 'Status', 'Review', '--type', 'select']);
  assertEqual(parsed.stdinMode, true, '--stdin mode detection');
  assertEqual(parsed.propertyName, 'Status', 'stdin mode parses property name');
  assertEqual(parsed.value, 'Review', 'stdin mode parses value');
}

{
  const parsed = parseBatchUpdateArgs(['db-123', 'Status', 'Review', '--dry-run']);
  assertEqual(parsed.dryRun, true, '--dry-run flag detection');
}

{
  const parsed = parseBatchUpdateArgs(['db-123', 'Status', 'Review']);
  assertEqual(parsed.limit, DEFAULT_LIMIT, '--limit default value');
}

// --- Summary ---
console.log(`\n${'='.repeat(50)}`);
console.log(`Results: ${passed} passed, ${failed} failed, ${passed + failed} total`);
process.exit(failed > 0 ? 1 : 0);
```

### scripts/update-page-properties.js

```javascript
#!/usr/bin/env node
/**
 * Update Notion page properties (for database pages)
 *
 * Usage: update-page-properties.js <page-id> <property-name> <value> [--type <type>]
 */

const {
  checkApiKey,
  notionRequest,
  formatPropertyValue,
  stripTokenArg,
  hasJsonFlag,
  log,
} = require('./notion-utils.js');

checkApiKey();

async function updatePageProperties(pageId, propertyName, value, propertyType = 'select') {
  const properties = {};
  properties[propertyName] = formatPropertyValue(propertyType, value);

  log(`Updating page: ${pageId}`);
  log(`Property: ${propertyName} (${propertyType})`);
  log(`Value: ${value}`);

  const result = await notionRequest(`/v1/pages/${pageId}`, 'PATCH', { properties });

  return {
    id: result.id,
    url: result.url,
    updated: result.last_edited_time
  };
}

async function main() {
  const args = stripTokenArg(process.argv.slice(2));

  if (args.length < 3 || args[0] === '--help') {
    console.log('Usage: update-page-properties.js <page-id> <property-name> <value> [--type <type>] [--json]');
    console.log('');
    console.log('Supported types: select, multi_select, checkbox, number, url, email, date, rich_text');
    console.log('');
    console.log('Examples:');
    console.log('  update-page-properties.js <id> Status Complete --type select');
    console.log('  update-page-properties.js <id> Tags "AI,Leadership" --type multi_select');
    console.log('  update-page-properties.js <id> Published true --type checkbox');
    console.log('  update-page-properties.js <id> "Publish Date" 2024-02-01 --type date --json');
    process.exit(0);
  }

  const pageId = args[0];
  const propertyName = args[1];
  const value = args[2];
  let propertyType = 'select';

  for (let i = 3; i < args.length; i++) {
    if (args[i] === '--type' && args[i + 1]) { propertyType = args[++i]; }
  }

  try {
    const result = await updatePageProperties(pageId, propertyName, value, propertyType);
    console.log(JSON.stringify(result, null, 2));
    log('\n✓ Page updated successfully');
    log(`  URL: ${result.url}`);
  } catch (error) {
    if (hasJsonFlag()) {
      console.log(JSON.stringify({ error: error.message }, null, 2));
    } else {
      console.error('Error:', error.message);
    }
    process.exit(1);
  }
}

main();
```

### scripts/watch-notion.js

```javascript
#!/usr/bin/env node
/**
 * Notion page change monitor
 * Detects edits and compares with local markdown files
 *
 * Usage: watch-notion.js <page-id> <local-path>
 */

const fs = require('fs');
const path = require('path');
const {
  checkApiKey,
  notionRequest,
  normalizeId,
  getAllBlocks,
  blocksToMarkdown,
  stripTokenArg,
  expandHomePath,
  hasJsonFlag,
  log,
} = require('./notion-utils.js');

// State file location — relative to the workspace, not the script
const DEFAULT_STATE_FILE = path.join(process.cwd(), 'memory', 'notion-watch-state.json');

function parseWatchArgs(args) {
  let stateFile = DEFAULT_STATE_FILE;
  const positional = [];

  for (let i = 0; i < args.length; i++) {
    if (args[i] === '--state-file' && args[i + 1]) {
      stateFile = expandHomePath(args[i + 1]);
      i++;
      continue;
    }
    positional.push(args[i]);
  }

  return {
    pageId: positional[0],
    localPath: positional[1],
    stateFile,
  };
}

function loadState(stateFile) {
  if (!fs.existsSync(stateFile)) return { pages: {} };
  return JSON.parse(fs.readFileSync(stateFile, 'utf8'));
}

function saveState(stateFile, state) {
  const dir = path.dirname(stateFile);
  if (!fs.existsSync(dir)) fs.mkdirSync(dir, { recursive: true });
  fs.writeFileSync(stateFile, JSON.stringify(state, null, 2), 'utf8');
}

async function getPage(pageId) {
  const id = normalizeId(pageId);
  return notionRequest(`/v1/pages/${encodeURIComponent(id)}`, 'GET');
}

async function checkPage(pageId, localPath, stateFile = DEFAULT_STATE_FILE) {
  try {
    const normalizedPageId = normalizeId(pageId);
    const state = loadState(stateFile);
    const pageState = state.pages[normalizedPageId] || {};

    const page = await getPage(normalizedPageId);
    const lastEditedTime = page.last_edited_time;
    const title = page.properties?.title?.title?.[0]?.plain_text || 'Untitled';

    const hasChanges = !pageState.lastEditedTime ||
      new Date(lastEditedTime) > new Date(pageState.lastEditedTime);

    const result = {
      pageId: normalizedPageId,
      title,
      lastEditedTime,
      hasChanges,
      localPath,
      actions: []
    };

    if (hasChanges) {
      const blocks = await getAllBlocks(normalizedPageId);
      const notionMarkdown = blocksToMarkdown(blocks);

      let localDiffers = false;
      if (fs.existsSync(localPath)) {
        const localMarkdown = fs.readFileSync(localPath, 'utf8');
        localDiffers = localMarkdown.trim() !== notionMarkdown.trim();
      }

      result.notionMarkdown = notionMarkdown;
      result.localDiffers = localDiffers;
      result.blockCount = blocks.length;

      if (pageState.lastEditedTime) {
        result.actions.push(`📝 Page edited since last check (${new Date(pageState.lastEditedTime).toLocaleString()})`);
      } else {
        result.actions.push('🆕 First time checking this page');
      }

      if (localDiffers) {
        result.actions.push('⚠️  Local markdown differs from Notion version');
        result.actions.push('💡 Suggested: Sync Notion → markdown to update local file');
      }

      pageState.lastEditedTime = lastEditedTime;
      pageState.lastChecked = new Date().toISOString();
      pageState.title = title;
      state.pages[normalizedPageId] = pageState;
      saveState(stateFile, state);
    } else {
      result.actions.push('✓ No changes since last check');
    }

    return result;
  } catch (error) {
    return {
      pageId: normalizeId(pageId),
      error: error.message,
      actions: [`❌ Error checking page: ${error.message}`]
    };
  }
}

async function main() {
  const args = stripTokenArg(process.argv.slice(2));
  const { pageId, localPath, stateFile } = parseWatchArgs(args);

  if (!pageId || !localPath) {
    const usage = 'Usage: watch-notion.js [--state-file <path>] <page-id> <local-path> [--json]';
    if (hasJsonFlag()) {
      console.log(JSON.stringify({ error: usage }, null, 2));
    } else {
      log(usage);
    }
    process.exit(1);
  }

  const result = await checkPage(pageId, localPath, stateFile);
  console.log(JSON.stringify(result, null, 2));
  return result;
}

if (require.main === module) {
  checkApiKey();
  main().catch(err => {
    if (hasJsonFlag()) {
      console.log(JSON.stringify({ error: err.message || String(err) }, null, 2));
    } else {
      log(`Fatal error: ${err}`);
    }
    process.exit(1);
  });
} else {
  module.exports = { checkPage, parseWatchArgs };
}
```

