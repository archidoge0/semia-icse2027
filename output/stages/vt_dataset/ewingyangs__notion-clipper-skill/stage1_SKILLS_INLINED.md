---
name: notion-clipper-skill
description: Clip web pages to Notion. Fetches any URL via Chrome CDP, converts HTML to Markdown, then to Notion blocks, and saves to user-specified Notion database or page. Use when user wants to save/clip a webpage to Notion, or mentions "clip to notion", "save page to notion", "网页剪藏到Notion".
---

# Notion Clipper

Clip any web page to Notion. Uses Chrome CDP for full JavaScript rendering, converts to Markdown, then to Notion blocks.

## Prerequisites

1. **Notion API Key**: Create an integration at https://notion.so/my-integrations
2. **Store the key**:
```bash
mkdir -p ~/.config/notion
echo "ntn_your_key_here" > ~/.config/notion/api_key
```
3. **Share target database/page** with your integration (click "..." → "Connect to" → your integration name)

## First Time Setup

Dependencies are auto-installed when the script runs. No manual setup needed.

## Agent Execution Instructions

**CRITICAL**: Always use the command pattern below. It auto-installs dependencies on first run.

1. Determine this SKILL.md file's directory path as `SKILL_DIR`
2. **Command pattern** (package.json in `scripts/`; always run lazy install first):
```bash
(cd "${SKILL_DIR}/scripts" && (test -d node_modules || npm install) && npx -y tsx main.ts <args>)
```
3. Replace `${SKILL_DIR}` with the actual path (e.g. `/Users/xxx/.claude/skills/notion-clipper-skill`)

## Usage

**IMPORTANT - Use this command pattern for best results:**

```bash
# Recommended: Clear proxy env vars and use tsx runtime
(cd "${SKILL_DIR}/scripts" && (test -d node_modules || npm install) && unset http_proxy https_proxy all_proxy && npx -y tsx main.ts <url> --database-name "Resources")
```

**Why this pattern?**
- `unset http_proxy https_proxy all_proxy` - Avoids ECONNREFUSED from proxy conflicts
- `tsx` runtime - Node.js runtime that properly handles direct connections (bun has proxy issues)
- `(test -d node_modules || npm install)` - Auto-installs dependencies if missing

**If you encounter network issues:**
1. Close any VPN/proxy software
2. Switch to a stable network (mobile hotspot often works)
3. Use the recommended command pattern above

```bash
# Clip to a Notion database by NAME (recommended - searches for database)
(cd "${SKILL_DIR}/scripts" && (test -d node_modules || npm install) && npx -y tsx main.ts <url> --database-name "Resource")

# Clip to a Notion database by ID
(cd "${SKILL_DIR}/scripts" && (test -d node_modules || npm install) && npx -y tsx main.ts <url> --database <database_id>)

# Clip to an existing page (appends blocks)
(cd "${SKILL_DIR}/scripts" && (test -d node_modules || npm install) && npx -y tsx main.ts <url> --page <page_id>)

# List all accessible databases
(cd "${SKILL_DIR}/scripts" && (test -d node_modules || npm install) && npx -y tsx main.ts --list-databases)

# For pages requiring login (wait mode)
(cd "${SKILL_DIR}/scripts" && (test -d node_modules || npm install) && npx -y tsx main.ts <url> --database-name "Resource" --wait)
```

## Options

| Option | Description |
|--------|-------------|
| `<url>` | URL to clip |
| `--database-name, -n <name>` | Target database by name (searches for match) |
| `--database, -d <id>` | Target Notion database by ID |
| `--page, -p <id>` | Target Notion page ID (appends blocks) |
| `--list-databases, -l` | List all accessible databases and exit |
| `--wait, -w` | Wait for user signal before capturing |
| `--timeout, -t <ms>` | Page load timeout (default: 30000) |
| `--no-bookmark` | Don't include bookmark block at top |

## Capture Modes

| Mode | Behavior | Use When |
|------|----------|----------|
| Auto (default) | Capture on network idle | Public pages, static content |
| Wait (`--wait`) | User signals when ready | Login-required, lazy loading, paywalls |

**Wait mode workflow**:
1. Run with `--wait` → Chrome opens, script outputs "Press Enter when ready"
2. Log in or navigate as needed in the browser
3. Press Enter in terminal to trigger capture

## Output Structure

When saving to a **database**, creates a new page with:
- **Name**: Page title
- **URL**: Source URL (if database has URL property)
- **Content**: Bookmark block + converted content blocks

When appending to a **page**, adds:
- Bookmark block (link to source)
- Divider
- Converted content blocks

## Database Setup

For best results, create a Notion database with these properties:
- **Name** (Title) - Required, will contain page title
- **URL** (URL) - Optional, will contain source URL

## Examples

**Clip a tweet to "Resource" database (by name):**
```bash
(cd "${SKILL_DIR}/scripts" && (test -d node_modules || npm install) && unset http_proxy https_proxy all_proxy && npx -y tsx main.ts "https://x.com/dotey/status/123456" -n "Resource")
```

**List all databases first:**
```bash
(cd "${SKILL_DIR}/scripts" && (test -d node_modules || npm install) && unset http_proxy https_proxy all_proxy && npx -y tsx main.ts --list-databases)
```

**Clip article requiring login:**
```bash
(cd "${SKILL_DIR}/scripts" && (test -d node_modules || npm install) && unset http_proxy https_proxy all_proxy && npx -y tsx main.ts "https://medium.com/article" -n "Reading" --wait)
```

**Append to reading notes page:**
```bash
(cd "${SKILL_DIR}/scripts" && (test -d node_modules || npm install) && unset http_proxy https_proxy all_proxy && npx -y tsx main.ts "https://blog.example.com/post" -p xyz789)
```

**Quick alias (add to your ~/.bashrc or ~/.zshrc):**
```bash
alias notion-clip='(cd "${SKILL_DIR}/scripts" && unset http_proxy https_proxy all_proxy && npx -y tsx main.ts)'

# Usage: notion-clip <url> -n "Resources"
```

## How It Works

1. **Fetch**: Launch Chrome via CDP, navigate to URL
2. **Render**: Wait for JavaScript to execute, scroll to trigger lazy loading
3. **Extract**: Run cleanup script to remove ads/nav, extract main content
4. **Convert**: HTML → Markdown → Notion blocks
5. **Save**: Call Notion API to create page or append blocks

## Dependencies

- Chrome/Chromium browser (installed locally)
- Node.js (script runs with `tsx`; Bun may route through proxy and return empty body, use Node)
- Notion API key configured

(Other dependencies auto-install on first run.)

## Environment Variables

| Variable | Description |
|----------|-------------|
| `NOTION_CLIPPER_CHROME_PATH` | Custom Chrome executable path |
| `NOTION_CLIPPER_CHROME_PROFILE_DIR` | Custom Chrome profile directory |
| `https_proxy` / `HTTP_PROXY` | Proxy for Notion API (e.g. `http://127.0.0.1:7890`) |
| `http_proxy` / `HTTPS_PROXY` | Same as above |
| `all_proxy` | Optional, e.g. `socks5://127.0.0.1:7890` |

**Example (proxy on port 7890):**
```bash
export https_proxy=http://127.0.0.1:7890 http_proxy=http://127.0.0.1:7890 all_proxy=socks5://127.0.0.1:7890
```

## Troubleshooting

### Network Issues

