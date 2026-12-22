---
name: vestaboard
description: Read and write messages on a Vestaboard using the Vestaboard Cloud API (cloud.vestaboard.com) and optional legacy RW endpoint. Use when asked to display text on a Vestaboard, update a sign/board, show a short status message, render simple pixel-art using color/filled character codes, or retrieve the current board message.
---

# Vestaboard

## Security
- Require a token via environment variables (never inline keys in prompts, logs, or commits).
  - Preferred: `VESTABOARD_TOKEN`
  - Optional legacy fallback: `VESTABOARD_RW_KEY`

## Constraints
- Flagship Vestaboard layout is **6 rows x 22 cols**.
- Text input is formatted to 6x22 by default (uppercase + word wrap; truncates overflow).

## Quick usage (local CLI)

```bash
# from repo root
npm install

# Preview formatting only
node scripts/vb.js preview "Hello from Quarterbridge Farm"

# Read current message (JSON)
node scripts/vb.js read

# Write text
node scripts/vb.js write "EGGS READY"

# Write a numeric layout (6x22 array of character codes)
node scripts/vb.js write-layout content/layouts/forest-depth.json
```

## Sample content
- Numeric layouts live in `content/layouts/*.json`
- Human review previews live in `content/previews/*.md`

## [Additional Markdown]

### ENV.md

# Environment variables (Vestaboard)

Do **not** upload tokens to ClawHub or commit them to git.

Set one of the following at runtime:

- `VESTABOARD_TOKEN` (preferred) — used as `X-Vestaboard-Token` for the Cloud API
- `VESTABOARD_RW_KEY` (legacy) — used as `X-Vestaboard-Read-Write-Key` for the legacy endpoint

Optional:
- `VESTABOARD_API_BASE` (default: `https://cloud.vestaboard.com/`)

### content/previews/chicken-silhouette.md

# CHICKEN SILHOUETTE (preview)

Legend: ⬛ body (filled), 🟥 comb, 🟧 beak, 🟨 eye highlight, 🟦 background

```
🟦🟦🟦🟦🟦🟦🟦🟦🟦🟥🟥🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦
🟦🟦🟦🟦🟦🟦🟦🟥⬛⬛⬛🟧🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦
🟦🟦🟦🟦🟦🟦⬛⬛⬛⬛⬛⬛🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦
🟦🟦🟦🟦🟦⬛⬛⬛⬛⬛⬛⬛⬛⬛🟦🟦🟦🟦🟦🟦🟦🟦
🟦🟦🟦🟦🟦🟦🟦⬛⬛🟦⬛⬛🟦⬛⬛🟦🟦🟦🟦🟦🟦🟦
🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩
```

### content/previews/egg-nest.md

# EGG NEST (preview)

Legend: 🟩 nest, ⬜ eggs

```
🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦
🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦
🟦🟦🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟦🟦
🟦🟩🟩🟩⬜⬜🟩🟩⬜⬜🟩🟩⬜⬜🟩🟩⬜⬜🟩🟩🟩🟦
🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩
🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩
```

### content/previews/forest-depth.md

# FOREST DEPTH (preview)

Legend: 🟦 sky, 🟩 ground, 🟫 near trunks, ⬛ mid trunks, 🟪 far haze

(22 x 6)

```
🟪🟦🟦🟦🟦🟦🟪🟦🟦🟦🟦🟦🟦🟪🟦🟦🟦🟦🟦🟪🟦🟦
🟦⬛🟦🟦⬛🟦🟦🟦⬛🟦🟦🟦🟦⬛🟦🟦🟦⬛🟦🟦🟦🟦
🟦🟫🟫🟦🟦🟫🟦🟦🟫🟫🟦🟦🟦🟦🟫🟦🟦🟦🟫🟫🟦🟦
🟦🟫🟫🟫🟦🟦🟦🟫🟫🟦🟦🟦🟫🟫🟫🟦🟦🟦🟦🟫🟫🟦
🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩
🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩
```

### content/previews/maple-fall.md

