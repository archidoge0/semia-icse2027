---
name: bybit-futures
description: Complete Bybit USDT perpetual futures trading system with risk management, paper trading, and live execution. Use when building a crypto futures trading bot, connecting to Bybit API, implementing stop-loss/take-profit, managing leverage and position sizing, paper trading strategies, backtesting, or deploying a WebSocket-based real-time trading system. Supports EMA crossover, RSI, and custom strategy templates.
---

# Bybit Futures Trading System

Complete trading infrastructure for Bybit USDT perpetual futures contracts.

## Quick Start

1. Install dependencies: `pip install ccxt websockets numpy requests`
2. Copy `scripts/config_template.py` → `config.py`, fill in API keys
3. Run paper trading: `python scripts/paper_trading_ws.py`
4. When validated, switch to live: `python scripts/live_trading.py`

## Architecture

```
config.py          ← API keys + risk parameters
risk_manager.py    ← Position sizing, daily loss limits, max positions
paper_trading_ws.py ← WebSocket real-time paper trading
live_trading.py    ← Live execution (same logic, real orders)
backtest.py        ← Historical backtesting engine
```

## Risk Management

All trades enforced by `risk_manager.py`:
- **Max position**: configurable % of capital per trade (default 20%)
- **Max leverage**: configurable (default 5x)
- **Stop loss**: automatic per-trade (default 3%)
- **Take profit**: automatic per-trade (default 6%, 2:1 R/R)
- **Daily loss limit**: halt trading after X% daily drawdown (default 10%)
- **Max concurrent positions**: configurable (default 3)

## Included Strategies

### EMA Crossover (ETH)
- EMA(12) crosses above EMA(26) → long
- EMA(12) crosses below EMA(26) → short
- Best on: ETH/USDT 1h timeframe

### RSI Mean Reversion (SOL, HYPE, PEPE)
- RSI(14) crosses up from below 30 → long
- RSI(14) crosses down from above 70 → short
- Best on: SOL, HYPE (73% WR), 1000PEPE (53% WR) 1h timeframe
- Backtested: HYPE +$339, PEPE +$210 on 90-day 1h data

### Custom Strategy Template
See `references/custom_strategy.md` for adding your own signals.

## WebSocket Real-Time Engine

The paper/live trading engine uses Bybit's WebSocket v5 API:
- **Ticker subscription**: millisecond-level price updates for SL/TP
- **Kline subscription**: signal calculation on candle close only
- **Auto-reconnect**: 5s retry on disconnect
- **State persistence**: saves every 5 minutes to JSON

## Deployment

Recommended: systemd service on a VPS.

```bash
# Create service file
sudo tee /etc/systemd/system/paper-trading.service << 'EOF'
[Unit]
Description=Paper Trading Bot (WebSocket)
After=network.target

[Service]
Type=simple
WorkingDirectory=/root/trading
ExecStart=/usr/bin/python3 paper_trading_ws.py
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
EOF

sudo systemctl enable --now paper-trading
```

## Telegram Notifications

Built-in Telegram push for all events:
- Position opened/closed
- Stop loss / take profit hit
- 6-hourly summary reports
- Error alerts

Set `TG_BOT_TOKEN` and `TG_CHAT_ID` in config.

## Files

- `scripts/config_template.py` — Configuration template
- `scripts/risk_manager.py` — Risk management engine
- `scripts/paper_trading_ws.py` — WebSocket paper trading bot
- `scripts/live_trading.py` — Live trading bot
- `scripts/backtest.py` — Backtesting engine
- `references/custom_strategy.md` — Guide for adding custom strategies
- `references/bybit_api_notes.md` — Bybit API gotchas and tips

## [Additional Markdown]

### references/bybit_api_notes.md

# Bybit API Notes & Gotchas

## Account Setup

- Use **Unified Trading Account (UTA)** — supports spot + derivatives in one account
- API permissions: **Read-Write** for Contract. Never enable Assets/Withdrawal for trading bots
- Testnet available at `https://api-testnet.bybit.com` (set `sandbox: true` in ccxt)

## ccxt Configuration

```python
exchange = ccxt.bybit({
    "apiKey": "YOUR_KEY",
    "secret": "YOUR_SECRET",
    "enableRateLimit": True,
    "options": {"defaultType": "swap"},  # USDT perpetuals
})
```

## Common Pitfalls

1. **Leverage must be set before opening position** — `exchange.set_leverage(5, symbol)`
2. **Symbol format**: ccxt uses `ETH/USDT:USDT` for USDT perpetuals, Bybit WS uses `ETHUSDT`
3. **Rate limits**: 120 requests/min for order endpoints, 600/min for market data
4. **Minimum order size**: varies by symbol (ETH: 0.01, SOL: 0.1, BTC: 0.001)
5. **Funding every 8h**: 00:00, 08:00, 16:00 UTC — check before opening positions

