---
name: trading212
description: Analyzes Trading212 portfolio, generates daily summaries with P&L and top gainers/losers, makes trade proposals based on configurable rules, and can place orders. Also supports dividend overview, order history, watchlist with price alerts, and portfolio allocation analysis with rebalancing proposals. Use when the user asks about portfolio, daily performance, trade actions, or requests a portfolio overview.
metadata: {"openclaw":{"requires":{"bins":["python3"],"env":["TRADING212_API_KEY","TRADING212_API_SECRET"]},"primaryEnv":"TRADING212_API_KEY"}}
---

# Trading212 Skill

Connects to the Trading212 API to provide portfolio analysis, trade proposals, and order execution.

**Important**: By default all operations run against the **demo** (paper-trading) environment. Set `TRADING212_DEMO=false` only when you are absolutely sure the user wants to trade with real money.

## Prerequisites

Install dependencies once from the skill's script directory:

```bash
pip install -r {baseDir}/requirements.txt
```

## Available Modes

### 1. summary -- Daily portfolio overview

```bash
python3 {baseDir}/scripts/trading212_skill.py --mode summary
```

Returns structured JSON with:
- Total portfolio value, cash, daily change (EUR + %)
- Per-position details (quantity, avg price, current price, unrealised P&L)
- Top gainers and top losers
- Notable events (orders filled today, dividends received)
- Multi-period performance (1 week, 1 month, 3 months, 1 year)

Use this when the user asks: "How did my portfolio do today?", "Give me a summary", "What happened in my portfolio?"

Present the JSON output as a readable English summary. Highlight the daily change prominently, list top gainers and losers, and mention notable events.

### 2. propose -- Trade proposals

```bash
python3 {baseDir}/scripts/trading212_skill.py --mode propose
python3 {baseDir}/scripts/trading212_skill.py --mode propose --risk low
python3 {baseDir}/scripts/trading212_skill.py --mode propose --risk high
```

Returns a list of suggested actions (buy, sell, reduce, hold) with quantities and reasons. Rules are configured in `config/rules.yaml`.

Active rules:
- **Reduce on drop**: Propose reducing positions that dropped significantly today with large weight
- **Take profit**: Propose selling small positions with high unrealised gain
- **DCA buy**: Propose buying tickers on the DCA list when enough cash is available
- **Stop-loss**: Propose selling when price drops below stop-loss threshold vs average purchase price
- **Max exposure**: Propose reducing when a single position exceeds maximum portfolio weight
- **Cost averaging**: Propose buying more when price is significantly below average purchase price
- **Cash reserve**: Warn when cash falls below minimum percentage of portfolio

Use this when the user asks: "What should I do?", "Any trade suggestions?", "Should I buy or sell anything?"

Present proposals clearly. Always ask the user for confirmation before executing any proposed trade. Never execute trades automatically.

### 3. execute_trade -- Place an order

```bash
python3 {baseDir}/scripts/trading212_skill.py --mode execute_trade --params '{"symbol":"AAPL_US_EQ","side":"buy","quantity":5,"order_type":"market"}'
```

Parameters (JSON):
- `symbol` (required): Trading212 ticker, e.g. "AAPL_US_EQ"
- `side` (required): "buy" or "sell"
- `quantity` (required): positive number of shares
- `order_type`: "market" (default) or "limit"
- `limit_price`: required when order_type is "limit"

Pre-trade validation is performed automatically:
- Buy orders: checks if enough cash is available
- Sell orders: checks if enough shares are held

**CRITICAL SAFETY RULES**:
1. NEVER execute a trade without explicit user confirmation.
2. Always show the user exactly what will be executed (symbol, side, quantity, order type) and ask "Shall I place this order?" before running.
3. If `TRADING212_DEMO=true` (the default), remind the user this is a paper-trade.
4. If `TRADING212_DEMO=false`, warn the user clearly that this is a REAL order with real money.

### 4. dividends -- Dividend overview

```bash
python3 {baseDir}/scripts/trading212_skill.py --mode dividends
```

Returns structured JSON with:
- Total dividends received (all time and last 12 months)
- Per-ticker breakdown with totals, last payment date, and estimated annual yield
- Dividend calendar (most recent payment per ticker)

Use this when the user asks: "How much dividend did I receive?", "What are my dividends?", "When was my last dividend?"

### 5. history -- Order history

```bash
python3 {baseDir}/scripts/trading212_skill.py --mode history
python3 {baseDir}/scripts/trading212_skill.py --mode history --params '{"ticker":"AAPL_US_EQ","days":30}'
```

Returns structured JSON with:
- Total number of historical orders
- Realized P&L per ticker and overall
- Full order list with dates, prices, and quantities

Optional parameters (JSON):
- `ticker`: Filter by specific ticker
- `days`: Limit to orders from the last N days

Use this when the user asks: "Show my order history", "How much profit did I realize?", "What did I trade last month?"

### 6. watchlist -- Price monitoring

```bash
python3 {baseDir}/scripts/trading212_skill.py --mode watchlist
```

Reads `config/watchlist.yaml` and checks price alerts for each ticker. Returns:
- List of watchlist items with current prices (if held)
- Triggered alerts (price above or below configured thresholds)

Configure the watchlist in `config/watchlist.yaml`:
```yaml
watchlist:
  - ticker: "NVDA_US_EQ"
    alert_below: 100.0
    alert_above: 150.0
```

Use this when the user asks: "Check my watchlist", "Any price alerts?", "What are my watched stocks doing?"

### 7. allocation -- Portfolio allocation analysis

```bash
python3 {baseDir}/scripts/trading212_skill.py --mode allocation
python3 {baseDir}/scripts/trading212_skill.py --mode allocation --rebalance
```

Returns structured JSON with:
- Current weight per position vs target allocation
- Deviation from target per position
- Missing target tickers (in target but not held)
- Cash allocation vs target

With `--rebalance` flag, also generates buy/sell proposals to move toward target allocation.

Configure target allocation in `config/allocation.yaml`:
```yaml
target_allocation:
  "VWCE.UK": 40.0
  "IWDA.UK": 30.0
  _cash: 5.0
```

Use this when the user asks: "How is my portfolio allocated?", "Am I balanced?", "What should I rebalance?"

## Output Format

All modes return structured JSON to stdout. Parse it and present a human-readable English summary to the user.

## Additional Resources

For full output schemas and API details, see [reference.md](reference.md).

## [Additional Markdown]

### reference.md

# Trading212 Skill -- Reference

## Output Schemas

### summary mode

```json
{
  "mode": "summary",
  "date": "2026-02-15",
  "environment": "demo",
  "portfolio": {
    "total_value": 12500.00,
    "cash": 450.00,
    "invested": 12050.00,
    "daily_change_eur": 154.33,
    "daily_change_pct": 1.25
  },
  "performance": {
    "1w": {"change_eur": 50.0, "change_pct": 0.4},
    "1m": {"change_eur": 200.0, "change_pct": 1.6},
    "3m": {"change_eur": -100.0, "change_pct": -0.8},
    "1y": null
  },
  "positions": [
    {
      "ticker": "AAPL_US_EQ",
      "name": "Apple Inc",
      "isin": "US0378331005",
      "currency": "USD",
      "quantity": 10,
      "avg_price": 150.00,
      "current_price": 155.00,
      "value": 1550.00,
      "total_cost": 1500.00,
      "unrealized_pnl": 50.00,
      "fx_impact": -2.30,
      "wallet_currency": "EUR",
      "daily_change_eur": 20.00,
      "daily_change_pct": 1.31
    }
  ],
  "top_gainers": [
    {
      "ticker": "AAPL_US_EQ",
      "name": "Apple Inc",
      "daily_pct": 2.5,
      "contribution_eur": 50.00
    }
  ],
  "top_losers": [
    {
      "ticker": "TSLA_US_EQ",
      "name": "Tesla Inc",
      "daily_pct": -1.8,
      "contribution_eur": -30.00
    }
  ],
  "notable_events": [
    {
      "type": "buy",
      "ticker": "AAPL_US_EQ",
      "desc": "Koop 5x Apple Inc"
    },
    {
      "type": "dividend",
      "ticker": "MSFT_US_EQ",
      "desc": "Dividend 1.25 EUR voor Microsoft Corp"
    }
  ]
}
```

Notes:
- `daily_change_eur` and `daily_change_pct` are `null` when no previous snapshot exists.
- `top_gainers` / `top_losers` lists max 5 entries each.
- `performance` keys are `null` when no snapshot exists for that period.
- A snapshot is saved automatically on each summary run to `snapshots/YYYY-MM-DD.json`.

### propose mode

```json
{
  "mode": "propose",
  "date": "2026-02-15",
  "environment": "demo",
  "portfolio_value": 12500.00,
  "cash": 450.00,
  "proposals": [
    {
      "symbol": "AAPL_US_EQ",
      "action": "reduce",
      "quantity": 5,
      "reason": "Position dropped 3.2% today and represents 8.0% of portfolio..."
    },
    {
      "symbol": "TSLA_US_EQ",
      "action": "sell",
      "quantity": 10,
      "reason": "Stop-loss: current price (180.00) is 12.0% below average purchase price (204.55)..."
    },
    {
      "symbol": "VWCE.UK",
      "action": "buy",
      "quantity": 2,
      "reason": "DCA buy: VWCE.UK is on your DCA list..."
    },
    {
      "symbol": "MSFT_US_EQ",
      "action": "reduce",
      "quantity": 3,
      "reason": "Max exposure: MSFT_US_EQ represents 22.5% of portfolio (max allowed: 20%)..."
    },
    {
      "symbol": "IWDA.UK",
      "action": "buy",
      "quantity": 1,
      "reason": "Cost averaging: IWDA.UK current price (70.00) is 11.2% below average (78.85)..."
    },
    {
      "symbol": "",
      "action": "hold",
      "quantity": 0,
      "reason": "Cash reserve warning: cash is 2.5% of portfolio (minimum: 5%)..."
    }
  ]
}
```

Possible `action` values: `buy`, `sell`, `reduce`, `increase`, `hold`.

### execute_trade mode

Success:
```json
{
  "mode": "execute_trade",
  "environment": "demo",
  "order_id": 12345,
  "status": "FILLED",
  "side": "BUY",
  "ticker": "AAPL_US_EQ",
  "quantity": 5,
  "order_type": "MARKET",
  "error": null
}
```

Failure:
```json
{
  "mode": "execute_trade",
  "environment": "demo",
  "order_id": null,
  "status": "REJECTED",
  "error": "Insufficient funds"
}
```

Validation error (pre-trade check):
```json
{
  "status": "error",
  "code": "validation_error",
  "message": "Onvoldoende cash voor koop. Geschatte kosten: 775.00, beschikbaar: 450.00."
}
```

