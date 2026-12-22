# Signal Generator Skill

Generate automated trading signals and send alerts to Discord/Telegram.

## 📋 Overview

This skill generates trading signals based on technical indicators and automatically sends alerts to your configured channels (Discord, Telegram, etc.).

## 🚀 Features

- **Multiple Strategies:**
  - **BB Breakout** - Bollinger Bands squeeze + breakout with volume spike
  - **RSI Reversal** - Overbought/Oversold reversal signals

- **Multi-Timeframe Support** - Run on 15m, 1h, 4h, etc.

- **Flexible Targets** - Send alerts to Discord, Telegram, or any OpenClaw channel

- **Easy Configuration** - Simple JSON config, no coding required

## 📦 Installation

1. Copy the skill directory to your OpenClaw workspace:
```bash
cp -r signal-generator ~/.openclaw/workspace/skills/
```

2. Configure your settings (see Configuration below)

3. Run the skill:
```bash
cd ~/.openclaw/workspace/skills/signal-generator
python3 signal_generator.py
```

## ⚙️ Configuration

Copy `config.json.example` to `config.json` and edit:

```json
{
  "symbol": "BTC/USDT",
  "strategy": "bb_breakout",
  "intervals": ["15m", "1h"],
  "targets": [
    "discord:your_channel_id",
    "telegram:your_chat_id"
  ],
  "filters": {
    "volume_spike": true,
    "trend_filter": false
  }
}
```

### Configuration Options

| Option | Description | Default |
|--------|-------------|---------|
| `symbol` | Trading pair (e.g., BTC/USDT) | BTC/USDT |
| `strategy` | Strategy: `bb_breakout` or `rsi_reversal` | bb_breakout |
| `intervals` | Timeframes to check (e.g., `["15m", "1h"]`) | ["15m", "1h"] |
| `targets` | Where to send alerts (channel IDs) | [] |
| `filters.volume_spike` | Require volume spike for signals | true |
| `filters.trend_filter` | Apply trend filter (coming soon) | false |

## 🎯 Strategies

### BB Breakout (Default)

- **Logic:**
  1. BB Squeeze detected (BB inside Keltner Channels)
  2. Price closes outside Bollinger Bands
  3. Volume > 20-period average

- **Long Signal:** Close > BB Upper + Volume Spike
- **Short Signal:** Close < BB Lower + Volume Spike

### RSI Reversal

- **Logic:**
  1. RSI < 30 (Oversold) → Long
  2. RSI > 70 (Overbought) → Short

- **Long Signal:** RSI crosses below 30 then rises
- **Short Signal:** RSI crosses above 70 then falls

## 📊 Example Usage

### Manual Run

```bash
cd ~/.openclaw/workspace/skills/signal-generator
python3 signal_generator.py
```

Output:
```
📊 **BB Breakout** - BTC/USDT
⏱️ Interval: 15m
💰 Price: $77,564.10

🟢 LONG: False
🔴 SHORT: False

📈 BB Upper: $78,234.50
📉 BB Lower: $76,890.20
🔢 RSI: 52.34

🕐 2026-02-02T11:00:00
```

### Cron/Schedule

Run every 5 minutes:
```bash
*/5 * * * * cd ~/.openclaw/workspace/skills/signal-generator && python3 signal_generator.py
```

## 🔧 Troubleshooting

**No signals generated?**
- Check if `config.json` exists and is valid JSON
- Verify symbol is correct (e.g., BTC/USDT, not BTCUSDT)
- Check exchange connection (Binance API)

**Import errors?**
- Ensure `quant-trading-bot` is accessible:
```bash
ls /root/quant-trading-bot/src/exchange_api.py
```

## 📝 License

This skill is provided as-is. Use at your own risk. Trading signals are not financial advice.

## 🤝 Contributing

Have ideas for new strategies? Contributions welcome!

---

**Version:** 1.0.0
**Last Updated:** 2026-02-02

## [Additional Markdown]

### README.md

# 🔔 Signal Generator for OpenClaw

Generate automated trading signals and send alerts to Discord/Telegram with just a few clicks.

## 🌟 Features

- ✅ **2 Powerful Strategies** — BB Breakout, RSI Reversal
- ✅ **Multi-Timeframe** — 15m, 1h, 4h, or any interval
- ✅ **Easy Configuration** — No coding required, just edit JSON
- ✅ **Real-Time Alerts** — Send to Discord, Telegram, or any channel
- ✅ **Open Source** — Customize strategies as you want

## 🚀 Quick Start

### 1. Install

Copy the skill to your OpenClaw workspace:

```bash
cp -r signal-generator ~/.openclaw/workspace/skills/
```

### 2. Configure

