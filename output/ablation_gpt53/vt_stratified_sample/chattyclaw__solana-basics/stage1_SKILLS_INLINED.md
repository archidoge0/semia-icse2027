---
name: solana-skill
description: Interact with Solana blockchain via Helius APIs. Create/manage wallets, check balances (SOL + tokens), send transactions, swap tokens via Jupiter, and monitor addresses. Use for any Solana blockchain operation, crypto wallet management, token transfers, DeFi swaps, or portfolio tracking.
---

# Solana Skill

Comprehensive Solana blockchain interaction using Helius infrastructure.

## Prerequisites

1. **Helius API Key** — Get free at https://dashboard.helius.dev/signup
2. Store key in `~/.config/solana-skill/config.json`:
```json
{
  "heliusApiKey": "your-api-key",
  "network": "mainnet-beta"
}
```

## Core Capabilities

### Wallet Management
- Create new wallets (keypair generation)
- Import existing wallets (private key or seed phrase)
- List managed wallets
- Secure key storage (encrypted at rest)

### Balance & Assets
- Check SOL balance
- Get all token balances (SPL tokens)
- View NFTs and compressed NFTs
- Portfolio valuation (via DAS API)

### Transactions
- Send SOL
- Send SPL tokens
- Transaction history (enhanced, human-readable)
- Priority fee estimation

### Swaps (Jupiter)
- Get swap quotes
- Execute token swaps
- Slippage protection

### Monitoring
- Watch addresses for activity
- Transaction notifications

## Quick Reference

### Check Balance
```typescript
import { createHelius } from 'helius-sdk';

const helius = createHelius({ apiKey: 'YOUR_KEY' });
const assets = await helius.getAssetsByOwner({
  ownerAddress: 'WALLET_ADDRESS',
  displayOptions: {
    showFungible: true,
    showNativeBalance: true
  }
});
```

### Send SOL
```typescript
import { Connection, Keypair, SystemProgram, Transaction, sendAndConfirmTransaction, LAMPORTS_PER_SOL } from '@solana/web3.js';

const connection = new Connection('https://mainnet.helius-rpc.com/?api-key=YOUR_KEY');
const tx = new Transaction().add(
  SystemProgram.transfer({
    fromPubkey: sender.publicKey,
    toPubkey: recipientPubkey,
    lamports: amount * LAMPORTS_PER_SOL
  })
);
await sendAndConfirmTransaction(connection, tx, [sender]);
```

### Jupiter Swap
```typescript
// 1. Get quote
const quote = await fetch(`https://api.jup.ag/swap/v1/quote?inputMint=${inputMint}&outputMint=${outputMint}&amount=${amount}`);

// 2. Build swap transaction
const swap = await fetch('https://api.jup.ag/swap/v1/swap', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    quoteResponse: await quote.json(),
    userPublicKey: wallet.publicKey.toString()
  })
});

// 3. Sign and send
```

## API Endpoints

| Service | Base URL |
|---------|----------|
| Helius RPC | `https://mainnet.helius-rpc.com/?api-key=KEY` |
| Helius Sender | `https://sender.helius-rpc.com/fast` |
| Jupiter Quote | `https://api.jup.ag/swap/v1/quote` |
| Jupiter Swap | `https://api.jup.ag/swap/v1/swap` |

## Security

**Critical rules:**
- Never log or display private keys
- Use encrypted storage for keys
- Validate all addresses before transactions
- Set reasonable slippage limits (default: 1%)
- Always confirm large transactions with user

See [references/security.md](references/security.md) for detailed security practices.

## Detailed References

- [references/helius-api.md](references/helius-api.md) — Full Helius API reference
- [references/security.md](references/security.md) — Wallet security best practices
- [references/jupiter.md](references/jupiter.md) — Jupiter swap integration

## Common Token Addresses

| Token | Mint Address |
|-------|-------------|
| SOL | `So11111111111111111111111111111111111111112` (wrapped) |
| USDC | `EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v` |
| USDT | `Es9vMFrzaCERmJfrF4H2FYD4KCoNkY11McCe8BenwNYB` |
| BONK | `DezXAZ8z7PnrnRJjz3wXBoRgixCa6xjnB7YaB1pPB263` |

## Error Handling

Common errors and solutions:
- **Insufficient SOL**: Need SOL for rent + transaction fees
- **Token account not found**: Create ATA before sending tokens
- **Transaction too large**: Reduce instructions or use address lookup tables
- **Blockhash expired**: Retry with fresh blockhash

## [Additional Markdown]

### references/helius-api.md

# Helius API Reference

Complete reference for Helius Solana APIs.

## Authentication

All requests require API key:
```
https://mainnet.helius-rpc.com/?api-key=YOUR_API_KEY
```

Or via header:
```
Authorization: Bearer YOUR_API_KEY
```

## Rate Limits (Free Tier)

| Endpoint Type | Limit |
|--------------|-------|
| RPC requests | 10/sec |
| DAS requests | 2/sec |
| sendTransaction | 1/sec |

## DAS API (Digital Asset Standard)

### getAssetsByOwner
Get all assets (tokens, NFTs) owned by an address.

```typescript
const response = await fetch(RPC_URL, {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    jsonrpc: '2.0',
    id: 'req-1',
    method: 'getAssetsByOwner',
    params: {
      ownerAddress: 'ADDRESS',
      page: 1,
      limit: 1000,
      displayOptions: {
        showFungible: true,      // Include SPL tokens
        showNativeBalance: true, // Include SOL balance
        showInscription: true    // Include inscriptions
      }
    }
  })
});
```

**Response includes:**
- `items[]` — Array of assets
- `nativeBalance` — SOL balance in lamports
- `total` — Total asset count

### getAsset
Get single asset by ID (mint address).

```typescript
params: {
  id: 'MINT_ADDRESS'
}
```

### getAssetBatch
Get up to 1000 assets in one request.

```typescript
params: {
  ids: ['MINT_1', 'MINT_2', ...]
}
```

### getTokenAccounts
Get token accounts for a mint or owner.

```typescript
// By owner
params: {
  owner: 'WALLET_ADDRESS',
  page: 1,
  limit: 100
}

// By mint
params: {
  mint: 'TOKEN_MINT',
  page: 1,
  limit: 100
}
```

### searchAssets
Advanced asset search with filters.

```typescript
params: {
  ownerAddress: 'ADDRESS',
  grouping: ['collection', 'COLLECTION_ADDRESS'],
  burnt: false,
  limit: 100
}
```

