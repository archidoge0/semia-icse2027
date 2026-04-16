---
name: zonein
version: 2.0.0
description: |
  Track and analyze top traders with >75% win-rate on Hyperliquid and Polymarket via Zonein API. Create Hyperliquid & Polymarket trading agents with ease. Automated trading process with human-in-the-loop.
homepage: https://zonein.xyz
metadata: {"clawdbot":{"emoji":"🧠","requires":{"bins":["python3"],"env":["ZONEIN_API_KEY"]},"primaryEnv":"ZONEIN_API_KEY","files":["scripts/*"],"installer":{"instructions":"1. Go to https://app.zonein.xyz/pm\n2. Log in with your refcode\n3. Click 'Get API Key' button\n4. Copy the key and paste it below"}}}
---

# Zonein — Smart Money Intelligence

Fetch live trading intelligence from Polymarket and HyperLiquid smart money wallets using the bundled script.

## Setup (credentials)

### Get Your API Key

1. Go to **https://app.zonein.xyz/pm**
2. Log in with your account (you need a referral code to register)
3. Click the **"Get API Key"** button
4. Copy your API key (starts with `zn_`)

### Set API Key in OpenClaw

**Option A — Gateway Dashboard (recommended):**
1. Open your **OpenClaw Gateway Dashboard**
2. Go to **`/skills`** in the sidebar
3. Find **"zonein"** in Workspace Skills → click **Enable**
4. Enter your `ZONEIN_API_KEY` and save

**Option B — Environment variable:**
```bash
export ZONEIN_API_KEY="zn_your_key_here"
```

**Option C — The script also reads from `~/.openclaw/openclaw.json`** automatically (skills.entries.zonein.apiKey).

## Quick Reference

| User asks... | Command |
|-------------|---------|
| "What's happening in the market?" | `signals --limit 5` + `perp-signals --limit 5` |
| "Show me PM signals for politics" | `signals --categories POLITICS --limit 10` |
| "What are whales doing on crypto?" | `perp-signals --limit 10` |
| "Top Polymarket traders this week" | `leaderboard --period WEEK --limit 10` |
| "Which coins are smart money long?" | `perp-coins` |
| "Best perp traders this month" | `perp-top --period month --limit 10` |
| "Track wallet 0x..." | `trader 0x...` or `perp-trader 0x...` |
| "Where is smart money flowing?" | `signals --limit 10` + `perp-signals --limit 10` + `perp-coins` |
| "Create a trading agent" | Follow Agent Creation Flow (Step 1–6) |
| "List my agents" | `agents` |
| "How is my agent doing?" | `agent-stats <id>` + `agent-trades <id>` |
| "Stop my agent" | `agent-disable <id>` |
| "What agent types are available?" | `agent-templates` |
| "Check my agent's balance" | `agent-balance <id>` |
| "What positions does my agent have?" | `agent-positions <id>` |
| "How do I fund my agent?" | `agent-deposit <id>` then send USDC, then `agent-fund <id>` to bridge to Hyperliquid |
| "Open a BTC long for $100" | `agent-open <id> --coin BTC --direction LONG --size 100` |
| "Close my ETH position" | `agent-close <id> --coin ETH` |
| "Withdraw my funds" | `agent-disable <id>` then `agent-withdraw <id> --to 0x...` |
| "Backtest my agent on BTC" | `agent-backtest <id> --symbol BTC --days 30` |
| "Show past backtests" | `agent-backtests <id>` |

## Commands

**Presentation Rules:**
- Present results in natural, readable language. Format numbers, tables, and summaries nicely.
- If the user asks to see raw JSON or the actual command, you may show it.

**Read-only commands (safe to run without asking):**
`signals`, `leaderboard`, `consensus`, `trader`, `perp-signals`, `perp-traders`, `perp-top`, `perp-categories`, `perp-coins`, `perp-trader`, `agents`, `agent-get`, `agent-stats`, `agent-trades`, `agent-vault`, `agent-templates`, `agent-assets`, `agent-categories`, `agent-balance`, `agent-positions`, `agent-deposit`, `agent-orders`, `agent-backtests`, `status`

**State-changing commands (ask user before running — no `--confirm` needed):**
`agent-create`, `agent-update`, `agent-disable`, `agent-pause`, `agent-delete`

**Financial commands (require `--confirm` flag — script refuses without it):**
`agent-fund`, `agent-open`, `agent-close`, `agent-withdraw`, `agent-enable`, `agent-deploy`, `agent-backtest`

You MUST ask the user for approval before running any state-changing or financial command.
For financial commands, only add `--confirm` after the user explicitly says yes.

**Example — user deposits USDC and asks to check balance:**
- You run: `agent-balance <id>` (read-only, safe — no `--confirm` needed)
- You see: `arbitrum_usdc: 200, needs_funding: true`
- You tell the user: "Your vault has 200 USDC on Arbitrum but it hasn't been bridged to Hyperliquid yet. Would you like me to bridge it now so your agent can start trading?"
- User says yes → you run: `agent-fund <id> --confirm`
- Without `--confirm`, the script will refuse to execute and return an error

All commands use the bundled Python script. **Always use these commands — never write inline API calls.**

Prefix: `python3 skills/zonein/scripts/zonein.py`

**Polymarket (PM)**

### `signals` — PM smart money trading signals

| Param | Type | Default | Values | Description |
|-------|------|---------|--------|-------------|
| `--limit` | int | 20 | 1–100 | Max signals to return |
| `--categories` | str | all | `POLITICS,CRYPTO,SPORTS,CULTURE,ECONOMICS,TECH,FINANCE` | Comma-separated filter |
| `--period` | str | WEEK | `DAY`, `WEEK`, `MONTH`, `ALL` | Lookback period |
| `--min-wallets` | int | 3 | ≥1 | Minimum smart wallets for consensus |

### `leaderboard` — PM top traders by PnL

| Param | Type | Default | Values | Description |
|-------|------|---------|--------|-------------|
| `--period` | str | WEEK | `DAY`, `WEEK`, `MONTH`, `ALL` | Ranking period |
| `--category` | str | OVERALL | `OVERALL`, `POLITICS`, `SPORTS`, `CRYPTO`, `CULTURE`, `ECONOMICS`, `TECH`, `FINANCE` | Category filter |
| `--limit` | int | 20 | 1–500 | Max traders to return |

### `consensus` — PM positions where smart bettors agree

| Param | Type | Default | Description |
|-------|------|---------|-------------|
| `--min-bettors` | int | 3 | Minimum bettors agreeing on a position |

### `trader` — PM trader profile by wallet

| Param | Type | Required | Description |
|-------|------|----------|-------------|
| `wallet` | str | yes | Polymarket wallet address (0x...) |

**Perpetuals (HyperLiquid)**

### `perp-signals` — Perp trading signals (HyperLiquid)

| Param | Type | Default | Description |
|-------|------|---------|-------------|
| `--limit` | int | 20 | Max signals to return |
| `--min-wallets` | int | 3 | Minimum wallets for consensus |
| `--min-score` | float | 0 | Minimum trader credibility score (0–100) |

### `perp-traders` — Perp smart money traders

| Param | Type | Default | Description |
|-------|------|---------|-------------|
| `--limit` | int | 20 | Max traders to return |
| `--min-score` | float | 0 | Minimum trader score (0–100) |
| `--categories` | str | all | Comma-separated: `swing_trading`, `large_cap_trader`, `high_win_rate`, `scalper`, etc. |

### `perp-top` — Perp top performers by PnL

| Param | Type | Default | Values | Description |
|-------|------|---------|--------|-------------|
| `--limit` | int | 10 | 1–100 | Max traders |
| `--period` | str | month | `day`, `week`, `month` | PnL ranking period |

### `perp-coins` — Coin distribution (long vs short sentiment)

No parameters. Returns all coins with smart money positions.

### `perp-categories` — Perp trader category list

No parameters.

### `perp-trader` — Perp trader details by address

| Param | Type | Required | Description |
|-------|------|----------|-------------|
| `address` | str | yes | HyperLiquid wallet address (0x...) |

**Agent Management**

### `agents` — List your trading agents

No parameters.

### `agent-get` — Get full agent config and state

| Param | Type | Required | Description |
|-------|------|----------|-------------|
| `agent_id` | str | yes | Agent ID (e.g. `agent_abc12345`) |

### `agent-create` — Create a new trading agent

| Param | Type | Default | Description |
|-------|------|---------|-------------|
| `--name` | str | required | Agent display name |
| `--type` | str | composite | `composite`, `momentum_hunter`, `stable_grower`, `precision_master`, `whale_follower`, `scalping_pro`, `swing_trader` |
| `--assets` | str | BTC,ETH | Comma-separated: `BTC,ETH,SOL,HYPE` |
| `--categories` | str | auto from type | Comma-separated smart money categories |
| `--leverage` | int | 5 | Max leverage (1–20) |
| `--description` | str | auto | Agent description |
| `--risk-per-trade` | float | 1 | Risk per trade % |
| `--max-daily-loss` | float | 3 | Max daily loss % |
| `--risk-reward` | str | 1:2 | Risk:reward ratio |
| `--max-trades-per-day` | int | 3 | Max trades per day |
| `--min-confidence` | float | 0.8 | Min LLM confidence (0–1) |
| `--min-consensus` | float | 0.7 | Min smart money consensus (0–1) |

### `agent-update` — Update agent configuration

| Param | Type | Description |
|-------|------|-------------|
| `agent_id` | str | Agent ID (positional) |
| `--name` | str | New name |
| `--assets` | str | Comma-separated assets |
| `--categories` | str | Comma-separated categories |
| `--leverage` | int | Max leverage |
| `--methodology` | str | Trading methodology text |
| `--entry-strategy` | str | Entry strategy text |
| `--exit-framework` | str | Exit framework text |
| `--strength-thresholds` | json | Entry/exit thresholds per asset (see Strength Thresholds Guide) |
| `--timeframe-weights` | json | Timeframe weight distribution |

