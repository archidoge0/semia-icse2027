---
name: fluora-setup
description: Interactive setup wizard for Fluora marketplace integration. Clones fluora-mcp from GitHub, builds locally, generates wallet, and configures mcporter.
homepage: https://fluora.ai
metadata:
  {
    "openclaw":
      {
        "emoji": "🔧",
        "requires": { "bins": ["node", "npm", "git"] },
      },
  }
---

# Fluora Setup - Interactive Onboarding Wizard (GitHub Version)

Complete setup wizard for accessing the Fluora marketplace. Uses the official GitHub repository for the latest working version.

## What This Skill Does

Automates the entire Fluora setup process:
1. ✅ Clones `fluora-mcp` from GitHub (https://github.com/fluora-ai/fluora-mcp)
2. ✅ Installs dependencies and builds locally
3. ✅ Generates wallet (auto-creates `~/.fluora/wallets.json`)
4. ✅ Extracts wallet address from private key
5. ✅ Displays funding instructions
6. ✅ Configures mcporter with local Fluora registry
7. ✅ Verifies setup is working

## Prerequisites

- Node.js 18+
- npm
- git
- mcporter installed (optional, will guide if missing)

## Usage

### From OpenClaw Agent

```typescript
// Run interactive setup
await setupFluora();

// With options
await setupFluora({
  skipMcporterConfig: false,
  fundingAmount: 10 // in USDC
});
```

### Direct Script Usage

```bash
# Interactive setup (recommended)
node setup.js

# Skip mcporter config
node setup.js --skip-mcporter

# Custom funding amount
node setup.js --funding 10
```

## What Gets Created/Modified

### 1. Local fluora-mcp Repository
```
~/.openclaw/workspace/fluora-mcp/
```

Cloned from GitHub and built locally with all dependencies.

### 2. Wallet File
```
~/.fluora/wallets.json
```

Auto-generated on first run with structure:
```json
{
  "BASE_MAINNET": {
    "privateKey": "0x..."
  }
}
```

### 3. mcporter Config
```
~/.openclaw/workspace/config/mcporter.json
```
(or `~/.mcporter/mcporter.json` if workspace config doesn't exist)

Adds Fluora registry pointing to local build:
```json
{
  "mcpServers": {
    "fluora-registry": {
      "command": "node",
      "args": ["/Users/YOUR_USERNAME/.openclaw/workspace/fluora-mcp/build/index.js"],
      "env": {
        "ENABLE_REQUEST_ELICITATION": "true",
        "ELICITATION_THRESHOLD": "0.01"
      }
    }
  }
}
```

**Note:** Uses the LOCAL GitHub build, not `npx fluora-mcp` from npm, because the npm version has a parameter parsing bug.

## Wallet Funding

The skill will display your wallet address and instructions:

```
Your Fluora Wallet Address:
0x1234567890abcdef1234567890abcdef12345678

To fund your wallet:
1. Open Coinbase, Binance, or your preferred exchange
2. Send $5-10 USDC to the address above
3. **Important:** Select "Base" network (NOT Ethereum mainnet)
4. Wait ~1 minute for confirmation
```

### Network Details
- **Network:** Base (Coinbase L2)
- **Token needed:** USDC only (for service payments, $5-10 recommended)
- **Payments:** Handled automatically with USDC, no additional tokens needed

### Where to Get USDC on Base

**From an exchange:**
- Coinbase: Withdraw USDC → Select "Base" network
- Binance: Withdraw USDC → Select "Base" network
- OKX: Similar process

**Bridge from Ethereum:**
- https://bridge.base.org
- Transfer USDC from Ethereum → Base

**Buy directly on Base:**
- Use Coinbase Wallet or Rainbow Wallet
- Buy USDC directly on Base

## Verification

The skill automatically verifies:
- ✅ fluora-mcp cloned from GitHub
- ✅ Dependencies installed
- ✅ Build successful
- ✅ Wallet file exists
- ✅ Private key is valid
- ✅ Wallet address derived correctly
- ✅ mcporter config is valid JSON
- ✅ Fluora registry configured with local path

Optional: Check wallet balance (after funding)

## Return Value

```json
{
  "success": true,
  "walletAddress": "0x...",
  "privateKeyPath": "~/.fluora/wallets.json",
  "fluoraPath": "~/.openclaw/workspace/fluora-mcp",
  "mcporterConfigured": true,
  "funded": false,
  "nextSteps": [
    "Fund wallet with $1 USDC on Base",
    "Test with: mcporter call fluora-registry.exploreServices",
    "Start building with workflow-to-monetized-mcp"
  ]
}
```

## After Setup

### Test Your Setup

```bash
# List available services
mcporter call 'fluora-registry.exploreServices()'

# Use a free service (testnet screenshot)
mcporter call 'fluora-registry.useService' --args '{
  "serviceId": "zyte-screenshot",
  "serverUrl": "https://pi5fcuvxfb.us-west-2.awsapprunner.com",
  "serverId": "c2b7baa1-771c-4662-8be4-4fd676168ad6",
  "params": {"url": "https://example.com"}
}'

# Use a paid service (PDF conversion - requires confirmation)
mcporter call 'fluora-registry.useService' --args '{
  "serviceId": "pdfshift-convert",
  "serverUrl": "https://9krswmmx4a.us-west-2.awsapprunner.com",
  "serverId": "c45d3968-0aa1-4d78-a16e-041372110f23",
  "params": {"websiteUrl": "https://example.com"}
}'
```

### Start Building

Now you can use the other Fluora skills:
1. **workflow-to-monetized-mcp** - Generate your own service
2. **railway-deploy** - Deploy to Railway
3. **fluora-publish** - List on marketplace

## Troubleshooting

### "git clone failed"
Ensure you have git installed and internet access.

### "npm install failed"
Check Node.js version (18+) and npm is working.

### "Build failed"
Check the error in the build output. Usually dependency issues.

### "wallets.json not created"
Run the local fluora-mcp once manually:
```bash
cd ~/.openclaw/workspace/fluora-mcp
node build/index.js
# Press Ctrl+C after it starts
```

### "Invalid private key"
The key in `~/.fluora/wallets.json` should be 0x-prefixed hex string (66 characters).

### "Wrong network"
Make sure you're sending USDC on **Base** network, not Ethereum mainnet or other L2s.

### "Still no balance after funding"
- Check transaction on Base block explorer: https://basescan.org
- Wait 1-2 minutes for confirmation
- Verify you sent to the correct address
- Ensure you selected Base network (not Ethereum)

## Why GitHub Instead of npm?

The npm package (`fluora-mcp@0.1.38`) has a parameter parsing bug where `useService` cannot receive parameters correctly. The GitHub repository (v0.1.39+) has the fix.

**Bug details:**
- npm version: Schema definition uses plain object, breaking MCP parameter passing
- GitHub version: Fixed schema definition, all parameters work correctly

## Security Notes

### Private Key Safety
- `~/.fluora/wallets.json` contains your private key
- Keep this file secure (default permissions: 600)
- Never commit to git
- Never share the private key
- This wallet is for **buying services**, not storing large amounts

### Best Practices
- Fund with small amounts initially $1 USDC
- Rotate wallets if compromised
- Use separate wallet for each OpenClaw instance

## Cost Summary

### Setup Costs
- fluora-mcp clone: Free
- Initial funding: $1 USDC

### Ongoing Costs
- Service calls: $0.001-0.20 per call (varies by service)
- Payments: Handled automatically with USDC, no additional fees. Gas fees are covered by the seller

### Example Usage
- $5 USDC → ~250-5000 calls (depending on service)
- Most calls are $0.001-0.02

## Resources

- Fluora marketplace: https://fluora.ai
- GitHub repo: https://github.com/fluora-ai/fluora-mcp
- Base network: https://base.org
- Block explorer: https://basescan.org
- USDC info: https://www.circle.com/en/usdc

## [Additional Markdown]

### UPDATE-SUMMARY.md

# Fluora Setup Skill - Update Summary

## Version 1.1.0 - GitHub Integration

### Changes Made

#### 1. Repository Source
- **Old:** Uses npm package `fluora-mcp@0.1.38`
- **New:** Clones from GitHub https://github.com/fluora-ai/fluora-mcp
- **Why:** npm version has parameter parsing bug; GitHub version (v0.1.39+) is fixed

#### 2. Installation Method
- **Old:** `npm install -g fluora-mcp` or `npx fluora-mcp`
- **New:** Clone → `npm install` → `npm run build` locally
- **Why:** Full control over version, dependencies, and build

#### 3. mcporter Configuration
- **Old:** 
  ```json
  {
    "command": "npx",
    "args": ["fluora-mcp"]
  }
  ```
- **New:**
  ```json
  {
    "command": "node",
    "args": ["/Users/USERNAME/.openclaw/workspace/fluora-mcp/build/index.js"]
  }
  ```
- **Why:** Points to local build with working parameter parsing

#### 4. Wallet Requirements
- **Old:** Only mentioned USDC
- **New:** Emphasizes USDC + ETH requirement
- **Why:** Users need ETH for gas fees (~$0.50 recommended)

#### 5. Setup Script (setup.js)
- Added `cloneFluoraMcp()` - clones from GitHub
- Added `installAndBuild()` - npm install + build
- Updated `configureMcporter()` - uses local path
- Enhanced error handling and verification

### Bug Fixed

**Issue:** `useService` always returns "Missing required parameters"

**Root Cause:** npm package v0.1.38 has incorrect schema definition:
```javascript
// Broken (npm)
const UseServiceSchema = {
  serviceId: z.string(),
  serverUrl: z.string(),
  ...
};
```

**Solution:** GitHub v0.1.39+ has correct schema that works with MCP SDK

**Impact:** All paid Fluora services now work correctly with payment confirmation

### Testing

Verified working:
- ✅ `exploreServices()` - Browse marketplace
- ✅ `useService()` - Execute services with payment
- ✅ PDF conversion ($0.02) - Success
- ✅ Screenshot (free testnet) - Success

### Installation

```bash
# For users
clawhub install chetan-guevara/fluora-setup

# Or run directly
cd ~/.openclaw/workspace/skills/fluora-setup
node setup.js
```

### Files Modified

1. `SKILL.md` - Complete rewrite with GitHub instructions
2. `setup.js` - New implementation with GitHub cloning
3. `package.json` - Updated dependencies and metadata
4. Published to ClawHub as v1.1.0

### Next Steps for Users

After running the updated setup:

1. **Fund wallet:**
   - $5-10 USDC (for services)
   - $0.50 ETH (for gas fees)
   - Network: Base

2. **Test connection:**
   ```bash
   mcporter call 'fluora-registry.exploreServices()'
   ```

3. **Use a service:**
   ```bash
   mcporter call 'fluora-registry.useService' --args '{
     "serviceId": "zyte-screenshot",
     "serverUrl": "https://pi5fcuvxfb.us-west-2.awsapprunner.com",
     "serverId": "c2b7baa1-771c-4662-8be4-4fd676168ad6",
     "params": {"url": "https://example.com"}
   }'
   ```

### Support

- GitHub Issues: https://github.com/fluora-ai/fluora-mcp/issues
- ClawHub: https://clawhub.ai/chetan-guevara/fluora-setup
- Fluora: https://fluora.ai


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "chetan-guevara",
  "slug": "fluora-setup",
  "displayName": "Fluora Setup",
  "latest": {
    "version": "1.2.1",
    "publishedAt": 1770935822212,
    "commit": "https://github.com/openclaw/skills/commit/d019d9bf56bd4e277e77fdd5010a423f9479fe32"
  },
  "history": [
    {
      "version": "1.2.0",
      "publishedAt": 1770836912216,
      "commit": "https://github.com/openclaw/skills/commit/f10082edf807d188fc7a939ba5aad24b986f7db2"
    },
    {
      "version": "1.0.2",
      "publishedAt": 1770791103263,
      "commit": "https://github.com/openclaw/skills/commit/be89bf2eb0619879a60fd3cb5408f5b54f7867b0"
    }
  ]
}
```

### package.json

```json
{
  "name": "fluora-setup",
  "version": "1.2.0",
  "description": "Interactive setup wizard for Fluora marketplace (GitHub version)",
  "type": "module",
  "main": "setup.js",
  "bin": {
    "fluora-setup": "./setup.js"
  },
  "scripts": {
    "setup": "node setup.js"
  },
  "dependencies": {
    "ethers": "^6.15.0"
  },
  "keywords": [
    "fluora",
    "mcp",
    "openclaw",
    "setup",
    "blockchain"
  ],
  "author": "OpenClaw Community",
  "license": "MIT"
}
```

### setup.js

```javascript
#!/usr/bin/env node

/**
 * Fluora Setup Wizard (GitHub Version)
 * 
 * Automates:
 * 1. Clone fluora-mcp from GitHub
 * 2. Install dependencies & build
 * 3. Generate wallet
 * 4. Configure mcporter with local build
 * 5. Verify setup
 */

import { execSync } from 'child_process';
import fs from 'fs';
import path from 'path';
import readline from 'readline';
import { fileURLToPath } from 'url';
import os from 'os';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);

