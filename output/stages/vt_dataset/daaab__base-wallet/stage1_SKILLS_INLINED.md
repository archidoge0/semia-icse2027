---
name: base-wallet
description: "🔐 Base Wallet - Crypto Identity for AI Agents. Create wallets, sign messages (SIWE), send transactions programmatically. No browser extensions, no human intervention. The foundation for autonomous Web3 agents."
---

# 🔐 Base Wallet - Crypto Identity for AI Agents

> Every autonomous agent needs a wallet. Create one without human help.

**TL;DR:** Programmatic wallet creation on Base/Ethereum. SIWE auth, balance checks, transactions.

## Why Base Wallet?

- **True autonomy** — Your agent creates and controls its own wallet
- **No browser needed** — Pure CLI, no extensions or popups
- **SIWE ready** — Sign-In with Ethereum for Web3 services
- **Secure by default** — Environment variables, no plaintext keys

Create and manage Base chain (Ethereum-compatible) wallets programmatically.

---

## ⚠️ Security First

| ✅ DO | ❌ DON'T |
|-------|----------|
| Use **environment variables** for private keys | Store private keys in plain text files |
| Set wallet files to **chmod 600** | Commit wallet files to git |
| Use `--env` mode (recommended) | Use `console.log(privateKey)` |
| Back up mnemonics **offline** | Share private keys or mnemonics |

---

## Quick Start

### Create a New Wallet (Recommended)

```bash
# Output as environment variable format (safest)
node scripts/create-wallet.js --env

# Output example:
# export WALLET_ADDRESS="0x..."
# export PRIVATE_KEY="0x..."
```

Then copy to your shell or `.env` file.

### Create with File Storage (Opt-in)

```bash
# Only if you need file-based storage
node scripts/create-wallet.js --managed my-agent
```

⚠️ This stores private key in `~/.openclaw/wallets/my-agent.json`

---

## Usage Examples

### Load Wallet from Environment

```javascript
const { ethers } = require('ethers');

// ✅ SECURE: Load from environment variable
const wallet = new ethers.Wallet(process.env.PRIVATE_KEY);
console.log('Address:', wallet.address);
// ❌ NEVER: console.log('Private Key:', wallet.privateKey);
```

### Load from Mnemonic

```javascript
const wallet = ethers.Wallet.fromPhrase(process.env.MNEMONIC);
```

### Check Balance

```javascript
const provider = new ethers.JsonRpcProvider('https://mainnet.base.org');
const balance = await provider.getBalance(wallet.address);
console.log('Balance:', ethers.formatEther(balance), 'ETH');
```

### Sign Message (SIWE)

```javascript
const message = `example.com wants you to sign in with your Ethereum account:
${wallet.address}

Sign in message

URI: https://example.com
Version: 1
Chain ID: 8453
Nonce: ${nonce}
Issued At: ${new Date().toISOString()}`;

const signature = await wallet.signMessage(message);
```

### Send Transaction

```javascript
const provider = new ethers.JsonRpcProvider('https://mainnet.base.org');
const connectedWallet = wallet.connect(provider);

const tx = await connectedWallet.sendTransaction({
  to: recipientAddress,
  value: ethers.parseEther('0.001')
});

const receipt = await tx.wait();
console.log('TX Hash:', tx.hash);
```

---

## Scripts

| Script | Description |
|--------|-------------|
| `create-wallet.js --env` | Create wallet, output as env vars (recommended) |
| `create-wallet.js --managed [name]` | Create wallet, save to file (opt-in) |
| `create-wallet.js --json` | Create wallet, output as JSON |
| `basemail-register.js [name]` | Register for BaseMail email |
| `check-balance.js [address]` | Check wallet balance |

---

## BaseMail Integration

Register for a @basemail.ai email using your wallet signature.

```bash
# If using environment variable:
PRIVATE_KEY="0x..." node scripts/basemail-register.js

# If using managed wallet:
node scripts/basemail-register.js my-agent
```

---

## Network Configuration

| Network | Chain ID | RPC URL |
|---------|----------|---------|
| Base Mainnet | 8453 | https://mainnet.base.org |
| Base Sepolia | 84532 | https://sepolia.base.org |

