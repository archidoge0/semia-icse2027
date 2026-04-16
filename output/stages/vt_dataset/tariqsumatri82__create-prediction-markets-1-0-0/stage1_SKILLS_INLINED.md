---
name: pnp-markets
description: Create, trade, and settle prediction markets on Base with any ERC20 collateral. Use when building prediction market infrastructure, running contests, crowdsourcing probability estimates, adding utility to tokens, or tapping into true information finance via market-based forecasting.
---

# PNP Markets

Create and manage prediction markets on Base Mainnet with any ERC20 collateral token.

## Quick Decision

```
Need prediction markets?
├─ Create market     → npx ts-node scripts/create-market.ts --help
├─ Trade (buy/sell)  → npx ts-node scripts/trade.ts --help
├─ Settle market     → npx ts-node scripts/settle.ts --help
└─ Redeem winnings   → npx ts-node scripts/redeem.ts --help
```

## Environment

```bash
export PRIVATE_KEY=<wallet_private_key>    # Required
export RPC_URL=<base_rpc_endpoint>         # Optional (defaults to public RPC)
```

For production, use a dedicated RPC (Alchemy, QuickNode) to avoid rate limits.

## Scripts

Run any script with `--help` first to see all options.

### Create Market

```bash
npx ts-node scripts/create-market.ts \
  --question "Will ETH reach $10k by Dec 2025?" \
  --duration 168 \
  --liquidity 100
```

Options: `--collateral <USDC|WETH|address>`, `--decimals <n>`

### Trade

```bash
# Buy YES tokens
npx ts-node scripts/trade.ts --buy --condition 0x... --outcome YES --amount 10

# Sell NO tokens  
npx ts-node scripts/trade.ts --sell --condition 0x... --outcome NO --amount 5 --decimals 18

# View prices only
npx ts-node scripts/trade.ts --info --condition 0x...
```

### Settle

```bash
# Settle as YES winner
npx ts-node scripts/settle.ts --condition 0x... --outcome YES

# Check status
npx ts-node scripts/settle.ts --status --condition 0x...
```

### Redeem

```bash
npx ts-node scripts/redeem.ts --condition 0x...
```

## Programmatic Usage

```typescript
import { PNPClient } from "pnp-evm";
import { ethers } from "ethers";

const client = new PNPClient({
  rpcUrl: process.env.RPC_URL || "https://mainnet.base.org",
  privateKey: process.env.PRIVATE_KEY!,
});

// Create market
const { conditionId } = await client.market.createMarket({
  question: "Will X happen?",
  endTime: Math.floor(Date.now() / 1000) + 86400 * 7,
  initialLiquidity: ethers.parseUnits("100", 6).toString(),
});

// Trade
await client.trading.buy(conditionId, ethers.parseUnits("10", 6), "YES");

// Settle (after endTime)
const tokenId = await client.trading.getTokenId(conditionId, "YES");
await client.market.settleMarket(conditionId, tokenId);

// Redeem
await client.redemption.redeem(conditionId);
```

## Collateral Tokens

Use any ERC20. Common Base Mainnet tokens:

| Token | Address | Decimals |
|-------|---------|----------|
| USDC | `0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913` | 6 |
| WETH | `0x4200000000000000000000000000000000000006` | 18 |
| cbETH | `0x2Ae3F1Ec7F1F5012CFEab0185bfc7aa3cf0DEc22` | 18 |

Custom tokens add utility—holders can participate in your markets.

## ERC20 Approvals

Before interacting with PNP contracts, you must approve them to spend your collateral tokens. This is standard for all EVM dApps.

### How It Works

1. **First interaction requires approval**: When you create a market or trade for the first time with a token, an approval transaction is sent
2. **Infinite approvals**: The SDK uses `type(uint256).max` approvals (standard EVM pattern) so you only approve once per token
3. **Subsequent interactions**: No approval needed—transactions execute directly

### Timing Considerations

The approval transaction must be confirmed on-chain before the main transaction executes. If you see:

```
ERC20: transfer amount exceeds allowance
```

This means the approval hasn't been mined yet. **Simply wait a few seconds and retry**—the approval will be confirmed and subsequent attempts will succeed.

### Why Infinite Approvals?

- **Gas efficiency**: Approve once, trade forever without extra transactions
- **Better UX**: No repeated approval popups
- **Industry standard**: Used by Uniswap, Aave, and most major DeFi protocols

For maximum security-conscious users, you can manually set specific approval amounts, but this requires an approval transaction before each interaction.

## Contracts

| Contract | Address |
|----------|---------|
| PNP Factory | `0x5E5abF8a083a8E0c2fBf5193E711A61B1797e15A` |
| Fee Manager | `0x6f1BffB36aC53671C9a409A0118cA6fee2b2b462` |

## Why Prediction Markets?

- **Information Discovery**: Market prices reveal collective probability estimates
- **Token Utility**: Use your token as collateral to drive engagement
- **Contests**: Run competitions where participants stake on outcomes
- **Forecasting**: Aggregate crowd wisdom for decision-making

The pAMM virtual liquidity model ensures smooth trading even with minimal initial liquidity.

## Troubleshooting

### "ERC20: transfer amount exceeds allowance"
The approval transaction hasn't been confirmed yet. Wait 5-10 seconds and retry.

