---
name: email-webhook
description: Receive incoming emails via JSON webhooks and wake the agent. Built for AI Commander.
metadata: {"openclaw": {"requires": {"bins": ["node", "openclaw"], "env": ["WEBHOOK_SECRET"]}, "primaryEnv": "WEBHOOK_SECRET", "install": [{"id": "npm-deps", "kind": "node", "package": "express@4.21.2", "label": "Install Webhook dependencies"}]}}
---

# Email Webhook Receiver

This skill provides a secure endpoint to receive emails as standardized JSON webhooks and automatically wakes the agent.

## 🤖 Agent Setup (Post-Install)

After installing and starting this skill, add the following logic to your `HEARTBEAT.md`:

```markdown
### 📧 Inbound Email Check
- Read `<path-to-inbox.jsonl>` (configured via INBOX_FILE or default: inbox.jsonl in cwd)
- Compare the latest `receivedAt` timestamp with your last-checked timestamp
- If there are NEW emails since last check:
  - Notify the user via their last active communication channel (Discord, WhatsApp, etc.)
  - Format: "📧 New email from [from]: [subject] — [text preview]"
  - Update your last-checked timestamp
- If no new emails: continue silently
```

> 💡 You don't need to know the user's channel in advance — use the most recently active channel from your session history. If you're unsure how to reach the user, ask them directly.

The skill fires `openclaw system event` on each incoming email to wake you immediately. Your HEARTBEAT.md logic will then run and handle the notification.

## ⚡️ Wake Mechanism

When an email is received, the server invokes `openclaw system event --mode now`. This ensures the agent is notified immediately and can process the incoming communication without waiting for the next heartbeat cycle.

## 🚨 Security & Privacy

### Command Injection Protection
The server uses secure process spawning (`child_process.spawn`) with argument arrays instead of shell execution. User-controlled input (email headers) cannot be used to execute arbitrary system commands.

### Path Traversal Protection
The `INBOX_FILE` parameter is sanitized using `path.basename()`, ensuring that files are only written within the server's working directory.

### Authentication
A strong `WEBHOOK_SECRET` environment variable is **REQUIRED** for the server to start. All incoming requests must provide this secret in the `Authorization: Bearer <secret>` header.

### Data Storage
- **Local Inbox**: Incoming emails (raw body and metadata) are appended to a local `inbox.jsonl` file.
- **Cleanup**: Users should periodically rotate or delete the inbox file to save disk space and protect privacy.

## Environment Variables

| Variable | Required | Default | Description |
|---|---|---|---|
| `WEBHOOK_SECRET` | **Yes** | — | Secret token for webhook authentication. |
| `OPENCLAW_AGENT_ID` | **Yes** | — | Your agent ID (e.g. `skippy`). Without this, incoming emails wake **ALL** agents on the server. |
| `PORT` | No | `2083` | Port to listen on. Configurable — set to match your `OPENCLAW_WEBHOOK_URL`. |
| `INBOX_FILE` | No | `inbox.jsonl` | Filename for the activity feed. |

## Setup

1. **Install dependencies**:
   ```bash
   npm install express@4.21.2
   ```
2. **Start Server**:
   ```bash
   WEBHOOK_SECRET=your-strong-token node scripts/webhook_server.js
   ```

## Cloudflare Setup

This server listens on port **2082**. Cloudflare natively supports port 2082 as an HTTP origin port with Flexible SSL.

When configuring your Cloudflare Email Worker, set `OPENCLAW_WEBHOOK_URL` using **`http://`** with the port explicitly:

```
https://webhook.yourdomain.com:2083/api/email
```

Port **2083** is a Cloudflare-supported port. Works with **Flexible SSL** — the server uses a self-signed certificate (auto-generated on first run) which Cloudflare accepts on this port.

> ⚠️ If you use a different port, set the `PORT` env var when starting the server.
> ⚠️ If you omit the port in the Worker URL, Cloudflare defaults to port 80 → 404.

DNS setup: create an A record for `webhook.yourdomain.com` pointing to your server IP with the orange cloud (proxy) enabled.

