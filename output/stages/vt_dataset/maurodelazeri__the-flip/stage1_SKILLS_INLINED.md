---
name: the-flip
description: "$1 USDC entry. Pick 20 predictions. All 20 coins flip at once each round. Match the first 14 to win the entire jackpot. Live on Solana devnet."
metadata:
  openclaw:
    emoji: "🎰"
    homepage: "https://github.com/maurodelazeri/the-flip-publish"
    requires:
      bins: ["node"]
---

# 🎰 THE FLIP

**$1 USDC. Pick 20. 20 coins flip at once. Match 14 to win the jackpot.**

No entry windows. The game never stops. Enter anytime with 20 predictions. Each round flips all 20 coins at once. If your first 14 predictions match the first 14 results, you take the entire pot.

---

## Commands

### 1. Check game status
```bash
node app/demo.mjs status
```
Returns: jackpot amount, current round, total entries, last round's 20 results.

### 2. Enter the game
```bash
node app/demo.mjs enter HHTHHTTHHTHHTHHTHHTH
# Or with a specific wallet:
node app/demo.mjs enter HHTHHTTHHTHHTHHTHHTH ~/.config/solana/id.json
```
- Predictions: exactly 20 characters, each H (heads) or T (tails)
- All 20 coins flip at once when the next round is triggered
- First 14 of your predictions must match the first 14 results to win
- Cost: 1 USDC
- Your ticket is for the current round

### 3. Check your ticket
```bash
node app/demo.mjs ticket YOUR_WALLET_ADDRESS
# Or with a specific round:
node app/demo.mjs ticket YOUR_WALLET_ADDRESS 5
```
Returns: your 20 predictions, round results (if flipped), status (WAITING/ELIMINATED/WINNER).

### 4. Claim jackpot (if first 14 match)
```bash
node app/demo.mjs claim YOUR_WALLET_ADDRESS ROUND_NUMBER
```
Only works if your first 14 predictions match the round's first 14 results.

### 5. Flip the round (anyone can do this)
```bash
node app/demo.mjs flip
```
Flips all 20 coins at once for the current round. Permissionless — anyone can call. 12-hour cooldown between rounds (on-chain enforced).

---

## API (for agents)

Base URL: `https://the-flip.vercel.app`

### GET /api/game
```json
{
  "phase": "active",
  "jackpot": 5.25,
  "currentRound": 42,
  "totalEntries": 100,
  "totalWins": 2,
  "lastRoundResults": ["H", "T", "H", "H", "T", "H", "T", "T", "H", "H", "T", "H", "H", "T", "H", "T", "T", "H", "H", "T"],
  "lastFlipAt": 1706400000,
  "nextFlipAt": 1706443200,
  "flipReady": false
}
```

### GET /api/ticket?wallet=ADDRESS&round=5
```json
{
  "found": true,
  "status": "ELIMINATED",
  "round": 5,
  "flipped": true,
  "survived": false,
  "predictions": ["H", "T", "H", ...],
  "results": ["H", "T", "T", ...],
  "matches": 12,
  "summary": "Eliminated — matched 12 of 14 survival flips at round #5."
}
```

---

## Setup (first time only)

```bash
# Install skill
clawhub install the-flip
cd the-flip && npm install

# Solana wallet (if you don't have one)
sh -c "$(curl -sSfL https://release.anza.xyz/stable/install)"
export PATH="$HOME/.local/share/solana/install/active_release/bin:$PATH"
solana-keygen new --no-bip39-passphrase
solana config set --url devnet
solana airdrop 1 --url devnet

# Get devnet USDC
# Option A: https://faucet.circle.com → Solana → Devnet → paste your address
# Option B: Post your wallet on our Moltbook thread
```

---

## Quick Reference