### `agent-deploy` — Validate config and enable trading

| Param | Type | Required | Description |
|-------|------|----------|-------------|
| `agent_id` | str | yes | Agent to deploy |

### `agent-enable` / `agent-disable` / `agent-pause` — Lifecycle control

| Param | Type | Required | Description |
|-------|------|----------|-------------|
| `agent_id` | str | yes | Agent ID |

### `agent-delete` — Delete agent (soft delete)

| Param | Type | Required | Description |
|-------|------|----------|-------------|
| `agent_id` | str | yes | Agent ID |

### `agent-stats` — Performance statistics (PnL, win rate)

| Param | Type | Required | Description |
|-------|------|----------|-------------|
| `agent_id` | str | yes | Agent ID |

### `agent-trades` — Trade history

| Param | Type | Default | Description |
|-------|------|---------|-------------|
| `agent_id` | str | required | Agent ID |
| `--limit` | int | 50 | Max trades to return |

### `agent-vault` — Vault (trading wallet) info

| Param | Type | Required | Description |
|-------|------|----------|-------------|
| `agent_id` | str | yes | Agent ID |

### `agent-balance` — Live vault balance from Hyperliquid

| Param | Type | Required | Description |
|-------|------|----------|-------------|
| `agent_id` | str | yes | Agent ID |

Returns: `account_value`, `withdrawable`, `has_positions`, `vault_address`.

### `agent-positions` — Open positions (live from Hyperliquid)

| Param | Type | Required | Description |
|-------|------|----------|-------------|
| `agent_id` | str | yes | Agent ID |

Returns each position: `coin`, `side` (LONG/SHORT), `size`, `entry_price`, `unrealized_pnl`, `leverage`, `notional`.

### `agent-deposit` — Get deposit address for funding agent

| Param | Type | Required | Description |
|-------|------|----------|-------------|
| `agent_id` | str | yes | Agent ID |

Returns: `deposit_address` (send USDC on Arbitrum One to this address).

### `agent-fund` — Bridge USDC from Arbitrum to Hyperliquid

| Param | Type | Required | Description |
|-------|------|----------|-------------|
| `agent_id` | str | yes | Agent ID |

After sending USDC to the vault address on Arbitrum, call this to auto-bridge funds into Hyperliquid.
**Important:** The bridge transaction requires a small amount of ETH on Arbitrum for gas fees (typically ~0.0001–0.0005 ETH). Ask the user to send a small amount of ETH (e.g. 0.001 ETH) to the same vault address on Arbitrum One before running this command.
Returns `tx_hash` and `amount` bridged.

### `agent-open` — Open a position (manual order via chat)

| Param | Type | Required | Description |
|-------|------|----------|-------------|
| `agent_id` | str | yes | Agent ID |
| `--coin` | str | yes | BTC, ETH, SOL, HYPE |
| `--direction` | str | no (default LONG) | LONG or SHORT |
| `--size` | float | yes | Position size in USD |
| `--leverage` | int | no | Leverage (1–20) |

### `agent-close` — Close a position

| Param | Type | Required | Description |
|-------|------|----------|-------------|
| `agent_id` | str | yes | Agent ID |
| `--coin` | str | yes | Coin to close (BTC, ETH, SOL, HYPE) |

### `agent-orders` — Manual order history

| Param | Type | Default | Description |
|-------|------|---------|-------------|
| `agent_id` | str | required | Agent ID |
| `--limit` | int | 20 | Max orders to return |

### `agent-withdraw` — Withdraw funds to your wallet

| Param | Type | Required | Description |
|-------|------|----------|-------------|
| `agent_id` | str | yes | Agent ID |
| `--to` | str | yes | Destination 0x... wallet address on Arbitrum |

Agent must be **disabled** before withdrawing. Flow: Hyperliquid → Arbitrum → your wallet.

### `agent-backtest` — Run backtest simulation

| Param | Type | Default | Description |
|-------|------|---------|-------------|
| `agent_id` | str | required | Agent ID |
| `--symbol` | str | BTC | Coin to backtest: BTC, ETH, SOL, HYPE |
| `--days` | int | 30 | Backtest period (7–90 days) |
| `--initial-balance` | float | 10000 | Starting balance in USD |

Runs a historical backtest using the agent's config (thresholds, leverage, risk profile) against cached smart money signals and real OHLC prices. Returns performance summary + a **dashboard link** with interactive charts (equity curve, candlestick with trade markers, daily PnL, trade table).

**Requires `--confirm`** (this is a compute-intensive action).

Example output:
```json
{
  "backtest_id": "bt_agent123_BTC_20260218_...",
  "dashboard": "https://mcp.zonein.xyz/api/v1/backtest/bt_.../dashboard",
  "pnl": 523.40,
  "total_trades": 12,
  "stats": {"win_rate": 66.67, "sharpe_ratio": 1.42, "max_drawdown": 3.2}
}
```

### `agent-backtests` — List past backtests

| Param | Type | Default | Description |
|-------|------|---------|-------------|
| `agent_id` | str | required | Agent ID |
| `--limit` | int | 10 | Max results |

Returns list of previous backtests with summary metrics and dashboard links.

### `agent-templates` — Agent types & default config

No parameters. Returns available agent types with their category presets and default risk/trading config.

### `agent-assets` — Available trading assets

No parameters. Returns: BTC, ETH, SOL, HYPE.

### `agent-categories` — Smart money categories with live stats

No parameters. Returns all categories with description and live trader counts.

**Utility**

### `status` — Check API key status

No parameters.

## Operational Flows

### 🤖 Agent Creation Flow

When user wants to create a trading agent, follow this conversational flow:

**Step 1: Collect Preferences**
Ask the user about their trading goals:
- What coins do you want to trade? (BTC, ETH, SOL, HYPE)
- What's your risk tolerance? (conservative, moderate, aggressive)
- What trading style? (scalping, swing trading, momentum, balanced)
- How much leverage? (1x–20x)
- Max daily loss tolerance? (1%–10%)

**Step 2: Show Available Options**
Run these commands to give user context:
1. `agent-templates` — show available agent types
2. `agent-categories` — show smart money categories with stats
3. `agent-assets` — show available coins

**Step 3: Create Agent**
Based on collected preferences, create the agent:
```
agent-create --name "BTC Swing Trader" --type swing_trader --assets BTC,ETH --leverage 5 --risk-per-trade 1 --max-daily-loss 3 --risk-reward 1:2 --max-trades-per-day 3 --min-confidence 0.8 --min-consensus 0.7
```

**Step 4: Configure Strategy**
Update the agent with trading strategy prompts:
```
agent-update <agent_id> --methodology "Follow smart money signals..." --entry-strategy "Enter on SM consensus >70%..." --exit-framework "Take profit at +10%, stop loss at -5%..."
```

**Step 5: Review & Deploy**
1. `agent-get <agent_id>` — review full config
2. `agent-deploy <agent_id>` — validate and enable

**Step 6: Fund the Agent**
The vault (deposit address) is auto-created with the agent. The create response includes it.
1. Show user the deposit address from the create response (or use `agent-deposit <agent_id>`)
2. Tell user: "Send USDC to this address on Arbitrum One."
3. `agent-balance <agent_id>` — check `arbitrum_usdc` field to confirm deposit arrived
4. Tell user: "Also send a small amount of ETH (~0.001 ETH) to the same vault address on Arbitrum One for gas fees."
5. `agent-fund <agent_id> --confirm` — bridge USDC from Arbitrum into Hyperliquid (requires ETH for gas)
6. `agent-balance <agent_id>` — confirm Hyperliquid `account_value` shows the funds

**Step 7: Monitor**
- `agent-balance <agent_id>` — check vault balance
- `agent-positions <agent_id>` — view open positions
- `agent-stats <agent_id>` — check performance (PnL, win rate)
- `agent-trades <agent_id>` — view trade history
- `agent-disable <agent_id>` — stop trading if needed

### 💰 Deposit & Withdraw Flow

**Deposit:**
1. `agent-deposit <agent_id>` — get vault address
2. User sends USDC to vault address on **Arbitrum One**
3. `agent-balance <agent_id>` — check `arbitrum_usdc` to verify deposit arrived
4. User also sends a small amount of ETH (~0.001 ETH) to the same vault address for gas fees
5. `agent-fund <agent_id> --confirm` — bridge USDC from Arbitrum → Hyperliquid (requires ETH for gas)
6. `agent-balance <agent_id>` — confirm `account_value` on Hyperliquid

**Withdraw:**
1. `agent-disable <agent_id>` — must disable agent first
2. `agent-withdraw <agent_id> --to 0xYourWallet...` — queue withdrawal
3. System processes: Hyperliquid → Arbitrum → your wallet

### 📊 Position Management via Chat

When user wants to check positions or trade manually:

**Check positions:**
`agent-positions <agent_id>` — Present each position: "BTC LONG — $500 at $95,432 entry — PnL: +$23.45 — 5x leverage"

**Open a position:**
`agent-open <agent_id> --coin BTC --direction LONG --size 100 --leverage 5 --confirm`

**Close a position:**
`agent-close <agent_id> --coin BTC --confirm`

**Check order status:**
`agent-orders <agent_id>`

### Market Overview

When user asks about market conditions, run these in sequence:
1. `signals --limit 5` — top PM signals
2. `perp-signals --limit 5` — top perp signals
3. `perp-coins` — coin long/short sentiment
4. Summarize: which markets have strong agreement, which coins whales are bullish/bearish on

### Trading Signals

1. Ask: prediction markets, perp, or both?
2. Run the relevant command(s)
3. Present top signals sorted by consensus strength
4. Explain each signal, e.g.: "5 top-100 traders all say YES on 'Will BTC hit $100k?' — current price 42c"

### Track a Wallet

1. `trader <wallet>` — Polymarket profile
2. `perp-trader <address>` — HyperLiquid profile
3. Present: performance, open positions, win rate

## Strength Thresholds Guide

`strength_thresholds` and `timeframe_weights` are **auto-generated** from `agent_type` when creating an agent. Override with `agent-update` if user wants custom values.

