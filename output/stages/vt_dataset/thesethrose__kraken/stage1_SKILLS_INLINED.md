# Kraken Crypto Skill

Use the kraken_cli.py wrapper to query your Kraken account.

## Setup

Export your Kraken API credentials.

```bash
export KRAKEN_API_KEY="your_api_key"
export KRAKEN_API_SECRET="your_api_secret"
```

You can also create a .env file in the skill directory.

## 1. Primary Commands

Use these commands for portfolio queries. They calculate totals automatically.

| Command | Description |
|---------|-------------|
| summary | Portfolio overview with correct totals |
| net-worth | Total net worth calculation |
| performance | Returns compared to deposits |
| holdings | Asset breakdown with USD values |
| staking | Staking positions and rewards |

### Example Output summary

```
TOTAL NET WORTH
  Main Wallet (Equity):    $544.95
  Earn Wallet (Bonded):    $81.89
  TOTAL:                   $626.84

AUTO EARN (Flexible) in Main Wallet
  BTC   : $493.92 (rewards: $0.03)
  ETH   : $50.66 (rewards: $0.11)

BONDED STAKING in Earn Wallet
  SOL   : $66.73 (rewards: $0.89)
  DOT   : $15.16 (rewards: $0.55)

  Total Staking Rewards:   $1.71
```

The wrapper separates Auto Earn from Bonded staking to avoid double counting.

## 2. Raw API Commands

These commands use kraken_api.py for detailed data. Use them for specific information not covered by primary commands.

### Market Data Public

| Command | Description | Use Case |
|---------|-------------|----------|
| ticker --pair XXBTZUSD | Current price and 24h stats | Price checks |
| ohlc --pair XXBTZUSD | Historical candles | Chart data |
| depth --pair XXBTZUSD | Order book | Liquidity analysis |
| recent-trades --pair XXBTZUSD | Live trades | Market activity |
| assets | Asset names and decimals | Asset lookups |
| pairs | Valid trading pairs | Pair discovery |
| status | Exchange status | Connectivity check |
| time | Server time | API health check |

### Account Data Private

| Command | Description | Use Case |
|---------|-------------|----------|
| balance | Raw asset quantities | Detailed holdings |
| balance-ex | Balance with reserved funds | Margin analysis |
| portfolio | Trade balance in USD | Raw equity data |
| open-orders | Active orders | Order management |
| closed-orders | Completed orders | Order history |
| trades | Trade execution history | Trade analysis |
| ledger | All transactions | Transaction tracking |
| ledger --asset ZUSD | Filtered by asset | Asset history |
| volume | 30 day volume | Fee tier info |

### Earn Data Private

| Command | Description | Use Case |
|---------|-------------|----------|
| earn-positions | Raw staking allocations | Detailed staking data |
| earn-strategies | Available yield programs | Strategy discovery |
| earn-status | Pending stakes | Allocation monitoring |
| earn-dealloc-status --refid ID | Pending unstakes | Deallocation monitoring |

### Funding Private

| Command | Description | Use Case |
|---------|-------------|----------|
| deposits-methods | Available deposit methods | Deposit options |
| deposits-address --asset BTC | Wallet address | Receiving crypto |

## 3. Critical Caveats

### Double Counting Warning

Do not add balance and earn-positions together.

Kraken has two staking types.
- Auto Earn Flexible assets stay in the Main wallet. These are included in portfolio equity.
- Bonded Staking assets move to the Earn wallet. These are not in portfolio equity.

The summary command handles this correctly. If you use raw commands manually follow this logic.
- Correct calculation is Total equals Portfolio Equity plus Bonded Earn Only.
- Incorrect calculation is Total equals Portfolio Equity plus All Earn Allocations.

### API Response Notes

- ohlc returns a list under the pair key.
- depth bids and asks are nested under the pair key.
- recent-trades returns a list containing price, volume, time, side, type, and misc.
- earn-strategies uses the items key with apr_estimate.

## 4. Example Usage

| User Request | Bot Action |
|--------------|------------|
| What is my crypto portfolio? | Run summary |
| What is my net worth? | Run net-worth |
| How am I performing? | Run performance |
| Show my holdings | Run holdings |
| Show my staking | Run staking |
| What is BTC price? | Run ticker --pair XXBTZUSD |
| Show my open orders | Run open-orders |
| Show my trade history | Run trades |
| Get my BTC deposit address | Run deposits-address --asset BTC |

## 5. API Key Permissions Required

| Feature | Permission |
|---------|------------|
| Balance and Portfolio | Query Funds |
| Orders and Trades and Ledgers | Query Funds |
| Earn Allocations | Earn |
| Deposit Addresses | Query Funds |
| Market Data | None |

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "thesethrose",
  "slug": "kraken",
  "displayName": "Kraken",
  "latest": {
    "version": "1.1.2",
    "publishedAt": 1768440198595,
    "commit": "https://github.com/clawdbot/skills/commit/bd75ca9d944349c8c70ef165a3718b1c26ccf351"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1768035036294,
      "commit": "https://github.com/clawdbot/skills/commit/9839c27116345fb9f601ce18b1f1b23d16e64574"
    }
  ]
}
```

### kraken_api.py

```python
#!/usr/bin/env python3
"""
Kraken Crypto CLI Tool for Clawdbot
A command-line interface for managing your Kraken account.

Usage:
    python kraken_cli.py <command> [--options]

Commands:
    # Account Data (Private)
    balance              - Get all account balances
    balance-ex           - Get extended balance (includes reserved funds)
    portfolio            - Get trade balance summary (equity, PnL, cost basis)
    open-orders          - Get open orders
    closed-orders        - Get closed orders
    orders <refid>       - Query specific order by ID
    trades               - Get trade history
    query-trades <refid> - Query specific trade by ID
    open-positions       - Get open positions
    ledger               - Get ledger entries (all types)
    ledger --asset BTC   - Filter ledger by asset
    query-ledger <refid> - Query specific ledger entry
    volume               - Get trade volume (30-day)

    # Market Data (Public)
    ticker <pair>        - Get ticker info (price, 24h vol, high/low)
    assets               - Get asset info (altnames, decimals)
    pairs                - Get tradable asset pairs
    ohlc <pair> [interval] - Get OHLC data (default: 1440min)
    depth <pair> [count]  - Get order book (default: 100 bids/asks)
    recent-trades <pair> - Get recent trades
    spreads <pair>       - Get recent spreads
    status               - Get system status
    time                 - Get server time

    # Staking (Private)
    earn                 - Show stakeable assets info
    earn-positions       - Show current staking allocations
    earn-status          - Pending stake requests
    earn-dealloc-status  - Pending unstake requests
    earn-strategies      - Available yield programs

    # Deposits (Private)
    deposits-methods     - Show available deposit methods
    deposits-address     - Get deposit address for an asset (--asset required)
"""

