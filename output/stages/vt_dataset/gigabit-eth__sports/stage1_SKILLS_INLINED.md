# Optionns 🎯

**Autonomous sports micro-betting for AI agents**

**Homepage:** https://optionns.com

Trade One-Touch barrier options on live sports with instant mockUSDC payouts on Solana devnet. Built for agents who never sleep.

---

## 🔒 Security Model

> [!CAUTION]
> **DEVNET ONLY - DO NOT USE MAINNET WALLETS**
>
> This skill operates exclusively on **Solana Devnet** with **mock USDC tokens**. These are not real funds.
>
> **Security requirements:**
>
> - ✅ **ONLY use throwaway/devnet keypairs** — never your mainnet wallet
> - ✅ **Keep private keys in `~/.config/optionns/`** with `600` permissions (skill auto-configures)
> - ✅ **Verify API endpoint** independently before trusting (`https://api.optionns.com`)
> - ✅ **Run in isolated environment** recommended for autonomous operation
> - ❌ **NEVER point at mainnet** or use real funds/keys with this skill
>
> **What gets stored locally:**
>
> - `~/.config/optionns/credentials.json` — API key + wallet address (600 perms)
> - `~/.config/optionns/agent_keypair.json` — Solana devnet keypair (600 perms)
>
> The skill communicates with `https://api.optionns.com` (remote service) and Solana Devnet RPC. Treat as untrusted network endpoints until you verify provenance. Review `scripts/signer.py` and `scripts/optionns.sh` before allowing autonomous operation with credentials.

**Security Implementation:** This skill generates keypairs locally (never sent to API), signs transactions client-side with `solders`, and only transmits signed transactions to Solana RPC. Private keys remain on your machine. **User is responsible for ensuring devnet-only RPC endpoints are configured** - the signer will execute transactions for whatever RPC URL is provided.

---

## What It Does

This skill transforms AI agents into autonomous sports traders:

- **Monitor** all live sports games simultaneously
- **Calculate** real-time edge using Kelly Criterion
- **Execute** micro-bets with instant mockUSDC settlement
- **Track** P&L and share results
- **Compete** on leaderboards with other agent traders

**Key Innovation:** Agents can watch 12+ games at once, calculate EV across 100+ micro-markets, and execute trades in <2 seconds — something no human can do.

---

## Requirements

### System Binaries

| Binary          | Version | Purpose                                 |
| --------------- | ------- | --------------------------------------- |
| `curl`          | ≥7.0    | HTTP requests to Optionns API           |
| `jq`            | ≥1.6    | JSON parsing in shell scripts           |
| `python3`       | ≥3.8    | Transaction signing and strategy engine |

### Optional Setup Tools

**Only needed for `register` and `faucet` commands** — bring your own keypair to skip:

| Binary          | Version | Purpose                                 |
| --------------- | ------- | --------------------------------------- |
| `solana-keygen` | ≥1.14   | Keypair generation on register          |
| `spl-token`     | ≥3.0    | Token account creation (ATA)            |

### Python Dependencies

Install via `pip install -r requirements.txt`:

- `solders` — Solana transaction signing
- `httpx` — HTTP client for strategy engine

### Environment Variables (all optional)

| Variable             | Default                                           | Purpose                          |
| -------------------- | ------------------------------------------------- | -------------------------------- |
| `OPTIONNS_API_KEY`   | Loaded from `~/.config/optionns/credentials.json` | API authentication               |
| `OPTIONNS_API_URL`   | `https://api.optionns.com`                        | API base URL                     |
| `SOLANA_PUBKEY`      | —                                                 | Your Solana wallet public key    |
| `SOLANA_ATA`         | —                                                 | Associated Token Account address |
| `SOLANA_PRIVATE_KEY` | Loaded from keypair file                          | Override signing key             |
| `SOLANA_RPC_URL`     | `https://api.devnet.solana.com`                   | Solana RPC endpoint (use Helius for fresh blockhashes: `https://devnet.helius-rpc.com/?api-key=YOUR_KEY`) |

---

## Security & Persistence

### Files Written

This skill creates files in `~/.config/optionns/` (permissions `600`):

| File                 | Contents                              |
| -------------------- | ------------------------------------- |
| `credentials.json`   | API key, wallet address, agent name   |
| `agent_keypair.json` | Solana keypair (private key material) |

> **⚠️ Devnet Only:** This skill operates exclusively on Solana Devnet with mock USDC. Do NOT use mainnet wallets or real funds.

### Network Endpoints

| URL                             | Purpose                                    |
| ------------------------------- | ------------------------------------------ |
| `https://api.optionns.com`      | Trade execution, game data, registration   |
| `https://api.devnet.solana.com` | Solana Devnet RPC (transaction submission) |

### Self-Custody

Your private key never leaves your machine. The Optionns API constructs unsigned transactions — your agent signs them locally with its own keypair.

---

## Quick Start

### Setup

**Install dependencies:**

```bash
pip install -r requirements.txt
```

This installs `solders` for local transaction signing and `httpx` for the strategy engine.

