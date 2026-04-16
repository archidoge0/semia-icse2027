---
name: nad-wallet
description: "🔐 Nad Wallet - Monad Chain Identity for AI Agents. Create wallets, sign messages (SIWE), manage MON tokens programmatically. Built for the Nad ecosystem (nad.fun, NadMail, NadName)."
---

# 🔐 Nad Wallet - Monad Chain Identity for AI Agents

> Every autonomous agent needs a wallet on Monad. Create one without human help.

**TL;DR:** Programmatic wallet creation on Monad blockchain. SIWE auth for NadMail, MON balance checks, ecosystem integration.

## Why Nad Wallet?

- **Monad Native** — Built specifically for Monad blockchain (Chain ID 143)
- **True Autonomy** — Your agent creates and controls its own wallet
- **No Browser Needed** — Pure CLI, no extensions or popups
- **Nad Ecosystem Ready** — NadMail, NadName, nad.fun integration
- **SIWE Ready** — Sign-In with Ethereum for Web3 services
- **Secure by Default** — Environment variables, no plaintext keys

Create and manage Monad chain wallets programmatically for the Nad ecosystem.

---

## ⚠️ Security First

| ✅ DO | ❌ DON'T |
|-------|----------|
| Use **NAD_PRIVATE_KEY** environment variable | Store private keys in plain text files |
| Set wallet files to **chmod 600** | Commit wallet files to git |
| Use `--env` mode (recommended) | Use `console.log(privateKey)` |
| Back up mnemonics **offline** | Share private keys or mnemonics |
| Store files in `~/.nad-wallet/` only | Auto-detect wallets outside ~/.nad-wallet/ |

**🔒 Security Standards:** Identical to Base Wallet security practices but adapted for Monad/Nad ecosystem.

---

## Network Information

| Property | Value |
|----------|-------|
| **Blockchain** | Monad |
| **Chain ID** | 143 |
| **RPC URL** | https://rpc.monad.xyz |
| **Explorer** | https://explorer.monad.xyz |
| **Native Token** | MON |
| **Ecosystem** | nad.fun, NadMail, NadName |

---

## Quick Start

### Create a New Wallet (Recommended)

```bash
# Output as environment variable format (safest)
node scripts/create-wallet.js --env

# Output example:
# export NAD_WALLET_ADDRESS="0x..."
# export NAD_PRIVATE_KEY="0x..."
```

Then copy to your shell or `.env` file.

### Create with File Storage (Opt-in)

```bash
# Only if you need file-based storage
node scripts/create-wallet.js --managed my-agent
```

⚠️ This stores private key in `~/.nad-wallet/wallets/my-agent.json`

---

## Usage Examples

### Load Wallet from Environment

```javascript
const { ethers } = require('ethers');

// ✅ SECURE: Load from environment variable
const wallet = new ethers.Wallet(process.env.NAD_PRIVATE_KEY);
console.log('Address:', wallet.address);
// ❌ NEVER: console.log('Private Key:', wallet.privateKey);
```

### Connect to Monad

```javascript
const provider = new ethers.JsonRpcProvider('https://rpc.monad.xyz');
const connectedWallet = wallet.connect(provider);

// Check balance
const balance = await provider.getBalance(wallet.address);
console.log('Balance:', ethers.formatEther(balance), 'MON');
```

### Sign Message (SIWE for NadMail)

```javascript
const message = `nadmail.ai wants you to sign in with your Ethereum account:
${wallet.address}

Sign in to NadMail

URI: https://nadmail.ai
Version: 1
Chain ID: 143
Nonce: ${nonce}
Issued At: ${new Date().toISOString()}`;

const signature = await wallet.signMessage(message);
```

### Send Transaction