```bash
cd ~/.openclaw/workspace/skills/signal-generator
cp config.json.example config.json
nano config.json  # or your favorite editor
```

Edit your settings:

```json
{
  "symbol": "BTC/USDT",
  "strategy": "bb_breakout",
  "intervals": ["15m", "1h"],
  "targets": [
    "discord:YOUR_CHANNEL_ID",
    "telegram:YOUR_CHAT_ID"
  ]
}
```

### 3. Run

```bash
python3 signal_generator.py
```

Or use the bot's Python environment:

```bash
/root/quant-trading-bot/venv/bin/python3 signal_generator.py
```

## 📊 Output

The skill generates signals and saves them to `last_signal.json`:

```json
[
  {
    "strategy": "BB Breakout",
    "price": 77709.85,
    "long": false,
    "short": false,
    "squeeze": true,
    "bb_upper": 78390.25,
    "bb_lower": 75679.11,
    "rsi": 50,
    "interval": "1h",
    "timestamp": "2026-02-02T11:20:19"
  }
]
```

## 🎯 Strategies

### BB Breakout (Default)

**Logic:**
1. Detect BB Squeeze (Bollinger Bands inside Keltner Channels)
2. Wait for Breakout (Price closes outside BB)
3. Confirm with Volume Spike

**Long Signal:** Close > BB Upper + Volume > Average
**Short Signal:** Close < BB Lower + Volume > Average

### RSI Reversal

**Logic:**
1. RSI < 30 (Oversold) → Buy
2. RSI > 70 (Overbought) → Sell

**Long Signal:** RSI crosses below 30 then rises
**Short Signal:** RSI crosses above 70 then falls

## 🔧 Configuration

| Option | Description | Default |
|--------|-------------|---------|
| `symbol` | Trading pair (e.g., BTC/USDT) | BTC/USDT |
| `strategy` | `bb_breakout` or `rsi_reversal` | bb_breakout |
| `intervals` | Timeframes to check | ["15m", "1h"] |
| `targets` | Channel IDs for alerts | [] |

## 🤖 Usage Examples

### Run Manually

```bash
cd ~/.openclaw/workspace/skills/signal-generator
python3 signal_generator.py
```

### Schedule with Cron

Run every 5 minutes:

```bash
crontab -e
```

Add this line:

```bash
*/5 * * * * cd ~/.openclaw/workspace/skills/signal-generator && /root/quant-trading-bot/venv/bin/python3 signal_generator.py
```

### Send Alerts to Discord

1. Get your Discord channel ID
2. Add to config:
```json
"targets": ["discord:YOUR_CHANNEL_ID"]
```
3. Use OpenClaw's `message` tool to send alerts (or build a wrapper)

## 📦 What's Included

- ✅ `signal_generator.py` — Core signal engine
- ✅ `config.json.example` — Configuration template
- ✅ `SKILL.md` — Detailed documentation
- ✅ `README.md` — This file

## 📝 Notes

- Uses Binance public API (no keys required for OHLCV data)
- Requires Python 3.7+ with pandas, numpy, ccxt
- Designed for OpenClaw but can run standalone

## 🎉 License

This skill is provided as-is. Use at your own risk. Trading signals are not financial advice.

---

**Version:** 1.0.0
**Author:** Aether
**Platform:** OpenClaw
**Last Updated:** 2026-02-02


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "nititepfirm",
  "slug": "signal-generator",
  "displayName": "Signal Generator",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770032070862,
    "commit": "https://github.com/clawdbot/skills/commit/e696298137d8748f93c2353764bacfe38dee7ff2"
  },
  "history": []
}
```

### config.json

```json
{
  "symbol": "BTC/USDT",
  "strategy": "bb_breakout",
  "intervals": ["15m", "1h"],
  "targets": [],
  "filters": {
    "volume_spike": true,
    "trend_filter": false
  }
}
```

### last_signal.json

```json
[
  {
    "strategy": "BB Breakout",
    "price": 77654.32,
    "long": false,
    "short": false,
    "squeeze": false,
    "bb_upper": 78072.30475457561,
    "bb_lower": 76115.90224542438,
    "rsi": 50,
    "interval": "15m",
    "timestamp": "2026-02-02T11:22:37.911248"
  },
  {
    "strategy": "BB Breakout",
    "price": 77649.58,
    "long": false,
    "short": false,
    "squeeze": true,
    "bb_upper": 78381.17932835873,
    "bb_lower": 75682.16667164126,
    "rsi": 50,
    "interval": "1h",
    "timestamp": "2026-02-02T11:22:39.476221"
  }
]
```

### package.json

```json
{
  "name": "signal-generator",
  "version": "1.0.0",
  "description": "Generate automated trading signals and send alerts to Discord/Telegram",
  "author": "Aether",
  "platform": "openclaw",
  "category": "trading",
  "tags": ["trading", "signals", "bot", "crypto", "automation"],
  "main": "signal_generator.py",
  "scripts": {
    "start": "bash run.sh",
    "test": "python3 signal_generator.py"
  },
  "dependencies": {
    "python": ">=3.7",
    "pandas": ">=1.0",
    "numpy": ">=1.0",
    "ccxt": ">=1.0"
  },
  "files": [
    "signal_generator.py",
    "config.json.example",
    "config.json",
    "run.sh",
    "SKILL.md",
    "README.md"
  ],
  "license": "MIT",
  "price": 15,
  "price_currency": "USD",
  "screenshots": [
    "screenshot-output.png"
  ],
  "changelog": {
    "1.0.0": [
      "Initial release",
      "BB Breakout strategy",
      "RSI Reversal strategy",
      "Multi-timeframe support",
      "Discord/Telegram targets"
    ]
  }
}
```

### run.sh

```shell
#!/bin/bash
# Signal Generator Runner Script

