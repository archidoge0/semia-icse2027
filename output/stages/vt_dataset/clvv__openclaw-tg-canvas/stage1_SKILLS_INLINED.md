---
name: tg-canvas
description: "Telegram Mini App Canvas. Renders agent-generated content (HTML, markdown) in a Telegram Mini App. Authenticated via Telegram initData — only approved users can view. Push content with `tg-canvas push` or via the /push API."
homepage: https://github.com/clvv/openclaw-tg-canvas
kind: server
metadata:
  {
    "openclaw": {
      "emoji": "🖼️",
      "kind": "server",
      "requires": {
        "bins": ["node", "cloudflared"],
        "env": ["BOT_TOKEN", "ALLOWED_USER_IDS", "JWT_SECRET", "MINIAPP_URL", "PUSH_TOKEN"]
      },
      "install": [
        {
          "id": "npm",
          "kind": "npm",
          "label": "Install dependencies (npm install)"
        }
      ]
    }
  }
---

**This is a server skill.** It includes a Node.js HTTP/WebSocket server (`server.js`), a CLI (`bin/tg-canvas.js`), and a Telegram Mini App frontend (`miniapp/`). It is not instruction-only.

Telegram Mini App Canvas renders agent-generated HTML or markdown inside a Telegram Mini App, with access limited to approved user IDs and authenticated via Telegram `initData` verification. It exposes a local push endpoint and a CLI command so agents can update the live canvas without manual UI steps.

## Prerequisites

- Node.js 18+ (tested with Node 18/20/22)
- `cloudflared` for HTTPS tunnel (required by Telegram Mini Apps)
- Telegram bot token

## Setup

1. Configure environment variables (see **Configuration** below) in your shell or a `.env` file.
2. Run the bot setup script to configure the menu button:
   ```bash
   BOT_TOKEN=... MINIAPP_URL=https://xxxx.trycloudflare.com node scripts/setup-bot.js
   ```
3. Start the server:
   ```bash
   node server.js
   ```
4. Start a Cloudflare tunnel to expose the Mini App over HTTPS:
   ```bash
   cloudflared tunnel --url http://localhost:3721
   ```

## Pushing Content from the Agent

- CLI:
  ```bash
  tg-canvas push --html "<h1>Hello</h1>"
  tg-canvas push --markdown "# Hello"
  tg-canvas push --a2ui @./a2ui.json
  ```
- HTTP API:
  ```bash
  curl -X POST http://127.0.0.1:3721/push \
    -H 'Content-Type: application/json' \
    -d '{"html":"<h1>Hello</h1>"}'
  ```

## Security

**What the Cloudflare tunnel exposes publicly:**

| Endpoint | Public? | Auth |
| --- | --- | --- |
| `GET /` | ✅ | None (serves static Mini App HTML) |
| `POST /auth` | ✅ | Telegram `initData` HMAC-SHA256 verification + `ALLOWED_USER_IDS` check |
| `GET /state` | ✅ | JWT required |
| `GET /ws` | ✅ | JWT required (WebSocket upgrade) |
| `POST /push` | ❌ loopback-only | `PUSH_TOKEN` required + loopback check |
| `POST /clear` | ❌ loopback-only | `PUSH_TOKEN` required + loopback check |
| `GET /health` | ❌ loopback-only | Loopback check only (read-only, low risk) |
| `GET/WS /oc/*` | ✅ | JWT required (from `/auth`), then cookie-backed session; upstream gateway auth injected server-side |

> ⚠️ **Cloudflared loopback bypass:** `cloudflared` (and other local tunnels) forward remote requests by making outbound TCP connections to `localhost`. This means all requests arriving via the tunnel appear to originate from `127.0.0.1` at the socket level — completely defeating the loopback-only IP check. **`PUSH_TOKEN` is therefore required and is enforced at startup.** The loopback check is retained as an additional layer but must not be relied on as the sole protection.

**Recommendations:**
- **Set `PUSH_TOKEN`** — the server will refuse to start without it. Generate one with: `openssl rand -hex 32`
- Use a strong random `JWT_SECRET` (32+ bytes).
- Keep `BOT_TOKEN`, `JWT_SECRET`, and `PUSH_TOKEN` secret; rotate if compromised.
- The Cloudflare tunnel exposes the Mini App publicly — the `ALLOWED_USER_IDS` check in `/auth` is the primary access control gate for the canvas.

### Control UI origin allowlist (required for websocket)

When using `/oc/*` over a public origin, add that origin to OpenClaw gateway config:

```json
{
  "gateway": {
    "controlUi": {
      "allowedOrigins": ["https://canvas.wdai.us"]
    }
  }
}
```

## Commands

- `tg-canvas push` — push HTML/markdown/text/A2UI
- `tg-canvas clear` — clear the canvas
- `tg-canvas health` — check server health

## Configuration

| Variable | Required | Description |
| --- | --- | --- |
| `BOT_TOKEN` | Yes | Telegram bot token used for API calls and auth verification. |
| `ALLOWED_USER_IDS` | Yes | Comma-separated Telegram user IDs allowed to view the Mini App. |
| `JWT_SECRET` | Yes | Secret used to sign session tokens. Use a long random value (32+ bytes). |
| `PORT` | No | Server port (default: `3721`). |
| `MINIAPP_URL` | Yes (for bot setup) | HTTPS URL of the Mini App (Cloudflare tunnel or nginx). |
| `PUSH_TOKEN` | Yes | Shared secret for `/push` and `/clear`. Sent via `X-Push-Token` header. Required because `cloudflared` makes loopback TCP connections, bypassing IP-based loopback checks. Generate with: `openssl rand -hex 32` |
| `TG_CANVAS_URL` | No | Base URL for the CLI (default: `http://127.0.0.1:3721`). |
| `ENABLE_OPENCLAW_PROXY` | No | Enable `/oc/*` proxy to local OpenClaw control UI (default: `true`). |
| `OPENCLAW_PROXY_HOST` | No | Upstream OpenClaw host for `/oc/*` (default: `127.0.0.1`). |
| `OPENCLAW_PROXY_PORT` | No | Upstream OpenClaw port for `/oc/*` (default: `18789`). |
| `OPENCLAW_GATEWAY_TOKEN` | No | Optional explicit gateway token for proxied control UI requests; if unset, server loads from `~/.openclaw/openclaw.json`. |

## [Additional Markdown]

### README.md

# Telegram Mini App Canvas (OpenClaw Skill)

[![ClawHub](https://img.shields.io/badge/ClawHub-openclaw--tg--canvas-blue)](https://clawhub.ai/skills/openclaw-tg-canvas)

This package provides a Telegram Mini App that renders agent-generated HTML or markdown in a secure canvas. Only approved Telegram user IDs can view the content, and the Mini App authenticates sessions using Telegram `initData` verification.

**Links:** [GitHub](https://github.com/clvv/openclaw-tg-canvas) · [ClawHub](https://clawhub.ai/skills/openclaw-tg-canvas)

## Quick Start

1. Clone or copy this folder into your OpenClaw workspace.
2. Install dependencies:
   ```bash
   npm install
   ```
3. Set environment variables (or create a `.env` file):
   ```bash
   export BOT_TOKEN=...
   export ALLOWED_USER_IDS=123456789
   export JWT_SECRET=...
   export PORT=3721
   ```
4. Start the server and Cloudflare tunnel:
   ```bash
   bash scripts/start.sh
   ```
5. Configure the bot menu button:
   ```bash
   BOT_TOKEN=... MINIAPP_URL=https://xxxx.trycloudflare.com node scripts/setup-bot.js
   ```

## Security

**What the Cloudflare tunnel exposes publicly:**

| Endpoint | Public? | Auth |
| --- | --- | --- |
| `GET /` | ✅ | None (serves static Mini App HTML) |
| `POST /auth` | ✅ | Telegram `initData` HMAC-SHA256 + `ALLOWED_USER_IDS` check |
| `GET /state` | ✅ | JWT required |
| `GET /ws` | ✅ | JWT required (WebSocket upgrade) |
| `POST /push` | ❌ not public-safe by IP alone | **`PUSH_TOKEN` required** + loopback check |
| `POST /clear` | ❌ not public-safe by IP alone | **`PUSH_TOKEN` required** + loopback check |
| `GET /health` | ❌ loopback-only | Loopback check |
| `GET/WS /oc/*` | ✅ | JWT required (tg-canvas auth) + server-side gateway proxy auth |

> ⚠️ Tunnel note: when using cloudflared, remote requests reach the app through a local TCP connection and can appear as loopback. Do **not** rely on loopback IP checks alone for privileged endpoints.

**Recommendations:**
- `PUSH_TOKEN` is mandatory (server refuses startup without it).
- Use a strong random `JWT_SECRET` (32+ bytes).
- Keep `BOT_TOKEN`, `JWT_SECRET`, `PUSH_TOKEN`, and gateway token secret.
- If using Control UI through `/oc/*`, add Mini App origin(s) to `gateway.controlUi.allowedOrigins` (e.g. `https://canvas.wdai.us`).

## HTTPS via nginx + Let's Encrypt (domain-based, no Cloudflare)

Use this if you already have a subdomain pointing at your VPS.

**1) Nginx HTTP config (ACME + proxy):**

```nginx
server {
  listen 80;
  listen [::]:80;
  server_name canvas.example.com;

  location ^~ /.well-known/acme-challenge/ {
    root /var/www/certbot;
    default_type text/plain;
  }

  location / {
    proxy_pass http://127.0.0.1:3721;
    proxy_http_version 1.1;
    proxy_set_header Host $host;
    proxy_set_header X-Real-IP $remote_addr;
    proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    proxy_set_header X-Forwarded-Proto $scheme;
    proxy_set_header Upgrade $http_upgrade;
    proxy_set_header Connection "upgrade";
  }
}
```

```bash
sudo mkdir -p /var/www/certbot/.well-known/acme-challenge
sudo nginx -t && sudo systemctl reload nginx
```

**2) Certbot (webroot):**

```bash
sudo certbot certonly --webroot -w /var/www/certbot -d canvas.example.com \
  -m you@example.com --agree-tos --non-interactive
```

**3) Enable HTTPS + redirect (certbot can do this):**