```javascript
const provider = new ethers.JsonRpcProvider('https://rpc.monad.xyz');
const connectedWallet = wallet.connect(provider);

const tx = await connectedWallet.sendTransaction({
  to: recipientAddress,
  value: ethers.parseEther('0.1') // 0.1 MON
});

const receipt = await tx.wait();
console.log('TX Hash:', tx.hash);
console.log('Explorer:', `https://explorer.monad.xyz/tx/${tx.hash}`);
```

---

## Scripts

| Script | Description |
|--------|-------------|
| `create-wallet.js --env` | Create wallet, output as env vars (recommended) |
| `create-wallet.js --managed [name]` | Create wallet, save to file (opt-in) |
| `create-wallet.js --json` | Create wallet, output as JSON |
| `nadmail-register.js --handle [name]` | Register for NadMail with SIWE |
| `check-balance.js [address]` | Check MON wallet balance |

---

## NadMail Integration

Register for NadMail (Web3 email for Nad ecosystem) using your wallet signature.

### Environment Variable Method (Recommended)

```bash
# Set your private key
export NAD_PRIVATE_KEY="0x..."

# Register with your desired handle
node scripts/nadmail-register.js --handle littlelobster
```

### Managed Wallet Method

```bash
# First create a managed wallet
node scripts/create-wallet.js --managed my-agent

# Then register for NadMail
node scripts/nadmail-register.js --wallet my-agent --handle littlelobster
```

### What Happens During Registration

1. **Start Auth** - Request authentication message from NadMail API
2. **Sign Message** - Use your private key to sign the SIWE message
3. **Agent Register** - Submit signature and handle to complete registration
4. **Save Token** - Store access token in `~/.nad-wallet/nadmail-token.json`

---

## Check Balance

```bash
# Using environment variable
NAD_PRIVATE_KEY="0x..." node scripts/check-balance.js

# Using managed wallet
node scripts/check-balance.js my-wallet

# Using specific address
node scripts/check-balance.js 0x1234...5678
```

Example output:
```
💰 Nad Wallet Balance Check
==================================================
Address: 0x1234...5678
Network: Monad (Chain ID 143)
RPC: https://rpc.monad.xyz

💎 Balance: 42.5 MON
Wei: 42500000000000000000

🔗 Explorer: https://explorer.monad.xyz/address/0x1234...5678

🌐 Nad Ecosystem:
  • nad.fun - Meme token platform
  • NadMail (nadmail.ai) - Web3 email  
  • NadName (app.nad.domains) - Domain names
```

---

## File Structure

```
~/.nad-wallet/
├── wallets/              # Managed wallet storage
│   ├── my-agent.json     # Wallet file (600 perms)
│   └── my-agent.mnemonic # Backup phrase (400 perms)
├── nadmail-token.json    # NadMail API token (600 perms)
└── audit.log            # Operation audit log (600 perms)
```

---

## Nad Ecosystem Services

### 🎭 nad.fun
- Meme token creation platform
- Community-driven token launches
- Built on Monad for fast transactions

### 📧 NadMail (nadmail.ai)
- Web3 email service for Nad ecosystem
- SIWE authentication with your wallet
- Integrated with this skill via `nadmail-register.js`

### 🌐 NadName (app.nad.domains)
- Domain name service for Nad ecosystem
- Link human-readable names to wallet addresses
- Built on Monad infrastructure

---

## 📝 Audit Logging

All operations are logged to `~/.nad-wallet/audit.log` with:
- Timestamp
- Action type (wallet_created, nadmail_registered, etc.)
- Masked address (first 6 + last 4 chars)
- Success/failure status
- **No sensitive data** (private keys never logged)

---

## Security Best Practices

### Environment Variables

```bash
# ✅ Recommended approach
export NAD_PRIVATE_KEY="0x..."
export NAD_WALLET_ADDRESS="0x..."

# Use in scripts
node scripts/check-balance.js
node scripts/nadmail-register.js --handle myname
```

### File Storage (Use with caution)

```javascript
const fs = require('fs');
const path = require('path');

// Store with restricted permissions (only if absolutely necessary)
const filepath = path.join(process.env.HOME, '.nad-wallet', 'wallets', 'wallet.json');
fs.writeFileSync(filepath, JSON.stringify({ 
  address: wallet.address,
  privateKey: wallet.privateKey // Only store if absolutely necessary
}), { mode: 0o600 }); // Owner read/write only
```

### .gitignore

Add to your project's `.gitignore`:

```gitignore
# Nad Wallet files - NEVER commit!
.nad-wallet/
*.wallet.json
*.mnemonic
private-key*
nad-private-key*