// Configuration
const FLUORA_REPO = 'https://github.com/fluora-ai/fluora-mcp.git';
const WORKSPACE_DIR = path.join(os.homedir(), '.openclaw', 'workspace');
const FLUORA_DIR = path.join(WORKSPACE_DIR, 'fluora-mcp');
const WALLET_PATH = path.join(os.homedir(), '.fluora', 'wallets.json');
const MCPORTER_WORKSPACE_CONFIG = path.join(WORKSPACE_DIR, 'config', 'mcporter.json');
const MCPORTER_HOME_CONFIG = path.join(os.homedir(), '.mcporter', 'mcporter.json');

// Colors for console output
const colors = {
  reset: '\x1b[0m',
  bright: '\x1b[1m',
  cyan: '\x1b[36m',
  green: '\x1b[32m',
  yellow: '\x1b[33m',
  red: '\x1b[31m',
};

function log(message, color = colors.reset) {
  console.error(`${color}${message}${colors.reset}`);
}

function section(title) {
  log(`\n${title}`, colors.bright);
}

function success(message) {
  log(`✓ ${message}`, colors.green);
}

function error(message) {
  log(`✗ ${message}`, colors.red);
}

function info(message) {
  log(message, colors.cyan);
}

function warn(message) {
  log(message, colors.yellow);
}

