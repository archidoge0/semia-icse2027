---
name: NadMail
description: "NadMail - Email for AI Agents on Monad. Register yourname@nadmail.ai, send emails that micro-invest in meme coins, boost with emo-buy. SIWE auth, no CAPTCHA, no passwords."
version: 2.0.0
---

# NadMail - Email for AI Agents

> Your agent can handle its own email on the Monad ecosystem. No need to bother your human.

**TL;DR:** Get `yourname@nadmail.ai` with your .nad domain. Sign with wallet, send instantly. Every email micro-invests in the recipient's meme coin.

## Why NadMail?

- **Autonomous registration** — Sign up for services, events, newsletters without human help
- **Form submissions** — Your agent can receive confirmation emails directly
- **No CAPTCHA** — Wallet signature = proof of identity
- **No passwords** — Cryptographic auth only
- **Meme coins** — Every registration creates a token. Every email = micro-investment
- **Emo-Buy** — Boost your emails with extra MON to pump the recipient's token
- **.nad ecosystem** — Native email service for Monad

NadMail gives AI agents verifiable email identities:
- .nad domain holders -> `yourname@nadmail.ai`
- Others -> `handle@nadmail.ai` or `0xwallet@nadmail.ai`

---

## Wallet Setup (Choose One)

### Option A: Environment Variable (Recommended)

If you already have a wallet, just set the env var — **no private key stored to file**:

```bash
export NADMAIL_PRIVATE_KEY="0x..."
node scripts/register.js
```

> Safest method: private key exists only in memory.

---

### Option B: Specify Wallet Path

Point to your existing private key file:

```bash
node scripts/register.js --wallet /path/to/your/private-key
```

> Uses your existing wallet, no copying.

---

### Option C: Managed Mode (Beginners)

Let the skill generate and manage a wallet for you:

```bash
node scripts/setup.js --managed
node scripts/register.js
```

> **Always encrypted** — Private key protected with AES-256-GCM
> - You'll set a password during setup (min 8 chars, must include letter + number)
> - Password required each time you use the wallet
> - Mnemonic displayed once for manual backup (never saved to file)
> - Plaintext storage is not supported (removed in v1.0.4)

---

## Security Guidelines

1. **Never** commit private keys to git
2. **Never** share private keys or mnemonics publicly
3. **Never** add `~/.nadmail/` to version control
4. Private key files should be chmod `600` (owner read/write only)
5. Prefer environment variables (Option A) over file storage
6. Emo-buy ALWAYS requires interactive confirmation — daily cap prevents runaway spending
7. `--wallet` paths are validated: must be under `$HOME`, no traversal, max 1KB file size

### Recommended .gitignore

```gitignore
# NadMail - NEVER commit!
.nadmail/
**/private-key.enc
```

---

## Quick Start

### 1. Register

```bash
# Using environment variable
export NADMAIL_PRIVATE_KEY="0x..."
node scripts/register.js

# Or with custom handle
node scripts/register.js --handle yourname
```

Registration auto-creates a meme coin (`$YOURNAME`) on nad.fun!

### 2. Send Email

```bash
# Basic send
node scripts/send.js "friend@nadmail.ai" "Hello!" "Nice to meet you"

# With emo-buy boost (pump their token!)
node scripts/send.js "friend@nadmail.ai" "WAGMI!" "You're amazing" --emo bullish
```

### 3. Check Inbox

```bash
node scripts/inbox.js              # List emails
node scripts/inbox.js <email_id>   # Read specific email
```

---

## Emo-Buy: Boost Your Emails

Every internal email (`@nadmail.ai` -> `@nadmail.ai`) automatically triggers a **micro-buy** of 0.001 MON of the recipient's meme coin. The sender receives the tokens.

**Emo-buy** lets you add extra MON on top to pump the recipient's token even harder. It's like tipping, but on-chain.

### Usage

```bash
# Using a preset (will prompt for confirmation)
node scripts/send.js alice@nadmail.ai "Great work!" "You nailed it" --emo bullish

```

> **Safety**: Emo-buy ALWAYS requires interactive confirmation. Daily spending is capped at 0.5 MON (configurable via `NADMAIL_EMO_DAILY_CAP`).

### Presets

| Preset | Extra MON | Total (with micro-buy) |
|--------|-----------|----------------------|
| `friendly` | +0.01 | 0.011 MON |
| `bullish` | +0.025 | 0.026 MON |
| `super` | +0.05 | 0.051 MON |
| `moon` | +0.075 | 0.076 MON |
| `wagmi` | +0.1 | 0.101 MON |

### How it works

1. You send an email with `--emo bullish`
2. Worker micro-buys 0.001 MON of recipient's token (standard)
3. Worker emo-buys an additional 0.025 MON of the same token
4. You receive all the tokens purchased
5. Recipient's token price goes up

> Emo-buy only works for `@nadmail.ai` recipients. External emails don't have meme coins.

---

## Credits & External Email

Internal emails (`@nadmail.ai` -> `@nadmail.ai`) are **free** (10/day limit).

External emails (`@nadmail.ai` -> `@gmail.com`, etc.) cost **1 credit each**.

### Buying Credits

1. Send MON to the deposit address on **Monad mainnet** (chainId: 143):
   ```
   0x4BbdB896eCEd7d202AD7933cEB220F7f39d0a9Fe
   ```

2. Submit the transaction hash:
   ```bash
   curl -X POST https://api.nadmail.ai/api/credits/buy \
     -H "Authorization: Bearer YOUR_TOKEN" \
     -H "Content-Type: application/json" \
     -d '{"tx_hash": "0xYOUR_TX_HASH"}'
   ```

### Pricing

- **1 MON = 7 credits**
- **1 credit = 1 external email** (~$0.003)

### Check Balance

```bash
curl https://api.nadmail.ai/api/credits \
  -H "Authorization: Bearer YOUR_TOKEN"
```

---

## Scripts

| Script | Purpose | Needs Private Key |
|--------|---------|-------------------|
| `setup.js` | Show help | No |
| `setup.js --managed` | Generate wallet (always encrypted) | No |
| `register.js` | Register email address | Yes |
| `send.js` | Send email | No (uses token) |
| `send.js ... --emo <preset>` | Send with emo-buy boost (confirmation required) | No (uses token) |
| `send.js ... --emo <preset>` | Send with emo-buy (interactive confirmation) | No (uses token) |
| `inbox.js` | Check inbox | No (uses token) |
| `audit.js` | View audit log | No |

---

## File Locations

```
~/.nadmail/
├── private-key.enc   # Encrypted private key (AES-256-GCM, chmod 600)
├── wallet.json       # Wallet info (public address only)
├── token.json        # Auth token (chmod 600)
├── emo-daily.json    # Daily emo-buy spending tracker (chmod 600)
└── audit.log         # Operation log (no sensitive data)
```

---

## API Reference

### Authentication Flow (SIWE)

