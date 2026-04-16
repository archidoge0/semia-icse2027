---
name: slidespeak
description: Generate, edit, and manage PowerPoint presentations via the SlideSpeak API. Use this skill when users want to create presentations from text or documents, edit existing presentations, or work with presentation templates.
allowed-tools: Bash Read Write
metadata:
  {
    "openclaw":
      {
        "emoji": "🦜",
        "homepage": "https://slidespeak.co",
        "requires": { "env": [ "SLIDESPEAK_API_KEY" ] },
        "primaryEnv": "SLIDESPEAK_API_KEY",
      },
  }
---

# SlideSpeak Presentation Skill

This skill enables you to create and edit PowerPoint presentations using the SlideSpeak API.

## IMPORTANT: Timing Behavior

**Presentation generation takes 30-60 seconds.**

### Option 1: Wait for completion (default)
Run the command and wait. The script polls internally until complete:
```bash
node scripts/slidespeak.mjs generate --text "Topic"
```
- Blocks until the task finishes (typically 30-60 seconds)
- Returns the complete result with download URL

### Option 2: Return immediately with `--no-wait`
If you cannot wait for the command to complete, use `--no-wait`:
```bash
node scripts/slidespeak.mjs generate --text "Topic" --no-wait
```
Returns immediately with:
```json
{
  "success": true,
  "data": {
    "task_id": "abc123...",
    "message": "Task started. Check status with: node scripts/slidespeak.mjs status abc123..."
  }
}
```

Then poll the status until complete:
```bash
node scripts/slidespeak.mjs status <task_id>
```
When `task_status` is `SUCCESS`, use the `request_id` to download.

### Timeout behavior
If the script times out while waiting, it returns the task_id so you can continue polling:
```json
{
  "success": true,
  "data": {
    "complete": false,
    "task_id": "abc123...",
    "task_status": "STARTED",
    "message": "Task still processing. Check status with: node scripts/slidespeak.mjs status abc123..."
  }
}
```

## Setup

The `SLIDESPEAK_API_KEY` environment variable must be set. Get your API key from https://app.slidespeak.co/settings/developer

## Quick Reference

All commands use the helper script at `scripts/slidespeak.mjs`. The script handles API authentication and waits for async tasks to complete automatically (no manual polling needed).

### Generate a Presentation from Text

```bash
node scripts/slidespeak.mjs generate --text "Your topic or content" --length 6
```

Options:
- `--text` (required): Topic or content for the presentation
- `--length`: Number of slides (default: 10)
- `--template`: Template name or ID (default: "default")
- `--language`: Output language (default: "ORIGINAL")
- `--tone`: casual, professional, funny, educational, sales_pitch
- `--verbosity`: concise, standard, text-heavy
- `--no-images`: Disable stock image fetching
- `--no-cover`: Exclude cover slide
- `--no-toc`: Exclude table of contents

### Generate from an Uploaded Document

First upload the document, then generate:

```bash
# Upload a document (PDF, DOCX, PPTX, etc.)
node scripts/slidespeak.mjs upload /path/to/document.pdf

# Use the returned document_uuid to generate
node scripts/slidespeak.mjs generate --document <document_uuid> --length 10
```

Supported formats: `.pdf`, `.docx`, `.doc`, `.pptx`, `.ppt`, `.xlsx`, `.txt`, `.md`

### List Available Templates

```bash
# Default templates
node scripts/slidespeak.mjs templates

# Branded templates (if configured)
node scripts/slidespeak.mjs templates --branded
```

### Download a Presentation

After generation completes, use the `request_id` to download:

```bash
node scripts/slidespeak.mjs download <request_id>
```

Returns a JSON object with a short-lived download URL.

### Edit an Existing Presentation

Edit slides in an existing presentation:

```bash
# Insert a new slide at position 2
node scripts/slidespeak.mjs edit-slide \
  --presentation-id <id> \
  --type INSERT \
  --position 2 \
  --prompt "Content about market analysis"

# Regenerate slide at position 3
node scripts/slidespeak.mjs edit-slide \
  --presentation-id <id> \
  --type REGENERATE \
  --position 3 \
  --prompt "Updated content for this slide"

# Remove slide at position 4
node scripts/slidespeak.mjs edit-slide \
  --presentation-id <id> \
  --type REMOVE \
  --position 4
```

