---
name: polymarket
description: "Interact with Polymarket US prediction markets. Use when the user wants to: browse/search prediction markets, check market prices and odds, view portfolio positions and balances, place or cancel trades, check order status, look up events or sports markets, or get market settlement info. Requires the polymarket-us Python package and optionally API keys for trading."
---

# Polymarket US

Trade and browse prediction markets via the Polymarket US API using the Python SDK.

## Setup

Ensure the SDK is installed:
```bash
pip install polymarket-us
```

API keys are needed only for trading/portfolio endpoints. Generate at https://polymarket.us/developer

Store credentials as environment variables:
- `POLYMARKET_KEY_ID` — API key UUID
- `POLYMARKET_SECRET_KEY` — Ed25519 private key (base64)

## Usage

Write and execute Python scripts using the `polymarket_us` SDK. For full API details, read [references/api_reference.md](references/api_reference.md).

### Public Data (no auth)

```python
from polymarket_us import PolymarketUS
client = PolymarketUS()

# Search markets
results = client.search.query({"query": "bitcoin", "limit": 5})

# Browse trending markets
markets = client.markets.list({"limit": 10, "orderBy": ["volumeNum"], "orderDirection": "desc"})

# Check price
bbo = client.markets.bbo("market-slug")

client.close()
```

### Trading (auth required)

```python
import os
from polymarket_us import PolymarketUS

client = PolymarketUS(
    key_id=os.environ["POLYMARKET_KEY_ID"],
    secret_key=os.environ["POLYMARKET_SECRET_KEY"],
)

# Check balance
balances = client.account.balances()

# View positions
positions = client.portfolio.positions()

# Preview then place order
preview = client.orders.preview({"request": {
    "marketSlug": "some-market",
    "intent": "ORDER_INTENT_BUY_LONG",
    "type": "ORDER_TYPE_LIMIT",
    "price": {"value": "0.55", "currency": "USD"},
    "quantity": 100,
}})

# Place order (ALWAYS confirm with user before executing)
order = client.orders.create({
    "marketSlug": "some-market",
    "intent": "ORDER_INTENT_BUY_LONG",
    "type": "ORDER_TYPE_LIMIT",
    "price": {"value": "0.55", "currency": "USD"},
    "quantity": 100,
    "tif": "TIME_IN_FORCE_GOOD_TILL_CANCEL",
})

client.close()
```

## Key Rules

1. **Always preview orders before placing** — show the user what they're about to trade
2. **Always confirm with the user before placing any order** — never auto-trade
3. **Price is always the YES side** — to buy NO at $0.40, set price to $0.60 (1.00 - 0.40)
4. **In market slugs**: first team = YES, second team = NO
5. **Valid price range**: 0.001 to 0.999
6. **Handle errors gracefully** — catch `AuthenticationError`, `BadRequestError`, `RateLimitError`, etc.

## Formatting Results

When presenting market data to the user:
- Show market title/question clearly
- Display YES/NO prices as percentages (e.g., 55¢ = 55% implied probability)
- For positions, show P&L and current value
- Keep it conversational — this is prediction markets, make it fun

## [Additional Markdown]

### references/api_reference.md

# Polymarket US API Reference

## Base URLs

- **Public data (no auth):** `https://gateway.polymarket.us`
- **Trading (auth required):** `https://api.polymarket.us`

## Authentication

Ed25519 signature auth. Required headers for `api.polymarket.us`:

| Header | Description |
|--------|-------------|
| `X-PM-Access-Key` | API key ID (UUID) |
| `X-PM-Timestamp` | Unix timestamp in milliseconds |
| `X-PM-Signature` | Base64-encoded Ed25519 signature of `timestamp + method + path` |

The Python SDK handles this automatically when configured with `key_id` and `secret_key`.

## Python SDK Quick Reference

```python
from polymarket_us import PolymarketUS

# Public (no auth needed)
client = PolymarketUS()

# Authenticated
client = PolymarketUS(key_id="...", secret_key="...")
```

### Events
- `client.events.list({"limit": 10, "active": True})` — list events with filters
- `client.events.retrieve(event_id)` — get event by ID
- `client.events.retrieve_by_slug("super-bowl-2025")` — get event by slug