| Error | Cause | Solution |
|--------|---------|-----------|
| `ECONNREFUSED 208.103.161.1:443` | DNS returns blocked IP; proxy conflict | 1. Close VPN/proxy software<br>2. Use `unset http_proxy https_proxy all_proxy`<br>3. Switch network (e.g., mobile hotspot) |
| `Notion API returned empty body (status 200)` | Using `bun` which routes through proxy incorrectly | Run with **tsx**: `npx -y tsx main.ts ...` (NOT `bun`) |
| `fetch failed` or `ECONNREFUSED` | Proxy env vars set but Node.js `https` doesn't support them | Either:<br>1. Use network without proxy (unset env vars)<br>2. Ensure proxy allows HTTPS traffic |
| `CloudFlare 403` | Direct IP access triggers security protection | Use hostname instead of IP; ensure proper `Authorization` header |
| Mixed: Sometimes works, sometimes fails | Unstable network or DNS returns different IPs | Script now has **6 retries with exponential backoff** (1s, 2s, 4s, 4s...) |

**Best Practice**: For reliable Notion API access, use a stable network (mobile hotspot often works better than corporate VPN).

### Content Issues

| Error | Cause | Solution |
|--------|---------|-----------|
| `Invalid URL for link` | Notion API rejects non-http(s) URLs | Script now **removes all markdown links** by default to avoid validation errors. Content is preserved, only links are stripped. |

**Note**: The script automatically removes these invalid URL types:
- `javascript:`, `data:`, `file:`, `about:` protocols
- WeChat internal links (`weixin:`, `wx://`)
- Relative paths (`/path`, `./path`)
- Hash-only links (`#anchor`)
- Empty links

### General Issues

- **Chrome not found**: Set `NOTION_CLIPPER_CHROME_PATH` environment variable
- **Timeout errors**: Increase `--timeout` value or use `--wait` mode
- **Content missing**: Try `--wait` mode for dynamic/lazy-loaded pages
- **Notion API error (401/403)**: Check API key validity and integration permissions
- **Notion API error**: Ensure integration has access to target database/page

### Code Optimizations Applied

The following optimizations have been implemented to handle unstable networks and invalid URLs:

1. **Auto-retry mechanism**: Up to 6 retries with exponential backoff (1s → 2s → 4s → 4s...)
2. **Increased timeout**: 30s for Notion API requests (was 25s)
3. **URL cleaning**: Removes invalid URLs before Notion API submission
4. **Using tsx**: Node.js runtime that properly handles direct connections (unlike Bun)

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ewingyangs",
  "slug": "notion-clipper-skill",
  "displayName": "notion-clipper-skill",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770876326699,
    "commit": "https://github.com/openclaw/skills/commit/47df8f213d5ed79d9ef2410d2792523c628cf1fe"
  },
  "history": []
}
```

### scripts/cdp.ts

```typescript
import { spawn, type ChildProcess } from "node:child_process";
import fs from "node:fs";
import { mkdir } from "node:fs/promises";
import net from "node:net";
import process from "node:process";
import WebSocket from "ws";

import { resolveNotionClipperChromeProfileDir } from "./paths.js";
import { CDP_CONNECT_TIMEOUT_MS, NETWORK_IDLE_TIMEOUT_MS } from "./constants.js";

type CdpSendOptions = { sessionId?: string; timeoutMs?: number };

function sleep(ms: number): Promise<void> {
  return new Promise((resolve) => setTimeout(resolve, ms));
}

async function fetchWithTimeout(url: string, init: RequestInit & { timeoutMs?: number } = {}): Promise<Response> {
  const { timeoutMs, ...rest } = init;
  if (!timeoutMs || timeoutMs <= 0) return fetch(url, rest);
  const ctl = new AbortController();
  const t = setTimeout(() => ctl.abort(), timeoutMs);
  try {
    return await fetch(url, { ...rest, signal: ctl.signal });
  } finally {
    clearTimeout(t);
  }
}

export class CdpConnection {
  private ws: WebSocket;
  private nextId = 0;
  private pending = new Map<number, { resolve: (v: unknown) => void; reject: (e: Error) => void; timer: ReturnType<typeof setTimeout> | null }>();
  private eventHandlers = new Map<string, Set<(params: unknown) => void>>();

  private constructor(ws: WebSocket) {
    this.ws = ws;
    this.ws.on("message", (raw: Buffer | string) => {
      try {
        const data = typeof raw === "string" ? raw : raw.toString("utf8");
        const msg = JSON.parse(data) as { id?: number; method?: string; params?: unknown; result?: unknown; error?: { message?: string } };
        if (msg.id) {
          const p = this.pending.get(msg.id);
          if (p) {
            this.pending.delete(msg.id);
            if (p.timer) clearTimeout(p.timer);
            if (msg.error?.message) p.reject(new Error(msg.error.message));
            else p.resolve(msg.result);
          }
        } else if (msg.method) {
          const handlers = this.eventHandlers.get(msg.method);
          if (handlers) {
            for (const h of handlers) h(msg.params);
          }
        }
      } catch {}
    });
    this.ws.on("close", () => {
      for (const [id, p] of this.pending.entries()) {
        this.pending.delete(id);
        if (p.timer) clearTimeout(p.timer);
        p.reject(new Error("CDP connection closed."));
      }
    });
  }

  static async connect(url: string, timeoutMs: number): Promise<CdpConnection> {
    const ws = new WebSocket(url);
    await new Promise<void>((resolve, reject) => {
      const t = setTimeout(() => reject(new Error("CDP connection timeout.")), timeoutMs);
      ws.on("open", () => { clearTimeout(t); resolve(); });
      ws.on("error", () => { clearTimeout(t); reject(new Error("CDP connection failed.")); });
    });
    return new CdpConnection(ws);
  }

  on(event: string, handler: (params: unknown) => void): void {
    let handlers = this.eventHandlers.get(event);
    if (!handlers) {
      handlers = new Set();
      this.eventHandlers.set(event, handlers);
    }
    handlers.add(handler);
  }

  off(event: string, handler: (params: unknown) => void): void {
    this.eventHandlers.get(event)?.delete(handler);
  }

  async send<T = unknown>(method: string, params?: Record<string, unknown>, opts?: CdpSendOptions): Promise<T> {
    const id = ++this.nextId;
    const msg: Record<string, unknown> = { id, method };
    if (params) msg.params = params;
    if (opts?.sessionId) msg.sessionId = opts.sessionId;
    const timeoutMs = opts?.timeoutMs ?? 15_000;
    const out = await new Promise<unknown>((resolve, reject) => {
      const t = timeoutMs > 0 ? setTimeout(() => { this.pending.delete(id); reject(new Error(`CDP timeout: ${method}`)); }, timeoutMs) : null;
      this.pending.set(id, { resolve, reject, timer: t });
      this.ws.send(JSON.stringify(msg));
    });
    return out as T;
  }

  close(): void {
    try { this.ws.close(); } catch {}
  }
}

export async function getFreePort(): Promise<number> {
  return await new Promise((resolve, reject) => {
    const srv = net.createServer();
    srv.unref();
    srv.on("error", reject);
    srv.listen(0, "127.0.0.1", () => {
      const addr = srv.address();
      if (!addr || typeof addr === "string") {
        srv.close(() => reject(new Error("Unable to allocate a free TCP port.")));
        return;
      }
      const port = addr.port;
      srv.close((err) => (err ? reject(err) : resolve(port)));
    });
  });
}