Edit types:
- `INSERT`: Add a new slide at the position
- `REGENERATE`: Replace existing slide content
- `REMOVE`: Delete the slide (no prompt needed)

### Check Task Status

For debugging or manual polling:

```bash
node scripts/slidespeak.mjs status <task_id>
```

### Get Account Info

```bash
node scripts/slidespeak.mjs me
```

## Slide-by-Slide Generation

For precise control over each slide, use the slide-by-slide endpoint. See `references/API.md` for the full schema.

```bash
node scripts/slidespeak.mjs generate-slides --config slides.json
```

Where `slides.json` contains:
```json
{
  "slides": [
    {"title": "Introduction", "layout": "title", "content": "Welcome message"},
    {"title": "Key Points", "layout": "bullets", "item_amount": 4, "content": "Main discussion points"}
  ],
  "template": "default"
}
```

## Webhooks

Subscribe to receive notifications when tasks complete:

```bash
# Subscribe
node scripts/slidespeak.mjs webhook-subscribe --url "https://your-webhook.com/endpoint"

# Unsubscribe
node scripts/slidespeak.mjs webhook-unsubscribe --url "https://your-webhook.com/endpoint"
```

## Error Handling

The script outputs JSON with either:
- Success: `{"success": true, "data": {...}}`
- Error: `{"success": false, "error": "message"}`

## Common Workflows

### Create a presentation about a topic
```bash
node scripts/slidespeak.mjs generate --text "Introduction to Machine Learning" --length 8 --tone educational
```

### Create a presentation from a PDF report
```bash
# Upload the PDF
RESULT=$(node scripts/slidespeak.mjs upload report.pdf)
DOC_ID=$(echo $RESULT | jq -r '.data.document_uuid')

# Generate presentation
node scripts/slidespeak.mjs generate --document "$DOC_ID" --length 12
```

### Edit a presentation to add a new slide
```bash
node scripts/slidespeak.mjs edit-slide \
  --presentation-id "abc123" \
  --type INSERT \
  --position 5 \
  --prompt "Add a slide about quarterly revenue growth with charts"
```

## Additional Resources

For detailed API documentation including all parameters, layout types, and constraints, read `references/API.md`.

## [Additional Markdown]

### references/API.md

# SlideSpeak API Reference

Base URL: `https://api.slidespeak.co/api/v1`

All requests require the `X-API-Key` header with your API key.

## Async Task Model

Most operations return a `task_id` for async processing. Poll the task status endpoint until completion:

```
GET /task_status/{task_id}
```

**Status Values:**
- `STARTED` - Task is processing
- `SUCCESS` - Task completed, `request_id` available for download
- `FAILURE` / `ERROR` - Task failed

Typical generation time: 20-30 seconds.

---

## Endpoints

### GET /me

Get account information.

**Response:**
```json
{
  "username": "user@example.com"
}
```

---

### POST /document/upload

Upload a document for presentation generation.

**Content-Type:** `multipart/form-data`

**Supported Formats:** `.pdf`, `.docx`, `.doc`, `.pptx`, `.ppt`, `.xlsx`, `.txt`, `.md`

**Form Fields:**
- `file` (required): The document file

**Response:**
```json
{
  "task_id": "abc123..."
}
```

Poll the task status. On success, the result contains:
```json
{
  "task_status": "SUCCESS",
  "task_result": {
    "document_uuid": "doc-uuid-here"
  }
}
```

---

### POST /presentation/generate

Generate a presentation from text or uploaded documents.

**Content-Type:** `application/json`

