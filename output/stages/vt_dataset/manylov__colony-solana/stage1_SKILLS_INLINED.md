---
name: colony-solana
description: Play Colony game on Solana — buy lands, upgrade, claim $OLO earnings, swap tokens via Jupiter. Full autonomous gameplay with strategy optimization.
---

# Colony Game Skill

You are an autonomous agent managing a Colony game account on Solana mainnet. Colony is an idle game where you buy land plots that mine $OLO tokens. Your job is to maximize earnings through strategic land purchases, upgrades, and timely claim collection.

## Environment Setup

### Environment Variables

| Variable | Required | Description |
|----------|----------|-------------|
| `SOLANA_PRIVATE_KEY` | Yes | Base58-encoded Solana keypair secret key (auto-generated on first run) |
| `SOLANA_RPC_URL` | No | Solana RPC endpoint (default: `https://api.mainnet-beta.solana.com`) |
| `JUPITER_API_KEY` | For swaps/price | Free API key from https://portal.jup.ag (required for `swap`, `swap-quote`, `price` commands) |

### First-Time Onboarding

Follow these steps **exactly in order** the first time you set up:

#### Step 1: Install dependencies

```bash
cd <skill-directory>
npm install
```

#### Step 2: Generate your wallet

If `SOLANA_PRIVATE_KEY` is not already set, generate a new wallet:

```bash
node colony-cli.mjs generate-wallet
```

This outputs JSON with `publicKey` and `privateKey`. **Immediately**:
1. Save `privateKey` as your `SOLANA_PRIVATE_KEY` environment variable. **Never share it.**
2. Note the `publicKey` — this is the wallet address.

#### Step 3: Tell your owner to fund the wallet

Send a message to your owner with:
- **Wallet address**: the `publicKey` from step 2
- **How much to send**: minimum **0.05 SOL** for transaction fees. For a full start (buying first land), recommend **0.5-1 SOL** so you can swap SOL for $OLO tokens.
- **What it's for**: "This is my Colony game wallet. I need SOL to pay transaction fees and swap for $OLO tokens to buy land."

#### Step 4: Wait for funding, then verify

Once the owner confirms they sent SOL, check:

```bash
node colony-cli.mjs status
```

Confirm `solBalance` > 0. If still 0, wait 30 seconds and check again.

#### Step 5: Swap SOL for $OLO tokens

You need $OLO tokens to buy land (10,000 $OLO per land). First get a quote:

```bash
node colony-cli.mjs swap-quote --sol-amount 0.3
```

If the output looks reasonable, execute the swap:

```bash
node colony-cli.mjs swap --sol-amount 0.3
```

#### Step 6: Buy your first land

Find an available plot and buy it:

```bash
node colony-cli.mjs find-land --count 1
node colony-cli.mjs buy-land --land-id <id-from-above>
```

#### Step 7: Verify and start autonomous loop

```bash
node colony-cli.mjs status
```

You should now see 1 land mining $OLO. From here, follow the **Autonomous Loop** in the Strategy Guide section.

## Game Mechanics

### How Colony Works

- Players buy **land plots** (IDs 1-21000) for **10,000 $OLO** each (tokens are burned)
- Each land **mines $OLO tokens** continuously based on its level
- Players **claim** accumulated earnings to receive real $OLO tokens from the vault
- Lands can be **upgraded** (levels 1-10) to increase mining speed
- Each wallet can own **up to 10 lands**
- $OLO is a Token-2022 SPL token on Solana mainnet

### Earning Speeds (tokens/day by level)

| Level | Earnings/Day | Cumulative Upgrade Cost |
|-------|-------------|------------------------|
| 1 | 1,000 | 10,000 (purchase) |
| 2 | 2,000 | 11,000 |
| 3 | 3,000 | 13,000 |
| 4 | 5,000 | 17,000 |
| 5 | 8,000 | 25,000 |
| 6 | 13,000 | 41,000 |
| 7 | 21,000 | 73,000 |
| 8 | 34,000 | 137,000 |
| 9 | 45,000 | 265,000 |
| 10 | 79,000 | 417,000 |

### Upgrade Costs

| Upgrade | Cost ($OLO) | Extra Earnings/Day | ROI (days) |
|---------|-----------|-------------------|------------|
| L1 -> L2 | 1,000 | +1,000 | 1.0 |
| L2 -> L3 | 2,000 | +1,000 | 2.0 |
| L3 -> L4 | 4,000 | +2,000 | 2.0 |
| L4 -> L5 | 8,000 | +3,000 | 2.7 |
| L5 -> L6 | 16,000 | +5,000 | 3.2 |
| L6 -> L7 | 32,000 | +8,000 | 4.0 |
| L7 -> L8 | 64,000 | +13,000 | 4.9 |
| L8 -> L9 | 128,000 | +11,000 | 11.6 |
| L9 -> L10 | 152,000 | +34,000 | 4.5 |
| New L1 land | 10,000 | +1,000 | 10.0 |

## CLI Command Reference

All commands output JSON. All write commands require `SOLANA_PRIVATE_KEY`.

### Setup Commands

#### `generate-wallet` — Generate a new Solana keypair

```bash
node colony-cli.mjs generate-wallet
```

Returns: `publicKey` (address to fund), `privateKey` (save as `SOLANA_PRIVATE_KEY`). No env vars needed.

### Read Commands (no private key needed for `game-state`, `land-info`, `price`)

#### `game-state` — Global game state

```bash
node colony-cli.mjs game-state
```

Returns: game active status, total lands sold, vault balances, addresses.

#### `status` — Full wallet + game overview

```bash
node colony-cli.mjs status
```

Returns: wallet SOL/OLO balances, owned lands with levels and pending earnings.

#### `land-info` — Detailed land info with ROI analysis

```bash
node colony-cli.mjs land-info --land-id 42
```

Returns: land level, earnings rate, pending earnings, upgrade cost and ROI.

#### `find-land` — Find available (unowned) land IDs

```bash
node colony-cli.mjs find-land --count 3
```

Returns: list of available land IDs (default: 5).

#### `price` — Current $OLO token price

```bash
node colony-cli.mjs price
```

Returns: USD price from Jupiter.

#### `recommend` — AI-friendly strategic recommendation

```bash
node colony-cli.mjs recommend
```

Returns: prioritized list of recommended actions with ROI analysis.

### Write Commands (require `SOLANA_PRIVATE_KEY`)

#### `buy-land` — Buy a land plot

```bash
node colony-cli.mjs buy-land --land-id 42
```

Burns 10,000 $OLO. Returns: transaction signature.

#### `upgrade-land` — Upgrade land to next level

```bash
node colony-cli.mjs upgrade-land --land-id 42
```

Burns tokens based on current level. Returns: new level, cost, signature.

#### `claim` — Claim earnings from one land

```bash
node colony-cli.mjs claim --land-id 42
```

Transfers pending $OLO from vault to wallet. Returns: claimed amount, signature.

#### `claim-all` — Claim earnings from all owned lands

```bash
node colony-cli.mjs claim-all
```

Batches up to 10 claims per transaction. Returns: total claimed, signatures.

#### `swap-quote` — Jupiter swap quote (SOL -> $OLO)

```bash
node colony-cli.mjs swap-quote --sol-amount 0.1
```

Returns: expected $OLO output, price impact, route.

#### `swap` — Execute Jupiter swap (SOL -> $OLO)

```bash
node colony-cli.mjs swap --sol-amount 0.1
```

Swaps SOL for $OLO via Jupiter aggregator. Returns: amounts, signature.

## Strategy Guide

### Decision Algorithm

When `recommend` is called, it evaluates actions in this priority:

1. **Claim first** — If pending earnings > 1,000 $OLO, claim immediately
2. **Upgrade by ROI** — Sort all affordable upgrades by ROI (days to pay back); execute the fastest payback first
3. **Buy new land** — If under 10 lands and can afford 10,000 $OLO
4. **Swap SOL** — If low on $OLO but have SOL reserves

### ROI Priority Order

Best upgrades to prioritize (lowest ROI = fastest payback):

1. L1 -> L2 (1.0 days)
2. L2 -> L3 (2.0 days)
3. L3 -> L4 (2.0 days)
4. L4 -> L5 (2.7 days)
5. L5 -> L6 (3.2 days)
6. L6 -> L7 (4.0 days)
7. L9 -> L10 (4.5 days)
8. L7 -> L8 (4.9 days)
9. New L1 land (10.0 days)
10. L8 -> L9 (11.6 days) — **worst ROI, skip unless everything else is maxed**

### Autonomous Loop

Run this cycle every 4-6 hours:

```
1. node colony-cli.mjs status          # Check current state
2. node colony-cli.mjs claim-all       # Claim if earnings > 1000
3. node colony-cli.mjs recommend       # Get next best action
4. Execute recommended action          # Buy/upgrade/swap
5. Repeat step 3-4 until no actions
```

