---
name: wip-grok
version: 1.0.2
description: xAI Grok API. Search the web, search X, generate images, generate video.
homepage: https://github.com/wipcomputer/wip-grok
metadata:
  category: search,media
  api_base: https://api.x.ai/v1
  capabilities:
    - api
    - web-search
    - x-search
    - image-generation
    - image-editing
    - video-generation
  dependencies: []
  interface: REST
openclaw:
  emoji: "🔍"
  install:
    env:
      - XAI_API_KEY
author:
  name: Parker Todd Brooks
---

# wip-grok

xAI Grok API. Sensor (search) + Actuator (generate). All xAI functions in one tool.

## When to Use This Skill

### Sensor: Search

**Use search_web for:**
- Current information from websites, news, documentation
- Real-time data (stock prices, weather, recent events)
- Finding information from specific domains
- Verifying current facts

**Use search_x for:**
- What people are saying on X/Twitter about a topic
- Trending discussions and social sentiment
- Real-time reactions to events
- Posts from specific X handles/users

### Actuator: Generate

**Use generate_image for:**
- Creating images from text descriptions
- Generating multiple variations of a concept
- Creating images with specific aspect ratios

**Use edit_image for:**
- Modifying existing images with natural language
- Style transfer, color changes, adding/removing elements
- Combining up to 3 source images

**Use generate_video for:**
- Creating short video clips (1-15 seconds)
- Animating still images (image-to-video)
- Text-to-video generation

### Do NOT Use For

- Fetching a specific X post by URL (use wip-x fetch_post instead)
- Posting tweets (use wip-x post_tweet)
- Reading bookmarks (use wip-x get_bookmarks)
- Historical facts that won't change
- Mathematical calculations

## API Reference

### search_web(options)

```javascript
const result = await search_web({ query: "latest news about AI" });
// result: { content, citations, usage, raw_response }
```

Options: query (required), model, allowed_domains (max 5), excluded_domains (max 5), enable_image_understanding

### search_x(options)

```javascript
const result = await search_x({ query: "AI thoughts", allowed_x_handles: ["elonmusk"] });
```

Options: query (required), model, allowed_x_handles (max 10), excluded_x_handles (max 10), from_date, to_date, enable_image_understanding, enable_video_understanding

### generate_image(options)

```javascript
const result = await generate_image({ prompt: "a red cube", n: 1, aspect_ratio: "1:1" });
// result: { images: [{ url, revised_prompt }] }
```

Options: prompt (required), model, n (1-10), response_format ("url"|"b64_json"), aspect_ratio

Cost: $0.02 per image. URLs are temporary ... download promptly.

### edit_image(options)

```javascript
const result = await edit_image({ prompt: "make it blue", image: "https://..." });
```

Options: prompt (required), image (required, URL or file path or base64), model, n, response_format

Cost: $0.022 per image (input + output).

### generate_video(options)

```javascript
const { request_id } = await generate_video({ prompt: "sunset timelapse", duration: 10 });
const result = await wait_for_video({ request_id });
// result: { status: "completed", url: "https://..." }
```

Options: prompt (required), model, duration (1-15 sec), resolution ("480p"|"720p"), aspect_ratio, image (seed image URL)

Cost: $0.05/sec at 480p, $0.07/sec at 720p. URLs are temporary.

### poll_video(options) / wait_for_video(options)

Poll or wait for async video generation. wait_for_video is a convenience wrapper that polls until complete or timeout.

## Troubleshooting

### "XAI_API_KEY not found"
Set via environment or 1Password: `op://Agent Secrets/X API/api key`

### Slow search responses
Grok reasoning models can take 30-60+ seconds. This is normal.

### Temporary URLs
Image and video URLs expire. Download or process them immediately after receiving.

## API Documentation

- Web Search: https://docs.x.ai/developers/tools/web-search
- X Search: https://docs.x.ai/developers/tools/x-search
- Image Generation: https://docs.x.ai/docs/guides/image-generations
- Video Generation: https://docs.x.ai/docs/guides/video-generations

## [Additional Markdown]

### CHANGELOG.md

# Changelog



## 1.0.2 (2026-02-21)

Release.

## 1.0.1 (2026-02-21)

Release.

## 1.0.0 (2026-02-21)

Initial release. All xAI Grok API functions in one repo.

### Sensor (Search)
- `search_web` ... web search via Grok Responses API
- `search_x` ... X/Twitter search via Grok Responses API

