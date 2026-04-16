---
name: crypto-trader
description: |
  Automated cryptocurrency trading skill for OpenClaw. Supports 8 trading strategies
  (Grid Trading, DCA, Trend Following, Scalping, Arbitrage, Swing Trading, Copy Trading,
  Portfolio Rebalancing), multi-exchange connectivity (Binance, Bybit, Kraken, Coinbase),
  AI-driven sentiment analysis, comprehensive risk management, backtesting, paper trading,
  and real-time monitoring with Telegram/Discord/Email alerts.
  Use when the user asks about crypto trading, portfolio management, market analysis,
  starting/stopping strategies, checking balances, or running backtests.
metadata:
  openclaw:
    requires:
      bins: ["python3"]
      env: ["BINANCE_API_KEY", "BINANCE_API_SECRET"]
    primaryEnv: "BINANCE_API_KEY"
---

# Crypto Trader Skill

Automated cryptocurrency trading with 8 strategies, multi-exchange support, AI sentiment analysis, and comprehensive risk management.

**Important**: By default all operations run against **testnet** (paper trading). Set `CRYPTO_DEMO=false` only when you are absolutely certain the user wants to trade with real money.

## Prerequisites

Install dependencies once from the skill directory:

```bash
pip install -r {baseDir}/requirements.txt
```

Required environment variables (set in `.env` or via OpenClaw settings):

- `BINANCE_API_KEY` and `BINANCE_API_SECRET` (required for Binance)
- `CRYPTO_DEMO=true` (default: paper trading mode)

Optional:
- `BYBIT_API_KEY`, `BYBIT_API_SECRET` (for Bybit)
- `KRAKEN_API_KEY`, `KRAKEN_API_SECRET` (for Kraken)
- `COINBASE_API_KEY`, `COINBASE_API_SECRET` (for Coinbase)
- `TELEGRAM_BOT_TOKEN`, `TELEGRAM_CHAT_ID` (for Telegram alerts)
- `DISCORD_WEBHOOK_URL` (for Discord alerts)
- `CRYPTOPANIC_API_KEY` (for sentiment analysis)

## Available Modes

### 1. status -- Portfolio and strategy overview

```bash
python3 {baseDir}/scripts/main.py --mode status
```

Returns JSON with:
- Portfolio value per exchange
- Active strategies and their state
- Risk status (daily P&L, drawdown, kill switch)
- Environment (paper/live)

Use when the user asks: "How is my portfolio?", "What's running?", "Give me an overview."

### 2. balance -- Check exchange balances

```bash
python3 {baseDir}/scripts/main.py --mode balance
python3 {baseDir}/scripts/main.py --mode balance --exchange binance
```

Returns balances for the specified exchange (or all exchanges). Shows total, free, and used amounts per asset.

Use when the user asks: "How much BTC do I have?", "What's my balance?", "Show my funds."

### 3. start_strategy -- Start a trading strategy

```bash
python3 {baseDir}/scripts/main.py --mode start_strategy --strategy grid --params '{"symbol":"BTC/USDT","price_range":[90000,110000],"num_grids":10,"order_amount_usdt":10}'
python3 {baseDir}/scripts/main.py --mode start_strategy --strategy dca --params '{"symbol":"ETH/USDT","interval":"daily","amount_per_buy_usdt":5}'
python3 {baseDir}/scripts/main.py --mode start_strategy --strategy trend --params '{"symbol":"BTC/USDT","timeframe":"4h"}'
```

Supported strategies:

| Strategy | Name | Description |
|----------|------|-------------|
| Grid Trading | `grid_trading` | Buy/sell at evenly spaced price levels within a range |
| DCA | `dca` | Buy fixed amounts at regular intervals |
| Trend Following | `trend_following` | EMA crossover + RSI signals |
| Scalping | `scalping` | Fast small trades on spread/momentum |
| Arbitrage | `arbitrage` | Cross-exchange price difference exploitation |
| Swing Trading | `swing_trading` | Bollinger Bands + MACD, hold 2-14 days |
| Copy Trading | `copy_trading` | Replicate trades from tracked wallets/traders |
| Rebalancing | `rebalancing` | Maintain target portfolio allocation |

Each strategy uses defaults from `config/strategies.yaml` which can be overridden via `--params`.

**CRITICAL**: Always confirm with the user before starting a strategy. Show the parameters clearly and ask for approval.

Use when the user asks: "Start grid trading on BTC", "I want to DCA into ETH", "Follow the trend on SOL."

### 4. stop_strategy -- Stop a running strategy

```bash
python3 {baseDir}/scripts/main.py --mode stop_strategy --strategy-id <id>
```

Stops a specific strategy instance. The strategy ID is returned when starting and shown in the list.

### 5. list_strategies -- List all strategies

```bash
python3 {baseDir}/scripts/main.py --mode list_strategies
```

Returns all available and running strategies with their status, parameters, and performance stats.

### 6. backtest -- Test a strategy on historical data

```bash
python3 {baseDir}/scripts/main.py --mode backtest --strategy grid_trading --params '{"symbol":"BTC/USDT","price_range":[40000,50000],"num_grids":10}' --start 2025-01-01 --end 2025-12-31
python3 {baseDir}/scripts/main.py --mode backtest --strategy dca --params '{"symbol":"BTC/USDT","interval":"daily","amount_per_buy_usdt":10}' --start 2025-06-01 --end 2025-12-31
python3 {baseDir}/scripts/main.py --mode backtest --strategy trend_following --params '{"symbol":"BTC/USDT","timeframe":"4h"}' --start 2025-01-01 --end 2025-12-31
```

Returns performance metrics:
- Total return % vs buy-and-hold
- Win rate, trade count
- Max drawdown, Sharpe ratio
- Fee impact
- Individual order history

Results are saved to `data/backtests/`.

Use when the user asks: "Would grid trading have worked?", "Backtest DCA on ETH", "Test this strategy."

### 7. history -- Trade history

```bash
python3 {baseDir}/scripts/main.py --mode history --days 7
python3 {baseDir}/scripts/main.py --mode history --days 30
```

Returns completed orders from all exchanges for the last N days.

### 8. sentiment -- Market sentiment analysis

```bash
python3 {baseDir}/scripts/main.py --mode sentiment --symbol BTC
python3 {baseDir}/scripts/main.py --mode sentiment --symbol ETH
```

Analyzes sentiment from:
- Crypto news RSS feeds (CoinTelegraph, CoinDesk)
- CryptoPanic (requires API key)
- Reddit (r/cryptocurrency, r/bitcoin)
- Twitter (requires bearer token)

Returns aggregate score (-1.0 to 1.0) with labels: very_bearish, bearish, neutral, bullish, very_bullish.

Use when the user asks: "What's the market sentiment?", "Is BTC bullish right now?", "Any news about ETH?"

### 9. monitor -- Real-time monitoring daemon

```bash
python3 {baseDir}/scripts/main.py --mode monitor --action start
python3 {baseDir}/scripts/main.py --mode monitor --action status
python3 {baseDir}/scripts/main.py --mode monitor --action stop
```

The monitoring daemon runs in the background and:
- Checks open orders every 10 seconds
- Updates portfolio snapshot every 60 seconds
- Checks risk limits every 60 seconds
- Evaluates strategy signals every 5 minutes
- Runs sentiment analysis every 30 minutes
- Sends alerts via Telegram/Discord/Email

### 10. emergency_stop -- Kill switch

```bash
python3 {baseDir}/scripts/main.py --mode emergency_stop
```

Immediately:
1. Cancels ALL open orders on ALL exchanges
2. Stops ALL running strategies
3. Activates the kill switch (blocks all future trades)

The kill switch must be manually deactivated before trading can resume.

Use when the user says: "Stop everything!", "Emergency!", "Kill all trades."

## Configuration Files

### config/exchanges.yaml
Exchange connectivity settings, sandbox mode, rate limits.

### config/strategies.yaml
Default parameters for each strategy. Users can override via `--params`.

### config/risk_limits.yaml
Risk management rules:
- `max_position_size_pct`: Max portfolio % per position (default: 25%)
- `max_daily_loss_eur`: Emergency stop on daily loss (default: 50 EUR)
- `max_drawdown_pct`: Stop at drawdown from ATH (default: 15%)
- `max_order_size_eur`: Max per order (default: 100 EUR)
- `max_open_orders`: Max concurrent orders (default: 50)
- Stop-loss (fixed 5%, trailing 3%)
- Take-profit (10%, partial at 5%)

### config/notifications.yaml
Alert routing rules per event type and channel.

## Safety Rules

1. **NEVER** execute trades without explicit user confirmation in live mode.
2. Default mode is **paper trading** (`CRYPTO_DEMO=true`). Remind the user which mode is active.
3. API keys must have **TRADE** permissions only. **NEVER** withdrawal permissions.
4. Risk limits are enforced automatically. If a limit is hit, explain to the user what happened.
5. Emergency stop is always available and overrides everything.
6. Always show estimated cost and risk before confirming a trade.
7. If `CRYPTO_DEMO=false`, warn the user clearly that this uses **real money**.
8. Log all actions. The user can review history at any time.
9. When starting a strategy, show the full parameter set and ask for confirmation.
10. Never bypass risk limits, even if the user asks. Explain why the limit exists.

## Output Format

All modes return structured JSON to stdout. Parse it and present a human-readable summary to the user. Highlight important numbers (P&L, prices, risk metrics). Use clear formatting with tables where appropriate.

## Running Tests

```bash
cd {baseDir}
pip install pytest
python -m pytest tests/ -v
```

## Troubleshooting

### "Exchange not initialized"
Check that the API key and secret are set in environment variables for the target exchange.

### "Authentication failed"
Verify your API keys are correct and not expired. For testnet, make sure you're using testnet keys.

### "Rate limit reached"
The skill automatically retries with backoff. If persistent, reduce strategy evaluation frequency.

### "Kill switch is active"
The emergency stop was triggered. Review what happened, then deactivate:
The kill switch state is stored in `~/.openclaw/.crypto-trader-risk-state.json`. Set `"killed": false` to reset, or use a future CLI command to deactivate.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "nandichi",
  "slug": "crypto-trader",
  "displayName": "crypto-trader",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771279933414,
    "commit": "https://github.com/openclaw/skills/commit/c468f32c9d4c9c8f884bcd501244ec74493ae50c"
  },
  "history": []
}
```

### config/cron_examples.yaml

```yaml
# =============================================================================
# Recommended Cron Jobs for Crypto Trader Skill
# =============================================================================
# These are example cron jobs that can be added to OpenClaw's cron/jobs.json
# via the chat interface. They are NOT automatically activated.
#
# To activate, ask OpenClaw to add these cron jobs.

recommended_jobs:
  - name: "Daily Portfolio Summary"
    description: "Send daily portfolio overview at 8 PM"
    schedule: "0 20 * * *"
    example_cron_entry:
      sessionTarget: "main"
      payload:
        kind: "systemEvent"
        message: "Run the crypto-trader skill in status mode and send a summary of the portfolio to Telegram. Include balances, active strategies, daily P&L, and any risk warnings."

  - name: "Hourly Risk Check"
    description: "Check risk limits and alert on warnings"
    schedule: "0 * * * *"
    example_cron_entry:
      sessionTarget: "isolated"
      payload:
        kind: "agentTurn"
        message: "AUTONOMOUS: Run crypto-trader --mode status. If daily loss exceeds 80% of limit or drawdown exceeds 80% of max, send a Telegram alert."

  - name: "Morning Market Briefing"
    description: "Sentiment analysis at 8 AM"
    schedule: "0 8 * * *"
    example_cron_entry:
      sessionTarget: "main"
      payload:
        kind: "systemEvent"
        message: "Run crypto-trader sentiment analysis for BTC and ETH. Summarize the market mood and any significant news."

  - name: "Weekly Performance Report"
    description: "Comprehensive weekly review on Sunday evening"
    schedule: "0 18 * * 0"
    example_cron_entry:
      sessionTarget: "main"
      payload:
        kind: "systemEvent"
        message: "Run crypto-trader --mode history --days 7 and generate a weekly performance report. Compare strategy performance, highlight best/worst trades, and suggest adjustments."
```

### config/exchanges.yaml

```yaml
# =============================================================================
# Exchange Configuration
# =============================================================================
# API keys are loaded from environment variables. This file configures
# exchange-specific settings like rate limits and testnet URLs.

exchanges:
  binance:
    enabled: true
    sandbox: true
    rate_limit_ms: 100
    default_type: spot
    sandbox_urls:
      api: "https://testnet.binance.vision/api"
      ws: "wss://stream.testnet.binance.vision/ws"

  bybit:
    enabled: false
    sandbox: true
    rate_limit_ms: 100
    default_type: spot

  kraken:
    enabled: false
    sandbox: false
    rate_limit_ms: 200
    default_type: spot

  coinbase:
    enabled: false
    sandbox: true
    rate_limit_ms: 100
    default_type: spot

# Default trading pair for quick commands
default_symbol: "BTC/USDT"

# Default quote currency
quote_currency: "USDT"
```

### config/notifications.yaml

```yaml
# =============================================================================
# Notification Configuration
# =============================================================================

notifications:
  telegram:
    enabled: true
    # bot_token and chat_id from env: TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID

  discord:
    enabled: true
    # webhook_url from env: DISCORD_WEBHOOK_URL

  email:
    enabled: false
    # smtp settings from env: EMAIL_SMTP_HOST, EMAIL_FROM, etc.

# Rate limiting for alerts
rate_limit:
  max_alerts_per_minute: 10
  cooldown_seconds: 60

# Alert rules
alerts:
  - type: trade_executed
    channels: [telegram, discord]
    priority: normal

  - type: risk_limit_hit
    channels: [telegram, discord, email]
    priority: high

  - type: strategy_error
    channels: [telegram]
    priority: high

  - type: daily_summary
    channels: [telegram]
    schedule: "0 20 * * *"
    priority: normal

  - type: large_loss
    threshold_pct: 5.0
    channels: [telegram, discord, email]
    priority: critical

  - type: strategy_started
    channels: [telegram]
    priority: normal

  - type: strategy_stopped
    channels: [telegram]
    priority: normal

  - type: emergency_stop
    channels: [telegram, discord, email]
    priority: critical

  - type: sentiment_alert
    threshold_score: 0.7
    channels: [telegram]
    priority: normal
```

### config/risk_limits.yaml

```yaml
# =============================================================================
# Risk Management Configuration
# =============================================================================

global_limits:
  # Maximum percentage of total portfolio per single position
  max_position_size_pct: 25.0

  # Maximum loss in EUR per day before emergency stop
  max_daily_loss_eur: 50.0

  # Maximum drawdown percentage from portfolio ATH before full stop
  max_drawdown_pct: 15.0

  # Maximum amount in EUR per single order
  max_order_size_eur: 100.0

  # Maximum number of open orders across all strategies
  max_open_orders: 50

  # Minimum cash reserve percentage
  min_cash_reserve_pct: 10.0

  # Emergency kill-switch: stop everything if total loss exceeds this
  emergency_stop_loss_pct: 20.0

# Per-strategy risk overrides (override global limits)
strategy_overrides:
  grid_trading:
    max_order_size_eur: 50.0
    max_open_orders: 20

  dca:
    max_order_size_eur: 25.0
    max_open_orders: 5

  trend_following:
    max_order_size_eur: 75.0
    max_open_orders: 3

  scalping:
    max_order_size_eur: 30.0
    max_open_orders: 10

  arbitrage:
    max_order_size_eur: 100.0
    max_open_orders: 4

  swing_trading:
    max_order_size_eur: 75.0
    max_open_orders: 3

  copy_trading:
    max_order_size_eur: 50.0
    max_open_orders: 5

  rebalancing:
    max_order_size_eur: 100.0
    max_open_orders: 10

# Stop-loss defaults
stop_loss:
  enabled: true
  default_pct: 5.0
  trailing_enabled: false
  trailing_pct: 3.0

# Take-profit defaults
take_profit:
  enabled: true
  default_pct: 10.0
  partial_exit_enabled: false
  partial_exit_pct: 50.0
  partial_exit_trigger_pct: 5.0
```

### config/strategies.yaml

```yaml
# =============================================================================
# Strategy Configuration
# =============================================================================

grid_trading:
  enabled: true
  default_params:
    symbol: "BTC/USDT"
    price_range: [90000, 110000]
    num_grids: 10
    order_amount_usdt: 10.0
    rebalance_on_breakout: true

dca:
  enabled: true
  default_params:
    symbol: "BTC/USDT"
    interval: "daily"
    amount_per_buy_usdt: 10.0
    max_total_investment_usdt: 1000.0

trend_following:
  enabled: true
  default_params:
    symbol: "BTC/USDT"
    timeframe: "4h"
    ema_short: 9
    ema_long: 21
    rsi_period: 14
    rsi_overbought: 70
    rsi_oversold: 30
    order_amount_usdt: 25.0

scalping:
  enabled: false
  default_params:
    symbol: "BTC/USDT"
    timeframe: "1m"
    spread_threshold_pct: 0.1
    profit_target_pct: 0.15
    max_hold_seconds: 300
    order_amount_usdt: 20.0

arbitrage:
  enabled: false
  default_params:
    symbol: "BTC/USDT"
    exchanges: ["binance", "bybit"]
    min_spread_pct: 0.3
    order_amount_usdt: 50.0

swing_trading:
  enabled: false
  default_params:
    symbol: "BTC/USDT"
    timeframe: "1d"
    bb_period: 20
    bb_std: 2.0
    macd_fast: 12
    macd_slow: 26
    macd_signal: 9
    order_amount_usdt: 50.0
    max_hold_days: 14

copy_trading:
  enabled: false
  default_params:
    source: "binance_leaderboard"
    wallet_addresses: []
    max_copy_amount_usdt: 25.0
    delay_seconds: 5

rebalancing:
  enabled: false
  default_params:
    target_allocation:
      BTC/USDT: 40.0
      ETH/USDT: 30.0
      SOL/USDT: 20.0
      _cash: 10.0
    rebalance_threshold_pct: 5.0
    interval: "weekly"
```

### requirements.txt

```text
ccxt>=4.5.37
pandas>=2.2.0
pandas-ta>=0.4.71b0
numpy>=1.26.0
pyyaml>=6.0.1
python-dotenv>=1.0.1
apscheduler>=3.10.4
requests>=2.31.0
aiohttp>=3.9.0
websockets>=12.0
python-telegram-bot>=21.0
discord.py>=2.3.2
tweepy>=4.14.0
praw>=7.7.1
vaderSentiment>=3.3.2
transformers>=4.40.0
torch>=2.2.0
feedparser>=6.0.11
beautifulsoup4>=4.12.3
sqlite-utils>=3.36
```

### scripts/__init__.py

```python
```

### scripts/backtester.py

```python
"""
Backtester -- historical strategy testing framework.

Fetches historical OHLCV data from exchanges via CCXT, simulates strategy
execution with realistic slippage and fees, and reports performance metrics.
Results are saved to data/backtests/ for later comparison.
"""
from __future__ import annotations

import json
import logging
import math
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional

import pandas as pd

logger = logging.getLogger("crypto-trader.backtester")

_PROJECT_ROOT = Path(__file__).resolve().parent.parent
_BACKTESTS_DIR = _PROJECT_ROOT / "data" / "backtests"


class SimulatedOrder:
    """Represents a simulated order during backtesting."""

    def __init__(
        self,
        symbol: str,
        side: str,
        amount: float,
        price: float,
        timestamp: int,
        fee_pct: float = 0.1,
    ) -> None:
        self.symbol = symbol
        self.side = side
        self.amount = amount
        self.price = price
        self.timestamp = timestamp
        self.fee_pct = fee_pct
        self.fee = (amount * price) * (fee_pct / 100)
        self.cost = amount * price

    def to_dict(self) -> Dict[str, Any]:
        return {
            "symbol": self.symbol,
            "side": self.side,
            "amount": self.amount,
            "price": self.price,
            "cost": round(self.cost, 2),
            "fee": round(self.fee, 4),
            "timestamp": self.timestamp,
        }