export function findChromeExecutable(): string | null {
  const override = process.env.NOTION_CLIPPER_CHROME_PATH?.trim();
  if (override && fs.existsSync(override)) return override;

  const candidates: string[] = [];
  switch (process.platform) {
    case "darwin":
      candidates.push(
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        "/Applications/Google Chrome Canary.app/Contents/MacOS/Google Chrome Canary",
        "/Applications/Google Chrome Beta.app/Contents/MacOS/Google Chrome Beta",
        "/Applications/Chromium.app/Contents/MacOS/Chromium",
        "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge"
      );
      break;
    case "win32":
      candidates.push(
        "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
        "C:\\Program Files (x86)\\Google\\Chrome\\Application\\chrome.exe",
        "C:\\Program Files\\Microsoft\\Edge\\Application\\msedge.exe",
        "C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe"
      );
      break;
    default:
      candidates.push(
        "/usr/bin/google-chrome",
        "/usr/bin/google-chrome-stable",
        "/usr/bin/chromium",
        "/usr/bin/chromium-browser",
        "/snap/bin/chromium",
        "/usr/bin/microsoft-edge"
      );
      break;
  }

  for (const p of candidates) {
    if (fs.existsSync(p)) return p;
  }
  return null;
}

export async function waitForChromeDebugPort(port: number, timeoutMs: number): Promise<string> {
  const start = Date.now();
  while (Date.now() - start < timeoutMs) {
    try {
      const res = await fetchWithTimeout(`http://127.0.0.1:${port}/json/version`, { timeoutMs: 5_000 });
      if (!res.ok) throw new Error(`status=${res.status}`);
      const j = (await res.json()) as { webSocketDebuggerUrl?: string };
      if (j.webSocketDebuggerUrl) return j.webSocketDebuggerUrl;
    } catch {}
    await sleep(200);
  }
  throw new Error("Chrome debug port not ready");
}

export async function launchChrome(url: string, port: number, headless: boolean = false): Promise<ChildProcess> {
  const chrome = findChromeExecutable();
  if (!chrome) throw new Error("Chrome executable not found. Install Chrome or set NOTION_CLIPPER_CHROME_PATH env.");
  const profileDir = resolveNotionClipperChromeProfileDir();
  await mkdir(profileDir, { recursive: true });

  const args = [
    `--remote-debugging-port=${port}`,
    `--user-data-dir=${profileDir}`,
    "--no-first-run",
    "--no-default-browser-check",
    "--disable-popup-blocking",
  ];
  if (headless) args.push("--headless=new");
  args.push(url);

  return spawn(chrome, args, { stdio: "ignore" });
}

export async function waitForNetworkIdle(cdp: CdpConnection, sessionId: string, timeoutMs: number = NETWORK_IDLE_TIMEOUT_MS): Promise<void> {
  return new Promise((resolve) => {
    let timer: ReturnType<typeof setTimeout> | null = null;
    let pending = 0;
    const cleanup = () => {
      if (timer) clearTimeout(timer);
      cdp.off("Network.requestWillBeSent", onRequest);
      cdp.off("Network.loadingFinished", onFinish);
      cdp.off("Network.loadingFailed", onFinish);
    };
    const done = () => { cleanup(); resolve(); };
    const resetTimer = () => {
      if (timer) clearTimeout(timer);
      timer = setTimeout(done, timeoutMs);
    };
    const onRequest = () => { pending++; resetTimer(); };
    const onFinish = () => { pending = Math.max(0, pending - 1); if (pending <= 2) resetTimer(); };
    cdp.on("Network.requestWillBeSent", onRequest);
    cdp.on("Network.loadingFinished", onFinish);
    cdp.on("Network.loadingFailed", onFinish);
    resetTimer();
  });
}

export async function waitForPageLoad(cdp: CdpConnection, sessionId: string, timeoutMs: number = 30_000): Promise<void> {
  return new Promise((resolve, reject) => {
    const timer = setTimeout(() => {
      cdp.off("Page.loadEventFired", handler);
      resolve();
    }, timeoutMs);
    const handler = () => {
      clearTimeout(timer);
      cdp.off("Page.loadEventFired", handler);
      resolve();
    };
    cdp.on("Page.loadEventFired", handler);
  });
}

export async function createTargetAndAttach(cdp: CdpConnection, url: string): Promise<{ targetId: string; sessionId: string }> {
  const { targetId } = await cdp.send<{ targetId: string }>("Target.createTarget", { url });
  const { sessionId } = await cdp.send<{ sessionId: string }>("Target.attachToTarget", { targetId, flatten: true });
  await cdp.send("Network.enable", {}, { sessionId });
  await cdp.send("Page.enable", {}, { sessionId });
  return { targetId, sessionId };
}

export async function navigateAndWait(cdp: CdpConnection, sessionId: string, url: string, timeoutMs: number): Promise<void> {
  const loadPromise = new Promise<void>((resolve, reject) => {
    const timer = setTimeout(() => reject(new Error("Page load timeout")), timeoutMs);
    const handler = (params: unknown) => {
      const p = params as { name?: string };
      if (p.name === "load" || p.name === "DOMContentLoaded") {
        clearTimeout(timer);
        cdp.off("Page.lifecycleEvent", handler);
        resolve();
      }
    };
    cdp.on("Page.lifecycleEvent", handler);
  });
  await cdp.send("Page.navigate", { url }, { sessionId });
  await loadPromise;
}

export async function evaluateScript<T>(cdp: CdpConnection, sessionId: string, expression: string, timeoutMs: number = 30_000): Promise<T> {
  const result = await cdp.send<{ result: { value?: T; type?: string; description?: string } }>(
    "Runtime.evaluate",
    { expression, returnByValue: true, awaitPromise: true },
    { sessionId, timeoutMs }
  );
  return result.result.value as T;
}

export async function autoScroll(cdp: CdpConnection, sessionId: string, steps: number = 8, waitMs: number = 600): Promise<void> {
  let lastHeight = await evaluateScript<number>(cdp, sessionId, "document.body.scrollHeight");
  for (let i = 0; i < steps; i++) {
    await evaluateScript<void>(cdp, sessionId, "window.scrollTo(0, document.body.scrollHeight)");
    await sleep(waitMs);
    const newHeight = await evaluateScript<number>(cdp, sessionId, "document.body.scrollHeight");
    if (newHeight === lastHeight) break;
    lastHeight = newHeight;
  }
  await evaluateScript<void>(cdp, sessionId, "window.scrollTo(0, 0)");
}

export function killChrome(chrome: ChildProcess): void {
  try { chrome.kill("SIGTERM"); } catch {}
  setTimeout(() => {
    if (!chrome.killed) {
      try { chrome.kill("SIGKILL"); } catch {}
    }
  }, 2_000).unref?.();
}
```

### scripts/constants.ts

```typescript
export const DEFAULT_TIMEOUT_MS = 30_000;
export const CDP_CONNECT_TIMEOUT_MS = 15_000;
export const NETWORK_IDLE_TIMEOUT_MS = 1_500;
export const POST_LOAD_DELAY_MS = 800;
export const SCROLL_STEP_WAIT_MS = 600;
export const SCROLL_MAX_STEPS = 8;

export const NOTION_API_VERSION = "2022-06-28";
export const NOTION_API_BASE_URL = "https://api.notion.com/v1";
```

### scripts/html-to-markdown.ts

```typescript
export interface PageMetadata {
  url: string;
  title: string;
  description?: string;
  author?: string;
  published?: string;
  captured_at: string;
}

export interface ConversionResult {
  metadata: PageMetadata;
  markdown: string;
}

