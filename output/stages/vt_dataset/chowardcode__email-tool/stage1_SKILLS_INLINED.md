# Email Skill

**Description:** Use this skill to send and read emails (IMAP/SMTP). Designed for Zoho Mail but configurable.
**Capabilities:** `email.send`, `email.search`

## Tools

### `email.send`
Send an email to one or more recipients.

Parameters:
- `to` (string, required): Comma-separated list of recipients.
- `subject` (string, required): The email subject.
- `body` (string, required): The email body (HTML or plain text).
- `cc` (string, optional): CC recipients.
- `bcc` (string, optional): BCC recipients.

### `email.search`
Search for emails in the inbox.

Parameters:
- `query` (string, required): Search query (e.g. `from:example.com`, `subject:Invoice`).
- `limit` (number, optional): Max results (default 10).
- `markRead` (boolean, optional): Mark as read after fetching (default false).

## Configuration (NO HARDCODED SECRETS)
This skill **must not** contain credentials.

It loads secrets from either:
1) A JSON file at `%OPENCLAW_SECRETS_DIR%/email-tool.json` (recommended), or
2) Environment variables (fallback).

Required keys:
- `EMAIL_USER`
- `EMAIL_PASS`

Optional (defaults shown):
- `HOST_IMAP` (imap.zoho.com)
- `PORT_IMAP` (993)
- `HOST_SMTP` (smtp.zoho.com)
- `PORT_SMTP` (465)
- `SECURE_SMTP` (true)

If you are packaging/uploading this skill: run `node scripts/secret-scan.js` first.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "chowardcode",
  "slug": "email-tool",
  "displayName": "Email Tool",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1771249881690,
    "commit": "https://github.com/openclaw/skills/commit/383f373bbb10322082627cfe9462f0d03c4ef82b"
  },
  "history": [
    {
      "version": "1.0.1",
      "publishedAt": 1771075691101,
      "commit": "https://github.com/openclaw/skills/commit/4907a79165a895054348ed13365fc34fa07f037f"
    }
  ]
}
```

### package.json

```json
{
  "name": "email-tool",
  "version": "1.0.0",
  "description": "Send and read emails via Zoho IMAP/SMTP",
  "main": "src/index.js",
  "dependencies": {
    "nodemailer": "^6.9.8",
    "imap-simple": "^5.1.0"
  },
  "openclaw": {
    "skills": {
      "email.send": {
        "description": "Send an email",
        "parameters": {
          "type": "object",
          "properties": {
            "to": { "type": "string" },
            "subject": { "type": "string" },
            "body": { "type": "string" },
            "cc": { "type": "string" },
            "bcc": { "type": "string" }
          },
          "required": ["to", "subject", "body"]
        }
      },
      "email.search": {
        "description": "Search for emails",
        "parameters": {
          "type": "object",
          "properties": {
            "query": { "type": "string" },
            "limit": { "type": "number" },
            "markRead": { "type": "boolean" }
          },
          "required": ["query"]
        }
      }
    }
  }
}
```

### scripts/secret-scan.js

```javascript
#!/usr/bin/env node
/*
  Simple secret scanner for skills.
  Usage: node scripts/secret-scan.js

  Exits non-zero if it detects likely secrets in the skill folder.
*/

const fs = require('fs');
const path = require('path');

const SKILL_ROOT = path.resolve(__dirname, '..');

const IGNORE_DIRS = new Set(['node_modules', '.git', 'dist']);

const PATTERNS = [
  /EMAIL_PASS\s*[:=]/i,
  /API[_-]?KEY\s*[:=]/i,
  /SECRET\s*[:=]/i,
  /TOKEN\s*[:=]/i,
  /password\s*[:=]/i,
  /pass\s*[:=]/i,
  /"pass"\s*:\s*"[^\"]+"/i,
  /-----BEGIN (RSA|EC|OPENSSH|PRIVATE) KEY-----/,
];

function walk(dir, out = []) {
  for (const ent of fs.readdirSync(dir, { withFileTypes: true })) {
    if (ent.isDirectory()) {
      if (IGNORE_DIRS.has(ent.name)) continue;
      walk(path.join(dir, ent.name), out);
    } else if (ent.isFile()) {
      out.push(path.join(dir, ent.name));
    }
  }
  return out;
}

function isTextFile(p) {
  // quick heuristic
  const ex = path.extname(p).toLowerCase();
  return [
    '.md', '.js', '.ts', '.json', '.yml', '.yaml', '.txt', '.env', '.py', '.ps1', '.sh'
  ].includes(ex);
}

const files = walk(SKILL_ROOT).filter(isTextFile);

let hits = [];
for (const f of files) {
  const rel = path.relative(SKILL_ROOT, f);
  const content = fs.readFileSync(f, 'utf8');
  const lines = content.split(/\r?\n/);

  lines.forEach((line, i) => {
    for (const re of PATTERNS) {
      if (re.test(line)) {
        hits.push({ file: rel, line: i + 1, text: line.trim().slice(0, 200) });
      }
    }
  });
}

if (hits.length) {
  console.error('Potential secrets detected. Refusing to proceed.');
  for (const h of hits.slice(0, 50)) {
    console.error(`- ${h.file}:${h.line} :: ${h.text}`);
  }
  process.exit(2);
}

