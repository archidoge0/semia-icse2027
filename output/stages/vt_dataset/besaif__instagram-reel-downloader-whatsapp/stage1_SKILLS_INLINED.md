---
name: instagram-reel-downloader-whatsapp
description: Download an Instagram Reel via sssinstagram.com and return it as a WhatsApp-ready video file. Use when a reel URL is provided and yt-dlp is blocked or not preferred.
---

# Instagram Reel via sssinstagram

## Requirements

- Node.js 18+.
- `playwright-core` installed in the runtime.
- Chromium-compatible browser binary available via:
  - `BROWSER_EXECUTABLE_PATH` (preferred), or
  - default `/usr/bin/brave-browser`.

## Environment variables

- `OPENCLAW_WORKSPACE` (optional): workspace root used for output path.
- `REEL_DOWNLOAD_DIR` (optional): explicit download directory override.
- `BROWSER_EXECUTABLE_PATH` (optional): browser binary path override.

1. Validate input URL.
   - Accept only `https://www.instagram.com/reel/...` (or `/reels/...`) links.

2. Run downloader automation script.
   - Execute:
     - `node scripts/download_via_sss.mjs "<instagram-url>"`
   - On success it prints:
     - `MEDIA_PATH=<absolute path>`

3. Send the file to user on WhatsApp.
   - Use `message` `action=send` with `media` set to `MEDIA_PATH`.
   - Add a small caption like `Done 🐾`.

4. If the site blocks automation.
   - Retry once after a short wait.
   - If it still fails, report failure cleanly and ask user for another link.

## Notes
- Uses `BROWSER_EXECUTABLE_PATH` if set, otherwise defaults to `/usr/bin/brave-browser`.
- Saves videos to `REEL_DOWNLOAD_DIR` when set, else `<workspace>/downloads` (`OPENCLAW_WORKSPACE` or current working directory).
- Uses Playwright (`playwright-core`) in headless mode.
- Optional cleanup script: `bash scripts/cleanup_reels.sh 30` (minutes to retain, default 30).
- For user privacy, do not store links longer than needed for the download run.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "besaif",
  "slug": "instagram-reel-downloader-whatsapp",
  "displayName": "Instagram Reel Downloader (WhatsApp)",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771481640864,
    "commit": "https://github.com/openclaw/skills/commit/c53a5ecdefcdae98be8ad5e43a55df5ac6c0a391"
  },
  "history": []
}
```

### scripts/cleanup_reels.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

KEEP_MINUTES="${1:-30}"
WORKSPACE_ROOT="${OPENCLAW_WORKSPACE:-$(pwd)}"
DIR="${REEL_DOWNLOAD_DIR:-$WORKSPACE_ROOT/downloads}"

if [[ ! -d "$DIR" ]]; then
  exit 0
fi

# Remove only reel downloads created by this workflow
find "$DIR" -maxdepth 1 -type f \
  \( -name 'reel-*.mp4' -o -name 'reel-*.mov' -o -name 'reel-*.mkv' -o -name 'reel-*.webm' \) \
  -mmin +"$KEEP_MINUTES" -print -delete
```

### scripts/download_via_sss.mjs

