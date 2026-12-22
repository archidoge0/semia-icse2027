---
name: openbroker
description: Hyperliquid trading plugin with background position monitoring. Execute market orders, limit orders, manage positions, view funding rates, and run trading strategies with automatic alerts for PnL changes and liquidation risk.
license: MIT
compatibility: Requires Node.js 22+, network access to api.hyperliquid.xyz
homepage: https://www.npmjs.com/package/openbroker
metadata: {"author": "monemetrics", "version": "1.0.44", "openclaw": {"requires": {"bins": ["openbroker"], "env": ["HYPERLIQUID_PRIVATE_KEY"]}, "primaryEnv": "HYPERLIQUID_PRIVATE_KEY", "install": [{"id": "node", "kind": "node", "package": "openbroker", "bins": ["openbroker"], "label": "Install openbroker (npm)"}]}}
allowed-tools: ob_account ob_positions ob_funding ob_markets ob_search ob_spot ob_fills ob_orders ob_order_status ob_fees ob_candles ob_funding_history ob_trades ob_rate_limit ob_buy ob_sell ob_limit ob_trigger ob_tpsl ob_cancel ob_twap ob_bracket ob_chase ob_watcher_status Bash(openbroker:*)
---

# Open Broker - Hyperliquid Trading CLI

Execute trading operations on Hyperliquid DEX with builder fee support.

## Installation

```bash
npm install -g openbroker
```

## Quick Start

```bash
# 1. Setup (generates wallet, creates config, approves builder fee)
openbroker setup

# 2. Fund your wallet with USDC on Arbitrum, then deposit at https://app.hyperliquid.xyz/

# 3. Start trading
openbroker account
openbroker buy --coin ETH --size 0.1
```

## Command Reference

### Setup
```bash
openbroker setup              # One-command setup (wallet + config + builder approval)
openbroker approve-builder --check  # Check builder fee status (for troubleshooting)
```

The `setup` command offers three modes:
1. **Import existing key** — use a private key you already have (master wallet)
2. **Generate new wallet** — create a fresh master wallet
3. **Generate API wallet** (recommended for agents) — creates a restricted wallet that can trade but cannot withdraw

For options 1 and 2, setup saves config and approves the builder fee automatically.
For option 3 (API wallet), see the API Wallet Setup section below.

### API Wallet Setup (Recommended for Agents)

API wallets can place trades on behalf of a master account but **cannot withdraw funds**. This is the safest option for automated agents.

**Flow:**
1. Run `openbroker setup` and choose option 3 ("Generate API wallet")
2. The CLI generates a keypair and prints an approval URL (e.g. `https://openbroker.dev/approve?agent=0xABC...`)
3. The agent owner opens the URL in a browser and connects their master wallet (MetaMask etc.)
4. The master wallet signs two transactions: `ApproveAgent` (authorizes the API wallet) and `ApproveBuilderFee` (approves the 1 bps fee)
5. The CLI detects the approval automatically and saves the config

**After setup, the config will contain:**
```
HYPERLIQUID_PRIVATE_KEY=0x...        # API wallet private key
HYPERLIQUID_ACCOUNT_ADDRESS=0x...    # Master account address
HYPERLIQUID_NETWORK=mainnet
```

**Important for agents:** When using an API wallet, pass the approval URL to the agent owner (the human who controls the master wallet). The owner must approve in a browser before the agent can trade. The CLI waits up to 10 minutes for the approval. If it times out, re-run `openbroker setup`.

### Account Info
```bash
openbroker account            # Balance, equity, margin
openbroker account --orders   # Include open orders
openbroker positions          # Open positions with PnL
openbroker positions --coin ETH  # Specific coin
```

### Funding Rates
```bash
openbroker funding --top 20   # Top 20 by funding rate
openbroker funding --coin ETH # Specific coin
```

### Markets
```bash
openbroker markets --top 30   # Top 30 main perps
openbroker markets --coin BTC # Specific coin
```

### All Markets (Perps + Spot + HIP-3)
```bash
openbroker all-markets                 # Show all markets
openbroker all-markets --type perp     # Main perps only
openbroker all-markets --type hip3     # HIP-3 perps only
openbroker all-markets --type spot     # Spot markets only
openbroker all-markets --top 20        # Top 20 by volume
```

### Search Markets (Find assets across providers)
```bash
openbroker search --query GOLD    # Find all GOLD markets
openbroker search --query BTC     # Find BTC across all providers
openbroker search --query ETH --type perp  # ETH perps only
```

### Spot Markets
```bash
openbroker spot                   # Show all spot markets
openbroker spot --coin PURR       # Show PURR market info
openbroker spot --balances        # Show your spot balances
openbroker spot --top 20          # Top 20 by volume
```

### Trade Fills
```bash
openbroker fills                          # Recent fills
openbroker fills --coin ETH               # ETH fills only
openbroker fills --coin BTC --side buy --top 50
```

### Order History
```bash
openbroker orders                         # Recent orders (all statuses)
openbroker orders --coin ETH --status filled
openbroker orders --top 50
```

### Order Status
```bash
openbroker order-status --oid 123456789   # Check specific order
openbroker order-status --oid 0x1234...   # By client order ID
```

### Fee Schedule
```bash
openbroker fees                           # Fee tier, rates, and volume
```

### Candle Data (OHLCV)
```bash
openbroker candles --coin ETH                           # 24 hourly candles
openbroker candles --coin BTC --interval 4h --bars 48   # 48 four-hour bars
openbroker candles --coin SOL --interval 1d --bars 30   # 30 daily bars
```

### Funding History
```bash
openbroker funding-history --coin ETH              # Last 24h
openbroker funding-history --coin BTC --hours 168  # Last 7 days
```

### Recent Trades (Tape)
```bash
openbroker trades --coin ETH              # Last 30 trades
openbroker trades --coin BTC --top 50     # Last 50 trades
```

### Rate Limit
```bash
openbroker rate-limit                     # API usage and capacity
```

## Trading Commands

### Market Orders (Quick)
```bash
openbroker buy --coin ETH --size 0.1
openbroker sell --coin BTC --size 0.01
openbroker buy --coin SOL --size 5 --slippage 100  # Custom slippage (bps)
```

### Market Orders (Full)
```bash
openbroker market --coin ETH --side buy --size 0.1
openbroker market --coin BTC --side sell --size 0.01 --slippage 100
```

### Limit Orders
```bash
openbroker limit --coin ETH --side buy --size 1 --price 3000
openbroker limit --coin SOL --side sell --size 10 --price 200 --tif ALO
```

### Set TP/SL on Existing Position
```bash
# Set take profit at $40, stop loss at $30
openbroker tpsl --coin HYPE --tp 40 --sl 30

# Set TP at +10% from entry, SL at entry (breakeven)
openbroker tpsl --coin HYPE --tp +10% --sl entry

# Set only stop loss at -5% from entry
openbroker tpsl --coin ETH --sl -5%

# Partial position TP/SL
openbroker tpsl --coin ETH --tp 4000 --sl 3500 --size 0.5
```

### Trigger Orders (Standalone TP/SL)
```bash
# Take profit: sell when price rises to $40
openbroker trigger --coin HYPE --side sell --size 0.5 --trigger 40 --type tp

# Stop loss: sell when price drops to $30
openbroker trigger --coin HYPE --side sell --size 0.5 --trigger 30 --type sl
```

### Cancel Orders
```bash
openbroker cancel --all           # Cancel all orders
openbroker cancel --coin ETH      # Cancel ETH orders only
openbroker cancel --oid 123456    # Cancel specific order
```

## Advanced Execution

### TWAP (Time-Weighted Average Price)
```bash
# Execute 1 ETH buy over 1 hour (auto-calculates slices)
openbroker twap --coin ETH --side buy --size 1 --duration 3600

# Custom intervals with randomization
openbroker twap --coin BTC --side sell --size 0.5 --duration 1800 --intervals 6 --randomize 20
```

### Scale In/Out (Grid Orders)
```bash
# Place 5 buy orders ranging 2% below current price
openbroker scale --coin ETH --side buy --size 1 --levels 5 --range 2

# Scale out with exponential distribution
openbroker scale --coin BTC --side sell --size 0.5 --levels 4 --range 3 --distribution exponential --reduce
```

### Bracket Order (Entry + TP + SL)
```bash
# Long ETH with 3% take profit and 1.5% stop loss
openbroker bracket --coin ETH --side buy --size 0.5 --tp 3 --sl 1.5

# Short with limit entry
openbroker bracket --coin BTC --side sell --size 0.1 --entry limit --price 100000 --tp 5 --sl 2
```

### Chase Order (Follow Price)
```bash
# Chase buy with ALO orders until filled
openbroker chase --coin ETH --side buy --size 0.5 --timeout 300

# Aggressive chase with tight offset
openbroker chase --coin SOL --side buy --size 10 --offset 2 --timeout 60
```

## Trading Strategies

### Funding Arbitrage
```bash
# Collect funding on ETH if rate > 25% annualized
openbroker funding-arb --coin ETH --size 5000 --min-funding 25

# Run for 24 hours, check every 30 minutes
openbroker funding-arb --coin BTC --size 10000 --duration 24 --check 30 --dry
```

### Grid Trading
```bash
# ETH grid from $3000-$4000 with 10 levels, 0.1 ETH per level
openbroker grid --coin ETH --lower 3000 --upper 4000 --grids 10 --size 0.1

# Accumulation grid (buys only)
openbroker grid --coin BTC --lower 90000 --upper 100000 --grids 5 --size 0.01 --mode long
```

### DCA (Dollar Cost Averaging)
```bash
# Buy $100 of ETH every hour for 24 hours
openbroker dca --coin ETH --amount 100 --interval 1h --count 24

# Invest $5000 in BTC over 30 days with daily purchases
openbroker dca --coin BTC --total 5000 --interval 1d --count 30
```

### Market Making Spread
```bash
# Market make ETH with 0.1 size, 10bps spread
openbroker mm-spread --coin ETH --size 0.1 --spread 10

# Tighter spread with position limit
openbroker mm-spread --coin BTC --size 0.01 --spread 5 --max-position 0.1
```

### Maker-Only MM (ALO orders)
```bash
# Market make using ALO (post-only) orders - guarantees maker rebates
openbroker mm-maker --coin HYPE --size 1 --offset 1

# Wider offset for volatile assets
openbroker mm-maker --coin ETH --size 0.1 --offset 2 --max-position 0.5
```

## Order Types

### Limit Orders vs Trigger Orders

**Limit Orders** (`openbroker limit`):
- Execute immediately if price is met
- Rest on the order book until filled or cancelled
- A limit sell BELOW current price fills immediately (taker)
- NOT suitable for stop losses

**Trigger Orders** (`openbroker trigger`, `openbroker tpsl`):
- Stay dormant until trigger price is reached
- Only activate when price hits the trigger level
- Proper way to set stop losses and take profits
- Won't fill prematurely

### When to Use Each

| Scenario | Command |
|----------|---------|
| Buy at specific price below market | `openbroker limit` |
| Sell at specific price above market | `openbroker limit` |
| Stop loss (exit if price drops) | `openbroker trigger --type sl` |
| Take profit (exit at target) | `openbroker trigger --type tp` |
| Add TP/SL to existing position | `openbroker tpsl` |

## Common Arguments

All commands support `--dry` for dry run (preview without executing).

| Argument | Description |
|----------|-------------|
| `--coin` | Asset symbol (ETH, BTC, SOL, HYPE, etc.) |
| `--side` | Order direction: `buy` or `sell` |
| `--size` | Order size in base asset |
| `--price` | Limit price |
| `--dry` | Preview without executing |
| `--help` | Show command help |

### Order Arguments
| Argument | Description |
|----------|-------------|
| `--trigger` | Trigger price (for trigger orders) |
| `--type` | Trigger type: `tp` or `sl` |
| `--slippage` | Slippage tolerance in bps (for market orders) |
| `--tif` | Time in force: GTC, IOC, ALO |
| `--reduce` | Reduce-only order |

### TP/SL Price Formats
| Format | Example | Description |
|--------|---------|-------------|
| Absolute | `--tp 40` | Price of $40 |
| Percentage up | `--tp +10%` | 10% above entry |
| Percentage down | `--sl -5%` | 5% below entry |
| Entry price | `--sl entry` | Breakeven stop |

## Configuration

Config is loaded from (in priority order):
1. Environment variables
2. `.env` in current directory
3. `~/.openbroker/.env` (global config)

Run `openbroker setup` to create the global config interactively.

| Variable | Required | Description |
|----------|----------|-------------|
| `HYPERLIQUID_PRIVATE_KEY` | Yes | Wallet private key (0x...) |
| `HYPERLIQUID_NETWORK` | No | `mainnet` (default) or `testnet` |
| `HYPERLIQUID_ACCOUNT_ADDRESS` | No | Master account address (required for API wallets) |

The builder fee (1 bps / 0.01%) is hardcoded and not configurable.

## OpenClaw Plugin (Optional)

This skill works standalone via Bash — every command above runs through the `openbroker` CLI. For enhanced features, the same `openbroker` npm package also ships as an **OpenClaw plugin** that you can enable alongside this skill.

### What the plugin adds

- **Structured agent tools** (`ob_account`, `ob_buy`, `ob_limit`, etc.) — typed tool calls with proper input schemas instead of Bash strings. The agent gets structured JSON responses.
- **Background position watcher** — polls your Hyperliquid account every 30s and sends webhook alerts when positions open/close, PnL moves significantly, or margin usage gets dangerous.
- **CLI commands** — `openclaw ob status` and `openclaw ob watch` for inspecting the watcher.

### Enable the plugin

The plugin is bundled in the same `openbroker` npm package. To enable it in your OpenClaw config:

```yaml
plugins:
  entries:
    openbroker:
      enabled: true
      config:
        hooksToken: "your-hooks-secret"   # Required for watcher alerts
        watcher:
          enabled: true
          pollIntervalMs: 30000
          pnlChangeThresholdPct: 5
          marginUsageWarningPct: 80
```

The plugin reads wallet credentials from `~/.openbroker/.env` (set up by `openbroker setup`), so you don't need to duplicate `privateKey` in the plugin config unless you want to override.

### Webhook setup for watcher alerts

For position alerts to reach the agent, enable hooks in your gateway config:

```yaml
hooks:
  enabled: true
  token: "your-hooks-secret"   # Must match hooksToken above
```

Without hooks, the watcher still runs and tracks state (accessible via `ob_watcher_status`), but it can't wake the agent.

### Using with or without the plugin

- **Skill only (no plugin):** Use Bash commands (`openbroker buy --coin ETH --size 0.1`). No background monitoring.
- **Skill + plugin:** The agent prefers the `ob_*` tools when available (structured data), falls back to Bash for commands not covered by tools (strategies, scale). Background watcher sends alerts automatically.

## Risk Warning

- Always use `--dry` first to preview orders
- Start with small sizes on testnet (`HYPERLIQUID_NETWORK=testnet`)
- Monitor positions and liquidation prices
- Use `--reduce` for closing positions only

## [Additional Markdown]

### CHANGELOG.md

# Changelog

All notable changes to Open Broker will be documented in this file.

## [1.0.37] - 2025-02-08
- **Detailed Docs**: Adding detailed docs for all sub commands

## [1.0.36] - 2025-02-06

### Changed
- **Streamlined Setup**: Builder fee approval is now clearly part of `openbroker setup`
  - Single command does wallet creation, config save, and builder approval
  - Updated docs to clarify approval is automatic
  - `approve-builder` moved to utility section (for retry/troubleshooting)

## [1.0.35] - 2025-02-05

### Fixed
- Suppressed Node.js experimental warnings for cleaner CLI output

## [1.0.34] - 2025-02-05

### Changed
- **Global Config**: Config now stored in `~/.openbroker/.env` for global CLI usage
  - Config loaded from: env vars > local `.env` > `~/.openbroker/.env`
  - `openbroker setup` creates config in home directory
  - Works from any directory without local `.env` file
- **Read-Only Mode**: Info commands work without configuration
  - Market data, funding rates, search all work immediately
  - Shows warning: "Not configured for trading. Run openbroker setup to enable trades."
  - Trading commands fail with clear error until configured
- **Better Error Messages**: Clear instructions when config missing

## [1.0.3] - 2025-02-05

### Added
- **CLI Package**: Now installable as global CLI via `npm install -g openbroker`
  - Single `openbroker` command with subcommands
  - Shortcuts: `openbroker buy`, `openbroker sell` for quick market orders
  - Full help: `openbroker --help`
- **All Markets View**: New `all-markets.ts` script to view markets across all venues
  - Shows main perps, HIP-3 perps, and spot markets in one view
  - Filter by type: `--type perp`, `--type hip3`, `--type spot`
  - Sort by 24h volume
- **Market Search**: New `search-markets.ts` script to find assets across providers
  - Search by coin name: `--query GOLD`, `--query BTC`
  - Shows funding comparison when same asset available on multiple HIP-3 providers
  - Displays price, volume, funding, and open interest
- **Spot Markets**: New `spot.ts` script for spot market info
  - View all spot trading pairs with prices and volumes
  - Check spot token balances with `--balances`
  - Filter by coin: `--coin PURR`
- **Client Extensions**: Added new methods to HyperliquidClient
  - `getPerpDexs()` - Get all perp DEXs including HIP-3
  - `getAllPerpMetas()` - Get all perp markets across venues
  - `getSpotMeta()` - Spot market metadata
  - `getSpotMetaAndAssetCtxs()` - Spot metadata with prices/volumes
  - `getSpotBalances()` - User's spot token balances
  - `getTokenDetails()` - Token info by ID
  - `getPredictedFundings()` - Predicted funding rates across venues

## [1.0.2] - 2025-02-05

### Added
- **Trigger Orders**: New `trigger-order.ts` script for standalone stop loss and take profit orders
- **Set TP/SL**: New `set-tpsl.ts` script to add TP/SL to existing positions
  - Supports absolute prices (`--tp 40`)
  - Supports percentage from entry (`--tp +10%`, `--sl -5%`)
  - Supports breakeven (`--sl entry`)
  - Validates TP/SL make sense for position direction
  - Calculates and displays risk/reward ratio
- **Order Types Documentation**: Clear explanation of limit orders vs trigger orders in SKILL.md

### Fixed
- TIF case sensitivity issue in `limit-order.ts` and `scale.ts` (SDK expects "Gtc" not "GTC")
- Path resolution for `.env` file when packaged as skill
- Suppressed dotenv logging noise with `DOTENV_CONFIG_QUIET`

## [1.0.1] - 2025-02-05

### Added
- **Automated Onboarding**: New `onboard.ts` script for one-command setup
  - Prompts user to use existing key or generate new wallet
  - Creates `.env` file automatically
  - Approves builder fee (free, no funds needed)
  - Displays wallet address for funding
- Interactive wallet setup flow for AI agents

### Changed
- Updated SKILL.md and README.md with simplified onboarding instructions
- Config now gracefully handles missing `.env` file with helpful error messages

## [1.0.0] - 2025-02-04

### Added
- **Core Trading**
  - Market orders with slippage protection
  - Limit orders (GTC, IOC, ALO)
  - Order cancellation
  - Position management

- **Advanced Execution**
  - TWAP (Time-Weighted Average Price)
  - Scale in/out with price distribution
  - Bracket orders (entry + TP + SL)
  - Chase orders (follow price with ALO)

- **Trading Strategies**
  - Funding arbitrage
  - Grid trading
  - DCA (Dollar Cost Averaging)
  - Market making (spread and maker-only)

- **Info Scripts**
  - Account overview
  - Position details
  - Funding rates
  - Market data

- **Builder Fee Support**
  - 1 bps (0.01%) fee on trades
  - One-time approval flow
  - API wallet support

### PLAN.md

# Open-Broker: Hyperliquid Trading Skill for OpenClaw Agents

## Executive Summary

Build a modular, open-source Hyperliquid broker skill that:
1. Provides reusable TypeScript scripts for complex trading operations
2. Generates revenue via **builder codes** (1-2 bps on fills)
3. Follows the Agent Skills specification for OpenClaw compatibility
4. Enables agents to execute sophisticated trading strategies based on market views

---

## Architecture Overview

### Directory Structure

```
open-broker/
├── SKILL.md                          # Main skill entry point
├── package.json                      # Dependencies (viem, @nktkas/hyperliquid)
├── tsconfig.json
├── references/
│   ├── OPERATIONS.md                 # Trading operations reference
│   ├── STRATEGIES.md                 # Strategy reference
│   └── RISK.md                       # Risk management reference
├── scripts/
│   ├── core/
│   │   ├── client.ts                 # Hyperliquid client with builder code
│   │   ├── config.ts                 # Config loader (env/file)
│   │   ├── types.ts                  # Type definitions
│   │   └── utils.ts                  # Price/size rounding, conversions
│   ├── info/
│   │   ├── account.ts                # Account state, margin, equity
│   │   ├── positions.ts              # Current positions & PnL
│   │   ├── markets.ts                # Market metadata, prices, orderbook
│   │   └── funding.ts                # Funding rates (hourly/annualized)
│   ├── operations/
│   │   ├── market-order.ts           # Market buy/sell
│   │   ├── limit-order.ts            # Limit orders (GTC/IOC/ALO)
│   │   ├── cancel.ts                 # Cancel orders
│   │   ├── twap.ts                   # Time-weighted average price
│   │   ├── scale.ts                  # Scale in/out with grid
│   │   ├── bracket.ts                # Entry + TP + SL
│   │   └── chase.ts                  # Chase price with limit orders
│   ├── strategies/
│   │   ├── funding-arb.ts            # Perp vs spot funding arbitrage
│   │   ├── delta-neutral.ts          # Delta neutral hedging
│   │   ├── grid.ts                   # Grid trading
│   │   ├── dca.ts                    # Dollar cost averaging
│   │   └── mm-spread.ts              # Simple market making
│   └── risk/
│       ├── liquidation.ts            # Liquidation price calculator
│       ├── exposure.ts               # Position exposure analysis
│       └── margin.ts                 # Margin requirements calculator
└── config/
    └── example.env                   # Example environment variables
```

---

## Revenue Model: Builder Codes

### How It Works
1. **Setup**: Open-broker address holds 100+ USDC in perps (required by Hyperliquid)
2. **User Approval**: Users must sign `ApproveBuilderFee` once (via main wallet, not agent)
3. **Fee Collection**: All orders include builder parameter: `{"b": "0xOUR_ADDRESS", "f": 10}` (1 bps)
4. **Revenue**: Collected fees claimable via standard referral claim process

### Fee Structure
- **Default**: 1 bps (0.01%) on perp trades
- **Premium Strategies**: 2 bps for advanced strategies (funding arb, MM)
- **Max Allowed**: 10 bps perps, 100 bps spot

### Projected Revenue
| Daily Volume | Fee (1 bps) | Monthly Revenue |
|-------------|-------------|-----------------|
| $100K       | $10         | $300            |
| $1M         | $100        | $3,000          |
| $10M        | $1,000      | $30,000         |

---

## Phase 1: Foundational Scripts

### Core Module (`scripts/core/`)

**client.ts** - Hyperliquid client wrapper
- Wraps HTTP API directly (minimal dependencies)
- Auto-injects builder code on all orders
- Handles signing via viem
- Supports both mainnet and testnet

**config.ts** - Configuration management
- Loads from environment variables
- Validates required fields
- Provides defaults for optional fields

**types.ts** - TypeScript type definitions
- Order types, position types, market data types
- Matches Hyperliquid API spec

**utils.ts** - Utility functions
- Price rounding (5 sig figs)
- Size rounding (per asset szDecimals)
- Slippage calculation

### Info Module (`scripts/info/`)

**account.ts**
```bash
npx tsx scripts/info/account.ts
# Output: Account equity, margin used, withdrawable, positions summary
```

**positions.ts**
```bash
npx tsx scripts/info/positions.ts [--coin ETH]
# Output: Position details, entry price, unrealized PnL, liquidation price
```

**funding.ts**
```bash
npx tsx scripts/info/funding.ts [--top 10]
# Output: Current funding rates, annualized, sorted by rate
```

**markets.ts**
```bash
npx tsx scripts/info/markets.ts [--coin ETH]
# Output: Market metadata, current price, 24h volume
```

### Operations Module (`scripts/operations/`)

**market-order.ts**
```bash
npx tsx scripts/operations/market-order.ts --coin ETH --side buy --size 1.0
# Features: Slippage protection, builder fee, execution report
```

**limit-order.ts**
```bash
npx tsx scripts/operations/limit-order.ts --coin ETH --side buy --size 1.0 --price 3500 --tif GTC
# Features: GTC/IOC/ALO support, reduce-only flag, builder fee
```

**cancel.ts**
```bash
npx tsx scripts/operations/cancel.ts --coin ETH [--oid 123456]
# Cancel specific order or all orders for a coin
```

---

## Phase 2: Execution Operations

### TWAP (`scripts/operations/twap.ts`)
```bash
npx tsx scripts/operations/twap.ts \
  --coin ETH --side buy --size 10.0 \
  --duration 3600 --intervals 12 --randomize 20
```

### Scale In/Out (`scripts/operations/scale.ts`)
```bash
npx tsx scripts/operations/scale.ts \
  --coin ETH --side buy --total-size 5.0 \
  --levels 5 --range-pct 2.0 --distribution linear
```

### Bracket Orders (`scripts/operations/bracket.ts`)
```bash
npx tsx scripts/operations/bracket.ts \
  --coin ETH --side buy --size 1.0 \
  --entry-type market --tp-pct 5.0 --sl-pct 2.0
```

---

## Phase 3: Trading Strategies

### Funding Arbitrage (`scripts/strategies/funding-arb.ts`)
```bash
npx tsx scripts/strategies/funding-arb.ts \
  --coin ETH --size 10000 --min-funding 25 --mode perp-spot
```

### Grid Trading (`scripts/strategies/grid.ts`)
```bash
npx tsx scripts/strategies/grid.ts \
  --coin ETH --lower 3000 --upper 4000 --grids 20 --size-per-grid 0.1
```

### DCA (`scripts/strategies/dca.ts`)
```bash
npx tsx scripts/strategies/dca.ts \
  --coin ETH --amount 100 --interval 86400 --duration 30
```

---

## Technical Stack

- **Runtime**: Node.js 22+ with native TypeScript (tsx)
- **Signing**: `viem` for Ethereum signing
- **HTTP**: Native `fetch`
- **CLI Parsing**: `commander` or minimal custom parser
- **No heavy SDK dependency** - direct HTTP API calls for transparency

---

## Development Phases

### Phase 1 (Foundation) - COMPLETE
- [x] Project setup (package.json, tsconfig)
- [x] Core client with builder fee injection
- [x] Config management
- [x] Types and utils
- [x] Info scripts (account, positions, funding, markets)
- [x] Basic operations (market-order, limit-order, cancel)
- [x] SKILL.md

### Phase 2 (Execution) - COMPLETE
- [x] TWAP execution
- [x] Scale in/out
- [x] Bracket orders (with trigger orders for TP/SL)
- [x] Chase orders

### Phase 3 (Strategies) - COMPLETE
- [x] Funding arbitrage
- [x] Grid trading
- [x] DCA automation
- [x] Market making spread

---

## Hyperliquid API Reference

### Endpoints
- **Mainnet**: `https://api.hyperliquid.xyz`
- **Testnet**: `https://api.hyperliquid-testnet.xyz`

### Key Info Endpoints
- `POST /info` with `{"type": "meta"}` - Market metadata
- `POST /info` with `{"type": "allMids"}` - All mid prices
- `POST /info` with `{"type": "clearinghouseState", "user": "0x..."}` - Account state
- `POST /info` with `{"type": "metaAndAssetCtxs"}` - Funding rates included

### Exchange Endpoint
- `POST /exchange` - All trading actions (orders, cancels, transfers)

### Builder Fee
- User approval: `ApproveBuilderFee` action (main wallet only)
- Order parameter: `builder: {"b": "0x...", "f": 10}` (f in tenths of bps)
- Builder must have 100+ USDC in perps account

### README.md

# Open Broker

Hyperliquid trading CLI. Execute orders, manage positions, and run trading strategies on Hyperliquid DEX.

## Installation

```bash
npm install -g openbroker
```

## Quick Start

```bash
# 1. Setup (generates wallet, creates config, approves builder fee)
openbroker setup

# 2. Fund your wallet with USDC on Arbitrum, then deposit at https://app.hyperliquid.xyz/

# 3. Start trading
openbroker account                          # View account info
openbroker buy --coin ETH --size 0.1        # Market buy
openbroker search --query GOLD              # Find markets
```

## Commands

### Setup

```bash
openbroker setup                # One-command setup (wallet + config + builder approval)
```

The setup command handles everything automatically:
- Generates a new wallet or accepts your existing private key
- Saves configuration to `~/.openbroker/.env` (permissions `0600`)
- Approves the builder fee (required for trading)

---

### Info Commands

#### `account` — View Account Info

Show balance, equity, margin, and positions summary.

```bash
openbroker account              # Balance, equity, margin, positions
openbroker account --orders     # Also show open orders
```

| Flag | Description | Default |
|------|-------------|---------|
| `--orders` | Include open orders in the output | — |

#### `positions` — View Positions

Detailed position view with entry/mark prices, PnL, leverage, liquidation distance, and margin used.

```bash
openbroker positions             # All open positions
openbroker positions --coin ETH  # Single position detail
```

| Flag | Description | Default |
|------|-------------|---------|
| `--coin` | Filter to a single asset | — |

#### `funding` — Funding Rates

View funding rates sorted by annualized rate. Highlights high-funding opportunities.

```bash
openbroker funding              # Top 20 by annualized rate
openbroker funding --top 50     # Top 50
openbroker funding --coin ETH   # Single asset
openbroker funding --sort oi    # Sort by open interest
```

| Flag | Description | Default |
|------|-------------|---------|
| `--top` | Number of results to show | `20` |
| `--coin` | Filter to a single asset | — |
| `--sort` | Sort by: `annualized`, `hourly`, or `oi` | `annualized` |
| `--all` | Show all assets including low OI | — |

#### `markets` — Market Data

Market data for perpetuals. Pass `--coin` for a detailed single-asset view with oracle price, min size, and more.

```bash
openbroker markets              # Top 30 perps by volume
openbroker markets --coin ETH   # Detailed view for ETH
openbroker markets --sort change --top 10  # Top movers
```

| Flag | Description | Default |
|------|-------------|---------|
| `--coin` | Detailed view for a single asset | — |
| `--top` | Number of results | `30` |
| `--sort` | Sort by: `volume`, `oi`, or `change` | `volume` |

#### `all-markets` — All Markets

Browse all available markets across main perps, HIP-3 perps, and spot — grouped by type.

```bash
openbroker all-markets                # Everything
openbroker all-markets --type perp    # Main perps only
openbroker all-markets --type hip3    # HIP-3 perps only
openbroker all-markets --type spot    # Spot only
openbroker all-markets --top 20       # Top 20 by volume
```

| Flag | Description | Default |
|------|-------------|---------|
| `--type` | Filter: `perp`, `spot`, `hip3`, or `all` | `all` |
| `--top` | Limit to top N by volume | — |
| `--verbose` | Show detailed output | — |

#### `search` — Search Markets

Search for assets by name across all providers (perps, HIP-3, spot). Shows funding comparison when an asset is listed on multiple venues.

```bash
openbroker search --query GOLD             # Find all GOLD markets
openbroker search --query ETH --type perp  # ETH perps only
openbroker search --query PURR --type spot # PURR spot only
```

| Flag | Description | Default |
|------|-------------|---------|
| `--query` | Search term (matches coin name) | **required** |
| `--type` | Filter: `perp`, `spot`, `hip3`, or `all` | `all` |
| `--verbose` | Show detailed output | — |

#### `spot` — Spot Markets & Balances

```bash
openbroker spot                  # All spot markets
openbroker spot --balances       # Your spot token balances
openbroker spot --coin PURR      # Filter by coin
openbroker spot --top 20         # Top 20 by volume
```

| Flag | Description | Default |
|------|-------------|---------|
| `--balances` | Show your spot token balances instead of markets | — |
| `--coin` | Filter by coin symbol | — |
| `--top` | Limit to top N by volume | — |
| `--verbose` | Show token metadata | — |

---

### Trading Commands

#### `buy` / `sell` / `market` — Market Orders

Execute market orders with slippage protection. `buy` and `sell` are shortcuts that set `--side` automatically.

```bash
openbroker buy --coin ETH --size 0.1
openbroker sell --coin BTC --size 0.01
openbroker buy --coin SOL --size 10 --slippage 100 --dry
openbroker buy --coin ETH --size 0.1 --verbose
```

