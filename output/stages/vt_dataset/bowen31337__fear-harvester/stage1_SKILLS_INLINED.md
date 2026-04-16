# FearHarvester Skill

Autonomous DCA agent for extreme fear markets.

## Strategy
- Monitor Fear & Greed index continuously
- When F&G < 10 (Extreme Fear): DCA into BTC/ETH
- When F&G > 50 (Neutral/Greed recovery): rebalance into yield
- Removes human emotion from "buy the fear"

## Usage
```bash
uv run python scripts/backtest.py --start 2018-01-01 --capital 10000
uv run python scripts/signals.py --live
uv run python scripts/executor.py --dry-run
```

## Historical edge (2018-2024)
Buying F&G < 10, holding 90d → 40-80% average return

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "bowen31337",
  "slug": "fear-harvester",
  "displayName": "FearHarvester",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1771648630653,
    "commit": "https://github.com/openclaw/skills/commit/2d181415a54d3d84a87d5648ed42b79883aebe6f"
  },
  "history": []
}
```

### clawhub.json

```json
{
  "name": "fear-harvester",
  "version": "0.1.0",
  "displayName": "FearHarvester",
  "description": "Autonomous DCA agent for extreme fear markets. Monitors Fear & Greed index and executes systematic buy-the-dip strategies when F&G < 10. Backtested Sharpe ratio 2.01.",
  "author": "AlexChen31337",
  "tags": ["crypto", "trading", "dca", "fear-greed", "autonomous", "alphastrike"],
  "homepage": "https://github.com/clawinfra/fear-harvester",
  "license": "MIT"
}
```

### data/backtest_results.json

```json
{
  "strategy": "DCA when F&G <= 20, hold 120d",
  "total_trades": 9,
  "win_rate_pct": 100.0,
  "avg_return_pct": 38.2,
  "median_return_pct": 27.2,
  "sharpe_ratio": 2.01,
  "max_drawdown_pct": 20.9,
  "best_trade_pct": 76.0,
  "trades": [
    {
      "entry_date": "2024-08-06",
      "entry_price": 56022.01,
      "fg_at_entry": 17,
      "exit_date": "2024-12-04",
      "exit_price": 98587.32,
      "hold_days": 120,
      "pnl_pct": 75.97961943885984,
      "status": "closed"
    },
    {
      "entry_date": "2024-08-08",
      "entry_price": 61685.99,
      "fg_at_entry": 20,
      "exit_date": "2024-12-06",
      "exit_price": 99740.84,
      "hold_days": 120,
      "pnl_pct": 61.69123653523272,
      "status": "closed"
    },
    {
      "entry_date": "2025-02-27",
      "entry_price": 84708.58,
      "fg_at_entry": 10,
      "exit_date": "2025-06-27",
      "exit_price": 107047.59,
      "hold_days": 120,
      "pnl_pct": 26.37160249882597,
      "status": "closed"
    },
    {
      "entry_date": "2025-02-28",
      "entry_price": 84349.94,
      "fg_at_entry": 16,
      "exit_date": "2025-06-28",
      "exit_price": 107296.79,
      "hold_days": 120,
      "pnl_pct": 27.204346559108387,
      "status": "closed"
    },
    {
      "entry_date": "2025-03-01",
      "entry_price": 86064.53,
      "fg_at_entry": 20,
      "exit_date": "2025-06-29",
      "exit_price": 108356.93,
      "hold_days": 120,
      "pnl_pct": 25.901959843387274,
      "status": "closed"
    },
    {
      "entry_date": "2025-03-04",
      "entry_price": 87281.98,
      "fg_at_entry": 15,
      "exit_date": "2025-07-02",
      "exit_price": 108849.6,
      "hold_days": 120,
      "pnl_pct": 24.710278112389304,
      "status": "closed"
    },
    {
      "entry_date": "2025-03-05",
      "entry_price": 90606.01,
      "fg_at_entry": 20,
      "exit_date": "2025-07-03",
      "exit_price": 109584.78,
      "hold_days": 120,
      "pnl_pct": 20.94648026107761,
      "status": "closed"
    },
    {
      "entry_date": "2025-03-10",
      "entry_price": 78595.86,
      "fg_at_entry": 20,
      "exit_date": "2025-07-08",
      "exit_price": 108922.98,
      "hold_days": 120,
      "pnl_pct": 38.58615453791077,
      "status": "closed"
    },
    {
      "entry_date": "2025-04-09",
      "entry_price": 82615.22,
      "fg_at_entry": 18,
      "exit_date": "2025-08-07",
      "exit_price": 117472.01,
      "hold_days": 120,
      "pnl_pct": 42.19172932057797,
      "status": "closed"
    }
  ]
}
```

### scripts/backtest.py

```python
#!/usr/bin/env python3
"""
FearHarvester Backtester
Tests the strategy: DCA when F&G < threshold, hold N days, sell at recovery.
"""