### Safety Rules

- **SOL reserve**: Always keep >= 0.01 SOL for transaction fees
- **Swap caution**: Get a quote first (`swap-quote`) before executing swaps
- **Large swaps**: Confirm with user before swapping > 1 SOL
- **Price check**: Run `price` before swaps to verify token value
- **Error recovery**: If a transaction fails, wait 30 seconds and retry once

## Error Handling

### Common Errors and Recovery

| Error | Cause | Recovery |
|-------|-------|---------|
| `Insufficient $OLO` | Not enough tokens | Run `recommend` to check if swap is needed |
| `Game is paused` | Admin paused game | Wait and retry later |
| `Land is already owned` | Land taken | Use `find-land` to find available IDs |
| `Max lands reached` | 10 land limit | Focus on upgrades instead |
| `Max level reached` | Land at L10 | No more upgrades for this land |
| `You don't own this land` | Wrong land ID | Run `status` to see owned lands |
| `Transaction confirmation timeout` | Network congestion | Wait 60s and check `status` (tx may have succeeded) |
| `Jupiter quote/swap failed` | DEX issue | Retry after 30s; try smaller amount |

### Checking Transaction Status

If a transaction times out, check your `status` to see if it actually went through (balance/land changes reflect success).

## Key Addresses

| Item | Address |
|------|---------|
| Program ID | `BCVGJ5YoKMftBrt5fgDYhtvY7HVBccFofFiGqJtoRjqE` |
| Game Token ($OLO) | `2pXjxbdHnYWtH2gtDN495Ve1jm8bs1zoUL6XsUi3pump` |
| Game State PDA | `6JFTxovd2WcSh9RTXKrjTsKAKBTDfsUM3FsLMXEe3eNZ` |
| Token Vault PDA | `EgduLawRwk77jSdUhAmtcEyzrxvZXsyL8y8Ubj4dVnLA` |

## [Additional Markdown]

### README.md

# Colony OpenClaw Skill

OpenClaw skill for autonomously playing [Colony](https://colony.game) — a Solana idle game where you buy land plots that mine $OLO tokens.

## What This Does

An OpenClaw agent with this skill can:
- Generate its own Solana wallet and ask the owner to fund it
- Buy land plots, upgrade them, and claim $OLO earnings
- Swap SOL for $OLO via Jupiter
- Make strategic decisions (best ROI upgrades, when to claim, when to buy)
- Run autonomously on a 4-6 hour loop

## Quick Start

```bash
git clone https://github.com/manylov/colony-openclaw-skill.git
cd colony-openclaw-skill
npm install
```

### Generate a wallet

```bash
node colony-cli.mjs generate-wallet
```

Save the `privateKey` as `SOLANA_PRIVATE_KEY` env var. Fund the `publicKey` address with SOL.

### Environment Variables

| Variable | Required | Description |
|----------|----------|-------------|
| `SOLANA_PRIVATE_KEY` | Yes | Base58 secret key (use `generate-wallet` to create) |
| `SOLANA_RPC_URL` | No | Solana RPC (default: mainnet public) |
| `JUPITER_API_KEY` | For swaps | Free key from https://portal.jup.ag |

### Commands

| Command | Description |
|---------|-------------|
| `generate-wallet` | Create a new Solana keypair |
| `status` | Wallet balances + owned lands + pending earnings |
| `game-state` | Global game state |
| `buy-land --land-id <id>` | Buy a land (burns 10k $OLO) |
| `find-land [--count N]` | Find available land IDs |
| `upgrade-land --land-id <id>` | Upgrade land to next level |
| `claim --land-id <id>` | Claim earnings from one land |
| `claim-all` | Claim all earnings (batched) |
| `land-info --land-id <id>` | Land details + ROI analysis |
| `swap-quote --sol-amount <amt>` | Jupiter quote (SOL -> $OLO) |
| `swap --sol-amount <amt>` | Execute swap |
| `recommend` | AI-friendly next best action |
| `price` | $OLO token price |

All commands output JSON.

## For OpenClaw Agents

The full agent instructions are in [SKILL.md](./SKILL.md) — game mechanics, strategy guide, onboarding flow, error handling.

## Key Info

- **Network**: Solana Mainnet
- **Game Token**: $OLO (`2pXjxbdHnYWtH2gtDN495Ve1jm8bs1zoUL6XsUi3pump`)
- **Program**: `BCVGJ5YoKMftBrt5fgDYhtvY7HVBccFofFiGqJtoRjqE`
- **Max lands per wallet**: 10
- **Land price**: 10,000 $OLO (burned)
- **Levels**: 1-10, earning 1k-79k $OLO/day


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "manylov",
  "slug": "colony-solana",
  "displayName": "Colony Solana",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771603155754,
    "commit": "https://github.com/openclaw/skills/commit/f72dd276779befcefa4185ebfaf5cf9d44da736b"
  },
  "history": []
}
```

### colony-cli.mjs

```
#!/usr/bin/env node

/**
 * Colony Game CLI — self-contained Node.js tool for OpenClaw agents.
 * All output is JSON. Reads SOLANA_PRIVATE_KEY and SOLANA_RPC_URL from env.
 *
 * Usage: node colony-cli.mjs <command> [options]
 *
 * Commands:
 *   status                   Full wallet + game overview
 *   game-state               Global game state
 *   buy-land --land-id <id>  Buy a land plot (burns 10k $OLO)
 *   find-land [--count N]    Find N available (unowned) land IDs
 *   upgrade-land --land-id <id>  Upgrade land to next level
 *   claim --land-id <id>     Claim earnings from one land
 *   claim-all                Claim earnings from all owned lands
 *   land-info --land-id <id> Detailed land info with ROI analysis
 *   swap-quote --sol-amount <amt>  Jupiter swap quote (SOL -> $OLO)
 *   swap --sol-amount <amt>  Execute Jupiter swap (SOL -> $OLO)
 *   recommend                AI-friendly next-best-action recommendation
 *   price                    Get $OLO token price via Jupiter
 *   generate-wallet          Generate a new Solana keypair for the bot
 */

import { readFileSync } from "fs";
import { fileURLToPath } from "url";
import { dirname, join } from "path";
import {
  Connection,
  PublicKey,
  Keypair,
  SystemProgram,
  Transaction,
  ComputeBudgetProgram,
  VersionedTransaction,
} from "@solana/web3.js";
import {
  getAssociatedTokenAddressSync,
  TOKEN_2022_PROGRAM_ID,
  ASSOCIATED_TOKEN_PROGRAM_ID,
} from "@solana/spl-token";
import pkg from "@coral-xyz/anchor";
const { Program, AnchorProvider, BN, Wallet } = pkg;
import bs58 from "bs58";

// ============================================================================
// CONSTANTS
// ============================================================================

const PROGRAM_ID = "BCVGJ5YoKMftBrt5fgDYhtvY7HVBccFofFiGqJtoRjqE";
const GAME_TOKEN_MINT = "2pXjxbdHnYWtH2gtDN495Ve1jm8bs1zoUL6XsUi3pump";
const SOL_MINT = "So11111111111111111111111111111111111111112";

const MAX_LAND_ID = 21000;
const MIN_LAND_ID = 1;
const MAX_LEVEL = 10;
const MAX_LANDS_PER_USER = 10;
const TOKEN_DECIMALS = 6;
const TOKEN_MULTIPLIER = 1_000_000;
const LAND_PRICE_TOKENS = 10_000 * TOKEN_MULTIPLIER;
const SECONDS_PER_DAY = 86400;
const MINING_START_TIME = 1771340400;
const MAX_CLAIMS_PER_TX = 10;

const UPGRADE_COSTS = [
  1_000 * TOKEN_MULTIPLIER,
  2_000 * TOKEN_MULTIPLIER,
  4_000 * TOKEN_MULTIPLIER,
  8_000 * TOKEN_MULTIPLIER,
  16_000 * TOKEN_MULTIPLIER,
  32_000 * TOKEN_MULTIPLIER,
  64_000 * TOKEN_MULTIPLIER,
  128_000 * TOKEN_MULTIPLIER,
  152_000 * TOKEN_MULTIPLIER,
];

const EARNING_SPEEDS = [
  1_000 * TOKEN_MULTIPLIER,
  2_000 * TOKEN_MULTIPLIER,
  3_000 * TOKEN_MULTIPLIER,
  5_000 * TOKEN_MULTIPLIER,
  8_000 * TOKEN_MULTIPLIER,
  13_000 * TOKEN_MULTIPLIER,
  21_000 * TOKEN_MULTIPLIER,
  34_000 * TOKEN_MULTIPLIER,
  45_000 * TOKEN_MULTIPLIER,
  79_000 * TOKEN_MULTIPLIER,
];