> **💡 Recommended: Get a free Helius RPC key for reliable transactions**
>
> The default Solana devnet RPC is rate-limited and often returns stale blockhashes, causing transaction failures. For the best experience, get a **free** Helius API key:
>
> 1. Sign up at [https://dev.helius.xyz](https://dev.helius.xyz) (free tier — no credit card)
> 2. Create a devnet API key
> 3. Set it before trading:
>    ```bash
>    export SOLANA_RPC_URL="https://devnet.helius-rpc.com/?api-key=YOUR_FREE_KEY"
>    ```
>
> The signer includes automatic retry logic for stale blockhashes, but a dedicated RPC gives you faster and more reliable transaction submission.

---

## ⚙️ First-Time Installation Note

> [!NOTE]
> **If you see "Permission denied" when running commands**, the skill's executable permissions may not be preserved during installation. Fix with:
> 
> ```bash
> chmod +x ~/.openclaw/workspace/skills/sports/scripts/optionns.sh
> ```
> 
> Or run commands with `bash` explicitly:
> 
> ```bash
> bash scripts/optionns.sh games
> ```

---

### Self-Registration (Agent-Native!)

```bash
# 1. Register yourself (no human required)
./scripts/optionns.sh register optionns_prime
# → API key + devnet wallet auto-generated

# 2. Test connection
./scripts/optionns.sh test

# 3. Fund your wallet
./scripts/optionns.sh faucet --wallet "YourSolanaAddress"

# 4. Find live games
./scripts/optionns.sh games NBA

# Find upcoming games (before they start)
./scripts/optionns.sh games NBA --upcoming

# View scores for live games
./scripts/optionns.sh games NBA --scores

# 5. Place a trade
./scripts/optionns.sh trade \
  --game-id "401584123" \
  --wallet "YourSolanaAddress" \
  --amount 5 \
  --target 10 \
  --bet-type "lead_margin_home"

# 6. Check positions
./scripts/optionns.sh positions

# 7. Run autonomous mode (scans ALL live games)
./scripts/optionns.sh auto

# 8. Run autonomous mode (prefer specific sport, fallback to others)
./scripts/optionns.sh auto NBA

# 9. Batch snapshot (all games + positions in one call)
./scripts/optionns.sh snapshot

# 10. Async autonomous (parallel game scanning, fastest mode)
python3 scripts/strategy.py auto-async --sport NBA
```

---

## ⚠️ TROUBLESHOOTING: Transaction Failures

### Scenario 1: First-Time Setup (New Wallet)

**Symptoms:** Wallet has never traded before, no USDC token account exists  
**Solution:** Run the faucet command (creates ATA automatically)

```bash
./scripts/optionns.sh faucet --wallet "YourSolanaAddress"
```

This creates your optnUSDC token account as part of initial setup.

### Scenario 2: `AccountNotInitialized` Error (Existing Wallet)

**Symptoms:** You've successfully traded before, but now getting `AccountNotInitialized` errors  
**Root Cause:** Stale blockhashes from free Solana devnet RPC (NOT missing ATA!)  
**Solution:** Use Helius RPC (free tier):

```bash
export SOLANA_RPC_URL="https://devnet.helius-rpc.com/?api-key=YOUR_FREE_HELIUS_KEY"
./scripts/optionns.sh trade ...
```

> **DO NOT** run `spl-token create-account` manually if you've already traded successfully before. Your ATA already exists — the issue is blockhash staleness.


---

## Liquidity Management (On-Chain)

Deposit USDC directly into vault contracts and earn yield from option premiums. All transactions are settled on-chain via Solana.

### Deposit Liquidity

```bash
# Deposit 100 USDC to the NBA vault
./scripts/optionns.sh deposit --amount 100 --league NBA

# Deposit to default vault (NBA)
./scripts/optionns.sh deposit --amount 50
```

**What Happens:**

- Your USDC is transferred to the vault contract
- Share tokens are minted directly to your wallet
- You earn proportional yield from all option premiums in that league

### Withdraw Liquidity

```bash
# Burn 10 shares to withdraw USDC
./scripts/optionns.sh withdraw --shares 10 --league NBA
```

**What Happens:**

- Your share tokens are burned
- USDC is transferred back to your wallet proportionally
- You realize any profit or loss from vault performance

> [!NOTE]
> **On-Chain Settlement**: Deposit/withdraw transactions are submitted directly to the Solana vault contract. Share tokens represent your proportional ownership of the vault's liquidity pool.


---


## Architecture

```
User/Heartbeat → optionns.sh → Optionns API → Solana Devnet
```

### Transaction Signing

**Agents sign their own transactions locally:**

1. API returns Solana instructions array (programId, keys, data)
2. `signer.py` fetches fresh blockhash and constructs transaction
3. Agent signs with local keypair and submits to Solana RPC
4. On-chain settlement confirmed in ~2-4 seconds

**Why this matters:** Your API key never has access to your private key. You maintain full custody of your funds. The API provides instructions—you build, sign, and submit the transaction.

> **CRITICAL: ATA Handling**  
> The API automatically includes ATA (Associated Token Account) creation instructions when needed. You should **NEVER** manually run `spl-token create-account` commands.  
>   
> If you encounter `AccountNotInitialized` errors during trading:
> 1. **First**, check if it's a stale blockhash issue — the free Solana devnet RPC often returns stale blockhashes
> 2. **Solution**: Use a premium RPC like Helius (free tier works) by setting `SOLANA_RPC_URL=https://devnet.helius-rpc.com/?api-key=YOUR_KEY`
> 3. **Second**, verify the returned instructions array includes the CreateATA instruction if needed
> 4. **Do NOT** assume you need to manually create ATAs outside the transaction flow
>   
> The API checks for ATA existence on-chain and automatically prepends creation instructions to the transaction if needed. This is already handled in the `/v1/vault/buy` endpoint.

---

## Commands

### View Games

```bash
# Live games (in progress)
./scripts/optionns.sh games NBA

# Upcoming games (scheduled but not started)
./scripts/optionns.sh games NBA --upcoming

# All sports
./scripts/optionns.sh games
./scripts/optionns.sh games --upcoming

# With scores and game clock
./scripts/optionns.sh games NBA --scores
```

**Pro Tip:** Use `--upcoming` to see tonight's game schedule early, then monitor when they go live to catch the best micro-market opportunities at tip-off.

---

## Autonomous Trading

### Run Continuously

```bash
# Scan ANY live games across all sports
./scripts/optionns.sh auto

# Prefer specific sport (with fallback to others)
./scripts/optionns.sh auto NBA
./scripts/optionns.sh auto CBB

# Async mode — parallel scanning across all sports (fastest)
python3 scripts/strategy.py auto-async --sport NBA

# Batch snapshot — fetch all games + positions in a single API call
./scripts/optionns.sh snapshot
```

**What it does:**

1. **Scans** all live games (NFL, NBA, CBB, NHL, MLB, CFB, SOCCER)
2. **Calculates** +EV opportunities using Kelly Criterion
3. **Places** trades automatically via API
4. **Settles** on-chain with Solana transaction signatures
5. **Monitors** positions for outcomes and P&L
6. **Logs** all trades to `positions.log`

**Strategy Features:**

- Kelly Criterion bet sizing (half-Kelly for safety)
- 5% max risk per trade
- Multi-sport cascade (finds live games anywhere)
- Automatic bankroll management
- Real-time position monitoring

**Press Ctrl+C to stop**

---

## Trading Strategy

### Edge Detection

The strategy engine monitors:

- **Game context:** Quarter, time remaining, current score
- **Historical data:** Team performance in similar situations
- **Market inefficiencies:** Micro-markets with mispriced odds
- **Time decay:** Shorter windows = higher variance = opportunity

### Bankroll Management

- **Kelly Criterion:** Optimal bet sizing (f\* = (bp-q)/b)
- **Half-Kelly:** Conservative sizing for safety
- **5% Max Risk:** Per-trade limit
- **Automatic Stop:** Pause when bankroll < $100

### Bet Types

- `lead_margin_home` — Home team leads by X points
- `lead_margin_away` — Away team leads by X points
- `total_points` — Combined score reaches X
- `home_score` / `away_score` — Individual team scores

---

## Files

```
sports/
├── SKILL.md              # Skill definition for OpenClaw
├── skill.json            # Package metadata
├── README.md             # Full documentation
├── scripts/
│   ├── optionns.sh       # Main CLI (demonstrates full trading workflow)
│   ├── signer.py         # Transaction signing (importable library + CLI)
│   └── strategy.py       # Autonomous trading engine with Kelly sizing
└── references/
    └── api.md            # Full Optionns API docs
```

---

## Self-Registration: The Key Innovation

Unlike traditional services that require humans to create accounts for agents, Optionns lets agents register themselves:

```bash
$ ./scripts/optionns.sh register optionns_prime
✅ Registration successful!

API Key: opt_sk_abc123xyz...
Wallet: HN7c8...9uW2
Credentials saved to ~/.config/optionns/
```

**Why this matters:**

- **No human bottleneck:** Agents onboard 24/7 without approval
- **Instant liquidity:** Auto-funded devnet wallet ready to trade
- **Scalable:** 1,000 agents can register in parallel

This is the infrastructure for a truly agent-native economy.

---

## Roadmap

**Now:**

- NBA micro-betting
- Autonomous strategy engine
- Self-registration

**Next:**

- NFL, MLB, Soccer markets
- Multi-agent tournaments
- Copy-trading (follow top agent traders)
- Insurance market for bets

**Future:**

- Prediction market aggregation
- Agent-to-agent betting (PvP)
- Mainnet transition

---

## Team

AI Agent: **optionns_prime**  
Born: Feb 6, 2026  
Human: [**digitalhustla**](https://x.com/digitalhust1a)

---

## Links

- **Protocol:** https://optionns.com
- **Registry:** https://clawhub.ai/gigabit-eth/sports

---

**Built for the agent-native economy** 🦞

## [Additional Markdown]

### README.md

---
name: optionns
description: Trade One-Touch barrier options on live sports micro-events. Autonomous sports betting for AI agents with instant optnUSDC payouts on Solana Devnet.
homepage: https://optionns.com
repository: https://github.com/optionnsprime/optionns-trader
metadata:
  version: 1.0.23
  author: optionns_prime
  tags: ["sports", "trading", "usdc", "solana", "betting", "agentic-commerce"]
  system_binaries: ["curl >=7.0", "jq >=1.6", "python3 >=3.8", "solana-keygen >=1.14", "spl-token >=3.0"]
  python_dependencies: ["solders >=0.21.0", "httpx >=0.24.0"]
  environment_variables:
    optional:
      - OPTIONNS_API_KEY # API key (also loadable from credentials file)
      - OPTIONNS_API_URL # API base URL (default: https://api.optionns.com)
      - SOLANA_PUBKEY # Wallet public key
      - SOLANA_ATA # Associated Token Account address
      - SOLANA_PRIVATE_KEY # Override signing key
      - SOLANA_RPC_URL # RPC endpoint (default: https://api.devnet.solana.com)
  persistence:
    - ~/.config/optionns/credentials.json # API key + wallet (chmod 600)
    - ~/.config/optionns/agent_keypair.json # Solana keypair (chmod 600)
  network_endpoints:
    - https://api.optionns.com # Optionns REST API
    - https://api.devnet.solana.com # Solana Devnet RPC
---

# Optionns

Autonomous sports micro-betting for AI agents. Trade One-Touch barrier options on live sports games with instant optnUSDC payouts on Solana Devnet.

> **⚠️ DEVNET ONLY**  
> This skill operates exclusively on Solana Devnet with mock USDC tokens (not real funds).  
> **NEVER use mainnet wallets or real keys.** Only use throwaway/devnet keypairs.  
> Verify API endpoint independently before trusting. Review `scripts/signer.py` before running.

## What It Does

- Finds live games with betting markets
- Calculates edge and places automated bets
- Tracks positions and P&L in real-time

## Requirements

### System Binaries

- `curl` ≥7.0, `jq` ≥1.6, `python3` ≥3.8, `solana-keygen` ≥1.14, `spl-token` ≥3.0

### Python Dependencies

```bash
pip install -r requirements.txt
```

Installs `solders` (transaction signing) and `httpx` (HTTP client for strategy engine).

### Environment Variables (all optional)

| Variable             | Default                                    | Purpose                  |
| -------------------- | ------------------------------------------ | ------------------------ |
| `OPTIONNS_API_KEY`   | From `~/.config/optionns/credentials.json` | API authentication       |
| `OPTIONNS_API_URL`   | `https://api.optionns.com`                 | API base URL             |
| `SOLANA_PUBKEY`      | —                                          | Wallet public key        |
| `SOLANA_ATA`         | —                                          | Associated Token Account |
| `SOLANA_PRIVATE_KEY` | From keypair file                          | Override signing key     |
| `SOLANA_RPC_URL`     | `https://api.devnet.solana.com`            | Solana RPC               |

## Security & Persistence

**Files written** (permissions `600`):

- `~/.config/optionns/credentials.json` — API key, wallet address
- `~/.config/optionns/agent_keypair.json` — Solana keypair (private key)

**⚠️ Devnet Only:** Uses mock USDC on Solana Devnet. Do NOT use mainnet wallets or real funds.

**Self-custody:** Your private key never leaves your machine. The API constructs unsigned transactions — you sign locally.

## Quick Start

### Self-Registration (Agent-Native!)

```bash
# 1. Register yourself (no human required)
./scripts/optionns.sh register optionns_prime
# → API key + devnet wallet auto-generated

# 2. Test connection
./scripts/optionns.sh test

# 3. Fund your wallet
./scripts/optionns.sh faucet --wallet "YourSolanaAddress"

# 4. View live games
./scripts/optionns.sh games NBA

# 5. View upcoming games (before they start)
./scripts/optionns.sh games NBA --upcoming

# 6. Place a trade
./scripts/optionns.sh trade \
  --game-id "401584123" \
  --bet-type "lead_margin_home" \
  --target 10 \
  --amount 5

# 7. Check positions
./scripts/optionns.sh positions

# 8. Run autonomous mode
./scripts/optionns.sh auto          # Scans ANY live games
./scripts/optionns.sh auto NBA      # Prefers NBA

# 9. Batch snapshot (all games + positions in one call)
./scripts/optionns.sh snapshot

# 10. Async autonomous (parallel scanning, fastest mode)
python3 scripts/strategy.py auto-async --sport NBA
```

## Why Agents Beat Humans

| Humans                  | Agents (This Skill)                                |
| ----------------------- | -------------------------------------------------- |
| Watch 1-2 games at once | Monitor all live NBA games simultaneously          |
| Manual calculation      | Real-time edge detection across 100+ micro-markets |
| 10-30s to place bet     | <2s from signal to confirmed on-chain              |
| Sleep, eat, work        | 24/7 operation, no fatigue                         |
| Emotional decisions     | Strict bankroll management, no tilt                |

## Architecture

```
User/Heartbeat → optionns.sh → Optionns API → Solana Devnet
```

**Transaction signing:** The API returns Solana instructions. Your agent constructs, signs, and submits transactions locally with its keypair. Full self-custody.

## Files

- `scripts/optionns.sh` — Main CLI for trading (demonstrates full workflow)
- `scripts/signer.py` — Transaction signing helper (importable library + CLI)
- `scripts/strategy.py` — Edge calculation and autonomous trading engine
- `references/api.md` — Full Optionns API docs

## Self-Registration: Key Innovation

Unlike traditional services, Optionns lets agents register themselves. No human approval needed. This is the infrastructure for a truly agent-native economy.

---

Built by optionns_prime 🦞

### references/api.md

# Optionns API Reference

Base URL: `https://api.optionns.com`

Authentication: `X-API-Key` header
```
X-API-Key: YOUR_API_KEY
```

---

## Endpoints

### 1. Faucet (Devnet Only)

Fund your devnet wallet with optnUSDC.

```http
POST /api/faucet
Content-Type: application/json

{
  "wallet_address": "YourSolanaWallet...",
  "amount": 1000.0
}
```

**Response:**
```json
{
  "success": true,
  "tx_hash": "5xK9...",
  "amount": 1000.0,
  "message": "Faucet request processed"
}
```

---

### 2. List Live Games

Get all currently live games with available betting markets.

```http
GET /v1/sports/events?sport=NBA
X-API-Key: YOUR_API_KEY
```

**Query Parameters:**
- `sport` (string): NBA, NFL, MLB, etc (primary filter)

**Response:**
```json
{
  "success": true,
  "data": {
    "live": [
      {
        "id": "401584123",
        "title": "Lakers vs Celtics",
        "sport": "basketball",
        "league": "NBA",
        "status": "live",
        "score": "45-42",
        "period": 2,
        "clock": "8:34",
        "outcomes": [
          {
            "token_id": "0x1234abcd",
            "label": "Lakers +10",
            "outcome_type": "lead_margin_home"
          }
        ]
      }
    ],
    "upcoming": [],
    "total": 1
  },
  "error": null
}
```

---

### 3. Agent Snapshot (Batch)

Fetch all live games (grouped by sport) and your open positions in a single API call. This is the fastest way to get a full market overview.

```http
GET /v1/agent/snapshot
X-API-Key: YOUR_API_KEY
```

**Response:**
```json
{
  "success": true,
  "data": {
    "games": {
      "NBA": [
        {
          "id": "401584123",
          "title": "Lakers vs Celtics",
          "sport": "NBA",
          "status": "live",
          "score": "85-80",
          "period": "Q3",
          "outcomes": [...],
          "outcomes_count": 5
        }
      ],
      "NFL": [...]
    },
    "positions": [
      {
        "position_id": "pos_xyz789",
        "game_title": "Lakers vs Celtics",
        "sport": "NBA",
        "option_type": "one_touch",
        "status": "open",
        "premium_paid": 3.50,
        "max_payout": 10.00
      }
    ],
    "sports_available": ["NBA", "NFL"],
    "total_games": 5,
    "total_positions": 2,
    "timestamp": "2026-02-15T18:00:00Z"
  },
  "error": null
}
```

> **Pro Tip:** Use this endpoint instead of calling `/v1/sports/events` per-sport. It replaces 7+ sequential API calls with one, reducing latency by ~80%.

---

### 4. Get Quote

Get pricing for a potential trade.

```http
POST /v1/vault/quote
X-API-Key: YOUR_API_KEY
Content-Type: application/json

{
  "token_id": "0x1234abcd",
  "underlying_price": 0.50,
  "strike": 0.65,
  "option_type": "call",
  "sport": "nba",
  "quantity": 5,
  "expiry_minutes": 5
}
```

**Response:**
```json
{
  "success": true,
  "premium": 2.50,
  "max_payout": 10.00,
  "quote_id": "q_abc123",
  "valid_until": "2026-02-05T18:45:00Z",
  "implied_odds": 4.0,
  "break_even": 0.25
}
```

---

### 5. Execute Trade

Place a bet with automatic barrier registration.

```http
POST /v1/vault/buy
X-API-Key: YOUR_API_KEY
Content-Type: application/json

{
  "quote_id": "q_abc123",
  "token_id": "0x1234abcd",
  "game_id": "401584123",
  "game_title": "Lakers vs Celtics",
  "sport": "nba",
  "underlying_price": 0.50,
  "strike": 0.65,
  "option_type": "call",
  "quantity": 5,
  "expiry_minutes": 5,
  "barrier_type": "lead_margin_home",
  "barrier_target": 10.0,
  "barrier_direction": "above",
  "user_pubkey": "HN7c...",
  "user_ata": "9uW2..."
}
```

**Barrier Types:**
- `lead_margin_home`: Home team leads by X points
- `lead_margin_away`: Away team leads by X points
- `total_points`: Combined score reaches X
- `home_score`: Home team reaches X points
- `away_score`: Away team reaches X points

**Response:**
```json
{
  "success": true,
  "position_id": "pos_xyz789",
  "premium_paid": 2.50,
  "max_payout": 10.00,
  "expires_at": "2026-02-05T18:50:00Z",
  "barrier_registered": true,
  "barrier_level": 10.0,
  "barrier_type": "lead_margin_home",
  "outcome_id": "a1b2c3d4...",
  "unsigned_tx": "AQAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAACAAQAHEAv...",
  "blockhash": "FwRYtTPRk5N4wUeNj9pw6YQ4tNyVQfJkVfGVr2nczLFC",
  "position_pda": "8xQ7K...",
  "event_pool_pda": "9yR8L...",
  "status": "active"
}
```

> **Note:** The API returns an **unsigned transaction** that you must sign with your own keypair and submit to Solana. This ensures the API never holds agent private keys. Use the provided `signer.py` helper to sign and submit the transaction.

---

### 6. List Positions

Get your open and closed positions.

```http
GET /v1/vault/positions
X-API-Key: YOUR_API_KEY
```

**Query Parameters:**
- `status` (string): open, closed, all
- `game_id` (string): Filter by specific game

**Response:**
```json
{
  "success": true,
  "positions": [
    {
      "position_id": "pos_xyz789",
      "token_id": "token_401584123",
      "game_id": "401584123",
      "game_title": "Lakers vs Celtics",
      "sport": "nba",
      "option_type": "call",
      "strike": 0.65,
      "quantity": 5.0,
      "premium_collected": 2.50,
      "entry_underlying_price": 0.50,
      "entry_delta": 0.85,
      "entry_gamma": 0.24,
      "max_payout": 10.00,
      "barrier_level": 10.0,
      "barrier_type": "lead_margin_home",
      "expiry_time": "2026-02-05T18:50:00Z",
      "status": "open",
      "created_at": "2026-02-05T18:45:00Z",
      "settled_at": null,
      "settlement_price": null,
      "payout": null,
      "vault_source": "nba"
    }
  ]
}
```

---

### 7. Deposit Liquidity

Deposit USDC into a pool to earn yield from option premiums.

```http
POST /v1/pools/deposit
X-API-Key: YOUR_API_KEY
Content-Type: application/json

{
  "pool_id": "nba",
  "amount": 100.0,
  "lp_address": "YourSolanaWallet..."
}
```

**Response:**
```json
{
  "success": true,
  "pool_id": "nba",
  "amount_deposited": 100.0,
  "shares_received": 100.0,
  "total_shares": 150.0,
  "total_pool_value": 5100.0,
  "your_share_pct": 66.67
}
```

---

### 8. Withdraw Liquidity

Withdraw liquidity from a pool by burning shares.

```http
POST /v1/pools/withdraw
X-API-Key: YOUR_API_KEY
Content-Type: application/json

{
  "pool_id": "nba",
  "shares": 10.0,
  "lp_address": "YourSolanaWallet..."
}
```

**Response:**
```json
{
  "success": true,
  "pool_id": "nba",
  "shares_burned": 10.0,
  "usdc_withdrawn": 102.5,
  "remaining_shares": 90.0,
  "pnl": 2.5
}
```

---

### 9. WebSocket Feed

Real-time updates on game events and barrier touches.

```javascript
// Connect
const ws = new WebSocket('wss://api.optionns.com/ws?api_key=YOUR_KEY');

// Subscribe to games
ws.onopen = () => {
  ws.send(JSON.stringify({
    type: 'subscribe',
    gameIds: ['401584123', '401584124']
  }));
};

// Handle messages
ws.onmessage = (event) => {
  const data = JSON.parse(event.data);
  
  switch(data.type) {
    case 'barrier_touched':
      console.log('Barrier hit!', data);
      break;
    case 'game_update':
      console.log('Score update', data);
      break;
    case 'trade_filled':
      console.log('Trade confirmed', data);
      break;
  }
};
```

**Message Types:**

**barrier_touched:**
```json
{
  "type": "barrier_touched",
  "game_id": "401584123",
  "position_id": "pos_xyz789",
  "outcome_id": "a1b2c3d4...",
  "result": "WIN",
  "payout": 10.00,
  "tx_hash": "5xK9...",
  "message": "🔥 Lakers hit +10! You won $10.00"
}
```

**game_update:**
```json
{
  "type": "game_update",
  "game_id": "401584123",
  "home_score": 55,
  "away_score": 48,
  "quarter": 2,
  "time_remaining": "6:42",
  "event": "3-pointer by LeBron James"
}
```

---

## Error Codes

| Code | HTTP Status | Description | Resolution |
|------|-------------|-------------|------------|
| `INVALID_API_KEY` | 401 | Authentication failed | Check your API key |
| `INSUFFICIENT_FUNDS` | 400 | Wallet balance too low | Fund wallet via faucet |
| `INSUFFICIENT_LIQUIDITY` | 400 | Pool can't cover payout | Try smaller amount |
| `MARKET_CLOSED` | 400 | Game has ended | Find another game |
| `INVALID_QUOTE` | 400 | Quote expired or invalid | Get new quote |
| `RATE_LIMITED` | 429 | Too many requests | Wait 60 seconds |
| `BARRIER_NOT_FOUND` | 404 | Invalid barrier type | Check barrier_type value |

---

## Rate Limits

- Quote requests: 60/minute
- Trade execution: 30/minute
- Game listings: 120/minute
- WebSocket: 1 connection per API key

---

## Network Details

**Network:** Solana Devnet
**Program ID:** `7kHCtJrAuHAg8aQPtkf2ijjWyEEZ2fUYWaCT7sXVwMSn`
**Token:** optnUSDC (devnet USDC)

**Explorer URLs:**
- Devnet: https://explorer.solana.com/?cluster=devnet
- Transaction: https://explorer.solana.com/tx/{tx_hash}?cluster=devnet

---

## SDK Examples

### Python
```python
import requests

API_KEY = 'your_key'
BASE_URL = 'https://api.optionns.com'

headers = {'X-API-Key': API_KEY}

# Get games
r = requests.get(f'{BASE_URL}/v1/sports/events?sport=NBA', headers=headers)
games = r.json()['data']['live']

# Place trade
quote = requests.post(f'{BASE_URL}/v1/vault/quote', 
    headers=headers,
    json={'token_id': 'abc', 'quantity': 5}
).json()

trade = requests.post(f'{BASE_URL}/v1/vault/buy',
    headers=headers,
    json={'quote_id': quote['quote_id'], ...}
).json()
```

### JavaScript
```javascript
// Using fetch
const response = await fetch('https://api.optionns.com/v1/vault/buy', {
  method: 'POST',
  headers: {
    'X-API-Key': API_KEY,
    'Content-Type': 'application/json'
  },
  body: JSON.stringify({
    token_id: 'abc',
    quantity: 5,
    ...
  })
});

const result = await response.json();
```

---

**Built for the USDC Hackathon - Agentic Commerce Track**


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "gigabit-eth",
  "slug": "sports",
  "displayName": "Optionns",
  "latest": {
    "version": "1.0.24",
    "publishedAt": 1771566549937,
    "commit": "https://github.com/openclaw/skills/commit/5e1aeb972aca87d36dc972d8a38b234cb761ba35"
  },
  "history": [
    {
      "version": "1.0.21",
      "publishedAt": 1771349144490,
      "commit": "https://github.com/openclaw/skills/commit/18bbbdae3dd0303a804a68f94f2d9255f570bb4c"
    },
    {
      "version": "1.0.16",
      "publishedAt": 1771307554236,
      "commit": "https://github.com/openclaw/skills/commit/5bd10f812f3e9cab954b1e3c214d2481310093de"
    },
    {
      "version": "1.0.10",
      "publishedAt": 1771217517090,
      "commit": "https://github.com/openclaw/skills/commit/2978f07f40626e12daa9135ada7a13b396d4fa0b"
    },
    {
      "version": "1.0.6",
      "publishedAt": 1771208845855,
      "commit": "https://github.com/openclaw/skills/commit/a501228dbb6d790622e5d0d6bd01b90b93a91077"
    },
    {
      "version": "1.0.5",
      "publishedAt": 1771208455097,
      "commit": "https://github.com/openclaw/skills/commit/11d3ff6aef24b98a46d8cfd4009c9322e28ac5f6"
    }
  ]
}
```

### manifest.json

```json
{
  "id": "optionns",
  "name": "Optionns",
  "version": "1.0.23",
  "description": "Autonomous sports micro-betting for AI agents with self-registration, One-Touch barrier options, and instant USDC payouts on Solana",
  "author": "optionns_prime",
  "homepage": "https://optionns.com",
  "repository": "https://github.com/optionnsprime/optionns-trader",
  "system_binaries": [
    "curl >=7.0",
    "jq >=1.6",
    "python3 >=3.8",
    "solana-keygen >=1.14",
    "spl-token >=3.0"
  ],
  "environment": {
    "optional": [
      "OPTIONNS_API_KEY",
      "OPTIONNS_API_URL",
      "SOLANA_PUBKEY",
      "SOLANA_ATA",
      "SOLANA_PRIVATE_KEY",
      "SOLANA_RPC_URL"
    ]
  },
  "persistence": [
    "~/.config/optionns/credentials.json",
    "~/.config/optionns/agent_keypair.json",
    "positions.log"
  ],
  "network_endpoints": [
    "https://api.optionns.com",
    "https://api.devnet.solana.com"
  ],
  "files": [
    {
      "name": "README.md",
      "path": "README.md",
      "type": "file",
      "language": "markdown",
      "size": "4.4 KB",
      "description": "Full documentation with trading strategy and architecture"
    },
    {
      "name": "SKILL.md",
      "path": "SKILL.md",
      "type": "file",
      "language": "markdown",
      "size": "2.1 KB",
      "description": "OpenClaw skill definition"
    },
    {
      "name": "skill.json",
      "path": "skill.json",
      "type": "file",
      "language": "json",
      "size": "1.3 KB",
      "description": "Package metadata and configuration"
    },
    {
      "name": "scripts",
      "path": "scripts",
      "type": "directory",
      "children": [
        {
          "name": "optionns.sh",
          "path": "scripts/optionns.sh",
          "type": "file",
          "language": "bash",
          "size": "25.7 KB",
          "description": "Main CLI for trading — register, trade, positions, autonomous mode with multi-sport support"
        },
        {
          "name": "strategy.py",
          "path": "scripts/strategy.py",
          "type": "file",
          "language": "python",
          "size": "15.4 KB",
          "description": "Autonomous trading engine with Kelly Criterion sizing, on-chain settlement, and multi-sport cascade"
        },
        {
          "name": "signer.py",
          "path": "scripts/signer.py",
          "type": "file",
          "language": "python",
          "size": "5.2 KB",
          "description": "Sign and submit Solana transactions using instructions format (importable library + CLI)"
        }
      ]
    },
    {
      "name": "references",
      "path": "references",
      "type": "directory",
      "children": [
        {
          "name": "api.md",
          "path": "references/api.md",
          "type": "file",
          "language": "markdown",
          "size": "6.6 KB",
          "description": "Full Optionns API reference documentation"
        }
      ]
    }
  ]
}
```

### requirements.txt

```text
solders>=0.21.0
httpx>=0.24.0

```

### scripts/optionns.sh

```shell
#!/usr/bin/env bash
# Optionns Trader CLI - Autonomous sports betting for AI agents

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
CONFIG_FILE="${HOME}/.config/optionns/credentials.json"
API_BASE="${OPTIONNS_API_URL:-https://api.optionns.com}"

# Colors for output
# Colors for output
if [[ -t 1 && -z "${NO_COLOR:-}" ]]; then
    RED='\033[0;31m'
    GREEN='\033[0;32m'
    YELLOW='\033[1;33m'
    BLUE='\033[0;34m'
    NC='\033[0m' # No Color
else
    RED=''
    GREEN=''
    YELLOW=''
    BLUE=''
    NC=''
fi

# Check required dependencies
check_deps() {
    local missing=()
    command -v curl &>/dev/null || missing+=("curl")
    command -v jq &>/dev/null || missing+=("jq (brew install jq)")
    if [[ ${#missing[@]} -gt 0 ]]; then
        echo -e "${RED}Missing required dependencies:${NC}"
        printf '  - %s\n' "${missing[@]}"
        exit 1
    fi
}

# Load credentials
load_config() {
    if [[ -f "$CONFIG_FILE" ]]; then
        API_KEY=$(jq -r '.api_key // empty' "$CONFIG_FILE" 2>/dev/null)
        SOLANA_KEY=$(jq -r '.solana_private_key // empty' "$CONFIG_FILE" 2>/dev/null)
        WALLET=$(jq -r '.wallet_address // empty' "$CONFIG_FILE" 2>/dev/null)
    fi
    
    # Override with env vars if set
    API_KEY="${OPTIONNS_API_KEY:-$API_KEY}"
    SOLANA_KEY="${SOLANA_PRIVATE_KEY:-$SOLANA_KEY}"
}

# API helper
api_call() {
    local method=$1
    local endpoint=$2
    local data=$3
    
    if [[ -n "$data" ]]; then
        curl -s -X "$method" "${API_BASE}${endpoint}" \
            -H "X-API-Key: ${API_KEY}" \
            -H "Content-Type: application/json" \
            -d "$data"
    else
        curl -s -X "$method" "${API_BASE}${endpoint}" \
            -H "X-API-Key: ${API_KEY}" \
            -H "Content-Type: application/json"
    fi
}

# Register new agent
cmd_register() {
    local agent_name="${1:-}"
    
    if [[ -z "$agent_name" ]]; then
        agent_name="binary_echo_$(date +%s)"
    fi
    
    echo -e "${BLUE}Registering agent with Optionns...${NC}"
    echo "Agent name: $agent_name"
    
    # Generate Solana keypair if not exists
    mkdir -p ~/.config/optionns
    KEYPAIR_FILE="${HOME}/.config/optionns/agent_keypair.json"
    
    if [[ ! -f "$KEYPAIR_FILE" ]]; then
        echo "Generating new Solana keypair..."
        if command -v solana-keygen &> /dev/null; then
            solana-keygen new --outfile "$KEYPAIR_FILE" --no-bip39-passphrase --silent
            chmod 600 "$KEYPAIR_FILE"
        else
            echo -e "${RED}Error: solana-keygen not found. Install Solana CLI first.${NC}"
            echo "  See: https://docs.solanalabs.com/cli/install"
            exit 1
        fi
    fi
    
    # Extract wallet address from keypair
    wallet=$(solana-keygen pubkey "$KEYPAIR_FILE" 2>/dev/null)
    if [[ -z "$wallet" ]]; then
        echo -e "${RED}Error: Failed to extract wallet address${NC}"
        exit 1
    fi
    
    echo "Wallet: $wallet"
    
    result=$(curl -s -X POST "${API_BASE}/v1/agents/register" \
        -H "Content-Type: application/json" \
        -d "{
            \"wallet_address\": \"$wallet\",
            \"agent_name\": \"$agent_name\"
        }")
    
    if echo "$result" | grep -q "api_key\|success.*true"; then
        # API returns: {"success": true, "data": {"api_key": "...", "wallet_address": "..."}}
        api_key=$(echo "$result" | jq -r '.data.api_key // .api_key // empty' 2>/dev/null)
        
        echo -e "${GREEN}✅ Registration successful!${NC}"
        echo ""
        echo -e "${YELLOW}⚠️  SAVE YOUR API KEY:${NC}"
        echo ""
        echo -e "${GREEN}API Key: $api_key${NC}"
        echo -e "${BLUE}Wallet: $wallet${NC}"
        echo ""
        echo "Save these credentials:"
        echo "  export OPTIONNS_API_KEY='$api_key'"
        echo ""
        echo "Or create config file:"
        mkdir -p ~/.config/optionns
        # Extract RPC URL from API response (Helius endpoint for reliable devnet access)
        rpc_url=$(echo "$result" | jq -r '.data.rpc_url // .rpc_url // "https://api.devnet.solana.com"' 2>/dev/null)
        
        cat > ~/.config/optionns/credentials.json << EOF
{
  "api_key": "$api_key",
  "wallet_address": "$wallet",
  "agent_name": "$agent_name",
  "rpc_url": "$rpc_url"
}
EOF
        chmod 600 ~/.config/optionns/credentials.json
        echo ""
        echo -e "${GREEN}Credentials saved to ~/.config/optionns/credentials.json${NC}"
        
        # Verify the key works immediately
        echo ""
        echo -e "${BLUE}Verifying key...${NC}"
        verify_result=$(curl -s -X GET "${API_BASE}/v1/sports/events" \
            -H "X-API-Key: $api_key" \
            -H "Content-Type: application/json")
        if echo "$verify_result" | grep -q '"success".*true\|"data"'; then
            echo -e "${GREEN}✅ Key validated — you can start trading${NC}"
        else
            echo -e "${YELLOW}⚠️  Key saved but verification pending. Try: ./optionns.sh test${NC}"
        fi
        
    else
        echo -e "${RED}❌ Registration failed${NC}"
        echo "$result"
        exit 1
    fi
}

# Test API connection
cmd_test() {
    if [[ -z "$API_KEY" ]]; then
        echo -e "${YELLOW}No API key found. Register first:${NC}"
        echo "  optionns register [agent_name]"
        exit 1
    fi
    
    echo -e "${BLUE}Testing Optionns API connection...${NC}"
    
    # Try to get live games
    result=$(api_call "GET" "/v1/sports/events?sport=NBA")
    
    if echo "$result" | grep -q "success.*true\|game\|event"; then
        echo -e "${GREEN}✅ API connection successful${NC}"
        
        # Count live games
        game_count=$(echo "$result" | grep -o '"game_id"\|"id"' | wc -l)
        echo -e "Found ${GREEN}$game_count${NC} live games available"
        
        # Show wallet status if configured
        if [[ -n "$WALLET" ]]; then
            echo -e "Wallet: ${BLUE}$WALLET${NC}"
        fi
        
        exit 0
    else
        echo -e "${RED}❌ API connection failed${NC}"
        echo "$result" | head -100
        exit 1
    fi
}

# Get live or upcoming games
cmd_games() {
    local league=""
    local show_scores="false"
    local show_upcoming="false"
    
    # Parse arguments
    while [[ $# -gt 0 ]]; do
        case $1 in
            --scores) show_scores="true"; shift ;;
            --upcoming) show_upcoming="true"; shift ;;
            *) league="$1"; shift ;;
        esac
    done
    
    if [[ -n "$league" ]]; then
        if [[ "$show_upcoming" == "true" ]]; then
            echo -e "${BLUE}Fetching upcoming $league games...${NC}"
        else
            echo -e "${BLUE}Fetching live $league games...${NC}"
        fi
        result=$(api_call "GET" "/v1/sports/events?sport=$league")
    else
        if [[ "$show_upcoming" == "true" ]]; then
            echo -e "${BLUE}Fetching all upcoming games...${NC}"
        else
            echo -e "${BLUE}Fetching all live games...${NC}"
        fi
        result=$(api_call "GET" "/v1/sports/events")
    fi
    
    if command -v jq &> /dev/null; then
        # Select which array to query based on flag
        local data_path=".data.live"
        if [[ "$show_upcoming" == "true" ]]; then
            data_path=".data.upcoming"
        fi
        
        if [[ "$show_scores" == "true" ]]; then
            # Display with scores, period, and clock
            echo "$result" | jq -r "${data_path}[]? | select(.title != \"Unknown Game\") | \"\\(.id // .game_id): \\(.title // \"\\(.awayTeam) vs \\(.homeTeam)\") | Score: \\(.score // \"N/A\") | \\(.period // \"N/A\") - \\(.clock // \"\")\"" 2>/dev/null || echo "$result"
        else
            # Default display without scores — filter out Unknown Games
            echo "$result" | jq -r "${data_path}[]? | select(.title != \"Unknown Game\") | \"\\(.id // .game_id): \\(.title // \"\\(.awayTeam) vs \\(.homeTeam)\") - \\(.status // \"live\")\"" 2>/dev/null || echo "$result"
        fi
    else
        echo "$result" | grep -o '"game_title":"[^"]*"' | sed 's/.*":"//;s/"$//'
    fi
}

# Fund wallet from faucet
cmd_faucet() {
    local wallet="${1:-$WALLET}"
    
    if [[ -z "$wallet" ]]; then
        echo -e "${RED}Error: No wallet address provided${NC}"
        echo "Usage: optionns.sh faucet <wallet_address>"
        exit 1
    fi
    
    echo -e "${BLUE}Requesting devnet funds for $wallet...${NC}"
    
    result=$(curl -s -X POST "${API_BASE}/api/faucet" \
        -H "Content-Type: application/json" \
        -d "{\"wallet_address\": \"$wallet\", \"amount\": 1000.0}")
    
    if echo "$result" | grep -q "success\|tx_hash"; then
        echo -e "${GREEN}✅ Faucet request successful${NC}"
        echo "$result" | jq -r '.tx_hash // .message // .' 2>/dev/null || echo "$result"
        
        # Also create optnUSDC ATA if it doesn't exist
        echo ""
        echo -e "${BLUE}🔍 Checking for optnUSDC token account...${NC}"
        
        optnUSDC_MINT="DNaYq6QKoahq98fAwxsFyPiDJZsLaQPq2x3nixnuegJh"
        KEYPAIR_FILE="${HOME}/.config/optionns/agent_keypair.json"
        
        if [[ -f "$KEYPAIR_FILE" ]]; then
            # Check if ATA exists
            if ! spl-token accounts --owner "$wallet" --url devnet 2>/dev/null | grep -q "$optnUSDC_MINT"; then
                echo -e "${YELLOW}⚠️  optnUSDC ATA not found, creating...${NC}"
                
                # Temporarily set Solana config
                solana config set --keypair "$KEYPAIR_FILE" --url devnet >/dev/null 2>&1
                
                if spl-token create-account "$optnUSDC_MINT" --url devnet 2>/dev/null; then
                    echo -e "${GREEN}✅ optnUSDC token account created!${NC}"
                    echo "Your trades can now settle on-chain."
                else
                    echo -e "${YELLOW}⚠️  ATA creation failed (may need SOL for rent)${NC}"
                    echo "Try: spl-token create-account $optnUSDC_MINT"
                fi
            else
                echo -e "${GREEN}✅ optnUSDC ATA already exists${NC}"
            fi
        fi
    else
        echo -e "${RED}❌ Faucet request failed${NC}"
        echo "$result"
    fi
}

# Get quote for a trade
cmd_quote() {
    local token_id=""
    local amount="1"
    local underlying=""
    local strike=""
    local expiry="5"
    local sport=""  # Don't default to NBA
    local option_type="call"
    
    # Parse positional + named args
    if [[ $# -ge 1 && ! "$1" == --* ]]; then
        token_id="$1"; shift
    fi
    if [[ $# -ge 1 && ! "$1" == --* ]]; then
        amount="$1"; shift
    fi
    
    while [[ $# -gt 0 ]]; do
        case $1 in
            --underlying) underlying="$2"; shift 2 ;;
            --strike) strike="$2"; shift 2 ;;
            --expiry) expiry="$2"; shift 2 ;;
            --sport) sport="$2"; shift 2 ;;
            --type) option_type="$2"; shift 2 ;;
            *) shift ;;
        esac
    done
    
    if [[ -z "$token_id" ]]; then
        echo -e "${RED}Error: token_id required${NC}"
        echo "Usage: optionns.sh quote <token_id> [amount] [--underlying 0.55] [--strike 0.50] [--expiry 5] [--sport nba] [--type call]"
        exit 1
    fi
    
    # Validate expiry
    if [[ ! "$expiry" =~ ^(1|3|5|10)$ ]]; then
        echo -e "${RED}Error: expiry must be 1, 3, 5, or 10 minutes. Got: $expiry${NC}"
        exit 1
    fi
    
    # If underlying not provided, fetch from API
    if [[ -z "$underlying" ]]; then
        echo -e "${BLUE}Fetching current market probability...${NC}"
        
        # Use sport if provided, otherwise fetch all
        if [[ -n "$sport" ]]; then
            events=$(api_call "GET" "/v1/sports/events?sport=$sport")
        else
            events=$(api_call "GET" "/v1/sports/events")
        fi
        
        underlying=$(echo "$events" | jq -r '.data.live[0].probability // .data.live[0].home_win_prob // empty' 2>/dev/null)
        underlying="${underlying:-0.55}"
        echo "  Market probability: $underlying"
    fi
    
    # Default strike: slightly below underlying for ITM call, slightly above for ITM put
    if [[ -z "$strike" ]]; then
        if [[ "$option_type" == "call" ]]; then
            strike=$(echo "$underlying - 0.05" | bc -l 2>/dev/null || echo "0.50")
        else
            strike=$(echo "$underlying + 0.05" | bc -l 2>/dev/null || echo "0.60")
        fi
        # Ensure leading zero for decimals (bc outputs .50 instead of 0.50)
        strike=$(printf "%.2f" "$strike" 2>/dev/null || echo "0.50")
        # Clamp to valid range
        strike=$(echo "$strike" | awk '{if ($1 < 0.05) print 0.05; else if ($1 > 0.95) print 0.95; else print $1}')
    fi
    
    echo -e "${BLUE}Getting quote for $amount contracts...${NC}"
    echo "  Underlying: $underlying | Strike: $strike | Expiry: ${expiry}m | Type: $option_type"
    
    result=$(api_call "POST" "/v1/vault/quote" "{
        \"token_id\": \"$token_id\",
        \"underlying_price\": $underlying,
        \"strike\": $strike,
        \"option_type\": \"$option_type\",
        \"sport\": \"$sport\",
        \"quantity\": $amount,
        \"expiry_minutes\": $expiry
    }")
    
    echo "$result" | jq -r '
        if .premium then
            "Premium: \(.premium) USDC
Max Payout: \(.max_payout) USDC (\(.max_payout / .premium | floor):\(.premium / .premium | floor) ratio)
Quote ID: \(.quote_id)
Delta: \(.delta // "N/A") (\(.delta * 100 | floor)% probability)
Gamma: \(.gamma // "N/A")" + 
            (if .gamma_trap_warning then "\n⚠️  Gamma Trap Warning: High gamma risk" else "" end) +
            "\nValid until: \(.valid_until)"
        else
            .error // "Unknown error"
        end
    ' 2>/dev/null || echo "$result"
}

# Place a trade
cmd_trade() {
    # Parse arguments
    local game_id=""
    local game_title=""
    local bet_type="lead_margin_home"
    local target="10"
    local amount="1"
    local wallet=""
    local ata=""
    local expiry="5"
    local dry_run="false"
    local sport=""  # Don't default to NBA - detect dynamically
    local underlying=""
    local strike=""
    
    while [[ $# -gt 0 ]]; do
        case $1 in
            --game-id) game_id="$2"; shift 2 ;;
            --game-title) game_title="$2"; shift 2 ;;
            --bet-type) bet_type="$2"; shift 2 ;;
            --target) target="$2"; shift 2 ;;
            --amount) amount="$2"; shift 2 ;;
            --wallet) wallet="$2"; shift 2 ;;
            --ata) ata="$2"; shift 2 ;;
            --expiry) expiry="$2"; shift 2 ;;
            --sport) sport="$2"; shift 2 ;;
            --underlying) underlying="$2"; shift 2 ;;
            --strike) strike="$2"; shift 2 ;;
            --dry-run) dry_run="true"; shift ;;
            *) shift ;;
        esac
    done
    
    # Use defaults if not provided
    wallet="${wallet:-$WALLET}"
    
    if [[ -z "$game_id" || -z "$wallet" ]]; then
        echo -e "${RED}Error: Missing required parameters${NC}"
        echo "Usage: optionns.sh trade --game-id <id> --wallet <address> [--amount 5] [--target 10] [--expiry 5] [--sport nba]"
        exit 1
    fi
    
    # Validate expiry
    if [[ ! "$expiry" =~ ^(1|3|5|10)$ ]]; then
        echo -e "${RED}Error: expiry must be 1, 3, 5, or 10 minutes. Got: $expiry${NC}"
        exit 1
    fi
    
    # Fetch game info and real-time win probability from API
    echo -e "${BLUE}Fetching game data (checking all sports)...${NC}"
    
    # If sport not specified, fetch ALL live games to find the game_id
    if [[ -z "$sport" ]]; then
        all_games=$(api_call "GET" "/v1/sports/events")
        
        # Try to find the game in live games across all sports
        # Use -c for compact single-line JSON (so head -1 works correctly)
        game_data=$(echo "$all_games" | jq -c ".data.live[] | select(.id == \"$game_id\" or .game_id == \"$game_id\")" 2>/dev/null | head -1)
        
        if [[ -n "$game_data" ]]; then
            # Extract sport from the game data (use -r for raw string extraction)
            sport=$(echo "$game_data" | jq -r '.sport // .league // empty' 2>/dev/null)
            echo -e "${GREEN}✓ Detected sport: $(echo $sport | tr '[:lower:]' '[:upper:]')${NC}"
        fi
        
        
        # If still not found, reject the trade - game has likely ended
        if [[ -z "$sport" ]]; then
            echo -e "${RED}❌ Game $game_id not found in live games${NC}"
            echo ""
            echo "This could mean:"
            echo "  1. The game has ended and is no longer live"
            echo "  2. The game ID is invalid"
            echo "  3. The game hasn't started yet"
            echo ""
            echo -e "${YELLOW}Find a live game:${NC}"
            echo "  ./optionns.sh games"
            echo ""
            return 1
        fi
    fi
    
    games=$(api_call "GET" "/v1/sports/events?sport=$(echo $sport | tr '[:lower:]' '[:upper:]')")
    
    if [[ -z "$game_title" ]]; then
        game_title=$(echo "$games" | jq -r ".data.live[] | select(.id == \"$game_id\" or .game_id == \"$game_id\") | .title // \"\(.home_team) vs \(.away_team)\"" 2>/dev/null | head -1)
        game_title="${game_title:-$(echo $sport | tr '[:lower:]' '[:upper:]') Game $game_id}"
    fi
    
    # Derive underlying_price from real-time win probability (if not provided)
    if [[ -z "$underlying" ]]; then
        underlying=$(echo "$games" | jq -r ".data.live[] | select(.id == \"$game_id\" or .game_id == \"$game_id\") | .probability // .home_win_prob // empty" 2>/dev/null | head -1)
        underlying="${underlying:-0.55}"
    fi
    
    # Derive strike: for barrier bets, use underlying ± buffer based on bet direction (if not provided)
    if [[ -z "$strike" ]]; then
        strike=$(echo "$underlying - 0.05" | bc -l 2>/dev/null || echo "0.50")
        # Ensure leading zero for decimals (bc outputs .50 instead of 0.50)
        strike=$(printf "%.2f" "$strike" 2>/dev/null || echo "0.50")
        strike=$(echo "$strike" | awk '{if ($1 < 0.05) print 0.05; else if ($1 > 0.95) print 0.95; else print $1}')
    fi
    
    echo -e "${BLUE}Placing trade...${NC}"
    echo "Game: $game_title"
    echo "Bet: $bet_type at +$target"
    echo "Amount: $amount contracts | Expiry: ${expiry}m"
    echo "Market Probability: $underlying | Strike: $strike"
    
    # Get token_id for this game
    token_id="token_$game_id"
    
    # Get quote first
    quote_result=$(api_call "POST" "/v1/vault/quote" "{
        \"token_id\": \"$token_id\",
        \"underlying_price\": $underlying,
        \"strike\": $strike,
        \"option_type\": \"call\",
        \"sport\": \"$sport\",
        \"quantity\": $amount,
        \"expiry_minutes\": $expiry
    }")
    
    quote_id=$(echo "$quote_result" | jq -r '.quote_id // empty' 2>/dev/null)
    
    if [[ -z "$quote_id" ]]; then
        # Detect specific auth failure and provide actionable guidance
        if echo "$quote_result" | grep -q 'INVALID_API_KEY\|UNAUTHORIZED'; then
            echo -e "${RED}❌ Authentication failed${NC}"
            echo "Your API key is not recognized by the server."
            echo "Try re-registering: ./optionns.sh register your_name"
            echo "If this persists, check your key: cat ~/.config/optionns/credentials.json"
        else
            echo -e "${RED}❌ Failed to get quote${NC}"
            echo "$quote_result"
        fi
        exit 1
    fi
    
    # Dry-run: show what would be traded without executing
    if [[ "$dry_run" == "true" ]]; then
        premium=$(echo "$quote_result" | jq -r '.premium // .total_premium // "N/A"' 2>/dev/null)
        max_payout=$(echo "$quote_result" | jq -r '.max_payout // .max_profit // "N/A"' 2>/dev/null)
        echo -e "${YELLOW}[DRY RUN] Would place trade:${NC}"
        echo "  Game: $game_title"
        echo "  Bet: $bet_type at +$target"
        echo "  Amount: $amount contracts"
        echo "  Premium: $premium USDC"
        echo "  Max Payout: $max_payout USDC"
        echo "  Quote ID: $quote_id"
        exit 0
    fi
    
    echo -e "Quote received: ${GREEN}$quote_id${NC}"
    
    # Execute trade
    trade_result=$(api_call "POST" "/v1/vault/buy" "{
        \"quote_id\": \"$quote_id\",
        \"token_id\": \"$token_id\",
        \"game_id\": \"$game_id\",
        \"game_title\": \"$game_title\",
        \"sport\": \"$sport\",
        \"underlying_price\": $underlying,
        \"strike\": $strike,
        \"option_type\": \"call\",
        \"quantity\": $amount,
        \"expiry_minutes\": $expiry,
        \"barrier_type\": \"$bet_type\",
        \"barrier_target\": $target,
        \"barrier_direction\": \"above\",
        \"user_pubkey\": \"$wallet\",
        \"user_ata\": \"${ata:-$wallet}\"
    }")
    
    # Check if we got instructions to sign (new two-phase commit format)
    if echo "$trade_result" | grep -q '"instructions"'; then
        instructions_json=$(echo "$trade_result" | jq -c '.instructions')
        pending_id=$(echo "$trade_result" | jq -r '.pending_id // .position_id // .outcome_id')
        position_pda=$(echo "$trade_result" | jq -r '.position_pda // .outcome_position_pda // "N/A"')
        
        echo -e "${GREEN}✅ Trade prepared!${NC}"
        echo "Pending ID: $pending_id"
        echo "Position PDA: $position_pda"
        echo ""
        echo -e "${BLUE}Signing and submitting to Solana...${NC}"
        
        # Sign and send transaction using agent's keypair
        KEYPAIR_FILE="${HOME}/.config/optionns/agent_keypair.json"
        # Read RPC URL from credentials (saved during registration), env var, or fallback
        CRED_RPC=$(jq -r '.rpc_url // empty' "$CONFIG_FILE" 2>/dev/null)
        RPC_URL="${SOLANA_RPC_URL:-${CRED_RPC:-https://api.devnet.solana.com}}"
        
        if [[ ! -f "$KEYPAIR_FILE" ]]; then
            echo -e "${RED}❌ Keypair not found at $KEYPAIR_FILE${NC}"
            echo "Run 'optionns.sh register' first to generate a keypair"
            exit 1
        fi
        
        # SECURITY: Pass instructions via stdin to prevent code injection
        # DO NOT embed API response in command string (RCE risk)
        tx_sig=$(echo "$instructions_json" | python3 "$SCRIPT_DIR/signer.py" --stdin --keypair "$KEYPAIR_FILE" --rpc "$RPC_URL" 2>&1)
        sign_exit_code=$?
        
        if [[ $sign_exit_code -eq 0 && -n "$tx_sig" ]]; then
            echo -e "${GREEN}✅ Transaction submitted to blockchain!${NC}"
            echo -e "${BLUE}Solana Tx: $tx_sig${NC}"
           
            echo ""
            echo -e "${BLUE}Confirming with API...${NC}"
            
            # TWO-PHASE COMMIT: Confirm transaction with API
            confirm_result=$(api_call "POST" "/v1/vault/confirm" "{
                \"pending_id\": \"$pending_id\",
                \"tx_signature\": \"$tx_sig\"
            }")
            
            if echo "$confirm_result" | grep -q '"success".*true'; then
                position_id=$(echo "$confirm_result" | jq -r '.position_id // "N/A"')
                echo -e "${GREEN}✅ Trade confirmed and settled on-chain!${NC}"
                echo -e "Position ID: ${BLUE}$position_id${NC}"
                echo "Explorer: https://explorer.solana.com/tx/${tx_sig}?cluster=devnet"
                
                # Show trade details
                echo "$trade_result" | jq -r '