## Enhanced Transactions API

### getTransactions
Convert raw transactions to human-readable format.

```typescript
const response = await fetch('https://api.helius.xyz/v0/transactions', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json'
  },
  body: JSON.stringify({
    transactions: ['SIGNATURE_1', 'SIGNATURE_2']
  })
});
```

**Response includes:**
- `type` — Transaction type (TRANSFER, SWAP, NFT_SALE, etc.)
- `source` — Source program (JUPITER, MAGIC_EDEN, etc.)
- `fee` — Transaction fee
- `nativeTransfers[]` — SOL transfers
- `tokenTransfers[]` — Token transfers

### getTransactionsByAddress
Get transaction history for an address.

```typescript
const response = await fetch(
  `https://api.helius.xyz/v0/addresses/${ADDRESS}/transactions?api-key=${KEY}`
);
```

## Priority Fee API

### getPriorityFeeEstimate
Get recommended priority fees.

```typescript
const response = await fetch(RPC_URL, {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    jsonrpc: '2.0',
    id: 'fee-1',
    method: 'getPriorityFeeEstimate',
    params: [{
      accountKeys: ['PROGRAM_ID', 'OTHER_ACCOUNTS'],
      options: {
        priorityLevel: 'Medium' // Low, Medium, High, VeryHigh
      }
    }]
  })
});
```

**Priority levels:**
- `Low` — 25th percentile
- `Medium` — 50th percentile (recommended)
- `High` — 75th percentile
- `VeryHigh` — 95th percentile

## Helius Sender

Ultra-low latency transaction submission. Free, no credits consumed.

**Endpoints:**
- Global: `https://sender.helius-rpc.com/fast`
- Regional (lower latency):
  - `http://slc-sender.helius-rpc.com/fast` (Salt Lake City)
  - `http://ewr-sender.helius-rpc.com/fast` (Newark)
  - `http://fra-sender.helius-rpc.com/fast` (Frankfurt)
  - `http://tyo-sender.helius-rpc.com/fast` (Tokyo)

**Requirements:**
- `skipPreflight: true` (mandatory)
- Include Jito tip (min 0.0002 SOL)
- Include priority fee

**Tip accounts (pick random):**
```
4ACfpUFoaSD9bfPdeu6DBt89gB6ENTeHBXCAi87NhDEE
D2L6yPZ2FmmmTKPgzaMKdhu6EWZcTpLy1Vhx8uvZe7NZ
9bnz4RShgq1hAnLnZbP8kbgBg1kEmcJBYQq3gQbmnSta
5VY91ws6B2hMmBFRsXkoAAdsPHBJwRfBht4DXox3xkwn
```

## Webhooks

Monitor addresses or programs for activity.

### Create Webhook
```typescript
await helius.webhooks.createWebhook({
  webhookURL: 'https://your-endpoint.com/webhook',
  transactionTypes: ['TRANSFER', 'SWAP'],
  accountAddresses: ['ADDRESS_TO_MONITOR'],
  webhookType: 'enhanced'
});
```

**Transaction types:**
- `TRANSFER` — SOL/token transfers
- `SWAP` — DEX swaps
- `NFT_SALE` — NFT sales
- `NFT_LISTING` — NFT listings
- `ANY` — All transactions

## SDK Usage

```typescript
import { createHelius } from 'helius-sdk';

const helius = createHelius({ apiKey: 'YOUR_KEY' });

// DAS
const assets = await helius.getAssetsByOwner({ ownerAddress: 'ADDR' });

// Enhanced transactions
const txs = await helius.enhanced.getTransactions(['SIG1', 'SIG2']);

// Smart transaction (handles fees, retries)
const sig = await helius.tx.sendSmartTransaction({
  instructions: [...],
  signers: [keypair]
});

// Webhooks
const webhook = await helius.webhooks.createWebhook({...});
```

### references/jupiter.md

# Jupiter Swap Integration

Jupiter is Solana's leading DEX aggregator. Use for token swaps.

## API Endpoints

| Endpoint | URL |
|----------|-----|
| Quote | `https://api.jup.ag/swap/v1/quote` |
| Swap | `https://api.jup.ag/swap/v1/swap` |
| Price | `https://api.jup.ag/price/v2` |
| Tokens | `https://tokens.jup.ag/tokens?tags=verified` |

## Get Quote

```typescript
interface QuoteParams {
  inputMint: string;      // Token to sell
  outputMint: string;     // Token to buy
  amount: string;         // Amount in smallest unit (lamports/decimals)
  slippageBps?: number;   // Slippage tolerance (100 = 1%)
  onlyDirectRoutes?: boolean;
  asLegacyTransaction?: boolean;
}

async function getQuote(params: QuoteParams) {
  const query = new URLSearchParams({
    inputMint: params.inputMint,
    outputMint: params.outputMint,
    amount: params.amount,
    slippageBps: String(params.slippageBps || 100)
  });
  
  const response = await fetch(`https://api.jup.ag/swap/v1/quote?${query}`);
  return response.json();
}
```

**Quote Response:**
```json
{
  "inputMint": "So11111111111111111111111111111111111111112",
  "outputMint": "EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v",
  "inAmount": "1000000000",
  "outAmount": "234567890",
  "priceImpactPct": "0.01",
  "routePlan": [...],
  "contextSlot": 123456789
}
```

## Build Swap Transaction

```typescript
interface SwapParams {
  quoteResponse: QuoteResponse;
  userPublicKey: string;
  wrapAndUnwrapSol?: boolean;        // Auto wrap/unwrap SOL (default: true)
  dynamicComputeUnitLimit?: boolean; // Optimize compute units
  prioritizationFeeLamports?: number | 'auto';
}

async function buildSwapTransaction(params: SwapParams) {
  const response = await fetch('https://api.jup.ag/swap/v1/swap', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      quoteResponse: params.quoteResponse,
      userPublicKey: params.userPublicKey,
      wrapAndUnwrapSol: params.wrapAndUnwrapSol ?? true,
      dynamicComputeUnitLimit: true,
      prioritizationFeeLamports: 'auto'
    })
  });
  return response.json();
}
```

**Swap Response:**
```json
{
  "swapTransaction": "BASE64_ENCODED_TRANSACTION",
  "lastValidBlockHeight": 123456789,
  "prioritizationFeeLamports": 50000
}
```

## Complete Swap Flow

```typescript
import { Connection, Keypair, VersionedTransaction } from '@solana/web3.js';