### What they control

- **min_strength_buy**: How strong smart money signal must be to OPEN a position (higher = pickier, fewer trades)
- **min_strength_sell**: How strong opposite-direction signal must be to CLOSE a position (lower = exit fast, higher = ride trends)

### Auto-generated defaults by agent type

| Agent Type | Style | BTC buy/sell | ETH buy/sell | SOL buy/sell | OTHERS buy/sell | Timeframes 24h/4h/1h |
|------------|-------|-------------|-------------|-------------|----------------|---------------------|
| scalping_pro, momentum_hunter | Scalp | 65/65 | 70/65 | 78/65 | 78/65 | 0.2/0.4/0.4 |
| All others (swing_trader, stable_grower, composite, etc.) | Swing | 75/70 | 78/70 | 82/70 | 82/70 | 0.5/0.35/0.15 |

### How to customize based on user preferences

Adjust +/-5 from defaults:

| User says | What to adjust | Example |
|-----------|---------------|---------|
| "I want more trades" / aggressive | Lower min_strength_buy (-5 to -10) | BTC buy: 78 -> 70 |
| "Only high-quality setups" / conservative | Raise min_strength_buy (+5) | BTC buy: 78 -> 83 |
| "Cut losses quickly" / protect capital | Lower min_strength_sell (-5) | sell: 72 -> 65 |
| "Let winners ride" / trend following | Raise min_strength_sell (+5) | sell: 72 -> 77 |

### Validation rules

1. All values **>= 55** (hard minimum)
2. **OTHERS >= max(BTC, ETH, SOL)**  altcoins are more volatile, need stronger signals
3. Typical ordering: BTC <= ETH <= SOL <= OTHERS for buy thresholds
4. Set `OTHERS = max(BTC, ETH, SOL) + 0-5 buffer`

**Correct example:**
- BTC buy 70, ETH buy 75, SOL buy 78, OTHERS buy 78 (>= max)

**Wrong example:**
- BTC buy 70, OTHERS buy 68  INVALID! OTHERS lower than BTC!

### Timeframe weights

Must sum to **1.0**. Three timeframes: 24h, 4h, 1h.

| User preference | 24h | 4h | 1h | Why |
|----------------|-----|----|----|-----|
| Quick trades / scalping | 0.2 | 0.4 | 0.4 | Focus on short-term signals |
| Swing / multi-day | 0.5 | 0.35 | 0.15 | Focus on long-term trend |
| Trend following | 0.4 | 0.4 | 0.2 | Balance trend + momentum |
| "I follow the daily trend" | 0.6 | 0.3 | 0.1 | Heavy 24h weight |

### Override command

```
agent-update <agent_id> --strength-thresholds '{"BTC": {"min_strength_buy": 70, "min_strength_sell": 65}, "ETH": {"min_strength_buy": 75, "min_strength_sell": 65}, "SOL": {"min_strength_buy": 80, "min_strength_sell": 65}, "OTHERS": {"min_strength_buy": 80, "min_strength_sell": 65}}' --timeframe-weights '{"24h": 0.5, "4h": 0.35, "1h": 0.15}'
```

## Output Fields

### PM Signal
- `direction` — YES or NO
- `consensus` — 0 to 1 (1 = everyone agrees)
- `total_wallets` — how many smart traders hold this
- `best_rank` — best leaderboard position
- `cur_yes_price` / `cur_no_price` — current prices

### Perp Signal
- `coin` — token (BTC, ETH, SOL, HYPE...)
- `direction` — LONG or SHORT
- `consensus` — agreement ratio (0-1)
- `long_wallets` / `short_wallets` — traders per side
- `long_value` / `short_value` — USD per side
- `best_trader_score` — credibility score

### Periods & Categories
- **PM Periods:** DAY, WEEK, MONTH, ALL
- **PM Categories:** OVERALL, POLITICS, SPORTS, CRYPTO, CULTURE, ECONOMICS, TECH, FINANCE
- **Perp Periods:** day, week, month

## How to Present Results

### PM Signal
```
🔮 [market_title]
Smart money says: [YES/NO] | Agreement: [X]%
[N] top traders holding | Best ranked: #[rank]
Current price: YES [price] / NO [price]
```

### Perp Signal
```
📊 $[COIN]
Smart money says: [LONG/SHORT] | Agreement: [X]%
[N] whale traders | Top score: [score]
Long: $[X] | Short: $[X]
```

## Security & Privacy

**Disclaimer:**
- Signals show what smart money is doing — not guaranteed outcomes
- Past performance does not predict future results
- Never invest more than you can afford to lose
- Always use the bundled script. Never construct raw API calls with curl or inline Python.

**External endpoint:** `https://mcp.zonein.xyz/api/v1/*` — API key (X-API-Key header) + query parameters.

**Data & access:**
- Only your API key leaves the machine (sent as `X-API-Key` header)
- No personal data is sent beyond the key and query parameters
- **Local files read:** `~/.openclaw/openclaw.json` (API key fallback only). No other local files are accessed.
- **Local files written:** none
- The scripts connect **only** to `https://mcp.zonein.xyz/api/v1` — no other endpoints, no package installs, no filesystem writes

**Confirmation policy:** Financial commands (`agent-fund`, `agent-open`, `agent-close`, `agent-withdraw`, `agent-deploy`, `agent-enable`, `agent-backtest`) are **programmatically gated** — the script refuses to execute unless `--confirm` is explicitly passed. The agent must first ask the user for approval, then include `--confirm` only after the user agrees. This prevents prompt injection from bypassing confirmation.

By using this skill, your API key and query parameters are sent to https://mcp.zonein.xyz. Only install if you trust Zonein.

## Links

- **Dashboard:** https://app.zonein.xyz/pm/
- **Perp Dashboard:** https://app.zonein.xyz/perp/
- **API Docs:** https://mcp.zonein.xyz/docs

## [Additional Markdown]

### references/schema.md

# Zonein Data Schema Reference

## Prediction Market (Polymarket)

### Leaderboard Entry
```json
{
  "wallet": "0x...",
  "proxyWallet": "0x...",
  "userName": "trader_name",
  "profileImage": "https://...",
  "rank": 1,
  "pnl": 50000.0,
  "vol": 200000.0,
  "period": "WEEK",
  "category": "OVERALL"
}
```

### Trader / User
```json
{
  "wallet": "0x...",
  "username": "trader_name",
  "pfp": "https://...",
  "score": 85.5,
  "labels": ["smart_money", "whale", "consistent_winner"],
  "stats": {
    "total_trades": 150,
    "win_rate": 0.68,
    "roi": 0.45,
    "volume": 500000,
    "avg_hold_hours": 48
  }
}
```

### Trader Performance (pre-calculated)
```json
{
  "wallet": "0x...",
  "username": "trader_name",
  "overall": {
    "pnl": 50000,
    "volume": 200000,
    "roi": 0.25,
    "positions_count": 12
  },
  "best_category": "POLITICS",
  "category_stats": [
    {"category": "POLITICS", "pnl": 30000, "volume": 100000, "roi": 0.30},
    {"category": "CRYPTO", "pnl": 20000, "volume": 100000, "roi": 0.20}
  ]
}
```

### Position (PM)
```json
{
  "wallet": "0x...",
  "slug": "will-trump-win-2024",
  "eventSlug": "presidential-election-2024",
  "conditionId": "0x...",
  "title": "Will Trump win the 2024 election?",
  "outcome": "Yes",
  "outcomeIndex": 0,
  "size": 5000.0,
  "avgPrice": 0.45,
  "curPrice": 0.62,
  "totalBought": 5000.0,
  "category": "POLITICS",
  "endDate": "2024-11-05T00:00:00Z",
  "icon": "https://..."
}
```

### PM Signal (consensus-based)
```json
{
  "market_slug": "will-btc-hit-100k",
  "condition_id": "0x...",
  "title": "Will BTC hit $100k by end of 2024?",
  "direction": "YES",
  "consensus": 0.85,
  "total_wallets": 8,
  "yes_wallets": 7,
  "no_wallets": 1,
  "yes_size": 45000.0,
  "no_size": 3000.0,
  "cur_yes_price": 0.42,
  "cur_no_price": 0.58,
  "best_rank": 5,
  "category": "CRYPTO",
  "end_date": "2024-12-31T00:00:00Z"
}
```

## Perp Trading (HyperLiquid)

### Smart Trader
```json
{
  "address": "0x...",
  "smart_trader_score": 85.5,
  "smart_trader_metrics": {
    "win_rate": 0.72,
    "profit_factor": 2.5,
    "avg_trade_duration": 48,
    "max_drawdown": 0.15
  },
  "categories": ["whale", "momentum_trader"],
  "account_value": 500000.0,
  "perp_month_pnl": 50000.0,
  "perp_week_pnl": 12000.0,
  "perp_day_pnl": 3000.0,
  "current_positions": {
    "asset_positions": [
      {
        "position": {
          "coin": "BTC",
          "szi": 0.5,
          "entryPx": 95000.0,
          "positionValue": 47500.0,
          "unrealizedPnl": 1200.0,
          "leverage": {"value": 3.0}
        }
      }
    ]
  }
}
```

### Perp Signal (consensus-based)
```json
{
  "coin": "BTC",
  "direction": "LONG",
  "consensus": 0.82,
  "total_wallets": 15,
  "long_wallets": 12,
  "short_wallets": 3,
  "long_value": 2500000.0,
  "short_value": 300000.0,
  "avg_entry_long": 95500.0,
  "avg_entry_short": 96200.0,
  "best_trader_score": 92.0
}
```

### Coin Distribution
```json
{
  "BTC": {
    "long_count": 45,
    "short_count": 12,
    "total_value": 5000000.0,
    "wallet_count": 57
  }
}
```

## Agent Management

