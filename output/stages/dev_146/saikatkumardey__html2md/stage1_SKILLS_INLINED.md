---
name: html2md
description: Convert HTML pages to clean, agent-friendly markdown using Readability + Turndown. Strips navigation, ads, footers, cookie banners, social CTAs. Supports URL fetch, local files, stdin, token budgeting, and output flags. Ideal for research tasks, content extraction, and web scraping in agent workflows.
---

# html2md

Aggressive HTML-to-markdown converter for AI agents. Mozilla Readability isolates main content, Turndown converts to markdown, then heavy post-processing strips remaining noise.

> Full flag reference and advanced examples: `references/usage.md`

## Setup

```bash
cd <skill-dir>/scripts
npm install
npm link        # makes `html2md` globally available
```

Requires Node.js 22+.

## Quick Start

```bash
html2md https://example.com                    # fetch + convert
html2md --file page.html                       # local HTML file
cat page.html | html2md --stdin                # pipe from stdin
html2md --max-tokens 2000 https://example.com  # budget-aware truncation
html2md --no-links https://example.com         # strip hrefs, keep text
html2md --json https://example.com             # JSON: {title, url, markdown, tokens}
```

## Key Features

- **Readability extraction** — kills navbars, sidebars, ads, cookie banners. Falls back to cleaned `<body>` when Readability returns too little (e.g. HN's table layout).
- **Token budgeting** — `--max-tokens N` keeps all headings, fills remaining budget in document order, appends `[truncated — N more tokens]`. Uses 1 token ≈ 4 chars heuristic.
- **Post-processing** — strips HTML comments, zero-width chars, social CTAs, breadcrumbs, empty headings, collapses excess blank lines.
- **Error handling** — bad URLs, timeouts (15s), non-HTML content, missing files all exit code 1 with descriptive stderr.
- **Output modes** — plain markdown or `--json` for programmatic use.

## When to Use vs `web_fetch`

| Use `html2md` when | Use `web_fetch` when |
|-------------------|---------------------|
| Reading pages in cron jobs / sub-agents | Quick one-off fetch in main session |
| Token budget matters (`--max-tokens`) | Page is a JSON/XML API endpoint |
| Heavy nav/ads/footers to strip | JS rendering not needed |
| Need JSON output | Simple pages |

## Security Considerations

html2md fetches URLs and reads local files — that's its job. If you're passing untrusted input:

- **URL fetching**: the tool will fetch whatever URL it's given. Don't pass user-controlled URLs without validation if your threat model includes SSRF.
- **File reading**: `--file` reads any path the process can access. In agent workflows, the agent controls the path — this is equivalent to the agent using `cat`.
- **No shell execution**: the tool itself never spawns shells or runs commands. When calling from scripts, use `execFileSync` (not `execSync`) to avoid shell injection.
- **No data exfiltration**: output goes to stdout only. No network requests beyond the single URL fetch. No telemetry, no analytics, no phone-home.
- **Dependencies**: jsdom (Mozilla DOM implementation), Readability (Mozilla content extractor), Turndown (HTML→markdown). All widely audited, open source libraries.

## Examples

```bash
# Read a Paul Graham essay within 2000 tokens
html2md --max-tokens 2000 https://paulgraham.com/greatwork.html

# HN front page as clean text, no link noise
html2md --no-links --no-images https://news.ycombinator.com

# Get token count before committing
html2md --json https://example.com | jq .tokens

# Pipe to file
html2md https://docs.example.com/api > api-docs.md
```

## [Additional Markdown]

### references/usage.md

# html2md — Full Usage Reference

## Synopsis

```
html2md [options] <url>
html2md [options] --file <path>
html2md [options] --stdin
```

## Flags

| Flag | Argument | Description |
|------|----------|-------------|
| `--max-tokens N` | integer | Budget-aware truncation. Keeps all headings + fills remaining budget in document order. Appends `[truncated — N more tokens]` note. |
| `--no-links` | — | Strip all hyperlink URLs; keep link text as plain text. |
| `--no-images` | — | Remove all image references entirely (including alt text). |
| `--no-tables` | — | Convert HTML tables to bullet lists (one `- cell` per cell). |
| `--json` | — | Output JSON: `{ title, url, markdown, tokens }`. Useful for programmatic use. |
| `--file <path>` | file path | Read a local HTML file instead of fetching a URL. |
| `--stdin` | — | Read HTML from stdin (pipe). |
| `--help`, `-h` | — | Show usage. |

## How It Works

### Two-Pass Extraction

1. **Mozilla Readability** isolates the main article content — eliminates navbars, sidebars, ads, cookie banners, footers, social widgets.
2. **Body fallback** — if Readability returns < 30 words (e.g. HN's table layout), falls back to cleaned `<body>` with noise elements removed via CSS selectors.

### Post-Processing Pipeline

After Turndown converts HTML → markdown:
- Strips HTML comments `<!-- ... -->`
- Removes empty markdown links `[](url)`
- Removes zero-width chars, soft hyphens, NBSP
- Filters social CTAs (share, subscribe, follow us, etc.)
- Strips breadcrumb lines (e.g. `Home › Blog › Article`)
- Removes empty headings
- Collapses 3+ blank lines → 2
- Trims trailing whitespace

### Token Budget Algorithm (`--max-tokens N`)

Uses 1 token ≈ 4 chars heuristic.

1. Collects all heading lines (`# H1`, `## H2`, etc.)
2. Puts headings at top (they get priority)
3. Fills remaining budget with body lines in document order
4. Appends `[truncated — X more tokens]` if content was cut

This means you always get the document structure even on tight budgets.

## Input Modes

### URL (default)
```bash
html2md https://example.com
```
- 15-second timeout
- Follows redirects
- Sets a descriptive User-Agent
- Errors on non-2xx status codes
- Errors on non-HTML content types

### Local file
```bash
html2md --file /path/to/page.html
```

### Stdin
```bash
curl -s https://example.com | html2md --stdin
cat page.html | html2md --stdin
```
Optionally pass a URL for context:
```bash
cat page.html | html2md --stdin https://example.com
```

## Output Modes

### Plain markdown (default)
```
# Page Title

Content in clean markdown...
```

### JSON (`--json`)
```json
{
  "title": "Page Title",
  "url": "https://example.com/",
  "markdown": "# Page Title\n\nContent...",
  "tokens": 342
}
```

Use with `jq`:
```bash
html2md --json https://example.com | jq '{title, tokens}'
html2md --json https://example.com | jq -r .markdown
```

## Examples

### Research with budget
```bash
html2md --max-tokens 3000 https://paulgraham.com/greatwork.html
```

### HN front page, no link noise
```bash
html2md --no-links --no-images https://news.ycombinator.com
```

### Get token count before committing
```bash
html2md --json https://example.com | jq .tokens
```

### Pipe to a file
```bash
html2md https://docs.example.com/api > api-docs.md
```

### Batch: check if page is worth reading
```bash
for url in url1 url2 url3; do
  tokens=$(html2md --json "$url" | jq .tokens)
  echo "$tokens $url"
done
```

### Use in Node.js scripts
```js
import { execFileSync } from 'child_process';
const md = execFileSync('html2md', ['--max-tokens', '2000', url]).toString();
```

Note: Always use `execFileSync` (not `execSync`) to avoid shell injection when the URL comes from untrusted input.

## Error Handling

All errors exit code 1 with a descriptive message to stderr:

| Error | Message |
|-------|---------|
| Bad URL / DNS failure | `Network error fetching <url>: ...` |
| Timeout (>15s) | `Timeout: request exceeded 15s for <url>` |
| HTTP error | `HTTP 404 Not Found — <url>` |
| Binary content | `Non-HTML content type: application/pdf — ...` |
| File not found | `Cannot read file: path — ...` |
| No input | `No input specified. Usage: ...` |

## When to Use vs `web_fetch`

| Situation | Use |
|-----------|-----|
| Reading articles/docs in cron jobs or sub-agents | `html2md` |
| Token budget is tight | `html2md --max-tokens N` |
| Page has heavy nav/ads/footers | `html2md` |
| Need JSON output for programmatic use | `html2md --json` |
| Quick one-off URL fetch in main session | `web_fetch` |
| Page is a JSON/XML API endpoint | `web_fetch` |
| Need JS-rendered content | Playwright |

## Requirements

- Node.js 22+
- npm (for install)
- Internet access (for URL fetching)

## Dependencies

- [`@mozilla/readability`](https://github.com/mozilla/readability) — content extraction
- [`jsdom`](https://github.com/jsdom/jsdom) — DOM parsing
- [`turndown`](https://github.com/mixmark-io/turndown) — HTML → markdown


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "saikatkumardey",
  "slug": "html2md",
  "displayName": "Html2md",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771381946852,
    "commit": "https://github.com/openclaw/skills/commit/e3b831b9551abca4043fcd8e1195c82c5ca8e14f"
  },
  "history": []
}
```

### scripts/html2md.js

```javascript
#!/usr/bin/env node

import { Readability } from '@mozilla/readability';
import { JSDOM } from 'jsdom';
import TurndownService from 'turndown';
import { readFileSync } from 'fs';

// ─── CLI Arg Parsing ─────────────────────────────────────────────────────────

const args = process.argv.slice(2);

function flag(name) {
  const i = args.indexOf(name);
  if (i !== -1) { args.splice(i, 1); return true; }
  return false;
}

function option(name) {
  const i = args.indexOf(name);
  if (i !== -1 && args[i + 1] !== undefined) {
    const val = args[i + 1];
    args.splice(i, 2);
    return val;
  }
  return null;
}

const _maxTokensRaw = option('--max-tokens');
const opts = {
  file:      option('--file'),
  stdin:     flag('--stdin'),
  maxTokens: _maxTokensRaw !== null ? parseInt(_maxTokensRaw) : null,
  noTables:  flag('--no-tables'),
  noLinks:   flag('--no-links'),
  noImages:  flag('--no-images'),
  json:      flag('--json'),
  help:      flag('--help') || flag('-h'),
};

const url = args.find(a => !a.startsWith('-')) || null;

if (opts.help) {
  console.log(`
html2md — Convert HTML pages to clean markdown

USAGE:
  html2md <url>                    Fetch URL and convert
  html2md --file <path>            Convert local HTML file
  cat page.html | html2md --stdin  Read HTML from stdin
  html2md --max-tokens 2000 <url>  Truncate to token budget
  html2md --no-tables <url>        Tables → bullet lists
  html2md --no-links <url>         Strip link URLs, keep text
  html2md --no-images <url>        Strip image references
  html2md --json <url>             Output JSON: {title, url, markdown, tokens}
  html2md --help                   Show this help
`.trim());
  process.exit(0);
}

// ─── Error Helper ────────────────────────────────────────────────────────────

function die(msg) {
  console.error(`html2md: ${msg}`);
  process.exit(1);
}

// ─── Token Counter (1 token ≈ 4 chars heuristic) ─────────────────────────────

function countTokens(text) {
  return Math.ceil(text.length / 4);
}

// ─── Fetch HTML ───────────────────────────────────────────────────────────────

async function fetchHtml(url) {
  const controller = new AbortController();
  const timer = setTimeout(() => controller.abort(), 15000);

  let response;
  try {
    response = await fetch(url, {
      signal: controller.signal,
      redirect: 'follow',
      headers: {
        'User-Agent': 'html2md/1.0 (agent-friendly HTML converter; +https://github.com/openclaw/html2md)',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
        'Accept-Language': 'en-US,en;q=0.5',
      },
    });
  } catch (err) {
    if (err.name === 'AbortError') die(`Timeout: request exceeded 15s for ${url}`);
    const cause = err.cause?.message || err.message;
    die(`Network error fetching ${url}: ${cause}`);
  } finally {
    clearTimeout(timer);
  }

  if (!response.ok) die(`HTTP ${response.status} ${response.statusText} — ${url}`);

  const ct = response.headers.get('content-type') || '';
  if (!ct.includes('html') && !ct.includes('xml') && !ct.includes('text')) {
    die(`Non-HTML content type: ${ct} — use a different tool for binary content`);
  }

  return { html: await response.text(), finalUrl: response.url };
}

// ─── Extract with Readability ─────────────────────────────────────────────────

function bodyFallback(dom) {
  // Remove noisy elements before using full body
  const doc = dom.window.document;
  const noise = ['script', 'style', 'noscript', 'nav', 'header', 'footer',
    'aside', 'form', 'iframe', 'svg', 'button', 'input', 'select',
    'textarea', '[role="banner"]', '[role="navigation"]', '[role="complementary"]',
    '[role="contentinfo"]', '.cookie-banner', '.ad', '.advertisement'];
  for (const sel of noise) {
    try {
      doc.querySelectorAll(sel).forEach(el => el.remove());
    } catch {}
  }
  const body = doc.body;
  return body ? body.innerHTML : '';
}

function extractContent(html, pageUrl) {
  const dom = new JSDOM(html, { url: pageUrl || 'http://localhost/' });
  const title = dom.window.document.title || '';

  const reader = new Readability(dom.window.document.cloneNode(true), {
    charThreshold: 0,
    keepClasses: false,
  });

  const article = reader.parse();

  // Quality check: if Readability returns too little content, fall back to body
  const MIN_WORDS = 30;
  const wordCount = (str) => str ? str.trim().split(/\s+/).length : 0;

  if (!article || wordCount(article.content) < MIN_WORDS) {
    return {
      title,
      content: bodyFallback(dom),
    };
  }

  return {
    title: article.title || title,
    content: article.content || '',
  };
}

// ─── Turndown Setup ────────────────────────────────────────────────────────────

function buildTurndown(opts) {
  const td = new TurndownService({
    headingStyle: 'atx',
    hr: '---',
    bulletListMarker: '-',
    codeBlockStyle: 'fenced',
    emDelimiter: '_',
    strongDelimiter: '**',
    linkStyle: 'inlined',
  });

  // Remove script/style/nav/footer/aside/form by default
  td.remove(['script', 'style', 'nav', 'footer', 'aside', 'form', 'noscript', 'iframe', 'svg', 'button', 'input', 'select', 'textarea']);

  // Handle images
  td.addRule('images', {
    filter: 'img',
    replacement: (content, node) => {
      if (opts.noImages) return '';
      const alt = node.getAttribute('alt') || '';
      if (!alt.trim()) return '';
      return `[image: ${alt.trim()}]`;
    },
  });

  // Handle links
  if (opts.noLinks) {
    td.addRule('links', {
      filter: 'a',
      replacement: (content) => content || '',
    });
  }

  // Handle tables → bullet lists if --no-tables
  if (opts.noTables) {
    td.addRule('tableRows', {
      filter: ['table', 'thead', 'tbody', 'tfoot', 'tr', 'th', 'td'],
      replacement: (content, node) => {
        const tag = node.nodeName.toLowerCase();
        if (tag === 'td' || tag === 'th') {
          return content.trim() ? `- ${content.trim()}\n` : '';
        }
        if (tag === 'tr') return content;
        if (tag === 'table') return `\n${content}\n`;
        return content;
      },
    });
  }

  return td;
}

// ─── Post-Processing ──────────────────────────────────────────────────────────

const SOCIAL_CTA_PATTERNS = [
  /share (on|to|via) (twitter|facebook|linkedin|instagram|reddit|whatsapp)/gi,
  /tweet this/gi,
  /share this (post|article|story|page)/gi,
  /follow (us|me) on (twitter|facebook|instagram|linkedin)/gi,
  /subscribe to (our|my|the) newsletter/gi,
  /sign up for (our|my|the) newsletter/gi,
  /get (updates|articles|posts) (in your inbox|by email|via email)/gi,
  /join [\d,k+]+ (readers|subscribers)/gi,
  /sponsored by|advertisement|ad choices/gi,
];

// Only match actual breadcrumb separators (not URL slashes)
const BREADCRUMB_PATTERN = /^(\S[^[(\n]*?\s*[›»]\s*){2,}\S[^[(\n]*$/gm;

function postProcess(md, opts) {
  // Strip HTML comments
  md = md.replace(/<!--[\s\S]*?-->/g, '');

  // Remove empty markdown links [](url) → ''
  md = md.replace(/\[]\([^)]*\)/g, '');

  // Remove zero-width chars, soft hyphens, non-breaking spaces → space
  md = md.replace(/[\u00AD\u200B\u200C\u200D\u200E\u200F\uFEFF]/g, '');
  md = md.replace(/\u00A0/g, ' ');

  // Remove social CTAs (line-by-line)
  const lines = md.split('\n');
  const filtered = lines.filter(line => {
    const trimmed = line.trim();
    if (!trimmed) return true; // keep blank lines for now
    return !SOCIAL_CTA_PATTERNS.some(p => { p.lastIndex = 0; return p.test(trimmed); });
  });
  md = filtered.join('\n');

  // Remove breadcrumb lines (e.g. "Home › Blog › Article")
  md = md.replace(BREADCRUMB_PATTERN, '');

  // Remove empty headings (## or ### with nothing after)
  md = md.replace(/^#{1,6}\s*$/gm, '');

  // Remove lines that are just punctuation/noise after stripping
  md = md.replace(/^[\s*_\-=]{0,3}$/gm, '');

  // Collapse 3+ consecutive blank lines → 2
  md = md.replace(/\n{3,}/g, '\n\n');

  // Strip trailing whitespace on each line
  md = md.split('\n').map(l => l.trimEnd()).join('\n');

  // Trim overall
  md = md.trim();

  return md;
}

// ─── Token Budget Truncation ──────────────────────────────────────────────────

function truncateToTokens(md, maxTokens) {
  const total = countTokens(md);
  if (total <= maxTokens) return md;

  const lines = md.split('\n');

  // Collect heading lines first
  const headingLines = lines.filter(l => /^#{1,6}\s/.test(l));

  const headingBlock = headingLines.join('\n');
  let budget = maxTokens - countTokens(headingBlock) - 20; // reserve for truncation note

  if (budget <= 0) {
    const note = `\n\n[truncated — ${total - countTokens(headingBlock)} more tokens]`;
    return headingBlock + note;
  }

  // Walk lines in document order, skip heading lines (already included), fill budget
  const body = [];
  for (const line of lines) {
    if (/^#{1,6}\s/.test(line)) continue; // headings already at top
    const cost = countTokens(line + '\n');
    if (budget - cost < 0) break;
    body.push(line);
    budget -= cost;
  }

  const remaining = total - maxTokens;
  const truncNote = `\n\n[truncated — ${remaining > 0 ? remaining : 1} more tokens]`;

  let result = headingBlock;
  if (body.length) result += '\n\n' + body.join('\n');
  result += truncNote;

  return result.trim();
}

// ─── Main ─────────────────────────────────────────────────────────────────────

async function main() {
  let html = '';
  let pageUrl = '';
  let title = '';

  if (opts.stdin) {
    // Read from stdin
    const chunks = [];
    for await (const chunk of process.stdin) chunks.push(chunk);
    html = Buffer.concat(chunks).toString('utf8');
    pageUrl = url || 'http://localhost/';
  } else if (opts.file) {
    try {
      html = readFileSync(opts.file, 'utf8');
      pageUrl = `file://${opts.file}`;
    } catch (err) {
      die(`Cannot read file: ${opts.file} — ${err.message}`);
    }
  } else if (url) {
    const result = await fetchHtml(url);
    html = result.html;
    pageUrl = result.finalUrl;
  } else {
    die('No input specified. Usage: html2md <url> | --file <path> | --stdin\nRun html2md --help for more info.');
  }

  // Extract
  const extracted = extractContent(html, pageUrl);
  title = extracted.title;

  // Convert
  const td = buildTurndown(opts);
  let markdown = td.turndown(extracted.content);

  // Post-process
  markdown = postProcess(markdown, opts);

  // Prepend title if not already first heading
  if (title && !markdown.startsWith('# ')) {
    markdown = `# ${title}\n\n${markdown}`;
  }

  // Token budget
  if (opts.maxTokens) {
    markdown = truncateToTokens(markdown, opts.maxTokens);
  }

  const tokens = countTokens(markdown);

  // Output
  if (opts.json) {
    const out = {
      title,
      url: pageUrl,
      markdown,
      tokens,
    };
    process.stdout.write(JSON.stringify(out, null, 2) + '\n');
  } else {
    process.stdout.write(markdown + '\n');
  }
}

main().catch(err => {
  die(`Unexpected error: ${err.message}`);
});
```

### scripts/package.json

```json
{
  "name": "html2md",
  "version": "1.0.0",
  "description": "Convert any HTML page (URL or file) to clean, agent-friendly markdown",
  "type": "module",
  "main": "./html2md.js",
  "bin": {
    "html2md": "./html2md.js"
  },
  "scripts": {
    "test": "node html2md.js --help"
  },
  "keywords": ["html", "markdown", "converter", "cli"],
  "author": "",
  "license": "ISC",
  "dependencies": {
    "@mozilla/readability": "^0.6.0",
    "jsdom": "^28.1.0",
    "turndown": "^7.2.2"
  }
}
```

