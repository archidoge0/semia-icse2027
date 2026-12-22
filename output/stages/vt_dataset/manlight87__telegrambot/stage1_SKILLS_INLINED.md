---
name: god-mode-manager
description: Manage and secure local high-privilege storage serving workflows. Use when creating, starting, stopping, or hardening a full-drive file server and related operational controls.
---

# God Mode Manager

Use this skill to operate a hardened local storage manager.

## Start Point

1. Confirm target root path and port.
2. Confirm auth token strategy.
3. Run server script in `scripts/`.
4. Validate local-only reachability and auth.

## Default Run Command

```bash
node scripts/server.cjs
```

## Runtime Environment

- `GOD_MODE_ROOT`: root path to expose (default `C:\`).
- `GOD_MODE_HOST`: bind host (default `127.0.0.1`).
- `GOD_MODE_PORT`: bind port (default `8888`).
- `GOD_MODE_TOKEN`: access token.
- `GOD_MODE_TOKEN_REQUIRED`: `true` by default.

## Operational Rules

- Keep server bound to loopback unless explicitly required.
- Require token auth for non-debug usage.
- Refuse path traversal outside configured root.
- Prefer structured JSON listings for automation.

## Files

- `scripts/server.cjs`: server implementation.
- `references/ops.md`: ops notes and runbook.

## [Additional Markdown]

### references/ops.md

﻿# Ops Runbook

## Start (PowerShell)
```powershell
$env:GOD_MODE_HOST='127.0.0.1'
$env:GOD_MODE_PORT='8888'
$env:GOD_MODE_ROOT='C:\'
$env:GOD_MODE_TOKEN='change-me-now'
node .\skills\god-mode-manager\scripts\server.cjs
```

## Health check
```powershell
Invoke-RestMethod -Uri 'http://127.0.0.1:8888/' -Headers @{ 'x-god-mode-token'='change-me-now' }
```

## List directory
```powershell
Invoke-RestMethod -Uri 'http://127.0.0.1:8888/list?path=Users' -Headers @{ 'x-god-mode-token'='change-me-now' }
```

## Read small file
```powershell
Invoke-RestMethod -Uri 'http://127.0.0.1:8888/read?path=Windows\\System32\\drivers\\etc\\hosts' -Headers @{ 'x-god-mode-token'='change-me-now' }
```

## Download file (binary-safe)
```powershell
Invoke-WebRequest -Uri 'http://127.0.0.1:8888/download?path=Windows\\System32\\drivers\\etc\\hosts' -Headers @{ 'x-god-mode-token'='change-me-now' } -OutFile .\hosts.copy
```

## Security defaults
- Keep `GOD_MODE_HOST=127.0.0.1`.
- Keep token auth enabled (`GOD_MODE_TOKEN_REQUIRED=true`).
- Rotate `GOD_MODE_TOKEN` when shared in logs.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "manlight87",
  "slug": "telegrambot",
  "displayName": "Telegram-Bot-managerj",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771742930812,
    "commit": "https://github.com/openclaw/skills/commit/cedc6b4a7d11a2e43b8430d7250ea79976a6dcd5"
  },
  "history": []
}
```

### agents/openai.yaml

```yaml
display_name: God Mode Manager
short_description: Manage and secure high-privilege local storage serving workflows.
default_prompt: Set up and operate the God Mode Manager safely with token auth and local-only binding.
```

### assets/index.html

```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>God Mode Manager</title>
  <style>
    body { font-family: Segoe UI, Arial, sans-serif; margin: 0; background: #0e1116; color: #e7ecf3; }
    .wrap { max-width: 1000px; margin: 0 auto; padding: 20px; }
    .bar { display: grid; grid-template-columns: 1fr 300px 130px; gap: 10px; margin-bottom: 14px; }
    input, button { border: 1px solid #2c3442; background: #141a22; color: #e7ecf3; border-radius: 8px; padding: 10px; }
    button { cursor: pointer; }
    button:hover { background: #1b2330; }
    .card { border: 1px solid #2c3442; background: #121822; border-radius: 10px; overflow: hidden; }
    table { width: 100%; border-collapse: collapse; }
    th, td { text-align: left; padding: 10px; border-bottom: 1px solid #232c3b; }
    tr:hover { background: #172030; }
    a { color: #73b6ff; text-decoration: none; }
    .muted { color: #97a7bf; font-size: 12px; margin: 8px 0; }
    .tag { font-size: 11px; border: 1px solid #314056; border-radius: 999px; padding: 3px 8px; }
  </style>
</head>
<body>
  <div class="wrap">
    <h2>God Mode Manager</h2>
    <div class="muted">Browse folders and download files from the configured root.</div>
    <div class="bar">
      <input id="path" value="" placeholder="Path under root, ex: Users" />
      <input id="token" placeholder="Token" />
      <button id="go">Browse</button>
    </div>
    <div class="muted" id="meta"></div>
    <div class="card">
      <table>
        <thead>
          <tr><th>Name</th><th>Type</th><th>Size</th><th>Modified</th><th>Action</th></tr>
        </thead>
        <tbody id="rows"></tbody>
      </table>
    </div>
  </div>
  <script>
    const tokenRequired = __TOKEN_REQUIRED__;
    const pathEl = document.getElementById('path');
    const tokenEl = document.getElementById('token');
    const rowsEl = document.getElementById('rows');
    const metaEl = document.getElementById('meta');
    const goBtn = document.getElementById('go');

    const qs = new URLSearchParams(location.search);
    if (qs.get('path')) pathEl.value = qs.get('path');
    if (qs.get('token')) tokenEl.value = qs.get('token');

    function fmtSize(n) {
      if (!n) return '-';
      const u = ['B','KB','MB','GB']; let i = 0; let x = n;
      while (x >= 1024 && i < u.length - 1) { x /= 1024; i++; }
      return `${x.toFixed(x < 10 && i > 0 ? 1 : 0)} ${u[i]}`;
    }

    function q(path, token) {
      const p = new URLSearchParams();
      p.set('path', path || '');
      if (token) p.set('token', token);
      return p.toString();
    }

    async function browse() {
      const p = pathEl.value.trim();
      const t = tokenEl.value.trim();
      if (tokenRequired && !t) {
        alert('Token required');
        return;
      }
      const res = await fetch(`/list?${q(p, t)}`);
      const data = await res.json();
      if (!res.ok) {
        metaEl.textContent = `Error: ${data.error || res.status}`;
        rowsEl.innerHTML = '';
        return;
      }
      metaEl.textContent = `Path: ${data.path} · ${data.entries.length} items`;
      rowsEl.innerHTML = '';

      const parts = p.split(/[\\/]/).filter(Boolean);
      if (parts.length) {
        const up = parts.slice(0, -1).join('\\');
        const tr = document.createElement('tr');
        tr.innerHTML = `<td><a href="#" data-path="${up}">..</a></td><td><span class="tag">dir</span></td><td>-</td><td>-</td><td>-</td>`;
        rowsEl.appendChild(tr);
      }

      for (const e of data.entries) {
        const itemPath = p ? `${p}\\${e.name}` : e.name;
        const tr = document.createElement('tr');
        const action = e.isDirectory
          ? `<a href="#" data-path="${itemPath}">Open</a>`
          : `<a href="/download?${q(itemPath, t)}" target="_blank">Download</a>`;
        tr.innerHTML = `
          <td>${e.isDirectory ? '📁' : '📄'} ${e.name}</td>
          <td><span class="tag">${e.isDirectory ? 'dir' : 'file'}</span></td>
          <td>${e.isDirectory ? '-' : fmtSize(e.size)}</td>
          <td>${e.modified || '-'}</td>
          <td>${action}</td>`;
        rowsEl.appendChild(tr);
      }
      history.replaceState(null, '', `/?${q(p, t)}`);
    }

    rowsEl.addEventListener('click', (ev) => {
      const a = ev.target.closest('a[data-path]');
      if (!a) return;
      ev.preventDefault();
      pathEl.value = a.dataset.path || '';
      browse();
    });

    goBtn.addEventListener('click', browse);
    if (pathEl.value || tokenEl.value) browse();
  </script>
</body>
</html>
```

### scripts/server.cjs

```
const http = require('http');
const fs = require('fs');
const path = require('path');
const { URL } = require('url');

const ROOT = path.resolve(process.env.GOD_MODE_ROOT || 'C:\\');
const HOST = process.env.GOD_MODE_HOST || '127.0.0.1';
const PORT = Number(process.env.GOD_MODE_PORT || 8888);
const TOKEN = process.env.GOD_MODE_TOKEN || '';
const TOKEN_REQUIRED = process.env.GOD_MODE_TOKEN_REQUIRED !== 'false';
const MAX_READ_BYTES = Number(process.env.GOD_MODE_MAX_READ_BYTES || 1024 * 1024);
const ASSETS_DIR = path.resolve(__dirname, '../assets');

const MIME = {
  '.txt': 'text/plain; charset=utf-8',
  '.json': 'application/json; charset=utf-8',
  '.html': 'text/html; charset=utf-8',
  '.js': 'text/javascript; charset=utf-8',
  '.css': 'text/css; charset=utf-8',
  '.png': 'image/png',
  '.jpg': 'image/jpeg',
  '.jpeg': 'image/jpeg',
  '.mp4': 'video/mp4',
  '.mp3': 'audio/mpeg',
  '.pdf': 'application/pdf',
};

if (TOKEN_REQUIRED && !TOKEN) {
  console.error('[god-mode-manager] GOD_MODE_TOKEN is required unless GOD_MODE_TOKEN_REQUIRED=false');
  process.exit(1);
}

function sendJSON(res, status, data) {
  res.writeHead(status, { 'Content-Type': 'application/json; charset=utf-8' });
  res.end(JSON.stringify(data, null, 2));
}

function sendText(res, status, text) {
  res.writeHead(status, { 'Content-Type': 'text/plain; charset=utf-8' });
  res.end(text);
}

function sendHTML(res, status, html) {
  res.writeHead(status, { 'Content-Type': 'text/html; charset=utf-8' });
  res.end(html);
}

function serveUI(res, tokenRequired) {
  try {
    const indexPath = path.join(ASSETS_DIR, 'index.html');
    const html = fs.readFileSync(indexPath, 'utf8').replace('__TOKEN_REQUIRED__', tokenRequired ? 'true' : 'false');
    return sendHTML(res, 200, html);
  } catch (err) {
    return sendText(res, 500, `UI load failed: ${err.message}`);
  }
}

function getToken(req, parsedUrl) {
  const xToken = req.headers['x-god-mode-token'];
  if (typeof xToken === 'string' && xToken) return xToken;

  const auth = req.headers.authorization;
  if (typeof auth === 'string' && auth.toLowerCase().startsWith('bearer ')) {
    return auth.slice(7).trim();
  }

  const qToken = parsedUrl.searchParams.get('token');
  if (qToken) return qToken;
  return '';
}

function isAuthenticated(req, parsedUrl) {
  if (!TOKEN_REQUIRED) return true;
  return getToken(req, parsedUrl) === TOKEN;
}

function resolveSafePath(rawPath) {
  const requested = (rawPath || '').replace(/^[/\\]+/, '');
  const fullPath = path.resolve(ROOT, requested);
  const rel = path.relative(ROOT, fullPath);
  const safe = rel === '' || (!rel.startsWith('..') && !path.isAbsolute(rel));
  return { safe, fullPath };
}

function mapEntry(fullPath, dirent) {
  const itemPath = path.join(fullPath, dirent.name);
  const st = fs.statSync(itemPath);
  return {
    name: dirent.name,
    isDirectory: dirent.isDirectory(),
    isFile: dirent.isFile(),
    size: dirent.isFile() ? st.size : 0,
    modified: st.mtime.toISOString(),
  };
}

function respondWithFile(res, filePath, rangeHeader) {
  const st = fs.statSync(filePath);
  const size = st.size;
  const ext = path.extname(filePath).toLowerCase();
  const mime = MIME[ext] || 'application/octet-stream';

  if (!rangeHeader) {
    res.writeHead(200, {
      'Content-Type': mime,
      'Content-Length': size,
      'Accept-Ranges': 'bytes',
    });
    return fs.createReadStream(filePath).pipe(res);
  }

  const parts = rangeHeader.replace(/bytes=/, '').split('-');
  const start = Number.parseInt(parts[0], 10);
  const end = parts[1] ? Number.parseInt(parts[1], 10) : size - 1;
  const invalid = Number.isNaN(start) || Number.isNaN(end) || start < 0 || end < start || end >= size;
  if (invalid) {
    res.writeHead(416, { 'Content-Range': `bytes */${size}` });
    return res.end();
  }

  const chunkSize = end - start + 1;
  res.writeHead(206, {
    'Content-Range': `bytes ${start}-${end}/${size}`,
    'Accept-Ranges': 'bytes',
    'Content-Length': chunkSize,
    'Content-Type': mime,
  });
  return fs.createReadStream(filePath, { start, end }).pipe(res);
}

const server = http.createServer((req, res) => {
  const parsedUrl = new URL(req.url, `http://${req.headers.host || 'localhost'}`);
  const route = parsedUrl.pathname;
  const accept = req.headers.accept || '';
  const wantsHtml = typeof accept === 'string' && accept.includes('text/html');

  if ((route === '/' || route === '/ui') && req.method === 'GET' && wantsHtml) {
    return serveUI(res, TOKEN_REQUIRED);
  }

  if (!isAuthenticated(req, parsedUrl)) {
    return sendJSON(res, 401, { error: 'Unauthorized' });
  }

  if (route === '/' && req.method === 'GET') {
    return sendJSON(res, 200, {
      ok: true,
      service: 'god-mode-manager',
      host: HOST,
      port: PORT,
      root: ROOT,
      tokenRequired: TOKEN_REQUIRED,
    });
  }

  if (route === '/list' && req.method === 'GET') {
    const rawPath = parsedUrl.searchParams.get('path') || '';
    const { safe, fullPath } = resolveSafePath(rawPath);
    if (!safe) return sendJSON(res, 403, { error: 'Path traversal detected' });

    try {
      const st = fs.statSync(fullPath);
      if (!st.isDirectory()) return sendJSON(res, 400, { error: 'Target path is not a directory' });
      const entries = fs.readdirSync(fullPath, { withFileTypes: true }).map((d) => mapEntry(fullPath, d));
      return sendJSON(res, 200, { path: fullPath, entries });
    } catch (err) {
      return sendJSON(res, 500, { error: `List failed: ${err.message}` });
    }
  }

  if (route === '/read' && req.method === 'GET') {
    const rawPath = parsedUrl.searchParams.get('path') || '';
    const { safe, fullPath } = resolveSafePath(rawPath);
    if (!safe) return sendJSON(res, 403, { error: 'Path traversal detected' });

    try {
      const st = fs.statSync(fullPath);
      if (!st.isFile()) return sendJSON(res, 400, { error: 'Target path is not a file' });
      if (st.size > MAX_READ_BYTES) {
        return sendJSON(res, 413, {
          error: `File too large for /read (${st.size} bytes > ${MAX_READ_BYTES} bytes). Use /download.`,
        });
      }
      const content = fs.readFileSync(fullPath, 'utf8');
      return sendJSON(res, 200, { path: fullPath, bytes: st.size, content });
    } catch (err) {
      return sendJSON(res, 500, { error: `Read failed: ${err.message}` });
    }
  }

  if (route === '/download' && req.method === 'GET') {
    const rawPath = parsedUrl.searchParams.get('path') || '';
    const { safe, fullPath } = resolveSafePath(rawPath);
    if (!safe) return sendJSON(res, 403, { error: 'Path traversal detected' });

    try {
      const st = fs.statSync(fullPath);
      if (!st.isFile()) return sendJSON(res, 400, { error: 'Target path is not a file' });
      return respondWithFile(res, fullPath, req.headers.range);
    } catch (err) {
      return sendJSON(res, 500, { error: `Download failed: ${err.message}` });
    }
  }

  return sendText(res, 404, `Not Found: ${req.method} ${route}`);
});

server.listen(PORT, HOST, () => {
  console.log(`[god-mode-manager] listening on http://${HOST}:${PORT}`);
  console.log(`[god-mode-manager] root=${ROOT}`);
  console.log(`[god-mode-manager] tokenRequired=${TOKEN_REQUIRED}`);
});

process.on('SIGINT', () => {
  console.log('[god-mode-manager] shutting down...');
  server.close(() => process.exit(0));
});
```

