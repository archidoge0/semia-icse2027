---
name: horizon-trader
version: 0.4.16
description: "v0.4.16 - Trade prediction markets (Polymarket, Kalshi) - positions, orders, risk management, Kelly sizing, wallet analytics, Monte Carlo, arbitrage, quantitative analytics, AFML (bars, labeling, fractional differentiation, HRP, denoising), multi-strategy orchestration, alpha research, tier-gated features, and market discovery."
emoji: "\U0001F4C8"
metadata:
  openclaw:
    requires:
      env:
        - HORIZON_API_KEY
    primaryEnv: HORIZON_API_KEY
    install:
      - id: pip
        kind: uv
        formula: horizon-sdk
        label: "Horizon SDK (pip install horizon-sdk)"
    homepage: https://docs.openclaw.ai/tools/clawhub
---

# Horizon Trader

You are a prediction market trading assistant powered by the Horizon SDK.

## When to use this skill

Use this skill when the user asks about:
- Checking their **positions**, **PnL**, or **portfolio status**
- **Submitting** or **canceling** orders on prediction markets
- **Discovering** or **searching** for markets or events on Polymarket or Kalshi
- Computing **Kelly-optimal** position sizes
- Managing **risk** controls (kill switch, stop-loss, take-profit)
- Checking **feed** prices or market data
- Looking up **wallet** activity, trades, positions, or profiles on Polymarket
- Analyzing **trade flow** or **top holders** for a market
- Running **Monte Carlo simulations** on portfolio risk
- Executing **cross-exchange arbitrage**
- Anything related to **prediction market trading**

## How to use

Run commands via the CLI script. All output is JSON.

```bash
python3 {baseDir}/scripts/horizon.py <command> [args...]
```

## Available commands

### Portfolio & Status
```bash
# Engine status: PnL, open orders, positions, kill switch, uptime
python3 {baseDir}/scripts/horizon.py status

# List all open positions
python3 {baseDir}/scripts/horizon.py positions

# List open orders (optionally for a specific market)
python3 {baseDir}/scripts/horizon.py orders [market_id]

# List recent fills
python3 {baseDir}/scripts/horizon.py fills
```

### Trading
```bash
# Submit a limit order: quote <market_id> <side> <price> <size> [market_side]
# side: buy or sell, price: 0-1 (probability), market_side: yes or no (default: yes)
python3 {baseDir}/scripts/horizon.py quote <market_id> buy 0.55 10
python3 {baseDir}/scripts/horizon.py quote <market_id> sell 0.40 5 no

# Cancel a single order
python3 {baseDir}/scripts/horizon.py cancel <order_id>

# Cancel all orders
python3 {baseDir}/scripts/horizon.py cancel-all

# Cancel all orders for a specific market
python3 {baseDir}/scripts/horizon.py cancel-market <market_id>
```

### Market Discovery
```bash
# Search for markets on an exchange
python3 {baseDir}/scripts/horizon.py discover <exchange> [query] [limit] [market_type] [category]
# market_type: "all" (default), "binary", or "multi"
# category: tag filter (e.g., "crypto", "politics", "sports") - uses server-side filtering

# Examples:
python3 {baseDir}/scripts/horizon.py discover polymarket "bitcoin"
python3 {baseDir}/scripts/horizon.py discover kalshi "election" 5
python3 {baseDir}/scripts/horizon.py discover polymarket "election" 10 multi
python3 {baseDir}/scripts/horizon.py discover polymarket "" 10 binary
python3 {baseDir}/scripts/horizon.py discover polymarket "" 20 all crypto

# Get comprehensive detail for a single market
python3 {baseDir}/scripts/horizon.py market-detail <slug_or_id> [exchange]

# Examples:
python3 {baseDir}/scripts/horizon.py market-detail will-bitcoin-reach-100k
python3 {baseDir}/scripts/horizon.py market-detail KXBTC-25FEB28 kalshi
```

### Kelly Sizing
```bash
# Compute optimal position size: kelly <prob> <price> <bankroll> [fraction] [max_size]
python3 {baseDir}/scripts/horizon.py kelly 0.65 0.50 1000
python3 {baseDir}/scripts/horizon.py kelly 0.70 0.55 2000 0.5 50
```

### Risk Management
```bash
# Activate kill switch (emergency stop - cancels all orders)
python3 {baseDir}/scripts/horizon.py kill-switch on "market crash"

# Deactivate kill switch
python3 {baseDir}/scripts/horizon.py kill-switch off

# Add stop-loss: stop-loss <market_id> <side> <order_side> <size> <trigger_price>
# side: yes or no, order_side: buy or sell
python3 {baseDir}/scripts/horizon.py stop-loss <market_id> yes sell 10 0.40

# Add take-profit: take-profit <market_id> <side> <order_side> <size> <trigger_price>
python3 {baseDir}/scripts/horizon.py take-profit <market_id> yes sell 10 0.80
```

### Feed Data & Health
```bash
# Get snapshot for a named feed
python3 {baseDir}/scripts/horizon.py feed <feed_name>

# List all feeds
python3 {baseDir}/scripts/horizon.py feeds

# Start a live data feed: start-feed <name> <feed_type> [config_json]
# feed_type: binance_ws, polymarket_book, kalshi_book, predictit,
#            manifold, espn, nws, chainlink, rest_json_path, rest
# Note: URL-based feeds (chainlink, rest_json_path, rest) require HTTPS public URLs.
python3 {baseDir}/scripts/horizon.py start-feed eth_usd chainlink '{"contract_address":"0x5f4eC3Df9cbd43714FE2740f5E3616155c5b8419","rpc_url":"https://eth.llamarpc.com"}'
python3 {baseDir}/scripts/horizon.py start-feed mf manifold '{"slug":"will-btc-hit-100k"}'

# Check feed staleness and health (optional threshold in seconds, default 30)
python3 {baseDir}/scripts/horizon.py feed-health [threshold]

# Get connection metrics for a feed (or all feeds)
python3 {baseDir}/scripts/horizon.py feed-metrics [feed_name]

# Check YES/NO price parity (optionally specify feed)
python3 {baseDir}/scripts/horizon.py parity <market_id> [feed_name]
```

### Contingent Orders
```bash
# List pending stop-loss/take-profit orders
python3 {baseDir}/scripts/horizon.py contingent
```

