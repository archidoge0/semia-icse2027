---
name: bybit-orderbook-backtester
description: >
  Download, process, and backtest ByBit derivatives historical order book data. Use this skill when
  the user wants to: (1) download historical order book snapshots from ByBit's derivatives history-data
  page using Selenium automation, (2) process/unzip ob500 JSONL files and filter to depth 50, (3) run
  any of 10 order-book-based trading strategies (Order Book Imbalance, Breakout, False Breakout,
  Scalping, Momentum, Reversal, Spoofing Detection, Optimal Execution, Market Making, Latency
  Arbitrage) against the data, or (4) generate full backtest performance reports with PnL, Sharpe
  ratio, win rate, max drawdown, and strategy comparison. Triggers on: "bybit order book", "order book
  backtest", "download bybit data", "ob500", "order book imbalance", "spoofing detection strategy",
  "market making backtest", "crypto order book", "depth of book backtest", "bybit historical data".
---

# ByBit Order Book Backtester

End-to-end pipeline: download → process → backtest → report.

## Dependencies

```bash
pip install undetected-chromedriver selenium pandas numpy pyarrow --break-system-packages
```

Chrome/Chromium must be installed for Selenium.

## Workflow

The pipeline has 3 stages. Run them sequentially, or skip to later stages if data is already available.

### Stage 1: Download Order Book Data

Prompt the user for:
- **Symbol** (default: BTCUSDT)
- **Date range** (default: last 30 days)

Run `scripts/download_orderbook.py`:

```bash
python scripts/download_orderbook.py \
  --symbol BTCUSDT \
  --start 2024-06-01 --end 2024-06-30 \
  --output ./data/raw
```

Key details:
- Downloads from `https://www.bybit.com/derivatives/en/history-data`
- Automatically chunks into 7-day windows (ByBit's limit)
- Uses `undetected-chromedriver` for Cloudflare bypass
- Outputs: ZIP files in `./data/raw/` named `{date}_{symbol}_ob500.data.zip`
- For data format details: see `references/bybit_data_format.md`

**If Selenium fails** (Cloudflare blocks, UI changes): Instruct the user to manually download from the ByBit page and place ZIPs in `./data/raw/`.

### Stage 2: Process & Filter to Depth 50

Run `scripts/process_orderbook.py`:

```bash
python scripts/process_orderbook.py \
  --input ./data/raw \
  --output ./data/processed \
  --depth 50 \
  --sample-interval 1s
```

What it does:
- Reads JSONL from ZIPs (each line = full 500-level L2 snapshot)
- Filters to top 50 bid/ask levels
- Computes derived features: mid_price, spread, volume_imbalance, microprice
- Optionally downsamples (e.g., `1s`, `5s`, `1min`) — recommended for faster backtests
- Outputs: Parquet files in `./data/processed/`

**Without downsampling**: ~860K snapshots/day, ~300 MB Parquet per day per symbol.
**With 1s downsampling**: ~86K snapshots/day, ~5 MB per day — much more practical.

### Stage 3: Backtest Strategies

Run `scripts/backtest.py`:

```bash
# Run all 10 strategies
python scripts/backtest.py \
  --input ./data/processed/BTCUSDT_ob50.parquet \
  --output ./reports

# Run specific strategies
python scripts/backtest.py \
  --input ./data/processed/BTCUSDT_ob50.parquet \
  --strategies imbalance,breakout,market_making \
  --output ./reports

# Quick test with limited rows
python scripts/backtest.py \
  --input ./data/processed/BTCUSDT_ob50.parquet \
  --max-rows 100000 \
  --output ./reports
```

Strategy keys: `imbalance`, `breakout`, `false_breakout`, `scalping`, `momentum`, `reversal`, `spoofing`, `optimal_execution`, `market_making`, `latency_arb`

Outputs in `./reports/`:
- `{SYMBOL}_backtest_report.json` — Full results with equity curves
- `{SYMBOL}_backtest_report.md` — Comparison table and detailed metrics

Report metrics per strategy: total trades, winners/losers, win rate, cumulative PnL, Sharpe ratio, max drawdown (absolute and %), avg PnL per trade, avg hold time, profit factor, best/worst trade, equity curve.

For strategy logic and tunable parameters: see `references/strategies.md`

## Customization

To modify strategy parameters, edit the `__init__` method of any strategy class in `scripts/backtest.py`. Each strategy's `self.params` dict contains all tunables.

To add a new strategy:
1. Subclass `Strategy` in `scripts/backtest.py`
2. Implement `on_snapshot(self, row, idx, df)` with entry/exit logic
3. Register in `STRATEGY_MAP`

## Troubleshooting

**Selenium can't load ByBit page**: ByBit uses Cloudflare. Ensure `undetected-chromedriver` is up to date. Try `--no-headless` to debug visually. Fall back to manual download.

**Out of memory on processing**: Use `--sample-interval 1s` or larger. Process one day at a time.

**No trades generated**: Strategy thresholds may be too tight for the data period. Relax parameters (lower thresholds, shorter lookbacks) in `references/strategies.md`.

## [Additional Markdown]

### bybit_data_format.md

# ByBit Order Book Data Reference

## Data Sources

**Order book snapshots** are only available from the JavaScript-rendered page:
```
https://www.bybit.com/derivatives/en/history-data
```

**Trade data** (not order book) is available from the open file server:
```
https://public.bybit.com/trading/{SYMBOL}/{SYMBOL}{YYYY-MM-DD}.csv.gz
```

## Download Constraints

- Max **7 calendar days** per download request
- Max **5 symbols** selected simultaneously
- Page uses **Cloudflare protection** — requires undetected-chromedriver or similar
- No authentication required

## Raw File Format

Filename pattern: `{YYYY-MM-DD}_{SYMBOL}_ob500.data.zip`

Inside each ZIP: a single `.data` file in **JSONL format** (one JSON object per line).

### JSONL Schema

```json
{
  "topic": "orderbook.500.BTCUSDT",
  "type": "snapshot",
  "ts": 1725321601755,
  "data": {
    "s": "BTCUSDT",
    "b": [["59116.70", "9.490"], ...],
    "a": [["59116.80", "6.618"], ...],
    "u": 28259371,
    "seq": 231805146756
  },
  "cts": 1725321601749
}
```

### Fields

| Field | Type | Description |
|-------|------|-------------|
| `ts` | int | System timestamp (ms epoch) |
| `cts` | int | Matching engine timestamp (ms epoch, more accurate) |
| `data.s` | str | Symbol |
| `data.b` | array | Bids, descending by price. Each: `["price", "size"]` |
| `data.a` | array | Asks, ascending by price. Each: `["price", "size"]` |
| `data.u` | int | Update ID |
| `data.seq` | int | Cross-sequence number |

### Important Notes

- Prices and sizes are **strings** — convert with `float()` or `Decimal()`
- Snapshots at ~**100ms** intervals (~860,000/day)
- Bids sorted **descending** (index 0 = best bid)
- Asks sorted **ascending** (index 0 = best ask)
- `cts` is preferred for time-series alignment

## Storage Estimates

| Depth | Per Day (compressed) | Per Day (Parquet) | Per Month |
|-------|---------------------|-------------------|-----------|
| 500 (raw) | ~1 GB | ~3 GB | ~30 GB |
| 50 (filtered) | N/A | ~300 MB | ~9 GB |
| 50 @ 1s sample | N/A | ~5 MB | ~150 MB |

## Processed Parquet Schema

After `process_orderbook.py`, columns include:

- `timestamp`, `cts`, `symbol`
- `bid_price_0` through `bid_price_49`, `bid_size_0` through `bid_size_49`
- `ask_price_0` through `ask_price_49`, `ask_size_0` through `ask_size_49`
- `best_bid`, `best_ask`, `mid_price`, `spread`, `spread_bps`
- `total_bid_volume`, `total_ask_volume`, `volume_imbalance`
- `microprice`

### strategies.md

# Strategy Reference

## Quick Reference

| # | Strategy | Key Signal | Default Hold | Best Market |
|---|----------|-----------|--------------|-------------|
| 1 | Order Book Imbalance | volume_imbalance > 0.3 | Until reversal | Trending |
| 2 | Breakout | Price > lookback high + 0.1% | 50 snapshots | Volatile |
| 3 | False Breakout | Breakout reversal + absorption | 30 snapshots | Range-bound |
| 4 | Scalping | Microprice divergence | TP/SL (2/3 bps) | Tight spread |
| 5 | Momentum | Sustained price + imbalance | 80 snapshots | Strong trend |
| 6 | Reversal | Overextension + contrary imbalance | 60 snapshots | Mean-reverting |
| 7 | Spoofing Detection | Volume spike then vanish | 40 snapshots | Manipulated |
| 8 | Optimal Execution | Favorable imbalance windows | TWAP slices | Any |
| 9 | Market Making | Spread capture + inventory | TP/SL (1/5 bps) | Low vol |
| 10 | Latency Arbitrage | Microprice ≠ mid (>1.5 bps) | 10 snapshots | Fast-moving |

## Tunable Parameters

### 1. Order Book Imbalance
- `imbalance_threshold` (0.3): Min absolute imbalance to trigger entry. Range: 0.1–0.6.
- `exit_imbalance` (0.0): Close when imbalance crosses this toward zero.
- `lookback` (20): Warmup period.
- `cooldown` (10): Min snapshots between trades.

### 2. Breakout
- `lookback` (100): Window for high/low calculation.
- `breakout_pct` (0.001): Price move beyond high/low as fraction. 0.001 = 0.1%.
- `hold_periods` (50): Fixed holding period in snapshots.
- `volume_confirm_ratio` (1.5): Bid volume must exceed this × average to confirm.

### 3. False Breakout
- `lookback` (100): Window for support/resistance.
- `breakout_pct` (0.0008): Threshold to detect initial breakout.
- `reversal_pct` (0.0003): Not used directly; reversal detected when price returns inside range.
- `absorption_ratio` (2.0): Opposing volume must be this × supporting volume.
- `hold_periods` (30): Fixed holding period.

### 4. Scalping
- `microprice_threshold` (0.0002): Min microprice-to-mid divergence as fraction.
- `take_profit_bps` (2.0): Exit on this many bps profit.
- `stop_loss_bps` (3.0): Exit on this many bps loss.
- `min_spread_bps` (0.5): Only trade when spread < 5× this value.
- `cooldown` (5): Min snapshots between trades.

### 5. Momentum Trading
- `lookback` (50): Window for momentum calculation.
- `momentum_threshold` (0.0005): Min price change over lookback.
- `exit_reversal_pct` (0.3): Close if recent imbalance reverses beyond this.
- `hold_periods` (80): Max holding period.

### 6. Reversal Trading
- `lookback` (100): Window for mean calculation.
- `overextension_pct` (0.002): Price deviation from mean to trigger.
- `imbalance_extreme` (0.5): Min contrary imbalance to confirm reversal.
- `hold_periods` (60): Max holding period.
- `stop_loss_pct` (0.003): Hard stop loss as fraction.

### 7. Spoofing Detection
- `volume_spike_ratio` (3.0): Volume must exceed this × average to flag as potential spoof.
- `disappearance_ratio` (0.3): Volume must drop to this × previous to confirm spoof removal.
- `lookback` (20): Window for average volume.
- `hold_periods` (40): Fixed holding period.
- `cooldown` (15): Min snapshots between trades.

### 8. Optimal Execution
- `total_slices` (10): Number of execution slices.
- `slice_interval` (50): Target snapshots between slices (TWAP baseline).
- `favorable_imbalance` (0.1): Execute early when imbalance favors direction.
- `direction` ("buy"): "buy" or "sell".

### 9. Market Making
- `quote_offset_bps` (1.5): Distance from mid to post quotes.
- `take_profit_bps` (1.0): Exit on profit.
- `stop_loss_bps` (5.0): Exit on loss.
- `max_inventory` (3): Max directional exposure.
- `rebalance_threshold` (2): Inventory level triggering skew.
- `cooldown` (3): Min snapshots between trades.

### 10. Latency Arbitrage
- `divergence_bps` (1.5): Min microprice-to-mid divergence in bps.
- `hold_periods` (10): Very short hold — exploit stale quote.
- `cooldown` (8): Min snapshots between trades.
- `min_volume_ratio` (1.2): Not currently enforced; for future volume confirmation.

## Extending Strategies

To add a new strategy:
1. Subclass `Strategy` in `backtest.py`
2. Implement `on_snapshot(self, row, idx, df)`
3. Use `self.open_long()`, `self.open_short()`, `self.close_position()`
4. Register in `STRATEGY_MAP` dict


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "davidm413",
  "slug": "bybit-order-book",
  "displayName": "bybit-order-book",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770481881141,
    "commit": "https://github.com/openclaw/skills/commit/b428b675706e970b0e74ef0921d279d11cb8322f"
  },
  "history": []
}
```

### backtest.py

```python
#!/usr/bin/env python3
"""
ByBit Order Book Backtesting Engine

Runs 10 order-book-based trading strategies against processed Parquet data
and produces a full performance report for each.

Strategies:
  1. Order Book Imbalance
  2. Breakout
  3. False Breakout
  4. Scalping
  5. Momentum Trading
  6. Reversal Trading
  7. Spoofing Detection
  8. Optimal Execution
  9. Market Making
 10. Latency Arbitrage

Usage:
    python backtest.py --input ./data/processed/BTCUSDT_ob50.parquet --output ./reports
    python backtest.py --input ./data/processed/BTCUSDT_ob50.parquet --strategies imbalance,breakout
"""

