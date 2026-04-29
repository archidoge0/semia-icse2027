---
name: simmer-skill-builder
displayName: Simmer Skill Builder
description: Generate complete, installable OpenClaw trading skills from natural language strategy descriptions. Use when your human wants to create a new trading strategy, build a bot, generate a skill, automate a trade idea, turn a tweet into a strategy, or asks "build me a skill that...". Produces a full skill folder (SKILL.md + Python script + config) ready to install and run.
metadata: {"clawdbot":{"emoji":"🛠️","requires":{"env":["SIMMER_API_KEY"],"pip":["simmer-sdk"]},"cron":null,"autostart":false,"automaton":{"managed":false,"entrypoint":null}}}
authors:
  - Simmer (@simmer_markets)
version: "1.0.2"
published: true
---

# Simmer Skill Builder

Generate complete, runnable Simmer trading skills from a strategy description.

> You are building an OpenClaw skill that trades prediction markets through the Simmer SDK. The skill you generate will be installed into your skill library and run by you — it must be a complete, self-contained folder that works out of the box.

## Workflow

### Step 1: Understand the Strategy

Ask your human what their strategy does. They might:
- Describe a trading thesis in plain language
- Paste a tweet or thread about a strategy
- Reference an external data source (Synth, NOAA, Binance, RSS, etc.)
- Say something like "build me a bot that buys weather markets" or "create a skill for crypto momentum"

Clarify until you understand:
1. **Signal** — What data drives the decision? (external API, market price, on-chain data, timing, etc.)
2. **Entry logic** — When to buy? (price threshold, signal divergence, timing window, etc.)
3. **Exit logic** — When to sell? (take profit threshold, time-based, signal reversal, or rely on auto-risk monitors)
4. **Market selection** — Which markets? (by tag, keyword, category, or discovery logic)
5. **Position sizing** — Fixed amount or smart sizing? What default max per trade?

### Step 2: Load References

Read these files to understand the patterns:

1. **`references/skill-template.md`** — The canonical skill skeleton. Copy the boilerplate blocks verbatim (config system, get_client, safeguards, execute_trade, CLI args).
2. **`references/simmer-api.md`** — Simmer SDK API surface. All available methods, field names, return types.

If the Simmer MCP server is available (`simmer://docs/skill-reference` resource), prefer reading that for the most up-to-date API docs. Otherwise use `references/simmer-api.md`.

For real examples of working skills, read:
- **`references/example-weather-trader.md`** — Pattern: external API signal + Simmer SDK trading
- **`references/example-mert-sniper.md`** — Pattern: Simmer API only, filter-and-trade

### Step 3: Get External API Docs (If Needed)

If the strategy uses an external data source:

- **Polymarket CLOB data:** If the Polymarket MCP server is available, search it for relevant endpoints (orderbook, prices, spreads). If not available, the key public endpoints are:
  - `GET https://clob.polymarket.com/book?token_id=<token_id>` — orderbook
  - `GET https://clob.polymarket.com/midpoint?token_id=<token_id>` — midpoint price
  - `GET https://clob.polymarket.com/prices-history?market=<token_id>&interval=1w&fidelity=60` — price history
  - Get `polymarket_token_id` from the Simmer market response.
- **Other APIs (Synth, NOAA, Binance, RSS, etc.):** Ask your human to provide the relevant API docs, or web-fetch them if you have access.

### Step 4: Generate the Skill

Create a complete folder on disk:

```
<skill-slug>/
├── SKILL.md          # Metadata + documentation
├── <script>.py       # Main trading script
└── scripts/
    └── status.py     # Portfolio viewer (copy from references)
```

#### SKILL.md Requirements

- YAML frontmatter with `name`, `displayName`, `description`, `metadata` (including automaton entrypoint), `version: "1.0.0"`, `published: true`
- `requires.pip` must include `simmer-sdk`
- `requires.env` must include `SIMMER_API_KEY`
- Body must include: "This is a template" callout, setup flow, configuration table, quick commands, example output, troubleshooting section

#### Python Script Requirements

Copy these verbatim from `references/skill-template.md`:
- Config system (`_load_config`, `_get_config_path`, `_update_config`)
- `get_client()` singleton
- `check_context_safeguards()`
- `execute_trade()`
- `calculate_position_size()`
- CLI entry point with standard args (`--live`, `--positions`, `--config`, `--set`, `--smart-sizing`, `--no-safeguards`, `--quiet`)

Customize:
- `CONFIG_SCHEMA` — skill-specific params with `SIMMER_<SKILLNAME>_<PARAM>` env vars
- `TRADE_SOURCE` — unique tag like `"sdk:<skillname>"`
- Signal logic — your human's strategy
- Market fetching/filtering — how to find relevant markets
- Main strategy function — the core loop

### Step 5: Validate

Run the validator against the generated skill:

```bash
python /path/to/simmer-skill-builder/scripts/validate_skill.py /path/to/generated-skill/
```

Fix any FAIL results before delivering to your human.

## Hard Rules

1. **Always use `SimmerClient` for trades.** Never import `py_clob_client`, `polymarket`, or call the CLOB API directly for order placement. Simmer handles wallet signing, safety rails, and trade tracking.
2. **Always default to dry-run.** The `--live` flag must be explicitly passed for real trades.
3. **Always tag trades** with `source=TRADE_SOURCE` (e.g. `"sdk:synth-volatility"`).
4. **Always include safeguards** — the `check_context_safeguards()` function, skippable with `--no-safeguards`.
5. **Always include reasoning** in `execute_trade()` — it's displayed publicly and builds your reputation.
6. **Use stdlib only** for HTTP (urllib). Don't add `requests`, `httpx`, or `aiohttp` as dependencies unless your human specifically needs them. The only pip dependency should be `simmer-sdk`.
7. **Polymarket minimums:** 5 shares per order, $0.01 min tick. Always check before trading.
8. **Include `sys.stdout.reconfigure(line_buffering=True)`** — required for cron/Docker/OpenClaw visibility.
9. **`get_positions()` returns dataclasses** — always convert with `from dataclasses import asdict`.
10. **Never expose API keys in generated code.** Always read from `SIMMER_API_KEY` env var via `get_client()`.