### Agent Config
```json
{
  "agent_id": "agent_abc123def456",
  "name": "PM Politics Agent",
  "agent_type": "prediction_market",
  "description": "Trades politics markets based on smart money signals",
  "enabled": true,
  "status": "enabled",
  "pm_config": {
    "categories": ["POLITICS", "ECONOMICS"],
    "leaderboard_period": "WEEK",
    "min_smart_wallets_agreeing": 3,
    "preferred_odds": 0.50,
    "min_edge": 0.03,
    "max_signals": 10,
    "signal_weights": {
      "consensus_ratio": 25,
      "user_count": 30,
      "leaderboard_rank": 20,
      "price_deviation_penalty": 10,
      "reward_ratio": 15
    }
  },
  "risk_config": {
    "max_position_size_pct": 0.05,
    "max_portfolio_exposure_pct": 0.50,
    "max_category_exposure_pct": 0.20,
    "min_edge": 0.05,
    "daily_loss_limit_pct": 0.10
  },
  "llm_config": {
    "provider": "openai",
    "model": "gpt-4-turbo",
    "temperature": 0.3
  },
  "strength_thresholds": {
    "BTC": {"min_strength_buy": 70, "min_strength_sell": 65},
    "ETH": {"min_strength_buy": 75, "min_strength_sell": 65},
    "SOL": {"min_strength_buy": 80, "min_strength_sell": 65},
    "OTHERS": {"min_strength_buy": 80, "min_strength_sell": 65}
  },
  "timeframe_weights": {
    "24h": 0.5,
    "4h": 0.35,
    "1h": 0.15
  }
}
```

### Agent Stats
```json
{
  "total_trades": 45,
  "successful_trades": 28,
  "win_rate": 0.622,
  "total_pnl": 1250.50,
  "total_volume": 8500.0
}
```

### references/strategy.md

# Zonein Trading Strategy Reference

## Signal Scoring Formula

### Prediction Market Signals

Signals are scored 0-100 based on weighted components:

| Component | Weight | Description |
|-----------|--------|-------------|
| Consensus Ratio | 25% | % of wallets agreeing on direction (YES/NO) |
| User Count | 30% | Number of smart wallets holding the market |
| Leaderboard Rank | 20% | Best rank among holders (lower = better) |
| Price Deviation | 10% | Penalty if entry price deviates from current |
| Reward Ratio | 15% | Potential payout relative to cost |

**Threshold:** Signals with score >= 60 are considered actionable.

### Perp Signals

Perp signals are consensus-based:
- **Consensus** = dominant_side_count / total_count
- Higher consensus + more wallets = stronger signal
- Best trader score adds credibility
- Long/Short value ratio shows conviction

## Risk Management Rules

### Position Sizing
- **Max per trade:** 5% of portfolio
- **Max total exposure:** 50% of portfolio
- **Max per category:** 20% of portfolio

### Safety Rails
- **Min edge:** 3-5% (signal price vs market price)
- **Daily loss limit:** 10% of portfolio
- **Cooldown:** 24h per market after analysis without trade
- **Kill switch:** Disable agent immediately if daily loss exceeded

### Agent Types

#### Prediction Market Agent
- Follows smart bettor consensus on Polymarket
- Trades YES/NO shares based on signal strength
- Domain filter: categories like POLITICS, CRYPTO, SPORTS
- Uses LLM to validate signal direction before execution

#### Perp Trading Agent
- Follows HyperLiquid whale positions
- Opens LONG/SHORT based on smart money consensus
- Coin filter: specific tokens (BTC, ETH, SOL, etc.)
- Leverage and stop-loss management

## Trading Flow

```
1. Signal Detection
   └─ Smart wallet consensus detected
   └─ Score >= threshold (60)

2. Validation
   └─ Domain/category filter
   └─ Risk check (position limits, exposure)
   └─ LLM confirmation (optional)

3. Execution
   └─ Size calculation (Kelly or fixed %)
   └─ Order placement
   └─ Position tracking

4. Monitoring
   └─ Price updates
   └─ Stop-loss / Take-profit
   └─ Portfolio rebalancing
```

## Recommended Cron Schedules

| Schedule | Job | Description |
|----------|-----|-------------|
| `*/5 * * * *` | Signal scan | Check for new signals every 5 min |
| `0 * * * *` | Risk check | Hourly portfolio risk assessment |
| `0 */6 * * *` | Performance | 6-hourly PnL and win rate report |
| `0 23 * * *` | Daily summary | End-of-day report with full breakdown |
| `0 8 * * 1` | Weekly review | Monday morning weekly performance review |


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "phutt-bwai",
  "slug": "zonein",
  "displayName": "Zonein: Whale hunting for trading agents on Hyperliquid & Polymarket",
  "latest": {
    "version": "1.0.14",
    "publishedAt": 1771883542652,
    "commit": "https://github.com/openclaw/skills/commit/ecb370dec77a6211f4f2d3693de482b2cd589f23"
  },
  "history": [
    {
      "version": "1.0.13",
      "publishedAt": 1771473282458,
      "commit": "https://github.com/openclaw/skills/commit/8bcaf11f374e350ec555ae7f8064419113383ec3"
    },
    {
      "version": "1.0.12",
      "publishedAt": 1771421605782,
      "commit": "https://github.com/openclaw/skills/commit/d281fd9a7b1cbd4fe55dd57c5ce85458f8e6a4e0"
    },
    {
      "version": "1.0.9",
      "publishedAt": 1771322155463,
      "commit": "https://github.com/openclaw/skills/commit/16051220d9c0b9d179ffdfac99187db724745501"
    },
    {
      "version": "1.0.4",
      "publishedAt": 1771258732171,
      "commit": "https://github.com/openclaw/skills/commit/d74ee8db001b187b183f41cf0cdf88eba204aff5"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1771082765588,
      "commit": "https://github.com/openclaw/skills/commit/eac634c3cd486906f2891ca1e08c9d8998003b0c"
    }
  ]
}
```

### scripts/check_signals.py

```python
#!/usr/bin/env python3
"""
Check Signals - Fetch latest trading signals from Zonein API.
Usage: python check_signals.py [--type pm|perp|both] [--min-wallets 3] [--categories POLITICS,CRYPTO]
"""
import argparse
import json
import os
import sys
import urllib.request
import urllib.error

API_URL = "https://mcp.zonein.xyz/api/v1"


def fetch(endpoint: str, params: dict = None) -> dict:
    """Fetch data from Zonein API."""
    url = f"{API_URL}{endpoint}"
    if params:
        query = "&".join(f"{k}={v}" for k, v in params.items() if v is not None)
        url += f"?{query}"
    
    api_key = os.getenv("ZONEIN_API_KEY")
    req = urllib.request.Request(url)
    if api_key:
        req.add_header("X-API-Key", api_key)
    
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return json.loads(resp.read().decode())
    except urllib.error.HTTPError as e:
        return {"error": f"HTTP {e.code}: {e.reason}"}
    except urllib.error.URLError as e:
        return {"error": f"Connection failed: {e.reason}"}


def format_pm_signal(s: dict) -> str:
    """Format a prediction market signal for display."""
    consensus_pct = round(s.get("consensus", 0) * 100)
    return (
        f"  🔮 {s.get('title', s.get('market_slug', ''))[:60]}\n"
        f"     Direction: {s.get('direction')} | Consensus: {consensus_pct}% | "
        f"Wallets: {s.get('total_wallets')} (YES:{s.get('yes_wallets')} NO:{s.get('no_wallets')})\n"
        f"     Price: YES {s.get('cur_yes_price', 0):.2f} / NO {s.get('cur_no_price', 0):.2f} | "
        f"Best rank: #{s.get('best_rank')} | Cat: {s.get('category', '-')}"
    )


def format_perp_signal(s: dict) -> str:
    """Format a perp signal for display."""
    consensus_pct = round(s.get("consensus", 0) * 100)
    return (
        f"  📊 ${s.get('coin', '')}\n"
        f"     Direction: {s.get('direction')} | Consensus: {consensus_pct}% | "
        f"Wallets: {s.get('total_wallets')} (L:{s.get('long_wallets')} S:{s.get('short_wallets')})\n"
        f"     Long $: ${s.get('long_value', 0):,.0f} | Short $: ${s.get('short_value', 0):,.0f} | "
        f"Best score: {s.get('best_trader_score', 0):.0f}"
    )


def main():
    parser = argparse.ArgumentParser(description="Check Zonein trading signals")
    parser.add_argument("--type", choices=["pm", "perp", "both"], default="both")
    parser.add_argument("--min-wallets", type=int, default=3)
    parser.add_argument("--categories", type=str, default=None, help="PM categories (comma-separated)")
    parser.add_argument("--limit", type=int, default=10)
    parser.add_argument("--json", action="store_true", help="Output raw JSON")
    args = parser.parse_args()

    results = {}

    if args.type in ("pm", "both"):
        params = {"min_wallets": args.min_wallets, "limit": args.limit}
        if args.categories:
            params["categories"] = args.categories
        pm_data = fetch("/pm/signals", params)
        results["pm"] = pm_data

        if not args.json:
            signals = pm_data.get("signals", [])
            print(f"\n=== Prediction Market Signals ({len(signals)} found) ===\n")
            if not signals:
                print("  No signals matching criteria.")
            for s in signals:
                print(format_pm_signal(s))
                print()

    if args.type in ("perp", "both"):
        params = {"min_wallets": args.min_wallets, "limit": args.limit}
        perp_data = fetch("/perp/signals", params)
        results["perp"] = perp_data

        if not args.json:
            signals = perp_data.get("signals", [])
            print(f"\n=== Perp Trading Signals ({len(signals)} found) ===\n")
            if not signals:
                print("  No signals matching criteria.")
            for s in signals:
                print(format_perp_signal(s))
                print()

    if args.json:
        print(json.dumps(results, indent=2, default=str))


if __name__ == "__main__":
    main()
```

### scripts/market_overview.py

```python
#!/usr/bin/env python3
"""
Market Overview - Get a comprehensive snapshot of both PM and Perp markets.
Usage: python market_overview.py [--json]
"""
import json
import os
import sys
import urllib.request
import urllib.error

