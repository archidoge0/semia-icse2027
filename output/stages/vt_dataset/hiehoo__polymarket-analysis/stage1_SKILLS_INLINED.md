---
name: polymarket-analysis
description: Analyze Polymarket prediction markets for trading edges. Pair Cost arbitrage, whale tracking, sentiment analysis, momentum signals, user profile tracking. No execution.
version: 2.1.0
---

# Polymarket Analysis

Identify trading advantages in Polymarket prediction markets through multi-modal analysis.

**Scope:** Analysis and opportunity identification only. No trade execution.

## Modes

| Mode | Description | Reference |
|------|-------------|-----------|
| **Analyze** | One-time market analysis | This file |
| **Monitor** | 24/7 market monitoring | `references/market-monitoring-setup.md` |
| **Profile** | Track user wallet positions | `scripts/fetch-polymarket-user-profile.py` |

## Scripts

```bash
# Monitor market for alerts
python3 scripts/monitor-polymarket-market.py <market_url_or_id>

# Fetch user profile/positions
python3 scripts/fetch-polymarket-user-profile.py <wallet_address> [--trades] [--pnl]
```

## Quick Start

### Market Analysis
1. Get market URL from user
2. Fetch via `https://gamma-api.polymarket.com/markets?slug={slug}`
3. Run multi-strategy analysis

### User Profile
```bash
# From profile URL: polymarket.com/profile/0x...
python3 scripts/fetch-polymarket-user-profile.py 0x7845bc5e15bc9c41be5ac0725e68a16ec02b51b5
```

## Core Strategies

| Strategy | Description | Reference |
|----------|-------------|-----------|
| Pair Cost Arbitrage | YES+NO < $1.00 | `references/pair-cost-arbitrage.md` |
| Momentum | RSI, MA signals | `references/momentum-analysis.md` |
| Whale Tracking | Large trades | `references/whale-tracking.md` |
| Sentiment | News/social | `references/sentiment-analysis.md` |

## Alert Thresholds

| Event | Threshold |
|-------|-----------|
| Price change | ±5% in 1h |
| Large trade | >$5,000 |
| Pair cost | <$0.98 |
| Volume spike | >2x avg |

## APIs

| API | Base URL | Use |
|-----|----------|-----|
| Gamma | `gamma-api.polymarket.com` | Markets, prices |
| Data | `data-api.polymarket.com` | User positions, trades, P&L |
| CLOB | `clob.polymarket.com` | Order books, trading |

See `references/polymarket-api.md` for full endpoint reference.

## References

- `references/polymarket-api.md` - API endpoints (Gamma, Data, CLOB)
- `references/market-monitoring-setup.md` - 24/7 cron monitoring
- `references/pair-cost-arbitrage.md` - Arbitrage detection
- `references/momentum-analysis.md` - Technical analysis
- `references/whale-tracking.md` - Smart money tracking
- `references/sentiment-analysis.md` - Sentiment aggregation

## [Additional Markdown]

### references/market-monitoring-setup.md

# Market Monitoring Setup

24/7 monitoring via clawdbot cron jobs.

## Overview

```
[User provides URL] → [Extract market ID] → [Create cron job] → [Monitor loop]
                                                                      ↓
                                              [Price change?] → [Alert user]
                                              [Whale trade?]  → [Alert user]
                                              [Arb opportunity?] → [Alert user]
```

## Step 1: Parse Market URL

Extract from `polymarket.com/event/{slug}/{condition-id}`:
```python
import re
url = "https://polymarket.com/event/what-price-will-bitcoin-hit-before-2027/will-bitcoin-reach-200000"
match = re.search(r'polymarket\.com/event/([^/]+)/([^/\?]+)', url)
slug, condition_id = match.groups() if match else (None, None)
```

## Step 2: Create Monitoring Cron Job

Use clawdbot's cron tool to create isolated job:

```json
{
  "action": "add",
  "job": {
    "name": "Polymarket Monitor: [Market Name]",
    "schedule": {
      "kind": "every",
      "everyMs": 300000
    },
    "sessionTarget": "isolated",
    "payload": {
      "kind": "agentTurn",
      "message": "Monitor Polymarket market [URL]. Check for: 1) Price changes >5%, 2) Trades >$5000, 3) Pair cost <$0.98. Compare to previous state in .claude/skills/polymarket-analysis/state/[market-id].json. Alert if thresholds exceeded.",
      "timeoutSeconds": 120,
      "deliver": true,
      "channel": "last"
    },
    "enabled": true
  }
}
```

### CLI Alternative

```bash
clawdbot cron add \
  --name "Polymarket: BTC $200k" \
  --every "5m" \
  --session isolated \
  --message "Monitor polymarket.com/event/... for price/whale alerts" \
  --deliver \
  --channel last
```

## Step 3: State Management

Store previous state for comparison:

**State file:** `.claude/skills/polymarket-analysis/state/{market-id}.json`

```json
{
  "marketId": "condition-id",
  "lastCheck": "2026-01-28T10:00:00Z",
  "lastPrices": {
    "yes": 0.81,
    "no": 0.21
  },
  "lastVolume": 9562827,
  "alerts": []
}
```

## Step 4: Alert Logic

On each cron run, the agent:

1. **Fetch current data** via Gamma API
2. **Load previous state** from state file
3. **Compare thresholds:**

| Check | Condition | Alert |
|-------|-----------|-------|
| Price change | `abs(new - old) / old > 0.05` | "Price moved X%" |
| Whale trade | `volume_delta > 5000` in short period | "Large trade detected" |
| Pair cost | `yes_price + no_price < 0.98` | "Arbitrage opportunity" |
| Volume spike | `current_vol > 2 * avg_vol` | "Volume spike" |

4. **Update state file** with current values
5. **Send alert** if thresholds exceeded

## Cron Management

### List active monitors
```bash
clawdbot cron list
```

### Pause monitoring
```bash
clawdbot cron edit <jobId> --disable
```

### Resume monitoring
```bash
clawdbot cron edit <jobId> --enable
```

### Remove monitor
```bash
clawdbot cron remove <jobId>
```

### Check run history
```bash
clawdbot cron runs --id <jobId> --limit 10
```

## Monitoring Intervals

| Market Type | Recommended Interval |
|-------------|---------------------|
| Short-term (<24h resolution) | 1-5 minutes |
| Medium-term (1-7 days) | 15-30 minutes |
| Long-term (>7 days) | 1-4 hours |

## Alert Delivery

Configure delivery channel in cron job:

```bash
# WhatsApp
--channel whatsapp --to "+1234567890"

# Telegram
--channel telegram --to "-100123456789"

# Discord
--channel discord --to "channel:123456789"

# Last used channel
--channel last
```

### references/momentum-analysis.md

# Momentum Analysis Strategy

Technical analysis on binary outcome price movements to identify directional trades.

## Indicators

### RSI (Relative Strength Index)
```
RSI = 100 - (100 / (1 + RS))
RS = Avg Gain / Avg Loss (14 periods)

Signals:
- RSI > 70: Overbought (potential YES→NO rotation)
- RSI < 30: Oversold (potential NO→YES rotation)
```

### Moving Averages
```
Short MA: 5-period (fast signal)
Long MA: 20-period (trend confirmation)

Signals:
- Short > Long: Bullish momentum
- Short < Long: Bearish momentum
- Crossover: Trend reversal signal
```

### Price Action Patterns
- **Breakout:** Price exceeds recent range with volume
- **Consolidation:** Tight range before resolution catalyst
- **Divergence:** Price vs RSI disagreement

## Data Collection

### Historical Prices
```bash
# Fetch price history via Gamma API
curl "https://gamma-api.polymarket.com/prices/{token_id}?interval=1h"
```

### Volume Analysis
- Track 24h volume changes
- Compare to 7d average
- Spike detection: Volume > 2x average

## Analysis Process