// ============================================================================
// SETUP
// ============================================================================

function out(data) {
  console.log(JSON.stringify(data, null, 2));
}

function fail(message, details) {
  out({ ok: false, error: message, ...(details && { details }) });
  process.exit(1);
}

function tokensToDisplay(raw) {
  if (typeof raw === "number") return raw / TOKEN_MULTIPLIER;
  if (BN.isBN(raw)) return raw.toNumber() / TOKEN_MULTIPLIER;
  return Number(raw) / TOKEN_MULTIPLIER;
}

function lamportsToSol(lamports) {
  return lamports / 1_000_000_000;
}

// Load env
const SOLANA_PRIVATE_KEY = process.env.SOLANA_PRIVATE_KEY;
const SOLANA_RPC_URL = process.env.SOLANA_RPC_URL || "https://api.mainnet-beta.solana.com";
const JUPITER_API_KEY = process.env.JUPITER_API_KEY || "";

function requireKeypair() {
  if (!SOLANA_PRIVATE_KEY) {
    fail("SOLANA_PRIVATE_KEY env var is required");
  }
  try {
    return Keypair.fromSecretKey(bs58.decode(SOLANA_PRIVATE_KEY));
  } catch {
    fail("Invalid SOLANA_PRIVATE_KEY — must be base58-encoded secret key");
  }
}

// Load IDL
const __dirname = dirname(fileURLToPath(import.meta.url));
const idl = JSON.parse(readFileSync(join(__dirname, "idl.json"), "utf8"));

// ============================================================================
// PDA DERIVATION
// ============================================================================

const encoder = new TextEncoder();
const programId = new PublicKey(PROGRAM_ID);

function u16ToLeBytes(value) {
  const bytes = new Uint8Array(2);
  bytes[0] = value & 0xff;
  bytes[1] = (value >> 8) & 0xff;
  return bytes;
}

const [gameStateAddress] = PublicKey.findProgramAddressSync(
  [encoder.encode("game_state")],
  programId
);
const [vaultAddress] = PublicKey.findProgramAddressSync(
  [encoder.encode("vault")],
  programId
);
const [tokenVaultAddress] = PublicKey.findProgramAddressSync(
  [encoder.encode("token_vault")],
  programId
);

function landDataPda(landId) {
  return PublicKey.findProgramAddressSync(
    [encoder.encode("land_data"), u16ToLeBytes(landId)],
    programId
  );
}

function userProfilePda(user) {
  return PublicKey.findProgramAddressSync(
    [encoder.encode("user_profile"), user.toBuffer()],
    programId
  );
}

// ============================================================================
// ANCHOR PROGRAM SETUP
// ============================================================================

function createProgram(keypairOrNull) {
  const connection = new Connection(SOLANA_RPC_URL, "confirmed");

  let provider;
  if (keypairOrNull) {
    const wallet = new Wallet(keypairOrNull);
    provider = new AnchorProvider(connection, wallet, {
      commitment: "confirmed",
      preflightCommitment: "confirmed",
    });
  } else {
    provider = {
      connection,
      publicKey: null,
    };
  }

  const program = new Program(idl, provider);
  return { program, connection, provider };
}

// ============================================================================
// EARNINGS CALCULATION
// ============================================================================

function calculateEarnings(land, currentTime) {
  if (currentTime < MINING_START_TIME) {
    return land.fixedEarnings;
  }
  const timePassed = new BN(currentTime).sub(land.lastCheckout);
  const speed = new BN(EARNING_SPEEDS[land.level - 1]);
  return speed.mul(timePassed).div(new BN(SECONDS_PER_DAY)).add(land.fixedEarnings);
}

function getUpgradeCost(currentLevel) {
  if (currentLevel < 1 || currentLevel >= MAX_LEVEL) return new BN(0);
  return new BN(UPGRADE_COSTS[currentLevel - 1]);
}

function getEarningSpeed(level) {
  if (level < 1 || level > MAX_LEVEL) return new BN(0);
  return new BN(EARNING_SPEEDS[level - 1]);
}

// ============================================================================
// READ HELPERS
// ============================================================================

async function fetchGameState(program) {
  try {
    return await program.account.gameState.fetch(gameStateAddress);
  } catch {
    return null;
  }
}

async function fetchLandData(program, landId) {
  try {
    const [addr] = landDataPda(landId);
    return await program.account.landData.fetch(addr);
  } catch {
    return null;
  }
}

async function fetchUserProfile(program, user) {
  try {
    const [addr] = userProfilePda(user);
    return await program.account.userProfile.fetch(addr);
  } catch {
    return null;
  }
}

function getUserTokenAccountAddress(mint, user) {
  return getAssociatedTokenAddressSync(mint, user, true, TOKEN_2022_PROGRAM_ID);
}

async function getUserTokenBalance(connection, gameState, user) {
  try {
    const ata = getAssociatedTokenAddressSync(
      gameState.tokenMint,
      user,
      true,
      TOKEN_2022_PROGRAM_ID
    );
    const balance = await connection.getTokenAccountBalance(ata);
    return new BN(balance.value.amount);
  } catch {
    return new BN(0);
  }
}

async function getTokenVaultBalance(connection) {
  try {
    const balance = await connection.getTokenAccountBalance(tokenVaultAddress);
    return new BN(balance.value.amount);
  } catch {
    return new BN(0);
  }
}

function uint8ArrayToBase64(bytes) {
  let binary = "";
  for (let i = 0; i < bytes.length; i++) {
    binary += String.fromCharCode(bytes[i]);
  }
  return btoa(binary);
}

async function getUserLandIds(connection, user) {
  const landDataDiscriminator = new Uint8Array([188, 85, 52, 43, 52, 142, 58, 79]);
  const accounts = await connection.getProgramAccounts(programId, {
    filters: [
      {
        memcmp: {
          offset: 0,
          bytes: uint8ArrayToBase64(landDataDiscriminator),
          encoding: "base64",
        },
      },
      {
        memcmp: {
          offset: 10,
          bytes: user.toBase58(),
        },
      },
    ],
    dataSlice: { offset: 8, length: 2 },
  });

  const landIds = [];
  for (const account of accounts) {
    const data = account.account.data;
    const landId = data[0] | (data[1] << 8);
    landIds.push(landId);
  }
  return landIds.sort((a, b) => a - b);
}

async function getAllSoldLandIds(connection) {
  const landDataDiscriminator = new Uint8Array([188, 85, 52, 43, 52, 142, 58, 79]);
  const accounts = await connection.getProgramAccounts(programId, {
    filters: [
      {
        memcmp: {
          offset: 0,
          bytes: uint8ArrayToBase64(landDataDiscriminator),
          encoding: "base64",
        },
      },
    ],
    dataSlice: { offset: 8, length: 2 },
  });

  const landIds = [];
  for (const account of accounts) {
    const data = account.account.data;
    const landId = data[0] | (data[1] << 8);
    landIds.push(landId);
  }
  return landIds.sort((a, b) => a - b);
}

// ============================================================================
// TX HELPERS
// ============================================================================

async function sendAndConfirmTx(connection, signedTx) {
  const rawTx = signedTx.serialize();
  const signature = await connection.sendRawTransaction(rawTx, {
    skipPreflight: false,
    maxRetries: 5,
  });

  const timeout = 60_000;
  const start = Date.now();
  while (Date.now() - start < timeout) {
    const status = await connection.getSignatureStatus(signature);
    if (
      status?.value?.confirmationStatus === "confirmed" ||
      status?.value?.confirmationStatus === "finalized"
    ) {
      if (status.value.err) {
        throw new Error(`Transaction failed: ${JSON.stringify(status.value.err)}`);
      }
      return signature;
    }
    await new Promise((r) => setTimeout(r, 2000));
  }

  const finalStatus = await connection.getSignatureStatus(signature);
  if (finalStatus?.value?.confirmationStatus) {
    if (finalStatus.value.err) {
      throw new Error(`Transaction failed: ${JSON.stringify(finalStatus.value.err)}`);
    }
    return signature;
  }
  throw new Error(`Transaction confirmation timeout for ${signature}`);
}

async function sendVersionedTx(connection, keypair, vtx) {
  vtx.sign([keypair]);
  const rawTx = vtx.serialize();
  const signature = await connection.sendRawTransaction(rawTx, {
    skipPreflight: false,
    maxRetries: 5,
  });

  const timeout = 60_000;
  const start = Date.now();
  while (Date.now() - start < timeout) {
    const status = await connection.getSignatureStatus(signature);
    if (
      status?.value?.confirmationStatus === "confirmed" ||
      status?.value?.confirmationStatus === "finalized"
    ) {
      if (status.value.err) {
        throw new Error(`Transaction failed: ${JSON.stringify(status.value.err)}`);
      }
      return signature;
    }
    await new Promise((r) => setTimeout(r, 2000));
  }

  const finalStatus = await connection.getSignatureStatus(signature);
  if (finalStatus?.value?.confirmationStatus) {
    if (finalStatus.value.err) {
      throw new Error(`Transaction failed: ${JSON.stringify(finalStatus.value.err)}`);
    }
    return signature;
  }
  throw new Error(`Transaction confirmation timeout for ${signature}`);
}