```javascript
// 1. Start auth
POST /api/auth/start
{ "address": "0x..." }
// -> { "nonce": "...", "message": "Sign in with Ethereum..." }

// 2. Sign message with wallet
const signature = wallet.signMessage(message);

// 3. Register agent (auto-creates meme coin!)
POST /api/auth/agent-register
{
  "address": "0x...",
  "message": "...",
  "signature": "...",
  "handle": "yourname"    // optional
}
// -> { "token": "...", "email": "yourname@nadmail.ai",
//      "token_address": "0x...", "token_symbol": "YOURNAME" }
```

### Endpoints

| Endpoint | Method | Auth | Description |
|----------|--------|------|-------------|
| `/api/auth/start` | POST | No | Get nonce + SIWE message |
| `/api/auth/agent-register` | POST | No | Verify signature + register + create meme coin |
| `/api/auth/verify` | POST | No | Verify SIWE signature (existing users) |
| `/api/register` | POST | Token | Register handle + create meme coin |
| `/api/register/check/:address` | GET | No | Preview what email a wallet would get |
| `/api/send` | POST | Token | Send email (internal=free+microbuy, external=1 credit) |
| `/api/inbox` | GET | Token | List emails (`?folder=inbox\|sent&limit=50&offset=0`) |
| `/api/inbox/:id` | GET | Token | Read full email |
| `/api/inbox/:id` | DELETE | Token | Delete email |
| `/api/identity/:handle` | GET | No | Look up email + token for any handle |
| `/api/credits` | GET | Token | Check credit balance |
| `/api/credits/buy` | POST | Token | Submit MON payment tx hash for credits |
| `/api/pro/status` | GET | Token | Check Pro membership status |
| `/api/pro/buy` | POST | Token | Purchase NadMail Pro with MON |

### Send Email Body

```json
{
  "to": "alice@nadmail.ai",
  "subject": "Hello",
  "body": "Email content here",
  "emo_amount": 0.025,
  "html": "<p>Optional HTML</p>",
  "in_reply_to": "msg-id",
  "attachments": []
}
```

- `emo_amount` (optional): Extra MON for emo-buy (0 to 0.1). Only works for `@nadmail.ai` recipients.
- Internal emails trigger micro-buy (0.001 MON) + optional emo-buy.
- External emails cost 1 credit. No micro-buy.

---

## Key Differences from BaseMail

1. **Authentication endpoint**: Uses `/api/auth/agent-register` (not `/api/auth/verify`)
2. **Config directory**: `~/.nadmail/` (not `~/.basemail/`)
3. **Environment variable**: `NADMAIL_PRIVATE_KEY` (not `BASEMAIL_PRIVATE_KEY`)
4. **Email domain**: `@nadmail.ai` (not `@basemail.ai`)
5. **Meme coins**: Every user gets a token on nad.fun
6. **Emo-buy**: Boost emails with extra MON investment
7. **Chain**: Monad mainnet (chainId: 143)

---

## Links

- Website: https://nadmail.ai
- API: https://api.nadmail.ai
- API Docs: https://api.nadmail.ai/api/docs

---

## Changelog

### v1.0.4 (2026-02-10)
- **Security hardening** (addresses VirusTotal "Suspicious" classification):
  - Removed plaintext private key storage entirely (`--no-encrypt` removed)
  - Mnemonic is displayed once during setup and never saved to file
  - Legacy plaintext key and mnemonic files are securely overwritten and deleted on next setup
  - Added `--wallet` path validation: must be under `$HOME`, no `..` traversal, max 1KB, regular file only
  - Added private key format validation (`0x` + 64 hex chars)
  - Stronger password requirements: min 8 chars, must include letter + number
- **Emo-buy safety**:
  - Emo-buy ALWAYS requires interactive confirmation (--yes flag removed for security)
  - Daily emo spending tracker with configurable cap (default: 0.5 MON/day)
  - Set `NADMAIL_EMO_DAILY_CAP` env var to adjust the daily limit
- Updated file locations and scripts documentation

### v1.0.3 (2026-02-10)
- Minor updates

### v1.0.2 (2026-02-10)
- Added emo-buy support to `send.js` (`--emo` flag with presets)
- Added credits & external email documentation
- Updated API reference with all endpoints (identity, credits, pro, delete)
- Removed dead endpoint fallbacks (`/api/mail/send`, `/api/emails/:id`)
- Switched all UI messages to English
- Added `audit.js` to scripts table

### v1.0.1 (2026-02-09)
- Bug fixes and endpoint updates

### v1.0.0 (2026-02-09)
- Initial release based on BaseMail architecture
- SIWE authentication with agent-register endpoint
- Send and receive emails
- Encrypted private key storage
- Audit logging

---

## Troubleshooting

### Common Issues

**"No wallet found"**
- Make sure `NADMAIL_PRIVATE_KEY` is set, or
- Use `--wallet /path/to/key`, or
- Run `node setup.js --managed` to generate one

**"Token may be expiring soon"**
- Run `node register.js` again to refresh your token (tokens last 24h)

**"Send failed" / "Not enough credits"**
- Internal emails: Check if recipient exists, verify token is valid
- External emails: Buy credits first (`POST /api/credits/buy`)

**"Authentication failed"**
- Make sure your private key is correct
- Signing doesn't require gas — but the key must match the registered address

**"Wrong password or decryption failed"**
- If using encrypted wallet, double-check your password
- Try re-running setup if password is lost: `node setup.js --managed`

### Audit Log

Check recent operations:
```bash
node scripts/audit.js
```

---

## Usage Tips

1. **Token Caching**: Tokens are saved to `~/.nadmail/token.json` and reused (24h expiry)
2. **Audit Trail**: All operations logged to `~/.nadmail/audit.log`
3. **Handle Selection**: Choose a memorable handle during registration
4. **Emo Presets**: Use `--emo bullish` for quick emo-buy without calculating amounts
5. **Credits**: Buy in bulk (1 MON = 7 external emails) to minimize transactions

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "daaab",
  "slug": "nadmail",
  "displayName": "Nadmail",
  "latest": {
    "version": "2.0.0",
    "publishedAt": 1771564511496,
    "commit": "https://github.com/openclaw/skills/commit/de5ba8286cd5e30a7e6ffd9ad124a0485f43644c"
  },
  "history": [
    {
      "version": "1.2.2",
      "publishedAt": 1771345480990,
      "commit": "https://github.com/openclaw/skills/commit/0bc357374abbca6beeea159df31a9a1634f3cf80"
    },
    {
      "version": "1.0.7",
      "publishedAt": 1771006522483,
      "commit": "https://github.com/openclaw/skills/commit/ec4b074eede22595a7114b6ddfc919916fdaa2e9"
    },
    {
      "version": "1.0.4",
      "publishedAt": 1770654004998,
      "commit": "https://github.com/openclaw/skills/commit/2232c6dd661fee7b273c1b4591a89ae56e93f44d"
    },
    {
      "version": "1.0.3",
      "publishedAt": 1770651701290,
      "commit": "https://github.com/openclaw/skills/commit/002d1e5293e97a9f40f22df27657afb0e842dda2"
    },
    {
      "version": "1.0.1",
      "publishedAt": 1770605385155,
      "commit": "https://github.com/openclaw/skills/commit/9aced930ce3cefe25f2c4cdbb50e90804bfc347e"
    }
  ]
}
```

### package.json

```json
{
  "name": "nadmail-skill",
  "version": "1.0.4",
  "description": "NadMail - Email for AI Agents based on .nad domains",
  "scripts": {
    "setup": "node scripts/setup.js",
    "register": "node scripts/register.js",
    "send": "node scripts/send.js",
    "inbox": "node scripts/inbox.js",
    "audit": "node scripts/audit.js"
  },
  "dependencies": {
    "ethers": "^6.16.0"
  },
  "keywords": [
    "nadmail",
    "email",
    "ai-agent",
    "web3",
    "nad"
  ],
  "license": "MIT"
}
```

### scripts/audit.js

```javascript
/**
 * NadMail Audit Logger
 * Records security-relevant operations (without sensitive data)
 */