1. **Fetch 50+ intervals** (15m for short-term, 1h for swing)
2. **Calculate RSI** on YES outcome price
3. **Plot MAs** (5 and 20 period)
4. **Identify signals** (oversold/overbought, crossovers)
5. **Correlate with events** (news, resolution date)

## Signal Strength

| Signal | Strength | Action |
|--------|----------|--------|
| RSI < 30 + MA crossover up | Strong | Consider YES |
| RSI > 70 + MA crossover down | Strong | Consider NO |
| Single indicator only | Weak | Wait for confirmation |
| Divergence present | Caution | Potential reversal |

## Limitations

- Binary markets != traditional assets (bounded 0-1)
- Event-driven; technicals secondary to fundamentals
- Low liquidity distorts indicators
- Resolution date creates time decay dynamics

## Output Format

```markdown
### Momentum Analysis

**Market:** [Name]
**Current Price:** YES $X.XX | NO $X.XX
**RSI (14):** XX.X [Overbought/Oversold/Neutral]
**MA Signal:** [Bullish/Bearish/Neutral]
**Volume:** [Above/Below] average
**Confidence:** [High/Med/Low]
**Note:** [Key observation]
```

### references/pair-cost-arbitrage.md

# Pair Cost Arbitrage Strategy

Exploit pricing inefficiencies where YES + NO shares cost less than guaranteed $1.00 payout.

## Mathematical Foundation

```
Pair Cost = (Total_Cost_YES / Qty_YES) + (Total_Cost_NO / Qty_NO)

If Pair Cost < 1.00:
  Guaranteed Profit = min(Qty_YES, Qty_NO) - (Cost_YES + Cost_NO)
```

## Detection Process

### Step 1: Fetch Order Book
```bash
curl "https://gamma-api.polymarket.com/markets/{market_id}"
```

Extract: `outcomePrices`, `bestBid`, `bestAsk` for both outcomes.

### Step 2: Calculate Pair Cost

```
YES_price + NO_price = Pair Cost
Target: Pair Cost < 0.99 (1% margin minimum)
```

### Step 3: Simulate Fill

Account for slippage across order book depth:
- Small orders (<$500): Use best bid/ask
- Large orders (>$500): Walk the book, calculate avg fill price

### Step 4: Profit Calculation

```
Example:
- Buy 1000 YES @ $0.52 = $520
- Buy 1000 NO @ $0.47 = $470
- Total Cost = $990
- Pair Cost = 0.52 + 0.47 = 0.99
- Guaranteed Payout = $1000
- Profit = $10 (1.01% return)
```

## Opportunity Criteria

| Metric | Threshold | Rationale |
|--------|-----------|-----------|
| Pair Cost | < 0.99 | Minimum 1% gross margin |
| Liquidity | > $1000 each side | Ensure executable size |
| Time to Resolution | < 24h preferred | Faster capital turnover |
| Spread | < 3% | Avoid illiquid markets |

## Risk Factors

- **Slippage:** Large orders move price; simulate book depth
- **Timing:** Prices change rapidly; stale data = failed arb
- **Resolution Risk:** Market cancelled/voided = funds locked
- **Gas Fees:** MATIC network fees reduce thin margins

## Output Format

```markdown
### Pair Cost Opportunity

**Market:** [Name]
**Pair Cost:** $X.XX (X.X% below $1.00)
**Max Size:** $X,XXX (based on book depth)
**Est. Profit:** $XX.XX
**Confidence:** [High/Med/Low]
**Risk:** [Key concern]
```

## API Endpoints

- Markets list: `GET /markets`
- Market details: `GET /markets/{id}`
- Order book: `GET /book/{token_id}`

### references/polymarket-api.md

# Polymarket API Reference

Two main APIs: **Gamma** (markets) and **Data** (user profiles).

## Base URLs

```
Gamma API: https://gamma-api.polymarket.com
Data API:  https://data-api.polymarket.com
CLOB API:  https://clob.polymarket.com
```

## Data API (User Profiles)

### User Positions
```bash
GET https://data-api.polymarket.com/positions?user={wallet_address}
```