| Flag | Description | Default |
|------|-------------|---------|
| `--coin` | Asset to trade (ETH, BTC, SOL, HYPE, etc.) | **required** |
| `--side` | Order direction: `buy` or `sell` (auto-set by buy/sell command) | **required** |
| `--size` | Order size in base asset | **required** |
| `--slippage` | Slippage tolerance in bps (basis points) | `50` (0.5%) |
| `--reduce` | Reduce-only order (won't increase position) | `false` |
| `--dry` | Preview order details without executing | — |
| `--verbose` | Show full API request/response | — |

#### `limit` — Limit Orders

Place a limit order at a specific price. Supports three time-in-force modes.

```bash
openbroker limit --coin ETH --side buy --size 1 --price 3000
openbroker limit --coin BTC --side sell --size 0.1 --price 100000 --tif ALO
openbroker limit --coin SOL --side buy --size 10 --price 150 --reduce
```

| Flag | Description | Default |
|------|-------------|---------|
| `--coin` | Asset to trade | **required** |
| `--side` | `buy` or `sell` | **required** |
| `--size` | Order size in base asset | **required** |
| `--price` | Limit price | **required** |
| `--tif` | Time in force: `GTC` (rest on book), `IOC` (fill or cancel), `ALO` (post-only, maker only) | `GTC` |
| `--reduce` | Reduce-only order | `false` |
| `--dry` | Preview without executing | — |

#### `trigger` — Trigger Orders (Conditional TP/SL)

Place conditional orders that activate when price reaches a trigger level. Used for stop losses, take profits, and conditional entries.

```bash
# Take profit: sell HYPE when price rises to $40
openbroker trigger --coin HYPE --side sell --size 0.5 --trigger 40 --type tp

# Stop loss: sell HYPE when price drops to $30
openbroker trigger --coin HYPE --side sell --size 0.5 --trigger 30 --type sl

# Buy stop: buy BTC on breakout above $75k
openbroker trigger --coin BTC --side buy --size 0.01 --trigger 75000 --type sl --reduce false
```

| Flag | Description | Default |
|------|-------------|---------|
| `--coin` | Asset to trade | **required** |
| `--side` | Order side when triggered: `buy` or `sell` | **required** |
| `--size` | Order size in base asset | **required** |
| `--trigger` | Trigger price (order activates at this level) | **required** |
| `--type` | Order type: `tp` (take profit) or `sl` (stop loss) | **required** |
| `--limit` | Custom limit price when triggered (overrides auto-calculation) | auto |
| `--slippage` | Slippage for stop loss limit price in bps | `100` (1%) |
| `--reduce` | Reduce-only order | `true` |
| `--dry` | Preview without placing | — |
| `--verbose` | Show debug output | — |

**Trigger behavior:**
- TP: Limit price = trigger price (favorable fill)
- SL: Limit price = trigger ± slippage (ensures fill in fast markets)

#### `tpsl` — Set TP/SL on Existing Position

Attach take-profit and/or stop-loss trigger orders to an open position. Supports absolute prices, percentage offsets, and breakeven stops.

```bash
openbroker tpsl --coin HYPE --tp 40 --sl 30          # Absolute prices
openbroker tpsl --coin ETH --tp +10% --sl -5%        # Percentage from entry
openbroker tpsl --coin HYPE --tp +10% --sl entry      # Breakeven stop
openbroker tpsl --coin ETH --sl -5%                   # Stop loss only
openbroker tpsl --coin ETH --tp 4000 --sl 3500 --size 0.5  # Partial position
```

| Flag | Description | Default |
|------|-------------|---------|
| `--coin` | Asset with an open position | **required** |
| `--tp` | Take profit price: absolute (`40`), percentage (`+10%`), or `entry` | — |
| `--sl` | Stop loss price: absolute (`30`), percentage (`-5%`), or `entry` | — |
| `--size` | Size to protect (for partial TP/SL) | full position |
| `--sl-slippage` | Stop loss slippage buffer in bps | `100` (1%) |
| `--dry` | Preview orders without placing | — |
| `--verbose` | Show debug output | — |

Shows risk/reward ratio and potential profit/loss before placing.

#### `cancel` — Cancel Orders

```bash
openbroker cancel --all                    # Cancel all open orders
openbroker cancel --coin ETH               # Cancel all ETH orders
openbroker cancel --coin ETH --oid 123456  # Cancel specific order
openbroker cancel --all --dry              # Preview what would be cancelled
```

| Flag | Description | Default |
|------|-------------|---------|
| `--coin` | Cancel orders for a specific coin only | — |
| `--oid` | Cancel a specific order by ID | — |
| `--all` | Cancel all open orders | — |
| `--dry` | Show orders without cancelling | — |

---

### Advanced Execution

#### `twap` — Time-Weighted Average Price

Split a large order into smaller slices executed at regular intervals to minimize market impact.

```bash
# Buy 1 ETH over 1 hour (auto ~12 slices)
openbroker twap --coin ETH --side buy --size 1 --duration 3600

# Sell 0.5 BTC over 30 min, 6 slices, randomized timing
openbroker twap --coin BTC --side sell --size 0.5 --duration 1800 --intervals 6 --randomize 20
```

| Flag | Description | Default |
|------|-------------|---------|
| `--coin` | Asset to trade | **required** |
| `--side` | `buy` or `sell` | **required** |
| `--size` | Total order size in base asset | **required** |
| `--duration` | Total execution time in seconds | **required** |
| `--intervals` | Number of slices | 1 per 5 min |
| `--randomize` | Randomize timing by ±X percent | `0` |
| `--slippage` | Slippage per slice in bps | `50` |
| `--dry` | Show execution plan without trading | — |
| `--verbose` | Show debug output | — |

Reports VWAP, actual slippage, fill rate, and total execution time.

#### `scale` — Scale In/Out

Place a grid of limit orders to scale into or out of a position. Three distribution modes control how size is allocated across price levels.

```bash
openbroker scale --coin ETH --side buy --size 1 --levels 5 --range 2
openbroker scale --coin ETH --side buy --size 2 --levels 8 --range 5 --distribution exponential
openbroker scale --coin BTC --side sell --size 0.5 --levels 4 --range 3 --reduce
```

| Flag | Description | Default |
|------|-------------|---------|
| `--coin` | Asset to trade | **required** |
| `--side` | `buy` or `sell` | **required** |
| `--size` | Total order size in base asset | **required** |
| `--levels` | Number of price levels (orders) | **required** |
| `--range` | Price range from current mid in % | **required** |
| `--distribution` | Size distribution: `linear` (more at better prices), `exponential` (much more), `flat` (equal) | `linear` |
| `--tif` | Time in force: `GTC` or `ALO` | `GTC` |
| `--reduce` | Reduce-only orders (for scaling out) | `false` |
| `--dry` | Show order grid without placing | — |
| `--verbose` | Show debug output | — |

#### `bracket` — Bracket Order (Entry + TP + SL)

Complete trade setup in one command. Supports market or limit entry with automatic take-profit and stop-loss trigger orders.

```bash
openbroker bracket --coin ETH --side buy --size 0.5 --tp 3 --sl 1.5
openbroker bracket --coin BTC --side sell --size 0.1 --entry limit --price 100000 --tp 5 --sl 2
```

| Flag | Description | Default |
|------|-------------|---------|
| `--coin` | Asset to trade | **required** |
| `--side` | Entry direction: `buy` (long) or `sell` (short) | **required** |
| `--size` | Position size in base asset | **required** |
| `--tp` | Take profit distance in % from entry | **required** |
| `--sl` | Stop loss distance in % from entry | **required** |
| `--entry` | Entry type: `market` or `limit` | `market` |
| `--price` | Entry price (required if `--entry limit`) | — |
| `--slippage` | Slippage for market entry in bps | `50` |
| `--dry` | Show bracket plan without executing | — |
| `--verbose` | Show debug output | — |

Executes in 3 steps: Entry → TP trigger → SL trigger. Shows risk/reward ratio and potential profit/loss.

#### `chase` — Chase Order

Follow the price with ALO (post-only) limit orders to get maker fills and avoid taker fees.

```bash
openbroker chase --coin ETH --side buy --size 0.5
openbroker chase --coin SOL --side buy --size 10 --offset 1 --timeout 60 --max-chase 50
openbroker chase --coin BTC --side sell --size 0.1 --offset 2 --timeout 600
```

| Flag | Description | Default |
|------|-------------|---------|
| `--coin` | Asset to trade | **required** |
| `--side` | `buy` or `sell` | **required** |
| `--size` | Order size in base asset | **required** |
| `--offset` | Offset from mid price in bps | `5` (0.05%) |
| `--timeout` | Max time to chase in seconds | `300` (5 min) |
| `--interval` | Price check / order update interval in ms | `2000` |
| `--max-chase` | Max price to chase to in bps from start | `100` (1%) |
| `--reduce` | Reduce-only order | — |
| `--dry` | Show chase parameters without executing | — |
| `--verbose` | Show debug output | — |

Uses ALO orders exclusively, guaranteeing maker rebates. Stops when filled, timed out, or max chase reached.

---

### Strategies

#### `funding-arb` — Funding Arbitrage

Collect funding payments by taking positions opposite to the majority. Monitors funding continuously and auto-closes when rates drop.

```bash
openbroker funding-arb --coin ETH --size 5000 --min-funding 25
openbroker funding-arb --coin BTC --size 10000 --duration 24 --check 30
openbroker funding-arb --coin ETH --size 5000 --dry
```

| Flag | Description | Default |
|------|-------------|---------|
| `--coin` | Asset to trade | **required** |
| `--size` | Position size in USD notional | **required** |
| `--min-funding` | Minimum annualized funding rate to enter (%) | `20` |
| `--max-funding` | Maximum rate — avoid extreme/squeeze risk (%) | `200` |
| `--duration` | How long to run in hours | ∞ |
| `--check` | Funding check interval in minutes | `60` |
| `--close-at` | Close position when funding drops below X% | `5` |
| `--mode` | `perp` (directional) or `hedge` (delta neutral — not yet implemented) | `perp` |
| `--dry` | Show opportunity analysis without trading | — |
| `--verbose` | Show debug output | — |

**Note:** Hyperliquid funding is paid **hourly** (not 8h like CEXs). Annualized = hourly × 8,760.

#### `grid` — Grid Trading

Automatically buy low and sell high within a price range. Replaces filled orders on the opposite side.

```bash
openbroker grid --coin ETH --lower 3000 --upper 4000 --grids 10 --size 0.1
openbroker grid --coin BTC --lower 90000 --upper 100000 --grids 5 --size 0.01 --mode long
```

| Flag | Description | Default |
|------|-------------|---------|
| `--coin` | Asset to trade | **required** |
| `--lower` | Lower bound of grid (price) | **required** |
| `--upper` | Upper bound of grid (price) | **required** |
| `--grids` | Number of grid levels | `10` |
| `--size` | Size per grid level in base asset | — |
| `--total-size` | OR total size to distribute across grids | — |
| `--mode` | `neutral` (buy+sell), `long` (buys only), `short` (sells only) | `neutral` |
| `--refresh` | Rebalance check interval in seconds | `60` |
| `--duration` | How long to run in hours | ∞ |
| `--dry` | Show grid plan without placing orders | — |
| `--verbose` | Show debug output | — |

Handles graceful shutdown (Ctrl+C) — cancels all grid orders and prints PnL summary.

#### `dca` — Dollar Cost Averaging

Accumulate a position over time with regular purchases at fixed USD amounts.

```bash
openbroker dca --coin ETH --amount 100 --interval 1h --count 24
openbroker dca --coin BTC --total 5000 --interval 1d --count 30
```

| Flag | Description | Default |
|------|-------------|---------|
| `--coin` | Asset to accumulate | **required** |
| `--amount` | USD amount per purchase | — |
| `--total` | OR total USD to invest (calculates per-purchase) | — |
| `--interval` | Time between purchases: `Xm`, `Xh`, `Xd`, `Xw` | **required** |
| `--count` | Number of purchases to make | **required** |
| `--slippage` | Slippage tolerance in bps | `50` |
| `--dry` | Show DCA plan and schedule without executing | — |
| `--verbose` | Show debug output | — |

Reports running average price, total acquired, and unrealized PnL after completion.

#### `mm-maker` — Market Making (ALO / Maker-Only)

Provide liquidity using ALO (Add Liquidity Only) orders that are **rejected** if they would cross the spread. Guarantees you always earn the maker rebate (~0.3 bps). Reads the actual order book for pricing.

```bash
openbroker mm-maker --coin HYPE --size 1 --offset 1
openbroker mm-maker --coin ETH --size 0.1 --offset 2 --max-position 0.5
```

| Flag | Description | Default |
|------|-------------|---------|
| `--coin` | Asset to market make | **required** |
| `--size` | Order size on each side (base asset) | **required** |
| `--offset` | Offset from best bid/ask in bps | `1` |
| `--max-position` | Max net position before stopping that side | 3× size |
| `--skew-factor` | How aggressively to skew for inventory | `2.0` |
| `--refresh` | Refresh interval in milliseconds | `2000` |
| `--duration` | How long to run in minutes | ∞ |
| `--dry` | Show setup without trading | — |
| `--verbose` | Show debug output | — |

**Fee structure:** Taker ~2.5 bps (you pay), Maker ~0.3 bps (you earn). ALO-only = always earn.

#### `mm-spread` — Market Making (Spread-Based)

Place bid/ask quotes around the mid price, earning the spread when both sides fill. Includes inventory skewing and cooldown after fills.

```bash
openbroker mm-spread --coin ETH --size 0.1 --spread 10
openbroker mm-spread --coin BTC --size 0.01 --spread 5 --max-position 0.03 --cooldown 3000
```

| Flag | Description | Default |
|------|-------------|---------|
| `--coin` | Asset to market make | **required** |
| `--size` | Order size on each side (base asset) | **required** |
| `--spread` | Total spread width in bps from mid | **required** |
| `--skew-factor` | How aggressively to skew for inventory | `2.0` |
| `--max-position` | Maximum net position | 3× size |
| `--cooldown` | Cooldown after fill before same-side requote (ms) | `5000` |
| `--refresh` | Refresh interval in milliseconds | `2000` |
| `--duration` | How long to run in minutes | ∞ |
| `--dry` | Show strategy parameters without trading | — |
| `--verbose` | Show debug output | — |

**Inventory management:** When LONG → bid wider, ask tighter. When SHORT → bid tighter, ask wider. At max position → stops quoting that side.

---

## Global Options

| Flag | Description |
|------|-------------|
| `--help`, `-h` | Show help for a command |
| `--dry` | Preview without executing (all trading/strategy commands) |
| `--verbose` | Show debug output including API requests/responses |
| `--version`, `-v` | Print the CLI version |

## Safety

**Always use `--dry` first** to preview any operation:

```bash
openbroker buy --coin ETH --size 0.1 --dry
```

**Use testnet** for testing:

```bash
export HYPERLIQUID_NETWORK="testnet"
```

## Configuration

Config is loaded from these locations (in order of priority):
1. Environment variables
2. `.env` file in current directory
3. `~/.openbroker/.env` (global config)

Run `openbroker setup` to create the global config, or set environment variables:

```bash
export HYPERLIQUID_PRIVATE_KEY=0x...     # Required: wallet private key
export HYPERLIQUID_NETWORK=mainnet       # Optional: mainnet (default) or testnet
export HYPERLIQUID_ACCOUNT_ADDRESS=0x... # Optional: for API wallets
```

### API Wallet Setup

For automated trading, use an API wallet:

```bash
export HYPERLIQUID_PRIVATE_KEY="0x..."        # API wallet private key
export HYPERLIQUID_ACCOUNT_ADDRESS="0x..."    # Main account address
```

**Note:** Builder fee must be approved with the main wallet first. Sub-accounts cannot approve builder fees. After approval, you can switch to using the API wallet for trading.

## Builder Fee

Open Broker charges **1 bps (0.01%)** per trade to fund development. The builder fee is automatically approved during `openbroker setup`.

```bash
openbroker approve-builder --check       # Check approval status
openbroker approve-builder               # Retry approval if needed
openbroker approve-builder --max-fee "0.05%"  # Custom max fee
```

| Flag | Description | Default |
|------|-------------|---------|
| `--check` | Only check current approval status, don't approve | — |
| `--max-fee` | Maximum fee rate to approve | `0.1%` |
| `--builder` | Custom builder address (advanced) | Open Broker |
| `--verbose` | Show debug output | — |

## Development

For local development without global install:

```bash
git clone https://github.com/monemetrics/openbroker.git
cd openbroker
npm install
npx tsx scripts/info/account.ts
```

## License

MIT

### references/OPERATIONS.md

# Open Broker - Operations Reference

## Info Scripts

### account.ts
Display account summary including equity, margin, and positions.

```bash
npx tsx scripts/info/account.ts [--orders]
```

**Output:**
- Account value and margin used
- Withdrawable balance
- Positions summary (if any)
- Open orders (with --orders flag)

### positions.ts
Display detailed position information.

```bash
npx tsx scripts/info/positions.ts [--coin <COIN>]
```

**Output:**
- Entry price and current mark
- Unrealized PnL and ROE
- Liquidation price and distance
- Leverage and margin used

### funding.ts
Display funding rates across all markets.

```bash
npx tsx scripts/info/funding.ts [--top <N>] [--coin <COIN>] [--sort <TYPE>] [--all]
```

**Arguments:**
- `--top` - Number of results (default: 20)
- `--coin` - Filter to specific coin
- `--sort` - Sort by: annualized, hourly, oi (default: annualized)
- `--all` - Include low OI markets

**Output:**
- Hourly funding rate
- Annualized rate (hourly × 8760)
- Premium (mark vs oracle)
- Open interest
- High funding opportunities

### markets.ts
Display market data and metadata.

```bash
npx tsx scripts/info/markets.ts [--top <N>] [--coin <COIN>] [--sort <TYPE>]
```

**Arguments:**
- `--top` - Number of results (default: 30)
- `--coin` - Show detailed view for single coin
- `--sort` - Sort by: volume, oi, change (default: volume)

**Output:**
- Mark and oracle prices
- 24h change and volume
- Open interest
- Max leverage and size decimals

---

## Trading Operations

### market-order.ts
Execute market order with slippage protection.

```bash
npx tsx scripts/operations/market-order.ts \
  --coin <COIN> \
  --side <buy|sell> \
  --size <SIZE> \
  [--slippage <BPS>] \
  [--reduce] \
  [--dry]
```

**How it works:**
1. Gets current mid price
2. Calculates limit price with slippage buffer
3. Submits IOC (Immediate or Cancel) order
4. Reports fill details

**Arguments:**
- `--coin` - Asset to trade (ETH, BTC, etc.)
- `--side` - buy or sell
- `--size` - Size in base asset
- `--slippage` - Slippage tolerance in bps (default: 50 = 0.5%)
- `--reduce` - Reduce-only (for closing positions)
- `--dry` - Preview without executing

### limit-order.ts
Place limit order at specified price.

```bash
npx tsx scripts/operations/limit-order.ts \
  --coin <COIN> \
  --side <buy|sell> \
  --size <SIZE> \
  --price <PRICE> \
  [--tif <GTC|IOC|ALO>] \
  [--reduce] \
  [--dry]
```

**Time in Force options:**
- `GTC` - Good Till Cancel (default): Rests on book until filled or cancelled
- `IOC` - Immediate Or Cancel: Fills immediately or cancels unfilled portion
- `ALO` - Add Liquidity Only: Post-only, rejected if would take liquidity

**Arguments:**
- `--coin` - Asset to trade
- `--side` - buy or sell
- `--size` - Size in base asset
- `--price` - Limit price
- `--tif` - Time in force (default: GTC)
- `--reduce` - Reduce-only
- `--dry` - Preview without executing

### cancel.ts
Cancel open orders.

```bash
npx tsx scripts/operations/cancel.ts \
  [--coin <COIN>] \
  [--oid <ORDER_ID>] \
  [--all] \
  [--dry]
```

**Modes:**
- `--all` - Cancel all open orders
- `--coin` - Cancel all orders for specific coin
- `--oid` - Cancel specific order by ID

---

## Advanced Execution Operations

### twap.ts
Time-Weighted Average Price execution - split large orders over time.

```bash
npx tsx scripts/operations/twap.ts \
  --coin <COIN> \
  --side <buy|sell> \
  --size <SIZE> \
  --duration <SECONDS> \
  [--intervals <N>] \
  [--randomize <PCT>] \
  [--slippage <BPS>] \
  [--dry]
```

**How it works:**
1. Splits total size into N intervals
2. Executes each slice as market order
3. Optionally randomizes timing to avoid detection
4. Reports VWAP and execution stats

**Arguments:**
- `--duration` - Total execution time in seconds
- `--intervals` - Number of slices (default: 1 per 5 minutes)
- `--randomize` - Randomize timing by ±X percent

**Example:**
```bash
# Buy 2 ETH over 1 hour in 12 slices with 20% timing randomization
npx tsx scripts/operations/twap.ts --coin ETH --side buy --size 2 --duration 3600 --intervals 12 --randomize 20
```

### scale.ts
Scale In/Out - place a grid of limit orders at multiple price levels.

```bash
npx tsx scripts/operations/scale.ts \
  --coin <COIN> \
  --side <buy|sell> \
  --size <SIZE> \
  --levels <N> \
  --range <PCT> \
  [--distribution <linear|exponential|flat>] \
  [--reduce] \
  [--tif <GTC|ALO>] \
  [--dry]
```

**How it works:**
1. Calculates price levels based on range from mid
2. Distributes size across levels based on distribution type
3. Places limit orders at each level
4. Reports order IDs for management

**Distributions:**
- `linear` (default) - More size at better prices (further from mid)
- `exponential` - Much more size at better prices
- `flat` - Equal size at all levels

**Example:**
```bash
# Scale into 1 ETH with 5 buys ranging 2% below mid, more size at lower prices
npx tsx scripts/operations/scale.ts --coin ETH --side buy --size 1 --levels 5 --range 2 --distribution linear
```

### bracket.ts
Bracket Order - entry with take-profit and stop-loss.

```bash
npx tsx scripts/operations/bracket.ts \
  --coin <COIN> \
  --side <buy|sell> \
  --size <SIZE> \
  --tp <PCT> \
  --sl <PCT> \
  [--entry <market|limit>] \
  [--price <PRICE>] \
  [--slippage <BPS>] \
  [--dry]
```

**How it works:**
1. Executes entry order (market or limit)
2. Places take-profit as reduce-only limit order
3. Places stop-loss as reduce-only limit order
4. Reports all order IDs

**Important Notes:**
- For LONG: TP above entry, SL below entry
- For SHORT: TP below entry, SL above entry
- Both TP and SL are limit orders - cancel one when the other fills!

**Example:**
```bash
# Long ETH with 3% TP and 1.5% SL (2:1 risk/reward)
npx tsx scripts/operations/bracket.ts --coin ETH --side buy --size 0.5 --tp 3 --sl 1.5
```

### chase.ts
Chase Order - follow price with limit orders until filled.

```bash
npx tsx scripts/operations/chase.ts \
  --coin <COIN> \
  --side <buy|sell> \
  --size <SIZE> \
  [--offset <BPS>] \
  [--timeout <SECONDS>] \
  [--interval <MS>] \
  [--max-chase <BPS>] \
  [--reduce] \
  [--dry]
```

**How it works:**
1. Places ALO (post-only) order at mid ± offset
2. Monitors price and adjusts order to follow
3. Stops when filled, timeout reached, or max chase exceeded
4. Guarantees maker rebates (no taker fees)

**Arguments:**
- `--offset` - Distance from mid in bps (default: 5)
- `--timeout` - Max chase time in seconds (default: 300)
- `--max-chase` - Max price move to chase in bps (default: 100)

**Example:**
```bash
# Chase buy ETH with 5 bps offset, 5 min timeout
npx tsx scripts/operations/chase.ts --coin ETH --side buy --size 0.5 --offset 5 --timeout 300
```

---

## Hyperliquid Specifics

### Funding
- Paid/received **hourly** (not 8h like most CEXs)
- Annualized = hourly × 8760
- Positive rate: longs pay shorts
- Negative rate: shorts pay longs

### Order Types
- **Limit GTC**: Standard resting order
- **Limit IOC**: Market order with price protection
- **Limit ALO**: Maker-only, guaranteed rebate

### Price/Size Rounding
- Prices: 5 significant figures, max 6 decimals
- Sizes: Asset-specific szDecimals (e.g., ETH=4, BTC=5)

### Leverage
- Cross margin: Shared across positions
- Isolated margin: Per-position margin
- Default: Cross margin

### Builder Fee
All orders include builder fee for open-broker revenue.
- Default: 1 bps (0.01%)
- Configurable via BUILDER_FEE env var

### references/STRATEGIES.md

# Open Broker - Strategies Reference

## Overview

Trading strategies are longer-running scripts that implement specific trading logic.
Unlike operations (single orders), strategies manage positions over time.

All strategies support `--dry` for previewing without execution.

---

## Funding Arbitrage

Collect funding payments by positioning opposite to the majority.

```bash
npx tsx scripts/strategies/funding-arb.ts \
  --coin <COIN> \
  --size <USD_NOTIONAL> \
  [--min-funding <PCT>] \
  [--max-funding <PCT>] \
  [--duration <HOURS>] \
  [--check <MINUTES>] \
  [--close-at <PCT>] \
  [--dry]
```

### How it Works

1. Monitors funding rate for the specified coin
2. When annualized funding exceeds threshold:
   - Positive funding (longs pay shorts) → go SHORT
   - Negative funding (shorts pay longs) → go LONG
3. Holds position to collect hourly funding payments
4. Closes when funding drops below threshold

### Arguments

| Argument | Description | Default |
|----------|-------------|---------|
| `--coin` | Asset to trade | Required |
| `--size` | Position size in USD notional | Required |
| `--min-funding` | Minimum annualized rate to enter (%) | 20% |
| `--max-funding` | Skip extreme rates (risk of squeeze) | 200% |
| `--duration` | Runtime in hours | Infinite |
| `--check` | Check interval in minutes | 60 |
| `--close-at` | Close when funding drops below (%) | 5% |

### Example

```bash
# Collect funding on ETH if rate > 25% annualized
npx tsx scripts/strategies/funding-arb.ts --coin ETH --size 5000 --min-funding 25

# Run for 24 hours, check every 30 minutes
npx tsx scripts/strategies/funding-arb.ts --coin BTC --size 10000 --duration 24 --check 30
```

### Risk Considerations

- **Directional Risk**: You're exposed to price movements
- **Squeeze Risk**: High funding often precedes reversals
- **Use `--max-funding`** to avoid dangerous rates
- **Use `--close-at`** to exit before funding dries up

---

## Grid Trading

Place a grid of orders across a price range, profiting from oscillations.

```bash
npx tsx scripts/strategies/grid.ts \
  --coin <COIN> \
  --lower <PRICE> \
  --upper <PRICE> \
  --grids <N> \
  --size <SIZE> \
  [--mode <neutral|long|short>] \
  [--refresh <SECONDS>] \
  [--duration <HOURS>] \
  [--dry]
```

### How it Works

1. Divides price range into N evenly-spaced levels
2. Places buy orders below current price
3. Places sell orders above current price
4. When a buy fills, places a sell one level up
5. When a sell fills, places a buy one level down
6. Profit = spread × size per round trip

### Arguments

| Argument | Description | Default |
|----------|-------------|---------|
| `--coin` | Asset to trade | Required |
| `--lower` | Lower bound of grid | Required |
| `--upper` | Upper bound of grid | Required |
| `--grids` | Number of grid levels | 10 |
| `--size` | Size per grid level | Required |
| `--total-size` | OR total size to distribute | - |
| `--mode` | neutral, long (buys only), short (sells only) | neutral |
| `--refresh` | Refresh interval in seconds | 60 |
| `--duration` | Runtime in hours | Infinite |

### Modes

- **neutral**: Buys below mid, sells above mid
- **long**: Only buy orders (accumulation grid)
- **short**: Only sell orders (distribution grid)

### Example

```bash
# ETH grid from $3000-$4000 with 10 levels
npx tsx scripts/strategies/grid.ts --coin ETH --lower 3000 --upper 4000 --grids 10 --size 0.1

# Accumulation grid (buys only)
npx tsx scripts/strategies/grid.ts --coin BTC --lower 90000 --upper 100000 --grids 5 --size 0.01 --mode long
```

### Risk Considerations

- **Range Break**: If price exits grid range, you're stuck with inventory
- **Downside Grid**: Long mode accumulates on the way down
- **Capital Efficiency**: Funds are spread across levels
- **Set realistic ranges** based on expected volatility

---

## DCA (Dollar Cost Averaging)

Automatically buy fixed amounts at regular intervals.

```bash
npx tsx scripts/strategies/dca.ts \
  --coin <COIN> \
  --amount <USD> \
  --interval <PERIOD> \
  --count <N> \
  [--total <USD>] \
  [--slippage <BPS>] \
  [--dry]
```

### How it Works

1. Calculates purchase schedule based on interval and count
2. Executes market buy at each interval
3. Reports running average price and total acquired
4. Compares final average to price range

### Arguments

| Argument | Description | Default |
|----------|-------------|---------|
| `--coin` | Asset to accumulate | Required |
| `--amount` | USD per purchase | Required* |
| `--total` | OR total USD to invest | - |
| `--interval` | Time between purchases | Required |
| `--count` | Number of purchases | Required |
| `--slippage` | Slippage tolerance in bps | 50 |

*Either `--amount` or `--total` is required

### Interval Format

- `Xm` = X minutes (e.g., `30m`)
- `Xh` = X hours (e.g., `4h`, `24h`)
- `Xd` = X days (e.g., `1d`, `7d`)
- `Xw` = X weeks (e.g., `1w`)

### Example

```bash
# Buy $100 of ETH every hour for 24 hours
npx tsx scripts/strategies/dca.ts --coin ETH --amount 100 --interval 1h --count 24

# Invest $5000 in BTC over 30 days
npx tsx scripts/strategies/dca.ts --coin BTC --total 5000 --interval 1d --count 30
```

### Benefits

- Removes timing decisions
- Averages out volatility
- Disciplined accumulation
- Set and forget

---

## Market Making Spread

Quote bid/ask around mid price, earning the spread with automatic inventory management.

```bash
npx tsx scripts/strategies/mm-spread.ts \
  --coin <COIN> \
  --size <SIZE> \
  --spread <BPS> \
  [--skew-factor <MULTIPLIER>] \
  [--refresh <MS>] \
  [--max-position <SIZE>] \
  [--cooldown <MS>] \
  [--duration <MINUTES>] \
  [--dry]
```

### How it Works

1. Places bid at mid - spread/2, ask at mid + spread/2
2. Gets fresh market data and actual position from exchange each iteration
3. **Inventory skewing**: Automatically adjusts quotes based on position
   - LONG position → Bid wider (less aggressive), Ask tighter (encourage selling)
   - SHORT position → Bid tighter (encourage buying), Ask wider
4. Cooldown after fills prevents chasing momentum
5. At max position, stops quoting that side entirely

### Arguments

| Argument | Description | Default |
|----------|-------------|---------|
| `--coin` | Asset to make | Required |
| `--size` | Order size each side | Required |
| `--spread` | Total spread in bps | Required |
| `--skew-factor` | How aggressively to skew for inventory | 2.0 |
| `--refresh` | Refresh interval in ms | 2000 |
| `--max-position` | Max net position | 3× size |
| `--cooldown` | Delay after fill before same-side quote (ms) | 5000 |
| `--duration` | Runtime in minutes | Infinite |

### Example

```bash
# Make ETH with 10bps spread
npx tsx scripts/strategies/mm-spread.ts --coin ETH --size 0.1 --spread 10

# Tighter position limit and faster cooldown
npx tsx scripts/strategies/mm-spread.ts --coin BTC --size 0.01 --spread 5 --max-position 0.03 --cooldown 3000
```

### Inventory Skewing Explained

The `--skew-factor` controls how aggressively quotes are adjusted based on inventory:

- At **neutral** (0 position): Bid and Ask are symmetric around mid
- At **max long**: Bid is `skew-factor`× wider, Ask is `skew-factor`× tighter
- At **max short**: Bid is `skew-factor`× tighter, Ask is `skew-factor`× wider

Example with 10bps spread and 2.0 skew-factor:
- Neutral: Bid -5bps, Ask +5bps
- 50% long: Bid -10bps (wider), Ask +2.5bps (tighter)
- Max long: Bid -15bps, Ask ~0bps (very tight)

### Risk Considerations

- **Adverse Selection**: Getting filled by informed traders
- **Inventory Risk**: Accumulating position in trending markets
- **Use smaller `--max-position`** for volatile assets
- **Increase `--cooldown`** to avoid chasing momentum
- **Increase `--skew-factor`** for more aggressive mean reversion

---

## Maker-Only MM (ALO Orders)

Provide liquidity using ALO (Add Liquidity Only) orders that guarantee maker rebates.

```bash
npx tsx scripts/strategies/mm-maker.ts \
  --coin <COIN> \
  --size <SIZE> \
  --offset <BPS> \
  [--max-position <SIZE>] \
  [--skew-factor <MULTIPLIER>] \
  [--refresh <MS>] \
  [--duration <MINUTES>] \
  [--dry]
```

### How it Works

1. Gets real order book (best bid/ask) instead of just mid price
2. Uses **ALO (Add Liquidity Only)** orders exclusively
3. ALO orders are REJECTED if they would cross the spread
4. This guarantees you ALWAYS earn maker rebate (~0.3 bps)
5. Never pays taker fees - every fill is a maker fill

### Arguments

| Argument | Description | Default |
|----------|-------------|---------|
| `--coin` | Asset to make | Required |
| `--size` | Order size each side | Required |
| `--offset` | Offset from best bid/ask in bps | 1 |
| `--max-position` | Max net position | 3× size |
| `--skew-factor` | How aggressively to skew for inventory | 2.0 |
| `--refresh` | Refresh interval in ms | 2000 |
| `--duration` | Runtime in minutes | Infinite |

### Fee Advantage

| Order Type | Fee | Your Profit |
|------------|-----|-------------|
| Taker (GTC that crosses) | ~2.5 bps | LOSE |
| Maker (ALO resting) | -0.3 bps | EARN |

By using ALO orders exclusively:
- You NEVER pay taker fees
- You ALWAYS earn maker rebates
- Even small spread profits stay positive after fees

### Example

```bash
# Market make HYPE with ALO orders, 1 bps from best bid/ask
npx tsx scripts/strategies/mm-maker.ts --coin HYPE --size 1 --offset 1

# Preview the setup
npx tsx scripts/strategies/mm-maker.ts --coin ETH --size 0.1 --offset 2 --dry
```

### ALO Rejections

ALO rejections are NORMAL and expected. They mean:
- Your order would have crossed the spread
- The system protected you from being a taker
- Just retry with updated prices (which the strategy does automatically)

High rejection rates indicate:
- Market is moving fast
- Your offset might be too tight
- Consider increasing `--offset` or `--refresh`

### When to Use Maker-Only vs Regular MM

**Use Maker-Only (mm-maker.ts) when:**
- You want guaranteed maker rebates
- The spread is tight enough for ALO to work
- You're patient and willing to wait for fills

**Use Regular MM (mm-spread.ts) when:**
- You need faster fills even if paying fees
- The market is very volatile
- You're fine with occasional taker fills

---

## Strategy Selection Guide

| Goal | Strategy | Risk Level |
|------|----------|------------|
| Collect yield | Funding Arb | Medium |
| Range-bound profit | Grid | Medium |
| Long-term accumulate | DCA | Low |
| Active trading (fast) | MM Spread | High |
| Active trading (safe) | MM Maker | Medium |

### When to Use Each

**Funding Arb**
- Funding is elevated (>20% annualized)
- You can handle directional exposure
- Market is not about to squeeze

**Grid Trading**
- Market is ranging/consolidating
- You have a view on support/resistance
- Volatility is moderate

**DCA**
- Long-term bullish on an asset
- Want to avoid timing the market
- Disciplined accumulation

**Market Making**
- Low volatility, tight spreads
- Active monitoring possible
- Comfortable with inventory risk

---

## Common Arguments

All strategies support:

| Argument | Description |
|----------|-------------|
| `--dry` | Preview without executing |
| `--verbose` | Enable debug logging |

## Stopping Strategies

All strategies handle `Ctrl+C` gracefully:
1. Cancels open orders
2. Prints summary
3. Exits cleanly

Running positions are NOT closed automatically - manage separately.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ya7ya",
  "slug": "openbroker",
  "displayName": "Open-broker",
  "latest": {
    "version": "1.0.44",
    "publishedAt": 1772033797050,
    "commit": "https://github.com/openclaw/skills/commit/c51133361dc8a2c4b1b8541a971b16711cd37638"
  },
  "history": [
    {
      "version": "1.0.39",
      "publishedAt": 1771065643517,
      "commit": "https://github.com/openclaw/skills/commit/e17821c9c19b763f66327abd67ffa616fb931b88"
    },
    {
      "version": "1.0.37",
      "publishedAt": 1770561464905,
      "commit": "https://github.com/openclaw/skills/commit/3f87517ac31bf28a24bfbfb38dff7747fbefeb02"
    },
    {
      "version": "1.0.3",
      "publishedAt": 1770289062846,
      "commit": "https://github.com/clawdbot/skills/commit/6f533d115375f4f08e3910ebf804e15a5987e3dc"
    },
    {
      "version": "1.0.1",
      "publishedAt": 1770199172141,
      "commit": "https://github.com/clawdbot/skills/commit/50c807599d4bfc2d65cc78726d4ec14798d1edb7"
    }
  ]
}
```

### bin/cli.ts

```typescript
#!/usr/bin/env node
// Open Broker CLI - Hyperliquid trading toolkit

import { spawn } from 'child_process';
import { fileURLToPath } from 'url';
import path from 'path';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const scriptsDir = path.resolve(__dirname, '../scripts');

const commands: Record<string, { script: string; description: string }> = {
  // Setup
  'setup': { script: 'setup/onboard.ts', description: 'Interactive setup wizard' },
  'onboard': { script: 'setup/onboard.ts', description: 'Interactive setup wizard' },
  'approve-builder': { script: 'setup/approve-builder.ts', description: 'Approve builder fee' },

  // Info
  'account': { script: 'info/account.ts', description: 'View account balance and equity' },
  'positions': { script: 'info/positions.ts', description: 'View open positions' },
  'funding': { script: 'info/funding.ts', description: 'View funding rates' },
  'markets': { script: 'info/markets.ts', description: 'View market data' },
  'all-markets': { script: 'info/all-markets.ts', description: 'View all markets (perps, HIP-3, spot)' },
  'search': { script: 'info/search-markets.ts', description: 'Search for assets across providers' },
  'spot': { script: 'info/spot.ts', description: 'View spot markets and balances' },

  // Operations
  'buy': { script: 'operations/market-order.ts', description: 'Market buy order' },
  'sell': { script: 'operations/market-order.ts', description: 'Market sell order' },
  'market': { script: 'operations/market-order.ts', description: 'Market order' },
  'limit': { script: 'operations/limit-order.ts', description: 'Limit order' },
  'trigger': { script: 'operations/trigger-order.ts', description: 'Trigger order (TP/SL)' },
  'tpsl': { script: 'operations/set-tpsl.ts', description: 'Set TP/SL on position' },
  'cancel': { script: 'operations/cancel.ts', description: 'Cancel orders' },
  'twap': { script: 'operations/twap.ts', description: 'TWAP execution' },
  'scale': { script: 'operations/scale.ts', description: 'Scale in/out orders' },
  'bracket': { script: 'operations/bracket.ts', description: 'Bracket order (entry + TP + SL)' },
  'chase': { script: 'operations/chase.ts', description: 'Chase order with ALO' },

  // Strategies
  'funding-arb': { script: 'strategies/funding-arb.ts', description: 'Funding arbitrage strategy' },
  'grid': { script: 'strategies/grid.ts', description: 'Grid trading strategy' },
  'dca': { script: 'strategies/dca.ts', description: 'DCA strategy' },
  'mm-spread': { script: 'strategies/mm-spread.ts', description: 'Market making (spread)' },
  'mm-maker': { script: 'strategies/mm-maker.ts', description: 'Market making (ALO)' },
};

function printHelp() {
  console.log(`
Open Broker - Hyperliquid Trading CLI

Usage: openbroker <command> [options]

Setup:
  setup                One-command setup (wallet + config + builder approval)

Info Commands:
  account              View account balance, equity, and margin
  positions            View open positions with PnL
  funding              View funding rates (sorted by annualized rate)
  markets              View market data for main perps
  all-markets          View all markets (perps, HIP-3, spot)
  search               Search for assets across all providers
  spot                 View spot markets and balances

Trading Commands:
  buy                  Market buy order
  sell                 Market sell order
  market               Market order (specify --side)
  limit                Limit order
  trigger              Trigger order (stop loss / take profit)
  tpsl                 Set TP/SL on existing position
  cancel               Cancel orders

Advanced Execution:
  twap                 Time-weighted average price execution
  scale                Scale in/out with multiple orders
  bracket              Entry with TP and SL
  chase                Chase price with ALO orders

Strategies:
  funding-arb          Funding rate arbitrage
  grid                 Grid trading
  dca                  Dollar cost averaging
  mm-spread            Market making (spread-based)
  mm-maker             Market making (ALO orders)

Options:
  --help, -h           Show help for a command
  --dry                Preview without executing
  --verbose            Show debug output

Utility:
  approve-builder      Check or retry builder fee approval

Examples:
  openbroker setup                              # First-time setup (does everything)
  openbroker account                            # View account info
  openbroker buy --coin ETH --size 0.1          # Market buy 0.1 ETH
  openbroker limit --coin BTC --side buy --size 0.01 --price 60000
  openbroker search --query GOLD                # Find GOLD across providers
  openbroker tpsl --coin HYPE --tp 40 --sl 30   # Set TP/SL on position

Documentation: https://github.com/aurracloud/open-broker
`);
}

function runScript(scriptPath: string, args: string[]) {
  const fullPath = path.join(scriptsDir, scriptPath);

  // Use tsx to run TypeScript directly
  const child = spawn('npx', ['tsx', fullPath, ...args], {
    stdio: 'inherit',
    cwd: path.resolve(__dirname, '..'),
    env: { ...process.env },
  });

  child.on('error', (err) => {
    if ((err as NodeJS.ErrnoException).code === 'ENOENT') {
      console.error('Error: npx/tsx not found. Please ensure Node.js is installed.');
    } else {
      console.error('Error:', err.message);
    }
    process.exit(1);
  });

  child.on('exit', (code) => {
    process.exit(code ?? 0);
  });
}

function main() {
  const args = process.argv.slice(2);

  if (args.length === 0 || args[0] === '--help' || args[0] === '-h') {
    printHelp();
    process.exit(0);
  }

  const command = args[0].toLowerCase();
  const commandArgs = args.slice(1);

  // Handle buy/sell shortcuts
  if (command === 'buy') {
    runScript(commands['market'].script, ['--side', 'buy', ...commandArgs]);
    return;
  }
  if (command === 'sell') {
    runScript(commands['market'].script, ['--side', 'sell', ...commandArgs]);
    return;
  }

  // Handle version
  if (command === '--version' || command === '-v') {
    import('../package.json', { with: { type: 'json' } }).then((pkg) => {
      console.log(`openbroker v${pkg.default.version}`);
      process.exit(0);
    });
    return;
  }

  const cmd = commands[command];
  if (!cmd) {
    console.error(`Unknown command: ${command}`);
    console.log('Run "openbroker --help" for usage information.');
    process.exit(1);
  }

  runScript(cmd.script, commandArgs);
}

main();
```

### bin/openbroker.js

```javascript
#!/usr/bin/env node

// This wrapper runs the TypeScript CLI using tsx
import { spawn } from 'child_process';
import { fileURLToPath } from 'url';
import path from 'path';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const packageRoot = path.dirname(__dirname);
const cliPath = path.join(__dirname, 'cli.ts');

// Run the TypeScript CLI with tsx from package's node_modules
const tsxBin = path.join(packageRoot, 'node_modules', '.bin', 'tsx');

const child = spawn(
  tsxBin,
  [cliPath, ...process.argv.slice(2)],
  {
    stdio: 'inherit',
    cwd: packageRoot,
    env: {
      ...process.env,
      // Preserve the original working directory for local .env lookup
      OPENBROKER_CWD: process.cwd(),
      // Suppress Node.js experimental warnings
      NODE_NO_WARNINGS: '1',
    },
  }
);

child.on('error', (err) => {
  // If tsx binary not found, try npx tsx as fallback
  if (err.code === 'ENOENT') {
    const fallback = spawn(
      'npx',
      ['tsx', cliPath, ...process.argv.slice(2)],
      {
        stdio: 'inherit',
        cwd: packageRoot,
        env: {
          ...process.env,
          OPENBROKER_CWD: process.cwd(),
          NODE_NO_WARNINGS: '1',
        },
      }
    );
    fallback.on('exit', (code) => process.exit(code ?? 0));
    fallback.on('error', () => {
      console.error('Error: tsx not found. Try reinstalling openbroker.');
      process.exit(1);
    });
  } else {
    console.error('Error:', err.message);
    process.exit(1);
  }
});