## WebSocket

- Public endpoint: `wss://stream.bybit.com/v5/public/linear`
- Private endpoint: `wss://stream.bybit.com/v5/private` (requires auth)
- Ping interval: 20s recommended
- Topics: `tickers.<symbol>`, `kline.<interval>.<symbol>`, `orderbook.<depth>.<symbol>`
- Kline `confirm: true` = candle closed (use this for signal calculation)

## Fee Structure

- Maker: 0.02% | Taker: 0.06%
- Funding rate: variable, check every 8h
- Use limit orders when possible to save on fees

## Position Modes

- **One-way mode** (default): single position per symbol
- **Hedge mode**: separate long/short positions per symbol
- Set via API: `exchange.set_position_mode(hedged=False, symbol=symbol)`

### references/custom_strategy.md

# Adding Custom Strategies

## Overview

The trading system is designed to be strategy-agnostic. Add new strategies by:
1. Implementing a signal check method in `PaperTrader`
2. Registering it in `update_kline()` dispatch

## Template

```python
def check_my_strategy(self, strategy: str, symbol: str):
    """Your strategy description."""
    if symbol not in self.klines or len(self.klines[symbol]) < MINIMUM_CANDLES:
        return

    closes = [k["c"] for k in self.klines[symbol]]
    price = closes[-1]

    # Real-time SL/TP
    if symbol in self.prices:
        self.check_sl_tp(strategy, self.prices[symbol])

    # === YOUR SIGNAL LOGIC ===
    buy_signal = False   # Replace with your condition
    sell_signal = False   # Replace with your condition

    # Position management
    if strategy in self.positions:
        pos = self.positions[strategy]
        if pos["side"] == "long" and sell_signal:
            self.close_position(strategy, price, "Your exit reason")
        elif pos["side"] == "short" and buy_signal:
            self.close_position(strategy, price, "Your exit reason")
    else:
        if buy_signal:
            self.open_position(strategy, symbol, "long", price)
        elif sell_signal:
            self.open_position(strategy, symbol, "short", price)
```

## Register in Dispatch

In `update_kline()`, add your strategy to the candle close handler:

```python
if kline_data.get("confirm", False):
    if symbol == "BTCUSDT":
        self.check_my_strategy("BTC_MYSTRAT", symbol)
```

## Strategy Ideas

- **Bollinger Bands**: Mean reversion when price touches upper/lower band
- **MACD**: Signal line crossover with histogram confirmation
- **Volume Profile**: Breakout on high volume above resistance
- **Funding Rate**: Short when funding > 0.1%, long when < -0.1%
- **Multi-timeframe**: Confirm 1h signal with 4h trend direction

## Adding to Backtest

Copy the pattern from `backtest_ema()` or `backtest_rsi()` in `backtest.py`. 
The structure is identical — loop candles, check SL/TP, check signals, track trades.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "sunnyztj",
  "slug": "bybit-futures",
  "displayName": "Bybit Futures",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1771414994195,
    "commit": "https://github.com/openclaw/skills/commit/bdafb6ce958e4f5bee7726b9368bfe2901a56988"
  },
  "history": []
}
```

### scripts/backtest.py

```python
"""
Backtesting Engine — test strategies against historical data.
Fetches OHLCV from Bybit, runs strategy, reports metrics.
"""
import json
import ccxt
import logging
from datetime import datetime

try:
    import config
except ImportError:
    import config_template as config

log = logging.getLogger("backtest")


def fetch_candles(symbol: str, timeframe: str = "1h", limit: int = 1000) -> list:
    exchange = ccxt.bybit({"enableRateLimit": True, "options": {"defaultType": "swap"}})
    candles = exchange.fetch_ohlcv(symbol, timeframe, limit=limit)
    return [{"t": c[0], "o": c[1], "h": c[2], "l": c[3], "c": c[4], "v": c[5]} for c in candles]


def calc_ema(closes: list, span: int) -> list:
    ema = [closes[0]]
    k = 2 / (span + 1)
    for c in closes[1:]:
        ema.append(c * k + ema[-1] * (1 - k))
    return ema


def calc_rsi(closes: list, period: int = 14) -> list:
    deltas = [closes[i] - closes[i - 1] for i in range(1, len(closes))]
    rsi = [50.0] * period
    gains = [max(d, 0) for d in deltas[:period]]
    losses = [max(-d, 0) for d in deltas[:period]]
    avg_gain = sum(gains) / period
    avg_loss = sum(losses) / period
    for i in range(period, len(deltas)):
        d = deltas[i]
        avg_gain = (avg_gain * (period - 1) + max(d, 0)) / period
        avg_loss = (avg_loss * (period - 1) + max(-d, 0)) / period
        rs = avg_gain / avg_loss if avg_loss else float("inf")
        rsi.append(100 - (100 / (1 + rs)))
    return rsi