```bash
sudo certbot --nginx -d canvas.example.com -m you@example.com --agree-tos --redirect --non-interactive
```

**4) Verify (IPv4/IPv6):**

```bash
curl -4 https://canvas.example.com/
curl -6 https://canvas.example.com/
```

If IPv6 fails, add `listen [::]:80` / `listen [::]:443` or remove the AAAA record.

## OpenClaw Control UI via tg-canvas (auth-gated)

This skill can proxy OpenClaw Control UI through the Mini App under `/oc/*`.

- Entry URL: `/oc/?token=<tg-canvas-jwt>` (bootstrap), then cookie-backed session.
- Assets/API/WS are proxied through tg-canvas and remain gated by tg-canvas auth.
- Upstream gateway auth is injected server-side (never exposed to browser JS).

Environment flags:

- `ENABLE_OPENCLAW_PROXY=true` (default)
- `OPENCLAW_PROXY_HOST=127.0.0.1` (default)
- `OPENCLAW_PROXY_PORT=18789` (default)
- Optional `OPENCLAW_GATEWAY_TOKEN` (otherwise auto-loaded from `~/.openclaw/openclaw.json`)

For proxied Control UI websocket to be accepted, configure OpenClaw:

```json
{
  "gateway": {
    "controlUi": {
      "allowedOrigins": ["https://canvas.wdai.us"]
    }
  }
}
```

## Pushing Content from the Agent

Use the CLI or the HTTP `/push` API (loopback-only):

```bash
curl -X POST http://127.0.0.1:3721/push \
  -H 'Content-Type: application/json' \
  -d '{"html":"<h1>Hello Canvas</h1>"}'
```

Other formats:

```bash
curl -X POST http://127.0.0.1:3721/push \
  -H 'Content-Type: application/json' \
  -d '{"markdown":"# Hello"}'

curl -X POST http://127.0.0.1:3721/push \
  -H 'Content-Type: application/json' \
  -d '{"a2ui": {"type":"text","text":"Hello"}}'
```

CLI examples:

```bash
tg-canvas push --html "<h1>Hello</h1>"
tg-canvas push --markdown "# Hello"
tg-canvas push --a2ui @./a2ui.json
```

See `SKILL.md` for the agent command (`tg-canvas push`) and environment details.

## Health Endpoint

```bash
curl http://127.0.0.1:3721/health
```

Returns server uptime, active WebSocket client count, and whether a canvas state exists.

## Systemd (optional)

1) Copy the unit file and adjust paths if needed:

```bash
sudo cp tg-canvas.service /etc/systemd/system/tg-canvas.service
sudo systemctl daemon-reload
```

2) Create `/etc/default/tg-canvas` or use the existing `.env` in the repo:

```bash
sudo mkdir -p /etc/tg-canvas
sudo cp .env /etc/tg-canvas/.env
```

3) Update the unit file to point at the env file location:

```ini
EnvironmentFile=/etc/tg-canvas/.env
```

4) Enable and start:

```bash
sudo systemctl enable --now tg-canvas
sudo systemctl status tg-canvas
```

## Architecture

```
+-----------+        +------------------+        +---------------------+
|  Agent    |  push  |  Local server    |  HTTPS |  Telegram Mini App  |
| (OpenClaw)| -----> |  (localhost)     | -----> |  (Cloudflare URL)   |
+-----------+        +------------------+        +---------------------+
          ^                    |
          |                    | Telegram initData verification
          +--------------------+ (authorized users only)
```

## Publishing to ClawhHub

Ensure `SKILL.md`, scripts, and `.env.example` are included. Tag the repo with a version and publish according to ClawhHub guidelines.

## Security

Telegram Mini Apps pass a signed `initData` payload. The server validates this signature using your bot token, enforces `auth_date` freshness, and restricts access to `ALLOWED_USER_IDS`. JWTs are short-lived (`JWT_TTL_SECONDS`). The `/push` endpoint listens only on loopback and should never be exposed publicly. **If you expose /push beyond loopback, set `PUSH_TOKEN`.**

Also protect secrets: keep `.env` permissions tight (e.g., `chmod 600 .env`) or use a secrets store.

## Canvas Learnings (from live testing)

- **Inline scripts in injected HTML won't run** in Telegram WebView; the renderer re-inserts `<script>` tags to execute.
- **CORS can block direct fetches** from the Mini App; embed sanctioned widgets (e.g., TradingView) or proxy data server-side.
- **WebSocket upgrades require nginx headers** (`Upgrade`/`Connection`), or the app will show "Connecting" loops.
- **HTTPS is mandatory** for Mini Apps.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "clvv",
  "slug": "openclaw-tg-canvas",
  "displayName": "Telegram Mini App Canvas",
  "latest": {
    "version": "1.0.7",
    "publishedAt": 1772088774009,
    "commit": "https://github.com/openclaw/skills/commit/333b7a4d39783fd35ffc30aca827bbfbc6ad40a6"
  },
  "history": [
    {
      "version": "0.1.3",
      "publishedAt": 1771216396861,
      "commit": "https://github.com/openclaw/skills/commit/8e4b2416e0e6ff48937af038ef91bc3b3a3cbb9e"
    },
    {
      "version": "0.1.0",
      "publishedAt": 1771213876496,
      "commit": "https://github.com/openclaw/skills/commit/2842d906865d24e632d7d9b5ff63476276baf73a"
    }
  ]
}
```

### bin/tg-canvas.js

```javascript
#!/usr/bin/env node
"use strict";
const fs = require("fs");

const args = process.argv.slice(2);
const subcmd = args[0];
const BASE_URL = process.env.TG_CANVAS_URL || process.env.CANVAS_URL || "http://127.0.0.1:3721";
const PUSH_TOKEN = process.env.PUSH_TOKEN || "";

function usage(code = 0) {
  console.log(`Usage: tg-canvas <command> [options]
Commands: push | clear | health
Options (push): --html | --markdown | --text | --a2ui <json|@file> | --format | --content | --url`);
  process.exit(code);
}

function parseFlag(flag){
  const i = args.indexOf(flag);
  if (i < 0) return null;
  const v = args[i+1];
  if (!v || v.startsWith("--")) return null;
  return v;
}

function readMaybeFile(val, { parseJson=false }={}) {
  let raw = val;
  if (val && val.startsWith("@")) raw = fs.readFileSync(val.slice(1), "utf8");
  return parseJson ? JSON.parse(raw) : raw;
}

async function request(method, url, body){
  const headers = body ? {"Content-Type":"application/json"} : {};
  if (PUSH_TOKEN) headers["X-Push-Token"] = PUSH_TOKEN;
  const res = await fetch(url,{ method, headers, body: body?JSON.stringify(body):undefined });
  const text = await res.text();
  if (!res.ok) throw new Error(`HTTP ${res.status}: ${text}`);
  return text ? JSON.parse(text) : {};
}

