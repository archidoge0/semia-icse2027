---
name: crypto-self-learning
description: Self-learning system for crypto trading. Logs trades with full context (indicators, market conditions), analyzes patterns of wins/losses, and auto-updates trading rules. Use to log trades, analyze performance, identify what works/fails, and continuously improve trading accuracy.
metadata: {"openclaw":{"emoji":"🧠","requires":{"bins":["jq","python3"]}}}
---

# Crypto Self-Learning 🧠

AI-powered self-improvement system for crypto trading. Learn from every trade to increase accuracy over time.

## 🎯 Core Concept

Every trade is a lesson. This skill:
1. **Logs** every trade with full context
2. **Analyzes** patterns in wins vs losses
3. **Generates** rules from real data
4. **Updates** memory automatically

## 📝 Log a Trade

After EVERY trade (win or loss), log it:

```bash
python3 {baseDir}/scripts/log_trade.py \
  --symbol BTCUSDT \
  --direction LONG \
  --entry 78000 \
  --exit 79500 \
  --pnl_percent 1.92 \
  --leverage 5 \
  --reason "RSI oversold + support bounce" \
  --indicators '{"rsi": 28, "macd": "bullish_cross", "ma_position": "above_50"}' \
  --market_context '{"btc_trend": "up", "dxy": 104.5, "russell": "up", "day": "tuesday", "hour": 14}' \
  --result WIN \
  --notes "Clean setup, followed the plan"
```

### Required Fields:
| Field | Description | Example |
|-------|-------------|---------|
| `--symbol` | Trading pair | BTCUSDT |
| `--direction` | LONG or SHORT | LONG |
| `--entry` | Entry price | 78000 |
| `--exit` | Exit price | 79500 |
| `--pnl_percent` | Profit/Loss % | 1.92 or -2.5 |
| `--result` | WIN or LOSS | WIN |

### Optional but Recommended:
| Field | Description |
|-------|-------------|
| `--leverage` | Leverage used |
| `--reason` | Why you entered |
| `--indicators` | JSON with indicators at entry |
| `--market_context` | JSON with macro conditions |
| `--notes` | Post-trade observations |

## 📊 Analyze Performance

Run analysis to discover patterns:

```bash
python3 {baseDir}/scripts/analyze.py
```

Outputs:
- Win rate by direction (LONG vs SHORT)
- Win rate by day of week
- Win rate by RSI ranges
- Win rate by leverage
- Best/worst setups identified
- Suggested rules

### Analyze Specific Filters:
```bash
python3 {baseDir}/scripts/analyze.py --symbol BTCUSDT
python3 {baseDir}/scripts/analyze.py --direction LONG
python3 {baseDir}/scripts/analyze.py --min-trades 10
```

## 🧠 Generate Rules

Extract actionable rules from your trade history:

```bash
python3 {baseDir}/scripts/generate_rules.py
```

This analyzes patterns and outputs rules like:
```
🚫 AVOID: LONG when RSI > 70 (win rate: 23%, n=13)
✅ PREFER: SHORT on Mondays (win rate: 78%, n=9)
⚠️ CAUTION: Trades with leverage > 10x (win rate: 35%, n=20)
```

## 📈 Auto-Update Memory

Apply learned rules to agent memory:

```bash
python3 {baseDir}/scripts/update_memory.py --memory-path /path/to/MEMORY.md
```

This appends a "## 🧠 Learned Rules" section with data-driven insights.

### Dry Run (preview changes):
```bash
python3 {baseDir}/scripts/update_memory.py --memory-path /path/to/MEMORY.md --dry-run
```

## 📋 View Trade History

```bash
python3 {baseDir}/scripts/log_trade.py --list
python3 {baseDir}/scripts/log_trade.py --list --last 10
python3 {baseDir}/scripts/log_trade.py --stats
```

## 🔄 Weekly Review

Run weekly to see progress:

```bash
python3 {baseDir}/scripts/weekly_review.py
```

Generates:
- This week's performance vs last week
- New patterns discovered
- Rules that worked/failed
- Recommendations for next week

## 📁 Data Storage