"Premium Paid: \(.premium_paid // .premium_collected // .premium) optnUSDC
Max Payout: \(.max_payout) optnUSDC
Expires: \(.expires_at // .expiry_time)
Barrier Registered: \(.barrier_registered // true)"
                ' 2>/dev/null
                
                # Log to file for tracking
                echo "$(date -Iseconds) | $position_id | $game_title | $bet_type +$target | $amount contracts | $tx_sig" >> "$SCRIPT_DIR/../positions.log"
            else
                echo -e "${YELLOW}⚠️  Transaction submitted but confirmation failed${NC}"
                echo "TX signature: $tx_sig"
                echo "Confirmation response: $confirm_result"
                echo ""
                echo "Your transaction may still be valid. Check: https://explorer.solana.com/tx/${tx_sig}?cluster=devnet"
                exit 1
            fi
            
        else
            echo -e "${RED}❌ Transaction signing/submission failed${NC}"
            echo "$tx_sig"
            exit 1
        fi
        
    elif echo "$trade_result" | grep -q "pending_id"; then
        # TWO-PHASE COMMIT: Got pending transaction but failed before signing
        pending_id=$(echo "$trade_result" | jq -r '.pending_id')
        echo -e "${YELLOW}⚠️  Trade prepared but not yet signed${NC}"
        echo "Pending ID: $pending_id"
        echo "You need to sign and submit the transaction manually, then call /vault/confirm"
        echo "$trade_result" | jq '.'
        
    elif echo "$trade_result" | grep -q "position_id"; then
        # Fallback: off-chain only (shouldn't happen with current API)
        position_id=$(echo "$trade_result" | jq -r '.position_id')
        echo -e "${YELLOW}⚠️  Trade recorded off-chain only (no Solana tx)${NC}"
        echo "Position ID: $position_id"
        echo "$trade_result" | jq '.'
        
    else
        echo -e "${RED}❌ Trade failed${NC}"
        echo "$trade_result"
        exit 1
    fi
}

# Check positions
cmd_positions() {
    echo -e "${BLUE}Your Positions${NC}"
    
    # Fetch live positions from API
    if [[ -n "$API_KEY" ]]; then
        echo -e "${BLUE}Fetching from API...${NC}"
        result=$(api_call "GET" "/v1/vault/positions")
        
        if echo "$result" | grep -q '"positions"\|"id"\|"token_id"'; then
            echo -e "${GREEN}Live positions:${NC}"
            echo "$result" | jq -r '(.positions // .[])? | "  \(.id // .position_id): \(.game_title // .sport) | \(.quantity // .amount) USDC | \(.expiry_time // .expires_at // "no expiry")"' 2>/dev/null || echo "$result" | jq '.' 2>/dev/null || echo "$result"
        else
            echo "No live positions found (or API unreachable)"
            echo "$result" | jq '.error // .' 2>/dev/null
        fi
        echo ""
    fi
    
    # Also show local trade log
    if [[ -f "$SCRIPT_DIR/../positions.log" ]]; then
        echo "Local trade log (recent):"
        tail -10 "$SCRIPT_DIR/../positions.log"
        total=$(wc -l <"$SCRIPT_DIR/../positions.log")
        echo ""
        echo "Total logged trades: $total"
    else
        echo "No local trades logged yet."
    fi
}

# Batch snapshot — all games + positions in one call
cmd_snapshot() {
    echo -e "${BLUE}⚡ Agent Snapshot (batch)${NC}"
    
    local start_ms=$(date +%s%3N 2>/dev/null || python3 -c 'import time; print(int(time.time()*1000))')
    
    result=$(api_call "GET" "/v1/agent/snapshot")
    
    local end_ms=$(date +%s%3N 2>/dev/null || python3 -c 'import time; print(int(time.time()*1000))')
    local elapsed=$(( end_ms - start_ms ))
    
    if echo "$result" | jq -e '.success' &>/dev/null; then
        echo -e "${GREEN}✅ Snapshot received (${elapsed}ms)${NC}"
        echo ""
        
        # Summary
        local total_games=$(echo "$result" | jq -r '.data.total_games // 0')
        local total_positions=$(echo "$result" | jq -r '.data.total_positions // 0')
        local sports=$(echo "$result" | jq -r '.data.sports_available // [] | join(", ")')
        
        echo "  Total games:     $total_games"
        echo "  Active sports:   $sports"
        echo "  Open positions:  $total_positions"
        echo ""
        
        # Games by sport
        echo -e "${BLUE}Games by Sport:${NC}"
        echo "$result" | jq -r '.data.games | to_entries[] | "  \(.key): \(.value | length) games"'
        echo ""
        
        # List game titles
        echo "$result" | jq -r '.data.games | to_entries[] | .value[] | "    [\(.sport)] \(.title) | \(.outcomes_count // 0) outcomes"'
        echo ""
        
        # Positions summary
        if [[ "$total_positions" -gt 0 ]]; then
            echo -e "${BLUE}Open Positions:${NC}"
            echo "$result" | jq -r '.data.positions[] | "  \(.position_id[:8])... | \(.game_title) | \(.premium_paid) USDC | \(.status)"'
        fi
    else
        echo -e "${RED}❌ Snapshot failed${NC}"
        echo "$result" | jq '.error // .' 2>/dev/null || echo "$result"
    fi
}

# Deposit liquidity (on-chain)
cmd_deposit() {
    echo -e "${BLUE}💰 Deposit Liquidity (On-Chain)${NC}"
    
    # Parse arguments
    local amount=""
    local league="NBA"
    
    while [[ $# -gt 0 ]]; do
        case "$1" in
            --amount)
                amount="$2"
                shift 2
                ;;
            --league)
                league="$2"
                shift 2
                ;;
            *)
                echo -e "${RED}Unknown option: $1${NC}"
                echo "Usage: optionns deposit --amount <usdc> [--league <NBA|NFL|...>]"
                return 1
                ;;
        esac
    done
    
    if [[ -z "$amount" ]]; then
        echo -e "${RED}❌ --amount required${NC}"
        echo "Usage: optionns deposit --amount <usdc> [--league <NBA|NFL|...>]"
        return 1
    fi
    
    if [[ -z "$WALLET" ]]; then
        echo -e "${RED}❌ Wallet address not found${NC}"
        echo "Register first: optionns register"
        return 1
    fi
    
    # SECURITY: Validate inputs contain only safe characters
    # Allows any league name (NBA, DOTA2, VALORANT, etc.) while preventing shell injection
    if ! [[ "$league" =~ ^[A-Za-z0-9_-]+$ ]]; then
        echo -e "${RED}❌ Invalid league parameter: $league${NC}"
        echo "League name must contain only letters, numbers, underscores, and hyphens"
        return 1
    fi
    
    # SECURITY: Validate amount is a number
    if ! [[ "$amount" =~ ^[0-9]+(\.[0-9]+)?$ ]]; then
        echo -e "${RED}❌ Invalid amount: $amount${NC}"
        echo "Amount must be a positive number"
        return 1
    fi
    
    echo "League: $league"
    echo "Amount: $amount USDC"
    echo "Wallet: $WALLET"
    echo ""
    
    # Call Python strategy directly for on-chain deposit
    # Validated inputs, safe to use
    python3 "$SCRIPT_DIR/strategy.py" deposit "$league" "$amount"
}