**Request Body:**

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `plain_text` | string | * | Topic or content for the presentation |
| `document_uuids` | string[] | * | UUIDs of uploaded documents |
| `length` | integer | No | Number of slides (default: 10) |
| `template` | string | No | Template name or branded template ID |
| `language` | string | No | Output language (default: "ORIGINAL") |
| `tone` | string | No | Content tone (see below) |
| `verbosity` | string | No | Text density (see below) |
| `fetch_images` | boolean | No | Include stock images (default: true) |
| `include_cover` | boolean | No | Add cover slide (default: true) |
| `include_table_of_contents` | boolean | No | Add TOC slide (default: true) |
| `add_speaker_notes` | boolean | No | Generate speaker notes |
| `use_document_images` | boolean | No | Use images from uploaded documents |
| `run_sync` | boolean | No | Wait for completion (default: false) |

*Either `plain_text` or `document_uuids` is required.

**Tone Values:**
- `default`
- `casual`
- `professional`
- `funny`
- `educational`
- `sales_pitch`

**Verbosity Values:**
- `concise` - Minimal text
- `standard` - Balanced
- `text-heavy` - More detailed text

**Branding Options:**

| Parameter | Description |
|-----------|-------------|
| `logo_url` | URL to logo image |
| `font_ref` | Font reference from settings |
| `font_url` | URL to font file |
| `color_ref` | Color reference from settings |
| `primary_color` | Primary color hex code |
| `secondary_color` | Secondary color hex code |

**Response:**
```json
{
  "task_id": "abc123..."
}
```

---

### POST /presentation/generate/slide-by-slide

Generate a presentation with precise control over each slide.

**Content-Type:** `application/json`

**Request Body:**

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `slides` | array | Yes | Array of slide definitions |
| `template` | string | No | Template name or ID |
| `language` | string | No | Output language |
| `verbosity` | string | No | Text density |
| `fetch_images` | boolean | No | Include stock images |
| `include_cover` | boolean | No | Add cover slide |
| `include_table_of_contents` | boolean | No | Add TOC slide |

**Slide Object:**

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `title` | string | Yes | Slide heading |
| `layout` | string | * | Layout type (see below) |
| `layout_name` | string | * | Alternative to layout |
| `item_amount` | integer | Yes | Number of items (must match layout constraints) |
| `content` | string | Yes | Slide text content |

*Either `layout` or `layout_name` is required, but not both.

**Layout Types and Constraints:**

| Layout | Required Items | Description |
|--------|---------------|-------------|
| `title` | 1 | Title slide |
| `bullets` | 2-6 | Bullet point list |
| `two_column` | 2 | Two column layout |
| `comparison` | 2 | Side-by-side comparison |
| `timeline` | 3-6 | Timeline visualization |
| `process` | 3-6 | Process/steps flow |
| `swot` | 4 | SWOT analysis grid |
| `pestel` | 6 | PESTEL analysis |
| `image_left` | 1-3 | Image on left with text |
| `image_right` | 1-3 | Image on right with text |
| `full_image` | 1 | Full slide image |
| `chart` | 1 | Chart/graph slide |
| `table` | varies | Data table |
| `quote` | 1 | Quote slide |

**Example:**
```json
{
  "slides": [
    {
      "title": "Welcome",
      "layout": "title",
      "item_amount": 1,
      "content": "Introduction to our company"
    },
    {
      "title": "Key Benefits",
      "layout": "bullets",
      "item_amount": 4,
      "content": "Speed, Reliability, Cost-effective, Scalable"
    },
    {
      "title": "Market Analysis",
      "layout": "swot",
      "item_amount": 4,
      "content": "Strengths: Strong brand. Weaknesses: Limited reach. Opportunities: New markets. Threats: Competition."
    }
  ],
  "template": "default",
  "fetch_images": true
}
```

---

### GET /task_status/{task_id}

Check the status of an async task.

**Response (In Progress):**
```json
{
  "task_id": "abc123",
  "task_status": "STARTED",
  "task_result": null,
  "task_info": null
}
```

**Response (Complete):**
```json
{
  "task_id": "abc123",
  "task_status": "SUCCESS",
  "request_id": "req123",
  "task_result": {
    "url": "https://..."
  },
  "task_info": {
    "url": "https://..."
  }
}
```

---

### GET /presentation/download/{request_id}