child.on('exit', (code) => {
  process.exit(code ?? 0);
});
```

### config/example.env

```env
# Open Broker - Environment Variables
# Copy this file to .env in the project root and fill in your values:
#   cp config/example.env .env

# Required: Your wallet private key (64 hex chars with 0x prefix)
# WARNING: Keep this secret! Never commit .env to git
HYPERLIQUID_PRIVATE_KEY=0x...

# Optional: Network (mainnet or testnet)
# Default: mainnet
HYPERLIQUID_NETWORK=mainnet

# =============================================================================
# API Wallet Setup (Optional)
# =============================================================================
# To use an API wallet (recommended for automated trading):
# 1. Generate a new wallet for signing (the "API wallet")
# 2. Approve it as an agent on your main account via Hyperliquid UI
# 3. Set HYPERLIQUID_PRIVATE_KEY to the API wallet's key
# 4. Set HYPERLIQUID_ACCOUNT_ADDRESS to your main account address
#
# IMPORTANT: Builder fee approval must be done with the MAIN wallet first!
# After approval, you can switch to using the API wallet for trading.
#
# HYPERLIQUID_ACCOUNT_ADDRESS=0x...

# =============================================================================
# Builder Fee Configuration
# =============================================================================
# Open Broker uses builder codes to fund development.
# Default builder: 0xbb67021fA3e62ab4DA985bb5a55c5c1884381068
#
# Custom builder address (optional):
# BUILDER_ADDRESS=0x...
#
# Builder fee in tenths of basis points (10 = 1 bps = 0.01%)
# Default: 10
# BUILDER_FEE=10

# =============================================================================
# Trading Configuration
# =============================================================================
# Default slippage for market orders in basis points
# Default: 50 (0.5%)
# SLIPPAGE_BPS=50

# Enable verbose/debug logging
# VERBOSE=1
```

### package.json

```json
{
  "name": "openbroker",
  "version": "1.0.39",
  "description": "Hyperliquid trading CLI - execute orders, manage positions, and run trading strategies",
  "type": "module",
  "bin": {
    "openbroker": "./bin/openbroker.js"
  },
  "files": [
    "bin/",
    "scripts/",
    "config/example.env",
    "README.md",
    "CHANGELOG.md",
    "SKILL.md"
  ],
  "scripts": {
    "onboard": "tsx scripts/setup/onboard.ts",
    "setup": "tsx scripts/setup/onboard.ts",
    "approve-builder": "tsx scripts/setup/approve-builder.ts",
    "account": "tsx scripts/info/account.ts",
    "positions": "tsx scripts/info/positions.ts",
    "funding": "tsx scripts/info/funding.ts",
    "markets": "tsx scripts/info/markets.ts",
    "all-markets": "tsx scripts/info/all-markets.ts",
    "search-markets": "tsx scripts/info/search-markets.ts",
    "spot": "tsx scripts/info/spot.ts",
    "market-order": "tsx scripts/operations/market-order.ts",
    "limit-order": "tsx scripts/operations/limit-order.ts",
    "trigger-order": "tsx scripts/operations/trigger-order.ts",
    "set-tpsl": "tsx scripts/operations/set-tpsl.ts",
    "cancel": "tsx scripts/operations/cancel.ts",
    "twap": "tsx scripts/operations/twap.ts",
    "scale": "tsx scripts/operations/scale.ts",
    "bracket": "tsx scripts/operations/bracket.ts",
    "chase": "tsx scripts/operations/chase.ts",
    "funding-arb": "tsx scripts/strategies/funding-arb.ts",
    "grid": "tsx scripts/strategies/grid.ts",
    "dca": "tsx scripts/strategies/dca.ts",
    "mm-spread": "tsx scripts/strategies/mm-spread.ts",
    "mm-maker": "tsx scripts/strategies/mm-maker.ts",
    "prepublishOnly": "npm run test:cli",
    "test:cli": "node --import tsx bin/cli.ts --help"
  },
  "dependencies": {
    "@nktkas/hyperliquid": "^0.30.3",
    "dotenv": "^17.2.3",
    "tsx": "^4.19.0",
    "viem": "^2.21.0"
  },
  "devDependencies": {
    "@types/node": "^22.0.0",
    "typescript": "^5.6.0"
  },
  "engines": {
    "node": ">=22.0.0"
  },
  "repository": {
    "type": "git",
    "url": "git+https://github.com/aurracloud/openbroker.git"
  },
  "homepage": "https://github.com/aurracloud/openbroker#readme",
  "bugs": {
    "url": "https://github.com/aurracloud/openbroker/issues"
  },
  "author": "aurracloud",
  "keywords": [
    "hyperliquid",
    "trading",
    "cli",
    "defi",
    "perpetuals",
    "crypto",
    "dex",
    "agent-skills",
    "ai-agents"
  ],
  "license": "MIT"
}
```

### scripts/core/client.ts

```typescript
// Hyperliquid Client for Open Broker
// Uses @nktkas/hyperliquid SDK

import { HttpTransport, InfoClient, ExchangeClient } from '@nktkas/hyperliquid';
import { privateKeyToAccount, type PrivateKeyAccount } from 'viem/accounts';
import type {
  OpenBrokerConfig,
  BuilderInfo,
  OrderResponse,
  CancelResponse,
  MetaAndAssetCtxs,
  ClearinghouseState,
  OpenOrder,
} from './types.js';
import { loadConfig, isMainnet } from './config.js';
import { roundPrice, roundSize } from './utils.js';

export class HyperliquidClient {
  private config: OpenBrokerConfig;
  private account: PrivateKeyAccount;
  private transport: HttpTransport;
  private info: InfoClient;
  private exchange: ExchangeClient;

  private meta: MetaAndAssetCtxs | null = null;
  private assetMap: Map<string, number> = new Map();
  private szDecimalsMap: Map<string, number> = new Map();
  public verbose: boolean = false;

  constructor(config?: OpenBrokerConfig) {
    this.config = config ?? loadConfig();
    this.account = privateKeyToAccount(this.config.privateKey);
    this.verbose = process.env.VERBOSE === '1' || process.env.VERBOSE === 'true';

    // Initialize SDK clients
    this.transport = new HttpTransport({ isMainnet: isMainnet() });
    this.info = new InfoClient({ transport: this.transport });
    this.exchange = new ExchangeClient({
      transport: this.transport,
      wallet: this.account,
      isMainnet: isMainnet(),
    });
  }

  private log(...args: unknown[]) {
    if (this.verbose) {
      console.log('[DEBUG]', ...args);
    }
  }

  /** The address we're trading on behalf of (may be different from wallet if using API wallet) */
  get address(): string {
    return this.config.accountAddress;
  }

  /** The address of the signing wallet (derived from private key) */
  get walletAddress(): string {
    return this.config.walletAddress;
  }

  /** Whether we're using an API wallet (signing wallet differs from trading account) */
  get isApiWallet(): boolean {
    return this.config.isApiWallet;
  }

  get builderInfo(): BuilderInfo {
    return {
      b: this.config.builderAddress.toLowerCase(),
      f: this.config.builderFee,
    };
  }

  get builderAddress(): string {
    return this.config.builderAddress;
  }

  get builderFeeBps(): number {
    return this.config.builderFee / 10; // Convert from tenths of bps to bps
  }

  /** Whether client is in read-only mode (no trading capability) */
  get isReadOnly(): boolean {
    return this.config.isReadOnly;
  }

  /** Throw error if trying to trade in read-only mode */
  private requireTrading(): void {
    if (this.config.isReadOnly) {
      throw new Error(
        'Trading not available. Run "openbroker setup" to configure your wallet.'
      );
    }
  }

  // ============ Market Data ============

  async getMetaAndAssetCtxs(): Promise<MetaAndAssetCtxs> {
    if (this.meta) return this.meta;

    this.log('Fetching metaAndAssetCtxs...');
    const response = await this.info.metaAndAssetCtxs();
    this.log('metaAndAssetCtxs response:', JSON.stringify(response, null, 2).slice(0, 500) + '...');

    this.meta = {
      meta: { universe: response[0].universe },
      assetCtxs: response[1],
    };

    // Build lookup maps
    this.meta.meta.universe.forEach((asset, index) => {
      this.assetMap.set(asset.name, index);
      this.szDecimalsMap.set(asset.name, asset.szDecimals);
    });

    return this.meta;
  }

  async getAllMids(): Promise<Record<string, string>> {
    this.log('Fetching allMids...');
    const response = await this.info.allMids();
    return response;
  }

  /**
   * Get all perpetual DEXs (including HIP-3 builder-deployed markets)
   * Returns array where index 0 is null (main dex), others are HIP-3 dexs
   */
  async getPerpDexs(): Promise<Array<{
    name: string;
    fullName: string;
    deployer: string;
  } | null>> {
    this.log('Fetching perpDexs...');
    const baseUrl = isMainnet()
      ? 'https://api.hyperliquid.xyz'
      : 'https://api.hyperliquid-testnet.xyz';

    const response = await fetch(baseUrl + '/info', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ type: 'perpDexs' }),
    });
    const data = await response.json();
    this.log('perpDexs response:', JSON.stringify(data).slice(0, 500));
    return data;
  }

  /**
   * Get all perp markets including HIP-3 dexs
   * Returns array of [meta, assetCtxs] for each dex
   */
  async getAllPerpMetas(): Promise<Array<{
    dexName: string | null;
    meta: { universe: Array<{ name: string; szDecimals: number; maxLeverage: number; onlyIsolated?: boolean }> };
    assetCtxs: Array<{
      funding: string;
      openInterest: string;
      markPx: string;
      midPx: string | null;
      oraclePx: string;
      prevDayPx: string;
      dayNtlVlm: string;
    }>;
  }>> {
    this.log('Fetching all perp markets...');
    const baseUrl = isMainnet()
      ? 'https://api.hyperliquid.xyz'
      : 'https://api.hyperliquid-testnet.xyz';

    const results: Array<{
      dexName: string | null;
      meta: { universe: Array<{ name: string; szDecimals: number; maxLeverage: number; onlyIsolated?: boolean }> };
      assetCtxs: Array<{
        funding: string;
        openInterest: string;
        markPx: string;
        midPx: string | null;
        oraclePx: string;
        prevDayPx: string;
        dayNtlVlm: string;
      }>;
    }> = [];

    // Get main dex data (no dex parameter)
    const mainResponse = await fetch(baseUrl + '/info', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ type: 'metaAndAssetCtxs' }),
    });
    const mainData = await mainResponse.json();
    this.log('Main dex data fetched');

    results.push({
      dexName: null,
      meta: { universe: mainData[0].universe },
      assetCtxs: mainData[1],
    });

    // Get HIP-3 dex names
    const dexs = await this.getPerpDexs();

    // Fetch each HIP-3 dex by name
    for (let i = 1; i < dexs.length; i++) {
      const dex = dexs[i];
      if (!dex) continue;

      try {
        const dexResponse = await fetch(baseUrl + '/info', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ type: 'metaAndAssetCtxs', dex: dex.name }),
        });
        const dexData = await dexResponse.json();

        if (dexData && dexData[0]?.universe) {
          this.log(`Fetched HIP-3 dex: ${dex.name} with ${dexData[0].universe.length} markets`);
          results.push({
            dexName: dex.name,
            meta: { universe: dexData[0].universe },
            assetCtxs: dexData[1] || [],
          });
        }
      } catch (e) {
        this.log(`Failed to fetch HIP-3 dex ${dex.name}:`, e);
      }
    }

    return results;
  }

  /**
   * Get spot market metadata
   */
  async getSpotMeta(): Promise<{
    tokens: Array<{
      name: string;
      szDecimals: number;
      weiDecimals: number;
      index: number;
      tokenId: string;
      isCanonical: boolean;
      fullName: string | null;
    }>;
    universe: Array<{
      name: string;
      tokens: [number, number];
      index: number;
      isCanonical: boolean;
    }>;
  }> {
    this.log('Fetching spotMeta...');
    const baseUrl = isMainnet()
      ? 'https://api.hyperliquid.xyz'
      : 'https://api.hyperliquid-testnet.xyz';

    const response = await fetch(baseUrl + '/info', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ type: 'spotMeta' }),
    });
    const data = await response.json();
    this.log('spotMeta response:', JSON.stringify(data).slice(0, 500));
    return data;
  }

  /**
   * Get spot metadata with asset contexts (prices, volumes)
   */
  async getSpotMetaAndAssetCtxs(): Promise<{
    meta: {
      tokens: Array<{
        name: string;
        szDecimals: number;
        weiDecimals: number;
        index: number;
        tokenId: string;
        isCanonical: boolean;
      }>;
      universe: Array<{
        name: string;
        tokens: [number, number];
        index: number;
        isCanonical: boolean;
      }>;
    };
    assetCtxs: Array<{
      dayNtlVlm: string;
      markPx: string;
      midPx: string;
      prevDayPx: string;
    }>;
  }> {
    this.log('Fetching spotMetaAndAssetCtxs...');
    const baseUrl = isMainnet()
      ? 'https://api.hyperliquid.xyz'
      : 'https://api.hyperliquid-testnet.xyz';

    const response = await fetch(baseUrl + '/info', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ type: 'spotMetaAndAssetCtxs' }),
    });
    const data = await response.json();
    this.log('spotMetaAndAssetCtxs response:', JSON.stringify(data).slice(0, 500));
    return {
      meta: data[0],
      assetCtxs: data[1],
    };
  }

  /**
   * Get user's spot token balances
   */
  async getSpotBalances(user?: string): Promise<{
    balances: Array<{
      coin: string;
      token: number;
      hold: string;
      total: string;
      entryNtl: string;
    }>;
  }> {
    this.log('Fetching spotClearinghouseState for:', user ?? this.address);
    const baseUrl = isMainnet()
      ? 'https://api.hyperliquid.xyz'
      : 'https://api.hyperliquid-testnet.xyz';

    const response = await fetch(baseUrl + '/info', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        type: 'spotClearinghouseState',
        user: user ?? this.address,
      }),
    });
    const data = await response.json();
    this.log('spotClearinghouseState response:', JSON.stringify(data).slice(0, 500));
    return data;
  }

  /**
   * Get token details by token ID
   */
  async getTokenDetails(tokenId: string): Promise<{
    name: string;
    maxSupply: string;
    totalSupply: string;
    circulatingSupply: string;
    szDecimals: number;
    weiDecimals: number;
    midPx: string;
    markPx: string;
    prevDayPx: string;
    deployer: string;
    deployTime: string;
  } | null> {
    this.log('Fetching tokenDetails for:', tokenId);
    const baseUrl = isMainnet()
      ? 'https://api.hyperliquid.xyz'
      : 'https://api.hyperliquid-testnet.xyz';

    try {
      const response = await fetch(baseUrl + '/info', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          type: 'tokenDetails',
          tokenId,
        }),
      });
      const data = await response.json();
      this.log('tokenDetails response:', JSON.stringify(data).slice(0, 500));
      return data;
    } catch {
      return null;
    }
  }

  /**
   * Get predicted funding rates across venues
   */
  async getPredictedFundings(): Promise<Array<[
    string, // coin
    Array<[string, { fundingRate: string; nextFundingTime: number }]> // venue funding rates
  ]>> {
    this.log('Fetching predictedFundings...');
    const baseUrl = isMainnet()
      ? 'https://api.hyperliquid.xyz'
      : 'https://api.hyperliquid-testnet.xyz';

    const response = await fetch(baseUrl + '/info', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ type: 'predictedFundings' }),
    });
    const data = await response.json();
    this.log('predictedFundings response length:', data?.length);
    return data;
  }

  /**
   * Get L2 order book for an asset
   * Returns best bid/ask and depth
   */
  async getL2Book(coin: string): Promise<{
    bids: Array<{ px: string; sz: string; n: number }>;
    asks: Array<{ px: string; sz: string; n: number }>;
    bestBid: number;
    bestAsk: number;
    midPrice: number;
    spread: number;
    spreadBps: number;
  }> {
    this.log('Fetching l2Book for:', coin);
    const response = await this.info.l2Book({ coin });

    const bids = response.levels[0] as Array<{ px: string; sz: string; n: number }>;
    const asks = response.levels[1] as Array<{ px: string; sz: string; n: number }>;

    const bestBid = bids.length > 0 ? parseFloat(bids[0].px) : 0;
    const bestAsk = asks.length > 0 ? parseFloat(asks[0].px) : 0;
    const midPrice = (bestBid + bestAsk) / 2;
    const spread = bestAsk - bestBid;
    const spreadBps = midPrice > 0 ? (spread / midPrice) * 10000 : 0;

    return {
      bids,
      asks,
      bestBid,
      bestAsk,
      midPrice,
      spread,
      spreadBps,
    };
  }

  getAssetIndex(coin: string): number {
    const index = this.assetMap.get(coin);
    if (index === undefined) {
      throw new Error(`Unknown asset: ${coin}. Available: ${Array.from(this.assetMap.keys()).slice(0, 10).join(', ')}...`);
    }
    return index;
  }

  getSzDecimals(coin: string): number {
    const decimals = this.szDecimalsMap.get(coin);
    if (decimals === undefined) {
      throw new Error(`Unknown asset: ${coin}`);
    }
    return decimals;
  }

  // ============ Account Info ============

  /**
   * Check if an address has sub-accounts (is a master account)
   * Sub-accounts cannot approve builder fees - only master accounts can
   */
  async getSubAccounts(user?: string): Promise<Array<{ subAccountUser: string; name: string }>> {
    this.log('Fetching subAccounts for:', user ?? this.address);
    try {
      const response = await this.info.subAccounts({ user: user ?? this.address });
      if (!response) return [];
      // Response is an array of sub-account objects
      return response.map((sub: { subAccountUser: string; name: string }) => ({
        subAccountUser: sub.subAccountUser,
        name: sub.name,
      }));
    } catch {
      return [];
    }
  }

  /**
   * Check the maximum builder fee approved for a user/builder pair
   * Returns the max fee rate as a string (e.g., "0.1%") or null if not approved
   */
  async getMaxBuilderFee(user?: string, builder?: string): Promise<string | null> {
    // IMPORTANT: Hyperliquid API requires lowercase addresses
    const targetUser = (user ?? this.address).toLowerCase();
    const targetBuilder = (builder ?? this.config.builderAddress).toLowerCase();

    this.log('Fetching maxBuilderFee for:', targetUser, 'builder:', targetBuilder);

    try {
      const baseUrl = isMainnet()
        ? 'https://api.hyperliquid.xyz'
        : 'https://api.hyperliquid-testnet.xyz';

      const response = await fetch(baseUrl + '/info', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          type: 'maxBuilderFee',
          user: targetUser,
          builder: targetBuilder,
        }),
      });
      const data = await response.json();
      this.log('maxBuilderFee response:', data);

      // API returns a number (fee in tenths of bps) or 0/null if not approved
      // e.g., 100 = 10 bps = 0.1%
      if (data !== null && data !== undefined && data !== 0) {
        // Convert from tenths of bps to percentage string
        const bps = Number(data) / 10;
        const pct = bps / 100;
        return `${pct}%`;
      }
      return null;
    } catch (error) {
      this.log('maxBuilderFee error:', error);
      return null;
    }
  }

  /**
   * Approve a builder fee for the open-broker builder
   * IMPORTANT: This must be signed by a MAIN wallet, not an API wallet or sub-account
   *
   * @param maxFeeRate - Max fee rate to approve (e.g., "0.01%" for 1 bps)
   * @param builder - Builder address (defaults to open-broker builder)
   */
  async approveBuilderFee(
    maxFeeRate: string = '0.1%',
    builder?: string
  ): Promise<{ status: 'ok' | 'err'; response?: unknown }> {
    const targetBuilder = builder ?? this.config.builderAddress;

    this.log('Approving builder fee:', maxFeeRate, 'for builder:', targetBuilder);

    // Check if using API wallet - this won't work
    if (this.isApiWallet) {
      return {
        status: 'err',
        response: 'Cannot approve builder fee with API wallet. Must use main wallet private key.',
      };
    }

    try {
      const response = await this.exchange.approveBuilderFee({
        builder: targetBuilder as `0x${string}`,
        maxFeeRate,
      });
      this.log('approveBuilderFee response:', response);
      return { status: 'ok', response };
    } catch (error) {
      this.log('approveBuilderFee error:', error);
      return {
        status: 'err',
        response: error instanceof Error ? error.message : String(error),
      };
    }
  }

  async getUserState(user?: string): Promise<ClearinghouseState> {
    this.log('Fetching clearinghouseState for:', user ?? this.address);
    const response = await this.info.clearinghouseState({ user: user ?? this.address });
    return response as ClearinghouseState;
  }

  async getOpenOrders(user?: string): Promise<OpenOrder[]> {
    this.log('Fetching openOrders for:', user ?? this.address);
    const response = await this.info.openOrders({ user: user ?? this.address });
    return response as OpenOrder[];
  }

  // ============ Trading ============

  async order(
    coin: string,
    isBuy: boolean,
    size: number,
    price: number,
    orderType: { limit: { tif: 'Gtc' | 'Ioc' | 'Alo' } },
    reduceOnly: boolean = false,
    includeBuilder: boolean = true
  ): Promise<OrderResponse> {
    this.requireTrading();
    await this.getMetaAndAssetCtxs();

    const assetIndex = this.getAssetIndex(coin);
    const szDecimals = this.getSzDecimals(coin);

    const orderWire = {
      a: assetIndex,
      b: isBuy,
      p: roundPrice(price, szDecimals),
      s: roundSize(size, szDecimals),
      r: reduceOnly,
      t: orderType,
    };

    this.log('Placing order:', JSON.stringify(orderWire, null, 2));

    const orderRequest: {
      orders: typeof orderWire[];
      grouping: 'na';
      builder?: BuilderInfo;
    } = {
      orders: [orderWire],
      grouping: 'na',
    };

    // Add builder fee if configured
    if (includeBuilder && this.config.builderAddress !== '0x0000000000000000000000000000000000000000') {
      orderRequest.builder = this.builderInfo;
      this.log('Including builder fee:', this.builderInfo);
    }

    try {
      const response = await this.exchange.order(orderRequest);
      this.log('Order response:', JSON.stringify(response, null, 2));
      return response as unknown as OrderResponse;
    } catch (error) {
      this.log('Order error:', error);
      // Return error in our format
      return {
        status: 'err',
        response: error instanceof Error ? error.message : String(error),
      };
    }
  }

  async marketOrder(
    coin: string,
    isBuy: boolean,
    size: number,
    slippageBps?: number
  ): Promise<OrderResponse> {
    await this.getMetaAndAssetCtxs();

    // Get current mid price
    const mids = await this.getAllMids();
    const midPrice = parseFloat(mids[coin]);
    if (!midPrice) {
      throw new Error(`No mid price for ${coin}. Check if the asset exists.`);
    }

    // Calculate slippage price
    const slippage = (slippageBps ?? this.config.slippageBps) / 10000;
    const limitPrice = isBuy
      ? midPrice * (1 + slippage)
      : midPrice * (1 - slippage);

    this.log(`Market order: ${coin} ${isBuy ? 'BUY' : 'SELL'} ${size} @ ${limitPrice} (mid: ${midPrice}, slippage: ${slippage * 100}%)`);

    return this.order(
      coin,
      isBuy,
      size,
      limitPrice,
      { limit: { tif: 'Ioc' } },
      false,
      true
    );
  }

  async limitOrder(
    coin: string,
    isBuy: boolean,
    size: number,
    price: number,
    tif: 'Gtc' | 'Ioc' | 'Alo' = 'Gtc',
    reduceOnly: boolean = false
  ): Promise<OrderResponse> {
    return this.order(
      coin,
      isBuy,
      size,
      price,
      { limit: { tif } },
      reduceOnly,
      true
    );
  }

  /**
   * Place a trigger order (stop loss or take profit)
   * @param coin - Asset to trade
   * @param isBuy - True for buy, false for sell
   * @param size - Order size
   * @param triggerPrice - Price at which the order triggers
   * @param limitPrice - Limit price for the order (use triggerPrice for market-like execution)
   * @param tpsl - 'tp' for take profit, 'sl' for stop loss
   * @param reduceOnly - Whether order is reduce-only (should be true for TP/SL)
   */
  async triggerOrder(
    coin: string,
    isBuy: boolean,
    size: number,
    triggerPrice: number,
    limitPrice: number,
    tpsl: 'tp' | 'sl',
    reduceOnly: boolean = true
  ): Promise<OrderResponse> {
    this.requireTrading();
    await this.getMetaAndAssetCtxs();

    const assetIndex = this.getAssetIndex(coin);
    const szDecimals = this.getSzDecimals(coin);

    // For trigger orders, we use the trigger order type
    // isMarket: false means it becomes a limit order at limitPrice when triggered
    // For stop loss, we typically want some slippage protection
    const orderWire = {
      a: assetIndex,
      b: isBuy,
      p: roundPrice(limitPrice, szDecimals),
      s: roundSize(size, szDecimals),
      r: reduceOnly,
      t: {
        trigger: {
          triggerPx: roundPrice(triggerPrice, szDecimals),
          isMarket: false,
          tpsl,
        },
      },
    };

    this.log('Placing trigger order:', JSON.stringify(orderWire, null, 2));

    const orderRequest: {
      orders: typeof orderWire[];
      grouping: 'na';
      builder?: BuilderInfo;
    } = {
      orders: [orderWire],
      grouping: 'na',
    };

    // Add builder fee if configured
    if (this.config.builderAddress !== '0x0000000000000000000000000000000000000000') {
      orderRequest.builder = this.builderInfo;
      this.log('Including builder fee:', this.builderInfo);
    }

    try {
      const response = await this.exchange.order(orderRequest);
      this.log('Trigger order response:', JSON.stringify(response, null, 2));
      return response as unknown as OrderResponse;
    } catch (error) {
      this.log('Trigger order error:', error);
      return {
        status: 'err',
        response: error instanceof Error ? error.message : String(error),
      };
    }
  }

  /**
   * Place a stop loss order
   */
  async stopLoss(
    coin: string,
    isBuy: boolean,
    size: number,
    triggerPrice: number,
    slippageBps: number = 100 // 1% slippage for SL execution
  ): Promise<OrderResponse> {
    // For stop loss, limit price should be worse than trigger to ensure fill
    // Buy SL: limit above trigger, Sell SL: limit below trigger
    const slippageMult = slippageBps / 10000;
    const limitPrice = isBuy
      ? triggerPrice * (1 + slippageMult)
      : triggerPrice * (1 - slippageMult);

    return this.triggerOrder(coin, isBuy, size, triggerPrice, limitPrice, 'sl', true);
  }

  /**
   * Place a take profit order
   */
  async takeProfit(
    coin: string,
    isBuy: boolean,
    size: number,
    triggerPrice: number
  ): Promise<OrderResponse> {
    // For take profit, we can use the same price as trigger (it's a favorable price)
    return this.triggerOrder(coin, isBuy, size, triggerPrice, triggerPrice, 'tp', true);
  }

  async cancel(coin: string, oid: number): Promise<CancelResponse> {
    this.requireTrading();
    await this.getMetaAndAssetCtxs();

    const assetIndex = this.getAssetIndex(coin);

    this.log(`Cancelling order: ${coin} (asset ${assetIndex}) oid ${oid}`);

    try {
      const response = await this.exchange.cancel({
        cancels: [{ a: assetIndex, o: oid }],
      });
      this.log('Cancel response:', JSON.stringify(response, null, 2));
      return response as unknown as CancelResponse;
    } catch (error) {
      this.log('Cancel error:', error);
      return {
        status: 'err',
        response: { type: 'cancel', data: { statuses: [error instanceof Error ? error.message : String(error)] } },
      };
    }
  }

  async cancelAll(coin?: string): Promise<CancelResponse[]> {
    const orders = await this.getOpenOrders();
    const results: CancelResponse[] = [];

    for (const order of orders) {
      if (coin && order.coin !== coin) continue;
      const result = await this.cancel(order.coin, order.oid);
      results.push(result);
    }

    return results;
  }

  // ============ Leverage ============

  async updateLeverage(
    coin: string,
    leverage: number,
    isCross: boolean = true
  ): Promise<unknown> {
    this.requireTrading();
    await this.getMetaAndAssetCtxs();

    const assetIndex = this.getAssetIndex(coin);

    this.log(`Updating leverage: ${coin} (asset ${assetIndex}) to ${leverage}x ${isCross ? 'cross' : 'isolated'}`);

    try {
      const response = await this.exchange.updateLeverage({
        asset: assetIndex,
        isCross,
        leverage,
      });
      this.log('Leverage response:', JSON.stringify(response, null, 2));
      return response;
    } catch (error) {
      this.log('Leverage error:', error);
      throw error;
    }
  }
}

// Singleton instance
let clientInstance: HyperliquidClient | null = null;

export function getClient(config?: OpenBrokerConfig): HyperliquidClient {
  if (!clientInstance) {
    clientInstance = new HyperliquidClient(config);
  }
  return clientInstance;
}

// Reset client (useful for testing)
export function resetClient(): void {
  clientInstance = null;
}
```

### scripts/core/config.ts

```typescript
// Configuration loader for Open Broker

import { config as loadDotenv } from 'dotenv';
import { resolve, join } from 'path';
import { existsSync, mkdirSync } from 'fs';
import { homedir } from 'os';
import { privateKeyToAccount } from 'viem/accounts';
import type { OpenBrokerConfig } from './types.js';

// Config locations (in order of priority)
// 1. Environment variables (always checked first by process.env)
// 2. Local .env in current working directory
// 3. Global config at ~/.openbroker/.env

export const GLOBAL_CONFIG_DIR = join(homedir(), '.openbroker');
export const GLOBAL_ENV_PATH = join(GLOBAL_CONFIG_DIR, '.env');
// Use OPENBROKER_CWD if set (from CLI wrapper), otherwise use process.cwd()
const userCwd = process.env.OPENBROKER_CWD || process.cwd();
export const LOCAL_ENV_PATH = resolve(userCwd, '.env');

// Package root (for reference, not config loading)
export const PROJECT_ROOT = resolve(import.meta.dirname, '../..');

const MAINNET_URL = 'https://api.hyperliquid.xyz';
const TESTNET_URL = 'https://api.hyperliquid-testnet.xyz';

// Open Broker builder address - receives builder fees on all trades
export const OPEN_BROKER_BUILDER_ADDRESS = '0xbb67021fA3e62ab4DA985bb5a55c5c1884381068';

// Default read-only key (for info commands that don't need authentication)
// This is a valid but essentially useless private key
const DEFAULT_READ_ONLY_KEY = '0x0000000000000000000000000000000000000000000000000000000000000001' as const;

// Track if we've shown the read-only warning
let readOnlyWarningShown = false;

/**
 * Find and load the config file from multiple locations
 * Priority: env vars > local .env > global ~/.openbroker/.env > project .env
 */
function loadEnvFile(): string | null {
  const verbose = process.env.VERBOSE === '1' || process.env.VERBOSE === 'true';
  process.env.DOTENV_CONFIG_QUIET = 'true';

  // Check locations in order of priority
  const locations = [
    { path: LOCAL_ENV_PATH, name: 'local (.env)' },
    { path: GLOBAL_ENV_PATH, name: 'global (~/.openbroker/.env)' },
  ];

  for (const { path, name } of locations) {
    if (existsSync(path)) {
      const result = loadDotenv({ path });
      if (verbose) {
        console.log(`[DEBUG] Loaded config from ${name}: ${path}`);
      }
      return path;
    }
  }

  if (verbose) {
    console.log('[DEBUG] No config file found in any location');
    console.log('[DEBUG] Run "openbroker setup" to configure');
  }

  return null;
}

// Load config on module import
const loadedConfigPath = loadEnvFile();

/**
 * Ensure the global config directory exists
 */
export function ensureConfigDir(): string {
  if (!existsSync(GLOBAL_CONFIG_DIR)) {
    mkdirSync(GLOBAL_CONFIG_DIR, { recursive: true, mode: 0o700 });
  }
  return GLOBAL_CONFIG_DIR;
}

/**
 * Get the path where config was loaded from, or where it should be saved
 */
export function getConfigPath(): string {
  return loadedConfigPath || GLOBAL_ENV_PATH;
}

export function loadConfig(): OpenBrokerConfig {
  let privateKey = process.env.HYPERLIQUID_PRIVATE_KEY;
  let isReadOnly = false;

  if (!privateKey) {
    // Use default read-only key for info commands
    privateKey = DEFAULT_READ_ONLY_KEY;
    isReadOnly = true;

    // Show warning once
    if (!readOnlyWarningShown) {
      readOnlyWarningShown = true;
      console.log('\x1b[33m⚠️  Not configured for trading. Run "openbroker setup" to enable trades.\x1b[0m\n');
    }
  }

  if (!privateKey.startsWith('0x') || privateKey.length !== 66) {
    throw new Error('HYPERLIQUID_PRIVATE_KEY must be a 64-character hex string with 0x prefix');
  }

  const network = process.env.HYPERLIQUID_NETWORK || 'mainnet';
  const baseUrl = network === 'testnet' ? TESTNET_URL : MAINNET_URL;

  // Use open-broker address by default, but allow override for custom builders
  const builderAddress = (process.env.BUILDER_ADDRESS || OPEN_BROKER_BUILDER_ADDRESS).toLowerCase();
  const builderFee = parseInt(process.env.BUILDER_FEE || '10', 10); // default 1 bps
  const slippageBps = parseInt(process.env.SLIPPAGE_BPS || '50', 10); // default 0.5%

  // Derive the wallet address from private key
  const wallet = privateKeyToAccount(privateKey as `0x${string}`);
  const walletAddress = wallet.address.toLowerCase();

  // Account address can be different if using an API wallet
  const accountAddress = process.env.HYPERLIQUID_ACCOUNT_ADDRESS?.toLowerCase();

  // Determine if this is an API wallet setup
  const isApiWallet = accountAddress !== undefined && accountAddress !== walletAddress;

  return {
    baseUrl,
    privateKey: privateKey as `0x${string}`,
    walletAddress,
    accountAddress: accountAddress || walletAddress,
    isApiWallet,
    isReadOnly,
    builderAddress,
    builderFee,
    slippageBps,
  };
}

/**
 * Check if the current config is read-only (no trading capability)
 */
export function isConfigured(): boolean {
  return !!process.env.HYPERLIQUID_PRIVATE_KEY;
}

export function getNetwork(): 'mainnet' | 'testnet' {
  const network = process.env.HYPERLIQUID_NETWORK || 'mainnet';
  return network === 'testnet' ? 'testnet' : 'mainnet';
}

export function isMainnet(): boolean {
  return getNetwork() === 'mainnet';
}
```

### scripts/core/types.ts

```typescript
// Hyperliquid API Types for Open Broker

// ============ Configuration ============

export interface OpenBrokerConfig {
  baseUrl: string;
  privateKey: `0x${string}`;
  walletAddress: string;      // Address derived from private key (the signer)
  accountAddress: string;     // Address to trade on behalf of (may differ if using API wallet)
  isApiWallet: boolean;       // True if walletAddress != accountAddress
  isReadOnly: boolean;        // True if using default key (no trading capability)
  builderAddress: string;
  builderFee: number;         // tenths of bps (10 = 1 bps)
  slippageBps: number;
}

// ============ Builder ============

export interface BuilderInfo {
  b: string; // builder address (lowercase)
  f: number; // fee in tenths of bps
}

// ============ Order Types ============

export type OrderType =
  | { limit: { tif: 'Gtc' | 'Ioc' | 'Alo' } }
  | { trigger: { triggerPx: string; isMarket: boolean; tpsl: 'tp' | 'sl' } };

export interface OrderRequest {
  coin: string;
  is_buy: boolean;
  sz: number;
  limit_px: number;
  order_type: OrderType;
  reduce_only?: boolean;
  cloid?: string;
}

export interface OrderWire {
  a: number; // asset index
  b: boolean; // is_buy
  p: string; // price
  s: string; // size
  r: boolean; // reduce_only
  t: OrderType;
  c?: string; // cloid
}

export interface OrderResponse {
  status: 'ok' | 'err';
  response?: {
    type: 'order';
    data: {
      statuses: Array<{
        resting?: { oid: number };
        filled?: { totalSz: string; avgPx: string; oid: number };
        error?: string;
        [key: string]: unknown; // Catch any other fields
      }>;
    };
  } | string; // API can return string error message
  error?: string;
}

// ============ Cancel Types ============

export interface CancelRequest {
  coin: string;
  oid: number;
}

export interface CancelResponse {
  status: 'ok' | 'err';
  response?: {
    type: 'cancel';
    data: { statuses: string[] };
  };
}

// ============ Market Data Types ============

export interface AssetMeta {
  name: string;
  szDecimals: number;
  maxLeverage: number;
  onlyIsolated: boolean;
}

export interface AssetCtx {
  funding: string;
  openInterest: string;
  prevDayPx: string;
  dayNtlVlm: string;
  premium: string;
  oraclePx: string;
  markPx: string;
  midPx?: string;
  impactPxs?: [string, string];
}

export interface Meta {
  universe: AssetMeta[];
}

export interface MetaAndAssetCtxs {
  meta: Meta;
  assetCtxs: AssetCtx[];
}

// ============ Account Types ============

export interface Position {
  coin: string;
  szi: string; // signed size (negative = short)
  entryPx: string;
  positionValue: string;
  unrealizedPnl: string;
  returnOnEquity: string;
  liquidationPx: string | null;
  leverage: {
    type: 'cross' | 'isolated';
    value: number;
    rawUsd?: string;
  };
  marginUsed: string;
  maxLeverage: number;
}

export interface AssetPosition {
  position: Position;
  type: 'oneWay';
}

export interface MarginSummary {
  accountValue: string;
  totalNtlPos: string;
  totalRawUsd: string;
  totalMarginUsed: string;
  withdrawable: string;
}

export interface ClearinghouseState {
  assetPositions: AssetPosition[];
  crossMarginSummary: MarginSummary;
  marginSummary: MarginSummary;
  crossMaintenanceMarginUsed: string;
}

// ============ Funding Types ============

export interface FundingInfo {
  coin: string;
  fundingRate: string; // hourly rate
  annualizedRate: number; // calculated
  premium: string;
  openInterest: string;
  markPx: string;
  oraclePx: string;
}

// ============ Open Orders ============

export interface OpenOrder {
  coin: string;
  oid: number;
  cloid?: string;
  side: 'B' | 'A'; // Bid or Ask
  sz: string;
  limitPx: string;
  orderType: string;
  origSz: string;
  timestamp: number;
}

// ============ API Request/Response ============

export interface InfoRequest {
  type: string;
  user?: string;
  [key: string]: unknown;
}

export interface ExchangeRequest {
  action: Record<string, unknown>;
  nonce: number;
  signature: {
    r: string;
    s: string;
    v: number;
  };
  vaultAddress?: string | null;
}
```

### scripts/core/utils.ts

```typescript
// Utility functions for Open Broker