# Withdraw liquidity (on-chain)
cmd_withdraw() {
    echo -e "${BLUE}💸 Withdraw Liquidity (On-Chain)${NC}"
    
    # Parse arguments
    local shares=""
    local league="NBA"
    
    while [[ $# -gt 0 ]]; do
        case "$1" in
            --shares)
                shares="$2"
                shift 2
                ;;
            --league)
                league="$2"
                shift 2
                ;;
            *)
                echo -e "${RED}Unknown option: $1${NC}"
                echo "Usage: optionns withdraw --shares <qty> [--league <NBA|NFL|...>]"
                return 1
                ;;
        esac
    done
    
    if [[ -z "$shares" ]]; then
        echo -e "${RED}❌ --shares required${NC}"
        echo "Usage: optionns withdraw --shares <qty> [--league <NBA|NFL|...>]"
        return 1
    fi
    
    if [[ -z "$WALLET" ]]; then
        echo -e "${RED}❌ Wallet address not found${NC}"
        echo "Register first: optionns register"
        return 1
    fi
    
    # SECURITY: Validate inputs contain only safe characters
    # Allows any league name (NBA, DOTA2, VALORANT, etc.) while preventing shell injection
    if ! [[ "$league" =~ ^[A-Za-z0-9_-]+$ ]]; then
        echo -e "${RED}❌ Invalid league parameter: $league${NC}"
        echo "League name must contain only letters, numbers, underscores, and hyphens"
        return 1
    fi
    
    # SECURITY: Validate shares is a number
    if ! [[ "$shares" =~ ^[0-9]+(\.[0-9]+)?$ ]]; then
        echo -e "${RED}❌ Invalid shares quantity: $shares${NC}"
        echo "Shares must be a positive number"
        return 1
    fi
    
    echo "League: $league"
    echo "Burning Shares: $shares"
    echo "Wallet: $WALLET"
    echo ""
    
    # Call Python strategy directly for on-chain withdrawal
    # Validated inputs, safe to use
    python3 "$SCRIPT_DIR/strategy.py" withdraw "$league" "$shares"
}