# MAPLE FALL (preview)

Legend: 🟦 sky, 🟧/🟨 leaves, ⬛ trunk, 🟩 ground

```
🟦🟦🟦🟦🟧🟦🟦🟦🟨🟦🟦🟦🟧🟦🟦🟦🟨🟦🟦🟦🟦🟦
🟦🟦🟦🟧🟦🟦🟦🟨🟦🟦🟦🟧🟦🟦🟦🟨🟦🟦🟦🟦🟦🟦
🟦🟦🟧🟦🟦🟦🟨🟦🟦🟦🟧🟦🟦🟦🟨🟦🟦🟦🟦🟦🟦🟦
🟦🟦🟦🟦🟦🟦🟦⬛⬛⬛⬛⬛⬛🟦🟦🟦🟦🟦🟦🟦🟦🟦
🟦🟦🟦🟦🟦🟦🟦🟦⬛⬛⬛⬛🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦
🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩
```

### content/previews/pine-night.md

# PINE NIGHT (preview)

Legend: 🟪/🟦 night sky, ⬜ moon, 🟩 pines

```
🟪🟪🟦🟦🟦🟦🟦🟦⬜🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦🟪🟪
🟪🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦🟪
🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦
🟦🟦🟩🟦🟦🟩🟦🟦🟩🟦🟦🟩🟦🟦🟩🟦🟦🟩🟦🟦🟩🟦
🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩
🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩
```

### content/previews/sunrise-ridge.md

# SUNRISE RIDGE (preview)

Legend: 🟪/🟦 sky, 🟨 sun glow, ⬜ sun, ⬛ ridge silhouette

```
🟪🟪🟦🟦🟦🟦🟦🟨🟨⬜🟨🟨🟦🟦🟦🟦🟦🟦🟦🟦🟪🟪
🟪🟦🟦🟦🟦🟦🟨🟨🟨🟨🟨🟨🟨🟦🟦🟦🟦🟦🟦🟦🟦🟪
🟦🟦🟦🟦🟦🟨🟨🟨🟨🟨🟨🟨🟨🟨🟦🟦🟦🟦🟦🟦🟦🟦
🟦🟦🟦🟦⬛⬛⬛⬛⬛⬛⬛⬛⬛⬛⬛⬛⬛🟦🟦🟦🟦🟦
🟦🟦🟦⬛⬛⬛⬛⬛⬛⬛⬛⬛⬛⬛⬛⬛⬛⬛🟦🟦🟦🟦
🟦🟦⬛⬛⬛⬛⬛⬛⬛⬛⬛⬛⬛⬛⬛⬛⬛⬛⬛🟦🟦🟦
```

### references/character-codes.md

# Vestaboard Character Codes

Source: https://docs.vestaboard.com/docs/characterCodes/

Vestaboard encodes every flap as an integer character code. You can POST a full `layout` (array of arrays of codes) to the Cloud API, or use `text` for simple messages.