Possible `status` values (from Trading212):
`LOCAL`, `UNCONFIRMED`, `CONFIRMED`, `NEW`, `CANCELLING`, `CANCELLED`,
`PARTIALLY_FILLED`, `FILLED`, `REJECTED`, `REPLACING`, `REPLACED`.

### dividends mode

```json
{
  "mode": "dividends",
  "date": "2026-02-15",
  "environment": "demo",
  "total_dividends_received": 245.50,
  "last_12_months": 180.00,
  "per_ticker": [
    {
      "ticker": "AAPL_US_EQ",
      "total": 45.00,
      "last_12m": 32.00,
      "last_paid": "2026-01-15",
      "estimated_annual": 40.00
    }
  ],
  "calendar": [
    {
      "ticker": "AAPL_US_EQ",
      "last_paid": "2026-01-15",
      "amount": 8.50
    }
  ]
}
```

### history mode

```json
{
  "mode": "history",
  "date": "2026-02-15",
  "environment": "demo",
  "period_days": 30,
  "total_orders": 15,
  "realized_pnl": 320.50,
  "per_ticker": [
    {
      "ticker": "AAPL_US_EQ",
      "buys": 3,
      "sells": 1,
      "realized_pnl": 120.00
    }
  ],
  "orders": [
    {
      "ticker": "AAPL_US_EQ",
      "side": "buy",
      "quantity": 5,
      "price": 150.00,
      "status": "FILLED",
      "date": "2026-02-10T14:30:00Z"
    }
  ]
}
```

### watchlist mode

```json
{
  "mode": "watchlist",
  "date": "2026-02-15",
  "environment": "demo",
  "items": [
    {
      "ticker": "NVDA_US_EQ",
      "held": true,
      "current_price": 95.00,
      "alert_below": 100.0,
      "alert_above": 150.0,
      "triggered_alerts": [
        {
          "ticker": "NVDA_US_EQ",
          "type": "below",
          "threshold": 100.0,
          "current_price": 95.00,
          "message": "NVDA_US_EQ prijs (95.00) is onder de drempel (100.00)."
        }
      ]
    }
  ],
  "triggered_alerts": [
    {
      "ticker": "NVDA_US_EQ",
      "type": "below",
      "threshold": 100.0,
      "current_price": 95.00,
      "message": "NVDA_US_EQ prijs (95.00) is onder de drempel (100.00)."
    }
  ]
}
```

### allocation mode

```json
{
  "mode": "allocation",
  "date": "2026-02-15",
  "environment": "demo",
  "portfolio_value": 12500.00,
  "cash": {
    "value": 450.00,
    "current_weight_pct": 3.60,
    "target_weight_pct": 5.0,
    "deviation_pct": -1.40
  },
  "positions": [
    {
      "ticker": "VWCE.UK",
      "name": "Vanguard FTSE All-World",
      "value": 5000.00,
      "current_weight_pct": 40.00,
      "target_weight_pct": 40.0,
      "deviation_pct": 0.00
    },
    {
      "ticker": "AAPL_US_EQ",
      "name": "Apple Inc",
      "value": 1550.00,
      "current_weight_pct": 12.40,
      "target_weight_pct": 10.0,
      "deviation_pct": 2.40
    }
  ],
  "missing_targets": [
    {
      "ticker": "IWDA.UK",
      "target_weight_pct": 30.0,
      "current_weight_pct": 0.0,
      "deviation_pct": -30.0
    }
  ],
  "rebalance_proposals": [
    {
      "symbol": "AAPL_US_EQ",
      "action": "sell",
      "quantity": 2,
      "reason": "Rebalance: AAPL_US_EQ is 2.4% boven target (10.0%). Verkoop 2 aandelen om dichter bij doelallocatie te komen."
    },
    {
      "symbol": "IWDA.UK",
      "action": "buy",
      "quantity": null,
      "reason": "Rebalance: IWDA.UK is niet in portfolio maar heeft target allocatie van 30.0%. Overweeg ~3750.00 te investeren."
    }
  ]
}
```

Note: `rebalance_proposals` only appears when `--rebalance` flag is used.

## Configuration

### Environment variables

| Variable | Required | Default | Description |
|---|---|---|---|
| `TRADING212_API_KEY` | Yes | -- | API key from Trading212 app |
| `TRADING212_API_SECRET` | Yes | -- | API secret from Trading212 app |
| `TRADING212_DEMO` | No | `true` | `true` = demo/paper environment, `false` = live |
| `TRADING212_SNAPSHOT_DIR` | No | `<project>/snapshots/` | Custom snapshot directory |
| `TRADING212_RULES_PATH` | No | `<project>/config/rules.yaml` | Custom rules file |

### Rules (config/rules.yaml)

```yaml
proposal_rules:
  # Reduce on drop
  drop_threshold_pct: 3.0       # daily drop % to trigger reduce proposal
  min_weight_pct: 5.0           # min portfolio weight to trigger reduce

  # Take profit
  small_position_pct: 2.0       # positions below this % are "small"
  min_gain_pct: 5.0             # unrealised gain % to trigger take-profit

  # DCA (Dollar-Cost Averaging)
  dca_min_cash: 100.0           # minimum cash for DCA proposals
  dca_amount: 50.0              # amount to buy per DCA ticker
  dca_tickers:                  # tickers for DCA strategy
    - "VWCE.UK"
    - "IWDA.UK"

  # Risk mode
  risk_mode: medium             # low / medium / high

  # Stop-loss
  stop_loss_pct: 10.0           # sell when price drops this % below avg purchase price

  # Max exposure
  max_exposure_pct: 20.0        # max portfolio weight for a single position
  max_exposure_target_pct: 15.0 # target weight after reduction

  # Cost averaging
  cost_avg_threshold_pct: 10.0  # buy more when price drops this % below avg
  cost_avg_amount: 50.0         # amount to buy
  cost_avg_tickers:             # tickers eligible for cost averaging
    - "VWCE.UK"
    - "IWDA.UK"

  # Cash reserve
  cash_reserve_pct: 5.0         # warn when cash falls below this % of portfolio
```

Risk multipliers control max position fraction per trade:
- `low`: 25%
- `medium`: 50%
- `high`: 100%

### Watchlist (config/watchlist.yaml)

```yaml
watchlist:
  - ticker: "NVDA_US_EQ"
    alert_below: 100.0
    alert_above: 150.0
  - ticker: "TSLA_US_EQ"
    alert_below: 200.0
```

### Target Allocation (config/allocation.yaml)

```yaml
target_allocation:
  "VWCE.UK": 40.0
  "IWDA.UK": 30.0
  "AAPL_US_EQ": 10.0
  _cash: 5.0
```

Special key `_cash` sets the target cash percentage. Percentages do not need to sum to 100.

## Trading212 API Details

Base URLs:
- Demo: `https://demo.trading212.com/api/v0`
- Live: `https://live.trading212.com/api/v0`

Authentication: HTTP Basic (API_KEY:API_SECRET, Base64-encoded).

Rate limits enforced by the client:
- Positions: 1 req/s
- Pending orders: 1 req/5s
- Market orders: 50 req/min
- Limit orders: 1 req/2s
- Historical orders / dividends / transactions: 6 req/min

Sell orders require **negative** quantity (handled automatically by the skill).

### Retry logic

The client retries up to 3 times with exponential backoff for:
- HTTP 429 (rate limited) -- respects `Retry-After` header
- HTTP 5xx (server errors)
- Connection errors and timeouts

### Caching

Positions and cash balance are cached in-memory for 60 seconds. The cache is automatically invalidated when placing or cancelling orders.

## Extending with new rules

1. Open `scripts/proposal_rules.py`.
2. Write a new function with signature:
   ```python
   def rule_my_new_rule(pos, ctx, cfg) -> Optional[Dict]:
   ```
   Available context keys in `ctx`:
   - `total_value`: total portfolio value
   - `cash`: available cash
   - `risk_mode`: "low" / "medium" / "high"
   - `risk_multiplier`: 0.25 / 0.50 / 1.00
   - `positions`: full list of position dicts
3. Append it to the `RULES` list.
4. Add any new parameters to `config/rules.yaml`.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "nandichi",
  "slug": "trading212-v2",
  "displayName": "trading212 Skill",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771186060093,
    "commit": "https://github.com/openclaw/skills/commit/c3da973a2521243a30d78f37634a459bbd654c3c"
  },
  "history": []
}
```

### config/allocation.yaml

```yaml
# Target portfolio allocation (in percentages).
# Used by the allocation mode to compare current vs desired weights
# and optionally generate rebalancing proposals.
#
# Special key "_cash" sets the target cash percentage.
# All other keys are Trading212 ticker symbols.
# Percentages do not need to sum to 100 -- unassigned weight is ignored.

target_allocation: {}
  # "VWCE.UK": 40.0
  # "IWDA.UK": 30.0
  # "AAPL_US_EQ": 10.0
  # _cash: 5.0
```

### config/rules.yaml

```yaml
proposal_rules:
  # If a position dropped more than this % today and weighs more than min_weight_pct
  # of the portfolio, propose reducing the position.
  drop_threshold_pct: 3.0
  min_weight_pct: 5.0

  # If a position is smaller than this % of the portfolio and has gained more
  # than min_gain_pct, propose taking profit.
  small_position_pct: 2.0
  min_gain_pct: 5.0

  # DCA (Dollar-Cost Averaging) settings.
  # If available cash exceeds dca_min_cash, propose buying dca_amount worth
  # of each ticker in the dca_tickers list.
  dca_min_cash: 100.0
  dca_amount: 50.0
  dca_tickers:
    - "VWCE.UK"
    - "IWDA.UK"

  # Risk mode controls how aggressive proposals are.
  # low: max 25% of a position can be sold/bought
  # medium: max 50%
  # high: max 100%
  risk_mode: medium

  # Stop-loss: propose selling when current price drops this % below
  # the average purchase price.
  stop_loss_pct: 10.0

  # Max exposure: propose reducing when a single position exceeds this %
  # of the total portfolio. Target weight after reduction.
  max_exposure_pct: 20.0
  max_exposure_target_pct: 15.0

  # Cost averaging: propose buying more when price drops this % below
  # the average purchase price. Uses dca_min_cash as cash threshold.
  cost_avg_threshold_pct: 10.0
  cost_avg_amount: 50.0
  cost_avg_tickers:
    - "VWCE.UK"
    - "IWDA.UK"

  # Cash reserve: warn when cash falls below this % of total portfolio.
  cash_reserve_pct: 5.0
```

### config/watchlist.yaml

```yaml
# Watchlist configuration.
# Add tickers you want to monitor with optional price alert thresholds.
#
# Fields:
#   ticker:       Trading212 ticker symbol (e.g. "NVDA_US_EQ")
#   alert_below:  (optional) Trigger alert if price drops below this value
#   alert_above:  (optional) Trigger alert if price rises above this value