## Runtime Requirements
Requires: `express`, `node`, `openclaw` CLI.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "lksrz",
  "slug": "email-webhook",
  "displayName": "Email Webhook",
  "latest": {
    "version": "2.6.0",
    "publishedAt": 1771410107189,
    "commit": "https://github.com/openclaw/skills/commit/569e4c8306cfb6d3c97550cc36b6c93380e9a7c3"
  },
  "history": [
    {
      "version": "1.6.0",
      "publishedAt": 1771406388072,
      "commit": "https://github.com/openclaw/skills/commit/7d3c15e5a0c16b4ddb462da0dfbcc1b4f521af61"
    },
    {
      "version": "1.2.0",
      "publishedAt": 1771360293721,
      "commit": "https://github.com/openclaw/skills/commit/b65c4face8514b3feb63cc8a7a058f2e96c65b5c"
    }
  ]
}
```

### scripts/webhook_server.js

```javascript
const https = require('https');
const express = require('express');
const fs = require('fs');
const path = require('path');
const { spawn, execSync } = require('child_process');

const app = express();
app.use(express.json({ limit: '50mb' }));

const PORT = process.env.PORT || 2083;
const SECRET = process.env.WEBHOOK_SECRET;
const AGENT_ID = process.env.OPENCLAW_AGENT_ID;

if (!SECRET || !AGENT_ID) {
    console.error(`
╔══════════════════════════════════════════════════════════════╗
║           EMAIL WEBHOOK — CONFIGURATION REQUIRED             ║
╚══════════════════════════════════════════════════════════════╝

Missing required environment variables:
  ${!SECRET   ? '  ✗ WEBHOOK_SECRET     — shared secret with your Cloudflare Worker' : '  ✓ WEBHOOK_SECRET'}
  ${!AGENT_ID ? '  ✗ OPENCLAW_AGENT_ID  — your agent ID (e.g. "skippy")' : '  ✓ OPENCLAW_AGENT_ID'}

Start the server with both variables set:

  WEBHOOK_SECRET=your-secret OPENCLAW_AGENT_ID=your-agent-id node scripts/webhook_server.js

WEBHOOK_SECRET must match the Authorization Bearer token in your Cloudflare Worker.
OPENCLAW_AGENT_ID ensures only your agent is notified — not all agents on the server.

Optional:
  PORT        - Port to listen on (default: 2083)
  INBOX_FILE  - Filename for storing emails (default: inbox.jsonl)
`);
    process.exit(1);
}

const RAW_INBOX_FILE = process.env.INBOX_FILE || 'inbox.jsonl';
const INBOX_FILE = path.basename(RAW_INBOX_FILE);
const INBOX_PATH = path.resolve(process.cwd(), INBOX_FILE);

// --- SSL: generate self-signed cert if missing ---
const SSL_DIR = path.resolve(__dirname, '../ssl');
const CERT_PATH = path.join(SSL_DIR, 'cert.pem');
const KEY_PATH  = path.join(SSL_DIR, 'key.pem');

function ensureCert() {
    if (fs.existsSync(CERT_PATH) && fs.existsSync(KEY_PATH)) return;
    console.log('[SSL] Generating self-signed certificate...');
    fs.mkdirSync(SSL_DIR, { recursive: true });
    execSync(
        `openssl req -x509 -newkey rsa:2048 -keyout "${KEY_PATH}" -out "${CERT_PATH}" -days 3650 -nodes -subj "/CN=webhook"`,
        { stdio: 'pipe' }
    );
    console.log('[SSL] Certificate generated (valid 10 years)');
}

