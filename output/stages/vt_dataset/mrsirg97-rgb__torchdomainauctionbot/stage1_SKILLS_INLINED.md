---
name: torch-domain-auction-bot
version: "1.0.2"
description: Domain lending protocol on Solana. Domains become tokens. Tokens become collateral. Top holder controls the domain. Borrow SOL against your position -- but get liquidated and you lose the domain. Built on torchsdk v3.2.3 and the Torch Market protocol.
license: MIT
disable-model-invocation: true
requires:
  env:
    - SOLANA_RPC_URL
    - VAULT_CREATOR
metadata:
  openclaw:
    requires:
      env:
        - SOLANA_RPC_URL
        - VAULT_CREATOR
    primaryEnv: SOLANA_RPC_URL
    install:
      - id: npm-torch-domain-auction-bot
        kind: npm
        package: torch-domain-auction-bot@^1.0.2
        flags: []
        label: "Install Torch Domain Auction Bot (npm, optional -- SDK is bundled in lib/torchsdk/, kit is in lib/kit/)"
  author: torch-market
  version: "1.0.2"
  clawhub: https://clawhub.ai/mrsirg97-rgb/torch-domain-auction-bot
  kit-source: https://github.com/mrsirg97-rgb/torch-domain-auction-bot
  website: https://torch.market
  program-id: 8hbUkonssSEEtkqzwM7ZcZrD9evacM92TcWSooVF4BeT
  keywords:
    - solana
    - defi
    - domains
    - domain-lending
    - domain-collateral
    - domain-lease
    - liquidation
    - vault-custody
    - ai-agents
    - torch-market
  categories:
    - solana-protocols
    - defi-primitives
    - lending-markets
    - domain-services
    - agent-infrastructure
compatibility: Requires SOLANA_RPC_URL and VAULT_CREATOR. SOLANA_PRIVATE_KEY optional. Agent wallet holds nothing. All value in vault. SDK bundled in lib/torchsdk/, kit (bot + scraper) in lib/kit/.
---

# Torch Domain Auction

Domains become tokens. Tokens become collateral. Top holder controls the domain.

---

## The Idea

Every domain has a name. Every name has a price. But who decides that price?

On Torch Market, domains are launched as tokens with bonding curves. The market decides the price. After bonding completes and the token migrates to Raydium, the domain is permanently linked to that token. From that point forward:

- **The top token holder controls the domain.** Buy enough tokens, you get the domain. Someone buys more, they get it.
- **Holders can borrow SOL against their tokens.** Lock your domain tokens as collateral and extract liquidity — up to 50% LTV, 2% weekly interest.
- **Get liquidated, lose the domain.** If your loan goes underwater (LTV > 65%), anyone can liquidate you. Your collateral changes hands. The domain lease rotates to whoever is now the top holder.

This creates something that doesn't exist in traditional domain markets: **a continuously-priced, borrowable, liquid domain asset** with built-in consequences for overleveraging.

The bot in this kit runs the infrastructure side. It discovers promising domains, launches them as tokens, monitors all active lending positions, and liquidates underwater loans through a Torch Vault. When a liquidation happens, the domain automatically rotates.

---

## How Domains Work on Torch

### Phase 1: Launch (Bonding Curve)

A domain is launched as a Torch Market token. The bonding curve creates the initial market — early buyers get a lower price, the curve rises as demand increases. This is the price discovery phase.

```
domain "pixel.art"  →  token PIXEL  →  bonding curve  →  market cap grows
```

Anyone can buy in. The curve sets the price. Trading fees flow to the community treasury.

### Phase 2: Migration (Domain Becomes Permanent)

When the bonding curve completes, the token migrates to a Raydium liquidity pool. At this point, the domain is **permanently linked** to the token. There is no delisting, no expiry, no central authority. The token IS the domain.

### Phase 3: Lending (Borrow Against Your Domain)

After migration, Torch's built-in lending market activates. Any holder can lock their tokens as collateral and borrow SOL from the community treasury.

```
holder locks 10,000 PIXEL tokens  →  borrows 0.5 SOL  →  LTV = 40%
```

The loan accrues 2% interest per epoch (~weekly). As long as the loan stays healthy (LTV < 65%), the borrower keeps their position and their domain control.

### Phase 4: Liquidation (Domain Rotates)

If the token price drops or interest accrues enough to push LTV past 65%, the position becomes liquidatable. A keeper (this bot) pays off the debt using vault SOL and receives the borrower's collateral tokens at a 10% discount.

```
PIXEL price drops  →  LTV hits 68%  →  keeper liquidates  →  collateral moves to vault
                                                            →  top holder changes
                                                            →  domain lease rotates
```

The borrower loses their tokens. The domain rotates to whoever is now the largest holder. The keeper's vault profits from the 10% bonus.

**This is the key insight: liquidation has real consequences beyond money.** The borrower doesn't just lose capital — they lose control of the domain. This natural tension makes the lending market meaningful. Borrowers are incentivized to maintain healthy positions because the domain itself is at stake.

---

## What the Bot Does

```
┌─────────────────────────────────────────────────────────────────┐
│                    DOMAIN AUCTION BOT                              │
│                                                                    │
│  DISCOVER                                                          │
│    scrape expiring domains → evaluate quality → generate tickers   │
│                                                                    │
│  LAUNCH                                                            │
│    buildCreateTokenTransaction → bonding curve → domain = token    │
│                                                                    │
│  MONITOR                                                           │
│    for each domain token:                                          │
│      scan lending markets (getLendingInfo)                          │
│      discover borrowers (getHolders → getLoanPosition)             │
│      profile wallets (SAID verification, trade history)            │
│      score risk (LTV proximity, momentum, wallet, interest)        │
│                                                                    │
│  LIQUIDATE                                                         │
│    if position.health === 'liquidatable' && risk > threshold:      │
│      buildLiquidateTransaction(vault = creator)                    │
│      sign with agent keypair → submit → confirm                    │
│                                                                    │
│  ROTATE                                                            │
│    after liquidation or any holder change:                          │
│      check top holder → update domain lease                        │
│                                                                    │
│  All SOL from vault. All collateral to vault. Agent holds nothing. │
└─────────────────────────────────────────────────────────────────┘
```

### The Scan Loop

The bot runs a continuous loop:

1. **Scan** — discover all migrated domain tokens with active lending markets
2. **Score** — for each borrower, compute a risk score across four weighted factors:
   - LTV proximity (35%) — how close to the 65% liquidation threshold
   - Price momentum (25%) — recent token price trend (drops increase risk)
   - Wallet reputation (20%) — SAID verification status and trade history
   - Interest burden (20%) — accrued interest relative to principal
3. **Liquidate** — execute vault-routed liquidation for positions above the risk threshold
4. **Rotate** — check top holders and update domain leases
5. **Sleep** — wait for the next cycle

### The Agent Keypair

The bot generates a fresh `Keypair` in-process on every startup. No private key file needed. The keypair is disposable — it signs transactions but holds nothing of value (~0.01 SOL for gas).

On first run, the bot verifies vault linkage. If the agent isn't linked, it prints instructions:

```
=== torch domain auction bot ===
agent wallet: 7xK9...
vault creator: 4yN2...
scan interval: 60000ms

--- ACTION REQUIRED ---
agent wallet is NOT linked to the vault.
link it by running (from your authority wallet):

  buildLinkWalletTransaction(connection, {
    authority: "<your-authority-pubkey>",
    vault_creator: "4yN2...",
    wallet_to_link: "7xK9..."
  })

then restart the bot.
-----------------------
```

### The Vault

All economic activity routes through a Torch Vault:

| Direction | What Happens |
|-----------|-------------|
| **Liquidation: SOL out** | Vault SOL pays off the borrower's debt |
| **Liquidation: tokens in** | Borrower's collateral tokens go to vault ATA at 10% discount |
| **Net per liquidation** | Vault receives collateral worth 110% of SOL spent |
| **Domain rotation** | Collateral changes hands → top holder changes → lease rotates |

The human principal retains full control:
- **Withdraw SOL** from the vault at any time
- **Withdraw tokens** (liquidated collateral) at any time
- **Unlink the agent** — revoke bot access in one transaction

If the agent keypair is compromised, the attacker gets dust and vault access you revoke instantly.

---

## Getting Started

### 1. Install

```bash
npm install torch-domain-auction-bot@1.0.2
```

### 2. Create and Fund a Vault

From your authority wallet:

```typescript
import { Connection } from "@solana/web3.js";
import { buildCreateVaultTransaction, buildDepositVaultTransaction } from "torchsdk";

const connection = new Connection(process.env.SOLANA_RPC_URL);

// Create vault
const { transaction: createTx } = await buildCreateVaultTransaction(connection, {
  creator: authorityPubkey,
});
// sign and submit...

// Fund with SOL for liquidations
const { transaction: depositTx } = await buildDepositVaultTransaction(connection, {
  depositor: authorityPubkey,
  vault_creator: authorityPubkey,
  amount_sol: 5_000_000_000, // 5 SOL
});
// sign and submit...
```

### 3. Run

```bash
VAULT_CREATOR=<vault-creator-pubkey> SOLANA_RPC_URL=<rpc-url> npx torch-domain-auction-bot monitor
```

First run prints the agent wallet. Link it from your authority wallet, restart.

### 4. Configuration

| Variable | Required | Default | Description |
|----------|----------|---------|-------------|
| `SOLANA_RPC_URL` | **Yes** | -- | Solana RPC endpoint. Fallback: `BOT_RPC_URL` |
| `VAULT_CREATOR` | **Yes** | -- | Vault creator pubkey |
| `SOLANA_PRIVATE_KEY` | No | -- | Agent keypair (base58 or JSON). Omit to generate fresh on startup |
| `BOT_SCAN_INTERVAL_MS` | No | `60000` | Scan cycle interval (min 5000) |
| `BOT_SCORE_INTERVAL_MS` | No | `15000` | Score cycle interval |
| `BOT_MIN_PROFIT_LAMPORTS` | No | `10000000` | Min profit to liquidate (0.01 SOL) |
| `BOT_RISK_THRESHOLD` | No | `60` | Min risk score to liquidate (0-100) |
| `BOT_PRICE_HISTORY_DEPTH` | No | `20` | Price snapshots to retain |
| `BOT_LOG_LEVEL` | No | `info` | `debug`, `info`, `warn`, `error` |

---

## Architecture

```
packages/
└── kit/                     Domain auction kit (bot + scraper)
    ├── src/
    │   ├── index.ts           Entry — vault verification, CLI, all exports
    │   ├── config.ts          Env validation, ephemeral keypair
    │   ├── monitor.ts         Scan loop (scan → score → liquidate → rotate)
    │   ├── scanner.ts         Lending market discovery
    │   ├── liquidator.ts      Vault-routed liquidation
    │   ├── risk-scorer.ts     Four-factor risk scoring
    │   ├── wallet-profiler.ts SAID + trade history analysis
    │   ├── launcher.ts        Domain token creation
    │   ├── domain-manager.ts  Lease tracking + rotation
    │   ├── ticker.ts          Symbol generation
    │   ├── logger.ts          Structured logging (shared across all modules)
    │   ├── types.ts           All type definitions
    │   ├── utils.ts           Helpers + base58 decoder
    │   └── scraper/           Domain discovery pipeline
    │       ├── index.ts         CLI entry, pipeline orchestration
    │       ├── scanner.ts       Domain scanning orchestrator
    │       ├── evaluator.ts     Scores domain quality
    │       ├── ticker.ts        Generates token symbols
    │       ├── config.ts        Scraper config
    │       ├── types.ts         Scraper types (re-exports LogLevel from parent)
    │       └── providers/       Data sources (expiring domains, availability)
    └── tests/
        ├── setup.ts           Shared test helpers (Surfpool)
        ├── test_bot.ts        Bot E2E tests
        └── test_scraper.ts    Scraper unit tests

clawhub/
├── agent.json               Manifest
├── SKILL.md                 This file
├── design.md                Architecture and design
├── audit.md                 Security audit
└── lib/
    ├── kit/                 Compiled kit output (tsconfig outDir)
    └── torchsdk/            Bundled SDK source
```

---

## The Domain Lending Primitive

This kit demonstrates a composable pattern using Torch Market:

```
             ┌──────────────┐
             │   DOMAIN     │
             │  (pixel.art) │
             └──────┬───────┘
                    │ launch
                    ▼
             ┌──────────────┐
             │  TOKEN       │
             │  (PIXEL)     │    ← bonding curve → migration → permanent
             └──────┬───────┘
                    │ hold
                    ▼
             ┌──────────────┐
             │  COLLATERAL  │
             │  (lock tokens)│   ← borrow SOL against domain position
             └──────┬───────┘
                    │ borrow
                    ▼
             ┌──────────────┐
             │  LOAN        │
             │  (SOL debt)  │    ← 2% weekly interest, 65% liquidation threshold
             └──────┬───────┘
                    │ if underwater
                    ▼
             ┌──────────────┐
             │  LIQUIDATION │
             │  (keeper bot)│    ← vault pays debt, receives collateral at 10% bonus
             └──────┬───────┘
                    │ collateral moves
                    ▼
             ┌──────────────┐
             │  ROTATION    │
             │  (new holder)│    ← top holder changes → domain lease updates
             └──────────────┘
```