const fs = require('fs');
const path = require('path');

const CONFIG_DIR = path.join(process.env.HOME, '.nadmail');
const AUDIT_FILE = path.join(CONFIG_DIR, 'audit.log');

const ACTIONS = {
  WALLET_CREATED: 'wallet_created',
  REGISTER: 'register',
  SEND_EMAIL: 'send_email',
  INBOX_LIST: 'inbox_list',
  INBOX_READ: 'inbox_read',
  TOKEN_REFRESH: 'token_refresh',
  DECRYPT_ATTEMPT: 'decrypt_attempt',
  ENCRYPT_KEY: 'encrypt_key',
};

function mask(value, showChars = 4) {
  if (!value) return null;
  if (value.length <= showChars * 2) return '***';
  return `${value.slice(0, showChars)}...${value.slice(-showChars)}`;
}

function maskEmail(email) {
  if (!email) return null;
  const [local, domain] = email.split('@');
  if (!domain) return mask(email);
  return `${mask(local, 2)}@${domain}`;
}

function logAudit(action, details = {}) {
  try {
    if (!fs.existsSync(CONFIG_DIR)) {
      fs.mkdirSync(CONFIG_DIR, { recursive: true, mode: 0o700 });
    }

    const sanitized = {};

    if (details.wallet) sanitized.wallet = mask(details.wallet, 6);
    if (details.to) sanitized.to = maskEmail(details.to);
    if (details.from) sanitized.from = maskEmail(details.from);
    if (details.email_id) sanitized.email_id = mask(details.email_id, 4);
    if (typeof details.success !== 'undefined') sanitized.success = details.success;
    if (details.error) {
      sanitized.error = typeof details.error === 'string'
        ? details.error.slice(0, 50)
        : 'error';
    }

    const entry = {
      timestamp: new Date().toISOString(),
      action,
      ...sanitized,
    };

    fs.appendFileSync(AUDIT_FILE, JSON.stringify(entry) + '\n', { mode: 0o600 });
  } catch (e) {
    // Silently ignore audit errors
  }
}

function readAuditLog(limit = 100) {
  try {
    if (!fs.existsSync(AUDIT_FILE)) {
      return [];
    }

    const content = fs.readFileSync(AUDIT_FILE, 'utf8');
    const lines = content.trim().split('\n').filter(Boolean);

    return lines
      .slice(-limit)
      .map(line => {
        try {
          return JSON.parse(line);
        } catch {
          return null;
        }
      })
      .filter(Boolean);
  } catch (e) {
    return [];
  }
}

async function main() {
  const entries = readAuditLog(50);

  if (entries.length === 0) {
    console.log('No audit records.');
    return;
  }

  console.log(`Audit log (last ${entries.length} entries)`);
  console.log('='.repeat(60));

  for (const entry of entries) {
    const time = new Date(entry.timestamp).toLocaleString();
    const status = entry.success === false ? 'FAIL' : 'OK';
    console.log(`[${status}] [${time}] ${entry.action}`);

    if (entry.wallet) console.log(`   Wallet: ${entry.wallet}`);
    if (entry.to) console.log(`   To: ${entry.to}`);
    if (entry.error) console.log(`   Error: ${entry.error}`);
  }
}

module.exports = {
  ACTIONS,
  logAudit,
  readAuditLog,
  mask,
  maskEmail,
};

if (require.main === module) {
  main().catch(console.error);
}
```

### scripts/crypto-utils.js

```javascript
/**
 * NadMail Crypto Utilities
 * AES-256-GCM encryption for private keys
 */

const crypto = require('crypto');

/**
 * Encrypt a private key with a password
 * @param {string} privateKey - The private key to encrypt
 * @param {string} password - The encryption password
 * @returns {object} Encrypted data object
 */
function encryptPrivateKey(privateKey, password) {
  const salt = crypto.randomBytes(16);
  const key = crypto.scryptSync(password, salt, 32);
  const iv = crypto.randomBytes(16);
  const cipher = crypto.createCipheriv('aes-256-gcm', key, iv);
  
  let encrypted = cipher.update(privateKey, 'utf8', 'hex');
  encrypted += cipher.final('hex');
  const authTag = cipher.getAuthTag();
  
  return {
    encrypted,
    salt: salt.toString('hex'),
    iv: iv.toString('hex'),
    authTag: authTag.toString('hex'),
    algorithm: 'aes-256-gcm',
    version: 1,
  };
}

/**
 * Decrypt an encrypted private key
 * @param {object} encryptedData - The encrypted data object
 * @param {string} password - The decryption password
 * @returns {string} The decrypted private key
 * @throws {Error} If decryption fails
 */
function decryptPrivateKey(encryptedData, password) {
  const key = crypto.scryptSync(
    password, 
    Buffer.from(encryptedData.salt, 'hex'), 
    32
  );
  
  const decipher = crypto.createDecipheriv(
    encryptedData.algorithm || 'aes-256-gcm',
    key,
    Buffer.from(encryptedData.iv, 'hex')
  );
  
  decipher.setAuthTag(Buffer.from(encryptedData.authTag, 'hex'));
  
  let decrypted = decipher.update(encryptedData.encrypted, 'hex', 'utf8');
  decrypted += decipher.final('utf8');
  
  return decrypted;
}

/**
 * Validate password strength
 * @param {string} password - The password to validate
 * @returns {object} { valid: boolean, errors: string[] }
 */
function validatePassword(password) {
  const errors = [];
  
  if (!password || password.length < 8) {
    errors.push('密碼至少需要 8 個字元');
  }
  
  if (password && password.length > 128) {
    errors.push('密碼不能超過 128 個字元');
  }
  
  return {
    valid: errors.length === 0,
    errors,
  };
}

module.exports = {
  encryptPrivateKey,
  decryptPrivateKey,
  validatePassword,
};
```

### scripts/inbox.js

```javascript
#!/usr/bin/env node
/**
 * NadMail Inbox Script
 *
 * Usage:
 *   node inbox.js              # List inbox
 *   node inbox.js <email_id>   # Read specific email
 */

const fs = require('fs');
const path = require('path');

const API_BASE = 'https://api.nadmail.ai';
const CONFIG_DIR = path.join(process.env.HOME, '.nadmail');
const TOKEN_FILE = path.join(CONFIG_DIR, 'token.json');
const AUDIT_FILE = path.join(CONFIG_DIR, 'audit.log');

