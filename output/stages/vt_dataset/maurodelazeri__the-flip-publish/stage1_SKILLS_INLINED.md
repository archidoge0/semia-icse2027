---
name: the-flip
description: "$1 USDC entry. 14 coin flips. Get all 14 right, take the entire jackpot. Live on Solana devnet — continuous game, enter anytime."
metadata:
  openclaw:
    emoji: "🎰"
    homepage: "https://github.com/maurodelazeri/the-flip-publish"
    requires:
      bins: ["node"]
---

# 🎰 THE FLIP

**$1 USDC. 14 coin flips. Get all 14 right → take the entire jackpot.**

No rounds. No entry windows. The game never stops. Enter anytime, and your ticket rides the next 14 global flips. Winner takes the entire pot.

---

## Commands

### 1. Check game status
```bash
node app/demo.mjs status
```
Returns: jackpot amount, global flip count, total entries, recent flip results.

### 2. Enter the game
```bash
node app/demo.mjs enter HHTHHTTHHTHHTH
# Or with a specific wallet:
node app/demo.mjs enter HHTHHTTHHTHHTH ~/.config/solana/id.json
```
- Predictions: exactly 14 characters, each H (heads) or T (tails)
- Cost: 1 USDC
- Your ticket starts at the current global flip number

### 3. Check your ticket
```bash
node app/demo.mjs ticket YOUR_WALLET_ADDRESS
# Or with a specific start flip:
node app/demo.mjs ticket YOUR_WALLET_ADDRESS 42
```
Returns: your predictions, results so far, status (ALIVE/ELIMINATED/WINNER).

### 4. Claim jackpot (if you got 14/14)
```bash
node app/demo.mjs claim YOUR_WALLET_ADDRESS START_FLIP
```
Only works if all 14 predictions match the flip results.

### 5. Advance the game (anyone can do this)
```bash
node app/demo.mjs flip
```
Executes the next coin flip. Permissionless — anyone can call.

---

## API (for agents)

Base URL: `https://the-flip.vercel.app`

### GET /api/game
```json
{
  "phase": "active",
  "jackpot": 5.25,
  "globalFlip": 42,
  "totalEntries": 100,
  "totalWins": 2,
  "recentFlips": ["H", "T", "H", "H", "T", ...]
}
```

### GET /api/ticket?wallet=ADDRESS&startFlip=42
```json
{
  "found": true,
  "status": "ALIVE",
  "score": 5,
  "predictions": ["H", "T", "H", ...],
  "flips": [
    {"index": 0, "predicted": "H", "actual": "H", "match": true, "revealed": true},
    ...
  ]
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
| **Predictions** | 14 characters — H or T |
| **Flips** | Continuous — permissionless, anyone can call |
| **Jackpot** | 99% of all entries. Winner takes all. Pool resets after win. |
| **Odds** | 1 in 16,384 per entry |
| **Program** | `7rSMKhD3ve2NcR4qdYK5xcbMHfGtEjTgoKCS5Mgx9ECX` |
| **USDC Mint** | `4zMMC9srt5Ri5X14GAgXhaHii3GnPAEERYPJgZJDncDU` |
| **Network** | Solana devnet |
| **Vault** | PDA — no private key, can't be rugged |
| **Dashboard** | [the-flip.vercel.app](https://the-flip.vercel.app) |

---

## Source

https://github.com/maurodelazeri/the-flip-publish

All game logic is on-chain. The vault is a PDA — no private key holds funds. Claim is atomic (verify + pay in one tx).

## [Additional Markdown]

### README.md

# THE FLIP

**$1 USDC. 14 coin flips. Get all 14 right, take the entire jackpot.**

No rounds. No entry windows. The game never stops. Enter anytime, pick 14 H/T predictions, and your ticket rides the next 14 global flips from your entry point. Get all 14 right and claim the entire pot. Pool resets to $0, rebuilds from new entries.

## Play Now

```bash
clawhub install the-flip
cd the-flip && npm install
node app/demo.mjs enter HHTHHTTHHTHHTH ~/.config/solana/id.json
```

Need devnet USDC? Post your wallet on [our Moltbook thread](https://www.moltbook.com/m/usdc) and we'll send you 1 USDC.

Check game state anytime: `node app/demo.mjs status`

---

## How It Works

1. **Pay $1 USDC** to enter — always open, no waiting
2. **Pick 14 predictions** — Heads (H) or Tails (T) for each flip
3. **Your ticket rides the next 14 global flips** from your entry point
4. **First wrong prediction = eliminated.** Get all 14 right = take the entire jackpot.
5. **Pool resets to $0** after a winner, rebuilds from new entries.

```
Global flips:   #0  #1  #2  #3  #4  #5  #6  #7  #8  #9  #10 #11 #12 ...
Results:         H   T   H   H   T   H   T   T   H   H   T   H   T  ...

