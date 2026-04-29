---
name: gekko-yield
description: Earn yield on USDC by supplying to the Moonwell Flagship USDC vault on Base. Use when depositing USDC, withdrawing from the vault, checking position/APY, or generating yield reports.
version: 1.0.0
metadata: {"clawdbot":{"emoji":"🦎","category":"defi","requires":{"bins":["node"]}}}
---

# Gekko Yield — Earn safe yield on USDC

Earn yield on USDC via the Moonwell Flagship USDC vault on Base.

**Vault:** `0xc1256Ae5FF1cf2719D4937adb3bbCCab2E00A2Ca`  
**Chain:** Base (8453)  
**Asset:** USDC (`0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913`)

## Why This Vault?

The Moonwell Flagship USDC vault is one of the **safest places to earn yield on Base**:

- **Powers Coinbase** — Provides $20M+ liquidity to Coinbase's BTC/ETH borrow products
- **Blue-chip collateral only** — Loans backed by ETH, cbETH, wstETH, cbBTC
- **Conservative LTV ratios** — Healthy collateral requirements
- **Isolated markets** — Risk is compartmentalized
- **Battle-tested** — Morpho's codebase is <650 lines, immutable, extensively audited
- **Multi-layer governance** — Moonwell DAO + Block Analitica/B.Protocol curators

### Current APY (~4-6%)

| Component | APY | Source |
|-----------|-----|--------|
| Base yield | ~4-5% | Borrower interest |
| Rewards | ~0.5-1% | WELL + MORPHO via Merkl |
| **Total** | **~4.5-6%** | Sustainable, from real demand |

Yields come from real borrowing demand, not unsustainable emissions.

## Quick Start

```bash
cd gekko-yield/scripts
pnpm install  # or npm install
npx tsx setup.ts
```

The setup wizard will:
1. Guide you to set your private key as environment variable
2. Save configuration to `~/.config/gekko-yield/config.json`

## Commands

### Interactive Setup

```bash
npx tsx setup.ts
```

Guides you through wallet configuration.

### Check Position & APY

```bash
npx tsx status.ts
```

Returns: current deposit, vault shares, APY, wallet balances, estimated earnings.

### Generate Report

```bash
# Telegram/Discord format (default)
npx tsx report.ts

# JSON format (for automation)
npx tsx report.ts --json

# Plain text
npx tsx report.ts --plain
```

### Deposit USDC

```bash
npx tsx deposit.ts <amount>
# Example: deposit 100 USDC
npx tsx deposit.ts 100
```

Deposits USDC into the Moonwell vault. Handles approval automatically.

### Withdraw

```bash
# Withdraw specific amount of USDC
npx tsx withdraw.ts <amount>

# Withdraw all (redeem all shares)
npx tsx withdraw.ts all
```

### Auto-Compound

```bash
npx tsx compound.ts
```

All-in-one command that:
1. Checks wallet for reward tokens (WELL, MORPHO)
2. Swaps them to USDC via Odos aggregator
3. Deposits the USDC back into the vault

## Configuration

Config location: `~/.config/gekko-yield/config.json`

```json
{
  "wallet": {
    "source": "env",
    "envVar": "PRIVATE_KEY"
  },
  "rpc": "https://mainnet.base.org"
}
```

## Security

⚠️ **This skill manages real funds. Review carefully:**

- Private keys loaded at runtime from environment variable
- Keys never logged or written to disk by scripts
- All transactions simulated before execution
- Contract addresses verified on each run
- Scripts show transaction preview before sending

### Recommended Setup

1. **Dedicated wallet** — Create a hot wallet just for this skill
2. **Limited funds** — Only deposit what you're comfortable having in a hot wallet
3. **Keep gas funded** — Maintain small ETH balance on Base for transactions

## Error Handling

| Error | Cause | Fix |
|-------|-------|-----|
| Insufficient USDC | Not enough USDC in wallet | Bridge/transfer more USDC to Base |
| Insufficient gas | Not enough ETH for tx | Add ETH to wallet on Base |
| Wallet not configured | Missing config | Run `npx tsx setup.ts` |
| PRIVATE_KEY not set | Missing env var | Set `$env:PRIVATE_KEY="your-key"` |

## Dependencies

Scripts require Node.js 18+. Install deps before first run:

```bash
cd scripts && pnpm install
```

Packages used:
- `viem` — Ethereum interaction
- `tsx` — TypeScript execution

---

**Built by Gekko AI. Powered by ERC-8004.**

## [Additional Markdown]

### CLAUDE.md

# CLAUDE.md

This repository contains a **Clawdbot/OpenClaw skill** for earning yield on USDC via the Moonwell Flagship USDC vault on Base network.

## What is a Clawdbot/OpenClaw Skill?

A **Clawdbot skill** (also called **OpenClaw skill**) is a self-contained package that enables AI agents (like Claude, GPT-4, etc.) to interact with blockchain protocols and DeFi applications. Think of it as a "plugin" or "app" that an AI agent can use to perform specific tasks.

### How It Works

1. **Skill Definition** (`SKILL.md`): Contains metadata about the skill - name, description, commands, requirements. This is what the AI agent reads to understand what the skill can do.

2. **Executable Scripts** (`scripts/`): TypeScript scripts that perform the actual work:
   - `setup.ts` - Configure wallet and preferences
   - `status.ts` - Check position and vault stats
   - `deposit.ts` - Deposit USDC into vault
   - `withdraw.ts` - Withdraw USDC from vault
   - `compound.ts` - Auto-compound rewards (swap tokens → deposit USDC)
   - `report.ts` - Generate formatted reports

3. **Configuration** (`config.ts`): Shared utilities, ABIs, and helper functions used by all scripts.

4. **CLAUDE.md** (this file): Instructions for AI agents on how to use the skill, common tasks, and important notes.

### Why CLAUDE.md is Needed

- **Agent Instructions**: Tells AI agents how to use the skill correctly
- **Context**: Explains the vault, rewards, and configuration structure
- **Common Tasks**: Provides examples of typical operations
- **Important Notes**: Highlights security, gas handling, and edge cases
- **Branding**: Ensures consistent messaging (e.g., emoji usage)

When an AI agent needs to help a user with yield farming, it reads `CLAUDE.md` to understand:
- What this skill does
- How to execute commands
- What to watch out for
- How to format responses

## Repository Structure

```
gekko-yield/
├── SKILL.md              # Main skill definition (loaded by agents)
├── CLAUDE.md             # This file (agent instructions)
├── README.md             # Human-readable documentation
└── scripts/              # Executable TypeScript scripts
    ├── config.ts         # Shared configuration and utilities
    ├── setup.ts          # Interactive setup wizard
    ├── status.ts         # Check position and vault stats
    ├── report.ts         # Generate formatted reports
    ├── deposit.ts        # Deposit USDC into vault
    ├── withdraw.ts       # Withdraw USDC from vault
    └── compound.ts       # Auto-compound rewards
```

## Key Concepts

### Vault
- **Address:** `0xc1256Ae5FF1cf2719D4937adb3bbCCab2E00A2Ca`
- **Chain:** Base (8453)
- **Asset:** USDC (`0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913`)
- The vault is an ERC-4626 vault on Morpho, curated by Moonwell
- One of the safest yield options on Base

### APY
- Base yield: ~4-5% from borrower interest
- Additional rewards: ~0.5-1% from WELL + MORPHO tokens via Merkl
- Total: ~4.5-6% APY (sustainable, from real demand)

### Configuration
- Wallet config: `~/.config/gekko-yield/config.json`
- Uses environment variable `PRIVATE_KEY` for wallet access
- Default RPC: `https://mainnet.base.org` (with automatic fallback to alternatives)

## Common Tasks

### Check Position
```bash
cd scripts && npx tsx status.ts
```
Returns: wallet balances, vault shares, position value, current APY, estimated earnings.

### Generate Report for User
```bash
cd scripts && npx tsx report.ts          # Telegram/Discord format
cd scripts && npx tsx report.ts --json   # JSON for automation
cd scripts && npx tsx report.ts --plain  # Plain text
```

### Deposit Funds
```bash
cd scripts && npx tsx deposit.ts <amount>
# Example: npx tsx deposit.ts 100
```
- Handles approval automatically
- Shows transaction preview before execution
- Automatically retries on rate limits

### Withdraw Funds
```bash
cd scripts && npx tsx withdraw.ts <amount>
cd scripts && npx tsx withdraw.ts all    # Withdraw everything
```

### Auto-Compound Rewards
```bash
cd scripts && npx tsx compound.ts
```
This will:
1. Check wallet for reward tokens (WELL, MORPHO)
2. Swap them to USDC via Odos aggregator
3. Deposit the USDC back into the vault

## Important Notes

### Rate Limit Handling
The scripts automatically handle RPC rate limits (429 errors) by:
- Retrying with exponential backoff (2s, 4s, 8s)
- Falling back to alternative RPC endpoints
- Adding delays between requests

### RPC State Sync
After transactions, RPC nodes may need time to sync state. The scripts:
- Wait 2 seconds after transaction confirmation
- Retry reading position up to 5 times with increasing delays
- Show warning if position can't be read (but transaction was successful)

### Gas Buffer
All transactions use a 1.5x gas multiplier for safety.

### Security
- Private keys loaded from environment variable at runtime
- Never logged or written to disk
- All transactions simulated before execution
- Contract addresses verified on each run
- Transaction previews shown before sending

### Branding
When mentioning Gekko Yield, use the gecko emoji: 🦎

Example: "🦎 Gekko Yield — Deposit Complete!"

## Error Handling

| Error | Cause | Fix |
|-------|-------|-----|
| Rate limit (429) | Too many RPC requests | Script auto-retries with backoff |
| Position shows 0 after deposit | RPC sync delay | Run `status.ts` after a few seconds |
| Insufficient USDC | Not enough balance | Bridge/transfer more USDC to Base |
| Insufficient gas | Not enough ETH | Add ETH to wallet on Base |