### Actuator (Generate)
- `generate_image` ... text-to-image via Grok Imagine ($0.02/image)
- `edit_image` ... image editing with natural language (up to 3 source images)
- `generate_video` ... text-to-video and image-to-video (1-15 sec, 480p/720p)
- `poll_video` / `wait_for_video` ... async video status polling

### Interfaces
- CLI (`wip-grok`)
- MCP server (6 tools)
- ES module (importable)
- SKILL.md (agent instructions)

Ported search functions from grok-search v1.0.4 by Christopher Stanley (ClawHub).

### README.md

###### WIP Computer
# wip-grok

xAI Grok API. Search the web, search X, generate images, generate video. All from one module.

**Sensor:** search_web, search_x ... turns questions into knowledge.
**Actuator:** generate_image, edit_image, generate_video ... turns prompts into media.

Zero dependencies. Four interfaces: CLI, Module, MCP Server, Skill.

## Install

Open your AI coding tool and say:

```
Clone wipcomputer/wip-grok and read the README and SKILL.md.
Then explain to me:
1. What is this tool?
2. What does it do?
3. What would it change or fix in our current system?

Then ask me if I have more questions, or if I want you to integrate it into our system.
```

Your agent will read the repo, explain the tool, and walk you through integration interactively.

### API Key

Get your xAI API key from https://console.x.ai/

The tool resolves your key automatically:

1. **1Password** (preferred) ... `op://Agent Secrets/X API/api key`. No env vars needed.
2. **Environment variable** ... `export XAI_API_KEY="your-key"` as a fallback.

## Usage

### CLI

```bash
# Search (sensor)
wip-grok search-web "latest AI regulation developments"
wip-grok search-x "what people are saying about OpenAI"
wip-grok search-x "AI thoughts" --handles=elonmusk,kaboré --from=2026-01-01

# Image generation (actuator)
wip-grok imagine "a cat in space, photorealistic" --output=cat.png
wip-grok imagine "minimalist logo" --aspect=16:9 --n=4

# Image editing (actuator)
wip-grok edit "make the sky purple" --image=photo.jpg --output=edited.jpg

# Video generation (actuator)
wip-grok video "a sunset timelapse over the ocean" --duration=10 --resolution=720p --wait
wip-grok video "animate this image" --image=photo.jpg --output=animated.mp4

# Check video status
wip-grok video-status abc123
```

### As a Module

```javascript
import { search_web, search_x, generate_image, generate_video, wait_for_video } from '@wipcomputer/wip-grok';

// Sensor: search
const web = await search_web({ query: "UN climate summit" });
console.log(web.content);
console.log(web.citations);

const x = await search_x({
  query: "AI regulation",
  allowed_x_handles: ["elonmusk"],
  from_date: "2026-01-01",
});

// Actuator: generate
const img = await generate_image({ prompt: "a red cube on white", aspect_ratio: "1:1" });
console.log(img.images[0].url);

const vid = await generate_video({ prompt: "spinning globe", duration: 5 });
const result = await wait_for_video({ request_id: vid.request_id });
console.log(result.url);
```

### MCP Server

Add to your `.mcp.json`:

```json
{
  "wip-grok": {
    "command": "node",
    "args": ["/path/to/wip-grok/mcp-server.mjs"]
  }
}
```

Exposes 6 tools: grok_search_web, grok_search_x, grok_imagine, grok_edit_image, grok_generate_video, grok_poll_video.

## Functions

### Sensor (Search)

| Function | What | Endpoint |
|----------|------|----------|
| `search_web` | Web search via Grok | POST /v1/responses (web_search tool) |
| `search_x` | X/Twitter search via Grok | POST /v1/responses (x_search tool) |

### Actuator (Generate)

| Function | What | Endpoint | Cost |
|----------|------|----------|------|
| `generate_image` | Text to image | POST /v1/images/generations | $0.02/image |
| `edit_image` | Edit image with text | POST /v1/images/edits | $0.022/image |
| `generate_video` | Text/image to video | POST /v1/video/generations | $0.05-0.07/sec |
| `poll_video` | Check video status | GET /v1/video/generations/:id | free |
| `wait_for_video` | Poll until complete | (convenience wrapper) | free |

## Attribution