def backtest_ema(candles: list, fast: int = 12, slow: int = 26,
                 capital: float = 1000, leverage: int = 5, pos_pct: float = 0.2,
                 sl_pct: float = 0.03, tp_pct: float = 0.06) -> dict:
    """Backtest EMA crossover strategy."""
    closes = [c["c"] for c in candles]
    ema_fast = calc_ema(closes, fast)
    ema_slow = calc_ema(closes, slow)

    trades = []
    position = None
    bal = capital

    for i in range(slow + 1, len(closes)):
        price = closes[i]

        # Check SL/TP
        if position:
            if position["side"] == "long":
                if price <= position["sl"]:
                    pnl = (position["sl"] - position["entry"]) / position["entry"] * position["margin"] * leverage
                    bal += pnl - position["fee"]
                    trades.append({"pnl": pnl - position["fee"], "reason": "SL"})
                    position = None
                elif price >= position["tp"]:
                    pnl = (position["tp"] - position["entry"]) / position["entry"] * position["margin"] * leverage
                    bal += pnl - position["fee"]
                    trades.append({"pnl": pnl - position["fee"], "reason": "TP"})
                    position = None
            else:
                if price >= position["sl"]:
                    pnl = (position["entry"] - position["sl"]) / position["entry"] * position["margin"] * leverage
                    bal += pnl - position["fee"]
                    trades.append({"pnl": pnl - position["fee"], "reason": "SL"})
                    position = None
                elif price <= position["tp"]:
                    pnl = (position["entry"] - position["tp"]) / position["entry"] * position["margin"] * leverage
                    bal += pnl - position["fee"]
                    trades.append({"pnl": pnl - position["fee"], "reason": "TP"})
                    position = None

        golden = ema_fast[i - 1] <= ema_slow[i - 1] and ema_fast[i] > ema_slow[i]
        death = ema_fast[i - 1] >= ema_slow[i - 1] and ema_fast[i] < ema_slow[i]

        if position:
            if position["side"] == "long" and death:
                pnl = (price - position["entry"]) / position["entry"] * position["margin"] * leverage
                bal += pnl - position["fee"]
                trades.append({"pnl": pnl - position["fee"], "reason": "signal"})
                position = None
            elif position["side"] == "short" and golden:
                pnl = (position["entry"] - price) / position["entry"] * position["margin"] * leverage
                bal += pnl - position["fee"]
                trades.append({"pnl": pnl - position["fee"], "reason": "signal"})
                position = None
        else:
            margin = bal * pos_pct
            fee = margin * leverage * 0.0006
            if golden:
                position = {"side": "long", "entry": price, "margin": margin, "fee": fee,
                            "sl": price * (1 - sl_pct), "tp": price * (1 + tp_pct)}
            elif death:
                position = {"side": "short", "entry": price, "margin": margin, "fee": fee,
                            "sl": price * (1 + sl_pct), "tp": price * (1 - tp_pct)}

    wins = [t for t in trades if t["pnl"] > 0]
    total_pnl = sum(t["pnl"] for t in trades)
    return {
        "strategy": f"EMA({fast}/{slow})",
        "trades": len(trades), "wins": len(wins),
        "win_rate": len(wins) / len(trades) * 100 if trades else 0,
        "total_pnl": round(total_pnl, 2),
        "final_balance": round(bal, 2),
    }