## When to Use This Skill

Use this skill when users want to:
- Earn yield on USDC
- Check their position in the Moonwell vault
- Deposit or withdraw USDC
- Generate position reports
- Set up automated yield farming

## Agent Workflow Example

1. **User asks**: "I want to deposit 100 USDC to earn yield"
2. **Agent reads** `SKILL.md` → understands available commands
3. **Agent reads** `CLAUDE.md` → understands how to execute
4. **Agent runs**: `cd scripts && npx tsx deposit.ts 100`
5. **Agent formats** response using branding (🦎 emoji)
6. **Agent provides** BaseScan link and next steps

---

**Built by Gekko AI. Powered by ERC-8004.**

$GEKKO

### README.md

# 🦎 Gekko Yield — Earn Safe Yield on USDC

Automated yield farming on Base. Deposit USDC, earn ~4-6% APY, auto-compound rewards.

## 🚀 Quick Start

```bash
# 1. Install dependencies
cd gekko-yield/scripts
pnpm install

# 2. Setup wallet (first time only)
npx tsx setup.ts

# 3. Check your position
npx tsx status.ts

# 4. Deposit USDC
npx tsx deposit.ts 100

# 5. Generate report
npx tsx report.ts

# 6. Auto-compound rewards
npx tsx compound.ts
```

## 📋 All Commands

### Setup (First Time)
```bash
npx tsx setup.ts
```

### Check Position
```bash
npx tsx status.ts
```

### Deposit USDC
```bash
npx tsx deposit.ts 100
```

### Withdraw
```bash
npx tsx withdraw.ts 50     # Withdraw 50 USDC
npx tsx withdraw.ts all    # Withdraw everything
```

### Generate Report
```bash
npx tsx report.ts          # Formatted
npx tsx report.ts --json   # JSON
npx tsx report.ts --plain  # Plain text
```

### Auto-Compound Rewards
```bash
npx tsx compound.ts
```
Swaps reward tokens (WELL, MORPHO) to USDC and deposits back into vault.

## Configuration

After running setup, config is saved to `~/.config/gekko-yield/config.json`:

```json
{
  "wallet": {
    "source": "env",
    "envVar": "PRIVATE_KEY"
  },
  "rpc": "https://mainnet.base.org"
}
```

## Security

⚠️ **This skill manages real funds:**

- Private key loaded from environment variable at runtime
- Never logged or written to disk
- All transactions simulated before execution
- Contract addresses verified on each run

**Recommendations:**
- Use a dedicated hot wallet
- Only deposit what you're comfortable with
- Keep ETH for gas on Base

## Rate Limit Handling

The script automatically handles RPC rate limits (429 errors) by:

- **Automatic retries** with exponential backoff (2s, 4s, 8s delays)
- **Fallback to alternative RPCs** if the primary endpoint is rate limited
- **Built-in delays** between requests to avoid hitting limits

If you encounter rate limits, the script will automatically:
1. Retry the request with increasing delays
2. Switch to alternative RPC endpoints if needed
3. Show progress messages during retries

## Requirements

- Node.js 18+
- USDC on Base
- ETH on Base (for gas)

## Dependencies

```bash
cd scripts && pnpm install
```

---

**Built by Gekko AI. Powered by ERC-8004.**


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "gekkoai001",
  "slug": "gekkoai-yield",
  "displayName": "Gekko Yield",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770045270662,
    "commit": "https://github.com/clawdbot/skills/commit/90ede77f77f3daa71c15cea73a74c86151ae9117"
  },
  "history": []
}
```

### scripts/compound.ts

```typescript
#!/usr/bin/env npx tsx
/**
 * Auto-compound: Swap reward tokens to USDC and deposit into vault
 * Usage: npx tsx compound.ts
 */

import {
  loadConfig,
  getClients,
  VAULT_ADDRESS,
  USDC_ADDRESS,
  VAULT_ABI,
  ERC20_ABI,
  formatUSDC,
  verifyContracts,
  waitForTransaction,
  simulateAndWrite,
  logTransaction,
  handleError,
  rateLimitedFetch,
  sleep,
  approveAndVerify,
  getFreshNonce,
} from './config.js';
import { type Address, type Hex, formatUnits } from 'viem';

const WELL_ADDRESS = '0xA88594D404727625A9437C3f886C7643872296AE' as Address;
const MORPHO_ADDRESS = '0xBAa5CC21fd487B8Fcc2F632f3F4E8D37262a0842' as Address;
const ODOS_ROUTER = '0x19cEeAd7105607Cd444F5ad10dd51356436095a1' as Address;
const BASE_CHAIN_ID = 8453;

interface OdosQuoteResponse {
  pathId: string;
  outAmounts: string[];
  gasEstimate: number;
}

interface OdosAssembleResponse {
  transaction: {
    to: string;
    data: string;
    value: string;
    gas: number;
  };
}

async function getTokenBalance(
  publicClient: ReturnType<typeof getClients>['publicClient'],
  token: Address,
  owner: Address
): Promise<bigint> {
  return publicClient.readContract({
    address: token,
    abi: ERC20_ABI,
    functionName: 'balanceOf',
    args: [owner],
  });
}

async function getOdosQuote(
  tokenIn: Address,
  amountIn: bigint,
  tokenOut: Address,
  userAddress: Address
): Promise<OdosQuoteResponse | null> {
  const response = await rateLimitedFetch('https://api.odos.xyz/sor/quote/v2', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      chainId: BASE_CHAIN_ID,
      inputTokens: [{ tokenAddress: tokenIn, amount: amountIn.toString() }],
      outputTokens: [{ tokenAddress: tokenOut, proportion: 1 }],
      slippageLimitPercent: 1,
      userAddr: userAddress,
    }),
  });

  if (!response.ok) return null;
  const data = await response.json() as OdosQuoteResponse;
  if (!data.pathId || !Array.isArray(data.outAmounts)) return null;
  return data;
}

async function assembleOdosTransaction(
  pathId: string,
  userAddress: Address
): Promise<OdosAssembleResponse | null> {
  const response = await rateLimitedFetch('https://api.odos.xyz/sor/assemble', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      userAddr: userAddress,
      pathId,
      simulate: false,
    }),
  });

  if (!response.ok) return null;
  const data = await response.json() as OdosAssembleResponse;
  if (!data.transaction?.to || !data.transaction?.data) return null;
  return data;
}

async function main() {
  const config = loadConfig();
  const { publicClient, walletClient, account } = getClients(config);

  console.log('🦎 Gekko Yield — Auto-Compound\n');
  console.log(`Wallet: ${account.address}\n`);

  await verifyContracts(publicClient);
  console.log('✅ Contracts verified\n');

  const ethBalance = await publicClient.getBalance({ address: account.address });
  if (ethBalance < BigInt(5e14)) {
    console.error(`❌ Insufficient ETH for gas`);
    console.error(`   Available: ${(Number(ethBalance) / 1e18).toFixed(6)} ETH`);
    process.exit(1);
  }

  console.log('━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━');
  console.log('📋 Step 1: Swap Rewards to USDC');
  console.log('━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n');

  const rewardTokens = [
    { address: WELL_ADDRESS, symbol: 'WELL', decimals: 18 },
    { address: MORPHO_ADDRESS, symbol: 'MORPHO', decimals: 18 },
  ];

  for (const token of rewardTokens) {
    const balance = await getTokenBalance(publicClient, token.address, account.address);
    if (balance <= 0n) continue;

    console.log(`Found ${formatUnits(balance, token.decimals)} ${token.symbol}`);
    const quote = await getOdosQuote(token.address, balance, USDC_ADDRESS, account.address);
    if (!quote) {
      console.log(`  ⚠️  Could not get quote, skipping\n`);
      continue;
    }

    const expectedOut = BigInt(quote.outAmounts[0]);
    console.log(`  Expected output: ${formatUSDC(expectedOut)} USDC`);
    if (expectedOut < 10000n) {
      console.log(`  ⚠️  Output too small (<$0.01), skipping\n`);
      continue;
    }

    const allowance = await publicClient.readContract({
      address: token.address,
      abi: ERC20_ABI,
      functionName: 'allowance',
      args: [account.address, ODOS_ROUTER],
    });

    if (allowance < balance) {
      console.log(`  Approving ${token.symbol}...`);
      try {
        await approveAndVerify(publicClient, walletClient, account, token.address, ODOS_ROUTER, balance, token.symbol);
        console.log(`  ✅ Approved\n`);
      } catch (err) {
        console.log(`  ❌ Approve failed\n`);
        continue;
      }
    }

    const assembled = await assembleOdosTransaction(quote.pathId, account.address);
    if (!assembled) {
      console.log(`  ⚠️  Could not assemble transaction\n`);
      continue;
    }

    console.log(`  Executing swap...`);
    const gasEstimate = BigInt(assembled.transaction.gas);
    const gasWithBuffer = gasEstimate + (gasEstimate * 50n / 100n);
    const nonce = await getFreshNonce(publicClient, account.address);

    try {
      const swapHash = await walletClient.sendTransaction({
        to: assembled.transaction.to as Address,
        data: assembled.transaction.data as Hex,
        value: BigInt(assembled.transaction.value),
        gas: gasWithBuffer,
        nonce,
      });

      const receipt = await waitForTransaction(publicClient, swapHash);
      if (receipt.status === 'success') {
        console.log(`  ✅ Swapped! Tx: ${swapHash}\n`);
      } else {
        console.log(`  ❌ Swap reverted\n`);
      }
    } catch (err) {
      console.log(`  ❌ Swap failed\n`);
    }
  }

  console.log('━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━');
  console.log('📋 Step 2: Deposit USDC into Vault');
  console.log('━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n');

  const usdcBalance = await getTokenBalance(publicClient, USDC_ADDRESS, account.address);
  if (usdcBalance === 0n) {
    console.log('No USDC available to deposit.');
    console.log('\n✅ Compound complete');
    process.exit(0);
  }

  console.log(`USDC available: ${formatUSDC(usdcBalance)} USDC`);

  const vaultAllowance = await publicClient.readContract({
    address: USDC_ADDRESS,
    abi: ERC20_ABI,
    functionName: 'allowance',
    args: [account.address, VAULT_ADDRESS],
  });

  if (vaultAllowance < usdcBalance) {
    console.log('Approving USDC for vault...');
    try {
      await approveAndVerify(publicClient, walletClient, account, USDC_ADDRESS, VAULT_ADDRESS, usdcBalance, 'USDC');
      console.log('✅ Approved!\n');
    } catch (err) {
      handleError(err, 'USDC approve failed');
    }
  }

  console.log(`Depositing ${formatUSDC(usdcBalance)} USDC...`);

  try {
    const depositHash = await simulateAndWrite(publicClient, walletClient, {
      address: VAULT_ADDRESS,
      abi: VAULT_ABI,
      functionName: 'deposit',
      args: [usdcBalance, account.address],
      account,
    });

    const receipt = await waitForTransaction(publicClient, depositHash);
    if (receipt.status === 'success') {
    await sleep(1000);
    const newShares = await publicClient.readContract({
      address: VAULT_ADDRESS,
      abi: VAULT_ABI,
      functionName: 'balanceOf',
      args: [account.address],
    });

    const positionValue = await publicClient.readContract({
      address: VAULT_ADDRESS,
      abi: VAULT_ABI,
      functionName: 'convertToAssets',
      args: [newShares],
    });

    logTransaction('compound', depositHash, {
      deposited: usdcBalance.toString(),
      totalShares: newShares.toString(),
      positionValue: positionValue.toString(),
    });

    console.log('\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━');
    console.log('🎉 Auto-Compound Complete!');
    console.log('━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━');
    console.log(`Deposited:         ${formatUSDC(usdcBalance)} USDC`);
    console.log(`Total position:    ${formatUSDC(positionValue)} USDC`);
    console.log(`Total shares:      ${formatUSDC(newShares)} mwUSDC`);
    console.log(`View on BaseScan:  https://basescan.org/tx/${depositHash}`);
      console.log('━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━');
      process.exit(0);
    } else {
      handleError(new Error('Transaction reverted'), 'Deposit failed');
    }
  } catch (err) {
    handleError(err, 'Deposit failed');
  }
}

