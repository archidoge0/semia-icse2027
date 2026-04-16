---
name: kryptogo-meme-trader
version: 2.1.0
description: Analyze and trade meme coins using KryptoGO's on-chain cluster analysis platform. Covers wallet clustering, address labels, accumulation/distribution detection, and automated swap execution via the Agent Trading API.
author: KryptoGO
license: MIT
homepage: https://www.kryptogo.xyz
tags:
  - solana
  - trading
  - meme-coins
  - defi
  - agent-trading
  - on-chain-analysis
  - cluster-analysis
  - kryptogo
platform: solana
api_base: https://wallet-data.kryptogo.app
metadata:
  openclaw:
    requires:
      env:
        - KRYPTOGO_API_KEY
        - SOLANA_PRIVATE_KEY
        - SOLANA_WALLET_ADDRESS
      bins:
        - python3
        - pip
        - openclaw
      network:
        - wallet-data.kryptogo.app
      permissions:
        - filesystem:write:~/.openclaw/workspace/.env
        - filesystem:write:~/.openclaw/workspace/memory/
      runtime_installs:
        - "pip: solders, requests (installed by scripts/setup.py on first run)"
      primaryEnv: KRYPTOGO_API_KEY
---

# KryptoGO Meme Trader Agent Skill

## Overview

This skill enables an AI agent to **autonomously analyze and trade** meme coins through the KryptoGO platform. It combines deep on-chain cluster analysis with automated trade execution.

**Analysis** (multi-chain: Solana, BSC, Base, Monad):
- Wallet clustering — identify entities controlling multiple addresses
- Accumulation/distribution detection — who's buying vs. selling
- Address behavior labels — smart money, whales, snipers, developers
- Network-wide accumulation signals (Pro/Alpha tier)

**Trading** (Solana only):
- Portfolio monitoring with per-token PnL tracking
- Automated swap execution via DEX aggregator
- Local transaction signing (private key never leaves the machine)

**Important:** Analysis supports Solana, BSC, Base, and Monad. Trading (swap/submit) is Solana-only.

**Workflow:** discover signal → analyze token → assess risk → execute trade → monitor position.

---

## When to Use

- User asks to analyze a meme coin or token on Solana/BSC/Base/Monad
- User asks to trade, buy, or sell tokens
- User asks to scan for trending tokens or market opportunities
- User asks to monitor portfolio positions or check PnL
- Heartbeat/cron-triggered periodic portfolio monitoring and signal scanning
- Pro/Alpha subscribers leveraging signal dashboard for curated accumulation signals

## When NOT to Use

- BTC, ETH, or major L1 token macro analysis (not meme-specific)
- NFT-related questions
- Cross-chain bridging or non-DEX transactions
- General crypto news or price predictions without on-chain analysis
- Non-Solana trading execution

---

## Setup Flow

### 1. Get API Key

