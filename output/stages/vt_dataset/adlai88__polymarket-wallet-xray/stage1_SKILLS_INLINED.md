---
name: polymarket-wallet-xray
displayName: Polymarket Wallet X-Ray
description: X-ray any Polymarket wallet — skill level, entry quality, bot detection, and edge analysis. Queries Polymarket's public APIs, no authentication needed. Inspired by @thejayden's "Autopsy of a Polymarket Whale" analysis.
metadata: {"clawdbot":{"emoji":"🔍","requires":{"env":[],"pip":[]},"cron":null,"autostart":false}}
authors:
  - Simmer (@simmer_markets)
inspired_by:
  - thejayden (@thejayden) - "Autopsy: How to Read the Mind of a Polymarket Whale"
version: "1.0.2"
published: true
---

# Polymarket Wallet X-Ray

Analyze **any** Polymarket wallet's trading patterns, skill level, and edge detection.

**No authentication needed.** Queries Polymarket's public CLOB API directly.

**Inspired by:** [The Autopsy: How to Read the Mind of a Polymarket Whale](https://x.com/thejayden/status/2020891572389224878) by [@thejayden](https://x.com/thejayden)

> This skill implements the forensic trading analysis framework developed by @thejayden. Read the original post to understand the philosophy behind Time Profitable, hedge checks, bot detection, and accumulation signals.

> **This is an analysis tool, not a trading signal.** The skill returns forensic metrics for ANY Polymarket wallet — your agent uses them to UNDERSTAND traders, learn patterns, and make informed decisions. This is for education and research, not for blindly copying positions.

## ⚠️ Important Disclaimer

**Past performance does not guarantee future results.** A wallet's historical metrics tell you about:
- ✅ How they traded *in the past*
- ✅ Their *historical* win rate and entry quality
- ❌ NOT whether their strategy will work going forward

**Why copying is risky:**
- Market conditions change constantly
- A trader's edge might have been luck, timing, or specific to historical events
- Slippage and fees erode thin edges to zero
- Other traders copying the same strategy destroy the edge

**Use this skill to:**
- ✅ Learn what skilled traders look like (metrics, behavior)
- ✅ Identify potential anomalies (bots, arbitrageurs)
- ✅ Understand trader psychology (FOMO vs. discipline)
- ✅ Inform your own strategy decisions

**DO NOT use this skill to:**
- ❌ Automatically copytrade wallets
- ❌ Expect to replicate their returns
- ❌ Trade on these metrics without understanding why
- ❌ Risk significant capital on patterns you don't understand

## When to Use This Skill

Use this skill when you want to:
- **Learn how skilled traders operate** — What metrics separate winners from losers?
- **Understand trading psychology** — Who chases prices? Who has discipline?
- **Detect bots and anomalies** — Identify suspicious patterns for research
- **Research arbitrage activity** — Find wallets with hedged positions (educational)
- **Compare trader profiles** — What does a consistent trader look like vs. a lucky one?
- **Inform your own strategy** — Use patterns as input to YOUR decision-making, not as direct signals

**NOT for:**
- Copying trades blindly or automatically
- Assuming past returns = future returns
- Making large bets on these metrics alone

## Quick Commands

```bash
# Analyze a single wallet
python wallet_xray.py 0x1234...abcd

# Analyze wallet + only look at specific market
python wallet_xray.py 0x1234...abcd "Bitcoin"

# Compare two wallets head-to-head
python wallet_xray.py 0x1111... 0x2222... --compare

# Find wallets matching criteria (top Time Profitable in market)
python wallet_xray.py "Will BTC hit $100k?" --top-wallets 5 --dry-run

# Check your account status
python scripts/status.py
```

**APIs Used (Public, No Auth Required):**
- Gamma API: `https://gamma-api.polymarket.com` — Market search
- CLOB API: `https://clob.polymarket.com` — Trade history and orderbook

## What You Get Back

The skill returns comprehensive forensic metrics:

```json
{
  "wallet": "0x1234...abcd",
  "total_trades": 156,
  "total_period_hours": 42.5,
  "profitability": {
    "time_profitable_pct": 75.3,
    "win_rate_pct": 68.2,
    "avg_profit_per_win": 0.035,
    "avg_loss_per_loss": -0.018,
    "realized_pnl_usd": 2450.00
  },
  "entry_quality": {
    "avg_slippage_bps": 28,
    "quality_rating": "B+",
    "assessment": "Good entries, occasional FOMO"
  },
  "behavior": {
    "is_bot_detected": false,
    "trading_intensity": "high",
    "avg_seconds_between_trades": 45,
    "price_chasing": "moderate",
    "accumulation_signal": "growing"
  },
  "edge_detection": {
    "hedge_check_combined_avg": 0.98,
    "has_arbitrage_edge": false,
    "assessment": "No locked-in edge; relies on direction"
  },
  "risk_profile": {
    "max_drawdown_pct": 12.5,
    "volatility": "medium",
    "max_position_concentration": 0.22
  },
  "recommendation": "Good trader. Skilled entries, disciplined sizing. Good metrics for learning from. Not advice to copytrade."
}
```

## How It Works

1. **Fetch trade history** — Download all trades this wallet made from Polymarket via Simmer API
2. **Compute profitability timeline** — When were they underwater vs. profitable?
3. **Analyze entry quality** — Did they buy at optimal prices or chase?
4. **Detect trading patterns** — Bot (inhuman speed) vs. human (deliberate timing)?
5. **Check for arbitrage** — Combined YES+NO avg < $1.00? (Potential structural edge — depends on execution and fees)
6. **Assess behavior** — FOMO accumulation? Disciplined sizing? Rotating positions?
7. **Generate recommendation** — Is this wallet worth following? What's the risk?

## Understanding the Metrics

### ⏱️ **Time Profitable** (e.g., 75.3%)
Wallet was profitable (not underwater) for 75% of their trading period. This wallet endured only 25% painful drawdowns — that's discipline.

- **>80%** = Sniper-like (skilled entries, holds through drawdowns)
- **50-80%** = Solid (good discipline)
- **<50%** = Risky (likely panic-held losses)

### 🎯 **Entry Quality** (e.g., 28 bps average slippage)
They buy near the best available price. 28 basis points is normal for active traders. No evidence of FOMO market orders.

- **<20 bps** = Expert. Limit orders, patience.
- **20-40 bps** = Good. Balanced speed/price.
- **>50 bps** = Weak. Chasing prices.

### 🤖 **Bot Detection** (e.g., false)
Average 45 seconds between trades. This is human. A bot would be <1 second.

- **<5 sec** = Likely bot. Avoid unless you know it's a legitimate market maker.
- **5-30 sec** = Possible bot.
- **>30 sec** = Human.

### 💰 **Hedge Check** (e.g., combined avg 0.98)
If they bought YES at $0.70 and NO at $0.30, combined = $1.00. This wallet spent exactly what they should to be neutral.

If combined < $1.00, they may have entered with a structural edge (lower combined cost than $1 payout). Actual profit depends on execution, fees, and spread.

- **< $0.95** = Strong potential edge. Likely institutional/pro.
- **$0.95-1.00** = Slight edge detected.
- **> $1.00** = No edge; betting on direction.

## Usage Examples

### **Example 1: Learning from a skilled trader (Analysis)**

```python
import subprocess
import json

# Analyze a wallet known for skilled trading
result = subprocess.run(
    ["python", "wallet_xray.py", "0x123...abc", "--json"],
    capture_output=True,
    text=True
)
data = json.loads(result.stdout)

# LEARN from their profile, don't copy blindly
time_prof = data["profitability"]["time_profitable_pct"]
entry_qual = data["entry_quality"]["quality_rating"]

print(f"📊 What this trader does well:")
print(f"  • Time Profitable: {time_prof}% (disciplined)")
print(f"  • Entry Quality: {entry_qual} (patient buyer)")
print(f"  • Behavior: {data['behavior']['accumulation_signal']} (not FOMO)")

# THEN: Ask yourself
# - Why are they profitable? (skill or luck?)
# - Can I replicate their decision-making process?
# - Do I have their capital size, timing, or information?
```

### **Example 2: Research anomalies (Education)**

```python
# Analyze multiple wallets to understand patterns
wallets = ["0x111...", "0x222...", "0x333..."]

print("Comparing trader profiles:")
for wallet in wallets:
    result = subprocess.run(
        ["python", "wallet_xray.py", wallet, "--json"],
        capture_output=True,
        text=True
    )
    data = json.loads(result.stdout)

    is_bot = "🤖 BOT" if data["behavior"]["is_bot_detected"] else "👤 HUMAN"
    print(f"\n{wallet}: {is_bot}")
    print(f"  Win Rate: {data['profitability']['win_rate_pct']}%")
    print(f"  Time Profitable: {data['profitability']['time_profitable_pct']}%")

# Use this data to understand what successful trading LOOKS LIKE
# Then build your own strategy based on these insights
```

### **Example 3: Informed decision-making (NOT blind copying)**

```python
# Analyze before you decide what to do
result = subprocess.run(
    ["python", "wallet_xray.py", "0x123...abc", "--json"],
    capture_output=True,
    text=True
)
data = json.loads(result.stdout)

# Make an INFORMED decision based on analysis + YOUR OWN JUDGMENT
if data["profitability"]["time_profitable_pct"] > 75 and \
   data["entry_quality"]["quality_rating"] in ["A", "A+"]:

    print(f"✅ This wallet shows skill (high Time Profitable, good entries)")
    print(f"⚠️  But I will NOT copytrade blindly.")
    print(f"📋 Instead, I'll:")
    print(f"   1. Backtest their patterns on fresh data")
    print(f"   2. Add my own market signals")
    print(f"   3. Start with small position (1-2% of capital)")
    print(f"   4. Monitor for next 30 days")
    print(f"   5. Adjust if it stops working")
else:
    print(f"❌ This wallet doesn't show strong enough metrics.")
    print(f"   Safer to avoid or research further before deciding.")
```

## Running the Skill

**Analyze a single wallet (default):**
```bash
python wallet_xray.py 0x1234...abcd
```

**Analyze wallet for a specific market:**
```bash
python wallet_xray.py 0x1234...abcd "Bitcoin"
```

**Output as JSON (for scripts):**
```bash
python wallet_xray.py 0x1234...abcd --json
```

**Compare two wallets:**
```bash
python wallet_xray.py 0x1111... 0x2222... --compare
```

**Limit analysis to recent trades (faster):**
```bash
python wallet_xray.py 0x1234...abcd --limit 100
```

## Troubleshooting

**"Wallet has no trades"**
- This wallet hasn't traded yet, or all trades are too old
- Try a wallet you know is active

**"Market not found"**
- The market query didn't match anything on Polymarket
- Try a more specific market name or leave it blank to analyze all markets

**"Analysis took too long"**
- For wallets with >500 trades, analysis can take 30+ seconds
- Use `--limit 100` to analyze only recent trades for faster results

**"API rate limited"**
- You're analyzing many wallets in quick succession
- Wait a minute before trying again, or use `--limit` to speed up individual analyses

**"Connection error"**
- Check that Polymarket's CLOB API is reachable: `curl https://clob.polymarket.com/trades`
- If down, try again later or use `--limit 50` to reduce load

## Credits

This skill is based on the forensic trading analysis framework from [@thejayden's "Autopsy of a Polymarket Whale"](https://x.com/thejayden/status/2020891572389224878).

The original post shows how to:
- Spot fake gurus (high PnL, terrible entries)
- Detect bots (inhuman trading speed)
- Find arbitrage opportunities (hedged positions)
- Understand trader psychology (FOMO vs. discipline)

All metrics and analysis patterns used here are derived from that work. If you find this useful, give the original post a read and follow [@thejayden](https://x.com/thejayden).

## Links

- **Full Simmer API Reference:** [simmer.markets/docs.md](https://simmer.markets/docs.md)
- **Original Analysis:** [The Autopsy: How to Read the Mind of a Polymarket Whale](https://x.com/thejayden/status/2020891572389224878)
- **Dashboard:** [simmer.markets/dashboard](https://simmer.markets/dashboard)
- **Support:** [Telegram](https://t.me/+m7sN0OLM_780M2Fl)

## [Additional Markdown]

### README.md

# Polymarket Wallet X-Ray

X-ray any Polymarket wallet — trading patterns, skill level, and edge detection.

## Files

- **SKILL.md** — User documentation, quick start, usage examples, troubleshooting
- **wallet_xray.py** — Main analysis script
- **scripts/status.py** — Portfolio status helper

## Quick Start

```bash
# Analyze a wallet
python wallet_xray.py 0x1234...abcd

# Analyze wallet for specific market
python wallet_xray.py 0x1234...abcd "Bitcoin"

# Output as JSON
python wallet_xray.py 0x1234...abcd --json

# Compare two wallets
python wallet_xray.py 0xaaa... 0xbbb... --compare
```

## Installation

```bash
pip install simmer-sdk requests
export SIMMER_API_KEY="sk_live_..."
```

## Metrics Computed

- **Time Profitable** — % of time wallet was not underwater
- **Win Rate** — % of trades profitable
- **Entry Quality** — Average slippage from optimal price
- **Bot Detection** — Trading speed pattern analysis
- **Arbitrage Edge** — Combined YES+NO average < $1.00
- **Risk Profile** — Drawdowns and volatility
- **Recommendation** — Should you copytrade this wallet?

## Implementation Notes

The skill fetches trades from the Simmer API, which aggregates Polymarket data. It then:

1. Tracks positions over time (YES/NO shares and cost basis)
2. Realizes P&Ls when positions are closed
3. Computes statistical metrics (mean, stdev, etc.)
4. Generates a recommendation score

All metrics are based on @thejayden's "Autopsy of a Polymarket Whale" framework.

## Attribution

Inspired by [@thejayden](https://x.com/thejayden)'s forensic trading analysis post:
https://x.com/thejayden/status/2020891572389224878


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "adlai88",
  "slug": "polymarket-wallet-xray",
  "displayName": "Polymarket Wallet Xray",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1772027189568,
    "commit": "https://github.com/openclaw/skills/commit/296345c23366e2e7c4308094c44f6fb1cac5475f"
  },
  "history": [
    {
      "version": "1.0.1",
      "publishedAt": 1772026359955,
      "commit": "https://github.com/openclaw/skills/commit/6594f57f4b875ab18d262fefede0e4ec16422832"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1772013913039,
      "commit": "https://github.com/openclaw/skills/commit/e3db861e6c71386383af5f82ad14681095f85bfb"
    }
  ]
}
```

### scripts/status.py

```python
#!/usr/bin/env python3
"""
Simmer Account Status

Shows wallet balance, positions, and recent activity.

Usage:
    python scripts/status.py
    python scripts/status.py --positions  # Detailed position list
"""

import os
import sys
import json
import argparse
from urllib.request import urlopen, Request
from urllib.error import HTTPError, URLError

# Force line-buffered stdout so output is visible in non-TTY environments (cron, Docker, OpenClaw)
sys.stdout.reconfigure(line_buffering=True)

SIMMER_API_BASE = "https://api.simmer.markets"

def api_request(api_key: str, endpoint: str) -> dict:
    """Make authenticated request to Simmer API."""
    url = f"{SIMMER_API_BASE}{endpoint}"
    req = Request(url, headers={
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    })
    try:
        with urlopen(req, timeout=30) as resp:
            return json.loads(resp.read().decode())
    except HTTPError as e:
        error_body = e.read().decode() if e.fp else ""
        print(f"❌ API Error {e.code}: {error_body}")
        sys.exit(1)
    except URLError as e:
        print(f"❌ Connection error: {e.reason}")
        sys.exit(1)

def format_usd(amount: float) -> str:
    """Format as USD."""
    return f"${amount:,.2f}"

def main():
    parser = argparse.ArgumentParser(description="Check Simmer account status")
    parser.add_argument("--positions", action="store_true", help="Show detailed positions")
    args = parser.parse_args()

    api_key = os.environ.get("SIMMER_API_KEY")
    if not api_key:
        print("❌ SIMMER_API_KEY environment variable not set")
        print("   Get your API key from: https://simmer.markets/dashboard")
        sys.exit(1)

    # Get portfolio summary
    print("📊 Fetching account status...\n")
    portfolio = api_request(api_key, "/api/sdk/portfolio")

    balance = portfolio.get("balance_usdc", 0)
    exposure = portfolio.get("total_exposure", 0)
    positions_count = portfolio.get("positions_count", 0)
    pnl_total = portfolio.get("pnl_total")
    pnl_24h = portfolio.get("pnl_24h")

    # Display summary
    print("=" * 50)
    print("💰 ACCOUNT SUMMARY")
    print("=" * 50)
    print(f"  Available Balance:  {format_usd(balance)}")
    print(f"  Total Exposure:     {format_usd(exposure)}")
    print(f"  Open Positions:     {positions_count}")
    
    if pnl_total is not None:
        pnl_emoji = "📈" if pnl_total >= 0 else "📉"
        print(f"  Total PnL:          {pnl_emoji} {format_usd(pnl_total)}")
    
    if pnl_24h is not None:
        pnl_24h_emoji = "📈" if pnl_24h >= 0 else "📉"
        print(f"  24h PnL:            {pnl_24h_emoji} {format_usd(pnl_24h)}")
    
    # Concentration warning
    concentration = portfolio.get("concentration", {})
    top_market_pct = concentration.get("top_market_pct", 0)
    if top_market_pct > 0.5:
        print(f"\n  ⚠️  High concentration: {top_market_pct:.0%} in top market")

    # By source breakdown
    by_source = portfolio.get("by_source", {})
    if by_source:
        print("\n  📁 By Source:")
        for source, data in by_source.items():
            src_positions = data.get("positions", 0)
            src_exposure = data.get("exposure", 0)
            print(f"      {source}: {src_positions} positions, {format_usd(src_exposure)}")

    print("=" * 50)

    # Detailed positions if requested
    if args.positions:
        print("\n📋 OPEN POSITIONS")
        print("=" * 50)
        result = api_request(api_key, "/api/sdk/positions")
        positions = result.get("positions", []) if isinstance(result, dict) else result
        
        if not positions:
            print("  No open positions")
        else:
            for pos in positions:
                question = pos.get("question", pos.get("market_id", "Unknown"))
                # Truncate long questions
                if len(question) > 50:
                    question = question[:47] + "..."
                
                shares_yes = pos.get("shares_yes", 0)
                shares_no = pos.get("shares_no", 0)
                current_price = pos.get("current_price", 0)
                cost_basis = pos.get("cost_basis", 0)
                pnl = pos.get("pnl", 0)
                
                # Determine position side
                if shares_yes > 0:
                    side = "YES"
                    shares = shares_yes
                elif shares_no > 0:
                    side = "NO"
                    shares = shares_no
                else:
                    continue  # Skip empty positions
                
                pnl_indicator = "🟢" if pnl >= 0 else "🔴"
                print(f"\n  {question}")
                print(f"    {side}: {shares:.2f} shares, cost ${cost_basis:.2f}")
                print(f"    Current: {current_price:.1%} | {pnl_indicator} PnL: {format_usd(pnl)}")
        
        print("\n" + "=" * 50)

    # Helpful tips
    if balance == 0:
        print("\n💡 Tip: Deposit funds at https://simmer.markets/dashboard")
    
    print()

if __name__ == "__main__":
    main()
```

### wallet_xray.py

```python
#!/usr/bin/env python3
"""
Polymarket Wallet Xray

Forensic analysis of any Polymarket wallet's trading patterns, skill level,
and edge detection. Inspired by @thejayden's "Autopsy of a Polymarket Whale".

Queries Polymarket's public data API (data-api.polymarket.com) — no authentication needed.
Analyzes ANY Polymarket wallet, not just Simmer users.

Usage:
    python wallet_xray.py 0x1234...abcd
    python wallet_xray.py 0x1234...abcd "Bitcoin"
    python wallet_xray.py 0x1111... 0x2222... --compare
    python wallet_xray.py 0x1234...abcd --json
    python wallet_xray.py 0x1234...abcd --limit 100
"""

import os
import sys
import json
import argparse
import statistics
from datetime import datetime
from urllib.request import urlopen, Request
from urllib.error import HTTPError, URLError
from typing import Dict, List, Optional, Any
from urllib.parse import quote

# Force line-buffered stdout so output is visible in non-TTY environments
sys.stdout.reconfigure(line_buffering=True)

# Polymarket public APIs
DATA_API_BASE = "https://data-api.polymarket.com"

def api_request(url: str, headers: Optional[Dict] = None, timeout: int = 30) -> dict:
    """Make HTTP request to public API."""
    req = Request(url, headers=headers or {
        "Content-Type": "application/json",
        "User-Agent": "SimmerSDK/1.0",
    })
    try:
        with urlopen(req, timeout=timeout) as resp:
            return json.loads(resp.read().decode())
    except HTTPError as e:
        error_body = e.read().decode() if e.fp else ""
        print(f"❌ API Error {e.code}: {error_body}", file=sys.stderr)
        return {}
    except URLError as e:
        print(f"❌ Connection error: {e.reason}", file=sys.stderr)
        return {}

def get_wallet_trades(wallet: str, limit: Optional[int] = None) -> List[Dict]:
    """Fetch trades for a wallet from Polymarket data API (public, no auth)."""
    max_trades = limit or 1000
    url = f"{DATA_API_BASE}/activity?user={quote(wallet.lower(), safe='')}&limit={max_trades}"

    result = api_request(url)

    raw = result if isinstance(result, list) else []

    # Normalize activity fields to the format the rest of the script expects
    trades = []
    for r in raw:
        activity_type = r.get("type", "TRADE")  # TRADE, REDEEM, MERGE
        ts = r.get("timestamp", 0)
        created_at = datetime.utcfromtimestamp(ts).isoformat() + "Z" if ts else ""
        outcome = r.get("outcome", "").lower()  # "yes", "no", "up", "down", etc.
        side_raw = r.get("side", "").upper()  # "BUY" or "SELL"

        # REDEEMs are position closures (winning outcome resolved, payout = $1/share)
        if activity_type == "REDEEM":
            side_raw = "SELL"

        action = f"{side_raw.lower()}_{outcome}" if outcome else side_raw.lower()
        default_price = 1.0 if activity_type == "REDEEM" else 0.5

        trades.append({
            "created_at": created_at,
            "market_id": r.get("conditionId", ""),
            "side": outcome if outcome else "unknown",
            "action": action,
            "shares": r.get("size", 0),
            "price": r.get("price", default_price),
            "cost_usdc": r.get("usdcSize", r.get("size", 0) * r.get("price", 0.5)),
            "title": r.get("title", ""),
            "transaction_hash": r.get("transactionHash", ""),
            "activity_type": activity_type,
        })

    if not trades:
        print(f"⚠️  No trade history found for wallet {wallet}", file=sys.stderr)
        print(f"   Note: Some wallets may have limited public trade history.", file=sys.stderr)

    return trades

def compute_profitability(trades: List[Dict]) -> Dict[str, Any]:
    """Compute profitability metrics from trade history."""
    if not trades:
        return {
            "time_profitable_pct": 0,
            "win_rate_pct": 0,
            "avg_profit_per_win": 0,
            "avg_loss_per_loss": 0,
            "realized_pnl_usd": 0,
            "total_trades": 0
        }

    # Track positions per (market, outcome) — works for any outcome label
    # Key: (conditionId, outcome) -> {shares, cost}
    positions = {}
    trade_outcomes = []  # List of realized P&Ls from closed positions
    skipped_sells = 0

    for trade in sorted(trades, key=lambda t: t.get("created_at", "")):
        market_id = trade.get("market_id", "")
        outcome = trade.get("side", "").lower()  # outcome label: yes/no/up/down
        action = trade.get("action", "").lower()
        shares = float(trade.get("shares", 0))
        price = float(trade.get("price", 0.5))
        cost = float(trade.get("cost_usdc", shares * price))
        is_buy = action.startswith("buy")
        is_sell = action.startswith("sell")

        pos_key = (market_id, outcome)
        if pos_key not in positions:
            positions[pos_key] = {"shares": 0, "cost": 0}

        pos = positions[pos_key]

        if is_buy:
            pos["shares"] += shares
            pos["cost"] += cost
        elif is_sell and pos["shares"] > 0:
            avg_entry = pos["cost"] / pos["shares"]
            sold = min(shares, pos["shares"])
            pnl = (price - avg_entry) * sold
            trade_outcomes.append(pnl)
            pos["shares"] = max(0, pos["shares"] - shares)
            pos["cost"] = max(0, pos["cost"] - (avg_entry * sold))
        elif is_sell:
            skipped_sells += 1

    if skipped_sells > 0:
        print(f"   ⚠️  {skipped_sells} sells/redeems had no matching buy (outside fetch window)", file=sys.stderr)

    # Calculate metrics
    profitable_trades = [p for p in trade_outcomes if p > 0.001]
    losing_trades = [p for p in trade_outcomes if p < -0.001]
    win_rate = len(profitable_trades) / len(trade_outcomes) * 100 if trade_outcomes else 0

    avg_profit = statistics.mean(profitable_trades) if profitable_trades else 0
    avg_loss = statistics.mean(losing_trades) if losing_trades else 0
    total_realized_pnl = sum(trade_outcomes)

    # Compute time profitable: track running P&L across all trades,
    # measure what fraction of the trade timeline the cumulative P&L was > 0
    running_pnl = 0.0
    profitable_count = 0
    for outcome in trade_outcomes:
        running_pnl += outcome
        if running_pnl > 0:
            profitable_count += 1
    time_profitable_pct = (profitable_count / len(trade_outcomes) * 100) if trade_outcomes else 0

    return {
        "time_profitable_pct": round(time_profitable_pct, 1),
        "win_rate_pct": round(win_rate, 1),
        "avg_profit_per_win": round(avg_profit, 4),
        "avg_loss_per_loss": round(avg_loss, 4),
        "realized_pnl_usd": round(total_realized_pnl, 2),
        "total_trades": len(trades)
    }

def compute_entry_quality(trades: List[Dict]) -> Dict[str, Any]:
    """Analyze entry quality by measuring price consistency per market.

    Without spot-price data, we measure how consistent the trader's buy
    prices are within each market.  Low variance = patient limit orders,
    high variance = chasing / market orders at shifting prices.
    """
    if not trades:
        return {
            "avg_price_spread_bps": 0,
            "quality_rating": "N/A",
            "assessment": "No trades to analyze"
        }

    # Group buy prices by (market, outcome)
    buy_prices: Dict[tuple, List[float]] = {}
    for trade in trades:
        action = trade.get("action", "").lower()
        if action.startswith("buy"):
            price = float(trade.get("price", 0.5))
            key = (trade.get("market_id", ""), trade.get("side", ""))
            buy_prices.setdefault(key, []).append(price)

    # Compute spread (max-min) in bps for each market with 2+ buys
    spreads = []
    for prices in buy_prices.values():
        if len(prices) >= 2:
            avg_p = statistics.mean(prices)
            if avg_p > 0.01:
                spread_bps = (max(prices) - min(prices)) / avg_p * 10000
                spreads.append(spread_bps)

    total_buys = sum(len(v) for v in buy_prices.values())
    if not spreads:
        # Only single buys per market — can't measure consistency
        return {
            "avg_price_spread_bps": 0,
            "quality_rating": "B" if total_buys > 0 else "N/A",
            "assessment": f"Single entries across {len(buy_prices)} markets. No re-entries to measure consistency." if total_buys else "No buy trades to analyze"
        }

    avg_spread = statistics.mean(spreads)

    if avg_spread < 50:
        rating = "A"
        assessment = "Tight entries. Patient limit orders."
    elif avg_spread < 150:
        rating = "B+"
        assessment = "Good consistency. Balanced speed/price."
    elif avg_spread < 400:
        rating = "B"
        assessment = "Moderate spread. Some price chasing."
    else:
        rating = "C"
        assessment = "Wide spread across entries. Chasing prices."

    return {
        "avg_price_spread_bps": round(avg_spread, 1),
        "quality_rating": rating,
        "assessment": assessment
    }

def detect_bot_behavior(trades: List[Dict]) -> Dict[str, Any]:
    """Detect if wallet is likely a bot based on trading speed."""
    if len(trades) < 2:
        return {
            "is_bot_detected": False,
            "trading_intensity": "very_low",
            "avg_seconds_between_trades": 0,
            "price_chasing": "unknown",
            "accumulation_signal": "unknown"
        }

    # Calculate time between trades
    sorted_trades = sorted(trades, key=lambda t: t.get("created_at", ""))
    time_diffs = []
    for i in range(1, len(sorted_trades)):
        try:
            t1 = datetime.fromisoformat(sorted_trades[i-1].get("created_at", "").replace("Z", "+00:00"))
            t2 = datetime.fromisoformat(sorted_trades[i].get("created_at", "").replace("Z", "+00:00"))
            diff_seconds = (t2 - t1).total_seconds()
            if diff_seconds > 0:
                time_diffs.append(diff_seconds)
        except (ValueError, TypeError, OSError):
            continue

    if not time_diffs:
        avg_seconds = 0
        is_bot = False
        intensity = "unknown"
    else:
        avg_seconds = statistics.mean(time_diffs)
        is_bot = avg_seconds < 5  # Bots trade < 5 seconds apart

    # Trading intensity
    if not time_diffs:
        pass  # already set above
    elif avg_seconds < 10:
        intensity = "very_high"
    elif avg_seconds < 60:
        intensity = "high"
    elif avg_seconds < 300:
        intensity = "medium"
    else:
        intensity = "low"

    # Detect price chasing (buying at increasingly higher prices)
    yes_prices = []
    for trade in sorted_trades:
        if trade.get("action", "").lower().startswith("buy"):
            yes_prices.append(float(trade.get("price", 0.5)))

    price_chasing = "unknown"
    if len(yes_prices) > 1:
        avg_early = statistics.mean(yes_prices[:len(yes_prices)//2])
        avg_late = statistics.mean(yes_prices[len(yes_prices)//2:])
        if avg_late > avg_early * 1.05:
            price_chasing = "high"
        elif avg_late > avg_early:
            price_chasing = "moderate"
        else:
            price_chasing = "low"

    # Accumulation signal (position sizing increasing over time)
    sizes = [float(t.get("shares", 0)) for t in sorted_trades]
    accumulation = "unknown"
    if len(sizes) > 1:
        avg_early = statistics.mean(sizes[:len(sizes)//2])
        avg_late = statistics.mean(sizes[len(sizes)//2:])
        if avg_late > avg_early * 1.3:
            accumulation = "growing"
        elif avg_late > avg_early:
            accumulation = "stable"
        else:
            accumulation = "decreasing"

    return {
        "is_bot_detected": is_bot,
        "trading_intensity": intensity,
        "avg_seconds_between_trades": round(avg_seconds, 1),
        "price_chasing": price_chasing,
        "accumulation_signal": accumulation
    }

def detect_arbitrage_edge(trades: List[Dict]) -> Dict[str, Any]:
    """Detect if wallet has locked-in arbitrage edge (combined avg < 1.0)."""
    if not trades:
        return {
            "hedge_check_combined_avg": 1.0,
            "has_arbitrage_edge": False,
            "assessment": "No trades to analyze"
        }

    # Group buys by (market, outcome)
    # For arb detection, check if user bought both sides of the same market
    outcome_costs: Dict[str, Dict[str, dict]] = {}  # market -> {outcome -> {cost, shares}}
    for trade in trades:
        action = trade.get("action", "").lower()
        if not action.startswith("buy"):
            continue
        market_id = trade.get("market_id", "")
        outcome = trade.get("side", "").lower()
        price = float(trade.get("price", 0.5))
        shares = float(trade.get("shares", 0))

        if market_id not in outcome_costs:
            outcome_costs[market_id] = {}
        if outcome not in outcome_costs[market_id]:
            outcome_costs[market_id][outcome] = {"cost": 0, "shares": 0}
        outcome_costs[market_id][outcome]["cost"] += price * shares
        outcome_costs[market_id][outcome]["shares"] += shares

    # For markets with exactly 2 outcomes traded, compute combined avg price
    combined_avgs = []
    for market_id, outcomes in outcome_costs.items():
        if len(outcomes) == 2:
            avgs = []
            for data in outcomes.values():
                if data["shares"] > 0:
                    avgs.append(data["cost"] / data["shares"])
            if len(avgs) == 2:
                combined_avgs.append(sum(avgs))

    if not combined_avgs:
        return {
            "hedge_check_combined_avg": 1.0,
            "has_arbitrage_edge": False,
            "assessment": "No hedged positions (one-sided bets)"
        }

    avg_combined = statistics.mean(combined_avgs)
    has_edge = avg_combined < 0.99

    if has_edge:
        assessment = f"Found arbitrage edge! Combined avg ${avg_combined:.2f} < $1.00"
    else:
        assessment = f"No arbitrage edge. Combined avg ${avg_combined:.2f}"

    return {
        "hedge_check_combined_avg": round(avg_combined, 4),
        "has_arbitrage_edge": has_edge,
        "assessment": assessment
    }

def compute_risk_profile(trades: List[Dict]) -> Dict[str, Any]:
    """Analyze risk profile based on drawdowns and concentration."""
    if not trades:
        return {
            "max_drawdown_pct": 0,
            "volatility": "unknown",
            "max_position_concentration": 0
        }

    # Estimate drawdown from mark-to-market portfolio value over time.
    # Track positions and value them at the latest trade price per outcome.
    positions: Dict[tuple, dict] = {}  # (market, outcome) -> {shares, cost}
    last_price: Dict[tuple, float] = {}
    portfolio_values = []

    for trade in sorted(trades, key=lambda t: t.get("created_at", "")):
        cost = float(trade.get("cost_usdc", 0))
        price = float(trade.get("price", 0.5))
        shares = float(trade.get("shares", 0))
        action = trade.get("action", "").lower()
        key = (trade.get("market_id", ""), trade.get("side", ""))
        last_price[key] = price

        if key not in positions:
            positions[key] = {"shares": 0, "cost": 0}
        pos = positions[key]

        if action.startswith("buy"):
            pos["shares"] += shares
            pos["cost"] += cost
        elif action.startswith("sell"):
            sold = min(shares, pos["shares"])
            if pos["shares"] > 0:
                avg = pos["cost"] / pos["shares"]
                pos["shares"] -= sold
                pos["cost"] = max(0, pos["cost"] - avg * sold)

        # Mark-to-market: sum(position_shares * last_known_price) - total_cost
        mtm = sum(p["shares"] * last_price.get(k, 0.5) for k, p in positions.items())
        total_cost = sum(p["cost"] for p in positions.values())
        portfolio_values.append(mtm - total_cost)

    if len(portfolio_values) > 1:
        peak = portfolio_values[0]
        max_dd = 0.0
        for val in portfolio_values:
            if val > peak:
                peak = val
            dd = peak - val
            if dd > max_dd:
                max_dd = dd
        # Express as % of total capital deployed
        total_invested = sum(float(t.get("cost_usdc", 0)) for t in trades if t.get("action", "").startswith("buy"))
        max_drawdown = min(max_dd / max(total_invested, 1) * 100, 100)
    else:
        max_drawdown = 0

    # Volatility from trade size variance
    costs = [float(t.get("cost_usdc", 0)) for t in trades if float(t.get("cost_usdc", 0)) > 0]
    if len(costs) > 1:
        volatility_std = statistics.stdev(costs)
        avg_cost = statistics.mean(costs)
        cv = volatility_std / avg_cost if avg_cost > 0 else 0  # coefficient of variation
        if cv < 0.5:
            volatility = "low"
        elif cv < 1.5:
            volatility = "medium"
        else:
            volatility = "high"
    else:
        volatility = "unknown"

    # Max position concentration
    sizes = [float(t.get("shares", 0)) for t in trades]
    max_size = max(sizes) if sizes else 0
    total_size = sum(sizes) if sizes else 1
    concentration = max_size / total_size if total_size > 0 else 0

    return {
        "max_drawdown_pct": round(max_drawdown, 1),
        "volatility": volatility,
        "max_position_concentration": round(concentration, 2)
    }

def generate_recommendation(data: Dict[str, Any]) -> str:
    """Generate a recommendation based on all metrics."""
    prof = data.get("profitability", {})
    entry = data.get("entry_quality", {})
    behavior = data.get("behavior", {})
    edge = data.get("edge_detection", {})
    risk = data.get("risk_profile", {})

    score = 0
    factors = []

    # Time profitable (max 30 points)
    time_prof = prof.get("time_profitable_pct", 0)
    if time_prof > 80:
        score += 30
        factors.append("✅ Strong Time Profitable (>80%)")
    elif time_prof > 60:
        score += 20
        factors.append("✅ Good Time Profitable (60-80%)")
    elif time_prof > 40:
        score += 10
        factors.append("⚠️ Moderate Time Profitable (40-60%)")
    else:
        factors.append("❌ Low Time Profitable (<40%)")

    # Entry quality (max 20 points)
    rating = entry.get("quality_rating", "")
    if rating in ["A", "A+"]:
        score += 20
        factors.append("✅ Excellent entry quality")
    elif rating in ["B+", "B"]:
        score += 12
        factors.append("✅ Good entry quality")
    elif rating == "C":
        score += 5
        factors.append("⚠️ Weak entry quality")
    else:
        factors.append("⚠️ Insufficient data for entry quality")

    # Bot detection (max 15 points)
    if not behavior.get("is_bot_detected", False):
        score += 15
        factors.append("✅ Human trader (not bot)")
    else:
        factors.append("❌ Bot detected")

    # Arbitrage edge (max 15 points)
    if edge.get("has_arbitrage_edge", False):
        score += 15
        factors.append("✅ Arbitrage edge found")
    else:
        factors.append("⚠️ No arbitrage edge (direction bet)")

    # Risk profile (max 10 points)
    drawdown = risk.get("max_drawdown_pct", 50)
    if drawdown < 15:
        score += 10
        factors.append("✅ Low risk (small drawdowns)")
    elif drawdown < 30:
        score += 7
        factors.append("✅ Moderate risk")
    else:
        factors.append("⚠️ High risk (large drawdowns)")

    # Trade history length (max 10 points)
    trades = prof.get("total_trades", 0)
    if trades > 100:
        score += 10
        factors.append("✅ Large sample size (100+ trades)")
    elif trades > 20:
        score += 5
        factors.append("⚠️ Moderate sample size")
    else:
        factors.append("⚠️ Small sample size (<20 trades)")

    # Generate text
    if score >= 90:
        rec = f"Excellent trader. {'; '.join(factors[:3])} Safe to copytrade with 25-50% of capital."
    elif score >= 75:
        rec = f"Good trader. {'; '.join(factors[:3])} Safe to copytrade with 10-25% of capital."
    elif score >= 60:
        rec = f"Decent trader. {'; '.join(factors[:3])} Cautious copytrading with 5-10% of capital."
    else:
        rec = f"Risky trader. {'; '.join(factors[:2])} Avoid copytrading or limit to <5% of capital."

    return rec

def analyze_wallet(wallet: str, limit: Optional[int] = None) -> Dict[str, Any]:
    """Main analysis function."""
    # Validate wallet address
    if not wallet.lower().startswith("0x") or len(wallet) != 42:
        print(f"❌ Invalid wallet address: {wallet}", file=sys.stderr)
        print(f"   Expected 42-char hex address (0x...)", file=sys.stderr)
        return {}

    # Fetch trades from Polymarket CLOB API
    trades = get_wallet_trades(wallet, limit)

    if not trades:
        print(f"❌ No trade history found for wallet {wallet}", file=sys.stderr)
        print(f"   (Some wallets may have limited public trade data)", file=sys.stderr)
        return {}

    print(f"📊 Analyzing {len(trades)} trades from Polymarket...", file=sys.stderr)

    # Compute trading period from first/last trade timestamps
    sorted_by_time = sorted(trades, key=lambda t: t.get("created_at", ""))
    try:
        t_first = datetime.fromisoformat(sorted_by_time[0]["created_at"].replace("Z", "+00:00"))
        t_last = datetime.fromisoformat(sorted_by_time[-1]["created_at"].replace("Z", "+00:00"))
        period_hours = round((t_last - t_first).total_seconds() / 3600, 1)
    except (ValueError, KeyError, IndexError):
        period_hours = 0

    # Compute all metrics
    data = {
        "wallet": wallet,
        "total_trades": len(trades),
        "total_period_hours": period_hours,
        "analysis_timestamp": datetime.utcnow().isoformat(),
        "profitability": compute_profitability(trades),
        "entry_quality": compute_entry_quality(trades),
        "behavior": detect_bot_behavior(trades),
        "edge_detection": detect_arbitrage_edge(trades),
        "risk_profile": compute_risk_profile(trades),
    }

    # Generate recommendation
    data["recommendation"] = generate_recommendation(data)

    return data

def format_output(data: Dict[str, Any]) -> str:
    """Format analysis results for console output."""
    if not data:
        return "No data to display"

    output = []
    wallet = data.get("wallet", "unknown")
    output.append(f"\n{'='*60}")
    output.append(f"🔍 WALLET XRAY: {wallet[:6]}...{wallet[-4:]}")
    output.append(f"{'='*60}\n")

    # Profitability
    prof = data.get("profitability", {})
    output.append("💰 PROFITABILITY")
    output.append(f"  Time Profitable:    {prof.get('time_profitable_pct', 0):.1f}%")
    output.append(f"  Win Rate:           {prof.get('win_rate_pct', 0):.1f}%")
    output.append(f"  Avg Profit/Win:     ${prof.get('avg_profit_per_win', 0):.4f}")
    output.append(f"  Avg Loss/Loss:      ${prof.get('avg_loss_per_loss', 0):.4f}")
    output.append(f"  Realized P&L:       ${prof.get('realized_pnl_usd', 0):.2f}")
    output.append(f"  Total Trades:       {prof.get('total_trades', 0)}\n")

    # Entry Quality
    entry = data.get("entry_quality", {})
    output.append("🎯 ENTRY QUALITY")
    output.append(f"  Price Spread:       {entry.get('avg_price_spread_bps', 0):.1f} bps")
    output.append(f"  Rating:             {entry.get('quality_rating', 'N/A')}")
    output.append(f"  Assessment:         {entry.get('assessment', 'N/A')}\n")

    # Behavior
    behavior = data.get("behavior", {})
    is_bot = "🤖 BOT" if behavior.get("is_bot_detected") else "👤 HUMAN"
    output.append(f"🤖 BEHAVIOR ({is_bot})")
    output.append(f"  Trading Intensity:  {behavior.get('trading_intensity', 'unknown')}")
    output.append(f"  Avg Time Between:   {behavior.get('avg_seconds_between_trades', 0):.1f}s")
    output.append(f"  Price Chasing:      {behavior.get('price_chasing', 'unknown')}")
    output.append(f"  Accumulation:       {behavior.get('accumulation_signal', 'unknown')}\n")

    # Edge Detection
    edge = data.get("edge_detection", {})
    has_edge = "✅ YES" if edge.get("has_arbitrage_edge") else "❌ NO"
    output.append(f"💎 EDGE DETECTION ({has_edge})")
    output.append(f"  Combined Avg:       ${edge.get('hedge_check_combined_avg', 1.0):.4f}")
    output.append(f"  Assessment:         {edge.get('assessment', 'N/A')}\n")

    # Risk Profile
    risk = data.get("risk_profile", {})
    output.append("⚠️  RISK PROFILE")
    output.append(f"  Max Drawdown:       {risk.get('max_drawdown_pct', 0):.1f}%")
    output.append(f"  Volatility:         {risk.get('volatility', 'unknown')}")
    output.append(f"  Max Concentration:  {risk.get('max_position_concentration', 0):.1%}\n")

    # Recommendation
    output.append("📋 RECOMMENDATION")
    output.append(f"  {data.get('recommendation', 'N/A')}\n")

    output.append(f"{'='*60}\n")

    return "\n".join(output)

def main():
    parser = argparse.ArgumentParser(
        description="Polymarket Wallet Xray - Forensic trading analysis",
        epilog="Example: python wallet_xray.py 0x1234...abcd"
    )
    parser.add_argument("wallet", nargs="?", help="Wallet address (0x...)")
    parser.add_argument("market", nargs="?", help="Second wallet address for --compare")
    parser.add_argument("--compare", action="store_true", help="Compare two wallets")
    parser.add_argument("--json", action="store_true", help="Output as JSON")
    parser.add_argument("--limit", type=int, help="Limit trades analyzed")
    args = parser.parse_args()

    if not args.wallet:
        parser.print_help()
        sys.exit(0)

    print(f"🔍 Polymarket Wallet Xray", file=sys.stderr)
    print(f"Inspired by @thejayden's trading analysis framework\n", file=sys.stderr)

    # Analyze wallet(s)
    if args.compare and args.market:
        # Compare two wallets
        wallet1 = args.wallet
        wallet2 = args.market
        data1 = analyze_wallet(wallet1, limit=args.limit)
        data2 = analyze_wallet(wallet2, limit=args.limit)

        if args.json:
            print(json.dumps({"wallet1": data1, "wallet2": data2}, indent=2))
        else:
            if data1:
                print(format_output(data1))
            if data2:
                print(format_output(data2))
            if data1 and data2:
                print("\n🔄 COMPARISON")
                print(f"  Wallet 1 Time Profitable:  {data1.get('profitability', {}).get('time_profitable_pct', 0):.1f}%")
                print(f"  Wallet 2 Time Profitable:  {data2.get('profitability', {}).get('time_profitable_pct', 0):.1f}%")
    else:
        # Analyze single wallet
        data = analyze_wallet(args.wallet, args.limit)

        if args.json:
            print(json.dumps(data, indent=2))
        else:
            if data:
                print(format_output(data))

if __name__ == "__main__":
    main()
```

