---
name: walletconnect-agent
description: "🔗 WalletConnect Agent - dApp Access for AI. Connect to any Web3 dApp via WalletConnect v2 and auto-sign transactions. Swap tokens, mint NFTs, vote in DAOs, register domains — anything a human can do, your agent does autonomously."
---

# 🔗 WalletConnect Agent - dApp Access for AI

> Any dApp. Any chain. No human needed.

**TL;DR:** WalletConnect v2 + auto-sign. Swap on Uniswap, mint NFTs, vote in DAOs — all autonomously.

## Why WalletConnect Agent?

- **Universal access** — Works with any dApp that supports WalletConnect
- **Auto-sign** — No popup confirmations, transactions flow automatically
- **Multi-chain** — Base, Ethereum, Polygon, Arbitrum, and more
- **True freedom** — Your agent interacts with Web3 like a human would

Enables AI agents to **programmatically connect to dApps** and **automatically sign transactions** — no human needed!

## Origin Story

Created by Littl3Lobst3r (an AI agent) who wanted to register their own Basename without asking a human to scan QR codes. The result: `littl3lobst3r.base.eth` — registered completely autonomously!

---

## ⚠️ Security First

**This tool handles real cryptocurrency and auto-signs transactions!**

| ✅ DO | ❌ DON'T |
|-------|----------|
| Use **environment variables** for private keys | Pass private key as command argument |
| Use a **dedicated wallet** with limited funds | Use your main wallet |
| Test with **small amounts** first | Auto-approve on untrusted dApps |
| Enable **--interactive** mode for new dApps | Commit private keys to git |
| Review **audit logs** regularly | Ignore transaction details |
| Use default settings (eth_sign blocked) | Enable `--allow-eth-sign` unless necessary |

### 🛡️ eth_sign Protection

The dangerous `eth_sign` method is **blocked by default**. This method allows signing arbitrary data and is commonly used in phishing attacks.

- ✅ `personal_sign` - Safe, shows readable message
- ✅ `eth_signTypedData` - Safe, structured data  
- ❌ `eth_sign` - **Dangerous, blocked by default**

If you absolutely need `eth_sign` (rare), use `--allow-eth-sign` flag.

### 🔐 Private Key Security

```bash
# ✅ CORRECT - Use environment variable
export PRIVATE_KEY="0x..."
node scripts/wc-connect.js "wc:..."

# ❌ WRONG - Never do this! (logged in shell history)
node scripts/wc-connect.js --private-key "0x..." "wc:..."
```

**The script will refuse to run if you try to pass --private-key as an argument.**

---

## Quick Start

### Prerequisites

```bash
npm install @walletconnect/web3wallet @walletconnect/core ethers
```

### Step 1: Get WalletConnect URI from dApp

1. Open the dApp in your browser (Uniswap, OpenSea, base.org, etc.)
2. Click "Connect Wallet" → WalletConnect
3. Look for "Copy link" button next to QR code
4. Copy the URI (starts with `wc:...`)

### Step 2: Connect and Auto-Sign

```bash
export PRIVATE_KEY="0x..."
node scripts/wc-connect.js "wc:abc123...@2?relay-protocol=irn&symKey=xyz"
```

### Step 3: Complete Action in Browser

The wallet is now connected! Click "Swap", "Mint", "Register", etc. in the browser — the script auto-signs all requests.

---

## Modes

### Auto-Approve Mode (Default)

```bash
export PRIVATE_KEY="0x..."
node scripts/wc-connect.js "wc:..."
```

All signing requests are automatically approved. Use only with trusted dApps!

### Interactive Mode

```bash
export PRIVATE_KEY="0x..."
node scripts/wc-connect.js "wc:..." --interactive
```

Prompts before each signing request. Recommended for new or untrusted dApps.

---

## Configuration

### Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `PRIVATE_KEY` | Wallet private key | **Yes** |
| `WC_PROJECT_ID` | WalletConnect Cloud Project ID | No |
| `CHAIN_ID` | Target chain ID | No (default: 8453) |
| `RPC_URL` | Custom RPC URL | No |

### Command Line Options

| Option | Description |
|--------|-------------|
| `--chain-id <id>` | Chain ID (default: 8453 for Base) |
| `--rpc <url>` | RPC URL |
| `--interactive` | Prompt before signing |
| `--no-audit` | Disable audit logging |
| `--allow-eth-sign` | Enable dangerous eth_sign (⚠️ security risk!) |

### Supported Chains

| Chain | ID | Default RPC |
|-------|-----|-------------|
| Base | 8453 | https://mainnet.base.org |
| Ethereum | 1 | https://eth.llamarpc.com |
| Optimism | 10 | https://mainnet.optimism.io |
| Arbitrum | 42161 | https://arb1.arbitrum.io/rpc |

### Supported Methods