import argparse
import json
import os
import sys
import warnings
from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from datetime import timedelta
from typing import List, Optional

warnings.filterwarnings("ignore")

try:
    import pandas as pd
    import numpy as np
except ImportError:
    print("ERROR: Missing dependencies. Install with:")
    print("  pip install pandas numpy pyarrow --break-system-packages")
    sys.exit(1)


# =============================================================================
# Trade & Performance Tracking
# =============================================================================

@dataclass
class Trade:
    entry_time: pd.Timestamp
    exit_time: Optional[pd.Timestamp]
    side: str  # "long" or "short"
    entry_price: float
    exit_price: float = 0.0
    size: float = 1.0
    pnl: float = 0.0
    is_open: bool = True

    def close(self, exit_price: float, exit_time: pd.Timestamp):
        self.exit_price = exit_price
        self.exit_time = exit_time
        self.is_open = False
        if self.side == "long":
            self.pnl = (self.exit_price - self.entry_price) * self.size
        else:
            self.pnl = (self.entry_price - self.exit_price) * self.size

    @property
    def hold_time(self) -> Optional[timedelta]:
        if self.exit_time and self.entry_time:
            return self.exit_time - self.entry_time
        return None


def compute_performance(trades: List[Trade], strategy_name: str) -> dict:
    """Compute full performance metrics from a list of trades."""
    closed = [t for t in trades if not t.is_open]

    if not closed:
        return {
            "strategy": strategy_name,
            "total_trades": 0,
            "win_rate": 0.0,
            "cumulative_pnl": 0.0,
            "sharpe_ratio": 0.0,
            "max_drawdown": 0.0,
            "max_drawdown_pct": 0.0,
            "avg_pnl_per_trade": 0.0,
            "avg_hold_time": "N/A",
            "profit_factor": 0.0,
            "best_trade": 0.0,
            "worst_trade": 0.0,
        }

    pnls = [t.pnl for t in closed]
    cumulative = np.cumsum(pnls)
    winners = [p for p in pnls if p > 0]
    losers = [p for p in pnls if p <= 0]

    # Sharpe ratio (annualized, assuming ~8640 100ms snapshots per 15min)
    pnl_series = pd.Series(pnls)
    if pnl_series.std() > 0:
        sharpe = (pnl_series.mean() / pnl_series.std()) * np.sqrt(252 * 24 * 4)  # ~15min periods in a year
    else:
        sharpe = 0.0

    # Max drawdown
    running_max = np.maximum.accumulate(cumulative)
    drawdowns = running_max - cumulative
    max_dd = float(drawdowns.max()) if len(drawdowns) > 0 else 0.0
    max_dd_pct = (max_dd / running_max[drawdowns.argmax()]) * 100 if running_max[drawdowns.argmax()] > 0 else 0.0

    # Average hold time
    hold_times = [t.hold_time for t in closed if t.hold_time is not None]
    avg_hold = str(sum(hold_times, timedelta()) / len(hold_times)) if hold_times else "N/A"

    # Profit factor
    gross_profit = sum(winners) if winners else 0.0
    gross_loss = abs(sum(losers)) if losers else 0.0
    profit_factor = gross_profit / gross_loss if gross_loss > 0 else float("inf") if gross_profit > 0 else 0.0

    return {
        "strategy": strategy_name,
        "total_trades": len(closed),
        "winners": len(winners),
        "losers": len(losers),
        "win_rate": len(winners) / len(closed) * 100,
        "cumulative_pnl": float(cumulative[-1]),
        "sharpe_ratio": round(sharpe, 3),
        "max_drawdown": round(max_dd, 4),
        "max_drawdown_pct": round(max_dd_pct, 2),
        "avg_pnl_per_trade": round(float(pnl_series.mean()), 4),
        "avg_hold_time": avg_hold,
        "profit_factor": round(profit_factor, 3),
        "best_trade": round(max(pnls), 4),
        "worst_trade": round(min(pnls), 4),
        "equity_curve": cumulative.tolist(),
    }