```
#!/usr/bin/env node
import fs from 'node:fs';
import path from 'node:path';
import { chromium } from 'playwright-core';

const url = process.argv[2];
if (!url) {
  console.error('ERROR=MISSING_URL');
  process.exit(2);
}
if (!/^https?:\/\/(www\.)?instagram\.com\/(reel|reels)\//i.test(url)) {
  console.error('ERROR=INVALID_URL');
  process.exit(3);
}

const WORKSPACE_ROOT = process.env.OPENCLAW_WORKSPACE || process.cwd();
const OUT_DIR = process.env.REEL_DOWNLOAD_DIR
  ? path.resolve(process.env.REEL_DOWNLOAD_DIR)
  : path.resolve(WORKSPACE_ROOT, 'downloads');
fs.mkdirSync(OUT_DIR, { recursive: true });

const executablePath = process.env.BROWSER_EXECUTABLE_PATH || '/usr/bin/brave-browser';
if (!fs.existsSync(executablePath)) {
  console.error(`ERROR=BROWSER_NOT_FOUND:${executablePath}`);
  process.exit(4);
}

const browser = await chromium.launch({
  executablePath,
  headless: true,
  args: ['--no-sandbox', '--disable-dev-shm-usage']
});

const context = await browser.newContext({
  userAgent: 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/123.0.0.0 Safari/537.36',
  acceptDownloads: true,
});

const page = await context.newPage();

try {
  await page.goto('https://sssinstagram.com/reels-downloader', { waitUntil: 'domcontentloaded', timeout: 60000 });

  const inputSelectors = [
    '#input',
    'input.form__input',
    'input[type="text"]',
    'input[type="url"]',
    'input[placeholder*="Paste" i]',
    'input[placeholder*="Instagram" i]',
    'input[name*="url" i]',
    'input[id*="url" i]',
  ];

  let inputFound = false;
  for (const sel of inputSelectors) {
    const el = page.locator(sel).first();
    if (await el.count()) {
      await el.fill(url);
      inputFound = true;
      break;
    }
  }
  if (!inputFound) {
    throw new Error('INPUT_NOT_FOUND');
  }

  const submitSelectors = [
    'button:has-text("Download")',
    'button:has-text("Get")',
    'input[type="submit"]',
    'button[type="submit"]',
  ];

  let clicked = false;
  for (const sel of submitSelectors) {
    const btn = page.locator(sel).first();
    if (await btn.count()) {
      await btn.click({ timeout: 10000 });
      clicked = true;
      break;
    }
  }
  if (!clicked) throw new Error('SUBMIT_NOT_FOUND');

  await page.waitForTimeout(3000);

  const directLinkCandidates = page.locator('a[href*="cdn"], a[href*=".mp4"], a:has-text("Download")');
  const candidateCount = await directLinkCandidates.count();

  let mediaPath = '';
  if (candidateCount > 0) {
    for (let i = 0; i < candidateCount; i++) {
      const a = directLinkCandidates.nth(i);
      const href = await a.getAttribute('href');
      if (!href) continue;
      if (!href.startsWith('http')) continue;

      const filename = `reel-${Date.now()}-${i}.mp4`;
      const outFile = path.join(OUT_DIR, filename);

      const resp = await fetch(href, {
        headers: {
          'user-agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/123.0.0.0 Safari/537.36',
          'referer': 'https://www.instagram.com/'
        }
      });
      if (!resp.ok) continue;
      const ctype = (resp.headers.get('content-type') || '').toLowerCase();
      const ab = await resp.arrayBuffer();
      const body = Buffer.from(ab);
      if (!body || body.length < 20_000) continue;
      if (!(ctype.includes('video') || href.includes('.mp4'))) continue;

      fs.writeFileSync(outFile, body);
      mediaPath = outFile;
      break;
    }
  }

  if (!mediaPath) {
    const dl = page.locator('a:has-text("Download")').first();
    if (await dl.count()) {
      const [download] = await Promise.all([
        page.waitForEvent('download', { timeout: 30000 }).catch(() => null),
        dl.click().catch(() => null),
      ]);
      if (download) {
        const suggested = download.suggestedFilename() || `reel-${Date.now()}.mp4`;
        const outFile = path.join(OUT_DIR, suggested.replace(/[^a-zA-Z0-9._-]/g, '_'));
        await download.saveAs(outFile);
        mediaPath = outFile;
      }
    }
  }

  if (!mediaPath || !fs.existsSync(mediaPath)) {
    throw new Error('DOWNLOAD_FAILED');
  }

  const ext = path.extname(mediaPath).toLowerCase();
  const stat = fs.statSync(mediaPath);
  if (!['.mp4', '.mov', '.mkv', '.webm'].includes(ext) || stat.size < 20_000) {
    throw new Error('NOT_A_VALID_VIDEO');
  }

  console.log(`MEDIA_PATH=${mediaPath}`);
} catch (err) {
  console.error(`ERROR=${err.message || 'UNKNOWN'}`);
  process.exit(5);
} finally {
  await context.close();
  await browser.close();
}
```