import os
import sys
import argparse
from datetime import datetime
from decimal import Decimal
from typing import Optional

from dotenv import load_dotenv
from kraken.spot import User, Market, Earn, Funding

# Load .env file from skill directory
skill_dir = os.path.dirname(os.path.abspath(__file__))
load_dotenv(os.path.join(skill_dir, ".env"))


def get_clients() -> tuple[User | None, Market, Earn | None, Funding | None]:
    """Initialize and return Kraken clients."""
    api_key = os.environ.get("KRAKEN_API_KEY")
    api_secret = os.environ.get("KRAKEN_API_SECRET")

    has_creds = api_key and api_secret

    return (
        User(key=api_key or "", secret=api_secret or "") if has_creds else None,
        Market(),
        Earn(key=api_key or "", secret=api_secret or "") if has_creds else None,
        Funding(key=api_key or "", secret=api_secret or "") if has_creds else None,
    )


def format_currency(amount: str, decimals: int = 4) -> str:
    """Format decimal amount nicely."""
    try:
        return f"{Decimal(amount):.{decimals}f}"
    except:
        return amount


# ============ ACCOUNT DATA (PRIVATE) ============

def cmd_balance(user: Optional[User]) -> str:
    """Get account balances."""
    if not user:
        return "Error: API credentials required for this command."
    try:
        result = user.get_account_balance()
        if not result or isinstance(result, list):
            return "No balances found."

        lines = ["=== Account Balances ==="]
        for asset, balance in sorted(result.items(), key=lambda x: float(x[1]), reverse=True):
            if float(balance) > 0:
                lines.append(f"  {asset:8s}: {format_currency(balance, 6)}")
        return "\n".join(lines)
    except Exception as e:
        return f"Error: {e}"


def cmd_balance_ex(user: Optional[User]) -> str:
    """Get extended balance including reserved funds."""
    if not user:
        return "Error: API credentials required for this command."
    try:
        result = user.get_account_balance()
        if not result:
            return "No balance data."

        lines = ["=== Extended Balances ==="]
        lines.append("(Including funds reserved in open orders)")
        lines.append("")
        for asset, balance in sorted(result.items(), key=lambda x: float(x[1]), reverse=True):
            if float(balance) > 0:
                lines.append(f"  {asset:8s}: {format_currency(balance, 6)}")
        return "\n".join(lines)
    except Exception as e:
        return f"Error: {e}"


def cmd_portfolio(user: Optional[User]) -> str:
    """Get extended portfolio with trade balances."""
    if not user:
        return "Error: API credentials required for this command."
    try:
        result = user.get_trade_balance(asset="USD")
        if not result:
            return "No trade balance data."

        lines = ["=== Trade Balance (USD) ==="]
        lines.append(f"  Equity:          ${format_currency(result.get('eb', '0'))}")
        lines.append(f"  Free:            ${format_currency(result.get('tb', '0'))}")
        lines.append(f"  Free Margin:     ${format_currency(result.get('mf', '0'))}")
        lines.append(f"  Unrealized PnL:  ${format_currency(result.get('up', '0'))}")
        lines.append(f"  Cost Basis:      ${format_currency(result.get('bc', '0'))}")
        return "\n".join(lines)
    except Exception as e:
        return f"Error: {e}"


def cmd_open_orders(user: Optional[User]) -> str:
    """Get open orders."""
    if not user:
        return "Error: API credentials required for this command."
    try:
        result = user.get_open_orders()
        if not result or "open" not in result or not result.get("open"):
            return "No open orders."

        lines = ["=== Open Orders ==="]
        for refid, order in result.get("open", {}).items():
            timestamp = datetime.fromtimestamp(float(order.get("opentm", 0)))
            side = "BUY" if order.get("descr", {}).get("type") == "buy" else "SELL"
            pair = order.get("descr", {}).get("pair", "?")
            price = order.get("descr", {}).get("price", "?")
            vol = order.get("vol", "?")
            lines.append(f"  [{side:4s}] {timestamp.strftime('%Y-%m-%d %H:%M')} {pair:10s} {vol:>12s} @ {price}")
        return "\n".join(lines)
    except Exception as e:
        return f"Error: {e}"


def cmd_closed_orders(user: Optional[User], limit: int = 20) -> str:
    """Get closed orders."""
    if not user:
        return "Error: API credentials required for this command."
    try:
        result = user.get_closed_orders()
        if not result or "closed" not in result or not result.get("closed"):
            return "No closed orders."

        orders = list(result.get("closed", {}).items())[:limit]
        lines = ["=== Closed Orders ==="]
        for refid, order in orders:
            timestamp = datetime.fromtimestamp(float(order.get("closetm", 0)))
            side = "BUY" if order.get("descr", {}).get("type") == "buy" else "SELL"
            pair = order.get("descr", {}).get("pair", "?")
            vol = order.get("vol", "?")
            status = order.get("status", "?")
            lines.append(f"  [{side:4s}] {timestamp.strftime('%Y-%m-%d %H:%M')} {pair:10s} {vol:>12s} [{status}]")
        return "\n".join(lines)
    except Exception as e:
        return f"Error: {e}"


def cmd_query_orders(user: Optional[User], refid: Optional[str] = None) -> str:
    """Query specific orders by ID."""
    if not user:
        return "Error: API credentials required for this command."
    try:
        if refid:
            result = user.get_orders_info(txid=refid)
            if not result:
                return f"Order {refid} not found."
            orders = {"": result} if "txid" in result else result
        else:
            result = user.get_open_orders()
            orders = result.get("open", {})

        lines = ["=== Order Details ==="]
        for rid, order in orders.items():
            descr = order.get("descr", {})
            lines.append(f"  ID: {rid}")
            lines.append(f"  Pair: {descr.get('pair', '?')}")
            lines.append(f"  Type: {descr.get('type', '?')} {descr.get('ordertype', '?')}")
            lines.append(f"  Price: {descr.get('price', '?')}")
            lines.append(f"  Volume: {order.get('vol', '?')}")
            lines.append(f"  Status: {order.get('status', '?')}")
            lines.append("")
        return "\n".join(lines)
    except Exception as e:
        return f"Error: {e}"