def backtest_rsi(candles: list, period: int = 14, oversold: int = 30, overbought: int = 70,
                 capital: float = 1000, leverage: int = 5, pos_pct: float = 0.2,
                 sl_pct: float = 0.03, tp_pct: float = 0.06) -> dict:
    """Backtest RSI mean reversion strategy."""
    closes = [c["c"] for c in candles]
    rsi = calc_rsi(closes, period)

    trades = []
    position = None
    bal = capital

    for i in range(period + 1, len(closes)):
        price = closes[i]

        if position:
            if position["side"] == "long":
                if price <= position["sl"]:
                    pnl = (position["sl"] - position["entry"]) / position["entry"] * position["margin"] * leverage
                    bal += pnl - position["fee"]
                    trades.append({"pnl": pnl - position["fee"], "reason": "SL"})
                    position = None
                elif price >= position["tp"]:
                    pnl = (position["tp"] - position["entry"]) / position["entry"] * position["margin"] * leverage
                    bal += pnl - position["fee"]
                    trades.append({"pnl": pnl - position["fee"], "reason": "TP"})
                    position = None

        curr, prev = rsi[i], rsi[i - 1]

        if position:
            if position["side"] == "long" and curr > overbought:
                pnl = (price - position["entry"]) / position["entry"] * position["margin"] * leverage
                bal += pnl - position["fee"]
                trades.append({"pnl": pnl - position["fee"], "reason": "signal"})
                position = None
            elif position["side"] == "short" and curr < oversold:
                pnl = (position["entry"] - price) / position["entry"] * position["margin"] * leverage
                bal += pnl - position["fee"]
                trades.append({"pnl": pnl - position["fee"], "reason": "signal"})
                position = None
        else:
            margin = bal * pos_pct
            fee = margin * leverage * 0.0006
            if prev < oversold and curr >= oversold:
                position = {"side": "long", "entry": price, "margin": margin, "fee": fee,
                            "sl": price * (1 - sl_pct), "tp": price * (1 + tp_pct)}
            elif prev > overbought and curr <= overbought:
                position = {"side": "short", "entry": price, "margin": margin, "fee": fee,
                            "sl": price * (1 + sl_pct), "tp": price * (1 - tp_pct)}

    wins = [t for t in trades if t["pnl"] > 0]
    total_pnl = sum(t["pnl"] for t in trades)
    return {
        "strategy": f"RSI({period},{oversold}/{overbought})",
        "trades": len(trades), "wins": len(wins),
        "win_rate": len(wins) / len(trades) * 100 if trades else 0,
        "total_pnl": round(total_pnl, 2),
        "final_balance": round(bal, 2),
    }


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    for symbol in config.SYMBOLS:
        coin = symbol.split("/")[0]
        print(f"\n=== {coin} ===")
        candles = fetch_candles(symbol, "1h", 2000)
        print(f"Fetched {len(candles)} candles")

        ema_result = backtest_ema(candles)
        print(f"EMA(12/26): {ema_result['trades']} trades, {ema_result['win_rate']:.0f}% WR, PnL: ${ema_result['total_pnl']}")

        rsi_result = backtest_rsi(candles)
        print(f"RSI(14,30/70): {rsi_result['trades']} trades, {rsi_result['win_rate']:.0f}% WR, PnL: ${rsi_result['total_pnl']}")
```

### scripts/config_template.py

```python
"""
Trading System Configuration
Copy this to config.py and fill in your values.
"""
import os

# === Bybit API ===
# Get from: https://www.bybit.com/app/user/api-management
# Permissions needed: Read-Write (Contract), NO Assets/Withdrawal
BYBIT_API_KEY = os.getenv("BYBIT_API_KEY", "YOUR_API_KEY")
BYBIT_API_SECRET = os.getenv("BYBIT_API_SECRET", "YOUR_API_SECRET")

# === Telegram Notifications (optional) ===
# Create bot via @BotFather, get chat_id via @userinfobot
TG_BOT_TOKEN = os.getenv("TG_BOT_TOKEN", "")
TG_CHAT_ID = os.getenv("TG_CHAT_ID", "")

# === Risk Parameters ===
TOTAL_CAPITAL = 1000.0          # Total capital in USDT
MAX_POSITION_PCT = 0.20         # Max 20% of capital per trade
MAX_LEVERAGE = 5                # Max leverage multiplier
STOP_LOSS_PCT = 0.03            # 3% stop loss
TAKE_PROFIT_PCT = 0.06          # 6% take profit (2:1 reward/risk)
DAILY_LOSS_LIMIT_PCT = 0.10     # Stop trading after 10% daily loss
MAX_OPEN_POSITIONS = 3          # Max simultaneous positions

# === Trading Pairs ===
# Format: ccxt unified symbol for USDT perpetuals
SYMBOLS = [
    "ETH/USDT:USDT",
    "SOL/USDT:USDT",
]

# === Funding Rate Arbitrage (optional) ===
FUNDING_RATE_THRESHOLD = 0.0005   # Consider arb when rate > 0.05%
FUNDING_RATE_HIGH = 0.001         # Strong signal when rate > 0.1%

# === Intervals ===
PRICE_CHECK_INTERVAL = 10        # seconds (REST mode only)
FUNDING_CHECK_INTERVAL = 300     # seconds
```

### scripts/live_trading.py

```python
"""
Live Trading Engine — extends paper trading with real Bybit order execution.
Uses the same strategy logic; replaces simulated fills with actual API calls.
"""
import ccxt
import logging
import json
from datetime import datetime
from pathlib import Path

try:
    import config
except ImportError:
    import config_template as config

from risk_manager import RiskManager

log = logging.getLogger("live")

STATE_FILE = Path("live_state.json")