Trades are stored in `{baseDir}/data/trades.json`:
```json
{
  "trades": [
    {
      "id": "uuid",
      "timestamp": "2026-02-02T13:00:00Z",
      "symbol": "BTCUSDT",
      "direction": "LONG",
      "entry": 78000,
      "exit": 79500,
      "pnl_percent": 1.92,
      "result": "WIN",
      "indicators": {...},
      "market_context": {...}
    }
  ]
}
```

## 🎯 Best Practices

1. **Log EVERY trade** - Wins AND losses
2. **Be honest** - Don't skip bad trades
3. **Add context** - More data = better patterns
4. **Review weekly** - Patterns emerge over time
5. **Trust the data** - If data says avoid something, AVOID IT

## 🔗 Integration with tess-cripto

Add to tess-cripto's workflow:
1. Before trade: Check rules in MEMORY.md
2. After trade: Log with full context
3. Weekly: Run analysis and update memory

---
*Skill by Total Easy Software - Learn from every trade* 🧠📈

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "totaleasy",
  "slug": "crypto-self-learning",
  "displayName": "Crypto Self-Learning",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770049733063,
    "commit": "https://github.com/clawdbot/skills/commit/afe5120c34780042a877c14f7ff31d41226247ec"
  },
  "history": []
}
```

### data/trades.json

```json
{
  "trades": [
    {
      "id": "3d2f0177",
      "timestamp": "2026-02-02T13:26:50.198819",
      "symbol": "BTCUSDT",
      "direction": "SHORT",
      "entry": 77538.7,
      "exit": 78280.4,
      "pnl_percent": -0.96,
      "result": "LOSS",
      "leverage": 5,
      "reason": "Teste de short em mercado lateral",
      "indicators": {
        "rsi": 55,
        "macd": "neutral"
      },
      "market_context": {
        "russell": "up",
        "dxy": 104,
        "sentiment": "cautious"
      },
      "notes": "Fechado por mudanca de estrategia para LONGs",
      "day_of_week": "monday",
      "hour": 13
    }
  ],
  "metadata": {
    "created": "2026-02-02T13:26:37-03:00",
    "version": "1.0.0",
    "updated": "2026-02-02T13:26:50.198928"
  }
}
```

### scripts/analyze.py

```python
#!/usr/bin/env python3
"""
Analyze trade patterns to discover what works and what doesn't.
"""

import argparse
import json
from datetime import datetime
from pathlib import Path
from collections import defaultdict

DATA_DIR = Path(__file__).parent.parent / "data"
TRADES_FILE = DATA_DIR / "trades.json"


def load_trades():
    """Load trades from file."""
    if not TRADES_FILE.exists():
        return []
    with open(TRADES_FILE, "r") as f:
        data = json.load(f)
    return data.get("trades", [])


def calculate_win_rate(trades):
    """Calculate win rate for a list of trades."""
    if not trades:
        return 0, 0
    wins = len([t for t in trades if t["result"] == "WIN"])
    return wins / len(trades) * 100, len(trades)


def analyze_by_field(trades, field, min_trades=3):
    """Analyze win rate grouped by a field."""
    groups = defaultdict(list)
    
    for t in trades:
        value = t.get(field)
        if value is not None:
            groups[value].append(t)
    
    results = []
    for value, group_trades in groups.items():
        if len(group_trades) >= min_trades:
            win_rate, n = calculate_win_rate(group_trades)
            avg_pnl = sum(t["pnl_percent"] for t in group_trades) / n
            results.append({
                "value": value,
                "win_rate": win_rate,
                "n": n,
                "avg_pnl": avg_pnl
            })
    
    return sorted(results, key=lambda x: x["win_rate"], reverse=True)


def analyze_by_indicator(trades, indicator_name, ranges, min_trades=3):
    """Analyze win rate by indicator ranges."""
    results = []
    
    for range_name, (low, high) in ranges.items():
        matching = []
        for t in trades:
            ind_value = t.get("indicators", {}).get(indicator_name)
            if ind_value is not None and low <= ind_value < high:
                matching.append(t)
        
        if len(matching) >= min_trades:
            win_rate, n = calculate_win_rate(matching)
            results.append({
                "range": range_name,
                "win_rate": win_rate,
                "n": n
            })
    
    return results