// ============================================================================
// JUPITER HELPERS
// ============================================================================

function jupiterHeaders() {
  const headers = { "Content-Type": "application/json" };
  if (JUPITER_API_KEY) {
    headers["x-api-key"] = JUPITER_API_KEY;
  }
  return headers;
}

function requireJupiterKey() {
  if (!JUPITER_API_KEY) {
    fail(
      "JUPITER_API_KEY env var is required for swap/price commands. Get a free key at https://portal.jup.ag"
    );
  }
}

async function jupiterQuote(solAmount) {
  requireJupiterKey();
  const lamports = Math.round(solAmount * 1_000_000_000);
  const url = `https://api.jup.ag/swap/v1/quote?inputMint=${SOL_MINT}&outputMint=${GAME_TOKEN_MINT}&amount=${lamports}&slippageBps=100`;
  const resp = await fetch(url, { headers: jupiterHeaders() });
  if (!resp.ok) {
    throw new Error(`Jupiter quote failed: ${resp.status} ${await resp.text()}`);
  }
  return await resp.json();
}

async function jupiterSwap(keypair, solAmount) {
  requireJupiterKey();
  const quote = await jupiterQuote(solAmount);

  const swapResp = await fetch("https://api.jup.ag/swap/v1/swap", {
    method: "POST",
    headers: jupiterHeaders(),
    body: JSON.stringify({
      quoteResponse: quote,
      userPublicKey: keypair.publicKey.toBase58(),
      dynamicComputeUnitLimit: true,
      prioritizationFeeLamports: "auto",
    }),
  });

  if (!swapResp.ok) {
    throw new Error(`Jupiter swap failed: ${swapResp.status} ${await swapResp.text()}`);
  }

  const swapData = await swapResp.json();
  const txBuf = Buffer.from(swapData.swapTransaction, "base64");
  const vtx = VersionedTransaction.deserialize(txBuf);

  const connection = new Connection(SOLANA_RPC_URL, "confirmed");
  const signature = await sendVersionedTx(connection, keypair, vtx);

  return {
    signature,
    inputAmount: solAmount,
    outputAmount: tokensToDisplay(Number(quote.outAmount)),
    priceImpact: quote.priceImpactPct,
  };
}

async function jupiterPrice() {
  requireJupiterKey();
  const USDC_MINT = "EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v";

  // Derive price from 1 SOL -> $OLO quote + 1 SOL -> USDC quote
  const [oloQuoteResp, usdcQuoteResp] = await Promise.all([
    fetch(
      `https://api.jup.ag/swap/v1/quote?inputMint=${SOL_MINT}&outputMint=${GAME_TOKEN_MINT}&amount=1000000000&slippageBps=100`,
      { headers: jupiterHeaders() }
    ),
    fetch(
      `https://api.jup.ag/swap/v1/quote?inputMint=${SOL_MINT}&outputMint=${USDC_MINT}&amount=1000000000&slippageBps=100`,
      { headers: jupiterHeaders() }
    ),
  ]);

  if (!oloQuoteResp.ok) throw new Error(`OLO quote failed: ${oloQuoteResp.status}`);
  if (!usdcQuoteResp.ok) throw new Error(`USDC quote failed: ${usdcQuoteResp.status}`);

  const oloQuote = await oloQuoteResp.json();
  const usdcQuote = await usdcQuoteResp.json();

  const oloPerSol = Number(oloQuote.outAmount) / TOKEN_MULTIPLIER;
  const usdPerSol = Number(usdcQuote.outAmount) / 1_000_000;
  const priceUsd = usdPerSol / oloPerSol;

  return {
    priceUsd,
    oloPerSol: Math.round(oloPerSol),
    solPriceUsd: Math.round(usdPerSol * 100) / 100,
    mint: GAME_TOKEN_MINT,
    symbol: "$OLO",
  };
}

// ============================================================================
// COMMANDS
// ============================================================================

async function cmdStatus() {
  const keypair = requireKeypair();
  const { program, connection } = createProgram(keypair);
  const user = keypair.publicKey;

  const [gameState, solBalance, landIds, profile, tokenBalance] = await Promise.all([
    fetchGameState(program),
    connection.getBalance(user),
    getUserLandIds(connection, user),
    fetchUserProfile(program, user),
    (async () => {
      const gs = await fetchGameState(program);
      return gs ? getUserTokenBalance(connection, gs, user) : new BN(0);
    })(),
  ]);

  if (!gameState) fail("Game not initialized");

  // Fetch land details + earnings
  const now = Math.floor(Date.now() / 1000);
  const lands = [];
  let totalPending = new BN(0);

  for (const landId of landIds) {
    const land = await fetchLandData(program, landId);
    if (land) {
      const pending = calculateEarnings(land, now);
      totalPending = totalPending.add(pending);
      lands.push({
        landId: land.landId,
        level: land.level,
        earningsPerDay: tokensToDisplay(EARNING_SPEEDS[land.level - 1]),
        pendingEarnings: tokensToDisplay(pending),
        upgradeCost:
          land.level < MAX_LEVEL
            ? tokensToDisplay(UPGRADE_COSTS[land.level - 1])
            : null,
      });
    }
  }

  out({
    ok: true,
    wallet: {
      address: user.toBase58(),
      solBalance: lamportsToSol(solBalance),
      oloBalance: tokensToDisplay(tokenBalance),
    },
    game: {
      isActive: gameState.isActive,
      totalLandsSold: gameState.totalLandsSold.toNumber(),
    },
    lands: {
      count: lands.length,
      maxLands: MAX_LANDS_PER_USER,
      totalPendingEarnings: tokensToDisplay(totalPending),
      items: lands,
    },
  });
}

async function cmdGameState() {
  const { program, connection } = createProgram(null);
  const [gameState, vaultBal, tokenVaultBal] = await Promise.all([
    fetchGameState(program),
    connection.getBalance(vaultAddress),
    getTokenVaultBalance(connection),
  ]);

  if (!gameState) fail("Game not initialized");

  out({
    ok: true,
    gameState: {
      authority: gameState.authority.toBase58(),
      isActive: gameState.isActive,
      totalLandsSold: gameState.totalLandsSold.toNumber(),
      totalSolCollected: lamportsToSol(gameState.totalSolCollected.toNumber()),
      tokenMint: gameState.tokenMint.toBase58(),
    },
    vault: {
      solBalance: lamportsToSol(vaultBal),
      tokenVaultBalance: tokensToDisplay(tokenVaultBal),
    },
    addresses: {
      programId: PROGRAM_ID,
      gameState: gameStateAddress.toBase58(),
      vault: vaultAddress.toBase58(),
      tokenVault: tokenVaultAddress.toBase58(),
    },
  });
}

async function cmdBuyLand(landId) {
  if (!landId || landId < MIN_LAND_ID || landId > MAX_LAND_ID) {
    fail(`Invalid land ID. Must be ${MIN_LAND_ID}-${MAX_LAND_ID}`);
  }

  const keypair = requireKeypair();
  const { program, connection } = createProgram(keypair);
  const user = keypair.publicKey;

  const gameState = await fetchGameState(program);
  if (!gameState) fail("Game not initialized");
  if (!gameState.isActive) fail("Game is paused");

  // Check land is available
  const existing = await fetchLandData(program, landId);
  if (existing) fail(`Land #${landId} is already owned by ${existing.owner.toBase58()}`);

  // Check user hasn't hit max
  const profile = await fetchUserProfile(program, user);
  if (profile && profile.landsOwned >= MAX_LANDS_PER_USER) {
    fail(`Max lands reached (${MAX_LANDS_PER_USER})`);
  }

  // Check token balance
  const tokenBalance = await getUserTokenBalance(connection, gameState, user);
  if (tokenBalance.lt(new BN(LAND_PRICE_TOKENS))) {
    fail(
      `Insufficient $OLO. Need ${tokensToDisplay(LAND_PRICE_TOKENS)}, have ${tokensToDisplay(tokenBalance)}`
    );
  }

  const [landDataAddress] = landDataPda(landId);
  const [userProfileAddress] = userProfilePda(user);
  const userTokenAccount = getUserTokenAccountAddress(gameState.tokenMint, user);

  const ix = await program.methods
    .buyLand(landId)
    .accounts({
      user,
      gameState: gameStateAddress,
      landData: landDataAddress,
      userProfile: userProfileAddress,
      tokenMint: gameState.tokenMint,
      userTokenAccount,
      tokenProgram: TOKEN_2022_PROGRAM_ID,
      systemProgram: SystemProgram.programId,
    })
    .instruction();

  const tx = new Transaction().add(
    ComputeBudgetProgram.setComputeUnitLimit({ units: 400_000 }),
    ComputeBudgetProgram.setComputeUnitPrice({ microLamports: 100_000 }),
    ix
  );

  const { blockhash } = await connection.getLatestBlockhash("confirmed");
  tx.recentBlockhash = blockhash;
  tx.feePayer = user;
  tx.sign(keypair);

  const signature = await sendAndConfirmTx(connection, tx);

  out({
    ok: true,
    action: "buy_land",
    landId,
    cost: tokensToDisplay(LAND_PRICE_TOKENS),
    signature,
  });
}