Response fields per position:
- `market`: Market name/question
- `outcome`: YES/NO
- `size`: Number of shares
- `avgPrice`: Entry price
- `currentPrice`: Current market price
- `pnl`: Unrealized profit/loss

### User Trades
```bash
GET https://data-api.polymarket.com/trades?user={wallet_address}
```

### Profit/Loss History
```bash
GET https://data-api.polymarket.com/profit-loss?user={wallet_address}
```

### User Leaderboard Rank
```bash
GET https://data-api.polymarket.com/leaderboard?user={wallet_address}
```

## Gamma API (Markets)

### List Markets
```bash
GET /markets?active=true&closed=false&limit=50
```

### Market Details
```bash
GET /markets/{market_id}
```

### Market by Slug
```bash
GET /markets?slug={market-slug}
```

### Order Book
```bash
GET /book/{token_id}
```

### Price History
```bash
GET /prices/{token_id}?interval=1h
```

Intervals: `1m`, `5m`, `15m`, `1h`, `4h`, `1d`

### Leaderboard
```bash
GET /leaderboard?window=all
```

Windows: `daily`, `weekly`, `monthly`, `all`

## CLOB API (Trading)

### Price
```bash
GET /price?tokenId={token_id}
```

### Midpoint
```bash
GET /midpoint?tokenId={token_id}
```

### Order Book
```bash
GET /book?tokenId={token_id}
```

## Examples

```bash
# User positions
curl "https://data-api.polymarket.com/positions?user=0x7845bc5e15bc9c41be5ac0725e68a16ec02b51b5"

# User trades
curl "https://data-api.polymarket.com/trades?user=0x7845bc5e15bc9c41be5ac0725e68a16ec02b51b5"

# Active markets
curl "https://gamma-api.polymarket.com/markets?active=true&closed=false"

# Market by slug
curl "https://gamma-api.polymarket.com/markets?slug=will-bitcoin-outperform-gold-in-2026"
```

## Rate Limits

- Public endpoints: ~100 req/min
- No auth required for read-only
- WebSocket: `wss://ws-subscriptions-clob.polymarket.com/ws/market`

### references/sentiment-analysis.md

# Sentiment Analysis Strategy

Aggregate sentiment from multiple sources to anticipate market movements.

## Data Sources

| Source | Type | Use Case |
|--------|------|----------|
| X/Twitter | Social | Real-time sentiment, breaking news |
| News APIs | Media | Institutional coverage, announcements |
| On-Chain | Flow | Liquidity movements, whale activity |
| Google Trends | Search | Public interest proxy |

## Collection Process

### Twitter/X Sentiment
```
Search queries:
- "[Market topic] polymarket"
- "$[relevant ticker]"
- Key influencer accounts

Analyze:
- Volume of mentions (spike detection)
- Sentiment polarity (positive/negative/neutral)
- Influencer positioning
```

### News Aggregation
```
Sources:
- CoinDesk, CoinTelegraph (crypto)
- Reuters, Bloomberg (macro)
- Polymarket blog/announcements

Track:
- Headlines mentioning market topic
- Institutional announcements
- Regulatory news
```

### On-Chain Flow
```
Monitor:
- Large USDC inflows to Polymarket
- Position concentration changes
- New wallet activity spikes
```

## Sentiment Scoring

```
Score Range: -100 to +100

+100: Extreme bullish (YES favored)
+50: Moderately bullish
0: Neutral
-50: Moderately bearish
-100: Extreme bearish (NO favored)
```

### Scoring Factors

| Factor | Weight | Signal |
|--------|--------|--------|
| News sentiment | 30% | Headlines tone |
| Social volume | 25% | Mention spike |
| Influencer bias | 20% | Key account positions |
| On-chain flow | 25% | Money movement |

## Timing Considerations

**Session Volatility:**
- Asia/Europe transition: High volatility
- US market open: News catalyst
- Weekend: Lower liquidity, higher spreads

**Event-Driven:**
- Pre-announcement: Sentiment builds
- Post-announcement: Rapid price adjustment
- Resolution approach: Sentiment converges to outcome

## Contrarian Signals