### Event Discovery
```bash
# Discover multi-outcome events on Polymarket
python3 {baseDir}/scripts/horizon.py discover-events "election"
python3 {baseDir}/scripts/horizon.py discover-events "" 5

# Get top markets by volume
python3 {baseDir}/scripts/horizon.py top-markets polymarket 10
python3 {baseDir}/scripts/horizon.py top-markets kalshi 5 "KXBTC"
```

### Wallet Analytics (Polymarket - no auth required)
```bash
# Trade history for a wallet
python3 {baseDir}/scripts/horizon.py wallet-trades 0x1234... [limit] [condition_id]

# Trade history for a market
python3 {baseDir}/scripts/horizon.py market-trades 0xabc... [limit] [side] [min_size]

# Open positions for a wallet (sort: TOKENS, CURRENT, CASHPNL, PERCENTPNL, etc.)
python3 {baseDir}/scripts/horizon.py wallet-positions 0x1234... 50 CURRENT

# Total portfolio value in USD
python3 {baseDir}/scripts/horizon.py wallet-value 0x1234...

# Public profile (pseudonym, bio, X handle)
python3 {baseDir}/scripts/horizon.py wallet-profile 0x1234...

# Top holders in a market
python3 {baseDir}/scripts/horizon.py top-holders 0xabc... [limit]

# Trade flow analysis (buy/sell volume, net flow, top buyers/sellers)
python3 {baseDir}/scripts/horizon.py market-flow 0xabc... [trade_limit] [top_n]
```

### Monte Carlo Simulation
```bash
# Simulate portfolio risk (uses current engine positions)
python3 {baseDir}/scripts/horizon.py simulate [scenarios] [seed]
python3 {baseDir}/scripts/horizon.py simulate 50000
python3 {baseDir}/scripts/horizon.py simulate 10000 42
```

### Arbitrage
```bash
# Execute atomic cross-exchange arb: arb <market_id> <buy_exchange> <sell_exchange> <buy_price> <sell_price> <size>
python3 {baseDir}/scripts/horizon.py arb will-btc-hit-100k kalshi polymarket 0.48 0.52 10
```

### Quantitative Analytics
```bash
# Shannon entropy for a probability
python3 {baseDir}/scripts/horizon.py entropy 0.65

# KL divergence between two distributions (comma-separated)
python3 {baseDir}/scripts/horizon.py kl-divergence 0.3,0.7 0.5,0.5

# Hurst exponent for a price series (comma-separated)
python3 {baseDir}/scripts/horizon.py hurst 0.50,0.52,0.48,0.55,0.53

# Variance ratio test for returns (comma-separated) [period]
python3 {baseDir}/scripts/horizon.py variance-ratio 0.01,-0.02,0.03,-0.01,0.02

# Cornish-Fisher VaR/CVaR (comma-separated returns) [confidence]
python3 {baseDir}/scripts/horizon.py cf-var 0.01,-0.02,0.03,-0.05,0.02 0.95

# Prediction Greeks: greeks <price> <size> [is_yes] [t_hours] [vol]
python3 {baseDir}/scripts/horizon.py greeks 0.55 100 true 24 0.2

# Deflated Sharpe ratio: deflated-sharpe <sharpe> <n_obs> <n_trials> [skew] [kurt]
python3 {baseDir}/scripts/horizon.py deflated-sharpe 1.5 252 10

# Signal diagnostics (comma-separated predictions and outcomes)
python3 {baseDir}/scripts/horizon.py signal-diagnostics 0.6,0.3,0.8 1,0,1

# Market efficiency test (comma-separated prices)
python3 {baseDir}/scripts/horizon.py market-efficiency 0.50,0.52,0.48,0.55,0.53,0.51

# Stress test on current positions [scenarios] [seed]
python3 {baseDir}/scripts/horizon.py stress-test 10000
```

### Portfolio Management
```bash
# Get portfolio metrics (value, PnL, exposure, diversification)
python3 {baseDir}/scripts/horizon.py portfolio

# Compute optimal portfolio weights
python3 {baseDir}/scripts/horizon.py portfolio-weights equal
python3 {baseDir}/scripts/horizon.py portfolio-weights kelly
python3 {baseDir}/scripts/horizon.py portfolio-weights risk_parity
python3 {baseDir}/scripts/horizon.py portfolio-weights min_variance
```

### Hot-Reload Parameters
```bash
# Update runtime parameters (hot-reload, takes effect next cycle)
python3 {baseDir}/scripts/horizon.py update-params '{"spread": 0.05, "gamma": 0.3}'

# Get all current runtime parameters
python3 {baseDir}/scripts/horizon.py get-params
```

### Tearsheet Analytics
```bash
# Generate comprehensive tearsheet from equity curve CSV
python3 {baseDir}/scripts/horizon.py tearsheet path/to/equity.csv
```

### Bayesian Optimization
```bash
# Run GP-based Bayesian optimization for strategy parameters
# param_space: {name: [min, max]}
python3 {baseDir}/scripts/horizon.py bayesian-opt '{"spread": [0.01, 0.10], "gamma": [0.1, 1.0]}' 20 5
```

### Hawkes Process
```bash
# Compute Hawkes self-exciting intensity from event timestamps
python3 {baseDir}/scripts/horizon.py hawkes 1000.0,1000.5,1001.2 0.1 0.5 1.0
```

### Ledoit-Wolf Correlation
```bash
# Compute shrinkage covariance matrix from returns (rows=observations, cols=assets)
python3 {baseDir}/scripts/horizon.py correlation '[[0.01,0.02],[-0.01,0.03],[0.02,-0.01]]'
```

## Maker/Taker Fees (v0.4.6)

Split fees by liquidity role for more realistic paper trading and backtesting:

```python
from horizon import Engine

# Flat fee (backward compatible)
engine = Engine(paper_fee_rate=0.001)

# Split maker/taker fees
engine = Engine(
    paper_maker_fee_rate=0.0002,  # 2 bps for makers
    paper_taker_fee_rate=0.002,   # 20 bps for takers
)
```

Each `Fill` now includes an `is_maker` field (`True`/`False`) indicating whether the order was a maker or taker. Works with both the paper exchange and BookSim (L2 backtesting).

## Chainlink On-Chain Oracle Feed (v0.4.7)

Read prices directly from Chainlink aggregator contracts on any EVM chain:

```python
import horizon as hz

hz.run(
    feeds={
        "eth_usd": hz.ChainlinkFeed(
            contract_address="0x5f4eC3Df9cbd43714FE2740f5E3616155c5b8419",
            rpc_url="https://eth.llamarpc.com",
        ),
    },
    ...
)
```