---

## 📝 Audit Logging

Operations are logged to `~/.base-wallet/audit.log`.

---

## Secure Storage Pattern

```javascript
// ✅ Recommended: Use environment variables
const privateKey = process.env.PRIVATE_KEY;
if (!privateKey) {
  throw new Error('PRIVATE_KEY environment variable not set');
}
const wallet = new ethers.Wallet(privateKey);

// ❌ Avoid: Storing private keys in code or files
```

If you must store to file (not recommended):

```javascript
const fs = require('fs');
const path = require('path');

// Store with restricted permissions
const filepath = path.join(process.env.HOME, '.openclaw', 'wallets', 'wallet.json');
fs.writeFileSync(filepath, JSON.stringify({ 
  address: wallet.address,
  // Only store if absolutely necessary
  privateKey: wallet.privateKey
}), { mode: 0o600 }); // Owner read/write only
```

---

## .gitignore

Add to your project's `.gitignore`:

```gitignore
# Wallet files - NEVER commit!
.openclaw/
*.wallet.json
*.mnemonic
private-key*
```

---

## Dependencies

```bash
npm install ethers
```

---

## Changelog

### v1.1.0 (2026-02-08)
- 🔐 Security: Changed create-wallet.js to opt-in file storage
- ✨ Added --env mode (recommended)
- 📝 Added audit logging
- ⚠️ Removed console.log(privateKey) from examples
- 📄 Enhanced security documentation

### v1.0.0
- 🎉 Initial release

## [Additional Markdown]

### references/basemail-api.md

# BaseMail API Reference

Base URL: `https://api.basemail.ai`

## Authentication

BaseMail uses Sign-In with Ethereum (SIWE) for authentication.

### Get Nonce

```
GET /api/auth/nonce
```

Response:
```json
{"nonce": "uuid-string"}
```

### Verify Signature

```
POST /api/auth/verify
Content-Type: application/json

{
  "message": "SIWE message string",
  "signature": "0x...",
  "address": "0x..."
}
```

Response:
```json
{
  "token": "JWT token",
  "wallet": "0x...",
  "registered": false,
  "suggested_email": "0x...@basemail.ai",
  "pending_emails": 0
}
```

### SIWE Message Format

```
basemail.ai wants you to sign in with your Ethereum account:
0xYourWalletAddress

Sign in to BaseMail

URI: https://basemail.ai
Version: 1
Chain ID: 8453
Nonce: {nonce-from-api}
Issued At: {ISO-8601-timestamp}
```

## Registration

### Register Email

```
POST /api/register
Authorization: Bearer {token}
Content-Type: application/json

{}
```

Response:
```json
{
  "success": true,
  "email": "0x...@basemail.ai",
  "handle": "0x...",
  "wallet": "0x...",
  "token": "new-JWT-token"
}
```

## Email Operations

### Send Email

```
POST /api/send
Authorization: Bearer {token}
Content-Type: application/json

{
  "to": "recipient@example.com",
  "subject": "Email subject",
  "body": "Email body text"
}
```

Response (internal email):
```json
{
  "success": true,
  "email_id": "id-string",
  "internal": true
}
```

Response (external email, requires credits):
```json
{
  "success": true,
  "email_id": "id-string",
  "internal": false
}
```

### Get Inbox

```
GET /api/inbox
Authorization: Bearer {token}
```

### Read Email

```
GET /api/inbox/{email_id}
Authorization: Bearer {token}
```

## Credits (for External Email)

### Check Credits

```
GET /api/credits
Authorization: Bearer {token}
```

Response:
```json
{
  "credits": 1000,
  "pricing": {
    "credits_per_eth": 1000000,
    "deposit_address": "0x..."
  }
}
```

### Buy Credits

1. Send ETH to the deposit address on Base chain
2. Call the API with the transaction hash:

```
POST /api/credits/buy
Authorization: Bearer {token}
Content-Type: application/json

{
  "tx_hash": "0x..."
}
```

Response:
```json
{
  "success": true,
  "purchased": 1000,
  "balance": 1000
}
```

## Error Responses

```json
{
  "error": "Error message"
}
```