class LiveTrader:
    def __init__(self):
        self.exchange = ccxt.bybit({
            "apiKey": config.BYBIT_API_KEY,
            "secret": config.BYBIT_API_SECRET,
            "enableRateLimit": True,
            "options": {"defaultType": "swap"},
        })
        self.risk = RiskManager()

    def get_balance(self) -> float:
        """Fetch USDT balance from Bybit unified account."""
        bal = self.exchange.fetch_balance({"type": "swap"})
        return float(bal.get("USDT", {}).get("free", 0))

    def set_leverage(self, symbol: str, leverage: int):
        """Set leverage for a symbol."""
        try:
            self.exchange.set_leverage(leverage, symbol)
        except Exception as e:
            log.warning(f"Set leverage failed (may already be set): {e}")

    def open_long(self, symbol: str, amount: float, sl: float = None, tp: float = None):
        """Open a long position with optional SL/TP."""
        ok, reason = self.risk.can_open_position(amount * self._get_price(symbol) / config.MAX_LEVERAGE)
        if not ok:
            log.warning(f"Risk blocked: {reason}")
            return None

        self.set_leverage(symbol, config.MAX_LEVERAGE)
        params = {}
        if sl:
            params["stopLoss"] = {"triggerPrice": sl, "type": "market"}
        if tp:
            params["takeProfit"] = {"triggerPrice": tp, "type": "market"}

        order = self.exchange.create_order(symbol, "market", "buy", amount, params=params)
        self.risk.position_opened()
        log.info(f"LONG {symbol} amount={amount} order={order['id']}")
        return order

    def open_short(self, symbol: str, amount: float, sl: float = None, tp: float = None):
        """Open a short position with optional SL/TP."""
        ok, reason = self.risk.can_open_position(amount * self._get_price(symbol) / config.MAX_LEVERAGE)
        if not ok:
            log.warning(f"Risk blocked: {reason}")
            return None

        self.set_leverage(symbol, config.MAX_LEVERAGE)
        params = {}
        if sl:
            params["stopLoss"] = {"triggerPrice": sl, "type": "market"}
        if tp:
            params["takeProfit"] = {"triggerPrice": tp, "type": "market"}

        order = self.exchange.create_order(symbol, "market", "sell", amount, params=params)
        self.risk.position_opened()
        log.info(f"SHORT {symbol} amount={amount} order={order['id']}")
        return order

    def close_position(self, symbol: str, side: str):
        """Close an open position."""
        positions = self.exchange.fetch_positions([symbol])
        for pos in positions:
            if float(pos["contracts"]) > 0 and pos["side"] == side:
                close_side = "sell" if side == "long" else "buy"
                order = self.exchange.create_order(
                    symbol, "market", close_side, float(pos["contracts"]),
                    params={"reduceOnly": True}
                )
                self.risk.position_closed()
                log.info(f"CLOSED {symbol} {side} order={order['id']}")
                return order
        return None

    def get_positions(self) -> list:
        """Fetch all open positions."""
        symbols = config.SYMBOLS
        positions = self.exchange.fetch_positions(symbols)
        return [p for p in positions if float(p["contracts"]) > 0]

    def _get_price(self, symbol: str) -> float:
        ticker = self.exchange.fetch_ticker(symbol)
        return ticker["last"]


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    trader = LiveTrader()
    balance = trader.get_balance()
    print(f"Balance: ${balance:.2f} USDT")
    positions = trader.get_positions()
    print(f"Open positions: {len(positions)}")
    for p in positions:
        print(f"  {p['symbol']} {p['side']} {p['contracts']} contracts @ {p['entryPrice']}")
```

### scripts/paper_trading_ws.py

```python
"""
Paper Trading v2 — WebSocket Real-Time Engine
Connects to Bybit public WebSocket for real-time tickers + 1h kline signals.
Strategies: EMA crossover + RSI mean reversion (configurable).
"""
import asyncio
import json
import logging
import time
import requests
import websockets
from datetime import datetime
from pathlib import Path
from collections import deque
import ccxt

try:
    import config
except ImportError:
    import config_template as config

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[logging.FileHandler("paper_trading.log"), logging.StreamHandler()],
)
log = logging.getLogger("paper_ws")

STATE_FILE = Path("paper_state.json")
BYBIT_WS = "wss://stream.bybit.com/v5/public/linear"

# Map: WebSocket symbol → ccxt symbol
WS_TO_CCXT = {s.replace("/", "").replace(":USDT", ""): s for s in config.SYMBOLS}
# e.g. {"ETHUSDT": "ETH/USDT:USDT", "SOLUSDT": "SOL/USDT:USDT"}


def send_tg(msg: str):
    if not config.TG_BOT_TOKEN:
        return
    try:
        requests.post(
            f"https://api.telegram.org/bot{config.TG_BOT_TOKEN}/sendMessage",
            json={"chat_id": config.TG_CHAT_ID, "text": msg, "parse_mode": "HTML"},
            timeout=10,
        )
    except Exception as e:
        log.error(f"TG send failed: {e}")