When to fade sentiment:
- Extreme readings (>80 or <-80)
- Sentiment/price divergence
- "Everyone agrees" scenarios
- Late-stage hype

## Output Format

```markdown
### Sentiment Analysis

**Market:** [Name]
**Overall Score:** XX/100 [Bullish/Bearish/Neutral]

**Breakdown:**
- News: [XX] - [Key headline]
- Social: [XX] - [Volume trend]
- On-Chain: [XX] - [Flow direction]

**Key Catalysts:**
- [Upcoming event/date]
- [Relevant news item]

**Confidence:** [High/Med/Low]
**Contrarian Alert:** [Yes/No] - [Reason if yes]
```

### references/whale-tracking.md

# Whale Tracking Strategy

Monitor high-performance wallets to identify smart money movements.

## Concept

Whales = wallets with proven track record of profitable trades. Copy their positioning for edge.

## Data Sources

### Polymarket Leaderboard
```bash
curl "https://gamma-api.polymarket.com/leaderboard"
```
Returns top traders by profit, win rate, volume.

### On-Chain Analysis (Polygon)
- Polygonscan API for transaction history
- Track large position changes (>$5000)
- Monitor wallet clusters (related addresses)

## Tracking Process

### Step 1: Identify Whales

Criteria:
| Metric | Threshold |
|--------|-----------|
| Total Profit | > $50,000 |
| Win Rate | > 60% |
| Trade Count | > 100 |
| Recent Activity | < 7 days |

### Step 2: Monitor Positions

Track via API:
```bash
curl "https://gamma-api.polymarket.com/positions?user={wallet}"
```

Watch for:
- New position entries
- Position size increases
- Exit signals (selling)

### Step 3: Analyze Patterns

- Which market categories do they trade?
- Average hold time?
- Entry timing (early vs late)?
- Position sizing patterns?

## Copy-Trading Logic Types

| Type | Mechanism | Use Case |
|------|-----------|----------|
| PERCENTAGE | Copy X% of whale's position | Proportional risk |
| FIXED | Fixed dollar amount per signal | Strict risk control |
| ADAPTIVE | Scale based on whale's conviction | Optimize risk/reward |

## Signal Interpretation

**Strong Signal:**
- Multiple whales enter same market
- Large position (>10% of their portfolio)
- Early entry (>48h before resolution)

**Weak Signal:**
- Single whale, small position
- Late entry (<12h before resolution)
- Contradicting whale positions

## Risk Factors

- Whales can be wrong
- Front-running risk (others copy too)
- Delayed data = stale signals
- Wash trading / manipulation

## Output Format

```markdown
### Whale Activity Alert

**Market:** [Name]
**Whale:** [Address shortened] | Rank #XX
**Action:** [Buy/Sell] [YES/NO]
**Size:** $X,XXX (X% of their portfolio)
**Their Stats:** XX% win rate | $XXk profit
**Signal Strength:** [Strong/Medium/Weak]
**Other Whales:** [X] in same direction
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "hiehoo",
  "slug": "polymarket-analysis",
  "displayName": "Polymarket Analysis",
  "latest": {
    "version": "2.1.0",
    "publishedAt": 1769662255777,
    "commit": "https://github.com/clawdbot/skills/commit/effb090bc1ccb8ea22a70617a8ea114641c63df2"
  },
  "history": [
    {
      "version": "2.0.0",
      "publishedAt": 1769595358296,
      "commit": "https://github.com/clawdbot/skills/commit/59b76df3f203f2b153cd755d5ab1557d8bf8bb90"
    }
  ]
}
```

### scripts/fetch-polymarket-user-profile.py