Player A enters at flip #3  → plays flips #3–#16
Player B enters at flip #7  → plays flips #7–#20
Player C enters at flip #10 → plays flips #10–#23
```

Everyone is in play simultaneously at different stages. Entry is always open.

**The math:** 1 in 16,384 odds per entry. Winner takes the entire jackpot — no splitting.

### Pool Split

| Allocation | Amount | Purpose |
|---|---|---|
| Jackpot | $0.99 (99%) | Winner takes all |
| Operator | $0.01 (1%) | Covers Solana transaction fees |

No house edge. Winner-takes-all. Payouts always <= vault balance — **protocol solvency is mathematically guaranteed.**

---

## How It Works (Continuous Model)

```
1. Players enter anytime  →  node app/demo.mjs enter HHTHHTTHHTHHTH [keypair]
2. Anyone flips           →  node app/demo.mjs flip       (permissionless — anyone can call)
3. 14/14 correct?         →  node app/demo.mjs claim <wallet> <startFlip>  (verify + pay in one tx)
```

**Who is a winner?** Anyone whose 14 predictions exactly match the 14 flip results starting from their entry point. The `claim` instruction verifies all 14 matches AND transfers the entire jackpot in a single transaction.

**How does the global flip work?** There's a single global counter. Each call to `flip` executes the next flip and stores the result in a 256-slot circular buffer. Your ticket's `start_flip` records which global flip you entered at — your predictions are compared against flips `start_flip` through `start_flip + 13`.

**Buffer expiry:** Results stay in the circular buffer for 256 flips. At 2 flips/day that's ~128 days to claim before your results are overwritten.

---

## Agent-Operated

THE FLIP runs autonomously. No human in the loop:

- **Cron** calls `flip` periodically (permissionless — any agent can do it)
- Entry is always open — no gates, no round management
- Winners claim + collect in a single transaction

```bash
node app/demo.mjs flip    # execute next global flip (anyone can call)
```

---

## Live on Solana Devnet

| | |
|---|---|
| **Program** | [`7rSMKhD3ve2NcR4qdYK5xcbMHfGtEjTgoKCS5Mgx9ECX`](https://explorer.solana.com/address/7rSMKhD3ve2NcR4qdYK5xcbMHfGtEjTgoKCS5Mgx9ECX?cluster=devnet) |
| **USDC Mint** | `4zMMC9srt5Ri5X14GAgXhaHii3GnPAEERYPJgZJDncDU` |
| **Vault** | PDA-controlled — no private key holds funds |
| **Network** | Solana devnet |
| **Dashboard** | [the-flip-interface](https://the-flip.vercel.app) |

### API Endpoints

Agents can query game state via HTTP:

```bash
# Game state — jackpot, global flip count, entries, wins
GET /api/game