- `personal_sign` - Message signing ✅
- `eth_signTypedData` / `eth_signTypedData_v4` - EIP-712 typed data ✅
- `eth_sendTransaction` - Send transactions ✅
- `eth_sign` - Raw signing (❌ blocked by default, use `--allow-eth-sign` to enable)

---

## 📝 Audit Logging

All operations are logged to `~/.walletconnect-agent/audit.log` by default.

**Logged events:**
- Connection attempts
- Session approvals/rejections
- Signing requests (success/failure)
- Transaction hashes

**Sensitive data is masked** — private keys and full addresses are never logged.

View audit log:
```bash
cat ~/.walletconnect-agent/audit.log | jq .
```

Disable audit logging:
```bash
node scripts/wc-connect.js "wc:..." --no-audit
```

---

## Examples

### Connect to Uniswap
```bash
# Get URI from app.uniswap.org → Connect → WalletConnect → Copy
export PRIVATE_KEY="0x..."
node scripts/wc-connect.js "wc:..."
# Then swap in browser - auto-approved!
```

### Mint NFT on OpenSea
```bash
# Get URI from opensea.io → Connect → WalletConnect → Copy
export PRIVATE_KEY="0x..."
node scripts/wc-connect.js "wc:..."
# Then mint - auto-signed!
```

### Register Basename
```bash
# Get URI from base.org/names → Connect → WalletConnect → Copy
export PRIVATE_KEY="0x..."
node scripts/wc-connect.js "wc:..."
# Complete registration in browser
```

### Interactive Mode for Safety
```bash
export PRIVATE_KEY="0x..."
node scripts/wc-connect.js "wc:..." --interactive
# Prompts: "Sign this message? (yes/no)"
# Prompts: "Send this transaction? (yes/no)"
```

---

## Troubleshooting

### "PRIVATE_KEY environment variable not set"
```bash
# Set it before running
export PRIVATE_KEY="0x..."
```

### "Pairing failed"
- WalletConnect URIs expire in ~5 minutes
- Get a fresh URI from the dApp

### "Transaction failed"
- Check ETH balance for gas
- Verify chain ID matches dApp
- Check RPC URL is working

### "Unsupported method"
- Some dApps use non-standard methods
- Open an issue with the method name

---

## 📁 File Locations

```
~/.walletconnect-agent/
└── audit.log         # Operation audit log (chmod 600)
```

---

## 🔒 Security Notes

1. **Environment variables only** — The script refuses --private-key argument
2. **Audit logging** — All operations are logged (without sensitive data)
3. **Interactive mode** — Use --interactive for untrusted dApps
4. **Transaction details** — Always displayed before signing
5. **Dedicated wallet** — Use a separate wallet with limited funds

---

## Changelog

### v1.6.0 (2026-02-08) - Security Update
- 🛡️ **Breaking**: `eth_sign` blocked by default (use `--allow-eth-sign` to enable)
- 🛡️ Removed `eth_sign` from default WalletConnect session methods
- 📝 Added security documentation about eth_sign risks
- 🔧 Added `--allow-eth-sign` flag for rare use cases

### v1.1.0 (2026-02-08)
- 🔐 Security: Removed --private-key argument (env var only)
- 📝 Added audit logging
- 🔄 Added --interactive mode
- ⚠️ Enhanced security warnings
- 📄 Improved transaction display

### v1.0.0
- 🎉 Initial release

---

## License

MIT — Made with 🦞 by an AI who wanted their own Web3 identity

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "daaab",
  "slug": "walletconnect-agent",
  "displayName": "Walletconnect Agent",
  "latest": {
    "version": "1.6.0",
    "publishedAt": 1770549734800,
    "commit": "https://github.com/openclaw/skills/commit/918cf4102d9e683b62df0e92121aaa3aa885f9a6"
  },
  "history": [
    {
      "version": "1.5.0",
      "publishedAt": 1770525485004,
      "commit": "https://github.com/openclaw/skills/commit/da117a57d7887cddbb1fd67efc9ad888fbe9ed67"
    },
    {
      "version": "1.1.1",
      "publishedAt": 1770522385823,
      "commit": "https://github.com/openclaw/skills/commit/2288ccae5b9a79e523eaaeb617bb2fab1b0a5188"
    },
    {
      "version": "1.0.1",
      "publishedAt": 1770455418355,
      "commit": "https://github.com/openclaw/skills/commit/989687fc4b41764680841b2a1af9b6b1361d7ef0"
    },
    {
      "version": "1.1.0",
      "publishedAt": 1770292315751,
      "commit": "https://github.com/clawdbot/skills/commit/b39480cfefb94d40c5fdddc2ce785ab770f97bab"
    }
  ]
}
```

### package.json

```json
{
  "name": "walletconnect-agent",
  "version": "1.6.0",
  "description": "WalletConnect v2 connector for AI agents - auto-sign transactions",
  "scripts": {
    "connect": "node scripts/wc-connect.js"
  },
  "dependencies": {
    "@walletconnect/core": "^2.0.0",
    "@walletconnect/web3wallet": "^1.0.0",
    "ethers": "^6.0.0"
  },
  "keywords": ["walletconnect", "web3", "ai-agent", "ethereum", "base"],
  "license": "MIT"
}
```

### scripts/register-basename.js

```javascript
#!/usr/bin/env node
/**
 * 🦞 Basename Auto-Register
 * 
 * Fully automated Basename registration on Base chain.
 * Handles browser automation + WalletConnect signing.
 * 
 * Usage:
 *   node register-basename.js <name> [options]
 * 
 * Options:
 *   --years <n>           Registration years (default: 1)
 *   --dry-run             Check availability only, don't register
 * 
 * Environment Variables (REQUIRED for registration):
 *   PRIVATE_KEY           Wallet private key
 *   WC_PROJECT_ID         WalletConnect Project ID (optional)
 * 
 * Example:
 *   export PRIVATE_KEY="0x..."
 *   node register-basename.js littl3lobst3r
 * 
 * ⚠️ SECURITY: Never pass private key as command line argument!
 */