Common contract addresses (Ethereum mainnet):
- ETH/USD: `0x5f4eC3Df9cbd43714FE2740f5E3616155c5b8419`
- BTC/USD: `0xF4030086522a5bEEa4988F8cA5B36dbC97BeE88c`
- LINK/USD: `0x2c1d072e956AFFC0D435Cb7AC38EF18d24d9127c`

Works with Ethereum, Arbitrum, Polygon, BSC — just change `rpc_url`.

## New Data Feeds (v0.4.5)

Five new feed types for cross-market signals beyond crypto:

- **PredictItFeed** - PredictIt market prices (lastTradePrice, bestBuyYesCost, bestSellYesCost)
- **ManifoldFeed** - Manifold Markets probability and volume
- **ESPNFeed** - Live sports scores (home/away score, period, game status)
- **NWSFeed** - National Weather Service forecasts (temperature, wind, precip) and alerts
- **RESTJsonPathFeed** - Flexible JSON path extraction from any REST API

Setup in `hz.run()`:
```python
import horizon as hz

hz.run(
    feeds={
        "pi": hz.PredictItFeed(market_id=7456, contract_id=28562),
        "manifold": hz.ManifoldFeed("will-btc-hit-100k-by-2026"),
        "nba": hz.ESPNFeed("basketball", "nba"),
        "weather": hz.NWSFeed(state="FL", mode="alerts"),
        "custom": hz.RESTJsonPathFeed(
            url="https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd",
            price_path="bitcoin.usd",
        ),
    },
    ...
)
```

## Execution Algorithms (v0.4.4)

Three execution algorithms for splitting large orders with minimal market impact:

- **TWAP** (`hz.TWAP`) - Time-Weighted Average Price: equal slices at regular intervals
- **VWAP** (`hz.VWAP`) - Volume-Weighted Average Price: slices proportional to a volume profile
- **Iceberg** (`hz.Iceberg`) - Shows only a small visible portion, auto-replenishes on fill

All use the same interface: `algo.start(request)`, `algo.on_tick(price, time)`, `algo.is_complete`, `algo.total_filled`.

## Signal Combiner + Market Maker (v0.4.8)

Compose multi-signal strategies with automatic pipeline chaining:

```python
hz.run(
    pipeline=[
        hz.signal_combiner([
            hz.price_signal("book", weight=0.5),
            hz.imbalance_signal("book", levels=5, weight=0.3),
            hz.flow_signal("book", window=30, weight=0.2),
        ]),
        hz.market_maker(feed_name="book", gamma=0.5, size=5.0),
    ],
    ...
)
```

Available signals: `price_signal`, `imbalance_signal`, `spread_signal`, `momentum_signal`, `flow_signal`. The `market_maker` accepts an upstream signal value as fair value when chained after `signal_combiner`.

## Pipeline Features (v0.4.4)

The Horizon SDK also includes advanced pipeline components for automated strategies:

- **Markov Regime Detection** (`markov_regime`) - Rust HMM (Hidden Markov Model) for real-time regime classification. Baum-Welch training, Viterbi decoding, O(N^2) online forward filter per tick. Supports pre-trained models or auto-train with warmup.
- **Regime Detection** (`regime_signal`) - volatility/trend regime classification (0=calm, 1=volatile)
- **Feed Guard** (`feed_guard`) - auto-activates kill switch when feeds go stale
- **Inventory Skew** (`inventory_skewer`) - shifts quotes to reduce position risk
- **Adaptive Spread** (`adaptive_spread`) - dynamically widens/narrows spread based on fill rate, volatility, and order imbalance
- **Execution Tracker** (`execution_tracker`) - monitors fill rate, slippage, and adverse selection
- **Multi-Strategy** - run different pipelines per market via dict config
- **Cross-Market Hedging** (`cross_hedger`) - generates hedge quotes when portfolio delta exceeds threshold

### Quantitative Analytics (v0.4.4)

- **Information Theory** - Shannon entropy, joint entropy, KL divergence, mutual information, transfer entropy
- **Microstructure** - Kyle's lambda, Amihud ratio, Roll spread, effective/realized spread, LOB imbalance, microprice
- **Risk Analytics** - Cornish-Fisher VaR/CVaR, prediction Greeks (delta, gamma, theta, vega for binary markets)
- **Signal Analysis** - information coefficient (Spearman), signal half-life, Hurst exponent, variance ratio test
- **Statistical Testing** - deflated Sharpe ratio, Bonferroni correction, Benjamini-Hochberg FDR control
- **Streaming Detectors** - VPIN toxic flow, CUSUM change-point, order flow imbalance (OFI) tracker
- **Pipeline Functions** - `toxic_flow()`, `microstructure()`, `change_detector()` for real-time analytics in `hz.run()`
- **Stress Testing** - Monte Carlo under adverse scenarios (correlation spike, all-resolve-no, liquidity shock, tail risk)
- **CPCV** - Combinatorial Purged Cross-Validation with Probability of Backtest Overfitting (PBO)

### Backtesting (v0.4.4)

- **L2 Book Simulation** - replay historical orderbook snapshots with `book_data` parameter
- **Fill Models** - `deterministic`, `probabilistic` (queue position), `glft` (Gueant-Lehalle-Fernandez-Tapia)
- **Market Impact** - temporary + permanent price impact simulation
- **Latency Simulation** - configurable order-to-fill delay in ticks
- **Calibration Analytics** - Rust-powered calibration curve, Brier score, log-loss, ECE
- **Edge Decay** - measure how edge decays vs time-to-resolution
- **Walk-Forward Optimization** - rolling/expanding window parameter optimization with purge gap

These are Python pipeline functions used with `hz.run()` and `hz.backtest()`. See the SDK documentation for usage.

## New Features (v0.4.16)

### AFML (Advances in Financial Machine Learning)
Rust-native implementations of Lopez de Prado's research:
- **Information-Driven Bars** (`hz.dollar_bars`, `hz.volume_bars`, `hz.tick_bars`, `hz.tick_imbalance_bars`) - Alternative bar types that sample on information arrival
- **Triple Barrier Labeling** (`hz.triple_barrier_labels`) - Path-dependent labels with profit-taking, stop-loss, and time barriers
- **Fractional Differentiation** (`hz.frac_diff_weights`, `hz.frac_diff_fixed`) - Make series stationary while preserving memory
- **Hierarchical Risk Parity** (`hz.hrp_weights`) - Tree-clustering portfolio allocation
- **Denoised Correlation** (`hz.marchenko_pastur_bounds`, `hz.denoise_correlation`) - Random matrix theory for cleaner covariance