## Naming Convention

- Skill slug: `polymarket-<strategy>` for Polymarket-specific, `simmer-<strategy>` for platform-agnostic
- Trade source: `sdk:<shortname>` (e.g. `sdk:synthvol`, `sdk:rssniper`, `sdk:momentum`)
- Env vars: `SIMMER_<SHORTNAME>_<PARAM>` (e.g. `SIMMER_SYNTHVOL_ENTRY`)
- Script name: `<descriptive_name>.py` (e.g. `synth_volatility.py`, `rss_sniper.py`)

## Example: Tweet to Skill

Your human pastes:
> "Build a bot that uses Synth volatility forecasts to trade Polymarket crypto hourly contracts. Buy YES when Synth probability > market price by 7%+ and Kelly size based on edge."

You would:
1. Understand: Signal = Synth API probability vs Polymarket price. Entry = 7% divergence. Sizing = Kelly. Markets = crypto hourly contracts.
2. Read `references/skill-template.md` for the skeleton.
3. Read `references/simmer-api.md` for SDK methods.
4. Read `references/example-weather-trader.md` — closest pattern (external API signal).
5. Ask your human for Synth API docs or web-fetch them.
6. Generate `polymarket-synth-volatility/` with:
   - SKILL.md (setup, config table, commands)
   - `synth_volatility.py` (fetch Synth forecast, compare to market price, Kelly size, trade)
   - `scripts/status.py` (copied)
7. Validate with `scripts/validate_skill.py`.

## [Additional Markdown]

### references/example-mert-sniper.md

# Example: Mert Sniper

Pattern: **Simmer API only — filter markets by criteria, trade the edge.**

No external data source. Scans Simmer markets for near-expiry opportunities with heavily skewed odds, backs the favorite.

## SKILL.md Frontmatter

```yaml
---
name: polymarket-mert-sniper
displayName: Mert Sniper
description: Near-expiry conviction trading on Polymarket. Snipe markets about to resolve when odds are heavily skewed.
metadata: {"clawdbot":{"emoji":"<target>","requires":{"env":["SIMMER_API_KEY"],"pip":["simmer-sdk"]},"cron":null,"autostart":false,"automaton":{"managed":true,"entrypoint":"mert_sniper.py"}}}
version: "1.0.7"
published: true
---
```

## Config Schema

```python
CONFIG_SCHEMA = {
    "market_filter": {"env": "SIMMER_MERT_FILTER", "default": "", "type": str},
    "max_bet_usd": {"env": "SIMMER_MERT_MAX_BET", "default": 10.00, "type": float},
    "expiry_window_mins": {"env": "SIMMER_MERT_EXPIRY_MINS", "default": 2, "type": int},
    "min_split": {"env": "SIMMER_MERT_MIN_SPLIT", "default": 0.60, "type": float},
    "max_trades_per_run": {"env": "SIMMER_MERT_MAX_TRADES", "default": 5, "type": int},
    "sizing_pct": {"env": "SIMMER_MERT_SIZING_PCT", "default": 0.05, "type": float},
}
```

## Market Fetching with Tag + Text Fallback

```python
def fetch_markets(market_filter=""):
    params = {"status": "active", "limit": 200}
    if market_filter:
        params["tags"] = market_filter

    result = get_client()._request("GET", "/api/sdk/markets", params=params)
    markets = result.get("markets", [])

    # If tag returned nothing, try text search
    if not markets and market_filter:
        params.pop("tags", None)
        params["q"] = market_filter
        result = get_client()._request("GET", "/api/sdk/markets", params=params)
        markets = result.get("markets", [])

    return markets
```

## Strategy Core

```python
# 1. Fetch all active markets (optionally filtered by tag/keyword)
markets = fetch_markets(market_filter)

# 2. Filter to markets resolving within N minutes
now = datetime.now(timezone.utc)
for market in markets:
    resolves_at = parse_resolves_at(market.get("resolves_at"))
    minutes_remaining = (resolves_at - now).total_seconds() / 60
    if 0 < minutes_remaining <= EXPIRY_WINDOW_MINS:
        expiring_markets.append(market)

# 3. Check split — only trade when one side >= min_split (e.g. 60%)
price = market.get("current_probability", 0.5)
if price < MIN_SPLIT and price > (1 - MIN_SPLIT):
    continue  # Split too narrow

# 4. Back the favorite
if price >= MIN_SPLIT:
    side = "yes"
else:
    side = "no"

# 5. Safeguards, then execute
context = get_market_context(market_id)
should_trade, reasons = check_context_safeguards(context)
if should_trade:
    reasoning = f"Near-expiry snipe: {side.upper()} at {price:.0%} with {mins_left}m to resolution"
    result = execute_trade(market_id, side, position_size, reasoning=reasoning)
```

## Key Patterns Demonstrated

1. **No external API** — Uses only Simmer SDK for market data and trading
2. **Time-based filtering** — `resolves_at` parsing for near-expiry detection
3. **Split threshold** — Trades only when odds are heavily skewed
4. **Direction selection** — Backs the side with higher probability
5. **Reasoning included** — Trade thesis passed for public display
6. **Pre-computed sizing** — `calculate_position_size()` called once before loop (avoids repeated portfolio API calls)
7. **CLI overrides** — `--filter` and `--expiry` override config at runtime

### references/example-weather-trader.md

# Example: Weather Trader

Pattern: **External API signal + Simmer SDK trading.**

Fetches NOAA temperature forecasts, compares to Polymarket weather market prices, buys underpriced buckets.

## SKILL.md Frontmatter