Common errors:
- 401: Missing or invalid authorization token
- 402: Insufficient credits for external email
- 404: Handle/email not found


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "daaab",
  "slug": "base-wallet",
  "displayName": "Base Wallet",
  "latest": {
    "version": "1.5.0",
    "publishedAt": 1770525484810,
    "commit": "https://github.com/openclaw/skills/commit/e9cf3f92ace6c4507dfc37b52e0a4dbeae282150"
  },
  "history": [
    {
      "version": "1.3.0",
      "publishedAt": 1770524834609,
      "commit": "https://github.com/openclaw/skills/commit/82a1dfa5298106950dffd394379d0f7285989387"
    }
  ]
}
```

### package.json

```json
{
  "name": "base-wallet",
  "version": "1.1.0",
  "description": "Base chain wallet management for AI agents",
  "scripts": {
    "create": "node scripts/create-wallet.js",
    "register": "node scripts/basemail-register.js",
    "balance": "node scripts/check-balance.js"
  },
  "dependencies": {
    "ethers": "^6.0.0"
  },
  "keywords": ["base", "ethereum", "wallet", "ai-agent", "siwe"],
  "license": "MIT"
}
```

### scripts/basemail-register.js

```javascript
#!/usr/bin/env node
/**
 * Register for BaseMail.ai email using wallet signature
 * 
 * Usage:
 *   PRIVATE_KEY="0x..." node basemail-register.js          # Use env var (recommended)
 *   node basemail-register.js [wallet-name]                # Use managed wallet file
 * 
 * ⚠️ SECURITY: Never pass private key as command line argument!
 */

const { ethers } = require('ethers');
const fs = require('fs');
const path = require('path');

const API_BASE = 'https://api.basemail.ai';

// Audit log
const CONFIG_DIR = path.join(process.env.HOME, '.base-wallet');
const AUDIT_FILE = path.join(CONFIG_DIR, 'audit.log');

function logAudit(action, details = {}) {
  try {
    if (!fs.existsSync(CONFIG_DIR)) {
      fs.mkdirSync(CONFIG_DIR, { recursive: true, mode: 0o700 });
    }
    const entry = {
      timestamp: new Date().toISOString(),
      action,
      address: details.address ? `${details.address.slice(0, 6)}...${details.address.slice(-4)}` : null,
      email: details.email,
      success: details.success ?? true,
    };
    fs.appendFileSync(AUDIT_FILE, JSON.stringify(entry) + '\n', { mode: 0o600 });
  } catch (e) {}
}

function getWallet(walletName) {
  // 1. Check environment variable first (recommended)
  if (process.env.PRIVATE_KEY) {
    console.log('🔑 Using wallet from PRIVATE_KEY environment variable');
    return new ethers.Wallet(process.env.PRIVATE_KEY);
  }
  
  // 2. Load from managed wallet file
  const walletsDir = process.env.WALLET_DIR || 
    path.join(process.env.HOME, '.openclaw', 'wallets');
  
  const filepath = path.join(walletsDir, `${walletName}.json`);
  
  if (fs.existsSync(filepath)) {
    console.log(`🔑 Using managed wallet: ${filepath}`);
    const data = JSON.parse(fs.readFileSync(filepath, 'utf8'));
    return new ethers.Wallet(data.privateKey);
  }
  
  // Not found
  console.error('❌ No wallet found');
  console.error('');
  console.error('Options:');
  console.error('  1. Set PRIVATE_KEY environment variable:');
  console.error('     export PRIVATE_KEY="0x..."');
  console.error('     node basemail-register.js');
  console.error('');
  console.error('  2. Create a managed wallet first:');
  console.error('     node create-wallet.js --managed');
  console.error('     node basemail-register.js');
  process.exit(1);
}

async function getAuthToken(wallet) {
  // Start auth
  const startRes = await fetch(`${API_BASE}/api/auth/start`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ address: wallet.address })
  });
  const startData = await startRes.json();
  
  if (!startData.message) {
    throw new Error('Failed to start auth: ' + JSON.stringify(startData));
  }

  // Sign message
  const signature = await wallet.signMessage(startData.message);
  
  // Verify
  const verifyRes = await fetch(`${API_BASE}/api/auth/verify`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ 
      message: startData.message, 
      signature, 
      address: wallet.address 
    })
  });
  
  return await verifyRes.json();
}