Search functions ported from [castanley/grok v1.0.3](https://clawhub.ai/castanley/grok) by Christopher Stanley on [ClawHub](https://clawhub.ai).

---

## License

MIT

Built by Parker Todd Brooks, with Claude Code and Lēsa (OpenClaw).


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "parkertoddbrooks",
  "slug": "wip-grok",
  "displayName": "Wip Grok",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1771700110011,
    "commit": "https://github.com/openclaw/skills/commit/fe23a79f8f26978995b2710dc39d23ec082e4f51"
  },
  "history": []
}
```

### cli.mjs

```
#!/usr/bin/env node
// wip-grok/cli.mjs
// Thin CLI wrapper. argv -> core -> stdout.

import { writeFileSync } from 'node:fs';
import {
  search_web, search_x,
  generate_image, edit_image,
  generate_video, poll_video, wait_for_video,
} from './core.mjs';

const args = process.argv.slice(2);
const command = args[0];

function getFlag(name) {
  const prefix = `--${name}=`;
  const arg = args.find(a => a.startsWith(prefix));
  return arg ? arg.slice(prefix.length) : null;
}

function getPositional(index) {
  // Skip flags, return nth non-flag arg after command
  const positionals = args.slice(1).filter(a => !a.startsWith('--'));
  return positionals[index] || null;
}

function usage() {
  console.error(`wip-grok - xAI Grok API. Sensor (search) + Actuator (generate).

Usage:
  wip-grok search-web "query" [--domains=a.com,b.com] [--exclude=x.com]
  wip-grok search-x "query" [--handles=user1,user2] [--from=2026-01-01] [--to=2026-02-20]
  wip-grok imagine "prompt" [--output=file.png] [--n=1] [--aspect=16:9]
  wip-grok edit "prompt" --image=source.png [--output=out.png]
  wip-grok video "prompt" [--duration=10] [--resolution=720p] [--output=out.mp4]
  wip-grok video-status <request_id>

Environment:
  XAI_API_KEY    xAI API key (or use 1Password: op://Agent Secrets/X API/api key)
`);
  process.exit(1);
}

async function main() {
  if (!command) usage();

  try {
    switch (command) {
      case 'search-web': {
        const query = getPositional(0);
        if (!query) { console.error('Error: query required'); usage(); }
        const opts = { query };
        const domains = getFlag('domains');
        const exclude = getFlag('exclude');
        if (domains) opts.allowed_domains = domains.split(',');
        if (exclude) opts.excluded_domains = exclude.split(',');

        const result = await search_web(opts);
        console.log(result.content);
        if (result.citations?.length) {
          console.log('\nSources:');
          result.citations.forEach((c, i) => console.log(`  ${i + 1}. ${c.title || 'Untitled'} - ${c.url || ''}`));
        }
        break;
      }

      case 'search-x': {
        const query = getPositional(0);
        if (!query) { console.error('Error: query required'); usage(); }
        const opts = { query };
        const handles = getFlag('handles');
        const from = getFlag('from');
        const to = getFlag('to');
        if (handles) opts.allowed_x_handles = handles.split(',');
        if (from) opts.from_date = from;
        if (to) opts.to_date = to;

        const result = await search_x(opts);
        console.log(result.content);
        if (result.citations?.length) {
          console.log('\nSources:');
          result.citations.forEach((c, i) => console.log(`  ${i + 1}. ${c.title || 'Untitled'} - ${c.url || ''}`));
        }
        break;
      }

      case 'imagine': {
        const prompt = getPositional(0);
        if (!prompt) { console.error('Error: prompt required'); usage(); }
        const opts = { prompt };
        const n = getFlag('n');
        const aspect = getFlag('aspect');
        const output = getFlag('output');
        if (n) opts.n = parseInt(n, 10);
        if (aspect) opts.aspect_ratio = aspect;

        const result = await generate_image(opts);
        for (const img of result.images) {
          if (output && img.url) {
            const res = await fetch(img.url);
            const buf = Buffer.from(await res.arrayBuffer());
            writeFileSync(output, buf);
            console.log(`Saved to ${output}`);
          } else {
            console.log(img.url || '[base64 data]');
          }
          if (img.revised_prompt) console.log(`Revised prompt: ${img.revised_prompt}`);
        }
        break;
      }

      case 'edit': {
        const prompt = getPositional(0);
        const image = getFlag('image');
        if (!prompt) { console.error('Error: prompt required'); usage(); }
        if (!image) { console.error('Error: --image required'); usage(); }
        const output = getFlag('output');

        const result = await edit_image({ prompt, image });
        for (const img of result.images) {
          if (output && img.url) {
            const res = await fetch(img.url);
            const buf = Buffer.from(await res.arrayBuffer());
            writeFileSync(output, buf);
            console.log(`Saved to ${output}`);
          } else {
            console.log(img.url || '[base64 data]');
          }
        }
        break;
      }

      case 'video': {
        const prompt = getPositional(0);
        if (!prompt) { console.error('Error: prompt required'); usage(); }
        const opts = { prompt };
        const duration = getFlag('duration');
        const resolution = getFlag('resolution');
        const aspect = getFlag('aspect');
        const image = getFlag('image');
        const output = getFlag('output');
        const wait = args.includes('--wait');
        if (duration) opts.duration = parseInt(duration, 10);
        if (resolution) opts.resolution = resolution;
        if (aspect) opts.aspect_ratio = aspect;
        if (image) opts.image = image;

        const result = await generate_video(opts);
        console.log(`Video generation started. Request ID: ${result.request_id}`);

        if (wait || output) {
          console.log('Waiting for completion...');
          const video = await wait_for_video({ request_id: result.request_id });
          console.log(`Status: ${video.status}`);
          if (video.url) {
            if (output) {
              const res = await fetch(video.url);
              const buf = Buffer.from(await res.arrayBuffer());
              writeFileSync(output, buf);
              console.log(`Saved to ${output}`);
            } else {
              console.log(`URL: ${video.url}`);
            }
          }
        } else {
          console.log(`Check status: wip-grok video-status ${result.request_id}`);
        }
        break;
      }

      case 'video-status': {
        const request_id = getPositional(0);
        if (!request_id) { console.error('Error: request_id required'); usage(); }
        const result = await poll_video({ request_id });
        console.log(JSON.stringify(result, null, 2));
        break;
      }

      default:
        console.error(`Unknown command: ${command}`);
        usage();
    }
  } catch (error) {
    console.error(`Error: ${error.message}`);
    process.exit(1);
  }
}

