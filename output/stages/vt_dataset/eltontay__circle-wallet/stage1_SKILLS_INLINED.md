# Circle Wallet Skill

USDC wallet operations for OpenClaw agents via Circle Developer-Controlled Wallets.

## Features

- Create SCA wallets (Smart Contract Accounts)
- Check USDC balances across multiple chains
- Send USDC to any address
- Gas-free transactions via Circle Gas Station
- Multi-wallet management with address or ID
- Address validation and balance checking
- 21 supported blockchains (mainnets + testnets)

## Installation

```bash
clawhub install circle-wallet
cd ~/.openclaw/workspace/skills/circle-wallet
npm install
npm link
```

## Quick Start

### 1. Get API Key
Get your API key from https://console.circle.com

### 2. Setup

**New users:**
```bash
circle-wallet setup --api-key your-api-key
```

**Existing users:**
```bash
circle-wallet configure --api-key your-key --entity-secret your-secret
```

### 3. Create Wallet & Get Funds
```bash
circle-wallet create "My Wallet"
circle-wallet drip                    # Testnet only
circle-wallet balance
```

### 4. Send USDC
```bash
circle-wallet send 0x... 10 --from 0x...
```

## All Commands

```bash
# Setup
circle-wallet setup --api-key <key>                          # Generate and register entity secret
circle-wallet configure --api-key <key> --entity-secret <s>  # Use existing credentials
circle-wallet config                                         # View configuration

# Chains
circle-wallet chains                   # List all supported blockchains
circle-wallet chains --show-tokens     # Show USDC token IDs
circle-wallet chains --mainnet         # Mainnets only
circle-wallet chains --testnet         # Testnets only

# Wallets
circle-wallet create [name] [--chain <blockchain>]   # Create new SCA wallet
circle-wallet list                                    # List all wallets with balances
circle-wallet balance [wallet-id]                     # Check balance

# Transactions
circle-wallet send <to> <amount> [--from <wallet-id-or-address>]  # Auto-detects chain from wallet
circle-wallet drip [address]                                       # Get testnet USDC (sandbox only)
```

## Supported Chains

**Mainnets (10):**
APTOS, ARB, AVAX, BASE, ETH, MONAD, OP, MATIC, SOL, UNI

**Testnets (11):**
APTOS-TESTNET, ARB-SEPOLIA, ARC-TESTNET, AVAX-FUJI, BASE-SEPOLIA, ETH-SEPOLIA, MONAD-TESTNET, OP-SEPOLIA, MATIC-AMOY, SOL-DEVNET, UNI-SEPOLIA

Use `circle-wallet chains --show-tokens` to see USDC token IDs for each chain.

## Usage Examples

### Multi-Chain Wallets
```bash
# Create wallets on different chains (default: ARC-TESTNET for sandbox)
circle-wallet create "Arc Wallet" --chain ARC-TESTNET
circle-wallet create "Base Wallet" --chain BASE-SEPOLIA
circle-wallet create "Polygon Wallet" --chain MATIC-AMOY

# Send automatically uses the correct chain for each wallet
circle-wallet send 0xRecipient... 5 --from 0xArcWallet...
circle-wallet send 0xRecipient... 3 --from 0xPolygonWallet...
```

### Send Between Wallets
```bash
# Create two wallets
circle-wallet create "Wallet 1"
circle-wallet create "Wallet 2"

# Fund first wallet
circle-wallet drip

# Send from wallet 1 to wallet 2 (using addresses)
circle-wallet send 0xWallet2Address... 5 --from 0xWallet1Address...
```

### Agent Usage
```
User: "Check my wallet balance"
Agent: [circle-wallet balance] "You have 42.5 USDC"

User: "Send 10 USDC to 0x123..."
Agent: [circle-wallet send 0x123... 10] "Sent! TX: 0xabc..."
```

## Configuration

Credentials stored in: `~/.openclaw/circle-wallet/`

**Environment variables:**
- `CIRCLE_API_KEY` - Required for setup command
- `CIRCLE_ENV` - Optional: `sandbox` or `production` (default: sandbox)

## Troubleshooting

**"No wallet configured"**
```bash
circle-wallet create "My Wallet"
```

**"Insufficient balance"**
```bash
circle-wallet drip              # Testnet only
# Or fund wallet externally for mainnet
```

**"Entity secret already registered"**
```bash
circle-wallet configure --api-key <key> --entity-secret <secret>
```

**"Invalid Ethereum address format"**
Address must be `0x` followed by 40 hexadecimal characters.

## Resources

- Circle Developer Docs: https://developers.circle.com
- Circle Console: https://console.circle.com
- GitHub: https://github.com/eltontay/clawhub_circle_wallet_skill

## License

MIT

---