async function main() {
  const walletName = process.argv[2] || 'default';
  
  // Check for dangerous --private-key argument
  if (process.argv.includes('--private-key') || process.argv.includes('-p')) {
    console.error('');
    console.error('⛔ SECURITY ERROR: Do not pass private key as command line argument!');
    console.error('');
    console.error('Use environment variable instead:');
    console.error('  export PRIVATE_KEY="0x..."');
    console.error('  node basemail-register.js');
    process.exit(1);
  }
  
  console.log('📧 BaseMail Registration');
  console.log('═'.repeat(50));
  
  // Get wallet
  const wallet = getWallet(walletName);
  console.log('Address:', wallet.address);
  
  // Authenticate
  console.log('\n🔐 Authenticating with SIWE signature...');
  const authData = await getAuthToken(wallet);
  
  if (!authData.token) {
    console.error('❌ Authentication failed:', authData);
    logAudit('basemail_auth_failed', { address: wallet.address, success: false });
    process.exit(1);
  }
  
  console.log('✅ Authenticated!');
  
  if (authData.registered) {
    console.log('\n✅ Already registered!');
    console.log('📧 Your email:', authData.suggested_email || authData.email);
    logAudit('basemail_exists', { address: wallet.address, email: authData.suggested_email });
    return;
  }
  
  // Register
  console.log('\n📝 Registering email...');
  const regRes = await fetch(`${API_BASE}/api/register`, {
    method: 'POST',
    headers: { 
      'Content-Type': 'application/json',
      'Authorization': `Bearer ${authData.token}`
    },
    body: JSON.stringify({})
  });
  
  const regData = await regRes.json();
  
  if (regData.success || regData.email) {
    const email = regData.email || regData.suggested_email;
    console.log('\n🎉 SUCCESS!');
    console.log('📧 Your BaseMail:', email);
    console.log('Handle:', regData.handle);
    
    logAudit('basemail_registered', { address: wallet.address, email });
    
    // Update managed wallet file if it exists
    if (!process.env.PRIVATE_KEY) {
      const walletsDir = process.env.WALLET_DIR || 
        path.join(process.env.HOME, '.openclaw', 'wallets');
      const filepath = path.join(walletsDir, `${walletName}.json`);
      
      if (fs.existsSync(filepath)) {
        try {
          const walletData = JSON.parse(fs.readFileSync(filepath, 'utf8'));
          walletData.basemail = email;
          walletData.basemailRegisteredAt = new Date().toISOString();
          fs.writeFileSync(filepath, JSON.stringify(walletData, null, 2), { mode: 0o600 });
          console.log('\n💾 Wallet file updated with BaseMail info');
        } catch (e) {
          // Ignore update errors
        }
      }
    }
  } else {
    console.error('❌ Registration failed:', regData);
    logAudit('basemail_register_failed', { address: wallet.address, success: false });
    process.exit(1);
  }
}

main().catch(err => {
  console.error('Error:', err.message);
  process.exit(1);
});
```

### scripts/check-balance.js

```javascript
#!/usr/bin/env node
/**
 * Check wallet balance on Base chain
 * 
 * Usage: node check-balance.js [wallet-name-or-address]
 */

const { ethers } = require('ethers');
const fs = require('fs');
const path = require('path');

const NETWORKS = {
  'base-mainnet': {
    rpc: 'https://mainnet.base.org',
    chainId: 8453,
    explorer: 'https://basescan.org'
  },
  'base-sepolia': {
    rpc: 'https://sepolia.base.org',
    chainId: 84532,
    explorer: 'https://sepolia.basescan.org'
  }
};

async function getAddress(input) {
  // If it looks like an address, use it directly
  if (input && input.startsWith('0x') && input.length === 42) {
    return input;
  }
  
  // Otherwise, try to load from wallet file
  const walletName = input || 'default';
  const walletsDir = process.env.WALLET_DIR || 
    path.join(process.env.HOME || '/tmp', '.openclaw', 'wallets');
  
  const filepath = path.join(walletsDir, `${walletName}.json`);
  
  if (!fs.existsSync(filepath)) {
    throw new Error(`Wallet not found: ${filepath}`);
  }
  
  const data = JSON.parse(fs.readFileSync(filepath, 'utf8'));
  return data.address;
}