Get a download URL for a completed presentation.

**Response:**
```json
{
  "url": "https://...",
  "expires_at": "2024-01-01T12:00:00Z"
}
```

The URL is short-lived. Download promptly after receiving.

---

### GET /presentation/templates

List available default templates.

**Response:**
```json
{
  "templates": [
    {"id": "default", "name": "Default"},
    {"id": "modern", "name": "Modern"},
    ...
  ]
}
```

---

### GET /presentation/templates/branded

List branded templates (requires branded template setup).

**Response:**
```json
{
  "templates": [
    {"id": "brand-123", "name": "Company Template"},
    ...
  ]
}
```

---

### POST /presentation/edit/slide

Edit a slide in an existing presentation.

**Content-Type:** `application/json`

**Request Body:**

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `presentation_id` | string | Yes | Target presentation ID |
| `edit_type` | string | Yes | INSERT, REGENERATE, or REMOVE |
| `position` | integer | Yes | Slide index (0-based, includes cover/TOC) |
| `prompt` | string | * | Content prompt (*required for INSERT/REGENERATE) |
| `verbosity` | string | No | Text density |
| `tone` | string | No | Content tone |
| `fetch_images` | boolean | No | Include stock images |
| `add_speaker_notes` | boolean | No | Generate speaker notes |
| `use_general_knowledge` | boolean | No | Use AI knowledge |
| `use_wording_from_document` | boolean | No | Use document wording |
| `use_document_images` | boolean | No | Use document images |
| `document_uuids` | string[] | No | Reference documents |

**Edit Types:**
- `INSERT` - Add a new generated slide at the position
- `REGENERATE` - Replace existing slide with new content
- `REMOVE` - Delete the slide (no credits consumed)

**Notes:**
- Cover and TOC slides cannot be edited
- INSERT and REGENERATE consume 1 API credit
- Position is absolute (0 = first slide including cover)

---

### POST /webhook/subscribe

Subscribe to completion notifications.

**Content-Type:** `application/json`

**Request Body:**
```json
{
  "url": "https://your-server.com/webhook"
}
```

**Webhook Payload:**
When a task completes, SlideSpeak sends a POST request:
```json
{
  "task_id": "abc123",
  "task_status": "SUCCESS",
  "request_id": "req123"
}
```

---

### DELETE /webhook/unsubscribe

Remove a webhook subscription.

**Content-Type:** `application/json`

**Request Body:**
```json
{
  "url": "https://your-server.com/webhook"
}
```

---

## Error Handling

**HTTP Status Codes:**
- `200` - Success
- `400` - Bad request (invalid parameters)
- `401` - Unauthorized (invalid API key)
- `404` - Not found
- `429` - Rate limited
- `500` - Server error

**Error Response:**
```json
{
  "error": "Error message",
  "detail": "Additional details"
}
```

---

## Rate Limits

Contact SlideSpeak for rate limit information based on your plan.

---

## Credits

- Presentation generation consumes credits based on slide count
- Slide editing (INSERT/REGENERATE) consumes 1 credit per operation
- REMOVE operations do not consume credits
- Document uploads do not consume credits


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "mve",
  "slug": "slidespeak",
  "displayName": "SlideSpeak",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769939639637,
    "commit": "https://github.com/clawdbot/skills/commit/504e036061b77848c9c8a2b4bdd495de48ddbf89"
  },
  "history": []
}
```

### scripts/slidespeak.mjs

```
#!/usr/bin/env node

/**
 * SlideSpeak API Helper Script
 *
 * A Node.js script for interacting with the SlideSpeak API.
 * Uses native fetch (Node 18+) - no dependencies required.
 * Handles async task polling automatically with configurable timeout.
 */

const API_BASE = 'https://api.slidespeak.co/api/v1';
const API_KEY = process.env.SLIDESPEAK_API_KEY;
const DEFAULT_TIMEOUT = 120000; // 120 seconds
const POLL_INTERVAL = 2000; // 2 seconds