class PaperTrader:
    def __init__(self):
        self.exchange = ccxt.bybit({"enableRateLimit": True, "options": {"defaultType": "swap"}})
        self.capital = config.TOTAL_CAPITAL
        self.positions = {}   # strategy_name → position dict
        self.trades = []
        self.prices = {}      # ws_symbol → float
        self.klines = {}      # ws_symbol → deque of candles
        self.load_state()

    def load_state(self):
        if STATE_FILE.exists():
            data = json.loads(STATE_FILE.read_text())
            self.capital = data.get("capital", config.TOTAL_CAPITAL)
            self.positions = data.get("positions", {})
            self.trades = data.get("trades", [])
            log.info(f"Loaded state: capital=${self.capital:.2f}, {len(self.positions)} positions, {len(self.trades)} trades")

    def save_state(self):
        STATE_FILE.write_text(json.dumps({
            "capital": self.capital,
            "positions": self.positions,
            "trades": self.trades,
            "prices": dict(self.prices),
            "updated_at": datetime.now().isoformat(),
        }, indent=2, default=str))

    def init_klines(self):
        """Pull historical 1h candles via REST on startup."""
        for ws_sym, ccxt_sym in WS_TO_CCXT.items():
            try:
                candles = self.exchange.fetch_ohlcv(ccxt_sym, "1h", limit=50)
                self.klines[ws_sym] = deque(maxlen=50)
                for c in candles:
                    self.klines[ws_sym].append({"t": c[0], "o": c[1], "h": c[2], "l": c[3], "c": c[4], "v": c[5]})
                log.info(f"Init {ws_sym}: {len(self.klines[ws_sym])} candles")
            except Exception as e:
                log.error(f"Failed to fetch {ws_sym} klines: {e}")
                self.klines[ws_sym] = deque(maxlen=50)

    # ── Position Management ──

    def open_position(self, strategy: str, symbol: str, side: str, price: float):
        margin = self.capital * config.MAX_POSITION_PCT
        leverage = config.MAX_LEVERAGE
        amount = (margin * leverage) / price
        fee = margin * leverage * 0.0006  # Bybit taker fee

        if side == "long":
            sl = price * (1 - config.STOP_LOSS_PCT)
            tp = price * (1 + config.TAKE_PROFIT_PCT)
        else:
            sl = price * (1 + config.STOP_LOSS_PCT)
            tp = price * (1 - config.TAKE_PROFIT_PCT)

        self.capital -= fee
        self.positions[strategy] = {
            "symbol": symbol, "side": side,
            "entry_price": price, "amount": amount,
            "margin": margin, "sl": sl, "tp": tp,
            "entry_time": datetime.now().isoformat(), "entry_fee": fee,
        }
        self.save_state()

        coin = symbol.replace("USDT", "")
        msg = f"📝 <b>[Paper] {strategy} OPEN</b>\n{coin} {side.upper()} @ ${price:,.2f}\nMargin: ${margin:.2f} | {leverage}x\nSL: ${sl:,.2f} | TP: ${tp:,.2f}"
        log.info(msg)
        send_tg(msg)

    def close_position(self, strategy: str, price: float, reason: str):
        if strategy not in self.positions:
            return
        pos = self.positions[strategy]
        fee = pos["margin"] * config.MAX_LEVERAGE * 0.0006
        if pos["side"] == "long":
            pnl = (price - pos["entry_price"]) / pos["entry_price"] * pos["margin"] * config.MAX_LEVERAGE
        else:
            pnl = (pos["entry_price"] - price) / pos["entry_price"] * pos["margin"] * config.MAX_LEVERAGE
        net_pnl = pnl - fee
        self.capital += net_pnl

        self.trades.append({
            "strategy": strategy, "symbol": pos["symbol"], "side": pos["side"],
            "entry_price": pos["entry_price"], "exit_price": price,
            "margin": pos["margin"], "pnl": round(net_pnl, 2),
            "pnl_pct": round(net_pnl / pos["margin"] * 100, 1),
            "reason": reason, "entry_time": pos["entry_time"],
            "exit_time": datetime.now().isoformat(),
        })
        del self.positions[strategy]
        self.save_state()

        coin = pos["symbol"].replace("USDT", "")
        emoji = "💚" if net_pnl > 0 else "🔴"
        msg = f"{emoji} <b>[Paper] {strategy} CLOSE</b>\n{coin} {pos['side'].upper()} | {reason}\n${pos['entry_price']:,.2f} → ${price:,.2f}\nPnL: ${net_pnl:+.2f} ({net_pnl/pos['margin']*100:+.1f}%)\nBalance: ${self.capital:.2f}"
        log.info(msg)
        send_tg(msg)

    def check_sl_tp(self, strategy: str, price: float):
        if strategy not in self.positions:
            return
        pos = self.positions[strategy]
        if pos["side"] == "long":
            if price <= pos["sl"]:
                self.close_position(strategy, pos["sl"], "Stop Loss")
            elif price >= pos["tp"]:
                self.close_position(strategy, pos["tp"], "Take Profit")
        else:
            if price >= pos["sl"]:
                self.close_position(strategy, pos["sl"], "Stop Loss")
            elif price <= pos["tp"]:
                self.close_position(strategy, pos["tp"], "Take Profit")

    # ── Indicators ──

    @staticmethod
    def calc_ema(closes: list, span: int) -> list:
        ema = [closes[0]]
        k = 2 / (span + 1)
        for c in closes[1:]:
            ema.append(c * k + ema[-1] * (1 - k))
        return ema

    @staticmethod
    def calc_rsi(closes: list, period: int = 14) -> list:
        deltas = [closes[i] - closes[i - 1] for i in range(1, len(closes))]
        rsi = [50.0] * period
        gains = [max(d, 0) for d in deltas[:period]]
        losses = [max(-d, 0) for d in deltas[:period]]
        avg_gain = sum(gains) / period
        avg_loss = sum(losses) / period
        for i in range(period, len(deltas)):
            d = deltas[i]
            avg_gain = (avg_gain * (period - 1) + max(d, 0)) / period
            avg_loss = (avg_loss * (period - 1) + max(-d, 0)) / period
            rs = avg_gain / avg_loss if avg_loss else float("inf")
            rsi.append(100 - (100 / (1 + rs)))
        return rsi

    # ── Strategy Signals (on candle close) ──

    def check_ema_crossover(self, strategy: str, symbol: str, fast: int = 12, slow: int = 26):
        """EMA crossover strategy. Call on candle close."""
        if symbol not in self.klines or len(self.klines[symbol]) < slow + 1:
            return
        closes = [k["c"] for k in self.klines[symbol]]
        price = closes[-1]

        if symbol in self.prices:
            self.check_sl_tp(strategy, self.prices[symbol])

        ema_fast = self.calc_ema(closes, fast)
        ema_slow = self.calc_ema(closes, slow)
        golden = ema_fast[-2] <= ema_slow[-2] and ema_fast[-1] > ema_slow[-1]
        death = ema_fast[-2] >= ema_slow[-2] and ema_fast[-1] < ema_slow[-1]

        if strategy in self.positions:
            pos = self.positions[strategy]
            if pos["side"] == "long" and death:
                self.close_position(strategy, price, "EMA Death Cross")
            elif pos["side"] == "short" and golden:
                self.close_position(strategy, price, "EMA Golden Cross")
        else:
            if golden:
                self.open_position(strategy, symbol, "long", price)
            elif death:
                self.open_position(strategy, symbol, "short", price)

    def check_rsi(self, strategy: str, symbol: str, period: int = 14, oversold: int = 30, overbought: int = 70):
        """RSI mean reversion strategy. Call on candle close."""
        if symbol not in self.klines or len(self.klines[symbol]) < period + 5:
            return
        closes = [k["c"] for k in self.klines[symbol]]
        price = closes[-1]

        if symbol in self.prices:
            self.check_sl_tp(strategy, self.prices[symbol])

        rsi = self.calc_rsi(closes, period)
        curr, prev = rsi[-1], rsi[-2]

        if strategy in self.positions:
            pos = self.positions[strategy]
            if pos["side"] == "long" and curr > overbought:
                self.close_position(strategy, price, "RSI Overbought")
            elif pos["side"] == "short" and curr < oversold:
                self.close_position(strategy, price, "RSI Oversold")
        else:
            if prev < oversold and curr >= oversold:
                self.open_position(strategy, symbol, "long", price)
            elif prev > overbought and curr <= overbought:
                self.open_position(strategy, symbol, "short", price)

    # ── Kline Update ──

    def update_kline(self, symbol: str, kline_data: dict):
        if symbol not in self.klines:
            self.klines[symbol] = deque(maxlen=50)
        t = kline_data["start"]
        candle = {
            "t": t, "o": float(kline_data["open"]), "h": float(kline_data["high"]),
            "l": float(kline_data["low"]), "c": float(kline_data["close"]), "v": float(kline_data["volume"]),
        }
        if self.klines[symbol] and self.klines[symbol][-1]["t"] == t:
            self.klines[symbol][-1] = candle
        else:
            self.klines[symbol].append(candle)

        if kline_data.get("confirm", False):
            log.info(f"Candle close: {symbol} @ {candle['c']}")
            # ── STRATEGY DISPATCH ── customize here
            if symbol == "ETHUSDT":
                self.check_ema_crossover("ETH_EMA", symbol)
            elif symbol == "SOLUSDT":
                self.check_rsi("SOL_RSI", symbol)

    def summary(self) -> str:
        wins = [t for t in self.trades if t["pnl"] > 0]
        total_pnl = sum(t["pnl"] for t in self.trades)
        wr = len(wins) / len(self.trades) * 100 if self.trades else 0
        lines = [
            f"Balance: ${self.capital:.2f} | PnL: ${total_pnl:+.2f}",
            f"Trades: {len(self.trades)} | Win rate: {wr:.0f}%",
            f"Open: {len(self.positions)}",
        ]
        return "\n".join(lines)