watchlist: []
  # - ticker: "NVDA_US_EQ"
  #   alert_below: 100.0
  #   alert_above: 150.0
  # - ticker: "TSLA_US_EQ"
  #   alert_below: 200.0
```

### requirements.txt

```text
requests>=2.31.0
python-dotenv>=1.0.0
pyyaml>=6.0.1
```

### scripts/cache.py

```python
"""
Simple in-memory TTL cache for Trading212 API responses.

Prevents redundant API calls when running multiple modes in sequence
or when the same data is needed by multiple parts of the application.
"""

from __future__ import annotations

import time
from typing import Any, Callable, Dict, Optional, Tuple


class TTLCache:
    """Thread-unsafe, in-memory cache with per-key time-to-live."""

    def __init__(self, default_ttl: float = 60.0) -> None:
        """
        Parameters
        ----------
        default_ttl:
            Default time-to-live in seconds for cached entries.
        """
        self._default_ttl = default_ttl
        # key -> (value, expiry_timestamp)
        self._store: Dict[str, Tuple[Any, float]] = {}

    def get(self, key: str) -> Optional[Any]:
        """Return the cached value if it exists and has not expired."""
        entry = self._store.get(key)
        if entry is None:
            return None
        value, expiry = entry
        if time.time() > expiry:
            del self._store[key]
            return None
        return value

    def set(self, key: str, value: Any, ttl: Optional[float] = None) -> None:
        """Store a value with a TTL (defaults to ``default_ttl``)."""
        ttl = ttl if ttl is not None else self._default_ttl
        self._store[key] = (value, time.time() + ttl)

    def invalidate(self, key: str) -> None:
        """Remove a specific key from the cache."""
        self._store.pop(key, None)

    def clear(self) -> None:
        """Remove all entries from the cache."""
        self._store.clear()

    def cached_call(
        self,
        key: str,
        fn: Callable[..., Any],
        *args: Any,
        ttl: Optional[float] = None,
        **kwargs: Any,
    ) -> Any:
        """Return a cached result or call *fn* and cache its return value.

        Parameters
        ----------
        key:
            Cache key.
        fn:
            Callable to invoke on cache miss.
        ttl:
            Optional override for the TTL of this entry.
        """
        cached = self.get(key)
        if cached is not None:
            return cached
        result = fn(*args, **kwargs)
        self.set(key, result, ttl=ttl)
        return result
```

### scripts/proposal_rules.py

```python
"""
Rule engine for generating trade proposals.

Rules are driven by ``config/rules.yaml``.  Each rule is a simple callable
that inspects a position (+ portfolio context) and optionally returns a
proposal dict.  New rules can be added by appending to ``RULES``.
"""

from __future__ import annotations

import math
import os
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional

import yaml

# ------------------------------------------------------------------
# Config loading
# ------------------------------------------------------------------

_CONFIG_PATH = Path(__file__).resolve().parents[3] / "config" / "rules.yaml"

RISK_MULTIPLIERS = {
    "low": 0.25,
    "medium": 0.50,
    "high": 1.00,
}


def _load_config() -> Dict[str, Any]:
    path = Path(os.environ.get("TRADING212_RULES_PATH", str(_CONFIG_PATH)))
    if not path.exists():
        return {}
    with open(path, "r", encoding="utf-8") as fh:
        data = yaml.safe_load(fh) or {}
    return data.get("proposal_rules", {})


# ------------------------------------------------------------------
# Rule type
# ------------------------------------------------------------------

# A rule function receives the position dict, the full portfolio context,
# and the loaded config.  It returns a proposal dict or None.
RuleFn = Callable[
    [Dict[str, Any], Dict[str, Any], Dict[str, Any]],
    Optional[Dict[str, Any]],
]


# ------------------------------------------------------------------
# Individual rules
# ------------------------------------------------------------------


def rule_reduce_on_drop(
    pos: Dict[str, Any],
    ctx: Dict[str, Any],
    cfg: Dict[str, Any],
) -> Optional[Dict[str, Any]]:
    """Propose reducing a position that dropped significantly today and
    has a large portfolio weight."""
    drop_threshold = cfg.get("drop_threshold_pct", 3.0)
    min_weight = cfg.get("min_weight_pct", 5.0)
    risk_mult = ctx["risk_multiplier"]

    daily_pct = pos.get("daily_change_pct")
    if daily_pct is None:
        return None

    total_value = ctx["total_value"]
    if total_value <= 0:
        return None

    weight_pct = (pos["value"] / total_value) * 100

    if daily_pct <= -drop_threshold and weight_pct >= min_weight:
        reduce_qty = math.floor(pos["quantity"] * risk_mult)
        if reduce_qty < 1:
            reduce_qty = 1
        reduce_qty = min(reduce_qty, pos["quantity"])
        return {
            "symbol": pos["ticker"],
            "action": "reduce",
            "quantity": reduce_qty,
            "reason": (
                f"Position dropped {abs(daily_pct):.1f}% today and represents "
                f"{weight_pct:.1f}% of portfolio (threshold: -{drop_threshold}% / "
                f"{min_weight}% weight). Suggesting to sell {reduce_qty} shares."
            ),
        }
    return None


def rule_take_profit(
    pos: Dict[str, Any],
    ctx: Dict[str, Any],
    cfg: Dict[str, Any],
) -> Optional[Dict[str, Any]]:
    """Propose taking profit on a small position that is up significantly."""
    small_pct = cfg.get("small_position_pct", 2.0)
    min_gain = cfg.get("min_gain_pct", 5.0)
    risk_mult = ctx["risk_multiplier"]

    total_value = ctx["total_value"]
    if total_value <= 0:
        return None

    weight_pct = (pos["value"] / total_value) * 100
    total_cost = pos.get("total_cost", 0)
    if total_cost <= 0:
        return None

    gain_pct = ((pos["value"] - total_cost) / total_cost) * 100

    if weight_pct < small_pct and gain_pct >= min_gain:
        sell_qty = math.floor(pos["quantity"] * risk_mult)
        if sell_qty < 1:
            sell_qty = 1
        sell_qty = min(sell_qty, pos["quantity"])
        return {
            "symbol": pos["ticker"],
            "action": "sell",
            "quantity": sell_qty,
            "reason": (
                f"Small position ({weight_pct:.1f}% of portfolio) with "
                f"{gain_pct:.1f}% unrealised gain. Suggesting to take profit "
                f"on {sell_qty} shares."
            ),
        }
    return None


def rule_dca_buy(
    pos: Dict[str, Any],
    ctx: Dict[str, Any],
    cfg: Dict[str, Any],
) -> Optional[Dict[str, Any]]:
    """Propose a DCA buy if enough cash is available and the ticker is on
    the DCA list.  This rule only fires once per ticker (tracked via
    ``ctx['dca_proposed']``)."""
    dca_tickers: List[str] = cfg.get("dca_tickers", [])
    dca_min_cash: float = cfg.get("dca_min_cash", 100.0)
    dca_amount: float = cfg.get("dca_amount", 50.0)

    # This rule is not position-specific; we attach it to the first
    # matching position we encounter.
    ticker = pos["ticker"]
    if ticker not in dca_tickers:
        return None
    if ctx["cash"] < dca_min_cash:
        return None
    if ticker in ctx.get("dca_proposed", set()):
        return None

    current_price = pos.get("current_price", 0)
    if current_price <= 0:
        return None

    buy_qty = math.floor(dca_amount / current_price)
    if buy_qty < 1:
        # Fractional shares are supported on Trading212.
        buy_qty_frac = round(dca_amount / current_price, 4)
        if buy_qty_frac <= 0:
            return None
        buy_qty = buy_qty_frac

    ctx.setdefault("dca_proposed", set()).add(ticker)

    return {
        "symbol": ticker,
        "action": "buy",
        "quantity": buy_qty,
        "reason": (
            f"DCA buy: {ticker} is on your DCA list.  Cash available "
            f"({ctx['cash']:.2f}) exceeds minimum ({dca_min_cash:.2f}).  "
            f"Suggesting to buy ~{dca_amount:.2f} worth ({buy_qty} shares at "
            f"{current_price:.2f})."
        ),
    }


# ------------------------------------------------------------------
# NEW: Stop-loss rule
# ------------------------------------------------------------------


def rule_stop_loss(
    pos: Dict[str, Any],
    ctx: Dict[str, Any],
    cfg: Dict[str, Any],
) -> Optional[Dict[str, Any]]:
    """Propose selling a position that has dropped below the stop-loss
    threshold relative to the average purchase price."""
    stop_loss_pct = cfg.get("stop_loss_pct", 10.0)
    risk_mult = ctx["risk_multiplier"]

    avg_price = pos.get("avg_price", 0)
    current_price = pos.get("current_price", 0)
    if avg_price <= 0 or current_price <= 0:
        return None

    drop_pct = ((avg_price - current_price) / avg_price) * 100

    if drop_pct >= stop_loss_pct:
        sell_qty = math.ceil(pos["quantity"] * risk_mult)
        sell_qty = min(sell_qty, pos["quantity"])
        if sell_qty <= 0:
            sell_qty = pos["quantity"]
        return {
            "symbol": pos["ticker"],
            "action": "sell",
            "quantity": sell_qty,
            "reason": (
                f"Stop-loss: current price ({current_price:.2f}) is "
                f"{drop_pct:.1f}% below average purchase price ({avg_price:.2f}). "
                f"Threshold: {stop_loss_pct}%. "
                f"Suggesting to sell {sell_qty} of {pos['quantity']} shares."
            ),
        }
    return None


# ------------------------------------------------------------------
# NEW: Max exposure rule
# ------------------------------------------------------------------


def rule_max_exposure(
    pos: Dict[str, Any],
    ctx: Dict[str, Any],
    cfg: Dict[str, Any],
) -> Optional[Dict[str, Any]]:
    """Propose reducing a position that exceeds the maximum allowed
    portfolio weight."""
    max_exposure_pct = cfg.get("max_exposure_pct", 20.0)
    target_pct = cfg.get("max_exposure_target_pct", 15.0)

    total_value = ctx["total_value"]
    if total_value <= 0:
        return None

    weight_pct = (pos["value"] / total_value) * 100

    if weight_pct > max_exposure_pct:
        # Calculate how many shares to sell to bring weight to target.
        target_value = (target_pct / 100.0) * total_value
        excess_value = pos["value"] - target_value
        current_price = pos.get("current_price", 0)

        if current_price <= 0 or excess_value <= 0:
            return None

        reduce_qty = math.floor(excess_value / current_price)
        if reduce_qty < 1:
            reduce_qty = 1
        reduce_qty = min(reduce_qty, pos["quantity"])

        return {
            "symbol": pos["ticker"],
            "action": "reduce",
            "quantity": reduce_qty,
            "reason": (
                f"Max exposure: {pos['ticker']} represents {weight_pct:.1f}% "
                f"of portfolio (max allowed: {max_exposure_pct}%). "
                f"Suggesting to reduce by {reduce_qty} shares to bring "
                f"weight closer to {target_pct}%."
            ),
        }
    return None