| Preview | Name | Code | Notes |
|---:|---|---:|---|
| (blank) | Blank | 0 | Black-on-black Vestaboard / white-on-white Vestaboard |
| A | A | 1 |  |
| B | B | 2 |  |
| C | C | 3 |  |
| D | D | 4 |  |
| E | E | 5 |  |
| F | F | 6 |  |
| G | G | 7 |  |
| H | H | 8 |  |
| I | I | 9 |  |
| J | J | 10 |  |
| K | K | 11 |  |
| L | L | 12 |  |
| M | M | 13 |  |
| N | N | 14 |  |
| O | O | 15 |  |
| P | P | 16 |  |
| Q | Q | 17 |  |
| R | R | 18 |  |
| S | S | 19 |  |
| T | T | 20 |  |
| U | U | 21 |  |
| V | V | 22 |  |
| W | W | 23 |  |
| X | X | 24 |  |
| Y | Y | 25 |  |
| Z | Z | 26 |  |
| 1 | One | 27 |  |
| 2 | Two | 28 |  |
| 3 | Three | 29 |  |
| 4 | Four | 30 |  |
| 5 | Five | 31 |  |
| 6 | Six | 32 |  |
| 7 | Seven | 33 |  |
| 8 | Eight | 34 |  |
| 9 | Nine | 35 |  |
| 0 | Zero | 36 |  |
| ! | Exclamation Mark | 37 |  |
| @ | At | 38 |  |
| # | Pound | 39 |  |
| $ | Dollar | 40 |  |
| ( | Left Parenthesis | 41 |  |
| ) | Right Parenthesis | 42 |  |
| - | Hyphen | 44 |  |
| + | Plus | 46 |  |
| & | Ampersand | 47 |  |
| = | Equal | 48 |  |
| ; | Semicolon | 49 |  |
| : | Colon | 50 |  |
| ' | Single Quote | 52 |  |
| " | Double Quote | 53 |  |
| % | Percent | 54 |  |
| , | Comma | 55 |  |
| . | Period | 56 |  |
| / | Slash | 59 |  |
| ? | Question Mark | 60 |  |
| ° | Degree | 62 | Vestaboard Flagship only |
| ♥ | Heart | 62 | Vestaboard Note only |
| (red) | Red | 63 |  |
| (orange) | Orange | 64 |  |
| (yellow) | Yellow | 65 |  |
| (green) | Green | 66 |  |
| (blue) | Blue | 67 |  |
| (violet) | Violet | 68 |  |
| (white) | White | 69 | For the Local API this is black on a white Vestaboard |
| (black) | Black | 70 | For the Local API this is white on a white Vestaboard |
| (filled) | Filled | 71 | White-on-black / black-on-white; not available for the Local API |

### references/formatting.md

# Vestaboard formatting notes