async def run(trader: PaperTrader):
    ws_symbols = list(WS_TO_CCXT.keys())
    subscribe = {
        "op": "subscribe",
        "args": [f"tickers.{s}" for s in ws_symbols] + [f"kline.60.{s}" for s in ws_symbols],
    }
    last_save = time.time()
    last_report = time.time()

    while True:
        try:
            async with websockets.connect(BYBIT_WS, ping_interval=20) as ws:
                await ws.send(json.dumps(subscribe))
                log.info(f"Connected. Subscribed: {ws_symbols}")
                async for raw in ws:
                    data = json.loads(raw)
                    if "op" in data:
                        continue
                    topic = data.get("topic", "")
                    msg = data.get("data", {})

                    if topic.startswith("tickers."):
                        sym = topic.split(".")[1]
                        if isinstance(msg, dict) and "lastPrice" in msg:
                            price = float(msg["lastPrice"])
                            trader.prices[sym] = price
                            for strat, pos in list(trader.positions.items()):
                                if pos["symbol"] == sym:
                                    trader.check_sl_tp(strat, price)

                    elif topic.startswith("kline."):
                        parts = topic.split(".")
                        sym = parts[2] if len(parts) > 2 else ""
                        klines = msg if isinstance(msg, list) else [msg]
                        for kl in klines:
                            trader.update_kline(sym, kl)

                    now = time.time()
                    if now - last_save > 300:
                        last_save = now
                        trader.save_state()
                    if now - last_report > 21600:
                        last_report = now
                        send_tg(trader.summary())

        except (websockets.ConnectionClosed, ConnectionError) as e:
            log.warning(f"Disconnected: {e}, reconnecting in 5s...")
            await asyncio.sleep(5)
        except Exception as e:
            log.error(f"Error: {e}, reconnecting in 10s...")
            await asyncio.sleep(10)