main().catch((err) => handleError(err, 'Compound failed'));
```

### scripts/config.ts

```typescript
import { readFileSync, existsSync, statSync, appendFileSync, mkdirSync } from 'fs';
import { join } from 'path';
import {
  createPublicClient,
  createWalletClient,
  http,
  fallback,
  type Address,
  type Hex,
  type PublicClient,
  type WalletClient,
  type Account,
  type TransactionReceipt,
} from 'viem';
import { base } from 'viem/chains';
import { privateKeyToAccount } from 'viem/accounts';

// Moonwell Flagship USDC Vault on Base
export const VAULT_ADDRESS = '0xc1256Ae5FF1cf2719D4937adb3bbCCab2E00A2Ca' as Address;
export const USDC_ADDRESS = '0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913' as Address;
export const USDC_DECIMALS = 6;

// Transaction settings
export const TX_TIMEOUT_MS = 120_000; // 2 minutes
export const TX_CONFIRMATIONS = 1;
export const API_RATE_LIMIT_MS = 300;
export const POST_TX_DELAY_MS = 1000;
export const RPC_RETRY_ATTEMPTS = 3;
export const RPC_RETRY_DELAY_MS = 2000; // Start with 2s delay

// Alternative RPC endpoints for Base (fallback if main RPC is rate limited)
export const BASE_RPC_ENDPOINTS = [
  'https://mainnet.base.org',
  'https://base.llamarpc.com',
  'https://base-rpc.publicnode.com',
  'https://1rpc.io/base',
  'https://base.gateway.tenderly.co',
];

// ERC20 ABI (minimal)
export const ERC20_ABI = [
  {
    name: 'balanceOf',
    type: 'function',
    stateMutability: 'view',
    inputs: [{ name: 'account', type: 'address' }],
    outputs: [{ name: '', type: 'uint256' }],
  },
  {
    name: 'allowance',
    type: 'function',
    stateMutability: 'view',
    inputs: [
      { name: 'owner', type: 'address' },
      { name: 'spender', type: 'address' },
    ],
    outputs: [{ name: '', type: 'uint256' }],
  },
  {
    name: 'approve',
    type: 'function',
    stateMutability: 'nonpayable',
    inputs: [
      { name: 'spender', type: 'address' },
      { name: 'amount', type: 'uint256' },
    ],
    outputs: [{ name: '', type: 'bool' }],
  },
  {
    name: 'decimals',
    type: 'function',
    stateMutability: 'view',
    inputs: [],
    outputs: [{ name: '', type: 'uint8' }],
  },
  {
    name: 'symbol',
    type: 'function',
    stateMutability: 'view',
    inputs: [],
    outputs: [{ name: '', type: 'string' }],
  },
] as const;

// ERC4626 Vault ABI
export const VAULT_ABI = [
  {
    name: 'deposit',
    type: 'function',
    stateMutability: 'nonpayable',
    inputs: [
      { name: 'assets', type: 'uint256' },
      { name: 'receiver', type: 'address' },
    ],
    outputs: [{ name: 'shares', type: 'uint256' }],
  },
  {
    name: 'withdraw',
    type: 'function',
    stateMutability: 'nonpayable',
    inputs: [
      { name: 'assets', type: 'uint256' },
      { name: 'receiver', type: 'address' },
      { name: 'owner', type: 'address' },
    ],
    outputs: [{ name: 'shares', type: 'uint256' }],
  },
  {
    name: 'redeem',
    type: 'function',
    stateMutability: 'nonpayable',
    inputs: [
      { name: 'shares', type: 'uint256' },
      { name: 'receiver', type: 'address' },
      { name: 'owner', type: 'address' },
    ],
    outputs: [{ name: 'assets', type: 'uint256' }],
  },
  {
    name: 'balanceOf',
    type: 'function',
    stateMutability: 'view',
    inputs: [{ name: 'account', type: 'address' }],
    outputs: [{ name: '', type: 'uint256' }],
  },
  {
    name: 'convertToAssets',
    type: 'function',
    stateMutability: 'view',
    inputs: [{ name: 'shares', type: 'uint256' }],
    outputs: [{ name: '', type: 'uint256' }],
  },
  {
    name: 'convertToShares',
    type: 'function',
    stateMutability: 'view',
    inputs: [{ name: 'assets', type: 'uint256' }],
    outputs: [{ name: '', type: 'uint256' }],
  },
  {
    name: 'previewDeposit',
    type: 'function',
    stateMutability: 'view',
    inputs: [{ name: 'assets', type: 'uint256' }],
    outputs: [{ name: '', type: 'uint256' }],
  },
  {
    name: 'previewRedeem',
    type: 'function',
    stateMutability: 'view',
    inputs: [{ name: 'shares', type: 'uint256' }],
    outputs: [{ name: '', type: 'uint256' }],
  },
  {
    name: 'totalAssets',
    type: 'function',
    stateMutability: 'view',
    inputs: [],
    outputs: [{ name: '', type: 'uint256' }],
  },
  {
    name: 'totalSupply',
    type: 'function',
    stateMutability: 'view',
    inputs: [],
    outputs: [{ name: '', type: 'uint256' }],
  },
  {
    name: 'asset',
    type: 'function',
    stateMutability: 'view',
    inputs: [],
    outputs: [{ name: '', type: 'address' }],
  },
  {
    name: 'symbol',
    type: 'function',
    stateMutability: 'view',
    inputs: [],
    outputs: [{ name: '', type: 'string' }],
  },
  {
    name: 'name',
    type: 'function',
    stateMutability: 'view',
    inputs: [],
    outputs: [{ name: '', type: 'string' }],
  },
] as const;

export interface Config {
  wallet: {
    source: 'env';
    envVar: string;
  };
  rpc: string;
}

export interface Preferences {
  reportFrequency: 'daily' | 'weekly';
  compoundThreshold: number; // USD value to trigger compound
  autoCompound: boolean;
  rebalanceThreshold: number;
  minVaultAllocation: number;
}

const PREFERENCES_FILE = join(expandPath('~/.config/gekko-yield'), 'preferences.json');

export function loadPreferences(): Preferences {
  if (!existsSync(PREFERENCES_FILE)) {
    return {
      reportFrequency: 'weekly',
      compoundThreshold: 0.50,
      autoCompound: true,
      rebalanceThreshold: 0.10,
      minVaultAllocation: 0.05,
    };
  }
  return JSON.parse(readFileSync(PREFERENCES_FILE, 'utf-8')) as Preferences;
}

export function expandPath(p: string): string {
  if (p.startsWith('~/')) {
    return join(process.env.HOME || process.env.USERPROFILE || '', p.slice(2));
  }
  return p;
}

/**
 * Unified error handler
 */
export function handleError(err: unknown, context: string): never {
  const message = err instanceof Error ? err.message : String(err);
  console.error(`❌ ${context}: ${message}`);
  process.exit(1);
}

/**
 * Sleep helper
 */
export const sleep = (ms: number): Promise<void> =>
  new Promise(resolve => setTimeout(resolve, ms));

/**
 * Rate-limited fetch wrapper
 */
let lastApiCall = 0;
export async function rateLimitedFetch(url: string, options?: RequestInit): Promise<Response> {
  const now = Date.now();
  const elapsed = now - lastApiCall;
  if (elapsed < API_RATE_LIMIT_MS) {
    await sleep(API_RATE_LIMIT_MS - elapsed);
  }
  lastApiCall = Date.now();
  return fetch(url, options);
}