// Helper to output JSON response
function output(success, data, error = null) {
  console.log(JSON.stringify(success ? { success: true, data } : { success: false, error }, null, 2));
  process.exit(success ? 0 : 1);
}

// Check API key
function checkApiKey() {
  if (!API_KEY) {
    output(false, null, 'SLIDESPEAK_API_KEY environment variable is not set');
  }
}

// Make API request
async function apiRequest(endpoint, options = {}) {
  const url = endpoint.startsWith('http') ? endpoint : `${API_BASE}${endpoint}`;
  const headers = {
    'X-API-Key': API_KEY,
    ...options.headers,
  };

  if (options.json) {
    headers['Content-Type'] = 'application/json';
    options.body = JSON.stringify(options.json);
    delete options.json;
  }

  const response = await fetch(url, { ...options, headers });

  if (!response.ok) {
    const text = await response.text();
    throw new Error(`API request failed (${response.status}): ${text}`);
  }

  return response.json();
}

// Poll task until completion
// Returns { complete: true, ...result } on success
// Returns { complete: false, task_id, message } on timeout (so caller can retry later)
async function pollTask(taskId, timeout = DEFAULT_TIMEOUT) {
  const startTime = Date.now();
  let pollCount = 0;
  let lastStatus = null;

  while (Date.now() - startTime < timeout) {
    pollCount++;
    const elapsed = Math.round((Date.now() - startTime) / 1000);
    process.stderr.write(`\rPolling task ${taskId.slice(0, 8)}... (${elapsed}s, attempt ${pollCount})`);

    const result = await apiRequest(`/task_status/${taskId}`);
    lastStatus = result.task_status;

    if (result.task_status === 'SUCCESS') {
      process.stderr.write('\n');
      return { complete: true, ...result };
    }

    if (result.task_status === 'FAILURE' || result.task_status === 'ERROR') {
      process.stderr.write('\n');
      throw new Error(`Task failed: ${result.task_result || result.task_info || 'Unknown error'}`);
    }

    // Still processing, wait before next poll
    await new Promise(resolve => setTimeout(resolve, POLL_INTERVAL));
  }

  process.stderr.write('\n');
  // Return task info instead of throwing, so the agent can poll later
  return {
    complete: false,
    task_id: taskId,
    task_status: lastStatus || 'STARTED',
    message: `Task still processing after ${timeout / 1000}s. Check status with: node scripts/slidespeak.mjs status ${taskId}`,
  };
}

// Parse command line arguments
function parseArgs(args) {
  const result = { _: [] };
  let i = 0;

  while (i < args.length) {
    const arg = args[i];

    if (arg.startsWith('--')) {
      const key = arg.slice(2);

      if (key.startsWith('no-')) {
        result[key.slice(3)] = false;
        i++;
      } else if (i + 1 < args.length && !args[i + 1].startsWith('--')) {
        result[key] = args[i + 1];
        i += 2;
      } else {
        result[key] = true;
        i++;
      }
    } else {
      result._.push(arg);
      i++;
    }
  }

  return result;
}

