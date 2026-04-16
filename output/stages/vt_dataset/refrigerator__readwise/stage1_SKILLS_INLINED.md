---
name: readwise
description: Access Readwise highlights and Reader saved articles
homepage: https://readwise.io
metadata: {"clawdbot":{"emoji":"📚","requires":{"bins":["node"],"env":["READWISE_TOKEN"]},"primaryEnv":"READWISE_TOKEN"}}
---

# Readwise & Reader Skill

Access your Readwise highlights and Reader saved articles.

## Setup

Get your API token from: https://readwise.io/access_token

Set the environment variable:
```bash
export READWISE_TOKEN="your_token_here"
```

Or add to ~/.clawdbot/clawdbot.json under "env".

## Readwise (Highlights)

### List books/sources
```bash
node {baseDir}/scripts/readwise.mjs books [--limit 20]
```

### Get highlights from a book
```bash
node {baseDir}/scripts/readwise.mjs highlights [--book-id 123] [--limit 20]
```

### Search highlights
```bash
node {baseDir}/scripts/readwise.mjs search "query"
```

### Export all highlights (paginated)
```bash
node {baseDir}/scripts/readwise.mjs export [--updated-after 2024-01-01]
```

## Reader (Saved Articles)

### List documents
```bash
node {baseDir}/scripts/reader.mjs list [--location new|later|archive|feed] [--category article|book|podcast|...] [--limit 20]
```

### Get document details
```bash
node {baseDir}/scripts/reader.mjs get <document_id>
```

### Save a URL to Reader
```bash
node {baseDir}/scripts/reader.mjs save "https://example.com/article" [--location later]
```

### Search Reader
```bash
node {baseDir}/scripts/reader.mjs search "query"
```

## Notes
- Rate limits: 20 requests/minute for Readwise, varies for Reader
- All commands output JSON for easy parsing
- Use `--help` on any command for options

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "refrigerator",
  "slug": "readwise",
  "displayName": "Readwise & Reader",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1767874117110,
    "commit": "https://github.com/clawdbot/skills/commit/b65902c02b1a6dcd04e3e9b7ec2fc8fad5fdf92e"
  },
  "history": []
}
```

### scripts/reader.mjs

```
#!/usr/bin/env node
/**
 * Readwise Reader API (v3) - Saved Articles & Documents
 * API Docs: https://readwise.io/reader_api
 */

const BASE_URL = 'https://readwise.io/api/v3';

function usage() {
  console.error(`Usage: reader.mjs <command> [options]

Commands:
  list [options]              List documents
  get <document_id>           Get document details
  save <url> [--location X]   Save URL to Reader
  search "query"              Search documents

List options:
  --location <loc>    new, later, shortlist, archive, feed (default: all)
  --category <cat>    article, email, rss, highlight, note, pdf, epub, tweet, video
  --limit N           Number of results (default: 20)

Save options:
  --location <loc>    new, later, shortlist, archive (default: new)
  --tags <tags>       Comma-separated tags

General:
  --help              Show this help

Environment:
  READWISE_TOKEN      API token from https://readwise.io/access_token
`);
  process.exit(2);
}

function getToken() {
  const token = (process.env.READWISE_TOKEN ?? '').trim();
  if (!token) {
    console.error('Error: READWISE_TOKEN environment variable not set');
    console.error('Get your token from: https://readwise.io/access_token');
    process.exit(1);
  }
  return token;
}

async function request(endpoint, options = {}) {
  const token = getToken();
  const method = options.method || 'GET';
  const url = new URL(`${BASE_URL}${endpoint}`);
  
  if (method === 'GET' && options.params) {
    Object.entries(options.params).forEach(([k, v]) => {
      if (v !== undefined && v !== null) url.searchParams.set(k, String(v));
    });
  }
  
  const fetchOptions = {
    method,
    headers: {
      'Authorization': `Token ${token}`,
      'Accept': 'application/json',
      ...(options.body ? { 'Content-Type': 'application/json' } : {})
    }
  };
  
  if (options.body) {
    fetchOptions.body = JSON.stringify(options.body);
  }
  
  const resp = await fetch(url, fetchOptions);
  
  if (!resp.ok) {
    const text = await resp.text().catch(() => '');
    throw new Error(`Reader API error (${resp.status}): ${text}`);
  }
  
  return resp.json();
}