main();
```

### core.mjs

```
// wip-grok/core.mjs
// All xAI API functions. Sensor (search) + Actuator (generate).
// Zero dependencies. Pure logic.

import { execSync } from 'node:child_process';
import { readFileSync } from 'node:fs';

// ── Models ──

export const MODELS = {
  search: 'grok-4-1-fast-reasoning',
  image: 'grok-imagine-image',
  video: 'grok-imagine-video',
};

const API_BASE = 'https://api.x.ai/v1';

// ── Auth ──

/**
 * Resolve xAI API key: env var first, then 1Password.
 * Caches the result in process.env for subsequent calls.
 */
export function resolveApiKey() {
  if (process.env.XAI_API_KEY) return process.env.XAI_API_KEY;

  try {
    const key = execSync('op read "op://Agent Secrets/X API/api key"', {
      stdio: ['pipe', 'pipe', 'pipe'],
      timeout: 10000,
    }).toString().trim();
    if (key) {
      process.env.XAI_API_KEY = key;
      return key;
    }
  } catch {
    // 1Password not available
  }

  throw new Error(
    'XAI_API_KEY not found. Set it via:\n' +
    '  1. 1Password: op item edit "X API" --vault "Agent Secrets" "api key=your-key"\n' +
    '  2. Environment: export XAI_API_KEY="your-key"\n' +
    '  Get your key from https://console.x.ai/'
  );
}

function headers() {
  return {
    'Content-Type': 'application/json',
    'Authorization': `Bearer ${resolveApiKey()}`,
  };
}

// ── Sensor: Search ──

/**
 * Search the web using xAI's Grok API.
 * @param {Object} options
 * @param {string} options.query - Search query (required)
 * @param {string} [options.model] - Grok model (default: grok-4-1-fast-reasoning)
 * @param {string[]} [options.allowed_domains] - Restrict to these domains (max 5)
 * @param {string[]} [options.excluded_domains] - Exclude these domains (max 5)
 * @param {boolean} [options.enable_image_understanding] - Analyze images in results
 * @returns {Promise<Object>} { content, citations, usage, raw_response }
 */