### Markets
- `client.markets.list({"limit": 10})` — list markets with filters
- `client.markets.retrieve(market_id)` — get market by ID
- `client.markets.retrieve_by_slug("btc-100k")` — get market by slug
- `client.markets.book("btc-100k")` — full order book
- `client.markets.bbo("btc-100k")` — best bid/offer (lightweight)
- `client.markets.settlement("market-slug")` — settlement price

### Search
- `client.search.query({"query": "bitcoin", "limit": 10})` — full-text search

### Series & Sports
- `client.series.list()` / `client.series.retrieve(id)`
- `client.sports.list()` / `client.sports.teams()`

### Account (auth required)
- `client.account.balances()` — buying power, asset values, pending

### Portfolio (auth required)
- `client.portfolio.positions()` — all positions (filter with `{"market": "slug"}`)
- `client.portfolio.activities()` — trades, resolutions, deposits/withdrawals

### Orders (auth required)
- `client.orders.list()` — open orders
- `client.orders.retrieve(order_id)` — specific order
- `client.orders.create({...})` — place order
- `client.orders.preview({...})` — preview before placing
- `client.orders.cancel(order_id)` — cancel specific order
- `client.orders.cancel_all()` — cancel all open orders
- `client.orders.modify(order_id, {...})` — modify existing order
- `client.orders.close_position({"marketSlug": "..."})` — close position

## Order Create Parameters

```python
client.orders.create({
    "marketSlug": "btc-100k-2025",
    "intent": "ORDER_INTENT_BUY_LONG",      # BUY_LONG, SELL_LONG, BUY_SHORT, SELL_SHORT
    "type": "ORDER_TYPE_LIMIT",              # LIMIT or MARKET
    "price": {"value": "0.55", "currency": "USD"},  # always YES side price
    "quantity": 100,                          # shares
    "tif": "TIME_IN_FORCE_GOOD_TILL_CANCEL", # GTC, GTD, IOC, FOK
})
```

### Order Intents
| Intent | Meaning |
|--------|---------|
| `ORDER_INTENT_BUY_LONG` | Buy YES shares |
| `ORDER_INTENT_SELL_LONG` | Sell YES shares |
| `ORDER_INTENT_BUY_SHORT` | Buy NO shares |
| `ORDER_INTENT_SELL_SHORT` | Sell NO shares |

### Price Rules
- `price.value` ALWAYS refers to the YES (long) side price
- To buy NO at price X, set `price.value = 1.00 - X`
- Valid range: 0.001 to 0.999
- In market slugs: first team = YES, second team = NO

### Order States
`PENDING_NEW → PARTIALLY_FILLED → FILLED` or `→ CANCELED / REJECTED / EXPIRED`

## Market List Filters
- `limit`, `offset`, `orderBy` (volumeNum, liquidityNum, createdAt), `orderDirection`
- `active`, `closed`, `archived` (booleans)
- `liquidityNumMin/Max`, `volumeNumMin/Max`
- `startDateMin/Max`, `endDateMin/Max`
- `tagId`, `relatedTags`, `cyom`, `gameId`, `sportsMarketTypes`

## Event List Filters
- `limit`, `offset`, `orderBy` (volume, liquidity, startTime), `orderDirection`
- `active`, `closed`, `archived`, `featured` (booleans)
- `tagId`, `tagSlug`, `relatedTags`, `seriesId`
- `eventDate` (YYYY-MM-DD), `eventWeek`

## Search Filters
- `query`, `limit`, `page`, `seriesIds`, `marketType`
- `startTimeMin/Max`, `closedTimeMin/Max`, `status` (active/closed/upcoming)

## Error Types
| Exception | Description |
|-----------|-------------|
| `AuthenticationError` | Invalid/missing credentials |
| `BadRequestError` | Invalid parameters |
| `NotFoundError` | Resource not found |
| `RateLimitError` | Rate limited |
| `APITimeoutError` | Timeout |
| `APIConnectionError` | Network error |


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "tyhouch",
  "slug": "polymarket-sdk",
  "displayName": "polymarket-sdk",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771286035906,
    "commit": "https://github.com/openclaw/skills/commit/7b03aa24f81bc54f9df4835adaef1c7cf93bf168"
  },
  "history": []
}
```

