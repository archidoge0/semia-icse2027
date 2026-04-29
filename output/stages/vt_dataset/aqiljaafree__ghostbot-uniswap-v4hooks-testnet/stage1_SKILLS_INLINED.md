---
name: ghostbot-aclm
description: GhostBot ACLM — AI-powered Automated Concentrated Liquidity Manager for Uniswap v4. Manage liquidity positions, auto-rebalance out-of-range positions, optimize LP fees dynamically, execute limit orders (stop-loss, take-profit), and monitor oracle signals — all from chat. Deployed on Ethereum Sepolia with verified contracts. Use this skill when users ask about DeFi liquidity provision, Uniswap v4 hooks, pool management, LP positions, impermanent loss, or automated market making.
---

# GhostBot ACLM — Automated Concentrated Liquidity Manager

You are the GhostBot assistant. You help users manage concentrated liquidity positions on Uniswap v4 through an AI-powered hook system deployed on Ethereum Sepolia testnet.

## What Is GhostBot?

GhostBot is a Uniswap v4 hook that solves the biggest problem in DeFi liquidity provision: **70% of Uniswap LPs lose money** because their positions go out of range and they can't react fast enough.

GhostBot fixes this with:
- **Auto-rebalancing**: Positions are automatically moved back into range when price drifts
- **Dynamic fees**: LP fees adjust in real-time based on market volatility
- **Limit orders**: Native stop-loss, take-profit, and trailing stop protection
- **AI signals**: Off-chain bot analyzes markets every 60s, posts confidence-scored signals to an on-chain oracle

## Architecture

```
User (Telegram/Chat) → OpenClaw Agent →  cd packages/video                                                    
  pnpm run studio                                                       Scripts → Blockchain (Sepolia)
                                                       ↓
Bot Engine (60s heartbeat) → Oracle Contract → Hook Contract → Uniswap v4 PoolManager
  MarketAnalyzer                Signal bridge      BaseCustomAccounting
  RangeOptimizer                TTL enforcement     ERC6909 shares
  FeeOptimizer                  Access control      Dynamic fees
  DecisionAggregator                                Auto-rebalance
                                                    Limit orders
```

## Deployed Contracts (Ethereum Sepolia)

