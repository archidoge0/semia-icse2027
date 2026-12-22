---
name: cdp-browser
description: CDP browser control at localhost:9222. Use when you need to inspect tabs, take screenshots, navigate, scroll, post to X, or run JS in a persistent browser session (e.g. logged into X, Gmail).
---

# cdp-browser

CLI for Chrome/Chromium at localhost:9222. Inspect tabs, take screenshots, navigate, scroll, post to X, or run JS in a persistent browser session.

**Prerequisites:** Chromium running with `--remote-debugging-port=9222`. Docker Compose or a local Chrome with remote debugging enabled.

## Commands

Run from the skill dir (`bin/` scripts):

| Command | Description |
|---------|-------------|
| `status` | List all tabs (JSON from CDP) |
| `tabs` | Same as status |
| `new <url>` | Open new tab |
| `goto <tabId> <url>` | Navigate tab to URL |
| `snapshot <tabId>` | Full-page screenshot (PNG) |
| `close-popup <tabId>` | Dismiss dialogs/modals |
| `scroll <tabId> <px\|sel> [down\|up]` | Scroll by pixels or selector |
| `tweet <tabId> "text"` | Post tweet (tab must be on X) |
| `eval <tabId> "js"` | Run JS in tab, return result |

## Scripts

- **cdp.js** — curl/fetch wrapper for CDP HTTP API (`/json`, `/json/list`, `/json/new`)
- **pw.js** — Playwright connect to browser, runs snapshot/goto/scroll/tweet/eval

## Security

See [SECURITY.md](SECURITY.md) for mitigations and operational notes.

**Source:** https://github.com/gostlightai/cdp-browser

## [Additional Markdown]

### README.md

# cdp-browser

CDP browser control skill for OpenClaw. CLI for Chrome/Chromium at localhost:9222.

## Install

```bash
cd skills/cdp-browser
npm install
```

## Prerequisites

Chromium running with `--remote-debugging-port=9222` (Docker Compose or local Chrome).

## Usage

See [SKILL.md](SKILL.md) for commands and usage. Run `bin/` scripts from the skill dir.

## Security

See [SECURITY.md](SECURITY.md) for security considerations and mitigations.

### SECURITY.md

# Security Considerations

## Implemented Protections

| Risk | Mitigation |
|------|------------|
| **Scroll selector injection** | `page.evaluate((sel) => ..., target)` passes selector as parameter—no string interpolation into JS |
| **Snapshot path traversal** | `tabId` sanitized to `[A-Za-z0-9_-]`; output path uses `path.join(__dirname, ...)` |
| **cdp.js command injection** | Payloads built with `JSON.stringify`; single quotes escaped for shell |
| **bin/new URL injection** | JSON built via `node -e "JSON.stringify(...)"` instead of string interpolation |
| **cdp.js gotoTab** | `tabId` sanitized before use in URL path |

## Intentional Behavior

- **eval** — Runs arbitrary JS in the page context. By design for automation; caller is trusted.
- **localhost:9222** — CDP binds local only; no remote exposure by default.

## Operational Notes

- CDP on port 9222 has full browser control; keep it local or behind auth.
- **tweet** posts to X using the logged-in session; the agent can post on behalf of the user.
- Screenshots may capture sensitive page content; store in a private location.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "gostlightai",
  "slug": "cdp-browser",
  "displayName": "CDP Browser",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771625283756,
    "commit": "https://github.com/openclaw/skills/commit/bdfca37348fcc49394145871bf08b391cf14b094"
  },
  "history": []
}
```

### cdp.js

```javascript
// cdp.js - CDP wrapper using curl/json
const { execSync } = require('child_process');

const CDP_URL = 'http://localhost:9222/json';

function status() {
  return JSON.parse(execSync(`curl -s ${CDP_URL}`).toString());
}

function listTabs() {
  return JSON.parse(execSync(`curl -s ${CDP_URL}/list`).toString());
}

function newTab(url) {
  const payload = JSON.stringify({ url: String(url) });
  return JSON.parse(execSync(`curl -s -X PUT -H "Content-Type: application/json" -d '${payload.replace(/'/g, "'\\''")}' ${CDP_URL}/new`).toString());
}

function gotoTab(tabId, url) {
  const safeId = String(tabId).replace(/[^A-Za-z0-9_-]/g, '');
  const payload = JSON.stringify({ url: String(url) });
  return JSON.parse(execSync(`curl -s -X PUT -H "Content-Type: application/json" -d '${payload.replace(/'/g, "'\\''")}' ${CDP_URL}/runtime/activate/${safeId}`).toString());
}

function evaluate(tabId, js) {
  // Note: For full CDP eval, use pw.js instead
  return null;
}