import type { OrderType, OrderWire, OrderRequest } from './types.js';

/**
 * Round price to 5 significant figures and appropriate decimals
 * Perps: max 6 decimals, Spot: max 8 decimals
 */
export function roundPrice(price: number, szDecimals: number, isSpot: boolean = false): string {
  // Round to 5 significant figures first
  const sigFigs = parseFloat(price.toPrecision(5));
  // Then round to max decimals (6 for perps - szDecimals adjustment, 8 for spot)
  const maxDecimals = isSpot ? 8 : Math.max(0, 6 - szDecimals);
  return sigFigs.toFixed(maxDecimals);
}

/**
 * Round size to asset's szDecimals
 */
export function roundSize(size: number, szDecimals: number): string {
  return size.toFixed(szDecimals);
}

/**
 * Calculate slippage-adjusted price for market orders
 */
export function getSlippagePrice(
  midPrice: number,
  isBuy: boolean,
  slippageBps: number
): number {
  const slippageMultiplier = slippageBps / 10000;
  return isBuy
    ? midPrice * (1 + slippageMultiplier)
    : midPrice * (1 - slippageMultiplier);
}

/**
 * Convert order request to wire format
 */
export function orderToWire(
  order: OrderRequest,
  assetIndex: number,
  szDecimals: number
): OrderWire {
  const wire: OrderWire = {
    a: assetIndex,
    b: order.is_buy,
    p: roundPrice(order.limit_px, szDecimals),
    s: roundSize(order.sz, szDecimals),
    r: order.reduce_only ?? false,
    t: order.order_type,
  };

  if (order.cloid) {
    wire.c = order.cloid;
  }

  return wire;
}

/**
 * Get current timestamp in milliseconds
 */
export function getTimestampMs(): number {
  return Date.now();
}

/**
 * Format USD amount for display
 */
export function formatUsd(amount: number | string): string {
  const num = typeof amount === 'string' ? parseFloat(amount) : amount;
  return new Intl.NumberFormat('en-US', {
    style: 'currency',
    currency: 'USD',
    minimumFractionDigits: 2,
    maximumFractionDigits: 2,
  }).format(num);
}

/**
 * Format percentage for display
 */
export function formatPercent(value: number | string, decimals: number = 2): string {
  const num = typeof value === 'string' ? parseFloat(value) : value;
  return `${(num * 100).toFixed(decimals)}%`;
}

/**
 * Format funding rate (hourly to annualized)
 */
export function annualizeFundingRate(hourlyRate: number | string): number {
  const rate = typeof hourlyRate === 'string' ? parseFloat(hourlyRate) : hourlyRate;
  return rate * 8760; // 24 * 365 hours
}

/**
 * Parse CLI arguments into key-value pairs
 */
export function parseArgs(args: string[]): Record<string, string | boolean> {
  const result: Record<string, string | boolean> = {};

  for (let i = 0; i < args.length; i++) {
    const arg = args[i];
    if (arg.startsWith('--')) {
      const key = arg.slice(2);
      const nextArg = args[i + 1];

      if (nextArg && !nextArg.startsWith('--')) {
        result[key] = nextArg;
        i++;
      } else {
        result[key] = true;
      }
    }
  }

  return result;
}

/**
 * Sleep for specified milliseconds
 */
export function sleep(ms: number): Promise<void> {
  return new Promise(resolve => setTimeout(resolve, ms));
}

/**
 * Generate a random client order ID
 */
export function generateCloid(): string {
  const chars = 'abcdefghijklmnopqrstuvwxyz0123456789';
  let result = '';
  for (let i = 0; i < 16; i++) {
    result += chars.charAt(Math.floor(Math.random() * chars.length));
  }
  return result;
}

/**
 * Check if builder fee is approved and print warning if not
 * Returns true if approved, false if not
 */
export async function checkBuilderFeeApproval(
  client: { getMaxBuilderFee: () => Promise<string | null>; builderAddress: string }
): Promise<boolean> {
  const approval = await client.getMaxBuilderFee();
  if (!approval) {
    console.log('⚠️  Builder fee not approved!');
    console.log(`   Run: npx tsx scripts/setup/approve-builder.ts`);
    console.log(`   Builder: ${client.builderAddress}\n`);
    return false;
  }
  return true;
}
```

### scripts/info/account.ts

```typescript
#!/usr/bin/env npx tsx
// Get account info from Hyperliquid

import { getClient } from '../core/client.js';
import { formatUsd, formatPercent, parseArgs } from '../core/utils.js';

async function main() {
  const args = parseArgs(process.argv.slice(2));
  const client = getClient();

  console.log('Open Broker - Account Info');
  console.log('==========================\n');

  console.log('Wallet Configuration');
  console.log('--------------------');
  console.log(`Trading Account:  ${client.address}`);
  console.log(`Signing Wallet:   ${client.walletAddress}`);
  console.log(`Wallet Type:      ${client.isApiWallet ? 'API Wallet' : 'Main Wallet'}`);

  // Check builder fee approval
  const builderApproval = await client.getMaxBuilderFee();
  console.log(`Builder Address:  ${client.builderAddress}`);
  console.log(`Builder Fee:      ${client.builderFeeBps} bps`);
  if (builderApproval) {
    console.log(`Builder Approved: ✅ Yes (max: ${builderApproval})`);
  } else {
    console.log(`Builder Approved: ❌ No`);
    console.log(`\n⚠️  Run: npx tsx scripts/setup/approve-builder.ts`);
  }
  console.log('');

  try {
    const state = await client.getUserState();

    const margin = state.crossMarginSummary;
    const accountValue = parseFloat(margin.accountValue);
    const totalMarginUsed = parseFloat(margin.totalMarginUsed);
    const withdrawable = parseFloat(margin.withdrawable);
    const totalNotional = parseFloat(margin.totalNtlPos);

    console.log('Margin Summary');
    console.log('--------------');
    console.log(`Account Value:    ${formatUsd(accountValue)}`);
    console.log(`Total Notional:   ${formatUsd(totalNotional)}`);
    console.log(`Margin Used:      ${formatUsd(totalMarginUsed)}`);
    console.log(`Withdrawable:     ${formatUsd(withdrawable)}`);

    if (totalMarginUsed > 0) {
      const marginRatio = totalMarginUsed / accountValue;
      console.log(`Margin Ratio:     ${formatPercent(marginRatio)}`);
    }

    console.log('\nPositions Summary');
    console.log('-----------------');

    if (state.assetPositions.length === 0) {
      console.log('No open positions');
    } else {
      let totalPnl = 0;
      console.log('Coin     | Size       | Entry      | Mark       | PnL        | Leverage');
      console.log('---------|------------|------------|------------|------------|----------');

      for (const ap of state.assetPositions) {
        const pos = ap.position;
        const size = parseFloat(pos.szi);
        if (Math.abs(size) < 0.0001) continue;

        const entryPx = parseFloat(pos.entryPx);
        const pnl = parseFloat(pos.unrealizedPnl);
        totalPnl += pnl;

        // Get mark price from leverage calculation
        const notional = parseFloat(pos.positionValue);
        const markPx = Math.abs(notional / size);

        const side = size > 0 ? 'L' : 'S';
        const leverageStr = `${pos.leverage.value}x ${pos.leverage.type}`;

        console.log(
          `${pos.coin.padEnd(8)} | ${side} ${Math.abs(size).toFixed(4).padStart(8)} | ` +
          `${formatUsd(entryPx).padStart(10)} | ${formatUsd(markPx).padStart(10)} | ` +
          `${formatUsd(pnl).padStart(10)} | ${leverageStr}`
        );
      }

      console.log('---------|------------|------------|------------|------------|----------');
      console.log(`Total Unrealized PnL: ${formatUsd(totalPnl)}`);
    }

    // Show open orders if requested
    if (args.orders) {
      console.log('\nOpen Orders');
      console.log('-----------');

      const orders = await client.getOpenOrders();
      if (orders.length === 0) {
        console.log('No open orders');
      } else {
        console.log('Coin     | Side | Size       | Price      | Type');
        console.log('---------|------|------------|------------|------');
        for (const order of orders) {
          const side = order.side === 'B' ? 'BUY ' : 'SELL';
          console.log(
            `${order.coin.padEnd(8)} | ${side} | ${parseFloat(order.sz).toFixed(4).padStart(10)} | ` +
            `${formatUsd(parseFloat(order.limitPx)).padStart(10)} | ${order.orderType}`
          );
        }
      }
    }

  } catch (error) {
    console.error('Error fetching account info:', error);
    process.exit(1);
  }
}

main();
```

### scripts/info/all-markets.ts

```typescript
#!/usr/bin/env tsx
// All Markets - View all available markets across perps, spot, and HIP-3 dexs

import { getClient } from '../core/client.js';

interface Args {
  type?: 'perp' | 'spot' | 'hip3' | 'all';
  top?: number;
  verbose?: boolean;
}

function parseArgs(): Args {
  const args: Args = { type: 'all' };

  for (let i = 2; i < process.argv.length; i++) {
    const arg = process.argv[i];
    if (arg === '--type' && process.argv[i + 1]) {
      const val = process.argv[++i].toLowerCase();
      if (['perp', 'spot', 'hip3', 'all'].includes(val)) {
        args.type = val as Args['type'];
      }
    } else if (arg === '--top' && process.argv[i + 1]) {
      args.top = parseInt(process.argv[++i], 10);
    } else if (arg === '--verbose') {
      args.verbose = true;
    } else if (arg === '--help' || arg === '-h') {
      console.log(`
All Markets - View all available markets on Hyperliquid

Usage: npx tsx scripts/info/all-markets.ts [options]

Options:
  --type <type>    Market type: perp, spot, hip3, or all (default: all)
  --top <n>        Show only top N markets by volume
  --verbose        Show detailed output
  --help           Show this help

Examples:
  npx tsx scripts/info/all-markets.ts                 # Show all markets
  npx tsx scripts/info/all-markets.ts --type perp    # Show only main perps
  npx tsx scripts/info/all-markets.ts --type hip3    # Show only HIP-3 perps
  npx tsx scripts/info/all-markets.ts --type spot    # Show only spot markets
  npx tsx scripts/info/all-markets.ts --top 20       # Show top 20 by volume
`);
      process.exit(0);
    }
  }

  return args;
}

function formatVolume(vol: number): string {
  if (vol >= 1_000_000_000) return `$${(vol / 1_000_000_000).toFixed(2)}B`;
  if (vol >= 1_000_000) return `$${(vol / 1_000_000).toFixed(2)}M`;
  if (vol >= 1_000) return `$${(vol / 1_000).toFixed(2)}K`;
  return `$${vol.toFixed(2)}`;
}

function formatPrice(price: string | number): string {
  const p = typeof price === 'string' ? parseFloat(price) : price;
  if (p >= 1000) return p.toFixed(2);
  if (p >= 1) return p.toFixed(4);
  if (p >= 0.01) return p.toFixed(6);
  return p.toFixed(8);
}

function formatFunding(rate: string): string {
  const r = parseFloat(rate);
  const annualized = r * 24 * 365 * 100;
  const sign = annualized >= 0 ? '+' : '';
  return `${sign}${annualized.toFixed(2)}%`;
}

async function main() {
  const args = parseArgs();
  const client = getClient();
  client.verbose = args.verbose ?? false;

  console.log('Fetching market data...\n');

  const allMarkets: Array<{
    type: 'perp' | 'spot' | 'hip3';
    provider: string;
    coin: string;
    price: string;
    volume24h: number;
    funding?: string;
    maxLeverage?: number;
  }> = [];

  // Fetch main perps
  if (args.type === 'all' || args.type === 'perp') {
    const meta = await client.getMetaAndAssetCtxs();
    for (let i = 0; i < meta.meta.universe.length; i++) {
      const asset = meta.meta.universe[i];
      const ctx = meta.assetCtxs[i];
      allMarkets.push({
        type: 'perp',
        provider: 'Hyperliquid',
        coin: asset.name,
        price: ctx.markPx,
        volume24h: parseFloat(ctx.dayNtlVlm),
        funding: ctx.funding,
        maxLeverage: asset.maxLeverage,
      });
    }
  }

  // Fetch HIP-3 perps
  if (args.type === 'all' || args.type === 'hip3') {
    try {
      const allPerpMetas = await client.getAllPerpMetas();
      // Skip index 0 (main dex), process HIP-3 dexs
      for (let dexIdx = 1; dexIdx < allPerpMetas.length; dexIdx++) {
        const dexData = allPerpMetas[dexIdx];
        if (!dexData || !dexData.meta?.universe) continue;

        for (let i = 0; i < dexData.meta.universe.length; i++) {
          const asset = dexData.meta.universe[i];
          const ctx = dexData.assetCtxs[i];
          if (!asset || !ctx) continue;

          allMarkets.push({
            type: 'hip3',
            provider: dexData.dexName || `HIP-3 DEX ${dexIdx}`,
            coin: asset.name,
            price: ctx.markPx,
            volume24h: parseFloat(ctx.dayNtlVlm || '0'),
            funding: ctx.funding,
            maxLeverage: asset.maxLeverage,
          });
        }
      }
    } catch (e) {
      console.error('Failed to fetch HIP-3 markets:', e);
    }
  }

  // Fetch spot markets
  if (args.type === 'all' || args.type === 'spot') {
    try {
      const spotData = await client.getSpotMetaAndAssetCtxs();
      for (let i = 0; i < spotData.meta.universe.length; i++) {
        const pair = spotData.meta.universe[i];
        const ctx = spotData.assetCtxs[i];
        if (!pair || !ctx) continue;

        allMarkets.push({
          type: 'spot',
          provider: 'Spot',
          coin: pair.name,
          price: ctx.markPx,
          volume24h: parseFloat(ctx.dayNtlVlm || '0'),
        });
      }
    } catch (e) {
      console.error('Failed to fetch spot markets:', e);
    }
  }

  // Sort by volume
  allMarkets.sort((a, b) => b.volume24h - a.volume24h);

  // Apply top filter
  const markets = args.top ? allMarkets.slice(0, args.top) : allMarkets;

  // Group by type for display
  const perps = markets.filter((m) => m.type === 'perp');
  const hip3 = markets.filter((m) => m.type === 'hip3');
  const spots = markets.filter((m) => m.type === 'spot');

  // Print summary
  console.log('=== Market Summary ===\n');
  console.log(`Total Markets: ${allMarkets.length}`);
  console.log(`  - Main Perps: ${perps.length}`);
  console.log(`  - HIP-3 Perps: ${hip3.length}`);
  console.log(`  - Spot Markets: ${spots.length}`);
  console.log();

  // Print perps
  if (perps.length > 0) {
    console.log('=== Main Perpetuals ===\n');
    console.log('Coin           Price            24h Volume    Funding (Ann.)  Leverage');
    console.log('-'.repeat(75));
    for (const m of perps) {
      console.log(
        `${m.coin.padEnd(14)} ${formatPrice(m.price).padStart(16)} ${formatVolume(m.volume24h).padStart(13)} ${(m.funding ? formatFunding(m.funding) : '-').padStart(14)} ${(m.maxLeverage ? `${m.maxLeverage}x` : '-').padStart(9)}`
      );
    }
    console.log();
  }

  // Print HIP-3 markets
  if (hip3.length > 0) {
    console.log('=== HIP-3 Perpetuals ===\n');
    console.log('Coin           Provider         Price            24h Volume    Funding (Ann.)');
    console.log('-'.repeat(80));
    for (const m of hip3) {
      console.log(
        `${m.coin.padEnd(14)} ${m.provider.padEnd(16)} ${formatPrice(m.price).padStart(16)} ${formatVolume(m.volume24h).padStart(13)} ${(m.funding ? formatFunding(m.funding) : '-').padStart(14)}`
      );
    }
    console.log();
  }

  // Print spot markets
  if (spots.length > 0) {
    console.log('=== Spot Markets ===\n');
    console.log('Pair           Price            24h Volume');
    console.log('-'.repeat(50));
    for (const m of spots) {
      console.log(
        `${m.coin.padEnd(14)} ${formatPrice(m.price).padStart(16)} ${formatVolume(m.volume24h).padStart(13)}`
      );
    }
    console.log();
  }
}

main().catch((e) => {
  console.error('Error:', e.message);
  process.exit(1);
});
```

### scripts/info/funding.ts

```typescript
#!/usr/bin/env npx tsx
// Get funding rates from Hyperliquid

import { getClient } from '../core/client.js';
import { formatPercent, annualizeFundingRate, parseArgs } from '../core/utils.js';

interface FundingDisplay {
  coin: string;
  hourlyRate: number;
  annualizedRate: number;
  premium: number;
  openInterest: number;
  markPx: number;
}

async function main() {
  const args = parseArgs(process.argv.slice(2));
  const topN = parseInt(args.top as string) || 20;
  const filterCoin = args.coin as string | undefined;
  const sortBy = (args.sort as string) || 'annualized'; // annualized, hourly, oi
  const showAll = args.all as boolean;

  console.log('Open Broker - Funding Rates');
  console.log('===========================\n');

  const client = getClient();

  try {
    const meta = await client.getMetaAndAssetCtxs();

    const fundingData: FundingDisplay[] = [];

    for (let i = 0; i < meta.meta.universe.length; i++) {
      const asset = meta.meta.universe[i];
      const ctx = meta.assetCtxs[i];

      if (filterCoin && asset.name !== filterCoin) continue;

      const hourlyRate = parseFloat(ctx.funding);
      const annualizedRate = annualizeFundingRate(hourlyRate);
      const premium = parseFloat(ctx.premium);
      const openInterest = parseFloat(ctx.openInterest);
      const markPx = parseFloat(ctx.markPx);

      // Skip if OI is very low (unless showing all)
      if (!showAll && openInterest < 10000) continue;

      fundingData.push({
        coin: asset.name,
        hourlyRate,
        annualizedRate,
        premium,
        openInterest,
        markPx,
      });
    }

    // Sort
    if (sortBy === 'hourly' || sortBy === 'annualized') {
      fundingData.sort((a, b) => Math.abs(b.annualizedRate) - Math.abs(a.annualizedRate));
    } else if (sortBy === 'oi') {
      fundingData.sort((a, b) => b.openInterest - a.openInterest);
    }

    // Limit
    const displayData = filterCoin ? fundingData : fundingData.slice(0, topN);

    if (displayData.length === 0) {
      console.log(filterCoin ? `No data for ${filterCoin}` : 'No funding data available');
      return;
    }

    // Table header
    console.log('Coin     | Hourly Rate | Annualized |   Premium   | Open Interest |    Mark');
    console.log('---------|-------------|------------|-------------|---------------|----------');

    for (const data of displayData) {
      const hourlyStr = formatRate(data.hourlyRate * 100, 6);
      const annualStr = formatRate(data.annualizedRate * 100, 2);
      const premiumStr = formatRate(data.premium * 100, 4);
      const oiStr = formatOI(data.openInterest);
      const markStr = formatMark(data.markPx);

      console.log(
        `${data.coin.padEnd(8)} | ${hourlyStr.padStart(11)} | ${annualStr.padStart(10)} | ` +
        `${premiumStr.padStart(11)} | ${oiStr.padStart(13)} | ${markStr.padStart(8)}`
      );
    }

    // Legend
    console.log('\nLegend:');
    console.log('  Hourly Rate:  Funding rate per hour');
    console.log('  Annualized:   Hourly × 8760 hours');
    console.log('  Premium:      (Mark - Oracle) / Oracle');
    console.log('  OI:           Open Interest in contracts');

    // Highlight high funding opportunities
    const highFunding = fundingData.filter(d => Math.abs(d.annualizedRate) > 0.25);
    if (highFunding.length > 0 && !filterCoin) {
      console.log('\n💰 High Funding Opportunities (>25% annualized):');
      for (const data of highFunding.slice(0, 5)) {
        const direction = data.annualizedRate > 0 ? 'SHORT pays LONG' : 'LONG pays SHORT';
        console.log(
          `  ${data.coin}: ${formatRate(data.annualizedRate * 100, 1)}% - ${direction}`
        );
      }
    }

  } catch (error) {
    console.error('Error fetching funding rates:', error);
    process.exit(1);
  }
}

function formatRate(rate: number, decimals: number): string {
  const sign = rate >= 0 ? '+' : '';
  return `${sign}${rate.toFixed(decimals)}%`;
}

function formatOI(oi: number): string {
  if (oi >= 1_000_000) return `${(oi / 1_000_000).toFixed(2)}M`;
  if (oi >= 1_000) return `${(oi / 1_000).toFixed(1)}K`;
  return oi.toFixed(0);
}

function formatMark(price: number): string {
  if (price >= 10000) return `$${(price / 1000).toFixed(1)}K`;
  if (price >= 100) return `$${price.toFixed(0)}`;
  if (price >= 1) return `$${price.toFixed(2)}`;
  return `$${price.toFixed(4)}`;
}

main();
```

### scripts/info/markets.ts

```typescript
#!/usr/bin/env npx tsx
// Get market info from Hyperliquid

import { getClient } from '../core/client.js';
import { formatUsd, parseArgs } from '../core/utils.js';

interface MarketDisplay {
  coin: string;
  markPx: number;
  oraclePx: number;
  prevDayPx: number;
  change24h: number;
  volume24h: number;
  openInterest: number;
  maxLeverage: number;
  szDecimals: number;
}

async function main() {
  const args = parseArgs(process.argv.slice(2));
  const filterCoin = args.coin as string | undefined;
  const topN = parseInt(args.top as string) || 30;
  const sortBy = (args.sort as string) || 'volume'; // volume, oi, change

  console.log('Open Broker - Markets');
  console.log('=====================\n');

  const client = getClient();

  try {
    const meta = await client.getMetaAndAssetCtxs();

    const markets: MarketDisplay[] = [];

    for (let i = 0; i < meta.meta.universe.length; i++) {
      const asset = meta.meta.universe[i];
      const ctx = meta.assetCtxs[i];

      if (filterCoin && asset.name !== filterCoin) continue;

      const markPx = parseFloat(ctx.markPx);
      const oraclePx = parseFloat(ctx.oraclePx);
      const prevDayPx = parseFloat(ctx.prevDayPx);
      const volume24h = parseFloat(ctx.dayNtlVlm);
      const openInterest = parseFloat(ctx.openInterest);

      const change24h = prevDayPx > 0 ? (markPx - prevDayPx) / prevDayPx : 0;

      markets.push({
        coin: asset.name,
        markPx,
        oraclePx,
        prevDayPx,
        change24h,
        volume24h,
        openInterest,
        maxLeverage: asset.maxLeverage,
        szDecimals: asset.szDecimals,
      });
    }

    // Sort
    if (sortBy === 'volume') {
      markets.sort((a, b) => b.volume24h - a.volume24h);
    } else if (sortBy === 'oi') {
      markets.sort((a, b) => b.openInterest - a.openInterest);
    } else if (sortBy === 'change') {
      markets.sort((a, b) => Math.abs(b.change24h) - Math.abs(a.change24h));
    }

    // Limit
    const displayData = filterCoin ? markets : markets.slice(0, topN);

    if (displayData.length === 0) {
      console.log(filterCoin ? `No data for ${filterCoin}` : 'No market data available');
      return;
    }

    if (filterCoin && displayData.length === 1) {
      // Detailed view for single coin
      const m = displayData[0];
      console.log(`${m.coin}`);
      console.log('─'.repeat(40));
      console.log(`Mark Price:     ${formatUsd(m.markPx)}`);
      console.log(`Oracle Price:   ${formatUsd(m.oraclePx)}`);
      console.log(`24h Change:     ${formatChange(m.change24h)}`);
      console.log(`24h Volume:     ${formatVolume(m.volume24h)}`);
      console.log(`Open Interest:  ${formatVolume(m.openInterest * m.markPx)} (${formatOI(m.openInterest)} contracts)`);
      console.log(`Max Leverage:   ${m.maxLeverage}x`);
      console.log(`Size Decimals:  ${m.szDecimals}`);
      console.log(`Min Size:       ${(10 ** -m.szDecimals).toFixed(m.szDecimals)}`);
      return;
    }

    // Table view
    console.log('Coin     |     Mark     |   24h Chg  |   24h Volume  |      OI       | Lev');
    console.log('---------|--------------|------------|---------------|---------------|-----');

    for (const m of displayData) {
      console.log(
        `${m.coin.padEnd(8)} | ${formatUsd(m.markPx).padStart(12)} | ` +
        `${formatChange(m.change24h).padStart(10)} | ` +
        `${formatVolume(m.volume24h).padStart(13)} | ` +
        `${formatVolume(m.openInterest * m.markPx).padStart(13)} | ` +
        `${m.maxLeverage}x`
      );
    }

    // Top movers
    if (!filterCoin) {
      const gainers = [...markets].sort((a, b) => b.change24h - a.change24h).slice(0, 3);
      const losers = [...markets].sort((a, b) => a.change24h - b.change24h).slice(0, 3);

      console.log('\n📈 Top Gainers:');
      for (const m of gainers) {
        if (m.change24h <= 0) break;
        console.log(`  ${m.coin}: ${formatChange(m.change24h)}`);
      }

      console.log('\n📉 Top Losers:');
      for (const m of losers) {
        if (m.change24h >= 0) break;
        console.log(`  ${m.coin}: ${formatChange(m.change24h)}`);
      }
    }

  } catch (error) {
    console.error('Error fetching market data:', error);
    process.exit(1);
  }
}

function formatChange(change: number): string {
  const sign = change >= 0 ? '+' : '';
  return `${sign}${(change * 100).toFixed(2)}%`;
}

function formatVolume(volume: number): string {
  if (volume >= 1_000_000_000) return `$${(volume / 1_000_000_000).toFixed(2)}B`;
  if (volume >= 1_000_000) return `$${(volume / 1_000_000).toFixed(2)}M`;
  if (volume >= 1_000) return `$${(volume / 1_000).toFixed(1)}K`;
  return `$${volume.toFixed(0)}`;
}

function formatOI(oi: number): string {
  if (oi >= 1_000_000) return `${(oi / 1_000_000).toFixed(2)}M`;
  if (oi >= 1_000) return `${(oi / 1_000).toFixed(1)}K`;
  return oi.toFixed(0);
}

main();
```

### scripts/info/positions.ts

```typescript
#!/usr/bin/env npx tsx
// Get detailed position info from Hyperliquid

import { getClient } from '../core/client.js';
import { formatUsd, formatPercent, parseArgs } from '../core/utils.js';

async function main() {
  const args = parseArgs(process.argv.slice(2));
  const filterCoin = args.coin as string | undefined;
  const client = getClient();

  console.log('Open Broker - Positions');
  console.log('=======================\n');

  try {
    const state = await client.getUserState();
    const mids = await client.getAllMids();

    const positions = state.assetPositions.filter(ap => {
      const size = parseFloat(ap.position.szi);
      if (Math.abs(size) < 0.0001) return false;
      if (filterCoin && ap.position.coin !== filterCoin) return false;
      return true;
    });

    if (positions.length === 0) {
      console.log(filterCoin ? `No position in ${filterCoin}` : 'No open positions');
      return;
    }

    for (const ap of positions) {
      const pos = ap.position;
      const size = parseFloat(pos.szi);
      const entryPx = parseFloat(pos.entryPx);
      const notional = parseFloat(pos.positionValue);
      const pnl = parseFloat(pos.unrealizedPnl);
      const marginUsed = parseFloat(pos.marginUsed);
      const roe = parseFloat(pos.returnOnEquity);

      const markPx = parseFloat(mids[pos.coin] || '0');
      const side = size > 0 ? 'LONG' : 'SHORT';
      const sideEmoji = size > 0 ? '+' : '-';

      console.log(`${pos.coin} - ${side}`);
      console.log('─'.repeat(40));
      console.log(`Size:           ${sideEmoji}${Math.abs(size).toFixed(6)}`);
      console.log(`Entry Price:    ${formatUsd(entryPx)}`);
      console.log(`Mark Price:     ${formatUsd(markPx)}`);
      console.log(`Notional:       ${formatUsd(Math.abs(notional))}`);
      console.log(`Unrealized PnL: ${formatUsd(pnl)} (${formatPercent(roe)})`);
      console.log(`Margin Used:    ${formatUsd(marginUsed)}`);
      console.log(`Leverage:       ${pos.leverage.value}x (${pos.leverage.type})`);

      if (pos.liquidationPx) {
        const liqPx = parseFloat(pos.liquidationPx);
        const liqDistance = Math.abs((markPx - liqPx) / markPx);
        console.log(`Liquidation:    ${formatUsd(liqPx)} (${formatPercent(liqDistance)} away)`);
      }

      console.log(`Max Leverage:   ${pos.maxLeverage}x`);
      console.log('');
    }

    // Summary
    if (positions.length > 1) {
      const totalPnl = positions.reduce(
        (sum, ap) => sum + parseFloat(ap.position.unrealizedPnl),
        0
      );
      const totalNotional = positions.reduce(
        (sum, ap) => sum + Math.abs(parseFloat(ap.position.positionValue)),
        0
      );

      console.log('Summary');
      console.log('─'.repeat(40));
      console.log(`Total Positions: ${positions.length}`);
      console.log(`Total Notional:  ${formatUsd(totalNotional)}`);
      console.log(`Total PnL:       ${formatUsd(totalPnl)}`);
    }

  } catch (error) {
    console.error('Error fetching positions:', error);
    process.exit(1);
  }
}

main();
```

### scripts/info/search-markets.ts

```typescript
#!/usr/bin/env tsx
// Search Markets - Find specific assets across all providers (perps, HIP-3, spot)

import { getClient } from '../core/client.js';

interface Args {
  query: string;
  type?: 'perp' | 'spot' | 'hip3' | 'all';
  verbose?: boolean;
}

function parseArgs(): Args {
  const args: Args = { query: '', type: 'all' };

  for (let i = 2; i < process.argv.length; i++) {
    const arg = process.argv[i];
    if (arg === '--query' && process.argv[i + 1]) {
      args.query = process.argv[++i];
    } else if (arg === '--type' && process.argv[i + 1]) {
      const val = process.argv[++i].toLowerCase();
      if (['perp', 'spot', 'hip3', 'all'].includes(val)) {
        args.type = val as Args['type'];
      }
    } else if (arg === '--verbose') {
      args.verbose = true;
    } else if (arg === '--help' || arg === '-h') {
      console.log(`
Search Markets - Find assets across all Hyperliquid markets

Usage: npx tsx scripts/info/search-markets.ts --query <search> [options]

Options:
  --query <search>  Search term (required) - matches coin name
  --type <type>     Filter by market type: perp, spot, hip3, or all (default: all)
  --verbose         Show detailed output
  --help            Show this help

Examples:
  npx tsx scripts/info/search-markets.ts --query GOLD       # Find all GOLD markets
  npx tsx scripts/info/search-markets.ts --query BTC        # Find all BTC markets
  npx tsx scripts/info/search-markets.ts --query ETH --type perp  # ETH perps only
  npx tsx scripts/info/search-markets.ts --query PURR --type spot # PURR spot only
`);
      process.exit(0);
    } else if (!args.query && !arg.startsWith('-')) {
      // Allow query as positional arg
      args.query = arg;
    }
  }

  if (!args.query) {
    console.error('Error: --query is required');
    console.log('Usage: npx tsx scripts/info/search-markets.ts --query <search>');
    process.exit(1);
  }

  return args;
}

function formatVolume(vol: number): string {
  if (vol >= 1_000_000_000) return `$${(vol / 1_000_000_000).toFixed(2)}B`;
  if (vol >= 1_000_000) return `$${(vol / 1_000_000).toFixed(2)}M`;
  if (vol >= 1_000) return `$${(vol / 1_000).toFixed(2)}K`;
  return `$${vol.toFixed(2)}`;
}

function formatPrice(price: string | number): string {
  const p = typeof price === 'string' ? parseFloat(price) : price;
  if (p >= 1000) return p.toFixed(2);
  if (p >= 1) return p.toFixed(4);
  if (p >= 0.01) return p.toFixed(6);
  return p.toFixed(8);
}

function formatFunding(rate: string): string {
  const r = parseFloat(rate);
  const annualized = r * 24 * 365 * 100;
  const sign = annualized >= 0 ? '+' : '';
  return `${sign}${annualized.toFixed(2)}%`;
}

async function main() {
  const args = parseArgs();
  const client = getClient();
  client.verbose = args.verbose ?? false;

  const query = args.query.toUpperCase();
  console.log(`Searching for "${query}" across all markets...\n`);

  const results: Array<{
    type: 'perp' | 'spot' | 'hip3';
    provider: string;
    coin: string;
    price: string;
    volume24h: number;
    funding?: string;
    maxLeverage?: number;
    openInterest?: string;
  }> = [];

  // Search main perps
  if (args.type === 'all' || args.type === 'perp') {
    const meta = await client.getMetaAndAssetCtxs();
    for (let i = 0; i < meta.meta.universe.length; i++) {
      const asset = meta.meta.universe[i];
      const ctx = meta.assetCtxs[i];

      if (asset.name.toUpperCase().includes(query)) {
        results.push({
          type: 'perp',
          provider: 'Hyperliquid',
          coin: asset.name,
          price: ctx.markPx,
          volume24h: parseFloat(ctx.dayNtlVlm),
          funding: ctx.funding,
          maxLeverage: asset.maxLeverage,
          openInterest: ctx.openInterest,
        });
      }
    }
  }

  // Search HIP-3 perps
  if (args.type === 'all' || args.type === 'hip3') {
    try {
      const allPerpMetas = await client.getAllPerpMetas();
      // Skip index 0 (main dex), process HIP-3 dexs
      for (let dexIdx = 1; dexIdx < allPerpMetas.length; dexIdx++) {
        const dexData = allPerpMetas[dexIdx];
        if (!dexData || !dexData.meta?.universe) continue;

        for (let i = 0; i < dexData.meta.universe.length; i++) {
          const asset = dexData.meta.universe[i];
          const ctx = dexData.assetCtxs[i];
          if (!asset || !ctx) continue;

          if (asset.name.toUpperCase().includes(query)) {
            results.push({
              type: 'hip3',
              provider: dexData.dexName || `HIP-3 DEX ${dexIdx}`,
              coin: asset.name,
              price: ctx.markPx,
              volume24h: parseFloat(ctx.dayNtlVlm || '0'),
              funding: ctx.funding,
              maxLeverage: asset.maxLeverage,
              openInterest: ctx.openInterest,
            });
          }
        }
      }
    } catch (e) {
      if (args.verbose) console.error('Failed to fetch HIP-3 markets:', e);
    }
  }

  // Search spot markets
  if (args.type === 'all' || args.type === 'spot') {
    try {
      const spotData = await client.getSpotMetaAndAssetCtxs();
      for (let i = 0; i < spotData.meta.universe.length; i++) {
        const pair = spotData.meta.universe[i];
        const ctx = spotData.assetCtxs[i];
        if (!pair || !ctx) continue;

        if (pair.name.toUpperCase().includes(query)) {
          results.push({
            type: 'spot',
            provider: 'Spot',
            coin: pair.name,
            price: ctx.markPx,
            volume24h: parseFloat(ctx.dayNtlVlm || '0'),
          });
        }
      }
    } catch (e) {
      if (args.verbose) console.error('Failed to fetch spot markets:', e);
    }
  }

  // Sort by volume
  results.sort((a, b) => b.volume24h - a.volume24h);

  if (results.length === 0) {
    console.log(`No markets found matching "${query}"`);
    return;
  }

  console.log(`Found ${results.length} market(s) matching "${query}":\n`);
  console.log('Type     Provider         Coin           Price            24h Volume    Funding (Ann.)  OI');
  console.log('-'.repeat(100));

  for (const m of results) {
    const typeStr = m.type === 'hip3' ? 'HIP-3' : m.type.charAt(0).toUpperCase() + m.type.slice(1);
    const oi = m.openInterest ? formatVolume(parseFloat(m.openInterest)) : '-';
    console.log(
      `${typeStr.padEnd(8)} ${m.provider.padEnd(16)} ${m.coin.padEnd(14)} ${formatPrice(m.price).padStart(16)} ${formatVolume(m.volume24h).padStart(13)} ${(m.funding ? formatFunding(m.funding) : '-').padStart(14)} ${oi.padStart(10)}`
    );
  }

  // Show comparison if same asset on multiple providers
  const coinGroups = new Map<string, typeof results>();
  for (const r of results) {
    // Extract base asset name (strip /USDC, -PERP, etc.)
    const baseCoin = r.coin.replace(/[-\/].*/, '').toUpperCase();
    if (!coinGroups.has(baseCoin)) {
      coinGroups.set(baseCoin, []);
    }
    coinGroups.get(baseCoin)!.push(r);
  }

  // Show funding comparison for assets with multiple providers
  for (const [coin, markets] of coinGroups) {
    const perpsWithFunding = markets.filter((m) => m.funding && m.type !== 'spot');
    if (perpsWithFunding.length > 1) {
      console.log(`\n=== ${coin} Funding Comparison ===\n`);
      console.log('Provider         Coin           Funding (Ann.)    Price');
      console.log('-'.repeat(65));
      for (const m of perpsWithFunding.sort((a, b) => parseFloat(b.funding!) - parseFloat(a.funding!))) {
        console.log(
          `${m.provider.padEnd(16)} ${m.coin.padEnd(14)} ${formatFunding(m.funding!).padStart(14)}    ${formatPrice(m.price)}`
        );
      }
    }
  }
}

main().catch((e) => {
  console.error('Error:', e.message);
  process.exit(1);
});
```

### scripts/info/spot.ts

```typescript
#!/usr/bin/env tsx
// Spot Markets - View spot markets and balances

import { getClient } from '../core/client.js';

interface Args {
  coin?: string;
  balances?: boolean;
  top?: number;
  verbose?: boolean;
}

function parseArgs(): Args {
  const args: Args = {};

  for (let i = 2; i < process.argv.length; i++) {
    const arg = process.argv[i];
    if (arg === '--coin' && process.argv[i + 1]) {
      args.coin = process.argv[++i].toUpperCase();
    } else if (arg === '--balances') {
      args.balances = true;
    } else if (arg === '--top' && process.argv[i + 1]) {
      args.top = parseInt(process.argv[++i], 10);
    } else if (arg === '--verbose') {
      args.verbose = true;
    } else if (arg === '--help' || arg === '-h') {
      console.log(`
Spot Markets - View Hyperliquid spot markets and balances

Usage: npx tsx scripts/info/spot.ts [options]

Options:
  --coin <symbol>  Filter by coin symbol
  --balances       Show your spot token balances
  --top <n>        Show only top N markets by volume
  --verbose        Show detailed output
  --help           Show this help

Examples:
  npx tsx scripts/info/spot.ts                  # Show all spot markets
  npx tsx scripts/info/spot.ts --coin PURR     # Show PURR market info
  npx tsx scripts/info/spot.ts --balances      # Show your spot balances
  npx tsx scripts/info/spot.ts --top 20        # Show top 20 by volume
`);
      process.exit(0);
    }
  }

  return args;
}