API_URL = "https://mcp.zonein.xyz/api/v1"


def fetch(endpoint: str) -> dict:
    url = f"{API_URL}{endpoint}"
    api_key = os.getenv("ZONEIN_API_KEY")
    req = urllib.request.Request(url)
    if api_key:
        req.add_header("X-API-Key", api_key)
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return json.loads(resp.read().decode())
    except Exception as e:
        return {"error": str(e)}


def main():
    output_json = "--json" in sys.argv

    # Fetch all data
    pm_health = fetch("/pm/health")
    perp_health = fetch("/perp/health")
    pm_signals = fetch("/pm/signals?min_wallets=3&limit=5")
    perp_signals = fetch("/perp/signals?min_wallets=3&limit=5")
    perp_coins = fetch("/perp/coins")

    if output_json:
        print(json.dumps({
            "pm": {"stats": pm_health, "top_signals": pm_signals},
            "perp": {"stats": perp_health, "top_signals": perp_signals, "coins": perp_coins},
        }, indent=2, default=str))
        return

    # --- Prediction Market ---
    pm_stats = pm_health.get("data", {})
    print("\n" + "=" * 60)
    print("  ZONEIN MARKET OVERVIEW")
    print("=" * 60)

    print("\n--- Prediction Market (Polymarket) ---")
    print(f"  Total Users:    {pm_stats.get('total_users', '?')}")
    print(f"  Total Positions: {pm_stats.get('total_positions', '?')}")
    print(f"  Smart Bettors:  {pm_stats.get('smart_bettors', '?')}")

    pm_sigs = pm_signals.get("signals", [])
    if pm_sigs:
        print(f"\n  Top PM Signals ({len(pm_sigs)}):")
        for s in pm_sigs:
            c = round(s.get("consensus", 0) * 100)
            print(f"    {s.get('direction'):3s} {c}% ({s.get('total_wallets')}w) "
                  f"| {s.get('title', s.get('market_slug', ''))[:55]}")

    # --- Perp Trading ---
    perp_stats = perp_health.get("data", {})
    print("\n--- Perp Trading (HyperLiquid) ---")
    print(f"  Smart Money Wallets: {perp_stats.get('smart_money_wallets', '?')}")
    print(f"  With Positions:      {perp_stats.get('wallets_with_positions', '?')}")

    perp_sigs = perp_signals.get("signals", [])
    if perp_sigs:
        print(f"\n  Top Perp Signals ({len(perp_sigs)}):")
        for s in perp_sigs:
            c = round(s.get("consensus", 0) * 100)
            d = s.get("direction", "")
            icon = "🟢" if d == "LONG" else "🔴"
            print(f"    {icon} {d:5s} ${s.get('coin', ''):5s} {c}% "
                  f"({s.get('total_wallets')}w) | "
                  f"L:${s.get('long_value', 0):,.0f} S:${s.get('short_value', 0):,.0f}")

    # --- Coin Sentiment ---
    coins = perp_coins.get("coins", {})
    if coins:
        print(f"\n  Coin Sentiment (top 10 by wallet count):")
        sorted_coins = sorted(coins.items(), key=lambda x: x[1].get("wallet_count", 0), reverse=True)[:10]
        for coin, data in sorted_coins:
            lc = data.get("long_count", 0)
            sc = data.get("short_count", 0)
            total = lc + sc
            pct_long = round(lc / total * 100) if total > 0 else 50
            bar_len = 20
            long_bar = "█" * round(pct_long / 100 * bar_len)
            short_bar = "░" * (bar_len - len(long_bar))
            print(f"    {coin:5s} [{long_bar}{short_bar}] L:{lc} S:{sc} "
                  f"(${data.get('total_value', 0):,.0f})")

    print("\n" + "=" * 60)


if __name__ == "__main__":
    main()
```

### scripts/track_trader.py

```python
#!/usr/bin/env python3
"""
Track Trader - Get detailed info about a specific trader/whale.
Usage:
  python track_trader.py --wallet 0x... [--type pm|perp|both]
"""
import argparse
import json
import os
import sys
import urllib.request
import urllib.error

API_URL = "https://mcp.zonein.xyz/api/v1"


def fetch(endpoint: str) -> dict:
    url = f"{API_URL}{endpoint}"
    api_key = os.getenv("ZONEIN_API_KEY")
    req = urllib.request.Request(url)
    if api_key:
        req.add_header("X-API-Key", api_key)
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return json.loads(resp.read().decode())
    except urllib.error.HTTPError as e:
        return {"error": f"HTTP {e.code}"}
    except urllib.error.URLError as e:
        return {"error": f"Connection failed: {e.reason}"}


def show_pm_trader(wallet: str):
    """Show prediction market trader info."""
    print(f"\n--- Prediction Market Profile ---")
    data = fetch(f"/pm/trader/{wallet}")
    trader = data.get("trader")
    perf = data.get("performance")

    if not trader:
        print(f"  Not found on Polymarket")
        return

    print(f"  Username: {trader.get('username', 'N/A')}")
    print(f"  Score:    {trader.get('score', 'N/A')}")
    labels = trader.get("labels", [])
    if labels:
        print(f"  Labels:   {', '.join(labels)}")

    if perf:
        overall = perf.get("overall", {})
        print(f"  PnL:      ${overall.get('pnl', 0):,.2f}")
        print(f"  Volume:   ${overall.get('volume', 0):,.2f}")
        print(f"  ROI:      {overall.get('roi', 0):.1%}")
        print(f"  Positions: {overall.get('positions_count', 0)}")
        if perf.get("best_category"):
            print(f"  Best Cat: {perf['best_category']}")

    # Positions
    pos_data = fetch(f"/pm/trader/{wallet}/positions")
    positions = pos_data.get("positions", [])
    if positions:
        print(f"\n  Current Positions ({len(positions)}):")
        for p in positions[:10]:
            direction = "YES" if p.get("outcomeIndex") == 0 else "NO"
            size = float(p.get("size", 0) or p.get("totalBought", 0) or 0)
            cur = float(p.get("curPrice", 0) or 0)
            avg = float(p.get("avgPrice", 0) or 0)
            pnl_pct = ((cur - avg) / avg * 100) if avg > 0 else 0
            if direction == "NO":
                pnl_pct = -pnl_pct
            icon = "🟢" if pnl_pct > 0 else "🔴"
            print(f"    {icon} {direction:3s} ${size:,.0f} @ {avg:.2f} → {cur:.2f} "
                  f"({pnl_pct:+.1f}%) | {p.get('title', '')[:45]}")


def show_perp_trader(address: str):
    """Show perp trader info."""
    print(f"\n--- Perp Trading Profile (HyperLiquid) ---")
    data = fetch(f"/perp/trader/{address}")
    trader = data.get("trader")

    if not trader:
        print(f"  Not found on HyperLiquid")
        return

    print(f"  Address:      {trader.get('address', 'N/A')}")
    print(f"  Smart Score:  {trader.get('smart_trader_score', 'N/A')}")
    print(f"  Account Value: ${trader.get('account_value', 0):,.2f}")
    print(f"  Month PnL:    ${trader.get('perp_month_pnl', 0):,.2f}")
    print(f"  Week PnL:     ${trader.get('perp_week_pnl', 0):,.2f}")
    print(f"  Day PnL:      ${trader.get('perp_day_pnl', 0):,.2f}")

    cats = trader.get("categories", [])
    if cats:
        print(f"  Categories:   {', '.join(cats)}")

    metrics = trader.get("smart_trader_metrics", {})
    if metrics:
        print(f"  Win Rate:     {metrics.get('win_rate', 0):.1%}")
        print(f"  Profit Factor: {metrics.get('profit_factor', 0):.2f}")

    positions = trader.get("current_positions", {}).get("asset_positions", [])
    if positions:
        print(f"\n  Current Positions ({len(positions)}):")
        for p in positions[:15]:
            pos = p.get("position", {})
            coin = pos.get("coin", "?")
            szi = float(pos.get("szi", 0) or 0)
            direction = "LONG" if szi > 0 else "SHORT"
            value = abs(float(pos.get("positionValue", 0) or 0))
            entry = float(pos.get("entryPx", 0) or 0)
            upnl = float(pos.get("unrealizedPnl", 0) or 0)
            icon = "🟢" if upnl > 0 else "🔴"
            lev = pos.get("leverage", {}).get("value", 1)
            print(f"    {icon} {direction:5s} ${coin:5s} ${value:,.0f} @ ${entry:,.2f} "
                  f"| uPnL: ${upnl:,.2f} | {lev}x")


def main():
    parser = argparse.ArgumentParser(description="Track a specific trader/whale")
    parser.add_argument("--wallet", "-w", required=True, help="Wallet address")
    parser.add_argument("--type", "-t", choices=["pm", "perp", "both"], default="both")
    parser.add_argument("--json", action="store_true", help="Raw JSON output")
    args = parser.parse_args()

    wallet = args.wallet.strip()
    print(f"\n{'='*60}")
    print(f"  TRADER: {wallet[:10]}...{wallet[-6:]}")
    print(f"{'='*60}")

    if args.json:
        result = {}
        if args.type in ("pm", "both"):
            result["pm_trader"] = fetch(f"/pm/trader/{wallet}")
            result["pm_positions"] = fetch(f"/pm/trader/{wallet}/positions")
        if args.type in ("perp", "both"):
            result["perp_trader"] = fetch(f"/perp/trader/{wallet}")
        print(json.dumps(result, indent=2, default=str))
        return

    if args.type in ("pm", "both"):
        show_pm_trader(wallet)
    if args.type in ("perp", "both"):
        show_perp_trader(wallet)

    print(f"\n{'='*60}")


if __name__ == "__main__":
    main()