**Personal project for the OpenClaw community. Not officially endorsed by Circle.**

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "eltontay",
  "slug": "circle-wallet",
  "displayName": "circle-wallet",
  "latest": {
    "version": "1.0.17",
    "publishedAt": 1770042601511,
    "commit": "https://github.com/clawdbot/skills/commit/a22bd1ab79c161aaef5ca7afcc114b1084c84c84"
  },
  "history": [
    {
      "version": "1.0.16",
      "publishedAt": 1770023593125,
      "commit": "https://github.com/clawdbot/skills/commit/4b29a325f61f9ebb202b2d79f64def1eb6811235"
    }
  ]
}
```

### package.json

```json
{
  "name": "@circle/openclaw-wallet-skill",
  "version": "1.1.0",
  "description": "Circle Developer-Controlled Wallets skill for OpenClaw agents",
  "main": "dist/index.js",
  "types": "dist/index.d.ts",
  "bin": {
    "circle-wallet": "./dist/cli.js"
  },
  "engines": {
    "node": ">=22.0.0"
  },
  "scripts": {
    "build": "tsc && chmod +x dist/cli.js",
    "postinstall": "npm run build",
    "dev": "ts-node src/cli.ts",
    "test": "echo \"Tests coming soon\""
  },
  "keywords": [
    "openclaw",
    "circle",
    "usdc",
    "wallet",
    "blockchain",
    "web3"
  ],
  "author": "eltontay",
  "license": "MIT",
  "dependencies": {
    "@circle-fin/developer-controlled-wallets": "^10.1.0",
    "commander": "^12.1.0",
    "dotenv": "^16.4.0"
  },
  "devDependencies": {
    "@types/node": "^22.0.0",
    "ts-node": "^10.9.2",
    "typescript": "^5.7.0"
  },
  "repository": {
    "type": "git",
    "url": "https://github.com/eltontay/clawhub_circle_wallet_skill.git"
  },
  "openclaw": {
    "type": "skill",
    "commands": [
      "circle-wallet:setup",
      "circle-wallet:config",
      "circle-wallet:create",
      "circle-wallet:balance",
      "circle-wallet:list",
      "circle-wallet:send",
      "circle-wallet:drip"
    ],
    "permissions": {
      "filesystem": ["~/.openclaw/circle-wallet/"],
      "network": ["api.circle.com"]
    }
  }
}
```

### src/chains.ts

```typescript
/**
 * Supported Blockchains and USDC Token IDs
 * Reference: https://developers.circle.com/wallets/monitored-tokens
 */

export interface ChainInfo {
  id: string;           // Circle SDK blockchain ID
  name: string;         // Human-readable name
  network: 'mainnet' | 'testnet';
  usdcTokenId: string;  // USDC token ID for this chain
}

export const SUPPORTED_CHAINS: Record<string, ChainInfo> = {
  // Mainnets
  'APTOS': {
    id: 'APTOS',
    name: 'Aptos Mainnet',
    network: 'mainnet',
    usdcTokenId: '298eebe2-3131-5183-b528-f925f70848d0'
  },
  'ARB': {
    id: 'ARB',
    name: 'Arbitrum One',
    network: 'mainnet',
    usdcTokenId: 'c87ffcb4-e2cf-5e67-84c6-388c965d2a66'
  },
  'AVAX': {
    id: 'AVAX',
    name: 'Avalanche C-Chain',
    network: 'mainnet',
    usdcTokenId: '7efdfdbf-1799-5089-a588-31beb97ba755'
  },
  'BASE': {
    id: 'BASE',
    name: 'Base',
    network: 'mainnet',
    usdcTokenId: 'aa7bb533-aeb8-535c-bd65-354aed91ea3d'
  },
  'ETH': {
    id: 'ETH',
    name: 'Ethereum Mainnet',
    network: 'mainnet',
    usdcTokenId: 'b037d751-fb22-5f0d-bae6-47373e7ae3e3'
  },
  'MONAD': {
    id: 'MONAD',
    name: 'Monad Mainnet',
    network: 'mainnet',
    usdcTokenId: '95401815-48ec-59eb-a06c-8fd1a8e82a8f'
  },
  'OP': {
    id: 'OP',
    name: 'Optimism',
    network: 'mainnet',
    usdcTokenId: '' // Mainnet token ID not yet available
  },
  'MATIC': {
    id: 'MATIC',
    name: 'Polygon PoS',
    network: 'mainnet',
    usdcTokenId: 'db6905b9-8bcd-5537-8b08-f5548bdf7925'
  },
  'SOL': {
    id: 'SOL',
    name: 'Solana Mainnet',
    network: 'mainnet',
    usdcTokenId: '33ca4ef6-2500-5d79-82bf-e3036139cc29'
  },
  'UNI': {
    id: 'UNI',
    name: 'Unichain',
    network: 'mainnet',
    usdcTokenId: '643096e8-e4c5-5ee7-a5d5-38c80fdc3f3b'
  },

  // Testnets
  'APTOS-TESTNET': {
    id: 'APTOS-TESTNET',
    name: 'Aptos Testnet',
    network: 'testnet',
    usdcTokenId: 'e3cbdafc-42c3-58cc-ae4c-b31dbb10354c'
  },
  'ARB-SEPOLIA': {
    id: 'ARB-SEPOLIA',
    name: 'Arbitrum Sepolia',
    network: 'testnet',
    usdcTokenId: '4b8daacc-5f47-5909-a3ba-30d171ebad98'
  },
  'ARC-TESTNET': {
    id: 'ARC-TESTNET',
    name: 'Arc Testnet',
    network: 'testnet',
    usdcTokenId: '15dc2b5d-0994-58b0-bf8c-3a0501148ee8'
  },
  'AVAX-FUJI': {
    id: 'AVAX-FUJI',
    name: 'Avalanche Fuji',
    network: 'testnet',
    usdcTokenId: 'ff47a560-9795-5b7c-adfc-8f47dad9e06a'
  },
  'BASE-SEPOLIA': {
    id: 'BASE-SEPOLIA',
    name: 'Base Sepolia',
    network: 'testnet',
    usdcTokenId: 'bdf128b4-827b-5267-8f9e-243694989b5f'
  },
  'ETH-SEPOLIA': {
    id: 'ETH-SEPOLIA',
    name: 'Ethereum Sepolia',
    network: 'testnet',
    usdcTokenId: '5797fbd6-3795-519d-84ca-ec4c5f80c3b1'
  },
  'MONAD-TESTNET': {
    id: 'MONAD-TESTNET',
    name: 'Monad Testnet',
    network: 'testnet',
    usdcTokenId: '17fe0589-b511-546c-9eff-84087524f47e'
  },
  'OP-SEPOLIA': {
    id: 'OP-SEPOLIA',
    name: 'Optimism Sepolia',
    network: 'testnet',
    usdcTokenId: '20749a68-e55b-57d3-8359-195543efc2d4'
  },
  'MATIC-AMOY': {
    id: 'MATIC-AMOY',
    name: 'Polygon Amoy',
    network: 'testnet',
    usdcTokenId: '36b6931a-873a-56a8-8a27-b706b17104ee'
  },
  'SOL-DEVNET': {
    id: 'SOL-DEVNET',
    name: 'Solana Devnet',
    network: 'testnet',
    usdcTokenId: '8fb3cadb-0ef4-573d-8fcd-e194f961c728'
  },
  'UNI-SEPOLIA': {
    id: 'UNI-SEPOLIA',
    name: 'Unichain Sepolia',
    network: 'testnet',
    usdcTokenId: '13ef30cd-309b-5c41-98cc-0fd68c4c8c44'
  },
};