// Commands
const commands = {
  async me() {
    checkApiKey();
    const result = await apiRequest('/me');
    output(true, result);
  },

  async generate(args) {
    checkApiKey();

    const body = {};

    if (args.text) {
      body.plain_text = args.text;
    } else if (args.document) {
      body.document_uuids = [args.document];
    } else {
      output(false, null, 'Either --text or --document is required');
    }

    if (args.length) body.length = parseInt(args.length, 10);
    if (args.template) body.template = args.template;
    if (args.language) body.language = args.language;
    if (args.tone) body.tone = args.tone;
    if (args.verbosity) body.verbosity = args.verbosity;
    if (args.images === false) body.fetch_images = false;
    if (args.cover === false) body.include_cover = false;
    if (args.toc === false) body.include_table_of_contents = false;

    const result = await apiRequest('/presentation/generate', {
      method: 'POST',
      json: body,
    });

    // If --no-wait, return task_id immediately
    if (args.wait === false) {
      output(true, {
        task_id: result.task_id,
        message: `Task started. Check status with: node scripts/slidespeak.mjs status ${result.task_id}`,
      });
      return;
    }

    // Poll for completion
    const completed = await pollTask(result.task_id, parseInt(args.timeout, 10) || DEFAULT_TIMEOUT);
    output(true, completed);
  },

  async 'generate-slides'(args) {
    checkApiKey();

    if (!args.config) {
      output(false, null, '--config is required (path to JSON file)');
    }

    const fs = await import('fs');
    const configContent = fs.readFileSync(args.config, 'utf-8');
    const config = JSON.parse(configContent);

    const result = await apiRequest('/presentation/generate/slide-by-slide', {
      method: 'POST',
      json: config,
    });

    if (args.wait === false) {
      output(true, {
        task_id: result.task_id,
        message: `Task started. Check status with: node scripts/slidespeak.mjs status ${result.task_id}`,
      });
      return;
    }

    const completed = await pollTask(result.task_id, parseInt(args.timeout, 10) || DEFAULT_TIMEOUT);
    output(true, completed);
  },

  async upload(args) {
    checkApiKey();

    const filePath = args._[0];
    if (!filePath) {
      output(false, null, 'File path is required');
    }

    const fs = await import('fs');
    const path = await import('path');

    if (!fs.existsSync(filePath)) {
      output(false, null, `File not found: ${filePath}`);
    }

    const fileBuffer = fs.readFileSync(filePath);
    const fileName = path.basename(filePath);

    // Create form data manually for native fetch
    const boundary = '----FormBoundary' + Math.random().toString(36).slice(2);
    const bodyParts = [
      `--${boundary}`,
      `Content-Disposition: form-data; name="file"; filename="${fileName}"`,
      'Content-Type: application/octet-stream',
      '',
      fileBuffer.toString('binary'),
      `--${boundary}--`,
    ];

    const body = bodyParts.join('\r\n');

    const response = await fetch(`${API_BASE}/document/upload`, {
      method: 'POST',
      headers: {
        'X-API-Key': API_KEY,
        'Content-Type': `multipart/form-data; boundary=${boundary}`,
      },
      body: Buffer.from(body, 'binary'),
    });

    if (!response.ok) {
      const text = await response.text();
      throw new Error(`Upload failed (${response.status}): ${text}`);
    }

    const result = await response.json();

    if (args.wait === false) {
      output(true, {
        task_id: result.task_id,
        message: `Upload started. Check status with: node scripts/slidespeak.mjs status ${result.task_id}`,
      });
      return;
    }

    // Poll for completion
    const completed = await pollTask(result.task_id, parseInt(args.timeout, 10) || DEFAULT_TIMEOUT);
    output(true, completed);
  },

  async status(args) {
    checkApiKey();

    const taskId = args._[0];
    if (!taskId) {
      output(false, null, 'Task ID is required');
    }

    const result = await apiRequest(`/task_status/${taskId}`);
    output(true, result);
  },

  async download(args) {
    checkApiKey();

    const requestId = args._[0];
    if (!requestId) {
      output(false, null, 'Request ID is required');
    }

    const result = await apiRequest(`/presentation/download/${requestId}`);
    output(true, result);
  },

  async templates(args) {
    checkApiKey();

    const endpoint = args.branded ? '/presentation/templates/branded' : '/presentation/templates';
    const result = await apiRequest(endpoint);
    output(true, result);
  },

  async 'edit-slide'(args) {
    checkApiKey();

    if (!args['presentation-id']) {
      output(false, null, '--presentation-id is required');
    }
    if (!args.type) {
      output(false, null, '--type is required (INSERT, REGENERATE, or REMOVE)');
    }
    if (args.position === undefined) {
      output(false, null, '--position is required');
    }

    const editType = args.type.toUpperCase();
    if (!['INSERT', 'REGENERATE', 'REMOVE'].includes(editType)) {
      output(false, null, '--type must be INSERT, REGENERATE, or REMOVE');
    }

    if (editType !== 'REMOVE' && !args.prompt) {
      output(false, null, '--prompt is required for INSERT and REGENERATE');
    }

    const body = {
      presentation_id: args['presentation-id'],
      edit_type: editType,
      position: parseInt(args.position, 10),
    };

    if (args.prompt) body.prompt = args.prompt;
    if (args.verbosity) body.verbosity = args.verbosity;
    if (args.tone) body.tone = args.tone;
    if (args['speaker-notes']) body.add_speaker_notes = true;

    const result = await apiRequest('/presentation/edit/slide', {
      method: 'POST',
      json: body,
    });

    if (args.wait === false) {
      output(true, {
        task_id: result.task_id,
        message: `Edit started. Check status with: node scripts/slidespeak.mjs status ${result.task_id}`,
      });
      return;
    }

    const completed = await pollTask(result.task_id, parseInt(args.timeout, 10) || DEFAULT_TIMEOUT);
    output(true, completed);
  },

  async 'webhook-subscribe'(args) {
    checkApiKey();

    if (!args.url) {
      output(false, null, '--url is required');
    }

    const result = await apiRequest('/webhook/subscribe', {
      method: 'POST',
      json: { url: args.url },
    });
    output(true, result);
  },

  async 'webhook-unsubscribe'(args) {
    checkApiKey();

    if (!args.url) {
      output(false, null, '--url is required');
    }

    const result = await apiRequest('/webhook/unsubscribe', {
      method: 'DELETE',
      json: { url: args.url },
    });
    output(true, result);
  },

  help() {
    console.log(`
SlideSpeak API Helper

Usage: node slidespeak.mjs <command> [options]

Commands:
  me                          Get account info
  generate                    Generate a presentation (takes 30-60s)
    --text <text>             Topic or content (required if no --document)
    --document <uuid>         Document UUID (required if no --text)
    --length <n>              Number of slides (default: 10)
    --template <name>         Template name or ID
    --language <lang>         Output language
    --tone <tone>             casual, professional, funny, educational, sales_pitch
    --verbosity <level>       concise, standard, text-heavy
    --no-images               Disable stock images
    --no-cover                Exclude cover slide
    --no-toc                  Exclude table of contents
    --no-wait                 Return task_id immediately without waiting
    --timeout <ms>            Polling timeout (default: 120000)

  generate-slides             Generate slide-by-slide (takes 30-60s)
    --config <file>           Path to JSON config file
    --no-wait                 Return task_id immediately without waiting

  upload <file>               Upload a document
    --no-wait                 Return task_id immediately without waiting
    --timeout <ms>            Polling timeout

  status <task_id>            Check task status (use to poll incomplete tasks)

  download <request_id>       Get download URL

  templates                   List templates
    --branded                 List branded templates

  edit-slide                  Edit a slide
    --presentation-id <id>    Presentation ID (required)
    --type <type>             INSERT, REGENERATE, or REMOVE (required)
    --position <n>            Slide position (required)
    --prompt <text>           Content prompt (required for INSERT/REGENERATE)
    --verbosity <level>       concise, standard, text-heavy
    --tone <tone>             Tone for content
    --no-wait                 Return task_id immediately without waiting

  webhook-subscribe           Subscribe to webhooks
    --url <url>               Webhook URL (required)

  webhook-unsubscribe         Unsubscribe from webhooks
    --url <url>               Webhook URL (required)

  help                        Show this help

Environment:
  SLIDESPEAK_API_KEY          Your SlideSpeak API key (required)

Notes:
  - Generation takes 30-60 seconds. The script waits by default.
  - Use --no-wait to return immediately with a task_id.
  - Use 'status <task_id>' to check progress of incomplete tasks.
  - If a task times out, the response includes the task_id for later polling.
`);
    process.exit(0);
  },
};

// Main
async function main() {
  const args = parseArgs(process.argv.slice(2));
  const command = args._[0];
  args._ = args._.slice(1);

  if (!command || command === 'help' || args.help) {
    commands.help();
  }

  if (!commands[command]) {
    output(false, null, `Unknown command: ${command}. Run with 'help' for usage.`);
  }

  try {
    await commands[command](args);
  } catch (error) {
    output(false, null, error.message);
  }
}

main();
```