class Backtester:
    """Run historical backtests for trading strategies."""

    def __init__(
        self,
        exchange_manager: Any,
        slippage_pct: float = 0.05,
        fee_pct: float = 0.1,
        initial_balance: float = 1000.0,
    ) -> None:
        self.exchange_manager = exchange_manager
        self.slippage_pct = slippage_pct
        self.fee_pct = fee_pct
        self.initial_balance = initial_balance

    def run(
        self,
        strategy_name: str,
        params: Dict[str, Any],
        start_date: str,
        end_date: str,
    ) -> Dict[str, Any]:
        """Run a backtest for the given strategy and date range.

        Returns a results dict with performance metrics.
        """
        symbol = params.get("symbol", "BTC/USDT")
        timeframe = params.get("timeframe", "1h")
        exchange_name = params.get("exchange", "")

        if not exchange_name:
            available = self.exchange_manager.available_exchanges
            if available:
                exchange_name = available[0]
            else:
                return {"status": "error", "message": "No exchanges available for data."}

        start_ts = int(datetime.strptime(start_date, "%Y-%m-%d").replace(tzinfo=timezone.utc).timestamp() * 1000)
        end_ts = int(datetime.strptime(end_date, "%Y-%m-%d").replace(tzinfo=timezone.utc).timestamp() * 1000)

        logger.info("Fetching historical data for %s from %s to %s...", symbol, start_date, end_date)
        ohlcv_data = self._fetch_historical_data(exchange_name, symbol, timeframe, start_ts, end_ts)

        if len(ohlcv_data) < 50:
            return {
                "status": "error",
                "message": f"Not enough historical data: {len(ohlcv_data)} candles (need at least 50).",
            }

        logger.info("Running backtest with %d candles...", len(ohlcv_data))

        if strategy_name == "grid_trading":
            results = self._backtest_grid(ohlcv_data, params)
        elif strategy_name == "dca":
            results = self._backtest_dca(ohlcv_data, params)
        elif strategy_name in ("trend_following", "trend"):
            results = self._backtest_trend(ohlcv_data, params)
        else:
            return {
                "status": "error",
                "message": f"Backtest not implemented for strategy: {strategy_name}",
            }

        results["strategy"] = strategy_name
        results["symbol"] = symbol
        results["timeframe"] = timeframe
        results["start_date"] = start_date
        results["end_date"] = end_date
        results["candles"] = len(ohlcv_data)
        results["initial_balance_usdt"] = self.initial_balance
        results["slippage_pct"] = self.slippage_pct
        results["fee_pct"] = self.fee_pct

        self._save_results(results, strategy_name)

        return {"status": "ok", **results}

    def _fetch_historical_data(
        self, exchange_name: str, symbol: str, timeframe: str,
        start_ts: int, end_ts: int,
    ) -> List[List[Any]]:
        """Fetch all OHLCV data between start and end timestamps."""
        all_data: List[List[Any]] = []
        current_ts = start_ts

        while current_ts < end_ts:
            try:
                batch = self.exchange_manager.get_ohlcv(
                    exchange_name, symbol, timeframe, limit=1000, since=current_ts,
                )
            except Exception as exc:
                logger.error("Failed to fetch OHLCV batch: %s", exc)
                break

            if not batch:
                break

            for candle in batch:
                if candle[0] <= end_ts:
                    all_data.append(candle)

            last_ts = batch[-1][0]
            if last_ts <= current_ts:
                break
            current_ts = last_ts + 1

        return all_data

    # ------------------------------------------------------------------
    # Strategy-specific backtests
    # ------------------------------------------------------------------

    def _backtest_grid(self, ohlcv: List[List[Any]], params: Dict[str, Any]) -> Dict[str, Any]:
        """Simulate grid trading on historical data."""
        price_range = params.get("price_range", [0, 0])
        num_grids = params.get("num_grids", 10)
        order_amount = params.get("order_amount_usdt", 10.0)

        lower = price_range[0]
        upper = price_range[1]
        spacing = (upper - lower) / num_grids
        grid_levels = [round(lower + i * spacing, 2) for i in range(num_grids + 1)]

        balance_usdt = self.initial_balance
        balance_crypto = 0.0
        orders: List[Dict[str, Any]] = []
        total_fees = 0.0
        wins = 0
        losses = 0

        bought_at: Dict[str, float] = {}

        for candle in ohlcv:
            ts, o, h, l, c, v = candle
            for level in grid_levels:
                if l <= level <= h:
                    slipped_price = level * (1 + self.slippage_pct / 100)
                    level_key = f"{level:.2f}"

                    if level < c and balance_usdt >= order_amount:
                        amount = order_amount / slipped_price
                        fee = order_amount * (self.fee_pct / 100)
                        balance_usdt -= (order_amount + fee)
                        balance_crypto += amount
                        total_fees += fee
                        bought_at[level_key] = slipped_price
                        orders.append(SimulatedOrder(
                            params.get("symbol", "BTC/USDT"), "buy",
                            amount, slipped_price, ts, self.fee_pct,
                        ).to_dict())

                    elif level > c and level_key in bought_at:
                        entry = bought_at.pop(level_key)
                        sell_price = level * (1 - self.slippage_pct / 100)
                        amount = order_amount / entry
                        if balance_crypto >= amount:
                            revenue = amount * sell_price
                            fee = revenue * (self.fee_pct / 100)
                            balance_crypto -= amount
                            balance_usdt += (revenue - fee)
                            total_fees += fee
                            if sell_price > entry:
                                wins += 1
                            else:
                                losses += 1
                            orders.append(SimulatedOrder(
                                params.get("symbol", "BTC/USDT"), "sell",
                                amount, sell_price, ts, self.fee_pct,
                            ).to_dict())

        final_price = ohlcv[-1][4]
        final_value = balance_usdt + (balance_crypto * final_price)

        return self._compute_metrics(final_value, orders, total_fees, wins, losses, ohlcv)

    def _backtest_dca(self, ohlcv: List[List[Any]], params: Dict[str, Any]) -> Dict[str, Any]:
        """Simulate DCA on historical data."""
        amount_per_buy = params.get("amount_per_buy_usdt", 10.0)
        interval = params.get("interval", "daily")

        interval_candles = {"hourly": 1, "daily": 24, "weekly": 168, "monthly": 720}
        skip = interval_candles.get(interval, 24)

        balance_usdt = self.initial_balance
        balance_crypto = 0.0
        orders: List[Dict[str, Any]] = []
        total_fees = 0.0
        total_invested = 0.0

        for i in range(0, len(ohlcv), skip):
            candle = ohlcv[i]
            ts, o, h, l, c, v = candle
            price = c * (1 + self.slippage_pct / 100)

            if balance_usdt >= amount_per_buy:
                amount = amount_per_buy / price
                fee = amount_per_buy * (self.fee_pct / 100)
                balance_usdt -= (amount_per_buy + fee)
                balance_crypto += amount
                total_fees += fee
                total_invested += amount_per_buy
                orders.append(SimulatedOrder(
                    params.get("symbol", "BTC/USDT"), "buy",
                    amount, price, ts, self.fee_pct,
                ).to_dict())

        final_price = ohlcv[-1][4]
        final_value = balance_usdt + (balance_crypto * final_price)

        metrics = self._compute_metrics(final_value, orders, total_fees, len(orders), 0, ohlcv)
        metrics["total_invested_usdt"] = round(total_invested, 2)
        metrics["total_crypto_bought"] = round(balance_crypto, 8)
        if balance_crypto > 0:
            metrics["avg_buy_price"] = round(total_invested / balance_crypto, 2)
        return metrics

    def _backtest_trend(self, ohlcv: List[List[Any]], params: Dict[str, Any]) -> Dict[str, Any]:
        """Simulate trend following on historical data."""
        ema_short_p = params.get("ema_short", 9)
        ema_long_p = params.get("ema_long", 21)
        rsi_period = params.get("rsi_period", 14)
        rsi_overbought = params.get("rsi_overbought", 70)
        order_amount = params.get("order_amount_usdt", 25.0)

        df = pd.DataFrame(ohlcv, columns=["timestamp", "open", "high", "low", "close", "volume"])
        df["ema_short"] = df["close"].ewm(span=ema_short_p, adjust=False).mean()
        df["ema_long"] = df["close"].ewm(span=ema_long_p, adjust=False).mean()

        delta = df["close"].diff()
        gain = delta.where(delta > 0, 0.0)
        loss = (-delta).where(delta < 0, 0.0)
        avg_gain = gain.ewm(com=rsi_period - 1, min_periods=rsi_period).mean()
        avg_loss = loss.ewm(com=rsi_period - 1, min_periods=rsi_period).mean()
        rs = avg_gain / avg_loss.replace(0, float("inf"))
        df["rsi"] = 100.0 - (100.0 / (1.0 + rs))

        balance_usdt = self.initial_balance
        balance_crypto = 0.0
        orders: List[Dict[str, Any]] = []
        total_fees = 0.0
        wins = 0
        losses = 0
        position = None
        entry_price = 0.0

        for i in range(max(ema_long_p, rsi_period) + 1, len(df)):
            row = df.iloc[i]
            prev = df.iloc[i - 1]
            price = row["close"]
            ts = int(row["timestamp"])

            bullish_cross = prev["ema_short"] <= prev["ema_long"] and row["ema_short"] > row["ema_long"]
            bearish_cross = prev["ema_short"] >= prev["ema_long"] and row["ema_short"] < row["ema_long"]

            if bullish_cross and row["rsi"] < rsi_overbought and position is None:
                buy_price = price * (1 + self.slippage_pct / 100)
                if balance_usdt >= order_amount:
                    amount = order_amount / buy_price
                    fee = order_amount * (self.fee_pct / 100)
                    balance_usdt -= (order_amount + fee)
                    balance_crypto += amount
                    total_fees += fee
                    position = "long"
                    entry_price = buy_price
                    orders.append(SimulatedOrder(
                        params.get("symbol", "BTC/USDT"), "buy",
                        amount, buy_price, ts, self.fee_pct,
                    ).to_dict())

            elif (bearish_cross or row["rsi"] > rsi_overbought) and position == "long":
                sell_price = price * (1 - self.slippage_pct / 100)
                if balance_crypto > 0:
                    revenue = balance_crypto * sell_price
                    fee = revenue * (self.fee_pct / 100)
                    balance_usdt += (revenue - fee)
                    total_fees += fee
                    if sell_price > entry_price:
                        wins += 1
                    else:
                        losses += 1
                    orders.append(SimulatedOrder(
                        params.get("symbol", "BTC/USDT"), "sell",
                        balance_crypto, sell_price, ts, self.fee_pct,
                    ).to_dict())
                    balance_crypto = 0.0
                    position = None

        final_price = ohlcv[-1][4]
        final_value = balance_usdt + (balance_crypto * final_price)
        return self._compute_metrics(final_value, orders, total_fees, wins, losses, ohlcv)

    # ------------------------------------------------------------------
    # Metrics
    # ------------------------------------------------------------------

    def _compute_metrics(
        self,
        final_value: float,
        orders: List[Dict[str, Any]],
        total_fees: float,
        wins: int,
        losses: int,
        ohlcv: List[List[Any]],
    ) -> Dict[str, Any]:
        """Compute performance metrics from backtest results."""
        total_return_pct = ((final_value - self.initial_balance) / self.initial_balance) * 100

        buy_and_hold_start = ohlcv[0][4]
        buy_and_hold_end = ohlcv[-1][4]
        buy_and_hold_return = ((buy_and_hold_end - buy_and_hold_start) / buy_and_hold_start) * 100

        total_trades = wins + losses
        win_rate = (wins / total_trades * 100) if total_trades > 0 else 0

        equity_curve = [self.initial_balance]
        running = self.initial_balance
        for order in orders:
            if order["side"] == "buy":
                running -= order["cost"]
            else:
                running += order["cost"]
            equity_curve.append(running)

        max_drawdown = 0.0
        peak = equity_curve[0]
        for val in equity_curve:
            if val > peak:
                peak = val
            dd = ((peak - val) / peak) * 100 if peak > 0 else 0
            if dd > max_drawdown:
                max_drawdown = dd

        returns = []
        for i in range(1, len(equity_curve)):
            if equity_curve[i - 1] > 0:
                r = (equity_curve[i] - equity_curve[i - 1]) / equity_curve[i - 1]
                returns.append(r)

        sharpe = 0.0
        if returns:
            avg_return = sum(returns) / len(returns)
            std_return = (sum((r - avg_return) ** 2 for r in returns) / len(returns)) ** 0.5
            if std_return > 0:
                sharpe = (avg_return / std_return) * (252 ** 0.5)

        return {
            "final_value_usdt": round(final_value, 2),
            "total_return_pct": round(total_return_pct, 2),
            "buy_and_hold_return_pct": round(buy_and_hold_return, 2),
            "total_trades": total_trades,
            "wins": wins,
            "losses": losses,
            "win_rate_pct": round(win_rate, 1),
            "total_fees_usdt": round(total_fees, 2),
            "max_drawdown_pct": round(max_drawdown, 2),
            "sharpe_ratio": round(sharpe, 2),
            "orders": orders[:100],
        }

    # ------------------------------------------------------------------
    # Persistence
    # ------------------------------------------------------------------

    def _save_results(self, results: Dict[str, Any], strategy_name: str) -> None:
        """Save backtest results to disk."""
        _BACKTESTS_DIR.mkdir(parents=True, exist_ok=True)
        ts = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
        filename = f"{strategy_name}_{ts}.json"
        path = _BACKTESTS_DIR / filename
        with open(path, "w", encoding="utf-8") as fh:
            json.dump(results, fh, indent=2, default=str)
        logger.info("Backtest results saved to %s", path)
```

### scripts/cache.py

```python
"""
In-memory TTL cache for exchange data.

Reduces redundant API calls by caching responses for a configurable
time-to-live period. Thread-safe for use with async strategies.
"""
from __future__ import annotations

import threading
import time
from typing import Any, Dict, Optional


class TTLCache:
    """Simple thread-safe in-memory cache with per-key TTL."""

    def __init__(self, default_ttl: float = 60.0) -> None:
        self._default_ttl = default_ttl
        self._store: Dict[str, Dict[str, Any]] = {}
        self._lock = threading.Lock()

    def get(self, key: str) -> Optional[Any]:
        """Return cached value if it exists and has not expired."""
        with self._lock:
            entry = self._store.get(key)
            if entry is None:
                return None
            if time.time() > entry["expires_at"]:
                del self._store[key]
                return None
            return entry["value"]

    def set(self, key: str, value: Any, ttl: Optional[float] = None) -> None:
        """Store a value with an optional custom TTL."""
        with self._lock:
            self._store[key] = {
                "value": value,
                "expires_at": time.time() + (ttl if ttl is not None else self._default_ttl),
            }

    def invalidate(self, key: str) -> None:
        """Remove a specific key from the cache."""
        with self._lock:
            self._store.pop(key, None)

    def clear(self) -> None:
        """Remove all entries from the cache."""
        with self._lock:
            self._store.clear()

    def prune(self) -> int:
        """Remove all expired entries. Returns the number of entries removed."""
        now = time.time()
        removed = 0
        with self._lock:
            expired_keys = [
                k for k, v in self._store.items() if now > v["expires_at"]
            ]
            for k in expired_keys:
                del self._store[k]
                removed += 1
        return removed
```

### scripts/exchange_manager.py

```python
"""
Exchange Manager -- unified CCXT wrapper for multi-exchange crypto trading.

Handles authentication, rate-limit awareness, caching, retry logic, sandbox
mode, and all required REST endpoints for balances, tickers, order books,
orders, and OHLCV data.
"""
from __future__ import annotations

import logging
import os
import time
from pathlib import Path
from typing import Any, Dict, List, Optional

import ccxt
import yaml

from cache import TTLCache

logger = logging.getLogger("crypto-trader.exchange")

_SCRIPTS_DIR = Path(__file__).resolve().parent
_PROJECT_ROOT = _SCRIPTS_DIR.parent
_CONFIG_DIR = _PROJECT_ROOT / "config"

_MAX_RETRIES = 3
_RETRY_BACKOFF_BASE = 1.5

_ERROR_MESSAGES: Dict[int, str] = {
    400: "Bad request. Check your parameters.",
    401: "Invalid API credentials. Check your API key and secret.",
    403: "Access denied. Your API key lacks the required permissions.",
    404: "Resource not found. Check the symbol or order ID.",
    429: "Rate limit reached. Retrying after delay.",
    418: "IP has been auto-banned for exceeding rate limits.",
}

_ENV_KEY_MAP: Dict[str, Dict[str, str]] = {
    "binance": {"key": "BINANCE_API_KEY", "secret": "BINANCE_API_SECRET"},
    "bybit": {"key": "BYBIT_API_KEY", "secret": "BYBIT_API_SECRET"},
    "kraken": {"key": "KRAKEN_API_KEY", "secret": "KRAKEN_API_SECRET"},
    "coinbase": {"key": "COINBASE_API_KEY", "secret": "COINBASE_API_SECRET"},
}


class ExchangeError(Exception):
    """Raised when an exchange API call fails after retries."""

    def __init__(self, exchange: str, message: str, status_code: Optional[int] = None) -> None:
        self.exchange = exchange
        self.status_code = status_code
        self.message = message
        super().__init__(f"[{exchange}] {message}")