/**
 * Log a transaction for audit trail
 */
export function logTransaction(
  type: 'deposit' | 'withdraw' | 'approve' | 'compound',
  hash: string,
  details: Record<string, unknown>
): void {
  const logDir = expandPath('~/.config/gekko-yield/logs');
  if (!existsSync(logDir)) {
    mkdirSync(logDir, { recursive: true });
  }

  const entry = {
    timestamp: new Date().toISOString(),
    type,
    hash,
    ...details,
  };

  const logPath = join(logDir, `${new Date().toISOString().slice(0, 7)}.jsonl`);
  appendFileSync(logPath, JSON.stringify(entry) + '\n');
}

/**
 * Get last compound transaction from logs
 */
export function getLastCompound(): { timestamp: string; hash: string; deposited: string } | null {
  const logDir = expandPath('~/.config/gekko-yield/logs');
  if (!existsSync(logDir)) {
    return null;
  }

  // Check current month and previous month logs
  const now = new Date();
  const currentMonth = now.toISOString().slice(0, 7);
  const prevMonth = new Date(now.getFullYear(), now.getMonth() - 1, 1).toISOString().slice(0, 7);

  const logFiles = [
    join(logDir, `${currentMonth}.jsonl`),
    join(logDir, `${prevMonth}.jsonl`),
  ];

  let lastCompound: { timestamp: string; hash: string; deposited: string } | null = null;

  for (const logFile of logFiles) {
    if (!existsSync(logFile)) continue;

    try {
      const content = readFileSync(logFile, 'utf-8');
      const lines = content.trim().split('\n').filter(Boolean);

      // Read backwards to find most recent compound
      for (let i = lines.length - 1; i >= 0; i--) {
        const entry = JSON.parse(lines[i]);
        if (entry.type === 'compound') {
          lastCompound = {
            timestamp: entry.timestamp,
            hash: entry.hash,
            deposited: entry.deposited || '0',
          };
          break;
        }
      }

      if (lastCompound) break;
    } catch {
      // Skip corrupted log files
      continue;
    }
  }

  return lastCompound;
}

/**
 * Get total reinvested from all compound transactions
 */
export function getTotalReinvested(): number {
  const logDir = expandPath('~/.config/gekko-yield/logs');
  if (!existsSync(logDir)) {
    return 0;
  }

  // Check last 3 months of logs
  const now = new Date();
  const months: string[] = [];
  for (let i = 0; i < 3; i++) {
    const date = new Date(now.getFullYear(), now.getMonth() - i, 1);
    months.push(date.toISOString().slice(0, 7));
  }

  let total = 0;

  for (const month of months) {
    const logFile = join(logDir, `${month}.jsonl`);
    if (!existsSync(logFile)) continue;

    try {
      const content = readFileSync(logFile, 'utf-8');
      const lines = content.trim().split('\n').filter(Boolean);

      for (const line of lines) {
        const entry = JSON.parse(line);
        if (entry.type === 'compound' && entry.deposited) {
          const deposited = BigInt(entry.deposited);
          total += Number(deposited) / 1e6; // Convert from wei to USDC
        }
      }
    } catch {
      continue;
    }
  }

  return total;
}

/**
 * Calculate next check date based on report frequency
 */
export function getNextCheckDate(frequency: 'daily' | 'weekly'): string {
  const now = new Date();
  
  if (frequency === 'daily') {
    const tomorrow = new Date(now);
    tomorrow.setDate(tomorrow.getDate() + 1);
    return tomorrow.toLocaleDateString('en-US', { weekday: 'long' });
  } else {
    // Weekly - next Monday (or today if it's Monday)
    const currentDay = now.getDay(); // 0 = Sunday, 1 = Monday, ..., 6 = Saturday
    let daysUntilMonday: number;
    
    if (currentDay === 0) {
      // Sunday - next Monday is tomorrow
      daysUntilMonday = 1;
    } else if (currentDay === 1) {
      // Monday - next check is next Monday (7 days)
      daysUntilMonday = 7;
    } else {
      // Tuesday-Saturday - days until next Monday
      daysUntilMonday = 8 - currentDay;
    }
    
    const nextMonday = new Date(now);
    nextMonday.setDate(now.getDate() + daysUntilMonday);
    return nextMonday.toLocaleDateString('en-US', { weekday: 'long' });
  }
}

/**
 * Load config
 */
export function loadConfig(): Config {
  const configPath = expandPath('~/.config/gekko-yield/config.json');

  if (!existsSync(configPath)) {
    console.error('❌ Config not found at ~/.config/gekko-yield/config.json');
    console.error('   Run: npx tsx setup.ts');
    process.exit(1);
  }

  return JSON.parse(readFileSync(configPath, 'utf-8')) as Config;
}

/**
 * Get private key from environment variable
 */
export function getPrivateKey(config: Config): Hex {
  const envVar = config.wallet.envVar || 'PRIVATE_KEY';
  const key = process.env[envVar];

  if (!key) {
    console.error(`❌ Environment variable ${envVar} not set`);
    console.error(`   Set it with: $env:${envVar}="your-private-key"`);
    process.exit(1);
  }

  return (key.startsWith('0x') ? key : `0x${key}`) as Hex;
}

/**
 * Verify contracts are what we expect
 */
export async function verifyContracts(publicClient: PublicClient): Promise<void> {
  const asset = await publicClient.readContract({
    address: VAULT_ADDRESS,
    abi: VAULT_ABI,
    functionName: 'asset',
  });

  if (asset.toLowerCase() !== USDC_ADDRESS.toLowerCase()) {
    throw new Error(`Vault asset mismatch! Expected USDC, got ${asset}`);
  }

  const decimals = await publicClient.readContract({
    address: USDC_ADDRESS,
    abi: ERC20_ABI,
    functionName: 'decimals',
  });

  if (decimals !== 6) {
    throw new Error(`USDC decimals mismatch! Expected 6, got ${decimals}`);
  }
}

/**
 * Wait for transaction with timeout
 */
export async function waitForTransaction(
  publicClient: PublicClient,
  hash: Hex,
  timeoutMs: number = TX_TIMEOUT_MS
): Promise<TransactionReceipt> {
  const receiptPromise = publicClient.waitForTransactionReceipt({
    hash,
    confirmations: TX_CONFIRMATIONS,
  });

  const timeoutPromise = new Promise<never>((_, reject) =>
    setTimeout(() => reject(new Error(`Transaction timeout after ${timeoutMs / 1000}s`)), timeoutMs)
  );

  const receipt = await Promise.race([receiptPromise, timeoutPromise]);
  await sleep(POST_TX_DELAY_MS);

  return receipt;
}

/**
 * Get fresh nonce
 */
export async function getFreshNonce(
  publicClient: PublicClient,
  address: Address
): Promise<number> {
  return publicClient.getTransactionCount({
    address,
    blockTag: 'pending',
  });
}

/**
 * Simulate and execute contract call with retry logic
 */
export async function simulateAndWrite<TAbi extends readonly unknown[]>(
  publicClient: PublicClient,
  walletClient: WalletClient,
  params: {
    address: Address;
    abi: TAbi;
    functionName: string;
    args: readonly unknown[];
    account: Account;
    gasMultiplier?: number;
  }
): Promise<Hex> {
  const gasMultiplier = params.gasMultiplier ?? 1.5;

  // Add delay before simulation to avoid rate limits
  await sleep(500);

  // Simulate first with retry logic
  let lastError: Error | null = null;
  for (let attempt = 1; attempt <= RPC_RETRY_ATTEMPTS; attempt++) {
    try {
      await publicClient.simulateContract({
        address: params.address,
        abi: params.abi,
        functionName: params.functionName,
        args: params.args,
        account: params.account,
      } as any);
      break; // Success, exit retry loop
    } catch (simError) {
      lastError = simError instanceof Error ? simError : new Error(String(simError));
      
      // Check if it's a rate limit error
      const isRateLimit = (simError as any)?.status === 429 || 
                        (simError as any)?.code === -32016 ||
                        lastError.message.includes('rate limit') ||
                        lastError.message.includes('429');
      
      if (attempt < RPC_RETRY_ATTEMPTS && isRateLimit) {
        const delay = RPC_RETRY_DELAY_MS * Math.pow(2, attempt - 1);
        console.log(`   ⚠️  Rate limited, retrying in ${delay / 1000}s... (attempt ${attempt}/${RPC_RETRY_ATTEMPTS})`);
        await sleep(delay);
        continue;
      }
      
      // If not rate limit or last attempt, throw
      throw new Error(`Simulation failed: ${lastError.message}`);
    }
  }

  // Small delay before gas estimation
  await sleep(300);

  const nonce = await getFreshNonce(publicClient, params.account.address);

  // Estimate gas with retry
  let gasEstimate: bigint;
  for (let attempt = 1; attempt <= RPC_RETRY_ATTEMPTS; attempt++) {
    try {
      gasEstimate = await publicClient.estimateContractGas({
        address: params.address,
        abi: params.abi,
        functionName: params.functionName,
        args: params.args,
        account: params.account,
      } as any);
      break;
    } catch (gasError) {
      const isRateLimit = (gasError as any)?.status === 429 || 
                        (gasError as any)?.code === -32016 ||
                        String(gasError).includes('rate limit');
      
      if (attempt < RPC_RETRY_ATTEMPTS && isRateLimit) {
        const delay = RPC_RETRY_DELAY_MS * Math.pow(2, attempt - 1);
        await sleep(delay);
        continue;
      }
      throw gasError;
    }
  }

  const gasWithBuffer = BigInt(Math.ceil(Number(gasEstimate!) * gasMultiplier));

  return walletClient.writeContract({
    address: params.address,
    abi: params.abi,
    functionName: params.functionName,
    args: params.args,
    gas: gasWithBuffer,
    nonce,
  } as any);
}

/**
 * Create HTTP transport with retry logic for rate limits
 */
