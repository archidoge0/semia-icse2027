---
name: aic-dashboard
description: AI Commander Management Dashboard. A lightweight companion web UI for monitoring inbound emails received via the email-webhook skill and browser session status created by the browser-auth skill.
metadata: {"openclaw": {"requires": {"bins": ["node"], "env": ["DASHBOARD_TOKEN"]}, "primaryEnv": "DASHBOARD_TOKEN", "install": [{"id": "npm-deps", "kind": "node", "package": "express@4.21.2", "label": "Install Dashboard dependencies"}]}}
---

# AI Commander Dashboard

A companion dashboard for AI Commander agents. Displays inbound emails collected by the [`email-webhook`](https://clawhub.ai/lksrz/email-webhook) skill and shows the status of browser sessions created by the [`browser-auth`](https://clawhub.ai/lksrz/browser-auth) skill.

This skill is a **read-only viewer** — it does not capture credentials, control browsers, or send messages. It simply reads local data files and serves them via a token-protected web UI.

## Companion Skills

| Skill | What it does |
|---|---|
| [`email-webhook`](https://clawhub.ai/lksrz/email-webhook) | Receives inbound emails and writes them to `inbox.jsonl` |
| [`browser-auth`](https://clawhub.ai/lksrz/browser-auth) | Runs a remote browser tunnel and writes session data to `session.json` |

This dashboard reads both files and displays them in one place.

## What This Skill Does

- Reads `inbox.jsonl` and displays the last 50 inbound emails
- Reads `session.json` and shows whether an active browser session exists
- Serves a token-gated web UI on a configurable local port
- Refreshes automatically every 5 seconds

## Environment Variables

| Variable | Required | Default | Description |
|---|---|---|---|
| `DASHBOARD_TOKEN` | **Yes** | — | Secret token for accessing the dashboard. |
| `PORT` | No | `19195` | Port for the web dashboard. |
| `DASHBOARD_HOST` | No | `127.0.0.1` | IP to bind the dashboard to. |
| `INBOX_PATH` | No | `./data/inbox.jsonl` | Path to inbound email data (from `email-webhook`). |
| `SESSION_PATH` | No | `./data/session.json` | Path to session file (from `browser-auth`). |

## Setup

1. **Install dependencies**:
   ```bash
   npm install express@4.21.2
   ```
2. **Start** (zero config needed):
   ```bash
   node scripts/server.js
   ```
3. **Read the printed URL** — it includes the auto-generated token:
   ```
   🏠 AI COMMANDER DASHBOARD READY
   Access URL: http://YOUR_IP:19195/?token=a3f9c2...
   ```

That's it. No configuration required.

## Optional Environment Variables

Override defaults only if needed:

| Variable | Default | Description |
|---|---|---|
| `DASHBOARD_TOKEN` | *(random)* | Custom token instead of auto-generated |
| `PORT` | `19195` | Server port |
| `DASHBOARD_HOST` | `0.0.0.0` | Bind address |
| `INBOX_PATH` | `./data/inbox.jsonl` | Path to email data (from `email-webhook`) |
| `SESSION_PATH` | `./data/session.json` | Path to session file (from `browser-auth`) |

## Security

- A fresh random token is generated on every start if `DASHBOARD_TOKEN` is not set
- All requests require the token (`?token=`, `X-Dashboard-Token` header, or `Authorization: Bearer`)
- The UI stores the token in `localStorage` and removes it from the URL after load

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "lksrz",
  "slug": "aic-dashboard",
  "displayName": "AI Commander Dashboard",
  "latest": {
    "version": "1.8.0",
    "publishedAt": 1771405198802,
    "commit": "https://github.com/openclaw/skills/commit/d4bc89682bdb9720fe1b63c96e62856c1bda6950"
  },
  "history": [
    {
      "version": "1.6.0",
      "publishedAt": 1771403521646,
      "commit": "https://github.com/openclaw/skills/commit/c451e89050c138e2a3164b16275f6c4807f18115"
    }
  ]
}
```

### assets/index.html

```html
<!DOCTYPE html>
<html lang="en" data-theme="dark">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>AI Commander Dashboard</title>
    <link href="https://cdn.jsdelivr.net/npm/daisyui@4.12.10/dist/full.min.css" rel="stylesheet" type="text/css" />
    <script src="https://cdn.tailwindcss.com"></script>
    <style>
        .neon-border { border: 1px solid #D4FF00; box-shadow: 0 0 10px rgba(212, 255, 0, 0.2); }
        .neon-text { color: #D4FF00; }
    </style>
</head>
<body class="bg-base-300 min-h-screen">

    <div class="navbar bg-base-100 border-b border-neutral px-10">
        <div class="flex-1">
            <a class="btn btn-ghost text-xl neon-text font-bold uppercase tracking-tighter">AI COMMANDER <span class="text-white opacity-50 text-xs">v1.0</span></a>
        </div>
        <div class="flex-none gap-4">
            <div class="badge badge-success gap-2 p-3 font-bold">
                <div class="w-2 h-2 rounded-full bg-white animate-pulse"></div>
                AGENT ACTIVE
            </div>
        </div>
    </div>

    <main class="container mx-auto p-6 lg:p-10 grid grid-cols-1 lg:grid-cols-3 gap-8">

        <!-- SIDEBAR / STATUS -->
        <div class="flex flex-col gap-6">
            <div class="card bg-base-100 shadow-xl neon-border overflow-hidden">
                <div class="card-body p-6">
                    <h2 class="card-title text-sm opacity-50 uppercase tracking-widest">Browser Session</h2>
                    <div id="sessionStatus" class="text-lg font-bold">Checking...</div>
                    <p class="text-xs opacity-50 mt-1">Session created by the <code>browser-auth</code> skill.</p>
                </div>
            </div>
        </div>

        <!-- MAIN FEED / EMAILS -->
        <div class="lg:col-span-2">
            <div class="card bg-base-100 shadow-xl border border-neutral min-h-[600px]">
                <div class="card-body p-6">
                    <h2 class="card-title border-b border-neutral pb-4 mb-4 text-xl">
                        Inbound Emails <span class="badge badge-neutral ml-2">via email-webhook</span>
                    </h2>
                    <div id="emailList" class="space-y-4">
                        <div class="flex flex-col items-center justify-center p-20 opacity-20 text-center">
                             <span class="loading loading-ring loading-lg mb-4"></span>
                             Waiting for incoming data...
                        </div>
                    </div>
                </div>
            </div>
        </div>

    </main>

    <script>
        // Escape HTML to prevent XSS from email content
        function esc(str) {
            return String(str ?? '')
                .replace(/&/g, '&amp;')
                .replace(/</g, '&lt;')
                .replace(/>/g, '&gt;')
                .replace(/"/g, '&quot;')
                .replace(/'/g, '&#39;');
        }

        const urlToken = new URLSearchParams(window.location.search).get('token');
        if (urlToken) {
            localStorage.setItem('dashboard-token', urlToken);
            window.history.replaceState({}, document.title, window.location.origin + window.location.pathname);
        }

        const token = localStorage.getItem('dashboard-token');

        async function refresh() {
            if (!token) {
                document.getElementById('emailList').innerHTML = '<div class="alert alert-error">Missing Token. Access via URL: /?token=xxx</div>';
                return;
            }
            try {
                const eRes = await fetch('/api/emails', { headers: { 'X-Dashboard-Token': token } });
                if (eRes.status === 403) {
                    document.getElementById('emailList').innerHTML = '<div class="alert alert-error">Forbidden: Invalid Token.</div>';
                    return;
                }
                const emails = await eRes.json();
                const list = document.getElementById('emailList');

                if (emails.length > 0) {
                    list.innerHTML = emails.map(email => `
                        <div class="collapse collapse-arrow bg-base-200 border border-neutral/50">
                            <input type="radio" name="email-accordion" />
                            <div class="collapse-title flex justify-between items-center pr-10">
                                <div class="flex flex-col">
                                    <span class="font-bold text-sm text-lime-400">${esc(email.from)}</span>
                                    <span class="text-xs opacity-50 truncate max-w-xs">${esc(email.subject || '(no subject)')}</span>
                                </div>
                                <span class="text-[10px] opacity-40">${esc(new Date(email.receivedAt).toLocaleTimeString())}</span>
                            </div>
                            <div class="collapse-content text-sm bg-base-300/30 p-4">
                                <div class="whitespace-pre-wrap font-mono text-xs opacity-80">${esc(email.text || 'No text body')}</div>
                            </div>
                        </div>
                    `).join('');
                } else {
                    list.innerHTML = '<div class="flex flex-col items-center justify-center p-20 opacity-20 text-center"><span class="loading loading-ring loading-lg mb-4"></span>No emails yet...</div>';
                }

                const sRes = await fetch('/api/session', { headers: { 'X-Dashboard-Token': token } });
                const session = await sRes.json();
                const sStatus = document.getElementById('sessionStatus');
                if (session.active) {
                    sStatus.innerHTML = `<span class="text-success flex items-center gap-2">● Session Active</span><div class="text-[10px] opacity-40 font-normal mt-1">Updated: ${esc(new Date(session.updatedAt).toLocaleString())}</div>`;
                } else {
                    sStatus.innerHTML = `<span class="text-error">● No Session</span>`;
                }
            } catch (e) {
                console.error('Refresh failed:', e);
            }
        }

        refresh();
        setInterval(refresh, 5000);
    </script>
</body>
</html>
```

### scripts/server.js

```javascript
const express = require('express');
const path = require('path');
const fs = require('fs');
const crypto = require('crypto');

function startDashboard({ 
    port = 19195, 
    host = '0.0.0.0', 
    token = crypto.randomBytes(12).toString('hex'),
    inboxPath = process.env.INBOX_PATH || path.resolve(__dirname, '../data/inbox.jsonl'),
    sessionPath = process.env.SESSION_PATH || path.resolve(__dirname, '../data/session.json')
}) {

    const app = express();

    // Auth middleware
    app.use((req, res, next) => {
        const authHeader = req.headers['authorization'];
        const bearerToken = authHeader && authHeader.startsWith('Bearer ') ? authHeader.split(' ')[1] : null;
        const queryToken = req.query.token || req.headers['x-dashboard-token'] || bearerToken;

        if (queryToken !== token) {
            return res.status(403).send('Forbidden: Invalid dashboard token.');
        }
        next();
    });

    app.get('/', (req, res) => {
        const html = fs.readFileSync(path.resolve(__dirname, '../assets/index.html'), 'utf8');
        res.setHeader('Content-Type', 'text/html');
        res.send(html);
    });

    // API: Get Emails
    app.get('/api/emails', (req, res) => {
        try {
            if (!fs.existsSync(inboxPath)) return res.json([]);
            const content = fs.readFileSync(inboxPath, 'utf8');
            const emails = content.trim().split('\n').filter(Boolean).map(line => JSON.parse(line));
            res.json(emails.reverse().slice(0, 50));
        } catch (e) {
            res.status(500).json({ error: e.message });
        }
    });

    // API: Get Session Status
    app.get('/api/session', (req, res) => {
        try {
            if (!fs.existsSync(sessionPath)) return res.json({ active: false });
            const stats = fs.statSync(sessionPath);
            res.json({ active: true, updatedAt: stats.mtime });
        } catch (e) {
            res.json({ active: false });
        }
    });

    app.listen(port, host, () => {
        const displayHost = host === '0.0.0.0' ? 'YOUR_IP' : host;
        console.log(`\n🏠 AI COMMANDER DASHBOARD READY`);
        console.log(`Access URL: http://${displayHost}:${port}/?token=${token}\n`);
    });
}

if (require.main === module) {
    const port = parseInt(process.env.PORT) || 19195;
    const host = process.env.DASHBOARD_HOST || '0.0.0.0';
    const token = process.env.DASHBOARD_TOKEN || crypto.randomBytes(12).toString('hex');
    startDashboard({ port, host, token });
}

module.exports = { startDashboard };
```

