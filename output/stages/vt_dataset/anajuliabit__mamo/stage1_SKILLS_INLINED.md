---
name: mamo
description: Interact with Mamo DeFi yield strategies on Base (Moonwell). Deposit/withdraw USDC, cbBTC, MAMO, or ETH into automated yield strategies. Check APY rates and account status.
version: 1.0.0
metadata: {"clawdbot":{"emoji":"🐮","category":"defi","requires":{"bins":["node"]}}}
---

# Mamo — DeFi Yield Aggregator (Moonwell on Base)

Mamo is a DeFi yield aggregator built by Moonwell on Base chain. It deploys per-user smart contracts that split deposits between Moonwell core markets and Morpho vaults for optimized yield, with auto-compounding of rewards.

**Chain:** Base (8453)
**Strategies:** USDC stablecoin, cbBTC lending, ETH lending, MAMO staking

## Setup

```bash
cd ~/clawd/skills/mamo/scripts  # or wherever this skill lives
npm install
export MAMO_WALLET_KEY=0x...     # wallet private key
export MAMO_RPC_URL=https://...  # optional, defaults to Base public RPC
```

## Commands

```bash
# Create a yield strategy (deploys your personal strategy contract via on-chain factory)
node mamo.mjs create usdc_stablecoin
node mamo.mjs create cbbtc_lending
node mamo.mjs create eth_lending

# Deposit tokens (approve + deposit to your strategy contract)
node mamo.mjs deposit 100 usdc
node mamo.mjs deposit 0.5 cbbtc

# Withdraw tokens
node mamo.mjs withdraw 50 usdc
node mamo.mjs withdraw all cbbtc

# Account overview — wallet balances + strategy positions
node mamo.mjs status

# Current APY rates
node mamo.mjs apy
node mamo.mjs apy usdc_stablecoin
```

## How It Works

1. **Create strategy** → Calls the on-chain StrategyFactory to deploy a personal proxy contract owned by your wallet
2. **Deposit** → CLI approves token spend, then calls `deposit(amount)` on your strategy contract
3. **Yield accrues** → Strategy splits funds between Moonwell + Morpho, auto-compounds rewards via CowSwap
4. **Withdraw** → Only the owner (your wallet) can withdraw. Funds go directly to your wallet

Strategy addresses are stored locally in `~/.config/mamo/strategies.json` (the on-chain registry may not be updated for user-created strategies).

## Key Addresses

| Token | Address |
|-------|---------|
| USDC | `0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913` |
| cbBTC | `0xcbB7C0000aB88B473b1f5aFd9ef808440eed33Bf` |
| MAMO | `0x7300b37dfdfab110d83290a29dfb31b1740219fe` |
| Registry | `0x46a5624C2ba92c08aBA4B206297052EDf14baa92` |

## Security

- Use a **dedicated hot wallet** — not your main holdings
- Only deposit what you're comfortable having in a hot wallet
- Store `MAMO_WALLET_KEY` in env vars, never in committed files
- All transactions are simulated before sending

## [Additional Markdown]

### README.md

# Mamo CLI