# =============================================================================
# Base Strategy
# =============================================================================

class Strategy(ABC):
    """Base class for all order book strategies."""

    def __init__(self, name: str, params: dict = None):
        self.name = name
        self.params = params or {}
        self.trades: List[Trade] = []
        self.position: Optional[Trade] = None

    def open_long(self, price: float, time: pd.Timestamp, size: float = 1.0):
        if self.position is None:
            self.position = Trade(entry_time=time, exit_time=None, side="long", entry_price=price, size=size)

    def open_short(self, price: float, time: pd.Timestamp, size: float = 1.0):
        if self.position is None:
            self.position = Trade(entry_time=time, exit_time=None, side="short", entry_price=price, size=size)

    def close_position(self, price: float, time: pd.Timestamp):
        if self.position is not None:
            self.position.close(price, time)
            self.trades.append(self.position)
            self.position = None

    @abstractmethod
    def on_snapshot(self, row: pd.Series, idx: int, df: pd.DataFrame):
        """Process a single order book snapshot. Implement trading logic here."""
        pass

    def run(self, df: pd.DataFrame) -> dict:
        """Run the strategy over the entire dataset."""
        print(f"  Running: {self.name}...")
        for idx in range(len(df)):
            self.on_snapshot(df.iloc[idx], idx, df)

        # Force-close any open position at the end
        if self.position is not None:
            last = df.iloc[-1]
            self.close_position(last["mid_price"], last["timestamp"])

        result = compute_performance(self.trades, self.name)
        print(f"    Trades: {result['total_trades']}, PnL: {result['cumulative_pnl']:.4f}, "
              f"Win Rate: {result['win_rate']:.1f}%, Sharpe: {result['sharpe_ratio']}")
        return result


# =============================================================================
# Strategy Implementations
# =============================================================================

class OrderBookImbalanceStrategy(Strategy):
    """
    Trades based on bid/ask volume imbalance.
    Long when bids >> asks (buying pressure), short when asks >> bids.
    """

    def __init__(self):
        super().__init__("Order Book Imbalance", {
            "imbalance_threshold": 0.3,
            "exit_imbalance": 0.0,
            "lookback": 20,
            "cooldown": 10,
        })
        self.last_trade_idx = -100

    def on_snapshot(self, row, idx, df):
        if idx < self.params["lookback"]:
            return
        if idx - self.last_trade_idx < self.params["cooldown"]:
            return

        imb = row.get("volume_imbalance", 0.0)
        threshold = self.params["imbalance_threshold"]

        # Close on imbalance reversal
        if self.position is not None:
            if self.position.side == "long" and imb < self.params["exit_imbalance"]:
                self.close_position(row["mid_price"], row["timestamp"])
                self.last_trade_idx = idx
            elif self.position.side == "short" and imb > -self.params["exit_imbalance"]:
                self.close_position(row["mid_price"], row["timestamp"])
                self.last_trade_idx = idx
            return

        # Entry signals
        if imb > threshold:
            self.open_long(row["best_ask"], row["timestamp"])
            self.last_trade_idx = idx
        elif imb < -threshold:
            self.open_short(row["best_bid"], row["timestamp"])
            self.last_trade_idx = idx


class BreakoutStrategy(Strategy):
    """
    Detects when price breaks through a support/resistance level defined
    by order book depth concentration. Enters in breakout direction.
    """

    def __init__(self):
        super().__init__("Breakout", {
            "lookback": 100,
            "breakout_pct": 0.001,  # 0.1% price move
            "hold_periods": 50,
            "volume_confirm_ratio": 1.5,
        })
        self.entry_idx = 0

    def on_snapshot(self, row, idx, df):
        lb = self.params["lookback"]
        if idx < lb:
            return

        # Close after hold period
        if self.position is not None:
            if idx - self.entry_idx >= self.params["hold_periods"]:
                self.close_position(row["mid_price"], row["timestamp"])
            return

        window = df.iloc[idx - lb:idx]
        high = window["best_ask"].max()
        low = window["best_bid"].min()
        mid = row["mid_price"]

        # Breakout above resistance
        if mid > high * (1 + self.params["breakout_pct"]):
            if row["total_bid_volume"] > window["total_bid_volume"].mean() * self.params["volume_confirm_ratio"]:
                self.open_long(row["best_ask"], row["timestamp"])
                self.entry_idx = idx

        # Breakout below support
        elif mid < low * (1 - self.params["breakout_pct"]):
            if row["total_ask_volume"] > window["total_ask_volume"].mean() * self.params["volume_confirm_ratio"]:
                self.open_short(row["best_bid"], row["timestamp"])
                self.entry_idx = idx


class FalseBreakoutStrategy(Strategy):
    """
    Fades breakouts that fail — price breaks a level but quickly reverses,
    indicated by absorption (large resting orders) in the book.
    """

    def __init__(self):
        super().__init__("False Breakout", {
            "lookback": 100,
            "breakout_pct": 0.0008,
            "reversal_pct": 0.0003,
            "hold_periods": 30,
            "absorption_ratio": 2.0,
        })
        self.breakout_detected = None
        self.breakout_idx = 0
        self.entry_idx = 0

    def on_snapshot(self, row, idx, df):
        lb = self.params["lookback"]
        if idx < lb:
            return

        # Close after hold period
        if self.position is not None:
            if idx - self.entry_idx >= self.params["hold_periods"]:
                self.close_position(row["mid_price"], row["timestamp"])
            return

        window = df.iloc[idx - lb:idx]
        high = window["best_ask"].max()
        low = window["best_bid"].min()
        mid = row["mid_price"]

        # Detect breakout
        if self.breakout_detected is None:
            if mid > high * (1 + self.params["breakout_pct"]):
                self.breakout_detected = "up"
                self.breakout_idx = idx
            elif mid < low * (1 - self.params["breakout_pct"]):
                self.breakout_detected = "down"
                self.breakout_idx = idx
        else:
            # Check for false breakout (reversal within next few snapshots)
            periods_since = idx - self.breakout_idx
            if periods_since > 20:
                self.breakout_detected = None
                return

            if self.breakout_detected == "up" and mid < high:
                # False upside breakout — go short (fade)
                if row["total_ask_volume"] > row["total_bid_volume"] * self.params["absorption_ratio"]:
                    self.open_short(row["best_bid"], row["timestamp"])
                    self.entry_idx = idx
                    self.breakout_detected = None

            elif self.breakout_detected == "down" and mid > low:
                # False downside breakout — go long (fade)
                if row["total_bid_volume"] > row["total_ask_volume"] * self.params["absorption_ratio"]:
                    self.open_long(row["best_ask"], row["timestamp"])
                    self.entry_idx = idx
                    self.breakout_detected = None