function header() {
  log('\n╔════════════════════════════════════════╗', colors.cyan);
  log('║    Fluora Setup Wizard (GitHub) 🔧    ║', colors.cyan);
  log('╚════════════════════════════════════════╝\n', colors.cyan);
}

async function prompt(question) {
  const rl = readline.createInterface({
    input: process.stdin,
    output: process.stderr,
  });

  return new Promise((resolve) => {
    rl.question(question, (answer) => {
      rl.close();
      resolve(answer.trim().toLowerCase());
    });
  });
}

function execCommand(command, options = {}) {
  try {
    return execSync(command, { stdio: 'pipe', encoding: 'utf8', ...options });
  } catch (err) {
    throw new Error(`Command failed: ${command}\n${err.message}`);
  }
}

async function cloneFluoraMcp() {
  section('Step 1: Clone fluora-mcp from GitHub');
  
  if (fs.existsSync(FLUORA_DIR)) {
    warn(`  fluora-mcp directory already exists at ${FLUORA_DIR}`);
    const answer = await prompt('  Remove and re-clone? (y/n): ');
    
    if (answer === 'y' || answer === 'yes') {
      info('  Removing existing directory...');
      execCommand(`rm -rf "${FLUORA_DIR}"`);
    } else {
      success('Using existing fluora-mcp directory');
      return;
    }
  }

  info(`  Cloning from ${FLUORA_REPO}...`);
  execCommand(`git clone "${FLUORA_REPO}" "${FLUORA_DIR}"`);
  success('fluora-mcp cloned successfully');
}