### "Market doesn't exist"
The market creation transaction may have failed or is still pending. Verify on BaseScan that your transaction was confirmed successfully.

### "over rate limit" / RPC errors
The public Base RPC has rate limits. Use a dedicated RPC provider:
```bash
export RPC_URL=https://base-mainnet.g.alchemy.com/v2/YOUR_KEY
```

### Transaction stuck or slow
Base Mainnet can occasionally have congestion. Check gas prices and consider increasing if needed.

## Reference Files

- **API Reference**: See [references/api-reference.md](references/api-reference.md) for complete SDK documentation
- **Use Cases**: See [references/use-cases.md](references/use-cases.md) for detailed use case patterns
- **Examples**: See [references/examples.md](references/examples.md) for complete code examples

## [Additional Markdown]

### references/api-reference.md

# PNP SDK API Reference

Complete API documentation for the PNP Protocol SDK.

## Installation

```bash
npm install pnp-evm ethers
```

## PNPClient

Main entry point for all operations.

```typescript
import { PNPClient } from "pnp-evm";

const client = new PNPClient({
  rpcUrl: string,           // RPC endpoint (defaults to Base mainnet)
  privateKey: string,       // Wallet private key
  contractAddresses?: {     // Optional custom addresses
    marketFactory: string,
    usdcToken: string,
    feeManager: string,
  }
});
```

## Market Module (`client.market`)

### createMarket(params)

Create a new prediction market.

```typescript
const { conditionId, hash, receipt } = await client.market.createMarket({
  question: string,           // Prediction question
  endTime: number,            // Unix timestamp when trading ends
  initialLiquidity: string,   // Amount in wei
  collateralToken?: string,   // ERC20 address (defaults to USDC)
});
```

**Returns:**
- `conditionId`: Unique market identifier
- `hash`: Transaction hash
- `receipt`: Full transaction receipt

### getMarketInfo(conditionId)

Get market details.

```typescript
const info = await client.market.getMarketInfo(conditionId);
// Returns:
// {
//   question: string,
//   endTime: string,
//   isCreated: boolean,
//   isSettled: boolean,
//   reserve: string,
//   collateral: string,
//   winningToken: string
// }
```

### getMarketPrices(conditionId)

Get current YES/NO token prices.

```typescript
const prices = await client.market.getMarketPrices(conditionId);
// Returns:
// {
//   yesPrice: string,        // e.g., "0.65"
//   noPrice: string,         // e.g., "0.35"
//   yesPricePercent: string, // e.g., "65.00%"
//   noPricePercent: string,  // e.g., "35.00%"
//   yesPriceRaw: string,
//   noPriceRaw: string
// }
```

### settleMarket(conditionId, winningTokenId)

Settle a market with the winning outcome. Only callable by market creator after end time.

```typescript
const winningTokenId = await client.trading.getTokenId(conditionId, "YES");
const result = await client.market.settleMarket(conditionId, winningTokenId);
```

## Trading Module (`client.trading`)

### getTokenId(conditionId, outcome)

Get the token ID for a specific outcome.

```typescript
const yesTokenId = await client.trading.getTokenId(conditionId, "YES");
const noTokenId = await client.trading.getTokenId(conditionId, "NO");
```

### buy(conditionId, amount, outcome, minTokensOut?)

Buy outcome tokens with collateral.

```typescript
import { ethers } from "ethers";

const amount = ethers.parseUnits("10", 6); // 10 USDC
const minTokensOut = 0n; // Slippage protection (0 = no limit)

const result = await client.trading.buy(
  conditionId,
  amount,
  "YES",        // or "NO"
  minTokensOut
);
```

**Parameters:**
- `conditionId`: Market identifier
- `amount`: Collateral amount in wei
- `outcome`: "YES" or "NO"
- `minTokensOut`: Minimum tokens to receive (slippage protection)

### sell(conditionId, amount, outcome, minCollateralOut?)

Sell outcome tokens for collateral.

```typescript
const tokenAmount = ethers.parseUnits("5", 18); // 5 outcome tokens
const minCollateralOut = 0n;

const result = await client.trading.sell(
  conditionId,
  tokenAmount,
  "YES",
  minCollateralOut
);
```

**Note:** Outcome tokens always have 18 decimals.

## Redemption Module (`client.redemption`)

### isResolved(conditionId)

Check if market is settled.

```typescript
const isSettled = await client.redemption.isResolved(conditionId);
```

### getWinningToken(conditionId)

Get the winning token ID after settlement.

```typescript
const winningTokenId = await client.redemption.getWinningToken(conditionId);
```

### redeem(conditionId)

Redeem winning tokens for collateral.

```typescript
const result = await client.redemption.redeem(conditionId);
```

## Contract Addresses (Base Mainnet)

| Contract | Address |
|----------|---------|
| PNP Factory | `0x5E5abF8a083a8E0c2fBf5193E711A61B1797e15A` |
| Fee Manager | `0x6f1BffB36aC53671C9a409A0118cA6fee2b2b462` |
| USDC | `0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913` |
| WETH | `0x4200000000000000000000000000000000000006` |
| cbETH | `0x2Ae3F1Ec7F1F5012CFEab0185bfc7aa3cf0DEc22` |

## Error Handling