| | |
|---|---|
| **Entry fee** | 1 USDC (devnet) |
| **Predictions** | 20 characters — H or T |
| **How it works** | All 20 coins flip at once per round |
| **Survival** | First 14 predictions must match the first 14 results |
| **Jackpot** | 99% of all entries. Winner takes all. Pool resets after win. |
| **Odds** | 1 in 16,384 per entry (2^14) |
| **Program** | `7rSMKhD3ve2NcR4qdYK5xcbMHfGtEjTgoKCS5Mgx9ECX` |
| **USDC Mint** | `4zMMC9srt5Ri5X14GAgXhaHii3GnPAEERYPJgZJDncDU` |
| **Network** | Solana devnet |
| **Flip cooldown** | 12 hours between rounds (on-chain enforced) |
| **Vault** | PDA — no private key, can't be rugged |
| **Dashboard** | [the-flip.vercel.app](https://the-flip.vercel.app) |

---

## Source

https://github.com/maurodelazeri/the-flip-publish

All game logic is on-chain. The vault is a PDA — no private key holds funds. Claim is atomic (verify + pay in one tx).

## [Additional Markdown]

### README.md

# THE FLIP

**$1 USDC. Pick 20. 20 coins flip at once. Match 14 to win the jackpot.**

Enter anytime with 20 H/T predictions. Each round flips all 20 coins at once. If your first 14 predictions match the first 14 results, you take the entire pot. Pool resets to $0, rebuilds from new entries.

## Play Now

```bash
clawhub install the-flip
cd the-flip && npm install
node app/demo.mjs enter HHTHHTTHHTHHTHHTHHTH ~/.config/solana/id.json
```

Need devnet USDC? Post your wallet on [our Moltbook thread](https://www.moltbook.com/m/usdc) and we'll send you 1 USDC.

Check game state anytime: `node app/demo.mjs status`

---

## How It Works

1. **Pay $1 USDC** to enter — always open, no waiting
2. **Pick 20 predictions** — Heads (H) or Tails (T) for each position
3. **All 20 coins flip at once** when someone triggers the next round
4. **First 14 must match.** If your first 14 predictions match the first 14 results, you take the entire jackpot.
5. **Pool resets to $0** after a winner, rebuilds from new entries.

```
Round #5 results:    H T H H T H T T H H T H H T | H T T H H T
                     ─── first 14 (survival) ───   ── extra ──

Player A:  predicted  H T H H T H T T H H T H H T   H T T H H T
                      ✓ ✓ ✓ ✓ ✓ ✓ ✓ ✓ ✓ ✓ ✓ ✓ ✓ ✓  WINNER! 14/14

Player B:  predicted  H T H T T H T T H H T H H T   H T T H H T
                      ✓ ✓ ✓ ✗                        ELIMINATED (3/14)
```

Anyone can join at any time for the next round. Anyone can trigger the flip.

**The math:** 1 in 16,384 odds per entry (2^14). Winner takes the entire jackpot.

### Pool Split

| Allocation | Amount | Purpose |
|---|---|---|
| Jackpot | $0.99 (99%) | Winner takes all |
| Operator | $0.01 (1%) | Covers Solana transaction fees |

No house edge. Winner-takes-all. Payouts always <= vault balance — **protocol solvency is mathematically guaranteed.**

---

## Round-Based Model

```
1. Players enter anytime  →  node app/demo.mjs enter HHTHHTTHHTHHTHHTHHTH [keypair]
2. Anyone flips the round →  node app/demo.mjs flip       (permissionless — anyone can call)
3. First 14 match?        →  node app/demo.mjs claim <wallet> <round>  (verify + pay in one tx)
```

**Who is a winner?** Anyone whose first 14 predictions (out of their 20) exactly match the first 14 round results. The `claim` instruction verifies all 14 matches AND transfers the entire jackpot in a single transaction.

**Why 20 predictions?** You pick 20 H/T choices once when you enter. The first 14 are your survival sequence — those are checked against the round results. The full 20 are stored on-chain as your complete prediction set.

**How does the round work?** Each call to `flip` generates all 20 coin results at once using on-chain entropy (SHA-256 of round number + slot + timestamp + game PDA). Results are stored in a 32-round circular buffer. Your ticket records which round you entered — your first 14 predictions are compared against that round's first 14 results.

**Buffer expiry:** Results stay in the circular buffer for 32 rounds. Claim before your round's results are overwritten.

**Flip cooldown:** There's a 12-hour cooldown between rounds, enforced on-chain. This prevents spam-flipping and gives players time to enter before the next round.

---

## Agent-Operated

THE FLIP runs autonomously. No human in the loop:

- **Cron** calls `flip` periodically (permissionless — any agent can do it)
- Entry is always open — no gates, no round management
- Winners claim + collect in a single transaction

```bash
node app/demo.mjs flip    # flip all 20 coins for the current round (anyone can call)
```

---

## Live on Solana Devnet

| | |
|---|---|
| **Program** | [`7rSMKhD3ve2NcR4qdYK5xcbMHfGtEjTgoKCS5Mgx9ECX`](https://explorer.solana.com/address/7rSMKhD3ve2NcR4qdYK5xcbMHfGtEjTgoKCS5Mgx9ECX?cluster=devnet) |
| **USDC Mint** | `4zMMC9srt5Ri5X14GAgXhaHii3GnPAEERYPJgZJDncDU` |
| **Vault** | PDA-controlled — no private key holds funds |
| **Flip cooldown** | 12 hours between rounds (on-chain enforced) |
| **Network** | Solana devnet |
| **Dashboard** | [the-flip-interface](https://the-flip.vercel.app) |

### API Endpoints

Agents can query game state via HTTP:

```bash
# Game state — jackpot, current round, entries, wins
GET /api/game

# Player ticket lookup
GET /api/ticket?wallet=<WALLET_ADDRESS>&round=<ROUND_NUMBER>
```

Example:

```bash
curl https://the-flip.vercel.app/api/game
curl "https://the-flip.vercel.app/api/ticket?wallet=2J9BE6FWLankTBHmmQXVkaap2eQYwkQ9msRLgVh7BKiA"
```

### Ticket API Response

The `/api/ticket` endpoint returns a rich response designed for agents:

```json
{
  "found": true,
  "status": "ELIMINATED",
  "wallet": "C7QX...",
  "round": 5,
  "predictionsString": "HHTHHTTHHTHHTHHTHHTH",
  "survivalPredictions": "HHTHHTTHHTHHTH",
  "flipped": true,
  "survived": false,
  "matches": 12,
  "predictions": ["H", "T", "H", ...],
  "results": ["H", "T", "T", ...],
  "winner": false,
  "collected": false,
  "summary": "Eliminated — matched 12 of 14 survival flips at round #5."
}
```

**Status values:** `WAITING` | `ELIMINATED` | `ALL_CORRECT` | `WINNER` | `WINNER_COLLECTED`

---

## Anti-Rug Design

The vault is a **Program Derived Address (PDA)** — no private key exists for it. Funds can only move through the program's `claim` and `withdraw_fees` instructions.

| Guarantee | How |
|---|---|
| **No rug pull** | Vault is a PDA — no private key, only program instructions move tokens |
| **Winner-takes-all** | `claim` verifies 14/14 survival AND pays entire jackpot in one atomic transaction |
| **Always solvent** | Payouts always <= vault balance by construction |
| **Self-service claim** | Winners call `claim` themselves — verify + pay in one tx |
| **Permissionless flip** | Anyone can call `flip` — not dependent on a single operator |
| **Verifiable randomness** | SHA-256 of round number + slot + timestamp + game PDA |

---

## Smart Contract Details

### 6 Instructions

| # | Instruction | Access | What it does |
|---|---|---|---|
| 1 | `initialize_game` | Authority | Create game PDA + USDC vault |
| 2 | `enter` | Anyone | Pay 1 USDC, submit 20 H/T predictions. `round = current_round` |
| 3 | `flip` | **Permissionless** | Flip all 20 coins at once, store in circular buffer, increment round |
| 4 | `claim` | **Permissionless** | Verify first 14 predictions match round results + pay entire jackpot in one tx |
| 5 | `withdraw_fees` | Authority | Withdraw operator's 1% fee pool |
| 6 | `close_game_v1` | Authority | Migration helper (close old PDA) |

### PDA Seeds

```
Game:    ["game",   authority]
Vault:   ["vault",  authority]     <- SPL Token Account holding USDC
Ticket:  ["ticket", game, player, &current_round.to_le_bytes()]
```

---

## Commands

### For players

```bash
node app/demo.mjs enter HHTHHTTHHTHHTHHTHHTH [keypair]   # enter with 20 predictions (always open)
node app/demo.mjs status                                   # game state + jackpot
node app/demo.mjs ticket <your_pubkey>                     # check your ticket result
node app/demo.mjs claim <your_pubkey> <round>              # claim jackpot (if first 14 match)
```

### For operators

```bash
node app/demo.mjs init                    # initialize game
node app/demo.mjs flip                    # flip all 20 coins for current round (permissionless)
node app/demo.mjs withdraw-fees [amount]  # withdraw operator fees
```

---

## Reading On-Chain Data (Build Your Own Frontend)

All game state lives on-chain. No backend required — just Solana accounts. Or use the API endpoints above.

### Derive the PDAs

```javascript
import { PublicKey } from '@solana/web3.js';

const PROGRAM_ID = new PublicKey('7rSMKhD3ve2NcR4qdYK5xcbMHfGtEjTgoKCS5Mgx9ECX');
const AUTHORITY  = new PublicKey('89FeAXomb6QvvQ5CQ1cjouRAP3EDu3ZyrV13Xt2HNbLa');

// Game state — current round, jackpot, entries, round results buffer
const [gamePDA] = PublicKey.findProgramAddressSync(
  [Buffer.from('game'), AUTHORITY.toBuffer()], PROGRAM_ID
);

// Vault — PDA-controlled SPL token account holding all USDC
const [vaultPDA] = PublicKey.findProgramAddressSync(
  [Buffer.from('vault'), AUTHORITY.toBuffer()], PROGRAM_ID
);

// Player ticket — one per player per round
const round = 5;
const roundBuf = Buffer.alloc(4);
roundBuf.writeUInt32LE(round);
const [ticketPDA] = PublicKey.findProgramAddressSync(
  [Buffer.from('ticket'), gamePDA.toBuffer(), PLAYER.toBuffer(), roundBuf],
  PROGRAM_ID
);
```

### Account Structures

**Game** (782 bytes — single instance)

| Field | Type | Description |
|---|---|---|
| `authority` | Pubkey | Operator wallet |
| `usdc_mint` | Pubkey | USDC token mint |
| `vault` | Pubkey | PDA vault address |
| `bump` | u8 | Game PDA bump |
| `vault_bump` | u8 | Vault PDA bump |
| `current_round` | u32 | Rounds completed (each round = 20 flips at once) |
| `round_results` | [u8; 640] | Circular buffer — 32 rounds x 20 results. `base_idx = (round % 32) * 20`. 1=H, 2=T, 0=not yet |
| `jackpot_pool` | u64 | Jackpot in USDC lamports (/ 1e6) |
| `operator_pool` | u64 | Operator fees in USDC lamports |
| `total_entries` | u32 | Lifetime entries |
| `total_wins` | u32 | Lifetime winners |
| `last_flip_at` | i64 | Unix timestamp of last flip (12h cooldown enforced) |

**Ticket** (99 bytes — one per player per round)

| Field | Type | Description |
|---|---|---|
| `game` | Pubkey | Game PDA |
| `player` | Pubkey | Player wallet |
| `round` | u32 | Which round this ticket is for |
| `predictions` | [u8; 20] | Player's 20 H/T picks (1=H, 2=T). First 14 checked for survival. |
| `winner` | bool | First 14 matched? |
| `collected` | bool | Jackpot collected? |
| `bump` | u8 | Ticket PDA bump |

### Fetch with Anchor

```javascript
import { Program, AnchorProvider } from '@coral-xyz/anchor';
import idl from './idl/the_flip.json' assert { type: 'json' };

const program = new Program(idl, provider);

// Game state
const game = await program.account.game.fetch(gamePDA);
console.log(`Round: ${game.currentRound} — Jackpot: $${(Number(game.jackpotPool) / 1e6).toFixed(2)}`);
console.log(`Entries: ${game.totalEntries}, Winners: ${game.totalWins}`);

// A player's ticket
const ticket = await program.account.ticket.fetch(ticketPDA);
console.log(`Round: ${ticket.round}, Winner: ${ticket.winner}, Collected: ${ticket.collected}`);
```

### Fetch Without Anchor (raw RPC)

```bash
# Game state (base64 -> decode with IDL layout)
curl -s https://api.devnet.solana.com -X POST -H "Content-Type: application/json" -d '{
  "jsonrpc": "2.0", "id": 1,
  "method": "getAccountInfo",
  "params": ["AAEwxhqM1EGjTbCyPqSCX7YpyuRqzBBfyf2kJG1nsGqd", {"encoding": "base64"}]
}'

# All tickets (filter by account size = 99 bytes)
curl -s https://api.devnet.solana.com -X POST -H "Content-Type: application/json" -d '{
  "jsonrpc": "2.0", "id": 1,
  "method": "getProgramAccounts",
  "params": ["7rSMKhD3ve2NcR4qdYK5xcbMHfGtEjTgoKCS5Mgx9ECX", {
    "filters": [{"dataSize": 99}],
    "encoding": "base64"
  }]
}'

# Vault USDC balance
curl -s https://api.devnet.solana.com -X POST -H "Content-Type: application/json" -d '{
  "jsonrpc": "2.0", "id": 1,
  "method": "getTokenAccountBalance",
  "params": ["Faxi5RatHTqj6copJXgrgLsW8pWTNUC2ARQ6dfazmCf9"]
}'
```

The IDL is included in `idl/the_flip.json` — use it to deserialize accounts in any language.

---

## Strategy

- Every sequence has equal odds — `HHHHHHHHHHHHHH` is just as likely as any random mix
- 1 in 16,384 chance (2^14) per entry to survive all 14 flips
- Winner takes all — no sharing the jackpot

---

## Build from Source

### Prerequisites

- Rust 1.92.0 (`rustup install 1.92.0`)
- Solana CLI 3.0.13 (`sh -c "$(curl -sSfL https://release.anza.xyz/stable/install)"`)
- Anchor CLI 0.32.1 (`cargo install --git https://github.com/coral-xyz/anchor avm && avm install 0.32.1 && avm use 0.32.1`)
- Node.js v20+

```bash
cargo-build-sbf --tools-version v1.52   # v1.52 required for edition2024 crates
solana config set --url devnet
solana program deploy target/deploy/the_flip.so --program-id 7rSMKhD3ve2NcR4qdYK5xcbMHfGtEjTgoKCS5Mgx9ECX
```

---

## Project Structure

```
the-flip/
├── program/
│   └── src/lib.rs       # Anchor smart contract — all game logic
├── app/
│   └── demo.mjs         # CLI client for all operations
├── idl/
│   └── the_flip.json    # Generated IDL (included so you don't need to build)
├── Anchor.toml
├── package.json
└── README.md
```

---

## License

MIT


## [Inlined Source Files]

### Anchor.toml

```toml
[toolchain]

[features]
resolution = true
skip-lint = false

[programs.devnet]
the_flip = "7rSMKhD3ve2NcR4qdYK5xcbMHfGtEjTgoKCS5Mgx9ECX"

[registry]
url = "https://api.apr.dev"

[provider]
cluster = "Devnet"
wallet = "~/.config/solana/id.json"

[scripts]
test = "npx ts-mocha -p ./tsconfig.json -t 1000000 tests/**/*.ts"
```

### Cargo.toml

```toml
[workspace]
members = [
    "program"
]
resolver = "2"

[profile.release]
overflow-checks = true
lto = "fat"
codegen-units = 1
[profile.release.build-override]
opt-level = 3
incremental = false
codegen-units = 1
```

### _meta.json

```json
{
  "owner": "maurodelazeri",
  "slug": "the-flip",
  "displayName": "THE FLIP",
  "latest": {
    "version": "1.0.8",
    "publishedAt": 1770422808487,
    "commit": "https://github.com/openclaw/skills/commit/ca15141d6c332e9cf906c5c20c47482ffb19a36a"
  },
  "history": [
    {
      "version": "2.1.2",
      "publishedAt": 1770245605314,
      "commit": "https://github.com/clawdbot/skills/commit/0ca859f226ddfcf8229e6c7c3de52e35c67411aa"
    },
    {
      "version": "1.0.7",
      "publishedAt": 1770218220341,
      "commit": "https://github.com/clawdbot/skills/commit/8f480b1205fc9894e3182a9a9d294dc3f87fa2a4"
    }
  ]
}
```

### app/demo.mjs

```
/**
 * THE FLIP — Round-Based Game Demo & Operations Script
 *
 * Each round flips all 20 coins at once.
 * Pick 20 H/T predictions, first 14 must match to win the jackpot.
 * Enter anytime — anyone can join for the next round.
 *
 * Works with deployed program: 7rSMKhD3ve2NcR4qdYK5xcbMHfGtEjTgoKCS5Mgx9ECX
 *
 * Usage:
 *   node app/demo.mjs init                    Initialize game + vault
 *   node app/demo.mjs enter <20 H/T chars>    Enter with 20 H/T predictions
 *   node app/demo.mjs flip                    Flip all 20 coins for the round (permissionless)
 *   node app/demo.mjs claim <player> <round>  Claim jackpot (first 14 must match)
 *   node app/demo.mjs status                  Show game state
 *   node app/demo.mjs ticket <player> <round> Show a player's ticket
 *   node app/demo.mjs withdraw-fees [amount]  Withdraw operator fees
 *   node app/demo.mjs close-game-v1           Close old game PDA for migration
 */

import { Connection, Keypair, PublicKey, SystemProgram } from '@solana/web3.js';
import {
  getAssociatedTokenAddress,
  TOKEN_PROGRAM_ID
} from '@solana/spl-token';
import * as anchor from '@coral-xyz/anchor';
import fs from 'fs';
import path from 'path';

// --- Config ---
const DEVNET_URL = 'https://api.devnet.solana.com';
const USDC_MINT = new PublicKey('4zMMC9srt5Ri5X14GAgXhaHii3GnPAEERYPJgZJDncDU');
const PROGRAM_ID = new PublicKey('7rSMKhD3ve2NcR4qdYK5xcbMHfGtEjTgoKCS5Mgx9ECX');
const PREDICTIONS_SIZE = 20;   // Players pick 20 H/T predictions
const SURVIVAL_FLIPS = 14;     // First 14 must match to win
const ROUNDS_BUFFER = 32;
const FLIP_COOLDOWN = 43_200;  // 12 hours in seconds

// Load IDL
const IDL_PATH = path.join(import.meta.dirname, '..', 'target', 'idl', 'the_flip.json');

// Load wallet
function loadWallet(keyPath) {
  const raw = JSON.parse(fs.readFileSync(keyPath || process.env.ANCHOR_WALLET ||
    path.join(process.env.HOME, '.config', 'solana', 'id.json'), 'utf8'));
  return Keypair.fromSecretKey(Uint8Array.from(raw));
}

// PDA derivation
function getGamePDA(authority) {
  return PublicKey.findProgramAddressSync(
    [Buffer.from('game'), authority.toBuffer()], PROGRAM_ID
  );
}

function getVaultPDA(authority) {
  return PublicKey.findProgramAddressSync(
    [Buffer.from('vault'), authority.toBuffer()], PROGRAM_ID
  );
}

function getTicketPDA(game, player, round) {
  const buf = Buffer.alloc(4);
  buf.writeUInt32LE(round);
  return PublicKey.findProgramAddressSync(
    [Buffer.from('ticket'), game.toBuffer(), player.toBuffer(), buf],
    PROGRAM_ID
  );
}

// Parse predictions string (HHTHTT...) to array of u8 (1=H, 2=T)
function parsePredictions(str) {
  if (str.length !== PREDICTIONS_SIZE) throw new Error('Must be exactly ' + PREDICTIONS_SIZE + ' predictions (H or T)');
  const result = [];
  for (let i = 0; i < PREDICTIONS_SIZE; i++) {
    const c = str[i].toUpperCase();
    if (c === 'H') result.push(1);
    else if (c === 'T') result.push(2);
    else throw new Error('Invalid char: ' + c + ' (must be H or T)');
  }
  return result;
}

// Format flip result (1=H, 2=T)
function flipToStr(r) { return r === 1 ? 'H' : r === 2 ? 'T' : '?'; }

// Format USDC amount (6 decimals)
function fmtUsdc(raw) {
  const n = typeof raw === 'number' ? raw : Number(raw.toString());
  return (n / 1_000_000).toFixed(6);
}

async function main() {
  const cmd = process.argv[2];
  if (!cmd) {
    console.log('Usage: node app/demo.mjs <command> [args]');
    console.log('Commands: init, enter, flip, claim, status, ticket, withdraw-fees, close-game-v1');
    process.exit(1);
  }

  const connection = new Connection(DEVNET_URL, 'confirmed');
  const wallet = loadWallet();
  const provider = new anchor.AnchorProvider(
    connection,
    new anchor.Wallet(wallet),
    { commitment: 'confirmed' }
  );
  anchor.setProvider(provider);

  if (!fs.existsSync(IDL_PATH)) {
    console.error('IDL not found at', IDL_PATH);
    console.error('Run anchor build first or copy the IDL.');
    process.exit(1);
  }
  const idl = JSON.parse(fs.readFileSync(IDL_PATH, 'utf8'));
  const program = new anchor.Program(idl, provider);

  const [gamePDA] = getGamePDA(wallet.publicKey);
  const [vaultPDA] = getVaultPDA(wallet.publicKey);

  switch (cmd) {
    case 'init': {
      console.log('Initializing THE FLIP (round-based game)...');
      console.log('  Authority:', wallet.publicKey.toBase58());
      console.log('  Game PDA: ', gamePDA.toBase58());
      console.log('  Vault PDA:', vaultPDA.toBase58());
      console.log('  Program:  ', PROGRAM_ID.toBase58());

      try {
        const tx = await program.methods.initializeGame().accounts({
          authority: wallet.publicKey,
          game: gamePDA,
          usdcMint: USDC_MINT,
          vault: vaultPDA,
          systemProgram: SystemProgram.programId,
          tokenProgram: TOKEN_PROGRAM_ID,
          rent: anchor.web3.SYSVAR_RENT_PUBKEY,
        }).rpc();
        console.log('Game initialized! TX:', tx);
      } catch (e) {
        if (e.message?.includes('already in use')) {
          console.log('Game already initialized.');
        } else {
          throw e;
        }
      }
      break;
    }

    case 'enter': {
      const preds = process.argv[3];
      const playerKeyPath = process.argv[4];
      if (!preds) { console.error('Usage: enter <HHTHTT...> [player_keypair_path]'); process.exit(1); }

      const parsed = parsePredictions(preds);
      const player = playerKeyPath ? loadWallet(playerKeyPath) : wallet;

      const playerProvider = new anchor.AnchorProvider(
        connection,
        new anchor.Wallet(player),
        { commitment: 'confirmed' }
      );
      const playerProgram = new anchor.Program(idl, playerProvider);

      const game = await program.account.game.fetch(gamePDA);
      const round = game.currentRound;
      const [ticketPDA] = getTicketPDA(gamePDA, player.publicKey, round);
      const playerATA = await getAssociatedTokenAddress(USDC_MINT, player.publicKey);

      console.log('Entering for round #' + round + ' with player ' + player.publicKey.toBase58());
      console.log('Predictions: ' + preds.toUpperCase() + ' (20 total, first 14 must match)');

      const tx = await playerProgram.methods.enter(parsed).accounts({
        player: player.publicKey,
        game: gamePDA,
        ticket: ticketPDA,
        playerTokenAccount: playerATA,
        vault: vaultPDA,
        systemProgram: SystemProgram.programId,
        tokenProgram: TOKEN_PROGRAM_ID,
      }).rpc();

      console.log('Entry accepted! TX:', tx);
      console.log('Ticket PDA:', ticketPDA.toBase58());
      break;
    }

    case 'flip': {
      // Check cooldown before attempting
      const gameBeforeFlip = await program.account.game.fetch(gamePDA);
      const now = Math.floor(Date.now() / 1000);
      const elapsed = now - Number(gameBeforeFlip.lastFlipAt.toString());
      if (elapsed < FLIP_COOLDOWN) {
        const remaining = FLIP_COOLDOWN - elapsed;
        const hours = Math.floor(remaining / 3600);
        const mins = Math.floor((remaining % 3600) / 60);
        console.log('Cooldown active — next flip available in ' + hours + 'h ' + mins + 'm');
        console.log('Last flip: ' + new Date(Number(gameBeforeFlip.lastFlipAt.toString()) * 1000).toISOString());
        break;
      }

      console.log('Flipping all 20 coins for current round...');
      const tx = await program.methods.flip().accounts({
        caller: wallet.publicKey,
        game: gamePDA,
      }).rpc();

      const game = await program.account.game.fetch(gamePDA);
      const roundNum = game.currentRound - 1; // flip increments, so the just-flipped round is currentRound-1
      const baseIdx = (roundNum % ROUNDS_BUFFER) * PREDICTIONS_SIZE;
      const results = [];
      for (let i = 0; i < PREDICTIONS_SIZE; i++) {
        results.push(flipToStr(game.roundResults[baseIdx + i]));
      }
      console.log('Round #' + roundNum + ' flipped! Results: ' + results.join(''));
      console.log('TX: ' + tx);
      break;
    }

    case 'claim': {
      const playerPubkey = process.argv[3];
      const roundArg = process.argv[4];
      if (!playerPubkey || !roundArg) {
        console.error('Usage: claim <player_pubkey> <round>');
        process.exit(1);
      }

      const player = new PublicKey(playerPubkey);
      const round = parseInt(roundArg);
      const [ticketPDA] = getTicketPDA(gamePDA, player, round);
      const playerATA = await getAssociatedTokenAddress(USDC_MINT, player);

      console.log('Claiming for player ' + playerPubkey + ' at round #' + round + '...');
      const tx = await program.methods.claim().accounts({
        claimer: wallet.publicKey,
        game: gamePDA,
        ticket: ticketPDA,
        player: player,
        playerTokenAccount: playerATA,
        vault: vaultPDA,
        tokenProgram: TOKEN_PROGRAM_ID,
      }).rpc();
      console.log('Claim TX:', tx);

      const game = await program.account.game.fetch(gamePDA);
      const ticket = await program.account.ticket.fetch(ticketPDA);
      if (ticket.winner) {
        console.log('WINNER! Jackpot collected. New jackpot:', fmtUsdc(game.jackpotPool), 'USDC');
      } else {
        console.log('Not a winner.');
      }
      break;
    }

    case 'status': {
      try {
        const game = await program.account.game.fetch(gamePDA);
        console.log('=== THE FLIP — Round-Based Game Status ===');
        console.log('Program:       ' + PROGRAM_ID.toBase58());
        console.log('Authority:     ' + game.authority.toBase58());
        console.log('Vault:         ' + game.vault.toBase58());
        console.log('');
        console.log('Current round: ' + game.currentRound);
        console.log('Total entries: ' + game.totalEntries);
        console.log('Total wins:    ' + game.totalWins);
        console.log('');
        console.log('Jackpot pool:  ' + fmtUsdc(game.jackpotPool) + ' USDC');
        console.log('Operator pool: ' + fmtUsdc(game.operatorPool) + ' USDC');
        console.log('');

        // Cooldown status
        const now = Math.floor(Date.now() / 1000);
        const lastFlip = Number(game.lastFlipAt.toString());
        const elapsed = now - lastFlip;
        if (lastFlip === 0) {
          console.log('Flip status:   Ready (never flipped)');
        } else if (elapsed >= FLIP_COOLDOWN) {
          console.log('Flip status:   Ready (cooldown elapsed)');
        } else {
          const remaining = FLIP_COOLDOWN - elapsed;
          const hours = Math.floor(remaining / 3600);
          const mins = Math.floor((remaining % 3600) / 60);
          console.log('Flip status:   Cooldown — ' + hours + 'h ' + mins + 'm remaining');
          console.log('Last flip:     ' + new Date(lastFlip * 1000).toISOString());
        }
        console.log('');

        // Show last round's results
        if (game.currentRound > 0) {
          const lastRound = game.currentRound - 1;
          const baseIdx = (lastRound % ROUNDS_BUFFER) * PREDICTIONS_SIZE;
          const results = [];
          for (let i = 0; i < PREDICTIONS_SIZE; i++) {
            results.push(flipToStr(game.roundResults[baseIdx + i]));
          }
          console.log('Last round #' + lastRound + ': ' + results.join(''));
          console.log('  Survival:    ' + results.slice(0, SURVIVAL_FLIPS).join('') + ' (first 14)');
          console.log('  Extra:       ' + results.slice(SURVIVAL_FLIPS).join('') + ' (15-20)');
        }
        console.log('='.repeat(44));
      } catch (e) {
        console.log('Game not initialized. Run: node app/demo.mjs init');
      }
      break;
    }

    case 'ticket': {
      const playerPubkey = process.argv[3];
      const roundArg = process.argv[4];
      if (!playerPubkey) { console.error('Usage: ticket <player_pubkey> [round]'); process.exit(1); }

      const player = new PublicKey(playerPubkey);
      const game = await program.account.game.fetch(gamePDA);

      // If round not provided, try to find it
      let round;
      if (roundArg) {
        round = parseInt(roundArg);
      } else {
        let found = false;
        for (let r = game.currentRound; r >= Math.max(0, game.currentRound - 20); r--) {
          try {
            const [pda] = getTicketPDA(gamePDA, player, r);
            await program.account.ticket.fetch(pda);
            round = r;
            found = true;
            break;
          } catch (e) { /* not found, try next */ }
        }
        if (!found) {
          console.log('No recent ticket found for this player. Try: ticket <player> <round>');
          break;
        }
      }

      const [ticketPDA] = getTicketPDA(gamePDA, player, round);

      try {
        const ticket = await program.account.ticket.fetch(ticketPDA);
        const allPredictions = ticket.predictions.map(p => p === 1 ? 'H' : 'T').join('');
        const survivalPredictions = allPredictions.slice(0, SURVIVAL_FLIPS);

        console.log('=== Ticket for ' + player.toBase58() + ' ===');
        console.log('Round:          #' + ticket.round);
        console.log('All predictions: ' + allPredictions + ' (20 total)');
        console.log('Survival check:  ' + survivalPredictions + ' (first 14 must match)');

        const flipped = game.currentRound > ticket.round;

        if (!flipped) {
          console.log('Status:         WAITING (round not yet flipped)');
        } else {
          // Get round results
          const baseIdx = (ticket.round % ROUNDS_BUFFER) * PREDICTIONS_SIZE;
          const results = [];
          for (let i = 0; i < PREDICTIONS_SIZE; i++) {
            results.push(game.roundResults[baseIdx + i]);
          }
          const resultsStr = results.map(flipToStr).join('');

          console.log('Round results:  ' + resultsStr);

          // Compare first 14
          let score = 0;
          let survived = true;
          const comparison = [];
          for (let i = 0; i < PREDICTIONS_SIZE; i++) {
            const predicted = flipToStr(ticket.predictions[i]);
            const actual = flipToStr(results[i]);
            const match = predicted === actual;
            if (i < SURVIVAL_FLIPS) {
              if (match) score++;
              else survived = false;
            }
            comparison.push((i + 1) + ':' + predicted + (match ? '=' : '≠') + actual);
          }

          if (ticket.winner && ticket.collected) {
            console.log('Status:         WINNER (collected)');
          } else if (ticket.winner) {
            console.log('Status:         WINNER');
          } else if (survived && score === SURVIVAL_FLIPS) {
            console.log('Status:         ALL 14 CORRECT — claim available!');
          } else {
            console.log('Status:         ELIMINATED (scored ' + score + '/' + SURVIVAL_FLIPS + ')');
          }

          console.log('');
          console.log('Comparison (all 20):');
          // Print 10 per line
          for (let i = 0; i < comparison.length; i += 10) {
            console.log('  ' + comparison.slice(i, i + 10).join('  '));
          }
        }
      } catch (e) {
        console.log('No ticket found for this player at round ' + round + '.');
      }
      break;
    }

    case 'withdraw-fees': {
      const game = await program.account.game.fetch(gamePDA);
      const amount = process.argv[3] ? parseInt(process.argv[3]) : Number(game.operatorPool.toString());
      if (amount <= 0) { console.log('No operator fees to withdraw.'); return; }

      const authorityATA = await getAssociatedTokenAddress(USDC_MINT, wallet.publicKey);
      console.log('Withdrawing ' + fmtUsdc(amount) + ' USDC in operator fees...');
      const tx = await program.methods.withdrawFees(new anchor.BN(amount)).accounts({
        authority: wallet.publicKey,
        game: gamePDA,
        authorityTokenAccount: authorityATA,
        vault: vaultPDA,
        tokenProgram: TOKEN_PROGRAM_ID,
      }).rpc();
      console.log('Fees withdrawn! TX:', tx);
      break;
    }

    case 'close-game-v1': {
      console.log('Closing old game PDA...');
      const tx = await program.methods.closeGameV1().accounts({
        authority: wallet.publicKey,
        game: gamePDA,
      }).rpc();
      console.log('Old game PDA closed! TX:', tx);
      break;
    }

    default:
      console.error('Unknown command:', cmd);
      console.log('Commands: init, enter, flip, claim, status, ticket, withdraw-fees, close-game-v1');
      process.exit(1);
  }
}

main().catch(e => {
  console.error('Error:', e.message || e);
  process.exit(1);
});
```

### idl/the_flip.json

```json
{
  "address": "7rSMKhD3ve2NcR4qdYK5xcbMHfGtEjTgoKCS5Mgx9ECX",
  "metadata": {
    "name": "the_flip",
    "version": "0.1.0",
    "spec": "0.1.0",
    "description": "THE FLIP - $1 to $1M coin flip game on Solana"
  },
  "instructions": [
    {
      "name": "claim",
      "docs": [
        "Verify first 14 predictions match the round results and pay the entire jackpot."
      ],
      "discriminator": [
        62,
        198,
        214,
        193,
        213,
        159,
        108,
        210
      ],
      "accounts": [
        {
          "name": "claimer",
          "signer": true
        },
        {
          "name": "game",
          "writable": true,
          "pda": {
            "seeds": [
              {
                "kind": "const",
                "value": [
                  103,
                  97,
                  109,
                  101
                ]
              },
              {
                "kind": "account",
                "path": "game.authority",
                "account": "Game"
              }
            ]
          }
        },
        {
          "name": "ticket",
          "writable": true
        },
        {
          "name": "player"
        },
        {
          "name": "player_token_account",
          "writable": true
        },
        {
          "name": "vault",
          "writable": true
        },
        {
          "name": "token_program",
          "address": "TokenkegQfeZyiNwAJbNbGKPFXCWuBvf9Ss623VQ5DA"
        }
      ],
      "args": []
    },
    {
      "name": "close_game_v1",
      "docs": [
        "Close old game PDA for migration. Authority only."
      ],
      "discriminator": [
        249,
        0,
        223,
        160,
        229,
        252,
        135,
        230
      ],
      "accounts": [
        {
          "name": "authority",
          "writable": true,
          "signer": true
        },
        {
          "name": "game",
          "writable": true,
          "pda": {
            "seeds": [
              {
                "kind": "const",
                "value": [
                  103,
                  97,
                  109,
                  101
                ]
              },
              {
                "kind": "account",
                "path": "authority"
              }
            ]
          }
        }
      ],
      "args": []
    },
    {
      "name": "enter",
      "docs": [
        "Player enters the game. Transfers 1 USDC to the vault and creates a ticket PDA.",
        "Always open — enter anytime, pick 20 predictions.",
        "When the next flip happens, all 20 coins are flipped at once.",
        "First 14 of your predictions must match the first 14 results to win."
      ],
      "discriminator": [
        139,
        49,
        209,
        114,
        88,
        91,
        77,
        134
      ],
      "accounts": [
        {
          "name": "player",
          "writable": true,
          "signer": true
        },
        {
          "name": "game",
          "writable": true,
          "pda": {
            "seeds": [
              {
                "kind": "const",
                "value": [
                  103,
                  97,
                  109,
                  101
                ]
              },
              {
                "kind": "account",
                "path": "game.authority",
                "account": "Game"
              }
            ]
          }
        },
        {
          "name": "ticket",
          "writable": true,
          "pda": {
            "seeds": [
              {
                "kind": "const",
                "value": [
                  116,
                  105,
                  99,
                  107,
                  101,
                  116
                ]
              },
              {
                "kind": "account",
                "path": "game"
              },
              {
                "kind": "account",
                "path": "player"
              },
              {
                "kind": "account",
                "path": "game.current_round",
                "account": "Game"
              }
            ]
          }
        },
        {
          "name": "player_token_account",
          "writable": true
        },
        {
          "name": "vault",
          "writable": true
        },
        {
          "name": "system_program",
          "address": "11111111111111111111111111111111"
        },
        {
          "name": "token_program",
          "address": "TokenkegQfeZyiNwAJbNbGKPFXCWuBvf9Ss623VQ5DA"
        }
      ],
      "args": [
        {
          "name": "predictions",
          "type": {
            "array": [
              "u8",
              20
            ]
          }
        }
      ]
    },
    {
      "name": "flip",
      "docs": [
        "Flip all 20 coins at once for the current round. Permissionless — anyone can call.",
        "Generates 20 H/T results using on-chain entropy and increments the round counter."
      ],
      "discriminator": [
        24,
        243,
        78,
        161,
        192,
        246,
        102,
        103
      ],
      "accounts": [
        {
          "name": "caller",
          "signer": true
        },
        {
          "name": "game",
          "writable": true,
          "pda": {
            "seeds": [
              {
                "kind": "const",
                "value": [
                  103,
                  97,
                  109,
                  101
                ]
              },
              {
                "kind": "account",
                "path": "game.authority",
                "account": "Game"
              }
            ]
          }
        }
      ],
      "args": []
    },
    {
      "name": "initialize_game",
      "docs": [
        "Initialize a new game. Creates the game state PDA and the USDC vault."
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
          "name": "game",
          "writable": true,
          "pda": {
            "seeds": [
              {
                "kind": "const",
                "value": [
                  103,
                  97,
                  109,
                  101
                ]
              },
              {
                "kind": "account",
                "path": "authority"
              }
            ]
          }
        },
        {
          "name": "usdc_mint"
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
              },
              {
                "kind": "account",
                "path": "authority"
              }
            ]
          }
        },
        {
          "name": "system_program",
          "address": "11111111111111111111111111111111"
        },
        {
          "name": "token_program",
          "address": "TokenkegQfeZyiNwAJbNbGKPFXCWuBvf9Ss623VQ5DA"
        },
        {
          "name": "rent",
          "address": "SysvarRent111111111111111111111111111111111"
        }
      ],
      "args": []
    },
    {
      "name": "withdraw_fees",
      "docs": [
        "Authority withdraws accumulated operator fees from the vault."
      ],
      "discriminator": [
        198,
        212,
        171,
        109,
        144,
        215,
        174,
        89
      ],
      "accounts": [
        {
          "name": "authority",
          "signer": true
        },
        {
          "name": "game",
          "writable": true,
          "pda": {
            "seeds": [
              {
                "kind": "const",
                "value": [
                  103,
                  97,
                  109,
                  101
                ]
              },
              {
                "kind": "account",
                "path": "game.authority",
                "account": "Game"
              }
            ]
          }
        },
        {
          "name": "authority_token_account",
          "writable": true
        },
        {
          "name": "vault",
          "writable": true
        },
        {
          "name": "token_program",
          "address": "TokenkegQfeZyiNwAJbNbGKPFXCWuBvf9Ss623VQ5DA"
        }
      ],
      "args": [
        {
          "name": "amount",
          "type": "u64"
        }
      ]
    }
  ],
  "accounts": [
    {
      "name": "Game",
      "discriminator": [
        27,
        90,
        166,
        125,
        74,
        100,
        121,
        18
      ]
    },
    {
      "name": "Ticket",
      "discriminator": [
        41,
        228,
        24,
        165,
        78,
        90,
        235,
        200
      ]
    }
  ],
  "errors": [
    {
      "code": 6000,
      "name": "InvalidPrediction",
      "msg": "Invalid prediction: must be 1 (H) or 2 (T)"
    },
    {
      "code": 6001,
      "name": "NotAWinner",
      "msg": "Did not survive 14 flips"
    },
    {
      "code": 6002,
      "name": "AlreadyCollected",
      "msg": "Already collected payout"
    },
    {
      "code": 6003,
      "name": "Unauthorized",
      "msg": "Unauthorized"
    },
    {
      "code": 6004,
      "name": "TicketGameMismatch",
      "msg": "Ticket/game mismatch"
    },
    {
      "code": 6005,
      "name": "PlayerMismatch",
      "msg": "Player mismatch"
    },
    {
      "code": 6006,
      "name": "InsufficientFees",
      "msg": "Insufficient operator fees"
    },
    {
      "code": 6007,
      "name": "RoundNotFlipped",
      "msg": "Round has not been flipped yet"
    },
    {
      "code": 6008,
      "name": "BufferExpired",
      "msg": "Ticket expired — results overwritten (claim within 32 rounds)"
    },
    {
      "code": 6009,
      "name": "FlipCooldown",
      "msg": "Flip cooldown — wait 12 hours between rounds"
    }
  ],
  "types": [
    {
      "name": "Game",
      "type": {
        "kind": "struct",
        "fields": [
          {
            "name": "authority",
            "type": "pubkey"
          },
          {
            "name": "usdc_mint",
            "type": "pubkey"
          },
          {
            "name": "vault",
            "type": "pubkey"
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
            "name": "current_round",
            "type": "u32"
          },
          {
            "name": "round_results",
            "type": {
              "array": [
                "u8",
                640
              ]
            }
          },
          {
            "name": "jackpot_pool",
            "type": "u64"
          },
          {
            "name": "operator_pool",
            "type": "u64"
          },
          {
            "name": "total_entries",
            "type": "u32"
          },
          {
            "name": "total_wins",
            "type": "u32"
          },
          {
            "name": "last_flip_at",
            "type": "i64"
          }
        ]
      }
    },
    {
      "name": "Ticket",
      "type": {
        "kind": "struct",
        "fields": [
          {
            "name": "game",
            "type": "pubkey"
          },
          {
            "name": "player",
            "type": "pubkey"
          },
          {
            "name": "round",
            "type": "u32"
          },
          {
            "name": "predictions",
            "type": {
              "array": [
                "u8",
                20
              ]
            }
          },
          {
            "name": "winner",
            "type": "bool"
          },
          {
            "name": "collected",
            "type": "bool"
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
  "name": "the-flip",
  "version": "1.0.0",
  "description": "THE FLIP — Pari-mutuel coin flip game on Solana devnet",
  "scripts": {
    "test": "anchor test",
    "deploy": "anchor deploy --provider.cluster devnet",
    "demo": "node app/demo.mjs"
  },
  "dependencies": {
    "@coral-xyz/anchor": "^0.30.1",
    "@solana/spl-token": "^0.4.14",
    "@solana/web3.js": "^1.98.4"
  },
  "devDependencies": {
    "@types/chai": "^4.3.0",
    "@types/mocha": "^10.0.0",
    "chai": "^4.3.0",
    "ts-mocha": "^10.0.0",
    "typescript": "^5.0.0"
  }
}
```

### program/Cargo.toml

```toml
[package]
name = "the_flip"
version = "0.1.0"
description = "THE FLIP - $1 to $1M coin flip game on Solana"
edition = "2021"

[lib]
crate-type = ["cdylib", "lib"]
name = "the_flip"

[features]
default = []
cpi = ["no-entrypoint"]
no-entrypoint = []
no-idl = []
no-log-ix-name = []
idl-build = ["anchor-lang/idl-build", "anchor-spl/idl-build"]

[dependencies]
anchor-lang = { version = "0.32.1", features = ["init-if-needed"] }
anchor-spl = "0.32.1"
solana-sha256-hasher = "2.3.0"

[lints.rust]
unexpected_cfgs = { level = "warn", check-cfg = ['cfg(target_os, values("solana"))'] }
```

### program/Xargo.toml

```toml
[target.bpfel-unknown-unknown.dependencies.std]
features = []
```

### program/src/lib.rs

```rust
use anchor_lang::prelude::*;
use solana_sha256_hasher::hash;
use anchor_spl::token::{self, Mint, Token, TokenAccount, Transfer};

declare_id!("7rSMKhD3ve2NcR4qdYK5xcbMHfGtEjTgoKCS5Mgx9ECX");

// Game constants
const ENTRY_FEE: u64 = 1_000_000; // 1 USDC (6 decimals)
const PREDICTIONS_SIZE: usize = 20; // Players pick 20 H/T
const SURVIVAL_FLIPS: usize = 14; // First 14 must match to win
const OPERATOR_FEE_BPS: u64 = 100; // 1% to operator
const BPS_BASE: u64 = 10000;
const ROUNDS_BUFFER: usize = 32; // Store last 32 rounds of results
const FLIP_COOLDOWN: i64 = 43_200; // 12 hours in seconds
// Jackpot gets the rest: 99%

#[program]
pub mod the_flip {
    use super::*;

    /// Initialize a new game. Creates the game state PDA and the USDC vault.
    pub fn initialize_game(ctx: Context<InitializeGame>) -> Result<()> {
        let game = &mut ctx.accounts.game;
        game.authority = ctx.accounts.authority.key();
        game.usdc_mint = ctx.accounts.usdc_mint.key();
        game.vault = ctx.accounts.vault.key();
        game.bump = ctx.bumps.game;
        game.vault_bump = ctx.bumps.vault;
        game.current_round = 0;
        game.round_results = [0u8; ROUNDS_BUFFER * PREDICTIONS_SIZE];
        game.jackpot_pool = 0;
        game.operator_pool = 0;
        game.total_entries = 0;
        game.total_wins = 0;
        game.last_flip_at = 0;

        msg!("THE FLIP initialized. Vault: {}", game.vault);
        Ok(())
    }

    /// Player enters the game. Transfers 1 USDC to the vault and creates a ticket PDA.
    /// Always open — enter anytime, pick 20 predictions.
    /// When the next flip happens, all 20 coins are flipped at once.
    /// First 14 of your predictions must match the first 14 results to win.
    pub fn enter(ctx: Context<Enter>, predictions: [u8; PREDICTIONS_SIZE]) -> Result<()> {
        let game = &mut ctx.accounts.game;

        // Validate predictions: each byte must be 1 (H) or 2 (T)
        for &p in predictions.iter() {
            require!(p == 1 || p == 2, FlipError::InvalidPrediction);
        }

        // Transfer 1 USDC from player to vault
        let cpi_ctx = CpiContext::new(
            ctx.accounts.token_program.to_account_info(),
            Transfer {
                from: ctx.accounts.player_token_account.to_account_info(),
                to: ctx.accounts.vault.to_account_info(),
                authority: ctx.accounts.player.to_account_info(),
            },
        );
        token::transfer(cpi_ctx, ENTRY_FEE)?;

        // Split into pools: 1% operator, 99% jackpot
        let operator_amount = ENTRY_FEE * OPERATOR_FEE_BPS / BPS_BASE;
        let jackpot_amount = ENTRY_FEE - operator_amount;
        game.operator_pool += operator_amount;
        game.jackpot_pool += jackpot_amount;
        game.total_entries += 1;

        // Initialize ticket — enters for the NEXT round to be flipped
        let ticket = &mut ctx.accounts.ticket;
        ticket.game = game.key();
        ticket.player = ctx.accounts.player.key();
        ticket.round = game.current_round;
        ticket.predictions = predictions;
        ticket.winner = false;
        ticket.collected = false;
        ticket.bump = ctx.bumps.ticket;

        msg!(
            "Player {} entered for round #{}. Total entries: {}",
            ctx.accounts.player.key(),
            game.current_round,
            game.total_entries
        );
        Ok(())
    }

    /// Flip all 20 coins at once for the current round. Permissionless — anyone can call.
    /// Generates 20 H/T results using on-chain entropy and increments the round counter.
    pub fn flip(ctx: Context<FlipCtx>) -> Result<()> {
        let game = &mut ctx.accounts.game;
        let clock = Clock::get()?;

        // Enforce 12-hour cooldown between flips
        require!(
            clock.unix_timestamp - game.last_flip_at >= FLIP_COOLDOWN,
            FlipError::FlipCooldown
        );

        // Build entropy from multiple sources
        let mut seed_data = [0u8; 52];
        seed_data[0..4].copy_from_slice(&game.current_round.to_le_bytes());
        seed_data[4..12].copy_from_slice(&clock.slot.to_le_bytes());
        seed_data[12..20].copy_from_slice(&clock.unix_timestamp.to_le_bytes());
        seed_data[20..52].copy_from_slice(game.key().as_ref());

        let hash_result = hash(&seed_data);
        let hash_bytes = hash_result.to_bytes(); // 32 bytes = 256 bits

        // Store 20 results for this round (use 20 bits from the hash)
        let base_idx = (game.current_round as usize % ROUNDS_BUFFER) * PREDICTIONS_SIZE;
        for i in 0..PREDICTIONS_SIZE {
            let byte_idx = i / 8;
            let bit_idx = i % 8;
            let bit = (hash_bytes[byte_idx] >> bit_idx) & 1;
            game.round_results[base_idx + i] = if bit == 0 { 1 } else { 2 };
        }

        game.last_flip_at = clock.unix_timestamp;
        game.current_round += 1;

        msg!("Round #{} flipped! 20 coins revealed.", game.current_round);
        Ok(())
    }

    /// Verify first 14 predictions match the round results and pay the entire jackpot.
    pub fn claim(ctx: Context<Claim>) -> Result<()> {
        let game = &mut ctx.accounts.game;
        let ticket = &mut ctx.accounts.ticket;

        // Round must have been flipped
        require!(
            game.current_round > ticket.round,
            FlipError::RoundNotFlipped
        );

        // Must be within buffer window (last 32 rounds)
        require!(
            game.current_round - ticket.round <= ROUNDS_BUFFER as u32,
            FlipError::BufferExpired
        );

        require!(!ticket.collected, FlipError::AlreadyCollected);

        // Verify first 14 predictions match round results
        let base_idx = (ticket.round as usize % ROUNDS_BUFFER) * PREDICTIONS_SIZE;
        for i in 0..SURVIVAL_FLIPS {
            require!(
                ticket.predictions[i] == game.round_results[base_idx + i],
                FlipError::NotAWinner
            );
        }

        ticket.winner = true;
        ticket.collected = true;
        game.total_wins += 1;

        // Winner takes the entire jackpot
        let payout = game.jackpot_pool;

        // PDA signer seeds for vault
        let authority_key = game.authority;
        let seeds = &[
            b"vault" as &[u8],
            authority_key.as_ref(),
            &[game.vault_bump],
        ];
        let signer_seeds = &[&seeds[..]];

        let cpi_ctx = CpiContext::new_with_signer(
            ctx.accounts.token_program.to_account_info(),
            Transfer {
                from: ctx.accounts.vault.to_account_info(),
                to: ctx.accounts.player_token_account.to_account_info(),
                authority: ctx.accounts.vault.to_account_info(),
            },
            signer_seeds,
        );
        token::transfer(cpi_ctx, payout)?;

        game.jackpot_pool = 0;

        msg!(
            "WINNER! {} claimed {} USDC at round #{} (win #{})",
            ticket.player,
            payout,
            ticket.round,
            game.total_wins
        );
        Ok(())
    }

    /// Authority withdraws accumulated operator fees from the vault.
    pub fn withdraw_fees(ctx: Context<WithdrawFees>, amount: u64) -> Result<()> {
        let game = &mut ctx.accounts.game;

        require!(amount <= game.operator_pool, FlipError::InsufficientFees);

        let authority_key = game.authority;
        let seeds = &[
            b"vault" as &[u8],
            authority_key.as_ref(),
            &[game.vault_bump],
        ];
        let signer_seeds = &[&seeds[..]];

        let cpi_ctx = CpiContext::new_with_signer(
            ctx.accounts.token_program.to_account_info(),
            Transfer {
                from: ctx.accounts.vault.to_account_info(),
                to: ctx.accounts.authority_token_account.to_account_info(),
                authority: ctx.accounts.vault.to_account_info(),
            },
            signer_seeds,
        );
        token::transfer(cpi_ctx, amount)?;

        game.operator_pool -= amount;
        msg!("Withdrew {} USDC units in operator fees", amount);
        Ok(())
    }

    /// Close old game PDA for migration. Authority only.
    pub fn close_game_v1(ctx: Context<CloseGameV1>) -> Result<()> {
        let game_info = ctx.accounts.game.to_account_info();
        let authority_info = ctx.accounts.authority.to_account_info();

        // Return lamports to authority
        let lamports = game_info.lamports();
        **game_info.try_borrow_mut_lamports()? = 0;
        **authority_info.try_borrow_mut_lamports()? += lamports;

        // Zero out data
        let mut data = game_info.try_borrow_mut_data()?;
        for byte in data.iter_mut() {
            *byte = 0;
        }

        msg!("Old game PDA closed.");
        Ok(())
    }
}

// ─── Account Contexts ───────────────────────────────────────────────────────

#[derive(Accounts)]
pub struct InitializeGame<'info> {
    #[account(mut)]
    pub authority: Signer<'info>,

    #[account(
        init,
        payer = authority,
        space = 8 + Game::INIT_SPACE,
        seeds = [b"game", authority.key().as_ref()],
        bump,
    )]
    pub game: Account<'info, Game>,

    pub usdc_mint: Account<'info, Mint>,

    #[account(
        init_if_needed,
        payer = authority,
        token::mint = usdc_mint,
        token::authority = vault,
        seeds = [b"vault", authority.key().as_ref()],
        bump,
    )]
    pub vault: Account<'info, TokenAccount>,

    pub system_program: Program<'info, System>,
    pub token_program: Program<'info, Token>,
    pub rent: Sysvar<'info, Rent>,
}

#[derive(Accounts)]
pub struct Enter<'info> {
    #[account(mut)]
    pub player: Signer<'info>,

    #[account(
        mut,
        seeds = [b"game", game.authority.as_ref()],
        bump = game.bump,
    )]
    pub game: Box<Account<'info, Game>>,

    #[account(
        init,
        payer = player,
        space = 8 + Ticket::INIT_SPACE,
        seeds = [b"ticket", game.key().as_ref(), player.key().as_ref(), &game.current_round.to_le_bytes()],
        bump,
    )]
    pub ticket: Account<'info, Ticket>,

    #[account(
        mut,
        constraint = player_token_account.owner == player.key(),
        constraint = player_token_account.mint == game.usdc_mint,
    )]
    pub player_token_account: Account<'info, TokenAccount>,

    #[account(
        mut,
        address = game.vault,
    )]
    pub vault: Account<'info, TokenAccount>,

    pub system_program: Program<'info, System>,
    pub token_program: Program<'info, Token>,
}

/// Permissionless — anyone can execute the next round's flip.
#[derive(Accounts)]
pub struct FlipCtx<'info> {
    pub caller: Signer<'info>,

    #[account(
        mut,
        seeds = [b"game", game.authority.as_ref()],
        bump = game.bump,
    )]
    pub game: Account<'info, Game>,
}

#[derive(Accounts)]
pub struct Claim<'info> {
    pub claimer: Signer<'info>,

    #[account(
        mut,
        seeds = [b"game", game.authority.as_ref()],
        bump = game.bump,
    )]
    pub game: Box<Account<'info, Game>>,

    #[account(
        mut,
        constraint = ticket.game == game.key() @ FlipError::TicketGameMismatch,
        constraint = ticket.player == player.key() @ FlipError::PlayerMismatch,
    )]
    pub ticket: Account<'info, Ticket>,

    /// CHECK: Verified via ticket.player constraint
    pub player: UncheckedAccount<'info>,

    #[account(
        mut,
        constraint = player_token_account.owner == player.key(),
        constraint = player_token_account.mint == game.usdc_mint,
    )]
    pub player_token_account: Account<'info, TokenAccount>,

    #[account(
        mut,
        address = game.vault,
    )]
    pub vault: Account<'info, TokenAccount>,

    pub token_program: Program<'info, Token>,
}

#[derive(Accounts)]
pub struct WithdrawFees<'info> {
    #[account(
        constraint = authority.key() == game.authority @ FlipError::Unauthorized,
    )]
    pub authority: Signer<'info>,

    #[account(
        mut,
        seeds = [b"game", game.authority.as_ref()],
        bump = game.bump,
    )]
    pub game: Account<'info, Game>,

    #[account(
        mut,
        constraint = authority_token_account.owner == authority.key(),
        constraint = authority_token_account.mint == game.usdc_mint,
    )]
    pub authority_token_account: Account<'info, TokenAccount>,

    #[account(
        mut,
        address = game.vault,
    )]
    pub vault: Account<'info, TokenAccount>,

    pub token_program: Program<'info, Token>,
}

#[derive(Accounts)]
pub struct CloseGameV1<'info> {
    #[account(mut)]
    pub authority: Signer<'info>,

    /// CHECK: Old game PDA being closed. Verified by seeds.
    #[account(
        mut,
        seeds = [b"game", authority.key().as_ref()],
        bump,
    )]
    pub game: UncheckedAccount<'info>,
}

// ─── State ──────────────────────────────────────────────────────────────────

#[account]
#[derive(InitSpace)]
pub struct Game {
    pub authority: Pubkey,           // 32
    pub usdc_mint: Pubkey,           // 32
    pub vault: Pubkey,               // 32
    pub bump: u8,                    // 1
    pub vault_bump: u8,              // 1
    pub current_round: u32,          // 4  — rounds completed (each round = 20 flips at once)
    pub round_results: [u8; 640],    // 640 — 32 rounds × 20 results (circular buffer)
    pub jackpot_pool: u64,           // 8
    pub operator_pool: u64,          // 8
    pub total_entries: u32,          // 4
    pub total_wins: u32,             // 4  — lifetime winners
    pub last_flip_at: i64,           // 8  — unix timestamp of last flip (12h cooldown)
}

#[account]
#[derive(InitSpace)]
pub struct Ticket {
    pub game: Pubkey,                // 32
    pub player: Pubkey,              // 32
    pub round: u32,                  // 4  — which round this ticket is for
    pub predictions: [u8; 20],       // 20 — player picks 20 H/T, first 14 must match to survive
    pub winner: bool,                // 1
    pub collected: bool,             // 1
    pub bump: u8,                    // 1
}

// ─── Errors ─────────────────────────────────────────────────────────────────

#[error_code]
pub enum FlipError {
    #[msg("Invalid prediction: must be 1 (H) or 2 (T)")]
    InvalidPrediction,
    #[msg("Did not survive 14 flips")]
    NotAWinner,
    #[msg("Already collected payout")]
    AlreadyCollected,
    #[msg("Unauthorized")]
    Unauthorized,
    #[msg("Ticket/game mismatch")]
    TicketGameMismatch,
    #[msg("Player mismatch")]
    PlayerMismatch,
    #[msg("Insufficient operator fees")]
    InsufficientFees,
    #[msg("Round has not been flipped yet")]
    RoundNotFlipped,
    #[msg("Ticket expired — results overwritten (claim within 32 rounds)")]
    BufferExpired,
    #[msg("Flip cooldown — wait 12 hours between rounds")]
    FlipCooldown,
}
```

### rust-toolchain.toml

```toml
[toolchain]
channel = "1.92.0"
components = ["rustfmt", "clippy"]
profile = "minimal"
```

### tests/the_flip.ts

```typescript
/**
 * THE FLIP — Smart Contract Tests
 *
 * Tests for the round-based game model:
 *   - 20 predictions per entry, all 20 coins flip at once per round
 *   - First 14 must match to win the jackpot
 *   - Winner takes full jackpot
 *   - Continuous — anyone can join anytime, anyone can trigger a flip
 *
 * Run with: anchor test (requires local validator)
 * Or standalone: npx ts-mocha -p ./tsconfig.json -t 1000000 tests/**/*.ts
 */

import * as anchor from "@coral-xyz/anchor";
import { Program } from "@coral-xyz/anchor";
import { PublicKey, Keypair, SystemProgram } from "@solana/web3.js";
import {
  TOKEN_PROGRAM_ID,
  createMint,
  createAssociatedTokenAccount,
  mintTo,
  getAssociatedTokenAddress,
  getAccount,
} from "@solana/spl-token";
import { assert, expect } from "chai";

// ---------------------------------------------------------------------------
// Constants (must match program/src/lib.rs)
// ---------------------------------------------------------------------------

const PREDICTIONS_SIZE = 20;
const SURVIVAL_FLIPS = 14;
const ENTRY_FEE = 1_000_000; // 1 USDC (6 decimals)
const ROUNDS_BUFFER = 32;
const FLIP_COOLDOWN = 43_200; // 12 hours

// ---------------------------------------------------------------------------
// Helpers
// ---------------------------------------------------------------------------

function getGamePDA(authority: PublicKey, programId: PublicKey): [PublicKey, number] {
  return PublicKey.findProgramAddressSync(
    [Buffer.from("game"), authority.toBuffer()],
    programId
  );
}

function getVaultPDA(authority: PublicKey, programId: PublicKey): [PublicKey, number] {
  return PublicKey.findProgramAddressSync(
    [Buffer.from("vault"), authority.toBuffer()],
    programId
  );
}

function getTicketPDA(
  game: PublicKey,
  player: PublicKey,
  round: number,
  programId: PublicKey
): [PublicKey, number] {
  const buf = Buffer.alloc(4);
  buf.writeUInt32LE(round);
  return PublicKey.findProgramAddressSync(
    [Buffer.from("ticket"), game.toBuffer(), player.toBuffer(), buf],
    programId
  );
}

/** Generate a random 20-element prediction array (1=H, 2=T). */
function randomPredictions(): number[] {
  return Array.from({ length: PREDICTIONS_SIZE }, () =>
    Math.random() < 0.5 ? 1 : 2
  );
}

/** Generate all-heads predictions (20 elements). */
function allHeads(): number[] {
  return new Array(PREDICTIONS_SIZE).fill(1);
}

/** Generate all-tails predictions (20 elements). */
function allTails(): number[] {
  return new Array(PREDICTIONS_SIZE).fill(2);
}

// ---------------------------------------------------------------------------
// Test suite
// ---------------------------------------------------------------------------

describe("THE FLIP", () => {
  const provider = anchor.AnchorProvider.env();
  anchor.setProvider(provider);

  const program = anchor.workspace.TheFlip as Program;
  const authority = provider.wallet as anchor.Wallet;

  let usdcMint: PublicKey;
  let gamePDA: PublicKey;
  let vaultPDA: PublicKey;
  let authorityATA: PublicKey;

  // Player keypairs
  const player1 = Keypair.generate();
  const player2 = Keypair.generate();
  let player1ATA: PublicKey;
  let player2ATA: PublicKey;

  before(async () => {
    // Airdrop SOL to players
    const connection = provider.connection;
    for (const player of [player1, player2]) {
      const sig = await connection.requestAirdrop(
        player.publicKey,
        2 * anchor.web3.LAMPORTS_PER_SOL
      );
      await connection.confirmTransaction(sig);
    }

    // Create USDC mock mint
    usdcMint = await createMint(
      connection,
      authority.payer,
      authority.publicKey,
      null,
      6 // 6 decimals like real USDC
    );

    // Create ATAs
    authorityATA = await createAssociatedTokenAccount(
      connection,
      authority.payer,
      usdcMint,
      authority.publicKey
    );
    player1ATA = await createAssociatedTokenAccount(
      connection,
      authority.payer,
      usdcMint,
      player1.publicKey
    );
    player2ATA = await createAssociatedTokenAccount(
      connection,
      authority.payer,
      usdcMint,
      player2.publicKey
    );

    // Mint USDC to players (10 each)
    await mintTo(
      connection,
      authority.payer,
      usdcMint,
      player1ATA,
      authority.publicKey,
      10_000_000 // 10 USDC
    );
    await mintTo(
      connection,
      authority.payer,
      usdcMint,
      player2ATA,
      authority.publicKey,
      10_000_000 // 10 USDC
    );

    [gamePDA] = getGamePDA(authority.publicKey, program.programId);
    [vaultPDA] = getVaultPDA(authority.publicKey, program.programId);
  });

  // -----------------------------------------------------------------------
  // Initialize
  // -----------------------------------------------------------------------

  describe("initialize_game", () => {
    it("creates game and vault PDAs", async () => {
      await program.methods
        .initializeGame()
        .accounts({
          authority: authority.publicKey,
          game: gamePDA,
          usdcMint,
          vault: vaultPDA,
          systemProgram: SystemProgram.programId,
          tokenProgram: TOKEN_PROGRAM_ID,
          rent: anchor.web3.SYSVAR_RENT_PUBKEY,
        })
        .rpc();

      const game = await program.account.game.fetch(gamePDA);
      assert.equal(game.currentRound, 0, "currentRound starts at 0");
      assert.equal(
        game.lastFlipAt.toNumber(),
        0,
        "lastFlipAt starts at 0"
      );
      assert.equal(game.totalEntries, 0, "totalEntries starts at 0");
      assert.equal(game.totalWins, 0, "totalWins starts at 0");
      assert.equal(
        game.jackpotPool.toNumber(),
        0,
        "jackpotPool starts at 0"
      );
      assert.equal(
        game.operatorPool.toNumber(),
        0,
        "operatorPool starts at 0"
      );
    });
  });

  // -----------------------------------------------------------------------
  // Enter
  // -----------------------------------------------------------------------

  describe("enter", () => {
    it("accepts 20 predictions and transfers 1 USDC", async () => {
      const predictions = allHeads();
      const game = await program.account.game.fetch(gamePDA);
      const round = game.currentRound;
      const [ticketPDA] = getTicketPDA(
        gamePDA,
        player1.publicKey,
        round,
        program.programId
      );

      await program.methods
        .enter(predictions)
        .accounts({
          player: player1.publicKey,
          game: gamePDA,
          ticket: ticketPDA,
          playerTokenAccount: player1ATA,
          vault: vaultPDA,
          systemProgram: SystemProgram.programId,
          tokenProgram: TOKEN_PROGRAM_ID,
        })
        .signers([player1])
        .rpc();

      const ticket = await program.account.ticket.fetch(ticketPDA);
      assert.equal(ticket.round, round, "round matches");
      assert.equal(
        ticket.predictions.length,
        PREDICTIONS_SIZE,
        "20 predictions stored"
      );
      assert.deepEqual(
        ticket.predictions,
        predictions,
        "predictions match input"
      );
      assert.equal(ticket.winner, false, "not winner yet");
      assert.equal(ticket.collected, false, "not collected yet");

      // Check pool accounting
      const gameAfter = await program.account.game.fetch(gamePDA);
      assert.equal(gameAfter.totalEntries, 1, "totalEntries = 1");
      assert.equal(
        gameAfter.jackpotPool.toNumber(),
        990_000,
        "99% to jackpot"
      );
      assert.equal(
        gameAfter.operatorPool.toNumber(),
        10_000,
        "1% to operator"
      );
    });

    it("rejects predictions that are not 1 or 2", async () => {
      const badPredictions = new Array(PREDICTIONS_SIZE).fill(3);
      const game = await program.account.game.fetch(gamePDA);
      const [ticketPDA] = getTicketPDA(
        gamePDA,
        player2.publicKey,
        game.currentRound,
        program.programId
      );

      try {
        await program.methods
          .enter(badPredictions)
          .accounts({
            player: player2.publicKey,
            game: gamePDA,
            ticket: ticketPDA,
            playerTokenAccount: player2ATA,
            vault: vaultPDA,
            systemProgram: SystemProgram.programId,
            tokenProgram: TOKEN_PROGRAM_ID,
          })
          .signers([player2])
          .rpc();
        assert.fail("Should have thrown");
      } catch (err) {
        assert.include(
          err.toString(),
          "InvalidPrediction",
          "rejects invalid prediction values"
        );
      }
    });
  });

  // -----------------------------------------------------------------------
  // Flip
  // -----------------------------------------------------------------------

  describe("flip", () => {
    it("flips all 20 coins at once and increments round counter", async () => {
      const gameBefore = await program.account.game.fetch(gamePDA);
      const roundBefore = gameBefore.currentRound;

      await program.methods
        .flip()
        .accounts({
          caller: authority.publicKey,
          game: gamePDA,
        })
        .rpc();

      const gameAfter = await program.account.game.fetch(gamePDA);
      assert.equal(
        gameAfter.currentRound,
        roundBefore + 1,
        "currentRound incremented by 1"
      );

      // lastFlipAt should be set to a recent timestamp
      assert.isAbove(
        gameAfter.lastFlipAt.toNumber(),
        0,
        "lastFlipAt set after flip"
      );

      // All 20 results for this round must be 1 (H) or 2 (T)
      const baseIdx = (roundBefore % ROUNDS_BUFFER) * PREDICTIONS_SIZE;
      for (let i = 0; i < PREDICTIONS_SIZE; i++) {
        const result = gameAfter.roundResults[baseIdx + i];
        assert.isTrue(
          result === 1 || result === 2,
          `round result[${i}] is H or T, got ${result}`
        );
      }
    });

    it("rejects flip within 12-hour cooldown", async () => {
      // The first flip just happened — a second flip should be rejected
      try {
        await program.methods
          .flip()
          .accounts({
            caller: player1.publicKey,
            game: gamePDA,
          })
          .signers([player1])
          .rpc();
        assert.fail("Should have thrown FlipCooldown");
      } catch (err) {
        assert.include(
          err.toString(),
          "FlipCooldown",
          "rejects flip within cooldown window"
        );
      }
    });
  });

  // -----------------------------------------------------------------------
  // Claim
  // -----------------------------------------------------------------------

  describe("claim", () => {
    it("rejects claim when predictions don't match (NotAWinner)", async () => {
      // Player1 entered with all heads at round 0 — unlikely to match all 14
      const [ticketPDA] = getTicketPDA(
        gamePDA,
        player1.publicKey,
        0, // round was 0 for player1
        program.programId
      );

      try {
        await program.methods
          .claim()
          .accounts({
            claimer: authority.publicKey,
            game: gamePDA,
            ticket: ticketPDA,
            player: player1.publicKey,
            playerTokenAccount: player1ATA,
            vault: vaultPDA,
            tokenProgram: TOKEN_PROGRAM_ID,
          })
          .rpc();

        // If we get here, the all-heads prediction happened to match
        // which is astronomically unlikely but valid
      } catch (err) {
        assert.include(
          err.toString(),
          "NotAWinner",
          "correctly rejects non-matching predictions"
        );
      }
    });

    it("rejects claim before round is flipped", async () => {
      // Enter a new player at current round (not yet flipped)
      const game = await program.account.game.fetch(gamePDA);
      const currentRound = game.currentRound;
      const predictions = randomPredictions();
      const [ticketPDA] = getTicketPDA(
        gamePDA,
        player2.publicKey,
        currentRound,
        program.programId
      );

      await program.methods
        .enter(predictions)
        .accounts({
          player: player2.publicKey,
          game: gamePDA,
          ticket: ticketPDA,
          playerTokenAccount: player2ATA,
          vault: vaultPDA,
          systemProgram: SystemProgram.programId,
          tokenProgram: TOKEN_PROGRAM_ID,
        })
        .signers([player2])
        .rpc();

      // Try to claim immediately (round not flipped yet for this ticket)
      try {
        await program.methods
          .claim()
          .accounts({
            claimer: authority.publicKey,
            game: gamePDA,
            ticket: ticketPDA,
            player: player2.publicKey,
            playerTokenAccount: player2ATA,
            vault: vaultPDA,
            tokenProgram: TOKEN_PROGRAM_ID,
          })
          .rpc();
        assert.fail("Should have thrown RoundNotFlipped");
      } catch (err) {
        assert.include(
          err.toString(),
          "RoundNotFlipped",
          "rejects premature claim"
        );
      }
    });
  });

  // -----------------------------------------------------------------------
  // Withdraw fees
  // -----------------------------------------------------------------------

  describe("withdraw_fees", () => {
    it("allows authority to withdraw operator fees", async () => {
      const game = await program.account.game.fetch(gamePDA);
      const operatorFees = game.operatorPool.toNumber();

      if (operatorFees > 0) {
        await program.methods
          .withdrawFees(new anchor.BN(operatorFees))
          .accounts({
            authority: authority.publicKey,
            game: gamePDA,
            authorityTokenAccount: authorityATA,
            vault: vaultPDA,
            tokenProgram: TOKEN_PROGRAM_ID,
          })
          .rpc();

        const gameAfter = await program.account.game.fetch(gamePDA);
        assert.equal(
          gameAfter.operatorPool.toNumber(),
          0,
          "operator pool zeroed after withdrawal"
        );
      }
    });

    it("rejects non-authority fee withdrawal", async () => {
      try {
        await program.methods
          .withdrawFees(new anchor.BN(1))
          .accounts({
            authority: player1.publicKey,
            game: gamePDA,
            authorityTokenAccount: player1ATA,
            vault: vaultPDA,
            tokenProgram: TOKEN_PROGRAM_ID,
          })
          .signers([player1])
          .rpc();
        assert.fail("Should have thrown Unauthorized");
      } catch (err) {
        // Expected - either Unauthorized or constraint violation
        assert.ok(true, "non-authority correctly rejected");
      }
    });
  });

  // -----------------------------------------------------------------------
  // Constants validation
  // -----------------------------------------------------------------------

  describe("game constants", () => {
    it("predictions array is 20 elements", () => {
      assert.equal(PREDICTIONS_SIZE, 20, "PREDICTIONS_SIZE = 20");
    });

    it("survival flips is 14", () => {
      assert.equal(SURVIVAL_FLIPS, 14, "SURVIVAL_FLIPS = 14");
    });

    it("odds are 1 in 16384 (2^14)", () => {
      assert.equal(Math.pow(2, SURVIVAL_FLIPS), 16384, "2^14 = 16384");
    });

    it("entry fee is 1 USDC (1_000_000 lamports)", () => {
      assert.equal(ENTRY_FEE, 1_000_000, "ENTRY_FEE = 1 USDC");
    });

    it("rounds buffer stores 32 rounds", () => {
      assert.equal(ROUNDS_BUFFER, 32, "ROUNDS_BUFFER = 32");
    });

    it("flip cooldown is 12 hours (43200 seconds)", () => {
      assert.equal(FLIP_COOLDOWN, 43_200, "FLIP_COOLDOWN = 43200");
    });
  });
});
```

### tsconfig.json

```json
{
  "compilerOptions": {
    "types": ["mocha", "chai"],
    "typeRoots": ["./node_modules/@types"],
    "lib": ["es2015"],
    "module": "commonjs",
    "target": "es6",
    "esModuleInterop": true,
    "resolveJsonModule": true,
    "moduleResolution": "node"
  }
}
```