def cmd_trades(user: Optional[User], limit: int = 20) -> str:
    """Get trade history."""
    if not user:
        return "Error: API credentials required for this command."
    try:
        result = user.get_trades_history()
        if not result or "trades" not in result or not result.get("trades"):
            return "No trades found."

        trades = result.get("trades", {})
        sorted_trades = sorted(trades.items(), key=lambda x: float(x[1].get("time", 0)), reverse=True)
        lines = ["=== Trade History ==="]
        for refid, trade in sorted_trades[:limit]:
            timestamp = datetime.fromtimestamp(float(trade.get("time", 0)))
            side = "BUY" if trade.get("type") == "buy" else "SELL"
            lines.append(f"  [{side:4s}] {timestamp.strftime('%Y-%m-%d %H:%M')} "
                        f"{trade.get('pair', '?'):10s} {trade.get('vol', '?'):>12s} "
                        f"@ ${trade.get('price', '?')}")
        return "\n".join(lines)
    except Exception as e:
        return f"Error: {e}"


def cmd_query_trades(user: Optional[User], refid: Optional[str] = None) -> str:
    """Query specific trades by ID."""
    if not user:
        return "Error: API credentials required for this command."
    try:
        if refid:
            result = user.get_trades_info(txid=refid)
            if not result:
                return f"Trade {refid} not found."
            trades = {"": result} if "txid" in result else result
        else:
            result = user.get_trades_history()
            trades = result.get("trades", {})

        lines = ["=== Trade Details ==="]
        for rid, trade in list(trades.items())[:10]:
            timestamp = datetime.fromtimestamp(float(trade.get("time", 0)))
            side = "BUY" if trade.get("type") == "buy" else "SELL"
            lines.append(f"  ID: {rid}")
            lines.append(f"  [{side:4s}] {timestamp.strftime('%Y-%m-%d %H:%M')} {trade.get('pair', '?')}")
            lines.append(f"  Volume: {trade.get('vol', '?')} @ ${trade.get('price', '?')}")
            lines.append(f"  Fee: {trade.get('fee', '?')} {trade.get('fee_currency', '')}")
            lines.append(f"  Cost: {trade.get('cost', '?')}")
            lines.append("")
        return "\n".join(lines)
    except Exception as e:
        return f"Error: {e}"


def cmd_open_positions(user: Optional[User]) -> str:
    """Get open positions."""
    if not user:
        return "Error: API credentials required for this command."
    try:
        result = user.get_open_positions()
        if not result or not result:
            return "No open positions."

        lines = ["=== Open Positions ==="]
        for refid, pos in result.items():
            pair = pos.get("pair", "?")
            vol = pos.get("vol", "?")
            margin = pos.get("margin", "?")
            pnl = pos.get("net", "?")
            lines.append(f"  {pair:10s}: {vol:>10s} (margin: {margin}, pnl: {pnl})")
        return "\n".join(lines)
    except Exception as e:
        return f"Error: {e}"


def cmd_ledger(user: Optional[User], asset: Optional[str] = None, limit: int = 20) -> str:
    """Get ledger entries."""
    if not user:
        return "Error: API credentials required for this command."
    try:
        result = user.get_ledgers_info(asset=asset) if asset else user.get_ledgers_info()
        if not result or "ledger" not in result or not result.get("ledger"):
            return "No ledger entries found."

        ledger = result.get("ledger", {})
        entries = sorted(ledger.items(), key=lambda x: int(x[0], 36), reverse=True)[:limit]
        lines = [f"=== Ledger Entries{' (' + asset + ')' if asset else ''} ==="]
        for refid, entry in entries:
            timestamp = datetime.fromtimestamp(float(entry.get("time", 0)))
            lines.append(f"  [{entry.get('type', '?').upper():10s}] {timestamp.strftime('%Y-%m-%d %H:%M')} "
                        f"{entry.get('asset', '?'):6s} {entry.get('amount', '?'):>15s} "
                        f"(fee: {entry.get('fee', '?')})")
        return "\n".join(lines)
    except Exception as e:
        return f"Error: {e}"


def cmd_query_ledger(user: Optional[User], refid: Optional[str] = None) -> str:
    """Query specific ledger entry."""
    if not user:
        return "Error: API credentials required for this command."
    try:
        if not refid:
            return "Error: --refid required for query-ledger"

        result = user.get_ledgers_info()
        if not result or "ledger" not in result:
            return "No ledger data."

        # Search for the specific refid
        ledger = result.get("ledger", {})
        for rid, entry in ledger.items():
            if rid == refid:
                timestamp = datetime.fromtimestamp(float(entry.get("time", 0)))
                lines = ["=== Ledger Entry Details ==="]
                lines.append(f"  ID: {rid}")
                lines.append(f"  Type: {entry.get('type', '?')}")
                lines.append(f"  Subtype: {entry.get('subtype', '?')}")
                lines.append(f"  Asset: {entry.get('asset', '?')}")
                lines.append(f"  Amount: {entry.get('amount', '?')}")
                lines.append(f"  Fee: {entry.get('fee', '?')}")
                lines.append(f"  Balance: {entry.get('balance', '?')}")
                lines.append(f"  Time: {timestamp.strftime('%Y-%m-%d %H:%M:%S')}")
                return "\n".join(lines)

        return f"Ledger entry {refid} not found."
    except Exception as e:
        return f"Error: {e}"


def cmd_volume(user: Optional[User]) -> str:
    """Get trade volume (30-day)."""
    if not user:
        return "Error: API credentials required for this command."
    try:
        result = user.get_trade_volume()
        if not result:
            return "No volume data."

        lines = ["=== Trade Volume (30-day) ==="]
        if "volume" in result:
            lines.append(f"  Total Volume: {result['volume']}")
        if "fees" in result:
            lines.append("  Fees:")
            for pair, data in result["fees"].items():
                lines.append(f"    {pair}: {data.get('fee', '?')}%")
        return "\n".join(lines)
    except Exception as e:
        return f"Error: {e}"