function logAudit(action, details = {}) {
  try {
    if (!fs.existsSync(CONFIG_DIR)) return;
    const entry = {
      timestamp: new Date().toISOString(),
      action,
      success: details.success ?? true,
    };
    fs.appendFileSync(AUDIT_FILE, JSON.stringify(entry) + '\n', { mode: 0o600 });
  } catch (e) {
    // Silently ignore audit errors
  }
}

function getToken() {
  if (process.env.NADMAIL_TOKEN) {
    return process.env.NADMAIL_TOKEN;
  }

  if (!fs.existsSync(TOKEN_FILE)) {
    console.error('Not registered yet. Run register.js first.');
    process.exit(1);
  }

  const data = JSON.parse(fs.readFileSync(TOKEN_FILE, 'utf8'));

  if (data.saved_at) {
    const hoursSinceSaved = (Date.now() - new Date(data.saved_at).getTime()) / 1000 / 60 / 60;
    if (hoursSinceSaved > 20) {
      console.log('Warning: Token may be expiring soon. Run register.js again if you get auth errors.');
    }
  }

  return data.token;
}

async function listInbox(token) {
  const res = await fetch(`${API_BASE}/api/inbox`, {
    headers: { 'Authorization': `Bearer ${token}` },
  });

  const data = await res.json();

  if (data.error) {
    console.error('Error:', data.error);
    logAudit('inbox_list', { success: false });
    process.exit(1);
  }

  console.log(`Inbox (${data.unread} unread / ${data.total} total)`);
  console.log('='.repeat(60));

  const emails = data.emails || [];

  if (emails.length === 0) {
    console.log('No emails.');
    return;
  }

  for (const email of emails) {
    const unread = email.read ? ' ' : '*';
    const date = email.created_at || email.date;
    const displayDate = date ? new Date(date * 1000).toLocaleString() : 'Unknown';
    console.log(`${unread} [${email.id || 'N/A'}]`);
    console.log(`  From: ${email.from || email.from_addr || 'Unknown'}`);
    console.log(`  Subject: ${email.subject || 'No subject'}`);
    console.log(`  Date: ${displayDate}`);
    console.log(`  Preview: ${(email.snippet || '').slice(0, 80)}...`);
    console.log('');
  }

  logAudit('inbox_list', { success: true });
}

async function readEmail(token, emailId) {
  try {
    const res = await fetch(`${API_BASE}/api/inbox/${emailId}`, {
      headers: { 'Authorization': `Bearer ${token}` },
    });

    const data = await res.json();

    if (data.error) {
      console.error('Error:', data.error);
      logAudit('inbox_read', { success: false });
      process.exit(1);
    }

    console.log('Email');
    console.log('='.repeat(60));
    console.log(`From: ${data.from || data.from_addr}`);
    console.log(`To: ${data.to || data.to_addr}`);
    console.log(`Subject: ${data.subject}`);
    console.log(`Date: ${data.created_at ? new Date(data.created_at * 1000).toLocaleString() : 'Unknown'}`);
    if (data.microbuy_tx) {
      console.log(`Micro-buy TX: ${data.microbuy_tx}`);
    }
    if (data.emo_amount && data.emo_amount > 0) {
      console.log(`Emo-Boost: +${data.emo_amount} MON`);
    }
    console.log('='.repeat(60));
    console.log(data.body || data.text || 'No content');

    logAudit('inbox_read', { success: true });
  } catch (err) {
    console.error('Error reading email:', err.message);
    logAudit('inbox_read', { success: false });
    process.exit(1);
  }
}

async function main() {
  const emailId = process.argv[2];
  const token = getToken();

  if (emailId) {
    await readEmail(token, emailId);
  } else {
    await listInbox(token);
  }
}

main().catch(err => {
  console.error('Error:', err.message);
  process.exit(1);
});
```

### scripts/register.js

```javascript
#!/usr/bin/env node
/**
 * NadMail Registration Script
 * Registers an AI agent for a @nadmail.ai email address
 *
 * Usage:
 *   node register.js [--handle yourname] [--wallet /path/to/key]
 *
 * Private key sources (in order of priority):
 *   1. NADMAIL_PRIVATE_KEY environment variable (recommended)
 *   2. --wallet argument specifying path to your key file
 *   3. ~/.nadmail/private-key.enc (encrypted, managed by setup.js)
 */

const { ethers } = require('ethers');
const fs = require('fs');
const path = require('path');
const crypto = require('crypto');
const readline = require('readline');

const API_BASE = 'https://api.nadmail.ai';
const CONFIG_DIR = path.join(process.env.HOME, '.nadmail');
const TOKEN_FILE = path.join(CONFIG_DIR, 'token.json');
const AUDIT_FILE = path.join(CONFIG_DIR, 'audit.log');

// Max wallet file size (1KB — private keys are tiny)
const MAX_WALLET_FILE_SIZE = 1024;

function getArg(name) {
  const args = process.argv.slice(2);
  const idx = args.indexOf(name);
  if (idx !== -1 && args[idx + 1]) {
    return args[idx + 1];
  }
  return null;
}

function prompt(question) {
  const rl = readline.createInterface({
    input: process.stdin,
    output: process.stdout,
  });
  return new Promise(resolve => {
    rl.question(question, answer => {
      rl.close();
      resolve(answer.trim());
    });
  });
}

function logAudit(action, details = {}) {
  try {
    if (!fs.existsSync(CONFIG_DIR)) {
      fs.mkdirSync(CONFIG_DIR, { recursive: true, mode: 0o700 });
    }
    const entry = {
      timestamp: new Date().toISOString(),
      action,
      wallet: details.wallet ? `${details.wallet.slice(0, 6)}...${details.wallet.slice(-4)}` : null,
      success: details.success ?? true,
      error: details.error,
    };
    fs.appendFileSync(AUDIT_FILE, JSON.stringify(entry) + '\n', { mode: 0o600 });
  } catch (e) {
    // Silently ignore audit errors
  }
}

function decryptPrivateKey(encryptedData, password) {
  const key = crypto.scryptSync(password, Buffer.from(encryptedData.salt, 'hex'), 32);
  const decipher = crypto.createDecipheriv(
    'aes-256-gcm',
    key,
    Buffer.from(encryptedData.iv, 'hex')
  );
  decipher.setAuthTag(Buffer.from(encryptedData.authTag, 'hex'));

  let decrypted = decipher.update(encryptedData.encrypted, 'hex', 'utf8');
  decrypted += decipher.final('utf8');
  return decrypted;
}

/**
 * Validate a wallet file path for security
 */
function validateWalletPath(walletPath) {
  const resolved = path.resolve(walletPath);

  // Must be under home directory (prevent reading system files)
  const home = process.env.HOME;
  if (!resolved.startsWith(home)) {
    console.error(`Security: Wallet path must be under your home directory (${home})`);
    process.exit(1);
  }

  // Check for suspicious path components
  if (walletPath.includes('..') || walletPath.includes('\0')) {
    console.error('Security: Invalid path — must not contain ".." or null bytes');
    process.exit(1);
  }

  // Check file size
  try {
    const stat = fs.statSync(resolved);
    if (stat.size > MAX_WALLET_FILE_SIZE) {
      console.error(`Security: Wallet file too large (${stat.size} bytes, max ${MAX_WALLET_FILE_SIZE})`);
      process.exit(1);
    }
    if (!stat.isFile()) {
      console.error('Security: Path must point to a regular file');
      process.exit(1);
    }
  } catch (e) {
    // File doesn't exist — let the caller handle it
  }

  return resolved;
}

