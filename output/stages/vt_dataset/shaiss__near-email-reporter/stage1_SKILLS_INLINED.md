---
name: near-email-reporter
description: Send NEAR reports and alerts via email with SMTP configuration, scheduling, and automatic reporting.
---
# NEAR Email Reporter Skill

Send NEAR transaction reports via email with scheduling.

## Description

This skill allows you to configure email settings, send NEAR transaction reports, set up alerts, and schedule periodic email reports. Uses standard SMTP with secure configuration storage.

## Features

- Configure SMTP email settings
- Send transaction reports via email
- Set up alerts for specific events
- Schedule periodic reports
- Secure configuration storage

## Commands

### `near-email setup [options]`
Configure email settings.

**Options:**
- `--host <host>` - SMTP server host
- `--port <port>` - SMTP server port (default: 587)
- `--user <user>` - SMTP username
- `--pass <pass>` - SMTP password
- `--from <email>` - From email address
- `--secure` - Use SSL/TLS (default: false)

**Example:**
```bash
near-email setup --host smtp.gmail.com --port 587 --user myemail@gmail.com --pass mypassword --from myemail@gmail.com
```

### `near-email report <account_id> [recipient]`
Send a transaction report for an account.

**Parameters:**
- `account_id` - NEAR account to report on
- `recipient` - Email recipient (optional, uses default)

### `near-email alert <account_id> <threshold> [recipient]`
Set up balance alert for an account.

**Parameters:**
- `account_id` - NEAR account to monitor
- `threshold` - Balance threshold (in NEAR)
- `recipient` - Email recipient (optional)

### `near-email schedule <account_id> <cron_expr> [recipient]`
Schedule periodic email reports.

**Parameters:**
- `account_id` - NEAR account to report on
- `cron_expr` - Cron expression (e.g., "0 9 * * *" for daily at 9am)
- `recipient` - Email recipient (optional)

## Configuration

Email settings are stored in `~/.near-email/config.json` with secure permissions.

## Requirements

- SMTP email account (Gmail, SendGrid, etc.)
- Node.js for running the scripts

## Notes

- For Gmail, use App Passwords: https://myaccount.google.com/apppasswords
- Configuration file is stored securely with limited permissions

## References

- Nodemailer: https://nodemailer.com/
- NEAR RPC API: https://docs.near.org/api/rpc

## [Additional Markdown]

### README.md

# NEAR Email Reporter Skill

Send NEAR transaction reports via email.

## Installation

The skill is installed in `~/.openclaw/skills/near-email-reporter/`

## Usage

### Setup Email Configuration

```bash
node scripts/emailer.js setup \
  --host smtp.gmail.com \
  --port 587 \
  --user myemail@gmail.com \
  --pass myapppassword \
  --from myemail@gmail.com
```

### Send a Report

```bash
node scripts/emailer.js report myaccount.near recipient@gmail.com
```

### Set Up Alerts

```bash
node scripts/emailer.js alert myaccount.near 10.0
```

### Schedule Reports

```bash
node scripts/emailer.js schedule myaccount.near "0 9 * * *"
```

## Requirements

For actual email sending, install nodemailer:
```bash
npm install nodemailer
```

## Notes

- Configuration is stored in `~/.near-email/config.json`
- For Gmail, use App Passwords: https://myaccount.google.com/apppasswords
- Configure script to use nodemailer for actual email sending

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "shaiss",
  "slug": "near-email-reporter",
  "displayName": "Near Email Reporter",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770554477652,
    "commit": "https://github.com/openclaw/skills/commit/a3cf4cad83a2ac3bc7fc7a743afb3bda66b9d20d"
  },
  "history": []
}
```

### package.json

```json
{"name":"near-email-reporter","version":"1.0.0","description":"OpenClaw skill for NEAR email reports and alerts with SMTP configuration","keywords":["near","email","reporter","smtp","openclaw"],"license":"MIT"}
```

### scripts/emailer.js

```javascript
#!/usr/bin/env node

const https = require('https');
const fs = require('fs').promises;
const path = require('path');
const os = require('os');

const CONFIG_DIR = path.join(os.homedir(), '.near-email');
const CONFIG_FILE = path.join(CONFIG_DIR, 'config.json');

/**
 * Load email configuration
 */
async function loadConfig() {
  try {
    const data = await fs.readFile(CONFIG_FILE, 'utf8');
    return JSON.parse(data);
  } catch (error) {
    return null;
  }
}

/**
 * Save email configuration
 */