def generate_insights(trades, min_trades=3):
    """Generate actionable insights from trade data."""
    insights = []
    overall_win_rate, total = calculate_win_rate(trades)
    
    # Analyze by direction
    direction_stats = analyze_by_field(trades, "direction", min_trades)
    for stat in direction_stats:
        diff = stat["win_rate"] - overall_win_rate
        if abs(diff) > 10:  # Significant difference
            emoji = "✅" if diff > 0 else "⚠️"
            action = "PREFER" if diff > 0 else "CAUTION"
            insights.append({
                "type": "direction",
                "emoji": emoji,
                "action": action,
                "message": f"{stat['value']} trades (win rate: {stat['win_rate']:.0f}%, n={stat['n']})",
                "impact": diff
            })
    
    # Analyze by day of week
    day_stats = analyze_by_field(trades, "day_of_week", min_trades)
    for stat in day_stats:
        diff = stat["win_rate"] - overall_win_rate
        if abs(diff) > 15:  # Significant difference
            emoji = "✅" if diff > 0 else "🚫"
            action = "PREFER" if diff > 0 else "AVOID"
            insights.append({
                "type": "day",
                "emoji": emoji,
                "action": action,
                "message": f"Trading on {stat['value'].title()} (win rate: {stat['win_rate']:.0f}%, n={stat['n']})",
                "impact": diff
            })
    
    # Analyze by leverage
    leverage_stats = analyze_by_field(trades, "leverage", min_trades)
    for stat in leverage_stats:
        if stat["value"] and stat["value"] >= 10:
            if stat["win_rate"] < 50:
                insights.append({
                    "type": "leverage",
                    "emoji": "⚠️",
                    "action": "CAUTION",
                    "message": f"High leverage ({stat['value']}x) trades (win rate: {stat['win_rate']:.0f}%, n={stat['n']})",
                    "impact": stat["win_rate"] - overall_win_rate
                })
    
    # Analyze by RSI ranges
    rsi_ranges = {
        "oversold (<30)": (0, 30),
        "neutral (30-70)": (30, 70),
        "overbought (>70)": (70, 100)
    }
    
    for t in trades:
        rsi = t.get("indicators", {}).get("rsi")
        if rsi is not None:
            rsi_stats = analyze_by_indicator(trades, "rsi", rsi_ranges, min_trades)
            for stat in rsi_stats:
                diff = stat["win_rate"] - overall_win_rate
                if abs(diff) > 15:
                    emoji = "✅" if diff > 0 else "🚫"
                    action = "PREFER" if diff > 0 else "AVOID"
                    insights.append({
                        "type": "rsi",
                        "emoji": emoji,
                        "action": action,
                        "message": f"RSI {stat['range']} (win rate: {stat['win_rate']:.0f}%, n={stat['n']})",
                        "impact": diff
                    })
            break  # Only analyze once
    
    # Sort by impact
    insights.sort(key=lambda x: abs(x["impact"]), reverse=True)
    return insights