async function main(){
  if (!subcmd) usage(1);
  const base = parseFlag("--url") || BASE_URL;
  if (subcmd === "health") return console.log(JSON.stringify(await request("GET", `${base}/health`),null,2));
  if (subcmd === "clear") return console.log(JSON.stringify(await request("POST", `${base}/clear`, {ok:true}),null,2));
  if (subcmd !== "push") return usage(1);

  const html=parseFlag("--html"), markdown=parseFlag("--markdown"), text=parseFlag("--text"), a2ui=parseFlag("--a2ui");
  const format=parseFlag("--format"), content=parseFlag("--content");
  let body=null;
  if (format && content) body = { format, content: format==="a2ui" ? readMaybeFile(content,{parseJson:true}) : readMaybeFile(content) };
  else if (html) body={html}; else if (markdown) body={markdown}; else if (text) body={text};
  else if (a2ui) body={a2ui: readMaybeFile(a2ui,{parseJson:true})}; else usage(1);

  console.log(JSON.stringify(await request("POST", `${base}/push`, body), null, 2));
}

main().catch(err=>{ console.error(err.message||String(err)); process.exit(1); });
```

### miniapp/app.js

```javascript
// OpenClaw Canvas Mini App
// Vanilla JS client for Telegram WebApp

(() => {
  const tg = window.Telegram?.WebApp;
  // Apply Telegram theme (light/dark)
  try {
    const theme = tg?.colorScheme || (window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light');
    document.documentElement.setAttribute('data-theme', theme);
  } catch (_) {}

  const contentEl = document.querySelector('.content-inner');
  const connDot = document.getElementById('connDot');
  const connText = document.getElementById('connText');
  const lastUpdatedEl = document.getElementById('lastUpdated');
  const openControlBtn = document.getElementById('openControlBtn');
  let openingControl = false;

  let jwt = null;
  let ws = null;
  let reconnectTimer = null;
  let lastUpdatedTs = null;
  let relativeTimer = null;

  // ---------- UI Helpers ----------
  function setStatus(state) {
    connDot.classList.remove('connected', 'connecting');
    if (state === 'connected') {
      connDot.classList.add('connected');
      connText.textContent = 'Connected';
    } else if (state === 'connecting' || state === 'reconnecting') {
      connDot.classList.add('connecting');
      connText.textContent = state === 'reconnecting' ? 'Reconnecting…' : 'Connecting…';
    } else {
      connText.textContent = 'Offline';
    }
  }

  function setControlButtonLoading(isLoading) {
    if (!openControlBtn) return;
    if (isLoading) {
      openControlBtn.disabled = true;
      openControlBtn.dataset.prevText = openControlBtn.textContent || 'Control';
      openControlBtn.textContent = 'Opening…';
      openControlBtn.style.opacity = '0.75';
      openControlBtn.style.cursor = 'wait';
    } else {
      openControlBtn.disabled = false;
      openControlBtn.textContent = openControlBtn.dataset.prevText || 'Control';
      openControlBtn.style.opacity = '';
      openControlBtn.style.cursor = '';
    }
  }

  function showCenter(message, withSpinner = false, buttonText = null, buttonHandler = null, useCard = true) {
    contentEl.innerHTML = '';
    const wrap = document.createElement('div');
    wrap.className = 'center fade-in';

    let holder = wrap;
    if (useCard) {
      const card = document.createElement('div');
      card.className = 'empty-card';
      wrap.appendChild(card);
      holder = card;
    }

    if (withSpinner) {
      const spinner = document.createElement('div');
      spinner.className = 'spinner';
      holder.appendChild(spinner);
    }

    const text = document.createElement('div');
    text.textContent = message;
    holder.appendChild(text);

    if (buttonText && buttonHandler) {
      const btn = document.createElement('button');
      btn.className = 'button';
      btn.textContent = buttonText;
      btn.addEventListener('click', buttonHandler);
      holder.appendChild(btn);
    }

    contentEl.appendChild(wrap);
  }

  function formatRelative(ts) {
    if (!ts) return '—';
    const delta = Math.max(0, Date.now() - ts);
    const sec = Math.floor(delta / 1000);
    if (sec < 5) return 'just now';
    if (sec < 60) return `${sec}s ago`;
    const min = Math.floor(sec / 60);
    if (min < 60) return `${min}m ago`;
    const hr = Math.floor(min / 60);
    if (hr < 24) return `${hr}h ago`;
    const days = Math.floor(hr / 24);
    return `${days}d ago`;
  }

  function updateLastUpdated(ts) {
    lastUpdatedTs = ts || Date.now();
    lastUpdatedEl.textContent = `Last updated ${formatRelative(lastUpdatedTs)}`;
    clearInterval(relativeTimer);
    relativeTimer = setInterval(() => {
      lastUpdatedEl.textContent = `Last updated ${formatRelative(lastUpdatedTs)}`;
    }, 30000);
  }

  // ---------- Markdown Renderer (minimal) ----------
  function escapeHtml(str) {
    return str
      .replace(/&/g, '&amp;')
      .replace(/</g, '&lt;')
      .replace(/>/g, '&gt;');
  }

  function renderMarkdown(md) {
    // Simple, safe markdown conversion
    const lines = md.split('\n');
    let html = '';
    let inCodeBlock = false;
    let listType = null; // 'ul' | 'ol'

    const closeList = () => {
      if (listType) {
        html += `</${listType}>`;
        listType = null;
      }
    };

    for (let i = 0; i < lines.length; i++) {
      let line = lines[i];

      // Code block (```) toggle
      if (line.trim().startsWith('```')) {
        if (!inCodeBlock) {
          closeList();
          inCodeBlock = true;
          html += '<pre><code>';
        } else {
          inCodeBlock = false;
          html += '</code></pre>';
        }
        continue;
      }

      if (inCodeBlock) {
        html += `${escapeHtml(line)}\n`;
        continue;
      }

      // Headings
      if (/^###\s+/.test(line)) {
        closeList();
        html += `<h3>${escapeHtml(line.replace(/^###\s+/, ''))}</h3>`;
        continue;
      }
      if (/^##\s+/.test(line)) {
        closeList();
        html += `<h2>${escapeHtml(line.replace(/^##\s+/, ''))}</h2>`;
        continue;
      }
      if (/^#\s+/.test(line)) {
        closeList();
        html += `<h1>${escapeHtml(line.replace(/^#\s+/, ''))}</h1>`;
        continue;
      }

      // Lists
      const ulMatch = /^-\s+/.test(line);
      const olMatch = /^\d+\.\s+/.test(line);
      if (ulMatch || olMatch) {
        const type = ulMatch ? 'ul' : 'ol';
        if (listType && listType !== type) closeList();
        if (!listType) {
          listType = type;
          html += `<${listType}>`;
        }
        const itemText = line.replace(ulMatch ? /^-\s+/ : /^\d+\.\s+/, '');
        html += `<li>${inlineMarkdown(escapeHtml(itemText))}</li>`;
        continue;
      } else {
        closeList();
      }

      // Paragraphs / blank
      if (line.trim() === '') {
        html += '<br />';
      } else {
        html += `<p>${inlineMarkdown(escapeHtml(line))}</p>`;
      }
    }

    closeList();
    return html;
  }

  function inlineMarkdown(text) {
    // bold **text**
    text = text.replace(/\*\*(.+?)\*\*/g, '<strong>$1</strong>');
    // italic *text*
    text = text.replace(/\*(.+?)\*/g, '<em>$1</em>');
    // inline code `code`
    text = text.replace(/`(.+?)`/g, '<code>$1</code>');
    return text;
  }

  // ---------- Rendering ----------
  function renderA2UI(container, a2uiPayload) {
    // Optional A2UI runtime hook. If present, use it. Otherwise show JSON.
    const runtime = window.OpenClawA2UI || window.A2UI || null;
    if (runtime && typeof runtime.render === 'function') {
      try {
        runtime.render(container, a2uiPayload);
        return;
      } catch (_) {
        // fall through to JSON
      }
    }
    const pre = document.createElement('pre');
    pre.textContent = JSON.stringify(a2uiPayload, null, 2);
    container.appendChild(pre);
  }

  function renderPayload(payload) {
    if (!payload || payload.type === 'clear') {
      showCenter('Waiting for content…');
      return;
    }

    const { format, content } = payload;
    contentEl.innerHTML = '';

    const container = document.createElement('div');
    container.className = 'fade-in';

    if (format === 'html') {
      // Trusted HTML from server (agent only)
      container.innerHTML = content || '';
      // Execute inline scripts (Telegram WebView doesn't run scripts from innerHTML)
      container.querySelectorAll('script').forEach((oldScript) => {
        const s = document.createElement('script');
        if (oldScript.src) s.src = oldScript.src;
        s.type = oldScript.type || 'text/javascript';
        s.text = oldScript.textContent || '';
        oldScript.replaceWith(s);
      });
    } else if (format === 'markdown') {
      container.innerHTML = renderMarkdown(content || '');
    } else if (format === 'a2ui') {
      renderA2UI(container, content || {});
    } else {
      // text
      const pre = document.createElement('pre');
      pre.textContent = content || '';
      container.appendChild(pre);
    }

    contentEl.appendChild(container);
    updateLastUpdated(Date.now());
  }

  // ---------- Auth + Networking ----------
  async function authenticate() {
    const initData = tg?.initData || '';
    try {
      const res = await fetch('/auth', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ initData }),
      });

      if (!res.ok) throw new Error('auth_failed');
      const data = await res.json();
      if (!data?.token) throw new Error('no_token');
      jwt = data.token;

      if (openControlBtn) {
        openControlBtn.onclick = () => {
          if (openingControl) return;
          openingControl = true;
          setControlButtonLoading(true);
          setStatus('connecting');
          connText.textContent = 'Opening control…';

          // Open control inline in the same Mini App WebView.
          setTimeout(() => {
            const url = `/oc/?token=${encodeURIComponent(jwt)}`;
            window.location.assign(url);
          }, 80);
        };
      }

      return true;
    } catch (e) {
      return false;
    }
  }

  async function fetchState() {
    try {
      const res = await fetch(`/state?token=${encodeURIComponent(jwt)}`);
      if (!res.ok) return null;
      return await res.json();
    } catch (e) {
      return null;
    }
  }

  function connectWS() {
    if (!jwt) return;

    const proto = location.protocol === 'https:' ? 'wss:' : 'ws:';
    const wsUrl = `${proto}//${location.host}/ws?token=${encodeURIComponent(jwt)}`;

    setStatus('connecting');
    ws = new WebSocket(wsUrl);

    ws.onopen = () => {
      setStatus('connected');
    };

    ws.onmessage = (event) => {
      try {
        const msg = JSON.parse(event.data);
        if (msg.type === 'ping') return;
        if (msg.type === 'clear') {
          renderPayload({ type: 'clear' });
          return;
        }
        if (msg.type === 'canvas') {
          renderPayload(msg);
        }
      } catch (e) {
        // ignore malformed message
      }
    };

    ws.onerror = () => {
      setStatus('reconnecting');
      showCenter('Connection lost. Reconnecting…', true);
    };

    ws.onclose = () => {
      setStatus('reconnecting');
      showCenter('Connection lost. Reconnecting…', true);
      scheduleReconnect();
    };
  }

  function scheduleReconnect() {
    clearTimeout(reconnectTimer);
    reconnectTimer = setTimeout(() => {
      connectWS();
    }, 3000);
  }

  // ---------- Boot ----------
  async function boot() {
    setStatus('connecting');
    showCenter('Connecting…', true, null, null, false);

    const authed = await authenticate();
    if (!authed) {
      setStatus('disconnected');
      showCenter('Access denied', false, 'Close', () => tg?.close?.());
      return;
    }

    // Fetch current state before WS connect
    const state = await fetchState();
    if (state) renderPayload(state);
    else showCenter('Waiting for content…');

    connectWS();
  }

  boot();
})();
```

### miniapp/index.html

```html
<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover" />
    <title>OpenClaw Canvas</title>
    <!-- Telegram WebApp SDK -->
    <script src="https://telegram.org/js/telegram-web-app.js"></script>
    <link rel="stylesheet" href="/miniapp/style.css" />
  </head>
  <body>
    <div id="app" class="app">
      <header class="topbar">
        <div class="title-wrap">
          <div class="title">OpenClaw Canvas</div>
          <div id="lastUpdated" class="subtitle">Last updated —</div>
        </div>
        <div class="status" role="status" aria-live="polite">
          <span id="connDot" class="conn-dot" aria-hidden="true"></span>
          <span id="connText" class="conn-text">Connecting…</span>
        </div>
        <button id="openControlBtn" class="button" style="margin-left:8px; padding:6px 10px;">Control</button>
      </header>

      <main id="content" class="content" role="main">
        <div class="content-inner">
          <!-- Dynamic content rendered here -->
        </div>
      </main>
    </div>

    <script>
      // Ensure Telegram WebApp is ready and expanded to full height
      if (window.Telegram && window.Telegram.WebApp) {
        Telegram.WebApp.ready();
        Telegram.WebApp.expand();
      }
    </script>
    <script src="/miniapp/app.js"></script>
  </body>