async function executeSwap(
  connection: Connection,
  wallet: Keypair,
  inputMint: string,
  outputMint: string,
  amountIn: number,
  inputDecimals: number
) {
  // 1. Get quote
  const amount = String(amountIn * Math.pow(10, inputDecimals));
  const quoteResponse = await getQuote({
    inputMint,
    outputMint,
    amount,
    slippageBps: 100
  });
  
  // 2. Build swap transaction
  const { swapTransaction } = await buildSwapTransaction({
    quoteResponse,
    userPublicKey: wallet.publicKey.toString()
  });
  
  // 3. Deserialize and sign
  const txBuffer = Buffer.from(swapTransaction, 'base64');
  const tx = VersionedTransaction.deserialize(txBuffer);
  tx.sign([wallet]);
  
  // 4. Send and confirm
  const signature = await connection.sendRawTransaction(tx.serialize(), {
    skipPreflight: true,
    maxRetries: 3
  });
  
  await connection.confirmTransaction(signature, 'confirmed');
  return signature;
}
```

## Get Token Prices

```typescript
async function getPrice(mints: string[]) {
  const ids = mints.join(',');
  const response = await fetch(`https://api.jup.ag/price/v2?ids=${ids}`);
  const data = await response.json();
  return data.data;
}

// Example
const prices = await getPrice([
  'So11111111111111111111111111111111111111112', // SOL
  'EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v'  // USDC
]);
// Returns: { "So11111...": { price: "123.45" }, ... }
```

## Token List

Get verified tokens:

```typescript
async function getVerifiedTokens() {
  const response = await fetch('https://tokens.jup.ag/tokens?tags=verified');
  return response.json();
}

// Response includes:
// - address (mint)
// - symbol
// - name
// - decimals
// - logoURI
// - tags
```

## Error Handling

Common errors:

| Error | Cause | Solution |
|-------|-------|----------|
| `INSUFFICIENT_LIQUIDITY` | Not enough liquidity for swap | Reduce amount or try different route |
| `SLIPPAGE_EXCEEDED` | Price moved too much | Increase slippage or retry |
| `STALE_QUOTE` | Quote expired | Get fresh quote |
| `INSUFFICIENT_BALANCE` | Not enough tokens | Check balance before swap |

```typescript
async function safeSwap(params: SwapParams) {
  try {
    const quote = await getQuote(params);
    
    // Check price impact
    if (parseFloat(quote.priceImpactPct) > 5) {
      throw new Error(`High price impact: ${quote.priceImpactPct}%`);
    }
    
    const swap = await buildSwapTransaction({
      quoteResponse: quote,
      userPublicKey: params.userPublicKey
    });
    
    return swap;
  } catch (error) {
    if (error.message.includes('INSUFFICIENT_LIQUIDITY')) {
      console.log('Try smaller amount or different token pair');
    }
    throw error;
  }
}
```

## Best Practices

1. **Always check price impact** — High impact = bad trade
2. **Use reasonable slippage** — 0.5-1% for majors, 1-3% for smaller tokens
3. **Prefer verified tokens** — Check token list before trading
4. **Handle partial fills** — Some routes may not fill completely
5. **Retry with fresh quote** — Quotes expire quickly in volatile markets

### references/security.md

# Wallet Security Best Practices

Critical security guidelines for managing Solana wallets.

## Key Storage

### Encryption at Rest

Always encrypt private keys before storing:

```typescript
import { createCipheriv, createDecipheriv, randomBytes, scryptSync } from 'crypto';

const ALGORITHM = 'aes-256-gcm';

function deriveKey(password: string, salt: Buffer): Buffer {
  return scryptSync(password, salt, 32);
}

export function encryptPrivateKey(privateKey: Uint8Array, password: string): {
  encrypted: string;
  salt: string;
  iv: string;
  authTag: string;
} {
  const salt = randomBytes(16);
  const iv = randomBytes(16);
  const key = deriveKey(password, salt);
  
  const cipher = createCipheriv(ALGORITHM, key, iv);
  const encrypted = Buffer.concat([
    cipher.update(Buffer.from(privateKey)),
    cipher.final()
  ]);
  
  return {
    encrypted: encrypted.toString('base64'),
    salt: salt.toString('base64'),
    iv: iv.toString('base64'),
    authTag: cipher.getAuthTag().toString('base64')
  };
}

export function decryptPrivateKey(
  encryptedData: { encrypted: string; salt: string; iv: string; authTag: string },
  password: string
): Uint8Array {
  const key = deriveKey(password, Buffer.from(encryptedData.salt, 'base64'));
  const decipher = createDecipheriv(
    ALGORITHM,
    key,
    Buffer.from(encryptedData.iv, 'base64')
  );
  decipher.setAuthTag(Buffer.from(encryptedData.authTag, 'base64'));
  
  const decrypted = Buffer.concat([
    decipher.update(Buffer.from(encryptedData.encrypted, 'base64')),
    decipher.final()
  ]);
  
  return new Uint8Array(decrypted);
}
```

### File Permissions

```bash
# Wallet storage directory
chmod 700 ~/.config/solana-skill/wallets/