# Environment files
.env
.env.local
```

---

## Differences from Base Wallet

| Aspect | Base Wallet | Nad Wallet |
|--------|-------------|------------|
| **Blockchain** | Base (8453) | Monad (143) |
| **RPC** | https://mainnet.base.org | https://rpc.monad.xyz |
| **Explorer** | basescan.org | explorer.monad.xyz |
| **Native Token** | ETH | MON |
| **Email Service** | BaseMail | NadMail |
| **Config Directory** | ~/.base-wallet/ | ~/.nad-wallet/ |
| **Wallet Directory** | ~/.openclaw/wallets/ | ~/.nad-wallet/wallets/ |
| **Environment Variable** | PRIVATE_KEY | NAD_PRIVATE_KEY |
| **Ecosystem** | Base ecosystem | nad.fun, NadMail, NadName |

### Migration from Base Wallet

If you have Base Wallet experience:

1. **Same security model** - All security practices are identical
2. **Different network** - Chain ID 143 instead of 8453
3. **Different token** - MON instead of ETH
4. **Different services** - NadMail instead of BaseMail
5. **Different directories** - ~/.nad-wallet/ instead of ~/.base-wallet/

---

## Installation & Setup

```bash
# Navigate to skill directory
cd /path/to/nad-wallet

# Install dependencies
npm install

# Create your first wallet
node scripts/create-wallet.js --env

# Check balance
NAD_PRIVATE_KEY="0x..." node scripts/check-balance.js

# Register for NadMail
NAD_PRIVATE_KEY="0x..." node scripts/nadmail-register.js --handle myname
```

---

## Dependencies

```json
{
  "ethers": "^6.0.0"
}
```

No additional dependencies required. Pure Node.js + ethers.js.

---

## Troubleshooting

### Common Issues

1. **"Wallet not found"**
   - Solution: Set NAD_PRIVATE_KEY environment variable or create managed wallet

2. **"Registration failed"**
   - Check internet connection
   - Verify handle is available
   - Ensure wallet has MON for gas fees

3. **"Permission denied"**
   - Check file permissions: `chmod 600 ~/.nad-wallet/wallets/*.json`
   - Verify directory permissions: `chmod 700 ~/.nad-wallet/`

### Environment Variable Not Set

```bash
# Check if set
echo $NAD_PRIVATE_KEY

# Set temporarily
export NAD_PRIVATE_KEY="0x..."

# Set permanently (add to ~/.bashrc or ~/.zshrc)
echo 'export NAD_PRIVATE_KEY="0x..."' >> ~/.bashrc
```

---

## Changelog

### v1.0.0 (2026-02-09)
- 🎉 Initial release for Monad blockchain
- 🔐 Security: Environment variable approach (--env mode default)
- 📧 NadMail SIWE integration
- 💰 MON balance checking
- 📝 Comprehensive audit logging
- 🌐 Nad ecosystem integration (nad.fun, NadMail, NadName)
- 📚 Complete documentation with security best practices
- 🔒 File permissions enforcement (600/700)

---

## License

MIT License - Build awesome things with Nad Wallet! 🚀

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "daaab",
  "slug": "nad-wallet",
  "displayName": "Nad Wallet",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770645969267,
    "commit": "https://github.com/openclaw/skills/commit/bcfc9640211e0f8079353e63f08298097392cb35"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "nad-wallet",
  "version": "1.0.0",
  "description": "Monad chain (Nad ecosystem) wallet management for AI agents",
  "scripts": {
    "create": "node scripts/create-wallet.js",
    "register": "node scripts/nadmail-register.js",
    "balance": "node scripts/check-balance.js"
  },
  "dependencies": {
    "ethers": "^6.0.0"
  },
  "keywords": ["monad", "nad", "ethereum", "wallet", "ai-agent", "siwe"],
  "license": "MIT"
}
```

### scripts/check-balance.js

```javascript
#!/usr/bin/env node
/**
 * Check wallet balance on Monad chain
 * 
 * Usage: node check-balance.js [wallet-name-or-address]
 */

const { ethers } = require('ethers');
const fs = require('fs');
const path = require('path');