export async function search_web(options) {
  const {
    query,
    model = MODELS.search,
    allowed_domains = null,
    excluded_domains = null,
    enable_image_understanding = false,
  } = options;

  if (allowed_domains && allowed_domains.length > 5) throw new Error('Maximum 5 allowed_domains');
  if (excluded_domains && excluded_domains.length > 5) throw new Error('Maximum 5 excluded_domains');
  if (allowed_domains && excluded_domains) throw new Error('Cannot use both allowed_domains and excluded_domains');

  const tool = { type: 'web_search' };
  if (allowed_domains) tool.allowed_domains = allowed_domains;
  if (excluded_domains) tool.excluded_domains = excluded_domains;
  if (enable_image_understanding) tool.enable_image_understanding = true;

  const response = await fetch(`${API_BASE}/responses`, {
    method: 'POST',
    headers: headers(),
    body: JSON.stringify({
      model,
      input: [{ role: 'user', content: query }],
      tools: [tool],
    }),
  });

  if (!response.ok) {
    const error = await response.json().catch(() => ({}));
    throw new Error(`API Error: ${error.error?.message || response.statusText}`);
  }

  const data = await response.json();
  const output = data.output || [];
  const lastMessage = output[output.length - 1] || {};

  return {
    content: lastMessage.content || '',
    citations: data.citations || [],
    usage: data.usage || {},
    raw_response: data,
  };
}

/**
 * Search X (Twitter) using xAI's Grok API.
 * @param {Object} options
 * @param {string} options.query - Search query (required)
 * @param {string} [options.model] - Grok model
 * @param {string[]} [options.allowed_x_handles] - Only search these handles (max 10, no @)
 * @param {string[]} [options.excluded_x_handles] - Exclude these handles (max 10, no @)
 * @param {string} [options.from_date] - Start date (YYYY-MM-DD)
 * @param {string} [options.to_date] - End date (YYYY-MM-DD)
 * @param {boolean} [options.enable_image_understanding] - Analyze images
 * @param {boolean} [options.enable_video_understanding] - Analyze videos
 * @returns {Promise<Object>} { content, citations, usage, raw_response }
 */
export async function search_x(options) {
  const {
    query,
    model = MODELS.search,
    allowed_x_handles = null,
    excluded_x_handles = null,
    from_date = null,
    to_date = null,
    enable_image_understanding = false,
    enable_video_understanding = false,
  } = options;

  if (allowed_x_handles && allowed_x_handles.length > 10) throw new Error('Maximum 10 allowed_x_handles');
  if (excluded_x_handles && excluded_x_handles.length > 10) throw new Error('Maximum 10 excluded_x_handles');
  if (allowed_x_handles && excluded_x_handles) throw new Error('Cannot use both allowed_x_handles and excluded_x_handles');

  const tool = { type: 'x_search' };
  if (allowed_x_handles) tool.allowed_x_handles = allowed_x_handles;
  if (excluded_x_handles) tool.excluded_x_handles = excluded_x_handles;
  if (from_date) tool.from_date = from_date;
  if (to_date) tool.to_date = to_date;
  if (enable_image_understanding) tool.enable_image_understanding = true;
  if (enable_video_understanding) tool.enable_video_understanding = true;

  const response = await fetch(`${API_BASE}/responses`, {
    method: 'POST',
    headers: headers(),
    body: JSON.stringify({
      model,
      input: [{ role: 'user', content: query }],
      tools: [tool],
    }),
  });

  if (!response.ok) {
    const error = await response.json().catch(() => ({}));
    throw new Error(`API Error: ${error.error?.message || response.statusText}`);
  }

  const data = await response.json();
  const output = data.output || [];
  const lastMessage = output[output.length - 1] || {};

  return {
    content: lastMessage.content || '',
    citations: data.citations || [],
    usage: data.usage || {},
    raw_response: data,
  };
}

// ── Actuator: Image Generation ──

/**
 * Generate images from text using Grok Imagine.
 * @param {Object} options
 * @param {string} options.prompt - Text description (required, max 8000 chars)
 * @param {string} [options.model] - Model (default: grok-imagine-image)
 * @param {number} [options.n] - Number of images (1-10, default: 1)
 * @param {string} [options.response_format] - "url" or "b64_json" (default: "url")
 * @param {string} [options.aspect_ratio] - e.g. "1:1", "16:9", "9:16", "4:3"
 * @returns {Promise<Object>} { images: [{ url, b64_json?, revised_prompt }] }
 */