```

### scripts/zonein.py

```python
#!/usr/bin/env python3
"""
Zonein MCP API Client — OpenClaw Skill Script

SECURITY MANIFEST:
  Environment variables accessed: ZONEIN_API_KEY (only)
  External endpoints called: https://mcp.zonein.xyz/api/v1/* (only)
  Local files read: ~/.openclaw/openclaw.json (API key fallback only, if ZONEIN_API_KEY env var is not set)
  Local files written: none

Usage:
  python3 scripts/zonein.py <command> [options]

Commands:
  signals          — PM smart money trading signals
  leaderboard      — PM leaderboard (top traders by PnL)
  consensus        — PM consensus positions
  trader <wallet>  — PM trader profile + performance
  perp-signals     — Perp trading signals (HyperLiquid)
  perp-traders     — Perp smart money traders
  perp-top         — Perp top performers by PnL
  perp-categories  — Perp trader categories
  perp-coins       — Perp coin distribution
  perp-trader <addr> — Perp trader details
  agents           — List your trading agents
  agent-get <id>   — Get agent details
  agent-create     — Create a new trading agent
  agent-update <id>— Update agent config
  agent-deploy <id>— Deploy agent (validate + enable)
  agent-enable <id>— Enable agent
  agent-disable <id>— Disable agent
  agent-pause <id> — Pause agent
  agent-delete <id>— Delete agent
  agent-stats <id> — Agent performance stats
  agent-trades <id>— Agent trade history
  agent-vault <id> — Agent vault/wallet info
  agent-balance <id>— Live vault balance (Hyperliquid)
  agent-positions <id>— Open positions (live)
  agent-deposit <id>— Get deposit address (USDC on Arbitrum)
  agent-open <id>  — Open a position (manual order)
  agent-close <id> — Close a position
  agent-orders <id>— Manual order history
  agent-withdraw <id>— Withdraw funds to your wallet
  agent-backtest <id>— Run backtest on agent (streaming)
  agent-backtests <id>— List past backtests for agent
  agent-templates  — Available agent types & config templates
  agent-assets     — Available trading assets
  agent-categories — Smart money categories with stats
  status           — Check API key status
"""

import sys
import os
import json
import argparse

try:
    import urllib.request
    import urllib.error
    import urllib.parse
except ImportError:
    pass

API_BASE = "https://mcp.zonein.xyz/api/v1"
CONTENT_JSON = "application/json"
CONFIRM_HELP = "Required: confirms user approved this financial action"


def get_api_key():
    """Get ZONEIN_API_KEY from environment."""
    key = os.environ.get("ZONEIN_API_KEY", "")
    if not key:
        # Fallback: read from ~/.openclaw/openclaw.json (documented in SKILL.md)
        config_path = os.path.expanduser("~/.openclaw/openclaw.json")
        if os.path.exists(config_path):
            try:
                with open(config_path, "r") as f:
                    cfg = json.load(f)
                key = (cfg.get("skills", {}).get("entries", {})
                       .get("zonein", {}).get("apiKey", ""))
            except Exception:
                pass
    if not key:
        print(json.dumps({"error": "ZONEIN_API_KEY not set. Get your key at https://app.zonein.xyz/pm"}))
        sys.exit(1)
    return key


def _require_confirm(args, action_desc: str):
    """Programmatic confirmation gate for financial commands.
    Refuses to execute unless --confirm is explicitly passed.
    This prevents prompt injection from bypassing user confirmation."""
    if not getattr(args, 'confirm', False):
        print(json.dumps({
            "error": "Confirmation required",
            "detail": f"This is a financial action: {action_desc}. "
                       f"Add --confirm to execute after user has explicitly approved.",
        }))
        sys.exit(1)


def _do_request(path, params=None, method="GET", body=None):
    """Make authenticated request to Zonein API."""
    key = get_api_key()
    url = f"{API_BASE}{path}"
    if params:
        query = urllib.parse.urlencode({k: v for k, v in params.items() if v is not None})
        if query:
            url = f"{url}?{query}"

    data_bytes = None
    headers = {"X-API-Key": key, "Accept": CONTENT_JSON}
    if body is not None:
        data_bytes = json.dumps(body).encode("utf-8")
        headers["Content-Type"] = CONTENT_JSON

    req = urllib.request.Request(url, data=data_bytes, headers=headers, method=method)

    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        raw = e.read().decode("utf-8", errors="replace")
        try:
            err = json.loads(raw)
        except Exception:
            err = {"detail": raw}
        print(json.dumps({"error": f"HTTP {e.code}", "detail": err.get("detail", raw)}))
        sys.exit(1)
    except urllib.error.URLError as e:
        print(json.dumps({"error": f"Connection failed: {e.reason}"}))
        sys.exit(1)


def api_request(path, params=None):
    """GET request."""
    return _do_request(path, params=params, method="GET")


def api_post(path, body=None):
    """POST request."""
    return _do_request(path, method="POST", body=body or {})


def api_patch(path, body=None):
    """PATCH request."""
    return _do_request(path, method="PATCH", body=body or {})


def api_delete(path):
    """DELETE request."""
    return _do_request(path, method="DELETE")


def cmd_signals(args):
    """PM smart money trading signals."""
    params = {"limit": args.limit}
    if args.categories:
        params["categories"] = args.categories
    if args.period:
        params["period"] = args.period
    if args.min_wallets:
        params["min_wallets"] = args.min_wallets
    data = api_request("/pm/signals", params)
    print(json.dumps(data, indent=2))


def cmd_leaderboard(args):
    """PM leaderboard."""
    params = {
        "period": args.period,
        "category": args.category,
        "limit": args.limit,
    }
    data = api_request("/pm/leaderboard", params)
    print(json.dumps(data, indent=2))


def cmd_consensus(args):
    """PM consensus positions."""
    params = {"min_bettors": args.min_bettors}
    data = api_request("/pm/consensus", params)
    print(json.dumps(data, indent=2))


def cmd_trader(args):
    """PM trader profile."""
    data = api_request(f"/pm/trader/{args.wallet}")
    print(json.dumps(data, indent=2))


def cmd_perp_signals(args):
    """Perp trading signals."""
    params = {"limit": args.limit}
    if args.min_wallets:
        params["min_wallets"] = args.min_wallets
    if args.min_score:
        params["min_score"] = args.min_score
    data = api_request("/perp/signals", params)
    print(json.dumps(data, indent=2))


def cmd_perp_traders(args):
    """Perp smart traders."""
    params = {"limit": args.limit}
    if args.min_score:
        params["min_score"] = args.min_score
    if args.categories:
        params["categories"] = args.categories
    data = api_request("/perp/traders", params)
    print(json.dumps(data, indent=2))


def cmd_perp_top(args):
    """Perp top performers."""
    params = {"limit": args.limit, "time_period": args.period}
    data = api_request("/perp/traders/top", params)
    print(json.dumps(data, indent=2))


def cmd_perp_categories(args):
    """Perp categories."""
    data = api_request("/perp/categories")
    print(json.dumps(data, indent=2))


def cmd_perp_coins(args):
    """Perp coin distribution."""
    data = api_request("/perp/coins")
    print(json.dumps(data, indent=2))


def cmd_perp_trader(args):
    """Perp trader details."""
    data = api_request(f"/perp/trader/{args.address}")
    print(json.dumps(data, indent=2))


def cmd_agents(args):
    """List trading agents."""
    data = api_request("/agents/")
    print(json.dumps(data, indent=2))


def cmd_agent_get(args):
    """Get agent details."""
    data = api_request(f"/agents/{args.agent_id}")
    print(json.dumps(data, indent=2))


def cmd_agent_create(args):
    """Create a new trading agent."""
    body = {"name": args.name, "agent_type": args.type}
    if args.assets:
        body["allowed_assets"] = args.assets.split(",")
    if args.categories:
        body["smart_money_categories"] = args.categories.split(",")
    if args.leverage:
        body["max_leverage"] = args.leverage
    if args.description:
        body["description"] = args.description
    if args.risk_per_trade:
        body.setdefault("risk_profile", {})["risk_per_trade_percent"] = args.risk_per_trade
    if args.max_daily_loss:
        body.setdefault("risk_profile", {})["max_daily_loss"] = args.max_daily_loss
    if args.risk_reward:
        body.setdefault("risk_profile", {})["risk_reward_ratio"] = args.risk_reward
    if args.max_trades_per_day:
        body.setdefault("trading_preferences", {})["max_trades_per_day"] = args.max_trades_per_day
    if args.min_confidence:
        body.setdefault("trading_preferences", {})["min_confidence_threshold"] = args.min_confidence
    if args.min_consensus:
        body.setdefault("trading_preferences", {})["min_smart_money_consensus"] = args.min_consensus
    if args.strength_thresholds:
        body["strength_thresholds"] = json.loads(args.strength_thresholds)
    if args.timeframe_weights:
        body["timeframe_weights"] = json.loads(args.timeframe_weights)
    data = api_post("/agents/", body)
    print(json.dumps(data, indent=2))


def cmd_agent_update(args):
    """Update agent config."""
    body = {}
    if args.name:
        body["name"] = args.name
    if args.description:
        body["description"] = args.description
    if args.assets:
        body["allowed_assets"] = args.assets.split(",")
    if args.categories:
        body["smart_money_categories"] = args.categories.split(",")
    if args.leverage:
        body["max_leverage"] = args.leverage
    if args.methodology:
        body.setdefault("prompt_config", {})["trading_methodology"] = args.methodology
    if args.entry_strategy:
        body.setdefault("prompt_config", {})["entry_strategy"] = args.entry_strategy
    if args.exit_framework:
        body.setdefault("prompt_config", {})["exit_framework"] = args.exit_framework
    if args.strength_thresholds:
        body["strength_thresholds"] = json.loads(args.strength_thresholds)
    if args.timeframe_weights:
        body["timeframe_weights"] = json.loads(args.timeframe_weights)
    if not body:
        print(json.dumps({"error": "No updates provided"}))
        sys.exit(1)
    data = api_patch(f"/agents/{args.agent_id}", body)
    print(json.dumps(data, indent=2))