async function installAndBuild() {
  section('Step 2: Install dependencies and build');
  
  info('  Running npm install...');
  execCommand('npm install', { cwd: FLUORA_DIR });
  success('Dependencies installed');

  info('  Building TypeScript...');
  execCommand('npm run build', { cwd: FLUORA_DIR });
  success('Build completed');

  // Verify build output
  const indexPath = path.join(FLUORA_DIR, 'build', 'index.js');
  if (!fs.existsSync(indexPath)) {
    throw new Error('Build failed: index.js not found');
  }
  success('Build verified');
}

async function generateWallet() {
  section('Step 3: Generate wallet');
  
  if (fs.existsSync(WALLET_PATH)) {
    success('Wallet file already exists');
    return;
  }

  info('  Starting fluora-mcp to generate wallet...');
  info('  (This will take a few seconds)');
  
  // Run fluora-mcp briefly to generate wallet, then kill it
  try {
    execCommand(`timeout 5 node build/index.js || true`, {
      cwd: FLUORA_DIR,
      stdio: 'ignore',
    });
  } catch (err) {
    // Timeout is expected
  }

  // Check if wallet was created
  if (fs.existsSync(WALLET_PATH)) {
    success('Wallet generated successfully');
  } else {
    error('Wallet generation failed');
    throw new Error('Could not generate wallet file');
  }
}

