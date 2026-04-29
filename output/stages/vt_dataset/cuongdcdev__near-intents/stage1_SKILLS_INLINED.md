---
name: near-intents
description: Universal cross-chain swap & bridge skill for OpenClaw using the NEAR Intents 1Click SDK. Supports 14+ blockchains including NEAR, Base, Ethereum, Solana, and Bitcoin.
---

# NEAR Intents Skill — 1Click SDK

## 📋 TL;DR

**What it does**: Universal cross-chain swap & bridge tool powered by the [1Click API](https://docs.near-intents.org/near-intents/integration/distribution-channels/1click-api) and the [`@defuse-protocol/one-click-sdk-typescript`](https://github.com/defuse-protocol/one-click-sdk-typescript) SDK.

**Supported chains**: NEAR, Base, Ethereum, Arbitrum, Solana, BSC, Gnosis, Starknet, Bitcoin, Dogecoin, Zcash, Litecoin.

**How it works**:
1. Get a quote from the 1Click API → receive a deposit address
2. Send tokens to the deposit address on the origin chain
3. 1Click handles the swap/bridge automatically
4. Tokens arrive at the recipient address on the destination chain

**Key facts**:
- Minimum ~$0.10 USD per swap
- NEAR account only required when the *origin* asset is on NEAR
- No NEAR account needed for cross-chain swaps from other chains (e.g., Arb USDC → Sol USDC)
- JWT authentication optional but avoids 0.2% fee → register at [partners.near-intents.org](https://partners.near-intents.org/)

---

## Core Concept

All swaps go through the **1Click API** (`https://1click.chaindefuser.com`):

```
User Wallet ──► [Deposit to 1Click address] ──► Market Makers ──► Recipient on Destination Chain
```

There is **no need to interact with `intents.near` directly** — the 1Click API abstracts everything.

---

## `executeIntent()` API

The single entry point exported by `index.ts`:

```typescript
import { executeIntent } from './index';

const result = await executeIntent({
  assetIn: 'NEAR',           // Origin token (see Asset Naming below)
  assetOut: 'base:USDC',     // Destination token
  amount: '1.0',             // Human-readable amount
  recipient: '0x...',        // Destination address (optional if same-chain NEAR)
  mode: 'auto',              // 'auto' (default) or 'manual'
  swapType: 'EXACT_INPUT',   // 'EXACT_INPUT' (default) or 'EXACT_OUTPUT'
});
```

### Parameters

| Parameter   | Type   | Required | Description |
|-------------|--------|----------|-------------|
| `assetIn`   | string | ✅ | Origin asset symbol (e.g., `'NEAR'`, `'base:USDC'`, `'arb:ARB'`) |
| `assetOut`  | string | ✅ | Destination asset symbol |
| `amount`    | string | ✅ | Human-readable amount (e.g., `'1.0'`, `'0.5'`) |
| `recipient` | string | ❌ | Destination address. Required for cross-chain. Defaults to NEAR account |
| `refundAddress` | string | ⚠️ | **REQUIRED for non-NEAR origins**. Address on origin chain for refunds if swap fails. **CRITICAL for fund safety!** |
| `mode`      | string | ❌ | `'auto'` sends deposit automatically from NEAR account. `'manual'` returns quote + deposit address for user to send manually |
| `swapType`  | string | ❌ | `'EXACT_INPUT'` (amount = input), `'EXACT_OUTPUT'` (amount = desired output) |

### ⚠️ CRITICAL: Refund Address Safety

**When `assetIn` is on a non-NEAR chain** (e.g., `'base:USDC'`, `'arb:ARB'`, `'btc:BTC'`):

1. **`refundAddress` is REQUIRED** — the function will throw an error if missing
2. **ALWAYS ask the user** for their wallet address on the origin chain
3. **NEVER assume or guess** — using the wrong address = permanent fund loss
4. **Explain to the user**: "If the swap fails, your tokens will be refunded to this address"

**Example**:
```typescript
// ❌ WRONG - Missing refundAddress for non-NEAR origin
await executeIntent({
  assetIn: 'base:USDC',  // Base origin
  assetOut: 'NEAR',
  amount: '0.5',
  recipient: 'user.near',
  mode: 'manual'
});
// → Error: Cross-chain swap from base:USDC requires refundAddress parameter

// ✅ CORRECT - User's Base wallet address provided
await executeIntent({
  assetIn: 'base:USDC',
  assetOut: 'NEAR',
  amount: '0.5',
  recipient: 'user.near',
  refundAddress: '0x123...',  // User's Base address
  mode: 'manual'
});
```

**Why this matters**:
- Swaps can fail due to market conditions, liquidity issues, or timing
- Failed swaps trigger automatic refunds to `refundAddress` on the **origin chain**
- If `refundAddress` is wrong or belongs to someone else, **funds are permanently lost**

### Returns

- **Auto mode**: `"Swap Successful! 1.0 NEAR → 0.97 USDC\nTransaction: https://nearblocks.io/txns/...\nExplorer: https://explorer.near-intents.org/transactions/..."`
- **Manual mode**: Formatted instructions with deposit address, amounts, tracking URL, and deadline

---

## Asset Naming

Use `chain:SYMBOL` format. Omit chain prefix for NEAR-native tokens.

| Chain     | Prefix     | Examples                          |
|-----------|------------|-----------------------------------|
| NEAR      | *(none)*   | `NEAR`, `USDC`, `USDT`, `wNEAR`  |
| Base      | `base:`    | `base:USDC`                       |
| Ethereum  | `eth:`     | `eth:ETH`, `eth:USDC`             |
| Arbitrum  | `arb:`     | `arb:USDC`, `arb:ARB`             |
| Solana    | `sol:`     | `sol:SOL`, `sol:USDC`             |
| BSC       | `bsc:`     | `bsc:USDC`                        |
| Bitcoin   | `btc:`     | `btc:BTC` *(native only)*         |
| Dogecoin  | `doge:`    | `doge:DOGE` *(native only)*       |
| Zcash     | `zec:`     | `zec:ZEC` *(native only)*         |
| Litecoin  | `ltc:`     | `ltc:LTC` *(native only)*         |

- **Case-insensitive**: `near`, `NEAR`, `Near` all work
- **UTXO chains** (BTC, DOGE, ZEC, LTC): **native tokens only** — no wrapped/ERC-20 equivalents

---

## Modes

### Auto Mode (default)
Automatically sends the deposit from the configured NEAR account.

**Use when**: Origin asset is on NEAR and agent has NEAR credentials in `.env`.

```typescript
await executeIntent({
  assetIn: 'NEAR',
  assetOut: 'base:USDC',
  amount: '1.0',
  recipient: '0xYourBaseAddress',
});
```

### Manual Mode
Returns a quote with deposit address — the user (or agent) sends tokens separately.

**Use when**: Origin is on a non-NEAR chain, or you want to show the user a quote first.

```typescript
const quote = await executeIntent({
  assetIn: 'arb:USDC',
  assetOut: 'sol:USDC',
  amount: '5.0',
  recipient: 'YourSolanaAddress',
  mode: 'manual',
});
// Returns deposit address + instructions
```

### EXACT_OUTPUT
Specify the desired output amount; the 1Click API tells you how much to send.

```typescript
const quote = await executeIntent({
  assetIn: 'USDT',
  assetOut: 'base:USDC',
  amount: '10.0',          // Want exactly 10 USDC out
  recipient: '0x...',
  mode: 'manual',
  swapType: 'EXACT_OUTPUT',
});
```

---

## Examples

### 1. Swap NEAR → USDC on Base (Auto)
```typescript
await executeIntent({
  assetIn: 'NEAR',
  assetOut: 'base:USDC',
  amount: '1.0',
  recipient: '0xYourBaseAddress',
});
```

### 2. Bridge USDC from Arbitrum → Solana (Manual)
```typescript
const quote = await executeIntent({
  assetIn: 'arb:USDC',
  assetOut: 'sol:USDC',
  amount: '5.0',
  recipient: 'YourSolanaAddress',
  refundAddress: '0xYourArbitrumAddress',  // REQUIRED for refunds
  mode: 'manual',
});
// User sends 5 USDC to the deposit address on Arbitrum
```

### 3. Swap NEAR → USDC (same chain)
```typescript
await executeIntent({
  assetIn: 'NEAR',
  assetOut: 'USDC',
  amount: '2.0',
});
```

### 4. Get a quote: How much NEAR for 10 USDC on Arbitrum?
```typescript
const quote = await executeIntent({
  assetIn: 'NEAR',
  assetOut: 'arb:USDC',
  amount: '10.0',
  recipient: '0xYourArbAddress',
  mode: 'manual',
  swapType: 'EXACT_OUTPUT',
});
```

### 5. Send BTC to NEAR address
```typescript
const quote = await executeIntent({
  assetIn: 'btc:BTC',
  assetOut: 'NEAR',
  amount: '0.01',
  recipient: 'yourname.near',
  refundAddress: 'bc1q...',  // REQUIRED - Your Bitcoin address
  mode: 'manual',
});
// User sends 0.01 BTC to the deposit address on Bitcoin
```

---

## Configuration

### `.env` file (only needed for auto mode with NEAR origin):
```env
NEAR_ACCOUNT_ID=your-account.near
NEAR_PRIVATE_KEY=ed25519:your_private_key_here
NEAR_RPC_URL=https://rpc.mainnet.fastnear.com
NEAR_NETWORK_ID=mainnet
ONE_CLICK_JWT=optional_jwt_token
```

- `ONE_CLICK_JWT`: Register at [partners.near-intents.org](https://partners.near-intents.org/) to avoid the 0.2% fee.
- Skip `.env` entirely if only using manual mode for non-NEAR-origin swaps.

⚠️ **Never commit `.env` to version control!**

---

## Under the Hood — 1Click SDK Flow

```
executeIntent()
  │
  ├─ 1. resolveToken(assetIn)  →  { symbol, decimals, assetId }
  ├─ 2. resolveToken(assetOut) →  { symbol, decimals, assetId }
  ├─ 3. toSmallestUnit(amount, decimals)
  │
  ├─ 4. OneClickService.getQuote({
  │       originAsset, destinationAsset, amount,
  │       refundTo, recipient, deadline, ...
  │    })
  │    → Returns { depositAddress, amountIn, amountOut }
  │
  ├─ [manual mode] → return quote instructions
  │
  ├─ 5. account.transfer() → send deposit to depositAddress
  ├─ 6. OneClickService.submitDepositTx() → (optional, speeds up)
  └─ 7. OneClickService.getExecutionStatus() → poll until SUCCESS
```

### Swap Statuses
| Status              | Meaning |
|---------------------|---------|
| `PENDING_DEPOSIT`   | Waiting for deposit |
| `PROCESSING`        | Deposit detected, market makers executing |
| `SUCCESS`           | Tokens delivered to recipient |
| `INCOMPLETE_DEPOSIT`| Deposit below required amount |
| `REFUNDED`          | Swap failed, tokens returned to refund address |
| `FAILED`            | Swap failed due to error |

---

## Token Map (built-in)

The code includes a static `TOKEN_MAP` for common tokens:

| Key          | Asset ID (NEP-141)                                              | Decimals |
|--------------|-----------------------------------------------------------------|----------|
| `NEAR`       | `nep141:wrap.near`                                              | 24       |
| `USDC`       | `nep141:17208628f84f5d6ad33f0da3bbbeb27ffcb398eac501a31bd6ad2011e36133a1` | 6 |
| `USDT`       | `nep141:usdt.tether-token.near`                                 | 6        |
| `base:USDC`  | `nep141:base-0x833589fcd6edb6e08f4c7c32d4f71b54bda02913.omft.near` | 6     |
| `arb:USDC`   | `nep141:arb-0xaf88d065e77c8cc2239327c5edb3a432268e5831.omft.near` | 6     |
| `arb:ARB`    | `nep141:arb-0x912ce59144191c1204e64559fe8253a0e49e6548.omft.near` | 18    |
| `eth:ETH`    | `nep141:eth.omft.near`                                          | 18       |
| `eth:USDC`   | `nep141:eth-0xa0b86991c6218b36c1d19d4a2e9eb0ce3606eb48.omft.near` | 6     |
| `sol:SOL`    | `nep141:sol.omft.near`                                          | 9        |
| `sol:USDC`   | `nep141:sol-5ce3bf3a31af18be40ba30f721101b4341690186.omft.near` | 6        |

To add more tokens: use `OneClickService.getTokens()` or check `TOKENS.md`.

---

## Decimals Quick Reference

| Token | Decimals | `"1.0"` → smallest unit |
|-------|----------|------------------------|
| NEAR  | 24       | `1000000000000000000000000` |
| USDC  | 6        | `1000000`              |
| USDT  | 6        | `1000000`              |
| ETH   | 18       | `1000000000000000000`  |
| SOL   | 9        | `1000000000`           |
| BTC   | 8        | `100000000`            |

Decimal conversion is handled automatically by `index.ts` using `decimal.js`.

---

## Tracking & Explorer

- **NEAR transactions**: `https://nearblocks.io/txns/<txHash>`
- **1Click swap status**: `https://explorer.near-intents.org/transactions/<depositAddress>`

---

## Troubleshooting

| Error | Solution |
|-------|----------|
| `Token not found: X` | Check symbol and chain prefix. See `TOKEN_MAP` or `TOKENS.md` |
| `No deposit address in quote response` | Solver couldn't match the pair/amount. Try a different amount or pair |
| `NEAR_ACCOUNT_ID and NEAR_PRIVATE_KEY must be set` | Configure `.env` or use `mode: 'manual'` |
| `Swap failed with status: REFUNDED` | Tokens returned to refund address. Retry with different amount |
| `Status polling timed out` | Check explorer URL manually. Swap may still complete |
| 401 Authentication error | JWT is invalid or expired. Register at partners.near-intents.org |

---

## Dependencies

```json
{
  "@defuse-protocol/one-click-sdk-typescript": "0.1.1",
  "@near-js/accounts": "^2.2.4",
  "@near-js/crypto": "^2.2.4",
  "@near-js/providers": "^2.2.4",
  "@near-js/signers": "^2.2.4",
  "@near-js/tokens": "^2.2.4",
  "decimal.js": "^10.4.3",
  "dotenv": "^16.3.1"
}
```

---

## Files Overview

| File | Purpose |
|------|---------|
| `index.ts` | Main entry — exports `executeIntent()` |
| `lib-1click/` | Step-by-step 1Click SDK examples (get tokens, get quote, send deposit, etc.) |
| `SKILL.md` | This file — **primary AI agent reference** |
| `AI-AGENT-GUIDE.md` | Detailed agent workflow guide |
| `TOKENS.md` | Full token reference with decimals and asset IDs |
| `manifest.json` | Skill manifest for OpenClaw |
| `README.md` | Project documentation |
| `USAGE_GUIDE.md` | Usage patterns and troubleshooting |

---

## Version

**v2.0.0** — Powered by [1Click SDK](https://github.com/defuse-protocol/one-click-sdk-typescript) and [NEAR Intents](https://docs.near-intents.org)

## License

MIT

## [Additional Markdown]

### AI-AGENT-GUIDE.md

# NEAR Intents Skill — AI Agent Workflow Guide

This guide explains how an AI agent should use the `executeIntent()` function effectively.

## Quick Reference

```typescript
import { executeIntent } from './index';

// Auto mode — sends from configured NEAR account
const result = await executeIntent({
  assetIn: 'NEAR',
  assetOut: 'base:USDC',
  amount: '1.0',
  recipient: '0x...',
});

// Manual mode — returns quote + deposit address
const quote = await executeIntent({
  assetIn: 'arb:USDC',
  assetOut: 'sol:USDC',
  amount: '5.0',
  recipient: 'SolanaAddr...',
  mode: 'manual',
});
```

---

## Decision Tree for Agents

```
User request → Parse assetIn, assetOut, amount, recipient
                    │
          Is origin token on NEAR?
                /           \
              YES             NO
               │               │
     Has NEAR credentials?    Use mode: 'manual'
           /       \            │
         YES       NO          Return deposit address
          │         │          + instructions to user
  mode: 'auto'   mode: 'manual'
  (auto-send)    (return quote)
```

### When to Use Auto Mode
- Agent has `NEAR_ACCOUNT_ID` and `NEAR_PRIVATE_KEY` configured
- Origin asset is on NEAR (e.g., `'NEAR'`, `'USDC'`, `'USDT'`)
- Agent should execute the swap end-to-end without user intervention

### When to Use Manual Mode
- Origin asset is on a non-NEAR chain (e.g., `'base:USDC'`, `'arb:ARB'`)
- User needs to send from their own wallet
- Agent wants to show the quote before committing
- No NEAR credentials available

### ⚠️ CRITICAL: Refund Address for Cross-Chain Swaps

**When origin is NOT NEAR** (e.g., Base, Arbitrum, Ethereum, Solana):
1. **ALWAYS ask the user for their refund address** on the origin chain
2. **NEVER assume or guess** the refund address
3. **Explain why**: "If the swap fails, your funds will be returned to this address"

**Why this matters**:
- If the swap fails, tokens are refunded to `refundAddress` on the **origin chain**
- Using the wrong address = **permanent fund loss**
- The refund address must be controlled by the user

**Example conversation**:
```
User: "Swap 0.5 USDC from Base to ETH on NEAR"
Agent: "Got it! Before I generate the quote, I need your Base wallet address 
        for refunds (in case the swap fails). What Base address will you be 
        sending the USDC from?"
User: "0xabc..."
Agent: [proceeds with refundAddress: '0xabc...']
```

---

## Common Agent Workflows

### Workflow 1: "Swap 1 NEAR to USDC on Base"

```typescript
const result = await executeIntent({
  assetIn: 'NEAR',
  assetOut: 'base:USDC',
  amount: '1.0',
  recipient: '0xUserBaseAddress',
  // mode: 'auto' (default)
});
// → "Swap Successful! 1.0 NEAR → 0.97 USDC"
```

### Workflow 2: "Bridge 5 USDC from Arbitrum to Solana"

**Step 1: Ask for refund address**
```
Agent: "I'll help you bridge USDC from Arbitrum to Solana. 
        What's your Arbitrum wallet address? (This is where 
        refunds will go if the swap fails)"
User: "0x123..."
```

**Step 2: Generate quote**
```typescript
const quote = await executeIntent({
  assetIn: 'arb:USDC',
  assetOut: 'sol:USDC',
  amount: '5.0',
  recipient: 'UserSolanaAddress',
  refundAddress: '0x123...',  // User's Arbitrum address
  mode: 'manual',
});
// → Returns deposit address on Arbitrum for user to send USDC
```

### Workflow 3: "I want exactly 10 USDC on Base, how much NEAR?"

```typescript
const quote = await executeIntent({
  assetIn: 'NEAR',
  assetOut: 'base:USDC',
  amount: '10.0',
  recipient: '0x...',
  mode: 'manual',
  swapType: 'EXACT_OUTPUT',
});
// → Returns: "You need to send: X.XX NEAR"
```

### Workflow 4: Same-chain swap on NEAR

```typescript
const result = await executeIntent({
  assetIn: 'NEAR',
  assetOut: 'USDC',
  amount: '2.0',
  // No need for recipient — stays on NEAR
});
```

### Workflow 5: "Send BTC to my NEAR account"

**Step 1: Ask for refund address**
```
Agent: "I'll generate a Bitcoin deposit address. What's your 
        Bitcoin wallet address? (For refunds if the swap fails)"
User: "bc1q..."
```

**Step 2: Generate quote**
```typescript
const quote = await executeIntent({
  assetIn: 'btc:BTC',
  assetOut: 'NEAR',
  amount: '0.01',
  recipient: 'user.near',
  refundAddress: 'bc1q...',  // User's Bitcoin address
  mode: 'manual',
});
// → Returns a Bitcoin deposit address for user to send BTC
```

---

## Response Parsing

### Auto Mode Response
```
Swap Successful! 0.1 NEAR → 0.105328 USDC
Transaction: https://nearblocks.io/txns/46rkUnrk...
Explorer: https://explorer.near-intents.org/transactions/2dc254...
```

**Extract from response**:
- Transaction hash: regex `nearblocks.io/txns/(\S+)`
- Explorer URL: regex `explorer.near-intents.org/transactions/(\S+)`

### Manual Mode Response
```
🎯 Manual Mode: Quote Generated

You need to send: 0.519188 USDT
You will receive: 0.5 USDC

📋 Instructions:
1. Send 0.519188 USDT to:
   de6eba71e700601d2c46ac9722e6b249e5efed59a423edf7fadfe37909eadeef

2. Track your swap:
   https://explorer.near-intents.org/transactions/de6eba...

3. Your USDC will arrive at:
   0x30FE694284a082a5D1adfF6D25C0B9B6bF61F77D

⏰ Deadline: 2026-02-16T02:43:56.552Z
```

**Extract from response**:
- Deposit address: the long hex string after "Send ... to:"
- Amount to send: regex `You need to send: ([\d.]+) (\w+)`
- Tracking URL: regex `explorer.near-intents.org/transactions/(\S+)`
- Deadline: regex `Deadline: (.+)`

---

## Swap Statuses

When polling in auto mode, the SDK goes through these statuses:

| Status | Meaning | Agent Action |
|--------|---------|-------------|
| `PENDING_DEPOSIT` | Waiting for deposit | Wait |
| `PROCESSING` | Market makers executing | Wait |
| `SUCCESS` | Complete | Report success |
| `INCOMPLETE_DEPOSIT` | Deposit too small | Report error |
| `REFUNDED` | Tokens returned | Report failure, suggest retry |
| `FAILED` | Error occurred | Report failure |

---

## Error Handling for Agents

```typescript
try {
  const result = await executeIntent({ ... });
  // Success — return result to user
} catch (error) {
  const msg = error.message;

  if (msg.includes('Token not found')) {
    // Invalid token symbol — check TOKENS.md
    // Suggest correct symbol to user
  }

  if (msg.includes('No deposit address')) {
    // Solver couldn't match — likely low liquidity or bad pair
    // Suggest larger amount or different pair
  }

  if (msg.includes('NEAR_ACCOUNT_ID')) {
    // Missing credentials — switch to manual mode
    // Or ask user to configure .env
  }

  if (msg.includes('REFUNDED')) {
    // Swap failed but tokens safe — returned to refund address
    // User can retry
  }

  if (msg.includes('timed out')) {
    // Polling timed out — swap may still complete
    // Direct user to explorer URL
  }
}
```

---

## Supported Asset Symbols

Use `chain:SYMBOL` format. Common examples:

**NEAR chain** (no prefix): `NEAR`, `wNEAR`, `USDC`, `USDT`
**Base**: `base:USDC`
**Arbitrum**: `arb:USDC`, `arb:ARB`
**Ethereum**: `eth:ETH`, `eth:USDC`
**Solana**: `sol:SOL`, `sol:USDC`
**Bitcoin**: `btc:BTC` *(native only)*
**Dogecoin**: `doge:DOGE` *(native only)*

Full list: see `TOKENS.md` or call `OneClickService.getTokens()`.

---

## Configuration

Required `.env` variables for auto mode:
```env
NEAR_ACCOUNT_ID=your-account.near
NEAR_PRIVATE_KEY=ed25519:...
NEAR_RPC_URL=https://rpc.mainnet.fastnear.com
NEAR_NETWORK_ID=mainnet
ONE_CLICK_JWT=optional_jwt_token
```

- `ONE_CLICK_JWT` is optional but avoids 0.2% fee
- Register at [partners.near-intents.org](https://partners.near-intents.org/)

---

## Tips for AI Agents

1. **🚨 ALWAYS ask for refundAddress** when origin is not NEAR — never assume or guess
2. **Default to manual mode** unless you control the NEAR account and origin is NEAR
3. **Use EXACT_OUTPUT** when user specifies desired output amount
4. **Always provide the recipient address** for cross-chain swaps
5. **Quotes expire in ~10 minutes** — act promptly after getting a quote
6. **Monitor swap status** via explorer URL: `https://explorer.near-intents.org/transactions/<depositAddress>`
7. **UTXO chains** (BTC, DOGE, ZEC, LTC) only support native tokens — no wrapped/ERC-20
8. **Parse amounts carefully** — all inputs should be human-readable (e.g., `'1.0'` not `'1000000'`)

---

## Testing

```bash
# Run unit tests
npm test

# Run a live 1Click swap test (uses real NEAR)
npm run swap:test

# Test manual mode
npx ts-node test-manual-mode.ts
```

---

## References

- **1Click SDK**: [github.com/defuse-protocol/one-click-sdk-typescript](https://github.com/defuse-protocol/one-click-sdk-typescript)
- **1Click API Docs**: [docs.near-intents.org](https://docs.near-intents.org/near-intents/integration/distribution-channels/1click-api)
- **SDK Examples**: `lib-1click/` directory in this skill
- **NEAR Intents Explorer**: [explorer.near-intents.org](https://explorer.near-intents.org)

---

**Version**: 2.0.0
**Status**: ✅ Production Ready

### CHANGELOG.md

# Changelog

All notable changes to the NEAR Intents Skill will be documented in this file.

## [2.0.0] - 2026-02-15

### Added
- 🛡️ Mandatory `refundAddress` parameter for cross-chain swaps
- ⚠️ Validation and error messages for refund address safety
- 📚 Comprehensive safety documentation in all guides
- ✅ ETH token support for NEAR, Base, and Arbitrum
- 🎯 Production-ready status

### Changed
- 📖 Complete documentation overhaul
- 🔧 Enhanced error messages with context
- 🌐 Updated token map with ETH entries

### Security
- **CRITICAL**: Prevents fund loss from missing refund addresses
- Automatic origin chain detection
- Educational error messages for users

## [1.0.0] - 2026-02-14

### Added
- Initial release with 1Click SDK integration
- Support for 14+ blockchains
- Auto and manual swap modes
- Basic documentation

---

For detailed release notes, see RELEASE_NOTES.md

### INSTALL.md

# NEAR Intents Skill — Installation Guide

Quick setup guide for the NEAR Intents cross-chain swap skill.

---

## Prerequisites

- **Node.js**: v18.0.0 or higher
- **npm**: v9.0.0 or higher
- **OpenClaw**: Installed and running

Check versions:
```bash
node --version  # Should be >= v18
npm --version   # Should be >= v9
```

---

## Installation

### Option 1: Direct Installation (Recommended)

```bash
# Navigate to OpenClaw skills directory
cd /root/.openclaw/skills/

# Extract the skill
tar -xzf near-intents-v2.0.0.tar.gz

# Enter directory
cd near-intents

# Install dependencies
npm install
```

### Option 2: Symlink (For Development)

```bash
# If skill is in a workspace directory
cd /root/.openclaw/skills/
ln -s /path/to/near-intents near-intents
cd near-intents
npm install
```

---

## Configuration

### For Manual Mode Only (No Configuration Needed!)

If you only want to generate quotes and have users send tokens manually:
- **No configuration needed**
- Skip the `.env` file entirely
- Just use `mode: 'manual'` in your calls

### For Auto Mode (Optional)

To enable automatic sending from a NEAR account:

1. **Copy the example config**:
```bash
cp .env.example .env
```

2. **Edit `.env`** with your NEAR account details:
```env
NEAR_ACCOUNT_ID=your-account.near
NEAR_PRIVATE_KEY=ed25519:your_private_key_here
NEAR_RPC_URL=https://rpc.mainnet.fastnear.com
NEAR_NETWORK_ID=mainnet
ONE_CLICK_JWT=optional_jwt_token
```

3. **Get your NEAR private key**:
```bash
# If using NEAR CLI
cat ~/.near-credentials/mainnet/your-account.near.json
```

4. **(Optional) Register for JWT**:
- Visit: https://partners.near-intents.org
- Register to get a JWT token
- Avoids 0.2% platform fee
- Add to `.env` as `ONE_CLICK_JWT`

---

## Verification

Test that everything works:

```bash
# Check token list (requires internet)
npx ts-node lib-1click/1-get-tokens.ts

# Test manual mode quote (no NEAR account needed)
npx ts-node lib-1click/2-get-quote.ts
```

If using auto mode (NEAR account configured):
```bash
# Run a test swap (WARNING: Uses real NEAR!)
npm run swap:test
```

---

## Usage in OpenClaw

### Import in Your Agent Code

```typescript
import { executeIntent } from './skills/near-intents/index';

// Use the function
const result = await executeIntent({
  assetIn: 'NEAR',
  assetOut: 'base:USDC',
  amount: '1.0',
  recipient: '0x...',
});
```

### Via Skill System

The skill is automatically available to OpenClaw agents when installed in `/root/.openclaw/skills/near-intents/`.

Agents can invoke it using the standard skill invocation pattern.

---

## Quick Test

Create a test file: `test-install.ts`

```typescript
import { executeIntent } from './index';

async function test() {
  try {
    // Test manual mode (no credentials needed)
    const quote = await executeIntent({
      assetIn: 'NEAR',
      assetOut: 'base:USDC',
      amount: '0.1',
      recipient: '0x0000000000000000000000000000000000000000',
      mode: 'manual',
    });
    console.log('✅ Installation successful!');
    console.log(quote);
  } catch (error) {
    console.error('❌ Installation failed:', error.message);
  }
}

test();
```

Run it:
```bash
npx ts-node test-install.ts
```

If you see a quote with a deposit address → ✅ Installation successful!

---

## Troubleshooting

### "Cannot find module '@defuse-protocol/one-click-sdk-typescript'"

**Fix**: Run `npm install` in the skill directory
```bash
cd /root/.openclaw/skills/near-intents
npm install
```

### "NEAR_ACCOUNT_ID and NEAR_PRIVATE_KEY must be set"

**Fix**: Either:
1. Configure `.env` file (for auto mode), OR
2. Use `mode: 'manual'` (no config needed)

### "Token not found: X"

**Fix**: Check `TOKENS.md` for the correct token symbol format
- NEAR chain: `NEAR`, `USDC`, `USDT`
- Other chains: `chain:SYMBOL` (e.g., `base:USDC`, `arb:ARB`)

### "Bad Request - Invalid input data"

**Possible causes**:
1. Missing `refundAddress` for cross-chain swap
2. Unsupported token pair (low liquidity)
3. Amount too small (minimum ~$0.10 USD)

**Fix**: Check error message and adjust parameters

### Dependencies won't install

**Fix**: Update Node.js and npm
```bash
node --version  # Should be >= v18
npm --version   # Should be >= v9

# If outdated, update via nvm or your package manager
```

---

## File Structure

After installation, you should have:

```
near-intents/
├── index.ts                    # Main entry point
├── package.json                # Dependencies
├── manifest.json               # Skill metadata
├── .env.example                # Config template
├── README.md                   # Overview
├── SKILL.md                    # API reference
├── AI-AGENT-GUIDE.md           # Agent workflows
├── TOKENS.md                   # Token reference
├── USAGE_GUIDE.md              # Patterns
├── INSTALL.md                  # This file
├── RELEASE_NOTES.md            # Version history
├── lib-1click/                 # SDK examples
├── node_modules/               # Dependencies (after npm install)
└── ...
```

---

## Next Steps

1. **Read the documentation**:
   - `SKILL.md` — Primary reference
   - `AI-AGENT-GUIDE.md` — Agent workflow patterns
   - `TOKENS.md` — Supported tokens

2. **Test with manual mode** (no config needed)

3. **(Optional) Configure auto mode** for NEAR-origin swaps

4. **Integrate into your agent**

---

## Uninstallation

```bash
# Remove the skill
cd /root/.openclaw/skills/
rm -rf near-intents

# Or if using symlink
unlink near-intents
```

---

## Support

- **Documentation**: See `SKILL.md` and other docs in this directory
- **NEAR Intents**: https://docs.near-intents.org
- **1Click SDK**: https://github.com/defuse-protocol/one-click-sdk-typescript
- **OpenClaw**: https://openclaw.ai

---

**Version**: 2.0.0
**Status**: ✅ Production Ready
**Installation Time**: ~2 minutes

### QUICKSTART.md

# Quick Start Guide

## Install
```bash
cd /root/.openclaw/skills/
tar -xzf near-intents-v2.0.0.tar.gz
cd near-intents
npm install
```

## Use
```typescript
import { executeIntent } from './index';

// NEAR → Base (no config needed for NEAR origin)
await executeIntent({
  assetIn: 'NEAR',
  assetOut: 'base:USDC',
  amount: '1.0',
  recipient: '0x...',
});

// Base → NEAR (REQUIRES refundAddress!)
await executeIntent({
  assetIn: 'base:USDC',
  assetOut: 'NEAR',
  amount: '0.5',
  recipient: 'user.near',
  refundAddress: '0x...',  // Your Base wallet
  mode: 'manual',
});
```

## ⚠️ Important
Always provide `refundAddress` when swapping FROM non-NEAR chains!

See SKILL.md for full documentation.

### README.md

# NEAR Intents Skill v2.0.0 — Production Release

## 🎉 Production-Ready Cross-Chain Swap & Bridge

Universal cross-chain swap and bridge tool for OpenClaw agents, powered by the official [NEAR Intents 1Click SDK](https://github.com/defuse-protocol/one-click-sdk-typescript).

---

## ✨ What's New in v2.0.0

### 🛡️ Critical Safety Features
- **Mandatory Refund Address Protection** - Prevents permanent fund loss on failed swaps
- **Cross-Chain Validation** - Automatic detection of origin chain and refund requirements
- **Clear Error Messages** - Educates users about refund address requirements
- **Updated Documentation** - Comprehensive safety guidelines for AI agents

### 🔧 Technical Improvements
- Full integration with 1Click SDK v0.1.1
- Support for 14+ blockchains (NEAR, Base, Ethereum, Arbitrum, Solana, Bitcoin, etc.)
- Automatic decimal conversion for all tokens
- Built-in token map for common assets
- Status polling with timeout handling
- Manual & Auto modes for maximum flexibility

### 📚 Documentation Updates
- **SKILL.md** - Primary reference with safety warnings
- **AI-AGENT-GUIDE.md** - Step-by-step workflows for agents
- **TOKENS.md** - Complete token reference with decimals
- **USAGE_GUIDE.md** - Common patterns and troubleshooting
- **INSTALL.md** - Quick setup instructions

---

## 🚀 Quick Start

### 1. Install the Skill

```bash
# Download and extract to OpenClaw skills directory
cd /root/.openclaw/skills/
tar -xzf near-intents-v2.0.0.tar.gz
cd near-intents

# Install dependencies
npm install
```

### 2. Configure (Optional for Auto Mode)

Create `.env` file for auto-sending from NEAR:
```env
NEAR_ACCOUNT_ID=your-account.near
NEAR_PRIVATE_KEY=ed25519:...
NEAR_RPC_URL=https://rpc.mainnet.fastnear.com
NEAR_NETWORK_ID=mainnet
ONE_CLICK_JWT=optional_jwt_token  # Avoids 0.2% fee
```

Register for JWT at: https://partners.near-intents.org

### 3. Use in Your Agent

```typescript
import { executeIntent } from './index';

// NEAR → Base USDC (Auto mode)
const result = await executeIntent({
  assetIn: 'NEAR',
  assetOut: 'base:USDC',
  amount: '1.0',
  recipient: '0xYourBaseAddress',
});

// Base USDC → NEAR (Manual mode) - REQUIRES refundAddress!
const quote = await executeIntent({
  assetIn: 'base:USDC',
  assetOut: 'NEAR',
  amount: '0.5',
  recipient: 'your.near',
  refundAddress: '0xYourBaseAddress',  // CRITICAL!
  mode: 'manual',
});
```

---

## ⚠️ CRITICAL: Refund Address Safety

**When swapping FROM non-NEAR chains** (Base, Arbitrum, Ethereum, Solana, Bitcoin, etc.):

✅ **DO**: Always ask the user for their wallet address on the origin chain
❌ **DON'T**: Assume, guess, or skip the refund address

**Why?** If a swap fails, tokens are refunded to this address. Wrong address = **permanent fund loss**.

**Example Flow:**
```
User: "Swap 0.5 USDC from Base to ETH on NEAR"
Agent: "What's your Base wallet address? (For refunds if the swap fails)"
User: "0x123..."
Agent: [Generates quote with refundAddress: '0x123...']
```

---

## 🌐 Supported Chains

| Chain | Assets | Example Symbol |
|-------|--------|----------------|
| NEAR | NEAR, USDC, USDT, wNEAR | `NEAR`, `USDC` |
| Base | ETH, USDC | `base:ETH`, `base:USDC` |
| Ethereum | ETH, USDC | `eth:ETH`, `eth:USDC` |
| Arbitrum | ETH, ARB, USDC | `arb:ETH`, `arb:ARB` |
| Solana | SOL, USDC | `sol:SOL`, `sol:USDC` |
| Bitcoin | BTC (native only) | `btc:BTC` |
| Dogecoin | DOGE (native only) | `doge:DOGE` |
| + More | See TOKENS.md | |

---

## 📖 Documentation

| File | Purpose |
|------|---------|
| **SKILL.md** | Primary reference - API, parameters, safety rules |
| **AI-AGENT-GUIDE.md** | AI agent workflows and decision trees |
| **TOKENS.md** | Full token list with decimals and asset IDs |
| **USAGE_GUIDE.md** | Common patterns and troubleshooting |
| **INSTALL.md** | Setup instructions |

---

## 🧪 Testing

```bash
# Run unit tests
npm test

# Test a live swap (uses real NEAR - be careful!)
npm run swap:test

# Check token list
npx ts-node lib-1click/1-get-tokens.ts
```

---

## 🔑 Key Features

- ✅ **14+ Blockchains** - NEAR, Base, ETH, Arbitrum, Solana, Bitcoin, and more
- ✅ **Auto & Manual Modes** - Agent-driven or user-driven swaps
- ✅ **Refund Protection** - Mandatory refund addresses for cross-chain safety
- ✅ **Exact Input/Output** - Specify input amount OR desired output amount
- ✅ **Status Tracking** - Real-time swap monitoring with explorer links
- ✅ **Fee Optimization** - Optional JWT for 0% platform fees
- ✅ **Production Ready** - Comprehensive error handling and validation

---

## 📊 Version History

### v2.0.0 (2026-02-15) - **Current**
- 🛡️ Added mandatory `refundAddress` for cross-chain swaps
- 📚 Comprehensive safety documentation
- ✅ Production-ready release

### v1.0.0 (2026-02-14)
- Initial 1Click SDK integration
- Support for major chains
- Auto/manual modes

---

## 🤝 Support

- **Documentation**: See `SKILL.md` and `AI-AGENT-GUIDE.md`
- **NEAR Intents Docs**: https://docs.near-intents.org
- **1Click SDK**: https://github.com/defuse-protocol/one-click-sdk-typescript
- **Partners Program**: https://partners.near-intents.org

---

## 📜 License

MIT License - See `LICENSE` file

---

## 🙏 Credits

- **Powered by**: [NEAR Intents](https://near-intents.org) & [Defuse Protocol](https://defuse.org)
- **Built for**: [OpenClaw](https://openclaw.ai)
- **Version**: 2.0.0
- **Release Date**: February 15, 2026

---

**Ready to use in production!** 🚀

For questions or issues, consult the documentation files or visit https://docs.near-intents.org

### RELEASE_NOTES.md

# NEAR Intents Skill — Release Notes

## Version 2.0.0 (2026-02-15) — Production Release 🎉

**Status**: ✅ Production Ready

### 🛡️ Critical Safety Features

#### Mandatory Refund Address Protection
- **NEW**: `refundAddress` parameter for cross-chain swaps
- **Validation**: Automatic detection when origin is not NEAR
- **Error Handling**: Clear, educational error messages if refund address is missing
- **User Safety**: Prevents permanent fund loss on failed cross-chain swaps

**Why this matters**: When swapping from chains like Base, Arbitrum, Ethereum, or Bitcoin to NEAR (or any destination), if the swap fails, tokens are automatically refunded to the `refundAddress` on the origin chain. Using the wrong address or skipping this parameter could result in **permanent fund loss**.

**Example Error Message**:
```
⚠️ CRITICAL: Cross-chain swap from base:USDC requires a refund address!

If the swap fails, your tokens will be refunded to this address on BASE.
Please provide your BASE wallet address using the 'refundAddress' parameter.

Example:
  refundAddress: '0x...'  // Your BASE address

This is required for your fund safety - never skip this!
```

### 🔧 Technical Improvements

- **Full 1Click SDK Integration**: Updated to use official `@defuse-protocol/one-click-sdk-typescript` v0.1.1
- **Enhanced Token Map**: Added ETH support for NEAR, Base, and Arbitrum
- **Better Chain Detection**: Automatic origin chain detection for validation
- **Improved Error Messages**: Context-aware errors with actionable suggestions
- **TypeScript Types**: Proper interfaces for all parameters

### 📚 Documentation Overhaul

#### SKILL.md
- Added "⚠️ CRITICAL: Refund Address Safety" section
- Updated all cross-chain examples to include `refundAddress`
- Marked parameter importance in the API reference table
- Added comprehensive safety warnings

#### AI-AGENT-GUIDE.md
- New section: "⚠️ CRITICAL: Refund Address for Cross-Chain Swaps"
- Example conversation flows for agents
- Updated all workflows to demonstrate proper refund address collection
- Made refund address check #1 priority in agent tips

#### TOKENS.md
- Added ETH token entries for multiple chains
- Clarified Rainbow Bridge vs. OMFT tokens
- Enhanced decimal reference table

#### README.md
- Complete rewrite for v2.0.0
- Quick start guide
- Safety warnings prominently displayed
- Version history and changelog

### 🌐 Blockchain Support

**Fully Tested**:
- ✅ NEAR Protocol (native and cross-chain)
- ✅ Base (USDC, ETH)
- ✅ Arbitrum (USDC, ARB, ETH)
- ✅ Ethereum (ETH, USDC)
- ✅ Solana (SOL, USDC)

**Supported (via 1Click SDK)**:
- Bitcoin, Dogecoin, Litecoin, Zcash (native only)
- BSC, Gnosis, Optimism, Aptos, Starknet

### 🎯 API Changes

#### New Parameter: `refundAddress`

```typescript
interface ExecuteIntentParams {
  assetIn: string;
  assetOut: string;
  amount: string;
  recipient?: string;
  refundAddress?: string;  // ⚠️ REQUIRED for non-NEAR origins
  mode?: 'auto' | 'manual';
  swapType?: 'EXACT_INPUT' | 'EXACT_OUTPUT';
}
```

**Behavior**:
- **NEAR origin** → `refundAddress` optional (defaults to NEAR account)
- **Non-NEAR origin** → `refundAddress` **REQUIRED** or throws error
- **Validation**: Automatic checking based on `assetIn` format

### 🧪 Testing

- Unit tests passing
- Integration tests with live 1Click API
- Manual testing of cross-chain swaps (NEAR → Base, Base → NEAR)
- Error handling validated

### 📦 Package Contents

**Core Files**:
- `index.ts` — Main entry point with `executeIntent()`
- `package.json` — v2.0.0 metadata
- `manifest.json` — OpenClaw skill manifest
- `.env.example` — Configuration template

**Documentation**:
- `README.md` — Quick start and overview
- `SKILL.md` — Primary AI agent reference
- `AI-AGENT-GUIDE.md` — Detailed workflow guide
- `TOKENS.md` — Token reference with decimals
- `USAGE_GUIDE.md` — Common patterns
- `INSTALL.md` — Setup instructions
- `RELEASE_NOTES.md` — This file

**Examples**:
- `lib-1click/` — Step-by-step SDK examples
- `test-*.ts` — Test scripts for various scenarios

**Configuration**:
- `.gitignore` — Excludes sensitive files
- `tsconfig.json` — TypeScript configuration
- `jest.config.js` — Test configuration

### ⚠️ Breaking Changes from v1.0.0

1. **`refundAddress` is now mandatory for cross-chain swaps**
   - v1.0.0: Optional, defaulted to NEAR account (unsafe)
   - v2.0.0: Required for non-NEAR origins, throws error if missing

2. **Error messages are more verbose**
   - v1.0.0: Generic errors
   - v2.0.0: Educational, context-aware errors

### 🔄 Migration Guide (v1.0.0 → v2.0.0)

**If you were doing NEAR-origin swaps**: No changes needed
```typescript
// Still works
executeIntent({
  assetIn: 'NEAR',
  assetOut: 'base:USDC',
  amount: '1.0',
  recipient: '0x...',
});
```

**If you were doing cross-chain swaps**: Add `refundAddress`
```typescript
// v1.0.0 (would fail silently or use wrong address)
executeIntent({
  assetIn: 'base:USDC',
  assetOut: 'NEAR',
  amount: '0.5',
  recipient: 'user.near',
  mode: 'manual',
});

// v2.0.0 (safe, requires user's Base address)
executeIntent({
  assetIn: 'base:USDC',
  assetOut: 'NEAR',
  amount: '0.5',
  recipient: 'user.near',
  refundAddress: '0xUserBaseAddress',  // NEW: Required!
  mode: 'manual',
});
```

### 🎓 Agent Implementation Guidelines

For AI agents integrating this skill:

1. **Always ask for refund address** when origin is not NEAR
2. **Explain why** to the user: "For refunds if the swap fails"
3. **Verify it's their address**: "What's YOUR [chain] wallet address?"
4. **Never assume or infer** the refund address from context

**Example Flow**:
```
User: "Swap 0.5 USDC from Base to NEAR"
Agent: "Got it! What's your Base wallet address? (This is where 
        refunds will go if the swap fails)"
User: "0x123..."
Agent: [Generates quote with refundAddress: '0x123...']
```

### 🐛 Bug Fixes

- Fixed token resolution for ETH on multiple chains
- Corrected decimal handling for EXACT_OUTPUT swaps
- Improved error propagation from 1Click API
- Fixed status polling timeout handling

### 🚀 Performance Improvements

- Reduced unnecessary API calls
- Optimized token map lookups
- Better async/await patterns
- Cleaner error handling flow

### 📊 Statistics

- **Total Blockchains**: 14+
- **Total Tokens**: 140+ (via 1Click API)
- **Lines of Code**: ~500 (main) + 1000+ (examples/tests)
- **Documentation**: 5 comprehensive files
- **Test Coverage**: Unit + Integration tests

### 🙏 Acknowledgments

- **NEAR Intents Team** for the 1Click SDK
- **Defuse Protocol** for the infrastructure
- **OpenClaw Community** for feedback and testing

### 🔗 Resources

- **1Click SDK**: https://github.com/defuse-protocol/one-click-sdk-typescript
- **NEAR Intents Docs**: https://docs.near-intents.org
- **Partners Program**: https://partners.near-intents.org
- **OpenClaw**: https://openclaw.ai
- **Clawhub**: https://clawhub.com

---

## Version 1.0.0 (2026-02-14) — Initial Release

### Features
- Basic 1Click SDK integration
- Support for major chains (NEAR, Base, Arbitrum, Ethereum, Solana)
- Auto and manual swap modes
- Token map for common assets
- Basic documentation

### Known Issues
- Refund address safety not enforced (fixed in v2.0.0)
- Limited error messages (fixed in v2.0.0)
- Missing ETH token entries (fixed in v2.0.0)

---

**Current Version**: v2.0.0 (Production)
**Release Date**: February 15, 2026
**Status**: ✅ Production Ready
**License**: MIT

### TOKENS.md

# Token Reference for NEAR Intents — 1Click SDK

Static reference for commonly used tokens including their decimals, contract addresses, and intent asset IDs used by the 1Click API.

## Why Decimals Matter

Blockchain tokens have different decimal precision:
- **NEAR**: 24 decimals (1 NEAR = 10^24 yoctoNEAR)
- **USDC**: 6 decimals (1 USDC = 10^6 microUSDC)
- **ETH**: 18 decimals (1 ETH = 10^18 wei)
- **BTC**: 8 decimals (1 BTC = 10^8 satoshi)

**Critical**: If decimals are wrong, transactions will fail or send wrong amounts!

The `executeIntent()` function handles decimal conversion automatically. This file is for reference.

## How to Get Live Token Data

```typescript
import { OneClickService } from '@defuse-protocol/one-click-sdk-typescript';

// Fetch all supported tokens from 1Click API
const tokens = await OneClickService.getTokens();

// Each token has: blockchain, symbol, assetId, contractAddress, price, decimals
```

Or run the example:
```bash
npx ts-node lib-1click/1-get-tokens.ts
```

---

## Token Reference

### NEAR Ecosystem

| Token  | Symbol | Decimals | Asset ID |
|--------|--------|----------|----------|
| NEAR   | NEAR   | 24       | `nep141:wrap.near` |
| wNEAR  | wNEAR  | 24       | `nep141:wrap.near` |
| USDC   | USDC   | 6        | `nep141:17208628f84f5d6ad33f0da3bbbeb27ffcb398eac501a31bd6ad2011e36133a1` |
| USDT   | USDT   | 6        | `nep141:usdt.tether-token.near` |
| DAI    | DAI    | 18       | `nep141:576f222612ecf8f8b75a4f7c1e3cbf5a52384e431870` |

### Ethereum (via Defuse bridge)

| Token  | Symbol | Decimals | Asset ID |
|--------|--------|----------|----------|
| ETH    | ETH    | 18       | `nep141:eth.omft.near` |
| USDC   | USDC   | 6        | `nep141:eth-0xa0b86991c6218b36c1d19d4a2e9eb0ce3606eb48.omft.near` |

### Base (L2)

| Token  | Symbol | Decimals | Asset ID |
|--------|--------|----------|----------|
| USDC   | USDC   | 6        | `nep141:base-0x833589fcd6edb6e08f4c7c32d4f71b54bda02913.omft.near` |

### Arbitrum

| Token  | Symbol | Decimals | Asset ID |
|--------|--------|----------|----------|
| USDC   | USDC   | 6        | `nep141:arb-0xaf88d065e77c8cc2239327c5edb3a432268e5831.omft.near` |
| ARB    | ARB    | 18       | `nep141:arb-0x912ce59144191c1204e64559fe8253a0e49e6548.omft.near` |

### Solana

| Token  | Symbol | Decimals | Asset ID |
|--------|--------|----------|----------|
| SOL    | SOL    | 9        | `nep141:sol.omft.near` |
| USDC   | USDC   | 6        | `nep141:sol-5ce3bf3a31af18be40ba30f721101b4341690186.omft.near` |

### Bitcoin (Native UTXO)

| Token  | Symbol | Decimals | Asset ID | Notes |
|--------|--------|----------|----------|-------|
| BTC    | BTC    | 8        | `nep141:btc.omft.near` | **Native only** |

### Dogecoin (Native UTXO)

| Token  | Symbol | Decimals | Asset ID | Notes |
|--------|--------|----------|----------|-------|
| DOGE   | DOGE   | 8        | `nep141:doge.omft.near` | **Native only** |

### Zcash (Native UTXO)

| Token  | Symbol | Decimals | Asset ID | Notes |
|--------|--------|----------|----------|-------|
| ZEC    | ZEC    | 8        | `nep141:zec.omft.near` | **Native only** |

### Litecoin (Native UTXO)

| Token  | Symbol | Decimals | Asset ID | Notes |
|--------|--------|----------|----------|-------|
| LTC    | LTC    | 8        | `nep141:ltc.omft.near` | **Native only** |

---

## Using in `executeIntent()`

You don't need raw asset IDs. Use the `chain:SYMBOL` format:

```typescript
// NEAR chain (no prefix)
{ assetIn: 'NEAR', assetOut: 'USDC', amount: '1.0' }

// Cross-chain
{ assetIn: 'NEAR', assetOut: 'base:USDC', amount: '1.0', recipient: '0x...' }

// Arbitrum to Solana
{ assetIn: 'arb:USDC', assetOut: 'sol:USDC', amount: '5.0', recipient: 'SolAddr...' }
```

The code maps symbols to asset IDs via the built-in `TOKEN_MAP`.

---

## Common Decimals Reference

| Token | Decimals | `"1.0"` → smallest unit |
|-------|----------|------------------------|
| NEAR  | 24       | `1000000000000000000000000` |
| USDC  | 6        | `1000000` |
| USDT  | 6        | `1000000` |
| ETH   | 18       | `1000000000000000000` |
| SOL   | 9        | `1000000000` |
| BTC   | 8        | `100000000` |
| ARB   | 18       | `1000000000000000000` |

---

## UTXO Chains — Native Only

**⚠️ BTC, DOGE, ZEC, LTC only support native tokens!**

- ✅ `btc:BTC`, `doge:DOGE`, `zec:ZEC`, `ltc:LTC`
- ❌ `btc:USDC`, `btc:WBTC` — **NOT SUPPORTED**

```typescript
// ✅ Works
await executeIntent({
  assetIn: 'NEAR', assetOut: 'btc:BTC', amount: '10.0',
  recipient: 'bc1q...', mode: 'manual',
});

// ❌ Does NOT work
await executeIntent({
  assetIn: 'NEAR', assetOut: 'btc:USDC',  // NOT SUPPORTED
  amount: '10.0', recipient: 'bc1q...',
});
```

---

## Adding New Tokens

1. Run `npx ts-node lib-1click/1-get-tokens.ts` to see all available tokens
2. Find the token's `assetId`, `decimals`, and `symbol`
3. Add to the `TOKEN_MAP` in `index.ts`
4. Update this file for reference

---

**Version**: 2.0.0
**Source**: [1Click API](https://docs.near-intents.org/near-intents/integration/distribution-channels/1click-api)

### USAGE_GUIDE.md

# NEAR Intents Skill — Usage Guide

## How It Works

This skill uses the [1Click API](https://docs.near-intents.org/near-intents/integration/distribution-channels/1click-api) to perform cross-chain token swaps. The flow is:

```
1. Get Quote   → OneClickService.getQuote()  → deposit address + pricing
2. Send Tokens → Send to deposit address      → on origin chain
3. Track       → OneClickService.getExecutionStatus() → poll until done
```

The 1Click API coordinates with market makers to fill your swap. You never interact with `intents.near` directly.

---

## Supported Operations

### Same-Chain Swap
**Example**: NEAR → USDC (both on NEAR)

```typescript
await executeIntent({
  assetIn: 'NEAR',
  assetOut: 'USDC',
  amount: '1.0',
});
```

### Cross-Chain Swap
**Example**: NEAR → USDC on Base

```typescript
await executeIntent({
  assetIn: 'NEAR',
  assetOut: 'base:USDC',
  amount: '1.0',
  recipient: '0xYourBaseAddress',
});
```

### Cross-Chain Bridge (non-NEAR origin)
**Example**: USDC on Arbitrum → USDC on Solana

```typescript
const quote = await executeIntent({
  assetIn: 'arb:USDC',
  assetOut: 'sol:USDC',
  amount: '5.0',
  recipient: 'YourSolanaAddress',
  mode: 'manual',
});
// User sends USDC to the deposit address on Arbitrum
```

### Exact Output
**Example**: "I want exactly 10 USDC on Base"

```typescript
const quote = await executeIntent({
  assetIn: 'NEAR',
  assetOut: 'base:USDC',
  amount: '10.0',
  recipient: '0x...',
  mode: 'manual',
  swapType: 'EXACT_OUTPUT',
});
```

---

## Supported Chains

| Chain     | Prefix  | Notes |
|-----------|---------|-------|
| NEAR      | *(none)* | Default |
| Base      | `base:` | L2 |
| Ethereum  | `eth:`  | Mainnet |
| Arbitrum  | `arb:`  | L2 |
| Solana    | `sol:`  | |
| BSC       | `bsc:`  | |
| Bitcoin   | `btc:`  | Native only |
| Dogecoin  | `doge:` | Native only |
| Zcash     | `zec:`  | Native only |
| Litecoin  | `ltc:`  | Native only |

**UTXO Chains** (BTC, DOGE, ZEC, LTC): only native tokens supported — no smart contracts or wrapped tokens.

---

## Decimals

User inputs are automatically converted. You always provide human-readable amounts:

| Token | Decimals | `"1.0"` becomes |
|-------|----------|-----------------|
| NEAR  | 24       | `1000000000000000000000000` |
| USDC  | 6        | `1000000` |
| ETH   | 18       | `1000000000000000000` |
| SOL   | 9        | `1000000000` |
| BTC   | 8        | `100000000` |

---

## Token Reference

See `TOKENS.md` for complete reference. Key tokens:

| Symbol      | Asset ID | Decimals |
|-------------|----------|----------|
| `NEAR`      | `nep141:wrap.near` | 24 |
| `USDC`      | `nep141:17208628f8...` | 6 |
| `base:USDC` | `nep141:base-0x833589...omft.near` | 6 |
| `arb:USDC`  | `nep141:arb-0xaf88d0...omft.near` | 6 |
| `eth:ETH`   | `nep141:eth.omft.near` | 18 |
| `sol:SOL`   | `nep141:sol.omft.near` | 9 |

To discover more tokens programmatically:
```typescript
import { OneClickService } from '@defuse-protocol/one-click-sdk-typescript';
const tokens = await OneClickService.getTokens();
```

---

## Important Notes

### Minimum Amount
Swaps require approximately **$0.10+ USD** value. Below this, solvers may not provide quotes.

### Gas Fees
- **NEAR auto mode**: ~0.001-0.005 NEAR per operation
- **Cross-chain**: Fees vary by pair and are included in the quote

### Quotes Expire
Quotes have a deadline (~10 minutes). Send the deposit before the deadline or request a new quote.

### JWT Token
- Without JWT: 0.2% fee on all swaps
- With JWT: no fee — register at [partners.near-intents.org](https://partners.near-intents.org/)

---

## Transaction Tracking

All swaps can be tracked:
- **NEAR transactions**: `https://nearblocks.io/txns/<txHash>`
- **Swap progress**: `https://explorer.near-intents.org/transactions/<depositAddress>`

### Swap Statuses
| Status | Meaning |
|--------|---------|
| `PENDING_DEPOSIT` | Waiting for tokens |
| `PROCESSING` | Market makers executing |
| `SUCCESS` | Tokens delivered |
| `INCOMPLETE_DEPOSIT` | Deposit too small |
| `REFUNDED` | Failed, tokens returned |
| `FAILED` | Error occurred |

---

## Troubleshooting

### "No deposit address in quote response"
- Solver couldn't match the pair or amount
- Try a larger amount or different token pair
- Wait and retry — solvers may be temporarily unavailable

### "Token not found: X"
- Check spelling and chain prefix
- See `TOKENS.md` for supported tokens
- Use lowercase or uppercase — both work

### "Swap failed with status: REFUNDED"
- Tokens were automatically returned to refund address
- Safe to retry with different parameters

### "Status polling timed out"
- Swap may still complete — check explorer URL manually
- Cross-chain can take 2-10 minutes

### "NEAR_ACCOUNT_ID and NEAR_PRIVATE_KEY must be set"
- Configure `.env` for auto mode
- Or use `mode: 'manual'` to skip auto-sending

---

## Real-World Example

**Scenario**: Bridge 1 NEAR to USDC on Base

```typescript
// Auto mode — one call does everything
const result = await executeIntent({
  assetIn: 'NEAR',
  assetOut: 'base:USDC',
  amount: '1.0',
  recipient: '0x30FE694284a082a5D1adfF6D25C0B9B6bF61F77D',
});
// → "Swap Successful! 1.0 NEAR → 0.97 USDC"
// → Transaction: https://nearblocks.io/txns/...
// → Explorer: https://explorer.near-intents.org/transactions/...
```

Result: USDC arrives on Base after ~30 seconds to 3 minutes.

---

## Best Practices

1. **Start small**: Test with small amounts first
2. **Use manual mode for quotes**: Preview before committing
3. **Monitor via explorer**: Always check the explorer URL
4. **Handle errors gracefully**: REFUNDED means tokens are safe
5. **Respect deadlines**: Act within 10 minutes of getting a quote
6. **Native-only for UTXO**: BTC, DOGE, ZEC, LTC — native tokens only

---

## Integration with OpenClaw

The skill integrates seamlessly:
- Auto-detects token symbols via built-in `TOKEN_MAP`
- Handles decimal conversion automatically
- Returns clear transaction URLs
- Supports auto and manual execution modes
- Comprehensive error messages

---

**Version**: 2.0.0
**Powered by**: [1Click SDK](https://github.com/defuse-protocol/one-click-sdk-typescript) + [NEAR Intents](https://docs.near-intents.org)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "cuongdcdev",
  "slug": "near-intents",
  "displayName": "NEAR Intents 1click Api",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771182064788,
    "commit": "https://github.com/openclaw/skills/commit/73c3ad8253c5eff76a482d5c20e5ec8999012ba3"
  },
  "history": []
}
```

### index.ts

```typescript
/**
 * NEAR Intents Skill - 1-Click SDK Integration
 * 
 * This is a wrapper around the official NEAR Intents 1-Click SDK
 * that maintains compatibility with the existing executeIntent() API
 * while using the more reliable 1-Click implementation.
 */

import {
  OpenAPI,
  OneClickService,
  QuoteRequest,
} from '@defuse-protocol/one-click-sdk-typescript';
import { Account } from '@near-js/accounts';
import { KeyPairSigner } from '@near-js/signers';
import { JsonRpcProvider, Provider } from '@near-js/providers';
import { KeyPairString } from '@near-js/crypto';
import { NEAR } from '@near-js/tokens';
import Decimal from 'decimal.js';
import dotenv from 'dotenv';

dotenv.config();

// Initialize 1-Click API
OpenAPI.BASE = 'https://1click.chaindefuser.com';
OpenAPI.TOKEN = process.env.ONE_CLICK_JWT; // Optional, but recommended to avoid 0.1% fee

interface ExecuteIntentParams {
  assetIn: string;
  assetOut: string;
  amount: string;
  recipient?: string;
  refundAddress?: string;  // Refund address on origin chain (required for non-NEAR origins)
  mode?: 'auto' | 'manual';  // auto = send automatically, manual = just get quote
  swapType?: 'EXACT_INPUT' | 'EXACT_OUTPUT';  // default: EXACT_INPUT
}

interface TokenInfo {
  symbol: string;
  decimals: number;
  assetId: string;
}

// Token mapping (simplified - full list in TOKENS.md)
const TOKEN_MAP: Record<string, TokenInfo> = {
  'NEAR': { symbol: 'NEAR', decimals: 24, assetId: 'nep141:wrap.near' },
  'wNEAR': { symbol: 'wNEAR', decimals: 24, assetId: 'nep141:wrap.near' },
  'USDC': { symbol: 'USDC', decimals: 6, assetId: 'nep141:17208628f84f5d6ad33f0da3bbbeb27ffcb398eac501a31bd6ad2011e36133a1' },
  'USDT': { symbol: 'USDT', decimals: 6, assetId: 'nep141:usdt.tether-token.near' },
  'ETH': { symbol: 'ETH', decimals: 18, assetId: 'nep141:eth.bridge.near' },  // Rainbow Bridge ETH on NEAR
  
  // Base tokens
  'base:USDC': { symbol: 'USDC', decimals: 6, assetId: 'nep141:base-0x833589fcd6edb6e08f4c7c32d4f71b54bda02913.omft.near' },
  'base:ETH': { symbol: 'ETH', decimals: 18, assetId: 'nep141:base.omft.near' },
  
  // Arbitrum tokens
  'arb:ARB': { symbol: 'ARB', decimals: 18, assetId: 'nep141:arb-0x912ce59144191c1204e64559fe8253a0e49e6548.omft.near' },
  'arb:USDC': { symbol: 'USDC', decimals: 6, assetId: 'nep141:arb-0xaf88d065e77c8cc2239327c5edb3a432268e5831.omft.near' },
  'arb:ETH': { symbol: 'ETH', decimals: 18, assetId: 'nep141:arb.omft.near' },
  
  // Ethereum tokens
  'eth:ETH': { symbol: 'ETH', decimals: 18, assetId: 'nep141:eth.omft.near' },
  'eth:USDC': { symbol: 'USDC', decimals: 6, assetId: 'nep141:eth-0xa0b86991c6218b36c1d19d4a2e9eb0ce3606eb48.omft.near' },
  
  // Solana tokens
  'sol:SOL': { symbol: 'SOL', decimals: 9, assetId: 'nep141:sol.omft.near' },
  'sol:USDC': { symbol: 'USDC', decimals: 6, assetId: 'nep141:sol-5ce3bf3a31af18be40ba30f721101b4341690186.omft.near' },
};

/**
 * Resolve token info from symbol
 */
function resolveToken(symbol: string): TokenInfo {
  const upperSymbol = symbol.toUpperCase();
  
  // Check direct mapping
  if (TOKEN_MAP[upperSymbol]) {
    return TOKEN_MAP[upperSymbol];
  }
  
  // Check with chain prefix
  for (const [key, value] of Object.entries(TOKEN_MAP)) {
    if (key.toUpperCase() === upperSymbol) {
      return value;
    }
  }
  
  throw new Error(`Token not found: ${symbol}. Check TOKENS.md for supported tokens.`);
}

/**
 * Convert human-readable amount to smallest unit
 */
function toSmallestUnit(amount: string, decimals: number): string {
  const dec = new Decimal(amount);
  const multiplier = new Decimal(10).pow(decimals);
  return dec.mul(multiplier).toFixed(0);
}

/**
 * Convert smallest unit to human-readable amount
 */
function fromSmallestUnit(amount: string, decimals: number): string {
  const dec = new Decimal(amount);
  const divisor = new Decimal(10).pow(decimals);
  return dec.div(divisor).toFixed();
}

/**
 * Initialize NEAR account
 */
async function initNearAccount(): Promise<Account> {
  const accountId = process.env.NEAR_ACCOUNT_ID;
  const privateKey = process.env.NEAR_PRIVATE_KEY;
  
  if (!accountId || !privateKey) {
    throw new Error('NEAR_ACCOUNT_ID and NEAR_PRIVATE_KEY must be set in .env');
  }
  
  // Create signer from private key
  const signer = KeyPairSigner.fromSecretKey(privateKey as KeyPairString);
  
  // Create provider for RPC connection
  const provider = new JsonRpcProvider({
    url: process.env.NEAR_RPC_URL || 'https://rpc.mainnet.fastnear.com',
  });
  
  // Instantiate NEAR account
  const account = new Account(accountId, provider as Provider, signer);
  
  return account;
}

/**
 * Send NEAR tokens to deposit address
 */
async function sendDeposit(
  account: Account,
  depositAddress: string,
  amount: string
): Promise<string> {
  console.log(`Sending ${amount} yoctoNEAR to ${depositAddress}...`);
  
  const result = await account.transfer({
    token: NEAR,
    amount,
    receiverId: depositAddress,
  });
  
  return result.transaction.hash;
}

/**
 * Poll swap status until completion
 */
async function pollStatus(depositAddress: string, maxAttempts = 30): Promise<any> {
  console.log('🔄 Starting status polling...');
  
  for (let i = 0; i < maxAttempts; i++) {
    try {
      const statusResponse = await OneClickService.getExecutionStatus(depositAddress);
      const status = statusResponse.status;
      
      console.log(`[${i + 1}/${maxAttempts}] Status: ${status}`);
      
      if (status === 'SUCCESS') {
        console.log('🎉 Intent Fulfilled!');
        return statusResponse;
      }
      
      if (status === 'REFUNDED' || status === 'FAILED') {
        throw new Error(`Swap failed with status: ${status}`);
      }
      
      // Wait 5 seconds before next poll
      await new Promise(resolve => setTimeout(resolve, 5000));
    } catch (error: any) {
      if (error?.message?.includes('failed')) {
        throw error;
      }
      // Continue polling on other errors
      console.log('⏳ Waiting 5 seconds before retry...');
      await new Promise(resolve => setTimeout(resolve, 5000));
    }
  }
  
  throw new Error('Status polling timed out');
}

/**
 * Main executeIntent function - compatible with existing API
 */
export async function executeIntent(params: ExecuteIntentParams): Promise<string> {
  const { assetIn, assetOut, amount, recipient, refundAddress, mode = 'auto', swapType = 'EXACT_INPUT' } = params;
  
  try {
    const isManual = mode === 'manual';
    const isExactOutput = swapType === 'EXACT_OUTPUT';
    
    console.log(`\n[1-Click SDK] ${isManual ? 'Manual Mode' : 'Auto Mode'}: ${amount} ${assetIn} → ${assetOut}`);
    
    // Resolve tokens
    const tokenIn = resolveToken(assetIn);
    const tokenOut = resolveToken(assetOut);
    
    console.log(`Token In: ${tokenIn.symbol} (${tokenIn.assetId})`);
    console.log(`Token Out: ${tokenOut.symbol} (${tokenOut.assetId})`);
    
    // Convert amount to smallest unit (for the appropriate token based on swap type)
    const amountToken = isExactOutput ? tokenOut : tokenIn;
    const amountInSmallest = toSmallestUnit(amount, amountToken.decimals);
    console.log(`Amount in smallest unit: ${amountInSmallest}`);
    
    // Get NEAR account
    const senderAddress = process.env.NEAR_ACCOUNT_ID!;
    
    // Determine if origin is NEAR or another chain
    const isNearOrigin = !assetIn.includes(':');
    
    // Determine refund address based on origin chain
    let refundToAddress: string;
    if (refundAddress) {
      refundToAddress = refundAddress;
    } else if (isNearOrigin) {
      refundToAddress = senderAddress;  // NEAR origin, use NEAR account
    } else {
      // Extract chain name for better error message
      const originChain = assetIn.split(':')[0].toUpperCase();
      throw new Error(
        `⚠️ CRITICAL: Cross-chain swap from ${assetIn} requires a refund address!\n\n` +
        `If the swap fails, your tokens will be refunded to this address on ${originChain}.\n` +
        `Please provide your ${originChain} wallet address using the 'refundAddress' parameter.\n\n` +
        `Example:\n` +
        `  refundAddress: '0x...'  // Your ${originChain} address\n\n` +
        `This is required for your fund safety - never skip this!`
      );
    }
    
    // Determine recipient address
    let recipientAddress = recipient || senderAddress;
    
    // If same chain (both NEAR), this is a withdrawal
    const isSameChain = !assetIn.includes(':') && !assetOut.includes(':');
    const isWithdrawal = isSameChain && recipient;
    
    if (isWithdrawal) {
      console.log(`Withdrawal mode: ${assetIn} → ${recipient}`);
      recipientAddress = recipient;
    }
    
    // Step 1: Get quote
    console.log('\n[Step 1] Getting quote...');
    const quoteRequest: QuoteRequest = {
      dry: false,
      swapType: isExactOutput ? QuoteRequest.swapType.EXACT_OUTPUT : QuoteRequest.swapType.EXACT_INPUT,
      slippageTolerance: 300, // 3%
      originAsset: tokenIn.assetId,
      depositType: QuoteRequest.depositType.ORIGIN_CHAIN,
      destinationAsset: tokenOut.assetId,
      amount: amountInSmallest,
      refundTo: refundToAddress,
      refundType: QuoteRequest.refundType.ORIGIN_CHAIN,
      recipient: recipientAddress,
      recipientType: QuoteRequest.recipientType.DESTINATION_CHAIN,
      deadline: new Date(Date.now() + 10 * 60 * 1000).toISOString(), // 10 minutes
      referral: 'openclaw',
      quoteWaitingTimeMs: 5000,
    };
    
    const quoteResponse = await OneClickService.getQuote(quoteRequest);
    
    if (!quoteResponse.quote?.depositAddress) {
      throw new Error('No deposit address in quote response');
    }
    
    const depositAddress = quoteResponse.quote.depositAddress;
    const amountIn = quoteResponse.quote.amountIn || '0';
    const amountOut = quoteResponse.quote.amountOut || '0';
    const amountInFormatted = fromSmallestUnit(amountIn, tokenIn.decimals);
    const amountOutFormatted = fromSmallestUnit(amountOut, tokenOut.decimals);
    
    console.log(`✅ Quote received`);
    console.log(`   Input: ${amountInFormatted} ${tokenIn.symbol}`);
    console.log(`   Output: ${amountOutFormatted} ${tokenOut.symbol}`);
    console.log(`   Deposit address: ${depositAddress}`);
    console.log(`   Deadline: ${quoteResponse.quote.deadline}`);
    
    // MANUAL MODE: Just return the quote
    if (isManual) {
      const manualInstructions = `
🎯 Manual Mode: Quote Generated

You need to send: ${amountInFormatted} ${tokenIn.symbol}
You will receive: ${amountOutFormatted} ${tokenOut.symbol}

📋 Instructions:
1. Send ${amountInFormatted} ${tokenIn.symbol} to:
   ${depositAddress}
   
2. Track your swap:
   https://explorer.near-intents.org/transactions/${depositAddress}
   
3. Your ${tokenOut.symbol} will arrive at:
   ${recipientAddress}
   
⏰ Deadline: ${quoteResponse.quote.deadline}
`;
      
      console.log(manualInstructions);
      return manualInstructions;
    }
    
    // AUTO MODE: Continue with automatic sending
    const account = await initNearAccount();
    
    // Step 2: Send deposit
    console.log('\n[Step 2] Sending deposit...');
    const txHash = await sendDeposit(account, depositAddress, amountIn);
    console.log(`✅ Deposit sent: https://nearblocks.io/txns/${txHash}`);
    
    // Step 3: Submit transaction hash (optional but helps 1-Click track faster)
    console.log('\n[Step 3] Submitting transaction hash...');
    try {
      await OneClickService.submitDepositTx({
        txHash,
        depositAddress,
      });
      console.log(`✅ Transaction hash submitted`);
    } catch (error) {
      console.log(`⚠️  Transaction hash submission failed (non-critical)`);
    }
    
    // Step 4: Poll status
    console.log('\n[Step 4] Monitoring swap status...');
    console.log('Waiting 5 seconds before polling...');
    await new Promise(resolve => setTimeout(resolve, 5000));
    
    const finalStatus = await pollStatus(depositAddress);
    
    console.log('\n✅ Swap completed successfully!');
    console.log(`Explorer: https://explorer.near-intents.org/transactions/${depositAddress}`);
    
    return `Swap Successful! ${amountInFormatted} ${tokenIn.symbol} → ${amountOutFormatted} ${tokenOut.symbol}
Transaction: https://nearblocks.io/txns/${txHash}
Explorer: https://explorer.near-intents.org/transactions/${depositAddress}`;
    
  } catch (error: any) {
    console.error('❌ Swap failed:', error.message || error);
    throw new Error(`Swap failed: ${error.message || error}`);
  }
}

// Export for testing
export { resolveToken, toSmallestUnit, fromSmallestUnit };
```

### lib-1click/1-get-tokens.ts

```typescript
import { OneClickService } from '@defuse-protocol/one-click-sdk-typescript';
import { displayTokensByBlockchain } from './utils';

/**
 *  Step 1: Get Available Tokens
 *
 *  This endpoint doesn't require JWT authentication.
 *  It returns a list of all supported tokens across different blockchains.
 *
 *  API Response is in an array of available tokens in the following format:
 *   {
 *     "blockchain": "arbitrum",
 *     "symbol": "USDC",
 *     "assetId": "arb-0xaf88d065e77c8cc2239327c5edb3a432268e5831.omft.near",
 *     "contractAddress": "0xaf88d065e77c8cc2239327c5edb3a432268e5831"
 *   }
 *
 */

async function getAvailableTokens() {
  try {
    console.log('Fetching available tokens...');

    // Fetch supported tokens from 1-Click API `/tokens` endpoint
    const tokens = await OneClickService.getTokens();

    console.log(`Found ${tokens.length} available tokens:\n`);

    // Display tokens grouped by blockchain
    displayTokensByBlockchain(tokens);

    // Show example token format
    console.log(
      `\n\n Response format example: \n\n ${JSON.stringify(tokens[0], null, 2)} \n`,
    );

    return tokens;
  } catch (error) {
    console.error('Error fetching tokens:', error);
    throw error;
  }
}

getAvailableTokens().catch(console.error);
```

### lib-1click/2-get-quote.ts

```typescript
import {
  OpenAPI,
  OneClickService,
  QuoteRequest,
} from '@defuse-protocol/one-click-sdk-typescript';
import { NEAR } from '@near-js/tokens';
import 'dotenv/config';

/**
 *  Step 2: Get Quote
 *
 *  This endpoint retrieves a quote for cross-chain token swaps.
 *  It calculates the expected output and fees for a given swap configuration.
 *  Will provide a quote and unique deposit address to send the funds to.
 *
 */

// Example Swap Configuration
const isTest = true; // set to true for quote estimation / testing, false for actual execution
const senderAddress = process.env.SENDER_NEAR_ACCOUNT as string; // Configure in .env
const recipientAddress = '0x553e771500f2d7529079918F93d86C0a845B540b'; // Token swap recipient address on Arbitrum
const originAsset = 'nep141:wrap.near'; // Native $NEAR
const destinationAsset =
  'nep141:arb-0x912ce59144191c1204e64559fe8253a0e49e6548.omft.near'; // Native $ARB
const amount = NEAR.toUnits('0.5').toString();

// Initialize the API client
OpenAPI.BASE = 'https://1click.chaindefuser.com';

// Configure your JSON Web Token (JWT) required for most endpoints
// Request one here -> https://docs.google.com/forms/d/e/1FAIpQLSdrSrqSkKOMb_a8XhwF0f7N5xZ0Y5CYgyzxiAuoC2g4a2N68g/viewform
// If you don't have a JWT, you can comment out line 28 but you will pay a 0.1% fee on all swaps
OpenAPI.TOKEN = process.env.ONE_CLICK_JWT;

export async function getQuote(
  dry: boolean,
  senderAddress: string,
  recipientAddress: string,
  originAsset: string,
  destinationAsset: string,
  amount: string,
) {
  try {
    const quoteRequest: QuoteRequest = {
      // Testing Mode : set to true for quote estimation / testing, false for actual execution
      // When true, the response will NOT CONTAIN the following fields:
      //  - depositAddress
      //  - timeWhenInactive
      //  - timeEstimate
      //  - deadline
      dry,

      // Swap execution type - determines whether input or output amount is the basis of the swap
      // EXACT_INPUT: input amount is fixed, output varies
      // EXACT_OUTPUT: output amount is fixed, input varies (refundTo address will receive excess tokens back even after the swap is complete)
      swapType: QuoteRequest.swapType.EXACT_INPUT,

      // Maximum acceptable slippage as basis points (100 = 1.00%)
      slippageTolerance: 100,

      // Source token identifier in NEP:contract format listed as `assetId`
      // Use getTokens or API docs to get the correct format
      // Example: nep141:wrap.near (Native $NEAR wrapped or unwrapped)
      originAsset,

      // Type of deposit address:
      // - ORIGIN_CHAIN: deposit address on the origin chain
      // - INTENTS: deposit address inside of near intents (the verifier smart contract)
      depositType: QuoteRequest.depositType.ORIGIN_CHAIN,

      // Target token identifier in NEP:contract format listed as `assetId`
      // Use getTokens or API docs to get the correct format
      // Example: "nep141:eth.bridge.near" ($ETH bridged to NEAR)
      destinationAsset,

      // Amount to swap (in token's smallest unit/decimals)
      // Based on the swapType, this will be the INPUT or OUTPUT token amount
      amount,

      // Address to receive refunds if swap fails
      refundTo: senderAddress,

      // Type of refund address:
      // - ORIGIN_CHAIN: refund to the account on source chain
      // - INTENTS: refund to the account inside intents contract
      refundType: QuoteRequest.refundType.ORIGIN_CHAIN,

      // Final recipient address for the swapped tokens. Format should match recipientType.
      recipient: recipientAddress,

      // Type of recipient address:
      // - DESTINATION_CHAIN: send to destination chain
      // - INTENTS: send to account inside intents contract
      recipientType: QuoteRequest.recipientType.DESTINATION_CHAIN,

      // Quote expiration timestamp in ISO format.
      // Swap must execute before this time (currently set to 3 minutes from now)
      deadline: new Date(Date.now() + 3 * 60 * 1000).toISOString(),

      // Referral identifier for fee sharing/tracking
      referral: 'referral',

      // Maximum time to wait for quote response in milliseconds
      quoteWaitingTimeMs: 3000,
    };

    // Fetch quote from 1-Click API `/quote` endpoint
    const quote = await OneClickService.getQuote(quoteRequest);
    return quote;
  } catch (error) {
    console.error('Error fetching quote:', error);
    throw error;
  }
}

// Only run if this file is executed directly
if (require.main === module) {
  getQuote(
    isTest,
    senderAddress,
    recipientAddress,
    originAsset,
    destinationAsset,
    amount,
  )
    .then((result) =>
      console.log('\n\nAuthenticated getQuote RESPONSE:', result),
    )
    .catch(console.error);
}
```

### lib-1click/3-send-deposit.ts

```typescript
import { getAccount } from './near';
import { NEAR } from '@near-js/tokens';
import 'dotenv/config';

/**
 *  Step 3: Send Deposit to Quote Address
 *
 *  This process sends $NEAR tokens to the `depositAddress`
 *
 *  It's important to note that although this example uses $NEAR, you can send any token on any
 *  supported network by the 1-Click API. No NEAR account is required to use 1Click API.
 *
 *  For example, if you use $ARB `assetId` as the `originAsset` in the quote, you will get an $ARB `depositAddress`
 *  in the quote response. You can then send $ARB to this `depositAddress` on Arbitrum to execute the swap.
 *
 */

// Configure token deposit
const senderAccount = process.env.SENDER_NEAR_ACCOUNT as string;
const senderPrivateKey = process.env.SENDER_PRIVATE_KEY as string;
const depositAmount = NEAR.toUnits('0.001').toString();
export const depositAddress =
  '84e2dc2b3a7d866c6e8fead3dfd296bc9e6abcf8eeec295e8c29b099bf21fbc7'; // deposit address from getQuote

export async function sendTokens(
  senderAccount: string,
  senderPrivateKey: string,
  depositAddress: string,
  depositAmount: string,
) {
  try {
    const account = await getAccount(senderAccount, senderPrivateKey);
    const result = await account.transfer({
      token: NEAR,
      amount: depositAmount,
      receiverId: depositAddress as string,
    });

    return result;
  } catch (error) {
    console.error(error);
    throw error;
  }
}

// Only run if this file is executed directly
if (require.main === module) {
  sendTokens(senderAccount, senderPrivateKey, depositAddress, depositAmount)
    .then((result) =>
      console.log(
        `\nDeposit sent! \n See transaction: https://nearblocks.io/txns/${result.transaction.hash}`,
      ),
    )
    .catch(console.error);
}
```

### lib-1click/4-submit-tx-hash-OPTIONAL.ts

```typescript
import {
  OpenAPI,
  OneClickService,
} from '@defuse-protocol/one-click-sdk-typescript';
import 'dotenv/config';

/**
 *  Step 6: Submit Transaction Hash (Optional)
 *
 *  This endpoint submits a transaction hash and deposit address to the 1-Click API
 *  as an early notification to speed up the process.
 *
 */

// Initialize the API client
OpenAPI.BASE = 'https://1click.chaindefuser.com';

// Configure your JSON Web Token (JWT) required for most endpoints
// Request one here -> https://docs.google.com/forms/d/e/1FAIpQLSdrSrqSkKOMb_a8XhwF0f7N5xZ0Y5CYgyzxiAuoC2g4a2N68g/viewform
// If you don't have a JWT, you can comment out line 18 but you will pay a 0.1% fee on all swaps
OpenAPI.TOKEN = process.env.ONE_CLICK_JWT;

const txHash = '0x123abc456def789';
const depositAddress = '0x2527D02599Ba641c19FEa793cD0F167589a0f10D';

export async function submitTxHash(txHash: string, depositAddress: string) {
  try {
    console.log(`Transaction Hash: ${txHash}`);
    console.log(`Deposit Address: ${depositAddress}`);

    // Make the API call to submit the transaction hash
    await OneClickService.submitDepositTx({
      txHash,
      depositAddress,
    });
  } catch (error) {
    console.error('Error submitting transaction hash:', error);
    throw error;
  }
}

// Only run if this file is executed directly
if (require.main === module) {
  submitTxHash(txHash, depositAddress)
    .then((result) => console.log('\n\nSubmit tx hash RESPONSE:', result))
    .catch(console.error);
}
```

### lib-1click/5-check-status-OPTIONAL.ts

```typescript
import { OneClickService } from '@defuse-protocol/one-click-sdk-typescript';
import { depositAddress } from './3-send-deposit';

/**
 *  Step 4: Check status of Intent
 *
 *  This endpoint checks the status of an intent after deposit is sent
 *  Logic has been added here to continue polling until the intent is fulfilled or refunded
 *
 */

export async function checkStatus(depositAddress: string) {
  try {
    const status = await OneClickService.getExecutionStatus(depositAddress);
    console.log(status);
    return status;
  } catch (error) {
    console.error(error);
    throw error;
  }
}

export async function pollStatusUntilSuccess(depositAddress: string) {
  console.log('🔄 Starting status polling...');

  while (true) {
    try {
      // Fetch status from 1-Click API `/status` endpoint
      const statusResponse =
        await OneClickService.getExecutionStatus(depositAddress);
      const status = statusResponse.status;

      console.log(`   Current status: ${status}`);

      if (status === 'SUCCESS') {
        console.log('🎉 Intent Fulfilled!');
        return statusResponse;
      }

      // If status is an error state, stop polling
      if (status === 'REFUNDED') {
        console.log(`❌ Swap failed with status: ${status}`);
        return statusResponse;
      }

      await new Promise((resolve) => setTimeout(resolve, 5000));
    } catch (error) {
      console.error('Error checking status:', error);
      console.log('⏳ Waiting 5 seconds before retry...');
      await new Promise((resolve) => setTimeout(resolve, 5000));
    }
  }
}

// Only run if this file is executed directly
if (require.main === module) {
  checkStatus(depositAddress);
}
```

### lib-1click/6-full-swap.ts

```typescript
import { ApiError } from '@defuse-protocol/one-click-sdk-typescript';
import { getQuote } from './2-get-quote';
import { sendTokens } from './3-send-deposit';
import { submitTxHash } from './4-submit-tx-hash-OPTIONAL';
import { pollStatusUntilSuccess } from './5-check-status-OPTIONAL';
import { displaySwapCostTable } from './utils';
import { NEAR } from '@near-js/tokens';
import 'dotenv/config';

/**
 *  Step 5: Full Swap Implementation
 *
 *  This combines steps 2 - 5:
 *   1. Get a quote with deposit address
 *   2. Send deposit to the quote's deposit address
 *   3. Submit transaction hash to 1-Click API
 *   4. Check the status of the swap
 *
 *  NOTE: Configure this file independently of the other files in this directory
 */

// Example Swap Configuration
const isTest = false; // keep set to false for actual execution
const senderAddress = process.env.SENDER_NEAR_ACCOUNT as string;
const senderPrivateKey = process.env.SENDER_PRIVATE_KEY as string;
const recipientAddress = '0x553e771500f2d7529079918F93d86C0a845B540b'; // Token swap recipient address on Arbitrum
const originAsset = 'nep141:wrap.near'; // Native $NEAR
const destinationAsset =
  'nep141:arb-0x912ce59144191c1204e64559fe8253a0e49e6548.omft.near'; // Native $ARB
const amount = NEAR.toUnits('0.01').toString(); // amount in smallest unit of the input or output token depending on `swapType`

async function fullSwap() {
  try {
    console.log('Starting NEAR Intents full swap process w/ 1-Click API...\n');

    // Step 1: Get quote and extract deposit address
    console.log('Step 1: Getting quote...');
    console.log('--------------------------------');
    const quote = await getQuote(
      isTest,
      senderAddress,
      recipientAddress,
      originAsset,
      destinationAsset,
      amount,
    );

    // Extract deposit address from quote response
    const depositAddress = quote.quote?.depositAddress;
    if (!depositAddress) {
      throw new Error('No deposit address found in quote response');
    }

    console.log(
      `💬 - Quote: ${quote.quote?.amountInFormatted} NEAR → ${quote.quote?.amountOutFormatted} ARB`,
    );
    console.log(`🎯 - Deposit address: ${depositAddress}`);

    // Display swap cost breakdown table
    displaySwapCostTable(quote);

    // Step 2: Send deposit
    console.log('Step 2: Sending deposit...');
    console.log('--------------------------------');
    const depositResult = await sendTokens(
      senderAddress,
      senderPrivateKey,
      depositAddress,
      amount,
    );
    console.log('✅ - Deposit sent successfully!');
    console.log(
      `🔍 - See transaction: https://nearblocks.io/txns/${depositResult.transaction.hash}\n`,
    );

    // Step 3: Submit transaction hash
    console.log('Step 3: Submitting transaction hash...');
    console.log('--------------------------------');
    const submitResult = await submitTxHash(
      depositResult.transaction.hash,
      depositAddress,
    );
    console.log('✅ - Transaction hash submitted successfully!\n');

    // Step 4: Poll status until success
    console.log('Step 4: Monitoring swap status...');
    console.log('--------------------------------');
    console.log('⏳ Waiting 5 seconds before starting status checks...');
    await new Promise((resolve) => setTimeout(resolve, 5000));

    const finalStatus = await pollStatusUntilSuccess(depositAddress);
    console.log('--------------------------------');
    console.log('✅ Full swap process completed! \n\n');
    console.log(
      `🔍 View full transaction on NEAR Intents Explorer: \n https://explorer.near-intents.org/transactions/${depositAddress} \n`,
    );

    return { quote, depositAddress, depositResult, submitResult, finalStatus };
  } catch (error) {
    console.error('❌ Full swap failed:', error as ApiError);
    throw error;
  }
}

fullSwap().catch(console.error);
```

### lib-1click/near.ts

```typescript
// Import NEAR-JS Libraries
// See docs for more information: https://docs.near.org/tools/near-api
import { KeyPairSigner } from '@near-js/signers';
import { KeyPairString } from '@near-js/crypto';
import { JsonRpcProvider, Provider } from '@near-js/providers';
import { Account } from '@near-js/accounts';

export async function getAccount(accountId: string, privateKey: string) {
  // Create signer from private key in .env file
  const signer = KeyPairSigner.fromSecretKey(privateKey as KeyPairString);

  // Create provider for RPC connection to NEAR Blockchain
  const provider = new JsonRpcProvider({
    url: 'https://rpc.mainnet.fastnear.com',
  });

  // Instantiate NEAR account to perform actions on the blockchain
  const account = new Account(accountId, provider as Provider, signer);
  return account;
}
```

### lib-1click/utils.ts

```typescript
import {
  TokenResponse,
  QuoteResponse,
} from '@defuse-protocol/one-click-sdk-typescript';

// Groups tokens by blockchain
export function groupTokensByBlockchain(
  tokens: TokenResponse[],
): Record<string, TokenResponse[]> {
  return tokens.reduce(
    (acc, token) => {
      if (!acc[token.blockchain]) {
        acc[token.blockchain] = [];
      }
      acc[token.blockchain].push(token);
      return acc;
    },
    {} as Record<string, TokenResponse[]>,
  );
}

// Displays tokens grouped by chain in a formatted table
export function displayTokensByBlockchain(tokens: TokenResponse[]): void {
  const tokensByBlockchain = groupTokensByBlockchain(tokens);
  const sortedBlockchains = Object.keys(tokensByBlockchain).sort();

  sortedBlockchains.forEach((blockchain) => {
    // Sort tokens within each blockchain by symbol
    const sortedTokens = tokensByBlockchain[blockchain].sort((a, b) =>
      a.symbol.localeCompare(b.symbol),
    );

    console.log(`\n━━━ Chain: ${blockchain.toUpperCase()} ━━━`);
    console.table(
      sortedTokens.map((token) => ({
        Symbol: token.symbol,
        Price: token.price || 'N/A',
        'Asset ID': token.assetId || 'N/A',
      })),
    );
  });
}

export function displaySwapCostTable(quote: QuoteResponse) {
  const amountInUsd = Number(quote.quote?.amountInUsd) || 0;
  const amountOutUsd = Number(quote.quote?.amountOutUsd) || 0;
  const swapCost = (amountInUsd - amountOutUsd).toFixed(4);

  console.log(`
┌─────────────────────┬──────────────┐
│ Swap Cost Breakdown │ USD Value    │
├─────────────────────┼──────────────┤
│ Amount In           │ $${amountInUsd.toFixed(4).padStart(10)}  │
│ Amount Out          │ $${amountOutUsd.toFixed(4).padStart(10)}  │
│ ─────────────────── │ ──────────── │
│ Total Swap Cost     │ $${swapCost.padStart(10)}  │
└─────────────────────┴──────────────┘
`);
}
```

### manifest.json

```json
{
  "id": "near-intents",
  "name": "NEAR Intents",
  "version": "2.0.0",
  "description": "Universal cross-chain swap & bridge powered by NEAR Intents 1Click SDK. Supports 14+ blockchains including NEAR, Base, Ethereum, Arbitrum, Solana, and Bitcoin. Production-ready with mandatory refund address protection.",
  "author": "OpenClaw Contributors",
  "license": "MIT",
  "homepage": "https://clawhub.com",
  "repository": "https://github.com/openclaw/openclaw-skills",
  "tags": [
    "near",
    "defi",
    "swap",
    "bridge",
    "cross-chain",
    "ethereum",
    "solana",
    "arbitrum",
    "base",
    "bitcoin"
  ],
  "capabilities": {
    "swap": true,
    "bridge": true,
    "multichain": true
  },
  "supported_chains": [
    "NEAR",
    "Base",
    "Ethereum",
    "Arbitrum",
    "Solana",
    "BSC",
    "Gnosis",
    "Optimism",
    "Bitcoin",
    "Dogecoin",
    "Litecoin",
    "Zcash",
    "Aptos",
    "Starknet"
  ],
  "requirements": {
    "node": ">=18.0.0",
    "npm": ">=9.0.0"
  },
  "entrypoint": "index.ts",
  "configuration": {
    "optional": [
      "NEAR_ACCOUNT_ID",
      "NEAR_PRIVATE_KEY",
      "NEAR_RPC_URL",
      "NEAR_NETWORK_ID",
      "ONE_CLICK_JWT"
    ],
    "required_for_auto_mode": [
      "NEAR_ACCOUNT_ID",
      "NEAR_PRIVATE_KEY"
    ]
  },
  "documentation": {
    "primary": "SKILL.md",
    "agent_guide": "AI-AGENT-GUIDE.md",
    "tokens": "TOKENS.md",
    "usage": "USAGE_GUIDE.md",
    "install": "INSTALL.md"
  },
  "safety_features": {
    "refund_address_validation": true,
    "cross_chain_protection": true,
    "error_messages": "comprehensive"
  },
  "release_date": "2026-02-15",
  "status": "production"
}
```

### package.json

```json
{
  "name": "near-intents-skill",
  "version": "2.0.0",
  "description": "Universal Cross-Chain Swap & Bridge Tool for OpenClaw. Powered by the 1Click SDK (@defuse-protocol/one-click-sdk-typescript) and NEAR Intents. Supports NEAR, Ethereum, Base, Arbitrum, Solana, BSC, Bitcoin, and more. Production-ready with refund address protection.",
  "main": "index.ts",
  "keywords": [
    "openclaw",
    "openclaw-skill",
    "near",
    "near-intents",
    "defuse",
    "1click",
    "one-click-sdk",
    "cross-chain",
    "swap",
    "bridge",
    "defi",
    "ethereum",
    "base",
    "solana",
    "arbitrum",
    "bitcoin"
  ],
  "author": "OpenClaw Contributors",
  "license": "MIT",
  "repository": {
    "type": "git",
    "url": "https://github.com/openclaw/openclaw-skills"
  },
  "bugs": {
    "url": "https://github.com/openclaw/openclaw-skills/issues"
  },
  "homepage": "https://clawhub.com",
  "engines": {
    "node": ">=18.0.0",
    "npm": ">=9.0.0"
  },
  "scripts": {
    "test": "jest",
    "test:unit": "jest tests/",
    "test:watch": "jest --watch",
    "test:integration": "ts-node scripts/test_intent.ts",
    "test:coverage": "jest --coverage",
    "build": "tsc",
    "swap:test": "ts-node test-1click-swap.ts"
  },
  "dependencies": {
    "@defuse-protocol/one-click-sdk-typescript": "0.1.1",
    "@near-js/accounts": "^2.2.4",
    "@near-js/crypto": "^2.2.4",
    "@near-js/providers": "^2.2.4",
    "@near-js/signers": "^2.2.4",
    "@near-js/tokens": "^2.2.4",
    "axios": "^1.6.0",
    "bs58": "^5.0.0",
    "decimal.js": "^10.4.3",
    "dotenv": "^16.3.1",
    "near-api-js": "^3.0.0",
    "tweetnacl": "^1.0.3"
  },
  "devDependencies": {
    "@types/jest": "^30.0.0",
    "@types/node": "^20.0.0",
    "jest": "^30.2.0",
    "ts-jest": "^29.4.6",
    "ts-node": "^10.9.1",
    "typescript": "^5.0.0"
  }
}
```

### scripts/generate-account.ts

```typescript
import { KeyPair } from 'near-api-js';
import * as fs from 'fs';
import * as path from 'path';
import * as bs58 from 'bs58';
import * as nacl from 'tweetnacl';

// Generate a new key pair
const keyPair = KeyPair.fromRandom('ed25519');
const publicKeyStr = keyPair.toString();

// For implicit accounts, we need to create a key pair from scratch to get the secret key
const secretKeyUint8 = nacl.sign.keyPair().secretKey;
const publicKeyUint8 = nacl.sign.keyPair().publicKey;

// Encode in base58
const secretKeyBase58 = bs58.encode(secretKeyUint8);
const publicKeyBase58 = bs58.encode(publicKeyUint8);

// The account ID is the public key in base58 (implicit account)
const accountId = publicKeyBase58;
const privateKey = `ed25519:${secretKeyBase58}`;
const publicKey = `ed25519:${publicKeyBase58}`;

console.log('=== Generated NEAR Account ===');
console.log('Account ID (Implicit):', accountId);
console.log('Public Key:', publicKey);
console.log('Private Key:', privateKey);
console.log('');
console.log('IMPORTANT:');
console.log('1. Save this private key securely - it gives full access to the account');
console.log('2. Fund the account at:', accountId);
console.log('3. Once funded, you can use this account for NEAR Intents operations');

// Save to a file for reference
const output = {
  accountId: accountId,
  publicKey: publicKey,
  privateKey: privateKey,
  generatedAt: new Date().toISOString()
};

const outputPath = path.join(__dirname, '..', '.env.example');
fs.writeFileSync(outputPath, `# NEAR Account Configuration for NEAR Intents Skill\nNEAR_ACCOUNT_ID=${accountId}\nNEAR_PRIVATE_KEY=${privateKey}\nNEAR_RPC_URL=https://rpc.mainnet.fastnear.com\nNEAR_NETWORK_ID=mainnet\n`);

console.log('');
console.log(`Configuration saved to: ${outputPath}`);
```

### scripts/logic.ts

```typescript

import axios from 'axios';
import { Environment } from './near-intents-lib/environment';
import {
  intentSwap,
  depositToIntents,
  withdrawFromIntents,
  getIntentsDepositAddress,
  getIntentsBalance,
  _walletBalance
} from './near-intents-lib';
import { checkMinimumUSDValue } from './price-service';

// Define types for our asset mapping
interface Asset {
  symbol: string;
  name: string;
  decimals: number;
  blockchain: string;
  intents_token_id: string; // The Defuse Asset ID
  contract_address?: string;
}

interface IntentParams {
  assetIn: string;
  assetOut: string;
  amount: string;
  recipient?: string;
  chainOut?: string; // Optional: Explicit chain destination
}

export class IntentsOptimizer {
  private env: Environment;
  private tokens: Asset[] = [];

  constructor(env: Environment) {
    this.env = env;
  }

  /**
   * Initialize the optimizer by fetching supported tokens
   */
  async init() {
    try {
      const response = await axios.get("https://api-mng-console.chaindefuser.com/api/tokens");
      const rawTokens = response.data?.items || [];
      this.tokens = rawTokens.map((t: any) => ({
        ...t,
        intents_token_id: t.defuse_asset_id || t.intents_token_id,
        // Ensure name is present
        name: t.name || t.symbol
      }));
      
      console.log(`[IntentsOptimizer] Loaded ${this.tokens.length} supported tokens.`);
    } catch (error) {
      console.error("[IntentsOptimizer] Failed to fetch tokens:", error);
      // Fallback or retry logic could go here
    }
  }

  /**
   * Find a token by symbol or loose name matching
   */
  private findToken(query: string): Asset | undefined {
    let q = query.toLowerCase();
    
    let targetBlockchain = '';
    if (q.includes(':')) {
        const parts = q.split(':');
        if (['near', 'base', 'eth', 'arb', 'sol', 'gnosis', 'bsc', 'starknet'].includes(parts[0])) {
            targetBlockchain = parts[0];
            q = parts[1]; // search for symbol part
        }
    }
    
    // 0. Manual Aliases
    if (q === 'near') return this.tokens.find(t => t.intents_token_id === 'nep141:wrap.near');
    // Adjust usdc alias to prefer NEAR version unless blockchain specified
    if (q === 'usdc' && !targetBlockchain) return this.tokens.find(t => t.intents_token_id === 'nep141:17208628f84f5d6ad33f0da3bbbeb27ffcb398eac501a31bd6ad2011e36133a1');

    // 1. Try exact match on symbol
    const duplicates = this.tokens.filter(t => t.symbol.toLowerCase() === q);
    if (duplicates.length > 0) {
        // If blockchain specified, look for it
        if (targetBlockchain) {
          const match = duplicates.find(t => t.blockchain === targetBlockchain);
          if (match) return match;
        }
        
        // Prioritize NEAR chain, then others
        const onNear = duplicates.find(t => t.blockchain === 'near');
        if (onNear) return onNear;
        return duplicates[0];
    }

    // 2. Try match with blockchain prefix (exact ID matches)
    // If we already peeled off blockchain, search using original query or just name
    const fuzzy = this.tokens.find(t => 
      t.intents_token_id.toLowerCase().includes(query.toLowerCase()) || 
      t.name.toLowerCase().includes(q)
    );
    return fuzzy;
  }

  /**
   * Main entry point to execute an intent
   */
  async executeIntent(params: IntentParams): Promise<string> {
    if (this.tokens.length === 0) await this.init();

    const { assetIn, assetOut, amount, recipient, chainOut } = params;

    // 1. Asset Mapping
    const tokenIn = this.findToken(assetIn);
    const tokenOut = this.findToken(assetOut);

    if (!tokenIn) return `Error: Could not find supported asset for '${assetIn}'`;
    if (!tokenOut) return `Error: Could not find supported asset for '${assetOut}'`;

    console.log(`[IntentsOptimizer] Planning transaction: ${amount} ${tokenIn.symbol} -> ${tokenOut.symbol}`);

    // 2. Minimum USD Value Check
    console.log(`[IntentsOptimizer] Checking minimum USD value ($0.2)...`);
    console.log(`[IntentsOptimizer] Token: ${tokenIn.symbol}, Amount: ${amount}`);
    const priceCheck = await checkMinimumUSDValue(tokenIn.symbol, amount, 0.2);
    console.log(`[IntentsOptimizer] USD value: $${priceCheck.usdValue.toFixed(2)}`);

    if (!priceCheck.valid) {
      return `Error: Amount too small. ${amount} ${tokenIn.symbol} = $${priceCheck.usdValue.toFixed(2)}, but minimum is $${priceCheck.minimumUSD.toFixed(2)}. Please increase the amount.`;
    }

    // 3. Smart Routing
    // Check if it's a simple NEAR transfer (NEAR -> NEAR on NEAR chain)
    if (tokenIn.symbol === 'NEAR' && tokenOut.symbol === 'NEAR' && (!chainOut || chainOut === 'near')) {
      if (recipient) {
         // Fallback to standard CLI
         // NOTE: In a real agent execution, I would return a specific structure instructing the agent to use 'near-tools'.
         // For now, I will return a string suggestion.
         return `SUGGESTION: Use standard near-cli for simple NEAR transfers. Command: 'near tokens send-near ${this.env.wallet.ACCOUNT_ID} ${recipient} ${amount} NOW'`;
      }
    }

    // 3. Execution (Swap/Bridge via Intents)
    
    // Check if we need to deposit first (from NEAR wallet to Intents Contract)
    // We can check balances on the Intents contract
    const intentsBalances = await getIntentsBalance(this.env, this.env.wallet.ACCOUNT_ID || "", this.tokens);
    // Logic to check if we have enough balance in intents.near
    // This is complex because 'intentsBalances' returns an array of {symbol, balance, ...}
    // We need to check if we have enough 'tokenIn' in intents.near
    
    // For now, let's try to just run the swap/withdraw flow which usually includes checks?
    // Looking at 'swap.ts' -> 'intentSwap', it calls '_intentSwap' which checks balances.
    // But 'deposit.ts' is for depositing.
    
    // Let's rely on 'intentSwap' to fail if balance is low? No, we should be smarter.
    // 'depositToIntents' handles checking wrap.near balance and depositing?
    // Let's checking 'swap.ts' behavior again...
    // It calls `mt_batch_balance_of`.

    this.env.add_reply(`Initiating Intent: ${amount} ${tokenIn.symbol} -> ${tokenOut.symbol}`);

    // LOGIC:
    // If AssetIn == AssetOut, it's a bridge/withdraw (or deposit?)
    // If AssetIn != AssetOut, it's a swap (potentially cross-chain if AssetOut is on another chain)

    if (tokenIn.intents_token_id === tokenOut.intents_token_id) {
        // Same asset execution
        // If the user wants to "Bridge", they usually mean "Withdraw to another chain"
        // But if tokenIn and tokenOut are the EXACT same ID, it implies they are on the same chain in the Defuse world.
        // Wait, Defuse has different IDs for different chains?
        // e.g. 'nep141:usdc.near' vs 'sol:...'
        
        // If they are different IDs but same symbol -> Swap
        // If they are same ID ? -> Transfer/Withdraw?
        
        // Let's assume user wants to Withdraw/Bridge if they specified 'recipient' or 'chainOut'.
        if (recipient) {
             const success = await withdrawFromIntents(
                this.env, 
                tokenIn.symbol, 
                amount, 
                recipient, 
                this.tokens, 
                tokenIn // Using tokenIn data for withdrawal
            );
            return success ? "Withdrawal/Bridge initiated successfully." : "Failed to initiate withdrawal.";
        } else {
             return "Error: Recipient required for bridging/withdrawal of same asset.";
        }
    } else {
        // Swap Logic
        // We might need to deposit first if balance on intents contract is 0.
        // Let's try to deposit automatically if needed?
        // For now, let's call intentSwap.
        
        // Note: intentSwap in the library takes `contractIn` and `contractOut` (which correspond to intents_token_id).
        // Check if we have enough balance on intents.near
        // Note: intentSwap checks balance too, but doesn't auto-deposit.
        // We need to ensure we have enough.
        
        // We can try to deposit the full amount if we assume the user intends to use their wallet balance.
        // A more sophisticated approach would be: check intents balance -> if < amout -> deposit difference.
        
        // For this first version, let's just attempt to deposit the amount if it's NEAR or a supported token.
        // But doing it blindly might be wasteful if they already have balance.
        
        // Let's use getIntentsBalance
        const balances = await getIntentsBalance(this.env, this.env.wallet.ACCOUNT_ID || "", this.tokens);
        const tokenBalanceObj = balances.find((b: any) => b.symbol === tokenIn.symbol);
        const currentBalance = tokenBalanceObj ? (tokenBalanceObj as any).balance : "0";
        
        console.log(`[IntentsOptimizer] Current Balance on Intents: ${currentBalance} ${tokenIn.symbol}`);
        
        // Simple comparison (using string/float parsing for now, ideally Decimal)
        if (parseFloat(currentBalance) < parseFloat(amount)) {
            console.log(`[IntentsOptimizer] Insufficient balance on Intents. Attempting deposit of ${amount} ${tokenIn.symbol}...`);
            const depositSuccess = await depositToIntents(
                this.env,
                this.tokens,
                amount, // Valid assumption: deposit takes user-facing amount
                this.env.wallet.ACCOUNT_ID || "",
                tokenIn.symbol
            );
            
            if (!depositSuccess) {
                return `Error: Failed to deposit ${amount} ${tokenIn.symbol} to Intents contract. Check wallet balance.`;
            }
            console.log(`[IntentsOptimizer] Deposit successful.`);
        }

        let result;
        try {
            result = await intentSwap(
                this.env,
                tokenIn.symbol,
                tokenOut.symbol,
                amount,
                this.tokens,
                tokenIn.intents_token_id,
                tokenOut.intents_token_id
            );
        } catch (error: any) {
            console.error("[IntentsOptimizer] Swap execution failed:", error);
            
            // Analyze error for better agent feedback
            const errString = error.toString();
            if (errString.includes("Empty result") || errString.includes("result is not provided")) {
                return `Error: Swap failed because no solver provided a quote (Liquidity/Timeout). 
SUGGESTION: Try a larger amount or a different token pair. If this persists, the Defuse solver might be down.`;
            }
            if (errString.includes("NotEnoughBalance")) {
                return `Error: Insufficient balance on Intents Contract. 
SUGGESTION: Check your wallet balance and ensure you have enough ${tokenIn.symbol} including gas fees. You can use 'near-tools' to check balances.`;
            }
            
            return `Error: Swap failed with message: ${errString}`;
        }

        if (result) {
            // Check for bridge/withdrawal (Recipient provided for cross-chain)
            const { amountOut } = result as any;
            if (recipient && tokenOut.blockchain !== 'near') {
                 console.log(`[IntentsOptimizer] Swapped to ${tokenOut.symbol}, now withdrawing to ${recipient} on ${tokenOut.blockchain}...`);
                 const withdrawSuccess = await withdrawFromIntents(
                    this.env,
                    tokenOut.symbol,
                    amountOut, // Use the amount we received from swap
                    recipient,
                    this.tokens,
                    tokenOut
                 );
                 if (withdrawSuccess) {
                    return `🌉 Bridge/Withdraw Successful!\n✅ Sent ${amountOut} ${tokenOut.symbol} to ${recipient}\n📦 Destination: ${tokenOut.blockchain}\n\n💡 You can track the withdrawal on the ${tokenOut.blockchain} block explorer.`;
                 } else {
                    return `✅ Swap successful, but Withdraw failed.\n📦 You hold ${amountOut} ${tokenOut.symbol} on the Intents Contract.\n💡 Please try the withdrawal again.`;
                 }
            }

             const { txHash } = result as any;
             const nearblocksUrl = `https://nearblocks.io/txns/${txHash}`;
             return `✅ Swap Successful!\n💰 Received: ${amountOut} ${tokenOut.symbol}\n🔗 NEAR Blocks: ${nearblocksUrl}\n\n✨ Transaction completed!`;
        } else {
            return `Error: Swap failed. No result returned from solver. 
SUGGESTION: The network might be congested or no solver is available for ${tokenIn.symbol}->${tokenOut.symbol}. Try again later or use 'near-tools' for standard swaps if applicable.`;
        }
    }
  }
}
```

### scripts/price-service.ts

```typescript
import axios from 'axios';

interface TokenPrice {
  usd: number;
}

interface PriceResponse {
  [key: string]: TokenPrice;
}

// Coingecko token IDs mapping
const COINGECKO_TOKEN_IDS: Record<string, string> = {
  'NEAR': 'near',
  'WNEAR': 'near',  // Wrapped NEAR maps to NEAR
  'WNear': 'near',
  'wNEAR': 'near',
  'USDC': 'usd-coin',
  'USDT': 'tether',
  'DAI': 'dai',
  'ETH': 'ethereum',
  'WETH': 'ethereum',
  'SOL': 'solana',
  'WSOL': 'solana',
  'wSOL': 'solana',
  'WBTC': 'wrapped-bitcoin',
  'BTC': 'bitcoin',
};

/**
 * Fetch prices from Coingecko API
 * @param tokenSymbols Array of token symbols (e.g., ['NEAR', 'USDC'])
 * @returns Map of token symbol to price in USD
 */
export async function getPrices(tokenSymbols: string[]): Promise<Map<string, number>> {
  try {
    // Map token symbols to Coingecko IDs
    const coingeckoIds: string[] = [];
    const symbolMap: Map<string, string> = new Map();

    for (const symbol of tokenSymbols) {
      const upperSymbol = symbol.toUpperCase();
      console.log(`[PriceService] Looking up token: ${upperSymbol}`);
      if (COINGECKO_TOKEN_IDS[upperSymbol]) {
        const coingeckoId = COINGECKO_TOKEN_IDS[upperSymbol];
        coingeckoIds.push(coingeckoId);
        symbolMap.set(coingeckoId, upperSymbol);
        console.log(`[PriceService] Mapped ${upperSymbol} -> ${coingeckoId}`);
      } else {
        console.log(`[PriceService] No Coingecko ID found for ${upperSymbol}`);
      }
    }

    if (coingeckoIds.length === 0) {
      console.log('[PriceService] No valid token IDs for Coingecko');
      return new Map();
    }

    // Fetch prices from Coingecko
    const response = await axios.get<PriceResponse>(
      `https://api.coingecko.com/api/v3/simple/price`,
      {
        params: {
          ids: coingeckoIds.join(','),
          vs_currencies: 'usd',
        },
        timeout: 10000,
      }
    );

    const data = response.data;
    const prices: Map<string, number> = new Map();

    for (const [coingeckoId, priceData] of Object.entries(data)) {
      const symbol = symbolMap.get(coingeckoId);
      if (symbol && priceData.usd) {
        prices.set(symbol, priceData.usd);
        console.log(`[PriceService] ${symbol}: $${priceData.usd}`);
      }
    }

    return prices;
  } catch (error: any) {
    console.error('[PriceService] Error fetching prices:', error.message);
    // Return empty map on error to not block execution
    return new Map();
  }
}

/**
 * Get price for a single token
 * @param tokenSymbol Token symbol (e.g., 'NEAR')
 * @returns Price in USD, or 0 if not found
 */
export async function getPrice(tokenSymbol: string): Promise<number> {
  const prices = await getPrices([tokenSymbol]);
  return prices.get(tokenSymbol.toUpperCase()) || 0;
}

/**
 * Calculate USD value of an amount
 * @param tokenSymbol Token symbol (e.g., 'NEAR')
 * @param amount Amount of tokens
 * @returns USD value
 */
export async function calculateUSDValue(
  tokenSymbol: string,
  amount: string
): Promise<number> {
  const price = await getPrice(tokenSymbol);
  const amountNum = parseFloat(amount);
  return price * amountNum;
}

/**
 * Check if amount meets minimum USD value
 * @param tokenSymbol Token symbol (e.g., 'NEAR')
 * @param amount Amount of tokens
 * @param minimumUSD Minimum USD value (default $0.2)
 * @returns Object with check result and details
 */
export async function checkMinimumUSDValue(
  tokenSymbol: string,
  amount: string,
  minimumUSD: number = 0.2
): Promise<{ valid: boolean; usdValue: number; minimumUSD: number }> {
  const usdValue = await calculateUSDValue(tokenSymbol, amount);
  return {
    valid: usdValue >= minimumUSD,
    usdValue,
    minimumUSD,
  };
}
```

### scripts/test_intent.ts

```typescript

import { executeIntent } from '../index';
import * as dotenv from 'dotenv';
dotenv.config();

// Mock env vars for testing if not present
// Mock env vars for testing if not present
if (!process.env.NEAR_ACCOUNT_ID) {
    process.env.NEAR_ACCOUNT_ID = "justatestwallet1.near";
}
if (!process.env.NEAR_PRIVATE_KEY) {
    process.env.NEAR_PRIVATE_KEY = "ed25519:5ojctFUi161WBkBFinDit2ZTYC4ksekTeWT2oZVyCofHAzb6iTniuP13xq9voxhZCsRXfwpTwSHSiNJBBFAgW5zi";
}


async function runTest() {
    console.log("Testing Intent Execution on MAINNET...");
    
    // Test 1: Real Swap (Small amount)
    try {
        const result = await executeIntent({
            assetIn: "NEAR",
            assetOut: "base:USDC",
            amount: "0.3", // Fits in 0.36 balance, > 0.15 USDC value
            recipient: "0x30FE694284a082a5D1adfF6D25C0B9B6bF61F77D"
        });
        
        console.log("Result:", result);
    } catch (error) {
        console.error("Test Failed with Error:", error);
    }
}

runTest();
```

### tsconfig.json

```json
{
  "compilerOptions": {
    "target": "es2020",
    "module": "commonjs",
    "moduleResolution": "node",
    "esModuleInterop": true,
    "skipLibCheck": true,
    "forceConsistentCasingInFileNames": true,
    "outDir": "./dist",
    "rootDir": "./"
  },
  "ts-node": {
    "esm": false
  }
}
```