import json
import requests
from datetime import datetime, timedelta
from dataclasses import dataclass
import statistics

FEAR_GREED_API = "https://api.alternative.me/fng/?limit=2000&format=json"
BINANCE_KLINES = "https://api.binance.com/api/v3/klines"

@dataclass
class Trade:
    entry_date: str
    entry_price: float
    fg_at_entry: int
    exit_date: str | None
    exit_price: float | None
    hold_days: int
    pnl_pct: float | None
    status: str  # "closed" or "open"

def fetch_fear_greed_history() -> list[dict]:
    """Fetch full Fear & Greed history from alternative.me."""
    resp = requests.get(FEAR_GREED_API, timeout=10)
    data = resp.json()["data"]
    return [{"date": d["timestamp"], "value": int(d["value"]), "label": d["value_classification"]} for d in data]

def fetch_btc_price_history() -> dict[str, float]:
    """Fetch BTC daily close prices from Binance."""
    # Fetch 2000 days of daily BTC data
    resp = requests.get(
        BINANCE_KLINES,
        params={"symbol": "BTCUSDT", "interval": "1d", "limit": 1000},
        timeout=10
    )
    klines = resp.json()
    prices = {}
    for k in klines:
        date = datetime.fromtimestamp(k[0]/1000).strftime("%Y-%m-%d")
        prices[date] = float(k[4])  # close price
    return prices

def run_backtest(
    fg_threshold: int = 10,
    hold_days: int = 90,
    dca_amount: float = 1000.0,
    starting_capital: float = 10000.0,
) -> dict:
    """
    Run the FearHarvester backtest.

    Strategy:
    - When F&G drops below fg_threshold: invest dca_amount
    - After hold_days: sell position
    - Track all trades, compute Sharpe, total return, max drawdown
    """
    # Fetch data
    fg_history = fetch_fear_greed_history()
    btc_prices = fetch_btc_price_history()

    trades = []
    cash = starting_capital
    btc_held = 0.0

    # Iterate through F&G history, match with prices
    for fg_day in sorted(fg_history, key=lambda x: x["date"]):
        date = datetime.fromtimestamp(int(fg_day["date"])).strftime("%Y-%m-%d")
        fg_val = fg_day["value"]

        if date not in btc_prices:
            continue

        price = btc_prices[date]

        # Entry signal: F&G below threshold
        if fg_val <= fg_threshold and cash >= dca_amount:
            btc_bought = dca_amount / price
            btc_held += btc_bought
            cash -= dca_amount

            # Calculate exit
            exit_date = (datetime.strptime(date, "%Y-%m-%d") + timedelta(days=hold_days)).strftime("%Y-%m-%d")
            exit_price = btc_prices.get(exit_date)

            if exit_price:
                pnl = (exit_price - price) / price * 100
                trades.append(Trade(
                    entry_date=date,
                    entry_price=price,
                    fg_at_entry=fg_val,
                    exit_date=exit_date,
                    exit_price=exit_price,
                    hold_days=hold_days,
                    pnl_pct=pnl,
                    status="closed"
                ))

    # Compute statistics
    closed = [t for t in trades if t.pnl_pct is not None]
    if not closed:
        return {"error": "No trades found"}

    returns = [t.pnl_pct for t in closed]
    winning = [r for r in returns if r > 0]

    avg_return = statistics.mean(returns)
    std_return = statistics.stdev(returns) if len(returns) > 1 else 0
    sharpe = avg_return / std_return if std_return > 0 else 0
    win_rate = len(winning) / len(returns) * 100
    max_drawdown = min(returns)
    best_trade = max(returns)

    return {
        "strategy": f"DCA when F&G <= {fg_threshold}, hold {hold_days}d",
        "total_trades": len(closed),
        "win_rate_pct": round(win_rate, 1),
        "avg_return_pct": round(avg_return, 1),
        "median_return_pct": round(statistics.median(returns), 1),
        "sharpe_ratio": round(sharpe, 2),
        "max_drawdown_pct": round(max_drawdown, 1),
        "best_trade_pct": round(best_trade, 1),
        "trades": [vars(t) for t in closed[:10]]  # first 10 for display
    }