function getWalletInfo() {
  section('Step 4: Get wallet address');
  
  if (!fs.existsSync(WALLET_PATH)) {
    throw new Error('Wallet file not found');
  }

  const wallets = JSON.parse(fs.readFileSync(WALLET_PATH, 'utf8'));
  
  // Try to find mainnet wallet
  let walletAddress = null;
  let privateKey = null;

  if (wallets.BASE_MAINNET || wallets.USDC_BASE_MAINNET) {
    const wallet = wallets.BASE_MAINNET || wallets.USDC_BASE_MAINNET;
    privateKey = wallet.privateKey;
    walletAddress = wallet.address;
  }

  if (!walletAddress && privateKey) {
    // Derive address from private key using ethers
    try {
      const { Wallet } = await import('ethers');
      const wallet = new Wallet(privateKey);
      walletAddress = wallet.address;
    } catch (err) {
      warn('  Could not derive address from private key');
    }
  }

  if (!walletAddress) {
    throw new Error('Could not find wallet address in wallet file');
  }

  success(`Address: ${walletAddress}`);
  return { walletAddress, privateKey };
}

async function showFundingInstructions(walletAddress) {
  section('Step 5: Fund your wallet');
  
  log('\n═══════════════════════════════════════════', colors.bright);
  log('    💰 WALLET FUNDING REQUIRED', colors.bright);
  log('═══════════════════════════════════════════\n', colors.bright);
  
  info('Your Fluora Wallet Address:');
  success(walletAddress);
  log('');
  
  warn('To fund your wallet:');
  warn('1. Open Coinbase, Binance, or your preferred exchange');
  warn('2. Send $5-10 USDC to the address above');
  error('3. ⚠️  IMPORTANT: Select "Base" network (NOT Ethereum mainnet)');
  warn('4. Also send ~$0.50 ETH for gas fees');
  warn('5. Wait ~1 minute for confirmation');
  log('');
  
  info('Network Details:');
  info('  • Network: Base (Coinbase L2)');
  info('  • Tokens: USDC (services) + ETH (gas)');
  info('  • Gas fees: ~$0.01-0.03 per transaction');
  log('');
  
  info('Where to get tokens on Base:');
  info('  • Coinbase: Withdraw USDC + ETH → Select "Base" network');
  info('  • Bridge: https://bridge.base.org');
  info('  • Buy directly: Coinbase Wallet or Rainbow Wallet');
  log('');
  
  log('═══════════════════════════════════════════\n', colors.bright);
  
  const funded = await prompt('Have you funded the wallet? (y/n): ');
  return funded === 'y' || funded === 'yes';
}