/**
 * Get chain info by ID
 */
export function getChainInfo(chainId: string): ChainInfo | undefined {
  return SUPPORTED_CHAINS[chainId.toUpperCase()];
}

/**
 * Get all mainnet chains
 */
export function getMainnetChains(): ChainInfo[] {
  return Object.values(SUPPORTED_CHAINS).filter(c => c.network === 'mainnet');
}

/**
 * Get all testnet chains
 */
export function getTestnetChains(): ChainInfo[] {
  return Object.values(SUPPORTED_CHAINS).filter(c => c.network === 'testnet');
}

/**
 * Validate if chain ID is supported
 */
export function isValidChain(chainId: string): boolean {
  return chainId.toUpperCase() in SUPPORTED_CHAINS;
}

/**
 * Get USDC token ID for a chain
 */
export function getUSDCTokenId(chainId: string): string | undefined {
  const chain = getChainInfo(chainId);
  return chain?.usdcTokenId || undefined;
}
```

### src/cli.ts

```typescript
#!/usr/bin/env node
/**
 * Circle Wallet Skill CLI
 * Command-line interface for OpenClaw agents
 */

import { Command } from 'commander';
import { CircleWallet } from './wallet';
import { loadConfig, saveConfig, ensureConfigDir } from './config';
import { generateEntitySecret, registerEntitySecret } from './entity';
import { isValidEthereumAddress, resolveWalletId, validateUSDCAmount, formatUSDCBalance } from './utils';
import { SUPPORTED_CHAINS, getMainnetChains, getTestnetChains, getChainInfo, isValidChain } from './chains';
import * as fs from 'fs';
import * as path from 'path';

const program = new Command();

program
  .name('circle-wallet')
  .description('Circle Developer-Controlled Wallets for OpenClaw agents')
  .version('1.0.0');

/**
 * Setup command - Initialize configuration
 */
program
  .command('setup')
  .description('Generate and configure Entity Secret')
  .requiredOption('--api-key <key>', 'Circle API key')
  .option('--env <environment>', 'Environment (sandbox or production)', 'sandbox')
  .action(async (options: { apiKey: string; env: string }) => {
    console.log('Circle Wallet Setup\n');

    ensureConfigDir();

    const apiKey = options.apiKey;
    const env = options.env as 'sandbox' | 'production';

    if (env !== 'sandbox' && env !== 'production') {
      console.error('❌ Environment must be "sandbox" or "production"');
      process.exit(1);
    }

    console.log(`Environment: ${env}`);

    // Generate entity secret
    console.log('\nGenerating entity secret...');
    const entitySecret = generateEntitySecret();

    // Register entity secret with Circle
    console.log('Registering entity secret with Circle...');
    const result = await registerEntitySecret(apiKey, entitySecret);

    if (!result.success) {
      console.error(`❌ Registration failed: ${result.error}`);
      console.log('\nPlease check:');
      console.log('  1. Your API key is valid');
      console.log('  2. You have not already registered an entity secret');
      console.log('\nAlready have credentials?');
      console.log('  circle-wallet configure --api-key <key> --entity-secret <secret>');
      process.exit(1);
    }

    // Clear old wallets when setting up new entity secret
    const walletsFile = path.join(process.env.HOME || '~', '.openclaw', 'circle-wallet', 'wallets.json');
    const defaultWalletFile = path.join(process.env.HOME || '~', '.openclaw', 'circle-wallet', 'default-wallet.txt');
    if (fs.existsSync(walletsFile)) {
      fs.unlinkSync(walletsFile);
    }
    if (fs.existsSync(defaultWalletFile)) {
      fs.unlinkSync(defaultWalletFile);
    }

    // Save configuration
    saveConfig({
      apiKey,
      entitySecret,
      env,
      defaultChain: env === 'sandbox' ? 'ARC-TESTNET' : 'BASE'
    });

    console.log('\n✅ Setup complete!');
    console.log('   Entity secret generated and registered');
    console.log('   Configuration saved to ~/.openclaw/circle-wallet/');
    console.log('\nGetting Started Guide:');
    console.log('  1. circle-wallet create           # Create your first wallet');
    console.log('  2. circle-wallet drip             # Get 20 testnet USDC (sandbox only)');
    console.log('  3. circle-wallet balance          # Check your balance');
    console.log('  4. circle-wallet create "Wallet2" # Create a second wallet (optional)');
    console.log('  5. circle-wallet send <address> <amount> --from <wallet-address>');
  });

/**
 * Configure command - Manual configuration with existing credentials
 */