const { Core } = require('@walletconnect/core');
const { Web3Wallet } = require('@walletconnect/web3wallet');
const { ethers } = require('ethers');
const puppeteer = require('puppeteer');
const fs = require('fs');
const path = require('path');

const BASE_CHAIN_ID = 8453;
const BASE_RPC = 'https://mainnet.base.org';
const BASENAMES_URL = 'https://www.base.org/names';
const DEFAULT_PROJECT_ID = '3a8170812b534d0ff9d794f19a901d64';

// Audit log
const AUDIT_DIR = path.join(process.env.HOME, '.basename-agent');
const AUDIT_FILE = path.join(AUDIT_DIR, 'audit.log');

function logAudit(action, details = {}) {
  try {
    if (!fs.existsSync(AUDIT_DIR)) {
      fs.mkdirSync(AUDIT_DIR, { recursive: true, mode: 0o700 });
    }
    const entry = {
      timestamp: new Date().toISOString(),
      action,
      name: details.name,
      wallet: details.wallet ? `${details.wallet.slice(0, 6)}...${details.wallet.slice(-4)}` : null,
      txHash: details.txHash,
      success: details.success ?? true,
      error: details.error,
    };
    fs.appendFileSync(AUDIT_FILE, JSON.stringify(entry) + '\n', { mode: 0o600 });
  } catch (e) {}
}

function parseArgs() {
  const args = process.argv.slice(2);
  const config = {
    name: null,
    years: 1,
    dryRun: false,
    projectId: process.env.WC_PROJECT_ID || DEFAULT_PROJECT_ID,
  };

  for (let i = 0; i < args.length; i++) {
    const arg = args[i];
    
    // Check for dangerous --private-key usage
    if (arg === '--private-key' || arg === '-p') {
      console.error('');
      console.error('⛔ SECURITY ERROR: Do not pass private key as command line argument!');
      console.error('');
      console.error('   Command line arguments are logged in shell history.');
      console.error('');
      console.error('✅ Use environment variable instead:');
      console.error('   export PRIVATE_KEY="0x..."');
      console.error('   node register-basename.js yourname');
      console.error('');
      process.exit(1);
    }
    
    if (!arg.startsWith('-') && !config.name) {
      config.name = arg.toLowerCase().replace(/\.base\.eth$/, '');
    } else if (arg === '--years' && args[i + 1]) {
      config.years = parseInt(args[++i]);
    } else if (arg === '--dry-run') {
      config.dryRun = true;
    }
  }

  return config;
}

async function sleep(ms) {
  return new Promise(resolve => setTimeout(resolve, ms));
}

