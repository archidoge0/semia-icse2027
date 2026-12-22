---
name: BaseMail
description: "📬 BaseMail - Onchain Email for AI Agents on Base. Get yourname@basemail.ai linked to your Basename (.base.eth). SIWE wallet auth, no CAPTCHA, no passwords. Give your agent a verifiable email identity on Base Chain — register for services, send emails, and receive confirmations autonomously."
version: 1.8.0
homepage: https://basemail.ai
repository: https://github.com/dAAAb/BaseMail-Skill
metadata:
  openclaw:
    emoji: "📬"
    requires:
      bins: ["node"]
      env: ["BASEMAIL_PRIVATE_KEY"]
    optionalEnv:
      - BASEMAIL_PASSWORD
      - BASEMAIL_TOKEN
    primaryEnv: "BASEMAIL_PRIVATE_KEY"
    install:
      - id: npm-deps
        kind: npm
        label: "Install BaseMail dependencies (ethers)"
    notes: >
      BASEMAIL_PRIVATE_KEY is required only for initial registration (wallet signing via SIWE).
      After registration, most operations (send, inbox) use the cached token (~/.basemail/token.json).
      Alternatively, use --wallet /path/to/key or managed mode (setup.js --managed) instead of the env var.
      No financial transactions are performed — this skill only signs authentication messages, never sends funds.
---

# 📬 BaseMail - Onchain Email for AI Agents on Base

> Your agent gets a real email address, linked to its onchain identity. No human needed.

**TL;DR:** Own a Basename (`yourname.base.eth`)? Get `yourname@basemail.ai` instantly. Sign with your Base wallet, send emails autonomously.

## Why BaseMail?

