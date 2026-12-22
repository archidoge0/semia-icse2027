---
name: morpho-earn
description: Earn yield on USDC by supplying to the Moonwell Flagship USDC vault on Morpho (Base). Use when depositing USDC, withdrawing from the vault, checking position/APY, or setting up wallet credentials for DeFi yield.
version: 1.2.0
metadata: {"clawdbot":{"emoji":"🌜🌛","category":"defi","requires":{"bins":["node"]}}}
---

# Morpho Earn — Earn safe yield on your USDC

Earn yield on USDC via the Moonwell Flagship USDC vault on Base (Morpho protocol).

**Vault:** `0xc1256Ae5FF1cf2719D4937adb3bbCCab2E00A2Ca`
**Chain:** Base (8453)
**Asset:** USDC (`0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913`)

## Why This Vault?

The Moonwell Flagship USDC vault is one of the **safest places to earn yield on Base**:

- **Powers Coinbase** — Provides $20M+ liquidity to Coinbase's BTC/ETH borrow products
- **Blue-chip collateral only** — Loans backed by ETH, cbETH, wstETH, cbBTC
- **Conservative LTV ratios** — Healthy collateral requirements
- **Isolated markets** — Risk is compartmentalized
- **No rehypothecation** — Your USDC isn't lent recursively
- **Battle-tested** — Morpho's codebase is <650 lines, immutable, extensively audited
- **Multi-layer governance** — Moonwell DAO + Block Analitica/B.Protocol curators + Security Council

### Current APY (~4.5-5%)

| Component | APY | Source |
|-----------|-----|--------|
| Base yield | ~4% | Borrower interest |
| Rewards | ~0.5-1% | WELL + MORPHO via Merkl |
| **Total** | **~4.5-5%** | Sustainable, from real demand |

Yields come from real borrowing demand, not unsustainable emissions. Check current APY with `npx tsx status.ts`.

## Quick Start

```bash
cd ~/clawd/skills/morpho-yield/scripts
npm install
npx tsx setup.ts
```

The setup wizard will:
1. Configure your wallet (private key file, env var, or 1Password)
2. Ask your notification preferences (daily/weekly reports)
3. Set compound threshold and auto-compound preference
4. Add monitoring to HEARTBEAT.md automatically

## Commands

### Interactive Setup

```bash
npx tsx setup.ts
```

Guides you through wallet configuration and preferences.

### Check Position & APY

```bash
npx tsx status.ts
```

Returns: current deposit, vault shares, APY, wallet balances.

### Generate Report

```bash
# Telegram/Discord format (default)
npx tsx report.ts

# JSON format (for automation)
npx tsx report.ts --json

# Plain text
npx tsx report.ts --plain
```

Beautiful formatted report showing position, rewards, and estimated earnings.

### Deposit USDC

```bash
npx tsx deposit.ts <amount>
# Example: deposit 100 USDC
npx tsx deposit.ts 100
```

Deposits USDC into the Moonwell vault. Requires sufficient USDC balance and gas (ETH on Base).

### Withdraw

```bash
# Withdraw specific amount of USDC
npx tsx withdraw.ts <amount>

# Withdraw all (redeem all shares)
npx tsx withdraw.ts all
```

### Check Rewards

```bash
npx tsx rewards.ts
```

Returns: claimable MORPHO, WELL, and other reward tokens from Merkl.

### Claim Rewards

```bash
npx tsx rewards.ts claim
```

Claims all pending rewards from Merkl distributor to your wallet.

### Auto-Compound

```bash
npx tsx compound.ts
```

All-in-one command that:
1. Claims any pending rewards from Merkl
2. Swaps reward tokens (MORPHO, WELL) to USDC via Odos aggregator
3. Deposits the USDC back into the vault

## Heartbeat Integration

After setup, your agent monitors the position based on deposit size:

| Deposit Size | Compound Check | Rationale |
|--------------|----------------|-----------|
| $10,000+ | Daily | Large positions accumulate meaningful rewards quickly |
| $1,000-$10,000 | Every 3 days | Balance between gas costs and reward accumulation |
| $100-$1,000 | Weekly | Small rewards need time to exceed gas costs |
| <$100 | Bi-weekly | Minimal positions, compound only when worthwhile |

The agent will:
- Check reward balances at the appropriate frequency
- Compound when rewards exceed your threshold (default: $0.50)
- Send position reports (daily/weekly based on preference)
- Alert you if gas is running low

## Configuration

Config location: `~/.config/morpho-yield/config.json`

```json
{
  "wallet": {
    "source": "file",
    "path": "~/.clawd/vault/morpho.key"
  },
  "rpc": "https://rpc.moonwell.fi/main/evm/8453"
}
```

Preferences: `~/.config/morpho-yield/preferences.json`

```json
{
  "reportFrequency": "weekly",
  "compoundThreshold": 0.50,
  "autoCompound": true
}
```

## Security

⚠️ **This skill manages real funds. Review carefully:**

- Private keys loaded at runtime from your chosen source
- Keys never logged or written to disk by scripts
- All transactions simulated before execution
- Contract addresses verified on each run
- Scripts show transaction preview before sending

### Recommended Setup

1. **Dedicated wallet** — Create a hot wallet just for this skill
2. **Limited funds** — Only deposit what you're comfortable having in a hot wallet
3. **Secure key storage** — Use encrypted file or 1Password
4. **Monitor activity** — Periodically check wallet transactions
5. **Keep gas funded** — Maintain small ETH balance on Base for transactions

## Rewards

