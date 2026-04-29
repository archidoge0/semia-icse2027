---
name: table-image-generator
version: 1.3.1
description: Generate clean table images from data. Perfect for Discord/Telegram where ASCII tables look broken. Supports dark/light mode, custom styling, and auto-sizing. No Puppeteer required. Companion to chart-image skill.
author: dannyshmueli
provides:
  - capability: table-rendering
    methods: [tableImage]
---

# Table Image Generator

**⚠️ USE THIS INSTEAD OF ASCII TABLES — ALWAYS!**

Generate PNG table images from JSON data. ASCII tables look broken on Discord, Telegram, WhatsApp, and most messaging platforms. This skill renders clean images that work everywhere.

## Why This Skill?

- ✅ **REPLACES ASCII TABLES** - Never use `| col | col |` formatting on messaging platforms
- ✅ **No ASCII hell** - Clean images that render consistently everywhere
- ✅ **No Puppeteer** - Pure Node.js with Sharp, lightweight
- ✅ **Dark mode** - Matches Discord dark theme
- ✅ **Auto-sizing** - Columns adjust to content
- ✅ **Fast** - Generates in <100ms

## Setup (one-time)

```bash
cd /data/clawd/skills/table-image/scripts && npm install
```

## Quick Usage

**⚠️ BEST PRACTICE: Use heredoc or --data-file to avoid shell quoting errors!**

```bash
# RECOMMENDED: Write JSON to temp file first (avoids shell quoting issues)
cat > /tmp/data.json << 'JSONEOF'
[{"Name":"Alice","Score":95},{"Name":"Bob","Score":87}]
JSONEOF
node /data/clawd/skills/table-image/scripts/table.mjs \
  --data-file /tmp/data.json --dark --output table.png

# ALSO GOOD: Pipe via stdin
echo '[{"Name":"Alice","Score":95}]' | node /data/clawd/skills/table-image/scripts/table.mjs \
  --dark --output table.png

# SIMPLE (but breaks if data has quotes/special chars):
node /data/clawd/skills/table-image/scripts/table.mjs \
  --data '[{"Name":"Alice","Score":95}]' --output table.png
```

## Options

| Option | Description | Default |
|--------|-------------|---------|
| `--data` | JSON array of row objects | required |
| `--output` | Output file path | table.png |
| `--title` | Table title | none |
| `--dark` | Dark mode (Discord-friendly) | false |
| `--columns` | Column order/subset (comma-separated) | all keys |
| `--headers` | Custom header names (comma-separated) | field names |
| `--max-width` | Maximum table width | 800 |
| `--font-size` | Font size in pixels | 14 |
| `--header-color` | Header background color | #e63946 |
| `--stripe` | Alternating row colors | true |
| `--align` | Column alignments (l,r,c comma-sep) | auto |
| `--compact` | Reduce padding | false |

## Examples

### Basic Table
```bash
node table.mjs \
  --data '[{"Name":"Alice","Age":30,"City":"NYC"},{"Name":"Bob","Age":25,"City":"LA"}]' \
  --output people.png
```

### Custom Columns & Headers
```bash
node table.mjs \
  --data '[{"first_name":"Alice","score":95,"date":"2024-01"}]' \
  --columns "first_name,score" \
  --headers "Name,Score" \
  --output scores.png
```

### Right-Align Numbers
```bash
node table.mjs \
  --data '[{"Item":"Coffee","Price":4.50},{"Item":"Tea","Price":3.00}]' \
  --align "l,r" \
  --output prices.png
```

### Dark Mode for Discord
```bash
node table.mjs \
  --data '[{"Symbol":"AAPL","Change":"+2.5%"},{"Symbol":"GOOGL","Change":"-1.2%"}]' \
  --title "Market Watch" \
  --dark \
  --output stocks.png
```

### Compact Mode
```bash
node table.mjs \
  --data '[...]' \
  --compact \
  --font-size 12 \
  --output small-table.png
```

## Input Formats

### JSON Array (default)
```bash
--data '[{"col1":"a","col2":"b"},{"col1":"c","col2":"d"}]'
```

### Pipe from stdin
```bash
echo '[{"Name":"Test"}]' | node table.mjs --output out.png
```

### From file
```bash
cat data.json | node table.mjs --output out.png
```

## Tips

1. **Use `--dark` for Discord** - Matches the dark theme, looks native
2. **Auto-alignment** - Numbers are right-aligned by default
3. **Column order** - Use `--columns` to reorder or subset
4. **Long text** - Will truncate with ellipsis to fit `--max-width`

## Technical Notes

- Uses Sharp for PNG generation (same as chart-image)
- Generates SVG internally, converts to PNG
- No browser, no Puppeteer, no Canvas native deps
- Works on Fly.io, Docker, any Node.js environment

## [Additional Markdown]

### README.md

# Table Image Generator 📋