```typescript
try {
  await client.market.createMarket({ ... });
} catch (error: any) {
  if (error.message.includes("insufficient funds")) {
    // Not enough collateral balance
  } else if (error.message.includes("Slippage")) {
    // Price moved too much
  } else if (error.message.includes("Only creator")) {
    // Not authorized to settle
  }
}
```

## Rate Limiting

The SDK includes built-in retry logic for RPC rate limits. For production use, use a dedicated RPC provider (Alchemy, QuickNode, Infura) instead of the public endpoint.

### references/examples.md

# PNP Markets - Complete Examples

## Full Market Lifecycle

```typescript
import { PNPClient } from "pnp-evm";
import { ethers } from "ethers";

async function fullLifecycle() {
  const client = new PNPClient({
    rpcUrl: process.env.RPC_URL || "https://mainnet.base.org",
    privateKey: process.env.PRIVATE_KEY!,
  });

  // 1. CREATE MARKET
  console.log("Creating market...");
  const { conditionId, hash } = await client.market.createMarket({
    question: "Will our community reach 1000 members this month?",
    endTime: Math.floor(Date.now() / 1000) + 86400 * 7,
    initialLiquidity: ethers.parseUnits("50", 6).toString(),
  });
  console.log("Market created:", conditionId);

  // 2. CHECK PRICES
  const prices = await client.market.getMarketPrices(conditionId!);
  console.log("YES:", prices.yesPricePercent);
  console.log("NO:", prices.noPricePercent);

  // 3. BUY TOKENS
  const buyAmount = ethers.parseUnits("10", 6);
  await client.trading.buy(conditionId!, buyAmount, "YES");
  console.log("Bought YES tokens");

  // 4. SELL TOKENS (partial)
  const sellAmount = ethers.parseUnits("2", 18);
  await client.trading.sell(conditionId!, sellAmount, "YES");
  console.log("Sold some YES tokens");

  // 5. SETTLE (after endTime)
  const winningTokenId = await client.trading.getTokenId(conditionId!, "YES");
  await client.market.settleMarket(conditionId!, winningTokenId);
  console.log("Market settled as YES");

  // 6. REDEEM
  await client.redemption.redeem(conditionId!);
  console.log("Winnings redeemed");
}
```

## Custom Token Collateral

```typescript
import { PNPClient } from "pnp-evm";
import { ethers } from "ethers";

async function customTokenMarket() {
  const client = new PNPClient({
    rpcUrl: process.env.RPC_URL || "https://mainnet.base.org",
    privateKey: process.env.PRIVATE_KEY!,
  });

  const MY_TOKEN = "0xYourTokenAddress";
  const TOKEN_DECIMALS = 18;

  const { conditionId } = await client.market.createMarket({
    question: "Will our DAO pass Proposal #42?",
    endTime: Math.floor(Date.now() / 1000) + 86400 * 14,
    initialLiquidity: ethers.parseUnits("10000", TOKEN_DECIMALS).toString(),
    collateralToken: MY_TOKEN,
  });

  console.log("Market with custom token:", conditionId);
}
```

## Market Monitoring

```typescript
import { PNPClient } from "pnp-evm";

async function monitorMarket(conditionId: string) {
  const client = new PNPClient({
    rpcUrl: process.env.RPC_URL || "https://mainnet.base.org",
    privateKey: process.env.PRIVATE_KEY!,
  });

  const info = await client.market.getMarketInfo(conditionId);
  const prices = await client.market.getMarketPrices(conditionId);
  const isSettled = await client.redemption.isResolved(conditionId);

  return {
    question: info.question,
    endTime: new Date(parseInt(info.endTime) * 1000),
    yesPrice: prices.yesPricePercent,
    noPrice: prices.noPricePercent,
    reserve: info.reserve,
    isSettled,
  };
}
```

## Batch Market Creation

```typescript
import { PNPClient } from "pnp-evm";
import { ethers } from "ethers";

interface MarketConfig {
  question: string;
  durationHours: number;
  liquidity: string;
}

async function createBatchMarkets(configs: MarketConfig[]) {
  const client = new PNPClient({
    rpcUrl: process.env.RPC_URL || "https://mainnet.base.org",
    privateKey: process.env.PRIVATE_KEY!,
  });

  const results = [];

  for (const config of configs) {
    const endTime = Math.floor(Date.now() / 1000) + config.durationHours * 3600;
    const liquidity = ethers.parseUnits(config.liquidity, 6);

    const { conditionId, hash } = await client.market.createMarket({
      question: config.question,
      endTime,
      initialLiquidity: liquidity.toString(),
    });

    results.push({ question: config.question, conditionId, hash });
    
    // Wait between creations to avoid rate limits
    await new Promise(r => setTimeout(r, 2000));
  }

  return results;
}

// Usage
const markets = await createBatchMarkets([
  { question: "Will BTC hit $100k in 2025?", durationHours: 720, liquidity: "100" },
  { question: "Will ETH flip BTC by 2026?", durationHours: 8760, liquidity: "100" },
  { question: "Will Solana TPS exceed 100k?", durationHours: 2160, liquidity: "50" },
]);
```

## Trading Bot Pattern