# ------------------------------------------------------------------
# NEW: Cost averaging rule
# ------------------------------------------------------------------


def rule_cost_avg_buy(
    pos: Dict[str, Any],
    ctx: Dict[str, Any],
    cfg: Dict[str, Any],
) -> Optional[Dict[str, Any]]:
    """Propose buying more of a position whose current price is
    significantly below the average purchase price (cost averaging)."""
    threshold_pct = cfg.get("cost_avg_threshold_pct", 10.0)
    cost_avg_amount: float = cfg.get("cost_avg_amount", 50.0)
    cost_avg_tickers: List[str] = cfg.get("cost_avg_tickers", [])
    dca_min_cash: float = cfg.get("dca_min_cash", 100.0)

    ticker = pos["ticker"]

    # Only apply to tickers on the cost-avg list (if configured).
    if cost_avg_tickers and ticker not in cost_avg_tickers:
        return None

    # Skip if already proposed via this rule (tracked via context).
    if ticker in ctx.get("cost_avg_proposed", set()):
        return None

    avg_price = pos.get("avg_price", 0)
    current_price = pos.get("current_price", 0)
    if avg_price <= 0 or current_price <= 0:
        return None

    # Only trigger if the price has dropped below avg by the threshold.
    drop_pct = ((avg_price - current_price) / avg_price) * 100
    if drop_pct < threshold_pct:
        return None

    # Need enough cash.
    if ctx["cash"] < dca_min_cash:
        return None

    buy_qty = math.floor(cost_avg_amount / current_price)
    if buy_qty < 1:
        buy_qty_frac = round(cost_avg_amount / current_price, 4)
        if buy_qty_frac <= 0:
            return None
        buy_qty = buy_qty_frac

    ctx.setdefault("cost_avg_proposed", set()).add(ticker)

    return {
        "symbol": ticker,
        "action": "buy",
        "quantity": buy_qty,
        "reason": (
            f"Cost averaging: {ticker} current price ({current_price:.2f}) is "
            f"{drop_pct:.1f}% below average ({avg_price:.2f}). "
            f"Threshold: {threshold_pct}%. Cash available: {ctx['cash']:.2f}. "
            f"Suggesting to buy ~{cost_avg_amount:.2f} worth ({buy_qty} shares)."
        ),
    }


# ------------------------------------------------------------------
# NEW: Cash reserve rule
# ------------------------------------------------------------------


def rule_cash_reserve(
    pos: Dict[str, Any],
    ctx: Dict[str, Any],
    cfg: Dict[str, Any],
) -> Optional[Dict[str, Any]]:
    """Warn when cash reserves fall below the configured minimum percentage
    of the total portfolio.  This is a portfolio-level rule that fires
    only once (tracked via ``ctx['cash_reserve_warned']``)."""
    cash_reserve_pct = cfg.get("cash_reserve_pct", 5.0)

    # Only fire once per proposal run.
    if ctx.get("cash_reserve_warned"):
        return None

    total_value = ctx["total_value"]
    if total_value <= 0:
        return None

    cash_pct = (ctx["cash"] / total_value) * 100

    if cash_pct < cash_reserve_pct:
        ctx["cash_reserve_warned"] = True

        # Suggest selling the smallest position to free up cash.
        positions = ctx.get("positions", [])
        if positions:
            smallest = min(positions, key=lambda p: p.get("value", 0))
            return {
                "symbol": smallest["ticker"],
                "action": "sell",
                "quantity": smallest.get("quantity", 0),
                "reason": (
                    f"Cash reserve warning: cash is {cash_pct:.1f}% of portfolio "
                    f"(minimum: {cash_reserve_pct}%). "
                    f"Consider selling smallest position ({smallest['ticker']}, "
                    f"value: {smallest.get('value', 0):.2f}) or depositing "
                    f"additional funds."
                ),
            }
        else:
            return {
                "symbol": "",
                "action": "hold",
                "quantity": 0,
                "reason": (
                    f"Cash reserve warning: cash is {cash_pct:.1f}% of portfolio "
                    f"(minimum: {cash_reserve_pct}%). "
                    f"Consider depositing additional funds."
                ),
            }
    return None


# ------------------------------------------------------------------
# DCA for tickers NOT currently in portfolio
# ------------------------------------------------------------------

def _dca_proposals_for_missing_tickers(
    positions: List[Dict[str, Any]],
    ctx: Dict[str, Any],
    cfg: Dict[str, Any],
) -> List[Dict[str, Any]]:
    """Generate DCA proposals for tickers on the DCA list that the user
    does not currently hold (so rule_dca_buy never fires for them)."""
    dca_tickers: List[str] = cfg.get("dca_tickers", [])
    dca_min_cash: float = cfg.get("dca_min_cash", 100.0)
    dca_amount: float = cfg.get("dca_amount", 50.0)

    held = {p["ticker"] for p in positions}
    proposals: List[Dict[str, Any]] = []

    for ticker in dca_tickers:
        if ticker in held:
            continue  # handled by rule_dca_buy
        if ticker in ctx.get("dca_proposed", set()):
            continue
        if ctx["cash"] < dca_min_cash:
            break

        ctx.setdefault("dca_proposed", set()).add(ticker)
        proposals.append({
            "symbol": ticker,
            "action": "buy",
            "quantity": None,  # Price unknown (not in portfolio); agent may look it up.
            "reason": (
                f"DCA buy: {ticker} is on your DCA list but you do not currently "
                f"hold it.  Cash ({ctx['cash']:.2f}) is above minimum "
                f"({dca_min_cash:.2f}).  Consider buying ~{dca_amount:.2f} worth."
            ),
        })

    return proposals


# ------------------------------------------------------------------
# Rule registry
# ------------------------------------------------------------------

RULES: List[RuleFn] = [
    rule_reduce_on_drop,
    rule_take_profit,
    rule_dca_buy,
    rule_stop_loss,
    rule_max_exposure,
    rule_cost_avg_buy,
    rule_cash_reserve,
]


# ------------------------------------------------------------------
# Public interface
# ------------------------------------------------------------------

def generate_proposals(
    positions: List[Dict[str, Any]],
    cash: float,
    total_value: float,
    risk_override: Optional[str] = None,
) -> List[Dict[str, Any]]:
    """Run all rules against every position and return a list of proposals.

    Parameters
    ----------
    positions:
        Normalised position dicts (as produced by the entrypoint).
    cash:
        Available cash.
    total_value:
        Portfolio total value.
    risk_override:
        If set, overrides the risk_mode from config.
    """
    cfg = _load_config()

    risk_mode = risk_override or cfg.get("risk_mode", "medium")
    risk_mult = RISK_MULTIPLIERS.get(risk_mode, 0.5)

    ctx: Dict[str, Any] = {
        "total_value": total_value,
        "cash": cash,
        "risk_mode": risk_mode,
        "risk_multiplier": risk_mult,
        "positions": positions,
    }

    proposals: List[Dict[str, Any]] = []

    for pos in positions:
        for rule_fn in RULES:
            proposal = rule_fn(pos, ctx, cfg)
            if proposal is not None:
                proposals.append(proposal)

    # DCA proposals for tickers not in the portfolio.
    proposals.extend(_dca_proposals_for_missing_tickers(positions, ctx, cfg))

    return proposals
```

### scripts/snapshot.py

```python
"""
Portfolio snapshot storage.

Writes and reads daily JSON snapshots so that the summary mode can compare
today's portfolio value with previous days and track performance over
longer periods (week, month, quarter, year).

Snapshot files are stored in ``<project_root>/snapshots/YYYY-MM-DD.json``.
"""

from __future__ import annotations

import json
import os
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional

# Default directory: <project_root>/snapshots/
_DEFAULT_DIR = Path(__file__).resolve().parents[3] / "snapshots"

# Named periods and their approximate lookback in days.
PERIODS: Dict[str, int] = {
    "1w": 7,
    "1m": 30,
    "3m": 90,
    "1y": 365,
}


def _snapshot_dir() -> Path:
    """Return the snapshot directory, creating it if needed."""
    d = Path(os.environ.get("TRADING212_SNAPSHOT_DIR", str(_DEFAULT_DIR)))
    d.mkdir(parents=True, exist_ok=True)
    return d


def _path_for_date(date_str: str) -> Path:
    return _snapshot_dir() / f"{date_str}.json"


# ------------------------------------------------------------------
# Write
# ------------------------------------------------------------------


def save_snapshot(
    positions: List[Dict[str, Any]],
    cash: float,
    total_value: float,
    date_str: Optional[str] = None,
) -> Path:
    """Persist a portfolio snapshot for the given date (default: today UTC).

    Parameters
    ----------
    positions:
        List of position dicts.  Each must contain at least
        ``ticker``, ``value`` (currentValue in account currency), and
        ``quantity``.  Optionally ``avg_price`` and ``current_price``
        for enriched snapshots.
    cash:
        Available cash in account currency.
    total_value:
        Total portfolio value (positions + cash).
    date_str:
        ISO date string (``YYYY-MM-DD``).  Defaults to today (UTC).

    Returns
    -------
    Path to the written file.
    """
    if date_str is None:
        date_str = datetime.now(timezone.utc).strftime("%Y-%m-%d")

    snapshot: Dict[str, Any] = {
        "date": date_str,
        "total_value": round(total_value, 2),
        "cash": round(cash, 2),
        "positions": [
            {
                "ticker": p["ticker"],
                "value": round(p["value"], 2),
                "quantity": p["quantity"],
                "avg_price": round(p.get("avg_price", 0), 4) if p.get("avg_price") else None,
                "current_price": round(p.get("current_price", 0), 4) if p.get("current_price") else None,
            }
            for p in positions
        ],
    }

    fp = _path_for_date(date_str)
    with open(fp, "w", encoding="utf-8") as fh:
        json.dump(snapshot, fh, indent=2, ensure_ascii=False)
    return fp


# ------------------------------------------------------------------
# Read
# ------------------------------------------------------------------


def load_snapshot(date_str: str) -> Optional[Dict[str, Any]]:
    """Load a snapshot for the given date, or ``None`` if it does not exist."""
    fp = _path_for_date(date_str)
    if not fp.exists():
        return None
    with open(fp, "r", encoding="utf-8") as fh:
        return json.load(fh)