</html>
```

### miniapp/style.css

```css
:root {
  /* Light defaults */
  --tg-bg: #ffffff;
  --tg-text: #111111;
  --tg-hint: #7d7d7d;
  --tg-link: #2481cc;
  --tg-btn: #2481cc;
  --tg-btn-text: #ffffff;
  --tg-secondary-bg: #f2f2f2;
}

/* Prefer Telegram theme vars when available */
:root[data-theme="light"] {
  --tg-bg: var(--tg-theme-bg-color, #ffffff);
  --tg-text: var(--tg-theme-text-color, #111111);
  --tg-hint: var(--tg-theme-hint-color, #7d7d7d);
  --tg-link: var(--tg-theme-link-color, #2481cc);
  --tg-btn: var(--tg-theme-button-color, #2481cc);
  --tg-btn-text: var(--tg-theme-button-text-color, #ffffff);
  --tg-secondary-bg: var(--tg-theme-secondary-bg-color, #f2f2f2);
}

:root[data-theme="dark"] {
  --tg-bg: var(--tg-theme-bg-color, #0f0f10);
  --tg-text: var(--tg-theme-text-color, #f3f4f6);
  --tg-hint: var(--tg-theme-hint-color, #9aa0a6);
  --tg-link: var(--tg-theme-link-color, #8ab4f8);
  --tg-btn: var(--tg-theme-button-color, #2f81f7);
  --tg-btn-text: var(--tg-theme-button-text-color, #ffffff);
  --tg-secondary-bg: var(--tg-theme-secondary-bg-color, #1b1c1f);
}

* {
  box-sizing: border-box;
}

html, body {
  width: 100%;
  height: 100%;
  margin: 0;
  padding: 0;
  overflow: hidden; /* no outer scroll */
  background: var(--tg-bg);
  color: var(--tg-text);
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
}

.app {
  display: flex;
  flex-direction: column;
  width: 100%;
  height: 100%;
}

.topbar {
  position: sticky;
  top: 0;
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 12px 16px 8px;
  background: var(--tg-bg);
  z-index: 5;
  border-bottom: 1px solid var(--tg-secondary-bg);
}

.title-wrap {
  display: flex;
  flex-direction: column;
  gap: 2px;
}

.title {
  font-size: 14px;
  font-weight: 600;
  color: var(--tg-hint);
  letter-spacing: 0.2px;
}

.subtitle {
  font-size: 12px;
  color: var(--tg-hint);
}

.status {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  padding: 6px 10px;
  border-radius: 999px;
  background: var(--tg-secondary-bg);
  color: var(--tg-hint);
  font-size: 12px;
  white-space: nowrap;
}

.conn-text {
  font-weight: 600;
}

.conn-dot {
  width: 8px;
  height: 8px;
  border-radius: 50%;
  background: #9aa0a6; /* disconnected */
  box-shadow: 0 0 0 2px var(--tg-secondary-bg);
}

.conn-dot.connected {
  background: #27ae60; /* connected */
}

.conn-dot.connecting {
  background: #f2c94c; /* connecting */
}

.content {
  flex: 1;
  overflow-y: auto;
  -webkit-overflow-scrolling: touch;
  padding: 12px 16px 20px;
}

.content-inner {
  max-width: 720px;
  margin: 0 auto;
}

.fade-in {
  animation: fadeIn 220ms ease-in;
}

@keyframes fadeIn {
  from { opacity: 0; transform: translateY(4px); }
  to { opacity: 1; transform: translateY(0); }
}

.center {
  min-height: 60vh;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-direction: column;
  gap: 10px;
  color: var(--tg-hint);
  text-align: center;
  padding: 24px;
}

.empty-card {
  border: 1px dashed var(--tg-secondary-bg);
  border-radius: 14px;
  padding: 18px 16px;
  background: #fff;
}

.spinner {
  width: 26px;
  height: 26px;
  border: 3px solid var(--tg-secondary-bg);
  border-top-color: var(--tg-link);
  border-radius: 50%;
  animation: spin 0.9s linear infinite;
}

@keyframes spin {
  to { transform: rotate(360deg); }
}

.button {
  border: none;
  border-radius: 10px;
  padding: 10px 16px;
  background: var(--tg-btn);
  color: var(--tg-btn-text);
  font-size: 14px;
  font-weight: 600;
}

@media (max-width: 420px) {
  .topbar {
    padding: 10px 12px 6px;
  }
  .status {
    padding: 4px 8px;
    font-size: 11px;
  }
  .content {
    padding: 10px 12px 18px;
  }
}

/* Markdown styles */
.content h1, .content h2, .content h3 {
  margin: 14px 0 8px;
}

.content p {
  margin: 8px 0;
  line-height: 1.45;
}

.content ul, .content ol {
  padding-left: 20px;
  margin: 8px 0;
}

.content code {
  background: var(--tg-secondary-bg);
  padding: 2px 4px;
  border-radius: 4px;
  font-size: 0.92em;
}

.content pre {
  background: var(--tg-secondary-bg);
  padding: 10px;
  border-radius: 8px;
  overflow-x: auto;
}
```

### package.json

```json
{
  "name": "openclaw-tg-canvas",
  "version": "0.1.4",
  "description": "Telegram Mini App Canvas for OpenClaw",
  "main": "server.js",
  "scripts": {
    "start": "node server.js"
  },
  "bin": {
    "tg-canvas": "bin/tg-canvas.js"
  },
  "dependencies": {
    "ws": "^8.0.0"
  },
  "engines": {
    "node": ">=18"
  }
}
```

### scripts/setup-bot.js

```javascript
#!/usr/bin/env node
/*
 * Configure Telegram bot menu button and /canvas command.
 * Usage: node scripts/setup-bot.js
 */

const fs = require('fs');
const path = require('path');

function parseDotEnv(envPath) {
  if (!fs.existsSync(envPath)) return {};
  const out = {};
  const lines = fs.readFileSync(envPath, 'utf8').split(/\r?\n/);
  for (const line of lines) {
    if (!line || line.trim().startsWith('#')) continue;
    const idx = line.indexOf('=');
    if (idx === -1) continue;
    const key = line.slice(0, idx).trim();
    let val = line.slice(idx + 1).trim();
    if ((val.startsWith('"') && val.endsWith('"')) || (val.startsWith("'") && val.endsWith("'"))) {
      val = val.slice(1, -1);
    }
    out[key] = val;
  }
  return out;
}

async function callTelegram(token, method, payload) {
  const url = `https://api.telegram.org/bot${token}/${method}`;
  const res = await fetch(url, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(payload),
  });
  const json = await res.json().catch(() => ({}));
  if (!res.ok || !json.ok) {
    const errMsg = json?.description || res.statusText || 'Unknown error';
    throw new Error(`${method} failed: ${errMsg}`);
  }
  return json;
}

async function main() {
  const envFromFile = parseDotEnv(path.resolve(process.cwd(), '.env'));
  const BOT_TOKEN = process.env.BOT_TOKEN || envFromFile.BOT_TOKEN;
  const MINIAPP_URL = process.env.MINIAPP_URL || envFromFile.MINIAPP_URL;

  if (!BOT_TOKEN || !MINIAPP_URL) {
    console.error('Missing BOT_TOKEN or MINIAPP_URL');
    process.exit(1);
  }

  try {
    await callTelegram(BOT_TOKEN, 'setChatMenuButton', {
      menu_button: {
        type: 'web_app',
        text: 'Canvas',
        web_app: { url: MINIAPP_URL },
      },
    });
    console.log('Menu button configured.');

    await callTelegram(BOT_TOKEN, 'setMyCommands', {
      commands: [
        { command: 'canvas', description: 'Open Canvas' },
      ],
    });
    console.log('/canvas command registered.');
  } catch (err) {
    console.error(err.message || String(err));
    process.exit(1);
  }
}

main();
```

### scripts/start.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

if [[ -z "${BOT_TOKEN:-}" ]]; then
  echo "Missing BOT_TOKEN" >&2
  exit 1
fi
if [[ -z "${ALLOWED_USER_IDS:-}" ]]; then
  echo "Missing ALLOWED_USER_IDS" >&2
  exit 1
fi
if [[ -z "${PUSH_TOKEN:-}" ]]; then
  echo "Missing PUSH_TOKEN — required when using cloudflared (loopback check alone is not sufficient)." >&2
  echo "Generate one with: openssl rand -hex 32" >&2
  exit 1
fi

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT_DIR"

if [[ ! -d node_modules ]]; then
  echo "Installing dependencies..."
  npm install
fi

mkdir -p logs
SERVER_LOG="logs/server.log"

# Start server
node server.js >>"$SERVER_LOG" 2>&1 &
SERVER_PID=$!

echo "Server started (pid $SERVER_PID)."

# Start cloudflared and capture URL
CF_LOG="logs/cloudflared.log"
: > "$CF_LOG"

cloudflared tunnel --url http://localhost:3721 2>&1 | tee -a "$CF_LOG" &
CF_PID=$!

TUNNEL_URL=""
for i in {1..60}; do
  if grep -Eo 'https://[-a-zA-Z0-9]+\.trycloudflare\.com' "$CF_LOG" >/dev/null 2>&1; then
    TUNNEL_URL=$(grep -Eo 'https://[-a-zA-Z0-9]+\.trycloudflare\.com' "$CF_LOG" | tail -n1)
    break
  fi
  sleep 1
  # If cloudflared crashed, bail out
  if ! kill -0 "$CF_PID" >/dev/null 2>&1; then
    echo "cloudflared exited early. Check $CF_LOG" >&2
    exit 1
  fi
done

if [[ -z "$TUNNEL_URL" ]]; then
  echo "Failed to detect Cloudflare tunnel URL. Check $CF_LOG" >&2
  exit 1
fi

echo "Mini App URL: $TUNNEL_URL"
echo "Run: BOT_TOKEN=... MINIAPP_URL=$TUNNEL_URL node scripts/setup-bot.js"

echo "Tailing server logs ($SERVER_LOG). Press Ctrl+C to stop." 
tail -f "$SERVER_LOG"
```

### scripts/tunnel-openclaw-control.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# Expose local OpenClaw Control UI (127.0.0.1:18789) via Cloudflare quick tunnel.
# WARNING: This creates a public URL. Treat it as sensitive.

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT_DIR"
mkdir -p logs

if ! command -v cloudflared >/dev/null 2>&1; then
  echo "cloudflared not found. Install it first." >&2
  exit 1
fi

LOG="logs/cloudflared-control.log"
PIDFILE="logs/cloudflared-control.pid"
: > "$LOG"

nohup cloudflared tunnel --url http://127.0.0.1:18789 >>"$LOG" 2>&1 &
PID=$!
echo "$PID" > "$PIDFILE"

for i in {1..60}; do
  URL=$(grep -Eo 'https://[-a-zA-Z0-9]+\.trycloudflare\.com' "$LOG" | tail -n1 || true)
  if [[ -n "$URL" ]]; then
    echo "OpenClaw Control tunnel started"
    echo "PID: $PID"
    echo "URL: $URL"
    exit 0
  fi
  sleep 1
  if ! kill -0 "$PID" >/dev/null 2>&1; then
    echo "cloudflared exited early. Check $LOG" >&2
    tail -n 40 "$LOG" >&2
    exit 1
  fi
done

echo "Timed out waiting for tunnel URL. Check $LOG" >&2
exit 1
```

### server.js

```javascript
#!/usr/bin/env node
"use strict";

// Telegram Mini App Canvas server
// - HTTP server for static files + REST endpoints
// - WebSocket server for pushing canvas updates

const http = require("http");
const fs = require("fs");
const path = require("path");
const crypto = require("crypto");
const { WebSocketServer } = require("ws");

// ---- Config ----
const BOT_TOKEN = process.env.BOT_TOKEN || "";
const ALLOWED_USER_IDS = (process.env.ALLOWED_USER_IDS || "")
  .split(",")
  .map((s) => s.trim())
  .filter(Boolean);
const JWT_SECRET = process.env.JWT_SECRET || crypto.randomBytes(32).toString("hex");
const JWT_TTL_SECONDS = parseInt(process.env.JWT_TTL_SECONDS || "900", 10); // 15m
const INIT_DATA_MAX_AGE_SECONDS = parseInt(process.env.INIT_DATA_MAX_AGE_SECONDS || "300", 10); // 5m
const PORT = parseInt(process.env.PORT || "3721", 10);
const PUSH_TOKEN = process.env.PUSH_TOKEN || ""; // required — server will refuse /push and /clear without it
const RATE_LIMIT_AUTH_PER_MIN = parseInt(process.env.RATE_LIMIT_AUTH_PER_MIN || "30", 10);
const RATE_LIMIT_STATE_PER_MIN = parseInt(process.env.RATE_LIMIT_STATE_PER_MIN || "120", 10);
const ENABLE_OPENCLAW_PROXY = (process.env.ENABLE_OPENCLAW_PROXY || "true") === "true";
const OPENCLAW_PROXY_HOST = process.env.OPENCLAW_PROXY_HOST || "127.0.0.1";
const OPENCLAW_PROXY_PORT = parseInt(process.env.OPENCLAW_PROXY_PORT || "18789", 10);
let OPENCLAW_GATEWAY_TOKEN = process.env.OPENCLAW_GATEWAY_TOKEN || "";

// ---- Startup validation ----
// PUSH_TOKEN is required because cloudflared (and similar tunnels) forward
// remote requests as loopback TCP connections, bypassing the IP-based loopback
// check entirely. Without a PUSH_TOKEN, anyone who discovers the public tunnel
// URL can call /push and /clear.
if (!PUSH_TOKEN) {
  console.error(
    "[FATAL] PUSH_TOKEN is not set. Set PUSH_TOKEN to a strong random secret before starting the server.\n" +
    "        The loopback-only check is NOT sufficient when using cloudflared or any other local tunnel,\n" +
    "        because the tunnel connects to the server via localhost, making all remote requests appear\n" +
    "        to originate from 127.0.0.1. PUSH_TOKEN is your only protection for /push and /clear."
  );
  process.exit(1);
}

// Best effort: auto-load gateway auth token so proxied control-ui WS can authenticate.
if (!OPENCLAW_GATEWAY_TOKEN) {
  try {
    const cfgPath = '/home/wdai/.openclaw/openclaw.json';
    const cfg = JSON.parse(fs.readFileSync(cfgPath, 'utf8'));
    OPENCLAW_GATEWAY_TOKEN = cfg?.gateway?.auth?.token || '';
  } catch (_) {
    // ignore
  }
}
console.log(`[tg-canvas] OPENCLAW_PROXY token loaded: ${OPENCLAW_GATEWAY_TOKEN ? 'yes' : 'no'}`);

// ---- Helpers ----
const MINIAPP_DIR = path.join(__dirname, "miniapp");

function isLoopbackAddress(addr) {
  return addr === "127.0.0.1" || addr === "::1" || addr === "::ffff:127.0.0.1";
}

function sendJson(res, statusCode, obj) {
  const body = JSON.stringify(obj);
  res.writeHead(statusCode, {
    "Content-Type": "application/json",
    "Content-Length": Buffer.byteLength(body),
  });
  res.end(body);
}

function readBodyJson(req) {
  return new Promise((resolve, reject) => {
    let data = "";
    req.on("data", (chunk) => {
      data += chunk;
      if (data.length > 1e6) {
        // 1MB limit
        req.destroy();
        reject(new Error("Body too large"));
      }
    });
    req.on("end", () => {
      try {
        const parsed = JSON.parse(data || "{}");
        resolve(parsed);
      } catch (err) {
        reject(err);
      }
    });
    req.on("error", reject);
  });
}

function base64url(input) {
  return Buffer.from(input)
    .toString("base64")
    .replace(/=/g, "")
    .replace(/\+/g, "-")
    .replace(/\//g, "_");
}

function signJwt(payload) {
  const header = { alg: "HS256", typ: "JWT" };
  const headerB64 = base64url(JSON.stringify(header));
  const payloadB64 = base64url(JSON.stringify(payload));
  const data = `${headerB64}.${payloadB64}`;
  const sig = crypto.createHmac("sha256", JWT_SECRET).update(data).digest("base64")
    .replace(/=/g, "")
    .replace(/\+/g, "-")
    .replace(/\//g, "_");
  return `${data}.${sig}`;
}

function verifyJwt(token) {
  try {
    const parts = token.split(".");
    if (parts.length !== 3) return null;
    const [headerB64, payloadB64, sig] = parts;
    const data = `${headerB64}.${payloadB64}`;
    const expectedSig = crypto.createHmac("sha256", JWT_SECRET).update(data).digest("base64")
      .replace(/=/g, "")
      .replace(/\+/g, "-")
      .replace(/\//g, "_");
    if (!crypto.timingSafeEqual(Buffer.from(sig), Buffer.from(expectedSig))) return null;
    const payloadJson = Buffer.from(payloadB64.replace(/-/g, "+").replace(/_/g, "/"), "base64").toString();
    const payload = JSON.parse(payloadJson);
    const now = Math.floor(Date.now() / 1000);
    if (!payload.exp) return null;
    if (now > payload.exp) return null;
    if (payload.iat && payload.iat > now + 60) return null;
    return payload;
  } catch (err) {
    return null;
  }
}

function verifyTelegramInitData(initData) {
  if (!BOT_TOKEN) {
    return { ok: false, error: "BOT_TOKEN not configured" };
  }
  const params = new URLSearchParams(initData);
  const hash = params.get("hash");
  if (!hash) return { ok: false, error: "Missing hash" };

  // Build data check string
  const pairs = [];
  for (const [key, value] of params.entries()) {
    if (key === "hash") continue;
    pairs.push([key, value]);
  }
  pairs.sort((a, b) => a[0].localeCompare(b[0]));
  const dataCheckString = pairs.map(([k, v]) => `${k}=${v}`).join("\n");

  // HMAC-SHA256 per Telegram spec:
  // secret_key = HMAC-SHA256(key="WebAppData", data=BOT_TOKEN)
  const secretKey = crypto.createHmac("sha256", "WebAppData").update(BOT_TOKEN).digest();
  const computedHash = crypto.createHmac("sha256", secretKey).update(dataCheckString).digest("hex");

  if (computedHash !== hash) {
    return { ok: false, error: "Invalid initData hash" };
  }

  const userRaw = params.get("user");
  let user = null;
  try {
    user = userRaw ? JSON.parse(userRaw) : null;
  } catch (_) {
    return { ok: false, error: "Invalid user JSON" };
  }

  if (!user || typeof user.id === "undefined") {
    return { ok: false, error: "Missing user.id" };
  }

  if (!ALLOWED_USER_IDS.includes(String(user.id))) {
    return { ok: false, error: "User not allowed" };
  }

  const authDate = parseInt(params.get("auth_date") || "0", 10);
  if (!authDate) {
    return { ok: false, error: "Missing auth_date" };
  }
  const nowSec = Math.floor(Date.now() / 1000);
  if (authDate > nowSec + 60) {
    return { ok: false, error: "auth_date is in the future" };
  }
  if (nowSec - authDate > INIT_DATA_MAX_AGE_SECONDS) {
    return { ok: false, error: "initData expired" };
  }

  const replayKey = `${user.id}:${authDate}:${hash}`;
  if (isInitDataReplayed(replayKey)) {
    return { ok: false, error: "initData replayed" };
  }
  markInitDataUsed(replayKey, INIT_DATA_MAX_AGE_SECONDS);

  return { ok: true, user };
}

function contentTypeFor(filePath) {
  const ext = path.extname(filePath).toLowerCase();
  switch (ext) {
    case ".html": return "text/html";
    case ".js": return "text/javascript";
    case ".css": return "text/css";
    case ".json": return "application/json";
    case ".png": return "image/png";
    case ".jpg":
    case ".jpeg": return "image/jpeg";
    case ".svg": return "image/svg+xml";
    case ".gif": return "image/gif";
    default: return "application/octet-stream";
  }
}

function serveFile(res, filePath) {
  fs.readFile(filePath, (err, data) => {
    if (err) {
      res.writeHead(404);
      res.end("Not found");
      return;
    }
    res.writeHead(200, { "Content-Type": contentTypeFor(filePath) });
    res.end(data);
  });
}

function parseCookies(req) {
  const raw = req.headers.cookie || "";
  const out = {};
  raw.split(";").forEach((part) => {
    const i = part.indexOf("=");
    if (i > 0) out[part.slice(0, i).trim()] = decodeURIComponent(part.slice(i + 1).trim());
  });
  return out;
}

function getJwtFromRequest(req, urlObj) {
  const auth = req.headers["authorization"] || "";
  const bearer = auth.startsWith("Bearer ") ? auth.slice(7) : "";
  const queryToken = urlObj.searchParams.get("token") || "";
  const cookieToken = parseCookies(req).oc_jwt || "";
  return bearer || queryToken || cookieToken;
}

function patchControlCsp(headersIn) {
  const headers = { ...headersIn };
  const cspKey = Object.keys(headers).find((k) => k.toLowerCase() === 'content-security-policy');
  if (!cspKey) return headers;

  let csp = String(headers[cspKey] || '');
  // Allow Google Fonts used by control-ui styles without broadly opening script sources.
  if (/style-src\s/.test(csp) && !/fonts\.googleapis\.com/.test(csp)) {
    csp = csp.replace(/style-src\s+([^;]+)/, (m, p1) => `style-src ${p1} https://fonts.googleapis.com`);
  }
  if (/font-src\s/.test(csp)) {
    if (!/fonts\.gstatic\.com/.test(csp)) {
      csp = csp.replace(/font-src\s+([^;]+)/, (m, p1) => `font-src ${p1} https://fonts.gstatic.com data:`);
    }
  } else {
    csp += '; font-src \"self\" https://fonts.gstatic.com data:';
  }
  headers[cspKey] = csp;
  return headers;
}

function proxyToOpenClaw(req, res, targetPath) {
  const headers = { ...req.headers };
  delete headers.host;
  if (OPENCLAW_GATEWAY_TOKEN) {
    headers.authorization = `Bearer ${OPENCLAW_GATEWAY_TOKEN}`;
  }

  const proxyReq = http.request(
    {
      host: OPENCLAW_PROXY_HOST,
      port: OPENCLAW_PROXY_PORT,
      method: req.method,
      path: targetPath,
      headers,
    },
    (proxyRes) => {
      const isConfig = targetPath.startsWith('/__openclaw/control-ui-config.json');
      if (!isConfig) {
        const patchedHeaders = patchControlCsp(proxyRes.headers);
        res.writeHead(proxyRes.statusCode || 502, patchedHeaders);
        proxyRes.pipe(res);
        return;
      }

      let buf = '';
      proxyRes.setEncoding('utf8');
      proxyRes.on('data', (d) => (buf += d));
      proxyRes.on('end', () => {
        try {
          const j = JSON.parse(buf || '{}');
          const host = req.headers.host || '';
          const scheme = /localhost|127\.0\.0\.1/.test(host) ? 'ws' : 'wss';
          j.gatewayUrl = `${scheme}://${host}`;
          const out = JSON.stringify(j);
          res.writeHead(200, { 'Content-Type': 'application/json', 'Content-Length': Buffer.byteLength(out) });
          res.end(out);
        } catch {
          res.writeHead(proxyRes.statusCode || 502, proxyRes.headers);
          res.end(buf);
        }
      });
    }
  );

  proxyReq.on("error", (err) => {
    console.error("OpenClaw proxy error:", err.message);
    sendJson(res, 502, { error: "OpenClaw proxy unavailable" });
  });

  req.pipe(proxyReq);
}

// ---- Simple in-memory rate limiter ----
const rateLimitBuckets = new Map();
function rateLimit(key, limit, windowMs) {
  const now = Date.now();
  const bucket = rateLimitBuckets.get(key) || { count: 0, resetAt: now + windowMs };
  if (now > bucket.resetAt) {
    bucket.count = 0;
    bucket.resetAt = now + windowMs;
  }
  bucket.count += 1;
  rateLimitBuckets.set(key, bucket);
  return bucket.count <= limit;
}

// ---- initData replay cache ----
const initDataReplay = new Map();
function markInitDataUsed(key, ttlSeconds) {
  const now = Date.now();
  initDataReplay.set(key, now + ttlSeconds * 1000);
}
function isInitDataReplayed(key) {
  const now = Date.now();
  const expires = initDataReplay.get(key);
  if (!expires) return false;
  if (now > expires) {
    initDataReplay.delete(key);
    return false;
  }
  return true;
}

// ---- In-memory canvas state ----
let currentState = null; // { content, format }

// ---- WebSocket management ----
const wsClients = new Set();

function broadcast(obj) {
  const msg = JSON.stringify(obj);
  let count = 0;
  for (const ws of wsClients) {
    if (ws.readyState === ws.OPEN) {
      ws.send(msg);
      count++;
    }
  }
  return count;
}

// ---- HTTP server ----
const server = http.createServer(async (req, res) => {
  try {
    const url = new URL(req.url, `http://${req.headers.host}`);

    // Auth-gated proxy to local OpenClaw control UI.
    // Expose via /oc/* through tg-canvas only (JWT required).
    if (ENABLE_OPENCLAW_PROXY && url.pathname.startsWith("/oc/")) {
      const ip = req.socket.remoteAddress || "unknown";
      if (!rateLimit(`oc:${ip}`, RATE_LIMIT_STATE_PER_MIN, 60_000)) {
        return sendJson(res, 429, { error: "Rate limit" });
      }

      // Bootstrap cookie session from one-time token in URL.
      const queryToken = url.searchParams.get("token") || "";
      if (queryToken) {
        const qp = verifyJwt(queryToken);
        if (!qp) return sendJson(res, 401, { error: "Invalid token" });
        res.writeHead(302, {
          "Set-Cookie": `oc_jwt=${encodeURIComponent(queryToken)}; Path=/; HttpOnly; SameSite=Lax; Max-Age=${JWT_TTL_SECONDS}`,
          "Location": "/oc/",
        });
        return res.end();
      }

      const token = getJwtFromRequest(req, url);
      const payload = verifyJwt(token);
      if (!payload) return sendJson(res, 401, { error: "Invalid token" });

      // Do not forward auth token query params to the upstream control UI.
      url.searchParams.delete("token");
      const qs = url.searchParams.toString();
      const targetPath = url.pathname.replace(/^\/oc/, "") + (qs ? `?${qs}` : "");
      return proxyToOpenClaw(req, res, targetPath);
    }

    // Support absolute control-ui asset/API paths that may be requested from /oc/ pages.
    // Only proxy when request originated from /oc/ and auth token is valid.
    if (ENABLE_OPENCLAW_PROXY) {
      const ocLikePath =
        url.pathname.startsWith('/assets/') ||
        url.pathname === '/favicon.svg' ||
        url.pathname === '/favicon-32.png' ||
        url.pathname === '/apple-touch-icon.png' ||
        url.pathname.startsWith('/api/') ||
        url.pathname.startsWith('/__openclaw/');
      const referer = req.headers.referer || '';
      if (ocLikePath && referer.includes('/oc/')) {
        const token = getJwtFromRequest(req, url);
        const payload = verifyJwt(token);
        if (!payload) return sendJson(res, 401, { error: 'Invalid token' });
        const qs = url.searchParams.toString();
        const targetPath = url.pathname + (qs ? `?${qs}` : '');
        return proxyToOpenClaw(req, res, targetPath);
      }
    }

    // Serve index
    if (req.method === "GET" && url.pathname === "/") {
      const indexPath = path.join(MINIAPP_DIR, "index.html");
      return serveFile(res, indexPath);
    }

    // Serve static miniapp files
    if (req.method === "GET" && url.pathname.startsWith("/miniapp/")) {
      const relPath = url.pathname.replace("/miniapp/", "");
      const safePath = path.normalize(relPath).replace(/^\.\.(\/|\\|$)/, "");
      const filePath = path.join(MINIAPP_DIR, safePath);
      return serveFile(res, filePath);
    }

    // Auth endpoint
    if (req.method === "POST" && url.pathname === "/auth") {
      const ip = req.socket.remoteAddress || "unknown";
      if (!rateLimit(`auth:${ip}`, RATE_LIMIT_AUTH_PER_MIN, 60_000)) {
        return sendJson(res, 429, { error: "Rate limit" });
      }
      const body = await readBodyJson(req);
      const initData = body.initData;
      if (!initData) return sendJson(res, 400, { error: "Missing initData" });

      const result = verifyTelegramInitData(initData);
      if (!result.ok) return sendJson(res, 401, { error: result.error });

      const now = Math.floor(Date.now() / 1000);
      const exp = now + JWT_TTL_SECONDS;
      const token = signJwt({ userId: String(result.user.id), iat: now, exp, jti: crypto.randomUUID() });
      return sendJson(res, 200, {
        token,
        user: { id: result.user.id, username: result.user.username || null },
      });
    }

    // State endpoint
    if (req.method === "GET" && url.pathname === "/state") {
      const ip = req.socket.remoteAddress || "unknown";
      if (!rateLimit(`state:${ip}`, RATE_LIMIT_STATE_PER_MIN, 60_000)) {
        return sendJson(res, 429, { error: "Rate limit" });
      }
      const token = url.searchParams.get("token") || "";
      const payload = verifyJwt(token);
      if (!payload) return sendJson(res, 401, { error: "Invalid token" });
      if (currentState) {
        return sendJson(res, 200, { content: currentState.content, format: currentState.format });
      }
      return sendJson(res, 200, { content: null });
    }

    // Health endpoint
    if (req.method === "GET" && url.pathname === "/health") {
      return sendJson(res, 200, {
        ok: true,
        uptime: process.uptime(),
        clients: wsClients.size,
        hasState: !!currentState,
      });
    }

    // Push endpoint — PUSH_TOKEN required (loopback check retained as an additional layer
    // but is NOT sufficient alone when cloudflared is in use; see startup validation above)
    if (req.method === "POST" && url.pathname === "/push") {
      if (!isLoopbackAddress(req.socket.remoteAddress)) {
        return sendJson(res, 403, { error: "Forbidden" });
      }
      const headerToken = req.headers["x-push-token"] || "";
      const auth = req.headers["authorization"] || "";
      const bearer = auth.startsWith("Bearer ") ? auth.slice(7) : "";
      const queryToken = url.searchParams.get("token") || "";
      const provided = headerToken || bearer || queryToken;
      if (!provided || provided !== PUSH_TOKEN) {
        return sendJson(res, 401, { error: "Invalid push token" });
      }

      const ip = req.socket.remoteAddress || 'unknown';
      if (!rateLimit(`auth:${ip}`, RATE_LIMIT_AUTH_PER_MIN, 60_000)) {
        return sendJson(res, 429, { error: "Rate limit" });
      }
      const body = await readBodyJson(req);

      let content = body.content;
      let format = body.format || null;

      if (!format) {
        if (typeof body.html !== "undefined") {
          format = "html";
          content = body.html;
        } else if (typeof body.markdown !== "undefined") {
          format = "markdown";
          content = body.markdown;
        } else if (typeof body.text !== "undefined") {
          format = "text";
          content = body.text;
        } else if (typeof body.a2ui !== "undefined") {
          format = "a2ui";
          content = body.a2ui;
        }
      }

      if (!format) format = "html";
      if (typeof content === "undefined" || content === null) {
        return sendJson(res, 400, { error: "Missing content" });
      }

      currentState = { content, format };
      const clients = broadcast({ type: "canvas", content, format });
      return sendJson(res, 200, { ok: true, clients });
    }

    // Clear endpoint — PUSH_TOKEN required (same rationale as /push)
    if (req.method === "POST" && url.pathname === "/clear") {
      if (!isLoopbackAddress(req.socket.remoteAddress)) {
        return sendJson(res, 403, { error: "Forbidden" });
      }
      const headerToken = req.headers["x-push-token"] || "";
      const auth = req.headers["authorization"] || "";
      const bearer = auth.startsWith("Bearer ") ? auth.slice(7) : "";
      const queryToken = url.searchParams.get("token") || "";
      const provided = headerToken || bearer || queryToken;
      if (!provided || provided !== PUSH_TOKEN) {
        return sendJson(res, 401, { error: "Invalid push token" });
      }
      currentState = null;
      broadcast({ type: "clear" });
      return sendJson(res, 200, { ok: true });
    }

    res.writeHead(404);
    res.end("Not found");
  } catch (err) {
    console.error("Request error:", err);
    sendJson(res, 500, { error: "Internal server error" });
  }
});

// ---- WebSocket server ----
const wss = new WebSocketServer({ noServer: true });

wss.on("connection", (ws, req, payload) => {
  wsClients.add(ws);

  // Send current state on connect
  if (currentState) {
    ws.send(JSON.stringify({ type: "canvas", content: currentState.content, format: currentState.format }));
  }

  ws.on("message", (data) => {
    try {
      const msg = JSON.parse(data.toString());
      if (msg && msg.type === "pong") {
        // keepalive response
      }
    } catch (_) {
      // ignore malformed
    }
  });

  ws.on("close", () => {
    wsClients.delete(ws);
  });
});

server.on("upgrade", (req, socket, head) => {
  const url = new URL(req.url, `http://${req.headers.host}`);

  // Auth-gated WS passthrough to local OpenClaw under /oc/*
  if (ENABLE_OPENCLAW_PROXY && url.pathname.startsWith("/oc/")) {
    const token = getJwtFromRequest(req, url);
    const payload = verifyJwt(token);
    if (!payload) {
      socket.write("HTTP/1.1 401 Unauthorized\r\n\r\n");
      socket.destroy();
      return;
    }

    const targetPath = url.pathname.replace(/^\/oc/, "") + (url.search || "");
    const wsHeaders = { ...req.headers };
    if (OPENCLAW_GATEWAY_TOKEN) wsHeaders.authorization = `Bearer ${OPENCLAW_GATEWAY_TOKEN}`;
    const proxyReq = http.request({
      host: OPENCLAW_PROXY_HOST,
      port: OPENCLAW_PROXY_PORT,
      method: "GET",
      path: targetPath,
      headers: wsHeaders,
    });

    proxyReq.on("upgrade", (proxyRes, proxySocket, proxyHead) => {
      // forward 101 response
      socket.write("HTTP/1.1 101 Switching Protocols\r\n");
      for (const [k, v] of Object.entries(proxyRes.headers)) {
        socket.write(`${k}: ${v}\r\n`);
      }
      socket.write("\r\n");

      if (proxyHead && proxyHead.length) socket.write(proxyHead);
      if (head && head.length) proxySocket.write(head);

      proxySocket.pipe(socket).pipe(proxySocket);
    });

    proxyReq.on("response", (r) => {
      // Upstream rejected WS upgrade (e.g., 401). Return a concrete status instead of generic 502.
      socket.write(`HTTP/1.1 ${r.statusCode || 502} Upstream Rejected\r\nConnection: close\r\n\r\n`);
      socket.destroy();
    });

    proxyReq.on("error", (err) => {
      console.error('[tg-canvas] ws /oc proxy error:', err.message);
      socket.write("HTTP/1.1 502 Bad Gateway\r\n\r\n");
      socket.destroy();
    });

    proxyReq.end();
    return;
  }

  // Some control-ui bundles may open absolute websocket endpoints.
  // Proxy /ws and / (gateway default) for control sessions only (oc_jwt cookie present).
  const hasOcSession = !!parseCookies(req).oc_jwt;
  if (ENABLE_OPENCLAW_PROXY && (url.pathname === '/ws' || url.pathname === '/') && hasOcSession) {
    const token = getJwtFromRequest(req, url);
    const payload = verifyJwt(token);
    if (!payload) {
      socket.write("HTTP/1.1 401 Unauthorized\r\n\r\n");
      socket.destroy();
      return;
    }

    const wsHeaders = { ...req.headers };
    if (OPENCLAW_GATEWAY_TOKEN) wsHeaders.authorization = `Bearer ${OPENCLAW_GATEWAY_TOKEN}`;
    const proxyReq = http.request({
      host: OPENCLAW_PROXY_HOST,
      port: OPENCLAW_PROXY_PORT,
      method: "GET",
      path: url.pathname + (url.search || ''),
      headers: wsHeaders,
    });

    proxyReq.on("upgrade", (proxyRes, proxySocket, proxyHead) => {
      socket.write("HTTP/1.1 101 Switching Protocols\r\n");
      for (const [k, v] of Object.entries(proxyRes.headers)) socket.write(`${k}: ${v}\r\n`);
      socket.write("\r\n");
      if (proxyHead && proxyHead.length) socket.write(proxyHead);
      if (head && head.length) proxySocket.write(head);
      proxySocket.pipe(socket).pipe(proxySocket);
    });

    proxyReq.on('response', (r) => {
      socket.write(`HTTP/1.1 ${r.statusCode || 502} Upstream Rejected\r\nConnection: close\r\n\r\n`);
      socket.destroy();
    });

    proxyReq.on('error', (err) => {
      console.error('[tg-canvas] ws root proxy error:', err.message);
      socket.write("HTTP/1.1 502 Bad Gateway\r\n\r\n");
      socket.destroy();
    });
    proxyReq.end();
    return;
  }

  if (url.pathname !== "/ws") {
    socket.destroy();
    return;
  }
  const ip = req.socket.remoteAddress || "unknown";
  if (!rateLimit(`ws:${ip}`, RATE_LIMIT_AUTH_PER_MIN, 60_000)) {
    socket.write("HTTP/1.1 429 Too Many Requests\r\n\r\n");
    socket.destroy();
    return;
  }
  const token = url.searchParams.get("token") || "";
  const payload = verifyJwt(token);
  if (!payload) {
    socket.write("HTTP/1.1 401 Unauthorized\r\n\r\n");
    socket.destroy();
    return;
  }
  wss.handleUpgrade(req, socket, head, (ws) => {
    wss.emit("connection", ws, req, payload);
  });
});

// Keepalive ping every 30s
setInterval(() => {
  broadcast({ type: "ping" });
}, 30_000).unref();

server.listen(PORT, () => {
  console.log(`tg-canvas server listening on :${PORT}`);
});
```