class ScalpingStrategy(Strategy):
    """
    Ultra-short-term strategy exploiting bid-ask bounce.
    Enters on microprice signal and exits on small profit or tight stop.
    """

    def __init__(self):
        super().__init__("Scalping", {
            "microprice_threshold": 0.0002,
            "take_profit_bps": 2.0,
            "stop_loss_bps": 3.0,
            "min_spread_bps": 0.5,
            "cooldown": 5,
        })
        self.last_trade_idx = -100

    def on_snapshot(self, row, idx, df):
        if idx - self.last_trade_idx < self.params["cooldown"]:
            if self.position is None:
                return

        spread_bps = row.get("spread_bps", 100)
        mid = row["mid_price"]

        # Check exits
        if self.position is not None:
            pnl_bps = 0
            if self.position.side == "long":
                pnl_bps = (mid - self.position.entry_price) / self.position.entry_price * 10000
            else:
                pnl_bps = (self.position.entry_price - mid) / self.position.entry_price * 10000

            if pnl_bps >= self.params["take_profit_bps"] or pnl_bps <= -self.params["stop_loss_bps"]:
                self.close_position(mid, row["timestamp"])
                self.last_trade_idx = idx
            return

        # Only scalp in tight spread conditions
        if spread_bps > self.params["min_spread_bps"] * 5:
            return

        micro = row.get("microprice", mid)
        micro_signal = (micro - mid) / mid

        if micro_signal > self.params["microprice_threshold"]:
            self.open_long(row["best_ask"], row["timestamp"])
            self.last_trade_idx = idx
        elif micro_signal < -self.params["microprice_threshold"]:
            self.open_short(row["best_bid"], row["timestamp"])
            self.last_trade_idx = idx


class MomentumTradingStrategy(Strategy):
    """
    Detects momentum from order flow — sustained directional pressure
    in the book over a lookback window.
    """

    def __init__(self):
        super().__init__("Momentum Trading", {
            "lookback": 50,
            "momentum_threshold": 0.0005,
            "exit_reversal_pct": 0.3,
            "hold_periods": 80,
        })
        self.entry_idx = 0

    def on_snapshot(self, row, idx, df):
        lb = self.params["lookback"]
        if idx < lb:
            return

        # Close after hold period or reversal
        if self.position is not None:
            if idx - self.entry_idx >= self.params["hold_periods"]:
                self.close_position(row["mid_price"], row["timestamp"])
                return
            window = df.iloc[idx - 10:idx]
            recent_imb = window["volume_imbalance"].mean()
            if self.position.side == "long" and recent_imb < -self.params["exit_reversal_pct"]:
                self.close_position(row["mid_price"], row["timestamp"])
            elif self.position.side == "short" and recent_imb > self.params["exit_reversal_pct"]:
                self.close_position(row["mid_price"], row["timestamp"])
            return

        window = df.iloc[idx - lb:idx]
        price_change = (row["mid_price"] - window["mid_price"].iloc[0]) / window["mid_price"].iloc[0]
        avg_imbalance = window["volume_imbalance"].mean()

        # Momentum up
        if price_change > self.params["momentum_threshold"] and avg_imbalance > 0.1:
            self.open_long(row["best_ask"], row["timestamp"])
            self.entry_idx = idx
        # Momentum down
        elif price_change < -self.params["momentum_threshold"] and avg_imbalance < -0.1:
            self.open_short(row["best_bid"], row["timestamp"])
            self.entry_idx = idx


class ReversalTradingStrategy(Strategy):
    """
    Mean-reversion strategy that detects overextension via book thinning
    and imbalance extremes, then trades the expected reversal.
    """

    def __init__(self):
        super().__init__("Reversal Trading", {
            "lookback": 100,
            "overextension_pct": 0.002,
            "imbalance_extreme": 0.5,
            "hold_periods": 60,
            "stop_loss_pct": 0.003,
        })
        self.entry_idx = 0

    def on_snapshot(self, row, idx, df):
        lb = self.params["lookback"]
        if idx < lb:
            return

        mid = row["mid_price"]

        # Close conditions
        if self.position is not None:
            if idx - self.entry_idx >= self.params["hold_periods"]:
                self.close_position(mid, row["timestamp"])
                return
            pnl_pct = 0
            if self.position.side == "long":
                pnl_pct = (mid - self.position.entry_price) / self.position.entry_price
            else:
                pnl_pct = (self.position.entry_price - mid) / self.position.entry_price
            if pnl_pct < -self.params["stop_loss_pct"]:
                self.close_position(mid, row["timestamp"])
            return

        window = df.iloc[idx - lb:idx]
        avg_mid = window["mid_price"].mean()
        deviation = (mid - avg_mid) / avg_mid
        imb = row.get("volume_imbalance", 0.0)

        # Overextended up + selling pressure building → short reversal
        if deviation > self.params["overextension_pct"] and imb < -self.params["imbalance_extreme"]:
            self.open_short(row["best_bid"], row["timestamp"])
            self.entry_idx = idx
        # Overextended down + buying pressure building → long reversal
        elif deviation < -self.params["overextension_pct"] and imb > self.params["imbalance_extreme"]:
            self.open_long(row["best_ask"], row["timestamp"])
            self.entry_idx = idx


class SpoofingDetectionStrategy(Strategy):
    """
    Detects potential spoofing: large resting orders that suddenly disappear
    before they can be filled, indicating fake liquidity. Trades the
    likely true direction after spoof removal.
    """

    def __init__(self):
        super().__init__("Spoofing Detection", {
            "volume_spike_ratio": 3.0,
            "disappearance_ratio": 0.3,
            "lookback": 20,
            "hold_periods": 40,
            "cooldown": 15,
        })
        self.prev_bid_vol = 0
        self.prev_ask_vol = 0
        self.entry_idx = 0
        self.last_trade_idx = -100

    def on_snapshot(self, row, idx, df):
        if idx < self.params["lookback"]:
            self.prev_bid_vol = row["total_bid_volume"]
            self.prev_ask_vol = row["total_ask_volume"]
            return

        if idx - self.last_trade_idx < self.params["cooldown"] and self.position is None:
            self.prev_bid_vol = row["total_bid_volume"]
            self.prev_ask_vol = row["total_ask_volume"]
            return

        bid_vol = row["total_bid_volume"]
        ask_vol = row["total_ask_volume"]
        window = df.iloc[idx - self.params["lookback"]:idx]
        avg_bid = window["total_bid_volume"].mean()
        avg_ask = window["total_ask_volume"].mean()

        # Close after hold
        if self.position is not None:
            if idx - self.entry_idx >= self.params["hold_periods"]:
                self.close_position(row["mid_price"], row["timestamp"])
            self.prev_bid_vol = bid_vol
            self.prev_ask_vol = ask_vol
            return

        # Detect bid-side spoof: large bids appeared then vanished
        if (self.prev_bid_vol > avg_bid * self.params["volume_spike_ratio"] and
                bid_vol < self.prev_bid_vol * self.params["disappearance_ratio"]):
            # Fake buy wall removed → price likely to drop
            self.open_short(row["best_bid"], row["timestamp"])
            self.entry_idx = idx
            self.last_trade_idx = idx

        # Detect ask-side spoof: large asks appeared then vanished
        elif (self.prev_ask_vol > avg_ask * self.params["volume_spike_ratio"] and
              ask_vol < self.prev_ask_vol * self.params["disappearance_ratio"]):
            # Fake sell wall removed → price likely to rise
            self.open_long(row["best_ask"], row["timestamp"])
            self.entry_idx = idx
            self.last_trade_idx = idx

        self.prev_bid_vol = bid_vol
        self.prev_ask_vol = ask_vol