# Individual wallet files
chmod 600 ~/.config/solana-skill/wallets/*.json
```

### Never Store

- Plain text private keys
- Keys in environment variables (prefer encrypted files)
- Keys in version control
- Keys in logs or console output

## Address Validation

Always validate addresses before transactions:

```typescript
import { PublicKey } from '@solana/web3.js';

function isValidSolanaAddress(address: string): boolean {
  try {
    const pubkey = new PublicKey(address);
    return PublicKey.isOnCurve(pubkey.toBytes());
  } catch {
    return false;
  }
}

function validateAddressOrThrow(address: string, label: string): PublicKey {
  if (!isValidSolanaAddress(address)) {
    throw new Error(`Invalid ${label} address: ${address}`);
  }
  return new PublicKey(address);
}
```

## Transaction Safety

### Confirmation Levels

```typescript
// For high-value transactions, wait for finalized
const sig = await connection.sendTransaction(tx, [signer]);
await connection.confirmTransaction(sig, 'finalized');

// For regular transactions, confirmed is sufficient
await connection.confirmTransaction(sig, 'confirmed');
```

### Slippage Protection

```typescript
// Default: 1% slippage
const SLIPPAGE_BPS = 100; // 1% = 100 basis points

// For stablecoins: 0.1%
const STABLE_SLIPPAGE_BPS = 10;

// For volatile tokens: up to 5%
const VOLATILE_SLIPPAGE_BPS = 500;
```

### Amount Validation

```typescript
function validateTransferAmount(
  amount: number,
  balance: number,
  reserveForFees: number = 0.01 // SOL
): void {
  if (amount <= 0) {
    throw new Error('Amount must be positive');
  }
  if (amount > balance - reserveForFees) {
    throw new Error(`Insufficient balance. Have: ${balance}, Need: ${amount + reserveForFees}`);
  }
}
```

## User Confirmation

For transactions above thresholds, require explicit confirmation:

```typescript
const CONFIRM_THRESHOLD_SOL = 1; // Confirm for >1 SOL
const CONFIRM_THRESHOLD_USD = 100; // Confirm for >$100

async function requireConfirmation(
  amount: number,
  token: string,
  recipient: string
): Promise<boolean> {
  // In agent context, send message and wait for response
  const message = `⚠️ Confirm transaction:\n` +
    `Amount: ${amount} ${token}\n` +
    `To: ${recipient}\n` +
    `Reply YES to confirm`;
  
  // Implementation depends on messaging context
  return await waitForUserConfirmation(message);
}
```

## Audit Trail

Log all transactions (without sensitive data):

```typescript
interface TransactionLog {
  timestamp: string;
  type: 'send' | 'swap' | 'receive';
  signature: string;
  from: string;
  to: string;
  amount: string;
  token: string;
  status: 'pending' | 'confirmed' | 'failed';
  fee?: number;
}

function logTransaction(tx: TransactionLog): void {
  const logPath = `~/.config/solana-skill/logs/${tx.from}.jsonl`;
  appendFileSync(logPath, JSON.stringify(tx) + '\n');
}
```

## Common Attack Vectors

### 1. Address Poisoning
Attackers send tiny amounts from similar-looking addresses.
**Defense:** Always verify full address, not just first/last characters.

### 2. Approval Exploits
Malicious dApps request unlimited token approvals.
**Defense:** Only approve exact amounts needed.

### 3. Phishing Transactions
Transactions that look legitimate but drain wallets.
**Defense:** Simulate transactions before signing, verify all instructions.

### 4. Clipboard Hijacking
Malware replaces copied addresses.
**Defense:** Double-check pasted addresses against source.

## Emergency Procedures

### Key Compromise

1. Immediately create new wallet
2. Transfer all assets to new wallet
3. Revoke all token approvals from compromised wallet
4. Document incident

### Suspicious Transaction

1. Do NOT sign
2. Check transaction simulation
3. Verify all instruction accounts
4. When in doubt, reject


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "chattyclaw",
  "slug": "solana-basics",
  "displayName": "solana-skill",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769947586660,
    "commit": "https://github.com/clawdbot/skills/commit/bf48d777a85f84fabe01e071dab19250b6130a5a"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "solana-skill",
  "version": "1.0.0",
  "description": "Solana blockchain skill for OpenClaw agents",
  "type": "module",
  "main": "scripts/index.js",
  "scripts": {
    "build": "tsc",
    "wallet:create": "npx tsx scripts/wallet.ts create",
    "wallet:list": "npx tsx scripts/wallet.ts list",
    "wallet:balance": "npx tsx scripts/wallet.ts balance",
    "send": "npx tsx scripts/send.ts",
    "swap": "npx tsx scripts/swap.ts"
  },
  "dependencies": {
    "@solana/web3.js": "^1.98.0",
    "@solana/spl-token": "^0.4.0",
    "helius-sdk": "^2.1.0",
    "bs58": "^6.0.0"
  },
  "devDependencies": {
    "@types/node": "^22.0.0",
    "tsx": "^4.7.0",
    "typescript": "^5.7.0"
  }
}
```

### scripts/config.ts

```typescript
/**
 * Configuration management for solana-skill
 */

import { readFileSync, existsSync, mkdirSync, writeFileSync } from 'fs';
import { homedir } from 'os';
import { join } from 'path';

export interface Config {
  heliusApiKey: string;
  network: 'mainnet-beta' | 'devnet';
  rpcUrl?: string;
}

const CONFIG_DIR = join(homedir(), '.config', 'solana-skill');
const CONFIG_FILE = join(CONFIG_DIR, 'config.json');
const WALLETS_DIR = join(CONFIG_DIR, 'wallets');

export function ensureConfigDir(): void {
  if (!existsSync(CONFIG_DIR)) {
    mkdirSync(CONFIG_DIR, { recursive: true, mode: 0o700 });
  }
  if (!existsSync(WALLETS_DIR)) {
    mkdirSync(WALLETS_DIR, { mode: 0o700 });
  }
}

export function loadConfig(): Config {
  ensureConfigDir();
  
  if (!existsSync(CONFIG_FILE)) {
    throw new Error(
      `Config not found. Create ${CONFIG_FILE} with:\n` +
      JSON.stringify({
        heliusApiKey: 'your-api-key',
        network: 'mainnet-beta'
      }, null, 2)
    );
  }
  
  const config = JSON.parse(readFileSync(CONFIG_FILE, 'utf-8')) as Config;
  
  if (!config.heliusApiKey) {
    throw new Error('heliusApiKey required in config');
  }
  
  return config;
}

export function getRpcUrl(config: Config): string {
  if (config.rpcUrl) return config.rpcUrl;
  
  const network = config.network || 'mainnet-beta';
  return `https://${network}.helius-rpc.com/?api-key=${config.heliusApiKey}`;
}

export function getWalletsDir(): string {
  ensureConfigDir();
  return WALLETS_DIR;
}

export function saveConfig(config: Config): void {
  ensureConfigDir();
  writeFileSync(CONFIG_FILE, JSON.stringify(config, null, 2), { mode: 0o600 });
}
```

### scripts/send.ts

```typescript
/**
 * Send SOL or SPL tokens
 * 
 * Usage:
 *   npx tsx scripts/send.ts sol <from-wallet> <to-address> <amount>
 *   npx tsx scripts/send.ts token <from-wallet> <to-address> <mint> <amount>
 */

import {
  Connection,
  PublicKey,
  Transaction,
  SystemProgram,
  sendAndConfirmTransaction,
  LAMPORTS_PER_SOL,
  ComputeBudgetProgram
} from '@solana/web3.js';
import {
  getAssociatedTokenAddress,
  createAssociatedTokenAccountInstruction,
  createTransferInstruction,
  TOKEN_PROGRAM_ID,
  getAccount
} from '@solana/spl-token';
import { loadConfig, getRpcUrl } from './config.js';
import { loadWallet, getBalance } from './wallet.js';