class ExchangeManager:
    """Unified wrapper around CCXT exchanges with retry, caching, and sandbox."""

    def __init__(self, config_path: Optional[str] = None) -> None:
        self._config = self._load_config(config_path)
        self._exchanges: Dict[str, ccxt.Exchange] = {}
        self._cache = TTLCache(default_ttl=30.0)
        self._rate_limits: Dict[str, float] = {}
        self._demo = os.environ.get("CRYPTO_DEMO", "true").lower() == "true"

        self._init_exchanges()

    # ------------------------------------------------------------------
    # Initialization
    # ------------------------------------------------------------------

    @staticmethod
    def _load_config(config_path: Optional[str] = None) -> Dict[str, Any]:
        path = Path(config_path) if config_path else _CONFIG_DIR / "exchanges.yaml"
        if not path.exists():
            return {"exchanges": {}}
        with open(path, "r", encoding="utf-8") as fh:
            return yaml.safe_load(fh) or {"exchanges": {}}

    def _init_exchanges(self) -> None:
        """Initialize all enabled exchanges from config."""
        exchanges_cfg = self._config.get("exchanges", {})

        for name, cfg in exchanges_cfg.items():
            if not cfg.get("enabled", False):
                continue

            env_keys = _ENV_KEY_MAP.get(name, {})
            api_key = os.environ.get(env_keys.get("key", ""), "")
            api_secret = os.environ.get(env_keys.get("secret", ""), "")

            if not api_key or not api_secret:
                logger.warning("Skipping %s: API key or secret not set in environment.", name)
                continue

            exchange_class = getattr(ccxt, name, None)
            if exchange_class is None:
                logger.warning("Skipping %s: not supported by CCXT.", name)
                continue

            exchange_opts: Dict[str, Any] = {
                "apiKey": api_key,
                "secret": api_secret,
                "enableRateLimit": True,
                "options": {
                    "defaultType": cfg.get("default_type", "spot"),
                },
            }

            exchange = exchange_class(exchange_opts)

            use_sandbox = cfg.get("sandbox", self._demo)
            if use_sandbox:
                sandbox_urls = cfg.get("sandbox_urls")
                if sandbox_urls:
                    if "api" in sandbox_urls:
                        if isinstance(exchange.urls.get("api"), dict):
                            for key in exchange.urls["api"]:
                                exchange.urls["api"][key] = sandbox_urls["api"]
                        else:
                            exchange.urls["api"] = sandbox_urls["api"]
                    if "ws" in sandbox_urls:
                        exchange.urls["ws"] = sandbox_urls["ws"]
                    logger.info("Exchange %s: using custom sandbox URLs.", name)
                else:
                    try:
                        exchange.set_sandbox_mode(True)
                        logger.info("Exchange %s: sandbox mode enabled via CCXT.", name)
                    except Exception:
                        logger.warning("Exchange %s: sandbox mode not available, using live URLs.", name)

            self._exchanges[name] = exchange
            logger.info("Exchange %s initialized (sandbox=%s).", name, use_sandbox)

    # ------------------------------------------------------------------
    # Internal helpers
    # ------------------------------------------------------------------

    @property
    def demo(self) -> bool:
        return self._demo

    @property
    def available_exchanges(self) -> List[str]:
        return list(self._exchanges.keys())

    def _get_exchange(self, name: str) -> ccxt.Exchange:
        exchange = self._exchanges.get(name)
        if exchange is None:
            available = ", ".join(self._exchanges.keys()) or "none"
            raise ExchangeError(name, f"Exchange not initialized. Available: {available}")
        return exchange

    def _wait_for_rate_limit(self, exchange_name: str, min_interval_ms: float) -> None:
        key = exchange_name
        now = time.time()
        earliest = self._rate_limits.get(key, 0.0)
        if now < earliest:
            sleep_time = earliest - now
            logger.debug("Rate limit: sleeping %.2fs for %s", sleep_time, exchange_name)
            time.sleep(sleep_time)
        self._rate_limits[key] = time.time() + (min_interval_ms / 1000.0)

    def _execute_with_retry(
        self,
        exchange_name: str,
        operation: str,
        func: Any,
        *args: Any,
        **kwargs: Any,
    ) -> Any:
        exchange_cfg = self._config.get("exchanges", {}).get(exchange_name, {})
        rate_limit_ms = exchange_cfg.get("rate_limit_ms", 100)

        last_error: Optional[Exception] = None
        for attempt in range(1, _MAX_RETRIES + 1):
            try:
                self._wait_for_rate_limit(exchange_name, rate_limit_ms)
                result = func(*args, **kwargs)
                return result
            except ccxt.RateLimitExceeded as exc:
                wait = _RETRY_BACKOFF_BASE ** attempt
                logger.warning(
                    "%s %s: rate limit (attempt %d/%d), waiting %.1fs",
                    exchange_name, operation, attempt, _MAX_RETRIES, wait,
                )
                time.sleep(wait)
                last_error = exc
            except ccxt.NetworkError as exc:
                wait = _RETRY_BACKOFF_BASE ** attempt
                logger.warning(
                    "%s %s: network error (attempt %d/%d): %s",
                    exchange_name, operation, attempt, _MAX_RETRIES, str(exc),
                )
                time.sleep(wait)
                last_error = exc
            except ccxt.ExchangeNotAvailable as exc:
                wait = _RETRY_BACKOFF_BASE ** attempt * 2
                logger.warning(
                    "%s %s: exchange unavailable (attempt %d/%d)",
                    exchange_name, operation, attempt, _MAX_RETRIES,
                )
                time.sleep(wait)
                last_error = exc
            except ccxt.AuthenticationError as exc:
                raise ExchangeError(
                    exchange_name,
                    f"Authentication failed: {exc}",
                    status_code=401,
                ) from exc
            except ccxt.InsufficientFunds as exc:
                raise ExchangeError(
                    exchange_name,
                    f"Insufficient funds: {exc}",
                    status_code=400,
                ) from exc
            except ccxt.InvalidOrder as exc:
                raise ExchangeError(
                    exchange_name,
                    f"Invalid order: {exc}",
                    status_code=400,
                ) from exc
            except ccxt.ExchangeError as exc:
                raise ExchangeError(
                    exchange_name,
                    f"Exchange error: {exc}",
                ) from exc

        raise ExchangeError(
            exchange_name,
            f"Failed after {_MAX_RETRIES} retries for {operation}: {last_error}",
        )

    # ------------------------------------------------------------------
    # Public API: Market Data
    # ------------------------------------------------------------------

    def get_ticker(self, exchange_name: str, symbol: str) -> Dict[str, Any]:
        """Fetch current ticker for a symbol."""
        cache_key = f"ticker:{exchange_name}:{symbol}"
        cached = self._cache.get(cache_key)
        if cached is not None:
            return cached

        exchange = self._get_exchange(exchange_name)
        ticker = self._execute_with_retry(
            exchange_name, f"fetch_ticker({symbol})",
            exchange.fetch_ticker, symbol,
        )
        result = {
            "symbol": ticker.get("symbol", symbol),
            "bid": ticker.get("bid"),
            "ask": ticker.get("ask"),
            "last": ticker.get("last"),
            "high": ticker.get("high"),
            "low": ticker.get("low"),
            "volume": ticker.get("baseVolume"),
            "quote_volume": ticker.get("quoteVolume"),
            "timestamp": ticker.get("timestamp"),
            "change_pct": ticker.get("percentage"),
        }
        self._cache.set(cache_key, result, ttl=10.0)
        return result

    def get_orderbook(
        self, exchange_name: str, symbol: str, limit: int = 10
    ) -> Dict[str, Any]:
        """Fetch order book for a symbol."""
        cache_key = f"orderbook:{exchange_name}:{symbol}:{limit}"
        cached = self._cache.get(cache_key)
        if cached is not None:
            return cached

        exchange = self._get_exchange(exchange_name)
        book = self._execute_with_retry(
            exchange_name, f"fetch_order_book({symbol})",
            exchange.fetch_order_book, symbol, limit,
        )
        result = {
            "symbol": symbol,
            "bids": book.get("bids", [])[:limit],
            "asks": book.get("asks", [])[:limit],
            "timestamp": book.get("timestamp"),
            "spread": None,
        }
        if result["bids"] and result["asks"]:
            best_bid = result["bids"][0][0]
            best_ask = result["asks"][0][0]
            result["spread"] = round(best_ask - best_bid, 8)
            result["spread_pct"] = round((result["spread"] / best_ask) * 100, 4) if best_ask > 0 else 0
        self._cache.set(cache_key, result, ttl=5.0)
        return result

    def get_ohlcv(
        self,
        exchange_name: str,
        symbol: str,
        timeframe: str = "1h",
        limit: int = 100,
        since: Optional[int] = None,
    ) -> List[List[Any]]:
        """Fetch OHLCV candlestick data.

        Returns list of [timestamp, open, high, low, close, volume].
        """
        cache_key = f"ohlcv:{exchange_name}:{symbol}:{timeframe}:{limit}:{since}"
        cached = self._cache.get(cache_key)
        if cached is not None:
            return cached

        exchange = self._get_exchange(exchange_name)
        ohlcv = self._execute_with_retry(
            exchange_name, f"fetch_ohlcv({symbol}, {timeframe})",
            exchange.fetch_ohlcv, symbol, timeframe, since, limit,
        )
        self._cache.set(cache_key, ohlcv, ttl=30.0)
        return ohlcv

    def get_markets(self, exchange_name: str) -> Dict[str, Any]:
        """Fetch available markets / trading pairs."""
        cache_key = f"markets:{exchange_name}"
        cached = self._cache.get(cache_key)
        if cached is not None:
            return cached

        exchange = self._get_exchange(exchange_name)
        markets = self._execute_with_retry(
            exchange_name, "load_markets",
            exchange.load_markets,
        )
        self._cache.set(cache_key, markets, ttl=3600.0)
        return markets

    # ------------------------------------------------------------------
    # Public API: Account
    # ------------------------------------------------------------------

    def get_balance(self, exchange_name: str, asset: Optional[str] = None) -> Dict[str, Any]:
        """Fetch account balances. If asset is given, return only that asset."""
        cache_key = f"balance:{exchange_name}"
        cached = self._cache.get(cache_key)
        if cached is None:
            exchange = self._get_exchange(exchange_name)
            raw_balance = self._execute_with_retry(
                exchange_name, "fetch_balance",
                exchange.fetch_balance,
            )
            balances: Dict[str, Any] = {}
            total = raw_balance.get("total", {})
            free = raw_balance.get("free", {})
            used = raw_balance.get("used", {})

            for currency in total:
                t = total.get(currency, 0) or 0
                if t > 0:
                    balances[currency] = {
                        "total": t,
                        "free": free.get(currency, 0) or 0,
                        "used": used.get(currency, 0) or 0,
                    }
            cached = balances
            self._cache.set(cache_key, cached, ttl=15.0)

        if asset:
            entry = cached.get(asset.upper())
            if entry is None:
                return {"asset": asset.upper(), "total": 0, "free": 0, "used": 0}
            return {"asset": asset.upper(), **entry}
        return cached

    # ------------------------------------------------------------------
    # Public API: Orders
    # ------------------------------------------------------------------

    def place_order(
        self,
        exchange_name: str,
        symbol: str,
        side: str,
        amount: float,
        price: Optional[float] = None,
        order_type: str = "market",
    ) -> Dict[str, Any]:
        """Place a new order. Returns order info dict."""
        exchange = self._get_exchange(exchange_name)

        if order_type == "limit" and price is None:
            raise ExchangeError(exchange_name, "Limit orders require a price parameter.")

        logger.info(
            "Placing %s %s order: %s %s @ %s on %s",
            order_type, side, amount, symbol,
            price if price else "market", exchange_name,
        )

        if order_type == "market":
            order = self._execute_with_retry(
                exchange_name, f"create_{side}_order({symbol})",
                exchange.create_order, symbol, "market", side, amount,
            )
        else:
            order = self._execute_with_retry(
                exchange_name, f"create_{side}_order({symbol})",
                exchange.create_order, symbol, "limit", side, amount, price,
            )

        self._cache.invalidate(f"balance:{exchange_name}")
        self._cache.invalidate(f"open_orders:{exchange_name}:{symbol}")

        return {
            "id": order.get("id"),
            "symbol": order.get("symbol", symbol),
            "side": order.get("side", side),
            "type": order.get("type", order_type),
            "amount": order.get("amount", amount),
            "price": order.get("price", price),
            "cost": order.get("cost"),
            "filled": order.get("filled"),
            "remaining": order.get("remaining"),
            "status": order.get("status"),
            "timestamp": order.get("timestamp"),
            "exchange": exchange_name,
        }

    def cancel_order(
        self, exchange_name: str, order_id: str, symbol: Optional[str] = None
    ) -> Dict[str, Any]:
        """Cancel an open order."""
        exchange = self._get_exchange(exchange_name)
        result = self._execute_with_retry(
            exchange_name, f"cancel_order({order_id})",
            exchange.cancel_order, order_id, symbol,
        )
        self._cache.invalidate(f"open_orders:{exchange_name}:{symbol}")
        return {
            "id": result.get("id", order_id),
            "status": result.get("status", "canceled"),
            "exchange": exchange_name,
        }

    def cancel_all_orders(
        self, exchange_name: str, symbol: Optional[str] = None
    ) -> List[Dict[str, Any]]:
        """Cancel all open orders for a symbol (or all symbols)."""
        open_orders = self.get_open_orders(exchange_name, symbol)
        results = []
        for order in open_orders:
            try:
                result = self.cancel_order(
                    exchange_name, order["id"], order.get("symbol")
                )
                results.append(result)
            except ExchangeError as exc:
                logger.error("Failed to cancel order %s: %s", order["id"], exc)
                results.append({"id": order["id"], "status": "cancel_failed", "error": str(exc)})
        return results

    def get_open_orders(
        self, exchange_name: str, symbol: Optional[str] = None
    ) -> List[Dict[str, Any]]:
        """Fetch all open orders."""
        cache_key = f"open_orders:{exchange_name}:{symbol}"
        cached = self._cache.get(cache_key)
        if cached is not None:
            return cached

        exchange = self._get_exchange(exchange_name)
        raw_orders = self._execute_with_retry(
            exchange_name, "fetch_open_orders",
            exchange.fetch_open_orders, symbol,
        )
        orders = [
            {
                "id": o.get("id"),
                "symbol": o.get("symbol"),
                "side": o.get("side"),
                "type": o.get("type"),
                "amount": o.get("amount"),
                "price": o.get("price"),
                "filled": o.get("filled"),
                "remaining": o.get("remaining"),
                "status": o.get("status"),
                "timestamp": o.get("timestamp"),
            }
            for o in raw_orders
        ]
        self._cache.set(cache_key, orders, ttl=10.0)
        return orders

    def get_order_history(
        self,
        exchange_name: str,
        symbol: Optional[str] = None,
        since: Optional[int] = None,
        limit: int = 50,
    ) -> List[Dict[str, Any]]:
        """Fetch closed/completed order history."""
        exchange = self._get_exchange(exchange_name)

        try:
            raw_orders = self._execute_with_retry(
                exchange_name, "fetch_closed_orders",
                exchange.fetch_closed_orders, symbol, since, limit,
            )
        except (ExchangeError, ccxt.NotSupported):
            try:
                raw_orders = self._execute_with_retry(
                    exchange_name, "fetch_orders",
                    exchange.fetch_orders, symbol, since, limit,
                )
                raw_orders = [o for o in raw_orders if o.get("status") in ("closed", "canceled")]
            except (ExchangeError, ccxt.NotSupported):
                return []

        return [
            {
                "id": o.get("id"),
                "symbol": o.get("symbol"),
                "side": o.get("side"),
                "type": o.get("type"),
                "amount": o.get("amount"),
                "price": o.get("price"),
                "cost": o.get("cost"),
                "filled": o.get("filled"),
                "status": o.get("status"),
                "timestamp": o.get("timestamp"),
                "fee": o.get("fee"),
            }
            for o in raw_orders
        ]

    def get_order(self, exchange_name: str, order_id: str, symbol: Optional[str] = None) -> Dict[str, Any]:
        """Fetch a single order by ID."""
        exchange = self._get_exchange(exchange_name)
        order = self._execute_with_retry(
            exchange_name, f"fetch_order({order_id})",
            exchange.fetch_order, order_id, symbol,
        )
        return {
            "id": order.get("id"),
            "symbol": order.get("symbol"),
            "side": order.get("side"),
            "type": order.get("type"),
            "amount": order.get("amount"),
            "price": order.get("price"),
            "cost": order.get("cost"),
            "filled": order.get("filled"),
            "remaining": order.get("remaining"),
            "status": order.get("status"),
            "timestamp": order.get("timestamp"),
            "fee": order.get("fee"),
        }

    # ------------------------------------------------------------------
    # Utility
    # ------------------------------------------------------------------

    def get_min_order_amount(self, exchange_name: str, symbol: str) -> Optional[float]:
        """Return the minimum order amount for a symbol, or None if unknown."""
        markets = self.get_markets(exchange_name)
        market = markets.get(symbol)
        if market is None:
            return None
        limits = market.get("limits", {}).get("amount", {})
        return limits.get("min")

    def get_price_precision(self, exchange_name: str, symbol: str) -> Optional[int]:
        """Return the price precision (decimal places) for a symbol."""
        markets = self.get_markets(exchange_name)
        market = markets.get(symbol)
        if market is None:
            return None
        return market.get("precision", {}).get("price")

    def get_amount_precision(self, exchange_name: str, symbol: str) -> Optional[int]:
        """Return the amount precision (decimal places) for a symbol."""
        markets = self.get_markets(exchange_name)
        market = markets.get(symbol)
        if market is None:
            return None
        return market.get("precision", {}).get("amount")
```

### scripts/main.py

```python
#!/usr/bin/env python3
"""
Crypto Trader OpenClaw Skill -- main entrypoint.

Usage
-----
  python main.py --mode status
  python main.py --mode balance --exchange binance
  python main.py --mode start_strategy --strategy grid --params '{...}'
  python main.py --mode stop_strategy --strategy-id <id>
  python main.py --mode list_strategies
  python main.py --mode backtest --strategy grid --params '{...}' --start 2025-01-01 --end 2025-12-31
  python main.py --mode history --days 7
  python main.py --mode sentiment --symbol BTC
  python main.py --mode monitor --action start|status|stop
  python main.py --mode emergency_stop

All output is structured JSON written to stdout.
"""
from __future__ import annotations

import argparse
import json
import logging
import os
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Dict, Optional

_SCRIPTS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(_SCRIPTS_DIR))

_env_path = _SCRIPTS_DIR.parent.parent.parent / ".env"
if _env_path.exists():
    try:
        from dotenv import load_dotenv
        load_dotenv(_env_path)
    except ImportError:
        pass

from exchange_manager import ExchangeManager, ExchangeError
from risk_manager import RiskManager, RiskLimitExceeded
from strategy_engine import StrategyEngine

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    handlers=[
        logging.StreamHandler(sys.stderr),
    ],
)
logger = logging.getLogger("crypto-trader.main")


def _output(data: Dict[str, Any]) -> None:
    """Print structured JSON to stdout."""
    print(json.dumps(data, indent=2, ensure_ascii=False, default=str))


def _error(message: str, code: str = "error") -> None:
    """Print a structured error and exit with code 1."""
    _output({"status": "error", "code": code, "message": message})
    sys.exit(1)


def _init_components() -> tuple:
    """Initialize exchange manager, risk manager, and strategy engine."""
    try:
        exchange_mgr = ExchangeManager()
    except Exception as exc:
        _error(f"Failed to initialize exchange manager: {exc}")

    risk_mgr = RiskManager()
    engine = StrategyEngine(exchange_mgr, risk_mgr)

    _register_strategies(engine)

    return exchange_mgr, risk_mgr, engine


def _register_strategies(engine: StrategyEngine) -> None:
    """Register all available strategy classes."""
    try:
        from strategies.grid_trading import GridTradingStrategy
        engine.register_strategy(GridTradingStrategy)
    except ImportError:
        logger.debug("Grid trading strategy not available.")

    try:
        from strategies.dca import DCAStrategy
        engine.register_strategy(DCAStrategy)
    except ImportError:
        logger.debug("DCA strategy not available.")

    try:
        from strategies.trend_following import TrendFollowingStrategy
        engine.register_strategy(TrendFollowingStrategy)
    except ImportError:
        logger.debug("Trend following strategy not available.")

    try:
        from strategies.scalping import ScalpingStrategy
        engine.register_strategy(ScalpingStrategy)
    except ImportError:
        logger.debug("Scalping strategy not available.")

    try:
        from strategies.arbitrage import ArbitrageStrategy
        engine.register_strategy(ArbitrageStrategy)
    except ImportError:
        logger.debug("Arbitrage strategy not available.")

    try:
        from strategies.swing_trading import SwingTradingStrategy
        engine.register_strategy(SwingTradingStrategy)
    except ImportError:
        logger.debug("Swing trading strategy not available.")

    try:
        from strategies.copy_trading import CopyTradingStrategy
        engine.register_strategy(CopyTradingStrategy)
    except ImportError:
        logger.debug("Copy trading strategy not available.")

    try:
        from strategies.rebalancing import RebalancingStrategy
        engine.register_strategy(RebalancingStrategy)
    except ImportError:
        logger.debug("Rebalancing strategy not available.")


# ------------------------------------------------------------------
# Mode: status
# ------------------------------------------------------------------

def _run_status(exchange_mgr: ExchangeManager, risk_mgr: RiskManager, engine: StrategyEngine) -> None:
    """Show portfolio status, active strategies, and risk status."""
    result: Dict[str, Any] = {
        "status": "ok",
        "environment": "paper" if exchange_mgr.demo else "LIVE",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "exchanges": {},
        "strategies": engine.list_strategies(),
        "risk": risk_mgr.get_status(),
    }

    for ex_name in exchange_mgr.available_exchanges:
        try:
            balances = exchange_mgr.get_balance(ex_name)
            result["exchanges"][ex_name] = {
                "connected": True,
                "balances": balances,
            }
        except ExchangeError as exc:
            result["exchanges"][ex_name] = {
                "connected": False,
                "error": str(exc),
            }

    _output(result)


# ------------------------------------------------------------------
# Mode: balance
# ------------------------------------------------------------------

def _run_balance(exchange_mgr: ExchangeManager, exchange: Optional[str] = None) -> None:
    """Show balances for one or all exchanges."""
    exchanges = [exchange] if exchange else exchange_mgr.available_exchanges
    result: Dict[str, Any] = {
        "status": "ok",
        "environment": "paper" if exchange_mgr.demo else "LIVE",
        "balances": {},
    }

    for ex_name in exchanges:
        try:
            balances = exchange_mgr.get_balance(ex_name)
            result["balances"][ex_name] = balances
        except ExchangeError as exc:
            result["balances"][ex_name] = {"error": str(exc)}

    _output(result)


# ------------------------------------------------------------------
# Mode: start_strategy
# ------------------------------------------------------------------

def _run_start_strategy(engine: StrategyEngine, strategy: str, params_json: Optional[str] = None) -> None:
    """Start a trading strategy."""
    params = {}
    if params_json:
        try:
            params = json.loads(params_json)
        except json.JSONDecodeError as exc:
            _error(f"Invalid JSON params: {exc}")

    result = engine.start_strategy(strategy, params)
    _output(result)


# ------------------------------------------------------------------
# Mode: stop_strategy
# ------------------------------------------------------------------

def _run_stop_strategy(engine: StrategyEngine, strategy_id: str) -> None:
    """Stop a running strategy."""
    result = engine.stop_strategy(strategy_id)
    _output(result)


# ------------------------------------------------------------------
# Mode: list_strategies
# ------------------------------------------------------------------

def _run_list_strategies(engine: StrategyEngine) -> None:
    """List all strategies and their status."""
    strategies = engine.list_strategies()
    available = engine.get_available_strategies()
    _output({
        "status": "ok",
        "available_strategies": available,
        "running_strategies": strategies,
        "running_count": len(strategies),
    })


# ------------------------------------------------------------------
# Mode: history
# ------------------------------------------------------------------

def _run_history(exchange_mgr: ExchangeManager, days: int = 7) -> None:
    """Show trade history."""
    since_ms = int((datetime.now(timezone.utc) - timedelta(days=days)).timestamp() * 1000)
    result: Dict[str, Any] = {
        "status": "ok",
        "period_days": days,
        "orders": {},
    }

    for ex_name in exchange_mgr.available_exchanges:
        try:
            orders = exchange_mgr.get_order_history(ex_name, since=since_ms)
            result["orders"][ex_name] = orders
        except ExchangeError as exc:
            result["orders"][ex_name] = {"error": str(exc)}

    _output(result)


# ------------------------------------------------------------------
# Mode: backtest
# ------------------------------------------------------------------

def _run_backtest(
    engine: StrategyEngine,
    strategy: str,
    params_json: Optional[str],
    start_date: str,
    end_date: str,
) -> None:
    """Run a backtest for a strategy."""
    try:
        from backtester import Backtester
    except ImportError:
        _error("Backtester module not available. Install dependencies first.")

    params = {}
    if params_json:
        try:
            params = json.loads(params_json)
        except json.JSONDecodeError as exc:
            _error(f"Invalid JSON params: {exc}")

    backtester = Backtester(engine.exchange_manager)
    result = backtester.run(strategy, params, start_date, end_date)
    _output(result)


# ------------------------------------------------------------------
# Mode: sentiment
# ------------------------------------------------------------------

def _run_sentiment(symbol: str) -> None:
    """Run sentiment analysis for a symbol."""
    try:
        from sentiment_analyzer import SentimentAnalyzer
    except ImportError:
        _error("Sentiment analyzer module not available. Install dependencies first.")

    analyzer = SentimentAnalyzer()
    result = analyzer.analyze(symbol)
    _output(result)


# ------------------------------------------------------------------
# Mode: monitor
# ------------------------------------------------------------------

def _run_monitor(action: str) -> None:
    """Control the monitoring daemon."""
    try:
        from monitor_daemon import MonitorDaemon
    except ImportError:
        _error("Monitor daemon module not available.")

    daemon = MonitorDaemon()
    if action == "start":
        result = daemon.start()
    elif action == "stop":
        result = daemon.stop()
    elif action == "status":
        result = daemon.get_status()
    else:
        _error(f"Unknown monitor action: {action}. Use start, stop, or status.")
        return
    _output(result)


# ------------------------------------------------------------------
# Mode: emergency_stop
# ------------------------------------------------------------------

def _run_emergency_stop(
    exchange_mgr: ExchangeManager,
    risk_mgr: RiskManager,
    engine: StrategyEngine,
) -> None:
    """Emergency stop: cancel all orders and stop all strategies."""
    results: Dict[str, Any] = {
        "status": "ok",
        "action": "emergency_stop",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "strategies_stopped": [],
        "orders_cancelled": {},
    }

    stopped = engine.stop_all()
    results["strategies_stopped"] = stopped

    for ex_name in exchange_mgr.available_exchanges:
        try:
            cancelled = exchange_mgr.cancel_all_orders(ex_name)
            results["orders_cancelled"][ex_name] = cancelled
        except ExchangeError as exc:
            results["orders_cancelled"][ex_name] = {"error": str(exc)}

    risk_mgr.activate_kill_switch(reason="emergency_stop")
    results["kill_switch"] = "activated"

    _output(results)


# ------------------------------------------------------------------
# Argument parsing
# ------------------------------------------------------------------

def main() -> None:
    parser = argparse.ArgumentParser(
        description="Crypto Trader Skill for OpenClaw"
    )
    parser.add_argument(
        "--mode",
        required=True,
        choices=[
            "status", "balance", "start_strategy", "stop_strategy",
            "list_strategies", "history", "backtest", "sentiment",
            "monitor", "emergency_stop",
        ],
        help="Operation mode",
    )
    parser.add_argument("--exchange", type=str, help="Exchange name (for balance mode)")
    parser.add_argument("--strategy", type=str, help="Strategy name")
    parser.add_argument("--strategy-id", type=str, help="Strategy instance ID")
    parser.add_argument("--params", type=str, help="Strategy parameters as JSON")
    parser.add_argument("--days", type=int, default=7, help="Number of days for history")
    parser.add_argument("--start", type=str, help="Backtest start date (YYYY-MM-DD)")
    parser.add_argument("--end", type=str, help="Backtest end date (YYYY-MM-DD)")
    parser.add_argument("--symbol", type=str, help="Symbol for sentiment analysis")
    parser.add_argument("--action", type=str, help="Monitor action (start/stop/status)")

    args = parser.parse_args()

    exchange_mgr, risk_mgr, engine = _init_components()

    mode = args.mode

    if mode == "status":
        _run_status(exchange_mgr, risk_mgr, engine)

    elif mode == "balance":
        _run_balance(exchange_mgr, args.exchange)

    elif mode == "start_strategy":
        if not args.strategy:
            _error("--strategy is required for start_strategy mode.")
        _run_start_strategy(engine, args.strategy, args.params)

    elif mode == "stop_strategy":
        if not args.strategy_id:
            _error("--strategy-id is required for stop_strategy mode.")
        _run_stop_strategy(engine, args.strategy_id)

    elif mode == "list_strategies":
        _run_list_strategies(engine)

    elif mode == "history":
        _run_history(exchange_mgr, args.days)

    elif mode == "backtest":
        if not args.strategy:
            _error("--strategy is required for backtest mode.")
        if not args.start or not args.end:
            _error("--start and --end dates are required for backtest mode.")
        _run_backtest(engine, args.strategy, args.params, args.start, args.end)

    elif mode == "sentiment":
        if not args.symbol:
            _error("--symbol is required for sentiment mode.")
        _run_sentiment(args.symbol)

    elif mode == "monitor":
        if not args.action:
            _error("--action is required for monitor mode (start/stop/status).")
        _run_monitor(args.action)

    elif mode == "emergency_stop":
        _run_emergency_stop(exchange_mgr, risk_mgr, engine)


if __name__ == "__main__":
    main()
```

### scripts/monitor_daemon.py

```python
"""
Monitor Daemon -- real-time portfolio monitoring and strategy execution.

Runs as a background process that periodically checks portfolio status,
evaluates strategy signals, monitors risk limits, and triggers
notifications. Persists state to disk for recovery after restarts.
"""
from __future__ import annotations

import json
import logging
import os
import signal
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional

logger = logging.getLogger("crypto-trader.monitor")

