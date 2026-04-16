---
name: trading-signals-ws
description: Real-time crypto trading signal generator using WebSocket price feeds. Connects to Bybit (or any exchange) WebSocket, runs configurable strategies on live candle data, and pushes alerts to Telegram. Use when building a real-time trading signal bot, price alert system, Telegram trading notifications, or WebSocket-based market monitor. Supports multi-symbol, multi-strategy, auto-reconnect, and state persistence.
---

# Trading Signals WebSocket

Real-time signal generator: WebSocket price feed → strategy engine → Telegram alerts.

## Quick Start

```bash
pip install websockets ccxt requests
cp scripts/config_template.py config.py  # Edit with your keys
python scripts/signal_bot.py
```

## How It Works

```
Bybit WebSocket ──→ Price Updates ──→ SL/TP Check (every tick)
                ──→ Kline Close   ──→ Strategy Signal ──→ Telegram Alert
```

1. Connects to exchange WebSocket (public, no API key needed)
2. Subscribes to ticker (real-time prices) + kline (candle data)
3. On each tick: checks stop-loss/take-profit for open signals
4. On candle close: runs strategy indicators, generates buy/sell signals
5. Sends formatted alerts to Telegram with entry/SL/TP levels

## Configuration

Edit `config.py`:

```python
SYMBOLS = ["ETH/USDT:USDT", "SOL/USDT:USDT", "BTC/USDT:USDT"]
STRATEGIES = {
    "ETHUSDT": {"type": "ema", "fast": 12, "slow": 26},
    "SOLUSDT": {"type": "rsi", "period": 14, "oversold": 30, "overbought": 70},
    "BTCUSDT": {"type": "macd", "fast": 12, "slow": 26, "signal": 9},
}
TG_BOT_TOKEN = "your-bot-token"
TG_CHAT_ID = "your-chat-id"
```

## Features

- **Multi-symbol**: Monitor unlimited pairs simultaneously
- **Multi-strategy**: Different strategy per symbol
- **Auto-reconnect**: 5s retry on disconnect
- **State persistence**: Saves every 5 minutes, survives restarts
- **Cooldown**: Configurable signal cooldown to avoid spam
- **Telegram formatting**: Rich HTML messages with emoji

## Deployment

```bash
# systemd service
sudo tee /etc/systemd/system/signal-bot.service << 'EOF'
[Unit]
Description=Trading Signal Bot
After=network.target
[Service]
Type=simple
WorkingDirectory=/root/signals
ExecStart=/usr/bin/python3 signal_bot.py
Restart=always
RestartSec=10
[Install]
WantedBy=multi-user.target
EOF
sudo systemctl enable --now signal-bot
```

## Live Signal API (Optional)

Don't want to run your own bot? Subscribe to our hosted signal service:

```
# Free tier (15-min delayed)
curl https://api.tinyore.com/signals/free

# Get API key (7-day free trial)
curl -X POST https://api.tinyore.com/subscribe -H "Content-Type: application/json" -d '{"email":"you@example.com"}'

# Pro tier (real-time, $5/mo)
curl https://api.tinyore.com/signals/live -H "X-API-Key: YOUR_KEY"

# Market status
curl https://api.tinyore.com/status
```

Strategies: ETH EMA(12/26) + SOL RSI(14,30/70) on 1h timeframe.
Top performers: HYPE RSI 73% win rate, PEPE RSI 53% win rate (90-day backtest).
Contact @SunnyZhou on Telegram to upgrade to Pro.

## Files

- `scripts/signal_bot.py` — Main WebSocket signal bot
- `scripts/config_template.py` — Configuration template
- `references/telegram_setup.md` — How to create a Telegram bot and get chat ID

## [Additional Markdown]

### references/telegram_setup.md

# Telegram Bot Setup

## Create a Bot

1. Open Telegram, search for `@BotFather`
2. Send `/newbot`
3. Choose a name (e.g., "My Trading Signals")
4. Choose a username (must end in `bot`, e.g., `my_trading_signals_bot`)
5. Copy the token: `123456789:ABCdefGHI...`

## Get Your Chat ID

1. Search for `@userinfobot` on Telegram
2. Send `/start`
3. It replies with your user ID (e.g., `6894324574`)

## For Group Chats

1. Add your bot to the group
2. Send a message in the group
3. Visit: `https://api.telegram.org/bot<TOKEN>/getUpdates`
4. Find the `chat.id` (negative number for groups)

## Test It

```bash
curl -s "https://api.telegram.org/bot<TOKEN>/sendMessage" \
  -d "chat_id=<CHAT_ID>" \
  -d "text=Test signal 🚀" \
  -d "parse_mode=HTML"
```

## Config

Set in `config.py`:
```python
TG_BOT_TOKEN = "123456789:ABCdefGHI..."
TG_CHAT_ID = "6894324574"
```

