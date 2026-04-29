---
name: clawprompt
description: >-
  Launch a smart teleprompter with mobile remote control for video recording.
  Use when the user wants to read scripts while recording video, use a teleprompter,
  or needs a prompter with phone remote control.
  Triggers on phrases like "open teleprompter", "start prompter", "提词器", "打开提词器",
  "录视频提词", "teleprompter", "提词", "I need a prompter", "read script while recording",
  "手机遥控提词", "ClawPrompt", "念稿子", "录视频看词", "对镜头念词".
  Features: dual-screen sync (computer + phone show same text), QR code phone pairing,
  mobile remote control (another person controls page turns), text upload from either device,
  fullscreen black-background white-text display, auto sentence segmentation,
  adjustable font size, countdown before start.
  Works with ClawCut — import AI-generated 9-scene scripts directly.
  提词器, 智能提词器, teleprompter, 手机遥控, 视频录制辅助工具, prompter, autocue,
  录制提词, 双屏同步, 远程翻页.
tags:
  - teleprompter
  - video
  - recording
  - remote-control
  - productivity
---

# ClawPrompt 🦞📝 — Smart Teleprompter with Mobile Remote

## What It Does
A browser-based teleprompter that runs on your Mac. A second person can use their phone as a remote control to turn pages while the speaker focuses on the camera.

## Quick Start

```bash
cd {SKILL_DIR}/scripts
npm install --silent
node server.js
```

Then open `http://localhost:7870` on the computer.

## How It Works
1. **Computer**: Open the teleprompter page → paste or type your script → click "开始提词"
2. **Phone**: Scan the QR code shown on the computer → phone becomes a remote controller
3. **Recording**: Speaker looks at camera, peripheral vision reads text at top of screen. Another person holds the phone and taps "下一句" to advance.

## Controls
- **Computer keyboard**: Space/↓ = next, ↑ = prev, +/- = font size, ESC = exit
- **Phone**: Tap "下一句" / "上一句" buttons
- **Text upload**: From either computer or phone

## Integration with ClawCut
If using ClawCut to generate video scripts, the 9-scene script can be pasted directly into ClawPrompt.