export async function generate_image(options) {
  const {
    prompt,
    model = MODELS.image,
    n = 1,
    response_format = 'url',
    aspect_ratio = null,
  } = options;

  if (!prompt) throw new Error('prompt is required');
  if (n < 1 || n > 10) throw new Error('n must be 1-10');

  const body = { model, prompt, n, response_format };
  if (aspect_ratio) body.aspect_ratio = aspect_ratio;

  const response = await fetch(`${API_BASE}/images/generations`, {
    method: 'POST',
    headers: headers(),
    body: JSON.stringify(body),
  });

  if (!response.ok) {
    const error = await response.json().catch(() => ({}));
    throw new Error(`API Error: ${error.error?.message || response.statusText}`);
  }

  const data = await response.json();
  return {
    images: (data.data || []).map(img => ({
      url: img.url || null,
      b64_json: img.b64_json || null,
      revised_prompt: img.revised_prompt || null,
    })),
  };
}

/**
 * Edit images using natural language with Grok Imagine.
 * @param {Object} options
 * @param {string} options.prompt - Edit instruction (required)
 * @param {string|string[]} options.image - Image URL(s) or base64 data URI(s). Up to 3.
 * @param {string} [options.model] - Model (default: grok-imagine-image)
 * @param {number} [options.n] - Number of outputs (1-10, default: 1)
 * @param {string} [options.response_format] - "url" or "b64_json"
 * @returns {Promise<Object>} { images: [{ url, b64_json?, revised_prompt }] }
 */
export async function edit_image(options) {
  const {
    prompt,
    image,
    model = MODELS.image,
    n = 1,
    response_format = 'url',
  } = options;

  if (!prompt) throw new Error('prompt is required');
  if (!image) throw new Error('image is required (URL or base64 data URI)');

  const images = Array.isArray(image) ? image : [image];
  if (images.length > 3) throw new Error('Maximum 3 source images');

  // Build input with image(s) + text prompt
  const content = [];
  for (const img of images) {
    // If it looks like a file path, read and base64 encode
    let imageUrl = img;
    if (!img.startsWith('http') && !img.startsWith('data:')) {
      const data = readFileSync(img);
      const ext = img.split('.').pop().toLowerCase();
      const mime = ext === 'png' ? 'image/png' : ext === 'webp' ? 'image/webp' : 'image/jpeg';
      imageUrl = `data:${mime};base64,${data.toString('base64')}`;
    }
    content.push({ type: 'image_url', image_url: { url: imageUrl } });
  }
  content.push({ type: 'text', text: prompt });

  const response = await fetch(`${API_BASE}/images/edits`, {
    method: 'POST',
    headers: headers(),
    body: JSON.stringify({
      model,
      image: images[0],
      prompt,
      n,
      response_format,
    }),
  });

  if (!response.ok) {
    const error = await response.json().catch(() => ({}));
    throw new Error(`API Error: ${error.error?.message || response.statusText}`);
  }

  const data = await response.json();
  return {
    images: (data.data || []).map(img => ({
      url: img.url || null,
      b64_json: img.b64_json || null,
      revised_prompt: img.revised_prompt || null,
    })),
  };
}

// ── Actuator: Video Generation ──

/**
 * Start async video generation with Grok Imagine.
 * @param {Object} options
 * @param {string} options.prompt - Text description (required)
 * @param {string} [options.model] - Model (default: grok-imagine-video)
 * @param {number} [options.duration] - Duration in seconds (1-15, default: 5)
 * @param {string} [options.resolution] - "480p" or "720p" (default: "720p")
 * @param {string} [options.aspect_ratio] - e.g. "16:9", "9:16", "1:1"
 * @param {string} [options.image] - Seed image URL for image-to-video
 * @returns {Promise<Object>} { request_id }
 */
export async function generate_video(options) {
  const {
    prompt,
    model = MODELS.video,
    duration = 5,
    resolution = '720p',
    aspect_ratio = null,
    image = null,
  } = options;

  if (!prompt) throw new Error('prompt is required');
  if (duration < 1 || duration > 15) throw new Error('duration must be 1-15 seconds');

  const body = { model, prompt, duration, resolution };
  if (aspect_ratio) body.aspect_ratio = aspect_ratio;
  if (image) body.image_url = image;

  const response = await fetch(`${API_BASE}/video/generations`, {
    method: 'POST',
    headers: headers(),
    body: JSON.stringify(body),
  });

  if (!response.ok) {
    const error = await response.json().catch(() => ({}));
    throw new Error(`API Error: ${error.error?.message || response.statusText}`);
  }

  const data = await response.json();
  return { request_id: data.request_id || data.id };
}