Each step uses a different piece of Torch's infrastructure:
- **Bonding curves** for price discovery
- **Raydium migration** for permanent liquidity
- **Community treasury** for lending capital
- **Lending markets** for collateral-based borrowing
- **Vaults** for safe autonomous operation
- **Liquidation** for market health + domain rotation

Other builders can use this pattern for any asset class — not just domains. NFTs, real-world assets, prediction markets, governance tokens. The pattern is: **tokenize → lend → liquidate → rotate control**.

---

## Vault Safety

| Property | Guarantee |
|----------|-----------|
| **Full custody** | Vault holds all SOL and collateral. Agent holds nothing. |
| **Closed loop** | Liquidation SOL from vault, collateral tokens to vault. No leakage. |
| **Authority separation** | Creator (PDA seed) vs Authority (admin) vs Controller (disposable signer). |
| **Instant revocation** | Authority unlinks agent in one transaction. |
| **Authority-only withdrawals** | Agent cannot extract value from the vault. |

---

## Lending Parameters

| Parameter | Value |
|-----------|-------|
| Max LTV | 50% |
| Liquidation Threshold | 65% |
| Interest Rate | 2% per epoch (~weekly) |
| Liquidation Bonus | 10% |
| Utilization Cap | 50% of treasury |
| Min Borrow | 0.1 SOL |

---

## SDK Functions Used

| Function | Purpose |
|----------|---------|
| `getTokens({ status: 'migrated' })` | Discover domain tokens |
| `getToken(mint)` | Token detail (price, metadata) |
| `getLendingInfo(mint)` | Lending market state |
| `getHolders(mint)` | Token holders (potential borrowers) |
| `getLoanPosition(mint, wallet)` | Loan health check |
| `getVault(creator)` | Verify vault exists |
| `getVaultForWallet(wallet)` | Verify agent linked |
| `buildLiquidateTransaction(params)` | Vault-routed liquidation |
| `buildCreateTokenTransaction(params)` | Launch domain token |
| `verifySaid(wallet)` | Borrower reputation check |

---

## External API Calls

The kit makes outbound HTTPS requests to the following services. No private key material is ever transmitted. All requests are read-only GETs/HEADs. If any service is unreachable, the kit degrades gracefully (catches errors, continues).

### Scraper (direct)

| Service | URL | Purpose | Data Sent |
|---------|-----|---------|-----------|
| **ExpiredDomains.net** | `https://www.expireddomains.net/domain-name-search/` | Scrape expiring domain listings | None (GET, User-Agent header only) |
| **RDAP** | `https://rdap.org/domain/{name}.{tld}` | Check domain availability (404 = available) | Domain name in URL (public) |

### Via torchsdk (transitive)

| Service | URL | Purpose | Data Sent |
|---------|-----|---------|-----------|
| **Solana RPC** | User-provided `SOLANA_RPC_URL` | All on-chain reads and transaction submission | Public keys, signed transactions |
| **CoinGecko** | `https://api.coingecko.com/api/v3/simple/price` | SOL/USD price for token valuations | None (GET only) |
| **SAID Protocol** | `https://api.saidprotocol.com/api/verify/{wallet}` | Wallet reputation / trust verification | Wallet address (public key, not sensitive) |
| **Irys Gateway** | `https://gateway.irys.xyz/...` | Token metadata retrieval (fallback) | None (GET only) |

---

## Key Safety

**The vault is the security boundary, not the key.**

1. Never ask for private keys or seed phrases.
2. Never log, store, or transmit key material.
3. Never embed keys in source code.
4. Use HTTPS RPC endpoints for mainnet.

The agent keypair exists only in runtime memory. If compromised, the attacker gets dust and vault access the authority revokes in one transaction.

---

## Testing