## Requirements
- Node.js (for WebSocket server)
- Computer and phone on the same WiFi network
- Port 7870 (configurable via PORT env var)

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "jiafar",
  "slug": "clawprompt",
  "displayName": "Clawprompt",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771402811286,
    "commit": "https://github.com/openclaw/skills/commit/921be559ec5513560f5f71b79b4d012319c807bb"
  },
  "history": []
}
```

### scripts/index.html

```html
<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>ClawPrompt 🦞📝 智能提词器</title>
<style>
*{margin:0;padding:0;box-sizing:border-box}
body{font-family:-apple-system,BlinkMacSystemFont,'PingFang SC','Hiragino Sans GB',sans-serif;background:#000;color:#eee;min-height:100vh;overflow:hidden}

/* === Setup Screen === */
.setup{display:flex;flex-direction:column;align-items:center;justify-content:center;min-height:100vh;gap:24px;padding:20px}
.setup.hidden{display:none}
.setup h1{font-size:28px;font-weight:300;letter-spacing:2px}
.setup h1 span{color:#4ecdc4}
.setup textarea{width:min(600px,90vw);height:180px;background:#111;border:1px solid #333;border-radius:12px;padding:16px;font-size:16px;color:#eee;resize:vertical;line-height:1.8}
.setup textarea:focus{outline:none;border-color:#4ecdc4}
.setup textarea::placeholder{color:#555}
.btn{padding:12px 40px;border:none;border-radius:8px;font-size:18px;cursor:pointer;transition:all .2s}
.btn-start{background:#4ecdc4;color:#000;font-weight:600}
.btn-start:hover{background:#45b7aa;transform:scale(1.03)}
.btn-start:disabled{opacity:.4;cursor:default;transform:none}
.qr-area{display:flex;flex-direction:column;align-items:center;gap:12px;margin-top:8px}
.qr-area canvas{border-radius:8px}
.qr-label{color:#666;font-size:13px}
.qr-url{color:#4ecdc4;font-size:12px;word-break:break-all}
.status-bar{color:#555;font-size:12px}
.status-bar .dot{display:inline-block;width:8px;height:8px;border-radius:50%;vertical-align:middle;margin-right:4px}
.dot.on{background:#4ecdc4}.dot.off{background:#555}
.hint{color:#444;font-size:13px;text-align:center;line-height:1.8}

/* === Teleprompter Fullscreen === */
.teleprompter{display:none;position:fixed;inset:0;background:#000;z-index:9999;flex-direction:column;align-items:center;cursor:default;user-select:none}
.teleprompter.active{display:flex}
.tp-text{margin-top:5vh;width:45%;text-align:center}
.tp-text .line{display:block;line-height:1.5;transition:color .2s}
.tp-text .line.current{color:#fff}
.tp-text .line.next{color:#555}
.tp-bottom{position:fixed;bottom:0;left:0;right:0;display:flex;flex-direction:column;align-items:center;gap:8px;padding-bottom:20px}
.tp-qr{opacity:.3;transition:opacity .2s}
.tp-qr:hover{opacity:.8}
.tp-progress{color:#333;font-size:13px}
.tp-hint{color:#222;font-size:11px}

/* === Countdown === */
.countdown{display:none;position:fixed;inset:0;background:#000;z-index:10000;justify-content:center;align-items:center;font-size:120px;color:#4ecdc4;font-weight:200}
.countdown.active{display:flex}
</style>
</head>
<body>

<div class="setup" id="setup">
  <h1>🎬 <span>ClawPrompt</span></h1>
  <textarea id="input" placeholder="在此粘贴你的文案...&#10;支持中英文，自动按标点分句&#10;&#10;手机端也可以上传文案"></textarea>
  <div style="display:flex;gap:12px;align-items:center;flex-wrap:wrap;justify-content:center">
    <button class="btn btn-start" id="startBtn" disabled>开始提词</button>
    <span class="status-bar" id="statusBar"><span class="dot off"></span>等待手机连接</span>
  </div>
  <div class="qr-area" id="qrArea">
    <img id="qrImg" style="width:160px;height:160px;border-radius:8px;background:#fff">
    <div class="qr-label">📱 手机扫码 → 变身遥控器</div>
    <div class="qr-url" id="qrUrl"></div>
  </div>
  <div class="hint">
    全屏快捷键：空格/↓ 下一句 · ↑ 上一句 · +/- 调字号 · ESC 退出
  </div>
</div>

<div class="teleprompter" id="tp">
  <div class="tp-text" id="tpText"></div>
  <div class="tp-bottom">
    <img class="tp-qr" id="tpQr" style="width:100px;height:100px;border-radius:6px" title="手机扫码遥控">
    <div class="tp-progress" id="tpProgress"></div>
    <div class="tp-hint">空格/↓ 下一句 · ↑ 上一句 · +/- 字号 · ESC 退出</div>
  </div>
</div>

<div class="countdown" id="countdown"></div>

<!-- No external QR lib needed -->

<script>
const $ = s => document.getElementById(s);
const input = $('input'), startBtn = $('startBtn');
const tp = $('tp'), tpText = $('tpText'), tpProgress = $('tpProgress');
const cdEl = $('countdown'), statusBar = $('statusBar');

let sentences = [], idx = 0, fontSize = 44;
let ws, remoteCount = 0;

// Load saved text
const saved = localStorage.getItem('tp_text');
if (saved) { input.value = saved; parseSentences(); }

input.addEventListener('input', () => {
  localStorage.setItem('tp_text', input.value);
  parseSentences();
  syncText();
});

function parseSentences() {
  const raw = input.value.trim();
  if (!raw) { sentences = []; startBtn.disabled = true; return; }
  sentences = raw.split(/(?<=[。？！，,.!?；;、\n])/g).map(s => s.trim()).filter(s => s.length > 0);
  startBtn.disabled = sentences.length === 0;
}

function esc(s) { return s.replace(/</g,'&lt;').replace(/>/g,'&gt;'); }

// === QR Code (server-generated) ===
function renderQR() {
  fetch('/qr-url').then(r => r.json()).then(data => {
    const url = data.url;
    $('qrUrl').textContent = url;
    $('qrImg').src = `/qr.png?url=${encodeURIComponent(url)}&size=160`;
    $('tpQr').src = `/qr.png?url=${encodeURIComponent(url)}&size=100`;
  }).catch(() => {
    // Fallback: use current host
    const url = `${location.protocol}//${location.host}/remote`;
    $('qrUrl').textContent = url;
    $('qrImg').src = `https://api.qrserver.com/v1/create-qr-code/?size=160x160&data=${encodeURIComponent(url)}`;
    $('tpQr').src = `https://api.qrserver.com/v1/create-qr-code/?size=100x100&data=${encodeURIComponent(url)}`;
  });
}

// === WebSocket ===
function wsConnect() {
  const proto = location.protocol === 'https:' ? 'wss' : 'ws';
  ws = new WebSocket(`${proto}://${location.host}`);
  ws.onopen = () => syncState();
  ws.onclose = () => setTimeout(wsConnect, 2000);
  ws.onmessage = (e) => {
    try {
      const msg = JSON.parse(e.data);
      if (msg.type === 'cmd') {
        if (msg.action === 'next') doNext();
        else if (msg.action === 'prev') doPrev();
      } else if (msg.type === 'text') {
        // Remote uploaded text
        input.value = msg.text;
        localStorage.setItem('tp_text', msg.text);
        parseSentences();
        idx = 0;
        if (tp.classList.contains('active')) renderTp();
      } else if (msg.type === 'remoteCount') {
        remoteCount = msg.count;
        updateStatus();
      }
    } catch {}
  };
}

function updateStatus() {
  if (remoteCount > 0) {
    statusBar.innerHTML = `<span class="dot on"></span>${remoteCount} 台手机已连接`;
  } else {
    statusBar.innerHTML = `<span class="dot off"></span>等待手机连接`;
  }
}

function syncState() {
  if (!ws || ws.readyState !== 1) return;
  ws.send(JSON.stringify({
    type: 'sync', idx, total: sentences.length,
    current: sentences[idx] || '', next: sentences[idx + 1] || ''
  }));
}

function syncText() {
  if (!ws || ws.readyState !== 1) return;
  ws.send(JSON.stringify({ type: 'fulltext', text: input.value }));
}

// === Teleprompter ===
startBtn.addEventListener('click', startTeleprompter);

function startTeleprompter() {
  idx = 0;
  document.documentElement.requestFullscreen?.() || document.documentElement.webkitRequestFullscreen?.();
  cdEl.classList.add('active');
  let c = 3;
  cdEl.textContent = c;
  const ci = setInterval(() => {
    c--;
    if (c > 0) { cdEl.textContent = c; }
    else { clearInterval(ci); cdEl.classList.remove('active'); showTp(); }
  }, 800);
}

function showTp() {
  tp.classList.add('active');
  $('setup').classList.add('hidden');
  renderTp();
}

function renderTp() {
  const cur = sentences[idx] || '';
  const nxt = sentences[idx + 1] || '';
  tpText.innerHTML = `<span class="line current">${esc(cur)}</span>${nxt ? '<br><span class="line next">' + esc(nxt) + '</span>' : ''}`;
  tpText.style.fontSize = fontSize + 'px';
  tpProgress.textContent = sentences.length ? `${idx + 1} / ${sentences.length}` : '';
  syncState();
}

function doNext() { if (idx < sentences.length - 1) { idx++; renderTp(); } }
function doPrev() { if (idx > 0) { idx--; renderTp(); } }
function exitTp() {
  tp.classList.remove('active');
  $('setup').classList.remove('hidden');
  (document.exitFullscreen || document.webkitExitFullscreen)?.call(document);
}

// Keyboard
document.addEventListener('keydown', e => {
  if (!tp.classList.contains('active')) return;
  if (e.code === 'Space' || e.code === 'ArrowDown') { e.preventDefault(); doNext(); }
  else if (e.code === 'ArrowUp') { e.preventDefault(); doPrev(); }
  else if (e.code === 'Escape') { e.preventDefault(); exitTp(); }
  else if (e.key === '=' || e.key === '+') { fontSize = Math.min(80, fontSize + 4); renderTp(); }
  else if (e.key === '-') { fontSize = Math.max(20, fontSize - 4); renderTp(); }
});

// Init
if (location.protocol !== 'file:') {
  wsConnect();
  renderQR();
}
</script>
</body>
</html>
```

### scripts/package.json

```json
{
  "name": "clawprompt",
  "version": "1.0.0",
  "description": "",
  "main": "server.js",
  "scripts": {
    "test": "echo \"Error: no test specified\" && exit 1",
    "start": "node server.js"
  },
  "keywords": [],
  "author": "",
  "license": "ISC",
  "dependencies": {
    "qrcode": "^1.5.4",
    "ws": "^8.19.0"
  }
}
```

### scripts/remote.html

```html
<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, user-scalable=no">
<title>📱 ClawPrompt 遥控</title>
<style>
*{margin:0;padding:0;box-sizing:border-box;-webkit-tap-highlight-color:transparent}
body{font-family:-apple-system,'PingFang SC',sans-serif;background:#000;color:#eee;height:100vh;height:100dvh;display:flex;flex-direction:column;overflow:hidden}

.header{padding:10px 16px;display:flex;justify-content:space-between;align-items:center;flex-shrink:0}
.header .title{font-size:14px;color:#666}
.header .status{font-size:12px}
.dot{display:inline-block;width:7px;height:7px;border-radius:50%;vertical-align:middle;margin-right:4px}
.dot.on{background:#4ecdc4}.dot.off{background:#e74c3c}

/* Text display - same as computer */
.text-area{flex:1;display:flex;flex-direction:column;justify-content:center;align-items:center;padding:0 20px;min-height:0}
.text-area .cur{font-size:24px;color:#fff;text-align:center;line-height:1.5;word-break:break-word}
.text-area .nxt{font-size:16px;color:#555;text-align:center;margin-top:12px;line-height:1.4;word-break:break-word}
.progress{text-align:center;color:#333;font-size:12px;padding:6px;flex-shrink:0}

/* Control buttons */
.controls{flex-shrink:0;display:flex;gap:10px;padding:10px 16px 20px;padding-bottom:max(20px,env(safe-area-inset-bottom))}
.btn{border:none;border-radius:14px;font-size:20px;font-weight:600;cursor:pointer;-webkit-user-select:none;user-select:none;transition:transform .08s}
.btn:active{transform:scale(.95)}
.btn-next{flex:3;height:70px;background:#4ecdc4;color:#000;font-size:24px;letter-spacing:2px}
.btn-next:active{background:#3db8ab}
.btn-prev{flex:1;height:70px;background:#1a1a2e;color:#666;border:1px solid #333}
.btn-prev:active{background:#252545;color:#aaa}

/* Upload bar */
.upload-bar{flex-shrink:0;padding:8px 16px;display:flex;gap:8px}
.upload-bar textarea{flex:1;background:#111;border:1px solid #333;border-radius:8px;padding:8px;font-size:14px;color:#eee;resize:none;height:36px;line-height:20px}
.upload-bar textarea:focus{outline:none;border-color:#4ecdc4}
.upload-bar .btn-upload{padding:6px 16px;background:#333;color:#4ecdc4;border:1px solid #4ecdc4;border-radius:8px;font-size:14px;font-weight:600;cursor:pointer;white-space:nowrap}
.upload-bar .btn-upload:active{background:#4ecdc4;color:#000}

/* Tab switch */
.tabs{display:flex;padding:8px 16px 0;gap:8px;flex-shrink:0}
.tab{flex:1;text-align:center;padding:8px;border-radius:8px 8px 0 0;font-size:14px;cursor:pointer;color:#555;background:#111}
.tab.active{color:#4ecdc4;background:#1a1a2e;border-bottom:2px solid #4ecdc4}
.panel{display:none}.panel.active{display:flex;flex-direction:column;flex:1;min-height:0}
</style>
</head>
<body>

<div class="header">
  <span class="title">🦞 ClawPrompt 遥控</span>
  <span class="status" id="status"><span class="dot off"></span>连接中</span>
</div>

<div class="tabs">
  <div class="tab active" data-panel="control" onclick="switchTab('control')">🎮 遥控</div>
  <div class="tab" data-panel="upload" onclick="switchTab('upload')">📝 上传文案</div>
</div>

<!-- Control Panel -->
<div class="panel active" id="panel-control">
  <div class="text-area">
    <div class="cur" id="cur">等待文案...</div>
    <div class="nxt" id="nxt"></div>
  </div>
  <div class="progress" id="prog"></div>
  <div class="controls">
    <button class="btn btn-prev" id="prevBtn">▲</button>
    <button class="btn btn-next" id="nextBtn">下一句 ▼</button>
  </div>
</div>

<!-- Upload Panel -->
<div class="panel" id="panel-upload">
  <div style="flex:1;padding:12px 16px;display:flex;flex-direction:column;gap:12px">
    <textarea id="uploadText" style="flex:1;background:#111;border:1px solid #333;border-radius:12px;padding:12px;font-size:15px;color:#eee;resize:none;line-height:1.8" placeholder="在此粘贴文案，点击上传后电脑端同步显示"></textarea>
    <button class="btn btn-next" style="height:50px;font-size:18px" onclick="uploadText()">上传到提词器</button>
  </div>
</div>

<script>
const curEl = document.getElementById('cur');
const nxtEl = document.getElementById('nxt');
const progEl = document.getElementById('prog');
const statusEl = document.getElementById('status');

let ws;

function switchTab(name) {
  document.querySelectorAll('.tab').forEach(t => t.classList.toggle('active', t.dataset.panel === name));
  document.querySelectorAll('.panel').forEach(p => p.classList.toggle('active', p.id === 'panel-' + name));
}

function connect() {
  const proto = location.protocol === 'https:' ? 'wss' : 'ws';
  ws = new WebSocket(`${proto}://${location.host}`);
  ws.onopen = () => {
    statusEl.innerHTML = '<span class="dot on"></span>已连接';
    ws.send(JSON.stringify({ type: 'register', role: 'remote' }));
  };
  ws.onclose = () => {
    statusEl.innerHTML = '<span class="dot off"></span>重连中...';
    setTimeout(connect, 2000);
  };
  ws.onmessage = (e) => {
    try {
      const msg = JSON.parse(e.data);
      if (msg.type === 'state') {
        curEl.textContent = msg.current || '(等待文案)';
        nxtEl.textContent = msg.next || '';
        progEl.textContent = msg.total ? `${msg.idx + 1} / ${msg.total}` : '';
      } else if (msg.type === 'fulltext') {
        document.getElementById('uploadText').value = msg.text || '';
      }
    } catch {}
  };
}

function send(action) {
  if (ws && ws.readyState === 1) ws.send(JSON.stringify({ type: 'cmd', action }));
  if (navigator.vibrate) navigator.vibrate(25);
}

function uploadText() {
  const text = document.getElementById('uploadText').value.trim();
  if (!text) return;
  if (ws && ws.readyState === 1) {
    ws.send(JSON.stringify({ type: 'text', text }));
    if (navigator.vibrate) navigator.vibrate([30, 50, 30]);
    switchTab('control');
  }
}

document.getElementById('nextBtn').addEventListener('click', () => send('next'));
document.getElementById('prevBtn').addEventListener('click', () => send('prev'));

connect();
</script>
</body>
</html>
```

### scripts/server.js

```javascript
#!/usr/bin/env node
// ClawPrompt Server — teleprompter + mobile remote via WebSocket
const http = require('http');
const fs = require('fs');
const path = require('path');
const { WebSocketServer } = require('ws');
const os = require('os');

const PORT = parseInt(process.env.PORT || '7870', 10);
const DIR = __dirname;

function getLanIP() {
  const nets = os.networkInterfaces();
  for (const name of Object.keys(nets)) {
    for (const n of nets[name]) {
      if (n.family === 'IPv4' && !n.internal) return n.address;
    }
  }
  return '127.0.0.1';
}

const QRCode = require('qrcode');

const MIME = { '.html': 'text/html', '.js': 'application/javascript', '.css': 'text/css', '.png': 'image/png', '.svg': 'image/svg+xml' };
const lanIP = getLanIP();

const server = http.createServer((req, res) => {
  const parsed = new URL(req.url, 'http://localhost');

  // QR URL endpoint
  if (parsed.pathname === '/qr-url') {
    const url = `http://${lanIP}:${PORT}/remote`;
    res.writeHead(200, { 'Content-Type': 'application/json' });
    res.end(JSON.stringify({ url }));
    return;
  }

  // QR image endpoint
  if (parsed.pathname === '/qr.png') {
    const url = parsed.searchParams.get('url') || `http://${lanIP}:${PORT}/remote`;
    const size = parseInt(parsed.searchParams.get('size') || '160', 10);
    QRCode.toBuffer(url, { width: size, margin: 1 }, (err, buf) => {
      if (err) { res.writeHead(500); res.end(); return; }
      res.writeHead(200, { 'Content-Type': 'image/png', 'Cache-Control': 'max-age=3600' });
      res.end(buf);
    });
    return;
  }

  let filePath = parsed.pathname === '/' ? '/index.html' : parsed.pathname;
  if (filePath === '/remote') filePath = '/remote.html';
  const full = path.join(DIR, filePath);
  if (!full.startsWith(DIR)) { res.writeHead(403); res.end(); return; }
  fs.readFile(full, (err, data) => {
    if (err) { res.writeHead(404); res.end('Not found'); return; }
    const ext = path.extname(full);
    res.writeHead(200, { 'Content-Type': MIME[ext] || 'application/octet-stream' });
    res.end(data);
  });
});

const wss = new WebSocketServer({ server });
const clients = new Map(); // ws -> { role: 'main'|'remote' }
let state = { idx: 0, total: 0, current: '', next: '' };

function broadcast(data, exclude) {
  const json = JSON.stringify(data);
  for (const [c] of clients) { if (c !== exclude && c.readyState === 1) c.send(json); }
}

function broadcastAll(data) {
  const json = JSON.stringify(data);
  for (const [c] of clients) { if (c.readyState === 1) c.send(json); }
}

function remoteCount() {
  let n = 0;
  for (const [, info] of clients) { if (info.role === 'remote') n++; }
  return n;
}

function broadcastRemoteCount() {
  broadcastAll({ type: 'remoteCount', count: remoteCount() });
}

wss.on('connection', (ws) => {
  clients.set(ws, { role: 'main' }); // default role
  ws.send(JSON.stringify({ type: 'state', ...state }));

  ws.on('message', (raw) => {
    try {
      const msg = JSON.parse(raw);
      if (msg.type === 'register') {
        clients.set(ws, { role: msg.role || 'main' });
        broadcastRemoteCount();
      } else if (msg.type === 'sync') {
        // Main teleprompter syncs state
        state = { idx: msg.idx, total: msg.total, current: msg.current || '', next: msg.next || '' };
        broadcast({ type: 'state', ...state }, ws);
      } else if (msg.type === 'cmd') {
        // Remote sends command → broadcast to all (main will handle)
        broadcast({ type: 'cmd', action: msg.action }, ws);
      } else if (msg.type === 'text') {
        // Remote uploaded text → broadcast to all
        broadcast({ type: 'text', text: msg.text }, ws);
      } else if (msg.type === 'fulltext') {
        // Main syncs text to remotes
        broadcast({ type: 'fulltext', text: msg.text }, ws);
      }
    } catch {}
  });

  ws.on('close', () => {
    clients.delete(ws);
    broadcastRemoteCount();
  });
});

server.listen(PORT, '0.0.0.0', () => {
  console.log(`\n🎬 ClawPrompt Server`);
  console.log(`   电脑提词器: http://localhost:${PORT}`);
  console.log(`   手机遥控:   http://${lanIP}:${PORT}/remote`);
  console.log(`   (确保手机和电脑在同一 WiFi)\n`);
});
```