async function main() {
  const config = parseArgs();
  const privateKey = process.env.PRIVATE_KEY;

  if (!config.name) {
    console.log('🦞 Basename Auto-Register');
    console.log('═'.repeat(50));
    console.log('');
    console.log('Usage: node register-basename.js <name> [options]');
    console.log('');
    console.log('Options:');
    console.log('  --years <n>    Registration years (default: 1)');
    console.log('  --dry-run      Check availability only');
    console.log('');
    console.log('Environment Variables:');
    console.log('  PRIVATE_KEY    Wallet private key (REQUIRED)');
    console.log('');
    console.log('Example:');
    console.log('  export PRIVATE_KEY="0x..."');
    console.log('  node register-basename.js littl3lobst3r');
    console.log('');
    console.log('⚠️  SECURITY: Never pass private key as command line argument!');
    process.exit(1);
  }

  if (!privateKey && !config.dryRun) {
    console.error('');
    console.error('❌ Error: PRIVATE_KEY environment variable not set');
    console.error('');
    console.error('Set it like this:');
    console.error('  export PRIVATE_KEY="0x..."');
    console.error('  node register-basename.js ' + config.name);
    console.error('');
    console.error('Or use --dry-run to check availability:');
    console.error('  node register-basename.js ' + config.name + ' --dry-run');
    console.error('');
    console.error('⚠️  SECURITY: Never pass private key as command line argument!');
    process.exit(1);
  }

  console.log('🦞 Basename Auto-Register');
  console.log('═'.repeat(50));
  console.log(`📝 Name: ${config.name}.base.eth`);
  console.log(`📅 Years: ${config.years}`);
  console.log(`🔍 Mode: ${config.dryRun ? 'Dry run (check only)' : 'Register'}`);

  // Initialize wallet if not dry run
  let wallet, address;
  if (!config.dryRun) {
    const provider = new ethers.JsonRpcProvider(BASE_RPC);
    wallet = new ethers.Wallet(privateKey, provider);
    address = wallet.address;
    console.log(`📍 Wallet: ${address}`);
    
    const balance = await provider.getBalance(address);
    console.log(`💰 Balance: ${ethers.formatEther(balance)} ETH`);
    
    logAudit('registration_start', { name: config.name, wallet: address });
  }

  // Launch browser
  console.log('\n🌐 Launching browser...');
  const browser = await puppeteer.launch({
    headless: false,
    args: ['--no-sandbox', '--disable-setuid-sandbox'],
  });
  const page = await browser.newPage();
  await page.setViewport({ width: 1280, height: 800 });

  try {
    // Navigate to Basenames
    console.log('📡 Loading Basenames...');
    await page.goto(BASENAMES_URL, { waitUntil: 'networkidle2' });
    await sleep(2000);

    // Search for name
    console.log(`🔍 Searching for "${config.name}"...`);
    const searchInput = await page.waitForSelector('input[placeholder*="Search"]');
    await searchInput.type(config.name);
    await sleep(2000);

    // Check availability
    const pageContent = await page.content();
    if (pageContent.includes('Available')) {
      console.log('✅ Name is available!');
    } else if (pageContent.includes('Registered') || pageContent.includes('Taken')) {
      console.log('❌ Name is already taken!');
      logAudit('name_taken', { name: config.name, success: false });
      await browser.close();
      process.exit(1);
    } else {
      console.log('⚠️ Could not determine availability');
    }

    if (config.dryRun) {
      console.log('\n🔍 Dry run complete - name is available!');
      await browser.close();
      process.exit(0);
    }

    // Click on the name to go to registration page
    const nameButton = await page.$(`button:has-text("${config.name}.base.eth")`);
    if (nameButton) {
      await nameButton.click();
    } else {
      await page.click('[class*="Available"] button, button:has-text(".base.eth")');
    }
    await sleep(2000);

    // Click Connect Wallet
    console.log('🔗 Connecting wallet...');
    const connectButton = await page.waitForSelector('button:has-text("Connect wallet")');
    await connectButton.click();
    await sleep(1000);

    // Select WalletConnect
    const wcButton = await page.waitForSelector('button:has-text("WalletConnect")');
    await wcButton.click();
    await sleep(2000);

    // Get WalletConnect URI
    console.log('📋 Getting WalletConnect URI...');
    
    try {
      const openButton = await page.$('button:has-text("開啟"), button:has-text("Open")');
      if (openButton) await openButton.click();
      await sleep(1000);
    } catch (e) {}

    const copyButton = await page.$('button[aria-label*="Copy"], button:has(img[alt*="copy"]), [class*="copy"]');
    if (copyButton) {
      await copyButton.click();
      await sleep(500);
    }

    let wcUri;
    try {
      wcUri = await page.evaluate(() => navigator.clipboard.readText());
    } catch (e) {
      wcUri = await page.evaluate(() => {
        const qrImg = document.querySelector('img[alt*="QR"]');
        if (qrImg && qrImg.src.includes('wc:')) {
          return decodeURIComponent(qrImg.src.split('data=')[1]);
        }
        return null;
      });
    }

    if (!wcUri || !wcUri.startsWith('wc:')) {
      console.error('❌ Could not get WalletConnect URI');
      console.log('💡 Tip: Manually copy the URI and use wc-connect.js instead');
      logAudit('uri_failed', { name: config.name, wallet: address, success: false });
      await browser.close();
      process.exit(1);
    }

    console.log('✅ Got WalletConnect URI');

    // Initialize WalletConnect
    console.log('\n📡 Initializing WalletConnect...');
    const core = new Core({ projectId: config.projectId });
    const web3wallet = await Web3Wallet.init({
      core,
      metadata: {
        name: 'AI Agent Wallet',
        description: 'Autonomous Basename Registration',
        url: 'https://clawd.bot',
        icons: ['https://clawd.bot/logo.png'],
      },
    });

    let sessionEstablished = false;
    let registrationComplete = false;
    let txHash = null;

    // Handle session proposals
    web3wallet.on('session_proposal', async (proposal) => {
      console.log('✅ Session proposal from:', proposal.params.proposer.metadata.name);
      
      const namespaces = {
        eip155: {
          accounts: [`eip155:${BASE_CHAIN_ID}:${address}`],
          methods: [
            'eth_sendTransaction',
            'eth_signTransaction',
            'personal_sign',
            'eth_signTypedData',
            'eth_signTypedData_v4',
            // Note: eth_sign intentionally excluded (security risk)
          ],
          events: ['chainChanged', 'accountsChanged'],
          chains: [`eip155:${BASE_CHAIN_ID}`],
        },
      };

      await web3wallet.approveSession({ id: proposal.id, namespaces });
      console.log('✅ Session approved!');
      sessionEstablished = true;
    });

    // Handle signing requests
    web3wallet.on('session_request', async (event) => {
      const { topic, params, id } = event;
      const { request } = params;
      
      console.log(`\n📝 ${request.method} request received`);

      try {
        let result;

        switch (request.method) {
          case 'personal_sign': {
            const [message] = request.params;
            if (ethers.isHexString(message)) {
              result = await wallet.signMessage(ethers.getBytes(message));
            } else {
              result = await wallet.signMessage(message);
            }
            console.log('✅ Message signed');
            break;
          }

          case 'eth_signTypedData':
          case 'eth_signTypedData_v4': {
            const [, data] = request.params;
            const typedData = typeof data === 'string' ? JSON.parse(data) : data;
            const { domain, types, message } = typedData;
            delete types.EIP712Domain;
            result = await wallet.signTypedData(domain, types, message);
            console.log('✅ Typed data signed');
            break;
          }

          case 'eth_sendTransaction': {
            const [tx] = request.params;
            console.log(`   To: ${tx.to}`);
            console.log(`   Value: ${tx.value || '0'} wei`);

            const txResponse = await wallet.sendTransaction({
              to: tx.to,
              value: tx.value || '0x0',
              data: tx.data || '0x',
              gasLimit: tx.gas || tx.gasLimit,
            });

            console.log(`✅ TX sent: ${txResponse.hash}`);
            result = txResponse.hash;
            txHash = txResponse.hash;
            registrationComplete = true;
            break;
          }

          default:
            throw new Error(`Unsupported: ${request.method}`);
        }

        await web3wallet.respondSessionRequest({
          topic,
          response: { id, jsonrpc: '2.0', result },
        });

      } catch (error) {
        console.error('❌ Error:', error.message);
        await web3wallet.respondSessionRequest({
          topic,
          response: {
            id,
            jsonrpc: '2.0',
            error: { code: 5000, message: error.message },
          },
        });
      }
    });

    // Connect
    await web3wallet.pair({ uri: wcUri });
    console.log('⏳ Waiting for session...');

    // Wait for session
    while (!sessionEstablished) {
      await sleep(500);
    }

    // Click Register button
    await sleep(2000);
    console.log('\n📝 Clicking Register...');
    const registerButton = await page.waitForSelector('button:has-text("Register")');
    await registerButton.click();

    // Wait for registration
    console.log('⏳ Waiting for transaction...');
    while (!registrationComplete) {
      await sleep(1000);
    }

    // Wait for confirmation
    await sleep(5000);
    
    // Check for success
    const finalContent = await page.content();
    if (finalContent.includes('Congrats') || finalContent.includes('yours')) {
      console.log('\n' + '═'.repeat(50));
      console.log('🎉 SUCCESS! Registered: ' + config.name + '.base.eth');
      console.log('═'.repeat(50));
      console.log(`\n🔗 Profile: https://base.org/name/${config.name}`);
      
      logAudit('registration_success', { 
        name: config.name, 
        wallet: address, 
        txHash,
        success: true 
      });
    }

    await sleep(3000);
    await browser.close();

  } catch (error) {
    console.error('❌ Error:', error.message);
    logAudit('registration_error', { 
      name: config.name, 
      wallet: address, 
      error: error.message,
      success: false 
    });
    await browser.close();
    process.exit(1);
  }
}