def load_previous_snapshot(
    reference_date: Optional[str] = None,
    max_lookback_days: int = 7,
) -> Optional[Dict[str, Any]]:
    """Find the most recent snapshot *before* ``reference_date``.

    Looks back up to ``max_lookback_days`` calendar days.  Returns ``None``
    if no snapshot is found in that window.
    """
    if reference_date is None:
        ref = datetime.now(timezone.utc).date()
    else:
        ref = datetime.strptime(reference_date, "%Y-%m-%d").date()

    for offset in range(1, max_lookback_days + 1):
        day = ref - timedelta(days=offset)
        snap = load_snapshot(day.strftime("%Y-%m-%d"))
        if snap is not None:
            return snap
    return None


def load_snapshot_for_period(
    period: str,
    reference_date: Optional[str] = None,
    tolerance_days: int = 3,
) -> Optional[Dict[str, Any]]:
    """Load the snapshot closest to the target date for a named period.

    Parameters
    ----------
    period:
        One of ``"1w"``, ``"1m"``, ``"3m"``, ``"1y"``.
    reference_date:
        ISO date string for "today".  Defaults to today (UTC).
    tolerance_days:
        How many days around the target date to search.

    Returns ``None`` if no snapshot is found near the target date.
    """
    lookback = PERIODS.get(period)
    if lookback is None:
        return None

    if reference_date is None:
        ref = datetime.now(timezone.utc).date()
    else:
        ref = datetime.strptime(reference_date, "%Y-%m-%d").date()

    target = ref - timedelta(days=lookback)

    # Search around the target date (prefer exact, then nearby).
    for offset in range(0, tolerance_days + 1):
        for delta in ([0] if offset == 0 else [offset, -offset]):
            candidate = target + timedelta(days=delta)
            if candidate >= ref:
                continue
            snap = load_snapshot(candidate.strftime("%Y-%m-%d"))
            if snap is not None:
                return snap

    return None


def compute_performance(
    current_total: float,
    reference_date: Optional[str] = None,
) -> Dict[str, Optional[Dict[str, float]]]:
    """Compute performance over multiple periods relative to snapshots.

    Returns a dict like::

        {
            "1w": {"change_eur": 50.0, "change_pct": 0.4},
            "1m": {"change_eur": 200.0, "change_pct": 1.6},
            "3m": null,
            "1y": null,
        }
    """
    result: Dict[str, Optional[Dict[str, float]]] = {}

    for period_key in PERIODS:
        snap = load_snapshot_for_period(period_key, reference_date=reference_date)
        if snap is None:
            result[period_key] = None
            continue

        prev_total = snap.get("total_value", 0)
        if prev_total <= 0:
            result[period_key] = None
            continue

        change_eur = round(current_total - prev_total, 2)
        change_pct = round((change_eur / prev_total) * 100, 4)
        result[period_key] = {
            "change_eur": change_eur,
            "change_pct": change_pct,
        }

    return result
```

### scripts/t212_client.py

```python
"""
Trading212 API client.

Handles authentication, rate-limit awareness, caching, retry logic,
and all required REST endpoints for positions, orders, cash, dividends,
and historical orders.
"""

from __future__ import annotations

import base64
import os
import time
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional

import requests

from cache import TTLCache

DEMO_BASE = "https://demo.trading212.com/api/v0"
LIVE_BASE = "https://live.trading212.com/api/v0"

# Human-readable error messages for common HTTP status codes.
_ERROR_MESSAGES: Dict[int, str] = {
    401: "Ongeldige API-credentials. Controleer TRADING212_API_KEY en TRADING212_API_SECRET.",
    403: "Toegang geweigerd. Je API-key heeft onvoldoende rechten voor deze actie.",
    404: "Resource niet gevonden. Controleer of de ticker of order-ID klopt.",
    429: "Rate limit bereikt. Probeer het later opnieuw.",
}

# Maximum number of retries for transient errors (429, 5xx, connection errors).
_MAX_RETRIES = 3


class Trading212Error(Exception):
    """Raised when the Trading212 API returns an error."""

    def __init__(self, status_code: int, message: str) -> None:
        self.status_code = status_code
        self.message = message
        super().__init__(f"HTTP {status_code}: {message}")


class Trading212Client:
    """Thin wrapper around the Trading212 REST API (v0)."""

    def __init__(
        self,
        api_key: Optional[str] = None,
        api_secret: Optional[str] = None,
        demo: Optional[bool] = None,
    ) -> None:
        self.api_key = api_key or os.environ.get("TRADING212_API_KEY", "")
        self.api_secret = api_secret or os.environ.get("TRADING212_API_SECRET", "")

        if not self.api_key or not self.api_secret:
            raise ValueError(
                "TRADING212_API_KEY and TRADING212_API_SECRET must be set "
                "(pass them directly or via environment variables)."
            )

        if demo is None:
            demo = os.environ.get("TRADING212_DEMO", "true").lower() == "true"
        self.demo = demo
        self.base_url = DEMO_BASE if demo else LIVE_BASE

        credentials = f"{self.api_key}:{self.api_secret}"
        encoded = base64.b64encode(credentials.encode()).decode()
        self._headers = {
            "Authorization": f"Basic {encoded}",
            "Content-Type": "application/json",
        }

        # Simple per-endpoint rate-limit tracker (path -> next_allowed_ts).
        self._rate_limits: Dict[str, float] = {}

        # In-memory TTL cache (default 60 seconds).
        self._cache = TTLCache(default_ttl=60.0)

    # ------------------------------------------------------------------
    # Internal helpers
    # ------------------------------------------------------------------

    def _wait_for_rate_limit(self, path: str, min_interval: float) -> None:
        """Block until the rate-limit window for *path* has passed."""
        now = time.time()
        earliest = self._rate_limits.get(path, 0.0)
        if now < earliest:
            time.sleep(earliest - now)
        self._rate_limits[path] = time.time() + min_interval

    @staticmethod
    def _friendly_error(status_code: int, raw_text: str) -> str:
        """Return a human-readable error message for the given status code."""
        friendly = _ERROR_MESSAGES.get(status_code)
        if friendly:
            return f"{friendly} (HTTP {status_code}: {raw_text})"
        if 500 <= status_code < 600:
            return (
                f"Trading212 serverfout (HTTP {status_code}). "
                f"Probeer het later opnieuw. Details: {raw_text}"
            )
        return f"HTTP {status_code}: {raw_text}"

    def _request(
        self,
        method: str,
        path: str,
        *,
        params: Optional[Dict[str, Any]] = None,
        json_body: Optional[Dict[str, Any]] = None,
        min_interval: float = 1.0,
    ) -> Any:
        """Execute an HTTP request with retry logic for transient errors.

        Retries up to ``_MAX_RETRIES`` times for 429 (rate-limited) and
        5xx (server errors), with exponential backoff.  Connection errors
        and timeouts are also retried.
        """
        self._wait_for_rate_limit(path, min_interval)
        url = f"{self.base_url}{path}"

        last_error: Optional[Exception] = None

        for attempt in range(_MAX_RETRIES):
            try:
                response = requests.request(
                    method,
                    url,
                    headers=self._headers,
                    params=params,
                    json=json_body,
                    timeout=30,
                )
            except requests.ConnectionError as exc:
                last_error = exc
                backoff = 2 ** attempt
                time.sleep(backoff)
                continue
            except requests.Timeout as exc:
                last_error = exc
                backoff = 2 ** attempt
                time.sleep(backoff)
                continue

            if response.status_code == 429:
                retry_after = float(response.headers.get("Retry-After", str(2 ** attempt)))
                time.sleep(retry_after)
                last_error = Trading212Error(429, self._friendly_error(429, response.text))
                continue

            if 500 <= response.status_code < 600:
                backoff = 2 ** attempt
                time.sleep(backoff)
                last_error = Trading212Error(
                    response.status_code,
                    self._friendly_error(response.status_code, response.text),
                )
                continue

            # Non-retryable error.
            if not response.ok:
                raise Trading212Error(
                    response.status_code,
                    self._friendly_error(response.status_code, response.text),
                )

            # Success.
            if response.content:
                return response.json()
            return None

        # All retries exhausted.
        if last_error is not None:
            if isinstance(last_error, Trading212Error):
                raise last_error
            raise Trading212Error(
                0,
                f"Verbinding met Trading212 mislukt na {_MAX_RETRIES} pogingen: {last_error}",
            )
        return None

    # ------------------------------------------------------------------
    # Account
    # ------------------------------------------------------------------

    def get_cash(self) -> Dict[str, Any]:
        """Return account cash balance information (cached 60s)."""
        return self._cache.cached_call(
            "cash",
            self._request,
            "GET",
            "/equity/account/cash",
            min_interval=1.0,
        )

    # ------------------------------------------------------------------
    # Positions
    # ------------------------------------------------------------------

    def get_positions(self, ticker: Optional[str] = None) -> List[Dict[str, Any]]:
        """Return all open positions (cached 60s, optionally filtered by ticker)."""
        cache_key = f"positions:{ticker or 'all'}"

        def _fetch() -> List[Dict[str, Any]]:
            params = {}
            if ticker:
                params["ticker"] = ticker
            result = self._request(
                "GET", "/equity/positions", params=params or None, min_interval=1.0
            )
            if result is None:
                return []
            return result if isinstance(result, list) else [result]

        return self._cache.cached_call(cache_key, _fetch)

    # ------------------------------------------------------------------
    # Pending orders
    # ------------------------------------------------------------------

    def get_pending_orders(self) -> List[Dict[str, Any]]:
        """Return all currently pending (unfilled) orders."""
        result = self._request("GET", "/equity/orders", min_interval=5.0)
        if result is None:
            return []
        return result if isinstance(result, list) else [result]

    def get_pending_order_by_id(self, order_id: int) -> Dict[str, Any]:
        """Return a single pending order by its ID."""
        return self._request("GET", f"/equity/orders/{order_id}", min_interval=1.0)

    # ------------------------------------------------------------------
    # Place orders
    # ------------------------------------------------------------------

    def place_market_order(
        self,
        ticker: str,
        quantity: float,
        extended_hours: bool = False,
    ) -> Dict[str, Any]:
        """Place a market order. Use negative quantity for sell."""
        body: Dict[str, Any] = {
            "ticker": ticker,
            "quantity": quantity,
            "extendedHours": extended_hours,
        }
        # Invalidate position/cash cache after placing an order.
        self._cache.clear()
        return self._request(
            "POST",
            "/equity/orders/market",
            json_body=body,
            min_interval=1.2,
        )

    def place_limit_order(
        self,
        ticker: str,
        quantity: float,
        limit_price: float,
        time_in_force: str = "GOOD_TILL_CANCEL",
    ) -> Dict[str, Any]:
        """Place a limit order. Use negative quantity for sell."""
        body: Dict[str, Any] = {
            "ticker": ticker,
            "quantity": quantity,
            "limitPrice": limit_price,
            "timeInForce": time_in_force,
        }
        self._cache.clear()
        return self._request(
            "POST",
            "/equity/orders/limit",
            json_body=body,
            min_interval=2.0,
        )

    def cancel_order(self, order_id: int) -> None:
        """Cancel a pending order by its ID."""
        self._cache.clear()
        self._request(
            "DELETE",
            f"/equity/orders/{order_id}",
            min_interval=1.2,
        )

    # ------------------------------------------------------------------
    # Historical data
    # ------------------------------------------------------------------

    def get_historical_orders(
        self,
        ticker: Optional[str] = None,
        limit: int = 50,
        cursor: Optional[int] = None,
    ) -> Dict[str, Any]:
        """Return historical (filled/cancelled) orders.

        Returns ``{"items": [...], "nextPagePath": "..."}``
        """
        params: Dict[str, Any] = {"limit": limit}
        if ticker:
            params["ticker"] = ticker
        if cursor is not None:
            params["cursor"] = cursor
        return self._request(
            "GET",
            "/equity/history/orders",
            params=params,
            min_interval=10.0,  # 6 req / 60 s
        )

    def get_all_historical_orders(
        self,
        ticker: Optional[str] = None,
        max_pages: int = 20,
    ) -> List[Dict[str, Any]]:
        """Paginate through all historical orders and return a flat list."""
        all_items: List[Dict[str, Any]] = []
        cursor: Optional[int] = None

        for _ in range(max_pages):
            data = self.get_historical_orders(ticker=ticker, limit=50, cursor=cursor)
            items = data.get("items", [])
            all_items.extend(items)

            next_path = data.get("nextPagePath")
            if not next_path or not items:
                break

            # Extract cursor from nextPagePath query string.
            try:
                from urllib.parse import parse_qs, urlparse
                parsed = urlparse(next_path)
                qs = parse_qs(parsed.query)
                cursor_vals = qs.get("cursor", [])
                cursor = int(cursor_vals[0]) if cursor_vals else None
            except (ValueError, IndexError):
                break

            if cursor is None:
                break

        return all_items

    def get_dividends(
        self,
        ticker: Optional[str] = None,
        limit: int = 50,
        cursor: Optional[int] = None,
    ) -> Dict[str, Any]:
        """Return paid-out dividends.

        Returns ``{"items": [...], "nextPagePath": "..."}``
        """
        params: Dict[str, Any] = {"limit": limit}
        if ticker:
            params["ticker"] = ticker
        if cursor is not None:
            params["cursor"] = cursor
        return self._request(
            "GET",
            "/equity/history/dividends",
            params=params,
            min_interval=10.0,
        )

    def get_all_dividends(
        self,
        ticker: Optional[str] = None,
        max_pages: int = 20,
    ) -> List[Dict[str, Any]]:
        """Paginate through all dividends and return a flat list."""
        all_items: List[Dict[str, Any]] = []
        cursor: Optional[int] = None

        for _ in range(max_pages):
            data = self.get_dividends(ticker=ticker, limit=50, cursor=cursor)
            items = data.get("items", [])
            all_items.extend(items)

            next_path = data.get("nextPagePath")
            if not next_path or not items:
                break

            try:
                from urllib.parse import parse_qs, urlparse
                parsed = urlparse(next_path)
                qs = parse_qs(parsed.query)
                cursor_vals = qs.get("cursor", [])
                cursor = int(cursor_vals[0]) if cursor_vals else None
            except (ValueError, IndexError):
                break

            if cursor is None:
                break

        return all_items

    def get_transactions(
        self,
        limit: int = 50,
        cursor: Optional[str] = None,
    ) -> Dict[str, Any]:
        """Return account transactions (deposits, withdrawals, fees).

        Returns ``{"items": [...], "nextPagePath": "..."}``
        """
        params: Dict[str, Any] = {"limit": limit}
        if cursor:
            params["cursor"] = cursor
        return self._request(
            "GET",
            "/equity/history/transactions",
            params=params,
            min_interval=10.0,
        )

    # ------------------------------------------------------------------
    # Helpers
    # ------------------------------------------------------------------

    def get_todays_orders(self) -> List[Dict[str, Any]]:
        """Convenience: return only orders filled today (UTC)."""
        today_str = datetime.now(timezone.utc).strftime("%Y-%m-%d")
        data = self.get_historical_orders(limit=50)
        items = data.get("items", [])
        todays: List[Dict[str, Any]] = []
        for item in items:
            fill = item.get("fill", {})
            filled_at = fill.get("filledAt", "")
            if filled_at.startswith(today_str):
                todays.append(item)
        return todays

    def get_todays_dividends(self) -> List[Dict[str, Any]]:
        """Convenience: return only dividends paid today (UTC)."""
        today_str = datetime.now(timezone.utc).strftime("%Y-%m-%d")
        data = self.get_dividends(limit=50)
        items = data.get("items", [])
        return [
            d for d in items if d.get("paidOn", "").startswith(today_str)
        ]