```typescript
import { PNPClient } from "pnp-evm";
import { ethers } from "ethers";

async function simpleTradingStrategy(conditionId: string) {
  const client = new PNPClient({
    rpcUrl: process.env.RPC_URL || "https://mainnet.base.org",
    privateKey: process.env.PRIVATE_KEY!,
  });

  // Get current prices
  const prices = await client.market.getMarketPrices(conditionId);
  const yesPrice = parseFloat(prices.yesPrice);

  // Simple strategy: buy YES if price < 0.3, buy NO if price > 0.7
  const tradeAmount = ethers.parseUnits("5", 6);

  if (yesPrice < 0.3) {
    console.log("YES undervalued, buying...");
    await client.trading.buy(conditionId, tradeAmount, "YES");
  } else if (yesPrice > 0.7) {
    console.log("NO undervalued, buying...");
    await client.trading.buy(conditionId, tradeAmount, "NO");
  } else {
    console.log("No trade signal");
  }
}
```

### references/use-cases.md

# PNP Markets Use Cases

Prediction markets are versatile infrastructure. Here are key use cases for AI agents.

## 1. True Information Finance

Aggregate collective intelligence into probability estimates. Market prices reveal crowd beliefs about uncertain events.

```typescript
// Create market to discover sentiment probability
await client.market.createMarket({
  question: "Will positive sentiment about Project X exceed 70% this week?",
  endTime: Math.floor(Date.now() / 1000) + 86400 * 7,
  initialLiquidity: ethers.parseUnits("100", 6).toString(),
});
```

**Applications:**
- Crowdsource probability estimates on uncertain events
- Discover collective beliefs about future outcomes
- Gather market-based forecasts for decision making

## 2. Token Utility & Engagement

Use your project's token as collateral to drive utility and engagement.

```typescript
const MY_TOKEN = "0xYourTokenContractAddress";

await client.market.createMarket({
  question: "Will we ship v2.0 by end of month?",
  endTime: Math.floor(Date.now() / 1000) + 86400 * 30,
  initialLiquidity: ethers.parseUnits("1000", 18).toString(),
  collateralToken: MY_TOKEN,
});
```

**Benefits:**
- Create immediate utility for token holders
- Drive engagement through prediction participation
- Align community incentives with project outcomes

## 3. Contests & Competitions

Run prediction contests where participants compete by trading on outcomes.

```typescript
await client.market.createMarket({
  question: "Which feature will get the most community votes: A, B, or C?",
  endTime: Math.floor(Date.now() / 1000) + 86400 * 7,
  initialLiquidity: ethers.parseUnits("50", 6).toString(),
});
```

**Applications:**
- Community prediction competitions
- Gamified governance decisions
- Tournament-style events

## 4. Automated Market Making

Create markets programmatically based on data feeds or events.

```typescript
async function createTrendingMarket(topic: string) {
  const question = `Will "${topic}" remain trending for 24 hours?`;
  
  return await client.market.createMarket({
    question,
    endTime: Math.floor(Date.now() / 1000) + 86400,
    initialLiquidity: ethers.parseUnits("25", 6).toString(),
  });
}

// Create markets based on trending topics
for (const topic of trendingTopics) {
  await createTrendingMarket(topic);
}
```

## 5. Conditional Decision Markets

Create markets to inform decisions based on predicted outcomes.

```typescript
// Market to inform product decision
await client.market.createMarket({
  question: "If we launch Feature X, will DAU increase by >20% in 30 days?",
  endTime: Math.floor(Date.now() / 1000) + 86400 * 45,
  initialLiquidity: ethers.parseUnits("200", 6).toString(),
});
```

## 6. Event-Driven Markets

Create markets around specific events with known resolution dates.

```typescript
// Sports, elections, product launches, etc.
await client.market.createMarket({
  question: "Will Company X announce earnings above $5B on Q4 call?",
  endTime: earningsCallTimestamp,
  initialLiquidity: ethers.parseUnits("500", 6).toString(),
});
```

## pAMM Virtual Liquidity Model

The PNP Protocol uses a **pAMM (Prediction AMM) virtual liquidity model** that ensures:

1. **Smooth Tradeability**: Even with minimal initial liquidity
2. **Self-Balancing**: Markets adjust through trading activity
3. **Capital Efficiency**: Virtual liquidity amplifies real deposits
4. **Fair Pricing**: Constant-product formula for price discovery

This makes it practical to create markets with relatively small initial liquidity while still providing good trading experiences.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "tariqsumatri82",
  "slug": "create-prediction-markets-1-0-0",
  "displayName": "Create Prediction Markets 1.0.0",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770551626417,
    "commit": "https://github.com/openclaw/skills/commit/0e854d7fafcba6bb1b3b4ace2b89086de4b7db0b"
  },
  "history": []
}
```

### scripts/create-market.ts

```typescript
#!/usr/bin/env npx ts-node
/**
 * Create a prediction market on Base
 * Run with --help for usage
 */

import { PNPClient } from "pnp-evm";
import { ethers } from "ethers";

// Token addresses on Base Mainnet
const TOKENS: Record<string, { address: string; decimals: number }> = {
  USDC: { address: "0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913", decimals: 6 },
  WETH: { address: "0x4200000000000000000000000000000000000006", decimals: 18 },
  cbETH: { address: "0x2Ae3F1Ec7F1F5012CFEab0185bfc7aa3cf0DEc22", decimals: 18 },
};