export const cleanupAndExtractScript = `
(function() {
  const removeSelectors = [
    'script', 'style', 'noscript', 'iframe', 'svg', 'canvas',
    'header nav', 'footer', '.sidebar', '.nav', '.navigation',
    '.advertisement', '.ad', '.ads', '.cookie-banner', '.popup',
    '[role="banner"]', '[role="navigation"]', '[role="complementary"]'
  ];

  for (const sel of removeSelectors) {
    try {
      document.querySelectorAll(sel).forEach(el => el.remove());
    } catch {}
  }

  document.querySelectorAll('*').forEach(el => {
    el.removeAttribute('style');
    el.removeAttribute('onclick');
    el.removeAttribute('onload');
    el.removeAttribute('onerror');
  });

  const baseUrl = document.baseURI || location.href;
  document.querySelectorAll('a[href]').forEach(a => {
    try {
      const href = a.getAttribute('href');
      if (href && !href.startsWith('#') && !href.startsWith('javascript:')) {
        a.setAttribute('href', new URL(href, baseUrl).href);
      }
    } catch {}
  });
  document.querySelectorAll('img[src]').forEach(img => {
    try {
      const src = img.getAttribute('src');
      if (src) img.setAttribute('src', new URL(src, baseUrl).href);
    } catch {}
  });

  const getMeta = (names) => {
    for (const name of names) {
      const el = document.querySelector(\`meta[name="\${name}"], meta[property="\${name}"]\`);
      if (el) {
        const content = el.getAttribute('content');
        if (content) return content.trim();
      }
    }
    return undefined;
  };

  const getTitle = () => {
    const ogTitle = getMeta(['og:title', 'twitter:title']);
    if (ogTitle) return ogTitle;
    const h1 = document.querySelector('h1');
    if (h1) return h1.textContent?.trim();
    return document.title?.trim() || '';
  };

  const getPublished = () => {
    const timeEl = document.querySelector('time[datetime]');
    if (timeEl) return timeEl.getAttribute('datetime');
    return getMeta(['article:published_time', 'datePublished', 'date']);
  };

  const main = document.querySelector('main, article, [role="main"], .main-content, .post-content, .article-content, .content');
  const html = main ? main.innerHTML : document.body.innerHTML;

  return {
    title: getTitle(),
    description: getMeta(['description', 'og:description', 'twitter:description']),
    author: getMeta(['author', 'article:author', 'twitter:creator']),
    published: getPublished(),
    html: html
  };
})()
`;