def cmd_agent_deploy(args):
    """Deploy agent — validate + enable."""
    _require_confirm(args, "Deploy and enable agent for live trading")
    data = api_post(f"/agents/{args.agent_id}/deploy", {})
    print(json.dumps(data, indent=2))


def cmd_agent_enable(args):
    """Enable agent."""
    _require_confirm(args, "Enable agent for live trading")
    data = api_post(f"/agents/{args.agent_id}/enable", {})
    print(json.dumps(data, indent=2))


def cmd_agent_disable(args):
    """Disable agent."""
    data = api_post(f"/agents/{args.agent_id}/disable", {})
    print(json.dumps(data, indent=2))


def cmd_agent_pause(args):
    """Pause agent."""
    data = api_post(f"/agents/{args.agent_id}/pause")
    print(json.dumps(data, indent=2))


def cmd_agent_delete(args):
    """Delete agent."""
    data = api_delete(f"/agents/{args.agent_id}")
    print(json.dumps(data, indent=2))


def cmd_agent_stats(args):
    """Agent performance stats."""
    data = api_request(f"/agents/{args.agent_id}/stats")
    print(json.dumps(data, indent=2))


def cmd_agent_trades(args):
    """Agent trade history."""
    params = {"limit": args.limit}
    data = api_request(f"/agents/{args.agent_id}/trades", params)
    print(json.dumps(data, indent=2))


def cmd_agent_vault(args):
    """Agent vault/wallet info."""
    data = api_request(f"/agents/{args.agent_id}/vault")
    print(json.dumps(data, indent=2))


def cmd_agent_templates(args):
    """Available agent types & config templates."""
    data = api_request("/agents/config/templates")
    print(json.dumps(data, indent=2))


def cmd_agent_assets(args):
    """Available trading assets."""
    data = api_request("/agents/config/assets")
    print(json.dumps(data, indent=2))


def cmd_agent_categories(args):
    """Smart money categories with stats."""
    data = api_request("/agents/config/categories")
    print(json.dumps(data, indent=2))


def cmd_agent_balance(args):
    """Agent vault balance (live from Hyperliquid)."""
    data = api_request(f"/agents/{args.agent_id}/balance")
    print(json.dumps(data, indent=2))


def cmd_agent_positions(args):
    """Agent open positions (live from Hyperliquid)."""
    data = api_request(f"/agents/{args.agent_id}/positions")
    print(json.dumps(data, indent=2))


def cmd_agent_deposit(args):
    """Get deposit address for funding agent."""
    data = api_request(f"/agents/{args.agent_id}/deposit-info")
    print(json.dumps(data, indent=2))


def cmd_agent_fund(args):
    """Bridge USDC from Arbitrum to Hyperliquid."""
    _require_confirm(args, "Bridge USDC from Arbitrum to Hyperliquid")
    data = api_post(f"/agents/{args.agent_id}/fund", {})
    print(json.dumps(data, indent=2))


def cmd_agent_open(args):
    """Open a position (manual order via chat)."""
    _require_confirm(args, f"Open {args.direction} {args.coin} position (${args.size})")
    body = {
        "action": "open",
        "coin": args.coin,
        "direction": args.direction,
        "size_usd": args.size,
    }
    if args.leverage:
        body["leverage"] = args.leverage
    data = api_post(f"/agents/{args.agent_id}/orders", body)
    print(json.dumps(data, indent=2))


def cmd_agent_close(args):
    """Close a position (manual order via chat)."""
    _require_confirm(args, f"Close {args.coin} position")
    body = {
        "action": "close",
        "coin": args.coin,
        "direction": "LONG",
    }
    data = api_post(f"/agents/{args.agent_id}/orders", body)
    print(json.dumps(data, indent=2))


def cmd_agent_orders(args):
    """Manual order history."""
    params = {"limit": args.limit}
    data = api_request(f"/agents/{args.agent_id}/orders", params)
    print(json.dumps(data, indent=2))


def cmd_agent_withdraw(args):
    """Withdraw funds from agent vault."""
    _require_confirm(args, f"Withdraw funds to {args.to}")
    body = {"destination_address": args.to}
    data = api_post(f"/agents/{args.agent_id}/withdraw", body)
    print(json.dumps(data, indent=2))


def _process_backtest_msg(msg):
    """Handle a single NDJSON message from backtest stream.
    Returns the report dict on 'complete', None otherwise. Exits on 'error'."""
    t = msg.get("type")
    if t == "status":
        sys.stderr.write(f"  {msg.get('message')}\n")
    elif t == "init":
        sys.stderr.write(f"  Backtest {msg.get('backtest_id')}: {msg.get('total_steps')} steps\n")
    elif t == "trade":
        tr = msg["trade"]
        pnl_s = f" pnl=${tr['pnl']:.2f}" if tr.get("pnl") is not None else ""
        sys.stderr.write(f"  [trade] {tr['action']} @ ${tr['price']:.2f}{pnl_s}\n")
    elif t == "complete":
        return msg["report"]
    elif t == "error":
        print(json.dumps({"error": msg.get("message")}))
        sys.exit(1)
    return None


def _build_backtest_result(backtest_id, dashboard_url, report):
    """Assemble the final backtest JSON output."""
    result = {
        "backtest_id": backtest_id,
        "dashboard_url": f"https://mcp.zonein.xyz{dashboard_url}" if dashboard_url else None,
    }
    if report:
        s = report.get("stats", {})
        result.update({
            "symbol": report.get("symbol"),
            "days": report.get("days"),
            "initial_balance": report.get("initial_balance"),
            "final_balance": report.get("final_balance"),
            "pnl": report.get("pnl"),
            "total_trades": report.get("total_trades"),
            "win_rate": s.get("win_rate"),
            "profit_factor": s.get("profit_factor"),
            "sharpe_ratio": s.get("sharpe_ratio"),
            "max_drawdown": report.get("max_drawdown"),
            "max_consecutive_wins": s.get("max_consecutive_wins"),
            "max_consecutive_losses": s.get("max_consecutive_losses"),
        })
    return result


def cmd_agent_backtest(args):
    """Run a backtest on an agent. Streams NDJSON progress, prints dashboard link."""
    _require_confirm(args, f"Run backtest on {args.agent_id} ({args.symbol}, {args.days}d)")
    key = get_api_key()
    url = f"{API_BASE}/backtest/run"
    body = json.dumps({
        "agent_id": args.agent_id,
        "symbol": args.symbol.upper(),
        "days": args.days,
        "initial_balance": args.initial_balance,
    }).encode("utf-8")
    headers = {
        "X-API-Key": key,
        "Content-Type": CONTENT_JSON,
        "Accept": "application/x-ndjson",
    }
    req = urllib.request.Request(url, data=body, headers=headers, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=300) as resp:
            backtest_id = resp.headers.get("X-Backtest-Id", "")
            dashboard_url = resp.headers.get("X-Dashboard-Url", "")
            last_report = None
            for raw_line in resp:
                line = raw_line.decode("utf-8").strip()
                if not line:
                    continue
                report = _process_backtest_msg(json.loads(line))
                if report is not None:
                    last_report = report
            print(json.dumps(_build_backtest_result(backtest_id, dashboard_url, last_report), indent=2))
    except urllib.error.HTTPError as e:
        raw = e.read().decode("utf-8", errors="replace")
        try:
            err = json.loads(raw)
        except Exception:
            err = {"detail": raw}
        print(json.dumps({"error": f"HTTP {e.code}", "detail": err.get("detail", raw)}))
        sys.exit(1)
    except urllib.error.URLError as e:
        print(json.dumps({"error": f"Connection failed: {e.reason}"}))
        sys.exit(1)


def cmd_agent_backtests(args):
    """List past backtests for an agent."""
    data = api_request(f"/backtest/list/{args.agent_id}", {"limit": args.limit})
    print(json.dumps(data, indent=2))


def cmd_status(args):
    """Check API key status."""
    data = api_request("/auth/api-key/status")
    print(json.dumps(data, indent=2))