function isValidAddress(address: string): boolean {
  try {
    new PublicKey(address);
    return true;
  } catch {
    return false;
  }
}

async function getPriorityFee(connection: Connection, accounts: string[]): Promise<number> {
  try {
    const config = loadConfig();
    const response = await fetch(getRpcUrl(config), {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        jsonrpc: '2.0',
        id: 'fee-1',
        method: 'getPriorityFeeEstimate',
        params: [{
          accountKeys: accounts,
          options: { priorityLevel: 'Medium' }
        }]
      })
    });
    
    const data = await response.json();
    return data.result?.priorityFeeEstimate || 50000; // Default 50k microlamports
  } catch {
    return 50000;
  }
}

export async function sendSol(
  fromWalletName: string,
  toAddress: string,
  amount: number
): Promise<string> {
  if (!isValidAddress(toAddress)) {
    throw new Error(`Invalid recipient address: ${toAddress}`);
  }
  
  if (amount <= 0) {
    throw new Error('Amount must be positive');
  }
  
  const config = loadConfig();
  const connection = new Connection(getRpcUrl(config), 'confirmed');
  const fromWallet = loadWallet(fromWalletName);
  const toPubkey = new PublicKey(toAddress);
  
  // Check balance
  const balance = await getBalance(fromWallet.publicKey);
  const lamportsToSend = amount * LAMPORTS_PER_SOL;
  const estimatedFee = 0.000005 * LAMPORTS_PER_SOL; // ~5000 lamports
  
  if (balance.lamports < lamportsToSend + estimatedFee) {
    throw new Error(
      `Insufficient balance. Have: ${balance.sol} SOL, ` +
      `Need: ${amount} SOL + ~0.000005 SOL fee`
    );
  }
  
  // Get priority fee
  const priorityFee = await getPriorityFee(connection, [
    fromWallet.publicKey.toBase58(),
    toAddress
  ]);
  
  // Build transaction
  const tx = new Transaction().add(
    ComputeBudgetProgram.setComputeUnitPrice({ microLamports: priorityFee }),
    ComputeBudgetProgram.setComputeUnitLimit({ units: 200_000 }),
    SystemProgram.transfer({
      fromPubkey: fromWallet.publicKey,
      toPubkey,
      lamports: lamportsToSend
    })
  );
  
  // Send and confirm
  const signature = await sendAndConfirmTransaction(connection, tx, [fromWallet], {
    commitment: 'confirmed'
  });
  
  return signature;
}

export async function sendToken(
  fromWalletName: string,
  toAddress: string,
  mintAddress: string,
  amount: number
): Promise<string> {
  if (!isValidAddress(toAddress)) {
    throw new Error(`Invalid recipient address: ${toAddress}`);
  }
  if (!isValidAddress(mintAddress)) {
    throw new Error(`Invalid mint address: ${mintAddress}`);
  }
  
  const config = loadConfig();
  const connection = new Connection(getRpcUrl(config), 'confirmed');
  const fromWallet = loadWallet(fromWalletName);
  const toPubkey = new PublicKey(toAddress);
  const mint = new PublicKey(mintAddress);
  
  // Get token accounts
  const fromAta = await getAssociatedTokenAddress(mint, fromWallet.publicKey);
  const toAta = await getAssociatedTokenAddress(mint, toPubkey);
  
  // Check source balance
  let sourceAccount;
  try {
    sourceAccount = await getAccount(connection, fromAta);
  } catch {
    throw new Error(`No token account found for ${mintAddress} in source wallet`);
  }
  
  // Get decimals from mint
  const mintInfo = await connection.getParsedAccountInfo(mint);
  const decimals = (mintInfo.value?.data as any)?.parsed?.info?.decimals || 9;
  const amountRaw = BigInt(Math.floor(amount * Math.pow(10, decimals)));
  
  if (sourceAccount.amount < amountRaw) {
    throw new Error(
      `Insufficient token balance. Have: ${Number(sourceAccount.amount) / Math.pow(10, decimals)}, ` +
      `Need: ${amount}`
    );
  }
  
  // Build transaction
  const tx = new Transaction();
  
  // Check if destination ATA exists
  const destAccountInfo = await connection.getAccountInfo(toAta);
  if (!destAccountInfo) {
    tx.add(
      createAssociatedTokenAccountInstruction(
        fromWallet.publicKey, // payer
        toAta,
        toPubkey,
        mint
      )
    );
  }
  
  tx.add(
    createTransferInstruction(
      fromAta,
      toAta,
      fromWallet.publicKey,
      amountRaw
    )
  );
  
  // Add priority fee
  const priorityFee = await getPriorityFee(connection, [
    fromWallet.publicKey.toBase58(),
    mint.toBase58()
  ]);
  
  tx.instructions.unshift(
    ComputeBudgetProgram.setComputeUnitPrice({ microLamports: priorityFee }),
    ComputeBudgetProgram.setComputeUnitLimit({ units: 300_000 })
  );
  
  // Send and confirm
  const signature = await sendAndConfirmTransaction(connection, tx, [fromWallet], {
    commitment: 'confirmed'
  });
  
  return signature;
}

// CLI handler
async function main() {
  const [,, type, fromWallet, toAddress, ...rest] = process.argv;
  
  if (!type || !fromWallet || !toAddress) {
    console.log(`
Send SOL or Tokens

Usage:
  npx tsx scripts/send.ts sol <from-wallet> <to-address> <amount>
  npx tsx scripts/send.ts token <from-wallet> <to-address> <mint> <amount>

Examples:
  npx tsx scripts/send.ts sol main 8xK...abc 0.1
  npx tsx scripts/send.ts token main 8xK...abc EPjF...1v 100
`);
    process.exit(1);
  }
  
  try {
    let signature: string;
    
    if (type === 'sol') {
      const amount = parseFloat(rest[0]);
      if (isNaN(amount)) {
        throw new Error('Invalid amount');
      }
      
      console.log(`Sending ${amount} SOL to ${toAddress}...`);
      signature = await sendSol(fromWallet, toAddress, amount);
    } else if (type === 'token') {
      const mint = rest[0];
      const amount = parseFloat(rest[1]);
      
      if (!mint || isNaN(amount)) {
        throw new Error('Invalid mint or amount');
      }
      
      console.log(`Sending ${amount} tokens (${mint}) to ${toAddress}...`);
      signature = await sendToken(fromWallet, toAddress, mint, amount);
    } else {
      throw new Error(`Unknown type: ${type}. Use 'sol' or 'token'`);
    }
    
    console.log(`\n✅ Transaction confirmed!`);
    console.log(`   Signature: ${signature}`);
    console.log(`   Explorer: https://solscan.io/tx/${signature}`);
  } catch (error) {
    console.error(`\n❌ Error: ${(error as Error).message}`);
    process.exit(1);
  }
}