# ============ MARKET DATA (PUBLIC) ============

def cmd_ticker(market: Market, pair: str) -> str:
    """Get ticker price."""
    try:
        result = market.get_ticker(pair=pair)
        if not result:
            return f"No ticker data for {pair}."

        ticker = result.get(pair, result)
        lines = [f"=== Ticker {pair} ==="]
        lines.append(f"  Price:      ${ticker.get('c', ['?'])[0]}")
        lines.append(f"  24h Volume: {ticker.get('v', ['?'])[0]}")
        lines.append(f"  High:       ${ticker.get('h', ['?'])[0]}")
        lines.append(f"  Low:        ${ticker.get('l', ['?'])[0]}")
        lines.append(f"  24h Change: {ticker.get('p', ['?'])[0]}")
        return "\n".join(lines)
    except Exception as e:
        return f"Error: {e}"


def cmd_assets(market: Market) -> str:
    """Get asset info."""
    try:
        result = market.get_assets()
        if not result:
            return "No asset data."

        lines = ["=== Assets ==="]
        for asset, data in result.items():
            altname = data.get("altname", asset)
            decimals = data.get("decimals", "?")
            display_decimals = data.get("display_decimals", "?")
            lines.append(f"  {asset:8s}: {altname} (decimals: {decimals}/{display_decimals})")
        return "\n".join(lines)
    except Exception as e:
        return f"Error: {e}"


def cmd_asset_pairs(market: Market) -> str:
    """Get tradable asset pairs."""
    try:
        result = market.get_asset_pairs()
        if not result:
            return "No pairs data."

        lines = ["=== Asset Pairs ==="]
        for pair, data in result.items():
            wsname = data.get("wsname", pair)
            base = data.get("base", "?")
            quote = data.get("quote", "?")
            lines.append(f"  {pair:12s}: {wsname} ({base}/{quote})")
        return "\n".join(lines)
    except Exception as e:
        return f"Error: {e}"


def cmd_ohlc(market: Market, pair: str, interval: int = 1440) -> str:
    """Get OHLC data."""
    try:
        result = market.get_ohlc(pair=pair, interval=interval)
        if not result or pair not in result:
            return f"No OHLC data for {pair}."

        # Data is a list of candles under the pair key: [time, open, high, low, close, vwap, volume, count]
        ohlc_data = result.get(pair, [])
        lines = [f"=== OHLC {pair} (interval: {interval}) ==="]
        for candle in ohlc_data[:10]:
            timestamp = datetime.fromtimestamp(float(candle[0]))
            lines.append(f"  {timestamp.strftime('%Y-%m-%d %H:%M')} O:{candle[1]} H:{candle[2]} "
                        f"L:{candle[3]} C:{candle[4]} V:{candle[6]}")
        return "\n".join(lines)
    except Exception as e:
        return f"Error: {e}"


def cmd_depth(market: Market, pair: str, count: int = 100) -> str:
    """Get order book."""
    try:
        result = market.get_order_book(pair=pair, count=count)
        if not result or pair not in result:
            return f"No order book for {pair}."

        # Data is nested under pair key
        pair_data = result.get(pair, {})
        bids = pair_data.get("bids", [])[:10]
        asks = pair_data.get("asks", [])[:10]
        lines = [f"=== Order Book {pair} ==="]

        lines.append("  ASKS (selling)")
        for ask in asks:
            lines.append(f"    ${ask[0]:>10s} x {ask[1]}")

        lines.append("  BIDS (buying)")
        for bid in bids:
            lines.append(f"    ${bid[0]:>10s} x {bid[1]}")
        return "\n".join(lines)
    except Exception as e:
        return f"Error: {e}"


def cmd_recent_trades(market: Market, pair: str, count: int = 20) -> str:
    """Get recent trades."""
    try:
        result = market.get_recent_trades(pair=pair)
        if not result or pair not in result:
            return f"No trades for {pair}."

        # Data is a list under pair key: [price, volume, time, buy/sell, market/limit, misc, trade_id]
        trades = result.get(pair, [])[:count]
        lines = [f"=== Recent Trades {pair} ==="]
        for trade in trades:
            timestamp = datetime.fromtimestamp(float(trade[2]))
            side = "BUY" if trade[3] == "b" else "SELL"
            lines.append(f"  [{side:4s}] {timestamp.strftime('%Y-%m-%d %H:%M')} ${trade[0]} x {trade[1]}")
        return "\n".join(lines)
    except Exception as e:
        return f"Error: {e}"


def cmd_spreads(market: Market, pair: str, count: int = 20) -> str:
    """Get recent spreads."""
    try:
        result = market.get_recent_spreads(pair=pair)
        if not result or pair not in result:
            return f"No spreads for {pair}."

        spreads = result.get(pair, [])
        lines = [f"=== Recent Spreads {pair} ==="]
        # Spread data is [time, bid, ask]
        for spread in spreads[-count:]:
            timestamp = datetime.fromtimestamp(float(spread[0]))
            bid = spread[1]
            ask = spread[2]
            spread_val = float(ask) - float(bid)
            lines.append(f"  {timestamp.strftime('%Y-%m-%d %H:%M')} ${bid} - ${ask} (spread: ${spread_val:.2f})")
        return "\n".join(lines)
    except Exception as e:
        return f"Error: {e}"


def cmd_status(market: Market) -> str:
    """Get system status."""
    try:
        result = market.get_system_status()
        if not result:
            return "No status data."

        status = result.get("status", "?")
        messages = result.get("messages", [])
        lines = [f"=== System Status: {status} ==="]
        for msg in messages:
            lines.append(f"  {msg}")
        return "\n".join(lines)
    except Exception as e:
        return f"Error: {e}"


def cmd_time() -> str:
    """Get server time (via direct API call since SDK doesn't expose it)."""
    try:
        import urllib.request
        import json
        req = urllib.request.Request("https://api.kraken.com/0/public/Time")
        with urllib.request.urlopen(req) as response:
            result = json.loads(response.read().decode())

        if result.get("error"):
            return f"Error: {result['error']}"

        data = result.get("result", {})
        timestamp = float(data.get("unixtime", 0))
        rfc1123 = data.get("rfc1123", "")
        dt = datetime.fromtimestamp(timestamp)
        lines = [f"=== Server Time ==="]
        lines.append(f"  Unix: {int(timestamp)}")
        lines.append(f"  UTC:  {dt.strftime('%Y-%m-%d %H:%M:%S')}")
        lines.append(f"  RFC:  {rfc1123}")
        return "\n".join(lines)
    except Exception as e:
        return f"Error: {e}"