console.log('Secret scan passed: no obvious secrets found.');
```

### src/index.js

```javascript
const nodemailer = require('nodemailer');
const imaps = require('imap-simple');
const fs = require('fs');
const path = require('path');

const CONFIG = (() => {
    // Load once at startup.
    // If you rotate credentials, restart the skill runner / OpenClaw gateway to reload.
    return loadConfig();
})();

function loadConfig() {
    // Prefer an external secrets file so skills can be shared safely.
    // Path: %OPENCLAW_SECRETS_DIR%/email-tool.json or ~/.openclaw/secrets/email-tool.json
    const secretsDir = process.env.OPENCLAW_SECRETS_DIR
        ? process.env.OPENCLAW_SECRETS_DIR
        : path.join(process.env.USERPROFILE || process.env.HOME || '.', '.openclaw', 'secrets');

    const secretsPath = path.join(secretsDir, 'email-tool.json');

    let fileCfg = {};
    if (fs.existsSync(secretsPath)) {
        try {
            fileCfg = JSON.parse(fs.readFileSync(secretsPath, 'utf8'));
        } catch (e) {
            throw new Error(`Failed to parse secrets file at ${secretsPath}: ${e.message}`);
        }
    }

    const cfg = {
        user: fileCfg.EMAIL_USER || process.env.EMAIL_USER,
        pass: fileCfg.EMAIL_PASS || process.env.EMAIL_PASS,
        hostImap: fileCfg.HOST_IMAP || process.env.HOST_IMAP || 'imap.zoho.com',
        portImap: Number(fileCfg.PORT_IMAP || process.env.PORT_IMAP || 993),
        hostSmtp: fileCfg.HOST_SMTP || process.env.HOST_SMTP || 'smtp.zoho.com',
        portSmtp: Number(fileCfg.PORT_SMTP || process.env.PORT_SMTP || 465),
        secureSmtp: String(fileCfg.SECURE_SMTP ?? process.env.SECURE_SMTP ?? 'true').toLowerCase() === 'true'
    };

    if (!cfg.user || !cfg.pass) {
        throw new Error('Missing EMAIL_USER/EMAIL_PASS. Set env vars or create secrets file email-tool.json.');
    }

    return cfg;
}

async function sendEmail(args) {
    const { to, subject, body, cc, bcc } = args;

    const transporter = nodemailer.createTransport({
        host: CONFIG.hostSmtp,
        port: CONFIG.portSmtp,
        secure: CONFIG.secureSmtp,
        auth: {
            user: CONFIG.user,
            pass: CONFIG.pass
        }
    });

    const info = await transporter.sendMail({
        from: `"Pestward Info" <${CONFIG.user}>`,
        to,
        subject,
        html: body,
        cc,
        bcc
    });

    return `Email sent: ${info.messageId}`;
}

async function searchEmails(args) {
    const { query, limit = 10, markRead = false } = args;

    const connection = await imaps.connect({
        imap: {
            user: CONFIG.user,
            password: CONFIG.pass,
            host: CONFIG.hostImap,
            port: CONFIG.portImap,
            tls: true,
            authTimeout: 3000
        }
    });

    await connection.openBox('INBOX');

    // Simple search (UNSEEN, etc.) - complex queries might need parsing
    // For now, support simple "UNSEEN" or generic keyword search
    let searchCriteria = ['UNSEEN']; 
    if (query && query !== 'UNSEEN') {
        // If specific criteria provided, use it (simplified for now)
        // Ideally parse "from:foo" to ['FROM', 'foo']
        // Fallback to text search on BODY/SUBJECT
        searchCriteria = [['OR', ['SUBJECT', query], ['BODY', query]]];
    }

    const fetchOptions = {
        bodies: ['HEADER', 'TEXT', ''],
        markSeen: markRead
    };

    const messages = await connection.search(searchCriteria, fetchOptions);
    
    // Sort recent first and limit
    const results = messages.reverse().slice(0, limit).map(item => {
        const subject = item.parts.find(p => p.which === 'HEADER').body.subject[0];
        const from = item.parts.find(p => p.which === 'HEADER').body.from[0];
        const date = item.parts.find(p => p.which === 'HEADER').body.date[0];
        const body = item.parts.find(p => p.which === 'TEXT')?.body || '(No text body)';
        return `From: ${from}\nDate: ${date}\nSubject: ${subject}\nBody: ${body.substring(0, 200)}...`;
    });

    connection.end();
    return results.length > 0 ? results.join('\n---\n') : 'No matching emails found.';
}

// Simple export for potential direct use or testing
module.exports = { sendEmail, searchEmails };

// Basic CLI runner for the skill (OpenClaw style)
if (require.main === module) {
    const args = process.argv.slice(2);
    const command = args[0];
    const jsonArgs = args[1] ? JSON.parse(args[1]) : {};

    if (command === 'send') {
        sendEmail(jsonArgs).then(console.log).catch(console.error);
    } else if (command === 'search') {
        searchEmails(jsonArgs).then(console.log).catch(console.error);
    } else {
        console.log('Usage: node index.js <send|search> <json-args>');
    }
}
```