def main():
    parser = argparse.ArgumentParser(description="Analyze trading patterns")
    parser.add_argument("--symbol", help="Filter by symbol")
    parser.add_argument("--direction", help="Filter by direction")
    parser.add_argument("--min-trades", type=int, default=3, help="Minimum trades for analysis")
    parser.add_argument("--json", action="store_true", help="Output as JSON")
    
    args = parser.parse_args()
    
    trades = load_trades()
    
    if not trades:
        print("❌ No trades logged yet. Use log_trade.py to log your first trade!")
        return
    
    # Apply filters
    if args.symbol:
        trades = [t for t in trades if t["symbol"] == args.symbol.upper()]
    if args.direction:
        trades = [t for t in trades if t["direction"] == args.direction.upper()]
    
    if len(trades) < args.min_trades:
        print(f"⚠️  Not enough trades ({len(trades)}) for meaningful analysis. Need at least {args.min_trades}.")
        return
    
    # Overall stats
    overall_win_rate, total = calculate_win_rate(trades)
    total_pnl = sum(t["pnl_percent"] for t in trades)
    
    print(f"""
🧠 TRADE PATTERN ANALYSIS
{'='*50}

📊 Overall Performance:
   Total Trades: {total}
   Win Rate: {overall_win_rate:.1f}%
   Total PnL: {total_pnl:+.2f}%
""")
    
    # By direction
    print("📈 By Direction:")
    for stat in analyze_by_field(trades, "direction", args.min_trades):
        emoji = "✅" if stat["win_rate"] >= 50 else "❌"
        print(f"   {emoji} {stat['value']}: {stat['win_rate']:.0f}% win rate (n={stat['n']}, avg PnL: {stat['avg_pnl']:+.2f}%)")
    
    # By day
    day_stats = analyze_by_field(trades, "day_of_week", args.min_trades)
    if day_stats:
        print("\n📅 By Day of Week:")
        for stat in day_stats:
            emoji = "✅" if stat["win_rate"] >= 50 else "❌"
            print(f"   {emoji} {stat['value'].title()}: {stat['win_rate']:.0f}% (n={stat['n']})")
    
    # By symbol
    symbol_stats = analyze_by_field(trades, "symbol", args.min_trades)
    if len(symbol_stats) > 1:
        print("\n💰 By Symbol:")
        for stat in symbol_stats:
            emoji = "✅" if stat["win_rate"] >= 50 else "❌"
            print(f"   {emoji} {stat['value']}: {stat['win_rate']:.0f}% (n={stat['n']})")
    
    # Insights
    insights = generate_insights(trades, args.min_trades)
    if insights:
        print(f"\n{'='*50}")
        print("🎯 KEY INSIGHTS:")
        print(f"{'='*50}\n")
        for i in insights[:5]:  # Top 5 insights
            print(f"{i['emoji']} {i['action']}: {i['message']}")
        print()
    
    if args.json:
        output = {
            "overall": {"win_rate": overall_win_rate, "total_trades": total, "total_pnl": total_pnl},
            "by_direction": analyze_by_field(trades, "direction", args.min_trades),
            "by_day": day_stats,
            "insights": insights
        }
        print("\n📄 JSON Output:")
        print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
```

### scripts/generate_rules.py

```python
#!/usr/bin/env python3
"""
Generate trading rules from historical trade data.
"""

import json
from datetime import datetime
from pathlib import Path
from collections import defaultdict

DATA_DIR = Path(__file__).parent.parent / "data"
TRADES_FILE = DATA_DIR / "trades.json"
RULES_FILE = DATA_DIR / "learned_rules.json"


def load_trades():
    """Load trades from file."""
    if not TRADES_FILE.exists():
        return []
    with open(TRADES_FILE, "r") as f:
        data = json.load(f)
    return data.get("trades", [])


def calculate_win_rate(trades):
    """Calculate win rate for a list of trades."""
    if not trades:
        return 0, 0
    wins = len([t for t in trades if t["result"] == "WIN"])
    return wins / len(trades) * 100, len(trades)


