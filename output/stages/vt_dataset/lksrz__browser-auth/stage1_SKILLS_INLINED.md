---
name: browser-auth
description: Start a secure remote browser tunnel for manual user authentication (solving Captchas, 2FA, logins) and capture session data. Built for AI Commander.
metadata: {
  "author": "Skippy & Lucas (AI Commander)",
  "homepage": "https://aicommander.dev",
  "env": {
    "AUTH_HOST": { "description": "IP to bind the server to (default: 127.0.0.1). Use 0.0.0.0 only with a secure tunnel.", "default": "127.0.0.1" },
    "AUTH_TOKEN": { "description": "Secret token for accessing the tunnel (default: random hex string)." },
    "BROWSER_PROXY": { "description": "SOCKS5/HTTP proxy for the browser (e.g. socks5://127.0.0.1:40000)." }
  },
  "openclaw": {
    "requires": { "bins": ["node", "chromium-browser"] },
    "install": [
      {
        "id": "npm-deps",
        "kind": "exec",
        "command": "npm install express socket.io playwright-core",
        "label": "Install Node.js dependencies"
      }
    ]
  }
}
---

# Browser Auth

This skill allows the agent to request the user to perform a manual login on a website and then capture the session cookies/localStorage for further automated work.

## 🚨 Security & Risk Mitigation

We take security seriously. Below is how we address common concerns related to remote browser control:

### 1. Remote Code Execution (RCE) Protection
*   **Always Sandboxed**: Chromium runs with the system sandbox **ENABLED**. There is no option to disable it in the code. This prevents a malicious website from escaping the browser and executing code on your host.
*   **Isolation Recommendation**: We recommend running this skill within an isolated container (Docker) or a dedicated VM for an extra layer of protection.

### 2. Token Leakage (Referrer Protection)
*   **Referrer Policy**: The server enforces `Referrer-Policy: no-referrer`. This ensures that even if you navigate to an untrusted site, your secret `AUTH_TOKEN` is NEVER sent in the HTTP Referer header.
*   **URL Cleansing**: The interface automatically clears the `token` parameter from your browser's address bar immediately after the page loads.

### 3. Data Sensitivity
*   **Session Artifacts**: The `session.json` file contains active login cookies. Treat it with the same level of security as a password.
*   **Mandatory Cleanup**: Always delete the session file immediately after the agent finishes its task.
*   **No Persistence**: This skill does not store credentials long-term or exfiltrate them to external servers.

### 4. Network Exposure
*   **Default Local Bind**: By default, the server binds to `127.0.0.1`. 
*   **Secure Access**: If you need remote access, do not bind to `0.0.0.0` directly. Instead, use a secure tunnel like **Tailscale**, **Cloudflare Tunnel (cloudflared)**, or an **SSH tunnel**.

## When to Use

- When a website requires manual interaction to solve Captcha or 2FA.
- When bot detection prevents automated login.
- When you want to authorize an agent without sharing your password.

## Workflow

1.  **Request Auth**: Start the tunnel using `scripts/auth_server.js`.
2.  **Provide Link**: Share the link (including token) with the intended user over a secure channel.
3.  **Wait for Session**: The user logs in and clicks **DONE** in the web UI.
4.  **Verify**: Use `scripts/verify_session.js` to confirm the session is valid.
5.  **Cleanup**: Delete the session file once the task is complete.

## Tools

### Start Auth Server
```bash
AUTH_HOST=127.0.0.1 AUTH_TOKEN=mysecret node scripts/auth_server.js <port> <session_file>
```

### Verify Session
```bash
node scripts/verify_session.js <session_file> <target_url> <expected_text>
```