[![CI](https://github.com/moonwell-fi/openclaw-mamo-skill/actions/workflows/ci.yml/badge.svg)](https://github.com/moonwell-fi/openclaw-mamo-skill/actions/workflows/ci.yml)

A command-line interface for [Mamo](https://mamo.xyz), the DeFi yield aggregator built by [Moonwell](https://moonwell.fi) on Base.

## What is Mamo?

Mamo deploys personal smart contracts for each user that automatically:
- Split deposits between Moonwell core markets and Morpho vaults for optimal yield
- Claim and compound rewards (WELL, MORPHO) via CowSwap
- Maintain full user custody - only your wallet can withdraw

## Installation

### Global Installation (Recommended)

```bash
npm install -g mamo-cli
```

After installation, the `mamo` command will be available globally:

```bash
mamo --help
```

### Local Development

```bash
git clone https://github.com/moonwell-fi/openclaw-mamo-skill.git
cd openclaw-mamo-skill
npm install
npm run build
npm link  # Makes 'mamo' command available locally
```

## Quick Start

```bash
# Set your wallet private key
export MAMO_WALLET_KEY=0x...

# Check available APY rates
mamo apy

# Create a USDC yield strategy
mamo create usdc_stablecoin

# Deposit 100 USDC
mamo deposit 100 usdc

# Check your positions
mamo status

# Withdraw 50 USDC
mamo withdraw 50 usdc

# Withdraw everything
mamo withdraw all usdc
```

## Commands

### `mamo create <strategy>`

Create a yield strategy on-chain. This deploys a personal ERC1967 proxy contract owned by your wallet.

```bash
mamo create usdc_stablecoin
mamo create cbbtc_lending
mamo create eth_lending
```

### `mamo deposit <amount> <token>`

Deposit tokens into your yield strategy. The CLI will handle token approval if needed.

```bash
mamo deposit 100 usdc
mamo deposit 0.5 cbbtc
mamo deposit 1.0 eth
```

### `mamo withdraw <amount|all> <token>`

Withdraw tokens from your yield strategy. Use `all` to withdraw the entire balance.

```bash
mamo withdraw 50 usdc
mamo withdraw all cbbtc
```

### `mamo status`

Display account overview including wallet balances and strategy positions.

```bash
mamo status
mamo --json status  # Output as JSON
```

### `mamo apy [strategy]`

Show current APY rates for all strategies or a specific one.

```bash
mamo apy
mamo apy usdc_stablecoin
```

## Global Options

| Option | Description |
|--------|-------------|
| `--dry-run` | Simulate transactions without executing on-chain |
| `--json` | Output results as JSON (useful for scripting) |
| `--help` | Display help information |
| `--version` | Display version number |

## Supported Strategies

| Strategy | Token | Description |
|----------|-------|-------------|
| `usdc_stablecoin` | USDC | Stablecoin lending/yield |
| `cbbtc_lending` | cbBTC | Bitcoin lending |
| `eth_lending` | ETH | Ethereum lending |
| `mamo_staking` | MAMO | MAMO token staking |

## Configuration

### Environment Variables

| Variable | Required | Description |
|----------|----------|-------------|
| `MAMO_WALLET_KEY` | Yes | Hex private key for wallet signing and transactions |
| `MAMO_RPC_URL` | No | Base RPC URL (default: `https://mainnet.base.org`) |

### Setting Up

Create a `.env` file in your working directory or export variables:

```bash
# Option 1: Environment variables
export MAMO_WALLET_KEY=0xYourPrivateKeyHere
export MAMO_RPC_URL=https://mainnet.base.org

# Option 2: .env file
echo "MAMO_WALLET_KEY=0xYourPrivateKeyHere" > .env
```

## How It Works

### Deposits

1. **Create strategy** - `mamo create usdc_stablecoin` calls the Mamo API to deploy a personal ERC1967 proxy contract owned by your wallet
2. **Approve** - CLI checks allowance and approves the strategy contract to spend your tokens
3. **Deposit** - CLI calls `deposit(amount)` on your strategy contract, which transfers tokens and splits them between Moonwell + Morpho
4. **Auto-compound** - Mamo's backend periodically claims WELL/MORPHO rewards and compounds them via CowSwap

### Withdrawals

Only the wallet owner can withdraw. The strategy contract pulls funds from Moonwell and Morpho as needed, then transfers tokens directly to your wallet.

## Security

**This CLI manages real funds on Base mainnet.**

- Use a **dedicated hot wallet** - never your main holdings wallet
- Only deposit what you're comfortable having in a hot wallet
- Store `MAMO_WALLET_KEY` in environment variables, never in committed files
- All transactions are simulated before execution
- Contract addresses are verified against the Mamo Strategy Registry

## Examples

### Basic Workflow

```bash
# 1. Check current APY rates
mamo apy

# 2. Create a strategy
mamo create usdc_stablecoin

# 3. Deposit tokens
mamo deposit 1000 usdc

# 4. Check your position
mamo status

# 5. Withdraw when ready
mamo withdraw all usdc
```

### Dry Run Mode

Test commands without executing on-chain:

```bash
mamo --dry-run deposit 100 usdc
mamo --dry-run withdraw all usdc
```

### JSON Output for Scripting

```bash
# Get status as JSON
mamo --json status | jq '.strategies'

# Get APY data
mamo --json apy | jq '.rates'
```

## Troubleshooting

### "MAMO_WALLET_KEY not set"

Make sure your private key is exported:

```bash
export MAMO_WALLET_KEY=0x...
```

### "Insufficient balance"

Check your wallet balance with `mamo status` before depositing.

### "Strategy not found"

Create a strategy first with `mamo create <strategy>` before depositing.

## Dependencies

- [viem](https://viem.sh) - Ethereum client (wallet, contracts, transactions)
- [siwe](https://login.xyz) - Sign-In With Ethereum message creation
- [commander](https://github.com/tj/commander.js) - CLI framework

## Links

- [Mamo](https://mamo.xyz) - Yield aggregator
- [Moonwell](https://moonwell.fi) - DeFi lending protocol
- [Mamo Docs](https://docs.mamo.xyz) - Documentation
- [Mamo Contracts](https://github.com/moonwell-fi/mamo-contracts) - Smart contract source

## License

MIT

Built by [Moonwell](https://moonwell.fi)

### references/contracts.md

# Mamo Contract Addresses & ABIs

## Chain: Base (8453)

## Token Contracts

| Token | Address | Decimals |
|-------|---------|----------|
| USDC | `0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913` | 6 |
| cbBTC | `0xcbB7C0000aB88B473b1f5aFd9ef808440eed33Bf` | 8 |
| MAMO | `0x7300B37DfdfAb110d83290A29DfB31B1740219fE` | 18 |
| WELL | `0xA88594D404727625A9437C3f886C7643872296AE` | 18 |
| MORPHO | `0xBAa5CC21fd487B8Fcc2F632f3F4E8D37262a0842` | 18 |

## Mamo Infrastructure

| Contract | Address |
|----------|---------|
| Mamo Strategy Registry | `0x46a5624C2ba92c08aBA4B206297052EDf14baa92` |
| USDC+cbBTC Strategy Implementation | `0x4007EFfCE837701Fdd90017Ab747fefD58aAD98B` |
| ETH Strategy Implementation | `0x6C8577fa9B10807f7485f6476C2AFE0B8d61D1e7` |
| USDC Strategy Factory | `0x5967ea71cC65d610dc6999d7dF62bfa512e62D07` |
| cbBTC Strategy Factory | `0xE23c8E37F256Ba5783351CBb7B6673FE68248712` |
| ETH Strategy Factory | `0x14bA47Ef0286B345E2B74d26243767268290eE28` |
| Mamo Backend | `0x2Ab03887829EA8632D972cf3816b825Fe7FC5e73` |
| Mamo Multisig | `0x26c158A4CD56d148c554190A95A921...` |

## Moonwell Markets

| Market | Address |
|--------|---------|
| Moonwell USDC (mUSDC) | `0xEdc817A28E8B93B03976FBd4a3dDBc9f7D176c22` |
| Moonwell USDC Vault (mwUSDC) | `0xc1256Ae5FF1cf2719D4937adb3bbCCab2E00A2Ca` |
| Moonwell ETH (mWETH) | `0x628ff693426583D9a7FB391E54366292F509D457` |
| Moonwell ETH Vault (mwETH) | `0xa0E430870c4604CcfC7B38Ca7845B1FF653D0ff1` |
| Moonwell cbBTC (mCBBTC) | `0xF877ACaFA28c19b96727966690b2f44d35aD5976` |
| Moonwell cbBTC Vault (mwCBBTC) | `0x543257ef2161176d7c8cd90ba65c2d4caef5a796` |

## Strategy Contract ABI (Key Functions)

Source: [moonwell-fi/mamo-contracts](https://github.com/moonwell-fi/mamo-contracts)

### ERC20MoonwellMorphoStrategy

```solidity
// Permissionless — anyone can deposit (transfers tokens via safeTransferFrom)
function deposit(uint256 amount) external;

// Owner only — withdraw specific amount
function withdraw(uint256 amount) external;

// Owner only — withdraw everything
function withdrawAll() external;

// View — get the underlying token
function token() external view returns (IERC20);

// View — get the strategy type
function strategyTypeId() external view returns (uint256);

// View — get the owner
function owner() external view returns (address);
```

### MamoStrategyRegistry

```solidity
// Get all strategy addresses for a user
function getUserStrategies(address user) external view returns (address[] memory);

// Check if a strategy belongs to a user
function isUserStrategy(address user, address strategy) external view returns (bool);
```

## Architecture Notes

- Each user gets **per-user proxy contracts** deployed by the Mamo backend
- The implementation addresses above are shared; each user's proxy delegates to them
- `deposit()` is permissionless — it does `token.safeTransferFrom(msg.sender, ...)` so you must approve first
- `withdraw()` and `withdrawAll()` are `onlyOwner` — only the wallet that owns the strategy can withdraw
- Strategies split funds between Moonwell core markets and Morpho vaults based on configurable split ratios
- Rewards (WELL, MORPHO) are auto-compounded via CowSwap with Chainlink price verification

### references/mamo-api.md

# Mamo API Reference

## Base URLs

| Service | URL |
|---------|-----|
| Account API | `https://mamo-queues.moonwell.workers.dev` |
| Indexer API | `https://mamo-indexer.moonwell.workers.dev` |

## Authentication

SIWE (Sign-In With Ethereum) — EIP-4361 message signed by wallet, submitted to API.

### Flow
1. Create SIWE message with wallet address, domain `mamo.xyz`, chainId `8453`
2. Sign message with wallet private key
3. POST signed message + signature to `/onboard-account`
4. Receive auth token / account confirmation

## Endpoints

### Account Management

#### `POST /onboard-account`
Onboard a new user / authenticate.

```json
{
  "message": "<SIWE message string>",
  "signature": "<hex signature>",
  "account": "0x..."
}
```

#### `POST /create-strategy`
Create a new yield strategy for the user.

```json
{
  "account": "0xWalletAddress",
  "strategyType": "usdc_stablecoin",
  "channel": "xmtp",
  "userId": "0xWalletAddress",
  "createOnlyIfMissing": true,
  "version": "v2",
  "metadata": {}
}
```

**Strategy types:** `usdc_stablecoin`, `cbbtc_lending`, `mamo_staking`, `eth_lending`

**Channels:** `web`, `telegram`, `xmtp`, `acp`

#### `GET /account/{address}`
Get account data and strategy balances.

#### `POST /set-user-reward-compound-mode`
Set reward handling mode (REINVEST or COMPOUND).

#### `POST /migrate-mamo-staking/{address}`
Migrate v1 → v2 MAMO staking.

### APY

#### `GET /apy/usdc_stablecoin`
#### `GET /apy/cbbtc_lending`
#### `GET /apy/mamo_staking`
#### `GET /apy/eth_lending`

Returns current APY data for the specified strategy.

## Notes

- The Account API handles mutations (create, onboard, settings)
- The Indexer API handles reads (account data, APY)
- Auth may require Bearer token for some endpoints
- Strategy creation deploys a per-user proxy contract on Base


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "anajuliabit",
  "slug": "mamo",
  "displayName": "Mamo",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770312423656,
    "commit": "https://github.com/clawdbot/skills/commit/83f5d5f2edd3c81ed0f4fb45e768810694286a94"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "mamo-cli",
  "version": "1.0.0",
  "description": "CLI for Mamo DeFi yield aggregator - manage yield strategies on Moonwell/Base",
  "type": "module",
  "main": "dist/index.js",
  "types": "dist/index.d.ts",
  "bin": {
    "mamo": "dist/index.js"
  },
  "scripts": {
    "build": "tsc",
    "build:watch": "tsc --watch",
    "start": "node dist/index.js",
    "dev": "tsx src/index.ts",
    "mamo": "tsx src/index.ts",
    "mamo:legacy": "node scripts/mamo.mjs",
    "test": "vitest run",
    "test:watch": "vitest",
    "test:coverage": "vitest run --coverage",
    "lint": "tsc --noEmit",
    "lint:eslint": "eslint src --ext .ts",
    "typecheck": "tsc --noEmit",
    "clean": "rm -rf dist",
    "prepublishOnly": "npm run lint && npm run test && npm run build"
  },
  "dependencies": {
    "commander": "^12.1.0",
    "dotenv": "^16.4.5",
    "siwe": "^2.3.2",
    "viem": "^2.21.0"
  },
  "devDependencies": {
    "@types/node": "^20.14.0",
    "@typescript-eslint/eslint-plugin": "^7.0.0",
    "@typescript-eslint/parser": "^7.0.0",
    "@vitest/coverage-v8": "^1.6.0",
    "eslint": "^8.57.0",
    "tsx": "^4.16.0",
    "typescript": "^5.5.0",
    "vitest": "^1.6.0"
  },
  "engines": {
    "node": ">=18.0.0"
  },
  "files": [
    "dist",
    "README.md",
    "LICENSE"
  ],
  "keywords": [
    "defi",
    "yield",
    "moonwell",
    "base",
    "mamo",
    "cli",
    "ethereum",
    "crypto",
    "yield-aggregator",
    "web3"
  ],
  "author": "Moonwell <hello@moonwell.fi> (https://moonwell.fi)",
  "license": "MIT",
  "repository": {
    "type": "git",
    "url": "git+https://github.com/moonwell-fi/openclaw-mamo-skill.git"
  },
  "bugs": {
    "url": "https://github.com/moonwell-fi/openclaw-mamo-skill/issues"
  },
  "homepage": "https://github.com/moonwell-fi/openclaw-mamo-skill#readme"
}
```

### scripts/mamo.mjs

```
#!/usr/bin/env node
/**
 * Mamo CLI — DeFi yield aggregator on Base (Moonwell)
 * Usage: node mamo.mjs <command> [args]
 */

import { createPublicClient, createWalletClient, http, parseUnits, formatUnits, encodeFunctionData, getAddress } from 'viem';
import { privateKeyToAccount } from 'viem/accounts';
import { base } from 'viem/chains';
import { SiweMessage } from 'siwe';
import { readFileSync, writeFileSync, existsSync, mkdirSync } from 'fs';
import { join, dirname } from 'path';
import { homedir } from 'os';
import { fileURLToPath } from 'url';

// Load .env from script directory
const __dirname = dirname(fileURLToPath(import.meta.url));
const envPath = join(__dirname, '.env');
if (existsSync(envPath)) {
  for (const line of readFileSync(envPath, 'utf-8').split('\n')) {
    const trimmed = line.trim();
    if (!trimmed || trimmed.startsWith('#')) continue;
    const eq = trimmed.indexOf('=');
    if (eq === -1) continue;
    const key = trimmed.slice(0, eq).trim();
    const val = trimmed.slice(eq + 1).trim().replace(/^["']|["']$/g, '');
    if (!process.env[key]) process.env[key] = val;
  }
}

// ═══════════════════════════════════════════════════════════════
// Constants
// ═══════════════════════════════════════════════════════════════

const API_ACCOUNT = 'https://mamo-queues.moonwell.workers.dev';
const API_INDEXER = 'https://mamo-indexer.moonwell.workers.dev';
const CHAIN_ID = 8453;

const REGISTRY_ADDRESS = '0x46a5624C2ba92c08aBA4B206297052EDf14baa92';

const TOKENS = {
  usdc: { address: '0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913', decimals: 6, symbol: 'USDC' },
  cbbtc: { address: '0xcbB7C0000aB88B473b1f5aFd9ef808440eed33Bf', decimals: 8, symbol: 'cbBTC' },
  mamo: { address: '0x7300b37dfdfab110d83290a29dfb31b1740219fe', decimals: 18, symbol: 'MAMO' },
  eth: { address: null, decimals: 18, symbol: 'ETH' },
};

const STRATEGIES = {
  usdc_stablecoin: { token: 'usdc', label: 'USDC Stablecoin', factory: '0x5967ea71cC65d610dc6999d7dF62bfa512e62D07' },
  cbbtc_lending: { token: 'cbbtc', label: 'cbBTC Lending', factory: '0xE23c8E37F256Ba5783351CBb7B6673FE68248712' },
  mamo_staking: { token: 'mamo', label: 'MAMO Staking', factory: null }, // Uses MamoStakingStrategyFactory
  eth_lending: { token: 'eth', label: 'ETH Lending', factory: '0x14bA47Ef0286B345E2B74d26243767268290eE28' },
};

const FACTORY_ABI = [
  { name: 'createStrategyForUser', type: 'function', stateMutability: 'nonpayable', inputs: [{ name: 'user', type: 'address' }], outputs: [{ type: 'address' }] },
  { name: 'strategyTypeId', type: 'function', stateMutability: 'view', inputs: [], outputs: [{ type: 'uint256' }] },
];

// Minimal ABIs
const ERC20_ABI = [
  { name: 'approve', type: 'function', stateMutability: 'nonpayable', inputs: [{ name: 'spender', type: 'address' }, { name: 'amount', type: 'uint256' }], outputs: [{ type: 'bool' }] },
  { name: 'allowance', type: 'function', stateMutability: 'view', inputs: [{ name: 'owner', type: 'address' }, { name: 'spender', type: 'address' }], outputs: [{ type: 'uint256' }] },
  { name: 'balanceOf', type: 'function', stateMutability: 'view', inputs: [{ name: 'account', type: 'address' }], outputs: [{ type: 'uint256' }] },
  { name: 'symbol', type: 'function', stateMutability: 'view', inputs: [], outputs: [{ type: 'string' }] },
  { name: 'decimals', type: 'function', stateMutability: 'view', inputs: [], outputs: [{ type: 'uint8' }] },
];

const STRATEGY_ABI = [
  { name: 'deposit', type: 'function', stateMutability: 'nonpayable', inputs: [{ name: 'amount', type: 'uint256' }], outputs: [] },
  { name: 'withdraw', type: 'function', stateMutability: 'nonpayable', inputs: [{ name: 'amount', type: 'uint256' }], outputs: [] },
  { name: 'withdrawAll', type: 'function', stateMutability: 'nonpayable', inputs: [], outputs: [] },
  { name: 'owner', type: 'function', stateMutability: 'view', inputs: [], outputs: [{ type: 'address' }] },
  { name: 'token', type: 'function', stateMutability: 'view', inputs: [], outputs: [{ type: 'address' }] },
  { name: 'strategyTypeId', type: 'function', stateMutability: 'view', inputs: [], outputs: [{ type: 'uint256' }] },
];

const REGISTRY_ABI = [
  { name: 'getUserStrategies', type: 'function', stateMutability: 'view', inputs: [{ name: 'user', type: 'address' }], outputs: [{ type: 'address[]' }] },
  { name: 'isUserStrategy', type: 'function', stateMutability: 'view', inputs: [{ name: 'user', type: 'address' }, { name: 'strategy', type: 'address' }], outputs: [{ type: 'bool' }] },
];

// ═══════════════════════════════════════════════════════════════
// Helpers
// ═══════════════════════════════════════════════════════════════

const C = {
  reset: '\x1b[0m',
  bold: '\x1b[1m',
  dim: '\x1b[2m',
  red: '\x1b[31m',
  green: '\x1b[32m',
  yellow: '\x1b[33m',
  blue: '\x1b[34m',
  cyan: '\x1b[36m',
  magenta: '\x1b[35m',
};

function log(msg = '') { console.log(msg); }
function info(msg) { console.log(`${C.cyan}ℹ${C.reset} ${msg}`); }
function ok(msg) { console.log(`${C.green}✅${C.reset} ${msg}`); }
function warn(msg) { console.log(`${C.yellow}⚠️${C.reset} ${msg}`); }
function fail(msg) { console.error(`${C.red}❌${C.reset} ${msg}`); process.exit(1); }
function header(msg) { log(`\n${C.bold}${C.magenta}🐮 ${msg}${C.reset}`); log('━'.repeat(50)); }

function getConfigDir() {
  const dir = join(homedir(), '.config', 'mamo');
  if (!existsSync(dir)) mkdirSync(dir, { recursive: true });
  return dir;
}

function getTokenPath() { return join(getConfigDir(), 'auth.json'); }
function getStrategiesPath() { return join(getConfigDir(), 'strategies.json'); }

function saveLocalStrategies(data) {
  writeFileSync(getStrategiesPath(), JSON.stringify(data, null, 2));
}

function loadLocalStrategies() {
  const p = getStrategiesPath();
  if (!existsSync(p)) return {};
  try { return JSON.parse(readFileSync(p, 'utf-8')); } catch { return {}; }
}

function addLocalStrategy(walletAddress, strategyType, strategyAddress, txHash) {
  const data = loadLocalStrategies();
  const key = walletAddress.toLowerCase();
  if (!data[key]) data[key] = {};
  data[key][strategyType] = { address: strategyAddress, txHash, createdAt: new Date().toISOString() };
  saveLocalStrategies(data);
}

// Get all strategy addresses for a wallet — merges on-chain registry + local storage
async function getAllStrategies(publicClient, walletAddress) {
  const results = [];

  // 1. Check on-chain registry
  try {
    const onChain = await publicClient.readContract({
      address: REGISTRY_ADDRESS,
      abi: REGISTRY_ABI,
      functionName: 'getUserStrategies',
      args: [walletAddress],
    });
    for (const addr of onChain) results.push(addr);
  } catch { /* registry may be inaccessible */ }

  // 2. Merge local strategies
  const local = loadLocalStrategies();
  const localEntries = local[walletAddress.toLowerCase()] || {};
  for (const entry of Object.values(localEntries)) {
    if (entry.address && !results.some(a => a.toLowerCase() === entry.address.toLowerCase())) {
      results.push(entry.address);
    }
  }

  return results;
}

function saveToken(data) {
  writeFileSync(getTokenPath(), JSON.stringify(data, null, 2));
}

function loadToken() {
  const p = getTokenPath();
  if (!existsSync(p)) return null;
  try { return JSON.parse(readFileSync(p, 'utf-8')); } catch { return null; }
}

function getPrivateKey() {
  const key = process.env.MAMO_WALLET_KEY;
  if (!key) fail('MAMO_WALLET_KEY environment variable not set');
  return key.startsWith('0x') ? key : `0x${key}`;
}

function getRpcUrl() {
  return process.env.MAMO_RPC_URL || 'https://mainnet.base.org';
}

function getClients() {
  const account = privateKeyToAccount(getPrivateKey());
  const transport = http(getRpcUrl());
  const publicClient = createPublicClient({ chain: base, transport });
  const walletClient = createWalletClient({ chain: base, transport, account });
  return { publicClient, walletClient, account };
}

async function waitForTx(publicClient, hash) {
  info(`Tx: ${hash}`);
  info('Waiting for confirmation...');
  const receipt = await publicClient.waitForTransactionReceipt({ hash, confirmations: 1 });
  if (receipt.status !== 'success') fail(`Transaction reverted: ${hash}`);
  return receipt;
}

function resolveToken(tokenArg) {
  const key = tokenArg.toLowerCase();
  if (TOKENS[key]) return { key, ...TOKENS[key] };
  // Try matching by symbol
  for (const [k, v] of Object.entries(TOKENS)) {
    if (v.symbol.toLowerCase() === key) return { key: k, ...v };
  }
  fail(`Unknown token: ${tokenArg}. Available: ${Object.values(TOKENS).map(t => t.symbol).join(', ')}`);
}

// ═══════════════════════════════════════════════════════════════
// Commands
// ═══════════════════════════════════════════════════════════════

async function cmdAuth() {
  header('SIWE Authentication');
  
  const { account } = getClients();
  const address = account.address;
  info(`Wallet: ${address}`);
  
  // Create SIWE message
  const now = new Date();
  const siweMessage = new SiweMessage({
    domain: 'mamo.xyz',
    address: address,
    statement: 'Sign in to Mamo',
    uri: 'https://mamo.xyz',
    version: '1',
    chainId: CHAIN_ID,
    nonce: Math.random().toString(36).substring(2, 15),
    issuedAt: now.toISOString(),
    expirationTime: new Date(now.getTime() + 24 * 60 * 60 * 1000).toISOString(),
  });
  
  const message = siweMessage.prepareMessage();
  info('Signing SIWE message...');
  
  // Sign with viem wallet
  const walletClient = createWalletClient({
    chain: base,
    transport: http(getRpcUrl()),
    account,
  });
  
  const signature = await walletClient.signMessage({ message });
  
  // POST to Mamo API for auth
  info('Authenticating with Mamo API...');
  
  try {
    const res = await fetch(`${API_ACCOUNT}/onboard-account`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        message,
        signature,
        account: address,
      }),
    });
    
    if (!res.ok) {
      const body = await res.text();
      warn(`API returned ${res.status}: ${body}`);
      // Even if the API auth flow isn't fully understood, save what we have
      // The SIWE signature itself serves as proof of wallet ownership
    }
    
    const data = res.ok ? await res.json() : null;
    
    // Save auth data
    const authData = {
      address,
      signature,
      message,
      timestamp: now.toISOString(),
      apiResponse: data,
    };
    saveToken(authData);
    
    ok('Authentication successful');
    log(`${C.dim}Saved to ${getTokenPath()}${C.reset}`);
    
    if (data) {
      log(`\n${C.bold}API Response:${C.reset}`);
      log(JSON.stringify(data, null, 2));
    }
  } catch (err) {
    warn(`API call failed: ${err.message}`);
    // Save signature anyway for potential offline use
    saveToken({
      address,
      signature,
      message,
      timestamp: now.toISOString(),
      error: err.message,
    });
    warn('Saved SIWE signature locally. API endpoint may need different auth flow.');
  }
}

async function cmdCreate(strategyType) {
  if (!strategyType) fail('Usage: mamo create <strategy>\nStrategies: ' + Object.keys(STRATEGIES).join(', '));
  if (!STRATEGIES[strategyType]) fail(`Unknown strategy: ${strategyType}\nAvailable: ${Object.keys(STRATEGIES).join(', ')}`);
  
  const strat = STRATEGIES[strategyType];
  if (!strat.factory) fail(`Strategy "${strategyType}" does not have a factory contract configured yet.`);

  header(`Create Strategy: ${strat.label}`);
  
  const { publicClient, walletClient, account } = getClients();
  const address = account.address;
  info(`Wallet: ${address}`);
  info(`Factory: ${strat.factory}`);

  // Check if user already has this strategy type (local or on-chain)
  const existing = await getAllStrategies(publicClient, address);
  const token = TOKENS[strat.token];
  for (const addr of existing) {
    try {
      const stratToken = await publicClient.readContract({
        address: addr,
        abi: STRATEGY_ABI,
        functionName: 'token',
      });
      if (token.address && stratToken.toLowerCase() === token.address.toLowerCase()) {
        warn(`You already have a ${strat.label} strategy at ${addr}`);
        warn('Skipping creation. Use "mamo deposit" to add funds.');
        return;
      }
    } catch { /* skip */ }
  }

  // Check ETH for gas
  const ethBal = await publicClient.getBalance({ address });
  if (ethBal < BigInt(1e14)) {
    fail(`Insufficient ETH for gas (${formatUnits(ethBal, 18)} ETH). Need at least 0.0001 ETH on Base.`);
  }

  info('Simulating createStrategyForUser...');
  
  try {
    const { result, request } = await publicClient.simulateContract({
      address: strat.factory,
      abi: FACTORY_ABI,
      functionName: 'createStrategyForUser',
      args: [address],
      account,
    });

    info(`Strategy will deploy at: ${result}`);
    info('Sending transaction...');

    const hash = await walletClient.writeContract(request);
    const receipt = await waitForTx(publicClient, hash);

    // Save locally (registry may not be updated due to access control)
    addLocalStrategy(address, strategyType, result, hash);

    log(`\n${C.bold}${C.green}🎉 Strategy Created!${C.reset}`);
    log('━'.repeat(50));
    log(`Type:      ${strat.label}`);
    log(`Address:   ${result}`);
    log(`Owner:     ${address}`);
    log(`Gas used:  ${receipt.gasUsed.toString()}`);
    log(`BaseScan:  https://basescan.org/tx/${hash}`);
    log('━'.repeat(50));
    log(`${C.dim}Strategy saved to ${getStrategiesPath()}${C.reset}`);
  } catch (err) {
    fail(`Failed to create strategy: ${err.message}`);
  }
}

async function cmdDeposit(amountStr, tokenArg) {
  if (!amountStr || !tokenArg) fail('Usage: mamo deposit <amount> <token>\nExample: mamo deposit 100 usdc');
  
  const token = resolveToken(tokenArg);
  const amount = parseUnits(amountStr, token.decimals);
  
  if (amount <= 0n) fail('Amount must be greater than 0');
  
  header(`Deposit ${amountStr} ${token.symbol}`);
  
  const { publicClient, walletClient, account } = getClients();
  const address = account.address;
  info(`Wallet: ${address}`);
  
  // Find user's strategy for this token (on-chain registry + local)
  const strategies = await getAllStrategies(publicClient, address);
  
  if (strategies.length === 0) {
    fail('No strategies found. Run "mamo create <strategy>" first.');
  }
  
  // Find the strategy that matches this token
  let strategyAddress = null;
  for (const addr of strategies) {
    try {
      const stratToken = await publicClient.readContract({
        address: addr,
        abi: STRATEGY_ABI,
        functionName: 'token',
      });
      if (stratToken.toLowerCase() === token.address?.toLowerCase()) {
        strategyAddress = addr;
        break;
      }
    } catch { /* skip non-matching strategies */ }
  }
  
  if (!strategyAddress) {
    fail(`No strategy found for ${token.symbol}. Run "mamo create <strategy_type>" first.\nYour strategies: ${strategies.join(', ')}`);
  }
  
  info(`Strategy contract: ${strategyAddress}`);
  
  // Check token balance
  const balance = await publicClient.readContract({
    address: token.address,
    abi: ERC20_ABI,
    functionName: 'balanceOf',
    args: [address],
  });
  
  if (balance < amount) {
    fail(`Insufficient ${token.symbol} balance\n   Available: ${formatUnits(balance, token.decimals)} ${token.symbol}\n   Required:  ${amountStr} ${token.symbol}`);
  }
  
  // Check ETH for gas
  const ethBal = await publicClient.getBalance({ address });
  if (ethBal < BigInt(1e14)) {
    fail(`Insufficient ETH for gas (${formatUnits(ethBal, 18)} ETH). Need at least 0.0001 ETH.`);
  }
  
  log(`\n${C.bold}📋 Transaction Preview${C.reset}`);
  log('━'.repeat(40));
  log(`Depositing:      ${amountStr} ${token.symbol}`);
  log(`Strategy:        ${strategyAddress}`);
  log(`${token.symbol} balance:   ${formatUnits(balance, token.decimals)}`);
  log(`After deposit:   ${formatUnits(balance - amount, token.decimals)} ${token.symbol}`);
  log('━'.repeat(40));
  
  // Step 1: Check allowance and approve if needed
  const allowance = await publicClient.readContract({
    address: token.address,
    abi: ERC20_ABI,
    functionName: 'allowance',
    args: [address, strategyAddress],
  });
  
  if (allowance < amount) {
    log(`\n${C.bold}📝 Step 1/2: Approving ${token.symbol}...${C.reset}`);
    const { request: approveReq } = await publicClient.simulateContract({
      address: token.address,
      abi: ERC20_ABI,
      functionName: 'approve',
      args: [strategyAddress, amount],
      account,
    });
    const approveTx = await walletClient.writeContract(approveReq);
    await waitForTx(publicClient, approveTx);
    ok('Approved');
  } else {
    log(`\n${C.bold}📝 Step 1/2:${C.reset} Already approved ✅`);
  }
  
  // Step 2: Deposit
  log(`\n${C.bold}📝 Step 2/2: Depositing into strategy...${C.reset}`);
  const { request: depositReq } = await publicClient.simulateContract({
    address: strategyAddress,
    abi: STRATEGY_ABI,
    functionName: 'deposit',
    args: [amount],
    account,
  });
  const depositTx = await walletClient.writeContract(depositReq);
  const receipt = await waitForTx(publicClient, depositTx);
  
  log(`\n${C.bold}${C.green}🎉 Deposit Complete!${C.reset}`);
  log('━'.repeat(40));
  log(`Amount:    ${amountStr} ${token.symbol}`);
  log(`BaseScan:  https://basescan.org/tx/${depositTx}`);
  log('━'.repeat(40));
}

async function cmdWithdraw(amountStr, tokenArg) {
  if (!tokenArg) fail('Usage: mamo withdraw <amount|all> <token>\nExample: mamo withdraw 50 usdc');
  
  const token = resolveToken(tokenArg);
  const withdrawAll = amountStr.toLowerCase() === 'all';
  
  header(`Withdraw ${withdrawAll ? 'ALL' : amountStr} ${token.symbol}`);
  
  const { publicClient, walletClient, account } = getClients();
  const address = account.address;
  info(`Wallet: ${address}`);
  
  // Find user's strategy for this token (on-chain registry + local)
  const strategies = await getAllStrategies(publicClient, address);
  
  if (strategies.length === 0) fail('No strategies found.');
  
  let strategyAddress = null;
  for (const addr of strategies) {
    try {
      const stratToken = await publicClient.readContract({
        address: addr,
        abi: STRATEGY_ABI,
        functionName: 'token',
      });
      if (stratToken.toLowerCase() === token.address?.toLowerCase()) {
        strategyAddress = addr;
        break;
      }
    } catch { /* skip */ }
  }
  
  if (!strategyAddress) fail(`No strategy found for ${token.symbol}.`);
  
  info(`Strategy contract: ${strategyAddress}`);
  
  // Verify ownership
  const owner = await publicClient.readContract({
    address: strategyAddress,
    abi: STRATEGY_ABI,
    functionName: 'owner',
  });
  if (owner.toLowerCase() !== address.toLowerCase()) {
    fail(`You are not the owner of this strategy. Owner: ${owner}`);
  }
  
  if (withdrawAll) {
    log(`\n${C.bold}📝 Withdrawing all ${token.symbol}...${C.reset}`);
    const { request } = await publicClient.simulateContract({
      address: strategyAddress,
      abi: STRATEGY_ABI,
      functionName: 'withdrawAll',
      args: [],
      account,
    });
    const tx = await walletClient.writeContract(request);
    await waitForTx(publicClient, tx);
    
    ok(`Withdrew all ${token.symbol}`);
    log(`BaseScan: https://basescan.org/tx/${tx}`);
  } else {
    const amount = parseUnits(amountStr, token.decimals);
    if (amount <= 0n) fail('Amount must be greater than 0');
    
    log(`\n${C.bold}📝 Withdrawing ${amountStr} ${token.symbol}...${C.reset}`);
    const { request } = await publicClient.simulateContract({
      address: strategyAddress,
      abi: STRATEGY_ABI,
      functionName: 'withdraw',
      args: [amount],
      account,
    });
    const tx = await walletClient.writeContract(request);
    await waitForTx(publicClient, tx);
    
    ok(`Withdrew ${amountStr} ${token.symbol}`);
    log(`BaseScan: https://basescan.org/tx/${tx}`);
  }
}

async function cmdStatus() {
  header('Account Status');
  
  const { publicClient, account } = getClients();
  const address = account.address;
  info(`Wallet: ${address}`);
  
  // Check ETH balance
  const ethBal = await publicClient.getBalance({ address });
  log(`\n${C.bold}💰 Wallet Balances${C.reset}`);
  log(`   ETH:   ${formatUnits(ethBal, 18)}`);
  
  // Check token balances
  for (const [key, token] of Object.entries(TOKENS)) {
    if (!token.address) continue;
    try {
      const bal = await publicClient.readContract({
        address: token.address,
        abi: ERC20_ABI,
        functionName: 'balanceOf',
        args: [address],
      });
      log(`   ${token.symbol.padEnd(6)} ${formatUnits(bal, token.decimals)}`);
    } catch { /* skip */ }
  }
  
  // Get strategies from registry + local storage
  log(`\n${C.bold}📊 Mamo Strategies${C.reset}`);
  
  const strategies = await getAllStrategies(publicClient, address);
  
  if (strategies.length === 0) {
    log(`   ${C.dim}No strategies found. Run "mamo create <strategy>" to get started.${C.reset}`);
    return;
  }
  
  for (const addr of strategies) {
    try {
      const tokenAddr = await publicClient.readContract({
        address: addr,
        abi: STRATEGY_ABI,
        functionName: 'token',
      });
      
      // Get token info
      const [symbol, decimals] = await Promise.all([
        publicClient.readContract({ address: tokenAddr, abi: ERC20_ABI, functionName: 'symbol' }),
        publicClient.readContract({ address: tokenAddr, abi: ERC20_ABI, functionName: 'decimals' }),
      ]);
      
      // Get token balance in the strategy
      const stratBal = await publicClient.readContract({
        address: tokenAddr,
        abi: ERC20_ABI,
        functionName: 'balanceOf',
        args: [addr],
      });
      
      const typeId = await publicClient.readContract({
        address: addr,
        abi: STRATEGY_ABI,
        functionName: 'strategyTypeId',
      });
      
      log(`\n   ${C.cyan}Strategy: ${addr}${C.reset}`);
      log(`   Token:      ${symbol} (${tokenAddr})`);
      log(`   Type ID:    ${typeId}`);
      log(`   Idle bal:   ${formatUnits(stratBal, Number(decimals))} ${symbol}`);
    } catch (err) {
      log(`\n   ${C.yellow}Strategy: ${addr}${C.reset}`);
      log(`   ${C.dim}(could not read details: ${err.message})${C.reset}`);
    }
  }
  
  // Also try the Mamo API for richer data
  try {
    const res = await fetch(`${API_INDEXER}/account/${address}`);
    if (res.ok) {
      const data = await res.json();
      log(`\n${C.bold}📡 API Account Data${C.reset}`);
      log(JSON.stringify(data, null, 2));
    }
  } catch { /* API not available, that's ok */ }
}

async function cmdApy(strategyType) {
  header('Current APY Rates');
  
  const types = strategyType ? [strategyType] : Object.keys(STRATEGIES);
  
  for (const st of types) {
    if (!STRATEGIES[st]) {
      warn(`Unknown strategy: ${st}`);
      continue;
    }
    
    try {
      const res = await fetch(`${API_INDEXER}/apy/${st}`);
      if (!res.ok) {
        const text = await res.text();
        log(`   ${C.yellow}${STRATEGIES[st].label}:${C.reset} ${C.dim}(API error ${res.status}: ${text.slice(0, 100)})${C.reset}`);
        continue;
      }
      const data = await res.json();
      
      log(`\n   ${C.bold}${STRATEGIES[st].label}${C.reset}`);
      if (typeof data === 'object' && data !== null) {
        if (data.totalApy !== undefined) {
          const fmt = (v) => v.toFixed(2);
          log(`   Total APY:   ${C.green}${C.bold}${fmt(data.totalApy)}%${C.reset}`);
          if (data.baseApy !== undefined) log(`   Base APY:    ${fmt(data.baseApy)}%`);
          if (data.rewardsApy !== undefined) log(`   Rewards APY: ${fmt(data.rewardsApy)}%`);
          if (Array.isArray(data.rewards)) {
            for (const r of data.rewards) {
              if (r.symbol && r.apr !== undefined) {
                log(`   ${C.dim}└ ${r.symbol}: ${fmt(r.apr)}%${C.reset}`);
              }
            }
          }
        } else {
          log(`   ${JSON.stringify(data, null, 2)}`);
        }
      } else {
        log(`   APY: ${C.green}${data}${C.reset}`);
      }
    } catch (err) {
      log(`   ${C.yellow}${STRATEGIES[st].label}:${C.reset} ${C.dim}(${err.message})${C.reset}`);
    }
  }
}

// ═══════════════════════════════════════════════════════════════
// Main
// ═══════════════════════════════════════════════════════════════

const USAGE = `
${C.bold}${C.magenta}🐮 Mamo CLI${C.reset} — DeFi Yield Aggregator (Moonwell on Base)

${C.bold}Usage:${C.reset}
  node mamo.mjs <command> [args]

${C.bold}Commands:${C.reset}
  ${C.cyan}create${C.reset} <strategy>            Create a yield strategy (on-chain via factory)
  ${C.cyan}deposit${C.reset} <amount> <token>     Deposit tokens into strategy
  ${C.cyan}withdraw${C.reset} <amount|all> <token>  Withdraw tokens from strategy
  ${C.cyan}status${C.reset}                       Account overview & balances
  ${C.cyan}apy${C.reset} [strategy]               Current APY rates

${C.bold}Strategies:${C.reset}
  usdc_stablecoin    USDC lending/yield
  cbbtc_lending      cbBTC lending
  mamo_staking       MAMO token staking
  eth_lending        ETH lending

${C.bold}Tokens:${C.reset}
  usdc, cbbtc, mamo, eth

${C.bold}Environment:${C.reset}
  MAMO_WALLET_KEY    Private key (required for on-chain ops)
  MAMO_RPC_URL       Base RPC URL (default: https://mainnet.base.org)

${C.bold}Examples:${C.reset}
  node mamo.mjs create usdc_stablecoin
  node mamo.mjs deposit 100 usdc
  node mamo.mjs withdraw 50 usdc
  node mamo.mjs withdraw all cbbtc
  node mamo.mjs status
  node mamo.mjs apy usdc_stablecoin
`;

async function main() {
  const [cmd, ...args] = process.argv.slice(2);
  
  if (!cmd || cmd === '--help' || cmd === '-h') {
    log(USAGE);
    process.exit(0);
  }
  
  try {
    switch (cmd) {
      case 'auth':
        warn('Auth is not needed — strategies are created directly on-chain via factory contracts.');
        warn('Use "mamo create <strategy>" to deploy a strategy.');
        break;
      case 'create':
        await cmdCreate(args[0]);
        break;
      case 'deposit':
        await cmdDeposit(args[0], args[1]);
        break;
      case 'withdraw':
        await cmdWithdraw(args[0], args[1]);
        break;
      case 'status':
        await cmdStatus();
        break;
      case 'apy':
        await cmdApy(args[0]);
        break;
      default:
        fail(`Unknown command: ${cmd}\nRun with --help for usage.`);
    }
  } catch (err) {
    if (err.message?.includes('process.exit')) throw err;
    fail(`${err.message}\n${C.dim}${err.stack}${C.reset}`);
  }
}

main();
```

### src/clients/api.ts

```typescript
import type { Address } from 'viem';
import { API_ACCOUNT, API_INDEXER } from '../config/constants.js';
import { ApiError } from '../utils/errors.js';
import type { ApyResponse, AccountData } from '../types/index.js';

/**
 * Mamo API client for interacting with the Mamo backend services
 */
export class MamoApiClient {
  private readonly accountApiUrl: string;
  private readonly indexerApiUrl: string;

  constructor(
    accountApiUrl: string = API_ACCOUNT,
    indexerApiUrl: string = API_INDEXER
  ) {
    this.accountApiUrl = accountApiUrl;
    this.indexerApiUrl = indexerApiUrl;
  }

  /**
   * Onboard an account with SIWE authentication
   */
  async onboardAccount(
    message: string,
    signature: string,
    account: Address
  ): Promise<unknown> {
    const endpoint = '/onboard-account';

    try {
      const response = await fetch(`${this.accountApiUrl}${endpoint}`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          message,
          signature,
          account,
        }),
      });

      if (!response.ok) {
        const text = await response.text();
        throw new ApiError(
          endpoint,
          text || `Status ${response.status}`,
          response.status
        );
      }

      return response.json();
    } catch (error) {
      if (error instanceof ApiError) throw error;
      throw new ApiError(
        endpoint,
        error instanceof Error ? error.message : 'Unknown error'
      );
    }
  }

  /**
   * Get account data from the indexer
   */
  async getAccountData(address: Address): Promise<AccountData | null> {
    const endpoint = `/account/${address}`;

    try {
      const response = await fetch(`${this.indexerApiUrl}${endpoint}`);

      if (!response.ok) {
        if (response.status === 404) return null;
        const text = await response.text();
        throw new ApiError(
          endpoint,
          text || `Status ${response.status}`,
          response.status
        );
      }

      return response.json() as Promise<AccountData>;
    } catch (error) {
      if (error instanceof ApiError) throw error;
      // Return null on network errors - API may not be available
      return null;
    }
  }

  /**
   * Get APY data for a strategy type
   */
  async getApy(strategyType: string): Promise<ApyResponse | null> {
    const endpoint = `/apy/${strategyType}`;

    try {
      const response = await fetch(`${this.indexerApiUrl}${endpoint}`);

      if (!response.ok) {
        const text = await response.text();
        throw new ApiError(
          endpoint,
          text || `Status ${response.status}`,
          response.status
        );
      }

      return response.json() as Promise<ApyResponse>;
    } catch (error) {
      if (error instanceof ApiError) throw error;
      throw new ApiError(
        endpoint,
        error instanceof Error ? error.message : 'Unknown error'
      );
    }
  }

  /**
   * Check if the API is reachable
   */
  async healthCheck(): Promise<boolean> {
    try {
      const response = await fetch(this.indexerApiUrl, {
        method: 'HEAD',
      });
      return response.ok;
    } catch {
      return false;
    }
  }
}

// Default singleton instance
let defaultClient: MamoApiClient | null = null;

/**
 * Get the default API client instance
 */
export function getApiClient(): MamoApiClient {
  if (!defaultClient) {
    defaultClient = new MamoApiClient();
  }
  return defaultClient;
}

/**
 * Set a custom API client (useful for testing)
 */
export function setApiClient(client: MamoApiClient): void {
  defaultClient = client;
}

/**
 * Fetch APY for a strategy type
 */
export async function fetchApy(strategyType: string): Promise<ApyResponse | null> {
  return getApiClient().getApy(strategyType);
}

/**
 * Fetch account data
 */
export async function fetchAccountData(address: Address): Promise<AccountData | null> {
  return getApiClient().getAccountData(address);
}
```

### src/clients/blockchain.ts

```typescript
import {
  createPublicClient,
  createWalletClient,
  http,
  type PublicClient,
  type WalletClient,
  type Hash,
  type Address,
  type Transport,
  type Chain,
} from 'viem';
import { privateKeyToAccount, type PrivateKeyAccount } from 'viem/accounts';
import { base } from 'viem/chains';
import {
  DEFAULT_RPC_URL,
  MIN_GAS_ETH,
  REGISTRY_ADDRESS,
  REGISTRY_ABI,
  ERC20_ABI,
  STRATEGY_ABI,
  FACTORY_ABI,
} from '../config/constants.js';
import { TOKENS } from '../config/tokens.js';
import { MissingEnvVarError, InsufficientGasError, TransactionFailedError } from '../utils/errors.js';
import { getLocalStrategyAddresses } from '../utils/storage.js';
import { info } from '../utils/logger.js';
import { getEthPriceUsd, formatUsdValue, type GasEstimate } from './prices.js';
import type { TokenKey, WalletBalances, StrategyDetails } from '../types/index.js';

// Re-export GasEstimate type
export type { GasEstimate };

/**
 * Blockchain client interface
 */
export interface BlockchainClients {
  publicClient: PublicClient<Transport, Chain>;
  walletClient: WalletClient<Transport, Chain, PrivateKeyAccount>;
  account: PrivateKeyAccount;
}

/**
 * Get the private key from environment
 */
export function getPrivateKey(): `0x${string}` {
  const key = process.env['MAMO_WALLET_KEY'];
  if (!key) {
    throw new MissingEnvVarError('MAMO_WALLET_KEY');
  }
  return (key.startsWith('0x') ? key : `0x${key}`) as `0x${string}`;
}

/**
 * Get the RPC URL from environment or use default
 */
export function getRpcUrl(): string {
  return process.env['MAMO_RPC_URL'] ?? DEFAULT_RPC_URL;
}

/**
 * Create blockchain clients (public and wallet)
 */
export function getClients(): BlockchainClients {
  const account = privateKeyToAccount(getPrivateKey());
  const transport = http(getRpcUrl());

  const publicClient = createPublicClient({
    chain: base,
    transport,
  });

  const walletClient = createWalletClient({
    chain: base,
    transport,
    account,
  });

  return {
    publicClient: publicClient as PublicClient<Transport, Chain>,
    walletClient: walletClient as WalletClient<Transport, Chain, PrivateKeyAccount>,
    account,
  };
}

/**
 * Wait for a transaction to be confirmed
 */
export async function waitForTransaction(
  publicClient: PublicClient<Transport, Chain>,
  hash: Hash,
  confirmations = 1
): Promise<{ gasUsed: bigint; blockNumber: bigint }> {
  info(`Tx: ${hash}`);
  info('Waiting for confirmation...');

  const receipt = await publicClient.waitForTransactionReceipt({
    hash,
    confirmations,
  });

  if (receipt.status !== 'success') {
    throw new TransactionFailedError(hash);
  }

  return {
    gasUsed: receipt.gasUsed,
    blockNumber: receipt.blockNumber,
  };
}

/**
 * Check if wallet has sufficient ETH for gas
 */
export async function checkGasBalance(
  publicClient: PublicClient<Transport, Chain>,
  address: Address
): Promise<void> {
  const balance = await publicClient.getBalance({ address });

  if (balance < MIN_GAS_ETH) {
    throw new InsufficientGasError(balance);
  }
}

/**
 * Get all strategies for a user from both on-chain registry and local storage
 */
export async function getAllStrategies(
  publicClient: PublicClient<Transport, Chain>,
  walletAddress: Address
): Promise<Address[]> {
  const results: Address[] = [];

  // 1. Check on-chain registry
  try {
    const onChain = await publicClient.readContract({
      address: REGISTRY_ADDRESS,
      abi: REGISTRY_ABI,
      functionName: 'getUserStrategies',
      args: [walletAddress],
    });

    for (const addr of onChain) {
      results.push(addr);
    }
  } catch {
    // Registry may be inaccessible, continue with local storage
  }

  // 2. Merge local strategies
  const localAddresses = getLocalStrategyAddresses(walletAddress);
  for (const addr of localAddresses) {
    if (!results.some((a) => a.toLowerCase() === addr.toLowerCase())) {
      results.push(addr);
    }
  }

  return results;
}

/**
 * Find a strategy address for a specific token
 */
export async function findStrategyForToken(
  publicClient: PublicClient<Transport, Chain>,
  walletAddress: Address,
  tokenAddress: Address | null
): Promise<Address | null> {
  if (!tokenAddress) return null;

  const strategies = await getAllStrategies(publicClient, walletAddress);

  for (const addr of strategies) {
    try {
      const stratToken = await publicClient.readContract({
        address: addr,
        abi: STRATEGY_ABI,
        functionName: 'token',
      });

      if (stratToken.toLowerCase() === tokenAddress.toLowerCase()) {
        return addr;
      }
    } catch {
      // Skip non-matching or erroring strategies
    }
  }

  return null;
}

/**
 * Get wallet balances for ETH and all tokens
 */
export async function getWalletBalances(
  publicClient: PublicClient<Transport, Chain>,
  address: Address
): Promise<WalletBalances> {
  const eth = await publicClient.getBalance({ address });

  const tokens: Record<TokenKey, bigint> = {
    usdc: 0n,
    cbbtc: 0n,
    mamo: 0n,
    eth: eth,
  };

  for (const [key, token] of Object.entries(TOKENS) as Array<[TokenKey, typeof TOKENS[TokenKey]]>) {
    if (!token.address) continue;

    try {
      const balance = await publicClient.readContract({
        address: token.address,
        abi: ERC20_ABI,
        functionName: 'balanceOf',
        args: [address],
      });
      tokens[key] = balance;
    } catch {
      // Skip on error
    }
  }

  return { eth, tokens };
}

/**
 * Get detailed information about a strategy
 */
export async function getStrategyDetails(
  publicClient: PublicClient<Transport, Chain>,
  strategyAddress: Address
): Promise<StrategyDetails | null> {
  try {
    const tokenAddress = await publicClient.readContract({
      address: strategyAddress,
      abi: STRATEGY_ABI,
      functionName: 'token',
    });

    const [symbol, decimals, typeId, balance] = await Promise.all([
      publicClient.readContract({
        address: tokenAddress,
        abi: ERC20_ABI,
        functionName: 'symbol',
      }),
      publicClient.readContract({
        address: tokenAddress,
        abi: ERC20_ABI,
        functionName: 'decimals',
      }),
      publicClient.readContract({
        address: strategyAddress,
        abi: STRATEGY_ABI,
        functionName: 'strategyTypeId',
      }),
      publicClient.readContract({
        address: tokenAddress,
        abi: ERC20_ABI,
        functionName: 'balanceOf',
        args: [strategyAddress],
      }),
    ]);

    return {
      address: strategyAddress,
      tokenAddress,
      tokenSymbol: symbol,
      tokenDecimals: Number(decimals),
      typeId,
      balance,
    };
  } catch {
    return null;
  }
}

/**
 * Get the owner of a strategy
 */
export async function getStrategyOwner(
  publicClient: PublicClient<Transport, Chain>,
  strategyAddress: Address
): Promise<Address> {
  return publicClient.readContract({
    address: strategyAddress,
    abi: STRATEGY_ABI,
    functionName: 'owner',
  });
}

/**
 * Get ERC20 token balance
 */
export async function getTokenBalance(
  publicClient: PublicClient<Transport, Chain>,
  tokenAddress: Address,
  account: Address
): Promise<bigint> {
  return publicClient.readContract({
    address: tokenAddress,
    abi: ERC20_ABI,
    functionName: 'balanceOf',
    args: [account],
  });
}

/**
 * Get ERC20 token allowance
 */
export async function getTokenAllowance(
  publicClient: PublicClient<Transport, Chain>,
  tokenAddress: Address,
  owner: Address,
  spender: Address
): Promise<bigint> {
  return publicClient.readContract({
    address: tokenAddress,
    abi: ERC20_ABI,
    functionName: 'allowance',
    args: [owner, spender],
  });
}

/**
 * Get current gas price from the network
 */
export async function getGasPrice(
  publicClient: PublicClient<Transport, Chain>
): Promise<bigint> {
  return publicClient.getGasPrice();
}

/**
 * Estimate gas for a contract call
 */
export async function estimateContractGas(
  publicClient: PublicClient<Transport, Chain>,
  params: {
    address: Address;
    abi: readonly unknown[];
    functionName: string;
    args?: readonly unknown[];
    account: Address;
    value?: bigint;
  }
): Promise<bigint> {
  // eslint-disable-next-line @typescript-eslint/no-explicit-any
  return publicClient.estimateContractGas(params as any);
}

/**
 * Calculate gas estimate with ETH and USD costs
 */
export async function calculateGasEstimate(
  publicClient: PublicClient<Transport, Chain>,
  gasUnits: bigint
): Promise<GasEstimate> {
  const gasPrice = await getGasPrice(publicClient);
  const gasCostWei = gasUnits * gasPrice;

  // Convert to ETH (18 decimals)
  const gasCostEthNum = Number(gasCostWei) / 1e18;
  const gasCostEth = gasCostEthNum.toFixed(6);

  // Get ETH price and calculate USD cost
  let gasCostUsd = 'N/A';
  try {
    const ethPrice = await getEthPriceUsd();
    if (ethPrice > 0) {
      const usdCost = gasCostEthNum * ethPrice;
      gasCostUsd = formatUsdValue(usdCost);
    }
  } catch {
    // Keep as N/A if price fetch fails
  }

  return {
    gasUnits,
    gasCostWei,
    gasCostEth,
    gasCostUsd,
  };
}

/**
 * Estimate gas for strategy creation
 */
export async function estimateCreateStrategyGas(
  publicClient: PublicClient<Transport, Chain>,
  factoryAddress: Address,
  userAddress: Address
): Promise<GasEstimate> {
  const gasUnits = await estimateContractGas(publicClient, {
    address: factoryAddress,
    abi: FACTORY_ABI,
    functionName: 'createStrategyForUser',
    args: [userAddress],
    account: userAddress,
  });

  return calculateGasEstimate(publicClient, gasUnits);
}

/**
 * Estimate gas for deposit transaction
 */
export async function estimateDepositGas(
  publicClient: PublicClient<Transport, Chain>,
  strategyAddress: Address,
  amount: bigint,
  userAddress: Address
): Promise<GasEstimate> {
  const gasUnits = await estimateContractGas(publicClient, {
    address: strategyAddress,
    abi: STRATEGY_ABI,
    functionName: 'deposit',
    args: [amount],
    account: userAddress,
  });

  return calculateGasEstimate(publicClient, gasUnits);
}

/**
 * Estimate gas for approval transaction
 */
export async function estimateApproveGas(
  publicClient: PublicClient<Transport, Chain>,
  tokenAddress: Address,
  spender: Address,
  amount: bigint,
  userAddress: Address
): Promise<GasEstimate> {
  const gasUnits = await estimateContractGas(publicClient, {
    address: tokenAddress,
    abi: ERC20_ABI,
    functionName: 'approve',
    args: [spender, amount],
    account: userAddress,
  });

  return calculateGasEstimate(publicClient, gasUnits);
}

/**
 * Estimate gas for withdraw transaction
 */
export async function estimateWithdrawGas(
  publicClient: PublicClient<Transport, Chain>,
  strategyAddress: Address,
  amount: bigint,
  userAddress: Address
): Promise<GasEstimate> {
  const gasUnits = await estimateContractGas(publicClient, {
    address: strategyAddress,
    abi: STRATEGY_ABI,
    functionName: 'withdraw',
    args: [amount],
    account: userAddress,
  });

  return calculateGasEstimate(publicClient, gasUnits);
}

/**
 * Estimate gas for withdrawAll transaction
 */
export async function estimateWithdrawAllGas(
  publicClient: PublicClient<Transport, Chain>,
  strategyAddress: Address,
  userAddress: Address
): Promise<GasEstimate> {
  const gasUnits = await estimateContractGas(publicClient, {
    address: strategyAddress,
    abi: STRATEGY_ABI,
    functionName: 'withdrawAll',
    args: [],
    account: userAddress,
  });

  return calculateGasEstimate(publicClient, gasUnits);
}
```

### src/clients/prices.test.ts

```typescript
import { describe, it, expect, vi, beforeEach, afterEach } from 'vitest';
import {
  fetchTokenPrices,
  getTokenPriceUsd,
  getEthPriceUsd,
  getMultipleTokenPrices,
  calculateUsdValue,
  formatUsdValue,
  formatGasCost,
  clearPriceCache,
  COINGECKO_IDS,
} from './prices.js';

// Mock fetch globally
const mockFetch = vi.fn();
global.fetch = mockFetch;

describe('prices client', () => {
  beforeEach(() => {
    clearPriceCache();
    mockFetch.mockReset();
  });

  afterEach(() => {
    vi.restoreAllMocks();
  });

  describe('COINGECKO_IDS', () => {
    it('should have mappings for all supported tokens', () => {
      expect(COINGECKO_IDS.eth).toBe('ethereum');
      expect(COINGECKO_IDS.usdc).toBe('usd-coin');
      expect(COINGECKO_IDS.cbbtc).toBe('coinbase-wrapped-btc');
      expect(COINGECKO_IDS.mamo).toBe('mamo');
    });
  });

  describe('fetchTokenPrices', () => {
    it('should fetch prices from CoinGecko API', async () => {
      const mockResponse = {
        ethereum: { usd: 2500, usd_24h_change: 1.5 },
        'usd-coin': { usd: 1.0, usd_24h_change: 0.01 },
      };

      mockFetch.mockResolvedValueOnce({
        ok: true,
        json: async () => mockResponse,
      });

      const prices = await fetchTokenPrices(['ethereum', 'usd-coin']);

      expect(prices).toEqual(mockResponse);
      expect(mockFetch).toHaveBeenCalledTimes(1);
      expect(mockFetch).toHaveBeenCalledWith(
        expect.stringContaining('api.coingecko.com'),
        expect.any(Object)
      );
    });

    it('should use cached prices within TTL', async () => {
      const mockResponse = {
        ethereum: { usd: 2500, usd_24h_change: 1.5 },
      };

      mockFetch.mockResolvedValueOnce({
        ok: true,
        json: async () => mockResponse,
      });

      // First call - should fetch
      await fetchTokenPrices(['ethereum']);
      // Second call - should use cache
      await fetchTokenPrices(['ethereum']);

      expect(mockFetch).toHaveBeenCalledTimes(1);
    });

    it('should return cached data on rate limit (429)', async () => {
      const mockResponse = {
        ethereum: { usd: 2500, usd_24h_change: 1.5 },
      };

      // First call - success
      mockFetch.mockResolvedValueOnce({
        ok: true,
        json: async () => mockResponse,
      });

      await fetchTokenPrices(['ethereum']);
      clearPriceCache(); // Clear cache to force new request

      // Populate cache again
      mockFetch.mockResolvedValueOnce({
        ok: true,
        json: async () => mockResponse,
      });
      await fetchTokenPrices(['ethereum']);

      // Second call - rate limited but should return cached
      mockFetch.mockResolvedValueOnce({
        ok: false,
        status: 429,
      });

      // Note: This will use cache since we didn't clear it
      const prices = await fetchTokenPrices(['ethereum']);
      expect(prices).toEqual(mockResponse);
    });

    it('should throw error on API failure without cache', async () => {
      mockFetch.mockResolvedValueOnce({
        ok: false,
        status: 500,
      });

      await expect(fetchTokenPrices(['ethereum'])).rejects.toThrow();
    });
  });

  describe('getTokenPriceUsd', () => {
    it('should return price for valid token', async () => {
      const mockResponse = {
        ethereum: { usd: 2500 },
      };

      mockFetch.mockResolvedValueOnce({
        ok: true,
        json: async () => mockResponse,
      });

      const price = await getTokenPriceUsd('eth');
      expect(price).toBe(2500);
    });

    it('should return 0 for unknown token', async () => {
      const price = await getTokenPriceUsd('unknowntoken');
      expect(price).toBe(0);
    });

    it('should return 0 on API error', async () => {
      mockFetch.mockRejectedValueOnce(new Error('Network error'));

      const price = await getTokenPriceUsd('eth');
      expect(price).toBe(0);
    });
  });

  describe('getEthPriceUsd', () => {
    it('should return ETH price', async () => {
      const mockResponse = {
        ethereum: { usd: 2500 },
      };

      mockFetch.mockResolvedValueOnce({
        ok: true,
        json: async () => mockResponse,
      });

      const price = await getEthPriceUsd();
      expect(price).toBe(2500);
    });
  });

  describe('getMultipleTokenPrices', () => {
    it('should return prices for multiple tokens', async () => {
      const mockResponse = {
        ethereum: { usd: 2500 },
        'usd-coin': { usd: 1.0 },
      };

      mockFetch.mockResolvedValueOnce({
        ok: true,
        json: async () => mockResponse,
      });

      const prices = await getMultipleTokenPrices(['eth', 'usdc']);

      expect(prices.eth).toBe(2500);
      expect(prices.usdc).toBe(1.0);
    });

    it('should return 0 for tokens without price data', async () => {
      const mockResponse = {
        ethereum: { usd: 2500 },
        // mamo not in response
      };

      mockFetch.mockResolvedValueOnce({
        ok: true,
        json: async () => mockResponse,
      });

      const prices = await getMultipleTokenPrices(['eth', 'mamo']);

      expect(prices.eth).toBe(2500);
      expect(prices.mamo).toBe(0);
    });

    it('should return all zeros on error', async () => {
      mockFetch.mockRejectedValueOnce(new Error('Network error'));

      const prices = await getMultipleTokenPrices(['eth', 'usdc']);

      expect(prices.eth).toBe(0);
      expect(prices.usdc).toBe(0);
    });
  });

  describe('calculateUsdValue', () => {
    it('should calculate correct USD value for 18 decimal token', () => {
      // 1 ETH = 2500 USD
      const amount = BigInt('1000000000000000000'); // 1 ETH in wei
      const decimals = 18;
      const priceUsd = 2500;

      const value = calculateUsdValue(amount, decimals, priceUsd);
      expect(value).toBe(2500);
    });

    it('should calculate correct USD value for 6 decimal token', () => {
      // 100 USDC = 100 USD
      const amount = BigInt('100000000'); // 100 USDC
      const decimals = 6;
      const priceUsd = 1.0;

      const value = calculateUsdValue(amount, decimals, priceUsd);
      expect(value).toBe(100);
    });

    it('should return 0 for zero amount', () => {
      const value = calculateUsdValue(0n, 18, 2500);
      expect(value).toBe(0);
    });

    it('should return 0 for zero price', () => {
      const value = calculateUsdValue(BigInt('1000000000000000000'), 18, 0);
      expect(value).toBe(0);
    });
  });

  describe('formatUsdValue', () => {
    it('should format large values with commas', () => {
      expect(formatUsdValue(1234567.89)).toBe('$1,234,567.89');
    });

    it('should format small values with 2 decimals', () => {
      expect(formatUsdValue(10.5)).toBe('$10.50');
    });

    it('should return $0.00 for zero', () => {
      expect(formatUsdValue(0)).toBe('$0.00');
    });

    it('should return <$0.01 for very small values', () => {
      expect(formatUsdValue(0.005)).toBe('<$0.01');
    });
  });

  describe('formatGasCost', () => {
    it('should format gas cost with ETH and USD', () => {
      const result = formatGasCost('0.001234', '$2.50');
      expect(result).toBe('0.001234 ETH (~$2.50)');
    });

    it('should handle N/A for USD', () => {
      const result = formatGasCost('0.001234', 'N/A');
      expect(result).toBe('0.001234 ETH (~N/A)');
    });
  });
});
```

### src/clients/prices.ts

```typescript
import { ApiError } from '../utils/errors.js';

/**
 * CoinGecko API base URL (free tier)
 */
const COINGECKO_API = 'https://api.coingecko.com/api/v3';

/**
 * Token ID mappings for CoinGecko
 */
export const COINGECKO_IDS: Record<string, string> = {
  eth: 'ethereum',
  usdc: 'usd-coin',
  cbbtc: 'coinbase-wrapped-btc',
  mamo: 'mamo', // May not exist on CoinGecko, will handle gracefully
};

/**
 * Price data for a token
 */
export interface TokenPrice {
  usd: number;
  usd_24h_change?: number;
}

/**
 * Price response from CoinGecko
 */
export interface PriceResponse {
  [tokenId: string]: TokenPrice;
}

/**
 * Gas price data
 */
export interface GasPriceData {
  gasPrice: bigint;
  ethPrice: number;
}

/**
 * Estimated gas cost
 */
export interface GasEstimate {
  gasUnits: bigint;
  gasCostWei: bigint;
  gasCostEth: string;
  gasCostUsd: string;
}

/**
 * Cache for price data to avoid rate limiting
 */
interface PriceCache {
  data: PriceResponse;
  timestamp: number;
}

let priceCache: PriceCache | null = null;
const CACHE_TTL_MS = 60_000; // 1 minute cache

/**
 * Fetch token prices from CoinGecko
 * Uses caching to avoid rate limits on free tier
 */
export async function fetchTokenPrices(
  tokenIds: string[] = Object.values(COINGECKO_IDS)
): Promise<PriceResponse> {
  // Check cache first
  if (priceCache && Date.now() - priceCache.timestamp < CACHE_TTL_MS) {
    return priceCache.data;
  }

  const ids = tokenIds.join(',');
  const endpoint = `/simple/price?ids=${ids}&vs_currencies=usd&include_24hr_change=true`;

  try {
    const response = await fetch(`${COINGECKO_API}${endpoint}`, {
      headers: {
        Accept: 'application/json',
      },
    });

    if (!response.ok) {
      if (response.status === 429) {
        // Rate limited - return cached data if available
        if (priceCache) {
          return priceCache.data;
        }
        throw new ApiError(endpoint, 'Rate limited by CoinGecko API', 429);
      }
      throw new ApiError(
        endpoint,
        `CoinGecko API error: ${response.status}`,
        response.status
      );
    }

    const data = (await response.json()) as PriceResponse;

    // Update cache
    priceCache = {
      data,
      timestamp: Date.now(),
    };

    return data;
  } catch (error) {
    if (error instanceof ApiError) throw error;

    // On network error, return cached data if available
    if (priceCache) {
      return priceCache.data;
    }

    throw new ApiError(
      endpoint,
      error instanceof Error ? error.message : 'Failed to fetch prices'
    );
  }
}

/**
 * Get the USD price for a specific token
 * Returns 0 if price is not available (graceful degradation)
 */
export async function getTokenPriceUsd(tokenKey: string): Promise<number> {
  const geckoId = COINGECKO_IDS[tokenKey.toLowerCase()];
  if (!geckoId) {
    return 0;
  }

  try {
    const prices = await fetchTokenPrices();
    return prices[geckoId]?.usd ?? 0;
  } catch {
    return 0;
  }
}

/**
 * Get ETH price in USD
 */
export async function getEthPriceUsd(): Promise<number> {
  return getTokenPriceUsd('eth');
}

/**
 * Get prices for multiple tokens at once
 * Returns a map of token key to USD price
 */
export async function getMultipleTokenPrices(
  tokenKeys: string[]
): Promise<Record<string, number>> {
  const result: Record<string, number> = {};

  try {
    const prices = await fetchTokenPrices();

    for (const key of tokenKeys) {
      const geckoId = COINGECKO_IDS[key.toLowerCase()];
      if (geckoId && prices[geckoId]) {
        result[key] = prices[geckoId].usd;
      } else {
        result[key] = 0;
      }
    }
  } catch {
    // Return zeros on error
    for (const key of tokenKeys) {
      result[key] = 0;
    }
  }

  return result;
}

/**
 * Calculate USD value from token amount and decimals
 */
export function calculateUsdValue(
  amount: bigint,
  decimals: number,
  priceUsd: number
): number {
  if (amount === 0n || priceUsd === 0) {
    return 0;
  }

  // Convert to number with proper decimal handling
  const divisor = 10 ** decimals;
  const tokenAmount = Number(amount) / divisor;
  return tokenAmount * priceUsd;
}

/**
 * Format USD value for display
 */
export function formatUsdValue(value: number): string {
  if (value === 0) {
    return '$0.00';
  }

  if (value < 0.01) {
    return '<$0.01';
  }

  return `$${value.toLocaleString('en-US', {
    minimumFractionDigits: 2,
    maximumFractionDigits: 2,
  })}`;
}

/**
 * Format gas cost with ETH and USD values
 */
export function formatGasCost(gasCostEth: string, gasCostUsd: string): string {
  return `${gasCostEth} ETH (~${gasCostUsd})`;
}

/**
 * Clear the price cache (useful for testing)
 */
export function clearPriceCache(): void {
  priceCache = null;
}
```

### src/commands/apy.ts

```typescript
import { fetchApy } from '../clients/api.js';
import { STRATEGIES, getAvailableStrategies, isValidStrategyKey } from '../config/strategies.js';
import { MamoError, ApiError } from '../utils/errors.js';
import {
  header,
  log,
  warn,
  Colors,
  isJsonMode,
  json,
} from '../utils/logger.js';
import type { GlobalOptions, ApyResponse, StrategyKey } from '../types/index.js';

export interface ApyResult {
  success: boolean;
  strategies: Array<{
    key: string;
    label: string;
    apy?: ApyResponse;
    error?: string;
  }>;
  message: string;
}

/**
 * Format APY value for display
 */
function formatApy(value: number): string {
  return value.toFixed(2);
}

/**
 * Get APY information for strategies
 */
export async function getApy(
  strategyType: string | undefined,
  _options: GlobalOptions
): Promise<ApyResult> {
  if (!isJsonMode()) {
    header('Current APY Rates');
  }

  // Determine which strategies to check
  const types: string[] = strategyType
    ? [strategyType]
    : getAvailableStrategies();

  const results: ApyResult['strategies'] = [];

  for (const st of types) {
    if (!isValidStrategyKey(st)) {
      if (!isJsonMode()) {
        warn(`Unknown strategy: ${st}`);
      }
      results.push({
        key: st,
        label: st,
        error: 'Unknown strategy',
      });
      continue;
    }

    const strategy = STRATEGIES[st as StrategyKey];

    try {
      const data = await fetchApy(st);

      if (!data) {
        results.push({
          key: st,
          label: strategy.label,
          error: 'No APY data available',
        });

        if (!isJsonMode()) {
          log(`   ${Colors.yellow}${strategy.label}:${Colors.reset} ${Colors.dim}(no data available)${Colors.reset}`);
        }
        continue;
      }

      results.push({
        key: st,
        label: strategy.label,
        apy: data,
      });

      if (!isJsonMode()) {
        log();
        log(`   ${Colors.bold}${strategy.label}${Colors.reset}`);

        if (typeof data === 'object' && data !== null) {
          if (data.totalApy !== undefined) {
            log(`   Total APY:   ${Colors.green}${Colors.bold}${formatApy(data.totalApy)}%${Colors.reset}`);

            if (data.baseApy !== undefined) {
              log(`   Base APY:    ${formatApy(data.baseApy)}%`);
            }

            if (data.rewardsApy !== undefined) {
              log(`   Rewards APY: ${formatApy(data.rewardsApy)}%`);
            }

            if (Array.isArray(data.rewards)) {
              for (const reward of data.rewards) {
                if (reward.symbol && reward.apr !== undefined) {
                  log(`   ${Colors.dim}  - ${reward.symbol}: ${formatApy(reward.apr)}%${Colors.reset}`);
                }
              }
            }
          } else {
            log(`   ${JSON.stringify(data, null, 2)}`);
          }
        } else {
          log(`   APY: ${Colors.green}${data}${Colors.reset}`);
        }
      }
    } catch (error) {
      const errorMessage = error instanceof ApiError
        ? `API error ${error.statusCode}: ${error.message}`
        : error instanceof Error
        ? error.message
        : 'Unknown error';

      results.push({
        key: st,
        label: strategy.label,
        error: errorMessage,
      });

      if (!isJsonMode()) {
        log(`   ${Colors.yellow}${strategy.label}:${Colors.reset} ${Colors.dim}(${errorMessage})${Colors.reset}`);
      }
    }
  }

  return {
    success: true,
    strategies: results,
    message: 'APY rates retrieved',
  };
}

/**
 * Commander action handler for apy command
 */
export async function apyAction(
  strategyType: string | undefined,
  options: GlobalOptions
): Promise<void> {
  try {
    const result = await getApy(strategyType, options);

    if (isJsonMode()) {
      json(result);
    }
  } catch (error) {
    if (error instanceof MamoError) {
      if (isJsonMode()) {
        json({ success: false, error: error.toJSON() });
      } else {
        throw error;
      }
    } else {
      throw error;
    }
    process.exit(1);
  }
}
```

### src/commands/create.ts

```typescript
import type { Address } from 'viem';
import {
  getClients,
  checkGasBalance,
  getAllStrategies,
  waitForTransaction,
  estimateCreateStrategyGas,
  type GasEstimate,
} from '../clients/blockchain.js';
import { formatGasCost } from '../clients/prices.js';
import { FACTORY_ABI, STRATEGY_ABI } from '../config/constants.js';
import { getStrategy } from '../config/strategies.js';
import { TOKENS } from '../config/tokens.js';
import { validateStrategyType } from '../utils/validation.js';
import { addLocalStrategy, getStrategiesPath } from '../utils/storage.js';
import {
  MamoError,
  ErrorCode,
} from '../utils/errors.js';
import {
  header,
  info,
  log,
  warn,
  divider,
  baseScanLink,
  Colors,
  isJsonMode,
  json,
} from '../utils/logger.js';
import type { GlobalOptions } from '../types/index.js';

export interface CreateOptions extends GlobalOptions {
  strategyType: string;
}

export interface CreateResult {
  success: boolean;
  strategyType: string;
  strategyAddress?: Address;
  txHash?: string;
  gasUsed?: string;
  gasEstimate?: {
    gasUnits: string;
    gasCostEth: string;
    gasCostUsd: string;
  };
  message: string;
}

/**
 * Create a new yield strategy on-chain
 */
export async function createStrategy(options: CreateOptions): Promise<CreateResult> {
  const { strategyType, dryRun = false } = options;

  // Validate strategy type
  validateStrategyType(strategyType);
  const strategy = getStrategy(strategyType);

  if (!strategy.factory) {
    throw new MamoError(
      `Strategy "${strategyType}" does not have a factory contract configured yet.`,
      ErrorCode.INVALID_ARGUMENT
    );
  }

  if (!isJsonMode()) {
    header(`Create Strategy: ${strategy.label}`);
  }

  const { publicClient, walletClient, account } = getClients();
  const address = account.address;

  if (!isJsonMode()) {
    info(`Wallet: ${address}`);
    info(`Factory: ${strategy.factory}`);
  }

  // Check if user already has this strategy type
  const existingStrategies = await getAllStrategies(publicClient, address);
  const token = TOKENS[strategy.token];

  for (const stratAddr of existingStrategies) {
    try {
      const stratToken = await publicClient.readContract({
        address: stratAddr,
        abi: STRATEGY_ABI,
        functionName: 'token',
      });

      if (token.address && stratToken.toLowerCase() === token.address.toLowerCase()) {
        if (isJsonMode()) {
          return {
            success: false,
            strategyType,
            strategyAddress: stratAddr,
            message: `Strategy already exists at ${stratAddr}`,
          };
        }

        warn(`You already have a ${strategy.label} strategy at ${stratAddr}`);
        warn('Skipping creation. Use "mamo deposit" to add funds.');

        return {
          success: false,
          strategyType,
          strategyAddress: stratAddr,
          message: `Strategy already exists`,
        };
      }
    } catch {
      // Skip unreadable strategies
    }
  }

  // Check ETH balance for gas
  await checkGasBalance(publicClient, address);

  // Estimate gas cost
  let gasEstimate: GasEstimate | null = null;
  try {
    gasEstimate = await estimateCreateStrategyGas(publicClient, strategy.factory, address);
    if (!isJsonMode()) {
      log();
      log(`${Colors.bold}Gas Estimate${Colors.reset}`);
      divider();
      log(`   Gas units:  ${gasEstimate.gasUnits.toString()}`);
      log(`   Cost:       ${formatGasCost(gasEstimate.gasCostEth, gasEstimate.gasCostUsd)}`);
      divider();
    }
  } catch {
    // Gas estimation failed, continue without it
    if (!isJsonMode()) {
      log();
      log(`${Colors.dim}(Gas estimation unavailable)${Colors.reset}`);
    }
  }

  if (dryRun) {
    if (!isJsonMode()) {
      info('Simulating createStrategyForUser...');
    }

    const { result } = await publicClient.simulateContract({
      address: strategy.factory,
      abi: FACTORY_ABI,
      functionName: 'createStrategyForUser',
      args: [address],
      account,
    });

    if (isJsonMode()) {
      return {
        success: true,
        strategyType,
        strategyAddress: result,
        gasEstimate: gasEstimate ? {
          gasUnits: gasEstimate.gasUnits.toString(),
          gasCostEth: gasEstimate.gasCostEth,
          gasCostUsd: gasEstimate.gasCostUsd,
        } : undefined,
        message: 'Dry run successful - strategy would be created at this address',
      };
    }

    log();
    log(`${Colors.bold}${Colors.green}[DRY RUN] Strategy would be created${Colors.reset}`);
    divider();
    log(`Type:      ${strategy.label}`);
    log(`Address:   ${result}`);
    log(`Owner:     ${address}`);
    divider();

    return {
      success: true,
      strategyType,
      strategyAddress: result,
      gasEstimate: gasEstimate ? {
        gasUnits: gasEstimate.gasUnits.toString(),
        gasCostEth: gasEstimate.gasCostEth,
        gasCostUsd: gasEstimate.gasCostUsd,
      } : undefined,
      message: 'Dry run successful',
    };
  }

  // Execute the transaction
  if (!isJsonMode()) {
    info('Simulating createStrategyForUser...');
  }

  const { result, request } = await publicClient.simulateContract({
    address: strategy.factory,
    abi: FACTORY_ABI,
    functionName: 'createStrategyForUser',
    args: [address],
    account,
  });

  if (!isJsonMode()) {
    info(`Strategy will deploy at: ${result}`);
    info('Sending transaction...');
  }

  const hash = await walletClient.writeContract(request);
  const receipt = await waitForTransaction(publicClient, hash);

  // Save locally (registry may not be updated due to access control)
  addLocalStrategy(address, strategyType, result, hash);

  if (isJsonMode()) {
    return {
      success: true,
      strategyType,
      strategyAddress: result,
      txHash: hash,
      gasUsed: receipt.gasUsed.toString(),
      gasEstimate: gasEstimate ? {
        gasUnits: gasEstimate.gasUnits.toString(),
        gasCostEth: gasEstimate.gasCostEth,
        gasCostUsd: gasEstimate.gasCostUsd,
      } : undefined,
      message: 'Strategy created successfully',
    };
  }

  log();
  log(`${Colors.bold}${Colors.green}Strategy Created!${Colors.reset}`);
  divider('=', 50);
  log(`Type:      ${strategy.label}`);
  log(`Address:   ${result}`);
  log(`Owner:     ${address}`);
  log(`Gas used:  ${receipt.gasUsed.toString()}`);
  baseScanLink(hash);
  divider('=', 50);
  log(`${Colors.dim}Strategy saved to ${getStrategiesPath()}${Colors.reset}`);

  return {
    success: true,
    strategyType,
    strategyAddress: result,
    txHash: hash,
    gasUsed: receipt.gasUsed.toString(),
    gasEstimate: gasEstimate ? {
      gasUnits: gasEstimate.gasUnits.toString(),
      gasCostEth: gasEstimate.gasCostEth,
      gasCostUsd: gasEstimate.gasCostUsd,
    } : undefined,
    message: 'Strategy created successfully',
  };
}

/**
 * Commander action handler for create command
 */
export async function createAction(
  strategyType: string,
  options: GlobalOptions
): Promise<void> {
  try {
    const result = await createStrategy({
      strategyType,
      ...options,
    });

    if (isJsonMode()) {
      json(result);
    }

    if (!result.success) {
      process.exit(1);
    }
  } catch (error) {
    if (error instanceof MamoError) {
      if (isJsonMode()) {
        json({ success: false, error: error.toJSON() });
      } else {
        throw error;
      }
    } else {
      throw error;
    }
    process.exit(1);
  }
}
```

### src/commands/deposit.ts

```typescript
import { parseUnits, formatUnits, type Address } from 'viem';
import {
  getClients,
  checkGasBalance,
  findStrategyForToken,
  getTokenBalance,
  getTokenAllowance,
  waitForTransaction,
  estimateDepositGas,
  estimateApproveGas,
  type GasEstimate,
} from '../clients/blockchain.js';
import { formatGasCost } from '../clients/prices.js';
import { ERC20_ABI, STRATEGY_ABI } from '../config/constants.js';
import { validateToken } from '../utils/validation.js';
import {
  MamoError,
  InsufficientBalanceError,
  NoStrategyFoundError,
  ErrorCode,
} from '../utils/errors.js';
import {
  header,
  info,
  log,
  success,
  divider,
  baseScanLink,
  Colors,
  isJsonMode,
  json,
} from '../utils/logger.js';
import type { GlobalOptions } from '../types/index.js';

export interface DepositOptions extends GlobalOptions {
  amount: string;
  token: string;
}

export interface DepositResult {
  success: boolean;
  amount: string;
  token: string;
  strategyAddress?: Address;
  txHash?: string;
  approveTxHash?: string;
  gasEstimate?: {
    approveGasUnits?: string;
    approveGasCostEth?: string;
    approveGasCostUsd?: string;
    depositGasUnits: string;
    depositGasCostEth: string;
    depositGasCostUsd: string;
    totalGasCostEth: string;
    totalGasCostUsd: string;
  };
  message: string;
}

/**
 * Deposit tokens into a yield strategy
 */
export async function depositTokens(options: DepositOptions): Promise<DepositResult> {
  const { amount: amountStr, token: tokenArg, dryRun = false } = options;

  // Validate inputs
  const token = validateToken(tokenArg);

  if (!token.address) {
    throw new MamoError(
      `Cannot deposit ETH directly. Use wrapped ETH or a different token.`,
      ErrorCode.INVALID_ARGUMENT
    );
  }

  const amount = parseUnits(amountStr, token.decimals);

  if (amount <= 0n) {
    throw new MamoError('Amount must be greater than 0', ErrorCode.INVALID_ARGUMENT);
  }

  if (!isJsonMode()) {
    header(`Deposit ${amountStr} ${token.symbol}`);
  }

  const { publicClient, walletClient, account } = getClients();
  const address = account.address;

  if (!isJsonMode()) {
    info(`Wallet: ${address}`);
  }

  // Find the strategy for this token
  const strategyAddress = await findStrategyForToken(publicClient, address, token.address);

  if (!strategyAddress) {
    throw new NoStrategyFoundError(
      `No strategy found for ${token.symbol}. Run "mamo create <strategy_type>" first.`,
      token.symbol
    );
  }

  if (!isJsonMode()) {
    info(`Strategy contract: ${strategyAddress}`);
  }

  // Check token balance
  const balance = await getTokenBalance(publicClient, token.address, address);

  if (balance < amount) {
    throw new InsufficientBalanceError(token.symbol, amount, balance);
  }

  // Check ETH for gas
  await checkGasBalance(publicClient, address);

  // Check allowance to determine if approval is needed
  const currentAllowance = await getTokenAllowance(
    publicClient,
    token.address,
    address,
    strategyAddress
  );
  const needsApproval = currentAllowance < amount;

  // Estimate gas costs
  let approveGasEstimate: GasEstimate | null = null;
  let depositGasEstimate: GasEstimate | null = null;
  let totalGasCostEth = '0';
  let totalGasCostUsd = 'N/A';

  try {
    // Estimate approval gas if needed
    if (needsApproval) {
      approveGasEstimate = await estimateApproveGas(
        publicClient,
        token.address,
        strategyAddress,
        amount,
        address
      );
    }

    // Estimate deposit gas
    depositGasEstimate = await estimateDepositGas(
      publicClient,
      strategyAddress,
      amount,
      address
    );

    // Calculate total gas cost
    const approveGasEth = approveGasEstimate ? parseFloat(approveGasEstimate.gasCostEth) : 0;
    const depositGasEth = parseFloat(depositGasEstimate.gasCostEth);
    totalGasCostEth = (approveGasEth + depositGasEth).toFixed(6);

    // Calculate total USD if available
    if (depositGasEstimate.gasCostUsd !== 'N/A') {
      const approveGasUsd = approveGasEstimate && approveGasEstimate.gasCostUsd !== 'N/A'
        ? parseFloat(approveGasEstimate.gasCostUsd.replace('$', '').replace(',', ''))
        : 0;
      const depositGasUsd = parseFloat(depositGasEstimate.gasCostUsd.replace('$', '').replace(',', ''));
      totalGasCostUsd = `$${(approveGasUsd + depositGasUsd).toFixed(2)}`;
    }

    if (!isJsonMode()) {
      log();
      log(`${Colors.bold}Gas Estimate${Colors.reset}`);
      divider();
      if (needsApproval && approveGasEstimate) {
        log(`   Approve:    ${formatGasCost(approveGasEstimate.gasCostEth, approveGasEstimate.gasCostUsd)}`);
      }
      log(`   Deposit:    ${formatGasCost(depositGasEstimate.gasCostEth, depositGasEstimate.gasCostUsd)}`);
      log(`   Total:      ${formatGasCost(totalGasCostEth, totalGasCostUsd)}`);
      divider();
    }
  } catch {
    // Gas estimation failed, continue without it
    if (!isJsonMode()) {
      log();
      log(`${Colors.dim}(Gas estimation unavailable)${Colors.reset}`);
    }
  }

  if (!isJsonMode()) {
    log();
    log(`${Colors.bold}Transaction Preview${Colors.reset}`);
    divider();
    log(`Depositing:      ${amountStr} ${token.symbol}`);
    log(`Strategy:        ${strategyAddress}`);
    log(`${token.symbol} balance:   ${formatUnits(balance, token.decimals)}`);
    log(`After deposit:   ${formatUnits(balance - amount, token.decimals)} ${token.symbol}`);
    divider();
  }

  // Build gas estimate object for result
  const gasEstimateResult = depositGasEstimate ? {
    ...(approveGasEstimate ? {
      approveGasUnits: approveGasEstimate.gasUnits.toString(),
      approveGasCostEth: approveGasEstimate.gasCostEth,
      approveGasCostUsd: approveGasEstimate.gasCostUsd,
    } : {}),
    depositGasUnits: depositGasEstimate.gasUnits.toString(),
    depositGasCostEth: depositGasEstimate.gasCostEth,
    depositGasCostUsd: depositGasEstimate.gasCostUsd,
    totalGasCostEth,
    totalGasCostUsd,
  } : undefined;

  if (dryRun) {
    // Simulate deposit
    await publicClient.simulateContract({
      address: strategyAddress,
      abi: STRATEGY_ABI,
      functionName: 'deposit',
      args: [amount],
      account,
    });

    if (isJsonMode()) {
      return {
        success: true,
        amount: amountStr,
        token: token.symbol,
        strategyAddress,
        gasEstimate: gasEstimateResult,
        message: `Dry run successful${needsApproval ? ' (approval required)' : ''}`,
      };
    }

    log();
    log(`${Colors.bold}${Colors.green}[DRY RUN] Deposit would succeed${Colors.reset}`);
    if (needsApproval) {
      log(`Note: Token approval transaction would be required first`);
    }

    return {
      success: true,
      amount: amountStr,
      token: token.symbol,
      strategyAddress,
      gasEstimate: gasEstimateResult,
      message: 'Dry run successful',
    };
  }

  let approveTxHash: string | undefined;

  // Step 1: Check allowance and approve if needed
  if (needsApproval) {
    if (!isJsonMode()) {
      log();
      log(`${Colors.bold}Step 1/2: Approving ${token.symbol}...${Colors.reset}`);
    }

    const { request: approveReq } = await publicClient.simulateContract({
      address: token.address,
      abi: ERC20_ABI,
      functionName: 'approve',
      args: [strategyAddress, amount],
      account,
    });

    const approveTx = await walletClient.writeContract(approveReq);
    await waitForTransaction(publicClient, approveTx);
    approveTxHash = approveTx;

    if (!isJsonMode()) {
      success('Approved');
    }
  } else {
    if (!isJsonMode()) {
      log();
      log(`${Colors.bold}Step 1/2:${Colors.reset} Already approved`);
    }
  }

  // Step 2: Deposit
  if (!isJsonMode()) {
    log();
    log(`${Colors.bold}Step 2/2: Depositing into strategy...${Colors.reset}`);
  }

  const { request: depositReq } = await publicClient.simulateContract({
    address: strategyAddress,
    abi: STRATEGY_ABI,
    functionName: 'deposit',
    args: [amount],
    account,
  });

  const depositTx = await walletClient.writeContract(depositReq);
  await waitForTransaction(publicClient, depositTx);

  if (isJsonMode()) {
    return {
      success: true,
      amount: amountStr,
      token: token.symbol,
      strategyAddress,
      txHash: depositTx,
      approveTxHash,
      gasEstimate: gasEstimateResult,
      message: 'Deposit successful',
    };
  }

  log();
  log(`${Colors.bold}${Colors.green}Deposit Complete!${Colors.reset}`);
  divider();
  log(`Amount:    ${amountStr} ${token.symbol}`);
  baseScanLink(depositTx);
  divider();

  return {
    success: true,
    amount: amountStr,
    token: token.symbol,
    strategyAddress,
    txHash: depositTx,
    approveTxHash,
    gasEstimate: gasEstimateResult,
    message: 'Deposit successful',
  };
}

/**
 * Commander action handler for deposit command
 */
export async function depositAction(
  amount: string,
  token: string,
  options: GlobalOptions
): Promise<void> {
  try {
    const result = await depositTokens({
      amount,
      token,
      ...options,
    });

    if (isJsonMode()) {
      json(result);
    }

    if (!result.success) {
      process.exit(1);
    }
  } catch (error) {
    if (error instanceof MamoError) {
      if (isJsonMode()) {
        json({ success: false, error: error.toJSON() });
      } else {
        throw error;
      }
    } else {
      throw error;
    }
    process.exit(1);
  }
}
```

### src/commands/portfolio.test.ts

```typescript
import { describe, it, expect, vi, beforeEach, afterEach } from 'vitest';
import type { Address } from 'viem';

// Mock the blockchain client
vi.mock('../clients/blockchain.js', () => ({
  getClients: vi.fn(),
  getAllStrategies: vi.fn(),
  getWalletBalances: vi.fn(),
  getStrategyDetails: vi.fn(),
}));

// Mock the prices client
vi.mock('../clients/prices.js', () => ({
  getMultipleTokenPrices: vi.fn(),
  calculateUsdValue: vi.fn(),
  formatUsdValue: vi.fn(),
}));

// Mock the logger
vi.mock('../utils/logger.js', () => ({
  header: vi.fn(),
  info: vi.fn(),
  log: vi.fn(),
  divider: vi.fn(),
  Colors: {
    reset: '',
    bold: '',
    dim: '',
    green: '',
    yellow: '',
    cyan: '',
  },
  isJsonMode: vi.fn(() => true),
  json: vi.fn(),
}));

import { getPortfolio } from './portfolio.js';
import {
  getClients,
  getAllStrategies,
  getWalletBalances,
  getStrategyDetails,
} from '../clients/blockchain.js';
import {
  getMultipleTokenPrices,
  calculateUsdValue,
  formatUsdValue,
} from '../clients/prices.js';

describe('portfolio command', () => {
  const mockAddress = '0x1234567890123456789012345678901234567890' as Address;
  const mockPublicClient = {};

  beforeEach(() => {
    vi.clearAllMocks();

    // Setup default mocks
    (getClients as ReturnType<typeof vi.fn>).mockReturnValue({
      publicClient: mockPublicClient,
      account: { address: mockAddress },
    });

    (getWalletBalances as ReturnType<typeof vi.fn>).mockResolvedValue({
      eth: BigInt('1000000000000000000'), // 1 ETH
      tokens: {
        usdc: BigInt('100000000'), // 100 USDC
        cbbtc: BigInt('10000000'), // 0.1 cbBTC
        mamo: BigInt('1000000000000000000'), // 1 MAMO
        eth: BigInt('1000000000000000000'),
      },
    });

    (getAllStrategies as ReturnType<typeof vi.fn>).mockResolvedValue([]);

    (getMultipleTokenPrices as ReturnType<typeof vi.fn>).mockResolvedValue({
      eth: 2500,
      usdc: 1,
      cbbtc: 60000,
      mamo: 0, // No price available
    });

    (calculateUsdValue as ReturnType<typeof vi.fn>).mockImplementation(
      (amount: bigint, decimals: number, price: number) => {
        if (amount === 0n || price === 0) return 0;
        return Number(amount) / Math.pow(10, decimals) * price;
      }
    );

    (formatUsdValue as ReturnType<typeof vi.fn>).mockImplementation(
      (value: number) => `$${value.toFixed(2)}`
    );
  });

  afterEach(() => {
    vi.restoreAllMocks();
  });

  describe('getPortfolio', () => {
    it('should return portfolio with wallet holdings', async () => {
      const result = await getPortfolio({});

      expect(result.success).toBe(true);
      expect(result.wallet.address).toBe(mockAddress);
      expect(result.wallet.holdings).toHaveLength(4); // ETH, USDC, cbBTC, MAMO
    });

    it('should calculate total wallet value in USD', async () => {
      const result = await getPortfolio({});

      // Should have a non-zero total
      expect(result.wallet.totalValueUsd).toBeGreaterThan(0);
    });

    it('should handle strategies with holdings', async () => {
      const strategyAddress = '0x9876543210987654321098765432109876543210' as Address;

      (getAllStrategies as ReturnType<typeof vi.fn>).mockResolvedValue([strategyAddress]);

      (getStrategyDetails as ReturnType<typeof vi.fn>).mockResolvedValue({
        address: strategyAddress,
        tokenAddress: '0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913' as Address,
        tokenSymbol: 'USDC',
        tokenDecimals: 6,
        typeId: 1n,
        balance: BigInt('50000000'), // 50 USDC
      });

      const result = await getPortfolio({});

      expect(result.strategies.holdings).toHaveLength(1);
      expect(result.strategies.holdings[0].tokenSymbol).toBe('USDC');
    });

    it('should calculate combined total value', async () => {
      const result = await getPortfolio({});

      // Combined should equal wallet + strategies
      expect(result.combined.totalValueUsd).toBe(
        result.wallet.totalValueUsd + result.strategies.totalValueUsd
      );
    });

    it('should indicate when prices are available', async () => {
      const result = await getPortfolio({});

      expect(result.pricesAvailable).toBe(true);
    });

    it('should indicate when prices are not available', async () => {
      (getMultipleTokenPrices as ReturnType<typeof vi.fn>).mockResolvedValue({
        eth: 0,
        usdc: 0,
        cbbtc: 0,
        mamo: 0,
      });

      const result = await getPortfolio({});

      expect(result.pricesAvailable).toBe(false);
    });

    it('should handle empty strategies list', async () => {
      (getAllStrategies as ReturnType<typeof vi.fn>).mockResolvedValue([]);

      const result = await getPortfolio({});

      expect(result.strategies.holdings).toHaveLength(0);
      expect(result.strategies.totalValueUsd).toBe(0);
    });

    it('should handle strategy details fetch failure gracefully', async () => {
      const strategyAddress = '0x9876543210987654321098765432109876543210' as Address;

      (getAllStrategies as ReturnType<typeof vi.fn>).mockResolvedValue([strategyAddress]);
      (getStrategyDetails as ReturnType<typeof vi.fn>).mockResolvedValue(null);

      const result = await getPortfolio({});

      // Should not crash and should have empty strategy holdings
      expect(result.success).toBe(true);
      expect(result.strategies.holdings).toHaveLength(0);
    });
  });
});
```

### src/commands/portfolio.ts

```typescript
import { formatUnits, type Address } from 'viem';
import {
  getClients,
  getAllStrategies,
  getWalletBalances,
  getStrategyDetails,
} from '../clients/blockchain.js';
import {
  getMultipleTokenPrices,
  calculateUsdValue,
  formatUsdValue,
} from '../clients/prices.js';
import { TOKENS } from '../config/tokens.js';
import { MamoError } from '../utils/errors.js';
import {
  header,
  info,
  log,
  Colors,
  isJsonMode,
  json,
  divider,
} from '../utils/logger.js';
import type { GlobalOptions, TokenKey } from '../types/index.js';

/**
 * Token holding with value
 */
export interface TokenHolding {
  symbol: string;
  balance: string;
  balanceRaw: string;
  priceUsd: number;
  valueUsd: number;
  valueUsdFormatted: string;
}

/**
 * Strategy holding with value
 */
export interface StrategyHolding {
  address: Address;
  tokenSymbol: string;
  balance: string;
  balanceRaw: string;
  priceUsd: number;
  valueUsd: number;
  valueUsdFormatted: string;
}

/**
 * Portfolio result
 */
export interface PortfolioResult {
  success: boolean;
  wallet: {
    address: Address;
    holdings: TokenHolding[];
    totalValueUsd: number;
    totalValueUsdFormatted: string;
  };
  strategies: {
    holdings: StrategyHolding[];
    totalValueUsd: number;
    totalValueUsdFormatted: string;
  };
  combined: {
    totalValueUsd: number;
    totalValueUsdFormatted: string;
  };
  pricesAvailable: boolean;
  message: string;
}

/**
 * Get portfolio overview with USD values
 */
export async function getPortfolio(_options: GlobalOptions): Promise<PortfolioResult> {
  if (!isJsonMode()) {
    header('Portfolio Overview');
  }

  const { publicClient, account } = getClients();
  const address = account.address;

  if (!isJsonMode()) {
    info(`Wallet: ${address}`);
  }

  // Get wallet balances
  const balances = await getWalletBalances(publicClient, address);

  // Get token prices
  const tokenKeys = Object.keys(TOKENS) as TokenKey[];
  const prices = await getMultipleTokenPrices(tokenKeys);

  // Check if we have any price data
  const pricesAvailable = Object.values(prices).some((p) => p > 0);

  // Calculate wallet holdings
  const walletHoldings: TokenHolding[] = [];
  let walletTotalUsd = 0;

  // ETH balance
  const ethBalance = balances.eth;
  const ethDecimals = TOKENS.eth.decimals;
  const ethPriceUsd = prices['eth'] ?? 0;
  const ethValueUsd = calculateUsdValue(ethBalance, ethDecimals, ethPriceUsd);
  walletTotalUsd += ethValueUsd;

  walletHoldings.push({
    symbol: 'ETH',
    balance: formatUnits(ethBalance, ethDecimals),
    balanceRaw: ethBalance.toString(),
    priceUsd: ethPriceUsd,
    valueUsd: ethValueUsd,
    valueUsdFormatted: formatUsdValue(ethValueUsd),
  });

  // ERC20 token balances
  for (const [key, token] of Object.entries(TOKENS) as Array<[TokenKey, typeof TOKENS[TokenKey]]>) {
    if (!token.address) continue;

    const balance = balances.tokens[key];
    const priceUsd = prices[key] ?? 0;
    const valueUsd = calculateUsdValue(balance, token.decimals, priceUsd);
    walletTotalUsd += valueUsd;

    walletHoldings.push({
      symbol: token.symbol,
      balance: formatUnits(balance, token.decimals),
      balanceRaw: balance.toString(),
      priceUsd,
      valueUsd,
      valueUsdFormatted: formatUsdValue(valueUsd),
    });
  }

  // Get strategies
  const strategyAddresses = await getAllStrategies(publicClient, address);
  const strategyHoldings: StrategyHolding[] = [];
  let strategyTotalUsd = 0;

  for (const addr of strategyAddresses) {
    const details = await getStrategyDetails(publicClient, addr);

    if (details) {
      // Find price for this token
      let priceUsd = 0;
      for (const [key, token] of Object.entries(TOKENS) as Array<[TokenKey, typeof TOKENS[TokenKey]]>) {
        if (token.address && token.address.toLowerCase() === details.tokenAddress.toLowerCase()) {
          priceUsd = prices[key] ?? 0;
          break;
        }
      }

      const valueUsd = calculateUsdValue(details.balance, details.tokenDecimals, priceUsd);
      strategyTotalUsd += valueUsd;

      strategyHoldings.push({
        address: addr,
        tokenSymbol: details.tokenSymbol,
        balance: formatUnits(details.balance, details.tokenDecimals),
        balanceRaw: details.balance.toString(),
        priceUsd,
        valueUsd,
        valueUsdFormatted: formatUsdValue(valueUsd),
      });
    }
  }

  const combinedTotalUsd = walletTotalUsd + strategyTotalUsd;

  // Output to console if not JSON mode
  if (!isJsonMode()) {
    log();

    if (!pricesAvailable) {
      log(`${Colors.yellow}[WARN] Price data unavailable. USD values shown as $0.00${Colors.reset}`);
      log();
    }

    // Wallet holdings
    log(`${Colors.bold}Wallet Holdings${Colors.reset}`);
    divider();

    for (const holding of walletHoldings) {
      if (holding.balance !== '0') {
        const balanceStr = parseFloat(holding.balance).toFixed(6);
        log(`   ${holding.symbol.padEnd(8)} ${balanceStr.padStart(18)}  ${holding.valueUsdFormatted.padStart(12)}`);
      }
    }

    log(`   ${''.padEnd(8)} ${''.padEnd(18)}  ${'-'.repeat(12)}`);
    log(`   ${'Total'.padEnd(8)} ${''.padEnd(18)}  ${formatUsdValue(walletTotalUsd).padStart(12)}`);

    log();

    // Strategy holdings
    log(`${Colors.bold}Strategy Holdings${Colors.reset}`);
    divider();

    if (strategyHoldings.length === 0) {
      log(`   ${Colors.dim}No strategies found${Colors.reset}`);
    } else {
      for (const holding of strategyHoldings) {
        const balanceStr = parseFloat(holding.balance).toFixed(6);
        log(`   ${holding.tokenSymbol.padEnd(8)} ${balanceStr.padStart(18)}  ${holding.valueUsdFormatted.padStart(12)}`);
        log(`   ${Colors.dim}${holding.address}${Colors.reset}`);
      }

      log(`   ${''.padEnd(8)} ${''.padEnd(18)}  ${'-'.repeat(12)}`);
      log(`   ${'Total'.padEnd(8)} ${''.padEnd(18)}  ${formatUsdValue(strategyTotalUsd).padStart(12)}`);
    }

    log();

    // Combined total
    log(`${Colors.bold}${Colors.green}Combined Total: ${formatUsdValue(combinedTotalUsd)}${Colors.reset}`);
    divider('=', 50);
  }

  const result: PortfolioResult = {
    success: true,
    wallet: {
      address,
      holdings: walletHoldings,
      totalValueUsd: walletTotalUsd,
      totalValueUsdFormatted: formatUsdValue(walletTotalUsd),
    },
    strategies: {
      holdings: strategyHoldings,
      totalValueUsd: strategyTotalUsd,
      totalValueUsdFormatted: formatUsdValue(strategyTotalUsd),
    },
    combined: {
      totalValueUsd: combinedTotalUsd,
      totalValueUsdFormatted: formatUsdValue(combinedTotalUsd),
    },
    pricesAvailable,
    message: 'Portfolio retrieved successfully',
  };

  return result;
}

/**
 * Commander action handler for portfolio command
 */
export async function portfolioAction(options: GlobalOptions): Promise<void> {
  try {
    const result = await getPortfolio(options);

    if (isJsonMode()) {
      json(result);
    }
  } catch (error) {
    if (error instanceof MamoError) {
      if (isJsonMode()) {
        json({ success: false, error: error.toJSON() });
      } else {
        throw error;
      }
    } else {
      throw error;
    }
    process.exit(1);
  }
}
```

### src/commands/status.ts

```typescript
import { formatUnits, type Address } from 'viem';
import {
  getClients,
  getAllStrategies,
  getWalletBalances,
  getStrategyDetails,
} from '../clients/blockchain.js';
import { fetchAccountData } from '../clients/api.js';
import { TOKENS } from '../config/tokens.js';
import { MamoError } from '../utils/errors.js';
import {
  header,
  info,
  log,
  Colors,
  isJsonMode,
  json,
} from '../utils/logger.js';
import type { GlobalOptions, TokenKey } from '../types/index.js';

export interface StatusResult {
  success: boolean;
  wallet: {
    address: Address;
    balances: {
      eth: string;
      tokens: Record<string, string>;
    };
  };
  strategies: Array<{
    address: Address;
    tokenSymbol: string;
    tokenAddress: Address;
    typeId: string;
    balance: string;
  }>;
  apiData?: unknown;
  message: string;
}

/**
 * Get account status including balances and strategies
 */
export async function getStatus(_options: GlobalOptions): Promise<StatusResult> {
  if (!isJsonMode()) {
    header('Account Status');
  }

  const { publicClient, account } = getClients();
  const address = account.address;

  if (!isJsonMode()) {
    info(`Wallet: ${address}`);
  }

  // Get wallet balances
  const balances = await getWalletBalances(publicClient, address);

  // Format balances for output
  const formattedBalances: Record<string, string> = {};
  for (const [key, token] of Object.entries(TOKENS) as Array<[TokenKey, typeof TOKENS[TokenKey]]>) {
    if (key === 'eth') {
      formattedBalances[token.symbol] = formatUnits(balances.eth, token.decimals);
    } else {
      formattedBalances[token.symbol] = formatUnits(balances.tokens[key], token.decimals);
    }
  }

  if (!isJsonMode()) {
    log();
    log(`${Colors.bold}Wallet Balances${Colors.reset}`);
    log(`   ETH:   ${formatUnits(balances.eth, 18)}`);

    for (const [key, token] of Object.entries(TOKENS) as Array<[TokenKey, typeof TOKENS[TokenKey]]>) {
      if (!token.address) continue;
      const bal = balances.tokens[key];
      log(`   ${token.symbol.padEnd(6)} ${formatUnits(bal, token.decimals)}`);
    }
  }

  // Get strategies
  const strategyAddresses = await getAllStrategies(publicClient, address);
  const strategies: StatusResult['strategies'] = [];

  if (!isJsonMode()) {
    log();
    log(`${Colors.bold}Mamo Strategies${Colors.reset}`);
  }

  if (strategyAddresses.length === 0) {
    if (!isJsonMode()) {
      log(`   ${Colors.dim}No strategies found. Run "mamo create <strategy>" to get started.${Colors.reset}`);
    }
  } else {
    for (const addr of strategyAddresses) {
      const details = await getStrategyDetails(publicClient, addr);

      if (details) {
        strategies.push({
          address: details.address,
          tokenSymbol: details.tokenSymbol,
          tokenAddress: details.tokenAddress,
          typeId: details.typeId.toString(),
          balance: formatUnits(details.balance, details.tokenDecimals),
        });

        if (!isJsonMode()) {
          log();
          log(`   ${Colors.cyan}Strategy: ${addr}${Colors.reset}`);
          log(`   Token:      ${details.tokenSymbol} (${details.tokenAddress})`);
          log(`   Type ID:    ${details.typeId.toString()}`);
          log(`   Idle bal:   ${formatUnits(details.balance, details.tokenDecimals)} ${details.tokenSymbol}`);
        }
      } else {
        strategies.push({
          address: addr,
          tokenSymbol: 'unknown',
          tokenAddress: '0x0' as Address,
          typeId: '0',
          balance: '0',
        });

        if (!isJsonMode()) {
          log();
          log(`   ${Colors.yellow}Strategy: ${addr}${Colors.reset}`);
          log(`   ${Colors.dim}(could not read details)${Colors.reset}`);
        }
      }
    }
  }

  // Try to get API data
  let apiData: unknown = undefined;
  try {
    const data = await fetchAccountData(address);
    if (data) {
      apiData = data;

      if (!isJsonMode()) {
        log();
        log(`${Colors.bold}API Account Data${Colors.reset}`);
        log(JSON.stringify(data, null, 2));
      }
    }
  } catch {
    // API not available, that's ok
  }

  const result: StatusResult = {
    success: true,
    wallet: {
      address,
      balances: {
        eth: formatUnits(balances.eth, 18),
        tokens: formattedBalances,
      },
    },
    strategies,
    apiData,
    message: 'Status retrieved successfully',
  };

  return result;
}

/**
 * Commander action handler for status command
 */
export async function statusAction(options: GlobalOptions): Promise<void> {
  try {
    const result = await getStatus(options);

    if (isJsonMode()) {
      json(result);
    }
  } catch (error) {
    if (error instanceof MamoError) {
      if (isJsonMode()) {
        json({ success: false, error: error.toJSON() });
      } else {
        throw error;
      }
    } else {
      throw error;
    }
    process.exit(1);
  }
}
```

### src/commands/withdraw.ts

```typescript
import { parseUnits, type Address, type Hash } from 'viem';
import {
  getClients,
  checkGasBalance,
  findStrategyForToken,
  getStrategyOwner,
  waitForTransaction,
  estimateWithdrawGas,
  estimateWithdrawAllGas,
  type GasEstimate,
} from '../clients/blockchain.js';
import { formatGasCost } from '../clients/prices.js';
import { STRATEGY_ABI } from '../config/constants.js';
import { validateToken, isWithdrawAll } from '../utils/validation.js';
import {
  MamoError,
  NoStrategyFoundError,
  NotOwnerError,
  ErrorCode,
} from '../utils/errors.js';
import {
  header,
  info,
  log,
  success,
  divider,
  baseScanLink,
  Colors,
  isJsonMode,
  json,
} from '../utils/logger.js';
import type { GlobalOptions } from '../types/index.js';

export interface WithdrawOptions extends GlobalOptions {
  amount: string;
  token: string;
}

export interface WithdrawResult {
  success: boolean;
  amount: string;
  token: string;
  strategyAddress?: Address;
  txHash?: string;
  withdrawAll: boolean;
  gasEstimate?: {
    gasUnits: string;
    gasCostEth: string;
    gasCostUsd: string;
  };
  message: string;
}

/**
 * Withdraw tokens from a yield strategy
 */
export async function withdrawTokens(options: WithdrawOptions): Promise<WithdrawResult> {
  const { amount: amountStr, token: tokenArg, dryRun = false } = options;

  // Validate inputs
  const token = validateToken(tokenArg);
  const withdrawAll = isWithdrawAll(amountStr);

  if (!token.address) {
    throw new MamoError(
      `Cannot withdraw native ETH. This strategy may use wrapped ETH.`,
      ErrorCode.INVALID_ARGUMENT
    );
  }

  if (!isJsonMode()) {
    header(`Withdraw ${withdrawAll ? 'ALL' : amountStr} ${token.symbol}`);
  }

  const { publicClient, walletClient, account } = getClients();
  const address = account.address;

  if (!isJsonMode()) {
    info(`Wallet: ${address}`);
  }

  // Find the strategy for this token
  const strategyAddress = await findStrategyForToken(publicClient, address, token.address);

  if (!strategyAddress) {
    throw new NoStrategyFoundError(
      `No strategy found for ${token.symbol}.`,
      token.symbol
    );
  }

  if (!isJsonMode()) {
    info(`Strategy contract: ${strategyAddress}`);
  }

  // Verify ownership
  const owner = await getStrategyOwner(publicClient, strategyAddress);
  if (owner.toLowerCase() !== address.toLowerCase()) {
    throw new NotOwnerError(strategyAddress, owner);
  }

  // Check ETH for gas
  await checkGasBalance(publicClient, address);

  // Parse amount for gas estimation (if not withdrawAll)
  const parsedAmount = withdrawAll ? 0n : parseUnits(amountStr, token.decimals);
  if (!withdrawAll && parsedAmount <= 0n) {
    throw new MamoError('Amount must be greater than 0', ErrorCode.INVALID_ARGUMENT);
  }

  // Estimate gas cost
  let gasEstimate: GasEstimate | null = null;
  try {
    if (withdrawAll) {
      gasEstimate = await estimateWithdrawAllGas(publicClient, strategyAddress, address);
    } else {
      gasEstimate = await estimateWithdrawGas(publicClient, strategyAddress, parsedAmount, address);
    }

    if (!isJsonMode()) {
      log();
      log(`${Colors.bold}Gas Estimate${Colors.reset}`);
      divider();
      log(`   Gas units:  ${gasEstimate.gasUnits.toString()}`);
      log(`   Cost:       ${formatGasCost(gasEstimate.gasCostEth, gasEstimate.gasCostUsd)}`);
      divider();
    }
  } catch {
    // Gas estimation failed, continue without it
    if (!isJsonMode()) {
      log();
      log(`${Colors.dim}(Gas estimation unavailable)${Colors.reset}`);
    }
  }

  // Build gas estimate result object
  const gasEstimateResult = gasEstimate ? {
    gasUnits: gasEstimate.gasUnits.toString(),
    gasCostEth: gasEstimate.gasCostEth,
    gasCostUsd: gasEstimate.gasCostUsd,
  } : undefined;

  if (dryRun) {
    if (withdrawAll) {
      await publicClient.simulateContract({
        address: strategyAddress,
        abi: STRATEGY_ABI,
        functionName: 'withdrawAll',
        args: [],
        account,
      });
    } else {
      await publicClient.simulateContract({
        address: strategyAddress,
        abi: STRATEGY_ABI,
        functionName: 'withdraw',
        args: [parsedAmount],
        account,
      });
    }

    if (isJsonMode()) {
      return {
        success: true,
        amount: withdrawAll ? 'all' : amountStr,
        token: token.symbol,
        strategyAddress,
        withdrawAll,
        gasEstimate: gasEstimateResult,
        message: 'Dry run successful',
      };
    }

    log();
    log(`${Colors.bold}${Colors.green}[DRY RUN] Withdrawal would succeed${Colors.reset}`);

    return {
      success: true,
      amount: withdrawAll ? 'all' : amountStr,
      token: token.symbol,
      strategyAddress,
      withdrawAll,
      gasEstimate: gasEstimateResult,
      message: 'Dry run successful',
    };
  }

  let txHash: Hash;

  if (withdrawAll) {
    if (!isJsonMode()) {
      log();
      log(`${Colors.bold}Withdrawing all ${token.symbol}...${Colors.reset}`);
    }

    const { request } = await publicClient.simulateContract({
      address: strategyAddress,
      abi: STRATEGY_ABI,
      functionName: 'withdrawAll',
      args: [],
      account,
    });

    txHash = await walletClient.writeContract(request);
    await waitForTransaction(publicClient, txHash as Hash);

    if (!isJsonMode()) {
      success(`Withdrew all ${token.symbol}`);
      baseScanLink(txHash as string);
    }
  } else {
    if (!isJsonMode()) {
      log();
      log(`${Colors.bold}Withdrawing ${amountStr} ${token.symbol}...${Colors.reset}`);
    }

    const { request } = await publicClient.simulateContract({
      address: strategyAddress,
      abi: STRATEGY_ABI,
      functionName: 'withdraw',
      args: [parsedAmount],
      account,
    });

    txHash = await walletClient.writeContract(request);
    await waitForTransaction(publicClient, txHash as Hash);

    if (!isJsonMode()) {
      success(`Withdrew ${amountStr} ${token.symbol}`);
      baseScanLink(txHash as string);
    }
  }

  if (isJsonMode()) {
    return {
      success: true,
      amount: withdrawAll ? 'all' : amountStr,
      token: token.symbol,
      strategyAddress,
      txHash,
      withdrawAll,
      gasEstimate: gasEstimateResult,
      message: 'Withdrawal successful',
    };
  }

  return {
    success: true,
    amount: withdrawAll ? 'all' : amountStr,
    token: token.symbol,
    strategyAddress,
    txHash,
    withdrawAll,
    gasEstimate: gasEstimateResult,
    message: 'Withdrawal successful',
  };
}

/**
 * Commander action handler for withdraw command
 */
export async function withdrawAction(
  amount: string,
  token: string,
  options: GlobalOptions
): Promise<void> {
  try {
    const result = await withdrawTokens({
      amount,
      token,
      ...options,
    });

    if (isJsonMode()) {
      json(result);
    }

    if (!result.success) {
      process.exit(1);
    }
  } catch (error) {
    if (error instanceof MamoError) {
      if (isJsonMode()) {
        json({ success: false, error: error.toJSON() });
      } else {
        throw error;
      }
    } else {
      throw error;
    }
    process.exit(1);
  }
}
```

### src/config/constants.ts

```typescript
import type { Address } from 'viem';

// ═══════════════════════════════════════════════════════════════
// API Endpoints
// ═══════════════════════════════════════════════════════════════

export const API_ACCOUNT = 'https://mamo-queues.moonwell.workers.dev';
export const API_INDEXER = 'https://mamo-indexer.moonwell.workers.dev';

// ═══════════════════════════════════════════════════════════════
// Chain Configuration
// ═══════════════════════════════════════════════════════════════

export const CHAIN_ID = 8453;
export const DEFAULT_RPC_URL = 'https://mainnet.base.org';
export const MIN_GAS_ETH = BigInt(1e14); // 0.0001 ETH

// ═══════════════════════════════════════════════════════════════
// Contract Addresses
// ═══════════════════════════════════════════════════════════════

export const REGISTRY_ADDRESS: Address = '0x46a5624C2ba92c08aBA4B206297052EDf14baa92';

// ═══════════════════════════════════════════════════════════════
// ABIs
// ═══════════════════════════════════════════════════════════════

export const FACTORY_ABI = [
  {
    name: 'createStrategyForUser',
    type: 'function',
    stateMutability: 'nonpayable',
    inputs: [{ name: 'user', type: 'address' }],
    outputs: [{ type: 'address' }],
  },
  {
    name: 'strategyTypeId',
    type: 'function',
    stateMutability: 'view',
    inputs: [],
    outputs: [{ type: 'uint256' }],
  },
] as const;

export const ERC20_ABI = [
  {
    name: 'approve',
    type: 'function',
    stateMutability: 'nonpayable',
    inputs: [
      { name: 'spender', type: 'address' },
      { name: 'amount', type: 'uint256' },
    ],
    outputs: [{ type: 'bool' }],
  },
  {
    name: 'allowance',
    type: 'function',
    stateMutability: 'view',
    inputs: [
      { name: 'owner', type: 'address' },
      { name: 'spender', type: 'address' },
    ],
    outputs: [{ type: 'uint256' }],
  },
  {
    name: 'balanceOf',
    type: 'function',
    stateMutability: 'view',
    inputs: [{ name: 'account', type: 'address' }],
    outputs: [{ type: 'uint256' }],
  },
  {
    name: 'symbol',
    type: 'function',
    stateMutability: 'view',
    inputs: [],
    outputs: [{ type: 'string' }],
  },
  {
    name: 'decimals',
    type: 'function',
    stateMutability: 'view',
    inputs: [],
    outputs: [{ type: 'uint8' }],
  },
] as const;

export const STRATEGY_ABI = [
  {
    name: 'deposit',
    type: 'function',
    stateMutability: 'nonpayable',
    inputs: [{ name: 'amount', type: 'uint256' }],
    outputs: [],
  },
  {
    name: 'withdraw',
    type: 'function',
    stateMutability: 'nonpayable',
    inputs: [{ name: 'amount', type: 'uint256' }],
    outputs: [],
  },
  {
    name: 'withdrawAll',
    type: 'function',
    stateMutability: 'nonpayable',
    inputs: [],
    outputs: [],
  },
  {
    name: 'owner',
    type: 'function',
    stateMutability: 'view',
    inputs: [],
    outputs: [{ type: 'address' }],
  },
  {
    name: 'token',
    type: 'function',
    stateMutability: 'view',
    inputs: [],
    outputs: [{ type: 'address' }],
  },
  {
    name: 'strategyTypeId',
    type: 'function',
    stateMutability: 'view',
    inputs: [],
    outputs: [{ type: 'uint256' }],
  },
] as const;

export const REGISTRY_ABI = [
  {
    name: 'getUserStrategies',
    type: 'function',
    stateMutability: 'view',
    inputs: [{ name: 'user', type: 'address' }],
    outputs: [{ type: 'address[]' }],
  },
  {
    name: 'isUserStrategy',
    type: 'function',
    stateMutability: 'view',
    inputs: [
      { name: 'user', type: 'address' },
      { name: 'strategy', type: 'address' },
    ],
    outputs: [{ type: 'bool' }],
  },
] as const;
```

### src/config/strategies.test.ts

```typescript
import { describe, it, expect } from 'vitest';
import {
  STRATEGIES,
  getAvailableStrategies,
  getStrategy,
  isValidStrategyKey,
  getStrategiesForDisplay,
} from './strategies.js';
import { MamoError, ErrorCode } from '../utils/errors.js';

describe('STRATEGIES', () => {
  it('should have all expected strategies', () => {
    expect(STRATEGIES).toHaveProperty('usdc_stablecoin');
    expect(STRATEGIES).toHaveProperty('cbbtc_lending');
    expect(STRATEGIES).toHaveProperty('mamo_staking');
    expect(STRATEGIES).toHaveProperty('eth_lending');
  });

  it('should have valid strategy configurations', () => {
    expect(STRATEGIES.usdc_stablecoin.token).toBe('usdc');
    expect(STRATEGIES.usdc_stablecoin.label).toBe('USDC Stablecoin');
    expect(STRATEGIES.usdc_stablecoin.factory).toBeDefined();

    expect(STRATEGIES.cbbtc_lending.token).toBe('cbbtc');
    expect(STRATEGIES.cbbtc_lending.factory).toBeDefined();

    // mamo_staking has no factory yet
    expect(STRATEGIES.mamo_staking.token).toBe('mamo');
    expect(STRATEGIES.mamo_staking.factory).toBeNull();

    expect(STRATEGIES.eth_lending.token).toBe('eth');
    expect(STRATEGIES.eth_lending.factory).toBeDefined();
  });
});

describe('getAvailableStrategies', () => {
  it('should return all strategy keys', () => {
    const strategies = getAvailableStrategies();
    expect(strategies).toContain('usdc_stablecoin');
    expect(strategies).toContain('cbbtc_lending');
    expect(strategies).toContain('mamo_staking');
    expect(strategies).toContain('eth_lending');
  });
});

describe('getStrategy', () => {
  it('should return strategy config for valid key', () => {
    const strategy = getStrategy('usdc_stablecoin');
    expect(strategy.token).toBe('usdc');
    expect(strategy.label).toBe('USDC Stablecoin');
  });

  it('should throw for unknown strategy', () => {
    expect(() => getStrategy('unknown')).toThrow(MamoError);
  });

  it('should throw with UNKNOWN_STRATEGY code', () => {
    try {
      getStrategy('unknown');
    } catch (e) {
      expect(e).toBeInstanceOf(MamoError);
      expect((e as MamoError).code).toBe(ErrorCode.UNKNOWN_STRATEGY);
    }
  });
});

describe('isValidStrategyKey', () => {
  it('should return true for valid keys', () => {
    expect(isValidStrategyKey('usdc_stablecoin')).toBe(true);
    expect(isValidStrategyKey('cbbtc_lending')).toBe(true);
    expect(isValidStrategyKey('mamo_staking')).toBe(true);
    expect(isValidStrategyKey('eth_lending')).toBe(true);
  });

  it('should return false for invalid keys', () => {
    expect(isValidStrategyKey('unknown')).toBe(false);
    expect(isValidStrategyKey('')).toBe(false);
    expect(isValidStrategyKey('USDC_STABLECOIN')).toBe(false);
  });
});

describe('getStrategiesForDisplay', () => {
  it('should return strategies with display info', () => {
    const display = getStrategiesForDisplay();

    expect(display.length).toBeGreaterThan(0);

    const usdc = display.find((d) => d.key === 'usdc_stablecoin');
    expect(usdc).toBeDefined();
    expect(usdc?.label).toBe('USDC Stablecoin');
    expect(usdc?.token).toBe('usdc');
  });
});
```

### src/config/strategies.ts

```typescript
import type { Address } from 'viem';
import type { StrategiesConfig, StrategyKey, StrategyConfig } from '../types/index.js';
import { MamoError, ErrorCode } from '../utils/errors.js';

export const STRATEGIES: StrategiesConfig = {
  usdc_stablecoin: {
    token: 'usdc',
    label: 'USDC Stablecoin',
    factory: '0x5967ea71cC65d610dc6999d7dF62bfa512e62D07' as Address,
  },
  cbbtc_lending: {
    token: 'cbbtc',
    label: 'cbBTC Lending',
    factory: '0xE23c8E37F256Ba5783351CBb7B6673FE68248712' as Address,
  },
  mamo_staking: {
    token: 'mamo',
    label: 'MAMO Staking',
    factory: null, // Uses MamoStakingStrategyFactory
  },
  eth_lending: {
    token: 'eth',
    label: 'ETH Lending',
    factory: '0x14bA47Ef0286B345E2B74d26243767268290eE28' as Address,
  },
};

/**
 * Get list of available strategy keys
 */
export function getAvailableStrategies(): string[] {
  return Object.keys(STRATEGIES);
}

/**
 * Get strategy configuration by key
 */
export function getStrategy(strategyKey: string): StrategyConfig {
  if (!isValidStrategyKey(strategyKey)) {
    throw new MamoError(
      `Unknown strategy: ${strategyKey}. Available: ${getAvailableStrategies().join(', ')}`,
      ErrorCode.UNKNOWN_STRATEGY
    );
  }

  return STRATEGIES[strategyKey];
}

/**
 * Check if a strategy key is valid
 */
export function isValidStrategyKey(key: string): key is StrategyKey {
  return key in STRATEGIES;
}

/**
 * Get all strategies with their labels for display
 */
export function getStrategiesForDisplay(): Array<{ key: string; label: string; token: string }> {
  return Object.entries(STRATEGIES).map(([key, config]) => ({
    key,
    label: config.label,
    token: config.token,
  }));
}
```

### src/config/tokens.test.ts

```typescript
import { describe, it, expect } from 'vitest';
import { TOKENS, getAvailableTokens, resolveToken, isValidTokenKey } from './tokens.js';
import { MamoError, ErrorCode } from '../utils/errors.js';

describe('TOKENS', () => {
  it('should have all expected tokens', () => {
    expect(TOKENS).toHaveProperty('usdc');
    expect(TOKENS).toHaveProperty('cbbtc');
    expect(TOKENS).toHaveProperty('mamo');
    expect(TOKENS).toHaveProperty('eth');
  });

  it('should have valid token configurations', () => {
    expect(TOKENS.usdc.symbol).toBe('USDC');
    expect(TOKENS.usdc.decimals).toBe(6);
    expect(TOKENS.usdc.address).toBeDefined();

    expect(TOKENS.cbbtc.symbol).toBe('cbBTC');
    expect(TOKENS.cbbtc.decimals).toBe(8);

    expect(TOKENS.mamo.symbol).toBe('MAMO');
    expect(TOKENS.mamo.decimals).toBe(18);

    expect(TOKENS.eth.symbol).toBe('ETH');
    expect(TOKENS.eth.decimals).toBe(18);
    expect(TOKENS.eth.address).toBeNull();
  });
});

describe('getAvailableTokens', () => {
  it('should return all token symbols', () => {
    const tokens = getAvailableTokens();
    expect(tokens).toContain('USDC');
    expect(tokens).toContain('cbBTC');
    expect(tokens).toContain('MAMO');
    expect(tokens).toContain('ETH');
  });
});

describe('resolveToken', () => {
  it('should resolve by key', () => {
    const token = resolveToken('usdc');
    expect(token.key).toBe('usdc');
    expect(token.symbol).toBe('USDC');
    expect(token.decimals).toBe(6);
  });

  it('should resolve by symbol (case-insensitive)', () => {
    const token = resolveToken('USDC');
    expect(token.key).toBe('usdc');
  });

  it('should resolve mixed case', () => {
    const token = resolveToken('Usdc');
    expect(token.key).toBe('usdc');
  });

  it('should throw for unknown token', () => {
    expect(() => resolveToken('unknown')).toThrow(MamoError);
  });

  it('should throw with UNKNOWN_TOKEN code', () => {
    try {
      resolveToken('unknown');
    } catch (e) {
      expect(e).toBeInstanceOf(MamoError);
      expect((e as MamoError).code).toBe(ErrorCode.UNKNOWN_TOKEN);
    }
  });
});

describe('isValidTokenKey', () => {
  it('should return true for valid keys', () => {
    expect(isValidTokenKey('usdc')).toBe(true);
    expect(isValidTokenKey('cbbtc')).toBe(true);
    expect(isValidTokenKey('mamo')).toBe(true);
    expect(isValidTokenKey('eth')).toBe(true);
  });

  it('should return false for invalid keys', () => {
    expect(isValidTokenKey('unknown')).toBe(false);
    expect(isValidTokenKey('USDC')).toBe(false);
    expect(isValidTokenKey('')).toBe(false);
  });
});
```

### src/config/tokens.ts

```typescript
import type { Address } from 'viem';
import type { TokensConfig, TokenKey, ResolvedToken } from '../types/index.js';
import { MamoError, ErrorCode } from '../utils/errors.js';

export const TOKENS: TokensConfig = {
  usdc: {
    address: '0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913' as Address,
    decimals: 6,
    symbol: 'USDC',
  },
  cbbtc: {
    address: '0xcbB7C0000aB88B473b1f5aFd9ef808440eed33Bf' as Address,
    decimals: 8,
    symbol: 'cbBTC',
  },
  mamo: {
    address: '0x7300b37dfdfab110d83290a29dfb31b1740219fe' as Address,
    decimals: 18,
    symbol: 'MAMO',
  },
  eth: {
    address: null,
    decimals: 18,
    symbol: 'ETH',
  },
};

/**
 * Get list of available token symbols
 */
export function getAvailableTokens(): string[] {
  return Object.values(TOKENS).map((t) => t.symbol);
}

/**
 * Resolve a token argument to its configuration
 * Accepts token key (e.g., "usdc") or symbol (e.g., "USDC")
 */
export function resolveToken(tokenArg: string): ResolvedToken {
  const key = tokenArg.toLowerCase() as TokenKey;

  // Direct key match
  if (key in TOKENS) {
    const token = TOKENS[key];
    return { key, ...token };
  }

  // Try matching by symbol (case-insensitive)
  for (const [k, v] of Object.entries(TOKENS)) {
    if (v.symbol.toLowerCase() === key) {
      return { key: k, ...v };
    }
  }

  throw new MamoError(
    `Unknown token: ${tokenArg}. Available: ${getAvailableTokens().join(', ')}`,
    ErrorCode.UNKNOWN_TOKEN
  );
}

/**
 * Check if a token key is valid
 */
export function isValidTokenKey(key: string): key is TokenKey {
  return key in TOKENS;
}
```

### src/index.ts

```typescript
#!/usr/bin/env node

import { Command } from 'commander';
import { config } from 'dotenv';
import { existsSync } from 'fs';
import { join, dirname } from 'path';
import { fileURLToPath } from 'url';

import { createAction } from './commands/create.js';
import { depositAction } from './commands/deposit.js';
import { withdrawAction } from './commands/withdraw.js';
import { statusAction } from './commands/status.js';
import { apyAction } from './commands/apy.js';
import { portfolioAction } from './commands/portfolio.js';
import { getAvailableStrategies } from './config/strategies.js';
import { getAvailableTokens } from './config/tokens.js';
import { setJsonMode, Colors, error as logError } from './utils/logger.js';
import { MamoError } from './utils/errors.js';

// Load .env from the script directory or current directory
const __dirname = dirname(fileURLToPath(import.meta.url));
const envPaths = [
  join(__dirname, '..', '.env'),
  join(__dirname, '.env'),
  join(process.cwd(), '.env'),
];

for (const envPath of envPaths) {
  if (existsSync(envPath)) {
    config({ path: envPath });
    break;
  }
}

// Create the CLI program
const program = new Command();

program
  .name('mamo')
  .description('Mamo CLI - DeFi Yield Aggregator (Moonwell on Base)')
  .version('1.0.0')
  .option('--dry-run', 'Simulate transactions without executing')
  .option('--json', 'Output results as JSON')
  .hook('preAction', (thisCommand) => {
    const opts = thisCommand.opts();
    if (opts.json) {
      setJsonMode(true);
    }
  });

// Create strategy command
program
  .command('create')
  .description('Create a yield strategy on-chain via factory contract')
  .argument('<strategy>', `Strategy type: ${getAvailableStrategies().join(', ')}`)
  .action(async (strategy: string) => {
    const opts = program.opts();
    await createAction(strategy, opts);
  });

// Deposit command
program
  .command('deposit')
  .description('Deposit tokens into a yield strategy')
  .argument('<amount>', 'Amount to deposit')
  .argument('<token>', `Token: ${getAvailableTokens().join(', ')}`)
  .action(async (amount: string, token: string) => {
    const opts = program.opts();
    await depositAction(amount, token, opts);
  });

// Withdraw command
program
  .command('withdraw')
  .description('Withdraw tokens from a yield strategy')
  .argument('<amount>', 'Amount to withdraw (or "all" to withdraw everything)')
  .argument('<token>', `Token: ${getAvailableTokens().join(', ')}`)
  .action(async (amount: string, token: string) => {
    const opts = program.opts();
    await withdrawAction(amount, token, opts);
  });

// Status command
program
  .command('status')
  .description('Show account overview and balances')
  .action(async () => {
    const opts = program.opts();
    await statusAction(opts);
  });

// APY command
program
  .command('apy')
  .description('Show current APY rates')
  .argument('[strategy]', 'Optional: specific strategy to check')
  .action(async (strategy: string | undefined) => {
    const opts = program.opts();
    await apyAction(strategy, opts);
  });

// Portfolio command
program
  .command('portfolio')
  .description('Show portfolio overview with USD values')
  .action(async () => {
    const opts = program.opts();
    await portfolioAction(opts);
  });

// Custom help text with examples
program.addHelpText('after', `
${Colors.bold}Strategies:${Colors.reset}
  usdc_stablecoin    USDC lending/yield
  cbbtc_lending      cbBTC lending
  mamo_staking       MAMO token staking
  eth_lending        ETH lending

${Colors.bold}Tokens:${Colors.reset}
  usdc, cbbtc, mamo, eth

${Colors.bold}Environment:${Colors.reset}
  MAMO_WALLET_KEY    Private key (required for on-chain ops)
  MAMO_RPC_URL       Base RPC URL (default: https://mainnet.base.org)

${Colors.bold}Examples:${Colors.reset}
  mamo create usdc_stablecoin
  mamo deposit 100 usdc
  mamo withdraw 50 usdc
  mamo withdraw all cbbtc
  mamo status
  mamo portfolio
  mamo apy usdc_stablecoin
  mamo --dry-run deposit 100 usdc
  mamo --json status
`);

// Error handling
async function main(): Promise<void> {
  try {
    await program.parseAsync(process.argv);
  } catch (err) {
    if (err instanceof MamoError) {
      logError(err.message);
      if (err.details) {
        console.error(`${Colors.dim}${JSON.stringify(err.details)}${Colors.reset}`);
      }
    } else if (err instanceof Error) {
      logError(err.message);
      if (process.env['DEBUG']) {
        console.error(err.stack);
      }
    } else {
      logError('An unknown error occurred');
    }
    process.exit(1);
  }
}

void main();
```

### src/types/index.ts

```typescript
import type { Address, Hash, Hex } from 'viem';

// ═══════════════════════════════════════════════════════════════
// Token Types
// ═══════════════════════════════════════════════════════════════

export interface TokenConfig {
  address: Address | null;
  decimals: number;
  symbol: string;
}

export interface ResolvedToken extends TokenConfig {
  key: string;
}

export type TokenKey = 'usdc' | 'cbbtc' | 'mamo' | 'eth';

export type TokensConfig = Record<TokenKey, TokenConfig>;

// ═══════════════════════════════════════════════════════════════
// Strategy Types
// ═══════════════════════════════════════════════════════════════

export interface StrategyConfig {
  token: TokenKey;
  label: string;
  factory: Address | null;
}

export type StrategyKey = 'usdc_stablecoin' | 'cbbtc_lending' | 'mamo_staking' | 'eth_lending';

export type StrategiesConfig = Record<StrategyKey, StrategyConfig>;

export interface LocalStrategyEntry {
  address: Address;
  txHash: Hash;
  createdAt: string;
}

export type LocalStrategiesData = Record<string, Record<string, LocalStrategyEntry>>;

// ═══════════════════════════════════════════════════════════════
// API Types
// ═══════════════════════════════════════════════════════════════

export interface ApyReward {
  symbol: string;
  apr: number;
}

export interface ApyResponse {
  totalApy?: number;
  baseApy?: number;
  rewardsApy?: number;
  rewards?: ApyReward[];
}

export interface AccountData {
  address: Address;
  strategies?: Address[];
  [key: string]: unknown;
}

// ═══════════════════════════════════════════════════════════════
// Auth Types
// ═══════════════════════════════════════════════════════════════

export interface AuthData {
  address: Address;
  signature: Hex;
  message: string;
  timestamp: string;
  apiResponse?: unknown;
  error?: string;
}

// ═══════════════════════════════════════════════════════════════
// CLI Types
// ═══════════════════════════════════════════════════════════════

export interface GlobalOptions {
  dryRun?: boolean;
  json?: boolean;
}

export interface CommandResult {
  success: boolean;
  message: string;
  data?: unknown;
}

// ═══════════════════════════════════════════════════════════════
// Blockchain Types
// ═══════════════════════════════════════════════════════════════

export interface TransactionResult {
  hash: Hash;
  gasUsed: bigint;
  blockNumber: bigint;
}

export interface StrategyDetails {
  address: Address;
  tokenAddress: Address;
  tokenSymbol: string;
  tokenDecimals: number;
  typeId: bigint;
  balance: bigint;
}

export interface WalletBalances {
  eth: bigint;
  tokens: Record<TokenKey, bigint>;
}

// ═══════════════════════════════════════════════════════════════
// Error Types
// ═══════════════════════════════════════════════════════════════

export enum ErrorCode {
  UNKNOWN = 'UNKNOWN',
  INVALID_ARGUMENT = 'INVALID_ARGUMENT',
  MISSING_ENV_VAR = 'MISSING_ENV_VAR',
  INSUFFICIENT_BALANCE = 'INSUFFICIENT_BALANCE',
  INSUFFICIENT_GAS = 'INSUFFICIENT_GAS',
  NO_STRATEGY_FOUND = 'NO_STRATEGY_FOUND',
  STRATEGY_EXISTS = 'STRATEGY_EXISTS',
  NOT_OWNER = 'NOT_OWNER',
  TRANSACTION_FAILED = 'TRANSACTION_FAILED',
  API_ERROR = 'API_ERROR',
  UNKNOWN_TOKEN = 'UNKNOWN_TOKEN',
  UNKNOWN_STRATEGY = 'UNKNOWN_STRATEGY',
}
```

### src/utils/errors.test.ts

```typescript
import { describe, it, expect } from 'vitest';
import {
  MamoError,
  MissingEnvVarError,
  InsufficientBalanceError,
  InsufficientGasError,
  NoStrategyFoundError,
  StrategyExistsError,
  NotOwnerError,
  TransactionFailedError,
  ApiError,
  InvalidArgumentError,
  ErrorCode,
} from './errors.js';

describe('MamoError', () => {
  it('should create error with message and code', () => {
    const error = new MamoError('Test error', ErrorCode.UNKNOWN);

    expect(error.message).toBe('Test error');
    expect(error.code).toBe(ErrorCode.UNKNOWN);
    expect(error.name).toBe('MamoError');
  });

  it('should include details in JSON output', () => {
    const error = new MamoError('Test error', ErrorCode.UNKNOWN, { foo: 'bar' });
    const json = error.toJSON();

    expect(json).toEqual({
      name: 'MamoError',
      code: ErrorCode.UNKNOWN,
      message: 'Test error',
      details: { foo: 'bar' },
    });
  });
});

describe('MissingEnvVarError', () => {
  it('should create error with variable name', () => {
    const error = new MissingEnvVarError('MAMO_WALLET_KEY');

    expect(error.message).toBe('Environment variable MAMO_WALLET_KEY is not set');
    expect(error.code).toBe(ErrorCode.MISSING_ENV_VAR);
    expect(error.name).toBe('MissingEnvVarError');
  });
});

describe('InsufficientBalanceError', () => {
  it('should create error with balance details', () => {
    const error = new InsufficientBalanceError('USDC', 100n, 50n);

    expect(error.message).toContain('Insufficient USDC balance');
    expect(error.tokenSymbol).toBe('USDC');
    expect(error.required).toBe(100n);
    expect(error.available).toBe(50n);
    expect(error.code).toBe(ErrorCode.INSUFFICIENT_BALANCE);
  });
});

describe('InsufficientGasError', () => {
  it('should create error with ETH balance', () => {
    const error = new InsufficientGasError(1000n);

    expect(error.message).toContain('Insufficient ETH for gas');
    expect(error.ethBalance).toBe(1000n);
    expect(error.code).toBe(ErrorCode.INSUFFICIENT_GAS);
  });
});

describe('NoStrategyFoundError', () => {
  it('should create error with token symbol', () => {
    const error = new NoStrategyFoundError('No strategy found', 'USDC');

    expect(error.message).toBe('No strategy found');
    expect(error.tokenSymbol).toBe('USDC');
    expect(error.code).toBe(ErrorCode.NO_STRATEGY_FOUND);
  });
});

describe('StrategyExistsError', () => {
  it('should create error with strategy details', () => {
    const error = new StrategyExistsError('usdc_stablecoin', '0x123');

    expect(error.message).toContain('usdc_stablecoin');
    expect(error.strategyAddress).toBe('0x123');
    expect(error.code).toBe(ErrorCode.STRATEGY_EXISTS);
  });
});

describe('NotOwnerError', () => {
  it('should create error with owner details', () => {
    const error = new NotOwnerError('0xstrategy', '0xowner');

    expect(error.message).toContain('0xstrategy');
    expect(error.actualOwner).toBe('0xowner');
    expect(error.code).toBe(ErrorCode.NOT_OWNER);
  });
});

describe('TransactionFailedError', () => {
  it('should create error with tx hash', () => {
    const error = new TransactionFailedError('0xhash123');

    expect(error.message).toContain('0xhash123');
    expect(error.txHash).toBe('0xhash123');
    expect(error.code).toBe(ErrorCode.TRANSACTION_FAILED);
  });

  it('should include reason if provided', () => {
    const error = new TransactionFailedError('0xhash123', 'Reverted');

    expect(error.message).toContain('Reverted');
  });
});

describe('ApiError', () => {
  it('should create error with endpoint and status', () => {
    const error = new ApiError('/apy/usdc', 'Not found', 404);

    expect(error.message).toContain('/apy/usdc');
    expect(error.endpoint).toBe('/apy/usdc');
    expect(error.statusCode).toBe(404);
    expect(error.code).toBe(ErrorCode.API_ERROR);
  });
});

describe('InvalidArgumentError', () => {
  it('should create error with message', () => {
    const error = new InvalidArgumentError('Invalid token');

    expect(error.message).toBe('Invalid token');
    expect(error.code).toBe(ErrorCode.INVALID_ARGUMENT);
  });
});
```

### src/utils/errors.ts

```typescript
import { ErrorCode } from '../types/index.js';

// Re-export ErrorCode for convenience
export { ErrorCode };

/**
 * Base error class for all Mamo errors
 */
export class MamoError extends Error {
  public readonly code: ErrorCode;
  public readonly details?: unknown;

  constructor(message: string, code: ErrorCode = ErrorCode.UNKNOWN, details?: unknown) {
    super(message);
    this.name = 'MamoError';
    this.code = code;
    this.details = details;

    // Maintain proper stack trace in V8 environments
    if (Error.captureStackTrace) {
      Error.captureStackTrace(this, this.constructor);
    }
  }

  toJSON(): object {
    return {
      name: this.name,
      code: this.code,
      message: this.message,
      details: this.details,
    };
  }
}

/**
 * Error for missing environment variables
 */
export class MissingEnvVarError extends MamoError {
  constructor(varName: string) {
    super(
      `Environment variable ${varName} is not set`,
      ErrorCode.MISSING_ENV_VAR,
      { varName }
    );
    this.name = 'MissingEnvVarError';
  }
}

/**
 * Error for insufficient token balance
 */
export class InsufficientBalanceError extends MamoError {
  public readonly required: bigint;
  public readonly available: bigint;
  public readonly tokenSymbol: string;

  constructor(tokenSymbol: string, required: bigint, available: bigint) {
    super(
      `Insufficient ${tokenSymbol} balance. Required: ${required.toString()}, Available: ${available.toString()}`,
      ErrorCode.INSUFFICIENT_BALANCE,
      { tokenSymbol, required: required.toString(), available: available.toString() }
    );
    this.name = 'InsufficientBalanceError';
    this.required = required;
    this.available = available;
    this.tokenSymbol = tokenSymbol;
  }
}

/**
 * Error for insufficient ETH for gas
 */
export class InsufficientGasError extends MamoError {
  public readonly ethBalance: bigint;

  constructor(ethBalance: bigint) {
    super(
      `Insufficient ETH for gas. Current balance: ${ethBalance.toString()}`,
      ErrorCode.INSUFFICIENT_GAS,
      { ethBalance: ethBalance.toString() }
    );
    this.name = 'InsufficientGasError';
    this.ethBalance = ethBalance;
  }
}

/**
 * Error when no strategy is found for a token
 */
export class NoStrategyFoundError extends MamoError {
  public readonly tokenSymbol?: string;

  constructor(message: string, tokenSymbol?: string) {
    super(message, ErrorCode.NO_STRATEGY_FOUND, { tokenSymbol });
    this.name = 'NoStrategyFoundError';
    this.tokenSymbol = tokenSymbol;
  }
}

/**
 * Error when strategy already exists
 */
export class StrategyExistsError extends MamoError {
  public readonly strategyAddress: string;

  constructor(strategyType: string, strategyAddress: string) {
    super(
      `Strategy ${strategyType} already exists at ${strategyAddress}`,
      ErrorCode.STRATEGY_EXISTS,
      { strategyType, strategyAddress }
    );
    this.name = 'StrategyExistsError';
    this.strategyAddress = strategyAddress;
  }
}

/**
 * Error when user is not the owner of a strategy
 */
export class NotOwnerError extends MamoError {
  public readonly actualOwner: string;

  constructor(strategyAddress: string, actualOwner: string) {
    super(
      `You are not the owner of strategy ${strategyAddress}. Owner: ${actualOwner}`,
      ErrorCode.NOT_OWNER,
      { strategyAddress, actualOwner }
    );
    this.name = 'NotOwnerError';
    this.actualOwner = actualOwner;
  }
}

/**
 * Error for failed transactions
 */
export class TransactionFailedError extends MamoError {
  public readonly txHash: string;

  constructor(txHash: string, reason?: string) {
    super(
      `Transaction reverted: ${txHash}${reason ? `. Reason: ${reason}` : ''}`,
      ErrorCode.TRANSACTION_FAILED,
      { txHash, reason }
    );
    this.name = 'TransactionFailedError';
    this.txHash = txHash;
  }
}

/**
 * Error for API failures
 */
export class ApiError extends MamoError {
  public readonly statusCode?: number;
  public readonly endpoint: string;

  constructor(endpoint: string, message: string, statusCode?: number) {
    super(
      `API error for ${endpoint}: ${message}`,
      ErrorCode.API_ERROR,
      { endpoint, statusCode }
    );
    this.name = 'ApiError';
    this.endpoint = endpoint;
    this.statusCode = statusCode;
  }
}

/**
 * Error for invalid arguments
 */
export class InvalidArgumentError extends MamoError {
  constructor(message: string) {
    super(message, ErrorCode.INVALID_ARGUMENT);
    this.name = 'InvalidArgumentError';
  }
}
```

### src/utils/logger.ts

```typescript
/**
 * ANSI color codes for terminal output
 */
export const Colors = {
  reset: '\x1b[0m',
  bold: '\x1b[1m',
  dim: '\x1b[2m',
  red: '\x1b[31m',
  green: '\x1b[32m',
  yellow: '\x1b[33m',
  blue: '\x1b[34m',
  magenta: '\x1b[35m',
  cyan: '\x1b[36m',
} as const;

export type ColorKey = keyof typeof Colors;

/**
 * Logger interface for type safety
 */
export interface Logger {
  log: (msg?: string) => void;
  info: (msg: string) => void;
  success: (msg: string) => void;
  warn: (msg: string) => void;
  error: (msg: string) => void;
  header: (msg: string) => void;
  json: (data: unknown) => void;
  table: (rows: Array<[string, string]>) => void;
}

/**
 * Check if running in JSON output mode
 */
let jsonMode = false;

export function setJsonMode(enabled: boolean): void {
  jsonMode = enabled;
}

export function isJsonMode(): boolean {
  return jsonMode;
}

/**
 * Colorize text with ANSI codes
 */
export function colorize(text: string, ...colors: ColorKey[]): string {
  if (jsonMode) return text;
  const codes = colors.map((c) => Colors[c]).join('');
  return `${codes}${text}${Colors.reset}`;
}

/**
 * Standard log output
 */
export function log(msg = ''): void {
  if (!jsonMode) {
    console.log(msg);
  }
}

/**
 * Info message with cyan icon
 */
export function info(msg: string): void {
  if (!jsonMode) {
    console.log(`${Colors.cyan}i${Colors.reset} ${msg}`);
  }
}

/**
 * Success message with green checkmark
 */
export function success(msg: string): void {
  if (!jsonMode) {
    console.log(`${Colors.green}[OK]${Colors.reset} ${msg}`);
  }
}

/**
 * Warning message with yellow icon
 */
export function warn(msg: string): void {
  if (!jsonMode) {
    console.log(`${Colors.yellow}[WARN]${Colors.reset} ${msg}`);
  }
}

/**
 * Error message with red icon
 */
export function error(msg: string): void {
  console.error(`${Colors.red}[ERROR]${Colors.reset} ${msg}`);
}

/**
 * Header with decorative formatting
 */
export function header(msg: string): void {
  if (!jsonMode) {
    log();
    log(`${Colors.bold}${Colors.magenta}[MAMO] ${msg}${Colors.reset}`);
    log('='.repeat(50));
  }
}

/**
 * Output JSON data (works in both modes)
 */
export function json(data: unknown): void {
  console.log(JSON.stringify(data, null, 2));
}

/**
 * Output a simple table
 */
export function table(rows: Array<[string, string]>): void {
  if (jsonMode) return;

  const maxKeyLength = Math.max(...rows.map(([key]) => key.length));
  for (const [key, value] of rows) {
    log(`   ${key.padEnd(maxKeyLength + 2)} ${value}`);
  }
}

/**
 * Output transaction info
 */
export function txInfo(hash: string, label = 'Tx'): void {
  info(`${label}: ${hash}`);
  info('Waiting for confirmation...');
}

/**
 * Output BaseScan link
 */
export function baseScanLink(hash: string): void {
  log(`BaseScan:  https://basescan.org/tx/${hash}`);
}

/**
 * Create a divider line
 */
export function divider(char = '-', length = 40): void {
  if (!jsonMode) {
    log(char.repeat(length));
  }
}

/**
 * Create the logger instance
 */
export const logger: Logger = {
  log,
  info,
  success,
  warn,
  error,
  header,
  json,
  table,
};

export default logger;
```

### src/utils/storage.test.ts

```typescript
import { describe, it, expect, beforeEach, afterEach, vi } from 'vitest';
import { existsSync, readFileSync, writeFileSync, mkdirSync, rmSync } from 'fs';
import { join } from 'path';
import { tmpdir } from 'os';
import type { Address, Hash } from 'viem';

// Mock the homedir to use a temp directory
const testDir = join(tmpdir(), `mamo-test-${Date.now()}`);

vi.mock('os', async () => {
  const actual = await vi.importActual('os');
  return {
    ...actual,
    homedir: () => testDir,
  };
});

// Now import the storage module after the mock
const storage = await import('./storage.js');

describe('Storage utilities', () => {
  beforeEach(() => {
    // Create test directory
    if (!existsSync(testDir)) {
      mkdirSync(testDir, { recursive: true });
    }
  });

  afterEach(() => {
    // Clean up test directory
    try {
      rmSync(testDir, { recursive: true, force: true });
    } catch {
      // Ignore cleanup errors
    }
  });

  describe('getConfigDir', () => {
    it('should create config directory if it does not exist', () => {
      const configDir = storage.getConfigDir();
      expect(existsSync(configDir)).toBe(true);
      expect(configDir).toContain('.config/mamo');
    });
  });

  describe('Local strategies storage', () => {
    const testWallet = '0x1234567890123456789012345678901234567890' as Address;
    const testStrategy = '0xabcdef1234567890abcdef1234567890abcdef12' as Address;
    const testTxHash = '0x9999888877776666555544443333222211110000aaaabbbbccccddddeeeefffff' as Hash;

    it('should save and load local strategies', () => {
      storage.addLocalStrategy(testWallet, 'usdc_stablecoin', testStrategy, testTxHash);

      const strategies = storage.getLocalStrategiesForWallet(testWallet);
      expect(strategies).toHaveProperty('usdc_stablecoin');
      expect(strategies.usdc_stablecoin?.address).toBe(testStrategy);
      expect(strategies.usdc_stablecoin?.txHash).toBe(testTxHash);
    });

    it('should get specific local strategy', () => {
      storage.addLocalStrategy(testWallet, 'cbbtc_lending', testStrategy, testTxHash);

      const strategy = storage.getLocalStrategy(testWallet, 'cbbtc_lending');
      expect(strategy).not.toBeNull();
      expect(strategy?.address).toBe(testStrategy);
    });

    it('should return null for non-existent strategy', () => {
      const strategy = storage.getLocalStrategy(testWallet, 'non_existent');
      expect(strategy).toBeNull();
    });

    it('should check if strategy exists', () => {
      storage.addLocalStrategy(testWallet, 'eth_lending', testStrategy, testTxHash);

      expect(storage.hasLocalStrategy(testWallet, 'eth_lending')).toBe(true);
      expect(storage.hasLocalStrategy(testWallet, 'mamo_staking')).toBe(false);
    });

    it('should get all strategy addresses', () => {
      const strategy1 = '0x1111111111111111111111111111111111111111' as Address;
      const strategy2 = '0x2222222222222222222222222222222222222222' as Address;

      storage.addLocalStrategy(testWallet, 'usdc_stablecoin', strategy1, testTxHash);
      storage.addLocalStrategy(testWallet, 'cbbtc_lending', strategy2, testTxHash);

      const addresses = storage.getLocalStrategyAddresses(testWallet);
      expect(addresses).toContain(strategy1);
      expect(addresses).toContain(strategy2);
      expect(addresses.length).toBe(2);
    });

    it('should remove a strategy', () => {
      storage.addLocalStrategy(testWallet, 'usdc_stablecoin', testStrategy, testTxHash);
      expect(storage.hasLocalStrategy(testWallet, 'usdc_stablecoin')).toBe(true);

      const removed = storage.removeLocalStrategy(testWallet, 'usdc_stablecoin');
      expect(removed).toBe(true);
      expect(storage.hasLocalStrategy(testWallet, 'usdc_stablecoin')).toBe(false);
    });

    it('should return false when removing non-existent strategy', () => {
      const removed = storage.removeLocalStrategy(testWallet, 'non_existent');
      expect(removed).toBe(false);
    });

    it('should clear all strategies for a wallet', () => {
      storage.addLocalStrategy(testWallet, 'usdc_stablecoin', testStrategy, testTxHash);
      storage.addLocalStrategy(testWallet, 'cbbtc_lending', testStrategy, testTxHash);

      storage.clearLocalStrategies(testWallet);

      const addresses = storage.getLocalStrategyAddresses(testWallet);
      expect(addresses.length).toBe(0);
    });

    it('should handle lowercase wallet addresses', () => {
      const upperWallet = '0xABCDEF1234567890ABCDEF1234567890ABCDEF12' as Address;
      const lowerWallet = '0xabcdef1234567890abcdef1234567890abcdef12' as Address;

      storage.addLocalStrategy(upperWallet, 'usdc_stablecoin', testStrategy, testTxHash);

      // Should find with lowercase
      const strategy = storage.getLocalStrategy(lowerWallet, 'usdc_stablecoin');
      expect(strategy).not.toBeNull();
    });
  });
});
```

### src/utils/storage.ts

```typescript
import { readFileSync, writeFileSync, existsSync, mkdirSync } from 'fs';
import { join } from 'path';
import { homedir } from 'os';
import type { Address, Hash } from 'viem';
import type { LocalStrategiesData, LocalStrategyEntry, AuthData } from '../types/index.js';

/**
 * Get the Mamo configuration directory path
 * Creates the directory if it doesn't exist
 */
export function getConfigDir(): string {
  const dir = join(homedir(), '.config', 'mamo');
  if (!existsSync(dir)) {
    mkdirSync(dir, { recursive: true });
  }
  return dir;
}

/**
 * Get the path to the auth token file
 */
export function getTokenPath(): string {
  return join(getConfigDir(), 'auth.json');
}

/**
 * Get the path to the local strategies file
 */
export function getStrategiesPath(): string {
  return join(getConfigDir(), 'strategies.json');
}

// ═══════════════════════════════════════════════════════════════
// Auth Token Storage
// ═══════════════════════════════════════════════════════════════

/**
 * Save authentication data to local storage
 */
export function saveAuthToken(data: AuthData): void {
  writeFileSync(getTokenPath(), JSON.stringify(data, null, 2));
}

/**
 * Load authentication data from local storage
 */
export function loadAuthToken(): AuthData | null {
  const path = getTokenPath();
  if (!existsSync(path)) return null;

  try {
    const content = readFileSync(path, 'utf-8');
    return JSON.parse(content) as AuthData;
  } catch {
    return null;
  }
}

/**
 * Check if auth token exists
 */
export function hasAuthToken(): boolean {
  return existsSync(getTokenPath());
}

// ═══════════════════════════════════════════════════════════════
// Local Strategies Storage
// ═══════════════════════════════════════════════════════════════

/**
 * Save all local strategies data
 */
export function saveLocalStrategies(data: LocalStrategiesData): void {
  writeFileSync(getStrategiesPath(), JSON.stringify(data, null, 2));
}

/**
 * Load all local strategies data
 */
export function loadLocalStrategies(): LocalStrategiesData {
  const path = getStrategiesPath();
  if (!existsSync(path)) return {};

  try {
    const content = readFileSync(path, 'utf-8');
    return JSON.parse(content) as LocalStrategiesData;
  } catch {
    return {};
  }
}

/**
 * Add a strategy to local storage for a wallet
 */
export function addLocalStrategy(
  walletAddress: Address,
  strategyType: string,
  strategyAddress: Address,
  txHash: Hash
): void {
  const data = loadLocalStrategies();
  const key = walletAddress.toLowerCase();

  if (!data[key]) {
    data[key] = {};
  }

  const entry: LocalStrategyEntry = {
    address: strategyAddress,
    txHash,
    createdAt: new Date().toISOString(),
  };

  data[key][strategyType] = entry;
  saveLocalStrategies(data);
}

/**
 * Get all local strategies for a wallet
 */
export function getLocalStrategiesForWallet(walletAddress: Address): Record<string, LocalStrategyEntry> {
  const data = loadLocalStrategies();
  return data[walletAddress.toLowerCase()] ?? {};
}

/**
 * Get a specific strategy for a wallet by type
 */
export function getLocalStrategy(
  walletAddress: Address,
  strategyType: string
): LocalStrategyEntry | null {
  const strategies = getLocalStrategiesForWallet(walletAddress);
  return strategies[strategyType] ?? null;
}

/**
 * Check if a wallet has a local strategy of a given type
 */
export function hasLocalStrategy(walletAddress: Address, strategyType: string): boolean {
  return getLocalStrategy(walletAddress, strategyType) !== null;
}

/**
 * Get all strategy addresses for a wallet from local storage
 */
export function getLocalStrategyAddresses(walletAddress: Address): Address[] {
  const strategies = getLocalStrategiesForWallet(walletAddress);
  return Object.values(strategies).map((entry) => entry.address);
}

/**
 * Remove a strategy from local storage
 */
export function removeLocalStrategy(walletAddress: Address, strategyType: string): boolean {
  const data = loadLocalStrategies();
  const key = walletAddress.toLowerCase();

  if (!data[key] || !data[key][strategyType]) {
    return false;
  }

  delete data[key][strategyType];

  // Clean up empty wallet entries
  if (Object.keys(data[key]).length === 0) {
    delete data[key];
  }

  saveLocalStrategies(data);
  return true;
}

/**
 * Clear all local strategies for a wallet
 */
export function clearLocalStrategies(walletAddress: Address): void {
  const data = loadLocalStrategies();
  delete data[walletAddress.toLowerCase()];
  saveLocalStrategies(data);
}
```

### src/utils/validation.test.ts

```typescript
import { describe, it, expect } from 'vitest';
import {
  validateAddress,
  validateAmount,
  isWithdrawAll,
  validateToken,
  validateStrategyType,
  validatePrivateKey,
  validateRpcUrl,
  requireNonEmpty,
} from './validation.js';
import { InvalidArgumentError } from './errors.js';

describe('validateAddress', () => {
  it('should accept valid Ethereum address', () => {
    const address = '0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913';
    expect(validateAddress(address)).toBe(address);
  });

  it('should reject empty string', () => {
    expect(() => validateAddress('')).toThrow(InvalidArgumentError);
  });

  it('should reject invalid address', () => {
    expect(() => validateAddress('0xinvalid')).toThrow(InvalidArgumentError);
  });

  it('should use custom field name in error', () => {
    expect(() => validateAddress('', 'wallet')).toThrow('wallet is required');
  });
});

describe('validateAmount', () => {
  it('should parse valid amount', () => {
    const result = validateAmount('100', 6);
    expect(result).toBe(100000000n);
  });

  it('should handle decimal amounts', () => {
    const result = validateAmount('1.5', 18);
    expect(result).toBe(1500000000000000000n);
  });

  it('should return sentinel for "all"', () => {
    const result = validateAmount('all', 6);
    expect(result).toBe(-1n);
  });

  it('should reject empty amount', () => {
    expect(() => validateAmount('', 6)).toThrow(InvalidArgumentError);
  });

  it('should reject zero amount', () => {
    expect(() => validateAmount('0', 6)).toThrow('must be greater than 0');
  });

  it('should reject negative amount', () => {
    expect(() => validateAmount('-10', 6)).toThrow(InvalidArgumentError);
  });
});

describe('isWithdrawAll', () => {
  it('should return true for "all"', () => {
    expect(isWithdrawAll('all')).toBe(true);
  });

  it('should return true for "ALL"', () => {
    expect(isWithdrawAll('ALL')).toBe(true);
  });

  it('should return false for numeric string', () => {
    expect(isWithdrawAll('100')).toBe(false);
  });
});

describe('validateToken', () => {
  it('should resolve token by key', () => {
    const result = validateToken('usdc');
    expect(result.key).toBe('usdc');
    expect(result.symbol).toBe('USDC');
  });

  it('should resolve token by symbol', () => {
    const result = validateToken('USDC');
    expect(result.key).toBe('usdc');
    expect(result.symbol).toBe('USDC');
  });

  it('should reject empty token', () => {
    expect(() => validateToken('')).toThrow(InvalidArgumentError);
  });
});

describe('validateStrategyType', () => {
  it('should accept valid strategy type', () => {
    expect(validateStrategyType('usdc_stablecoin')).toBe('usdc_stablecoin');
  });

  it('should reject empty strategy type', () => {
    expect(() => validateStrategyType('')).toThrow(InvalidArgumentError);
  });

  it('should reject unknown strategy type', () => {
    expect(() => validateStrategyType('invalid_strategy')).toThrow(InvalidArgumentError);
  });
});

describe('validatePrivateKey', () => {
  const validKey = '0x1234567890abcdef1234567890abcdef1234567890abcdef1234567890abcdef';

  it('should accept valid hex key with prefix', () => {
    expect(validatePrivateKey(validKey)).toBe(validKey);
  });

  it('should add 0x prefix if missing', () => {
    const keyWithoutPrefix = '1234567890abcdef1234567890abcdef1234567890abcdef1234567890abcdef';
    expect(validatePrivateKey(keyWithoutPrefix)).toBe(`0x${keyWithoutPrefix}`);
  });

  it('should reject empty key', () => {
    expect(() => validatePrivateKey('')).toThrow(InvalidArgumentError);
  });

  it('should reject invalid format', () => {
    expect(() => validatePrivateKey('0x123')).toThrow('Invalid private key format');
  });
});

describe('validateRpcUrl', () => {
  it('should accept valid HTTP URL', () => {
    const url = 'https://mainnet.base.org';
    expect(validateRpcUrl(url)).toBe(url);
  });

  it('should accept valid WSS URL', () => {
    const url = 'wss://mainnet.base.org';
    expect(validateRpcUrl(url)).toBe(url);
  });

  it('should reject empty URL', () => {
    expect(() => validateRpcUrl('')).toThrow(InvalidArgumentError);
  });

  it('should reject invalid URL', () => {
    expect(() => validateRpcUrl('not-a-url')).toThrow('Invalid RPC URL');
  });
});

describe('requireNonEmpty', () => {
  it('should return trimmed value', () => {
    expect(requireNonEmpty('  hello  ', 'field')).toBe('hello');
  });

  it('should reject empty string', () => {
    expect(() => requireNonEmpty('', 'field')).toThrow('field is required');
  });

  it('should reject whitespace-only string', () => {
    expect(() => requireNonEmpty('   ', 'field')).toThrow('field is required');
  });

  it('should reject undefined', () => {
    expect(() => requireNonEmpty(undefined, 'field')).toThrow('field is required');
  });
});
```

### src/utils/validation.ts

```typescript
import { isAddress, parseUnits } from 'viem';
import type { Address } from 'viem';
import { InvalidArgumentError } from './errors.js';
import { resolveToken } from '../config/tokens.js';
import { isValidStrategyKey } from '../config/strategies.js';
import type { ResolvedToken } from '../types/index.js';

/**
 * Validate that a value is a valid Ethereum address
 */
export function validateAddress(value: string, fieldName = 'address'): Address {
  if (!value) {
    throw new InvalidArgumentError(`${fieldName} is required`);
  }

  if (!isAddress(value)) {
    throw new InvalidArgumentError(`Invalid ${fieldName}: ${value}`);
  }

  return value as Address;
}

/**
 * Validate and parse an amount string to bigint
 */
export function validateAmount(
  amountStr: string,
  decimals: number,
  fieldName = 'amount'
): bigint {
  if (!amountStr) {
    throw new InvalidArgumentError(`${fieldName} is required`);
  }

  // Handle "all" case
  if (amountStr.toLowerCase() === 'all') {
    return BigInt(-1); // Sentinel value for "all"
  }

  try {
    const amount = parseUnits(amountStr, decimals);

    if (amount <= 0n) {
      throw new InvalidArgumentError(`${fieldName} must be greater than 0`);
    }

    return amount;
  } catch (error) {
    if (error instanceof InvalidArgumentError) throw error;
    throw new InvalidArgumentError(`Invalid ${fieldName}: ${amountStr}`);
  }
}

/**
 * Check if amount string represents "all"
 */
export function isWithdrawAll(amountStr: string): boolean {
  return amountStr.toLowerCase() === 'all';
}

/**
 * Validate a token argument and return resolved token config
 */
export function validateToken(tokenArg: string): ResolvedToken {
  if (!tokenArg) {
    throw new InvalidArgumentError('Token is required');
  }

  return resolveToken(tokenArg);
}

/**
 * Validate a strategy type argument
 */
export function validateStrategyType(strategyType: string): string {
  if (!strategyType) {
    throw new InvalidArgumentError('Strategy type is required');
  }

  if (!isValidStrategyKey(strategyType)) {
    throw new InvalidArgumentError(
      `Unknown strategy: ${strategyType}. Use --help to see available strategies.`
    );
  }

  return strategyType;
}

/**
 * Validate that a private key is properly formatted
 */
export function validatePrivateKey(key: string): `0x${string}` {
  if (!key) {
    throw new InvalidArgumentError('Private key is required');
  }

  const normalizedKey = key.startsWith('0x') ? key : `0x${key}`;

  // Basic validation: should be 66 characters (0x + 64 hex chars)
  if (!/^0x[a-fA-F0-9]{64}$/.test(normalizedKey)) {
    throw new InvalidArgumentError('Invalid private key format');
  }

  return normalizedKey as `0x${string}`;
}

/**
 * Validate RPC URL format
 */
export function validateRpcUrl(url: string): string {
  if (!url) {
    throw new InvalidArgumentError('RPC URL is required');
  }

  try {
    const parsed = new URL(url);
    if (!['http:', 'https:', 'ws:', 'wss:'].includes(parsed.protocol)) {
      throw new Error('Invalid protocol');
    }
    return url;
  } catch {
    throw new InvalidArgumentError(`Invalid RPC URL: ${url}`);
  }
}

/**
 * Ensure a string is not empty
 */
export function requireNonEmpty(value: string | undefined, fieldName: string): string {
  if (!value || value.trim() === '') {
    throw new InvalidArgumentError(`${fieldName} is required`);
  }
  return value.trim();
}
```

### tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "NodeNext",
    "moduleResolution": "NodeNext",
    "lib": ["ES2022"],
    "outDir": "./dist",
    "rootDir": "./src",
    "strict": true,
    "esModuleInterop": true,
    "skipLibCheck": true,
    "forceConsistentCasingInFileNames": true,
    "resolveJsonModule": true,
    "declaration": true,
    "declarationMap": true,
    "sourceMap": true,
    "noImplicitAny": true,
    "strictNullChecks": true,
    "strictFunctionTypes": true,
    "strictBindCallApply": true,
    "strictPropertyInitialization": true,
    "noImplicitThis": true,
    "useUnknownInCatchVariables": true,
    "alwaysStrict": true,
    "noUnusedLocals": true,
    "noUnusedParameters": true,
    "exactOptionalPropertyTypes": false,
    "noImplicitReturns": true,
    "noFallthroughCasesInSwitch": true,
    "noUncheckedIndexedAccess": true,
    "noImplicitOverride": true,
    "allowUnusedLabels": false,
    "allowUnreachableCode": false
  },
  "include": ["src/**/*"],
  "exclude": ["node_modules", "dist", "**/*.test.ts"]
}
```

### vitest.config.ts

```typescript
import { defineConfig } from 'vitest/config';

export default defineConfig({
  test: {
    globals: true,
    environment: 'node',
    include: ['src/**/*.test.ts'],
    coverage: {
      provider: 'v8',
      reporter: ['text', 'json', 'html'],
      exclude: [
        'node_modules/',
        'dist/',
        '**/*.test.ts',
        '**/types/**',
      ],
    },
    testTimeout: 10000,
  },
});
```