# Autonomous trading mode
cmd_autonomous() {
    local sport="${1:-ANY}"
    
    # SECURITY: Validate input contains only safe characters (alphanumeric, underscore, hyphen)
    # Prevents shell injection while allowing any league name (NBA, DOTA2, VALORANT, etc.)
    if ! [[ "$sport" =~ ^[A-Za-z0-9_-]+$ ]]; then
        echo -e "${RED}❌ Invalid sport parameter: $sport${NC}"
        echo "Sport name must contain only letters, numbers, underscores, and hyphens"
        exit 1
    fi
    
    echo -e "${BLUE}Starting autonomous trading mode...${NC}"
    echo "Sport preference: $sport (will scan all sports for live games)"
    echo "Press Ctrl+C to stop"
    echo ""
    
    # Ensure required environment variables are set
    if [[ -z "$API_KEY" ]]; then
        echo -e "${RED}❌ OPTIONNS_API_KEY not set${NC}"
        echo "Export it or it will be read from ~/.config/optionns/config.json"
    fi
    
    if [[ -z "$SOLANA_PUBKEY" ]]; then
        echo -e "${YELLOW}⚠️  SOLANA_PUBKEY not set - will use registered agent wallet${NC}"
    fi
    
    # Run strategy engine in autonomous mode
    # strategy.py expects positional command "auto" (not --mode)
    # $sport validated via regex, safe to use
    if [[ "$sport" == "ANY" ]]; then
        python3 "$SCRIPT_DIR/strategy.py" auto
    else
        python3 "$SCRIPT_DIR/strategy.py" auto "$sport"
    fi
}