module.exports = { status, listTabs, newTab, gotoTab, evaluate };
```

### package.json

```json
{
  "name": "cdp-browser",
  "version": "1.0.0",
  "description": "CDP browser control skill for OpenClaw",
  "main": "pw.js",
  "dependencies": {
    "playwright": "^1.48.0"
  },
  "keywords": ["openclaw", "skill", "cdp", "browser", "chromium"],
  "license": "MIT",
  "repository": {
    "type": "git",
    "url": "https://github.com/gostlightai/cdp-browser"
  }
}
```

### pw.js

```javascript
const playwright = require('playwright');
const fs = require('fs');
const path = require('path');

(async () => {
  const args = process.argv.slice(2);
  const action = args[0];
  if (!action) {
    console.log('Usage: node pw.js <action> <tabId> [args...]');
    process.exit(1);
  }
  const tabId = args[1];
  if (!tabId) {
    console.error('Missing tabId');
    process.exit(1);
  }

  // Fetch tabs to get wsEndpoint
  const tabsResp = await fetch('http://localhost:9222/json/list');
  if (!tabsResp.ok) throw new Error('Browser not available at localhost:9222');
  const tabs = await tabsResp.json();
  const tab = tabs.find(t => t.id === tabId);
  if (!tab) {
    console.error(`Tab ${tabId} not found. Available: ${tabs.map(t=>t.id).join(', ')}`);
    process.exit(1);
  }
  const browser = await playwright.chromium.connectOverCDP('http://localhost:9222');
  const allPages = browser.contexts().flatMap(c => c.pages());
  const tabIndex = tabs.filter(t => t.type === 'page').findIndex(t => t.id === tabId);
  const page = tabIndex >= 0 ? allPages[tabIndex] : allPages.find(p => p.url() === tab.url) || allPages[0];
  if (!page) throw new Error(`Could not find page for tab ${tabId}`);

  try {
    switch (action) {
      case 'snapshot':
        const safeId = String(tabId).replace(/[^A-Za-z0-9_-]/g, '');
        const pngPath = path.join(__dirname, `snapshot-${safeId}.png`);
        await page.screenshot({ path: pngPath, fullPage: true });
        console.log(`Snapshot saved: ${pngPath}`);
        break;
      case 'goto':
        const url = args[2];
        if (!url) throw new Error('Missing url');
        await page.goto(url, { waitUntil: 'networkidle' });
        console.log(`Navigated to ${url}`);
        break;
      case 'close-popup':
        await page.evaluate(() => {
          Array.from(document.querySelectorAll('[role="dialog"], .modal, .popup, [role="dialogue"]')).forEach(el => {
            el.remove?.() || (el.style.display = 'none');
            el.style.visibility = 'hidden';
          });
        });
        console.log('Popups closed');
        break;
      case 'scroll':
        const target = args[2];
        const dir = args[3] || 'down';
        const amount = parseInt(target, 10);
        if (!isNaN(amount) && amount >= 0 && amount <= 1e7) {
          const delta = dir === 'up' ? -amount : amount;
          await page.evaluate((d) => window.scrollBy(0, d), delta);
        } else {
          await page.evaluate((sel) => document.querySelector(sel)?.scrollIntoView({ block: 'center' }), target);
        }
        console.log(`Scrolled ${target} ${dir}`);
        break;
      case 'tweet':
        let text = args.slice(2).join(' ');
        if (!text) throw new Error('Missing text');
        // Try to open compose
        try {
          await page.click('[data-testid="tweetButtonInline"], [aria-label*="Tweet"], [data-testid="SideNav_NewTweet_Button"]', { timeout: 3000 });
        } catch (e) {
          console.log('Compose button not found, trying goto');
          await page.goto('https://x.com/compose/post');
        }
        // Wait for textbox
        await page.waitForSelector('div[role="textbox"][contenteditable="true"], div[data-testid="tweetTextarea_0"]', { timeout: 10000 });
        await page.fill('div[role="textbox"][contenteditable="true"]', text);
        await page.click('[data-testid="tweetButtonInline"]');
        console.log(`Tweet posted: ${text}`);
        break;
      case 'eval':
        const code = args.slice(2).join(' ');
        const result = await page.evaluate(code);
        console.log('Eval result:', result);
        break;
      default:
        throw new Error(`Unknown action: ${action}`);
    }
  } finally {
    await browser.close();
  }
})().catch(err => {
  console.error(err.message || err);
  process.exit(1);
});
```

### scripts/cdp.js

```javascript
// cdp.js - Simple CDP HTTP client using fetch&#10;&#10;async function cdp(endpoint, options = {}) {&#10;  const url = `http://localhost:9222${endpoint}`;&#10;  const resp = await fetch(url, options);&#10;  if (!resp.ok) throw new Error(`CDP error: ${resp.status}`);&#10;  return resp.json ? await resp.json() : await resp.text();&#10;}&#10;&#10;// CLI example: node scripts/cdp.js list&#10;if (require.main === module) {&#10;  const args = process.argv.slice(2);&#10;  const path = args[0] || &#39;/json&#39;;&#10;  cdp(path).then(console.log).catch(console.error);&#10;}&#10;&#10;module.exports = { cdp };
```

