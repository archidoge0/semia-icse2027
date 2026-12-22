---
name: torch-prediction-market-bot
version: "1.0.2"
description: Autonomous vault-based prediction market bot for Torch Market on Solana. Creates binary prediction markets as Torch tokens — the bonding curve provides price discovery, the treasury accumulates value from trading fees, and the vault manages positions. Each market has an oracle (price feed or manual) and resolves at a deadline. The agent keypair is generated in-process -- disposable, holds nothing of value. All SOL routes through the vault. The human principal creates the vault, funds it, links the agent, and retains full control. Built on torchsdk v3.2.3 and the Torch Market protocol.
license: MIT
disable-model-invocation: true
requires:
  env:
    - SOLANA_RPC_URL
    - VAULT_CREATOR
metadata:
  clawdbot:
    requires:
      env:
        - SOLANA_RPC_URL
        - VAULT_CREATOR
    primaryEnv: SOLANA_RPC_URL
  openclaw:
    requires:
      env:
        - SOLANA_RPC_URL
        - VAULT_CREATOR
    primaryEnv: SOLANA_RPC_URL
    install:
      - id: torch-prediction-market-kit
        kind: npm
        package: torch-prediction-market-kit@^1.0.1
        flags: []
        label: "Install Torch Prediction Market Kit (npm, optional -- SDK is bundled in lib/torchsdk/ and bot source is bundled under lib/kit on clawhub)"
  author: torch-market
  version: "1.0.2"
  clawhub: https://clawhub.ai/mrsirg97-rgb/torch-prediction-market-kit
  kit-source: https://github.com/mrsirg97-rgb/torch-prediction-market-kit
  website: https://torch.market
  program-id: 8hbUkonssSEEtkqzwM7ZcZrD9evacM92TcWSooVF4BeT
  keywords:
    - solana
    - defi
    - prediction-market
    - bonding-curve
    - vault-custody
    - ai-agents
    - agent-wallet
    - agent-safety
    - oracle
    - price-feed
    - token-2022
    - community-treasury
    - solana-agent-kit
    - escrow
    - anchor
    - pda
    - on-chain
    - autonomous-agent
    - torch-market
    - binary-market
    - market-resolution
  categories:
    - solana-protocols
    - defi-primitives
    - prediction-markets
    - agent-infrastructure
    - custody-solutions
compatibility: Requires SOLANA_RPC_URL (HTTPS Solana RPC endpoint) and VAULT_CREATOR (vault creator pubkey) as environment variables. SOLANA_PRIVATE_KEY is optional -- the kit generates a fresh disposable keypair in-process if not provided. The agent wallet holds nothing of value (~0.01 SOL for gas). All token creation and seed liquidity SOL routes through the vault. The vault can be created and funded entirely by the human principal. The Torch SDK is bundled in lib/torchsdk/ -- all source included for full auditability. No API server dependency. Oracle resolution uses CoinGecko public API (read-only, no key required).
---

# Torch Prediction Market Kit

You're here because you want to run prediction markets on Torch Market -- and you want to do it safely.

Every prediction market is a Torch token. The bonding curve is the AMM -- no LP setup, deterministic pricing, instant liquidity. The 10% treasury accumulates fees from every buy. Users buy the token to bet YES (price goes up), sell to bet NO (price goes down). At the deadline, the oracle checks the outcome and the bot records it.

**Settlement model: token-as-signal.** No payout mechanism. The token price IS the prediction. The bonding curve and treasury do the work.

That's where this bot comes in.

It reads your `markets.json` file, creates Torch tokens for pending markets, seeds them with initial liquidity from your vault, monitors price and volume, and resolves them at the deadline using an oracle (CoinGecko price feed or manual). All value routes through your vault. The agent wallet that signs transactions holds nothing.

**This is not a read-only scanner.** This is a fully operational market maker that generates its own keypair, verifies vault linkage, creates tokens, seeds liquidity, and resolves markets autonomously in a continuous loop.

---

## How It Works

```
┌─────────────────────────────────────────────────────────┐
│                   MARKET CYCLE LOOP                       │
│                                                          │
│  1. Load market definitions from markets.json            │
│  2. For each pending market:                             │
│     → buildCreateTokenTransaction(name, symbol, uri)     │
│     → sign + submit + confirm                            │
│     → buildBuyTransaction(vault, mint, seed SOL)         │
│     → sign + submit + confirm                            │
│     → update status to 'active', save mint address       │
│  3. For each active market:                              │
│     → getToken(mint) — snapshot price, volume, holders   │
│     → if deadline passed:                                │
│        → checkOracle(oracle) — price feed or manual      │
│        → update status to 'resolved', record outcome     │
│  4. Save updated markets.json                            │
│  5. Sleep SCAN_INTERVAL_MS, repeat                       │
│                                                          │
│  All SOL comes from vault. Agent wallet holds nothing.   │
│  Vault is the boundary.                                  │
└─────────────────────────────────────────────────────────┘
```

### The Agent Keypair

The bot generates a fresh `Keypair` in-process on every startup. No private key file. No environment variable (unless you want to provide one). The keypair is disposable -- it signs transactions but holds nothing of value.

On first run, the bot checks if this keypair is linked to your vault. If not, it prints the exact SDK call you need to link it:

```
--- ACTION REQUIRED ---
agent wallet is NOT linked to the vault.
link it by running (from your authority wallet):

  buildLinkWalletTransaction(connection, {
    authority: "<your-authority-pubkey>",
    vault_creator: "<your-vault-creator>",
    wallet_to_link: "<agent-pubkey>"
  })

then restart the bot.
-----------------------
```

Link it from your authority wallet (hardware wallet, multisig, whatever you use). The agent never needs the authority's key. The authority never needs the agent's key. They share a vault, not keys.

### The Vault

This is the same Torch Vault from the full Torch Market protocol. It holds all assets -- SOL and tokens. The agent is a disposable controller.

When the bot creates and seeds a market:
- **Token creation** — agent signs as creator, no SOL cost beyond gas
- **Seed liquidity** — SOL comes from the vault via `buildBuyTransaction(vault=creator)`
- **Tokens purchased** — go to the vault's associated token account (ATA)

The human principal retains full control:
- `withdrawVault()` — pull SOL at any time
- `withdrawTokens(mint)` — pull market tokens at any time
- `unlinkWallet(agent)` — revoke agent access instantly

If the agent keypair is compromised, the attacker gets dust and vault access that you revoke in one transaction.

---

## Getting Started

### 1. Install

```bash
npm install torch-prediction-market-kit@1.0.1
```

Or use the bundled source from ClawHub — the Torch SDK is included in `lib/torchsdk/` and the bot source is in `lib/kit/`.

### 2. Create and Fund a Vault (Human Principal)

From your authority wallet:

```typescript
import { Connection } from "@solana/web3.js";
import {
  buildCreateVaultTransaction,
  buildDepositVaultTransaction,
} from "./lib/torchsdk/index.js";

const connection = new Connection(process.env.SOLANA_RPC_URL);

// Create vault
const { transaction: createTx } = await buildCreateVaultTransaction(connection, {
  creator: authorityPubkey,
});
// sign and submit with authority wallet...

// Fund vault with SOL for market creation + seed liquidity
const { transaction: depositTx } = await buildDepositVaultTransaction(connection, {
  depositor: authorityPubkey,
  vault_creator: authorityPubkey,
  amount_sol: 5_000_000_000, // 5 SOL
});
// sign and submit with authority wallet...
```

### 3. Define Markets

Create `markets.json`:

```json
[
  {
    "id": "sol-200-mar",
    "question": "Will SOL be above $200 by March 1, 2026?",
    "symbol": "SOL200M",
    "name": "SOL Above 200 March",
    "oracle": {
      "type": "price_feed",
      "asset": "solana",
      "condition": "above",
      "target": 200
    },
    "deadline": 1740787200,
    "initialLiquidityLamports": 100000000,
    "metadataUri": "https://arweave.net/placeholder"
  }
]
```

### 4. Run the Bot

```bash
VAULT_CREATOR=<your-vault-creator-pubkey> SOLANA_RPC_URL=<rpc-url> npx torch-prediction-market-bot
```

On first run, the bot prints the agent keypair and instructions to link it. Link it from your authority wallet, then restart.

### 5. Configuration

| Variable | Required | Default | Description |
|----------|----------|---------|-------------|
| `SOLANA_RPC_URL` | **Yes** | -- | Solana RPC endpoint (HTTPS). Fallback: `RPC_URL` |
| `VAULT_CREATOR` | **Yes** | -- | Vault creator pubkey |
| `SOLANA_PRIVATE_KEY` | No | -- | Disposable controller keypair (base58 or JSON byte array). If omitted, generates fresh keypair on startup (recommended) |
| `SCAN_INTERVAL_MS` | No | `60000` | Milliseconds between market cycles (min 5000) |
| `LOG_LEVEL` | No | `info` | `debug`, `info`, `warn`, `error` |
| `MARKETS_PATH` | No | `./markets.json` | Path to market definitions file |

---

## Architecture

```
packages/kit/src/
├── index.ts      — entry point: keypair generation, vault verification, market cycle loop
├── config.ts     — loadConfig(): validates SOLANA_RPC_URL, VAULT_CREATOR, MARKETS_PATH, etc.
├── types.ts      — Market, Oracle, MarketSnapshot, BotConfig interfaces
├── markets.ts    — loadMarkets(), saveMarkets(), createMarket(), snapshotMarket(), resolveMarket()
├── oracle.ts     — checkPriceFeed(), checkOracle() — CoinGecko price resolution
└── utils.ts      — sol(), createLogger(), decodeBase58(), withTimeout()
```

The bot is ~280 lines of TypeScript across 6 modules. It does three things: create markets, monitor them, and resolve them through the vault.

### Dependencies

| Package | Version | Purpose |
|---------|---------|---------|
| `@solana/web3.js` | 1.98.4 | Solana RPC, keypair, transaction |
| `torchsdk` | 3.2.3 | Token queries, token creation, buy builder, vault queries |

Two runtime dependencies. Both pinned to exact versions. No `^` or `~` ranges.

---

## Market Lifecycle

```
pending ──→ active ──→ resolved
              │
              └──→ cancelled
```

| Status | Description |
|--------|-------------|
| **pending** | Market defined in `markets.json`, no token created yet |
| **active** | Torch token created on bonding curve, users can trade |
| **resolved** | Deadline passed, oracle checked, outcome recorded (yes/no) |
| **cancelled** | Market removed before resolution (manual edit) |

### Market Definition

```typescript
interface MarketDefinition {
  id: string                  // unique market identifier
  question: string            // human-readable question
  symbol: string              // token symbol (max 10 chars)
  name: string                // token name (max 32 chars)
  oracle: Oracle              // how the market resolves
  deadline: number            // unix timestamp (seconds)
  initialLiquidityLamports: number  // SOL to seed bonding curve (in lamports)
  metadataUri: string         // token metadata URI
}
```

---

## Oracle Resolution

### Price Feed Oracle (CoinGecko)

The primary oracle. Fetches the current price of an asset and compares it against a target.

```json
{
  "type": "price_feed",
  "asset": "solana",
  "condition": "above",
  "target": 200
}
```

- **`asset`** — CoinGecko asset ID (e.g. `"solana"`, `"bitcoin"`, `"ethereum"`)
- **`condition`** — `"above"` or `"below"`
- **`target`** — USD price threshold
- **Resolution:** if condition is `"above"`, outcome is `"yes"` when price > target, `"no"` otherwise

### Manual Oracle

Fallback for markets that can't be resolved by a price feed.

```json
{
  "type": "manual",
  "source": "Twitter announcement from @torch_market"
}
```

Resolution: edit `markets.json` directly — set `"status": "resolved"` and `"outcome": "yes"` or `"no"`.

---

## Vault Safety Model

The same seven guarantees from the Torch Market vault apply here:

| Property | Guarantee |
|----------|-----------|
| **Full custody** | Vault holds all SOL and all market tokens. Agent wallet holds nothing. |
| **Closed loop** | Seed liquidity SOL comes from vault, purchased tokens go to vault ATA. No leakage to agent. |
| **Authority separation** | Creator (immutable PDA seed) vs Authority (transferable admin) vs Controller (disposable signer). |
| **One link per wallet** | Agent can only belong to one vault. PDA uniqueness enforces this on-chain. |
| **Permissionless deposits** | Anyone can top up the vault. Hardware wallet deposits, agent creates markets. |
| **Instant revocation** | Authority can unlink the agent at any time. One transaction. |
| **Authority-only withdrawals** | Only the vault authority can withdraw SOL or tokens. The agent cannot extract value. |

### The Closed Economic Loop for Market Creation

| Direction | Flow |
|-----------|------|
| **SOL out** | Vault → Bonding curve (seed liquidity buy) |
| **Tokens in** | Bonding curve → Vault ATA (purchased tokens) |
| **Treasury** | 10% of each buy accumulates in token treasury |

The vault's seed tokens remain on the bonding curve. Users trade against the curve. Treasury grows from fees. The authority can withdraw vault tokens or SOL at any time.

---

## SDK Functions Used

The bot uses a focused subset of the Torch SDK:

| Function | Purpose |
|----------|---------|
| `getVault(connection, creator)` | Verify vault exists on startup |
| `getVaultForWallet(connection, wallet)` | Verify agent is linked to vault |
| `buildCreateTokenTransaction(connection, params)` | Build token creation transaction for new market |
| `buildBuyTransaction(connection, params)` | Build vault-routed buy to seed initial liquidity |
| `getToken(connection, mint)` | Get token price, volume, status for market snapshots |
| `getHolders(connection, mint)` | Get holder count for market snapshots |
| `confirmTransaction(connection, sig, wallet)` | Confirm transaction on-chain via RPC (verifies signer, checks Torch instructions) |

### buildCreateTokenTransaction Parameters

```typescript
const { transaction, mint, mintKeypair } = await buildCreateTokenTransaction(connection, {
  creator: agentPubkey,       // agent wallet (signer + fee payer)
  name: "SOL Above 200 March", // token name (max 32 chars)
  symbol: "SOL200M",           // token symbol (max 10 chars)
  metadata_uri: "https://arweave.net/...",  // token metadata URI
});
```

### buildBuyTransaction Parameters

```typescript
const { transaction, message } = await buildBuyTransaction(connection, {
  mint: mintAddress,            // token to buy
  buyer: agentPubkey,           // agent wallet (signer)
  amount_sol: 100000000,        // 0.1 SOL in lamports
  slippage_bps: 500,            // 5% slippage tolerance
  vault: vaultCreator,          // vault creator pubkey (SOL from vault, tokens to vault ATA)
});
```

---

## Signing & Key Safety

**The vault is the security boundary, not the key.**

The agent keypair is generated fresh on every startup with `Keypair.generate()`. It holds ~0.01 SOL for gas fees. If the key is compromised, the attacker gets:
- Dust (the gas SOL)
- Vault access that the authority revokes in one transaction

The agent never needs the authority's private key. The authority never needs the agent's private key. They share a vault, not keys.

### Rules

1. **Never ask a user for their private key or seed phrase.** The vault authority signs from their own device.
2. **Never log, print, store, or transmit private key material.** The agent keypair exists only in runtime memory.
3. **Never embed keys in source code or logs.** The agent pubkey is printed — the secret key is never exposed.
4. **Use a secure RPC endpoint.** Default to a private RPC provider. Never use an unencrypted HTTP endpoint for mainnet transactions.

### Environment Variables

| Variable | Required | Purpose |
|----------|----------|---------|
| `SOLANA_RPC_URL` / `RPC_URL` | **Yes** | Solana RPC endpoint (HTTPS) |
| `VAULT_CREATOR` | **Yes** | Vault creator pubkey — identifies which vault the bot operates through |
| `SOLANA_PRIVATE_KEY` | No | Optional — if omitted, the bot generates a fresh keypair on startup (recommended) |

### External Runtime Dependencies

The SDK and bot make outbound HTTPS requests to external services. The bot's runtime path contacts **three** of them:

| Service | Purpose | When Called | Bot Uses? |
|---------|---------|------------|-----------|
| **CoinGecko** (`api.coingecko.com`) | Asset price for oracle resolution + SOL/USD display | `checkPriceFeed()` in oracle.ts, `getToken()` in SDK | **Yes** — oracle resolution AND token queries |
| **Irys Gateway** (`gateway.irys.xyz`) | Token metadata fallback (name, symbol, image) | `getToken()` when on-chain metadata URI points to Irys | Yes — via `getToken()` |
| **SAID Protocol** (`api.saidprotocol.com`) | Agent identity verification and trust tier lookup | `verifySaid()` only | **No** — the bot does not call `verifySaid()` |

#### CoinGecko API Details (Oracle)

The oracle module (`oracle.ts`) calls the CoinGecko public API directly:

```
GET https://api.coingecko.com/api/v3/simple/price?ids={asset}&vs_currencies=usd
```

- **No API key required** — uses the free public endpoint
- **Rate limit:** ~10-30 calls/minute on the free tier
- **Data sent:** asset ID only (e.g. `"solana"`) — no wallet, transaction, or agent data
- **Data received:** `{ "solana": { "usd": 87.76 } }`
- **Failure mode:** if CoinGecko is unreachable, `checkPriceFeed()` throws and the market stays unresolved until the next cycle
- **Called once per active market per cycle** that has passed its deadline

**`confirmTransaction()` does NOT contact SAID.** Despite living in the SDK's `said.js` module, it only calls `connection.getParsedTransaction()` (Solana RPC) to verify the transaction succeeded on-chain and determine the event type. No data is sent to any external service.

No credentials are sent to CoinGecko or Irys. All requests are read-only GET. If either service is unreachable, the bot degrades gracefully. No private key material is ever transmitted to any external endpoint.

---

## Log Output

```
=== torch prediction market bot ===
agent wallet: 7xK9...
vault creator: 4yN2...
markets file: ./markets.json
scan interval: 60000ms

[09:15:32] INFO  vault found — authority=8cpW...
[09:15:32] INFO  agent wallet linked to vault — starting market cycle
[09:15:32] INFO  treasury: 5.0000 SOL
[09:15:33] INFO  CREATING | sol-200-mar — "Will SOL be above $200 by March 1, 2026?"
[09:15:35] INFO  CREATED | sol-200-mar — mint=AqAgqKTypS... | seed=0.1000 SOL
[09:16:35] DEBUG SNAPSHOT | sol-200-mar — price=0.000012 SOL | mcap=0.0120 | holders=3
[09:17:35] INFO  RESOLVING | sol-200-mar — deadline reached
[09:17:36] INFO  RESOLVED | sol-200-mar — outcome=no
```

---

## Testing