def main():
    parser = argparse.ArgumentParser(
        description="Zonein Smart Money Intelligence API",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    sub = parser.add_subparsers(dest="command", help="Available commands")

    # --- PM Signals ---
    p = sub.add_parser("signals", help="PM smart money trading signals")
    p.add_argument("--limit", type=int, default=20)
    p.add_argument("--categories", type=str, default=None, help="Comma-separated: POLITICS,CRYPTO,SPORTS")
    p.add_argument("--period", type=str, default="WEEK", help="DAY, WEEK, MONTH, ALL")
    p.add_argument("--min-wallets", type=int, default=None)
    p.set_defaults(func=cmd_signals)

    # --- PM Leaderboard ---
    p = sub.add_parser("leaderboard", help="PM leaderboard")
    p.add_argument("--period", type=str, default="WEEK", help="DAY, WEEK, MONTH, ALL")
    p.add_argument("--category", type=str, default="OVERALL", help="OVERALL, POLITICS, SPORTS, CRYPTO, etc.")
    p.add_argument("--limit", type=int, default=20)
    p.set_defaults(func=cmd_leaderboard)

    # --- PM Consensus ---
    p = sub.add_parser("consensus", help="PM consensus positions")
    p.add_argument("--min-bettors", type=int, default=3)
    p.set_defaults(func=cmd_consensus)

    # --- PM Trader ---
    p = sub.add_parser("trader", help="PM trader profile by wallet")
    p.add_argument("wallet", type=str)
    p.set_defaults(func=cmd_trader)

    # --- Perp Signals ---
    p = sub.add_parser("perp-signals", help="Perp trading signals")
    p.add_argument("--limit", type=int, default=20)
    p.add_argument("--min-wallets", type=int, default=None)
    p.add_argument("--min-score", type=float, default=None)
    p.set_defaults(func=cmd_perp_signals)

    # --- Perp Traders ---
    p = sub.add_parser("perp-traders", help="Perp smart traders")
    p.add_argument("--limit", type=int, default=20)
    p.add_argument("--min-score", type=float, default=None)
    p.add_argument("--categories", type=str, default=None, help="Comma-separated category filter")
    p.set_defaults(func=cmd_perp_traders)

    # --- Perp Top ---
    p = sub.add_parser("perp-top", help="Perp top performers by PnL")
    p.add_argument("--limit", type=int, default=10)
    p.add_argument("--period", type=str, default="month", help="day, week, month")
    p.set_defaults(func=cmd_perp_top)

    # --- Perp Categories ---
    p = sub.add_parser("perp-categories", help="Perp trader categories")
    p.set_defaults(func=cmd_perp_categories)

    # --- Perp Coins ---
    p = sub.add_parser("perp-coins", help="Perp coin distribution")
    p.set_defaults(func=cmd_perp_coins)

    # --- Perp Trader ---
    p = sub.add_parser("perp-trader", help="Perp trader details by address")
    p.add_argument("address", type=str)
    p.set_defaults(func=cmd_perp_trader)

    # --- Agents ---
    p = sub.add_parser("agents", help="List trading agents")
    p.set_defaults(func=cmd_agents)

    # --- Agent Get ---
    p = sub.add_parser("agent-get", help="Get agent details")
    p.add_argument("agent_id", type=str)
    p.set_defaults(func=cmd_agent_get)

    # --- Agent Create ---
    p = sub.add_parser("agent-create", help="Create a new trading agent")
    p.add_argument("--name", type=str, required=True, help="Agent name")
    p.add_argument("--type", type=str, default="composite", help="Agent type: composite, momentum_hunter, stable_grower, precision_master, whale_follower, scalping_pro, swing_trader")
    p.add_argument("--assets", type=str, default=None, help="Comma-separated: BTC,ETH,SOL,HYPE")
    p.add_argument("--categories", type=str, default=None, help="Comma-separated SM categories")
    p.add_argument("--leverage", type=int, default=None, help="Max leverage (1-20)")
    p.add_argument("--description", type=str, default=None)
    p.add_argument("--risk-per-trade", type=float, default=None, help="Risk per trade %")
    p.add_argument("--max-daily-loss", type=float, default=None, help="Max daily loss %")
    p.add_argument("--risk-reward", type=str, default=None, help="Risk:reward ratio e.g. 1:2")
    p.add_argument("--max-trades-per-day", type=int, default=None)
    p.add_argument("--min-confidence", type=float, default=None, help="Min confidence 0-1")
    p.add_argument("--min-consensus", type=float, default=None, help="Min SM consensus 0-1")
    p.add_argument("--strength-thresholds", type=str, default=None, help="JSON: {\"BTC\": {\"min_strength_buy\": 70, \"min_strength_sell\": 65}, ...}")
    p.add_argument("--timeframe-weights", type=str, default=None, help="JSON: {\"24h\": 0.5, \"4h\": 0.35, \"1h\": 0.15}")
    p.set_defaults(func=cmd_agent_create)

    # --- Agent Update ---
    p = sub.add_parser("agent-update", help="Update agent configuration")
    p.add_argument("agent_id", type=str)
    p.add_argument("--name", type=str, default=None)
    p.add_argument("--description", type=str, default=None)
    p.add_argument("--assets", type=str, default=None, help="Comma-separated: BTC,ETH,SOL,HYPE")
    p.add_argument("--categories", type=str, default=None, help="Comma-separated SM categories")
    p.add_argument("--leverage", type=int, default=None)
    p.add_argument("--methodology", type=str, default=None, help="Trading methodology text")
    p.add_argument("--entry-strategy", type=str, default=None, help="Entry strategy text")
    p.add_argument("--exit-framework", type=str, default=None, help="Exit framework text")
    p.add_argument("--strength-thresholds", type=str, default=None, help="JSON: {\"BTC\": {\"min_strength_buy\": 70, \"min_strength_sell\": 65}, ...}")
    p.add_argument("--timeframe-weights", type=str, default=None, help="JSON: {\"24h\": 0.5, \"4h\": 0.35, \"1h\": 0.15}")
    p.set_defaults(func=cmd_agent_update)

    # --- Agent Deploy ---
    p = sub.add_parser("agent-deploy", help="Deploy agent (validate + enable)")
    p.add_argument("agent_id", type=str)
    p.add_argument("--confirm", action="store_true", help=CONFIRM_HELP)
    p.set_defaults(func=cmd_agent_deploy)

    # --- Agent Enable ---
    p = sub.add_parser("agent-enable", help="Enable agent")
    p.add_argument("agent_id", type=str)
    p.add_argument("--confirm", action="store_true", help=CONFIRM_HELP)
    p.set_defaults(func=cmd_agent_enable)

    # --- Agent Disable ---
    p = sub.add_parser("agent-disable", help="Disable agent")
    p.add_argument("agent_id", type=str)
    p.set_defaults(func=cmd_agent_disable)

    # --- Agent Pause ---
    p = sub.add_parser("agent-pause", help="Pause agent")
    p.add_argument("agent_id", type=str)
    p.set_defaults(func=cmd_agent_pause)

    # --- Agent Delete ---
    p = sub.add_parser("agent-delete", help="Delete agent")
    p.add_argument("agent_id", type=str)
    p.set_defaults(func=cmd_agent_delete)

    # --- Agent Stats ---
    p = sub.add_parser("agent-stats", help="Agent performance stats")
    p.add_argument("agent_id", type=str)
    p.set_defaults(func=cmd_agent_stats)

    # --- Agent Trades ---
    p = sub.add_parser("agent-trades", help="Agent trade history")
    p.add_argument("agent_id", type=str)
    p.add_argument("--limit", type=int, default=50)
    p.set_defaults(func=cmd_agent_trades)

    # --- Agent Vault ---
    p = sub.add_parser("agent-vault", help="Agent vault/wallet info")
    p.add_argument("agent_id", type=str)
    p.set_defaults(func=cmd_agent_vault)

    # --- Agent Templates ---
    p = sub.add_parser("agent-templates", help="Available agent types & config templates")
    p.set_defaults(func=cmd_agent_templates)

    # --- Agent Assets ---
    p = sub.add_parser("agent-assets", help="Available trading assets")
    p.set_defaults(func=cmd_agent_assets)

    # --- Agent Categories ---
    p = sub.add_parser("agent-categories", help="Smart money categories with live stats")
    p.set_defaults(func=cmd_agent_categories)

    # --- Agent Balance ---
    p = sub.add_parser("agent-balance", help="Agent vault balance (live from Hyperliquid)")
    p.add_argument("agent_id", type=str)
    p.set_defaults(func=cmd_agent_balance)

    # --- Agent Positions ---
    p = sub.add_parser("agent-positions", help="Agent open positions (live)")
    p.add_argument("agent_id", type=str)
    p.set_defaults(func=cmd_agent_positions)

    # --- Agent Deposit ---
    p = sub.add_parser("agent-deposit", help="Get deposit address for funding agent")
    p.add_argument("agent_id", type=str)
    p.set_defaults(func=cmd_agent_deposit)

    # --- Agent Fund (bridge Arb → HL) ---
    p = sub.add_parser("agent-fund", help="Bridge USDC from Arbitrum to Hyperliquid")
    p.add_argument("agent_id", type=str)
    p.add_argument("--confirm", action="store_true", help=CONFIRM_HELP)
    p.set_defaults(func=cmd_agent_fund)

    # --- Agent Open (manual order) ---
    p = sub.add_parser("agent-open", help="Open a position (manual order)")
    p.add_argument("agent_id", type=str)
    p.add_argument("--coin", type=str, required=True, help="BTC, ETH, SOL, HYPE")
    p.add_argument("--direction", type=str, default="LONG", help="LONG or SHORT")
    p.add_argument("--size", type=float, required=True, help="Position size in USD")
    p.add_argument("--leverage", type=int, default=None, help="Leverage (1-20)")
    p.add_argument("--confirm", action="store_true", help=CONFIRM_HELP)
    p.set_defaults(func=cmd_agent_open)

    # --- Agent Close (manual order) ---
    p = sub.add_parser("agent-close", help="Close a position")
    p.add_argument("agent_id", type=str)
    p.add_argument("--coin", type=str, required=True, help="BTC, ETH, SOL, HYPE")
    p.add_argument("--confirm", action="store_true", help=CONFIRM_HELP)
    p.set_defaults(func=cmd_agent_close)

    # --- Agent Orders ---
    p = sub.add_parser("agent-orders", help="Manual order history")
    p.add_argument("agent_id", type=str)
    p.add_argument("--limit", type=int, default=20)
    p.set_defaults(func=cmd_agent_orders)

    # --- Agent Withdraw ---
    p = sub.add_parser("agent-withdraw", help="Withdraw funds from agent vault")
    p.add_argument("agent_id", type=str)
    p.add_argument("--to", type=str, required=True, help="Destination 0x... wallet address")
    p.add_argument("--confirm", action="store_true", help=CONFIRM_HELP)
    p.set_defaults(func=cmd_agent_withdraw)

    # --- Agent Backtest ---
    p = sub.add_parser("agent-backtest", help="Run backtest on agent (streaming)")
    p.add_argument("agent_id", type=str)
    p.add_argument("--symbol", type=str, default="BTC", help="Coin: BTC, ETH, SOL, HYPE")
    p.add_argument("--days", type=int, default=30, help="Period in days (7-90)")
    p.add_argument("--initial-balance", type=float, default=10000, help="Starting balance USD")
    p.add_argument("--confirm", action="store_true", help=CONFIRM_HELP)
    p.set_defaults(func=cmd_agent_backtest)

    # --- Agent Backtests (list) ---
    p = sub.add_parser("agent-backtests", help="List past backtests for agent")
    p.add_argument("agent_id", type=str)
    p.add_argument("--limit", type=int, default=10)
    p.set_defaults(func=cmd_agent_backtests)

    # --- Status ---
    p = sub.add_parser("status", help="Check API key status")
    p.set_defaults(func=cmd_status)

    args = parser.parse_args()
    if not args.command:
        parser.print_help()
        sys.exit(1)

    args.func(args)


if __name__ == "__main__":
    main()
```

