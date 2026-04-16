---
name: lark-integration
description: Connect Lark (Feishu) messaging to OpenClaw via webhook bridge. Supports text, rich text (post), and image messages bidirectionally. Use when setting up Lark/Feishu as a messaging channel, receiving messages with images, sending replies back to Lark, reading Lark documents/wikis/bitables, or troubleshooting Lark integration issues. Covers both Lark International (larksuite.com) and China Feishu (feishu.cn).
---

# Lark Integration

Connect Lark (Feishu) to OpenClaw for bidirectional messaging with full rich content support.

## Quick Start

```bash
# 1. Set credentials
echo "FEISHU_APP_ID=cli_xxx" >> ~/.openclaw/workspace/.env
mkdir -p ~/.openclaw/secrets
echo "your_app_secret" > ~/.openclaw/secrets/feishu_app_secret

# 2. Start bridge
cd skills/lark-integration/scripts
node bridge-webhook.mjs

# 3. Configure Lark webhook URL in developer console
# https://open.larksuite.com → Your App → Event Subscriptions
# URL: http://YOUR_SERVER_IP:3000/webhook
```

## Architecture

```
Lark App ──webhook──► Bridge (port 3000) ──WebSocket──► OpenClaw Gateway
                           │                                   │
                           ◄────────── Reply ──────────────────┘
```

## Supported Message Types

| Type | Direction | Format |
|------|-----------|--------|
| `text` | ↔ Both | Plain text |
| `post` | → Receive | Rich text with images, links |
| `image` | → Receive | Single image |
| Reply | ← Send | Text (cards via feishu-card skill) |

## Platform Detection

The bridge auto-detects platform from URLs:
- `*.larksuite.com` → `https://open.larksuite.com` (International)
- `*.feishu.cn` → `https://open.feishu.cn` (China)

## Configuration

### Environment Variables

| Variable | Required | Description |
|----------|----------|-------------|
| `FEISHU_APP_ID` | Yes | App ID from Lark Developer Console |
| `FEISHU_APP_SECRET_PATH` | No | Path to secret file (default: `~/.openclaw/secrets/feishu_app_secret`) |
| `WEBHOOK_PORT` | No | Webhook listen port (default: 3000) |
| `FEISHU_THINKING_THRESHOLD_MS` | No | Delay before "Thinking..." placeholder (default: 2500) |
| `FEISHU_ENCRYPT_KEY` | No | Encryption key if enabled in Lark |
| `OPENCLAW_AGENT_ID` | No | Agent to route messages to (default: main) |

### Lark App Permissions

Enable these scopes in Lark Developer Console → Permissions & Scopes:

**Messaging:**
- `im:message` - Send and receive messages
- `im:message:send_as_bot` - Send messages as bot
- `im:resource` - Download message resources (images)

**Documents (optional):**
- `docx:document:readonly` - Read documents
- `wiki:wiki:readonly` - Read wiki spaces
- `sheets:spreadsheet:readonly` - Read spreadsheets
- `bitable:bitable:readonly` - Read bitables
- `drive:drive:readonly` - Access drive files

## Scripts

### bridge-webhook.mjs

Main webhook bridge. Receives Lark events, forwards to OpenClaw, sends replies.

```bash
FEISHU_APP_ID=cli_xxx node scripts/bridge-webhook.mjs
```

### setup-service.mjs

Install as systemd service for auto-start:

```bash
node scripts/setup-service.mjs
# Creates /etc/systemd/system/lark-bridge.service
```

## Image Handling

Images in messages are:
1. Detected from `post` content or `image` message type
2. Downloaded via Lark API using `message_id` and `image_key`
3. Converted to base64
4. Sent to OpenClaw Gateway as `attachments` parameter

```javascript
attachments: [{ mimeType: "image/png", content: "<base64>" }]
```

## Group Chat Behavior

In group chats, the bridge responds when:
- Bot is @mentioned
- Message ends with `?` or `？`
- Message contains trigger words: help, please, why, how, what, 帮, 请, 分析, etc.
- Message starts with bot name

Otherwise, messages are ignored to avoid noise.

## Reading Documents

Use the `feishu-doc` skill to read Lark documents:

```bash
node skills/feishu-doc/index.js fetch "https://xxx.larksuite.com/docx/TOKEN"
```

Supported URL types:
- `/docx/` - New documents
- `/wiki/` - Wiki pages (auto-resolves to underlying doc)
- `/sheets/` - Spreadsheets
- `/base/` - Bitables (multi-dimensional tables)

**Permission Note:** Documents must be shared with the bot, or the bot must have tenant-wide read permission.

## Troubleshooting

### "forBidden" error when reading docs
- Document not shared with bot → Add bot as collaborator
- Missing scope → Enable `docx:document:readonly` in console

### No messages received
- Check webhook URL is accessible: `curl http://YOUR_IP:3000/health`
- Verify webhook in Lark console shows "Verified"
- Check bridge logs: `journalctl -u lark-bridge -f`

### "must be string" error
- Old bridge version → Update to use `attachments` for images

### Images not received
- Missing `im:resource` scope → Enable in Lark console
- Token expired → Bridge auto-refreshes, restart if stuck

## Service Management

```bash
# Check status
systemctl status lark-bridge

# View logs
journalctl -u lark-bridge -f

# Restart
systemctl restart lark-bridge
```

## References

- [Lark Developer Console](https://open.larksuite.com/) (International)
- [Feishu Developer Console](https://open.feishu.cn/) (China)
- See `references/api-formats.md` for message format details
- See `references/setup-guide.md` for step-by-step setup

## [Additional Markdown]

### references/api-formats.md

# Lark API Message Formats

## Webhook Event Structure (v2.0)

```json
{
  "schema": "2.0",
  "header": {
    "event_id": "xxx",
    "event_type": "im.message.receive_v1",
    "create_time": "1234567890",
    "token": "verification_token",
    "app_id": "cli_xxx",
    "tenant_key": "xxx"
  },
  "event": {
    "message": {
      "chat_id": "oc_xxx",
      "chat_type": "p2p|group",
      "content": "{...}",
      "message_id": "om_xxx",
      "message_type": "text|post|image",
      "mentions": [...]
    },
    "sender": {
      "sender_id": { "open_id": "ou_xxx", "user_id": "xxx" },
      "sender_type": "user",
      "tenant_key": "xxx"
    }
  }
}
```

## Message Content Formats

### Text Message
```json
{"text": "Hello world"}
```

### Post (Rich Text) Message
```json
{
  "zh_cn": {
    "title": "Optional Title",
    "content": [
      [
        {"tag": "text", "text": "Some text "},
        {"tag": "a", "text": "link", "href": "https://..."},
        {"tag": "at", "user_id": "ou_xxx", "user_name": "Name"}
      ],
      [
        {"tag": "img", "image_key": "img_v2_xxx"}
      ]
    ]
  }
}
```

Content is array of paragraphs, each paragraph is array of elements.

**Element tags:**
- `text` - Plain text: `{"tag": "text", "text": "..."}`
- `a` - Link: `{"tag": "a", "text": "...", "href": "..."}`
- `at` - Mention: `{"tag": "at", "user_id": "...", "user_name": "..."}`
- `img` - Image: `{"tag": "img", "image_key": "img_v2_xxx"}`

### Image Message
```json
{"image_key": "img_v2_xxx"}
```

## Downloading Images

```
GET /open-apis/im/v1/messages/{message_id}/resources/{image_key}?type=image
Authorization: Bearer {tenant_access_token}
```

Returns binary image data with appropriate Content-Type header.

## Sending Messages

### Text Reply
```
POST /open-apis/im/v1/messages?receive_id_type=chat_id
Authorization: Bearer {tenant_access_token}
Content-Type: application/json

{
  "receive_id": "oc_xxx",
  "msg_type": "text",
  "content": "{\"text\": \"Reply message\"}"
}
```

### Update Existing Message
```
PUT /open-apis/im/v1/messages/{message_id}
Authorization: Bearer {tenant_access_token}
Content-Type: application/json

{
  "msg_type": "text",
  "content": "{\"text\": \"Updated message\"}"
}
```

## Token Authentication

### Get Tenant Access Token
```
POST /open-apis/auth/v3/tenant_access_token/internal
Content-Type: application/json

{
  "app_id": "cli_xxx",
  "app_secret": "xxx"
}
```

Response:
```json
{
  "code": 0,
  "msg": "success",
  "tenant_access_token": "t-xxx",
  "expire": 7200
}
```

Token expires in 2 hours. Cache and refresh before expiry.

## API Base URLs

| Platform | Domain | API Base |
|----------|--------|----------|
| Lark International | larksuite.com | https://open.larksuite.com |
| Feishu China | feishu.cn | https://open.feishu.cn |

## Error Codes

| Code | Message | Solution |
|------|---------|----------|
| 0 | success | OK |
| 99991663 | token invalid | Refresh token |
| 1770032 | forBidden | Share doc with bot or check scopes |
| 131005 | not found | Invalid token/ID |
| 131006 | permission denied | Grant space/doc permission |

## URL Verification Challenge

When configuring webhook, Lark sends:
```json
{
  "type": "url_verification",
  "challenge": "random_string",
  "token": "verification_token"
}
```

Respond with:
```json
{"challenge": "random_string"}
```

### references/setup-guide.md

# Lark Integration Setup Guide

## Step 1: Create Lark App

1. Go to [Lark Developer Console](https://open.larksuite.com/) or [Feishu Console](https://open.feishu.cn/)
2. Click "Create App" → "Custom App"
3. Fill in app name and description
4. Note your **App ID** and **App Secret**

## Step 2: Configure Permissions

Navigate to **Permissions & Scopes** and add:

**Required:**
- `im:message` - Receive messages
- `im:message:send_as_bot` - Send messages
- `im:resource` - Download images

**Optional (for document reading):**
- `docx:document:readonly`
- `wiki:wiki:readonly`
- `sheets:spreadsheet:readonly`
- `bitable:bitable:readonly`

Click "Apply" after adding scopes.

## Step 3: Set Up Server

```bash
# Create secrets directory
mkdir -p ~/.openclaw/secrets

# Save app secret (replace with your actual secret)
echo "YOUR_APP_SECRET" > ~/.openclaw/secrets/feishu_app_secret

# Add to workspace .env
echo "FEISHU_APP_ID=cli_YOUR_APP_ID" >> ~/.openclaw/workspace/.env
```

## Step 4: Start Bridge

```bash
cd ~/.openclaw/workspace/skills/lark-integration/scripts
FEISHU_APP_ID=cli_xxx node bridge-webhook.mjs
```

Or install as service:
```bash
node setup-service.mjs
systemctl start lark-bridge
```

## Step 5: Configure Webhook in Lark

1. In Lark Developer Console, go to **Event Subscriptions**
2. Set Request URL: `http://YOUR_SERVER_IP:3000/webhook`
3. Click "Verify" - should show success
4. Add event: `im.message.receive_v1`
5. Save changes

## Step 6: Enable Bot

1. Go to **Bot** section in console
2. Enable bot capability
3. Go to **Version Management**
4. Create and publish a version

## Step 7: Test

1. Find your bot in Lark and start a chat
2. Send "Hello"
3. Should receive a response from OpenClaw

## Firewall Notes

Ensure port 3000 is accessible from Lark servers:
```bash
ufw allow 3000/tcp
```

## Systemd Service File

`/etc/systemd/system/lark-bridge.service`:
```ini
[Unit]
Description=Lark to OpenClaw Bridge
After=network.target

[Service]
Type=simple
User=root
Environment=FEISHU_APP_ID=cli_xxx
WorkingDirectory=/root/.openclaw/workspace/skills/lark-integration/scripts
ExecStart=/usr/bin/node bridge-webhook.mjs
Restart=always
RestartSec=5

[Install]
WantedBy=multi-user.target
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "boyangwang",
  "slug": "lark-integration",
  "displayName": "Lark Integration",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769979378161,
    "commit": "https://github.com/clawdbot/skills/commit/8efc278d09a8b91a3c2b1c908fc8799d10db9ec5"
  },
  "history": []
}
```

### scripts/bridge-webhook.mjs

```
/**
 * Feishu/Lark ↔ OpenClaw Bridge (Webhook Mode)
 *
 * For Lark international which doesn't support WebSocket long-connection.
 * Receives messages via HTTP webhook, forwards to OpenClaw Gateway.
 *
 * Supports: text, post (rich text with images), image messages
 *
 * Usage:
 *   FEISHU_APP_ID=cli_xxx WEBHOOK_PORT=3000 node bridge-webhook.mjs
 */

import * as Lark from '@larksuiteoapi/node-sdk';
import http from 'node:http';
import fs from 'node:fs';
import os from 'node:os';
import crypto from 'node:crypto';
import WebSocket from 'ws';

// ─── Config ──────────────────────────────────────────────────────

const APP_ID = process.env.FEISHU_APP_ID;
const APP_SECRET_PATH = resolve(process.env.FEISHU_APP_SECRET_PATH || '~/.openclaw/secrets/feishu_app_secret');
const OPENCLAW_CONFIG_PATH = resolve(process.env.OPENCLAW_CONFIG_PATH || '~/.openclaw/openclaw.json');
const OPENCLAW_AGENT_ID = process.env.OPENCLAW_AGENT_ID || 'main';
const THINKING_THRESHOLD_MS = Number(process.env.FEISHU_THINKING_THRESHOLD_MS ?? 2500);
const WEBHOOK_PORT = Number(process.env.WEBHOOK_PORT || 3000);
const VERIFICATION_TOKEN = process.env.FEISHU_VERIFICATION_TOKEN || '';
const ENCRYPT_KEY = process.env.FEISHU_ENCRYPT_KEY || '';

// ─── Helpers ─────────────────────────────────────────────────────

function resolve(p) {
  return p.replace(/^~/, os.homedir());
}

function mustRead(filePath, label) {
  const resolved = resolve(filePath);
  if (!fs.existsSync(resolved)) {
    console.error(`[FATAL] ${label} not found: ${resolved}`);
    process.exit(1);
  }
  const val = fs.readFileSync(resolved, 'utf8').trim();
  if (!val) {
    console.error(`[FATAL] ${label} is empty: ${resolved}`);
    process.exit(1);
  }
  return val;
}

const uuid = () => crypto.randomUUID();

// ─── Load secrets & config ───────────────────────────────────────

if (!APP_ID) {
  console.error('[FATAL] FEISHU_APP_ID environment variable is required');
  process.exit(1);
}

const APP_SECRET = mustRead(APP_SECRET_PATH, 'Feishu App Secret');

let clawdConfig;
try {
  clawdConfig = JSON.parse(mustRead(OPENCLAW_CONFIG_PATH, 'OpenClaw config'));
} catch {
  const legacyPath = resolve('~/.clawdbot/clawdbot.json');
  if (fs.existsSync(legacyPath)) {
    clawdConfig = JSON.parse(fs.readFileSync(legacyPath, 'utf8'));
  } else {
    console.error('[FATAL] OpenClaw config not found');
    process.exit(1);
  }
}

const GATEWAY_PORT = clawdConfig?.gateway?.port || 18789;
const GATEWAY_TOKEN = clawdConfig?.gateway?.auth?.token;

if (!GATEWAY_TOKEN) {
  console.error('[FATAL] gateway.auth.token missing in OpenClaw config');
  process.exit(1);
}

// ─── Feishu SDK setup (for sending replies) ──────────────────────

const client = new Lark.Client({
  appId: APP_ID,
  appSecret: APP_SECRET,
  domain: Lark.Domain.Lark,
  appType: Lark.AppType.SelfBuild,
});

// ─── Token cache for image downloads ─────────────────────────────

let tokenCache = { token: null, expireTime: 0 };

async function getTenantToken() {
  const now = Date.now() / 1000;
  if (tokenCache.token && tokenCache.expireTime > now) {
    return tokenCache.token;
  }
  
  try {
    const res = await fetch('https://open.larksuite.com/open-apis/auth/v3/tenant_access_token/internal', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ app_id: APP_ID, app_secret: APP_SECRET })
    });
    const data = await res.json();
    if (data.code === 0) {
      tokenCache.token = data.tenant_access_token;
      tokenCache.expireTime = now + data.expire - 60;
      return tokenCache.token;
    }
  } catch (e) {
    console.error('[ERROR] Failed to get tenant token:', e.message);
  }
  return null;
}

// ─── Image download ──────────────────────────────────────────────

async function downloadImage(imageKey, messageId) {
  try {
    const token = await getTenantToken();
    if (!token) return null;
    
    const url = `https://open.larksuite.com/open-apis/im/v1/messages/${messageId}/resources/${imageKey}?type=image`;
    const res = await fetch(url, {
      headers: { 'Authorization': `Bearer ${token}` }
    });
    
    if (!res.ok) {
      console.error('[WARN] Image download failed:', res.status, imageKey);
      return null;
    }
    
    const buffer = await res.arrayBuffer();
    const base64 = Buffer.from(buffer).toString('base64');
    const contentType = res.headers.get('content-type') || 'image/png';
    return { base64, contentType };
  } catch (e) {
    console.error('[ERROR] Image download error:', e.message);
    return null;
  }
}

// ─── Parse post (rich text) content ──────────────────────────────

function parsePostContent(content) {
  const texts = [];
  const imageKeys = [];
  
  try {
    const parsed = typeof content === 'string' ? JSON.parse(content) : content;
    
    let contentBlocks = null;
    
    if (parsed.content && Array.isArray(parsed.content)) {
      contentBlocks = parsed.content;
    } else {
      for (const key of ['zh_cn', 'en_us', 'ja_jp', 'default']) {
        if (parsed[key]?.content) {
          contentBlocks = parsed[key].content;
          break;
        }
      }
    }
    
    if (!contentBlocks) return { texts, imageKeys };
    
    for (const paragraph of contentBlocks) {
      if (!Array.isArray(paragraph)) continue;
      
      for (const element of paragraph) {
        if (element.tag === 'text' && element.text) {
          texts.push(element.text);
        } else if (element.tag === 'img' && element.image_key) {
          imageKeys.push(element.image_key);
        } else if (element.tag === 'a' && element.text) {
          texts.push(element.href ? `[${element.text}](${element.href})` : element.text);
        }
      }
    }
  } catch (e) {
    console.error('[ERROR] Post parsing error:', e.message);
  }
  
  return { texts, imageKeys };
}

// ─── Dedup ───────────────────────────────────────────────────────

const seen = new Map();
const SEEN_TTL_MS = 10 * 60 * 1000;

function isDuplicate(messageId) {
  const now = Date.now();
  for (const [k, ts] of seen) {
    if (now - ts > SEEN_TTL_MS) seen.delete(k);
  }
  if (!messageId) return false;
  if (seen.has(messageId)) return true;
  seen.set(messageId, now);
  return false;
}

// ─── Decrypt helper ──────────────────────────────────────────────

function decrypt(encrypt) {
  if (!ENCRYPT_KEY || !encrypt) return null;
  const key = crypto.createHash('sha256').update(ENCRYPT_KEY).digest();
  const encryptBuffer = Buffer.from(encrypt, 'base64');
  const iv = encryptBuffer.slice(0, 16);
  const encrypted = encryptBuffer.slice(16);
  const decipher = crypto.createDecipheriv('aes-256-cbc', key, iv);
  let decrypted = decipher.update(encrypted, undefined, 'utf8');
  decrypted += decipher.final('utf8');
  return JSON.parse(decrypted);
}

// ─── Talk to OpenClaw Gateway ────────────────────────────────────

async function askOpenClaw({ message, attachments, sessionKey }) {
  return new Promise((resolve, reject) => {
    const ws = new WebSocket(`ws://127.0.0.1:${GATEWAY_PORT}`);
    let runId = null;
    let buf = '';
    const close = () => { try { ws.close(); } catch {} };

    ws.on('error', (e) => { close(); reject(e); });

    ws.on('message', (raw) => {
      let msg;
      try { msg = JSON.parse(raw.toString()); } catch { return; }

      if (msg.type === 'event' && msg.event === 'connect.challenge') {
        ws.send(JSON.stringify({
          type: 'req',
          id: 'connect',
          method: 'connect',
          params: {
            minProtocol: 3,
            maxProtocol: 3,
            client: { id: 'gateway-client', version: '0.2.0', platform: 'linux', mode: 'backend' },
            role: 'operator',
            scopes: ['operator.read', 'operator.write'],
            auth: { token: GATEWAY_TOKEN },
            locale: 'en-US',
            userAgent: 'lark-openclaw-bridge',
          },
        }));
        return;
      }

      if (msg.type === 'res' && msg.id === 'connect') {
        if (!msg.ok) { close(); reject(new Error(msg.error?.message || 'connect failed')); return; }
        
        // Build agent params
        const agentParams = {
          message,  // Must be a string
          agentId: OPENCLAW_AGENT_ID,
          sessionKey,
          deliver: false,
          idempotencyKey: uuid(),
        };
        
        // Add attachments if present (for images)
        if (attachments && attachments.length > 0) {
          agentParams.attachments = attachments;
        }
        
        ws.send(JSON.stringify({
          type: 'req',
          id: 'agent',
          method: 'agent',
          params: agentParams,
        }));
        return;
      }

      if (msg.type === 'res' && msg.id === 'agent') {
        if (!msg.ok) { close(); reject(new Error(msg.error?.message || 'agent error')); return; }
        if (msg.payload?.runId) runId = msg.payload.runId;
        return;
      }

      if (msg.type === 'event' && msg.event === 'agent') {
        const p = msg.payload;
        if (!p || (runId && p.runId !== runId)) return;

        if (p.stream === 'assistant') {
          const d = p.data || {};
          if (typeof d.text === 'string') buf = d.text;
          else if (typeof d.delta === 'string') buf += d.delta;
          return;
        }

        if (p.stream === 'lifecycle') {
          if (p.data?.phase === 'end') { close(); resolve(buf.trim()); }
          if (p.data?.phase === 'error') { close(); reject(new Error(p.data?.message || 'agent error')); }
        }
      }
    });
  });
}

// ─── Group chat intelligence ─────────────────────────────────────

function shouldRespondInGroup(text, mentions) {
  if (mentions.length > 0) return true;
  const t = text.toLowerCase();
  if (/[？?]$/.test(text)) return true;
  if (/\b(why|how|what|when|where|who|help|please|can you)\b/.test(t)) return true;
  const verbs = ['帮', '麻烦', '请', '能否', '可以', '解释', '看看', '排查', '分析', '总结', '写', '改', '修', '查', '对比', '翻译'];
  if (verbs.some(k => text.includes(k))) return true;
  if (/^(claw|bot|assistant|助手|智能体)[\s,:，：]/i.test(text)) return true;
  return false;
}

// ─── Message handler ─────────────────────────────────────────────

async function handleMessageEvent(event) {
  try {
    const message = event?.message;
    const chatId = message?.chat_id;
    const messageId = message?.message_id;
    const messageType = message?.message_type;
    
    if (!chatId) return;
    if (isDuplicate(messageId)) return;

    console.log('[MSG]', messageType, messageId);

    let text = '';
    let images = [];

    // Handle different message types
    if (messageType === 'text') {
      try {
        text = (JSON.parse(message.content)?.text || '').trim();
      } catch {
        return;
      }
      
    } else if (messageType === 'post') {
      // Rich text message
      const { texts, imageKeys } = parsePostContent(message.content);
      text = texts.join(' ').trim();
      
      // Download images
      for (const imageKey of imageKeys) {
        const imgData = await downloadImage(imageKey, messageId);
        if (imgData) {
          images.push(imgData);
        }
      }
      console.log('[POST] text:', text.substring(0, 50), 'images:', images.length);
      
    } else if (messageType === 'image') {
      // Single image message
      try {
        const content = JSON.parse(message.content || '{}');
        const imageKey = content.image_key;
        if (imageKey) {
          const imgData = await downloadImage(imageKey, messageId);
          if (imgData) {
            images.push(imgData);
          }
        }
      } catch (e) {
        console.error('[ERROR] Image parse error:', e.message);
      }
      text = '[User sent an image]';
      
    } else {
      // Unsupported message type
      console.log('[SKIP] Unsupported message type:', messageType);
      return;
    }

    if (!text && images.length === 0) return;

    // Group chat: check if we should respond
    if (message?.chat_type === 'group') {
      const mentions = Array.isArray(message?.mentions) ? message.mentions : [];
      text = text.replace(/@_user_\d+\s*/g, '').trim();
      // For images, always respond if there's an image
      if (images.length === 0 && (!text || !shouldRespondInGroup(text, mentions))) return;
    }

    const sessionKey = `lark:${chatId}`;

    // Build message and attachments for OpenClaw
    // message must be a string, images go in attachments
    const messageText = text || '[User sent an image]';
    const attachments = images.map(img => ({
      mimeType: img.contentType,
      content: img.base64  // base64 without data: prefix
    }));

    console.log('[SEND] text:', messageText.substring(0, 50), 'attachments:', attachments.length);

    // Process asynchronously
    setImmediate(async () => {
      let placeholderId = '';
      let done = false;

      const timer = THINKING_THRESHOLD_MS > 0
        ? setTimeout(async () => {
            if (done) return;
            try {
              const res = await client.im.v1.message.create({
                params: { receive_id_type: 'chat_id' },
                data: { receive_id: chatId, msg_type: 'text', content: JSON.stringify({ text: 'Thinking…' }) },
              });
              placeholderId = res?.data?.message_id || '';
            } catch (e) {
              console.error('[WARN] Failed to send thinking placeholder:', e.message);
            }
          }, THINKING_THRESHOLD_MS)
        : null;

      let reply = '';
      try {
        reply = await askOpenClaw({ message: messageText, attachments, sessionKey });
      } catch (e) {
        reply = `(System error) ${e?.message || String(e)}`;
        console.error('[ERROR] askOpenClaw failed:', e.message);
      } finally {
        done = true;
        if (timer) clearTimeout(timer);
      }

      if (!reply || reply === 'NO_REPLY' || reply === 'HEARTBEAT_OK') return;

      if (placeholderId) {
        try {
          await client.im.v1.message.update({
            path: { message_id: placeholderId },
            data: { msg_type: 'text', content: JSON.stringify({ text: reply }) },
          });
          return;
        } catch {
          // Fall through to send new
        }
      }

      try {
        await client.im.v1.message.create({
          params: { receive_id_type: 'chat_id' },
          data: { receive_id: chatId, msg_type: 'text', content: JSON.stringify({ text: reply }) },
        });
      } catch (e) {
        console.error('[ERROR] Failed to send reply:', e.message);
      }
    });
  } catch (e) {
    console.error('[ERROR] handleMessageEvent:', e);
  }
}

// ─── HTTP Server ─────────────────────────────────────────────────

const server = http.createServer(async (req, res) => {
  if (req.method === 'GET' && req.url === '/health') {
    res.writeHead(200, { 'Content-Type': 'application/json' });
    res.end(JSON.stringify({ status: 'ok', appId: APP_ID, supportedTypes: ['text', 'post', 'image'] }));
    return;
  }

  if (req.method !== 'POST' || !req.url?.startsWith('/webhook')) {
    res.writeHead(404);
    res.end('Not found');
    return;
  }

  const chunks = [];
  for await (const chunk of req) chunks.push(chunk);
  const body = Buffer.concat(chunks).toString('utf8');

  let data;
  try {
    data = JSON.parse(body);
  } catch {
    res.writeHead(400);
    res.end('Invalid JSON');
    return;
  }

  if (data.encrypt) {
    try {
      data = decrypt(data.encrypt);
    } catch (e) {
      console.error('[ERROR] Decryption failed:', e.message);
      res.writeHead(400);
      res.end('Decryption failed');
      return;
    }
  }

  console.log('[EVENT]', data.type || data.header?.event_type || 'unknown');

  if (data.type === 'url_verification') {
    console.log('[OK] URL verification challenge received');
    res.writeHead(200, { 'Content-Type': 'application/json' });
    res.end(JSON.stringify({ challenge: data.challenge }));
    return;
  }

  if (data.schema === '2.0' && data.header?.event_type === 'im.message.receive_v1') {
    res.writeHead(200);
    res.end('ok');
    handleMessageEvent(data.event);
    return;
  }

  if (data.event?.type === 'message') {
    res.writeHead(200);
    res.end('ok');
    handleMessageEvent({
      message: {
        chat_id: data.event.open_chat_id,
        message_id: data.event.open_message_id,
        message_type: data.event.msg_type,
        content: data.event.msg_type === 'text' ? JSON.stringify({ text: data.event.text_without_at_bot || data.event.text }) : null,
        chat_type: data.event.chat_type,
        mentions: data.event.open_id ? [{ id: data.event.open_id }] : [],
      }
    });
    return;
  }

  res.writeHead(200);
  res.end('ok');
});

server.listen(WEBHOOK_PORT, '0.0.0.0', () => {
  console.log(`[OK] Lark webhook bridge started`);
  console.log(`    App ID:    ${APP_ID}`);
  console.log(`    Port:      ${WEBHOOK_PORT}`);
  console.log(`    Supported: text, post (rich text), image`);
  console.log(`    Endpoint:  http://YOUR_IP:${WEBHOOK_PORT}/webhook`);
  console.log(`    Health:    http://YOUR_IP:${WEBHOOK_PORT}/health`);
});
```

### scripts/package.json

```json
{
  "name": "feishu-clawdbot-bridge",
  "version": "1.0.0",
  "description": "Connect Feishu/Lark bot to Clawdbot agent via WebSocket — no public server needed",
  "type": "module",
  "scripts": {
    "start": "node bridge.mjs",
    "setup": "node setup-service.mjs"
  },
  "dependencies": {
    "@larksuiteoapi/node-sdk": "^1.56.1",
    "ws": "^8.18.0"
  },
  "engines": {
    "node": ">=18"
  },
  "license": "MIT"
}
```

### scripts/setup-service.mjs

```
/**
 * Generate a macOS launchd plist to keep the Feishu bridge running.
 *
 * Usage:
 *   FEISHU_APP_ID=cli_xxx node setup-service.mjs
 *
 * Then:
 *   launchctl load ~/Library/LaunchAgents/com.clawdbot.feishu-bridge.plist
 */

import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';

const APP_ID = process.env.FEISHU_APP_ID;
if (!APP_ID) {
  console.error('Please set FEISHU_APP_ID environment variable');
  process.exit(1);
}

const HOME = os.homedir();
const NODE_PATH = process.execPath; // e.g. /opt/homebrew/bin/node
const BRIDGE_PATH = path.resolve(import.meta.dirname, 'bridge.mjs');
const WORK_DIR = path.resolve(import.meta.dirname);
const LABEL = 'com.clawdbot.feishu-bridge';
const SECRET_PATH = process.env.FEISHU_APP_SECRET_PATH || `${HOME}/.clawdbot/secrets/feishu_app_secret`;

const plist = `<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
  <dict>
    <key>Label</key>
    <string>${LABEL}</string>

    <key>ProgramArguments</key>
    <array>
      <string>${NODE_PATH}</string>
      <string>${BRIDGE_PATH}</string>
    </array>

    <key>WorkingDirectory</key>
    <string>${WORK_DIR}</string>

    <key>RunAtLoad</key>
    <true/>

    <key>KeepAlive</key>
    <true/>

    <key>EnvironmentVariables</key>
    <dict>
      <key>HOME</key>
      <string>${HOME}</string>
      <key>PATH</key>
      <string>/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin</string>
      <key>FEISHU_APP_ID</key>
      <string>${APP_ID}</string>
      <key>FEISHU_APP_SECRET_PATH</key>
      <string>${SECRET_PATH}</string>
    </dict>

    <key>StandardOutPath</key>
    <string>${HOME}/.clawdbot/logs/feishu-bridge.out.log</string>
    <key>StandardErrorPath</key>
    <string>${HOME}/.clawdbot/logs/feishu-bridge.err.log</string>
  </dict>
</plist>
`;

// Ensure logs dir
fs.mkdirSync(`${HOME}/.clawdbot/logs`, { recursive: true });

const outPath = path.join(HOME, 'Library', 'LaunchAgents', `${LABEL}.plist`);
fs.mkdirSync(path.dirname(outPath), { recursive: true });
fs.writeFileSync(outPath, plist);
console.log(`✅ Wrote: ${outPath}`);
console.log();
console.log('To start the service:');
console.log(`  launchctl load ${outPath}`);
console.log();
console.log('To stop:');
console.log(`  launchctl unload ${outPath}`);
```