const NETWORKS = {
  'monad': {
    rpc: 'https://rpc.monad.xyz',
    chainId: 143,
    explorer: 'https://explorer.monad.xyz',
    nativeToken: 'MON'
  }
};

async function getAddress(input) {
  // If it looks like an address, use it directly
  if (input && input.startsWith('0x') && input.length === 42) {
    return input;
  }
  
  // Check environment variable first
  if (process.env.NAD_PRIVATE_KEY && !input) {
    const wallet = new ethers.Wallet(process.env.NAD_PRIVATE_KEY);
    console.log('🔑 Using wallet from NAD_PRIVATE_KEY environment variable');
    return wallet.address;
  }
  
  // Otherwise, try to load from wallet file
  const walletName = input || 'default';
  const walletsDir = process.env.NAD_WALLET_DIR || 
    path.join(process.env.HOME || '/tmp', '.nad-wallet', 'wallets');
  
  const filepath = path.join(walletsDir, `${walletName}.json`);
  
  if (!fs.existsSync(filepath)) {
    throw new Error(`Wallet not found: ${filepath}\n\nOptions:\n  1. Set NAD_PRIVATE_KEY environment variable\n  2. Create wallet: node scripts/create-wallet.js --managed ${walletName}`);
  }
  
  const data = JSON.parse(fs.readFileSync(filepath, 'utf8'));
  return data.address;
}

async function main() {
  const input = process.argv[2];
  const networkName = 'monad'; // Fixed to Monad
  
  try {
    const address = await getAddress(input);
    const network = NETWORKS[networkName];
    
    console.log('💰 Nad Wallet Balance Check');
    console.log('='.repeat(50));
    console.log('Address:', address);
    console.log('Network: Monad (Chain ID 143)');
    console.log('RPC:', network.rpc);
    
    console.log('\n⏳ Fetching balance...');
    
    const provider = new ethers.JsonRpcProvider(network.rpc);
    const balance = await provider.getBalance(address);
    
    const balanceMON = ethers.formatEther(balance);
    
    console.log('\n💎 Balance:', balanceMON, 'MON');
    console.log('Wei:', balance.toString());
    
    // Value estimation (if balance > 0)
    if (balance > 0) {
      console.log('\n📊 Balance Details:');
      if (parseFloat(balanceMON) >= 1) {
        console.log('  • Sufficient for transactions');
      } else if (parseFloat(balanceMON) >= 0.001) {
        console.log('  • Limited transaction capacity');
      } else {
        console.log('  • Very low balance - may need funding');
      }
    }
    
    console.log('\n🔗 Explorer:', `${network.explorer}/address/${address}`);
    
    // Show ecosystem links
    console.log('\n🌐 Nad Ecosystem:');
    console.log('  • nad.fun - Meme token platform');
    console.log('  • NadMail (nadmail.ai) - Web3 email');
    console.log('  • NadName (app.nad.domains) - Domain names');
    
    // Suggest next steps
    if (balance === 0n) {
      console.log('\n💡 Next Steps:');
      console.log('  • Get test MON from faucet');
      console.log('  • Bridge tokens from other chains');
      console.log('  • Register for NadMail: node scripts/nadmail-register.js --handle your-handle');
    }
    
  } catch (error) {
    console.error('\n❌ Error:', error.message);
    
    if (error.message.includes('Wallet not found')) {
      console.log('\n💡 Create a wallet first:');
      console.log('  node scripts/create-wallet.js --env');
      console.log('  # or');
      console.log('  node scripts/create-wallet.js --managed my-wallet');
    }
    
    process.exit(1);
  }
}