def generate_rules(trades, min_trades=5, confidence_threshold=65):
    """Generate trading rules based on patterns."""
    rules = []
    overall_wr, _ = calculate_win_rate(trades)
    
    # Rule: Direction preference
    directions = defaultdict(list)
    for t in trades:
        directions[t["direction"]].append(t)
    
    for direction, dir_trades in directions.items():
        if len(dir_trades) >= min_trades:
            wr, n = calculate_win_rate(dir_trades)
            if wr >= confidence_threshold:
                rules.append({
                    "type": "PREFER",
                    "category": "direction",
                    "condition": f"direction == {direction}",
                    "rule": f"PREFER {direction} positions",
                    "evidence": f"Win rate: {wr:.0f}% over {n} trades",
                    "win_rate": wr,
                    "sample_size": n,
                    "confidence": "HIGH" if n >= 10 else "MEDIUM"
                })
            elif wr <= (100 - confidence_threshold):
                rules.append({
                    "type": "AVOID",
                    "category": "direction",
                    "condition": f"direction == {direction}",
                    "rule": f"AVOID {direction} positions",
                    "evidence": f"Win rate: {wr:.0f}% over {n} trades",
                    "win_rate": wr,
                    "sample_size": n,
                    "confidence": "HIGH" if n >= 10 else "MEDIUM"
                })
    
    # Rule: Day of week
    days = defaultdict(list)
    for t in trades:
        day = t.get("day_of_week")
        if day:
            days[day].append(t)
    
    for day, day_trades in days.items():
        if len(day_trades) >= min_trades:
            wr, n = calculate_win_rate(day_trades)
            if wr >= confidence_threshold + 10:  # Higher threshold for day rules
                rules.append({
                    "type": "PREFER",
                    "category": "timing",
                    "condition": f"day_of_week == {day}",
                    "rule": f"PREFER trading on {day.title()}",
                    "evidence": f"Win rate: {wr:.0f}% over {n} trades",
                    "win_rate": wr,
                    "sample_size": n,
                    "confidence": "HIGH" if n >= 10 else "MEDIUM"
                })
            elif wr <= (100 - confidence_threshold - 10):
                rules.append({
                    "type": "AVOID",
                    "category": "timing",
                    "condition": f"day_of_week == {day}",
                    "rule": f"AVOID trading on {day.title()}",
                    "evidence": f"Win rate: {wr:.0f}% over {n} trades",
                    "win_rate": wr,
                    "sample_size": n,
                    "confidence": "HIGH" if n >= 10 else "MEDIUM"
                })
    
    # Rule: Leverage
    high_lev = [t for t in trades if t.get("leverage") and t["leverage"] >= 10]
    low_lev = [t for t in trades if t.get("leverage") and t["leverage"] < 10]
    
    if len(high_lev) >= min_trades:
        wr, n = calculate_win_rate(high_lev)
        if wr <= 45:  # High leverage with low win rate
            rules.append({
                "type": "AVOID",
                "category": "risk",
                "condition": "leverage >= 10",
                "rule": "AVOID leverage >= 10x",
                "evidence": f"Win rate: {wr:.0f}% over {n} high-leverage trades",
                "win_rate": wr,
                "sample_size": n,
                "confidence": "HIGH" if n >= 10 else "MEDIUM"
            })
    
    # Rule: RSI-based
    rsi_trades = [t for t in trades if t.get("indicators", {}).get("rsi") is not None]
    
    oversold = [t for t in rsi_trades if t["indicators"]["rsi"] < 30]
    overbought = [t for t in rsi_trades if t["indicators"]["rsi"] > 70]
    
    if len(oversold) >= min_trades:
        # Check LONG on oversold
        oversold_longs = [t for t in oversold if t["direction"] == "LONG"]
        if len(oversold_longs) >= 3:
            wr, n = calculate_win_rate(oversold_longs)
            if wr >= confidence_threshold:
                rules.append({
                    "type": "PREFER",
                    "category": "indicator",
                    "condition": "RSI < 30 AND direction == LONG",
                    "rule": "PREFER LONG when RSI < 30 (oversold)",
                    "evidence": f"Win rate: {wr:.0f}% over {n} trades",
                    "win_rate": wr,
                    "sample_size": n,
                    "confidence": "HIGH" if n >= 10 else "MEDIUM"
                })
    
    if len(overbought) >= min_trades:
        # Check SHORT on overbought
        overbought_shorts = [t for t in overbought if t["direction"] == "SHORT"]
        if len(overbought_shorts) >= 3:
            wr, n = calculate_win_rate(overbought_shorts)
            if wr >= confidence_threshold:
                rules.append({
                    "type": "PREFER",
                    "category": "indicator",
                    "condition": "RSI > 70 AND direction == SHORT",
                    "rule": "PREFER SHORT when RSI > 70 (overbought)",
                    "evidence": f"Win rate: {wr:.0f}% over {n} trades",
                    "win_rate": wr,
                    "sample_size": n,
                    "confidence": "HIGH" if n >= 10 else "MEDIUM"
                })
    
    # Sort rules by confidence and win rate
    rules.sort(key=lambda x: (x["confidence"] == "HIGH", x["win_rate"]), reverse=True)
    
    return rules