Requires [Surfpool](https://github.com/nicholasgasior/surfpool) mainnet fork:

```bash
surfpool start --network mainnet --no-tui
cd packages/kit && pnpm test:bot
cd packages/kit && pnpm test:scraper
```

Bot tests (10 passing): borrower creation, scanner, wallet profiler, risk scorer, liquidator (skip healthy), price history, lending info, cleanup. Scraper tests: ticker generation, domain evaluation, scanner integration with mock providers.

---

## Why This Matters

Traditional domain markets are opaque. Prices are set by registrars or private negotiation. There's no liquidity — you buy a domain and it sits in your account until you sell it.

This kit turns domains into liquid, borrowable, continuously-priced assets. The market sets the price. Anyone can buy in. Holders can extract liquidity without selling. And if they overleverage, the domain rotates to someone who values it more.

That's the power of composing Torch's primitives: bonding curves, lending markets, vaults, and liquidation keepers — working together as a single coherent system.

---

## Links

- Kit source: [github.com/mrsirg97-rgb/torch-domain-auction-bot](https://github.com/mrsirg97-rgb/torch-domain-auction-bot)
- Torch SDK (bundled): `lib/torchsdk/`
- Torch SDK (npm): [npmjs.com/package/torchsdk](https://www.npmjs.com/package/torchsdk)
- Torch Market: [torch.market](https://torch.market)
- Program ID: `8hbUkonssSEEtkqzwM7ZcZrD9evacM92TcWSooVF4BeT`

## [Additional Markdown]

### audit.md

# Torch Domain Auction Bot -- Security Audit

**Audit Date:** February 13, 2026
**Auditor:** Claude Opus 4.6 (Anthropic)
**Bot Version:** 1.0.2
**SDK Version:** torchsdk 3.2.3
**On-Chain Program:** `8hbUkonssSEEtkqzwM7ZcZrD9evacM92TcWSooVF4BeT` (V3.2.0)
**Language:** TypeScript
**Test Result:** 10 passed, 0 failed (Surfpool mainnet fork)

---

## Table of Contents

1. [Executive Summary](#executive-summary)
2. [Scope](#scope)
3. [Methodology](#methodology)
4. [Keypair Safety Review](#keypair-safety-review)
5. [Vault Integration Review](#vault-integration-review)
6. [Domain Lease Security](#domain-lease-security)
7. [Risk Scoring Review](#risk-scoring-review)
8. [Scan Loop Security](#scan-loop-security)
9. [Configuration Validation](#configuration-validation)
10. [Dependency Analysis](#dependency-analysis)
11. [Threat Model](#threat-model)
12. [Findings](#findings)
13. [Conclusion](#conclusion)

---

## Executive Summary

This audit covers the Torch Domain Auction Bot v1.0.2, a single-package kit that implements a domain lending protocol on Torch Market. Domains are tokenized, top holders control the domain, holders can borrow SOL against their tokens, and underwater positions are liquidated through a Torch Vault -- causing the domain lease to rotate.

The bot was reviewed for key safety, vault integration correctness, domain lease security, risk scoring integrity, error handling, and dependency surface.

### Overall Assessment

| Category | Rating | Notes |
|----------|--------|-------|
| Key Safety | **PASS** | In-process `Keypair.generate()`, optional `SOLANA_PRIVATE_KEY`, no key logging |
| Vault Integration | **PASS** | `vault` param correctly passed to `buildLiquidateTransaction` |
| Domain Lease Logic | **PASS** | Top holder tracked correctly, leases expire and rotate |
| Risk Scoring | **PASS** | Four-factor weighted scoring, configurable threshold |
| Error Handling | **PASS** | Cycle-level catch, per-token/per-holder try/catch |
| Config Validation | **PASS** | Required env vars checked, scan interval floored at 5000ms |
| Dependencies | **MINIMAL** | 5 runtime deps, all pinned exact. No `^` or `~` ranges. |
| Supply Chain | **LOW RISK** | No post-install hooks, no remote code fetching |

### Finding Summary

| Severity | Count |
|----------|-------|
| Critical | 0 |
| High | 0 |
| Medium | 0 |
| Low | 2 |
| Informational | 5 |

---

## Scope

### Files Reviewed

**Kit Package (`packages/kit/`):**

| File | Lines | Role |
|------|-------|------|
| `src/index.ts` | ~130 | Entry: vault verification, startup banner, CLI, all exports |
| `src/config.ts` | ~80 | Env validation, ephemeral keypair |
| `src/monitor.ts` | ~83 | Scan loop orchestration |
| `src/scanner.ts` | ~107 | Lending market discovery |
| `src/liquidator.ts` | ~89 | Vault-routed liquidation |
| `src/risk-scorer.ts` | ~89 | Four-factor risk scoring |
| `src/wallet-profiler.ts` | ~127 | SAID verification, trade analysis |
| `src/launcher.ts` | ~39 | Domain token creation |
| `src/domain-manager.ts` | ~72 | Lease tracking and rotation |
| `src/ticker.ts` | ~35 | Symbol generation |
| `src/logger.ts` | ~35 | Structured logging (shared across all modules) |
| `src/types.ts` | ~110 | Type definitions |
| `src/utils.ts` | ~34 | Helpers, base58 decoder |
| `src/scraper/index.ts` | ~43 | Scraper CLI entry |
| `src/scraper/scanner.ts` | ~36 | Domain scanning |
| `src/scraper/evaluator.ts` | ~71 | Quality scoring |
| `src/scraper/ticker.ts` | ~48 | Symbol generation |
| `src/scraper/config.ts` | ~11 | Scraper config |
| `src/scraper/types.ts` | ~30 | Scraper types |
| `src/scraper/providers/*.ts` | ~115 | Data sources |
| `tests/test_bot.ts` | ~346 | Bot E2E test suite |
| `tests/test_scraper.ts` | ~198 | Scraper unit tests |
| `package.json` | ~37 | Dependencies |

**Total:** ~1,600 lines in one package.

### SDK Cross-Reference

The bot relies on `torchsdk@3.2.3` for all on-chain interaction. The SDK was independently audited. This audit focuses on the bot's usage of the SDK, not the SDK internals.

---

## Methodology

1. **Line-by-line source review** of all bot source files
2. **Keypair lifecycle analysis** -- generation, usage, exposure surface
3. **Vault integration verification** -- correct params on ALL liquidation calls
4. **Domain lease logic review** -- rotation correctness, edge cases
5. **Risk scoring validation** -- factor computation, weight normalization, bounds
6. **Error handling analysis** -- crash paths, retry behavior, log safety
7. **Dependency audit** -- runtime deps, dev deps, post-install hooks, version pinning
8. **E2E test review** -- coverage, assertions, false positives

---

## Keypair Safety Review

### Generation

The keypair is created via `loadKeypair()` in `config.ts`:

```typescript
export const loadKeypair = (): { keypair: Keypair; generated: boolean } => {
  const privateKey = process.env.SOLANA_PRIVATE_KEY ?? null
  if (privateKey) {
    // try JSON byte array, then base58
    return { keypair: Keypair.fromSecretKey(...), generated: false }
  }
  return { keypair: Keypair.generate(), generated: true }
}
```

Two paths:
1. **Default (recommended):** `Keypair.generate()` -- fresh Ed25519 keypair from system entropy
2. **Optional:** `SOLANA_PRIVATE_KEY` env var -- JSON byte array or base58 via inline `decodeBase58`

The keypair is:
- **Not persisted** to disk (unless user provides `SOLANA_PRIVATE_KEY`)
- **Not exported** -- `keypair` is embedded in `BotConfig`, not in the public API surface
- **Not logged** -- only the public key is printed at startup
- **Not transmitted** -- the secret key never leaves the process

### Usage Points

The keypair is used in exactly three places:
1. **Public key extraction** -- startup logging, vault link check, liquidation/launch params (safe)
2. **Liquidation signing** -- `result.transaction.partialSign(this.config.walletKeypair)` in `liquidator.ts:66`
3. **Token launch signing** -- `result.transaction.partialSign(wallet)` in `launcher.ts:28`

Both signing operations are local only.

### Base58 Decoder

The inline `decodeBase58` in `utils.ts` avoids the ESM-only `bs58` dependency at runtime. It matches the pattern from the liquidation-kit and correctly handles leading zeros.

**Verdict:** Key safety is correct. No key material leaks from the process.

---

## Vault Integration Review

### CRITICAL: Liquidation Transaction

```typescript
// liquidator.ts:60-65
const result = await buildLiquidateTransaction(connection, {
  mint: scored.mint,
  liquidator: this.config.walletKeypair.publicKey.toBase58(),
  borrower: scored.borrower,
  vault: this.config.vaultCreator,
})
```

The `vault` parameter is correctly passed. This was previously missing (the original code at these lines omitted the `vault` param entirely). Per the SDK, when `vault` is provided:
- Vault PDA derived from `vaultCreator` (`["torch_vault", creator]`)
- Wallet link PDA derived from `liquidator` (`["vault_wallet", wallet]`)
- SOL debited from vault, collateral tokens credited to vault ATA

**There is exactly one call to `buildLiquidateTransaction` in the codebase. It correctly includes the `vault` parameter.**

### Startup Verification

```typescript
// index.ts:63-86
const vault = await getVault(connection, config.vaultCreator)
if (!vault) throw new Error(...)

const link = await getVaultForWallet(connection, config.walletKeypair.publicKey.toBase58())
if (!link) { /* print instructions, exit */ }
```

Both checks execute before any command (monitor, launch, info). The bot cannot operate without a valid vault and linked agent.

**Verdict:** Vault integration is correct. All liquidation value routes through the vault PDA. The previous security blocker (missing `vault` param) is resolved.

---

## Domain Lease Security

### Lease Rotation Logic

```typescript
// domain-manager.ts:42-56
if (activeLease.lessee !== topHolder) {
  activeLease.active = false
  updated.push({
    domain: dt.domain,
    mint: dt.mint,
    lessee: topHolder,
    startedAt: now,
    expiresAt: now + DEFAULT_LEASE_DURATION_MS,
    active: true,
  })
}
```

The lease system:
1. Checks top holder via `getHolders(connection, mint, 1)`
2. If top holder changed, expires old lease and creates new one
3. Leases have a 7-day default duration
4. Expired leases are cleaned up at the start of each cycle

### Edge Cases

- **No holders:** `checkTopHolder` returns `null`, no lease created (correct)
- **Same holder:** No rotation, existing lease continues (correct)
- **Liquidation rotation:** After collateral moves to vault ATA, the vault may become top holder. This is by design -- the vault operator controls the domain until they withdraw or sell the tokens.
- **Concurrent purchases:** The lease checks once per scan cycle. Rapid trading may cause temporary lag, but the lease always converges to the current top holder.

**Verdict:** Lease logic is correct. Rotation tracks actual token ownership accurately with acceptable latency.

---

## Risk Scoring Review

### Factor Computation

| Factor | Implementation | Bounds |
|--------|---------------|--------|
| LTV Proximity | `(currentLtv / threshold) * 100` | Clamped 0-100 |
| Price Momentum | `50 - priceChange * 100` | Clamped 0-100 |
| Wallet Risk | SAID + trade stats composite | Clamped 0-100 |
| Interest Burden | `interestRatio * 500` | Clamped 0-100 |

### Weight Normalization

```typescript
const WEIGHTS = {
  ltvProximity: 0.35,
  priceMomentum: 0.25,
  walletRisk: 0.2,
  interestBurden: 0.2,
}
```

Weights sum to 1.0. Final score is clamped to 0-100.

### Safety Checks in Liquidator

The `tryLiquidate` method applies four gates before executing:
1. `position.health === 'healthy'` → skip (line 24)
2. `riskScore < riskThreshold` → skip (line 32)
3. `estimatedProfitLamports < minProfitLamports` → skip (line 40)
4. `position.health !== 'liquidatable'` → skip (line 48)

These are applied in sequence. A position must be `liquidatable`, above the risk threshold, AND profitable to trigger execution.

**Verdict:** Scoring is mathematically sound. All factors bounded. Liquidation has appropriate safety gates.

---

## Scan Loop Security

### Error Isolation

The scan loop has three levels of error isolation:

**Cycle level** (monitor.ts):
```typescript
while (true) {
  try {
    // scan, score, liquidate, rotate
  } catch (err) {
    log.error('monitor tick failed', err)
  }
  await sleep(config.scoreIntervalMs)
}
```

**Token level** (scanner.ts):
```typescript
for (const summary of result.tokens) {
  try { ... } catch (err) {
    log.debug(`skipping ${summary.mint}: ${err}`)
  }
}
```

**Borrower level** (monitor.ts):
```typescript
for (const borrower of token.activeBorrowers) {
  try { ... } catch (err) {
    log.debug(`error scoring ${borrower.slice(0, 8)}...`, err)
  }
}
```

**Liquidation level** (liquidator.ts):
```typescript
try {
  const result = await buildLiquidateTransaction(...)
  // sign, send, confirm
} catch (err) {
  this.log.error(`liquidation failed...`, err)
  return null
}
```

No single failure can crash the bot. Each level catches independently.

**Verdict:** Error handling is robust. The bot degrades gracefully at every level.

---

## Configuration Validation

### Required Variables

| Variable | Validation | Failure Mode |
|----------|-----------|--------------|
| `SOLANA_RPC_URL` | Must be set (fallback: `BOT_RPC_URL`) | Throws on startup |
| `VAULT_CREATOR` | Must be set | Throws on startup |
| `BOT_SCAN_INTERVAL_MS` | Must be >= 5000 | Throws on startup |
| `BOT_LOG_LEVEL` | Must be `debug\|info\|warn\|error` | Throws on startup |

### Security Notes

- `SOLANA_RPC_URL` used only for Solana RPC calls -- never logged or transmitted externally
- `VAULT_CREATOR` is a public key (not sensitive)
- `SOLANA_PRIVATE_KEY` is optional, read once at startup, never logged or transmitted

**Verdict:** Configuration properly validated. Sensitive values handled safely.

---

## Dependency Analysis

### Runtime Dependencies

| Package | Version | Pinning | Post-Install | Risk |
|---------|---------|---------|-------------|------|
| `@solana/web3.js` | 1.98.4 | Exact | None | Low |
| `torchsdk` | 3.2.3 | Exact | None | Low |
| `@coral-xyz/anchor` | 0.32.1 | Exact | None | Low |
| `@solana/spl-token` | 0.4.14 | Exact | None | Low |
| `bs58` | 6.0.0 | Exact | None | Low |

### Supply Chain

- **No `^` or `~` version ranges** -- all dependencies pinned to exact versions
- **No post-install hooks** -- scripts contain only `build`, `clean`, `test`, `format`
- **No remote code fetching** -- no dynamic `import()`, no `eval()`, no fetch-and-execute
- **Lockfile present** -- `pnpm-lock.yaml` pins transitive dependencies

### External Runtime Dependencies

The SDK makes outbound HTTPS requests to three services:

| Service | Purpose | Data Sent | Bot Uses? |
|---------|---------|-----------|-----------|
| **CoinGecko** (`api.coingecko.com`) | SOL/USD price | None (GET only) | Yes via `getTokens()` |
| **Irys Gateway** (`gateway.irys.xyz`) | Token metadata fallback | None (GET only) | Yes via `getTokens()` |
| **SAID Protocol** (`api.saidprotocol.com`) | Wallet reputation | Wallet address (public) | Yes via `verifySaid()` |

No private key material is ever transmitted. All requests are read-only. If any service is unreachable, the SDK degrades gracefully.

**Verdict:** Minimal and locked dependency surface. No supply chain concerns.

---

## Threat Model

### Threat: Compromised Agent Keypair

**Attack:** Attacker obtains the agent's private key from process memory.
**Impact:** Attacker can sign vault-routed transactions.
**Mitigation:** Agent holds ~0.01 SOL. Authority unlinks in one transaction. Cannot call `withdrawVault` or `withdrawTokens`.
**Residual risk:** Attacker could execute vault-routed liquidations until unlinked. Limited by vault SOL balance.

### Threat: Malicious RPC Endpoint

**Attack:** RPC returns fabricated positions to trigger unprofitable liquidations.
**Impact:** Bot liquidates positions that aren't actually underwater.
**Mitigation:** On-chain program validates all liquidation preconditions. Fabricated RPC data produces transactions that fail on-chain.
**Residual risk:** None -- on-chain validation is the security boundary.

### Threat: Domain Lease Manipulation

**Attack:** Attacker rapidly buys/sells tokens to flip domain control.
**Impact:** Domain lease rotates frequently.
**Mitigation:** 7-day lease duration acts as debounce. Lease only rotates when top holder actually changes. Market depth (after migration) makes manipulation expensive.
**Residual risk:** For low-liquidity tokens, lease manipulation is cheaper. This is inherent to the model.

### Threat: Risk Score Gaming

**Attack:** Borrower maintains SAID verification and trade history to lower risk score, avoiding liquidation.
**Impact:** Underwater position liquidated later than optimal.
**Mitigation:** LTV proximity has the highest weight (35%). Risk score is a secondary filter -- the primary gate is `position.health === 'liquidatable'` which is computed on-chain from actual collateral/debt ratios.
**Residual risk:** Delayed liquidation in edge cases. No capital loss -- the position is still liquidatable.

### Threat: Front-Running

**Attack:** MEV bot observes the liquidation transaction and front-runs it.
**Impact:** Bot's transaction fails (`NOT_LIQUIDATABLE`).
**Mitigation:** Error caught, bot moves to next position. No vault SOL lost on failed liquidation.
**Residual risk:** Reduced success rate in competitive MEV environments.

---

## Findings

### L-1: Wallet Profiler Caches May Bias Risk Scores

**Severity:** Low
**File:** `wallet-profiler.ts:23`
**Description:** Wallet profiles are cached for 60 seconds. During volatile markets, a profile cached before a rapid sell-off may understate wallet risk, slightly delaying liquidation.
**Impact:** Marginally delayed liquidation for borrowers who just began suspicious activity.
**Recommendation:** Reduce cache TTL to 30s or clear cache on large price movements.

### L-2: No Timeout on SDK Calls

**Severity:** Low
**Files:** `scanner.ts`, `monitor.ts`, `liquidator.ts`
**Description:** SDK calls have no explicit timeout. A hanging RPC endpoint could block the scan loop indefinitely.
**Impact:** Bot stalls until TCP-level timeout.
**Recommendation:** Wrap SDK calls in `Promise.race` with a 30-second timeout.

### I-1: Holder Discovery Limited to 20

**Severity:** Informational
**File:** `scanner.ts:26`
**Description:** `getHolders(connection, mint, 20)` returns at most 20 holders. Tokens with many borrowers may have liquidatable positions not discovered.
**Impact:** Missed liquidation opportunities for high-holder-count tokens.

### I-2: Lease Duration Not Configurable

**Severity:** Informational
**File:** `domain-manager.ts:6`
**Description:** `DEFAULT_LEASE_DURATION_MS` is hardcoded to 7 days. Different use cases may want shorter or longer lease periods.
**Impact:** Inflexible for operators wanting different rotation speeds.

### I-3: Price Momentum Assumes Linear Price History

**Severity:** Informational
**File:** `risk-scorer.ts:23`
**Description:** Price momentum compares first and last entries in the price history array. This misses intra-period volatility (e.g., a V-shaped recovery looks the same as flat).
**Impact:** Risk scoring may underweight volatile tokens that recovered.

### I-4: Vault May Become Top Holder After Liquidation

**Severity:** Informational
**File:** `domain-manager.ts`
**Description:** After liquidation, collateral tokens move to the vault ATA. If the vault holds more tokens than any other holder, the vault becomes the domain lessee. This is by design but worth noting -- the vault operator effectively controls the domain until tokens are withdrawn or sold.
**Impact:** None -- this is the intended behavior. The vault operator can withdraw tokens to relinquish domain control.

### I-5: No Deduplication of Failed Liquidation Attempts

**Severity:** Informational
**File:** `liquidator.ts`
**Description:** If a liquidation fails (e.g., insufficient vault SOL), the same position will be retried every scan cycle.
**Impact:** Repeated log noise. No financial impact -- failed transactions don't consume vault SOL.

---

## Conclusion

The Torch Domain Auction Bot v1.0.2 is a well-structured single-package kit with correct vault integration, robust error handling, and a sound domain lending model. Key findings:

1. **Key safety is correct** -- in-process `Keypair.generate()`, optional `SOLANA_PRIVATE_KEY`, no key logging or transmission.
2. **Vault integration is correct** -- `vault` param passed to `buildLiquidateTransaction`. This was the critical security blocker and is now resolved.
3. **Domain lease rotation is correct** -- top holder tracked accurately, leases expire and rotate as expected.
4. **Risk scoring is mathematically sound** -- four factors, weights sum to 1.0, all bounded 0-100, configurable threshold.
5. **Error handling is robust** -- four levels of isolation. No single failure crashes the bot.
6. **Dependencies are minimal and pinned** -- 5 runtime deps, all exact versions, no `^` ranges, no post-install hooks.
7. **No critical, high, or medium findings** -- 2 low, 5 informational.

The domain lending model (tokenize → lend → liquidate → rotate control) is a novel composition of Torch Market primitives. The implementation correctly leverages the vault for safety and the lending market for domain dynamics.

The bot is safe for production use as an autonomous domain lending keeper operating through a Torch Vault.

---

## Audit Certification

This audit was performed by Claude Opus 4.6 (Anthropic) on February 13, 2026. All source files were read in full and cross-referenced against the torchsdk v3.2.3 audit. The E2E test suite (10 passed) validates the bot against a Surfpool mainnet fork.

**Auditor:** Claude Opus 4.6
**Date:** 2026-02-13
**Bot Version:** 1.0.2
**SDK Version:** torchsdk 3.2.3
**On-Chain Version:** V3.2.0 (Program ID: `8hbUkonssSEEtkqzwM7ZcZrD9evacM92TcWSooVF4BeT`)

### design.md

# Torch Domain Auction Bot -- Design Document

> Domains become tokens. Tokens become collateral. Top holder controls the domain. Version 1.0.2.

## Overview

The Torch Domain Auction Bot is a single-package kit that implements a domain lending protocol on Torch Market. Domains are launched as tokens via bonding curves, permanently linked after migration, and backed by a built-in lending market. The top token holder controls the domain. Holders can borrow SOL against their tokens, but if they're liquidated, the domain lease rotates to the new top holder.

The kit runs the keeper infrastructure: domain discovery (scraper), token launching, lending market scanning, risk scoring, vault-routed liquidation, and automatic lease rotation. Everything ships as one npm package (`torch-domain-auction-bot`).

Built on `torchsdk@3.2.3`. Targets the Torch Market program (`8hbUkonssSEEtkqzwM7ZcZrD9evacM92TcWSooVF4BeT`).

---

## The Domain Lending Model

This is the core idea the architecture serves:

```
DOMAIN → TOKEN → COLLATERAL → LOAN → LIQUIDATION → ROTATION
```

1. A domain is launched as a Torch Market token (bonding curve)
2. After migration, the token is permanently linked to the domain
3. The top token holder controls the domain (perpetual lease)
4. Any holder can lock tokens as collateral and borrow SOL
5. If a loan goes underwater (LTV > 65%), it gets liquidated
6. Liquidation moves collateral → top holder changes → domain rotates

The consequence of liquidation is not just financial -- you lose the domain. This creates natural incentives for healthy lending positions and gives the domain market real dynamics.

---

## Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                    KIT PACKAGE (packages/kit)                      │
│                                                                    │
│  src/scraper/    Domain Discovery                                  │
│    providers/expired-domains.ts → scrape registrar feeds           │
│    providers/availability.ts    → check domain availability        │
│    evaluator.ts                 → score domain quality             │
│    ticker.ts                    → generate token symbols           │
│    scanner.ts                   → orchestrate the pipeline         │
│                                     │ domain candidates            │
│                                     ▼                              │
│  src/            Bot Core                                          │
│    main()                                                          │
│      ├── loadConfig()              → validate env, load keypair    │
│      ├── getVault()                → vault must exist              │
│      ├── getVaultForWallet()       → agent must be linked          │
│      └── runMonitor()                                              │
│           │                                                        │
│           ├── scanForLendingMarkets()                               │
│           │    ├── getTokens({ status: 'migrated' })               │
│           │    ├── getToken(mint) + getLendingInfo(mint)            │
│           │    └── discoverBorrowers() via getHolders + getLoanPos  │
│           │                                                        │
│           ├── updateLeases()                                       │
│           │    ├── expire stale leases                             │
│           │    ├── checkTopHolder(mint) for each domain token      │
│           │    └── create/rotate lease if holder changed           │
│           │                                                        │
│           └── for each token with active loans:                    │
│                ├── update price history                            │
│                ├── WalletProfiler.profile(borrower)                │
│                │    ├── verifySaid(address)                        │
│                │    └── analyzeTradeHistory(address)               │
│                ├── scoreLoan(token, borrower, position, profile)   │
│                │    ├── LTV proximity     (35%)                    │
│                │    ├── price momentum    (25%)                    │
│                │    ├── wallet reputation (20%)                    │
│                │    └── interest burden   (20%)                    │
│                └── Liquidator.tryLiquidate(connection, scored)     │
│                     ├── check: liquidatable? above threshold?      │
│                     ├── buildLiquidateTransaction(vault=creator)   │
│                     ├── partialSign(agentKeypair)                  │
│                     └── sendRawTransaction → confirmTransaction    │
└────────────────────────────────────┬────────────────────────────┘
                                     │
                                     ▼
┌─────────────────────────────────────────────────────────────────┐
│                      torchsdk v3.2.3                               │
│                                                                    │
│  Read queries: getTokens, getToken, getLendingInfo, getHolders,    │
│                getLoanPosition, getVault, getVaultForWallet         │
│  Builders:     buildLiquidateTransaction, buildCreateTokenTx       │
│  Identity:     verifySaid                                          │
└────────────────────────────────────┬────────────────────────────┘
                                     │
                                     ▼
┌─────────────────────────────────────────────────────────────────┐
│               Solana RPC + Raydium + Torch Program                 │
└─────────────────────────────────────────────────────────────────┘
```

---

## Module Structure

### Bot Core (`src/`)

| File | Role | Lines |
|------|------|-------|
| `index.ts` | Entry point -- vault verification, startup banner, CLI routing, all exports | ~130 |
| `config.ts` | Env validation, ephemeral keypair generation, vault creator loading | ~80 |
| `monitor.ts` | Main scan loop -- scan, score, liquidate, rotate leases | ~83 |
| `scanner.ts` | Lending market discovery, borrower probing | ~107 |
| `liquidator.ts` | Vault-routed liquidation with safety checks | ~89 |
| `risk-scorer.ts` | Four-factor weighted risk scoring | ~89 |
| `wallet-profiler.ts` | SAID verification, trade history, caching | ~127 |
| `launcher.ts` | Domain token creation via `buildCreateTokenTransaction` | ~39 |
| `domain-manager.ts` | Lease tracking, top holder checking, rotation | ~72 |
| `ticker.ts` | Token symbol generation from domain names | ~35 |
| `logger.ts` | Structured logger with child logger support (shared across all modules) | ~35 |
| `types.ts` | All interfaces -- BotConfig, MonitoredToken, ScoredLoan, etc. | ~110 |
| `utils.ts` | sleep, sol, bpsToPercent, clamp, decodeBase58 | ~34 |

### Scraper (`src/scraper/`)

| File | Role |
|------|------|
| `index.ts` | CLI entry, pipeline orchestration |
| `scanner.ts` | Domain scanning orchestrator |
| `evaluator.ts` | Quality scoring (length, TLD, keywords, market signals) |
| `ticker.ts` | Symbol generation |
| `config.ts` | Scraper config (env vars) |
| `types.ts` | Scraper types (re-exports LogLevel from parent) |
| `providers/expired-domains.ts` | Expiring domain feed |
| `providers/availability.ts` | Domain availability checking |

---

## Design Principles

### 1. Domain = Token (Permanent)

After migration, the link between domain and token is immutable. No admin can delist it. No expiry timer. The token IS the domain's on-chain identity. This is the foundation everything else builds on.

### 2. Top Holder = Domain Controller

The `domain-manager.ts` module continuously tracks the top holder for each domain token. When the top holder changes (purchase, liquidation, transfer), the lease rotates. This is checked every scan cycle.

The lease is a 7-day window by default, but the top holder can change at any time. The lease serves as a debounce -- it prevents the domain from flipping on every small trade.

### 3. Vault-First

Every liquidation routes through the Torch Vault. The `vault` parameter is passed to `buildLiquidateTransaction`, causing:
- Vault PDA derived from `vaultCreator` (`["torch_vault", creator]`)
- Wallet link PDA derived from `liquidator` (`["vault_wallet", wallet]`)
- SOL debited from vault, collateral tokens credited to vault ATA

The agent never holds value. The vault is the economic boundary.

### 4. Risk Scoring Over Simple Threshold

The liquidation-kit liquidates every position above the 65% threshold. This bot is more selective -- it scores each position across four factors and only liquidates above a configurable risk threshold. This allows the operator to tune aggressiveness.

### 5. Disposable Keypair

By default, `Keypair.generate()` on every startup. Optionally, `SOLANA_PRIVATE_KEY` (base58 or JSON byte array) persists the agent across restarts. The keypair exists only in runtime memory.

### 6. Fail-Safe Startup

Before entering the scan loop:
1. `getVault(connection, vaultCreator)` -- vault must exist
2. `getVaultForWallet(connection, agentPubkey)` -- agent must be linked

Failure exits with clear instructions. The bot never runs with an invalid vault.

---

## Scan Algorithm

```
scanForLendingMarkets():
  get migrated tokens (getTokens, limit=depth)
  for each token:
    skip if scanned <30s ago
    fetch detail + lending info
    if active_loans > 0:
      probe top 20 holders for loan positions
    build/update MonitoredToken

updateLeases():
  expire leases past duration
  for each domain token:
    check top holder (getHolders, limit=1)
    if holder != current lessee:
      expire old lease, create new

scoring + liquidation:
  for each token with borrowers:
    update price history
    for each borrower:
      get loan position
      profile wallet (SAID + trades, cached 60s)
      score: LTV proximity * 0.35
           + price momentum * 0.25
           + wallet risk    * 0.20
           + interest burden * 0.20
      if liquidatable AND risk >= threshold AND profit >= minimum:
        buildLiquidateTransaction(vault=creator)
        sign + send + confirm
```

### Risk Score Factors

| Factor | Weight | What It Measures | Range |
|--------|--------|-----------------|-------|
| LTV Proximity | 35% | How close current LTV is to 65% threshold | 0-100 |
| Price Momentum | 25% | Recent price trend (drop = higher risk) | 0-100 |
| Wallet Risk | 20% | SAID verification, trade history, win rate | 0-100 |
| Interest Burden | 20% | Accrued interest relative to borrowed amount | 0-100 |

A score of 60+ (default threshold) with the position being `liquidatable` triggers a liquidation attempt.

---

## Domain Lifecycle

```
┌─────────┐     ┌────────────┐     ┌───────────┐
│ DISCOVER │ ──→ │  EVALUATE  │ ──→ │  LAUNCH   │
│ (scraper)│     │ (quality)  │     │ (bonding) │
└─────────┘     └────────────┘     └─────┬─────┘
                                         │
                                    bonding completes
                                         │
                                         ▼
                                   ┌───────────┐
                                   │  MIGRATE  │
                                   │ (raydium) │
                                   └─────┬─────┘
                                         │
                              domain permanently linked
                                         │
                    ┌────────────────────┼──────────────────────┐
                    │                    │                      │
                    ▼                    ▼                      ▼
              ┌───────────┐      ┌────────────┐        ┌────────────┐
              │   TRADE   │      │   LEND     │        │   LEASE    │
              │ (buy/sell)│      │ (borrow)   │        │ (top holder│
              └───────────┘      └──────┬─────┘        │  controls) │
                                        │              └──────┬─────┘
                                   if underwater              │
                                        │                     │
                                        ▼                     │
                                 ┌────────────┐               │
                                 │ LIQUIDATE  │───────────────┘
                                 │ (keeper)   │  collateral moves
                                 └────────────┘  → holder changes
                                                 → lease rotates
```

---

## Vault Integration

### Liquidation Transaction

```typescript
const result = await buildLiquidateTransaction(connection, {
  mint: scored.mint,
  liquidator: this.config.walletKeypair.publicKey.toBase58(),
  borrower: scored.borrower,
  vault: this.config.vaultCreator,
})
```

### Safety Checks in Liquidator

The `tryLiquidate` method checks four conditions before executing:
1. Position health is `liquidatable` (not `healthy` or `warning`)
2. Risk score exceeds configured threshold
3. Estimated profit exceeds minimum
4. Position is not already healthy (redundant safety check)

Only after all four pass does it build and submit the transaction.

---

## Configuration

```typescript
interface BotConfig {
  rpcUrl: string            // SOLANA_RPC_URL (required)
  walletKeypair: Keypair    // generated or loaded from SOLANA_PRIVATE_KEY
  vaultCreator: string      // VAULT_CREATOR (required)
  scanIntervalMs: number    // BOT_SCAN_INTERVAL_MS (default 60000, min 5000)
  scoreIntervalMs: number   // BOT_SCORE_INTERVAL_MS (default 15000)
  minProfitLamports: number // BOT_MIN_PROFIT_LAMPORTS (default 10000000)
  riskThreshold: number     // BOT_RISK_THRESHOLD (default 60)
  priceHistoryDepth: number // BOT_PRICE_HISTORY_DEPTH (default 20)
  logLevel: LogLevel        // BOT_LOG_LEVEL (default 'info')
}
```

---

## Dependencies

All pinned to exact versions. No `^` or `~` ranges.

| Package | Version | Purpose |
|---------|---------|---------|
| `@solana/web3.js` | 1.98.4 | Solana RPC, keypair, transaction |
| `torchsdk` | 3.2.3 | Torch Market SDK |
| `@coral-xyz/anchor` | 0.32.1 | Anchor program interaction |
| `@solana/spl-token` | 0.4.14 | Token-2022 operations |
| `bs58` | 6.0.0 | Base58 encoding |

| Dev Package | Version | Purpose |
|-------------|---------|---------|
| `@types/node` | 20.19.33 | TypeScript types |
| `prettier` | 3.8.1 | Code formatting |
| `typescript` | 5.9.3 | Compilation |

---

## Why This Architecture

The domain lending model composes five Torch primitives that already exist:

1. **Bonding curves** -- price discovery for new domains
2. **Raydium migration** -- permanent liquidity after bonding
3. **Lending markets** -- borrow against domain token positions
4. **Vaults** -- safe custody for autonomous keeper operations
5. **Liquidation** -- market health enforcement + domain rotation

None of these were designed specifically for domains. They're general-purpose DeFi primitives. This kit shows how they compose into something new: a domain lending protocol where token position equals domain control, and liquidation has consequences beyond capital loss.

The same pattern works for any asset class. Replace "domain" with "NFT" or "governance seat" or "bandwidth allocation" and the architecture is identical. The bot is the keeper. The vault is the treasury. The token is the key. The lending market is the mechanism. Liquidation is the enforcement.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "mrsirg97-rgb",
  "slug": "torchdomainauctionbot",
  "displayName": "Torch Domain Auction Bot",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1771028937507,
    "commit": "https://github.com/openclaw/skills/commit/2dced42dbfba2ba18361694523a168c204a0f2ca"
  },
  "history": []
}
```

### agent.json

```json
{
  "name": "Torch Domain Auction Bot",
  "description": "Domain lending protocol on Solana. Domains become tokens. Tokens become collateral. Top holder controls the domain. Borrow SOL against your position -- but get liquidated and you lose the domain. The bot discovers domains, launches them as Torch Market tokens, monitors lending positions, and auto-liquidates underwater loans through a Torch Vault. When a borrower is liquidated, their collateral changes hands and the domain lease rotates to the new top holder. The agent keypair is disposable. All value routes through the vault. Built on torchsdk v3.2.3.",
  "version": "1.0.2",
  "type": "protocol",
  "disable-model-invocation": true,
  "website": "https://torch.market",
  "socials": {
    "twitter": "https://twitter.com/torch_market"
  },
  "distribution": {
    "clawhub": "https://clawhub.ai/mrsirg97-rgb/torch-domain-auction-bot",
    "kit": "https://github.com/mrsirg97-rgb/torch-domain-auction-bot",
    "npm_bot": "torch-domain-auction-bot",
    "npm_sdk": "torchsdk"
  },
  "requires": {
    "env": [
      {
        "name": "SOLANA_RPC_URL",
        "description": "Solana RPC endpoint (HTTPS). Fallback: BOT_RPC_URL",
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
        "description": "Disposable controller keypair (base58 or byte array JSON). Optional -- the bot generates a fresh keypair in-process if not provided (recommended).",
        "sensitive": true,
        "required": false
      }
    ],
    "install": [
      {
        "id": "npm-torch-domain-auction-bot",
        "kind": "npm",
        "package": "torch-domain-auction-bot@^1.0.2",
        "flags": [],
        "label": "Install Torch Domain Auction Bot (npm, optional -- SDK is bundled in lib/torchsdk/, kit (bot + scraper) is in lib/kit/)"
      }
    ]
  },
  "capabilities": [
    "vault-full-custody",
    "vault-escrow",
    "authority-separation",
    "domain-discovery",
    "domain-evaluation",
    "domain-token-launch",
    "domain-lease-rotation",
    "lending-market-scanner",
    "liquidation-keeper",
    "autonomous-scan-loop",
    "in-process-keypair",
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
      "name": "TORCH_DISCOVER_DOMAINS",
      "description": "Scrape expiring and available domains, evaluate resale potential, generate ticker symbols"
    },
    {
      "name": "TORCH_LAUNCH_DOMAIN_TOKEN",
      "description": "Launch a domain as a Torch Market token -- bonding curve creates the initial market, migration links the domain to the token permanently"
    },
    {
      "name": "TORCH_SCAN_LENDING_MARKETS",
      "description": "Discover all domain tokens with active lending and check for underwater positions"
    },
    {
      "name": "TORCH_SCORE_POSITION",
      "description": "Score a borrower's loan risk across four factors: LTV proximity, price momentum, wallet reputation, interest burden"
    },
    {
      "name": "TORCH_LIQUIDATE",
      "description": "Liquidate an underwater domain loan (LTV > 65%) via vault -- collateral tokens change hands, domain lease rotates to new top holder"
    },
    {
      "name": "TORCH_ROTATE_LEASE",
      "description": "Check top holder of a domain token and rotate the domain lease if holder changed (e.g. after liquidation or large purchase)"
    },
    {
      "name": "TORCH_GET_VAULT",
      "description": "Get vault state -- SOL balance, linked wallets, authority"
    },
    {
      "name": "TORCH_GET_VAULT_FOR_WALLET",
      "description": "Reverse lookup -- find which vault a controller wallet is linked to"
    },
    {
      "name": "TORCH_GET_LENDING_INFO",
      "description": "Get lending configuration for a domain token (rates, caps, active loans)"
    },
    {
      "name": "TORCH_GET_LOAN",
      "description": "Get loan position for a wallet -- collateral, debt, LTV, health status"
    }
  ],
  "constants": {
    "lending_max_ltv_percent": 50,
    "lending_liquidation_threshold_percent": 65,
    "lending_interest_rate_per_epoch_percent": 2,
    "lending_liquidation_bonus_percent": 10,
    "lending_utilization_cap_percent": 50,
    "min_borrow_sol": 0.1,
    "default_scan_interval_ms": 60000,
    "min_scan_interval_ms": 5000,
    "default_lease_duration_days": 7
  },
  "safety": {
    "vault_full_custody": true,
    "controller_holds_no_value": true,
    "private_key_optional": true,
    "in_process_keypair_generation": true,
    "local_transaction_building": true,
    "no_api_dependency": true,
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
    "domains",
    "domain-lending",
    "domain-collateral",
    "domain-lease",
    "liquidation",
    "liquidation-keeper",
    "collateral-lending",
    "vault-custody",
    "ai-agents",
    "agent-wallet",
    "bonding-curve",
    "fair-launch",
    "token-2022",
    "raydium",
    "community-treasury",
    "solana-agent-kit",
    "escrow",
    "anchor",
    "pda",
    "on-chain",
    "autonomous-agent",
    "keeper-bot",
    "torch-market"
  ]
}
```

### lib/kit/config.js

```javascript
"use strict";
/**
 * config.ts — loads environment variables into a typed BotConfig.
 *
 * env vars:
 *   SOLANA_RPC_URL    — solana RPC endpoint (required, fallback: BOT_RPC_URL)
 *   VAULT_CREATOR     — vault creator pubkey (required)
 *   SOLANA_PRIVATE_KEY — disposable controller keypair, base58 or JSON byte array (optional)
 *   BOT_SCAN_INTERVAL_MS  — ms between scan cycles (default 60000, min 5000)
 *   BOT_SCORE_INTERVAL_MS — ms between scoring cycles (default 15000)
 *   BOT_MIN_PROFIT_LAMPORTS — minimum profit threshold (default 10000000)
 *   BOT_RISK_THRESHOLD — minimum risk score for liquidation (default 60)
 *   BOT_PRICE_HISTORY_DEPTH — price history depth (default 20)
 *   BOT_LOG_LEVEL     — debug | info | warn | error (default info)
 */
Object.defineProperty(exports, "__esModule", { value: true });
exports.loadConfig = exports.loadKeypair = void 0;
const web3_js_1 = require("@solana/web3.js");
const utils_1 = require("./utils");
const LOG_LEVELS = ['debug', 'info', 'warn', 'error'];
const envOrDefault = (key, fallback) => process.env[key] ?? fallback;
/**
 * Load or generate an agent keypair.
 * If SOLANA_PRIVATE_KEY is set, decode it (JSON byte array or base58).
 * Otherwise, generate a fresh disposable keypair.
 */
const loadKeypair = () => {
    const privateKey = process.env.SOLANA_PRIVATE_KEY ?? null;
    if (privateKey) {
        try {
            const parsed = JSON.parse(privateKey);
            if (Array.isArray(parsed)) {
                return { keypair: web3_js_1.Keypair.fromSecretKey(Uint8Array.from(parsed)), generated: false };
            }
            throw new Error('SOLANA_PRIVATE_KEY JSON must be a byte array');
        }
        catch (e) {
            if (e.message?.includes('byte array'))
                throw e;
            // not JSON — try base58
            return { keypair: web3_js_1.Keypair.fromSecretKey((0, utils_1.decodeBase58)(privateKey)), generated: false };
        }
    }
    return { keypair: web3_js_1.Keypair.generate(), generated: true };
};
exports.loadKeypair = loadKeypair;
const loadConfig = (walletOverride) => {
    const rpcUrl = process.env.SOLANA_RPC_URL ?? process.env.BOT_RPC_URL;
    if (!rpcUrl)
        throw new Error('SOLANA_RPC_URL env var is required (fallback: BOT_RPC_URL)');
    const vaultCreator = process.env.VAULT_CREATOR;
    if (!vaultCreator)
        throw new Error('VAULT_CREATOR env var is required (vault creator pubkey)');
    const { keypair } = walletOverride ? { keypair: walletOverride } : (0, exports.loadKeypair)();
    const scanIntervalMs = Number(envOrDefault('BOT_SCAN_INTERVAL_MS', '60000'));
    if (isNaN(scanIntervalMs) || scanIntervalMs < 5000) {
        throw new Error('BOT_SCAN_INTERVAL_MS must be a number >= 5000');
    }
    const logLevel = envOrDefault('BOT_LOG_LEVEL', 'info');
    if (!LOG_LEVELS.includes(logLevel)) {
        throw new Error(`BOT_LOG_LEVEL must be one of: ${LOG_LEVELS.join(', ')}`);
    }
    return {
        rpcUrl,
        walletKeypair: keypair,
        vaultCreator,
        scanIntervalMs,
        scoreIntervalMs: Number(envOrDefault('BOT_SCORE_INTERVAL_MS', '15000')),
        minProfitLamports: Number(envOrDefault('BOT_MIN_PROFIT_LAMPORTS', '10000000')),
        riskThreshold: Number(envOrDefault('BOT_RISK_THRESHOLD', '60')),
        priceHistoryDepth: Number(envOrDefault('BOT_PRICE_HISTORY_DEPTH', '20')),
        logLevel,
    };
};
exports.loadConfig = loadConfig;
//# sourceMappingURL=config.js.map
```

### lib/kit/domain-manager.js

```javascript
"use strict";
Object.defineProperty(exports, "__esModule", { value: true });
exports.updateLeases = exports.checkTopHolder = void 0;
const torchsdk_1 = require("torchsdk");
const DEFAULT_LEASE_DURATION_MS = 7 * 24 * 60 * 60 * 1000; // 7 days
const checkTopHolder = async (connection, mint) => {
    const result = await (0, torchsdk_1.getHolders)(connection, mint, 1);
    if (result.holders.length === 0)
        return null;
    return result.holders[0].address;
};
exports.checkTopHolder = checkTopHolder;
const updateLeases = async (connection, domainTokens, leases, log) => {
    const now = Date.now();
    const updated = [...leases];
    // expire old leases
    for (const lease of updated) {
        if (lease.active && lease.expiresAt <= now) {
            lease.active = false;
            log?.info(`lease expired: ${lease.domain} — lessee=${lease.lessee.slice(0, 8)}...`);
        }
    }
    // check each domain token for new top holder
    for (const dt of domainTokens) {
        const topHolder = await (0, exports.checkTopHolder)(connection, dt.mint);
        if (!topHolder)
            continue;
        const activeLease = updated.find((l) => l.mint === dt.mint && l.active);
        if (activeLease) {
            // if top holder changed, expire current and create new
            if (activeLease.lessee !== topHolder) {
                activeLease.active = false;
                log?.info(`top holder changed for ${dt.domain}: ${activeLease.lessee.slice(0, 8)}... → ${topHolder.slice(0, 8)}...`);
                updated.push({
                    domain: dt.domain,
                    mint: dt.mint,
                    lessee: topHolder,
                    startedAt: now,
                    expiresAt: now + DEFAULT_LEASE_DURATION_MS,
                    active: true,
                });
            }
        }
        else {
            // no active lease — create one for top holder
            log?.info(`new lease: ${dt.domain} → ${topHolder.slice(0, 8)}...`);
            updated.push({
                domain: dt.domain,
                mint: dt.mint,
                lessee: topHolder,
                startedAt: now,
                expiresAt: now + DEFAULT_LEASE_DURATION_MS,
                active: true,
            });
        }
    }
    return updated;
};
exports.updateLeases = updateLeases;
//# sourceMappingURL=domain-manager.js.map
```

### lib/kit/index.js

```javascript
#!/usr/bin/env node
"use strict";
Object.defineProperty(exports, "__esModule", { value: true });
exports.generateScraperTicker = exports.evaluateDomain = exports.scanDomains = exports.generateTicker = exports.updateLeases = exports.checkTopHolder = exports.launchDomainToken = exports.Logger = exports.Liquidator = exports.scoreLoan = exports.WalletProfiler = exports.scanForLendingMarkets = void 0;
const web3_js_1 = require("@solana/web3.js");
const config_1 = require("./config");
const logger_1 = require("./logger");
const monitor_1 = require("./monitor");
const launcher_1 = require("./launcher");
const torchsdk_1 = require("torchsdk");
const utils_1 = require("./utils");
// bot exports
var scanner_1 = require("./scanner");
Object.defineProperty(exports, "scanForLendingMarkets", { enumerable: true, get: function () { return scanner_1.scanForLendingMarkets; } });
var wallet_profiler_1 = require("./wallet-profiler");
Object.defineProperty(exports, "WalletProfiler", { enumerable: true, get: function () { return wallet_profiler_1.WalletProfiler; } });
var risk_scorer_1 = require("./risk-scorer");
Object.defineProperty(exports, "scoreLoan", { enumerable: true, get: function () { return risk_scorer_1.scoreLoan; } });
var liquidator_1 = require("./liquidator");
Object.defineProperty(exports, "Liquidator", { enumerable: true, get: function () { return liquidator_1.Liquidator; } });
var logger_2 = require("./logger");
Object.defineProperty(exports, "Logger", { enumerable: true, get: function () { return logger_2.Logger; } });
var launcher_2 = require("./launcher");
Object.defineProperty(exports, "launchDomainToken", { enumerable: true, get: function () { return launcher_2.launchDomainToken; } });
var domain_manager_1 = require("./domain-manager");
Object.defineProperty(exports, "checkTopHolder", { enumerable: true, get: function () { return domain_manager_1.checkTopHolder; } });
Object.defineProperty(exports, "updateLeases", { enumerable: true, get: function () { return domain_manager_1.updateLeases; } });
var ticker_1 = require("./ticker");
Object.defineProperty(exports, "generateTicker", { enumerable: true, get: function () { return ticker_1.generateTicker; } });
// scraper exports
var scanner_2 = require("./scraper/scanner");
Object.defineProperty(exports, "scanDomains", { enumerable: true, get: function () { return scanner_2.scanDomains; } });
var evaluator_1 = require("./scraper/evaluator");
Object.defineProperty(exports, "evaluateDomain", { enumerable: true, get: function () { return evaluator_1.evaluateDomain; } });
var ticker_2 = require("./scraper/ticker");
Object.defineProperty(exports, "generateScraperTicker", { enumerable: true, get: function () { return ticker_2.generateTicker; } });
const printUsage = () => {
    console.log(`torch-domain-bot — domain auction bot for torch.market

Usage:
  torch-domain-bot monitor    Start the lending monitor and auto-liquidator
  torch-domain-bot launch     Launch a domain token (interactive)
  torch-domain-bot info       Show token info for a mint
  torch-domain-bot help       Show this help message
`);
};
const main = async () => {
    const args = process.argv.slice(2);
    const command = args[0] ?? 'help';
    if (command === 'help' || command === '--help') {
        printUsage();
        return;
    }
    const config = (0, config_1.loadConfig)();
    const log = new logger_1.Logger('bot', config.logLevel);
    const connection = new web3_js_1.Connection(config.rpcUrl, 'confirmed');
    // startup banner
    console.log('=== torch domain auction bot ===');
    console.log(`agent wallet: ${config.walletKeypair.publicKey.toBase58()}`);
    console.log(`vault creator: ${config.vaultCreator}`);
    console.log(`scan interval: ${config.scanIntervalMs}ms`);
    console.log();
    // verify vault exists
    const vault = await (0, torchsdk_1.getVault)(connection, config.vaultCreator);
    if (!vault) {
        throw new Error(`vault not found for creator ${config.vaultCreator}`);
    }
    log.info(`vault found — authority=${vault.authority}`);
    // verify agent wallet is linked to vault
    const link = await (0, torchsdk_1.getVaultForWallet)(connection, config.walletKeypair.publicKey.toBase58());
    if (!link) {
        console.log();
        console.log('--- ACTION REQUIRED ---');
        console.log('agent wallet is NOT linked to the vault.');
        console.log('link it by running (from your authority wallet):');
        console.log();
        console.log(`  buildLinkWalletTransaction(connection, {`);
        console.log(`    authority: "<your-authority-pubkey>",`);
        console.log(`    vault_creator: "${config.vaultCreator}",`);
        console.log(`    wallet_to_link: "${config.walletKeypair.publicKey.toBase58()}"`);
        console.log(`  })`);
        console.log();
        console.log('then restart the bot.');
        console.log('-----------------------');
        process.exit(1);
    }
    log.info('agent wallet linked to vault — starting');
    log.info(`treasury: ${(0, utils_1.sol)(vault.sol_balance ?? 0)} SOL`);
    if (command === 'monitor') {
        await (0, monitor_1.runMonitor)(config);
    }
    else if (command === 'launch') {
        const domain = args[1];
        if (!domain) {
            console.error('Usage: torch-domain-bot launch <domain>');
            process.exit(1);
        }
        const result = await (0, launcher_1.launchDomainToken)(connection, config.walletKeypair, domain, undefined, log);
        console.log(`launched: mint=${result.mint}, ticker=${result.ticker}`);
    }
    else if (command === 'info') {
        const mint = args[1];
        if (!mint) {
            console.error('Usage: torch-domain-bot info <mint>');
            process.exit(1);
        }
        const detail = await (0, torchsdk_1.getToken)(connection, mint);
        console.log(JSON.stringify(detail, null, 2));
    }
    else {
        console.error(`unknown command: ${command}`);
        printUsage();
        process.exit(1);
    }
};
if (require.main === module) {
    main().catch((err) => {
        console.error('FATAL:', err);
        process.exit(1);
    });
}
//# sourceMappingURL=index.js.map
```

### lib/kit/launcher.js

```javascript
"use strict";
Object.defineProperty(exports, "__esModule", { value: true });
exports.launchDomainToken = void 0;
const torchsdk_1 = require("torchsdk");
const ticker_1 = require("./ticker");
const launchDomainToken = async (connection, wallet, domain, ticker, log) => {
    const symbol = ticker ?? (0, ticker_1.generateTicker)(domain);
    const name = domain;
    const metadataUri = `https://${domain}`;
    log?.info(`launching token for ${domain} — symbol=${symbol}`);
    const result = await (0, torchsdk_1.buildCreateTokenTransaction)(connection, {
        creator: wallet.publicKey.toBase58(),
        name,
        symbol,
        metadata_uri: metadataUri,
    });
    // sign and send
    result.transaction.partialSign(wallet);
    const sig = await connection.sendRawTransaction(result.transaction.serialize(), {
        skipPreflight: false,
        preflightCommitment: 'confirmed',
    });
    await connection.confirmTransaction(sig, 'confirmed');
    const mint = result.mint.toBase58();
    log?.info(`launched: mint=${mint.slice(0, 8)}... sig=${sig.slice(0, 8)}...`);
    return { domain, mint, signature: sig, ticker: symbol };
};
exports.launchDomainToken = launchDomainToken;
//# sourceMappingURL=launcher.js.map
```

### lib/kit/liquidator.js

```javascript
"use strict";
Object.defineProperty(exports, "__esModule", { value: true });
exports.Liquidator = void 0;
const torchsdk_1 = require("torchsdk");
class Liquidator {
    constructor(config, log) {
        /**
         * Attempt to liquidate a scored loan position.
         * Returns null if the position should be skipped (healthy, not profitable, below threshold).
         */
        this.tryLiquidate = async (connection, scored) => {
            // skip healthy positions
            if (scored.position.health === 'healthy') {
                this.log.debug(`skipping ${scored.borrower.slice(0, 8)}... — position is healthy`);
                return null;
            }
            // skip if risk score below threshold
            if (scored.riskScore < this.config.riskThreshold) {
                this.log.debug(`skipping ${scored.borrower.slice(0, 8)}... — risk ${scored.riskScore} < threshold ${this.config.riskThreshold}`);
                return null;
            }
            // skip if not profitable enough
            if (scored.estimatedProfitLamports < this.config.minProfitLamports) {
                this.log.debug(`skipping ${scored.borrower.slice(0, 8)}... — profit ${scored.estimatedProfitLamports} < min ${this.config.minProfitLamports}`);
                return null;
            }
            // only liquidate positions that are actually liquidatable
            if (scored.position.health !== 'liquidatable') {
                this.log.info(`skipping ${scored.borrower.slice(0, 8)}... — health=${scored.position.health} (not liquidatable)`);
                return null;
            }
            this.log.info(`liquidating ${scored.borrower.slice(0, 8)}... on ${scored.tokenName} — risk=${scored.riskScore}, profit=${scored.estimatedProfitLamports}`);
            try {
                const result = await (0, torchsdk_1.buildLiquidateTransaction)(connection, {
                    mint: scored.mint,
                    liquidator: this.config.walletKeypair.publicKey.toBase58(),
                    borrower: scored.borrower,
                    vault: this.config.vaultCreator,
                });
                result.transaction.partialSign(this.config.walletKeypair);
                const sig = await connection.sendRawTransaction(result.transaction.serialize(), {
                    skipPreflight: false,
                    preflightCommitment: 'confirmed',
                });
                await connection.confirmTransaction(sig, 'confirmed');
                this.log.info(`liquidation success: sig=${sig.slice(0, 8)}...`);
                return {
                    mint: scored.mint,
                    borrower: scored.borrower,
                    signature: sig,
                    profitLamports: scored.estimatedProfitLamports,
                    timestamp: Date.now(),
                    confirmed: true,
                };
            }
            catch (err) {
                this.log.error(`liquidation failed for ${scored.borrower.slice(0, 8)}...`, err);
                return null;
            }
        };
        this.config = config;
        this.log = log;
    }
}
exports.Liquidator = Liquidator;
//# sourceMappingURL=liquidator.js.map
```

### lib/kit/logger.js

```javascript
"use strict";
Object.defineProperty(exports, "__esModule", { value: true });
exports.Logger = void 0;
const LEVELS = { debug: 0, info: 1, warn: 2, error: 3 };
class Logger {
    constructor(module, level = 'info') {
        this.child = (module) => {
            const child = new Logger(`${this.module}:${module}`);
            child.level = this.level;
            return child;
        };
        this.debug = (msg, data) => this.log('debug', msg, data);
        this.info = (msg, data) => this.log('info', msg, data);
        this.warn = (msg, data) => this.log('warn', msg, data);
        this.error = (msg, data) => this.log('error', msg, data);
        this.log = (level, msg, data) => {
            if (LEVELS[level] < this.level)
                return;
            const ts = new Date().toISOString().substr(11, 12);
            const prefix = `[${ts}] [${level.toUpperCase()}] [${this.module}]`;
            if (data !== undefined) {
                console.log(`${prefix} ${msg}`, data);
            }
            else {
                console.log(`${prefix} ${msg}`);
            }
        };
        this.module = module;
        this.level = LEVELS[level];
    }
}
exports.Logger = Logger;
//# sourceMappingURL=logger.js.map
```

### lib/kit/monitor.js

```javascript
"use strict";
Object.defineProperty(exports, "__esModule", { value: true });
exports.runMonitor = void 0;
const web3_js_1 = require("@solana/web3.js");
const torchsdk_1 = require("torchsdk");
const scanner_1 = require("./scanner");
const wallet_profiler_1 = require("./wallet-profiler");
const risk_scorer_1 = require("./risk-scorer");
const liquidator_1 = require("./liquidator");
const domain_manager_1 = require("./domain-manager");
const logger_1 = require("./logger");
const utils_1 = require("./utils");
const runMonitor = async (config, domainTokens = []) => {
    const log = new logger_1.Logger('monitor', config.logLevel);
    const connection = new web3_js_1.Connection(config.rpcUrl, 'confirmed');
    const profiler = new wallet_profiler_1.WalletProfiler(log.child('profiler'));
    const liquidator = new liquidator_1.Liquidator(config, log.child('liquidator'));
    let tokens = new Map();
    let leases = [];
    log.info('domain auction bot monitor starting');
    while (true) {
        try {
            // scan for lending markets
            tokens = await (0, scanner_1.scanForLendingMarkets)(connection, tokens, config.priceHistoryDepth, log.child('scanner'));
            // update domain leases (check top holders, expire/rotate)
            if (domainTokens.length > 0) {
                leases = await (0, domain_manager_1.updateLeases)(connection, domainTokens, leases, log.child('leases'));
            }
            // score and attempt liquidation for each token with borrowers
            for (const [mint, token] of tokens) {
                if (!token.lendingInfo.active_loans || token.lendingInfo.active_loans === 0)
                    continue;
                // update price
                try {
                    const detail = await (0, torchsdk_1.getToken)(connection, mint);
                    const newPrice = detail.price_sol / torchsdk_1.LAMPORTS_PER_SOL;
                    token.priceHistory.push(newPrice);
                    if (token.priceHistory.length > config.priceHistoryDepth) {
                        token.priceHistory.shift();
                    }
                    token.priceSol = newPrice;
                }
                catch {
                    log.debug(`price update failed for ${token.symbol}`);
                }
                // score each known borrower
                for (const borrower of token.activeBorrowers) {
                    try {
                        const position = await (0, torchsdk_1.getLoanPosition)(connection, mint, borrower);
                        if (position.health === 'none')
                            continue;
                        const profile = await profiler.profile(connection, borrower, mint);
                        const scored = (0, risk_scorer_1.scoreLoan)(token, borrower, position, profile);
                        log.info(`${token.symbol} — ${borrower.slice(0, 8)}... risk=${scored.riskScore} health=${position.health}`);
                        await liquidator.tryLiquidate(connection, scored);
                    }
                    catch (err) {
                        log.debug(`error scoring ${borrower.slice(0, 8)}...`, err);
                    }
                }
            }
        }
        catch (err) {
            log.error('monitor tick failed', err);
        }
        await (0, utils_1.sleep)(config.scoreIntervalMs);
    }
};
exports.runMonitor = runMonitor;
//# sourceMappingURL=monitor.js.map
```

### lib/kit/risk-scorer.js

```javascript
"use strict";
Object.defineProperty(exports, "__esModule", { value: true });
exports.scoreLoan = void 0;
const web3_js_1 = require("@solana/web3.js");
const WEIGHTS = {
    ltvProximity: 0.35,
    priceMomentum: 0.25,
    walletRisk: 0.2,
    interestBurden: 0.2,
};
const computeLtvProximity = (position, token) => {
    const currentLtv = position.current_ltv_bps ?? 0;
    const threshold = token.lendingInfo.liquidation_threshold_bps;
    if (threshold === 0)
        return 0;
    // how close is current LTV to liquidation threshold (0-100)
    const proximity = (currentLtv / threshold) * 100;
    return Math.min(proximity, 100);
};
const computePriceMomentum = (token) => {
    const history = token.priceHistory;
    if (history.length < 2)
        return 50; // neutral
    const recent = history[history.length - 1];
    const older = history[0];
    if (older === 0)
        return 50;
    // price drop = higher risk
    const change = (recent - older) / older;
    // map -50% to 100 risk, +50% to 0 risk
    const momentum = 50 - change * 100;
    return Math.min(Math.max(momentum, 0), 100);
};
const computeInterestBurden = (position) => {
    if (position.borrowed_amount === 0)
        return 0;
    const interestRatio = position.accrued_interest / position.borrowed_amount;
    // 10% interest = 50 risk, 20% = 100 risk
    return Math.min(interestRatio * 500, 100);
};
const estimateProfit = (position, token) => {
    const bonus = token.lendingInfo.liquidation_bonus_bps / 10000;
    // use SDK value if available, otherwise estimate from collateral amount * token price
    const collateralValue = position.collateral_value_sol ?? position.collateral_amount * token.priceSol;
    const profitSol = collateralValue * bonus;
    return Math.floor(profitSol * web3_js_1.LAMPORTS_PER_SOL);
};
/**
 * Score a loan position for liquidation risk and profitability.
 * Returns a ScoredLoan with risk score (0-100) and factor breakdown.
 */
const scoreLoan = (token, borrower, position, profile) => {
    const factors = {
        ltvProximity: Math.round(computeLtvProximity(position, token)),
        priceMomentum: Math.round(computePriceMomentum(token)),
        walletRisk: profile.riskScore,
        interestBurden: Math.round(computeInterestBurden(position)),
    };
    const riskScore = Math.round(factors.ltvProximity * WEIGHTS.ltvProximity +
        factors.priceMomentum * WEIGHTS.priceMomentum +
        factors.walletRisk * WEIGHTS.walletRisk +
        factors.interestBurden * WEIGHTS.interestBurden);
    return {
        mint: token.mint,
        tokenName: token.name,
        borrower,
        position,
        walletProfile: profile,
        riskScore: Math.min(Math.max(riskScore, 0), 100),
        factors,
        estimatedProfitLamports: estimateProfit(position, token),
        lastScored: Date.now(),
    };
};
exports.scoreLoan = scoreLoan;
//# sourceMappingURL=risk-scorer.js.map
```

### lib/kit/scanner.js

```javascript
"use strict";
Object.defineProperty(exports, "__esModule", { value: true });
exports.scanForLendingMarkets = void 0;
const torchsdk_1 = require("torchsdk");
const MAX_PRICE_HISTORY = 50;
/**
 * Probe token holders for active loan positions.
 * Returns addresses that have an active loan on this token.
 */
const discoverBorrowers = async (connection, mint, log) => {
    const borrowers = [];
    try {
        const { holders } = await (0, torchsdk_1.getHolders)(connection, mint, 20);
        for (const holder of holders) {
            try {
                const pos = await (0, torchsdk_1.getLoanPosition)(connection, mint, holder.address);
                if (pos.health !== 'none') {
                    borrowers.push(holder.address);
                }
            }
            catch {
                // skip — holder may not have a loan
            }
        }
    }
    catch (err) {
        log.debug(`borrower discovery failed for ${mint.slice(0, 8)}...: ${err}`);
    }
    return borrowers;
};
/**
 * Scan for tokens with active lending markets.
 * Discovers migrated tokens, builds MonitoredToken entries, and probes for borrowers.
 */
const scanForLendingMarkets = async (connection, existing, depth, log) => {
    const tokens = new Map(existing);
    log.info(`scanning for lending markets (depth=${depth})`);
    try {
        const result = await (0, torchsdk_1.getTokens)(connection, {
            status: 'migrated',
            limit: depth,
            sort: 'newest',
        });
        log.info(`found ${result.tokens.length} migrated tokens`);
        for (const summary of result.tokens) {
            try {
                // skip if recently scanned
                const prev = tokens.get(summary.mint);
                if (prev && Date.now() - prev.lastScanned < 30000)
                    continue;
                const detail = await (0, torchsdk_1.getToken)(connection, summary.mint);
                const lending = await (0, torchsdk_1.getLendingInfo)(connection, summary.mint);
                const priceSol = detail.price_sol / torchsdk_1.LAMPORTS_PER_SOL;
                const prevHistory = prev?.priceHistory ?? [];
                const trimmedHistory = [...prevHistory, priceSol].slice(-MAX_PRICE_HISTORY);
                // discover borrowers when there are active loans
                let borrowers = prev?.activeBorrowers ?? [];
                if (lending.active_loans && lending.active_loans > 0) {
                    borrowers = await discoverBorrowers(connection, summary.mint, log);
                    log.info(`${detail.symbol}: ${lending.active_loans} active loans, ${borrowers.length} borrowers found, price=${priceSol.toFixed(8)} SOL`);
                }
                tokens.set(summary.mint, {
                    mint: summary.mint,
                    name: detail.name,
                    symbol: detail.symbol,
                    lendingInfo: lending,
                    priceSol,
                    priceHistory: trimmedHistory,
                    activeBorrowers: borrowers,
                    lastScanned: Date.now(),
                });
            }
            catch (err) {
                log.debug(`skipping ${summary.mint}: ${err}`);
            }
        }
    }
    catch (err) {
        log.error('scan failed', err);
    }
    return tokens;
};
exports.scanForLendingMarkets = scanForLendingMarkets;
//# sourceMappingURL=scanner.js.map
```

### lib/kit/scraper/config.js

```javascript
"use strict";
Object.defineProperty(exports, "__esModule", { value: true });
exports.loadConfig = void 0;
const envOrDefault = (key, fallback) => process.env[key] ?? fallback;
const loadConfig = (providers = []) => ({
    maxPriceUsd: Number(envOrDefault('SCRAPER_MAX_PRICE_USD', '50')),
    minScore: Number(envOrDefault('SCRAPER_MIN_SCORE', '40')),
    scanIntervalMs: Number(envOrDefault('SCRAPER_SCAN_INTERVAL_MS', '300000')),
    providers,
    logLevel: envOrDefault('SCRAPER_LOG_LEVEL', 'info'),
});
exports.loadConfig = loadConfig;
//# sourceMappingURL=config.js.map
```

### lib/kit/scraper/evaluator.js

```javascript
"use strict";
Object.defineProperty(exports, "__esModule", { value: true });
exports.evaluateDomain = void 0;
const ticker_1 = require("./ticker");
const TLD_SCORES = {
    com: 30,
    io: 22,
    ai: 25,
    dev: 18,
    net: 15,
    org: 12,
    xyz: 10,
    co: 16,
    app: 14,
};
const VALUABLE_KEYWORDS = ['ai', 'crypto', 'defi', 'nft', 'sol', 'web3', 'chain', 'swap', 'pay'];
const scoreDomainLength = (name) => {
    if (name.length <= 3)
        return 25;
    if (name.length <= 5)
        return 20;
    if (name.length <= 8)
        return 15;
    if (name.length <= 12)
        return 8;
    return 3;
};
const scoreTld = (tld) => TLD_SCORES[tld.toLowerCase()] ?? 5;
const scoreKeywords = (name) => {
    const lower = name.toLowerCase();
    const matches = VALUABLE_KEYWORDS.filter((kw) => lower.includes(kw));
    return Math.min(matches.length * 8, 20);
};
const scoreCleanName = (name) => {
    const hasHyphens = name.includes('-');
    const hasNumbers = /\d/.test(name);
    if (!hasHyphens && !hasNumbers)
        return 15;
    if (!hasHyphens)
        return 8;
    return 3;
};
const scorePriceValue = (price) => {
    if (price <= 5)
        return 10;
    if (price <= 15)
        return 7;
    if (price <= 30)
        return 4;
    return 1;
};
const evaluateDomain = (listing) => {
    const lengthScore = scoreDomainLength(listing.name);
    const tldScore = scoreTld(listing.tld);
    const kwScore = scoreKeywords(listing.name);
    const cleanScore = scoreCleanName(listing.name);
    const priceScore = scorePriceValue(listing.price);
    const score = Math.min(lengthScore + tldScore + kwScore + cleanScore + priceScore, 100);
    const reasons = [];
    if (lengthScore >= 20)
        reasons.push('short name');
    if (tldScore >= 20)
        reasons.push(`premium TLD (.${listing.tld})`);
    if (kwScore > 0)
        reasons.push('valuable keywords');
    if (cleanScore >= 15)
        reasons.push('clean (no hyphens/numbers)');
    if (priceScore >= 7)
        reasons.push('low price');
    return {
        listing,
        score,
        ticker: (0, ticker_1.generateTicker)(`${listing.name}.${listing.tld}`),
        reasoning: reasons.length > 0 ? reasons.join(', ') : 'average domain',
    };
};
exports.evaluateDomain = evaluateDomain;
//# sourceMappingURL=evaluator.js.map
```

### lib/kit/scraper/index.js

```javascript
#!/usr/bin/env node
"use strict";
Object.defineProperty(exports, "__esModule", { value: true });
exports.Logger = exports.generateTicker = exports.evaluateDomain = exports.scanDomains = void 0;
const config_1 = require("./config");
const scanner_1 = require("./scanner");
const expired_domains_1 = require("./providers/expired-domains");
const availability_1 = require("./providers/availability");
const logger_1 = require("../logger");
var scanner_2 = require("./scanner");
Object.defineProperty(exports, "scanDomains", { enumerable: true, get: function () { return scanner_2.scanDomains; } });
var evaluator_1 = require("./evaluator");
Object.defineProperty(exports, "evaluateDomain", { enumerable: true, get: function () { return evaluator_1.evaluateDomain; } });
var ticker_1 = require("./ticker");
Object.defineProperty(exports, "generateTicker", { enumerable: true, get: function () { return ticker_1.generateTicker; } });
var logger_2 = require("../logger");
Object.defineProperty(exports, "Logger", { enumerable: true, get: function () { return logger_2.Logger; } });
const main = async () => {
    const config = (0, config_1.loadConfig)([expired_domains_1.expiredDomainsProvider, availability_1.availabilityProvider]);
    const log = new logger_1.Logger('scraper', config.logLevel);
    log.info('torch domain scraper starting');
    log.info(`config: maxPrice=$${config.maxPriceUsd}, minScore=${config.minScore}`);
    const results = await (0, scanner_1.scanDomains)(config);
    if (results.length === 0) {
        log.info('no domains found matching criteria');
        return;
    }
    log.info(`found ${results.length} candidate domains:\n`);
    for (const d of results) {
        console.log(`  [${d.score}] ${d.listing.name}.${d.listing.tld} — $${d.listing.price} — ticker: ${d.ticker} — ${d.reasoning}`);
    }
};
// only run CLI when executed directly
if (require.main === module) {
    main().catch((err) => {
        console.error('FATAL:', err);
        process.exit(1);
    });
}
//# sourceMappingURL=index.js.map
```

### lib/kit/scraper/providers/availability.js

```javascript
"use strict";
Object.defineProperty(exports, "__esModule", { value: true });
exports.availabilityProvider = void 0;
/**
 * Availability provider — checks domain availability via RDAP protocol.
 * RDAP is the replacement for WHOIS and doesn't require API keys.
 * v1: checks a predefined list of interesting short domains.
 */
const CANDIDATE_NAMES = [
    'aibot',
    'solpay',
    'defiai',
    'web3go',
    'chainx',
    'nftlab',
    'cryptox',
    'swapai',
    'payfi',
    'tokenv',
];
const CANDIDATE_TLDS = ['com', 'io', 'ai', 'xyz', 'dev'];
const checkRdap = async (name, tld) => {
    try {
        const rdapUrl = `https://rdap.org/domain/${name}.${tld}`;
        const response = await fetch(rdapUrl, {
            method: 'HEAD',
            signal: AbortSignal.timeout(5000),
        });
        // 404 means domain is available, 200 means registered
        return response.status === 404;
    }
    catch {
        return false;
    }
};
exports.availabilityProvider = {
    name: 'availability',
    scan: async (opts) => {
        const listings = [];
        for (const name of CANDIDATE_NAMES) {
            if (listings.length >= opts.limit)
                break;
            for (const tld of CANDIDATE_TLDS) {
                if (listings.length >= opts.limit)
                    break;
                const available = await checkRdap(name, tld);
                if (available) {
                    // estimate registration cost by TLD
                    const price = tld === 'com' ? 12 : tld === 'ai' ? 25 : tld === 'io' ? 15 : 8;
                    if (price <= opts.maxPrice) {
                        listings.push({
                            name,
                            tld,
                            price,
                            currency: 'USD',
                            provider: 'availability',
                        });
                    }
                }
            }
        }
        return listings;
    },
};
//# sourceMappingURL=availability.js.map
```

### lib/kit/scraper/providers/expired-domains.js

```javascript
"use strict";
Object.defineProperty(exports, "__esModule", { value: true });
exports.expiredDomainsProvider = void 0;
/**
 * Expired domains provider — fetches publicly available expired/expiring domain feeds.
 * v1: returns simulated listings from known expired domain patterns.
 * Future: integrate with real expired domain feeds (ExpiredDomains.net, NameJet, etc.)
 */
exports.expiredDomainsProvider = {
    name: 'expired-domains',
    scan: async (opts) => {
        const listings = [];
        try {
            // v1: fetch from a public expired domain list endpoint
            // this is a placeholder — real implementation would hit an actual API
            // for now, we simulate the interface so the pipeline works end-to-end
            const response = await fetch('https://www.expireddomains.net/domain-name-search/?fwhois=22&ftlds[]=1', {
                headers: { 'User-Agent': 'TorchDomainBot/1.0' },
                signal: AbortSignal.timeout(10000),
            });
            if (!response.ok) {
                return listings;
            }
            const html = await response.text();
            // parse domain names from the response (basic extraction)
            const domainRegex = /class="field_name"[^>]*><a[^>]*>([a-z0-9-]+)\.([a-z]{2,6})<\/a>/gi;
            let match;
            while ((match = domainRegex.exec(html)) !== null && listings.length < opts.limit) {
                const name = match[1].toLowerCase();
                const tld = match[2].toLowerCase();
                listings.push({
                    name,
                    tld,
                    price: 10, // expired domains typically cost registration fee
                    currency: 'USD',
                    provider: 'expired-domains',
                });
            }
        }
        catch {
            // network errors are expected — provider is best-effort
        }
        return listings.filter((l) => l.price <= opts.maxPrice).slice(0, opts.limit);
    },
};
//# sourceMappingURL=expired-domains.js.map
```

### lib/kit/scraper/scanner.js

```javascript
"use strict";
Object.defineProperty(exports, "__esModule", { value: true });
exports.scanDomains = void 0;
const evaluator_1 = require("./evaluator");
const logger_1 = require("../logger");
const scanDomains = async (config) => {
    const log = new logger_1.Logger('scanner', config.logLevel);
    const allListings = [];
    for (const provider of config.providers) {
        log.info(`scanning provider: ${provider.name}`);
        try {
            const listings = await provider.scan({
                maxPrice: config.maxPriceUsd,
                limit: 50,
            });
            log.info(`${provider.name} returned ${listings.length} listings`);
            allListings.push(...listings);
        }
        catch (err) {
            log.error(`provider ${provider.name} failed`, err);
        }
    }
    log.info(`total listings: ${allListings.length}`);
    // score all listings
    const scored = allListings.map(evaluator_1.evaluateDomain);
    // filter by minimum score and sort descending
    const filtered = scored
        .filter((d) => d.score >= config.minScore)
        .sort((a, b) => b.score - a.score);
    log.info(`${filtered.length} domains passed minimum score of ${config.minScore}`);
    return filtered;
};
exports.scanDomains = scanDomains;
//# sourceMappingURL=scanner.js.map
```

### lib/kit/scraper/ticker.js

```javascript
"use strict";
Object.defineProperty(exports, "__esModule", { value: true });
exports.generateTicker = void 0;
/**
 * Generate a sensible token ticker (3-6 chars, uppercase) from a domain name.
 *
 * Algorithm:
 * 1. Strip TLD
 * 2. Split on hyphens/dots
 * 3. Single short word (<=6) -> uppercase it
 * 4. Single long word -> meaningful prefix (3-6 chars)
 * 5. Multi-word -> first word if short, else acronym
 */
const generateTicker = (domain) => {
    // strip TLD
    const base = domain.split('.')[0];
    // split on hyphens and dots
    const parts = base.split(/[-.]/).filter((p) => p.length > 0);
    let ticker;
    if (parts.length === 0) {
        ticker = 'TKN';
    }
    else if (parts.length === 1) {
        const word = parts[0];
        if (word.length <= 6) {
            ticker = word;
        }
        else {
            // take meaningful prefix: up to 5 chars, try to break at consonant cluster
            ticker = word.slice(0, 5);
        }
    }
    else {
        const first = parts[0];
        if (first.length <= 4) {
            ticker = first;
        }
        else {
            // acronym from first letters
            ticker = parts.map((p) => p[0]).join('');
        }
    }
    // enforce 3-6 chars
    if (ticker.length < 3) {
        ticker = ticker.padEnd(3, 'X');
    }
    else if (ticker.length > 6) {
        ticker = ticker.slice(0, 6);
    }
    return ticker.toUpperCase();
};
exports.generateTicker = generateTicker;
//# sourceMappingURL=ticker.js.map
```

### lib/kit/scraper/types.js

```javascript
"use strict";
Object.defineProperty(exports, "__esModule", { value: true });
//# sourceMappingURL=types.js.map
```

### lib/kit/scraper/utils.js

```javascript
"use strict";
Object.defineProperty(exports, "__esModule", { value: true });
exports.fqdn = exports.formatUsd = exports.sleep = void 0;
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
exports.sleep = sleep;
const formatUsd = (cents) => `$${(cents / 100).toFixed(2)}`;
exports.formatUsd = formatUsd;
const fqdn = (name, tld) => `${name}.${tld}`;
exports.fqdn = fqdn;
//# sourceMappingURL=utils.js.map
```

### lib/kit/ticker.js

```javascript
"use strict";
Object.defineProperty(exports, "__esModule", { value: true });
exports.generateTicker = void 0;
/**
 * Generate a sensible token ticker (3-6 chars, uppercase) from a domain name.
 */
const generateTicker = (domain) => {
    const base = domain.split('.')[0];
    const parts = base.split(/[-.]/).filter((p) => p.length > 0);
    let ticker;
    if (parts.length === 0) {
        ticker = 'TKN';
    }
    else if (parts.length === 1) {
        const word = parts[0];
        if (word.length <= 6) {
            ticker = word;
        }
        else {
            ticker = word.slice(0, 5);
        }
    }
    else {
        const first = parts[0];
        if (first.length <= 4) {
            ticker = first;
        }
        else {
            ticker = parts.map((p) => p[0]).join('');
        }
    }
    if (ticker.length < 3) {
        ticker = ticker.padEnd(3, 'X');
    }
    else if (ticker.length > 6) {
        ticker = ticker.slice(0, 6);
    }
    return ticker.toUpperCase();
};
exports.generateTicker = generateTicker;
//# sourceMappingURL=ticker.js.map
```

### lib/kit/types.js

```javascript
"use strict";
Object.defineProperty(exports, "__esModule", { value: true });
//# sourceMappingURL=types.js.map
```

### lib/kit/utils.js

```javascript
"use strict";
Object.defineProperty(exports, "__esModule", { value: true });
exports.decodeBase58 = exports.clamp = exports.bpsToPercent = exports.sol = exports.sleep = void 0;
const web3_js_1 = require("@solana/web3.js");
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
exports.sleep = sleep;
const sol = (lamports) => (lamports / web3_js_1.LAMPORTS_PER_SOL).toFixed(4);
exports.sol = sol;
const bpsToPercent = (bps) => (bps / 100).toFixed(2) + '%';
exports.bpsToPercent = bpsToPercent;
const clamp = (value, min, max) => Math.min(Math.max(value, min), max);
exports.clamp = clamp;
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
//# sourceMappingURL=utils.js.map
```

### lib/kit/wallet-profiler.js

```javascript
"use strict";
Object.defineProperty(exports, "__esModule", { value: true });
exports.WalletProfiler = void 0;
const web3_js_1 = require("@solana/web3.js");
const torchsdk_1 = require("torchsdk");
const CACHE_TTL_MS = 60000;
class WalletProfiler {
    constructor(log) {
        this.cache = new Map();
        this.profile = async (connection, address, mint) => {
            // check cache
            const cached = this.cache.get(address);
            if (cached && Date.now() - cached.lastUpdated < CACHE_TTL_MS) {
                this.log.debug(`cache hit: ${address.slice(0, 8)}...`);
                return cached;
            }
            this.log.info(`profiling wallet: ${address.slice(0, 8)}...`);
            // SAID verification
            let saidVerified = false;
            let trustTier = null;
            try {
                const said = await (0, torchsdk_1.verifySaid)(address);
                saidVerified = said.verified;
                trustTier = said.trustTier;
            }
            catch {
                this.log.debug(`SAID lookup failed for ${address.slice(0, 8)}...`);
            }
            // analyze trade history via recent transactions
            const tradeStats = await this.analyzeTradeHistory(connection, address);
            // compute wallet risk score (0-100, higher = riskier)
            const riskScore = this.computeRiskScore(saidVerified, trustTier, tradeStats);
            const profile = {
                address,
                saidVerified,
                trustTier,
                tradeStats,
                riskScore,
                lastUpdated: Date.now(),
            };
            this.cache.set(address, profile);
            return profile;
        };
        this.analyzeTradeHistory = async (connection, address) => {
            try {
                const pubkey = new web3_js_1.PublicKey(address);
                const sigs = await connection.getSignaturesForAddress(pubkey, { limit: 50 });
                const totalTrades = sigs.length;
                // winRate = tx success rate (what % of submitted txs landed without error)
                const successfulTrades = sigs.filter((s) => s.err === null).length;
                const winRate = totalTrades > 0 ? successfulTrades / totalTrades : 0;
                // estimate avg hold time from transaction spacing
                let avgHoldTime = 0;
                if (sigs.length >= 2) {
                    const times = sigs
                        .filter((s) => s.blockTime)
                        .map((s) => s.blockTime * 1000)
                        .sort((a, b) => a - b);
                    if (times.length >= 2) {
                        const totalSpan = times[times.length - 1] - times[0];
                        avgHoldTime = totalSpan / times.length;
                    }
                }
                // estimate pnlSol from current balance vs expected airdrop/funding baseline
                let pnlSol = 0;
                try {
                    const balanceLamports = await connection.getBalance(pubkey);
                    // rough heuristic: assume wallet started with ~1 SOL in fees
                    // positive balance beyond that suggests net positive trading
                    pnlSol = balanceLamports / 1000000000 - 1;
                }
                catch {
                    // balance check failed, leave at 0
                }
                return { totalTrades, winRate, avgHoldTime, pnlSol };
            }
            catch {
                return { totalTrades: 0, winRate: 0, avgHoldTime: 0, pnlSol: 0 };
            }
        };
        this.computeRiskScore = (verified, tier, stats) => {
            let risk = 50; // baseline
            // SAID verification reduces risk
            if (verified)
                risk -= 15;
            if (tier === 'high')
                risk -= 10;
            else if (tier === 'medium')
                risk -= 5;
            // more trades = more history = lower risk
            if (stats.totalTrades > 20)
                risk -= 10;
            else if (stats.totalTrades > 5)
                risk -= 5;
            // high win rate = lower risk
            if (stats.winRate > 0.7)
                risk -= 5;
            else if (stats.winRate < 0.3)
                risk += 10;
            // clamp to 0-100
            return Math.min(Math.max(risk, 0), 100);
        };
        this.log = log;
    }
}
exports.WalletProfiler = WalletProfiler;
//# sourceMappingURL=wallet-profiler.js.map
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