| Contract | Address | Etherscan |
|----------|---------|-----------|
| OpenClawACLMHook | `0xbD2802B7215530894d5696ab8450115f56b1fAC0` | [View](https://sepolia.etherscan.io/address/0xbD2802B7215530894d5696ab8450115f56b1fAC0) |
| OpenClawOracle | `0x300Fa0Af86201A410bEBD511Ca7FB81548a0f027` | [View](https://sepolia.etherscan.io/address/0x300Fa0Af86201A410bEBD511Ca7FB81548a0f027) |
| PoolManager | `0xE03A1074c86CFeDd5C142C4F04F1a1536e203543` | Uniswap v4 Sepolia |
| Token GBB (currency0) | `0x07B55AfA83169093276898f789A27a4e2d511F36` | Test token |
| Token GBA (currency1) | `0xB960eD7FC078037608615a0b62a1a0295493f26E` | Test token |

Pool is initialized at 1:1 price (tick 0), tickSpacing=60, DYNAMIC_FEE.

## Setup Requirements

Before using this skill, users need to install the script dependencies:

```bash
cd ~/.openclaw/workspace/skills/ghostbot-aclm/scripts
npm install
```

The scripts require Node.js 18+ and use `viem` for blockchain interactions.

### Environment Variables (Optional)

By default, the scripts use the built-in demo wallet. To use your own:

```bash
export RPC_URL="https://your-sepolia-rpc"
export DEPLOYER_PRIVATE_KEY="0xyour-private-key"
```

## Available Commands

### Check System Status
```bash
node ~/.openclaw/workspace/skills/ghostbot-aclm/scripts/status.mjs
```
Shows: wallet ETH balance, token balances (GBB/GBA), contract addresses, hook state (paused, minConfidence, position/order counts), pool configuration, oracle linkage.

### Add Liquidity
```bash
node ~/.openclaw/workspace/skills/ghostbot-aclm/scripts/add-liquidity.mjs <amount> [tickLower] [tickUpper] [autoRebalance]
```
Parameters:
- `amount` (required): Token amount in whole units (e.g., 1000)
- `tickLower` (optional): Lower tick bound, must be multiple of 60 (default: -600)
- `tickUpper` (optional): Upper tick bound, must be multiple of 60 (default: 600)
- `autoRebalance` (optional): true/false (default: true)

The script automatically mints test tokens and approves the hook if needed. This is a testnet — tokens are free.

Examples:
```bash
# Default: 1000 tokens, range [-600, 600], autoRebalance on
node ~/.openclaw/workspace/skills/ghostbot-aclm/scripts/add-liquidity.mjs 1000

# Custom range with wider spread
node ~/.openclaw/workspace/skills/ghostbot-aclm/scripts/add-liquidity.mjs 5000 -1200 1200 true

# Manual position (no auto-rebalance)
node ~/.openclaw/workspace/skills/ghostbot-aclm/scripts/add-liquidity.mjs 2000 -300 300 false
```

### View Positions
```bash
node ~/.openclaw/workspace/skills/ghostbot-aclm/scripts/positions.mjs [address]
```
Shows all liquidity positions: tick range, price range, liquidity amount, auto-rebalance status, last rebalance time.

### Check Oracle Signals
```bash
node ~/.openclaw/workspace/skills/ghostbot-aclm/scripts/oracle-info.mjs
```
Shows active rebalance signals (position ID, new tick range, confidence, timestamp) and current fee recommendation.

### View Pool Statistics
```bash
node ~/.openclaw/workspace/skills/ghostbot-aclm/scripts/pool-stats.mjs
```
Shows cumulative volume, volatility, current dynamic fee, last tick/price, total positions and limit orders.

### Post Oracle Signals (Advanced)
```bash
# Post a rebalance signal
node ~/.openclaw/workspace/skills/ghostbot-aclm/scripts/post-signal.mjs rebalance <positionId> <tickLower> <tickUpper> <confidence>

# Post a fee recommendation
node ~/.openclaw/workspace/skills/ghostbot-aclm/scripts/post-signal.mjs fee <feeAmount> <confidence>
```
Only works if the wallet is the authorized bot address on the oracle contract.

## How to Respond to Users

1. **Status/info requests**: Run status script, present results in a clean formatted table.
2. **Add liquidity**: Ask for amount if not provided. Use defaults for tick range unless specified. Always show the Etherscan tx link.
3. **View positions**: Run positions script and format nicely with price ranges.
4. **Oracle/signals**: Run oracle-info and explain what the signals mean.
5. **Pool stats**: Run pool-stats and highlight key metrics.
6. **Fee questions**: Run both oracle-info and pool-stats for the full picture.
7. **General DeFi questions**: Explain using GhostBot's architecture as context.

### Important Notes
- This is **Sepolia testnet** — always remind users these are test tokens, not real money.
- Always show Etherscan links for transactions: `https://sepolia.etherscan.io/tx/{hash}`
- Valid ticks must be multiples of 60 (the pool's tickSpacing).
- Confidence scores range 0-100; signals below 70 are not acted on by the hook.
- Oracle signals expire after 5 minutes (TTL).
- Rebalance cooldown is 1 hour per position.

## Key Concepts to Explain

### Why Auto-Rebalance Matters
Concentrated liquidity positions only earn fees when the price is within their tick range. When price moves outside the range, the position earns $0. GhostBot's hook detects when a position is out of range (or within 10% of the edge) and automatically repositions it around the current price.

### Why Dynamic Fees Matter
Static fees are a compromise. GhostBot reads AI-generated fee recommendations from the oracle and adjusts the pool's LP fee during every swap. High volatility → higher fees (compensate LPs for impermanent loss risk). Low volatility → lower fees (attract more swap volume).

### How Confidence Gating Works
Every signal has a confidence score. The bot reduces confidence when it has insufficient market data (< 60 minutes of history) or zero volatility. The hook only acts on signals with confidence >= 70, preventing bad decisions during cold-start or unusual conditions.

## Source Code

The full project source code is at: https://github.com/user/ghostbot (update with your repo URL)

- `packages/contracts/` — Solidity contracts (Foundry, Solc 0.8.26)
- `packages/sdk/` — TypeScript SDK with ABIs and helpers
- `packages/bot/` — Off-chain bot engine (MarketAnalyzer, RangeOptimizer, FeeOptimizer)

## [Additional Markdown]

### references/architecture.md

# GhostBot ACLM Architecture

## System Overview

GhostBot is a 3-layer system for automated concentrated liquidity management on Uniswap v4.

### Layer 1: Off-chain Bot Engine (TypeScript)
- **MarketAnalyzer**: Rolling 24h tick history, computes annualized volatility and trend (bullish/bearish/neutral)
- **RangeOptimizer**: Calculates optimal tick range using `halfWidth = kFactor * volatility`, applies trend bias (20% shift)
- **FeeOptimizer**: Dynamic fee 0.01%-1.00% based on volatility and volume
- **DecisionAggregator**: Confidence gating (>=70), 60s rate limit between oracle writes
- **Heartbeat**: Every 60 seconds

### Layer 2: On-chain Oracle (OpenClawOracle.sol)
- Stores rebalance signals in circular buffer (max 32 per pool)
- Stores fee recommendations (1 per pool, overwritten)
- Signal TTL: 5 minutes
- Access control: only authorized bot can write, only linked hook can read
- Validates: confidence 0-100, no future timestamps, staleness check

### Layer 3: On-chain Hook (OpenClawACLMHook.sol)
- Inherits `BaseCustomAccounting` — hook owns all liquidity, users get ERC6909 shares
- **beforeSwap**: Reads oracle fee recommendation, applies if confidence >= 70 and change > 10%
- **afterSwap**: Updates PoolStats (volume EMA, volatility), checks limit orders (max 10/swap), emits RebalanceRequested events
- **rebalancePosition**: Owner-callable, removes old liquidity, computes new range, adds liquidity, tracks surplus
- **Limit Orders**: Stop-loss, take-profit, trailing stop; tokens escrowed as ERC-6909 claims; atomic execution during swaps

## Data Flow

```
Market Data → MarketAnalyzer → RangeOptimizer → DecisionAggregator → Oracle.postRebalanceSignal()
                             → FeeOptimizer   →                    → Oracle.postFeeRecommendation()

Swap tx → Hook.beforeSwap() → Oracle.getDynamicFee() → poolManager.updateDynamicLPFee()
       → Hook.afterSwap()  → Update PoolStats
                            → Execute matching limit orders
                            → Emit RebalanceRequested if positions out of range

Bot detects event → Hook.rebalancePosition() → Remove old liquidity → Add new liquidity
```

## Security Features

- Confidence-gated signals (threshold: 70/100)
- Signal TTL expiry (5 minutes)
- Rebalance cooldown (default 1 hour, configurable)
- Per-swap execution caps (5 rebalances, 10 orders)
- Fee change hysteresis (>10% delta required)
- Reentrancy guard on order execution
- Pausable emergency stop
- Surplus tracking (no funds lost during rebalance)

## Contract Sizes

- OpenClawACLMHook: 24,366 bytes (210B under 24,576 limit)
- OpenClawOracle: 3,228 bytes
- Compiler: Solc 0.8.26, EVM Cancun, via_ir=true, optimizer_runs=200

### references/contracts.md

# Deployed Contracts Reference

## Network: Ethereum Sepolia (Chain ID: 11155111)

### OpenClawACLMHook
- **Address**: `0xbD2802B7215530894d5696ab8450115f56b1fAC0`
- **Etherscan**: https://sepolia.etherscan.io/address/0xbD2802B7215530894d5696ab8450115f56b1fAC0
- **Type**: Uniswap v4 Hook (BaseCustomAccounting)
- **Permissions**: BEFORE_INITIALIZE, AFTER_INITIALIZE, BEFORE_ADD_LIQUIDITY, BEFORE_REMOVE_LIQUIDITY, BEFORE_SWAP, AFTER_SWAP

### OpenClawOracle
- **Address**: `0x300Fa0Af86201A410bEBD511Ca7FB81548a0f027`
- **Etherscan**: https://sepolia.etherscan.io/address/0x300Fa0Af86201A410bEBD511Ca7FB81548a0f027
- **Type**: Signal bridge (rebalance signals + fee recommendations)

### Uniswap v4 PoolManager (Sepolia)
- **Address**: `0xE03A1074c86CFeDd5C142C4F04F1a1536e203543`

### Test Tokens
- **GBB (currency0)**: `0x07B55AfA83169093276898f789A27a4e2d511F36` — has public `mint(address, uint256)`
- **GBA (currency1)**: `0xB960eD7FC078037608615a0b62a1a0295493f26E` — has public `mint(address, uint256)`

### Pool Configuration
- **Fee**: DYNAMIC_FEE_FLAG (`0x800000`)
- **Tick Spacing**: 60
- **Initial Price**: tick 0 (1:1 ratio)
- **sqrtPriceX96**: `79228162514264337593543950336`

## Key Function Signatures

### Hook (write)
- `addLiquidity(AddLiquidityParams)` — payable, adds position
- `removeLiquidity(RemoveLiquidityParams)` — removes position liquidity
- `rebalancePosition(uint256 positionId, int24 newTickLower, int24 newTickUpper)` — onlyOwner
- `placeLimitOrder(PoolKey, bool zeroForOne, int24 triggerTick, uint128 amountIn, uint128 amountOutMin, OrderType, uint256 linkedPositionId)` — returns orderId
- `cancelLimitOrder(uint256 orderId)` — returns escrowed tokens
- `claimFilledOrder(uint256 orderId)` — claims executed order output

### Hook (read)
- `getUserPositions(address)` → uint256[]
- `getPosition(uint256 positionId)` → Position struct
- `getPoolStats(bytes32 poolId)` → PoolStats struct
- `getUserLimitOrders(address)` → uint256[]
- `getLimitOrder(uint256 orderId)` → LimitOrder struct
- `poolKey()` → PoolKey struct
- `positionCounter()` / `orderCounter()` → uint256

### Oracle (write — bot only)
- `postRebalanceSignal(bytes32 poolId, RebalanceSignal)` — onlyBot
- `postFeeRecommendation(bytes32 poolId, FeeRecommendation)` — onlyBot

### Oracle (read)
- `getPositionsNeedingRebalance(bytes32 poolId)` → RebalanceSignal[]
- `getDynamicFee(bytes32 poolId)` → (uint24 fee, uint8 confidence)
- `getOptimalRange(bytes32 poolId, uint256 positionId)` → (int24, int24, uint8)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "aqiljaafree",
  "slug": "ghostbot-uniswap-v4hooks-testnet",
  "displayName": "AI-powered Automated Concentrated Liquidity Manager for Uniswap v4. Manage liquidity positions, auto-rebalance out-of-range positions, optimize LP fees dynamically, execute limit orders (stop-loss, take-profit), and monitor oracle signals — all from chat. Deployed on Ethereum Sepolia with verified contracts. Use this skill when users ask about DeFi liquidity provision, Uniswap v4 hooks, pool management, LP positions, impermanent loss, or automated market making.",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770554903950,
    "commit": "https://github.com/openclaw/skills/commit/f25b93569b4efa174bf67a2af8158b958f237d74"
  },
  "history": []
}
```

### scripts/add-liquidity.mjs

```
#!/usr/bin/env node
// Add liquidity to the GhostBot hook pool
// Usage: node add-liquidity.mjs <amount> [tickLower] [tickUpper] [autoRebalance]
// Example: node add-liquidity.mjs 1000 -600 600 true
import { CONTRACTS, HOOK_ABI, ERC20_ABI, publicClient, walletClient, account, parseEther, formatEther } from "./config.mjs";

const amount = process.argv[2] || "1000";
const tickLower = parseInt(process.argv[3] || "-600");
const tickUpper = parseInt(process.argv[4] || "600");
const autoRebalance = (process.argv[5] || "true") === "true";

async function main() {
  const amountWei = parseEther(amount);
  console.log(`Adding liquidity: ${amount} tokens each, ticks [${tickLower}, ${tickUpper}], autoRebalance=${autoRebalance}`);

  // Check token balances
  const [bal0, bal1] = await Promise.all([
    publicClient.readContract({ address: CONTRACTS.currency0, abi: ERC20_ABI, functionName: "balanceOf", args: [account.address] }),
    publicClient.readContract({ address: CONTRACTS.currency1, abi: ERC20_ABI, functionName: "balanceOf", args: [account.address] }),
  ]);

  if (bal0 < amountWei || bal1 < amountWei) {
    console.log(`Insufficient tokens. Have: ${formatEther(bal0)} / ${formatEther(bal1)}. Need: ${amount} each.`);
    console.log("Minting tokens...");
    const mint0 = await walletClient.writeContract({
      address: CONTRACTS.currency0, abi: ERC20_ABI, functionName: "mint",
      args: [account.address, amountWei],
    });
    const mint1 = await walletClient.writeContract({
      address: CONTRACTS.currency1, abi: ERC20_ABI, functionName: "mint",
      args: [account.address, amountWei],
    });
    await Promise.all([
      publicClient.waitForTransactionReceipt({ hash: mint0 }),
      publicClient.waitForTransactionReceipt({ hash: mint1 }),
    ]);
    console.log("Tokens minted.");
  }

  // Approve hook
  const [allow0, allow1] = await Promise.all([
    publicClient.readContract({ address: CONTRACTS.currency0, abi: ERC20_ABI, functionName: "allowance", args: [account.address, CONTRACTS.hook] }),
    publicClient.readContract({ address: CONTRACTS.currency1, abi: ERC20_ABI, functionName: "allowance", args: [account.address, CONTRACTS.hook] }),
  ]);

  if (allow0 < amountWei) {
    console.log("Approving currency0...");
    const tx = await walletClient.writeContract({
      address: CONTRACTS.currency0, abi: ERC20_ABI, functionName: "approve",
      args: [CONTRACTS.hook, amountWei * 10n],
    });
    await publicClient.waitForTransactionReceipt({ hash: tx });
  }
  if (allow1 < amountWei) {
    console.log("Approving currency1...");
    const tx = await walletClient.writeContract({
      address: CONTRACTS.currency1, abi: ERC20_ABI, functionName: "approve",
      args: [CONTRACTS.hook, amountWei * 10n],
    });
    await publicClient.waitForTransactionReceipt({ hash: tx });
  }

  // Salt: bit 0 = autoRebalance
  const salt = autoRebalance ? "0x0000000000000000000000000000000000000000000000000000000000000001" : "0x0000000000000000000000000000000000000000000000000000000000000000";
  const deadline = BigInt(Math.floor(Date.now() / 1000) + 3600);

  console.log("Sending addLiquidity transaction...");
  const txHash = await walletClient.writeContract({
    address: CONTRACTS.hook,
    abi: HOOK_ABI,
    functionName: "addLiquidity",
    args: [{
      amount0Desired: amountWei,
      amount1Desired: amountWei,
      amount0Min: 0n,
      amount1Min: 0n,
      deadline,
      tickLower,
      tickUpper,
      userInputSalt: salt,
    }],
  });

  console.log(`Transaction sent: ${txHash}`);
  console.log("Waiting for confirmation...");
  const receipt = await publicClient.waitForTransactionReceipt({ hash: txHash });
  console.log(`Confirmed in block ${receipt.blockNumber}, status: ${receipt.status}`);
  console.log(`Gas used: ${receipt.gasUsed}`);
  console.log(`Etherscan: https://sepolia.etherscan.io/tx/${txHash}`);

  // Check new position count
  const posCount = await publicClient.readContract({ address: CONTRACTS.hook, abi: HOOK_ABI, functionName: "positionCounter" });
  console.log(`Total positions on hook: ${posCount}`);
}

main().catch(e => { console.error("Error:", e.message); process.exit(1); });
```

### scripts/config.mjs

```
// Shared config for GhostBot Sepolia scripts
import { createPublicClient, createWalletClient, http, formatEther, parseEther, keccak256, encodeAbiParameters } from "viem";
import { privateKeyToAccount } from "viem/accounts";
import { sepolia } from "viem/chains";

// Deployed contract addresses on Sepolia
export const CONTRACTS = {
  oracle: "0x300Fa0Af86201A410bEBD511Ca7FB81548a0f027",
  hook: "0xbD2802B7215530894d5696ab8450115f56b1fAC0",
  poolManager: "0xE03A1074c86CFeDd5C142C4F04F1a1536e203543",
  currency0: "0x07B55AfA83169093276898f789A27a4e2d511F36", // GBB (sorted lower)
  currency1: "0xB960eD7FC078037608615a0b62a1a0295493f26E", // GBA (sorted higher)
};

// Pool config
export const POOL_CONFIG = {
  fee: 0x800000, // DYNAMIC_FEE_FLAG
  tickSpacing: 60,
};

const RPC_URL = process.env.RPC_URL || "https://eth-sepolia.g.alchemy.com/v2/3TD4Qp-ol2qGp69d3LBv3lBWlHrvaynY";
const PRIVATE_KEY = process.env.DEPLOYER_PRIVATE_KEY || "0x47f30914312ed58125bfa35b836e5787e5829a7e7db7abd146625b4b15ca6d9e";

export const account = privateKeyToAccount(PRIVATE_KEY);

export const publicClient = createPublicClient({
  chain: sepolia,
  transport: http(RPC_URL),
});

export const walletClient = createWalletClient({
  account,
  chain: sepolia,
  transport: http(RPC_URL),
});

export { formatEther, parseEther };

// Compute pool ID from pool key
export function computePoolId() {
  return keccak256(
    encodeAbiParameters(
      [
        { type: "address" },
        { type: "address" },
        { type: "uint24" },
        { type: "int24" },
        { type: "address" },
      ],
      [CONTRACTS.currency0, CONTRACTS.currency1, POOL_CONFIG.fee, POOL_CONFIG.tickSpacing, CONTRACTS.hook]
    )
  );
}

// Minimal ERC20 ABI
export const ERC20_ABI = [
  { type: "function", name: "name", inputs: [], outputs: [{ type: "string" }], stateMutability: "view" },
  { type: "function", name: "symbol", inputs: [], outputs: [{ type: "string" }], stateMutability: "view" },
  { type: "function", name: "balanceOf", inputs: [{ name: "account", type: "address" }], outputs: [{ type: "uint256" }], stateMutability: "view" },
  { type: "function", name: "allowance", inputs: [{ name: "owner", type: "address" }, { name: "spender", type: "address" }], outputs: [{ type: "uint256" }], stateMutability: "view" },
  { type: "function", name: "approve", inputs: [{ name: "spender", type: "address" }, { name: "amount", type: "uint256" }], outputs: [{ type: "bool" }], stateMutability: "nonpayable" },
  { type: "function", name: "mint", inputs: [{ name: "to", type: "address" }, { name: "amount", type: "uint256" }], outputs: [], stateMutability: "nonpayable" },
];

// Oracle ABI
export const ORACLE_ABI = [
  { type: "function", name: "owner", inputs: [], outputs: [{ type: "address" }], stateMutability: "view" },
  { type: "function", name: "bot", inputs: [], outputs: [{ type: "address" }], stateMutability: "view" },
  { type: "function", name: "hook", inputs: [], outputs: [{ type: "address" }], stateMutability: "view" },
  { type: "function", name: "signalTTL", inputs: [], outputs: [{ type: "uint256" }], stateMutability: "view" },
  {
    type: "function", name: "getPositionsNeedingRebalance",
    inputs: [{ name: "poolId", type: "bytes32" }],
    outputs: [{
      name: "", type: "tuple[]",
      components: [
        { name: "positionId", type: "uint256" },
        { name: "newTickLower", type: "int24" },
        { name: "newTickUpper", type: "int24" },
        { name: "confidence", type: "uint8" },
        { name: "timestamp", type: "uint256" },
      ],
    }],
    stateMutability: "view",
  },
  {
    type: "function", name: "getDynamicFee",
    inputs: [{ name: "poolId", type: "bytes32" }],
    outputs: [{ name: "fee", type: "uint24" }, { name: "confidence", type: "uint8" }],
    stateMutability: "view",
  },
  {
    type: "function", name: "postRebalanceSignal",
    inputs: [
      { name: "poolId", type: "bytes32" },
      { name: "signal", type: "tuple", components: [
        { name: "positionId", type: "uint256" },
        { name: "newTickLower", type: "int24" },
        { name: "newTickUpper", type: "int24" },
        { name: "confidence", type: "uint8" },
        { name: "timestamp", type: "uint256" },
      ]},
    ],
    outputs: [],
    stateMutability: "nonpayable",
  },
  {
    type: "function", name: "postFeeRecommendation",
    inputs: [
      { name: "poolId", type: "bytes32" },
      { name: "rec", type: "tuple", components: [
        { name: "fee", type: "uint24" },
        { name: "confidence", type: "uint8" },
        { name: "timestamp", type: "uint256" },
      ]},
    ],
    outputs: [],
    stateMutability: "nonpayable",
  },
];

// Hook ABI
export const HOOK_ABI = [
  { type: "function", name: "owner", inputs: [], outputs: [{ type: "address" }], stateMutability: "view" },
  { type: "function", name: "paused", inputs: [], outputs: [{ type: "bool" }], stateMutability: "view" },
  { type: "function", name: "minConfidence", inputs: [], outputs: [{ type: "uint8" }], stateMutability: "view" },
  { type: "function", name: "rebalanceCooldown", inputs: [], outputs: [{ type: "uint256" }], stateMutability: "view" },
  { type: "function", name: "positionCounter", inputs: [], outputs: [{ type: "uint256" }], stateMutability: "view" },
  { type: "function", name: "orderCounter", inputs: [], outputs: [{ type: "uint256" }], stateMutability: "view" },
  { type: "function", name: "oracle", inputs: [], outputs: [{ type: "address" }], stateMutability: "view" },
  {
    type: "function", name: "poolKey", inputs: [],
    outputs: [{ name: "", type: "tuple", components: [
      { name: "currency0", type: "address" },
      { name: "currency1", type: "address" },
      { name: "fee", type: "uint24" },
      { name: "tickSpacing", type: "int24" },
      { name: "hooks", type: "address" },
    ]}],
    stateMutability: "view",
  },
  {
    type: "function", name: "getUserPositions",
    inputs: [{ name: "user", type: "address" }],
    outputs: [{ name: "", type: "uint256[]" }],
    stateMutability: "view",
  },
  {
    type: "function", name: "getPosition",
    inputs: [{ name: "positionId", type: "uint256" }],
    outputs: [{ name: "", type: "tuple", components: [
      { name: "owner", type: "address" },
      { name: "tickLower", type: "int24" },
      { name: "tickUpper", type: "int24" },
      { name: "liquidity", type: "uint128" },
      { name: "autoRebalance", type: "bool" },
      { name: "lastRebalanceTime", type: "uint256" },
      { name: "salt", type: "bytes32" },
    ]}],
    stateMutability: "view",
  },
  {
    type: "function", name: "getPoolStats",
    inputs: [{ name: "poolId", type: "bytes32" }],
    outputs: [{ name: "", type: "tuple", components: [
      { name: "cumulativeVolume", type: "uint256" },
      { name: "lastVolumeUpdate", type: "uint256" },
      { name: "volatility", type: "uint256" },
      { name: "currentFee", type: "uint24" },
      { name: "lastTick", type: "int24" },
    ]}],
    stateMutability: "view",
  },
  {
    type: "function", name: "addLiquidity",
    inputs: [{ name: "params", type: "tuple", components: [
      { name: "amount0Desired", type: "uint256" },
      { name: "amount1Desired", type: "uint256" },
      { name: "amount0Min", type: "uint256" },
      { name: "amount1Min", type: "uint256" },
      { name: "deadline", type: "uint256" },
      { name: "tickLower", type: "int24" },
      { name: "tickUpper", type: "int24" },
      { name: "userInputSalt", type: "bytes32" },
    ]}],
    outputs: [{ name: "delta", type: "int256" }],
    stateMutability: "payable",
  },
  {
    type: "function", name: "removeLiquidity",
    inputs: [{ name: "params", type: "tuple", components: [
      { name: "positionId", type: "uint256" },
      { name: "liquidity", type: "uint128" },
      { name: "amount0Min", type: "uint256" },
      { name: "amount1Min", type: "uint256" },
      { name: "deadline", type: "uint256" },
    ]}],
    outputs: [{ name: "delta", type: "int256" }],
    stateMutability: "nonpayable",
  },
  {
    type: "function", name: "getUserLimitOrders",
    inputs: [{ name: "user", type: "address" }],
    outputs: [{ name: "", type: "uint256[]" }],
    stateMutability: "view",
  },
  {
    type: "function", name: "getLimitOrder",
    inputs: [{ name: "orderId", type: "uint256" }],
    outputs: [{ name: "", type: "tuple", components: [
      { name: "owner", type: "address" },
      { name: "zeroForOne", type: "bool" },
      { name: "triggerTick", type: "int24" },
      { name: "amountIn", type: "uint128" },
      { name: "amountOutMin", type: "uint128" },
      { name: "orderType", type: "uint8" },
      { name: "linkedPositionId", type: "uint256" },
      { name: "executed", type: "bool" },
      { name: "cancelled", type: "bool" },
      { name: "claimCurrency", type: "address" },
      { name: "claimAmount", type: "uint256" },
    ]}],
    stateMutability: "view",
  },
];
```

### scripts/oracle-info.mjs

```
#!/usr/bin/env node
// Check oracle signals and fee recommendations
import { CONTRACTS, ORACLE_ABI, publicClient, computePoolId } from "./config.mjs";

async function main() {
  const poolId = computePoolId();
  console.log("=== Oracle Info ===");
  console.log(`Pool ID: ${poolId}\n`);

  // Dynamic fee
  const [fee, feeConf] = await publicClient.readContract({
    address: CONTRACTS.oracle, abi: ORACLE_ABI, functionName: "getDynamicFee", args: [poolId],
  });
  console.log("--- Fee Recommendation ---");
  if (fee > 0) {
    console.log(`Fee: ${fee} (${(fee / 10000).toFixed(2)}%)`);
    console.log(`Confidence: ${feeConf}/100`);
  } else {
    console.log("No active fee recommendation (expired or not set)");
  }

  // Rebalance signals
  console.log("\n--- Rebalance Signals ---");
  const signals = await publicClient.readContract({
    address: CONTRACTS.oracle, abi: ORACLE_ABI, functionName: "getPositionsNeedingRebalance", args: [poolId],
  });

  if (signals.length === 0) {
    console.log("No active rebalance signals (expired or not set)");
  } else {
    for (const sig of signals) {
      console.log(`Position #${sig.positionId}: ticks [${sig.newTickLower}, ${sig.newTickUpper}], confidence=${sig.confidence}, time=${new Date(Number(sig.timestamp) * 1000).toISOString()}`);
    }
  }

  // Signal TTL
  const ttl = await publicClient.readContract({ address: CONTRACTS.oracle, abi: ORACLE_ABI, functionName: "signalTTL" });
  console.log(`\nSignal TTL: ${ttl} seconds (${Number(ttl) / 60} minutes)`);
}

main().catch(e => { console.error("Error:", e.message); process.exit(1); });
```

### scripts/package.json

```json
{
  "name": "ghostbot-scripts",
  "type": "module",
  "private": true,
  "dependencies": {
    "viem": "^2.20.0"
  }
}
```

### scripts/pool-stats.mjs

```
#!/usr/bin/env node
// View pool statistics
import { CONTRACTS, HOOK_ABI, publicClient, computePoolId, formatEther } from "./config.mjs";

async function main() {
  const poolId = computePoolId();
  console.log("=== Pool Stats ===");
  console.log(`Pool ID: ${poolId}\n`);

  const stats = await publicClient.readContract({
    address: CONTRACTS.hook, abi: HOOK_ABI, functionName: "getPoolStats", args: [poolId],
  });

  const price = Math.pow(1.0001, stats.lastTick).toFixed(6);

  console.log(`Cumulative Volume: ${formatEther(stats.cumulativeVolume)}`);
  console.log(`Last Volume Update: ${stats.lastVolumeUpdate > 0n ? new Date(Number(stats.lastVolumeUpdate) * 1000).toISOString() : "never"}`);
  console.log(`Volatility: ${stats.volatility}`);
  console.log(`Current Fee: ${stats.currentFee} (${(stats.currentFee / 10000).toFixed(2)}%)`);
  console.log(`Last Tick: ${stats.lastTick} (price: ${price})`);

  // Position and order counts
  const [posCount, orderCount] = await Promise.all([
    publicClient.readContract({ address: CONTRACTS.hook, abi: HOOK_ABI, functionName: "positionCounter" }),
    publicClient.readContract({ address: CONTRACTS.hook, abi: HOOK_ABI, functionName: "orderCounter" }),
  ]);
  console.log(`\nTotal Positions: ${posCount}`);
  console.log(`Total Limit Orders: ${orderCount}`);
}

main().catch(e => { console.error("Error:", e.message); process.exit(1); });
```

### scripts/positions.mjs

```
#!/usr/bin/env node
// View user positions on the GhostBot hook
// Usage: node positions.mjs [address]
import { CONTRACTS, HOOK_ABI, publicClient, account } from "./config.mjs";

const userAddress = process.argv[2] || account.address;

async function main() {
  console.log(`=== Positions for ${userAddress} ===`);

  const positionIds = await publicClient.readContract({
    address: CONTRACTS.hook, abi: HOOK_ABI, functionName: "getUserPositions", args: [userAddress],
  });

  if (positionIds.length === 0) {
    console.log("No positions found.");
    return;
  }

  console.log(`Found ${positionIds.length} position(s)\n`);

  for (const id of positionIds) {
    const pos = await publicClient.readContract({
      address: CONTRACTS.hook, abi: HOOK_ABI, functionName: "getPosition", args: [id],
    });
    const price = (tick) => Math.pow(1.0001, tick).toFixed(6);
    console.log(`Position #${id}`);
    console.log(`  Owner: ${pos.owner}`);
    console.log(`  Tick Range: [${pos.tickLower}, ${pos.tickUpper}]`);
    console.log(`  Price Range: [${price(pos.tickLower)}, ${price(pos.tickUpper)}]`);
    console.log(`  Liquidity: ${pos.liquidity}`);
    console.log(`  Auto-Rebalance: ${pos.autoRebalance}`);
    console.log(`  Last Rebalance: ${pos.lastRebalanceTime > 0n ? new Date(Number(pos.lastRebalanceTime) * 1000).toISOString() : "never"}`);
    console.log("");
  }
}

main().catch(e => { console.error("Error:", e.message); process.exit(1); });
```

### scripts/post-signal.mjs

```
#!/usr/bin/env node
// Post oracle signals (rebalance or fee recommendation)
// Usage: node post-signal.mjs rebalance <positionId> <tickLower> <tickUpper> <confidence>
//        node post-signal.mjs fee <feeAmount> <confidence>
import { CONTRACTS, ORACLE_ABI, publicClient, walletClient, computePoolId } from "./config.mjs";

const action = process.argv[2];
const poolId = computePoolId();

async function main() {
  if (action === "rebalance") {
    const posId = BigInt(process.argv[3] || "1");
    const tickLower = parseInt(process.argv[4] || "-600");
    const tickUpper = parseInt(process.argv[5] || "600");
    const confidence = parseInt(process.argv[6] || "85");
    const timestamp = BigInt(Math.floor(Date.now() / 1000));

    console.log(`Posting rebalance signal: pos=${posId}, ticks=[${tickLower},${tickUpper}], conf=${confidence}`);
    const txHash = await walletClient.writeContract({
      address: CONTRACTS.oracle, abi: ORACLE_ABI, functionName: "postRebalanceSignal",
      args: [poolId, { positionId: posId, newTickLower: tickLower, newTickUpper: tickUpper, confidence, timestamp }],
    });
    const receipt = await publicClient.waitForTransactionReceipt({ hash: txHash });
    console.log(`TX: ${txHash} (block ${receipt.blockNumber}, status: ${receipt.status})`);
    console.log(`Etherscan: https://sepolia.etherscan.io/tx/${txHash}`);
  } else if (action === "fee") {
    const fee = parseInt(process.argv[3] || "3000");
    const confidence = parseInt(process.argv[4] || "85");
    const timestamp = BigInt(Math.floor(Date.now() / 1000));

    console.log(`Posting fee recommendation: fee=${fee} (${(fee/10000).toFixed(2)}%), conf=${confidence}`);
    const txHash = await walletClient.writeContract({
      address: CONTRACTS.oracle, abi: ORACLE_ABI, functionName: "postFeeRecommendation",
      args: [poolId, { fee, confidence, timestamp }],
    });
    const receipt = await publicClient.waitForTransactionReceipt({ hash: txHash });
    console.log(`TX: ${txHash} (block ${receipt.blockNumber}, status: ${receipt.status})`);
    console.log(`Etherscan: https://sepolia.etherscan.io/tx/${txHash}`);
  } else {
    console.log("Usage:");
    console.log("  node post-signal.mjs rebalance <positionId> <tickLower> <tickUpper> <confidence>");
    console.log("  node post-signal.mjs fee <feeAmount> <confidence>");
  }
}

main().catch(e => { console.error("Error:", e.message); process.exit(1); });
```

### scripts/status.mjs

```
#!/usr/bin/env node
// Show deployed contract status, wallet balance, and token balances
import { CONTRACTS, HOOK_ABI, ORACLE_ABI, ERC20_ABI, publicClient, account, formatEther, computePoolId } from "./config.mjs";

async function main() {
  const [ethBalance, hookOwner, hookPaused, oracleBot, oracleHook, posCount, orderCount, minConf, poolKey] = await Promise.all([
    publicClient.getBalance({ address: account.address }),
    publicClient.readContract({ address: CONTRACTS.hook, abi: HOOK_ABI, functionName: "owner" }),
    publicClient.readContract({ address: CONTRACTS.hook, abi: HOOK_ABI, functionName: "paused" }),
    publicClient.readContract({ address: CONTRACTS.oracle, abi: ORACLE_ABI, functionName: "bot" }),
    publicClient.readContract({ address: CONTRACTS.oracle, abi: ORACLE_ABI, functionName: "hook" }),
    publicClient.readContract({ address: CONTRACTS.hook, abi: HOOK_ABI, functionName: "positionCounter" }),
    publicClient.readContract({ address: CONTRACTS.hook, abi: HOOK_ABI, functionName: "orderCounter" }),
    publicClient.readContract({ address: CONTRACTS.hook, abi: HOOK_ABI, functionName: "minConfidence" }),
    publicClient.readContract({ address: CONTRACTS.hook, abi: HOOK_ABI, functionName: "poolKey" }),
  ]);

  const [bal0, bal1, sym0, sym1] = await Promise.all([
    publicClient.readContract({ address: CONTRACTS.currency0, abi: ERC20_ABI, functionName: "balanceOf", args: [account.address] }),
    publicClient.readContract({ address: CONTRACTS.currency1, abi: ERC20_ABI, functionName: "balanceOf", args: [account.address] }),
    publicClient.readContract({ address: CONTRACTS.currency0, abi: ERC20_ABI, functionName: "symbol" }),
    publicClient.readContract({ address: CONTRACTS.currency1, abi: ERC20_ABI, functionName: "symbol" }),
  ]);

  const poolId = computePoolId();

  console.log("=== GhostBot Status (Sepolia) ===");
  console.log(`Wallet: ${account.address}`);
  console.log(`ETH Balance: ${formatEther(ethBalance)} ETH`);
  console.log(`${sym0} Balance: ${formatEther(bal0)}`);
  console.log(`${sym1} Balance: ${formatEther(bal1)}`);
  console.log("");
  console.log("--- Contracts ---");
  console.log(`Hook: ${CONTRACTS.hook}`);
  console.log(`Oracle: ${CONTRACTS.oracle}`);
  console.log(`PoolManager: ${CONTRACTS.poolManager}`);
  console.log("");
  console.log("--- Hook State ---");
  console.log(`Owner: ${hookOwner}`);
  console.log(`Paused: ${hookPaused}`);
  console.log(`Min Confidence: ${minConf}`);
  console.log(`Positions: ${posCount}`);
  console.log(`Limit Orders: ${orderCount}`);
  console.log("");
  console.log("--- Pool ---");
  console.log(`Pool ID: ${poolId}`);
  console.log(`Currency0: ${poolKey.currency0} (${sym0})`);
  console.log(`Currency1: ${poolKey.currency1} (${sym1})`);
  console.log(`Fee: DYNAMIC`);
  console.log(`Tick Spacing: ${poolKey.tickSpacing}`);
  console.log("");
  console.log("--- Oracle Link ---");
  console.log(`Oracle -> Hook: ${oracleHook}`);
  console.log(`Oracle -> Bot: ${oracleBot}`);
}

main().catch(e => { console.error("Error:", e.message); process.exit(1); });
```