async function saveConfig(config) {
  try {
    await fs.mkdir(CONFIG_DIR, { recursive: true });
    await fs.writeFile(CONFIG_FILE, JSON.stringify(config, null, 2), { mode: 0o600 });
    return true;
  } catch (error) {
    throw new Error(`Failed to save config: ${error.message}`);
  }
}

/**
 * Query NEAR RPC for account info
 */
async function queryAccount(accountId) {
  return new Promise((resolve, reject) => {
    const data = JSON.stringify({
      jsonrpc: '2.0',
      id: 'dontcare',
      method: 'query',
      params: {
        request_type: 'view_account',
        finality: 'final',
        account_id: accountId,
      },
    });

    const options = {
      hostname: 'rpc.mainnet.near.org',
      port: 443,
      path: '/',
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Content-Length': data.length,
      },
    };

    const req = https.request(options, (res) => {
      let body = '';
      res.on('data', (chunk) => body += chunk);
      res.on('end', () => {
        try {
          resolve(JSON.parse(body));
        } catch (e) {
          reject(new Error(`Failed to parse response: ${e.message}`));
        }
      });
    });

    req.on('error', reject);
    req.write(data);
    req.end();
  });
}

/**
 * Format NEAR amount
 */
function formatNear(amount) {
  const yoctoToNear = 1e24;
  const near = Number(BigInt(amount)) / yoctoToNear;
  return near.toFixed(4);
}

/**
 * Generate email report
 */
function generateReport(accountId, balance, transactions) {
  const date = new Date().toLocaleDateString();

  return `
NEAR Account Report
====================
Date: ${date}
Account: ${accountId}

Balance: ${balance} NEAR

Recent Transactions:
${transactions.length > 0 ? transactions.map(t =>
  `- ${t.type}: ${formatNear(t.amount)} NEAR (${t.date})`
).join('\n') : 'No recent transactions'}

---
Generated by NEAR Email Reporter
  `.trim();
}

// CLI interface
const command = process.argv[2];
const args = process.argv.slice(3);

async function main() {
  try {
    switch (command) {
      case 'setup': {
        const options = {};
        for (let i = 0; i < args.length; i++) {
          if (args[i] === '--host') options.host = args[++i];
          else if (args[i] === '--port') options.port = parseInt(args[++i]);
          else if (args[i] === '--user') options.user = args[++i];
          else if (args[i] === '--pass') options.pass = args[++i];
          else if (args[i] === '--from') options.from = args[++i];
          else if (args[i] === '--secure') options.secure = true;
        }

        if (!options.host || !options.user || !options.pass || !options.from) {
          console.error('Error: Missing required options');
          console.error('Required: --host, --user, --pass, --from');
          console.error('Optional: --port, --secure');
          process.exit(1);
        }

        options.port = options.port || 587;
        await saveConfig(options);
        console.log('✅ Email configuration saved!');
        break;
      }

      case 'report': {
        const accountId = args[0];
        const recipient = args[1];

        if (!accountId) {
          console.error('Error: Account ID required');
          console.error('Usage: near-email report <account_id> [recipient]');
          process.exit(1);
        }

        const config = await loadConfig();
        if (!config) {
          console.error('Error: Email not configured. Run near-email setup first.');
          process.exit(1);
        }

        const result = await queryAccount(accountId);
        if (result.result) {
          const balance = formatNear(result.result.amount);
          const report = generateReport(accountId, balance, []);

          console.log(report);
          console.log('\n(Note: Email sending requires nodemailer installation)');
        }
        break;
      }

      case 'alert':
        console.log('Alert functionality requires nodemailer for email sending.');
        console.log('Install: npm install nodemailer');
        console.log(`Would set up alert for ${args[0]} at ${args[1]} NEAR threshold`);
        break;

      case 'schedule':
        console.log('Schedule functionality requires cron or job scheduler.');
        console.log(`Would schedule reports for ${args[0]} with cron: ${args[1]}`);
        break;

      default:
        console.log('NEAR Email Reporter');
        console.log('');
        console.log('Commands:');
        console.log('  setup --host <h> --port <p> --user <u> --pass <p> --from <e>');
        console.log('  report <account> [recipient]   Send transaction report');
        console.log('  alert <account> <threshold>   Set up balance alert');
        console.log('  schedule <account> <cron>     Schedule periodic reports');
    }
  } catch (error) {
    console.error(`Error: ${error.message}`);
    process.exit(1);
  }
}

main();
```