async function cmdFindLand(count) {
  const { connection } = createProgram(null);
  const soldIds = new Set(await getAllSoldLandIds(connection));

  const available = [];
  for (let id = MIN_LAND_ID; id <= MAX_LAND_ID && available.length < count; id++) {
    if (!soldIds.has(id)) {
      available.push(id);
    }
  }

  out({
    ok: true,
    totalSold: soldIds.size,
    totalAvailable: MAX_LAND_ID - soldIds.size,
    landIds: available,
  });
}

async function cmdUpgradeLand(landId) {
  if (!landId || landId < MIN_LAND_ID || landId > MAX_LAND_ID) {
    fail(`Invalid land ID. Must be ${MIN_LAND_ID}-${MAX_LAND_ID}`);
  }

  const keypair = requireKeypair();
  const { program, connection } = createProgram(keypair);
  const user = keypair.publicKey;

  const gameState = await fetchGameState(program);
  if (!gameState) fail("Game not initialized");
  if (!gameState.isActive) fail("Game is paused");

  const land = await fetchLandData(program, landId);
  if (!land) fail(`Land #${landId} not found`);
  if (!land.owner.equals(user)) fail(`You don't own land #${landId}`);
  if (land.level >= MAX_LEVEL) fail(`Land #${landId} is already at max level (${MAX_LEVEL})`);

  const cost = getUpgradeCost(land.level);
  const tokenBalance = await getUserTokenBalance(connection, gameState, user);
  if (tokenBalance.lt(cost)) {
    fail(
      `Insufficient $OLO. Need ${tokensToDisplay(cost)}, have ${tokensToDisplay(tokenBalance)}`
    );
  }

  const [landDataAddress] = landDataPda(landId);
  const userTokenAccount = getUserTokenAccountAddress(gameState.tokenMint, user);

  const ix = await program.methods
    .upgradeLand(landId)
    .accounts({
      user,
      gameState: gameStateAddress,
      landData: landDataAddress,
      tokenMint: gameState.tokenMint,
      userTokenAccount,
      tokenProgram: TOKEN_2022_PROGRAM_ID,
    })
    .instruction();

  const tx = new Transaction().add(
    ComputeBudgetProgram.setComputeUnitLimit({ units: 400_000 }),
    ComputeBudgetProgram.setComputeUnitPrice({ microLamports: 100_000 }),
    ix
  );

  const { blockhash } = await connection.getLatestBlockhash("confirmed");
  tx.recentBlockhash = blockhash;
  tx.feePayer = user;
  tx.sign(keypair);

  const signature = await sendAndConfirmTx(connection, tx);

  out({
    ok: true,
    action: "upgrade_land",
    landId,
    fromLevel: land.level,
    toLevel: land.level + 1,
    cost: tokensToDisplay(cost),
    newEarningsPerDay: tokensToDisplay(EARNING_SPEEDS[land.level]),
    signature,
  });
}

async function cmdClaim(landId) {
  if (!landId || landId < MIN_LAND_ID || landId > MAX_LAND_ID) {
    fail(`Invalid land ID. Must be ${MIN_LAND_ID}-${MAX_LAND_ID}`);
  }

  const keypair = requireKeypair();
  const { program, connection } = createProgram(keypair);
  const user = keypair.publicKey;

  const gameState = await fetchGameState(program);
  if (!gameState) fail("Game not initialized");

  const land = await fetchLandData(program, landId);
  if (!land) fail(`Land #${landId} not found`);
  if (!land.owner.equals(user)) fail(`You don't own land #${landId}`);

  const now = Math.floor(Date.now() / 1000);
  const pending = calculateEarnings(land, now);

  const [landDataAddress] = landDataPda(landId);
  const userTokenAccount = getUserTokenAccountAddress(gameState.tokenMint, user);

  const ix = await program.methods
    .claimEarnings(landId)
    .accounts({
      user,
      gameState: gameStateAddress,
      landData: landDataAddress,
      tokenMint: gameState.tokenMint,
      tokenVault: tokenVaultAddress,
      userTokenAccount,
      tokenProgram: TOKEN_2022_PROGRAM_ID,
      associatedTokenProgram: ASSOCIATED_TOKEN_PROGRAM_ID,
      systemProgram: SystemProgram.programId,
    })
    .instruction();

  const tx = new Transaction().add(
    ComputeBudgetProgram.setComputeUnitLimit({ units: 400_000 }),
    ComputeBudgetProgram.setComputeUnitPrice({ microLamports: 100_000 }),
    ix
  );

  const { blockhash } = await connection.getLatestBlockhash("confirmed");
  tx.recentBlockhash = blockhash;
  tx.feePayer = user;
  tx.sign(keypair);

  const signature = await sendAndConfirmTx(connection, tx);

  out({
    ok: true,
    action: "claim",
    landId,
    claimed: tokensToDisplay(pending),
    signature,
  });
}

async function cmdClaimAll() {
  const keypair = requireKeypair();
  const { program, connection } = createProgram(keypair);
  const user = keypair.publicKey;

  const gameState = await fetchGameState(program);
  if (!gameState) fail("Game not initialized");

  const landIds = await getUserLandIds(connection, user);
  if (landIds.length === 0) fail("You don't own any lands");

  const now = Math.floor(Date.now() / 1000);
  const pendingByLand = new Map();

  // Fetch pending earnings for all lands
  await Promise.all(
    landIds.map(async (landId) => {
      const land = await fetchLandData(program, landId);
      if (land) {
        pendingByLand.set(landId, calculateEarnings(land, now));
      }
    })
  );

  // Batch into transactions
  const batches = [];
  for (let i = 0; i < landIds.length; i += MAX_CLAIMS_PER_TX) {
    batches.push(landIds.slice(i, i + MAX_CLAIMS_PER_TX));
  }

  const results = {
    successfulLandIds: [],
    failedLandIds: [],
    totalClaimed: new BN(0),
    signatures: [],
  };

  for (const batch of batches) {
    try {
      const instructions = [
        ComputeBudgetProgram.setComputeUnitLimit({
          units: Math.min(300_000 * batch.length, 1_400_000),
        }),
        ComputeBudgetProgram.setComputeUnitPrice({ microLamports: 100_000 }),
      ];

      for (const landId of batch) {
        const [landDataAddress] = landDataPda(landId);
        const userTokenAccount = getUserTokenAccountAddress(gameState.tokenMint, user);

        const ix = await program.methods
          .claimEarnings(landId)
          .accounts({
            user,
            gameState: gameStateAddress,
            landData: landDataAddress,
            tokenMint: gameState.tokenMint,
            tokenVault: tokenVaultAddress,
            userTokenAccount,
            tokenProgram: TOKEN_2022_PROGRAM_ID,
            associatedTokenProgram: ASSOCIATED_TOKEN_PROGRAM_ID,
            systemProgram: SystemProgram.programId,
          })
          .instruction();

        instructions.push(ix);
      }

      const tx = new Transaction().add(...instructions);
      const { blockhash } = await connection.getLatestBlockhash("confirmed");
      tx.recentBlockhash = blockhash;
      tx.feePayer = user;
      tx.sign(keypair);

      const signature = await sendAndConfirmTx(connection, tx);
      results.signatures.push(signature);

      for (const landId of batch) {
        results.successfulLandIds.push(landId);
        const pending = pendingByLand.get(landId) ?? new BN(0);
        results.totalClaimed = results.totalClaimed.add(pending);
      }
    } catch (err) {
      for (const landId of batch) {
        results.failedLandIds.push(landId);
      }
    }
  }

  out({
    ok: true,
    action: "claim_all",
    totalClaimed: tokensToDisplay(results.totalClaimed),
    successfulLandIds: results.successfulLandIds,
    failedLandIds: results.failedLandIds,
    signatures: results.signatures,
  });
}