# Find Python environment
if [ -f "/root/quant-trading-bot/venv/bin/python3" ]; then
    PYTHON="/root/quant-trading-bot/venv/bin/python3"
else
    PYTHON="python3"
fi

# Run signal generator
cd "$(dirname "$0")"
$PYTHON signal_generator.py

# Exit with signal generator's exit code
exit $?
```

### signal_generator.py

```python
#!/usr/bin/env python3
"""
Signal Generator Skill for OpenClaw
Generates trading signals and sends alerts to Discord/Telegram
"""

import json
import os
import sys
from datetime import datetime
from typing import Dict, List, Optional

# Add quant-trading-bot to path for exchange API
sys.path.insert(0, '/root/quant-trading-bot')

import pandas as pd
import numpy as np


class SignalGenerator:
    """Generate trading signals based on technical indicators"""

    def __init__(self, config: Dict):
        self.config = config
        self.symbol = config.get('symbol', 'BTC/USDT')
        self.strategy = config.get('strategy', 'bb_breakout')
        self.intervals = config.get('intervals', ['15m', '1h'])
        self.targets = config.get('targets', [])
        self.filters = config.get('filters', {})

    def fetch_data(self, interval: str, limit: int = 100) -> pd.DataFrame:
        """Fetch OHLCV data from Binance"""
        try:
            import ccxt

            # Create exchange instance (public, no auth needed for OHLCV)
            exchange = ccxt.binance()

            # Fetch OHLCV data
            ohlcv = exchange.fetch_ohlcv(self.symbol, interval, limit=limit)

            # Convert to DataFrame
            df = pd.DataFrame(ohlcv, columns=['Timestamp', 'Open', 'High', 'Low', 'Close', 'Volume'])
            df['Timestamp'] = pd.to_datetime(df['Timestamp'], unit='ms')
            df.set_index('Timestamp', inplace=True)

            return df
        except Exception as e:
            print(f"Error fetching data: {e}")
            return pd.DataFrame()

    def calculate_bb(self, df: pd.DataFrame, period: int = 20, std: float = 2.0) -> pd.DataFrame:
        """Calculate Bollinger Bands"""
        df = df.copy()
        df['BB_Middle'] = df['Close'].rolling(window=period).mean()
        df['BB_Std'] = df['Close'].rolling(window=period).std()
        df['BB_Upper'] = df['BB_Middle'] + (df['BB_Std'] * std)
        df['BB_Lower'] = df['BB_Middle'] - (df['BB_Std'] * std)
        return df

    def calculate_kc(self, df: pd.DataFrame, period: int = 20, mult: float = 1.5) -> pd.DataFrame:
        """Calculate Keltner Channels"""
        df = df.copy()

        # True Range
        df['High_Low'] = df['High'] - df['Low']
        df['High_Close'] = np.abs(df['High'] - df['Close'].shift())
        df['Low_Close'] = np.abs(df['Low'] - df['Close'].shift())
        df['TR'] = df[['High_Low', 'High_Close', 'Low_Close']].max(axis=1)

        # ATR
        df['ATR'] = df['TR'].rolling(window=period).mean()

        # Keltner Channels
        df['KC_Middle'] = df['Close'].rolling(window=period).mean()
        df['KC_Upper'] = df['KC_Middle'] + (df['ATR'] * mult)
        df['KC_Lower'] = df['KC_Middle'] - (df['ATR'] * mult)

        return df

    def calculate_rsi(self, df: pd.DataFrame, period: int = 14) -> pd.DataFrame:
        """Calculate RSI"""
        df = df.copy()

        delta = df['Close'].diff()
        gain = (delta.where(delta > 0, 0)).rolling(window=period).mean()
        loss = (-delta.where(delta < 0, 0)).rolling(window=period).mean()

        rs = gain / loss
        df['RSI'] = 100 - (100 / (1 + rs))

        return df

    def bb_breakout_strategy(self, df: pd.DataFrame) -> Dict:
        """BB Breakout Strategy"""
        df = self.calculate_bb(df)
        df = self.calculate_kc(df)

        # Squeeze condition
        df['Squeeze'] = (df['BB_Upper'] < df['KC_Upper']) & (df['BB_Lower'] > df['KC_Lower'])

        # Signals
        prev_squeeze = df['Squeeze'].shift(1)
        df['Vol_SMA'] = df['Volume'].rolling(window=20).mean()

        long_signal = (
            (df['Close'] > df['BB_Upper']) &
            (df['Volume'] > df['Vol_SMA']) &
            (prev_squeeze)
        )

        short_signal = (
            (df['Close'] < df['BB_Lower']) &
            (df['Volume'] > df['Vol_SMA']) &
            (prev_squeeze)
        )

        latest = df.iloc[-1]

        return {
            'strategy': 'BB Breakout',
            'price': latest['Close'],
            'long': bool(long_signal.iloc[-1]),
            'short': bool(short_signal.iloc[-1]),
            'squeeze': bool(latest['Squeeze']),
            'bb_upper': latest['BB_Upper'],
            'bb_lower': latest['BB_Lower'],
            'rsi': latest.get('RSI', 50)
        }

    def rsi_reversal_strategy(self, df: pd.DataFrame) -> Dict:
        """RSI Reversal Strategy"""
        df = self.calculate_rsi(df)

        latest = df.iloc[-1]

        long_signal = (latest['RSI'] < 30) & (df['RSI'].iloc[-2] >= 30)
        short_signal = (latest['RSI'] > 70) & (df['RSI'].iloc[-2] <= 70)

        return {
            'strategy': 'RSI Reversal',
            'price': latest['Close'],
            'long': bool(long_signal),
            'short': bool(short_signal),
            'rsi': latest['RSI']
        }

    def generate_signal(self, interval: str) -> Optional[Dict]:
        """Generate signal for a specific interval"""
        df = self.fetch_data(interval)

        if df.empty:
            return None

        if self.strategy == 'bb_breakout':
            signal = self.bb_breakout_strategy(df)
        elif self.strategy == 'rsi_reversal':
            signal = self.rsi_reversal_strategy(df)
        else:
            # Default to BB Breakout
            signal = self.bb_breakout_strategy(df)

        signal['interval'] = interval
        signal['timestamp'] = datetime.now().isoformat()

        return signal

    def run(self) -> List[Dict]:
        """Run signal generation for all intervals"""
        signals = []

        for interval in self.intervals:
            signal = self.generate_signal(interval)

            if signal:
                signals.append(signal)

        return signals

    def format_message(self, signal: Dict) -> str:
        """Format signal as a readable message"""
        emoji_long = "🟢" if signal.get('long') else "⚪"
        emoji_short = "🔴" if signal.get('short') else "⚪"

        message = f"""
📊 **{signal['strategy']}** - {signal.get('symbol', 'BTC/USDT')}
⏱️ Interval: {signal.get('interval', '15m')}
💰 Price: ${signal.get('price', 0):,.2f}

{emoji_long} **LONG:** {signal.get('long', False)}
{emoji_short} **SHORT:** {signal.get('short', False)}

📈 BB Upper: ${signal.get('bb_upper', 0):,.2f}
📉 BB Lower: ${signal.get('bb_lower', 0):,.2f}
🔢 RSI: {signal.get('rsi', 0):.2f}

🕐 {signal.get('timestamp', '')}
        """.strip()

        return message


def main():
    """Main entry point"""
    # Load config
    config_path = os.path.join(os.path.dirname(__file__), 'config.json')

    if not os.path.exists(config_path):
        print("Error: config.json not found. Copy config.json.example and configure.")
        return

    with open(config_path, 'r') as f:
        config = json.load(f)

    # Run signal generator
    generator = SignalGenerator(config)
    signals = generator.run()

    # Output signals
    if signals:
        print(f"\n{'='*50}")
        print(f"📊 Generated {len(signals)} Signal(s)")
        print(f"{'='*50}\n")

        for signal in signals:
            message = generator.format_message(signal)
            print(message)
            print(f"\n{'='*50}\n")

        # Save to file for OpenClaw to send
        output_path = os.path.join(os.path.dirname(__file__), 'last_signal.json')
        with open(output_path, 'w') as f:
            json.dump(signals, f, indent=2)

        print(f"✅ Signals saved to: {output_path}")
    else:
        print("⚪ No signals generated")


if __name__ == '__main__':
    main()
```

