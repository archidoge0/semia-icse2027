---
name: kalshi
description: Read-only Kalshi prediction market integration. Use for viewing markets, checking portfolio positions, analyzing prediction opportunities, and finding high-payoff/high-certainty trades. Triggers on Kalshi, prediction markets, event contracts, or trading recommendations.
---

# Kalshi Prediction Markets

Read-only integration with Kalshi's prediction market API.

## Capabilities

- **Browse markets**: List active events and markets by category
- **Market analysis**: Get prices, volumes, orderbook depth
- **Portfolio view**: Check positions and P&L (requires API key)
- **Trade recommendations**: Find high-certainty, high-payoff opportunities

## Setup

Install dependencies:
```bash
pip install requests cryptography
```

For portfolio access (RSA key signing required):

1. Go to [kalshi.com/account/profile](https://kalshi.com/account/profile)
2. Create new API key → save the **Key ID** and download the **private key**
3. Store credentials:

```bash
mkdir -p ~/.kalshi
mv ~/Downloads/your-key-file.txt ~/.kalshi/private_key.pem
chmod 600 ~/.kalshi/private_key.pem
```

4. Create `~/.kalshi/credentials.json`:
```json
{
  "api_key_id": "your-key-id-here",
  "private_key_path": "~/.kalshi/private_key.pem"
}
```

Or run interactive setup:
```bash
python scripts/kalshi_portfolio.py setup
```

## Scripts

### Market Data (No Auth Required)

```bash
# List trending markets
python scripts/kalshi_markets.py trending

# Search markets by query
python scripts/kalshi_markets.py search "bitcoin"

# Get specific market details
python scripts/kalshi_markets.py market TICKER

# Find high-value opportunities
python scripts/kalshi_markets.py opportunities
```

### Portfolio (Auth Required)

```bash
# View positions
python scripts/kalshi_portfolio.py positions

# View balance
python scripts/kalshi_portfolio.py balance

# Trade history
python scripts/kalshi_portfolio.py history
```

## Opportunity Analysis

The `opportunities` command identifies markets where:
- **High certainty**: Price ≥85¢ YES or ≤15¢ YES (implies 85%+ confidence)
- **Meaningful payoff**: Potential return ≥10% on capital
- **Sufficient liquidity**: Orderbook depth supports reasonable position size

Formula: `expected_value = probability * payoff - (1 - probability) * cost`

A good opportunity has: `EV / cost > 0.1` (10%+ expected return)

## Categories

Kalshi markets span:
- Politics & Elections
- Economics (Fed rates, inflation, GDP)
- Weather & Climate
- Finance (stock prices, crypto)
- Entertainment & Sports
- Science & Tech

## API Reference

See `references/api.md` for endpoint details.

## Important Notes

- This skill is READ-ONLY — no trade execution
- Public endpoints don't require authentication
- Portfolio/balance requires API credentials
- Markets settle in cents (100¢ = $1)
- All times in UTC

## [Additional Markdown]

### references/api.md

# Kalshi API Reference

Base URL: `https://api.elections.kalshi.com/trade-api/v2`

## Public Endpoints (No Auth)

### Markets

```
GET /markets
  ?status=open|closed|all
  &series_ticker=SERIES
  &event_ticker=EVENT
  &limit=100
  &cursor=CURSOR
```

```
GET /markets/{ticker}
```

```
GET /markets/{ticker}/orderbook
  ?depth=10
```

### Events

```
GET /events
  ?status=open|closed|all
  &limit=100
  &cursor=CURSOR
```

```
GET /events/{event_ticker}
```

### Series

```
GET /series/{series_ticker}
```

## Authenticated Endpoints

Require API key + private key authentication.

### Account

```
GET /portfolio/balance
```

```
GET /portfolio/positions
  ?limit=100
  &cursor=CURSOR
```

```
GET /portfolio/fills
  ?ticker=TICKER
  &limit=100
  &cursor=CURSOR
```

### Orders (Read-Only for this skill)

```
GET /portfolio/orders
  ?ticker=TICKER
  &status=resting|pending|all
```

## Response Formats

### Market Object
```json
{
  "ticker": "KXBTC-26FEB01-B100000",
  "title": "Bitcoin above $100,000?",
  "subtitle": "On February 1, 2026",
  "status": "open",
  "yes_ask": 65,
  "yes_bid": 63,
  "no_ask": 37,
  "no_bid": 35,
  "last_price": 64,
  "volume": 15420,
  "open_interest": 8500,
  "close_time": "2026-02-01T23:59:59Z"
}
```

### Position Object
```json
{
  "ticker": "KXBTC-26FEB01-B100000",
  "position": 100,
  "average_cost": 62,
  "market_price": 65
}
```

### Orderbook Object
```json
{
  "orderbook": {
    "yes": [[65, 500], [64, 1200], [63, 800]],
    "no": [[37, 400], [36, 900]]
  }
}
```

## Price Semantics

- All prices in **cents** (1-99)
- YES + NO prices ≈ 100¢ (minus spread)
- Price = implied probability (65¢ YES ≈ 65% probability)
- Settlement: winning side pays 100¢, losing side pays 0¢

## Rate Limits

- Public endpoints: 10 req/sec
- Authenticated: 100 req/sec
- WebSocket: Recommended for real-time data

## Python SDK

```python
from kalshi_python import Configuration, KalshiClient

config = Configuration(
    host="https://api.elections.kalshi.com/trade-api/v2"
)

# For auth
config.api_key_id = "your-key"
config.private_key_pem = open("key.pem").read()

client = KalshiClient(config)
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "henrik-openclaw",
  "slug": "kalshi",
  "displayName": "Kalshi",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1769987842859,
    "commit": "https://github.com/clawdbot/skills/commit/d4001c46ec29fb842b1248a6fd5d05eeb796c0ad"
  },
  "history": []
}
```

### scripts/kalshi_markets.py

```python
#!/usr/bin/env python3
"""
Kalshi Markets CLI - Read-only market data and opportunity analysis.
No authentication required for public endpoints.
"""

import argparse
import json
import sys
from datetime import datetime, timezone
from typing import Optional
import requests

BASE_URL = "https://api.elections.kalshi.com/trade-api/v2"

def api_get(endpoint: str, params: Optional[dict] = None) -> dict:
    """Make unauthenticated GET request to Kalshi API."""
    url = f"{BASE_URL}{endpoint}"
    resp = requests.get(url, params=params, timeout=30)
    resp.raise_for_status()
    return resp.json()

def get_events(status: str = "open", limit: int = 20, cursor: str = None) -> dict:
    """Get list of events."""
    params = {"status": status, "limit": limit}
    if cursor:
        params["cursor"] = cursor
    return api_get("/events", params)

def get_markets(event_ticker: str = None, series_ticker: str = None, 
                status: str = "open", limit: int = 50, cursor: str = None) -> dict:
    """Get markets, optionally filtered by event or series."""
    params = {"status": status, "limit": limit}
    if event_ticker:
        params["event_ticker"] = event_ticker
    if series_ticker:
        params["series_ticker"] = series_ticker
    if cursor:
        params["cursor"] = cursor
    return api_get("/markets", params)

def get_market(ticker: str) -> dict:
    """Get single market by ticker."""
    return api_get(f"/markets/{ticker}")

def get_orderbook(ticker: str, depth: int = 10) -> dict:
    """Get orderbook for a market."""
    return api_get(f"/markets/{ticker}/orderbook", {"depth": depth})

def search_markets(query: str, limit: int = 20) -> list:
    """Search markets by text query (searches in titles)."""
    # Kalshi doesn't have a search endpoint, so we fetch and filter
    all_markets = []
    cursor = None
    query_lower = query.lower()
    
    while len(all_markets) < limit:
        result = get_markets(status="open", limit=100, cursor=cursor)
        markets = result.get("markets", [])
        
        for m in markets:
            title = (m.get("title") or "").lower()
            subtitle = (m.get("subtitle") or "").lower()
            ticker = (m.get("ticker") or "").lower()
            
            if query_lower in title or query_lower in subtitle or query_lower in ticker:
                all_markets.append(m)
                if len(all_markets) >= limit:
                    break
        
        cursor = result.get("cursor")
        if not cursor or not markets:
            break
    
    return all_markets[:limit]

def format_market(m: dict, verbose: bool = False) -> str:
    """Format market for display."""
    ticker = m.get("ticker", "?")
    title = m.get("title", "Unknown")
    yes_price = m.get("yes_ask", m.get("last_price", 0)) or 0
    no_price = 100 - yes_price if yes_price else 0
    volume = m.get("volume", 0) or 0
    
    # Calculate implied probability
    prob = yes_price / 100 if yes_price else 0.5
    
    line = f"{ticker}: {title}\n"
    line += f"  YES: {yes_price}¢ ({prob*100:.0f}%) | NO: {no_price}¢ | Vol: {volume:,}"
    
    if verbose:
        close_time = m.get("close_time")
        if close_time:
            line += f"\n  Closes: {close_time}"
        subtitle = m.get("subtitle")
        if subtitle:
            line += f"\n  {subtitle}"
    
    return line

def find_opportunities(min_certainty: float = 0.85, min_return: float = 0.10,
                       min_volume: int = 100) -> list:
    """
    Find high-certainty, high-payoff opportunities.
    
    Criteria:
    - Price implies ≥min_certainty probability (YES ≥85¢ or ≤15¢)
    - Expected return ≥min_return (10%)
    - Volume ≥min_volume for liquidity
    """
    opportunities = []
    cursor = None
    seen = set()
    
    while len(opportunities) < 50:
        result = get_markets(status="open", limit=100, cursor=cursor)
        markets = result.get("markets", [])
        
        for m in markets:
            ticker = m.get("ticker")
            if ticker in seen:
                continue
            seen.add(ticker)
            
            yes_price = m.get("yes_ask") or m.get("last_price") or 50
            volume = m.get("volume") or 0
            
            if volume < min_volume:
                continue
            
            # Check for high-certainty YES (price ≥ 85¢)
            if yes_price >= min_certainty * 100:
                prob = yes_price / 100
                cost = yes_price  # cents to buy YES
                payoff = 100 - cost  # profit if YES wins
                expected_return = (prob * payoff - (1 - prob) * cost) / cost
                
                if expected_return >= min_return:
                    opportunities.append({
                        "market": m,
                        "side": "YES",
                        "price": yes_price,
                        "implied_prob": prob,
                        "potential_return": payoff / cost,
                        "expected_return": expected_return,
                        "volume": volume
                    })
            
            # Check for high-certainty NO (YES price ≤ 15¢)
            elif yes_price <= (1 - min_certainty) * 100:
                prob = 1 - (yes_price / 100)  # NO probability
                cost = 100 - yes_price  # cents to buy NO
                payoff = 100 - cost  # profit if NO wins
                expected_return = (prob * payoff - (1 - prob) * cost) / cost
                
                if expected_return >= min_return:
                    opportunities.append({
                        "market": m,
                        "side": "NO",
                        "price": 100 - yes_price,
                        "implied_prob": prob,
                        "potential_return": payoff / cost,
                        "expected_return": expected_return,
                        "volume": volume
                    })
        
        cursor = result.get("cursor")
        if not cursor or not markets:
            break
    
    # Sort by expected return
    opportunities.sort(key=lambda x: x["expected_return"], reverse=True)
    return opportunities

def format_opportunity(opp: dict) -> str:
    """Format opportunity for display."""
    m = opp["market"]
    ticker = m.get("ticker", "?")
    title = m.get("title", "Unknown")
    
    line = f"📈 {ticker}: {title}\n"
    line += f"   Side: {opp['side']} @ {opp['price']:.0f}¢\n"
    line += f"   Implied Prob: {opp['implied_prob']*100:.1f}%\n"
    line += f"   Potential Return: {opp['potential_return']*100:.1f}%\n"
    line += f"   Expected Return: {opp['expected_return']*100:.1f}%\n"
    line += f"   Volume: {opp['volume']:,}"
    return line

def cmd_trending(args):
    """Show trending/active markets."""
    result = get_markets(status="open", limit=args.limit)
    markets = result.get("markets", [])
    
    # Sort by volume
    markets.sort(key=lambda x: x.get("volume") or 0, reverse=True)
    
    print(f"📊 Top {len(markets)} Markets by Volume\n")
    for m in markets[:args.limit]:
        print(format_market(m, verbose=args.verbose))
        print()

def cmd_search(args):
    """Search markets by query."""
    markets = search_markets(args.query, limit=args.limit)
    
    if not markets:
        print(f"No markets found matching '{args.query}'")
        return
    
    print(f"🔍 Found {len(markets)} markets matching '{args.query}'\n")
    for m in markets:
        print(format_market(m, verbose=args.verbose))
        print()

def cmd_market(args):
    """Get details for a specific market."""
    try:
        result = get_market(args.ticker)
        m = result.get("market", result)
        
        print(format_market(m, verbose=True))
        print()
        
        # Get orderbook
        ob = get_orderbook(args.ticker, depth=5)
        print("📖 Orderbook:")
        
        bids = ob.get("orderbook", {}).get("yes", [])
        if bids:
            print("  YES bids:", ", ".join(f"{b[0]}¢ x{b[1]}" for b in bids[:5]))
        
        no_bids = ob.get("orderbook", {}).get("no", [])
        if no_bids:
            print("  NO bids:", ", ".join(f"{b[0]}¢ x{b[1]}" for b in no_bids[:5]))
            
    except requests.HTTPError as e:
        print(f"Error fetching market {args.ticker}: {e}")
        sys.exit(1)

def cmd_opportunities(args):
    """Find high-certainty, high-payoff opportunities."""
    print("🔎 Scanning for opportunities...\n")
    
    opps = find_opportunities(
        min_certainty=args.certainty,
        min_return=args.return_threshold,
        min_volume=args.min_volume
    )
    
    if not opps:
        print("No opportunities found matching criteria.")
        print(f"  Certainty: ≥{args.certainty*100:.0f}%")
        print(f"  Expected Return: ≥{args.return_threshold*100:.0f}%")
        print(f"  Min Volume: {args.min_volume}")
        return
    
    print(f"Found {len(opps)} opportunities:\n")
    for opp in opps[:args.limit]:
        print(format_opportunity(opp))
        print()

def cmd_events(args):
    """List events."""
    result = get_events(status="open", limit=args.limit)
    events = result.get("events", [])
    
    print(f"📅 {len(events)} Open Events\n")
    for e in events:
        ticker = e.get("event_ticker", "?")
        title = e.get("title", "Unknown")
        category = e.get("category", "")
        print(f"{ticker}: {title}")
        if category:
            print(f"  Category: {category}")
        print()

def main():
    parser = argparse.ArgumentParser(description="Kalshi Markets CLI")
    parser.add_argument("-v", "--verbose", action="store_true", help="Verbose output")
    
    subparsers = parser.add_subparsers(dest="command", required=True)
    
    # trending
    p_trending = subparsers.add_parser("trending", help="Show trending markets")
    p_trending.add_argument("-n", "--limit", type=int, default=10)
    p_trending.set_defaults(func=cmd_trending)
    
    # search
    p_search = subparsers.add_parser("search", help="Search markets")
    p_search.add_argument("query", help="Search query")
    p_search.add_argument("-n", "--limit", type=int, default=10)
    p_search.set_defaults(func=cmd_search)
    
    # market
    p_market = subparsers.add_parser("market", help="Get market details")
    p_market.add_argument("ticker", help="Market ticker")
    p_market.set_defaults(func=cmd_market)
    
    # opportunities
    p_opps = subparsers.add_parser("opportunities", help="Find high-value opportunities")
    p_opps.add_argument("-c", "--certainty", type=float, default=0.85,
                        help="Min implied probability (default: 0.85)")
    p_opps.add_argument("-r", "--return-threshold", type=float, default=0.10,
                        help="Min expected return (default: 0.10)")
    p_opps.add_argument("-m", "--min-volume", type=int, default=100,
                        help="Min volume (default: 100)")
    p_opps.add_argument("-n", "--limit", type=int, default=20)
    p_opps.set_defaults(func=cmd_opportunities)
    
    # events
    p_events = subparsers.add_parser("events", help="List events")
    p_events.add_argument("-n", "--limit", type=int, default=20)
    p_events.set_defaults(func=cmd_events)
    
    args = parser.parse_args()
    args.func(args)

if __name__ == "__main__":
    main()
```

### scripts/kalshi_portfolio.py

```python
#!/usr/bin/env python3
"""
Kalshi Portfolio CLI - View positions, balance, and history.
Uses official kalshi-python SDK.
"""

import argparse
import json
import os
import sys
from pathlib import Path

try:
    from kalshi_python import Configuration, KalshiClient
    HAS_SDK = True
except ImportError:
    HAS_SDK = False

CREDENTIALS_PATH = Path.home() / ".kalshi" / "credentials.json"


def load_credentials() -> dict:
    """Load credentials from config file."""
    if not CREDENTIALS_PATH.exists():
        return None
    with open(CREDENTIALS_PATH) as f:
        return json.load(f)


def get_client() -> KalshiClient:
    """Initialize authenticated Kalshi client using official SDK."""
    if not HAS_SDK:
        print("Error: kalshi-python not installed. Run: pip install kalshi-python")
        sys.exit(1)
    
    creds = load_credentials()
    if not creds:
        print(f"Error: No credentials found at {CREDENTIALS_PATH}")
        print("\nCreate credentials file:")
        print(json.dumps({
            "api_key_id": "your-key-id",
            "private_key_path": "~/.kalshi/private_key.pem"
        }, indent=2))
        sys.exit(1)
    
    api_key_id = creds.get("api_key_id")
    key_path = Path(creds.get("private_key_path", "~/.kalshi/private_key.pem")).expanduser()
    
    if not key_path.exists():
        print(f"Error: Private key not found at {key_path}")
        sys.exit(1)
    
    with open(key_path) as f:
        private_key = f.read()
    
    config = Configuration(
        host="https://api.elections.kalshi.com/trade-api/v2"
    )
    config.api_key_id = api_key_id
    config.private_key_pem = private_key
    
    return KalshiClient(config)


def cmd_balance(args):
    """Show account balance."""
    client = get_client()
    balance = client.get_balance()
    
    print("💰 Account Balance")
    print(f"   Available: ${balance.balance / 100:.2f}")
    if hasattr(balance, 'payout_available') and balance.payout_available:
        print(f"   Payout Available: ${balance.payout_available / 100:.2f}")


def cmd_positions(args):
    """Show current positions."""
    client = get_client()
    result = client.get_positions(limit=100)
    
    positions = result.market_positions if hasattr(result, 'market_positions') else []
    
    if not positions:
        print("📊 No open positions")
        return
    
    print(f"📊 {len(positions)} Open Positions\n")
    
    total_value = 0
    
    for pos in positions:
        ticker = pos.ticker if hasattr(pos, 'ticker') else '?'
        qty = pos.position if hasattr(pos, 'position') else 0
        side = "YES" if qty > 0 else "NO"
        qty = abs(qty)
        
        market_price = pos.market_price if hasattr(pos, 'market_price') else 50
        value = qty * market_price / 100
        
        print(f"{ticker}")
        print(f"  {side} x{qty} contracts @ {market_price}¢")
        print(f"  Value: ${value:.2f}")
        print()
        
        total_value += value
    
    print(f"Total Portfolio Value: ${total_value:.2f}")


def cmd_history(args):
    """Show trade history."""
    client = get_client()
    
    kwargs = {"limit": args.limit}
    if args.ticker:
        kwargs["ticker"] = args.ticker
    
    result = client.get_fills(**kwargs)
    fills = result.fills if hasattr(result, 'fills') else []
    
    if not fills:
        print("📜 No trade history")
        return
    
    print(f"📜 Recent Trades ({len(fills)})\n")
    
    for fill in fills:
        ticker = fill.ticker if hasattr(fill, 'ticker') else '?'
        side = fill.side if hasattr(fill, 'side') else '?'
        count = fill.count if hasattr(fill, 'count') else 0
        price = fill.price if hasattr(fill, 'price') else 0
        created = fill.created_time if hasattr(fill, 'created_time') else 'Unknown'
        action = fill.action if hasattr(fill, 'action') else '?'
        
        cost = count * price / 100
        
        print(f"{str(created)[:19]}: {action.upper()} {count}x {ticker}")
        print(f"  {side} @ {price}¢ (${cost:.2f})")
        print()


def cmd_orders(args):
    """Show open orders."""
    client = get_client()
    result = client.get_orders(status=args.status)
    
    orders = result.orders if hasattr(result, 'orders') else []
    
    if not orders:
        print(f"📋 No {args.status} orders")
        return
    
    print(f"📋 {len(orders)} {args.status.title()} Orders\n")
    
    for order in orders:
        ticker = order.ticker if hasattr(order, 'ticker') else '?'
        side = order.side if hasattr(order, 'side') else '?'
        price = order.price if hasattr(order, 'price') else 0
        remaining = order.remaining_count if hasattr(order, 'remaining_count') else 0
        
        print(f"{ticker}: {side} {remaining}x @ {price}¢")
        print()


def cmd_setup(args):
    """Interactive setup for credentials."""
    print("Kalshi API Credentials Setup")
    print("=" * 40)
    print("\n1. Go to https://kalshi.com/account/profile")
    print("2. Find 'API Keys' section → 'Create New API Key'")
    print("3. Save the private key file (only shown once!)")
    print("4. Copy the Key ID")
    print()
    
    api_key_id = input("Paste your Key ID: ").strip()
    if not api_key_id:
        print("Cancelled.")
        return
    
    key_path = input("Path to private key PEM [~/.kalshi/private_key.pem]: ").strip()
    if not key_path:
        key_path = "~/.kalshi/private_key.pem"
    
    # Create config directory
    config_dir = CREDENTIALS_PATH.parent
    config_dir.mkdir(parents=True, exist_ok=True)
    
    creds = {
        "api_key_id": api_key_id,
        "private_key_path": key_path
    }
    
    with open(CREDENTIALS_PATH, "w") as f:
        json.dump(creds, f, indent=2)
    
    os.chmod(CREDENTIALS_PATH, 0o600)
    
    print(f"\n✅ Credentials saved to {CREDENTIALS_PATH}")
    
    # Test connection
    print("\n🔄 Testing connection...")
    try:
        client = get_client()
        balance = client.get_balance()
        print(f"✅ Success! Balance: ${balance.balance/100:.2f}")
    except Exception as e:
        print(f"❌ Connection failed: {e}")


def main():
    parser = argparse.ArgumentParser(description="Kalshi Portfolio CLI")
    subparsers = parser.add_subparsers(dest="command", required=True)
    
    # balance
    p_balance = subparsers.add_parser("balance", help="Show account balance")
    p_balance.set_defaults(func=cmd_balance)
    
    # positions
    p_positions = subparsers.add_parser("positions", help="Show open positions")
    p_positions.set_defaults(func=cmd_positions)
    
    # history
    p_history = subparsers.add_parser("history", help="Show trade history")
    p_history.add_argument("-n", "--limit", type=int, default=20)
    p_history.add_argument("-t", "--ticker", help="Filter by ticker")
    p_history.set_defaults(func=cmd_history)
    
    # orders
    p_orders = subparsers.add_parser("orders", help="Show open orders")
    p_orders.add_argument("-s", "--status", default="resting",
                          choices=["resting", "pending", "all"])
    p_orders.set_defaults(func=cmd_orders)
    
    # setup
    p_setup = subparsers.add_parser("setup", help="Setup credentials")
    p_setup.set_defaults(func=cmd_setup)
    
    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
```