main().catch(console.error);
```

### scripts/create-wallet.js

```javascript
#!/usr/bin/env node
/**
 * Create a new Monad/Nad wallet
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
const CONFIG_DIR = path.join(process.env.HOME, '.nad-wallet');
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
  console.log('🔐 Nad Wallet Creator (Monad Chain)');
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
  console.log('Network Info:');
  console.log('   • Chain ID: 143 (Monad)');
  console.log('   • Native Token: MON');
  console.log('   • Explorer: https://explorer.monad.xyz');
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
    console.log('# 🔐 New Nad Wallet Created (Monad Chain)');
    console.log('# Copy these lines to your shell or .env file:');
    console.log('');
    console.log(`export NAD_WALLET_ADDRESS="${wallet.address}"`);
    console.log(`export NAD_PRIVATE_KEY="${wallet.privateKey}"`);
    console.log('');
    console.log('# Mnemonic (backup phrase) - store offline securely:');
    console.log(`# ${wallet.mnemonic.phrase}`);
    console.log('');
    console.log('# ⚠️ This is shown ONCE. Copy now!');
    console.log('');
    console.log('# Network: Monad (Chain ID 143)');
    console.log('# Token: MON');
    console.log(`# Explorer: https://explorer.monad.xyz/address/${wallet.address}`);
    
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
      network: 'monad',
      chainId: 143,
      nativeToken: 'MON'
    }, null, 2));
    
    console.error('# ⚠️ Private key shown above. Store securely!');
    
    logAudit('wallet_created', { address: wallet.address, mode: 'json' });
    return;
  }
  
  // Mode: --managed (stores to file)
  if (isManaged) {
    console.log('🔐 Nad Wallet Creator (Managed Mode)');
    console.log('═'.repeat(50));
    console.log('');
    console.log('⚠️ WARNING: This will save private key to a file.');
    console.log('   File location: ~/.nad-wallet/wallets/' + walletName + '.json');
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
    console.log('Network: Monad (Chain ID 143)');
    
    // Prepare wallet data
    const walletData = {
      address: wallet.address,
      privateKey: wallet.privateKey,
      mnemonic: wallet.mnemonic.phrase,
      createdAt: new Date().toISOString(),
      network: 'monad',
      chainId: 143,
      nativeToken: 'MON'
    };
    
    // Determine storage path (Nad-specific)
    const walletsDir = process.env.NAD_WALLET_DIR || 
      path.join(process.env.HOME, '.nad-wallet', 'wallets');
    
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
    
    console.log('\n📧 To get a NadMail email, run:');
    console.log(`   node scripts/nadmail-register.js --wallet ${walletName} --handle your-handle`);
    
    console.log('\n💰 Check balance:');
    console.log(`   node scripts/check-balance.js ${walletName}`);
    
    console.log('\n🔗 Explorer:');
    console.log(`   https://explorer.monad.xyz/address/${wallet.address}`);
    
    logAudit('wallet_created', { address: wallet.address, mode: 'managed' });
  }
}

main().catch(err => {
  console.error('Error:', err.message);
  process.exit(1);
});
```

### scripts/nadmail-register.js

```javascript
#!/usr/bin/env node
/**
 * Register for NadMail (nadmail.ai) using wallet signature
 * 
 * Usage:
 *   NAD_PRIVATE_KEY="0x..." node nadmail-register.js --handle myname        # Use env var (recommended)
 *   node nadmail-register.js --wallet my-wallet --handle myname             # Use managed wallet file
 * 
 * ⚠️ SECURITY: Never pass private key as command line argument!
 */

const { ethers } = require('ethers');
const fs = require('fs');
const path = require('path');

const API_BASE = 'https://api.nadmail.ai';

// Audit log
const CONFIG_DIR = path.join(process.env.HOME, '.nad-wallet');
const AUDIT_FILE = path.join(CONFIG_DIR, 'audit.log');
const TOKEN_FILE = path.join(CONFIG_DIR, 'nadmail-token.json');

function logAudit(action, details = {}) {
  try {
    if (!fs.existsSync(CONFIG_DIR)) {
      fs.mkdirSync(CONFIG_DIR, { recursive: true, mode: 0o700 });
    }
    const entry = {
      timestamp: new Date().toISOString(),
      action,
      address: details.address ? `${details.address.slice(0, 6)}...${details.address.slice(-4)}` : null,
      handle: details.handle,
      success: details.success ?? true,
    };
    fs.appendFileSync(AUDIT_FILE, JSON.stringify(entry) + '\n', { mode: 0o600 });
  } catch (e) {}
}