def save_rules(rules):
    """Save rules to file."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    output = {
        "generated_at": datetime.now().isoformat(),
        "total_rules": len(rules),
        "rules": rules
    }
    with open(RULES_FILE, "w") as f:
        json.dump(output, f, indent=2)
    return RULES_FILE


def main():
    trades = load_trades()
    
    if not trades:
        print("❌ No trades logged yet. Log some trades first!")
        return
    
    if len(trades) < 5:
        print(f"⚠️  Only {len(trades)} trades. Need at least 5 for rule generation.")
        print("   Keep logging trades to discover patterns!")
        return
    
    rules = generate_rules(trades)
    
    print(f"""
🧠 LEARNED TRADING RULES
{'='*50}
Generated from {len(trades)} trades
{'='*50}
""")
    
    if not rules:
        print("📊 Not enough data to generate confident rules yet.")
        print("   Keep trading! Patterns will emerge with more data.")
        return
    
    # Group by type
    prefer_rules = [r for r in rules if r["type"] == "PREFER"]
    avoid_rules = [r for r in rules if r["type"] == "AVOID"]
    
    if prefer_rules:
        print("✅ PREFER (high win rate patterns):\n")
        for r in prefer_rules:
            conf = "🔥" if r["confidence"] == "HIGH" else "📊"
            print(f"   {conf} {r['rule']}")
            print(f"      └─ {r['evidence']}\n")
    
    if avoid_rules:
        print("🚫 AVOID (low win rate patterns):\n")
        for r in avoid_rules:
            conf = "⚠️" if r["confidence"] == "HIGH" else "📊"
            print(f"   {conf} {r['rule']}")
            print(f"      └─ {r['evidence']}\n")
    
    # Save rules
    rules_file = save_rules(rules)
    print(f"💾 Rules saved to: {rules_file}")


if __name__ == "__main__":
    main()
```

### scripts/log_trade.py

```python
#!/usr/bin/env python3
"""
Log trades with full context for self-learning analysis.
"""

import argparse
import json
import os
import sys
from datetime import datetime
from pathlib import Path
import uuid

DATA_DIR = Path(__file__).parent.parent / "data"
TRADES_FILE = DATA_DIR / "trades.json"


def load_trades():
    """Load existing trades from file."""
    if TRADES_FILE.exists():
        with open(TRADES_FILE, "r") as f:
            return json.load(f)
    return {"trades": [], "metadata": {"created": datetime.now().isoformat()}}


def save_trades(data):
    """Save trades to file."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    data["metadata"]["updated"] = datetime.now().isoformat()
    with open(TRADES_FILE, "w") as f:
        json.dump(data, f, indent=2)


def log_trade(args):
    """Log a new trade."""
    data = load_trades()
    
    trade = {
        "id": str(uuid.uuid4())[:8],
        "timestamp": datetime.now().isoformat(),
        "symbol": args.symbol.upper(),
        "direction": args.direction.upper(),
        "entry": float(args.entry),
        "exit": float(args.exit),
        "pnl_percent": float(args.pnl_percent),
        "result": args.result.upper(),
        "leverage": int(args.leverage) if args.leverage else None,
        "reason": args.reason,
        "indicators": json.loads(args.indicators) if args.indicators else {},
        "market_context": json.loads(args.market_context) if args.market_context else {},
        "notes": args.notes
    }
    
    # Extract day/hour from timestamp for analysis
    dt = datetime.now()
    trade["day_of_week"] = dt.strftime("%A").lower()
    trade["hour"] = dt.hour
    
    data["trades"].append(trade)
    save_trades(data)
    
    emoji = "✅" if trade["result"] == "WIN" else "❌"
    print(f"{emoji} Trade logged: {trade['symbol']} {trade['direction']} | PnL: {trade['pnl_percent']:+.2f}% | ID: {trade['id']}")
    return trade