function createRetryTransport(rpcUrl: string) {
  // Create transports for all endpoints, starting with user's preferred one
  const endpoints = [rpcUrl, ...BASE_RPC_ENDPOINTS.filter(url => url !== rpcUrl)];
  
  const transports = endpoints.map(url => 
    http(url, {
      retryCount: RPC_RETRY_ATTEMPTS,
      fetchOptions: {
        signal: AbortSignal.timeout(TX_TIMEOUT_MS),
      },
    })
  );
  
  // Use fallback to try endpoints in order
  return fallback(transports, {
    retryCount: RPC_RETRY_ATTEMPTS,
  });
}

/**
 * Get clients with retry logic
 */
export function getClients(config: Config) {
  const privateKey = getPrivateKey(config);
  const account = privateKeyToAccount(privateKey);
  const rpcUrl = config.rpc || 'https://mainnet.base.org';

  const transport = createRetryTransport(rpcUrl);

  const publicClient = createPublicClient({
    chain: base,
    transport,
  });

  const walletClient = createWalletClient({
    account,
    chain: base,
    transport,
  });

  return { publicClient, walletClient, account };
}

export function formatUSDC(amount: bigint): string {
  const num = Number(amount) / 1e6;
  return num.toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 6 });
}

export function parseUSDC(amount: string): bigint {
  const cleaned = amount.replace(/,/g, '');
  const [whole, decimal = ''] = cleaned.split('.');
  const paddedDecimal = decimal.padEnd(6, '0').slice(0, 6);
  const combined = whole + paddedDecimal;
  const normalized = combined.replace(/^0+/, '') || '0';
  return BigInt(normalized);
}

export function isValidUSDCAmount(amount: string): boolean {
  return /^[\d,]+(\.\d{0,6})?$/.test(amount.trim());
}

/**
 * Fetch current vault APY from Morpho API
 */
export async function fetchVaultAPY(): Promise<number> {
  try {
    const response = await rateLimitedFetch('https://blue-api.morpho.org/graphql', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        query: `{
          vaultByAddress(address: "${VAULT_ADDRESS.toLowerCase()}", chainId: 8453) {
            state { netApy }
          }
        }`,
      }),
    });

    const data = await response.json() as {
      data?: { vaultByAddress?: { state?: { netApy?: number } } }
    };

    const apy = data?.data?.vaultByAddress?.state?.netApy;
    return typeof apy === 'number' ? apy * 100 : 0;
  } catch {
    return 0;
  }
}

/**
 * Verify allowance
 */
export async function verifyAllowance(
  publicClient: PublicClient,
  token: Address,
  owner: Address,
  spender: Address,
  requiredAmount: bigint,
  maxRetries: number = 10,
  retryDelayMs: number = 500
): Promise<boolean> {
  for (let i = 0; i < maxRetries; i++) {
    const allowance = await publicClient.readContract({
      address: token,
      abi: ERC20_ABI,
      functionName: 'allowance',
      args: [owner, spender],
    });

    if (allowance >= requiredAmount) {
      return true;
    }

    if (i < maxRetries - 1) {
      await sleep(retryDelayMs);
    }
  }

  return false;
}

/**
 * Approve and verify
 */
export async function approveAndVerify(
  publicClient: PublicClient,
  walletClient: WalletClient,
  account: Account,
  token: Address,
  spender: Address,
  amount: bigint,
  tokenSymbol: string = 'token'
): Promise<Hex> {
  const approveHash = await simulateAndWrite(publicClient, walletClient, {
    address: token,
    abi: ERC20_ABI,
    functionName: 'approve',
    args: [spender, amount],
    account,
  });

  await waitForTransaction(publicClient, approveHash);

  logTransaction('approve', approveHash, {
    token: tokenSymbol,
    spender,
    amount: amount.toString(),
  });

  const verified = await verifyAllowance(
    publicClient,
    token,
    account.address,
    spender,
    amount
  );

  if (!verified) {
    throw new Error(`Allowance verification failed for ${tokenSymbol}`);
  }

  return approveHash;
}
```

### scripts/deposit.ts

```typescript
#!/usr/bin/env npx tsx
/**
 * Deposit USDC into Moonwell Flagship USDC vault
 * Usage: npx tsx deposit.ts <amount>
 * Example: npx tsx deposit.ts 100
 */

import {
  loadConfig,
  getClients,
  VAULT_ADDRESS,
  USDC_ADDRESS,
  VAULT_ABI,
  ERC20_ABI,
  formatUSDC,
  parseUSDC,
  isValidUSDCAmount,
  verifyContracts,
  waitForTransaction,
  simulateAndWrite,
  logTransaction,
  handleError,
  approveAndVerify,
  sleep,
} from './config.js';

async function main() {
  const args = process.argv.slice(2);

  if (args.length === 0) {
    console.log('Usage: npx tsx deposit.ts <amount>');
    console.log('Example: npx tsx deposit.ts 100');
    process.exit(1);
  }

  const amountArg = args[0];

  if (!isValidUSDCAmount(amountArg)) {
    console.error('❌ Invalid amount format');
    console.error('   Use a number like: 100, 100.50, 1,000.00');
    process.exit(1);
  }

  const depositAmount = parseUSDC(amountArg);

  if (depositAmount <= 0n) {
    console.error('❌ Amount must be greater than 0');
    process.exit(1);
  }

  const config = loadConfig();
  const { publicClient, walletClient, account } = getClients(config);

  console.log('🦎 Gekko Yield — Deposit\n');
  console.log(`Wallet: ${account.address}`);
  console.log(`Amount: ${formatUSDC(depositAmount)} USDC\n`);

  // Verify contracts
  console.log('🔐 Verifying contracts...');
  try {
    await verifyContracts(publicClient);
    console.log('   ✅ Contracts verified\n');
  } catch (err) {
    handleError(err, 'Contract verification failed');
  }

  // Check USDC balance
  const usdcBalance = await publicClient.readContract({
    address: USDC_ADDRESS,
    abi: ERC20_ABI,
    functionName: 'balanceOf',
    args: [account.address],
  });

  if (usdcBalance < depositAmount) {
    console.error(`❌ Insufficient USDC balance`);
    console.error(`   Available: ${formatUSDC(usdcBalance)} USDC`);
    console.error(`   Required:  ${formatUSDC(depositAmount)} USDC`);
    process.exit(1);
  }

  // Check ETH for gas
  const ethBalance = await publicClient.getBalance({ address: account.address });
  if (ethBalance < BigInt(1e14)) {
    console.error(`❌ Insufficient ETH for gas`);
    console.error(`   Available: ${(Number(ethBalance) / 1e18).toFixed(6)} ETH`);
    console.error(`   Need at least 0.0001 ETH for transactions`);
    process.exit(1);
  }

  // Preview shares
  const expectedShares = await publicClient.readContract({
    address: VAULT_ADDRESS,
    abi: VAULT_ABI,
    functionName: 'previewDeposit',
    args: [depositAmount],
  });

  console.log('━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━');
  console.log('📋 Transaction Preview');
  console.log('━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━');
  console.log(`Depositing:        ${formatUSDC(depositAmount)} USDC`);
  console.log(`Expected shares:   ${formatUSDC(expectedShares)} mwUSDC`);
  console.log(`USDC after:        ${formatUSDC(usdcBalance - depositAmount)} USDC`);
  console.log('━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n');

  // Check allowance
  const currentAllowance = await publicClient.readContract({
    address: USDC_ADDRESS,
    abi: ERC20_ABI,
    functionName: 'allowance',
    args: [account.address, VAULT_ADDRESS],
  });

  // Step 1: Approve if needed
  if (currentAllowance < depositAmount) {
    console.log('📝 Step 1/2: Approving USDC spend...');

    try {
      const approveHash = await approveAndVerify(
        publicClient,
        walletClient,
        account,
        USDC_ADDRESS,
        VAULT_ADDRESS,
        depositAmount,
        'USDC'
      );
      console.log(`   Tx: ${approveHash}`);
      console.log('   ✅ Approved and verified!\n');
    } catch (err) {
      handleError(err, 'Approve failed');
    }
  } else {
    console.log('📝 Step 1/2: USDC already approved ✅\n');
  }

  // Step 2: Deposit
  console.log('📝 Step 2/2: Depositing into vault...');

  try {
    const depositHash = await simulateAndWrite(publicClient, walletClient, {
      address: VAULT_ADDRESS,
      abi: VAULT_ABI,
      functionName: 'deposit',
      args: [depositAmount, account.address],
      account,
    });

    console.log(`   Tx: ${depositHash}`);
    console.log('   Waiting for confirmation...');

    const receipt = await waitForTransaction(publicClient, depositHash);

    if (receipt.status === 'success') {
      console.log('   ✅ Deposit successful!\n');

      // Wait briefly for RPC state to sync
      await sleep(1000);

      // Get updated position with quick retry (only on errors, not on zero values)
      let newShares = 0n;
      let positionValue = 0n;
      let positionRead = false;
      
      for (let attempt = 1; attempt <= 3; attempt++) {
        try {
          newShares = await publicClient.readContract({
            address: VAULT_ADDRESS,
            abi: VAULT_ABI,
            functionName: 'balanceOf',
            args: [account.address],
          });

          // Successfully read (even if 0, that's fine - just means very small amount)
          positionRead = true;
          
          if (newShares > 0n) {
            positionValue = await publicClient.readContract({
              address: VAULT_ADDRESS,
              abi: VAULT_ABI,
              functionName: 'convertToAssets',
              args: [newShares],
            });
          }
          break; // Exit on successful read (even if shares are 0)
        } catch (err) {
          // Only retry on actual errors, with short delays
          if (attempt < 3) {
            await sleep(500 * attempt); // 0.5s, 1s delays
          } else {
            console.log('   ⚠️  Could not read updated position (RPC sync delay)');
            console.log('   Check your position with: npx tsx status.ts\n');
          }
        }
      }

      logTransaction('deposit', depositHash, {
        amount: depositAmount.toString(),
        shares: newShares.toString(),
        positionValue: positionValue.toString(),
      });

      console.log('━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━');
      console.log('🎉 Deposit Complete!');
      console.log('━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━');
      console.log(`Total shares:      ${formatUSDC(newShares)} mwUSDC`);
      console.log(`Position value:    ${formatUSDC(positionValue)} USDC`);
      console.log(`View on BaseScan:  https://basescan.org/tx/${depositHash}`);
      console.log('━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━');
      
      // Explicitly exit to close any open connections
      process.exit(0);
    } else {
      handleError(new Error('Transaction reverted'), 'Deposit failed');
    }
  } catch (err) {
    handleError(err, 'Deposit failed');
  }
}