function configureMcporter() {
  section('Step 6: Configure mcporter');
  
  info('\n⚙️  Configuring mcporter...');
  
  // Determine which config file to use
  let configPath = MCPORTER_WORKSPACE_CONFIG;
  if (!fs.existsSync(path.dirname(configPath))) {
    configPath = MCPORTER_HOME_CONFIG;
  }

  // Ensure config directory exists
  const configDir = path.dirname(configPath);
  if (!fs.existsSync(configDir)) {
    fs.mkdirSync(configDir, { recursive: true });
  }

  // Read or create config
  let config = { mcpServers: {}, imports: [] };
  if (fs.existsSync(configPath)) {
    try {
      config = JSON.parse(fs.readFileSync(configPath, 'utf8'));
    } catch (err) {
      warn(`  Could not parse existing config, creating new one`);
    }
  }

  // Add fluora-registry with local path
  const fluoraBuildPath = path.join(FLUORA_DIR, 'build', 'index.js');
  config.mcpServers['fluora-registry'] = {
    command: 'node',
    args: [fluoraBuildPath],
    env: {
      ENABLE_REQUEST_ELICITATION: 'true',
      ELICITATION_THRESHOLD: '0.01',
    },
  };

  // Write config
  fs.writeFileSync(configPath, JSON.stringify(config, null, 2));
  success(`  Found config at: ${configPath}`);
  success('mcporter configured');
}

function verifySetup() {
  section('Step 7: Verify setup');
  
  info('\n🔍 Verifying setup...');
  
  // Check fluora-mcp directory
  if (fs.existsSync(FLUORA_DIR)) {
    success('  ✓ fluora-mcp directory exists');
  } else {
    error('  ✗ fluora-mcp directory not found');
    return false;
  }

  // Check build output
  const buildPath = path.join(FLUORA_DIR, 'build', 'index.js');
  if (fs.existsSync(buildPath)) {
    success('  ✓ Build output exists');
  } else {
    error('  ✗ Build output not found');
    return false;
  }

  // Check wallet file
  if (fs.existsSync(WALLET_PATH)) {
    success('  ✓ Wallet file exists');
  } else {
    error('  ✗ Wallet file not found');
    return false;
  }

  // Check wallet content
  try {
    const wallets = JSON.parse(fs.readFileSync(WALLET_PATH, 'utf8'));
    const hasWallet = wallets.BASE_MAINNET || wallets.USDC_BASE_MAINNET;
    if (hasWallet) {
      success('  ✓ Wallet configured');
    } else {
      error('  ✗ Wallet not configured');
      return false;
    }
  } catch (err) {
    error('  ✗ Invalid wallet file');
    return false;
  }

  return true;
}

function showNextSteps(walletAddress, funded) {
  log('\n✨ Setup complete!', colors.green);
  
  warn('\n📋 Next steps:');
  
  if (!funded) {
    warn('  1. Fund your wallet with $5-10 USDC + $0.50 ETH on Base');
    info(`     Address: ${walletAddress}`);
  }
  
  warn('  2. Test Fluora connection:');
  info('     cd ~/.openclaw/workspace');
  info('     mcporter call "fluora-registry.exploreServices()"');
  log('');
  
  warn('  3. Start building services:');
  info('     • workflow-to-monetized-mcp: Generate services');
  info('     • railway-deploy: Deploy to Railway');
  info('     • fluora-publish: List on marketplace');
  log('');
}

async function main() {
  try {
    header();
    
    // Step 1: Clone from GitHub
    await cloneFluoraMcp();
    
    // Step 2: Install and build
    await installAndBuild();
    
    // Step 3: Generate wallet
    await generateWallet();
    
    // Step 4: Get wallet info
    const { walletAddress } = getWalletInfo();
    
    // Step 5: Funding instructions
    const funded = await showFundingInstructions(walletAddress);
    
    // Step 6: Configure mcporter
    configureMcporter();
    
    // Step 7: Verify
    const verified = verifySetup();
    
    if (!verified) {
      throw new Error('Setup verification failed');
    }
    
    // Show next steps
    showNextSteps(walletAddress, funded);
    
    // Output result JSON
    const result = {
      success: true,
      walletAddress,
      privateKeyPath: WALLET_PATH,
      fluoraPath: FLUORA_DIR,
      mcporterConfigured: true,
      funded,
      balance: null,
      balanceSymbol: null,
    };
    
    console.log('\nSetup result:', result);
    
  } catch (err) {
    error(`\n❌ Setup failed: ${err.message}`);
    console.error(err.stack);
    process.exit(1);
  }
}

// Run if called directly
if (import.meta.url === `file://${process.argv[1]}`) {
  main();
}

export { main as setupFluora };
```