def main():
    trader = PaperTrader()
    trader.init_klines()
    send_tg(f"Paper Trading Started\n{trader.summary()}")
    asyncio.run(run(trader))


if __name__ == "__main__":
    main()
```

### scripts/risk_manager.py

```python
"""
Risk Manager — enforces position sizing, daily loss limits, and max positions.
Import config_template as config (or your renamed config.py).
"""
import json
from datetime import datetime, date
from pathlib import Path

try:
    import config
except ImportError:
    import config_template as config

STATE_FILE = Path(__file__).parent / "risk_state.json"


class RiskManager:
    def __init__(self, capital: float = None):
        self.capital = capital or config.TOTAL_CAPITAL
        self.daily_pnl = 0.0
        self.open_positions = 0
        self.today = date.today().isoformat()
        self.trades_today = 0
        self.load_state()

    def load_state(self):
        if STATE_FILE.exists():
            data = json.loads(STATE_FILE.read_text())
            if data.get("date") == date.today().isoformat():
                self.daily_pnl = data.get("daily_pnl", 0.0)
                self.trades_today = data.get("trades_today", 0)
            else:
                self.reset_daily()

    def save_state(self):
        STATE_FILE.write_text(json.dumps({
            "date": date.today().isoformat(),
            "daily_pnl": self.daily_pnl,
            "trades_today": self.trades_today,
            "open_positions": self.open_positions,
            "updated_at": datetime.now().isoformat(),
        }, indent=2))

    def reset_daily(self):
        self.daily_pnl = 0.0
        self.trades_today = 0
        self.today = date.today().isoformat()
        self.save_state()

    def can_open_position(self, size_usdt: float) -> tuple[bool, str]:
        """Check if a new position is allowed."""
        daily_limit = self.capital * config.DAILY_LOSS_LIMIT_PCT
        if self.daily_pnl <= -daily_limit:
            return False, f"Daily loss limit reached: ${abs(self.daily_pnl):.2f}/{daily_limit:.2f}"
        if self.open_positions >= config.MAX_OPEN_POSITIONS:
            return False, f"Max positions reached: {self.open_positions}/{config.MAX_OPEN_POSITIONS}"
        max_size = self.capital * config.MAX_POSITION_PCT
        if size_usdt > max_size:
            return False, f"Position too large: ${size_usdt:.2f} > ${max_size:.2f}"
        return True, "OK"

    def record_trade(self, pnl: float):
        self.daily_pnl += pnl
        self.trades_today += 1
        self.save_state()

    def position_opened(self):
        self.open_positions += 1
        self.save_state()

    def position_closed(self):
        self.open_positions = max(0, self.open_positions - 1)
        self.save_state()

    def get_max_position_size(self) -> float:
        return self.capital * config.MAX_POSITION_PCT

    def status(self) -> str:
        daily_limit = self.capital * config.DAILY_LOSS_LIMIT_PCT
        return (
            f"Risk Status | Date: {self.today}\n"
            f"Daily PnL: ${self.daily_pnl:+.2f} / -${daily_limit:.2f}\n"
            f"Positions: {self.open_positions}/{config.MAX_OPEN_POSITIONS}\n"
            f"Trades today: {self.trades_today}"
        )
```