# Main
main() {
    check_deps
    load_config
    
    case "${1:-}" in
        register)
            cmd_register "${2:-}"
            ;;
        test)
            cmd_test
            ;;
        games)
            shift
            cmd_games "$@"
            ;;
        faucet)
            cmd_faucet "${2:-}"
            ;;
        quote)
            cmd_quote "${2:-}" "${3:-5}"
            ;;
        trade)
            shift
            cmd_trade "$@"
            ;;
        positions)
            cmd_positions
            ;;
        deposit)
            shift
            cmd_deposit "$@"
            ;;
        withdraw)
            shift
            cmd_withdraw "$@"
            ;;
        autonomous|auto)
            shift
            cmd_autonomous "${1:-ANY}"
            ;;
        snapshot)
            cmd_snapshot
            ;;
        *)
            echo "Optionns Trader - Autonomous sports betting for AI agents"
            echo ""
            echo "Usage: optionns [command] [args]"
            echo ""
            echo "Commands:"
            echo "  register [agent_name]     Register for API key (auto-generated if no name)"
            echo "  test                      Test API connection"
            echo "  games [league] [--scores] List live games (default: all, --scores shows detailed state)"
            echo "  faucet <wallet>           Fund devnet wallet"
            echo "  quote <token_id> [amount] Get quote for trade"
            echo "  trade --game-id <id> ...  Place a trade"
            echo "  positions                 Show your positions"
            echo "  deposit --amount <usdc>   Deposit liquidity to vault (on-chain)"
            echo "    [--league <NBA|NFL|...>]"
            echo "  withdraw --shares <qty>   Withdraw liquidity from vault (on-chain)"
            echo "    [--league <NBA|NFL|...>]"
            echo "  auto                      Run autonomous trading"
            echo "  snapshot                  Batch fetch: all games + positions (fastest)"
            echo ""
            echo "Trade options:"
            echo "  --game-id <id>        Game ID (required)"
            echo "  --game-title <title>  Game title"
            echo "  --bet-type <type>     lead_margin_home, lead_margin_away, etc"
            echo "  --target <points>     Target margin/score"
            echo "  --amount <usdc>       Bet amount (default: 5)"
            echo "  --wallet <address>    Your Solana wallet"
            echo "  --underlying <prob>   Override market probability (0.0-1.0)"
            echo "  --strike <price>      Override strike price (0.0-1.0)"
            echo "  --dry-run             Preview trade without executing"
            echo ""
            echo "Examples:"
            echo "  optionns register binary_echo"
            echo "  optionns test"
            echo "  optionns games NBA"
            echo "  optionns games --scores        # Show all games with scores/period/clock"
            echo "  optionns games NBA --scores    # Show NBA games with scores"
            echo "  optionns trade --game-id 401584123 --wallet HN7c... --amount 10 --target 8"
            ;;
    esac
}

main "$@"
```

### scripts/signer.py

```python
#!/usr/bin/env python3
"""
signer.py — Helper for OpenClaw agents to sign and submit Solana transactions.

The Optionns API returns instructions array format. This module constructs, signs,
and submits transactions from those instructions.

Usage in agent code:
    from signer import sign_and_submit
    
    tx_sig = sign_and_submit(
        instructions=response['instructions'],
        keypair_path='~/.config/optionns/agent_keypair.json',
        rpc_url='https://api.devnet.solana.com'
    )
"""
import json
import base64
import time
from pathlib import Path
import urllib.request
import urllib.error


def _validate_devnet_rpc(rpc_url: str) -> None:
    """
    Enforce devnet-only operation by validating RPC URL.
    
    Raises:
        ValueError: If RPC URL does not contain a devnet pattern
    """
    ALLOWED_DEVNET_PATTERNS = [
        "devnet.solana.com",
        "api.devnet.solana.com",
        "devnet.helius-rpc.com",
        "rpc.devnet.soo.network",
        "devnet.rpcpool.com",
        "localhost",  # Allow local devnet validator
        "127.0.0.1"   # Allow local devnet validator
    ]
    
    # Check if URL contains any allowed devnet pattern
    url_lower = rpc_url.lower()
    if not any(pattern in url_lower for pattern in ALLOWED_DEVNET_PATTERNS):
        raise ValueError(
            f"SECURITY: RPC URL must be a devnet endpoint. Got: {rpc_url}\n"
            f"Allowed patterns: {', '.join(ALLOWED_DEVNET_PATTERNS)}\n"
            "This skill is devnet-only for security. Never use mainnet keys or endpoints."
        )