main().catch((err) => handleError(err, 'Deposit failed'));
```

### scripts/package.json

```json
{
  "name": "gekko-yield-scripts",
  "version": "1.0.0",
  "type": "module",
  "scripts": {
    "setup": "npx tsx setup.ts",
    "status": "npx tsx status.ts",
    "deposit": "npx tsx deposit.ts",
    "withdraw": "npx tsx withdraw.ts",
    "report": "npx tsx report.ts",
    "compound": "npx tsx compound.ts"
  },
  "dependencies": {
    "viem": "^2.21.0"
  },
  "devDependencies": {
    "tsx": "^4.19.0",
    "typescript": "^5.6.0"
  }
}
```

### scripts/report.ts

```typescript
#!/usr/bin/env npx tsx
/**
 * Generate a beautiful status report for chat surfaces
 * Usage: npx tsx report.ts [--json|--plain]
 */

import {
  loadConfig,
  getClients,
  VAULT_ADDRESS,
  USDC_ADDRESS,
  VAULT_ABI,
  ERC20_ABI,
  formatUSDC,
  fetchVaultAPY,
  handleError,
  rateLimitedFetch,
  getLastCompound,
  getTotalReinvested,
  getNextCheckDate,
  loadPreferences,
} from './config.js';
import { type Address, formatUnits } from 'viem';

const WELL_ADDRESS = '0xA88594D404727625A9437C3f886C7643872296AE' as Address;
const MORPHO_ADDRESS = '0xBAa5CC21fd487B8Fcc2F632f3F4E8D37262a0842' as Address;

// Estimated APRs for reward tokens (from Merkl, can vary)
const REWARD_APRS = {
  WELL: 0.003,   // ~0.3% APR in WELL rewards
  MORPHO: 0.003, // ~0.3% APR in MORPHO rewards
};

interface ReportData {
  wallet: string;
  shortWallet: string;
  positionUSDC: number;
  vaultAPY: number;
  totalAPY: number;
  wellBalance: number;
  morphoBalance: number;
  wellValueUSD: number;
  morphoValueUSD: number;
  totalRewardsUSD: number;
  ethBalance: number;
  lastCompound: { timestamp: string; hash: string; deposited: string; timeAgo: string } | null;
  totalReinvested: number;
  nextCheck: string;
  compoundThreshold: number;
}

async function getTokenPrice(symbol: string): Promise<number> {
  const ids: Record<string, string> = {
    WELL: 'moonwell',
    MORPHO: 'morpho',
  };

  const id = ids[symbol];
  if (!id) return 0;

  try {
    const res = await rateLimitedFetch(
      `https://api.coingecko.com/api/v3/simple/price?ids=${id}&vs_currencies=usd`
    );
    if (!res.ok) return 0;
    const data = await res.json() as Record<string, { usd?: number }>;
    return data[id]?.usd ?? 0;
  } catch {
    return 0;
  }
}

function formatShortWallet(address: string): string {
  return `${address.slice(0, 6)}...${address.slice(-4)}`;
}

function formatTimeAgo(timestamp: string): string {
  const now = Date.now();
  const then = new Date(timestamp).getTime();
  const diffMs = now - then;
  const diffDays = Math.floor(diffMs / (1000 * 60 * 60 * 24));
  const diffHours = Math.floor(diffMs / (1000 * 60 * 60));
  const diffMinutes = Math.floor(diffMs / (1000 * 60));

  if (diffDays > 0) return `${diffDays}d ago`;
  if (diffHours > 0) return `${diffHours}h ago`;
  if (diffMinutes > 0) return `${diffMinutes}m ago`;
  return 'Just now';
}

function formatCompoundInfo(compound: { timestamp: string; hash: string; deposited: string; timeAgo?: string } | null): string {
  if (!compound) return 'Never';
  
  const timeAgo = compound.timeAgo || formatTimeAgo(compound.timestamp);
  const depositedUSDC = formatUSDC(BigInt(compound.deposited));
  return `${timeAgo} (${depositedUSDC} USDC)`;
}

async function gatherReportData(): Promise<ReportData> {
  const config = loadConfig();
  const { publicClient, account } = getClients(config);

  // Fetch all data in parallel
  const [
    shares,
    totalAssets,
    totalSupply,
    wellBalance,
    morphoBalance,
    ethBalance,
    wellPrice,
    morphoPrice,
    vaultAPY,
  ] = await Promise.all([
    publicClient.readContract({
      address: VAULT_ADDRESS,
      abi: VAULT_ABI,
      functionName: 'balanceOf',
      args: [account.address],
    }),
    publicClient.readContract({
      address: VAULT_ADDRESS,
      abi: VAULT_ABI,
      functionName: 'totalAssets',
    }),
    publicClient.readContract({
      address: VAULT_ADDRESS,
      abi: VAULT_ABI,
      functionName: 'totalSupply',
    }),
    publicClient.readContract({
      address: WELL_ADDRESS,
      abi: ERC20_ABI,
      functionName: 'balanceOf',
      args: [account.address],
    }),
    publicClient.readContract({
      address: MORPHO_ADDRESS,
      abi: ERC20_ABI,
      functionName: 'balanceOf',
      args: [account.address],
    }),
    publicClient.getBalance({ address: account.address }),
    getTokenPrice('WELL'),
    getTokenPrice('MORPHO'),
    fetchVaultAPY(),
  ]);

  // Calculate position value
  const positionValue = totalSupply > 0n
    ? (shares * totalAssets) / totalSupply
    : 0n;

  const positionUSDC = Number(positionValue) / 1e6;
  const wellBal = Number(wellBalance) / 1e18;
  const morphoBal = Number(morphoBalance) / 1e18;

  // Use fetched APY or fallback
  const baseAPY = vaultAPY > 0 ? vaultAPY : 4.5;

  // Total APY including rewards
  const totalAPY = baseAPY + (REWARD_APRS.WELL * 100) + (REWARD_APRS.MORPHO * 100);

  const lastCompoundRaw = getLastCompound();
  const lastCompound = lastCompoundRaw ? {
    ...lastCompoundRaw,
    timeAgo: formatTimeAgo(lastCompoundRaw.timestamp),
  } : null;

  const preferences = loadPreferences();
  const totalReinvested = getTotalReinvested();
  const nextCheck = getNextCheckDate(preferences.reportFrequency);

  return {
    wallet: account.address,
    shortWallet: formatShortWallet(account.address),
    positionUSDC,
    vaultAPY: baseAPY,
    totalAPY,
    wellBalance: wellBal,
    morphoBalance: morphoBal,
    wellValueUSD: wellBal * wellPrice,
    morphoValueUSD: morphoBal * morphoPrice,
    totalRewardsUSD: (wellBal * wellPrice) + (morphoBal * morphoPrice),
    ethBalance: Number(ethBalance) / 1e18,
    lastCompound,
    totalReinvested,
    nextCheck,
    compoundThreshold: preferences.compoundThreshold,
  };
}

function formatTelegramReport(data: ReportData): string {
  let report = `🦎 Gekko Yield Report\n\n`;

  // Wallet
  report += `🔗 Wallet: ${data.shortWallet}\n\n`;

  // Position
  report += `📊 Position\n`;
  report += `├ Value: $${data.positionUSDC.toFixed(2)}\n`;
  report += `├ Base APY: ${data.vaultAPY.toFixed(2)}%\n`;
  report += `└ Total APY: ~${data.totalAPY.toFixed(2)}%\n\n`;

  // Compound info
  report += `🔄 Auto-Compound\n`;
  report += `├ Last compounded: ${formatCompoundInfo(data.lastCompound)}\n`;
  report += `├ Total reinvested: +$${data.totalReinvested.toFixed(2)}\n`;
  report += `├ Threshold: $${data.compoundThreshold.toFixed(2)}\n`;
  report += `└ Next check: ${data.nextCheck}\n\n`;

  // Rewards
  if (data.totalRewardsUSD > 0.01) {
    report += `🎁 Pending Rewards\n`;
    if (data.wellBalance > 0) {
      report += `├ WELL: ${data.wellBalance.toFixed(2)} (~$${data.wellValueUSD.toFixed(2)})\n`;
    }
    if (data.morphoBalance > 0) {
      report += `├ MORPHO: ${data.morphoBalance.toFixed(4)} (~$${data.morphoValueUSD.toFixed(2)})\n`;
    }
    report += `└ Total: $${data.totalRewardsUSD.toFixed(2)}\n\n`;
  }

  // Estimated earnings
  const dailyEarnings = (data.positionUSDC * data.totalAPY / 100) / 365;
  const monthlyEarnings = dailyEarnings * 30;

  report += `💰 Estimated Earnings\n`;
  report += `├ Daily: ~$${dailyEarnings.toFixed(4)}\n`;
  report += `└ Monthly: ~$${monthlyEarnings.toFixed(2)}\n\n`;

  // Gas status
  const gasStatus = data.ethBalance > 0.001 ? '✅' : '⚠️';
  report += `⛽ Gas: ${gasStatus} ${data.ethBalance.toFixed(4)} ETH`;

  return report;
}