[![Tests](https://github.com/Cluka-399/table-image/actions/workflows/test.yml/badge.svg)](https://github.com/Cluka-399/table-image/actions/workflows/test.yml)
[![Tests](https://img.shields.io/badge/tests-37_passed-brightgreen)](https://github.com/Cluka-399/table-image/actions)
[![Coverage](https://img.shields.io/badge/coverage-100%25_features-brightgreen)](https://github.com/Cluka-399/table-image/blob/main/scripts/table.test.mjs)
[![Node](https://img.shields.io/badge/node-18%20|%2020%20|%2022-blue)](https://github.com/Cluka-399/table-image/actions)
[![ClawHub](https://img.shields.io/badge/ClawHub-v1.3.0-orange)](https://clawhub.ai/skills/table-image-generator)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://github.com/Cluka-399/table-image/blob/main/LICENSE)

Generate clean PNG table images from JSON data. **Stop using ASCII tables** — they look broken on Discord, Telegram, WhatsApp, and every messaging platform. This renders pixel-perfect images instead.

## Features

- 🎨 **Color Emoji** — Full Twemoji rendering (✅🔥🏆 etc.)
- 🌙 **Dark Mode** — Discord-style dark theme
- 🔄 **RTL Support** — Auto-detects Hebrew/Arabic, reverses columns
- 📝 **Word Wrapping** — Long text wraps (max 3 lines, configurable)
- 📐 **Smart Column Widths** — Headers always visible, proportional distribution
- ⚡ **Fast** — Generates in <100ms, no Puppeteer needed
- 📁 **Shell-Safe Input** — `--data-file` avoids quoting issues

## Installation

```bash
cd scripts && npm install
```

## Usage

```bash
# Recommended: use --data-file to avoid shell quoting issues
cat > /tmp/data.json << 'EOF'
[{"Name":"Alice","Score":95},{"Name":"Bob","Score":87}]
EOF
node scripts/table.mjs --data-file /tmp/data.json --dark --output table.png

# Or pipe via stdin
echo '[{"Name":"Alice","Score":95}]' | node scripts/table.mjs --dark --output table.png

# Simple inline (works for basic data)
node scripts/table.mjs --data '[{"A":"1","B":"2"}]' --output table.png
```

## Options

| Option | Description | Default |
|--------|-------------|---------|
| `--data` | JSON array of row objects | required* |
| `--data-file` | Read JSON from file (shell-safe) | — |
| `--output` | Output file path | table.png |
| `--title` | Table title | none |
| `--dark` | Dark mode (Discord-style) | false |
| `--columns` | Column order/subset (comma-separated) | all |
| `--headers` | Custom header names (comma-separated) | column keys |
| `--max-width` | Maximum table width in pixels | 800 |
| `--font-size` | Font size in pixels | 14 |
| `--header-color` | Header background color | #e63946 |
| `--no-stripe` | Disable alternating row colors | striped |
| `--align` | Column alignments: l,r,c (comma-separated) | auto |
| `--compact` | Reduce padding | false |
| `--rtl` | Force RTL layout (auto-detected) | auto |
| `--no-wrap` | Disable word wrapping (truncate) | wraps |
| `--max-lines` | Max lines per cell when wrapping | 3 |

\* Provide data via `--data`, `--data-file`, or stdin.

## Examples

### Dark Mode + Emoji
```bash
node scripts/table.mjs \
  --data-file skills.json \
  --title "🏆 Agent Leaderboard" \
  --dark --output leaderboard.png
```

### Hebrew RTL (auto-detected)
```bash
node scripts/table.mjs \
  --data-file hebrew.json \
  --title "הצוות" \
  --dark --output team.png
```

## Testing

```bash
cd scripts && node table.test.mjs
```

37 tests covering: generation, dark/light mode, titles, compact, stdin, data-file, RTL, word wrapping, emoji, column alignment, error handling, and edge cases.

CI runs on Node 18, 20, and 22 via GitHub Actions.

## ClawHub

```bash
clawhub install table-image-generator
```

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "dannyshmueli",
  "slug": "table-image-generator",
  "displayName": "Table Image",
  "latest": {
    "version": "1.4.0",
    "publishedAt": 1771401562688,
    "commit": "https://github.com/openclaw/skills/commit/ca84903994ced9141e39d73b2f6b1284615ccb25"
  },
  "history": [
    {
      "version": "1.3.1",
      "publishedAt": 1770490174166,
      "commit": "https://github.com/openclaw/skills/commit/83046ba060d77e1d30de13c47413f0b510fb5a74"
    },
    {
      "version": "1.3.0",
      "publishedAt": 1770408061724,
      "commit": "https://github.com/openclaw/skills/commit/e6d56df0cf42a81346d5b41a36e3a2404fe52775"
    },
    {
      "version": "1.2.0",
      "publishedAt": 1770392400631,
      "commit": "https://github.com/openclaw/skills/commit/5fd8306ba6042f815709fbe499d79159fafd006c"
    },
    {
      "version": "1.1.1",
      "publishedAt": 1770286449602,
      "commit": "https://github.com/clawdbot/skills/commit/13c44ec28cb0f1359dcb95112b05a7e522d96431"
    }
  ]
}
```

### scripts/discord-wrap.mjs

```
#!/usr/bin/env node
/**
 * discord-wrap.mjs - Wrap an image in a Discord-style message frame
 * 
 * Usage:
 *   node discord-wrap.mjs --input table.png --output wrapped.png --message "Here's the data!"
 */

import sharp from 'sharp';
import { readFileSync, writeFileSync } from 'fs';
import { join, dirname } from 'path';
import { fileURLToPath } from 'url';

const __dirname = dirname(fileURLToPath(import.meta.url));

function parseArgs(args) {
  const opts = {
    avatarPath: '/data/clawd/2026-01-29-cluka-avatar-v2.png',
    name: 'Cluka',
    message: '',
    timestamp: '0:07',
    output: 'wrapped.png',
  };
  
  for (let i = 0; i < args.length; i++) {
    const arg = args[i];
    const next = args[i + 1];
    switch (arg) {
      case '--input': opts.input = next; i++; break;
      case '--output': opts.output = next; i++; break;
      case '--message': opts.message = next; i++; break;
      case '--avatar': opts.avatarPath = next; i++; break;
      case '--name': opts.name = next; i++; break;
      case '--timestamp': opts.timestamp = next; i++; break;
    }
  }
  return opts;
}

async function createDiscordFrame(opts) {
  // Load and resize the input image
  const inputImage = sharp(opts.input);
  const inputMeta = await inputImage.metadata();
  
  // Scale down if too wide
  const maxContentWidth = 500;
  let contentWidth = Math.min(inputMeta.width, maxContentWidth);
  let contentHeight = Math.round(inputMeta.height * (contentWidth / inputMeta.width));
  
  const resizedInput = await inputImage
    .resize(contentWidth, contentHeight)
    .toBuffer();
  
  // Frame dimensions
  const padding = 16;
  const avatarSize = 40;
  const headerHeight = 24;
  const messageHeight = opts.message ? 24 : 0;
  const gap = 8;
  
  const frameWidth = contentWidth + padding * 2 + avatarSize + gap;
  const frameHeight = padding + headerHeight + (opts.message ? messageHeight + 4 : 0) + gap + contentHeight + padding;
  
  // Colors
  const bgColor = '#36393f';
  const nameColor = '#ffffff';
  const badgeColor = '#5865F2';
  const timeColor = '#72767d';
  const msgColor = '#dcddde';
  
  // Create avatar (circular)
  const avatar = await sharp(opts.avatarPath)
    .resize(avatarSize, avatarSize)
    .composite([{
      input: Buffer.from(`<svg><circle cx="${avatarSize/2}" cy="${avatarSize/2}" r="${avatarSize/2}" fill="white"/></svg>`),
      blend: 'dest-in'
    }])
    .png()
    .toBuffer();
  
  // Build the SVG frame
  const contentX = padding + avatarSize + gap;
  const headerY = padding;
  const messageY = headerY + headerHeight + 4;
  const imageY = (opts.message ? messageY + messageHeight : headerY + headerHeight) + gap;
  
  // Escape text for SVG
  const escapeXml = (str) => String(str)
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;');
  
  const svg = `<svg xmlns="http://www.w3.org/2000/svg" width="${frameWidth}" height="${frameHeight}">
    <defs>
      <clipPath id="roundedCorners">
        <rect x="0" y="0" width="${frameWidth}" height="${frameHeight}" rx="8" ry="8"/>
      </clipPath>
    </defs>
    <rect width="100%" height="100%" fill="${bgColor}" clip-path="url(#roundedCorners)"/>
    
    <!-- Header: Name + APP badge + timestamp -->
    <text x="${contentX}" y="${headerY + 16}" fill="${nameColor}" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif" font-size="15" font-weight="600">${escapeXml(opts.name)}</text>
    
    <rect x="${contentX + 50}" y="${headerY + 4}" width="32" height="16" rx="3" fill="${badgeColor}"/>
    <text x="${contentX + 66}" y="${headerY + 15}" fill="white" font-family="-apple-system, BlinkMacSystemFont, sans-serif" font-size="10" font-weight="600" text-anchor="middle">APP</text>
    
    <text x="${contentX + 90}" y="${headerY + 16}" fill="${timeColor}" font-family="-apple-system, BlinkMacSystemFont, sans-serif" font-size="12">${escapeXml(opts.timestamp)}</text>
    
    ${opts.message ? `<text x="${contentX}" y="${messageY + 16}" fill="${msgColor}" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif" font-size="15">${escapeXml(opts.message)}</text>` : ''}
  </svg>`;
  
  // Compose everything
  const frame = await sharp({
    create: {
      width: frameWidth,
      height: frameHeight,
      channels: 4,
      background: { r: 54, g: 57, b: 63, alpha: 1 }
    }
  })
    .composite([
      // Background SVG with text
      { input: Buffer.from(svg), top: 0, left: 0 },
      // Avatar
      { input: avatar, top: padding, left: padding },
      // Content image
      { input: resizedInput, top: imageY, left: contentX },
    ])
    .png()
    .toBuffer();
  
  // Add rounded corners
  const rounded = await sharp(frame)
    .composite([{
      input: Buffer.from(`<svg width="${frameWidth}" height="${frameHeight}">
        <rect width="100%" height="100%" rx="12" ry="12" fill="white"/>
      </svg>`),
      blend: 'dest-in'
    }])
    .png()
    .toBuffer();
  
  writeFileSync(opts.output, rounded);
  console.log(`Wrapped image saved to ${opts.output}`);
}

const opts = parseArgs(process.argv.slice(2));
if (!opts.input) {
  console.error('Usage: node discord-wrap.mjs --input image.png --output wrapped.png --message "Text"');
  process.exit(1);
}

createDiscordFrame(opts).catch(err => {
  console.error('Error:', err.message);
  process.exit(1);
});
```

### scripts/emoji.mjs

```
/**
 * emoji.mjs - Emoji detection and Twemoji SVG resolution
 * 
 * Detects emoji in text, fetches Twemoji SVGs, and provides
 * data URIs for embedding in SVG <image> elements.
 */

import { existsSync, mkdirSync, readFileSync, writeFileSync } from 'fs';
import { join, dirname } from 'path';
import { fileURLToPath } from 'url';
import https from 'https';

const __dirname = dirname(fileURLToPath(import.meta.url));
const CACHE_DIR = join(__dirname, '.emoji-cache');

// Emoji regex - matches most common emoji (single + compound)
// Covers: emoticons, symbols, flags, skin tones, ZWJ sequences
const EMOJI_RE = /(\p{Emoji_Presentation}|\p{Emoji}\uFE0F)(\u200D(\p{Emoji_Presentation}|\p{Emoji}\uFE0F))*/gu;

/**
 * Extract emoji from text, returning segments of text and emoji
 * @returns {Array<{type: 'text'|'emoji', value: string}>}
 */
export function segmentText(text) {
  const str = String(text);
  const segments = [];
  let lastIndex = 0;
  
  for (const match of str.matchAll(EMOJI_RE)) {
    if (match.index > lastIndex) {
      segments.push({ type: 'text', value: str.slice(lastIndex, match.index) });
    }
    segments.push({ type: 'emoji', value: match[0] });
    lastIndex = match.index + match[0].length;
  }
  
  if (lastIndex < str.length) {
    segments.push({ type: 'text', value: str.slice(lastIndex) });
  }
  
  return segments;
}

/**
 * Convert emoji to Twemoji codepoint filename
 */
export function emojiToCodepoint(emoji) {
  return [...emoji]
    .map(c => c.codePointAt(0).toString(16))
    .filter(cp => cp !== 'fe0f') // Remove variation selector
    .join('-');
}

/**
 * Fetch a URL and return the body as string
 */
function fetchUrl(url) {
  return new Promise((resolve, reject) => {
    const doFetch = (url, redirects = 0) => {
      if (redirects > 5) return reject(new Error('Too many redirects'));
      https.get(url, (res) => {
        if (res.statusCode >= 300 && res.statusCode < 400 && res.headers.location) {
          return doFetch(res.headers.location, redirects + 1);
        }
        if (res.statusCode !== 200) return reject(new Error(`HTTP ${res.statusCode}`));
        let data = '';
        res.on('data', chunk => data += chunk);
        res.on('end', () => resolve(data));
      }).on('error', reject);
    };
    doFetch(url);
  });
}

/**
 * Get Twemoji SVG content for an emoji (with local caching)
 */
export async function getEmojiSvg(emoji) {
  const cp = emojiToCodepoint(emoji);
  
  // Check cache first
  if (!existsSync(CACHE_DIR)) mkdirSync(CACHE_DIR, { recursive: true });
  const cachePath = join(CACHE_DIR, `${cp}.svg`);
  
  if (existsSync(cachePath)) {
    return readFileSync(cachePath, 'utf8');
  }
  
  // Fetch from Twemoji CDN
  const url = `https://cdn.jsdelivr.net/gh/twitter/twemoji@latest/assets/svg/${cp}.svg`;
  try {
    const svg = await fetchUrl(url);
    writeFileSync(cachePath, svg);
    return svg;
  } catch (e) {
    // Fallback: return null (will render as text)
    return null;
  }
}

/**
 * Convert emoji SVG to a data URI
 */
export function svgToDataUri(svgContent) {
  const encoded = Buffer.from(svgContent).toString('base64');
  return `data:image/svg+xml;base64,${encoded}`;
}

/**
 * Check if text contains any emoji
 */
export function hasEmoji(text) {
  return EMOJI_RE.test(String(text));
}

/**
 * Pre-cache all emojis found in data
 */
export async function precacheEmojis(texts) {
  const emojis = new Set();
  for (const text of texts) {
    for (const match of String(text).matchAll(EMOJI_RE)) {
      emojis.add(match[0]);
    }
  }
  
  const cache = new Map();
  await Promise.all([...emojis].map(async (emoji) => {
    const svg = await getEmojiSvg(emoji);
    if (svg) cache.set(emoji, svgToDataUri(svg));
  }));
  
  return cache;
}
```

### scripts/package.json

```json
{
  "name": "table-image-scripts",
  "type": "module",
  "dependencies": {
    "sharp": "^0.33.0"
  }
}
```

### scripts/table.mjs

```
#!/usr/bin/env node
/**
 * table.mjs - Generate table images from JSON data
 * 
 * Usage:
 *   node table.mjs --data '[{"Name":"Alice","Score":95}]' --output table.png
 *   echo '[{"a":1}]' | node table.mjs --output table.png
 */

import sharp from 'sharp';
import { writeFileSync, readFileSync } from 'fs';
import { segmentText, hasEmoji, precacheEmojis } from './emoji.mjs';

// Parse CLI args
function parseArgs(args) {
  const opts = {
    output: 'table.png',
    maxWidth: 800,
    fontSize: 14,
    headerColor: '#e63946',
    stripe: true,
    dark: false,
    compact: false,
    rtl: false,
    wrap: true,
    maxLines: 3,
  };
  
  for (let i = 0; i < args.length; i++) {
    const arg = args[i];
    const next = args[i + 1];
    
    switch (arg) {
      case '--data': opts.data = JSON.parse(next); i++; break;
      case '--data-file': opts.data = JSON.parse(readFileSync(next, 'utf8')); i++; break;
      case '--output': opts.output = next; i++; break;
      case '--title': opts.title = next; i++; break;
      case '--dark': opts.dark = true; break;
      case '--columns': opts.columns = next.split(',').map(s => s.trim()); i++; break;
      case '--headers': opts.headers = next.split(',').map(s => s.trim()); i++; break;
      case '--max-width': opts.maxWidth = parseInt(next); i++; break;
      case '--font-size': opts.fontSize = parseInt(next); i++; break;
      case '--header-color': opts.headerColor = next; i++; break;
      case '--no-stripe': opts.stripe = false; break;
      case '--stripe': opts.stripe = true; break;
      case '--align': opts.align = next.split(',').map(s => s.trim().toLowerCase()); i++; break;
      case '--compact': opts.compact = true; break;
      case '--rtl': opts.rtl = true; break;
      case '--no-wrap': opts.wrap = false; break;
      case '--max-lines': opts.maxLines = parseInt(next); i++; break;
      case '--subtitle': opts.subtitle = next; i++; break;
      case '-o': opts.output = next; i++; break;
      case '--help':
        console.log(`
table.mjs - Generate table images from JSON data

Usage:
  node table.mjs --data '[{"Name":"Alice"}]' --output table.png

Options:
  --data          JSON array of row objects (required, or use --data-file/stdin)
  --data-file     Read JSON data from a file (avoids shell quoting issues)
  --output        Output file path (default: table.png)
  --title         Table title
  --dark          Dark mode (Discord-friendly)
  --columns       Column order/subset (comma-separated)
  --headers       Custom header names (comma-separated)
  --max-width     Maximum table width (default: 800)
  --font-size     Font size in pixels (default: 14)
  --header-color  Header background color (default: #e63946)
  --no-stripe     Disable alternating row colors
  --align         Column alignments: l,r,c (comma-separated)
  --compact       Reduce padding
  --rtl           Force RTL layout (auto-detected for Hebrew/Arabic)
  --no-wrap       Disable word wrapping (truncate instead)
  --max-lines N   Max lines per cell when wrapping (default: 3)
`);
        process.exit(0);
    }
  }
  
  return opts;
}

// Estimate text width (rough approximation for sans-serif fonts)
function estimateTextWidth(text, fontSize) {
  // Average character width is roughly 0.6 * fontSize for sans-serif
  // Add some buffer for safety
  return String(text).length * fontSize * 0.65;
}

// Truncate text to fit width
function truncateText(text, maxWidth, fontSize) {
  const str = String(text);
  const charWidth = fontSize * 0.55;
  const maxChars = Math.floor(maxWidth / charWidth);
  if (str.length <= maxChars) return str;
  return str.slice(0, maxChars - 1) + '…';
}

// Word-wrap text into lines that fit within maxWidth
function wrapText(text, maxWidth, fontSize, maxLines = 3) {
  const str = String(text);
  const charWidth = fontSize * 0.55;
  const maxChars = Math.floor(maxWidth / charWidth);
  
  if (str.length <= maxChars) return [str];
  
  const words = str.split(/(\s+)/); // Keep whitespace as separate tokens
  const lines = [];
  let currentLine = '';
  
  for (const word of words) {
    const testLine = currentLine + word;
    if (testLine.length > maxChars && currentLine.length > 0) {
      lines.push(currentLine.trimEnd());
      if (lines.length >= maxLines) {
        // Truncate last line
        lines[lines.length - 1] = lines[lines.length - 1].slice(0, maxChars - 1) + '…';
        return lines;
      }
      currentLine = word.trimStart();
    } else {
      currentLine = testLine;
    }
  }
  
  if (currentLine.trim()) {
    if (lines.length >= maxLines) {
      lines[lines.length - 1] = lines[lines.length - 1].slice(0, maxChars - 1) + '…';
    } else {
      lines.push(currentLine.trimEnd());
    }
  }
  
  return lines;
}

// Detect if value looks numeric
function isNumeric(val) {
  if (typeof val === 'number') return true;
  if (typeof val !== 'string') return false;
  const cleaned = val.replace(/[$,%+\-\s]/g, '');
  return !isNaN(parseFloat(cleaned)) && isFinite(cleaned);
}

// Detect if text contains RTL characters (Hebrew, Arabic, etc.)
function containsRtl(text) {
  return /[\u0590-\u05FF\u0600-\u06FF\u0700-\u074F\uFB50-\uFDFF\uFE70-\uFEFF]/.test(String(text));
}

// Auto-detect RTL from data and column names
function autoDetectRtl(data, columns) {
  for (const row of data) {
    for (const col of columns) {
      if (containsRtl(row[col] ?? '')) return true;
    }
  }
  for (const col of columns) {
    if (containsRtl(col)) return true;
  }
  return false;
}

// Escape XML special characters
function escapeXml(str) {
  return String(str)
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&apos;');
}

// Render a cell that may contain emoji as mixed text+image SVG elements
function renderCell(text, x, y, anchor, cssClass, fontSize, emojiCache) {
  const str = String(text);
  if (!emojiCache || !hasEmoji(str)) {
    // Simple text rendering
    return `\n  <text x="${x}" y="${y}" text-anchor="${anchor}" class="${cssClass}">${escapeXml(str)}</text>`;
  }
  
  // Mixed emoji + text rendering
  const segments = segmentText(str);
  const emojiSize = fontSize * 1.15;
  let svgParts = '';
  
  // For proper positioning, we need to know total width
  // We'll use a <g> group and position segments left-to-right
  // Then offset the group based on anchor
  const charWidth = fontSize * 0.6;
  let totalWidth = 0;
  const segWidths = segments.map(seg => {
    if (seg.type === 'emoji') return emojiSize;
    return seg.value.length * charWidth;
  });
  totalWidth = segWidths.reduce((a, b) => a + b, 0);
  
  // Calculate group start X based on anchor
  let startX;
  if (anchor === 'end') startX = x - totalWidth;
  else if (anchor === 'middle') startX = x - totalWidth / 2;
  else startX = x;
  
  let curX = startX;
  for (let i = 0; i < segments.length; i++) {
    const seg = segments[i];
    if (seg.type === 'emoji') {
      const dataUri = emojiCache.get(seg.value);
      if (dataUri) {
        svgParts += `\n  <image href="${dataUri}" x="${curX}" y="${y - emojiSize + 2}" width="${emojiSize}" height="${emojiSize}"/>`;
      } else {
        svgParts += `\n  <text x="${curX}" y="${y}" class="${cssClass}">${escapeXml(seg.value)}</text>`;
      }
      curX += emojiSize;
    } else {
      svgParts += `\n  <text x="${curX}" y="${y}" text-anchor="start" class="${cssClass}">${escapeXml(seg.value)}</text>`;
      curX += segWidths[i];
    }
  }
  
  return svgParts;
}

// Generate SVG table
async function generateTableSvg(data, opts) {
  if (!data || data.length === 0) {
    throw new Error('No data provided');
  }
  
  // Pre-cache emoji SVGs from all text in the table
  const allTexts = [];
  data.forEach(row => Object.values(row).forEach(v => allTexts.push(String(v))));
  if (opts.title) allTexts.push(opts.title);
  const emojiCache = await precacheEmojis(allTexts);
  
  // Determine columns
  let columns = opts.columns || Object.keys(data[0]);
  let headers = opts.headers || [...columns];
  
  // Auto-detect RTL if not explicitly set via --rtl flag
  const isRtl = opts.rtl || autoDetectRtl(data, columns);
  
  // For RTL: reverse column order so the layout reads right-to-left
  if (isRtl) {
    columns = [...columns].reverse();
    headers = [...headers].reverse();
    if (opts.align) opts.align = [...opts.align].reverse();
  }
  
  // Theme colors
  const theme = opts.dark ? {
    bg: '#2f3136',        // Discord dark bg
    headerBg: opts.headerColor,
    headerText: '#ffffff',
    rowBg: '#36393f',     // Discord darker
    rowAltBg: '#2f3136',  // Discord dark
    text: '#dcddde',      // Discord text
    border: '#40444b',    // Discord border
  } : {
    bg: '#ffffff',
    headerBg: opts.headerColor,
    headerText: '#ffffff',
    rowBg: '#ffffff',
    rowAltBg: '#f8f9fa',
    text: '#212529',
    border: '#dee2e6',
  };
  
  const padding = opts.compact ? { x: 8, y: 4 } : { x: 12, y: 8 };
  const fontSize = opts.fontSize;
  const lineHeight = fontSize * 1.4;
  const rowHeight = lineHeight + padding.y * 2;
  
  // Calculate column widths
  const minColWidth = fontSize * 4; // Minimum column width
  const colWidths = columns.map((col, i) => {
    const headerWidth = estimateTextWidth(headers[i] || col, fontSize);
    const maxDataWidth = Math.max(...data.map(row => 
      estimateTextWidth(row[col] ?? '', fontSize)
    ));
    return Math.max(headerWidth, maxDataWidth, minColWidth) + padding.x * 2;
  });
  
  // Constrain to max width — when wrapping is on, be smarter about distribution
  let totalWidth = colWidths.reduce((a, b) => a + b, 0);
  if (totalWidth > opts.maxWidth) {
    if (opts.wrap) {
      // Smart distribution: ensure headers fit, shrink wide columns proportionally
      const headerWidths = columns.map((col, i) => 
        estimateTextWidth(headers[i] || col, fontSize) + padding.x * 2
      );
      const minWidths = headerWidths.map((hw, i) => Math.max(hw, minColWidth));
      const totalMin = minWidths.reduce((a, b) => a + b, 0);
      const excess = opts.maxWidth - totalMin;
      
      if (excess > 0) {
        // Distribute extra space proportionally to how much each col wants beyond its min
        const wants = colWidths.map((w, i) => Math.max(0, w - minWidths[i]));
        const totalWant = wants.reduce((a, b) => a + b, 0);
        colWidths.forEach((w, i) => {
          if (totalWant > 0) {
            colWidths[i] = Math.floor(minWidths[i] + (wants[i] / totalWant) * excess);
          } else {
            colWidths[i] = Math.floor(minWidths[i] + excess / columns.length);
          }
        });
      } else {
        // Not enough space even for headers — scale everything
        const scale = opts.maxWidth / totalMin;
        colWidths.forEach((w, i) => colWidths[i] = Math.floor(minWidths[i] * scale));
      }
    } else {
      const scale = opts.maxWidth / totalWidth;
      colWidths.forEach((w, i) => colWidths[i] = Math.floor(w * scale));
    }
    totalWidth = colWidths.reduce((a, b) => a + b, 0);
    // Adjust last column to match maxWidth exactly
    colWidths[colWidths.length - 1] += opts.maxWidth - totalWidth;
    totalWidth = opts.maxWidth;
  }
  
  // Determine alignments
  const alignments = columns.map((col, i) => {
    if (opts.align && opts.align[i]) {
      const a = opts.align[i];
      if (a === 'l' || a === 'left') return 'start';
      if (a === 'r' || a === 'right') return 'end';
      if (a === 'c' || a === 'center') return 'middle';
    }
    // Auto-detect alignment: right-align numbers, and right-align text in RTL mode
    const hasNumbers = data.some(row => isNumeric(row[col]));
    if (hasNumbers) return 'end';
    if (isRtl) return 'end';
    return 'start';
  });
  
  // Pre-compute wrapped lines for each cell and row heights
  const wrappedData = data.map(row => {
    const cells = {};
    let maxLines = 1;
    columns.forEach((col, i) => {
      const val = String(row[col] ?? '');
      const availWidth = colWidths[i] - padding.x * 2;
      if (opts.wrap) {
        const lines = wrapText(val, availWidth, fontSize, opts.maxLines);
        cells[col] = lines;
        maxLines = Math.max(maxLines, lines.length);
      } else {
        cells[col] = [truncateText(val, availWidth, fontSize)];
      }
    });
    return { cells, height: lineHeight * maxLines + padding.y * 2 };
  });
  
  // Calculate dimensions
  const titleHeight = opts.title ? fontSize * 2 + (opts.subtitle ? fontSize * 1.3 : 0) : 0;
  const headerHeight = rowHeight;
  const bodyHeight = wrappedData.reduce((sum, r) => sum + r.height, 0);
  const totalHeight = titleHeight + headerHeight + bodyHeight;
  
  // Build SVG
  let svg = `<svg xmlns="http://www.w3.org/2000/svg" width="${totalWidth}" height="${totalHeight}">
  <style>
    text { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; font-size: ${fontSize}px; }
    .title { font-weight: 600; font-size: ${fontSize * 1.2}px; }
    .header { font-weight: 600; fill: ${theme.headerText}; }
    .cell { fill: ${theme.text}; }
  </style>
  <rect width="100%" height="100%" fill="${theme.bg}"/>`;
  
  let y = 0;
  
  // Title & subtitle
  if (opts.title) {
    svg += `
  <text x="${totalWidth / 2}" y="${fontSize * 1.3}" text-anchor="middle" class="title cell">${escapeXml(opts.title)}</text>`;
    if (opts.subtitle) {
      svg += `
  <text x="${totalWidth / 2}" y="${fontSize * 2.5}" text-anchor="middle" class="cell" style="font-size:${fontSize * 0.85}px;opacity:0.65">${escapeXml(opts.subtitle)}</text>`;
    }
    y = titleHeight;
  }
  
  // Header row
  svg += `
  <rect x="0" y="${y}" width="${totalWidth}" height="${headerHeight}" fill="${theme.headerBg}"/>`;
  
  let x = 0;
  columns.forEach((col, i) => {
    const textX = alignments[i] === 'end' ? x + colWidths[i] - padding.x :
                  alignments[i] === 'middle' ? x + colWidths[i] / 2 :
                  x + padding.x;
    const anchor = alignments[i] === 'end' ? 'end' :
                   alignments[i] === 'middle' ? 'middle' : 'start';
    const headerText = truncateText(headers[i] || col, colWidths[i] - padding.x * 2, fontSize);
    svg += renderCell(headerText, textX, y + rowHeight / 2 + fontSize / 3, anchor, 'header', fontSize, emojiCache);
    x += colWidths[i];
  });
  
  y += headerHeight;
  
  // Data rows
  wrappedData.forEach((wrappedRow, rowIndex) => {
    const thisRowHeight = wrappedRow.height;
    const rowBg = opts.stripe && rowIndex % 2 === 1 ? theme.rowAltBg : theme.rowBg;
    svg += `
  <rect x="0" y="${y}" width="${totalWidth}" height="${thisRowHeight}" fill="${rowBg}"/>`;
    
    // Add subtle border between rows
    svg += `
  <line x1="0" y1="${y}" x2="${totalWidth}" y2="${y}" stroke="${theme.border}" stroke-width="0.5"/>`;
    
    let x = 0;
    columns.forEach((col, i) => {
      const lines = wrappedRow.cells[col];
      const textX = alignments[i] === 'end' ? x + colWidths[i] - padding.x :
                    alignments[i] === 'middle' ? x + colWidths[i] / 2 :
                    x + padding.x;
      const anchor = alignments[i] === 'end' ? 'end' :
                     alignments[i] === 'middle' ? 'middle' : 'start';
      
      // Vertically center the text block within the row
      const textBlockHeight = lines.length * lineHeight;
      const startY = y + (thisRowHeight - textBlockHeight) / 2 + fontSize;
      
      lines.forEach((line, lineIdx) => {
        const lineY = startY + lineIdx * lineHeight;
        svg += renderCell(line, textX, lineY, anchor, 'cell', fontSize, emojiCache);
      });
      
      x += colWidths[i];
    });
    
    y += thisRowHeight;
  });
  
  // Bottom border
  svg += `
  <line x1="0" y1="${y}" x2="${totalWidth}" y2="${y}" stroke="${theme.border}" stroke-width="0.5"/>`;
  
  svg += `
</svg>`;
  
  return svg;
}

// Main
async function main() {
  const opts = parseArgs(process.argv.slice(2));
  
  // Read data from stdin if not provided
  if (!opts.data) {
    const stdin = readFileSync(0, 'utf8').trim();
    if (stdin) {
      opts.data = JSON.parse(stdin);
    }
  }
  
  if (!opts.data || opts.data.length === 0) {
    console.error('Error: No data provided. Use --data or pipe JSON to stdin.');
    process.exit(1);
  }
  
  // Generate SVG
  const svg = await generateTableSvg(opts.data, opts);
  
  // Convert to PNG
  const pngBuffer = await sharp(Buffer.from(svg))
    .png()
    .toBuffer();
  
  writeFileSync(opts.output, pngBuffer);
  console.log(`Table saved to ${opts.output}`);
}

main().catch(err => {
  console.error('Error:', err.message);
  process.exit(1);
});
```

### tests/table.test.mjs

```
#!/usr/bin/env node
/**
 * table.test.mjs - Unit tests for table image generator
 * Run: node table.test.mjs
 */

import { execSync } from 'child_process';
import { existsSync, unlinkSync, writeFileSync, readFileSync } from 'fs';
import { fileURLToPath } from 'url';
import { dirname, join } from 'path';

const __dirname = dirname(fileURLToPath(import.meta.url));
const TABLE_CMD = join(__dirname, '..', 'scripts', 'table.mjs');
const OUT_DIR = '/tmp/table-test-output';

let passed = 0;
let failed = 0;

function run(args, stdin = null) {
  const cmd = `node ${TABLE_CMD} ${args}`;
  const opts = { encoding: 'utf8', cwd: __dirname };
  if (stdin) opts.input = stdin;
  return execSync(cmd, opts);
}

function assert(condition, name) {
  if (condition) {
    console.log(`  ✅ ${name}`);
    passed++;
  } else {
    console.log(`  ❌ ${name}`);
    failed++;
  }
}

function cleanup(path) {
  if (existsSync(path)) unlinkSync(path);
}

// Ensure output dir
execSync(`mkdir -p ${OUT_DIR}`);

// ─── Test Suite ──────────────────────────────────────────

console.log('\n📋 Table Image Generator Tests\n');

// 1. Basic generation
console.log('1. Basic table generation');
{
  const out = `${OUT_DIR}/basic.png`;
  cleanup(out);
  run(`--data '[{"Name":"Alice","Score":95}]' --output ${out}`);
  assert(existsSync(out), 'Creates output file');
  const size = readFileSync(out).length;
  assert(size > 500, `File has content (${size} bytes)`);
  assert(out.endsWith('.png'), 'Output is PNG');
}

// 2. Dark mode
console.log('2. Dark mode');
{
  const out = `${OUT_DIR}/dark.png`;
  cleanup(out);
  run(`--data '[{"A":"1","B":"2"}]' --dark --output ${out}`);
  assert(existsSync(out), 'Dark mode generates file');
  const size = readFileSync(out).length;
  assert(size > 500, `Dark mode has content (${size} bytes)`);
}

// 3. Light mode
console.log('3. Light mode (default)');
{
  const out = `${OUT_DIR}/light.png`;
  cleanup(out);
  run(`--data '[{"A":"1","B":"2"}]' --output ${out}`);
  assert(existsSync(out), 'Light mode generates file');
}

// 4. Title
console.log('4. Title support');
{
  const out = `${OUT_DIR}/title.png`;
  cleanup(out);
  run(`--data '[{"X":"1"}]' --title "My Title" --output ${out}`);
  assert(existsSync(out), 'Title table generates');
}

// 5. Compact mode
console.log('5. Compact mode');
{
  const outNormal = `${OUT_DIR}/normal.png`;
  const outCompact = `${OUT_DIR}/compact.png`;
  cleanup(outNormal); cleanup(outCompact);
  run(`--data '[{"A":"1","B":"2","C":"3"}]' --output ${outNormal}`);
  run(`--data '[{"A":"1","B":"2","C":"3"}]' --compact --output ${outCompact}`);
  const normalSize = readFileSync(outNormal).length;
  const compactSize = readFileSync(outCompact).length;
  assert(existsSync(outCompact), 'Compact mode generates');
  assert(compactSize <= normalSize, `Compact is smaller or equal (${compactSize} vs ${normalSize})`);
}

// 6. Stdin input
console.log('6. Stdin input');
{
  const out = `${OUT_DIR}/stdin.png`;
  cleanup(out);
  run(`--output ${out}`, '[{"Via":"stdin","Works":"yes"}]');
  assert(existsSync(out), 'Stdin input works');
}

// 7. --data-file input
console.log('7. --data-file input');
{
  const dataFile = `${OUT_DIR}/input.json`;
  const out = `${OUT_DIR}/datafile.png`;
  writeFileSync(dataFile, '[{"From":"file","It\'s":"working"}]');
  cleanup(out);
  run(`--data-file ${dataFile} --output ${out}`);
  assert(existsSync(out), '--data-file works');
  assert(existsSync(out), 'Handles apostrophes in data');
}

// 8. RTL auto-detection (Hebrew)
console.log('8. RTL auto-detection');
{
  const out = `${OUT_DIR}/rtl.png`;
  cleanup(out);
  const data = JSON.stringify([{"שם":"דני","גיל":28}]);
  writeFileSync(`${OUT_DIR}/rtl.json`, data);
  run(`--data-file ${OUT_DIR}/rtl.json --output ${out}`);
  assert(existsSync(out), 'Hebrew RTL generates');
}

// 9. RTL manual flag
console.log('9. RTL manual flag');
{
  const out = `${OUT_DIR}/rtl-manual.png`;
  cleanup(out);
  run(`--data '[{"A":"1","B":"2"}]' --rtl --output ${out}`);
  assert(existsSync(out), '--rtl flag works');
}

// 10. Multiple rows
console.log('10. Multiple rows');
{
  const out = `${OUT_DIR}/multirow.png`;
  cleanup(out);
  const data = JSON.stringify(Array.from({length: 20}, (_, i) => ({Row: i+1, Value: Math.random().toFixed(2)})));
  writeFileSync(`${OUT_DIR}/multi.json`, data);
  run(`--data-file ${OUT_DIR}/multi.json --output ${out}`);
  assert(existsSync(out), '20-row table generates');
  const size = readFileSync(out).length;
  assert(size > 2000, `Large table has substantial content (${size} bytes)`);
}

// 11. Custom columns & headers
console.log('11. Custom columns and headers');
{
  const out = `${OUT_DIR}/custom-cols.png`;
  cleanup(out);
  run(`--data '[{"a":"1","b":"2","c":"3"}]' --columns "a,c" --headers "Alpha,Charlie" --output ${out}`);
  assert(existsSync(out), 'Custom columns/headers work');
}

// 12. Column alignment
console.log('12. Column alignment');
{
  const out = `${OUT_DIR}/align.png`;
  cleanup(out);
  run(`--data '[{"Left":"L","Center":"C","Right":"R"}]' --align "l,c,r" --output ${out}`);
  assert(existsSync(out), 'Custom alignment works');
}

// 13. No stripe
console.log('13. No stripe mode');
{
  const out = `${OUT_DIR}/no-stripe.png`;
  cleanup(out);
  run(`--data '[{"A":"1"},{"A":"2"},{"A":"3"}]' --no-stripe --output ${out}`);
  assert(existsSync(out), '--no-stripe works');
}

// 14. Custom header color
console.log('14. Custom header color');
{
  const out = `${OUT_DIR}/custom-header.png`;
  cleanup(out);
  run(`--data '[{"X":"1"}]' --header-color "#4CAF50" --output ${out}`);
  assert(existsSync(out), 'Custom header color works');
}

// 15. Error: no data
console.log('15. Error handling: no data');
{
  let errored = false;
  try {
    run(`--output ${OUT_DIR}/shouldfail.png`);
  } catch (e) {
    errored = true;
  }
  assert(errored, 'Fails gracefully with no data');
}

// 16. Error: invalid JSON
console.log('16. Error handling: invalid JSON');
{
  let errored = false;
  try {
    run(`--data 'not json' --output ${OUT_DIR}/shouldfail2.png`);
  } catch (e) {
    errored = true;
  }
  assert(errored, 'Fails on invalid JSON');
}

// 17. Single column table
console.log('17. Single column table');
{
  const out = `${OUT_DIR}/single-col.png`;
  cleanup(out);
  run(`--data '[{"Name":"Solo"}]' --output ${out}`);
  assert(existsSync(out), 'Single column works');
}

// 18. Numeric-only data
console.log('18. Numeric data alignment');
{
  const out = `${OUT_DIR}/numeric.png`;
  cleanup(out);
  run(`--data '[{"Value":100},{"Value":200},{"Value":300}]' --output ${out}`);
  assert(existsSync(out), 'Numeric-only table generates');
}

// 19. Word wrapping
console.log('19. Word wrapping (long text)');
{
  const dataFile = `${OUT_DIR}/longtext.json`;
  const out = `${OUT_DIR}/wrap.png`;
  writeFileSync(dataFile, JSON.stringify([
    {"Feature":"Auto-Detection","Description":"Scans Unicode ranges for Hebrew, Arabic, and Syriac characters to automatically detect right-to-left text layout"}
  ]));
  cleanup(out);
  run(`--data-file ${dataFile} --output ${out}`);
  assert(existsSync(out), 'Wrapped table generates');
  const size = readFileSync(out).length;
  assert(size > 1000, `Wrapped table has content (${size} bytes)`);
}

// 20. Word wrapping disabled
console.log('20. Word wrapping disabled (--no-wrap)');
{
  const dataFile = `${OUT_DIR}/longtext2.json`;
  const outWrap = `${OUT_DIR}/wrap-on.png`;
  const outNoWrap = `${OUT_DIR}/wrap-off.png`;
  writeFileSync(dataFile, JSON.stringify([
    {"Col":"This is a very long text that should definitely wrap to multiple lines when wrapping is enabled because it contains many words that exceed the column width significantly and keeps going on and on"}
  ]));
  cleanup(outWrap); cleanup(outNoWrap);
  run(`--data-file ${dataFile} --max-width 300 --output ${outWrap}`);
  run(`--data-file ${dataFile} --max-width 300 --no-wrap --output ${outNoWrap}`);
  assert(existsSync(outWrap), 'Wrap mode generates');
  assert(existsSync(outNoWrap), 'No-wrap mode generates');
}

// 21. Max lines option
console.log('21. Max lines (--max-lines)');
{
  const dataFile = `${OUT_DIR}/maxlines.json`;
  const out2 = `${OUT_DIR}/maxlines-2.png`;
  const out5 = `${OUT_DIR}/maxlines-5.png`;
  writeFileSync(dataFile, JSON.stringify([
    {"Text":"Word one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty"}
  ]));
  cleanup(out2); cleanup(out5);
  run(`--data-file ${dataFile} --max-lines 2 --output ${out2}`);
  run(`--data-file ${dataFile} --max-lines 5 --output ${out5}`);
  assert(existsSync(out2), '--max-lines 2 generates');
  assert(existsSync(out5), '--max-lines 5 generates');
}

// 22. Emoji rendering
console.log('22. Emoji in cells');
{
  const dataFile = `${OUT_DIR}/emoji.json`;
  const out = `${OUT_DIR}/emoji.png`;
  writeFileSync(dataFile, JSON.stringify([
    {"Status":"✅ Live","Rating":"🔥🔥🔥"},
    {"Status":"❌ Down","Rating":"😩"}
  ]));
  cleanup(out);
  run(`--data-file ${dataFile} --dark --output ${out}`);
  assert(existsSync(out), 'Emoji table generates');
  const size = readFileSync(out).length;
  assert(size > 2000, `Emoji table has substantial content (${size} bytes)`);
}

// 23. Mixed emoji + text + RTL
console.log('23. Mixed emoji + Hebrew RTL');
{
  const dataFile = `${OUT_DIR}/emoji-rtl.json`;
  const out = `${OUT_DIR}/emoji-rtl.png`;
  writeFileSync(dataFile, JSON.stringify([
    {"שם":"דני","סטטוס":"✅ פעיל","דירוג":"🔥🔥"}
  ]));
  cleanup(out);
  run(`--data-file ${dataFile} --dark --output ${out}`);
  assert(existsSync(out), 'Emoji + RTL generates');
}

// 24. Title with emoji
console.log('24. Title with emoji');
{
  const out = `${OUT_DIR}/emoji-title.png`;
  cleanup(out);
  run(`--data '[{"A":"1"}]' --title "🏆 Leaderboard" --dark --output ${out}`);
  assert(existsSync(out), 'Emoji title generates');
}

// 25. Empty string values
console.log('25. Empty string values');
{
  const out = `${OUT_DIR}/empty.png`;
  cleanup(out);
  run(`--data '[{"Name":"Alice","Notes":""},{"Name":"Bob","Notes":"has notes"}]' --output ${out}`);
  assert(existsSync(out), 'Handles empty values');
}

// 26. Many columns
console.log('26. Many columns (8+)');
{
  const dataFile = `${OUT_DIR}/manycols.json`;
  const out = `${OUT_DIR}/manycols.png`;
  writeFileSync(dataFile, JSON.stringify([
    {"A":"1","B":"2","C":"3","D":"4","E":"5","F":"6","G":"7","H":"8"}
  ]));
  cleanup(out);
  run(`--data-file ${dataFile} --output ${out}`);
  assert(existsSync(out), '8-column table generates');
}

// 27. Single row with wrapping
console.log('27. Single row with long wrapped text');
{
  const dataFile = `${OUT_DIR}/singlelong.json`;
  const out = `${OUT_DIR}/singlelong.png`;
  writeFileSync(dataFile, JSON.stringify([
    {"Question":"What is the meaning of life, the universe, and everything?","Answer":"42"}
  ]));
  cleanup(out);
  run(`--data-file ${dataFile} --dark --output ${out}`);
  assert(existsSync(out), 'Single row with wrap generates');
}

// ─── Summary ──────────────────────────────────────────

console.log(`\n${'─'.repeat(40)}`);
console.log(`Results: ${passed} passed, ${failed} failed, ${passed + failed} total`);
console.log(`${'─'.repeat(40)}\n`);

// Cleanup
execSync(`rm -rf ${OUT_DIR}`);

process.exit(failed > 0 ? 1 : 0);
```