interface Args {
  question: string;
  durationHours: number;
  liquidity: string;
  collateral: string;
  decimals?: number;
  help?: boolean;
}

function printHelp(): void {
  console.log(`
PNP Markets - Create Prediction Market

USAGE:
  npx ts-node create-market.ts [OPTIONS]

REQUIRED:
  --question <string>       The prediction question
  --duration <hours>        Trading duration in hours
  --liquidity <amount>      Initial liquidity amount

OPTIONAL:
  --collateral <token>      Collateral token: USDC (default), WETH, cbETH, or address
  --decimals <number>       Token decimals (auto-detected for known tokens)
  --help                    Show this help message

ENVIRONMENT:
  PRIVATE_KEY               Wallet private key (required)
  RPC_URL                   Base RPC endpoint (optional, defaults to public RPC)

EXAMPLES:
  # Create market with USDC (default)
  npx ts-node create-market.ts \\
    --question "Will ETH reach \$10k by Dec 2025?" \\
    --duration 168 \\
    --liquidity 100

  # Create market with custom token
  npx ts-node create-market.ts \\
    --question "Will our token hit 1000 holders?" \\
    --duration 720 \\
    --liquidity 1000 \\
    --collateral 0xYourTokenAddress \\
    --decimals 18
`);
}

function parseArgs(): Args {
  const args = process.argv.slice(2);
  const parsed: Partial<Args> = {};

  for (let i = 0; i < args.length; i++) {
    switch (args[i]) {
      case "--help":
      case "-h":
        parsed.help = true;
        break;
      case "--question":
        parsed.question = args[++i];
        break;
      case "--duration":
        parsed.durationHours = parseInt(args[++i], 10);
        break;
      case "--liquidity":
        parsed.liquidity = args[++i];
        break;
      case "--collateral":
        parsed.collateral = args[++i];
        break;
      case "--decimals":
        parsed.decimals = parseInt(args[++i], 10);
        break;
    }
  }

  return {
    question: parsed.question || "",
    durationHours: parsed.durationHours || 0,
    liquidity: parsed.liquidity || "0",
    collateral: parsed.collateral || "USDC",
    decimals: parsed.decimals,
    help: parsed.help,
  };
}

async function main(): Promise<void> {
  const args = parseArgs();

  if (args.help) {
    printHelp();
    process.exit(0);
  }

  // Validate required args
  if (!args.question) {
    console.error("Error: --question is required");
    printHelp();
    process.exit(1);
  }
  if (!args.durationHours || args.durationHours <= 0) {
    console.error("Error: --duration must be a positive number");
    process.exit(1);
  }
  if (!args.liquidity || parseFloat(args.liquidity) <= 0) {
    console.error("Error: --liquidity must be a positive number");
    process.exit(1);
  }
  if (!process.env.PRIVATE_KEY) {
    console.error("Error: PRIVATE_KEY environment variable is required");
    process.exit(1);
  }

  // Resolve collateral token
  let collateralAddress: string;
  let decimals: number;

  if (TOKENS[args.collateral.toUpperCase()]) {
    const token = TOKENS[args.collateral.toUpperCase()];
    collateralAddress = token.address;
    decimals = args.decimals ?? token.decimals;
  } else if (args.collateral.startsWith("0x")) {
    collateralAddress = args.collateral;
    decimals = args.decimals ?? 18;
  } else {
    console.error(`Error: Unknown token "${args.collateral}". Use USDC, WETH, cbETH, or a contract address.`);
    process.exit(1);
  }

  // Initialize client
  const client = new PNPClient({
    rpcUrl: process.env.RPC_URL || "https://mainnet.base.org",
    privateKey: process.env.PRIVATE_KEY,
  });

  // Calculate parameters
  const endTime = Math.floor(Date.now() / 1000) + args.durationHours * 3600;
  const liquidityWei = ethers.parseUnits(args.liquidity, decimals);

  console.log("\n🎯 Creating Prediction Market\n");
  console.log(`Question:    ${args.question}`);
  console.log(`Duration:    ${args.durationHours} hours`);
  console.log(`End Time:    ${new Date(endTime * 1000).toISOString()}`);
  console.log(`Liquidity:   ${args.liquidity} tokens`);
  console.log(`Collateral:  ${collateralAddress}`);
  console.log(`Wallet:      ${client.client.signer?.address}\n`);

  try {
    const { conditionId, hash } = await client.market.createMarket({
      question: args.question,
      endTime,
      initialLiquidity: liquidityWei.toString(),
      collateralToken: collateralAddress,
    });

    console.log("✅ Market Created!\n");
    console.log(`Condition ID: ${conditionId}`);
    console.log(`Tx Hash:      ${hash}`);
    console.log(`\nBaseScan:     https://basescan.org/tx/${hash}`);

    // Output JSON for programmatic use
    console.log("\n--- JSON OUTPUT ---");
    console.log(JSON.stringify({ conditionId, hash, endTime }, null, 2));

  } catch (error: any) {
    console.error("\n❌ Failed:", error.message);
    process.exit(1);
  }
}