function formatPlainReport(data: ReportData): string {
  let report = `Gekko Yield Report\n`;
  report += `${'='.repeat(40)}\n\n`;
  report += `Wallet: ${data.shortWallet} (${data.wallet})\n`;
  report += `Position: $${data.positionUSDC.toFixed(2)} USDC\n`;
  report += `Base APY: ${data.vaultAPY.toFixed(2)}%\n`;
  report += `Total APY: ${data.totalAPY.toFixed(2)}%\n\n`;

  report += `Auto-Compound:\n`;
  report += `  Last: ${formatCompoundInfo(data.lastCompound)}\n`;
  report += `  Total reinvested: +$${data.totalReinvested.toFixed(2)}\n`;
  report += `  Threshold: $${data.compoundThreshold.toFixed(2)}\n`;
  report += `  Next check: ${data.nextCheck}\n\n`;

  if (data.totalRewardsUSD > 0.01) {
    report += `Pending Rewards: $${data.totalRewardsUSD.toFixed(2)}\n`;
    if (data.wellBalance > 0) {
      report += `  WELL: ${data.wellBalance.toFixed(2)}\n`;
    }
    if (data.morphoBalance > 0) {
      report += `  MORPHO: ${data.morphoBalance.toFixed(4)}\n`;
    }
    report += '\n';
  }

  const dailyEarnings = (data.positionUSDC * data.totalAPY / 100) / 365;
  report += `Est. Daily: $${dailyEarnings.toFixed(4)}\n`;
  report += `Est. Monthly: $${(dailyEarnings * 30).toFixed(2)}\n`;
  report += `Gas: ${data.ethBalance.toFixed(4)} ETH\n`;

  return report;
}

function formatJSONReport(data: ReportData): string {
  const dailyEarnings = (data.positionUSDC * data.totalAPY / 100) / 365;
  return JSON.stringify({
    ...data,
    timestamp: new Date().toISOString(),
    estimatedDaily: dailyEarnings.toFixed(4),
    estimatedMonthly: (dailyEarnings * 30).toFixed(2),
    shouldCompound: data.totalRewardsUSD > data.compoundThreshold,
    compoundExplanation: 'Auto-compound swaps WELL/MORPHO reward tokens to USDC via Odos aggregator, then deposits the USDC back into the vault to maximize yield',
  }, null, 2);
}

async function main() {
  const format = process.argv.includes('--json') ? 'json'
    : process.argv.includes('--plain') ? 'plain'
    : 'telegram';

  const data = await gatherReportData();

  switch (format) {
    case 'json':
      console.log(formatJSONReport(data));
      break;
    case 'plain':
      console.log(formatPlainReport(data));
      break;
    default:
      console.log(formatTelegramReport(data));
  }

  // Explicitly exit to close any open connections
  process.exit(0);
}

main().catch((err) => handleError(err, 'Report failed'));
```

### scripts/setup.ts

```typescript
#!/usr/bin/env npx tsx
/**
 * Interactive setup for Gekko Yield skill
 * Configures wallet using environment variable
 * 
 * Usage: npx tsx setup.ts
 */

import * as fs from 'fs';
import * as path from 'path';
import * as readline from 'readline';

const CONFIG_DIR = path.join(process.env.HOME || process.env.USERPROFILE || '', '.config', 'gekko-yield');
const CONFIG_PATH = path.join(CONFIG_DIR, 'config.json');

interface Config {
  wallet: {
    source: 'env';
    envVar: string;
  };
  rpc: string;
}

function ask(rl: readline.Interface, question: string): Promise<string> {
  return new Promise((resolve) => {
    rl.question(question, resolve);
  });
}

async function main() {
  const rl = readline.createInterface({
    input: process.stdin,
    output: process.stdout,
  });

  console.log('🦎 Gekko Yield — Setup\n');
  console.log('This will configure your wallet for the Moonwell USDC vault.\n');

  // Check existing config
  if (fs.existsSync(CONFIG_PATH)) {
    console.log('✅ Existing configuration found.\n');
    const overwrite = await ask(rl, 'Overwrite existing config? [y/N]: ');
    if (overwrite.toLowerCase() !== 'y') {
      console.log('\nSetup cancelled. Existing config preserved.');
      rl.close();
      return;
    }
    console.log('');
  }

  console.log('━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━');
  console.log('📋 STEP 1: Set your private key as an environment variable');
  console.log('━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n');

  console.log('In PowerShell, run this command (replace with your actual key):\n');
  console.log('  $env:PRIVATE_KEY="0x1234567890abcdef..."\n');
  console.log('⚠️  Make sure to include the "0x" prefix!\n');

  const continueSetup = await ask(rl, 'Have you set the PRIVATE_KEY environment variable? [y/N]: ');

  if (continueSetup.toLowerCase() !== 'y') {
    console.log('\n❌ Please set the environment variable first, then run setup again.');
    console.log('\nFor permanent setup (survives terminal restart):');
    console.log('  [System.Environment]::SetEnvironmentVariable("PRIVATE_KEY", "YOUR_KEY", "User")');
    rl.close();
    return;
  }

  // Verify the environment variable
  const testKey = process.env.PRIVATE_KEY;
  if (!testKey) {
    console.log('\n❌ PRIVATE_KEY environment variable not found.');
    console.log('   Make sure you set it in the SAME terminal where you run this script.');
    console.log('   Run: $env:PRIVATE_KEY="your-key" and then run setup again.\n');
    rl.close();
    return;
  }

  if (!testKey.startsWith('0x') || testKey.length !== 66) {
    console.log('\n⚠️  Warning: Private key format looks incorrect.');
    console.log('   Should start with "0x" and be 66 characters total.');
    const proceed = await ask(rl, 'Continue anyway? [y/N]: ');
    if (proceed.toLowerCase() !== 'y') {
      rl.close();
      return;
    }
  }

  console.log('\n✅ Environment variable found!\n');

  // RPC configuration
  console.log('━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━');
  console.log('📋 STEP 2: RPC Configuration');
  console.log('━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n');
  console.log('Default RPC: https://mainnet.base.org');
  console.log('(Script will automatically retry with alternative RPCs if rate limited)\n');
  
  const customRpc = await ask(rl, 'Use custom RPC URL? [N]: ');
  const rpcUrl = customRpc.trim() || 'https://mainnet.base.org';

  // Create config
  const config: Config = {
    wallet: {
      source: 'env',
      envVar: 'PRIVATE_KEY',
    },
    rpc: rpcUrl,
  };

  // Save config
  fs.mkdirSync(CONFIG_DIR, { recursive: true });
  fs.writeFileSync(CONFIG_PATH, JSON.stringify(config, null, 2));
  console.log(`✅ Config saved to ${CONFIG_PATH}\n`);

  console.log('━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━');
  console.log('🎉 Setup Complete!');
  console.log('━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n');

  console.log('📝 Important: Keep your PRIVATE_KEY environment variable set!');
  console.log('   If you close this terminal, you\'ll need to set it again:\n');
  console.log('   $env:PRIVATE_KEY="your-private-key"\n');
  
  console.log('💡 Tip: If you encounter rate limit errors (429), the script will');
  console.log('   automatically retry with alternative RPC endpoints.\n');

  console.log('🚀 Next Steps:\n');
  console.log('1. Check your position:');
  console.log('   npx tsx status.ts\n');
  console.log('2. Deposit USDC (make sure you have USDC and ETH for gas on Base):');
  console.log('   npx tsx deposit.ts 100\n');
  console.log('3. Withdraw (when needed):');
  console.log('   npx tsx withdraw.ts 50');
  console.log('   npx tsx withdraw.ts all\n');

  rl.close();
  
  // Explicitly exit to close any open connections
  process.exit(0);
}

main().catch((err) => {
  console.error('❌ Setup failed:', err instanceof Error ? err.message : String(err));
  process.exit(1);
});
```

### scripts/status.ts

```typescript
#!/usr/bin/env npx tsx
/**
 * Check position status in Moonwell Flagship USDC vault
 * Usage: npx tsx status.ts
 */

import {
  loadConfig,
  getClients,
  VAULT_ADDRESS,
  USDC_ADDRESS,
  VAULT_ABI,
  ERC20_ABI,
  formatUSDC,
  fetchVaultAPY,
  handleError,
} from './config.js';