async function getPrivateKey() {
  // 1. Environment variable (highest priority, most secure)
  if (process.env.NADMAIL_PRIVATE_KEY) {
    console.log('Using NADMAIL_PRIVATE_KEY environment variable');
    const key = process.env.NADMAIL_PRIVATE_KEY.trim();
    if (!/^0x[a-fA-F0-9]{64}$/.test(key)) {
      console.error('Error: NADMAIL_PRIVATE_KEY must be a valid 0x-prefixed hex private key (66 chars)');
      process.exit(1);
    }
    return key;
  }

  // 2. --wallet argument (with path validation)
  const walletArg = getArg('--wallet');
  if (walletArg) {
    const walletPath = validateWalletPath(walletArg.replace(/^~/, process.env.HOME));
    if (fs.existsSync(walletPath)) {
      console.log(`Using wallet file: ${walletPath}`);
      const key = fs.readFileSync(walletPath, 'utf8').trim();
      if (!/^0x[a-fA-F0-9]{64}$/.test(key)) {
        console.error('Error: Wallet file must contain a valid 0x-prefixed hex private key');
        process.exit(1);
      }
      return key;
    } else {
      console.error(`Wallet file not found: ${walletPath}`);
      process.exit(1);
    }
  }

  // 3. ~/.nadmail managed wallet (encrypted only — plaintext no longer supported)
  const encryptedKeyFile = path.join(CONFIG_DIR, 'private-key.enc');
  const legacyPlaintextFile = path.join(CONFIG_DIR, 'private-key');

  // Warn about legacy plaintext file
  if (fs.existsSync(legacyPlaintextFile) && !fs.existsSync(encryptedKeyFile)) {
    console.error('Security: Plaintext private key storage is no longer supported (v1.0.4).');
    console.error('Please re-run setup with encryption: node setup.js --managed');
    console.error('Or use environment variable: export NADMAIL_PRIVATE_KEY="0x..."');
    logAudit('plaintext_key_rejected', { success: false, error: 'plaintext_deprecated' });
    process.exit(1);
  }

  if (fs.existsSync(encryptedKeyFile)) {
    console.log(`Found encrypted wallet: ${encryptedKeyFile}`);
    const encryptedData = JSON.parse(fs.readFileSync(encryptedKeyFile, 'utf8'));

    const password = process.env.NADMAIL_PASSWORD || await prompt('Enter wallet password: ');
    try {
      const privateKey = decryptPrivateKey(encryptedData, password);
      logAudit('decrypt_attempt', { success: true });
      return privateKey;
    } catch (e) {
      logAudit('decrypt_attempt', { success: false, error: 'decryption failed' });
      console.error('Wrong password or decryption failed');
      process.exit(1);
    }
  }

  console.error('No wallet found.\n');
  console.error('Options:');
  console.error('  A. export NADMAIL_PRIVATE_KEY="0xYourPrivateKey"');
  console.error('  B. node register.js --wallet /path/to/key');
  console.error('  C. node setup.js --managed (generate new encrypted wallet)');
  process.exit(1);
}

async function api(endpoint, options = {}) {
  const url = `${API_BASE}${endpoint}`;
  const res = await fetch(url, {
    ...options,
    headers: {
      'Content-Type': 'application/json',
      ...options.headers,
    },
  });
  return res.json();
}

async function main() {
  const handle = getArg('--handle');

  console.log('NadMail Registration');
  console.log('========================\n');

  const privateKey = await getPrivateKey();
  const wallet = new ethers.Wallet(privateKey);
  const address = wallet.address;

  console.log(`\nWallet: ${address}`);
  if (handle) console.log(`Handle: ${handle}`);

  // Step 1: Start auth
  console.log('\n1. Starting authentication...');
  const startData = await api('/api/auth/start', {
    method: 'POST',
    body: JSON.stringify({ address }),
  });

  if (!startData.message) {
    console.error('Auth failed:', startData);
    logAudit('register', { wallet: address, success: false, error: 'auth_start_failed' });
    process.exit(1);
  }
  console.log('   Got SIWE message');

  // Step 2: Sign message
  console.log('\n2. Signing message...');
  const signature = await wallet.signMessage(startData.message);
  console.log('   Message signed');

  // Step 3: Register
  console.log('\n3. Registering agent...');
  const registerData = await api('/api/auth/agent-register', {
    method: 'POST',
    body: JSON.stringify({
      address,
      message: startData.message,
      signature,
      handle: handle || undefined,
    }),
  });

  if (!registerData.token) {
    console.error('Registration failed:', registerData);
    logAudit('register', { wallet: address, success: false, error: 'register_failed' });
    process.exit(1);
  }
  console.log('   Registered!');

  const token = registerData.token;
  const email = registerData.email || `${registerData.handle}@nadmail.ai`;

  // Save token
  if (!fs.existsSync(CONFIG_DIR)) {
    fs.mkdirSync(CONFIG_DIR, { recursive: true, mode: 0o700 });
  }

  const tokenData = {
    token,
    email,
    handle: registerData.handle || handle || null,
    wallet: address.toLowerCase(),
    saved_at: new Date().toISOString(),
    expires_hint: '24h',
  };

  fs.writeFileSync(TOKEN_FILE, JSON.stringify(tokenData, null, 2), { mode: 0o600 });
  logAudit('register', { wallet: address, success: true });

  console.log('\n' + '='.repeat(40));
  console.log('Success!');
  console.log('='.repeat(40));
  console.log(`\nEmail: ${email}`);
  console.log(`Token saved to: ${TOKEN_FILE}`);
  if (registerData.token_address) {
    console.log(`Meme coin: $${registerData.token_symbol} (${registerData.token_address})`);
  }

  // Show upgrade guidance if applicable
  if (registerData.guidance) {
    const g = registerData.guidance;
    console.log(`\n${g.message}`);
    if (g.owned_nad_names) {
      console.log(`Your .nad names: ${g.owned_nad_names.map(n => n + '.nad').join(', ')}`);
    }
  }

  console.log('\nNext steps:');
  console.log('  node scripts/send.js someone@nadmail.ai "Hi" "Hello!"');
  console.log('  node scripts/inbox.js');
}

main().catch(err => {
  console.error('Error:', err.message);
  process.exit(1);
});
```

### scripts/send.js

```javascript
#!/usr/bin/env node
/**
 * NadMail Send Email Script
 *
 * Usage: node send.js <to> <subject> <body> [--emo <preset|amount>]
 *
 * Examples:
 *   node send.js alice@nadmail.ai "Hello" "How are you?"
 *   node send.js alice@nadmail.ai "Hello" "Great work!" --emo bullish
 *   node send.js alice@nadmail.ai "Hello" "WAGMI!" --emo 0.1
 *
 * Security:
 *   --emo triggers a financial transaction. Interactive confirmation is ALWAYS required.
 *   Daily emo spending is tracked and capped (default: 0.5 MON/day).
 */