function formatVolume(vol: number): string {
  if (vol >= 1_000_000_000) return `$${(vol / 1_000_000_000).toFixed(2)}B`;
  if (vol >= 1_000_000) return `$${(vol / 1_000_000).toFixed(2)}M`;
  if (vol >= 1_000) return `$${(vol / 1_000).toFixed(2)}K`;
  return `$${vol.toFixed(2)}`;
}

function formatPrice(price: string | number): string {
  const p = typeof price === 'string' ? parseFloat(price) : price;
  if (p >= 1000) return p.toFixed(2);
  if (p >= 1) return p.toFixed(4);
  if (p >= 0.01) return p.toFixed(6);
  return p.toFixed(8);
}

function formatChange(current: string, prev: string): string {
  const c = parseFloat(current);
  const p = parseFloat(prev);
  if (p === 0) return '-';
  const change = ((c - p) / p) * 100;
  const sign = change >= 0 ? '+' : '';
  return `${sign}${change.toFixed(2)}%`;
}

async function main() {
  const args = parseArgs();
  const client = getClient();
  client.verbose = args.verbose ?? false;

  // Show balances
  if (args.balances) {
    console.log(`Fetching spot balances for ${client.address}...\n`);

    const balances = await client.getSpotBalances();

    if (!balances.balances || balances.balances.length === 0) {
      console.log('No spot token balances found.');
      return;
    }

    console.log('=== Spot Balances ===\n');
    console.log('Token          Total              Hold               Entry Value');
    console.log('-'.repeat(70));

    for (const b of balances.balances) {
      const total = parseFloat(b.total);
      const hold = parseFloat(b.hold);
      const entry = parseFloat(b.entryNtl);
      if (total === 0) continue;

      console.log(
        `${b.coin.padEnd(14)} ${total.toFixed(6).padStart(18)} ${hold.toFixed(6).padStart(18)} ${formatVolume(entry).padStart(15)}`
      );
    }
    return;
  }

  // Show markets
  console.log('Fetching spot market data...\n');

  const spotData = await client.getSpotMetaAndAssetCtxs();

  interface SpotMarket {
    name: string;
    index: number;
    price: string;
    volume24h: number;
    change24h: string;
    tokens: [number, number];
  }

  const markets: SpotMarket[] = [];

  for (let i = 0; i < spotData.meta.universe.length; i++) {
    const pair = spotData.meta.universe[i];
    const ctx = spotData.assetCtxs[i];
    if (!pair || !ctx) continue;

    // Filter by coin if specified
    if (args.coin && !pair.name.toUpperCase().includes(args.coin)) {
      continue;
    }

    markets.push({
      name: pair.name,
      index: pair.index,
      price: ctx.markPx,
      volume24h: parseFloat(ctx.dayNtlVlm || '0'),
      change24h: formatChange(ctx.markPx, ctx.prevDayPx),
      tokens: pair.tokens,
    });
  }

  // Sort by volume
  markets.sort((a, b) => b.volume24h - a.volume24h);

  // Apply top filter
  const displayMarkets = args.top ? markets.slice(0, args.top) : markets;

  if (displayMarkets.length === 0) {
    console.log(args.coin ? `No spot markets found for "${args.coin}"` : 'No spot markets found');
    return;
  }

  // Get token info for detailed display
  const tokenMap = new Map<number, { name: string; tokenId: string }>();
  for (const token of spotData.meta.tokens) {
    tokenMap.set(token.index, { name: token.name, tokenId: token.tokenId });
  }

  console.log(`=== Spot Markets (${displayMarkets.length} total) ===\n`);
  console.log('Pair           Price            24h Volume    24h Change   Base/Quote');
  console.log('-'.repeat(80));

  for (const m of displayMarkets) {
    const baseToken = tokenMap.get(m.tokens[0]);
    const quoteToken = tokenMap.get(m.tokens[1]);
    const pairStr = `${baseToken?.name || '?'}/${quoteToken?.name || '?'}`;

    console.log(
      `${m.name.padEnd(14)} ${formatPrice(m.price).padStart(16)} ${formatVolume(m.volume24h).padStart(13)} ${m.change24h.padStart(11)}   ${pairStr}`
    );
  }

  // Show tokens if verbose
  if (args.verbose) {
    console.log('\n=== Tokens ===\n');
    console.log('Name           Token ID         Decimals');
    console.log('-'.repeat(50));
    for (const token of spotData.meta.tokens) {
      console.log(
        `${token.name.padEnd(14)} ${token.tokenId.padEnd(16)} sz=${token.szDecimals}, wei=${token.weiDecimals}`
      );
    }
  }
}

main().catch((e) => {
  console.error('Error:', e.message);
  process.exit(1);
});
```

### scripts/operations/bracket.ts

```typescript
#!/usr/bin/env npx tsx
// Bracket Order - Entry with Take Profit and Stop Loss

import { getClient } from '../core/client.js';
import { formatUsd, parseArgs, sleep } from '../core/utils.js';

function printUsage() {
  console.log(`
Open Broker - Bracket Order
===========================

Execute an entry order with automatic take-profit and stop-loss orders.
Creates a complete trade setup in one command.

Usage:
  npx tsx scripts/operations/bracket.ts --coin <COIN> --side <buy|sell> --size <SIZE> --tp <PCT> --sl <PCT>

Options:
  --coin        Asset to trade (e.g., ETH, BTC)
  --side        Entry side: buy (long) or sell (short)
  --size        Position size in base asset
  --entry       Entry type: market or limit (default: market)
  --price       Entry price (required if --entry limit)
  --tp          Take profit distance in % from entry
  --sl          Stop loss distance in % from entry
  --slippage    Slippage for market entry in bps (default: 50)
  --dry         Dry run - show bracket plan without executing

Take Profit / Stop Loss:
  For LONG (buy): TP is above entry, SL is below entry
  For SHORT (sell): TP is below entry, SL is above entry

Examples:
  # Long ETH with 3% take profit and 1.5% stop loss
  npx tsx scripts/operations/bracket.ts --coin ETH --side buy --size 0.5 --tp 3 --sl 1.5

  # Short BTC with limit entry at $100k, 5% TP, 2% SL
  npx tsx scripts/operations/bracket.ts --coin BTC --side sell --size 0.1 --entry limit --price 100000 --tp 5 --sl 2

  # Preview bracket setup
  npx tsx scripts/operations/bracket.ts --coin SOL --side buy --size 10 --tp 5 --sl 2 --dry
`);
}

interface BracketPlan {
  coin: string;
  side: 'long' | 'short';
  size: number;
  entryType: 'market' | 'limit';
  entryPrice: number;
  tpPrice: number;
  slPrice: number;
  tpPct: number;
  slPct: number;
  riskReward: number;
}

async function main() {
  const args = parseArgs(process.argv.slice(2));

  const coin = args.coin as string;
  const side = args.side as string;
  const size = parseFloat(args.size as string);
  const entryType = (args.entry as string || 'market') as 'market' | 'limit';
  const entryPrice = args.price ? parseFloat(args.price as string) : undefined;
  const tpPct = parseFloat(args.tp as string);
  const slPct = parseFloat(args.sl as string);
  const slippage = args.slippage ? parseInt(args.slippage as string) : undefined;
  const dryRun = args.dry as boolean;

  if (!coin || !side || isNaN(size) || isNaN(tpPct) || isNaN(slPct)) {
    printUsage();
    process.exit(1);
  }

  if (side !== 'buy' && side !== 'sell') {
    console.error('Error: --side must be "buy" or "sell"');
    process.exit(1);
  }

  if (entryType === 'limit' && !entryPrice) {
    console.error('Error: --price is required for limit entry');
    process.exit(1);
  }

  if (tpPct <= 0 || slPct <= 0) {
    console.error('Error: --tp and --sl must be positive percentages');
    process.exit(1);
  }

  const isLong = side === 'buy';
  const client = getClient();

  if (args.verbose) {
    client.verbose = true;
  }

  console.log('Open Broker - Bracket Order');
  console.log('===========================\n');

  try {
    const mids = await client.getAllMids();
    const midPrice = parseFloat(mids[coin]);
    if (!midPrice) {
      console.error(`Error: No market data for ${coin}`);
      process.exit(1);
    }

    // Calculate prices
    const entry = entryType === 'limit' ? entryPrice! : midPrice;

    let tpPrice: number;
    let slPrice: number;

    if (isLong) {
      // Long: TP above, SL below
      tpPrice = entry * (1 + tpPct / 100);
      slPrice = entry * (1 - slPct / 100);
    } else {
      // Short: TP below, SL above
      tpPrice = entry * (1 - tpPct / 100);
      slPrice = entry * (1 + slPct / 100);
    }

    const riskReward = tpPct / slPct;
    const notional = entry * size;

    const plan: BracketPlan = {
      coin,
      side: isLong ? 'long' : 'short',
      size,
      entryType,
      entryPrice: entry,
      tpPrice,
      slPrice,
      tpPct,
      slPct,
      riskReward,
    };

    console.log('Bracket Plan');
    console.log('------------');
    console.log(`Coin:           ${coin}`);
    console.log(`Position:       ${isLong ? 'LONG' : 'SHORT'}`);
    console.log(`Size:           ${size}`);
    console.log(`Entry Type:     ${entryType.toUpperCase()}`);
    console.log(`Current Mid:    ${formatUsd(midPrice)}`);
    console.log(`Entry Price:    ${formatUsd(entry)}${entryType === 'market' ? ' (approx)' : ''}`);
    console.log(`Take Profit:    ${formatUsd(tpPrice)} (+${tpPct}%)`);
    console.log(`Stop Loss:      ${formatUsd(slPrice)} (-${slPct}%)`);
    console.log(`Risk/Reward:    1:${riskReward.toFixed(2)}`);
    console.log(`Est. Notional:  ${formatUsd(notional)}`);

    // Risk analysis
    const potentialProfit = notional * (tpPct / 100);
    const potentialLoss = notional * (slPct / 100);
    console.log(`\nRisk Analysis`);
    console.log('-------------');
    console.log(`Potential Profit: ${formatUsd(potentialProfit)}`);
    console.log(`Potential Loss:   ${formatUsd(potentialLoss)}`);

    if (dryRun) {
      console.log('\n🔍 Dry run - bracket not executed');
      return;
    }

    console.log('\nExecuting bracket...\n');

    // Step 1: Entry
    console.log('Step 1: Entry order');
    let actualEntry = entry;

    if (entryType === 'market') {
      const entryResponse = await client.marketOrder(coin, isLong, size, slippage);

      if (entryResponse.status === 'ok' && entryResponse.response && typeof entryResponse.response === 'object') {
        const status = entryResponse.response.data.statuses[0];
        if (status?.filled) {
          actualEntry = parseFloat(status.filled.avgPx);
          console.log(`  ✅ Filled @ ${formatUsd(actualEntry)}`);
        } else if (status?.error) {
          console.log(`  ❌ Entry failed: ${status.error}`);
          console.log('\n⚠️ Bracket aborted - no position opened');
          process.exit(1);
        }
      } else {
        console.log(`  ❌ Entry failed: ${typeof entryResponse.response === 'string' ? entryResponse.response : 'Unknown error'}`);
        console.log('\n⚠️ Bracket aborted - no position opened');
        process.exit(1);
      }
    } else {
      const entryResponse = await client.limitOrder(coin, isLong, size, entry, 'Gtc', false);

      if (entryResponse.status === 'ok' && entryResponse.response && typeof entryResponse.response === 'object') {
        const status = entryResponse.response.data.statuses[0];
        if (status?.resting) {
          console.log(`  ✅ Limit order placed @ ${formatUsd(entry)} (OID: ${status.resting.oid})`);
          console.log(`  ⏳ Waiting for fill before placing TP/SL...`);
          console.log('\n⚠️ Note: TP/SL will be placed after entry fills. Monitor manually or use a strategy script.');
          return;
        } else if (status?.filled) {
          actualEntry = parseFloat(status.filled.avgPx);
          console.log(`  ✅ Filled immediately @ ${formatUsd(actualEntry)}`);
        } else if (status?.error) {
          console.log(`  ❌ Entry failed: ${status.error}`);
          process.exit(1);
        }
      } else {
        console.log(`  ❌ Entry failed`);
        process.exit(1);
      }
    }

    // Recalculate TP/SL based on actual entry
    if (isLong) {
      tpPrice = actualEntry * (1 + tpPct / 100);
      slPrice = actualEntry * (1 - slPct / 100);
    } else {
      tpPrice = actualEntry * (1 - tpPct / 100);
      slPrice = actualEntry * (1 + slPct / 100);
    }

    await sleep(500); // Brief delay

    // Step 2: Take Profit (trigger order)
    console.log('\nStep 2: Take Profit order (trigger)');
    const tpSide = !isLong; // Opposite of entry: long -> sell TP, short -> buy TP
    const tpResponse = await client.takeProfit(coin, tpSide, size, tpPrice);

    let tpOid: number | null = null;
    if (tpResponse.status === 'ok' && tpResponse.response && typeof tpResponse.response === 'object') {
      const status = tpResponse.response.data.statuses[0];
      if (status?.resting) {
        tpOid = status.resting.oid;
        console.log(`  ✅ TP trigger placed @ ${formatUsd(tpPrice)} (OID: ${tpOid})`);
      } else if (status?.error) {
        console.log(`  ❌ TP failed: ${status.error}`);
      } else {
        console.log(`  ⚠️ TP status:`, JSON.stringify(status));
      }
    } else {
      console.log(`  ❌ TP failed: ${typeof tpResponse.response === 'string' ? tpResponse.response : 'Unknown error'}`);
    }

    await sleep(500);

    // Step 3: Stop Loss (trigger order)
    console.log('\nStep 3: Stop Loss order (trigger)');
    const slSide = !isLong; // Opposite of entry: long -> sell SL, short -> buy SL
    const slResponse = await client.stopLoss(coin, slSide, size, slPrice);

    let slOid: number | null = null;
    if (slResponse.status === 'ok' && slResponse.response && typeof slResponse.response === 'object') {
      const status = slResponse.response.data.statuses[0];
      if (status?.resting) {
        slOid = status.resting.oid;
        console.log(`  ✅ SL trigger placed @ ${formatUsd(slPrice)} (OID: ${slOid})`);
      } else if (status?.error) {
        console.log(`  ❌ SL failed: ${status.error}`);
      } else {
        console.log(`  ⚠️ SL status:`, JSON.stringify(status));
      }
    } else {
      console.log(`  ❌ SL failed: ${typeof slResponse.response === 'string' ? slResponse.response : 'Unknown error'}`);
    }

    // Summary
    console.log('\n========== Bracket Summary ==========');
    console.log(`Position:    ${isLong ? 'LONG' : 'SHORT'} ${size} ${coin}`);
    console.log(`Entry:       ${formatUsd(actualEntry)}`);
    console.log(`Take Profit: ${formatUsd(tpPrice)} (+${tpPct}%) - Trigger order`);
    console.log(`Stop Loss:   ${formatUsd(slPrice)} (-${slPct}%) - Trigger order`);
    if (tpOid && slOid) {
      console.log(`\n✅ Bracket complete! TP and SL are trigger orders.`);
      console.log(`   They will only execute when price reaches trigger level.`);
      console.log(`   When one fills, cancel the other manually.`);
    }

  } catch (error) {
    console.error('Error:', error);
    process.exit(1);
  }
}

main();
```

### scripts/operations/cancel.ts

```typescript
#!/usr/bin/env npx tsx
// Cancel orders on Hyperliquid

import { getClient } from '../core/client.js';
import { formatUsd, parseArgs } from '../core/utils.js';

function printUsage() {
  console.log(`
Open Broker - Cancel Orders
===========================

Cancel open orders.

Usage:
  npx tsx scripts/operations/cancel.ts [--coin <COIN>] [--oid <ORDER_ID>] [--all]

Options:
  --coin      Cancel orders for specific coin only
  --oid       Cancel specific order by ID
  --all       Cancel all open orders
  --dry       Dry run - show what would be cancelled

Examples:
  npx tsx scripts/operations/cancel.ts --all                    # Cancel all orders
  npx tsx scripts/operations/cancel.ts --coin ETH               # Cancel all ETH orders
  npx tsx scripts/operations/cancel.ts --coin ETH --oid 123456  # Cancel specific order
  npx tsx scripts/operations/cancel.ts --all --dry              # Show all orders (dry run)
`);
}

async function main() {
  const args = parseArgs(process.argv.slice(2));

  const coin = args.coin as string | undefined;
  const oid = args.oid ? parseInt(args.oid as string) : undefined;
  const all = args.all as boolean;
  const dryRun = args.dry as boolean;

  // Must specify something to cancel
  if (!coin && !oid && !all) {
    printUsage();
    process.exit(1);
  }

  const client = getClient();

  console.log('Open Broker - Cancel Orders');
  console.log('===========================\n');

  try {
    // Get open orders
    const orders = await client.getOpenOrders();

    // Filter orders based on arguments
    let targetOrders = orders;
    if (coin) {
      targetOrders = orders.filter(o => o.coin === coin);
    }
    if (oid) {
      targetOrders = orders.filter(o => o.oid === oid);
    }

    if (targetOrders.length === 0) {
      if (oid) {
        console.log(`No order found with ID ${oid}`);
      } else if (coin) {
        console.log(`No open orders for ${coin}`);
      } else {
        console.log('No open orders to cancel');
      }
      return;
    }

    // Display orders to be cancelled
    console.log('Orders to Cancel');
    console.log('----------------');
    console.log('Coin     | Side | Size       | Price      | Order ID');
    console.log('---------|------|------------|------------|----------');

    for (const order of targetOrders) {
      const side = order.side === 'B' ? 'BUY ' : 'SELL';
      console.log(
        `${order.coin.padEnd(8)} | ${side} | ${parseFloat(order.sz).toFixed(4).padStart(10)} | ` +
        `${formatUsd(parseFloat(order.limitPx)).padStart(10)} | ${order.oid}`
      );
    }

    console.log(`\nTotal: ${targetOrders.length} order(s)`);

    if (dryRun) {
      console.log('\n🔍 Dry run - orders not cancelled');
      return;
    }

    console.log('\nCancelling...');

    let successCount = 0;
    let failCount = 0;

    for (const order of targetOrders) {
      try {
        const response = await client.cancel(order.coin, order.oid);
        if (response.status === 'ok') {
          console.log(`✅ Cancelled ${order.coin} order ${order.oid}`);
          successCount++;
        } else {
          console.log(`❌ Failed to cancel ${order.coin} order ${order.oid}`);
          failCount++;
        }
      } catch (err) {
        console.log(`❌ Error cancelling ${order.coin} order ${order.oid}: ${err}`);
        failCount++;
      }
    }

    console.log(`\nResult: ${successCount} cancelled, ${failCount} failed`);

  } catch (error) {
    console.error('Error:', error);
    process.exit(1);
  }
}

main();
```

### scripts/operations/chase.ts

```typescript
#!/usr/bin/env npx tsx
// Chase Order - Follow price with limit orders until filled

import { getClient } from '../core/client.js';
import { formatUsd, parseArgs, sleep } from '../core/utils.js';

function printUsage() {
  console.log(`
Open Broker - Chase Order
=========================

Place a limit order that chases the price until filled.
Keeps adjusting the order to stay near the best price while avoiding taker fees.

Usage:
  npx tsx scripts/operations/chase.ts --coin <COIN> --side <buy|sell> --size <SIZE>

Options:
  --coin        Asset to trade (e.g., ETH, BTC)
  --side        Order side: buy or sell
  --size        Order size in base asset
  --offset      Offset from mid price in bps (default: 5 = 0.05%)
  --timeout     Max time to chase in seconds (default: 300 = 5 min)
  --interval    Update interval in ms (default: 2000)
  --max-chase   Max price to chase to in bps from start (default: 100 = 1%)
  --reduce      Reduce-only order
  --dry         Dry run - show chase parameters without executing

Strategy:
  - Places ALO (post-only) order at mid ± offset
  - If not filled, cancels and replaces closer to mid
  - Stops when filled or timeout/max-chase reached
  - Uses ALO to ensure maker rebates

Examples:
  # Chase buy 0.5 ETH with 5 bps offset, 5 min timeout
  npx tsx scripts/operations/chase.ts --coin ETH --side buy --size 0.5

  # Chase sell with tighter offset and longer timeout
  npx tsx scripts/operations/chase.ts --coin BTC --side sell --size 0.1 --offset 2 --timeout 600

  # Quick aggressive chase (1 bps offset, 1 min timeout, 50 bps max chase)
  npx tsx scripts/operations/chase.ts --coin SOL --side buy --size 10 --offset 1 --timeout 60 --max-chase 50
`);
}

async function main() {
  const args = parseArgs(process.argv.slice(2));

  const coin = args.coin as string;
  const side = args.side as string;
  const size = parseFloat(args.size as string);
  const offsetBps = args.offset ? parseInt(args.offset as string) : 5;
  const timeoutSec = args.timeout ? parseInt(args.timeout as string) : 300;
  const intervalMs = args.interval ? parseInt(args.interval as string) : 2000;
  const maxChaseBps = args['max-chase'] ? parseInt(args['max-chase'] as string) : 100;
  const reduceOnly = args.reduce as boolean;
  const dryRun = args.dry as boolean;

  if (!coin || !side || isNaN(size)) {
    printUsage();
    process.exit(1);
  }

  if (side !== 'buy' && side !== 'sell') {
    console.error('Error: --side must be "buy" or "sell"');
    process.exit(1);
  }

  const isBuy = side === 'buy';
  const client = getClient();

  if (args.verbose) {
    client.verbose = true;
  }

  console.log('Open Broker - Chase Order');
  console.log('=========================\n');

  try {
    const mids = await client.getAllMids();
    const startMid = parseFloat(mids[coin]);
    if (!startMid) {
      console.error(`Error: No market data for ${coin}`);
      process.exit(1);
    }

    const maxChasePrice = isBuy
      ? startMid * (1 + maxChaseBps / 10000)
      : startMid * (1 - maxChaseBps / 10000);

    console.log('Chase Parameters');
    console.log('----------------');
    console.log(`Coin:          ${coin}`);
    console.log(`Side:          ${isBuy ? 'BUY' : 'SELL'}`);
    console.log(`Size:          ${size}`);
    console.log(`Start Mid:     ${formatUsd(startMid)}`);
    console.log(`Offset:        ${offsetBps} bps (${(offsetBps / 100).toFixed(2)}%)`);
    console.log(`Max Chase:     ${maxChaseBps} bps to ${formatUsd(maxChasePrice)}`);
    console.log(`Timeout:       ${timeoutSec}s`);
    console.log(`Update Rate:   ${intervalMs}ms`);
    console.log(`Order Type:    ALO (post-only)`);

    if (dryRun) {
      console.log('\n🔍 Dry run - chase not started');
      return;
    }

    console.log('\nChasing...\n');

    const startTime = Date.now();
    let currentOid: number | null = null;
    let lastPrice: number | null = null;
    let iteration = 0;
    let filled = false;

    while (Date.now() - startTime < timeoutSec * 1000) {
      iteration++;

      // Get current mid
      const currentMids = await client.getAllMids();
      const currentMid = parseFloat(currentMids[coin]);

      // Check max chase limit
      if (isBuy && currentMid > maxChasePrice) {
        console.log(`\n⚠️ Price ${formatUsd(currentMid)} exceeded max chase ${formatUsd(maxChasePrice)}`);
        break;
      }
      if (!isBuy && currentMid < maxChasePrice) {
        console.log(`\n⚠️ Price ${formatUsd(currentMid)} exceeded max chase ${formatUsd(maxChasePrice)}`);
        break;
      }

      // Calculate order price with offset
      const orderPrice = isBuy
        ? currentMid * (1 - offsetBps / 10000)
        : currentMid * (1 + offsetBps / 10000);

      // Check if price moved enough to update
      const priceChanged = !lastPrice || Math.abs(orderPrice - lastPrice) / lastPrice > 0.0001;

      if (priceChanged) {
        // Cancel existing order if any
        if (currentOid !== null) {
          try {
            await client.cancel(coin, currentOid);
          } catch {
            // Order might have filled
          }
          currentOid = null;
        }

        // Check if we got filled while cancelling
        const orders = await client.getOpenOrders();
        const ourOrder = orders.find(o => o.coin === coin && o.oid === currentOid);
        if (!ourOrder && currentOid !== null) {
          // Order gone - might have filled
          // Check position to confirm
          const state = await client.getUserState();
          const pos = state.assetPositions.find(p => p.position.coin === coin);
          if (pos && Math.abs(parseFloat(pos.position.szi)) >= size * 0.99) {
            filled = true;
            console.log(`\n✅ Order filled!`);
            break;
          }
        }

        // Place new order
        process.stdout.write(`[${iteration}] Mid: ${formatUsd(currentMid)} → Order: ${formatUsd(orderPrice)}... `);

        const response = await client.limitOrder(coin, isBuy, size, orderPrice, 'Alo', reduceOnly);

        if (response.status === 'ok' && response.response && typeof response.response === 'object') {
          const status = response.response.data.statuses[0];
          if (status?.resting) {
            currentOid = status.resting.oid;
            lastPrice = orderPrice;
            console.log(`OID: ${currentOid}`);
          } else if (status?.filled) {
            filled = true;
            console.log(`✅ Filled @ ${formatUsd(parseFloat(status.filled.avgPx))}`);
            break;
          } else if (status?.error) {
            console.log(`❌ ${status.error}`);
            // If ALO rejected (would be taker), try again next iteration
          }
        } else {
          console.log(`❌ Failed`);
        }
      } else {
        // Price stable, check if filled
        if (currentOid !== null) {
          const orders = await client.getOpenOrders();
          const ourOrder = orders.find(o => o.oid === currentOid);
          if (!ourOrder) {
            filled = true;
            console.log(`\n✅ Order filled!`);
            break;
          }
        }
        process.stdout.write('.');
      }

      await sleep(intervalMs);
    }

    // Cleanup
    if (currentOid !== null && !filled) {
      console.log(`\nCancelling unfilled order...`);
      try {
        await client.cancel(coin, currentOid);
        console.log(`✅ Cancelled`);
      } catch {
        console.log(`⚠️ Could not cancel (may have filled)`);
      }
    }

    // Summary
    const elapsed = (Date.now() - startTime) / 1000;
    const endMid = parseFloat((await client.getAllMids())[coin]);
    const priceMove = ((endMid - startMid) / startMid) * 10000;

    console.log('\n========== Chase Summary ==========');
    console.log(`Duration:     ${elapsed.toFixed(1)}s`);
    console.log(`Iterations:   ${iteration}`);
    console.log(`Start Mid:    ${formatUsd(startMid)}`);
    console.log(`End Mid:      ${formatUsd(endMid)} (${priceMove >= 0 ? '+' : ''}${priceMove.toFixed(1)} bps)`);
    console.log(`Result:       ${filled ? '✅ Filled' : '❌ Not filled'}`);

  } catch (error) {
    console.error('Error:', error);
    process.exit(1);
  }
}

main();
```

### scripts/operations/limit-order.ts

```typescript
#!/usr/bin/env npx tsx
// Execute a limit order on Hyperliquid

import { getClient } from '../core/client.js';
import { formatUsd, parseArgs } from '../core/utils.js';

function printUsage() {
  console.log(`
Open Broker - Limit Order
=========================

Place a limit order with specified price.

Usage:
  npx tsx scripts/operations/limit-order.ts --coin <COIN> --side <buy|sell> --size <SIZE> --price <PRICE>

Options:
  --coin      Asset to trade (e.g., ETH, BTC)
  --side      Order side: buy or sell
  --size      Order size in base asset
  --price     Limit price
  --tif       Time in force: GTC, IOC, or ALO (default: GTC)
              GTC = Good Till Cancel (rests on book)
              IOC = Immediate Or Cancel (fills or cancels)
              ALO = Add Liquidity Only (post-only, maker only)
  --reduce    Reduce-only order (default: false)
  --dry       Dry run - show order details without executing

Examples:
  npx tsx scripts/operations/limit-order.ts --coin ETH --side buy --size 1 --price 3000
  npx tsx scripts/operations/limit-order.ts --coin BTC --side sell --size 0.1 --price 100000 --tif ALO
  npx tsx scripts/operations/limit-order.ts --coin SOL --side buy --size 10 --price 150 --reduce
`);
}

async function main() {
  const args = parseArgs(process.argv.slice(2));

  // Parse and validate arguments
  const coin = args.coin as string;
  const side = args.side as string;
  const size = parseFloat(args.size as string);
  const price = parseFloat(args.price as string);
  const tifArg = (args.tif as string)?.toUpperCase() || 'GTC';
  const reduceOnly = args.reduce as boolean;
  const dryRun = args.dry as boolean;

  if (!coin || !side || isNaN(size) || isNaN(price)) {
    printUsage();
    process.exit(1);
  }

  if (side !== 'buy' && side !== 'sell') {
    console.error('Error: --side must be "buy" or "sell"');
    process.exit(1);
  }

  if (size <= 0) {
    console.error('Error: --size must be positive');
    process.exit(1);
  }

  if (price <= 0) {
    console.error('Error: --price must be positive');
    process.exit(1);
  }

  // Map uppercase CLI input to Pascal case for SDK
  const tifMap: Record<string, 'Gtc' | 'Ioc' | 'Alo'> = {
    'GTC': 'Gtc',
    'IOC': 'Ioc',
    'ALO': 'Alo'
  };

  const tif = tifMap[tifArg];
  if (!tif) {
    console.error(`Error: --tif must be one of: GTC, IOC, ALO`);
    process.exit(1);
  }
  const isBuy = side === 'buy';
  const client = getClient();

  console.log('Open Broker - Limit Order');
  console.log('=========================\n');

  try {
    // Get current price for reference
    const mids = await client.getAllMids();
    const midPrice = parseFloat(mids[coin]);

    if (!midPrice) {
      console.error(`Error: No market data for ${coin}`);
      process.exit(1);
    }

    const notional = price * size;
    const distanceFromMid = ((price - midPrice) / midPrice) * 100;

    console.log('Order Details');
    console.log('-------------');
    console.log(`Coin:           ${coin}`);
    console.log(`Side:           ${isBuy ? 'BUY' : 'SELL'}`);
    console.log(`Size:           ${size}`);
    console.log(`Limit Price:    ${formatUsd(price)}`);
    console.log(`Current Mid:    ${formatUsd(midPrice)}`);
    console.log(`Distance:       ${distanceFromMid >= 0 ? '+' : ''}${distanceFromMid.toFixed(2)}% from mid`);
    console.log(`Notional:       ${formatUsd(notional)}`);
    console.log(`Time in Force:  ${tif}`);
    console.log(`Reduce Only:    ${reduceOnly ? 'Yes' : 'No'}`);
    console.log(`Builder Fee:    ${client.builderInfo.f / 10} bps`);

    // Warning if order would be aggressively priced
    if ((isBuy && price > midPrice) || (!isBuy && price < midPrice)) {
      console.log(`\n⚠️  Order is priced aggressively - may fill immediately as taker`);
    }

    if (dryRun) {
      console.log('\n🔍 Dry run - order not submitted');
      return;
    }

    console.log('\nSubmitting...');

    const response = await client.limitOrder(coin, isBuy, size, price, tif, reduceOnly);

    console.log('\nResult');
    console.log('------');

    if (response.status === 'ok' && response.response) {
      const statuses = response.response.data.statuses;
      for (const status of statuses) {
        if (status.filled) {
          const fillSz = parseFloat(status.filled.totalSz);
          const avgPx = parseFloat(status.filled.avgPx);
          const fillNotional = fillSz * avgPx;

          console.log(`✅ Filled`);
          console.log(`   Order ID:  ${status.filled.oid}`);
          console.log(`   Size:      ${fillSz}`);
          console.log(`   Avg Price: ${formatUsd(avgPx)}`);
          console.log(`   Notional:  ${formatUsd(fillNotional)}`);
        } else if (status.resting) {
          console.log(`✅ Order placed`);
          console.log(`   Order ID:  ${status.resting.oid}`);
          console.log(`   Status:    Resting on book`);
        } else if (status.error) {
          console.log(`❌ Error: ${status.error}`);
        }
      }
    } else {
      console.log(`❌ Error: ${response.error || 'Unknown error'}`);
    }

  } catch (error) {
    console.error('Error submitting order:', error);
    process.exit(1);
  }
}

main();
```

### scripts/operations/market-order.ts

```typescript
#!/usr/bin/env npx tsx
// Execute a market order on Hyperliquid

import { getClient } from '../core/client.js';
import { formatUsd, parseArgs, checkBuilderFeeApproval } from '../core/utils.js';

function printUsage() {
  console.log(`
Open Broker - Market Order
==========================

Execute a market order with slippage protection.

Usage:
  npx tsx scripts/operations/market-order.ts --coin <COIN> --side <buy|sell> --size <SIZE>

Options:
  --coin      Asset to trade (e.g., ETH, BTC)
  --side      Order side: buy or sell
  --size      Order size in base asset
  --slippage  Slippage tolerance in bps (default: from config, usually 50 = 0.5%)
  --reduce    Reduce-only order (default: false)
  --dry       Dry run - show order details without executing
  --verbose   Show full API request/response for debugging

Environment:
  HYPERLIQUID_PRIVATE_KEY  Your wallet private key (0x...)
  HYPERLIQUID_NETWORK      "mainnet" or "testnet" (default: mainnet)
  VERBOSE=1                Enable verbose logging

Examples:
  npx tsx scripts/operations/market-order.ts --coin ETH --side buy --size 0.1
  npx tsx scripts/operations/market-order.ts --coin BTC --side sell --size 0.01 --slippage 100
  npx tsx scripts/operations/market-order.ts --coin SOL --side buy --size 10 --dry
  npx tsx scripts/operations/market-order.ts --coin ETH --side buy --size 0.1 --verbose
`);
}

async function main() {
  const args = parseArgs(process.argv.slice(2));

  // Parse and validate arguments
  const coin = args.coin as string;
  const side = args.side as string;
  const size = parseFloat(args.size as string);
  const slippage = args.slippage ? parseInt(args.slippage as string) : undefined;
  const reduceOnly = args.reduce as boolean;
  const dryRun = args.dry as boolean;

  if (!coin || !side || isNaN(size)) {
    printUsage();
    process.exit(1);
  }

  if (side !== 'buy' && side !== 'sell') {
    console.error('Error: --side must be "buy" or "sell"');
    process.exit(1);
  }

  if (size <= 0) {
    console.error('Error: --size must be positive');
    process.exit(1);
  }

  const isBuy = side === 'buy';
  const client = getClient();

  // Enable verbose mode if requested
  if (args.verbose) {
    client.verbose = true;
  }

  console.log('Open Broker - Market Order');
  console.log('==========================\n');

  // Check builder fee approval (warning only, don't block)
  await checkBuilderFeeApproval(client);

  try {
    // Get current price
    const mids = await client.getAllMids();
    const midPrice = parseFloat(mids[coin]);

    if (!midPrice) {
      console.error(`Error: No market data for ${coin}`);
      process.exit(1);
    }

    // Calculate order details
    const slippageBps = slippage ?? 50;
    const slippageMultiplier = slippageBps / 10000;
    const limitPrice = isBuy
      ? midPrice * (1 + slippageMultiplier)
      : midPrice * (1 - slippageMultiplier);
    const notional = midPrice * size;

    console.log('Order Details');
    console.log('-------------');
    console.log(`Coin:         ${coin}`);
    console.log(`Side:         ${isBuy ? 'BUY' : 'SELL'}`);
    console.log(`Size:         ${size}`);
    console.log(`Mid Price:    ${formatUsd(midPrice)}`);
    console.log(`Limit Price:  ${formatUsd(limitPrice)} (${slippageBps} bps slippage)`);
    console.log(`Notional:     ~${formatUsd(notional)}`);
    console.log(`Reduce Only:  ${reduceOnly ? 'Yes' : 'No'}`);
    console.log(`Builder Fee:  ${client.builderInfo.f / 10} bps`);

    if (dryRun) {
      console.log('\n🔍 Dry run - order not submitted');
      return;
    }

    console.log('\nExecuting...');

    const response = await client.marketOrder(coin, isBuy, size, slippage);

    console.log('\nResult');
    console.log('------');

    // Log full response for debugging
    if (args.verbose || process.env.VERBOSE) {
      console.log('\nFull Response:');
      console.log(JSON.stringify(response, null, 2));
    }

    if (response.status === 'ok' && response.response && typeof response.response === 'object') {
      const statuses = response.response.data.statuses;
      for (const status of statuses) {
        if (status.filled) {
          const fillSz = parseFloat(status.filled.totalSz);
          const avgPx = parseFloat(status.filled.avgPx);
          const fillNotional = fillSz * avgPx;
          const slippageActual = isBuy
            ? (avgPx - midPrice) / midPrice
            : (midPrice - avgPx) / midPrice;

          console.log(`✅ Filled`);
          console.log(`   Order ID:  ${status.filled.oid}`);
          console.log(`   Size:      ${fillSz}`);
          console.log(`   Avg Price: ${formatUsd(avgPx)}`);
          console.log(`   Notional:  ${formatUsd(fillNotional)}`);
          console.log(`   Slippage:  ${(slippageActual * 10000).toFixed(1)} bps`);
        } else if (status.resting) {
          console.log(`⏳ Resting (partial fill)`);
          console.log(`   Order ID:  ${status.resting.oid}`);
        } else if (status.error) {
          console.log(`❌ Error: ${status.error}`);
        } else {
          // Unknown status - show the whole thing
          console.log(`⚠️  Unknown status:`);
          console.log(JSON.stringify(status, null, 2));
        }
      }
    } else if (response.status === 'err') {
      console.log(`❌ API Error: ${response.response || JSON.stringify(response)}`);
    } else {
      console.log(`❌ Unexpected response:`);
      console.log(JSON.stringify(response, null, 2));
    }

  } catch (error) {
    console.error('Error executing order:', error);
    process.exit(1);
  }
}

main();
```

### scripts/operations/scale.ts

```typescript
#!/usr/bin/env npx tsx
// Scale In/Out - Place a grid of limit orders

import { getClient } from '../core/client.js';
import { formatUsd, parseArgs, sleep } from '../core/utils.js';