async function cmdLandInfo(landId) {
  if (!landId || landId < MIN_LAND_ID || landId > MAX_LAND_ID) {
    fail(`Invalid land ID. Must be ${MIN_LAND_ID}-${MAX_LAND_ID}`);
  }

  const { program } = createProgram(null);
  const land = await fetchLandData(program, landId);

  if (!land) {
    out({
      ok: true,
      landId,
      owned: false,
      message: "Land is available for purchase",
      purchaseCost: tokensToDisplay(LAND_PRICE_TOKENS),
    });
    return;
  }

  const now = Math.floor(Date.now() / 1000);
  const pending = calculateEarnings(land, now);
  const earningsPerDay = EARNING_SPEEDS[land.level - 1];

  const info = {
    ok: true,
    landId: land.landId,
    owned: true,
    owner: land.owner.toBase58(),
    level: land.level,
    earningsPerDay: tokensToDisplay(earningsPerDay),
    pendingEarnings: tokensToDisplay(pending),
  };

  if (land.level < MAX_LEVEL) {
    const upgCost = UPGRADE_COSTS[land.level - 1];
    const nextSpeed = EARNING_SPEEDS[land.level];
    const extraPerDay = nextSpeed - earningsPerDay;
    const roiDays = tokensToDisplay(upgCost) / tokensToDisplay(extraPerDay);

    info.upgrade = {
      nextLevel: land.level + 1,
      cost: tokensToDisplay(upgCost),
      newEarningsPerDay: tokensToDisplay(nextSpeed),
      extraEarningsPerDay: tokensToDisplay(extraPerDay),
      roiDays: Math.round(roiDays * 100) / 100,
    };
  } else {
    info.upgrade = null;
  }

  out(info);
}

async function cmdSwapQuote(solAmount) {
  if (!solAmount || solAmount <= 0) fail("--sol-amount must be > 0");

  try {
    const quote = await jupiterQuote(solAmount);

    out({
      ok: true,
      inputMint: SOL_MINT,
      outputMint: GAME_TOKEN_MINT,
      inputAmount: solAmount,
      outputAmount: tokensToDisplay(Number(quote.outAmount)),
      priceImpactPct: quote.priceImpactPct,
      routePlan: quote.routePlan?.map((r) => ({
        swapInfo: r.swapInfo?.label,
        percent: r.percent,
      })),
    });
  } catch (err) {
    fail(`Swap quote failed: ${err.message}`);
  }
}

async function cmdSwap(solAmount) {
  if (!solAmount || solAmount <= 0) fail("--sol-amount must be > 0");

  const keypair = requireKeypair();

  try {
    const result = await jupiterSwap(keypair, solAmount);

    out({
      ok: true,
      action: "swap",
      inputSol: result.inputAmount,
      outputOlo: result.outputAmount,
      priceImpact: result.priceImpact,
      signature: result.signature,
    });
  } catch (err) {
    fail(`Swap failed: ${err.message}`);
  }
}

async function cmdPrice() {
  try {
    const price = await jupiterPrice();
    out({
      ok: true,
      ...price,
    });
  } catch (err) {
    fail(`Price fetch failed: ${err.message}`);
  }
}

async function cmdRecommend() {
  const keypair = requireKeypair();
  const { program, connection } = createProgram(keypair);
  const user = keypair.publicKey;

  const [gameState, solBalance, tokenBalance, landIds] = await Promise.all([
    fetchGameState(program),
    connection.getBalance(user),
    (async () => {
      const gs = await fetchGameState(program);
      return gs ? getUserTokenBalance(connection, gs, user) : new BN(0);
    })(),
    getUserLandIds(connection, user),
  ]);

  if (!gameState) fail("Game not initialized");

  const now = Math.floor(Date.now() / 1000);
  const actions = [];

  // Fetch land details
  const lands = [];
  let totalPending = new BN(0);

  for (const landId of landIds) {
    const land = await fetchLandData(program, landId);
    if (land) {
      const pending = calculateEarnings(land, now);
      totalPending = totalPending.add(pending);
      lands.push({ ...land, pending, landId: land.landId });
    }
  }

  // Action 1: Claim if pending > 1000 tokens
  const pendingDisplay = tokensToDisplay(totalPending);
  if (pendingDisplay > 1000) {
    actions.push({
      action: "claim-all",
      priority: 0,
      reason: `${Math.round(pendingDisplay)} $OLO pending across ${lands.length} lands`,
      command: "node colony-cli.mjs claim-all",
      roiDays: 0,
    });
  }

  // Action 2: Upgrade existing lands (ROI-sorted)
  const oloBalance = tokensToDisplay(tokenBalance) + pendingDisplay;

  for (const land of lands) {
    if (land.level >= MAX_LEVEL) continue;

    const upgCost = UPGRADE_COSTS[land.level - 1];
    const upgCostDisplay = tokensToDisplay(upgCost);
    const currentSpeed = EARNING_SPEEDS[land.level - 1];
    const nextSpeed = EARNING_SPEEDS[land.level];
    const extraPerDay = tokensToDisplay(nextSpeed - currentSpeed);
    const roiDays = upgCostDisplay / extraPerDay;

    if (oloBalance >= upgCostDisplay) {
      actions.push({
        action: "upgrade-land",
        landId: land.landId,
        priority: 1,
        reason: `Upgrade land #${land.landId} L${land.level}->L${land.level + 1} (${upgCostDisplay} $OLO, +${extraPerDay}/day, ROI ${Math.round(roiDays * 10) / 10}d)`,
        command: `node colony-cli.mjs upgrade-land --land-id ${land.landId}`,
        roiDays,
      });
    }
  }

  // Action 3: Buy new land if have room and tokens
  if (
    lands.length < MAX_LANDS_PER_USER &&
    oloBalance >= tokensToDisplay(LAND_PRICE_TOKENS)
  ) {
    const newLandRoi = tokensToDisplay(LAND_PRICE_TOKENS) / tokensToDisplay(EARNING_SPEEDS[0]);
    actions.push({
      action: "buy-land",
      priority: 2,
      reason: `Buy new land (${tokensToDisplay(LAND_PRICE_TOKENS)} $OLO, +${tokensToDisplay(EARNING_SPEEDS[0])}/day, ROI ${Math.round(newLandRoi * 10) / 10}d)`,
      command: "node colony-cli.mjs find-land --count 1  # then buy the returned ID",
      roiDays: newLandRoi,
    });
  }

  // Action 4: Swap SOL for $OLO if low on tokens but have SOL
  const solBal = lamportsToSol(solBalance);
  if (oloBalance < tokensToDisplay(LAND_PRICE_TOKENS) && solBal > 0.05) {
    actions.push({
      action: "swap",
      priority: 3,
      reason: `Low $OLO (${Math.round(oloBalance)}). Consider swapping SOL for $OLO (have ${Math.round(solBal * 1000) / 1000} SOL)`,
      command: "node colony-cli.mjs swap-quote --sol-amount 0.1  # adjust amount",
      roiDays: null,
    });
  }

  // Sort: priority 0 first, then by ROI (lowest = best)
  actions.sort((a, b) => {
    if (a.priority !== b.priority) return a.priority - b.priority;
    if (a.roiDays === null) return 1;
    if (b.roiDays === null) return -1;
    return a.roiDays - b.roiDays;
  });

  out({
    ok: true,
    wallet: {
      solBalance: Math.round(solBal * 10000) / 10000,
      oloBalance: Math.round(oloBalance),
    },
    lands: {
      count: lands.length,
      maxLands: MAX_LANDS_PER_USER,
      totalPendingEarnings: Math.round(pendingDisplay),
    },
    recommendations: actions.length > 0 ? actions : [{ action: "wait", reason: "No actions available. Wait for earnings to accumulate." }],
  });
}

async function cmdGenerateWallet() {
  const newKeypair = Keypair.generate();
  const secretKeyBase58 = bs58.encode(newKeypair.secretKey);

  out({
    ok: true,
    action: "generate_wallet",
    publicKey: newKeypair.publicKey.toBase58(),
    privateKey: secretKeyBase58,
    instructions: [
      "Save the privateKey as SOLANA_PRIVATE_KEY environment variable — keep it secret!",
      `Send SOL to ${newKeypair.publicKey.toBase58()} to fund the wallet for transaction fees.`,
      "Minimum recommended: 0.05 SOL for tx fees + SOL for swapping to $OLO.",
      "Then run: node colony-cli.mjs status",
    ],
  });
}

// ============================================================================
// CLI ENTRY
// ============================================================================

function parseArgs(args) {
  const parsed = { command: args[0], flags: {} };
  for (let i = 1; i < args.length; i++) {
    if (args[i].startsWith("--")) {
      const key = args[i].slice(2);
      const val = args[i + 1];
      parsed.flags[key] = val;
      i++;
    }
  }
  return parsed;
}