/**
 * Poll for video generation status.
 * @param {Object} options
 * @param {string} options.request_id - The request ID from generate_video
 * @returns {Promise<Object>} { status, url?, duration?, error? }
 */
export async function poll_video(options) {
  const { request_id } = options;
  if (!request_id) throw new Error('request_id is required');

  const response = await fetch(`${API_BASE}/video/generations/${request_id}`, {
    method: 'GET',
    headers: headers(),
  });

  if (!response.ok) {
    const error = await response.json().catch(() => ({}));
    throw new Error(`API Error: ${error.error?.message || response.statusText}`);
  }

  const data = await response.json();
  return {
    status: data.state || data.status || 'unknown',
    url: data.video_url || data.url || null,
    duration: data.duration || null,
    error: data.error || null,
  };
}

/**
 * Wait for video generation to complete (convenience wrapper).
 * @param {Object} options
 * @param {string} options.request_id - The request ID
 * @param {number} [options.interval_ms] - Poll interval (default: 5000)
 * @param {number} [options.timeout_ms] - Max wait time (default: 300000 = 5 min)
 * @returns {Promise<Object>} { status, url?, duration?, error? }
 */
export async function wait_for_video(options) {
  const {
    request_id,
    interval_ms = 5000,
    timeout_ms = 300000,
  } = options;

  const start = Date.now();
  while (Date.now() - start < timeout_ms) {
    const result = await poll_video({ request_id });
    if (result.status === 'completed' || result.status === 'succeeded') return result;
    if (result.status === 'failed') throw new Error(`Video generation failed: ${result.error || 'unknown error'}`);
    await new Promise(r => setTimeout(r, interval_ms));
  }

  throw new Error(`Video generation timed out after ${timeout_ms}ms`);
}
```

### mcp-server.mjs

```
#!/usr/bin/env node
// wip-grok/mcp-server.mjs
// MCP server exposing all xAI Grok functions as tools.
// Registered via .mcp.json. Wraps core.mjs.

import { Server } from '@modelcontextprotocol/sdk/server/index.js';
import { StdioServerTransport } from '@modelcontextprotocol/sdk/server/stdio.js';
import { CallToolRequestSchema, ListToolsRequestSchema } from '@modelcontextprotocol/sdk/types.js';
import {
  search_web, search_x,
  generate_image, edit_image,
  generate_video, poll_video,
} from './core.mjs';

const server = new Server(
  { name: 'wip-grok', version: '1.0.0' },
  { capabilities: { tools: {} } }
);

// ── Tool Definitions ──

server.setRequestHandler(ListToolsRequestSchema, async () => ({
  tools: [
    {
      name: 'grok_search_web',
      description: 'Search the web using xAI Grok. Returns AI-synthesized answer with citations. Use for current events, documentation, real-time data.',
      inputSchema: {
        type: 'object',
        properties: {
          query: { type: 'string', description: 'Search query' },
          allowed_domains: { type: 'array', items: { type: 'string' }, description: 'Restrict to these domains (max 5)' },
          excluded_domains: { type: 'array', items: { type: 'string' }, description: 'Exclude these domains (max 5)' },
        },
        required: ['query'],
      },
    },
    {
      name: 'grok_search_x',
      description: 'Search X (Twitter) using xAI Grok. Returns AI-synthesized summary of what people are saying. Use for social sentiment, trending discussions.',
      inputSchema: {
        type: 'object',
        properties: {
          query: { type: 'string', description: 'Search query' },
          allowed_x_handles: { type: 'array', items: { type: 'string' }, description: 'Only these accounts (max 10, no @)' },
          excluded_x_handles: { type: 'array', items: { type: 'string' }, description: 'Exclude these accounts (max 10, no @)' },
          from_date: { type: 'string', description: 'Start date (YYYY-MM-DD)' },
          to_date: { type: 'string', description: 'End date (YYYY-MM-DD)' },
        },
        required: ['query'],
      },
    },
    {
      name: 'grok_imagine',
      description: 'Generate images from text using Grok Imagine. $0.02/image. Returns temporary URL (download promptly).',
      inputSchema: {
        type: 'object',
        properties: {
          prompt: { type: 'string', description: 'Text description of desired image (max 8000 chars)' },
          n: { type: 'number', description: 'Number of images (1-10, default: 1)' },
          aspect_ratio: { type: 'string', description: 'Aspect ratio: 1:1, 16:9, 9:16, 4:3, 3:2, etc.' },
          response_format: { type: 'string', description: '"url" or "b64_json" (default: "url")' },
        },
        required: ['prompt'],
      },
    },
    {
      name: 'grok_edit_image',
      description: 'Edit images using natural language with Grok Imagine. Provide source image URL and edit instruction.',
      inputSchema: {
        type: 'object',
        properties: {
          prompt: { type: 'string', description: 'Edit instruction' },
          image: { type: 'string', description: 'Source image URL or base64 data URI' },
        },
        required: ['prompt', 'image'],
      },
    },
    {
      name: 'grok_generate_video',
      description: 'Start async video generation with Grok Imagine. Returns request_id. Use grok_poll_video to check status. 1-15 seconds, 480p or 720p.',
      inputSchema: {
        type: 'object',
        properties: {
          prompt: { type: 'string', description: 'Text description of desired video' },
          duration: { type: 'number', description: 'Duration in seconds (1-15, default: 5)' },
          resolution: { type: 'string', description: '"480p" or "720p" (default: "720p")' },
          aspect_ratio: { type: 'string', description: 'Aspect ratio: 16:9, 9:16, 1:1, etc.' },
          image: { type: 'string', description: 'Seed image URL for image-to-video (optional)' },
        },
        required: ['prompt'],
      },
    },
    {
      name: 'grok_poll_video',
      description: 'Check status of a video generation request. Returns status, video URL when complete.',
      inputSchema: {
        type: 'object',
        properties: {
          request_id: { type: 'string', description: 'Request ID from grok_generate_video' },
        },
        required: ['request_id'],
      },
    },
  ],
}));