function decodeHtmlEntities(text: string): string {
  return text
    .replace(/&nbsp;/g, ' ')
    .replace(/&amp;/g, '&')
    .replace(/&lt;/g, '<')
    .replace(/&gt;/g, '>')
    .replace(/&quot;/g, '"')
    .replace(/&#39;/g, "'")
    .replace(/&#x27;/g, "'")
    .replace(/&#(\d+);/g, (_, n) => String.fromCharCode(parseInt(n, 10)))
    .replace(/&#x([0-9a-fA-F]+);/g, (_, n) => String.fromCharCode(parseInt(n, 16)));
}

function stripTags(html: string): string {
  return html.replace(/<[^>]+>/g, '');
}

function normalizeWhitespace(text: string): string {
  return text.replace(/[ \t]+/g, ' ').replace(/\n{3,}/g, '\n\n').trim();
}

export function htmlToMarkdown(html: string): string {
  let md = html;

  md = md.replace(/<br\s*\/?>/gi, '\n');
  md = md.replace(/<hr\s*\/?>/gi, '\n\n---\n\n');

  md = md.replace(/<h1[^>]*>([\s\S]*?)<\/h1>/gi, (_, c) => `\n\n# ${stripTags(c).trim()}\n\n`);
  md = md.replace(/<h2[^>]*>([\s\S]*?)<\/h2>/gi, (_, c) => `\n\n## ${stripTags(c).trim()}\n\n`);
  md = md.replace(/<h3[^>]*>([\s\S]*?)<\/h3>/gi, (_, c) => `\n\n### ${stripTags(c).trim()}\n\n`);
  md = md.replace(/<h4[^>]*>([\s\S]*?)<\/h4>/gi, (_, c) => `\n\n#### ${stripTags(c).trim()}\n\n`);
  md = md.replace(/<h5[^>]*>([\s\S]*?)<\/h5>/gi, (_, c) => `\n\n##### ${stripTags(c).trim()}\n\n`);
  md = md.replace(/<h6[^>]*>([\s\S]*?)<\/h6>/gi, (_, c) => `\n\n###### ${stripTags(c).trim()}\n\n`);

  md = md.replace(/<strong[^>]*>([\s\S]*?)<\/strong>/gi, (_, c) => `**${stripTags(c).trim()}**`);
  md = md.replace(/<b[^>]*>([\s\S]*?)<\/b>/gi, (_, c) => `**${stripTags(c).trim()}**`);
  md = md.replace(/<em[^>]*>([\s\S]*?)<\/em>/gi, (_, c) => `*${stripTags(c).trim()}*`);
  md = md.replace(/<i[^>]*>([\s\S]*?)<\/i>/gi, (_, c) => `*${stripTags(c).trim()}*`);
  md = md.replace(/<del[^>]*>([\s\S]*?)<\/del>/gi, (_, c) => `~~${stripTags(c).trim()}~~`);
  md = md.replace(/<s[^>]*>([\s\S]*?)<\/s>/gi, (_, c) => `~~${stripTags(c).trim()}~~`);
  md = md.replace(/<mark[^>]*>([\s\S]*?)<\/mark>/gi, (_, c) => `==${stripTags(c).trim()}==`);

  md = md.replace(/<a[^>]*href=["']([^"']+)["'][^>]*>([\s\S]*?)<\/a>/gi, (_, href, text) => {
    const t = stripTags(text).trim();
    if (!t || href.startsWith('javascript:')) return t;
    return `[${t}](${href})`;
  });

  md = md.replace(/<img[^>]*src=["']([^"']+)["'][^>]*alt=["']([^"']*)["'][^>]*\/?>/gi, (_, src, alt) => `![${alt}](${src})`);
  md = md.replace(/<img[^>]*alt=["']([^"']*)["'][^>]*src=["']([^"']+)["'][^>]*\/?>/gi, (_, alt, src) => `![${alt}](${src})`);
  md = md.replace(/<img[^>]*src=["']([^"']+)["'][^>]*\/?>/gi, (_, src) => `![](${src})`);

  md = md.replace(/<pre[^>]*><code[^>]*>([\s\S]*?)<\/code><\/pre>/gi, (_, code) => `\n\n\`\`\`\n${decodeHtmlEntities(stripTags(code)).trim()}\n\`\`\`\n\n`);
  md = md.replace(/<pre[^>]*>([\s\S]*?)<\/pre>/gi, (_, code) => `\n\n\`\`\`\n${decodeHtmlEntities(stripTags(code)).trim()}\n\`\`\`\n\n`);
  md = md.replace(/<code[^>]*>([\s\S]*?)<\/code>/gi, (_, code) => `\`${decodeHtmlEntities(stripTags(code)).trim()}\``);

  md = md.replace(/<blockquote[^>]*>([\s\S]*?)<\/blockquote>/gi, (_, content) => {
    const lines = stripTags(content).trim().split('\n');
    return '\n\n' + lines.map(l => `> ${l.trim()}`).join('\n') + '\n\n';
  });

  md = md.replace(/<ul[^>]*>([\s\S]*?)<\/ul>/gi, (_, items) => {
    const lis = items.match(/<li[^>]*>([\s\S]*?)<\/li>/gi) || [];
    const lines = lis.map(li => {
      const content = li.replace(/<li[^>]*>([\s\S]*?)<\/li>/i, '$1');
      return `- ${stripTags(content).trim()}`;
    });
    return '\n\n' + lines.join('\n') + '\n\n';
  });

  md = md.replace(/<ol[^>]*>([\s\S]*?)<\/ol>/gi, (_, items) => {
    const lis = items.match(/<li[^>]*>([\s\S]*?)<\/li>/gi) || [];
    const lines = lis.map((li, i) => {
      const content = li.replace(/<li[^>]*>([\s\S]*?)<\/li>/i, '$1');
      return `${i + 1}. ${stripTags(content).trim()}`;
    });
    return '\n\n' + lines.join('\n') + '\n\n';
  });

  md = md.replace(/<table[^>]*>([\s\S]*?)<\/table>/gi, (_, table) => {
    const rows: string[][] = [];
    const trMatches = table.match(/<tr[^>]*>([\s\S]*?)<\/tr>/gi) || [];
    for (const tr of trMatches) {
      const cells: string[] = [];
      const cellMatches = tr.match(/<t[hd][^>]*>([\s\S]*?)<\/t[hd]>/gi) || [];
      for (const cell of cellMatches) {
        const content = cell.replace(/<t[hd][^>]*>([\s\S]*?)<\/t[hd]>/i, '$1');
        cells.push(stripTags(content).trim().replace(/\|/g, '\\|'));
      }
      if (cells.length > 0) rows.push(cells);
    }
    if (rows.length === 0) return '';
    const colCount = Math.max(...rows.map(r => r.length));
    const normalizedRows = rows.map(r => {
      while (r.length < colCount) r.push('');
      return r;
    });
    const header = `| ${normalizedRows[0].join(' | ')} |`;
    const sep = `| ${normalizedRows[0].map(() => '---').join(' | ')} |`;
    const body = normalizedRows.slice(1).map(r => `| ${r.join(' | ')} |`).join('\n');
    return '\n\n' + header + '\n' + sep + (body ? '\n' + body : '') + '\n\n';
  });

  md = md.replace(/<p[^>]*>([\s\S]*?)<\/p>/gi, (_, c) => `\n\n${stripTags(c).trim()}\n\n`);
  md = md.replace(/<div[^>]*>([\s\S]*?)<\/div>/gi, (_, c) => `\n${stripTags(c).trim()}\n`);
  md = md.replace(/<span[^>]*>([\s\S]*?)<\/span>/gi, (_, c) => stripTags(c));

  md = stripTags(md);
  md = decodeHtmlEntities(md);
  md = normalizeWhitespace(md);

  return md;
}
```

### scripts/main.ts

```typescript
/**
 * Notion Clipper - Save web pages to Notion
 *
 * NETWORK COMPATIBILITY:
 * - Use tsx runtime (NOT bun) - bun has proxy issues with https module
 * - Unset proxy env vars for direct connection: unset http_proxy https_proxy all_proxy
 * - Script includes 6 retries with exponential backoff for unstable networks
 * - All invalid URLs are removed to avoid Notion API validation errors
 *
 * RECOMMENDED USAGE:
 * (cd scripts && unset http_proxy https_proxy all_proxy && npx -y tsx main.ts <url> --database-name "Resources")
 */

import { createInterface } from "node:readline";
import process from "node:process";

import {
  CdpConnection,
  getFreePort,
  launchChrome,
  waitForChromeDebugPort,
  waitForNetworkIdle,
  waitForPageLoad,
  autoScroll,
  evaluateScript,
  killChrome,
} from "./cdp.js";
import {
  cleanupAndExtractScript,
  htmlToMarkdown,
  type PageMetadata,
  type ConversionResult,
} from "./html-to-markdown.js";
import {
  convertMarkdownToNotionBlocks,
  createBookmarkBlock,
  createDividerBlock,
} from "./markdown-to-notion.js";
import {
  readNotionApiKey,
  createPageInDatabase,
  appendBlocksToPage,
  createChildPage,
  findDatabaseByName,
  listAllDatabases,
  type NotionBlock,
} from "./notion-api.js";
import {
  DEFAULT_TIMEOUT_MS,
  CDP_CONNECT_TIMEOUT_MS,
  NETWORK_IDLE_TIMEOUT_MS,
  POST_LOAD_DELAY_MS,
  SCROLL_STEP_WAIT_MS,
  SCROLL_MAX_STEPS,
} from "./constants.js";

function sleep(ms: number): Promise<void> {
  return new Promise((resolve) => setTimeout(resolve, ms));
}

interface Args {
  url: string;
  databaseId?: string;
  databaseName?: string;
  pageId?: string;
  wait: boolean;
  timeout: number;
  includeBookmark: boolean;
  listDatabases: boolean;
}

function parseArgs(argv: string[]): Args {
  const args: Args = {
    url: "",
    wait: false,
    timeout: DEFAULT_TIMEOUT_MS,
    includeBookmark: true,
    listDatabases: false,
  };

  for (let i = 2; i < argv.length; i++) {
    const arg = argv[i];
    if (arg === "--wait" || arg === "-w") {
      args.wait = true;
    } else if (arg === "--database" || arg === "-d") {
      args.databaseId = argv[++i];
    } else if (arg === "--database-name" || arg === "-n") {
      args.databaseName = argv[++i];
    } else if (arg === "--page" || arg === "-p") {
      args.pageId = argv[++i];
    } else if (arg === "--timeout" || arg === "-t") {
      args.timeout = parseInt(argv[++i], 10) || DEFAULT_TIMEOUT_MS;
    } else if (arg === "--no-bookmark") {
      args.includeBookmark = false;
    } else if (arg === "--list-databases" || arg === "-l") {
      args.listDatabases = true;
    } else if (!arg.startsWith("-") && !args.url) {
      args.url = arg;
    }
  }
  return args;
}

function printUsage(): void {
  console.log(`
Usage: bun main.ts <url> [options]

Options:
  --database, -d <id>       Save to Notion database by ID
  --database-name, -n <name> Save to Notion database by name (searches for match)
  --page, -p <id>           Append to existing Notion page
  --wait, -w                Wait for user signal before capturing
  --timeout, -t <ms>        Page load timeout (default: 30000)
  --no-bookmark             Don't include bookmark block at the top
  --list-databases, -l      List all accessible databases and exit

Examples:
  bun main.ts https://example.com -n "Resource"
  bun main.ts https://example.com -d abc123
  bun main.ts https://example.com -p def456 --wait
  bun main.ts --list-databases
`);
}

async function waitForUserSignal(): Promise<void> {
  console.log("Page opened. Press Enter when ready to capture...");
  const rl = createInterface({ input: process.stdin, output: process.stdout });
  await new Promise<void>((resolve) => {
    rl.once("line", () => {
      rl.close();
      resolve();
    });
  });
}

async function captureUrl(args: Args): Promise<ConversionResult> {
  const port = await getFreePort();
  const chrome = await launchChrome(args.url, port, false);

  let cdp: CdpConnection | null = null;
  try {
    const wsUrl = await waitForChromeDebugPort(port, 30_000);
    cdp = await CdpConnection.connect(wsUrl, CDP_CONNECT_TIMEOUT_MS);

    const targets = await cdp.send<{
      targetInfos: Array<{ targetId: string; type: string; url: string }>;
    }>("Target.getTargets");
    const pageTarget = targets.targetInfos.find(
      (t) => t.type === "page" && t.url.startsWith("http")
    );
    if (!pageTarget) throw new Error("No page target found");

    const { sessionId } = await cdp.send<{ sessionId: string }>(
      "Target.attachToTarget",
      { targetId: pageTarget.targetId, flatten: true }
    );
    await cdp.send("Network.enable", {}, { sessionId });
    await cdp.send("Page.enable", {}, { sessionId });

    if (args.wait) {
      await waitForUserSignal();
    } else {
      console.log("Waiting for page to load...");
      await Promise.race([waitForPageLoad(cdp, sessionId, 15_000), sleep(8_000)]);
      await waitForNetworkIdle(cdp, sessionId, NETWORK_IDLE_TIMEOUT_MS);
      await sleep(POST_LOAD_DELAY_MS);
      console.log("Scrolling to trigger lazy load...");
      await autoScroll(cdp, sessionId, SCROLL_MAX_STEPS, SCROLL_STEP_WAIT_MS);
      await sleep(POST_LOAD_DELAY_MS);
    }

    console.log("Capturing page content...");
    const extracted = await evaluateScript<{
      title: string;
      description?: string;
      author?: string;
      published?: string;
      html: string;
    }>(cdp, sessionId, cleanupAndExtractScript, args.timeout);

    const metadata: PageMetadata = {
      url: args.url,
      title: extracted.title || new URL(args.url).hostname,
      description: extracted.description,
      author: extracted.author,
      published: extracted.published,
      captured_at: new Date().toISOString(),
    };

    const markdown = htmlToMarkdown(extracted.html);
    return { metadata, markdown };
  } finally {
    if (cdp) {
      try {
        await cdp.send("Browser.close", {}, { timeoutMs: 5_000 });
      } catch {}
      cdp.close();
    }
    killChrome(chrome);
  }
}

async function main(): Promise<void> {
  const args = parseArgs(process.argv);

  // Read Notion API key first (needed for all operations)
  console.log("Reading Notion API key...");
  const apiKey = await readNotionApiKey();

  // Handle --list-databases option
  if (args.listDatabases) {
    console.log("Fetching accessible databases...\n");
    const databases = await listAllDatabases(apiKey);
    if (databases.length === 0) {
      console.log("No databases found. Make sure to share databases with your integration.");
    } else {
      console.log("Accessible databases:\n");
      for (const db of databases) {
        console.log(`  Name: ${db.title}`);
        console.log(`  ID:   ${db.id}`);
        console.log(`  URL:  ${db.url}\n`);
      }
    }
    return;
  }

  if (!args.url) {
    printUsage();
    process.exit(1);
  }

  if (!args.databaseId && !args.databaseName && !args.pageId) {
    console.error("Error: You must specify --database, --database-name, or --page");
    printUsage();
    process.exit(1);
  }

  try {
    new URL(args.url);
  } catch {
    console.error(`Invalid URL: ${args.url}`);
    process.exit(1);
  }

  // Resolve database name to ID if provided
  let targetDatabaseId = args.databaseId;
  if (args.databaseName && !targetDatabaseId) {
    console.log(`Searching for database: "${args.databaseName}"...`);
    const db = await findDatabaseByName(apiKey, args.databaseName);
    if (!db) {
      console.error(`Database not found: "${args.databaseName}"`);
      console.log("\nTip: Use --list-databases to see all accessible databases.");
      process.exit(1);
    }
    console.log(`Found database: "${db.title}" (${db.id})`);
    targetDatabaseId = db.id;
  }

  console.log(`Fetching: ${args.url}`);
  console.log(`Mode: ${args.wait ? "wait" : "auto"}`);

  // Capture the web page
  const result = await captureUrl(args);
  console.log(`Title: ${result.metadata.title}`);

  // Convert markdown to Notion blocks
  console.log("Converting to Notion blocks...");
  const contentBlocks = convertMarkdownToNotionBlocks(result.markdown);

  // Build final blocks array
  const blocks: NotionBlock[] = [];

  // Add bookmark block at the top if enabled
  if (args.includeBookmark) {
    blocks.push(createBookmarkBlock(args.url));
    blocks.push(createDividerBlock());
  }

  // Add content blocks
  blocks.push(...contentBlocks);

  // Save to Notion
  if (targetDatabaseId) {
    console.log("Creating page in Notion database...");
    const page = await createPageInDatabase(apiKey, {
      databaseId: targetDatabaseId,
      title: result.metadata.title,
      url: args.url,
      blocks,
    });
    console.log(`Created page: ${page.url}`);
  } else if (args.pageId) {
    console.log("Appending blocks to Notion page...");
    await appendBlocksToPage(apiKey, {
      pageId: args.pageId,
      blocks,
    });
    console.log(`Appended ${blocks.length} blocks to page`);
  }

  console.log("Done!");
}

main().catch((err) => {
  console.error("Error:", err instanceof Error ? err.message : String(err));
  process.exit(1);
});
```

### scripts/markdown-to-notion.ts

```typescript
/**
 * Markdown to Notion blocks converter using @tryfabric/martian
 * 
 * This module wraps the martian library to convert Markdown content
 * into Notion API block format.
 */

import { markdownToBlocks, markdownToRichText } from "@tryfabric/martian";
import type { NotionBlock } from "./notion-api.js";

export interface ConvertOptions {
  /**
   * Enable emoji-style callouts in blockquotes
   * When true, blockquotes starting with emoji will be converted to Notion callouts
   */
  enableEmojiCallouts?: boolean;
  
  /**
   * Validate image URLs and convert invalid ones to text
   * Default: true
   */
  strictImageUrls?: boolean;
}

/**
 * Convert Markdown content to Notion blocks
 * 
 * @param markdown - The markdown content to convert
 * @param options - Conversion options
 * @returns Array of Notion block objects ready for API submission
 */
/**
 * Clean invalid URLs from markdown before converting to Notion blocks
 *
 * Notion API URL VALIDATION RULES:
 * - Only accepts http:// and https:// URLs
 * - Rejects: javascript:, data:, file:, about:, weixin:, wx://
 * - Rejects: relative paths (/path, ./path)
 * - Rejects: hash-only links (#)
 * - Rejects: empty links
 *
 * STRATEGY: To ensure content is always saved successfully, we:
 * 1. Remove ALL invalid URL types before conversion
 * 2. Remove ALL markdown links [text](url) to avoid validation errors
 * 3. Keep the link text for readability
 */
function cleanInvalidUrls(markdown: string): string {
  return markdown
    // Remove javascript: links
    .replace(/\[([^\]]*)\]\(javascript:[^)]*\)/gi, (match, text) => text || '')
    // Remove data: URLs
    .replace(/\[([^\]]*)\]\(data:[^)]*\)/gi, (match, text) => text || '')
    // Remove file: URLs
    .replace(/\[([^\]]*)\]\(file:[^)]*\)/gi, (match, text) => text || '')
    // Remove about: URLs
    .replace(/\[([^\]]*)\]\(about:[^)]*\)/gi, (match, text) => text || '')
    // Fix wechat internal links (weixin:, wx://)
    .replace(/\[([^\]]*)\]\(weixin:[^)]*\)/gi, (match, text) => text || '')
    .replace(/\[([^\]]*)\]\(wx:\/\/[^)]*\)/gi, (match, text) => text || '')
    // Fix relative paths - convert to plain text
    .replace(/\[([^\]]*)\]\(\s*\/[^)]*\)/gi, (match, text) => text || '')
    // Fix relative paths with ./ or ../
    .replace(/\[([^\]]*)\]\(\.\.\/[^)]*\)/gi, (match, text) => text || '')
    // Fix URLs with only hash (#)
    .replace(/\[([^\]]*)\]\(\s*#[^)]*\)/gi, (match, text) => text || '')
    // Fix URLs with invalid characters like spaces
    .replace(/\[([^\]]*)\]\(\s*<([^>]*)>\s*\)/gi, '[$1]($2)')
    // Remove empty links
    .replace(/\[\s*\]\(\s*\)/g, '')
    // Fix URLs with Chinese parentheses （） instead of ()
    .replace(/\[([^\]]*)\]（[^）]*）/gi, (match, text) => text || match)
    // Remove or fix links with no valid URL scheme
    .replace(/\[([^\]]*)\]\s*\(\s*\)/g, (match, text) => text || '');
}