program
  .command('configure')
  .description('Configure with existing credentials')
  .requiredOption('--api-key <key>', 'Circle API key')
  .requiredOption('--entity-secret <secret>', 'Entity secret')
  .option('--env <environment>', 'Environment (sandbox or production)', 'sandbox')
  .action(async (options: { apiKey: string; entitySecret: string; env: string }) => {
    console.log('Circle Wallet Configuration\n');

    ensureConfigDir();

    const env = options.env as 'sandbox' | 'production';

    if (env !== 'sandbox' && env !== 'production') {
      console.error('❌ Environment must be "sandbox" or "production"');
      process.exit(1);
    }

    // Clear old wallets when configuring new credentials
    const walletsFile = path.join(process.env.HOME || '~', '.openclaw', 'circle-wallet', 'wallets.json');
    const defaultWalletFile = path.join(process.env.HOME || '~', '.openclaw', 'circle-wallet', 'default-wallet.txt');
    if (fs.existsSync(walletsFile)) {
      fs.unlinkSync(walletsFile);
    }
    if (fs.existsSync(defaultWalletFile)) {
      fs.unlinkSync(defaultWalletFile);
    }

    // Save configuration
    saveConfig({
      apiKey: options.apiKey,
      entitySecret: options.entitySecret,
      env,
      defaultChain: env === 'sandbox' ? 'ARC-TESTNET' : 'BASE'
    });

    console.log('✅ Configuration saved!');
    console.log(`   Environment: ${env}`);
    console.log(`   Default Chain: ${env === 'sandbox' ? 'ARC-TESTNET' : 'BASE'}`);
    console.log('   Configuration saved to ~/.openclaw/circle-wallet/');
    console.log('\nGetting Started Guide:');
    console.log('  1. circle-wallet create           # Create your first wallet');
    console.log('  2. circle-wallet drip             # Get 20 testnet USDC (sandbox only)');
    console.log('  3. circle-wallet balance          # Check your balance');
    console.log('  4. circle-wallet create "Wallet2" # Create a second wallet (optional)');
    console.log('  5. circle-wallet send <address> <amount> --from <wallet-address>');
  });

/**
 * Create wallet command
 */
program
  .command('create')
  .description('Create a new wallet')
  .argument('[name]', 'Wallet name', 'Default Wallet')
  .option('--chain <blockchain>', 'Blockchain to create wallet on (e.g., BASE-SEPOLIA, ETH, MATIC)')
  .action(async (name: string, options: { chain?: string }) => {
    try {
      const config = loadConfig();

      // Handle chain parameter
      let chain = options.chain ? options.chain.toUpperCase() : config.defaultChain || 'ARC-TESTNET';

      // Validate chain
      if (!isValidChain(chain)) {
        console.error(`❌ Invalid chain: ${chain}`);
        console.log('Run "circle-wallet chains" to see supported blockchains');
        process.exit(1);
      }

      // Create wallet with specified chain
      const walletConfig = { ...config, defaultChain: chain };
      const wallet = new CircleWallet(walletConfig);

      // Check if wallet set exists in config
      let walletSetId = (config as any).walletSetId;

      if (!walletSetId) {
        console.log('📦 Creating wallet set...');
        walletSetId = await wallet.createWalletSet('OpenClaw Wallet Set');

        // Save wallet set ID to config
        const updatedConfig = { ...config, walletSetId };
        saveConfig(updatedConfig);
        console.log('   Wallet Set ID:', walletSetId);
      }

      console.log(`🔨 Creating wallet: ${name}...`);
      const newWallet = await wallet.createWallet(name, walletSetId);

      console.log('\n✅ Wallet created!');
      console.log(`   ID: ${newWallet.id}`);
      console.log(`   Address: ${newWallet.address}`);
      console.log(`   Chain: ${newWallet.blockchain}`);

      // Save as default if first wallet
      const wallets = loadWallets();
      const walletCount = wallets.length;

      if (walletCount === 0) {
        saveDefaultWallet(newWallet.id);
      }
      saveWallet(newWallet);

      // Add contextual next steps
      if (walletCount === 0) {
        // First wallet
        console.log('\nNext Steps:');
        if (config.env === 'sandbox') {
          console.log('  1. circle-wallet drip                    # Get 20 testnet USDC');
        } else {
          console.log('  1. Send USDC to your wallet address      # Fund your wallet');
        }
        console.log('  2. circle-wallet balance                 # Check balance');
        console.log('  3. circle-wallet create "Second Wallet"  # Create another wallet');
      } else {
        // Subsequent wallets
        console.log('\nTips:');
        console.log(`  - You now have ${walletCount + 1} wallet${walletCount > 0 ? 's' : ''}`);
        console.log('  - Run "circle-wallet list" to see all wallets');
        console.log('  - Send between wallets: circle-wallet send <to-address> <amount> --from <from-address>');
      }

    } catch (error) {
      console.error('❌ Error:', error);
      process.exit(1);
    }
  });

/**
 * Balance command
 */
program
  .command('balance')
  .description('Check USDC balance')
  .argument('[wallet-id]', 'Wallet ID (uses default if not provided)')
  .action(async (walletId?: string) => {
    try {
      const config = loadConfig();
      const wallet = new CircleWallet(config);

      const targetWalletId = walletId || getDefaultWallet();
      if (!targetWalletId) {
        console.error('❌ No wallet ID provided and no default wallet set');
        console.log('Run "circle-wallet:create" first');
        process.exit(1);
      }

      console.log('🔍 Checking balance...');
      const balance = await wallet.getBalance(targetWalletId);

      // Display balance with proper decimal precision (up to 6 decimals for USDC)
      const formattedBalance = formatUSDCBalance(balance);
      console.log(`\n💰 Balance: ${formattedBalance} USDC`);

    } catch (error) {
      console.error('❌ Error:', error);
      process.exit(1);
    }
  });