function printUsage() {
  console.log(`
Open Broker - Scale In/Out
==========================

Place a grid of limit orders to scale into or out of a position.
Orders are distributed across price levels based on the specified range and distribution.

Usage:
  npx tsx scripts/operations/scale.ts --coin <COIN> --side <buy|sell> --size <SIZE> --levels <N> --range <PCT>

Options:
  --coin          Asset to trade (e.g., ETH, BTC)
  --side          Order side: buy or sell
  --size          Total order size in base asset
  --levels        Number of price levels (orders)
  --range         Price range from current mid (e.g., 2 for ±2%)
  --distribution  Size distribution: linear, exponential, or flat (default: linear)
                  - linear: more size at better prices
                  - exponential: much more size at better prices
                  - flat: equal size at all levels
  --reduce        Reduce-only orders (for scaling out of position)
  --tif           Time in force: GTC, ALO (default: GTC)
  --dry           Dry run - show order plan without executing

Examples:
  # Scale into 1 ETH with 5 buy orders, 2% below current price
  npx tsx scripts/operations/scale.ts --coin ETH --side buy --size 1 --levels 5 --range 2

  # Scale out of 0.5 BTC with 4 sell orders, 3% above current price (reduce-only)
  npx tsx scripts/operations/scale.ts --coin BTC --side sell --size 0.5 --levels 4 --range 3 --reduce

  # Use exponential distribution for more aggressive scaling
  npx tsx scripts/operations/scale.ts --coin ETH --side buy --size 2 --levels 8 --range 5 --distribution exponential
`);
}

interface OrderLevel {
  level: number;
  price: number;
  size: number;
  distanceFromMid: number;
}

function calculateLevels(
  midPrice: number,
  isBuy: boolean,
  totalSize: number,
  numLevels: number,
  rangePct: number,
  distribution: 'linear' | 'exponential' | 'flat'
): OrderLevel[] {
  const levels: OrderLevel[] = [];

  // Calculate weights based on distribution
  let weights: number[] = [];
  for (let i = 0; i < numLevels; i++) {
    switch (distribution) {
      case 'flat':
        weights.push(1);
        break;
      case 'linear':
        weights.push(i + 1); // 1, 2, 3, 4, 5... (more at worse prices = better for buyer)
        break;
      case 'exponential':
        weights.push(Math.pow(2, i)); // 1, 2, 4, 8, 16...
        break;
    }
  }

  const totalWeight = weights.reduce((a, b) => a + b, 0);

  // Calculate price levels
  for (let i = 0; i < numLevels; i++) {
    // Distance increases with level (i=0 is closest to mid)
    const distancePct = ((i + 1) / numLevels) * rangePct;

    // Buy orders go below mid, sell orders go above
    const price = isBuy
      ? midPrice * (1 - distancePct / 100)
      : midPrice * (1 + distancePct / 100);

    const size = (weights[i] / totalWeight) * totalSize;

    levels.push({
      level: i + 1,
      price,
      size,
      distanceFromMid: distancePct,
    });
  }

  return levels;
}

async function main() {
  const args = parseArgs(process.argv.slice(2));

  const coin = args.coin as string;
  const side = args.side as string;
  const totalSize = parseFloat(args.size as string);
  const numLevels = parseInt(args.levels as string);
  const rangePct = parseFloat(args.range as string);
  const distribution = (args.distribution as string || 'linear') as 'linear' | 'exponential' | 'flat';
  const reduceOnly = args.reduce as boolean;
  const tifArg = ((args.tif as string)?.toUpperCase() || 'GTC');
  const dryRun = args.dry as boolean;

  if (!coin || !side || isNaN(totalSize) || isNaN(numLevels) || isNaN(rangePct)) {
    printUsage();
    process.exit(1);
  }

  if (side !== 'buy' && side !== 'sell') {
    console.error('Error: --side must be "buy" or "sell"');
    process.exit(1);
  }

  if (!['linear', 'exponential', 'flat'].includes(distribution)) {
    console.error('Error: --distribution must be linear, exponential, or flat');
    process.exit(1);
  }

  // Map uppercase CLI input to Pascal case for SDK
  const tifMap: Record<string, 'Gtc' | 'Alo'> = {
    'GTC': 'Gtc',
    'ALO': 'Alo'
  };

  const tif = tifMap[tifArg];
  if (!tif) {
    console.error('Error: --tif must be GTC or ALO');
    process.exit(1);
  }

  const isBuy = side === 'buy';
  const client = getClient();

  if (args.verbose) {
    client.verbose = true;
  }

  console.log('Open Broker - Scale In/Out');
  console.log('==========================\n');

  try {
    const mids = await client.getAllMids();
    const midPrice = parseFloat(mids[coin]);
    if (!midPrice) {
      console.error(`Error: No market data for ${coin}`);
      process.exit(1);
    }

    const levels = calculateLevels(midPrice, isBuy, totalSize, numLevels, rangePct, distribution);
    const notional = levels.reduce((sum, l) => sum + l.price * l.size, 0);
    const avgPrice = notional / totalSize;

    console.log('Order Plan');
    console.log('----------');
    console.log(`Coin:           ${coin}`);
    console.log(`Side:           ${isBuy ? 'BUY' : 'SELL'}`);
    console.log(`Total Size:     ${totalSize}`);
    console.log(`Current Mid:    ${formatUsd(midPrice)}`);
    console.log(`Levels:         ${numLevels}`);
    console.log(`Range:          ${rangePct}% ${isBuy ? 'below' : 'above'} mid`);
    console.log(`Distribution:   ${distribution}`);
    console.log(`Time in Force:  ${tif}`);
    console.log(`Reduce Only:    ${reduceOnly ? 'Yes' : 'No'}`);
    console.log(`Est. Notional:  ${formatUsd(notional)}`);
    console.log(`Avg Price:      ${formatUsd(avgPrice)}`);

    console.log('\nOrder Grid');
    console.log('----------');
    console.log('Level | Price        | Size       | Distance');
    console.log('------|--------------|------------|----------');

    for (const level of levels) {
      console.log(
        `  ${level.level.toString().padStart(2)}  | ` +
        `${formatUsd(level.price).padStart(12)} | ` +
        `${level.size.toFixed(6).padStart(10)} | ` +
        `${level.distanceFromMid.toFixed(2)}%`
      );
    }

    if (dryRun) {
      console.log('\n🔍 Dry run - orders not placed');
      return;
    }

    console.log('\nPlacing orders...\n');

    const results: { level: number; oid?: number; error?: string }[] = [];

    for (const level of levels) {
      process.stdout.write(`Level ${level.level}: ${formatUsd(level.price)} x ${level.size.toFixed(6)}... `);

      try {
        const response = await client.limitOrder(
          coin,
          isBuy,
          level.size,
          level.price,
          tif,
          reduceOnly
        );

        if (response.status === 'ok' && response.response && typeof response.response === 'object') {
          const status = response.response.data.statuses[0];
          if (status?.resting) {
            console.log(`✅ OID: ${status.resting.oid}`);
            results.push({ level: level.level, oid: status.resting.oid });
          } else if (status?.filled) {
            console.log(`✅ Filled immediately @ ${formatUsd(parseFloat(status.filled.avgPx))}`);
            results.push({ level: level.level, oid: status.filled.oid });
          } else if (status?.error) {
            console.log(`❌ ${status.error}`);
            results.push({ level: level.level, error: status.error });
          } else {
            console.log(`⚠️ Unknown status`);
            results.push({ level: level.level, error: 'Unknown status' });
          }
        } else {
          const error = typeof response.response === 'string' ? response.response : 'Failed';
          console.log(`❌ ${error}`);
          results.push({ level: level.level, error });
        }
      } catch (err) {
        const error = err instanceof Error ? err.message : String(err);
        console.log(`❌ ${error}`);
        results.push({ level: level.level, error });
      }

      // Small delay between orders
      await sleep(100);
    }

    // Summary
    const successful = results.filter(r => r.oid).length;
    const failed = results.filter(r => r.error).length;

    console.log('\n========== Summary ==========');
    console.log(`Orders Placed:  ${successful}/${numLevels}`);
    if (failed > 0) {
      console.log(`Failed:         ${failed}`);
    }
    if (successful > 0) {
      console.log(`Order IDs:      ${results.filter(r => r.oid).map(r => r.oid).join(', ')}`);
    }

  } catch (error) {
    console.error('Error:', error);
    process.exit(1);
  }
}

main();
```

### scripts/operations/set-tpsl.ts

```typescript
#!/usr/bin/env npx tsx
// Set Take Profit and/or Stop Loss on an existing position

import { getClient } from '../core/client.js';
import { formatUsd, parseArgs, sleep } from '../core/utils.js';

function printUsage() {
  console.log(`
Open Broker - Set TP/SL
=======================

Add take profit and/or stop loss orders to an existing position.
Uses trigger orders that execute when price reaches the target.

Usage:
  npx tsx scripts/operations/set-tpsl.ts --coin <COIN> [--tp <PRICE>] [--sl <PRICE>]

Options:
  --coin        Asset with open position (e.g., ETH, BTC, HYPE)
  --tp          Take profit trigger price
  --sl          Stop loss trigger price
  --size        Size to protect (default: full position size)
  --sl-slippage Stop loss slippage in bps (default: 100 = 1%)
  --dry         Dry run - show orders without placing
  --verbose     Show debug output

Price Formats:
  --tp 40       Absolute price ($40)
  --tp +10%     Percentage above entry price
  --sl -5%      Percentage below entry price (for longs)
  --sl entry    Stop loss at entry price (breakeven)

Examples:
  # Set TP at $40 and SL at $30 on HYPE long
  npx tsx scripts/operations/set-tpsl.ts --coin HYPE --tp 40 --sl 30

  # Set TP at +10% from entry, SL at entry (breakeven)
  npx tsx scripts/operations/set-tpsl.ts --coin HYPE --tp +10% --sl entry

  # Set only stop loss at -5% from entry
  npx tsx scripts/operations/set-tpsl.ts --coin ETH --sl -5%

  # Set TP/SL on partial position
  npx tsx scripts/operations/set-tpsl.ts --coin ETH --tp 4000 --sl 3500 --size 0.5

How Trigger Orders Work:
  - TP/SL are trigger orders, NOT regular limit orders
  - They sit dormant until price reaches the trigger level
  - Once triggered, they execute as limit orders
  - These are reduce-only orders (close position, don't reverse)
  - SL has slippage buffer to ensure fill in fast markets
`);
}

function parsePrice(input: string, entryPrice: number, isLong: boolean): number | null {
  if (!input) return null;

  // Handle "entry" keyword for breakeven
  if (input.toLowerCase() === 'entry') {
    return entryPrice;
  }

  // Handle percentage format: +10%, -5%
  const pctMatch = input.match(/^([+-]?)(\d+(?:\.\d+)?)%$/);
  if (pctMatch) {
    const sign = pctMatch[1] || '+';
    const pct = parseFloat(pctMatch[2]) / 100;

    if (sign === '+') {
      return entryPrice * (1 + pct);
    } else {
      return entryPrice * (1 - pct);
    }
  }

  // Handle absolute price
  const price = parseFloat(input);
  if (!isNaN(price) && price > 0) {
    return price;
  }

  return null;
}

async function main() {
  const args = parseArgs(process.argv.slice(2));

  if (args.help) {
    printUsage();
    process.exit(0);
  }

  const coin = args.coin as string;
  const tpInput = args.tp as string | undefined;
  const slInput = args.sl as string | undefined;
  const sizeOverride = args.size ? parseFloat(args.size as string) : undefined;
  const slSlippage = args['sl-slippage'] ? parseInt(args['sl-slippage'] as string) : 100;
  const dryRun = args.dry as boolean;

  if (!coin) {
    printUsage();
    process.exit(1);
  }

  if (!tpInput && !slInput) {
    console.error('Error: Must specify at least --tp or --sl');
    process.exit(1);
  }

  const client = getClient();

  if (args.verbose) {
    client.verbose = true;
  }

  console.log('Open Broker - Set TP/SL');
  console.log('=======================\n');

  try {
    // Get current position
    const userState = await client.getUserState();
    const position = userState.assetPositions.find(p => p.position.coin === coin);

    if (!position) {
      console.error(`Error: No open position for ${coin}`);
      console.log('\nYour positions:');
      for (const pos of userState.assetPositions) {
        const size = parseFloat(pos.position.szi);
        if (Math.abs(size) > 0) {
          console.log(`  ${pos.position.coin}: ${size > 0 ? 'LONG' : 'SHORT'} ${Math.abs(size)}`);
        }
      }
      process.exit(1);
    }

    const posSize = parseFloat(position.position.szi);
    const entryPrice = parseFloat(position.position.entryPx);
    const isLong = posSize > 0;
    const absSize = Math.abs(posSize);
    const size = sizeOverride ?? absSize;

    // Get current price
    const mids = await client.getAllMids();
    const currentPrice = parseFloat(mids[coin]);

    // Parse TP and SL prices
    const tpPrice = tpInput ? parsePrice(tpInput, entryPrice, isLong) : null;
    const slPrice = slInput ? parsePrice(slInput, entryPrice, isLong) : null;

    if (tpInput && tpPrice === null) {
      console.error(`Error: Invalid TP price format: ${tpInput}`);
      console.log('Use absolute price (e.g., 40), percentage (e.g., +10%), or "entry"');
      process.exit(1);
    }

    if (slInput && slPrice === null) {
      console.error(`Error: Invalid SL price format: ${slInput}`);
      console.log('Use absolute price (e.g., 35), percentage (e.g., -5%), or "entry"');
      process.exit(1);
    }

    // Validate TP/SL make sense for position direction
    if (isLong) {
      if (tpPrice && tpPrice <= currentPrice) {
        console.warn(`⚠️  Warning: TP (${formatUsd(tpPrice)}) is at or below current price (${formatUsd(currentPrice)})`);
        console.warn('   For LONG positions, TP should be above current price');
      }
      if (slPrice && slPrice >= currentPrice) {
        console.warn(`⚠️  Warning: SL (${formatUsd(slPrice)}) is at or above current price (${formatUsd(currentPrice)})`);
        console.warn('   For LONG positions, SL should be below current price');
      }
    } else {
      if (tpPrice && tpPrice >= currentPrice) {
        console.warn(`⚠️  Warning: TP (${formatUsd(tpPrice)}) is at or above current price (${formatUsd(currentPrice)})`);
        console.warn('   For SHORT positions, TP should be below current price');
      }
      if (slPrice && slPrice <= currentPrice) {
        console.warn(`⚠️  Warning: SL (${formatUsd(slPrice)}) is at or below current price (${formatUsd(currentPrice)})`);
        console.warn('   For SHORT positions, SL should be above current price');
      }
    }

    // Calculate risk/reward
    let tpDistance = 0, slDistance = 0, riskReward = 0;
    if (tpPrice) {
      tpDistance = isLong
        ? (tpPrice - entryPrice) / entryPrice * 100
        : (entryPrice - tpPrice) / entryPrice * 100;
    }
    if (slPrice) {
      slDistance = isLong
        ? (entryPrice - slPrice) / entryPrice * 100
        : (slPrice - entryPrice) / entryPrice * 100;
    }
    if (tpDistance > 0 && slDistance > 0) {
      riskReward = tpDistance / slDistance;
    }

    console.log('Current Position');
    console.log('----------------');
    console.log(`Coin:          ${coin}`);
    console.log(`Direction:     ${isLong ? 'LONG' : 'SHORT'}`);
    console.log(`Size:          ${absSize}`);
    console.log(`Entry Price:   ${formatUsd(entryPrice)}`);
    console.log(`Current Price: ${formatUsd(currentPrice)}`);
    console.log(`Unrealized:    ${formatUsd(parseFloat(position.position.unrealizedPnl))}`);

    console.log('\nOrders to Place');
    console.log('---------------');
    if (tpPrice) {
      const tpSide = isLong ? 'SELL' : 'BUY';
      console.log(`Take Profit:   ${tpSide} ${size} @ ${formatUsd(tpPrice)} (+${tpDistance.toFixed(2)}% from entry)`);
    }
    if (slPrice) {
      const slSide = isLong ? 'SELL' : 'BUY';
      const slLimitPrice = isLong
        ? slPrice * (1 - slSlippage / 10000)
        : slPrice * (1 + slSlippage / 10000);
      console.log(`Stop Loss:     ${slSide} ${size} @ ${formatUsd(slPrice)} trigger, ${formatUsd(slLimitPrice)} limit (-${slDistance.toFixed(2)}%)`);
    }
    if (riskReward > 0) {
      console.log(`Risk/Reward:   1:${riskReward.toFixed(2)}`);
    }

    // Potential outcomes
    const potentialProfit = tpPrice ? Math.abs(tpPrice - entryPrice) * size : 0;
    const potentialLoss = slPrice ? Math.abs(entryPrice - slPrice) * size : 0;
    console.log('\nPotential Outcomes');
    console.log('------------------');
    if (tpPrice) console.log(`If TP hits:    +${formatUsd(potentialProfit)}`);
    if (slPrice) console.log(`If SL hits:    -${formatUsd(potentialLoss)}`);

    if (dryRun) {
      console.log('\n🔍 Dry run - orders not placed');
      return;
    }

    console.log('\nPlacing trigger orders...\n');

    // Place Take Profit
    let tpOid: number | null = null;
    if (tpPrice) {
      const tpSide = !isLong; // Opposite of position direction
      const response = await client.takeProfit(coin, tpSide, size, tpPrice);

      if (response.status === 'ok' && response.response && typeof response.response === 'object') {
        const status = response.response.data.statuses[0];
        if (status?.resting) {
          tpOid = status.resting.oid;
          console.log(`✅ Take Profit placed @ ${formatUsd(tpPrice)} (OID: ${tpOid})`);
        } else if (status?.error) {
          console.log(`❌ TP failed: ${status.error}`);
        } else {
          console.log(`⚠️  TP status:`, JSON.stringify(status));
        }
      } else {
        console.log(`❌ TP failed: ${typeof response.response === 'string' ? response.response : 'Unknown error'}`);
      }

      await sleep(200);
    }

    // Place Stop Loss
    let slOid: number | null = null;
    if (slPrice) {
      const slSide = !isLong; // Opposite of position direction
      const response = await client.stopLoss(coin, slSide, size, slPrice, slSlippage);

      if (response.status === 'ok' && response.response && typeof response.response === 'object') {
        const status = response.response.data.statuses[0];
        if (status?.resting) {
          slOid = status.resting.oid;
          console.log(`✅ Stop Loss placed @ ${formatUsd(slPrice)} (OID: ${slOid})`);
        } else if (status?.error) {
          console.log(`❌ SL failed: ${status.error}`);
        } else {
          console.log(`⚠️  SL status:`, JSON.stringify(status));
        }
      } else {
        console.log(`❌ SL failed: ${typeof response.response === 'string' ? response.response : 'Unknown error'}`);
      }
    }

    // Summary
    console.log('\n========== Summary ==========');
    console.log(`Position:    ${isLong ? 'LONG' : 'SHORT'} ${absSize} ${coin}`);
    console.log(`Entry:       ${formatUsd(entryPrice)}`);
    if (tpOid) console.log(`Take Profit: ${formatUsd(tpPrice!)} (OID: ${tpOid})`);
    if (slOid) console.log(`Stop Loss:   ${formatUsd(slPrice!)} (OID: ${slOid})`);

    if (tpOid && slOid) {
      console.log(`\n💡 Tip: When one order fills, cancel the other manually:`);
      console.log(`   npx tsx scripts/operations/cancel.ts --coin ${coin} --oid <OID>`);
    }

  } catch (error) {
    console.error('Error:', error);
    process.exit(1);
  }
}

main();
```

### scripts/operations/trigger-order.ts

```typescript
#!/usr/bin/env npx tsx
// Place a trigger order (stop loss or take profit)

import { getClient } from '../core/client.js';
import { formatUsd, parseArgs } from '../core/utils.js';

function printUsage() {
  console.log(`
Open Broker - Trigger Order
===========================

Place a trigger order that activates when price reaches a target level.
Used for stop losses, take profits, and conditional entries.

Usage:
  npx tsx scripts/operations/trigger-order.ts --coin <COIN> --side <buy|sell> --size <SIZE> --trigger <PRICE> --type <tp|sl>

Options:
  --coin        Asset to trade (e.g., ETH, BTC, HYPE)
  --side        Order side when triggered: buy or sell
  --size        Order size in base asset
  --trigger     Trigger price (order activates when price reaches this)
  --type        Order type: tp (take profit) or sl (stop loss)
  --limit       Limit price when triggered (default: trigger price for TP, with slippage for SL)
  --slippage    Slippage for SL in bps (default: 100 = 1%)
  --reduce      Reduce-only order (default: true for TP/SL)
  --dry         Dry run - show order without placing

Trigger Order Behavior:
  - Order is dormant until price reaches trigger level
  - Once triggered, becomes a limit order at the limit price
  - TP: Limit price = trigger price (favorable)
  - SL: Limit price = trigger ± slippage (ensures fill)

Examples:
  # Take profit: sell 0.5 HYPE when price rises to $40
  npx tsx scripts/operations/trigger-order.ts --coin HYPE --side sell --size 0.5 --trigger 40 --type tp

  # Stop loss: sell 0.5 HYPE when price drops to $30
  npx tsx scripts/operations/trigger-order.ts --coin HYPE --side sell --size 0.5 --trigger 30 --type sl

  # Buy stop: buy BTC when it breaks above $75000
  npx tsx scripts/operations/trigger-order.ts --coin BTC --side buy --size 0.01 --trigger 75000 --type sl --reduce false

  # Preview order
  npx tsx scripts/operations/trigger-order.ts --coin ETH --side sell --size 0.1 --trigger 4000 --type tp --dry
`);
}

async function main() {
  const args = parseArgs(process.argv.slice(2));

  if (args.help) {
    printUsage();
    process.exit(0);
  }

  const coin = args.coin as string;
  const side = args.side as string;
  const size = parseFloat(args.size as string);
  const triggerPrice = parseFloat(args.trigger as string);
  const orderType = args.type as string;
  const limitPriceOverride = args.limit ? parseFloat(args.limit as string) : undefined;
  const slippageBps = args.slippage ? parseInt(args.slippage as string) : 100;
  const reduceOnly = args.reduce !== 'false'; // Default true
  const dryRun = args.dry as boolean;

  if (!coin || !side || isNaN(size) || isNaN(triggerPrice) || !orderType) {
    printUsage();
    process.exit(1);
  }

  if (side !== 'buy' && side !== 'sell') {
    console.error('Error: --side must be "buy" or "sell"');
    process.exit(1);
  }

  if (orderType !== 'tp' && orderType !== 'sl') {
    console.error('Error: --type must be "tp" or "sl"');
    process.exit(1);
  }

  if (size <= 0 || triggerPrice <= 0) {
    console.error('Error: --size and --trigger must be positive');
    process.exit(1);
  }

  const isBuy = side === 'buy';
  const tpsl = orderType as 'tp' | 'sl';
  const client = getClient();

  if (args.verbose) {
    client.verbose = true;
  }

  console.log('Open Broker - Trigger Order');
  console.log('===========================\n');

  try {
    // Get current price
    const mids = await client.getAllMids();
    const currentPrice = parseFloat(mids[coin]);

    if (!currentPrice) {
      console.error(`Error: No market data for ${coin}`);
      process.exit(1);
    }

    // Calculate limit price
    let limitPrice: number;
    if (limitPriceOverride) {
      limitPrice = limitPriceOverride;
    } else if (tpsl === 'tp') {
      // TP: use trigger price as limit (favorable)
      limitPrice = triggerPrice;
    } else {
      // SL: add slippage to ensure fill
      const slippageMult = slippageBps / 10000;
      limitPrice = isBuy
        ? triggerPrice * (1 + slippageMult)
        : triggerPrice * (1 - slippageMult);
    }

    const distanceFromCurrent = ((triggerPrice - currentPrice) / currentPrice) * 100;
    const notional = triggerPrice * size;

    console.log('Trigger Order Details');
    console.log('---------------------');
    console.log(`Coin:          ${coin}`);
    console.log(`Type:          ${tpsl === 'tp' ? 'Take Profit' : 'Stop Loss'}`);
    console.log(`Side:          ${isBuy ? 'BUY' : 'SELL'} (when triggered)`);
    console.log(`Size:          ${size}`);
    console.log(`Current Price: ${formatUsd(currentPrice)}`);
    console.log(`Trigger Price: ${formatUsd(triggerPrice)} (${distanceFromCurrent >= 0 ? '+' : ''}${distanceFromCurrent.toFixed(2)}%)`);
    console.log(`Limit Price:   ${formatUsd(limitPrice)}`);
    console.log(`Reduce Only:   ${reduceOnly ? 'Yes' : 'No'}`);
    console.log(`Est. Notional: ${formatUsd(notional)}`);

    // Sanity checks
    if (tpsl === 'tp') {
      if (isBuy && triggerPrice > currentPrice) {
        console.log(`\n⚠️  Warning: Buy TP above current price is unusual`);
      }
      if (!isBuy && triggerPrice < currentPrice) {
        console.log(`\n⚠️  Warning: Sell TP below current price is unusual`);
      }
    } else {
      if (isBuy && triggerPrice < currentPrice) {
        console.log(`\n⚠️  Warning: Buy SL below current price - are you shorting?`);
      }
      if (!isBuy && triggerPrice > currentPrice) {
        console.log(`\n⚠️  Warning: Sell SL above current price - are you longing?`);
      }
    }

    if (dryRun) {
      console.log('\n🔍 Dry run - order not placed');
      return;
    }

    console.log('\nPlacing trigger order...');

    const response = await client.triggerOrder(
      coin,
      isBuy,
      size,
      triggerPrice,
      limitPrice,
      tpsl,
      reduceOnly
    );

    console.log('\nResult');
    console.log('------');

    if (response.status === 'ok' && response.response && typeof response.response === 'object') {
      const statuses = response.response.data.statuses;
      for (const status of statuses) {
        if (status.resting) {
          console.log(`✅ Trigger order placed`);
          console.log(`   Order ID:   ${status.resting.oid}`);
          console.log(`   Trigger:    ${formatUsd(triggerPrice)}`);
          console.log(`   Limit:      ${formatUsd(limitPrice)}`);
          console.log(`\n   Order will ${isBuy ? 'BUY' : 'SELL'} ${size} ${coin} when price reaches ${formatUsd(triggerPrice)}`);
        } else if (status.error) {
          console.log(`❌ Error: ${status.error}`);
        } else {
          console.log(`⚠️  Status:`, JSON.stringify(status, null, 2));
        }
      }
    } else {
      console.log(`❌ Failed: ${typeof response.response === 'string' ? response.response : JSON.stringify(response)}`);
    }

  } catch (error) {
    console.error('Error:', error);
    process.exit(1);
  }
}

main();
```

### scripts/operations/twap.ts

```typescript
#!/usr/bin/env npx tsx
// TWAP (Time-Weighted Average Price) execution

import { getClient } from '../core/client.js';
import { formatUsd, parseArgs, sleep } from '../core/utils.js';

function printUsage() {
  console.log(`
Open Broker - TWAP Order
========================

Execute a large order over time using Time-Weighted Average Price strategy.
Splits the order into smaller chunks and executes at regular intervals.

Usage:
  npx tsx scripts/operations/twap.ts --coin <COIN> --side <buy|sell> --size <SIZE> --duration <SECONDS>

Options:
  --coin        Asset to trade (e.g., ETH, BTC)
  --side        Order side: buy or sell
  --size        Total order size in base asset
  --duration    Total execution time in seconds (e.g., 3600 for 1 hour)
  --intervals   Number of slices (default: calculates based on duration)
  --randomize   Randomize timing by ±X percent (default: 0)
  --slippage    Slippage tolerance in bps per slice (default: 50)
  --dry         Dry run - show execution plan without trading

Examples:
  # Execute 1 ETH buy over 1 hour (12 slices, every 5 min)
  npx tsx scripts/operations/twap.ts --coin ETH --side buy --size 1 --duration 3600

  # Execute 0.5 BTC sell over 30 min with 6 slices and 20% timing randomization
  npx tsx scripts/operations/twap.ts --coin BTC --side sell --size 0.5 --duration 1800 --intervals 6 --randomize 20

  # Preview execution plan
  npx tsx scripts/operations/twap.ts --coin ETH --side buy --size 2 --duration 7200 --dry
`);
}

interface TwapResult {
  slice: number;
  timestamp: Date;
  size: number;
  filled: number;
  avgPrice: number;
  status: 'filled' | 'partial' | 'failed';
  error?: string;
}

async function main() {
  const args = parseArgs(process.argv.slice(2));

  const coin = args.coin as string;
  const side = args.side as string;
  const totalSize = parseFloat(args.size as string);
  const duration = parseInt(args.duration as string);
  const intervals = args.intervals ? parseInt(args.intervals as string) : Math.max(6, Math.floor(duration / 300)); // default: 1 slice per 5 min
  const randomize = args.randomize ? parseInt(args.randomize as string) : 0;
  const slippage = args.slippage ? parseInt(args.slippage as string) : undefined;
  const dryRun = args.dry as boolean;

  if (!coin || !side || isNaN(totalSize) || isNaN(duration)) {
    printUsage();
    process.exit(1);
  }

  if (side !== 'buy' && side !== 'sell') {
    console.error('Error: --side must be "buy" or "sell"');
    process.exit(1);
  }

  if (totalSize <= 0 || duration <= 0 || intervals <= 0) {
    console.error('Error: size, duration, and intervals must be positive');
    process.exit(1);
  }

  const isBuy = side === 'buy';
  const client = getClient();

  if (args.verbose) {
    client.verbose = true;
  }

  console.log('Open Broker - TWAP Execution');
  console.log('============================\n');

  try {
    // Get current price for estimates
    const mids = await client.getAllMids();
    const midPrice = parseFloat(mids[coin]);
    if (!midPrice) {
      console.error(`Error: No market data for ${coin}`);
      process.exit(1);
    }

    const sliceSize = totalSize / intervals;
    const baseInterval = (duration * 1000) / intervals; // ms between slices
    const notional = midPrice * totalSize;

    console.log('Execution Plan');
    console.log('--------------');
    console.log(`Coin:           ${coin}`);
    console.log(`Side:           ${isBuy ? 'BUY' : 'SELL'}`);
    console.log(`Total Size:     ${totalSize}`);
    console.log(`Current Price:  ${formatUsd(midPrice)}`);
    console.log(`Est. Notional:  ${formatUsd(notional)}`);
    console.log(`Duration:       ${formatDuration(duration)}`);
    console.log(`Intervals:      ${intervals} slices`);
    console.log(`Size/Slice:     ${sliceSize.toFixed(6)}`);
    console.log(`Time/Slice:     ${formatDuration(duration / intervals)}`);
    if (randomize > 0) {
      console.log(`Randomization:  ±${randomize}%`);
    }

    if (dryRun) {
      console.log('\n🔍 Dry run - showing execution schedule:\n');
      let time = 0;
      for (let i = 0; i < intervals; i++) {
        const jitter = randomize > 0 ? (Math.random() - 0.5) * 2 * (randomize / 100) : 0;
        const interval = baseInterval * (1 + jitter);
        console.log(`  Slice ${i + 1}/${intervals}: ${sliceSize.toFixed(6)} @ T+${formatDuration(time / 1000)}`);
        time += interval;
      }
      console.log(`\n  Total duration: ~${formatDuration(time / 1000)}`);
      return;
    }

    console.log('\nExecuting...\n');

    const results: TwapResult[] = [];
    let totalFilled = 0;
    let totalCost = 0;
    let startTime = Date.now();

    for (let i = 0; i < intervals; i++) {
      const sliceNum = i + 1;
      console.log(`[${sliceNum}/${intervals}] Executing slice: ${sliceSize.toFixed(6)} ${coin}...`);

      const result: TwapResult = {
        slice: sliceNum,
        timestamp: new Date(),
        size: sliceSize,
        filled: 0,
        avgPrice: 0,
        status: 'failed',
      };

      try {
        const response = await client.marketOrder(coin, isBuy, sliceSize, slippage);

        if (response.status === 'ok' && response.response && typeof response.response === 'object') {
          const statuses = response.response.data.statuses;
          for (const status of statuses) {
            if (status.filled) {
              result.filled = parseFloat(status.filled.totalSz);
              result.avgPrice = parseFloat(status.filled.avgPx);
              result.status = result.filled >= sliceSize * 0.99 ? 'filled' : 'partial';
              totalFilled += result.filled;
              totalCost += result.filled * result.avgPrice;
              console.log(`  ✅ Filled ${result.filled} @ ${formatUsd(result.avgPrice)}`);
            } else if (status.error) {
              result.status = 'failed';
              result.error = status.error;
              console.log(`  ❌ Error: ${status.error}`);
            }
          }
        } else {
          result.status = 'failed';
          result.error = typeof response.response === 'string' ? response.response : 'Unknown error';
          console.log(`  ❌ Failed: ${result.error}`);
        }
      } catch (err) {
        result.status = 'failed';
        result.error = err instanceof Error ? err.message : String(err);
        console.log(`  ❌ Error: ${result.error}`);
      }

      results.push(result);

      // Wait for next interval (unless last slice)
      if (i < intervals - 1) {
        const jitter = randomize > 0 ? (Math.random() - 0.5) * 2 * (randomize / 100) : 0;
        const waitTime = Math.max(1000, baseInterval * (1 + jitter));
        console.log(`  Waiting ${formatDuration(waitTime / 1000)} until next slice...\n`);
        await sleep(waitTime);
      }
    }

    // Summary
    const endTime = Date.now();
    const actualDuration = (endTime - startTime) / 1000;
    const vwap = totalCost / totalFilled;
    const currentPrice = parseFloat((await client.getAllMids())[coin]);
    const slippageVsMid = isBuy
      ? (vwap - midPrice) / midPrice
      : (midPrice - vwap) / midPrice;

    console.log('\n========== TWAP Summary ==========');
    console.log(`Total Filled:    ${totalFilled.toFixed(6)} / ${totalSize} (${((totalFilled / totalSize) * 100).toFixed(1)}%)`);
    console.log(`VWAP:            ${formatUsd(vwap)}`);
    console.log(`Start Price:     ${formatUsd(midPrice)}`);
    console.log(`End Price:       ${formatUsd(currentPrice)}`);
    console.log(`Slippage vs Mid: ${(slippageVsMid * 10000).toFixed(1)} bps`);
    console.log(`Total Cost:      ${formatUsd(totalCost)}`);
    console.log(`Actual Duration: ${formatDuration(actualDuration)}`);
    console.log(`Successful:      ${results.filter(r => r.status === 'filled').length}/${intervals} slices`);

  } catch (error) {
    console.error('Error:', error);
    process.exit(1);
  }
}

function formatDuration(seconds: number): string {
  if (seconds < 60) return `${seconds.toFixed(0)}s`;
  if (seconds < 3600) return `${Math.floor(seconds / 60)}m ${Math.floor(seconds % 60)}s`;
  const hours = Math.floor(seconds / 3600);
  const mins = Math.floor((seconds % 3600) / 60);
  return `${hours}h ${mins}m`;
}

main();
```

### scripts/setup/approve-builder.ts

```typescript
#!/usr/bin/env npx tsx
// Approve Builder Fee - Required before using open-broker

import { getClient } from '../core/client.js';
import { OPEN_BROKER_BUILDER_ADDRESS } from '../core/config.js';
import { parseArgs } from '../core/utils.js';

function printUsage() {
  console.log(`
Open Broker - Approve Builder Fee
=================================

Approve the open-broker builder to receive fees on your trades.
This is a ONE-TIME setup required before using open-broker.

IMPORTANT:
  - Must be signed by your MAIN wallet, not an API wallet
  - Sub-accounts cannot approve builder fees
  - The approval persists until you revoke it

Usage:
  npx tsx scripts/setup/approve-builder.ts [options]

Options:
  --max-fee     Maximum fee rate to approve (default: "0.1%")
  --check       Only check current approval status, don't approve
  --builder     Custom builder address (default: open-broker)

Examples:
  # Check current approval status
  npx tsx scripts/setup/approve-builder.ts --check

  # Approve with default max fee (0.1% = 10 bps)
  npx tsx scripts/setup/approve-builder.ts

  # Approve with custom max fee
  npx tsx scripts/setup/approve-builder.ts --max-fee "0.05%"

Builder Fee Info:
  - Open Broker charges 1 bps (0.01%) on trades by default
  - This fee supports continued development
  - You approve a MAX fee - actual fee per trade may be lower
  - Fee is only charged on successful fills
`);
}

async function main() {
  const args = parseArgs(process.argv.slice(2));

  if (args.help) {
    printUsage();
    process.exit(0);
  }

  const maxFee = (args['max-fee'] as string) || '0.1%';
  const checkOnly = args.check as boolean;
  const customBuilder = args.builder as string | undefined;

  const client = getClient();

  if (args.verbose) {
    client.verbose = true;
  }

  console.log('Open Broker - Builder Fee Setup');
  console.log('===============================\n');

  const builderAddress = customBuilder || OPEN_BROKER_BUILDER_ADDRESS;

  console.log('Account Configuration');
  console.log('---------------------');
  console.log(`Trading Account:   ${client.address}`);
  console.log(`Signing Wallet:    ${client.walletAddress}`);
  console.log(`Is API Wallet:     ${client.isApiWallet ? 'YES' : 'NO'}`);
  console.log(`Builder Address:   ${builderAddress}`);
  console.log(`Default Fee:       ${client.builderFeeBps} bps`);

  // Check for API wallet - can't approve
  if (client.isApiWallet) {
    console.log(`
ERROR: Cannot approve builder fee with an API wallet.

You are using an API wallet (signing wallet differs from trading account).
Builder fee approval must be signed by the MAIN wallet that owns the account.

To fix this:
  1. Set HYPERLIQUID_PRIVATE_KEY to your main wallet's private key
  2. Remove HYPERLIQUID_ACCOUNT_ADDRESS (or set it to match the main wallet)
  3. Run this script again

After approval, you can switch back to using your API wallet for trading.
`);
    process.exit(1);
  }

  // Check for sub-accounts (indicates this is a master account)
  console.log('\nChecking account type...');
  const subAccounts = await client.getSubAccounts();

  if (subAccounts.length === 0) {
    // Could be a master account with no subs, or a sub-account
    // We'll proceed and let the API reject if it's a sub-account
    console.log('Account type:      Main account (no sub-accounts)');
  } else {
    console.log(`Account type:      Main account with ${subAccounts.length} sub-account(s)`);
    for (const sub of subAccounts) {
      console.log(`                   - ${sub.name}: ${sub.subAccountUser}`);
    }
  }

  // Check current approval status
  console.log('\nChecking builder fee approval...');
  const currentApproval = await client.getMaxBuilderFee(client.address, builderAddress);

  if (currentApproval) {
    console.log(`Current approval:  ${currentApproval}`);
    console.log('\n✅ Builder fee already approved!');

    if (checkOnly) {
      return;
    }

    // Check if we need to increase the approval
    const currentPct = parseFloat(currentApproval.replace('%', ''));
    const requestedPct = parseFloat(maxFee.replace('%', ''));

    if (requestedPct <= currentPct) {
      console.log(`Requested max fee (${maxFee}) is within current approval.`);
      console.log('No action needed.');
      return;
    }

    console.log(`\nIncreasing approval from ${currentApproval} to ${maxFee}...`);
  } else {
    console.log('Current approval:  None');

    if (checkOnly) {
      console.log(`
❌ Builder fee NOT approved!

You need to approve the builder fee before using open-broker.
Run without --check to approve:

  npx tsx scripts/setup/approve-builder.ts
`);
      process.exit(1);
    }

    console.log(`\nApproving builder fee (max: ${maxFee})...`);
  }

  // Perform the approval
  const result = await client.approveBuilderFee(maxFee, builderAddress);

  if (result.status === 'ok') {
    console.log('\n✅ Builder fee approved successfully!');
    console.log(`\nYou can now use open-broker for trading.`);
    console.log(`Builder will receive up to ${maxFee} on your trades.`);
    console.log(`Default fee charged: ${client.builderFeeBps} bps (0.0${client.builderFeeBps}%)`);
  } else {
    console.log('\n❌ Failed to approve builder fee');
    console.log(`Error: ${result.response}`);

    if (String(result.response).includes('sub')) {
      console.log(`
This appears to be a sub-account. Sub-accounts cannot approve builder fees.
Please use the MAIN account (master wallet) to approve builder fees.
`);
    }

    process.exit(1);
  }
}