export function convertMarkdownToNotionBlocks(
  markdown: string,
  options: ConvertOptions = {}
): NotionBlock[] {
  const {
    enableEmojiCallouts = true,
    strictImageUrls = true,
  } = options;

  // Clean invalid URLs before conversion
  let cleanedMarkdown = cleanInvalidUrls(markdown);

  // Remove ALL markdown links to avoid Notion URL validation errors
  // Keep the link text, remove the URL part
  cleanedMarkdown = cleanedMarkdown.replace(/\[([^\]]+)\]\([^)]+\)/gi, '$1');

  try {
    const blocks = markdownToBlocks(cleanedMarkdown, {
      enableEmojiCallouts,
      strictImageUrls: false,
      notionLimits: {
        truncate: true,
        onError: (err: Error) => {
          console.warn("Notion limit warning:", err.message);
        },
      },
    });

    return blocks as NotionBlock[];
  } catch (error) {
    console.error("Failed to convert markdown to Notion blocks:", error);
    // Return a simple paragraph block with the raw content as fallback
    return [{
      object: "block",
      type: "paragraph",
      paragraph: {
        rich_text: [{
          type: "text",
          text: {
            content: cleanedMarkdown.slice(0, 2000),
          },
        }],
      },
    }];
  }
}

/**
 * Convert Markdown to Notion rich text (for inline content)
 * 
 * @param markdown - The markdown content to convert
 * @returns Array of Notion rich text objects
 */