/**
 * Send command
 */
program
  .command('send')
  .description('Send USDC to an address')
  .argument('<to-address>', 'Recipient address')
  .argument('<amount>', 'Amount in USDC')
  .option('-f, --from <wallet-identifier>', 'From wallet (ID or address) - uses default if not provided')
  .action(async (toAddress: string, amount: string, options: { from?: string }) => {
    try {
      const config = loadConfig();
      const walletClient = new CircleWallet(config);

      // Validate recipient address format
      if (!isValidEthereumAddress(toAddress)) {
        console.error('❌ Invalid Ethereum address format');
        console.log('Address must be 0x followed by 40 hexadecimal characters');
        process.exit(1);
      }

      // Resolve from wallet identifier (ID or address)
      let fromWalletId: string | null = null;

      if (options.from) {
        const wallets = await walletClient.listWallets();
        fromWalletId = resolveWalletId(options.from, wallets);

        if (!fromWalletId) {
          console.error('❌ Invalid wallet identifier');
          console.log('Use wallet ID or address. Run "circle-wallet list" to see your wallets.');
          process.exit(1);
        }
      } else {
        fromWalletId = getDefaultWallet();
      }

      if (!fromWalletId) {
        console.error('❌ No wallet configured');
        console.log('Run "circle-wallet create" first');
        process.exit(1);
      }

      // Get wallet info to determine chain
      const wallet = await walletClient.getWallet(fromWalletId);
      if (!wallet) {
        console.error('❌ Wallet not found');
        process.exit(1);
      }

      // Validate amount format
      const validation = validateUSDCAmount(amount);
      if (!validation.valid) {
        console.error(`❌ ${validation.error}`);
        process.exit(1);
      }
      const amountNum = validation.value!;

      // Check balance before sending
      console.log('Checking balance...');
      const balance = await walletClient.getBalance(fromWalletId);

      if (balance < amountNum) {
        console.error(`❌ Insufficient balance: ${balance} USDC < ${amountNum} USDC`);
        process.exit(1);
      }

      console.log(`Sending ${amount} USDC to ${toAddress}...`);
      console.log(`Chain: ${wallet.blockchain}`);

      // Use chain-specific config for sending
      const sendConfig = { ...config, defaultChain: wallet.blockchain };
      const chainWallet = new CircleWallet(sendConfig);

      const result = await chainWallet.sendUSDC({
        fromWalletId,
        toAddress,
        amount
      });

      console.log(`\n✅ Transaction created!`);
      console.log(`   ID: ${result.transactionId}`);
      console.log(`   Status: ${result.status}`);

      // Wait for confirmation
      console.log('\nWaiting for confirmation...');
      const final = await chainWallet.waitForTransaction(result.transactionId);

      if (final.success) {
        console.log(`✅ Transaction complete!`);
        console.log(`   TX Hash: ${final.txHash}`);
      } else {
        console.error(`❌ Transaction failed: ${final.error}`);
      }

    } catch (error) {
      console.error('❌ Error:', error);
      process.exit(1);
    }
  });

/**
 * List wallets command
 */
program
  .command('list')
  .description('List all wallets with balances')
  .action(async () => {
    try {
      const config = loadConfig();
      const wallet = new CircleWallet(config);

      console.log('Your Wallets:\n');
      const wallets = await wallet.listWallets();

      if (wallets.length === 0) {
        console.log('No wallets found. Run "circle-wallet create" to create one.');
        return;
      }

      const defaultWalletId = getDefaultWallet();

      for (const w of wallets) {
        const isDefault = w.id === defaultWalletId ? ' (default)' : '';

        // Fetch balance for each wallet
        let balanceDisplay = 'Loading...';
        try {
          const balance = await wallet.getBalance(w.id);
          const formattedBalance = formatUSDCBalance(balance);
          balanceDisplay = `${formattedBalance} USDC`;
        } catch (error) {
          balanceDisplay = 'Error fetching balance';
        }

        console.log(`${w.address}${isDefault}`);
        console.log(`  ID: ${w.id}`);
        console.log(`  Chain: ${w.blockchain}`);
        console.log(`  State: ${w.state}`);
        console.log(`  Balance: ${balanceDisplay}\n`);
      }

    } catch (error) {
      console.error('❌ Error:', error);
      process.exit(1);
    }
  });

/**
 * Config command
 */
program
  .command('config')
  .description('View current configuration')
  .action(() => {
    try {
      const config = loadConfig();

      console.log('⚙️  Circle Wallet Configuration:\n');
      console.log(`  API Key: ${config.apiKey.substring(0, 20)}...`);
      console.log(`  Environment: ${config.env}`);
      console.log(`  Default Chain: ${config.defaultChain}`);
      console.log(`  Default Wallet: ${getDefaultWallet() || 'None'}`);

    } catch (error) {
      console.error('❌ No configuration found. Run "circle-wallet:setup" first.');
      process.exit(1);
    }
  });

/**
 * Drip command (testnet only)
 */