def list_trades(args):
    """List recent trades."""
    data = load_trades()
    trades = data["trades"]
    
    if not trades:
        print("No trades logged yet.")
        return
    
    # Get last N trades
    n = args.last if args.last else len(trades)
    recent = trades[-n:]
    
    print(f"\n📊 Last {len(recent)} trades:\n")
    print(f"{'ID':<10} {'Date':<12} {'Symbol':<10} {'Dir':<6} {'PnL %':<8} {'Result':<6}")
    print("-" * 60)
    
    for t in recent:
        dt = datetime.fromisoformat(t["timestamp"]).strftime("%m/%d %H:%M")
        emoji = "✅" if t["result"] == "WIN" else "❌"
        print(f"{t['id']:<10} {dt:<12} {t['symbol']:<10} {t['direction']:<6} {t['pnl_percent']:+.2f}%   {emoji}")


def show_stats(args):
    """Show overall statistics."""
    data = load_trades()
    trades = data["trades"]
    
    if not trades:
        print("No trades logged yet.")
        return
    
    wins = [t for t in trades if t["result"] == "WIN"]
    losses = [t for t in trades if t["result"] == "LOSS"]
    
    total_pnl = sum(t["pnl_percent"] for t in trades)
    avg_win = sum(t["pnl_percent"] for t in wins) / len(wins) if wins else 0
    avg_loss = sum(t["pnl_percent"] for t in losses) / len(losses) if losses else 0
    
    win_rate = len(wins) / len(trades) * 100 if trades else 0
    
    print(f"""
📈 TRADING STATISTICS
{'='*40}

Total Trades:    {len(trades)}
Wins:            {len(wins)} ({win_rate:.1f}%)
Losses:          {len(losses)} ({100-win_rate:.1f}%)

Total PnL:       {total_pnl:+.2f}%
Avg Win:         {avg_win:+.2f}%
Avg Loss:        {avg_loss:+.2f}%

Profit Factor:   {abs(avg_win/avg_loss):.2f}x (if > 1 = profitable)
""")
    
    # By direction
    longs = [t for t in trades if t["direction"] == "LONG"]
    shorts = [t for t in trades if t["direction"] == "SHORT"]
    
    if longs:
        long_wins = len([t for t in longs if t["result"] == "WIN"])
        print(f"LONG Win Rate:   {long_wins/len(longs)*100:.1f}% (n={len(longs)})")
    
    if shorts:
        short_wins = len([t for t in shorts if t["result"] == "WIN"])
        print(f"SHORT Win Rate:  {short_wins/len(shorts)*100:.1f}% (n={len(shorts)})")


def main():
    parser = argparse.ArgumentParser(description="Log and analyze trades")
    parser.add_argument("--list", action="store_true", help="List trades")
    parser.add_argument("--last", type=int, help="Show last N trades")
    parser.add_argument("--stats", action="store_true", help="Show statistics")
    
    # Trade logging arguments
    parser.add_argument("--symbol", help="Trading pair (e.g., BTCUSDT)")
    parser.add_argument("--direction", choices=["LONG", "SHORT", "long", "short"], help="Trade direction")
    parser.add_argument("--entry", type=float, help="Entry price")
    parser.add_argument("--exit", type=float, help="Exit price")
    parser.add_argument("--pnl_percent", "--pnl", type=float, help="PnL percentage")
    parser.add_argument("--leverage", type=int, help="Leverage used")
    parser.add_argument("--reason", help="Reason for entry")
    parser.add_argument("--indicators", help="JSON string with indicators")
    parser.add_argument("--market_context", help="JSON string with market context")
    parser.add_argument("--result", choices=["WIN", "LOSS", "win", "loss"], help="Trade result")
    parser.add_argument("--notes", help="Additional notes")
    
    args = parser.parse_args()
    
    if args.stats:
        show_stats(args)
    elif args.list or args.last:
        list_trades(args)
    elif args.symbol and args.direction and args.entry and args.exit and args.pnl_percent and args.result:
        log_trade(args)
    else:
        parser.print_help()
        print("\n⚠️  To log a trade, provide: --symbol, --direction, --entry, --exit, --pnl_percent, --result")


if __name__ == "__main__":
    main()
```

### scripts/update_memory.py

```python
#!/usr/bin/env python3
"""
Auto-update agent MEMORY.md with learned trading rules.
"""

import argparse
import json
from datetime import datetime
from pathlib import Path
import re