main().catch(console.error);
```

### scripts/swap.ts

```typescript
/**
 * Token swaps via Jupiter
 * 
 * Usage:
 *   npx tsx scripts/swap.ts quote <input-mint> <output-mint> <amount>
 *   npx tsx scripts/swap.ts execute <wallet> <input-mint> <output-mint> <amount> [slippage-bps]
 */

import { Connection, VersionedTransaction } from '@solana/web3.js';
import { loadConfig, getRpcUrl } from './config.js';
import { loadWallet, getFullBalance } from './wallet.js';

const JUPITER_API = 'https://api.jup.ag/swap/v1';

// Common token mints
const KNOWN_TOKENS: Record<string, { mint: string; decimals: number }> = {
  'SOL': { mint: 'So11111111111111111111111111111111111111112', decimals: 9 },
  'USDC': { mint: 'EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v', decimals: 6 },
  'USDT': { mint: 'Es9vMFrzaCERmJfrF4H2FYD4KCoNkY11McCe8BenwNYB', decimals: 6 },
  'BONK': { mint: 'DezXAZ8z7PnrnRJjz3wXBoRgixCa6xjnB7YaB1pPB263', decimals: 5 },
  'JUP': { mint: 'JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN', decimals: 6 },
  'RAY': { mint: '4k3Dyjzvzp8eMZWUXbBCjEvwSkkk59S5iCNLY3QrkX6R', decimals: 6 },
  'ORCA': { mint: 'orcaEKTdK7LKz57vaAYr9QeNsVEPfiu6QeMU1kektZE', decimals: 6 },
  'PYTH': { mint: 'HZ1JovNiVvGrGNiiYvEozEVgZ58xaU3RKwX8eACQBCt3', decimals: 6 },
};

function resolveToken(input: string): { mint: string; decimals: number } {
  const upper = input.toUpperCase();
  if (KNOWN_TOKENS[upper]) {
    return KNOWN_TOKENS[upper];
  }
  // Assume it's a mint address with default 9 decimals
  return { mint: input, decimals: 9 };
}

interface QuoteResponse {
  inputMint: string;
  outputMint: string;
  inAmount: string;
  outAmount: string;
  priceImpactPct: string;
  routePlan: Array<{
    swapInfo: {
      label: string;
    };
    percent: number;
  }>;
  contextSlot: number;
}

export async function getQuote(
  inputMint: string,
  outputMint: string,
  amount: number,
  inputDecimals: number,
  slippageBps: number = 100
): Promise<QuoteResponse> {
  const amountRaw = Math.floor(amount * Math.pow(10, inputDecimals)).toString();
  
  const params = new URLSearchParams({
    inputMint,
    outputMint,
    amount: amountRaw,
    slippageBps: slippageBps.toString()
  });
  
  const response = await fetch(`${JUPITER_API}/quote?${params}`);
  
  if (!response.ok) {
    const error = await response.text();
    throw new Error(`Quote failed: ${error}`);
  }
  
  return response.json();
}

export async function executeSwap(
  walletName: string,
  inputToken: string,
  outputToken: string,
  amount: number,
  slippageBps: number = 100
): Promise<{ signature: string; inputAmount: string; outputAmount: string }> {
  const config = loadConfig();
  const connection = new Connection(getRpcUrl(config), 'confirmed');
  const wallet = loadWallet(walletName);
  
  const input = resolveToken(inputToken);
  const output = resolveToken(outputToken);
  
  // Get quote
  console.log(`Getting quote for ${amount} ${inputToken} → ${outputToken}...`);
  const quote = await getQuote(input.mint, output.mint, amount, input.decimals, slippageBps);
  
  // Check price impact
  const priceImpact = parseFloat(quote.priceImpactPct);
  if (priceImpact > 5) {
    throw new Error(`Price impact too high: ${priceImpact.toFixed(2)}%. Aborting.`);
  }
  
  if (priceImpact > 1) {
    console.warn(`⚠️  Warning: Price impact is ${priceImpact.toFixed(2)}%`);
  }
  
  // Build swap transaction
  console.log('Building swap transaction...');
  const swapResponse = await fetch(`${JUPITER_API}/swap`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      quoteResponse: quote,
      userPublicKey: wallet.publicKey.toString(),
      wrapAndUnwrapSol: true,
      dynamicComputeUnitLimit: true,
      prioritizationFeeLamports: 'auto'
    })
  });
  
  if (!swapResponse.ok) {
    const error = await swapResponse.text();
    throw new Error(`Swap build failed: ${error}`);
  }
  
  const { swapTransaction, lastValidBlockHeight } = await swapResponse.json();
  
  // Deserialize and sign
  const txBuffer = Buffer.from(swapTransaction, 'base64');
  const tx = VersionedTransaction.deserialize(txBuffer);
  tx.sign([wallet]);
  
  // Send with confirmation
  console.log('Sending transaction...');
  const signature = await connection.sendRawTransaction(tx.serialize(), {
    skipPreflight: true,
    maxRetries: 3
  });
  
  // Wait for confirmation
  console.log('Waiting for confirmation...');
  const confirmation = await connection.confirmTransaction({
    signature,
    blockhash: tx.message.recentBlockhash,
    lastValidBlockHeight
  }, 'confirmed');
  
  if (confirmation.value.err) {
    throw new Error(`Transaction failed: ${JSON.stringify(confirmation.value.err)}`);
  }
  
  const outputDecimals = output.decimals;
  const inputAmount = (parseInt(quote.inAmount) / Math.pow(10, input.decimals)).toFixed(6);
  const outputAmount = (parseInt(quote.outAmount) / Math.pow(10, outputDecimals)).toFixed(6);
  
  return {
    signature,
    inputAmount,
    outputAmount
  };
}

export async function getPrice(mints: string[]): Promise<Record<string, number>> {
  const ids = mints.join(',');
  const response = await fetch(`https://api.jup.ag/price/v2?ids=${ids}`);
  const data = await response.json();
  
  const prices: Record<string, number> = {};
  for (const [mint, info] of Object.entries(data.data || {})) {
    prices[mint] = parseFloat((info as any).price || '0');
  }
  return prices;
}