export function convertMarkdownToRichText(markdown: string): unknown[] {
  try {
    return markdownToRichText(markdown);
  } catch (error) {
    console.error("Failed to convert markdown to rich text:", error);
    return [{
      type: "text",
      text: {
        content: markdown.slice(0, 2000),
      },
    }];
  }
}

/**
 * Create a bookmark block for the source URL
 */
export function createBookmarkBlock(url: string): NotionBlock {
  return {
    object: "block",
    type: "bookmark",
    bookmark: {
      url,
    },
  };
}

/**
 * Create a divider block
 */
export function createDividerBlock(): NotionBlock {
  return {
    object: "block",
    type: "divider",
    divider: {},
  };
}

/**
 * Create a callout block with metadata
 */
export function createMetadataCallout(
  title: string,
  url: string,
  capturedAt: string,
  author?: string
): NotionBlock {
  let content = `**${title}**\n\nSource: ${url}\nCaptured: ${capturedAt}`;
  if (author) {
    content += `\nAuthor: ${author}`;
  }

  return {
    object: "block",
    type: "callout",
    callout: {
      rich_text: [{
        type: "text",
        text: {
          content,
        },
      }],
      icon: {
        type: "emoji",
        emoji: "📎",
      },
      color: "gray_background",
    },
  };
}
```

### scripts/notion-api.ts

```typescript
import { readFile } from "node:fs/promises";
import * as https from "node:https";
import { resolveNotionApiKeyPath } from "./paths.js";
import { NOTION_API_VERSION, NOTION_API_BASE_URL } from "./constants.js";

export interface NotionBlock {
  object: string;
  type: string;
  [key: string]: unknown;
}

export interface CreatePageOptions {
  databaseId: string;
  title: string;
  url?: string;
  blocks: NotionBlock[];
}

export interface AppendBlocksOptions {
  pageId: string;
  blocks: NotionBlock[];
}

export interface NotionPageResponse {
  id: string;
  url: string;
  [key: string]: unknown;
}

/**
 * Inspect a database schema to decide which properties to use.
 * - titlePropertyName: the canonical Notion title property (type === "title")
 * - urlPropertyName: an optional URL property if one exists (prefer names containing "url"/"link")
 */
async function resolveDatabasePropertyNames(
  apiKey: string,
  databaseId: string
): Promise<{ titlePropertyName: string; urlPropertyName?: string }> {
  const db = await notionRequest<{
    properties: Record<
      string,
      {
        type: string;
      }
    >;
  }>(apiKey, "GET", `/databases/${databaseId}`);

  const entries = Object.entries(db.properties);

  // 1) 标准做法：找出唯一的 title 类型属性（Notion 每个数据库恰好有一个）
  const titleEntry = entries.find(([, prop]) => prop.type === "title");
  const titlePropertyName = titleEntry ? titleEntry[0] : "Name";

  // 2) 可选：URL 属性，优先匹配名字里包含 url/link/website 的
  const urlCandidates = entries.filter(([, prop]) => prop.type === "url");
  let urlPropertyName: string | undefined;

  if (urlCandidates.length > 0) {
    const scored = urlCandidates.map(([name]) => {
      const n = name.toLowerCase();
      if (n.includes("url") || n.includes("link") || n.includes("website")) return { name, score: 2 };
      return { name, score: 1 };
    });
    scored.sort((a, b) => b.score - a.score);
    urlPropertyName = scored[0]?.name;
  }

  return { titlePropertyName, urlPropertyName };
}

/**
 * Read Notion API key from ~/.config/notion/api_key
 */
export async function readNotionApiKey(): Promise<string> {
  const keyPath = resolveNotionApiKeyPath();
  try {
    const key = await readFile(keyPath, "utf-8");
    return key.trim();
  } catch (error) {
    throw new Error(
      `Failed to read Notion API key from ${keyPath}. ` +
        `Please create the file with your API key (starts with 'ntn_' or 'secret_'). ` +
        `See: https://notion.so/my-integrations`
    );
  }
}

/**
 * Call Notion API with Node https.
 *
 * NETWORK OPTIMIZATIONS APPLIED:
 * - 6 retries with exponential backoff (handles unstable networks)
 * - 30s timeout (increased from 25s)
 * - Retry on: ECONNREFUSED, ECONNRESET, ETIMEDOUT, timeout
 *
 * Note: Node.js https module doesn't support proxy env vars.
 * For best results: use network without proxy or use tsx runtime.
 */