class OptimalExecutionStrategy(Strategy):
    """
    TWAP/VWAP-inspired execution that splits a large order into slices,
    executing when the book shows favorable depth. Measures execution quality.
    """

    def __init__(self):
        super().__init__("Optimal Execution", {
            "total_slices": 10,
            "slice_interval": 50,  # snapshots between slices
            "favorable_imbalance": 0.1,
            "direction": "buy",  # simulates buying
        })
        self.slices_executed = 0
        self.slice_prices = []
        self.next_slice_idx = 50

    def on_snapshot(self, row, idx, df):
        if self.slices_executed >= self.params["total_slices"]:
            return

        if idx < self.next_slice_idx:
            return

        imb = row.get("volume_imbalance", 0.0)
        direction = self.params["direction"]

        # Execute slice when conditions are favorable
        favorable = (direction == "buy" and imb > self.params["favorable_imbalance"]) or \
                    (direction == "sell" and imb < -self.params["favorable_imbalance"])

        # Or just execute at the interval (TWAP baseline)
        if favorable or (idx - self.next_slice_idx > self.params["slice_interval"]):
            price = row["best_ask"] if direction == "buy" else row["best_bid"]
            self.slice_prices.append(price)

            # Model each slice as a round-trip trade for PnL tracking
            trade = Trade(
                entry_time=row["timestamp"],
                exit_time=row["timestamp"],
                side="long" if direction == "buy" else "short",
                entry_price=price,
                size=1.0 / self.params["total_slices"],
            )
            # Measure slippage against mid as PnL proxy
            if direction == "buy":
                trade.close(row["mid_price"], row["timestamp"])
            else:
                trade.close(row["mid_price"], row["timestamp"])
            self.trades.append(trade)

            self.slices_executed += 1
            self.next_slice_idx = idx + self.params["slice_interval"]

    def run(self, df):
        """Override to add execution quality metrics."""
        print(f"  Running: {self.name}...")
        for idx in range(len(df)):
            self.on_snapshot(df.iloc[idx], idx, df)

        result = compute_performance(self.trades, self.name)
        if self.slice_prices:
            vwap = np.mean(self.slice_prices)
            result["avg_execution_price"] = round(vwap, 4)
            result["execution_slices"] = self.slices_executed
        print(f"    Slices: {self.slices_executed}, Avg Price: {result.get('avg_execution_price', 'N/A')}")
        return result


class MarketMakingStrategy(Strategy):
    """
    Posts limit orders on both sides of the book, profiting from the spread.
    Uses order book depth to adjust quoting distance.
    """

    def __init__(self):
        super().__init__("Market Making", {
            "quote_offset_bps": 1.5,
            "take_profit_bps": 1.0,
            "stop_loss_bps": 5.0,
            "max_inventory": 3,
            "rebalance_threshold": 2,
            "cooldown": 3,
        })
        self.inventory = 0  # positive = long bias, negative = short bias
        self.last_trade_idx = -100

    def on_snapshot(self, row, idx, df):
        if idx - self.last_trade_idx < self.params["cooldown"] and self.position is None:
            return

        mid = row["mid_price"]
        spread_bps = row.get("spread_bps", 100)

        # Manage open position
        if self.position is not None:
            if self.position.side == "long":
                pnl_bps = (mid - self.position.entry_price) / self.position.entry_price * 10000
            else:
                pnl_bps = (self.position.entry_price - mid) / self.position.entry_price * 10000

            if pnl_bps >= self.params["take_profit_bps"] or pnl_bps <= -self.params["stop_loss_bps"]:
                if self.position.side == "long":
                    self.inventory -= 1
                else:
                    self.inventory += 1
                self.close_position(mid, row["timestamp"])
                self.last_trade_idx = idx
            return

        # Skip if spread is too wide (unfavorable for MM)
        if spread_bps > 10:
            return

        offset = self.params["quote_offset_bps"] / 10000
        imb = row.get("volume_imbalance", 0.0)

        # Skew quotes based on inventory
        if abs(self.inventory) < self.params["max_inventory"]:
            # More likely to get filled on the side with more flow
            if imb > 0.05 and self.inventory < self.params["rebalance_threshold"]:
                # Buying pressure → our ask more likely filled → go short (sell)
                self.open_short(mid * (1 + offset), row["timestamp"])
                self.inventory += 1
                self.last_trade_idx = idx
            elif imb < -0.05 and self.inventory > -self.params["rebalance_threshold"]:
                # Selling pressure → our bid more likely filled → go long (buy)
                self.open_long(mid * (1 - offset), row["timestamp"])
                self.inventory -= 1
                self.last_trade_idx = idx


class LatencyArbitrageStrategy(Strategy):
    """
    Exploits stale book quotes by detecting when the microprice diverges
    significantly from the mid price, indicating a book update lag.
    """

    def __init__(self):
        super().__init__("Latency Arbitrage", {
            "divergence_bps": 1.5,
            "hold_periods": 10,
            "cooldown": 8,
            "min_volume_ratio": 1.2,
        })
        self.entry_idx = 0
        self.last_trade_idx = -100

    def on_snapshot(self, row, idx, df):
        if idx < 10:
            return
        if idx - self.last_trade_idx < self.params["cooldown"] and self.position is None:
            return

        mid = row["mid_price"]
        micro = row.get("microprice", mid)

        # Close after brief hold
        if self.position is not None:
            if idx - self.entry_idx >= self.params["hold_periods"]:
                self.close_position(mid, row["timestamp"])
                self.last_trade_idx = idx
            return

        divergence_bps = abs(micro - mid) / mid * 10000

        if divergence_bps >= self.params["divergence_bps"]:
            # Microprice leads — trade toward it
            if micro > mid:
                self.open_long(row["best_ask"], row["timestamp"])
            else:
                self.open_short(row["best_bid"], row["timestamp"])
            self.entry_idx = idx
            self.last_trade_idx = idx


# =============================================================================
# Strategy Registry
# =============================================================================

STRATEGY_MAP = {
    "imbalance": OrderBookImbalanceStrategy,
    "breakout": BreakoutStrategy,
    "false_breakout": FalseBreakoutStrategy,
    "scalping": ScalpingStrategy,
    "momentum": MomentumTradingStrategy,
    "reversal": ReversalTradingStrategy,
    "spoofing": SpoofingDetectionStrategy,
    "optimal_execution": OptimalExecutionStrategy,
    "market_making": MarketMakingStrategy,
    "latency_arb": LatencyArbitrageStrategy,
}

ALL_STRATEGIES = list(STRATEGY_MAP.keys())


# =============================================================================
# Report Generation
# =============================================================================

def generate_report(results: List[dict], output_dir: str, symbol: str):
    """Generate a comparison report as JSON and markdown."""
    os.makedirs(output_dir, exist_ok=True)

    # Remove equity curves for the summary (they're large)
    summary = []
    for r in results:
        s = {k: v for k, v in r.items() if k != "equity_curve"}
        summary.append(s)

    # JSON report
    json_path = os.path.join(output_dir, f"{symbol}_backtest_report.json")
    with open(json_path, "w") as f:
        json.dump({"symbol": symbol, "strategies": results}, f, indent=2, default=str)

    # Markdown report
    md_path = os.path.join(output_dir, f"{symbol}_backtest_report.md")
    with open(md_path, "w") as f:
        f.write(f"# Order Book Backtest Report — {symbol}\n\n")
        f.write(f"**Depth:** 50 levels | **Strategies:** {len(results)}\n\n")

        # Summary table
        f.write("## Strategy Comparison\n\n")
        f.write("| Strategy | Trades | Win Rate | Cumulative PnL | Sharpe | Max DD | Profit Factor |\n")
        f.write("|----------|--------|----------|----------------|--------|--------|---------------|\n")
        for s in summary:
            f.write(f"| {s['strategy']} | {s['total_trades']} | {s['win_rate']:.1f}% | "
                    f"{s['cumulative_pnl']:.4f} | {s['sharpe_ratio']} | {s['max_drawdown']:.4f} | "
                    f"{s['profit_factor']} |\n")

        # Individual strategy details
        f.write("\n## Detailed Results\n\n")
        for s in summary:
            f.write(f"### {s['strategy']}\n\n")
            for k, v in s.items():
                if k == "strategy":
                    continue
                f.write(f"- **{k.replace('_', ' ').title()}:** {v}\n")
            f.write("\n")

    print(f"\nReports saved:")
    print(f"  JSON: {json_path}")
    print(f"  Markdown: {md_path}")
    return json_path, md_path