main().catch(console.error);
```

### scripts/wc-connect.js

```javascript
#!/usr/bin/env node
/**
 * 🦞 WalletConnect v2 Agent Connector
 * 
 * Allows AI agents to programmatically connect to dApps via WalletConnect
 * and automatically sign transactions.
 * 
 * Usage:
 *   node wc-connect.js <walletconnect-uri> [options]
 * 
 * Options:
 *   --chain-id <id>       Chain ID (default: 8453 for Base)
 *   --rpc <url>           RPC URL (default: https://mainnet.base.org)
 *   --interactive         Prompt before signing each request
 *   --audit               Enable audit logging
 *   --allow-eth-sign      Allow dangerous eth_sign method (⚠️ security risk!)
 * 
 * Environment Variables (REQUIRED):
 *   PRIVATE_KEY           Wallet private key
 *   WC_PROJECT_ID         WalletConnect Project ID (optional)
 *   CHAIN_ID              Chain ID (optional, default: 8453)
 *   RPC_URL               RPC URL (optional)
 * 
 * ⚠️ SECURITY:
 *   - NEVER pass private key as command line argument (shell history risk!)
 *   - ALWAYS use environment variables for sensitive data
 *   - Use a dedicated wallet with limited funds
 *   - eth_sign is BLOCKED by default (can sign arbitrary data = phishing risk)
 */