# ============ STAKING (PRIVATE) ============

def cmd_earn(earn: Optional[Earn], positions: bool = False) -> str:
    """Get staking/earn positions."""
    if not earn:
        return "Error: API credentials required for this command."
    try:
        if positions:
            result = earn.list_earn_allocations(converted_asset="USD", hide_zero_allocations="true")
            if not result or "items" not in result or not result.get("items"):
                return "No earn allocations found."

            total_allocated = result.get("total_allocated", "0")
            total_rewarded = result.get("total_rewarded", "0")

            lines = [f"=== Earn Allocations (USD) ==="]
            lines.append(f"  Total Allocated: ${total_allocated}")
            lines.append(f"  Total Rewarded:  ${total_rewarded}")
            lines.append("")

            for item in result.get("items", []):
                asset = item.get("native_asset", "?")
                allocated = item.get("amount_allocated", {}).get("total", {}).get("converted", "0")
                rewarded = item.get("total_rewarded", {}).get("converted", "0")
                lines.append(f"  {asset:6s}: ${allocated:>10s} allocated, ${rewarded:>6s} rewarded")

            return "\n".join(lines)
        else:
            return "Run 'earn positions' to see current staking positions."
    except Exception as e:
        return f"Error: {e}"


def cmd_earn_status(earn: Optional[Earn], strategy_id: Optional[str] = None) -> str:
    """Get pending stake allocation status."""
    if not earn:
        return "Error: API credentials required for this command."
    try:
        if not strategy_id:
            # List allocations which includes pending status
            result = earn.list_earn_allocations(converted_asset="USD", hide_zero_allocations="false")
            if not result or "items" not in result:
                return "No earn allocations."

            lines = ["=== Earn Allocations with Status ==="]
            for item in result.get("items", []):
                asset = item.get("native_asset", "?")
                allocated = item.get("amount_allocated", {}).get("total", {}).get("converted", "0")
                pending = item.get("pending_amount", "0")
                lines.append(f"  {asset}: ${allocated} allocated, ${pending} pending")
            return "\n".join(lines)

        result = earn.get_allocation_status(strategy_id=strategy_id)
        if not result or "status" not in result:
            return f"No status for strategy {strategy_id}"

        lines = [f"=== Allocation Status for {strategy_id} ==="]
        for status in result.get("status", []):
            lines.append(f"  ID: {status.get('allocation_id', '?')}")
            lines.append(f"  Asset: {status.get('asset', '?')}")
            lines.append(f"  Amount: {status.get('amount', '?')}")
            lines.append(f"  Status: {status.get('status', '?')}")
        return "\n".join(lines)
    except Exception as e:
        return f"Error: {e}"


def cmd_earn_dealloc_status(earn: Optional[Earn], strategy_id: Optional[str] = None) -> str:
    """Get pending unstake deallocation status."""
    if not earn:
        return "Error: API credentials required for this command."
    if not strategy_id:
        return "Error: --refid (strategy_id) required for earn-dealloc-status"
    try:
        result = earn.get_deallocation_status(strategy_id=strategy_id)
        if not result or "status" not in result or not result.get("status"):
            return "No pending deallocations."

        lines = ["=== Earn Deallocation Status ==="]
        for status in result.get("status", []):
            lines.append(f"  ID: {status.get('deallocation_id', '?')}")
            lines.append(f"  Asset: {status.get('asset', '?')}")
            lines.append(f"  Amount: {status.get('amount', '?')}")
            lines.append(f"  Status: {status.get('status', '?')}")
            lines.append("")
        return "\n".join(lines)
    except Exception as e:
        return f"Error: {e}"


def cmd_earn_strategies(earn: Optional[Earn]) -> str:
    """List available earn strategies."""
    if not earn:
        return "Error: API credentials required for this command."
    try:
        result = earn.list_earn_strategies()
        if not result or "items" not in result or not result.get("items"):
            return "No earn strategies available."

        lines = ["=== Earn Strategies ==="]
        for strat in result.get("items", []):
            lines.append(f"  Strategy: {strat.get('id', '?')}")
            lines.append(f"  Asset: {strat.get('asset', '?')}")
            apr = strat.get('apr_estimate', {}).get('high', '?')
            lines.append(f"  APR: {apr}")
            lines.append("")
        return "\n".join(lines)
    except Exception as e:
        return f"Error: {e}"


# ============ DEPOSITS (PRIVATE) ============

def cmd_deposits(funding: Optional[Funding], asset: Optional[str] = None, address: bool = False) -> str:
    """Get deposit methods or address."""
    if not funding:
        return "Error: API credentials required for this command."
    target_asset = asset or "BTC"
    try:
        if address:
            result = funding.get_deposit_address(asset=target_asset, method="")
            if not result:
                return f"No deposit address found for {target_asset}."

            lines = [f"=== Deposit Address for {target_asset} ==="]
            for addr in result:
                lines.append(f"  Address: {addr.get('address', '?')}")
                if addr.get('tag'):
                    lines.append(f"  Tag: {addr.get('tag')}")
            return "\n".join(lines)
        else:
            result = funding.get_deposit_methods(asset=target_asset)
            if not result:
                return "No deposit methods found."

            lines = [f"=== Deposit Methods ({target_asset}) ==="]
            for method in result:
                lines.append(f"  {method.get('method', '?'):20s}: {method.get('description', '?')}")
            return "\n".join(lines)
    except Exception as e:
        return f"Error: {e}"


# ============ MAIN ============