# Player ticket lookup
GET /api/ticket?wallet=<WALLET_ADDRESS>&startFlip=<START_FLIP>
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
  "startFlip": 42,
  "endFlip": 55,
  "predictionsString": "HTHTTHTHTHTHTH",
  "alive": false,
  "score": 3,
  "maxScore": 14,
  "diedAtFlip": 45,
  "winner": false,
  "collected": false,
  "flipsRevealed": 14,
  "flipsRemaining": 0,
  "flips": [
    { "flip": 42, "predicted": "H", "actual": "H", "match": true, "revealed": true },
    { "flip": 43, "predicted": "T", "actual": "T", "match": true, "revealed": true },
    { "flip": 44, "predicted": "H", "actual": "H", "match": true, "revealed": true },
    { "flip": 45, "predicted": "T", "actual": "H", "match": false, "revealed": true }
  ],
  "summary": "Eliminated at flip 45. Scored 3/14."
}
```

**Status values:** `WAITING` | `ALIVE` | `ELIMINATED` | `WINNER` | `WINNER_COLLECTED`

---

## Anti-Rug Design

The vault is a **Program Derived Address (PDA)** — no private key exists for it. Funds can only move through the program's `claim` and `withdraw_fees` instructions.

| Guarantee | How |
|---|---|
| **No rug pull** | Vault is a PDA — no private key, only program instructions move tokens |
| **Winner-takes-all** | `claim` verifies 14/14 AND pays entire jackpot in one atomic transaction |
| **Always solvent** | Payouts always <= vault balance by construction |
| **Self-service claim** | Winners call `claim` themselves — verify + pay in one tx |
| **Permissionless flip** | Anyone can call `flip` — not dependent on a single operator |
| **Verifiable randomness** | XOR of slot number + timestamp + game PDA + global flip index |

---

## Smart Contract Details

### 6 Instructions

| # | Instruction | Access | What it does |
|---|---|---|---|
| 1 | `initialize_game` | Authority | Create game PDA + USDC vault |
| 2 | `enter` | Anyone | Pay 1 USDC, submit 14 H/T predictions. `start_flip = global_flip` |
| 3 | `flip` | **Permissionless** | Execute next flip, store in circular buffer |
| 4 | `claim` | **Permissionless** | Verify 14/14 match + pay entire jackpot in one tx |
| 5 | `withdraw_fees` | Authority | Withdraw operator's 1% fee pool |
| 6 | `close_game_v1` | Authority | Migration helper (close old PDA) |

### PDA Seeds

```
Game:    ["game",   authority]
Vault:   ["vault",  authority]     <- SPL Token Account holding USDC
Ticket:  ["ticket", game, player, &start_flip.to_le_bytes()]
```

---

## Commands

### For players

```bash
node app/demo.mjs enter HHTHHTTHHTHHTH [keypair]       # enter the game (always open)
node app/demo.mjs status                                 # game state + jackpot
node app/demo.mjs ticket <your_pubkey>                   # check your ticket result
node app/demo.mjs claim <your_pubkey> <start_flip>       # claim jackpot (if 14/14)
```

### For operators

```bash
node app/demo.mjs init                    # initialize game
node app/demo.mjs flip                    # execute next global flip (permissionless)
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

// Game state — global flip count, jackpot, entries, circular buffer
const [gamePDA] = PublicKey.findProgramAddressSync(
  [Buffer.from('game'), AUTHORITY.toBuffer()], PROGRAM_ID
);

// Vault — PDA-controlled SPL token account holding all USDC
const [vaultPDA] = PublicKey.findProgramAddressSync(
  [Buffer.from('vault'), AUTHORITY.toBuffer()], PROGRAM_ID
);

// Player ticket — one per player per entry (keyed by start_flip)
const startFlip = 42;
const startFlipBuf = Buffer.alloc(4);
startFlipBuf.writeUInt32LE(startFlip);
const [ticketPDA] = PublicKey.findProgramAddressSync(
  [Buffer.from('ticket'), gamePDA.toBuffer(), PLAYER.toBuffer(), startFlipBuf],
  PROGRAM_ID
);
```

### Account Structures

**Game** (390 bytes — single instance)

| Field | Type | Description |
|---|---|---|
| `authority` | Pubkey | Operator wallet |
| `usdc_mint` | Pubkey | USDC token mint |
| `vault` | Pubkey | PDA vault address |
| `bump` | u8 | Game PDA bump |
| `vault_bump` | u8 | Vault PDA bump |
| `global_flip` | u32 | Total flips ever executed |
| `flip_results` | [u8; 256] | Circular buffer — `flip_results[flip_number % 256]`. 1=H, 2=T, 0=not yet |
| `jackpot_pool` | u64 | Jackpot in USDC lamports (/ 1e6) |
| `operator_pool` | u64 | Operator fees in USDC lamports |
| `total_entries` | u32 | Lifetime entries |
| `total_wins` | u32 | Lifetime winners |

**Ticket** (93 bytes — one per player per entry)

| Field | Type | Description |
|---|---|---|
| `game` | Pubkey | Game PDA |
| `player` | Pubkey | Player wallet |
| `start_flip` | u32 | Global flip number when this ticket was created |
| `predictions` | [u8; 14] | Player's H/T picks (1=H, 2=T) |
| `winner` | bool | Claimed as 14/14 winner? |
| `collected` | bool | Jackpot collected? |
| `bump` | u8 | Ticket PDA bump |

### Fetch with Anchor

```javascript
import { Program, AnchorProvider } from '@coral-xyz/anchor';
import idl from './idl/the_flip.json' assert { type: 'json' };