_PROJECT_ROOT = Path(__file__).resolve().parent.parent
_STATE_PATH = Path(os.environ.get(
    "CRYPTO_MONITOR_STATE_PATH",
    str(Path.home() / ".openclaw" / ".crypto-trader-monitor.json"),
))
_PID_PATH = Path(os.environ.get(
    "CRYPTO_MONITOR_PID_PATH",
    str(Path.home() / ".openclaw" / ".crypto-trader-monitor.pid"),
))

CHECK_ORDERS_INTERVAL = 10
CHECK_RISK_INTERVAL = 60
EVALUATE_STRATEGIES_INTERVAL = 300
SENTIMENT_INTERVAL = 1800
SNAPSHOT_INTERVAL = 60


class MonitorDaemon:
    """Background monitoring daemon for portfolio and strategy management."""

    def __init__(self) -> None:
        self._running = False
        self._state = self._load_state()

    # ------------------------------------------------------------------
    # State management
    # ------------------------------------------------------------------

    @staticmethod
    def _load_state() -> Dict[str, Any]:
        if _STATE_PATH.exists():
            try:
                with open(_STATE_PATH, "r", encoding="utf-8") as fh:
                    return json.load(fh)
            except (json.JSONDecodeError, OSError):
                pass
        return {
            "running": False,
            "started_at": None,
            "last_check": None,
            "checks_performed": 0,
            "errors": [],
        }

    def _save_state(self) -> None:
        _STATE_PATH.parent.mkdir(parents=True, exist_ok=True)
        with open(_STATE_PATH, "w", encoding="utf-8") as fh:
            json.dump(self._state, fh, indent=2, default=str)

    # ------------------------------------------------------------------
    # PID management
    # ------------------------------------------------------------------

    @staticmethod
    def _write_pid() -> None:
        _PID_PATH.parent.mkdir(parents=True, exist_ok=True)
        with open(_PID_PATH, "w") as fh:
            fh.write(str(os.getpid()))

    @staticmethod
    def _read_pid() -> Optional[int]:
        if _PID_PATH.exists():
            try:
                return int(_PID_PATH.read_text().strip())
            except (ValueError, OSError):
                pass
        return None

    @staticmethod
    def _remove_pid() -> None:
        try:
            _PID_PATH.unlink(missing_ok=True)
        except OSError:
            pass

    @staticmethod
    def _is_process_running(pid: int) -> bool:
        try:
            os.kill(pid, 0)
            return True
        except (OSError, ProcessLookupError):
            return False

    # ------------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------------

    def start(self) -> Dict[str, Any]:
        """Start the monitoring daemon."""
        existing_pid = self._read_pid()
        if existing_pid and self._is_process_running(existing_pid):
            return {
                "status": "already_running",
                "pid": existing_pid,
                "message": "Monitor daemon is already running.",
            }

        self._running = True
        self._state["running"] = True
        self._state["started_at"] = datetime.now(timezone.utc).isoformat()
        self._write_pid()
        self._save_state()

        return {
            "status": "started",
            "pid": os.getpid(),
            "message": "Monitor daemon started.",
        }

    def stop(self) -> Dict[str, Any]:
        """Stop the monitoring daemon."""
        pid = self._read_pid()
        if pid and self._is_process_running(pid):
            try:
                os.kill(pid, signal.SIGTERM)
                self._remove_pid()
                self._state["running"] = False
                self._save_state()
                return {
                    "status": "stopped",
                    "pid": pid,
                    "message": "Monitor daemon stopped.",
                }
            except OSError as exc:
                return {
                    "status": "error",
                    "message": f"Failed to stop daemon (PID {pid}): {exc}",
                }

        self._remove_pid()
        self._state["running"] = False
        self._save_state()
        return {
            "status": "not_running",
            "message": "Monitor daemon was not running.",
        }

    def get_status(self) -> Dict[str, Any]:
        """Get the current daemon status."""
        pid = self._read_pid()
        running = pid is not None and self._is_process_running(pid)

        return {
            "status": "ok",
            "running": running,
            "pid": pid,
            "started_at": self._state.get("started_at"),
            "last_check": self._state.get("last_check"),
            "checks_performed": self._state.get("checks_performed", 0),
            "recent_errors": self._state.get("errors", [])[-5:],
        }

    # ------------------------------------------------------------------
    # Main loop
    # ------------------------------------------------------------------

    def run_loop(
        self,
        exchange_manager: Any,
        risk_manager: Any,
        strategy_engine: Any,
        notifier: Any = None,
    ) -> None:
        """Run the main monitoring loop. Blocking call."""
        def _signal_handler(signum: int, frame: Any) -> None:
            logger.info("Received signal %d, shutting down...", signum)
            self._running = False

        signal.signal(signal.SIGTERM, _signal_handler)
        signal.signal(signal.SIGINT, _signal_handler)

        self._write_pid()
        logger.info("Monitor daemon started (PID %d).", os.getpid())

        last_orders_check = 0.0
        last_risk_check = 0.0
        last_evaluate = 0.0
        last_sentiment = 0.0
        last_snapshot = 0.0

        while self._running:
            now = time.time()

            try:
                if now - last_orders_check >= CHECK_ORDERS_INTERVAL:
                    self._check_open_orders(exchange_manager, strategy_engine)
                    last_orders_check = now

                if now - last_snapshot >= SNAPSHOT_INTERVAL:
                    self._update_portfolio_snapshot(exchange_manager, risk_manager)
                    last_snapshot = now

                if now - last_risk_check >= CHECK_RISK_INTERVAL:
                    self._check_risk_limits(risk_manager, exchange_manager, strategy_engine, notifier)
                    last_risk_check = now

                if now - last_evaluate >= EVALUATE_STRATEGIES_INTERVAL:
                    self._evaluate_strategies(strategy_engine, exchange_manager, risk_manager, notifier)
                    last_evaluate = now

                if now - last_sentiment >= SENTIMENT_INTERVAL:
                    self._check_sentiment(notifier)
                    last_sentiment = now

                self._state["last_check"] = datetime.now(timezone.utc).isoformat()
                self._state["checks_performed"] = self._state.get("checks_performed", 0) + 1

                if self._state["checks_performed"] % 10 == 0:
                    self._save_state()

            except Exception as exc:
                error_msg = f"{datetime.now(timezone.utc).isoformat()}: {exc}"
                logger.error("Monitor loop error: %s", exc)
                self._state.setdefault("errors", []).append(error_msg)
                if len(self._state["errors"]) > 50:
                    self._state["errors"] = self._state["errors"][-50:]

            time.sleep(1)

        self._state["running"] = False
        self._save_state()
        self._remove_pid()
        logger.info("Monitor daemon stopped.")

    # ------------------------------------------------------------------
    # Monitoring tasks
    # ------------------------------------------------------------------

    def _check_open_orders(self, exchange_manager: Any, strategy_engine: Any) -> None:
        """Check status of all open orders across exchanges."""
        for ex_name in exchange_manager.available_exchanges:
            try:
                open_orders = exchange_manager.get_open_orders(ex_name)
                logger.debug("Exchange %s: %d open orders.", ex_name, len(open_orders))
            except Exception as exc:
                logger.warning("Failed to check orders on %s: %s", ex_name, exc)

    def _update_portfolio_snapshot(self, exchange_manager: Any, risk_manager: Any) -> None:
        """Update portfolio value for risk tracking."""
        total_value = 0.0
        for ex_name in exchange_manager.available_exchanges:
            try:
                balances = exchange_manager.get_balance(ex_name)
                for asset, data in balances.items():
                    if isinstance(data, dict):
                        if asset == "USDT":
                            total_value += data.get("total", 0)
                        else:
                            try:
                                ticker = exchange_manager.get_ticker(ex_name, f"{asset}/USDT")
                                price = ticker.get("last", 0) or 0
                                total_value += data.get("total", 0) * price
                            except Exception:
                                pass
            except Exception as exc:
                logger.warning("Failed to get balance from %s: %s", ex_name, exc)

        if total_value > 0:
            risk_manager.update_portfolio_value(total_value)

    def _check_risk_limits(
        self,
        risk_manager: Any,
        exchange_manager: Any,
        strategy_engine: Any,
        notifier: Any,
    ) -> None:
        """Check if any risk limits are breached."""
        status = risk_manager.get_status()
        daily_pnl = status.get("daily_pnl_eur", 0)
        drawdown = status.get("drawdown_pct", 0)
        max_daily_loss = status.get("limits", {}).get("max_daily_loss_eur", 0)
        max_drawdown = status.get("limits", {}).get("max_drawdown_pct", 0)

        if max_daily_loss and daily_pnl < 0 and abs(daily_pnl) >= max_daily_loss * 0.8:
            logger.warning("Approaching daily loss limit: %.2f / %.2f EUR", abs(daily_pnl), max_daily_loss)
            if notifier:
                notifier.send_alert("risk_limit_hit", {
                    "type": "daily_loss_warning",
                    "current_loss": abs(daily_pnl),
                    "limit": max_daily_loss,
                })

        if max_drawdown and drawdown >= max_drawdown * 0.8:
            logger.warning("Approaching drawdown limit: %.1f%% / %.1f%%", drawdown, max_drawdown)

    def _evaluate_strategies(
        self,
        strategy_engine: Any,
        exchange_manager: Any,
        risk_manager: Any,
        notifier: Any,
    ) -> None:
        """Run strategy evaluations and execute signals."""
        signals = strategy_engine.evaluate_all()

        for signal_data in signals:
            strategy_name = signal_data.get("strategy_name", "unknown")
            exchange = signal_data.get("exchange", "")
            symbol = signal_data.get("symbol", "")
            side = signal_data.get("side", "")
            amount = signal_data.get("amount", 0)
            price = signal_data.get("price")

            try:
                open_orders = exchange_manager.get_open_orders(exchange, symbol)
                balances = exchange_manager.get_balance(exchange)
                total_value = sum(
                    v.get("total", 0) if isinstance(v, dict) else 0
                    for v in balances.values()
                )

                risk_manager.validate_order(
                    strategy=strategy_name,
                    exchange=exchange,
                    symbol=symbol,
                    side=side,
                    amount=amount,
                    price=price,
                    portfolio_value_eur=total_value,
                    open_order_count=len(open_orders),
                )

                order_type = signal_data.get("order_type", "market")
                order = exchange_manager.place_order(
                    exchange, symbol, side, amount, price, order_type,
                )

                logger.info(
                    "Signal executed: %s %s %s %.8f on %s (strategy: %s)",
                    order_type, side, symbol, amount, exchange, strategy_name,
                )

                if notifier:
                    notifier.send_alert("trade_executed", {
                        "strategy": strategy_name,
                        "symbol": symbol,
                        "side": side,
                        "amount": amount,
                        "price": price or order.get("price"),
                        "exchange": exchange,
                        "reason": signal_data.get("reason", ""),
                    })

            except Exception as exc:
                logger.error(
                    "Failed to execute signal for %s: %s", strategy_name, exc,
                )
                if notifier:
                    notifier.send_alert("strategy_error", {
                        "strategy": strategy_name,
                        "error": str(exc),
                    })

    def _check_sentiment(self, notifier: Any) -> None:
        """Run periodic sentiment checks."""
        try:
            from sentiment_analyzer import SentimentAnalyzer
            analyzer = SentimentAnalyzer()
            result = analyzer.get_quick_sentiment("BTC")

            score = result.get("score", 0)
            if abs(score) >= 0.5:
                label = result.get("label", "neutral")
                logger.info("Significant sentiment detected for BTC: %s (%.2f)", label, score)
                if notifier:
                    notifier.send_alert("sentiment_alert", {
                        "symbol": "BTC",
                        "score": score,
                        "label": label,
                    })
        except Exception as exc:
            logger.debug("Sentiment check failed: %s", exc)
```

### scripts/notifier.py

```python
"""
Notifier -- multi-channel alert system for Telegram, Discord, and Email.

Sends structured alerts based on configurable rules with rate limiting,
retry logic, and priority-based routing. Each alert type maps to specific
channels as defined in config/notifications.yaml.
"""
from __future__ import annotations

import json
import logging
import os
import smtplib
import time
from datetime import datetime, timezone
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from pathlib import Path
from typing import Any, Dict, List, Optional

import yaml

logger = logging.getLogger("crypto-trader.notifier")

_CONFIG_DIR = Path(__file__).resolve().parent.parent / "config"

PRIORITY_ICONS = {
    "critical": "[!!!]",
    "high": "[!!]",
    "normal": "[i]",
    "low": "[.]",
}


class Notifier:
    """Multi-channel notification system."""

    def __init__(self, config_path: Optional[str] = None) -> None:
        self._config = self._load_config(config_path)
        self._channels = self._config.get("notifications", {})
        self._alert_rules = self._config.get("alerts", [])
        self._rate_limit = self._config.get("rate_limit", {})

        self._sent_timestamps: List[float] = []
        self._max_per_minute = self._rate_limit.get("max_alerts_per_minute", 10)
        self._cooldown = self._rate_limit.get("cooldown_seconds", 60)

    @staticmethod
    def _load_config(config_path: Optional[str] = None) -> Dict[str, Any]:
        path = Path(config_path) if config_path else _CONFIG_DIR / "notifications.yaml"
        if not path.exists():
            return {}
        with open(path, "r", encoding="utf-8") as fh:
            return yaml.safe_load(fh) or {}

    # ------------------------------------------------------------------
    # Rate Limiting
    # ------------------------------------------------------------------

    def _check_rate_limit(self) -> bool:
        """Return True if sending is allowed, False if rate-limited."""
        now = time.time()
        self._sent_timestamps = [
            ts for ts in self._sent_timestamps
            if now - ts < self._cooldown
        ]
        return len(self._sent_timestamps) < self._max_per_minute

    def _record_send(self) -> None:
        self._sent_timestamps.append(time.time())

    # ------------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------------

    def send_alert(self, alert_type: str, data: Dict[str, Any]) -> Dict[str, Any]:
        """Send an alert to configured channels based on alert type rules."""
        if not self._check_rate_limit():
            logger.warning("Rate limit reached, skipping alert: %s", alert_type)
            return {"status": "rate_limited", "alert_type": alert_type}

        rule = self._find_rule(alert_type)
        channels = rule.get("channels", ["telegram"]) if rule else ["telegram"]
        priority = rule.get("priority", "normal") if rule else "normal"

        message = self._format_message(alert_type, data, priority)
        results: Dict[str, Any] = {
            "alert_type": alert_type,
            "priority": priority,
            "channels": {},
        }

        for channel in channels:
            try:
                if channel == "telegram" and self._channels.get("telegram", {}).get("enabled"):
                    success = self._send_telegram(message)
                    results["channels"]["telegram"] = "sent" if success else "failed"
                elif channel == "discord" and self._channels.get("discord", {}).get("enabled"):
                    success = self._send_discord(message)
                    results["channels"]["discord"] = "sent" if success else "failed"
                elif channel == "email" and self._channels.get("email", {}).get("enabled"):
                    success = self._send_email(alert_type, message)
                    results["channels"]["email"] = "sent" if success else "failed"
                else:
                    results["channels"][channel] = "disabled"
            except Exception as exc:
                logger.error("Failed to send %s via %s: %s", alert_type, channel, exc)
                results["channels"][channel] = f"error: {exc}"

        self._record_send()
        return results

    def _find_rule(self, alert_type: str) -> Optional[Dict[str, Any]]:
        """Find the alert rule matching the given type."""
        for rule in self._alert_rules:
            if rule.get("type") == alert_type:
                return rule
        return None

    # ------------------------------------------------------------------
    # Message Formatting
    # ------------------------------------------------------------------

    def _format_message(self, alert_type: str, data: Dict[str, Any], priority: str) -> str:
        """Format an alert message for sending."""
        icon = PRIORITY_ICONS.get(priority, "[i]")
        timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
        header = f"{icon} Crypto Trader Alert: {alert_type.upper()}"

        lines = [header, f"Time: {timestamp}", ""]

        if alert_type == "trade_executed":
            lines.extend([
                f"Strategy: {data.get('strategy', 'N/A')}",
                f"Action: {data.get('side', 'N/A').upper()} {data.get('symbol', 'N/A')}",
                f"Amount: {data.get('amount', 0):.8f}",
                f"Price: {data.get('price', 'market')}",
                f"Exchange: {data.get('exchange', 'N/A')}",
                f"Reason: {data.get('reason', 'N/A')}",
            ])
        elif alert_type == "risk_limit_hit":
            lines.extend([
                f"Type: {data.get('type', 'N/A')}",
                f"Current: {data.get('current_loss', 0):.2f} EUR",
                f"Limit: {data.get('limit', 0):.2f} EUR",
            ])
        elif alert_type == "emergency_stop":
            lines.extend([
                "ALL TRADING HALTED",
                f"Reason: {data.get('reason', 'manual')}",
                f"Open orders cancelled: {data.get('orders_cancelled', 0)}",
                f"Strategies stopped: {data.get('strategies_stopped', 0)}",
            ])
        elif alert_type == "daily_summary":
            lines.extend([
                f"Portfolio Value: {data.get('portfolio_value', 0):.2f} EUR",
                f"Daily P&L: {data.get('daily_pnl', 0):+.2f} EUR",
                f"Active Strategies: {data.get('active_strategies', 0)}",
                f"Trades Today: {data.get('trades_today', 0)}",
            ])
        elif alert_type == "sentiment_alert":
            lines.extend([
                f"Symbol: {data.get('symbol', 'N/A')}",
                f"Sentiment: {data.get('label', 'N/A')} ({data.get('score', 0):.2f})",
            ])
        elif alert_type == "strategy_error":
            lines.extend([
                f"Strategy: {data.get('strategy', 'N/A')}",
                f"Error: {data.get('error', 'N/A')}",
            ])
        elif alert_type == "large_loss":
            lines.extend([
                f"Loss: {data.get('loss_pct', 0):.2f}%",
                f"Amount: {data.get('loss_eur', 0):.2f} EUR",
            ])
        else:
            for key, value in data.items():
                lines.append(f"{key}: {value}")

        return "\n".join(lines)

    # ------------------------------------------------------------------
    # Telegram
    # ------------------------------------------------------------------

    def _send_telegram(self, message: str) -> bool:
        """Send a message via Telegram bot."""
        bot_token = os.environ.get("TELEGRAM_BOT_TOKEN", "")
        chat_id = os.environ.get("TELEGRAM_CHAT_ID", "")

        if not bot_token or not chat_id:
            logger.warning("Telegram credentials not configured.")
            return False

        try:
            import requests
            url = f"https://api.telegram.org/bot{bot_token}/sendMessage"
            payload = {
                "chat_id": chat_id,
                "text": message,
                "parse_mode": "HTML",
            }
            resp = requests.post(url, json=payload, timeout=10)
            if resp.status_code == 200:
                return True
            logger.error("Telegram API error: %d %s", resp.status_code, resp.text)
            return False
        except Exception as exc:
            logger.error("Telegram send failed: %s", exc)
            return False

    # ------------------------------------------------------------------
    # Discord
    # ------------------------------------------------------------------

    def _send_discord(self, message: str) -> bool:
        """Send a message via Discord webhook."""
        webhook_url = os.environ.get("DISCORD_WEBHOOK_URL", "")

        if not webhook_url:
            logger.warning("Discord webhook URL not configured.")
            return False

        try:
            import requests
            payload = {"content": message}
            resp = requests.post(webhook_url, json=payload, timeout=10)
            if resp.status_code in (200, 204):
                return True
            logger.error("Discord webhook error: %d %s", resp.status_code, resp.text)
            return False
        except Exception as exc:
            logger.error("Discord send failed: %s", exc)
            return False

    # ------------------------------------------------------------------
    # Email
    # ------------------------------------------------------------------

    def _send_email(self, subject: str, body: str) -> bool:
        """Send an email alert via SMTP."""
        smtp_host = os.environ.get("EMAIL_SMTP_HOST", "smtp.gmail.com")
        smtp_port = int(os.environ.get("EMAIL_SMTP_PORT", "587"))
        email_from = os.environ.get("EMAIL_FROM", "")
        email_password = os.environ.get("EMAIL_PASSWORD", "")
        email_to = os.environ.get("EMAIL_TO", "")

        if not email_from or not email_password or not email_to:
            logger.warning("Email credentials not configured.")
            return False

        try:
            msg = MIMEMultipart()
            msg["From"] = email_from
            msg["To"] = email_to
            msg["Subject"] = f"Crypto Trader Alert: {subject}"
            msg.attach(MIMEText(body, "plain"))

            with smtplib.SMTP(smtp_host, smtp_port) as server:
                server.starttls()
                server.login(email_from, email_password)
                server.send_message(msg)

            return True
        except Exception as exc:
            logger.error("Email send failed: %s", exc)
            return False
```

### scripts/risk_manager.py

```python
"""
Risk Manager -- enforces trading limits, stop-loss, take-profit, and kill-switch.

All pre-trade validations and portfolio-level risk checks run through this
module. The risk manager loads its configuration from config/risk_limits.yaml
and keeps an in-memory ledger of daily P&L and drawdown tracking.
"""
from __future__ import annotations

import json
import logging
import os
import threading
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional

import yaml

logger = logging.getLogger("crypto-trader.risk")

_SCRIPTS_DIR = Path(__file__).resolve().parent
_PROJECT_ROOT = _SCRIPTS_DIR.parent
_CONFIG_DIR = _PROJECT_ROOT / "config"
_DATA_DIR = _PROJECT_ROOT / "data"
_STATE_PATH = Path(os.environ.get(
    "CRYPTO_RISK_STATE_PATH",
    str(Path.home() / ".openclaw" / ".crypto-trader-risk-state.json"),
))


class RiskLimitExceeded(Exception):
    """Raised when a trade would violate risk limits."""

    def __init__(self, rule: str, message: str) -> None:
        self.rule = rule
        self.message = message
        super().__init__(f"[{rule}] {message}")