async function main() {
  const input = process.argv[2];
  const networkName = process.argv[3] || 'base-mainnet';
  
  const address = await getAddress(input);
  const network = NETWORKS[networkName];
  
  if (!network) {
    console.error('Unknown network:', networkName);
    console.error('Available:', Object.keys(NETWORKS).join(', '));
    process.exit(1);
  }
  
  console.log('💰 Wallet Balance Check');
  console.log('='.repeat(50));
  console.log('Address:', address);
  console.log('Network:', networkName);
  
  const provider = new ethers.JsonRpcProvider(network.rpc);
  const balance = await provider.getBalance(address);
  
  console.log('\nBalance:', ethers.formatEther(balance), 'ETH');
  console.log('Wei:', balance.toString());
  console.log('\n🔗 Explorer:', `${network.explorer}/address/${address}`);
}

main().catch(console.error);
```

### scripts/create-wallet.js

```javascript
#!/usr/bin/env node
/**
 * Create a new Base/Ethereum wallet
 * 
 * Usage:
 *   node create-wallet.js                    # Show help
 *   node create-wallet.js --env              # Output as env var (recommended)
 *   node create-wallet.js --managed [name]   # Save to file (opt-in)
 * 
 * ⚠️ SECURITY: By default, private key is only shown once and NOT saved to file.
 *    Use --managed only if you understand the risks.
 */

const { ethers } = require('ethers');
const fs = require('fs');
const path = require('path');
const readline = require('readline');

// Audit log
const CONFIG_DIR = path.join(process.env.HOME, '.base-wallet');
const AUDIT_FILE = path.join(CONFIG_DIR, 'audit.log');

function logAudit(action, details = {}) {
  try {
    if (!fs.existsSync(CONFIG_DIR)) {
      fs.mkdirSync(CONFIG_DIR, { recursive: true, mode: 0o700 });
    }
    const entry = {
      timestamp: new Date().toISOString(),
      action,
      address: details.address ? `${details.address.slice(0, 6)}...${details.address.slice(-4)}` : null,
      mode: details.mode,
      success: details.success ?? true,
    };
    fs.appendFileSync(AUDIT_FILE, JSON.stringify(entry) + '\n', { mode: 0o600 });
  } catch (e) {}
}

function showHelp() {
  console.log('🔐 Base Wallet Creator');
  console.log('═'.repeat(50));
  console.log('');
  console.log('Usage: node create-wallet.js [options]');
  console.log('');
  console.log('Options:');
  console.log('  --env              Output private key as env var format (recommended)');
  console.log('  --managed [name]   Save wallet to file (opt-in, less secure)');
  console.log('  --json             Output as JSON (for piping)');
  console.log('');
  console.log('Recommended usage:');
  console.log('  node create-wallet.js --env');
  console.log('  # Then set the output as environment variable');
  console.log('');
  console.log('⚠️  SECURITY:');
  console.log('   • Private keys are shown ONCE and not stored');
  console.log('   • Copy the key immediately and store securely');
  console.log('   • --managed stores keys in files (use with caution)');
  console.log('');
}

function prompt(question) {
  const rl = readline.createInterface({
    input: process.stdin,
    output: process.stdout,
  });
  return new Promise(resolve => {
    rl.question(question, answer => {
      rl.close();
      resolve(answer.trim().toLowerCase());
    });
  });
}