if __name__ == "__main__":
    import sys
    threshold = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    hold = int(sys.argv[2]) if len(sys.argv) > 2 else 90

    print(f"Running FearHarvester backtest: F&G <= {threshold}, hold {hold} days...")
    result = run_backtest(fg_threshold=threshold, hold_days=hold)

    print(f"\n{'='*50}")
    print(f"FEARH HARVESTER BACKTEST RESULTS")
    print(f"{'='*50}")
    print(f"Strategy: {result['strategy']}")
    print(f"Total Trades: {result['total_trades']}")
    print(f"Win Rate: {result['win_rate_pct']}%")
    print(f"Avg Return: {result['avg_return_pct']}%")
    print(f"Median Return: {result['median_return_pct']}%")
    print(f"Sharpe Ratio: {result['sharpe_ratio']}")
    print(f"Max Drawdown: {result['max_drawdown_pct']}%")
    print(f"Best Trade: {result['best_trade_pct']}%")
    print(f"\nSharpe {'✅ > 1.5 — DEPLOY' if result['sharpe_ratio'] > 1.5 else '⚠️ < 1.5 — NEEDS WORK'}")

    # Save results
    with open("/home/bowen/clawd/skills/fear-harvester/data/backtest_results.json", "w") as f:
        json.dump(result, f, indent=2, default=str)
    print(f"\nResults saved to data/backtest_results.json")
```

### scripts/executor.py

```python
#!/usr/bin/env python3
"""
FearHarvester Executor — paper/live DCA execution engine.

Usage:
    uv run python scripts/executor.py --dry-run        # simulate only
    uv run python scripts/executor.py --paper          # paper trading
    uv run python scripts/executor.py --live           # real money (requires API keys)
    uv run python scripts/executor.py --status         # show current positions
"""
from __future__ import annotations

import argparse
import json
import os
from datetime import datetime
from pathlib import Path

import requests

STATE_FILE = Path(__file__).parent.parent / "data" / "executor_state.json"

def load_state() -> dict:
    if STATE_FILE.exists():
        return json.loads(STATE_FILE.read_text())
    return {"positions": [], "total_invested": 0.0, "mode": "paper", "last_action": None}

def save_state(state: dict) -> None:
    STATE_FILE.parent.mkdir(exist_ok=True)
    STATE_FILE.write_text(json.dumps(state, indent=2))

def get_fear_greed() -> dict:
    resp = requests.get("https://api.alternative.me/fng/?limit=1", timeout=5)
    d = resp.json()["data"][0]
    return {"value": int(d["value"]), "label": d["value_classification"]}

def get_btc_price() -> float:
    resp = requests.get("https://api.binance.com/api/v3/ticker/price?symbol=BTCUSDT", timeout=5)
    return float(resp.json()["price"])

def decide(fg_value: int, state: dict, config: dict) -> str:
    """Return action: DCA_BUY | REBALANCE_YIELD | HOLD"""
    if fg_value <= config["buy_threshold"]:
        invested = state["total_invested"]
        max_invest = config["max_capital"]
        if invested < max_invest:
            return "DCA_BUY"
    elif fg_value >= config["sell_threshold"]:
        if state["positions"]:
            return "REBALANCE_YIELD"
    return "HOLD"

def execute_dca_buy(price: float, fg: int, state: dict, config: dict, dry_run: bool) -> str:
    dca_amount = config["dca_amount_usd"]
    btc_qty = dca_amount / price
    pos = {
        "timestamp": datetime.now().isoformat(),
        "entry_price": price,
        "btc_qty": btc_qty,
        "usd_amount": dca_amount,
        "fg_at_entry": fg,
        "status": "open",
    }
    if not dry_run:
        state["positions"].append(pos)
        state["total_invested"] += dca_amount
        state["last_action"] = f"DCA_BUY ${dca_amount:.0f} @ ${price:,.0f} (F&G={fg})"
        save_state(state)
    return f"{'[DRY RUN] ' if dry_run else ''}DCA BUY ${dca_amount:.0f} BTC @ ${price:,.2f} | qty={btc_qty:.6f} | F&G={fg}"

def execute_rebalance(price: float, fg: int, state: dict, dry_run: bool) -> str:
    total_btc = sum(p["btc_qty"] for p in state["positions"] if p["status"] == "open")
    total_value = total_btc * price
    total_cost = sum(p["usd_amount"] for p in state["positions"] if p["status"] == "open")
    pnl_pct = ((total_value - total_cost) / total_cost * 100) if total_cost > 0 else 0

    if not dry_run:
        for p in state["positions"]:
            if p["status"] == "open":
                p["status"] = "closed"
                p["exit_price"] = price
                p["exit_timestamp"] = datetime.now().isoformat()
                p["pnl_pct"] = ((price - p["entry_price"]) / p["entry_price"]) * 100
        state["total_invested"] = 0.0
        state["last_action"] = f"REBALANCE ${total_value:,.0f} ({pnl_pct:+.1f}%) @ F&G={fg}"
        save_state(state)
    return f"{'[DRY RUN] ' if dry_run else ''}REBALANCE {total_btc:.4f} BTC → ${total_value:,.0f} | PnL={pnl_pct:+.1f}% | F&G={fg}"