def main():
    parser = argparse.ArgumentParser(description="Kraken Crypto CLI")
    parser.add_argument("command", choices=[
        "balance", "balance-ex", "portfolio", "open-orders", "closed-orders", "orders", "trades", "query-trades",
        "open-positions", "ledger", "query-ledger", "volume",
        "earn", "earn-positions", "earn-status", "earn-dealloc-status", "earn-strategies",
        "ticker", "assets", "pairs", "ohlc", "depth", "recent-trades", "spreads", "status", "time",
        "deposits-methods", "deposits-address"
    ], help="Command to run")
    parser.add_argument("--asset", help="Filter by asset (for ledger, deposits)")
    parser.add_argument("--pair", help="Filter by trading pair")
    parser.add_argument("--limit", type=int, default=20, help="Limit results")
    parser.add_argument("--refid", help="Reference ID for query commands")
    parser.add_argument("--interval", type=int, default=1440, help="OHLC interval in minutes")
    parser.add_argument("--count", type=int, default=100, help="Order book/trades count")

    args = parser.parse_args()

    user, market, earn, funding = get_clients()

    if args.command == "balance":
        print(cmd_balance(user))
    elif args.command == "balance-ex":
        print(cmd_balance_ex(user))
    elif args.command == "portfolio":
        print(cmd_portfolio(user))
    elif args.command == "open-orders":
        print(cmd_open_orders(user))
    elif args.command == "closed-orders":
        print(cmd_closed_orders(user, args.limit))
    elif args.command == "orders":
        print(cmd_query_orders(user, args.refid))
    elif args.command == "trades":
        print(cmd_trades(user, args.limit))
    elif args.command == "query-trades":
        print(cmd_query_trades(user, args.refid))
    elif args.command == "open-positions":
        print(cmd_open_positions(user))
    elif args.command == "ledger":
        print(cmd_ledger(user, args.asset, args.limit))
    elif args.command == "query-ledger":
        print(cmd_query_ledger(user, args.refid))
    elif args.command == "volume":
        print(cmd_volume(user))
    elif args.command == "ticker":
        if not args.pair:
            print("Error: --pair required for ticker")
            sys.exit(1)
        print(cmd_ticker(market, args.pair))
    elif args.command == "assets":
        print(cmd_assets(market))
    elif args.command == "pairs":
        print(cmd_asset_pairs(market))
    elif args.command == "ohlc":
        if not args.pair:
            print("Error: --pair required for ohlc")
            sys.exit(1)
        print(cmd_ohlc(market, args.pair, args.interval))
    elif args.command == "depth":
        if not args.pair:
            print("Error: --pair required for depth")
            sys.exit(1)
        print(cmd_depth(market, args.pair, args.count))
    elif args.command == "recent-trades":
        if not args.pair:
            print("Error: --pair required for recent-trades")
            sys.exit(1)
        print(cmd_recent_trades(market, args.pair, args.count))
    elif args.command == "spreads":
        if not args.pair:
            print("Error: --pair required for spreads")
            sys.exit(1)
        print(cmd_spreads(market, args.pair, args.count))
    elif args.command == "status":
        print(cmd_status(market))
    elif args.command == "time":
        print(cmd_time())
    elif args.command == "earn":
        print(cmd_earn(earn, positions=False))
    elif args.command == "earn-positions":
        print(cmd_earn(earn, positions=True))
    elif args.command == "earn-status":
        print(cmd_earn_status(earn, args.refid))
    elif args.command == "earn-dealloc-status":
        print(cmd_earn_dealloc_status(earn, args.refid))
    elif args.command == "earn-strategies":
        print(cmd_earn_strategies(earn))
    elif args.command == "deposits-methods":
        print(cmd_deposits(funding, asset=args.asset, address=False))
    elif args.command == "deposits-address":
        if not args.asset:
            print("Error: --asset required for deposits-address")
            sys.exit(1)
        print(cmd_deposits(funding, asset=args.asset, address=True))


if __name__ == "__main__":
    main()
```

### kraken_cli.py

```python
#!/usr/bin/env python3
"""
Kraken Portfolio CLI - Smart Wrapper for Clawdbot

High-level commands with accurate portfolio calculations.
For raw API access, use kraken_api.py directly.

Usage:
    python kraken_cli.py <command> [--options]

Commands:
    # Portfolio (Smart Calculations)
    summary              - Complete portfolio overview (no double-counting)
    net-worth            - Total net worth calculation
    performance          - Returns vs deposits
    holdings             - Asset breakdown with current prices
    staking              - Staking positions and rewards

    # Pass-through to kraken_api.py
    api <command> [args] - Run any kraken_api.py command directly
"""

import os
import sys
import argparse
from datetime import datetime
from decimal import Decimal
from typing import Optional

# Import the API layer
from kraken_api import (
    get_clients,
    format_currency,
    cmd_balance,
    cmd_portfolio,
    cmd_earn,
    cmd_ticker,
    cmd_ledger,
)

from dotenv import load_dotenv
from kraken.spot import User, Market, Earn, Funding

# Load .env file from skill directory
skill_dir = os.path.dirname(os.path.abspath(__file__))
load_dotenv(os.path.join(skill_dir, ".env"))


def get_asset_prices(market: Market, pairs: list[str]) -> dict[str, float]:
    """Fetch current USD prices for a list of asset pairs."""
    prices = {}
    for pair in pairs:
        try:
            result = market.get_ticker(pair=pair)
            if result and pair in result:
                prices[pair] = float(result[pair].get("c", [0])[0])
        except Exception:
            pass
    return prices