program
  .command('drip')
  .description('Request testnet USDC from faucet (sandbox only)')
  .argument('[address]', 'Address to fund (uses default wallet if not provided)')
  .option('--chain <blockchain>', 'Blockchain to request tokens on (e.g., ARC-TESTNET, BASE-SEPOLIA)')
  .action(async (address?: string, options?: { chain?: string }) => {
    const config = loadConfig();

    if (config.env !== 'sandbox') {
      console.error('❌ Faucet only available in sandbox environment');
      process.exit(1);
    }

    // Determine which chain to use for drip
    let targetChain = config.defaultChain || 'ARC-TESTNET';

    if (options?.chain) {
      // User specified chain explicitly
      const chainUpper = options.chain.toUpperCase();

      // Validate chain exists
      if (!isValidChain(chainUpper)) {
        console.error(`❌ Invalid chain: ${chainUpper}`);
        console.log('Run "circle-wallet chains --testnet" to see supported testnet chains');
        process.exit(1);
      }

      // Verify it's a testnet chain
      const chainInfo = getChainInfo(chainUpper);
      if (chainInfo?.network !== 'testnet') {
        console.error(`❌ Chain ${chainUpper} is not a testnet. Faucet only works on testnets.`);
        process.exit(1);
      }

      targetChain = chainUpper;
    }

    let targetAddress = address;
    if (!targetAddress) {
      // Get default wallet address from local storage first
      const walletId = getDefaultWallet();
      if (walletId) {
        // Try local wallets.json first
        const localWallets = loadWallets();
        let defaultWallet = localWallets.find(w => w.id === walletId);

        // If not found locally, query API
        if (!defaultWallet) {
          const wallet = new CircleWallet(config);
          const wallets = await wallet.listWallets();
          defaultWallet = wallets.find(w => w.id === walletId);
        }

        if (defaultWallet) {
          targetAddress = defaultWallet.address;
          // Auto-detect chain from wallet if no explicit chain specified
          if (!options?.chain) {
            targetChain = defaultWallet.blockchain;
            console.log(`🔍 Auto-detected chain from default wallet: ${targetChain}`);
          }
        }
      }
    }

    if (!targetAddress) {
      console.error('❌ No address provided and no default wallet found');
      console.log('Run "circle-wallet create" to create your first wallet');
      process.exit(1);
    }

    // Validate address format
    if (!isValidEthereumAddress(targetAddress)) {
      console.error('❌ Invalid Ethereum address format');
      console.log('Address must be 0x followed by 40 hexadecimal characters');
      console.log('Run "circle-wallet list" to see your wallet addresses');
      process.exit(1);
    }

    console.log('💧 Requesting testnet USDC...');
    console.log(`   Address: ${targetAddress}`);
    console.log(`   Chain: ${targetChain}`);

    try {
      const wallet = new CircleWallet(config);
      await wallet.requestTestnetTokens(targetAddress, targetChain);

      console.log('\n✅ Testnet USDC requested successfully!');
      console.log('Tokens should arrive in a few moments');
      console.log('Gas fees covered by Circle Gas Station');
      console.log('\nNext Steps:');
      console.log('  1. circle-wallet balance                 # Check your balance');
      console.log('  2. circle-wallet create "Second Wallet"  # Create another wallet');
      console.log('  3. circle-wallet send <to-address> 5 --from <from-address>  # Send USDC');
    } catch (error: any) {
      console.error('\n❌ Faucet request failed:', error.message || error);
      console.log('\nAlternative: Visit https://faucet.circle.com');
      console.log('Note: Faucet drips 20 USDC every 2 hours');
    }
  });

// Helper functions
function loadWallets(): any[] {
  const walletsFile = path.join(process.env.HOME || '~', '.openclaw', 'circle-wallet', 'wallets.json');
  if (!fs.existsSync(walletsFile)) {
    return [];
  }
  return JSON.parse(fs.readFileSync(walletsFile, 'utf-8'));
}

function saveWallet(wallet: any): void {
  const walletsFile = path.join(process.env.HOME || '~', '.openclaw', 'circle-wallet', 'wallets.json');
  const wallets = loadWallets();
  wallets.push(wallet);
  fs.writeFileSync(walletsFile, JSON.stringify(wallets, null, 2));
}

function getDefaultWallet(): string | null {
  const configFile = path.join(process.env.HOME || '~', '.openclaw', 'circle-wallet', 'default-wallet.txt');
  if (!fs.existsSync(configFile)) {
    return null;
  }
  return fs.readFileSync(configFile, 'utf-8').trim();
}

function saveDefaultWallet(walletId: string): void {
  const configFile = path.join(process.env.HOME || '~', '.openclaw', 'circle-wallet', 'default-wallet.txt');
  fs.writeFileSync(configFile, walletId);
}

/**
 * Chains command - List supported blockchains
 */
program
  .command('chains')
  .description('List all supported blockchains')
  .option('--show-tokens', 'Show USDC token IDs')
  .option('--mainnet', 'Show only mainnet chains')
  .option('--testnet', 'Show only testnet chains')
  .action((options: { showTokens?: boolean; mainnet?: boolean; testnet?: boolean }) => {
    console.log('Supported Blockchains\n');

    let chains = Object.values(SUPPORTED_CHAINS);

    if (options.mainnet) {
      chains = getMainnetChains();
    } else if (options.testnet) {
      chains = getTestnetChains();
    }

    // Group by network
    const mainnets = chains.filter(c => c.network === 'mainnet');
    const testnets = chains.filter(c => c.network === 'testnet');

    if (mainnets.length > 0 && !options.testnet) {
      console.log('MAINNETS:');
      mainnets.forEach(chain => {
        const chainId = chain.id.padEnd(20);
        console.log(`  ${chainId} ${chain.name}`);
        if (options.showTokens && chain.usdcTokenId) {
          console.log(`    Token ID: ${chain.usdcTokenId}`);
        }
      });
      console.log('');
    }

    if (testnets.length > 0 && !options.mainnet) {
      console.log('TESTNETS:');
      testnets.forEach(chain => {
        const chainId = chain.id.padEnd(20);
        console.log(`  ${chainId} ${chain.name}`);
        if (options.showTokens && chain.usdcTokenId) {
          console.log(`    Token ID: ${chain.usdcTokenId}`);
        }
      });
      console.log('');
    }

    console.log(`Total: ${chains.length} chains (${mainnets.length} mainnet, ${testnets.length} testnet)`);
  });