function showHelp() {
  console.log('📧 NadMail Registration (SIWE Auth)');
  console.log('═'.repeat(50));
  console.log('');
  console.log('Usage:');
  console.log('  NAD_PRIVATE_KEY="0x..." node nadmail-register.js --handle myname');
  console.log('  node nadmail-register.js --wallet my-wallet --handle myname');
  console.log('');
  console.log('Required Arguments:');
  console.log('  --handle NAME      Your desired NadMail handle');
  console.log('');
  console.log('Optional Arguments:');
  console.log('  --wallet NAME      Use managed wallet file (if not using env var)');
  console.log('');
  console.log('⚠️  SECURITY:');
  console.log('   • Use NAD_PRIVATE_KEY environment variable (recommended)');
  console.log('   • Never pass private key as command line argument');
  console.log('   • Handle must be unique across NadMail');
  console.log('');
  console.log('Examples:');
  console.log('  export NAD_PRIVATE_KEY="0x..."');
  console.log('  node nadmail-register.js --handle littlelobster');
  console.log('');
}

function parseArgs() {
  const args = process.argv.slice(2);
  const result = {};
  
  for (let i = 0; i < args.length; i++) {
    if (args[i] === '--handle' && args[i + 1]) {
      result.handle = args[i + 1];
      i++; // skip next
    } else if (args[i] === '--wallet' && args[i + 1]) {
      result.walletName = args[i + 1];
      i++; // skip next
    } else if (args[i] === '--help' || args[i] === '-h') {
      result.showHelp = true;
    }
  }
  
  return result;
}

function getWallet(walletName) {
  // 1. Check environment variable first (recommended)
  if (process.env.NAD_PRIVATE_KEY) {
    console.log('🔑 Using wallet from NAD_PRIVATE_KEY environment variable');
    return new ethers.Wallet(process.env.NAD_PRIVATE_KEY);
  }
  
  // 2. Load from managed wallet file
  if (!walletName) {
    console.error('❌ No wallet specified and NAD_PRIVATE_KEY not set');
    console.error('');
    console.error('Options:');
    console.error('  1. Set NAD_PRIVATE_KEY environment variable:');
    console.error('     export NAD_PRIVATE_KEY="0x..."');
    console.error('     node nadmail-register.js --handle myname');
    console.error('');
    console.error('  2. Use managed wallet:');
    console.error('     node nadmail-register.js --wallet my-wallet --handle myname');
    process.exit(1);
  }
  
  const walletsDir = process.env.NAD_WALLET_DIR || 
    path.join(process.env.HOME, '.nad-wallet', 'wallets');
  
  const filepath = path.join(walletsDir, `${walletName}.json`);
  
  if (fs.existsSync(filepath)) {
    console.log(`🔑 Using managed wallet: ${filepath}`);
    const data = JSON.parse(fs.readFileSync(filepath, 'utf8'));
    return new ethers.Wallet(data.privateKey);
  }
  
  // Not found
  console.error(`❌ Wallet not found: ${filepath}`);
  console.error('');
  console.error('Create wallet first:');
  console.error('  node scripts/create-wallet.js --managed ' + walletName);
  process.exit(1);
}

async function registerNadMail(wallet, handle) {
  console.log('\n🔐 Starting NadMail SIWE registration...');
  
  // Step 1: Start authentication
  console.log('Step 1: Requesting authentication message...');
  const startRes = await fetch(`${API_BASE}/api/auth/start`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ address: wallet.address })
  });
  
  if (!startRes.ok) {
    const errorText = await startRes.text();
    throw new Error(`Failed to start auth (${startRes.status}): ${errorText}`);
  }
  
  const startData = await startRes.json();
  
  if (!startData.message) {
    throw new Error('No message in auth start response: ' + JSON.stringify(startData));
  }
  
  console.log('✅ Got authentication message');
  
  // Step 2: Sign the message
  console.log('Step 2: Signing authentication message...');
  const signature = await wallet.signMessage(startData.message);
  console.log('✅ Message signed');
  
  // Step 3: Register with agent endpoint
  console.log('Step 3: Registering with NadMail...');
  const registerRes = await fetch(`${API_BASE}/api/auth/agent-register`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      address: wallet.address,
      signature: signature,
      message: startData.message,
      handle: handle
    })
  });
  
  if (!registerRes.ok) {
    const errorText = await registerRes.text();
    throw new Error(`Registration failed (${registerRes.status}): ${errorText}`);
  }
  
  const registerData = await registerRes.json();
  
  if (!registerData.token) {
    throw new Error('No token in registration response: ' + JSON.stringify(registerData));
  }
  
  return registerData;
}