def calculate_portfolio_summary(
    user: Optional[User],
    market: Market,
    earn: Optional[Earn],
) -> dict:
    """
    Calculate accurate portfolio summary without double-counting.

    Returns dict with:
    - main_equity: USD value of Main wallet (includes Auto Earn)
    - earn_wallet: USD value of Earn wallet (bonded/locked rewards)
    - total_net_worth: main_equity + earn_wallet
    - spot_balances: dict of asset -> quantity
    - staking_allocations: list of staking positions
    - total_staking_rewards: sum of all rewards earned
    """
    result = {
        "main_equity": 0.0,
        "earn_wallet": 0.0,
        "total_net_worth": 0.0,
        "free_margin": 0.0,
        "spot_balances": {},
        "staking_allocations": [],
        "total_staking_rewards": 0.0,
        "error": None,
    }

    if not user:
        result["error"] = "API credentials required"
        return result

    # Step 1: Get Trade Balance (Equity = Main wallet value)
    try:
        trade_balance = user.get_trade_balance(asset="USD")
        if trade_balance:
            result["main_equity"] = float(trade_balance.get("eb", 0))
            result["free_margin"] = float(trade_balance.get("mf", 0))
    except Exception as e:
        result["error"] = f"Trade balance error: {e}"
        return result

    # Step 2: Get Spot Balances (for breakdown)
    try:
        balances = user.get_account_balance()
        if balances:
            for asset, qty in balances.items():
                if float(qty) > 0:
                    result["spot_balances"][asset] = float(qty)
    except Exception:
        pass  # Non-critical

    # Step 3: Get Earn Allocations and classify by lock type
    # Kraken has two staking types:
    # - 'flex' (Auto Earn): Assets stay in Main wallet, included in Trade Balance
    # - 'bonded': Assets move to Earn wallet, NOT in Trade Balance
    if earn:
        try:
            # First get strategies to build lock_type map
            strategies = earn.list_earn_strategies()
            lock_types = {}
            for strat in strategies.get("items", []):
                lock_types[strat.get("id")] = strat.get("lock_type", {}).get("type", "unknown")

            # Now get allocations and classify
            earn_data = earn.list_earn_allocations(
                converted_asset="USD",
                hide_zero_allocations="true"
            )
            if earn_data:
                result["total_staking_rewards"] = float(earn_data.get("total_rewarded", 0))

                bonded_value = 0.0
                flex_value = 0.0

                for item in earn_data.get("items", []):
                    strat_id = item.get("strategy_id", "")
                    lock_type = lock_types.get(strat_id, "unknown")
                    is_bonded = lock_type == "bonded"

                    usd_value = float(item.get("amount_allocated", {}).get("total", {}).get("converted", 0))
                    rewards = float(item.get("total_rewarded", {}).get("converted", 0))

                    allocation = {
                        "asset": item.get("native_asset", "?"),
                        "amount": float(item.get("amount_allocated", {}).get("total", {}).get("native", 0)),
                        "usd_value": usd_value,
                        "rewards": rewards,
                        "lock_type": lock_type,
                        "is_bonded": is_bonded,
                    }
                    result["staking_allocations"].append(allocation)

                    if is_bonded:
                        bonded_value += usd_value
                    else:
                        flex_value += usd_value

                # Earn wallet = bonded staking (NOT in main equity)
                result["earn_wallet"] = bonded_value
                result["flex_value"] = flex_value

        except Exception:
            pass  # Non-critical

    # Step 4: Calculate Total (Main + Earn rewards)
    # Note: Earn wallet on dashboard shows accrued rewards not yet in Main
    result["total_net_worth"] = result["main_equity"] + result["earn_wallet"]

    return result