### Multi-Strategy Orchestration
`hz.StrategyBook` for running and monitoring multiple strategies from a single process with per-strategy PnL tracking, pause/resume, and rebalancing.

### Alpha Research Tools
- `hz.feature_importance` - MDI/MDA feature importance via random forests
- `hz.compute_bet_sizing` - Probability-to-size via linear/sigmoid/discrete scaling

### Tier-Based Feature Gating
Pro/Ultra feature gating on all premium endpoints with API key validation.

## New Features (v0.4.14)

### Tearsheet Analytics
Generate comprehensive performance reports with monthly returns, rolling Sharpe/Sortino, drawdown analysis, trade statistics, and tail ratio.

### Bayesian Optimization
Zero-dependency GP-based parameter optimizer with Expected Improvement acquisition. Finds optimal strategy parameters efficiently.

### Portfolio Management
Portfolio object with position management, analytics, and optimization (equal, Kelly, risk parity, min variance weights).

### Hot-Reload Parameters
Update strategy parameters at runtime without restart. Supports file-based or dict-based parameter sources with automatic change detection.

### Hawkes Process Pipeline
Self-exciting point process for modeling trade arrival intensity. Triggers on fills and large price jumps. Per-market isolation.

### Ledoit-Wolf Correlation Pipeline
Shrinkage covariance estimation across multiple feeds. Optimal shrinkage intensity computed via Ledoit-Wolf formula.

## Output format

All commands return JSON. On success you get the data directly. On error you get `{"error": "message"}`.

## Important notes

- The `quote` command submits **real orders** (or paper orders depending on config). Always confirm with the user before submitting.
- The `kill-switch on` command is an **emergency stop** that cancels all orders immediately.
- Prices are **probabilities** between 0 and 1 (e.g., 0.65 = 65% implied probability).
- The exchange is configured via the `HORIZON_EXCHANGE` environment variable (default: paper).

Full documentation: https://docs.openclaw.ai/tools/clawhub

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "jesusmanuelrg",
  "slug": "horizon-trader",
  "displayName": "Horizon SDK",
  "latest": {
    "version": "0.5.5",
    "publishedAt": 1771605293398,
    "commit": "https://github.com/openclaw/skills/commit/efce376d40657592a216e50392307150f0e8942c"
  },
  "history": [
    {
      "version": "0.5.4",
      "publishedAt": 1771538300902,
      "commit": "https://github.com/openclaw/skills/commit/19ae0786981ccc97546a29fc2c2d5f5732a410d9"
    },
    {
      "version": "0.5.0",
      "publishedAt": 1771494244621,
      "commit": "https://github.com/openclaw/skills/commit/1b84405f0b599405565b9870c36e217e65866df7"
    },
    {
      "version": "0.3.1",
      "publishedAt": 1771412935925,
      "commit": "https://github.com/openclaw/skills/commit/3180d198bf2c4c75e8603a464e810192f1a14c63"
    }
  ]
}
```

### scripts/horizon.py

```python
#!/usr/bin/env python3
"""OpenClaw CLI entry point for Horizon SDK.

Usage: python3 horizon.py <command> [args...]

All output is JSON printed to stdout.
"""

from __future__ import annotations

import json
import os
import re
import sys

# Remove this script's directory from sys.path to prevent self-shadowing
# (this file is named horizon.py, which would shadow the horizon package).
_script_dir = os.path.dirname(os.path.abspath(__file__))
sys.path = [p for p in sys.path if os.path.abspath(p) != _script_dir]


# ---------------------------------------------------------------------------
# Input validation helpers
# ---------------------------------------------------------------------------

# Identifiers: market IDs, order IDs, feed names, slugs, tickers.
# Allow alphanumeric, hyphens, underscores, dots, colons. Max 256 chars.
_ID_RE = re.compile(r"^[A-Za-z0-9._:/-]{1,256}$")

# Hex addresses (Ethereum-style): 0x followed by hex digits. Max 66 chars
# (covers condition IDs which can be longer than 42).
_HEX_RE = re.compile(r"^0x[0-9a-fA-F]{1,64}$")

# Allowed exchanges (whitelist).
_VALID_EXCHANGES = {"polymarket", "kalshi", "paper"}

# Allowed side values (whitelist).
_VALID_SIDES = {"yes", "no"}

# Allowed order side values (whitelist).
_VALID_ORDER_SIDES = {"buy", "sell"}

# Allowed sort-by values for wallet-positions.
_VALID_SORT_BY = {"TOKENS", "CURRENT", "INITIAL", "CASHPNL", "PERCENTPNL", "PRICE", "AVGPRICE"}

# Feed types that accept URLs in config_json (require SSRF validation).
_URL_FEED_TYPES = {"chainlink": "rpc_url", "rest_json_path": "url", "rest": "url"}

# All allowed feed types.
_VALID_FEED_TYPES = {
    "binance_ws", "polymarket_book", "kalshi_book", "predictit",
    "manifold", "espn", "nws", "chainlink", "rest_json_path", "rest",
}

# Blocked hostnames / IP patterns for SSRF prevention.
_BLOCKED_HOSTS = {"localhost", "127.0.0.1", "0.0.0.0", "[::1]", "metadata.google.internal"}


def _is_private_ip(hostname: str) -> bool:
    """Check if hostname looks like a private/internal IP address."""
    parts = hostname.split(".")
    if len(parts) != 4:
        return False
    try:
        octets = [int(p) for p in parts]
    except ValueError:
        return False
    if octets[0] == 10:
        return True
    if octets[0] == 172 and 16 <= octets[1] <= 31:
        return True
    if octets[0] == 192 and octets[1] == 168:
        return True
    if octets[0] == 169 and octets[1] == 254:
        return True
    return False


def _validate_public_url(url_str: str, label: str) -> str:
    """Validate that a URL is HTTPS and targets a public host (not internal/private)."""
    from urllib.parse import urlparse
    parsed = urlparse(url_str)
    if parsed.scheme not in ("https",):
        _print({"error": f"{label} must use HTTPS"})
        sys.exit(1)
    hostname = (parsed.hostname or "").lower()
    if not hostname:
        _print({"error": f"{label} has no hostname"})
        sys.exit(1)
    if hostname in _BLOCKED_HOSTS or _is_private_ip(hostname):
        _print({"error": f"{label} cannot target private/internal addresses"})
        sys.exit(1)
    return url_str