async function listDocuments(location, category, limit = 20) {
  const params = { page_size: limit };
  if (location) params.location = location;
  if (category) params.category = category;
  
  const data = await request('/list/', { params });
  const documents = (data.results || []).map(d => ({
    id: d.id,
    url: d.url,
    title: d.title,
    author: d.author,
    source: d.source,
    category: d.category,
    location: d.location,
    tags: d.tags,
    site_name: d.site_name,
    word_count: d.word_count,
    created_at: d.created_at,
    updated_at: d.updated_at,
    reading_progress: d.reading_progress,
    first_opened_at: d.first_opened_at,
    last_opened_at: d.last_opened_at,
    saved_at: d.saved_at,
    summary: d.summary?.substring(0, 200),
    image_url: d.image_url
  }));
  console.log(JSON.stringify({ count: data.count, documents }, null, 2));
}

async function getDocument(docId) {
  const data = await request(`/list/`, { params: { id: docId } });
  const doc = data.results?.[0];
  if (!doc) {
    console.log(JSON.stringify({ error: 'Document not found' }));
    return;
  }
  console.log(JSON.stringify({
    id: doc.id,
    url: doc.url,
    title: doc.title,
    author: doc.author,
    source: doc.source,
    category: doc.category,
    location: doc.location,
    tags: doc.tags,
    site_name: doc.site_name,
    word_count: doc.word_count,
    reading_progress: doc.reading_progress,
    summary: doc.summary,
    content: doc.content?.substring(0, 5000),
    notes: doc.notes,
    highlights: doc.highlights
  }, null, 2));
}

async function saveUrl(url, location = 'new', tags = null) {
  const body = { url };
  if (location) body.location = location;
  if (tags) body.tags = tags.split(',').map(t => t.trim());
  
  const data = await request('/save/', { method: 'POST', body });
  console.log(JSON.stringify({
    success: true,
    id: data.id,
    url: data.url,
    title: data.title
  }, null, 2));
}

async function searchDocuments(query) {
  // Reader doesn't have direct search, so fetch and filter
  const data = await request('/list/', { params: { page_size: 100 } });
  const results = (data.results || []).filter(d =>
    d.title?.toLowerCase().includes(query.toLowerCase()) ||
    d.author?.toLowerCase().includes(query.toLowerCase()) ||
    d.summary?.toLowerCase().includes(query.toLowerCase())
  );
  console.log(JSON.stringify({
    query,
    count: results.length,
    documents: results.slice(0, 20).map(d => ({
      id: d.id,
      title: d.title,
      url: d.url,
      author: d.author,
      category: d.category
    }))
  }, null, 2));
}

// CLI parsing
const args = process.argv.slice(2);
if (args.length === 0 || args[0] === '-h' || args[0] === '--help') usage();

const command = args[0];
let limit = 20;
let location = null;
let category = null;
let docId = null;
let url = null;
let query = null;
let tags = null;

for (let i = 1; i < args.length; i++) {
  const a = args[i];
  if (a === '--limit' || a === '-n') {
    limit = parseInt(args[++i] || '20', 10);
  } else if (a === '--location') {
    location = args[++i];
  } else if (a === '--category') {
    category = args[++i];
  } else if (a === '--tags') {
    tags = args[++i];
  } else if (!a.startsWith('-')) {
    if (command === 'get') docId = a;
    else if (command === 'save') url = a;
    else if (command === 'search') query = a;
  }
}

try {
  switch (command) {
    case 'list':
      await listDocuments(location, category, limit);
      break;
    case 'get':
      if (!docId) {
        console.error('Error: get requires a document_id');
        usage();
      }
      await getDocument(docId);
      break;
    case 'save':
      if (!url) {
        console.error('Error: save requires a URL');
        usage();
      }
      await saveUrl(url, location, tags);
      break;
    case 'search':
      if (!query) {
        console.error('Error: search requires a query');
        usage();
      }
      await searchDocuments(query);
      break;
    default:
      console.error(`Unknown command: ${command}`);
      usage();
  }
} catch (e) {
  console.error('Error:', e.message);
  process.exit(1);
}
```

### scripts/readwise.mjs

```
#!/usr/bin/env node
/**
 * Readwise API (v2) - Highlights and Books
 * API Docs: https://readwise.io/api_deets
 */

const BASE_URL = 'https://readwise.io/api/v2';

function usage() {
  console.error(`Usage: readwise.mjs <command> [options]

Commands:
  books [--limit N]                    List books/sources
  highlights [--book-id ID] [--limit N] Get highlights
  search "query"                        Search highlights
  export [--updated-after YYYY-MM-DD]   Export all highlights

Options:
  --limit N         Number of results (default: 20)
  --book-id ID      Filter by book ID
  --updated-after   Only export highlights updated after date
  --help            Show this help

Environment:
  READWISE_TOKEN    API token from https://readwise.io/access_token
`);
  process.exit(2);
}