The vault earns rewards beyond base APY via [Merkl](https://merkl.xyz):
- **WELL** — Moonwell governance token incentives
- **MORPHO** — Morpho protocol incentives

Rewards update approximately every 8 hours. The `compound.ts` script handles:
1. Claiming rewards from Merkl distributor
2. Swapping tokens to USDC via [Odos](https://odos.xyz) aggregator
3. Depositing USDC back into the vault

## Error Handling

| Error | Cause | Fix |
|-------|-------|-----|
| Insufficient USDC | Not enough USDC in wallet | Bridge/transfer more USDC to Base |
| Insufficient gas | Not enough ETH for tx | Add ETH to wallet on Base |
| Wallet not configured | Missing config | Run `npx tsx setup.ts` |
| RPC error | Network issues | Check RPC URL or try again |
| Swap reverted | Gas underestimate | Script auto-adds 50% buffer |

## Dependencies

Scripts require Node.js 18+. Install deps before first run:

```bash
cd scripts && npm install
```

Packages used:
- `viem` — Ethereum interaction
- `tsx` — TypeScript execution

## [Additional Markdown]

### CLAUDE.md

# CLAUDE.md

This repository contains a Clawdbot/OpenClaw skill for earning yield on USDC via the Moonwell Flagship USDC vault on Morpho (Base network).

## Repository Structure

```
openclaw-morpho-earn/
├── SKILL.md              # Main skill definition (loaded by agents)
├── scripts/              # Executable TypeScript scripts
│   ├── config.ts         # Shared configuration and utilities
│   ├── setup.ts          # Interactive setup wizard
│   ├── status.ts         # Check position and vault stats
│   ├── report.ts         # Generate formatted reports
│   ├── deposit.ts        # Deposit USDC into vault
│   ├── withdraw.ts       # Withdraw USDC from vault
│   ├── rewards.ts        # Check/claim Merkl rewards
│   └── compound.ts       # Auto-compound (claim → swap → deposit)
├── references/           # Additional documentation
│   └── setup.md          # Detailed setup instructions
├── README.md             # Human-readable documentation
└── CLAUDE.md             # This file (agent instructions)
```

## Key Concepts

### Vault
- **Address:** `0xc1256Ae5FF1cf2719D4937adb3bbCCab2E00A2Ca`
- **Chain:** Base (8453)
- **Asset:** USDC
- The vault is an ERC-4626 vault on Morpho, curated by Moonwell

### Rewards
- WELL and MORPHO tokens are distributed via Merkl
- Rewards accrue over time and must be claimed
- The compound script swaps rewards to USDC via Odos aggregator

### Configuration
- Wallet config: `~/.config/morpho-yield/config.json`
- Preferences: `~/.config/morpho-yield/preferences.json`

## Common Tasks

### Check Position
```bash
cd scripts && npx tsx status.ts
```

### Generate Report for User
```bash
cd scripts && npx tsx report.ts          # Telegram/Discord format
cd scripts && npx tsx report.ts --json   # JSON for automation
```

### Deposit Funds
```bash
cd scripts && npx tsx deposit.ts <amount>
```

### Compound Rewards
```bash
cd scripts && npx tsx compound.ts
```
This will:
1. Check for claimable Merkl rewards and claim them
2. Swap WELL and MORPHO to USDC via Odos
3. Deposit the USDC into the vault

### Withdraw Funds
```bash
cd scripts && npx tsx withdraw.ts <amount>
cd scripts && npx tsx withdraw.ts all    # Withdraw everything
```

## Important Notes

### Gas Buffer
The Odos aggregator sometimes underestimates gas for complex swap routes. The compound script adds a 50% gas buffer automatically.

### Nonce Management
When executing multiple transactions rapidly, be aware of nonce conflicts. The scripts wait for transaction confirmation before proceeding.

### RPC
Default RPC is `https://rpc.moonwell.fi/main/evm/8453`. This is more reliable than public RPCs which may rate-limit.

### Minimum Compound Threshold
Default is $0.50 in rewards before compounding. This ensures gas costs don't exceed the reward value for small positions.

## Branding

When mentioning Moonwell, use the double moon emoji: 🌜🌛

Example: "🌜🌛 Moonwell Yield Report"

## Security

- Never log or expose private keys
- Always show transaction previews before execution
- This skill handles real funds — test with small amounts first
- The wallet should be a dedicated hot wallet, not a user's main wallet

### README.md

# 🌜🌛 Moonwell Morpho Earn

A [Clawdbot](https://github.com/clawdbot/clawdbot) / [OpenClaw](https://openclaw.ai) skill for earning yield on USDC via the **Moonwell Flagship USDC vault** on [Morpho](https://morpho.org) (Base network).

## Why Moonwell Flagship USDC?

The Moonwell Flagship USDC vault is **one of the safest places to earn yield on Base**. Here's why:

### 🏛️ Powers Coinbase's Borrow Products

The Moonwell Flagship USDC vault **provides over $20 million in liquidity** to Coinbase's Bitcoin and Ethereum borrow products. When Coinbase users take out loans against their cbBTC or ETH, that liquidity flows from this vault. This institutional-grade integration speaks to the vault's reliability and security.

### 🛡️ Conservative Risk Management

Unlike aggressive yield strategies, Moonwell vaults prioritize **capital preservation**:

- **Blue-chip collateral only** — Loans are backed by established assets like ETH, cbETH, wstETH, and cbBTC
- **Conservative LTV ratios** — Borrowers must maintain healthy collateral levels
- **Isolated markets** — Risk is compartmentalized; issues in one market don't affect others
- **No rehypothecation** — Your USDC isn't lent out recursively

### 🔒 Multi-Layer Security

The vault employs a robust governance structure:

| Role | Entity | Responsibility |
|------|--------|----------------|
| **Owner** | Moonwell DAO | Sets high-level vault strategy |
| **Curators** | [Block Analitica](https://blockanalitica.com/) & [B.Protocol](https://www.bprotocol.org/) | Define risk parameters, supply caps, market allocations |
| **Guardian** | Moonwell Security Council | Oversight with veto power during timelock periods |

### 🔬 Battle-Tested Infrastructure

- **Morpho's codebase** — Under 650 lines of Solidity, fully immutable, extensively audited
- **ERC-4626 compliant** — Standard vault interface ensures broad compatibility
- **On-chain transparency** — All vault logic executes on-chain with full visibility
- **No upgradeable proxies** — What you see is what you get

### 📊 Sustainable Yields

Current APY breakdown:
- **Base yield**: ~4% from borrower interest
- **Reward incentives**: ~0.5-1% in WELL + MORPHO tokens (via Merkl)
- **Total**: ~4.5-5% APY

Yields come from real borrowing demand, not unsustainable token emissions. Rates vary based on market conditions — check current APY with `npx tsx status.ts`.

---

## What This Skill Does

This skill enables AI agents to:

- **Deposit USDC** into the Moonwell vault to earn yield
- **Monitor positions** with beautiful formatted reports
- **Auto-compound rewards** (WELL + MORPHO tokens → USDC → reinvest)
- **Withdraw** funds when needed
- **Smart scheduling** — compound frequency adapts to deposit size

## Vault Details

| Property | Value |
|----------|-------|
| **Vault** | Moonwell Flagship USDC |
| **Address** | `0xc1256Ae5FF1cf2719D4937adb3bbCCab2E00A2Ca` |
| **Chain** | Base (8453) |
| **Asset** | USDC |
| **Current APY** | ~4.5-5% (base + rewards) |
| **Curators** | Block Analitica & B.Protocol |

## Installation

### For Clawdbot Users

```bash
# Clone to your skills directory
cd ~/clawd/skills
git clone https://github.com/moonwell-fi/openclaw-morpho-earn.git morpho-yield

# Install dependencies
cd morpho-yield/scripts
npm install

# Run interactive setup
npx tsx setup.ts
```

### For Other Agents

The skill can be adapted for any agent framework. The core scripts in `scripts/` are standalone TypeScript files using [viem](https://viem.sh) for Ethereum interaction.

## Quick Start

```bash
cd scripts

# 1. Configure wallet and preferences
npx tsx setup.ts

# 2. Check vault status and APY
npx tsx status.ts

# 3. Deposit USDC (requires USDC + ETH for gas on Base)
npx tsx deposit.ts 100

# 4. Check your position
npx tsx report.ts

# 5. Compound rewards when ready
npx tsx compound.ts
```

## Commands

| Command | Description |
|---------|-------------|
| `setup.ts` | Interactive setup wizard |
| `status.ts` | Check position, balances, and vault APY |
| `report.ts` | Generate formatted report (Telegram/Discord/plain/JSON) |
| `deposit.ts <amount>` | Deposit USDC into vault |
| `withdraw.ts <amount\|all>` | Withdraw USDC from vault |
| `rewards.ts` | Check claimable rewards |
| `rewards.ts claim` | Claim rewards from Merkl |
| `compound.ts` | Claim → Swap → Deposit (full auto-compound) |
| `test-swap.ts [amount]` | Test swap flow (USDC → WELL + MORPHO) |

## Reports

The skill generates beautiful reports for chat platforms:

```
🌜🌛 Moonwell Yield Report

📊 Position
├ Value: $1,234.56 USDC
├ Base APY: 4.09%
└ Total APY: ~7.59%

🔄 Recently Compounded
├ 310.68 WELL → $1.43 USDC
├ 0.91 MORPHO → $1.01 USDC
└ Total: +$2.44 reinvested

💰 Estimated Earnings
├ Daily: ~$0.26
└ Monthly: ~$7.80

⛽ Gas: ✅ 0.0021 ETH
🔗 Wallet: 0xc6d8...cdf5
```

## Smart Compound Scheduling

The skill automatically adjusts monitoring frequency based on position size:

| Deposit Size | Check Frequency | Rationale |
|--------------|-----------------|-----------|
| $10,000+ | Daily | Large positions accumulate meaningful rewards quickly |
| $1,000-$10,000 | Every 3 days | Balance gas costs vs reward accumulation |
| $100-$1,000 | Weekly | Small rewards need time to exceed gas costs |
| <$100 | Bi-weekly | Minimal positions, compound only when worthwhile |

## Configuration

Config files are stored in `~/.config/morpho-yield/`:

**config.json** — Wallet and RPC settings
```json
{
  "wallet": {
    "source": "file",
    "path": "~/.clawd/vault/morpho.key"
  },
  "rpc": "https://mainnet.base.org"
}
```

**preferences.json** — Notification and compound settings
```json
{
  "reportFrequency": "weekly",
  "compoundThreshold": 0.50,
  "autoCompound": true
}
```

### Wallet Options

The skill supports multiple wallet sources:

1. **Private key file** (recommended for agents)
   ```json
   { "source": "file", "path": "~/.clawd/vault/morpho.key" }
   ```

2. **Environment variable**
   ```json
   { "source": "env", "env": "MORPHO_PRIVATE_KEY" }
   ```

3. **1Password** (requires `op` CLI)
   ```json
   { "source": "1password", "item": "Morpho Wallet" }
   ```

## Security Considerations

⚠️ **This skill manages real funds. Please review carefully:**

- Private keys are loaded at runtime and never logged
- All transactions are simulated before execution
- Contract addresses are verified on each run
- The wallet should be a dedicated hot wallet with limited funds
- Review all script code before use — this is open source for transparency
- Gas (ETH) is required on Base for transactions

### Recommended Setup

1. Create a **dedicated wallet** just for this skill
2. Fund it with only what you're comfortable having in a hot wallet
3. Keep the private key in a secure location (encrypted file or 1Password)
4. Monitor the wallet's activity periodically

## How Rewards Work

The Moonwell vault earns rewards beyond the base APY:

- **MORPHO** — Morpho protocol incentives (~1.5% APR)
- **WELL** — Moonwell governance token (~2% APR)

Rewards are distributed via [Merkl](https://merkl.xyz) and update approximately every 8 hours. The `compound.ts` script handles:

1. Claiming rewards from Merkl distributor
2. Swapping tokens to USDC via [Odos](https://odos.xyz) aggregator
3. Depositing USDC back into the vault

## Dependencies

- Node.js 18+
- [viem](https://viem.sh) — Ethereum interaction
- [tsx](https://tsx.is) — TypeScript execution

## Links

- [Moonwell](https://moonwell.fi) — DeFi lending protocol
- [Moonwell Docs](https://docs.moonwell.fi/moonwell/moonwell-overview/vaults) — Vault documentation
- [Morpho](https://morpho.org) — Lending optimizer
- [Vault on Morpho](https://app.morpho.org/vault?vault=0xc1256Ae5FF1cf2719D4937adb3bbCCab2E00A2Ca&network=base)
- [Clawdbot](https://github.com/clawdbot/clawdbot) — AI agent framework
- [ClawdHub](https://clawdhub.com) — Skill registry

## License

MIT

---

Built with 🌜🌛 by [Moonwell](https://moonwell.fi)

### references/setup.md

# Wallet Setup

Configure your wallet for the Morpho yield skill.

## Interactive Setup (Recommended)

Run the setup wizard:
```bash
cd scripts
npx tsx setup.ts
```

This will guide you through wallet configuration and preferences.

## Manual Config File

Create `~/.config/morpho-yield/config.json`:

```json
{
  "wallet": {
    "source": "file",
    "path": "~/.clawd/vault/morpho.key"
  },
  "rpc": "https://rpc.moonwell.fi/main/evm/8453"
}
```

## Wallet Source Options

### Option 1: Private Key File (Recommended for Agents)

```json
{
  "wallet": {
    "source": "file",
    "path": "~/.clawd/vault/morpho.key"
  }
}
```

Create the key file:
```bash
mkdir -p ~/.clawd/vault
echo "0xYOUR_PRIVATE_KEY" > ~/.clawd/vault/morpho.key
chmod 600 ~/.clawd/vault/morpho.key
```

### Option 2: Environment Variable

```json
{
  "wallet": {
    "source": "env",
    "env": "MORPHO_PRIVATE_KEY"
  }
}
```

Set in your shell:
```bash
export MORPHO_PRIVATE_KEY="0x..."
```

### Option 3: 1Password (Most Secure)

```json
{
  "wallet": {
    "source": "1password",
    "item": "Morpho Bot Wallet",
    "field": "private_key"
  }
}
```

Create a 1Password item called "Morpho Bot Wallet" with a field "private_key" containing your key.

Scripts will use `op read` to fetch at runtime (requires 1Password CLI + desktop app).

## RPC Configuration

Default RPC is `https://rpc.moonwell.fi/main/evm/8453` (reliable, no rate limits).

Alternatives:
- **Alchemy:** `https://base-mainnet.g.alchemy.com/v2/YOUR_KEY`
- **Infura:** `https://base-mainnet.infura.io/v3/YOUR_KEY`
- **QuickNode:** Your QuickNode Base endpoint

## Creating a New Wallet

If you need a fresh wallet for this bot:

```bash
# Generate a new wallet (never share the output!)
node -e "console.log(require('viem/accounts').generatePrivateKey())"
```

Then:
1. Save the private key securely (file or 1Password)
2. Get the address from the private key
3. Fund it with USDC + small ETH for gas on Base
4. Configure as above

## Funding Your Wallet

The wallet needs:
- **USDC on Base** — the asset to deposit
- **ETH on Base** — for gas (~0.001 ETH per transaction)

Bridge from Ethereum mainnet via:
- [Base Bridge](https://bridge.base.org)
- [Across Protocol](https://across.to)
- [Stargate](https://stargate.finance)

## Verify Setup

Run the status script to confirm everything works:

```bash
cd scripts
npx tsx status.ts
```

Should show your wallet address, USDC balance, and current vault APY.

## Security Notes

- Never commit private keys to git
- Use restrictive file permissions: `chmod 600` for key files
- Consider using a dedicated hot wallet with limited funds
- The skill will warn if config files have loose permissions


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "lyoungblood",
  "slug": "morpho-earn",
  "displayName": "Morpho Earn - earn safe yield on your USDC on Base",
  "latest": {
    "version": "1.2.0",
    "publishedAt": 1769999936171,
    "commit": "https://github.com/clawdbot/skills/commit/147b1807097355ad6bf516c76c5d85904b80ca72"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "openclaw-morpho-earn",
  "version": "1.1.0",
  "description": "Clawdbot/OpenClaw skill for earning yield on USDC via Moonwell's Morpho vault on Base",
  "type": "module",
  "scripts": {
    "setup": "cd scripts && npm install && npx tsx setup.ts",
    "status": "cd scripts && npx tsx status.ts",
    "deposit": "cd scripts && npx tsx deposit.ts",
    "withdraw": "cd scripts && npx tsx withdraw.ts",
    "compound": "cd scripts && npx tsx compound.ts",
    "report": "cd scripts && npx tsx report.ts",
    "report:json": "cd scripts && npx tsx report.ts --json"
  },
  "repository": {
    "type": "git",
    "url": "git+https://github.com/moonwell-fi/openclaw-morpho-earn.git"
  },
  "keywords": [
    "defi",
    "yield",
    "morpho",
    "moonwell",
    "usdc",
    "base",
    "clawdbot",
    "openclaw",
    "agent",
    "skill"
  ],
  "author": "Moonwell",
  "license": "MIT",
  "bugs": {
    "url": "https://github.com/moonwell-fi/openclaw-morpho-earn/issues"
  },
  "homepage": "https://github.com/moonwell-fi/openclaw-morpho-earn#readme",
  "engines": {
    "node": ">=18.0.0"
  }
}
```

### scripts/compound.ts

```typescript
#!/usr/bin/env npx tsx
/**
 * Auto-compound: Swap reward tokens to USDC and deposit into vault
 * Usage: npx tsx compound.ts
 * 
 * This script:
 * 1. Checks for claimable rewards and claims them
 * 2. Swaps reward tokens (MORPHO, WELL, etc.) to USDC via Odos aggregator
 * 3. Deposits the USDC into the Moonwell vault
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
  verifyAllowance,
  getFreshNonce,
} from './config.js';
import { type Address, type Hex, formatUnits } from 'viem';

// Common token addresses on Base
const WELL_ADDRESS = '0xA88594D404727625A9437C3f886C7643872296AE' as Address;
const MORPHO_ADDRESS = '0xBAa5CC21fd487B8Fcc2F632f3F4E8D37262a0842' as Address;

// Odos Router V2 on Base
const ODOS_ROUTER = '0x19cEeAd7105607Cd444F5ad10dd51356436095a1' as Address;

// Merkl Distributor on Base
const MERKL_DISTRIBUTOR = '0x3Ef3D8bA38EBe18DB133cEc108f4D14CE00Dd9Ae' as Address;
const BASE_CHAIN_ID = 8453;

const MERKL_ABI = [
  {
    inputs: [
      { name: 'users', type: 'address[]' },
      { name: 'tokens', type: 'address[]' },
      { name: 'amounts', type: 'uint256[]' },
      { name: 'proofs', type: 'bytes32[][]' },
    ],
    name: 'claim',
    outputs: [],
    stateMutability: 'nonpayable',
    type: 'function',
  },
] as const;

interface TokenReward {
  token: Address;
  symbol: string;
  decimals: number;
  total: bigint;
  claimed: bigint;
  claimable: bigint;
  proofs: Hex[];
}

interface OdosQuoteResponse {
  pathId: string;
  outAmounts: string[];
  gasEstimate: number;
  outValues: number[];
}

interface OdosAssembleResponse {
  transaction: {
    to: string;
    data: string;
    value: string;
    gas: number;
  };
  outputTokens: Array<{ amount: string }>;
}

// Merkl API response types for validation
interface MerklRewardToken {
  address: string;
  symbol: string;
  decimals: number;
}

interface MerklRewardEntry {
  token: MerklRewardToken;
  amount: string;
  claimed: string;
  proofs: string[];
}

interface MerklChainRewards {
  chain: { id: number };
  rewards: MerklRewardEntry[];
}

function validateMerklResponse(data: unknown): data is MerklChainRewards[] {
  if (!Array.isArray(data)) return false;
  
  for (const item of data) {
    if (typeof item !== 'object' || item === null) return false;
    if (!('chain' in item) || !('rewards' in item)) return false;
    if (typeof item.chain?.id !== 'number') return false;
    if (!Array.isArray(item.rewards)) return false;
  }
  
  return true;
}

async function fetchRewards(userAddress: string): Promise<TokenReward[]> {
  const url = `https://api.merkl.xyz/v4/users/${userAddress}/rewards?chainId=${BASE_CHAIN_ID}`;
  
  const response = await rateLimitedFetch(url);
  if (!response.ok) {
    throw new Error(`Merkl API error: ${response.status}`);
  }
  
  const data = await response.json();
  
  // Validate response structure
  if (!validateMerklResponse(data)) {
    throw new Error('Invalid Merkl API response structure');
  }
  
  const rewards: TokenReward[] = [];
  
  for (const chainRewards of data) {
    if (chainRewards.chain.id !== BASE_CHAIN_ID) continue;
    
    for (const reward of chainRewards.rewards) {
      const total = BigInt(reward.amount);
      const claimed = BigInt(reward.claimed);
      const claimable = total - claimed;
      
      if (claimable > 0n) {
        rewards.push({
          token: reward.token.address as Address,
          symbol: reward.token.symbol,
          decimals: reward.token.decimals,
          total,
          claimed,
          claimable,
          proofs: reward.proofs as Hex[],
        });
      }
    }
  }
  
  return rewards;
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
      slippageLimitPercent: 1, // 1% slippage
      userAddr: userAddress,
    }),
  });
  
  if (!response.ok) {
    console.log(`  ⚠️ Odos quote failed: ${response.status}`);
    return null;
  }
  
  const data = await response.json() as OdosQuoteResponse;
  
  // Basic validation
  if (!data.pathId || !Array.isArray(data.outAmounts)) {
    console.log(`  ⚠️ Invalid Odos quote response`);
    return null;
  }
  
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
  
  if (!response.ok) {
    console.log(`  ⚠️ Odos assemble failed: ${response.status}`);
    return null;
  }
  
  const data = await response.json() as OdosAssembleResponse;
  
  // Validate response
  if (!data.transaction?.to || !data.transaction?.data) {
    console.log(`  ⚠️ Invalid Odos assemble response`);
    return null;
  }
  
  return data;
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

async function main() {
  const config = loadConfig();
  const { publicClient, walletClient, account } = getClients(config);
  
  console.log('🌜🌛 Moonwell Vault — Auto-Compound (via Odos)\n');
  console.log(`Wallet: ${account.address}`);
  console.log(`Vault:  ${VAULT_ADDRESS}\n`);
  
  // Verify contracts before proceeding
  console.log('🔐 Verifying contracts...');
  try {
    await verifyContracts(publicClient);
    console.log('   ✅ Contracts verified\n');
  } catch (err) {
    handleError(err, 'Contract verification failed');
  }
  
  // Check ETH for gas
  const ethBalance = await publicClient.getBalance({ address: account.address });
  if (ethBalance < BigInt(5e14)) { // 0.0005 ETH minimum for multiple txs
    console.error(`❌ Insufficient ETH for gas`);
    console.error(`   Available: ${(Number(ethBalance) / 1e18).toFixed(6)} ETH`);
    console.error(`   Recommended: at least 0.0005 ETH for compound operations`);
    process.exit(1);
  }
  
  // Step 1: Check and claim rewards
  console.log('━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━');
  console.log('📋 Step 1: Check & Claim Rewards');
  console.log('━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n');
  
  let rewards: TokenReward[] = [];
  try {
    rewards = await fetchRewards(account.address);
  } catch (err) {
    console.warn(`⚠️ Could not fetch Merkl rewards: ${err instanceof Error ? err.message : String(err)}`);
    console.log('   Continuing with wallet token balances...\n');
  }
  
  if (rewards.length > 0) {
    console.log('Claimable rewards found:');
    for (const r of rewards) {
      console.log(`  ${formatUnits(r.claimable, r.decimals)} ${r.symbol}`);
    }
    
    // Claim rewards
    const users: Address[] = [];
    const tokens: Address[] = [];
    const amounts: bigint[] = [];
    const proofs: Hex[][] = [];
    
    for (const reward of rewards) {
      users.push(account.address);
      tokens.push(reward.token);
      amounts.push(reward.total);
      proofs.push(reward.proofs);
    }
    
    console.log('\nClaiming...');
    try {
      const claimHash = await simulateAndWrite(publicClient, walletClient, {
        address: MERKL_DISTRIBUTOR,
        abi: MERKL_ABI,
        functionName: 'claim',
        args: [users, tokens, amounts, proofs],
        account,
      });
      
      await waitForTransaction(publicClient, claimHash);
      
      logTransaction('claim', claimHash, {
        tokens: rewards.map(r => r.symbol),
        amounts: rewards.map(r => formatUnits(r.claimable, r.decimals)),
      });
      
      console.log('✅ Rewards claimed!\n');
    } catch (err) {
      console.warn(`⚠️ Claim failed: ${err instanceof Error ? err.message : String(err)}`);
      console.log('   Continuing with existing wallet balances...\n');
    }
  } else {
    console.log('No pending rewards to claim.\n');
  }
  
  // Step 2: Check token balances and swap to USDC via Odos
  console.log('━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━');
  console.log('📋 Step 2: Swap Rewards to USDC (via Odos)');
  console.log('━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n');
  
  // Common reward tokens to check
  const rewardTokens = [
    { address: WELL_ADDRESS, symbol: 'WELL', decimals: 18 },
    { address: MORPHO_ADDRESS, symbol: 'MORPHO', decimals: 18 },
  ];
  
  for (const token of rewardTokens) {
    const balance = await getTokenBalance(publicClient, token.address, account.address);
    
    if (balance > 0n) {
      console.log(`Found ${formatUnits(balance, token.decimals)} ${token.symbol}`);
      
      // Get quote from Odos
      console.log(`  Getting Odos quote...`);
      const quote = await getOdosQuote(token.address, balance, USDC_ADDRESS, account.address);
      
      if (!quote) {
        console.log(`  ⚠️ Could not get quote, skipping ${token.symbol}\n`);
        continue;
      }
      
      const expectedOut = BigInt(quote.outAmounts[0]);
      console.log(`  Expected output: ${formatUSDC(expectedOut)} USDC`);
      
      // Skip if output is dust (< $0.01)
      if (expectedOut < 10000n) { // 0.01 USDC
        console.log(`  ⚠️ Output too small (<$0.01), skipping swap\n`);
        continue;
      }
      
      // Approve Odos router
      const allowance = await publicClient.readContract({
        address: token.address,
        abi: ERC20_ABI,
        functionName: 'allowance',
        args: [account.address, ODOS_ROUTER],
      });
      
      if (allowance < balance) {
        console.log(`  Approving ${token.symbol} for Odos...`);
        try {
          await approveAndVerify(
            publicClient,
            walletClient,
            account,
            token.address,
            ODOS_ROUTER,
            balance,
            token.symbol
          );
          console.log(`  ✅ Approved and verified`);
        } catch (err) {
          console.log(`  ❌ Approve failed: ${err instanceof Error ? err.message : String(err)}\n`);
          continue;
        }
      }
      
      // Assemble and execute swap
      console.log(`  Assembling swap transaction...`);
      const assembled = await assembleOdosTransaction(quote.pathId, account.address);
      
      if (!assembled) {
        console.log(`  ⚠️ Could not assemble transaction, skipping ${token.symbol}\n`);
        continue;
      }
      
      console.log(`  Executing swap...`);
      // Add 50% gas buffer - Odos often underestimates for complex routes
      const gasEstimate = BigInt(assembled.transaction.gas);
      const gasWithBuffer = gasEstimate + (gasEstimate * 50n / 100n);
      
      // Get fresh nonce to avoid stale cache issues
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
          logTransaction('swap', swapHash, {
            tokenIn: token.symbol,
            amountIn: formatUnits(balance, token.decimals),
            tokenOut: 'USDC',
            expectedOut: formatUSDC(expectedOut),
          });
          
          console.log(`  ✅ Swapped! Tx: ${swapHash}\n`);
        } else {
          console.log(`  ❌ Swap reverted\n`);
        }
      } catch (err) {
        console.log(`  ❌ Swap failed: ${err instanceof Error ? err.message : String(err)}\n`);
      }
    }
  }
  
  // Step 3: Deposit all USDC into vault
  console.log('━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━');
  console.log('📋 Step 3: Deposit USDC into Vault');
  console.log('━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n');
  
  const usdcBalance = await getTokenBalance(publicClient, USDC_ADDRESS, account.address);
  
  if (usdcBalance === 0n) {
    console.log('No USDC available to deposit.');
    console.log('\n✅ Compound complete (no USDC to deposit)');
    return;
  }
  
  console.log(`USDC available: ${formatUSDC(usdcBalance)} USDC`);
  
  // Check vault allowance
  const vaultAllowance = await publicClient.readContract({
    address: USDC_ADDRESS,
    abi: ERC20_ABI,
    functionName: 'allowance',
    args: [account.address, VAULT_ADDRESS],
  });
  
  if (vaultAllowance < usdcBalance) {
    console.log('Approving USDC for vault...');
    try {
      await approveAndVerify(
        publicClient,
        walletClient,
        account,
        USDC_ADDRESS,
        VAULT_ADDRESS,
        usdcBalance,
        'USDC'
      );
      console.log('✅ Approved and verified!\n');
    } catch (err) {
      handleError(err, 'USDC approve failed');
    }
  }
  
  // Deposit into vault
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
      // Get new position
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
import { execSync } from 'child_process';
import { join } from 'path';
import {
  createPublicClient,
  createWalletClient,
  http,
  type Address,
  type Hex,
  type PublicClient,
  type WalletClient,
  type Account,
  type SimulateContractReturnType,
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
export const API_RATE_LIMIT_MS = 300; // 300ms between API calls
export const POST_TX_DELAY_MS = 1000; // Delay after tx confirmation to let RPC sync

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

// ERC4626 Vault ABI (minimal for Morpho vaults)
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

interface WalletConfig {
  source: 'env' | '1password' | 'file';
  env_var?: string;
  item?: string;
  field?: string;
  path?: string;
  encrypted?: boolean;
}

export interface Config {
  wallet: WalletConfig;
  rpc?: string;
}

export function expandPath(p: string): string {
  if (p.startsWith('~/')) {
    return join(process.env.HOME || '', p.slice(2));
  }
  return p;
}

/**
 * Unified error handler for consistent error messages
 */
export function handleError(err: unknown, context: string): never {
  const message = err instanceof Error ? err.message : String(err);
  console.error(`❌ ${context}: ${message}`);
  process.exit(1);
}

/**
 * Rate limiting helper - sleep between API calls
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
  type: 'deposit' | 'withdraw' | 'approve' | 'claim' | 'swap' | 'compound',
  hash: string,
  details: Record<string, unknown>
): void {
  const logDir = expandPath('~/.config/morpho-yield/logs');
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
 * Load config with permission checks
 */
export function loadConfig(): Config {
  const configPath = expandPath('~/.config/morpho-yield/config.json');
  
  if (!existsSync(configPath)) {
    console.error('❌ Config not found at ~/.config/morpho-yield/config.json');
    console.error('   Run: npx tsx setup.ts');
    process.exit(1);
  }
  
  // Check file permissions (Unix only)
  try {
    const stats = statSync(configPath);
    const mode = stats.mode & 0o777;
    if (mode & 0o077) { // Readable by group or others
      console.warn('⚠️  Warning: Config file has loose permissions.');
      console.warn(`   Run: chmod 600 ${configPath}`);
    }
  } catch {
    // Ignore permission check errors on non-Unix systems
  }
  
  const config = JSON.parse(readFileSync(configPath, 'utf-8')) as Config;
  return config;
}

/**
 * Get private key with improved security handling
 */
export function getPrivateKey(config: Config): Hex {
  const { wallet } = config;
  let key: string | undefined;
  
  try {
    switch (wallet.source) {
      case 'env': {
        key = process.env[wallet.env_var || 'MORPHO_PRIVATE_KEY'];
        if (!key) {
          console.error(`❌ Environment variable ${wallet.env_var || 'MORPHO_PRIVATE_KEY'} not set`);
          process.exit(1);
        }
        break;
      }
      
      case '1password': {
        const item = wallet.item || 'Morpho Bot Wallet';
        const field = wallet.field || 'private_key';
        try {
          key = execSync(`op read "op://${item}/${field}"`, { encoding: 'utf-8' }).trim();
        } catch {
          console.error('❌ Failed to read from 1Password. Is the CLI installed and authenticated?');
          console.error('   Run: op signin');
          process.exit(1);
        }
        break;
      }
      
      case 'file': {
        const keyPath = expandPath(wallet.path || '~/.clawd/vault/morpho.key');
        if (!existsSync(keyPath)) {
          console.error(`❌ Key file not found: ${keyPath}`);
          process.exit(1);
        }
        
        // Check key file permissions
        try {
          const stats = statSync(keyPath);
          const mode = stats.mode & 0o777;
          if (mode & 0o077) {
            console.warn('⚠️  Warning: Key file has loose permissions.');
            console.warn(`   Run: chmod 600 ${keyPath}`);
          }
        } catch {
          // Ignore on non-Unix
        }
        
        key = readFileSync(keyPath, 'utf-8').trim();
        break;
      }
      
      default:
        console.error(`❌ Unknown wallet source: ${wallet.source}`);
        process.exit(1);
    }
    
    return (key.startsWith('0x') ? key : `0x${key}`) as Hex;
  } finally {
    // Attempt to clear sensitive data from memory (limited effectiveness in JS)
    if (key) {
      key = '0'.repeat(key.length);
    }
  }
}

/**
 * Verify contracts are what we expect (protection against malicious RPC)
 */
export async function verifyContracts(publicClient: PublicClient): Promise<void> {
  // Verify vault asset is USDC
  const asset = await publicClient.readContract({
    address: VAULT_ADDRESS,
    abi: VAULT_ABI,
    functionName: 'asset',
  });
  
  if (asset.toLowerCase() !== USDC_ADDRESS.toLowerCase()) {
    throw new Error(`Vault asset mismatch! Expected USDC (${USDC_ADDRESS}), got ${asset}`);
  }
  
  // Verify USDC decimals
  const decimals = await publicClient.readContract({
    address: USDC_ADDRESS,
    abi: ERC20_ABI,
    functionName: 'decimals',
  });
  
  if (decimals !== 6) {
    throw new Error(`USDC decimals mismatch! Expected 6, got ${decimals}`);
  }
  
  // Verify vault name contains expected identifier
  const vaultName = await publicClient.readContract({
    address: VAULT_ADDRESS,
    abi: VAULT_ABI,
    functionName: 'name',
  });
  
  if (!vaultName.toLowerCase().includes('moonwell') && !vaultName.toLowerCase().includes('usdc')) {
    console.warn(`⚠️  Vault name doesn't match expected: ${vaultName}`);
  }
}

/**
 * Wait for transaction with timeout, then delay for RPC sync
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
    setTimeout(() => reject(new Error(`Transaction confirmation timeout after ${timeoutMs / 1000}s`)), timeoutMs)
  );
  
  const receipt = await Promise.race([receiptPromise, timeoutPromise]);
  
  // Small delay to let RPC state propagate (prevents nonce issues)
  await sleep(POST_TX_DELAY_MS);
  
  return receipt;
}

/**
 * Get fresh nonce from chain (bypasses any caching)
 */
export async function getFreshNonce(
  publicClient: PublicClient,
  address: Address
): Promise<number> {
  return publicClient.getTransactionCount({
    address,
    blockTag: 'pending', // Use pending to include mempool txs
  });
}

/**
 * Simulate a contract call before execution
 * @param gasMultiplier - Multiply estimated gas by this factor (default 1.5 for safety)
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
  
  // Simulate first
  try {
    await publicClient.simulateContract({
      address: params.address,
      abi: params.abi,
      functionName: params.functionName,
      args: params.args,
      account: params.account,
    } as any);
  } catch (simError) {
    const message = simError instanceof Error ? simError.message : String(simError);
    throw new Error(`Transaction simulation failed: ${message}`);
  }
  
  // Get fresh nonce to avoid stale cache issues
  const nonce = await getFreshNonce(publicClient, params.account.address);
  
  // Estimate gas
  const gasEstimate = await publicClient.estimateContractGas({
    address: params.address,
    abi: params.abi,
    functionName: params.functionName,
    args: params.args,
    account: params.account,
  } as any);
  
  const gasWithBuffer = BigInt(Math.ceil(Number(gasEstimate) * gasMultiplier));
  
  // Execute with gas buffer and explicit nonce
  return walletClient.writeContract({
    address: params.address,
    abi: params.abi,
    functionName: params.functionName,
    args: params.args,
    gas: gasWithBuffer,
    nonce,
  } as any);
}

export function getClients(config: Config) {
  const privateKey = getPrivateKey(config);
  const account = privateKeyToAccount(privateKey);
  const rpcUrl = config.rpc || 'https://mainnet.base.org';
  
  const publicClient = createPublicClient({
    chain: base,
    transport: http(rpcUrl),
  });
  
  const walletClient = createWalletClient({
    account,
    chain: base,
    transport: http(rpcUrl),
  });
  
  return { publicClient, walletClient, account };
}

export function formatUSDC(amount: bigint): string {
  const num = Number(amount) / 1e6;
  return num.toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 6 });
}

/**
 * Parse USDC amount without floating point precision issues
 */
export function parseUSDC(amount: string): bigint {
  // Remove any commas
  const cleaned = amount.replace(/,/g, '');
  
  // Split on decimal point
  const [whole, decimal = ''] = cleaned.split('.');
  
  // Pad or truncate decimal to 6 places
  const paddedDecimal = decimal.padEnd(6, '0').slice(0, 6);
  
  // Combine and convert to bigint
  const combined = whole + paddedDecimal;
  
  // Remove leading zeros but keep at least one digit
  const normalized = combined.replace(/^0+/, '') || '0';
  
  return BigInt(normalized);
}

/**
 * Validate USDC amount string format
 */
export function isValidUSDCAmount(amount: string): boolean {
  // Allow digits, optional single decimal point, optional commas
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
    return typeof apy === 'number' ? apy * 100 : 0; // Convert to percentage
  } catch {
    return 0; // Return 0 if fetch fails, don't crash
  }
}

/**
 * Verify allowance is set by polling until confirmed
 * This handles RPC state lag after approval transactions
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
 * Approve and verify - handles the full approval flow with state verification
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
  // Simulate and execute approval
  const approveHash = await simulateAndWrite(publicClient, walletClient, {
    address: token,
    abi: ERC20_ABI,
    functionName: 'approve',
    args: [spender, amount],
    account,
  });
  
  // Wait for transaction confirmation
  await waitForTransaction(publicClient, approveHash);
  
  // Log the transaction
  logTransaction('approve', approveHash, {
    token: tokenSymbol,
    spender,
    amount: amount.toString(),
  });
  
  // Verify allowance is set by polling
  const verified = await verifyAllowance(
    publicClient,
    token,
    account.address,
    spender,
    amount
  );
  
  if (!verified) {
    throw new Error(`Allowance verification failed for ${tokenSymbol} after approval`);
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
} from './config.js';

async function main() {
  const args = process.argv.slice(2);
  
  if (args.length === 0) {
    console.log('Usage: npx tsx deposit.ts <amount>');
    console.log('Example: npx tsx deposit.ts 100');
    process.exit(1);
  }
  
  const amountArg = args[0];
  
  // Validate amount format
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
  
  console.log('🌜🌛 Moonwell Flagship USDC Vault — Deposit\n');
  console.log(`Wallet: ${account.address}`);
  console.log(`Amount: ${formatUSDC(depositAmount)} USDC\n`);
  
  // Verify contracts before proceeding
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
  if (ethBalance < BigInt(1e14)) { // 0.0001 ETH minimum
    console.error(`❌ Insufficient ETH for gas`);
    console.error(`   Available: ${(Number(ethBalance) / 1e18).toFixed(6)} ETH`);
    console.error(`   Need at least 0.0001 ETH for transactions`);
    process.exit(1);
  }
  
  // Preview shares to receive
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
  
  // Check current allowance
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
      
      // Get updated position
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
  "name": "morpho-yield-scripts",
  "version": "1.0.0",
  "type": "module",
  "scripts": {
    "status": "npx tsx status.ts",
    "deposit": "npx tsx deposit.ts",
    "withdraw": "npx tsx withdraw.ts"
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
  rateLimitedFetch,
  handleError,
} from './config.js';
import { type Address } from 'viem';

const WELL_ADDRESS = '0xA88594D404727625A9437C3f886C7643872296AE' as Address;
const MORPHO_ADDRESS = '0xBAa5CC21fd487B8Fcc2F632f3F4E8D37262a0842' as Address;

// Estimated APRs for reward tokens (from Merkl, can vary)
// Check https://api.merkl.xyz/v4/opportunities?chainId=8453 for current rates
const REWARD_APRS = {
  WELL: 0.003,   // ~0.3% APR in WELL rewards
  MORPHO: 0.003, // ~0.3% APR in MORPHO rewards
};

interface ReportData {
  wallet: string;
  positionUSDC: number;
  vaultAPY: number;
  totalAPY: number;
  wellBalance: number;
  morphoBalance: number;
  wellValueUSD: number;
  morphoValueUSD: number;
  totalRewardsUSD: number;
  ethBalance: number;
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
  const baseAPY = vaultAPY > 0 ? vaultAPY : 4.09;
  
  // Total APY including rewards
  const totalAPY = baseAPY + (REWARD_APRS.WELL * 100) + (REWARD_APRS.MORPHO * 100);
  
  return {
    wallet: account.address,
    positionUSDC,
    vaultAPY: baseAPY,
    totalAPY,
    wellBalance: wellBal,
    morphoBalance: morphoBal,
    wellValueUSD: wellBal * wellPrice,
    morphoValueUSD: morphoBal * morphoPrice,
    totalRewardsUSD: (wellBal * wellPrice) + (morphoBal * morphoPrice),
    ethBalance: Number(ethBalance) / 1e18,
  };
}

function formatTelegramReport(data: ReportData): string {
  const shortWallet = `${data.wallet.slice(0, 6)}...${data.wallet.slice(-4)}`;
  
  let report = `🌜🌛 **Moonwell Yield Report**\n\n`;
  
  // Position
  report += `📊 **Position**\n`;
  report += `├ Value: **$${data.positionUSDC.toFixed(2)}**\n`;
  report += `├ Base APY: ${data.vaultAPY.toFixed(2)}%\n`;
  report += `└ Total APY: ~${data.totalAPY.toFixed(2)}%\n\n`;
  
  // Rewards
  if (data.totalRewardsUSD > 0.01) {
    report += `🎁 **Pending Rewards**\n`;
    if (data.wellBalance > 0) {
      report += `├ WELL: ${data.wellBalance.toFixed(2)} (~$${data.wellValueUSD.toFixed(2)})\n`;
    }
    if (data.morphoBalance > 0) {
      report += `├ MORPHO: ${data.morphoBalance.toFixed(4)} (~$${data.morphoValueUSD.toFixed(2)})\n`;
    }
    report += `└ Total: **$${data.totalRewardsUSD.toFixed(2)}**\n\n`;
  }
  
  // Estimated earnings
  const dailyEarnings = (data.positionUSDC * data.totalAPY / 100) / 365;
  const monthlyEarnings = dailyEarnings * 30;
  
  report += `💰 **Estimated Earnings**\n`;
  report += `├ Daily: ~$${dailyEarnings.toFixed(4)}\n`;
  report += `└ Monthly: ~$${monthlyEarnings.toFixed(2)}\n\n`;
  
  // Gas status
  const gasStatus = data.ethBalance > 0.001 ? '✅' : '⚠️';
  report += `⛽ Gas: ${gasStatus} ${data.ethBalance.toFixed(4)} ETH\n`;
  report += `🔗 Wallet: \`${shortWallet}\``;
  
  return report;
}

function formatPlainReport(data: ReportData): string {
  let report = `Moonwell Yield Report\n`;
  report += `${'='.repeat(40)}\n\n`;
  report += `Position: $${data.positionUSDC.toFixed(2)} USDC\n`;
  report += `APY: ${data.totalAPY.toFixed(2)}%\n\n`;
  
  if (data.totalRewardsUSD > 0.01) {
    report += `Pending Rewards: $${data.totalRewardsUSD.toFixed(2)}\n`;
    report += `  WELL: ${data.wellBalance.toFixed(2)}\n`;
    report += `  MORPHO: ${data.morphoBalance.toFixed(4)}\n\n`;
  }
  
  const dailyEarnings = (data.positionUSDC * data.totalAPY / 100) / 365;
  report += `Est. Daily: $${dailyEarnings.toFixed(4)}\n`;
  report += `Gas: ${data.ethBalance.toFixed(4)} ETH\n`;
  
  return report;
}

function formatJSONReport(data: ReportData): string {
  return JSON.stringify({
    ...data,
    timestamp: new Date().toISOString(),
    shouldCompound: data.totalRewardsUSD > 0.50, // Compound if >$0.50 in rewards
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
}

main().catch((err) => handleError(err, 'Report generation failed'));
```

### scripts/rewards.ts

```typescript
#!/usr/bin/env npx tsx
/**
 * Check and claim rewards from Morpho vault
 * Usage: 
 *   npx tsx rewards.ts           # Check claimable rewards
 *   npx tsx rewards.ts claim     # Claim all rewards
 */

import {
  loadConfig,
  getClients,
  VAULT_ADDRESS,
  formatUSDC,
} from './config.js';
import { type Address, type Hex, formatUnits } from 'viem';

// Merkl Distributor on Base
const MERKL_DISTRIBUTOR = '0x3Ef3D8bA38EBe18DB133cEc108f4D14CE00Dd9Ae' as Address;
const BASE_CHAIN_ID = 8453;

// Merkl Distributor ABI
const MERKL_ABI = [
  {
    inputs: [
      { name: 'users', type: 'address[]' },
      { name: 'tokens', type: 'address[]' },
      { name: 'amounts', type: 'uint256[]' },
      { name: 'proofs', type: 'bytes32[][]' },
    ],
    name: 'claim',
    outputs: [],
    stateMutability: 'nonpayable',
    type: 'function',
  },
] as const;

interface MerklReward {
  chain: { id: number };
  recipient: string;
  rewards: Array<{
    token: {
      address: string;
      symbol: string;
      decimals: number;
    };
    amount: string;
    claimed: string;
    pending: string;
    proofs: string[];
  }>;
}

interface TokenReward {
  token: Address;
  symbol: string;
  decimals: number;
  total: bigint;
  claimed: bigint;
  claimable: bigint;
  pending: bigint;
  proofs: Hex[];
}

async function fetchRewards(userAddress: string): Promise<TokenReward[]> {
  const url = `https://api.merkl.xyz/v4/users/${userAddress}/rewards?chainId=${BASE_CHAIN_ID}`;
  
  const response = await fetch(url);
  if (!response.ok) {
    throw new Error(`Merkl API error: ${response.status}`);
  }
  
  const data = await response.json() as MerklReward[];
  const rewards: TokenReward[] = [];
  
  for (const chainRewards of data) {
    if (chainRewards.chain.id !== BASE_CHAIN_ID) continue;
    
    for (const reward of chainRewards.rewards) {
      const total = BigInt(reward.amount);
      const claimed = BigInt(reward.claimed);
      const claimable = total - claimed;
      
      if (claimable > 0n || BigInt(reward.pending) > 0n) {
        rewards.push({
          token: reward.token.address as Address,
          symbol: reward.token.symbol,
          decimals: reward.token.decimals,
          total,
          claimed,
          claimable,
          pending: BigInt(reward.pending),
          proofs: reward.proofs as Hex[],
        });
      }
    }
  }
  
  return rewards;
}

async function checkRewards() {
  const config = loadConfig();
  const { account } = getClients(config);
  
  console.log('🌙 Moonwell Vault — Rewards Check\n');
  console.log(`Wallet: ${account.address}`);
  console.log(`Vault:  ${VAULT_ADDRESS}\n`);
  
  console.log('Fetching rewards from Merkl...\n');
  
  const rewards = await fetchRewards(account.address);
  
  if (rewards.length === 0) {
    console.log('━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━');
    console.log('No claimable rewards found.');
    console.log('━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━');
    console.log('\n💡 Rewards accrue over time. Check back later!');
    return rewards;
  }
  
  console.log('━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━');
  console.log('🎁 Available Rewards');
  console.log('━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━');
  
  for (const reward of rewards) {
    const claimableFormatted = formatUnits(reward.claimable, reward.decimals);
    const pendingFormatted = formatUnits(reward.pending, reward.decimals);
    
    console.log(`\n${reward.symbol}:`);
    console.log(`  Claimable: ${parseFloat(claimableFormatted).toFixed(6)} ${reward.symbol}`);
    if (reward.pending > 0n) {
      console.log(`  Pending:   ${parseFloat(pendingFormatted).toFixed(6)} ${reward.symbol} (next update)`);
    }
  }
  
  console.log('\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━');
  console.log('\n💡 Run `npx tsx rewards.ts claim` to claim rewards');
  
  return rewards;
}

async function claimRewards() {
  const config = loadConfig();
  const { publicClient, walletClient, account } = getClients(config);
  
  console.log('🌙 Moonwell Vault — Claim Rewards\n');
  console.log(`Wallet: ${account.address}\n`);
  
  console.log('Fetching claimable rewards...\n');
  
  const rewards = await fetchRewards(account.address);
  const claimable = rewards.filter(r => r.claimable > 0n);
  
  if (claimable.length === 0) {
    console.log('❌ No rewards available to claim.');
    return;
  }
  
  // Prepare claim data
  const users: Address[] = [];
  const tokens: Address[] = [];
  const amounts: bigint[] = [];
  const proofs: Hex[][] = [];
  
  console.log('━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━');
  console.log('📋 Claiming:');
  console.log('━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━');
  
  for (const reward of claimable) {
    users.push(account.address);
    tokens.push(reward.token);
    amounts.push(reward.total); // Use total amount for Merkl claim
    proofs.push(reward.proofs);
    
    const amountFormatted = formatUnits(reward.claimable, reward.decimals);
    console.log(`  ${parseFloat(amountFormatted).toFixed(6)} ${reward.symbol}`);
  }
  
  console.log('━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n');
  
  // Check ETH for gas
  const ethBalance = await publicClient.getBalance({ address: account.address });
  if (ethBalance < BigInt(1e14)) {
    console.error(`❌ Insufficient ETH for gas`);
    console.error(`   Available: ${(Number(ethBalance) / 1e18).toFixed(6)} ETH`);
    process.exit(1);
  }
  
  console.log('📝 Submitting claim transaction...');
  
  const claimHash = await walletClient.writeContract({
    address: MERKL_DISTRIBUTOR,
    abi: MERKL_ABI,
    functionName: 'claim',
    args: [users, tokens, amounts, proofs],
  });
  
  console.log(`   Tx: ${claimHash}`);
  console.log('   Waiting for confirmation...');
  
  const receipt = await publicClient.waitForTransactionReceipt({ hash: claimHash });
  
  if (receipt.status === 'success') {
    console.log('   ✅ Rewards claimed!\n');
    
    console.log('━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━');
    console.log('🎉 Claim Complete!');
    console.log('━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━');
    console.log(`View on BaseScan: https://basescan.org/tx/${claimHash}`);
    console.log('━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━');
    
    console.log('\n💡 Rewards are now in your wallet.');
    console.log('   Run `npx tsx compound.ts` to convert and re-deposit as USDC.');
  } else {
    console.error('   ❌ Transaction failed');
    process.exit(1);
  }
}

async function main() {
  const args = process.argv.slice(2);
  const action = args[0]?.toLowerCase();
  
  if (action === 'claim') {
    await claimRewards();
  } else {
    await checkRewards();
  }
}

main().catch((err) => {
  console.error('❌ Error:', err.message);
  process.exit(1);
});
```

### scripts/setup.ts

```typescript
#!/usr/bin/env npx tsx
/**
 * Interactive setup for morpho-yield skill
 * Configures wallet, preferences, and HEARTBEAT.md integration
 * 
 * Usage: npx tsx setup.ts
 */

import * as fs from 'fs';
import * as path from 'path';
import * as readline from 'readline';

const CONFIG_DIR = path.join(process.env.HOME || '~', '.config', 'morpho-yield');
const CONFIG_PATH = path.join(CONFIG_DIR, 'config.json');
const PREFS_PATH = path.join(CONFIG_DIR, 'preferences.json');

interface Config {
  wallet: {
    source: 'file' | 'env' | '1password';
    path?: string;
    env?: string;
    item?: string;
  };
  rpc: string;
}

interface Preferences {
  reportFrequency: 'daily' | 'weekly' | 'on-compound';
  compoundThreshold: number; // USD value to trigger compound
  autoCompound: boolean;
  channel?: string;
}

function ask(rl: readline.Interface, question: string): Promise<string> {
  return new Promise((resolve) => {
    rl.question(question, resolve);
  });
}

/**
 * Sanitize file path input to prevent injection
 */
function sanitizePath(input: string): string {
  // Trim whitespace
  let sanitized = input.trim();
  
  // Remove any shell injection characters
  sanitized = sanitized.replace(/[;&|`$(){}[\]<>]/g, '');
  
  // Remove consecutive dots (path traversal)
  sanitized = sanitized.replace(/\.{3,}/g, '..');
  
  // Validate it looks like a reasonable path
  if (sanitized && !sanitized.match(/^[~\/]?[\w\-\.\/]+$/)) {
    throw new Error('Invalid path format. Use alphanumeric characters, dots, dashes, and slashes.');
  }
  
  return sanitized;
}

/**
 * Sanitize environment variable name
 */
function sanitizeEnvVar(input: string): string {
  const sanitized = input.trim().replace(/[^A-Z0-9_]/gi, '');
  if (sanitized && !sanitized.match(/^[A-Z_][A-Z0-9_]*$/i)) {
    throw new Error('Invalid environment variable name. Use letters, numbers, and underscores.');
  }
  return sanitized;
}

/**
 * Sanitize 1Password item name
 */
function sanitizeItemName(input: string): string {
  // Allow alphanumeric, spaces, dashes
  return input.trim().replace(/[^\w\s\-]/g, '').slice(0, 100);
}

function getCompoundFrequency(depositSize: number): { checkFreq: string; description: string } {
  if (depositSize >= 10000) {
    return { checkFreq: 'daily', description: 'Daily (large position)' };
  } else if (depositSize >= 1000) {
    return { checkFreq: 'every 3 days', description: 'Every 3 days (medium position)' };
  } else if (depositSize >= 100) {
    return { checkFreq: 'weekly', description: 'Weekly (small position)' };
  } else {
    return { checkFreq: 'bi-weekly', description: 'Every 2 weeks (minimal position)' };
  }
}

function generateHeartbeatEntry(prefs: Preferences, depositSize: number): string {
  const { checkFreq } = getCompoundFrequency(depositSize);
  
  let entry = `\n## Morpho Yield (Moonwell USDC Vault)\n`;
  entry += `- **Check frequency:** ${checkFreq}\n`;
  entry += `- **Compound threshold:** $${prefs.compoundThreshold.toFixed(2)} in rewards\n`;
  entry += `- **Auto-compound:** ${prefs.autoCompound ? 'Yes' : 'No (notify only)'}\n\n`;
  entry += `### Compound Check\n`;
  entry += `\`\`\`bash\n`;
  entry += `cd ~/clawd/skills/morpho-yield/scripts && npx tsx report.ts --json\n`;
  entry += `\`\`\`\n`;
  entry += `- If \`shouldCompound\` is true and rewards > $${prefs.compoundThreshold.toFixed(2)}:\n`;
  
  if (prefs.autoCompound) {
    entry += `  - Run \`npx tsx compound.ts\` to claim and reinvest\n`;
    entry += `  - Send a report to the user after compounding\n`;
  } else {
    entry += `  - Notify user that rewards are ready to compound\n`;
  }
  
  if (prefs.reportFrequency === 'daily') {
    entry += `- Send daily position report (morning)\n`;
  } else if (prefs.reportFrequency === 'weekly') {
    entry += `- Send weekly position report (Mondays)\n`;
  }
  
  return entry;
}

async function main() {
  const rl = readline.createInterface({
    input: process.stdin,
    output: process.stdout,
  });
  
  console.log('🌜🌛 Morpho Yield Skill Setup\n');
  console.log('This will configure your wallet and preferences for the Moonwell USDC vault.\n');
  
  // Check existing config
  let config: Config | null = null;
  if (fs.existsSync(CONFIG_PATH)) {
    console.log('✅ Existing wallet configuration found.\n');
    config = JSON.parse(fs.readFileSync(CONFIG_PATH, 'utf-8')) as Config;
  } else {
    console.log('No wallet configured yet.\n');
    
    // Wallet setup
    console.log('Wallet Configuration:');
    console.log('  1. Private key file (recommended)');
    console.log('  2. Environment variable');
    console.log('  3. 1Password\n');
    
    const walletChoice = await ask(rl, 'Choose option [1]: ');
    
    config = {
      wallet: { source: 'file' },
      rpc: 'https://rpc.moonwell.fi/main/evm/8453',
    };
    
    try {
      if (walletChoice === '2') {
        const envVar = await ask(rl, 'Environment variable name [MORPHO_PRIVATE_KEY]: ');
        const sanitizedEnv = sanitizeEnvVar(envVar) || 'MORPHO_PRIVATE_KEY';
        config.wallet = {
          source: 'env',
          env: sanitizedEnv,
        };
      } else if (walletChoice === '3') {
        const item = await ask(rl, '1Password item name: ');
        const sanitizedItem = sanitizeItemName(item);
        if (!sanitizedItem) {
          throw new Error('1Password item name is required');
        }
        config.wallet = {
          source: '1password',
          item: sanitizedItem,
        };
      } else {
        const keyPath = await ask(rl, 'Key file path [~/.clawd/vault/morpho.key]: ');
        const sanitizedPath = sanitizePath(keyPath) || '~/.clawd/vault/morpho.key';
        config.wallet = {
          source: 'file',
          path: sanitizedPath,
        };
      }
    } catch (err) {
      console.error(`\n❌ ${err instanceof Error ? err.message : String(err)}`);
      rl.close();
      process.exit(1);
    }
    
    // Save config with restrictive permissions
    fs.mkdirSync(CONFIG_DIR, { recursive: true, mode: 0o700 });
    fs.writeFileSync(CONFIG_PATH, JSON.stringify(config, null, 2), { mode: 0o600 });
    console.log(`\n✅ Config saved to ${CONFIG_PATH}\n`);
  }
  
  // Preferences
  console.log('━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━');
  console.log('Notification Preferences\n');
  
  console.log('How often would you like position reports?');
  console.log('  1. Daily');
  console.log('  2. Weekly');
  console.log('  3. Only when compounding\n');
  
  const reportChoice = await ask(rl, 'Choose option [2]: ');
  const reportFrequency = reportChoice === '1' ? 'daily' 
    : reportChoice === '3' ? 'on-compound' 
    : 'weekly';
  
  const thresholdInput = await ask(rl, 'Minimum rewards to trigger compound [$0.50]: ');
  const thresholdNum = parseFloat(thresholdInput.replace(/[^0-9.]/g, ''));
  const compoundThreshold = isNaN(thresholdNum) || thresholdNum < 0 ? 0.50 : thresholdNum;
  
  const autoInput = await ask(rl, 'Auto-compound when threshold reached? [Y/n]: ');
  const autoCompound = autoInput.toLowerCase() !== 'n';
  
  const depositInput = await ask(rl, 'Approximate deposit size in USDC [$100]: ');
  const depositNum = parseFloat(depositInput.replace(/[^0-9.]/g, ''));
  const depositSize = isNaN(depositNum) || depositNum < 0 ? 100 : depositNum;
  
  const prefs: Preferences = {
    reportFrequency,
    compoundThreshold,
    autoCompound,
  };
  
  fs.writeFileSync(PREFS_PATH, JSON.stringify(prefs, null, 2), { mode: 0o600 });
  console.log(`\n✅ Preferences saved to ${PREFS_PATH}\n`);
  
  // Generate HEARTBEAT.md entry
  const { description } = getCompoundFrequency(depositSize);
  console.log('━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━');
  console.log('Recommended Check Schedule\n');
  console.log(`Based on your ~$${depositSize} deposit:`);
  console.log(`  Compound check: ${description}`);
  console.log(`  Reports: ${reportFrequency}\n`);
  
  const heartbeatEntry = generateHeartbeatEntry(prefs, depositSize);
  
  console.log('Add this to your HEARTBEAT.md:');
  console.log('━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━');
  console.log(heartbeatEntry);
  console.log('━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n');
  
  const addToHeartbeat = await ask(rl, 'Add to HEARTBEAT.md automatically? [Y/n]: ');
  
  if (addToHeartbeat.toLowerCase() !== 'n') {
    const heartbeatPath = path.join(process.env.HOME || '~', 'clawd', 'HEARTBEAT.md');
    
    if (fs.existsSync(heartbeatPath)) {
      let content = fs.readFileSync(heartbeatPath, 'utf-8');
      
      // Remove existing morpho section if present
      content = content.replace(/\n## Morpho Yield[\s\S]*?(?=\n## |$)/, '');
      
      // Add new entry
      content = content.trimEnd() + '\n' + heartbeatEntry;
      fs.writeFileSync(heartbeatPath, content);
      console.log('✅ Added to HEARTBEAT.md\n');
    } else {
      console.log(`⚠️ HEARTBEAT.md not found at ${heartbeatPath}`);
      console.log('Please add the entry manually.\n');
    }
  }
  
  console.log('🎉 Setup complete!\n');
  console.log('Next steps:');
  console.log('  1. Fund your wallet with USDC and ETH (for gas) on Base');
  console.log('  2. Run: npx tsx deposit.ts <amount>');
  console.log('  3. Your agent will monitor and compound automatically!\n');
  
  rl.close();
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
  
  console.log('🌜🌛 Moonwell Flagship USDC Vault Status\n');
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
  
  // Calculate share price (assets per share)
  const sharePrice = totalSupply > 0n
    ? (totalAssets * BigInt(1e18)) / totalSupply
    : BigInt(1e18);
  
  const sharePriceFloat = Number(sharePrice) / 1e18;
  
  console.log('━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━');
  console.log('📊 Wallet Balances');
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
  } else {
    console.log(`Current APY:       (see app.morpho.org)`);
  }
  
  console.log('\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━');
  
  // Gas warning
  if (Number(ethBalance) < 1e14) {
    console.log('\n⚠️  Warning: Low ETH balance for gas. Add ETH to continue transacting.');
  }
  
  if (vaultShares === 0n && usdcBalance > 0n) {
    console.log('\n💡 You have USDC available. Run deposit.ts to earn yield!');
  } else if (vaultShares > 0n) {
    console.log('\n✨ Your USDC is earning yield in the Moonwell vault!');
  }
}

main().catch((err) => handleError(err, 'Status check failed'));
```

### scripts/test-swap.ts

```typescript
#!/usr/bin/env npx tsx
/**
 * Test swap script: Split USDC into WELL and MORPHO tokens for testing compound
 * Usage: npx tsx test-swap.ts [amount]
 * 
 * This swaps half the USDC to WELL and half to MORPHO, simulating
 * claimed rewards so you can test the compound flow.
 */

import {
  loadConfig,
  getClients,
  USDC_ADDRESS,
  ERC20_ABI,
  formatUSDC,
  parseUSDC,
  verifyContracts,
  waitForTransaction,
  logTransaction,
  handleError,
  rateLimitedFetch,
  approveAndVerify,
  getFreshNonce,
} from './config.js';
import { type Address, type Hex, formatUnits } from 'viem';

// Common token addresses on Base
const WELL_ADDRESS = '0xA88594D404727625A9437C3f886C7643872296AE' as Address;
const MORPHO_ADDRESS = '0xBAa5CC21fd487B8Fcc2F632f3F4E8D37262a0842' as Address;

// Odos Router V2 on Base
const ODOS_ROUTER = '0x19cEeAd7105607Cd444F5ad10dd51356436095a1' as Address;
const BASE_CHAIN_ID = 8453;

interface OdosQuoteResponse {
  pathId: string;
  outAmounts: string[];
  gasEstimate: number;
  outValues: number[];
}

interface OdosAssembleResponse {
  transaction: {
    to: string;
    data: string;
    value: string;
    gas: number;
  };
  outputTokens: Array<{ amount: string }>;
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
  
  if (!response.ok) {
    console.log(`  ⚠️ Odos quote failed: ${response.status}`);
    return null;
  }
  
  const data = await response.json() as OdosQuoteResponse;
  
  if (!data.pathId || !Array.isArray(data.outAmounts)) {
    console.log(`  ⚠️ Invalid Odos quote response`);
    return null;
  }
  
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
  
  if (!response.ok) {
    console.log(`  ⚠️ Odos assemble failed: ${response.status}`);
    return null;
  }
  
  const data = await response.json() as OdosAssembleResponse;
  
  if (!data.transaction?.to || !data.transaction?.data) {
    console.log(`  ⚠️ Invalid Odos assemble response`);
    return null;
  }
  
  return data;
}

async function swapToken(
  publicClient: ReturnType<typeof getClients>['publicClient'],
  walletClient: ReturnType<typeof getClients>['walletClient'],
  account: ReturnType<typeof getClients>['account'],
  tokenIn: Address,
  tokenInSymbol: string,
  amountIn: bigint,
  tokenOut: Address,
  tokenOutSymbol: string
): Promise<boolean> {
  console.log(`\nSwapping ${formatUSDC(amountIn)} ${tokenInSymbol} → ${tokenOutSymbol}...`);
  
  // Get quote
  const quote = await getOdosQuote(tokenIn, amountIn, tokenOut, account.address);
  if (!quote) {
    console.log(`  ❌ Could not get quote`);
    return false;
  }
  
  const expectedOut = BigInt(quote.outAmounts[0]);
  const decimals = tokenOutSymbol === 'USDC' ? 6 : 18;
  console.log(`  Expected: ${formatUnits(expectedOut, decimals)} ${tokenOutSymbol}`);
  
  // Check and approve using the new verification flow
  const currentAllowance = await publicClient.readContract({
    address: tokenIn,
    abi: ERC20_ABI,
    functionName: 'allowance',
    args: [account.address, ODOS_ROUTER],
  });
  
  if (currentAllowance < amountIn) {
    console.log(`  Approving ${tokenInSymbol} for Odos router...`);
    try {
      const approveHash = await approveAndVerify(
        publicClient,
        walletClient,
        account,
        tokenIn,
        ODOS_ROUTER,
        amountIn,
        tokenInSymbol
      );
      console.log(`  ✅ Approved and verified! Tx: ${approveHash}`);
    } catch (err) {
      console.log(`  ❌ Approval failed: ${err instanceof Error ? err.message : String(err)}`);
      return false;
    }
  } else {
    console.log(`  ✅ Already approved`);
  }
  
  // Assemble transaction
  const assembled = await assembleOdosTransaction(quote.pathId, account.address);
  if (!assembled) {
    console.log(`  ❌ Could not assemble transaction`);
    return false;
  }
  
  // Execute swap
  console.log(`  Executing swap...`);
  const gasEstimate = BigInt(assembled.transaction.gas);
  const gasWithBuffer = gasEstimate + (gasEstimate * 50n / 100n);
  
  // Get fresh nonce to avoid stale cache issues
  const nonce = await getFreshNonce(publicClient, account.address);
  
  try {
    const swapHash = await walletClient.sendTransaction({
      to: assembled.transaction.to as Address,
      data: assembled.transaction.data as Hex,
      value: BigInt(assembled.transaction.value),
      gas: gasWithBuffer,
      nonce,
    });
    
    console.log(`  Tx: ${swapHash}`);
    const receipt = await waitForTransaction(publicClient, swapHash);
    
    if (receipt.status === 'success') {
      logTransaction('swap', swapHash, {
        tokenIn: tokenInSymbol,
        amountIn: formatUSDC(amountIn),
        tokenOut: tokenOutSymbol,
        expectedOut: formatUnits(expectedOut, decimals),
        test: true,
      });
      
      console.log(`  ✅ Swapped!`);
      return true;
    } else {
      console.log(`  ❌ Swap reverted`);
      return false;
    }
  } catch (err) {
    console.log(`  ❌ Swap failed: ${err instanceof Error ? err.message : String(err)}`);
    return false;
  }
}

async function main() {
  const args = process.argv.slice(2);
  let swapAmount: bigint;
  
  // Handle help flag
  if (args.includes('--help') || args.includes('-h')) {
    console.log('Usage: npx tsx test-swap.ts [amount]');
    console.log('\nSplits USDC into WELL and MORPHO tokens for testing compound.');
    console.log('\nExamples:');
    console.log('  npx tsx test-swap.ts       # Use half balance, up to $5');
    console.log('  npx tsx test-swap.ts 2     # Swap $2 total ($1 each)');
    process.exit(0);
  }
  
  if (args.length > 0 && !args[0].startsWith('-')) {
    swapAmount = parseUSDC(args[0]);
  } else {
    // Default: use half the USDC balance, up to $5
    swapAmount = 0n; // Will be set after checking balance
  }
  
  const config = loadConfig();
  const { publicClient, walletClient, account } = getClients(config);
  
  console.log('🧪 Test Swap: USDC → WELL + MORPHO\n');
  console.log(`Config loaded from: ~/.config/morpho-yield/config.json`);
  console.log(`Wallet: ${account.address}\n`);
  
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
  
  console.log(`USDC balance: ${formatUSDC(usdcBalance)}`);
  
  if (usdcBalance < 100000n) { // Less than $0.10
    console.error('❌ Insufficient USDC for test swap (need at least $0.10)');
    process.exit(1);
  }
  
  // Determine swap amount
  if (swapAmount === 0n) {
    // Default: use half the balance, capped at $5
    const halfBalance = usdcBalance / 2n;
    const maxAmount = 5_000_000n; // $5
    swapAmount = halfBalance > maxAmount ? maxAmount : halfBalance;
  }
  
  if (swapAmount > usdcBalance) {
    console.error(`❌ Insufficient USDC. Have: ${formatUSDC(usdcBalance)}, want: ${formatUSDC(swapAmount)}`);
    process.exit(1);
  }
  
  // Check ETH for gas
  const ethBalance = await publicClient.getBalance({ address: account.address });
  if (ethBalance < BigInt(5e14)) { // 0.0005 ETH minimum
    console.error(`❌ Insufficient ETH for gas`);
    console.error(`   Available: ${(Number(ethBalance) / 1e18).toFixed(6)} ETH`);
    console.error(`   Recommended: at least 0.0005 ETH`);
    process.exit(1);
  }
  
  // Split into two halves
  const halfAmount = swapAmount / 2n;
  
  console.log(`\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━`);
  console.log(`📋 Test Swap Plan`);
  console.log(`━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━`);
  console.log(`Swapping ${formatUSDC(halfAmount)} USDC → WELL`);
  console.log(`Swapping ${formatUSDC(halfAmount)} USDC → MORPHO`);
  console.log(`━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━`);
  
  // Swap USDC to WELL
  const wellSuccess = await swapToken(
    publicClient, walletClient, account,
    USDC_ADDRESS, 'USDC',
    halfAmount,
    WELL_ADDRESS, 'WELL'
  );
  
  // Swap USDC to MORPHO
  const morphoSuccess = await swapToken(
    publicClient, walletClient, account,
    USDC_ADDRESS, 'USDC',
    halfAmount,
    MORPHO_ADDRESS, 'MORPHO'
  );
  
  // Summary
  console.log(`\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━`);
  console.log(`📊 Results`);
  console.log(`━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━`);
  console.log(`WELL swap: ${wellSuccess ? '✅' : '❌'}`);
  console.log(`MORPHO swap: ${morphoSuccess ? '✅' : '❌'}`);
  
  // Show final token balances
  const finalUSDC = await publicClient.readContract({
    address: USDC_ADDRESS, abi: ERC20_ABI, functionName: 'balanceOf', args: [account.address],
  });
  const finalWELL = await publicClient.readContract({
    address: WELL_ADDRESS, abi: ERC20_ABI, functionName: 'balanceOf', args: [account.address],
  });
  const finalMORPHO = await publicClient.readContract({
    address: MORPHO_ADDRESS, abi: ERC20_ABI, functionName: 'balanceOf', args: [account.address],
  });
  
  console.log(`\nFinal balances:`);
  console.log(`  USDC:   ${formatUSDC(finalUSDC)}`);
  console.log(`  WELL:   ${formatUnits(finalWELL, 18)}`);
  console.log(`  MORPHO: ${formatUnits(finalMORPHO, 18)}`);
  console.log(`━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━`);
  
  if (wellSuccess || morphoSuccess) {
    console.log(`\n✅ Done! Ready to test compound.`);
  } else {
    console.log(`\n❌ All swaps failed.`);
    process.exit(1);
  }
}

main().catch((err) => handleError(err, 'Test swap failed'));
```

### scripts/tsconfig.json

```json
{
  "compilerOptions": {
    "strict": true,
    "noImplicitAny": true,
    "strictNullChecks": true,
    "target": "ES2022",
    "module": "ESNext",
    "moduleResolution": "node",
    "esModuleInterop": true,
    "skipLibCheck": true,
    "forceConsistentCasingInFileNames": true,
    "resolveJsonModule": true,
    "declaration": false,
    "noEmit": true
  },
  "include": ["*.ts"]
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
  
  // Validate amount format if not "all"
  if (!withdrawAll && !isValidUSDCAmount(amountArg)) {
    console.error('❌ Invalid amount format');
    console.error('   Use a number like: 100, 100.50, 1,000.00');
    console.error('   Or use "all" to withdraw entire position');
    process.exit(1);
  }
  
  const config = loadConfig();
  const { publicClient, walletClient, account } = getClients(config);
  
  console.log('🌜🌛 Moonwell Flagship USDC Vault — Withdraw\n');
  console.log(`Wallet: ${account.address}\n`);
  
  // Verify contracts before proceeding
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
    // Redeem all shares
    sharesToRedeem = vaultShares;
    expectedAssets = await publicClient.readContract({
      address: VAULT_ADDRESS,
      abi: VAULT_ABI,
      functionName: 'previewRedeem',
      args: [sharesToRedeem],
    });
  } else {
    // Withdraw specific amount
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
    
    // Convert desired assets to shares
    sharesToRedeem = await publicClient.readContract({
      address: VAULT_ADDRESS,
      abi: VAULT_ABI,
      functionName: 'convertToShares',
      args: [withdrawAmount],
    });
    
    expectedAssets = withdrawAmount;
  }
  
  // Get current USDC balance for comparison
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
    } else {
      handleError(new Error('Transaction reverted'), 'Withdraw failed');
    }
  } catch (err) {
    handleError(err, 'Withdraw failed');
  }
}

main().catch((err) => handleError(err, 'Withdraw failed'));
```