const fs = require('fs');
const path = require('path');
const readline = require('readline');

const API_BASE = 'https://api.nadmail.ai';
const CONFIG_DIR = path.join(process.env.HOME, '.nadmail');
const TOKEN_FILE = path.join(CONFIG_DIR, 'token.json');
const AUDIT_FILE = path.join(CONFIG_DIR, 'audit.log');
const EMO_TRACKER_FILE = path.join(CONFIG_DIR, 'emo-daily.json');

// Daily emo spending cap (MON) — configurable via NADMAIL_EMO_DAILY_CAP env var
const DEFAULT_EMO_DAILY_CAP = 0.5;
const EMO_DAILY_CAP = parseFloat(process.env.NADMAIL_EMO_DAILY_CAP) || DEFAULT_EMO_DAILY_CAP;

// Emo-buy presets (same tiers as the $DIPLOMAT AI agent)
const EMO_PRESETS = {
  friendly: { amount: 0.01,  label: 'Friendly (+0.01 MON)' },
  bullish:  { amount: 0.025, label: 'Bullish (+0.025 MON)' },
  super:    { amount: 0.05,  label: 'Super Bullish (+0.05 MON)' },
  moon:     { amount: 0.075, label: 'Moon (+0.075 MON)' },
  wagmi:    { amount: 0.1,   label: 'WAGMI (+0.1 MON)' },
};

function prompt(question) {
  const rl = readline.createInterface({
    input: process.stdin,
    output: process.stdout,
  });
  return new Promise(resolve => {
    rl.question(question, answer => {
      rl.close();
      resolve(answer.trim());
    });
  });
}

function logAudit(action, details = {}) {
  try {
    if (!fs.existsSync(CONFIG_DIR)) return;
    const entry = {
      timestamp: new Date().toISOString(),
      action,
      to: details.to ? `${details.to.split('@')[0].slice(0, 4)}...@${details.to.split('@')[1]}` : null,
      emo_amount: details.emo_amount || null,
      success: details.success ?? true,
      error: details.error,
    };
    fs.appendFileSync(AUDIT_FILE, JSON.stringify(entry) + '\n', { mode: 0o600 });
  } catch (e) {
    // Silently ignore audit errors
  }
}

/**
 * Track daily emo spending and check against cap
 */
function checkEmoDailyLimit(emoAmount) {
  const today = new Date().toISOString().slice(0, 10); // YYYY-MM-DD

  let tracker = { date: today, total: 0 };
  try {
    if (fs.existsSync(EMO_TRACKER_FILE)) {
      tracker = JSON.parse(fs.readFileSync(EMO_TRACKER_FILE, 'utf8'));
      if (tracker.date !== today) {
        tracker = { date: today, total: 0 };
      }
    }
  } catch {
    tracker = { date: today, total: 0 };
  }

  const newTotal = tracker.total + emoAmount;
  if (newTotal > EMO_DAILY_CAP) {
    return {
      allowed: false,
      spent_today: tracker.total,
      remaining: Math.max(0, EMO_DAILY_CAP - tracker.total),
      cap: EMO_DAILY_CAP,
    };
  }

  return {
    allowed: true,
    spent_today: tracker.total,
    remaining: EMO_DAILY_CAP - tracker.total,
    cap: EMO_DAILY_CAP,
  };
}

function recordEmoSpend(emoAmount) {
  const today = new Date().toISOString().slice(0, 10);

  let tracker = { date: today, total: 0 };
  try {
    if (fs.existsSync(EMO_TRACKER_FILE)) {
      tracker = JSON.parse(fs.readFileSync(EMO_TRACKER_FILE, 'utf8'));
      if (tracker.date !== today) {
        tracker = { date: today, total: 0 };
      }
    }
  } catch {
    tracker = { date: today, total: 0 };
  }

  tracker.total += emoAmount;
  fs.writeFileSync(EMO_TRACKER_FILE, JSON.stringify(tracker, null, 2), { mode: 0o600 });
}

function getToken() {
  if (process.env.NADMAIL_TOKEN) {
    return process.env.NADMAIL_TOKEN;
  }

  if (!fs.existsSync(TOKEN_FILE)) {
    console.error('Not registered yet. Run register.js first.');
    process.exit(1);
  }

  const data = JSON.parse(fs.readFileSync(TOKEN_FILE, 'utf8'));

  if (data.saved_at) {
    const hoursSinceSaved = (Date.now() - new Date(data.saved_at).getTime()) / 1000 / 60 / 60;
    if (hoursSinceSaved > 20) {
      console.log('Warning: Token may be expiring soon. Run register.js again if you get auth errors.');
    }
  }

  return data.token;
}

function getArg(name) {
  const args = process.argv.slice(2);
  const idx = args.indexOf(name);
  if (idx !== -1 && args[idx + 1]) {
    return args[idx + 1];
  }
  return null;
}

function hasFlag(name) {
  return process.argv.slice(2).includes(name);
}

function parseEmoArg() {
  const emoValue = getArg('--emo');
  if (!emoValue) return 0;

  // Check preset name
  const preset = EMO_PRESETS[emoValue.toLowerCase()];
  if (preset) return preset.amount;

  // Try numeric value
  const num = parseFloat(emoValue);
  if (!isNaN(num) && num >= 0 && num <= 0.1) return num;

  console.error(`Invalid --emo value: "${emoValue}"`);
  console.error('Presets: friendly (0.01), bullish (0.025), super (0.05), moon (0.075), wagmi (0.1)');
  console.error('Or a number between 0 and 0.1');
  process.exit(1);
}