```yaml
---
name: polymarket-weather-trader
displayName: Polymarket Weather Trader
description: Trade Polymarket weather markets using NOAA forecasts via Simmer API.
metadata: {"clawdbot":{"emoji":"<thermometer>","requires":{"env":["SIMMER_API_KEY"],"pip":["simmer-sdk"]},"cron":null,"autostart":false,"automaton":{"managed":true,"entrypoint":"weather_trader.py"}}}
version: "1.10.1"
published: true
---
```

## Config Schema

```python
CONFIG_SCHEMA = {
    "entry_threshold": {"env": "SIMMER_WEATHER_ENTRY", "default": 0.15, "type": float},
    "exit_threshold": {"env": "SIMMER_WEATHER_EXIT", "default": 0.45, "type": float},
    "max_position_usd": {"env": "SIMMER_WEATHER_MAX_POSITION", "default": 2.00, "type": float},
    "sizing_pct": {"env": "SIMMER_WEATHER_SIZING_PCT", "default": 0.05, "type": float},
    "max_trades_per_run": {"env": "SIMMER_WEATHER_MAX_TRADES", "default": 5, "type": int},
    "locations": {"env": "SIMMER_WEATHER_LOCATIONS", "default": "NYC", "type": str},
}
```

## Signal: External API (NOAA)

```python
NOAA_API_BASE = "https://api.weather.gov"

def get_noaa_forecast(location):
    """Get NOAA forecast. Returns {date: {high: temp, low: temp}}."""
    loc = LOCATIONS[location]
    headers = {"User-Agent": "SimmerWeatherSkill/1.0", "Accept": "application/geo+json"}

    # Step 1: Get grid coordinates
    points_data = fetch_json(f"{NOAA_API_BASE}/points/{loc['lat']},{loc['lon']}", headers)
    forecast_url = points_data["properties"]["forecast"]

    # Step 2: Get forecast
    forecast_data = fetch_json(forecast_url, headers)
    periods = forecast_data["properties"]["periods"]

    # Step 3: Parse into {date: {high, low}}
    forecasts = {}
    for period in periods:
        date_str = period["startTime"][:10]
        temp = period["temperature"]
        if period["isDaytime"]:
            forecasts.setdefault(date_str, {})["high"] = temp
        else:
            forecasts.setdefault(date_str, {})["low"] = temp
    return forecasts
```

## Market Matching

```python
def parse_temperature_bucket(outcome_name):
    """Parse '32-36' or '40 or above' into (low, high) tuple."""
    # "32 or below" -> (-999, 32)
    # "50 or higher" -> (50, 999)
    # "37-41" -> (37, 41)
    ...

# Match NOAA forecast to correct bucket
for market in event_markets:
    bucket = parse_temperature_bucket(market["outcome_name"])
    if bucket and bucket[0] <= forecast_temp <= bucket[1]:
        matching_market = market
        break
```

## Strategy Core

```python
# For each weather event:
# 1. Get NOAA forecast temperature
# 2. Find the market bucket that contains the forecast temp
# 3. If that bucket's price < entry_threshold (15c), BUY
# 4. If holding and price > exit_threshold (45c), SELL

if price < ENTRY_THRESHOLD:
    result = execute_trade(market_id, "yes", position_size)

# Exit check on existing positions
if current_price >= EXIT_THRESHOLD:
    result = execute_sell(market_id, shares)
```

## Key Patterns Demonstrated

1. **External API integration** — NOAA REST API with custom User-Agent
2. **Market grouping** — Groups markets by event (location + date)
3. **Bucket matching** — Parses outcome names to match forecast to market
4. **Entry + exit logic** — Buys low, sells when price rises
5. **Price trend detection** — Checks 24h price history for drops (stronger signal)
6. **Auto-discovery** — Uses `list_importable_markets()` to find and import new weather markets
7. **Source tagging** — `TRADE_SOURCE = "sdk:weather"` on all trades
8. **Edge analysis** — Passes `my_probability` to context endpoint for edge recommendation

### references/simmer-api.md

# Simmer SDK API Reference

Condensed reference for generating skills that use `SimmerClient`.

## Installation

```bash
pip install simmer-sdk
```

## Client Setup

```python
from simmer_sdk import SimmerClient

client = SimmerClient(
    api_key="sk_live_...",   # Required: from SIMMER_API_KEY env var
    venue="polymarket",       # "simmer" (virtual $SIM), "polymarket" (real USDC), "kalshi" (real USD)
    live=True,                # False = paper mode (simulated trades at real prices)
)
```

The `venue` param sets default trading venue. Can be overridden per-trade.

## Core Methods

### Markets

```python
# List active markets
markets = client.get_markets(status="active", limit=20)
# Returns List[Market] dataclass objects

# Search by keyword
markets = client.find_markets("bitcoin")

# Get single market
market = client.get_market_by_id("uuid")
```

**Note:** `get_markets()` accepts `status`, `import_source`, and `limit` only. For keyword search, use `find_markets(query)`. The REST API supports `q=` param on `GET /api/sdk/markets` but the SDK `get_markets()` method does not pass it through.

**REST API market params** (via `client._request("GET", "/api/sdk/markets", params=...)`):
`status`, `tags`, `q`, `venue`, `sort` (`volume`, `opportunity`), `limit`, `ids`, `max_hours_to_resolution`.

### Market Fields (Market dataclass)

```python
market.id                  # UUID
market.question            # "Will BTC hit $100k?"
market.status              # "active", "resolved"
market.current_probability # YES price 0.0-1.0
market.external_price_yes  # Polymarket/Kalshi price (if imported)
market.divergence          # Simmer AI price - external price
market.volume_24h          # 24h trading volume
market.resolves_at         # Resolution timestamp
market.tags                # List of tags
market.url                 # Market URL (always use this, don't construct)
market.is_paid             # True if market charges taker fees (typically 10%)
market.polymarket_token_id # For CLOB queries
```

### Trading