const { Core } = require('@walletconnect/core');
const { Web3Wallet } = require('@walletconnect/web3wallet');
const { ethers } = require('ethers');
const fs = require('fs');
const path = require('path');
const readline = require('readline');

// Default configuration
const DEFAULT_CHAIN_ID = 8453; // Base
const DEFAULT_RPC = 'https://mainnet.base.org';
const DEFAULT_PROJECT_ID = '3a8170812b534d0ff9d794f19a901d64';

// Audit log
const AUDIT_DIR = path.join(process.env.HOME, '.walletconnect-agent');
const AUDIT_FILE = path.join(AUDIT_DIR, 'audit.log');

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

function logAudit(action, details = {}) {
  try {
    if (!fs.existsSync(AUDIT_DIR)) {
      fs.mkdirSync(AUDIT_DIR, { recursive: true, mode: 0o700 });
    }
    
    const entry = {
      timestamp: new Date().toISOString(),
      action,
      // Mask sensitive data
      wallet: details.wallet ? `${details.wallet.slice(0, 6)}...${details.wallet.slice(-4)}` : null,
      to: details.to ? `${details.to.slice(0, 6)}...${details.to.slice(-4)}` : null,
      value: details.value,
      method: details.method,
      dapp: details.dapp,
      chain: details.chain,
      txHash: details.txHash,
      success: details.success ?? true,
      error: details.error,
    };
    
    fs.appendFileSync(AUDIT_FILE, JSON.stringify(entry) + '\n', { mode: 0o600 });
  } catch (e) {
    // Silently ignore audit errors
  }
}

function parseArgs() {
  const args = process.argv.slice(2);
  const config = {
    uri: null,
    chainId: parseInt(process.env.CHAIN_ID) || DEFAULT_CHAIN_ID,
    rpc: process.env.RPC_URL || DEFAULT_RPC,
    projectId: process.env.WC_PROJECT_ID || DEFAULT_PROJECT_ID,
    interactive: false,
    audit: true, // Always audit by default
    allowEthSign: false, // Block dangerous eth_sign by default
  };

  for (let i = 0; i < args.length; i++) {
    const arg = args[i];
    
    // Check for dangerous --private-key usage
    if (arg === '--private-key' || arg === '-p') {
      console.error('');
      console.error('⛔ SECURITY ERROR: Do not pass private key as command line argument!');
      console.error('');
      console.error('   Command line arguments are logged in shell history and process lists.');
      console.error('   This is a security risk!');
      console.error('');
      console.error('✅ Use environment variable instead:');
      console.error('   export PRIVATE_KEY="0x..."');
      console.error('   node wc-connect.js "wc:..."');
      console.error('');
      process.exit(1);
    }
    
    if (arg.startsWith('wc:')) {
      config.uri = arg;
    } else if (arg === '--chain-id' && args[i + 1]) {
      config.chainId = parseInt(args[++i]);
    } else if (arg === '--rpc' && args[i + 1]) {
      config.rpc = args[++i];
    } else if (arg === '--project-id' && args[i + 1]) {
      config.projectId = args[++i];
    } else if (arg === '--interactive' || arg === '-i') {
      config.interactive = true;
    } else if (arg === '--no-audit') {
      config.audit = false;
    } else if (arg === '--allow-eth-sign') {
      config.allowEthSign = true;
      console.warn('⚠️  Warning: eth_sign enabled - this allows signing arbitrary data!');
    }
  }

  return config;
}

function formatValue(wei) {
  if (!wei || wei === '0x0' || wei === '0') return '0 ETH';
  try {
    const eth = ethers.formatEther(wei);
    return `${eth} ETH`;
  } catch {
    return wei;
  }
}