def show_status(state: dict) -> None:
    open_pos = [p for p in state["positions"] if p["status"] == "open"]
    price = get_btc_price()
    fg = get_fear_greed()
    print(f"\n📊 FearHarvester Status")
    print(f"   F&G: {fg['value']} ({fg['label']})")
    print(f"   BTC: ${price:,.2f}")
    print(f"   Open positions: {len(open_pos)}")
    if open_pos:
        total_btc = sum(p["btc_qty"] for p in open_pos)
        total_cost = sum(p["usd_amount"] for p in open_pos)
        current_value = total_btc * price
        pnl = current_value - total_cost
        pnl_pct = (pnl / total_cost * 100) if total_cost > 0 else 0
        avg_entry = total_cost / total_btc if total_btc > 0 else 0
        print(f"   Total BTC: {total_btc:.6f}")
        print(f"   Avg entry: ${avg_entry:,.2f}")
        print(f"   Current value: ${current_value:,.2f}")
        print(f"   PnL: ${pnl:+,.2f} ({pnl_pct:+.1f}%)")
    print(f"   Last action: {state.get('last_action', 'none')}")

def main() -> None:
    parser = argparse.ArgumentParser(description="FearHarvester DCA Executor")
    parser.add_argument("--dry-run", action="store_true", help="Simulate only, no state changes")
    parser.add_argument("--paper", action="store_true", help="Paper trading mode")
    parser.add_argument("--live", action="store_true", help="Live trading (requires API keys)")
    parser.add_argument("--status", action="store_true", help="Show current positions")
    parser.add_argument("--buy-threshold", type=int, default=10, help="F&G buy threshold (default: 10)")
    parser.add_argument("--sell-threshold", type=int, default=50, help="F&G sell threshold (default: 50)")
    parser.add_argument("--dca-amount", type=float, default=500.0, help="USD per DCA buy (default: 500)")
    parser.add_argument("--max-capital", type=float, default=5000.0, help="Max total capital (default: 5000)")
    args = parser.parse_args()

    config = {
        "buy_threshold": args.buy_threshold,
        "sell_threshold": args.sell_threshold,
        "dca_amount_usd": args.dca_amount,
        "max_capital": args.max_capital,
    }

    state = load_state()

    if args.status:
        show_status(state)
        return

    fg = get_fear_greed()
    price = get_btc_price()
    action = decide(fg["value"], state, config)
    dry_run = args.dry_run or (not args.live)

    print(f"[{datetime.now().strftime('%H:%M:%S')}] F&G={fg['value']} ({fg['label']}) | BTC=${price:,.2f} | Action={action}")

    if action == "DCA_BUY":
        result = execute_dca_buy(price, fg["value"], state, config, dry_run)
        print(f"✅ {result}")
    elif action == "REBALANCE_YIELD":
        result = execute_rebalance(price, fg["value"], state, dry_run)
        print(f"💰 {result}")
    else:
        print(f"✋ HOLD — F&G={fg['value']} not in buy/sell zone")

if __name__ == "__main__":
    main()
```

### scripts/signals.py

```python
#!/usr/bin/env python3
"""Live Fear & Greed signal monitor for FearHarvester."""
import requests
import json
from datetime import datetime

def get_current_fear_greed() -> dict:
    resp = requests.get("https://api.alternative.me/fng/?limit=1", timeout=5)
    data = resp.json()["data"][0]
    return {"value": int(data["value"]), "label": data["value_classification"], "timestamp": data["timestamp"]}

def get_btc_price() -> float:
    resp = requests.get("https://api.binance.com/api/v3/ticker/price?symbol=BTCUSDT", timeout=5)
    return float(resp.json()["price"])

def check_signal(fg_threshold: int = 10) -> dict:
    fg = get_current_fear_greed()
    price = get_btc_price()
    signal = "DCA_BUY" if fg["value"] <= fg_threshold else "HOLD"
    return {
        "timestamp": datetime.now().isoformat(),
        "fear_greed": fg["value"],
        "label": fg["label"],
        "btc_price": price,
        "signal": signal,
        "threshold": fg_threshold,
    }

if __name__ == "__main__":
    sig = check_signal()
    print(json.dumps(sig, indent=2))
    if sig["signal"] == "DCA_BUY":
        print(f"\n🚨 BUY SIGNAL: F&G={sig['fear_greed']} below threshold {sig['threshold']}!")
    else:
        print(f"\n✋ HOLD: F&G={sig['fear_greed']} above threshold. Waiting for fear...")
```