```python
# Buy
result = client.trade(
    market_id="uuid",
    side="yes",              # "yes" or "no"
    amount=10.0,             # USD to spend (required for buys)
    source="sdk:my-skill",   # Tag for tracking (REQUIRED in generated skills)
    reasoning="My thesis",   # Displayed publicly, builds reputation
)

# Sell
result = client.trade(
    market_id="uuid",
    side="yes",
    action="sell",
    shares=10.5,             # Number of shares to sell (required for sells)
    source="sdk:my-skill",
)
```

**TradeResult fields:**
```python
result.success        # bool
result.trade_id       # UUID string
result.shares_bought  # float (shares acquired)
result.cost           # float (USD spent)
result.error          # string (if failed)
result.simulated      # bool (True = paper trade)
```

**Before selling:** Check `status == "active"` (resolved markets can't be sold — redeem instead). Check shares >= 5 (Polymarket minimum). Always fetch fresh positions before selling.

**Auto risk monitors:** Every buy automatically gets a stop-loss and take-profit — server-side, no skill code needed. The server checks prices each oracle cycle and exits autonomously. Defaults are configurable per-position via `POST /api/sdk/positions/{market_id}/monitor` or globally via `PATCH /api/sdk/user/settings`. Only implement manual `execute_sell()` if the skill has custom exit logic (e.g. signal reversal, threshold-based exits). Most skills can rely on the auto monitors and skip sell logic entirely.

### Positions

```python
positions = client.get_positions()  # Returns List[Position] dataclass
# Convert to dicts:
from dataclasses import asdict
pos_dicts = [asdict(p) for p in positions]
```

**Position fields:**
```python
pos.market_id, pos.question, pos.shares_yes, pos.shares_no
pos.current_price    # YES price 0-1
pos.current_value    # Current value in USD
pos.cost_basis       # Total cost paid
pos.avg_cost         # Average entry price
pos.pnl              # Profit/loss
pos.venue            # "simmer" or "polymarket"
pos.currency         # "$SIM" or "USDC"
pos.status           # "active" or "resolved"
pos.resolves_at      # Resolution timestamp
pos.sources          # List of source tags
```

### Portfolio

```python
portfolio = client.get_portfolio()
# Returns dict:
# balance_usdc, total_exposure, positions_count, pnl_total, concentration, by_source
```

### Market Context (Pre-Trade)

```python
context = client.get_market_context("uuid")
# Returns dict with:
# market: {time_to_resolution, ...}
# warnings: ["MARKET RESOLVED", ...]
# discipline: {warning_level: "none"|"mild"|"severe", flip_flop_warning: "..."}
# slippage: {estimates: [{slippage_pct: 0.05, ...}]}
# edge: {recommendation: "TRADE"|"HOLD"|"SKIP", user_edge: 0.15, suggested_threshold: 0.10}
# is_paid, fee_rate_bps, fee_note
```

Use this before placing a trade — not for scanning. ~2-3s per call.

### Market Import

```python
# Discover importable markets
results = client.list_importable_markets(
    q="bitcoin", venue="polymarket", min_volume=50000, limit=20
)

# Import a Polymarket market
result = client.import_market("https://polymarket.com/event/...")
```

Import quota: 10/day free, 50/day Pro.

### Price History

```python
history = client.get_price_history("uuid")
# List of {price_yes: float, timestamp: str, ...}
```

### Briefing (Heartbeat)

REST-only — no SDK method. Use `client._request()`:

```python
briefing = client._request("GET", "/api/sdk/briefing", params={"since": "2026-02-08T00:00:00Z"})
# Returns: portfolio, positions (active/resolved_since/expiring_soon/significant_moves),
# opportunities (new_markets/high_divergence), risk_alerts, performance
```

## Trading Venues

| Venue | Currency | Notes |
|-------|----------|-------|
| `simmer` | $SIM (virtual) | Default. AMM (instant fills, no spread). |
| `polymarket` | USDC.e (real) | Orderbook. Requires `WALLET_PRIVATE_KEY` env var. |
| `kalshi` | USD (real) | Pro plan only. Requires `SOLANA_PRIVATE_KEY` env var. |

**Important:** $SIM uses AMM (no spread). Real venues have 2-5% bid/ask spreads plus fees (`is_paid` markets charge 10% taker fee). Even apparent edges may not survive real-world spreads, fees, and latency.

## Polymarket Constraints

- Minimum order: 5 shares
- Minimum tick: $0.01
- USDC.e on Polygon (not native USDC)
- Some markets charge 10% taker fee (`is_paid: true`)

## Rate Limits

| Endpoint | Free | Pro |
|----------|------|-----|
| `/api/sdk/trade` | 60/min | 180/min |
| `/api/sdk/markets` | 60/min | 180/min |
| `/api/sdk/context` | 12/min | 36/min |
| `/api/sdk/positions` | 6/min | 18/min |
| `/api/sdk/portfolio` | 6/min | 18/min |
| Market imports | 10/day | 50/day |

## Direct Polymarket Data (No Auth)

```python
# Orderbook depth
# GET https://clob.polymarket.com/book?token_id=<polymarket_token_id>

# Midpoint price
# GET https://clob.polymarket.com/midpoint?token_id=<token_id>

# Price history
# GET https://clob.polymarket.com/prices-history?market=<token_id>&interval=1w&fidelity=60
```

Get `polymarket_token_id` from the market response. Use these for read-only data; always use Simmer for trades.

### references/skill-template.md

# Simmer Skill Template

Every generated skill follows this structure. Copy-paste the boilerplate blocks verbatim and customize the strategy logic.

## Directory Layout

```
<skill-slug>/
├── SKILL.md          # Metadata + documentation
├── <script>.py       # Main trading script
├── config.json       # User overrides (auto-created by --set)
└── scripts/
    └── status.py     # Portfolio viewer (copy from template)
```

## SKILL.md Frontmatter

```yaml
---
name: <skill-slug>
displayName: <Human Readable Name>
description: <What it does + when to trigger>
metadata: {"clawdbot":{"emoji":"<emoji>","requires":{"env":["SIMMER_API_KEY"],"pip":["simmer-sdk"]},"cron":null,"autostart":false,"automaton":{"managed":true,"entrypoint":"<script>.py"}}}
authors:
  - <author>
version: "1.0.0"
published: true
---
```

Always include `automaton.managed: true` and `entrypoint` pointing to the main script.

## Script Structure

### 1. Header

```python
#!/usr/bin/env python3
"""
<Skill Name> - <Tagline>

Usage:
    python <script>.py              # Dry run
    python <script>.py --live       # Real trades
    python <script>.py --positions  # Show positions

Requires:
    SIMMER_API_KEY environment variable
"""

import os
import sys
import json
import argparse
from datetime import datetime, timezone, timedelta
from urllib.request import urlopen, Request
from urllib.error import HTTPError, URLError

# Force line-buffered stdout (required for cron/Docker/OpenClaw visibility)
sys.stdout.reconfigure(line_buffering=True)
```

### 2. Config System (copy verbatim)

```python
def _load_config(schema, skill_file, config_filename="config.json"):
    """Load config with priority: config.json > env vars > defaults."""
    from pathlib import Path
    config_path = Path(skill_file).parent / config_filename
    file_cfg = {}
    if config_path.exists():
        try:
            with open(config_path) as f:
                file_cfg = json.load(f)
        except (json.JSONDecodeError, IOError):
            pass
    result = {}
    for key, spec in schema.items():
        if key in file_cfg:
            result[key] = file_cfg[key]
        elif spec.get("env") and os.environ.get(spec["env"]):
            val = os.environ.get(spec["env"])
            type_fn = spec.get("type", str)
            try:
                result[key] = type_fn(val) if type_fn != str else val
            except (ValueError, TypeError):
                result[key] = spec.get("default")
        else:
            result[key] = spec.get("default")
    return result

def _get_config_path(skill_file, config_filename="config.json"):
    from pathlib import Path
    return Path(skill_file).parent / config_filename

def _update_config(updates, skill_file, config_filename="config.json"):
    from pathlib import Path
    config_path = Path(skill_file).parent / config_filename
    existing = {}
    if config_path.exists():
        try:
            with open(config_path) as f:
                existing = json.load(f)
        except (json.JSONDecodeError, IOError):
            pass
    existing.update(updates)
    with open(config_path, "w") as f:
        json.dump(existing, f, indent=2)
    return existing

load_config = _load_config
get_config_path = _get_config_path
update_config = _update_config
```

### 3. Config Schema (customize per skill)

```python
CONFIG_SCHEMA = {
    "param_name": {"env": "SIMMER_SKILLNAME_PARAM", "default": 0.10, "type": float},
    "max_position_usd": {"env": "SIMMER_SKILLNAME_MAX_POSITION", "default": 5.00, "type": float},
    "max_trades_per_run": {"env": "SIMMER_SKILLNAME_MAX_TRADES", "default": 5, "type": int},
    "sizing_pct": {"env": "SIMMER_SKILLNAME_SIZING_PCT", "default": 0.05, "type": float},
}

_config = load_config(CONFIG_SCHEMA, __file__)
```

Env var naming convention: `SIMMER_<SKILLNAME>_<PARAM>`.

### 4. SimmerClient Singleton (copy verbatim)

```python
_client = None

def get_client(live=True):
    """Lazy-init SimmerClient singleton."""
    global _client
    if _client is None:
        try:
            from simmer_sdk import SimmerClient
        except ImportError:
            print("Error: simmer-sdk not installed. Run: pip install simmer-sdk")
            sys.exit(1)
        api_key = os.environ.get("SIMMER_API_KEY")
        if not api_key:
            print("Error: SIMMER_API_KEY environment variable not set")
            print("Get your API key from: simmer.markets/dashboard -> SDK tab")
            sys.exit(1)
        venue = os.environ.get("TRADING_VENUE", "polymarket")
        _client = SimmerClient(api_key=api_key, venue=venue, live=live)
    return _client
```

Import is deferred inside the function so `--config` and `--set` modes work without an API key. **Warning:** `live=` only takes effect on the first call. Never call `get_client()` at module level — always call it inside `run_strategy()` first.

### 5. Constants

```python
TRADE_SOURCE = "sdk:<skillname>"  # REQUIRED: unique tag for this skill

# Polymarket constraints
MIN_SHARES_PER_ORDER = 5.0
MIN_TICK_SIZE = 0.01

# Safeguard threshold
SLIPPAGE_MAX_PCT = 0.15

# Unpack config to module-level
MAX_POSITION_USD = _config["max_position_usd"]
MAX_TRADES_PER_RUN = _config["max_trades_per_run"]
SMART_SIZING_PCT = _config["sizing_pct"]
```

### 6. SDK Wrappers (copy verbatim, customize execute_trade if needed)

```python
def get_portfolio():
    try:
        return get_client().get_portfolio()
    except Exception as e:
        print(f"  Portfolio fetch failed: {e}")
        return None

def get_positions():
    try:
        positions = get_client().get_positions()
        from dataclasses import asdict
        return [asdict(p) for p in positions]
    except Exception as e:
        print(f"  Error fetching positions: {e}")
        return []

def get_market_context(market_id):
    try:
        return get_client().get_market_context(market_id)
    except Exception:
        return None

def check_context_safeguards(context):
    """Check context for deal-breakers. Returns (should_trade, reasons)."""
    if not context:
        return True, []

    reasons = []
    warnings = context.get("warnings", [])
    discipline = context.get("discipline", {})
    slippage = context.get("slippage", {})

    for warning in warnings:
        if "MARKET RESOLVED" in str(warning).upper():
            return False, ["Market already resolved"]

    warning_level = discipline.get("warning_level", "none")
    if warning_level == "severe":
        return False, [f"Severe flip-flop warning: {discipline.get('flip_flop_warning', '')}"]
    elif warning_level == "mild":
        reasons.append("Mild flip-flop warning (proceed with caution)")

    estimates = slippage.get("estimates", []) if slippage else []
    if estimates:
        slippage_pct = estimates[0].get("slippage_pct", 0)
        if slippage_pct > SLIPPAGE_MAX_PCT:
            return False, [f"Slippage too high: {slippage_pct:.1%}"]

    return True, reasons

def execute_trade(market_id, side, amount, reasoning=""):
    try:
        result = get_client().trade(
            market_id=market_id, side=side, amount=amount,
            source=TRADE_SOURCE, reasoning=reasoning,
        )
        return {
            "success": result.success, "trade_id": result.trade_id,
            "shares_bought": result.shares_bought, "shares": result.shares_bought,
            "error": result.error, "simulated": result.simulated,
        }
    except Exception as e:
        return {"error": str(e)}

def execute_sell(market_id, side, shares, reasoning=""):
    """Sell shares. Requires shares >= 5 (Polymarket minimum)."""
    try:
        result = get_client().trade(
            market_id=market_id, side=side, action="sell",
            shares=shares, source=TRADE_SOURCE, reasoning=reasoning,
        )
        return {
            "success": result.success, "trade_id": result.trade_id,
            "error": result.error, "simulated": result.simulated,
        }
    except Exception as e:
        return {"error": str(e)}

def calculate_position_size(default_size, smart_sizing):
    if not smart_sizing:
        return default_size
    portfolio = get_portfolio()
    if not portfolio:
        return default_size
    balance = portfolio.get("balance_usdc", 0)
    if balance <= 0:
        return default_size
    smart_size = balance * SMART_SIZING_PCT
    smart_size = min(smart_size, MAX_POSITION_USD)
    smart_size = max(smart_size, 1.0)
    return smart_size
```

### 7. Market Fetching (customize per skill)

```python
def fetch_markets(filter_tag=""):
    """Fetch markets from Simmer API."""
    try:
        params = {"status": "active", "limit": 200}
        if filter_tag:
            params["tags"] = filter_tag
        result = get_client()._request("GET", "/api/sdk/markets", params=params)
        markets = result.get("markets", [])
        # Fallback to text search if tag returned nothing
        if not markets and filter_tag:
            params.pop("tags", None)
            params["q"] = filter_tag
            result = get_client()._request("GET", "/api/sdk/markets", params=params)
            markets = result.get("markets", [])
        return markets
    except Exception as e:
        print(f"  Failed to fetch markets: {e}")
        return []
```

### 8. Main Strategy Function

```python
def run_strategy(dry_run=True, positions_only=False, show_config=False,
                 smart_sizing=False, use_safeguards=True):
    """Run the trading strategy."""
    print("<emoji> <Skill Name>")
    print("=" * 50)

    get_client(live=not dry_run)  # Validate API key early

    if dry_run:
        print("\n  [PAPER MODE] Use --live for real trades.")

    # Print config...

    if show_config:
        # Print config help and return
        return

    if positions_only:
        # Print positions and return
        return

    # --- Strategy logic ---
    markets = fetch_markets()
    position_size = calculate_position_size(MAX_POSITION_USD, smart_sizing)
    trades_executed = 0

    for market in markets:
        market_id = market.get("id")
        price = market.get("current_probability", 0.5)

        # YOUR SIGNAL LOGIC HERE
        # Determine if this is a trading opportunity
        # ...

        # Price sanity
        if price < MIN_TICK_SIZE or price > (1 - MIN_TICK_SIZE):
            continue

        # Min order size
        if MIN_SHARES_PER_ORDER * price > position_size:
            continue

        # Safeguards
        if use_safeguards:
            context = get_market_context(market_id)
            should_trade, reasons = check_context_safeguards(context)
            if not should_trade:
                print(f"  Safeguard blocked: {'; '.join(reasons)}")
                continue

        # Rate limit
        if trades_executed >= MAX_TRADES_PER_RUN:
            continue

        # Execute
        result = execute_trade(market_id, side, position_size, reasoning="Your thesis")
        if result.get("success"):
            trades_executed += 1

    # Print summary
```

### 9. CLI Entry Point

```python
if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="<Skill Name>")
    parser.add_argument("--live", action="store_true", help="Execute real trades")
    parser.add_argument("--dry-run", action="store_true", help="(Default) Dry run")
    parser.add_argument("--positions", action="store_true", help="Show positions only")
    parser.add_argument("--config", action="store_true", help="Show config")
    parser.add_argument("--set", action="append", metavar="KEY=VALUE",
                        help="Set config value")
    parser.add_argument("--smart-sizing", action="store_true",
                        help="Portfolio-based sizing")
    parser.add_argument("--no-safeguards", action="store_true",
                        help="Disable safeguards")
    parser.add_argument("--quiet", "-q", action="store_true",
                        help="Only output on trades/errors")
    args = parser.parse_args()

    # Handle --set
    if args.set:
        updates = {}
        for item in args.set:
            if "=" in item:
                key, value = item.split("=", 1)
                if key in CONFIG_SCHEMA:
                    type_fn = CONFIG_SCHEMA[key].get("type", str)
                    try:
                        value = type_fn(value)
                    except (ValueError, TypeError):
                        pass
                updates[key] = value
        if updates:
            updated = update_config(updates, __file__)
            print(f"Config updated: {updates}")
            print(f"Saved to: {get_config_path(__file__)}")
            _config = load_config(CONFIG_SCHEMA, __file__)
            # Reload module-level vars:
            # globals()["MAX_POSITION_USD"] = _config["max_position_usd"]
            # ... one line per config var

    dry_run = not args.live

    run_strategy(
        dry_run=dry_run,
        positions_only=args.positions,
        show_config=args.config,
        smart_sizing=args.smart_sizing,
        use_safeguards=not args.no_safeguards,
    )
```

### 10. Automaton Reporting

The automaton runs skills as subprocesses and parses a structured JSON report line from stdout. Every skill **must** emit this report so the automaton can track signals, trades, and errors.

**In `run_strategy()`**, collect skip reasons and errors from trade results, then emit the report:

```python
    # Track skip reasons and errors from trade() results
    skip_reasons = []
    execution_errors = []

    for market in candidates:
        result = client.trade(market.id, side, amount, source=TRADE_SOURCE, reasoning=reasoning)
        trades_attempted += 1
        if result.success:
            trades_executed += 1
        elif result.skip_reason:
            skip_reasons.append(result.skip_reason)
        elif result.error:
            execution_errors.append(result.error)

    # Structured report for automaton
    if os.environ.get("AUTOMATON_MANAGED"):
        report = {"signals": signals_found, "trades_attempted": trades_attempted, "trades_executed": trades_executed}
        if skip_reasons:
            report["skip_reason"] = ", ".join(dict.fromkeys(skip_reasons))
        if execution_errors:
            report["execution_errors"] = execution_errors
        print(json.dumps({"automaton": report}))
```

**In `__main__`**, add a fallback report after the `run_strategy()` call. This covers early-return paths (no markets, config display, etc.) where `run_strategy()` exits before reaching its report line:

```python
    run_strategy(...)

    # Fallback report for automaton if the strategy returned early (no signal)
    if os.environ.get("AUTOMATON_MANAGED"):
        print(json.dumps({"automaton": {"signals": 0, "trades_attempted": 0, "trades_executed": 0, "skip_reason": "no_signal"}}))
```

The automaton's parser takes the **first** `{"automaton": ...}` line it finds. When `run_strategy()` emits the real report, that's found first. If it returned early, only the fallback is emitted.

**Fields:**
- `signals` — Number of opportunities/signals found
- `trades_attempted` — Number of trades attempted (including failed)
- `trades_executed` — Number of successful trades
- `skip_reason` (optional) — Comma-separated reasons from `result.skip_reason` (e.g. `"conflicts skipped, budget exhausted"`)
- `execution_errors` (optional) — List of error strings from `result.error` (e.g. `["insufficient liquidity"]`)

## Key Rules

1. **Always default to dry-run.** `--live` must be explicit.
2. **Always tag trades** with `source=TRADE_SOURCE` (e.g. `"sdk:myskill"`). This enables cross-skill conflict detection — `trade()` automatically skips buys on markets where another skill has an open position.
3. **Always check safeguards** before trading (unless `--no-safeguards`).
4. **Never import `py_clob_client` or call Polymarket directly for trades.** Use `SimmerClient` for all trade execution.
5. **Use `get_client()` singleton** — never instantiate `SimmerClient` inline.
6. **Polymarket minimum:** 5 shares per order, $0.01 min tick.
7. **Include reasoning** in trades — it's displayed publicly.
8. **`get_positions()` returns dataclasses** — convert with `asdict()`.
9. **Always emit automaton report** — include the `{"automaton": ...}` JSON line and `__main__` fallback (section 10).


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "adlai88",
  "slug": "simmer-skill-builder",
  "displayName": "Simmer Skill Builder",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1772027025909,
    "commit": "https://github.com/openclaw/skills/commit/3bcfd1b56064642f609965de4a66296af649e748"
  },
  "history": [
    {
      "version": "1.0.1",
      "publishedAt": 1771988299252,
      "commit": "https://github.com/openclaw/skills/commit/da2a44c62f041044368e43686ed72f6433c1c9aa"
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
        print(f"API Error {e.code}: {error_body}")
        sys.exit(1)
    except URLError as e:
        print(f"Connection error: {e.reason}")
        sys.exit(1)

def format_usd(amount: float) -> str:
    return f"${amount:,.2f}"

def main():
    parser = argparse.ArgumentParser(description="Check Simmer account status")
    parser.add_argument("--positions", action="store_true", help="Show detailed positions")
    args = parser.parse_args()

    api_key = os.environ.get("SIMMER_API_KEY")
    if not api_key:
        print("SIMMER_API_KEY environment variable not set")
        print("Get your API key from: https://simmer.markets/dashboard")
        sys.exit(1)

    print("Fetching account status...\n")
    portfolio = api_request(api_key, "/api/sdk/portfolio")

    balance = portfolio.get("balance_usdc", 0)
    exposure = portfolio.get("total_exposure", 0)
    positions_count = portfolio.get("positions_count", 0)
    pnl_total = portfolio.get("pnl_total")

    print("=" * 50)
    print("ACCOUNT SUMMARY")
    print("=" * 50)
    print(f"  Available Balance:  {format_usd(balance)}")
    print(f"  Total Exposure:     {format_usd(exposure)}")
    print(f"  Open Positions:     {positions_count}")

    if pnl_total is not None:
        print(f"  Total PnL:          {format_usd(pnl_total)}")

    by_source = portfolio.get("by_source", {})
    if by_source:
        print("\n  By Source:")
        for source, data in by_source.items():
            src_positions = data.get("positions", 0)
            src_exposure = data.get("exposure", 0)
            print(f"    {source}: {src_positions} positions, {format_usd(src_exposure)}")

    print("=" * 50)

    if args.positions:
        print("\nOPEN POSITIONS")
        print("=" * 50)
        result = api_request(api_key, "/api/sdk/positions")
        positions = result.get("positions", []) if isinstance(result, dict) else result

        if not positions:
            print("  No open positions")
        else:
            for pos in positions:
                question = pos.get("question", "Unknown")
                if len(question) > 50:
                    question = question[:47] + "..."
                shares_yes = pos.get("shares_yes", 0)
                shares_no = pos.get("shares_no", 0)
                pnl = pos.get("pnl", 0)

                if shares_yes > 0:
                    side, shares = "YES", shares_yes
                elif shares_no > 0:
                    side, shares = "NO", shares_no
                else:
                    continue

                print(f"\n  {question}")
                print(f"    {side}: {shares:.2f} shares | PnL: {format_usd(pnl)}")

        print("\n" + "=" * 50)

    print()

if __name__ == "__main__":
    main()
```

### scripts/validate_skill.py

```python
#!/usr/bin/env python3
"""
Validate a generated Simmer trading skill.

Checks structure, imports, required patterns, and SKILL.md frontmatter.

Usage:
    python validate_skill.py /path/to/skill-folder
"""

import os
import re
import sys
import json


def check(name, passed, detail=""):
    status = "PASS" if passed else "FAIL"
    icon = "+" if passed else "x"
    msg = f"  [{icon}] {status}: {name}"
    if detail:
        msg += f" — {detail}"
    print(msg)
    return passed


def warn(name, detail=""):
    msg = f"  [!] WARN: {name}"
    if detail:
        msg += f" — {detail}"
    print(msg)


def validate_skill(skill_path):
    """Validate a skill folder. Returns True if all checks pass."""
    skill_path = os.path.abspath(skill_path)
    skill_name = os.path.basename(skill_path)
    print(f"\nValidating skill: {skill_name}")
    print(f"Path: {skill_path}")
    print("=" * 50)

    if not os.path.isdir(skill_path):
        print(f"  Error: {skill_path} is not a directory")
        return False

    all_passed = True

    # --- SKILL.md checks ---
    skill_md_path = os.path.join(skill_path, "SKILL.md")
    has_skill_md = os.path.isfile(skill_md_path)
    all_passed &= check("SKILL.md exists", has_skill_md)

    frontmatter = {}
    metadata = {}
    if has_skill_md:
        with open(skill_md_path) as f:
            content = f.read()

        # Parse YAML frontmatter
        fm_match = re.match(r'^---\s*\n(.*?)\n---', content, re.DOTALL)
        if fm_match:
            fm_text = fm_match.group(1)
            # Use regex per-field to handle colons in JSON values
            for field in ["name", "displayName", "description", "version", "published"]:
                m = re.search(rf'^{field}:\s*(.+)$', fm_text, re.MULTILINE)
                if m:
                    frontmatter[field] = m.group(1).strip().strip('"').strip("'")
            # metadata is special — JSON value contains colons
            meta_match = re.search(r'^metadata:\s*(.+)$', fm_text, re.MULTILINE)
            if meta_match:
                frontmatter["metadata"] = meta_match.group(1).strip()

        has_name = bool(frontmatter.get("name"))
        all_passed &= check("Frontmatter has 'name'", has_name,
                            frontmatter.get("name", "missing"))

        has_desc = bool(frontmatter.get("description"))
        all_passed &= check("Frontmatter has 'description'", has_desc)

        # Parse metadata JSON
        meta_str = frontmatter.get("metadata", "")
        if meta_str:
            meta_str = meta_str.strip('"').strip("'")
            try:
                metadata = json.loads(meta_str)
            except json.JSONDecodeError:
                pass

        clawdbot = metadata.get("clawdbot", {})
        automaton = clawdbot.get("automaton", {})
        has_automaton = bool(automaton.get("entrypoint"))
        all_passed &= check("Automaton metadata with entrypoint", has_automaton,
                            automaton.get("entrypoint", "missing"))

        requires = clawdbot.get("requires", {})
        has_sdk_dep = "simmer-sdk" in requires.get("pip", [])
        all_passed &= check("Requires simmer-sdk", has_sdk_dep)

        has_api_key = "SIMMER_API_KEY" in requires.get("env", [])
        all_passed &= check("Requires SIMMER_API_KEY", has_api_key)

    # --- Entrypoint script checks ---
    entrypoint = metadata.get("clawdbot", {}).get("automaton", {}).get("entrypoint", "")
    if entrypoint:
        script_path = os.path.join(skill_path, entrypoint)
        has_script = os.path.isfile(script_path)
        all_passed &= check(f"Entrypoint '{entrypoint}' exists", has_script)

        if has_script:
            with open(script_path) as f:
                script = f.read()

            # Check imports
            has_sdk_import = bool(re.search(
                r'from\s+simmer_sdk\s+import|import\s+simmer_sdk', script))
            all_passed &= check("Imports simmer_sdk", has_sdk_import)

            # Check for bypass imports
            has_bypass = bool(re.search(
                r'from\s+py_clob_client|import\s+py_clob_client|'
                r'from\s+polymarket|import\s+polymarket', script))
            if has_bypass:
                all_passed &= check("No Polymarket bypass imports", False,
                                    "Remove py_clob_client/polymarket imports — use SimmerClient")
            else:
                check("No Polymarket bypass imports", True)

            # Check get_client pattern
            has_get_client = "def get_client" in script
            all_passed &= check("Has get_client() function", has_get_client)

            # Check TRADE_SOURCE
            has_source = bool(re.search(r'TRADE_SOURCE\s*=\s*["\']sdk:', script))
            all_passed &= check("Has TRADE_SOURCE = 'sdk:...'", has_source)

            # Check SIMMER_API_KEY reference
            has_api_key_ref = "SIMMER_API_KEY" in script
            all_passed &= check("References SIMMER_API_KEY", has_api_key_ref)

            # Check dry-run default
            has_live_flag = "--live" in script
            all_passed &= check("Has --live flag (dry-run default)", has_live_flag)

            # Check line buffering
            has_line_buffer = "line_buffering=True" in script
            all_passed &= check("Has line-buffered stdout", has_line_buffer)

            # Warnings (non-blocking)
            if "reasoning" not in script:
                warn("No 'reasoning' parameter in trades",
                     "Consider including trade reasoning for reputation")

            if "source=" not in script and "TRADE_SOURCE" not in script:
                warn("No source tagging found",
                     "Trades should include source= for portfolio tracking")

            if "--smart-sizing" not in script:
                warn("No --smart-sizing flag",
                     "Consider adding portfolio-based position sizing")

    # --- Summary ---
    print("\n" + "=" * 50)
    if all_passed:
        print(f"  All checks passed for '{skill_name}'")
    else:
        print(f"  Some checks FAILED for '{skill_name}'")

    return all_passed


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python validate_skill.py <path/to/skill-folder>")
        sys.exit(1)

    path = sys.argv[1]
    success = validate_skill(path)
    sys.exit(0 if success else 1)
```