# =============================================================================
# Main
# =============================================================================

def parse_args():
    parser = argparse.ArgumentParser(description="Backtest order book strategies")
    parser.add_argument("--input", type=str, required=True, help="Path to processed Parquet file")
    parser.add_argument("--output", type=str, default="./reports", help="Output directory for reports")
    parser.add_argument("--strategies", type=str, default="all",
                        help=f"Comma-separated strategy names or 'all'. Options: {', '.join(ALL_STRATEGIES)}")
    parser.add_argument("--max-rows", type=int, default=None,
                        help="Limit rows for faster testing (default: use all)")
    return parser.parse_args()


def main():
    args = parse_args()

    # Load data
    print(f"Loading data from {args.input}...")
    df = pd.read_parquet(args.input)
    if args.max_rows:
        df = df.head(args.max_rows)
    print(f"  Loaded {len(df):,} snapshots")

    symbol = df["symbol"].iloc[0] if "symbol" in df.columns else "UNKNOWN"

    # Required columns check
    required = ["timestamp", "mid_price", "best_bid", "best_ask", "volume_imbalance",
                "total_bid_volume", "total_ask_volume", "spread_bps", "microprice"]
    missing = [c for c in required if c not in df.columns]
    if missing:
        print(f"ERROR: Missing columns: {missing}")
        print(f"Available columns: {list(df.columns)}")
        sys.exit(1)

    # Select strategies
    if args.strategies == "all":
        strategy_names = ALL_STRATEGIES
    else:
        strategy_names = [s.strip() for s in args.strategies.split(",")]
        invalid = [s for s in strategy_names if s not in STRATEGY_MAP]
        if invalid:
            print(f"ERROR: Unknown strategies: {invalid}")
            print(f"Available: {ALL_STRATEGIES}")
            sys.exit(1)

    print(f"\nRunning {len(strategy_names)} strategies on {symbol}...\n")

    # Run each strategy
    results = []
    for name in strategy_names:
        strategy = STRATEGY_MAP[name]()
        result = strategy.run(df)
        results.append(result)

    # Generate reports
    generate_report(results, args.output, symbol)


if __name__ == "__main__":
    main()
```

### download_orderbook.py

```python
#!/usr/bin/env python3
"""
ByBit Derivatives Historical Order Book Downloader (Selenium)

Downloads L2 order book snapshots (ob500) from:
  https://www.bybit.com/derivatives/en/history-data

Handles the 7-day download limit by chunking date ranges automatically.
Uses undetected-chromedriver to bypass Cloudflare protection.

Usage:
    python download_orderbook.py --symbol BTCUSDT --start 2024-01-01 --end 2024-01-31 --output ./data
"""

import argparse
import glob
import os
import sys
import time
from datetime import datetime, timedelta
from pathlib import Path

try:
    import undetected_chromedriver as uc
    from selenium.webdriver.common.by import By
    from selenium.webdriver.support.ui import WebDriverWait
    from selenium.webdriver.support import expected_conditions as EC
    from selenium.webdriver.common.action_chains import ActionChains
    from selenium.common.exceptions import (
        TimeoutException,
        ElementClickInterceptedException,
        StaleElementReferenceException,
        NoSuchElementException,
    )
except ImportError:
    print("ERROR: Missing dependencies. Install with:")
    print("  pip install undetected-chromedriver selenium --break-system-packages")
    sys.exit(1)

BYBIT_HISTORY_URL = "https://www.bybit.com/derivatives/en/history-data"
MAX_CHUNK_DAYS = 7
PAGE_LOAD_TIMEOUT = 30
ELEMENT_TIMEOUT = 15
DOWNLOAD_WAIT_TIMEOUT = 120  # seconds to wait for download to complete


def parse_args():
    parser = argparse.ArgumentParser(description="Download ByBit order book snapshots")
    parser.add_argument("--symbol", type=str, default="BTCUSDT", help="Trading pair (default: BTCUSDT)")
    parser.add_argument("--start", type=str, required=True, help="Start date YYYY-MM-DD")
    parser.add_argument("--end", type=str, required=True, help="End date YYYY-MM-DD")
    parser.add_argument("--output", type=str, default="./data/raw", help="Output directory for ZIPs")
    parser.add_argument("--headless", action="store_true", default=True, help="Run headless (default: True)")
    parser.add_argument("--no-headless", dest="headless", action="store_false", help="Show browser window")
    parser.add_argument("--delay", type=float, default=2.0, help="Delay between actions (seconds)")
    return parser.parse_args()


def chunk_date_range(start_date: datetime, end_date: datetime, chunk_days: int = MAX_CHUNK_DAYS):
    """Split a date range into chunks of at most chunk_days."""
    chunks = []
    current = start_date
    while current <= end_date:
        chunk_end = min(current + timedelta(days=chunk_days - 1), end_date)
        chunks.append((current, chunk_end))
        current = chunk_end + timedelta(days=1)
    return chunks


def create_driver(download_dir: str, headless: bool = True):
    """Create an undetected Chrome driver with download directory configured."""
    options = uc.ChromeOptions()
    if headless:
        options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")
    options.add_argument("--window-size=1920,1080")

    prefs = {
        "download.default_directory": str(Path(download_dir).resolve()),
        "download.prompt_for_download": False,
        "download.directory_upgrade": True,
        "safebrowsing.enabled": True,
    }
    options.add_experimental_option("prefs", prefs)

    driver = uc.Chrome(options=options)
    driver.set_page_load_timeout(PAGE_LOAD_TIMEOUT)

    # Enable downloads in headless mode
    if headless:
        driver.execute_cdp_cmd(
            "Page.setDownloadBehavior",
            {"behavior": "allow", "downloadPath": str(Path(download_dir).resolve())},
        )

    return driver


def wait_and_click(driver, by, value, timeout=ELEMENT_TIMEOUT, description="element"):
    """Wait for element to be clickable, scroll into view, and click."""
    try:
        element = WebDriverWait(driver, timeout).until(
            EC.element_to_be_clickable((by, value))
        )
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        time.sleep(0.5)
        element.click()
        return element
    except ElementClickInterceptedException:
        element = driver.find_element(by, value)
        driver.execute_script("arguments[0].click();", element)
        return element
    except TimeoutException:
        print(f"  WARNING: Timeout waiting for {description} ({value})")
        return None


def wait_for_element(driver, by, value, timeout=ELEMENT_TIMEOUT):
    """Wait for element to be present."""
    return WebDriverWait(driver, timeout).until(
        EC.presence_of_element_located((by, value))
    )


def select_dropdown_option(driver, dropdown_trigger_xpath, option_text, delay=1.0):
    """
    Click a dropdown trigger, then select an option by text.
    ByBit uses custom dropdowns (not native <select>), so we click the trigger
    to open the list, then find and click the matching option.
    """
    # Click dropdown trigger
    trigger = wait_and_click(driver, By.XPATH, dropdown_trigger_xpath, description=f"dropdown for '{option_text}'")
    if not trigger:
        return False
    time.sleep(delay)

    # Try multiple strategies to find the option
    strategies = [
        f"//div[contains(@class,'option') or contains(@class,'item') or contains(@class,'select')]//span[contains(text(),'{option_text}')]",
        f"//li[contains(text(),'{option_text}')]",
        f"//div[contains(text(),'{option_text}')]",
        f"//*[contains(@class,'dropdown')]//*[contains(text(),'{option_text}')]",
        f"//*[text()='{option_text}']",
    ]

    for xpath in strategies:
        try:
            elements = driver.find_elements(By.XPATH, xpath)
            for el in elements:
                if el.is_displayed():
                    driver.execute_script("arguments[0].click();", el)
                    time.sleep(delay)
                    return True
        except (StaleElementReferenceException, NoSuchElementException):
            continue

    print(f"  WARNING: Could not find option '{option_text}' in dropdown")
    return False