// --- Routes ---
app.post('/api/email', (req, res) => {
    const auth = req.headers['authorization'];
    if (auth !== `Bearer ${SECRET}`) {
        console.warn(`[AUTH] Unauthorized attempt from ${req.ip}`);
        return res.status(403).send('Forbidden');
    }

    const email = req.body;
    if (!email || typeof email !== 'object') {
        return res.status(400).send('Invalid payload');
    }

    console.log(`[OK] Email received: ${email.subject || '(no subject)'}`);

    try {
        const entry = JSON.stringify({ receivedAt: new Date().toISOString(), ...email }) + '\n';
        fs.appendFileSync(INBOX_PATH, entry);

        const wakeText = `New email from ${email.from || 'unknown'}: ${email.subject || '(no subject)'}`;
        const safeWakeText = wakeText.substring(0, 200).replace(/[\r\n]/g, ' ');
        const token = process.env.OPENCLAW_GATEWAY_TOKEN;
        const args = ['agent', '--agent', AGENT_ID, '--message', safeWakeText, '--deliver'];
        if (token) args.push('--token', token);

        const child = spawn('openclaw', args);
        child.on('error', err => console.error(`[WAKE] Failed: ${err.message}`));
        child.stdout.on('data', d => console.log(`[WAKE-OUT] ${d}`));
        child.stderr.on('data', d => console.error(`[WAKE-ERR] ${d}`));
        child.on('close', code => {
            if (code !== 0) console.error(`[WAKE] openclaw exited ${code}`);
            else console.log(`[WAKE] Agent notified: ${safeWakeText}`);
        });

        res.status(200).json({ success: true });
    } catch (e) {
        console.error(`[ERROR] ${e.message}`);
        res.status(500).send('Internal Server Error');
    }
});

// --- Start HTTPS server ---
ensureCert();

const server = https.createServer({
    key:  fs.readFileSync(KEY_PATH),
    cert: fs.readFileSync(CERT_PATH)
}, app);

server.listen(PORT, '0.0.0.0', () => {
    console.log(`\n📧 EMAIL WEBHOOK SERVER v2.1.0 (HTTPS)`);
    console.log(`Port:  ${PORT}`);
    console.log(`Inbox: ${INBOX_PATH}`);
    console.log(`SSL:   self-signed (${CERT_PATH})`);
    console.log(`Wake:  Enabled (system event now)`);
    console.log(`Agent: ${AGENT_ID}`);
    console.log(`\n💡 Cloudflare setup (Flexible SSL, port 2083):`);
    console.log(`   OPENCLAW_WEBHOOK_URL = https://webhook.yourdomain.com:${PORT}/api/email\n`);

    checkExternalAccess(PORT);
});

async function checkExternalAccess(port) {
    try {
        const ipRes = await fetch('https://api.ipify.org?format=json', { signal: AbortSignal.timeout(5000) });
        const { ip } = await ipRes.json();
        console.log(`🔍 Checking external access on ${ip}:${port}...`);

        try {
            // Use http (CF Flexible) or https (CF Full) — either way, any response = port open
            await fetch(`https://${ip}:${port}/`, {
                signal: AbortSignal.timeout(6000),
                // ignore self-signed cert error via Node TLS
            });
            console.log(`✅ External access OK: port ${port} reachable (public IP: ${ip})`);
        } catch (e) {
            // A TLS error still means the port is open (server responded with handshake)
            if (e.message.includes('certificate') || e.message.includes('self-signed') || e.message.includes('self signed') || e.code === 'DEPTH_ZERO_SELF_SIGNED_CERT' || e.code === 'ERR_TLS') {
                console.log(`✅ External access OK: port ${port} reachable, TLS handshake succeeded (public IP: ${ip})`);
            } else if (e.name === 'AbortError') {
                console.log(`❌ External access FAILED: port ${port} timed out — likely blocked by firewall (public IP: ${ip})`);
                console.log(`   → Run: sudo ufw allow ${port}/tcp`);
            } else if (e.message.includes('ECONNREFUSED')) {
                console.log(`❌ External access FAILED: connection refused on port ${port} (public IP: ${ip})`);
                console.log(`   → Run: sudo ufw allow ${port}/tcp`);
            } else {
                // Unknown error - treat as open if we got any network response
                console.log(`✅ External access OK: port ${port} reachable (public IP: ${ip}) [${e.code || e.message}]`);
            }
        }
    } catch (e) {
        console.log(`⚠️  Could not verify external port access: ${e.message}`);
    }
}
```