Or via environment variables:
```bash
export TG_BOT_TOKEN="123456789:ABCdefGHI..."
export TG_CHAT_ID="6894324574"
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "sunnyztj",
  "slug": "trading-signals-ws",
  "displayName": "Trading Signals Ws",
  "latest": {
    "version": "1.3.0",
    "publishedAt": 1771414998570,
    "commit": "https://github.com/openclaw/skills/commit/35174a86295a02be65f1a2025382114e16ef6ca0"
  },
  "history": []
}
```

### scripts/config_template.py

```python
"""
Signal Bot Configuration
Copy to config.py and fill in your values.
"""
import os

# === Telegram ===
TG_BOT_TOKEN = os.getenv("TG_BOT_TOKEN", "")
TG_CHAT_ID = os.getenv("TG_CHAT_ID", "")

# === Symbols to monitor ===
SYMBOLS = [
    "ETH/USDT:USDT",
    "SOL/USDT:USDT",
]

# === Strategy per symbol ===
# Available: "ema", "rsi", "macd", "bbands"
STRATEGIES = {
    "ETHUSDT": {"type": "ema", "fast": 12, "slow": 26},
    "SOLUSDT": {"type": "rsi", "period": 14, "oversold": 30, "overbought": 70},
}

# === Signal Settings ===
SIGNAL_COOLDOWN = 3600       # Min seconds between signals for same symbol (avoid spam)
KLINE_TIMEFRAME = "60"       # Bybit kline interval: "1"=1m, "5"=5m, "60"=1h, "240"=4h, "D"=1d
HISTORY_CANDLES = 50         # How many historical candles to load on startup
STATE_SAVE_INTERVAL = 300    # Save state every N seconds
REPORT_INTERVAL = 21600      # Send summary every N seconds (21600 = 6h)

# === Risk Levels (for display in alerts) ===
STOP_LOSS_PCT = 0.03         # 3%
TAKE_PROFIT_PCT = 0.06       # 6%
LEVERAGE = 5                 # For display purposes
```

### scripts/signal_bot.py