def set_date_range(driver, start_date: datetime, end_date: datetime, delay=1.0):
    """
    Set the date range on the ByBit history page.
    The page uses a date picker component — we look for date input fields
    and interact with them.
    """
    start_str = start_date.strftime("%Y-%m-%d")
    end_str = end_date.strftime("%Y-%m-%d")

    # Look for date input fields or date picker triggers
    date_input_selectors = [
        "//input[contains(@placeholder,'Start') or contains(@placeholder,'start')]",
        "//input[contains(@placeholder,'Date') or contains(@placeholder,'date')]",
        "//input[contains(@class,'date')]",
        "//div[contains(@class,'date-picker')]//input",
        "//div[contains(@class,'datepicker')]//input",
    ]

    date_inputs = []
    for selector in date_input_selectors:
        found = driver.find_elements(By.XPATH, selector)
        date_inputs.extend([el for el in found if el.is_displayed()])

    if len(date_inputs) >= 2:
        # Clear and set start date
        date_inputs[0].clear()
        date_inputs[0].send_keys(start_str)
        time.sleep(delay)
        # Clear and set end date
        date_inputs[1].clear()
        date_inputs[1].send_keys(end_str)
        time.sleep(delay)
        return True

    # Alternative: click on date range display and use calendar
    date_range_triggers = driver.find_elements(
        By.XPATH,
        "//div[contains(@class,'date') and contains(@class,'range')]"
        " | //div[contains(@class,'calendar')]//button"
        " | //span[contains(@class,'date')]",
    )
    if date_range_triggers:
        print(f"  Found date range trigger, attempting calendar interaction for {start_str} to {end_str}")
        # Click the trigger to open calendar
        driver.execute_script("arguments[0].click();", date_range_triggers[0])
        time.sleep(delay * 2)

    print(f"  Setting date range: {start_str} to {end_str}")
    return True


def select_symbol(driver, symbol: str, delay=1.0):
    """Select the trading pair / symbol on the page."""
    # Try clicking a symbol from the data products list
    symbol_xpaths = [
        f"//*[contains(@class,'product') or contains(@class,'symbol') or contains(@class,'pair')]//*[contains(text(),'{symbol}')]",
        f"//label[contains(text(),'{symbol}')]",
        f"//span[contains(text(),'{symbol}')]",
        f"//div[contains(text(),'{symbol}')]",
        f"//input[@value='{symbol}']/..",
    ]

    for xpath in symbol_xpaths:
        try:
            elements = driver.find_elements(By.XPATH, xpath)
            for el in elements:
                if el.is_displayed():
                    driver.execute_script("arguments[0].click();", el)
                    time.sleep(delay)
                    print(f"  Selected symbol: {symbol}")
                    return True
        except (StaleElementReferenceException, NoSuchElementException):
            continue

    # Try search input if available
    search_inputs = driver.find_elements(
        By.XPATH,
        "//input[contains(@placeholder,'Search') or contains(@placeholder,'search') or contains(@placeholder,'Symbol')]",
    )
    for inp in search_inputs:
        if inp.is_displayed():
            inp.clear()
            inp.send_keys(symbol)
            time.sleep(delay * 2)
            # Click first result
            results = driver.find_elements(By.XPATH, f"//*[contains(text(),'{symbol}')]")
            for r in results:
                if r.is_displayed() and r != inp:
                    driver.execute_script("arguments[0].click();", r)
                    time.sleep(delay)
                    print(f"  Selected symbol via search: {symbol}")
                    return True

    print(f"  WARNING: Could not select symbol {symbol}")
    return False


def click_download(driver, delay=1.0):
    """Click the download button on the page."""
    download_xpaths = [
        "//button[contains(text(),'Download') or contains(text(),'download')]",
        "//a[contains(text(),'Download') or contains(text(),'download')]",
        "//button[contains(@class,'download')]",
        "//div[contains(@class,'download')]//button",
        "//*[contains(@class,'download-btn')]",
    ]

    for xpath in download_xpaths:
        result = wait_and_click(driver, By.XPATH, xpath, timeout=5, description="download button")
        if result:
            print("  Clicked download button")
            time.sleep(delay)
            return True

    print("  WARNING: Could not find download button")
    return False


def wait_for_downloads(download_dir: str, timeout: int = DOWNLOAD_WAIT_TIMEOUT):
    """Wait for all .crdownload / .part files to finish."""
    start = time.time()
    while time.time() - start < timeout:
        downloading = glob.glob(os.path.join(download_dir, "*.crdownload")) + \
                      glob.glob(os.path.join(download_dir, "*.part")) + \
                      glob.glob(os.path.join(download_dir, "*.tmp"))
        if not downloading:
            return True
        time.sleep(2)
    return False


def download_chunk(driver, symbol: str, start_date: datetime, end_date: datetime, download_dir: str, delay: float):
    """Download a single 7-day chunk of order book data."""
    start_str = start_date.strftime("%Y-%m-%d")
    end_str = end_date.strftime("%Y-%m-%d")
    print(f"\n--- Downloading {symbol} from {start_str} to {end_str} ---")

    # Navigate to the page
    driver.get(BYBIT_HISTORY_URL)
    time.sleep(delay * 3)  # Wait for JS to load

    # Step 1: Select "Contract" product line
    print("  Selecting Product Line: Contract")
    select_dropdown_option(
        driver,
        "//div[contains(@class,'product-line') or contains(@class,'productLine')]//div[contains(@class,'select') or contains(@class,'dropdown')]",
        "Contract",
        delay=delay,
    )
    time.sleep(delay)

    # Step 2: Select "Order Book Snapshots" data category
    print("  Selecting Data Category: Order Book Snapshots")
    select_dropdown_option(
        driver,
        "//div[contains(@class,'data-category') or contains(@class,'dataCategory') or contains(@class,'category')]//div[contains(@class,'select') or contains(@class,'dropdown')]",
        "Order Book",
        delay=delay,
    )
    time.sleep(delay)

    # Step 3: Select the symbol
    print(f"  Selecting symbol: {symbol}")
    select_symbol(driver, symbol, delay=delay)
    time.sleep(delay)

    # Step 4: Set date range
    print(f"  Setting date range: {start_str} to {end_str}")
    set_date_range(driver, start_date, end_date, delay=delay)
    time.sleep(delay)

    # Step 5: Click download
    print("  Initiating download...")
    click_download(driver, delay=delay)

    # Step 6: Wait for downloads to complete
    print("  Waiting for download to complete...")
    if wait_for_downloads(download_dir):
        print("  Download complete!")
    else:
        print("  WARNING: Download may not have completed (timeout)")


def main():
    args = parse_args()

    start_date = datetime.strptime(args.start, "%Y-%m-%d")
    end_date = datetime.strptime(args.end, "%Y-%m-%d")
    symbol = args.symbol.upper()
    download_dir = os.path.abspath(args.output)

    os.makedirs(download_dir, exist_ok=True)

    print(f"ByBit Order Book Downloader")
    print(f"  Symbol:    {symbol}")
    print(f"  Range:     {args.start} to {args.end}")
    print(f"  Output:    {download_dir}")
    print(f"  Headless:  {args.headless}")

    # Chunk the date range into 7-day windows
    chunks = chunk_date_range(start_date, end_date)
    print(f"  Chunks:    {len(chunks)} download(s) required")

    driver = create_driver(download_dir, headless=args.headless)

    try:
        for i, (chunk_start, chunk_end) in enumerate(chunks, 1):
            print(f"\n[Chunk {i}/{len(chunks)}]")
            download_chunk(driver, symbol, chunk_start, chunk_end, download_dir, args.delay)
            time.sleep(args.delay * 2)  # Pause between chunks
    finally:
        driver.quit()

    # Report results
    zips = glob.glob(os.path.join(download_dir, "*.zip"))
    print(f"\n{'='*60}")
    print(f"Download complete! {len(zips)} ZIP file(s) in {download_dir}")
    for z in sorted(zips):
        size_mb = os.path.getsize(z) / (1024 * 1024)
        print(f"  {os.path.basename(z)} ({size_mb:.1f} MB)")