// CLI handler
async function main() {
  const [,, command, ...args] = process.argv;
  
  if (!command) {
    console.log(`
Jupiter Swap

Commands:
  quote <input> <output> <amount>
    Get swap quote. Use token symbols (SOL, USDC) or mint addresses.

  execute <wallet> <input> <output> <amount> [slippage-bps]
    Execute swap. Default slippage: 100 (1%)

  price <tokens...>
    Get current prices

Examples:
  npx tsx scripts/swap.ts quote SOL USDC 1
  npx tsx scripts/swap.ts execute main SOL USDC 0.5
  npx tsx scripts/swap.ts execute main SOL USDC 0.5 50  # 0.5% slippage
  npx tsx scripts/swap.ts price SOL USDC BONK
`);
    process.exit(1);
  }
  
  try {
    switch (command) {
      case 'quote': {
        const [inputToken, outputToken, amountStr] = args;
        if (!inputToken || !outputToken || !amountStr) {
          throw new Error('Usage: quote <input> <output> <amount>');
        }
        
        const amount = parseFloat(amountStr);
        const input = resolveToken(inputToken);
        const output = resolveToken(outputToken);
        
        const quote = await getQuote(input.mint, output.mint, amount, input.decimals);
        
        const inAmount = parseInt(quote.inAmount) / Math.pow(10, input.decimals);
        const outAmount = parseInt(quote.outAmount) / Math.pow(10, output.decimals);
        const rate = outAmount / inAmount;
        
        console.log(`\n📊 Swap Quote`);
        console.log(`   ${inAmount} ${inputToken} → ${outAmount.toFixed(6)} ${outputToken}`);
        console.log(`   Rate: 1 ${inputToken} = ${rate.toFixed(6)} ${outputToken}`);
        console.log(`   Price Impact: ${quote.priceImpactPct}%`);
        console.log(`   Route: ${quote.routePlan.map(r => r.swapInfo.label).join(' → ')}`);
        break;
      }
      
      case 'execute': {
        const [wallet, inputToken, outputToken, amountStr, slippageStr] = args;
        if (!wallet || !inputToken || !outputToken || !amountStr) {
          throw new Error('Usage: execute <wallet> <input> <output> <amount> [slippage-bps]');
        }
        
        const amount = parseFloat(amountStr);
        const slippageBps = slippageStr ? parseInt(slippageStr) : 100;
        
        const result = await executeSwap(wallet, inputToken, outputToken, amount, slippageBps);
        
        console.log(`\n✅ Swap executed!`);
        console.log(`   Swapped: ${result.inputAmount} ${inputToken} → ${result.outputAmount} ${outputToken}`);
        console.log(`   Signature: ${result.signature}`);
        console.log(`   Explorer: https://solscan.io/tx/${result.signature}`);
        break;
      }
      
      case 'price': {
        const tokens = args;
        if (tokens.length === 0) {
          throw new Error('Usage: price <token1> [token2] ...');
        }
        
        const mints = tokens.map(t => resolveToken(t).mint);
        const prices = await getPrice(mints);
        
        console.log('\n💰 Current Prices (USD):');
        for (let i = 0; i < tokens.length; i++) {
          const price = prices[mints[i]] || 0;
          console.log(`   ${tokens[i]}: $${price.toFixed(6)}`);
        }
        break;
      }
      
      default:
        throw new Error(`Unknown command: ${command}`);
    }
  } catch (error) {
    console.error(`\n❌ Error: ${(error as Error).message}`);
    process.exit(1);
  }
}

main().catch(console.error);
```

### scripts/wallet.ts

```typescript
/**
 * Wallet management for solana-skill
 * 
 * Usage:
 *   npx tsx scripts/wallet.ts create [name]
 *   npx tsx scripts/wallet.ts list
 *   npx tsx scripts/wallet.ts balance [name]
 *   npx tsx scripts/wallet.ts export [name] (shows public key only)
 */

import { Keypair, Connection, PublicKey, LAMPORTS_PER_SOL } from '@solana/web3.js';
import { readFileSync, writeFileSync, readdirSync, existsSync } from 'fs';
import { join } from 'path';
import { createCipheriv, createDecipheriv, randomBytes, scryptSync, createHash } from 'crypto';
import bs58 from 'bs58';
import { loadConfig, getRpcUrl, getWalletsDir } from './config.js';

const ALGORITHM = 'aes-256-gcm';

// Encryption helpers
function deriveKey(password: string, salt: Buffer): Buffer {
  return scryptSync(password, salt, 32);
}

interface EncryptedWallet {
  name: string;
  publicKey: string;
  encrypted: string;
  salt: string;
  iv: string;
  authTag: string;
  createdAt: string;
}

function encryptPrivateKey(privateKey: Uint8Array, password: string): Omit<EncryptedWallet, 'name' | 'publicKey' | 'createdAt'> {
  const salt = randomBytes(16);
  const iv = randomBytes(16);
  const key = deriveKey(password, salt);
  
  const cipher = createCipheriv(ALGORITHM, key, iv);
  const encrypted = Buffer.concat([
    cipher.update(Buffer.from(privateKey)),
    cipher.final()
  ]);
  
  return {
    encrypted: encrypted.toString('base64'),
    salt: salt.toString('base64'),
    iv: iv.toString('base64'),
    authTag: cipher.getAuthTag().toString('base64')
  };
}

function decryptPrivateKey(wallet: EncryptedWallet, password: string): Uint8Array {
  const key = deriveKey(password, Buffer.from(wallet.salt, 'base64'));
  const decipher = createDecipheriv(
    ALGORITHM,
    key,
    Buffer.from(wallet.iv, 'base64')
  );
  decipher.setAuthTag(Buffer.from(wallet.authTag, 'base64'));
  
  const decrypted = Buffer.concat([
    decipher.update(Buffer.from(wallet.encrypted, 'base64')),
    decipher.final()
  ]);
  
  return new Uint8Array(decrypted);
}

// Derive password from machine-specific data (simple protection)
function getDefaultPassword(): string {
  const machineId = process.env.USER + process.env.HOME;
  return createHash('sha256').update(machineId).digest('hex');
}