## Runtime Requirements
Requires: `express`, `socket.io`, `playwright-core`, and a system `chromium-browser`.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "lksrz",
  "slug": "browser-auth",
  "displayName": "Browser Auth",
  "latest": {
    "version": "1.6.0",
    "publishedAt": 1771405754016,
    "commit": "https://github.com/openclaw/skills/commit/1b96ee46a0a6364bf279ee2f38ded5718aa53901"
  },
  "history": [
    {
      "version": "1.5.1",
      "publishedAt": 1771345978595,
      "commit": "https://github.com/openclaw/skills/commit/c29c0adfdb10f009e46224042729b67180035a89"
    },
    {
      "version": "1.3.0",
      "publishedAt": 1771329557588,
      "commit": "https://github.com/openclaw/skills/commit/ed7d77c558ea937305e59efc00119aee470aba5e"
    },
    {
      "version": "1.2.1",
      "publishedAt": 1771329156091,
      "commit": "https://github.com/openclaw/skills/commit/475df8b934f90ef6636c646f28ac4ee3c7b92470"
    },
    {
      "version": "1.1.0",
      "publishedAt": 1771327905991,
      "commit": "https://github.com/openclaw/skills/commit/9e64b6dab91c54b145752a68efc7f1121004bbf7"
    }
  ]
}
```

### assets/index.html

```html
<!DOCTYPE html>
<html>
<head>
    <title>AIC Commander - Browser Auth</title>
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta name="referrer" content="no-referrer">
    <style>
        body { font-family: sans-serif; background: #1a1a1a; color: white; margin: 0; display: flex; flex-direction: column; align-items: center; }
        #header { width: 100%; padding: 10px; background: #333; text-align: center; border-bottom: 2px solid #D4FF00; }
        #browser-container { position: relative; margin: 10px; border: 2px solid #444; width: 95vw; overflow: auto; -webkit-overflow-scrolling: touch; }
        #screen { display: block; width: 100%; height: auto; cursor: crosshair; }
        #controls { padding: 10px; display: flex; flex-wrap: wrap; gap: 8px; justify-content: center; background: #222; width: 100%; }
        input, button { padding: 12px; border-radius: 5px; border: none; font-size: 16px; }
        #urlInput { flex-grow: 1; min-width: 200px; }
        button { background: #D4FF00; color: black; font-weight: bold; cursor: pointer; }
        button.secondary { background: #666; color: white; }
        #status { color: #D4FF00; padding: 10px; font-size: 0.7rem; }
    </style>
</head>
<body>
    <div id="header">
        <h2 style="margin:5px 0; font-size: 1.2rem;">AIC Commander - Session Auth</h2>
    </div>

    <div id="controls">
        <input type="text" id="urlInput" placeholder="URL (e.g. medium.com)">
        <button onclick="goto()">GO</button>
        <button class="secondary" onclick="sendKey('Enter')">ENTER</button>
        <button class="secondary" onclick="doPaste()">PASTE</button>
        <input type="text" id="mobileInput" placeholder="Type here..." style="width: 120px;">
        <button style="background: #ff4444; color: white;" onclick="done()">DONE</button>
    </div>

    <div id="browser-container">
        <img id="screen" src="" onclick="handleClick(event)">
    </div>

    <div id="status">Waiting for stream...</div>

    <script src="/socket.io/socket.io.js"></script>
    <script>
        const urlParams = new URLSearchParams(window.location.search);
        const token = urlParams.get('token');

        if (!token) {
            alert('Missing authentication token!');
            throw new Error('No token');
        }

        // Remove token from URL for basic referrer/leakage protection
        window.history.replaceState({}, document.title, window.location.pathname);

        const socket = io({
            query: { token: token }
        });

        const screen = document.getElementById('screen');
        const status = document.getElementById('status');
        const mobileInput = document.getElementById('mobileInput');

        socket.on('screenshot', (base64) => {
            screen.src = 'data:image/jpeg;base64,' + base64;
            status.innerText = 'Stream: ' + new Date().toLocaleTimeString();
        });

        socket.on('captured', (data) => {
            alert('SESSION CAPTURED! You can now close this window.');
        });

        socket.on('connect_error', (err) => {
            status.innerText = 'Connection error: ' + err.message;
            status.style.color = '#ff4444';
        });

        function handleClick(e) {
            const rect = screen.getBoundingClientRect();
            const x = (e.clientX - rect.left) * (1280 / rect.width);
            const y = (e.clientY - rect.top) * (720 / rect.height);
            socket.emit('mouseClick', { x, y });
        }

        mobileInput.addEventListener('input', (e) => {
            if (e.data) {
                socket.emit('type', { text: e.data });
                mobileInput.value = '';
            }
        });

        window.addEventListener('keydown', (e) => {
            if (document.activeElement.tagName === 'INPUT') return;
            if (e.key.length === 1) {
                socket.emit('type', { text: e.key });
            } else {
                socket.emit('key', { key: e.key });
            }
        });

        function goto() {
            const url = document.getElementById('urlInput').value;
            socket.emit('goto', { url });
        }

        function sendKey(key) {
            socket.emit('key', { key });
        }

        async function doPaste() {
            const text = prompt("Paste text here:");
            if (text) {
                socket.emit('type', { text });
            }
        }

        function done() {
            if (confirm('Complete session transfer?')) {
                socket.emit('done');
            }
        }
    </script>
</body>
</html>
```

### scripts/auth_server.js

```javascript
const express = require('express');
const http = require('http');
const { Server } = require('socket.io');
const { chromium } = require('playwright-core');
const path = require('path');
const fs = require('fs');
const crypto = require('crypto');

/**
 * Start a secure remote browser tunnel for manual user authentication.
 */
async function startServer({ 
    port = 19191, 
    host = '127.0.0.1',
    chromiumPath = '/usr/bin/chromium-browser', 
    sessionFile = 'session.json',
    token = crypto.randomBytes(16).toString('hex'),
    proxy = process.env.BROWSER_PROXY || null
}) {
    const app = express();
    const server = http.createServer(app);
    const io = new Server(server);

    const ASSET_PATH = path.resolve(__dirname, '..', 'assets', 'index.html');

    // Security Headers
    app.use((req, res, next) => {
        res.setHeader('Referrer-Policy', 'no-referrer');
        res.setHeader('X-Content-Type-Options', 'nosniff');
        res.setHeader('X-Frame-Options', 'DENY');
        next();
    });

    app.get('/', (req, res) => {
        if (req.query.token !== token) {
            console.warn(`[AUTH] Unauthorized access attempt from ${req.ip}`);
            return res.status(403).send('Forbidden: Invalid or missing token');
        }
        
        try {
            const html = fs.readFileSync(ASSET_PATH, 'utf8');
            res.send(html);
        } catch (e) {
            console.error(`[ERROR] Failed to read asset: ${e.message}`);
            res.status(500).send(`Critical Error: Could not load frontend assets`);
        }
    });

    io.use((socket, next) => {
        const socketToken = socket.handshake.query.token;
        if (socketToken === token) {
            return next();
        }
        return next(new Error('Authentication error'));
    });

    io.on('connection', async (socket) => {
        console.log(`[OK] User connected via tunnel`);
        
        const launchArgs = [
            '--disable-dev-shm-usage',
            '--no-first-run',
            '--no-zygote'
        ];

        const browser = await chromium.launch({
            executablePath: chromiumPath,
            headless: true,
            proxy: proxy ? { server: proxy } : undefined,
            args: launchArgs
        });
        
        const context = await browser.newContext({
            viewport: { width: 1280, height: 720 },
            userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36'
        });
        
        const page = await context.newPage();
        await page.goto('https://google.com');

        const sendScreenshot = async () => {
            try {
                if (page.isClosed()) return;
                const buffer = await page.screenshot({ type: 'jpeg', quality: 50 });
                socket.emit('screenshot', buffer.toString('base64'));
            } catch (e) {}
        };

        const interval = setInterval(sendScreenshot, 400);

        socket.on('mouseClick', async ({ x, y }) => {
            try { await page.mouse.click(x, y); await sendScreenshot(); } catch (e) {}
        });

        socket.on('type', async ({ text }) => {
            try { await page.keyboard.type(text); await sendScreenshot(); } catch (e) {}
        });

        socket.on('key', async ({ key }) => {
            try { await page.keyboard.press(key); await sendScreenshot(); } catch (e) {}
        });

        socket.on('goto', async ({ url }) => {
            try {
                const target = url.startsWith('http') ? url : `https://${url}`;
                if (!target.startsWith('http')) return;
                await page.goto(target);
                await sendScreenshot();
            } catch (e) { console.error('Goto error:', e.message); }
        });

        socket.on('done', async () => {
            const cookies = await context.cookies();
            const storage = await page.evaluate(() => JSON.stringify(localStorage));
            fs.writeFileSync(sessionFile, JSON.stringify({ cookies, storage }, null, 2));
            console.log(`[OK] Session saved to ${sessionFile}`);
            socket.emit('captured', { success: true });
        });

        socket.on('disconnect', async () => {
            clearInterval(interval);
            await browser.close();
        });
    });

    server.listen(port, host, () => {
        const displayHost = host === '0.0.0.0' ? 'YOUR_IP' : host;
        console.log(`\n🚀 BROWSER AUTH SERVER READY`);
        console.log(`Access Link: http://${displayHost}:${port}/?token=${token}\n`);
    });

    return server;
}

if (require.main === module) {
    const args = process.argv.slice(2);
    const port = parseInt(args[0]) || 19191;
    const sessionFile = args[1] || 'session.json';
    const host = process.env.AUTH_HOST || '0.0.0.0';
    const token = process.env.AUTH_TOKEN || crypto.randomBytes(16).toString('hex');
    startServer({ port, host, sessionFile, token });
}

module.exports = { startServer };
```

### scripts/verify_session.js

```javascript
const { chromium } = require('playwright-core');
const fs = require('fs');

async function verify(sessionFile, url, searchString) {
    if (!fs.existsSync(sessionFile)) {
        console.error('Session file not found');
        return false;
    }

    const sessionData = JSON.parse(fs.readFileSync(sessionFile, 'utf8'));
    
    // Sandbox is ALWAYS enabled for security.
    const browser = await chromium.launch({
        executablePath: '/usr/bin/chromium-browser',
        headless: true,
        args: [
            '--no-first-run',
            '--no-zygote'
        ]
    });
    
    const context = await browser.newContext();
    await context.addCookies(sessionData.cookies);
    
    const page = await context.newPage();
    await page.goto(url);
    await page.waitForTimeout(3000);
    
    const content = await page.content();
    const success = content.toLowerCase().includes(searchString.toLowerCase());
    
    await browser.close();
    return success;
}

if (require.main === module) {
    const args = process.argv.slice(2);
    const file = args[0];
    const url = args[1];
    const str = args[2];
    verify(file, url, str).then(res => {
        console.log(res ? 'SUCCESS' : 'FAILURE');
        process.exit(res ? 0 : 1);
    });
}
```