// ── Tool Handlers ──

server.setRequestHandler(CallToolRequestSchema, async (request) => {
  const { name, arguments: params } = request.params;

  try {
    let result;

    switch (name) {
      case 'grok_search_web':
        result = await search_web(params);
        return { content: [{ type: 'text', text: result.content + (result.citations?.length
          ? '\n\nSources:\n' + result.citations.map((c, i) => `${i + 1}. ${c.title || 'Untitled'} - ${c.url || ''}`).join('\n')
          : '') }] };

      case 'grok_search_x':
        result = await search_x(params);
        return { content: [{ type: 'text', text: result.content + (result.citations?.length
          ? '\n\nSources:\n' + result.citations.map((c, i) => `${i + 1}. ${c.title || 'Untitled'} - ${c.url || ''}`).join('\n')
          : '') }] };

      case 'grok_imagine':
        result = await generate_image(params);
        return { content: [{ type: 'text', text: JSON.stringify(result, null, 2) }] };

      case 'grok_edit_image':
        result = await edit_image(params);
        return { content: [{ type: 'text', text: JSON.stringify(result, null, 2) }] };

      case 'grok_generate_video':
        result = await generate_video(params);
        return { content: [{ type: 'text', text: JSON.stringify(result, null, 2) }] };

      case 'grok_poll_video':
        result = await poll_video(params);
        return { content: [{ type: 'text', text: JSON.stringify(result, null, 2) }] };

      default:
        return { content: [{ type: 'text', text: `Unknown tool: ${name}` }], isError: true };
    }
  } catch (error) {
    return { content: [{ type: 'text', text: `Error: ${error.message}` }], isError: true };
  }
});

// ── Start ──

const transport = new StdioServerTransport();
await server.connect(transport);
```

### package.json

```json
{
  "name": "@wipcomputer/wip-grok",
  "version": "1.0.2",
  "type": "module",
  "description": "xAI Grok API. Search the web, search X, generate images, generate video.",
  "main": "core.mjs",
  "exports": {
    ".": "./core.mjs",
    "./cli": "./cli.mjs"
  },
  "bin": {
    "wip-grok": "./cli.mjs"
  },
  "scripts": {
    "test": "node cli.mjs"
  },
  "keywords": [
    "xai",
    "grok",
    "grok-imagine",
    "search",
    "image-generation",
    "video-generation",
    "x-search",
    "web-search",
    "sensor",
    "actuator",
    "agent-native",
    "claude-code",
    "openclaw"
  ],
  "author": "Parker Todd Brooks",
  "license": "MIT",
  "repository": {
    "type": "git",
    "url": "git+https://github.com/wipcomputer/wip-grok.git"
  }
}
```