program.parse();
```

### src/config.ts

```typescript
/**
 * Configuration Management
 */

import * as fs from 'fs';
import * as path from 'path';
import type { WalletConfig } from './wallet';

const CONFIG_DIR = path.join(process.env.HOME || '~', '.openclaw', 'circle-wallet');
const CONFIG_FILE = path.join(CONFIG_DIR, 'config.json');

export function ensureConfigDir(): void {
  if (!fs.existsSync(CONFIG_DIR)) {
    fs.mkdirSync(CONFIG_DIR, { recursive: true });
  }
}

export function loadConfig(): WalletConfig {
  ensureConfigDir();

  if (!fs.existsSync(CONFIG_FILE)) {
    throw new Error('No configuration found. Run "circle-wallet setup" first.');
  }

  const config = JSON.parse(fs.readFileSync(CONFIG_FILE, 'utf-8'));
  return config;
}

export function saveConfig(config: WalletConfig): void {
  ensureConfigDir();
  fs.writeFileSync(CONFIG_FILE, JSON.stringify(config, null, 2));
}

export function configExists(): boolean {
  return fs.existsSync(CONFIG_FILE);
}
```

### src/entity.ts

```typescript
/**
 * Entity Secret Management
 * Uses Circle SDK's functions for entity secret generation and registration
 */

import * as crypto from 'crypto';
import { registerEntitySecretCiphertext } from '@circle-fin/developer-controlled-wallets';

/**
 * Generate a new entity secret (32 bytes hex string)
 */
export function generateEntitySecret(): string {
  const buffer = crypto.randomBytes(32);
  return buffer.toString('hex');
}

/**
 * Register entity secret with Circle
 * Uses Circle SDK's registerEntitySecretCiphertext
 */
export async function registerEntitySecret(
  apiKey: string,
  entitySecret: string
): Promise<{ success: boolean; error?: string }> {
  try {
    // Register the entity secret with Circle using SDK
    // The SDK handles generating the ciphertext internally
    const response = await registerEntitySecretCiphertext({
      entitySecret,
      apiKey
    });

    if (response.data) {
      return { success: true };
    }

    return {
      success: false,
      error: 'Registration failed - no data returned'
    };
  } catch (error) {
    return {
      success: false,
      error: error instanceof Error ? error.message : 'Unknown error'
    };
  }
}
```

### src/index.ts

```typescript
/**
 * Circle Wallet Skill - Main Export
 * Reusable USDC wallet functionality for OpenClaw agents
 */

export { CircleWallet } from './wallet';
export type { WalletConfig } from './wallet';
export { loadConfig, saveConfig, configExists, ensureConfigDir } from './config';
export { generateEntitySecret, registerEntitySecret } from './entity';
export { isValidEthereumAddress, resolveWalletId, validateUSDCAmount, formatUSDCBalance } from './utils';
export { SUPPORTED_CHAINS, getChainInfo, getMainnetChains, getTestnetChains, isValidChain, getUSDCTokenId } from './chains';
export type { ChainInfo } from './chains';
```

### src/utils.ts

```typescript
/**
 * Utility functions for Circle Wallet Skill
 */

/**
 * Validates Ethereum address format
 * @param address - The address to validate
 * @returns true if valid Ethereum address format
 */
export function isValidEthereumAddress(address: string): boolean {
  return /^0x[a-fA-F0-9]{40}$/.test(address);
}

/**
 * Resolves a wallet identifier (ID or address) to a wallet ID
 * @param identifier - Wallet ID (UUID) or wallet address (0x...)
 * @param wallets - Array of wallets to search
 * @returns Wallet ID if found, null otherwise
 */
export function resolveWalletId(identifier: string, wallets: any[]): string | null {
  // Check if it's already a wallet ID (UUID format)
  if (/^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i.test(identifier)) {
    return identifier;
  }

  // Check if it's a wallet address
  const wallet = wallets.find(w => w.address.toLowerCase() === identifier.toLowerCase());
  return wallet?.id || null;
}

/**
 * Validates USDC amount format and value
 * @param amount - Amount as string
 * @returns Validation result with error message or parsed value
 */
export function validateUSDCAmount(amount: string): { valid: boolean; error?: string; value?: number } {
  // Parse amount
  const amountNum = parseFloat(amount);

  // Check if valid number
  if (isNaN(amountNum)) {
    return { valid: false, error: 'Amount must be a valid number' };
  }

  // Check if positive
  if (amountNum <= 0) {
    return { valid: false, error: 'Amount must be greater than 0' };
  }

  // Check decimal places (USDC has 6 decimals max)
  const decimalMatch = amount.match(/\.(\d+)/);
  if (decimalMatch && decimalMatch[1].length > 6) {
    return { valid: false, error: 'Amount cannot have more than 6 decimal places (USDC standard)' };
  }

  return { valid: true, value: amountNum };
}

/**
 * Formats USDC balance for display (removes trailing zeros)
 * @param balance - Balance as number or string
 * @returns Formatted balance string
 */
export function formatUSDCBalance(balance: number | string): string {
  const balanceNum = typeof balance === 'number' ? balance : parseFloat(balance);
  return balanceNum.toFixed(6).replace(/\.?0+$/, '');
}
```

### src/wallet.ts

```typescript
import { initiateDeveloperControlledWalletsClient } from '@circle-fin/developer-controlled-wallets';
import type { Wallet, Balance, Blockchain } from '@circle-fin/developer-controlled-wallets';
import { isValidEthereumAddress } from './utils';
import { getUSDCTokenId } from './chains';