- Target grid: 6 rows x 22 columns (132 chars total)
- Recommended: uppercase normalization
- Prefer word-wrapping; if a single word exceeds remaining space in a line, hard-wrap it.
- Common policy modes:
  - wrap+truncate (default)
  - wrap+error (reject if overflow)
  - truncate (no wrap)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "seidprojects",
  "slug": "vestaboard",
  "displayName": "Vestaboard",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769993405119,
    "commit": "https://github.com/clawdbot/skills/commit/a4e2e99697cf6a5013d1356478570fb6ae3502f4"
  },
  "history": []
}
```

### content/layouts/chicken-silhouette.json

```json
[
  [67,67,67,67,67,67,67,67,67,63,63,67,67,67,67,67,67,67,67,67,67,67],
  [67,67,67,67,67,67,67,63,71,71,71,64,67,67,67,67,67,67,67,67,67,67],
  [67,67,67,67,67,67,71,71,71,71,71,71,67,67,67,67,67,67,67,67,67,67],
  [67,67,67,67,67,71,71,71,71,71,71,71,71,71,67,67,67,67,67,67,67,67],
  [67,67,67,67,67,67,67,71,71,67,71,71,67,71,71,67,67,67,67,67,67,67],
  [66,66,66,66,66,66,66,66,66,66,66,66,66,66,66,66,66,66,66,66,66,66]
]
```

### content/layouts/egg-nest.json

```json
[
  [67,67,67,67,67,67,67,67,67,67,67,67,67,67,67,67,67,67,67,67,67,67],
  [67,67,67,67,67,67,67,67,67,67,67,67,67,67,67,67,67,67,67,67,67,67],
  [67,67,66,66,66,66,66,66,66,66,66,66,66,66,66,66,66,66,66,66,67,67],
  [67,66,66,66,69,69,66,66,69,69,66,66,69,69,66,66,69,69,66,66,66,67],
  [66,66,66,66,66,66,66,66,66,66,66,66,66,66,66,66,66,66,66,66,66,66],
  [66,66,66,66,66,66,66,66,66,66,66,66,66,66,66,66,66,66,66,66,66,66]
]
```

### content/layouts/forest-depth.json

```json
[
  [68,67,67,67,67,67,68,67,67,67,67,67,67,68,67,67,67,67,67,68,67,67],
  [67,71,67,67,71,67,67,67,71,67,67,67,67,71,67,67,67,71,67,67,67,67],
  [67,64,64,67,67,64,67,67,64,64,67,67,67,67,64,67,67,67,64,64,67,67],
  [67,64,64,64,67,67,67,64,64,67,67,67,64,64,64,67,67,67,67,64,64,67],
  [66,66,66,66,66,66,66,66,66,66,66,66,66,66,66,66,66,66,66,66,66,66],
  [66,66,66,66,66,66,66,66,66,66,66,66,66,66,66,66,66,66,66,66,66,66]
]
```

### content/layouts/maple-fall.json

```json
[
  [67,67,67,67,64,67,67,67,65,67,67,67,64,67,67,67,65,67,67,67,67,67],
  [67,67,67,64,67,67,67,65,67,67,67,64,67,67,67,65,67,67,67,67,67,67],
  [67,67,64,67,67,67,65,67,67,67,64,67,67,67,65,67,67,67,67,67,67,67],
  [67,67,67,67,67,67,67,71,71,71,71,71,71,67,67,67,67,67,67,67,67,67],
  [67,67,67,67,67,67,67,67,71,71,71,71,67,67,67,67,67,67,67,67,67,67],
  [66,66,66,66,66,66,66,66,66,66,66,66,66,66,66,66,66,66,66,66,66,66]
]
```

### content/layouts/pine-night.json

```json
[
  [68,68,67,67,67,67,67,67,69,67,67,67,67,67,67,67,67,67,67,67,68,68],
  [68,67,67,67,67,67,67,67,67,67,67,67,67,67,67,67,67,67,67,67,67,68],
  [67,67,67,67,67,67,67,67,67,67,67,67,67,67,67,67,67,67,67,67,67,67],
  [67,67,66,67,67,66,67,67,66,67,67,66,67,67,66,67,67,66,67,67,66,67],
  [66,66,66,66,66,66,66,66,66,66,66,66,66,66,66,66,66,66,66,66,66,66],
  [66,66,66,66,66,66,66,66,66,66,66,66,66,66,66,66,66,66,66,66,66,66]
]
```

### content/layouts/sunrise-ridge.json

```json
[
  [68,68,67,67,67,67,67,65,65,69,65,65,67,67,67,67,67,67,67,67,68,68],
  [68,67,67,67,67,67,65,65,65,65,65,65,65,67,67,67,67,67,67,67,67,68],
  [67,67,67,67,67,65,65,65,65,65,65,65,65,65,67,67,67,67,67,67,67,67],
  [67,67,67,67,71,71,71,71,71,71,71,71,71,71,71,71,71,67,67,67,67,67],
  [67,67,67,71,71,71,71,71,71,71,71,71,71,71,71,71,71,71,67,67,67,67],
  [67,67,71,71,71,71,71,71,71,71,71,71,71,71,71,71,71,71,71,67,67,67]
]
```

### package.json

```json
{
  "name": "openclaw-skill-vestaboard",
  "version": "0.1.0",
  "private": true,
  "type": "module",
  "license": "MIT",
  "scripts": {
    "vb": "node scripts/vb.js",
    "lint": "node -c scripts/vb.js"
  },
  "dependencies": {
    "undici": "^7.3.0"
  }
}
```

### scripts/vb.js

```javascript
#!/usr/bin/env node
import { request } from 'undici';
import { readFileSync } from 'node:fs';

const API_BASE = (process.env.VESTABOARD_API_BASE || 'https://cloud.vestaboard.com/').replace(/\/+$/, '/');

// Preferred auth (Cloud API)
const TOKEN = process.env.VESTABOARD_TOKEN;
// Legacy auth (rw.vestaboard.com header)
const RW_KEY = process.env.VESTABOARD_RW_KEY;

function usage() {
  console.error('Usage: vb.js <read|preview|write|write-layout> <text-or-path?>');
  process.exit(2);
}