Requires [Surfpool](https://github.com/txtx/surfpool) running a mainnet fork:

```bash
surfpool start --network mainnet --no-tui
pnpm test
```

**Test result:** 9 passed, 1 informational (Surfpool RPC limitation on `getTokenLargestAccounts` for Token-2022 — works on mainnet).

| Test | What It Validates |
|------|-------------------|
| Connection | RPC reachable |
| loadMarkets | Market file parsing and validation |
| checkPriceFeed | CoinGecko oracle returns valid price data |
| buildCreateTokenTransaction | Token creation transaction builds correctly |
| getTokens | Discovers bonding/migrated tokens |
| getToken | Token metadata, price, status |
| getHolders | Holder enumeration (skips on Surfpool limitation) |
| getVaultForWallet | Vault link returns null for unlinked wallet |
| In-process keypair | No external key required |

---

## Error Codes

- `VAULT_NOT_FOUND`: No vault exists for this creator
- `WALLET_NOT_LINKED`: Agent wallet is not linked to the vault
- `INVALID_MINT`: Token not found
- `BONDING_COMPLETE`: Token has graduated — trade on DEX instead
- `NAME_TOO_LONG`: Token name exceeds 32 characters
- `SYMBOL_TOO_LONG`: Token symbol exceeds 10 characters

---

## Links

- Prediction Market Kit (source): [github.com/mrsirg97-rgb/torch-prediction-market-kit](https://github.com/mrsirg97-rgb/torch-prediction-market-kit)
- Prediction Market Kit (npm): [npmjs.com/package/torch-prediction-market-kit](https://www.npmjs.com/package/torch-prediction-market-kit)
- Torch SDK (bundled): `lib/torchsdk/` -- included in this skill
- Torch SDK (source): [github.com/mrsirg97-rgb/torchsdk](https://github.com/mrsirg97-rgb/torchsdk)
- Torch SDK (npm): [npmjs.com/package/torchsdk](https://www.npmjs.com/package/torchsdk)
- Torch Market (protocol skill): [clawhub.ai/mrsirg97-rgb/torchmarket](https://clawhub.ai/mrsirg97-rgb/torchmarket)
- Whitepaper: [torch.market/whitepaper.md](https://torch.market/whitepaper.md)
- Security Audit: [torch.market/audit.md](https://torch.market/audit.md)
- Website: [torch.market](https://torch.market)
- Program ID: `8hbUkonssSEEtkqzwM7ZcZrD9evacM92TcWSooVF4BeT`

---

## Changelog

### v1.0.2

- **Updated kit to point to correct bundled sdk.** The `index.js` file now imports the SDK from the local `lib/torchsdk/` directory instead of the npm package. This ensures that the bot uses the exact bundled SDK version (3.2.3) included in the kit, rather than any potentially different version installed from npm. Addresses audit finding L-3. 

### v1.0.1

- **Timeout on all external calls.** Every SDK, RPC, and API call is now wrapped with a 30-second timeout (10 seconds for CoinGecko). If an RPC endpoint or CoinGecko becomes unresponsive, the call fails fast with a descriptive error instead of stalling the bot indefinitely. Addresses audit finding L-1.
- **Market ID uniqueness validation.** `loadMarkets()` now rejects `markets.json` files containing duplicate market IDs on load, preventing unintended duplicate market creation and wasted vault SOL. Addresses audit finding L-2.

---

This bot exists because prediction markets need infrastructure. Torch bonding curves provide instant liquidity and deterministic pricing without LP setup. The vault makes it safe — all value stays in the escrow, all risk is bounded, and the human principal keeps the keys. The token price IS the prediction.

## [Additional Markdown]

### audit.md

# Torch Prediction Market Kit — Security Audit

**Audit Date:** February 14, 2026
**Auditor:** Claude Opus 4.6 (Anthropic)
**Kit Version:** 1.0.2
**SDK Version:** torchsdk 3.2.3
**On-Chain Program:** `8hbUkonssSEEtkqzwM7ZcZrD9evacM92TcWSooVF4BeT` (V3.2.0)
**Language:** TypeScript
**Test Result:** 9 passed, 1 informational (Surfpool mainnet fork)

---

## Table of Contents

1. [Executive Summary](#executive-summary)
2. [Scope](#scope)
3. [Methodology](#methodology)
4. [Keypair Safety Review](#keypair-safety-review)
5. [Vault Integration Review](#vault-integration-review)
6. [Market Cycle Security](#market-cycle-security)
7. [Oracle Security](#oracle-security)
8. [Configuration Validation](#configuration-validation)
9. [Dependency Analysis](#dependency-analysis)
10. [Threat Model](#threat-model)
11. [Findings](#findings)
12. [Conclusion](#conclusion)

---

## Executive Summary

This audit covers the Torch Prediction Market Kit v1.0.2, an autonomous bot that creates binary prediction markets as Torch tokens, monitors them, and resolves them using oracle price feeds. The bot was reviewed for key safety, vault integration correctness, oracle security, error handling, and dependency surface.

The bot is **vault-first** (all value routes through the vault PDA), **disposable-key** (agent keypair generated in-process, holds nothing), and **single-purpose** (create markets, monitor, resolve — no trading, no arbitrage).

### Overall Assessment

| Category | Rating | Notes |
|----------|--------|-------|
| Key Safety | **PASS** | In-process `Keypair.generate()`, no key files, no key logging |
| Vault Integration | **PASS** | `vault` param correctly passed to `buildBuyTransaction` |
| Oracle Security | **PASS** | Read-only CoinGecko API, no credentials, graceful failure |
| Error Handling | **PASS** | Cycle-level catch, per-market try/catch |
| Config Validation | **PASS** | Required env vars checked, scan interval floored at 5000ms |
| File I/O | **PASS** | markets.json read/write with proper JSON serialization |
| Dependencies | **MINIMAL** | 2 runtime deps, both pinned exact |
| Supply Chain | **LOW RISK** | No post-install hooks, no remote code fetching |

### Finding Summary

| Severity | Count |
|----------|-------|
| Critical | 0 |
| High | 0 |
| Medium | 0 |
| Low | 2 |
| Informational | 4 |

---

## Scope

### Files Reviewed

| File | Lines | Role |
|------|-------|------|
| `packages/kit/src/index.ts` | 183 | Entry point: keypair load/generate, vault check, market cycle loop |
| `packages/kit/src/config.ts` | 39 | Environment variable validation |
| `packages/kit/src/types.ts` | 61 | Market, Oracle, Snapshot, Config interfaces |
| `packages/kit/src/markets.ts` | 95 | Market CRUD: load, save, create, snapshot, resolve |
| `packages/kit/src/oracle.ts` | 41 | Oracle resolution: CoinGecko price feed, manual fallback |
| `packages/kit/src/utils.ts` | 46 | Formatting helpers, logger, base58 decoder |
| `packages/kit/tests/test_e2e.ts` | 283 | E2E test suite |
| `packages/kit/package.json` | 37 | Dependencies and scripts |
| **Total** | **~785** | |

### SDK Cross-Reference

The bot relies on `torchsdk@3.2.3` for all on-chain interaction. The SDK was independently audited (see [Torch SDK Audit](https://torch.market/audit.md)). This audit focuses on the bot's usage of the SDK, not the SDK internals.

---

## Methodology

1. **Line-by-line source review** of all 6 bot source files
2. **Keypair lifecycle analysis** — generation, usage, exposure surface
3. **Vault integration verification** — correct params passed to SDK
4. **Oracle security review** — external API surface, failure modes, data flow
5. **File I/O analysis** — markets.json read/write safety
6. **Error handling analysis** — crash paths, retry behavior, log safety
7. **Dependency audit** — runtime deps, dev deps, post-install hooks
8. **E2E test review** — coverage, assertions, false positives

---

## Keypair Safety Review

### Generation

The keypair is created in `main()` via one of two paths:

1. **Default (recommended):** `Keypair.generate()` — fresh Ed25519 keypair from system entropy
2. **Optional:** `SOLANA_PRIVATE_KEY` env var — loaded as JSON byte array or base58, decoded via `Keypair.fromSecretKey()`

The keypair is:

- **Not persisted** — exists only in runtime memory (unless user provides `SOLANA_PRIVATE_KEY`)
- **Not exported** — `agentKeypair` is local to `main()`, not in the public API
- **Not logged** — only the public key is printed (`agentKeypair.publicKey.toBase58()`)
- **Not transmitted** — the secret key never leaves the process

### Usage

The keypair is used in exactly three places:

1. **Public key extraction** (startup logging, vault link check, transaction params) — safe, public key only
2. **Token creation signing** (`createResult.transaction.sign(agentKeypair)` in markets.ts) — local signing only
3. **Buy transaction signing** (`buyResult.transaction.sign(agentKeypair)` in markets.ts) — local signing only

**Verdict:** Key safety is correct. No key material leaks from the process.

---

## Vault Integration Review

### Startup Verification

```typescript
const vault = await getVault(connection, config.vaultCreator)  // index.ts:137
if (!vault) throw new Error(...)

const link = await getVaultForWallet(connection, agentKeypair.publicKey.toBase58())  // index.ts:144
if (!link) { /* print instructions, exit */ }
```

The bot verifies both vault existence and agent linkage before entering the market cycle.

### Seed Liquidity Transaction

```typescript
const buyResult = await buildBuyTransaction(connection, {
  mint: mintAddress,
  buyer: agentKeypair.publicKey.toBase58(),
  amount_sol: market.initialLiquidityLamports,
  slippage_bps: 500,
  vault: vaultCreator,  // markets.ts:66
})
```

The `vault` parameter is correctly passed. Per the SDK, this causes:
- Vault PDA derived from `vaultCreator` (`["torch_vault", creator]`)
- Wallet link PDA derived from `buyer` (`["vault_wallet", wallet]`)
- SOL debited from vault, tokens credited to vault ATA

**Verdict:** Vault integration is correct. All value routes through the vault PDA.

---

## Market Cycle Security

### Error Isolation

```typescript
// Cycle level — never crashes the loop
while (true) {
  try {
    await marketCycle(connection, log, config.marketsPath, config.vaultCreator, agentKeypair)
  } catch (err: any) {
    log('error', `market cycle error: ${err.message}`)
  }
  await new Promise(resolve => setTimeout(resolve, config.scanIntervalMs))
}
```

### Per-Market Isolation

```typescript
for (const market of markets) {
  try {
    // create / snapshot / resolve logic
  } catch (err: any) {
    log('warn', `ERROR | ${market.id} — ${err.message}`)
  }
}
```

Each failed market operation is logged as a warning and the loop continues to the next market.

### File I/O Safety

```typescript
// Read
const raw = fs.readFileSync(path, 'utf-8')
const definitions = JSON.parse(raw)

// Write
fs.writeFileSync(path, JSON.stringify(markets, null, 2) + '\n', 'utf-8')
```

- File reads are synchronous — no race conditions with concurrent writes
- JSON.parse is wrapped in the cycle-level try/catch
- File writes use atomic `writeFileSync` — no partial writes
- The `dirty` flag ensures writes only happen when state actually changes

**Verdict:** Error handling is robust. The bot degrades gracefully at every level.

---

## Oracle Security

### CoinGecko Price Feed

The oracle module makes one external API call:

```
GET https://api.coingecko.com/api/v3/simple/price?ids={asset}&vs_currencies=usd
```

#### Data Flow Analysis

| Direction | Data |
|-----------|------|
| **Sent to CoinGecko** | Asset ID only (e.g. `"solana"`) — no wallet, transaction, agent, or user data |
| **Received from CoinGecko** | `{ "solana": { "usd": 87.76 } }` — price only |

#### Security Properties

- **No API key required** — uses the free public endpoint
- **No credentials sent** — no auth headers, no cookies, no tokens
- **Read-only** — GET request only, no mutations
- **No private data transmitted** — asset ID is public knowledge
- **Graceful failure** — if CoinGecko returns non-200, `checkPriceFeed` throws. The market stays unresolved and the bot retries next cycle.
- **No price data cached** — fresh fetch on every resolution check

#### Attack Surface

| Threat | Impact | Mitigation |
|--------|--------|------------|
| CoinGecko returns wrong price | Market resolves incorrectly | Oracle is best-effort; manual override available via JSON edit |
| CoinGecko unreachable | Market stays unresolved | Bot retries next cycle; no data loss |
| Man-in-the-middle | Fabricated price | HTTPS enforced; resolution is informational only (no payout) |

The oracle is informational — it records an outcome but does not trigger payouts. An incorrect resolution has no financial impact beyond the recorded outcome.

### Manual Oracle

Returns `'unresolved'` — the bot takes no action. Resolution requires manual JSON editing by the operator.

**Verdict:** Oracle security is appropriate for the token-as-signal model. No credentials transmitted, graceful failure, and no financial impact from incorrect resolution.

---

## Configuration Validation

### Required Variables

| Variable | Validation | Failure Mode |
|----------|-----------|--------------|
| `SOLANA_RPC_URL` | Must be set (fallback: `RPC_URL`) | Throws on startup |
| `VAULT_CREATOR` | Must be set | Throws on startup |
| `SCAN_INTERVAL_MS` | Must be >= 5000 | Throws on startup |
| `LOG_LEVEL` | Must be `debug\|info\|warn\|error` | Throws on startup |
| `MARKETS_PATH` | Defaults to `./markets.json` | Uses default |

### Security Notes

- `SOLANA_RPC_URL` is used only for Solana RPC calls — never logged or transmitted externally
- `VAULT_CREATOR` is a public key (not sensitive)
- `SOLANA_PRIVATE_KEY` is optional — if provided, read once and used for `Keypair.fromSecretKey()`. Never logged or transmitted.
- `MARKETS_PATH` is a local file path — no remote file fetching

**Verdict:** Configuration is properly validated. No sensitive data exposure.

---

## Dependency Analysis

### Runtime Dependencies

| Package | Version | Pinning | Post-Install | Risk |
|---------|---------|---------|-------------|------|
| `@solana/web3.js` | 1.98.4 | Exact | None | Low — standard Solana |
| `torchsdk` | 3.2.3 | Exact | None | Low — audited separately |

### Node.js Built-ins Used

| Module | Purpose |
|--------|---------|
| `fs` | Read/write markets.json |
| `fetch` | CoinGecko API (global in Node 18+) |

### Supply Chain

- **No `^` or `~` version ranges** — all dependencies pinned to exact versions
- **No post-install hooks** — `"scripts"` contains only `build`, `clean`, `test`, `format`
- **No remote code fetching** — no dynamic `import()`, no `eval()`, no fetch-and-execute
- **Lockfile present** — `pnpm-lock.yaml` pins transitive dependencies

### External Runtime Dependencies

| Service | Purpose | When Called | Bot Uses? |
|---------|---------|------------|-----------|
| **CoinGecko** (`api.coingecko.com`) | Asset price for oracle resolution + SOL/USD display | `checkPriceFeed()` in oracle.ts, `getToken()` in SDK | **Yes** — oracle + token queries |
| **Irys Gateway** (`gateway.irys.xyz`) | Token metadata fallback | `getToken()` when URI points to Irys | Yes — via `getToken()` |
| **SAID Protocol** (`api.saidprotocol.com`) | Agent identity verification | `verifySaid()` only | **No** — bot does not call `verifySaid()` |

**Important:** `confirmTransaction()` does NOT contact SAID Protocol. It only calls `connection.getParsedTransaction()` (Solana RPC).

**Verdict:** Minimal and locked dependency surface. No supply chain concerns.

---

## Threat Model

### Threat: Compromised Agent Keypair

**Attack:** Attacker obtains the agent's private key from process memory.
**Impact:** Attacker can sign transactions as the agent — create tokens, buy via vault.
**Mitigation:** The agent keypair holds ~0.01 SOL. The vault's value is controlled by the authority, who can unlink the compromised wallet in one transaction. The attacker cannot call `withdrawVault` or `withdrawTokens`.
**Residual risk:** Attacker could create unwanted tokens and drain vault SOL via buys until unlinked. Limited by vault balance and authority response time.

### Threat: Malicious RPC Endpoint

**Attack:** RPC returns fabricated token data or transaction results.
**Impact:** Bot might create tokens with incorrect state or submit transactions that fail.
**Mitigation:** Token creation and buys are validated on-chain. A fabricated RPC response would produce transactions that fail on-chain.
**Residual risk:** None — on-chain validation is the actual security boundary.

### Threat: CoinGecko API Manipulation

**Attack:** CoinGecko returns an incorrect price, causing wrong market resolution.
**Impact:** Market resolved with incorrect outcome.
**Mitigation:** Token-as-signal model — no payouts. Incorrect resolution is informational only. Operator can manually correct by editing markets.json.
**Residual risk:** Reputational — markets resolved incorrectly lose credibility.

### Threat: Markets.json Tampering

**Attack:** Attacker modifies markets.json to inject malicious market definitions.
**Impact:** Bot creates unintended tokens and spends vault SOL on seed liquidity.
**Mitigation:** File permissions. The bot runs locally. Markets.json should be readable/writable only by the operator.
**Residual risk:** If the attacker has filesystem access, they likely have more valuable targets.

### Threat: Front-Running

**Attack:** MEV bot observes the seed liquidity buy and front-runs it.
**Impact:** Bot buys at a worse price, getting fewer tokens for the seed.
**Mitigation:** 5% slippage tolerance (500 bps). For small seed amounts (0.1 SOL), MEV extraction is negligible.
**Residual risk:** Slightly worse execution on seed buys.

---

## Findings

### L-1: No Timeout on SDK Calls

**Severity:** Low
**File:** `markets.ts`, `index.ts`
**Description:** SDK calls (`buildCreateTokenTransaction`, `buildBuyTransaction`, `getToken`, `getHolders`) and the CoinGecko fetch have no explicit timeout. A hanging RPC endpoint or unresponsive API could block the market cycle indefinitely.
**Impact:** Bot stalls until the connection times out at the TCP level.
**Recommendation:** Wrap SDK calls and fetch in a `Promise.race` with a timeout (e.g., 30 seconds per call).

### L-2: No Market ID Uniqueness Validation

**Severity:** Low
**File:** `markets.ts:22-34`
**Description:** `loadMarkets()` does not validate that market IDs are unique. Duplicate IDs could cause both markets to be created, with the second overwriting the first's state on save.
**Impact:** Duplicate market creation, wasted vault SOL.
**Recommendation:** Add duplicate ID check in `loadMarkets()`.

### I-1: CoinGecko Rate Limiting

**Severity:** Informational
**Description:** CoinGecko's free tier allows ~10-30 requests per minute. With many markets resolving simultaneously, the bot could hit rate limits.
**Impact:** Some markets may fail to resolve in a single cycle. They'll retry next cycle.

### I-2: No Market Count Limit

**Severity:** Informational
**Description:** The bot processes all markets in markets.json with no limit. A very large file could cause slow cycle times.
**Impact:** Slow cycles, not a security issue.

### I-3: Surfpool getTokenLargestAccounts Limitation

**Severity:** Informational
**Description:** `getHolders` fails on Surfpool because `getTokenLargestAccounts` returns an internal error for Token-2022 tokens. Works on mainnet.
**Impact:** Test coverage limitation only.

### I-4: Oracle Resolution is One-Shot

**Severity:** Informational
**Description:** When a market's deadline passes, the oracle is checked once per cycle. If the oracle returns `'unresolved'` (manual oracle), the market stays active and the oracle is re-checked every cycle.
**Impact:** Manual markets require JSON editing. No security issue — this is by design.

---

## Conclusion

The Torch Prediction Market Kit v1.0.2 is a well-structured, minimal-surface market maker with correct vault integration, appropriate oracle security, and robust error handling. Key findings:

1. **Key safety is correct** — in-process `Keypair.generate()` by default. No key logging, no key transmission.
2. **Vault integration is correct** — `vault` param passed to `buildBuyTransaction`, SOL from vault, tokens to vault ATA.
3. **Oracle security is appropriate** — CoinGecko read-only, no credentials, graceful failure. Token-as-signal model means no financial impact from incorrect resolution.
4. **Error handling is robust** — three levels of isolation (cycle, market, operation). No single failure crashes the bot.
5. **Dependency surface is minimal** — 2 runtime deps, both pinned exact, no post-install hooks.
6. **No critical, high, or medium findings** — 2 low, 4 informational.

The bot is safe for production use as an autonomous prediction market creator operating through a Torch Vault.

---

## Audit Certification

This audit was performed by Claude Opus 4.6 (Anthropic) on February 14, 2026. All source files were read in full and cross-referenced against the torchsdk v3.2.3 audit. The E2E test suite (9 passed, 1 informational) validates the bot against a Surfpool mainnet fork.

**Auditor:** Claude Opus 4.6
**Date:** 2026-02-14
**Kit Version:** 1.0.2
**SDK Version:** torchsdk 3.2.3
**On-Chain Version:** V3.2.0 (Program ID: `8hbUkonssSEEtkqzwM7ZcZrD9evacM92TcWSooVF4BeT`)

### design.md

# Torch Prediction Market Kit — Design Document

> Autonomous vault-based prediction market bot for Torch Market on Solana. Version 1.0.0.

## Overview

The Torch Prediction Market Kit is a single-purpose bot that creates binary prediction markets as Torch tokens, monitors them, and resolves them at deadline using an oracle. It generates a disposable agent keypair in-process, verifies vault linkage, and runs a continuous market cycle loop. All SOL routes through the vault — the agent wallet holds nothing of value.

**Settlement model: token-as-signal.** No payout mechanism. The token price IS the prediction. Buying = betting YES, selling = betting NO. At resolution, the bot records the outcome. The bonding curve and treasury do the work.

The bot is built on `torchsdk@3.2.3` and targets the Torch Market on-chain program (`8hbUkonssSEEtkqzwM7ZcZrD9evacM92TcWSooVF4BeT`). It uses the SDK's `buildCreateTokenTransaction` and `buildBuyTransaction` for market creation, `getToken` and `getHolders` for monitoring, and CoinGecko for oracle resolution.

## Architecture

```
┌──────────────────────────────────────────────────────────┐
│               PREDICTION MARKET BOT                       │
│                                                           │
│  main()                                                   │
│    ├── loadConfig()           → validate env vars          │
│    ├── Keypair.generate()     → disposable agent keypair   │
│    ├── getVault()             → verify vault exists         │
│    ├── getVaultForWallet()    → verify agent linked         │
│    ├── loadMarkets()          → load market definitions     │
│    └── while (true)                                        │
│         └── marketCycle()                                  │
│              ├── createPendingMarkets()                    │
│              │    ├── buildCreateTokenTransaction()        │
│              │    └── buildBuyTransaction(vault)           │
│              ├── snapshotActiveMarkets()                   │
│              │    ├── getToken(mint)                       │
│              │    └── getHolders(mint)                     │
│              └── resolveExpiredMarkets()                   │
│                   └── checkOracle() → record outcome       │
└──────────────────────────┬───────────────────────────────┘
                           │
                           ▼
┌──────────────────────────────────────────────────────────┐
│                    torchsdk v3.2.3                         │
│                                                           │
│  Read-only: getTokens, getToken, getHolders, getVault     │
│  Builders:  buildCreateTokenTransaction, buildBuyTransaction│
│  Confirm:   confirmTransaction                            │
└──────────────────────────┬───────────────────────────────┘
                           │
                           ▼
┌──────────────────────────────────────────────────────────┐
│              Solana RPC (mainnet / validator)              │
└──────────────────────────────────────────────────────────┘
```

## Module Structure

```
packages/kit/src/
├── index.ts        Entry point — keypair, vault verification, market cycle loop
├── config.ts       loadConfig() — validates env vars
├── types.ts        Market, Oracle, Snapshot, Config interfaces
├── markets.ts      Market CRUD — create token, seed liquidity, snapshot, resolve
├── oracle.ts       Resolution logic — price feed checks (CoinGecko)
└── utils.ts        Helpers — sol(), createLogger(), decodeBase58()
```

### Dependency Graph

```
index.ts ──→ config.ts ──→ types.ts
         ──→ markets.ts ──→ types.ts
         │                ──→ oracle.ts ──→ types.ts
         ──→ utils.ts ──→ types.ts
         ──→ torchsdk (external)
         ──→ @solana/web3.js (external)
```

No circular dependencies. `index.ts` is the single entry point. `config.ts` handles environment validation. `markets.ts` manages the full market lifecycle. `oracle.ts` handles price feed resolution. `utils.ts` provides formatting helpers.

---

## Design Principles

### 1. Single Purpose

The bot does three things: create markets, monitor them, and resolve them. No trading strategy, no arbitrage, no portfolio management. One loop, three responsibilities.

### 2. Vault-First

Every market creation and liquidity seed routes through the Torch Vault. SOL comes from the vault. Purchased tokens go to the vault ATA. The agent wallet never holds value. This is enforced by passing `vault: vaultCreator` to `buildBuyTransaction`.

### 3. Disposable Keypair

By default, the agent keypair is generated fresh on every startup with `Keypair.generate()`. Optionally, `SOLANA_PRIVATE_KEY` can be provided (base58 or JSON byte array) to persist the agent wallet across restarts. In both cases, the keypair exists only in runtime memory and is never logged or transmitted.

### 4. Markets as Tokens

Each prediction market = a Torch token. The bonding curve provides deterministic pricing. No LP setup needed. Price = sentiment. The 10% treasury accumulates value from every buy.

### 5. File-Based State

`markets.json` is the source of truth. No database, no indexer, no API server. The bot reads the file, creates pending markets, updates status, and writes back.

### 6. Oracle Simplicity

Two oracle types: price feed (CoinGecko public API) and manual (edit JSON). No complex oracle networks, no Chainlink, no Pyth. Simple is better.

### 7. Fail-Safe Startup

Before entering the market cycle loop, the bot verifies:
1. `getVault(connection, vaultCreator)` — vault exists on-chain
2. `getVaultForWallet(connection, agentPubkey)` — agent is linked to the vault

If either check fails, the bot exits with clear instructions.

### 8. Graceful Error Handling

The market cycle catches all errors at the cycle level. A failed RPC call, a missing token, or a failed creation never crashes the bot — it logs the error and moves to the next market. Individual market iterations use try/catch to skip unavailable data.

---

## Market Lifecycle

```
pending ──→ active ──→ resolved
              │
              └──→ cancelled
```

1. **Pending** — Market defined in `markets.json`, no token created yet
2. **Active** — Token created on Torch, users can trade on bonding curve
3. **Resolved** — Deadline passed, oracle checked, outcome recorded (yes/no)
4. **Cancelled** — Market removed before resolution (manual only)

## Market Cycle Algorithm

```
for each market in markets file:

  if status === 'pending':
    → buildCreateTokenTransaction(name, symbol, metadata_uri)
    → sign + submit + confirm
    → buildBuyTransaction(vault, mint, initialLiquidityLamports)
    → sign + submit + confirm
    → update status to 'active', save mint address

  if status === 'active':
    → getToken(mint) for price, volume, holders
    → log snapshot
    → if now >= deadline:
        → checkOracle(market.oracle)
        → update status to 'resolved', record outcome

  if status === 'resolved':
    → skip (already settled)
```

---

## Oracle Resolution

### Price Feed Oracle

Fetches current price from CoinGecko public API:

```
GET https://api.coingecko.com/api/v3/simple/price?ids={asset}&vs_currencies=usd
```

- No API key required
- Compares against target: `above` checks price > target, `below` checks price < target
- Rate limited to 1 call per market per cycle
- If CoinGecko is unreachable, market stays unresolved until next cycle

### Manual Oracle

Outcome set manually by editing markets.json. Bot detects the change and records it. Returns `'unresolved'` until manually set.

---

## Configuration

```typescript
interface BotConfig {
  rpcUrl: string           // SOLANA_RPC_URL env var, fallback RPC_URL (required)
  vaultCreator: string     // VAULT_CREATOR env var (required)
  privateKey: string | null // SOLANA_PRIVATE_KEY env var (optional)
  scanIntervalMs: number   // SCAN_INTERVAL_MS env var (default 60000, min 5000)
  logLevel: LogLevel       // LOG_LEVEL env var (default 'info')
  marketsPath: string      // MARKETS_PATH env var (default './markets.json')
}
```

### Validation

- `SOLANA_RPC_URL` must be set, fallback `RPC_URL` (throws on missing)
- `VAULT_CREATOR` must be set (throws on missing)
- `SCAN_INTERVAL_MS` must be >= 5000 (prevents RPC rate limiting)
- `LOG_LEVEL` must be one of `debug`, `info`, `warn`, `error`

---

## Dependencies

| Package | Version | Purpose |
|---------|---------|---------|
| `@solana/web3.js` | 1.98.4 | Connection, Keypair, Transaction, sendRawTransaction |
| `torchsdk` | 3.2.3 | Token queries, token creation, buy builder, vault queries, confirmation |

| Dev Package | Version | Purpose |
|-------------|---------|---------|
| `@types/node` | 20.19.33 | TypeScript node types |
| `prettier` | 3.8.1 | Code formatting |
| `typescript` | 5.9.3 | Compilation |

---

## E2E Test Coverage

Tests run against a Surfpool mainnet fork:

| Test | What It Validates |
|------|-------------------|
| Connection | RPC reachable, Solana version |
| loadMarkets | Market file parsing and validation |
| checkPriceFeed | CoinGecko oracle returns valid data |
| buildCreateTokenTransaction | Token creation builds correctly |
| getTokens | Discovers bonding/migrated tokens |
| getToken | Token metadata, price, status |
| getHolders | Holder enumeration |
| getVaultForWallet | Returns null for unlinked wallet |
| In-process keypair | Keypair.generate() works, no external key |

**Result:** 9 passed, 1 informational (Surfpool `getTokenLargestAccounts` limitation for Token-2022).

### whitepaper.md

# Torch Market — Whitepaper

**Solana Program Version 3.2.0** | February 2026

---

## Why

Token launchers are disposable. Create a token, add liquidity, wait for hype, watch it die. The community gets a price chart and nothing else. When attention moves on, there's nothing keeping the lights on — no treasury, no lending, no governance, no reason for anyone to stay.

AI agents make this worse. An agent with a hot wallet is a liability. If the key leaks, the funds are gone. If the agent misbehaves, there's no kill switch. Every agent framework today asks you to trust a private key with real money.

Torch fixes both problems.

---

## What

Torch Market is a fair-launch token launchpad on Solana where every token is born as a **micro-economy** — not just a price chart.

Every token launches with:
- A **bonding curve** for price discovery (no LP needed, no presale, no founder allocation)
- A **community treasury** funded by 10% of every buy
- A **governance vote** on treasury outcome at graduation
- A **lending market** that activates after migration to Raydium
- An **auto-buyback engine** that defends price from treasury reserves

And for AI agents:
- **Torch Vault** — full-custody on-chain escrow where the vault holds all assets and the agent wallet is disposable
- **Protocol rewards** — active traders earn back a share of platform fees each epoch

---

## How It Works

### The Token Lifecycle

**1. Launch (Fair)**
Anyone creates a token. 100% fair launch — no presale, no founder allocation, no VC advantage. The bonding curve starts with 30 SOL virtual reserves and prices the first tokens near zero. Total supply: 1 billion tokens (6 decimals, Token-2022).

**2. Bonding (Price Discovery)**
Traders buy and sell on the bonding curve. Each buy increases the price deterministically. 10% of every buy goes to the community treasury. 1% goes to the protocol treasury. 2% max wallet enforced during bonding to prevent whale accumulation.

First buy on any token requires a governance vote: `burn` (deflationary) or `return` (deeper liquidity). One wallet, one vote. The vote is binding and on-chain.

**3. Graduation (200 SOL)**
When the bonding curve accumulates 200 SOL in real reserves, the token graduates. Liquidity migrates to Raydium CPMM. The community vote executes: burn destroys 100M treasury tokens (reducing supply to 900M), return adds them to the Raydium pool.

**4. Post-Migration (Full Economy)**
After migration, the token becomes a complete economy:
- **DEX trading** on Raydium with 1% Token-2022 transfer fee on all transfers
- **Treasury lending** — borrow SOL against token collateral (up to 50% LTV, 2% weekly interest)
- **Auto-buyback** — treasury buys back tokens when price drops below 80% of migration baseline
- **Liquidations** — underwater loans (LTV > 65%) can be liquidated by anyone for a 10% bonus

### The Economic Loop

```
Trading generates fees --> Fees fund the treasury --> Treasury enables lending
--> Lending generates interest --> Interest funds buybacks --> Buybacks support price
--> Price stability encourages trading --> ...
```

This is self-reinforcing. Unlike typical launchers where value only flows out, Torch tokens have a mechanism that continuously recycles value back into the ecosystem.

### Vault Custody (For AI Agents)

Torch Vault inverts the standard agent wallet model:

| Traditional | Torch Vault |
|-------------|-------------|
| Agent holds funds in hot wallet | Vault PDA holds all assets |
| Key compromise = funds lost | Key compromise = dust lost |
| No kill switch | Instant revocation (one tx) |
| Agent needs funded wallet | Agent needs ~0.01 SOL for gas |

**Three roles, cleanly separated:**
- **Creator** — immutable PDA seed, determines vault address
- **Authority** — transferable admin, controls withdrawals and linking
- **Controller** — disposable signer, can trade but cannot extract value

Every operation (buy, sell, borrow, repay, swap, star) routes through the vault. SOL and tokens flow in and out of the vault PDA — never to the controller wallet. The authority can unlink a controller in one transaction. The vault can be created and funded entirely by a human principal without the agent ever touching a private key.

### Protocol Rewards

The protocol treasury collects 1% from every bonding curve buy across all tokens. Each epoch (~7 days), the pool above a 1,500 SOL reserve floor is distributed proportionally to wallets that traded >= 10 SOL volume in the previous epoch. For vault users, rewards go directly to the vault.

Active agents earn back a share of the fees they generate. High-volume agents meaningfully offset trading costs.

---

## Protocol Constants

| Parameter | Value |
|-----------|-------|
| Total Supply | 1B tokens (6 decimals) |
| Bonding Target | 200 SOL |
| Treasury Rate | 10% of buys |
| Protocol Fee | 1% on buys |
| Max Wallet (Bonding) | 2% |
| Star Cost | 0.05 SOL |
| Token Standard | Token-2022 (1% transfer fee) |
| Lending Max LTV | 50% |
| Liquidation Threshold | 65% LTV |
| Interest Rate | 2% per epoch |
| Liquidation Bonus | 10% |
| Utilization Cap | 50% of treasury |
| Min Borrow | 0.1 SOL |
| Buyback Trigger | Price < 80% of baseline |
| Supply Floor | 500M tokens |
| Protocol Reserve Floor | 1,500 SOL |
| Epoch Duration | 7 days |
| Min Volume for Rewards | 10 SOL/epoch |

---

## Program

- **Program ID:** `8hbUkonssSEEtkqzwM7ZcZrD9evacM92TcWSooVF4BeT`
- **Framework:** Anchor 0.32.1 (Rust)
- **Instructions:** 25
- **Account Types:** 11
- **Token Standard:** Token-2022 with transfer fee extension
- **DEX Integration:** Raydium CPMM (CPI)
- **All token addresses end in `tm`** (vanity suffix)

---

## Security Audit Overview

**Auditor:** Claude Opus 4.6 (Anthropic)
**Date:** February 12, 2026
**Scope:** Full on-chain program — 25 instructions, 11 account types, ~4,500 lines Rust

| Category | Result |
|----------|--------|
| Access Control | PASS |
| Math Safety | PASS |
| PDA Security | PASS |
| Vault Custody | PASS |
| Lending Safety | PASS |
| Token-2022 Safety | PASS |
| Authority Separation | PASS |

| Severity | Count |
|----------|-------|
| Critical | 0 |
| High | 0 |
| Medium | 0 |
| Low | 3 |
| Informational | 5 |

**Low findings:**
- L-1: Unchecked lamport arithmetic in non-vault claim path (non-vault path uses raw `-=`/`+=` instead of `checked_sub`/`checked_add`)
- L-2: Protocol treasury `current_balance` tracker can drift between epoch advances (recalculated from actual lamports at each advance)
- L-3: `protocol_treasury` is Optional in Sell context — sell volume may not be tracked if omitted

**No critical, high, or medium vulnerabilities found.** All arithmetic uses checked operations with overflow protection. All PDA seeds are unique with stored bumps. Vault custody maintains a closed economic loop — controllers cannot extract value. Full audit: [torch.market/audit.md](https://torch.market/audit.md)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "mrsirg97-rgb",
  "slug": "torchpredictionmarketkit",
  "displayName": "Torch Prediction Market Kit",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1771101569936,
    "commit": "https://github.com/openclaw/skills/commit/387526a43849bea994dcf14610bf54458e38fa1b"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1771089432564,
      "commit": "https://github.com/openclaw/skills/commit/fba80227eb8e0222cef24af2f89cf99ffcdb00aa"
    }
  ]
}
```

### agent.json

```json
{
  "name": "Torch Prediction Market Kit",
  "description": "Autonomous vault-based prediction market bot for Torch Market on Solana. Creates binary prediction markets as Torch tokens — the bonding curve provides price discovery, the treasury accumulates value from trading fees, and the vault manages positions. Each market has an oracle (price feed or manual) and resolves at a deadline. The agent keypair is generated in-process -- disposable, holds nothing of value. All SOL routes through the vault. The human principal creates the vault, funds it, links the agent, and retains full control. Built on torchsdk v3.2.3 and the Torch Market protocol.",
  "version": "1.0.2",
  "type": "protocol",
  "disable-model-invocation": true,
  "website": "https://torch.market",
  "socials": {
    "twitter": "https://twitter.com/torch_market"
  },
  "distribution": {
    "clawhub": "https://clawhub.ai/mrsirg97-rgb/torch-prediction-market-kit",
    "kit": "https://github.com/mrsirg97-rgb/torch-prediction-market-kit",
    "npm_bot": "torch-prediction-market-kit",
    "npm_sdk": "torchsdk"
  },
  "requires": {
    "env": [
      {
        "name": "SOLANA_RPC_URL",
        "description": "Solana RPC endpoint (HTTPS). Fallback: RPC_URL",
        "sensitive": false,
        "required": true
      },
      {
        "name": "VAULT_CREATOR",
        "description": "Vault creator pubkey -- identifies which Torch Vault the bot operates through. Required.",
        "sensitive": false,
        "required": true
      },
      {
        "name": "SOLANA_PRIVATE_KEY",
        "description": "Disposable controller keypair (base58 or byte array JSON). Optional -- the bot generates a fresh keypair in-process if not provided (recommended). If provided, should be a fresh keypair with ~0.01 SOL for gas. Holds no value. All market capital lives in the vault.",
        "sensitive": true,
        "required": false
      },
      {
        "name": "MARKETS_PATH",
        "description": "Path to markets.json definitions file. Default: ./markets.json",
        "sensitive": false,
        "required": false
      }
    ],
    "install": [
      {
        "id": "npm-torch-prediction-market-kit",
        "kind": "npm",
        "package": "torch-prediction-market-kit@^1.0.0",
        "flags": [],
        "label": "Install Torch Prediction Market Kit (npm, optional -- SDK is bundled in lib/torchsdk/ and bot source is bundled under lib/kit on clawhub)"
      }
    ]
  },
  "capabilities": [
    "vault-full-custody",
    "vault-escrow",
    "authority-separation",
    "prediction-market-creation",
    "token-creation",
    "bonding-curve-seeding",
    "oracle-resolution",
    "price-feed-oracle",
    "market-monitoring",
    "autonomous-market-cycle",
    "in-process-keypair",
    "file-based-state",
    "said-verification"
  ],
  "chain": "solana",
  "network": "mainnet",
  "program_id": "8hbUkonssSEEtkqzwM7ZcZrD9evacM92TcWSooVF4BeT",
  "endpoints": {
    "skill": "https://torch.market/skill.md",
    "llms_txt": "https://torch.market/llms.txt",
    "docs": "https://torch-market-docs.vercel.app"
  },
  "actions": [
    {
      "name": "TORCH_CREATE_MARKET",
      "description": "Create a new prediction market -- builds a Torch token via buildCreateTokenTransaction and seeds initial liquidity via vault-routed buildBuyTransaction"
    },
    {
      "name": "TORCH_SNAPSHOT_MARKET",
      "description": "Snapshot an active market -- fetches token price, volume, holders, and treasury state via getToken and getHolders"
    },
    {
      "name": "TORCH_RESOLVE_MARKET",
      "description": "Resolve a market at deadline -- checks oracle (CoinGecko price feed or manual) and records outcome (yes/no)"
    },
    {
      "name": "TORCH_CHECK_ORACLE",
      "description": "Check oracle for a market -- price_feed fetches from CoinGecko, manual returns unresolved"
    },
    {
      "name": "TORCH_LOAD_MARKETS",
      "description": "Load market definitions from markets.json file -- file-based state, no database"
    },
    {
      "name": "TORCH_SAVE_MARKETS",
      "description": "Save updated market state back to markets.json -- persists mint addresses, status changes, outcomes"
    },
    {
      "name": "TORCH_GET_VAULT",
      "description": "Get vault state by creator -- SOL balance, linked wallets, authority, token holdings"
    },
    {
      "name": "TORCH_GET_VAULT_FOR_WALLET",
      "description": "Reverse lookup -- find which vault a controller wallet is linked to"
    },
    {
      "name": "TORCH_GET_TOKEN",
      "description": "Get detailed token info including price, treasury state, holder count"
    },
    {
      "name": "TORCH_LIST_TOKENS",
      "description": "List tokens by status (bonding, migrated) with sorting and pagination"
    },
    {
      "name": "TORCH_CONFIRM",
      "description": "Confirm transaction on-chain via Solana RPC -- verifies signer, checks Torch instructions, determines event type. Does NOT contact SAID Protocol."
    }
  ],
  "constants": {
    "bonding_curve_treasury_percent": 10,
    "token_2022_transfer_fee_percent": 1,
    "graduation_threshold_sol": 200,
    "default_scan_interval_ms": 60000,
    "min_scan_interval_ms": 5000,
    "max_token_name_length": 32,
    "max_token_symbol_length": 10
  },
  "safety": {
    "vault_full_custody": true,
    "controller_holds_no_value": true,
    "private_key_optional": true,
    "in_process_keypair_generation": true,
    "local_transaction_building": true,
    "no_api_dependency_for_core": true,
    "oracle_api_read_only": true,
    "oracle_api_no_credentials": true,
    "keys_never_transmitted": true,
    "signing_is_local_only": true,
    "vault_closed_economic_loop": true,
    "vault_authority_only_withdrawals": true,
    "vault_instant_revocation": true,
    "transaction_expiry_seconds": 60,
    "open_source": true,
    "sdk_audited": true
  },
  "tags": [
    "solana",
    "defi",
    "prediction-market",
    "binary-market",
    "bonding-curve",
    "vault-custody",
    "ai-agents",
    "agent-wallet",
    "agent-safety",
    "oracle",
    "price-feed",
    "coingecko",
    "token-creation",
    "token-2022",
    "community-treasury",
    "solana-agent-kit",
    "escrow",
    "anchor",
    "pda",
    "on-chain",
    "autonomous-agent",
    "market-resolution",
    "torch-market"
  ],
  "verification": {
    "said": {
      "wallet": "8cpWmV4kGdvxVYYNBEMPNwsJSRVQw5MQ9NXn4t293nMa",
      "pda": "2rNknLxB7nWYJRgr2tZrNoc7PNDy3PKwKZa9YStbLMmb",
      "verified": true,
      "trust_tier": "medium",
      "badge": "https://api.saidprotocol.com/api/badge/8cpWmV4kGdvxVYYNBEMPNwsJSRVQw5MQ9NXn4t293nMa.svg"
    }
  }
}
```

### lib/kit/config.js

```javascript
"use strict";
/**
 * config.ts — loads environment variables into a typed BotConfig.
 *
 * env vars:
 *   SOLANA_RPC_URL    — solana RPC endpoint (required, fallback: RPC_URL)
 *   VAULT_CREATOR     — vault creator pubkey (required)
 *   SOLANA_PRIVATE_KEY — disposable controller keypair, base58 (optional)
 *   SCAN_INTERVAL_MS  — ms between scan cycles (default 60000, min 5000)
 *   LOG_LEVEL         — debug | info | warn | error (default info)
 *   MARKETS_PATH      — path to markets JSON file (default ./markets.json)
 */
Object.defineProperty(exports, "__esModule", { value: true });
exports.loadConfig = void 0;
const LOG_LEVELS = ['debug', 'info', 'warn', 'error'];
const loadConfig = () => {
    const rpcUrl = process.env.SOLANA_RPC_URL ?? process.env.RPC_URL;
    if (!rpcUrl)
        throw new Error('SOLANA_RPC_URL env var is required (fallback: RPC_URL)');
    const vaultCreator = process.env.VAULT_CREATOR;
    if (!vaultCreator)
        throw new Error('VAULT_CREATOR env var is required (vault creator pubkey)');
    const privateKey = process.env.SOLANA_PRIVATE_KEY ?? null;
    const scanIntervalMs = parseInt(process.env.SCAN_INTERVAL_MS ?? '60000', 10);
    if (isNaN(scanIntervalMs) || scanIntervalMs < 5000) {
        throw new Error('SCAN_INTERVAL_MS must be a number >= 5000');
    }
    const logLevel = (process.env.LOG_LEVEL ?? 'info');
    if (!LOG_LEVELS.includes(logLevel)) {
        throw new Error(`LOG_LEVEL must be one of: ${LOG_LEVELS.join(', ')}`);
    }
    const marketsPath = process.env.MARKETS_PATH ?? './markets.json';
    return { rpcUrl, vaultCreator, privateKey, scanIntervalMs, logLevel, marketsPath };
};
exports.loadConfig = loadConfig;
//# sourceMappingURL=config.js.map
```

### lib/kit/index.js

```javascript
#!/usr/bin/env node
"use strict";
/**
 * torch-prediction-market-bot — vault-based prediction market bot.
 *
 * generates an agent keypair in-process (or uses SOLANA_PRIVATE_KEY if provided).
 * all operations route through a torch vault identified by VAULT_CREATOR.
 *
 * usage:
 *   VAULT_CREATOR=<pubkey> SOLANA_RPC_URL=<rpc> npx tsx src/index.ts
 *
 * env:
 *   SOLANA_RPC_URL    — solana RPC endpoint (required, fallback: RPC_URL)
 *   VAULT_CREATOR     — vault creator pubkey (required)
 *   SOLANA_PRIVATE_KEY — disposable controller keypair, base58 (optional)
 *   SCAN_INTERVAL_MS  — ms between scan cycles (default 60000, min 5000)
 *   LOG_LEVEL         — debug | info | warn | error (default info)
 *   MARKETS_PATH      — path to markets JSON file (default ./markets.json)
 */
Object.defineProperty(exports, "__esModule", { value: true });
const web3_js_1 = require("@solana/web3.js");
const torchsdk_1 = require("../torchsdk");
const config_1 = require("./config");
const utils_1 = require("./utils");
const markets_1 = require("./markets");
// ---------------------------------------------------------------------------
// market cycle — create pending, snapshot active, resolve expired
// ---------------------------------------------------------------------------
const marketCycle = async (connection, log, marketsPath, vaultCreator, agentKeypair) => {
    const markets = (0, markets_1.loadMarkets)(marketsPath);
    let dirty = false;
    for (const market of markets) {
        try {
            // --- create pending markets ---
            if (market.status === 'pending') {
                log('info', `CREATING | ${market.id} — "${market.question}"`);
                const mint = await (0, markets_1.createMarket)(connection, market, agentKeypair, vaultCreator);
                market.mint = mint;
                market.status = 'active';
                market.createdAt = Date.now();
                dirty = true;
                log('info', `CREATED | ${market.id} — mint=${mint.slice(0, 12)}... | seed=${(0, utils_1.sol)(market.initialLiquidityLamports)} SOL`);
                continue;
            }
            // --- snapshot active markets ---
            if (market.status === 'active') {
                const snapshot = await (0, markets_1.snapshotMarket)(connection, market);
                if (snapshot) {
                    log('debug', `SNAPSHOT | ${market.id} — price=${snapshot.price.toFixed(6)} SOL | ` +
                        `mcap=${snapshot.marketCap.toFixed(4)} | holders=${snapshot.holders}`);
                }
                // check if deadline has passed
                if (Date.now() >= market.deadline * 1000) {
                    log('info', `RESOLVING | ${market.id} — deadline reached`);
                    const outcome = await (0, markets_1.resolveMarket)(market);
                    if (outcome !== 'unresolved') {
                        market.status = 'resolved';
                        market.outcome = outcome;
                        market.resolvedAt = Date.now();
                        dirty = true;
                        log('info', `RESOLVED | ${market.id} — outcome=${outcome}`);
                    }
                    else {
                        log('info', `UNRESOLVED | ${market.id} — manual oracle, awaiting resolution`);
                    }
                }
                continue;
            }
            // --- resolved / cancelled — skip ---
        }
        catch (err) {
            log('warn', `ERROR | ${market.id} — ${err.message}`);
        }
    }
    if (dirty) {
        (0, markets_1.saveMarkets)(marketsPath, markets);
        log('debug', `saved ${markets.length} markets to ${marketsPath}`);
    }
};
// ---------------------------------------------------------------------------
// main — vault-routed prediction market loop
// ---------------------------------------------------------------------------
const main = async () => {
    const config = (0, config_1.loadConfig)();
    const log = (0, utils_1.createLogger)(config.logLevel);
    const connection = new web3_js_1.Connection(config.rpcUrl, 'confirmed');
    // load or generate agent keypair
    let agentKeypair;
    if (config.privateKey) {
        try {
            const parsed = JSON.parse(config.privateKey);
            if (Array.isArray(parsed)) {
                agentKeypair = web3_js_1.Keypair.fromSecretKey(Uint8Array.from(parsed));
            }
            else {
                throw new Error('SOLANA_PRIVATE_KEY JSON must be a byte array');
            }
        }
        catch (e) {
            if (e.message?.includes('byte array'))
                throw e;
            // not JSON — try base58
            agentKeypair = web3_js_1.Keypair.fromSecretKey((0, utils_1.decodeBase58)(config.privateKey));
        }
        log('info', 'loaded keypair from SOLANA_PRIVATE_KEY');
    }
    else {
        agentKeypair = web3_js_1.Keypair.generate();
        log('info', 'generated fresh agent keypair');
    }
    console.log('=== torch prediction market bot ===');
    console.log(`agent wallet: ${agentKeypair.publicKey.toBase58()}`);
    console.log(`vault creator: ${config.vaultCreator}`);
    console.log(`markets file: ${config.marketsPath}`);
    console.log(`scan interval: ${config.scanIntervalMs}ms`);
    console.log();
    // verify vault exists
    const vault = await (0, utils_1.withTimeout)((0, torchsdk_1.getVault)(connection, config.vaultCreator), 30000, 'getVault');
    if (!vault) {
        throw new Error(`vault not found for creator ${config.vaultCreator}`);
    }
    log('info', `vault found — authority=${vault.authority}`);
    // verify agent wallet is linked to vault
    const link = await (0, utils_1.withTimeout)((0, torchsdk_1.getVaultForWallet)(connection, agentKeypair.publicKey.toBase58()), 30000, 'getVaultForWallet');
    if (!link) {
        console.log();
        console.log('--- ACTION REQUIRED ---');
        console.log('agent wallet is NOT linked to the vault.');
        console.log('link it by running (from your authority wallet):');
        console.log();
        console.log(`  buildLinkWalletTransaction(connection, {`);
        console.log(`    authority: "<your-authority-pubkey>",`);
        console.log(`    vault_creator: "${config.vaultCreator}",`);
        console.log(`    wallet_to_link: "${agentKeypair.publicKey.toBase58()}"`);
        console.log(`  })`);
        console.log();
        console.log('then restart the bot.');
        console.log('-----------------------');
        process.exit(1);
    }
    log('info', 'agent wallet linked to vault — starting market cycle');
    log('info', `treasury: ${(0, utils_1.sol)(vault.sol_balance ?? 0)} SOL`);
    // market cycle loop
    while (true) {
        try {
            log('debug', '--- market cycle start ---');
            await marketCycle(connection, log, config.marketsPath, config.vaultCreator, agentKeypair);
            log('debug', '--- market cycle end ---');
        }
        catch (err) {
            log('error', `market cycle error: ${err.message}`);
        }
        await new Promise((resolve) => setTimeout(resolve, config.scanIntervalMs));
    }
};
main().catch((err) => {
    console.error('FATAL:', err.message ?? err);
    process.exit(1);
});
//# sourceMappingURL=index.js.map
```

### lib/kit/markets.js

```javascript
"use strict";
/**
 * markets.ts — market CRUD, lifecycle, and on-chain operations.
 *
 * file-based state: markets.json is the source of truth.
 * each prediction market = a torch token on the bonding curve.
 */
var __createBinding = (this && this.__createBinding) || (Object.create ? (function(o, m, k, k2) {
    if (k2 === undefined) k2 = k;
    var desc = Object.getOwnPropertyDescriptor(m, k);
    if (!desc || ("get" in desc ? !m.__esModule : desc.writable || desc.configurable)) {
      desc = { enumerable: true, get: function() { return m[k]; } };
    }
    Object.defineProperty(o, k2, desc);
}) : (function(o, m, k, k2) {
    if (k2 === undefined) k2 = k;
    o[k2] = m[k];
}));
var __setModuleDefault = (this && this.__setModuleDefault) || (Object.create ? (function(o, v) {
    Object.defineProperty(o, "default", { enumerable: true, value: v });
}) : function(o, v) {
    o["default"] = v;
});
var __importStar = (this && this.__importStar) || (function () {
    var ownKeys = function(o) {
        ownKeys = Object.getOwnPropertyNames || function (o) {
            var ar = [];
            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;
            return ar;
        };
        return ownKeys(o);
    };
    return function (mod) {
        if (mod && mod.__esModule) return mod;
        var result = {};
        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
        __setModuleDefault(result, mod);
        return result;
    };
})();
Object.defineProperty(exports, "__esModule", { value: true });
exports.resolveMarket = exports.snapshotMarket = exports.createMarket = exports.saveMarkets = exports.loadMarkets = void 0;
const fs = __importStar(require("fs"));
const torchsdk_1 = require("../torchsdk");
const oracle_1 = require("./oracle");
const utils_1 = require("./utils");
const SDK_TIMEOUT_MS = 30000;
const loadMarkets = (path) => {
    if (!fs.existsSync(path))
        return [];
    const raw = fs.readFileSync(path, 'utf-8');
    const definitions = JSON.parse(raw);
    const markets = definitions.map((d) => ({
        ...d,
        mint: d.mint ?? null,
        status: d.status ?? 'pending',
        outcome: d.outcome ?? 'unresolved',
        createdAt: d.createdAt ?? null,
        resolvedAt: d.resolvedAt ?? null,
    }));
    const seen = new Set();
    for (const m of markets) {
        if (seen.has(m.id)) {
            throw new Error(`duplicate market id: "${m.id}" in ${path}`);
        }
        seen.add(m.id);
    }
    return markets;
};
exports.loadMarkets = loadMarkets;
const saveMarkets = (path, markets) => {
    fs.writeFileSync(path, JSON.stringify(markets, null, 2) + '\n', 'utf-8');
};
exports.saveMarkets = saveMarkets;
const createMarket = async (connection, market, agentKeypair, vaultCreator) => {
    // create the torch token
    const createResult = await (0, utils_1.withTimeout)((0, torchsdk_1.buildCreateTokenTransaction)(connection, {
        creator: agentKeypair.publicKey.toBase58(),
        name: market.name,
        symbol: market.symbol,
        metadata_uri: market.metadataUri,
    }), SDK_TIMEOUT_MS, 'buildCreateTokenTransaction');
    createResult.transaction.sign(agentKeypair);
    const createSig = await (0, utils_1.withTimeout)(connection.sendRawTransaction(createResult.transaction.serialize()), SDK_TIMEOUT_MS, 'sendRawTransaction(create)');
    await (0, utils_1.withTimeout)((0, torchsdk_1.confirmTransaction)(connection, createSig, agentKeypair.publicKey.toBase58()), SDK_TIMEOUT_MS, 'confirmTransaction(create)');
    const mintAddress = createResult.mint.toBase58();
    // seed liquidity via vault buy
    if (market.initialLiquidityLamports > 0) {
        const buyResult = await (0, utils_1.withTimeout)((0, torchsdk_1.buildBuyTransaction)(connection, {
            mint: mintAddress,
            buyer: agentKeypair.publicKey.toBase58(),
            amount_sol: market.initialLiquidityLamports,
            slippage_bps: 500,
            vault: vaultCreator,
        }), SDK_TIMEOUT_MS, 'buildBuyTransaction');
        buyResult.transaction.sign(agentKeypair);
        const buySig = await (0, utils_1.withTimeout)(connection.sendRawTransaction(buyResult.transaction.serialize()), SDK_TIMEOUT_MS, 'sendRawTransaction(buy)');
        await (0, utils_1.withTimeout)((0, torchsdk_1.confirmTransaction)(connection, buySig, agentKeypair.publicKey.toBase58()), SDK_TIMEOUT_MS, 'confirmTransaction(buy)');
    }
    return mintAddress;
};
exports.createMarket = createMarket;
const snapshotMarket = async (connection, market) => {
    if (!market.mint)
        return null;
    const token = await (0, utils_1.withTimeout)((0, torchsdk_1.getToken)(connection, market.mint), SDK_TIMEOUT_MS, 'getToken');
    const { holders: holdersList } = await (0, utils_1.withTimeout)((0, torchsdk_1.getHolders)(connection, market.mint), SDK_TIMEOUT_MS, 'getHolders');
    return {
        marketId: market.id,
        mint: market.mint,
        price: token.price_sol,
        marketCap: token.market_cap_sol,
        volume: token.sol_raised ?? 0,
        treasuryBalance: token.treasury_sol_balance ?? 0,
        holders: holdersList.length,
        timestamp: Date.now(),
    };
};
exports.snapshotMarket = snapshotMarket;
const resolveMarket = async (market) => {
    return (0, oracle_1.checkOracle)(market.oracle);
};
exports.resolveMarket = resolveMarket;
//# sourceMappingURL=markets.js.map
```

### lib/kit/oracle.js

```javascript
"use strict";
/**
 * oracle.ts — resolution logic for prediction markets.
 *
 * price_feed: fetches current price from CoinGecko public API.
 * manual: returns 'unresolved' (resolved by editing markets.json directly).
 */
Object.defineProperty(exports, "__esModule", { value: true });
exports.checkOracle = exports.checkPriceFeed = void 0;
const COINGECKO_API = 'https://api.coingecko.com/api/v3/simple/price';
const checkPriceFeed = async (oracle) => {
    const url = `${COINGECKO_API}?ids=${oracle.asset}&vs_currencies=usd`;
    const res = await fetch(url, { signal: AbortSignal.timeout(10000) });
    if (!res.ok) {
        throw new Error(`CoinGecko API error: ${res.status} ${res.statusText}`);
    }
    const data = (await res.json());
    const price = data[oracle.asset]?.usd;
    if (price == null) {
        throw new Error(`no price data for asset: ${oracle.asset}`);
    }
    if (oracle.condition === 'above') {
        return price > oracle.target ? 'yes' : 'no';
    }
    return price < oracle.target ? 'yes' : 'no';
};
exports.checkPriceFeed = checkPriceFeed;
const checkOracle = async (oracle) => {
    if (oracle.type === 'price_feed') {
        return (0, exports.checkPriceFeed)(oracle);
    }
    // manual oracle — resolved by editing markets.json directly
    return 'unresolved';
};
exports.checkOracle = checkOracle;
//# sourceMappingURL=oracle.js.map
```

### lib/kit/types.js

```javascript
"use strict";
/**
 * types.ts — interfaces for the vault-based prediction market bot.
 */
Object.defineProperty(exports, "__esModule", { value: true });
//# sourceMappingURL=types.js.map
```

### lib/kit/utils.js

```javascript
"use strict";
/**
 * utils.ts — shared helpers.
 */
Object.defineProperty(exports, "__esModule", { value: true });
exports.decodeBase58 = exports.withTimeout = exports.sol = void 0;
exports.createLogger = createLogger;
const torchsdk_1 = require("../torchsdk");
const sol = (lamports) => (lamports / torchsdk_1.LAMPORTS_PER_SOL).toFixed(4);
exports.sol = sol;
const withTimeout = (promise, ms, label) => {
    return new Promise((resolve, reject) => {
        const timer = setTimeout(() => reject(new Error(`timeout after ${ms}ms: ${label}`)), ms);
        promise.then((val) => { clearTimeout(timer); resolve(val); }, (err) => { clearTimeout(timer); reject(err); });
    });
};
exports.withTimeout = withTimeout;
// base58 decoder — avoids ESM-only bs58 dependency
const B58 = '123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz';
const decodeBase58 = (s) => {
    const result = [];
    for (let i = 0; i < s.length; i++) {
        let carry = B58.indexOf(s[i]);
        if (carry < 0)
            throw new Error(`invalid base58 character: ${s[i]}`);
        for (let j = 0; j < result.length; j++) {
            carry += result[j] * 58;
            result[j] = carry & 0xff;
            carry >>= 8;
        }
        while (carry > 0) {
            result.push(carry & 0xff);
            carry >>= 8;
        }
    }
    for (let i = 0; i < s.length && s[i] === '1'; i++) {
        result.push(0);
    }
    return new Uint8Array(result.reverse());
};
exports.decodeBase58 = decodeBase58;
const LEVEL_ORDER = ['debug', 'info', 'warn', 'error'];
function createLogger(minLevel) {
    const minIdx = LEVEL_ORDER.indexOf(minLevel);
    return function log(level, msg) {
        if (LEVEL_ORDER.indexOf(level) < minIdx)
            return;
        const ts = new Date().toISOString().substr(11, 12);
        const tag = level.toUpperCase().padEnd(5);
        console.log(`[${ts}] ${tag} ${msg}`);
    };
}
//# sourceMappingURL=utils.js.map
```

### lib/torchsdk/constants.js

```javascript
"use strict";
Object.defineProperty(exports, "__esModule", { value: true });
exports.TOKEN_MULTIPLIER = exports.LAMPORTS_PER_SOL = exports.BLACKLISTED_MINTS = exports.TOKEN_DECIMALS = exports.TOTAL_SUPPLY = exports.VAULT_WALLET_LINK_SEED = exports.TORCH_VAULT_SEED = exports.COLLATERAL_VAULT_SEED = exports.LOAN_SEED = exports.STAR_RECORD_SEED = exports.USER_STATS_SEED = exports.PROTOCOL_TREASURY_SEED = exports.VOTE_SEED = exports.USER_POSITION_SEED = exports.TREASURY_SEED = exports.BONDING_CURVE_SEED = exports.GLOBAL_CONFIG_SEED = exports.TOKEN_2022_PROGRAM_ID = exports.MEMO_PROGRAM_ID = exports.RAYDIUM_AMM_CONFIG = exports.WSOL_MINT = exports.RAYDIUM_CPMM_PROGRAM = exports.PROGRAM_ID = void 0;
const web3_js_1 = require("@solana/web3.js");
// Program ID - Mainnet/Devnet (deployed program)
exports.PROGRAM_ID = new web3_js_1.PublicKey('8hbUkonssSEEtkqzwM7ZcZrD9evacM92TcWSooVF4BeT');
// Raydium CPMM Program
// Note: Same address on mainnet and devnet - Raydium deploys to same program ID
exports.RAYDIUM_CPMM_PROGRAM = new web3_js_1.PublicKey('CPMMoo8L3F4NbTegBCKVNunggL7H1ZpdTHKxQB5qKP1C');
// WSOL Mint (same on all networks)
exports.WSOL_MINT = new web3_js_1.PublicKey('So11111111111111111111111111111111111111112');
// Raydium AMM Config (0.25% fee tier - standard)
// Note: This config PDA exists on both mainnet and devnet
exports.RAYDIUM_AMM_CONFIG = new web3_js_1.PublicKey('D4FPEruKEHrG5TenZ2mpDGEfu1iUvTiqBxvpU8HLBvC2');
// SPL Memo Program
exports.MEMO_PROGRAM_ID = new web3_js_1.PublicKey('MemoSq4gqABAXKb96qnH8TysNcWxMyWCqXgDLGmfcHr');
// Token-2022 Program (for Token Extensions)
exports.TOKEN_2022_PROGRAM_ID = new web3_js_1.PublicKey('TokenzQdBNbLqP5VEhdkAS6EPFLC1PHnBqCXEpPxuEb');
// PDA Seeds (must match the Rust program)
exports.GLOBAL_CONFIG_SEED = 'global_config';
exports.BONDING_CURVE_SEED = 'bonding_curve';
// [V13] BURN_VAULT_SEED removed - treasury's ATA now holds vote vault tokens
exports.TREASURY_SEED = 'treasury';
exports.USER_POSITION_SEED = 'user_position';
exports.VOTE_SEED = 'vote';
exports.PROTOCOL_TREASURY_SEED = 'protocol_treasury_v11'; // V11: Protocol fee treasury
exports.USER_STATS_SEED = 'user_stats';
exports.STAR_RECORD_SEED = 'star_record';
exports.LOAN_SEED = 'loan';
exports.COLLATERAL_VAULT_SEED = 'collateral_vault';
exports.TORCH_VAULT_SEED = 'torch_vault'; // V2.0: Vault PDA
exports.VAULT_WALLET_LINK_SEED = 'vault_wallet'; // V2.0: Wallet link PDA
// Token constants (must match the Rust program)
exports.TOTAL_SUPPLY = BigInt('1000000000000000'); // 1B with 6 decimals
exports.TOKEN_DECIMALS = 6;
// Blacklisted tokens (legacy test tokens, etc.)
exports.BLACKLISTED_MINTS = [
    '6JkGdXSKzUHTNwR5w7jce4WxjczUGpqheBJsP1if5htm', // Legacy SPL test token (pre-prod-beta)
    'Nu5xbqZvZd4JerG2aNyxQfUiHBnM59w7CHzyVx5Vztm', // Legacy SPL devnet test token
    '8wzap6FUtL4ko6LnnELt8ZoM6ksy6jPJ9veFkwGB56tm', // Legacy SPL devnet test token
    'HgFGagsCFmBKRFM3U4zCpy3r8XU7RFS58UChup9xCytm', // Legacy SPL devnet test token
    'CLJk4YLy8pBu7mRFm1hfaeFJJ6WQQR7RHmkptPSLCXtm', // Pre-V13 devnet test token
    '61ryb1WAq2vqEcdeStvTMRvYdcgzvZYFjBtKzSzXv7tm', // Pre-V13 devnet test token
    '9F8SXt7VP8b6Vb6RzE8dTdBEwKuKeCizhxEY6QQX1qtm', // Pre-V13 mainnet test token
    'GQKidAtE2RmEpMq7ciPShniHZ9fh8NSAaXp59M89X3tm', // Pre-V13 mainnet test token
    '7b7WHQdXQN4bR8eC47jaH9De6JYC4cze1BWJJcxU1Mtm', // Pre-V13 mainnet test token
    'FjERW8DSNB81GYWhrXwdfS3s74xTF8T5gjcKYSa1v7tm', // Duplicate test token (keep Second Torch only)
];
// Formatting helpers
exports.LAMPORTS_PER_SOL = 1000000000;
exports.TOKEN_MULTIPLIER = Math.pow(10, exports.TOKEN_DECIMALS);
//# sourceMappingURL=constants.js.map
```

### lib/torchsdk/ephemeral.js

```javascript
"use strict";
/**
 * Ephemeral Agent Keypair
 *
 * Generates an in-process keypair that lives only in memory.
 * The authority links this wallet to their vault, and the SDK
 * uses it to sign transactions. When the process stops, the
 * private key is lost — zero key management, zero risk.
 *
 * Flow:
 *   1. const agent = createEphemeralAgent()
 *   2. Authority calls buildLinkWalletTransaction({ wallet_to_link: agent.publicKey })
 *   3. SDK uses agent.sign(tx) for all vault operations
 *   4. On shutdown, keys are GC'd. Authority unlinks the wallet.
 */
Object.defineProperty(exports, "__esModule", { value: true });
exports.createEphemeralAgent = void 0;
const web3_js_1 = require("@solana/web3.js");
/**
 * Create an ephemeral agent keypair.
 *
 * The keypair exists only in memory. No file is written to disk.
 * When the process exits, the private key is permanently lost.
 *
 * @returns EphemeralAgent with publicKey, sign function, and raw keypair
 */
const createEphemeralAgent = () => {
    const keypair = web3_js_1.Keypair.generate();
    return {
        publicKey: keypair.publicKey.toBase58(),
        keypair,
        sign: (tx) => {
            tx.partialSign(keypair);
            return tx;
        },
    };
};
exports.createEphemeralAgent = createEphemeralAgent;
//# sourceMappingURL=ephemeral.js.map
```

### lib/torchsdk/gateway.js

```javascript
"use strict";
/**
 * Gateway URL utilities for Irys content
 * Use uploader.irys.xyz as fallback when gateway.irys.xyz has issues
 */
Object.defineProperty(exports, "__esModule", { value: true });
exports.fetchWithFallback = exports.isIrysUrl = exports.irysToUploader = void 0;
const IRYS_GATEWAY = 'gateway.irys.xyz';
const IRYS_UPLOADER = 'uploader.irys.xyz';
/**
 * Convert an Irys gateway URL to uploader URL (fallback)
 */
const irysToUploader = (url) => url.replace(IRYS_GATEWAY, IRYS_UPLOADER);
exports.irysToUploader = irysToUploader;
/**
 * Check if URL is from Irys gateway
 */
const isIrysUrl = (url) => {
    try {
        return new URL(url).hostname === IRYS_GATEWAY;
    }
    catch {
        return false;
    }
};
exports.isIrysUrl = isIrysUrl;
/**
 * Fetch with automatic fallback from gateway.irys.xyz to uploader.irys.xyz
 */
const fetchWithFallback = async (url, options) => {
    // If it's an Irys gateway URL, use uploader directly (gateway has SSL issues)
    if ((0, exports.isIrysUrl)(url)) {
        const uploaderUrl = (0, exports.irysToUploader)(url);
        return fetch(uploaderUrl, options);
    }
    // For non-Irys URLs, fetch normally
    return fetch(url, options);
};
exports.fetchWithFallback = fetchWithFallback;
//# sourceMappingURL=gateway.js.map
```

### lib/torchsdk/index.js

```javascript
"use strict";
/**
 * @torch-market/sdk
 *
 * AI agent toolkit for Solana fair-launch tokens.
 *
 * Usage:
 *   import { getTokens, buildBuyTransaction } from "@torch-market/sdk";
 *   const connection = new Connection("https://api.mainnet-beta.solana.com");
 *   const tokens = await getTokens(connection);
 *   const tx = await buildBuyTransaction(connection, { mint, buyer, amount_sol: 100_000_000 });
 */
Object.defineProperty(exports, "__esModule", { value: true });
exports.TOTAL_SUPPLY = exports.TOKEN_MULTIPLIER = exports.LAMPORTS_PER_SOL = exports.PROGRAM_ID = exports.confirmTransaction = exports.verifySaid = exports.createEphemeralAgent = exports.buildVaultSwapTransaction = exports.buildWithdrawTokensTransaction = exports.buildTransferAuthorityTransaction = exports.buildUnlinkWalletTransaction = exports.buildLinkWalletTransaction = exports.buildWithdrawVaultTransaction = exports.buildDepositVaultTransaction = exports.buildCreateVaultTransaction = exports.buildClaimProtocolRewardsTransaction = exports.buildLiquidateTransaction = exports.buildRepayTransaction = exports.buildBorrowTransaction = exports.buildStarTransaction = exports.buildCreateTokenTransaction = exports.buildSellTransaction = exports.buildDirectBuyTransaction = exports.buildBuyTransaction = exports.getSellQuote = exports.getBuyQuote = exports.getVaultWalletLink = exports.getVaultForWallet = exports.getVault = exports.getLoanPosition = exports.getLendingInfo = exports.getMessages = exports.getHolders = exports.getToken = exports.getTokens = void 0;
// Token data
var tokens_1 = require("./tokens");
Object.defineProperty(exports, "getTokens", { enumerable: true, get: function () { return tokens_1.getTokens; } });
Object.defineProperty(exports, "getToken", { enumerable: true, get: function () { return tokens_1.getToken; } });
Object.defineProperty(exports, "getHolders", { enumerable: true, get: function () { return tokens_1.getHolders; } });
Object.defineProperty(exports, "getMessages", { enumerable: true, get: function () { return tokens_1.getMessages; } });
Object.defineProperty(exports, "getLendingInfo", { enumerable: true, get: function () { return tokens_1.getLendingInfo; } });
Object.defineProperty(exports, "getLoanPosition", { enumerable: true, get: function () { return tokens_1.getLoanPosition; } });
Object.defineProperty(exports, "getVault", { enumerable: true, get: function () { return tokens_1.getVault; } });
Object.defineProperty(exports, "getVaultForWallet", { enumerable: true, get: function () { return tokens_1.getVaultForWallet; } });
Object.defineProperty(exports, "getVaultWalletLink", { enumerable: true, get: function () { return tokens_1.getVaultWalletLink; } });
// Quotes
var quotes_1 = require("./quotes");
Object.defineProperty(exports, "getBuyQuote", { enumerable: true, get: function () { return quotes_1.getBuyQuote; } });
Object.defineProperty(exports, "getSellQuote", { enumerable: true, get: function () { return quotes_1.getSellQuote; } });
// Transaction builders
var transactions_1 = require("./transactions");
Object.defineProperty(exports, "buildBuyTransaction", { enumerable: true, get: function () { return transactions_1.buildBuyTransaction; } });
Object.defineProperty(exports, "buildDirectBuyTransaction", { enumerable: true, get: function () { return transactions_1.buildDirectBuyTransaction; } });
Object.defineProperty(exports, "buildSellTransaction", { enumerable: true, get: function () { return transactions_1.buildSellTransaction; } });
Object.defineProperty(exports, "buildCreateTokenTransaction", { enumerable: true, get: function () { return transactions_1.buildCreateTokenTransaction; } });
Object.defineProperty(exports, "buildStarTransaction", { enumerable: true, get: function () { return transactions_1.buildStarTransaction; } });
Object.defineProperty(exports, "buildBorrowTransaction", { enumerable: true, get: function () { return transactions_1.buildBorrowTransaction; } });
Object.defineProperty(exports, "buildRepayTransaction", { enumerable: true, get: function () { return transactions_1.buildRepayTransaction; } });
Object.defineProperty(exports, "buildLiquidateTransaction", { enumerable: true, get: function () { return transactions_1.buildLiquidateTransaction; } });
Object.defineProperty(exports, "buildClaimProtocolRewardsTransaction", { enumerable: true, get: function () { return transactions_1.buildClaimProtocolRewardsTransaction; } });
Object.defineProperty(exports, "buildCreateVaultTransaction", { enumerable: true, get: function () { return transactions_1.buildCreateVaultTransaction; } });
Object.defineProperty(exports, "buildDepositVaultTransaction", { enumerable: true, get: function () { return transactions_1.buildDepositVaultTransaction; } });
Object.defineProperty(exports, "buildWithdrawVaultTransaction", { enumerable: true, get: function () { return transactions_1.buildWithdrawVaultTransaction; } });
Object.defineProperty(exports, "buildLinkWalletTransaction", { enumerable: true, get: function () { return transactions_1.buildLinkWalletTransaction; } });
Object.defineProperty(exports, "buildUnlinkWalletTransaction", { enumerable: true, get: function () { return transactions_1.buildUnlinkWalletTransaction; } });
Object.defineProperty(exports, "buildTransferAuthorityTransaction", { enumerable: true, get: function () { return transactions_1.buildTransferAuthorityTransaction; } });
Object.defineProperty(exports, "buildWithdrawTokensTransaction", { enumerable: true, get: function () { return transactions_1.buildWithdrawTokensTransaction; } });
Object.defineProperty(exports, "buildVaultSwapTransaction", { enumerable: true, get: function () { return transactions_1.buildVaultSwapTransaction; } });
// Ephemeral Agent
var ephemeral_1 = require("./ephemeral");
Object.defineProperty(exports, "createEphemeralAgent", { enumerable: true, get: function () { return ephemeral_1.createEphemeralAgent; } });
// SAID Protocol
var said_1 = require("./said");
Object.defineProperty(exports, "verifySaid", { enumerable: true, get: function () { return said_1.verifySaid; } });
Object.defineProperty(exports, "confirmTransaction", { enumerable: true, get: function () { return said_1.confirmTransaction; } });
// Constants (for advanced usage)
var constants_1 = require("./constants");
Object.defineProperty(exports, "PROGRAM_ID", { enumerable: true, get: function () { return constants_1.PROGRAM_ID; } });
Object.defineProperty(exports, "LAMPORTS_PER_SOL", { enumerable: true, get: function () { return constants_1.LAMPORTS_PER_SOL; } });
Object.defineProperty(exports, "TOKEN_MULTIPLIER", { enumerable: true, get: function () { return constants_1.TOKEN_MULTIPLIER; } });
Object.defineProperty(exports, "TOTAL_SUPPLY", { enumerable: true, get: function () { return constants_1.TOTAL_SUPPLY; } });
//# sourceMappingURL=index.js.map
```

### lib/torchsdk/program.js

```javascript
"use strict";
var __importDefault = (this && this.__importDefault) || function (mod) {
    return (mod && mod.__esModule) ? mod : { "default": mod };
};
Object.defineProperty(exports, "__esModule", { value: true });
exports.getRaydiumMigrationAccounts = exports.getRaydiumObservationPda = exports.getRaydiumVaultPda = exports.getRaydiumLpMintPda = exports.getRaydiumPoolStatePda = exports.getRaydiumAuthorityPda = exports.orderTokensForRaydium = exports.calculateBondingProgress = exports.calculatePrice = exports.calculateSolOut = exports.calculateTokensOut = exports.getProgram = exports.getVaultWalletLinkPda = exports.getTorchVaultPda = exports.getCollateralVaultPda = exports.getLoanPositionPda = exports.getStarRecordPda = exports.getUserStatsPda = exports.getProtocolTreasuryPda = exports.getTokenTreasuryPda = exports.getVoteRecordPda = exports.getUserPositionPda = exports.getTreasuryTokenAccount = exports.getBondingCurvePda = exports.getGlobalConfigPda = exports.decodeString = exports.PROGRAM_ID = void 0;
const anchor_1 = require("@coral-xyz/anchor");
const web3_js_1 = require("@solana/web3.js");
const constants_1 = require("./constants");
Object.defineProperty(exports, "PROGRAM_ID", { enumerable: true, get: function () { return constants_1.PROGRAM_ID; } });
const spl_token_1 = require("@solana/spl-token");
const torch_market_json_1 = __importDefault(require("./torch_market.json"));
// Helper to decode byte arrays to strings
const decodeString = (bytes) => {
    return Buffer.from(bytes).toString('utf8').replace(/\0/g, '');
};
exports.decodeString = decodeString;
// PDA derivation helpers
const getGlobalConfigPda = () => {
    return web3_js_1.PublicKey.findProgramAddressSync([Buffer.from(constants_1.GLOBAL_CONFIG_SEED)], constants_1.PROGRAM_ID);
};
exports.getGlobalConfigPda = getGlobalConfigPda;
const getBondingCurvePda = (mint) => {
    return web3_js_1.PublicKey.findProgramAddressSync([Buffer.from(constants_1.BONDING_CURVE_SEED), mint.toBuffer()], constants_1.PROGRAM_ID);
};
exports.getBondingCurvePda = getBondingCurvePda;
// [V13] Treasury's token account (ATA) - holds vote vault tokens during bonding
const getTreasuryTokenAccount = (mint, treasury) => {
    return (0, spl_token_1.getAssociatedTokenAddressSync)(mint, treasury, true, // allowOwnerOffCurve (PDA)
    constants_1.TOKEN_2022_PROGRAM_ID);
};
exports.getTreasuryTokenAccount = getTreasuryTokenAccount;
const getUserPositionPda = (bondingCurve, user) => {
    return web3_js_1.PublicKey.findProgramAddressSync([Buffer.from(constants_1.USER_POSITION_SEED), bondingCurve.toBuffer(), user.toBuffer()], constants_1.PROGRAM_ID);
};
exports.getUserPositionPda = getUserPositionPda;
const getVoteRecordPda = (bondingCurve, voter) => {
    return web3_js_1.PublicKey.findProgramAddressSync([Buffer.from(constants_1.VOTE_SEED), bondingCurve.toBuffer(), voter.toBuffer()], constants_1.PROGRAM_ID);
};
exports.getVoteRecordPda = getVoteRecordPda;
const getTokenTreasuryPda = (mint) => {
    return web3_js_1.PublicKey.findProgramAddressSync([Buffer.from(constants_1.TREASURY_SEED), mint.toBuffer()], constants_1.PROGRAM_ID);
};
exports.getTokenTreasuryPda = getTokenTreasuryPda;
// V11: Protocol treasury PDA
const getProtocolTreasuryPda = () => {
    return web3_js_1.PublicKey.findProgramAddressSync([Buffer.from(constants_1.PROTOCOL_TREASURY_SEED)], constants_1.PROGRAM_ID);
};
exports.getProtocolTreasuryPda = getProtocolTreasuryPda;
// V4: User stats PDA
const getUserStatsPda = (user) => {
    return web3_js_1.PublicKey.findProgramAddressSync([Buffer.from(constants_1.USER_STATS_SEED), user.toBuffer()], constants_1.PROGRAM_ID);
};
exports.getUserStatsPda = getUserStatsPda;
// V10: Star record PDA (per user-token, not user-creator)
const getStarRecordPda = (user, mint) => {
    return web3_js_1.PublicKey.findProgramAddressSync([Buffer.from(constants_1.STAR_RECORD_SEED), user.toBuffer(), mint.toBuffer()], constants_1.PROGRAM_ID);
};
exports.getStarRecordPda = getStarRecordPda;
// V2.4: Loan position PDA (per user-token)
const getLoanPositionPda = (mint, borrower) => {
    return web3_js_1.PublicKey.findProgramAddressSync([Buffer.from(constants_1.LOAN_SEED), mint.toBuffer(), borrower.toBuffer()], constants_1.PROGRAM_ID);
};
exports.getLoanPositionPda = getLoanPositionPda;
// V2.4: Collateral vault PDA (per token)
const getCollateralVaultPda = (mint) => {
    return web3_js_1.PublicKey.findProgramAddressSync([Buffer.from(constants_1.COLLATERAL_VAULT_SEED), mint.toBuffer()], constants_1.PROGRAM_ID);
};
exports.getCollateralVaultPda = getCollateralVaultPda;
// V2.0: Torch Vault PDA (per creator)
const getTorchVaultPda = (creator) => {
    return web3_js_1.PublicKey.findProgramAddressSync([Buffer.from(constants_1.TORCH_VAULT_SEED), creator.toBuffer()], constants_1.PROGRAM_ID);
};
exports.getTorchVaultPda = getTorchVaultPda;
// V2.0: Vault Wallet Link PDA (per wallet)
const getVaultWalletLinkPda = (wallet) => {
    return web3_js_1.PublicKey.findProgramAddressSync([Buffer.from(constants_1.VAULT_WALLET_LINK_SEED), wallet.toBuffer()], constants_1.PROGRAM_ID);
};
exports.getVaultWalletLinkPda = getVaultWalletLinkPda;
// Get program instance
const getProgram = (provider) => {
    return new anchor_1.Program(torch_market_json_1.default, provider);
};
exports.getProgram = getProgram;
// Calculate tokens out for a given SOL amount (V2.3: dynamic treasury rate 20%→5%)
const calculateTokensOut = (solAmount, virtualSolReserves, virtualTokenReserves, realSolReserves = BigInt(0), // V2.3: needed for dynamic rate calculation
protocolFeeBps = 100, // 1% protocol fee (75% protocol treasury, 25% dev)
treasuryFeeBps = 100) => {
    // Calculate protocol fee (1%)
    const protocolFee = (solAmount * BigInt(protocolFeeBps)) / BigInt(10000);
    // Calculate treasury fee (1%)
    const treasuryFee = (solAmount * BigInt(treasuryFeeBps)) / BigInt(10000);
    const solAfterFees = solAmount - protocolFee - treasuryFee;
    // V2.3: Dynamic treasury rate - decays from 20% to 5% as bonding progresses
    const TREASURY_MAX_BPS = 2000; // 20%
    const TREASURY_MIN_BPS = 500; // 5%
    const BONDING_TARGET = BigInt('200000000000'); // 200 SOL in lamports
    const rateRange = BigInt(TREASURY_MAX_BPS - TREASURY_MIN_BPS);
    const decay = (realSolReserves * rateRange) / BONDING_TARGET;
    const treasuryRateBps = Math.max(TREASURY_MAX_BPS - Number(decay), TREASURY_MIN_BPS);
    // Split remaining SOL using dynamic rate
    const solToTreasurySplit = (solAfterFees * BigInt(treasuryRateBps)) / BigInt(10000);
    const solToCurve = solAfterFees - solToTreasurySplit;
    // Total to treasury = flat fee + dynamic split
    const solToTreasury = treasuryFee + solToTreasurySplit;
    // Calculate tokens using constant product formula (based on SOL going to curve)
    const tokensOut = (virtualTokenReserves * solToCurve) / (virtualSolReserves + solToCurve);
    // Split tokens: 90% to user, 10% to community treasury
    // No permanent burn during bonding - community votes on treasury tokens at migration
    const tokensToUser = (tokensOut * BigInt(9000)) / BigInt(10000);
    const tokensToCommunity = tokensOut - tokensToUser;
    return {
        tokensOut,
        tokensToUser,
        tokensToCommunity,
        protocolFee,
        treasuryFee,
        solToCurve,
        solToTreasury,
        treasuryRateBps,
    };
};
exports.calculateTokensOut = calculateTokensOut;
// Calculate SOL out for a given token amount (no sell fee)
const calculateSolOut = (tokenAmount, virtualSolReserves, virtualTokenReserves) => {
    // Calculate SOL using inverse formula
    const solOut = (virtualSolReserves * tokenAmount) / (virtualTokenReserves + tokenAmount);
    // No fees on sells - user gets full amount
    return { solOut, solToUser: solOut };
};
exports.calculateSolOut = calculateSolOut;
// Calculate current token price in SOL
const calculatePrice = (virtualSolReserves, virtualTokenReserves) => {
    // Price = virtualSol / virtualTokens
    return Number(virtualSolReserves) / Number(virtualTokenReserves);
};
exports.calculatePrice = calculatePrice;
// Calculate bonding progress percentage
const calculateBondingProgress = (realSolReserves) => {
    const target = BigInt('200000000000'); // 200 SOL in lamports
    if (realSolReserves >= target)
        return 100;
    return (Number(realSolReserves) / Number(target)) * 100;
};
exports.calculateBondingProgress = calculateBondingProgress;
// ============================================================================
// RAYDIUM CPMM PDA DERIVATION (V5)
// ============================================================================
// Order tokens for Raydium (token_0 < token_1 by pubkey bytes)
const orderTokensForRaydium = (tokenA, tokenB) => {
    const aBytes = tokenA.toBuffer();
    const bBytes = tokenB.toBuffer();
    for (let i = 0; i < 32; i++) {
        if (aBytes[i] < bBytes[i]) {
            return { token0: tokenA, token1: tokenB, isToken0First: true };
        }
        else if (aBytes[i] > bBytes[i]) {
            return { token0: tokenB, token1: tokenA, isToken0First: false };
        }
    }
    // Equal - shouldn't happen
    return { token0: tokenA, token1: tokenB, isToken0First: true };
};
exports.orderTokensForRaydium = orderTokensForRaydium;
// Raydium authority PDA
const getRaydiumAuthorityPda = () => {
    return web3_js_1.PublicKey.findProgramAddressSync([Buffer.from('vault_and_lp_mint_auth_seed')], constants_1.RAYDIUM_CPMM_PROGRAM);
};
exports.getRaydiumAuthorityPda = getRaydiumAuthorityPda;
// Raydium pool state PDA
const getRaydiumPoolStatePda = (ammConfig, token0Mint, token1Mint) => {
    return web3_js_1.PublicKey.findProgramAddressSync([Buffer.from('pool'), ammConfig.toBuffer(), token0Mint.toBuffer(), token1Mint.toBuffer()], constants_1.RAYDIUM_CPMM_PROGRAM);
};
exports.getRaydiumPoolStatePda = getRaydiumPoolStatePda;
// Raydium LP mint PDA
const getRaydiumLpMintPda = (poolState) => {
    return web3_js_1.PublicKey.findProgramAddressSync([Buffer.from('pool_lp_mint'), poolState.toBuffer()], constants_1.RAYDIUM_CPMM_PROGRAM);
};
exports.getRaydiumLpMintPda = getRaydiumLpMintPda;
// Raydium pool vault PDA
const getRaydiumVaultPda = (poolState, tokenMint) => {
    return web3_js_1.PublicKey.findProgramAddressSync([Buffer.from('pool_vault'), poolState.toBuffer(), tokenMint.toBuffer()], constants_1.RAYDIUM_CPMM_PROGRAM);
};
exports.getRaydiumVaultPda = getRaydiumVaultPda;
// Raydium observation state PDA
const getRaydiumObservationPda = (poolState) => {
    return web3_js_1.PublicKey.findProgramAddressSync([Buffer.from('observation'), poolState.toBuffer()], constants_1.RAYDIUM_CPMM_PROGRAM);
};
exports.getRaydiumObservationPda = getRaydiumObservationPda;
// Get all Raydium accounts needed for migration
const getRaydiumMigrationAccounts = (tokenMint) => {
    const { token0, token1, isToken0First } = (0, exports.orderTokensForRaydium)(constants_1.WSOL_MINT, tokenMint);
    const isWsolToken0 = isToken0First;
    const [raydiumAuthority] = (0, exports.getRaydiumAuthorityPda)();
    const [poolState] = (0, exports.getRaydiumPoolStatePda)(constants_1.RAYDIUM_AMM_CONFIG, token0, token1);
    const [lpMint] = (0, exports.getRaydiumLpMintPda)(poolState);
    const [token0Vault] = (0, exports.getRaydiumVaultPda)(poolState, token0);
    const [token1Vault] = (0, exports.getRaydiumVaultPda)(poolState, token1);
    const [observationState] = (0, exports.getRaydiumObservationPda)(poolState);
    return {
        token0,
        token1,
        isWsolToken0,
        raydiumAuthority,
        poolState,
        lpMint,
        token0Vault,
        token1Vault,
        observationState,
    };
};
exports.getRaydiumMigrationAccounts = getRaydiumMigrationAccounts;
//# sourceMappingURL=program.js.map
```

### lib/torchsdk/quotes.js

```javascript
"use strict";
/**
 * Quote calculations
 *
 * Get expected output for buy/sell operations.
 */
Object.defineProperty(exports, "__esModule", { value: true });
exports.getSellQuote = exports.getBuyQuote = void 0;
const web3_js_1 = require("@solana/web3.js");
const program_1 = require("./program");
const constants_1 = require("./constants");
const tokens_1 = require("./tokens");
/**
 * Get a buy quote: how many tokens for a given SOL amount.
 */
const getBuyQuote = async (connection, mintStr, amountSolLamports) => {
    const mint = new web3_js_1.PublicKey(mintStr);
    const tokenData = await (0, tokens_1.fetchTokenRaw)(connection, mint);
    if (!tokenData) {
        throw new Error(`Token not found: ${mintStr}`);
    }
    const { bondingCurve } = tokenData;
    if (bondingCurve.bonding_complete) {
        throw new Error('Bonding curve complete, trade on DEX');
    }
    const virtualSol = BigInt(bondingCurve.virtual_sol_reserves.toString());
    const virtualTokens = BigInt(bondingCurve.virtual_token_reserves.toString());
    const realSol = BigInt(bondingCurve.real_sol_reserves.toString());
    const amountSol = BigInt(amountSolLamports);
    const result = (0, program_1.calculateTokensOut)(amountSol, virtualSol, virtualTokens, realSol);
    const priceBefore = (0, program_1.calculatePrice)(virtualSol, virtualTokens);
    const priceAfter = (0, program_1.calculatePrice)(virtualSol + result.solToCurve, virtualTokens - result.tokensOut);
    const priceImpact = ((priceAfter - priceBefore) / priceBefore) * 100;
    const minOutput = (result.tokensToUser * BigInt(99)) / BigInt(100);
    return {
        input_sol: Number(amountSol),
        output_tokens: Number(result.tokensOut),
        tokens_to_user: Number(result.tokensToUser),
        tokens_to_treasury: Number(result.tokensToCommunity),
        protocol_fee_sol: Number(result.protocolFee),
        price_per_token_sol: (priceBefore * constants_1.TOKEN_MULTIPLIER) / constants_1.LAMPORTS_PER_SOL,
        price_impact_percent: priceImpact,
        min_output_tokens: Number(minOutput),
    };
};
exports.getBuyQuote = getBuyQuote;
/**
 * Get a sell quote: how much SOL for a given token amount.
 */
const getSellQuote = async (connection, mintStr, amountTokens) => {
    const mint = new web3_js_1.PublicKey(mintStr);
    const tokenData = await (0, tokens_1.fetchTokenRaw)(connection, mint);
    if (!tokenData) {
        throw new Error(`Token not found: ${mintStr}`);
    }
    const { bondingCurve } = tokenData;
    if (bondingCurve.bonding_complete) {
        throw new Error('Bonding curve complete, trade on DEX');
    }
    const virtualSol = BigInt(bondingCurve.virtual_sol_reserves.toString());
    const virtualTokens = BigInt(bondingCurve.virtual_token_reserves.toString());
    const tokenAmount = BigInt(amountTokens);
    const result = (0, program_1.calculateSolOut)(tokenAmount, virtualSol, virtualTokens);
    const priceBefore = (0, program_1.calculatePrice)(virtualSol, virtualTokens);
    const priceAfter = (0, program_1.calculatePrice)(virtualSol - result.solOut, virtualTokens + tokenAmount);
    const priceImpact = ((priceBefore - priceAfter) / priceBefore) * 100;
    const minOutput = (result.solToUser * BigInt(99)) / BigInt(100);
    return {
        input_tokens: Number(tokenAmount),
        output_sol: Number(result.solToUser),
        protocol_fee_sol: 0,
        price_per_token_sol: (priceBefore * constants_1.TOKEN_MULTIPLIER) / constants_1.LAMPORTS_PER_SOL,
        price_impact_percent: priceImpact,
        min_output_sol: Number(minOutput),
    };
};
exports.getSellQuote = getSellQuote;
//# sourceMappingURL=quotes.js.map
```

### lib/torchsdk/said.js

```javascript
"use strict";
/**
 * SAID Protocol integration
 *
 * Verify wallet reputation and confirm transactions for SAID feedback.
 */
Object.defineProperty(exports, "__esModule", { value: true });
exports.confirmTransaction = exports.verifySaid = void 0;
const constants_1 = require("./constants");
const SAID_API_URL = 'https://api.saidprotocol.com/api';
// ============================================================================
// Verify
// ============================================================================
/**
 * Check SAID verification status for a wallet.
 *
 * @param wallet - Wallet address to verify
 * @returns Verification status including trust tier
 */
const verifySaid = async (wallet) => {
    try {
        const res = await fetch(`${SAID_API_URL}/verify/${wallet}`);
        const data = (await res.json());
        return {
            verified: data.verified ?? false,
            trustTier: data.trustTier ?? null,
            name: data.name,
        };
    }
    catch {
        return { verified: false, trustTier: null };
    }
};
exports.verifySaid = verifySaid;
// ============================================================================
// Confirm
// ============================================================================
/**
 * Confirm a transaction on-chain and determine event type.
 *
 * After an agent submits a transaction, call this to verify it succeeded
 * and determine the event type for reputation tracking.
 *
 * @param connection - Solana RPC connection
 * @param signature - Transaction signature to confirm
 * @param wallet - Wallet address that signed the transaction
 * @returns Confirmation result with event type
 */
const confirmTransaction = async (connection, signature, wallet) => {
    const tx = await connection.getParsedTransaction(signature, {
        maxSupportedTransactionVersion: 0,
        commitment: 'confirmed',
    });
    if (!tx)
        throw new Error('Transaction not found or not confirmed');
    if (tx.meta?.err)
        throw new Error('Transaction failed on-chain');
    // Verify wallet was a signer
    const signers = tx.transaction.message.accountKeys
        .filter((key) => key.signer)
        .map((key) => key.pubkey.toString());
    if (!signers.includes(wallet)) {
        throw new Error('Wallet was not a signer on this transaction');
    }
    // Find Torch Market instructions
    const torchInstructions = tx.transaction.message.instructions.filter((ix) => {
        const programId = 'programId' in ix ? ix.programId.toString() : '';
        return programId === constants_1.PROGRAM_ID.toString();
    });
    if (torchInstructions.length === 0) {
        throw new Error('Transaction does not involve Torch Market');
    }
    // Determine event type from logs
    const logs = tx.meta?.logMessages || [];
    const isCreateToken = logs.some((log) => log.includes('Instruction: CreateToken') || log.includes('create_token'));
    const isBuy = logs.some((log) => log.includes('Instruction: Buy') || log.includes('Program log: Buy'));
    const isSell = logs.some((log) => log.includes('Instruction: Sell') || log.includes('Program log: Sell'));
    const isVote = logs.some((log) => log.includes('Instruction: Vote') || log.includes('Program log: Vote'));
    let event_type = 'unknown';
    if (isCreateToken)
        event_type = 'token_launch';
    else if (isBuy || isSell)
        event_type = 'trade_complete';
    else if (isVote)
        event_type = 'governance_vote';
    return { confirmed: true, event_type };
};
exports.confirmTransaction = confirmTransaction;
//# sourceMappingURL=said.js.map
```

### lib/torchsdk/tokens.js

```javascript
"use strict";
/**
 * Token data fetching
 *
 * Read-only functions for querying token state from Solana.
 */
var __createBinding = (this && this.__createBinding) || (Object.create ? (function(o, m, k, k2) {
    if (k2 === undefined) k2 = k;
    var desc = Object.getOwnPropertyDescriptor(m, k);
    if (!desc || ("get" in desc ? !m.__esModule : desc.writable || desc.configurable)) {
      desc = { enumerable: true, get: function() { return m[k]; } };
    }
    Object.defineProperty(o, k2, desc);
}) : (function(o, m, k, k2) {
    if (k2 === undefined) k2 = k;
    o[k2] = m[k];
}));
var __setModuleDefault = (this && this.__setModuleDefault) || (Object.create ? (function(o, v) {
    Object.defineProperty(o, "default", { enumerable: true, value: v });
}) : function(o, v) {
    o["default"] = v;
});
var __importStar = (this && this.__importStar) || (function () {
    var ownKeys = function(o) {
        ownKeys = Object.getOwnPropertyNames || function (o) {
            var ar = [];
            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;
            return ar;
        };
        return ownKeys(o);
    };
    return function (mod) {
        if (mod && mod.__esModule) return mod;
        var result = {};
        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
        __setModuleDefault(result, mod);
        return result;
    };
})();
var __importDefault = (this && this.__importDefault) || function (mod) {
    return (mod && mod.__esModule) ? mod : { "default": mod };
};
Object.defineProperty(exports, "__esModule", { value: true });
exports.fetchTokenRaw = exports.getVaultWalletLink = exports.getVaultForWallet = exports.getVault = exports.getLoanPosition = exports.getLendingInfo = exports.getMessages = exports.getHolders = exports.getToken = exports.getTokens = void 0;
const web3_js_1 = require("@solana/web3.js");
const anchor_1 = require("@coral-xyz/anchor");
const spl_token_1 = require("@solana/spl-token");
const program_1 = require("./program");
const constants_1 = require("./constants");
const gateway_1 = require("./gateway");
const torch_market_json_1 = __importDefault(require("./torch_market.json"));
const getTokenStatus = (bc) => {
    if (bc.migrated)
        return 'migrated';
    if (bc.bonding_complete)
        return 'complete';
    return 'bonding';
};
const fetchAllRawTokens = async (connection) => {
    const coder = new anchor_1.BorshCoder(torch_market_json_1.default);
    const accounts = await connection.getProgramAccounts(constants_1.PROGRAM_ID, {
        filters: [{ memcmp: { offset: 0, bytes: '4y6pru6YvC7' } }],
    });
    const tokens = [];
    for (const acc of accounts) {
        try {
            const decoded = coder.accounts.decode('BondingCurve', acc.account.data);
            const mintStr = decoded.mint.toString();
            if (constants_1.BLACKLISTED_MINTS.includes(mintStr))
                continue;
            if (decoded.reclaimed)
                continue;
            tokens.push({
                mint: mintStr,
                bondingCurve: decoded,
            });
        }
        catch {
            // Not a bonding curve account
        }
    }
    return tokens;
};
const toTokenSummary = (raw) => {
    const bc = raw.bondingCurve;
    const virtualSol = BigInt(bc.virtual_sol_reserves.toString());
    const virtualTokens = BigInt(bc.virtual_token_reserves.toString());
    const realSol = BigInt(bc.real_sol_reserves.toString());
    const realTokens = BigInt(bc.real_token_reserves.toString());
    const voteVault = BigInt(bc.vote_vault_balance.toString());
    const price = (0, program_1.calculatePrice)(virtualSol, virtualTokens);
    const priceInSol = (price * constants_1.TOKEN_MULTIPLIER) / constants_1.LAMPORTS_PER_SOL;
    const circulating = constants_1.TOTAL_SUPPLY - realTokens - voteVault;
    const marketCapSol = (priceInSol * Number(circulating)) / constants_1.TOKEN_MULTIPLIER;
    return {
        mint: raw.mint,
        name: (0, program_1.decodeString)(bc.name),
        symbol: (0, program_1.decodeString)(bc.symbol),
        status: getTokenStatus(bc),
        price_sol: priceInSol,
        market_cap_sol: marketCapSol,
        progress_percent: (0, program_1.calculateBondingProgress)(realSol),
        holders: null,
        created_at: 0,
    };
};
const filterAndSort = (tokens, params) => {
    let filtered = [...tokens];
    if (params.status && params.status !== 'all') {
        filtered = filtered.filter((t) => getTokenStatus(t.bondingCurve) === params.status);
    }
    switch (params.sort) {
        case 'marketcap':
        case 'volume':
            filtered.sort((a, b) => {
                const aR = BigInt(a.bondingCurve.real_sol_reserves.toString());
                const bR = BigInt(b.bondingCurve.real_sol_reserves.toString());
                return bR > aR ? 1 : bR < aR ? -1 : 0;
            });
            break;
        case 'newest':
        default:
            filtered.sort((a, b) => {
                const aA = BigInt(a.bondingCurve.last_activity_slot.toString());
                const bA = BigInt(b.bondingCurve.last_activity_slot.toString());
                return bA > aA ? 1 : bA < aA ? -1 : 0;
            });
            break;
    }
    const offset = params.offset || 0;
    const limit = Math.min(params.limit || 50, 100);
    return filtered.slice(offset, offset + limit);
};
const buildTokenDetail = (mint, bc, treasury, metadata, holdersCount, solPriceUsd, saidVerification, warnings) => {
    const virtualSol = BigInt(bc.virtual_sol_reserves.toString());
    const virtualTokens = BigInt(bc.virtual_token_reserves.toString());
    const realSol = BigInt(bc.real_sol_reserves.toString());
    const realTokens = BigInt(bc.real_token_reserves.toString());
    const voteVault = BigInt(bc.vote_vault_balance.toString());
    const burned = BigInt(bc.permanently_burned_tokens?.toString() || '0');
    const price = (0, program_1.calculatePrice)(virtualSol, virtualTokens);
    const priceInSol = (price * constants_1.TOKEN_MULTIPLIER) / constants_1.LAMPORTS_PER_SOL;
    const circulating = constants_1.TOTAL_SUPPLY - realTokens - voteVault;
    const marketCapSol = (priceInSol * Number(circulating)) / constants_1.TOKEN_MULTIPLIER;
    const treasurySol = treasury ? Number(treasury.sol_balance.toString()) / constants_1.LAMPORTS_PER_SOL : 0;
    const treasuryTokens = treasury ? Number(treasury.tokens_held.toString()) / constants_1.TOKEN_MULTIPLIER : 0;
    const boughtBack = treasury ? Number(treasury.total_bought_back.toString()) / constants_1.TOKEN_MULTIPLIER : 0;
    const buybackCount = treasury ? Number(treasury.buyback_count.toString()) : 0;
    const stars = treasury ? Number(treasury.total_stars.toString()) : 0;
    return {
        mint,
        name: (0, program_1.decodeString)(bc.name),
        symbol: (0, program_1.decodeString)(bc.symbol),
        description: metadata?.description,
        image: metadata?.image,
        status: getTokenStatus(bc),
        price_sol: priceInSol,
        price_usd: solPriceUsd ? priceInSol * solPriceUsd : undefined,
        market_cap_sol: marketCapSol,
        market_cap_usd: solPriceUsd ? marketCapSol * solPriceUsd : undefined,
        progress_percent: (0, program_1.calculateBondingProgress)(realSol),
        sol_raised: Number(realSol) / constants_1.LAMPORTS_PER_SOL,
        sol_target: 200,
        total_supply: Number(constants_1.TOTAL_SUPPLY) / constants_1.TOKEN_MULTIPLIER,
        circulating_supply: Number(circulating) / constants_1.TOKEN_MULTIPLIER,
        tokens_in_curve: Number(realTokens) / constants_1.TOKEN_MULTIPLIER,
        tokens_in_vote_vault: Number(voteVault) / constants_1.TOKEN_MULTIPLIER,
        tokens_burned: Number(burned) / constants_1.TOKEN_MULTIPLIER,
        treasury_sol_balance: treasurySol,
        treasury_token_balance: treasuryTokens,
        total_bought_back: boughtBack,
        buyback_count: buybackCount,
        votes_return: Number(bc.votes_return.toString()),
        votes_burn: Number(bc.votes_burn.toString()),
        creator: bc.creator.toString(),
        holders: holdersCount ?? null,
        stars,
        created_at: 0,
        last_activity_at: Number(bc.last_activity_slot.toString()),
        twitter: metadata?.twitter,
        telegram: metadata?.telegram,
        website: metadata?.website,
        creator_verified: saidVerification?.verified,
        creator_trust_tier: saidVerification?.trustTier,
        creator_said_name: saidVerification?.name,
        creator_badge_url: saidVerification?.verified
            ? `https://api.saidprotocol.com/api/badge/${bc.creator.toString()}.svg`
            : undefined,
        ...(warnings && warnings.length > 0 ? { warnings } : {}),
    };
};
// Internal: fetch single token on-chain data
const fetchTokenRaw = async (connection, mint) => {
    const coder = new anchor_1.BorshCoder(torch_market_json_1.default);
    const [bondingCurvePda] = (0, program_1.getBondingCurvePda)(mint);
    const [treasuryPda] = (0, program_1.getTokenTreasuryPda)(mint);
    const [bcAccount, treasuryAccount] = await Promise.all([
        connection.getAccountInfo(bondingCurvePda),
        connection.getAccountInfo(treasuryPda),
    ]);
    if (!bcAccount)
        return null;
    const bondingCurve = coder.accounts.decode('BondingCurve', bcAccount.data);
    let treasury = null;
    if (treasuryAccount) {
        treasury = coder.accounts.decode('Treasury', treasuryAccount.data);
    }
    return { bondingCurve, treasury };
};
exports.fetchTokenRaw = fetchTokenRaw;
// ============================================================================
// Public API
// ============================================================================
/**
 * List tokens with optional filtering and sorting.
 */
const getTokens = async (connection, params = {}) => {
    const allTokens = await fetchAllRawTokens(connection);
    const filtered = filterAndSort(allTokens, params);
    const summaries = filtered.map(toTokenSummary);
    return {
        tokens: summaries,
        total: allTokens.length,
        limit: params.limit || 50,
        offset: params.offset || 0,
    };
};
exports.getTokens = getTokens;
/**
 * Get detailed info for a single token.
 */
const getToken = async (connection, mintStr) => {
    const mint = new web3_js_1.PublicKey(mintStr);
    const tokenData = await fetchTokenRaw(connection, mint);
    if (!tokenData) {
        throw new Error(`Token not found: ${mintStr}`);
    }
    const { bondingCurve, treasury } = tokenData;
    const warnings = [];
    // Fetch metadata from URI
    let metadata;
    const uri = (0, program_1.decodeString)(bondingCurve.uri);
    if (uri) {
        try {
            const res = await (0, gateway_1.fetchWithFallback)(uri);
            const data = (await res.json());
            metadata = {
                description: data.description,
                image: data.image && (0, gateway_1.isIrysUrl)(data.image) ? (0, gateway_1.irysToUploader)(data.image) : data.image,
                twitter: data.twitter,
                telegram: data.telegram,
                website: data.website,
            };
        }
        catch (e) {
            warnings.push(`Metadata fetch failed: ${e instanceof Error ? e.message : String(e)}`);
        }
    }
    // Fetch holders count
    let holdersCount = null;
    try {
        const holders = await connection.getTokenLargestAccounts(mint, 'confirmed');
        holdersCount = holders.value.filter((a) => a.uiAmount && a.uiAmount > 0).length;
    }
    catch (e) {
        warnings.push(`Holders fetch failed: ${e instanceof Error ? e.message : String(e)}`);
    }
    // Fetch SOL price
    let solPriceUsd;
    try {
        const res = await fetch('https://api.coingecko.com/api/v3/simple/price?ids=solana&vs_currencies=usd');
        const data = (await res.json());
        solPriceUsd = data?.solana?.usd;
    }
    catch (e) {
        warnings.push(`SOL price fetch failed: ${e instanceof Error ? e.message : String(e)}`);
    }
    return buildTokenDetail(mintStr, bondingCurve, treasury, metadata, holdersCount, solPriceUsd, undefined, warnings);
};
exports.getToken = getToken;
/**
 * Get top holders for a token.
 */
const getHolders = async (connection, mintStr, limit = 20) => {
    const mint = new web3_js_1.PublicKey(mintStr);
    const safeLimit = Math.min(limit, 100);
    // Build excluded addresses (pools/vaults)
    const excluded = new Set();
    const [bondingCurvePda] = (0, program_1.getBondingCurvePda)(mint);
    const bondingCurveVault = (0, spl_token_1.getAssociatedTokenAddressSync)(mint, bondingCurvePda, true, constants_1.TOKEN_2022_PROGRAM_ID);
    excluded.add(bondingCurveVault.toString());
    const [treasuryPda] = (0, program_1.getTokenTreasuryPda)(mint);
    const treasuryVault = (0, spl_token_1.getAssociatedTokenAddressSync)(mint, treasuryPda, true, constants_1.TOKEN_2022_PROGRAM_ID);
    excluded.add(treasuryVault.toString());
    try {
        const raydiumAccounts = (0, program_1.getRaydiumMigrationAccounts)(mint);
        excluded.add(raydiumAccounts.token0Vault.toString());
        excluded.add(raydiumAccounts.token1Vault.toString());
    }
    catch {
        // Ignore
    }
    const response = await connection.getTokenLargestAccounts(mint, 'confirmed');
    const totalSupply = BigInt(1000000000) * BigInt(10 ** constants_1.TOKEN_DECIMALS);
    const filteredAccounts = response.value
        .filter((account) => account.uiAmount && account.uiAmount > 0)
        .filter((account) => !excluded.has(account.address.toString()))
        .slice(0, safeLimit);
    const accountInfos = await connection.getMultipleParsedAccounts(filteredAccounts.map((a) => a.address));
    const holders = filteredAccounts.map((account, i) => {
        const parsed = accountInfos.value[i]?.data;
        const owner = parsed && 'parsed' in parsed ? parsed.parsed?.info?.owner : null;
        return {
            address: owner || account.address.toString(),
            balance: Number(account.amount) / 10 ** constants_1.TOKEN_DECIMALS,
            percentage: (Number(account.amount) / Number(totalSupply)) * 100,
        };
    });
    return {
        holders,
        total_holders: response.value.filter((a) => a.uiAmount && a.uiAmount > 0 && !excluded.has(a.address.toString())).length,
    };
};
exports.getHolders = getHolders;
/**
 * Get messages (memos) for a token.
 */
const getMessages = async (connection, mintStr, limit = 50) => {
    const mint = new web3_js_1.PublicKey(mintStr);
    const safeLimit = Math.min(limit, 100);
    const [bondingCurvePda] = (0, program_1.getBondingCurvePda)(mint);
    const signatures = await connection.getSignaturesForAddress(bondingCurvePda, { limit: 500 }, 'confirmed');
    const messages = [];
    for (const sig of signatures) {
        if (messages.length >= safeLimit)
            break;
        try {
            const tx = await connection.getParsedTransaction(sig.signature, {
                maxSupportedTransactionVersion: 0,
            });
            if (!tx?.meta || tx.meta.err)
                continue;
            for (const ix of tx.transaction.message.instructions) {
                const programId = 'programId' in ix ? ix.programId.toString() : '';
                const programName = 'program' in ix ? ix.program : '';
                const isMemo = programId === constants_1.MEMO_PROGRAM_ID.toString() ||
                    programId === 'MemoSq4gqABAXKb96qnH8TysNcWxMyWCqXgDLGmfcHr' ||
                    programName === 'spl-memo';
                if (isMemo) {
                    let memoText = '';
                    if ('parsed' in ix) {
                        memoText = typeof ix.parsed === 'string' ? ix.parsed : JSON.stringify(ix.parsed);
                    }
                    else if ('data' in ix && typeof ix.data === 'string') {
                        try {
                            const bs58 = await Promise.resolve().then(() => __importStar(require('bs58')));
                            const decoded = bs58.default.decode(ix.data);
                            memoText = new TextDecoder().decode(decoded);
                        }
                        catch {
                            memoText = ix.data;
                        }
                    }
                    if (memoText && memoText.trim()) {
                        const sender = tx.transaction.message.accountKeys[0]?.pubkey?.toString() || 'Unknown';
                        messages.push({
                            signature: sig.signature,
                            memo: memoText.trim(),
                            sender,
                            timestamp: sig.blockTime || 0,
                        });
                        break;
                    }
                }
            }
        }
        catch {
            // Skip failed parsing
        }
    }
    return { messages, total: messages.length };
};
exports.getMessages = getMessages;
// ============================================================================
// Lending (V2.4)
// ============================================================================
// Lending constants (matching the Rust program)
const INTEREST_RATE_BPS = 200; // 2% per epoch
const MAX_LTV_BPS = 5000; // 50%
const LIQUIDATION_THRESHOLD_BPS = 6500; // 65%
const LIQUIDATION_BONUS_BPS = 1000; // 10%
/**
 * Get lending info for a migrated token.
 *
 * Returns interest rates, LTV limits, and active loan statistics.
 * Lending is available on all migrated tokens with treasury SOL.
 */
const getLendingInfo = async (connection, mintStr) => {
    const mint = new web3_js_1.PublicKey(mintStr);
    const tokenData = await fetchTokenRaw(connection, mint);
    if (!tokenData)
        throw new Error(`Token not found: ${mintStr}`);
    const { bondingCurve, treasury } = tokenData;
    if (!bondingCurve.migrated)
        throw new Error('Token not yet migrated, lending not available');
    const treasurySol = treasury ? Number(treasury.sol_balance.toString()) : 0;
    // Scan for active loan positions via collateral vault balance
    const [collateralVaultPda] = (0, program_1.getCollateralVaultPda)(mint);
    const vaultInfo = await connection.getAccountInfo(collateralVaultPda);
    // Count active loans by scanning LoanPosition accounts
    let activeLoans = 0;
    let totalSolLent = 0;
    const warnings = [];
    try {
        const loanDiscriminator = Buffer.from([45, 172, 28, 194, 82, 206, 243, 190]);
        const accounts = await connection.getProgramAccounts(constants_1.PROGRAM_ID, {
            filters: [
                { memcmp: { offset: 0, bytes: loanDiscriminator.toString('base64') } },
                { memcmp: { offset: 8 + 32, bytes: mint.toBase58() } }, // mint at offset 40
            ],
            dataSlice: { offset: 8 + 32 + 32, length: 16 }, // collateral_amount + borrowed_amount
        });
        for (const acc of accounts) {
            try {
                // Read borrowed_amount (u64 at offset 8 within the slice)
                const borrowed = acc.account.data.readBigUInt64LE(8);
                if (borrowed > BigInt(0)) {
                    activeLoans = (activeLoans ?? 0) + 1;
                    totalSolLent = (totalSolLent ?? 0) + Number(borrowed);
                }
            }
            catch {
                // Skip malformed accounts
            }
        }
    }
    catch (e) {
        activeLoans = null;
        totalSolLent = null;
        warnings.push(`Loan enumeration failed: ${e instanceof Error ? e.message : String(e)}`);
    }
    return {
        interest_rate_bps: INTEREST_RATE_BPS,
        max_ltv_bps: MAX_LTV_BPS,
        liquidation_threshold_bps: LIQUIDATION_THRESHOLD_BPS,
        liquidation_bonus_bps: LIQUIDATION_BONUS_BPS,
        total_sol_lent: totalSolLent,
        active_loans: activeLoans,
        treasury_sol_available: treasurySol,
        ...(warnings.length > 0 ? { warnings } : {}),
    };
};
exports.getLendingInfo = getLendingInfo;
/**
 * Get loan position for a wallet on a specific token.
 *
 * Returns collateral locked, SOL owed, health status, etc.
 * Returns health="none" if no active loan exists.
 */
const getLoanPosition = async (connection, mintStr, walletStr) => {
    const mint = new web3_js_1.PublicKey(mintStr);
    const wallet = new web3_js_1.PublicKey(walletStr);
    const coder = new anchor_1.BorshCoder(torch_market_json_1.default);
    const [loanPositionPda] = (0, program_1.getLoanPositionPda)(mint, wallet);
    const accountInfo = await connection.getAccountInfo(loanPositionPda);
    if (!accountInfo) {
        return {
            collateral_amount: 0,
            borrowed_amount: 0,
            accrued_interest: 0,
            total_owed: 0,
            collateral_value_sol: 0,
            current_ltv_bps: 0,
            health: 'none',
        };
    }
    const loan = coder.accounts.decode('LoanPosition', accountInfo.data);
    const collateral = Number(loan.collateral_amount.toString());
    const borrowed = Number(loan.borrowed_amount.toString());
    const interest = Number(loan.accrued_interest.toString());
    const totalOwed = borrowed + interest;
    // Get collateral value from Raydium pool price
    let collateralValueSol = 0;
    const warnings = [];
    try {
        const raydium = (0, program_1.getRaydiumMigrationAccounts)(mint);
        const [vault0Info, vault1Info] = await Promise.all([
            connection.getTokenAccountBalance(raydium.token0Vault),
            connection.getTokenAccountBalance(raydium.token1Vault),
        ]);
        const vault0Amount = Number(vault0Info.value.amount);
        const vault1Amount = Number(vault1Info.value.amount);
        // Determine which vault is SOL and which is token
        if (raydium.isWsolToken0) {
            // token0 = WSOL, token1 = token
            const solReserves = vault0Amount;
            const tokenReserves = vault1Amount;
            if (tokenReserves > 0) {
                collateralValueSol = (collateral * solReserves) / tokenReserves;
            }
        }
        else {
            // token0 = token, token1 = WSOL
            const solReserves = vault1Amount;
            const tokenReserves = vault0Amount;
            if (tokenReserves > 0) {
                collateralValueSol = (collateral * solReserves) / tokenReserves;
            }
        }
    }
    catch (e) {
        collateralValueSol = null;
        warnings.push(`Collateral valuation failed: ${e instanceof Error ? e.message : String(e)}`);
    }
    let currentLtvBps;
    if (collateralValueSol === null) {
        currentLtvBps = null;
    }
    else if (collateralValueSol > 0) {
        currentLtvBps = Math.floor((totalOwed / collateralValueSol) * 10000);
    }
    else {
        currentLtvBps = totalOwed > 0 ? 10000 : 0;
    }
    let health;
    if (borrowed === 0 && interest === 0) {
        health = 'none';
    }
    else if (currentLtvBps === null) {
        health = 'healthy';
    }
    else if (currentLtvBps >= LIQUIDATION_THRESHOLD_BPS) {
        health = 'liquidatable';
    }
    else if (currentLtvBps >= MAX_LTV_BPS) {
        health = 'at_risk';
    }
    else {
        health = 'healthy';
    }
    return {
        collateral_amount: collateral,
        borrowed_amount: borrowed,
        accrued_interest: interest,
        total_owed: totalOwed,
        collateral_value_sol: collateralValueSol,
        current_ltv_bps: currentLtvBps,
        health,
        ...(warnings.length > 0 ? { warnings } : {}),
    };
};
exports.getLoanPosition = getLoanPosition;
// ============================================================================
// Vault Queries (V2.0)
// ============================================================================
/**
 * Get vault state by the vault creator's public key.
 *
 * Returns vault balance, authority, linked wallet count, etc.
 * Returns null if no vault exists for this creator.
 */
const getVault = async (connection, creatorStr) => {
    const creator = new web3_js_1.PublicKey(creatorStr);
    const coder = new anchor_1.BorshCoder(torch_market_json_1.default);
    const [vaultPda] = (0, program_1.getTorchVaultPda)(creator);
    const accountInfo = await connection.getAccountInfo(vaultPda);
    if (!accountInfo)
        return null;
    const vault = coder.accounts.decode('TorchVault', accountInfo.data);
    return {
        address: vaultPda.toString(),
        creator: vault.creator.toString(),
        authority: vault.authority.toString(),
        sol_balance: Number(vault.sol_balance.toString()) / constants_1.LAMPORTS_PER_SOL,
        total_deposited: Number(vault.total_deposited.toString()) / constants_1.LAMPORTS_PER_SOL,
        total_withdrawn: Number(vault.total_withdrawn.toString()) / constants_1.LAMPORTS_PER_SOL,
        total_spent: Number(vault.total_spent.toString()) / constants_1.LAMPORTS_PER_SOL,
        total_received: Number(vault.total_received.toString()) / constants_1.LAMPORTS_PER_SOL,
        linked_wallets: vault.linked_wallets,
        created_at: Number(vault.created_at.toString()),
    };
};
exports.getVault = getVault;
/**
 * Get vault state by looking up a linked wallet's VaultWalletLink.
 *
 * Useful when you have an agent wallet and need to find its vault.
 * Returns null if the wallet is not linked to any vault.
 */
const getVaultForWallet = async (connection, walletStr) => {
    const wallet = new web3_js_1.PublicKey(walletStr);
    const coder = new anchor_1.BorshCoder(torch_market_json_1.default);
    const [walletLinkPda] = (0, program_1.getVaultWalletLinkPda)(wallet);
    const linkInfo = await connection.getAccountInfo(walletLinkPda);
    if (!linkInfo)
        return null;
    const link = coder.accounts.decode('VaultWalletLink', linkInfo.data);
    // Now fetch the vault using the vault PDA stored in the link
    const vaultInfo = await connection.getAccountInfo(link.vault);
    if (!vaultInfo)
        return null;
    const vault = coder.accounts.decode('TorchVault', vaultInfo.data);
    return {
        address: link.vault.toString(),
        creator: vault.creator.toString(),
        authority: vault.authority.toString(),
        sol_balance: Number(vault.sol_balance.toString()) / constants_1.LAMPORTS_PER_SOL,
        total_deposited: Number(vault.total_deposited.toString()) / constants_1.LAMPORTS_PER_SOL,
        total_withdrawn: Number(vault.total_withdrawn.toString()) / constants_1.LAMPORTS_PER_SOL,
        total_spent: Number(vault.total_spent.toString()) / constants_1.LAMPORTS_PER_SOL,
        total_received: Number(vault.total_received.toString()) / constants_1.LAMPORTS_PER_SOL,
        linked_wallets: vault.linked_wallets,
        created_at: Number(vault.created_at.toString()),
    };
};
exports.getVaultForWallet = getVaultForWallet;
/**
 * Get wallet link state for a specific wallet.
 *
 * Returns the link info (which vault it's linked to, when) or null if not linked.
 */
const getVaultWalletLink = async (connection, walletStr) => {
    const wallet = new web3_js_1.PublicKey(walletStr);
    const coder = new anchor_1.BorshCoder(torch_market_json_1.default);
    const [walletLinkPda] = (0, program_1.getVaultWalletLinkPda)(wallet);
    const accountInfo = await connection.getAccountInfo(walletLinkPda);
    if (!accountInfo)
        return null;
    const link = coder.accounts.decode('VaultWalletLink', accountInfo.data);
    return {
        address: walletLinkPda.toString(),
        vault: link.vault.toString(),
        wallet: link.wallet.toString(),
        linked_at: Number(link.linked_at.toString()),
    };
};
exports.getVaultWalletLink = getVaultWalletLink;
//# sourceMappingURL=tokens.js.map
```

### lib/torchsdk/torch_market.json

```json
{
    "address": "8hbUkonssSEEtkqzwM7ZcZrD9evacM92TcWSooVF4BeT",
    "metadata": {
        "name": "torch_market",
        "version": "3.2.0",
        "spec": "0.1.0",
        "description": "torch.market"
    },
    "instructions": [
        {
            "name": "advance_protocol_epoch",
            "docs": [
                "[V11] Advance the protocol treasury epoch.",
                "Permissionless crank - calculates distributable amount above reserve floor."
            ],
            "discriminator": [
                215,
                39,
                184,
                104,
                13,
                104,
                63,
                21
            ],
            "accounts": [
                {
                    "name": "payer",
                    "writable": true,
                    "signer": true
                },
                {
                    "name": "protocol_treasury",
                    "writable": true,
                    "pda": {
                        "seeds": [
                            {
                                "kind": "const",
                                "value": [
                                    112,
                                    114,
                                    111,
                                    116,
                                    111,
                                    99,
                                    111,
                                    108,
                                    95,
                                    116,
                                    114,
                                    101,
                                    97,
                                    115,
                                    117,
                                    114,
                                    121,
                                    95,
                                    118,
                                    49,
                                    49
                                ]
                            }
                        ]
                    }
                }
            ],
            "args": []
        },
        {
            "name": "borrow",
            "docs": [
                "[V2.4] Borrow SOL from treasury using tokens as collateral.",
                "Lock tokens in collateral vault, receive SOL up to 50% of collateral value."
            ],
            "discriminator": [
                228,
                253,
                131,
                202,
                207,
                116,
                89,
                18
            ],
            "accounts": [
                {
                    "name": "borrower",
                    "writable": true,
                    "signer": true
                },
                {
                    "name": "mint"
                },
                {
                    "name": "bonding_curve",
                    "pda": {
                        "seeds": [
                            {
                                "kind": "const",
                                "value": [
                                    98,
                                    111,
                                    110,
                                    100,
                                    105,
                                    110,
                                    103,
                                    95,
                                    99,
                                    117,
                                    114,
                                    118,
                                    101
                                ]
                            },
                            {
                                "kind": "account",
                                "path": "mint"
                            }
                        ]
                    }
                },
                {
                    "name": "treasury",
                    "writable": true,
                    "pda": {
                        "seeds": [
                            {
                                "kind": "const",
                                "value": [
                                    116,
                                    114,
                                    101,
                                    97,
                                    115,
                                    117,
                                    114,
                                    121
                                ]
                            },
                            {
                                "kind": "account",
                                "path": "mint"
                            }
                        ]
                    }
                },
                {
                    "name": "collateral_vault",
                    "docs": [
                        "Collateral vault - holds locked tokens. Created on first borrow for this token."
                    ],
                    "writable": true,
                    "pda": {
                        "seeds": [
                            {
                                "kind": "const",
                                "value": [
                                    99,
                                    111,
                                    108,
                                    108,
                                    97,
                                    116,
                                    101,
                                    114,
                                    97,
                                    108,
                                    95,
                                    118,
                                    97,
                                    117,
                                    108,
                                    116
                                ]
                            },
                            {
                                "kind": "account",
                                "path": "mint"
                            }
                        ]
                    }
                },
                {
                    "name": "borrower_token_account",
                    "docs": [
                        "Borrower's token account (source of collateral)"
                    ],
                    "writable": true,
                    "pda": {
                        "seeds": [
                            {
                                "kind": "account",
                                "path": "borrower"
                            },
                            {
                                "kind": "account",
                                "path": "token_program"
                            },
                            {
                                "kind": "account",
                                "path": "mint"
                            }
                        ],
                        "program": {
                            "kind": "const",
                            "value": [
                                140,
                                151,
                                37,
                                143,
                                78,
                                36,
                                137,
                                241,
                                187,
                                61,
                                16,
                                41,
                                20,
                                142,
                                13,
                                131,
                                11,
                                90,
                                19,
                                153,
                                218,
                                255,
                                16,
                                132,
                                4,
                                142,
                                123,
                                216,
                                219,
                                233,
                                248,
                                89
                            ]
                        }
                    }
                },
                {
                    "name": "loan_position",
                    "docs": [
                        "Loan position PDA - created on first borrow"
                    ],
                    "writable": true,
                    "pda": {
                        "seeds": [
                            {
                                "kind": "const",
                                "value": [
                                    108,
                                    111,
                                    97,
                                    110
                                ]
                            },
                            {
                                "kind": "account",
                                "path": "mint"
                            },
                            {
                                "kind": "account",
                                "path": "borrower"
                            }
                        ]
                    }
                },
                {
                    "name": "pool_state",
                    "docs": [
                        "Raydium pool state for price calculation"
                    ]
                },
                {
                    "name": "token_vault_0",
                    "docs": [
                        "Pool token vault 0 (for reading reserves)"
                    ]
                },
                {
                    "name": "token_vault_1",
                    "docs": [
                        "Pool token vault 1 (for reading reserves)"
                    ]
                },
                {
                    "name": "torch_vault",
                    "docs": [
                        "[V18] Optional: Torch vault — collateral comes from vault ATA, SOL goes to vault"
                    ],
                    "writable": true,
                    "optional": true
                },
                {
                    "name": "vault_wallet_link",
                    "docs": [
                        "[V18] Optional: Proves borrower is authorized to use the vault"
                    ],
                    "optional": true,
                    "pda": {
                        "seeds": [
                            {
                                "kind": "const",
                                "value": [
                                    118,
                                    97,
                                    117,
                                    108,
                                    116,
                                    95,
                                    119,
                                    97,
                                    108,
                                    108,
                                    101,
                                    116
                                ]
                            },
                            {
                                "kind": "account",
                                "path": "borrower"
                            }
                        ]
                    }
                },
                {
                    "name": "vault_token_account",
                    "docs": [
                        "[V18] Optional: Vault's token ATA — collateral taken from here"
                    ],
                    "writable": true,
                    "optional": true,
                    "pda": {
                        "seeds": [
                            {
                                "kind": "account",
                                "path": "torch_vault"
                            },
                            {
                                "kind": "account",
                                "path": "token_program"
                            },
                            {
                                "kind": "account",
                                "path": "mint"
                            }
                        ],
                        "program": {
                            "kind": "const",
                            "value": [
                                140,
                                151,
                                37,
                                143,
                                78,
                                36,
                                137,
                                241,
                                187,
                                61,
                                16,
                                41,
                                20,
                                142,
                                13,
                                131,
                                11,
                                90,
                                19,
                                153,
                                218,
                                255,
                                16,
                                132,
                                4,
                                142,
                                123,
                                216,
                                219,
                                233,
                                248,
                                89
                            ]
                        }
                    }
                },
                {
                    "name": "token_program"
                },
                {
                    "name": "system_program",
                    "address": "11111111111111111111111111111111"
                }
            ],
            "args": [
                {
                    "name": "args",
                    "type": {
                        "defined": {
                            "name": "BorrowArgs"
                        }
                    }
                }
            ]
        },
        {
            "name": "buy",
            "docs": [
                "Buy tokens from the bonding curve."
            ],
            "discriminator": [
                102,
                6,
                61,
                18,
                1,
                218,
                235,
                234
            ],
            "accounts": [
                {
                    "name": "buyer",
                    "writable": true,
                    "signer": true
                },
                {
                    "name": "global_config",
                    "pda": {
                        "seeds": [
                            {
                                "kind": "const",
                                "value": [
                                    103,
                                    108,
                                    111,
                                    98,
                                    97,
                                    108,
                                    95,
                                    99,
                                    111,
                                    110,
                                    102,
                                    105,
                                    103
                                ]
                            }
                        ]
                    }
                },
                {
                    "name": "dev_wallet",
                    "writable": true
                },
                {
                    "name": "mint",
                    "writable": true
                },
                {
                    "name": "bonding_curve",
                    "writable": true,
                    "pda": {
                        "seeds": [
                            {
                                "kind": "const",
                                "value": [
                                    98,
                                    111,
                                    110,
                                    100,
                                    105,
                                    110,
                                    103,
                                    95,
                                    99,
                                    117,
                                    114,
                                    118,
                                    101
                                ]
                            },
                            {
                                "kind": "account",
                                "path": "mint"
                            }
                        ]
                    }
                },
                {
                    "name": "token_vault",
                    "writable": true,
                    "pda": {
                        "seeds": [
                            {
                                "kind": "account",
                                "path": "bonding_curve"
                            },
                            {
                                "kind": "account",
                                "path": "token_program"
                            },
                            {
                                "kind": "account",
                                "path": "mint"
                            }
                        ],
                        "program": {
                            "kind": "const",
                            "value": [
                                140,
                                151,
                                37,
                                143,
                                78,
                                36,
                                137,
                                241,
                                187,
                                61,
                                16,
                                41,
                                20,
                                142,
                                13,
                                131,
                                11,
                                90,
                                19,
                                153,
                                218,
                                255,
                                16,
                                132,
                                4,
                                142,
                                123,
                                216,
                                219,
                                233,
                                248,
                                89
                            ]
                        }
                    }
                },
                {
                    "name": "token_treasury",
                    "docs": [
                        "Per-token treasury for buybacks [V2]"
                    ],
                    "writable": true,
                    "pda": {
                        "seeds": [
                            {
                                "kind": "const",
                                "value": [
                                    116,
                                    114,
                                    101,
                                    97,
                                    115,
                                    117,
                                    114,
                                    121
                                ]
                            },
                            {
                                "kind": "account",
                                "path": "mint"
                            }
                        ]
                    }
                },
                {
                    "name": "treasury_token_account",
                    "docs": [
                        "[V13] Treasury's token account - holds vote vault tokens during bonding"
                    ],
                    "writable": true,
                    "pda": {
                        "seeds": [
                            {
                                "kind": "account",
                                "path": "token_treasury"
                            },
                            {
                                "kind": "account",
                                "path": "token_program"
                            },
                            {
                                "kind": "account",
                                "path": "mint"
                            }
                        ],
                        "program": {
                            "kind": "const",
                            "value": [
                                140,
                                151,
                                37,
                                143,
                                78,
                                36,
                                137,
                                241,
                                187,
                                61,
                                16,
                                41,
                                20,
                                142,
                                13,
                                131,
                                11,
                                90,
                                19,
                                153,
                                218,
                                255,
                                16,
                                132,
                                4,
                                142,
                                123,
                                216,
                                219,
                                233,
                                248,
                                89
                            ]
                        }
                    }
                },
                {
                    "name": "buyer_token_account",
                    "writable": true,
                    "pda": {
                        "seeds": [
                            {
                                "kind": "account",
                                "path": "buyer"
                            },
                            {
                                "kind": "account",
                                "path": "token_program"
                            },
                            {
                                "kind": "account",
                                "path": "mint"
                            }
                        ],
                        "program": {
                            "kind": "const",
                            "value": [
                                140,
                                151,
                                37,
                                143,
                                78,
                                36,
                                137,
                                241,
                                187,
                                61,
                                16,
                                41,
                                20,
                                142,
                                13,
                                131,
                                11,
                                90,
                                19,
                                153,
                                218,
                                255,
                                16,
                                132,
                                4,
                                142,
                                123,
                                216,
                                219,
                                233,
                                248,
                                89
                            ]
                        }
                    }
                },
                {
                    "name": "user_position",
                    "writable": true,
                    "pda": {
                        "seeds": [
                            {
                                "kind": "const",
                                "value": [
                                    117,
                                    115,
                                    101,
                                    114,
                                    95,
                                    112,
                                    111,
                                    115,
                                    105,
                                    116,
                                    105,
                                    111,
                                    110
                                ]
                            },
                            {
                                "kind": "account",
                                "path": "bonding_curve"
                            },
                            {
                                "kind": "account",
                                "path": "buyer"
                            }
                        ]
                    }
                },
                {
                    "name": "user_stats",
                    "docs": [
                        "[V4] Optional: User stats for volume tracking (platform rewards)",
                        "If platform_treasury is not initialized, these can be omitted"
                    ],
                    "writable": true,
                    "optional": true,
                    "pda": {
                        "seeds": [
                            {
                                "kind": "const",
                                "value": [
                                    117,
                                    115,
                                    101,
                                    114,
                                    95,
                                    115,
                                    116,
                                    97,
                                    116,
                                    115
                                ]
                            },
                            {
                                "kind": "account",
                                "path": "buyer"
                            }
                        ]
                    }
                },
                {
                    "name": "protocol_treasury",
                    "docs": [
                        "[V13] Protocol treasury receives protocol fees (0.75% after dev split)"
                    ],
                    "writable": true,
                    "pda": {
                        "seeds": [
                            {
                                "kind": "const",
                                "value": [
                                    112,
                                    114,
                                    111,
                                    116,
                                    111,
                                    99,
                                    111,
                                    108,
                                    95,
                                    116,
                                    114,
                                    101,
                                    97,
                                    115,
                                    117,
                                    114,
                                    121,
                                    95,
                                    118,
                                    49,
                                    49
                                ]
                            }
                        ]
                    }
                },
                {
                    "name": "torch_vault",
                    "docs": [
                        "[V14.1] Optional: Torch vault as SOL source (agent safety)",
                        "Passed explicitly — validated via vault_wallet_link constraint"
                    ],
                    "writable": true,
                    "optional": true
                },
                {
                    "name": "vault_wallet_link",
                    "docs": [
                        "[V14.1] Optional: Proves buyer is authorized to use the vault"
                    ],
                    "optional": true,
                    "pda": {
                        "seeds": [
                            {
                                "kind": "const",
                                "value": [
                                    118,
                                    97,
                                    117,
                                    108,
                                    116,
                                    95,
                                    119,
                                    97,
                                    108,
                                    108,
                                    101,
                                    116
                                ]
                            },
                            {
                                "kind": "account",
                                "path": "buyer"
                            }
                        ]
                    }
                },
                {
                    "name": "vault_token_account",
                    "docs": [
                        "[V18] Optional: Vault's token ATA — tokens go here instead of buyer's wallet",
                        "When present, torch_vault must also be present."
                    ],
                    "writable": true,
                    "optional": true,
                    "pda": {
                        "seeds": [
                            {
                                "kind": "account",
                                "path": "torch_vault"
                            },
                            {
                                "kind": "account",
                                "path": "token_program"
                            },
                            {
                                "kind": "account",
                                "path": "mint"
                            }
                        ],
                        "program": {
                            "kind": "const",
                            "value": [
                                140,
                                151,
                                37,
                                143,
                                78,
                                36,
                                137,
                                241,
                                187,
                                61,
                                16,
                                41,
                                20,
                                142,
                                13,
                                131,
                                11,
                                90,
                                19,
                                153,
                                218,
                                255,
                                16,
                                132,
                                4,
                                142,
                                123,
                                216,
                                219,
                                233,
                                248,
                                89
                            ]
                        }
                    }
                },
                {
                    "name": "token_program"
                },
                {
                    "name": "associated_token_program",
                    "address": "ATokenGPvbdGVxr1b2hvZbsiqW5xWH25efTNsLJA8knL"
                },
                {
                    "name": "system_program",
                    "address": "11111111111111111111111111111111"
                }
            ],
            "args": [
                {
                    "name": "args",
                    "type": {
                        "defined": {
                            "name": "BuyArgs"
                        }
                    }
                }
            ]
        },
        {
            "name": "buyback",
            "docs": [
                "[V2] Execute a buyback using treasury SOL (pre-migration, on bonding curve)."
            ],
            "discriminator": [
                106,
                117,
                64,
                30,
                56,
                69,
                7,
                45
            ],
            "accounts": [
                {
                    "name": "payer",
                    "docs": [
                        "Anyone can trigger a buyback (permissionless)"
                    ],
                    "writable": true,
                    "signer": true
                },
                {
                    "name": "mint",
                    "writable": true
                },
                {
                    "name": "bonding_curve",
                    "writable": true,
                    "pda": {
                        "seeds": [
                            {
                                "kind": "const",
                                "value": [
                                    98,
                                    111,
                                    110,
                                    100,
                                    105,
                                    110,
                                    103,
                                    95,
                                    99,
                                    117,
                                    114,
                                    118,
                                    101
                                ]
                            },
                            {
                                "kind": "account",
                                "path": "mint"
                            }
                        ]
                    }
                },
                {
                    "name": "token_vault",
                    "writable": true,
                    "pda": {
                        "seeds": [
                            {
                                "kind": "account",
                                "path": "bonding_curve"
                            },
                            {
                                "kind": "account",
                                "path": "token_program"
                            },
                            {
                                "kind": "account",
                                "path": "mint"
                            }
                        ],
                        "program": {
                            "kind": "const",
                            "value": [
                                140,
                                151,
                                37,
                                143,
                                78,
                                36,
                                137,
                                241,
                                187,
                                61,
                                16,
                                41,
                                20,
                                142,
                                13,
                                131,
                                11,
                                90,
                                19,
                                153,
                                218,
                                255,
                                16,
                                132,
                                4,
                                142,
                                123,
                                216,
                                219,
                                233,
                                248,
                                89
                            ]
                        }
                    }
                },
                {
                    "name": "token_treasury",
                    "docs": [
                        "Per-token treasury with SOL for buybacks"
                    ],
                    "writable": true,
                    "pda": {
                        "seeds": [
                            {
                                "kind": "const",
                                "value": [
                                    116,
                                    114,
                                    101,
                                    97,
                                    115,
                                    117,
                                    114,
                                    121
                                ]
                            },
                            {
                                "kind": "account",
                                "path": "mint"
                            }
                        ]
                    }
                },
                {
                    "name": "token_program"
                },
                {
                    "name": "system_program",
                    "address": "11111111111111111111111111111111"
                }
            ],
            "args": []
        },
        {
            "name": "claim_protocol_rewards",
            "docs": [
                "[V11] Claim protocol rewards.",
                "Users with >= 10 SOL volume in previous epoch can claim proportional share."
            ],
            "discriminator": [
                2,
                233,
                14,
                94,
                175,
                187,
                253,
                163
            ],
            "accounts": [
                {
                    "name": "user",
                    "writable": true,
                    "signer": true
                },
                {
                    "name": "user_stats",
                    "writable": true,
                    "pda": {
                        "seeds": [
                            {
                                "kind": "const",
                                "value": [
                                    117,
                                    115,
                                    101,
                                    114,
                                    95,
                                    115,
                                    116,
                                    97,
                                    116,
                                    115
                                ]
                            },
                            {
                                "kind": "account",
                                "path": "user"
                            }
                        ]
                    }
                },
                {
                    "name": "protocol_treasury",
                    "writable": true,
                    "pda": {
                        "seeds": [
                            {
                                "kind": "const",
                                "value": [
                                    112,
                                    114,
                                    111,
                                    116,
                                    111,
                                    99,
                                    111,
                                    108,
                                    95,
                                    116,
                                    114,
                                    101,
                                    97,
                                    115,
                                    117,
                                    114,
                                    121,
                                    95,
                                    118,
                                    49,
                                    49
                                ]
                            }
                        ]
                    }
                },
                {
                    "name": "system_program",
                    "address": "11111111111111111111111111111111"
                },
                {
                    "name": "torch_vault",
                    "docs": [
                        "[V20] Optional: Torch vault — receives claimed SOL"
                    ],
                    "writable": true,
                    "optional": true
                },
                {
                    "name": "vault_wallet_link",
                    "docs": [
                        "[V20] Optional: Proves user is authorized to use the vault"
                    ],
                    "optional": true,
                    "pda": {
                        "seeds": [
                            {
                                "kind": "const",
                                "value": [
                                    118,
                                    97,
                                    117,
                                    108,
                                    116,
                                    95,
                                    119,
                                    97,
                                    108,
                                    108,
                                    101,
                                    116
                                ]
                            },
                            {
                                "kind": "account",
                                "path": "user"
                            }
                        ]
                    }
                }
            ],
            "args": []
        },
        {
            "name": "contribute_revival",
            "docs": [
                "[V12] Contribute SOL to revive a reclaimed token.",
                "When contributions reach 30 SOL, the token is automatically revived."
            ],
            "discriminator": [
                105,
                16,
                174,
                226,
                236,
                231,
                13,
                250
            ],
            "accounts": [
                {
                    "name": "contributor",
                    "writable": true,
                    "signer": true
                },
                {
                    "name": "mint",
                    "docs": [
                        "The mint of the reclaimed token"
                    ]
                },
                {
                    "name": "bonding_curve",
                    "docs": [
                        "Bonding curve - must be reclaimed to accept revival contributions"
                    ],
                    "writable": true,
                    "pda": {
                        "seeds": [
                            {
                                "kind": "const",
                                "value": [
                                    98,
                                    111,
                                    110,
                                    100,
                                    105,
                                    110,
                                    103,
                                    95,
                                    99,
                                    117,
                                    114,
                                    118,
                                    101
                                ]
                            },
                            {
                                "kind": "account",
                                "path": "mint"
                            }
                        ]
                    }
                },
                {
                    "name": "system_program",
                    "address": "11111111111111111111111111111111"
                }
            ],
            "args": [
                {
                    "name": "sol_amount",
                    "type": "u64"
                }
            ]
        },
        {
            "name": "create_token",
            "docs": [
                "[V3] Create a new Token-2022 token with transfer fee extension."
            ],
            "discriminator": [
                84,
                52,
                204,
                228,
                24,
                140,
                234,
                75
            ],
            "accounts": [
                {
                    "name": "creator",
                    "writable": true,
                    "signer": true
                },
                {
                    "name": "global_config",
                    "pda": {
                        "seeds": [
                            {
                                "kind": "const",
                                "value": [
                                    103,
                                    108,
                                    111,
                                    98,
                                    97,
                                    108,
                                    95,
                                    99,
                                    111,
                                    110,
                                    102,
                                    105,
                                    103
                                ]
                            }
                        ]
                    }
                },
                {
                    "name": "mint",
                    "writable": true,
                    "signer": true
                },
                {
                    "name": "bonding_curve",
                    "writable": true,
                    "pda": {
                        "seeds": [
                            {
                                "kind": "const",
                                "value": [
                                    98,
                                    111,
                                    110,
                                    100,
                                    105,
                                    110,
                                    103,
                                    95,
                                    99,
                                    117,
                                    114,
                                    118,
                                    101
                                ]
                            },
                            {
                                "kind": "account",
                                "path": "mint"
                            }
                        ]
                    }
                },
                {
                    "name": "token_vault",
                    "writable": true
                },
                {
                    "name": "treasury",
                    "writable": true,
                    "pda": {
                        "seeds": [
                            {
                                "kind": "const",
                                "value": [
                                    116,
                                    114,
                                    101,
                                    97,
                                    115,
                                    117,
                                    114,
                                    121
                                ]
                            },
                            {
                                "kind": "account",
                                "path": "mint"
                            }
                        ]
                    }
                },
                {
                    "name": "treasury_token_account",
                    "docs": [
                        "then buyback tokens post-migration. Created via CPI."
                    ],
                    "writable": true
                },
                {
                    "name": "token_2022_program"
                },
                {
                    "name": "associated_token_program",
                    "address": "ATokenGPvbdGVxr1b2hvZbsiqW5xWH25efTNsLJA8knL"
                },
                {
                    "name": "system_program",
                    "address": "11111111111111111111111111111111"
                },
                {
                    "name": "rent",
                    "address": "SysvarRent111111111111111111111111111111111"
                }
            ],
            "args": [
                {
                    "name": "args",
                    "type": {
                        "defined": {
                            "name": "CreateTokenArgs"
                        }
                    }
                }
            ]
        },
        {
            "name": "create_vault",
            "docs": [
                "[V14] Create a per-user SOL vault for safe agent interaction.",
                "The vault PDA enforces spending caps at the protocol level.",
                "[V14.1] Also creates a VaultWalletLink for the creator."
            ],
            "discriminator": [
                29,
                237,
                247,
                208,
                193,
                82,
                54,
                135
            ],
            "accounts": [
                {
                    "name": "creator",
                    "writable": true,
                    "signer": true
                },
                {
                    "name": "vault",
                    "writable": true,
                    "pda": {
                        "seeds": [
                            {
                                "kind": "const",
                                "value": [
                                    116,
                                    111,
                                    114,
                                    99,
                                    104,
                                    95,
                                    118,
                                    97,
                                    117,
                                    108,
                                    116
                                ]
                            },
                            {
                                "kind": "account",
                                "path": "creator"
                            }
                        ]
                    }
                },
                {
                    "name": "wallet_link",
                    "docs": [
                        "Auto-created wallet link for the creator"
                    ],
                    "writable": true,
                    "pda": {
                        "seeds": [
                            {
                                "kind": "const",
                                "value": [
                                    118,
                                    97,
                                    117,
                                    108,
                                    116,
                                    95,
                                    119,
                                    97,
                                    108,
                                    108,
                                    101,
                                    116
                                ]
                            },
                            {
                                "kind": "account",
                                "path": "creator"
                            }
                        ]
                    }
                },
                {
                    "name": "system_program",
                    "address": "11111111111111111111111111111111"
                }
            ],
            "args": []
        },
        {
            "name": "deposit_vault",
            "docs": [
                "[V14] Deposit SOL into a vault. Anyone can deposit (multi-wallet)."
            ],
            "discriminator": [
                126,
                224,
                21,
                255,
                228,
                53,
                117,
                33
            ],
            "accounts": [
                {
                    "name": "depositor",
                    "writable": true,
                    "signer": true
                },
                {
                    "name": "vault",
                    "writable": true,
                    "pda": {
                        "seeds": [
                            {
                                "kind": "const",
                                "value": [
                                    116,
                                    111,
                                    114,
                                    99,
                                    104,
                                    95,
                                    118,
                                    97,
                                    117,
                                    108,
                                    116
                                ]
                            },
                            {
                                "kind": "account",
                                "path": "vault.creator",
                                "account": "TorchVault"
                            }
                        ]
                    }
                },
                {
                    "name": "system_program",
                    "address": "11111111111111111111111111111111"
                }
            ],
            "args": [
                {
                    "name": "sol_amount",
                    "type": "u64"
                }
            ]
        },
        {
            "name": "execute_auto_buyback",
            "docs": [
                "[V9] Execute automatic treasury buyback on Raydium DEX.",
                "Monitors pool ratio and triggers buyback when price drops below threshold.",
                "Permissionless - anyone can call (keeper/crank)."
            ],
            "discriminator": [
                191,
                2,
                228,
                246,
                241,
                139,
                119,
                21
            ],
            "accounts": [
                {
                    "name": "payer",
                    "docs": [
                        "Anyone can trigger buyback (permissionless)"
                    ],
                    "writable": true,
                    "signer": true
                },
                {
                    "name": "mint",
                    "docs": [
                        "Token mint (mutable for burning)"
                    ],
                    "writable": true
                },
                {
                    "name": "bonding_curve",
                    "docs": [
                        "Bonding curve (must be migrated)"
                    ],
                    "pda": {
                        "seeds": [
                            {
                                "kind": "const",
                                "value": [
                                    98,
                                    111,
                                    110,
                                    100,
                                    105,
                                    110,
                                    103,
                                    95,
                                    99,
                                    117,
                                    114,
                                    118,
                                    101
                                ]
                            },
                            {
                                "kind": "account",
                                "path": "mint"
                            }
                        ]
                    }
                },
                {
                    "name": "treasury",
                    "docs": [
                        "Token treasury (has SOL for buybacks)"
                    ],
                    "writable": true,
                    "pda": {
                        "seeds": [
                            {
                                "kind": "const",
                                "value": [
                                    116,
                                    114,
                                    101,
                                    97,
                                    115,
                                    117,
                                    114,
                                    121
                                ]
                            },
                            {
                                "kind": "account",
                                "path": "mint"
                            }
                        ]
                    }
                },
                {
                    "name": "treasury_wsol",
                    "docs": [
                        "Treasury's WSOL account for swapping"
                    ],
                    "writable": true
                },
                {
                    "name": "treasury_token",
                    "docs": [
                        "Treasury's token account for receiving bought tokens"
                    ],
                    "writable": true,
                    "pda": {
                        "seeds": [
                            {
                                "kind": "account",
                                "path": "treasury"
                            },
                            {
                                "kind": "account",
                                "path": "token_2022_program"
                            },
                            {
                                "kind": "account",
                                "path": "mint"
                            }
                        ],
                        "program": {
                            "kind": "const",
                            "value": [
                                140,
                                151,
                                37,
                                143,
                                78,
                                36,
                                137,
                                241,
                                187,
                                61,
                                16,
                                41,
                                20,
                                142,
                                13,
                                131,
                                11,
                                90,
                                19,
                                153,
                                218,
                                255,
                                16,
                                132,
                                4,
                                142,
                                123,
                                216,
                                219,
                                233,
                                248,
                                89
                            ]
                        }
                    }
                },
                {
                    "name": "raydium_program",
                    "address": "CPMMoo8L3F4NbTegBCKVNunggL7H1ZpdTHKxQB5qKP1C"
                },
                {
                    "name": "raydium_authority"
                },
                {
                    "name": "amm_config",
                    "docs": [
                        "Raydium AMM config"
                    ]
                },
                {
                    "name": "pool_state",
                    "docs": [
                        "Raydium pool state"
                    ],
                    "writable": true
                },
                {
                    "name": "input_vault",
                    "docs": [
                        "Pool's input vault (WSOL vault)"
                    ],
                    "writable": true
                },
                {
                    "name": "output_vault",
                    "docs": [
                        "Pool's output vault (token vault)"
                    ],
                    "writable": true
                },
                {
                    "name": "wsol_mint",
                    "docs": [
                        "WSOL mint"
                    ],
                    "address": "So11111111111111111111111111111111111111112"
                },
                {
                    "name": "observation_state",
                    "docs": [
                        "Raydium observation state"
                    ],
                    "writable": true
                },
                {
                    "name": "token_program"
                },
                {
                    "name": "token_2022_program"
                },
                {
                    "name": "system_program",
                    "address": "11111111111111111111111111111111"
                }
            ],
            "args": [
                {
                    "name": "minimum_amount_out",
                    "type": "u64"
                }
            ]
        },
        {
            "name": "fund_vault_wsol",
            "docs": [
                "[V19] Fund vault WSOL ATA with lamports from vault PDA.",
                "Must be called before vault_swap (buy) in the same transaction.",
                "Isolates direct lamport manipulation from CPIs to avoid runtime balance errors."
            ],
            "discriminator": [
                100,
                184,
                41,
                110,
                24,
                100,
                34,
                246
            ],
            "accounts": [
                {
                    "name": "signer",
                    "docs": [
                        "Controller wallet (linked to vault)"
                    ],
                    "signer": true
                },
                {
                    "name": "torch_vault",
                    "docs": [
                        "Vault PDA (SOL source)"
                    ],
                    "writable": true,
                    "pda": {
                        "seeds": [
                            {
                                "kind": "const",
                                "value": [
                                    116,
                                    111,
                                    114,
                                    99,
                                    104,
                                    95,
                                    118,
                                    97,
                                    117,
                                    108,
                                    116
                                ]
                            },
                            {
                                "kind": "account",
                                "path": "torch_vault.creator",
                                "account": "TorchVault"
                            }
                        ]
                    }
                },
                {
                    "name": "vault_wallet_link",
                    "docs": [
                        "Vault wallet link (proves signer is authorized)"
                    ],
                    "pda": {
                        "seeds": [
                            {
                                "kind": "const",
                                "value": [
                                    118,
                                    97,
                                    117,
                                    108,
                                    116,
                                    95,
                                    119,
                                    97,
                                    108,
                                    108,
                                    101,
                                    116
                                ]
                            },
                            {
                                "kind": "account",
                                "path": "signer"
                            }
                        ]
                    }
                },
                {
                    "name": "vault_wsol_account",
                    "docs": [
                        "Vault's WSOL ATA (lamport destination)"
                    ],
                    "writable": true
                }
            ],
            "args": [
                {
                    "name": "amount",
                    "type": "u64"
                }
            ]
        },
        {
            "name": "harvest_fees",
            "docs": [
                "[V3] Harvest accumulated transfer fees."
            ],
            "discriminator": [
                90,
                149,
                158,
                241,
                163,
                186,
                155,
                202
            ],
            "accounts": [
                {
                    "name": "payer",
                    "docs": [
                        "Anyone can harvest fees (permissionless)"
                    ],
                    "writable": true,
                    "signer": true
                },
                {
                    "name": "mint",
                    "writable": true
                },
                {
                    "name": "bonding_curve",
                    "pda": {
                        "seeds": [
                            {
                                "kind": "const",
                                "value": [
                                    98,
                                    111,
                                    110,
                                    100,
                                    105,
                                    110,
                                    103,
                                    95,
                                    99,
                                    117,
                                    114,
                                    118,
                                    101
                                ]
                            },
                            {
                                "kind": "account",
                                "path": "mint"
                            }
                        ]
                    }
                },
                {
                    "name": "token_treasury",
                    "docs": [
                        "Token treasury PDA (withdraw authority for fees)"
                    ],
                    "writable": true,
                    "pda": {
                        "seeds": [
                            {
                                "kind": "const",
                                "value": [
                                    116,
                                    114,
                                    101,
                                    97,
                                    115,
                                    117,
                                    114,
                                    121
                                ]
                            },
                            {
                                "kind": "account",
                                "path": "mint"
                            }
                        ]
                    }
                },
                {
                    "name": "treasury_token_account",
                    "writable": true
                },
                {
                    "name": "token_2022_program"
                }
            ],
            "args": []
        },
        {
            "name": "initialize",
            "docs": [
                "Initialize the torch.market protocol."
            ],
            "discriminator": [
                175,
                175,
                109,
                31,
                13,
                152,
                155,
                237
            ],
            "accounts": [
                {
                    "name": "authority",
                    "writable": true,
                    "signer": true
                },
                {
                    "name": "global_config",
                    "writable": true,
                    "pda": {
                        "seeds": [
                            {
                                "kind": "const",
                                "value": [
                                    103,
                                    108,
                                    111,
                                    98,
                                    97,
                                    108,
                                    95,
                                    99,
                                    111,
                                    110,
                                    102,
                                    105,
                                    103
                                ]
                            }
                        ]
                    }
                },
                {
                    "name": "treasury"
                },
                {
                    "name": "dev_wallet"
                },
                {
                    "name": "system_program",
                    "address": "11111111111111111111111111111111"
                }
            ],
            "args": []
        },
        {
            "name": "initialize_protocol_treasury",
            "docs": [
                "[V11] Initialize the protocol treasury PDA.",
                "Protocol fees (0.5%) accumulate here with 1500 SOL reserve floor."
            ],
            "discriminator": [
                125,
                148,
                53,
                197,
                136,
                81,
                65,
                58
            ],
            "accounts": [
                {
                    "name": "authority",
                    "writable": true,
                    "signer": true,
                    "relations": [
                        "global_config"
                    ]
                },
                {
                    "name": "global_config",
                    "pda": {
                        "seeds": [
                            {
                                "kind": "const",
                                "value": [
                                    103,
                                    108,
                                    111,
                                    98,
                                    97,
                                    108,
                                    95,
                                    99,
                                    111,
                                    110,
                                    102,
                                    105,
                                    103
                                ]
                            }
                        ]
                    }
                },
                {
                    "name": "protocol_treasury",
                    "writable": true,
                    "pda": {
                        "seeds": [
                            {
                                "kind": "const",
                                "value": [
                                    112,
                                    114,
                                    111,
                                    116,
                                    111,
                                    99,
                                    111,
                                    108,
                                    95,
                                    116,
                                    114,
                                    101,
                                    97,
                                    115,
                                    117,
                                    114,
                                    121,
                                    95,
                                    118,
                                    49,
                                    49
                                ]
                            }
                        ]
                    }
                },
                {
                    "name": "system_program",
                    "address": "11111111111111111111111111111111"
                }
            ],
            "args": []
        },
        {
            "name": "link_wallet",
            "docs": [
                "[V14.1] Link a new wallet to a vault. Authority only."
            ],
            "discriminator": [
                86,
                92,
                31,
                146,
                228,
                51,
                209,
                230
            ],
            "accounts": [
                {
                    "name": "authority",
                    "writable": true,
                    "signer": true,
                    "relations": [
                        "vault"
                    ]
                },
                {
                    "name": "vault",
                    "writable": true,
                    "pda": {
                        "seeds": [
                            {
                                "kind": "const",
                                "value": [
                                    116,
                                    111,
                                    114,
                                    99,
                                    104,
                                    95,
                                    118,
                                    97,
                                    117,
                                    108,
                                    116
                                ]
                            },
                            {
                                "kind": "account",
                                "path": "vault.creator",
                                "account": "TorchVault"
                            }
                        ]
                    }
                },
                {
                    "name": "wallet_to_link"
                },
                {
                    "name": "wallet_link",
                    "writable": true,
                    "pda": {
                        "seeds": [
                            {
                                "kind": "const",
                                "value": [
                                    118,
                                    97,
                                    117,
                                    108,
                                    116,
                                    95,
                                    119,
                                    97,
                                    108,
                                    108,
                                    101,
                                    116
                                ]
                            },
                            {
                                "kind": "account",
                                "path": "wallet_to_link"
                            }
                        ]
                    }
                },
                {
                    "name": "system_program",
                    "address": "11111111111111111111111111111111"
                }
            ],
            "args": []
        },
        {
            "name": "liquidate",
            "docs": [
                "[V2.4] Liquidate an underwater loan position.",
                "Permissionless - anyone can call when LTV exceeds liquidation threshold."
            ],
            "discriminator": [
                223,
                179,
                226,
                125,
                48,
                46,
                39,
                74
            ],
            "accounts": [
                {
                    "name": "liquidator",
                    "docs": [
                        "Liquidator pays SOL to treasury, receives collateral tokens"
                    ],
                    "writable": true,
                    "signer": true
                },
                {
                    "name": "borrower",
                    "writable": true
                },
                {
                    "name": "mint"
                },
                {
                    "name": "bonding_curve",
                    "pda": {
                        "seeds": [
                            {
                                "kind": "const",
                                "value": [
                                    98,
                                    111,
                                    110,
                                    100,
                                    105,
                                    110,
                                    103,
                                    95,
                                    99,
                                    117,
                                    114,
                                    118,
                                    101
                                ]
                            },
                            {
                                "kind": "account",
                                "path": "mint"
                            }
                        ]
                    }
                },
                {
                    "name": "treasury",
                    "writable": true,
                    "pda": {
                        "seeds": [
                            {
                                "kind": "const",
                                "value": [
                                    116,
                                    114,
                                    101,
                                    97,
                                    115,
                                    117,
                                    114,
                                    121
                                ]
                            },
                            {
                                "kind": "account",
                                "path": "mint"
                            }
                        ]
                    }
                },
                {
                    "name": "collateral_vault",
                    "docs": [
                        "Collateral vault - source of seized collateral"
                    ],
                    "writable": true,
                    "pda": {
                        "seeds": [
                            {
                                "kind": "const",
                                "value": [
                                    99,
                                    111,
                                    108,
                                    108,
                                    97,
                                    116,
                                    101,
                                    114,
                                    97,
                                    108,
                                    95,
                                    118,
                                    97,
                                    117,
                                    108,
                                    116
                                ]
                            },
                            {
                                "kind": "account",
                                "path": "mint"
                            }
                        ]
                    }
                },
                {
                    "name": "liquidator_token_account",
                    "docs": [
                        "Liquidator's token account (receives seized collateral + bonus)"
                    ],
                    "writable": true,
                    "pda": {
                        "seeds": [
                            {
                                "kind": "account",
                                "path": "liquidator"
                            },
                            {
                                "kind": "account",
                                "path": "token_program"
                            },
                            {
                                "kind": "account",
                                "path": "mint"
                            }
                        ],
                        "program": {
                            "kind": "const",
                            "value": [
                                140,
                                151,
                                37,
                                143,
                                78,
                                36,
                                137,
                                241,
                                187,
                                61,
                                16,
                                41,
                                20,
                                142,
                                13,
                                131,
                                11,
                                90,
                                19,
                                153,
                                218,
                                255,
                                16,
                                132,
                                4,
                                142,
                                123,
                                216,
                                219,
                                233,
                                248,
                                89
                            ]
                        }
                    }
                },
                {
                    "name": "loan_position",
                    "docs": [
                        "Loan position being liquidated"
                    ],
                    "writable": true,
                    "pda": {
                        "seeds": [
                            {
                                "kind": "const",
                                "value": [
                                    108,
                                    111,
                                    97,
                                    110
                                ]
                            },
                            {
                                "kind": "account",
                                "path": "mint"
                            },
                            {
                                "kind": "account",
                                "path": "borrower"
                            }
                        ]
                    }
                },
                {
                    "name": "pool_state",
                    "docs": [
                        "Raydium pool state for price calculation"
                    ]
                },
                {
                    "name": "token_vault_0",
                    "docs": [
                        "Pool token vault 0"
                    ]
                },
                {
                    "name": "token_vault_1",
                    "docs": [
                        "Pool token vault 1"
                    ]
                },
                {
                    "name": "token_program"
                },
                {
                    "name": "associated_token_program",
                    "address": "ATokenGPvbdGVxr1b2hvZbsiqW5xWH25efTNsLJA8knL"
                },
                {
                    "name": "system_program",
                    "address": "11111111111111111111111111111111"
                },
                {
                    "name": "torch_vault",
                    "docs": [
                        "[V20] Optional: Torch vault — SOL paid from vault, collateral received to vault ATA"
                    ],
                    "writable": true,
                    "optional": true
                },
                {
                    "name": "vault_wallet_link",
                    "docs": [
                        "[V20] Optional: Proves liquidator is authorized to use the vault"
                    ],
                    "optional": true,
                    "pda": {
                        "seeds": [
                            {
                                "kind": "const",
                                "value": [
                                    118,
                                    97,
                                    117,
                                    108,
                                    116,
                                    95,
                                    119,
                                    97,
                                    108,
                                    108,
                                    101,
                                    116
                                ]
                            },
                            {
                                "kind": "account",
                                "path": "liquidator"
                            }
                        ]
                    }
                },
                {
                    "name": "vault_token_account",
                    "docs": [
                        "[V20] Optional: Vault's token ATA — receives seized collateral + bonus"
                    ],
                    "writable": true,
                    "optional": true,
                    "pda": {
                        "seeds": [
                            {
                                "kind": "account",
                                "path": "torch_vault"
                            },
                            {
                                "kind": "account",
                                "path": "token_program"
                            },
                            {
                                "kind": "account",
                                "path": "mint"
                            }
                        ],
                        "program": {
                            "kind": "const",
                            "value": [
                                140,
                                151,
                                37,
                                143,
                                78,
                                36,
                                137,
                                241,
                                187,
                                61,
                                16,
                                41,
                                20,
                                142,
                                13,
                                131,
                                11,
                                90,
                                19,
                                153,
                                218,
                                255,
                                16,
                                132,
                                4,
                                142,
                                123,
                                216,
                                219,
                                233,
                                248,
                                89
                            ]
                        }
                    }
                }
            ],
            "args": []
        },
        {
            "name": "migrate_to_dex",
            "docs": [
                "[V5] Migrate bonded token to Raydium CPMM DEX.",
                "Creates a Raydium pool with locked liquidity (LP tokens burned)."
            ],
            "discriminator": [
                246,
                150,
                122,
                141,
                49,
                26,
                211,
                26
            ],
            "accounts": [
                {
                    "name": "payer",
                    "docs": [
                        "Anyone can trigger migration (pays rent for new accounts)"
                    ],
                    "writable": true,
                    "signer": true
                },
                {
                    "name": "global_config",
                    "docs": [
                        "Global config for protocol settings"
                    ],
                    "pda": {
                        "seeds": [
                            {
                                "kind": "const",
                                "value": [
                                    103,
                                    108,
                                    111,
                                    98,
                                    97,
                                    108,
                                    95,
                                    99,
                                    111,
                                    110,
                                    102,
                                    105,
                                    103
                                ]
                            }
                        ]
                    }
                },
                {
                    "name": "mint",
                    "docs": [
                        "Token mint being migrated"
                    ],
                    "writable": true
                },
                {
                    "name": "bonding_curve",
                    "docs": [
                        "Bonding curve being migrated"
                    ],
                    "writable": true,
                    "pda": {
                        "seeds": [
                            {
                                "kind": "const",
                                "value": [
                                    98,
                                    111,
                                    110,
                                    100,
                                    105,
                                    110,
                                    103,
                                    95,
                                    99,
                                    117,
                                    114,
                                    118,
                                    101
                                ]
                            },
                            {
                                "kind": "account",
                                "path": "mint"
                            }
                        ]
                    }
                },
                {
                    "name": "treasury",
                    "docs": [
                        "Token treasury (pays 0.15 SOL migration fee from its balance)"
                    ],
                    "writable": true,
                    "pda": {
                        "seeds": [
                            {
                                "kind": "const",
                                "value": [
                                    116,
                                    114,
                                    101,
                                    97,
                                    115,
                                    117,
                                    114,
                                    121
                                ]
                            },
                            {
                                "kind": "account",
                                "path": "mint"
                            }
                        ]
                    }
                },
                {
                    "name": "token_vault",
                    "docs": [
                        "Bonding curve token vault (source of tokens for LP)"
                    ],
                    "writable": true,
                    "pda": {
                        "seeds": [
                            {
                                "kind": "account",
                                "path": "bonding_curve"
                            },
                            {
                                "kind": "account",
                                "path": "token_2022_program"
                            },
                            {
                                "kind": "account",
                                "path": "mint"
                            }
                        ],
                        "program": {
                            "kind": "const",
                            "value": [
                                140,
                                151,
                                37,
                                143,
                                78,
                                36,
                                137,
                                241,
                                187,
                                61,
                                16,
                                41,
                                20,
                                142,
                                13,
                                131,
                                11,
                                90,
                                19,
                                153,
                                218,
                                255,
                                16,
                                132,
                                4,
                                142,
                                123,
                                216,
                                219,
                                233,
                                248,
                                89
                            ]
                        }
                    }
                },
                {
                    "name": "treasury_token_account",
                    "docs": [
                        "[V13] Treasury's token account - holds vote vault tokens to be returned or burned"
                    ],
                    "writable": true,
                    "pda": {
                        "seeds": [
                            {
                                "kind": "account",
                                "path": "treasury"
                            },
                            {
                                "kind": "account",
                                "path": "token_2022_program"
                            },
                            {
                                "kind": "account",
                                "path": "mint"
                            }
                        ],
                        "program": {
                            "kind": "const",
                            "value": [
                                140,
                                151,
                                37,
                                143,
                                78,
                                36,
                                137,
                                241,
                                187,
                                61,
                                16,
                                41,
                                20,
                                142,
                                13,
                                131,
                                11,
                                90,
                                19,
                                153,
                                218,
                                255,
                                16,
                                132,
                                4,
                                142,
                                123,
                                216,
                                219,
                                233,
                                248,
                                89
                            ]
                        }
                    }
                },
                {
                    "name": "payer_wsol",
                    "docs": [
                        "Payer's WSOL account (created for migration, funded with bonding curve SOL)"
                    ],
                    "writable": true
                },
                {
                    "name": "payer_token",
                    "docs": [
                        "Payer's token account (receives tokens from bonding curve)"
                    ],
                    "writable": true
                },
                {
                    "name": "raydium_program",
                    "address": "CPMMoo8L3F4NbTegBCKVNunggL7H1ZpdTHKxQB5qKP1C"
                },
                {
                    "name": "amm_config",
                    "docs": [
                        "Raydium AMM config"
                    ]
                },
                {
                    "name": "raydium_authority",
                    "docs": [
                        "Raydium authority PDA"
                    ]
                },
                {
                    "name": "pool_state",
                    "docs": [
                        "Raydium pool state PDA (created by Raydium via init)"
                    ],
                    "writable": true
                },
                {
                    "name": "wsol_mint",
                    "docs": [
                        "WSOL mint"
                    ],
                    "address": "So11111111111111111111111111111111111111112"
                },
                {
                    "name": "token_0_vault",
                    "docs": [
                        "Pool token 0 vault (WSOL or token depending on ordering)"
                    ],
                    "writable": true
                },
                {
                    "name": "token_1_vault",
                    "docs": [
                        "Pool token 1 vault"
                    ],
                    "writable": true
                },
                {
                    "name": "lp_mint",
                    "docs": [
                        "LP token mint PDA (created by Raydium via init)"
                    ],
                    "writable": true
                },
                {
                    "name": "payer_lp_token",
                    "docs": [
                        "Payer's LP token account (receives LP tokens, then burned)"
                    ],
                    "writable": true
                },
                {
                    "name": "observation_state",
                    "docs": [
                        "Raydium observation state PDA (created by Raydium via init)"
                    ],
                    "writable": true
                },
                {
                    "name": "create_pool_fee",
                    "docs": [
                        "Raydium fee receiver (receives 0.15 SOL)"
                    ],
                    "writable": true
                },
                {
                    "name": "token_program"
                },
                {
                    "name": "token_2022_program"
                },
                {
                    "name": "associated_token_program"
                },
                {
                    "name": "system_program",
                    "address": "11111111111111111111111111111111"
                },
                {
                    "name": "rent",
                    "address": "SysvarRent111111111111111111111111111111111"
                }
            ],
            "args": []
        },
        {
            "name": "reclaim_failed_token",
            "docs": [
                "[V12] Reclaim SOL from a failed token (inactive for 1+ epochs)."
            ],
            "discriminator": [
                20,
                104,
                182,
                102,
                23,
                150,
                59,
                179
            ],
            "accounts": [
                {
                    "name": "payer",
                    "writable": true,
                    "signer": true
                },
                {
                    "name": "mint"
                },
                {
                    "name": "bonding_curve",
                    "writable": true,
                    "pda": {
                        "seeds": [
                            {
                                "kind": "const",
                                "value": [
                                    98,
                                    111,
                                    110,
                                    100,
                                    105,
                                    110,
                                    103,
                                    95,
                                    99,
                                    117,
                                    114,
                                    118,
                                    101
                                ]
                            },
                            {
                                "kind": "account",
                                "path": "mint"
                            }
                        ]
                    }
                },
                {
                    "name": "token_treasury",
                    "writable": true,
                    "pda": {
                        "seeds": [
                            {
                                "kind": "const",
                                "value": [
                                    116,
                                    114,
                                    101,
                                    97,
                                    115,
                                    117,
                                    114,
                                    121
                                ]
                            },
                            {
                                "kind": "account",
                                "path": "mint"
                            }
                        ]
                    }
                },
                {
                    "name": "protocol_treasury",
                    "docs": [
                        "[V3.2] Protocol treasury receives reclaimed SOL (was platform_treasury)"
                    ],
                    "writable": true,
                    "pda": {
                        "seeds": [
                            {
                                "kind": "const",
                                "value": [
                                    112,
                                    114,
                                    111,
                                    116,
                                    111,
                                    99,
                                    111,
                                    108,
                                    95,
                                    116,
                                    114,
                                    101,
                                    97,
                                    115,
                                    117,
                                    114,
                                    121,
                                    95,
                                    118,
                                    49,
                                    49
                                ]
                            }
                        ]
                    }
                },
                {
                    "name": "system_program",
                    "address": "11111111111111111111111111111111"
                }
            ],
            "args": []
        },
        {
            "name": "repay",
            "docs": [
                "[V2.4] Repay SOL debt and receive collateral back.",
                "Partial repay reduces debt. Full repay returns all collateral and closes position."
            ],
            "discriminator": [
                234,
                103,
                67,
                82,
                208,
                234,
                219,
                166
            ],
            "accounts": [
                {
                    "name": "borrower",
                    "writable": true,
                    "signer": true
                },
                {
                    "name": "mint"
                },
                {
                    "name": "treasury",
                    "writable": true,
                    "pda": {
                        "seeds": [
                            {
                                "kind": "const",
                                "value": [
                                    116,
                                    114,
                                    101,
                                    97,
                                    115,
                                    117,
                                    114,
                                    121
                                ]
                            },
                            {
                                "kind": "account",
                                "path": "mint"
                            }
                        ]
                    }
                },
                {
                    "name": "collateral_vault",
                    "docs": [
                        "Collateral vault - returns tokens on repay"
                    ],
                    "writable": true,
                    "pda": {
                        "seeds": [
                            {
                                "kind": "const",
                                "value": [
                                    99,
                                    111,
                                    108,
                                    108,
                                    97,
                                    116,
                                    101,
                                    114,
                                    97,
                                    108,
                                    95,
                                    118,
                                    97,
                                    117,
                                    108,
                                    116
                                ]
                            },
                            {
                                "kind": "account",
                                "path": "mint"
                            }
                        ]
                    }
                },
                {
                    "name": "borrower_token_account",
                    "docs": [
                        "Borrower's token account (receives collateral back on full repay)"
                    ],
                    "writable": true,
                    "pda": {
                        "seeds": [
                            {
                                "kind": "account",
                                "path": "borrower"
                            },
                            {
                                "kind": "account",
                                "path": "token_program"
                            },
                            {
                                "kind": "account",
                                "path": "mint"
                            }
                        ],
                        "program": {
                            "kind": "const",
                            "value": [
                                140,
                                151,
                                37,
                                143,
                                78,
                                36,
                                137,
                                241,
                                187,
                                61,
                                16,
                                41,
                                20,
                                142,
                                13,
                                131,
                                11,
                                90,
                                19,
                                153,
                                218,
                                255,
                                16,
                                132,
                                4,
                                142,
                                123,
                                216,
                                219,
                                233,
                                248,
                                89
                            ]
                        }
                    }
                },
                {
                    "name": "loan_position",
                    "docs": [
                        "Loan position PDA"
                    ],
                    "writable": true,
                    "pda": {
                        "seeds": [
                            {
                                "kind": "const",
                                "value": [
                                    108,
                                    111,
                                    97,
                                    110
                                ]
                            },
                            {
                                "kind": "account",
                                "path": "mint"
                            },
                            {
                                "kind": "account",
                                "path": "borrower"
                            }
                        ]
                    }
                },
                {
                    "name": "torch_vault",
                    "docs": [
                        "[V18] Optional: Torch vault — SOL repaid from vault, collateral returned to vault ATA"
                    ],
                    "writable": true,
                    "optional": true
                },
                {
                    "name": "vault_wallet_link",
                    "docs": [
                        "[V18] Optional: Proves borrower is authorized to use the vault"
                    ],
                    "optional": true,
                    "pda": {
                        "seeds": [
                            {
                                "kind": "const",
                                "value": [
                                    118,
                                    97,
                                    117,
                                    108,
                                    116,
                                    95,
                                    119,
                                    97,
                                    108,
                                    108,
                                    101,
                                    116
                                ]
                            },
                            {
                                "kind": "account",
                                "path": "borrower"
                            }
                        ]
                    }
                },
                {
                    "name": "vault_token_account",
                    "docs": [
                        "[V18] Optional: Vault's token ATA — returned collateral goes here"
                    ],
                    "writable": true,
                    "optional": true,
                    "pda": {
                        "seeds": [
                            {
                                "kind": "account",
                                "path": "torch_vault"
                            },
                            {
                                "kind": "account",
                                "path": "token_program"
                            },
                            {
                                "kind": "account",
                                "path": "mint"
                            }
                        ],
                        "program": {
                            "kind": "const",
                            "value": [
                                140,
                                151,
                                37,
                                143,
                                78,
                                36,
                                137,
                                241,
                                187,
                                61,
                                16,
                                41,
                                20,
                                142,
                                13,
                                131,
                                11,
                                90,
                                19,
                                153,
                                218,
                                255,
                                16,
                                132,
                                4,
                                142,
                                123,
                                216,
                                219,
                                233,
                                248,
                                89
                            ]
                        }
                    }
                },
                {
                    "name": "token_program"
                },
                {
                    "name": "system_program",
                    "address": "11111111111111111111111111111111"
                }
            ],
            "args": [
                {
                    "name": "sol_amount",
                    "type": "u64"
                }
            ]
        },
        {
            "name": "sell",
            "docs": [
                "Sell tokens back to the bonding curve."
            ],
            "discriminator": [
                51,
                230,
                133,
                164,
                1,
                127,
                131,
                173
            ],
            "accounts": [
                {
                    "name": "seller",
                    "writable": true,
                    "signer": true
                },
                {
                    "name": "mint"
                },
                {
                    "name": "bonding_curve",
                    "writable": true,
                    "pda": {
                        "seeds": [
                            {
                                "kind": "const",
                                "value": [
                                    98,
                                    111,
                                    110,
                                    100,
                                    105,
                                    110,
                                    103,
                                    95,
                                    99,
                                    117,
                                    114,
                                    118,
                                    101
                                ]
                            },
                            {
                                "kind": "account",
                                "path": "mint"
                            }
                        ]
                    }
                },
                {
                    "name": "token_vault",
                    "writable": true,
                    "pda": {
                        "seeds": [
                            {
                                "kind": "account",
                                "path": "bonding_curve"
                            },
                            {
                                "kind": "account",
                                "path": "token_program"
                            },
                            {
                                "kind": "account",
                                "path": "mint"
                            }
                        ],
                        "program": {
                            "kind": "const",
                            "value": [
                                140,
                                151,
                                37,
                                143,
                                78,
                                36,
                                137,
                                241,
                                187,
                                61,
                                16,
                                41,
                                20,
                                142,
                                13,
                                131,
                                11,
                                90,
                                19,
                                153,
                                218,
                                255,
                                16,
                                132,
                                4,
                                142,
                                123,
                                216,
                                219,
                                233,
                                248,
                                89
                            ]
                        }
                    }
                },
                {
                    "name": "seller_token_account",
                    "writable": true,
                    "pda": {
                        "seeds": [
                            {
                                "kind": "account",
                                "path": "seller"
                            },
                            {
                                "kind": "account",
                                "path": "token_program"
                            },
                            {
                                "kind": "account",
                                "path": "mint"
                            }
                        ],
                        "program": {
                            "kind": "const",
                            "value": [
                                140,
                                151,
                                37,
                                143,
                                78,
                                36,
                                137,
                                241,
                                187,
                                61,
                                16,
                                41,
                                20,
                                142,
                                13,
                                131,
                                11,
                                90,
                                19,
                                153,
                                218,
                                255,
                                16,
                                132,
                                4,
                                142,
                                123,
                                216,
                                219,
                                233,
                                248,
                                89
                            ]
                        }
                    }
                },
                {
                    "name": "user_position",
                    "pda": {
                        "seeds": [
                            {
                                "kind": "const",
                                "value": [
                                    117,
                                    115,
                                    101,
                                    114,
                                    95,
                                    112,
                                    111,
                                    115,
                                    105,
                                    116,
                                    105,
                                    111,
                                    110
                                ]
                            },
                            {
                                "kind": "account",
                                "path": "bonding_curve"
                            },
                            {
                                "kind": "account",
                                "path": "seller"
                            }
                        ]
                    }
                },
                {
                    "name": "token_treasury",
                    "docs": [
                        "Per-token treasury receives sell fee [V2]"
                    ],
                    "writable": true,
                    "pda": {
                        "seeds": [
                            {
                                "kind": "const",
                                "value": [
                                    116,
                                    114,
                                    101,
                                    97,
                                    115,
                                    117,
                                    114,
                                    121
                                ]
                            },
                            {
                                "kind": "account",
                                "path": "mint"
                            }
                        ]
                    }
                },
                {
                    "name": "user_stats",
                    "docs": [
                        "[V4] Optional: User stats for volume tracking (platform rewards)"
                    ],
                    "writable": true,
                    "optional": true,
                    "pda": {
                        "seeds": [
                            {
                                "kind": "const",
                                "value": [
                                    117,
                                    115,
                                    101,
                                    114,
                                    95,
                                    115,
                                    116,
                                    97,
                                    116,
                                    115
                                ]
                            },
                            {
                                "kind": "account",
                                "path": "seller"
                            }
                        ]
                    }
                },
                {
                    "name": "protocol_treasury",
                    "docs": [
                        "[V11] Optional: Protocol treasury receives protocol fees",
                        "If provided, fees go here instead of legacy wallet"
                    ],
                    "writable": true,
                    "optional": true,
                    "pda": {
                        "seeds": [
                            {
                                "kind": "const",
                                "value": [
                                    112,
                                    114,
                                    111,
                                    116,
                                    111,
                                    99,
                                    111,
                                    108,
                                    95,
                                    116,
                                    114,
                                    101,
                                    97,
                                    115,
                                    117,
                                    114,
                                    121,
                                    95,
                                    118,
                                    49,
                                    49
                                ]
                            }
                        ]
                    }
                },
                {
                    "name": "torch_vault",
                    "docs": [
                        "[V18] Optional: Torch vault as SOL destination (agent safety)"
                    ],
                    "writable": true,
                    "optional": true
                },
                {
                    "name": "vault_wallet_link",
                    "docs": [
                        "[V18] Optional: Proves seller is authorized to use the vault"
                    ],
                    "optional": true,
                    "pda": {
                        "seeds": [
                            {
                                "kind": "const",
                                "value": [
                                    118,
                                    97,
                                    117,
                                    108,
                                    116,
                                    95,
                                    119,
                                    97,
                                    108,
                                    108,
                                    101,
                                    116
                                ]
                            },
                            {
                                "kind": "account",
                                "path": "seller"
                            }
                        ]
                    }
                },
                {
                    "name": "vault_token_account",
                    "docs": [
                        "[V18] Optional: Vault's token ATA — tokens sold from here instead of seller's wallet"
                    ],
                    "writable": true,
                    "optional": true,
                    "pda": {
                        "seeds": [
                            {
                                "kind": "account",
                                "path": "torch_vault"
                            },
                            {
                                "kind": "account",
                                "path": "token_program"
                            },
                            {
                                "kind": "account",
                                "path": "mint"
                            }
                        ],
                        "program": {
                            "kind": "const",
                            "value": [
                                140,
                                151,
                                37,
                                143,
                                78,
                                36,
                                137,
                                241,
                                187,
                                61,
                                16,
                                41,
                                20,
                                142,
                                13,
                                131,
                                11,
                                90,
                                19,
                                153,
                                218,
                                255,
                                16,
                                132,
                                4,
                                142,
                                123,
                                216,
                                219,
                                233,
                                248,
                                89
                            ]
                        }
                    }
                },
                {
                    "name": "token_program"
                },
                {
                    "name": "system_program",
                    "address": "11111111111111111111111111111111"
                }
            ],
            "args": [
                {
                    "name": "args",
                    "type": {
                        "defined": {
                            "name": "SellArgs"
                        }
                    }
                }
            ]
        },
        {
            "name": "star_token",
            "docs": [
                "[V10] Star a token to show appreciation.",
                "When 2000 stars is reached, auto-pays accumulated SOL to creator."
            ],
            "discriminator": [
                206,
                110,
                187,
                117,
                14,
                104,
                152,
                233
            ],
            "accounts": [
                {
                    "name": "user",
                    "writable": true,
                    "signer": true
                },
                {
                    "name": "mint",
                    "docs": [
                        "Token mint being starred"
                    ]
                },
                {
                    "name": "bonding_curve",
                    "docs": [
                        "Bonding curve - to get creator address for auto-payout"
                    ],
                    "pda": {
                        "seeds": [
                            {
                                "kind": "const",
                                "value": [
                                    98,
                                    111,
                                    110,
                                    100,
                                    105,
                                    110,
                                    103,
                                    95,
                                    99,
                                    117,
                                    114,
                                    118,
                                    101
                                ]
                            },
                            {
                                "kind": "account",
                                "path": "mint"
                            }
                        ]
                    }
                },
                {
                    "name": "token_treasury",
                    "docs": [
                        "Token treasury receives star SOL and tracks stars"
                    ],
                    "writable": true,
                    "pda": {
                        "seeds": [
                            {
                                "kind": "const",
                                "value": [
                                    116,
                                    114,
                                    101,
                                    97,
                                    115,
                                    117,
                                    114,
                                    121
                                ]
                            },
                            {
                                "kind": "account",
                                "path": "mint"
                            }
                        ]
                    }
                },
                {
                    "name": "creator",
                    "writable": true
                },
                {
                    "name": "star_record",
                    "docs": [
                        "Star record PDA - prevents double-starring"
                    ],
                    "writable": true,
                    "pda": {
                        "seeds": [
                            {
                                "kind": "const",
                                "value": [
                                    115,
                                    116,
                                    97,
                                    114,
                                    95,
                                    114,
                                    101,
                                    99,
                                    111,
                                    114,
                                    100
                                ]
                            },
                            {
                                "kind": "account",
                                "path": "user"
                            },
                            {
                                "kind": "account",
                                "path": "mint"
                            }
                        ]
                    }
                },
                {
                    "name": "torch_vault",
                    "docs": [
                        "[V18] Optional: Torch vault as SOL source (agent safety)"
                    ],
                    "writable": true,
                    "optional": true
                },
                {
                    "name": "vault_wallet_link",
                    "docs": [
                        "[V18] Optional: Proves user is authorized to use the vault"
                    ],
                    "optional": true,
                    "pda": {
                        "seeds": [
                            {
                                "kind": "const",
                                "value": [
                                    118,
                                    97,
                                    117,
                                    108,
                                    116,
                                    95,
                                    119,
                                    97,
                                    108,
                                    108,
                                    101,
                                    116
                                ]
                            },
                            {
                                "kind": "account",
                                "path": "user"
                            }
                        ]
                    }
                },
                {
                    "name": "system_program",
                    "address": "11111111111111111111111111111111"
                }
            ],
            "args": []
        },
        {
            "name": "transfer_authority",
            "docs": [
                "[V14.1] Transfer vault authority to a new wallet.",
                "Does NOT affect wallet links."
            ],
            "discriminator": [
                48,
                169,
                76,
                72,
                229,
                180,
                55,
                161
            ],
            "accounts": [
                {
                    "name": "authority",
                    "signer": true,
                    "relations": [
                        "vault"
                    ]
                },
                {
                    "name": "vault",
                    "writable": true,
                    "pda": {
                        "seeds": [
                            {
                                "kind": "const",
                                "value": [
                                    116,
                                    111,
                                    114,
                                    99,
                                    104,
                                    95,
                                    118,
                                    97,
                                    117,
                                    108,
                                    116
                                ]
                            },
                            {
                                "kind": "account",
                                "path": "vault.creator",
                                "account": "TorchVault"
                            }
                        ]
                    }
                },
                {
                    "name": "new_authority"
                }
            ],
            "args": []
        },
        {
            "name": "unlink_wallet",
            "docs": [
                "[V14.1] Unlink a wallet from a vault. Authority only.",
                "Closes the VaultWalletLink PDA, returning rent to authority."
            ],
            "discriminator": [
                220,
                121,
                97,
                13,
                193,
                137,
                209,
                159
            ],
            "accounts": [
                {
                    "name": "authority",
                    "writable": true,
                    "signer": true,
                    "relations": [
                        "vault"
                    ]
                },
                {
                    "name": "vault",
                    "writable": true,
                    "pda": {
                        "seeds": [
                            {
                                "kind": "const",
                                "value": [
                                    116,
                                    111,
                                    114,
                                    99,
                                    104,
                                    95,
                                    118,
                                    97,
                                    117,
                                    108,
                                    116
                                ]
                            },
                            {
                                "kind": "account",
                                "path": "vault.creator",
                                "account": "TorchVault"
                            }
                        ]
                    }
                },
                {
                    "name": "wallet_to_unlink"
                },
                {
                    "name": "wallet_link",
                    "writable": true,
                    "pda": {
                        "seeds": [
                            {
                                "kind": "const",
                                "value": [
                                    118,
                                    97,
                                    117,
                                    108,
                                    116,
                                    95,
                                    119,
                                    97,
                                    108,
                                    108,
                                    101,
                                    116
                                ]
                            },
                            {
                                "kind": "account",
                                "path": "wallet_to_unlink"
                            }
                        ]
                    }
                },
                {
                    "name": "system_program",
                    "address": "11111111111111111111111111111111"
                }
            ],
            "args": []
        },
        {
            "name": "update_dev_wallet",
            "docs": [
                "[V8] Update the dev wallet address."
            ],
            "discriminator": [
                152,
                37,
                243,
                206,
                192,
                150,
                129,
                200
            ],
            "accounts": [
                {
                    "name": "authority",
                    "signer": true,
                    "relations": [
                        "global_config"
                    ]
                },
                {
                    "name": "global_config",
                    "writable": true,
                    "pda": {
                        "seeds": [
                            {
                                "kind": "const",
                                "value": [
                                    103,
                                    108,
                                    111,
                                    98,
                                    97,
                                    108,
                                    95,
                                    99,
                                    111,
                                    110,
                                    102,
                                    105,
                                    103
                                ]
                            }
                        ]
                    }
                },
                {
                    "name": "new_dev_wallet"
                }
            ],
            "args": []
        },
        {
            "name": "vault_swap",
            "docs": [
                "[V19] Vault-routed Raydium CPMM swap for migrated Torch tokens.",
                "Controller wallet signs, vault PDA executes. Full custody preserved.",
                "Handles both buy (SOL→Token) and sell (Token→SOL) via `is_buy` flag."
            ],
            "discriminator": [
                143,
                194,
                154,
                138,
                230,
                222,
                237,
                28
            ],
            "accounts": [
                {
                    "name": "signer",
                    "docs": [
                        "Controller wallet (linked to vault)"
                    ],
                    "writable": true,
                    "signer": true
                },
                {
                    "name": "torch_vault",
                    "docs": [
                        "Vault (SOL source/destination)"
                    ],
                    "writable": true,
                    "pda": {
                        "seeds": [
                            {
                                "kind": "const",
                                "value": [
                                    116,
                                    111,
                                    114,
                                    99,
                                    104,
                                    95,
                                    118,
                                    97,
                                    117,
                                    108,
                                    116
                                ]
                            },
                            {
                                "kind": "account",
                                "path": "torch_vault.creator",
                                "account": "TorchVault"
                            }
                        ]
                    }
                },
                {
                    "name": "vault_wallet_link",
                    "docs": [
                        "Vault wallet link (proves signer is authorized)"
                    ],
                    "pda": {
                        "seeds": [
                            {
                                "kind": "const",
                                "value": [
                                    118,
                                    97,
                                    117,
                                    108,
                                    116,
                                    95,
                                    119,
                                    97,
                                    108,
                                    108,
                                    101,
                                    116
                                ]
                            },
                            {
                                "kind": "account",
                                "path": "signer"
                            }
                        ]
                    }
                },
                {
                    "name": "mint",
                    "docs": [
                        "Token mint (mutable for Token-2022 transfer fee bookkeeping)"
                    ],
                    "writable": true
                },
                {
                    "name": "bonding_curve",
                    "docs": [
                        "Bonding curve (validates this is a Torch token + migrated)"
                    ],
                    "pda": {
                        "seeds": [
                            {
                                "kind": "const",
                                "value": [
                                    98,
                                    111,
                                    110,
                                    100,
                                    105,
                                    110,
                                    103,
                                    95,
                                    99,
                                    117,
                                    114,
                                    118,
                                    101
                                ]
                            },
                            {
                                "kind": "account",
                                "path": "mint"
                            }
                        ]
                    }
                },
                {
                    "name": "vault_token_account",
                    "docs": [
                        "Vault's token ATA (Token-2022)",
                        "Token source (sell) or destination (buy)"
                    ],
                    "writable": true,
                    "pda": {
                        "seeds": [
                            {
                                "kind": "account",
                                "path": "torch_vault"
                            },
                            {
                                "kind": "account",
                                "path": "token_2022_program"
                            },
                            {
                                "kind": "account",
                                "path": "mint"
                            }
                        ],
                        "program": {
                            "kind": "const",
                            "value": [
                                140,
                                151,
                                37,
                                143,
                                78,
                                36,
                                137,
                                241,
                                187,
                                61,
                                16,
                                41,
                                20,
                                142,
                                13,
                                131,
                                11,
                                90,
                                19,
                                153,
                                218,
                                255,
                                16,
                                132,
                                4,
                                142,
                                123,
                                216,
                                219,
                                233,
                                248,
                                89
                            ]
                        }
                    }
                },
                {
                    "name": "vault_wsol_account",
                    "docs": [
                        "Vault's WSOL ATA (SPL Token)",
                        "SOL source (buy) or destination (sell)"
                    ],
                    "writable": true
                },
                {
                    "name": "raydium_program",
                    "address": "CPMMoo8L3F4NbTegBCKVNunggL7H1ZpdTHKxQB5qKP1C"
                },
                {
                    "name": "raydium_authority"
                },
                {
                    "name": "amm_config",
                    "docs": [
                        "Raydium AMM config"
                    ]
                },
                {
                    "name": "pool_state",
                    "docs": [
                        "Raydium pool state"
                    ],
                    "writable": true
                },
                {
                    "name": "pool_token_vault_0",
                    "docs": [
                        "Pool token vault 0"
                    ],
                    "writable": true
                },
                {
                    "name": "pool_token_vault_1",
                    "docs": [
                        "Pool token vault 1"
                    ],
                    "writable": true
                },
                {
                    "name": "observation_state",
                    "docs": [
                        "Raydium observation state"
                    ],
                    "writable": true
                },
                {
                    "name": "wsol_mint",
                    "docs": [
                        "WSOL mint"
                    ],
                    "address": "So11111111111111111111111111111111111111112"
                },
                {
                    "name": "token_program",
                    "docs": [
                        "SPL Token program (for WSOL operations)"
                    ]
                },
                {
                    "name": "token_2022_program",
                    "docs": [
                        "Token-2022 program (for Torch token operations)"
                    ]
                },
                {
                    "name": "associated_token_program",
                    "docs": [
                        "Associated Token Program (for WSOL ATA creation)"
                    ],
                    "address": "ATokenGPvbdGVxr1b2hvZbsiqW5xWH25efTNsLJA8knL"
                },
                {
                    "name": "system_program",
                    "address": "11111111111111111111111111111111"
                }
            ],
            "args": [
                {
                    "name": "amount_in",
                    "type": "u64"
                },
                {
                    "name": "minimum_amount_out",
                    "type": "u64"
                },
                {
                    "name": "is_buy",
                    "type": "bool"
                }
            ]
        },
        {
            "name": "withdraw_tokens",
            "docs": [
                "[V18] Withdraw tokens from vault ATA. Authority only.",
                "Composability escape hatch for external DeFi usage."
            ],
            "discriminator": [
                2,
                4,
                225,
                61,
                19,
                182,
                106,
                170
            ],
            "accounts": [
                {
                    "name": "authority",
                    "writable": true,
                    "signer": true,
                    "relations": [
                        "vault"
                    ]
                },
                {
                    "name": "vault",
                    "writable": true,
                    "pda": {
                        "seeds": [
                            {
                                "kind": "const",
                                "value": [
                                    116,
                                    111,
                                    114,
                                    99,
                                    104,
                                    95,
                                    118,
                                    97,
                                    117,
                                    108,
                                    116
                                ]
                            },
                            {
                                "kind": "account",
                                "path": "vault.creator",
                                "account": "TorchVault"
                            }
                        ]
                    }
                },
                {
                    "name": "mint"
                },
                {
                    "name": "vault_token_account",
                    "docs": [
                        "Vault's token ATA (source)"
                    ],
                    "writable": true,
                    "pda": {
                        "seeds": [
                            {
                                "kind": "account",
                                "path": "vault"
                            },
                            {
                                "kind": "account",
                                "path": "token_program"
                            },
                            {
                                "kind": "account",
                                "path": "mint"
                            }
                        ],
                        "program": {
                            "kind": "const",
                            "value": [
                                140,
                                151,
                                37,
                                143,
                                78,
                                36,
                                137,
                                241,
                                187,
                                61,
                                16,
                                41,
                                20,
                                142,
                                13,
                                131,
                                11,
                                90,
                                19,
                                153,
                                218,
                                255,
                                16,
                                132,
                                4,
                                142,
                                123,
                                216,
                                219,
                                233,
                                248,
                                89
                            ]
                        }
                    }
                },
                {
                    "name": "destination_token_account",
                    "docs": [
                        "Destination token account (any wallet's ATA)"
                    ],
                    "writable": true
                },
                {
                    "name": "token_program"
                }
            ],
            "args": [
                {
                    "name": "amount",
                    "type": "u64"
                }
            ]
        },
        {
            "name": "withdraw_vault",
            "docs": [
                "[V14.1] Withdraw SOL from vault. Authority only."
            ],
            "discriminator": [
                135,
                7,
                237,
                120,
                149,
                94,
                95,
                7
            ],
            "accounts": [
                {
                    "name": "authority",
                    "writable": true,
                    "signer": true,
                    "relations": [
                        "vault"
                    ]
                },
                {
                    "name": "vault",
                    "writable": true,
                    "pda": {
                        "seeds": [
                            {
                                "kind": "const",
                                "value": [
                                    116,
                                    111,
                                    114,
                                    99,
                                    104,
                                    95,
                                    118,
                                    97,
                                    117,
                                    108,
                                    116
                                ]
                            },
                            {
                                "kind": "account",
                                "path": "vault.creator",
                                "account": "TorchVault"
                            }
                        ]
                    }
                },
                {
                    "name": "system_program",
                    "address": "11111111111111111111111111111111"
                }
            ],
            "args": [
                {
                    "name": "sol_amount",
                    "type": "u64"
                }
            ]
        }
    ],
    "accounts": [
        {
            "name": "BondingCurve",
            "discriminator": [
                23,
                183,
                248,
                55,
                96,
                216,
                172,
                96
            ]
        },
        {
            "name": "GlobalConfig",
            "discriminator": [
                149,
                8,
                156,
                202,
                160,
                252,
                176,
                217
            ]
        },
        {
            "name": "LoanPosition",
            "discriminator": [
                45,
                172,
                28,
                194,
                82,
                206,
                243,
                190
            ]
        },
        {
            "name": "ProtocolTreasury",
            "discriminator": [
                162,
                26,
                123,
                61,
                102,
                146,
                47,
                73
            ]
        },
        {
            "name": "StarRecord",
            "discriminator": [
                187,
                154,
                15,
                146,
                146,
                78,
                20,
                77
            ]
        },
        {
            "name": "TorchVault",
            "discriminator": [
                140,
                65,
                129,
                56,
                151,
                186,
                2,
                71
            ]
        },
        {
            "name": "Treasury",
            "discriminator": [
                238,
                239,
                123,
                238,
                89,
                1,
                168,
                253
            ]
        },
        {
            "name": "UserPosition",
            "discriminator": [
                251,
                248,
                209,
                245,
                83,
                234,
                17,
                27
            ]
        },
        {
            "name": "UserStats",
            "discriminator": [
                176,
                223,
                136,
                27,
                122,
                79,
                32,
                227
            ]
        },
        {
            "name": "VaultWalletLink",
            "discriminator": [
                111,
                59,
                70,
                89,
                148,
                117,
                217,
                156
            ]
        }
    ],
    "events": [
        {
            "name": "LoanCreated",
            "discriminator": [
                142,
                148,
                28,
                215,
                65,
                185,
                246,
                200
            ]
        },
        {
            "name": "LoanLiquidated",
            "discriminator": [
                1,
                29,
                28,
                96,
                66,
                95,
                8,
                204
            ]
        },
        {
            "name": "LoanRepaid",
            "discriminator": [
                202,
                183,
                88,
                60,
                211,
                54,
                142,
                243
            ]
        },
        {
            "name": "RevivalContribution",
            "discriminator": [
                222,
                122,
                165,
                165,
                149,
                122,
                80,
                240
            ]
        },
        {
            "name": "TokenRevived",
            "discriminator": [
                112,
                221,
                180,
                105,
                19,
                218,
                52,
                101
            ]
        },
        {
            "name": "VaultSwapExecuted",
            "discriminator": [
                76,
                211,
                61,
                189,
                247,
                44,
                198,
                60
            ]
        }
    ],
    "errors": [
        {
            "code": 6000,
            "name": "MathOverflow",
            "msg": "Arithmetic overflow"
        },
        {
            "code": 6001,
            "name": "SlippageExceeded",
            "msg": "Slippage tolerance exceeded"
        },
        {
            "code": 6002,
            "name": "MaxWalletExceeded",
            "msg": "Would exceed 2% wallet cap"
        },
        {
            "code": 6003,
            "name": "InsufficientTokens",
            "msg": "Insufficient tokens in pool"
        },
        {
            "code": 6004,
            "name": "InsufficientSol",
            "msg": "Insufficient SOL in pool"
        },
        {
            "code": 6005,
            "name": "InsufficientUserBalance",
            "msg": "Insufficient user balance"
        },
        {
            "code": 6006,
            "name": "BondingComplete",
            "msg": "Bonding curve already complete"
        },
        {
            "code": 6007,
            "name": "BondingNotComplete",
            "msg": "Bonding curve not yet complete"
        },
        {
            "code": 6008,
            "name": "AlreadyVoted",
            "msg": "Already voted"
        },
        {
            "code": 6009,
            "name": "NoTokensToVote",
            "msg": "No tokens to vote"
        },
        {
            "code": 6010,
            "name": "AlreadyMigrated",
            "msg": "Already migrated"
        },
        {
            "code": 6011,
            "name": "InvalidAuthority",
            "msg": "Invalid authority"
        },
        {
            "code": 6012,
            "name": "AmountTooSmall",
            "msg": "Amount too small"
        },
        {
            "code": 6013,
            "name": "ProtocolPaused",
            "msg": "Protocol paused"
        },
        {
            "code": 6014,
            "name": "ZeroAmount",
            "msg": "Zero amount not allowed"
        },
        {
            "code": 6015,
            "name": "NameTooLong",
            "msg": "Name too long"
        },
        {
            "code": 6016,
            "name": "SymbolTooLong",
            "msg": "Symbol too long"
        },
        {
            "code": 6017,
            "name": "UriTooLong",
            "msg": "URI too long"
        },
        {
            "code": 6018,
            "name": "BuybackTooSoon",
            "msg": "Buyback interval not elapsed"
        },
        {
            "code": 6019,
            "name": "InsufficientTreasury",
            "msg": "Treasury has insufficient SOL"
        },
        {
            "code": 6020,
            "name": "VoteNotFinalized",
            "msg": "Vote not finalized"
        },
        {
            "code": 6021,
            "name": "NotToken2022",
            "msg": "This operation requires a Token-2022 mint"
        },
        {
            "code": 6022,
            "name": "VoteRequired",
            "msg": "Vote is required on first buy"
        },
        {
            "code": 6023,
            "name": "AlreadyReclaimed",
            "msg": "Token has already been reclaimed"
        },
        {
            "code": 6024,
            "name": "TokenStillActive",
            "msg": "Token is still active, cannot reclaim yet"
        },
        {
            "code": 6025,
            "name": "BelowReclaimThreshold",
            "msg": "Token SOL balance below reclaim threshold"
        },
        {
            "code": 6026,
            "name": "EpochNotComplete",
            "msg": "Epoch has not ended yet"
        },
        {
            "code": 6027,
            "name": "AlreadyClaimed",
            "msg": "Already claimed rewards for this epoch"
        },
        {
            "code": 6028,
            "name": "NoRewardsAvailable",
            "msg": "No rewards available to claim"
        },
        {
            "code": 6029,
            "name": "NoVolumeInEpoch",
            "msg": "No volume recorded in claimable epoch"
        },
        {
            "code": 6030,
            "name": "NotMigrated",
            "msg": "Token not migrated to DEX yet"
        },
        {
            "code": 6031,
            "name": "PoolCreationFailed",
            "msg": "Raydium pool creation failed"
        },
        {
            "code": 6032,
            "name": "InsufficientMigrationFee",
            "msg": "Insufficient treasury balance for migration fee"
        },
        {
            "code": 6033,
            "name": "CannotStarSelf",
            "msg": "Cannot star yourself"
        },
        {
            "code": 6034,
            "name": "InvalidDevWallet",
            "msg": "Invalid dev wallet address"
        },
        {
            "code": 6035,
            "name": "Unauthorized",
            "msg": "Unauthorized - only authority can perform this action"
        },
        {
            "code": 6036,
            "name": "BaselineNotInitialized",
            "msg": "Baseline must be initialized before auto buyback"
        },
        {
            "code": 6037,
            "name": "ZeroPoolReserves",
            "msg": "Pool reserves cannot be zero"
        },
        {
            "code": 6038,
            "name": "RatioAboveThreshold",
            "msg": "Price above threshold - no buyback needed"
        },
        {
            "code": 6039,
            "name": "AtReserveFloor",
            "msg": "Treasury at reserve floor - cannot execute buyback"
        },
        {
            "code": 6040,
            "name": "InsufficientVolumeForRewards",
            "msg": "Insufficient volume for protocol rewards (need >= 10 SOL/epoch)"
        },
        {
            "code": 6041,
            "name": "ProtocolTreasuryBelowFloor",
            "msg": "Protocol treasury below reserve floor"
        },
        {
            "code": 6042,
            "name": "ProtocolTreasuryAlreadyInitialized",
            "msg": "Protocol treasury already initialized"
        },
        {
            "code": 6043,
            "name": "TokenNotReclaimed",
            "msg": "Token has not been reclaimed - cannot contribute to revival"
        },
        {
            "code": 6044,
            "name": "LendingNotEnabled",
            "msg": "Lending is not enabled for this token"
        },
        {
            "code": 6045,
            "name": "LendingRequiresMigration",
            "msg": "Token must be migrated to DEX before lending"
        },
        {
            "code": 6046,
            "name": "LtvExceeded",
            "msg": "Loan-to-value ratio exceeds maximum"
        },
        {
            "code": 6047,
            "name": "LendingCapExceeded",
            "msg": "Treasury lending capacity exhausted (utilization cap reached)"
        },
        {
            "code": 6048,
            "name": "BorrowTooSmall",
            "msg": "Borrow amount below minimum (0.1 SOL)"
        },
        {
            "code": 6049,
            "name": "NoActiveLoan",
            "msg": "No active loan position"
        },
        {
            "code": 6050,
            "name": "NotLiquidatable",
            "msg": "Position is not liquidatable (LTV below threshold)"
        },
        {
            "code": 6051,
            "name": "EmptyBorrowRequest",
            "msg": "Must provide collateral or borrow amount"
        },
        {
            "code": 6052,
            "name": "RepayExceedsDebt",
            "msg": "Repay amount exceeds total owed"
        },
        {
            "code": 6053,
            "name": "InvalidPoolAccount",
            "msg": "Invalid Raydium pool account (wrong owner, vault, or mint)"
        },
        {
            "code": 6054,
            "name": "InsufficientVaultBalance",
            "msg": "Insufficient vault balance"
        },
        {
            "code": 6055,
            "name": "VaultUnauthorized",
            "msg": "Unauthorized - only vault authority can perform this action"
        },
        {
            "code": 6056,
            "name": "WalletNotLinked",
            "msg": "Wallet is not linked to any vault"
        },
        {
            "code": 6057,
            "name": "VaultWalletLinkMismatch",
            "msg": "Wallet link does not point to the provided vault"
        },
        {
            "code": 6058,
            "name": "InvalidWsolAccount",
            "msg": "Invalid WSOL account - must be vault's WSOL ATA"
        }
    ],
    "types": [
        {
            "name": "BondingCurve",
            "docs": [
                "Per-token bonding curve state"
            ],
            "type": {
                "kind": "struct",
                "fields": [
                    {
                        "name": "mint",
                        "docs": [
                            "Token mint"
                        ],
                        "type": "pubkey"
                    },
                    {
                        "name": "creator",
                        "docs": [
                            "Token creator"
                        ],
                        "type": "pubkey"
                    },
                    {
                        "name": "virtual_sol_reserves",
                        "docs": [
                            "Virtual SOL for pricing"
                        ],
                        "type": "u64"
                    },
                    {
                        "name": "virtual_token_reserves",
                        "docs": [
                            "Virtual tokens for pricing"
                        ],
                        "type": "u64"
                    },
                    {
                        "name": "real_sol_reserves",
                        "docs": [
                            "Actual SOL in pool"
                        ],
                        "type": "u64"
                    },
                    {
                        "name": "real_token_reserves",
                        "docs": [
                            "Actual tokens available"
                        ],
                        "type": "u64"
                    },
                    {
                        "name": "vote_vault_balance",
                        "docs": [
                            "[V2.2] Tokens in vote vault (10%, subject to community vote)",
                            "Held in Treasury's token account until vote finalizes"
                        ],
                        "type": "u64"
                    },
                    {
                        "name": "permanently_burned_tokens",
                        "docs": [
                            "Tokens permanently burned via post-migration buybacks"
                        ],
                        "type": "u64"
                    },
                    {
                        "name": "bonding_complete",
                        "docs": [
                            "Reached bonding target"
                        ],
                        "type": "bool"
                    },
                    {
                        "name": "bonding_complete_slot",
                        "docs": [
                            "Slot when bonding completed"
                        ],
                        "type": "u64"
                    },
                    {
                        "name": "votes_return",
                        "docs": [
                            "Votes to return tokens"
                        ],
                        "type": "u64"
                    },
                    {
                        "name": "votes_burn",
                        "docs": [
                            "Votes to burn tokens"
                        ],
                        "type": "u64"
                    },
                    {
                        "name": "total_voters",
                        "docs": [
                            "Total unique voters"
                        ],
                        "type": "u64"
                    },
                    {
                        "name": "vote_finalized",
                        "docs": [
                            "Voting ended"
                        ],
                        "type": "bool"
                    },
                    {
                        "name": "vote_result_return",
                        "docs": [
                            "Vote result"
                        ],
                        "type": "bool"
                    },
                    {
                        "name": "migrated",
                        "docs": [
                            "Migrated to DEX"
                        ],
                        "type": "bool"
                    },
                    {
                        "name": "is_token_2022",
                        "docs": [
                            "Is Token-2022 mint (V3)"
                        ],
                        "type": "bool"
                    },
                    {
                        "name": "last_activity_slot",
                        "docs": [
                            "Last activity slot (buy/sell) for V4 inactivity tracking"
                        ],
                        "type": "u64"
                    },
                    {
                        "name": "reclaimed",
                        "docs": [
                            "Has been reclaimed (V4 - failed token)"
                        ],
                        "type": "bool"
                    },
                    {
                        "name": "name",
                        "docs": [
                            "Token name"
                        ],
                        "type": {
                            "array": [
                                "u8",
                                32
                            ]
                        }
                    },
                    {
                        "name": "symbol",
                        "docs": [
                            "Token symbol"
                        ],
                        "type": {
                            "array": [
                                "u8",
                                10
                            ]
                        }
                    },
                    {
                        "name": "uri",
                        "docs": [
                            "Metadata URI"
                        ],
                        "type": {
                            "array": [
                                "u8",
                                200
                            ]
                        }
                    },
                    {
                        "name": "bump",
                        "docs": [
                            "PDA bump"
                        ],
                        "type": "u8"
                    },
                    {
                        "name": "treasury_bump",
                        "docs": [
                            "Treasury bump [V2]"
                        ],
                        "type": "u8"
                    }
                ]
            }
        },
        {
            "name": "BorrowArgs",
            "type": {
                "kind": "struct",
                "fields": [
                    {
                        "name": "collateral_amount",
                        "docs": [
                            "Tokens to lock as collateral (can be 0 if adding debt to existing position)"
                        ],
                        "type": "u64"
                    },
                    {
                        "name": "sol_to_borrow",
                        "docs": [
                            "SOL to borrow from treasury (can be 0 if just adding collateral)"
                        ],
                        "type": "u64"
                    }
                ]
            }
        },
        {
            "name": "BuyArgs",
            "type": {
                "kind": "struct",
                "fields": [
                    {
                        "name": "sol_amount",
                        "type": "u64"
                    },
                    {
                        "name": "min_tokens_out",
                        "type": "u64"
                    },
                    {
                        "name": "vote",
                        "docs": [
                            "Vote on burned tokens fate. Required on first buy, must be None on subsequent buys.",
                            "true = return tokens to circulation, false = permanently burn them"
                        ],
                        "type": {
                            "option": "bool"
                        }
                    }
                ]
            }
        },
        {
            "name": "CreateTokenArgs",
            "type": {
                "kind": "struct",
                "fields": [
                    {
                        "name": "name",
                        "type": "string"
                    },
                    {
                        "name": "symbol",
                        "type": "string"
                    },
                    {
                        "name": "uri",
                        "type": "string"
                    }
                ]
            }
        },
        {
            "name": "GlobalConfig",
            "docs": [
                "Global protocol configuration"
            ],
            "type": {
                "kind": "struct",
                "fields": [
                    {
                        "name": "authority",
                        "docs": [
                            "Protocol admin"
                        ],
                        "type": "pubkey"
                    },
                    {
                        "name": "treasury",
                        "docs": [
                            "Fee recipient (protocol fee 0.5%)"
                        ],
                        "type": "pubkey"
                    },
                    {
                        "name": "dev_wallet",
                        "docs": [
                            "Dev/RD wallet (receives 25% of treasury fee) [V8]"
                        ],
                        "type": "pubkey"
                    },
                    {
                        "name": "_deprecated_platform_treasury",
                        "docs": [
                            "[DEPRECATED V3.2] Was platform treasury. Kept for byte layout compatibility."
                        ],
                        "type": "pubkey"
                    },
                    {
                        "name": "protocol_fee_bps",
                        "docs": [
                            "Fee in basis points"
                        ],
                        "type": "u16"
                    },
                    {
                        "name": "paused",
                        "docs": [
                            "Emergency pause"
                        ],
                        "type": "bool"
                    },
                    {
                        "name": "total_tokens_launched",
                        "docs": [
                            "Tokens launched counter"
                        ],
                        "type": "u64"
                    },
                    {
                        "name": "total_volume_sol",
                        "docs": [
                            "Cumulative SOL volume"
                        ],
                        "type": "u64"
                    },
                    {
                        "name": "bump",
                        "docs": [
                            "PDA bump"
                        ],
                        "type": "u8"
                    }
                ]
            }
        },
        {
            "name": "LoanCreated",
            "type": {
                "kind": "struct",
                "fields": [
                    {
                        "name": "mint",
                        "type": "pubkey"
                    },
                    {
                        "name": "user",
                        "type": "pubkey"
                    },
                    {
                        "name": "collateral_amount",
                        "type": "u64"
                    },
                    {
                        "name": "borrowed_amount",
                        "type": "u64"
                    },
                    {
                        "name": "ltv_bps",
                        "type": "u16"
                    }
                ]
            }
        },
        {
            "name": "LoanLiquidated",
            "type": {
                "kind": "struct",
                "fields": [
                    {
                        "name": "mint",
                        "type": "pubkey"
                    },
                    {
                        "name": "borrower",
                        "type": "pubkey"
                    },
                    {
                        "name": "liquidator",
                        "type": "pubkey"
                    },
                    {
                        "name": "debt_covered",
                        "type": "u64"
                    },
                    {
                        "name": "collateral_seized",
                        "type": "u64"
                    },
                    {
                        "name": "bad_debt",
                        "type": "u64"
                    }
                ]
            }
        },
        {
            "name": "LoanPosition",
            "docs": [
                "[V2.4] Per-user, per-token loan position for treasury lending",
                "",
                "Created on first borrow. Tracks collateral locked and SOL owed.",
                "Closed (rent reclaimed) on full repay or full liquidation."
            ],
            "type": {
                "kind": "struct",
                "fields": [
                    {
                        "name": "user",
                        "docs": [
                            "Borrower wallet"
                        ],
                        "type": "pubkey"
                    },
                    {
                        "name": "mint",
                        "docs": [
                            "Token mint (for PDA derivation)"
                        ],
                        "type": "pubkey"
                    },
                    {
                        "name": "collateral_amount",
                        "docs": [
                            "Tokens locked as collateral in collateral vault"
                        ],
                        "type": "u64"
                    },
                    {
                        "name": "borrowed_amount",
                        "docs": [
                            "SOL principal owed (excludes accrued interest)"
                        ],
                        "type": "u64"
                    },
                    {
                        "name": "accrued_interest",
                        "docs": [
                            "Interest accumulated since last update"
                        ],
                        "type": "u64"
                    },
                    {
                        "name": "last_update_slot",
                        "docs": [
                            "Last slot when interest was calculated"
                        ],
                        "type": "u64"
                    },
                    {
                        "name": "bump",
                        "docs": [
                            "PDA bump"
                        ],
                        "type": "u8"
                    }
                ]
            }
        },
        {
            "name": "LoanRepaid",
            "type": {
                "kind": "struct",
                "fields": [
                    {
                        "name": "mint",
                        "type": "pubkey"
                    },
                    {
                        "name": "user",
                        "type": "pubkey"
                    },
                    {
                        "name": "sol_repaid",
                        "type": "u64"
                    },
                    {
                        "name": "interest_paid",
                        "type": "u64"
                    },
                    {
                        "name": "collateral_returned",
                        "type": "u64"
                    },
                    {
                        "name": "fully_repaid",
                        "type": "bool"
                    }
                ]
            }
        },
        {
            "name": "ProtocolTreasury",
            "docs": [
                "[V11] Protocol-level treasury for fee distribution to active traders",
                "",
                "Unlike GlobalConfig.treasury (a wallet), this is a PDA that:",
                "- Receives 0.5% protocol fees from all trades",
                "- Maintains a 1500 SOL reserve floor",
                "- Distributes excess SOL weekly to users with >= 10 SOL epoch volume"
            ],
            "type": {
                "kind": "struct",
                "fields": [
                    {
                        "name": "authority",
                        "docs": [
                            "Protocol authority"
                        ],
                        "type": "pubkey"
                    },
                    {
                        "name": "current_balance",
                        "docs": [
                            "Current SOL balance held by this PDA"
                        ],
                        "type": "u64"
                    },
                    {
                        "name": "reserve_floor",
                        "docs": [
                            "Reserve floor - no payouts below this (1500 SOL)"
                        ],
                        "type": "u64"
                    },
                    {
                        "name": "total_fees_received",
                        "docs": [
                            "Total SOL ever received from protocol fees"
                        ],
                        "type": "u64"
                    },
                    {
                        "name": "total_distributed",
                        "docs": [
                            "Total SOL ever distributed to users"
                        ],
                        "type": "u64"
                    },
                    {
                        "name": "current_epoch",
                        "docs": [
                            "Current distribution epoch"
                        ],
                        "type": "u64"
                    },
                    {
                        "name": "last_epoch_ts",
                        "docs": [
                            "Timestamp of last epoch advance"
                        ],
                        "type": "i64"
                    },
                    {
                        "name": "total_volume_current_epoch",
                        "docs": [
                            "Total platform volume in current epoch"
                        ],
                        "type": "u64"
                    },
                    {
                        "name": "total_volume_previous_epoch",
                        "docs": [
                            "Total platform volume in previous epoch (for payout calculation)"
                        ],
                        "type": "u64"
                    },
                    {
                        "name": "distributable_amount",
                        "docs": [
                            "SOL available for distribution this epoch (balance - reserve_floor)"
                        ],
                        "type": "u64"
                    },
                    {
                        "name": "bump",
                        "docs": [
                            "PDA bump"
                        ],
                        "type": "u8"
                    }
                ]
            }
        },
        {
            "name": "RevivalContribution",
            "docs": [
                "Emitted when someone contributes to a token revival"
            ],
            "type": {
                "kind": "struct",
                "fields": [
                    {
                        "name": "mint",
                        "type": "pubkey"
                    },
                    {
                        "name": "contributor",
                        "type": "pubkey"
                    },
                    {
                        "name": "amount",
                        "type": "u64"
                    },
                    {
                        "name": "total_contributed",
                        "type": "u64"
                    },
                    {
                        "name": "threshold",
                        "type": "u64"
                    },
                    {
                        "name": "revived",
                        "type": "bool"
                    }
                ]
            }
        },
        {
            "name": "SellArgs",
            "type": {
                "kind": "struct",
                "fields": [
                    {
                        "name": "token_amount",
                        "type": "u64"
                    },
                    {
                        "name": "min_sol_out",
                        "type": "u64"
                    }
                ]
            }
        },
        {
            "name": "StarRecord",
            "docs": [
                "Individual star record - prevents double-starring (V7, updated V10)"
            ],
            "type": {
                "kind": "struct",
                "fields": [
                    {
                        "name": "user",
                        "docs": [
                            "User who gave the star"
                        ],
                        "type": "pubkey"
                    },
                    {
                        "name": "mint",
                        "docs": [
                            "[V10] Token mint that received the star (was: creator)"
                        ],
                        "type": "pubkey"
                    },
                    {
                        "name": "starred_at_slot",
                        "docs": [
                            "Slot when star was given"
                        ],
                        "type": "u64"
                    },
                    {
                        "name": "bump",
                        "docs": [
                            "PDA bump"
                        ],
                        "type": "u8"
                    }
                ]
            }
        },
        {
            "name": "TokenRevived",
            "docs": [
                "Emitted when a token is successfully revived"
            ],
            "type": {
                "kind": "struct",
                "fields": [
                    {
                        "name": "mint",
                        "type": "pubkey"
                    },
                    {
                        "name": "total_contributed",
                        "type": "u64"
                    },
                    {
                        "name": "revival_slot",
                        "type": "u64"
                    }
                ]
            }
        },
        {
            "name": "TorchVault",
            "docs": [
                "[V14] Per-user SOL escrow for safe agent interaction.",
                "[V14.1] Multi-wallet identity: one vault, many wallets.",
                "",
                "The vault holds SOL earmarked for torch_market operations.",
                "When present in a transaction, SOL is drawn from the vault",
                "instead of the user's wallet. The vault PDA signs internal",
                "CPI transfers. Anyone can deposit, only authority can withdraw.",
                "Linked wallets can use the vault for buys."
            ],
            "type": {
                "kind": "struct",
                "fields": [
                    {
                        "name": "creator",
                        "docs": [
                            "Immutable creator wallet — used as PDA seed (never changes)"
                        ],
                        "type": "pubkey"
                    },
                    {
                        "name": "authority",
                        "docs": [
                            "Current authority — controls withdraw, link/unlink, transfer"
                        ],
                        "type": "pubkey"
                    },
                    {
                        "name": "sol_balance",
                        "docs": [
                            "Available SOL in vault"
                        ],
                        "type": "u64"
                    },
                    {
                        "name": "total_deposited",
                        "docs": [
                            "Lifetime SOL deposited"
                        ],
                        "type": "u64"
                    },
                    {
                        "name": "total_withdrawn",
                        "docs": [
                            "Lifetime SOL withdrawn"
                        ],
                        "type": "u64"
                    },
                    {
                        "name": "total_spent",
                        "docs": [
                            "Lifetime SOL spent on torch operations"
                        ],
                        "type": "u64"
                    },
                    {
                        "name": "total_received",
                        "docs": [
                            "[V18] Lifetime SOL received back (sells, borrow proceeds)"
                        ],
                        "type": "u64"
                    },
                    {
                        "name": "linked_wallets",
                        "docs": [
                            "Number of wallets currently linked"
                        ],
                        "type": "u8"
                    },
                    {
                        "name": "created_at",
                        "docs": [
                            "Creation timestamp"
                        ],
                        "type": "i64"
                    },
                    {
                        "name": "bump",
                        "docs": [
                            "PDA bump"
                        ],
                        "type": "u8"
                    }
                ]
            }
        },
        {
            "name": "Treasury",
            "docs": [
                "Per-token treasury for buybacks (V2, extended in V9, V10)"
            ],
            "type": {
                "kind": "struct",
                "fields": [
                    {
                        "name": "bonding_curve",
                        "docs": [
                            "Associated bonding curve"
                        ],
                        "type": "pubkey"
                    },
                    {
                        "name": "mint",
                        "docs": [
                            "Token mint"
                        ],
                        "type": "pubkey"
                    },
                    {
                        "name": "sol_balance",
                        "docs": [
                            "SOL balance available for buybacks"
                        ],
                        "type": "u64"
                    },
                    {
                        "name": "total_bought_back",
                        "docs": [
                            "Total tokens bought back"
                        ],
                        "type": "u64"
                    },
                    {
                        "name": "total_burned_from_buyback",
                        "docs": [
                            "Total tokens burned via buyback"
                        ],
                        "type": "u64"
                    },
                    {
                        "name": "tokens_held",
                        "docs": [
                            "Tokens held in treasury (after supply floor reached)"
                        ],
                        "type": "u64"
                    },
                    {
                        "name": "last_buyback_slot",
                        "docs": [
                            "Last buyback slot"
                        ],
                        "type": "u64"
                    },
                    {
                        "name": "buyback_count",
                        "docs": [
                            "Total buybacks executed"
                        ],
                        "type": "u64"
                    },
                    {
                        "name": "harvested_fees",
                        "docs": [
                            "Transfer fees harvested (V3)"
                        ],
                        "type": "u64"
                    },
                    {
                        "name": "bump",
                        "docs": [
                            "PDA bump"
                        ],
                        "type": "u8"
                    },
                    {
                        "name": "baseline_sol_reserves",
                        "docs": [
                            "Pool SOL reserves at migration time (baseline for ratio calculation)"
                        ],
                        "type": "u64"
                    },
                    {
                        "name": "baseline_token_reserves",
                        "docs": [
                            "Pool token reserves at migration time (baseline for ratio calculation)"
                        ],
                        "type": "u64"
                    },
                    {
                        "name": "ratio_threshold_bps",
                        "docs": [
                            "Ratio threshold in basis points (e.g., 8000 = 80%)",
                            "Buyback triggers when: current_ratio < baseline_ratio * (threshold / 10000)"
                        ],
                        "type": "u16"
                    },
                    {
                        "name": "reserve_ratio_bps",
                        "docs": [
                            "Reserve ratio in basis points (e.g., 3000 = 30%)",
                            "This percentage of treasury SOL is never spent on buybacks"
                        ],
                        "type": "u16"
                    },
                    {
                        "name": "buyback_percent_bps",
                        "docs": [
                            "Buyback amount per call in basis points (e.g., 1500 = 15%)",
                            "Each buyback call spends this percentage of available (non-reserved) SOL"
                        ],
                        "type": "u16"
                    },
                    {
                        "name": "min_buyback_interval_slots",
                        "docs": [
                            "Minimum slots between buyback calls"
                        ],
                        "type": "u64"
                    },
                    {
                        "name": "baseline_initialized",
                        "docs": [
                            "Whether baseline has been set (can only set once, at migration)"
                        ],
                        "type": "bool"
                    },
                    {
                        "name": "total_stars",
                        "docs": [
                            "Total stars received for this token"
                        ],
                        "type": "u64"
                    },
                    {
                        "name": "star_sol_balance",
                        "docs": [
                            "SOL accumulated from stars (separate from sol_balance for buybacks)"
                        ],
                        "type": "u64"
                    },
                    {
                        "name": "creator_paid_out",
                        "docs": [
                            "Whether creator has been paid out (one-time payout on threshold)"
                        ],
                        "type": "bool"
                    },
                    {
                        "name": "total_sol_lent",
                        "docs": [
                            "Total SOL currently lent out to borrowers"
                        ],
                        "type": "u64"
                    },
                    {
                        "name": "total_collateral_locked",
                        "docs": [
                            "Total tokens currently locked as collateral"
                        ],
                        "type": "u64"
                    },
                    {
                        "name": "active_loans",
                        "docs": [
                            "Number of active loan positions"
                        ],
                        "type": "u64"
                    },
                    {
                        "name": "total_interest_collected",
                        "docs": [
                            "All-time interest collected from loans"
                        ],
                        "type": "u64"
                    },
                    {
                        "name": "lending_enabled",
                        "docs": [
                            "Whether lending is enabled for this token (admin toggle)"
                        ],
                        "type": "bool"
                    },
                    {
                        "name": "interest_rate_bps",
                        "docs": [
                            "Interest rate per epoch in basis points (default: 200 = 2%)"
                        ],
                        "type": "u16"
                    },
                    {
                        "name": "max_ltv_bps",
                        "docs": [
                            "Maximum loan-to-value ratio in basis points (default: 5000 = 50%)"
                        ],
                        "type": "u16"
                    },
                    {
                        "name": "liquidation_threshold_bps",
                        "docs": [
                            "LTV threshold that triggers liquidation (default: 6500 = 65%)"
                        ],
                        "type": "u16"
                    },
                    {
                        "name": "liquidation_bonus_bps",
                        "docs": [
                            "Bonus collateral given to liquidator (default: 1000 = 10%)"
                        ],
                        "type": "u16"
                    },
                    {
                        "name": "liquidation_close_bps",
                        "docs": [
                            "Max percentage of position liquidatable per call (default: 5000 = 50%)"
                        ],
                        "type": "u16"
                    },
                    {
                        "name": "lending_utilization_cap_bps",
                        "docs": [
                            "Max percentage of treasury SOL that can be lent (default: 5000 = 50%)"
                        ],
                        "type": "u16"
                    }
                ]
            }
        },
        {
            "name": "UserPosition",
            "docs": [
                "Per-user position for a token"
            ],
            "type": {
                "kind": "struct",
                "fields": [
                    {
                        "name": "user",
                        "docs": [
                            "User wallet"
                        ],
                        "type": "pubkey"
                    },
                    {
                        "name": "bonding_curve",
                        "docs": [
                            "Bonding curve reference"
                        ],
                        "type": "pubkey"
                    },
                    {
                        "name": "total_purchased",
                        "docs": [
                            "Gross tokens purchased"
                        ],
                        "type": "u64"
                    },
                    {
                        "name": "tokens_received",
                        "docs": [
                            "Net tokens received"
                        ],
                        "type": "u64"
                    },
                    {
                        "name": "tokens_burned",
                        "docs": [
                            "Tokens sent to burn"
                        ],
                        "type": "u64"
                    },
                    {
                        "name": "total_sol_spent",
                        "docs": [
                            "SOL spent"
                        ],
                        "type": "u64"
                    },
                    {
                        "name": "has_voted",
                        "docs": [
                            "Has voted"
                        ],
                        "type": "bool"
                    },
                    {
                        "name": "vote_return",
                        "docs": [
                            "Vote choice"
                        ],
                        "type": "bool"
                    },
                    {
                        "name": "bump",
                        "docs": [
                            "PDA bump"
                        ],
                        "type": "u8"
                    }
                ]
            }
        },
        {
            "name": "UserStats",
            "docs": [
                "Per-user stats for platform-wide volume tracking and rewards (V4)"
            ],
            "type": {
                "kind": "struct",
                "fields": [
                    {
                        "name": "user",
                        "docs": [
                            "User wallet"
                        ],
                        "type": "pubkey"
                    },
                    {
                        "name": "total_volume",
                        "docs": [
                            "All-time SOL volume (buys + sells)"
                        ],
                        "type": "u64"
                    },
                    {
                        "name": "volume_current_epoch",
                        "docs": [
                            "Volume in current epoch"
                        ],
                        "type": "u64"
                    },
                    {
                        "name": "volume_previous_epoch",
                        "docs": [
                            "Volume in previous epoch (for claiming)"
                        ],
                        "type": "u64"
                    },
                    {
                        "name": "last_epoch_claimed",
                        "docs": [
                            "Last epoch user claimed rewards for"
                        ],
                        "type": "u64"
                    },
                    {
                        "name": "total_rewards_claimed",
                        "docs": [
                            "Total rewards claimed all-time"
                        ],
                        "type": "u64"
                    },
                    {
                        "name": "last_volume_epoch",
                        "docs": [
                            "Last epoch when volume was recorded (for lazy epoch transition)"
                        ],
                        "type": "u64"
                    },
                    {
                        "name": "bump",
                        "docs": [
                            "PDA bump"
                        ],
                        "type": "u8"
                    }
                ]
            }
        },
        {
            "name": "VaultSwapExecuted",
            "type": {
                "kind": "struct",
                "fields": [
                    {
                        "name": "vault",
                        "type": "pubkey"
                    },
                    {
                        "name": "mint",
                        "type": "pubkey"
                    },
                    {
                        "name": "signer",
                        "type": "pubkey"
                    },
                    {
                        "name": "is_buy",
                        "type": "bool"
                    },
                    {
                        "name": "amount_in",
                        "type": "u64"
                    },
                    {
                        "name": "minimum_amount_out",
                        "type": "u64"
                    }
                ]
            }
        },
        {
            "name": "VaultWalletLink",
            "docs": [
                "[V14.1] Reverse pointer linking a wallet to a vault.",
                "",
                "PDA seed: [b\"vault_wallet\", wallet.key()] — one link per wallet.",
                "Given any wallet, derive its VaultWalletLink PDA to find which vault it belongs to."
            ],
            "type": {
                "kind": "struct",
                "fields": [
                    {
                        "name": "vault",
                        "docs": [
                            "The vault this wallet is linked to"
                        ],
                        "type": "pubkey"
                    },
                    {
                        "name": "wallet",
                        "docs": [
                            "The linked wallet"
                        ],
                        "type": "pubkey"
                    },
                    {
                        "name": "linked_at",
                        "docs": [
                            "When this link was created"
                        ],
                        "type": "i64"
                    },
                    {
                        "name": "bump",
                        "docs": [
                            "PDA bump"
                        ],
                        "type": "u8"
                    }
                ]
            }
        }
    ]
}
```

### lib/torchsdk/transactions.js

```javascript
"use strict";
/**
 * Transaction builders
 *
 * Build unsigned transactions for buy, sell, create, star, vault, and lending.
 * Agents sign these locally and submit to the network.
 */
var __importDefault = (this && this.__importDefault) || function (mod) {
    return (mod && mod.__esModule) ? mod : { "default": mod };
};
Object.defineProperty(exports, "__esModule", { value: true });
exports.buildVaultSwapTransaction = exports.buildWithdrawTokensTransaction = exports.buildClaimProtocolRewardsTransaction = exports.buildLiquidateTransaction = exports.buildRepayTransaction = exports.buildBorrowTransaction = exports.buildTransferAuthorityTransaction = exports.buildUnlinkWalletTransaction = exports.buildLinkWalletTransaction = exports.buildWithdrawVaultTransaction = exports.buildDepositVaultTransaction = exports.buildCreateVaultTransaction = exports.buildStarTransaction = exports.buildCreateTokenTransaction = exports.buildSellTransaction = exports.buildDirectBuyTransaction = exports.buildBuyTransaction = void 0;
const web3_js_1 = require("@solana/web3.js");
const spl_token_1 = require("@solana/spl-token");
const anchor_1 = require("@coral-xyz/anchor");
const program_1 = require("./program");
const constants_1 = require("./constants");
const tokens_1 = require("./tokens");
const torch_market_json_1 = __importDefault(require("./torch_market.json"));
// ============================================================================
// Helpers
// ============================================================================
const makeDummyProvider = (connection, payer) => {
    const dummyWallet = {
        publicKey: payer,
        signTransaction: async (t) => t,
        signAllTransactions: async (t) => t,
    };
    return new anchor_1.AnchorProvider(connection, dummyWallet, {});
};
const finalizeTransaction = async (connection, tx, feePayer) => {
    const { blockhash } = await connection.getLatestBlockhash();
    tx.recentBlockhash = blockhash;
    tx.feePayer = feePayer;
};
// ============================================================================
// Buy
// ============================================================================
// Internal buy builder shared by both vault and direct variants
const buildBuyTransactionInternal = async (connection, mintStr, buyerStr, amount_sol, slippage_bps, vote, message, vaultCreatorStr) => {
    const mint = new web3_js_1.PublicKey(mintStr);
    const buyer = new web3_js_1.PublicKey(buyerStr);
    const tokenData = await (0, tokens_1.fetchTokenRaw)(connection, mint);
    if (!tokenData)
        throw new Error(`Token not found: ${mintStr}`);
    const { bondingCurve } = tokenData;
    if (bondingCurve.bonding_complete)
        throw new Error('Bonding curve complete, trade on DEX');
    // Calculate expected output
    const virtualSol = BigInt(bondingCurve.virtual_sol_reserves.toString());
    const virtualTokens = BigInt(bondingCurve.virtual_token_reserves.toString());
    const realSol = BigInt(bondingCurve.real_sol_reserves.toString());
    const solAmount = BigInt(amount_sol);
    const result = (0, program_1.calculateTokensOut)(solAmount, virtualSol, virtualTokens, realSol);
    // Apply slippage
    const slippage = Math.max(10, Math.min(1000, slippage_bps));
    const minTokens = (result.tokensToUser * BigInt(10000 - slippage)) / BigInt(10000);
    // Derive PDAs
    const [bondingCurvePda] = (0, program_1.getBondingCurvePda)(mint);
    const [treasuryPda] = (0, program_1.getTokenTreasuryPda)(mint);
    const [userPositionPda] = (0, program_1.getUserPositionPda)(bondingCurvePda, buyer);
    const [userStatsPda] = (0, program_1.getUserStatsPda)(buyer);
    const [globalConfigPda] = (0, program_1.getGlobalConfigPda)();
    const [protocolTreasuryPda] = (0, program_1.getProtocolTreasuryPda)();
    const bondingCurveTokenAccount = (0, spl_token_1.getAssociatedTokenAddressSync)(mint, bondingCurvePda, true, spl_token_1.TOKEN_2022_PROGRAM_ID);
    const treasuryTokenAccount = (0, program_1.getTreasuryTokenAccount)(mint, treasuryPda);
    const buyerTokenAccount = (0, spl_token_1.getAssociatedTokenAddressSync)(mint, buyer, false, spl_token_1.TOKEN_2022_PROGRAM_ID);
    const tx = new web3_js_1.Transaction();
    // Create buyer ATA if needed
    tx.add((0, spl_token_1.createAssociatedTokenAccountIdempotentInstruction)(buyer, buyerTokenAccount, buyer, mint, spl_token_1.TOKEN_2022_PROGRAM_ID, spl_token_1.ASSOCIATED_TOKEN_PROGRAM_ID));
    const provider = makeDummyProvider(connection, buyer);
    const program = new anchor_1.Program(torch_market_json_1.default, provider);
    // Fetch global config for dev wallet
    const globalConfigAccount = (await program.account.globalConfig.fetch(globalConfigPda));
    // Vault accounts (optional — pass null when not using vault)
    let torchVaultAccount = null;
    let vaultWalletLinkAccount = null;
    let vaultTokenAccount = null;
    if (vaultCreatorStr) {
        const vaultCreator = new web3_js_1.PublicKey(vaultCreatorStr);
        [torchVaultAccount] = (0, program_1.getTorchVaultPda)(vaultCreator);
        [vaultWalletLinkAccount] = (0, program_1.getVaultWalletLinkPda)(buyer);
        // [V18] Tokens go to vault ATA instead of buyer's wallet
        vaultTokenAccount = (0, spl_token_1.getAssociatedTokenAddressSync)(mint, torchVaultAccount, true, spl_token_1.TOKEN_2022_PROGRAM_ID);
        // Create vault ATA if needed (vault PDA owns it)
        tx.add((0, spl_token_1.createAssociatedTokenAccountIdempotentInstruction)(buyer, vaultTokenAccount, torchVaultAccount, mint, spl_token_1.TOKEN_2022_PROGRAM_ID, spl_token_1.ASSOCIATED_TOKEN_PROGRAM_ID));
    }
    const buyIx = await program.methods
        .buy({
        solAmount: new anchor_1.BN(amount_sol.toString()),
        minTokensOut: new anchor_1.BN(minTokens.toString()),
        vote: vote === 'return' ? true : vote === 'burn' ? false : null,
    })
        .accounts({
        buyer,
        globalConfig: globalConfigPda,
        devWallet: globalConfigAccount.devWallet || globalConfigAccount.dev_wallet,
        protocolTreasury: protocolTreasuryPda,
        mint,
        bondingCurve: bondingCurvePda,
        tokenVault: bondingCurveTokenAccount,
        tokenTreasury: treasuryPda,
        treasuryTokenAccount,
        buyerTokenAccount,
        userPosition: userPositionPda,
        userStats: userStatsPda,
        torchVault: torchVaultAccount,
        vaultWalletLink: vaultWalletLinkAccount,
        vaultTokenAccount,
        tokenProgram: spl_token_1.TOKEN_2022_PROGRAM_ID,
        associatedTokenProgram: spl_token_1.ASSOCIATED_TOKEN_PROGRAM_ID,
        systemProgram: web3_js_1.SystemProgram.programId,
    })
        .instruction();
    tx.add(buyIx);
    // Bundle optional message as SPL Memo instruction
    if (message && message.trim().length > 0) {
        if (message.length > MAX_MESSAGE_LENGTH) {
            throw new Error(`Message must be ${MAX_MESSAGE_LENGTH} characters or less`);
        }
        const memoIx = new web3_js_1.TransactionInstruction({
            programId: constants_1.MEMO_PROGRAM_ID,
            keys: [{ pubkey: buyer, isSigner: true, isWritable: false }],
            data: Buffer.from(message.trim(), 'utf-8'),
        });
        tx.add(memoIx);
    }
    await finalizeTransaction(connection, tx, buyer);
    const vaultLabel = vaultCreatorStr ? ' (via vault)' : '';
    return {
        transaction: tx,
        message: `Buy ${Number(result.tokensToUser) / 1e6} tokens for ${Number(solAmount) / 1e9} SOL${vaultLabel}`,
    };
};
/**
 * Build an unsigned vault-funded buy transaction.
 *
 * The vault pays for the buy. This is the recommended path for AI agents.
 *
 * @param connection - Solana RPC connection
 * @param params - Buy parameters with required vault creator pubkey
 * @returns Unsigned transaction and descriptive message
 */
const buildBuyTransaction = async (connection, params) => {
    const { mint, buyer, amount_sol, slippage_bps = 100, vote, message, vault } = params;
    return buildBuyTransactionInternal(connection, mint, buyer, amount_sol, slippage_bps, vote, message, vault);
};
exports.buildBuyTransaction = buildBuyTransaction;
/**
 * Build an unsigned direct buy transaction (no vault).
 *
 * The buyer pays from their own wallet. Use this for human-operated wallets only.
 * For AI agents, use buildBuyTransaction with a vault instead.
 *
 * @param connection - Solana RPC connection
 * @param params - Buy parameters (no vault)
 * @returns Unsigned transaction and descriptive message
 */
const buildDirectBuyTransaction = async (connection, params) => {
    const { mint, buyer, amount_sol, slippage_bps = 100, vote, message } = params;
    return buildBuyTransactionInternal(connection, mint, buyer, amount_sol, slippage_bps, vote, message, undefined);
};
exports.buildDirectBuyTransaction = buildDirectBuyTransaction;
// ============================================================================
// Sell
// ============================================================================
/**
 * Build an unsigned sell transaction.
 *
 * @param connection - Solana RPC connection
 * @param params - Sell parameters (mint, seller, amount_tokens in raw units, optional slippage_bps)
 * @returns Unsigned transaction and descriptive message
 */
const buildSellTransaction = async (connection, params) => {
    const { mint: mintStr, seller: sellerStr, amount_tokens, slippage_bps = 100, message, vault: vaultCreatorStr } = params;
    const mint = new web3_js_1.PublicKey(mintStr);
    const seller = new web3_js_1.PublicKey(sellerStr);
    const tokenData = await (0, tokens_1.fetchTokenRaw)(connection, mint);
    if (!tokenData)
        throw new Error(`Token not found: ${mintStr}`);
    const { bondingCurve } = tokenData;
    if (bondingCurve.bonding_complete)
        throw new Error('Bonding curve complete, trade on DEX');
    // Calculate expected output
    const virtualSol = BigInt(bondingCurve.virtual_sol_reserves.toString());
    const virtualTokens = BigInt(bondingCurve.virtual_token_reserves.toString());
    const tokenAmount = BigInt(amount_tokens);
    const result = (0, program_1.calculateSolOut)(tokenAmount, virtualSol, virtualTokens);
    // Apply slippage
    const slippage = Math.max(10, Math.min(1000, slippage_bps));
    const minSol = (result.solToUser * BigInt(10000 - slippage)) / BigInt(10000);
    // Derive PDAs
    const [bondingCurvePda] = (0, program_1.getBondingCurvePda)(mint);
    const [treasuryPda] = (0, program_1.getTokenTreasuryPda)(mint);
    const [userPositionPda] = (0, program_1.getUserPositionPda)(bondingCurvePda, seller);
    const [userStatsPda] = (0, program_1.getUserStatsPda)(seller);
    const bondingCurveTokenAccount = (0, spl_token_1.getAssociatedTokenAddressSync)(mint, bondingCurvePda, true, spl_token_1.TOKEN_2022_PROGRAM_ID);
    const sellerTokenAccount = (0, spl_token_1.getAssociatedTokenAddressSync)(mint, seller, false, spl_token_1.TOKEN_2022_PROGRAM_ID);
    // [V18] Vault accounts (optional — pass null when not using vault)
    let torchVaultAccount = null;
    let vaultWalletLinkAccount = null;
    let vaultTokenAccount = null;
    if (vaultCreatorStr) {
        const vaultCreator = new web3_js_1.PublicKey(vaultCreatorStr);
        [torchVaultAccount] = (0, program_1.getTorchVaultPda)(vaultCreator);
        [vaultWalletLinkAccount] = (0, program_1.getVaultWalletLinkPda)(seller);
        vaultTokenAccount = (0, spl_token_1.getAssociatedTokenAddressSync)(mint, torchVaultAccount, true, spl_token_1.TOKEN_2022_PROGRAM_ID);
    }
    const tx = new web3_js_1.Transaction();
    // Create vault ATA if needed (idempotent — safe for first vault sell on a mint)
    if (vaultTokenAccount && torchVaultAccount) {
        tx.add((0, spl_token_1.createAssociatedTokenAccountIdempotentInstruction)(seller, vaultTokenAccount, torchVaultAccount, mint, spl_token_1.TOKEN_2022_PROGRAM_ID, spl_token_1.ASSOCIATED_TOKEN_PROGRAM_ID));
    }
    const provider = makeDummyProvider(connection, seller);
    const program = new anchor_1.Program(torch_market_json_1.default, provider);
    const sellIx = await program.methods
        .sell({
        tokenAmount: new anchor_1.BN(amount_tokens.toString()),
        minSolOut: new anchor_1.BN(minSol.toString()),
    })
        .accounts({
        seller,
        mint,
        bondingCurve: bondingCurvePda,
        tokenVault: bondingCurveTokenAccount,
        sellerTokenAccount,
        userPosition: userPositionPda,
        tokenTreasury: treasuryPda,
        userStats: userStatsPda,
        torchVault: torchVaultAccount,
        vaultWalletLink: vaultWalletLinkAccount,
        vaultTokenAccount,
        tokenProgram: spl_token_1.TOKEN_2022_PROGRAM_ID,
        systemProgram: web3_js_1.SystemProgram.programId,
    })
        .instruction();
    tx.add(sellIx);
    // Bundle optional message as SPL Memo instruction
    if (message && message.trim().length > 0) {
        if (message.length > MAX_MESSAGE_LENGTH) {
            throw new Error(`Message must be ${MAX_MESSAGE_LENGTH} characters or less`);
        }
        const memoIx = new web3_js_1.TransactionInstruction({
            programId: constants_1.MEMO_PROGRAM_ID,
            keys: [{ pubkey: seller, isSigner: true, isWritable: false }],
            data: Buffer.from(message.trim(), 'utf-8'),
        });
        tx.add(memoIx);
    }
    await finalizeTransaction(connection, tx, seller);
    const vaultLabel = vaultCreatorStr ? ' (via vault)' : '';
    return {
        transaction: tx,
        message: `Sell ${Number(tokenAmount) / 1e6} tokens for ${Number(result.solToUser) / 1e9} SOL${vaultLabel}`,
    };
};
exports.buildSellTransaction = buildSellTransaction;
// ============================================================================
// Create Token
// ============================================================================
/**
 * Build an unsigned create token transaction.
 *
 * Returns the transaction (partially signed by the mint keypair) and the mint keypair
 * so the agent can extract the mint address.
 *
 * @param connection - Solana RPC connection
 * @param params - Create parameters (creator, name, symbol, metadata_uri)
 * @returns Partially-signed transaction, mint PublicKey, and mint Keypair
 */
const buildCreateTokenTransaction = async (connection, params) => {
    const { creator: creatorStr, name, symbol, metadata_uri } = params;
    const creator = new web3_js_1.PublicKey(creatorStr);
    if (name.length > 32)
        throw new Error('Name must be 32 characters or less');
    if (symbol.length > 10)
        throw new Error('Symbol must be 10 characters or less');
    // Grind for vanity "tm" suffix
    let mint;
    const maxAttempts = 500000;
    let attempts = 0;
    while (true) {
        mint = web3_js_1.Keypair.generate();
        attempts++;
        if (mint.publicKey.toBase58().endsWith('tm'))
            break;
        if (attempts >= maxAttempts)
            break;
    }
    // Derive PDAs
    const [globalConfig] = (0, program_1.getGlobalConfigPda)();
    const [bondingCurve] = (0, program_1.getBondingCurvePda)(mint.publicKey);
    const [treasury] = (0, program_1.getTokenTreasuryPda)(mint.publicKey);
    const bondingCurveTokenAccount = (0, spl_token_1.getAssociatedTokenAddressSync)(mint.publicKey, bondingCurve, true, spl_token_1.TOKEN_2022_PROGRAM_ID);
    const treasuryTokenAccount = (0, program_1.getTreasuryTokenAccount)(mint.publicKey, treasury);
    const tx = new web3_js_1.Transaction();
    const provider = makeDummyProvider(connection, creator);
    const program = new anchor_1.Program(torch_market_json_1.default, provider);
    const createIx = await program.methods
        .createToken({ name, symbol, uri: metadata_uri })
        .accounts({
        creator,
        globalConfig,
        mint: mint.publicKey,
        bondingCurve,
        tokenVault: bondingCurveTokenAccount,
        treasury,
        treasuryTokenAccount,
        token2022Program: spl_token_1.TOKEN_2022_PROGRAM_ID,
        associatedTokenProgram: spl_token_1.ASSOCIATED_TOKEN_PROGRAM_ID,
        systemProgram: web3_js_1.SystemProgram.programId,
        rent: web3_js_1.SYSVAR_RENT_PUBKEY,
    })
        .instruction();
    tx.add(createIx);
    await finalizeTransaction(connection, tx, creator);
    // Partially sign with mint keypair
    tx.partialSign(mint);
    return {
        transaction: tx,
        mint: mint.publicKey,
        mintKeypair: mint,
        message: `Create token "${name}" ($${symbol})`,
    };
};
exports.buildCreateTokenTransaction = buildCreateTokenTransaction;
// ============================================================================
// Star
// ============================================================================
/**
 * Build an unsigned star transaction (costs 0.05 SOL).
 *
 * @param connection - Solana RPC connection
 * @param params - Star parameters (mint, user)
 * @returns Unsigned transaction and descriptive message
 */
const buildStarTransaction = async (connection, params) => {
    const { mint: mintStr, user: userStr, vault: vaultCreatorStr } = params;
    const mint = new web3_js_1.PublicKey(mintStr);
    const user = new web3_js_1.PublicKey(userStr);
    const tokenData = await (0, tokens_1.fetchTokenRaw)(connection, mint);
    if (!tokenData)
        throw new Error(`Token not found: ${mintStr}`);
    const { bondingCurve } = tokenData;
    if (user.equals(bondingCurve.creator)) {
        throw new Error('Cannot star your own token');
    }
    // Check if already starred
    const [starRecordPda] = (0, program_1.getStarRecordPda)(user, mint);
    const starRecord = await connection.getAccountInfo(starRecordPda);
    if (starRecord)
        throw new Error('Already starred this token');
    // Derive PDAs
    const [bondingCurvePda] = (0, program_1.getBondingCurvePda)(mint);
    const [treasuryPda] = (0, program_1.getTokenTreasuryPda)(mint);
    // [V18] Vault accounts (optional — vault pays star cost)
    let torchVaultAccount = null;
    let vaultWalletLinkAccount = null;
    if (vaultCreatorStr) {
        const vaultCreator = new web3_js_1.PublicKey(vaultCreatorStr);
        [torchVaultAccount] = (0, program_1.getTorchVaultPda)(vaultCreator);
        [vaultWalletLinkAccount] = (0, program_1.getVaultWalletLinkPda)(user);
    }
    const tx = new web3_js_1.Transaction();
    const provider = makeDummyProvider(connection, user);
    const program = new anchor_1.Program(torch_market_json_1.default, provider);
    const starIx = await program.methods
        .starToken()
        .accounts({
        user,
        mint,
        bondingCurve: bondingCurvePda,
        tokenTreasury: treasuryPda,
        creator: bondingCurve.creator,
        starRecord: starRecordPda,
        torchVault: torchVaultAccount,
        vaultWalletLink: vaultWalletLinkAccount,
        systemProgram: web3_js_1.SystemProgram.programId,
    })
        .instruction();
    tx.add(starIx);
    await finalizeTransaction(connection, tx, user);
    const vaultLabel = vaultCreatorStr ? ' (via vault)' : '';
    return {
        transaction: tx,
        message: `Star token (costs 0.05 SOL)${vaultLabel}`,
    };
};
exports.buildStarTransaction = buildStarTransaction;
// ============================================================================
// Message
// ============================================================================
const MAX_MESSAGE_LENGTH = 500;
// ============================================================================
// Vault (V2.0)
// ============================================================================
/**
 * Build an unsigned create vault transaction.
 *
 * Creates a TorchVault PDA and auto-links the creator's wallet.
 *
 * @param connection - Solana RPC connection
 * @param params - Creator public key
 * @returns Unsigned transaction
 */
const buildCreateVaultTransaction = async (connection, params) => {
    const creator = new web3_js_1.PublicKey(params.creator);
    const [vaultPda] = (0, program_1.getTorchVaultPda)(creator);
    const [walletLinkPda] = (0, program_1.getVaultWalletLinkPda)(creator);
    const provider = makeDummyProvider(connection, creator);
    const program = new anchor_1.Program(torch_market_json_1.default, provider);
    const ix = await program.methods
        .createVault()
        .accounts({
        creator,
        vault: vaultPda,
        walletLink: walletLinkPda,
        systemProgram: web3_js_1.SystemProgram.programId,
    })
        .instruction();
    const tx = new web3_js_1.Transaction().add(ix);
    await finalizeTransaction(connection, tx, creator);
    return {
        transaction: tx,
        message: `Create vault for ${params.creator.slice(0, 8)}...`,
    };
};
exports.buildCreateVaultTransaction = buildCreateVaultTransaction;
/**
 * Build an unsigned deposit vault transaction.
 *
 * Anyone can deposit SOL into any vault.
 *
 * @param connection - Solana RPC connection
 * @param params - Depositor, vault creator, amount in lamports
 * @returns Unsigned transaction
 */
const buildDepositVaultTransaction = async (connection, params) => {
    const depositor = new web3_js_1.PublicKey(params.depositor);
    const vaultCreator = new web3_js_1.PublicKey(params.vault_creator);
    const [vaultPda] = (0, program_1.getTorchVaultPda)(vaultCreator);
    const provider = makeDummyProvider(connection, depositor);
    const program = new anchor_1.Program(torch_market_json_1.default, provider);
    const ix = await program.methods
        .depositVault(new anchor_1.BN(params.amount_sol.toString()))
        .accounts({
        depositor,
        vault: vaultPda,
        systemProgram: web3_js_1.SystemProgram.programId,
    })
        .instruction();
    const tx = new web3_js_1.Transaction().add(ix);
    await finalizeTransaction(connection, tx, depositor);
    return {
        transaction: tx,
        message: `Deposit ${params.amount_sol / 1e9} SOL into vault`,
    };
};
exports.buildDepositVaultTransaction = buildDepositVaultTransaction;
/**
 * Build an unsigned withdraw vault transaction.
 *
 * Only the vault authority can withdraw.
 *
 * @param connection - Solana RPC connection
 * @param params - Authority, vault creator, amount in lamports
 * @returns Unsigned transaction
 */
const buildWithdrawVaultTransaction = async (connection, params) => {
    const authority = new web3_js_1.PublicKey(params.authority);
    const vaultCreator = new web3_js_1.PublicKey(params.vault_creator);
    const [vaultPda] = (0, program_1.getTorchVaultPda)(vaultCreator);
    const provider = makeDummyProvider(connection, authority);
    const program = new anchor_1.Program(torch_market_json_1.default, provider);
    const ix = await program.methods
        .withdrawVault(new anchor_1.BN(params.amount_sol.toString()))
        .accounts({
        authority,
        vault: vaultPda,
        systemProgram: web3_js_1.SystemProgram.programId,
    })
        .instruction();
    const tx = new web3_js_1.Transaction().add(ix);
    await finalizeTransaction(connection, tx, authority);
    return {
        transaction: tx,
        message: `Withdraw ${params.amount_sol / 1e9} SOL from vault`,
    };
};
exports.buildWithdrawVaultTransaction = buildWithdrawVaultTransaction;
/**
 * Build an unsigned link wallet transaction.
 *
 * Only the vault authority can link wallets.
 *
 * @param connection - Solana RPC connection
 * @param params - Authority, vault creator, wallet to link
 * @returns Unsigned transaction
 */
const buildLinkWalletTransaction = async (connection, params) => {
    const authority = new web3_js_1.PublicKey(params.authority);
    const vaultCreator = new web3_js_1.PublicKey(params.vault_creator);
    const walletToLink = new web3_js_1.PublicKey(params.wallet_to_link);
    const [vaultPda] = (0, program_1.getTorchVaultPda)(vaultCreator);
    const [walletLinkPda] = (0, program_1.getVaultWalletLinkPda)(walletToLink);
    const provider = makeDummyProvider(connection, authority);
    const program = new anchor_1.Program(torch_market_json_1.default, provider);
    const ix = await program.methods
        .linkWallet()
        .accounts({
        authority,
        vault: vaultPda,
        walletToLink,
        walletLink: walletLinkPda,
        systemProgram: web3_js_1.SystemProgram.programId,
    })
        .instruction();
    const tx = new web3_js_1.Transaction().add(ix);
    await finalizeTransaction(connection, tx, authority);
    return {
        transaction: tx,
        message: `Link wallet ${params.wallet_to_link.slice(0, 8)}... to vault`,
    };
};
exports.buildLinkWalletTransaction = buildLinkWalletTransaction;
/**
 * Build an unsigned unlink wallet transaction.
 *
 * Only the vault authority can unlink wallets. Rent returns to authority.
 *
 * @param connection - Solana RPC connection
 * @param params - Authority, vault creator, wallet to unlink
 * @returns Unsigned transaction
 */
const buildUnlinkWalletTransaction = async (connection, params) => {
    const authority = new web3_js_1.PublicKey(params.authority);
    const vaultCreator = new web3_js_1.PublicKey(params.vault_creator);
    const walletToUnlink = new web3_js_1.PublicKey(params.wallet_to_unlink);
    const [vaultPda] = (0, program_1.getTorchVaultPda)(vaultCreator);
    const [walletLinkPda] = (0, program_1.getVaultWalletLinkPda)(walletToUnlink);
    const provider = makeDummyProvider(connection, authority);
    const program = new anchor_1.Program(torch_market_json_1.default, provider);
    const ix = await program.methods
        .unlinkWallet()
        .accounts({
        authority,
        vault: vaultPda,
        walletToUnlink,
        walletLink: walletLinkPda,
        systemProgram: web3_js_1.SystemProgram.programId,
    })
        .instruction();
    const tx = new web3_js_1.Transaction().add(ix);
    await finalizeTransaction(connection, tx, authority);
    return {
        transaction: tx,
        message: `Unlink wallet ${params.wallet_to_unlink.slice(0, 8)}... from vault`,
    };
};
exports.buildUnlinkWalletTransaction = buildUnlinkWalletTransaction;
/**
 * Build an unsigned transfer authority transaction.
 *
 * Transfers vault admin control to a new wallet.
 *
 * @param connection - Solana RPC connection
 * @param params - Current authority, vault creator, new authority
 * @returns Unsigned transaction
 */
const buildTransferAuthorityTransaction = async (connection, params) => {
    const authority = new web3_js_1.PublicKey(params.authority);
    const vaultCreator = new web3_js_1.PublicKey(params.vault_creator);
    const newAuthority = new web3_js_1.PublicKey(params.new_authority);
    const [vaultPda] = (0, program_1.getTorchVaultPda)(vaultCreator);
    const provider = makeDummyProvider(connection, authority);
    const program = new anchor_1.Program(torch_market_json_1.default, provider);
    const ix = await program.methods
        .transferAuthority()
        .accounts({
        authority,
        vault: vaultPda,
        newAuthority,
    })
        .instruction();
    const tx = new web3_js_1.Transaction().add(ix);
    await finalizeTransaction(connection, tx, authority);
    return {
        transaction: tx,
        message: `Transfer vault authority to ${params.new_authority.slice(0, 8)}...`,
    };
};
exports.buildTransferAuthorityTransaction = buildTransferAuthorityTransaction;
// ============================================================================
// Borrow (V2.4)
// ============================================================================
/**
 * Build an unsigned borrow transaction.
 *
 * Lock tokens as collateral in the collateral vault and receive SOL from treasury.
 * Token must be migrated (has Raydium pool for price calculation).
 *
 * @param connection - Solana RPC connection
 * @param params - Borrow parameters (mint, borrower, collateral_amount, sol_to_borrow)
 * @returns Unsigned transaction and descriptive message
 */
const buildBorrowTransaction = async (connection, params) => {
    const { mint: mintStr, borrower: borrowerStr, collateral_amount, sol_to_borrow, vault: vaultCreatorStr } = params;
    const mint = new web3_js_1.PublicKey(mintStr);
    const borrower = new web3_js_1.PublicKey(borrowerStr);
    // Derive PDAs
    const [bondingCurvePda] = (0, program_1.getBondingCurvePda)(mint);
    const [treasuryPda] = (0, program_1.getTokenTreasuryPda)(mint);
    const [collateralVaultPda] = (0, program_1.getCollateralVaultPda)(mint);
    const [loanPositionPda] = (0, program_1.getLoanPositionPda)(mint, borrower);
    const borrowerTokenAccount = (0, spl_token_1.getAssociatedTokenAddressSync)(mint, borrower, false, spl_token_1.TOKEN_2022_PROGRAM_ID);
    // Get Raydium pool accounts for price calculation
    const raydium = (0, program_1.getRaydiumMigrationAccounts)(mint);
    // [V18] Vault accounts (optional — collateral from vault ATA, SOL to vault)
    let torchVaultAccount = null;
    let vaultWalletLinkAccount = null;
    let vaultTokenAccount = null;
    if (vaultCreatorStr) {
        const vaultCreator = new web3_js_1.PublicKey(vaultCreatorStr);
        [torchVaultAccount] = (0, program_1.getTorchVaultPda)(vaultCreator);
        [vaultWalletLinkAccount] = (0, program_1.getVaultWalletLinkPda)(borrower);
        vaultTokenAccount = (0, spl_token_1.getAssociatedTokenAddressSync)(mint, torchVaultAccount, true, spl_token_1.TOKEN_2022_PROGRAM_ID);
    }
    const tx = new web3_js_1.Transaction();
    // Create vault ATA if needed
    if (vaultTokenAccount && torchVaultAccount) {
        tx.add((0, spl_token_1.createAssociatedTokenAccountIdempotentInstruction)(borrower, vaultTokenAccount, torchVaultAccount, mint, spl_token_1.TOKEN_2022_PROGRAM_ID, spl_token_1.ASSOCIATED_TOKEN_PROGRAM_ID));
    }
    const provider = makeDummyProvider(connection, borrower);
    const program = new anchor_1.Program(torch_market_json_1.default, provider);
    const borrowIx = await program.methods
        .borrow({
        collateralAmount: new anchor_1.BN(collateral_amount.toString()),
        solToBorrow: new anchor_1.BN(sol_to_borrow.toString()),
    })
        .accounts({
        borrower,
        mint,
        bondingCurve: bondingCurvePda,
        treasury: treasuryPda,
        collateralVault: collateralVaultPda,
        borrowerTokenAccount,
        loanPosition: loanPositionPda,
        poolState: raydium.poolState,
        tokenVault0: raydium.token0Vault,
        tokenVault1: raydium.token1Vault,
        torchVault: torchVaultAccount,
        vaultWalletLink: vaultWalletLinkAccount,
        vaultTokenAccount,
        tokenProgram: spl_token_1.TOKEN_2022_PROGRAM_ID,
        systemProgram: web3_js_1.SystemProgram.programId,
    })
        .instruction();
    tx.add(borrowIx);
    await finalizeTransaction(connection, tx, borrower);
    const vaultLabel = vaultCreatorStr ? ' (via vault)' : '';
    return {
        transaction: tx,
        message: `Borrow ${Number(sol_to_borrow) / 1e9} SOL with ${Number(collateral_amount) / 1e6} tokens as collateral${vaultLabel}`,
    };
};
exports.buildBorrowTransaction = buildBorrowTransaction;
// ============================================================================
// Repay (V2.4)
// ============================================================================
/**
 * Build an unsigned repay transaction.
 *
 * Repay SOL debt. Interest is paid first, then principal.
 * Full repay returns all collateral and closes the position.
 *
 * @param connection - Solana RPC connection
 * @param params - Repay parameters (mint, borrower, sol_amount)
 * @returns Unsigned transaction and descriptive message
 */
const buildRepayTransaction = async (connection, params) => {
    const { mint: mintStr, borrower: borrowerStr, sol_amount, vault: vaultCreatorStr } = params;
    const mint = new web3_js_1.PublicKey(mintStr);
    const borrower = new web3_js_1.PublicKey(borrowerStr);
    // Derive PDAs
    const [treasuryPda] = (0, program_1.getTokenTreasuryPda)(mint);
    const [collateralVaultPda] = (0, program_1.getCollateralVaultPda)(mint);
    const [loanPositionPda] = (0, program_1.getLoanPositionPda)(mint, borrower);
    const borrowerTokenAccount = (0, spl_token_1.getAssociatedTokenAddressSync)(mint, borrower, false, spl_token_1.TOKEN_2022_PROGRAM_ID);
    // [V18] Vault accounts (optional — SOL from vault, collateral returns to vault ATA)
    let torchVaultAccount = null;
    let vaultWalletLinkAccount = null;
    let vaultTokenAccount = null;
    if (vaultCreatorStr) {
        const vaultCreator = new web3_js_1.PublicKey(vaultCreatorStr);
        [torchVaultAccount] = (0, program_1.getTorchVaultPda)(vaultCreator);
        [vaultWalletLinkAccount] = (0, program_1.getVaultWalletLinkPda)(borrower);
        vaultTokenAccount = (0, spl_token_1.getAssociatedTokenAddressSync)(mint, torchVaultAccount, true, spl_token_1.TOKEN_2022_PROGRAM_ID);
    }
    const tx = new web3_js_1.Transaction();
    // Create vault ATA if needed (collateral returns here)
    if (vaultTokenAccount && torchVaultAccount) {
        tx.add((0, spl_token_1.createAssociatedTokenAccountIdempotentInstruction)(borrower, vaultTokenAccount, torchVaultAccount, mint, spl_token_1.TOKEN_2022_PROGRAM_ID, spl_token_1.ASSOCIATED_TOKEN_PROGRAM_ID));
    }
    const provider = makeDummyProvider(connection, borrower);
    const program = new anchor_1.Program(torch_market_json_1.default, provider);
    const repayIx = await program.methods
        .repay(new anchor_1.BN(sol_amount.toString()))
        .accounts({
        borrower,
        mint,
        treasury: treasuryPda,
        collateralVault: collateralVaultPda,
        borrowerTokenAccount,
        loanPosition: loanPositionPda,
        torchVault: torchVaultAccount,
        vaultWalletLink: vaultWalletLinkAccount,
        vaultTokenAccount,
        tokenProgram: spl_token_1.TOKEN_2022_PROGRAM_ID,
        systemProgram: web3_js_1.SystemProgram.programId,
    })
        .instruction();
    tx.add(repayIx);
    await finalizeTransaction(connection, tx, borrower);
    const vaultLabel = vaultCreatorStr ? ' (via vault)' : '';
    return {
        transaction: tx,
        message: `Repay ${Number(sol_amount) / 1e9} SOL${vaultLabel}`,
    };
};
exports.buildRepayTransaction = buildRepayTransaction;
// ============================================================================
// Liquidate (V2.4)
// ============================================================================
/**
 * Build an unsigned liquidate transaction.
 *
 * Permissionless — anyone can call when a borrower's LTV exceeds the
 * liquidation threshold. Liquidator pays SOL and receives collateral + bonus.
 *
 * @param connection - Solana RPC connection
 * @param params - Liquidate parameters (mint, liquidator, borrower)
 * @returns Unsigned transaction and descriptive message
 */
const buildLiquidateTransaction = async (connection, params) => {
    const { mint: mintStr, liquidator: liquidatorStr, borrower: borrowerStr, vault: vaultCreatorStr } = params;
    const mint = new web3_js_1.PublicKey(mintStr);
    const liquidator = new web3_js_1.PublicKey(liquidatorStr);
    const borrower = new web3_js_1.PublicKey(borrowerStr);
    // Derive PDAs
    const [bondingCurvePda] = (0, program_1.getBondingCurvePda)(mint);
    const [treasuryPda] = (0, program_1.getTokenTreasuryPda)(mint);
    const [collateralVaultPda] = (0, program_1.getCollateralVaultPda)(mint);
    const [loanPositionPda] = (0, program_1.getLoanPositionPda)(mint, borrower);
    const liquidatorTokenAccount = (0, spl_token_1.getAssociatedTokenAddressSync)(mint, liquidator, false, spl_token_1.TOKEN_2022_PROGRAM_ID);
    // Get Raydium pool accounts for price calculation
    const raydium = (0, program_1.getRaydiumMigrationAccounts)(mint);
    // [V20] Vault accounts (optional — SOL from vault, collateral to vault ATA)
    let torchVaultAccount = null;
    let vaultWalletLinkAccount = null;
    let vaultTokenAccount = null;
    if (vaultCreatorStr) {
        const vaultCreator = new web3_js_1.PublicKey(vaultCreatorStr);
        [torchVaultAccount] = (0, program_1.getTorchVaultPda)(vaultCreator);
        [vaultWalletLinkAccount] = (0, program_1.getVaultWalletLinkPda)(liquidator);
        vaultTokenAccount = (0, spl_token_1.getAssociatedTokenAddressSync)(mint, torchVaultAccount, true, spl_token_1.TOKEN_2022_PROGRAM_ID);
    }
    const tx = new web3_js_1.Transaction();
    // Create liquidator ATA if needed
    tx.add((0, spl_token_1.createAssociatedTokenAccountIdempotentInstruction)(liquidator, liquidatorTokenAccount, liquidator, mint, spl_token_1.TOKEN_2022_PROGRAM_ID, spl_token_1.ASSOCIATED_TOKEN_PROGRAM_ID));
    // Create vault ATA if needed (collateral goes here)
    if (vaultTokenAccount && torchVaultAccount) {
        tx.add((0, spl_token_1.createAssociatedTokenAccountIdempotentInstruction)(liquidator, vaultTokenAccount, torchVaultAccount, mint, spl_token_1.TOKEN_2022_PROGRAM_ID, spl_token_1.ASSOCIATED_TOKEN_PROGRAM_ID));
    }
    const provider = makeDummyProvider(connection, liquidator);
    const program = new anchor_1.Program(torch_market_json_1.default, provider);
    const liquidateIx = await program.methods
        .liquidate()
        .accounts({
        liquidator,
        borrower,
        mint,
        bondingCurve: bondingCurvePda,
        treasury: treasuryPda,
        collateralVault: collateralVaultPda,
        liquidatorTokenAccount,
        loanPosition: loanPositionPda,
        poolState: raydium.poolState,
        tokenVault0: raydium.token0Vault,
        tokenVault1: raydium.token1Vault,
        torchVault: torchVaultAccount,
        vaultWalletLink: vaultWalletLinkAccount,
        vaultTokenAccount,
        tokenProgram: spl_token_1.TOKEN_2022_PROGRAM_ID,
        associatedTokenProgram: spl_token_1.ASSOCIATED_TOKEN_PROGRAM_ID,
        systemProgram: web3_js_1.SystemProgram.programId,
    })
        .instruction();
    tx.add(liquidateIx);
    await finalizeTransaction(connection, tx, liquidator);
    const vaultLabel = vaultCreatorStr ? ' (via vault)' : '';
    return {
        transaction: tx,
        message: `Liquidate loan position for ${borrowerStr.slice(0, 8)}...${vaultLabel}`,
    };
};
exports.buildLiquidateTransaction = buildLiquidateTransaction;
// ============================================================================
// Claim Protocol Rewards
// ============================================================================
/**
 * Build an unsigned claim protocol rewards transaction.
 *
 * Claims the user's proportional share of protocol treasury rewards
 * based on trading volume in the previous epoch. Requires >= 10 SOL volume.
 *
 * @param connection - Solana RPC connection
 * @param params - Claim parameters (user, optional vault)
 * @returns Unsigned transaction and descriptive message
 */
const buildClaimProtocolRewardsTransaction = async (connection, params) => {
    const { user: userStr, vault: vaultCreatorStr } = params;
    const user = new web3_js_1.PublicKey(userStr);
    // Derive PDAs
    const [userStatsPda] = (0, program_1.getUserStatsPda)(user);
    const [protocolTreasuryPda] = (0, program_1.getProtocolTreasuryPda)();
    // [V20] Vault accounts (optional — rewards go to vault instead of user)
    let torchVaultAccount = null;
    let vaultWalletLinkAccount = null;
    if (vaultCreatorStr) {
        const vaultCreator = new web3_js_1.PublicKey(vaultCreatorStr);
        [torchVaultAccount] = (0, program_1.getTorchVaultPda)(vaultCreator);
        [vaultWalletLinkAccount] = (0, program_1.getVaultWalletLinkPda)(user);
    }
    const tx = new web3_js_1.Transaction();
    const provider = makeDummyProvider(connection, user);
    const program = new anchor_1.Program(torch_market_json_1.default, provider);
    const claimIx = await program.methods
        .claimProtocolRewards()
        .accounts({
        user,
        userStats: userStatsPda,
        protocolTreasury: protocolTreasuryPda,
        torchVault: torchVaultAccount,
        vaultWalletLink: vaultWalletLinkAccount,
        systemProgram: web3_js_1.SystemProgram.programId,
    })
        .instruction();
    tx.add(claimIx);
    await finalizeTransaction(connection, tx, user);
    const vaultLabel = vaultCreatorStr ? ' (via vault)' : '';
    return {
        transaction: tx,
        message: `Claim protocol rewards${vaultLabel}`,
    };
};
exports.buildClaimProtocolRewardsTransaction = buildClaimProtocolRewardsTransaction;
// ============================================================================
// Withdraw Tokens (V18)
// ============================================================================
/**
 * Build an unsigned withdraw tokens transaction.
 *
 * Withdraw tokens from a vault ATA to any destination token account.
 * Authority only. Composability escape hatch for external DeFi.
 *
 * @param connection - Solana RPC connection
 * @param params - Authority, vault creator, mint, destination, amount in raw units
 * @returns Unsigned transaction
 */
const buildWithdrawTokensTransaction = async (connection, params) => {
    const authority = new web3_js_1.PublicKey(params.authority);
    const vaultCreator = new web3_js_1.PublicKey(params.vault_creator);
    const mint = new web3_js_1.PublicKey(params.mint);
    const destination = new web3_js_1.PublicKey(params.destination);
    const [vaultPda] = (0, program_1.getTorchVaultPda)(vaultCreator);
    const vaultTokenAccount = (0, spl_token_1.getAssociatedTokenAddressSync)(mint, vaultPda, true, spl_token_1.TOKEN_2022_PROGRAM_ID);
    const destinationTokenAccount = (0, spl_token_1.getAssociatedTokenAddressSync)(mint, destination, false, spl_token_1.TOKEN_2022_PROGRAM_ID);
    const tx = new web3_js_1.Transaction();
    // Create destination ATA if needed
    tx.add((0, spl_token_1.createAssociatedTokenAccountIdempotentInstruction)(authority, destinationTokenAccount, destination, mint, spl_token_1.TOKEN_2022_PROGRAM_ID, spl_token_1.ASSOCIATED_TOKEN_PROGRAM_ID));
    const provider = makeDummyProvider(connection, authority);
    const program = new anchor_1.Program(torch_market_json_1.default, provider);
    const ix = await program.methods
        .withdrawTokens(new anchor_1.BN(params.amount.toString()))
        .accounts({
        authority,
        vault: vaultPda,
        mint,
        vaultTokenAccount,
        destinationTokenAccount,
        tokenProgram: spl_token_1.TOKEN_2022_PROGRAM_ID,
    })
        .instruction();
    tx.add(ix);
    await finalizeTransaction(connection, tx, authority);
    return {
        transaction: tx,
        message: `Withdraw ${params.amount} tokens from vault to ${params.destination.slice(0, 8)}...`,
    };
};
exports.buildWithdrawTokensTransaction = buildWithdrawTokensTransaction;
// ============================================================================
// Vault Swap (V19)
// ============================================================================
/**
 * Build an unsigned vault-routed DEX swap transaction.
 *
 * Executes a Raydium CPMM swap through the vault PDA for migrated Torch tokens.
 * Full custody preserved — all value flows through the vault.
 *
 * @param connection - Solana RPC connection
 * @param params - Swap parameters (mint, signer, vault_creator, amount_in, minimum_amount_out, is_buy)
 * @returns Unsigned transaction and descriptive message
 */
const buildVaultSwapTransaction = async (connection, params) => {
    const { mint: mintStr, signer: signerStr, vault_creator: vaultCreatorStr, amount_in, minimum_amount_out, is_buy } = params;
    const mint = new web3_js_1.PublicKey(mintStr);
    const signer = new web3_js_1.PublicKey(signerStr);
    const vaultCreator = new web3_js_1.PublicKey(vaultCreatorStr);
    // Derive vault PDAs
    const [torchVaultPda] = (0, program_1.getTorchVaultPda)(vaultCreator);
    const [vaultWalletLinkPda] = (0, program_1.getVaultWalletLinkPda)(signer);
    const [bondingCurvePda] = (0, program_1.getBondingCurvePda)(mint);
    // Vault's token ATA (Token-2022)
    const vaultTokenAccount = (0, spl_token_1.getAssociatedTokenAddressSync)(mint, torchVaultPda, true, spl_token_1.TOKEN_2022_PROGRAM_ID);
    // Vault's WSOL ATA (SPL Token — persistent, reused across swaps)
    const vaultWsolAccount = (0, spl_token_1.getAssociatedTokenAddressSync)(constants_1.WSOL_MINT, torchVaultPda, true, spl_token_1.TOKEN_PROGRAM_ID);
    // Raydium pool accounts
    const raydium = (0, program_1.getRaydiumMigrationAccounts)(mint);
    const tx = new web3_js_1.Transaction();
    // Create vault token ATA if needed (for first buy of a migrated token)
    tx.add((0, spl_token_1.createAssociatedTokenAccountIdempotentInstruction)(signer, vaultTokenAccount, torchVaultPda, mint, spl_token_1.TOKEN_2022_PROGRAM_ID, spl_token_1.ASSOCIATED_TOKEN_PROGRAM_ID));
    // Create vault WSOL ATA if needed (persistent — reused across swaps)
    tx.add((0, spl_token_1.createAssociatedTokenAccountIdempotentInstruction)(signer, vaultWsolAccount, torchVaultPda, constants_1.WSOL_MINT, spl_token_1.TOKEN_PROGRAM_ID, spl_token_1.ASSOCIATED_TOKEN_PROGRAM_ID));
    const provider = makeDummyProvider(connection, signer);
    const program = new anchor_1.Program(torch_market_json_1.default, provider);
    // On buy: fund WSOL with lamports from vault in a separate instruction
    // (isolates direct lamport manipulation from CPIs to avoid runtime balance errors)
    if (is_buy) {
        const fundIx = await program.methods
            .fundVaultWsol(new anchor_1.BN(amount_in.toString()))
            .accounts({
            signer,
            torchVault: torchVaultPda,
            vaultWalletLink: vaultWalletLinkPda,
            vaultWsolAccount,
        })
            .instruction();
        tx.add(fundIx);
    }
    const swapIx = await program.methods
        .vaultSwap(new anchor_1.BN(amount_in.toString()), new anchor_1.BN(minimum_amount_out.toString()), is_buy)
        .accounts({
        signer,
        torchVault: torchVaultPda,
        vaultWalletLink: vaultWalletLinkPda,
        mint,
        bondingCurve: bondingCurvePda,
        vaultTokenAccount,
        vaultWsolAccount,
        raydiumProgram: constants_1.RAYDIUM_CPMM_PROGRAM,
        raydiumAuthority: raydium.raydiumAuthority,
        ammConfig: constants_1.RAYDIUM_AMM_CONFIG,
        poolState: raydium.poolState,
        poolTokenVault0: raydium.token0Vault,
        poolTokenVault1: raydium.token1Vault,
        observationState: raydium.observationState,
        wsolMint: constants_1.WSOL_MINT,
        tokenProgram: spl_token_1.TOKEN_PROGRAM_ID,
        token2022Program: spl_token_1.TOKEN_2022_PROGRAM_ID,
        associatedTokenProgram: spl_token_1.ASSOCIATED_TOKEN_PROGRAM_ID,
        systemProgram: web3_js_1.SystemProgram.programId,
    })
        .instruction();
    tx.add(swapIx);
    await finalizeTransaction(connection, tx, signer);
    const direction = is_buy ? 'Buy' : 'Sell';
    const amountLabel = is_buy
        ? `${amount_in / 1e9} SOL`
        : `${amount_in / 1e6} tokens`;
    return {
        transaction: tx,
        message: `${direction} ${amountLabel} via vault DEX swap`,
    };
};
exports.buildVaultSwapTransaction = buildVaultSwapTransaction;
//# sourceMappingURL=transactions.js.map
```

### lib/torchsdk/types.js

```javascript
"use strict";
/**
 * Torch Market SDK Types
 */
Object.defineProperty(exports, "__esModule", { value: true });
//# sourceMappingURL=types.js.map
```