class RiskManager:
    """Enforces global and per-strategy risk limits."""

    def __init__(self, config_path: Optional[str] = None) -> None:
        self._config = self._load_config(config_path)
        self._global = self._config.get("global_limits", {})
        self._overrides = self._config.get("strategy_overrides", {})
        self._stop_loss_cfg = self._config.get("stop_loss", {})
        self._take_profit_cfg = self._config.get("take_profit", {})

        self._state = self._load_state()
        self._lock = threading.Lock()
        self._killed = False

    # ------------------------------------------------------------------
    # Config & State
    # ------------------------------------------------------------------

    @staticmethod
    def _load_config(config_path: Optional[str] = None) -> Dict[str, Any]:
        path = Path(config_path) if config_path else _CONFIG_DIR / "risk_limits.yaml"
        if not path.exists():
            logger.warning("Risk config not found at %s, using defaults.", path)
            return {}
        with open(path, "r", encoding="utf-8") as fh:
            return yaml.safe_load(fh) or {}

    def _load_state(self) -> Dict[str, Any]:
        if _STATE_PATH.exists():
            try:
                with open(_STATE_PATH, "r", encoding="utf-8") as fh:
                    return json.load(fh)
            except (json.JSONDecodeError, OSError):
                logger.warning("Corrupt risk state file, resetting.")
        return self._default_state()

    @staticmethod
    def _default_state() -> Dict[str, Any]:
        today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
        return {
            "date": today,
            "daily_pnl_eur": 0.0,
            "portfolio_ath_eur": 0.0,
            "current_portfolio_eur": 0.0,
            "open_order_count": 0,
            "trades_today": [],
            "killed": False,
        }

    def _save_state(self) -> None:
        _STATE_PATH.parent.mkdir(parents=True, exist_ok=True)
        with open(_STATE_PATH, "w", encoding="utf-8") as fh:
            json.dump(self._state, fh, indent=2, default=str)

    def _reset_daily_if_needed(self) -> None:
        today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
        if self._state.get("date") != today:
            logger.info("New trading day, resetting daily counters.")
            self._state["date"] = today
            self._state["daily_pnl_eur"] = 0.0
            self._state["trades_today"] = []
            self._killed = self._state.get("killed", False)
            self._save_state()

    # ------------------------------------------------------------------
    # Getters for limits (with per-strategy overrides)
    # ------------------------------------------------------------------

    def _get_limit(self, strategy: Optional[str], key: str) -> Any:
        """Return the limit value, checking strategy overrides first."""
        if strategy:
            override = self._overrides.get(strategy, {})
            if key in override:
                return override[key]
        return self._global.get(key)

    # ------------------------------------------------------------------
    # Pre-Trade Validation
    # ------------------------------------------------------------------

    def validate_order(
        self,
        strategy: Optional[str],
        exchange: str,
        symbol: str,
        side: str,
        amount: float,
        price: Optional[float],
        portfolio_value_eur: float,
        open_order_count: int,
    ) -> None:
        """Validate a proposed order against all risk limits.

        Raises RiskLimitExceeded if any limit is violated.
        """
        with self._lock:
            self._reset_daily_if_needed()

            if self._killed or self._state.get("killed", False):
                raise RiskLimitExceeded(
                    "kill_switch",
                    "Emergency kill switch is active. All trading is halted. "
                    "Reset manually to resume."
                )

            estimated_cost = amount * (price or 0)

            max_order = self._get_limit(strategy, "max_order_size_eur")
            if max_order and estimated_cost > max_order:
                raise RiskLimitExceeded(
                    "max_order_size",
                    f"Order cost {estimated_cost:.2f} EUR exceeds max "
                    f"{max_order:.2f} EUR for strategy '{strategy}'."
                )

            max_open = self._get_limit(strategy, "max_open_orders")
            if max_open and open_order_count >= max_open:
                raise RiskLimitExceeded(
                    "max_open_orders",
                    f"Already {open_order_count} open orders (max {max_open}) "
                    f"for strategy '{strategy}'."
                )

            if side == "buy" and portfolio_value_eur > 0:
                max_pos_pct = self._get_limit(strategy, "max_position_size_pct")
                if max_pos_pct:
                    pos_pct = (estimated_cost / portfolio_value_eur) * 100
                    if pos_pct > max_pos_pct:
                        raise RiskLimitExceeded(
                            "max_position_size",
                            f"Position would be {pos_pct:.1f}% of portfolio "
                            f"(max {max_pos_pct:.1f}%)."
                        )

            max_daily_loss = self._get_limit(strategy, "max_daily_loss_eur")
            if max_daily_loss:
                current_loss = self._state.get("daily_pnl_eur", 0)
                if current_loss < 0 and abs(current_loss) >= max_daily_loss:
                    raise RiskLimitExceeded(
                        "max_daily_loss",
                        f"Daily loss {abs(current_loss):.2f} EUR has reached "
                        f"limit of {max_daily_loss:.2f} EUR."
                    )

            self._check_drawdown(portfolio_value_eur)

    def _check_drawdown(self, portfolio_value_eur: float) -> None:
        """Check if drawdown from ATH exceeds limit."""
        ath = self._state.get("portfolio_ath_eur", 0)
        if portfolio_value_eur > ath:
            self._state["portfolio_ath_eur"] = portfolio_value_eur
            self._save_state()
            return

        if ath <= 0:
            return

        drawdown_pct = ((ath - portfolio_value_eur) / ath) * 100
        max_dd = self._global.get("max_drawdown_pct", 100)
        if drawdown_pct >= max_dd:
            raise RiskLimitExceeded(
                "max_drawdown",
                f"Portfolio drawdown {drawdown_pct:.1f}% from ATH "
                f"({ath:.2f} EUR) exceeds limit of {max_dd:.1f}%."
            )

    # ------------------------------------------------------------------
    # Post-Trade Updates
    # ------------------------------------------------------------------

    def record_trade(self, trade_info: Dict[str, Any]) -> None:
        """Record a completed trade for daily P&L tracking."""
        with self._lock:
            self._reset_daily_if_needed()
            pnl = trade_info.get("realized_pnl_eur", 0)
            self._state["daily_pnl_eur"] = self._state.get("daily_pnl_eur", 0) + pnl
            self._state["trades_today"].append({
                "timestamp": datetime.now(timezone.utc).isoformat(),
                "symbol": trade_info.get("symbol"),
                "side": trade_info.get("side"),
                "amount": trade_info.get("amount"),
                "price": trade_info.get("price"),
                "pnl_eur": pnl,
            })
            self._save_state()

    def update_portfolio_value(self, portfolio_value_eur: float) -> None:
        """Update the current portfolio value for drawdown tracking."""
        with self._lock:
            self._state["current_portfolio_eur"] = portfolio_value_eur
            if portfolio_value_eur > self._state.get("portfolio_ath_eur", 0):
                self._state["portfolio_ath_eur"] = portfolio_value_eur
            self._save_state()

    # ------------------------------------------------------------------
    # Stop-Loss / Take-Profit
    # ------------------------------------------------------------------

    def check_stop_loss(
        self,
        entry_price: float,
        current_price: float,
        custom_pct: Optional[float] = None,
    ) -> bool:
        """Return True if stop-loss should trigger."""
        if not self._stop_loss_cfg.get("enabled", True):
            return False
        threshold = custom_pct or self._stop_loss_cfg.get("default_pct", 5.0)
        loss_pct = ((entry_price - current_price) / entry_price) * 100
        return loss_pct >= threshold

    def check_trailing_stop(
        self,
        highest_price: float,
        current_price: float,
        custom_pct: Optional[float] = None,
    ) -> bool:
        """Return True if trailing stop should trigger."""
        if not self._stop_loss_cfg.get("trailing_enabled", False):
            return False
        threshold = custom_pct or self._stop_loss_cfg.get("trailing_pct", 3.0)
        drop_pct = ((highest_price - current_price) / highest_price) * 100
        return drop_pct >= threshold

    def check_take_profit(
        self,
        entry_price: float,
        current_price: float,
        custom_pct: Optional[float] = None,
    ) -> bool:
        """Return True if take-profit should trigger."""
        if not self._take_profit_cfg.get("enabled", True):
            return False
        threshold = custom_pct or self._take_profit_cfg.get("default_pct", 10.0)
        profit_pct = ((current_price - entry_price) / entry_price) * 100
        return profit_pct >= threshold

    def check_partial_take_profit(
        self,
        entry_price: float,
        current_price: float,
    ) -> Optional[float]:
        """Return the fraction to sell if partial take-profit triggers, else None."""
        if not self._take_profit_cfg.get("partial_exit_enabled", False):
            return None
        trigger_pct = self._take_profit_cfg.get("partial_exit_trigger_pct", 5.0)
        exit_fraction = self._take_profit_cfg.get("partial_exit_pct", 50.0) / 100.0
        profit_pct = ((current_price - entry_price) / entry_price) * 100
        if profit_pct >= trigger_pct:
            return exit_fraction
        return None

    # ------------------------------------------------------------------
    # Kill Switch
    # ------------------------------------------------------------------

    def activate_kill_switch(self, reason: str = "manual") -> None:
        """Activate emergency kill switch -- halts all trading."""
        with self._lock:
            self._killed = True
            self._state["killed"] = True
            self._state["kill_reason"] = reason
            self._state["kill_timestamp"] = datetime.now(timezone.utc).isoformat()
            self._save_state()
            logger.critical("KILL SWITCH ACTIVATED: %s", reason)

    def deactivate_kill_switch(self) -> None:
        """Deactivate the kill switch to resume trading."""
        with self._lock:
            self._killed = False
            self._state["killed"] = False
            self._state.pop("kill_reason", None)
            self._state.pop("kill_timestamp", None)
            self._save_state()
            logger.info("Kill switch deactivated. Trading can resume.")

    @property
    def is_killed(self) -> bool:
        return self._killed or self._state.get("killed", False)

    # ------------------------------------------------------------------
    # Status
    # ------------------------------------------------------------------

    def get_status(self) -> Dict[str, Any]:
        """Return current risk status."""
        with self._lock:
            self._reset_daily_if_needed()
            ath = self._state.get("portfolio_ath_eur", 0)
            current = self._state.get("current_portfolio_eur", 0)
            drawdown = 0.0
            if ath > 0:
                drawdown = round(((ath - current) / ath) * 100, 2)

            return {
                "date": self._state.get("date"),
                "daily_pnl_eur": round(self._state.get("daily_pnl_eur", 0), 2),
                "portfolio_ath_eur": round(ath, 2),
                "current_portfolio_eur": round(current, 2),
                "drawdown_pct": drawdown,
                "trades_today_count": len(self._state.get("trades_today", [])),
                "kill_switch_active": self.is_killed,
                "limits": {
                    "max_daily_loss_eur": self._global.get("max_daily_loss_eur"),
                    "max_drawdown_pct": self._global.get("max_drawdown_pct"),
                    "max_order_size_eur": self._global.get("max_order_size_eur"),
                    "max_open_orders": self._global.get("max_open_orders"),
                    "emergency_stop_loss_pct": self._global.get("emergency_stop_loss_pct"),
                },
            }
```

### scripts/sentiment_analyzer.py

```python
"""
Sentiment Analyzer -- news and social media sentiment analysis.

Scrapes crypto news from RSS feeds, CryptoPanic, Reddit, and Twitter,
then scores sentiment using VADER (fast, rule-based) and optionally
FinBERT (transformer-based, more accurate). Aggregates scores per asset
and generates trading signals based on extreme sentiment shifts.
"""
from __future__ import annotations

import logging
import os
import time
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional

logger = logging.getLogger("crypto-trader.sentiment")


class SentimentAnalyzer:
    """Multi-source crypto sentiment analyzer."""

    def __init__(self) -> None:
        self._vader = None
        self._cryptopanic_key = os.environ.get("CRYPTOPANIC_API_KEY", "")
        self._twitter_token = os.environ.get("TWITTER_BEARER_TOKEN", "")
        self._reddit_client_id = os.environ.get("REDDIT_CLIENT_ID", "")
        self._reddit_secret = os.environ.get("REDDIT_CLIENT_SECRET", "")
        self._reddit_agent = os.environ.get("REDDIT_USER_AGENT", "crypto-trader-skill/1.0")

        self._init_vader()

    def _init_vader(self) -> None:
        """Initialize VADER sentiment analyzer."""
        try:
            from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
            self._vader = SentimentIntensityAnalyzer()
        except ImportError:
            logger.warning("vaderSentiment not installed. Sentiment scoring limited.")

    # ------------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------------

    def analyze(self, symbol: str) -> Dict[str, Any]:
        """Run full sentiment analysis for a cryptocurrency symbol.

        Returns aggregated sentiment with breakdown by source.
        """
        results: Dict[str, Any] = {
            "status": "ok",
            "symbol": symbol,
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "sources": {},
            "aggregate": {},
        }

        news_sentiment = self._analyze_news(symbol)
        results["sources"]["news"] = news_sentiment

        reddit_sentiment = self._analyze_reddit(symbol)
        results["sources"]["reddit"] = reddit_sentiment

        twitter_sentiment = self._analyze_twitter(symbol)
        results["sources"]["twitter"] = twitter_sentiment

        cryptopanic_sentiment = self._analyze_cryptopanic(symbol)
        results["sources"]["cryptopanic"] = cryptopanic_sentiment

        results["aggregate"] = self._aggregate_scores(results["sources"])

        return results

    def get_quick_sentiment(self, symbol: str) -> Dict[str, Any]:
        """Fast sentiment check using only news RSS (no API keys needed)."""
        news = self._analyze_news(symbol)
        return {
            "symbol": symbol,
            "score": news.get("avg_score", 0),
            "label": news.get("label", "neutral"),
            "articles_analyzed": news.get("count", 0),
        }

    # ------------------------------------------------------------------
    # News RSS Feeds
    # ------------------------------------------------------------------

    def _analyze_news(self, symbol: str) -> Dict[str, Any]:
        """Analyze crypto news RSS feeds for sentiment."""
        feeds = [
            "https://cointelegraph.com/rss",
            "https://www.coindesk.com/arc/outboundfeeds/rss/",
            "https://cryptonews.com/news/feed/",
        ]

        articles: List[Dict[str, Any]] = []

        try:
            import feedparser
        except ImportError:
            return {"error": "feedparser not installed", "count": 0, "avg_score": 0}

        symbol_lower = symbol.lower()
        symbol_names = self._get_symbol_names(symbol)

        for feed_url in feeds:
            try:
                feed = feedparser.parse(feed_url)
                for entry in feed.entries[:20]:
                    title = entry.get("title", "")
                    summary = entry.get("summary", "")
                    text = f"{title} {summary}"

                    if any(name.lower() in text.lower() for name in symbol_names):
                        score = self._score_text(text)
                        articles.append({
                            "title": title[:120],
                            "score": score,
                            "source": feed_url.split("//")[1].split("/")[0],
                            "published": entry.get("published", ""),
                        })
            except Exception as exc:
                logger.warning("Failed to parse feed %s: %s", feed_url, exc)

        if not articles:
            return {"count": 0, "avg_score": 0, "label": "neutral", "articles": []}

        avg_score = sum(a["score"] for a in articles) / len(articles)
        label = self._score_to_label(avg_score)

        return {
            "count": len(articles),
            "avg_score": round(avg_score, 4),
            "label": label,
            "articles": articles[:10],
        }

    # ------------------------------------------------------------------
    # CryptoPanic
    # ------------------------------------------------------------------

    def _analyze_cryptopanic(self, symbol: str) -> Dict[str, Any]:
        """Analyze CryptoPanic news for sentiment."""
        if not self._cryptopanic_key:
            return {"error": "CRYPTOPANIC_API_KEY not set", "count": 0, "avg_score": 0}

        try:
            import requests
        except ImportError:
            return {"error": "requests not installed", "count": 0, "avg_score": 0}

        try:
            url = f"https://cryptopanic.com/api/v1/posts/?auth_token={self._cryptopanic_key}&currencies={symbol}&kind=news"
            resp = requests.get(url, timeout=15)
            resp.raise_for_status()
            data = resp.json()
        except Exception as exc:
            return {"error": str(exc), "count": 0, "avg_score": 0}

        articles: List[Dict[str, Any]] = []
        for post in data.get("results", [])[:20]:
            title = post.get("title", "")
            score = self._score_text(title)

            votes = post.get("votes", {})
            if votes:
                positive = votes.get("positive", 0) + votes.get("important", 0)
                negative = votes.get("negative", 0) + votes.get("toxic", 0)
                if positive + negative > 0:
                    vote_score = (positive - negative) / (positive + negative)
                    score = (score + vote_score) / 2

            articles.append({
                "title": title[:120],
                "score": round(score, 4),
                "source": post.get("source", {}).get("title", "unknown"),
            })

        avg_score = sum(a["score"] for a in articles) / len(articles) if articles else 0
        return {
            "count": len(articles),
            "avg_score": round(avg_score, 4),
            "label": self._score_to_label(avg_score),
            "articles": articles[:10],
        }

    # ------------------------------------------------------------------
    # Reddit
    # ------------------------------------------------------------------

    def _analyze_reddit(self, symbol: str) -> Dict[str, Any]:
        """Analyze Reddit posts for sentiment."""
        if not self._reddit_client_id or not self._reddit_secret:
            return {"error": "Reddit API credentials not set", "count": 0, "avg_score": 0}

        try:
            import praw
        except ImportError:
            return {"error": "praw not installed", "count": 0, "avg_score": 0}

        try:
            reddit = praw.Reddit(
                client_id=self._reddit_client_id,
                client_secret=self._reddit_secret,
                user_agent=self._reddit_agent,
            )

            subreddits = ["cryptocurrency", "bitcoin", "ethtrader", "CryptoMarkets"]
            symbol_names = self._get_symbol_names(symbol)
            posts: List[Dict[str, Any]] = []

            for sub_name in subreddits:
                try:
                    subreddit = reddit.subreddit(sub_name)
                    for post in subreddit.hot(limit=25):
                        text = f"{post.title} {post.selftext[:500]}"
                        if any(name.lower() in text.lower() for name in symbol_names):
                            score = self._score_text(text)
                            upvote_ratio = getattr(post, "upvote_ratio", 0.5)
                            adjusted_score = score * (0.5 + upvote_ratio)

                            posts.append({
                                "title": post.title[:120],
                                "score": round(adjusted_score, 4),
                                "subreddit": sub_name,
                                "upvotes": getattr(post, "score", 0),
                            })
                except Exception as exc:
                    logger.warning("Failed to fetch r/%s: %s", sub_name, exc)

            avg_score = sum(p["score"] for p in posts) / len(posts) if posts else 0
            return {
                "count": len(posts),
                "avg_score": round(avg_score, 4),
                "label": self._score_to_label(avg_score),
                "posts": posts[:10],
            }
        except Exception as exc:
            return {"error": str(exc), "count": 0, "avg_score": 0}

    # ------------------------------------------------------------------
    # Twitter
    # ------------------------------------------------------------------

    def _analyze_twitter(self, symbol: str) -> Dict[str, Any]:
        """Analyze recent tweets for sentiment."""
        if not self._twitter_token:
            return {"error": "TWITTER_BEARER_TOKEN not set", "count": 0, "avg_score": 0}

        try:
            import requests
        except ImportError:
            return {"error": "requests not installed", "count": 0, "avg_score": 0}

        symbol_names = self._get_symbol_names(symbol)
        query = " OR ".join(f'"{name}"' for name in symbol_names[:3])
        query += " -is:retweet lang:en"

        try:
            headers = {"Authorization": f"Bearer {self._twitter_token}"}
            url = "https://api.twitter.com/2/tweets/search/recent"
            params = {
                "query": query,
                "max_results": 50,
                "tweet.fields": "public_metrics,created_at",
            }
            resp = requests.get(url, headers=headers, params=params, timeout=15)
            resp.raise_for_status()
            data = resp.json()
        except Exception as exc:
            return {"error": str(exc), "count": 0, "avg_score": 0}

        tweets: List[Dict[str, Any]] = []
        for tweet in data.get("data", []):
            text = tweet.get("text", "")
            score = self._score_text(text)

            metrics = tweet.get("public_metrics", {})
            likes = metrics.get("like_count", 0)
            retweets = metrics.get("retweet_count", 0)
            engagement = likes + retweets
            if engagement > 10:
                score *= 1.2

            tweets.append({
                "text": text[:120],
                "score": round(score, 4),
                "engagement": engagement,
            })

        avg_score = sum(t["score"] for t in tweets) / len(tweets) if tweets else 0
        return {
            "count": len(tweets),
            "avg_score": round(avg_score, 4),
            "label": self._score_to_label(avg_score),
            "tweets": tweets[:10],
        }

    # ------------------------------------------------------------------
    # Scoring
    # ------------------------------------------------------------------

    def _score_text(self, text: str) -> float:
        """Score text sentiment using VADER. Returns -1.0 to 1.0."""
        if self._vader is None:
            return 0.0

        scores = self._vader.polarity_scores(text)
        return scores.get("compound", 0.0)

    @staticmethod
    def _score_to_label(score: float) -> str:
        """Convert a numeric score to a human-readable label."""
        if score >= 0.3:
            return "very_bullish"
        elif score >= 0.1:
            return "bullish"
        elif score <= -0.3:
            return "very_bearish"
        elif score <= -0.1:
            return "bearish"
        return "neutral"

    @staticmethod
    def _get_symbol_names(symbol: str) -> List[str]:
        """Map a ticker symbol to searchable names."""
        name_map = {
            "BTC": ["Bitcoin", "BTC", "#Bitcoin"],
            "ETH": ["Ethereum", "ETH", "#Ethereum"],
            "SOL": ["Solana", "SOL", "#Solana"],
            "XRP": ["Ripple", "XRP", "#XRP"],
            "ADA": ["Cardano", "ADA", "#Cardano"],
            "DOGE": ["Dogecoin", "DOGE", "#Dogecoin"],
            "DOT": ["Polkadot", "DOT", "#Polkadot"],
            "AVAX": ["Avalanche", "AVAX", "#Avalanche"],
            "LINK": ["Chainlink", "LINK", "#Chainlink"],
            "MATIC": ["Polygon", "MATIC", "#Polygon"],
        }
        clean_symbol = symbol.upper().split("/")[0]
        return name_map.get(clean_symbol, [clean_symbol])

    # ------------------------------------------------------------------
    # Aggregation
    # ------------------------------------------------------------------

    @staticmethod
    def _aggregate_scores(sources: Dict[str, Any]) -> Dict[str, Any]:
        """Aggregate sentiment scores from all sources."""
        weights = {
            "news": 0.30,
            "cryptopanic": 0.25,
            "reddit": 0.25,
            "twitter": 0.20,
        }

        total_weight = 0.0
        weighted_sum = 0.0
        total_count = 0

        for source_name, source_data in sources.items():
            if isinstance(source_data, dict) and "avg_score" in source_data:
                count = source_data.get("count", 0)
                if count > 0:
                    weight = weights.get(source_name, 0.1)
                    weighted_sum += source_data["avg_score"] * weight
                    total_weight += weight
                    total_count += count

        if total_weight > 0:
            aggregate_score = weighted_sum / total_weight
        else:
            aggregate_score = 0.0

        label = "neutral"
        if aggregate_score >= 0.3:
            label = "very_bullish"
        elif aggregate_score >= 0.1:
            label = "bullish"
        elif aggregate_score <= -0.3:
            label = "very_bearish"
        elif aggregate_score <= -0.1:
            label = "bearish"

        return {
            "score": round(aggregate_score, 4),
            "label": label,
            "total_items_analyzed": total_count,
            "confidence": "high" if total_count > 20 else "medium" if total_count > 5 else "low",
        }