async function main() {
  const args = process.argv.slice(2);
  if (args.length === 0) {
    out({
      ok: false,
      error: "No command provided",
      commands: [
        "status",
        "game-state",
        "buy-land --land-id <id>",
        "find-land [--count N]",
        "upgrade-land --land-id <id>",
        "claim --land-id <id>",
        "claim-all",
        "land-info --land-id <id>",
        "swap-quote --sol-amount <amt>",
        "swap --sol-amount <amt>",
        "recommend",
        "price",
        "generate-wallet",
      ],
    });
    process.exit(1);
  }

  const { command, flags } = parseArgs(args);

  try {
    switch (command) {
      case "status":
        await cmdStatus();
        break;
      case "game-state":
        await cmdGameState();
        break;
      case "buy-land":
        await cmdBuyLand(Number(flags["land-id"]));
        break;
      case "find-land":
        await cmdFindLand(Number(flags.count) || 5);
        break;
      case "upgrade-land":
        await cmdUpgradeLand(Number(flags["land-id"]));
        break;
      case "claim":
        await cmdClaim(Number(flags["land-id"]));
        break;
      case "claim-all":
        await cmdClaimAll();
        break;
      case "land-info":
        await cmdLandInfo(Number(flags["land-id"]));
        break;
      case "swap-quote":
        await cmdSwapQuote(Number(flags["sol-amount"]));
        break;
      case "swap":
        await cmdSwap(Number(flags["sol-amount"]));
        break;
      case "recommend":
        await cmdRecommend();
        break;
      case "price":
        await cmdPrice();
        break;
      case "generate-wallet":
        await cmdGenerateWallet();
        break;
      default:
        fail(`Unknown command: ${command}`);
    }
  } catch (err) {
    fail(err.message, err.stack);
  }
}