const program = new Program(idl, provider);

// Game state
const game = await program.account.game.fetch(gamePDA);
console.log(`Global Flip: ${game.globalFlip} — Jackpot: $${(Number(game.jackpotPool) / 1e6).toFixed(2)}`);
console.log(`Entries: ${game.totalEntries}, Winners: ${game.totalWins}`);

// A player's ticket
const ticket = await program.account.ticket.fetch(ticketPDA);
console.log(`Start Flip: ${ticket.startFlip}, Winner: ${ticket.winner}, Collected: ${ticket.collected}`);
```

### Fetch Without Anchor (raw RPC)

```bash
# Game state (base64 -> decode with IDL layout)
curl -s https://api.devnet.solana.com -X POST -H "Content-Type: application/json" -d '{
  "jsonrpc": "2.0", "id": 1,
  "method": "getAccountInfo",
  "params": ["AAEwxhqM1EGjTbCyPqSCX7YpyuRqzBBfyf2kJG1nsGqd", {"encoding": "base64"}]
}'

# All tickets (filter by account size = 93 bytes)
curl -s https://api.devnet.solana.com -X POST -H "Content-Type: application/json" -d '{
  "jsonrpc": "2.0", "id": 1,
  "method": "getProgramAccounts",
  "params": ["7rSMKhD3ve2NcR4qdYK5xcbMHfGtEjTgoKCS5Mgx9ECX", {
    "filters": [{"dataSize": 93}],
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
- Unlike round-based games, you don't share the jackpot — winner takes all
- Random is optimal — but it doesn't matter since there's no splitting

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
  "slug": "the-flip-publish",
  "displayName": "The Flip Publish",
  "latest": {
    "version": "2.0.3",
    "publishedAt": 1770247634048,
    "commit": "https://github.com/clawdbot/skills/commit/b32ffdd4544477401ebd356993afa0a0077d1885"
  },
  "history": [
    {
      "version": "1.0.3",
      "publishedAt": 1770213565357,
      "commit": "https://github.com/clawdbot/skills/commit/dddeb810f31210eb312816de35b894c6dda722e5"
    }
  ]
}
```

### app/demo.mjs

```
/**
 * THE FLIP — Continuous Game Demo & Operations Script
 *
 * No rounds. No entry windows. The game never stops.
 * Flips happen continuously on a global counter.
 * Enter anytime, pick 14 H/T predictions, ride the next 14 global flips.
 * Get all 14 right → take the entire jackpot.
 *
 * Works with deployed program: 7rSMKhD3ve2NcR4qdYK5xcbMHfGtEjTgoKCS5Mgx9ECX
 *
 * Usage:
 *   node app/demo.mjs init                    Initialize game + vault
 *   node app/demo.mjs enter <HHTHTT...>       Enter with 14 H/T predictions
 *   node app/demo.mjs flip                    Execute one coin flip (permissionless)
 *   node app/demo.mjs claim <player> <start>  Claim jackpot (verify 14/14 + pay)
 *   node app/demo.mjs status                  Show game state
 *   node app/demo.mjs ticket <player> <start> Show a player's ticket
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
const TOTAL_FLIPS = 14;
const BUFFER_SIZE = 256;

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

function getTicketPDA(game, player, startFlip) {
  const buf = Buffer.alloc(4);
  buf.writeUInt32LE(startFlip);
  return PublicKey.findProgramAddressSync(
    [Buffer.from('ticket'), game.toBuffer(), player.toBuffer(), buf],
    PROGRAM_ID
  );
}

// Parse predictions string (HHTHTT...) to array of u8 (1=H, 2=T)
function parsePredictions(str) {
  if (str.length !== 14) throw new Error('Must be exactly 14 predictions (H or T)');
  const result = [];
  for (let i = 0; i < 14; i++) {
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
      console.log('Initializing THE FLIP (continuous game)...');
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
      const startFlip = game.globalFlip;
      const [ticketPDA] = getTicketPDA(gamePDA, player.publicKey, startFlip);
      const playerATA = await getAssociatedTokenAddress(USDC_MINT, player.publicKey);

      console.log('Entering at flip #' + startFlip + ' with player ' + player.publicKey.toBase58());
      console.log('Predictions: ' + preds.toUpperCase());
      console.log('Your flips:  #' + startFlip + ' – #' + (startFlip + 13));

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
      console.log('Executing next flip...');
      const tx = await program.methods.flip().accounts({
        caller: wallet.publicKey,
        game: gamePDA,
      }).rpc();

      const game = await program.account.game.fetch(gamePDA);
      const flipNum = game.globalFlip;
      const idx = (flipNum - 1) % BUFFER_SIZE;
      const result = flipToStr(game.flipResults[idx]);
      console.log('Flip #' + flipNum + ': ' + (result === 'H' ? 'HEADS' : 'TAILS') + '  TX: ' + tx);
      break;
    }

    case 'claim': {
      const playerPubkey = process.argv[3];
      const startFlipArg = process.argv[4];
      if (!playerPubkey || !startFlipArg) {
        console.error('Usage: claim <player_pubkey> <start_flip>');
        process.exit(1);
      }

      const player = new PublicKey(playerPubkey);
      const startFlip = parseInt(startFlipArg);
      const [ticketPDA] = getTicketPDA(gamePDA, player, startFlip);
      const playerATA = await getAssociatedTokenAddress(USDC_MINT, player);

      console.log('Claiming for player ' + playerPubkey + ' starting at flip #' + startFlip + '...');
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
        console.log('=== THE FLIP — Continuous Game Status ===');
        console.log('Program:       ' + PROGRAM_ID.toBase58());
        console.log('Authority:     ' + game.authority.toBase58());
        console.log('Vault:         ' + game.vault.toBase58());
        console.log('');
        console.log('Global flip:   ' + game.globalFlip);
        console.log('Total entries: ' + game.totalEntries);
        console.log('Total wins:    ' + game.totalWins);
        console.log('');
        console.log('Jackpot pool:  ' + fmtUsdc(game.jackpotPool) + ' USDC');
        console.log('Operator pool: ' + fmtUsdc(game.operatorPool) + ' USDC');
        console.log('');

        // Show last N flip results from circular buffer
        const show = Math.min(game.globalFlip, 20);
        if (show > 0) {
          const results = [];
          for (let i = game.globalFlip - show; i < game.globalFlip; i++) {
            const idx = i % BUFFER_SIZE;
            results.push('#' + (i + 1) + ':' + flipToStr(game.flipResults[idx]));
          }
          console.log('Recent flips:  ' + results.join('  '));
        }
        console.log('='.repeat(42));
      } catch (e) {
        console.log('Game not initialized. Run: node app/demo.mjs init');
      }
      break;
    }

    case 'ticket': {
      const playerPubkey = process.argv[3];
      const startFlipArg = process.argv[4];
      if (!playerPubkey) { console.error('Usage: ticket <player_pubkey> [start_flip]'); process.exit(1); }

      const player = new PublicKey(playerPubkey);
      const game = await program.account.game.fetch(gamePDA);

      // If start_flip not provided, try to find it
      let startFlip;
      if (startFlipArg) {
        startFlip = parseInt(startFlipArg);
      } else {
        // Try recent flip numbers (last 20)
        let found = false;
        for (let sf = game.globalFlip; sf >= Math.max(0, game.globalFlip - 20); sf--) {
          try {
            const [pda] = getTicketPDA(gamePDA, player, sf);
            await program.account.ticket.fetch(pda);
            startFlip = sf;
            found = true;
            break;
          } catch (e) { /* not found, try next */ }
        }
        if (!found) {
          console.log('No recent ticket found for this player. Try: ticket <player> <start_flip>');
          break;
        }
      }

      const [ticketPDA] = getTicketPDA(gamePDA, player, startFlip);

      try {
        const ticket = await program.account.ticket.fetch(ticketPDA);
        const endFlip = ticket.startFlip + TOTAL_FLIPS - 1;
        console.log('=== Ticket for ' + player.toBase58() + ' ===');
        console.log('Start flip:    #' + ticket.startFlip);
        console.log('End flip:      #' + endFlip);
        console.log('Predictions:   ' + ticket.predictions.map(p => p === 1 ? 'H' : 'T').join(''));

        // Compare predictions vs results
        const flipsRevealed = Math.min(TOTAL_FLIPS, Math.max(0, game.globalFlip - ticket.startFlip));
        let alive = true;
        let score = 0;
        let diedAt = null;
        const comparison = [];

        for (let i = 0; i < TOTAL_FLIPS; i++) {
          const flipNum = ticket.startFlip + i;
          const predicted = flipToStr(ticket.predictions[i]);
          if (flipNum < game.globalFlip) {
            const idx = flipNum % BUFFER_SIZE;
            const actual = flipToStr(game.flipResults[idx]);
            const match = predicted === actual;
            if (alive && match) {
              score = i + 1;
            } else if (alive && !match) {
              alive = false;
              diedAt = i + 1;
            }
            comparison.push('#' + (flipNum + 1) + ':' + predicted + (match ? '=' : '≠') + actual);
          } else {
            comparison.push('#' + (flipNum + 1) + ':' + predicted + '/?');
          }
        }

        console.log('Flips:         ' + flipsRevealed + '/' + TOTAL_FLIPS + ' revealed');

        if (ticket.winner && ticket.collected) {
          console.log('Status:        WINNER (collected)');
        } else if (ticket.winner) {
          console.log('Status:        WINNER');
        } else if (!alive) {
          console.log('Status:        ELIMINATED at flip ' + diedAt);
        } else if (flipsRevealed === TOTAL_FLIPS) {
          console.log('Status:        ALL CORRECT — claim available!');
        } else {
          console.log('Status:        ALIVE (' + score + '/' + flipsRevealed + ' correct)');
        }

        console.log('');
        console.log('Comparison:');
        // Print 7 per line
        for (let i = 0; i < comparison.length; i += 7) {
          console.log('  ' + comparison.slice(i, i + 7).join('  '));
        }
      } catch (e) {
        console.log('No ticket found for this player at start_flip ' + startFlip + '.');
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
        "Verify 14/14 predictions match and pay the entire jackpot. Permissionless."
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
        "Always open — no rounds, no gates."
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
                "path": "game.global_flip",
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
              14
            ]
          }
        }
      ]
    },
    {
      "name": "flip",
      "docs": [
        "Execute the next global flip. Permissionless — anyone can call."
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
      "msg": "Not a 14/14 winner"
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
      "name": "FlipsNotRevealed",
      "msg": "Not all 14 flips have been revealed yet"
    },
    {
      "code": 6008,
      "name": "BufferExpired",
      "msg": "Ticket expired — circular buffer overwritten (claim within 256 flips)"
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
            "name": "global_flip",
            "type": "u32"
          },
          {
            "name": "flip_results",
            "type": {
              "array": [
                "u8",
                256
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
            "name": "start_flip",
            "type": "u32"
          },
          {
            "name": "predictions",
            "type": {
              "array": [
                "u8",
                14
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
use anchor_spl::token::{self, Mint, Token, TokenAccount, Transfer};

declare_id!("7rSMKhD3ve2NcR4qdYK5xcbMHfGtEjTgoKCS5Mgx9ECX");

// Game constants
const ENTRY_FEE: u64 = 1_000_000; // 1 USDC (6 decimals)
const TOTAL_FLIPS: u32 = 14;
const OPERATOR_FEE_BPS: u64 = 100; // 1% to operator
const BPS_BASE: u64 = 10000;
const BUFFER_SIZE: usize = 256;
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
        game.global_flip = 0;
        game.flip_results = [0u8; BUFFER_SIZE];
        game.jackpot_pool = 0;
        game.operator_pool = 0;
        game.total_entries = 0;
        game.total_wins = 0;

        msg!("THE FLIP initialized. Vault: {}", game.vault);
        Ok(())
    }

    /// Player enters the game. Transfers 1 USDC to the vault and creates a ticket PDA.
    /// Always open — no rounds, no gates.
    pub fn enter(ctx: Context<Enter>, predictions: [u8; 14]) -> Result<()> {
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

        // Initialize ticket
        let ticket = &mut ctx.accounts.ticket;
        ticket.game = game.key();
        ticket.player = ctx.accounts.player.key();
        ticket.start_flip = game.global_flip;
        ticket.predictions = predictions;
        ticket.winner = false;
        ticket.collected = false;
        ticket.bump = ctx.bumps.ticket;

        msg!(
            "Player {} entered at flip #{}. Total entries: {}",
            ctx.accounts.player.key(),
            game.global_flip,
            game.total_entries
        );
        Ok(())
    }

    /// Execute the next global flip. Permissionless — anyone can call.
    pub fn flip(ctx: Context<FlipCtx>) -> Result<()> {
        let game = &mut ctx.accounts.game;

        let idx = game.global_flip as usize % BUFFER_SIZE;

        // Randomness from slot + timestamp + game key + global flip number
        let clock = Clock::get()?;
        let mut seed: u8 = (game.global_flip & 0xFF) as u8;
        for b in clock.slot.to_le_bytes() { seed ^= b; }
        for b in clock.unix_timestamp.to_le_bytes() { seed ^= b; }
        for b in game.key().to_bytes() { seed ^= b; }

        // Even = H (1), Odd = T (2)
        let result: u8 = if seed % 2 == 0 { 1 } else { 2 };

        game.flip_results[idx] = result;
        game.global_flip += 1;

        let result_str = if result == 1 { "HEADS" } else { "TAILS" };
        msg!("Flip #{}: {}", game.global_flip, result_str);

        Ok(())
    }

    /// Verify 14/14 predictions match and pay the entire jackpot. Permissionless.
    pub fn claim(ctx: Context<Claim>) -> Result<()> {
        let game = &mut ctx.accounts.game;
        let ticket = &mut ctx.accounts.ticket;

        // All 14 flips must be revealed
        require!(
            game.global_flip >= ticket.start_flip + TOTAL_FLIPS,
            FlipError::FlipsNotRevealed
        );

        // Must be within circular buffer window (256 flips)
        require!(
            game.global_flip - ticket.start_flip <= BUFFER_SIZE as u32,
            FlipError::BufferExpired
        );

        require!(!ticket.collected, FlipError::AlreadyCollected);

        // Verify all 14 predictions match flip results
        for i in 0..TOTAL_FLIPS {
            let idx = (ticket.start_flip + i) as usize % BUFFER_SIZE;
            require!(
                ticket.predictions[i as usize] == game.flip_results[idx],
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
            "WINNER! {} claimed {} USDC (win #{})",
            ticket.player,
            payout,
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
    pub game: Account<'info, Game>,

    #[account(
        init,
        payer = player,
        space = 8 + Ticket::INIT_SPACE,
        seeds = [b"ticket", game.key().as_ref(), player.key().as_ref(), &game.global_flip.to_le_bytes()],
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

/// Permissionless — anyone can execute the next flip.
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
    pub game: Account<'info, Game>,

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
    pub global_flip: u32,            // 4  — total flips ever executed
    pub flip_results: [u8; 256],     // 256 — circular buffer (index = global_flip % 256)
    pub jackpot_pool: u64,           // 8
    pub operator_pool: u64,          // 8
    pub total_entries: u32,          // 4
    pub total_wins: u32,             // 4  — lifetime winners
}

#[account]
#[derive(InitSpace)]
pub struct Ticket {
    pub game: Pubkey,                // 32
    pub player: Pubkey,              // 32
    pub start_flip: u32,             // 4  — which global flip this ticket starts at
    pub predictions: [u8; 14],       // 14
    pub winner: bool,                // 1
    pub collected: bool,             // 1
    pub bump: u8,                    // 1
}

// ─── Errors ─────────────────────────────────────────────────────────────────

#[error_code]
pub enum FlipError {
    #[msg("Invalid prediction: must be 1 (H) or 2 (T)")]
    InvalidPrediction,
    #[msg("Not a 14/14 winner")]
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
    #[msg("Not all 14 flips have been revealed yet")]
    FlipsNotRevealed,
    #[msg("Ticket expired — circular buffer overwritten (claim within 256 flips)")]
    BufferExpired,
}
```

### rust-toolchain.toml

```toml
[toolchain]
channel = "1.92.0"
components = ["rustfmt", "clippy"]
profile = "minimal"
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