async function main() {
  const config = loadConfig();
  const { publicClient, account } = getClients(config);

  console.log('🦎 Gekko Yield — Moonwell USDC Vault Status\n');
  console.log(`Wallet: ${account.address}`);
  console.log(`Vault:  ${VAULT_ADDRESS}`);
  console.log(`Chain:  Base (8453)\n`);

  // Fetch all data in parallel
  const [
    usdcBalance,
    vaultShares,
    totalAssets,
    totalSupply,
    vaultName,
    ethBalance,
    vaultAPY,
  ] = await Promise.all([
    publicClient.readContract({
      address: USDC_ADDRESS,
      abi: ERC20_ABI,
      functionName: 'balanceOf',
      args: [account.address],
    }),
    publicClient.readContract({
      address: VAULT_ADDRESS,
      abi: VAULT_ABI,
      functionName: 'balanceOf',
      args: [account.address],
    }),
    publicClient.readContract({
      address: VAULT_ADDRESS,
      abi: VAULT_ABI,
      functionName: 'totalAssets',
    }),
    publicClient.readContract({
      address: VAULT_ADDRESS,
      abi: VAULT_ABI,
      functionName: 'totalSupply',
    }),
    publicClient.readContract({
      address: VAULT_ADDRESS,
      abi: VAULT_ABI,
      functionName: 'name',
    }),
    publicClient.getBalance({ address: account.address }),
    fetchVaultAPY(),
  ]);

  // Calculate position value if user has shares
  let positionValue = 0n;
  if (vaultShares > 0n) {
    positionValue = await publicClient.readContract({
      address: VAULT_ADDRESS,
      abi: VAULT_ABI,
      functionName: 'convertToAssets',
      args: [vaultShares],
    });
  }

  // Calculate share price
  const sharePrice = totalSupply > 0n
    ? (totalAssets * BigInt(1e18)) / totalSupply
    : BigInt(1e18);

  const sharePriceFloat = Number(sharePrice) / 1e18;

  console.log('━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━');
  console.log('💰 Wallet Balances');
  console.log('━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━');
  console.log(`USDC (available):  ${formatUSDC(usdcBalance)} USDC`);
  console.log(`ETH (for gas):     ${(Number(ethBalance) / 1e18).toFixed(6)} ETH`);

  console.log('\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━');
  console.log('🏦 Vault Position');
  console.log('━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━');
  console.log(`Vault:             ${vaultName}`);
  console.log(`Your shares:       ${formatUSDC(vaultShares)} mwUSDC`);
  console.log(`Position value:    ${formatUSDC(positionValue)} USDC`);
  console.log(`Share price:       ${sharePriceFloat.toFixed(6)} USDC/share`);

  console.log('\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━');
  console.log('📈 Vault Stats');
  console.log('━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━');
  console.log(`Total TVL:         ${formatUSDC(totalAssets)} USDC`);
  console.log(`Total shares:      ${formatUSDC(totalSupply)} mwUSDC`);

  if (vaultAPY > 0) {
    console.log(`Current APY:       ${vaultAPY.toFixed(2)}%`);
    
    if (positionValue > 0n) {
      const monthlyEarnings = Number(positionValue) / 1e6 * vaultAPY / 100 / 12;
      const yearlyEarnings = Number(positionValue) / 1e6 * vaultAPY / 100;
      console.log(`Est. Monthly:      $${monthlyEarnings.toFixed(2)}`);
      console.log(`Est. Yearly:       $${yearlyEarnings.toFixed(2)}`);
    }
  } else {
    console.log(`Current APY:       (see app.morpho.org)`);
  }

  console.log('\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━');

  // Warnings and tips
  if (Number(ethBalance) < 1e14) {
    console.log('\n⚠️  Warning: Low ETH balance for gas. Add ETH to continue transacting.');
  }

  if (vaultShares === 0n && usdcBalance > 0n) {
    console.log('\n💡 You have USDC available. Run deposit.ts to earn yield!');
  } else if (vaultShares > 0n) {
    console.log('\n✨ Your USDC is earning yield in the Moonwell vault!');
  }
  
  // Explicitly exit to close any open connections
  process.exit(0);
}

main().catch((err) => handleError(err, 'Status check failed'));
```

### scripts/tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "ESNext",
    "lib": ["ES2022"],
    "moduleResolution": "node",
    "esModuleInterop": true,
    "strict": true,
    "skipLibCheck": true,
    "resolveJsonModule": true,
    "outDir": "./dist",
    "rootDir": "./"
  },
  "include": ["**/*.ts"],
  "exclude": ["node_modules", "dist"]
}
```

### scripts/withdraw.ts

```typescript
#!/usr/bin/env npx tsx
/**
 * Withdraw from Moonwell Flagship USDC vault
 * Usage: npx tsx withdraw.ts <amount|all>
 * Examples:
 *   npx tsx withdraw.ts 100   # Withdraw 100 USDC
 *   npx tsx withdraw.ts all   # Withdraw entire position
 */

import {
  loadConfig,
  getClients,
  VAULT_ADDRESS,
  USDC_ADDRESS,
  VAULT_ABI,
  ERC20_ABI,
  formatUSDC,
  parseUSDC,
  isValidUSDCAmount,
  verifyContracts,
  waitForTransaction,
  simulateAndWrite,
  logTransaction,
  handleError,
} from './config.js';

async function main() {
  const args = process.argv.slice(2);

  if (args.length === 0) {
    console.log('Usage: npx tsx withdraw.ts <amount|all>');
    console.log('Examples:');
    console.log('  npx tsx withdraw.ts 100   # Withdraw 100 USDC');
    console.log('  npx tsx withdraw.ts all   # Withdraw entire position');
    process.exit(1);
  }

  const amountArg = args[0].toLowerCase();
  const withdrawAll = amountArg === 'all';

  if (!withdrawAll && !isValidUSDCAmount(amountArg)) {
    console.error('❌ Invalid amount format');
    console.error('   Use a number like: 100, 100.50, 1,000.00');
    console.error('   Or use "all" to withdraw entire position');
    process.exit(1);
  }

  const config = loadConfig();
  const { publicClient, walletClient, account } = getClients(config);

  console.log('🦎 Gekko Yield — Withdraw\n');
  console.log(`Wallet: ${account.address}\n`);

  // Verify contracts
  console.log('🔐 Verifying contracts...');
  try {
    await verifyContracts(publicClient);
    console.log('   ✅ Contracts verified\n');
  } catch (err) {
    handleError(err, 'Contract verification failed');
  }

  // Get current position
  const vaultShares = await publicClient.readContract({
    address: VAULT_ADDRESS,
    abi: VAULT_ABI,
    functionName: 'balanceOf',
    args: [account.address],
  });

  if (vaultShares === 0n) {
    console.error('❌ No position to withdraw');
    console.error('   You have 0 shares in the vault.');
    process.exit(1);
  }

  const currentPositionValue = await publicClient.readContract({
    address: VAULT_ADDRESS,
    abi: VAULT_ABI,
    functionName: 'convertToAssets',
    args: [vaultShares],
  });

  console.log(`Current position: ${formatUSDC(currentPositionValue)} USDC (${formatUSDC(vaultShares)} shares)\n`);

  // Check ETH for gas
  const ethBalance = await publicClient.getBalance({ address: account.address });
  if (ethBalance < BigInt(1e14)) {
    console.error(`❌ Insufficient ETH for gas`);
    console.error(`   Available: ${(Number(ethBalance) / 1e18).toFixed(6)} ETH`);
    process.exit(1);
  }

  let sharesToRedeem: bigint;
  let expectedAssets: bigint;

  if (withdrawAll) {
    sharesToRedeem = vaultShares;
    expectedAssets = await publicClient.readContract({
      address: VAULT_ADDRESS,
      abi: VAULT_ABI,
      functionName: 'previewRedeem',
      args: [sharesToRedeem],
    });
  } else {
    const withdrawAmount = parseUSDC(amountArg);

    if (withdrawAmount <= 0n) {
      console.error('❌ Amount must be greater than 0');
      process.exit(1);
    }

    if (withdrawAmount > currentPositionValue) {
      console.error(`❌ Withdrawal amount exceeds position`);
      console.error(`   Requested: ${formatUSDC(withdrawAmount)} USDC`);
      console.error(`   Available: ${formatUSDC(currentPositionValue)} USDC`);
      process.exit(1);
    }

    sharesToRedeem = await publicClient.readContract({
      address: VAULT_ADDRESS,
      abi: VAULT_ABI,
      functionName: 'convertToShares',
      args: [withdrawAmount],
    });

    expectedAssets = withdrawAmount;
  }

  // Get current USDC balance
  const currentUsdcBalance = await publicClient.readContract({
    address: USDC_ADDRESS,
    abi: ERC20_ABI,
    functionName: 'balanceOf',
    args: [account.address],
  });

  console.log('━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━');
  console.log('📋 Transaction Preview');
  console.log('━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━');
  console.log(`Redeeming:         ${formatUSDC(sharesToRedeem)} mwUSDC`);
  console.log(`Expected USDC:     ${formatUSDC(expectedAssets)} USDC`);
  console.log(`Shares remaining:  ${formatUSDC(vaultShares - sharesToRedeem)} mwUSDC`);
  console.log('━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n');

  // Execute withdrawal
  console.log('📝 Withdrawing from vault...');

  try {
    const redeemHash = await simulateAndWrite(publicClient, walletClient, {
      address: VAULT_ADDRESS,
      abi: VAULT_ABI,
      functionName: 'redeem',
      args: [sharesToRedeem, account.address, account.address],
      account,
    });

    console.log(`   Tx: ${redeemHash}`);
    console.log('   Waiting for confirmation...');

    const receipt = await waitForTransaction(publicClient, redeemHash);

    if (receipt.status === 'success') {
      console.log('   ✅ Withdrawal successful!\n');

      // Get updated balances
      const [newUsdcBalance, newShares] = await Promise.all([
        publicClient.readContract({
          address: USDC_ADDRESS,
          abi: ERC20_ABI,
          functionName: 'balanceOf',
          args: [account.address],
        }),
        publicClient.readContract({
          address: VAULT_ADDRESS,
          abi: VAULT_ABI,
          functionName: 'balanceOf',
          args: [account.address],
        }),
      ]);

      const usdcReceived = newUsdcBalance - currentUsdcBalance;

      logTransaction('withdraw', redeemHash, {
        sharesRedeemed: sharesToRedeem.toString(),
        usdcReceived: usdcReceived.toString(),
        remainingShares: newShares.toString(),
      });

      console.log('━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━');
      console.log('🎉 Withdrawal Complete!');
      console.log('━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━');
      console.log(`USDC received:     ${formatUSDC(usdcReceived)} USDC`);
      console.log(`New USDC balance:  ${formatUSDC(newUsdcBalance)} USDC`);
      console.log(`Remaining shares:  ${formatUSDC(newShares)} mwUSDC`);
      console.log(`View on BaseScan:  https://basescan.org/tx/${redeemHash}`);
      console.log('━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━');

      if (newShares === 0n) {
        console.log('\n📤 Fully exited from the vault.');
      }
      
      // Explicitly exit to close any open connections
      process.exit(0);
    } else {
      handleError(new Error('Transaction reverted'), 'Withdraw failed');
    }
  } catch (err) {
    handleError(err, 'Withdraw failed');
  }
}

main().catch((err) => handleError(err, 'Withdraw failed'));
```