def cmd_summary() -> str:
    """Generate complete portfolio summary with accurate calculations."""
    user, market, earn, _ = get_clients()

    summary = calculate_portfolio_summary(user, market, earn)

    if summary["error"]:
        return f"Error: {summary['error']}"

    lines = []
    lines.append("=" * 50)
    lines.append("           KRAKEN PORTFOLIO SUMMARY")
    lines.append("=" * 50)
    lines.append("")

    # Total Net Worth
    lines.append("TOTAL NET WORTH")
    lines.append(f"  Main Wallet (Equity):    ${summary['main_equity']:,.2f}")
    lines.append(f"  Earn Wallet (Bonded):    ${summary['earn_wallet']:,.2f}")
    lines.append(f"  ─────────────────────────────────")
    lines.append(f"  TOTAL:                   ${summary['total_net_worth']:,.2f}")
    lines.append("")

    # Staking Positions - separate by type
    if summary["staking_allocations"]:
        bonded = [a for a in summary["staking_allocations"] if a.get("is_bonded")]
        flex = [a for a in summary["staking_allocations"] if not a.get("is_bonded")]

        if flex:
            lines.append("AUTO EARN (Flexible) - in Main Wallet")
            for alloc in sorted(flex, key=lambda x: x["usd_value"], reverse=True):
                if alloc["usd_value"] > 0.01:
                    lines.append(f"  {alloc['asset']:6s}: ${alloc['usd_value']:>10,.2f} "
                                f"(rewards: ${alloc['rewards']:,.2f})")
            lines.append("")

        if bonded:
            lines.append("BONDED STAKING - in Earn Wallet")
            for alloc in sorted(bonded, key=lambda x: x["usd_value"], reverse=True):
                if alloc["usd_value"] > 0.01:
                    lines.append(f"  {alloc['asset']:6s}: ${alloc['usd_value']:>10,.2f} "
                                f"(rewards: ${alloc['rewards']:,.2f})")
            lines.append("")

        lines.append(f"  Total Staking Rewards:   ${summary['total_staking_rewards']:,.2f}")
        lines.append("")

    # Spot Holdings
    if summary["spot_balances"]:
        lines.append("ASSET HOLDINGS")
        for asset, qty in sorted(summary["spot_balances"].items(), key=lambda x: x[1], reverse=True):
            # Mark staked assets
            is_staked = any(a["asset"] == asset.replace(".S", "") for a in summary["staking_allocations"])
            staked_marker = " (staked)" if ".S" in asset or is_staked else ""
            lines.append(f"  {asset:8s}: {qty:>12.6f}{staked_marker}")
        lines.append("")

    lines.append("=" * 50)
    lines.append(f"  Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    lines.append("=" * 50)

    return "\n".join(lines)


def cmd_net_worth() -> str:
    """Get just the net worth calculation."""
    user, market, earn, _ = get_clients()

    summary = calculate_portfolio_summary(user, market, earn)

    if summary["error"]:
        return f"Error: {summary['error']}"

    lines = [
        "=== NET WORTH ===",
        f"  Main Wallet:   ${summary['main_equity']:,.2f}",
        f"  Earn Wallet:   ${summary['earn_wallet']:,.2f}",
        f"  TOTAL:         ${summary['total_net_worth']:,.2f}",
    ]
    return "\n".join(lines)


def cmd_performance() -> str:
    """Calculate performance vs deposits."""
    user, market, earn, _ = get_clients()

    if not user:
        return "Error: API credentials required"

    # Get current portfolio value
    summary = calculate_portfolio_summary(user, market, earn)
    if summary["error"]:
        return f"Error: {summary['error']}"

    # Get deposit history from ledger
    total_deposits = 0.0
    total_withdrawals = 0.0

    try:
        ledger_result = user.get_ledgers_info()
        if ledger_result and "ledger" in ledger_result:
            for _, entry in ledger_result.get("ledger", {}).items():
                entry_type = entry.get("type", "")
                asset = entry.get("asset", "")
                amount = float(entry.get("amount", 0))

                # Only count fiat deposits/withdrawals
                if asset in ["ZUSD", "USD", "EUR", "ZEUR", "GBP"]:
                    if entry_type == "deposit":
                        total_deposits += abs(amount)
                    elif entry_type == "withdrawal":
                        total_withdrawals += abs(amount)
    except Exception as e:
        return f"Error reading ledger: {e}"

    net_investment = total_deposits - total_withdrawals
    current_value = summary["total_net_worth"]
    total_return = current_value - net_investment
    return_pct = (total_return / net_investment * 100) if net_investment > 0 else 0

    lines = [
        "=== PERFORMANCE ===",
        f"  Total Deposits:     ${total_deposits:,.2f}",
        f"  Total Withdrawals:  ${total_withdrawals:,.2f}",
        f"  Net Investment:     ${net_investment:,.2f}",
        "",
        f"  Current Value:      ${current_value:,.2f}",
        f"  Total Return:       ${total_return:+,.2f} ({return_pct:+.1f}%)",
        "",
        f"  Staking Rewards:    ${summary['total_staking_rewards']:,.2f}",
    ]
    return "\n".join(lines)


def cmd_holdings() -> str:
    """Show asset holdings with current USD values."""
    user, market, earn, _ = get_clients()

    if not user:
        return "Error: API credentials required"

    try:
        balances = user.get_account_balance()
        if not balances:
            return "No balance data."

        # Asset pair mapping for price lookups
        pair_map = {
            "XXBT": "XXBTZUSD",
            "XETH": "XETHZUSD",
            "SOL": "SOLUSD",
            "DOT": "DOTUSD",
            "SOL.S": "SOLUSD",
            "DOT.S": "DOTUSD",
            "SOL03.S": "SOLUSD",
            "DOT28.S": "DOTUSD",
        }

        lines = ["=== ASSET HOLDINGS ==="]
        lines.append(f"  {'Asset':<10} {'Quantity':>14} {'Price':>12} {'Value':>12}")
        lines.append("  " + "-" * 50)

        total_usd = 0.0

        for asset, qty in sorted(balances.items(), key=lambda x: float(x[1]), reverse=True):
            qty_float = float(qty)
            if qty_float <= 0:
                continue

            # Get price
            pair = pair_map.get(asset, f"{asset}USD")
            price = 0.0
            try:
                result = market.get_ticker(pair=pair)
                if result and pair in result:
                    price = float(result[pair].get("c", [0])[0])
            except Exception:
                pass

            value = qty_float * price
            total_usd += value

            price_str = f"${price:,.2f}" if price > 0 else "N/A"
            value_str = f"${value:,.2f}" if price > 0 else "N/A"

            lines.append(f"  {asset:<10} {qty_float:>14.6f} {price_str:>12} {value_str:>12}")

        lines.append("  " + "-" * 50)
        lines.append(f"  {'TOTAL':<10} {'':<14} {'':<12} ${total_usd:>11,.2f}")

        return "\n".join(lines)
    except Exception as e:
        return f"Error: {e}"


def cmd_staking() -> str:
    """Show staking positions and rewards."""
    user, market, earn, _ = get_clients()

    if not earn:
        return "Error: API credentials required"

    try:
        result = earn.list_earn_allocations(
            converted_asset="USD",
            hide_zero_allocations="true"
        )
        if not result or "items" not in result:
            return "No staking positions found."

        total_allocated = float(result.get("total_allocated", 0))
        total_rewarded = float(result.get("total_rewarded", 0))

        lines = ["=== STAKING POSITIONS ==="]
        lines.append(f"  Total Allocated: ${total_allocated:,.2f}")
        lines.append(f"  Total Rewards:   ${total_rewarded:,.2f}")
        lines.append("")

        for item in result.get("items", []):
            asset = item.get("native_asset", "?")
            amount = item.get("amount_allocated", {}).get("total", {}).get("native", "0")
            usd_value = float(item.get("amount_allocated", {}).get("total", {}).get("converted", 0))
            rewards = float(item.get("total_rewarded", {}).get("converted", 0))

            lines.append(f"  {asset}")
            lines.append(f"    Amount:  {amount}")
            lines.append(f"    Value:   ${usd_value:,.2f}")
            lines.append(f"    Rewards: ${rewards:,.2f}")
            lines.append("")

        return "\n".join(lines)
    except Exception as e:
        return f"Error: {e}"


def run_api_passthrough(args: list[str]) -> str:
    """Pass through to kraken_api.py for raw commands."""
    import subprocess
    api_script = os.path.join(skill_dir, "kraken_api.py")
    result = subprocess.run(
        ["python", api_script] + args,
        capture_output=True,
        text=True,
        cwd=skill_dir,
    )
    output = result.stdout + result.stderr
    return output.strip()


def main():
    # Handle high-level commands first
    high_level_cmds = {"summary", "net-worth", "performance", "holdings", "staking", "help", "-h", "--help"}

    if len(sys.argv) < 2:
        # Default to summary
        print(cmd_summary())
        return

    cmd = sys.argv[1].lower()

    # High-level commands with smart calculations
    if cmd == "summary":
        print(cmd_summary())
    elif cmd == "net-worth":
        print(cmd_net_worth())
    elif cmd == "performance":
        print(cmd_performance())
    elif cmd == "holdings":
        print(cmd_holdings())
    elif cmd == "staking":
        print(cmd_staking())
    elif cmd in ("help", "-h", "--help"):
        print(__doc__)
        print("\nFor raw API commands, pass them directly:")
        print("  python kraken_cli.py ticker --pair XXBTZUSD")
        print("  python kraken_cli.py balance")
        print("  python kraken_cli.py api <command> [args]  # explicit API call")

    # Pass-through to kraken_api.py for all other commands
    elif cmd == "api":
        # Explicit API passthrough
        print(run_api_passthrough(sys.argv[2:]))
    else:
        # Direct passthrough for backward compatibility
        print(run_api_passthrough(sys.argv[1:]))


if __name__ == "__main__":
    main()
```

### requirements.txt

```text
python-kraken-sdk>=1.2.0
python-dotenv>=1.0.0
```