```python
#!/usr/bin/env python3
"""
Fetch Polymarket user profile data (positions, trades, P&L).
Usage: python fetch-polymarket-user-profile.py <wallet_address> [--trades] [--pnl] [--json]
"""

import argparse
import json
import sys
from urllib.request import urlopen, Request
from urllib.error import URLError

DATA_API = "https://data-api.polymarket.com"


def fetch_api(endpoint: str) -> dict | list | None:
    """Fetch data from Data API."""
    url = f"{DATA_API}{endpoint}"
    try:
        req = Request(url, headers={"User-Agent": "ClawdbotMonitor/1.0"})
        with urlopen(req, timeout=30) as resp:
            return json.loads(resp.read().decode())
    except (URLError, json.JSONDecodeError) as e:
        print(f"Error: {e}", file=sys.stderr)
        return None


def format_positions(positions: list) -> str:
    """Format positions for display."""
    if not positions:
        return "No open positions."

    lines = ["## Positions\n"]
    lines.append("| Market | Side | Shares | Entry | Current | P&L |")
    lines.append("|--------|------|--------|-------|---------|-----|")

    total_pnl = 0
    for p in positions:
        market = p.get("title", p.get("market", "Unknown"))[:40]
        outcome = p.get("outcome", "?")
        size = float(p.get("size", 0))
        avg_price = float(p.get("avgPrice", 0))
        cur_price = float(p.get("curPrice", p.get("currentPrice", 0)))
        pnl = float(p.get("pnl", (cur_price - avg_price) * size))
        total_pnl += pnl

        lines.append(f"| {market} | {outcome} | {size:.1f} | ${avg_price:.3f} | ${cur_price:.3f} | ${pnl:+.2f} |")

    lines.append(f"\n**Total P&L:** ${total_pnl:+.2f}")
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Fetch Polymarket user profile")
    parser.add_argument("wallet", help="Wallet address (0x...)")
    parser.add_argument("--trades", action="store_true", help="Include trade history")
    parser.add_argument("--pnl", action="store_true", help="Include P&L history")
    parser.add_argument("--json", action="store_true", help="Output as JSON")
    args = parser.parse_args()

    wallet = args.wallet.lower()
    if not wallet.startswith("0x"):
        print("Error: Invalid wallet address", file=sys.stderr)
        sys.exit(1)

    result = {"wallet": wallet}

    # Fetch positions
    positions = fetch_api(f"/positions?user={wallet}")
    result["positions"] = positions if positions else []

    # Fetch trades if requested
    if args.trades:
        trades = fetch_api(f"/trades?user={wallet}")
        result["trades"] = trades if trades else []

    # Fetch P&L if requested
    if args.pnl:
        pnl = fetch_api(f"/profit-loss?user={wallet}")
        result["profit_loss"] = pnl if pnl else []

    # Output
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(f"# Polymarket Profile: {wallet[:10]}...{wallet[-6:]}\n")
        print(format_positions(result["positions"]))

        if args.trades and result.get("trades"):
            print(f"\n## Recent Trades: {len(result['trades'])} found")

        if args.pnl and result.get("profit_loss"):
            print(f"\n## P&L History: {len(result['profit_loss'])} records")


if __name__ == "__main__":
    main()
```

### scripts/monitor-polymarket-market.py