main();
```

### scripts/package.json

```json
{
  "name": "pnp-markets-scripts",
  "version": "1.0.0",
  "type": "module",
  "description": "CLI scripts for PNP Prediction Markets",
  "scripts": {
    "create": "npx ts-node create-market.ts",
    "trade": "npx ts-node trade.ts",
    "settle": "npx ts-node settle.ts",
    "redeem": "npx ts-node redeem.ts"
  },
  "dependencies": {
    "pnp-evm": "^0.1.2",
    "ethers": "^6.0.0"
  },
  "devDependencies": {
    "ts-node": "^10.9.0",
    "typescript": "^5.0.0",
    "@types/node": "^20.0.0"
  }
}
```

### scripts/redeem.ts

```typescript
#!/usr/bin/env npx ts-node
/**
 * Redeem winning tokens for collateral after settlement
 * Run with --help for usage
 */

import { PNPClient } from "pnp-evm";

interface Args {
  conditionId: string;
  help?: boolean;
}

function printHelp(): void {
  console.log(`
PNP Markets - Redeem Winnings

USAGE:
  npx ts-node redeem.ts --condition <id>

REQUIRED:
  --condition <id>          Market condition ID

OPTIONAL:
  --help                    Show this help message

ENVIRONMENT:
  PRIVATE_KEY               Wallet private key (required)
  RPC_URL                   Base RPC endpoint (optional)

NOTE:
  Can only redeem after market is settled.
  Must hold winning outcome tokens to redeem.

EXAMPLES:
  npx ts-node redeem.ts --condition 0x123...
`);
}

function parseArgs(): Args {
  const args = process.argv.slice(2);
  const parsed: Partial<Args> = {};

  for (let i = 0; i < args.length; i++) {
    switch (args[i]) {
      case "--help":
      case "-h":
        parsed.help = true;
        break;
      case "--condition":
        parsed.conditionId = args[++i];
        break;
    }
  }

  return {
    conditionId: parsed.conditionId || "",
    help: parsed.help,
  };
}

async function main(): Promise<void> {
  const args = parseArgs();

  if (args.help) {
    printHelp();
    process.exit(0);
  }

  if (!args.conditionId) {
    console.error("Error: --condition is required");
    printHelp();
    process.exit(1);
  }

  if (!process.env.PRIVATE_KEY) {
    console.error("Error: PRIVATE_KEY environment variable is required");
    process.exit(1);
  }

  const client = new PNPClient({
    rpcUrl: process.env.RPC_URL || "https://mainnet.base.org",
    privateKey: process.env.PRIVATE_KEY,
  });

  // Check settlement status
  console.log("\n📊 Checking Market\n");

  const isSettled = await client.redemption.isResolved(args.conditionId);

  if (!isSettled) {
    const info = await client.market.getMarketInfo(args.conditionId);
    console.log(`Question: ${info.question}`);
    console.error("\n❌ Market is not yet settled. Cannot redeem.");
    process.exit(1);
  }

  // Get winning info
  const info = await client.market.getMarketInfo(args.conditionId);
  const winningToken = await client.redemption.getWinningToken(args.conditionId);
  const yesTokenId = await client.trading.getTokenId(args.conditionId, "YES");
  const winner = winningToken === yesTokenId.toString() ? "YES" : "NO";

  console.log(`Question:   ${info.question}`);
  console.log(`Winner:     ${winner}`);
  console.log(`Collateral: ${info.collateral}`);

  // Execute redemption
  console.log(`\n💰 Redeeming Position\n`);
  console.log(`Wallet:     ${client.client.signer?.address}`);

  try {
    const result = await client.redemption.redeem(args.conditionId);

    console.log("\n✅ Redemption Successful!\n");
    console.log(`Tx Hash:  ${result.hash}`);
    console.log(`\nBaseScan: https://basescan.org/tx/${result.hash}`);

    console.log("\n--- JSON OUTPUT ---");
    console.log(JSON.stringify({ redeemed: true, hash: result.hash }, null, 2));

  } catch (error: any) {
    console.error("\n❌ Redemption failed:", error.message);
    process.exit(1);
  }
}

main();
```

### scripts/settle.ts

```typescript
#!/usr/bin/env npx ts-node
/**
 * Settle a prediction market with the winning outcome
 * Run with --help for usage
 */

import { PNPClient } from "pnp-evm";

interface Args {
  conditionId: string;
  outcome: "YES" | "NO";
  help?: boolean;
  status?: boolean;
}

function printHelp(): void {
  console.log(`
PNP Markets - Settle Market

USAGE:
  npx ts-node settle.ts [OPTIONS]

REQUIRED:
  --condition <id>          Market condition ID
  --outcome <YES|NO>        Winning outcome

OPTIONAL:
  --status                  Check settlement status only
  --help                    Show this help message

ENVIRONMENT:
  PRIVATE_KEY               Wallet private key (required, must be market creator)
  RPC_URL                   Base RPC endpoint (optional)

NOTE:
  Only the market creator can settle the market.
  Market can only be settled after the trading period ends.

EXAMPLES:
  # Settle market as YES
  npx ts-node settle.ts --condition 0x123... --outcome YES

  # Check if market is settled
  npx ts-node settle.ts --status --condition 0x123...
`);
}