```

### scripts/trading212_skill.py

```python
#!/usr/bin/env python3
"""
Trading212 OpenClaw Skill -- main entrypoint.

Usage
-----
  python trading212_skill.py --mode summary
  python trading212_skill.py --mode propose [--risk low|medium|high]
  python trading212_skill.py --mode execute_trade --params '{"symbol":"AAPL_US_EQ","side":"sell","quantity":5,"order_type":"market"}'
  python trading212_skill.py --mode dividends
  python trading212_skill.py --mode history [--params '{"ticker":"AAPL_US_EQ","days":30}']
  python trading212_skill.py --mode watchlist
  python trading212_skill.py --mode allocation [--rebalance]

All output is structured JSON written to stdout so the calling agent
can parse and present it.
"""

from __future__ import annotations

import argparse
import json
import math
import os
import sys
from collections import defaultdict
from datetime import datetime, timedelta, timezone
from pathlib import Path

# Load .env from project root before any Trading212 imports.
_env_path = Path(__file__).resolve().parents[3] / ".env"
if _env_path.exists():
    from dotenv import load_dotenv
    load_dotenv(_env_path)
from typing import Any, Dict, List, Optional

import yaml

# Ensure the scripts directory is on the import path.
_SCRIPTS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(_SCRIPTS_DIR))

from t212_client import Trading212Client, Trading212Error  # noqa: E402
from snapshot import (  # noqa: E402
    compute_performance,
    load_previous_snapshot,
    save_snapshot,
)
from proposal_rules import generate_proposals  # noqa: E402

# Skill root for config files (parent of scripts/).
_PROJECT_ROOT = Path(__file__).resolve().parents[1]


# ------------------------------------------------------------------
# Helpers
# ------------------------------------------------------------------

def _output(data: Dict[str, Any]) -> None:
    """Print structured JSON to stdout and exit cleanly."""
    print(json.dumps(data, indent=2, ensure_ascii=False, default=str))


def _error(message: str, code: str = "error") -> None:
    """Print a structured error and exit with code 1."""
    _output({"status": "error", "code": code, "message": message})
    sys.exit(1)


def _build_position_record(pos: Dict[str, Any]) -> Dict[str, Any]:
    """Normalise a raw Trading212 position into a flat dict."""
    instrument = pos.get("instrument", {})
    wallet = pos.get("walletImpact", {})
    return {
        "ticker": instrument.get("ticker", pos.get("ticker", "")),
        "name": instrument.get("name", ""),
        "isin": instrument.get("isin", ""),
        "currency": instrument.get("currency", ""),
        "quantity": pos.get("quantity", 0),
        "avg_price": pos.get("averagePricePaid", 0),
        "current_price": pos.get("currentPrice", 0),
        "value": wallet.get("currentValue", 0),
        "total_cost": wallet.get("totalCost", 0),
        "unrealized_pnl": wallet.get("unrealizedProfitLoss", 0),
        "fx_impact": wallet.get("fxImpact", 0),
        "wallet_currency": wallet.get("currency", ""),
    }


def _extract_cash(cash_data: Any) -> float:
    """Extract the cash amount from whatever the API returns."""
    if isinstance(cash_data, dict):
        return float(cash_data.get("free", cash_data.get("cash", 0.0)))
    if isinstance(cash_data, (int, float)):
        return float(cash_data)
    return 0.0


def _load_yaml_config(filename: str) -> Dict[str, Any]:
    """Load a YAML config file from the config/ directory."""
    path = _PROJECT_ROOT / "config" / filename
    if not path.exists():
        return {}
    with open(path, "r", encoding="utf-8") as fh:
        return yaml.safe_load(fh) or {}


# ------------------------------------------------------------------
# Mode: summary
# ------------------------------------------------------------------

def _run_summary(client: Trading212Client) -> None:
    today_str = datetime.now(timezone.utc).strftime("%Y-%m-%d")

    # 1. Fetch live data
    raw_positions = client.get_positions()
    cash_data = client.get_cash()

    positions = [_build_position_record(p) for p in raw_positions]
    cash = _extract_cash(cash_data)
    total_value = sum(p["value"] for p in positions) + cash

    # 2. Compare with previous snapshot
    prev = load_previous_snapshot(reference_date=today_str)
    daily_change_eur: Optional[float] = None
    daily_change_pct: Optional[float] = None

    if prev is not None:
        prev_total = prev.get("total_value", 0)
        if prev_total > 0:
            daily_change_eur = round(total_value - prev_total, 2)
            daily_change_pct = round((daily_change_eur / prev_total) * 100, 4)

    # 3. Per-position daily change (if previous snapshot has that ticker)
    prev_positions_map: Dict[str, float] = {}
    if prev is not None:
        for pp in prev.get("positions", []):
            prev_positions_map[pp["ticker"]] = pp["value"]

    for pos in positions:
        prev_val = prev_positions_map.get(pos["ticker"])
        if prev_val is not None and prev_val > 0:
            change = pos["value"] - prev_val
            pos["daily_change_eur"] = round(change, 2)
            pos["daily_change_pct"] = round((change / prev_val) * 100, 4)
        else:
            pos["daily_change_eur"] = None
            pos["daily_change_pct"] = None

    # 4. Top gainers / losers
    ranked = [p for p in positions if p["daily_change_pct"] is not None]
    ranked.sort(key=lambda p: p["daily_change_pct"], reverse=True)  # type: ignore[arg-type]

    top_n = min(5, len(ranked))
    top_gainers = [
        {
            "ticker": p["ticker"],
            "name": p["name"],
            "daily_pct": p["daily_change_pct"],
            "contribution_eur": p["daily_change_eur"],
        }
        for p in ranked[:top_n]
        if p["daily_change_pct"] is not None and p["daily_change_pct"] > 0
    ]
    top_losers = [
        {
            "ticker": p["ticker"],
            "name": p["name"],
            "daily_pct": p["daily_change_pct"],
            "contribution_eur": p["daily_change_eur"],
        }
        for p in reversed(ranked[-top_n:])
        if p["daily_change_pct"] is not None and p["daily_change_pct"] < 0
    ]

    # 5. Notable events (orders + dividends today)
    notable_events: List[Dict[str, Any]] = []
    try:
        todays_orders = client.get_todays_orders()
        for item in todays_orders:
            order = item.get("order", {})
            fill = item.get("fill", {})
            inst = order.get("instrument", {})
            side = order.get("side", "")
            qty = fill.get("quantity", order.get("filledQuantity", 0))
            notable_events.append({
                "type": side.lower(),
                "ticker": inst.get("ticker", order.get("ticker", "")),
                "desc": f"{'Koop' if side == 'BUY' else 'Verkoop'} {abs(qty)}x {inst.get('name', '')}",
            })
    except Trading212Error:
        pass  # Non-critical; skip if rate-limited.

    try:
        todays_dividends = client.get_todays_dividends()
        for div in todays_dividends:
            inst = div.get("instrument", {})
            notable_events.append({
                "type": "dividend",
                "ticker": inst.get("ticker", div.get("ticker", "")),
                "desc": f"Dividend {div.get('amount', '?')} {div.get('currency', '')} voor {inst.get('name', '')}",
            })
    except Trading212Error:
        pass

    # 6. Save today's snapshot for future comparison (enriched with prices)
    snapshot_positions = [
        {
            "ticker": p["ticker"],
            "value": p["value"],
            "quantity": p["quantity"],
            "avg_price": p.get("avg_price"),
            "current_price": p.get("current_price"),
        }
        for p in positions
    ]
    save_snapshot(snapshot_positions, cash, total_value, date_str=today_str)

    # 7. Multi-period performance
    performance = compute_performance(total_value, reference_date=today_str)

    # 8. Build output
    result: Dict[str, Any] = {
        "mode": "summary",
        "date": today_str,
        "environment": "demo" if client.demo else "live",
        "portfolio": {
            "total_value": round(total_value, 2),
            "cash": round(cash, 2),
            "invested": round(total_value - cash, 2),
            "daily_change_eur": daily_change_eur,
            "daily_change_pct": daily_change_pct,
        },
        "performance": performance,
        "positions": positions,
        "top_gainers": top_gainers,
        "top_losers": top_losers,
        "notable_events": notable_events,
    }
    _output(result)