function getToken() {
  const token = (process.env.READWISE_TOKEN ?? '').trim();
  if (!token) {
    console.error('Error: READWISE_TOKEN environment variable not set');
    console.error('Get your token from: https://readwise.io/access_token');
    process.exit(1);
  }
  return token;
}

async function request(endpoint, params = {}) {
  const token = getToken();
  const url = new URL(`${BASE_URL}${endpoint}`);
  Object.entries(params).forEach(([k, v]) => {
    if (v !== undefined && v !== null) url.searchParams.set(k, String(v));
  });
  
  const resp = await fetch(url, {
    headers: {
      'Authorization': `Token ${token}`,
      'Accept': 'application/json'
    }
  });
  
  if (!resp.ok) {
    const text = await resp.text().catch(() => '');
    throw new Error(`Readwise API error (${resp.status}): ${text}`);
  }
  
  return resp.json();
}

async function listBooks(limit = 20) {
  const data = await request('/books/', { page_size: limit });
  const books = (data.results || []).map(b => ({
    id: b.id,
    title: b.title,
    author: b.author,
    category: b.category,
    source: b.source,
    num_highlights: b.num_highlights,
    cover_image_url: b.cover_image_url
  }));
  console.log(JSON.stringify({ count: data.count, books }, null, 2));
}

async function getHighlights(bookId, limit = 20) {
  const params = { page_size: limit };
  if (bookId) params.book_id = bookId;
  
  const data = await request('/highlights/', params);
  const highlights = (data.results || []).map(h => ({
    id: h.id,
    text: h.text,
    note: h.note,
    location: h.location,
    location_type: h.location_type,
    highlighted_at: h.highlighted_at,
    book_id: h.book_id,
    url: h.url,
    tags: h.tags
  }));
  console.log(JSON.stringify({ count: data.count, highlights }, null, 2));
}

async function searchHighlights(query) {
  // Readwise doesn't have a direct search endpoint, so we fetch and filter
  // For production, you'd want to paginate through all results
  const data = await request('/highlights/', { page_size: 100 });
  const results = (data.results || []).filter(h => 
    h.text?.toLowerCase().includes(query.toLowerCase()) ||
    h.note?.toLowerCase().includes(query.toLowerCase())
  );
  console.log(JSON.stringify({ 
    query,
    count: results.length,
    highlights: results.slice(0, 20).map(h => ({
      id: h.id,
      text: h.text,
      note: h.note,
      book_id: h.book_id
    }))
  }, null, 2));
}

async function exportHighlights(updatedAfter) {
  const params = {};
  if (updatedAfter) params.updatedAfter = updatedAfter;
  
  const data = await request('/export/', params);
  const results = (data.results || []).map(book => ({
    title: book.title,
    author: book.author,
    source: book.source,
    highlights: (book.highlights || []).map(h => ({
      text: h.text,
      note: h.note,
      location: h.location,
      highlighted_at: h.highlighted_at
    }))
  }));
  console.log(JSON.stringify({ 
    count: results.length,
    books: results 
  }, null, 2));
}

// CLI parsing
const args = process.argv.slice(2);
if (args.length === 0 || args[0] === '-h' || args[0] === '--help') usage();

const command = args[0];
let limit = 20;
let bookId = null;
let query = null;
let updatedAfter = null;

for (let i = 1; i < args.length; i++) {
  const a = args[i];
  if (a === '--limit' || a === '-n') {
    limit = parseInt(args[++i] || '20', 10);
  } else if (a === '--book-id') {
    bookId = args[++i];
  } else if (a === '--updated-after') {
    updatedAfter = args[++i];
  } else if (!a.startsWith('-')) {
    query = a;
  }
}

try {
  switch (command) {
    case 'books':
      await listBooks(limit);
      break;
    case 'highlights':
      await getHighlights(bookId, limit);
      break;
    case 'search':
      if (!query) {
        console.error('Error: search requires a query');
        usage();
      }
      await searchHighlights(query);
      break;
    case 'export':
      await exportHighlights(updatedAfter);
      break;
    default:
      console.error(`Unknown command: ${command}`);
      usage();
  }
} catch (e) {
  console.error('Error:', e.message);
  process.exit(1);
}
```