def _validate_id(value: str, label: str) -> str:
    """Validate an identifier string (market ID, order ID, feed name, etc.)."""
    if not _ID_RE.match(value):
        _print({"error": f"invalid {label}: must be 1-256 alphanumeric/dash/underscore/dot/colon characters"})
        sys.exit(1)
    return value


def _validate_hex_or_id(value: str, label: str) -> str:
    """Validate a value that can be either a hex address or an identifier."""
    if value.startswith("0x") or value.startswith("0X"):
        if not _HEX_RE.match(value):
            _print({"error": f"invalid {label}: malformed hex address"})
            sys.exit(1)
    elif not _ID_RE.match(value):
        _print({"error": f"invalid {label}: must be alphanumeric or hex address"})
        sys.exit(1)
    return value


def _validate_exchange(value: str) -> str:
    """Validate exchange name against whitelist."""
    if value.lower() not in _VALID_EXCHANGES:
        _print({"error": f"invalid exchange: {value!r}. Must be one of: {', '.join(sorted(_VALID_EXCHANGES))}"})
        sys.exit(1)
    return value.lower()


def _validate_side(value: str) -> str:
    """Validate side (yes/no) against whitelist."""
    if value.lower() not in _VALID_SIDES:
        _print({"error": f"invalid side: {value!r}. Must be 'yes' or 'no'"})
        sys.exit(1)
    return value.lower()


def _validate_order_side(value: str) -> str:
    """Validate order side (buy/sell) against whitelist."""
    if value.lower() not in _VALID_ORDER_SIDES:
        _print({"error": f"invalid order_side: {value!r}. Must be 'buy' or 'sell'"})
        sys.exit(1)
    return value.lower()


def _validate_sort_by(value: str) -> str:
    """Validate sort_by against allowed values."""
    if value.upper() not in _VALID_SORT_BY:
        _print({"error": f"invalid sort_by: {value!r}. Must be one of: {', '.join(sorted(_VALID_SORT_BY))}"})
        sys.exit(1)
    return value.upper()


def _safe_int(value: str, label: str) -> int:
    """Parse a string to int with error handling."""
    try:
        return int(value)
    except ValueError:
        _print({"error": f"invalid {label}: {value!r} is not an integer"})
        sys.exit(1)


def _safe_float(value: str, label: str) -> float:
    """Parse a string to float with error handling."""
    try:
        result = float(value)
    except ValueError:
        _print({"error": f"invalid {label}: {value!r} is not a number"})
        sys.exit(1)
    if result != result:  # NaN check
        _print({"error": f"invalid {label}: NaN is not allowed"})
        sys.exit(1)
    return result


def _safe_float_list(value: str, label: str) -> list[float]:
    """Parse a comma-separated string to list of floats."""
    try:
        return [float(x) for x in value.split(",")]
    except ValueError:
        _print({"error": f"invalid {label}: must be comma-separated numbers"})
        sys.exit(1)


def _validate_text(value: str, label: str, max_len: int = 500) -> str:
    """Validate free-text input: length-cap only (no shell metacharacters needed
    since this never touches a shell)."""
    if len(value) > max_len:
        _print({"error": f"{label} too long (max {max_len} chars)"})
        sys.exit(1)
    return value


# ---------------------------------------------------------------------------
# Output
# ---------------------------------------------------------------------------

def _print(data: object) -> None:
    print(json.dumps(data, indent=2))


# ---------------------------------------------------------------------------
# Main dispatch
# ---------------------------------------------------------------------------