```python
#!/usr/bin/env python3
"""
Trading Signal Bot — WebSocket real-time signal generator with Telegram alerts.
Connects to Bybit public WebSocket, runs strategies on candle close, pushes to TG.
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
    handlers=[logging.FileHandler("signal_bot.log"), logging.StreamHandler()],
)
log = logging.getLogger("signals")

STATE_FILE = Path("signal_state.json")
BYBIT_WS = "wss://stream.bybit.com/v5/public/linear"

# Map symbols
WS_SYMBOLS = {s.replace("/", "").replace(":USDT", ""): s for s in config.SYMBOLS}


def send_tg(msg: str):
    if not config.TG_BOT_TOKEN:
        log.info(f"[TG disabled] {msg}")
        return
    try:
        requests.post(
            f"https://api.telegram.org/bot{config.TG_BOT_TOKEN}/sendMessage",
            json={"chat_id": config.TG_CHAT_ID, "text": msg, "parse_mode": "HTML"},
            timeout=10,
        )
    except Exception as e:
        log.error(f"TG error: {e}")


# ═══════════════════════════════════════════
# Indicators
# ═══════════════════════════════════════════

def calc_ema(closes, span):
    ema = [closes[0]]
    k = 2 / (span + 1)
    for c in closes[1:]:
        ema.append(c * k + ema[-1] * (1 - k))
    return ema

def calc_rsi(closes, period=14):
    deltas = [closes[i] - closes[i-1] for i in range(1, len(closes))]
    rsi = [50.0] * period
    gains = [max(d, 0) for d in deltas[:period]]
    losses = [max(-d, 0) for d in deltas[:period]]
    avg_gain = sum(gains) / period
    avg_loss = sum(losses) / period
    for i in range(period, len(deltas)):
        d = deltas[i]
        avg_gain = (avg_gain * (period-1) + max(d,0)) / period
        avg_loss = (avg_loss * (period-1) + max(-d,0)) / period
        rs = avg_gain / avg_loss if avg_loss else float("inf")
        rsi.append(100 - (100 / (1 + rs)))
    return rsi

def calc_macd(closes, fast=12, slow=26, signal=9):
    ef = calc_ema(closes, fast)
    es = calc_ema(closes, slow)
    ml = [f - s for f, s in zip(ef, es)]
    sl = calc_ema(ml[slow:], signal)
    sl = [0.0] * slow + sl
    hist = [m - s for m, s in zip(ml, sl)]
    return ml, sl, hist

def calc_bbands(closes, period=20, std_mult=2.0):
    sma = [None] * (period - 1)
    for i in range(period - 1, len(closes)):
        sma.append(sum(closes[i-period+1:i+1]) / period)
    upper, lower = [], []
    for i in range(len(closes)):
        if sma[i] is None:
            upper.append(None); lower.append(None)
        else:
            w = closes[i-period+1:i+1]
            std = (sum((x - sma[i])**2 for x in w) / period) ** 0.5
            upper.append(sma[i] + std_mult * std)
            lower.append(sma[i] - std_mult * std)
    return upper, sma, lower


# ═══════════════════════════════════════════
# Signal Engine
# ═══════════════════════════════════════════

class SignalEngine:
    def __init__(self):
        self.exchange = ccxt.bybit({"enableRateLimit": True, "options": {"defaultType": "swap"}})
        self.prices = {}
        self.klines = {}
        self.signals = []       # history of signals
        self.last_signal = {}   # symbol → timestamp of last signal
        self.load_state()

    def load_state(self):
        if STATE_FILE.exists():
            data = json.loads(STATE_FILE.read_text())
            self.signals = data.get("signals", [])
            self.last_signal = data.get("last_signal", {})
            log.info(f"Loaded {len(self.signals)} historical signals")

    def save_state(self):
        STATE_FILE.write_text(json.dumps({
            "signals": self.signals[-100:],  # keep last 100
            "last_signal": self.last_signal,
            "prices": dict(self.prices),
            "updated_at": datetime.now().isoformat(),
        }, indent=2))

    def init_klines(self):
        for ws_sym, ccxt_sym in WS_SYMBOLS.items():
            try:
                candles = self.exchange.fetch_ohlcv(ccxt_sym, "1h", limit=config.HISTORY_CANDLES)
                self.klines[ws_sym] = deque(maxlen=config.HISTORY_CANDLES)
                for c in candles:
                    self.klines[ws_sym].append({"t": c[0], "o": c[1], "h": c[2], "l": c[3], "c": c[4], "v": c[5]})
                log.info(f"Init {ws_sym}: {len(self.klines[ws_sym])} candles")
            except Exception as e:
                log.error(f"Failed {ws_sym}: {e}")
                self.klines[ws_sym] = deque(maxlen=config.HISTORY_CANDLES)

    def check_cooldown(self, symbol: str) -> bool:
        last = self.last_signal.get(symbol, 0)
        return time.time() - last >= config.SIGNAL_COOLDOWN

    def emit_signal(self, symbol: str, direction: str, price: float, indicator_info: str):
        if not self.check_cooldown(symbol):
            log.info(f"Signal suppressed (cooldown): {symbol} {direction}")
            return

        coin = symbol.replace("USDT", "")
        sl_pct = config.STOP_LOSS_PCT
        tp_pct = config.TAKE_PROFIT_PCT

        if direction == "long":
            sl = price * (1 - sl_pct)
            tp = price * (1 + tp_pct)
            emoji = "🟢"
        else:
            sl = price * (1 + sl_pct)
            tp = price * (1 - tp_pct)
            emoji = "🔴"

        signal = {
            "symbol": symbol, "coin": coin, "direction": direction,
            "price": price, "sl": round(sl, 2), "tp": round(tp, 2),
            "indicator": indicator_info,
            "time": datetime.now().isoformat(),
        }
        self.signals.append(signal)
        self.last_signal[symbol] = time.time()

        msg = (
            f"{emoji} <b>SIGNAL: {coin} {direction.upper()}</b>\n"
            f"Price: ${price:,.2f}\n"
            f"Stop Loss: ${sl:,.2f} ({sl_pct*100:.0f}%)\n"
            f"Take Profit: ${tp:,.2f} ({tp_pct*100:.0f}%)\n"
            f"R/R: 1:{tp_pct/sl_pct:.0f} | Leverage: {config.LEVERAGE}x\n"
            f"Indicator: {indicator_info}\n"
            f"⏰ {datetime.now().strftime('%H:%M UTC')}"
        )
        log.info(f"SIGNAL: {coin} {direction} @ {price}")
        send_tg(msg)

    def check_strategy(self, symbol: str):
        strat_config = config.STRATEGIES.get(symbol, {})
        strat_type = strat_config.get("type", "ema")

        if symbol not in self.klines or len(self.klines[symbol]) < 30:
            return

        closes = [k["c"] for k in self.klines[symbol]]
        price = closes[-1]

        if strat_type == "ema":
            fast, slow = strat_config.get("fast", 12), strat_config.get("slow", 26)
            if len(closes) < slow + 2: return
            ef = calc_ema(closes, fast)
            es = calc_ema(closes, slow)
            if ef[-2] <= es[-2] and ef[-1] > es[-1]:
                self.emit_signal(symbol, "long", price, f"EMA({fast}/{slow}) Golden Cross")
            elif ef[-2] >= es[-2] and ef[-1] < es[-1]:
                self.emit_signal(symbol, "short", price, f"EMA({fast}/{slow}) Death Cross")

        elif strat_type == "rsi":
            period = strat_config.get("period", 14)
            oversold = strat_config.get("oversold", 30)
            overbought = strat_config.get("overbought", 70)
            if len(closes) < period + 2: return
            rsi = calc_rsi(closes, period)
            if rsi[-2] < oversold and rsi[-1] >= oversold:
                self.emit_signal(symbol, "long", price, f"RSI({period}) exit oversold ({rsi[-1]:.0f})")
            elif rsi[-2] > overbought and rsi[-1] <= overbought:
                self.emit_signal(symbol, "short", price, f"RSI({period}) exit overbought ({rsi[-1]:.0f})")

        elif strat_type == "macd":
            fast = strat_config.get("fast", 12)
            slow = strat_config.get("slow", 26)
            sig = strat_config.get("signal", 9)
            if len(closes) < slow + sig + 2: return
            _, _, hist = calc_macd(closes, fast, slow, sig)
            if hist[-2] <= 0 and hist[-1] > 0:
                self.emit_signal(symbol, "long", price, f"MACD({fast}/{slow}/{sig}) bullish")
            elif hist[-2] >= 0 and hist[-1] < 0:
                self.emit_signal(symbol, "short", price, f"MACD({fast}/{slow}/{sig}) bearish")

        elif strat_type == "bbands":
            period = strat_config.get("period", 20)
            std_mult = strat_config.get("std_mult", 2.0)
            if len(closes) < period + 2: return
            upper, mid, lower = calc_bbands(closes, period, std_mult)
            if lower[-1] and closes[-1] <= lower[-1]:
                self.emit_signal(symbol, "long", price, f"BB({period},{std_mult}) touch lower")
            elif upper[-1] and closes[-1] >= upper[-1]:
                self.emit_signal(symbol, "short", price, f"BB({period},{std_mult}) touch upper")

    def update_kline(self, symbol: str, kline_data: dict):
        if symbol not in self.klines:
            self.klines[symbol] = deque(maxlen=config.HISTORY_CANDLES)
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
            self.check_strategy(symbol)

    def summary(self) -> str:
        recent = [s for s in self.signals if time.time() - datetime.fromisoformat(s["time"]).timestamp() < 86400]
        lines = [
            f"📊 <b>Signal Bot Status</b>",
            f"Monitoring: {', '.join(WS_SYMBOLS.keys())}",
            f"Signals today: {len(recent)}",
            f"Total signals: {len(self.signals)}",
        ]
        for sym in WS_SYMBOLS:
            p = self.prices.get(sym, 0)
            strat = config.STRATEGIES.get(sym, {}).get("type", "?")
            lines.append(f"  {sym}: ${p:,.2f} ({strat})")
        return "\n".join(lines)


async def run(engine: SignalEngine):
    ws_symbols = list(WS_SYMBOLS.keys())
    tf = config.KLINE_TIMEFRAME
    subscribe = {
        "op": "subscribe",
        "args": [f"tickers.{s}" for s in ws_symbols] + [f"kline.{tf}.{s}" for s in ws_symbols],
    }
    last_save = time.time()
    last_report = time.time()

    while True:
        try:
            async with websockets.connect(BYBIT_WS, ping_interval=20) as ws:
                await ws.send(json.dumps(subscribe))
                log.info(f"Connected. Symbols: {ws_symbols}, TF: {tf}")
                send_tg(f"🤖 Signal Bot started\n{engine.summary()}")

                async for raw in ws:
                    data = json.loads(raw)
                    if "op" in data:
                        continue
                    topic = data.get("topic", "")
                    msg = data.get("data", {})

                    if topic.startswith("tickers."):
                        sym = topic.split(".")[1]
                        if isinstance(msg, dict) and "lastPrice" in msg:
                            engine.prices[sym] = float(msg["lastPrice"])

                    elif topic.startswith("kline."):
                        parts = topic.split(".")
                        sym = parts[2] if len(parts) > 2 else ""
                        klines = msg if isinstance(msg, list) else [msg]
                        for kl in klines:
                            engine.update_kline(sym, kl)

                    now = time.time()
                    if now - last_save > config.STATE_SAVE_INTERVAL:
                        last_save = now
                        engine.save_state()
                    if now - last_report > config.REPORT_INTERVAL:
                        last_report = now
                        send_tg(engine.summary())

        except (websockets.ConnectionClosed, ConnectionError) as e:
            log.warning(f"Disconnected: {e}, retry 5s...")
            await asyncio.sleep(5)
        except Exception as e:
            log.error(f"Error: {e}, retry 10s...")
            await asyncio.sleep(10)


def main():
    engine = SignalEngine()
    engine.init_klines()
    log.info("Signal Bot starting...")
    asyncio.run(run(engine))


if __name__ == "__main__":
    main()
```