function authHeaders() {
  if (TOKEN) return { 'X-Vestaboard-Token': TOKEN };
  if (RW_KEY) return { 'X-Vestaboard-Read-Write-Key': RW_KEY };
  return null;
}

function normalizeText(s) {
  return String(s ?? '').toUpperCase();
}

function wrapToLines(text, width = 22, height = 6) {
  const t = normalizeText(text).replace(/\s+/g, ' ').trim();
  if (!t) return Array.from({ length: height }, () => ' '.repeat(width));

  const words = t.split(' ');
  const lines = [];
  let line = '';

  const pushLine = (s) => {
    lines.push(s.padEnd(width, ' '));
  };

  for (let w of words) {
    while (w.length > width) {
      // hard wrap long word
      const chunk = w.slice(0, width);
      w = w.slice(width);
      if (line) {
        pushLine(line);
        line = '';
      }
      pushLine(chunk);
      if (lines.length >= height) return lines.slice(0, height);
    }

    const candidate = line ? `${line} ${w}` : w;
    if (candidate.length <= width) {
      line = candidate;
      continue;
    }

    pushLine(line);
    line = w;
    if (lines.length >= height) return lines.slice(0, height);
  }

  if (lines.length < height) pushLine(line);
  while (lines.length < height) pushLine('');
  return lines.slice(0, height);
}

function linesToText(lines) {
  return lines.map((l) => l.slice(0, 22).padEnd(22, ' ')).join('\n');
}

async function vbRead() {
  const headers = authHeaders();
  if (!headers) throw new Error('Missing VESTABOARD_TOKEN (preferred) or VESTABOARD_RW_KEY (legacy)');
  const res = await request(API_BASE, {
    method: 'GET',
    headers: { ...headers, 'Content-Type': 'application/json' }
  });
  const body = await res.body.text();
  if (res.statusCode >= 400) throw new Error(`HTTP ${res.statusCode}: ${body}`);
  process.stdout.write(body + (body.endsWith('\n') ? '' : '\n'));
}

async function vbWriteText(text) {
  const headers = authHeaders();
  if (!headers) throw new Error('Missing VESTABOARD_TOKEN (preferred) or VESTABOARD_RW_KEY (legacy)');
  const lines = wrapToLines(text);
  const payload = JSON.stringify({ text: linesToText(lines) });
  const res = await request(API_BASE, {
    method: 'POST',
    headers: {
      ...headers,
      'Content-Type': 'application/json'
    },
    body: payload
  });
  const body = await res.body.text();
  if (res.statusCode >= 400) throw new Error(`HTTP ${res.statusCode}: ${body}`);
  process.stdout.write(body + (body.endsWith('\n') ? '' : '\n'));
}

async function vbWriteLayout(path) {
  const headers = authHeaders();
  if (!headers) throw new Error('Missing VESTABOARD_TOKEN (preferred) or VESTABOARD_RW_KEY (legacy)');
  const raw = readFileSync(path, 'utf8');
  const layout = JSON.parse(raw);
  const payload = JSON.stringify(layout);
  const res = await request(API_BASE, {
    method: 'POST',
    headers: {
      ...headers,
      'Content-Type': 'application/json'
    },
    body: payload
  });
  const body = await res.body.text();
  if (res.statusCode >= 400) throw new Error(`HTTP ${res.statusCode}: ${body}`);
  process.stdout.write(body + (body.endsWith('\n') ? '' : '\n'));
}

async function main() {
  const [cmd, ...rest] = process.argv.slice(2);
  if (!cmd) usage();

  if (cmd === 'read') return vbRead();
  if (cmd === 'preview') {
    const text = rest.join(' ');
    const lines = wrapToLines(text);
    process.stdout.write(linesToText(lines) + '\n');
    return;
  }
  if (cmd === 'write') {
    const text = rest.join(' ');
    return vbWriteText(text);
  }
  if (cmd === 'write-layout') {
    const path = rest[0];
    if (!path) usage();
    return vbWriteLayout(path);
  }

  usage();
}

main().catch((err) => {
  console.error(err?.stack || String(err));
  process.exit(1);
});
```