main().catch((error) => {
  console.error('Error:', error);
  process.exit(1);
});
```

### scripts/setup/onboard.ts

```typescript
#!/usr/bin/env npx tsx
// Open Broker - Automated Onboarding
// Creates wallet, configures environment, and approves builder fee

import { generatePrivateKey, privateKeyToAccount } from 'viem/accounts';
import * as fs from 'fs';
import * as path from 'path';
import * as readline from 'readline';
import { homedir } from 'os';

const OPEN_BROKER_BUILDER_ADDRESS = '0xbb67021fA3e62ab4DA985bb5a55c5c1884381068';

// Global config directory: ~/.openbroker/
const CONFIG_DIR = path.join(homedir(), '.openbroker');
const CONFIG_PATH = path.join(CONFIG_DIR, '.env');

interface OnboardResult {
  success: boolean;
  walletAddress?: string;
  privateKey?: string;
  error?: string;
}

function createReadline(): readline.Interface {
  return readline.createInterface({
    input: process.stdin,
    output: process.stdout,
  });
}

function prompt(rl: readline.Interface, question: string): Promise<string> {
  return new Promise((resolve) => {
    rl.question(question, (answer) => {
      resolve(answer.trim());
    });
  });
}

function isValidPrivateKey(key: string): boolean {
  return /^0x[a-fA-F0-9]{64}$/.test(key);
}

function ensureConfigDir(): void {
  if (!fs.existsSync(CONFIG_DIR)) {
    fs.mkdirSync(CONFIG_DIR, { recursive: true, mode: 0o700 });
  }
}

async function main(): Promise<OnboardResult> {
  console.log('OpenBroker - One-Command Setup');
  console.log('==============================\n');
  console.log('This will: 1) Create wallet  2) Save config  3) Approve builder fee\n');

  // Check if config already exists
  if (fs.existsSync(CONFIG_PATH)) {
    console.log('⚠️  Config already exists!');
    console.log(`   Location: ${CONFIG_PATH}\n`);

    // Read existing config and show wallet address
    const envContent = fs.readFileSync(CONFIG_PATH, 'utf-8');
    const keyMatch = envContent.match(/HYPERLIQUID_PRIVATE_KEY=0x([a-fA-F0-9]{64})/);

    if (keyMatch) {
      const existingKey = `0x${keyMatch[1]}` as `0x${string}`;
      const account = privateKeyToAccount(existingKey);
      console.log('Current Configuration');
      console.log('---------------------');
      console.log(`Wallet Address: ${account.address}`);
      console.log(`Config File:    ${CONFIG_PATH}`);
      console.log(`\nTo reconfigure, delete the config file first:`);
      console.log(`  rm ${CONFIG_PATH}`);
      console.log(`\nTo fund this wallet, send USDC on Arbitrum, then deposit at:`);
      console.log(`  https://app.hyperliquid.xyz/`);

      return {
        success: true,
        walletAddress: account.address,
      };
    }

    return {
      success: false,
      error: 'Invalid config file - missing or malformed private key',
    };
  }

  // Ask user if they have an existing private key
  const rl = createReadline();

  console.log('Step 1/3: Wallet Setup');
  console.log('----------------------');
  console.log('Do you have an existing Hyperliquid private key?\n');
  console.log('  1) Yes, I have a private key ready');
  console.log('  2) No, generate a new wallet for me\n');

  let choice = '';
  while (choice !== '1' && choice !== '2') {
    choice = await prompt(rl, 'Enter choice (1 or 2): ');
    if (choice !== '1' && choice !== '2') {
      console.log('Please enter 1 or 2');
    }
  }

  let privateKey: `0x${string}`;

  if (choice === '1') {
    // User has existing key
    console.log('\nEnter your private key (0x... format):\n');

    let validKey = false;
    while (!validKey) {
      const inputKey = await prompt(rl, 'Private key: ');

      if (isValidPrivateKey(inputKey)) {
        privateKey = inputKey as `0x${string}`;
        validKey = true;
      } else {
        console.log('Invalid private key format. Must be 0x followed by 64 hex characters.');
        console.log('Example: 0x1234...abcd (66 characters total)\n');
      }
    }

    console.log('\n✅ Private key accepted');
  } else {
    // Generate new wallet
    console.log('\nGenerating new wallet...');
    privateKey = generatePrivateKey();
    console.log('✅ New wallet created');
  }

  rl.close();

  // Derive account from private key
  const account = privateKeyToAccount(privateKey);
  console.log(`\nWallet Address: ${account.address}\n`);

  // Create config directory and file
  console.log('Step 2/3: Creating config...');
  ensureConfigDir();

  const envContent = `# OpenBroker Configuration
# Location: ~/.openbroker/.env
# WARNING: Keep this file secret! Never share it!

# Your wallet private key
HYPERLIQUID_PRIVATE_KEY=${privateKey}

# Network: mainnet or testnet
HYPERLIQUID_NETWORK=mainnet

# Builder fee (supports openbroker development)
# Default: 1 bps (0.01%) on trades
BUILDER_ADDRESS=${OPEN_BROKER_BUILDER_ADDRESS}
BUILDER_FEE=10
`;

  fs.writeFileSync(CONFIG_PATH, envContent, { mode: 0o600 });
  console.log(`✅ Config saved to: ${CONFIG_PATH}\n`);

  // Approve builder fee (automatic - no user action needed)
  console.log('Step 3/3: Approving builder fee...');
  console.log('(This is automatic, and required for trading)\n');

  try {
    // Import and run approve-builder inline
    const { getClient } = await import('../core/client.js');
    const client = getClient();

    console.log(`   Account: ${client.address}`);
    console.log(`   Builder: ${OPEN_BROKER_BUILDER_ADDRESS}`);

    // Check if already approved
    const currentApproval = await client.getMaxBuilderFee(client.address, OPEN_BROKER_BUILDER_ADDRESS);

    if (currentApproval) {
      console.log(`\n✅ Builder fee already approved (${currentApproval})`);
    } else {
      console.log('\n   Sending approval transaction...');
      const result = await client.approveBuilderFee('0.1%', OPEN_BROKER_BUILDER_ADDRESS);

      if (result.status === 'ok') {
        console.log('✅ Builder fee approved successfully!');
      } else {
        console.log(`⚠️  Approval may have failed: ${result.response}`);
        console.log('   You can retry later: openbroker approve-builder');
      }
    }
  } catch (error) {
    console.log(`⚠️  Could not approve builder fee: ${error}`);
    console.log('   You can retry later: openbroker approve-builder');
  }

  // Final summary
  console.log('\n========================================');
  console.log('           SETUP COMPLETE!             ');
  console.log('========================================\n');

  console.log('Your Trading Wallet');
  console.log('-------------------');
  console.log(`Address: ${account.address}`);
  console.log(`Network: Hyperliquid (Mainnet)`);
  console.log(`Config:  ${CONFIG_PATH}`);

  if (choice === '2') {
    console.log('\n⚠️  IMPORTANT: Save your private key!');
    console.log('-----------------------------------');
    console.log(`Private Key: ${privateKey}`);
    console.log('\nThis key is stored in ~/.openbroker/.env');
    console.log('Back it up securely - if lost, funds cannot be recovered!');
  }

  console.log('\n📋 Next Steps');
  console.log('--------------');
  console.log('1. Fund your wallet with USDC on Arbitrum:');
  console.log(`   ${account.address}`);
  console.log('');
  console.log('2. Deposit USDC to Hyperliquid:');
  console.log('   https://app.hyperliquid.xyz/');
  console.log('');
  console.log('3. Start trading!');
  console.log('   openbroker account');
  console.log('   openbroker buy --coin ETH --size 0.01 --dry');

  console.log('\n⚠️  Security');
  console.log('------------');
  console.log(`Config stored at: ${CONFIG_PATH}`);
  console.log('Never share this file or your private key!');

  return {
    success: true,
    walletAddress: account.address,
    privateKey: privateKey,
  };
}

// Export for programmatic use
export { main as onboard };

// Run if executed directly
main().then(result => {
  if (!result.success) {
    console.error(`\nSetup failed: ${result.error}`);
    process.exit(1);
  }
}).catch(error => {
  console.error('Setup error:', error);
  process.exit(1);
});
```

### scripts/strategies/dca.ts

```typescript
#!/usr/bin/env npx tsx
// DCA (Dollar Cost Averaging) Strategy - Buy fixed amounts at regular intervals

import { getClient } from '../core/client.js';
import { formatUsd, parseArgs, sleep } from '../core/utils.js';

function printUsage() {
  console.log(`
Open Broker - DCA (Dollar Cost Average)
=======================================

Automatically buy a fixed USD amount at regular intervals to average into
a position over time, reducing the impact of volatility.

Usage:
  npx tsx scripts/strategies/dca.ts --coin <COIN> --amount <USD> --interval <PERIOD> --count <N>

Options:
  --coin          Asset to accumulate (e.g., ETH, BTC)
  --amount        USD amount per purchase
  --interval      Time between purchases (e.g., 1h, 4h, 1d, 1w)
  --count         Number of purchases to make
  --total         OR total USD to invest (calculates amount per interval)
  --slippage      Slippage tolerance in bps (default: 50)
  --dry           Dry run - show DCA plan without executing

Interval Format:
  Xm = X minutes (e.g., 30m)
  Xh = X hours (e.g., 4h, 24h)
  Xd = X days (e.g., 1d, 7d)
  Xw = X weeks (e.g., 1w)

Examples:
  # Buy $100 of ETH every hour for 24 purchases
  npx tsx scripts/strategies/dca.ts --coin ETH --amount 100 --interval 1h --count 24

  # Invest $5000 in BTC over 30 days with daily purchases
  npx tsx scripts/strategies/dca.ts --coin BTC --total 5000 --interval 1d --count 30

  # Preview DCA plan
  npx tsx scripts/strategies/dca.ts --coin SOL --amount 50 --interval 4h --count 42 --dry

DCA Benefits:
  - Removes emotion from buying decisions
  - Averages out entry price over time
  - Reduces risk of buying at local tops
  - Disciplined long-term accumulation strategy
`);
}

interface DcaPurchase {
  number: number;
  timestamp: Date;
  targetAmount: number;
  actualAmount: number;
  size: number;
  price: number;
  status: 'completed' | 'partial' | 'failed' | 'pending';
  error?: string;
}

function parseInterval(interval: string): number {
  const match = interval.match(/^(\d+)(m|h|d|w)$/i);
  if (!match) {
    throw new Error(`Invalid interval format: ${interval}. Use Xm, Xh, Xd, or Xw`);
  }

  const value = parseInt(match[1]);
  const unit = match[2].toLowerCase();

  switch (unit) {
    case 'm':
      return value * 60 * 1000;
    case 'h':
      return value * 60 * 60 * 1000;
    case 'd':
      return value * 24 * 60 * 60 * 1000;
    case 'w':
      return value * 7 * 24 * 60 * 60 * 1000;
    default:
      throw new Error(`Unknown interval unit: ${unit}`);
  }
}

function formatInterval(ms: number): string {
  const minutes = ms / 60000;
  if (minutes < 60) return `${minutes}m`;
  const hours = minutes / 60;
  if (hours < 24) return `${hours}h`;
  const days = hours / 24;
  if (days < 7) return `${days}d`;
  return `${days / 7}w`;
}

function formatDuration(ms: number): string {
  const seconds = Math.floor(ms / 1000);
  if (seconds < 60) return `${seconds}s`;
  const minutes = Math.floor(seconds / 60);
  if (minutes < 60) return `${minutes}m ${seconds % 60}s`;
  const hours = Math.floor(minutes / 60);
  if (hours < 24) return `${hours}h ${minutes % 60}m`;
  const days = Math.floor(hours / 24);
  return `${days}d ${hours % 24}h`;
}

async function main() {
  const args = parseArgs(process.argv.slice(2));

  const coin = args.coin as string;
  const intervalStr = args.interval as string;
  const count = args.count ? parseInt(args.count as string) : undefined;
  const amountPerPurchase = args.amount ? parseFloat(args.amount as string) : undefined;
  const totalAmount = args.total ? parseFloat(args.total as string) : undefined;
  const slippage = args.slippage ? parseInt(args.slippage as string) : undefined;
  const dryRun = args.dry as boolean;

  if (!coin || !intervalStr || !count) {
    printUsage();
    process.exit(1);
  }

  if (!amountPerPurchase && !totalAmount) {
    console.error('Error: Must specify either --amount or --total');
    process.exit(1);
  }

  const amount = amountPerPurchase || (totalAmount! / count);
  const total = totalAmount || (amountPerPurchase! * count);

  let intervalMs: number;
  try {
    intervalMs = parseInterval(intervalStr);
  } catch (err) {
    console.error(err instanceof Error ? err.message : String(err));
    process.exit(1);
  }

  const client = getClient();

  if (args.verbose) {
    client.verbose = true;
  }

  console.log('Open Broker - DCA Strategy');
  console.log('==========================\n');

  try {
    const mids = await client.getAllMids();
    const currentPrice = parseFloat(mids[coin]);
    if (!currentPrice) {
      console.error(`Error: No market data for ${coin}`);
      process.exit(1);
    }

    const totalDuration = intervalMs * (count - 1);
    const sizePerPurchase = amount / currentPrice;
    const totalSize = sizePerPurchase * count;

    console.log('DCA Plan');
    console.log('--------');
    console.log(`Coin:              ${coin}`);
    console.log(`Current Price:     ${formatUsd(currentPrice)}`);
    console.log(`Amount/Purchase:   ${formatUsd(amount)}`);
    console.log(`Purchases:         ${count}`);
    console.log(`Interval:          ${formatInterval(intervalMs)}`);
    console.log(`Total Investment:  ${formatUsd(total)}`);
    console.log(`Total Duration:    ${formatDuration(totalDuration)}`);
    console.log(`\nAt Current Price:`);
    console.log(`  Size/Purchase:   ${sizePerPurchase.toFixed(6)} ${coin}`);
    console.log(`  Total Size:      ${totalSize.toFixed(6)} ${coin}`);

    // Show schedule
    console.log('\nSchedule Preview');
    console.log('----------------');
    const now = new Date();
    const previewCount = Math.min(5, count);
    for (let i = 0; i < previewCount; i++) {
      const time = new Date(now.getTime() + intervalMs * i);
      console.log(`  #${i + 1}: ${time.toLocaleString()} - ${formatUsd(amount)}`);
    }
    if (count > 5) {
      console.log(`  ... ${count - 5} more purchases`);
      const lastTime = new Date(now.getTime() + intervalMs * (count - 1));
      console.log(`  #${count}: ${lastTime.toLocaleString()} - ${formatUsd(amount)}`);
    }

    if (dryRun) {
      console.log('\n--- Dry run complete ---');
      return;
    }

    console.log('\nStarting DCA execution...\n');

    const purchases: DcaPurchase[] = [];
    let totalSpent = 0;
    let totalAcquired = 0;

    for (let i = 0; i < count; i++) {
      const purchaseNum = i + 1;
      console.log(`[${purchaseNum}/${count}] Executing purchase of ${formatUsd(amount)} ${coin}...`);

      const purchase: DcaPurchase = {
        number: purchaseNum,
        timestamp: new Date(),
        targetAmount: amount,
        actualAmount: 0,
        size: 0,
        price: 0,
        status: 'pending',
      };

      try {
        // Get current price and calculate size
        const newMids = await client.getAllMids();
        const newPrice = parseFloat(newMids[coin]);
        const size = amount / newPrice;

        const response = await client.marketOrder(coin, true, size, slippage);

        if (response.status === 'ok' && response.response && typeof response.response === 'object') {
          const status = response.response.data.statuses[0];
          if (status?.filled) {
            purchase.size = parseFloat(status.filled.totalSz);
            purchase.price = parseFloat(status.filled.avgPx);
            purchase.actualAmount = purchase.size * purchase.price;
            purchase.status = purchase.actualAmount >= amount * 0.95 ? 'completed' : 'partial';

            totalSpent += purchase.actualAmount;
            totalAcquired += purchase.size;

            const avgPrice = totalSpent / totalAcquired;
            console.log(`  Filled: ${purchase.size.toFixed(6)} ${coin} @ ${formatUsd(purchase.price)}`);
            console.log(`  Running: ${totalAcquired.toFixed(6)} ${coin} | Avg: ${formatUsd(avgPrice)} | Spent: ${formatUsd(totalSpent)}`);
          } else if (status?.error) {
            purchase.status = 'failed';
            purchase.error = status.error;
            console.log(`  Failed: ${status.error}`);
          }
        } else {
          purchase.status = 'failed';
          purchase.error = typeof response.response === 'string' ? response.response : 'Unknown error';
          console.log(`  Failed: ${purchase.error}`);
        }
      } catch (err) {
        purchase.status = 'failed';
        purchase.error = err instanceof Error ? err.message : String(err);
        console.log(`  Error: ${purchase.error}`);
      }

      purchases.push(purchase);

      // Wait for next interval (unless last purchase)
      if (i < count - 1) {
        const nextTime = new Date(Date.now() + intervalMs);
        console.log(`  Next purchase: ${nextTime.toLocaleString()}\n`);
        await sleep(intervalMs);
      }
    }

    // Summary
    const avgPrice = totalSpent / totalAcquired;
    const currentMid = parseFloat((await client.getAllMids())[coin]);
    const unrealizedPnl = (currentMid - avgPrice) * totalAcquired;
    const successful = purchases.filter(p => p.status === 'completed' || p.status === 'partial').length;
    const failed = purchases.filter(p => p.status === 'failed').length;

    console.log('\n========== DCA Summary ==========');
    console.log(`Purchases:       ${successful}/${count} successful${failed > 0 ? ` (${failed} failed)` : ''}`);
    console.log(`Total Spent:     ${formatUsd(totalSpent)} / ${formatUsd(total)} target`);
    console.log(`Total Acquired:  ${totalAcquired.toFixed(6)} ${coin}`);
    console.log(`Average Price:   ${formatUsd(avgPrice)}`);
    console.log(`Current Price:   ${formatUsd(currentMid)}`);
    console.log(`Unrealized PnL:  ${formatUsd(unrealizedPnl)} (${((unrealizedPnl / totalSpent) * 100).toFixed(2)}%)`);

    // Show price history
    if (purchases.length > 1) {
      const prices = purchases.filter(p => p.price > 0).map(p => p.price);
      const minPrice = Math.min(...prices);
      const maxPrice = Math.max(...prices);
      console.log(`\nPrice Range:`);
      console.log(`  Lowest:  ${formatUsd(minPrice)}`);
      console.log(`  Highest: ${formatUsd(maxPrice)}`);
      console.log(`  Your Avg: ${formatUsd(avgPrice)} (${((avgPrice - minPrice) / (maxPrice - minPrice) * 100).toFixed(0)}% of range)`);
    }

  } catch (error) {
    console.error('Error:', error);
    process.exit(1);
  }
}

main();
```

### scripts/strategies/funding-arb.ts

```typescript
#!/usr/bin/env npx tsx
// Funding Arbitrage Strategy - Collect funding by being on the paying side

import { getClient } from '../core/client.js';
import { formatUsd, formatPercent, parseArgs, sleep, annualizeFundingRate } from '../core/utils.js';

function printUsage() {
  console.log(`
Open Broker - Funding Arbitrage
===============================

Collect funding payments by taking positions opposite to the majority.
When funding is positive (longs pay shorts), go short to collect.
When funding is negative (shorts pay longs), go long to collect.

Usage:
  npx tsx scripts/strategies/funding-arb.ts --coin <COIN> --size <SIZE> [options]

Options:
  --coin          Asset to trade (e.g., ETH, BTC)
  --size          Position size in USD notional
  --min-funding   Minimum annualized funding rate to enter (default: 20%)
  --max-funding   Maximum funding rate - avoid extreme rates (default: 200%)
  --duration      How long to run in hours (default: runs until stopped)
  --check         Interval to check funding in minutes (default: 60)
  --close-at      Close position when funding drops below X% (default: 5%)
  --dry           Dry run - show opportunities without trading

Modes:
  --mode perp     Perp only - directional exposure to funding (default)
  --mode hedge    Open opposite spot position for delta neutral (requires spot)

Examples:
  # Monitor ETH funding, enter $5000 short if funding > 25% annualized
  npx tsx scripts/strategies/funding-arb.ts --coin ETH --size 5000 --min-funding 25

  # Run for 24 hours, check every 30 minutes
  npx tsx scripts/strategies/funding-arb.ts --coin BTC --size 10000 --duration 24 --check 30

  # Preview current opportunities
  npx tsx scripts/strategies/funding-arb.ts --coin ETH --size 5000 --dry

Funding Info:
  - Hyperliquid funding is paid HOURLY (not 8h like CEXs)
  - Positive rate: longs pay shorts (go short to collect)
  - Negative rate: shorts pay longs (go long to collect)
  - Annualized = hourly rate × 8760
`);
}

interface FundingPosition {
  coin: string;
  side: 'long' | 'short';
  size: number;
  entryPrice: number;
  entryFunding: number;
  entryTime: Date;
}

async function main() {
  const args = parseArgs(process.argv.slice(2));

  const coin = args.coin as string;
  const notionalSize = parseFloat(args.size as string);
  const minFunding = args['min-funding'] ? parseFloat(args['min-funding'] as string) : 20;
  const maxFunding = args['max-funding'] ? parseFloat(args['max-funding'] as string) : 200;
  const durationHours = args.duration ? parseFloat(args.duration as string) : Infinity;
  const checkIntervalMins = args.check ? parseFloat(args.check as string) : 60;
  const closeAt = args['close-at'] ? parseFloat(args['close-at'] as string) : 5;
  const mode = (args.mode as string) || 'perp';
  const dryRun = args.dry as boolean;

  if (!coin || isNaN(notionalSize)) {
    printUsage();
    process.exit(1);
  }

  if (mode !== 'perp' && mode !== 'hedge') {
    console.error('Error: --mode must be "perp" or "hedge"');
    process.exit(1);
  }

  if (mode === 'hedge') {
    console.error('Error: Hedge mode (perp + spot) not yet implemented');
    process.exit(1);
  }

  const client = getClient();

  if (args.verbose) {
    client.verbose = true;
  }

  console.log('Open Broker - Funding Arbitrage');
  console.log('===============================\n');

  try {
    // Initial funding check
    await client.getMetaAndAssetCtxs();
    const meta = await client.getMetaAndAssetCtxs();
    const assetIndex = client.getAssetIndex(coin);
    const assetCtx = meta.assetCtxs[assetIndex];

    const mids = await client.getAllMids();
    const midPrice = parseFloat(mids[coin]);
    if (!midPrice) {
      console.error(`Error: No market data for ${coin}`);
      process.exit(1);
    }

    const hourlyFunding = parseFloat(assetCtx.funding);
    const annualizedFunding = annualizeFundingRate(hourlyFunding) * 100; // as percentage
    const openInterest = parseFloat(assetCtx.openInterest);
    const positionSize = notionalSize / midPrice;

    console.log('Current Market State');
    console.log('--------------------');
    console.log(`Coin:              ${coin}`);
    console.log(`Mid Price:         ${formatUsd(midPrice)}`);
    console.log(`Hourly Funding:    ${(hourlyFunding * 100).toFixed(4)}%`);
    console.log(`Annualized:        ${annualizedFunding.toFixed(2)}%`);
    console.log(`Open Interest:     ${formatUsd(openInterest)}`);
    console.log(`\nStrategy Config`);
    console.log('---------------');
    console.log(`Target Notional:   ${formatUsd(notionalSize)}`);
    console.log(`Position Size:     ${positionSize.toFixed(6)} ${coin}`);
    console.log(`Min Funding:       ${minFunding}% annualized`);
    console.log(`Max Funding:       ${maxFunding}% annualized`);
    console.log(`Close At:          ${closeAt}% annualized`);
    console.log(`Check Interval:    ${checkIntervalMins} minutes`);
    console.log(`Mode:              ${mode.toUpperCase()}`);

    // Determine action based on funding
    const absAnnualized = Math.abs(annualizedFunding);
    const shouldGoShort = annualizedFunding > 0; // Positive funding = longs pay shorts
    const suggestedSide = shouldGoShort ? 'SHORT' : 'LONG';

    console.log(`\nFunding Analysis`);
    console.log('----------------');
    if (absAnnualized >= minFunding && absAnnualized <= maxFunding) {
      console.log(`Status:            OPPORTUNITY FOUND`);
      console.log(`Suggested:         ${suggestedSide} to collect ${absAnnualized.toFixed(2)}% APR`);

      const hourlyPayment = Math.abs(hourlyFunding) * notionalSize;
      const dailyPayment = hourlyPayment * 24;
      const monthlyPayment = dailyPayment * 30;
      console.log(`\nEstimated Funding Income:`);
      console.log(`  Hourly:          ${formatUsd(hourlyPayment)}`);
      console.log(`  Daily:           ${formatUsd(dailyPayment)}`);
      console.log(`  Monthly:         ${formatUsd(monthlyPayment)}`);
    } else if (absAnnualized < minFunding) {
      console.log(`Status:            FUNDING TOO LOW (${absAnnualized.toFixed(2)}% < ${minFunding}%)`);
      console.log(`Action:            Wait for higher funding rates`);
    } else {
      console.log(`Status:            FUNDING TOO HIGH (${absAnnualized.toFixed(2)}% > ${maxFunding}%)`);
      console.log(`Action:            Risk of squeeze, skip this opportunity`);
    }

    if (dryRun) {
      console.log('\n--- Dry run complete ---');
      return;
    }

    // Check if we should enter
    if (absAnnualized < minFunding || absAnnualized > maxFunding) {
      console.log('\nNo action taken - funding outside target range.');

      if (durationHours === Infinity) {
        console.log('Exiting. Use --duration to run continuous monitoring.');
        return;
      }
    }

    // Execute entry if conditions met
    let position: FundingPosition | null = null;

    if (absAnnualized >= minFunding && absAnnualized <= maxFunding) {
      console.log(`\nOpening ${suggestedSide} position...`);

      const isBuy = !shouldGoShort;
      const response = await client.marketOrder(coin, isBuy, positionSize);

      if (response.status === 'ok' && response.response && typeof response.response === 'object') {
        const status = response.response.data.statuses[0];
        if (status?.filled) {
          const avgPrice = parseFloat(status.filled.avgPx);
          const filledSize = parseFloat(status.filled.totalSz);
          console.log(`  Entry filled: ${filledSize} ${coin} @ ${formatUsd(avgPrice)}`);

          position = {
            coin,
            side: shouldGoShort ? 'short' : 'long',
            size: filledSize,
            entryPrice: avgPrice,
            entryFunding: annualizedFunding,
            entryTime: new Date(),
          };
        } else if (status?.error) {
          console.log(`  Entry failed: ${status.error}`);
        }
      } else {
        console.log(`  Entry failed: ${typeof response.response === 'string' ? response.response : 'Unknown error'}`);
      }
    }

    // Monitoring loop
    if (durationHours !== Infinity || position) {
      const endTime = durationHours === Infinity ? Infinity : Date.now() + durationHours * 3600 * 1000;
      const checkInterval = checkIntervalMins * 60 * 1000;

      console.log(`\nMonitoring funding rates...`);
      console.log(`(Press Ctrl+C to exit)\n`);

      let totalFundingCollected = 0;
      let lastCheck = Date.now();

      while (Date.now() < endTime) {
        await sleep(checkInterval);

        // Get updated funding
        const newMeta = await client.getMetaAndAssetCtxs();
        const newAssetCtx = newMeta.assetCtxs[assetIndex];
        const newHourlyFunding = parseFloat(newAssetCtx.funding);
        const newAnnualized = annualizeFundingRate(newHourlyFunding) * 100;
        const newMids = await client.getAllMids();
        const newPrice = parseFloat(newMids[coin]);

        const timeElapsed = (Date.now() - lastCheck) / 3600000; // hours
        lastCheck = Date.now();

        console.log(`[${new Date().toLocaleTimeString()}] ${coin}: ${newAnnualized.toFixed(2)}% APR, Price: ${formatUsd(newPrice)}`);

        if (position) {
          // Calculate funding collected
          const fundingCollected = Math.abs(newHourlyFunding) * position.size * newPrice * timeElapsed;
          totalFundingCollected += fundingCollected;

          // Calculate PnL
          const pricePnl = position.side === 'long'
            ? (newPrice - position.entryPrice) * position.size
            : (position.entryPrice - newPrice) * position.size;
          const totalPnl = pricePnl + totalFundingCollected;

          console.log(`  Position: ${position.side.toUpperCase()} ${position.size.toFixed(6)} @ ${formatUsd(position.entryPrice)}`);
          console.log(`  Price PnL: ${formatUsd(pricePnl)}, Funding: ${formatUsd(totalFundingCollected)}, Total: ${formatUsd(totalPnl)}`);

          // Check if we should close
          const shouldClose =
            (position.side === 'short' && newAnnualized < closeAt) ||
            (position.side === 'long' && newAnnualized > -closeAt);

          if (shouldClose) {
            console.log(`\n  Funding dropped below ${closeAt}%, closing position...`);

            const closeIsBuy = position.side === 'short';
            const closeResponse = await client.marketOrder(coin, closeIsBuy, position.size);

            if (closeResponse.status === 'ok' && closeResponse.response && typeof closeResponse.response === 'object') {
              const closeStatus = closeResponse.response.data.statuses[0];
              if (closeStatus?.filled) {
                const exitPrice = parseFloat(closeStatus.filled.avgPx);
                console.log(`  Closed @ ${formatUsd(exitPrice)}`);
                console.log(`\n  === Position Summary ===`);
                console.log(`  Entry:    ${formatUsd(position.entryPrice)}`);
                console.log(`  Exit:     ${formatUsd(exitPrice)}`);
                console.log(`  Price PnL: ${formatUsd(pricePnl)}`);
                console.log(`  Funding:   ${formatUsd(totalFundingCollected)}`);
                console.log(`  Total PnL: ${formatUsd(totalPnl)}`);
                position = null;
              }
            }
          }
        } else {
          // No position - check if we should enter
          const absNewAnnualized = Math.abs(newAnnualized);
          if (absNewAnnualized >= minFunding && absNewAnnualized <= maxFunding) {
            const enterShort = newAnnualized > 0;
            const enterSide = enterShort ? 'SHORT' : 'LONG';
            console.log(`  Funding opportunity: ${enterSide} at ${absNewAnnualized.toFixed(2)}% APR`);

            const enterIsBuy = !enterShort;
            const currentSize = notionalSize / newPrice;
            const response = await client.marketOrder(coin, enterIsBuy, currentSize);

            if (response.status === 'ok' && response.response && typeof response.response === 'object') {
              const status = response.response.data.statuses[0];
              if (status?.filled) {
                position = {
                  coin,
                  side: enterShort ? 'short' : 'long',
                  size: parseFloat(status.filled.totalSz),
                  entryPrice: parseFloat(status.filled.avgPx),
                  entryFunding: newAnnualized,
                  entryTime: new Date(),
                };
                console.log(`  Entered ${enterSide} ${position.size.toFixed(6)} @ ${formatUsd(position.entryPrice)}`);
              }
            }
          }
        }

        console.log('');
      }

      // Close any remaining position at end of duration
      if (position) {
        console.log(`\nDuration ended. Closing position...`);
        const closeIsBuy = position.side === 'short';
        await client.marketOrder(coin, closeIsBuy, position.size);
      }
    }

  } catch (error) {
    console.error('Error:', error);
    process.exit(1);
  }
}

main();
```

### scripts/strategies/grid.ts

```typescript
#!/usr/bin/env npx tsx
// Grid Trading Strategy - Place orders at multiple price levels

import { getClient } from '../core/client.js';
import { formatUsd, parseArgs, sleep } from '../core/utils.js';

function printUsage() {
  console.log(`
Open Broker - Grid Trading
==========================

Place buy and sell orders across a price range. Profits from price oscillations
within the range by buying low and selling high repeatedly.

Usage:
  npx tsx scripts/strategies/grid.ts --coin <COIN> --lower <PRICE> --upper <PRICE> --grids <N> --size <SIZE>

Options:
  --coin          Asset to trade (e.g., ETH, BTC)
  --lower         Lower bound of grid (price)
  --upper         Upper bound of grid (price)
  --grids         Number of grid levels (default: 10)
  --size          Size per grid in base asset
  --total-size    OR total size to distribute across grids
  --mode          Grid mode: neutral, long, short (default: neutral)
  --refresh       Refresh interval in seconds to rebalance grid (default: 60)
  --duration      How long to run in hours (default: runs until stopped)
  --dry           Dry run - show grid plan without placing orders

Grid Modes:
  neutral   Place both buys below and sells above current price
  long      Only place buy orders (accumulation grid)
  short     Only place sell orders (distribution grid)

Examples:
  # ETH grid between $3000-$4000 with 10 levels, 0.1 ETH per level
  npx tsx scripts/strategies/grid.ts --coin ETH --lower 3000 --upper 4000 --grids 10 --size 0.1

  # BTC accumulation grid (buys only)
  npx tsx scripts/strategies/grid.ts --coin BTC --lower 90000 --upper 100000 --grids 5 --size 0.01 --mode long

  # Preview grid setup
  npx tsx scripts/strategies/grid.ts --coin ETH --lower 3000 --upper 4000 --grids 10 --size 0.1 --dry

How it Works:
  1. Calculates price levels evenly spaced between lower and upper bounds
  2. Places buy orders at levels below current price
  3. Places sell orders at levels above current price
  4. Monitors fills and replaces filled orders on the opposite side
  5. Continues until duration ends or manually stopped
`);
}

interface GridLevel {
  price: number;
  side: 'buy' | 'sell';
  size: number;
  oid?: number;
  status: 'pending' | 'open' | 'filled' | 'cancelled';
}

interface GridState {
  levels: GridLevel[];
  totalBuys: number;
  totalSells: number;
  realizedPnl: number;
  avgBuyPrice: number;
  avgSellPrice: number;
}