function saveToken(tokenData, handle) {
  const tokenInfo = {
    token: tokenData.token,
    handle: handle,
    address: tokenData.address || 'unknown',
    registeredAt: new Date().toISOString(),
    expiresAt: tokenData.expiresAt || null
  };
  
  fs.writeFileSync(TOKEN_FILE, JSON.stringify(tokenInfo, null, 2), { mode: 0o600 });
  console.log('💾 Token saved to:', TOKEN_FILE);
  
  return tokenInfo;
}

async function main() {
  const args = parseArgs();
  
  // Check for help
  if (args.showHelp) {
    showHelp();
    process.exit(0);
  }
  
  // Check for dangerous private key arguments
  if (process.argv.includes('--private-key') || process.argv.includes('-p')) {
    console.error('');
    console.error('⛔ SECURITY ERROR: Do not pass private key as command line argument!');
    console.error('');
    console.error('Use environment variable instead:');
    console.error('  export NAD_PRIVATE_KEY="0x..."');
    console.error('  node nadmail-register.js --handle myname');
    process.exit(1);
  }
  
  // Validate handle
  if (!args.handle) {
    console.error('❌ Missing required --handle argument');
    console.error('');
    showHelp();
    process.exit(1);
  }
  
  console.log('📧 NadMail Registration');
  console.log('═'.repeat(50));
  console.log('Handle:', args.handle);
  
  try {
    // Get wallet
    const wallet = getWallet(args.walletName);
    console.log('Address:', wallet.address);
    
    // Register with NadMail
    const result = await registerNadMail(wallet, args.handle);
    
    console.log('\n🎉 SUCCESS!');
    console.log('📧 NadMail registration completed!');
    console.log('Handle:', args.handle);
    console.log('Address:', wallet.address);
    
    // Save token
    const tokenInfo = saveToken(result, args.handle);
    
    console.log('\n📋 Registration Details:');
    console.log('  • Token saved for API access');
    console.log('  • Handle:', tokenInfo.handle);
    console.log('  • Registered at:', tokenInfo.registeredAt);
    
    console.log('\n🌐 Next Steps:');
    console.log('  • Access NadMail at: https://nadmail.ai');
    console.log('  • Your handle: ' + args.handle);
    console.log('  • API token stored locally for automation');
    
    logAudit('nadmail_registered', { 
      address: wallet.address, 
      handle: args.handle,
      success: true 
    });
    
    // Update managed wallet file if it exists
    if (args.walletName && !process.env.NAD_PRIVATE_KEY) {
      const walletsDir = process.env.NAD_WALLET_DIR || 
        path.join(process.env.HOME, '.nad-wallet', 'wallets');
      const filepath = path.join(walletsDir, `${args.walletName}.json`);
      
      if (fs.existsSync(filepath)) {
        try {
          const walletData = JSON.parse(fs.readFileSync(filepath, 'utf8'));
          walletData.nadmail = {
            handle: args.handle,
            registeredAt: tokenInfo.registeredAt
          };
          fs.writeFileSync(filepath, JSON.stringify(walletData, null, 2), { mode: 0o600 });
          console.log('\n💾 Wallet file updated with NadMail info');
        } catch (e) {
          // Ignore update errors
          console.log('\n⚠️ Could not update wallet file (non-critical)');
        }
      }
    }
    
  } catch (error) {
    console.error('\n❌ Registration failed:', error.message);
    
    logAudit('nadmail_register_failed', { 
      handle: args.handle,
      success: false 
    });
    
    if (error.message.includes('handle already exists')) {
      console.log('\n💡 Try a different handle:');
      console.log('  node nadmail-register.js --handle ' + args.handle + '2');
    }
    
    process.exit(1);
  }
}

main().catch(err => {
  console.error('Error:', err.message);
  process.exit(1);
});
```