```

### scripts/strategies/__init__.py

```python
```

### scripts/strategies/arbitrage.py

```python
"""
Arbitrage Strategy.

Monitors the same trading pair across multiple exchanges and exploits
price differences. When the spread between the cheapest ask and the
most expensive bid exceeds fees + threshold, simultaneously buys on the
cheap exchange and sells on the expensive one.

Parameters
----------
symbol : str
    Trading pair.
exchanges : list[str]
    Exchanges to monitor for arbitrage opportunities.
min_spread_pct : float
    Minimum spread percentage after fees to trigger.
order_amount_usdt : float
    USDT amount per arbitrage trade.
"""
from __future__ import annotations

import logging
from typing import Any, Dict, List

from strategy_engine import BaseStrategy

logger = logging.getLogger("crypto-trader.strategy.arbitrage")


class ArbitrageStrategy(BaseStrategy):
    name = "arbitrage"
    display_name = "Cross-Exchange Arbitrage"

    def __init__(self, strategy_id: str, params: Dict[str, Any], exchange_manager: Any, risk_manager: Any) -> None:
        super().__init__(strategy_id, params, exchange_manager, risk_manager)
        self.symbol: str = params.get("symbol", "BTC/USDT")
        self.target_exchanges: List[str] = params.get("exchanges", [])
        self.min_spread_pct: float = params.get("min_spread_pct", 0.3)
        self.order_amount_usdt: float = params.get("order_amount_usdt", 50.0)
        self.fee_pct: float = params.get("fee_pct", 0.1)

    def on_start(self) -> None:
        super().on_start()
        if not self.target_exchanges:
            self.target_exchanges = self.exchange_manager.available_exchanges

        if len(self.target_exchanges) < 2:
            logger.error("Arbitrage requires at least 2 exchanges. Available: %s", self.target_exchanges)
            self.active = False
            return

        logger.info(
            "Arbitrage started: %s across %s, min spread: %.2f%%",
            self.symbol, self.target_exchanges, self.min_spread_pct,
        )

    def evaluate(self) -> List[Dict[str, Any]]:
        if not self.active or len(self.target_exchanges) < 2:
            return []

        prices: Dict[str, Dict[str, float]] = {}

        for ex_name in self.target_exchanges:
            try:
                ticker = self.exchange_manager.get_ticker(ex_name, self.symbol)
                bid = ticker.get("bid", 0) or 0
                ask = ticker.get("ask", 0) or 0
                if bid > 0 and ask > 0:
                    prices[ex_name] = {"bid": bid, "ask": ask}
            except Exception as exc:
                logger.warning("Failed to get ticker from %s: %s", ex_name, exc)

        if len(prices) < 2:
            return []

        signals: List[Dict[str, Any]] = []

        exchange_list = list(prices.keys())
        for i in range(len(exchange_list)):
            for j in range(i + 1, len(exchange_list)):
                ex_a = exchange_list[i]
                ex_b = exchange_list[j]

                ask_a = prices[ex_a]["ask"]
                bid_b = prices[ex_b]["bid"]
                spread_ab = ((bid_b - ask_a) / ask_a) * 100

                ask_b = prices[ex_b]["ask"]
                bid_a = prices[ex_a]["bid"]
                spread_ba = ((bid_a - ask_b) / ask_b) * 100

                total_fee = self.fee_pct * 2

                if spread_ab > total_fee + self.min_spread_pct:
                    net_profit_pct = spread_ab - total_fee
                    amount = self.order_amount_usdt / ask_a
                    signals.append({
                        "symbol": self.symbol,
                        "side": "buy",
                        "amount": round(amount, 8),
                        "price": ask_a,
                        "order_type": "limit",
                        "exchange": ex_a,
                        "reason": (
                            f"Arbitrage: buy on {ex_a} at {ask_a:.2f}, "
                            f"sell on {ex_b} at {bid_b:.2f}, "
                            f"spread {spread_ab:.3f}%, net {net_profit_pct:.3f}%"
                        ),
                        "arb_pair": {"buy_exchange": ex_a, "sell_exchange": ex_b},
                    })
                    signals.append({
                        "symbol": self.symbol,
                        "side": "sell",
                        "amount": round(amount, 8),
                        "price": bid_b,
                        "order_type": "limit",
                        "exchange": ex_b,
                        "reason": f"Arbitrage counter-sell on {ex_b}",
                        "arb_pair": {"buy_exchange": ex_a, "sell_exchange": ex_b},
                    })

                if spread_ba > total_fee + self.min_spread_pct:
                    net_profit_pct = spread_ba - total_fee
                    amount = self.order_amount_usdt / ask_b
                    signals.append({
                        "symbol": self.symbol,
                        "side": "buy",
                        "amount": round(amount, 8),
                        "price": ask_b,
                        "order_type": "limit",
                        "exchange": ex_b,
                        "reason": (
                            f"Arbitrage: buy on {ex_b} at {ask_b:.2f}, "
                            f"sell on {ex_a} at {bid_a:.2f}, "
                            f"spread {spread_ba:.3f}%, net {net_profit_pct:.3f}%"
                        ),
                        "arb_pair": {"buy_exchange": ex_b, "sell_exchange": ex_a},
                    })
                    signals.append({
                        "symbol": self.symbol,
                        "side": "sell",
                        "amount": round(amount, 8),
                        "price": bid_a,
                        "order_type": "limit",
                        "exchange": ex_a,
                        "reason": f"Arbitrage counter-sell on {ex_a}",
                        "arb_pair": {"buy_exchange": ex_b, "sell_exchange": ex_a},
                    })

        return signals
```

### scripts/strategies/copy_trading.py

```python
"""
Copy Trading Strategy.

Monitors specified wallet addresses or exchange leaderboard traders
and replicates their trades with a configurable delay and position
sizing. Supports on-chain monitoring and exchange copy-trading APIs.

Parameters
----------
source : str
    Data source: "binance_leaderboard", "wallet_monitor".
wallet_addresses : list[str]
    On-chain wallet addresses to monitor.
max_copy_amount_usdt : float
    Maximum USDT per copied trade.
delay_seconds : int
    Delay before executing the copy trade.
exchange : str
    Exchange to execute copy trades on.
"""
from __future__ import annotations

import logging
import time
from typing import Any, Dict, List, Optional

from strategy_engine import BaseStrategy

logger = logging.getLogger("crypto-trader.strategy.copy")


class CopyTradingStrategy(BaseStrategy):
    name = "copy_trading"
    display_name = "Copy Trading"

    def __init__(self, strategy_id: str, params: Dict[str, Any], exchange_manager: Any, risk_manager: Any) -> None:
        super().__init__(strategy_id, params, exchange_manager, risk_manager)
        self.source: str = params.get("source", "binance_leaderboard")
        self.wallet_addresses: List[str] = params.get("wallet_addresses", [])
        self.max_copy_amount: float = params.get("max_copy_amount_usdt", 25.0)
        self.delay_seconds: int = params.get("delay_seconds", 5)
        self.exchange: str = params.get("exchange", "")
        self.tracked_traders: List[str] = params.get("tracked_traders", [])

        self.last_check_time: float = 0.0
        self.known_trades: Dict[str, List[str]] = {}

    def on_start(self) -> None:
        super().on_start()
        if not self.exchange:
            available = self.exchange_manager.available_exchanges
            if available:
                self.exchange = available[0]
            else:
                self.active = False
                return

        logger.info(
            "Copy trading started: source=%s, wallets=%d, traders=%d, max_amount=%.2f USDT",
            self.source, len(self.wallet_addresses),
            len(self.tracked_traders), self.max_copy_amount,
        )

    def evaluate(self) -> List[Dict[str, Any]]:
        """Check for new trades from tracked sources and generate copy signals."""
        if not self.active:
            return []

        check_interval = max(self.delay_seconds, 30)
        if time.time() - self.last_check_time < check_interval:
            return []

        self.last_check_time = time.time()
        signals: List[Dict[str, Any]] = []

        if self.source == "binance_leaderboard":
            signals.extend(self._check_leaderboard())
        elif self.source == "wallet_monitor":
            signals.extend(self._check_wallets())

        return signals

    def _check_leaderboard(self) -> List[Dict[str, Any]]:
        """Check exchange leaderboard for new trades from tracked traders.

        Note: This is a framework implementation. The actual leaderboard API
        integration depends on the exchange's available endpoints. Binance's
        copy trading API may require specific permissions.
        """
        signals: List[Dict[str, Any]] = []

        logger.debug(
            "Checking leaderboard for %d tracked traders (framework - "
            "exchange API integration needed for production use).",
            len(self.tracked_traders),
        )

        return signals

    def _check_wallets(self) -> List[Dict[str, Any]]:
        """Monitor on-chain wallet addresses for new transactions.

        Note: This is a framework implementation. Production use requires
        integration with a blockchain explorer API (e.g. Etherscan, BSCScan)
        or a WebSocket subscription to pending transactions.
        """
        signals: List[Dict[str, Any]] = []

        logger.debug(
            "Checking %d wallet addresses (framework - "
            "blockchain API integration needed for production use).",
            len(self.wallet_addresses),
        )

        return signals

    def _create_copy_signal(
        self,
        source_trader: str,
        symbol: str,
        side: str,
        source_amount_usdt: float,
    ) -> Dict[str, Any]:
        """Create a copy trade signal with position sizing."""
        copy_amount = min(source_amount_usdt, self.max_copy_amount)

        try:
            ticker = self.exchange_manager.get_ticker(self.exchange, symbol)
            price = ticker.get("last", 0)
            if price <= 0:
                return {}
            amount = copy_amount / price
        except Exception:
            return {}

        return {
            "symbol": symbol,
            "side": side,
            "amount": round(amount, 8),
            "price": None,
            "order_type": "market",
            "exchange": self.exchange,
            "reason": (
                f"Copy trade from {source_trader}: {side} {copy_amount:.2f} USDT "
                f"of {symbol} (source: {source_amount_usdt:.2f} USDT)"
            ),
            "copy_source": source_trader,
        }
```

### scripts/strategies/dca.py

```python
"""
Dollar Cost Averaging (DCA) Strategy.

Buys a fixed USDT amount of a cryptocurrency at regular intervals
regardless of the current price. This spreads the purchase over time,
reducing the impact of volatility and achieving a better average entry price.

Parameters
----------
symbol : str
    Trading pair, e.g. "BTC/USDT".
interval : str
    Purchase interval: "hourly", "daily", "weekly", "monthly".
amount_per_buy_usdt : float
    USDT amount to buy each interval.
max_total_investment_usdt : float
    Optional cap on total invested amount. 0 = unlimited.
exchange : str
    Exchange to trade on (default: first available).
"""
from __future__ import annotations

import logging
import time
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional

from strategy_engine import BaseStrategy

logger = logging.getLogger("crypto-trader.strategy.dca")

INTERVAL_SECONDS = {
    "minutely": 60,
    "hourly": 3600,
    "daily": 86400,
    "weekly": 604800,
    "monthly": 2592000,
}


class DCAStrategy(BaseStrategy):
    name = "dca"
    display_name = "Dollar Cost Averaging"

    def __init__(self, strategy_id: str, params: Dict[str, Any], exchange_manager: Any, risk_manager: Any) -> None:
        super().__init__(strategy_id, params, exchange_manager, risk_manager)
        self.symbol: str = params.get("symbol", "BTC/USDT")
        self.interval: str = params.get("interval", "daily")
        self.amount_per_buy: float = params.get("amount_per_buy_usdt", 10.0)
        self.max_total: float = params.get("max_total_investment_usdt", 0)
        self.exchange: str = params.get("exchange", "")

        self.total_invested: float = 0.0
        self.total_bought: float = 0.0
        self.buy_count: int = 0
        self.avg_price: float = 0.0
        self.last_buy_time: float = 0.0

    def on_start(self) -> None:
        super().on_start()
        if not self.exchange:
            available = self.exchange_manager.available_exchanges
            if available:
                self.exchange = available[0]
            else:
                logger.error("No exchanges available.")
                self.active = False
                return

        logger.info(
            "DCA started: %s on %s, %s buys of %.2f USDT, max total: %.2f",
            self.symbol, self.exchange, self.interval, self.amount_per_buy,
            self.max_total if self.max_total > 0 else float("inf"),
        )

    def evaluate(self) -> List[Dict[str, Any]]:
        """Check if it's time for the next DCA purchase."""
        if not self.active:
            return []

        interval_secs = INTERVAL_SECONDS.get(self.interval, 86400)
        now = time.time()

        if now - self.last_buy_time < interval_secs:
            return []

        if self.max_total > 0 and self.total_invested >= self.max_total:
            logger.info(
                "DCA max investment reached (%.2f / %.2f USDT). Strategy paused.",
                self.total_invested, self.max_total,
            )
            return []

        try:
            ticker = self.exchange_manager.get_ticker(self.exchange, self.symbol)
            current_price = ticker.get("last", 0)
            if not current_price or current_price <= 0:
                return []
        except Exception as exc:
            logger.error("Failed to get ticker for %s: %s", self.symbol, exc)
            return []

        amount = self.amount_per_buy / current_price

        return [{
            "symbol": self.symbol,
            "side": "buy",
            "amount": round(amount, 8),
            "price": None,
            "order_type": "market",
            "exchange": self.exchange,
            "reason": (
                f"DCA buy #{self.buy_count + 1}: {self.amount_per_buy:.2f} USDT "
                f"of {self.symbol} at {current_price:.2f} "
                f"(avg: {self.avg_price:.2f}, total: {self.total_invested:.2f} USDT)"
            ),
        }]

    def on_order_filled(self, order: Dict[str, Any]) -> None:
        """Update DCA stats after a buy order fills."""
        price = order.get("price") or order.get("cost", 0) / max(order.get("amount", 1), 1e-8)
        amount = order.get("amount", 0)
        cost = order.get("cost") or (price * amount)

        self.total_invested += cost
        self.total_bought += amount
        self.buy_count += 1
        self.last_buy_time = time.time()

        if self.total_bought > 0:
            self.avg_price = self.total_invested / self.total_bought

        self.stats["trades_executed"] = self.buy_count
        self.stats["total_invested_usdt"] = round(self.total_invested, 2)
        self.stats["total_bought"] = round(self.total_bought, 8)
        self.stats["avg_price"] = round(self.avg_price, 2)

        logger.info(
            "DCA buy filled: %.8f %s at %.2f (avg: %.2f, total: %.2f USDT)",
            amount, self.symbol, price, self.avg_price, self.total_invested,
        )

    def to_dict(self) -> Dict[str, Any]:
        base = super().to_dict()
        base.update({
            "total_invested_usdt": round(self.total_invested, 2),
            "total_bought": round(self.total_bought, 8),
            "buy_count": self.buy_count,
            "avg_price": round(self.avg_price, 2),
            "interval": self.interval,
            "next_buy_in_seconds": max(
                0,
                INTERVAL_SECONDS.get(self.interval, 86400) - (time.time() - self.last_buy_time),
            ),
        })
        return base
```

### scripts/strategies/grid_trading.py

```python
"""
Grid Trading Strategy.

Places buy and sell limit orders at evenly spaced price levels within a
defined range. When a buy order fills, a sell order is placed one grid
level higher. When a sell order fills, a buy order is placed one grid
level lower. Profits from the natural oscillation of price within the range.

Parameters
----------
symbol : str
    Trading pair, e.g. "BTC/USDT".
price_range : list[float]
    [lower_bound, upper_bound] price range for the grid.
num_grids : int
    Number of grid levels.
order_amount_usdt : float
    USDT value per grid order.
rebalance_on_breakout : bool
    Whether to shift the grid when price breaks out of range.
exchange : str
    Exchange to trade on (default: first available).
"""
from __future__ import annotations

import logging
import math
from typing import Any, Dict, List, Optional

from strategy_engine import BaseStrategy

logger = logging.getLogger("crypto-trader.strategy.grid")