# ------------------------------------------------------------------
# Mode: propose
# ------------------------------------------------------------------

def _run_propose(client: Trading212Client, risk_mode: Optional[str] = None) -> None:
    today_str = datetime.now(timezone.utc).strftime("%Y-%m-%d")

    raw_positions = client.get_positions()
    cash_data = client.get_cash()

    positions = [_build_position_record(p) for p in raw_positions]
    cash = _extract_cash(cash_data)
    total_value = sum(p["value"] for p in positions) + cash

    # Attach daily change from snapshot if available
    prev = load_previous_snapshot(reference_date=today_str)
    prev_map: Dict[str, float] = {}
    if prev is not None:
        for pp in prev.get("positions", []):
            prev_map[pp["ticker"]] = pp["value"]
    for pos in positions:
        prev_val = prev_map.get(pos["ticker"])
        if prev_val is not None and prev_val > 0:
            pos["daily_change_pct"] = round(
                ((pos["value"] - prev_val) / prev_val) * 100, 4
            )
        else:
            pos["daily_change_pct"] = None

    proposals = generate_proposals(
        positions=positions,
        cash=cash,
        total_value=total_value,
        risk_override=risk_mode,
    )

    result: Dict[str, Any] = {
        "mode": "propose",
        "date": today_str,
        "environment": "demo" if client.demo else "live",
        "portfolio_value": round(total_value, 2),
        "cash": round(cash, 2),
        "proposals": proposals,
    }
    _output(result)


# ------------------------------------------------------------------
# Mode: execute_trade (with order validation)
# ------------------------------------------------------------------

def _run_execute_trade(client: Trading212Client, params: Dict[str, Any]) -> None:
    symbol = params.get("symbol", "")
    order_type = params.get("order_type", "market")
    side = params.get("side", "")
    quantity = params.get("quantity", 0)
    limit_price = params.get("limit_price")

    if not symbol:
        _error("Missing required parameter: symbol")
    if side not in ("buy", "sell"):
        _error("Parameter 'side' must be 'buy' or 'sell'")
    if not quantity or quantity <= 0:
        _error("Parameter 'quantity' must be a positive number")

    # -- Order validation --
    if side == "buy":
        # Check if enough cash is available.
        try:
            cash_data = client.get_cash()
            cash = _extract_cash(cash_data)
            # For market orders, use current position price estimate.
            # For limit orders, use the limit price.
            estimated_price = float(limit_price) if limit_price else None
            if estimated_price is None:
                # Try to get current price from positions.
                positions = client.get_positions(ticker=symbol)
                if positions:
                    pos = positions[0]
                    estimated_price = pos.get("currentPrice", 0)
            if estimated_price and estimated_price > 0:
                estimated_cost = float(quantity) * estimated_price
                if estimated_cost > cash:
                    _error(
                        f"Onvoldoende cash voor koop. Geschatte kosten: "
                        f"{estimated_cost:.2f}, beschikbaar: {cash:.2f}.",
                        code="validation_error",
                    )
        except Trading212Error:
            pass  # Proceed anyway; the API will reject if insufficient funds.

    elif side == "sell":
        # Check if enough shares are held.
        try:
            positions = client.get_positions(ticker=symbol)
            if positions:
                held_qty = sum(p.get("quantity", 0) for p in positions)
                if float(quantity) > held_qty:
                    _error(
                        f"Onvoldoende aandelen om te verkopen. Gevraagd: "
                        f"{quantity}, in bezit: {held_qty}.",
                        code="validation_error",
                    )
            else:
                _error(
                    f"Geen positie gevonden voor {symbol}. Kan niet verkopen.",
                    code="validation_error",
                )
        except Trading212Error:
            pass

    # Trading212 convention: sell = negative quantity.
    signed_qty = float(quantity) if side == "buy" else -float(quantity)

    try:
        if order_type == "limit":
            if limit_price is None:
                _error("limit_price is required for limit orders")
            resp = client.place_limit_order(
                ticker=symbol,
                quantity=signed_qty,
                limit_price=float(limit_price),
            )
        else:
            resp = client.place_market_order(ticker=symbol, quantity=signed_qty)

        result: Dict[str, Any] = {
            "mode": "execute_trade",
            "environment": "demo" if client.demo else "live",
            "order_id": resp.get("id"),
            "status": resp.get("status", "UNKNOWN"),
            "side": resp.get("side", side.upper()),
            "ticker": resp.get("ticker", symbol),
            "quantity": abs(signed_qty),
            "order_type": resp.get("type", order_type.upper()),
            "error": None,
        }
        _output(result)

    except Trading212Error as exc:
        result = {
            "mode": "execute_trade",
            "environment": "demo" if client.demo else "live",
            "order_id": None,
            "status": "REJECTED",
            "error": exc.message,
        }
        _output(result)
        sys.exit(1)


# ------------------------------------------------------------------
# Mode: dividends
# ------------------------------------------------------------------

def _run_dividends(client: Trading212Client) -> None:
    today_str = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    one_year_ago = (datetime.now(timezone.utc) - timedelta(days=365)).strftime("%Y-%m-%d")

    all_dividends = client.get_all_dividends()

    # Group by ticker.
    per_ticker: Dict[str, Dict[str, Any]] = defaultdict(lambda: {
        "ticker": "",
        "total": 0.0,
        "last_12m": 0.0,
        "last_paid": None,
        "payments": 0,
        "payments_12m": 0,
    })

    total_all = 0.0
    total_12m = 0.0
    calendar: List[Dict[str, Any]] = []

    for div in all_dividends:
        instrument = div.get("instrument", {})
        ticker = instrument.get("ticker", div.get("ticker", ""))
        amount = float(div.get("amount", 0))
        paid_on = div.get("paidOn", "")

        if not ticker:
            continue

        entry = per_ticker[ticker]
        entry["ticker"] = ticker
        entry["total"] += amount
        entry["payments"] += 1
        total_all += amount

        if paid_on >= one_year_ago:
            entry["last_12m"] += amount
            entry["payments_12m"] += 1
            total_12m += amount

        if entry["last_paid"] is None or paid_on > entry["last_paid"]:
            entry["last_paid"] = paid_on

    # Build calendar (most recent payment per ticker).
    for ticker, data in per_ticker.items():
        if data["last_paid"]:
            calendar.append({
                "ticker": ticker,
                "last_paid": data["last_paid"],
                "amount": round(data["total"] / max(data["payments"], 1), 2),
            })
    calendar.sort(key=lambda x: x["last_paid"] or "", reverse=True)

    # Build per-ticker list with estimated annual yield.
    per_ticker_list: List[Dict[str, Any]] = []
    for ticker, data in sorted(per_ticker.items()):
        estimated_annual = 0.0
        if data["payments_12m"] > 0:
            avg_payment = data["last_12m"] / data["payments_12m"]
            # Estimate based on quarterly dividends (4x/year) or frequency seen.
            estimated_annual = round(avg_payment * max(data["payments_12m"], 1), 2)

        per_ticker_list.append({
            "ticker": ticker,
            "total": round(data["total"], 2),
            "last_12m": round(data["last_12m"], 2),
            "last_paid": data["last_paid"],
            "estimated_annual": estimated_annual,
        })

    result: Dict[str, Any] = {
        "mode": "dividends",
        "date": today_str,
        "environment": "demo" if client.demo else "live",
        "total_dividends_received": round(total_all, 2),
        "last_12_months": round(total_12m, 2),
        "per_ticker": per_ticker_list,
        "calendar": calendar,
    }
    _output(result)


# ------------------------------------------------------------------
# Mode: history
# ------------------------------------------------------------------