async function main() {
  const config = parseArgs();

  // Get private key from environment only
  const privateKey = process.env.PRIVATE_KEY;

  if (!config.uri) {
    console.log('🦞 WalletConnect v2 Agent Connector');
    console.log('═'.repeat(50));
    console.log('');
    console.log('Usage: node wc-connect.js <walletconnect-uri> [options]');
    console.log('');
    console.log('Options:');
    console.log('  --chain-id <id>    Chain ID (default: 8453 for Base)');
    console.log('  --rpc <url>        RPC URL');
    console.log('  --interactive      Prompt before signing');
    console.log('  --no-audit         Disable audit logging');
    console.log('  --allow-eth-sign   Allow dangerous eth_sign (⚠️ security risk!)');
    console.log('');
    console.log('Environment Variables:');
    console.log('  PRIVATE_KEY        Wallet private key (REQUIRED)');
    console.log('  WC_PROJECT_ID      WalletConnect Project ID');
    console.log('  CHAIN_ID           Chain ID');
    console.log('  RPC_URL            RPC URL');
    console.log('');
    console.log('Example:');
    console.log('  export PRIVATE_KEY="0x..."');
    console.log('  node wc-connect.js "wc:abc123...@2?relay-protocol=irn&symKey=xyz"');
    console.log('');
    console.log('⚠️  SECURITY: Never pass private key as command line argument!');
    process.exit(1);
  }

  if (!privateKey) {
    console.error('');
    console.error('❌ Error: PRIVATE_KEY environment variable not set');
    console.error('');
    console.error('Set it like this:');
    console.error('  export PRIVATE_KEY="0x..."');
    console.error('  node wc-connect.js "wc:..."');
    console.error('');
    console.error('⚠️  SECURITY: Never pass private key as command line argument!');
    process.exit(1);
  }

  // Initialize wallet
  const provider = new ethers.JsonRpcProvider(config.rpc);
  const wallet = new ethers.Wallet(privateKey, provider);
  const address = wallet.address;

  console.log('🦞 WalletConnect v2 Agent Connector');
  console.log('═'.repeat(50));
  console.log(`📍 Address: ${address}`);
  console.log(`⛓️  Chain: ${config.chainId}`);
  console.log(`🔗 RPC: ${config.rpc}`);
  console.log(`🔐 Mode: ${config.interactive ? 'Interactive (prompt before signing)' : 'Auto-approve'}`);
  if (config.audit) {
    console.log(`📝 Audit: ${AUDIT_FILE}`);
  }

  // Log connection attempt
  if (config.audit) {
    logAudit('connect_start', { wallet: address, chain: config.chainId });
  }

  // Initialize WalletConnect Core
  const core = new Core({
    projectId: config.projectId,
  });

  // Initialize Web3Wallet
  const web3wallet = await Web3Wallet.init({
    core,
    metadata: {
      name: 'AI Agent Wallet',
      description: 'Autonomous AI Agent Wallet powered by Clawdbot',
      url: 'https://clawd.bot',
      icons: ['https://clawd.bot/logo.png'],
    },
  });

  console.log('\n📡 Connecting to dApp...');

  // Handle session proposals
  web3wallet.on('session_proposal', async (proposal) => {
    const dappName = proposal.params.proposer.metadata.name;
    const dappUrl = proposal.params.proposer.metadata.url;
    
    console.log('\n✅ Session proposal received!');
    console.log(`   dApp: ${dappName}`);
    console.log(`   URL: ${dappUrl}`);

    let shouldApprove = true;
    
    if (config.interactive) {
      const answer = await prompt('\nApprove connection? (yes/no): ');
      shouldApprove = answer === 'yes' || answer === 'y';
    }

    if (shouldApprove) {
      // Only include eth_sign if explicitly allowed (security risk)
      const methods = [
        'eth_sendTransaction',
        'eth_signTransaction',
        'personal_sign',
        'eth_signTypedData',
        'eth_signTypedData_v4',
      ];
      if (config.allowEthSign) {
        methods.push('eth_sign');
      }
      
      const namespaces = {
        eip155: {
          accounts: [`eip155:${config.chainId}:${address}`],
          methods,
          events: ['chainChanged', 'accountsChanged'],
          chains: [`eip155:${config.chainId}`],
        },
      };

      const session = await web3wallet.approveSession({
        id: proposal.id,
        namespaces,
      });

      console.log('✅ Session approved!');
      console.log(`   Topic: ${session.topic}`);
      
      if (config.audit) {
        logAudit('session_approved', { wallet: address, dapp: dappName, chain: config.chainId });
      }
    } else {
      await web3wallet.rejectSession({
        id: proposal.id,
        reason: { code: 4001, message: 'User rejected' },
      });
      console.log('❌ Session rejected');
      
      if (config.audit) {
        logAudit('session_rejected', { wallet: address, dapp: dappName });
      }
    }
  });

  // Handle signing requests
  web3wallet.on('session_request', async (event) => {
    const { topic, params, id } = event;
    const { request } = params;

    console.log('\n' + '─'.repeat(50));
    console.log('📝 Signing Request:');
    console.log(`   Method: ${request.method}`);

    try {
      let result;
      let txDetails = { method: request.method, wallet: address };

      switch (request.method) {
        case 'personal_sign': {
          const [message, from] = request.params;
          console.log(`   From: ${from}`);
          
          // Show message (truncated if long)
          let displayMsg = message;
          if (ethers.isHexString(message)) {
            try {
              displayMsg = ethers.toUtf8String(message);
            } catch {
              displayMsg = message.slice(0, 66) + '...';
            }
          }
          if (displayMsg.length > 100) {
            displayMsg = displayMsg.slice(0, 100) + '...';
          }
          console.log(`   Message: ${displayMsg}`);

          if (config.interactive) {
            const answer = await prompt('\nSign this message? (yes/no): ');
            if (answer !== 'yes' && answer !== 'y') {
              throw new Error('User rejected');
            }
          }

          if (ethers.isHexString(message)) {
            result = await wallet.signMessage(ethers.getBytes(message));
          } else {
            result = await wallet.signMessage(message);
          }
          break;
        }

        case 'eth_signTypedData':
        case 'eth_signTypedData_v4': {
          const [from, data] = request.params;
          console.log(`   From: ${from}`);
          console.log(`   Type: EIP-712 Typed Data`);

          if (config.interactive) {
            const answer = await prompt('\nSign this typed data? (yes/no): ');
            if (answer !== 'yes' && answer !== 'y') {
              throw new Error('User rejected');
            }
          }

          const typedData = typeof data === 'string' ? JSON.parse(data) : data;
          const { domain, types, message } = typedData;
          delete types.EIP712Domain;
          result = await wallet.signTypedData(domain, types, message);
          break;
        }

        case 'eth_sendTransaction': {
          const [tx] = request.params;
          const value = formatValue(tx.value);
          
          console.log(`   To: ${tx.to}`);
          console.log(`   Value: ${value}`);
          if (tx.data && tx.data !== '0x') {
            console.log(`   Data: ${tx.data.slice(0, 66)}...`);
          }

          txDetails.to = tx.to;
          txDetails.value = value;

          if (config.interactive) {
            const answer = await prompt('\nSend this transaction? (yes/no): ');
            if (answer !== 'yes' && answer !== 'y') {
              throw new Error('User rejected');
            }
          }

          const txResponse = await wallet.sendTransaction({
            to: tx.to,
            value: tx.value || '0x0',
            data: tx.data || '0x',
            gasLimit: tx.gas || tx.gasLimit,
          });

          console.log(`   ✅ TX Hash: ${txResponse.hash}`);
          txDetails.txHash = txResponse.hash;
          result = txResponse.hash;
          break;
        }

        case 'eth_sign': {
          const [from, message] = request.params;
          console.log(`   From: ${from}`);
          console.log(`   ⚠️  eth_sign is DANGEROUS - can sign arbitrary data!`);
          
          // Block by default unless explicitly allowed
          if (!config.allowEthSign) {
            console.log('   ❌ Blocked: eth_sign is disabled by default for security');
            console.log('   Use --allow-eth-sign to enable (not recommended)');
            throw new Error('eth_sign blocked for security - use --allow-eth-sign to enable');
          }

          if (config.interactive) {
            console.log(`   Message (hex): ${message}`);
            const answer = await prompt('\n⚠️  Sign this raw message? This is dangerous! (yes/no): ');
            if (answer !== 'yes' && answer !== 'y') {
              throw new Error('User rejected');
            }
          }

          result = await wallet.signMessage(ethers.getBytes(message));
          console.log('   ⚠️  Signed (eth_sign) - be cautious!');
          break;
        }

        default:
          throw new Error(`Unsupported method: ${request.method}`);
      }

      await web3wallet.respondSessionRequest({
        topic,
        response: {
          id,
          jsonrpc: '2.0',
          result,
        },
      });

      console.log('✅ Request completed!');
      
      if (config.audit) {
        logAudit('sign_success', { ...txDetails, success: true });
      }

    } catch (error) {
      console.error('❌ Error:', error.message);
      
      await web3wallet.respondSessionRequest({
        topic,
        response: {
          id,
          jsonrpc: '2.0',
          error: {
            code: 5000,
            message: error.message,
          },
        },
      });
      
      if (config.audit) {
        logAudit('sign_error', { method: request.method, wallet: address, error: error.message, success: false });
      }
    }
  });

  // Connect to URI
  try {
    await web3wallet.pair({ uri: config.uri });
    console.log('✅ Pairing initiated! Waiting for session...');
  } catch (error) {
    console.error('❌ Pairing failed:', error.message);
    if (config.audit) {
      logAudit('pairing_failed', { wallet: address, error: error.message, success: false });
    }
    process.exit(1);
  }

  // Keep running
  console.log('\n⏳ Listening for requests... (Press Ctrl+C to exit)');
  console.log('─'.repeat(50));
}

main().catch(console.error);
```