class GridTradingStrategy(BaseStrategy):
    name = "grid_trading"
    display_name = "Grid Trading"

    def __init__(self, strategy_id: str, params: Dict[str, Any], exchange_manager: Any, risk_manager: Any) -> None:
        super().__init__(strategy_id, params, exchange_manager, risk_manager)
        self.symbol: str = params.get("symbol", "BTC/USDT")
        self.price_range: List[float] = params.get("price_range", [90000, 110000])
        self.num_grids: int = params.get("num_grids", 10)
        self.order_amount_usdt: float = params.get("order_amount_usdt", 10.0)
        self.rebalance_on_breakout: bool = params.get("rebalance_on_breakout", True)
        self.exchange: str = params.get("exchange", "")

        self.grid_levels: List[float] = []
        self.grid_spacing: float = 0.0
        self.active_orders: Dict[str, Dict[str, Any]] = {}
        self._initialized = False

    def on_start(self) -> None:
        super().on_start()
        if not self.exchange:
            available = self.exchange_manager.available_exchanges
            if available:
                self.exchange = available[0]
            else:
                logger.error("No exchanges available.")
                self.active = False
                return

        self._calculate_grid_levels()
        self._initialized = True
        logger.info(
            "Grid trading started: %s on %s, range %s, %d grids, %.2f USDT/grid",
            self.symbol, self.exchange, self.price_range, self.num_grids, self.order_amount_usdt,
        )

    def _calculate_grid_levels(self) -> None:
        """Calculate evenly spaced grid price levels."""
        lower = self.price_range[0]
        upper = self.price_range[1]

        if lower >= upper:
            logger.error("Invalid price range: lower (%s) >= upper (%s)", lower, upper)
            self.active = False
            return

        self.grid_spacing = (upper - lower) / self.num_grids
        self.grid_levels = [
            round(lower + i * self.grid_spacing, 2)
            for i in range(self.num_grids + 1)
        ]
        logger.info("Grid levels calculated: %d levels, spacing: %.2f", len(self.grid_levels), self.grid_spacing)

    def evaluate(self) -> List[Dict[str, Any]]:
        """Evaluate grid conditions and generate trade signals."""
        if not self._initialized or not self.active:
            return []

        signals: List[Dict[str, Any]] = []

        try:
            ticker = self.exchange_manager.get_ticker(self.exchange, self.symbol)
            current_price = ticker.get("last", 0)
            if not current_price:
                return []
        except Exception as exc:
            logger.error("Failed to get ticker for %s: %s", self.symbol, exc)
            return []

        lower = self.price_range[0]
        upper = self.price_range[1]

        if current_price < lower or current_price > upper:
            if self.rebalance_on_breakout:
                signals.extend(self._handle_breakout(current_price))
            return signals

        signals.extend(self._generate_grid_signals(current_price))
        return signals

    def _generate_grid_signals(self, current_price: float) -> List[Dict[str, Any]]:
        """Generate buy/sell signals based on current price vs grid levels."""
        signals: List[Dict[str, Any]] = []

        if current_price <= 0:
            return signals

        order_amount = self.order_amount_usdt / current_price

        for level in self.grid_levels:
            level_key = f"{level:.2f}"

            if level_key in self.active_orders:
                continue

            if level < current_price:
                signals.append({
                    "symbol": self.symbol,
                    "side": "buy",
                    "amount": round(order_amount, 8),
                    "price": level,
                    "order_type": "limit",
                    "exchange": self.exchange,
                    "reason": f"Grid buy at {level:.2f} (current: {current_price:.2f})",
                    "grid_level": level,
                })
            elif level > current_price:
                signals.append({
                    "symbol": self.symbol,
                    "side": "sell",
                    "amount": round(order_amount, 8),
                    "price": level,
                    "order_type": "limit",
                    "exchange": self.exchange,
                    "reason": f"Grid sell at {level:.2f} (current: {current_price:.2f})",
                    "grid_level": level,
                })

        return signals

    def _handle_breakout(self, current_price: float) -> List[Dict[str, Any]]:
        """Handle price breaking out of the grid range by shifting the grid."""
        signals: List[Dict[str, Any]] = []
        lower = self.price_range[0]
        upper = self.price_range[1]
        range_size = upper - lower

        if current_price > upper:
            new_lower = current_price - range_size / 2
            new_upper = current_price + range_size / 2
            logger.info("Price breakout above grid. Shifting range to [%.2f, %.2f]", new_lower, new_upper)
            self.price_range = [round(new_lower, 2), round(new_upper, 2)]
            self._calculate_grid_levels()
            self.active_orders.clear()

        elif current_price < lower:
            new_lower = current_price - range_size / 2
            new_upper = current_price + range_size / 2
            logger.info("Price breakout below grid. Shifting range to [%.2f, %.2f]", new_lower, new_upper)
            self.price_range = [round(new_lower, 2), round(new_upper, 2)]
            self._calculate_grid_levels()
            self.active_orders.clear()

        return signals

    def on_order_filled(self, order: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """Handle a filled order: place the counter-order one grid level away."""
        price = order.get("price", 0)
        side = order.get("side", "")

        if side == "buy":
            sell_price = round(price + self.grid_spacing, 2)
            return {
                "symbol": self.symbol,
                "side": "sell",
                "amount": order.get("amount", 0),
                "price": sell_price,
                "order_type": "limit",
                "exchange": self.exchange,
                "reason": f"Grid counter-sell at {sell_price:.2f} after buy fill at {price:.2f}",
            }
        elif side == "sell":
            buy_price = round(price - self.grid_spacing, 2)
            return {
                "symbol": self.symbol,
                "side": "buy",
                "amount": order.get("amount", 0),
                "price": buy_price,
                "order_type": "limit",
                "exchange": self.exchange,
                "reason": f"Grid counter-buy at {buy_price:.2f} after sell fill at {price:.2f}",
            }
        return None

    def to_dict(self) -> Dict[str, Any]:
        base = super().to_dict()
        base.update({
            "grid_levels_count": len(self.grid_levels),
            "grid_spacing": self.grid_spacing,
            "price_range": self.price_range,
            "active_orders_count": len(self.active_orders),
        })
        return base
```

### scripts/strategies/rebalancing.py

```python
"""
Portfolio Rebalancing Strategy.

Maintains a target asset allocation by periodically checking current
portfolio weights against targets and generating buy/sell orders to
bring the portfolio back into balance when drift exceeds a threshold.

Parameters
----------
target_allocation : dict
    Target allocation as {symbol: percentage}. Use "_cash" for cash reserve.
rebalance_threshold_pct : float
    Minimum drift percentage to trigger rebalancing.
interval : str
    Check interval: "daily", "weekly", "monthly".
exchange : str
    Exchange to trade on.
"""
from __future__ import annotations

import logging
import time
from typing import Any, Dict, List, Optional

from strategy_engine import BaseStrategy

logger = logging.getLogger("crypto-trader.strategy.rebalance")

INTERVAL_SECONDS = {
    "hourly": 3600,
    "daily": 86400,
    "weekly": 604800,
    "monthly": 2592000,
}


class RebalancingStrategy(BaseStrategy):
    name = "rebalancing"
    display_name = "Portfolio Rebalancing"

    def __init__(self, strategy_id: str, params: Dict[str, Any], exchange_manager: Any, risk_manager: Any) -> None:
        super().__init__(strategy_id, params, exchange_manager, risk_manager)
        self.target_allocation: Dict[str, float] = params.get("target_allocation", {})
        self.threshold_pct: float = params.get("rebalance_threshold_pct", 5.0)
        self.interval: str = params.get("interval", "weekly")
        self.exchange: str = params.get("exchange", "")

        self.last_rebalance_time: float = 0.0

    def on_start(self) -> None:
        super().on_start()
        if not self.exchange:
            available = self.exchange_manager.available_exchanges
            if available:
                self.exchange = available[0]
            else:
                self.active = False
                return

        total_target = sum(self.target_allocation.values())
        if abs(total_target - 100.0) > 0.1:
            logger.warning("Target allocation sums to %.1f%% (should be 100%%).", total_target)

        logger.info(
            "Rebalancing started: %d assets, threshold %.1f%%, interval %s",
            len(self.target_allocation), self.threshold_pct, self.interval,
        )

    def evaluate(self) -> List[Dict[str, Any]]:
        if not self.active:
            return []

        interval_secs = INTERVAL_SECONDS.get(self.interval, 604800)
        if time.time() - self.last_rebalance_time < interval_secs:
            return []

        try:
            current_weights = self._get_current_weights()
        except Exception as exc:
            logger.error("Failed to calculate current weights: %s", exc)
            return []

        signals = self._calculate_rebalance_orders(current_weights)

        if signals:
            self.last_rebalance_time = time.time()

        return signals

    def _get_current_weights(self) -> Dict[str, float]:
        """Calculate current portfolio weights as percentages."""
        balances = self.exchange_manager.get_balance(self.exchange)
        weights: Dict[str, float] = {}
        total_value_usdt = 0.0

        asset_values: Dict[str, float] = {}

        for symbol, target_pct in self.target_allocation.items():
            if symbol == "_cash":
                usdt_balance = balances.get("USDT", {})
                cash_value = usdt_balance.get("total", 0) if isinstance(usdt_balance, dict) else 0
                asset_values["_cash"] = cash_value
                total_value_usdt += cash_value
            else:
                base_asset = symbol.split("/")[0]
                asset_balance = balances.get(base_asset, {})
                quantity = asset_balance.get("total", 0) if isinstance(asset_balance, dict) else 0

                if quantity > 0:
                    try:
                        ticker = self.exchange_manager.get_ticker(self.exchange, symbol)
                        price = ticker.get("last", 0) or 0
                        value = quantity * price
                    except Exception:
                        value = 0
                else:
                    value = 0

                asset_values[symbol] = value
                total_value_usdt += value

        if total_value_usdt > 0:
            for symbol, value in asset_values.items():
                weights[symbol] = round((value / total_value_usdt) * 100, 2)

        return weights

    def _calculate_rebalance_orders(self, current_weights: Dict[str, float]) -> List[Dict[str, Any]]:
        """Calculate orders needed to rebalance to target allocation."""
        signals: List[Dict[str, Any]] = []

        for symbol, target_pct in self.target_allocation.items():
            if symbol == "_cash":
                continue

            current_pct = current_weights.get(symbol, 0)
            drift = current_pct - target_pct

            if abs(drift) < self.threshold_pct:
                continue

            try:
                ticker = self.exchange_manager.get_ticker(self.exchange, symbol)
                price = ticker.get("last", 0) or 0
                if price <= 0:
                    continue
            except Exception:
                continue

            balances = self.exchange_manager.get_balance(self.exchange)
            total_value = sum(
                self._get_asset_value(s, balances)
                for s in self.target_allocation
            )

            if total_value <= 0:
                continue

            target_value = total_value * (target_pct / 100)
            current_value = total_value * (current_pct / 100)
            diff_value = target_value - current_value

            amount = abs(diff_value) / price

            if diff_value > 0:
                signals.append({
                    "symbol": symbol,
                    "side": "buy",
                    "amount": round(amount, 8),
                    "price": None,
                    "order_type": "market",
                    "exchange": self.exchange,
                    "reason": (
                        f"Rebalance: {symbol} is {current_pct:.1f}% "
                        f"(target: {target_pct:.1f}%, drift: {drift:+.1f}%). "
                        f"Buying {abs(diff_value):.2f} USDT worth."
                    ),
                })
            elif diff_value < 0:
                signals.append({
                    "symbol": symbol,
                    "side": "sell",
                    "amount": round(amount, 8),
                    "price": None,
                    "order_type": "market",
                    "exchange": self.exchange,
                    "reason": (
                        f"Rebalance: {symbol} is {current_pct:.1f}% "
                        f"(target: {target_pct:.1f}%, drift: {drift:+.1f}%). "
                        f"Selling {abs(diff_value):.2f} USDT worth."
                    ),
                })

        return signals

    def _get_asset_value(self, symbol: str, balances: Dict[str, Any]) -> float:
        """Get the USDT value of a portfolio asset."""
        if symbol == "_cash":
            usdt = balances.get("USDT", {})
            return usdt.get("total", 0) if isinstance(usdt, dict) else 0

        base = symbol.split("/")[0]
        asset = balances.get(base, {})
        qty = asset.get("total", 0) if isinstance(asset, dict) else 0
        if qty <= 0:
            return 0

        try:
            ticker = self.exchange_manager.get_ticker(self.exchange, symbol)
            return qty * (ticker.get("last", 0) or 0)
        except Exception:
            return 0

    def to_dict(self) -> Dict[str, Any]:
        base = super().to_dict()
        base.update({
            "target_allocation": self.target_allocation,
            "threshold_pct": self.threshold_pct,
            "interval": self.interval,
        })
        return base
```

### scripts/strategies/scalping.py

```python
"""
Scalping Strategy.

Executes many small, fast trades targeting tiny profits per trade.
Analyzes the order book spread and short-term price momentum to
enter and exit positions quickly. Relies on tight spreads and
fast execution.

Parameters
----------
symbol : str
    Trading pair.
timeframe : str
    Short timeframe, e.g. "1m".
spread_threshold_pct : float
    Minimum spread to trigger entry.
profit_target_pct : float
    Target profit per trade.
max_hold_seconds : int
    Maximum time to hold a position.
order_amount_usdt : float
    USDT amount per trade.
exchange : str
    Exchange to trade on.
"""
from __future__ import annotations

import logging
import time
from typing import Any, Dict, List, Optional

from strategy_engine import BaseStrategy

logger = logging.getLogger("crypto-trader.strategy.scalping")


class ScalpingStrategy(BaseStrategy):
    name = "scalping"
    display_name = "Scalping"

    def __init__(self, strategy_id: str, params: Dict[str, Any], exchange_manager: Any, risk_manager: Any) -> None:
        super().__init__(strategy_id, params, exchange_manager, risk_manager)
        self.symbol: str = params.get("symbol", "BTC/USDT")
        self.timeframe: str = params.get("timeframe", "1m")
        self.spread_threshold: float = params.get("spread_threshold_pct", 0.1)
        self.profit_target: float = params.get("profit_target_pct", 0.15)
        self.max_hold_seconds: int = params.get("max_hold_seconds", 300)
        self.order_amount_usdt: float = params.get("order_amount_usdt", 20.0)
        self.exchange: str = params.get("exchange", "")

        self.position: Optional[str] = None
        self.entry_price: float = 0.0
        self.entry_time: float = 0.0

    def on_start(self) -> None:
        super().on_start()
        if not self.exchange:
            available = self.exchange_manager.available_exchanges
            if available:
                self.exchange = available[0]
            else:
                self.active = False
                return

    def evaluate(self) -> List[Dict[str, Any]]:
        if not self.active:
            return []

        signals: List[Dict[str, Any]] = []

        try:
            book = self.exchange_manager.get_orderbook(self.exchange, self.symbol, limit=5)
            ticker = self.exchange_manager.get_ticker(self.exchange, self.symbol)
        except Exception as exc:
            logger.error("Failed to get market data for scalping: %s", exc)
            return []

        spread_pct = book.get("spread_pct", 0)
        current_price = ticker.get("last", 0)

        if not current_price or current_price <= 0:
            return []

        if self.position == "long":
            profit_pct = ((current_price - self.entry_price) / self.entry_price) * 100
            hold_time = time.time() - self.entry_time

            if profit_pct >= self.profit_target:
                amount = self.order_amount_usdt / self.entry_price
                signals.append({
                    "symbol": self.symbol,
                    "side": "sell",
                    "amount": round(amount, 8),
                    "price": None,
                    "order_type": "market",
                    "exchange": self.exchange,
                    "reason": f"Scalp take-profit: +{profit_pct:.3f}% in {hold_time:.0f}s",
                })

            elif profit_pct < -self.profit_target:
                amount = self.order_amount_usdt / self.entry_price
                signals.append({
                    "symbol": self.symbol,
                    "side": "sell",
                    "amount": round(amount, 8),
                    "price": None,
                    "order_type": "market",
                    "exchange": self.exchange,
                    "reason": f"Scalp stop-loss: {profit_pct:.3f}% in {hold_time:.0f}s",
                })

            elif hold_time > self.max_hold_seconds:
                amount = self.order_amount_usdt / self.entry_price
                signals.append({
                    "symbol": self.symbol,
                    "side": "sell",
                    "amount": round(amount, 8),
                    "price": None,
                    "order_type": "market",
                    "exchange": self.exchange,
                    "reason": f"Scalp timeout: {profit_pct:.3f}% after {hold_time:.0f}s",
                })

        else:
            if spread_pct and spread_pct <= self.spread_threshold:
                best_bid = book["bids"][0][0] if book.get("bids") else 0
                if best_bid > 0:
                    amount = self.order_amount_usdt / best_bid
                    signals.append({
                        "symbol": self.symbol,
                        "side": "buy",
                        "amount": round(amount, 8),
                        "price": best_bid,
                        "order_type": "limit",
                        "exchange": self.exchange,
                        "reason": f"Scalp entry: spread {spread_pct:.4f}% at bid {best_bid:.2f}",
                    })

        return signals

    def on_order_filled(self, order: Dict[str, Any]) -> None:
        side = order.get("side", "")
        price = order.get("price", 0)
        if side == "buy":
            self.position = "long"
            self.entry_price = price
            self.entry_time = time.time()
            self.stats["trades_executed"] += 1
        elif side == "sell":
            if self.entry_price > 0:
                pnl = ((price - self.entry_price) / self.entry_price) * 100
                self.stats["total_pnl"] += pnl
            self.position = None
            self.entry_price = 0.0
            self.entry_time = 0.0
            self.stats["trades_executed"] += 1
```

### scripts/strategies/swing_trading.py

```python
"""
Swing Trading Strategy.

Identifies medium-term price swings using Bollinger Bands, MACD, and
volume analysis. Holds positions for 2-14 days, entering at support
levels and exiting at resistance with trailing stops.

Parameters
----------
symbol : str
    Trading pair.
timeframe : str
    Candlestick timeframe: "4h" or "1d".
bb_period : int
    Bollinger Bands period.
bb_std : float
    Bollinger Bands standard deviation multiplier.
macd_fast : int
    MACD fast EMA period.
macd_slow : int
    MACD slow EMA period.
macd_signal : int
    MACD signal line period.
order_amount_usdt : float
    USDT amount per trade.
max_hold_days : int
    Maximum hold duration in days.
exchange : str
    Exchange to trade on.
"""
from __future__ import annotations

import logging
import time
from typing import Any, Dict, List, Optional

import pandas as pd

from strategy_engine import BaseStrategy

logger = logging.getLogger("crypto-trader.strategy.swing")


def _bollinger_bands(series: pd.Series, period: int = 20, std_dev: float = 2.0):
    """Calculate Bollinger Bands (middle, upper, lower)."""
    middle = series.rolling(window=period).mean()
    std = series.rolling(window=period).std()
    upper = middle + (std * std_dev)
    lower = middle - (std * std_dev)
    return middle, upper, lower


def _macd(series: pd.Series, fast: int = 12, slow: int = 26, signal: int = 9):
    """Calculate MACD line, signal line, and histogram."""
    ema_fast = series.ewm(span=fast, adjust=False).mean()
    ema_slow = series.ewm(span=slow, adjust=False).mean()
    macd_line = ema_fast - ema_slow
    signal_line = macd_line.ewm(span=signal, adjust=False).mean()
    histogram = macd_line - signal_line
    return macd_line, signal_line, histogram


class SwingTradingStrategy(BaseStrategy):
    name = "swing_trading"
    display_name = "Swing Trading"

    def __init__(self, strategy_id: str, params: Dict[str, Any], exchange_manager: Any, risk_manager: Any) -> None:
        super().__init__(strategy_id, params, exchange_manager, risk_manager)
        self.symbol: str = params.get("symbol", "BTC/USDT")
        self.timeframe: str = params.get("timeframe", "1d")
        self.bb_period: int = params.get("bb_period", 20)
        self.bb_std: float = params.get("bb_std", 2.0)
        self.macd_fast: int = params.get("macd_fast", 12)
        self.macd_slow: int = params.get("macd_slow", 26)
        self.macd_signal: int = params.get("macd_signal", 9)
        self.order_amount_usdt: float = params.get("order_amount_usdt", 50.0)
        self.max_hold_days: int = params.get("max_hold_days", 14)
        self.exchange: str = params.get("exchange", "")

        self.position: Optional[str] = None
        self.entry_price: float = 0.0
        self.entry_time: float = 0.0
        self.highest_since_entry: float = 0.0

    def on_start(self) -> None:
        super().on_start()
        if not self.exchange:
            available = self.exchange_manager.available_exchanges
            if available:
                self.exchange = available[0]
            else:
                self.active = False
                return

    def evaluate(self) -> List[Dict[str, Any]]:
        if not self.active:
            return []

        candles_needed = max(self.bb_period, self.macd_slow) + 20

        try:
            ohlcv = self.exchange_manager.get_ohlcv(
                self.exchange, self.symbol, self.timeframe, limit=candles_needed * 2,
            )
        except Exception as exc:
            logger.error("Failed to fetch OHLCV for swing: %s", exc)
            return []

        if len(ohlcv) < candles_needed:
            return []

        df = pd.DataFrame(ohlcv, columns=["timestamp", "open", "high", "low", "close", "volume"])

        bb_mid, bb_upper, bb_lower = _bollinger_bands(df["close"], self.bb_period, self.bb_std)
        macd_line, signal_line, histogram = _macd(
            df["close"], self.macd_fast, self.macd_slow, self.macd_signal
        )

        df["bb_mid"] = bb_mid
        df["bb_upper"] = bb_upper
        df["bb_lower"] = bb_lower
        df["macd"] = macd_line
        df["macd_signal"] = signal_line
        df["macd_hist"] = histogram

        current = df.iloc[-1]
        previous = df.iloc[-2]
        price = current["close"]

        signals: List[Dict[str, Any]] = []
        amount = self.order_amount_usdt / price if price > 0 else 0

        if self.position == "long":
            hold_days = (time.time() - self.entry_time) / 86400
            if price > self.highest_since_entry:
                self.highest_since_entry = price

            if self.risk_manager.check_stop_loss(self.entry_price, price):
                signals.append(self._sell_signal(amount, price, "Stop-loss triggered"))
            elif self.risk_manager.check_trailing_stop(self.highest_since_entry, price):
                signals.append(self._sell_signal(amount, price, "Trailing stop triggered"))
            elif self.risk_manager.check_take_profit(self.entry_price, price):
                signals.append(self._sell_signal(amount, price, "Take-profit triggered"))
            elif price >= current["bb_upper"]:
                signals.append(self._sell_signal(amount, price, f"Price at upper BB ({current['bb_upper']:.2f})"))
            elif previous["macd_hist"] > 0 and current["macd_hist"] < 0:
                signals.append(self._sell_signal(amount, price, "MACD histogram crossed below zero"))
            elif hold_days > self.max_hold_days:
                signals.append(self._sell_signal(amount, price, f"Max hold time ({self.max_hold_days}d) reached"))

        else:
            near_lower_bb = price <= current["bb_lower"] * 1.02
            macd_bullish = previous["macd_hist"] < 0 and current["macd_hist"] > 0
            volume_surge = current["volume"] > df["volume"].rolling(20).mean().iloc[-1] * 1.5 if len(df) > 20 else False

            if near_lower_bb and macd_bullish:
                reason = (
                    f"Swing entry: price near lower BB ({current['bb_lower']:.2f}), "
                    f"MACD histogram turning positive"
                )
                if volume_surge:
                    reason += ", volume surge detected"
                signals.append({
                    "symbol": self.symbol,
                    "side": "buy",
                    "amount": round(amount, 8),
                    "price": None,
                    "order_type": "market",
                    "exchange": self.exchange,
                    "reason": reason,
                    "indicators": {
                        "bb_lower": round(current["bb_lower"], 2),
                        "bb_upper": round(current["bb_upper"], 2),
                        "macd_hist": round(current["macd_hist"], 4),
                    },
                })

        return signals

    def _sell_signal(self, amount: float, price: float, reason: str) -> Dict[str, Any]:
        pnl = ((price - self.entry_price) / self.entry_price * 100) if self.entry_price > 0 else 0
        return {
            "symbol": self.symbol,
            "side": "sell",
            "amount": round(amount, 8),
            "price": None,
            "order_type": "market",
            "exchange": self.exchange,
            "reason": f"{reason} (P&L: {pnl:+.2f}%)",
        }

    def on_order_filled(self, order: Dict[str, Any]) -> None:
        side = order.get("side", "")
        price = order.get("price", 0)
        if side == "buy":
            self.position = "long"
            self.entry_price = price
            self.entry_time = time.time()
            self.highest_since_entry = price
            self.stats["trades_executed"] += 1
        elif side == "sell":
            if self.entry_price > 0:
                pnl = ((price - self.entry_price) / self.entry_price) * 100
                self.stats["total_pnl"] += pnl
            self.position = None
            self.entry_price = 0.0
            self.entry_time = 0.0
            self.highest_since_entry = 0.0
            self.stats["trades_executed"] += 1
```

### scripts/strategies/trend_following.py

```python
"""
Trend Following Strategy.

Uses Exponential Moving Averages (EMA) and Relative Strength Index (RSI)
to detect trend direction and momentum. Enters positions when the short
EMA crosses above/below the long EMA, confirmed by RSI signals.

Parameters
----------
symbol : str
    Trading pair, e.g. "BTC/USDT".
timeframe : str
    Candlestick timeframe: "1h", "4h", "1d".
ema_short : int
    Short EMA period (e.g. 9).
ema_long : int
    Long EMA period (e.g. 21).
rsi_period : int
    RSI lookback period (e.g. 14).
rsi_overbought : float
    RSI overbought threshold (e.g. 70).
rsi_oversold : float
    RSI oversold threshold (e.g. 30).
order_amount_usdt : float
    USDT amount per trade.
exchange : str
    Exchange to trade on.
"""
from __future__ import annotations

import logging
from typing import Any, Dict, List, Optional

import pandas as pd

from strategy_engine import BaseStrategy

logger = logging.getLogger("crypto-trader.strategy.trend")


def _calculate_ema(series: pd.Series, period: int) -> pd.Series:
    """Calculate Exponential Moving Average."""
    return series.ewm(span=period, adjust=False).mean()


def _calculate_rsi(series: pd.Series, period: int = 14) -> pd.Series:
    """Calculate Relative Strength Index."""
    delta = series.diff()
    gain = delta.where(delta > 0, 0.0)
    loss = (-delta).where(delta < 0, 0.0)

    avg_gain = gain.ewm(com=period - 1, min_periods=period).mean()
    avg_loss = loss.ewm(com=period - 1, min_periods=period).mean()

    rs = avg_gain / avg_loss.replace(0, float("inf"))
    rsi = 100.0 - (100.0 / (1.0 + rs))
    return rsi


class TrendFollowingStrategy(BaseStrategy):
    name = "trend_following"
    display_name = "Trend Following"

    def __init__(self, strategy_id: str, params: Dict[str, Any], exchange_manager: Any, risk_manager: Any) -> None:
        super().__init__(strategy_id, params, exchange_manager, risk_manager)
        self.symbol: str = params.get("symbol", "BTC/USDT")
        self.timeframe: str = params.get("timeframe", "4h")
        self.ema_short_period: int = params.get("ema_short", 9)
        self.ema_long_period: int = params.get("ema_long", 21)
        self.rsi_period: int = params.get("rsi_period", 14)
        self.rsi_overbought: float = params.get("rsi_overbought", 70)
        self.rsi_oversold: float = params.get("rsi_oversold", 30)
        self.order_amount_usdt: float = params.get("order_amount_usdt", 25.0)
        self.exchange: str = params.get("exchange", "")

        self.position: Optional[str] = None
        self.entry_price: float = 0.0
        self.highest_since_entry: float = 0.0
        self.last_signal: Optional[str] = None

    def on_start(self) -> None:
        super().on_start()
        if not self.exchange:
            available = self.exchange_manager.available_exchanges
            if available:
                self.exchange = available[0]
            else:
                logger.error("No exchanges available.")
                self.active = False
                return

        candles_needed = max(self.ema_long_period, self.rsi_period) + 10
        logger.info(
            "Trend following started: %s %s on %s, EMA(%d/%d), RSI(%d), need %d candles",
            self.symbol, self.timeframe, self.exchange,
            self.ema_short_period, self.ema_long_period, self.rsi_period,
            candles_needed,
        )

    def evaluate(self) -> List[Dict[str, Any]]:
        """Fetch OHLCV data, compute indicators, and generate signals."""
        if not self.active:
            return []

        candles_needed = max(self.ema_long_period, self.rsi_period) + 10

        try:
            ohlcv = self.exchange_manager.get_ohlcv(
                self.exchange, self.symbol, self.timeframe, limit=candles_needed * 2,
            )
        except Exception as exc:
            logger.error("Failed to fetch OHLCV for %s: %s", self.symbol, exc)
            return []

        if len(ohlcv) < candles_needed:
            logger.warning("Not enough candles (%d < %d) for %s", len(ohlcv), candles_needed, self.symbol)
            return []

        df = pd.DataFrame(ohlcv, columns=["timestamp", "open", "high", "low", "close", "volume"])
        df["ema_short"] = _calculate_ema(df["close"], self.ema_short_period)
        df["ema_long"] = _calculate_ema(df["close"], self.ema_long_period)
        df["rsi"] = _calculate_rsi(df["close"], self.rsi_period)

        current = df.iloc[-1]
        previous = df.iloc[-2]

        current_price = current["close"]
        ema_short = current["ema_short"]
        ema_long = current["ema_long"]
        rsi = current["rsi"]

        prev_ema_short = previous["ema_short"]
        prev_ema_long = previous["ema_long"]

        bullish_cross = prev_ema_short <= prev_ema_long and ema_short > ema_long
        bearish_cross = prev_ema_short >= prev_ema_long and ema_short < ema_long

        signals: List[Dict[str, Any]] = []
        amount = self.order_amount_usdt / current_price if current_price > 0 else 0

        if bullish_cross and rsi < self.rsi_overbought:
            if self.position != "long":
                signals.append({
                    "symbol": self.symbol,
                    "side": "buy",
                    "amount": round(amount, 8),
                    "price": None,
                    "order_type": "market",
                    "exchange": self.exchange,
                    "reason": (
                        f"Bullish EMA cross: EMA({self.ema_short_period})={ema_short:.2f} > "
                        f"EMA({self.ema_long_period})={ema_long:.2f}, RSI={rsi:.1f}"
                    ),
                    "indicators": {
                        "ema_short": round(ema_short, 2),
                        "ema_long": round(ema_long, 2),
                        "rsi": round(rsi, 1),
                        "signal": "bullish_cross",
                    },
                })
                self.last_signal = "buy"

        elif bearish_cross or (self.position == "long" and rsi > self.rsi_overbought):
            if self.position == "long":
                reason_parts = []
                if bearish_cross:
                    reason_parts.append(
                        f"Bearish EMA cross: EMA({self.ema_short_period})={ema_short:.2f} < "
                        f"EMA({self.ema_long_period})={ema_long:.2f}"
                    )
                if rsi > self.rsi_overbought:
                    reason_parts.append(f"RSI overbought: {rsi:.1f} > {self.rsi_overbought}")

                signals.append({
                    "symbol": self.symbol,
                    "side": "sell",
                    "amount": round(amount, 8),
                    "price": None,
                    "order_type": "market",
                    "exchange": self.exchange,
                    "reason": "; ".join(reason_parts),
                    "indicators": {
                        "ema_short": round(ema_short, 2),
                        "ema_long": round(ema_long, 2),
                        "rsi": round(rsi, 1),
                        "signal": "bearish_cross" if bearish_cross else "rsi_overbought",
                    },
                })
                self.last_signal = "sell"

        if self.position == "long" and current_price > self.highest_since_entry:
            self.highest_since_entry = current_price

        if self.position == "long":
            if self.risk_manager.check_stop_loss(self.entry_price, current_price):
                signals.append({
                    "symbol": self.symbol,
                    "side": "sell",
                    "amount": round(amount, 8),
                    "price": None,
                    "order_type": "market",
                    "exchange": self.exchange,
                    "reason": f"Stop-loss triggered: entry={self.entry_price:.2f}, current={current_price:.2f}",
                })
            elif self.risk_manager.check_trailing_stop(self.highest_since_entry, current_price):
                signals.append({
                    "symbol": self.symbol,
                    "side": "sell",
                    "amount": round(amount, 8),
                    "price": None,
                    "order_type": "market",
                    "exchange": self.exchange,
                    "reason": (
                        f"Trailing stop triggered: highest={self.highest_since_entry:.2f}, "
                        f"current={current_price:.2f}"
                    ),
                })
            elif self.risk_manager.check_take_profit(self.entry_price, current_price):
                signals.append({
                    "symbol": self.symbol,
                    "side": "sell",
                    "amount": round(amount, 8),
                    "price": None,
                    "order_type": "market",
                    "exchange": self.exchange,
                    "reason": f"Take-profit triggered: entry={self.entry_price:.2f}, current={current_price:.2f}",
                })

        return signals

    def on_order_filled(self, order: Dict[str, Any]) -> None:
        """Update position tracking after an order fills."""
        side = order.get("side", "")
        price = order.get("price", 0)

        if side == "buy":
            self.position = "long"
            self.entry_price = price
            self.highest_since_entry = price
            self.stats["trades_executed"] += 1
        elif side == "sell":
            if self.entry_price > 0:
                pnl = ((price - self.entry_price) / self.entry_price) * 100
                self.stats["total_pnl"] += pnl
            self.position = None
            self.entry_price = 0.0
            self.highest_since_entry = 0.0
            self.stats["trades_executed"] += 1

    def to_dict(self) -> Dict[str, Any]:
        base = super().to_dict()
        base.update({
            "position": self.position,
            "entry_price": self.entry_price,
            "highest_since_entry": self.highest_since_entry,
            "last_signal": self.last_signal,
            "timeframe": self.timeframe,
        })
        return base
```

### scripts/strategy_engine.py

```python
"""
Strategy Engine -- manages the lifecycle of trading strategies.

Handles starting, stopping, listing, and status reporting for all
registered strategies. Each strategy runs as a managed object with
its own configuration and state.
"""
from __future__ import annotations

import json
import logging
import os
import threading
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional, Type

import yaml

logger = logging.getLogger("crypto-trader.engine")

_SCRIPTS_DIR = Path(__file__).resolve().parent
_PROJECT_ROOT = _SCRIPTS_DIR.parent
_CONFIG_DIR = _PROJECT_ROOT / "config"
_DATA_DIR = _PROJECT_ROOT / "data"
_STATE_PATH = Path(os.environ.get(
    "CRYPTO_STRATEGY_STATE_PATH",
    str(Path.home() / ".openclaw" / ".crypto-trader-strategies.json"),
))


class BaseStrategy:
    """Base class for all trading strategies.

    Subclasses must implement:
    - evaluate(): check conditions and optionally return trade signals
    - on_start(): called when strategy is activated
    - on_stop(): called when strategy is deactivated
    """

    name: str = "base"
    display_name: str = "Base Strategy"

    def __init__(
        self,
        strategy_id: str,
        params: Dict[str, Any],
        exchange_manager: Any,
        risk_manager: Any,
    ) -> None:
        self.strategy_id = strategy_id
        self.params = params
        self.exchange_manager = exchange_manager
        self.risk_manager = risk_manager
        self.active = False
        self.created_at = datetime.now(timezone.utc).isoformat()
        self.last_run: Optional[str] = None
        self.stats: Dict[str, Any] = {
            "trades_executed": 0,
            "total_pnl": 0.0,
            "signals_generated": 0,
        }

    def on_start(self) -> None:
        """Called when the strategy is activated."""
        self.active = True
        logger.info("Strategy %s (%s) started.", self.display_name, self.strategy_id)

    def on_stop(self) -> None:
        """Called when the strategy is deactivated."""
        self.active = False
        logger.info("Strategy %s (%s) stopped.", self.display_name, self.strategy_id)

    def evaluate(self) -> List[Dict[str, Any]]:
        """Evaluate market conditions and return trade signals.

        Returns a list of signal dicts:
        [{"symbol": ..., "side": "buy"/"sell", "amount": ..., "price": ..., "reason": ...}]
        """
        raise NotImplementedError

    def to_dict(self) -> Dict[str, Any]:
        """Serialize strategy state for persistence."""
        return {
            "strategy_id": self.strategy_id,
            "name": self.name,
            "display_name": self.display_name,
            "params": self.params,
            "active": self.active,
            "created_at": self.created_at,
            "last_run": self.last_run,
            "stats": self.stats,
        }


class StrategyEngine:
    """Manages the lifecycle of trading strategies."""

    def __init__(self, exchange_manager: Any, risk_manager: Any) -> None:
        self.exchange_manager = exchange_manager
        self.risk_manager = risk_manager
        self._strategies: Dict[str, BaseStrategy] = {}
        self._registry: Dict[str, Type[BaseStrategy]] = {}
        self._config = self._load_config()
        self._lock = threading.Lock()

    @staticmethod
    def _load_config() -> Dict[str, Any]:
        path = _CONFIG_DIR / "strategies.yaml"
        if not path.exists():
            return {}
        with open(path, "r", encoding="utf-8") as fh:
            return yaml.safe_load(fh) or {}

    # ------------------------------------------------------------------
    # Registry
    # ------------------------------------------------------------------

    def register_strategy(self, strategy_class: Type[BaseStrategy]) -> None:
        """Register a strategy class for use."""
        self._registry[strategy_class.name] = strategy_class
        logger.info("Registered strategy: %s", strategy_class.name)

    def get_available_strategies(self) -> List[str]:
        """Return names of all registered strategies."""
        return list(self._registry.keys())

    # ------------------------------------------------------------------
    # Lifecycle
    # ------------------------------------------------------------------

    def start_strategy(
        self,
        strategy_name: str,
        params: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        """Create and start a new strategy instance."""
        with self._lock:
            strategy_class = self._registry.get(strategy_name)
            if strategy_class is None:
                available = ", ".join(self._registry.keys()) or "none"
                return {
                    "status": "error",
                    "message": f"Unknown strategy '{strategy_name}'. Available: {available}",
                }

            strat_config = self._config.get(strategy_name, {})
            if not strat_config.get("enabled", True):
                return {
                    "status": "error",
                    "message": f"Strategy '{strategy_name}' is disabled in config.",
                }

            merged_params = {**strat_config.get("default_params", {})}
            if params:
                merged_params.update(params)

            strategy_id = f"{strategy_name}_{uuid.uuid4().hex[:8]}"

            strategy = strategy_class(
                strategy_id=strategy_id,
                params=merged_params,
                exchange_manager=self.exchange_manager,
                risk_manager=self.risk_manager,
            )
            strategy.on_start()
            self._strategies[strategy_id] = strategy
            self._save_state()

            return {
                "status": "ok",
                "strategy_id": strategy_id,
                "strategy_name": strategy_name,
                "params": merged_params,
                "message": f"Strategy '{strategy_name}' started with ID {strategy_id}.",
            }

    def stop_strategy(self, strategy_id: str) -> Dict[str, Any]:
        """Stop a running strategy."""
        with self._lock:
            strategy = self._strategies.get(strategy_id)
            if strategy is None:
                return {
                    "status": "error",
                    "message": f"Strategy '{strategy_id}' not found.",
                }
            strategy.on_stop()
            del self._strategies[strategy_id]
            self._save_state()
            return {
                "status": "ok",
                "strategy_id": strategy_id,
                "message": f"Strategy '{strategy_id}' stopped.",
            }

    def stop_all(self) -> List[Dict[str, Any]]:
        """Stop all running strategies."""
        results = []
        with self._lock:
            for sid in list(self._strategies.keys()):
                self._strategies[sid].on_stop()
                results.append({"strategy_id": sid, "status": "stopped"})
            self._strategies.clear()
            self._save_state()
        return results

    # ------------------------------------------------------------------
    # Evaluation
    # ------------------------------------------------------------------

    def evaluate_all(self) -> List[Dict[str, Any]]:
        """Run evaluate() on all active strategies and collect signals."""
        all_signals = []
        for sid, strategy in list(self._strategies.items()):
            if not strategy.active:
                continue
            try:
                signals = strategy.evaluate()
                strategy.last_run = datetime.now(timezone.utc).isoformat()
                strategy.stats["signals_generated"] += len(signals)
                for signal in signals:
                    signal["strategy_id"] = sid
                    signal["strategy_name"] = strategy.name
                all_signals.extend(signals)
            except Exception as exc:
                logger.error("Strategy %s evaluate error: %s", sid, exc)
        return all_signals

    # ------------------------------------------------------------------
    # Status / Listing
    # ------------------------------------------------------------------

    def list_strategies(self) -> List[Dict[str, Any]]:
        """Return status of all strategy instances."""
        return [s.to_dict() for s in self._strategies.values()]

    def get_strategy(self, strategy_id: str) -> Optional[Dict[str, Any]]:
        """Return status of a specific strategy."""
        strategy = self._strategies.get(strategy_id)
        return strategy.to_dict() if strategy else None

    # ------------------------------------------------------------------
    # Persistence
    # ------------------------------------------------------------------

    def _save_state(self) -> None:
        """Save current strategy state to disk."""
        state = {
            "strategies": {
                sid: s.to_dict() for sid, s in self._strategies.items()
            },
            "updated_at": datetime.now(timezone.utc).isoformat(),
        }
        _STATE_PATH.parent.mkdir(parents=True, exist_ok=True)
        with open(_STATE_PATH, "w", encoding="utf-8") as fh:
            json.dump(state, fh, indent=2, default=str)
```

### tests/__init__.py

```python
```

### tests/test_cache.py

```python
"""Tests for the TTL Cache module."""
from __future__ import annotations

import sys
import time
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

from cache import TTLCache


class TestTTLCache:
    def test_set_and_get(self):
        cache = TTLCache(default_ttl=10.0)
        cache.set("key1", "value1")
        assert cache.get("key1") == "value1"

    def test_get_missing_key(self):
        cache = TTLCache()
        assert cache.get("nonexistent") is None

    def test_expiry(self):
        cache = TTLCache(default_ttl=0.1)
        cache.set("key1", "value1")
        assert cache.get("key1") == "value1"
        time.sleep(0.15)
        assert cache.get("key1") is None

    def test_custom_ttl(self):
        cache = TTLCache(default_ttl=10.0)
        cache.set("short", "val", ttl=0.1)
        cache.set("long", "val", ttl=10.0)
        time.sleep(0.15)
        assert cache.get("short") is None
        assert cache.get("long") == "val"

    def test_invalidate(self):
        cache = TTLCache()
        cache.set("key1", "val1")
        cache.invalidate("key1")
        assert cache.get("key1") is None

    def test_clear(self):
        cache = TTLCache()
        cache.set("a", 1)
        cache.set("b", 2)
        cache.clear()
        assert cache.get("a") is None
        assert cache.get("b") is None

    def test_prune(self):
        cache = TTLCache(default_ttl=0.1)
        cache.set("a", 1)
        cache.set("b", 2)
        time.sleep(0.15)
        removed = cache.prune()
        assert removed == 2
```

### tests/test_risk_manager.py

```python
"""Tests for the Risk Manager module."""
from __future__ import annotations

import json
import os
import sys
import tempfile
from pathlib import Path
from unittest.mock import patch

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

from risk_manager import RiskManager, RiskLimitExceeded


@pytest.fixture
def risk_config(tmp_path):
    """Create a temporary risk config file."""
    config = {
        "global_limits": {
            "max_position_size_pct": 25.0,
            "max_daily_loss_eur": 50.0,
            "max_drawdown_pct": 15.0,
            "max_order_size_eur": 100.0,
            "max_open_orders": 50,
            "min_cash_reserve_pct": 10.0,
            "emergency_stop_loss_pct": 20.0,
        },
        "strategy_overrides": {
            "grid_trading": {
                "max_order_size_eur": 50.0,
                "max_open_orders": 20,
            },
        },
        "stop_loss": {
            "enabled": True,
            "default_pct": 5.0,
            "trailing_enabled": True,
            "trailing_pct": 3.0,
        },
        "take_profit": {
            "enabled": True,
            "default_pct": 10.0,
            "partial_exit_enabled": True,
            "partial_exit_pct": 50.0,
            "partial_exit_trigger_pct": 5.0,
        },
    }
    config_path = tmp_path / "risk_limits.yaml"
    import yaml
    with open(config_path, "w") as f:
        yaml.dump(config, f)
    return str(config_path)


@pytest.fixture
def risk_manager(risk_config, tmp_path):
    """Create a RiskManager with temporary state."""
    state_path = str(tmp_path / "risk-state.json")
    with patch.dict(os.environ, {"CRYPTO_RISK_STATE_PATH": state_path}):
        return RiskManager(config_path=risk_config)


class TestValidateOrder:
    def test_valid_order_passes(self, risk_manager):
        risk_manager.validate_order(
            strategy="grid_trading",
            exchange="binance",
            symbol="BTC/USDT",
            side="buy",
            amount=0.001,
            price=40000,
            portfolio_value_eur=1000,
            open_order_count=0,
        )

    def test_max_order_size_global(self, risk_manager):
        with pytest.raises(RiskLimitExceeded, match="max_order_size"):
            risk_manager.validate_order(
                strategy="dca",
                exchange="binance",
                symbol="BTC/USDT",
                side="buy",
                amount=1.0,
                price=200,
                portfolio_value_eur=10000,
                open_order_count=0,
            )

    def test_max_order_size_strategy_override(self, risk_manager):
        with pytest.raises(RiskLimitExceeded, match="max_order_size"):
            risk_manager.validate_order(
                strategy="grid_trading",
                exchange="binance",
                symbol="BTC/USDT",
                side="buy",
                amount=1.0,
                price=60,
                portfolio_value_eur=10000,
                open_order_count=0,
            )

    def test_max_open_orders(self, risk_manager):
        with pytest.raises(RiskLimitExceeded, match="max_open_orders"):
            risk_manager.validate_order(
                strategy="grid_trading",
                exchange="binance",
                symbol="BTC/USDT",
                side="buy",
                amount=0.001,
                price=40,
                portfolio_value_eur=1000,
                open_order_count=20,
            )

    def test_max_position_size(self, risk_manager):
        with pytest.raises(RiskLimitExceeded, match="max_position_size"):
            risk_manager.validate_order(
                strategy=None,
                exchange="binance",
                symbol="BTC/USDT",
                side="buy",
                amount=1.0,
                price=30,
                portfolio_value_eur=100,
                open_order_count=0,
            )

    def test_kill_switch_blocks_orders(self, risk_manager):
        risk_manager.activate_kill_switch("test")
        with pytest.raises(RiskLimitExceeded, match="kill_switch"):
            risk_manager.validate_order(
                strategy=None,
                exchange="binance",
                symbol="BTC/USDT",
                side="buy",
                amount=0.001,
                price=40,
                portfolio_value_eur=1000,
                open_order_count=0,
            )


class TestStopLoss:
    def test_stop_loss_triggers(self, risk_manager):
        assert risk_manager.check_stop_loss(entry_price=100, current_price=94) is True

    def test_stop_loss_does_not_trigger(self, risk_manager):
        assert risk_manager.check_stop_loss(entry_price=100, current_price=97) is False

    def test_trailing_stop_triggers(self, risk_manager):
        assert risk_manager.check_trailing_stop(highest_price=110, current_price=106) is True

    def test_trailing_stop_does_not_trigger(self, risk_manager):
        assert risk_manager.check_trailing_stop(highest_price=110, current_price=108) is False


class TestTakeProfit:
    def test_take_profit_triggers(self, risk_manager):
        assert risk_manager.check_take_profit(entry_price=100, current_price=111) is True

    def test_take_profit_does_not_trigger(self, risk_manager):
        assert risk_manager.check_take_profit(entry_price=100, current_price=108) is False

    def test_partial_take_profit(self, risk_manager):
        fraction = risk_manager.check_partial_take_profit(entry_price=100, current_price=106)
        assert fraction == 0.5


class TestKillSwitch:
    def test_activate_and_deactivate(self, risk_manager):
        assert risk_manager.is_killed is False
        risk_manager.activate_kill_switch("test")
        assert risk_manager.is_killed is True
        risk_manager.deactivate_kill_switch()
        assert risk_manager.is_killed is False


class TestStatus:
    def test_get_status_returns_dict(self, risk_manager):
        status = risk_manager.get_status()
        assert "daily_pnl_eur" in status
        assert "drawdown_pct" in status
        assert "kill_switch_active" in status
        assert "limits" in status


class TestRecordTrade:
    def test_record_trade_updates_pnl(self, risk_manager):
        risk_manager.record_trade({
            "symbol": "BTC/USDT",
            "side": "sell",
            "amount": 0.01,
            "price": 50000,
            "realized_pnl_eur": 15.0,
        })
        status = risk_manager.get_status()
        assert status["daily_pnl_eur"] == 15.0
        assert status["trades_today_count"] == 1
```

### tests/test_strategy_engine.py

```python
"""Tests for the Strategy Engine module."""
from __future__ import annotations

import os
import sys
from pathlib import Path
from unittest.mock import MagicMock, patch

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

from strategy_engine import BaseStrategy, StrategyEngine


class MockStrategy(BaseStrategy):
    name = "mock"
    display_name = "Mock Strategy"

    def evaluate(self):
        return [{"symbol": "BTC/USDT", "side": "buy", "amount": 0.001, "reason": "test"}]


class TestStrategyEngine:
    @pytest.fixture
    def engine(self, tmp_path):
        state_path = str(tmp_path / "strategies.json")
        with patch.dict(os.environ, {"CRYPTO_STRATEGY_STATE_PATH": state_path}):
            exchange_mgr = MagicMock()
            exchange_mgr.available_exchanges = ["binance"]
            risk_mgr = MagicMock()
            engine = StrategyEngine(exchange_mgr, risk_mgr)
            engine.register_strategy(MockStrategy)
            return engine

    def test_register_strategy(self, engine):
        assert "mock" in engine.get_available_strategies()

    def test_start_strategy(self, engine):
        result = engine.start_strategy("mock", {"symbol": "ETH/USDT"})
        assert result["status"] == "ok"
        assert result["strategy_name"] == "mock"
        assert "strategy_id" in result

    def test_start_unknown_strategy(self, engine):
        result = engine.start_strategy("nonexistent")
        assert result["status"] == "error"

    def test_stop_strategy(self, engine):
        start = engine.start_strategy("mock")
        sid = start["strategy_id"]
        stop = engine.stop_strategy(sid)
        assert stop["status"] == "ok"

    def test_stop_nonexistent_strategy(self, engine):
        result = engine.stop_strategy("fake_id")
        assert result["status"] == "error"

    def test_list_strategies(self, engine):
        engine.start_strategy("mock")
        strategies = engine.list_strategies()
        assert len(strategies) == 1
        assert strategies[0]["name"] == "mock"

    def test_evaluate_all(self, engine):
        engine.start_strategy("mock")
        signals = engine.evaluate_all()
        assert len(signals) >= 1
        assert signals[0]["symbol"] == "BTC/USDT"

    def test_stop_all(self, engine):
        engine.start_strategy("mock")
        engine.start_strategy("mock")
        results = engine.stop_all()
        assert len(results) == 2
        assert engine.list_strategies() == []
```