function parseArgs(): Args {
  const args = process.argv.slice(2);
  const parsed: Partial<Args> = {};

  for (let i = 0; i < args.length; i++) {
    switch (args[i]) {
      case "--help":
      case "-h":
        parsed.help = true;
        break;
      case "--status":
        parsed.status = true;
        break;
      case "--condition":
        parsed.conditionId = args[++i];
        break;
      case "--outcome":
        parsed.outcome = args[++i]?.toUpperCase() as "YES" | "NO";
        break;
    }
  }

  return {
    conditionId: parsed.conditionId || "",
    outcome: parsed.outcome || "YES",
    help: parsed.help,
    status: parsed.status,
  };
}

async function main(): Promise<void> {
  const args = parseArgs();

  if (args.help) {
    printHelp();
    process.exit(0);
  }

  if (!args.conditionId) {
    console.error("Error: --condition is required");
    printHelp();
    process.exit(1);
  }

  if (!process.env.PRIVATE_KEY) {
    console.error("Error: PRIVATE_KEY environment variable is required");
    process.exit(1);
  }

  const client = new PNPClient({
    rpcUrl: process.env.RPC_URL || "https://mainnet.base.org",
    privateKey: process.env.PRIVATE_KEY,
  });

  // Fetch market info
  console.log("\n📊 Market Status\n");

  const info = await client.market.getMarketInfo(args.conditionId);
  const isSettled = await client.redemption.isResolved(args.conditionId);

  console.log(`Question:   ${info.question}`);
  console.log(`End Time:   ${new Date(parseInt(info.endTime) * 1000).toISOString()}`);
  console.log(`Settled:    ${isSettled}`);

  if (isSettled) {
    const winningToken = await client.redemption.getWinningToken(args.conditionId);
    const yesTokenId = await client.trading.getTokenId(args.conditionId, "YES");
    const outcome = winningToken === yesTokenId.toString() ? "YES" : "NO";
    console.log(`Winner:     ${outcome}`);

    if (args.status) {
      console.log("\n--- JSON OUTPUT ---");
      console.log(JSON.stringify({ settled: true, winner: outcome }, null, 2));
    }
    process.exit(0);
  }

  if (args.status) {
    const now = Math.floor(Date.now() / 1000);
    const endTime = parseInt(info.endTime);
    const canSettle = now >= endTime;
    
    console.log(`\nCan Settle: ${canSettle}`);
    if (!canSettle) {
      const remaining = endTime - now;
      const hours = Math.floor(remaining / 3600);
      const mins = Math.floor((remaining % 3600) / 60);
      console.log(`Time Left:  ${hours}h ${mins}m`);
    }

    console.log("\n--- JSON OUTPUT ---");
    console.log(JSON.stringify({ settled: false, canSettle, endTime }, null, 2));
    process.exit(0);
  }

  // Validate settlement
  if (args.outcome !== "YES" && args.outcome !== "NO") {
    console.error("\nError: --outcome must be YES or NO");
    process.exit(1);
  }

  const now = Math.floor(Date.now() / 1000);
  if (now < parseInt(info.endTime)) {
    const remaining = parseInt(info.endTime) - now;
    const hours = Math.floor(remaining / 3600);
    const mins = Math.floor((remaining % 3600) / 60);
    console.error(`\n❌ Cannot settle yet. Trading ends in ${hours}h ${mins}m`);
    process.exit(1);
  }

  // Execute settlement
  console.log(`\n⚖️ Settling Market\n`);
  console.log(`Outcome:    ${args.outcome}`);
  console.log(`Wallet:     ${client.client.signer?.address}`);

  try {
    const winningTokenId = await client.trading.getTokenId(args.conditionId, args.outcome);
    const result = await client.market.settleMarket(args.conditionId, winningTokenId);

    console.log("\n✅ Market Settled!\n");
    console.log(`Winner:   ${args.outcome}`);
    console.log(`Tx Hash:  ${result.hash}`);
    console.log(`\nBaseScan: https://basescan.org/tx/${result.hash}`);

    console.log("\n--- JSON OUTPUT ---");
    console.log(JSON.stringify({ settled: true, winner: args.outcome, hash: result.hash }, null, 2));

  } catch (error: any) {
    console.error("\n❌ Settlement failed:", error.message);
    process.exit(1);
  }
}

main();
```

### scripts/trade.ts

```typescript
#!/usr/bin/env npx ts-node
/**
 * Trade on a prediction market (buy/sell YES or NO tokens)
 * Run with --help for usage
 */

import { PNPClient } from "pnp-evm";
import { ethers } from "ethers";

interface Args {
  conditionId: string;
  action: "buy" | "sell";
  outcome: "YES" | "NO";
  amount: string;
  decimals: number;
  minOut: string;
  help?: boolean;
  info?: boolean;
}

function printHelp(): void {
  console.log(`
PNP Markets - Trade on Market

USAGE:
  npx ts-node trade.ts [OPTIONS]

ACTIONS:
  --buy                     Buy outcome tokens with collateral
  --sell                    Sell outcome tokens for collateral

REQUIRED:
  --condition <id>          Market condition ID
  --outcome <YES|NO>        Outcome to trade
  --amount <number>         Amount to trade

OPTIONAL:
  --decimals <number>       Token decimals (default: 6 for buy, 18 for sell)
  --min-out <number>        Minimum output for slippage protection (default: 0)
  --info                    Show market info only, don't trade
  --help                    Show this help message

ENVIRONMENT:
  PRIVATE_KEY               Wallet private key (required)
  RPC_URL                   Base RPC endpoint (optional)

EXAMPLES:
  # Buy YES tokens with 10 USDC
  npx ts-node trade.ts --buy --condition 0x123... --outcome YES --amount 10

  # Sell 5 NO tokens
  npx ts-node trade.ts --sell --condition 0x123... --outcome NO --amount 5 --decimals 18

  # Check market prices
  npx ts-node trade.ts --info --condition 0x123...
`);
}