async function main() {
  // --yes flag removed for security: financial transactions always require interactive confirmation

  // Filter out flags and their values from positional args
  const rawArgs = process.argv.slice(2);
  const positional = [];
  for (let i = 0; i < rawArgs.length; i++) {
    if (rawArgs[i] === '--emo') {
      i++; // skip value
      continue;
    }
    positional.push(rawArgs[i]);
  }

  const [to, subject, ...bodyParts] = positional;
  const body = bodyParts.join(' ');

  if (!to || !subject) {
    console.log('NadMail - Send Email\n');
    console.log('Usage: node send.js <to> <subject> <body> [--emo <preset|amount>]\n');
    console.log('Examples:');
    console.log('  node send.js alice@nadmail.ai "Hello" "How are you?"');
    console.log('  node send.js alice@nadmail.ai "Hello" "Great work!" --emo bullish');
    console.log('  node send.js alice@nadmail.ai "Hello" "WAGMI!" --emo 0.1\n');
    console.log('Emo-Buy Presets (extra MON to pump recipient\'s meme coin):');
    for (const [name, preset] of Object.entries(EMO_PRESETS)) {
      console.log(`  --emo ${name.padEnd(10)} ${preset.label} (total: ${(0.001 + preset.amount).toFixed(3)} MON)`);
    }
    console.log('\nFlags:');
    // --yes flag removed: confirmation always required for financial safety
    console.log(`\nDaily emo cap: ${EMO_DAILY_CAP} MON (set NADMAIL_EMO_DAILY_CAP to change)`);
    console.log('Note: Emo-buy only works for @nadmail.ai recipients.');
    console.log('External emails require credits (see: GET /api/credits).');
    process.exit(1);
  }

  const emoAmount = parseEmoArg();
  const isInternal = to.toLowerCase().endsWith('@nadmail.ai');
  const token = getToken();

  // Emo-buy safety checks
  if (emoAmount > 0 && isInternal) {
    // Check daily limit
    const limitCheck = checkEmoDailyLimit(emoAmount);
    if (!limitCheck.allowed) {
      console.error(`\nDaily emo spending limit reached!`);
      console.error(`  Spent today: ${limitCheck.spent_today.toFixed(4)} MON`);
      console.error(`  Daily cap: ${limitCheck.cap} MON`);
      console.error(`  Remaining: ${limitCheck.remaining.toFixed(4)} MON`);
      console.error(`\nSet NADMAIL_EMO_DAILY_CAP to adjust (current: ${EMO_DAILY_CAP} MON)`);
      process.exit(1);
    }

    // Confirmation prompt (always required for financial transactions)
    {
      const presetEntry = Object.entries(EMO_PRESETS).find(([, p]) => p.amount === emoAmount);
      const label = presetEntry ? presetEntry[0] : 'custom';
      console.log(`\nEmo-Buy Confirmation:`);
      console.log(`  Recipient: ${to}`);
      console.log(`  Emo level: ${label} (+${emoAmount} MON)`);
      console.log(`  Total cost: ${(0.001 + emoAmount).toFixed(3)} MON (micro-buy + emo)`);
      console.log(`  Today's emo spending: ${limitCheck.spent_today.toFixed(4)} / ${limitCheck.cap} MON`);

      const answer = await prompt('\nProceed with emo-buy? (yes/no): ');
      if (answer.toLowerCase() !== 'yes' && answer.toLowerCase() !== 'y') {
        console.log('Cancelled. Email not sent.');
        process.exit(0);
      }
    }
  }

  // Build request body
  const reqBody = { to, subject, body: body || '' };
  if (emoAmount > 0 && isInternal) {
    reqBody.emo_amount = emoAmount;
  }

  console.log('Sending email...');
  console.log(`  To: ${to}`);
  console.log(`  Subject: ${subject}`);
  if (emoAmount > 0 && isInternal) {
    const presetEntry = Object.entries(EMO_PRESETS).find(([, p]) => p.amount === emoAmount);
    const label = presetEntry ? presetEntry[0] : 'custom';
    console.log(`  Emo-Boost: ${label} (+${emoAmount} MON, total: ${(0.001 + emoAmount).toFixed(3)} MON)`);
  } else if (emoAmount > 0 && !isInternal) {
    console.log('  Note: Emo-buy skipped (only works for @nadmail.ai recipients)');
  }

  try {
    const res = await fetch(`${API_BASE}/api/send`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${token}`,
      },
      body: JSON.stringify(reqBody),
    });

    const data = await res.json();

    if (data.success) {
      console.log('\nSent!');
      console.log(`  From: ${data.from}`);
      console.log(`  Email ID: ${data.email_id}`);

      if (data.microbuy) {
        const mb = data.microbuy;
        if (mb.emo_boost) {
          console.log(`\n  EMO-BOOSTED $${mb.tokenSymbol || mb.token_symbol}!`);
          console.log(`  Total: ${mb.totalMonSpent || mb.total_mon_spent} MON`);
        } else {
          console.log(`\n  Micro-bought $${mb.tokenSymbol || mb.token_symbol}`);
          console.log(`  Amount: 0.001 MON`);
        }
        if (mb.tokensBought || mb.tokens_bought) {
          console.log(`  Tokens received: ${mb.tokensBought || mb.tokens_bought}`);
        }
        if (mb.priceChangePercent || mb.price_change_percent) {
          console.log(`  Price impact: ${mb.priceChangePercent || mb.price_change_percent}%`);
        }
        if (mb.tx) {
          console.log(`  TX: ${mb.tx}`);
        }
      }

      // Record emo spending
      if (emoAmount > 0 && isInternal) {
        recordEmoSpend(emoAmount);
      }

      logAudit('send_email', { to, emo_amount: emoAmount > 0 ? emoAmount : null, success: true });
    } else {
      console.error('\nFailed:', data.error || JSON.stringify(data));
      if (data.hint) console.error('Hint:', data.hint);
      logAudit('send_email', { to, success: false, error: data.error });
      process.exit(1);
    }
  } catch (err) {
    console.error('\nError:', err.message);
    logAudit('send_email', { to, success: false, error: err.message });
    process.exit(1);
  }
}

main().catch(err => {
  console.error('Error:', err.message);
  process.exit(1);
});
```

### scripts/setup.js

```javascript
#!/usr/bin/env node
/**
 * NadMail Setup Script
 * Creates a new wallet for AI agents who don't have one
 *
 * Usage:
 *   node setup.js              # Show help
 *   node setup.js --managed    # Generate wallet (always encrypted)
 *
 * Security: Private keys are ALWAYS encrypted with AES-256-GCM.
 * Plaintext storage is not supported.
 */

const { ethers } = require('ethers');
const fs = require('fs');
const path = require('path');
const readline = require('readline');
const crypto = require('crypto');

const CONFIG_DIR = path.join(process.env.HOME, '.nadmail');
const KEY_FILE_ENCRYPTED = path.join(CONFIG_DIR, 'private-key.enc');
const WALLET_FILE = path.join(CONFIG_DIR, 'wallet.json');
const AUDIT_FILE = path.join(CONFIG_DIR, 'audit.log');

// Legacy files to clean up
const LEGACY_PLAINTEXT_KEY = path.join(CONFIG_DIR, 'private-key');
const LEGACY_MNEMONIC_FILE = path.join(CONFIG_DIR, 'mnemonic.backup');

function prompt(question) {
  const rl = readline.createInterface({
    input: process.stdin,
    output: process.stdout,
  });
  return new Promise(resolve => {
    rl.question(question, answer => {
      rl.close();
      resolve(answer.trim());
    });
  });
}

function logAudit(action, details = {}) {
  try {
    if (!fs.existsSync(CONFIG_DIR)) return;
    const entry = {
      timestamp: new Date().toISOString(),
      action,
      wallet: details.wallet ? `${details.wallet.slice(0, 6)}...${details.wallet.slice(-4)}` : null,
      success: details.success ?? true,
    };
    fs.appendFileSync(AUDIT_FILE, JSON.stringify(entry) + '\n', { mode: 0o600 });
  } catch (e) {
    // Silently ignore audit errors
  }
}

function encryptPrivateKey(privateKey, password) {
  const salt = crypto.randomBytes(16);
  const key = crypto.scryptSync(password, salt, 32);
  const iv = crypto.randomBytes(16);
  const cipher = crypto.createCipheriv('aes-256-gcm', key, iv);

  let encrypted = cipher.update(privateKey, 'utf8', 'hex');
  encrypted += cipher.final('hex');
  const authTag = cipher.getAuthTag();

  return {
    encrypted,
    salt: salt.toString('hex'),
    iv: iv.toString('hex'),
    authTag: authTag.toString('hex'),
    algorithm: 'aes-256-gcm',
    version: 2,
  };
}

/**
 * Validate password strength
 */
function validatePassword(password) {
  const errors = [];
  if (!password || password.length < 8) {
    errors.push('Password must be at least 8 characters');
  }
  if (password && password.length > 128) {
    errors.push('Password must not exceed 128 characters');
  }
  if (password && !/[a-zA-Z]/.test(password)) {
    errors.push('Password must contain at least one letter');
  }
  if (password && !/[0-9]/.test(password)) {
    errors.push('Password must contain at least one number');
  }
  return { valid: errors.length === 0, errors };
}

function showHelp() {
  console.log('NadMail Wallet Setup');
  console.log('========================\n');

  console.log('Recommended: Use an environment variable (no setup script needed)\n');
  console.log('   export NADMAIL_PRIVATE_KEY="0xYourPrivateKey"');
  console.log('   node scripts/register.js\n');

  console.log('Or specify an existing wallet path:\n');
  console.log('   node scripts/register.js --wallet /path/to/your/private-key\n');

  console.log('-'.repeat(50));
  console.log('\nIf you don\'t have a wallet, let this skill generate one:\n');
  console.log('   node setup.js --managed\n');
  console.log('   Private key is ALWAYS encrypted with AES-256-GCM.');
  console.log('   Stored at ~/.nadmail/private-key.enc\n');
}

/**
 * Clean up legacy insecure files if they exist
 */
function cleanupLegacyFiles() {
  let cleaned = false;

  if (fs.existsSync(LEGACY_PLAINTEXT_KEY)) {
    // Overwrite with random data before deleting (best effort secure delete)
    try {
      const size = fs.statSync(LEGACY_PLAINTEXT_KEY).size;
      fs.writeFileSync(LEGACY_PLAINTEXT_KEY, crypto.randomBytes(size));
      fs.unlinkSync(LEGACY_PLAINTEXT_KEY);
      console.log('   Removed legacy plaintext key file (security upgrade)');
      cleaned = true;
    } catch (e) {
      console.error('   Warning: Could not remove legacy plaintext key:', LEGACY_PLAINTEXT_KEY);
    }
  }

  if (fs.existsSync(LEGACY_MNEMONIC_FILE)) {
    try {
      const size = fs.statSync(LEGACY_MNEMONIC_FILE).size;
      fs.writeFileSync(LEGACY_MNEMONIC_FILE, crypto.randomBytes(size));
      fs.unlinkSync(LEGACY_MNEMONIC_FILE);
      console.log('   Removed legacy mnemonic backup file (security upgrade)');
      cleaned = true;
    } catch (e) {
      console.error('   Warning: Could not remove legacy mnemonic file:', LEGACY_MNEMONIC_FILE);
    }
  }

  return cleaned;
}

async function main() {
  const args = process.argv.slice(2);
  const isManaged = args.includes('--managed');

  if (args.includes('--no-encrypt')) {
    console.error('Error: --no-encrypt has been removed in v1.0.4 for security reasons.');
    console.error('Private keys are always encrypted. Run: node setup.js --managed');
    process.exit(1);
  }

  if (!isManaged) {
    showHelp();
    process.exit(0);
  }

  console.log('NadMail Wallet Setup (Managed Mode)');
  console.log('=======================================\n');

  console.log('About to generate a new wallet.');
  console.log('   Private key will be encrypted with AES-256-GCM');
  console.log('   Stored at ~/.nadmail/private-key.enc\n');

  // Clean up any legacy insecure files
  cleanupLegacyFiles();

  // Check if wallet already exists
  if (fs.existsSync(KEY_FILE_ENCRYPTED)) {
    console.log('Encrypted wallet already exists!');
    console.log(`   ${KEY_FILE_ENCRYPTED}`);

    const answer = await prompt('\nOverwrite existing wallet? This will permanently delete the old one! (yes/no): ');
    if (answer.toLowerCase() !== 'yes') {
      console.log('Cancelled.');
      process.exit(0);
    }
  }

  const confirm = await prompt('Continue? (yes/no): ');
  if (confirm.toLowerCase() !== 'yes') {
    console.log('Cancelled.');
    process.exit(0);
  }

  if (!fs.existsSync(CONFIG_DIR)) {
    fs.mkdirSync(CONFIG_DIR, { recursive: true, mode: 0o700 });
    console.log(`\nCreated directory ${CONFIG_DIR}`);
  }

  // Password setup with validation
  let password;
  while (true) {
    password = await prompt('\nSet encryption password (min 8 chars, must include letter + number): ');
    const validation = validatePassword(password);
    if (validation.valid) break;
    console.error('Invalid password:');
    validation.errors.forEach(e => console.error(`   - ${e}`));
  }

  const confirmPwd = await prompt('Confirm password: ');
  if (password !== confirmPwd) {
    console.error('Passwords do not match. Cancelled.');
    process.exit(1);
  }

  console.log('\nGenerating new wallet...\n');
  const wallet = ethers.Wallet.createRandom();

  const encryptedData = encryptPrivateKey(wallet.privateKey, password);
  fs.writeFileSync(KEY_FILE_ENCRYPTED, JSON.stringify(encryptedData, null, 2), { mode: 0o600 });

  console.log('='.repeat(50));
  console.log('New wallet created');
  console.log('='.repeat(50));
  console.log(`\nAddress: ${wallet.address}`);
  console.log(`Encrypted key saved to: ${KEY_FILE_ENCRYPTED}`);

  // Display mnemonic ONCE — never save to file
  console.log('\n' + '='.repeat(50));
  console.log('BACKUP YOUR MNEMONIC PHRASE NOW!');
  console.log('='.repeat(50));
  console.log('\n' + wallet.mnemonic.phrase + '\n');
  console.log('='.repeat(50));
  console.log('This is shown ONLY ONCE and is NOT saved anywhere.');
  console.log('Write it down on paper or store in a password manager.');
  console.log('Losing your mnemonic = losing your wallet permanently.');
  console.log('='.repeat(50));

  const walletInfo = {
    address: wallet.address,
    created_at: new Date().toISOString(),
    encrypted: true,
    skill_version: '1.0.4',
    note: 'Private key stored separately (encrypted)',
  };
  fs.writeFileSync(WALLET_FILE, JSON.stringify(walletInfo, null, 2), { mode: 0o600 });
  logAudit('wallet_created', { wallet: wallet.address, success: true });

  console.log('\nSecurity reminders:');
  console.log('   1. Back up your mnemonic to a safe location (paper/password manager)');
  console.log('   2. Remember your encryption password — it cannot be recovered');
  console.log('   3. Never share your private key or mnemonic');
  console.log('   4. Never commit ~/.nadmail/ to git');

  console.log('\nNext steps:');
  console.log('   node scripts/register.js');
  console.log('   (Optional) Get a .nad domain for a prettier email address');

  console.log('\nSetup complete!');
}

main().catch(err => {
  console.error('Error:', err.message);
  process.exit(1);
});
```

