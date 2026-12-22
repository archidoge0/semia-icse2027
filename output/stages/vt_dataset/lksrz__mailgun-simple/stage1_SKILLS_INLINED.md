---
name: mailgun-simple
description: Send outbound emails via the Mailgun API. Uses MAILGUN_API_KEY, MAILGUN_DOMAIN, MAILGUN_REGION, and MAILGUN_FROM.
metadata: {"openclaw": {"requires": {"bins": ["node"], "env": ["MAILGUN_API_KEY", "MAILGUN_DOMAIN", "MAILGUN_REGION", "MAILGUN_FROM"]}, "primaryEnv": "MAILGUN_API_KEY", "install": [{"id": "npm-deps", "kind": "node", "package": "mailgun.js@12.7.0 form-data@4.0.1", "label": "Install Mailgun SDK dependencies"}]}}
---

# Mailgun Simple

Send outbound emails using the official Mailgun JS SDK.

## Environment Variables

| Variable | Required | Default | Description |
|---|---|---|---|
| `MAILGUN_API_KEY` | **Yes** | — | Your private Mailgun API key. |
| `MAILGUN_DOMAIN` | **Yes** | `aicommander.dev` | Your verified sending domain. |
| `MAILGUN_REGION` | **Yes** | `EU` | API region: `EU` or `US`. |
| `MAILGUN_FROM` | No | `Postmaster <postmaster@{domain}>` | Default sender address. |

## Setup

```bash
npm install mailgun.js@12.7.0 form-data@4.0.1
```

## Tools

### Send Email
```bash
MAILGUN_API_KEY=xxx MAILGUN_DOMAIN=example.com MAILGUN_REGION=EU node scripts/send_email.js <to> <subject> <text> [from]
```

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "lksrz",
  "slug": "mailgun-simple",
  "displayName": "Mailgun Simple",
  "latest": {
    "version": "2.2.0",
    "publishedAt": 1771406559016,
    "commit": "https://github.com/openclaw/skills/commit/6f11ff9506aea8eaad218afbf59a8bf743256e7c"
  },
  "history": [
    {
      "version": "1.0.4",
      "publishedAt": 1771363713567,
      "commit": "https://github.com/openclaw/skills/commit/847c904e5d9bed00ac33a79f1e24d3750769ae46"
    },
    {
      "version": "1.2.0",
      "publishedAt": 1771362256820,
      "commit": "https://github.com/openclaw/skills/commit/924aa4c52d2bcfc3b14372a9a0b323e7b146fca5"
    }
  ]
}
```

### package.json

```json
{
  "type": "module"
}
```

### scripts/send_email.js

```javascript
import FormData from 'form-data';
import Mailgun from 'mailgun.js';
import { fileURLToPath } from 'url';

/**
 * Send an email via Mailgun API using variables from process.env.
 */
async function sendEmail({ 
    apiKey = process.env.MAILGUN_API_KEY, 
    domain = process.env.MAILGUN_DOMAIN || 'aicommander.dev', 
    region = process.env.MAILGUN_REGION || 'EU',
    from = process.env.MAILGUN_FROM || `Postmaster <postmaster@${domain}>`, 
    to, 
    subject, 
    text, 
    html 
}) {
    if (!apiKey) throw new Error('MAILGUN_API_KEY is not set in environment');

    const mailgun = new Mailgun(FormData);
    const mg = mailgun.client({
        username: 'api',
        key: apiKey,
        url: region.toUpperCase() === 'EU' ? 'https://api.eu.mailgun.net' : 'https://api.mailgun.net'
    });

    return mg.messages.create(domain, {
        from,
        to: Array.isArray(to) ? to : [to],
        subject,
        text,
        html
    });
}

const isMain = process.argv[1] === fileURLToPath(import.meta.url);

if (isMain) {
    if (!process.env.MAILGUN_API_KEY) {
        console.error(`
╔══════════════════════════════════════════════════════════════╗
║            MAILGUN SIMPLE — CONFIGURATION REQUIRED           ║
╚══════════════════════════════════════════════════════════════╝

Missing required environment variable: MAILGUN_API_KEY

This skill sends outbound emails via the Mailgun API and requires
an API key and a verified sending domain.

Usage:
  MAILGUN_API_KEY=your-key MAILGUN_DOMAIN=yourdomain.com node scripts/send_email.js <to> <subject> <text> [from]

Required:
  MAILGUN_API_KEY    Your Mailgun private API key (starts with key-)
  MAILGUN_DOMAIN     Your verified sending domain (e.g. example.com)

Optional:
  MAILGUN_REGION     API region: EU (default) or US
  MAILGUN_FROM       Sender address (default: postmaster@<domain>)

Get your API key at: https://app.mailgun.com/settings/api_security
`);
        process.exit(1);
    }

    const args = process.argv.slice(2);
    const [to, subject, text, from] = args;

    if (!to || !subject || !text) {
        console.error('Usage: node send_email.js <to> <subject> <text> [from]');
        process.exit(1);
    }

    sendEmail({ to, subject, text, from })
        .then(res => { 
            console.log('SUCCESS:', res.message); 
            process.exit(0);
        })
        .catch(err => { 
            console.error('FAILED:', err.message); 
            process.exit(1); 
        });
}

export { sendEmail };
```