export interface WalletConfig {
  apiKey: string;
  entitySecret: string;
  env?: 'sandbox' | 'production';
  defaultChain?: string;
  walletSetId?: string;
}


export class CircleWallet {
  private client: ReturnType<typeof initiateDeveloperControlledWalletsClient>;
  private config: WalletConfig;

  constructor(config: WalletConfig) {
    this.config = {
      env: 'sandbox',
      defaultChain: 'BASE-SEPOLIA',
      ...config
    };

    this.client = initiateDeveloperControlledWalletsClient({
      apiKey: this.config.apiKey,
      entitySecret: this.config.entitySecret,
    });
  }

  async createWalletSet(name: string): Promise<string> {
    const response = await this.client.createWalletSet({ name });
    if (!response.data?.walletSet?.id) {
      throw new Error('Failed to create wallet set');
    }
    return response.data.walletSet.id;
  }

  async createWallet(name: string, walletSetId?: string): Promise<Wallet> {
    const params: any = {
      blockchains: [this.config.defaultChain as Blockchain],
      count: 1,
      accountType: 'SCA',
    };

    if (walletSetId) {
      params.walletSetId = walletSetId;
    }

    const response = await this.client.createWallets(params);
    if (!response.data?.wallets || response.data.wallets.length === 0) {
      throw new Error('Failed to create wallet');
    }
    return response.data.wallets[0];
  }

  async getBalance(walletId: string): Promise<number> {
    const response = await this.client.getWalletTokenBalance({ id: walletId });
    if (!response.data?.tokenBalances) {
      return 0;
    }

    const usdcBalance = response.data.tokenBalances.find((b: Balance) =>
      b.token.symbol === 'USDC' ||
      b.token.symbol === 'USDC-TESTNET' ||
      (b.token.name && b.token.name.includes('USDC'))
    );

    return usdcBalance ? parseFloat(usdcBalance.amount) : 0;
  }

  async sendUSDC(params: {
    fromWalletId: string;
    toAddress: string;
    amount: string;
    tokenId?: string;
  }): Promise<{ transactionId: string; status: string }> {
    // Validate Ethereum address format
    if (!isValidEthereumAddress(params.toAddress)) {
      throw new Error('Invalid Ethereum address format. Address must be 0x followed by 40 hexadecimal characters');
    }

    const chain = this.config.defaultChain || 'ARC-TESTNET';
    const tokenId = params.tokenId || getUSDCTokenId(chain);

    if (!tokenId) {
      throw new Error(`USDC token ID not found for chain: ${chain}`);
    }

    const response = await this.client.createTransaction({
      walletId: params.fromWalletId,
      tokenId,
      destinationAddress: params.toAddress,
      amount: [params.amount],
      fee: { type: 'level', config: { feeLevel: 'MEDIUM' } }
    });

    if (!response.data?.id) {
      throw new Error('Transaction creation failed');
    }

    return {
      transactionId: response.data.id,
      status: response.data.state || 'INITIATED'
    };
  }

  async getTransactionStatus(transactionId: string): Promise<{
    state: string;
    txHash?: string;
    errorReason?: string;
  }> {
    const response = await this.client.getTransaction({ id: transactionId });
    const tx = response.data?.transaction;
    if (!tx) {
      throw new Error('Transaction not found');
    }
    return { state: tx.state, txHash: tx.txHash, errorReason: tx.errorReason };
  }

  async waitForTransaction(
    transactionId: string,
    maxWaitMs: number = 120000
  ): Promise<{ success: boolean; txHash?: string; error?: string }> {
    const startTime = Date.now();
    const pollInterval = 5000;

    while (Date.now() - startTime < maxWaitMs) {
      try {
        const status = await this.getTransactionStatus(transactionId);

        if (status.state === 'COMPLETE' || status.state === 'CONFIRMED') {
          return { success: true, txHash: status.txHash };
        }
        if (status.state === 'FAILED' || status.state === 'DENIED') {
          return { success: false, error: status.errorReason || 'Transaction failed' };
        }

        await new Promise(resolve => setTimeout(resolve, pollInterval));
      } catch {
        await new Promise(resolve => setTimeout(resolve, pollInterval));
      }
    }

    return { success: false, error: 'Transaction timeout' };
  }

  async listWallets(): Promise<Wallet[]> {
    const response = await this.client.listWallets({});
    return response.data?.wallets || [];
  }

  async getWallet(walletId: string): Promise<Wallet | null> {
    const wallets = await this.listWallets();
    return wallets.find(w => w.id === walletId) || null;
  }

  getUSDCTokenId(): string {
    const chain = this.config.defaultChain || 'ARC-TESTNET';
    return getUSDCTokenId(chain) || '';
  }

  async requestTestnetTokens(address: string, blockchain?: string): Promise<void> {
    const chain = blockchain || this.config.defaultChain || 'ARC-TESTNET';
    await this.client.requestTestnetTokens({
      address,
      blockchain: chain as any,
      usdc: true,
    });
  }
}
```

### tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2020",
    "module": "commonjs",
    "lib": ["ES2020"],
    "declaration": true,
    "declarationMap": true,
    "sourceMap": true,
    "outDir": "./dist",
    "rootDir": "./src",
    "strict": true,
    "esModuleInterop": true,
    "skipLibCheck": true,
    "forceConsistentCasingInFileNames": true,
    "resolveJsonModule": true,
    "moduleResolution": "node"
  },
  "include": ["src/**/*"],
  "exclude": ["node_modules", "dist"]
}
```