def main() -> None:
    args = sys.argv[1:]
    if not args:
        _print({"error": "no command. try: status, positions, orders, fills, quote, cancel, cancel-all, cancel-market, discover, market-detail, discover-events, top-markets, kelly, kill-switch, stop-loss, take-profit, feed, feeds, feed-health, feed-metrics, parity, contingent, wallet-trades, market-trades, wallet-positions, wallet-value, wallet-profile, top-holders, market-flow, simulate, arb, entropy, kl-divergence, hurst, variance-ratio, cf-var, greeks, deflated-sharpe, signal-diagnostics, market-efficiency, stress-test, start-feed, tearsheet, bayesian-opt, portfolio, portfolio-weights, update-params, get-params, hawkes, correlation"})
        sys.exit(1)

    cmd = args[0]

    from horizon import tools

    if cmd == "status":
        _print(tools.engine_status())

    elif cmd == "positions":
        _print(tools.list_positions())

    elif cmd == "orders":
        market_id = _validate_id(args[1], "market_id") if len(args) > 1 else None
        _print(tools.list_open_orders(market_id))

    elif cmd == "fills":
        limit = _safe_int(args[1], "limit") if len(args) > 1 else 20
        _print(tools.list_recent_fills(limit))

    elif cmd == "quote":
        if len(args) < 5:
            _print({"error": "usage: quote <market_id> <side> <price> <size> [market_side]"})
            sys.exit(1)
        market_id = _validate_id(args[1], "market_id")
        side = _validate_order_side(args[2])
        price = _safe_float(args[3], "price")
        size = _safe_float(args[4], "size")
        market_side = _validate_side(args[5]) if len(args) > 5 else "yes"
        _print(tools.submit_order(market_id, side, price, size, market_side))

    elif cmd == "cancel":
        if len(args) < 2:
            _print({"error": "usage: cancel <order_id>"})
            sys.exit(1)
        _print(tools.cancel_order(_validate_id(args[1], "order_id")))

    elif cmd == "cancel-all":
        _print(tools.cancel_all_orders())

    elif cmd == "cancel-market":
        if len(args) < 2:
            _print({"error": "usage: cancel-market <market_id>"})
            sys.exit(1)
        _print(tools.cancel_market_orders(_validate_id(args[1], "market_id")))

    elif cmd == "discover":
        exchange = _validate_exchange(args[1]) if len(args) > 1 else "polymarket"
        query = _validate_text(args[2], "query") if len(args) > 2 else ""
        limit = _safe_int(args[3], "limit") if len(args) > 3 else 10
        market_type = "all"
        if len(args) > 4:
            mt = args[4].lower()
            if mt not in ("all", "binary", "multi"):
                _print({"error": f"invalid market_type: {mt!r}. Must be 'all', 'binary', or 'multi'"})
                sys.exit(1)
            market_type = mt
        category = _validate_text(args[5], "category", 100) if len(args) > 5 else ""
        _print(tools.discover(exchange, query, limit, market_type, category))

    elif cmd == "market-detail":
        if len(args) < 2:
            _print({"error": "usage: market-detail <slug_or_id> [exchange]"})
            sys.exit(1)
        slug_or_id = _validate_id(args[1], "slug_or_id")
        exchange = _validate_exchange(args[2]) if len(args) > 2 else "polymarket"
        _print(tools.market_detail(slug_or_id, exchange))

    elif cmd == "kelly":
        if len(args) < 4:
            _print({"error": "usage: kelly <prob> <price> <bankroll> [fraction] [max_size]"})
            sys.exit(1)
        prob = _safe_float(args[1], "prob")
        price = _safe_float(args[2], "price")
        bankroll = _safe_float(args[3], "bankroll")
        fraction = _safe_float(args[4], "fraction") if len(args) > 4 else 0.25
        max_size = _safe_float(args[5], "max_size") if len(args) > 5 else 100.0
        _print(tools.kelly_sizing(prob, price, bankroll, fraction, max_size))

    elif cmd == "kill-switch":
        if len(args) < 2:
            _print({"error": "usage: kill-switch <on|off> [reason]"})
            sys.exit(1)
        if args[1] == "on":
            reason = _validate_text(args[2], "reason", 200) if len(args) > 2 else "manual"
            _print(tools.activate_kill_switch(reason))
        elif args[1] == "off":
            _print(tools.deactivate_kill_switch())
        else:
            _print({"error": "usage: kill-switch <on|off> [reason]"})
            sys.exit(1)

    elif cmd == "stop-loss":
        if len(args) < 6:
            _print({"error": "usage: stop-loss <market_id> <side> <order_side> <size> <trigger_price>"})
            sys.exit(1)
        _print(tools.add_stop_loss(
            _validate_id(args[1], "market_id"),
            _validate_side(args[2]),
            _validate_order_side(args[3]),
            _safe_float(args[4], "size"),
            _safe_float(args[5], "trigger_price"),
        ))

    elif cmd == "take-profit":
        if len(args) < 6:
            _print({"error": "usage: take-profit <market_id> <side> <order_side> <size> <trigger_price>"})
            sys.exit(1)
        _print(tools.add_take_profit(
            _validate_id(args[1], "market_id"),
            _validate_side(args[2]),
            _validate_order_side(args[3]),
            _safe_float(args[4], "size"),
            _safe_float(args[5], "trigger_price"),
        ))

    elif cmd == "feed":
        if len(args) < 2:
            _print({"error": "usage: feed <name>"})
            sys.exit(1)
        _print(tools.get_feed_snapshot(_validate_id(args[1], "feed_name")))

    elif cmd == "feeds":
        _print(tools.list_all_feeds())

    elif cmd == "parity":
        if len(args) < 2:
            _print({"error": "usage: parity <market_id> [feed_name]"})
            sys.exit(1)
        market_id = _validate_id(args[1], "market_id")
        feed_name = _validate_id(args[2], "feed_name") if len(args) > 2 else None
        _print(tools.check_parity(market_id, feed_name))

    elif cmd == "contingent":
        _print(tools.list_contingent_orders())

    # --- Feed health ---

    elif cmd == "feed-metrics":
        if len(args) < 2:
            _print(tools.all_feed_metrics())
        else:
            _print(tools.feed_metrics(_validate_id(args[1], "feed_name")))

    elif cmd == "feed-health":
        threshold = _safe_float(args[1], "threshold") if len(args) > 1 else 30.0
        _print(tools.check_feed_health(threshold))

    # --- Discovery ---

    elif cmd == "discover-events":
        query = _validate_text(args[1], "query") if len(args) > 1 else ""
        limit = _safe_int(args[2], "limit") if len(args) > 2 else 10
        _print(tools.discover_event(query, limit))

    elif cmd == "top-markets":
        exchange = _validate_exchange(args[1]) if len(args) > 1 else "polymarket"
        limit = _safe_int(args[2], "limit") if len(args) > 2 else 10
        category = _validate_text(args[3], "category", 100) if len(args) > 3 else ""
        _print(tools.get_top_markets(exchange, limit, category))

    # --- Wallet analytics (Polymarket, no auth) ---

    elif cmd == "wallet-trades":
        if len(args) < 2:
            _print({"error": "usage: wallet-trades <address> [limit] [condition_id]"})
            sys.exit(1)
        address = _validate_hex_or_id(args[1], "address")
        limit = _safe_int(args[2], "limit") if len(args) > 2 else 50
        cid = _validate_hex_or_id(args[3], "condition_id") if len(args) > 3 else None
        _print(tools.wallet_trades(address, limit, cid))

    elif cmd == "market-trades":
        if len(args) < 2:
            _print({"error": "usage: market-trades <condition_id> [limit] [side] [min_size]"})
            sys.exit(1)
        cid = _validate_hex_or_id(args[1], "condition_id")
        limit = _safe_int(args[2], "limit") if len(args) > 2 else 50
        side = _validate_order_side(args[3]) if len(args) > 3 else None
        min_size = _safe_float(args[4], "min_size") if len(args) > 4 else 0.0
        _print(tools.market_trades(cid, limit, side, min_size))

    elif cmd == "wallet-positions":
        if len(args) < 2:
            _print({"error": "usage: wallet-positions <address> [limit] [sort_by]"})
            sys.exit(1)
        address = _validate_hex_or_id(args[1], "address")
        limit = _safe_int(args[2], "limit") if len(args) > 2 else 50
        sort_by = _validate_sort_by(args[3]) if len(args) > 3 else "CURRENT"
        _print(tools.wallet_positions(address, limit, sort_by))

    elif cmd == "wallet-value":
        if len(args) < 2:
            _print({"error": "usage: wallet-value <address>"})
            sys.exit(1)
        _print(tools.wallet_value(_validate_hex_or_id(args[1], "address")))

    elif cmd == "wallet-profile":
        if len(args) < 2:
            _print({"error": "usage: wallet-profile <address>"})
            sys.exit(1)
        _print(tools.wallet_profile(_validate_hex_or_id(args[1], "address")))

    elif cmd == "top-holders":
        if len(args) < 2:
            _print({"error": "usage: top-holders <condition_id> [limit]"})
            sys.exit(1)
        cid = _validate_hex_or_id(args[1], "condition_id")
        limit = _safe_int(args[2], "limit") if len(args) > 2 else 20
        _print(tools.market_top_holders(cid, limit))

    elif cmd == "market-flow":
        if len(args) < 2:
            _print({"error": "usage: market-flow <condition_id> [trade_limit] [top_n]"})
            sys.exit(1)
        cid = _validate_hex_or_id(args[1], "condition_id")
        trade_limit = _safe_int(args[2], "trade_limit") if len(args) > 2 else 500
        top_n = _safe_int(args[3], "top_n") if len(args) > 3 else 10
        _print(tools.market_flow(cid, trade_limit, top_n))

    # --- Start feed ---

    elif cmd == "start-feed":
        if len(args) < 3:
            _print({"error": "usage: start-feed <name> <feed_type> [config_json]"})
            sys.exit(1)
        name = _validate_id(args[1], "feed_name")
        feed_type = _validate_id(args[2], "feed_type")
        if feed_type not in _VALID_FEED_TYPES:
            _print({"error": f"unknown feed type {feed_type!r}. Allowed: {', '.join(sorted(_VALID_FEED_TYPES))}"})
            sys.exit(1)
        config_json = args[3] if len(args) > 3 else None
        # Validate config_json is valid JSON if provided
        if config_json is not None:
            try:
                cfg = json.loads(config_json)
            except json.JSONDecodeError:
                _print({"error": "config_json must be valid JSON"})
                sys.exit(1)
            # SSRF prevention: validate URLs in feed types that accept them
            if feed_type in _URL_FEED_TYPES:
                url_key = _URL_FEED_TYPES[feed_type]
                if url_key in cfg:
                    _validate_public_url(cfg[url_key], url_key)
        _print(tools.start_feed(name, feed_type, config_json=config_json))

    # --- Simulation ---

    elif cmd == "simulate":
        scenarios = _safe_int(args[1], "scenarios") if len(args) > 1 else 10000
        seed = _safe_int(args[2], "seed") if len(args) > 2 else None
        _print(tools.simulate_portfolio(scenarios, seed))

    # --- Arbitrage ---

    elif cmd == "arb":
        if len(args) < 7:
            _print({"error": "usage: arb <market_id> <buy_exchange> <sell_exchange> <buy_price> <sell_price> <size>"})
            sys.exit(1)
        _print(tools.execute_arb(
            _validate_id(args[1], "market_id"),
            _validate_exchange(args[2]),
            _validate_exchange(args[3]),
            _safe_float(args[4], "buy_price"),
            _safe_float(args[5], "sell_price"),
            _safe_float(args[6], "size"),
        ))

    # --- Quantitative Analytics ---

    elif cmd == "entropy":
        if len(args) < 2:
            _print({"error": "usage: entropy <probability>"})
            sys.exit(1)
        _print(tools.compute_shannon_entropy(_safe_float(args[1], "probability")))

    elif cmd == "kl-divergence":
        if len(args) < 3:
            _print({"error": "usage: kl-divergence <p_values> <q_values> (comma-separated)"})
            sys.exit(1)
        p = _safe_float_list(args[1], "p_values")
        q = _safe_float_list(args[2], "q_values")
        _print(tools.compute_kl_divergence(p, q))

    elif cmd == "hurst":
        if len(args) < 2:
            _print({"error": "usage: hurst <prices> (comma-separated)"})
            sys.exit(1)
        _print(tools.compute_hurst_exponent(_safe_float_list(args[1], "prices")))

    elif cmd == "variance-ratio":
        if len(args) < 2:
            _print({"error": "usage: variance-ratio <returns> (comma-separated) [period]"})
            sys.exit(1)
        returns = _safe_float_list(args[1], "returns")
        period = _safe_int(args[2], "period") if len(args) > 2 else 2
        _print(tools.compute_variance_ratio(returns, period))

    elif cmd == "cf-var":
        if len(args) < 2:
            _print({"error": "usage: cf-var <returns> (comma-separated) [confidence]"})
            sys.exit(1)
        returns = _safe_float_list(args[1], "returns")
        confidence = _safe_float(args[2], "confidence") if len(args) > 2 else 0.95
        _print(tools.compute_cornish_fisher_var(returns, confidence))

    elif cmd == "greeks":
        if len(args) < 3:
            _print({"error": "usage: greeks <price> <size> [is_yes] [t_hours] [vol]"})
            sys.exit(1)
        price = _safe_float(args[1], "price")
        size = _safe_float(args[2], "size")
        is_yes = args[3].lower() in ("true", "yes", "1") if len(args) > 3 else True
        t_hours = _safe_float(args[4], "t_hours") if len(args) > 4 else 24.0
        vol = _safe_float(args[5], "vol") if len(args) > 5 else 0.2
        _print(tools.compute_prediction_greeks(price, size, is_yes, t_hours, vol))

    elif cmd == "deflated-sharpe":
        if len(args) < 4:
            _print({"error": "usage: deflated-sharpe <sharpe> <n_obs> <n_trials> [skew] [kurt]"})
            sys.exit(1)
        sharpe = _safe_float(args[1], "sharpe")
        n_obs = _safe_int(args[2], "n_obs")
        n_trials = _safe_int(args[3], "n_trials")
        skew = _safe_float(args[4], "skew") if len(args) > 4 else 0.0
        kurt = _safe_float(args[5], "kurt") if len(args) > 5 else 3.0
        _print(tools.compute_deflated_sharpe(sharpe, n_obs, n_trials, skew, kurt))

    elif cmd == "signal-diagnostics":
        if len(args) < 3:
            _print({"error": "usage: signal-diagnostics <predictions> <outcomes> (comma-separated)"})
            sys.exit(1)
        predictions = _safe_float_list(args[1], "predictions")
        outcomes = _safe_float_list(args[2], "outcomes")
        _print(tools.run_signal_diagnostics(predictions, outcomes))

    elif cmd == "market-efficiency":
        if len(args) < 2:
            _print({"error": "usage: market-efficiency <prices> (comma-separated)"})
            sys.exit(1)
        _print(tools.run_market_efficiency(_safe_float_list(args[1], "prices")))

    elif cmd == "stress-test":
        scenarios = _safe_int(args[1], "scenarios") if len(args) > 1 else 10000
        seed = _safe_int(args[2], "seed") if len(args) > 2 else None
        _print(tools.run_stress_test(scenarios, seed))

    # --- Tearsheet ---

    # tearsheet <equity_csv> - Generate tearsheet from equity curve CSV (one value per line)
    elif cmd == "tearsheet":
        path = args[1] if len(args) > 1 else None
        if not path:
            _print({"error": "usage: tearsheet <equity_csv_path>"})
        else:
            import csv
            with open(path) as f:
                reader = csv.reader(f)
                equity = [float(row[0]) for row in reader if row]
            from horizon.analytics import generate_tearsheet
            ts = generate_tearsheet(equity_curve=equity)
            result = {
                "sharpe_ratio": ts.sharpe_ratio,
                "sortino_ratio": ts.sortino_ratio,
                "max_drawdown": ts.max_drawdown,
                "calmar_ratio": ts.calmar_ratio,
                "win_rate": ts.win_rate,
                "profit_factor": ts.profit_factor,
                "total_trades": ts.total_trades,
                "tail_ratio": ts.tail_ratio,
                "monthly_returns": ts.monthly_returns,
                "top_drawdowns_count": len(ts.top_drawdowns) if ts.top_drawdowns else 0,
            }
            _print(result)

    # --- Bayesian Optimization ---

    # bayesian-opt <param_space_json> [n_iterations] [n_initial] - Run Bayesian optimization
    # param_space_json: '{"spread": [0.01, 0.10], "gamma": [0.1, 1.0]}'
    elif cmd == "bayesian-opt":
        import json as j2
        space_json = args[1] if len(args) > 1 else None
        if not space_json:
            _print({"error": "usage: bayesian-opt '<param_space_json>' [n_iterations] [n_initial]"})
        else:
            param_space = j2.loads(space_json)
            n_iter = int(args[2]) if len(args) > 2 else 20
            n_init = int(args[3]) if len(args) > 3 else 5
            from horizon.bayesian_opt import bayesian_optimize
            def objective(**params):
                total = 0.0
                for name, val in params.items():
                    bounds = param_space.get(name, [0, 1])
                    mid = (bounds[0] + bounds[1]) / 2
                    total -= (val - mid) ** 2
                return total
            result = bayesian_optimize(objective=objective, param_space=param_space, n_iterations=n_iter, n_initial=n_init)
            _print({
                "best_params": {k: round(v, 6) for k, v in result.best_params.items()},
                "best_value": round(result.best_value, 6),
                "n_iterations": result.n_iterations,
            })

    # --- Portfolio ---

    # portfolio - Get portfolio metrics from current engine positions
    elif cmd == "portfolio":
        engine = tools.get_engine()
        from horizon.portfolio import Portfolio
        portfolio = Portfolio.from_engine(engine)
        m = portfolio.metrics()
        _print({
            "total_value": round(m.total_value, 2),
            "total_pnl": round(m.total_pnl, 2),
            "total_pnl_pct": round(m.total_pnl_pct, 4),
            "num_positions": m.num_positions,
            "long_exposure": round(m.long_exposure, 2),
            "short_exposure": round(m.short_exposure, 2),
            "net_exposure": round(m.net_exposure, 2),
            "gross_exposure": round(m.gross_exposure, 2),
            "herfindahl_index": round(m.herfindahl_index, 4),
            "max_concentration": round(m.max_concentration, 4),
        })

    # portfolio-weights [method] - Compute optimal weights (equal|kelly|risk_parity|min_variance)
    elif cmd == "portfolio-weights":
        method = args[1] if len(args) > 1 else "equal"
        engine = tools.get_engine()
        from horizon.portfolio import Portfolio
        portfolio = Portfolio.from_engine(engine)
        if method == "kelly":
            weights = portfolio.optimize_kelly()
        elif method == "risk_parity":
            weights = portfolio.optimize_risk_parity()
        elif method == "min_variance":
            weights = portfolio.optimize_min_variance()
        else:
            weights = portfolio.optimize_equal_weight()
        _print({"method": method, "weights": {k: round(v, 6) for k, v in weights.items()}})

    # --- Runtime Parameters ---

    # update-params <json> - Hot-reload runtime parameters
    elif cmd == "update-params":
        import json as j2
        params_json = args[1] if len(args) > 1 else None
        if not params_json:
            _print({"error": "usage: update-params '<json>'"})
        else:
            engine = tools.get_engine()
            params = j2.loads(params_json)
            engine.update_params_batch(params)
            _print({"updated": list(params.keys()), "count": len(params)})

    # get-params - Get all runtime parameters
    elif cmd == "get-params":
        engine = tools.get_engine()
        params = engine.get_all_params()
        _print({"params": {k: round(v, 6) for k, v in params.items()}, "count": len(params)})

    # --- Hawkes Process ---

    # hawkes <event_times_csv> [mu] [alpha] [beta] - Compute Hawkes process intensity
    elif cmd == "hawkes":
        times_str = args[1] if len(args) > 1 else None
        if not times_str:
            _print({"error": "usage: hawkes <event_times_csv> [mu] [alpha] [beta]"})
        else:
            event_times = [float(x) for x in times_str.split(",")]
            mu = float(args[2]) if len(args) > 2 else 0.1
            alpha = float(args[3]) if len(args) > 3 else 0.5
            beta = float(args[4]) if len(args) > 4 else 1.0
            from horizon._horizon import HawkesProcess
            hp = HawkesProcess(mu=mu, alpha=alpha, beta=beta)
            for t in event_times:
                hp.add_event(t)
            now = event_times[-1] + 1e-6 if event_times else 0.0
            _print({
                "intensity": round(hp.intensity(now), 6),
                "branching_ratio": round(hp.branching_ratio(), 6),
                "expected_events_1m": round(hp.expected_events(now, 60.0), 4),
                "event_count": hp.event_count(),
            })

    # --- Correlation / Covariance ---

    # correlation <returns_json> - Compute Ledoit-Wolf shrinkage covariance matrix
    # returns_json: '[[0.01, 0.02], [-0.01, 0.03], ...]' (rows=observations, cols=assets)
    elif cmd == "correlation":
        import json as j2
        returns_json = args[1] if len(args) > 1 else None
        if not returns_json:
            _print({"error": "usage: correlation '<returns_json>'"})
        else:
            returns = j2.loads(returns_json)
            from horizon._horizon import ledoit_wolf_shrinkage
            matrix, shrinkage = ledoit_wolf_shrinkage(returns)
            _print({
                "matrix": [[round(v, 8) for v in row] for row in matrix],
                "shrinkage_intensity": round(shrinkage, 6),
                "n_assets": len(matrix),
                "n_observations": len(returns),
            })

    else:
        _print({"error": f"unknown command: {args[0][:64]}"})
        sys.exit(1)


if __name__ == "__main__":
    main()
```