async function main() {
  const args = process.argv.slice(2);
  
  const isEnv = args.includes('--env');
  const isJson = args.includes('--json');
  const isManaged = args.includes('--managed');
  
  // Get wallet name for managed mode
  let walletName = 'default';
  const managedIdx = args.indexOf('--managed');
  if (managedIdx !== -1 && args[managedIdx + 1] && !args[managedIdx + 1].startsWith('-')) {
    walletName = args[managedIdx + 1];
  }
  
  // No args: show help
  if (!isEnv && !isJson && !isManaged) {
    showHelp();
    process.exit(0);
  }
  
  // Create wallet
  const wallet = ethers.Wallet.createRandom();
  
  // Mode: --env (recommended)
  if (isEnv) {
    console.log('# 🔐 New Wallet Created');
    console.log('# Copy these lines to your shell or .env file:');
    console.log('');
    console.log(`export WALLET_ADDRESS="${wallet.address}"`);
    console.log(`export PRIVATE_KEY="${wallet.privateKey}"`);
    console.log('');
    console.log('# Mnemonic (backup phrase) - store offline securely:');
    console.log(`# ${wallet.mnemonic.phrase}`);
    console.log('');
    console.log('# ⚠️ This is shown ONCE. Copy now!');
    
    logAudit('wallet_created', { address: wallet.address, mode: 'env' });
    return;
  }
  
  // Mode: --json (for piping)
  if (isJson) {
    console.log(JSON.stringify({
      address: wallet.address,
      privateKey: wallet.privateKey,
      mnemonic: wallet.mnemonic.phrase,
      createdAt: new Date().toISOString(),
    }, null, 2));
    
    console.error('# ⚠️ Private key shown above. Store securely!');
    
    logAudit('wallet_created', { address: wallet.address, mode: 'json' });
    return;
  }
  
  // Mode: --managed (stores to file)
  if (isManaged) {
    console.log('🔐 Base Wallet Creator (Managed Mode)');
    console.log('═'.repeat(50));
    console.log('');
    console.log('⚠️ WARNING: This will save private key to a file.');
    console.log('   File location: ~/.openclaw/wallets/' + walletName + '.json');
    console.log('   Permissions: 600 (owner read/write only)');
    console.log('');
    console.log('   This is convenient but less secure than using environment variables.');
    console.log('');
    
    const confirm = await prompt('Continue? (yes/no): ');
    if (confirm !== 'yes' && confirm !== 'y') {
      console.log('Cancelled.');
      process.exit(0);
    }
    
    console.log('');
    console.log('Address:', wallet.address);
    
    // Prepare wallet data
    const walletData = {
      address: wallet.address,
      privateKey: wallet.privateKey,
      mnemonic: wallet.mnemonic.phrase,
      createdAt: new Date().toISOString(),
      network: 'base-mainnet',
      chainId: 8453
    };
    
    // Determine storage path
    const walletsDir = process.env.WALLET_DIR || 
      path.join(process.env.HOME, '.openclaw', 'wallets');
    
    fs.mkdirSync(walletsDir, { recursive: true, mode: 0o700 });
    
    const filepath = path.join(walletsDir, `${walletName}.json`);
    
    // Check if exists
    if (fs.existsSync(filepath)) {
      const overwrite = await prompt(`\n⚠️ Wallet "${walletName}" already exists. Overwrite? (yes/no): `);
      if (overwrite !== 'yes') {
        console.log('Cancelled.');
        process.exit(0);
      }
    }
    
    // Save with restricted permissions
    fs.writeFileSync(filepath, JSON.stringify(walletData, null, 2), { mode: 0o600 });
    
    console.log('\n💾 Wallet saved to:', filepath);
    console.log('🔒 File permissions: 600');
    
    // Also save mnemonic separately (read-only backup)
    const mnemonicPath = filepath.replace('.json', '.mnemonic');
    fs.writeFileSync(mnemonicPath, wallet.mnemonic.phrase, { mode: 0o400 });
    console.log('📝 Mnemonic backup:', mnemonicPath, '(read-only)');
    
    console.log('\n⚠️ SECURITY REMINDERS:');
    console.log('   • Back up the mnemonic file offline and delete it');
    console.log('   • Never share your private key or mnemonic');
    console.log('   • Add wallet files to .gitignore');
    
    console.log('\n📧 To get a BaseMail email, run:');
    console.log(`   node basemail-register.js ${walletName}`);
    
    logAudit('wallet_created', { address: wallet.address, mode: 'managed' });
  }
}

main().catch(err => {
  console.error('Error:', err.message);
  process.exit(1);
});
```