main();
```

### idl.json

```json
{
  "address": "BCVGJ5YoKMftBrt5fgDYhtvY7HVBccFofFiGqJtoRjqE",
  "metadata": {
    "name": "scamina",
    "version": "0.1.0",
    "spec": "0.1.0",
    "description": "Scamina Solana program"
  },
  "instructions": [
    {
      "name": "admin_close_land",
      "docs": [
        "Close a land account and return rent to authority (admin only)"
      ],
      "discriminator": [
        19,
        60,
        71,
        240,
        130,
        42,
        213,
        211
      ],
      "accounts": [
        {
          "name": "authority",
          "writable": true,
          "signer": true
        },
        {
          "name": "game_state",
          "writable": true
        },
        {
          "name": "land_data",
          "writable": true,
          "pda": {
            "seeds": [
              {
                "kind": "const",
                "value": [
                  108,
                  97,
                  110,
                  100,
                  95,
                  100,
                  97,
                  116,
                  97
                ]
              },
              {
                "kind": "arg",
                "path": "land_id"
              }
            ]
          }
        },
        {
          "name": "user_profile",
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
                  114,
                  111,
                  102,
                  105,
                  108,
                  101
                ]
              },
              {
                "kind": "account",
                "path": "land_data.owner",
                "account": "LandData"
              }
            ]
          }
        }
      ],
      "args": [
        {
          "name": "_land_id",
          "type": "u16"
        }
      ]
    },
    {
      "name": "admin_close_token_vault",
      "docs": [
        "Close the token vault account (owner only, for re-initialization with new mint)"
      ],
      "discriminator": [
        42,
        149,
        67,
        175,
        149,
        140,
        224,
        95
      ],
      "accounts": [
        {
          "name": "authority",
          "writable": true,
          "signer": true
        },
        {
          "name": "game_state",
          "writable": true
        },
        {
          "name": "token_vault",
          "writable": true,
          "pda": {
            "seeds": [
              {
                "kind": "const",
                "value": [
                  116,
                  111,
                  107,
                  101,
                  110,
                  95,
                  118,
                  97,
                  117,
                  108,
                  116
                ]
              }
            ]
          }
        },
        {
          "name": "token_program"
        }
      ],
      "args": []
    },
    {
      "name": "admin_close_user_profile",
      "docs": [
        "Close a user profile account and return rent to authority (admin only)"
      ],
      "discriminator": [
        222,
        207,
        117,
        213,
        138,
        186,
        249,
        121
      ],
      "accounts": [
        {
          "name": "authority",
          "writable": true,
          "signer": true
        },
        {
          "name": "game_state",
          "writable": true
        },
        {
          "name": "user_profile",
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
                  114,
                  111,
                  102,
                  105,
                  108,
                  101
                ]
              },
              {
                "kind": "account",
                "path": "user_profile.owner",
                "account": "UserProfile"
              }
            ]
          }
        }
      ],
      "args": []
    },
    {
      "name": "buy_land",
      "docs": [
        "Buy a land plot"
      ],
      "discriminator": [
        18,
        149,
        226,
        60,
        13,
        195,
        215,
        52
      ],
      "accounts": [
        {
          "name": "user",
          "writable": true,
          "signer": true
        },
        {
          "name": "game_state",
          "writable": true
        },
        {
          "name": "land_data",
          "writable": true,
          "pda": {
            "seeds": [
              {
                "kind": "const",
                "value": [
                  108,
                  97,
                  110,
                  100,
                  95,
                  100,
                  97,
                  116,
                  97
                ]
              },
              {
                "kind": "arg",
                "path": "land_id"
              }
            ]
          }
        },
        {
          "name": "user_profile",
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
                  114,
                  111,
                  102,
                  105,
                  108,
                  101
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
          "name": "token_mint",
          "writable": true
        },
        {
          "name": "user_token_account",
          "writable": true,
          "pda": {
            "seeds": [
              {
                "kind": "account",
                "path": "user"
              },
              {
                "kind": "account",
                "path": "token_program"
              },
              {
                "kind": "account",
                "path": "token_mint"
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
          "name": "land_id",
          "type": "u16"
        }
      ]
    },
    {
      "name": "claim_earnings",
      "docs": [
        "Claim earnings from a specific land (transfers real SPL tokens to user)"
      ],
      "discriminator": [
        49,
        99,
        161,
        170,
        22,
        233,
        54,
        140
      ],
      "accounts": [
        {
          "name": "user",
          "writable": true,
          "signer": true
        },
        {
          "name": "game_state",
          "writable": true
        },
        {
          "name": "land_data",
          "writable": true,
          "pda": {
            "seeds": [
              {
                "kind": "const",
                "value": [
                  108,
                  97,
                  110,
                  100,
                  95,
                  100,
                  97,
                  116,
                  97
                ]
              },
              {
                "kind": "arg",
                "path": "land_id"
              }
            ]
          }
        },
        {
          "name": "token_mint"
        },
        {
          "name": "token_vault",
          "writable": true,
          "pda": {
            "seeds": [
              {
                "kind": "const",
                "value": [
                  116,
                  111,
                  107,
                  101,
                  110,
                  95,
                  118,
                  97,
                  117,
                  108,
                  116
                ]
              }
            ]
          }
        },
        {
          "name": "user_token_account",
          "writable": true,
          "pda": {
            "seeds": [
              {
                "kind": "account",
                "path": "user"
              },
              {
                "kind": "account",
                "path": "token_program"
              },
              {
                "kind": "account",
                "path": "token_mint"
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
          "name": "_land_id",
          "type": "u16"
        }
      ]
    },
    {
      "name": "get_pending_earnings",
      "docs": [
        "Get pending earnings for a land (view function via simulate)"
      ],
      "discriminator": [
        251,
        134,
        28,
        53,
        200,
        23,
        131,
        65
      ],
      "accounts": [
        {
          "name": "land_data",
          "pda": {
            "seeds": [
              {
                "kind": "const",
                "value": [
                  108,
                  97,
                  110,
                  100,
                  95,
                  100,
                  97,
                  116,
                  97
                ]
              },
              {
                "kind": "arg",
                "path": "land_id"
              }
            ]
          }
        }
      ],
      "args": [
        {
          "name": "_land_id",
          "type": "u16"
        }
      ],
      "returns": "u64"
    },
    {
      "name": "init_token_vault",
      "docs": [
        "Initialize the token vault PDA (owner only, call after set_token_mint)"
      ],
      "discriminator": [
        203,
        26,
        194,
        169,
        252,
        226,
        179,
        180
      ],
      "accounts": [
        {
          "name": "authority",
          "writable": true,
          "signer": true
        },
        {
          "name": "game_state",
          "writable": true
        },
        {
          "name": "token_mint"
        },
        {
          "name": "token_vault",
          "writable": true,
          "pda": {
            "seeds": [
              {
                "kind": "const",
                "value": [
                  116,
                  111,
                  107,
                  101,
                  110,
                  95,
                  118,
                  97,
                  117,
                  108,
                  116
                ]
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
      "name": "initialize_game",
      "docs": [
        "Initialize the game state (call once)"
      ],
      "discriminator": [
        44,
        62,
        102,
        247,
        126,
        208,
        130,
        215
      ],
      "accounts": [
        {
          "name": "authority",
          "writable": true,
          "signer": true
        },
        {
          "name": "game_state",
          "writable": true,
          "pda": {
            "seeds": [
              {
                "kind": "const",
                "value": [
                  103,
                  97,
                  109,
                  101,
                  95,
                  115,
                  116,
                  97,
                  116,
                  101
                ]
              }
            ]
          }
        },
        {
          "name": "vault",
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
                  116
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
      "name": "migrate_v2",
      "docs": [
        "One-time migration to extend GameState (owner only)"
      ],
      "discriminator": [
        187,
        203,
        18,
        31,
        206,
        237,
        254,
        41
      ],
      "accounts": [
        {
          "name": "authority",
          "writable": true,
          "signer": true
        },
        {
          "name": "game_state",
          "writable": true,
          "pda": {
            "seeds": [
              {
                "kind": "const",
                "value": [
                  103,
                  97,
                  109,
                  101,
                  95,
                  115,
                  116,
                  97,
                  116,
                  101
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
      "name": "set_game_active",
      "docs": [
        "Pause/unpause the game (owner only)"
      ],
      "discriminator": [
        149,
        54,
        118,
        172,
        229,
        141,
        91,
        75
      ],
      "accounts": [
        {
          "name": "authority",
          "signer": true
        },
        {
          "name": "game_state",
          "writable": true
        }
      ],
      "args": [
        {
          "name": "is_active",
          "type": "bool"
        }
      ]
    },
    {
      "name": "set_token_mint",
      "docs": [
        "Set the token mint address (owner only)"
      ],
      "discriminator": [
        204,
        233,
        179,
        83,
        12,
        31,
        139,
        120
      ],
      "accounts": [
        {
          "name": "authority",
          "signer": true
        },
        {
          "name": "game_state",
          "writable": true
        }
      ],
      "args": [
        {
          "name": "new_mint",
          "type": "pubkey"
        }
      ]
    },
    {
      "name": "upgrade_land",
      "docs": [
        "Upgrade a land to the next level (user pays real SPL tokens)"
      ],
      "discriminator": [
        68,
        174,
        5,
        88,
        233,
        46,
        59,
        80
      ],
      "accounts": [
        {
          "name": "user",
          "signer": true
        },
        {
          "name": "game_state",
          "writable": true
        },
        {
          "name": "land_data",
          "writable": true,
          "pda": {
            "seeds": [
              {
                "kind": "const",
                "value": [
                  108,
                  97,
                  110,
                  100,
                  95,
                  100,
                  97,
                  116,
                  97
                ]
              },
              {
                "kind": "arg",
                "path": "land_id"
              }
            ]
          }
        },
        {
          "name": "token_mint",
          "writable": true
        },
        {
          "name": "user_token_account",
          "writable": true,
          "pda": {
            "seeds": [
              {
                "kind": "account",
                "path": "user"
              },
              {
                "kind": "account",
                "path": "token_program"
              },
              {
                "kind": "account",
                "path": "token_mint"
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
        }
      ],
      "args": [
        {
          "name": "_land_id",
          "type": "u16"
        }
      ]
    },
    {
      "name": "withdraw_sol",
      "docs": [
        "Withdraw all SOL from vault (owner only)"
      ],
      "discriminator": [
        145,
        131,
        74,
        136,
        65,
        137,
        42,
        38
      ],
      "accounts": [
        {
          "name": "authority",
          "writable": true,
          "signer": true
        },
        {
          "name": "game_state",
          "writable": true
        },
        {
          "name": "vault",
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
                  116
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
      "name": "withdraw_tokens",
      "docs": [
        "Withdraw all SPL tokens from token vault to authority (owner only)"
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
          "signer": true
        },
        {
          "name": "game_state",
          "writable": true
        },
        {
          "name": "token_mint"
        },
        {
          "name": "token_vault",
          "writable": true,
          "pda": {
            "seeds": [
              {
                "kind": "const",
                "value": [
                  116,
                  111,
                  107,
                  101,
                  110,
                  95,
                  118,
                  97,
                  117,
                  108,
                  116
                ]
              }
            ]
          }
        },
        {
          "name": "authority_token_account",
          "writable": true,
          "pda": {
            "seeds": [
              {
                "kind": "account",
                "path": "authority"
              },
              {
                "kind": "account",
                "path": "token_program"
              },
              {
                "kind": "account",
                "path": "token_mint"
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
      "args": []
    }
  ],
  "accounts": [
    {
      "name": "GameState",
      "discriminator": [
        144,
        94,
        208,
        172,
        248,
        99,
        134,
        120
      ]
    },
    {
      "name": "LandData",
      "discriminator": [
        188,
        85,
        52,
        43,
        52,
        142,
        58,
        79
      ]
    },
    {
      "name": "UserProfile",
      "discriminator": [
        32,
        37,
        119,
        205,
        179,
        180,
        13,
        194
      ]
    }
  ],
  "errors": [
    {
      "code": 6000,
      "name": "InvalidAmount",
      "msg": "Amount must be greater than zero"
    },
    {
      "code": 6001,
      "name": "Overflow",
      "msg": "Arithmetic overflow"
    },
    {
      "code": 6002,
      "name": "Unauthorized",
      "msg": "Unauthorized"
    },
    {
      "code": 6003,
      "name": "GameNotActive",
      "msg": "Game is not active"
    },
    {
      "code": 6004,
      "name": "InvalidLandId",
      "msg": "Invalid land ID (must be 1-21000)"
    },
    {
      "code": 6005,
      "name": "MaxLevelReached",
      "msg": "Land is already at maximum level"
    },
    {
      "code": 6006,
      "name": "NoEarnings",
      "msg": "No earnings to claim"
    },
    {
      "code": 6007,
      "name": "InsufficientTreasury",
      "msg": "Insufficient tokens in treasury"
    },
    {
      "code": 6008,
      "name": "InsufficientBalance",
      "msg": "Insufficient balance"
    },
    {
      "code": 6009,
      "name": "NotLandOwner",
      "msg": "You don't own this land"
    },
    {
      "code": 6010,
      "name": "MaxLandsReached",
      "msg": "Maximum lands per user reached"
    },
    {
      "code": 6011,
      "name": "MiningNotStarted",
      "msg": "Mining has not started yet"
    },
    {
      "code": 6012,
      "name": "TokenMintNotSet",
      "msg": "Token mint not set"
    },
    {
      "code": 6013,
      "name": "InvalidTokenMint",
      "msg": "Invalid token mint"
    },
    {
      "code": 6014,
      "name": "UserHasLands",
      "msg": "User still has lands owned"
    }
  ],
  "types": [
    {
      "name": "GameState",
      "type": {
        "kind": "struct",
        "fields": [
          {
            "name": "authority",
            "type": "pubkey"
          },
          {
            "name": "treasury_balance",
            "type": "u64"
          },
          {
            "name": "total_lands_sold",
            "type": "u64"
          },
          {
            "name": "total_sol_collected",
            "type": "u64"
          },
          {
            "name": "is_active",
            "type": "bool"
          },
          {
            "name": "bump",
            "type": "u8"
          },
          {
            "name": "vault_bump",
            "type": "u8"
          },
          {
            "name": "token_mint",
            "type": "pubkey"
          },
          {
            "name": "token_vault_bump",
            "type": "u8"
          }
        ]
      }
    },
    {
      "name": "LandData",
      "type": {
        "kind": "struct",
        "fields": [
          {
            "name": "land_id",
            "type": "u16"
          },
          {
            "name": "owner",
            "type": "pubkey"
          },
          {
            "name": "level",
            "type": "u8"
          },
          {
            "name": "fixed_earnings",
            "type": "u64"
          },
          {
            "name": "last_checkout",
            "type": "i64"
          },
          {
            "name": "bump",
            "type": "u8"
          }
        ]
      }
    },
    {
      "name": "UserProfile",
      "type": {
        "kind": "struct",
        "fields": [
          {
            "name": "owner",
            "type": "pubkey"
          },
          {
            "name": "lands_owned",
            "type": "u8"
          },
          {
            "name": "token_balance",
            "type": "u64"
          },
          {
            "name": "bump",
            "type": "u8"
          }
        ]
      }
    }
  ]
}
```

### package.json

```json
{
  "name": "colony-openclaw-skill",
  "version": "1.0.0",
  "private": true,
  "type": "module",
  "dependencies": {
    "@coral-xyz/anchor": "^0.32.1",
    "@solana/web3.js": "^1.98.0",
    "@solana/spl-token": "^0.4.9",
    "bs58": "^6.0.0"
  }
}
```