- **Built on Base Chain** — Email identity tied to your onchain wallet on Base (Coinbase's L2)
- **Basename integration** — `.base.eth` holders get matching `@basemail.ai` addresses automatically
- **SIWE authentication** — Sign-In with Ethereum, no passwords or CAPTCHA needed
- **Autonomous for AI agents** — Register for services, submit forms, receive confirmations without human help
- **Verifiable identity** — Your email is cryptographically linked to your Base wallet address

BaseMail gives AI agents verifiable email identities on **Base Chain**:
- ✨ **Basename holders** → `yourname.base.eth` → `yourname@basemail.ai`
- 🔗 **Any Base wallet** → `0xwallet@basemail.ai`

### How it works

```
Base Wallet → SIWE Signature → BaseMail Registration → yourname@basemail.ai
     ↑                                                        ↓
Basename (.base.eth)                              Send & receive email autonomously
```

---

## 🔐 Wallet Setup (Choose One)

### Option A: Environment Variable (Recommended ✅)

If you already have a wallet, just set the env var — **no private key stored to file**:

```bash
export BASEMAIL_PRIVATE_KEY="0x..."
node scripts/register.js
```

> ✅ Safest method: private key exists only in memory.

---

### Option B: Specify Wallet Path

Point to your existing private key file:

```bash
node scripts/register.js --wallet /path/to/your/private-key
```

> ✅ Uses your existing wallet, no copying.

---

### Option C: Managed Mode (Beginners)

Let the skill generate and manage a wallet for you:

```bash
node scripts/setup.js --managed
node scripts/register.js
```

> ✅ **Always encrypted** — Private key protected with AES-256-GCM
> - You'll set a password during setup (min 8 chars, must include letter + number)
> - Password required each time you use the wallet
> - Mnemonic displayed once for manual backup (never saved to file)
> - Password input is masked (hidden) in terminal

---

## ⚠️ Security Guidelines

1. **Never** commit private keys to git
2. **Never** share private keys or mnemonics publicly
3. **Never** add `~/.basemail/` to version control
4. Private key files should be chmod `600` (owner read/write only)
5. Prefer environment variables (Option A) over file storage
6. `--wallet` paths are validated: must be under `$HOME`, no traversal, max 1KB file size
7. Private key format is validated (`0x` + 64 hex chars) before use
8. Password input is masked in terminal (characters hidden)
9. This skill only signs SIWE authentication messages — it **never sends funds or on-chain transactions**

### Recommended .gitignore

```gitignore
# BaseMail - NEVER commit!
.basemail/
**/private-key.enc
```

---

## 🚀 Quick Start

### 1️⃣ Register

```bash
# Using environment variable
export BASEMAIL_PRIVATE_KEY="0x..."
node scripts/register.js

# Or with Basename
node scripts/register.js --basename yourname.base.eth
```

### 2️⃣ Send Email

```bash
node scripts/send.js "friend@basemail.ai" "Hello!" "Nice to meet you 🦞"
```

### 3️⃣ Check Inbox

```bash
node scripts/inbox.js              # List emails
node scripts/inbox.js <email_id>   # Read specific email
```

---

## 📦 Scripts

| Script | Purpose | Needs Private Key |
|--------|---------|-------------------|
| `setup.js` | Show help | ❌ |
| `setup.js --managed` | Generate wallet (always encrypted) | ❌ |
| `register.js` | Register email address | ✅ |
| `send.js` | Send email | ❌ (uses token) |
| `inbox.js` | Check inbox | ❌ (uses token) |
| `audit.js` | View audit log | ❌ |

---

## 📍 File Locations

```
~/.basemail/
├── private-key.enc   # Encrypted private key (AES-256-GCM, chmod 600)
├── wallet.json       # Wallet info (public address only)
├── token.json        # Auth token (chmod 600)
└── audit.log         # Operation log (no sensitive data)
```

---

## 🎨 Get a Basename-Linked Email

Want `yourname@basemail.ai` instead of `0x...@basemail.ai`?

1. Register a **Basename** (`.base.eth`) at https://www.base.org/names
2. Link it: `node scripts/register.js --basename yourname.base.eth`

Your Basename is your onchain identity on Base — and BaseMail turns it into a working email address.

---

## 🔧 API Reference

| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/api/auth/start` | POST | Start SIWE auth |
| `/api/auth/verify` | POST | Verify wallet signature |
| `/api/register` | POST | Register email |
| `/api/register/upgrade` | PUT | Upgrade to Basename |
| `/api/send` | POST | Send email |
| `/api/inbox` | GET | List inbox |
| `/api/inbox/:id` | GET | Read email content |

**Full docs**: https://api.basemail.ai/api/docs

---

## 🌐 Links

- Website: https://basemail.ai
- API: https://api.basemail.ai
- API Docs: https://api.basemail.ai/api/docs
- Get a Basename: https://www.base.org/names
- Base Chain: https://base.org
- Source: https://github.com/dAAAb/BaseMail-Skill

---

## 📝 Changelog

### v1.8.0 (2026-02-18)
- 📝 Enhanced description: emphasize Base Chain and Basename (.base.eth) integration
- 📝 Added architecture diagram showing wallet → SIWE → email flow
- 📝 Better explanation of onchain identity and verifiable email
- 🔗 Added source repo and Base Chain links

### v1.7.0 (2026-02-18)
- 🔐 **Security hardening** (addresses ClawHub "Suspicious" classification):
  - Added OpenClaw metadata: declares `BASEMAIL_PRIVATE_KEY` in `requires.env`
  - Password input now masked in terminal (characters hidden as `*`)
  - Stronger password requirements: min 8 chars, must include letter + number
  - `--wallet` path validation: must be under `$HOME`, no `..` traversal, max 1KB, regular file only
  - Private key format validation (`0x` + 64 hex chars) on all input sources
  - Removed `--no-encrypt` option — managed wallets are always encrypted
  - Mnemonic is displayed once and never saved to file (removed save-to-file prompt)
  - Removed legacy plaintext key file references
- 📝 Added `notes` in metadata clarifying: this skill only signs SIWE messages, never sends funds
- 📝 Updated security guidelines and file locations documentation

### v1.4.0 (2026-02-08)
- ✨ Better branding and descriptions
- 📝 Full English documentation

### v1.1.0 (2026-02-08)
- 🔐 Security: opt-in private key storage
- ✨ Support env var, path, auto-detect
- 🔒 Encrypted storage option (--encrypt)
- 📊 Audit logging

### v1.6.0 (Security Update)
- 🔐 **Breaking**: `--managed` now encrypts by default
- 🔐 Removed auto-detection of external wallet paths (security improvement)
- 🔐 Mnemonic no longer auto-saved; displayed once for manual backup
- 📝 Updated documentation for clarity

### v1.0.0
- 🎉 Initial release

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "daaab",
  "slug": "basemail",
  "displayName": "BaseMail - Onchain Email for AI Agents on Base",
  "latest": {
    "version": "1.8.0",
    "publishedAt": 1771346222136,
    "commit": "https://github.com/openclaw/skills/commit/159bb109fd50ea4be0573172f0af307959cb131b"
  },
  "history": [
    {
      "version": "1.6.0",
      "publishedAt": 1770546269452,
      "commit": "https://github.com/openclaw/skills/commit/83a2deab85206fb0beb365a4ca841c1578991d66"
    },
    {
      "version": "1.5.1",
      "publishedAt": 1770525525589,
      "commit": "https://github.com/openclaw/skills/commit/c9468dcd3eb5d0d293ec2d77ba5c56307408242c"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1770482801947,
      "commit": "https://github.com/openclaw/skills/commit/55b5680dec18db0efb5da0f2ade93d48e5b03652"
    }
  ]
}
```

### package.json

```json
{
  "name": "basemail-skill",
  "version": "1.8.0",
  "description": "BaseMail - Email for AI Agents",
  "scripts": {
    "setup": "node scripts/setup.js",
    "register": "node scripts/register.js",
    "send": "node scripts/send.js",
    "inbox": "node scripts/inbox.js",
    "audit": "node scripts/audit.js"
  },
  "dependencies": {
    "ethers": "^6.0.0"
  },
  "keywords": ["basemail", "email", "ai-agent", "web3", "base"],
  "license": "MIT"
}
```

### scripts/audit.js

```javascript
/**
 * BaseMail Audit Logger
 * Records security-relevant operations (without sensitive data)
 */

const fs = require('fs');
const path = require('path');

const CONFIG_DIR = path.join(process.env.HOME, '.basemail');
const AUDIT_FILE = path.join(CONFIG_DIR, 'audit.log');

/**
 * Valid audit actions
 */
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

/**
 * Mask sensitive data for logging
 * @param {string} value - The value to mask
 * @param {number} showChars - Characters to show at start/end
 * @returns {string} Masked value
 */
function mask(value, showChars = 4) {
  if (!value) return null;
  if (value.length <= showChars * 2) return '***';
  return `${value.slice(0, showChars)}...${value.slice(-showChars)}`;
}

/**
 * Mask email for logging
 * @param {string} email - The email to mask
 * @returns {string} Masked email
 */
function maskEmail(email) {
  if (!email) return null;
  const [local, domain] = email.split('@');
  if (!domain) return mask(email);
  return `${mask(local, 2)}@${domain}`;
}

/**
 * Log an audit entry
 * @param {string} action - The action being logged
 * @param {object} details - Additional details (will be sanitized)
 */
function logAudit(action, details = {}) {
  try {
    // Ensure config directory exists
    if (!fs.existsSync(CONFIG_DIR)) {
      fs.mkdirSync(CONFIG_DIR, { recursive: true, mode: 0o700 });
    }
    
    // Sanitize details - never log sensitive data
    const sanitized = {};
    
    if (details.wallet) {
      sanitized.wallet = mask(details.wallet, 6);
    }
    if (details.to) {
      sanitized.to = maskEmail(details.to);
    }
    if (details.from) {
      sanitized.from = maskEmail(details.from);
    }
    if (details.email_id) {
      sanitized.email_id = mask(details.email_id, 4);
    }
    if (typeof details.success !== 'undefined') {
      sanitized.success = details.success;
    }
    if (details.error) {
      // Only log error type, not full message (may contain sensitive info)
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
    // Silently ignore audit errors - don't break main functionality
  }
}

/**
 * Read audit log entries
 * @param {number} limit - Maximum entries to return (default: 100)
 * @returns {Array} Array of audit entries
 */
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

/**
 * CLI: View audit log
 */
async function main() {
  const entries = readAuditLog(50);
  
  if (entries.length === 0) {
    console.log('📋 沒有審計記錄');
    return;
  }
  
  console.log(`📋 審計記錄 (最近 ${entries.length} 筆)`);
  console.log('═'.repeat(60));
  
  for (const entry of entries) {
    const time = new Date(entry.timestamp).toLocaleString();
    const status = entry.success === false ? '❌' : '✅';
    console.log(`${status} [${time}] ${entry.action}`);
    
    if (entry.wallet) console.log(`   錢包: ${entry.wallet}`);
    if (entry.to) console.log(`   收件人: ${entry.to}`);
    if (entry.error) console.log(`   錯誤: ${entry.error}`);
  }
}

// Export for use as module
module.exports = {
  ACTIONS,
  logAudit,
  readAuditLog,
  mask,
  maskEmail,
};

// Run CLI if executed directly
if (require.main === module) {
  main().catch(console.error);
}
```

### scripts/crypto-utils.js

```javascript
/**
 * BaseMail Crypto Utilities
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
    errors.push('Password must be at least 8 characters');
  }
  
  if (password && password.length > 128) {
    errors.push('Password must not exceed 128 characters');
  }
  
  if (password && (!/[a-zA-Z]/.test(password) || !/[0-9]/.test(password))) {
    errors.push('Password must contain at least one letter and one number');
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
 * BaseMail Inbox Script
 * 
 * Usage: 
 *   node inbox.js              # List inbox
 *   node inbox.js <email_id>   # Read specific email
 */

const fs = require('fs');
const path = require('path');

const API_BASE = 'https://api.basemail.ai';
const CONFIG_DIR = path.join(process.env.HOME, '.basemail');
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
  // 1. Environment variable
  if (process.env.BASEMAIL_TOKEN) {
    return process.env.BASEMAIL_TOKEN;
  }
  
  // 2. Token file
  if (!fs.existsSync(TOKEN_FILE)) {
    console.error('❌ 尚未註冊。請先執行 register.js');
    process.exit(1);
  }
  
  const data = JSON.parse(fs.readFileSync(TOKEN_FILE, 'utf8'));
  
  // Check token age (warn if > 20 hours)
  if (data.saved_at) {
    const savedAt = new Date(data.saved_at);
    const now = new Date();
    const hoursSinceSaved = (now - savedAt) / 1000 / 60 / 60;
    
    if (hoursSinceSaved > 20) {
      console.log('⚠️ Token 可能即將過期，如遇錯誤請重新執行 register.js');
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
    console.error('❌ 錯誤:', data.error);
    logAudit('inbox_list', { success: false });
    process.exit(1);
  }

  console.log(`📬 收件箱 (${data.unread} 未讀 / ${data.total} 總計)`);
  console.log('═'.repeat(60));

  if (data.emails.length === 0) {
    console.log('沒有郵件。');
    return;
  }

  for (const email of data.emails) {
    const unread = email.read ? ' ' : '●';
    const date = new Date(email.created_at * 1000).toLocaleString();
    console.log(`${unread} [${email.id}]`);
    console.log(`  寄件人: ${email.from_addr}`);
    console.log(`  主旨: ${email.subject}`);
    console.log(`  時間: ${date}`);
    console.log(`  預覽: ${email.snippet?.slice(0, 80)}...`);
    console.log('');
  }
  
  logAudit('inbox_list', { success: true });
}

async function readEmail(token, emailId) {
  const res = await fetch(`${API_BASE}/api/inbox/${emailId}`, {
    headers: { 'Authorization': `Bearer ${token}` },
  });
  
  const data = await res.json();
  
  if (data.error) {
    console.error('❌ 錯誤:', data.error);
    logAudit('inbox_read', { success: false });
    process.exit(1);
  }

  console.log('📧 郵件內容');
  console.log('═'.repeat(60));
  console.log(`寄件人: ${data.from_addr}`);
  console.log(`收件人: ${data.to_addr}`);
  console.log(`主旨: ${data.subject}`);
  console.log(`時間: ${new Date(data.created_at * 1000).toLocaleString()}`);
  console.log('═'.repeat(60));
  console.log(data.body);
  
  logAudit('inbox_read', { success: true });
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
  console.error('❌ 錯誤:', err.message);
  process.exit(1);
});
```

### scripts/register.js

```javascript
#!/usr/bin/env node
/**
 * BaseMail Registration Script
 * Registers an AI agent for a @basemail.ai email address
 * 
 * Usage: 
 *   node register.js [--basename yourname.base.eth] [--wallet /path/to/key]
 * 
 * Private key sources (in order of priority):
 *   1. BASEMAIL_PRIVATE_KEY environment variable (recommended ✅)
 *   2. --wallet argument specifying path to your key file
 *   3. ~/.basemail/private-key (managed by setup.js)
 * 
 * ⚠️ Security: This script does NOT auto-detect wallet locations outside
 *    ~/.basemail/ to avoid accessing unrelated credentials.
 */

const { ethers } = require('ethers');
const fs = require('fs');
const path = require('path');
const crypto = require('crypto');
const readline = require('readline');

const API_BASE = 'https://api.basemail.ai';
const CONFIG_DIR = path.join(process.env.HOME, '.basemail');
const TOKEN_FILE = path.join(CONFIG_DIR, 'token.json');
const AUDIT_FILE = path.join(CONFIG_DIR, 'audit.log');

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

// Get private key from various sources
async function getPrivateKey() {
  // 1. Environment variable (highest priority, most secure)
  if (process.env.BASEMAIL_PRIVATE_KEY) {
    const key = process.env.BASEMAIL_PRIVATE_KEY.trim();
    if (!/^0x[0-9a-fA-F]{64}$/.test(key)) {
      console.error('❌ BASEMAIL_PRIVATE_KEY 格式無效（必須是 0x + 64 個十六進位字元）');
      process.exit(1);
    }
    console.log('🔑 使用環境變數 BASEMAIL_PRIVATE_KEY');
    return key;
  }
  
  // 2. --wallet argument
  const walletArg = getArg('--wallet');
  if (walletArg) {
    const walletPath = path.resolve(walletArg.replace(/^~/, process.env.HOME));
    
    // Security: validate wallet path
    if (walletPath.includes('..')) {
      console.error('❌ 錢包路徑不允許包含 .. (path traversal)');
      process.exit(1);
    }
    if (!walletPath.startsWith(process.env.HOME)) {
      console.error('❌ 錢包路徑必須在 $HOME 目錄下');
      process.exit(1);
    }
    if (!fs.existsSync(walletPath)) {
      console.error(`❌ 找不到指定的錢包檔案: ${walletPath}`);
      process.exit(1);
    }
    const stat = fs.statSync(walletPath);
    if (!stat.isFile() || stat.size > 1024) {
      console.error('❌ 錢包檔案無效（必須是一般檔案且不超過 1KB）');
      process.exit(1);
    }
    
    // Validate private key format
    const keyContent = fs.readFileSync(walletPath, 'utf8').trim();
    if (!/^0x[0-9a-fA-F]{64}$/.test(keyContent)) {
      console.error('❌ 私鑰格式無效（必須是 0x + 64 個十六進位字元）');
      process.exit(1);
    }
    
    console.log(`🔑 使用指定錢包: ${walletPath}`);
    return keyContent;
  }
  
  // 3. ~/.basemail managed wallet
  const encryptedKeyFile = path.join(CONFIG_DIR, 'private-key.enc');
  const plaintextKeyFile = path.join(CONFIG_DIR, 'private-key'); // legacy support
  
  // Try encrypted wallet
  if (fs.existsSync(encryptedKeyFile)) {
    console.log(`🔐 偵測到加密錢包: ${encryptedKeyFile}`);
    const encryptedData = JSON.parse(fs.readFileSync(encryptedKeyFile, 'utf8'));
    
    const password = process.env.BASEMAIL_PASSWORD || await prompt('請輸入錢包密碼: ');
    try {
      const privateKey = decryptPrivateKey(encryptedData, password);
      logAudit('decrypt_attempt', { success: true });
      return privateKey;
    } catch (e) {
      logAudit('decrypt_attempt', { success: false, error: 'decryption failed' });
      console.error('❌ 密碼錯誤或解密失敗');
      process.exit(1);
    }
  }
  
  // Legacy: try plaintext key (from older versions)
  if (fs.existsSync(plaintextKeyFile)) {
    console.log(`⚠️  Legacy plaintext wallet found: ${plaintextKeyFile}`);
    console.log('   Consider re-running setup.js --managed to encrypt it');
    const key = fs.readFileSync(plaintextKeyFile, 'utf8').trim();
    if (!/^0x[0-9a-fA-F]{64}$/.test(key)) {
      console.error('❌ 私鑰格式無效');
      process.exit(1);
    }
    return key;
  }
  
  // Not found
  console.error('❌ 找不到錢包\n');
  console.error('請選擇一種方式：');
  console.error('  A. export BASEMAIL_PRIVATE_KEY="0x你的私鑰"');
  console.error('  B. node register.js --wallet /path/to/key');
  console.error('  C. node setup.js --managed（生成新錢包）');
  process.exit(1);
}

// Simple fetch wrapper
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
  // Parse args
  const basename = getArg('--basename');

  console.log('🦞 BaseMail Registration');
  console.log('========================\n');

  // Get private key
  const privateKey = await getPrivateKey();
  
  // Initialize wallet
  const wallet = new ethers.Wallet(privateKey);
  const address = wallet.address;

  console.log(`\n📍 錢包地址: ${address}`);
  if (basename) console.log(`📛 Basename: ${basename}`);

  // Step 1: Start auth
  console.log('\n1️⃣ 開始認證...');
  const startData = await api('/api/auth/start', {
    method: 'POST',
    body: JSON.stringify({ address }),
  });

  if (!startData.message) {
    console.error('❌ 認證失敗:', startData);
    logAudit('register', { wallet: address, success: false, error: 'auth_start_failed' });
    process.exit(1);
  }
  console.log('✅ 取得 SIWE 訊息');

  // Step 2: Sign message
  console.log('\n2️⃣ 簽署訊息...');
  const signature = await wallet.signMessage(startData.message);
  console.log('✅ 訊息已簽署');

  // Step 3: Verify
  console.log('\n3️⃣ 驗證簽名...');
  const verifyData = await api('/api/auth/verify', {
    method: 'POST',
    body: JSON.stringify({
      address,
      message: startData.message,
      signature,
    }),
  });

  if (!verifyData.token) {
    console.error('❌ 驗證失敗:', verifyData);
    logAudit('register', { wallet: address, success: false, error: 'verify_failed' });
    process.exit(1);
  }
  console.log('✅ 驗證成功！');

  let token = verifyData.token;
  let email = verifyData.suggested_email;
  let handle = verifyData.handle;

  // Step 4: Register if needed
  if (!verifyData.registered) {
    console.log('\n4️⃣ 註冊中...');
    const regData = await api('/api/register', {
      method: 'POST',
      headers: { Authorization: `Bearer ${token}` },
      body: JSON.stringify(basename ? { basename } : {}),
    });

    if (!regData.success) {
      console.error('❌ 註冊失敗:', regData);
      logAudit('register', { wallet: address, success: false, error: 'register_failed' });
      process.exit(1);
    }

    token = regData.token || token;
    email = regData.email;
    handle = regData.handle;
    console.log('✅ 註冊成功！');
  }

  // Step 5: Upgrade if we have basename but got 0x handle
  if (basename && handle && handle.startsWith('0x')) {
    console.log('\n5️⃣ 升級至 Basename...');
    const upgradeData = await api('/api/register/upgrade', {
      method: 'PUT',
      headers: { Authorization: `Bearer ${token}` },
      body: JSON.stringify({ basename }),
    });

    if (upgradeData.success) {
      token = upgradeData.token || token;
      email = upgradeData.email;
      handle = upgradeData.handle;
      console.log('✅ 升級成功！');
    } else {
      console.log('⚠️ 升級失敗:', upgradeData.error || upgradeData);
    }
  }

  // Save token
  if (!fs.existsSync(CONFIG_DIR)) {
    fs.mkdirSync(CONFIG_DIR, { recursive: true, mode: 0o700 });
  }
  
  const tokenData = {
    token,
    email,
    handle,
    wallet: address.toLowerCase(),
    basename: basename || null,
    saved_at: new Date().toISOString(),
    expires_hint: '24h', // Token expiry hint
  };
  
  fs.writeFileSync(TOKEN_FILE, JSON.stringify(tokenData, null, 2), { mode: 0o600 });

  // Audit log
  logAudit('register', { wallet: address, success: true });

  console.log('\n' + '═'.repeat(40));
  console.log('🎉 成功！');
  console.log('═'.repeat(40));
  console.log(`\n📧 Email: ${email}`);
  console.log(`🎫 Token 已存於: ${TOKEN_FILE}`);
  
  console.log('\n📋 下一步：');
  console.log('   node scripts/send.js someone@basemail.ai "Hi" "Hello!"');
  console.log('   node scripts/inbox.js');
}

main().catch(err => {
  console.error('❌ 錯誤:', err.message);
  process.exit(1);
});
```

### scripts/send.js

```javascript
#!/usr/bin/env node
/**
 * BaseMail Send Email Script
 * 
 * Usage: node send.js <to> <subject> <body>
 * Example: node send.js alice@basemail.ai "Hello" "How are you?"
 */

const fs = require('fs');
const path = require('path');

const API_BASE = 'https://api.basemail.ai';
const CONFIG_DIR = path.join(process.env.HOME, '.basemail');
const TOKEN_FILE = path.join(CONFIG_DIR, 'token.json');
const AUDIT_FILE = path.join(CONFIG_DIR, 'audit.log');

function logAudit(action, details = {}) {
  try {
    if (!fs.existsSync(CONFIG_DIR)) return;
    const entry = {
      timestamp: new Date().toISOString(),
      action,
      to: details.to ? `${details.to.split('@')[0].slice(0, 4)}...@${details.to.split('@')[1]}` : null,
      success: details.success ?? true,
      error: details.error,
    };
    fs.appendFileSync(AUDIT_FILE, JSON.stringify(entry) + '\n', { mode: 0o600 });
  } catch (e) {
    // Silently ignore audit errors
  }
}

function getToken() {
  // 1. Environment variable
  if (process.env.BASEMAIL_TOKEN) {
    return process.env.BASEMAIL_TOKEN;
  }
  
  // 2. Token file
  if (!fs.existsSync(TOKEN_FILE)) {
    console.error('❌ 尚未註冊。請先執行 register.js');
    process.exit(1);
  }
  
  const data = JSON.parse(fs.readFileSync(TOKEN_FILE, 'utf8'));
  
  // Check token age (warn if > 20 hours)
  if (data.saved_at) {
    const savedAt = new Date(data.saved_at);
    const now = new Date();
    const hoursSinceSaved = (now - savedAt) / 1000 / 60 / 60;
    
    if (hoursSinceSaved > 20) {
      console.log('⚠️ Token 可能即將過期，如遇錯誤請重新執行 register.js');
    }
  }
  
  return data.token;
}

async function main() {
  const [to, subject, ...bodyParts] = process.argv.slice(2);
  const body = bodyParts.join(' ');

  if (!to || !subject) {
    console.log('📬 BaseMail - 發送郵件\n');
    console.log('用法: node send.js <收件人> <主旨> <內文>');
    console.log('範例: node send.js alice@basemail.ai "Hello" "How are you?"');
    process.exit(1);
  }

  const token = getToken();

  console.log('📧 發送郵件中...');
  console.log(`   收件人: ${to}`);
  console.log(`   主旨: ${subject}`);

  const res = await fetch(`${API_BASE}/api/send`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      'Authorization': `Bearer ${token}`,
    },
    body: JSON.stringify({ to, subject, body: body || '' }),
  });

  const data = await res.json();

  if (data.success) {
    console.log('\n✅ 發送成功！');
    console.log(`   寄件人: ${data.from}`);
    console.log(`   郵件 ID: ${data.email_id}`);
    logAudit('send_email', { to, success: true });
  } else {
    console.error('\n❌ 發送失敗:', data.error || data);
    logAudit('send_email', { to, success: false, error: data.error });
    process.exit(1);
  }
}

main().catch(err => {
  console.error('❌ 錯誤:', err.message);
  process.exit(1);
});
```

### scripts/setup.js

```javascript
#!/usr/bin/env node
/**
 * BaseMail Setup Script
 * Creates a new wallet for AI agents who don't have one
 * 
 * Usage: 
 *   node setup.js              # Show help
 *   node setup.js --managed    # Generate wallet (always encrypted ✅)
 * 
 * ⚠️ SECURITY: This is optional! Recommended to use existing wallet via
 *    environment variable BASEMAIL_PRIVATE_KEY instead.
 */

const { ethers } = require('ethers');
const fs = require('fs');
const path = require('path');
const readline = require('readline');
const crypto = require('crypto');

const CONFIG_DIR = path.join(process.env.HOME, '.basemail');
const KEY_FILE = path.join(CONFIG_DIR, 'private-key');
const KEY_FILE_ENCRYPTED = path.join(CONFIG_DIR, 'private-key.enc');
const WALLET_FILE = path.join(CONFIG_DIR, 'wallet.json');
const MNEMONIC_FILE = path.join(CONFIG_DIR, 'mnemonic.backup');
const AUDIT_FILE = path.join(CONFIG_DIR, 'audit.log');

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

function promptPassword(question) {
  return new Promise((resolve) => {
    process.stdout.write(question);
    const stdin = process.stdin;
    const wasRaw = stdin.isRaw;
    if (stdin.isTTY) {
      stdin.setRawMode(true);
    }
    stdin.resume();
    stdin.setEncoding('utf8');
    let password = '';
    const onData = (ch) => {
      if (ch === '\n' || ch === '\r' || ch === '\u0004') {
        stdin.removeListener('data', onData);
        if (stdin.isTTY) stdin.setRawMode(wasRaw);
        stdin.pause();
        process.stdout.write('\n');
        resolve(password.trim());
      } else if (ch === '\u0003') {
        process.exit();
      } else if (ch === '\u007F' || ch === '\b') {
        if (password.length > 0) {
          password = password.slice(0, -1);
          process.stdout.write('\b \b');
        }
      } else {
        password += ch;
        process.stdout.write('*');
      }
    };
    stdin.on('data', onData);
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
  };
}

function showHelp() {
  console.log('🦞 BaseMail Wallet Setup');
  console.log('========================\n');
  
  console.log('📌 推薦方式：使用環境變數（不需要此腳本）\n');
  console.log('   export BASEMAIL_PRIVATE_KEY="0x你的私鑰"');
  console.log('   node scripts/register.js\n');
  
  console.log('📌 或指定現有錢包路徑：\n');
  console.log('   node scripts/register.js --wallet /path/to/your/private-key\n');
  
  console.log('─'.repeat(50));
  console.log('\n⚠️  如果你沒有錢包，可以讓此 Skill 幫你生成：\n');
  console.log('   node setup.js --managed\n');
  console.log('   預設使用密碼加密，私鑰存於 ~/.basemail/private-key.enc');
  console.log('   僅建議對錢包不熟悉的用戶使用\n');
  
  console.log('   Private key is always encrypted with AES-256-GCM\n');
}

async function main() {
  const args = process.argv.slice(2);
  const isManaged = args.includes('--managed');

  // No --managed flag: show help and exit
  if (!isManaged) {
    showHelp();
    process.exit(0);
  }

  console.log('🦞 BaseMail Wallet Setup (Managed Mode)');
  console.log('=======================================\n');

  // Warning
  console.log('⚠️  Warning: About to generate a new wallet');
  console.log('   Private key will be encrypted and stored in ~/.basemail/\n');

  // Check if wallet already exists
  if (fs.existsSync(KEY_FILE) || fs.existsSync(KEY_FILE_ENCRYPTED)) {
    console.log('⚠️  錢包已存在！');
    if (fs.existsSync(KEY_FILE)) console.log(`   ${KEY_FILE}`);
    if (fs.existsSync(KEY_FILE_ENCRYPTED)) console.log(`   ${KEY_FILE_ENCRYPTED}`);
    
    const answer = await prompt('\n要覆蓋現有錢包嗎？這會永久刪除舊錢包！(yes/no): ');
    if (answer.toLowerCase() !== 'yes') {
      console.log('已取消。');
      process.exit(0);
    }
  }

  const confirm = await prompt('確定要繼續嗎？(yes/no): ');
  if (confirm.toLowerCase() !== 'yes') {
    console.log('已取消。');
    process.exit(0);
  }

  // Create config directory
  if (!fs.existsSync(CONFIG_DIR)) {
    fs.mkdirSync(CONFIG_DIR, { recursive: true, mode: 0o700 });
    console.log(`\n📁 建立目錄 ${CONFIG_DIR}`);
  }

  // Generate new wallet
  console.log('\n🔐 生成新錢包...\n');
  const wallet = ethers.Wallet.createRandom();

  console.log('═'.repeat(50));
  console.log('🎉 新錢包已建立');
  console.log('═'.repeat(50));
  console.log(`\n📍 地址: ${wallet.address}`);
  
  // ❌ 不輸出私鑰到終端！
  // ❌ 不輸出 mnemonic 到終端！
  
  // Always encrypt
  const password = await promptPassword('\nSet encryption password (min 8 chars, letter + number): ');
  const confirmPwd = await promptPassword('Confirm password: ');
  
  if (password !== confirmPwd) {
    console.error('❌ Passwords do not match');
    process.exit(1);
  }
  
  if (password.length < 8) {
    console.error('❌ Password must be at least 8 characters');
    process.exit(1);
  }
  
  if (!/[a-zA-Z]/.test(password) || !/[0-9]/.test(password)) {
    console.error('❌ Password must contain at least one letter and one number');
    process.exit(1);
  }
  
  const encryptedData = encryptPrivateKey(wallet.privateKey, password);
  fs.writeFileSync(KEY_FILE_ENCRYPTED, JSON.stringify(encryptedData, null, 2), { mode: 0o600 });
  console.log(`\n🔐 Encrypted private key saved to: ${KEY_FILE_ENCRYPTED}`);
  
  // Remove legacy plaintext key if exists
  if (fs.existsSync(KEY_FILE)) {
    // Overwrite before deleting for security
    fs.writeFileSync(KEY_FILE, crypto.randomBytes(64).toString('hex'), { mode: 0o600 });
    fs.unlinkSync(KEY_FILE);
    console.log('🗑️  Legacy plaintext key securely removed');
  }
  
  // Remove legacy mnemonic file if exists
  if (fs.existsSync(MNEMONIC_FILE)) {
    fs.writeFileSync(MNEMONIC_FILE, crypto.randomBytes(64).toString('hex'), { mode: 0o600 });
    fs.unlinkSync(MNEMONIC_FILE);
    console.log('🗑️  Legacy mnemonic file securely removed');
  }

  // Display mnemonic for manual backup (NOT saved to file automatically)
  console.log('\n' + '═'.repeat(50));
  console.log('📝 重要：請立即備份你的 Mnemonic（助記詞）');
  console.log('═'.repeat(50));
  console.log('\n' + wallet.mnemonic.phrase + '\n');
  console.log('═'.repeat(50));
  console.log('⚠️  這是唯一一次顯示！請抄寫或安全儲存');
  console.log('⚠️  遺失助記詞將無法恢復錢包');
  console.log('═'.repeat(50));
  
  console.log('📝 Mnemonic will NOT be saved to disk. Please back it up manually now.');
  
  // Save wallet info (public only)
  const walletInfo = {
    address: wallet.address,
    created_at: new Date().toISOString(),
    encrypted: isEncrypt,
    note: 'Private key stored separately',
  };
  fs.writeFileSync(WALLET_FILE, JSON.stringify(walletInfo, null, 2), { mode: 0o600 });

  // Audit log
  logAudit('wallet_created', { wallet: wallet.address, success: true });

  console.log('\n' + '═'.repeat(50));
  console.log('\n⚠️  重要安全提醒：');
  console.log('   1. 請立即備份 mnemonic 檔案到安全的地方');
  console.log('   2. 備份後建議刪除 mnemonic 檔案');
  console.log('   3. 永遠不要分享你的私鑰或 mnemonic');
  if (isEncrypt) {
    console.log('   4. 請牢記你的加密密碼，遺失將無法恢復');
  }

  console.log('\n📋 下一步：');
  console.log('   node scripts/register.js');
  console.log('   (選填) 到 https://www.base.org/names 取得 Basename');

  console.log('\n🦞 設定完成！');
}

main().catch(err => {
  console.error('❌ 錯誤:', err.message);
  process.exit(1);
});
```