DATA_DIR = Path(__file__).parent.parent / "data"
RULES_FILE = DATA_DIR / "learned_rules.json"


def load_rules():
    """Load learned rules from file."""
    if not RULES_FILE.exists():
        return None
    with open(RULES_FILE, "r") as f:
        return json.load(f)


def generate_memory_section(rules_data):
    """Generate markdown section for MEMORY.md."""
    if not rules_data or not rules_data.get("rules"):
        return None
    
    rules = rules_data["rules"]
    generated_at = rules_data.get("generated_at", datetime.now().isoformat())
    
    section = f"""

---

## 🧠 LEARNED RULES (Auto-Generated)

*Last updated: {datetime.fromisoformat(generated_at).strftime('%Y-%m-%d %H:%M')}*
*Based on {rules_data.get('total_rules', len(rules))} patterns from trade history*

### ✅ PREFER (High Win Rate Patterns)

"""
    
    prefer_rules = [r for r in rules if r["type"] == "PREFER"]
    avoid_rules = [r for r in rules if r["type"] == "AVOID"]
    
    if prefer_rules:
        for r in prefer_rules:
            conf = "HIGH" if r["confidence"] == "HIGH" else "MEDIUM"
            section += f"- **{r['rule']}** ({r['evidence']}) [{conf}]\n"
    else:
        section += "- *No high-confidence PREFER rules yet*\n"
    
    section += "\n### 🚫 AVOID (Low Win Rate Patterns)\n\n"
    
    if avoid_rules:
        for r in avoid_rules:
            conf = "HIGH" if r["confidence"] == "HIGH" else "MEDIUM"
            section += f"- **{r['rule']}** ({r['evidence']}) [{conf}]\n"
    else:
        section += "- *No high-confidence AVOID rules yet*\n"
    
    section += """
### 📋 How to Use These Rules

1. **Before opening a trade:** Check if any AVOID rules apply
2. **When conditions match PREFER:** Consider the setup more seriously
3. **Confidence levels:** HIGH = 10+ trades, MEDIUM = 5-9 trades

> ⚠️ These rules are learned from YOUR trading history. They reflect your actual performance, not theoretical strategies.

"""
    
    return section


def update_memory_file(memory_path, dry_run=False):
    """Update MEMORY.md with learned rules."""
    rules_data = load_rules()
    
    if not rules_data:
        print("❌ No learned rules found. Run generate_rules.py first!")
        return False
    
    new_section = generate_memory_section(rules_data)
    if not new_section:
        print("❌ Could not generate rules section.")
        return False
    
    memory_path = Path(memory_path)
    
    if not memory_path.exists():
        print(f"❌ Memory file not found: {memory_path}")
        return False
    
    with open(memory_path, "r") as f:
        content = f.read()
    
    # Remove existing learned rules section if present
    pattern = r'\n---\n\n## 🧠 LEARNED RULES \(Auto-Generated\).*?(?=\n---\n|\n## [^🧠]|\Z)'
    content = re.sub(pattern, '', content, flags=re.DOTALL)
    
    # Remove trailing whitespace
    content = content.rstrip()
    
    # Add new section
    new_content = content + new_section
    
    if dry_run:
        print("📄 DRY RUN - Would add this section:\n")
        print("=" * 50)
        print(new_section)
        print("=" * 50)
        return True
    
    # Write updated content
    with open(memory_path, "w") as f:
        f.write(new_content)
    
    print(f"✅ Updated: {memory_path}")
    print(f"   Added {len(rules_data['rules'])} learned rules")
    return True


def main():
    parser = argparse.ArgumentParser(description="Update MEMORY.md with learned rules")
    parser.add_argument("--memory-path", required=True, help="Path to MEMORY.md")
    parser.add_argument("--dry-run", action="store_true", help="Preview changes without writing")
    
    args = parser.parse_args()
    
    success = update_memory_file(args.memory_path, args.dry_run)
    
    if success and not args.dry_run:
        print("\n🧠 Agent memory updated with learned trading rules!")
        print("   The agent will now consider these patterns in future trades.")


if __name__ == "__main__":
    main()
```