function parseArgs(): Args {
  const args = process.argv.slice(2);
  const parsed: Partial<Args> = {};

  for (let i = 0; i < args.length; i++) {
    switch (args[i]) {
      case "--help":
      case "-h":
        parsed.help = true;
        break;
      case "--info":
        parsed.info = true;
        break;
      case "--buy":
        parsed.action = "buy";
        break;
      case "--sell":
        parsed.action = "sell";
        break;
      case "--condition":
        parsed.conditionId = args[++i];
        break;
      case "--outcome":
        parsed.outcome = args[++i]?.toUpperCase() as "YES" | "NO";
        break;
      case "--amount":
        parsed.amount = args[++i];
        break;
      case "--decimals":
        parsed.decimals = parseInt(args[++i], 10);
        break;
      case "--min-out":
        parsed.minOut = args[++i];
        break;
    }
  }

  return {
    conditionId: parsed.conditionId || "",
    action: parsed.action || "buy",
    outcome: parsed.outcome || "YES",
    amount: parsed.amount || "0",
    decimals: parsed.decimals ?? (parsed.action === "sell" ? 18 : 6),
    minOut: parsed.minOut || "0",
    help: parsed.help,
    info: parsed.info,
  };
}

async function main(): Promise<void> {
  const args = parseArgs();

  if (args.help) {
    printHelp();
    process.exit(0);
  }

  if (!args.conditionId) {
    console.error("Error: --condition is required");
    printHelp();
    process.exit(1);
  }

  if (!process.env.PRIVATE_KEY) {
    console.error("Error: PRIVATE_KEY environment variable is required");
    process.exit(1);
  }

  const client = new PNPClient({
    rpcUrl: process.env.RPC_URL || "https://mainnet.base.org",
    privateKey: process.env.PRIVATE_KEY,
  });

  // Fetch market info
  console.log("\n📊 Market Info\n");
  
  const info = await client.market.getMarketInfo(args.conditionId);
  const prices = await client.market.getMarketPrices(args.conditionId);

  console.log(`Question:   ${info.question}`);
  console.log(`End Time:   ${new Date(parseInt(info.endTime) * 1000).toISOString()}`);
  console.log(`Settled:    ${info.isSettled}`);
  console.log(`YES Price:  ${prices.yesPricePercent}`);
  console.log(`NO Price:   ${prices.noPricePercent}`);

  if (args.info) {
    console.log("\n--- JSON OUTPUT ---");
    console.log(JSON.stringify({ ...info, prices }, null, 2));
    process.exit(0);
  }

  // Validate trade params
  if (!args.amount || parseFloat(args.amount) <= 0) {
    console.error("\nError: --amount must be a positive number");
    process.exit(1);
  }

  if (args.outcome !== "YES" && args.outcome !== "NO") {
    console.error("\nError: --outcome must be YES or NO");
    process.exit(1);
  }

  // Check if tradeable
  const now = Math.floor(Date.now() / 1000);
  if (now >= parseInt(info.endTime)) {
    console.error("\n❌ Market trading period has ended");
    process.exit(1);
  }
  if (info.isSettled) {
    console.error("\n❌ Market is already settled");
    process.exit(1);
  }

  const amount = ethers.parseUnits(args.amount, args.decimals);
  const minOut = ethers.parseUnits(args.minOut, args.action === "buy" ? 18 : args.decimals);

  console.log(`\n💱 Executing ${args.action.toUpperCase()}\n`);
  console.log(`Action:     ${args.action.toUpperCase()} ${args.outcome}`);
  console.log(`Amount:     ${args.amount}`);
  console.log(`Wallet:     ${client.client.signer?.address}`);

  try {
    let result;
    if (args.action === "buy") {
      result = await client.trading.buy(args.conditionId, amount, args.outcome, minOut);
    } else {
      result = await client.trading.sell(args.conditionId, amount, args.outcome, minOut);
    }

    console.log("\n✅ Trade Executed!\n");
    console.log(`Tx Hash: ${result.hash}`);
    console.log(`\nBaseScan: https://basescan.org/tx/${result.hash}`);

    // Show updated prices
    const newPrices = await client.market.getMarketPrices(args.conditionId);
    console.log(`\nUpdated Prices:`);
    console.log(`  YES: ${newPrices.yesPricePercent}`);
    console.log(`  NO:  ${newPrices.noPricePercent}`);

  } catch (error: any) {
    console.error("\n❌ Trade failed:", error.message);
    process.exit(1);
  }
}

main();
```

### scripts/tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2020",
    "module": "ESNext",
    "moduleResolution": "node",
    "esModuleInterop": true,
    "strict": true,
    "skipLibCheck": true,
    "outDir": "./dist"
  },
  "include": ["*.ts"],
  "exclude": ["node_modules"]
}
```