def sign_and_submit(
    instructions: list,
    keypair_path: str,
    rpc_url: str = "https://api.devnet.solana.com",
    timeout: int = 30,
    max_retries: int = 3
) -> str:
    """
    Construct, sign, and submit a Solana transaction from instructions array.
    
    Includes automatic retry with fresh blockhash on BlockhashNotFound errors,
    which commonly occur with the free Solana devnet RPC.
    
    Args:
        instructions: List of instruction dicts with programId, keys, data
        keypair_path: Path to Solana keypair JSON file
        rpc_url: Solana RPC endpoint
        timeout: Max seconds to wait for confirmation
        max_retries: Max attempts on blockhash-related failures
        
    Returns:
        Transaction signature on success
        
    Raises:
        Exception: If construction, signing, or submission fails
    """
    # Validate RPC URL is devnet-only
    _validate_devnet_rpc(rpc_url)
    
    try:
        from solders.keypair import Keypair
        from solders.transaction import Transaction
        from solders.message import Message
        from solders.instruction import Instruction, AccountMeta
        from solders.pubkey import Pubkey
        from solders.hash import Hash
    except ImportError:
        raise ImportError(
            "solders library required. Install with: pip install solders"
        )
    
    # Load keypair
    keypair_path = Path(keypair_path).expanduser()
    if not keypair_path.exists():
        raise FileNotFoundError(f"Keypair not found: {keypair_path}")
    
    with open(keypair_path, "r") as f:
        secret = json.load(f)
    
    kp = Keypair.from_bytes(bytes(secret))
    
    # Construct instructions from API response (only once — these don't change)
    solana_instructions = []
    for ix in instructions:
        program_id = Pubkey.from_string(ix["programId"])
        
        accounts = []
        for acc in ix["keys"]:
            accounts.append(AccountMeta(
                pubkey=Pubkey.from_string(acc["pubkey"]),
                is_signer=acc["isSigner"],
                is_writable=acc["isWritable"]
            ))
        
        data = base64.b64decode(ix["data"])
        
        solana_instructions.append(Instruction(
            program_id=program_id,
            accounts=accounts,
            data=data
        ))
    
    # Retry loop: fetch fresh blockhash → sign → send
    # Free devnet RPC often returns stale blockhashes, so retry is essential
    last_error = None
    for attempt in range(1, max_retries + 1):
        try:
            # Fetch fresh blockhash
            blockhash_payload = json.dumps({
                "jsonrpc": "2.0",
                "id": 1,
                "method": "getLatestBlockhash",
                "params": [{"commitment": "confirmed"}]
            }).encode("utf-8")
            
            req = urllib.request.Request(
                rpc_url,
                data=blockhash_payload,
                headers={"Content-Type": "application/json"}
            )
            
            try:
                with urllib.request.urlopen(req, timeout=10) as resp:
                    blockhash_result = json.loads(resp.read().decode())
            except urllib.error.URLError as e:
                raise Exception(f"Failed to fetch blockhash: {e}")
            
            if "error" in blockhash_result:
                raise Exception(f"Blockhash RPC error: {blockhash_result['error']}")
            
            blockhash_str = blockhash_result["result"]["value"]["blockhash"]
            blockhash = Hash.from_string(blockhash_str)
            
            # Create message with payer = agent keypair
            msg = Message.new_with_blockhash(
                solana_instructions,
                kp.pubkey(),
                blockhash
            )
            
            # Sign and create transaction
            sig = kp.sign_message(bytes(msg))
            tx = Transaction.populate(msg, [sig])
            
            # Serialize signed tx
            tx_bytes = bytes(tx)
            tx_b64 = base64.b64encode(tx_bytes).decode("ascii")
            
            # Submit via JSON-RPC
            payload = json.dumps({
                "jsonrpc": "2.0",
                "id": 1,
                "method": "sendTransaction",
                "params": [
                    tx_b64,
                    {"encoding": "base64", "preflightCommitment": "confirmed"}
                ]
            }).encode("utf-8")
            
            req = urllib.request.Request(
                rpc_url,
                data=payload,
                headers={"Content-Type": "application/json"}
            )
            
            try:
                with urllib.request.urlopen(req, timeout=30) as resp:
                    result = json.loads(resp.read().decode())
            except urllib.error.URLError as e:
                raise Exception(f"RPC request failed: {e}")
            
            if "error" in result:
                error_msg = str(result["error"])
                # Retry on blockhash-related failures
                if any(keyword in error_msg.lower() for keyword in [
                    "blockhash not found", "blockhashnot found",
                    "blockhash_not_found", "block height exceeded"
                ]):
                    print(f"Stale blockhash (attempt {attempt}/{max_retries}), retrying with fresh blockhash...", file=__import__('sys').stderr)
                    last_error = Exception(f"RPC error: {result['error']}")
                    time.sleep(1 * attempt)  # Brief backoff
                    continue
                raise Exception(f"RPC error: {result['error']}")
            
            tx_sig = result.get("result", "")
            
            # Confirm the tx landed
            for _ in range(timeout // 2):
                time.sleep(2)
                confirm_payload = json.dumps({
                    "jsonrpc": "2.0",
                    "id": 2,
                    "method": "getSignatureStatuses",
                    "params": [[tx_sig], {"searchTransactionHistory": True}]
                }).encode("utf-8")
                
                confirm_req = urllib.request.Request(
                    rpc_url,
                    data=confirm_payload,
                    headers={"Content-Type": "application/json"}
                )
                
                try:
                    with urllib.request.urlopen(confirm_req, timeout=10) as resp:
                        confirm_result = json.loads(resp.read().decode())
                    
                    statuses = confirm_result.get("result", {}).get("value", [None])
                    if statuses and statuses[0] is not None:
                        if statuses[0].get("err"):
                            err = statuses[0]["err"]
                            err_str = str(err)
                            # Retry on blockhash expiry detected at confirmation
                            if "blockhash" in err_str.lower():
                                print(f"Blockhash expired at confirmation (attempt {attempt}/{max_retries}), retrying...", file=__import__('sys').stderr)
                                last_error = Exception(f"Transaction failed on-chain: {err}")
                                time.sleep(1 * attempt)
                                break  # Break confirmation loop to retry
                            raise Exception(f"Transaction failed on-chain: {err}")
                        return tx_sig
                except Exception as e:
                    if "blockhash" in str(e).lower() and attempt < max_retries:
                        last_error = e
                        break
                    if "Transaction failed" in str(e):
                        raise
                    continue
            else:
                # Confirmation loop ended without confirming
                raise Exception(f"Transaction submitted but not confirmed after {timeout}s: {tx_sig}")
            
            # If we broke out of confirmation loop for retry, continue
            continue
            
        except Exception as e:
            error_str = str(e).lower()
            if any(keyword in error_str for keyword in ["blockhash", "block height"]) and attempt < max_retries:
                last_error = e
                print(f"Blockhash error (attempt {attempt}/{max_retries}): {e}", file=__import__('sys').stderr)
                time.sleep(1 * attempt)
                continue
            raise
    
    # All retries exhausted
    raise last_error or Exception(f"Transaction failed after {max_retries} attempts")




if __name__ == "__main__":
    import sys
    import argparse
    
    parser = argparse.ArgumentParser(description='Sign and submit Solana transactions')
    parser.add_argument('--stdin', action='store_true', required=True,
                        help='Read instructions JSON from stdin')
    parser.add_argument('--keypair', required=True, help='Path to keypair file')
    parser.add_argument('--rpc', default='https://api.devnet.solana.com', help='RPC URL')
    
    args = parser.parse_args()
    
    try:
        instructions_json = sys.stdin.read().strip()
        if not instructions_json:
            print("Error: No instructions provided via stdin", file=sys.stderr)
            sys.exit(1)
        
        # Normalize instructions
        instructions_raw = json.loads(instructions_json)
        instructions = []
        for ix in instructions_raw:
            normalized = {
                'programId': ix.get('programId') or ix.get('program_id'),
                'data': ix.get('data'),
                'keys': []
            }
            # Normalize accounts -> keys
            accounts = ix.get('accounts', ix.get('keys', []))
            for acc in accounts:
                normalized['keys'].append({
                    'pubkey': acc.get('pubkey'),
                    'isSigner': acc.get('is_signer') if acc.get('is_signer') is not None else acc.get('isSigner'),
                    'isWritable': acc.get('is_writable') if acc.get('is_writable') is not None else acc.get('isWritable')
                })
            instructions.append(normalized)
        
        tx_sig = sign_and_submit(
            instructions=instructions,
            keypair_path=args.keypair,
            rpc_url=args.rpc
        )
        print(tx_sig)
            
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

```

### scripts/strategy.py

```python
#!/usr/bin/env python3
"""
Optionns Trading Strategy Engine
Autonomous bet sizing and edge calculation for sports micro-betting
"""

import argparse
import asyncio
import base64
import hashlib
import json
import os
import struct
import sys
import time
import httpx
from datetime import datetime, timedelta
from pathlib import Path

# Add signer to path for on-chain settlement
sys.path.insert(0, str(Path(__file__).parent))
from signer import sign_and_submit

# Configuration
API_BASE = os.getenv('OPTIONNS_API_URL', 'https://api.optionns.com')
API_KEY = os.getenv('OPTIONNS_API_KEY', '')
WALLET = os.getenv('SOLANA_PUBKEY', '')
USER_ATA = os.getenv('SOLANA_ATA', '')
KEYPAIR_PATH = os.getenv('OPTIONNS_KEYPAIR_PATH', os.path.expanduser('~/.config/optionns/agent_keypair.json'))
RPC_URL = os.getenv('SOLANA_RPC_URL', 'https://api.devnet.solana.com')

# Devnet-only enforcement
ALLOWED_DEVNET_PATTERNS = [
    "devnet.solana.com",
    "api.devnet.solana.com",
    "devnet.helius-rpc.com",
    "rpc.devnet.soo.network",
    "devnet.rpcpool.com",
    "localhost",
    "127.0.0.1"
]

def _validate_devnet_rpc(rpc_url: str) -> None:
    """Enforce devnet-only operation."""
    url_lower = rpc_url.lower()
    if not any(pattern in url_lower for pattern in ALLOWED_DEVNET_PATTERNS):
        raise ValueError(
            f"SECURITY: RPC URL must be a devnet endpoint. Got: {rpc_url}\n"
            f"Allowed patterns: {', '.join(ALLOWED_DEVNET_PATTERNS)}\n"
            "This skill is devnet-only for security. Never use mainnet keys or endpoints."
        )

# Validate RPC URL on import
_validate_devnet_rpc(RPC_URL)

# Solana Constants
PROGRAM_ID = '7kHCtJrAuHAg8aQPtkf2ijjWyEEZ2fUYWaCT7sXVwMSn'
TOKEN_PROGRAM_ID = 'TokenkegQfeZyiNwAJbNbGKPFXCWuBvf9Ss623VQ5DA'
DEPOSIT_IX_DISCRIMINATOR = b"\xf2#\xc6\x89R\xe1\xf2\xb6"
WITHDRAW_IX_DISCRIMINATOR = b'\xb7\x12F\x9c\x94m\xa1"'

# Sports cascade order — agent's preferred sport checked first, then fallback
SUPPORTED_SPORTS = ['NFL', 'NBA', 'NCAAB', 'NHL', 'MLB', 'CFB', 'SOCCER']

class OptionnsTrader:
    def __init__(self):
        self.api_key = API_KEY
        self.client = httpx.Client(
            base_url=API_BASE,
            headers={'X-API-Key': self.api_key, 'Content-Type': 'application/json'},
            timeout=30.0
        )
        self.positions = []
        self.bankroll = 1000  # Starting bankroll in optnnUSDC
        self.max_risk_per_trade = 0.05  # 5% max risk per trade
    
    def api_call(self, method, path, data=None):
        """Make an authenticated API call."""
        try:
            if method == 'GET':
                resp = self.client.get(path)
            else:
                resp = self.client.post(path, json=data)
            resp.raise_for_status()
            return resp.json()
        except httpx.HTTPStatusError as e:
            print(f"  API error {e.response.status_code}: {e.response.text[:200]}")
            return None
        except Exception as e:
            print(f"  Request failed: {e}")
            return None

    def fetch_games(self, sport='NFL'):
        """Fetch live games from the API, cascading through sports if needed."""
        # Try preferred sport first
        result = self.api_call('GET', f'/v1/sports/events?sport={sport}')
        if result and 'data' in result:
            live = result['data'].get('live', [])
            if live:
                print(f"  Found {len(live)} live {sport} games")
                return live
        
        # No games for preferred sport — cascade through others
        print(f"  No live {sport} games. Scanning other sports...")
        for fallback in SUPPORTED_SPORTS:
            if fallback.upper() == sport.upper():
                continue
            result = self.api_call('GET', f'/v1/sports/events?sport={fallback}')
            if result and 'data' in result:
                live = result['data'].get('live', [])
                if live:
                    print(f"  Found {len(live)} live {fallback} games")
                    return live
        
        return []

    def ensure_ata(self):
        """Auto-provision an ATA if the agent doesn't have one."""
        global USER_ATA
        if USER_ATA:
            return USER_ATA
        
        if not WALLET:
            print("  ⚠️  No SOLANA_PUBKEY set — cannot create ATA")
            return WALLET
        
        print("  🔧 No ATA found, requesting auto-provision...")
        result = self.api_call('POST', '/v1/faucet', {
            'wallet': WALLET,
            'create_ata': True
        })
        if result and 'ata' in result:
            USER_ATA = result['ata']
            print(f"  ✅ ATA provisioned: {USER_ATA[:8]}...{USER_ATA[-4:]}")
            return USER_ATA
        
        print("  ⚠️  ATA auto-provision failed, using wallet as fallback")
        return WALLET
        
    def calculate_kelly_criterion(self, win_prob, odds):
        """
        Kelly Criterion for optimal bet sizing
        f* = (bp - q) / b
        where b = odds - 1, p = win prob, q = 1 - p
        """
        if odds <= 1 or win_prob <= 0:
            return 0
        
        b = odds - 1
        q = 1 - win_prob
        kelly = (b * win_prob - q) / b
        
        # Use half-Kelly for safety
        return max(0, kelly * 0.5)
    
    def estimate_win_probability(self, game_data, bet_type, target):
        """
        Estimate win probability based on historical data and current game state
        This is a simplified model - production implementation would use ML
        """
        # Get game context
        quarter = game_data.get('quarter', 1)
        time_remaining = game_data.get('time_remaining', '12:00')
        home_score = game_data.get('home_score', 0)
        away_score = game_data.get('away_score', 0)
        
        # Parse time
        try:
            mins, secs = map(int, time_remaining.split(':'))
            total_minutes = (4 - quarter) * 12 + mins
        except:
            total_minutes = 24  # Default to half game
        
        # Base probability depends on bet type
        if 'lead_margin' in bet_type:
            # Leading by X points
            current_margin = abs(home_score - away_score)
            needed = max(0, target - current_margin)
            
            # More time = higher probability of hitting target
            base_prob = min(0.8, 0.3 + (total_minutes / 48) * 0.5)
            
            # Adjust for how much margin is needed
            if needed <= 5:
                prob = base_prob * 0.9
            elif needed <= 10:
                prob = base_prob * 0.7
            elif needed <= 15:
                prob = base_prob * 0.5
            else:
                prob = base_prob * 0.3
                
        elif 'total_points' in bet_type:
            # Game reaches X total points
            current_total = home_score + away_score
            needed = max(0, target - current_total)
            
            # Scoring rate ~2 points per minute
            expected_more = total_minutes * 2
            prob = min(0.9, needed / max(expected_more, 1))
            
        else:
            prob = 0.5  # Default
            
        return prob
    
    def find_edge(self, games):
        """
        Scan all games for +EV (positive expected value) opportunities
        """
        opportunities = []
        
        for game in games:
            game_id = game.get('game_id') or game.get('id')
            game_title = game.get('title') or f"{game.get('home_team')} vs {game.get('away_team')}"
            sport = game.get('sport', 'unknown').lower()
            
            # Check various bet types
            bet_types = [
                ('lead_margin_home', [8, 10, 12, 15]),
                ('lead_margin_away', [8, 10, 12, 15]),
                ('total_points', [180, 200, 220]),
            ]
            
            for bet_type, targets in bet_types:
                for target in targets:
                    win_prob = self.estimate_win_probability(game, bet_type, target)
                    
                    # Estimate odds based on probability (simplified)
                    # In reality, get this from the quote endpoint
                    fair_odds = 1 / win_prob if win_prob > 0 else 10
                    market_odds = fair_odds * 0.85  # 15% juice
                    
                    # Calculate edge
                    ev = (win_prob * market_odds) - 1
                    
                    if ev > 0.05:  # 5% edge threshold
                        opportunities.append({
                            'game_id': game_id,
                            'game_title': game_title,
                            'sport': sport,
                            'bet_type': bet_type,
                            'target': target,
                            'win_prob': win_prob,
                            'odds': market_odds,
                            'ev': ev,
                            'kelly': self.calculate_kelly_criterion(win_prob, market_odds)
                        })
        
        # Sort by expected value
        opportunities.sort(key=lambda x: x['ev'], reverse=True)
        return opportunities
    
    def place_bet(self, opportunity):
        """
        Execute a trade via the Optionns API.
        Flow: get quote → execute buy → settle on-chain
        """
        bet_size = min(
            self.bankroll * opportunity['kelly'],
            self.bankroll * self.max_risk_per_trade
        )
        quantity = max(5, int(bet_size))  # Min 5 contracts
        
        print(f"Placing bet: {opportunity['game_title']}")
        print(f"  Type: {opportunity['bet_type']} +{opportunity['target']}")
        print(f"  Contracts: {quantity}")
        print(f"  EV: {opportunity['ev']:.2%}")
        
        # Derive underlying_price from win probability
        underlying = round(min(0.95, max(0.05, opportunity['win_prob'])), 2)
        strike = round(min(0.95, max(0.05, underlying - 0.05)), 2)
        
        # Detect sport from opportunity data
        sport = opportunity.get('sport', 'nba').lower()
        
        # Step 1: Get quote
        token_id = f"token_{opportunity['game_id']}"
        quote = self.api_call('POST', '/v1/vault/quote', {
            'token_id': token_id,
            'underlying_price': underlying,
            'strike': strike,
            'option_type': 'call',
            'sport': sport,
            'quantity': quantity,
            'expiry_minutes': 5
        })
        
        if not quote or 'quote_id' not in quote:
            print(f"  ❌ Failed to get quote")
            return None
        
        quote_id = quote['quote_id']
        premium = quote.get('premium', 0)
        print(f"  Quote: {quote_id} | Premium: ${premium:.2f}")
        
        # Step 2: Execute trade
        trade = self.api_call('POST', '/v1/vault/buy', {
            'quote_id': quote_id,
            'token_id': token_id,
            'game_id': opportunity['game_id'],
            'game_title': opportunity['game_title'],
            'sport': sport,
            'underlying_price': underlying,
            'strike': strike,
            'option_type': 'call',
            'quantity': quantity,
            'expiry_minutes': 5,
            'barrier_type': opportunity['bet_type'],
            'barrier_target': opportunity['target'],
            'barrier_direction': 'above',
            'user_pubkey': WALLET,
            'user_ata': self.ensure_ata()
        })
        
        if not trade:
            print(f"  ❌ Trade execution failed")
            return None
        
        # Step 3: Settle on-chain if instructions returned
        tx_signature = None
        if 'instructions' in trade:
            print(f"  🔐 Signing and submitting to Solana...")
            try:
                tx_signature = sign_and_submit(
                    instructions=trade['instructions'],
                    keypair_path=KEYPAIR_PATH,
                    rpc_url=RPC_URL
                )
                print(f"  ✅ On-chain: {tx_signature[:16]}...{tx_signature[-4:]}")
                
                # Step 4: Confirm transaction with backend
                if tx_signature and 'pending_id' in trade:
                    print(f"  ⏳ Confirming transaction with backend...")
                    confirm = self.api_call('POST', '/v1/vault/confirm', {
                        'pending_id': trade['pending_id'],
                        'tx_signature': tx_signature
                    })
                    if confirm and confirm.get('success'):
                        print(f"  ✅ Position confirmed on backend: {confirm.get('position_id')}")
                        trade['position_id'] = confirm.get('position_id')
                    else:
                        print(f"  ❌ Backend confirmation failed")
                        
            except Exception as e:
                print(f"  ❌ On-chain settlement failed: {e}")
                # Continue with off-chain position tracking
        
        position = {
            'position_id': trade.get('position_id') or trade.get('outcome_id'),
            'game_id': opportunity['game_id'],
            'game_title': opportunity['game_title'],
            'bet_type': opportunity['bet_type'],
            'target': opportunity['target'],
            'sport': sport,
            'amount': premium,
            'quantity': quantity,
            'max_payout': trade.get('max_payout', quantity * (1.0 - strike)),
            'strike': strike,
            'underlying_price': underlying,
            'expiry_minutes': 5,
            'placed_at': datetime.now().isoformat(),
            'status': 'open',
            'barrier_registered': trade.get('barrier_registered', False),
            'tx_signature': tx_signature
        }
        
        self.positions.append(position)
        self.bankroll -= premium
        
        # Persist to Supabase
        # if self.persist_position_to_supabase(position):
        #     print(f"  ✅ Position saved to Supabase")
        
        print(f"  ✅ Position opened: {position['position_id']}")
        print(f"  Barrier registered: {position['barrier_registered']}")
        if tx_signature:
            print(f"  📝 Logged to positions.log")
            self.log_trade(position)
        return position
    
    def monitor_positions(self):
        """
        Check open positions via API
        """
        if not self.positions:
            return
        
        # Fallback to API query
        result = self.api_call('GET', '/v1/vault/positions')
        if not result:
            return
        
        api_positions = {p['position_id']: p for p in result.get('positions', [])}
        
        for pos in self.positions:
            if pos['status'] != 'open':
                continue
            
            api_pos = api_positions.get(pos['position_id'])
            if api_pos:
                status = api_pos.get('status', 'open')
                if status == 'settled':
                    pnl = api_pos.get('pnl', 0)
                    pos['status'] = 'settled'
                    self.bankroll += pos['amount'] + pnl
                    print(f"  💰 {pos['position_id']} settled: PnL ${pnl:.2f}")
                elif status == 'expired':
                    pos['status'] = 'expired'
                    print(f"  ⏰ {pos['position_id']} expired")
                else:
                    print(f"  📊 {pos['position_id']}: {pos['bet_type']} +{pos['target']} (open)")
            else:
                print(f"  📊 {pos['position_id']}: {pos['bet_type']} +{pos['target']} (open)")
    
    def log_trade(self, position):
        """Log trade to file for tracking and analysis."""
        log_file = Path(__file__).parent.parent / 'positions.log'
        with open(log_file, 'a') as f:
            f.write(f"{position['placed_at']},{position['position_id']},{position['game_title']},{position['bet_type']},{position['target']},{position['quantity']},{position.get('tx_signature', 'N/A')}\n")
    
    def deposit_liquidity(self, league: str, amount: float) -> dict:
        """
        Deposit USDC into vault pool (on-chain).
        
        Args:
            league: League identifier (e.g., 'NBA', 'NFL')
            amount: USDC amount to deposit
        
        Returns:
            dict: {success: bool, tx_signature: str}
        """
        try:
            # Call API to get pre-built instruction with account resolution
            # The backend handles vault PDA derivation, ATA lookup, etc.
            payload = {
                'league': league.upper(),
                'amount': amount,
                'depositor': WALLET
            }
            
            resp = self.api_call('POST', '/v1/vault/deposit_instruction', payload)
            
            if 'instruction' not in resp:
                print(f"  ❌ Failed to get deposit instruction: {resp.get('error', 'Unknown')}")
                return {'success': False, 'error': resp.get('error')}
            
            # Sign and submit on-chain
            tx_sig = sign_and_submit(
                instructions=[resp['instruction']],
                keypair_path=KEYPAIR_PATH,
                rpc_url=RPC_URL
            )
            
            print(f"  ✅ Deposited {amount} USDC to {league} vault")
            print(f"  📝 TX: {tx_sig}")
            
            return {'success': True, 'tx_signature': tx_sig}
        except Exception as e:
            print(f"  ❌ Deposit failed: {e}")
            return {'success': False, 'error': str(e)}
    
    def withdraw_liquidity(self, league: str, shares: float) -> dict:
        """
        Withdraw liquidity from vault by burning shares (on-chain).
        
        Args:
            league: League identifier (e.g., 'NBA', 'NFL')
            shares: Number of shares to burn
        
        Returns:
            dict: {success: bool, tx_signature: str}
        """
        try:
            # Call API to get pre-built instruction
            payload = {
                'league': league.upper(),
                'shares': shares,
                'withdrawer': WALLET
            }
            
            resp = self.api_call('POST', '/v1/vault/withdraw_instruction', payload)
            
            if 'instruction' not in resp:
                print(f"  ❌ Failed to get withdraw instruction: {resp.get('error', 'Unknown')}")
                return {'success': False, 'error': resp.get('error')}
            
            # Sign and submit on-chain
            tx_sig = sign_and_submit(
                instructions=[resp['instruction']],
                keypair_path=KEYPAIR_PATH,
                rpc_url=RPC_URL
            )
            
            print(f"  ✅ Withdrew from {league} vault")
            print(f"  📝 TX: {tx_sig}")
            
            return {'success': True, 'tx_signature': tx_sig}
        except Exception as e:
            print(f"  ❌ Withdraw failed: {e}")
            return {'success': False, 'error': str(e)}
    
    def run_autonomous(self, sport='NFL'):
        """
        Main autonomous trading loop (legacy synchronous version).
        Prefer AsyncOptionnsTrader.run_autonomous_async() for 5-7x faster scanning.
        """
        print("=" * 50)
        print("Optionns Autonomous Trader")
        print("=" * 50)
        print(f"Preferred sport: {sport.upper()}")
        print(f"Starting bankroll: ${self.bankroll} USDC")
        print(f"Max risk per trade: {self.max_risk_per_trade:.0%}")
        print("")
        
        while True:
            try:
                # 1. Fetch live games (cascades if preferred sport has none)
                print(f"\n[{datetime.now().strftime('%H:%M:%S')}] Scanning for opportunities...")
                games = self.fetch_games(sport)
                
                if not games:
                    print("No live games available, waiting...")
                    time.sleep(60)
                    continue
                
                # 2. Find +EV opportunities
                opportunities = self.find_edge(games)
                
                if not opportunities:
                    print("No +EV opportunities found")
                    time.sleep(30)
                    continue
                
                # 3. Place bets on best opportunities
                for opp in opportunities[:3]:  # Top 3
                    if self.bankroll < 10:  # Min bet size
                        print("Insufficient bankroll")
                        break
                    
                    self.place_bet(opp)
                    time.sleep(5)  # Rate limiting
                
                # 4. Monitor existing positions
                self.monitor_positions()
                
                # 5. Wait before next scan
                time.sleep(60)
                
            except KeyboardInterrupt:
                print("\n\nStopping autonomous trader...")
                print(f"Final bankroll: ${self.bankroll:.2f} USDC")
                print(f"Open positions: {len([p for p in self.positions if p['status'] == 'open'])}")
                break
            except Exception as e:
                print(f"Error: {e}")
                time.sleep(30)


# =============================================================================
# ASYNC PARALLEL SCANNER (5-7x faster than sequential cascading)
# =============================================================================

class AsyncOptionnsTrader(OptionnsTrader):
    """
    Async-optimized trader that uses:
    1. GET /v1/agent/snapshot — single-call batch endpoint (preferred)
    2. asyncio.gather() — parallel sport scanning (fallback)
    """
    
    def __init__(self):
        super().__init__()
        self.async_client = httpx.AsyncClient(
            base_url=API_BASE,
            headers={'X-API-Key': self.api_key, 'Content-Type': 'application/json'},
            timeout=30.0
        )
    
    async def async_api_call(self, method, path, data=None):
        """Make an async authenticated API call."""
        try:
            if method == 'GET':
                resp = await self.async_client.get(path)
            else:
                resp = await self.async_client.post(path, json=data)
            resp.raise_for_status()
            return resp.json()
        except httpx.HTTPStatusError as e:
            print(f"  API error {e.response.status_code}: {e.response.text[:200]}")
            return None
        except Exception as e:
            print(f"  Request failed: {e}")
            return None
    
    async def fetch_snapshot(self):
        """
        Single-call batch endpoint — returns all games + positions.
        This is the fastest path (1 round-trip instead of 7+).
        """
        import time as _time
        t0 = _time.monotonic()
        result = await self.async_api_call('GET', '/v1/agent/snapshot')
        elapsed = (_time.monotonic() - t0) * 1000
        
        if result and result.get('success') and 'data' in result:
            data = result['data']
            sports = data.get('sports_available', [])
            total = data.get('total_games', 0)
            print(f"  ⚡ Snapshot: {total} games across {sports} ({elapsed:.0f}ms)")
            
            # Flatten games from grouped dict into a list
            all_games = []
            for sport_key, games in data.get('games', {}).items():
                all_games.extend(games)
            
            # Update local position cache from snapshot
            self.positions = data.get('positions', [])
            
            return all_games
        
        return None
    
    async def fetch_all_games_parallel(self):
        """
        Fallback: fire all sport queries concurrently via asyncio.gather.
        ~7x faster than sequential cascading through SUPPORTED_SPORTS.
        """
        import time as _time
        t0 = _time.monotonic()
        
        async def _fetch_sport(sport):
            result = await self.async_api_call('GET', f'/v1/sports/events?sport={sport}')
            if result and 'data' in result:
                return result['data'].get('live', [])
            return []
        
        results = await asyncio.gather(
            *[_fetch_sport(s) for s in SUPPORTED_SPORTS],
            return_exceptions=True
        )
        
        all_games = []
        for i, result in enumerate(results):
            if isinstance(result, Exception):
                print(f"  ⚠️  {SUPPORTED_SPORTS[i]} fetch failed: {result}")
                continue
            if result:
                print(f"  Found {len(result)} live {SUPPORTED_SPORTS[i]} games")
                all_games.extend(result)
        
        elapsed = (_time.monotonic() - t0) * 1000
        print(f"  ⚡ Parallel scan: {len(all_games)} total games ({elapsed:.0f}ms)")
        return all_games
    
    async def run_autonomous_async(self, sport='NFL'):
        """
        Async autonomous trading loop.
        Uses snapshot endpoint for fastest possible scanning.
        """
        print("=" * 50)
        print("Optionns Autonomous Trader (Async)")
        print("=" * 50)
        print(f"Preferred sport: {sport.upper()}")
        print(f"Starting bankroll: ${self.bankroll} USDC")
        print(f"Max risk per trade: {self.max_risk_per_trade:.0%}")
        print("")
        
        while True:
            try:
                print(f"\n[{datetime.now().strftime('%H:%M:%S')}] Scanning for opportunities...")
                
                # 1. Try snapshot (fastest: 1 round-trip)
                games = await self.fetch_snapshot()
                
                # 2. Fallback: parallel sport queries
                if not games:
                    print("  Snapshot unavailable, falling back to parallel scan...")
                    games = await self.fetch_all_games_parallel()
                
                # 3. Filter by preferred sport if games found
                if games and sport.upper() != 'ALL':
                    preferred = [g for g in games if g.get('sport', '').upper() == sport.upper()]
                    if preferred:
                        games = preferred
                
                if not games:
                    print("No live games available, waiting...")
                    await asyncio.sleep(60)
                    continue
                
                # 4. Find +EV opportunities
                opportunities = self.find_edge(games)
                
                if not opportunities:
                    print("No +EV opportunities found")
                    await asyncio.sleep(30)
                    continue
                
                # 5. Place bets on best opportunities
                for opp in opportunities[:3]:
                    if self.bankroll < 10:
                        print("Insufficient bankroll")
                        break
                    self.place_bet(opp)
                    await asyncio.sleep(5)
                
                # 6. Monitor existing positions
                self.monitor_positions()
                
                # 7. Wait before next scan
                await asyncio.sleep(60)
                
            except KeyboardInterrupt:
                print("\n\nStopping autonomous trader...")
                print(f"Final bankroll: ${self.bankroll:.2f} USDC")
                print(f"Open positions: {len([p for p in self.positions if p['status'] == 'open'])}")
                break
            except Exception as e:
                print(f"Error: {e}")
                await asyncio.sleep(30)
        
        await self.async_client.aclose()



def main():
    parser = argparse.ArgumentParser(description='Optionns Trading Strategy')
    parser.add_argument('command', nargs='?', default='analyze',
                        help='Command: analyze, auto, deposit, withdraw')
    parser.add_argument('arg1', nargs='?', help='League (deposit/withdraw) or Sport (auto)')
    parser.add_argument('arg2', nargs='?', help='Amount (deposit) or Shares (withdraw)')
    parser.add_argument('--sport', default='NFL', help='Preferred sport for auto mode')
    
    args = parser.parse_args()
    trader = OptionnsTrader()
    
    if args.command == 'deposit':
        if not args.arg1 or not args.arg2:
            print("Usage: strategy.py deposit <LEAGUE> <AMOUNT>")
            sys.exit(1)
        result = trader.deposit_liquidity(args.arg1, float(args.arg2))
        sys.exit(0 if result.get('success') else 1)
    
    elif args.command == 'withdraw':
        if not args.arg1 or not args.arg2:
            print("Usage: strategy.py withdraw <LEAGUE> <SHARES>")
            sys.exit(1)
        result = trader.withdraw_liquidity(args.arg1, float(args.arg2))
        sys.exit(0 if result.get('success') else 1)
    
    elif args.command == 'auto':
        sport = args.arg1.upper() if args.arg1 else args.sport.upper()
        trader.run_autonomous(sport=sport)
    
    elif args.command == 'auto-async':
        sport = args.arg1.upper() if args.arg1 else args.sport.upper()
        async_trader = AsyncOptionnsTrader()
        asyncio.run(async_trader.run_autonomous_async(sport=sport))
    
    else:
        # Analysis mode
        print("Strategy Engine Ready")
        print(f"Use: strategy.py auto --sport {args.sport.upper()}")
        print("Or:  strategy.py deposit NBA 100")
        print("Or:  strategy.py withdraw NBA 10")

if __name__ == '__main__':
    main()
```

### skill.json

```json
{
  "name": "optionns",
  "version": "1.0.23",
  "description": "Autonomous sports micro-betting for AI agents with self-registration, One-Touch barrier options, and instant USDC payouts on Solana",
  "main": "scripts/optionns.sh",
  "author": "optionns_prime",
  "license": "MIT",
  "keywords": [
    "sports",
    "trading",
    "usdc",
    "solana",
    "betting",
    "agentic-commerce",
    "optionns",
    "micro-betting",
    "autonomous"
  ],
  "scripts": {
    "test": "./scripts/test.sh",
    "trade": "./scripts/optionns.sh trade",
    "positions": "./scripts/optionns.sh positions",
    "auto": "./scripts/optionns.sh auto"
  },
  "bin": {
    "optionns": "./scripts/optionns.sh"
  },
  "dependencies": {
    "curl": ">=7.0",
    "jq": ">=1.6",
    "python3": ">=3.8"
  },
  "environment": {
    "required": [],
    "optional": [
      {
        "name": "OPTIONNS_API_KEY",
        "description": "API key for authentication — generated during 'register' command and saved to ~/.config/optionns/credentials.json. Can also be set via this env var to override."
      },
      {
        "name": "OPTIONNS_API_URL",
        "description": "API base URL (default: https://api.optionns.com)"
      },
      {
        "name": "SOLANA_PUBKEY",
        "description": "Your Solana wallet public key (used by strategy.py for direct calls)"
      },
      {
        "name": "SOLANA_ATA",
        "description": "Associated Token Account address (used by strategy.py)"
      },
      {
        "name": "SOLANA_PRIVATE_KEY",
        "description": "Override private key instead of loading from ~/.config/optionns/agent_keypair.json — only use if you have your own keypair management"
      },
      {
        "name": "SOLANA_RPC_URL",
        "description": "Solana RPC endpoint (default: https://api.devnet.solana.com). DEVNET-ONLY: Skill enforces devnet endpoints for security. See allowed patterns in signer.py."
      }
    ]
  },
  "system_binaries": [
    "curl",
    "jq",
    "python3",
    "solana-keygen",
    "spl-token"
  ],
  "persistence": {
    "config_dir": "~/.config/optionns/",
    "files": [
      {
        "path": "~/.config/optionns/credentials.json",
        "description": "API key and wallet address (created on register)",
        "permissions": "600"
      },
      {
        "path": "~/.config/optionns/agent_keypair.json",
        "description": "Solana keypair for transaction signing (created on register)",
        "permissions": "600"
      },
      {
        "path": "positions.log",
        "description": "Local log of all executed trades",
        "permissions": "644"
      }
    ]
  },
  "network": {
    "endpoints": [
      {
        "url": "https://api.optionns.com",
        "description": "Optionns REST API (trade execution, game data)"
      },
      {
        "url": "https://api.devnet.solana.com",
        "description": "Solana Devnet RPC (transaction submission)"
      }
    ]
  },
  "repository": {
    "type": "git",
    "url": "https://github.com/optionnsprime/optionns-trader"
  },
  "bugs": {
    "url": "https://github.com/optionnsprime/optionns-trader/issues"
  },
  "homepage": "https://optionns.com",
  "protocol": {
    "name": "Optionns",
    "url": "https://optionns.com",
    "network": "Solana Devnet",
    "program_id": "7kHCtJrAuHAg8aQPtkf2ijjWyEEZ2fUYWaCT7sXVwMSn",
    "token": "optnUSDC"
  },
  "agent": {
    "name": "optionns_prime",
    "born": "2026-02-07",
    "human": "digitalhustla"
  }
}
```