if __name__ == "__main__":
    main()
```

### process_orderbook.py

```python
#!/usr/bin/env python3
"""
ByBit Order Book Data Processor

Reads raw ob500 ZIP files, parses JSONL snapshots, filters to depth 50,
optionally downsamples, and outputs Parquet files for backtesting.

Usage:
    python process_orderbook.py --input ./data/raw --output ./data/processed --depth 50
    python process_orderbook.py --input ./data/raw --output ./data/processed --depth 50 --sample-interval 1s
"""

import argparse
import json
import os
import sys
import zipfile
from datetime import datetime
from decimal import Decimal
from pathlib import Path

try:
    import pandas as pd
    import numpy as np
except ImportError:
    print("ERROR: Missing dependencies. Install with:")
    print("  pip install pandas numpy pyarrow --break-system-packages")
    sys.exit(1)


def parse_args():
    parser = argparse.ArgumentParser(description="Process ByBit order book snapshots")
    parser.add_argument("--input", type=str, default="./data/raw", help="Directory with raw ZIP files")
    parser.add_argument("--output", type=str, default="./data/processed", help="Output directory for Parquet files")
    parser.add_argument("--depth", type=int, default=50, help="Order book depth to retain (default: 50)")
    parser.add_argument("--sample-interval", type=str, default=None,
                        help="Downsample interval (e.g., '1s', '5s', '1min'). None = keep all ~100ms snapshots")
    parser.add_argument("--symbol", type=str, default=None,
                        help="Filter to specific symbol (default: process all)")
    return parser.parse_args()


def parse_snapshot(line: bytes, depth: int = 50) -> dict:
    """Parse a single JSONL line into a flat dict for the top N depth levels."""
    snap = json.loads(line.decode("utf-8"))
    data = snap["data"]
    ts_ms = snap["ts"]
    cts_ms = snap.get("cts", ts_ms)
    symbol = data["s"]

    bids = data["b"][:depth]
    asks = data["a"][:depth]

    record = {
        "timestamp": pd.Timestamp(ts_ms, unit="ms"),
        "cts": pd.Timestamp(cts_ms, unit="ms"),
        "symbol": symbol,
    }

    # Flatten bid/ask levels into columns: bid_price_0, bid_size_0, ..., ask_price_49, ask_size_49
    for i, (price, size) in enumerate(bids):
        record[f"bid_price_{i}"] = float(price)
        record[f"bid_size_{i}"] = float(size)

    for i, (price, size) in enumerate(asks):
        record[f"ask_price_{i}"] = float(price)
        record[f"ask_size_{i}"] = float(size)

    # Pad missing levels with NaN
    for i in range(len(bids), depth):
        record[f"bid_price_{i}"] = np.nan
        record[f"bid_size_{i}"] = np.nan
    for i in range(len(asks), depth):
        record[f"ask_price_{i}"] = np.nan
        record[f"ask_size_{i}"] = np.nan

    # Derived features useful for strategies
    if bids and asks:
        record["best_bid"] = float(bids[0][0])
        record["best_ask"] = float(asks[0][0])
        record["mid_price"] = (record["best_bid"] + record["best_ask"]) / 2
        record["spread"] = record["best_ask"] - record["best_bid"]
        record["spread_bps"] = (record["spread"] / record["mid_price"]) * 10000

        # Total volume at top N levels
        record["total_bid_volume"] = sum(float(b[1]) for b in bids)
        record["total_ask_volume"] = sum(float(a[1]) for a in asks)
        record["volume_imbalance"] = (
            (record["total_bid_volume"] - record["total_ask_volume"])
            / (record["total_bid_volume"] + record["total_ask_volume"])
            if (record["total_bid_volume"] + record["total_ask_volume"]) > 0
            else 0.0
        )

        # Weighted mid price (microprice)
        best_bid_size = float(bids[0][1])
        best_ask_size = float(asks[0][1])
        if best_bid_size + best_ask_size > 0:
            record["microprice"] = (
                record["best_bid"] * best_ask_size + record["best_ask"] * best_bid_size
            ) / (best_bid_size + best_ask_size)
        else:
            record["microprice"] = record["mid_price"]

    return record


def process_zip_file(zip_path: str, depth: int = 50, symbol_filter: str = None) -> pd.DataFrame:
    """Process a single ZIP file and return a DataFrame."""
    records = []
    print(f"  Processing: {os.path.basename(zip_path)}")

    with zipfile.ZipFile(zip_path, "r") as zf:
        for filename in zf.namelist():
            if not filename.endswith(".data"):
                continue
            print(f"    Reading: {filename}")
            with zf.open(filename) as f:
                line_count = 0
                for line in f:
                    line = line.strip()
                    if not line:
                        continue
                    try:
                        record = parse_snapshot(line, depth=depth)
                        if symbol_filter and record["symbol"] != symbol_filter:
                            continue
                        records.append(record)
                        line_count += 1
                        if line_count % 100000 == 0:
                            print(f"      {line_count:,} snapshots parsed...")
                    except (json.JSONDecodeError, KeyError, IndexError) as e:
                        continue  # Skip malformed lines

    if not records:
        return pd.DataFrame()

    df = pd.DataFrame(records)
    df = df.sort_values("timestamp").reset_index(drop=True)
    print(f"    Total snapshots: {len(df):,}")
    return df


def downsample(df: pd.DataFrame, interval: str) -> pd.DataFrame:
    """Downsample by keeping the last snapshot in each interval."""
    if df.empty:
        return df
    df = df.set_index("timestamp")
    df = df.groupby(pd.Grouper(freq=interval)).last().dropna(subset=["symbol"])
    df = df.reset_index()
    return df


def main():
    args = parse_args()
    input_dir = args.input
    output_dir = args.output
    depth = args.depth

    os.makedirs(output_dir, exist_ok=True)

    # Find all ZIP files
    zip_files = sorted(Path(input_dir).glob("*ob500*.zip"))
    if not zip_files:
        # Also try all ZIPs in case naming differs
        zip_files = sorted(Path(input_dir).glob("*.zip"))

    if not zip_files:
        print(f"ERROR: No ZIP files found in {input_dir}")
        sys.exit(1)

    print(f"ByBit Order Book Processor")
    print(f"  Input:     {input_dir}")
    print(f"  Output:    {output_dir}")
    print(f"  Depth:     {depth}")
    print(f"  Downsample: {args.sample_interval or 'None (keep all)'}")
    print(f"  Files:     {len(zip_files)}")
    print()

    all_dfs = []
    for zip_path in zip_files:
        df = process_zip_file(str(zip_path), depth=depth, symbol_filter=args.symbol)
        if not df.empty:
            all_dfs.append(df)

    if not all_dfs:
        print("ERROR: No data parsed from ZIP files")
        sys.exit(1)

    combined = pd.concat(all_dfs, ignore_index=True)
    combined = combined.sort_values("timestamp").reset_index(drop=True)
    print(f"\nTotal combined snapshots: {len(combined):,}")

    # Downsample if requested
    if args.sample_interval:
        original_count = len(combined)
        combined = downsample(combined, args.sample_interval)
        print(f"Downsampled from {original_count:,} to {len(combined):,} snapshots ({args.sample_interval})")

    # Save per-symbol Parquet files
    for symbol in combined["symbol"].unique():
        sym_df = combined[combined["symbol"] == symbol]
        out_path = os.path.join(output_dir, f"{symbol}_ob{depth}.parquet")
        sym_df.to_parquet(out_path, index=False, engine="pyarrow")
        size_mb = os.path.getsize(out_path) / (1024 * 1024)
        print(f"  Saved: {out_path} ({len(sym_df):,} rows, {size_mb:.1f} MB)")

    print("\nProcessing complete!")


if __name__ == "__main__":
    main()
```

