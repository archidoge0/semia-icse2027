---
name: probtrade-bot
version: 1.0.0
description: "Autonomous trading bot for Polymarket via prob.trade. Run strategies, manage risk, scan markets. Requires the probtrade skill for API access."
homepage: https://github.com/vlprosvirkin/openclaw-bot-prob-trade
user-invocable: true
metadata: {"openclaw":{"requires":{"bins":["python3"],"skills":["probtrade"]},"emoji":"🤖","install":[{"id":"python3","kind":"brew","formula":"python@3","bins":["python3"],"label":"Install Python 3","os":["darwin","linux"]}]}}
---

# probtrade-bot — Autonomous Polymarket Trading Bot

Autonomous trading bot that uses the [probtrade](https://clawhub.ai/probtrade/prob-trade-polymarket-analytics) skill to trade on Polymarket via [prob.trade](https://app.prob.trade). Includes built-in risk management, pluggable strategies, and dry-run mode.

**Requires:** The `probtrade` skill must be installed and configured with API keys.

## Setup

1. Install and configure the `probtrade` skill first (API key required)
2. Edit `{baseDir}/config.yaml` to set your strategy and risk limits
3. By default, `dry_run: true` — the bot will only log, not trade

## Commands

### Run Bot
Start the autonomous trading loop. Scans markets and places orders every cycle.
```bash
python3 {baseDir}/scripts/bot.py run
```

Override strategy:
```bash
python3 {baseDir}/scripts/bot.py run --strategy pair_arb
```

### Scan Markets
Run a single scan to see what the strategy would do, without placing orders.
```bash
python3 {baseDir}/scripts/bot.py scan
```

### Bot Status
Check balance, positions, open orders, and risk state.
```bash
python3 {baseDir}/scripts/bot.py status
```

### List Strategies
See all available strategies.
```bash
python3 {baseDir}/scripts/bot.py strategies
```

## Built-in Strategies

- **momentum** — Contrarian momentum / mean reversion. Buys markets where YES price dropped significantly in 24h, betting on reversion.
- **pair_arb** — Async pair cost arbitrage. Finds markets where YES + NO price < $0.95, buys the cheaper side for guaranteed profit on resolution.

## Creating Your Own Strategy

1. Create a file in `{baseDir}/lib/strategies/` (e.g. `my_strategy.py`)
2. Implement a class that extends `Strategy`:

```python
from lib.strategy_base import Strategy, Signal, get_yes_price, get_price_change

class MyStrategy(Strategy):
    name = "my_strategy"

    def initialize(self, config):
        self.threshold = config.get("my_param", 0.15)

    def scan(self, markets, positions, balance):
        signals = []
        for m in markets:
            if should_buy(m):
                signals.append(Signal(
                    market=m["condition_id"],
                    side="BUY", outcome="Yes",
                    order_type="LIMIT", amount=5,
                    price=get_yes_price(m),
                    confidence=0.8,
                    reason="My reason"
                ))
        return signals
```

3. Set `strategy: my_strategy` in `config.yaml`
4. Test: `python3 {baseDir}/scripts/bot.py scan --strategy my_strategy`

## Risk Management

The bot enforces risk limits defined in `config.yaml`:
- **max_position_size**: Maximum USDC per single order
- **max_daily_spend**: Total USDC allowed per day
- **max_open_positions**: Maximum concurrent positions
- **max_drawdown_pct**: Circuit breaker — halts all trading if portfolio drops by this %
- **max_consecutive_losses**: Circuit breaker trigger after N losses in a row

## Environment Variables

Override config values via env vars:
- `DRY_RUN=true` — force dry run mode
- `STRATEGY=pair_arb` — override strategy
- `LOOP_INTERVAL=60` — override scan interval
- `PROBTRADE_SKILL_PATH=/path/to/probtrade/lib` — custom path to probtrade skill lib

## Output

All commands output structured data (JSON or formatted text) for easy parsing by AI agents.

## [Additional Markdown]

### README.md

# OpenClaw Trading Bot for Polymarket

Autonomous trading bot for [Polymarket](https://polymarket.com) prediction markets. OpenClaw skill with pluggable strategies, built-in risk management, and dry-run mode.

Powered by [**prob.trade**](https://app.prob.trade) — no private keys, no blockchain complexity. Get an API key and start trading in minutes.

## How It Works

```
Your Strategy (Python class)
        ↓
   Engine + Risk Manager
        ↓
   prob.trade API (HMAC-signed)
        ↓
   Polymarket CLOB (order book)
```

You write a strategy as a simple Python class. The engine runs it on a schedule, checks risk limits, and executes orders through [prob.trade](https://app.prob.trade). All blockchain operations (wallet management, transaction signing, gas) are handled by prob.trade — your bot only makes HTTP calls.

## Quick Start

### 1. Get your prob.trade API key

1. Create an account at [**app.prob.trade**](https://app.prob.trade)
2. Deposit USDC to your trading wallet
3. Go to **Settings → API Keys** → generate a new key
4. Save your `api_key` and `api_secret`

### 2. Install the probtrade skill

```bash
npx clawhub@latest install probtrade
```

Configure `~/.openclaw/skills/probtrade/config.yaml`:
```yaml
api_key: "ptk_live_..."
api_secret: "pts_..."
```

Or use environment variables:
```bash
export PROBTRADE_API_KEY="ptk_live_..."
export PROBTRADE_API_SECRET="pts_..."
```

### 3. Clone and configure

```bash
git clone https://github.com/vlprosvirkin/openclaw-bot-prob-trade.git
cd openclaw-bot-prob-trade
```

Edit `config.yaml`:
```yaml
strategy: momentum       # choose a strategy
dry_run: true            # start safe — logs only, no real orders
loop_interval_sec: 300   # scan every 5 minutes
```

### 4. Run

```bash
# See available strategies
python3 scripts/bot.py strategies

# Preview signals (no orders placed)
python3 scripts/bot.py scan

# Start autonomous trading
python3 scripts/bot.py run

# Check balance and positions
python3 scripts/bot.py status
```

## Built-in Strategies

11 strategies — 8 work out of the box, 3 need external API keys. See [docs/strategies.md](docs/strategies.md) for details.

| Strategy | Type | Description |
|----------|------|-------------|
| `momentum` | Mean Reversion | Buys markets where YES price dropped >10% in 24h |
| `trend_breakout` | Trend Following | Rides rising markets with high volume confirmation |
| `pair_arb` | Arbitrage | Buys when YES + NO < $0.95 — guaranteed profit at resolution |
| `value_investor` | Value Investing | Finds undervalued markets, Kelly criterion sizing |
| `whale_tracking` | Copy Trading | Follows high-winrate wallets from leaderboard |
| `expiration_timing` | Volatility | Trades 24-72h before market resolution |
| `market_making` | Market Making | Two-sided quotes, dynamic spread on volatility |
| `ensemble` | Meta-Strategy | Runs multiple strategies, Byzantine consensus voting |
| `logic_arb` | LLM Arbitrage | Claude/GPT-4 finds correlated market mispricings * |
| `weather_arb` | Data Arbitrage | NOAA forecasts vs market prices * |
| `sentiment` | NLP Divergence | FinBERT social sentiment vs market price * |

\* Requires external API key — see [docs/strategies.md](docs/strategies.md)

## Create Your Own Strategy

Create a file in `lib/strategies/` — the bot discovers it automatically.

```python
# lib/strategies/my_strategy.py
from lib.strategy_base import Strategy, Signal, get_yes_price, get_price_change

class MyStrategy(Strategy):
    name = "my_strategy"  # use this name in config.yaml

    def initialize(self, config):
        """Called once at startup."""
        self.threshold = config.get("my_param", 0.15)

    def scan(self, markets, positions, balance):
        """Called every cycle. Return list of trading signals."""
        signals = []
        for m in markets:
            price = get_yes_price(m)
            drop = get_price_change(m)
            if drop and drop < -self.threshold and price:
                signals.append(Signal(
                    market=m["condition_id"],
                    side="BUY",
                    outcome="Yes",
                    order_type="LIMIT",
                    amount=5,
                    price=price,
                    confidence=0.8,
                    reason=f"Dropped {drop:.0%}, buying dip"
                ))
        return signals
```

Set `strategy: my_strategy` in `config.yaml` and run.

### Helper functions

```python
from lib.strategy_base import (
    get_yes_price,     # → 0.45
    get_no_price,      # → 0.55
    get_price_change,  # → -0.12 (24h absolute change)
    get_liquidity,     # → 8000.0
    get_volume_24h,    # → 12500.0
)
```

### Signal fields

| Field | Type | Description |
|-------|------|-------------|
| `market` | str | Polymarket condition_id |
| `side` | str | `"BUY"` or `"SELL"` |
| `outcome` | str | `"Yes"` or `"No"` |
| `order_type` | str | `"MARKET"` or `"LIMIT"` |
| `amount` | float | USDC to spend |
| `price` | float | Price for LIMIT orders (0.01–0.99) |
| `confidence` | float | 0.0–1.0, strategy's confidence |
| `reason` | str | Human-readable explanation |

## Risk Management

Every signal passes through the risk manager before execution:

```yaml
risk:
  max_position_size: 50      # max $50 per order
  max_daily_spend: 50        # max $50/day total
  max_open_positions: 5      # max 5 positions at once
  max_total_exposure: 0.5    # max 50% of balance in positions
  max_drawdown_pct: 0.30     # STOP ALL if portfolio drops 30%
  max_consecutive_losses: 3  # STOP ALL after 3 losses in a row
  min_balance: 10            # STOP ALL if balance < $10
```

**Circuit Breaker**: `max_drawdown_pct` or `max_consecutive_losses` halts all trading until restart.

## Deploy

See [docs/deployment.md](docs/deployment.md) for the full deployment guide (local, VPS, Docker).

### Local
```bash
python3 scripts/bot.py run
```

### Systemd (VPS)
```bash
sudo cp deploy/openclaw-bot.service /etc/systemd/system/
sudo systemctl enable --now openclaw-bot
```

### Docker
```bash
docker build -f deploy/Dockerfile -t openclaw-bot ../../
docker run -d --name openclaw-bot \
  -e PROBTRADE_API_KEY=ptk_live_... \
  -e PROBTRADE_API_SECRET=pts_... \
  openclaw-bot
```

## Project Structure

```
├── SKILL.md                    # OpenClaw skill definition
├── config.yaml                 # Bot configuration
├── scripts/
│   └── bot.py                  # CLI entry point
├── lib/
│   ├── strategy_base.py        # Strategy interface + helpers
│   ├── risk_manager.py         # Risk checks + circuit breaker
│   ├── engine.py               # Main trading loop
│   └── strategies/             # 11 built-in strategies
│       ├── momentum.py         # #1 Mean reversion
│       ├── trend_breakout.py   # #2 Trend following
│       ├── pair_arb.py         # #3 Pair arbitrage
│       ├── logic_arb.py        # #4 LLM correlation arb
│       ├── market_making.py    # #5 Two-sided spread
│       ├── ensemble.py         # #6 Multi-strategy consensus
│       ├── weather_arb.py      # #7 Weather forecast arb
│       ├── value_investor.py   # #8 Value + Kelly criterion
│       ├── whale_tracking.py   # #9 Smart money tracking
│       ├── sentiment.py        # #10 NLP sentiment divergence
│       └── expiration_timing.py # #11 Near-expiry volatility
├── docs/
│   ├── deployment.md           # Full deployment guide
│   ├── strategies.md           # All 11 strategies reference
│   └── references.md           # 44 research sources
└── deploy/
    ├── Dockerfile
    └── openclaw-bot.service
```

## Requirements

- Python 3.8+
- [prob.trade](https://app.prob.trade) account with API key
- [probtrade](https://clawhub.ai/vlprosvirkin/prob-trade-polymarket-analytics) OpenClaw skill

## Contributing

1. Fork this repo
2. Create your strategy in `lib/strategies/`
3. Test: `python3 scripts/bot.py scan --strategy your_strategy`
4. Submit a PR — share your strategy with the community

## Documentation

- [docs/strategies.md](docs/strategies.md) — all 11 strategies with parameters and config examples
- [docs/deployment.md](docs/deployment.md) — local, VPS, Docker deployment guide
- [docs/references.md](docs/references.md) — curated library of 44 research sources

## Disclaimer

This software is for educational and research purposes. Trading on prediction markets involves financial risk. Past performance does not guarantee future results. Always start with `dry_run: true` and only trade with funds you can afford to lose.

## License

[MIT](LICENSE)

### docs/deployment.md

# Deployment Guide

Complete guide to deploying the OpenClaw Trading Bot — from local testing to production VPS.

## Table of Contents

- [Prerequisites](#prerequisites)
- [Local Development](#local-development)
- [Configuration](#configuration)
- [Running Strategies](#running-strategies)
- [VPS Deployment (systemd)](#vps-deployment-systemd)
- [Docker Deployment](#docker-deployment)
- [External API Keys](#external-api-keys)
- [Monitoring](#monitoring)
- [Troubleshooting](#troubleshooting)
- [Security Hardening](#security-hardening)

---

## Prerequisites

**Required:**
- Python 3.8+ (no pip dependencies — stdlib only)
- [prob.trade](https://app.prob.trade) account with API key and secret
- [probtrade](https://clawhub.ai/vlprosvirkin/prob-trade-polymarket-analytics) OpenClaw skill installed

**Optional (for specific strategies):**
- NOAA API token — for `weather_arb` strategy
- LLM API key (Anthropic or OpenAI) — for `logic_arb` strategy
- FinBERT + Twitter/Reddit API — for `sentiment` strategy

### Install probtrade skill

```bash
npx clawhub@latest install probtrade
```

Or clone manually:
```bash
git clone https://github.com/vlprosvirkin/prob-trade-polymarket-analytics.git openclaw-skill
```

---

## Local Development

### 1. Clone the repo

```bash
git clone https://github.com/vlprosvirkin/openclaw-bot-prob-trade.git
cd openclaw-bot-prob-trade
```

### 2. Set up environment

```bash
cp .env.example .env
```

Edit `.env`:
```bash
PROBTRADE_API_KEY=ptk_live_your_key_here
PROBTRADE_API_SECRET=pts_your_secret_here
```

If the probtrade skill is not in the default location (`../openclaw-skill/lib/`), set the path:
```bash
PROBTRADE_SKILL_PATH=/path/to/openclaw-skill/lib
```

### 3. Verify setup

```bash
# List available strategies
python3 scripts/bot.py strategies

# Check connection to prob.trade
python3 scripts/bot.py status

# Run a single scan (no orders)
python3 scripts/bot.py scan
```

### 4. Start the bot

```bash
# Dry run (default) — logs signals but doesn't place orders
python3 scripts/bot.py run

# Override strategy
python3 scripts/bot.py run --strategy pair_arb

# Override via environment
DRY_RUN=true STRATEGY=momentum python3 scripts/bot.py run
```

### 5. Go live

When you're confident in your strategy, disable dry run:

In `config.yaml`:
```yaml
dry_run: false
```

Or via environment:
```bash
DRY_RUN=false python3 scripts/bot.py run
```

---

## Configuration

### config.yaml

```yaml
# Strategy to run (must match a class name in lib/strategies/)
strategy: momentum

# Safety: true = log only, false = place real orders
dry_run: true

# Seconds between scan cycles (default: 300 = 5 minutes)
loop_interval_sec: 300

# Risk Management
risk:
  max_position_size: 50      # max USDC per single order
  max_total_exposure: 0.5    # max 50% of balance in positions
  stop_loss_pct: 0.20        # 20% stop-loss per position
  max_drawdown_pct: 0.30     # circuit breaker: halt at 30% portfolio loss
  max_daily_spend: 50        # max USDC spent per day
  min_balance: 10            # halt if balance drops below $10
  max_consecutive_losses: 3  # circuit breaker: halt after 3 losses in a row
  max_open_positions: 5      # max concurrent positions

# Strategy-specific parameters (passed to strategy.initialize())
strategy_params:
  order_size: 5              # USDC per order (all strategies)
  drop_threshold: -0.10      # momentum: 10% drop trigger
  take_profit: 0.10          # momentum: 10% profit target
  min_liquidity: 5000        # minimum market liquidity ($)
  min_volume_24h: 1000       # minimum 24h volume ($)
  min_yes_price: 0.10        # skip dead markets
  max_yes_price: 0.85        # skip overpriced markets
  target_sum: 0.95           # pair_arb: YES+NO threshold
```

### Environment variables

All config values can be overridden via environment:

| Variable | Description | Example |
|----------|-------------|---------|
| `PROBTRADE_API_KEY` | prob.trade API key | `ptk_live_abc123` |
| `PROBTRADE_API_SECRET` | prob.trade API secret | `pts_xyz789` |
| `PROBTRADE_SKILL_PATH` | Path to probtrade skill lib/ | `/opt/openclaw-skill/lib` |
| `DRY_RUN` | Override dry_run setting | `true` / `false` |
| `STRATEGY` | Override strategy name | `pair_arb` |
| `LOOP_INTERVAL` | Override loop interval (seconds) | `600` |
| `LLM_PROVIDER` | LLM provider for logic_arb | `anthropic` / `openai` |
| `LLM_API_KEY` | LLM API key | `sk-...` |
| `LLM_MODEL` | LLM model name | `claude-sonnet-4-20250514` |
| `NOAA_API_TOKEN` | NOAA API token for weather_arb | `abc123` |

---

## Running Strategies

### Quick reference

```bash
# See all 11 strategies
python3 scripts/bot.py strategies

# Test any strategy with a single scan
python3 scripts/bot.py scan --strategy momentum
python3 scripts/bot.py scan --strategy pair_arb
python3 scripts/bot.py scan --strategy trend_breakout
python3 scripts/bot.py scan --strategy value_investor
python3 scripts/bot.py scan --strategy whale_tracking
python3 scripts/bot.py scan --strategy expiration_timing
python3 scripts/bot.py scan --strategy market_making
python3 scripts/bot.py scan --strategy logic_arb
python3 scripts/bot.py scan --strategy weather_arb
python3 scripts/bot.py scan --strategy sentiment
python3 scripts/bot.py scan --strategy ensemble
```

### Strategy categories

**Works out of the box** (no external APIs):
- `momentum` — mean reversion on breaking markets
- `pair_arb` — YES+NO arbitrage
- `trend_breakout` — ride rising markets
- `value_investor` — buy undervalued (heuristic mode)
- `whale_tracking` — follow smart money signals
- `expiration_timing` — trade near-expiry volatility
- `market_making` — two-sided spread capture
- `ensemble` — combines multiple strategies with consensus voting

**Requires external API keys:**
- `logic_arb` — needs LLM API (Anthropic or OpenAI)
- `weather_arb` — needs NOAA API token
- `sentiment` — needs FinBERT + social media API (stub)

### Strategy-specific config examples

**Momentum (conservative):**
```yaml
strategy: momentum
strategy_params:
  drop_threshold: -0.15    # only big drops
  min_liquidity: 10000     # high liquidity only
  min_volume_24h: 5000
  order_size: 3            # small orders
```

**Pair Arbitrage (aggressive):**
```yaml
strategy: pair_arb
strategy_params:
  target_sum: 0.97         # tighter threshold
  min_liquidity: 3000
  min_volume_24h: 2000
  order_size: 10           # bigger positions
```

**Ensemble (3-strategy consensus):**
```yaml
strategy: ensemble
strategy_params:
  sub_strategies: momentum,trend_breakout,value_investor
  quorum: 0.6              # 2/3 must agree
  order_size: 5
  # params below passed to all sub-strategies too
  min_liquidity: 5000
  min_volume_24h: 3000
```

**Logic Arbitrage (with Claude):**
```yaml
strategy: logic_arb
strategy_params:
  llm_provider: anthropic
  llm_api_key: sk-ant-...        # or set LLM_API_KEY env var
  llm_model: claude-sonnet-4-20250514
  min_confidence: 0.90
  min_spread: 0.05
  search_limit: 20
  order_size: 5
```

---

## VPS Deployment (systemd)

### 1. Prepare the server

Ubuntu 22.04+ or Debian 12+ recommended. Minimum: 1 vCPU, 512MB RAM.

```bash
# Create deploy user
sudo useradd -m -s /bin/bash deploy

# Install Python (usually pre-installed)
sudo apt update
sudo apt install -y python3

# Create app directory
sudo mkdir -p /opt/openclaw-bot
sudo chown deploy:deploy /opt/openclaw-bot
```

### 2. Deploy code

```bash
# As deploy user
sudo -u deploy -i

# Clone repos
cd /opt
git clone https://github.com/vlprosvirkin/openclaw-bot-prob-trade.git openclaw-bot
git clone https://github.com/vlprosvirkin/prob-trade-polymarket-analytics.git openclaw-skill

# Or copy from local machine
# scp -r openclaw-bot-prob-trade/ user@server:/opt/openclaw-bot/
# scp -r openclaw-skill/ user@server:/opt/openclaw-skill/
```

### 3. Configure

```bash
cd /opt/openclaw-bot

# Create .env
cat > .env << 'EOF'
PROBTRADE_API_KEY=ptk_live_your_key
PROBTRADE_API_SECRET=pts_your_secret
PROBTRADE_SKILL_PATH=/opt/openclaw-skill/lib
DRY_RUN=true
EOF

# Secure .env
chmod 600 .env

# Edit config.yaml for your strategy
nano config.yaml
```

### 4. Test

```bash
cd /opt/openclaw-bot
python3 scripts/bot.py status
python3 scripts/bot.py scan
```

### 5. Install systemd service

```bash
sudo cp /opt/openclaw-bot/deploy/openclaw-bot.service /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable openclaw-bot
sudo systemctl start openclaw-bot
```

### 6. Manage

```bash
# Check status
sudo systemctl status openclaw-bot

# View logs
sudo journalctl -u openclaw-bot -f

# View last 100 lines
sudo journalctl -u openclaw-bot -n 100

# Restart after config changes
sudo systemctl restart openclaw-bot

# Stop
sudo systemctl stop openclaw-bot
```

### 7. Update

```bash
cd /opt/openclaw-bot
git pull
sudo systemctl restart openclaw-bot
```

---

## Docker Deployment

### Build

The Dockerfile expects both repos at the same parent directory level:

```
parent/
├── openclaw-bot-prob-trade/    # this repo
└── openclaw-skill/             # probtrade skill
```

```bash
cd parent/
docker build -f openclaw-bot-prob-trade/deploy/Dockerfile -t openclaw-bot .
```

### Run

```bash
docker run -d \
  --name openclaw-bot \
  --restart unless-stopped \
  -e PROBTRADE_API_KEY=ptk_live_your_key \
  -e PROBTRADE_API_SECRET=pts_your_secret \
  -e DRY_RUN=true \
  openclaw-bot
```

### With custom config

```bash
docker run -d \
  --name openclaw-bot \
  --restart unless-stopped \
  -v /path/to/my-config.yaml:/app/config.yaml:ro \
  -v /path/to/.env:/app/.env:ro \
  openclaw-bot
```

### Manage

```bash
# Logs
docker logs -f openclaw-bot

# Stop
docker stop openclaw-bot

# Restart with new config
docker restart openclaw-bot

# Remove and recreate
docker rm -f openclaw-bot
docker run -d ... openclaw-bot
```

### Docker Compose

```yaml
# docker-compose.yml
version: "3.8"
services:
  openclaw-bot:
    build:
      context: ../
      dockerfile: openclaw-bot-prob-trade/deploy/Dockerfile
    container_name: openclaw-bot
    restart: unless-stopped
    env_file:
      - .env
    volumes:
      - ./config.yaml:/app/config.yaml:ro
```

```bash
docker compose up -d
docker compose logs -f
```

---

## External API Keys

### NOAA (weather_arb strategy)

1. Go to https://www.weather.gov/documentation/services-web-api
2. Get a free API token (no registration required for basic access)
3. Add to `.env`:
   ```
   NOAA_API_TOKEN=your_token
   ```
4. Or in `config.yaml`:
   ```yaml
   strategy_params:
     noaa_api_token: your_token
   ```

**Note:** The `weather_arb` strategy includes a `_get_forecast_probability()` stub. You need to implement the NOAA API integration for your specific weather markets. See the docstring in `lib/strategies/weather_arb.py` for examples.

### LLM API (logic_arb strategy)

**Anthropic (Claude):**
1. Get API key at https://console.anthropic.com
2. Add to `.env`:
   ```
   LLM_PROVIDER=anthropic
   LLM_API_KEY=sk-ant-your-key
   LLM_MODEL=claude-sonnet-4-20250514
   ```

**OpenAI (GPT-4):**
1. Get API key at https://platform.openai.com
2. Add to `.env`:
   ```
   LLM_PROVIDER=openai
   LLM_API_KEY=sk-your-key
   LLM_MODEL=gpt-4o-mini
   ```

### Social media (sentiment strategy)

The `sentiment` strategy is a documented stub. To use it:

1. Install dependencies: `pip install transformers torch tweepy`
2. Get Twitter API bearer token at https://developer.twitter.com
3. Override `_analyze_sentiment()` in a subclass — see docstring in `lib/strategies/sentiment.py` for FinBERT + Twitter example

---

## Monitoring

### Log output

All logging goes to stdout/stderr. In production:

```bash
# systemd: journald
sudo journalctl -u openclaw-bot -f

# Docker
docker logs -f openclaw-bot

# Filter by level
sudo journalctl -u openclaw-bot -p warning
```

### Key log messages to watch

```
# Normal operation
Engine started [DRY RUN] — interval 300s
Balance: $45.00 | Positions: 2 | Orders: 1
Strategy produced 3 signal(s)
Cycle done: 3 signals, 2 orders placed

# Risk limits hit
Trading blocked: Daily spend $50.00 >= limit $50.00
Signal rejected: Amount $10.00 > max position $5.00

# Circuit breaker
CIRCUIT BREAKER: 3 consecutive losses
Trading blocked: Max drawdown 31.2% >= 30.0% — CIRCUIT BREAKER
```

### Health check

Create a simple health check script:

```bash
#!/bin/bash
# health-check.sh
STATUS=$(python3 /opt/openclaw-bot/scripts/bot.py status 2>/dev/null)
if echo "$STATUS" | grep -q '"trading_ready": true'; then
    echo "OK"
    exit 0
else
    echo "UNHEALTHY: $STATUS"
    exit 1
fi
```

### Cron-based restart on failure

```bash
# /etc/cron.d/openclaw-bot-watchdog
*/5 * * * * root systemctl is-active openclaw-bot || systemctl restart openclaw-bot
```

---

## Troubleshooting

### "Could not fetch trading state"

**Cause:** Cannot connect to prob.trade API.

**Fix:**
1. Check API keys in `.env`: `PROBTRADE_API_KEY` and `PROBTRADE_API_SECRET`
2. Check probtrade skill path: `PROBTRADE_SKILL_PATH`
3. Test manually: `python3 scripts/bot.py status`

### "Trading not ready (wallet not set up)"

**Cause:** prob.trade wallet is not fully set up.

**Fix:**
1. Go to [app.prob.trade](https://app.prob.trade)
2. Complete wallet setup (deposit USDC)
3. Verify at **Settings > API Keys** that the key is active

### "Strategy 'X' not found"

**Cause:** Strategy name in config doesn't match any class in `lib/strategies/`.

**Fix:**
1. Run `python3 scripts/bot.py strategies` to see available names
2. Check that your strategy file has `name = "your_name"` matching what you put in config
3. Check for import errors: `python3 -c "from lib.strategies import list_strategies; print(list_strategies())"`

### "No signals found"

**Cause:** Strategy filters are too strict, or no markets match criteria.

**Fix:**
1. Lower thresholds in `config.yaml`:
   - `drop_threshold: -0.05` (momentum)
   - `min_liquidity: 1000`
   - `min_volume_24h: 500`
2. Check if markets are available: `python3 scripts/bot.py scan`

### Circuit breaker activated

**Cause:** Hit `max_consecutive_losses` or `max_drawdown_pct`.

**Fix:**
1. Check logs: `journalctl -u openclaw-bot | grep "CIRCUIT BREAKER"`
2. Review strategy performance
3. Restart the bot to reset circuit breaker:
   ```bash
   sudo systemctl restart openclaw-bot
   ```
4. Consider adjusting risk limits or switching strategy

### "No LLM API key configured" (logic_arb)

**Fix:** Set environment variables:
```bash
export LLM_PROVIDER=anthropic
export LLM_API_KEY=sk-ant-your-key
```

### Python version issues

```bash
python3 --version  # Need 3.8+
```

If your system has an older Python, install a newer version:
```bash
# Ubuntu/Debian
sudo apt install python3.11

# Use specific version
python3.11 scripts/bot.py run
```

### Permission denied on .env

```bash
chmod 600 /opt/openclaw-bot/.env
chown deploy:deploy /opt/openclaw-bot/.env
```

---

## Security Hardening

### API key protection

- Never commit `.env` files (already in `.gitignore`)
- Set strict permissions: `chmod 600 .env`
- Use environment variables instead of config file for secrets
- Rotate API keys periodically at [app.prob.trade](https://app.prob.trade)

### systemd hardening

The included service file (`deploy/openclaw-bot.service`) already applies:

- `NoNewPrivileges=yes` — prevents privilege escalation
- `ProtectSystem=strict` — read-only filesystem except allowed paths
- `ReadWritePaths=/opt/openclaw-bot/logs` — only logs dir is writable
- Runs as `deploy` user (not root)

### Network security

- The bot only makes outbound HTTPS connections to prob.trade
- No incoming ports need to be opened
- Consider using a firewall to restrict outbound traffic:
  ```bash
  # Allow only prob.trade API
  sudo ufw default deny outgoing
  sudo ufw allow out to any port 443
  sudo ufw enable
  ```

### Docker security

```bash
# Run as non-root
docker run --user 1000:1000 ...

# Read-only filesystem
docker run --read-only --tmpfs /tmp ...

# Drop all capabilities
docker run --cap-drop ALL ...

# No network except what's needed
docker run --network=bridge ...
```

### Dry run first

Always start with `dry_run: true` on a new deployment. Monitor logs for at least 24 hours before switching to live trading.

### Start small

Begin with small order sizes and strict risk limits:
```yaml
risk:
  max_position_size: 5       # $5 per order
  max_daily_spend: 10        # $10/day max
  max_open_positions: 2      # only 2 positions
strategy_params:
  order_size: 2              # $2 per trade
```

Scale up gradually as you gain confidence in the strategy.

### docs/references.md

# References: Autonomous Trading on Polymarket

Curated library of research, tools, and frameworks for building trading bots on Polymarket with OpenClaw and prob.trade.

Based on the research article: [Autonomous Trading on Polymarket: Architecture, Strategies, and Deployment](https://prob.trade/blog/autonomous-polymarket-trading-architecture)

---

## Polymarket Architecture & API

1. [The Polymarket API: Architecture, Endpoints, and Use Cases](https://medium.com/@gwrx2005/the-polymarket-api-architecture-endpoints-and-use-cases-f1d88fa6c1bf) — Three-layer architecture overview: Gamma API, CLOB, on-chain settlement.

2. [What is Polymarket?](https://docs.polymarket.com/) — Official documentation. Conditional Token Framework (CTF), YES/NO token mechanics, price = probability.

3. [Fetching Market Data](https://docs.polymarket.com/quickstart/fetching-data) — Gamma API endpoints for market discovery, filtering by category, condition_id mapping.

4. [Developer Quickstart](https://docs.polymarket.com/quickstart/overview) — CLOB REST endpoints, WebSocket subscriptions (`wss://ws-subscriptions-clob.polymarket.com`), real-time orderbook.

5. [Trades Overview](https://docs.polymarket.com/developers/CLOB/trades/trades-overview) — Order lifecycle, RETRYING/FAILED states, block reorg considerations.

6. [Trading](https://docs.polymarket.com/developers/market-makers/trading) — EIP-712 signing, order structure, fee rate BPS, maker/taker amounts.

7. [Code Examples for Polymarket](https://github.com/Polymarket/examples) — Official example code for interacting with Polymarket smart contracts and CLOB.

---

## OpenClaw Framework

8. [OpenClaw (Formerly Clawdbot & Moltbot) Explained](https://milvusio.medium.com/openclaw-formerly-clawdbot-moltbot-explained-a-complete-guide-to-the-autonomous-ai-agent-9209659c2b8b) — Complete guide to the autonomous AI agent framework.

9. [From Clawdbot to Moltbot to OpenClaw: How to Command the World's Most Viral AI Agent](https://medium.com/@ryanshrott/from-clawdbot-to-moltbot-to-openclaw-how-to-command-the-worlds-most-viral-ai-agent-8944a76f8f67) — Skill system, SKILL.md format, script architecture.

10. [OpenClaw GitHub Repository](https://github.com/openclaw/openclaw) — Source code, installation, daemon mode, configuration.

11. [ClawHub Skill Directory](https://github.com/openclaw/clawhub) — Official skill registry. How to publish and discover skills.

12. [Awesome OpenClaw Skills](https://github.com/VoltAgent/awesome-openclaw-skills) — Community-curated collection of OpenClaw skills.

13. [How to Set Up OpenClaw on a Private Server](https://www.hostinger.com/tutorials/how-to-set-up-openclaw) — VPS deployment guide. Node.js 22+, systemd daemon, security hardening.

14. [Running OpenClaw in Docker](https://til.simonwillison.net/llms/openclaw-docker) — Containerized deployment pattern.

15. [From Clawdbot to Moltbot to OpenClaw: Why This AI Agent Grew Up](https://medium.com/@munish.munagala/from-clawdbot-to-moltbot-to-openclaw-why-this-ai-agent-grew-up-instead-of-burning-out-005189861ff3) — Architecture evolution and design decisions.

---

## Trading Strategies & Implementations

### Momentum & Contrarian

16. [+1,560% ROI With OpenClaw Polymarket Trading (prompt included!)](https://www.youtube.com/watch?v=YknxNkTgNWk) — AI Contrarian Momentum and TBO Trend Breakout on 15m/1h crypto markets. ADX, Bollinger Bands, circuit breaker after 3 losses. $20 position cap.

17. [AI Agents For Polymarket (Free & Open Source)](https://www.youtube.com/watch?v=CDAw8ReKmns) — Whale tracking, expiration timing volatility, social sentiment divergence strategies.

### Arbitrage

18. [Inside the Mind of a Polymarket BOT](https://coinsbench.com/inside-the-mind-of-a-polymarket-bot-3184e9481f0a) — Asynchronous pair cost arbitrage. Buying YES + NO when combined cost < $1.00.

19. [ent0n29/polybot](https://github.com/ent0n29/polybot) — MIT. Reverse-engineered Polymarket strategies. Position management module, executor service for low-latency orders.

20. [chainstacklabs/polyclaw](https://github.com/chainstacklabs/polyclaw) — MIT. Logic arbitrage skill for OpenClaw. LLM finds contradictions between correlated markets. Tier 1 (>95% confidence) = near-arbitrage.

### Market Making

21. [Dynamic Spread Market Making Strategy](https://medium.com/@FMZQuant/dynamic-spread-market-making-strategy-74e279d148dd) — SMA/EMA-based fair price, dynamic spread widening on volatility, inventory skew management.

22. [gigi0500/polymarket-market-maker-bot](https://github.com/gigi0500/polymarket-market-maker-bot) — Market making bot architecture for Polymarket CLOB.

23. [lorine93s/polymarket-market-maker-bot](https://github.com/lorine93s/polymarket-market-maker-bot) — Production-ready market maker. Inventory management, cancel/replace cycles, automated risk controls.

### Multi-Agent & Ensemble

24. [neural-trader (NPM)](https://www.npmjs.com/package/neural-trader) — 7-agent ensemble with Byzantine consensus (5/7 quorum for trade entry). News, sentiment, on-chain, risk agents.

### Value Investing & AI-Driven

25. [randomness11/probablyprofit](https://github.com/randomness11/probablyprofit) — MIT. AI-powered trading framework. LLM estimates fair probability, buys when market undervalues by 20%+. Kelly criterion sizing, multi-model consensus (Claude, GPT-4, Gemini).

26. [ProbablyProfit Releases](https://github.com/randomness11/probablyprofit/releases) — Config.yaml pattern: agent/risk/platforms sections. Docker Compose deployment.

### Weather & Domain-Specific

27. [Weather Trading Bots Making $24,000 on Polymarket](https://blog.devgenius.io/found-the-weather-trading-bots-quietly-making-24-000-on-polymarket-and-built-one-myself-for-free-120bd34d6f09) — NOAA/ECMWF forecast vs market price delta. 15%+ divergence trigger.

### Whale Tracking & Copy Trading

28. [NYTEMODEONLY/polyterm](https://github.com/NYTEMODEONLY/polyterm) — Polymarket terminal. Wallet tracking, smart money detection, crypto 15m market data. `polyterm wallets --type smart`.

29. [Awesome Prediction Market Tools](https://github.com/aarora4/Awesome-Prediction-Market-Tools) — Curated list: AI agents, analytics, APIs, dashboards, copy trading, alerting.

### NLP & Sentiment

30. [Predicting Market Sentiment with Social Media: A Deep Learning Approach](https://medium.datadriveninvestor.com/predicting-market-sentiment-with-social-media-a-deep-learning-approach-to-fintech-trading-91993eca0af4) — FinBERT for social sentiment classification.

31. [Step-by-Step DIY Guide: Hugging Face FinBERT AI Model Setup for News Sentiment](https://medium.datadriveninvestor.com/step-by-step-diy-guide-hugging-face-finbert-ai-model-setup-for-news-sentiment-779c62f58b16) — FinBERT setup guide for sentiment analysis pipelines.

---

## Infrastructure & Deployment

32. [How to Setup a Polymarket Bot: Step-by-Step Guide](https://www.quantvps.com/blog/setup-polymarket-trading-bot) — VPS requirements: 2 vCPU, 4 GB RAM, 20 GB SSD for basic setup. 8+ vCPU for ensembles.

33. [Automated Trading on Polymarket: Bots, Arbitrage & Execution](https://www.quantvps.com/blog/automated-trading-polymarket) — Rate limiting, slippage, exponential backoff, WebSocket vs REST.

---

## Security

34. [Researchers Find 341 Malicious ClawHub Skills Stealing Data from OpenClaw Users](https://thehackernews.com/2026/02/researchers-find-341-malicious-clawhub.html) — ClawHavoc supply-chain attack. 12% of ClawHub skills contained malware. Atomic Stealer (AMOS) targeting crypto wallets.

35. [Helpful Skills or Hidden Payloads? Bitdefender Labs on OpenClaw Malicious Skills](https://www.bitdefender.com/en-us/blog/labs/helpful-skills-or-hidden-payloads-bitdefender-labs-dives-deep-into-the-openclaw-malicious-skill-trap) — Attack vectors: fake pre-requisites in SKILL.md, obfuscated bash scripts via glot.io, Base64-encoded payloads.

36. [Key OpenClaw Risks | Kaspersky](https://www.kaspersky.com/blog/moltbot-enterprise-risk-management/55317/) — Enterprise risk management for OpenClaw deployments. Prompt injection, filesystem access.

37. [Securing OpenClaw Agents From ClawHavoc Supply-Chain Attacks](https://www.aryaka.com/blog/securing-openclaw-agents-clawhavoc-supply-chain-attack-ai-secure-protection/) — Sandboxing, Docker isolation, `agents.defaults.sandbox.mode: "non-main"`.

38. [Technical Advisory: OpenClaw Exploitation in Enterprise Networks](https://businessinsights.bitdefender.com/technical-advisory-openclaw-exploitation-enterprise-networks) — C2 server patterns, detection signatures, mitigation strategies.

39. [OpenClaw's 180K-Star Marketplace Was 12% Malware](https://www.pixee.ai/weekly-briefings/openclaw-malware-ai-agent-trust-2026-02-11) — Analysis of malware distribution in skill ecosystem.

40. [Trellix Insights Preview on OpenClaw Threats](https://www.trellix.com/advanced-research-center/insights-preview/) — Threat intelligence on AI agent exploitation.

---

## prob.trade

41. [prob.trade Dashboard](https://app.prob.trade) — Create account, deposit USDC, generate API keys.
42. [prob.trade Trading API Reference](https://prob.trade/docs/trading-api) — HMAC authentication, order placement, positions, balance endpoints.
43. [prob.trade Public Analytics API](https://prob.trade/docs/public-api) — Market search, breaking markets, hot markets, top traders.
44. [probtrade OpenClaw Skill on ClawHub](https://clawhub.ai/probtrade/prob-trade-polymarket-analytics) — Install and configure the API access skill.

### docs/strategies.md

# Strategy Reference

All 11 built-in trading strategies. Each runs as a standalone Python class — pick one in `config.yaml` or combine them with the `ensemble` meta-strategy.

## Table of Contents

| # | Strategy | Type | External API | Complexity |
|---|----------|------|:---:|:---:|
| 1 | [momentum](#1-momentum) | Mean Reversion | - | Easy |
| 2 | [trend_breakout](#2-trend_breakout) | Trend Following | - | Easy |
| 3 | [pair_arb](#3-pair_arb) | Arbitrage | - | Easy |
| 4 | [logic_arb](#4-logic_arb) | LLM Arbitrage | LLM | Hard |
| 5 | [market_making](#5-market_making) | Market Making | - | Medium |
| 6 | [ensemble](#6-ensemble) | Meta-Strategy | - | Medium |
| 7 | [weather_arb](#7-weather_arb) | Data Arbitrage | NOAA | Medium |
| 8 | [value_investor](#8-value_investor) | Value Investing | - | Medium |
| 9 | [whale_tracking](#9-whale_tracking) | Copy Trading | - | Easy |
| 10 | [sentiment](#10-sentiment) | NLP Divergence | FinBERT | Hard |
| 11 | [expiration_timing](#11-expiration_timing) | Volatility | - | Easy |

---

## 1. momentum

**AI Contrarian Momentum** — mean reversion on breaking markets.

**Idea:** When a market drops sharply (panic selling), buy the dip betting on price recovery. Contrarian bet against the crowd during overreaction.

**How it works:**
1. Fetches breaking markets from prob.trade (biggest 24h price drops)
2. Filters by: drop >= threshold, minimum liquidity, minimum volume, price in range
3. BUY YES at current price — confidence scales with drop magnitude

**Parameters:**

| Parameter | Default | Description |
|-----------|---------|-------------|
| `drop_threshold` | -0.10 | Minimum 24h price drop (absolute) |
| `take_profit` | 0.10 | Target price rise for exit |
| `min_liquidity` | 5000 | Minimum market liquidity ($) |
| `min_volume_24h` | 1000 | Minimum 24h volume ($) |
| `min_yes_price` | 0.10 | Skip dead markets |
| `max_yes_price` | 0.85 | Skip overpriced markets |
| `order_size` | 5 | USDC per order |

**Config example:**
```yaml
strategy: momentum
strategy_params:
  drop_threshold: -0.10
  min_liquidity: 5000
  min_volume_24h: 1000
  order_size: 5
```

**When to use:** High-volatility periods, breaking news events. Works best on markets that overreact to short-term news.

---

## 2. trend_breakout

**TBO Trend Breakout** — ride the momentum.

**Idea:** Opposite of momentum. When a market is rising with high volume, the trend is likely to continue. Follow the momentum instead of betting against it.

**How it works:**
1. Finds markets with positive 24h price change (rising)
2. Filters for high volume (confirms real momentum, not noise)
3. BUY YES on rising markets — confidence = volume + price change
4. Target quick exit — capture the impulse, don't hold

**Parameters:**

| Parameter | Default | Description |
|-----------|---------|-------------|
| `rise_threshold` | 0.08 | Minimum 24h price rise |
| `min_volume_24h` | 5000 | High volume confirms momentum |
| `min_liquidity` | 3000 | Need liquidity to enter/exit |
| `max_yes_price` | 0.80 | Don't buy near certainty |
| `min_yes_price` | 0.20 | Skip noise |
| `order_size` | 5 | USDC per order |

**Config example:**
```yaml
strategy: trend_breakout
strategy_params:
  rise_threshold: 0.08
  min_volume_24h: 5000
  order_size: 5
```

**When to use:** Trending markets with sustained volume. Works best on election/sports markets where new information shifts consensus.

---

## 3. pair_arb

**Async Pair Cost Arbitrage** — guaranteed profit from mispricing.

**Idea:** On Polymarket, YES + NO tokens always resolve to $1.00. If you can buy both for less than $1.00, you profit regardless of outcome.

**How it works:**
1. Scans markets where YES price + NO price < target (e.g., $0.95)
2. Buys the cheaper side
3. Over time, accumulates both sides at below $1.00 total cost
4. Guaranteed profit when the market resolves

**Parameters:**

| Parameter | Default | Description |
|-----------|---------|-------------|
| `target_sum` | 0.95 | Max combined YES+NO price to enter |
| `min_liquidity` | 5000 | Minimum market liquidity ($) |
| `min_volume_24h` | 2000 | Minimum 24h volume ($) |
| `order_size` | 5 | USDC per order |

**Config example:**
```yaml
strategy: pair_arb
strategy_params:
  target_sum: 0.95
  min_liquidity: 5000
  order_size: 5
```

**When to use:** Always. This is a low-risk strategy that works in any market condition. Spreads are rare on popular markets but common on new or low-volume ones.

---

## 4. logic_arb

**Logic Arbitrage (PolyClaw)** — LLM finds correlated markets.

**Idea:** Use an LLM (Claude, GPT-4) to find logical relationships between markets. If "A wins election" implies "Party B loses majority", their prices should be consistent. Trade the inconsistencies.

**How it works:**
1. Fetches active markets from prob.trade
2. Sends market questions to LLM for correlation analysis
3. LLM returns pairs with relationship type ("implies" or "contradicts") and confidence
4. Checks if prices are inconsistent with the logical relationship
5. Builds trades to exploit the mismatch

**Requires:** LLM API key (Anthropic or OpenAI)

**Parameters:**

| Parameter | Default | Description |
|-----------|---------|-------------|
| `min_confidence` | 0.90 | LLM must be 90%+ confident in correlation |
| `min_spread` | 0.05 | Minimum price inconsistency to trade |
| `search_limit` | 20 | Markets to analyze per cycle |
| `order_size` | 5 | USDC per order |
| `llm_provider` | "" | `"anthropic"` or `"openai"` |
| `llm_api_key` | "" | API key (or set `LLM_API_KEY` env var) |
| `llm_model` | "" | Model name |

**Config example (Claude):**
```yaml
strategy: logic_arb
strategy_params:
  llm_provider: anthropic
  llm_api_key: sk-ant-your-key
  llm_model: claude-sonnet-4-20250514
  min_confidence: 0.90
  min_spread: 0.05
  search_limit: 20
  order_size: 5
```

**Config example (OpenAI):**
```yaml
strategy: logic_arb
strategy_params:
  llm_provider: openai
  llm_api_key: sk-your-key
  llm_model: gpt-4o-mini
  min_confidence: 0.90
  order_size: 5
```

**When to use:** During events with multiple related markets (elections, geopolitical events). Requires LLM API costs — approximately $0.01-0.05 per cycle.

---

## 5. market_making

**Dynamic Spread Market Making** — provide two-sided liquidity.

**Idea:** Place buy orders below mid-price and sell orders above mid-price. Capture the bid-ask spread as profit. Widen spread during volatile periods.

**How it works:**
1. Finds liquid, high-volume markets
2. Calculates mid-price from YES and NO prices
3. Places BUY at mid - spread/2, SELL at mid + spread/2
4. Widens spread when market is volatile (24h price change > 5%)
5. Tracks inventory — stops buying if too exposed to one side

**Parameters:**

| Parameter | Default | Description |
|-----------|---------|-------------|
| `base_spread` | 0.04 | Base spread width (each side from mid) |
| `volatility_mult` | 2.0 | Spread multiplier when volatile |
| `min_liquidity` | 5000 | Only liquid markets |
| `min_volume_24h` | 5000 | Active markets only |
| `order_size` | 5 | USDC per side |
| `max_inventory` | 3 | Max positions in one market |

**Config example:**
```yaml
strategy: market_making
strategy_params:
  base_spread: 0.04
  volatility_mult: 2.0
  min_liquidity: 5000
  min_volume_24h: 5000
  order_size: 5
  max_inventory: 3
```

**When to use:** Stable, liquid markets. Best when markets are range-bound. Not suitable for trending or volatile markets. Note: production market-makers need sub-second execution — this simplified version runs on the scan interval.

---

## 6. ensemble

**Multi-Agent Ensemble (Swarm)** — Byzantine consensus voting.

**Idea:** Run multiple strategies simultaneously. Only trade when a quorum agrees — protects against single-strategy failures and LLM hallucinations.

**How it works:**
1. Initializes multiple sub-strategies
2. Each sub-strategy independently scans markets and produces signals
3. Groups votes by (market, side, outcome)
4. Only passes signals where quorum is reached (e.g., 3/5 strategies agree)
5. Aggregates confidence, picks best price, combines reasons

**Parameters:**

| Parameter | Default | Description |
|-----------|---------|-------------|
| `sub_strategies` | `momentum,trend_breakout,value_investor` | Comma-separated strategy names |
| `quorum` | 0.6 | Fraction of strategies that must agree |
| `order_size` | 5 | USDC per order (overrides sub-strategies) |

**Config example (5-strategy consensus):**
```yaml
strategy: ensemble
strategy_params:
  sub_strategies: momentum,trend_breakout,value_investor,pair_arb,whale_tracking
  quorum: 0.6          # 3/5 must agree
  order_size: 5
  # shared params for sub-strategies
  min_liquidity: 5000
  min_volume_24h: 3000
```

**Config example (3-strategy strict):**
```yaml
strategy: ensemble
strategy_params:
  sub_strategies: momentum,pair_arb,expiration_timing
  quorum: 1.0          # all 3 must agree
  order_size: 3
```

**When to use:** When you want maximum safety. Consensus reduces false signals but also reduces trading frequency. Good for live trading with real money.

---

## 7. weather_arb

**Weather Forecast Arbitrage** — NOAA forecast vs market price.

**Idea:** Official weather forecasts (NOAA, ECMWF) are more accurate than crowd predictions on Polymarket. Trade when the forecast probability diverges from market price.

**How it works:**
1. Searches prob.trade for weather-related markets (temperature, hurricane, snow, etc.)
2. Fetches official forecast data from NOAA API
3. Compares forecast probability vs market YES price
4. Trades when divergence exceeds threshold (15%+)

**Requires:** NOAA API token (free)

**Note:** The `_get_forecast_probability()` method is a documented stub. You need to implement the NOAA integration for your specific weather markets.

**Parameters:**

| Parameter | Default | Description |
|-----------|---------|-------------|
| `min_delta` | 0.15 | Minimum forecast-price divergence |
| `search_keywords` | `temperature,weather,heat,cold,snow,hurricane` | Keywords to search |
| `noaa_api_token` | "" | NOAA token (or `NOAA_API_TOKEN` env var) |
| `order_size` | 5 | USDC per order |

**Config example:**
```yaml
strategy: weather_arb
strategy_params:
  noaa_api_token: your_token
  min_delta: 0.15
  search_keywords: temperature,weather,hurricane
  order_size: 5
```

**Implementation guide:**

Override `_get_forecast_probability()` to integrate with NOAA:
```python
# lib/strategies/my_weather.py
from lib.strategies.weather_arb import WeatherArbStrategy

class MyWeatherStrategy(WeatherArbStrategy):
    name = "my_weather"

    def _get_forecast_probability(self, question):
        # 1. Parse location from question (e.g., "NYC temperature above 90°F")
        # 2. Call NOAA: GET https://api.weather.gov/gridpoints/{office}/{x},{y}/forecast
        # 3. Extract probability from forecast data
        # 4. Return float 0.0-1.0
        pass
```

---

## 8. value_investor

**Value Investor** — buy undervalued markets.

**Idea:** Estimate the "fair" probability of an event and buy when the market price is significantly lower. Uses Kelly criterion for position sizing.

**How it works:**
1. Scans markets with good fundamentals (volume, liquidity)
2. Estimates fair value using heuristic (or LLM — see override)
3. Buys when market price is below fair value by `value_gap`
4. Uses quarter-Kelly criterion for position sizing

**Default heuristic:** If price recently dropped but volume is high, the drop may be an overreaction. Fair value = current price + (recovery adjustment).

**Parameters:**

| Parameter | Default | Description |
|-----------|---------|-------------|
| `value_gap` | 0.15 | Minimum gap between fair value and price |
| `min_volume_24h` | 3000 | Minimum volume |
| `min_liquidity` | 5000 | Minimum liquidity |
| `order_size` | 5 | Max USDC per order |
| `kelly_fraction` | 0.25 | Fraction of Kelly criterion (quarter-Kelly) |

**Config example:**
```yaml
strategy: value_investor
strategy_params:
  value_gap: 0.15
  kelly_fraction: 0.25
  min_liquidity: 5000
  order_size: 10
```

**LLM-powered version:**
```python
# lib/strategies/llm_value.py
from lib.strategies.value_investor import ValueInvestorStrategy

class LLMValueStrategy(ValueInvestorStrategy):
    name = "llm_value"

    def _estimate_fair_value(self, market):
        question = market.get("question", "")
        # Call Claude/GPT-4 to estimate probability
        response = call_llm(f"Estimate probability (0-1): {question}")
        return parse_float(response)
```

---

## 9. whale_tracking

**Whale Portfolio Tracking** — follow smart money wallets.

**Idea:** Track wallets with high win rates (>65%) on prob.trade leaderboard. When these wallets are active in a market, follow their direction.

**How it works:**
1. Fetches top traders from `/traders/top` endpoint (sorted by win rate)
2. Filters for wallets with `winRate > threshold` and `trades > min_trades`
3. Scans markets for unusual activity (high volume/liquidity ratio)
4. Buys the underdog side (low price = higher potential) in active markets

**Parameters:**

| Parameter | Default | Description |
|-----------|---------|-------------|
| `min_win_rate` | 0.65 | Minimum win rate for "smart" wallet |
| `min_trades` | 50 | Minimum trades to filter noise |
| `min_volume_24h` | 5000 | Only trade liquid markets |
| `order_size` | 5 | USDC per order |
| `trader_period` | `7d` | Leaderboard period: `all`, `30d`, `7d`, `24h` |
| `trader_limit` | 20 | Number of top traders to fetch |

**Config example:**
```yaml
strategy: whale_tracking
strategy_params:
  min_win_rate: 0.65
  min_trades: 50
  min_volume_24h: 5000
  trader_period: 7d
  order_size: 5
```

**When to use:** Any market condition. Smart money signals are strongest on niche markets where retail traders are less informed.

---

## 10. sentiment

**Social Sentiment Divergence** — NLP sentiment vs market price.

**Idea:** Analyze social media sentiment (Twitter/X, Reddit) using NLP (FinBERT) and trade when sentiment diverges from market price significantly.

**How it works:**
1. For each market, gets the question text
2. Analyzes social media sentiment using NLP model
3. Compares sentiment score (0-1) with YES price
4. Trades when divergence > threshold:
   - Sentiment bullish + low price → BUY YES
   - Sentiment bearish + high price → BUY NO

**Requires:** FinBERT model + social media API access (stub — implement your pipeline)

**Parameters:**

| Parameter | Default | Description |
|-----------|---------|-------------|
| `min_divergence` | 0.15 | Minimum sentiment-price gap |
| `min_mentions` | 10 | Minimum mentions to trust sentiment |
| `min_volume_24h` | 3000 | Liquid markets only |
| `order_size` | 5 | USDC per order |
| `sentiment_source` | "" | `"twitter"`, `"reddit"`, or custom |

**Config example:**
```yaml
strategy: sentiment
strategy_params:
  sentiment_source: twitter
  min_divergence: 0.15
  min_mentions: 10
  order_size: 5
```

**Implementation guide:**
```python
# lib/strategies/my_sentiment.py
from transformers import pipeline
from lib.strategies.sentiment import SentimentStrategy

nlp = pipeline("sentiment-analysis", model="ProsusAI/finbert")

class MySentimentStrategy(SentimentStrategy):
    name = "my_sentiment"

    def _analyze_sentiment(self, question, market_id):
        import tweepy
        client = tweepy.Client(bearer_token="YOUR_TOKEN")
        tweets = client.search_recent_tweets(query=question, max_results=100)

        if not tweets.data:
            return None

        texts = [t.text for t in tweets.data]
        scores = [nlp(t[:512])[0] for t in texts]
        avg_positive = sum(
            s['score'] for s in scores if s['label'] == 'positive'
        ) / max(len(scores), 1)

        return (avg_positive, len(texts))
```

---

## 11. expiration_timing

**Expiration Timing Volatility** — trade before market resolution.

**Idea:** Markets near expiration (24-72h) exhibit increased volatility as the outcome becomes clearer. Enter before resolution to capture late price swings. Exit before final resolution — don't hold to expiry.

**How it works:**
1. Filters markets expiring within a configurable time window (24-72h)
2. Checks for price movement and minimum volume
3. Follows momentum direction (if rising → YES, if falling → NO)
4. Higher urgency (closer to expiry) = higher confidence

**Parameters:**

| Parameter | Default | Description |
|-----------|---------|-------------|
| `hours_before_min` | 24 | Earliest to enter (hours before expiry) |
| `hours_before_max` | 72 | Latest window start |
| `min_volume_24h` | 3000 | Minimum volume |
| `min_liquidity` | 2000 | Minimum liquidity |
| `order_size` | 5 | USDC per order |
| `min_price` | 0.15 | Skip very cheap markets |
| `max_price` | 0.85 | Skip near-certain markets |

**Config example:**
```yaml
strategy: expiration_timing
strategy_params:
  hours_before_min: 24
  hours_before_max: 72
  min_volume_24h: 3000
  order_size: 5
```

**When to use:** Always active — works alongside any other strategy. Most effective on markets with binary outcomes (yes/no) where resolution is time-bound.

---

## Creating Your Own Strategy

Drop a Python file in `lib/strategies/` — the bot discovers it automatically.

```python
# lib/strategies/my_strategy.py
from lib.strategy_base import Strategy, Signal, get_yes_price, get_price_change

class MyStrategy(Strategy):
    name = "my_strategy"  # this name goes in config.yaml

    def initialize(self, config):
        """Called once at startup. Read your params from config."""
        self.threshold = config.get("my_param", 0.15)

    def scan(self, markets, positions, balance):
        """Called every cycle. Return list of Signal objects."""
        signals = []
        held = {p.get("conditionId") for p in positions}

        for m in markets:
            cid = m.get("condition_id")
            if not cid or cid in held:
                continue
            if not m.get("active") or not m.get("accepting_orders"):
                continue

            price = get_yes_price(m)
            if price and price < self.threshold:
                signals.append(Signal(
                    market=cid,
                    side="BUY",
                    outcome="Yes",
                    order_type="LIMIT",
                    amount=5,
                    price=price,
                    confidence=0.8,
                    reason=f"Price {price:.2f} below threshold"
                ))
        return signals
```

Set `strategy: my_strategy` in `config.yaml` and run.

### Available helpers

```python
from lib.strategy_base import (
    get_yes_price,     # → 0.45 (float or None)
    get_no_price,      # → 0.55
    get_price_change,  # → -0.12 (24h absolute change)
    get_liquidity,     # → 8000.0
    get_volume_24h,    # → 12500.0
)
```

### Extending built-in strategies

You can subclass any built-in strategy:

```python
from lib.strategies.value_investor import ValueInvestorStrategy

class MyValueStrategy(ValueInvestorStrategy):
    name = "my_value"

    def _estimate_fair_value(self, market):
        # Your custom valuation logic
        return 0.65
```

### Accessing prob.trade API directly

```python
import sys, os
sys.path.insert(0, os.environ.get("PROBTRADE_SKILL_PATH", "../openclaw-skill/lib"))
from api_client import fetch, trading_request

# Public API
data = fetch("/markets/breaking", {"limit": 10})

# Trading API (authenticated)
balance = trading_request("GET", "/balance")
```

### Signal fields

| Field | Type | Description |
|-------|------|-------------|
| `market` | str | Polymarket condition_id |
| `side` | str | `"BUY"` or `"SELL"` |
| `outcome` | str | `"Yes"` or `"No"` |
| `order_type` | str | `"MARKET"` or `"LIMIT"` |
| `amount` | float | USDC to spend |
| `price` | float/None | Price for LIMIT orders (0.01-0.99) |
| `confidence` | float | 0.0-1.0 (used for sorting, logging) |
| `reason` | str | Human-readable explanation |


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "vlprosvirkin",
  "slug": "openclaw-bot-prob-trade",
  "displayName": "Openclaw Bot Prob Trade",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771443544744,
    "commit": "https://github.com/openclaw/skills/commit/e83ea9c17fc1e69323648a2a272bc98c339bf48a"
  },
  "history": []
}
```

### config.yaml

```yaml
# OpenClaw Trading Bot Configuration
# -----------------------------------

# Strategy to run (must match a class name in lib/strategies/)
strategy: momentum

# Dry run mode: true = log only, false = place real orders
dry_run: true

# Seconds between scan cycles
loop_interval_sec: 300

# Risk Management
risk:
  max_position_size: 50
  max_total_exposure: 0.5
  stop_loss_pct: 0.20
  max_drawdown_pct: 0.30
  max_daily_spend: 50
  min_balance: 10
  max_consecutive_losses: 3
  max_open_positions: 5

# Strategy-specific parameters (passed to strategy.initialize())
strategy_params:
  drop_threshold: -0.10
  take_profit: 0.10
  min_liquidity: 5000
  min_volume_24h: 1000
  min_yes_price: 0.10
  max_yes_price: 0.85
  order_size: 5
  target_sum: 0.95
```

### lib/__init__.py

```python
```

### lib/engine.py

```python
"""
Trading engine — main loop that orchestrates strategy scanning and order execution.

Architecture:
    engine.py (this) → strategy.scan() → signals → risk_manager.validate() → api_client.trading_request()
"""

import json
import logging
import os
import signal
import sys
import time
from typing import Optional

# Import api_client from the probtrade skill
_skill_path = os.environ.get(
    "PROBTRADE_SKILL_PATH",
    os.path.join(os.path.dirname(__file__), "..", "..", "openclaw-skill", "lib"),
)
_skill_path = os.path.abspath(_skill_path)
if _skill_path not in sys.path:
    sys.path.insert(0, _skill_path)

from api_client import fetch, trading_request  # noqa: E402

from .risk_manager import RiskConfig, RiskManager, TradingState
from .strategy_base import Signal, Strategy
from .strategies import get_strategy, list_strategies

logger = logging.getLogger("bot.engine")


class Engine:
    def __init__(self, config: dict):
        self.config = config
        self.dry_run = config.get("dry_run", True)
        self.loop_interval = config.get("loop_interval_sec", 300)
        self.running = False

        # Risk manager
        risk_cfg = config.get("risk", {})
        self.risk = RiskManager(RiskConfig(**risk_cfg))

        # Strategy
        strategy_name = config.get("strategy", "")
        if not strategy_name:
            raise ValueError("No strategy specified in config")
        self.strategy: Strategy = get_strategy(strategy_name)
        self.strategy.initialize(config.get("strategy_params", {}))
        logger.info(f"Strategy loaded: {self.strategy.name}")

    # --- Public API ---

    def run(self):
        """Start the autonomous trading loop."""
        self.running = True
        signal.signal(signal.SIGINT, self._shutdown)
        signal.signal(signal.SIGTERM, self._shutdown)

        mode = "DRY RUN" if self.dry_run else "LIVE"
        logger.info(f"Engine started [{mode}] — interval {self.loop_interval}s")
        logger.info(f"Strategy: {self.strategy.name}")
        logger.info(f"Risk limits: max_pos=${self.risk.config.max_position_size}, "
                     f"daily=${self.risk.config.max_daily_spend}, "
                     f"max_positions={self.risk.config.max_open_positions}")

        while self.running:
            try:
                self._cycle()
            except Exception as e:
                logger.error(f"Cycle error: {e}", exc_info=True)

            if self.running:
                logger.info(f"Sleeping {self.loop_interval}s...")
                _interruptible_sleep(self.loop_interval, lambda: self.running)

        logger.info("Engine stopped")

    def scan_once(self) -> list:
        """Run a single scan cycle without placing orders. Returns signals."""
        state = self._get_state()
        if state is None:
            return []
        markets = self._fetch_markets()
        if not markets:
            return []
        return self.strategy.scan(markets, state.positions, state.balance)

    def status(self) -> dict:
        """Get current bot status: balance, positions, orders."""
        state = self._get_state()
        if state is None:
            return {"error": "Could not fetch trading state"}
        return {
            "balance": state.balance,
            "trading_ready": state.trading_ready,
            "positions_count": len(state.positions),
            "positions": state.positions,
            "open_orders_count": len(state.open_orders),
            "open_orders": state.open_orders,
            "risk": {
                "daily_spent": self.risk.daily_spent,
                "daily_limit": self.risk.config.max_daily_spend,
                "circuit_breaker": self.risk.circuit_breaker_active,
                "consecutive_losses": self.risk.consecutive_losses,
            },
            "strategy": self.strategy.name,
            "dry_run": self.dry_run,
        }

    # --- Private ---

    def _cycle(self):
        """One complete scan-and-trade cycle."""
        # 1. Get current state
        state = self._get_state()
        if state is None:
            logger.warning("Could not fetch state, skipping cycle")
            return

        logger.info(
            f"Balance: ${state.balance:.2f} | "
            f"Positions: {len(state.positions)} | "
            f"Orders: {len(state.open_orders)}"
        )

        # 2. Pre-check risk
        allowed, reason = self.risk.pre_check(state)
        if not allowed:
            logger.warning(f"Trading blocked: {reason}")
            return

        # 3. Fetch markets
        markets = self._fetch_markets()
        if not markets:
            logger.info("No markets fetched, skipping cycle")
            return

        # 4. Strategy scan
        signals = self.strategy.scan(markets, state.positions, state.balance)
        logger.info(f"Strategy produced {len(signals)} signal(s)")

        # 5. Execute signals
        orders_placed = 0
        for sig in signals:
            ok, reason = self.risk.validate_signal(sig, state)
            if not ok:
                logger.info(f"Signal rejected: {reason} — {sig.market} {sig.side} {sig.outcome}")
                continue

            if self.dry_run:
                logger.info(
                    f"[DRY RUN] Would {sig.side} {sig.outcome} on {sig.market} "
                    f"— ${sig.amount} @ {sig.price or 'MARKET'} "
                    f"(confidence: {sig.confidence:.0%}, reason: {sig.reason})"
                )
                orders_placed += 1
            else:
                result = self._place_order(sig)
                if result:
                    self.risk.record_order(sig)
                    self.strategy.on_order_placed(sig, result)
                    orders_placed += 1
                    # Update balance for subsequent signals
                    state.balance -= sig.amount

        self.strategy.on_cycle_end(len(signals), orders_placed)
        logger.info(f"Cycle done: {len(signals)} signals, {orders_placed} orders placed")

    def _get_state(self) -> Optional[TradingState]:
        """Fetch balance, positions, and open orders from prob.trade."""
        state = TradingState()

        balance_data = _safe_api(lambda: trading_request("GET", "/balance"))
        if balance_data is None:
            return None
        state.balance = float(balance_data.get("available", 0))
        state.trading_ready = balance_data.get("tradingReady", False)

        pos_data = _safe_api(lambda: trading_request("GET", "/positions"))
        if pos_data is not None:
            state.positions = pos_data.get("positions", [])

        orders_data = _safe_api(lambda: trading_request("GET", "/orders"))
        if orders_data is not None:
            state.open_orders = orders_data.get("orders", [])

        return state

    def _fetch_markets(self) -> list:
        """Fetch markets for the strategy to analyze."""
        data = _safe_api(lambda: fetch("/markets/breaking", {"limit": 30}))
        if data is None:
            return []
        return data.get("markets", [])

    def _place_order(self, signal: Signal) -> Optional[dict]:
        """Place an order via prob.trade Trading API."""
        body = {
            "market": signal.market,
            "side": signal.side,
            "outcome": signal.outcome,
            "type": signal.order_type,
            "amount": signal.amount,
        }
        if signal.price is not None:
            body["price"] = signal.price

        result = _safe_api(lambda: trading_request("POST", "/order", body))
        if result:
            logger.info(
                f"Order placed: {result.get('orderId')} "
                f"— {signal.side} {signal.outcome} {signal.market} "
                f"${signal.amount} @ {signal.price or 'MARKET'}"
            )
        return result

    def _shutdown(self, signum, frame):
        logger.info(f"Shutdown signal received ({signum})")
        self.running = False


def _safe_api(fn):
    """Wrap API call, catching SystemExit from api_client on errors."""
    try:
        return fn()
    except SystemExit:
        return None
    except Exception as e:
        logger.error(f"API error: {e}")
        return None


def _interruptible_sleep(seconds: float, check_fn):
    """Sleep in 1-second intervals, checking if we should stop."""
    end = time.time() + seconds
    while time.time() < end and check_fn():
        time.sleep(min(1.0, end - time.time()))


def load_config(path: str) -> dict:
    """
    Parse simple YAML config (key: value lines). No PyYAML dependency.
    Supports nested keys via indentation (one level deep).
    """
    config = {}
    current_section = None

    with open(path, "r") as f:
        for line in f:
            raw = line.rstrip("\n")
            stripped = raw.strip()

            # Skip empty lines and comments
            if not stripped or stripped.startswith("#"):
                continue

            if ":" not in stripped:
                continue

            key, _, value = stripped.partition(":")
            key = key.strip()
            value = value.strip().strip('"').strip("'")

            # Detect indentation for nested sections
            indent = len(raw) - len(raw.lstrip())

            if indent == 0:
                # Top-level key
                if not value:
                    # Section header (e.g. "risk:")
                    current_section = key
                    config[current_section] = {}
                else:
                    current_section = None
                    config[key] = _parse_value(value)
            elif current_section is not None:
                # Nested key
                config[current_section][key] = _parse_value(value)

    return config


def _parse_value(value: str):
    """Auto-detect type: bool, int, float, or string."""
    if value.lower() in ("true", "false"):
        return value.lower() == "true"
    try:
        return int(value)
    except ValueError:
        pass
    try:
        return float(value)
    except ValueError:
        pass
    return value
```

### lib/risk_manager.py

```python
"""
Pre-trade risk management: position limits, daily spend, circuit breaker.

Based on ProbablyProfit risk model from the article:
- max_position_size: per-trade limit
- max_total_exposure: % of balance in open positions
- max_drawdown_pct: circuit breaker — halts all trading
- max_consecutive_losses: circuit breaker trigger
- max_daily_spend: daily USDC limit
- min_balance: floor balance to keep
"""

import logging
import time
from dataclasses import dataclass, field
from typing import Optional

from .strategy_base import Signal

logger = logging.getLogger("bot.risk")


@dataclass
class RiskConfig:
    max_position_size: float = 50.0
    max_total_exposure: float = 0.5
    stop_loss_pct: float = 0.20
    max_drawdown_pct: float = 0.30
    max_daily_spend: float = 50.0
    min_balance: float = 10.0
    max_consecutive_losses: int = 3
    max_open_positions: int = 5


@dataclass
class TradingState:
    balance: float = 0.0
    positions: list = field(default_factory=list)
    open_orders: list = field(default_factory=list)
    trading_ready: bool = False


class RiskManager:
    def __init__(self, config: RiskConfig):
        self.config = config
        self.daily_spent = 0.0
        self.daily_reset_date = _today()
        self.consecutive_losses = 0
        self.initial_balance: Optional[float] = None
        self.circuit_breaker_active = False

    def pre_check(self, state: TradingState) -> tuple:
        """
        Check if trading is allowed at all.
        Returns (allowed: bool, reason: str).
        """
        # Reset daily counter at midnight
        today = _today()
        if today != self.daily_reset_date:
            self.daily_spent = 0.0
            self.daily_reset_date = today
            logger.info("Daily spend counter reset")

        # Record initial balance for drawdown calc
        if self.initial_balance is None:
            self.initial_balance = state.balance
            logger.info(f"Initial balance recorded: ${self.initial_balance:.2f}")

        if not state.trading_ready:
            return False, "Trading not ready (wallet not set up)"

        if self.circuit_breaker_active:
            return False, f"Circuit breaker active ({self.consecutive_losses} consecutive losses)"

        if state.balance < self.config.min_balance:
            return False, f"Balance ${state.balance:.2f} below minimum ${self.config.min_balance:.2f}"

        # Max drawdown check
        if self.initial_balance > 0:
            drawdown = (self.initial_balance - state.balance) / self.initial_balance
            if drawdown >= self.config.max_drawdown_pct:
                self.circuit_breaker_active = True
                return False, f"Max drawdown {drawdown:.1%} >= {self.config.max_drawdown_pct:.1%} — CIRCUIT BREAKER"

        if self.daily_spent >= self.config.max_daily_spend:
            return False, f"Daily spend ${self.daily_spent:.2f} >= limit ${self.config.max_daily_spend:.2f}"

        # Max total exposure
        total_exposure = sum(
            float(p.get("size", 0)) * float(p.get("avgPrice", 0))
            for p in state.positions
        )
        if state.balance > 0 and total_exposure / state.balance > self.config.max_total_exposure:
            return False, f"Total exposure {total_exposure / state.balance:.1%} > {self.config.max_total_exposure:.1%}"

        if len(state.positions) >= self.config.max_open_positions:
            return False, f"Max open positions ({self.config.max_open_positions}) reached"

        return True, "OK"

    def validate_signal(self, signal: Signal, state: TradingState) -> tuple:
        """
        Validate a specific trade signal.
        Returns (allowed: bool, reason: str).
        """
        if signal.amount > self.config.max_position_size:
            return False, f"Amount ${signal.amount:.2f} > max position ${self.config.max_position_size:.2f}"

        if self.daily_spent + signal.amount > self.config.max_daily_spend:
            return False, f"Would exceed daily limit: ${self.daily_spent:.2f} + ${signal.amount:.2f} > ${self.config.max_daily_spend:.2f}"

        if signal.amount > state.balance:
            return False, f"Amount ${signal.amount:.2f} > balance ${state.balance:.2f}"

        if signal.order_type == "LIMIT" and signal.price is None:
            return False, "LIMIT order requires price"

        if signal.price is not None and (signal.price < 0.01 or signal.price > 0.99):
            return False, f"Price {signal.price} outside valid range (0.01-0.99)"

        return True, "OK"

    def record_order(self, signal: Signal):
        """Record a placed order for daily tracking."""
        self.daily_spent += signal.amount
        logger.info(f"Daily spend: ${self.daily_spent:.2f} / ${self.config.max_daily_spend:.2f}")

    def record_loss(self):
        """Record a losing trade. Triggers circuit breaker after N consecutive."""
        self.consecutive_losses += 1
        if self.consecutive_losses >= self.config.max_consecutive_losses:
            self.circuit_breaker_active = True
            logger.warning(
                f"CIRCUIT BREAKER: {self.consecutive_losses} consecutive losses"
            )

    def record_win(self):
        """Record a winning trade. Resets consecutive loss counter."""
        self.consecutive_losses = 0

    def reset_circuit_breaker(self):
        """Manual reset of circuit breaker."""
        self.circuit_breaker_active = False
        self.consecutive_losses = 0
        logger.info("Circuit breaker reset manually")


def _today() -> str:
    return time.strftime("%Y-%m-%d")
```

### lib/strategies/__init__.py

```python
"""
Auto-discovery of strategy modules.

Place your strategy file in this directory and set `strategy: <name>` in config.yaml.
The engine will find it automatically.
"""

import importlib
import os
import pkgutil
from typing import Dict, Type

from ..strategy_base import Strategy

_registry: Dict[str, Type[Strategy]] = {}


def _discover():
    """Scan this package for Strategy subclasses."""
    pkg_dir = os.path.dirname(__file__)
    for finder, module_name, _ in pkgutil.iter_modules([pkg_dir]):
        if module_name.startswith("_"):
            continue
        mod = importlib.import_module(f".{module_name}", package=__name__)
        for attr_name in dir(mod):
            attr = getattr(mod, attr_name)
            if (
                isinstance(attr, type)
                and issubclass(attr, Strategy)
                and attr is not Strategy
            ):
                _registry[attr.name] = attr


def get_strategy(name: str) -> Strategy:
    """Get a strategy instance by name."""
    if not _registry:
        _discover()
    cls = _registry.get(name)
    if cls is None:
        available = ", ".join(sorted(_registry.keys())) or "(none)"
        raise ValueError(f"Strategy '{name}' not found. Available: {available}")
    return cls()


def list_strategies() -> list:
    """List all available strategy names."""
    if not _registry:
        _discover()
    return sorted(_registry.keys())
```

### lib/strategies/ensemble.py

```python
"""
#6 Multi-Agent Ensemble (Swarm) — Byzantine consensus voting.

From the article: "Оркестрация 7 агентов с византийским консенсусом
(требуется кворум 5/7 для входа в сделку)."

Logic:
1. Run multiple sub-strategies independently
2. Each sub-strategy votes on each market
3. Only trade when quorum is reached (e.g. 3/5 or 5/7 agree)
4. Protects against LLM hallucinations and single-strategy failures

This meta-strategy combines other strategies already in this repo.
Configure which sub-strategies to use and the quorum threshold.

Parameters (config.strategy_params):
    sub_strategies:   momentum,trend_breakout,value_investor
    quorum:           0.6    Fraction of strategies that must agree (3/5 = 0.6)
    order_size:       5      USDC per order (overrides sub-strategy sizes)

Ref: https://www.npmjs.com/package/neural-trader
"""

import logging
from typing import List, Dict

from ..strategy_base import Strategy, Signal
from . import get_strategy

logger = logging.getLogger("bot.ensemble")


class EnsembleStrategy(Strategy):
    name = "ensemble"

    def initialize(self, config: dict) -> None:
        names_str = config.get("sub_strategies", "momentum,trend_breakout,value_investor")
        self.strategy_names = [n.strip() for n in names_str.split(",") if n.strip()]
        self.quorum = config.get("quorum", 0.6)
        self.order_size = config.get("order_size", 5)

        # Initialize sub-strategies
        self.sub_strategies: List[Strategy] = []
        for name in self.strategy_names:
            if name == "ensemble":  # prevent recursion
                continue
            try:
                s = get_strategy(name)
                s.initialize(config)
                self.sub_strategies.append(s)
                logger.info(f"Ensemble member: {name}")
            except ValueError as e:
                logger.warning(f"Could not load sub-strategy '{name}': {e}")

        if not self.sub_strategies:
            logger.warning("No sub-strategies loaded for ensemble")

        logger.info(
            f"Ensemble: {len(self.sub_strategies)} strategies, "
            f"quorum={self.quorum:.0%}"
        )

    def scan(self, markets: list, positions: list, balance: float) -> List[Signal]:
        if not self.sub_strategies:
            return []

        # Collect votes from each sub-strategy
        # Key: (market, side, outcome) → list of signals
        votes: Dict[tuple, List[Signal]] = {}

        for strategy in self.sub_strategies:
            try:
                signals = strategy.scan(markets, positions, balance)
                for sig in signals:
                    key = (sig.market, sig.side, sig.outcome)
                    if key not in votes:
                        votes[key] = []
                    votes[key].append(sig)
            except Exception as e:
                logger.warning(f"Sub-strategy {strategy.name} failed: {e}")

        # Apply quorum filter
        min_votes = max(1, int(len(self.sub_strategies) * self.quorum))
        consensus_signals = []

        for key, sigs in votes.items():
            if len(sigs) >= min_votes:
                # Aggregate: average confidence, best price, combined reasons
                avg_confidence = sum(s.confidence for s in sigs) / len(sigs)

                # Use the best (lowest for BUY) price
                prices = [s.price for s in sigs if s.price is not None]
                best_price = min(prices) if prices else None

                # Combine reasons
                voters = [s.reason.split(":")[0] if ":" in s.reason else s.reason[:20] for s in sigs]
                reason = f"Consensus {len(sigs)}/{len(self.sub_strategies)}: {', '.join(voters)}"

                market, side, outcome = key
                consensus_signals.append(Signal(
                    market=market,
                    side=side,
                    outcome=outcome,
                    order_type="LIMIT" if best_price else "MARKET",
                    amount=self.order_size,
                    price=best_price,
                    confidence=avg_confidence,
                    reason=reason,
                ))

        consensus_signals.sort(key=lambda s: s.confidence, reverse=True)

        if consensus_signals:
            logger.info(
                f"Ensemble: {len(votes)} total votes, "
                f"{len(consensus_signals)} passed quorum ({min_votes}/{len(self.sub_strategies)})"
            )

        return consensus_signals
```

### lib/strategies/expiration_timing.py

```python
"""
#11 Expiration Timing Volatility — trade before market resolution.

From the article: "Вход за 24-48 часов до экспирации рынка для захвата
запоздалой волатильности, без удержания до конца."

Logic:
1. Fetch markets expiring within a time window (24-72h)
2. Filter for markets with significant price movement potential
3. Buy the side with momentum (breaking price change direction)
4. Target quick exit before resolution — NOT holding to expiry

Parameters (config.strategy_params):
    hours_before_min:  24   Earliest to enter (hours before expiry)
    hours_before_max:  72   Latest window start
    min_volume_24h:    3000 Minimum volume
    min_liquidity:     2000 Minimum liquidity
    order_size:        5    USDC per order
    min_price:         0.15 Skip very cheap markets
    max_price:         0.85 Skip near-certain markets
"""

import time
from typing import List

from ..strategy_base import (
    Strategy, Signal,
    get_yes_price, get_no_price, get_price_change, get_liquidity, get_volume_24h,
)


class ExpirationTimingStrategy(Strategy):
    name = "expiration_timing"

    def initialize(self, config: dict) -> None:
        self.hours_min = config.get("hours_before_min", 24)
        self.hours_max = config.get("hours_before_max", 72)
        self.min_volume_24h = config.get("min_volume_24h", 3000)
        self.min_liquidity = config.get("min_liquidity", 2000)
        self.order_size = config.get("order_size", 5)
        self.min_price = config.get("min_price", 0.15)
        self.max_price = config.get("max_price", 0.85)

    def scan(self, markets: list, positions: list, balance: float) -> List[Signal]:
        signals = []
        held = {p.get("conditionId") for p in positions}
        now = time.time()

        for m in markets:
            cid = m.get("condition_id")
            if not cid or cid in held:
                continue
            if not m.get("active") or not m.get("accepting_orders"):
                continue
            if m.get("closed"):
                continue

            # Check expiration window
            end_date = m.get("end_date_iso")
            if not end_date:
                continue

            hours_left = _hours_until(end_date, now)
            if hours_left is None:
                continue
            if hours_left < self.hours_min or hours_left > self.hours_max:
                continue

            if get_volume_24h(m) < self.min_volume_24h:
                continue
            if get_liquidity(m) < self.min_liquidity:
                continue

            yes_price = get_yes_price(m)
            no_price = get_no_price(m)
            if yes_price is None or no_price is None:
                continue

            # Price must be in the "uncertain" range — where volatility is highest
            if yes_price < self.min_price or yes_price > self.max_price:
                continue

            # Determine direction from recent price change
            change = get_price_change(m)

            # If price is moving toward Yes, follow the momentum
            if change is not None and change > 0.03:
                outcome, price = "Yes", yes_price
            elif change is not None and change < -0.03:
                outcome, price = "No", no_price
            else:
                # No clear direction — pick the side closer to 0.50
                if abs(yes_price - 0.50) <= abs(no_price - 0.50):
                    outcome, price = "Yes", yes_price
                else:
                    outcome, price = "No", no_price

            # Closer to expiry = more urgency = higher confidence
            urgency = 1.0 - (hours_left - self.hours_min) / (self.hours_max - self.hours_min)
            confidence = min(urgency * 0.8 + 0.2, 1.0)

            signals.append(Signal(
                market=cid,
                side="BUY",
                outcome=outcome,
                order_type="LIMIT",
                amount=self.order_size,
                price=price,
                confidence=confidence,
                reason=(
                    f"Expires in {hours_left:.0f}h, "
                    f"{outcome}={price:.2f}, "
                    f"change={change or 0:+.2f}"
                ),
            ))

        signals.sort(key=lambda s: s.confidence, reverse=True)
        return signals


def _hours_until(iso_date: str, now: float) -> float:
    """Parse ISO date and return hours until that time."""
    try:
        # Handle common ISO formats
        clean = iso_date.replace("Z", "+00:00")
        if "T" in clean:
            from datetime import datetime, timezone
            dt = datetime.fromisoformat(clean)
            if dt.tzinfo is None:
                dt = dt.replace(tzinfo=timezone.utc)
            return (dt.timestamp() - now) / 3600
    except (ValueError, TypeError):
        pass
    return None
```

### lib/strategies/logic_arb.py

```python
"""
#4 Logic Arbitrage (PolyClaw) — LLM finds correlated markets.

From the article: "LLM-анализ для поиска логических несостыковок
между коррелирующими рынками (покрывающие портфели)."

Logic:
1. Fetch active markets
2. Use LLM to find logical implications between market pairs
   (e.g. "If A wins election" implies "Party B loses majority")
3. Check if prices of correlated markets are inconsistent
4. Build covering portfolios for near-arbitrage

REQUIRES LLM API access (Claude, GPT-4, etc.)

Parameters (config.strategy_params):
    min_confidence:   0.90   LLM must be 90%+ confident in correlation
    min_spread:       0.05   Minimum price inconsistency to trade
    search_limit:     20     Markets to analyze per cycle
    order_size:       5      USDC per order
    llm_provider:     ""     "anthropic" or "openai"
    llm_api_key:      ""     API key (or set LLM_API_KEY env var)
    llm_model:        ""     Model name (e.g. claude-sonnet-4-20250514)

Ref: https://github.com/chainstacklabs/polyclaw
"""

import json
import logging
import os
import urllib.request
import sys
from typing import List, Optional, Tuple

sys.path.insert(0, os.environ.get(
    "PROBTRADE_SKILL_PATH",
    os.path.join(os.path.dirname(__file__), "..", "..", "..", "openclaw-skill", "lib"),
))

from ..strategy_base import (
    Strategy, Signal,
    get_yes_price, get_no_price,
)

logger = logging.getLogger("bot.logic_arb")


def _safe_fetch(endpoint, params=None):
    try:
        from api_client import fetch
        return fetch(endpoint, params)
    except SystemExit:
        return None


class LogicArbStrategy(Strategy):
    name = "logic_arb"

    def initialize(self, config: dict) -> None:
        self.min_confidence = config.get("min_confidence", 0.90)
        self.min_spread = config.get("min_spread", 0.05)
        self.search_limit = config.get("search_limit", 20)
        self.order_size = config.get("order_size", 5)
        self.llm_provider = config.get("llm_provider", "") or os.environ.get("LLM_PROVIDER", "")
        self.llm_api_key = config.get("llm_api_key", "") or os.environ.get("LLM_API_KEY", "")
        self.llm_model = config.get("llm_model", "") or os.environ.get("LLM_MODEL", "")

    def scan(self, markets: list, positions: list, balance: float) -> List[Signal]:
        if not self.llm_api_key:
            logger.info("No LLM API key configured — set llm_api_key or LLM_API_KEY env var")
            return []

        signals = []

        # Get additional markets to form pairs
        hot_data = _safe_fetch("/markets/hot", {"limit": str(self.search_limit)})
        hot_markets = hot_data.get("markets", []) if hot_data else []

        # Combine with breaking markets for wider coverage
        all_markets = {m.get("condition_id"): m for m in markets + hot_markets if m.get("condition_id")}
        market_list = list(all_markets.values())

        if len(market_list) < 2:
            return []

        # Find correlated pairs using LLM
        pairs = self._find_correlations(market_list)

        for m1, m2, correlation, confidence in pairs:
            if confidence < self.min_confidence:
                continue

            p1 = get_yes_price(m1)
            p2 = get_yes_price(m2)
            if p1 is None or p2 is None:
                continue

            # Check for price inconsistency
            # If A implies B, then P(A) <= P(B)
            # If P(A) > P(B) + spread, there's an arbitrage
            if correlation == "implies" and p1 > p2 + self.min_spread:
                # A is overpriced relative to B — buy B
                signals.append(Signal(
                    market=m2["condition_id"],
                    side="BUY",
                    outcome="Yes",
                    order_type="LIMIT",
                    amount=self.order_size,
                    price=p2,
                    confidence=confidence,
                    reason=(
                        f"Logic arb: '{m1.get('question', '')[:40]}' (YES={p1:.2f}) "
                        f"implies '{m2.get('question', '')[:40]}' (YES={p2:.2f})"
                    ),
                ))

            elif correlation == "contradicts":
                # If A contradicts B, then P(A) + P(B) <= 1
                if p1 + p2 > 1.0 + self.min_spread:
                    # Both overpriced — sell the more expensive one (buy NO)
                    target = m1 if p1 > p2 else m2
                    tp = get_yes_price(target)
                    signals.append(Signal(
                        market=target["condition_id"],
                        side="BUY",
                        outcome="No",
                        order_type="LIMIT",
                        amount=self.order_size,
                        price=round(1.0 - tp, 2) if tp else 0.50,
                        confidence=confidence,
                        reason=(
                            f"Logic arb: contradicting markets both overpriced "
                            f"({p1:.2f} + {p2:.2f} = {p1+p2:.2f} > 1.0)"
                        ),
                    ))

        return signals

    def _find_correlations(self, markets: list) -> List[Tuple[dict, dict, str, float]]:
        """
        Use LLM to find logical correlations between market pairs.

        Returns list of (market_a, market_b, correlation_type, confidence)
        where correlation_type is "implies" or "contradicts".

        Override this to use your preferred LLM.
        """
        if not self.llm_api_key or not self.llm_provider:
            return []

        # Build prompt with market questions
        questions = []
        for i, m in enumerate(markets[:self.search_limit]):
            q = m.get("question", "")
            p = get_yes_price(m)
            if q and p is not None:
                questions.append(f"{i}. [{p:.2f}] {q}")

        if len(questions) < 2:
            return []

        prompt = (
            "Analyze these prediction markets and find logical relationships.\n"
            "For each pair that has a strong logical connection, output JSON:\n"
            '{"pairs": [{"a": <index>, "b": <index>, "type": "implies"|"contradicts", '
            '"confidence": 0.0-1.0, "reasoning": "..."}]}\n\n'
            "Markets:\n" + "\n".join(questions) + "\n\n"
            "Only include pairs with confidence > 0.85. Return empty pairs array if none found."
        )

        response = self._call_llm(prompt)
        if not response:
            return []

        try:
            data = json.loads(response)
            results = []
            for pair in data.get("pairs", []):
                a_idx = pair.get("a")
                b_idx = pair.get("b")
                if a_idx is not None and b_idx is not None:
                    if 0 <= a_idx < len(markets) and 0 <= b_idx < len(markets):
                        results.append((
                            markets[a_idx],
                            markets[b_idx],
                            pair.get("type", "implies"),
                            float(pair.get("confidence", 0)),
                        ))
            return results
        except (json.JSONDecodeError, KeyError, ValueError) as e:
            logger.warning(f"Failed to parse LLM response: {e}")
            return []

    def _call_llm(self, prompt: str) -> Optional[str]:
        """
        Call LLM API. Supports Anthropic (Claude) and OpenAI.

        Override for custom LLM integrations.
        """
        try:
            if self.llm_provider == "anthropic":
                return self._call_anthropic(prompt)
            elif self.llm_provider == "openai":
                return self._call_openai(prompt)
            else:
                logger.warning(f"Unknown LLM provider: {self.llm_provider}")
                return None
        except Exception as e:
            logger.error(f"LLM call failed: {e}")
            return None

    def _call_anthropic(self, prompt: str) -> Optional[str]:
        model = self.llm_model or "claude-sonnet-4-20250514"
        body = json.dumps({
            "model": model,
            "max_tokens": 1024,
            "messages": [{"role": "user", "content": prompt}],
        }).encode()
        req = urllib.request.Request(
            "https://api.anthropic.com/v1/messages",
            data=body,
            headers={
                "x-api-key": self.llm_api_key,
                "anthropic-version": "2023-06-01",
                "content-type": "application/json",
            },
        )
        with urllib.request.urlopen(req, timeout=30) as resp:
            data = json.loads(resp.read())
            return data["content"][0]["text"]

    def _call_openai(self, prompt: str) -> Optional[str]:
        model = self.llm_model or "gpt-4o-mini"
        body = json.dumps({
            "model": model,
            "messages": [{"role": "user", "content": prompt}],
            "max_tokens": 1024,
        }).encode()
        req = urllib.request.Request(
            "https://api.openai.com/v1/chat/completions",
            data=body,
            headers={
                "Authorization": f"Bearer {self.llm_api_key}",
                "Content-Type": "application/json",
            },
        )
        with urllib.request.urlopen(req, timeout=30) as resp:
            data = json.loads(resp.read())
            return data["choices"][0]["message"]["content"]
```

### lib/strategies/market_making.py

```python
"""
#5 Dynamic Spread Market Making — provide two-sided liquidity.

From the article: "Предоставление двусторонней ликвидности с динамическим
расширением спреда от SMA при волатильности."

Logic:
1. Find markets with tight spread and high volume
2. Place BUY below mid-price and SELL above mid-price
3. Capture the bid-ask spread
4. Adjust spread width based on volatility (price change magnitude)

NOTE: This is a simplified market-making strategy. Production market-makers
need WebSocket feeds, sub-second execution, and inventory management.
This version runs on the scan loop interval (e.g. 5 min).

Parameters (config.strategy_params):
    base_spread:      0.04   Base spread width (each side from mid)
    volatility_mult:  2.0    Spread multiplier when volatile
    min_liquidity:    5000   Only liquid markets
    min_volume_24h:   5000   Active markets only
    order_size:       5      USDC per side
    max_inventory:    3      Max positions in one market before rebalancing

Ref: https://github.com/lorine93s/polymarket-market-maker-bot
"""

from typing import List

from ..strategy_base import (
    Strategy, Signal,
    get_yes_price, get_no_price, get_price_change, get_liquidity, get_volume_24h,
)


class MarketMakingStrategy(Strategy):
    name = "market_making"

    def initialize(self, config: dict) -> None:
        self.base_spread = config.get("base_spread", 0.04)
        self.volatility_mult = config.get("volatility_mult", 2.0)
        self.min_liquidity = config.get("min_liquidity", 5000)
        self.min_volume_24h = config.get("min_volume_24h", 5000)
        self.order_size = config.get("order_size", 5)
        self.max_inventory = config.get("max_inventory", 3)

    def scan(self, markets: list, positions: list, balance: float) -> List[Signal]:
        signals = []

        # Track inventory per market
        inventory = {}
        for p in positions:
            cid = p.get("conditionId")
            if cid:
                inventory[cid] = inventory.get(cid, 0) + 1

        for m in markets:
            cid = m.get("condition_id")
            if not cid:
                continue
            if not m.get("active") or not m.get("accepting_orders"):
                continue
            if m.get("closed"):
                continue
            if get_volume_24h(m) < self.min_volume_24h:
                continue
            if get_liquidity(m) < self.min_liquidity:
                continue

            yes_price = get_yes_price(m)
            no_price = get_no_price(m)
            if yes_price is None or no_price is None:
                continue

            # Mid price
            mid = (yes_price + (1.0 - no_price)) / 2.0

            # Dynamic spread: widen when volatile
            change = get_price_change(m)
            volatility = abs(change) if change else 0
            spread = self.base_spread
            if volatility > 0.05:
                spread *= self.volatility_mult

            buy_price = round(mid - spread / 2, 2)
            sell_price = round(mid + spread / 2, 2)

            # Clamp prices
            buy_price = max(0.01, min(buy_price, 0.98))
            sell_price = max(0.02, min(sell_price, 0.99))

            if sell_price <= buy_price:
                continue

            inv = inventory.get(cid, 0)

            # Place buy side (if not over-inventoried)
            if inv < self.max_inventory:
                signals.append(Signal(
                    market=cid,
                    side="BUY",
                    outcome="Yes",
                    order_type="LIMIT",
                    amount=self.order_size,
                    price=buy_price,
                    confidence=0.5,
                    reason=f"MM bid: mid={mid:.3f}, spread={spread:.3f}, buy@{buy_price:.2f}",
                ))

            # Place sell side (if we have inventory to sell)
            if inv > 0:
                signals.append(Signal(
                    market=cid,
                    side="SELL",
                    outcome="Yes",
                    order_type="LIMIT",
                    amount=self.order_size,
                    price=sell_price,
                    confidence=0.5,
                    reason=f"MM ask: mid={mid:.3f}, spread={spread:.3f}, sell@{sell_price:.2f}",
                ))

        return signals
```

### lib/strategies/momentum.py

```python
"""
AI Contrarian Momentum — mean reversion on breaking markets.

From the article: "Ставки против толпы в периоды рыночной паники."

Logic:
1. Fetch breaking markets (biggest 24h price drops)
2. Filter: drop >= threshold, enough liquidity/volume, price in range
3. BUY YES at current price, betting on reversion

Parameters (config.strategy_params):
    drop_threshold:  -0.10   Minimum 24h drop to consider (absolute)
    take_profit:      0.10   Target price rise for exit
    min_liquidity:    5000   Minimum market liquidity ($)
    min_volume_24h:   1000   Minimum 24h volume ($)
    min_yes_price:    0.10   Skip dead markets
    max_yes_price:    0.85   Skip overpriced markets
    order_size:       5      USDC per order
"""

from typing import List
from ..strategy_base import (
    Strategy, Signal,
    get_yes_price, get_price_change, get_liquidity, get_volume_24h,
)


class MomentumStrategy(Strategy):
    name = "momentum"

    def initialize(self, config: dict) -> None:
        self.drop_threshold = config.get("drop_threshold", -0.10)
        self.take_profit = config.get("take_profit", 0.10)
        self.min_liquidity = config.get("min_liquidity", 5000)
        self.min_volume_24h = config.get("min_volume_24h", 1000)
        self.min_yes_price = config.get("min_yes_price", 0.10)
        self.max_yes_price = config.get("max_yes_price", 0.85)
        self.order_size = config.get("order_size", 5)

    def scan(self, markets: list, positions: list, balance: float) -> List[Signal]:
        signals = []

        # Markets we already have positions in
        held_markets = {p.get("conditionId") for p in positions}

        for m in markets:
            cid = m.get("condition_id")
            if not cid or cid in held_markets:
                continue

            # Must be active and accepting orders
            if not m.get("active") or not m.get("accepting_orders"):
                continue
            if m.get("closed"):
                continue

            # Price change filter
            drop = get_price_change(m)
            if drop is None or drop > self.drop_threshold:
                continue

            # Liquidity filter
            if get_liquidity(m) < self.min_liquidity:
                continue

            # Volume filter
            if get_volume_24h(m) < self.min_volume_24h:
                continue

            # Price range filter
            yes_price = get_yes_price(m)
            if yes_price is None:
                continue
            if yes_price < self.min_yes_price or yes_price > self.max_yes_price:
                continue

            signals.append(Signal(
                market=cid,
                side="BUY",
                outcome="Yes",
                order_type="LIMIT",
                amount=self.order_size,
                price=yes_price,
                confidence=min(abs(drop) / 0.20, 1.0),  # higher drop = higher confidence
                reason=f"24h drop {drop:+.2f}, price {yes_price:.2f}, liq ${get_liquidity(m):.0f}",
            ))

        # Sort by confidence (biggest drops first)
        signals.sort(key=lambda s: s.confidence, reverse=True)
        return signals
```

### lib/strategies/pair_arb.py

```python
"""
Asynchronous Pair Cost Arbitrage.

From the article: "Покупка YES и NO токенов в разное время при условии,
что их средняя суммарная стоимость < $1.00."

Logic:
1. Scan markets where YES + NO price < target_sum (e.g. < 0.95)
2. Buy the cheaper side
3. Over time, accumulate both sides
4. Guaranteed profit when market resolves (YES + NO always = 1.00 USDC)

Parameters (config.strategy_params):
    target_sum:       0.95   Max combined YES+NO price to enter
    min_liquidity:    5000   Minimum market liquidity ($)
    min_volume_24h:   2000   Minimum 24h volume ($)
    order_size:       5      USDC per order
"""

from typing import List
from ..strategy_base import (
    Strategy, Signal,
    get_yes_price, get_no_price, get_liquidity, get_volume_24h,
)


class PairArbStrategy(Strategy):
    name = "pair_arb"

    def initialize(self, config: dict) -> None:
        self.target_sum = config.get("target_sum", 0.95)
        self.min_liquidity = config.get("min_liquidity", 5000)
        self.min_volume_24h = config.get("min_volume_24h", 2000)
        self.order_size = config.get("order_size", 5)

    def scan(self, markets: list, positions: list, balance: float) -> List[Signal]:
        signals = []

        for m in markets:
            cid = m.get("condition_id")
            if not cid:
                continue

            if not m.get("active") or not m.get("accepting_orders"):
                continue
            if m.get("closed"):
                continue

            if get_liquidity(m) < self.min_liquidity:
                continue
            if get_volume_24h(m) < self.min_volume_24h:
                continue

            yes_price = get_yes_price(m)
            no_price = get_no_price(m)
            if yes_price is None or no_price is None:
                continue

            combined = yes_price + no_price
            if combined >= self.target_sum:
                continue

            # Buy the cheaper side
            spread = 1.0 - combined
            if yes_price <= no_price:
                side_outcome = "Yes"
                price = yes_price
            else:
                side_outcome = "No"
                price = no_price

            signals.append(Signal(
                market=cid,
                side="BUY",
                outcome=side_outcome,
                order_type="LIMIT",
                amount=self.order_size,
                price=price,
                confidence=min(spread / 0.10, 1.0),  # bigger spread = higher confidence
                reason=f"YES={yes_price:.3f} + NO={no_price:.3f} = {combined:.3f} (spread {spread:.3f})",
            ))

        signals.sort(key=lambda s: s.confidence, reverse=True)
        return signals
```

### lib/strategies/sentiment.py

```python
"""
#10 Social Sentiment Divergence — NLP sentiment vs market price.

From the article: "Поиск расхождений между сентиментом в X/Reddit
(анализ FinBERT) и ценой на Polymarket."

Logic:
1. For each market, analyze social media sentiment
2. Compare aggregated sentiment score vs market price
3. Trade when sentiment diverges from price significantly

REQUIRES external NLP setup:
- FinBERT model (pip install transformers torch)
- Twitter/X API or Reddit API access
- Or any sentiment data source

Parameters (config.strategy_params):
    min_divergence:   0.15   Minimum sentiment-price gap
    min_mentions:     10     Minimum mentions to trust sentiment
    min_volume_24h:   3000   Market must be liquid
    order_size:       5      USDC per order
    sentiment_source: ""     "twitter", "reddit", or custom

Ref: https://medium.datadriveninvestor.com/predicting-market-sentiment-with-social-media
Ref: https://medium.datadriveninvestor.com/step-by-step-diy-guide-hugging-face-finbert-ai-model-setup
"""

import logging
from typing import List, Optional

from ..strategy_base import (
    Strategy, Signal,
    get_yes_price, get_volume_24h,
)

logger = logging.getLogger("bot.sentiment")


class SentimentStrategy(Strategy):
    name = "sentiment"

    def initialize(self, config: dict) -> None:
        self.min_divergence = config.get("min_divergence", 0.15)
        self.min_mentions = config.get("min_mentions", 10)
        self.min_volume_24h = config.get("min_volume_24h", 3000)
        self.order_size = config.get("order_size", 5)
        self.sentiment_source = config.get("sentiment_source", "")

    def scan(self, markets: list, positions: list, balance: float) -> List[Signal]:
        signals = []
        held = {p.get("conditionId") for p in positions}

        for m in markets:
            cid = m.get("condition_id")
            if not cid or cid in held:
                continue
            if not m.get("active") or not m.get("accepting_orders"):
                continue
            if m.get("closed"):
                continue
            if get_volume_24h(m) < self.min_volume_24h:
                continue

            yes_price = get_yes_price(m)
            if yes_price is None:
                continue

            question = m.get("question", "")

            # Get sentiment score
            sentiment = self._analyze_sentiment(question, cid)
            if sentiment is None:
                continue

            score, mentions = sentiment
            if mentions < self.min_mentions:
                continue

            # Divergence: sentiment says YES but price is low
            divergence = score - yes_price

            if abs(divergence) < self.min_divergence:
                continue

            if divergence > 0:
                # Social sentiment is more bullish than market
                signals.append(Signal(
                    market=cid,
                    side="BUY",
                    outcome="Yes",
                    order_type="LIMIT",
                    amount=self.order_size,
                    price=yes_price,
                    confidence=min(abs(divergence) / 0.30, 1.0),
                    reason=(
                        f"Sentiment bullish: score={score:.0%} vs market={yes_price:.0%} "
                        f"({mentions} mentions)"
                    ),
                ))
            else:
                # Social sentiment is more bearish than market
                no_price = 1.0 - yes_price
                signals.append(Signal(
                    market=cid,
                    side="BUY",
                    outcome="No",
                    order_type="LIMIT",
                    amount=self.order_size,
                    price=round(no_price, 2),
                    confidence=min(abs(divergence) / 0.30, 1.0),
                    reason=(
                        f"Sentiment bearish: score={score:.0%} vs market={yes_price:.0%} "
                        f"({mentions} mentions)"
                    ),
                ))

        signals.sort(key=lambda s: s.confidence, reverse=True)
        return signals

    def _analyze_sentiment(self, question: str, market_id: str) -> Optional[tuple]:
        """
        Analyze social media sentiment for a market question.

        Returns:
            (sentiment_score, mention_count) where score is 0.0–1.0
            (0.0 = very negative, 1.0 = very positive)
            or None if no data available.

        Override this method with your NLP pipeline:

        Example with FinBERT:
            from transformers import pipeline
            nlp = pipeline("sentiment-analysis", model="ProsusAI/finbert")

            def _analyze_sentiment(self, question, market_id):
                tweets = fetch_tweets(question, limit=100)
                scores = [nlp(t)[0] for t in tweets]
                avg_positive = mean([s['score'] for s in scores if s['label'] == 'positive'])
                return (avg_positive, len(tweets))

        Example with Twitter API:
            import tweepy
            client = tweepy.Client(bearer_token=TWITTER_TOKEN)
            tweets = client.search_recent_tweets(query=question, max_results=100)
            # ... analyze with FinBERT
        """
        if not self.sentiment_source:
            logger.debug("No sentiment source configured — set sentiment_source in config")
            return None

        # Stub: implement your sentiment pipeline here
        return None
```

### lib/strategies/trend_breakout.py

```python
"""
#2 TBO Trend Breakout — ride the momentum.

From the article: "Импульсная торговля по тренду на базе пробоя
волатильности с высокими винрейтами."

Logic (opposite of momentum/mean-reversion):
1. Fetch breaking markets — biggest price GAINS in 24h
2. Filter for strong upward momentum with high volume
3. Buy YES on rising markets, follow the trend
4. Tight take-profit target — capture the impulse, don't hold

Parameters (config.strategy_params):
    rise_threshold:   0.08   Minimum 24h price RISE to consider
    min_volume_24h:   5000   High volume confirms real momentum
    min_liquidity:    3000   Need liquidity to enter/exit
    max_yes_price:    0.80   Don't buy near certainty
    min_yes_price:    0.20   Skip very cheap (noise)
    order_size:       5      USDC per order

Ref: https://www.youtube.com/watch?v=YknxNkTgNWk
"""

from typing import List

from ..strategy_base import (
    Strategy, Signal,
    get_yes_price, get_price_change, get_liquidity, get_volume_24h,
)


class TrendBreakoutStrategy(Strategy):
    name = "trend_breakout"

    def initialize(self, config: dict) -> None:
        self.rise_threshold = config.get("rise_threshold", 0.08)
        self.min_volume_24h = config.get("min_volume_24h", 5000)
        self.min_liquidity = config.get("min_liquidity", 3000)
        self.max_yes_price = config.get("max_yes_price", 0.80)
        self.min_yes_price = config.get("min_yes_price", 0.20)
        self.order_size = config.get("order_size", 5)

    def scan(self, markets: list, positions: list, balance: float) -> List[Signal]:
        signals = []
        held = {p.get("conditionId") for p in positions}

        for m in markets:
            cid = m.get("condition_id")
            if not cid or cid in held:
                continue
            if not m.get("active") or not m.get("accepting_orders"):
                continue
            if m.get("closed"):
                continue

            # Only RISING markets (positive price change)
            change = get_price_change(m)
            if change is None or change < self.rise_threshold:
                continue

            if get_volume_24h(m) < self.min_volume_24h:
                continue
            if get_liquidity(m) < self.min_liquidity:
                continue

            yes_price = get_yes_price(m)
            if yes_price is None:
                continue
            if yes_price < self.min_yes_price or yes_price > self.max_yes_price:
                continue

            # Volume confirms momentum — higher volume = stronger signal
            vol_score = min(get_volume_24h(m) / 20000, 1.0)
            price_score = min(change / 0.20, 1.0)
            confidence = (vol_score + price_score) / 2

            signals.append(Signal(
                market=cid,
                side="BUY",
                outcome="Yes",
                order_type="LIMIT",
                amount=self.order_size,
                price=yes_price,
                confidence=confidence,
                reason=(
                    f"Breakout: +{change:.2f} in 24h, "
                    f"price {yes_price:.2f}, "
                    f"vol ${get_volume_24h(m):.0f}"
                ),
            ))

        signals.sort(key=lambda s: s.confidence, reverse=True)
        return signals
```

### lib/strategies/value_investor.py

```python
"""
#8 Value Investor — buy undervalued markets.

From the article: "Агент вычисляет внутреннюю вероятность события
и покупает YES, если цена рынка ниже на 20%+."

Simplified version (no LLM):
1. Scan markets where price is far from 0.50 (high certainty priced in)
2. Look for markets with strong fundamentals (volume, liquidity)
   but price hasn't moved much (potential undervaluation)
3. Use Kelly criterion for position sizing

For full LLM-powered version, extend this class and override
_estimate_fair_value() to call Claude/GPT-4 API.

Parameters (config.strategy_params):
    value_gap:        0.15   Minimum gap between estimated and market price
    min_volume_24h:   3000   Enough trading activity
    min_liquidity:    5000   Enough liquidity to enter
    order_size:       5      USDC per order
    kelly_fraction:   0.25   Fraction of Kelly criterion to use (quarter-Kelly)

Ref: https://github.com/randomness11/probablyprofit
"""

from typing import List, Optional

from ..strategy_base import (
    Strategy, Signal,
    get_yes_price, get_no_price, get_liquidity, get_volume_24h, get_price_change,
)


class ValueInvestorStrategy(Strategy):
    name = "value_investor"

    def initialize(self, config: dict) -> None:
        self.value_gap = config.get("value_gap", 0.15)
        self.min_volume_24h = config.get("min_volume_24h", 3000)
        self.min_liquidity = config.get("min_liquidity", 5000)
        self.order_size = config.get("order_size", 5)
        self.kelly_fraction = config.get("kelly_fraction", 0.25)

    def scan(self, markets: list, positions: list, balance: float) -> List[Signal]:
        signals = []
        held = {p.get("conditionId") for p in positions}

        for m in markets:
            cid = m.get("condition_id")
            if not cid or cid in held:
                continue
            if not m.get("active") or not m.get("accepting_orders"):
                continue
            if m.get("closed"):
                continue
            if get_volume_24h(m) < self.min_volume_24h:
                continue
            if get_liquidity(m) < self.min_liquidity:
                continue

            yes_price = get_yes_price(m)
            if yes_price is None or yes_price < 0.05 or yes_price > 0.95:
                continue

            # Estimate fair value
            fair_value = self._estimate_fair_value(m)
            if fair_value is None:
                continue

            # Check if market is undervalued
            gap = fair_value - yes_price
            if gap < self.value_gap:
                continue

            # Kelly criterion for position sizing
            # f* = (bp - q) / b where b = (1/price - 1), p = fair_value, q = 1-p
            b = (1.0 / yes_price) - 1.0
            p = fair_value
            q = 1.0 - p
            kelly = (b * p - q) / b if b > 0 else 0
            kelly = max(0, kelly) * self.kelly_fraction

            # Cap at configured order_size
            amount = min(kelly * balance, self.order_size) if balance > 0 else self.order_size
            if amount < 1.0:
                continue

            signals.append(Signal(
                market=cid,
                side="BUY",
                outcome="Yes",
                order_type="LIMIT",
                amount=round(amount, 2),
                price=yes_price,
                confidence=min(gap / 0.30, 1.0),
                reason=(
                    f"Undervalued: fair={fair_value:.2f} vs market={yes_price:.2f} "
                    f"(gap={gap:+.2f}), Kelly={kelly:.1%}"
                ),
            ))

        signals.sort(key=lambda s: s.confidence, reverse=True)
        return signals

    def _estimate_fair_value(self, market: dict) -> Optional[float]:
        """
        Estimate fair probability for a market.

        Default implementation: simple heuristic based on volume/liquidity ratio
        and recent price movement. Markets with high volume and stable prices
        are likely fairly priced; those with low volume may be stale.

        Override this method to use LLM (Claude, GPT-4) for deeper analysis.
        Example:
            def _estimate_fair_value(self, market):
                question = market.get("question", "")
                # Call LLM API to estimate probability
                response = call_llm(f"What is the probability: {question}")
                return parse_probability(response)
        """
        yes_price = get_yes_price(market)
        change = get_price_change(market)
        volume = get_volume_24h(market)
        liquidity = get_liquidity(market)

        if yes_price is None:
            return None

        # Heuristic: if price recently dropped but volume is high,
        # the drop may be an overreaction — fair value is higher
        adjustment = 0.0
        if change is not None and change < -0.05 and volume > 5000:
            # Strong volume + drop = potential overreaction
            adjustment = abs(change) * 0.5  # recover half the drop

        # Volume/liquidity ratio: high ratio = active discovery
        if liquidity > 0 and volume / liquidity > 2.0:
            adjustment += 0.03

        return yes_price + adjustment
```

### lib/strategies/weather_arb.py

```python
"""
#7 Weather Forecast Arbitrage — NOAA/ECMWF forecast vs market price.

From the article: "Эксплуатация разрыва вероятностей между официальными
прогнозами NOAA и ценами толпы."

Logic:
1. Search for weather-related markets on prob.trade
2. Fetch official forecast data from NOAA API
3. Compare forecast probability vs market price
4. Trade when delta exceeds threshold (15%+)

IMPORTANT: Requires NOAA API access. Get a free token at:
https://www.weather.gov/documentation/services-web-api

Parameters (config.strategy_params):
    min_delta:        0.15   Minimum divergence to trade
    search_keywords:  temperature,weather,heat,cold,snow,hurricane
    noaa_api_token:   ""     NOAA API token (or set NOAA_API_TOKEN env var)
    order_size:       5      USDC per order

Ref: https://blog.devgenius.io/found-the-weather-trading-bots-quietly-making-24-000-on-polymarket
"""

import json
import logging
import os
import sys
import urllib.request
from typing import List, Optional

sys.path.insert(0, os.environ.get(
    "PROBTRADE_SKILL_PATH",
    os.path.join(os.path.dirname(__file__), "..", "..", "..", "openclaw-skill", "lib"),
))

from ..strategy_base import (
    Strategy, Signal,
    get_yes_price,
)

logger = logging.getLogger("bot.weather_arb")


def _safe_fetch(endpoint, params=None):
    try:
        from api_client import fetch
        return fetch(endpoint, params)
    except SystemExit:
        return None


class WeatherArbStrategy(Strategy):
    name = "weather_arb"

    def initialize(self, config: dict) -> None:
        self.min_delta = config.get("min_delta", 0.15)
        keywords = config.get("search_keywords", "temperature,weather,heat,cold,snow,hurricane")
        self.keywords = [k.strip() for k in keywords.split(",")]
        self.noaa_token = config.get("noaa_api_token", "") or os.environ.get("NOAA_API_TOKEN", "")
        self.order_size = config.get("order_size", 5)

    def scan(self, markets: list, positions: list, balance: float) -> List[Signal]:
        signals = []
        held = {p.get("conditionId") for p in positions}

        # Search for weather markets
        weather_markets = self._find_weather_markets()
        if not weather_markets:
            logger.info("No weather markets found")
            return []

        for m in weather_markets:
            cid = m.get("condition_id")
            if not cid or cid in held:
                continue
            if not m.get("active") or not m.get("accepting_orders"):
                continue

            yes_price = get_yes_price(m)
            if yes_price is None:
                continue

            question = m.get("question", "")

            # Get forecast probability
            forecast_prob = self._get_forecast_probability(question)
            if forecast_prob is None:
                continue

            delta = forecast_prob - yes_price

            if abs(delta) < self.min_delta:
                continue

            if delta > 0:
                # Market undervalues — buy YES
                signals.append(Signal(
                    market=cid,
                    side="BUY",
                    outcome="Yes",
                    order_type="LIMIT",
                    amount=self.order_size,
                    price=yes_price,
                    confidence=min(abs(delta) / 0.30, 1.0),
                    reason=f"Weather: forecast={forecast_prob:.0%} vs market={yes_price:.0%} (+{delta:.0%})",
                ))
            else:
                # Market overvalues — buy NO
                no_price = 1.0 - yes_price
                signals.append(Signal(
                    market=cid,
                    side="BUY",
                    outcome="No",
                    order_type="LIMIT",
                    amount=self.order_size,
                    price=round(no_price, 2),
                    confidence=min(abs(delta) / 0.30, 1.0),
                    reason=f"Weather: forecast={forecast_prob:.0%} vs market={yes_price:.0%} ({delta:.0%})",
                ))

        signals.sort(key=lambda s: s.confidence, reverse=True)
        return signals

    def _find_weather_markets(self) -> list:
        """Search prob.trade for weather-related markets."""
        all_markets = []
        for keyword in self.keywords[:3]:  # Limit API calls
            data = _safe_fetch("/markets/search", {"q": keyword, "limit": "10"})
            if data:
                all_markets.extend(data.get("markets", []))

        # Deduplicate by condition_id
        seen = set()
        unique = []
        for m in all_markets:
            cid = m.get("condition_id")
            if cid and cid not in seen:
                seen.add(cid)
                unique.append(m)
        return unique

    def _get_forecast_probability(self, question: str) -> Optional[float]:
        """
        Get forecast probability from NOAA API based on market question.

        Override this method with your own forecast data source.
        Default: returns None (no NOAA integration — set NOAA_API_TOKEN).

        Example integration:
            1. Parse location and metric from question
            2. Call NOAA API: https://api.weather.gov/gridpoints/{office}/{x},{y}/forecast
            3. Extract probability from forecast data
            4. Return as float 0.0-1.0
        """
        if not self.noaa_token:
            logger.debug("No NOAA token configured — skipping forecast lookup")
            return None

        # TODO: Implement NOAA API integration
        # This is intentionally left as a stub for users to implement
        # based on their specific weather market interests.
        #
        # See: https://www.weather.gov/documentation/services-web-api
        # Example: GET https://api.weather.gov/gridpoints/OKX/33,37/forecast
        #
        # Parse the question to extract:
        # - Location (city, state)
        # - Metric (temperature, precipitation, etc.)
        # - Threshold (above 90°F, etc.)
        # - Time window (this week, tomorrow, etc.)
        #
        # Then compare forecast data against the threshold.

        return None
```

### lib/strategies/whale_tracking.py

```python
"""
#9 Whale Portfolio Tracking — follow smart money wallets.

From the article: "Теневое копирование умных денег с винрейтом >70%
на нишевых рынках."

Logic:
1. Fetch top traders from prob.trade API (sorted by win rate)
2. Filter for whales with winRate > threshold
3. Fetch hot/breaking markets where whales are likely active
4. Buy on markets with high volume + whale activity signals

Parameters (config.strategy_params):
    min_win_rate:     0.65   Minimum win rate to consider a wallet "smart"
    min_trades:       50     Minimum trades to filter noise
    min_volume_24h:   5000   Only trade liquid markets
    order_size:       5      USDC per order
    trader_period:    7d     Leaderboard period (all|30d|7d|24h)
    trader_limit:     20     Number of top traders to fetch

Ref: https://github.com/NYTEMODEONLY/polyterm
"""

import sys
import os
from typing import List

sys.path.insert(0, os.environ.get(
    "PROBTRADE_SKILL_PATH",
    os.path.join(os.path.dirname(__file__), "..", "..", "..", "openclaw-skill", "lib"),
))

from ..strategy_base import (
    Strategy, Signal,
    get_yes_price, get_no_price, get_liquidity, get_volume_24h,
)


def _safe_fetch(endpoint, params=None):
    try:
        from api_client import fetch
        return fetch(endpoint, params)
    except SystemExit:
        return None


class WhaleTrackingStrategy(Strategy):
    name = "whale_tracking"

    def initialize(self, config: dict) -> None:
        self.min_win_rate = config.get("min_win_rate", 0.65)
        self.min_trades = config.get("min_trades", 50)
        self.min_volume_24h = config.get("min_volume_24h", 5000)
        self.order_size = config.get("order_size", 5)
        self.trader_period = config.get("trader_period", "7d")
        self.trader_limit = config.get("trader_limit", 20)
        self._smart_wallets = []

    def scan(self, markets: list, positions: list, balance: float) -> List[Signal]:
        # Refresh smart wallet list
        self._refresh_smart_wallets()
        if not self._smart_wallets:
            return []

        signals = []
        held = {p.get("conditionId") for p in positions}

        # Filter markets that smart money would trade:
        # high volume, good liquidity, active
        for m in markets:
            cid = m.get("condition_id")
            if not cid or cid in held:
                continue
            if not m.get("active") or not m.get("accepting_orders"):
                continue
            if m.get("closed"):
                continue
            if get_volume_24h(m) < self.min_volume_24h:
                continue
            if get_liquidity(m) < 3000:
                continue

            yes_price = get_yes_price(m)
            no_price = get_no_price(m)
            if yes_price is None or no_price is None:
                continue

            # Heuristic: smart money tends to buy the underdog
            # If yes_price is low (0.20-0.45) and volume is spiking,
            # this could be smart money accumulating
            volume = get_volume_24h(m)
            liquidity = get_liquidity(m)
            volume_to_liq_ratio = volume / liquidity if liquidity > 0 else 0

            # High volume relative to liquidity = unusual activity
            if volume_to_liq_ratio < 1.5:
                continue

            # Prefer underdog side (lower price = higher potential)
            if yes_price <= 0.45:
                outcome, price = "Yes", yes_price
            elif no_price <= 0.45:
                outcome, price = "No", no_price
            else:
                continue

            confidence = min(volume_to_liq_ratio / 5.0, 1.0)

            signals.append(Signal(
                market=cid,
                side="BUY",
                outcome=outcome,
                order_type="LIMIT",
                amount=self.order_size,
                price=price,
                confidence=confidence,
                reason=(
                    f"Smart money signal: vol/liq={volume_to_liq_ratio:.1f}x, "
                    f"{outcome}={price:.2f}, "
                    f"{len(self._smart_wallets)} whales tracked"
                ),
            ))

        signals.sort(key=lambda s: s.confidence, reverse=True)
        return signals

    def _refresh_smart_wallets(self):
        """Fetch top traders and filter by win rate."""
        data = _safe_fetch("/traders/top", {
            "limit": str(self.trader_limit),
            "sortBy": "winRate",
            "period": self.trader_period,
        })
        if not data:
            return

        traders = data.get("traders", [])
        self._smart_wallets = [
            t for t in traders
            if float(t.get("winRate", 0) or 0) >= self.min_win_rate
            and int(t.get("tradesCount", 0) or 0) >= self.min_trades
        ]
```

### lib/strategy_base.py

```python
"""
Base class for trading strategies.

To create a custom strategy:
1. Create a file in lib/strategies/ (e.g. my_strategy.py)
2. Subclass Strategy and implement initialize() and scan()
3. Set strategy: my_strategy in config.yaml
4. Run: python3 scripts/bot.py run

Example:
    class MyStrategy(Strategy):
        name = "my_strategy"

        def initialize(self, config):
            self.threshold = config.get("drop_threshold", -0.10)

        def scan(self, markets, positions, balance):
            signals = []
            for m in markets:
                drop = get_price_change(m)
                if drop and drop <= self.threshold:
                    signals.append(Signal(
                        market=m["condition_id"],
                        side="BUY", outcome="Yes",
                        order_type="LIMIT",
                        amount=5,
                        price=get_yes_price(m),
                        confidence=0.7,
                        reason=f"Price dropped {drop:.0%}"
                    ))
            return signals
"""

from dataclasses import dataclass, field
from typing import List, Optional
from abc import ABC, abstractmethod


@dataclass
class Signal:
    """A trading signal produced by a strategy."""
    market: str            # condition_id
    side: str              # BUY / SELL
    outcome: str           # Yes / No
    order_type: str        # MARKET / LIMIT
    amount: float          # USDC
    price: Optional[float] = None   # required for LIMIT orders
    confidence: float = 0.0         # 0.0 to 1.0
    reason: str = ""                # human-readable explanation


class Strategy(ABC):
    """Base class for all trading strategies."""
    name: str = "unnamed"

    @abstractmethod
    def initialize(self, config: dict) -> None:
        """Called once at startup. Use config['strategy_params'] for custom params."""
        pass

    @abstractmethod
    def scan(self, markets: list, positions: list, balance: float) -> List[Signal]:
        """
        Analyze markets and current state, return trading signals.

        Args:
            markets: list of market dicts from prob.trade API (breaking/hot/etc.)
            positions: list of current open positions
            balance: available USDC balance

        Returns:
            List of Signal objects. Engine will validate each through risk manager
            before execution.
        """
        pass

    def on_order_placed(self, signal: Signal, result: dict) -> None:
        """Optional callback after an order is placed. Override for tracking."""
        pass

    def on_cycle_end(self, signals_generated: int, orders_placed: int) -> None:
        """Optional callback at end of each scan cycle."""
        pass


# --- Helpers for extracting market data ---

def get_yes_price(market: dict) -> Optional[float]:
    """Extract YES token price from market dict."""
    tokens = market.get("tokens", {})
    t1 = tokens.get("token1") or {}
    price = t1.get("price")
    return float(price) if price is not None else None


def get_no_price(market: dict) -> Optional[float]:
    """Extract NO token price from market dict."""
    tokens = market.get("tokens", {})
    t2 = tokens.get("token2") or {}
    price = t2.get("price")
    return float(price) if price is not None else None


def get_price_change(market: dict) -> Optional[float]:
    """Extract 24h price change (absolute) from market dict."""
    pc = market.get("priceChange") or {}
    val = pc.get("oneDay")
    return float(val) if val is not None else None


def get_liquidity(market: dict) -> float:
    """Extract total liquidity from market dict."""
    liq = market.get("liquidity")
    if isinstance(liq, dict):
        return float(liq.get("total", 0) or 0)
    if liq is not None:
        return float(liq)
    return 0.0


def get_volume_24h(market: dict) -> float:
    """Extract 24h volume from market dict (API returns string)."""
    val = market.get("volume_24hr", 0)
    return float(val or 0)
```

### scripts/bot.py

```python
#!/usr/bin/env python3
"""
OpenClaw Trading Bot — CLI entry point.

Usage:
    python3 bot.py run                     Start autonomous trading loop
    python3 bot.py run --strategy momentum Override strategy from config
    python3 bot.py scan                    Single scan (show signals, no orders)
    python3 bot.py status                  Show balance, positions, orders
    python3 bot.py strategies              List available strategies
"""

import argparse
import json
import logging
import os
import sys

# Add lib to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from lib.engine import Engine, load_config
from lib.strategies import list_strategies


def setup_logging():
    logging.basicConfig(
        format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
        level=logging.INFO,
    )


def find_config() -> str:
    """Find config.yaml relative to script dir or cwd."""
    candidates = [
        os.path.join(os.path.dirname(__file__), "..", "config.yaml"),
        "config.yaml",
    ]
    for path in candidates:
        if os.path.exists(path):
            return os.path.abspath(path)
    print("Error: config.yaml not found", file=sys.stderr)
    sys.exit(1)


def apply_env_overrides(config: dict):
    """Override config values from environment variables."""
    if os.environ.get("DRY_RUN"):
        config["dry_run"] = os.environ["DRY_RUN"].lower() in ("true", "1", "yes")
    if os.environ.get("STRATEGY"):
        config["strategy"] = os.environ["STRATEGY"]
    if os.environ.get("LOOP_INTERVAL"):
        config["loop_interval_sec"] = int(os.environ["LOOP_INTERVAL"])


def cmd_run(args):
    config = load_config(find_config())
    apply_env_overrides(config)

    if args.strategy:
        config["strategy"] = args.strategy

    engine = Engine(config)
    engine.run()


def cmd_scan(args):
    config = load_config(find_config())
    apply_env_overrides(config)

    if args.strategy:
        config["strategy"] = args.strategy

    engine = Engine(config)
    signals = engine.scan_once()

    if not signals:
        print("No signals found")
        return

    print(f"\n{len(signals)} signal(s) found:\n")
    for i, s in enumerate(signals, 1):
        print(f"  {i}. {s.side} {s.outcome} — {s.market[:16]}...")
        print(f"     ${s.amount} @ {s.price or 'MARKET'} "
              f"(confidence: {s.confidence:.0%})")
        print(f"     Reason: {s.reason}")
        print()


def cmd_status(args):
    config = load_config(find_config())
    apply_env_overrides(config)

    # Need a strategy to instantiate engine, use config default
    engine = Engine(config)
    data = engine.status()

    print(json.dumps(data, indent=2, default=str))


def cmd_strategies(_args):
    names = list_strategies()
    if not names:
        print("No strategies found in lib/strategies/")
        return
    print("Available strategies:")
    for name in names:
        print(f"  - {name}")


def main():
    setup_logging()

    parser = argparse.ArgumentParser(
        description="OpenClaw Trading Bot for Polymarket via prob.trade"
    )
    subparsers = parser.add_subparsers(dest="command", help="Commands")

    # run
    sub = subparsers.add_parser("run", help="Start autonomous trading loop")
    sub.add_argument("--strategy", help="Override strategy name")
    sub.set_defaults(func=cmd_run)

    # scan
    sub = subparsers.add_parser("scan", help="Single scan (no orders)")
    sub.add_argument("--strategy", help="Override strategy name")
    sub.set_defaults(func=cmd_scan)

    # status
    sub = subparsers.add_parser("status", help="Balance, positions, orders")
    sub.set_defaults(func=cmd_status)

    # strategies
    sub = subparsers.add_parser("strategies", help="List available strategies")
    sub.set_defaults(func=cmd_strategies)

    args = parser.parse_args()
    if not args.command:
        parser.print_help()
        sys.exit(1)

    args.func(args)


if __name__ == "__main__":
    main()
```