// Wallet operations
export function createWallet(name: string): { publicKey: string; walletPath: string } {
  const walletsDir = getWalletsDir();
  const walletPath = join(walletsDir, `${name}.json`);
  
  if (existsSync(walletPath)) {
    throw new Error(`Wallet "${name}" already exists`);
  }
  
  const keypair = Keypair.generate();
  const password = getDefaultPassword();
  const encryptedData = encryptPrivateKey(keypair.secretKey, password);
  
  const wallet: EncryptedWallet = {
    name,
    publicKey: keypair.publicKey.toBase58(),
    ...encryptedData,
    createdAt: new Date().toISOString()
  };
  
  writeFileSync(walletPath, JSON.stringify(wallet, null, 2), { mode: 0o600 });
  
  return {
    publicKey: wallet.publicKey,
    walletPath
  };
}

export function loadWallet(name: string): Keypair {
  const walletsDir = getWalletsDir();
  const walletPath = join(walletsDir, `${name}.json`);
  
  if (!existsSync(walletPath)) {
    throw new Error(`Wallet "${name}" not found`);
  }
  
  const wallet: EncryptedWallet = JSON.parse(readFileSync(walletPath, 'utf-8'));
  const password = getDefaultPassword();
  const secretKey = decryptPrivateKey(wallet, password);
  
  return Keypair.fromSecretKey(secretKey);
}

export function listWallets(): Array<{ name: string; publicKey: string; createdAt: string }> {
  const walletsDir = getWalletsDir();
  
  if (!existsSync(walletsDir)) {
    return [];
  }
  
  const files = readdirSync(walletsDir).filter(f => f.endsWith('.json'));
  
  return files.map(file => {
    const wallet: EncryptedWallet = JSON.parse(
      readFileSync(join(walletsDir, file), 'utf-8')
    );
    return {
      name: wallet.name,
      publicKey: wallet.publicKey,
      createdAt: wallet.createdAt
    };
  });
}

export async function getBalance(publicKey: string | PublicKey): Promise<{
  sol: number;
  lamports: number;
}> {
  const config = loadConfig();
  const connection = new Connection(getRpcUrl(config));
  
  const pubkey = typeof publicKey === 'string' ? new PublicKey(publicKey) : publicKey;
  const lamports = await connection.getBalance(pubkey);
  
  return {
    sol: lamports / LAMPORTS_PER_SOL,
    lamports
  };
}

export async function getFullBalance(publicKey: string): Promise<{
  sol: number;
  tokens: Array<{
    mint: string;
    symbol?: string;
    amount: number;
    decimals: number;
    uiAmount: number;
  }>;
}> {
  const config = loadConfig();
  const rpcUrl = getRpcUrl(config);
  
  // Use Helius DAS API for comprehensive balance
  const response = await fetch(rpcUrl, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      jsonrpc: '2.0',
      id: 'balance-1',
      method: 'getAssetsByOwner',
      params: {
        ownerAddress: publicKey,
        page: 1,
        limit: 1000,
        displayOptions: {
          showFungible: true,
          showNativeBalance: true
        }
      }
    })
  });
  
  const data = await response.json();
  
  if (data.error) {
    throw new Error(data.error.message);
  }
  
  const result = data.result;
  const sol = (result.nativeBalance?.lamports || 0) / LAMPORTS_PER_SOL;
  
  const tokens = result.items
    ?.filter((item: any) => item.interface === 'FungibleToken' || item.interface === 'FungibleAsset')
    .map((item: any) => ({
      mint: item.id,
      symbol: item.content?.metadata?.symbol,
      amount: parseInt(item.token_info?.balance || '0'),
      decimals: item.token_info?.decimals || 0,
      uiAmount: parseInt(item.token_info?.balance || '0') / Math.pow(10, item.token_info?.decimals || 0)
    })) || [];
  
  return { sol, tokens };
}

// CLI handler
async function main() {
  const [,, command, ...args] = process.argv;
  
  switch (command) {
    case 'create': {
      const name = args[0] || `wallet-${Date.now()}`;
      const { publicKey, walletPath } = createWallet(name);
      console.log(`✅ Created wallet "${name}"`);
      console.log(`   Public Key: ${publicKey}`);
      console.log(`   Saved to: ${walletPath}`);
      break;
    }
    
    case 'list': {
      const wallets = listWallets();
      if (wallets.length === 0) {
        console.log('No wallets found. Create one with: npx tsx scripts/wallet.ts create [name]');
      } else {
        console.log('Wallets:\n');
        for (const w of wallets) {
          console.log(`  ${w.name}`);
          console.log(`    ${w.publicKey}`);
          console.log(`    Created: ${w.createdAt}\n`);
        }
      }
      break;
    }
    
    case 'balance': {
      const name = args[0];
      if (!name) {
        console.error('Usage: npx tsx scripts/wallet.ts balance <name>');
        process.exit(1);
      }
      
      const wallets = listWallets();
      const wallet = wallets.find(w => w.name === name);
      
      if (!wallet) {
        console.error(`Wallet "${name}" not found`);
        process.exit(1);
      }
      
      console.log(`Fetching balance for ${name}...`);
      const balance = await getFullBalance(wallet.publicKey);
      
      console.log(`\n💰 ${name} (${wallet.publicKey})`);
      console.log(`   SOL: ${balance.sol.toFixed(6)}`);
      
      if (balance.tokens.length > 0) {
        console.log('\n   Tokens:');
        for (const token of balance.tokens) {
          console.log(`   - ${token.symbol || token.mint.slice(0, 8)}: ${token.uiAmount}`);
        }
      }
      break;
    }
    
    case 'export': {
      const name = args[0];
      if (!name) {
        console.error('Usage: npx tsx scripts/wallet.ts export <name>');
        process.exit(1);
      }
      
      const wallets = listWallets();
      const wallet = wallets.find(w => w.name === name);
      
      if (!wallet) {
        console.error(`Wallet "${name}" not found`);
        process.exit(1);
      }
      
      console.log(`Public Key: ${wallet.publicKey}`);
      console.log('\n⚠️  Private key export disabled for security.');
      console.log('   To use this wallet programmatically, use loadWallet() from this module.');
      break;
    }
    
    default:
      console.log(`
Solana Wallet Manager

Commands:
  create [name]   Create a new wallet
  list            List all wallets
  balance <name>  Check wallet balance
  export <name>   Show public key

Examples:
  npx tsx scripts/wallet.ts create main
  npx tsx scripts/wallet.ts balance main
`);
  }
}

main().catch(console.error);
```

### tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "ESNext",
    "moduleResolution": "node",
    "esModuleInterop": true,
    "strict": true,
    "skipLibCheck": true,
    "outDir": "dist",
    "declaration": true,
    "resolveJsonModule": true
  },
  "include": ["scripts/**/*"],
  "exclude": ["node_modules", "dist"]
}
```