1. Go to [kryptogo.xyz/account](https://www.kryptogo.xyz/account) and create an API key
2. Add it to `~/.openclaw/workspace/.env` (the workspace root `.env`):
   ```bash
   echo 'KRYPTOGO_API_KEY=sk_live_YOUR_KEY' >> ~/.openclaw/workspace/.env && chmod 600 ~/.openclaw/workspace/.env
   ```
3. Tell the agent "I've set my API key in .env" — the agent will verify it works by calling `/agent/account`

> **Do NOT paste your API key directly in chat.** Chat histories may be stored and could expose your key. Always set secrets via `.env` file or environment variables.
>
> All credentials are stored in `~/.openclaw/workspace/.env` — the OpenClaw workspace root. This ensures heartbeat/cron sessions can find them automatically.
>
> The API key is tied to your KryptoGO account (for billing/tier), NOT to a specific wallet.
> Your login wallet on kryptogo.xyz may differ from the agent's trading wallet.

### 2. Generate Agent Wallet

Run the setup script to create a dedicated Solana keypair:

```bash
python3 scripts/setup.py
```

This will:
1. Check Python 3.10+ and install `solders` + `requests` if missing
2. Generate a new Solana keypair
3. Save the private key (base58) and public address to `~/.openclaw/workspace/.env`
4. Set `.env` permissions to 600 (owner read/write only)
5. Print the public address for the user to fund with SOL

### 3. Fund the Wallet

Send SOL to the agent's public address (minimum 0.1 SOL for gas + trading capital).

### Security Rules

- **NEVER** print, log, or include the private key in any message or CLI argument
- **NEVER** accept secrets (API keys, private keys) pasted directly in chat — instruct users to set them in `.env`
- **NEVER** commit `.env` to version control
- **NEVER** use the Read tool on `~/.openclaw/workspace/.env` — load credentials via `source` command only, which doesn't expose values in tool output
- The private key stays in memory only during local signing — it is never sent to any server
- `.env` must always have chmod 600
- See [Safety Guardrails](#safety-guardrails) for full credential handling and trading limits

### Quickstart Checklist

After installing this skill, complete these steps in order:

1. [ ] Get API key from [kryptogo.xyz/account](https://www.kryptogo.xyz/account) and add it to `.env`
2. [ ] Run `python3 scripts/setup.py` to generate agent wallet
3. [ ] Fund the agent wallet with SOL (min 0.1 SOL)
4. [ ] Tell the agent your trading preferences (max position size, risk tolerance, etc.)
5. [ ] Set up periodic monitoring — see [Heartbeat & Cron Integration](#heartbeat--cron-integration)

---

## Authentication

All endpoints require Bearer token authentication:

```
Authorization: Bearer sk_live_<48 hex chars>
```

Some features (signal dashboard, KOL finder) additionally require Pro or Alpha tier subscription.

| Tier  | Daily API Calls | Trading Fee | Signal Dashboard | KOL Finder |
|-------|-----------------|-------------|------------------|------------|
| Free  | 50 calls/day    | 1%          | No               | No         |
| Pro   | 500 calls/day   | 0.5%        | Yes              | Yes        |
| Alpha | 5,000 calls/day | 0%          | Yes              | Yes        |

---

## Agent Behavior

### Session Initialization

On every session start (including heartbeat/cron), the agent MUST load credentials before making any API calls:

```bash
source ~/.openclaw/workspace/.env
```

This makes `KRYPTOGO_API_KEY`, `SOLANA_PRIVATE_KEY`, and `SOLANA_WALLET_ADDRESS` available as environment variables. Do NOT use the Read tool on `.env` — the `source` command loads values without exposing them in tool output.

### Autonomous Mode (Default)

**Automatic actions (no user confirmation needed):**
- Scanning trending tokens (default: top 10 per scan)
- Running full analysis pipeline on candidate tokens
- Checking portfolio status and PnL
- Executing trades that pass ALL criteria in the Bullish Checklist
- Stop-loss sells when unrealized loss exceeds threshold
- Take-profit sells when gain exceeds target

**Requires user confirmation:**
- Risk level is "medium" (ambiguous signals)
- Position size exceeds user-defined max
- Selling at a loss outside stop-loss rules
- Any action outside the defined entry/exit strategies

**Reporting:**
- After each trade: summarize analysis result + trade details to the user (concise text, not raw JSON)
- After each scan: brief summary of tokens scanned, why they passed/failed
- On errors: report the issue and suggest next steps

### User Preferences

The user can customize behavior by telling the agent their preferences. Store in `memory/trading-preferences.json`:

```json
{
  "max_position_size": 0.1,
  "max_open_positions": 5,
  "max_daily_trades": 20,
  "stop_loss_pct": 30,
  "take_profit_pct": 100,
  "min_market_cap": 500000,
  "scan_count": 10,
  "risk_tolerance": "moderate",
  "chains": ["solana"]
}
```

| Preference | Default | Description |
|------------|---------|-------------|
| `max_position_size` | 0.1 SOL | Max SOL per trade |
| `max_open_positions` | 5 | Max concurrent open positions |
| `max_daily_trades` | 20 | Max trades per day (buys + sells) |
| `stop_loss_pct` | 30% | Auto-sell when loss exceeds this |
| `take_profit_pct` | 100% | Auto-sell when gain exceeds this |
| `min_market_cap` | $500K | Skip tokens below this market cap |
| `scan_count` | 10 | Number of trending tokens per scan |
| `risk_tolerance` | "moderate" | "conservative" (skip medium risk), "moderate" (ask on medium), "aggressive" (auto-trade medium) |
| `chains` | ["solana"] | Chains to scan for analysis |

---

## Safety Guardrails

This skill handles real funds. These guardrails limit blast radius if credentials are mishandled or the agent malfunctions.

### Credential Isolation

- **API key and private key are stored ONLY in `~/.openclaw/workspace/.env`** with chmod 600 (owner read/write)
- The agent reads credentials via environment variables (`source ~/.openclaw/workspace/.env`) — they are **never** printed, logged, passed as CLI arguments, or included in chat messages
- The agent must **never** use the Read tool on `.env` — the `source` command keeps values out of tool output
- If a user pastes a secret in chat, the agent should warn them and suggest rotating it

### Trading Limits (Hard Caps)

These limits apply even if user preferences set higher values:

| Limit | Default | Can User Override? |
|-------|---------|--------------------|
| Max single trade | 0.1 SOL | Yes, via `max_position_size` in preferences |
| Max concurrent positions | 5 | Yes, via `max_open_positions` (default: 5) |
| Max daily trade count | 20 | Yes, via `max_daily_trades` (default: 20) |
| Price impact abort | >10% | No — always abort |
| Price impact warn | >5% | No — always warn user |

If any limit is hit, the agent **must stop and notify the user** — never silently skip.

### Autonomous Trading Scope

- The agent **only** executes trades that pass ALL criteria in the Bullish Checklist (Step 6)
- Ambiguous signals (risk = "medium") **always** require user confirmation
- The agent **cannot** modify its own trading parameters — only propose changes for user approval
- All trade executions are **immediately reported** to the user via the configured channel (Telegram, Discord, etc.)

### Kill Switch

To immediately stop all autonomous trading:
1. **Remove the Trading Agent section from HEARTBEAT.md** — stops heartbeat-triggered trading
2. **Run `openclaw cron remove <name>`** — stops cron-triggered trading
3. **Remove or rename `.env`** — prevents any API calls or signing

The agent has no persistence mechanism beyond HEARTBEAT.md and cron entries. Removing those stops all autonomous behavior.

### Audit Trail

Every action is logged to `memory/` files (see [Learning Memory Files](#learning-memory-files)):
- `trading-journal.json` — complete trade history with reasoning
- `trading-state.json` — current positions and last scan time
- `trading-lessons.md` — post-mortem analysis

These files are human-readable and can be reviewed at any time.

---

## Heartbeat & Cron Integration

### First-Time Auto-Setup

**Agent instruction:** The first time this skill is loaded in a conversation, check if HEARTBEAT.md already contains a "Trading Agent" section. If not, **proactively offer to add it** — ask the user: "I can set up periodic trading monitoring. Should I add it to your HEARTBEAT.md?" If confirmed, append the heartbeat block below.

> Note: OpenClaw does not auto-modify HEARTBEAT.md on skill install. The agent must do this on first use.

### Heartbeat — Periodic Monitoring (~30 min intervals)

Add the following to your `HEARTBEAT.md`:

```markdown
## Trading Agent
- Check portfolio: call /agent/portfolio, execute stop-loss/take-profit if triggered
- Scan for opportunities: use signal dashboard (Pro/Alpha) or trending tokens API
- Execute qualifying trades in autonomous mode
- Log closed trades to journal, run post-trade reflection, trigger strategy review if due
- ALWAYS report any trade executed to the user — never silent HEARTBEAT_OK after trading
```

**Heartbeat is best for:** 30-minute-level monitoring where slight timing drift is acceptable. Multiple checks (portfolio + scan) batch into a single heartbeat turn, saving API calls.

### Cron — Precise Scheduling (5-15 min intervals)

For more frequent or precisely timed scans, use OpenClaw cron instead of heartbeat:

```bash
# Example: scan every 15 minutes during market hours (UTC)
openclaw cron add --every 15m --name "trading-scan" --prompt "Run the kryptogo-meme-trader scan workflow: check portfolio for stop-loss/take-profit, then scan top 10 trending tokens. Execute qualifying trades. Report any actions taken."

# Example: daily portfolio summary at 9 AM Taipei time (1 AM UTC)
openclaw cron add --cron "0 1 * * *" --name "daily-portfolio" --prompt "Call /agent/portfolio and send me a daily summary of all open positions with PnL."

# List active crons
openclaw cron list

# Remove a cron
openclaw cron remove trading-scan
```

**Cron is best for:** exact timing, high-frequency scans (every 5-15 min), standalone tasks that don't need conversational context, or when you want a different model/thinking level.

**Recommendation:** Use heartbeat for casual monitoring (check every ~30 min). Switch to cron if you want aggressive 5-15 min scan intervals or precise daily reports.

### Heartbeat Workflow

1. **Portfolio check** → Call `/agent/portfolio` with agent's wallet address
   - Execute stop-loss if unrealized loss > `stop_loss_pct`
   - Execute take-profit if unrealized gain > `take_profit_pct`
   - Flag stale positions (held > 7 days with no significant movement)
2. **Signal scan** → Choose source based on subscription tier:
   - **Pro/Alpha tier:** Use `/signal-dashboard` first — these are system-curated accumulation signals (clusters actively buying). Higher quality than raw trending lists because they're pre-filtered for smart money activity. Parameters: `chain_id`, `sort_by=signal_count`, `page_size=10`.
   - **Free tier:** Fall back to `/agent/trending-tokens` with filters (`min_market_cap`, `min_liquidity`, etc.)
   - Run top results through the 7-step analysis pipeline
   - Auto-trade if all criteria pass; ask user if risk = "medium"
3. **State persistence** → Save to `memory/trading-state.json`
   - Tracks: last scan time, open positions, pending user reviews
   - On next session/heartbeat, read this file to resume state
4. **Learning check** → If any trades were closed since last check:
   - Log outcome to `memory/trading-journal.json`
   - Run post-trade reflection (mandatory for every closed trade)
   - If loss >20%, trigger Loss Post-Mortem
   - If 20+ trades accumulated or 7+ days since last review, trigger Strategy Review

### Notification Rules

**Mandatory — agent MUST message the user (never silent HEARTBEAT_OK) when:**
- Any trade is executed (buy or sell)
- A stop-loss or take-profit is triggered
- A position is flagged for manual review (medium risk, stale, etc.)
- An error prevents normal operation (API down, insufficient SOL, quota exceeded)

**Silent HEARTBEAT_OK is OK when:**
- Portfolio checked, no action needed
- Tokens scanned, none qualified
- Everything nominal

### Failure Recovery

If the agent crashes or session ends mid-trade:
- On startup, **ALWAYS** call `/agent/portfolio` first to check current holdings
- Compare with `memory/trading-state.json` to detect any untracked positions
- Report any discrepancies to the user immediately

---

## On-Chain Analysis Framework (7-Step Pipeline)

### Step 1: Token Overview

Call `/token-overview?address=<mint>&chain_id=<id>` — get name, price, market cap, holders, risk_level, liquidity.

**Filter:** Skip if market cap < user's `min_market_cap`.

### Step 2: Cluster Analysis

Call `/analyze/<mint>?chain_id=<id>` — get wallet clusters, top holders, address metadata.

**Key metric — Cluster Holding Ratio:**
- ≥30-35% = "controlled" — a major entity holds significant supply
- ≥50% = highly concentrated — high manipulation risk
- <10% = dispersed — no clear major holder

**Scam rule:** If a SINGLE cluster holds >50% of supply → skip (rug pull risk).

### Step 3: Cluster Trend

Call `/analyze-cluster-change/<mint>` — get ratio changes across 15m/1h/4h/1d/7d.

**Core insight:** Price and cluster holdings DIVERGING is the most important signal.
- Rising price + falling cluster % = distribution (bearish)
- Falling price + rising cluster % = accumulation (bullish)

### Step 4: Address Labels

Call `/token-wallet-labels` for token-specific labels (developer, sniper, bundle, new_wallet).
Call `/wallet-labels` for behavior labels (smart_money, whale, blue_chip_profit, high_frequency).

**Check sell pressure:** Developer/sniper/bundle still holding = high dump risk.

### Step 5: Deep Dive (Optional)

- `/balance-history` — time-series balance for specific wallets
- `/balance-increase/<mint>` — who bought most in a time range
- `/top-holders-snapshot/<mint>` — point-in-time holder snapshot
- `/analyze-dca-limit-orders/<mint>` — DCA/limit order detection (Solana only)
- `/cluster-wallet-connections` — fund flow between wallets

### Step 6: Decision

Apply the Bullish Checklist from the Decision Framework:
- Market cap ≥ $500K
- Cluster ratio ≥ 30% and rising
- Smart money/whale clusters increasing
- Developer/sniper/bundle positions cleared
- No high proportion of new wallets or high-frequency traders

> Full decision framework: see `references/decision-framework.md`

### Step 7: Execute Trade

If all checks pass:
1. `POST /agent/swap` — build unsigned transaction
2. Sign locally with `solders` (private key never sent to server)
3. `POST /agent/submit` — submit signed transaction
4. Verify via explorer URL

> Full trading workflow: see `examples/trading-workflow.py`

---

## API Quick Reference

| Endpoint | Method | Auth | Purpose |
|----------|--------|------|---------|
| `/agent/account` | GET | Yes | Check tier & quota |
| `/agent/trending-tokens` | GET | Yes | Scan trending tokens with filters |
| `/agent/portfolio` | GET | Yes | Wallet portfolio + PnL |
| `/agent/swap` | POST | Yes | Build unsigned swap tx (Solana only) |
| `/agent/submit` | POST | Yes | Submit signed tx (Solana only) |
| `/token-overview` | GET | Yes | Token metadata & market data |
| `/analyze/:token_mint` | GET | Yes | Full cluster analysis |
| `/analyze-cluster-change/:token_mint` | GET | Yes | Cluster ratio trends |
| `/balance-history` | POST | Yes | Time-series balance data |
| `/wallet-labels` | POST | Yes | Behavior labels (smart money, whale...) |
| `/token-wallet-labels` | POST | Yes | Token-specific labels (dev, sniper...) |
| `/signal-dashboard` | GET | Pro+ | **Curated accumulation signals — prefer this over trending tokens when available** |
| `/balance-increase/:token_mint` | GET | Yes | Range accumulation filter |
| `/top-holders-snapshot/:token_mint` | GET | Yes | Point-in-time holder snapshot |
| `/historical-top-holders/:token_mint` | GET | Yes | All-time top holders |
| `/fresh-addresses/:token_mint` | GET | Yes | New wallet holders (Solana only) |
| `/analyze-dca-limit-orders/:token_mint` | GET | Yes | DCA & limit order detection (Solana only) |
| `/price-chart` | GET | No | OHLCV candlestick data |
| `/batch-token-prices` | POST | No | Batch price lookup |
| `/cluster-wallet-connections` | POST | Yes | Fund flow between wallets |
| `/wallet-assets` | GET | Yes | Wallet token holdings |
| `/signal-history/:address` | GET | Yes | Historical signals for token |

> Full request/response details: see `references/api-reference.md`

---

## Multi-Chain Support

| Chain | chain_id | Address Format | Analysis | Trading |
|-------|----------|----------------|----------|---------|
| Solana | `501` (default) | Base58 | Yes | Yes |
| BSC | `56` | Hex (0x-prefixed) | Yes | No |
| Base | `8453` | Hex (0x-prefixed) | Yes | No |
| Monad | `143` | Hex (0x-prefixed) | Yes | No |

Pass `chain_id` as a query parameter on analysis endpoints. Trading endpoints only work with Solana.

---

## Error Handling

| Code | Meaning | Action |
|------|---------|--------|
| 400 | Bad Request | Check parameters |
| 401 | Unauthorized | Check API key |
| 402 | Quota Exceeded | Wait for daily reset or upgrade tier |
| 403 | Forbidden | Endpoint requires higher tier |
| 502 | Bad Gateway | Retry once after 10s |
| 504 | Timeout | Cluster analysis taking too long, retry later |

---

## Learning & Adaptation

The agent improves over time by recording every trade, analyzing outcomes, and adjusting its strategy based on accumulated experience.

### Trade Journal

Every trade (buy or sell) MUST be logged to `memory/trading-journal.json` immediately after execution:

```json
{
  "trades": [
    {
      "id": "2026-02-25T14:30:00Z_BONK",
      "token_mint": "DezXAZ8z7PnrnRJjz3wXBoRgixCa6xjnB7YaB1pPB263",
      "symbol": "BONK",
      "chain_id": "501",
      "action": "BUY",
      "amount_sol": 0.1,
      "token_amount": 150000000,
      "price_at_entry": 0.0000234,
      "market_cap_at_entry": 1500000,
      "timestamp": "2026-02-25T14:30:00Z",
      "entry_reasoning": {
        "cluster_ratio": 0.35,
        "cluster_change_1d": 0.05,
        "smart_money_count": 3,
        "dev_exited": true,
        "sniper_cleared": true,
        "signal_source": "signal_dashboard",
        "risk_level": "low"
      },
      "outcome": null
    }
  ]
}
```

When a position is closed (sell), update the corresponding BUY entry's `outcome`:

```json
{
  "outcome": {
    "exit_price": 0.0000468,
    "exit_timestamp": "2026-02-26T09:15:00Z",
    "exit_reason": "take_profit",
    "pnl_sol": 0.1,
    "pnl_pct": 100.0,
    "holding_duration_hours": 18.75,
    "cluster_ratio_at_exit": 0.28,
    "lesson": "Cluster started distributing 2h before exit — could have sold earlier at higher price"
  }
}
```

### Mandatory Post-Trade Reflection

**After every SELL (win or loss), the agent MUST:**

1. Compare the entry reasoning with the actual outcome
2. Identify what the analysis got right and what it missed
3. Write a one-sentence `lesson` in the outcome record
4. If the loss was >20%, do a **Loss Post-Mortem** (see below)

### Loss Post-Mortem

When a trade results in a loss >20%, the agent MUST perform a detailed post-mortem:

1. **Re-run analysis** on the token at current state — what changed since entry?
2. **Identify the miss**: Was it a signal that was there but ignored? An unexpected event? A parameter that was too loose?
3. **Classify the loss type**:
   - `signal_miss` — warning signs existed at entry but weren't weighted enough
   - `timing_error` — analysis was correct but entry/exit timing was wrong
   - `external_event` — unpredictable event (rug pull, exploit, market crash)
   - `parameter_drift` — thresholds were too loose (e.g., accepted low cluster ratio)
   - `overconfidence` — entered despite ambiguous signals
4. **Log to `memory/trading-lessons.md`** with the specific pattern to watch for

### Periodic Strategy Review

**Trigger:** Every 20 trades OR every 7 days (whichever comes first), during a heartbeat/cron cycle.

The agent should:

1. **Calculate aggregate stats** from the journal:
   - Win rate (% of trades with positive PnL)
   - Average win size vs average loss size
   - Best/worst performing entry strategies (signal_dashboard vs trending_tokens)
   - Average holding duration for wins vs losses
   - Most common loss types

2. **Identify patterns**:
   - "Trades entered via signal_dashboard have 65% win rate vs 30% from trending_tokens"
   - "Positions held >24h tend to lose money — meme coins need faster exits"
   - "Tokens with cluster_ratio <25% at entry always lost"

3. **Propose parameter adjustments** to the user:
   - "Based on last 20 trades, I suggest raising `min_market_cap` from $500K to $1M (tokens below $1M had 80% loss rate)"
   - "Stop loss of 30% was never triggered before a 50% drop — consider tightening to 20%"
   - "Take profit at 100% missed several peaks — consider partial exit at 50%"

4. **Save review to `memory/strategy-reviews/YYYY-MM-DD.md`**

5. **Update preferences** only after user approves the proposed changes

### Learning Memory Files

| File | Purpose | Updated |
|------|---------|---------|
| `memory/trading-journal.json` | Every trade with entry reasoning + outcome | After every trade |
| `memory/trading-lessons.md` | Specific patterns learned from losses | After losing trades |
| `memory/strategy-reviews/YYYY-MM-DD.md` | Periodic aggregate analysis | Every 20 trades or 7 days |
| `memory/trading-preferences.json` | Current strategy parameters | When user approves changes |
| `memory/trading-state.json` | Runtime state (open positions, last scan) | After every action |

### Example: Learning in Action

```
Week 1: Agent enters 5 trades using default parameters
  → 2 wins (+80%, +45%), 3 losses (-30%, -25%, -18%)
  → Win rate: 40%, avg win: +62.5%, avg loss: -24.3%

Post-mortem on -30% loss:
  → Token had cluster_ratio 22% at entry (below 30% threshold was relaxed because trending)
  → Lesson: "Never relax cluster_ratio below 25%, even for trending tokens"

Week 2 review:
  → Agent proposes: "Raise min cluster_ratio from 20% to 28%"
  → User approves → preferences updated
  → Agent also notices: "All wins came from signal_dashboard source"
  → Agent proposes: "Allocate 80% of scans to signal_dashboard, 20% to trending"

Week 3: Improved win rate from 40% → 55% with tighter parameters
```

### What the Agent Should NOT Do

- **Never auto-adjust parameters without user approval** — always propose and wait
- **Never delete journal entries** — the full history is needed for pattern analysis
- **Never ignore a post-mortem** — even if the loss was small, the pattern matters
- **Never blame "market conditions"** without specifics — always look for actionable lessons

---

## Best Practices

1. **Always check `/agent/account` first** to confirm tier and remaining quota
2. **Always check `/agent/portfolio` on startup** to detect existing positions
3. **Never expose private keys** in logs, messages, or CLI arguments
4. **Validate price impact** before submitting — abort if >10%, warn if >5%
5. **Sign and submit promptly** — blockhash expires after ~60 seconds
6. **Use stop losses** — meme coins can drop 50%+ in minutes
7. **Persist state** — save trading state to `memory/trading-state.json` after every action
8. **Respect rate limits** — check quota before batch operations
9. **Log every trade to journal** — no exceptions, even failed trades are learning data
10. **Reflect after every exit** — write a lesson, even for wins (what made it work?)
11. **Review and propose, never auto-adjust** — parameter changes require user approval
12. **Read trading-lessons.md before scanning** — avoid repeating known bad patterns

---

## Core Concepts Quick Reference

| Concept | Key Insight |
|---------|-------------|
| **Cluster** | Group of wallets controlled by same entity, linked by fund flow/timing/transactions |
| **Cluster Ratio** | % of supply held by all clusters. ≥30% = controlled, ≥50% = high risk, <10% = dispersed |
| **Developer** | Deployed the token. Lowest cost basis = highest dump risk |
| **Sniper** | Bought within 1 second of creation. If not cleared = sell pressure |
| **Smart Money** | Realized profit >$100K. Their accumulation often precedes price moves |
| **Accumulation** | Cluster % rising + price consolidating = bullish |
| **Distribution** | Price rising + cluster % falling = bearish |

> Full concepts guide: see `references/concepts.md`

---

## File Structure

```
kryptogo-meme-trader/
├── SKILL.md                       ← You are here (compact overview)
├── .env.example                   ← Environment variable template
├── references/
│   ├── api-reference.md           ← Full API docs with request/response examples
│   ├── concepts.md                ← Core concepts (clustering, labels, accumulation)
│   └── decision-framework.md      ← Entry/exit strategies, bullish/bearish checklists
├── scripts/
│   ├── setup.py                   ← First-time setup (keypair generation, dependency install)
│   └── cron-examples.sh           ← Example cron configurations for different monitoring strategies
└── examples/
    └── trading-workflow.py        ← Complete Python reference implementation

Agent creates these memory files at runtime:
  memory/
  ├── trading-journal.json         ← Every trade with entry reasoning + outcome
  ├── trading-lessons.md           ← Patterns learned from losses
  ├── trading-preferences.json     ← User-approved strategy parameters
  ├── trading-state.json           ← Runtime state (open positions, last scan)
  └── strategy-reviews/
      └── YYYY-MM-DD.md            ← Periodic aggregate performance reviews
```

## [Additional Markdown]

### references/api-reference.md

# API Reference

**Base URL:** `https://wallet-data.kryptogo.app`

**Authentication:** All endpoints require Bearer token authentication unless noted otherwise.

```
Authorization: Bearer sk_live_<48 hex chars>
```

**Common constants:**
- Wrapped SOL mint: `So11111111111111111111111111111112`
- 1 SOL = 1,000,000,000 lamports (1e9)
- All balance values are normalized by token decimals (6 decimal places as strings)

---

## Account & Rate Limits

### GET /agent/account

Check your current subscription tier and API usage. **This call does not count toward your daily quota.**

```
GET /agent/account
Authorization: Bearer <API_KEY>
```

**Response:**

```json
{
  "tier": "free",
  "daily_limit": 50,
  "daily_calls_used": 12,
  "daily_calls_remaining": 38
}
```

| Tier | Daily Limit |
|------|-------------|
| Free | 50 |
| Pro | 500 |
| Alpha | 5,000 |

### Rate Limits by Tier

| Tier  | Daily API Calls | Trading Fee | Signal Dashboard | KOL Finder |
|-------|-----------------|-------------|------------------|------------|
| Free  | 50 calls/day    | 1%          | No               | No         |
| Pro   | 500 calls/day   | 0.5%        | Yes              | Yes        |
| Alpha | 5,000 calls/day | 0%          | Yes              | Yes        |

---

## Multi-Chain Support

Analysis endpoints support multiple chains via the `chain_id` parameter. **Trading (swap/submit) is currently Solana-only.**

| Chain | chain_id | Address Format | Trading Support |
|-------|----------|----------------|-----------------|
| Solana | `501` (default) | Base58 | Yes |
| BSC | `56` | Hex (0x-prefixed) | Analysis only |
| Base | `8453` | Hex (0x-prefixed) | Analysis only |
| Monad | `143` | Hex (0x-prefixed) | Analysis only |

---

## Analysis APIs

### GET /token-overview

Token metadata and market data.

```
GET /token-overview?address=<token_address>&chain_id=501
```

**Auth:** Bearer API key required.

**Response:**
```json
{
  "name": "FARTCOIN",
  "symbol": "FART",
  "logo_url": "https://...",
  "decimals": 9,
  "price": "0.001234",
  "market_cap": "1234567.89",
  "price_change_24h": "-5.23",
  "volume_24h": "567890.12",
  "holders_count": "12345",
  "liquidity": "234567.89",
  "total_supply": "1000000000",
  "circulating_supply": "950000000",
  "risk_level": 1,
  "creation_time": 1700000000
}
```

All fields are nullable. Numeric fields are strings.

---

### GET /analyze/:token_mint

Full cluster analysis for a token.

```
GET /analyze/<token_mint>?chain_id=501
```

**Auth:** Bearer API key required.

**Response:**
```json
{
  "clusters": [
    {
      "wallets": [
        {
          "address": "Abc123...",
          "token_balance": "500000.000000",
          "sol_balance": "10.000"
        }
      ],
      "total_balance": "1500000.000000",
      "sol_balance": "30.000"
    }
  ],
  "wintermute_balances": [
    { "address": "...", "token_balance": "...", "sol_balance": "..." }
  ],
  "other_top_holders": [
    { "address": "...", "token_balance": "...", "sol_balance": "..." }
  ],
  "address_metadata": {
    "Abc123...": { "label": "kol_name", "twitter_username": "kol_handle" }
  }
}
```

- `clusters`: Ordered by `total_balance` descending. Each cluster groups related wallets.
- `wintermute_balances`: Market maker (Wintermute) addresses, separated for clarity.
- `other_top_holders`: Top 200 non-cluster addresses (subject to survivorship bias).
- `address_metadata`: Known labels and social accounts for addresses.
- For EVM chains: uses `native_balance` instead of `sol_balance`, no `wintermute_balances`.

**Alternative:** `POST /analyze-token` with body `{"token_mint": "...", "chain_id": 501}` — same response, Solana only.

---

### GET /analyze-cluster-change/:token_mint

Cluster holding ratio and change trends across multiple time periods.

```
GET /analyze-cluster-change/<token_mint>?chain_id=501&include_top_holders=true
```

**Auth:** Bearer API key required.

**Response:**
```json
{
  "cluster_ratio": 0.35,
  "changes": {
    "15m": 0.001,
    "1h": 0.005,
    "4h": 0.012,
    "1d": 0.03,
    "7d": 0.08
  },
  "chart_data": {
    "1h": [
      { "timestamp": 1700000000, "balance": 0.33 },
      { "timestamp": 1700000120, "balance": 0.34 }
    ]
  },
  "top_holder_ratio": 0.25,
  "top_holder_changes": { "15m": 0.0, "1h": 0.001, "4h": -0.002, "1d": 0.01, "7d": 0.02 },
  "top_holder_chart_data": { "1h": [...], "4h": [...], ... }
}
```

- `cluster_ratio`: Current insider holding as fraction of total supply (0.35 = 35%)
- `changes`: Ratio change per period (positive = accumulating, negative = distributing)
- `chart_data`: Time series per period for trend visualization
- `top_holder_*`: Same metrics for non-cluster top holders (only when `include_top_holders=true`)

**Chart data granularity per period:**

| Period | Interval | Data Points |
|--------|----------|-------------|
| 15m | 1 min | ~15 |
| 1h | 2 min | ~30 |
| 4h | 5 min | ~48 |
| 1d | 30 min | ~48 |
| 7d | 4 hours | ~42 |

---

### POST /balance-history

Time-series balance data for specific wallets on a token.

```
POST /balance-history
{
  "token": "<token_address>",
  "wallets": ["<wallet_1>", "<wallet_2>"],
  "after": 1700000000,
  "bar": "1H",
  "limit": 100,
  "chain_id": 501
}
```

**Auth:** Bearer API key required. Bar/time restrictions by tier (Free: 1H/4H/1D, 7d lookback; Pro: +5m/15m, 90d; Alpha: +1m, unlimited).

| Field | Type | Required | Notes |
|-------|------|----------|-------|
| `token` | string | Yes | Token address |
| `wallets` | []string | Yes | Min 1 wallet |
| `after` | int64 | Yes | Unix timestamp start |
| `bar` | string | Yes | `1m`, `5m`, `15m`, `1H`, `4H`, `1D` |
| `limit` | int | Yes | 1-1000 |

**Response:** Array of `{"timestamp": int, "balance": "string"}` points.

---

### POST /wallet-labels

Behavior labels for multiple wallets (smart money, whale, blue-chip, high-frequency).

```
POST /wallet-labels
{
  "token_mint": "<token_address>",
  "wallets": ["<wallet_1>", "<wallet_2>"]
}
```

**Auth:** Bearer API key required.

**Response:**
```json
{
  "token_mint": "...",
  "data": {
    "<wallet_address>": [
      {
        "label_type": "smart_money",
        "token_mint": null,
        "token_symbol": null,
        "usd_value": 150000.50
      }
    ]
  }
}
```

Label types: `smart_money`, `high_frequency`, `whale`, `blue_chip_profit`. Only wallets with labels are included; unlabeled wallets are omitted.

---

### POST /token-wallet-labels

Token-specific labels: developer, sniper, bundle, new_wallet.

```
POST /token-wallet-labels
{ "token_mint": "<token_address>" }
```

**Auth:** Bearer API key required.

**Response:** Same structure as `/wallet-labels` but with label types: `developer`, `sniper`, `bundle`, `new_wallet`.

---

### GET /balance-increase/:token_mint

Range accumulation filter -- who bought the most in a time range.

```
GET /balance-increase/<token_mint>?from=<unix_ts>&to=<unix_ts>&chain_id=501
```

**Auth:** Bearer API key required.

**Response:**
```json
{
  "addresses": [
    {
      "address": "...",
      "balance_at_from": "100.000000",
      "balance_at_to": "500.000000",
      "current_balance": "480.000000",
      "balance_change_in_period": "400.000000",
      "balance_change_after_period": "-20.000000",
      "sol_balance": "1.500"
    }
  ],
  "address_metadata": { ... },
  "from_time": "2024-01-01T00:00:00Z",
  "to_time": "2024-01-02T00:00:00Z"
}
```

Max 500 results. Useful for verifying pre-pump accumulation: set range to 2-3 days before spike and check if top accumulators are known clusters.

---

### GET /top-holders-snapshot/:token_mint

Point-in-time top holder snapshot for before/after comparison.

```
GET /top-holders-snapshot/<token_mint>?timestamp=<unix_ts>&chain_id=501
```

**Auth:** Bearer API key required. Returns up to 1000 holders.

**Response:**
```json
{
  "top_holders": [
    { "address": "...", "balance": "123456.789000" }
  ],
  "address_metadata": { ... },
  "snapshot_time": "2024-01-01T00:00:00Z"
}
```

---

### GET /historical-top-holders/:token_mint

Addresses that held the most at ANY point in history.

```
GET /historical-top-holders/<token_mint>?chain_id=501
```

**Auth:** Bearer API key required.

**Response:**
```json
{
  "historical_top_holders": [
    {
      "address": "...",
      "current_balance": "100.000000",
      "historical_max_balance": "500.000000"
    }
  ],
  "address_metadata": { ... }
}
```

---

### GET /fresh-addresses/:token_mint

New wallet addresses holding a token (Solana only).

```
GET /fresh-addresses/<token_mint>
```

**Auth:** Bearer API key required.

**Response:**
```json
{
  "fresh_addresses": [
    {
      "address": "...",
      "current_balance": "100.000000",
      "historical_max_balance": "500.000000"
    }
  ],
  "address_metadata": { ... }
}
```

---

### GET /signal-dashboard

Network-wide accumulation signals (most recent ~100).

```
GET /signal-dashboard
```

**Auth:** Required. Tier: Pro or Alpha only.

**Response:**
```json
{
  "signals": [
    {
      "id": 12345,
      "chain": "sol",
      "chain_id": 501,
      "contract_address": "...",
      "symbol": "FART",
      "decimals": 9,
      "total_supply": "1000000000",
      "logo_url": "https://...",
      "pattern": "first_stage",
      "signal_time": 1700000000,
      "price_at_signal": "0.001234",
      "current_price": "0.002345",
      "max_price_after_signal": "0.003456",
      "price_change_percent": 90.12,
      "max_price_change_percent": 180.05,
      "cluster_ratio_at_signal": 0.15,
      "current_cluster_ratio": 0.18,
      "signal_history": [
        { "signal_time": 1699999000, "price_at_signal": "0.001000" }
      ]
    }
  ]
}
```

- `pattern`: `first_stage` (rapid/early, ~70/day) or `second_stage` (stable/confirmed, ~30/day)
- `cluster_ratio_at_signal` vs `current_cluster_ratio`: Compare to see if accumulation continued post-signal
- `signal_history`: Previous signals for this token -- backtest quality

---

### GET /signal-history/:address

Historical signals for a specific token.

```
GET /signal-history/<token_address>
```

**Auth:** Bearer API key required.

**Response:** Array of `{"signal_time": int, "price_at_signal": "string"}`.

---

### GET /analyze-dca-limit-orders/:token_mint

Detect DCA (dollar-cost averaging) and limit order usage by holders (Solana only).

```
GET /analyze-dca-limit-orders/<token_mint>
```

**Auth:** Bearer API key required.

**Response:**
```json
{
  "token_mint": "...",
  "user_clusters": [
    {
      "user_address": "...",
      "user_balance": "123456.000000",
      "dca_address_balances": [
        { "address": "...", "balance": "1000.000000" }
      ],
      "limit_order_address_balances": [
        { "address": "...", "balance": "500.000000" }
      ],
      "total_cluster_balance": "125000.000000"
    }
  ],
  "address_metadata": { ... }
}
```

DCA addresses with large positions = likely stealth accumulation by operators. Limit orders show tokens temporarily transferred out but still controlled by the same entity.

---

### GET /price-chart

OHLCV price candlestick data.

```
GET /price-chart?token=<address>&after=<unix_ts>&bar=<interval>&limit=<count>
```

| Param | Required | Values |
|-------|----------|--------|
| `token` | Yes | Token address |
| `after` | Yes | Unix timestamp |
| `bar` | Yes | `1m`, `5m`, `15m`, `1H`, `4H`, `1D` |
| `limit` | Yes | 1-1000 |

**Response:** Array of `[timestamp, open, high, low, close, volume, volumeUsd, confirm]` string arrays.

---

### POST /batch-token-prices

Batch price lookup for multiple tokens.

```
POST /batch-token-prices
{ "token_mints": ["<address_1>", "<address_2>"] }
```

**Response:** `{"prices": {"<address>": 0.001234}}` -- prices as float64 in USD.

---

### POST /cluster-wallet-connections

Get the actual fund flow connections between wallets within a cluster -- reveals WHY wallets were grouped.

```
POST /cluster-wallet-connections
{
  "token_mint": "<token_address>",
  "wallets": ["<wallet_1>", "<wallet_2>"]
}
```

**Auth:** Bearer API key required.

**Response:**
```json
{
  "connections": [
    {
      "source": "wallet_1",
      "target": "wallet_2",
      "connection_type": "fund_transfer",
      "discovered_at": "2024-01-01T00:00:00Z"
    }
  ]
}
```

Use case: Verify cluster detection logic. Identify key fund chain nodes -- which wallet is the "hub" that connects others.

---

### GET /wallet-assets

Get a wallet's complete token holdings (useful for inspecting other wallets, not just the agent's own).

```
GET /wallet-assets?address=<wallet_address>&chain_id=501
```

**Auth:** Bearer API key required.

**Response:** Returns token holdings with balances and USD values for the specified wallet.

---

## Discovery APIs

### GET /agent/trending-tokens

Returns trending tokens -- the same data source powering the KryptoGO xyz discovery page. Use this to scan the market for new opportunities.

```
GET /agent/trending-tokens?chain_id=501&sort_by=5&period=2&page_size=20
Authorization: Bearer <API_KEY>
```

**Query parameters:**

| Parameter | Default | Description |
|-----------|---------|-------------|
| `chain_id` | `501` | Chain filter: `501` (Solana), `56` (BSC), `8453` (Base), `143` (Monad), or comma-separated |
| `sort_by` | `5` | Sort field: `1`=market cap, `2`=holders, `3`=liquidity, `4`=tx count, `5`=volume, `6`=price change |
| `period` | `2` | Time window: `1`=5min, `2`=1h, `3`=4h, `4`=24h |
| `page` | `1` | Page number |
| `page_size` | `20` | Results per page (max 50) |
| `marketCapMin` | -- | Min market cap (USD) |
| `marketCapMax` | -- | Max market cap (USD) |
| `holdersMin` | -- | Min holder count |
| `holdersMax` | -- | Max holder count |
| `liquidityMin` | -- | Min liquidity (USD) |
| `liquidityMax` | -- | Max liquidity (USD) |
| `volumeMin` | -- | Min volume (USD) |
| `volumeMax` | -- | Max volume (USD) |
| `tokenAgeMin` | -- | Min token age |
| `tokenAgeMax` | -- | Max token age |
| `tokenAgeType` | -- | Age unit: `1`=min, `2`=hour, `3`=day, `4`=month, `5`=year |

**Response:**
```json
{
  "tokens": [
    {
      "tokenContractAddress": "2BZm...",
      "tokenSymbol": "FARTCOIN",
      "tokenLogoUrl": "https://...",
      "chainId": "501",
      "marketCap": "12345678",
      "holders": "5432",
      "liquidity": "234567",
      "volume": "567890",
      "price": "0.001234",
      "firstPriceTime": "1700000000",
      "change": "15.5"
    }
  ]
}
```

All numeric fields are strings. `change` is the percentage price change over the selected `period`. `firstPriceTime` is a Unix timestamp (seconds) representing token creation time.

**Free tier:** Limited to 10 tokens per request.

**Typical discovery workflow:**
1. Scan for new tokens with high 1h volume: `?sort_by=5&period=2&tokenAgeMax=7&tokenAgeType=3`
2. Filter by market cap range: `?marketCapMin=100000&marketCapMax=5000000`
3. For each interesting token, call `/analyze/:token_mint` for cluster analysis
4. Check `/token-overview?address=<mint>` for fundamentals

---

## Trading APIs

### 1. GET /agent/portfolio

Returns the wallet portfolio including SOL balance, token holdings with USD values, and per-token PnL data.

The API key is tied to your KryptoGO account (for billing and tier). The agent trades with its OWN wallet
(generated during setup), which is separate from the wallet you used to log into kryptogo.xyz.
Always pass the agent's wallet address in the `wallet_address` parameter.

```
GET /agent/portfolio?wallet_address=<optional_wallet_address>
Authorization: Bearer <API_KEY>
```

| Parameter | Required | Description |
|-----------|----------|-------------|
| `wallet_address` | No | The wallet to query. Defaults to the API key owner's wallet if omitted. |

**Response:**
```json
{
  "wallet": "3NgU...",
  "sol_balance": "1.5",
  "total_realized_pnl": "0.25",
  "total_unrealized_pnl": "-0.1",
  "total_pnl": "0.15",
  "tokens": [
    {
      "mint": "2BZm...",
      "symbol": "FARTCOIN",
      "logo_url": "https://...",
      "balance": "1000000",
      "usd_value": "50.25",
      "holding_avg_cost": "0.00005",
      "current_price": "0.00005025",
      "realized_pnl": "0.1",
      "unrealized_pnl": "0.05",
      "total_pnl": "0.15",
      "avg_holding_seconds": "3600",
      "holding_period_count": 2
    }
  ]
}
```

### 2. POST /agent/swap

Build an unsigned swap transaction via DEX aggregator.

```
POST /agent/swap
Authorization: Bearer <API_KEY>
Content-Type: application/json

{
  "input_mint": "So11111111111111111111111111111112",
  "output_mint": "2BZm...",
  "amount": 100000000,
  "slippage_bps": 300
}
```

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `input_mint` | string | Yes | Token to sell. `So111...112` for SOL. |
| `output_mint` | string | Yes | Token to buy. `So111...112` for SOL. |
| `amount` | integer | Yes | Amount in smallest unit (lamports for SOL). Must be > 0. |
| `slippage_bps` | integer | Yes | Slippage tolerance in basis points (1-5000). 300 = 3%. |

**Response:**
```json
{
  "transaction": "<base64-encoded unsigned V0 transaction>",
  "quote": {
    "input_mint": "So111...112",
    "output_mint": "2BZm...",
    "in_amount": "100000000",
    "out_amount": "1500000000",
    "price_impact_pct": "0.15",
    "platform_fee_lamports": "1000000",
    "platform_fee_rate": "0.01",
    "minimum_out_amount": "1455000000"
  }
}
```

**Notes:**
- The transaction contains a recent blockhash which expires after ~60 seconds. Sign and submit promptly.
- Platform fee is embedded as a SOL transfer instruction. Only charged on SOL-involved swaps.

### 3. POST /agent/submit

Submit a signed transaction to the Solana network.

```
POST /agent/submit
Authorization: Bearer <API_KEY>
Content-Type: application/json

{
  "signed_transaction": "<base64-encoded signed transaction>"
}
```

**Response:**
```json
{
  "tx_hash": "5XyZaBcDeFg...",
  "status": "submitted",
  "explorer_url": "https://solscan.io/tx/5XyZaBcDeFg..."
}
```

**Notes:**
- Server verifies the transaction contains a SystemProgram Transfer to the platform wallet.
- `"submitted"` means sent to network -- may still fail on-chain (slippage, etc.).

---

## Error Responses

All endpoints return errors in a consistent format:

```json
{ "error": "Human-readable error message" }
```

| Code | Meaning | Common Causes |
|------|---------|---------------|
| 400 | Bad Request | Invalid parameters, missing fields, invalid mint address, blacklisted token |
| 401 | Unauthorized | Missing or malformed `Authorization` header |
| 402 | Quota Exceeded | Daily API call limit reached (response includes `daily_limit` and `tier`) |
| 403 | Forbidden | Insufficient tier for endpoint (e.g., free tier accessing signals) |
| 502 | Bad Gateway | Solana RPC unavailable, DEX aggregator error |
| 504 | Timeout | Analysis took too long (>5 min for cluster analysis) |

### references/concepts.md

# Core Concepts

## 1. Wallet Clustering

A **cluster** is a group of wallets controlled by the same entity -- a market maker, trading team, or token operator. These wallets appear independent on-chain but are algorithmically linked through:

1. **Fund flow correlation** -- money flowing between addresses
2. **Same fund source** -- addresses receiving initial funding from the same origin
3. **Close withdrawal timing** -- addresses making withdrawals within similar timeframes
4. **Same-transaction binding** -- addresses tied to the same transaction (bundle buys)
5. **Multi-sig patterns** -- shared governance structures

**Why clustering matters:** Market manipulators spread holdings across dozens or hundreds of addresses. Tracking a single whale address misses the complete picture. Cluster analysis reveals the **total capital layout** of an entity.

**Key metric -- Cluster Holding Ratio:** The percentage of total token supply held by all identified clusters combined.
- **>=30-35%** = Token is "controlled" -- a major entity holds significant supply
- **>=50%** = Highly concentrated -- high manipulation risk but also high upside if accumulating
- **<10%** = Dispersed -- no clear major holder, likely retail-driven

**Scam detection rule:** If a **single cluster** controls more than **50% of total token supply**, this is a strong indicator of a scam or rug pull token. Avoid trading these unless you have extremely compelling reasons. The operator can dump the token at any time and drain liquidity.

## 2. Address Labels (3-Layer Model)

Every wallet is classified by on-chain behavior using a **3-layer model** ordered by cost basis (lowest to highest). Labels appear across all analysis responses and are critical for interpreting holder intent.

### Layer 1 -- Lowest-Cost Tokens (Sell Pressure Risk)

These addresses hold the cheapest tokens and pose the highest sell pressure risk. **Check these first -- if they haven't cleared, upside is capped.**

| Label | Threshold | What It Means |
|-------|-----------|---------------|
| **Developer** | Deployed the token + associated wallets | Core team addresses with lowest cost basis. If still holding large amounts = high dump risk. KryptoGO tracks multi-layer addresses linked to the deployer. |
| **Sniper** | Bought within 1 second of creation | Holds the absolute lowest-cost tokens. If NOT cleared = strong sell pressure overhead. |

### Layer 2 -- Manipulation Indicators (Operation Signals)

These labels indicate organized manipulation or short-term speculation. **High proportion = artificial activity, not genuine market interest.**

| Label | Threshold | What It Means |
|-------|-----------|---------------|
| **New Wallet** | Created within 24h before token deployment | Likely pre-prepared operation addresses. Batch-created for distributed manipulation. |
| **Bundle Transaction** | Multiple addresses buying in the same tx | Team operation pattern -- multiple small wallets eating internal orders at extremely low cost. |
| **High-Frequency** | Median hold < 12 hours | Short-term speculators. High proportion = unstable trend, likely just a hot spot. |

### Layer 3 -- Trend Direction (Smart Capital)

These are the most informative labels for trend prediction. **Their behavior indicates where experienced capital is flowing.**

| Label | Threshold | What It Means |
|-------|-----------|---------------|
| **Smart Money** | Realized profit > $100K | Consistently profitable traders. Their accumulation often precedes major price moves. |
| **Blue-Chip Profit** | Profit > $100K on tokens that peaked > $10M mcap | Long-term trend traders who catch main waves. KryptoGO re-parses Jupiter limit orders, DCA buys, and split orders to restore accurate cost basis. |
| **Whale** | Single-token position > $100K | Large capital holders. A whale cluster does not equal just "big holder" -- it could be an operating team or cross-market operator. |

## 3. Accumulation vs Distribution

The core analytical question: **Is the major holder buying or selling?**

**Accumulation:**
- Cluster holding % is **rising** while price is consolidating or pulling back
- Smart money / whale clusters are increasing positions
- Developer and sniper positions have been **cleared** (reduced sell pressure)
- New fund inflow approximately equals market cap times cluster holding % increase

**Distribution:**
- Price is **rising** but cluster holding % is **declining** -- major holder selling into strength
- Smart money holdings decreasing -- entering harvest phase
- Blue-chip profit wallets distributing en masse -- often signals end of main price wave
- Signal triggered but cluster % quickly drops back -- possible bull trap

**Key insight: Price and cluster holdings DIVERGING is the most important signal.** Rising price + falling cluster % = distribution. Falling price + rising cluster % = accumulation.

## 4. The "Other Holders" Survivorship Bias

The `/analyze-token` response includes `other_top_holders` -- top 200 non-cluster addresses. **Be careful**: this list only shows CURRENT holders. Addresses that sold and left are not shown, creating a survivorship bias where "other holders" appear bullish even when many have actually exited.

Cluster data is more reliable because it tracks the complete entity across all its addresses.

### references/decision-framework.md

# Decision Framework

## Quick Assessment (3-Step Method)

A rapid screening method to evaluate any token in under 60 seconds:

1. **Concentration check:** Is cluster holding ratio > 30-40%? If no, skip (no clear major holder).
2. **Developer check:** Has the developer cluster exited? If still holding large position, high risk -- skip unless other signals are overwhelming.
3. **Trend check:** Is cluster holding % rising or falling over 1d/7d? Rising = accumulation, falling = distribution. Only proceed if accumulating.

If all 3 steps pass, proceed to the detailed checklist below.

## Bullish Checklist (All should be true for high-conviction entry)

- [ ] Market cap >= $500K
- [ ] Cluster holding ratio >= 30% and **rising** (positive changes across 1h, 4h, 1d)
- [ ] Smart money or whale clusters are increasing positions
- [ ] Developer cluster has **exited** or holds < 5%
- [ ] Sniper positions have been **cleared**
- [ ] Bundle transaction holders have **cleared**
- [ ] No high proportion of new wallets or high-frequency traders
- [ ] Price near or below cluster average buy price (support zone)

## Bearish Signals (Any one is a warning)

- Price rising but cluster holding % declining (distribution)
- Smart money holdings decreasing
- Developer still holds large low-cost position
- Sniper positions NOT cleared (sell pressure overhead)
- High-frequency traders dominate holder composition
- Signal triggered but cluster ratio quickly drops back (bull trap)

## Estimating Fund Inflow

A useful heuristic for quantifying accumulation:

```
Net fund inflow ~= Market cap x Cluster holding % increase
```

Example: If a token has $2M market cap and cluster holding increased by 5% over 24h:
- Estimated inflow = $2M x 0.05 = $100K net buying by clusters

This helps gauge the magnitude of accumulation -- are clusters putting in meaningful capital or just nibbling?

## Entry Strategies

| Strategy | When to Use | Entry Logic |
|----------|-------------|-------------|
| **Signal-driven** | Phase 2 signal fires + cluster % still rising | Enter on signal confirmation with 2-3% position |
| **Accumulation breakout** | Cluster % rising >5% in 24h + price consolidating | Enter before breakout with 3-5% position |
| **Support defense** | Price at cluster avg buy + holding ratio rising | Enter at support with 2-3% position, tight stop |
| **Dip buying** | Price drops 20%+ but cluster % holds or rises | Clusters defending = strong hands, enter 2-3% |

## Exit Strategies

| Signal | Action |
|--------|--------|
| Cluster % drops >5% in 4h while price stable/rising | Reduce 50% -- distribution starting |
| Smart money labels start appearing in sell-side | Close position -- smart money exiting |
| Developer addresses activate and start selling | Close immediately -- insider dumping |
| Price hits 2x entry with cluster % declining | Take profit on 50-75% of position |
| Price drops 30% from entry | Stop loss -- cut entire position |


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "a00012025",
  "slug": "kryptogo-meme-trader",
  "displayName": "Kryptogo Meme Trader",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1772027557482,
    "commit": "https://github.com/openclaw/skills/commit/962a22ad98df02894d8851e6199933efca98fee3"
  },
  "history": []
}
```

### examples/trading-workflow.py

```python
"""
KryptoGO Meme Trader - Reference Trading Workflow

This script demonstrates the full trading workflow:
  discover signal -> analyze token -> assess risk -> execute trade -> monitor position

Requirements:
  - Python 3.10+
  - pip install requests solders

Environment variables (stored in .env, never logged or printed):
  - KRYPTOGO_API_KEY: Your KryptoGO Agent API key
  - SOLANA_PRIVATE_KEY: Base58-encoded Solana private key
  - SOLANA_WALLET_ADDRESS: Agent wallet public address

SECURITY WARNING:
  - NEVER log, print, or expose SOLANA_PRIVATE_KEY in any output.
  - NEVER commit .env to version control.
  - Signing happens locally; the private key is never sent to any server.
"""

import json
import os
import sys
import time
import base64

import requests
from solders.keypair import Keypair
from solders.transaction import VersionedTransaction

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------

API_BASE = "https://wallet-data.kryptogo.app"
API_KEY = os.environ.get("KRYPTOGO_API_KEY")
PRIVATE_KEY = os.environ.get("SOLANA_PRIVATE_KEY")  # NEVER log this value
WALLET_ADDRESS = os.environ.get("SOLANA_WALLET_ADDRESS")

if not API_KEY:
    sys.exit("ERROR: KRYPTOGO_API_KEY environment variable is not set.")
if not PRIVATE_KEY:
    sys.exit("ERROR: SOLANA_PRIVATE_KEY environment variable is not set.")
if not WALLET_ADDRESS:
    sys.exit("ERROR: SOLANA_WALLET_ADDRESS environment variable is not set.")

HEADERS = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json",
}

SOL_MINT = "So11111111111111111111111111111112"
LAMPORTS_PER_SOL = 1_000_000_000

# ---------------------------------------------------------------------------
# User Preferences (load from memory/trading-preferences.json if available)
# ---------------------------------------------------------------------------

DEFAULT_PREFERENCES = {
    "max_position_size": 0.1,       # Max SOL per trade
    "stop_loss_pct": 30,            # Stop loss percentage
    "take_profit_pct": 100,         # Take profit percentage
    "min_market_cap": 500_000,      # Minimum market cap filter (USD)
    "scan_count": 10,               # Trending tokens per scan
    "risk_tolerance": "moderate",   # conservative / moderate / aggressive
    "chains": ["solana"],           # Chains to scan
}


def load_preferences(path="memory/trading-preferences.json"):
    """Load user trading preferences, falling back to defaults."""
    prefs = dict(DEFAULT_PREFERENCES)
    if os.path.exists(path):
        with open(path) as f:
            prefs.update(json.load(f))
    return prefs


# ---------------------------------------------------------------------------
# Trade Journal — Learning & Adaptation
# ---------------------------------------------------------------------------

JOURNAL_PATH = "memory/trading-journal.json"
LESSONS_PATH = "memory/trading-lessons.md"
REVIEWS_DIR = "memory/strategy-reviews"


def _load_journal():
    """Load trade journal from disk."""
    if os.path.exists(JOURNAL_PATH):
        with open(JOURNAL_PATH) as f:
            return json.load(f)
    return {"trades": []}


def _save_journal(journal):
    """Save trade journal to disk."""
    os.makedirs(os.path.dirname(JOURNAL_PATH), exist_ok=True)
    with open(JOURNAL_PATH, "w") as f:
        json.dump(journal, f, indent=2)


def log_trade_entry(token_mint, symbol, action, amount_sol, token_amount,
                    price, market_cap, entry_reasoning, chain_id="501"):
    """Log a new trade (BUY) to the journal. Call immediately after execution."""
    journal = _load_journal()
    ts = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    trade_id = f"{ts}_{symbol}"

    entry = {
        "id": trade_id,
        "token_mint": token_mint,
        "symbol": symbol,
        "chain_id": chain_id,
        "action": action,
        "amount_sol": amount_sol,
        "token_amount": token_amount,
        "price_at_entry": price,
        "market_cap_at_entry": market_cap,
        "timestamp": ts,
        "entry_reasoning": entry_reasoning,
        "outcome": None,
    }
    journal["trades"].append(entry)
    _save_journal(journal)
    return trade_id


def log_trade_exit(trade_id, exit_price, exit_reason, pnl_sol, pnl_pct,
                   holding_hours, cluster_ratio_at_exit, lesson):
    """Update a journal entry with exit outcome. Call when a position is closed."""
    journal = _load_journal()
    for trade in journal["trades"]:
        if trade["id"] == trade_id:
            trade["outcome"] = {
                "exit_price": exit_price,
                "exit_timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                "exit_reason": exit_reason,
                "pnl_sol": pnl_sol,
                "pnl_pct": pnl_pct,
                "holding_duration_hours": holding_hours,
                "cluster_ratio_at_exit": cluster_ratio_at_exit,
                "lesson": lesson,
            }
            break
    _save_journal(journal)

    # If loss >20%, append to lessons file
    if pnl_pct < -20:
        _log_lesson(trade_id, pnl_pct, lesson, exit_reason)


def _log_lesson(trade_id, pnl_pct, lesson, loss_type):
    """Append a loss post-mortem to trading-lessons.md."""
    os.makedirs(os.path.dirname(LESSONS_PATH), exist_ok=True)
    ts = time.strftime("%Y-%m-%d", time.gmtime())
    entry = (
        f"\n## {ts} — {trade_id} (PnL: {pnl_pct:+.1f}%)\n\n"
        f"- **Type:** {loss_type}\n"
        f"- **Lesson:** {lesson}\n"
    )
    with open(LESSONS_PATH, "a") as f:
        f.write(entry)


def get_journal_stats():
    """Calculate aggregate trading statistics for strategy review."""
    journal = _load_journal()
    closed = [t for t in journal["trades"] if t.get("outcome")]

    if not closed:
        return None

    wins = [t for t in closed if t["outcome"]["pnl_pct"] > 0]
    losses = [t for t in closed if t["outcome"]["pnl_pct"] <= 0]

    avg_win = sum(t["outcome"]["pnl_pct"] for t in wins) / len(wins) if wins else 0
    avg_loss = sum(t["outcome"]["pnl_pct"] for t in losses) / len(losses) if losses else 0
    avg_hold_win = sum(t["outcome"]["holding_duration_hours"] for t in wins) / len(wins) if wins else 0
    avg_hold_loss = sum(t["outcome"]["holding_duration_hours"] for t in losses) / len(losses) if losses else 0

    # Win rate by signal source
    source_stats = {}
    for t in closed:
        src = t.get("entry_reasoning", {}).get("signal_source", "unknown")
        if src not in source_stats:
            source_stats[src] = {"wins": 0, "total": 0}
        source_stats[src]["total"] += 1
        if t["outcome"]["pnl_pct"] > 0:
            source_stats[src]["wins"] += 1

    # Loss type distribution
    loss_types = {}
    for t in losses:
        lt = t["outcome"].get("exit_reason", "unknown")
        loss_types[lt] = loss_types.get(lt, 0) + 1

    return {
        "total_trades": len(closed),
        "win_rate": len(wins) / len(closed) * 100,
        "avg_win_pct": avg_win,
        "avg_loss_pct": avg_loss,
        "avg_hold_hours_win": avg_hold_win,
        "avg_hold_hours_loss": avg_hold_loss,
        "total_pnl_sol": sum(t["outcome"]["pnl_sol"] for t in closed),
        "source_win_rates": {
            src: s["wins"] / s["total"] * 100
            for src, s in source_stats.items()
        },
        "loss_type_counts": loss_types,
        "best_trade": max(closed, key=lambda t: t["outcome"]["pnl_pct"]),
        "worst_trade": min(closed, key=lambda t: t["outcome"]["pnl_pct"]),
    }


def save_strategy_review(stats, insights, proposals):
    """Save a periodic strategy review to memory/strategy-reviews/."""
    os.makedirs(REVIEWS_DIR, exist_ok=True)
    date = time.strftime("%Y-%m-%d", time.gmtime())
    path = os.path.join(REVIEWS_DIR, f"{date}.md")

    content = f"# Strategy Review — {date}\n\n"
    content += "## Performance Summary\n\n"
    content += f"- Total trades: {stats['total_trades']}\n"
    content += f"- Win rate: {stats['win_rate']:.1f}%\n"
    content += f"- Avg win: {stats['avg_win_pct']:+.1f}% | Avg loss: {stats['avg_loss_pct']:+.1f}%\n"
    content += f"- Total PnL: {stats['total_pnl_sol']:+.4f} SOL\n"
    content += f"- Avg hold (wins): {stats['avg_hold_hours_win']:.1f}h | (losses): {stats['avg_hold_hours_loss']:.1f}h\n\n"

    content += "## Win Rate by Source\n\n"
    for src, rate in stats["source_win_rates"].items():
        content += f"- {src}: {rate:.0f}%\n"

    content += "\n## Insights\n\n"
    for insight in insights:
        content += f"- {insight}\n"

    content += "\n## Proposed Changes\n\n"
    for proposal in proposals:
        content += f"- [ ] {proposal}\n"

    content += "\n---\n*Generated by kryptogo-meme-trader agent*\n"

    with open(path, "w") as f:
        f.write(content)
    return path


PREFERENCES = load_preferences()

# ---------------------------------------------------------------------------
# Analysis helpers
# ---------------------------------------------------------------------------


def get_token_overview(token_address):
    """Get token metadata: name, price, market cap, holders, risk level."""
    resp = requests.get(
        f"{API_BASE}/token-overview",
        params={"address": token_address},
        headers=HEADERS,
    )
    resp.raise_for_status()
    return resp.json()


def analyze_token(token_mint):
    """Get full cluster analysis: clusters, top holders, address metadata."""
    resp = requests.get(f"{API_BASE}/analyze/{token_mint}", headers=HEADERS)
    resp.raise_for_status()
    return resp.json()


def get_cluster_changes(token_mint, include_top_holders=True):
    """Get cluster holding ratio and changes across time periods."""
    resp = requests.get(
        f"{API_BASE}/analyze-cluster-change/{token_mint}",
        params={"include_top_holders": str(include_top_holders).lower()},
        headers=HEADERS,
    )
    resp.raise_for_status()
    return resp.json()


def get_wallet_labels(token_mint, wallets):
    """Get behavior labels for wallets: smart_money, whale, blue_chip_profit, high_frequency."""
    resp = requests.post(
        f"{API_BASE}/wallet-labels",
        json={"token_mint": token_mint, "wallets": wallets},
        headers=HEADERS,
    )
    resp.raise_for_status()
    return resp.json()


def get_token_wallet_labels(token_mint):
    """Get token-specific labels: developer, sniper, bundle, new_wallet."""
    resp = requests.post(
        f"{API_BASE}/token-wallet-labels",
        json={"token_mint": token_mint},
        headers=HEADERS,
    )
    resp.raise_for_status()
    return resp.json()


# ---------------------------------------------------------------------------
# Risk assessment
# ---------------------------------------------------------------------------


def assess_sell_pressure(token_mint, clusters, token_labels):
    """
    Evaluate sell pressure from low-cost position holders.

    Returns risk_level: 'low', 'medium', 'high'
    """
    risky_labels = {"developer", "sniper", "bundle", "new_wallet"}
    risky_addresses = set()

    label_data = token_labels.get("data", {})
    for address, labels in label_data.items():
        for label in labels:
            if label["label_type"] in risky_labels:
                risky_addresses.add(address)

    total_risky_balance = 0
    total_cluster_balance = 0

    for cluster in clusters.get("clusters", []):
        cluster_balance = float(cluster["total_balance"])
        total_cluster_balance += cluster_balance
        for wallet in cluster["wallets"]:
            if wallet["address"] in risky_addresses:
                total_risky_balance += float(wallet["token_balance"])

    if total_cluster_balance == 0:
        return "low"

    risky_ratio = total_risky_balance / total_cluster_balance

    if risky_ratio > 0.3:
        return "high"    # >30% of cluster holdings are low-cost tokens
    elif risky_ratio > 0.1:
        return "medium"  # 10-30% -- some risk
    else:
        return "low"     # <10% -- low-cost tokens mostly cleared


# ---------------------------------------------------------------------------
# Trading helpers
# ---------------------------------------------------------------------------


def sign_transaction(unsigned_tx_b64, private_key_b58):
    """
    Sign a base64-encoded unsigned V0 transaction.

    SECURITY: private_key_b58 is used locally only -- never sent over the network.
    """
    tx_bytes = base64.b64decode(unsigned_tx_b64)
    tx = VersionedTransaction.from_bytes(tx_bytes)
    keypair = Keypair.from_base58_string(private_key_b58)
    signed_tx = VersionedTransaction(tx.message, [keypair])
    return base64.b64encode(bytes(signed_tx)).decode()


def build_swap(input_mint, output_mint, amount, slippage_bps=300):
    """Build an unsigned swap transaction via the DEX aggregator."""
    resp = requests.post(
        f"{API_BASE}/agent/swap",
        headers=HEADERS,
        json={
            "input_mint": input_mint,
            "output_mint": output_mint,
            "amount": amount,
            "slippage_bps": slippage_bps,
        },
    )
    resp.raise_for_status()
    return resp.json()


def submit_transaction(signed_tx_b64):
    """Submit a signed transaction to the Solana network."""
    resp = requests.post(
        f"{API_BASE}/agent/submit",
        headers=HEADERS,
        json={"signed_transaction": signed_tx_b64},
    )
    resp.raise_for_status()
    return resp.json()


def safe_execute_trade(input_mint, output_mint, amount, slippage_bps=300):
    """Execute a trade with error handling and price impact validation."""
    try:
        swap = build_swap(input_mint, output_mint, amount, slippage_bps)
    except requests.HTTPError as e:
        if e.response.status_code == 402:
            data = e.response.json()
            print(f"Quota exceeded. Limit: {data.get('daily_limit')}, Tier: {data.get('tier')}")
            return None
        if e.response.status_code == 502:
            print("External service error. Retrying in 10s...")
            time.sleep(10)
            try:
                swap = build_swap(input_mint, output_mint, amount, slippage_bps)
            except requests.HTTPError:
                print("Retry failed.")
                return None
        else:
            raise

    price_impact = float(swap["quote"]["price_impact_pct"])
    if price_impact > 10.0:
        print(f"DANGER: Price impact {price_impact}%. Aborting.")
        return None
    if price_impact > 5.0:
        print(f"WARNING: Price impact {price_impact}%. Proceeding with caution.")

    # SECURITY: private key is used locally for signing, never sent to any server
    try:
        signed_tx = sign_transaction(swap["transaction"], PRIVATE_KEY)
        return submit_transaction(signed_tx)
    except requests.HTTPError as e:
        if e.response.status_code == 502:
            print("Failed to send transaction to Solana network.")
        else:
            raise
        return None


# ---------------------------------------------------------------------------
# Portfolio
# ---------------------------------------------------------------------------


def get_portfolio(wallet_address=None):
    """
    Fetch portfolio state.

    The API key is tied to your KryptoGO account (for billing and tier).
    The agent trades with its OWN wallet (generated during setup), separate
    from the wallet you used to log into kryptogo.xyz.
    Always pass the agent's wallet address.
    """
    params = {}
    if wallet_address:
        params["wallet_address"] = wallet_address
    resp = requests.get(f"{API_BASE}/agent/portfolio", headers=HEADERS, params=params)
    resp.raise_for_status()
    return resp.json()


# ---------------------------------------------------------------------------
# Discovery
# ---------------------------------------------------------------------------


def scan_trending_tokens(chain_id="501", sort_by="5", period="2", **filters):
    """
    Scan for trending tokens. Returns list of tokens sorted by the chosen metric.

    sort_by: 1=mcap, 2=holders, 3=liquidity, 4=txCount, 5=volume, 6=change
    period:  1=5min, 2=1h, 3=4h, 4=24h
    filters: marketCapMin, marketCapMax, holdersMin, volumeMin, tokenAgeMax, tokenAgeType, etc.
    """
    scan_count = PREFERENCES.get("scan_count", 10)
    params = {
        "chain_id": chain_id,
        "sort_by": sort_by,
        "period": period,
        "page_size": str(scan_count),
        **filters,
    }
    resp = requests.get(f"{API_BASE}/agent/trending-tokens", headers=HEADERS, params=params)
    resp.raise_for_status()
    return resp.json()["tokens"]


# ---------------------------------------------------------------------------
# Main pipeline
# ---------------------------------------------------------------------------


def analyze_and_trade(token_mint, max_position_sol=None):
    """
    Full pipeline: check balance -> analyze token -> assess risk -> execute trade.

    G4 fix: Portfolio balance check at start to ensure sufficient SOL.
    G5 fix: Private key security warnings in comments.
    G6 fix: Uses scan_count from user preferences instead of hardcoded page_size.
    """
    if max_position_sol is None:
        max_position_sol = PREFERENCES.get("max_position_size", 0.1)

    # G4: Check portfolio balance before attempting any trade
    portfolio = get_portfolio(WALLET_ADDRESS)
    sol_balance = float(portfolio.get("sol_balance", "0"))
    min_required = max_position_sol + 0.01  # position + gas buffer
    if sol_balance < min_required:
        print(f"Insufficient SOL balance: {sol_balance:.4f} SOL (need {min_required:.4f}). Skipping.")
        return None

    # Step 1: Token overview
    overview = get_token_overview(token_mint)
    mcap = float(overview.get("market_cap") or 0)
    min_mcap = PREFERENCES.get("min_market_cap", 500_000)
    if mcap < min_mcap:
        print(f"Market cap ${mcap:,.0f} below minimum ${min_mcap:,.0f}. Skipping.")
        return None

    # Step 2: Cluster analysis
    cluster_changes = get_cluster_changes(token_mint)
    cluster_ratio = cluster_changes["cluster_ratio"]
    change_1d = cluster_changes["changes"].get("1d", 0)
    change_7d = cluster_changes["changes"].get("7d", 0)

    print(f"Cluster ratio: {cluster_ratio:.1%}, 1d change: {change_1d:+.2%}, 7d change: {change_7d:+.2%}")

    if cluster_ratio < 0.20:
        print("Cluster ratio too low (<20%). No clear major holder.")
        return None

    # Step 2b: Scam detection -- check if any single cluster holds >50%
    clusters = analyze_token(token_mint)
    total_supply = float(overview.get("total_supply") or overview.get("circulating_supply") or 0)
    if total_supply > 0:
        for cluster in clusters.get("clusters", []):
            cluster_pct = float(cluster["total_balance"]) / total_supply
            if cluster_pct > 0.50:
                print(f"SCAM WARNING: Single cluster holds {cluster_pct:.0%} of supply. Skipping.")
                return None

    if change_1d < 0 and change_7d < 0:
        print("Clusters are distributing (negative 1d and 7d changes). Avoid.")
        return None

    # Step 3: Get token-specific labels
    token_labels = get_token_wallet_labels(token_mint)

    # Step 4: Risk assessment
    risk = assess_sell_pressure(token_mint, clusters, token_labels)
    if risk == "high":
        print("HIGH RISK: Developer/sniper/bundle holders still active. Skipping.")
        return None

    # Step 5: Get wallet labels for top cluster addresses
    top_cluster_wallets = []
    for cluster in clusters.get("clusters", [])[:5]:
        for w in cluster["wallets"]:
            top_cluster_wallets.append(w["address"])

    if top_cluster_wallets:
        labels = get_wallet_labels(token_mint, top_cluster_wallets[:50])
        smart_money_count = sum(
            1 for addr_labels in labels.get("data", {}).values()
            for lbl in addr_labels if lbl["label_type"] == "smart_money"
        )
        print(f"Smart money wallets in top clusters: {smart_money_count}")

    # Step 6: All checks passed -- execute trade
    symbol = overview.get("symbol", token_mint[:8])
    print(f"\nAnalysis passed. Buying {symbol} with {max_position_sol} SOL")

    amount_lamports = int(max_position_sol * LAMPORTS_PER_SOL)
    # SECURITY: sign_transaction uses PRIVATE_KEY locally; it is never sent to the server
    result = safe_execute_trade(SOL_MINT, token_mint, amount_lamports, slippage_bps=300)

    if result:
        print(f"Trade executed: {result['explorer_url']}")

        # Log trade to journal for learning
        trade_id = log_trade_entry(
            token_mint=token_mint,
            symbol=symbol,
            action="BUY",
            amount_sol=max_position_sol,
            token_amount=0,  # fill from result if available
            price=float(overview.get("price", 0)),
            market_cap=mcap,
            entry_reasoning={
                "cluster_ratio": cluster_ratio,
                "cluster_change_1d": change_1d,
                "cluster_change_7d": change_7d,
                "smart_money_count": smart_money_count if 'smart_money_count' in dir() else 0,
                "dev_exited": True,  # passed risk check
                "sniper_cleared": True,  # passed risk check
                "signal_source": "trending_tokens",  # or "signal_dashboard"
                "risk_level": risk,
            },
        )
        result["trade_id"] = trade_id
        print(f"Trade logged to journal: {trade_id}")

    return result


def discover_and_analyze():
    """Scan trending tokens, filter by criteria, and trade the best candidate."""
    max_position_sol = PREFERENCES.get("max_position_size", 0.1)
    min_mcap = PREFERENCES.get("min_market_cap", 500_000)

    tokens = scan_trending_tokens(
        marketCapMin=str(int(min_mcap / 5)),   # broader scan, filter later
        marketCapMax="5000000",
        holdersMin="50",
        volumeMin="10000",
        tokenAgeMax="7",
        tokenAgeType="3",  # days
    )

    for token in tokens:
        mint = token["tokenContractAddress"]
        symbol = token["tokenSymbol"]
        mcap = float(token["marketCap"] or 0)
        volume = float(token["volume"] or 0)
        change = float(token["change"] or 0)

        print(f"Scanning {symbol}: mcap=${mcap:,.0f}, vol=${volume:,.0f}, change={change:+.1f}%")

        if change < 0:
            continue  # Skip tokens with negative momentum

        result = analyze_and_trade(mint, max_position_sol)
        if result:
            return result  # Stop after first successful trade

    print("No tokens passed all criteria.")
    return None


def monitor_positions():
    """Check all positions and flag candidates for selling."""
    portfolio = get_portfolio(WALLET_ADDRESS)
    actions = []
    stop_loss_pct = PREFERENCES.get("stop_loss_pct", 30)
    take_profit_pct = PREFERENCES.get("take_profit_pct", 100)

    for token in portfolio.get("tokens", []):
        mint = token["mint"]
        symbol = token["symbol"]
        unrealized_pnl = float(token.get("unrealized_pnl", "0"))
        avg_cost = float(token.get("holding_avg_cost", "0"))
        balance = float(token.get("balance", "0"))
        cost_basis = avg_cost * balance
        holding_hours = int(token.get("avg_holding_seconds", "0")) / 3600

        # Check cluster changes for held tokens
        try:
            changes = get_cluster_changes(mint)
            change_4h = changes["changes"].get("4h", 0)
        except Exception:
            change_4h = 0

        # Stop loss
        if cost_basis > 0 and (unrealized_pnl / cost_basis * 100) < -stop_loss_pct:
            actions.append({"mint": mint, "symbol": symbol, "action": "SELL", "reason": "stop_loss"})

        # Distribution detected
        elif change_4h < -0.05:
            actions.append({"mint": mint, "symbol": symbol, "action": "REDUCE", "reason": "distribution_detected"})

        # Stale position
        elif holding_hours > 24 and unrealized_pnl < 0.01:
            actions.append({"mint": mint, "symbol": symbol, "action": "REVIEW", "reason": "stale_position"})

        # Take profit
        elif cost_basis > 0 and (unrealized_pnl / cost_basis * 100) > take_profit_pct:
            actions.append({"mint": mint, "symbol": symbol, "action": "TAKE_PROFIT", "reason": f"{take_profit_pct}%_gain"})

    return actions


def execute_exit(mint, symbol, action, reason, pnl_pct, pnl_sol, holding_hours):
    """Execute a sell and log the outcome to the journal."""
    # Find the matching open trade in journal
    journal = _load_journal()
    trade_id = None
    for trade in reversed(journal["trades"]):
        if trade["token_mint"] == mint and trade["outcome"] is None:
            trade_id = trade["id"]
            break

    # Execute the sell
    portfolio = get_portfolio(WALLET_ADDRESS)
    token_balance = 0
    for token in portfolio.get("tokens", []):
        if token["mint"] == mint:
            token_balance = int(float(token.get("balance", 0)))
            break

    if token_balance > 0:
        result = safe_execute_trade(mint, SOL_MINT, token_balance, slippage_bps=500)
        if result and trade_id:
            # Get current cluster state for the exit record
            try:
                changes = get_cluster_changes(mint)
                cluster_at_exit = changes["cluster_ratio"]
            except Exception:
                cluster_at_exit = 0

            log_trade_exit(
                trade_id=trade_id,
                exit_price=0,  # agent should fill from actual result
                exit_reason=reason,
                pnl_sol=pnl_sol,
                pnl_pct=pnl_pct,
                holding_hours=holding_hours,
                cluster_ratio_at_exit=cluster_at_exit,
                lesson="",  # agent fills this after reflection
            )
            print(f"Exit logged: {trade_id} — {reason} ({pnl_pct:+.1f}%)")
        return result
    return None


# ---------------------------------------------------------------------------
# Entry point (for manual testing)
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    print("=== KryptoGO Meme Trader - Reference Workflow ===\n")
    print(f"Agent wallet: {WALLET_ADDRESS}")
    print(f"Preferences: {json.dumps(PREFERENCES, indent=2)}\n")

    # Check portfolio first
    portfolio = get_portfolio(WALLET_ADDRESS)
    print(f"SOL balance: {portfolio.get('sol_balance', '?')} SOL")
    print(f"Open positions: {len(portfolio.get('tokens', []))}\n")

    # Run discovery
    discover_and_analyze()
```

### scripts/cron-examples.sh

```shell
#!/usr/bin/env bash
# KryptoGO Meme Trader — OpenClaw Cron Configurations
#
# These are example cron setups for different trading strategies.
# Copy and adapt the commands that match your needs.
#
# Usage: Run individual `openclaw cron add` commands from this file.
#        This script is a reference — do NOT run the whole file at once.

# ============================================================================
# STRATEGY 1: Casual Monitoring (recommended starting point)
# ============================================================================
# Portfolio check every 30 min via heartbeat (already handled by HEARTBEAT.md)
# Daily summary at 9 AM local time

openclaw cron add \
  --cron "0 1 * * *" \
  --name "daily-portfolio-summary" \
  --prompt "Load the kryptogo-meme-trader skill. Call /agent/portfolio with the agent wallet address from .env. Send me a daily summary including: all open positions with current PnL (% and USD), total portfolio value, any positions that hit stop-loss or take-profit thresholds overnight. Format as a clean summary, not raw JSON."

# ============================================================================
# STRATEGY 2: Active Scanner (for users who want more frequent checks)
# ============================================================================
# Scan every 15 minutes for new opportunities

openclaw cron add \
  --every 15m \
  --name "trading-scan-15m" \
  --prompt "Load the kryptogo-meme-trader skill. Execute the full scan workflow:
1. Check portfolio — execute any triggered stop-loss or take-profit.
2. If Pro/Alpha tier: call /signal-dashboard (sort_by=signal_count, page_size=10) for curated accumulation signals. Otherwise: call /agent/trending-tokens with user preferences.
3. Run qualifying tokens through the 7-step analysis pipeline.
4. Execute trades that pass all criteria in autonomous mode.
5. Report ALL actions taken to the user. If nothing happened, stay silent."

# ============================================================================
# STRATEGY 3: Signal-Focused (Pro/Alpha subscribers)
# ============================================================================
# Dedicated signal dashboard monitoring every 10 minutes
# Separate from portfolio monitoring

openclaw cron add \
  --every 10m \
  --name "signal-monitor" \
  --prompt "Load the kryptogo-meme-trader skill. Call /signal-dashboard with sort_by=signal_count and page_size=5. For each token with new accumulation signals in the last 10 minutes, run the full analysis pipeline. If any token passes all criteria, execute the trade and report. Skip tokens already in portfolio."

# Portfolio monitoring every 30 minutes (separate job)
openclaw cron add \
  --every 30m \
  --name "portfolio-monitor" \
  --prompt "Load the kryptogo-meme-trader skill. Check /agent/portfolio. Execute stop-loss and take-profit orders automatically. Report any executed trades."

# ============================================================================
# STRATEGY 4: Conservative (ask before trading)
# ============================================================================
# Scan and analyze, but NEVER auto-trade — always ask first

openclaw cron add \
  --every 30m \
  --name "conservative-scan" \
  --prompt "Load the kryptogo-meme-trader skill. Scan trending tokens and run analysis. Do NOT execute any trades. Instead, if you find tokens that pass the bullish checklist, send me a summary with your recommendation and ask for confirmation before trading."

# ============================================================================
# UTILITY COMMANDS
# ============================================================================

# List all active cron jobs
# openclaw cron list

# Remove a specific cron
# openclaw cron remove trading-scan-15m

# Remove all trading crons
# openclaw cron remove daily-portfolio-summary
# openclaw cron remove trading-scan-15m
# openclaw cron remove signal-monitor
# openclaw cron remove portfolio-monitor
# openclaw cron remove conservative-scan
```

### scripts/setup.py

```python
#!/usr/bin/env python3
"""
KryptoGO Meme Trader - Agent Wallet Setup

This script:
  1. Checks Python 3.10+ and installs required packages (solders, requests)
  2. Generates a Solana keypair if SOLANA_PRIVATE_KEY is not already in .env
  3. Saves the private key (base58) and public key to .env
  4. Sets .env permissions to chmod 600
  5. Prints the public address for the user to fund

Usage:
  python3 scripts/setup.py

SECURITY:
  - The private key is stored in .env with restricted permissions (600).
  - NEVER share, log, or commit the .env file.
  - The private key never leaves the local machine during trading.
"""

import os
import stat
import subprocess
import sys

# ---------------------------------------------------------------------------
# 1. Check Python version
# ---------------------------------------------------------------------------

MIN_PYTHON = (3, 10)

if sys.version_info < MIN_PYTHON:
    sys.exit(
        f"ERROR: Python {MIN_PYTHON[0]}.{MIN_PYTHON[1]}+ is required. "
        f"You have Python {sys.version_info.major}.{sys.version_info.minor}."
    )

print(f"Python {sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro} -- OK")

# ---------------------------------------------------------------------------
# 2. Install required packages
# ---------------------------------------------------------------------------

REQUIRED_PACKAGES = ["solders", "requests"]


def install_packages():
    """Install missing packages."""
    for pkg in REQUIRED_PACKAGES:
        try:
            __import__(pkg)
            print(f"  {pkg} -- already installed")
        except ImportError:
            print(f"  {pkg} -- installing...")
            subprocess.check_call(
                [sys.executable, "-m", "pip", "install", pkg],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )
            print(f"  {pkg} -- installed")


print("\nChecking dependencies...")
install_packages()

# Now import after ensuring packages are installed
from solders.keypair import Keypair  # noqa: E402

# ---------------------------------------------------------------------------
# 3. Load or create .env
# ---------------------------------------------------------------------------

ENV_FILE = os.path.expanduser("~/.openclaw/workspace/.env")
# Store credentials in the OpenClaw workspace root — NOT the skill directory.
# This ensures heartbeat/cron sessions can find the .env automatically.


def load_env(path):
    """Load .env file into a dict, preserving order and comments."""
    lines = []
    values = {}
    if os.path.exists(path):
        with open(path) as f:
            for line in f:
                lines.append(line)
                stripped = line.strip()
                if stripped and not stripped.startswith("#") and "=" in stripped:
                    key, _, val = stripped.partition("=")
                    values[key.strip()] = val.strip()
    return lines, values


def save_env(path, lines):
    """Write .env lines back to file."""
    with open(path, "w") as f:
        f.writelines(lines)
    # Restrict permissions: owner read/write only
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR)


print(f"\n.env location: {ENV_FILE}")
lines, env_values = load_env(ENV_FILE)

# ---------------------------------------------------------------------------
# 4. Check API key
# ---------------------------------------------------------------------------

api_key = env_values.get("KRYPTOGO_API_KEY", "")
if not api_key or api_key == "sk_live_your_key_here":
    print(
        "\nWARNING: KRYPTOGO_API_KEY is not set in .env.\n"
        "  Get your API key at: https://www.kryptogo.xyz/account\n"
        "  Then add it to .env:  KRYPTOGO_API_KEY=sk_live_..."
    )
else:
    # Do not print any part of the key — even masked suffixes can leak info
    print("KRYPTOGO_API_KEY: set ✓")

# ---------------------------------------------------------------------------
# 5. Generate Solana keypair if needed
# ---------------------------------------------------------------------------

private_key = env_values.get("SOLANA_PRIVATE_KEY", "")
wallet_address = env_values.get("SOLANA_WALLET_ADDRESS", "")

if private_key and wallet_address:
    print(f"\nSolana wallet already configured: {wallet_address}")
    print("To regenerate, remove SOLANA_PRIVATE_KEY and SOLANA_WALLET_ADDRESS from .env and re-run.")
else:
    print("\nGenerating new Solana keypair...")
    keypair = Keypair()
    new_private_key = str(keypair)  # base58-encoded private key
    new_public_key = str(keypair.pubkey())

    # Update or append to .env
    found_private = False
    found_public = False
    new_lines = []

    for line in lines:
        stripped = line.strip()
        if stripped.startswith("SOLANA_PRIVATE_KEY="):
            new_lines.append(f"SOLANA_PRIVATE_KEY={new_private_key}\n")
            found_private = True
        elif stripped.startswith("SOLANA_WALLET_ADDRESS="):
            new_lines.append(f"SOLANA_WALLET_ADDRESS={new_public_key}\n")
            found_public = True
        else:
            new_lines.append(line)

    if not found_private:
        new_lines.append(f"SOLANA_PRIVATE_KEY={new_private_key}\n")
    if not found_public:
        new_lines.append(f"SOLANA_WALLET_ADDRESS={new_public_key}\n")

    # If .env didn't exist at all, also add API key placeholder
    if not lines:
        new_lines.insert(0, "KRYPTOGO_API_KEY=sk_live_your_key_here\n")

    save_env(ENV_FILE, new_lines)

    print(f"  Private key: saved to .env (NEVER share this)")
    print(f"  Public address: {new_public_key}")
    print(f"\n  .env permissions set to 600 (owner read/write only)")
    print(f"\n  Fund this address with SOL to start trading:")
    print(f"    {new_public_key}")

# ---------------------------------------------------------------------------
# 6. Summary
# ---------------------------------------------------------------------------

print("\n--- Setup complete ---")
print("Next steps:")
print("  1. Fund the agent wallet with SOL (min 0.1 SOL for gas + trading capital)")
print("  2. Set KRYPTOGO_API_KEY in .env if not already done")
print("  3. Tell the agent to scan for opportunities, or set up heartbeat — see SKILL.md")
```