def _run_history(client: Trading212Client, params: Optional[Dict[str, Any]] = None) -> None:
    today_str = datetime.now(timezone.utc).strftime("%Y-%m-%d")

    ticker_filter = None
    period_days = None
    if params:
        ticker_filter = params.get("ticker")
        period_days = params.get("days")

    all_orders = client.get_all_historical_orders(ticker=ticker_filter)

    # Filter by date range if specified.
    if period_days:
        cutoff = (datetime.now(timezone.utc) - timedelta(days=int(period_days))).strftime("%Y-%m-%d")
        filtered = []
        for item in all_orders:
            fill = item.get("fill", {})
            filled_at = fill.get("filledAt", "")
            order_date = item.get("order", {}).get("dateCreated", "")
            date_str = filled_at or order_date
            if date_str >= cutoff:
                filtered.append(item)
        all_orders = filtered

    # Calculate realized P&L per ticker.
    ticker_stats: Dict[str, Dict[str, Any]] = defaultdict(lambda: {
        "ticker": "",
        "buys": 0,
        "sells": 0,
        "total_buy_value": 0.0,
        "total_sell_value": 0.0,
    })

    orders_output: List[Dict[str, Any]] = []

    for item in all_orders:
        order = item.get("order", {})
        fill = item.get("fill", {})
        inst = order.get("instrument", {})

        ticker = inst.get("ticker", order.get("ticker", ""))
        side = order.get("side", "")
        status = order.get("status", "")
        fill_price = float(fill.get("price", 0))
        fill_qty = float(fill.get("quantity", 0))
        filled_at = fill.get("filledAt", "")

        if not ticker:
            continue

        stats = ticker_stats[ticker]
        stats["ticker"] = ticker

        if side == "BUY" and fill_qty > 0:
            stats["buys"] += 1
            stats["total_buy_value"] += fill_price * fill_qty
        elif side == "SELL" and fill_qty > 0:
            stats["sells"] += 1
            stats["total_sell_value"] += fill_price * fill_qty

        orders_output.append({
            "ticker": ticker,
            "side": side.lower() if side else status.lower(),
            "quantity": fill_qty if fill_qty else order.get("filledQuantity", 0),
            "price": fill_price,
            "status": status,
            "date": filled_at or order.get("dateCreated", ""),
        })

    # Calculate approximate realized P&L.
    total_realized_pnl = 0.0
    per_ticker_list: List[Dict[str, Any]] = []

    for ticker, stats in sorted(ticker_stats.items()):
        realized = stats["total_sell_value"] - (
            stats["total_buy_value"] * (stats["sells"] / max(stats["buys"], 1))
            if stats["buys"] > 0 else 0
        )
        total_realized_pnl += realized
        per_ticker_list.append({
            "ticker": ticker,
            "buys": stats["buys"],
            "sells": stats["sells"],
            "realized_pnl": round(realized, 2),
        })

    result: Dict[str, Any] = {
        "mode": "history",
        "date": today_str,
        "environment": "demo" if client.demo else "live",
        "period_days": period_days,
        "total_orders": len(all_orders),
        "realized_pnl": round(total_realized_pnl, 2),
        "per_ticker": per_ticker_list,
        "orders": orders_output,
    }
    _output(result)


# ------------------------------------------------------------------
# Mode: watchlist
# ------------------------------------------------------------------

def _run_watchlist(client: Trading212Client) -> None:
    today_str = datetime.now(timezone.utc).strftime("%Y-%m-%d")

    config = _load_yaml_config("watchlist.yaml")
    watchlist_items = config.get("watchlist", [])

    if not watchlist_items:
        _output({
            "mode": "watchlist",
            "date": today_str,
            "environment": "demo" if client.demo else "live",
            "items": [],
            "message": "Watchlist is leeg. Voeg tickers toe aan config/watchlist.yaml.",
        })
        return

    # Build a map of current positions for price lookup.
    raw_positions = client.get_positions()
    positions = [_build_position_record(p) for p in raw_positions]
    price_map: Dict[str, float] = {
        p["ticker"]: p["current_price"] for p in positions
    }
    held_set = {p["ticker"] for p in positions}

    items_output: List[Dict[str, Any]] = []
    alerts: List[Dict[str, Any]] = []

    for entry in watchlist_items:
        ticker = entry.get("ticker", "")
        if not ticker:
            continue

        alert_below = entry.get("alert_below")
        alert_above = entry.get("alert_above")
        current_price = price_map.get(ticker)
        is_held = ticker in held_set

        item: Dict[str, Any] = {
            "ticker": ticker,
            "held": is_held,
            "current_price": current_price,
            "alert_below": alert_below,
            "alert_above": alert_above,
            "triggered_alerts": [],
        }

        if current_price is not None:
            if alert_below is not None and current_price < alert_below:
                alert = {
                    "ticker": ticker,
                    "type": "below",
                    "threshold": alert_below,
                    "current_price": current_price,
                    "message": (
                        f"{ticker} prijs ({current_price:.2f}) is onder de "
                        f"drempel ({alert_below:.2f})."
                    ),
                }
                item["triggered_alerts"].append(alert)
                alerts.append(alert)

            if alert_above is not None and current_price > alert_above:
                alert = {
                    "ticker": ticker,
                    "type": "above",
                    "threshold": alert_above,
                    "current_price": current_price,
                    "message": (
                        f"{ticker} prijs ({current_price:.2f}) is boven de "
                        f"drempel ({alert_above:.2f})."
                    ),
                }
                item["triggered_alerts"].append(alert)
                alerts.append(alert)

        items_output.append(item)

    result: Dict[str, Any] = {
        "mode": "watchlist",
        "date": today_str,
        "environment": "demo" if client.demo else "live",
        "items": items_output,
        "triggered_alerts": alerts,
    }
    _output(result)


# ------------------------------------------------------------------
# Mode: allocation
# ------------------------------------------------------------------

def _run_allocation(client: Trading212Client, rebalance: bool = False) -> None:
    today_str = datetime.now(timezone.utc).strftime("%Y-%m-%d")

    config = _load_yaml_config("allocation.yaml")
    target_alloc = config.get("target_allocation", {})

    raw_positions = client.get_positions()
    cash_data = client.get_cash()

    positions = [_build_position_record(p) for p in raw_positions]
    cash = _extract_cash(cash_data)
    total_value = sum(p["value"] for p in positions) + cash

    if total_value <= 0:
        _error("Portfolio waarde is 0. Kan allocatie niet berekenen.")

    # Current allocation.
    current_alloc: List[Dict[str, Any]] = []
    for pos in positions:
        weight = (pos["value"] / total_value) * 100
        target = target_alloc.get(pos["ticker"])
        deviation = round(weight - target, 2) if target is not None else None
        current_alloc.append({
            "ticker": pos["ticker"],
            "name": pos["name"],
            "value": round(pos["value"], 2),
            "current_weight_pct": round(weight, 2),
            "target_weight_pct": target,
            "deviation_pct": deviation,
        })

    # Cash allocation.
    cash_weight = (cash / total_value) * 100
    cash_target = target_alloc.get("_cash")
    cash_deviation = round(cash_weight - cash_target, 2) if cash_target is not None else None

    # Target tickers not currently held.
    held_tickers = {p["ticker"] for p in positions}
    missing_targets: List[Dict[str, Any]] = []
    for ticker, target_pct in target_alloc.items():
        if ticker == "_cash":
            continue
        if ticker not in held_tickers:
            missing_targets.append({
                "ticker": ticker,
                "target_weight_pct": target_pct,
                "current_weight_pct": 0.0,
                "deviation_pct": round(-target_pct, 2),
            })

    # Rebalancing proposals.
    rebalance_proposals: List[Dict[str, Any]] = []
    if rebalance and target_alloc:
        for entry in current_alloc:
            target = entry["target_weight_pct"]
            if target is None:
                continue
            deviation = entry["deviation_pct"]
            if deviation is None:
                continue

            ticker = entry["ticker"]
            if abs(deviation) < 1.0:
                continue  # Within 1% tolerance.

            target_value = (target / 100.0) * total_value
            diff_value = target_value - entry["value"]

            # Find current price.
            current_price = 0.0
            for pos in positions:
                if pos["ticker"] == ticker:
                    current_price = pos.get("current_price", 0)
                    break

            if current_price <= 0:
                continue

            qty = abs(math.floor(diff_value / current_price))
            if qty < 1:
                continue

            action = "buy" if diff_value > 0 else "sell"
            rebalance_proposals.append({
                "symbol": ticker,
                "action": action,
                "quantity": qty,
                "reason": (
                    f"Rebalance: {ticker} is {abs(deviation):.1f}% "
                    f"{'boven' if deviation > 0 else 'onder'} target ({target}%). "
                    f"{'Koop' if action == 'buy' else 'Verkoop'} {qty} aandelen "
                    f"om dichter bij doelallocatie te komen."
                ),
            })

        # Proposals for missing target tickers.
        for missing in missing_targets:
            ticker = missing["ticker"]
            target_pct = missing["target_weight_pct"]
            target_value = (target_pct / 100.0) * total_value
            rebalance_proposals.append({
                "symbol": ticker,
                "action": "buy",
                "quantity": None,  # Price unknown.
                "reason": (
                    f"Rebalance: {ticker} is niet in portfolio maar heeft "
                    f"target allocatie van {target_pct}%. "
                    f"Overweeg ~{target_value:.2f} te investeren."
                ),
            })

    result: Dict[str, Any] = {
        "mode": "allocation",
        "date": today_str,
        "environment": "demo" if client.demo else "live",
        "portfolio_value": round(total_value, 2),
        "cash": {
            "value": round(cash, 2),
            "current_weight_pct": round(cash_weight, 2),
            "target_weight_pct": cash_target,
            "deviation_pct": cash_deviation,
        },
        "positions": current_alloc,
        "missing_targets": missing_targets,
    }

    if rebalance:
        result["rebalance_proposals"] = rebalance_proposals

    _output(result)


# ------------------------------------------------------------------
# CLI
# ------------------------------------------------------------------

def main() -> None:
    parser = argparse.ArgumentParser(description="Trading212 skill for OpenClaw")
    parser.add_argument(
        "--mode",
        required=True,
        choices=[
            "summary",
            "propose",
            "execute_trade",
            "dividends",
            "history",
            "watchlist",
            "allocation",
        ],
        help="Skill mode to run",
    )
    parser.add_argument(
        "--risk",
        choices=["low", "medium", "high"],
        default=None,
        help="Risk mode override for propose mode",
    )
    parser.add_argument(
        "--params",
        type=str,
        default=None,
        help="JSON string with parameters (used by execute_trade, history)",
    )
    parser.add_argument(
        "--rebalance",
        action="store_true",
        default=False,
        help="Generate rebalancing proposals (allocation mode only)",
    )
    args = parser.parse_args()

    try:
        client = Trading212Client()
    except ValueError as exc:
        _error(str(exc), code="config_error")

    if args.mode == "summary":
        _run_summary(client)
    elif args.mode == "propose":
        _run_propose(client, risk_mode=args.risk)
    elif args.mode == "execute_trade":
        if not args.params:
            _error("--params is required for execute_trade mode")
        try:
            params = json.loads(args.params)
        except json.JSONDecodeError as exc:
            _error(f"Invalid JSON in --params: {exc}")
        _run_execute_trade(client, params)
    elif args.mode == "dividends":
        _run_dividends(client)
    elif args.mode == "history":
        params = None
        if args.params:
            try:
                params = json.loads(args.params)
            except json.JSONDecodeError as exc:
                _error(f"Invalid JSON in --params: {exc}")
        _run_history(client, params)
    elif args.mode == "watchlist":
        _run_watchlist(client)
    elif args.mode == "allocation":
        _run_allocation(client, rebalance=args.rebalance)


if __name__ == "__main__":
    main()
```