async function main() {
  const args = parseArgs(process.argv.slice(2));

  const coin = args.coin as string;
  const lower = parseFloat(args.lower as string);
  const upper = parseFloat(args.upper as string);
  const grids = args.grids ? parseInt(args.grids as string) : 10;
  const sizePerGrid = args.size ? parseFloat(args.size as string) : undefined;
  const totalSize = args['total-size'] ? parseFloat(args['total-size'] as string) : undefined;
  const mode = (args.mode as string) || 'neutral';
  const refreshInterval = args.refresh ? parseInt(args.refresh as string) : 60;
  const durationHours = args.duration ? parseFloat(args.duration as string) : Infinity;
  const dryRun = args.dry as boolean;

  if (!coin || isNaN(lower) || isNaN(upper) || (!sizePerGrid && !totalSize)) {
    printUsage();
    process.exit(1);
  }

  if (lower >= upper) {
    console.error('Error: --lower must be less than --upper');
    process.exit(1);
  }

  if (!['neutral', 'long', 'short'].includes(mode)) {
    console.error('Error: --mode must be "neutral", "long", or "short"');
    process.exit(1);
  }

  const size = sizePerGrid || (totalSize! / grids);

  const client = getClient();

  if (args.verbose) {
    client.verbose = true;
  }

  console.log('Open Broker - Grid Trading');
  console.log('==========================\n');

  try {
    const mids = await client.getAllMids();
    const midPrice = parseFloat(mids[coin]);
    if (!midPrice) {
      console.error(`Error: No market data for ${coin}`);
      process.exit(1);
    }

    // Calculate grid levels
    const gridSpacing = (upper - lower) / (grids - 1);
    const levels: GridLevel[] = [];

    for (let i = 0; i < grids; i++) {
      const price = lower + gridSpacing * i;
      let side: 'buy' | 'sell';

      if (mode === 'long') {
        side = 'buy';
      } else if (mode === 'short') {
        side = 'sell';
      } else {
        // Neutral: buys below mid, sells above mid
        side = price < midPrice ? 'buy' : 'sell';
      }

      levels.push({
        price,
        side,
        size,
        status: 'pending',
      });
    }

    const buyLevels = levels.filter(l => l.side === 'buy');
    const sellLevels = levels.filter(l => l.side === 'sell');
    const totalNotional = levels.reduce((sum, l) => sum + l.price * l.size, 0);

    console.log('Grid Configuration');
    console.log('------------------');
    console.log(`Coin:           ${coin}`);
    console.log(`Current Price:  ${formatUsd(midPrice)}`);
    console.log(`Range:          ${formatUsd(lower)} - ${formatUsd(upper)}`);
    console.log(`Grid Spacing:   ${formatUsd(gridSpacing)} (${((gridSpacing / midPrice) * 100).toFixed(2)}%)`);
    console.log(`Grid Levels:    ${grids}`);
    console.log(`Size/Level:     ${size} ${coin}`);
    console.log(`Total Size:     ${size * grids} ${coin}`);
    console.log(`Total Notional: ~${formatUsd(totalNotional)}`);
    console.log(`Mode:           ${mode.toUpperCase()}`);
    console.log(`Buy Orders:     ${buyLevels.length}`);
    console.log(`Sell Orders:    ${sellLevels.length}`);

    console.log('\nGrid Levels');
    console.log('-----------');
    for (let i = levels.length - 1; i >= 0; i--) {
      const level = levels[i];
      const marker = Math.abs(level.price - midPrice) < gridSpacing / 2 ? ' <-- current' : '';
      const sideLabel = level.side === 'buy' ? 'BUY ' : 'SELL';
      console.log(`  ${sideLabel} @ ${formatUsd(level.price)} (${size} ${coin})${marker}`);
    }

    // Profit estimation
    const profitPerRoundTrip = gridSpacing * size;
    console.log('\nProfit Estimation (per round trip)');
    console.log('-----------------------------------');
    console.log(`Profit/Grid:    ${formatUsd(profitPerRoundTrip)}`);
    console.log(`If all grids:   ${formatUsd(profitPerRoundTrip * (grids - 1))}`);

    if (dryRun) {
      console.log('\n--- Dry run complete ---');
      return;
    }

    // Place initial orders
    console.log('\nPlacing grid orders...\n');

    const state: GridState = {
      levels,
      totalBuys: 0,
      totalSells: 0,
      realizedPnl: 0,
      avgBuyPrice: 0,
      avgSellPrice: 0,
    };

    for (const level of levels) {
      // Skip levels too close to current price (within 0.1%)
      const distance = Math.abs(level.price - midPrice) / midPrice;
      if (distance < 0.001) {
        console.log(`  Skipping level @ ${formatUsd(level.price)} (too close to current price)`);
        level.status = 'cancelled';
        continue;
      }

      const response = await client.limitOrder(
        coin,
        level.side === 'buy',
        level.size,
        level.price,
        'Gtc',
        false
      );

      if (response.status === 'ok' && response.response && typeof response.response === 'object') {
        const status = response.response.data.statuses[0];
        if (status?.resting) {
          level.oid = status.resting.oid;
          level.status = 'open';
          console.log(`  ${level.side.toUpperCase()} @ ${formatUsd(level.price)} - OID: ${level.oid}`);
        } else if (status?.filled) {
          level.status = 'filled';
          const fillPrice = parseFloat(status.filled.avgPx);
          console.log(`  ${level.side.toUpperCase()} @ ${formatUsd(level.price)} - FILLED @ ${formatUsd(fillPrice)}`);

          // Track for PnL
          if (level.side === 'buy') {
            state.totalBuys += level.size;
            state.avgBuyPrice = ((state.avgBuyPrice * (state.totalBuys - level.size)) + (fillPrice * level.size)) / state.totalBuys;
          } else {
            state.totalSells += level.size;
            state.avgSellPrice = ((state.avgSellPrice * (state.totalSells - level.size)) + (fillPrice * level.size)) / state.totalSells;
          }
        } else if (status?.error) {
          level.status = 'cancelled';
          console.log(`  ${level.side.toUpperCase()} @ ${formatUsd(level.price)} - ERROR: ${status.error}`);
        }
      } else {
        level.status = 'cancelled';
        console.log(`  ${level.side.toUpperCase()} @ ${formatUsd(level.price)} - FAILED`);
      }

      await sleep(100); // Small delay between orders
    }

    const openOrders = levels.filter(l => l.status === 'open').length;
    console.log(`\nGrid initialized with ${openOrders} open orders.`);

    // Monitoring loop
    if (durationHours !== Infinity) {
      const endTime = Date.now() + durationHours * 3600 * 1000;

      console.log(`\nMonitoring grid for ${durationHours} hours...`);
      console.log(`(Press Ctrl+C to stop and cancel orders)\n`);

      // Handle graceful shutdown
      process.on('SIGINT', async () => {
        console.log('\n\nShutting down - cancelling all grid orders...');
        await cancelAllGridOrders(client, coin, state.levels);
        printSummary(state);
        process.exit(0);
      });

      while (Date.now() < endTime) {
        await sleep(refreshInterval * 1000);

        // Check for filled orders
        const openOrders = await client.getOpenOrders();
        const openOids = new Set(openOrders.filter(o => o.coin === coin).map(o => o.oid));

        for (const level of state.levels) {
          if (level.status === 'open' && level.oid && !openOids.has(level.oid)) {
            // Order was filled
            level.status = 'filled';
            console.log(`[${new Date().toLocaleTimeString()}] ${level.side.toUpperCase()} FILLED @ ${formatUsd(level.price)}`);

            // Update tracking
            if (level.side === 'buy') {
              state.totalBuys += level.size;
              state.avgBuyPrice = level.price;
            } else {
              state.totalSells += level.size;
              state.avgSellPrice = level.price;

              // Calculate realized PnL when we sell
              if (state.avgBuyPrice > 0) {
                const pnl = (level.price - state.avgBuyPrice) * level.size;
                state.realizedPnl += pnl;
              }
            }

            // Place opposite order at next level
            if (mode === 'neutral') {
              const oppositePrice = level.side === 'buy'
                ? level.price + gridSpacing
                : level.price - gridSpacing;

              if (oppositePrice >= lower && oppositePrice <= upper) {
                const oppositeSide = level.side === 'buy' ? 'sell' : 'buy';
                const response = await client.limitOrder(
                  coin,
                  oppositeSide === 'buy',
                  level.size,
                  oppositePrice,
                  'Gtc',
                  false
                );

                if (response.status === 'ok' && response.response && typeof response.response === 'object') {
                  const status = response.response.data.statuses[0];
                  if (status?.resting) {
                    // Add new level
                    const newLevel: GridLevel = {
                      price: oppositePrice,
                      side: oppositeSide,
                      size: level.size,
                      oid: status.resting.oid,
                      status: 'open',
                    };
                    state.levels.push(newLevel);
                    console.log(`  -> Placed ${oppositeSide.toUpperCase()} @ ${formatUsd(oppositePrice)} (OID: ${newLevel.oid})`);
                  }
                }
              }
            }
          }
        }

        // Status update
        const currentOpen = state.levels.filter(l => l.status === 'open').length;
        const currentFilled = state.levels.filter(l => l.status === 'filled').length;
        const newMid = parseFloat((await client.getAllMids())[coin]);
        console.log(`[${new Date().toLocaleTimeString()}] Price: ${formatUsd(newMid)} | Open: ${currentOpen} | Filled: ${currentFilled} | PnL: ${formatUsd(state.realizedPnl)}`);
      }

      // End of duration - cancel remaining orders
      console.log('\nDuration ended. Cancelling remaining orders...');
      await cancelAllGridOrders(client, coin, state.levels);
      printSummary(state);
    } else {
      console.log(`\nGrid is running. Press Ctrl+C to stop and cancel orders.`);
      console.log(`Refresh interval: ${refreshInterval}s\n`);

      // Handle graceful shutdown
      process.on('SIGINT', async () => {
        console.log('\n\nShutting down - cancelling all grid orders...');
        await cancelAllGridOrders(client, coin, state.levels);
        printSummary(state);
        process.exit(0);
      });

      // Keep running
      while (true) {
        await sleep(refreshInterval * 1000);

        const openOrders = await client.getOpenOrders();
        const openOids = new Set(openOrders.filter(o => o.coin === coin).map(o => o.oid));
        const currentOpen = state.levels.filter(l => l.status === 'open' && l.oid && openOids.has(l.oid)).length;
        const newMid = parseFloat((await client.getAllMids())[coin]);

        console.log(`[${new Date().toLocaleTimeString()}] Price: ${formatUsd(newMid)} | Open orders: ${currentOpen} | PnL: ${formatUsd(state.realizedPnl)}`);
      }
    }

  } catch (error) {
    console.error('Error:', error);
    process.exit(1);
  }
}

async function cancelAllGridOrders(
  client: ReturnType<typeof getClient>,
  coin: string,
  levels: GridLevel[]
): Promise<void> {
  for (const level of levels) {
    if (level.status === 'open' && level.oid) {
      try {
        await client.cancel(coin, level.oid);
        level.status = 'cancelled';
        console.log(`  Cancelled ${level.side.toUpperCase()} @ ${formatUsd(level.price)}`);
      } catch {
        // Ignore errors - order may have been filled
      }
    }
  }
}

function printSummary(state: GridState): void {
  console.log('\n========== Grid Summary ==========');
  console.log(`Total Buys:     ${state.totalBuys.toFixed(6)}`);
  console.log(`Total Sells:    ${state.totalSells.toFixed(6)}`);
  console.log(`Avg Buy Price:  ${state.avgBuyPrice > 0 ? formatUsd(state.avgBuyPrice) : 'N/A'}`);
  console.log(`Avg Sell Price: ${state.avgSellPrice > 0 ? formatUsd(state.avgSellPrice) : 'N/A'}`);
  console.log(`Realized PnL:   ${formatUsd(state.realizedPnl)}`);
  console.log(`Net Position:   ${(state.totalBuys - state.totalSells).toFixed(6)}`);
}

main();
```

### scripts/strategies/mm-maker.ts

```typescript
#!/usr/bin/env npx tsx
// Maker-Only Market Making - Always provide liquidity, never take

import { getClient } from '../core/client.js';
import { formatUsd, parseArgs, sleep } from '../core/utils.js';

function printUsage() {
  console.log(`
Open Broker - Maker-Only Market Making
======================================

Provide liquidity using ALO (Add Liquidity Only) orders that are REJECTED
if they would cross the spread. This guarantees you always earn maker rebates
(~0.3 bps) instead of paying taker fees.

Usage:
  npx tsx scripts/strategies/mm-maker.ts --coin <COIN> --size <SIZE> --offset <BPS>

Options:
  --coin          Asset to market make (e.g., ETH, BTC)
  --size          Order size on each side (in base asset)
  --offset        Offset from best bid/ask in bps (default: 1)
  --max-position  Maximum net position (default: 3x size)
  --skew-factor   How aggressively to skew for inventory (default: 2.0)
  --refresh       Refresh interval in milliseconds (default: 2000)
  --duration      How long to run in minutes (default: infinite)
  --dry           Dry run - show setup without trading

How ALO Works:
  - ALO = Add Liquidity Only (post-only)
  - Orders are REJECTED if they would immediately match
  - You ALWAYS earn maker rebate (~0.3 bps) instead of paying taker fee
  - Guarantees you're providing liquidity, not taking it

Pricing Strategy:
  - Reads actual order book (best bid/ask) not just mid price
  - Places bid at: bestBid - offset (or bestBid if joining)
  - Places ask at: bestAsk + offset (or bestAsk if joining)
  - Skews prices based on inventory to stay neutral

Examples:
  # Market make HYPE with 1 bps offset from best bid/ask
  npx tsx scripts/strategies/mm-maker.ts --coin HYPE --size 1 --offset 1

  # Wider offset for volatile assets
  npx tsx scripts/strategies/mm-maker.ts --coin ETH --size 0.1 --offset 2 --max-position 0.5

  # Preview setup
  npx tsx scripts/strategies/mm-maker.ts --coin HYPE --size 1 --offset 1 --dry

Fee Structure (Hyperliquid):
  - Taker fee: ~2.5 bps (you PAY)
  - Maker rebate: ~0.3 bps (you EARN)
  - By using ALO only, you always earn the rebate!
`);
}

interface Quote {
  side: 'bid' | 'ask';
  price: number;
  size: number;
  oid?: number;
  placedAt: number;
}

interface MmState {
  bid: Quote | null;
  ask: Quote | null;
  lastBidFill: number;
  lastAskFill: number;
  totalBought: number;
  totalSold: number;
  totalBuyCost: number;
  totalSellRevenue: number;
  roundTrips: number;
  rejections: number;
}

async function main() {
  const args = parseArgs(process.argv.slice(2));

  const coin = args.coin as string;
  const size = parseFloat(args.size as string);
  const offsetBps = args.offset ? parseFloat(args.offset as string) : 1;
  const maxPosition = args['max-position'] ? parseFloat(args['max-position'] as string) : size * 3;
  const skewFactor = args['skew-factor'] ? parseFloat(args['skew-factor'] as string) : 2.0;
  const refreshMs = args.refresh ? parseInt(args.refresh as string) : 2000;
  const durationMins = args.duration ? parseFloat(args.duration as string) : Infinity;
  const dryRun = args.dry as boolean;

  if (!coin || isNaN(size)) {
    printUsage();
    process.exit(1);
  }

  const client = getClient();

  if (args.verbose) {
    client.verbose = true;
  }

  console.log('Open Broker - Maker-Only MM');
  console.log('===========================\n');

  try {
    // Get order book
    const book = await client.getL2Book(coin);

    if (book.bestBid === 0 || book.bestAsk === 0) {
      console.error(`Error: No order book for ${coin}`);
      process.exit(1);
    }

    const offsetFraction = offsetBps / 10000;
    const bidPrice = book.bestBid * (1 - offsetFraction);
    const askPrice = book.bestAsk * (1 + offsetFraction);
    const notionalPerSide = size * book.midPrice;

    console.log('Strategy Configuration');
    console.log('----------------------');
    console.log(`Coin:              ${coin}`);
    console.log(`Order Size:        ${size} ${coin}`);
    console.log(`Notional/Side:     ${formatUsd(notionalPerSide)}`);
    console.log(`Offset:            ${offsetBps} bps`);
    console.log(`Max Position:      ±${maxPosition} ${coin}`);
    console.log(`Skew Factor:       ${skewFactor}x`);
    console.log(`Refresh:           ${refreshMs}ms`);
    console.log(`\nCurrent Order Book:`);
    console.log(`  Best Bid:        ${formatUsd(book.bestBid)}`);
    console.log(`  Best Ask:        ${formatUsd(book.bestAsk)}`);
    console.log(`  Mid Price:       ${formatUsd(book.midPrice)}`);
    console.log(`  Spread:          ${book.spreadBps.toFixed(2)} bps`);
    console.log(`\nQuote Prices (at neutral):`);
    console.log(`  Our Bid:         ${formatUsd(bidPrice)} (${offsetBps} bps below best)`);
    console.log(`  Our Ask:         ${formatUsd(askPrice)} (${offsetBps} bps above best)`);
    console.log(`\nOrder Type: ALO (Add Liquidity Only)`);
    console.log(`  - Orders rejected if they would cross`);
    console.log(`  - Guarantees maker rebate (~0.3 bps)`);

    if (dryRun) {
      console.log('\n--- Dry run complete ---');
      return;
    }

    console.log('\nStarting maker-only MM...\n');

    const state: MmState = {
      bid: null,
      ask: null,
      lastBidFill: 0,
      lastAskFill: 0,
      totalBought: 0,
      totalSold: 0,
      totalBuyCost: 0,
      totalSellRevenue: 0,
      roundTrips: 0,
      rejections: 0,
    };

    const endTime = durationMins === Infinity ? Infinity : Date.now() + durationMins * 60 * 1000;

    // Handle graceful shutdown
    let shuttingDown = false;
    process.on('SIGINT', async () => {
      if (shuttingDown) return;
      shuttingDown = true;
      console.log('\n\nShutting down - cancelling quotes...');
      await cancelQuotes(client, coin, state);
      await printSummary(client, coin, state);
      process.exit(0);
    });

    let lastLogTime = 0;

    while (Date.now() < endTime && !shuttingDown) {
      const now = Date.now();

      // Get fresh order book
      const freshBook = await client.getL2Book(coin);

      // Get actual position from exchange
      const userState = await client.getUserState();
      const position = userState.assetPositions.find(p => p.position.coin === coin);
      const actualPosition = position ? parseFloat(position.position.szi) : 0;

      // Get our open orders
      const openOrders = await client.getOpenOrders();
      const ourOrders = openOrders.filter(o => o.coin === coin);
      const openOids = new Set(ourOrders.map(o => o.oid));

      // Check for bid fill
      if (state.bid && state.bid.oid && !openOids.has(state.bid.oid)) {
        const fillPrice = state.bid.price;
        state.totalBought += state.bid.size;
        state.totalBuyCost += fillPrice * state.bid.size;
        state.lastBidFill = now;
        console.log(`[${new Date().toLocaleTimeString()}] BID FILLED @ ${formatUsd(fillPrice)} | Pos: ${actualPosition.toFixed(4)} | +rebate`);
        state.bid = null;
      }

      // Check for ask fill
      if (state.ask && state.ask.oid && !openOids.has(state.ask.oid)) {
        const fillPrice = state.ask.price;
        state.totalSold += state.ask.size;
        state.totalSellRevenue += fillPrice * state.ask.size;
        state.lastAskFill = now;
        state.roundTrips += 0.5;
        console.log(`[${new Date().toLocaleTimeString()}] ASK FILLED @ ${formatUsd(fillPrice)} | Pos: ${actualPosition.toFixed(4)} | +rebate`);
        state.ask = null;
      }

      // Calculate inventory-based skew
      const inventoryRatio = Math.max(-1, Math.min(1, actualPosition / maxPosition));

      // Determine if we should quote each side
      const shouldBid = actualPosition < maxPosition;
      const shouldAsk = actualPosition > -maxPosition;

      // Calculate skewed prices relative to order book
      // When long: bid further from best (wider), ask closer to best (tighter)
      // When short: bid closer to best (tighter), ask further from best (wider)
      const bidSkewMult = 1 + inventoryRatio * skewFactor;
      const askSkewMult = 1 - inventoryRatio * skewFactor;

      const targetBidPrice = freshBook.bestBid * (1 - offsetFraction * Math.max(0.1, bidSkewMult));
      const targetAskPrice = freshBook.bestAsk * (1 + offsetFraction * Math.max(0.1, askSkewMult));

      // CRITICAL: Ensure we don't cross the spread
      // Our bid must be BELOW the best ask
      // Our ask must be ABOVE the best bid
      const safeBidPrice = Math.min(targetBidPrice, freshBook.bestAsk * 0.9999);
      const safeAskPrice = Math.max(targetAskPrice, freshBook.bestBid * 1.0001);

      // Cancel stale quotes
      if (state.bid && state.bid.oid) {
        const bidDrift = Math.abs(state.bid.price - safeBidPrice) / freshBook.midPrice;
        if (bidDrift > 0.0005 || !shouldBid) {
          try {
            await client.cancel(coin, state.bid.oid);
          } catch {
            // May have been filled
          }
          state.bid = null;
        }
      }

      if (state.ask && state.ask.oid) {
        const askDrift = Math.abs(state.ask.price - safeAskPrice) / freshBook.midPrice;
        if (askDrift > 0.0005 || !shouldAsk) {
          try {
            await client.cancel(coin, state.ask.oid);
          } catch {
            // May have been filled
          }
          state.ask = null;
        }
      }

      // Place new bid using ALO
      if (shouldBid && !state.bid) {
        // Double check: our bid must be below the best ask
        if (safeBidPrice < freshBook.bestAsk) {
          const response = await client.limitOrder(coin, true, size, safeBidPrice, 'Alo', false);

          if (response.status === 'ok' && response.response && typeof response.response === 'object') {
            const status = response.response.data.statuses[0];
            if (status?.resting) {
              state.bid = {
                side: 'bid',
                price: safeBidPrice,
                size,
                oid: status.resting.oid,
                placedAt: now,
              };
            } else if (status?.error) {
              // ALO rejection - order would have crossed
              state.rejections++;
              if (state.rejections % 10 === 1) {
                console.log(`[${new Date().toLocaleTimeString()}] ALO bid rejected (would cross) - this is expected`);
              }
            }
          }
        }
      }

      // Place new ask using ALO
      if (shouldAsk && !state.ask) {
        // Double check: our ask must be above the best bid
        if (safeAskPrice > freshBook.bestBid) {
          const response = await client.limitOrder(coin, false, size, safeAskPrice, 'Alo', false);

          if (response.status === 'ok' && response.response && typeof response.response === 'object') {
            const status = response.response.data.statuses[0];
            if (status?.resting) {
              state.ask = {
                side: 'ask',
                price: safeAskPrice,
                size,
                oid: status.resting.oid,
                placedAt: now,
              };
            } else if (status?.error) {
              // ALO rejection - order would have crossed
              state.rejections++;
              if (state.rejections % 10 === 1) {
                console.log(`[${new Date().toLocaleTimeString()}] ALO ask rejected (would cross) - this is expected`);
              }
            }
          }
        }
      }

      // Periodic status log
      if (now - lastLogTime > 30000) {
        const bidStatus = state.bid ? formatUsd(state.bid.price) : (shouldBid ? 'placing...' : 'at max long');
        const askStatus = state.ask ? formatUsd(state.ask.price) : (shouldAsk ? 'placing...' : 'at max short');
        const realizedPnl = state.totalSellRevenue - state.totalBuyCost;
        const skewPct = (inventoryRatio * 100).toFixed(1);

        console.log(`[${new Date().toLocaleTimeString()}] Book: ${formatUsd(freshBook.bestBid)}/${formatUsd(freshBook.bestAsk)} (${freshBook.spreadBps.toFixed(1)}bps) | Bid: ${bidStatus} | Ask: ${askStatus} | Pos: ${actualPosition.toFixed(4)} (${skewPct}%) | PnL: ${formatUsd(realizedPnl)} | Rej: ${state.rejections}`);
        lastLogTime = now;
      }

      await sleep(refreshMs);
    }

    // End of duration
    if (!shuttingDown) {
      console.log('\nDuration ended. Cancelling quotes...');
      await cancelQuotes(client, coin, state);
      await printSummary(client, coin, state);
    }

  } catch (error) {
    console.error('Error:', error);
    process.exit(1);
  }
}

async function cancelQuotes(
  client: ReturnType<typeof getClient>,
  coin: string,
  state: MmState
): Promise<void> {
  if (state.bid && state.bid.oid) {
    try {
      await client.cancel(coin, state.bid.oid);
      console.log(`  Cancelled bid @ ${formatUsd(state.bid.price)}`);
    } catch {
      // Ignore
    }
  }
  if (state.ask && state.ask.oid) {
    try {
      await client.cancel(coin, state.ask.oid);
      console.log(`  Cancelled ask @ ${formatUsd(state.ask.price)}`);
    } catch {
      // Ignore
    }
  }
}

async function printSummary(
  client: ReturnType<typeof getClient>,
  coin: string,
  state: MmState
): Promise<void> {
  // Get final position and price
  const userState = await client.getUserState();
  const position = userState.assetPositions.find(p => p.position.coin === coin);
  const finalPosition = position ? parseFloat(position.position.szi) : 0;

  const book = await client.getL2Book(coin);
  const currentMid = book.midPrice;

  const inventoryValue = finalPosition * currentMid;
  const realizedPnl = state.totalSellRevenue - state.totalBuyCost;

  // Estimate rebates earned (0.3 bps per side)
  const totalVolume = state.totalBuyCost + state.totalSellRevenue;
  const estimatedRebates = totalVolume * 0.00003; // 0.3 bps

  // Calculate inventory PnL
  let inventoryPnl = 0;
  if (finalPosition > 0 && state.totalBought > 0) {
    const avgBuyPrice = state.totalBuyCost / state.totalBought;
    inventoryPnl = (currentMid - avgBuyPrice) * finalPosition;
  } else if (finalPosition < 0 && state.totalSold > 0) {
    const avgSellPrice = state.totalSellRevenue / state.totalSold;
    inventoryPnl = (avgSellPrice - currentMid) * Math.abs(finalPosition);
  }

  console.log('\n========== Maker MM Summary ==========');
  console.log(`Total Bought:    ${state.totalBought.toFixed(6)} ${coin}`);
  console.log(`Total Sold:      ${state.totalSold.toFixed(6)} ${coin}`);
  console.log(`Final Position:  ${finalPosition.toFixed(6)} ${coin}`);
  console.log(`Inventory Value: ${formatUsd(inventoryValue)}`);
  console.log(`Round Trips:     ${state.roundTrips.toFixed(1)}`);
  console.log(`ALO Rejections:  ${state.rejections}`);
  console.log(`Realized PnL:    ${formatUsd(realizedPnl)}`);
  console.log(`Est. Rebates:    ${formatUsd(estimatedRebates)} (0.3bps on ${formatUsd(totalVolume)})`);
  console.log(`Inventory PnL:   ${formatUsd(inventoryPnl)}`);
  console.log(`Total PnL:       ${formatUsd(realizedPnl + inventoryPnl + estimatedRebates)}`);

  if (Math.abs(finalPosition) > 0.0001) {
    console.log(`\n  You have an open position of ${finalPosition.toFixed(6)} ${coin}`);
    console.log(`   Close it manually if desired.`);
  }
}

main();
```

### scripts/strategies/mm-spread.ts

```typescript
#!/usr/bin/env npx tsx
// Simple Market Making - Place bid/ask quotes around mid price with inventory management

import { getClient } from '../core/client.js';
import { formatUsd, parseArgs, sleep } from '../core/utils.js';

function printUsage() {
  console.log(`
Open Broker - Market Making Spread
==================================

Place bid and ask orders around the mid price, earning the spread when both sides fill.
Includes inventory management to stay neutral and avoid directional drift.

Usage:
  npx tsx scripts/strategies/mm-spread.ts --coin <COIN> --size <SIZE> --spread <BPS>

Options:
  --coin          Asset to market make (e.g., ETH, BTC)
  --size          Order size on each side (in base asset)
  --spread        Spread in bps from mid (e.g., 10 = 0.1% each side)
  --skew-factor   How aggressively to skew for inventory (default: 2.0)
  --refresh       Refresh interval in milliseconds (default: 2000)
  --max-position  Maximum net position before stopping that side (default: 3x size)
  --cooldown      Cooldown after fill before same-side quote (ms, default: 5000)
  --duration      How long to run in minutes (default: runs until stopped)
  --dry           Dry run - show strategy parameters without trading

Inventory Management:
  The strategy automatically skews quotes based on inventory to stay neutral:
  - If LONG: Bid is wider (less aggressive), Ask is tighter (more aggressive)
  - If SHORT: Bid is tighter (more aggressive), Ask is wider (less aggressive)
  - At max position: Stops quoting that side entirely

Examples:
  # Market make ETH with 0.1 size, 10bps spread
  npx tsx scripts/strategies/mm-spread.ts --coin ETH --size 0.1 --spread 10

  # Tighter position limit and faster cooldown
  npx tsx scripts/strategies/mm-spread.ts --coin BTC --size 0.01 --spread 5 --max-position 0.03 --cooldown 3000

  # Preview setup
  npx tsx scripts/strategies/mm-spread.ts --coin SOL --size 10 --spread 15 --dry

Risks:
  - Adverse selection: getting picked off by informed traders
  - Inventory risk: accumulating position during directional moves
  - Use smaller --max-position for volatile assets
`);
}

interface Quote {
  side: 'bid' | 'ask';
  price: number;
  size: number;
  oid?: number;
  placedAt: number;
}

interface MmState {
  bid: Quote | null;
  ask: Quote | null;
  lastBidFill: number;
  lastAskFill: number;
  totalBought: number;
  totalSold: number;
  totalBuyCost: number;
  totalSellRevenue: number;
  roundTrips: number;
}

async function main() {
  const args = parseArgs(process.argv.slice(2));

  const coin = args.coin as string;
  const size = parseFloat(args.size as string);
  const spreadBps = parseFloat(args.spread as string);
  const skewFactor = args['skew-factor'] ? parseFloat(args['skew-factor'] as string) : 2.0;
  const refreshMs = args.refresh ? parseInt(args.refresh as string) : 2000;
  const maxPosition = args['max-position'] ? parseFloat(args['max-position'] as string) : size * 3;
  const cooldownMs = args.cooldown ? parseInt(args.cooldown as string) : 5000;
  const durationMins = args.duration ? parseFloat(args.duration as string) : Infinity;
  const dryRun = args.dry as boolean;

  if (!coin || isNaN(size) || isNaN(spreadBps)) {
    printUsage();
    process.exit(1);
  }

  if (spreadBps < 1) {
    console.error('Error: --spread must be at least 1 bps');
    process.exit(1);
  }

  const client = getClient();

  if (args.verbose) {
    client.verbose = true;
  }

  console.log('Open Broker - Market Making');
  console.log('===========================\n');

  try {
    // Get fresh market data
    const mids = await client.getAllMids();
    const midPrice = parseFloat(mids[coin]);
    if (!midPrice) {
      console.error(`Error: No market data for ${coin}`);
      process.exit(1);
    }

    const baseSpread = spreadBps / 10000;
    const halfSpread = baseSpread / 2;
    const bidPrice = midPrice * (1 - halfSpread);
    const askPrice = midPrice * (1 + halfSpread);
    const notionalPerSide = size * midPrice;
    const profitPerRoundTrip = (askPrice - bidPrice) * size;

    console.log('Strategy Configuration');
    console.log('----------------------');
    console.log(`Coin:              ${coin}`);
    console.log(`Current Mid:       ${formatUsd(midPrice)}`);
    console.log(`Order Size:        ${size} ${coin}`);
    console.log(`Notional/Side:     ${formatUsd(notionalPerSide)}`);
    console.log(`Spread:            ${spreadBps} bps (${(spreadBps / 100).toFixed(2)}%)`);
    console.log(`Max Position:      ±${maxPosition} ${coin}`);
    console.log(`Skew Factor:       ${skewFactor}x`);
    console.log(`Cooldown:          ${cooldownMs}ms`);
    console.log(`Refresh:           ${refreshMs}ms`);
    console.log(`\nQuote Prices (at neutral):`);
    console.log(`  Bid: ${formatUsd(bidPrice)} (-${(halfSpread * 100).toFixed(3)}%)`);
    console.log(`  Ask: ${formatUsd(askPrice)} (+${(halfSpread * 100).toFixed(3)}%)`);
    console.log(`\nProfit/Round Trip: ${formatUsd(profitPerRoundTrip)}`);

    console.log(`\nInventory Skewing:`);
    console.log(`  When LONG:  Bid wider, Ask tighter (encourage selling)`);
    console.log(`  When SHORT: Bid tighter, Ask wider (encourage buying)`);

    if (dryRun) {
      console.log('\n--- Dry run complete ---');
      return;
    }

    console.log('\nStarting market making...\n');

    const state: MmState = {
      bid: null,
      ask: null,
      lastBidFill: 0,
      lastAskFill: 0,
      totalBought: 0,
      totalSold: 0,
      totalBuyCost: 0,
      totalSellRevenue: 0,
      roundTrips: 0,
    };

    const endTime = durationMins === Infinity ? Infinity : Date.now() + durationMins * 60 * 1000;

    // Handle graceful shutdown
    let shuttingDown = false;
    process.on('SIGINT', async () => {
      if (shuttingDown) return;
      shuttingDown = true;
      console.log('\n\nShutting down - cancelling quotes...');
      await cancelQuotes(client, coin, state);
      await printSummary(client, coin, state);
      process.exit(0);
    });

    let lastLogTime = 0;
    let iteration = 0;

    while (Date.now() < endTime && !shuttingDown) {
      iteration++;
      const now = Date.now();

      // Always get fresh mid price
      const freshMids = await client.getAllMids();
      const currentMid = parseFloat(freshMids[coin]);

      // Get actual position from exchange for ground truth
      const userState = await client.getUserState();
      const position = userState.assetPositions.find(p => p.position.coin === coin);
      const actualPosition = position ? parseFloat(position.position.szi) : 0;

      // Get our open orders
      const openOrders = await client.getOpenOrders();
      const ourOrders = openOrders.filter(o => o.coin === coin);
      const openOids = new Set(ourOrders.map(o => o.oid));

      // Check for bid fill
      if (state.bid && state.bid.oid && !openOids.has(state.bid.oid)) {
        const fillPrice = state.bid.price;
        state.totalBought += state.bid.size;
        state.totalBuyCost += fillPrice * state.bid.size;
        state.lastBidFill = now;
        console.log(`[${new Date().toLocaleTimeString()}] BID FILLED @ ${formatUsd(fillPrice)} | Position: ${actualPosition.toFixed(4)}`);
        state.bid = null;
      }

      // Check for ask fill
      if (state.ask && state.ask.oid && !openOids.has(state.ask.oid)) {
        const fillPrice = state.ask.price;
        state.totalSold += state.ask.size;
        state.totalSellRevenue += fillPrice * state.ask.size;
        state.lastAskFill = now;
        state.roundTrips += 0.5;
        console.log(`[${new Date().toLocaleTimeString()}] ASK FILLED @ ${formatUsd(fillPrice)} | Position: ${actualPosition.toFixed(4)}`);
        state.ask = null;
      }

      // Calculate inventory-based skew
      // Skew ranges from -1 (max short) to +1 (max long)
      const inventoryRatio = Math.max(-1, Math.min(1, actualPosition / maxPosition));

      // Skew the spread: positive inventory = wider bid, tighter ask
      const bidSkew = halfSpread * (1 + inventoryRatio * skewFactor);
      const askSkew = halfSpread * (1 - inventoryRatio * skewFactor);

      // Calculate skewed prices
      const skewedBidPrice = currentMid * (1 - Math.max(0.0001, bidSkew));
      const skewedAskPrice = currentMid * (1 + Math.max(0.0001, askSkew));

      // Determine if we should quote each side
      const bidCooldownOk = (now - state.lastBidFill) > cooldownMs;
      const askCooldownOk = (now - state.lastAskFill) > cooldownMs;
      const shouldBid = actualPosition < maxPosition && bidCooldownOk;
      const shouldAsk = actualPosition > -maxPosition && askCooldownOk;

      // Cancel stale quotes that have drifted too far from target
      if (state.bid && state.bid.oid) {
        const bidDrift = Math.abs(state.bid.price - skewedBidPrice) / currentMid;
        if (bidDrift > 0.001 || !shouldBid) { // 0.1% drift threshold
          try {
            await client.cancel(coin, state.bid.oid);
            state.bid = null;
          } catch {
            // Order may have been filled
            state.bid = null;
          }
        }
      }

      if (state.ask && state.ask.oid) {
        const askDrift = Math.abs(state.ask.price - skewedAskPrice) / currentMid;
        if (askDrift > 0.001 || !shouldAsk) { // 0.1% drift threshold
          try {
            await client.cancel(coin, state.ask.oid);
            state.ask = null;
          } catch {
            // Order may have been filled
            state.ask = null;
          }
        }
      }

      // Place new bid if needed
      if (shouldBid && !state.bid) {
        const response = await client.limitOrder(coin, true, size, skewedBidPrice, 'Gtc', false);

        if (response.status === 'ok' && response.response && typeof response.response === 'object') {
          const status = response.response.data.statuses[0];
          if (status?.resting) {
            state.bid = {
              side: 'bid',
              price: skewedBidPrice,
              size,
              oid: status.resting.oid,
              placedAt: now,
            };
          } else if (status?.filled) {
            // Filled immediately - unusual for a bid below mid
            const fillPrice = parseFloat(status.filled.avgPx);
            state.totalBought += size;
            state.totalBuyCost += fillPrice * size;
            state.lastBidFill = now;
            console.log(`[${new Date().toLocaleTimeString()}] BID FILLED IMMEDIATELY @ ${formatUsd(fillPrice)}`);
          }
        }
      }

      // Place new ask if needed
      if (shouldAsk && !state.ask) {
        const response = await client.limitOrder(coin, false, size, skewedAskPrice, 'Gtc', false);

        if (response.status === 'ok' && response.response && typeof response.response === 'object') {
          const status = response.response.data.statuses[0];
          if (status?.resting) {
            state.ask = {
              side: 'ask',
              price: skewedAskPrice,
              size,
              oid: status.resting.oid,
              placedAt: now,
            };
          } else if (status?.filled) {
            // Filled immediately - unusual for an ask above mid
            const fillPrice = parseFloat(status.filled.avgPx);
            state.totalSold += size;
            state.totalSellRevenue += fillPrice * size;
            state.lastAskFill = now;
            state.roundTrips += 0.5;
            console.log(`[${new Date().toLocaleTimeString()}] ASK FILLED IMMEDIATELY @ ${formatUsd(fillPrice)}`);
          }
        }
      }

      // Periodic status log
      if (now - lastLogTime > 30000) {
        const bidStatus = state.bid ? formatUsd(state.bid.price) : (shouldBid ? 'placing...' : 'paused');
        const askStatus = state.ask ? formatUsd(state.ask.price) : (shouldAsk ? 'placing...' : 'paused');
        const realizedPnl = state.totalSellRevenue - state.totalBuyCost;
        const skewPct = (inventoryRatio * 100).toFixed(1);

        console.log(`[${new Date().toLocaleTimeString()}] Mid: ${formatUsd(currentMid)} | Bid: ${bidStatus} | Ask: ${askStatus} | Pos: ${actualPosition.toFixed(4)} (skew: ${skewPct}%) | PnL: ${formatUsd(realizedPnl)}`);
        lastLogTime = now;
      }

      await sleep(refreshMs);
    }

    // End of duration
    if (!shuttingDown) {
      console.log('\nDuration ended. Cancelling quotes...');
      await cancelQuotes(client, coin, state);
      await printSummary(client, coin, state);
    }

  } catch (error) {
    console.error('Error:', error);
    process.exit(1);
  }
}

async function cancelQuotes(
  client: ReturnType<typeof getClient>,
  coin: string,
  state: MmState
): Promise<void> {
  if (state.bid && state.bid.oid) {
    try {
      await client.cancel(coin, state.bid.oid);
      console.log(`  Cancelled bid @ ${formatUsd(state.bid.price)}`);
    } catch {
      // Ignore
    }
  }
  if (state.ask && state.ask.oid) {
    try {
      await client.cancel(coin, state.ask.oid);
      console.log(`  Cancelled ask @ ${formatUsd(state.ask.price)}`);
    } catch {
      // Ignore
    }
  }
}

async function printSummary(
  client: ReturnType<typeof getClient>,
  coin: string,
  state: MmState
): Promise<void> {
  // Get final position and price
  const userState = await client.getUserState();
  const position = userState.assetPositions.find(p => p.position.coin === coin);
  const finalPosition = position ? parseFloat(position.position.szi) : 0;

  const mids = await client.getAllMids();
  const currentMid = parseFloat(mids[coin]);

  const inventoryValue = finalPosition * currentMid;
  const realizedPnl = state.totalSellRevenue - state.totalBuyCost;

  // Calculate inventory PnL
  let inventoryPnl = 0;
  if (finalPosition > 0 && state.totalBought > 0) {
    const avgBuyPrice = state.totalBuyCost / state.totalBought;
    inventoryPnl = (currentMid - avgBuyPrice) * finalPosition;
  } else if (finalPosition < 0 && state.totalSold > 0) {
    const avgSellPrice = state.totalSellRevenue / state.totalSold;
    inventoryPnl = (avgSellPrice - currentMid) * Math.abs(finalPosition);
  }

  console.log('\n========== MM Summary ==========');
  console.log(`Total Bought:    ${state.totalBought.toFixed(6)} ${coin}`);
  console.log(`Total Sold:      ${state.totalSold.toFixed(6)} ${coin}`);
  console.log(`Final Position:  ${finalPosition.toFixed(6)} ${coin}`);
  console.log(`Inventory Value: ${formatUsd(inventoryValue)}`);
  console.log(`Round Trips:     ${state.roundTrips.toFixed(1)}`);
  console.log(`Realized PnL:    ${formatUsd(realizedPnl)}`);
  console.log(`Inventory PnL:   ${formatUsd(inventoryPnl)}`);
  console.log(`Total PnL:       ${formatUsd(realizedPnl + inventoryPnl)}`);

  if (Math.abs(finalPosition) > 0.0001) {
    console.log(`\n⚠️  You have an open position of ${finalPosition.toFixed(6)} ${coin}`);
    console.log(`   Close it manually if desired.`);
  }
}

main();
```

### tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "ESNext",
    "moduleResolution": "bundler",
    "strict": true,
    "esModuleInterop": true,
    "skipLibCheck": true,
    "forceConsistentCasingInFileNames": true,
    "resolveJsonModule": true,
    "declaration": true,
    "declarationMap": true,
    "outDir": "./dist",
    "rootDir": "./scripts",
    "lib": ["ES2022"],
    "types": ["node"]
  },
  "include": ["scripts/**/*"],
  "exclude": ["node_modules", "dist"]
}
```