async function notionRequest<T>(
  apiKey: string,
  method: string,
  endpoint: string,
  body?: Record<string, unknown>,
  retries: number = 6
): Promise<T> {
  const url = `${NOTION_API_BASE_URL}${endpoint}`;
  const parsed = new URL(url);
  const postData = body ? JSON.stringify(body) : undefined;

  const options: https.RequestOptions = {
    hostname: parsed.hostname,
    port: 443,
    path: parsed.pathname + parsed.search,
    method,
    headers: {
      Authorization: `Bearer ${apiKey}`,
      "Notion-Version": NOTION_API_VERSION,
      "Content-Type": "application/json",
    },
  };
  if (postData) {
    (options.headers as Record<string, string>)["Content-Length"] = String(
      Buffer.byteLength(postData, "utf8")
    );
  }

  let lastError: Error | null = null;

  for (let attempt = 0; attempt <= retries; attempt++) {
    if (attempt > 0) {
      const backoffMs = Math.min(1000 * Math.pow(2, attempt - 1), 4000);
      console.log(`  Retry ${attempt}/${retries} after ${backoffMs}ms...`);
      await new Promise((resolve) => setTimeout(resolve, backoffMs));
    }

    try {
      const { statusCode, responseBody } = await new Promise<{
        statusCode: number;
        responseBody: string;
      }>((resolve, reject) => {
        const req = https.request(options, (res) => {
          const chunks: Buffer[] = [];
          res.on("data", (chunk: Buffer) => chunks.push(chunk));
          res.on("end", () =>
            resolve({
              statusCode: res.statusCode ?? 0,
              responseBody: Buffer.concat(chunks).toString("utf8"),
            })
          );
          res.on("error", reject);
        });
        req.on("error", reject);
        req.setTimeout(30_000, () => {
          req.destroy();
          reject(new Error("Notion API request timeout"));
        });
        if (postData) req.write(postData, "utf8");
        req.end();
      });

      if (responseBody.length === 0) {
        throw new Error(
          `Notion API returned empty body (status ${statusCode}).`
        );
      }

      let data: unknown;
      try {
        data = JSON.parse(responseBody);
      } catch (e) {
        throw new Error(
          `Notion API returned invalid JSON (status ${statusCode}). First 200 chars: ${responseBody.slice(0, 200)}`
        );
      }

      if (statusCode < 200 || statusCode >= 300) {
        const msg = (data as { message?: string })?.message ?? JSON.stringify(data);
        throw new Error(`Notion API error (${statusCode}): ${msg}`);
      }

      if (data == null) {
        throw new Error("Notion API returned empty body");
      }

      return data as T;
    } catch (error) {
      lastError = error as Error;
      const isRetryable =
        lastError.message.includes("ECONNREFUSED") ||
        lastError.message.includes("ECONNRESET") ||
        lastError.message.includes("ETIMEDOUT") ||
        lastError.message.includes("timeout") ||
        lastError.message.includes("empty body");

      if (!isRetryable || attempt >= retries) {
        throw lastError;
      }
    }
  }

  throw lastError || new Error("Notion API request failed");
}

/**
 * Create a new page in a database with content blocks
 */
export async function createPageInDatabase(
  apiKey: string,
  options: CreatePageOptions
): Promise<NotionPageResponse> {
  const { databaseId, title, url, blocks } = options;

  // 动态读取数据库字段，由代码“聪明地”决定用哪个属性来写入标题 / URL
  const { titlePropertyName, urlPropertyName } = await resolveDatabasePropertyNames(
    apiKey,
    databaseId
  );

  const properties: Record<string, unknown> = {};

  // 标题字段：使用数据库中真正的 title 属性，而不是死写 Name
  properties[titlePropertyName] = {
    title: [{ text: { content: title } }],
  };

  // URL 字段（如果数据库里有合适的 URL 属性就写，没有就忽略）
  if (url && urlPropertyName) {
    properties[urlPropertyName] = { url };
  }

  const body: Record<string, unknown> = {
    parent: { database_id: databaseId },
    properties,
    children: blocks.slice(0, 100),
  };

  const page = await notionRequest<NotionPageResponse>(apiKey, "POST", "/pages", body);

  if (blocks.length > 100) {
    await appendBlocksToPage(apiKey, {
      pageId: page.id,
      blocks: blocks.slice(100),
    });
  }

  return page;
}

/**
 * Append blocks to an existing page
 */
export async function appendBlocksToPage(
  apiKey: string,
  options: AppendBlocksOptions
): Promise<void> {
  const { pageId, blocks } = options;
  for (let i = 0; i < blocks.length; i += 100) {
    const chunk = blocks.slice(i, i + 100);
    await notionRequest(apiKey, "PATCH", `/blocks/${pageId}/children`, {
      children: chunk,
    });
  }
}

export interface NotionDatabase {
  id: string;
  title: string;
  url: string;
}

/**
 * Search for databases by name
 */
export async function searchDatabases(
  apiKey: string,
  query?: string
): Promise<NotionDatabase[]> {
  const body: Record<string, unknown> = {
    filter: { property: "object", value: "database" },
    page_size: 100,
  };
  if (query) body.query = query;

  const response = await notionRequest<{
    results?: Array<{
      id: string;
      url?: string;
      title?: Array<{ plain_text?: string }>;
    }>;
  }>(apiKey, "POST", "/search", body);

  // Add null check for response
  if (!response) {
    throw new Error(
      "Notion search returned null response. Check your API key and integration access."
    );
  }

  const results = response.results;
  if (!Array.isArray(results)) {
    throw new Error(
      "Notion search returned unexpected format. Share at least one database with your integration."
    );
  }

  return results.map((db) => ({
    id: db.id,
    title: db.title?.[0]?.plain_text ?? "Untitled",
    url: db.url ?? "",
  }));
}

/**
 * Find a database by name (case-insensitive partial match)
 */
export async function findDatabaseByName(
  apiKey: string,
  name: string
): Promise<NotionDatabase | null> {
  const databases = await searchDatabases(apiKey, name);
  const exact = databases.find((db) => db.title.toLowerCase() === name.toLowerCase());
  if (exact) return exact;
  const partial = databases.find((db) =>
    db.title.toLowerCase().includes(name.toLowerCase())
  );
  return partial ?? null;
}

/**
 * List all databases the integration has access to
 */
export async function listAllDatabases(apiKey: string): Promise<NotionDatabase[]> {
  return searchDatabases(apiKey);
}

/**
 * Create a new page as a child of another page
 */
export async function createChildPage(
  apiKey: string,
  parentPageId: string,
  title: string,
  blocks: NotionBlock[]
): Promise<NotionPageResponse> {
  const body: Record<string, unknown> = {
    parent: { page_id: parentPageId },
    properties: {
      title: { title: [{ text: { content: title } }] },
    },
    children: blocks.slice(0, 100),
  };

  const page = await notionRequest<NotionPageResponse>(apiKey, "POST", "/pages", body);

  if (blocks.length > 100) {
    await appendBlocksToPage(apiKey, {
      pageId: page.id,
      blocks: blocks.slice(100),
    });
  }

  return page;
}
```

### scripts/package.json

```json
{
  "dependencies": {
    "@tryfabric/martian": "^1.2.4",
    "ws": "^8.18.0"
  },
  "devDependencies": {
    "tsx": "^4.19.0"
  }
}
```

### scripts/paths.ts

```typescript
import os from "node:os";
import path from "node:path";
import process from "node:process";

const APP_DATA_DIR = "baoyu-skills";
const NOTION_CLIPPER_DATA_DIR = "notion-clipper";
const PROFILE_DIR_NAME = "chrome-profile";

export function resolveUserDataRoot(): string {
  if (process.platform === "win32") {
    return process.env.APPDATA ?? path.join(os.homedir(), "AppData", "Roaming");
  }
  if (process.platform === "darwin") {
    return path.join(os.homedir(), "Library", "Application Support");
  }
  return process.env.XDG_DATA_HOME ?? path.join(os.homedir(), ".local", "share");
}

export function resolveNotionClipperChromeProfileDir(): string {
  const override = process.env.NOTION_CLIPPER_CHROME_PROFILE_DIR?.trim();
  if (override) return path.resolve(override);
  return path.join(resolveUserDataRoot(), APP_DATA_DIR, NOTION_CLIPPER_DATA_DIR, PROFILE_DIR_NAME);
}

export function resolveNotionApiKeyPath(): string {
  return path.join(os.homedir(), ".config", "notion", "api_key");
}
```