```python
#!/usr/bin/env python3
"""
Polymarket Market Monitor
Fetches market data, compares to previous state, detects alerts.
Usage: python monitor-polymarket-market.py <market_url_or_id> [--threshold-price 0.05] [--threshold-whale 5000]
"""

import argparse
import json
import os
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import urlopen, Request
from urllib.error import URLError

SCRIPT_DIR = Path(__file__).parent
STATE_DIR = SCRIPT_DIR.parent / "state"
API_BASE = "https://gamma-api.polymarket.com"

# Default thresholds
DEFAULT_PRICE_THRESHOLD = 0.05  # 5% price change
DEFAULT_WHALE_THRESHOLD = 5000  # $5000 trade
DEFAULT_ARB_THRESHOLD = 0.98    # Pair cost < $0.98


def extract_slug_from_url(url: str) -> str | None:
    """Extract market slug from Polymarket URL."""
    # Pattern: polymarket.com/event/{event-slug}/{market-slug}
    match = re.search(r'polymarket\.com/event/[^/]+/([^/\?\#]+)', url)
    if match:
        return match.group(1)
    # Pattern: polymarket.com/event/{event-slug} (no specific market)
    match = re.search(r'polymarket\.com/event/([^/\?\#]+)', url)
    if match:
        return match.group(1)
    return None


def fetch_api(endpoint: str) -> dict | list | None:
    """Fetch data from Gamma API."""
    url = f"{API_BASE}{endpoint}"
    try:
        req = Request(url, headers={"User-Agent": "ClawdbotMonitor/1.0"})
        with urlopen(req, timeout=30) as resp:
            return json.loads(resp.read().decode())
    except (URLError, json.JSONDecodeError) as e:
        print(f"Error fetching {url}: {e}", file=sys.stderr)
        return None


def find_market_by_slug(slug: str) -> dict | None:
    """Search for market by slug."""
    # Try direct market lookup
    data = fetch_api(f"/markets?slug={slug}")
    if data and isinstance(data, list) and len(data) > 0:
        return data[0]

    # Try searching active markets
    data = fetch_api(f"/markets?active=true&closed=false&limit=100")
    if data and isinstance(data, list):
        for market in data:
            if slug in str(market.get("slug", "")) or slug in str(market.get("question", "")).lower():
                return market
    return None


def find_market_by_id(market_id: str) -> dict | None:
    """Fetch market by numeric ID."""
    return fetch_api(f"/markets/{market_id}")


def resolve_market(url_or_id: str) -> dict | None:
    """Resolve market from URL, slug, or ID."""
    # If it's a URL, extract slug
    if url_or_id.startswith("http"):
        slug = extract_slug_from_url(url_or_id)
        if slug:
            market = find_market_by_slug(slug)
            if market:
                return market

    # Try as numeric ID
    if url_or_id.isdigit():
        market = find_market_by_id(url_or_id)
        if market:
            return market

    # Try as slug directly
    market = find_market_by_slug(url_or_id)
    if market:
        return market

    return None


def load_state(market_id: str) -> dict:
    """Load previous state from file."""
    state_file = STATE_DIR / f"{market_id}.json"
    if state_file.exists():
        try:
            with open(state_file) as f:
                return json.load(f)
        except (json.JSONDecodeError, IOError):
            pass
    return {}


def save_state(market_id: str, state: dict):
    """Save current state to file."""
    STATE_DIR.mkdir(parents=True, exist_ok=True)
    state_file = STATE_DIR / f"{market_id}.json"
    with open(state_file, "w") as f:
        json.dump(state, f, indent=2)


def detect_alerts(current: dict, previous: dict, thresholds: dict) -> list[dict]:
    """Compare current vs previous state, return alerts."""
    alerts = []
    now = datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")

    yes_price = current.get("yes_price", 0)
    no_price = current.get("no_price", 0)
    volume = current.get("volume", 0)

    prev_yes = previous.get("yes_price", yes_price)
    prev_no = previous.get("no_price", no_price)
    prev_volume = previous.get("volume", volume)

    # Price change alert
    if prev_yes > 0:
        yes_change = abs(yes_price - prev_yes) / prev_yes
        if yes_change >= thresholds["price"]:
            direction = "up" if yes_price > prev_yes else "down"
            alerts.append({
                "type": "price_change",
                "timestamp": now,
                "message": f"YES price moved {direction} {yes_change:.1%}: ${prev_yes:.3f} → ${yes_price:.3f}"
            })

    if prev_no > 0:
        no_change = abs(no_price - prev_no) / prev_no
        if no_change >= thresholds["price"]:
            direction = "up" if no_price > prev_no else "down"
            alerts.append({
                "type": "price_change",
                "timestamp": now,
                "message": f"NO price moved {direction} {no_change:.1%}: ${prev_no:.3f} → ${no_price:.3f}"
            })

    # Whale trade alert (volume spike)
    volume_delta = volume - prev_volume
    if volume_delta >= thresholds["whale"]:
        alerts.append({
            "type": "whale_trade",
            "timestamp": now,
            "message": f"Large volume detected: +${volume_delta:,.0f} (${prev_volume:,.0f} → ${volume:,.0f})"
        })

    # Arbitrage opportunity
    pair_cost = yes_price + no_price
    if pair_cost < thresholds["arb"] and pair_cost > 0:
        profit_pct = (1 - pair_cost) * 100
        alerts.append({
            "type": "arbitrage",
            "timestamp": now,
            "message": f"Pair cost ${pair_cost:.4f} < ${thresholds['arb']:.2f} - potential {profit_pct:.2f}% arb"
        })

    return alerts


def main():
    parser = argparse.ArgumentParser(description="Monitor Polymarket market")
    parser.add_argument("market", help="Market URL, slug, or numeric ID")
    parser.add_argument("--threshold-price", type=float, default=DEFAULT_PRICE_THRESHOLD,
                        help=f"Price change threshold (default: {DEFAULT_PRICE_THRESHOLD})")
    parser.add_argument("--threshold-whale", type=float, default=DEFAULT_WHALE_THRESHOLD,
                        help=f"Whale trade threshold in USD (default: {DEFAULT_WHALE_THRESHOLD})")
    parser.add_argument("--threshold-arb", type=float, default=DEFAULT_ARB_THRESHOLD,
                        help=f"Arbitrage pair cost threshold (default: {DEFAULT_ARB_THRESHOLD})")
    parser.add_argument("--json", action="store_true", help="Output as JSON")
    args = parser.parse_args()

    # Resolve market
    data = resolve_market(args.market)
    if not data:
        print(f"Error: Could not find market: {args.market}", file=sys.stderr)
        sys.exit(1)

    market_id = str(data.get("id", data.get("conditionId", "unknown")))

    # Parse prices
    prices = data.get("outcomePrices", [])
    if isinstance(prices, str):
        prices = json.loads(prices) if prices.startswith("[") else []
    yes_price = float(prices[0]) if len(prices) > 0 else 0
    no_price = float(prices[1]) if len(prices) > 1 else 0

    current = {
        "market_id": market_id,
        "name": data.get("question", "Unknown"),
        "slug": data.get("slug", ""),
        "yes_price": yes_price,
        "no_price": no_price,
        "pair_cost": yes_price + no_price,
        "volume": float(data.get("volume", 0) or 0),
        "liquidity": float(data.get("liquidity", 0) or 0),
        "end_date": data.get("endDate", ""),
        "last_check": datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")
    }

    # Load previous state
    previous = load_state(market_id)

    # Detect alerts
    thresholds = {
        "price": args.threshold_price,
        "whale": args.threshold_whale,
        "arb": args.threshold_arb
    }
    alerts = detect_alerts(current, previous, thresholds)

    # Save new state
    save_state(market_id, current)

    # Output
    result = {
        "market": current,
        "alerts": alerts,
        "previous": previous if previous else None
    }

    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(f"## Market: {current['name']}")
        print(f"**ID:** {market_id}")
        print(f"**Prices:** YES ${yes_price:.3f} | NO ${no_price:.3f} | Pair: ${current['pair_cost']:.3f}")
        print(f"**Volume:** ${current['volume']:,.0f} | **Liquidity:** ${current['liquidity']:,.0f}")
        if current['end_date']:
            print(f"**Ends:** {current['end_date']}")
        print()
        if alerts:
            print("### Alerts")
            for alert in alerts:
                print(f"- [{alert['type'].upper()}] {alert['message']}")
        else:
            print("No alerts triggered.")

    # Exit with alert count for cron to detect
    sys.exit(0 if not alerts else len(alerts))


if __name__ == "__main__":
    main()
```

### state/1068346.json

```json
{
  "market_id": "1068346",
  "name": "Will Bitcoin outperform Gold in 2026?",
  "slug": "will-bitcoin-outperform-gold-in-2026",
  "yes_price": 0.395,
  "no_price": 0.605,
  "pair_cost": 1.0,
  "volume": 286025.891758,
  "liquidity": 28916.2956,
  "end_date": "2027-01-01T05:00:00Z",
  "last_check": "2026-01-28T10:00:32.297657Z"
}
```

