---
name: 01xyz-developer
description: AI-powered 01.xyz exchange development skill for monitoring, trading strategies, and N1 blockchain integration. Covers REST API (FTX-inspired), Nord.ts SDK (@n1xyz/nord-ts), non-custodial trading patterns, and market making on Solana.
version: 1.0.0
author: OpenClaw Community
capabilities:
  - monitor-positions
  - track-orderbook
  - analyze-markets
  - fetch-funding-rates
  - read-only-integration
  - sdk-integration
  - risk-analysis
  - trading-automation
license: MIT
tags:
  - solana
  - defi
  - perp-trading
  - n1-blockchain
  - non-custodial
---

# 01.xyz Exchange Developer Skill

> Non-custodial perpetual futures on Solana. Built by traders, for traders.

## What this Skill is for

Use this Skill when the user asks for:

- **Market Monitoring**: Orderbook depth, mark prices, funding rates, 24h stats
- **Account Tracking**: Position monitoring, margin health, liquidation risk
- **Trading Strategies**: Market making, DCA, grid trading, trend following
- **SDK Integration**: Setting up Nord.ts (@n1xyz/nord-ts) for TypeScript/Python
- **API Development**: Building on the FTX-inspired REST API
- **Risk Management**: Position sizing, circuit breakers, margin calculations
- **N1 Protocol**: Understanding the N1 blockchain and ZO protocol architecture

## Overview

01.xyz is a **non-custodial perpetual futures exchange** built on the **N1 blockchain** (evolution of the ZO protocol). It enables fully self-custodied derivatives trading with up to 20x leverage on major crypto assets.

### Key Design Principles

| Feature | Description |
|---------|-------------|
| **Non-custodial** | Your private keys never leave your machine. No central counterparty risk. |
| **FTX-inspired API** | Familiar REST patterns for easy migration from centralized exchanges. |
| **Local Signing** | Users run a local API that signs transactions — funds remain under user control. |
| **High Performance** | Sub-second finality on N1 blockchain with Solana settlement. |
| **Deep Liquidity** | Professional market makers and tight spreads on major pairs. |

### Architecture Flow

```
┌─────────────────────────────────────────────────────────────┐
│                    User/Developer                           │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │   AI Agent   │  │  Local API   │  │   Browser    │      │
│  └──────┬───────┘  └──────┬───────┘  └──────┬───────┘      │
└─────────┼─────────────────┼─────────────────┼──────────────┘
          │                 │ (signed txs)    │
          │                 ▼                 │
          │        ┌──────────────┐           │
          │        │  N1 Network  │           │
          │        │  (L2 chain)  │           │
          │        └──────┬───────┘           │
          │               │                   │
          │    ┌──────────▼──────────┐        │
          └────►  zo-mainnet.n1.xyz  ◄────────┘
               │    REST/WebSocket    │
               └──────────┬───────────┘
                          │
               ┌──────────▼──────────┐
               │   Solana L1         │
               │   (settlement)      │
               └─────────────────────┘
```

### Network Endpoints

| Network | Base URL | Purpose | Status |
|---------|----------|---------|--------|
| **Mainnet** | `https://zo-mainnet.n1.xyz` | Live trading, real funds | Production |
| **Devnet** | `https://zo-devnet.n1.xyz` | Testing, dev work | Development |

## Default Stack Decisions

These are opinionated defaults. Adjust for your specific use case.

### 1. Data Access Pattern

| Use Case | Recommended Approach | Auth Required |
|----------|---------------------|---------------|
| Market data (prices, orderbook) | Direct HTTP to public endpoints | ❌ No |
| Account data (positions, balances) | Local API or Nord SDK | ✅ Yes |
| Order placement | Local API with user confirmation | ✅ Yes |

### 2. SDK Selection

| Language | Package | Use When |
|----------|---------|----------|
| **TypeScript** | `@n1xyz/nord-ts` | Full-featured trading, complex strategies |
| **Python** | `n1-sdk` (pip) | Quant research, ML models, backtesting |
| **Raw HTTP** | Direct REST calls | Simple monitoring, language-agnostic |

### 3. Security Model

- **AI only reads public data** — Never expose private keys to AI systems
- **Local signing mandatory** — All transactions signed by user's local instance
- **Explicit confirmation** — Trading actions require human approval
- **Testnet first** — Always validate on devnet before mainnet

### 4. Development Priority

1. **Read-only monitoring** ✅ — Start here, safe for all users
2. **Account health tracking** ✅ — Requires wallet address only
3. **Paper trading simulation** ⚠️ — Test strategies without real funds
4. **Live trading** ⚠️ — Requires local API + explicit user consent

## Operating Procedure

When working with 01.xyz integration:

### Phase 1: Discovery

1. **Identify the task type**:
   - `MONITORING` — Market data, public stats
   - `ACCOUNT` — Position/balance queries
   - `TRADING` — Order placement, strategy execution
   - `RISK` — Health checks, liquidation analysis

2. **Determine authentication needs**:
   - Public endpoints: No auth needed
   - Account data: Wallet address sufficient
   - Trading: Local API with signing required

### Phase 2: Data Collection

3. **For market data**:
   ```javascript
   // Direct HTTP — no auth required
   const markets = await fetch('https://zo-mainnet.n1.xyz/info').json();
   ```

4. **For account data**:
   ```javascript
   // Via local API or SDK
   const account = await nord.getAccount(walletAddress);
   ```

### Phase 3: Safety Validation

5. **Before any trading action**:
   - ☐ Verify account health (margin fraction > 10%)
   - ☐ Check open orders for conflicts
   - ☐ Calculate position impact on margin
   - ☐ Confirm funding rate direction
   - ☐ Get explicit user confirmation

### Phase 4: Execution

6. **Execute with monitoring**:
   - Submit order via local API
   - Track fill status
   - Update position state
   - Log all actions

## Progressive Disclosure

Read these files when the topic comes up:

| File | Read When | Safety Level |
|------|-----------|--------------|
| [safety-first.md](safety-first.md) | **FIRST — before anything else** | ⚠️ Mandatory |
| [monitoring-guide.md](monitoring-guide.md) | Getting market data, checking prices | ✅ Safe |
| [risk-management.md](risk-management.md) | Managing leverage, liquidation risk | ✅ Read-only |
| [trading-basics.md](trading-basics.md) | Understanding order types, markets | ⚠️ Gated |
| [sdk-reference.md](sdk-reference.md) | Setting up Nord.ts SDK | ✅ Documentation |
| [README.md](README.md) | Project overview, installation | ✅ General |

### Examples Directory

Working code samples in [examples/](examples/):

- [monitor-wallet.js](examples/monitor-wallet.js) — Read-only wallet monitoring
- [check-funding-rates.js](examples/check-funding-rates.js) — Market analysis
- [simple-order.js](examples/simple-order.js) — Basic order placement (requires local API)

## Quick Reference

### Market IDs Reference

01.xyz uses **numeric market IDs** (not symbols):

| ID | Market | Max Leverage | Tick Size |
|----|--------|--------------|-----------|
| 0 | BTCUSD | 20x | $0.50 |
| 1 | ETHUSD | 20x | $0.10 |
| 2 | SOLUSD | 20x | $0.01 |
| 3 | HYPEUSD | 10x | $0.01 |
| ... | See `/info` endpoint | | |

### HTTP Endpoints

**Public (no auth):**
```
GET /info                    # All markets
GET /market/{id}/orderbook   # L2 orderbook
GET /market/{id}/stats       # 24h stats, funding
GET /trades                  # Recent trades
```

**Private (requires local API):**
```
GET /account/{address}       # Positions, balances
POST /action                 # Submit orders
```

### Common SDK Operations

```typescript
import { Nord } from '@n1xyz/nord-ts';

// Initialize
const nord = await Nord.new({
  app: 'zoau54n5U24GHNKqyoziVaVxgsiQYnPMx33fKmLLCT5',
  solanaConnection: connection,
  webServerUrl: 'https://zo-mainnet.n1.xyz',
});

// Get markets
const markets = await nord.getMarkets();

// Get orderbook
const orderbook = await nord.getOrderbook(2); // SOLUSD

// Place order (requires auth)
const order = await nord.placeOrder({
  marketId: 2,
  side: 'buy',
  size: 1.0,
  price: 150.00,
  orderType: 'limit',
});
```

## Safety & Risk Checklist

### Pre-Trading Checklist

☐ **Read [safety-first.md](safety-first.md)** — Non-custodial reality check  
☐ **Verify on devnet first** — Test all logic with fake funds  
☐ **Check account health** — Margin fraction > 10% (ideally > 20%)  
☐ **Review funding rates** — Can flip PnL significantly  
☐ **Calculate liquidation price** — Know your liquidation level  
☐ **Set stop-losses** — Use trigger orders for downside protection  
☐ **Confirm market ID** — Numeric IDs, not symbols  

### In-Flight Monitoring

☐ **Monitor margin fraction** — Alert if < 15%  
☐ **Track funding payments** — Every 8 hours  
☐ **Watch for liquidations** — Cascading effects in volatile markets  
☐ **Log all operations** — Audit trail for debugging  

### Emergency Procedures

- **Approaching liquidation**: Reduce position size immediately or add collateral
- **API unresponsive**: Check local API status, verify network connectivity
- **Unexpected fills**: Review order history, check for stale orders
- **Wrong market ID**: Cancel all pending orders, verify symbol mapping

## Resources

### Official Documentation

- **01.xyz**: https://01.xyz
- **Developer Docs**: https://docs.01.xyz
- **API Reference**: https://api.01.xyz
- **N1 Blockchain**: https://docs.n1.xyz

### SDKs & Tools

- **Nord TypeScript**: `npm install @n1xyz/nord-ts`
- **Nord Python**: `pip install n1-sdk`
- **GitHub**: https://github.com/n1-exchange

### Community

- **Discord**: N1 Exchange Community
- **Twitter/X**: @01_exchange

## Updates

- **Version**: 1.0.0
- **Last Updated**: 2026-02-04
- **API Version**: 2026-01
- **Compatibility**: N1 Mainnet, Devnet

---

*This Skill follows the OpenClaw Skill Specification. For more information on creating Skills, see the Skill documentation.*

## [Additional Markdown]

### 01xyz-developer-README.md

# 01.xyz Developer Skill

> AI-powered development tools for the 01.xyz non-custodial perpetual futures exchange on Solana.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Solana](https://img.shields.io/badge/Powered%20by-Solana-9945FF?logo=solana)](https://solana.com)
[![N1](https://img.shields.io/badge/Built%20on-N1-00C853)](https://docs.n1.xyz)

## Overview

This Skill provides comprehensive guidance for building trading tools, monitoring systems, and strategies on [01.xyz](https://01.xyz) — a non-custodial perpetual futures exchange powered by the N1 blockchain.

### Key Features

- ✅ **Read-Only Monitoring** — Market data, orderbooks, funding rates (no auth required)
- ✅ **SDK Integration** — Complete Nord.ts (@n1xyz/nord-ts) reference
- ⚠️ **Trading Operations** — Order placement with comprehensive risk management
- 📊 **Risk Management** — Margin calculations, circuit breakers, position sizing
- 🔒 **Safety First** — Non-custodial patterns, testnet validation, emergency procedures

## Architecture

```
┌─────────────────────────────────────────────────────────────┐
│  01.xyz Skill (AI Assistant)                                │
│  ├── Public Data (No Auth)                                  │
│  │   └── Market Data, Orderbooks, Funding Rates             │
│  ├── Account Monitoring (Wallet Address)                    │
│  │   └── Positions, Health, Risk Metrics                    │
│  └── Trading (Local API Required)                           │
│      └── Order Placement, Risk Management                   │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│  Your Local Machine                                         │
│  ├── Local API (signs transactions)                         │
│  └── Nord SDK (@n1xyz/nord-ts)                              │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│  01.xyz Exchange (N1 Blockchain)                            │
│  └── REST API + WebSocket                                   │
└─────────────────────────────────────────────────────────────┘
```

## Quick Start

### 1. Installation

```bash
# Clone or copy this skill to your skills directory
cp -r 01xyz-developer /path/to/your/skills/

# Install SDK (if building trading tools)
npm install @n1xyz/nord-ts @solana/web3.js
```

### 2. Safe Monitoring (No Setup Required)

```javascript
// examples/monitor-wallet.js style - safe, read-only
const BASE_URL = 'https://zo-mainnet.n1.xyz';

// Get market data
const markets = await fetch(`${BASE_URL}/info`).json();
const solStats = await fetch(`${BASE_URL}/market/2/stats`).json();

console.log('SOL Price:', solStats.perpStats.mark_price);
console.log('Funding Rate:', solStats.perpStats.funding_rate);
```

### 3. Trading Setup (Requires Local API)

```bash
# Install local API
npm install -g @n1xyz/local-api

# Configure (interactively sets up your wallet)
nord-local-api config

# Start local API
nord-local-api start --port 3000

# Test connection
curl http://localhost:3000/health
```

```typescript
// Connect via SDK
import { Nord } from '@n1xyz/nord-ts';

const nord = await Nord.new({
  app: 'zoau54n5U24GHNKqyoziVaVxgsiQYnPMx33fKmLLCT5',
  solanaConnection: connection,
  webServerUrl: 'https://zo-mainnet.n1.xyz',
});
```

## Skill Structure

| File | Purpose | Safety Level |
|------|---------|--------------|
| [SKILL.md](SKILL.md) | Main entry point, overview | Start here |
| [safety-first.md](safety-first.md) | Non-custodial reality check | ⚠️ **Mandatory reading** |
| [monitoring-guide.md](monitoring-guide.md) | Public API, market data | ✅ Safe |
| [risk-management.md](risk-management.md) | Margin, liquidation, circuit breakers | ✅ Read-only |
| [trading-basics.md](trading-basics.md) | Orders, positions, market IDs | ⚠️ Gated |
| [sdk-reference.md](sdk-reference.md) | Nord.ts SDK reference | ✅ Documentation |
| [examples/](examples/) | Working code samples | Varies |

## Usage Examples

### Monitor Markets (Safe)

See [examples/check-funding-rates.js](examples/check-funding-rates.js):

```javascript
const rates = await getAllFundingRates();
console.table(rates);
```

### Monitor Wallet (Read-Only)

See [examples/monitor-wallet.js](examples/monitor-wallet.js):

```javascript
const account = await nord.getAccount(walletAddress);
console.log('Margin:', account.marginFraction);
console.log('Positions:', account.positions.length);
```

### Place Order (Requires Local API)

See [examples/simple-order.js](examples/simple-order.js):

```javascript
const order = await nord.placeOrder({
  marketId: 2,        // SOLUSD
  side: 'buy',
  size: 10.0,
  price: 145.00,
  orderType: 'limit',
});
```

## Network Endpoints

| Network | Base URL | Purpose |
|---------|----------|---------|
| **Mainnet** | `https://zo-mainnet.n1.xyz` | Live trading |
| **Devnet** | `https://zo-devnet.n1.xyz` | Testing |

## Market IDs

01.xyz uses numeric market IDs:

| ID | Symbol | Max Leverage |
|----|--------|--------------|
| 0 | BTCUSD | 20x |
| 1 | ETHUSD | 20x |
| 2 | SOLUSD | 20x |
| 3 | HYPEUSD | 10x |

Fetch current list: `GET https://zo-mainnet.n1.xyz/info`

## Safety & Risk

### The Non-Custodial Model

- ✅ **You hold the keys** — Private keys never leave your machine
- ✅ **You sign transactions** — Local API handles signing
- ✅ **AI cannot spend funds** — No trading without your explicit confirmation
- ⚠️ **You are responsible** — For understanding risks, margin, liquidation

### Required Reading

1. [safety-first.md](safety-first.md) — Before anything else
2. Test all code on **devnet** before mainnet
3. Never risk more than you can afford to lose

## Contributing

This Skill is part of the OpenClaw ecosystem. Contributions welcome!

### How to Contribute

1. **Report Issues** — Documentation errors, broken examples
2. **Add Examples** — Working code for common patterns
3. **Update Docs** — Keep pace with 01.xyz API changes
4. **Improve Safety** — Better risk management patterns

### Development Setup

```bash
# Clone this repository
git clone https://github.com/your-org/01xyz-developer-skill
cd 01xyz-developer-skill

# Validate examples work
node examples/monitor-wallet.js
node examples/check-funding-rates.js

# Test SDK integration
npm install
node -e "require('@n1xyz/nord-ts')"
```

### Pull Request Guidelines

- Follow existing structure and style
- Test on devnet before submitting
- Update SKILL.md if adding capabilities
- Add safety warnings for gated features

## Resources

- **01.xyz**: https://01.xyz
- **Documentation**: https://docs.01.xyz
- **API Reference**: https://api.01.xyz
- **N1 Blockchain**: https://docs.n1.xyz
- **Nord SDK (npm)**: https://www.npmjs.com/package/@n1xyz/nord-ts
- **Discord**: N1 Exchange Community

## License

MIT License — See LICENSE file for details.

## Disclaimer

This Skill is for educational purposes only. Trading perpetual futures carries substantial risk of loss. Always:

- Read [safety-first.md](safety-first.md)
- Test on devnet first
- Never risk more than you can afford to lose
- Understand liquidation mechanics
- Use stop-losses

**The authors and contributors are not responsible for any trading losses.**

---

<p align="center">
  Built for the OpenClaw Community
</p>

### 01xyz-developer-monitoring-guide.md

# Monitoring Guide: Safe Mode Operations

> ✅ **100% Safe** — These operations require no authentication and cannot spend funds.

This guide covers read-only data access for monitoring 01.xyz markets, prices, and network status. Perfect for building dashboards, alerts, and market analysis tools.

## Table of Contents

1. [Public vs Private Endpoints](#public-vs-private-endpoints)
2. [Market Information](#market-information)
3. [Orderbook Data](#orderbook-data)
4. [Price & Stats](#price--stats)
5. [Funding Rates](#funding-rates)
6. [Recent Trades](#recent-trades)
7. [Code Examples](#code-examples)
8. [Rate Limits](#rate-limits)

---

## Public vs Private Endpoints

### Public Endpoints (No Auth Required)

These endpoints return data available to all users:

| Endpoint | Description | Cache Time |
|----------|-------------|------------|
| `GET /info` | All markets, specs, metadata | ~1 min |
| `GET /market/{id}/orderbook` | Full L2 orderbook | Real-time |
| `GET /market/{id}/stats` | 24h volume, funding rate, mark price | ~30 sec |
| `GET /trades` | Recent public trades | Real-time |
| `GET /timestamp` | Server timestamp | N/A |

### Private Endpoints (Auth Required)

These require running the local API:

| Endpoint | Description |
|----------|-------------|
| `GET /account/{address}` | Account positions, balances |
| `GET /orders` | Open orders for account |
| `GET /fills` | Fill history |

---

## Market Information

### Get All Markets: `/info`

Returns complete list of trading markets with specifications.

**Example Request:**
```bash
curl https://zo-mainnet.n1.xyz/info | jq .
```

**Example Response:**
```json
{
  "markets": [
    {
      "id": 0,
      "symbol": "BTCUSD",
      "name": "Bitcoin",
      "baseAsset": "BTC",
      "quoteAsset": "USD",
      "maxLeverage": 20,
      "minOrderSize": 0.001,
      "tickSize": 0.5,
      "maintenanceMargin": 0.05
    },
    {
      "id": 1,
      "symbol": "ETHUSD",
      "name": "Ethereum",
      "baseAsset": "ETH",
      "quoteAsset": "USD",
      "maxLeverage": 20,
      "minOrderSize": 0.01,
      "tickSize": 0.1,
      "maintenanceMargin": 0.05
    },
    {
      "id": 2,
      "symbol": "SOLUSD",
      "name": "Solana",
      "baseAsset": "SOL",
      "quoteAsset": "USD",
      "maxLeverage": 20,
      "minOrderSize": 0.1,
      "tickSize": 0.01,
      "maintenanceMargin": 0.05
    }
  ],
  "serverTime": 1738598400000
}
```

**Key Fields:**

| Field | Description |
|-------|-------------|
| `id` | Numeric market ID (required for all other calls) |
| `symbol` | Human-readable symbol |
| `maxLeverage` | Maximum allowed leverage |
| `tickSize` | Minimum price increment |
| `maintenanceMargin` | Liquidation threshold (e.g., 0.05 = 5%) |

---

## Orderbook Data

### Get Orderbook: `/market/{id}/orderbook`

Returns the full Level 2 orderbook for a given market.

**Example Request:**
```bash
curl https://zo-mainnet.n1.xyz/market/2/orderbook | jq .
```

**Example Response:**
```json
{
  "marketId": 2,
  "symbol": "SOLUSD",
  "bids": [
    [145.00, 125.5],     // [price, size]
    [144.95, 300.0],
    [144.90, 150.0]
  ],
  "asks": [
    [145.02, 80.2],      // [price, size]
    [145.05, 200.0],
    [145.10, 500.0]
  ],
  "timestamp": 1738598400000
}
```

**Important Notes:**

- Prices are in USD
- Sizes are in base asset units (SOL, BTC, etc.)
- The spread = `asks[0][0] - bids[0][0]`
- Mid price = `(bestBid + bestAsk) / 2`

### Orderbook Spread Analysis

```javascript
function analyzeSpread(orderbook) {
  const bestBid = orderbook.bids[0][0];
  const bestAsk = orderbook.asks[0][0];
  const spread = bestAsk - bestBid;
  const midPrice = (bestBid + bestAsk) / 2;
  const spreadPct = (spread / midPrice) * 100;
  
  return {
    bestBid,
    bestAsk,
    spread,
    midPrice,
    spreadPct: spreadPct.toFixed(4) + '%'
  };
}
```

---

## Price & Stats

### Get Market Stats: `/market/{id}/stats`

Returns 24-hour statistics including mark price, index price, and funding rate.

**Example Request:**
```bash
curl https://zo-mainnet.n1.xyz/market/2/stats | jq .
```

**Example Response:**
```json
{
  "marketId": 2,
  "symbol": "SOLUSD",
  "perpStats": {
    "mark_price": 145.23,
    "index_price": 145.20,
    "funding_rate": 0.0001,      // 0.01% per 8 hours
    "volume_24h": 12500000,      // USD
    "open_interest": 45000000,   // USD
    "change_24h": 0.0523,        // +5.23%
    "high_24h": 148.50,
    "low_24h": 138.20
  },
  "timestamp": 1738598400000
}
```

**Key Fields:**

| Field | Description | Use Case |
|-------|-------------|----------|
| `mark_price` | Current perpetual price | PnL calculation |
| `index_price` | Spot index price | Fair value reference |
| `funding_rate` | Next funding payment | Funding cost analysis |
| `open_interest` | Total open positions | Market liquidity gauge |
| `change_24h` | 24h price change | Trend analysis |

---

## Funding Rates

### Understanding Funding Rates

Funding rates are periodic payments between longs and shorts to keep perpetuals aligned with spot prices:

| Rate | Longs Pay | Shorts Pay | Market Bias |
|------|-----------|------------|-------------|
| **Positive** | Longs → Shorts | Receive | Long-dominant |
| **Negative** | Receive | Shorts → Longs | Short-dominant |

- **Frequency**: Every 8 hours (00:00, 08:00, 16:00 UTC)
- **Formula**: `Position Size × Mark Price × Funding Rate`
- **Impact**: Can significantly affect PnL on longer holds

### Fetch All Funding Rates

```javascript
async function getAllFundingRates(baseUrl = 'https://zo-mainnet.n1.xyz') {
  // First get market list
  const info = await fetch(`${baseUrl}/info`).json();
  
  // Then fetch stats for each market
  const fundingData = await Promise.all(
    info.markets.map(async (market) => {
      const stats = await fetch(`${baseUrl}/market/${market.id}/stats`).json();
      return {
        symbol: market.symbol,
        marketId: market.id,
        fundingRate: stats.perpStats.funding_rate,
        markPrice: stats.perpStats.mark_price,
        annualizedRate: stats.perpStats.funding_rate * 3 * 365 // 3× daily × 365
      };
    })
  );
  
  return fundingData.sort((a, b) => b.fundingRate - a.fundingRate);
}

// Usage
const rates = await getAllFundingRates();
console.table(rates);
```

**Sample Output:**
```
┌─────────┬────────┬─────────────┬────────────┬─────────────────┐
│ (index) │ symbol │  marketId   │ fundingRate│ annualizedRate  │
├─────────┼────────┼─────────────┼────────────┼─────────────────┤
│    0    │ 'BTCUSD'│     0      │   0.0003   │     0.3285      │
│    1    │ 'SOLUSD'│     2      │   0.0001   │     0.1095      │
│    2    │ 'ETHUSD'│     1      │  -0.00005  │    -0.05475     │
```

---

## Recent Trades

### Get Public Trades: `/trades`

Returns recent public trades across all markets.

**Query Parameters:**

| Parameter | Type | Description |
|-----------|------|-------------|
| `marketId` | number | Filter by market |
| `limit` | number | Max results (default: 100) |
| `startTime` | timestamp | From time (ms) |
| `endTime` | timestamp | To time (ms) |

**Example:**
```bash
curl 'https://zo-mainnet.n1.xyz/trades?marketId=2&limit=10' | jq .
```

**Response:**
```json
{
  "trades": [
    {
      "id": "trade_12345",
      "marketId": 2,
      "price": 145.23,
      "size": 2.5,
      "side": "buy",       // Taker side
      "time": 1738598400000
    }
  ]
}
```

---

## Code Examples

### Example 1: Market Scanner

```javascript
// monitor-markets.js
// Scans all markets and displays key metrics

const BASE_URL = 'https://zo-mainnet.n1.xyz';

async function scanMarkets() {
  try {
    const info = await fetch(`${BASE_URL}/info`).json();
    
    console.log('🔍 01.xyz Market Scanner\n');
    
    for (const market of info.markets) {
      const stats = await fetch(`${BASE_URL}/market/${market.id}/stats`).json();
      const { perpStats } = stats;
      
      const spreadPct = ((perpStats.mark_price - perpStats.index_price) / perpStats.index_price * 100).toFixed(4);
      const fundingAnnual = (perpStats.funding_rate * 3 * 365 * 100).toFixed(2);
      
      console.log(`${market.symbol}:`);
      console.log(`  Price: $${perpStats.mark_price.toFixed(2)} (Index: $${perpStats.index_price.toFixed(2)})`);
      console.log(`  Spread: ${spreadPct}% | 24h: ${(perpStats.change_24h * 100).toFixed(2)}%`);
      console.log(`  Funding: ${fundingAnnual}% APR | OI: $${(perpStats.open_interest / 1000000).toFixed(2)}M`);
      console.log('---');
    }
  } catch (error) {
    console.error('Error scanning markets:', error.message);
  }
}

scanMarkets();
```

### Example 2: Orderbook Analyzer

```javascript
// analyze-orderbook.js
// Analyzes orderbook depth and calculates slippage

const BASE_URL = 'https://zo-mainnet.n1.xyz';

async function analyzeOrderbook(marketId, size) {
  try {
    const [orderbook, stats] = await Promise.all([
      fetch(`${BASE_URL}/market/${marketId}/orderbook`).json(),
      fetch(`${BASE_URL}/market/${marketId}/stats`).json()
    ]);
    
    const { symbol } = stats;
    const { bids, asks } = orderbook;
    
    // Calculate VWAP for given size
    function getVWAP(orders, targetSize) {
      let filled = 0;
      let totalCost = 0;
      
      for (const [price, amount] of orders) {
        const fillAmount = Math.min(amount, targetSize - filled);
        totalCost += fillAmount * price;
        filled += fillAmount;
        
        if (filled >= targetSize) break;
      }
      
      return filled < targetSize ? null : totalCost / filled;
    }
    
    const buyVWAP = getVWAP(asks, size);
    const sellVWAP = getVWAP(bids, size);
    const markPrice = stats.perpStats.mark_price;
    
    console.log(`📊 Orderbook Analysis: ${symbol}`);
    console.log(`Target Size: ${size} contracts\n`);
    
    if (buyVWAP) {
      const slippage = ((buyVWAP - markPrice) / markPrice * 100).toFixed(4);
      console.log(`Buy Impact:  $${buyVWAP.toFixed(2)} (+${slippage}%)`);
    } else {
      console.log('Buy Impact:  Insufficient liquidity');
    }
    
    if (sellVWAP) {
      const slippage = ((markPrice - sellVWAP) / markPrice * 100).toFixed(4);
      console.log(`Sell Impact: $${sellVWAP.toFixed(2)} (-${slippage}%)`);
    } else {
      console.log('Sell Impact: Insufficient liquidity');
    }
    
  } catch (error) {
    console.error('Error analyzing orderbook:', error.message);
  }
}

// Analyze SOL orderbook for 100 contracts
analyzeOrderbook(2, 100);
```

### Example 3: Funding Rate Alert

```javascript
// funding-alert.js
// Monitors funding rates and alerts on extreme values

const BASE_URL = 'https://zo-mainnet.n1.xyz';
const ALERT_THRESHOLD = 0.001; // 0.1% per 8h = ~109.5% APR

async function checkFunding() {
  try {
    const info = await fetch(`${BASE_URL}/info`).json();
    const alerts = [];
    
    for (const market of info.markets) {
      const stats = await fetch(`${BASE_URL}/market/${market.id}/stats`).json();
      const rate = Math.abs(stats.perpStats.funding_rate);
      
      if (rate > ALERT_THRESHOLD) {
        const direction = stats.perpStats.funding_rate > 0 ? 'Longs pay' : 'Shorts pay';
        alerts.push({
          symbol: market.symbol,
          rate: stats.perpStats.funding_rate,
          apr: (rate * 3 * 365 * 100).toFixed(2) + '%',
          direction
        });
      }
    }
    
    if (alerts.length > 0) {
      console.log('🚨 HIGH FUNDING RATES DETECTED:\n');
      alerts.forEach(a => {
        console.log(`${a.symbol}: ${a.direction} ${a.apr} APR`);
      });
    } else {
      console.log('✅ All funding rates within normal ranges');
    }
    
  } catch (error) {
    console.error('Error checking funding:', error.message);
  }
}

checkFunding();
```

---

## Rate Limits

### Public Endpoints

| Endpoint Type | Rate Limit |
|---------------|------------|
| Market data (GET) | 100 req/min per IP |
| Orderbook (GET) | 100 req/min per IP |
| Stats (GET) | 60 req/min per IP |

### Best Practices

1. **Cache responses** — Don't refetch unchanged data
2. **Batch requests** — Get multiple markets in parallel
3. **Use WebSocket** — For real-time data, consider WebSocket feeds
4. **Handle 429 errors** — Implement exponential backoff

### Error Handling

```javascript
async function safeFetch(url, retries = 3) {
  for (let i = 0; i < retries; i++) {
    try {
      const res = await fetch(url);
      
      if (res.status === 429) {
        const delay = Math.pow(2, i) * 1000;
        console.log(`Rate limited. Retrying in ${delay}ms...`);
        await new Promise(r => setTimeout(r, delay));
        continue;
      }
      
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      return res.json();
    } catch (err) {
      if (i === retries - 1) throw err;
    }
  }
}
```

---

## Next Steps

- ✅ You've mastered safe, read-only operations
- 📖 Read [risk-management.md](risk-management.md) to understand margin calculations
- ⚠️ Review [safety-first.md](safety-first.md) before any trading operations
- 💻 See [examples/](examples/) for working code

---

*All examples use public endpoints and are safe to run without authentication.*

### 01xyz-developer-risk-management.md

# Risk Management

> Comprehensive guide to managing risk, avoiding liquidation, and protecting capital on 01.xyz.

Proper risk management is the difference between surviving long-term and being liquidated. This guide covers margin mechanics, position sizing, and circuit breakers.

## Table of Contents

1. [Margin Fraction Deep Dive](#margin-fraction-deep-dive)
2. [Liquidation Mechanics](#liquidation-mechanics)
3. [Funding Rate Impact](#funding-rate-impact)
4. [Position Sizing Guidelines](#position-sizing-guidelines)
5. [Circuit Breakers](#circuit-breakers)
6. [Risk Monitoring System](#risk-monitoring-system)

---

## Margin Fraction Deep Dive

### The Formula

```
Margin Fraction = (Total Account Value) / (Total Position Notional)

Where:
- Total Account Value = Collateral + Unrealized PnL - Unpaid Funding
- Total Position Notional = Σ |Position Size × Mark Price|
```

### Real Example

```
Scenario: You have $10,000 USDC collateral

Position 1: 5 BTC at $100,000 = $500,000 notional
Position 2: -100 SOL at $150 = -$15,000 notional (short)

Market moves:
- BTC drops 2% → Unrealized PnL: -$10,000
- SOL rises 3% → Unrealized PnL: -$450

Calculation:
Total Account Value = $10,000 - $10,000 - $450 = -$450
Total Position Notional = $500,000 + $15,000 = $515,000

Margin Fraction = -$450 / $515,000 = -0.00087 (-0.087%)

⚠️ RESULT: Account is bankrupt and will be liquidated
```

### Margin Fraction Zones

| Zone | Margin Fraction | Status | Action Required |
|------|-----------------|--------|-----------------|
| **Safe** | > 50% | Conservative leverage | Monitor as normal |
| **Caution** | 20% - 50% | Moderate leverage | Increase monitoring |
| **Warning** | 10% - 20% | High leverage | Consider reducing positions |
| **Danger** | 5% - 10% | Very high leverage | Add margin or reduce NOW |
| **Liquidation** | < 5% | At or below maint. margin | Liquidation imminent |

### Calculating Your Position

```javascript
function calculateRiskMetrics(account, markets) {
  const totalCollateral = account.totalCollateral;
  const unrealizedPnl = account.positions.reduce((sum, pos) => {
    const market = markets.find(m => m.id === pos.marketId);
    return sum + (pos.size * (market.markPrice - pos.entryPrice));
  }, 0);
  
  const totalAccountValue = totalCollateral + unrealizedPnl - account.unpaidFunding;
  
  const positionNotional = account.positions.reduce((sum, pos) => {
    const market = markets.find(m => m.id === pos.marketId);
    return sum + Math.abs(pos.size * market.markPrice);
  }, 0);
  
  const marginFraction = totalAccountValue / positionNotional;
  const effectiveLeverage = positionNotional / totalAccountValue;
  
  return {
    totalCollateral,
    unrealizedPnl,
    totalAccountValue,
    positionNotional,
    marginFraction: marginFraction * 100, // as percentage
    effectiveLeverage: effectiveLeverage.toFixed(2) + 'x',
    status: getRiskStatus(marginFraction)
  };
}

function getRiskStatus(mf) {
  if (mf > 0.50) return 'SAFE';
  if (mf > 0.20) return 'CAUTION';
  if (mf > 0.10) return 'WARNING';
  if (mf > 0.05) return 'DANGER';
  return 'LIQUIDATION';
}
```

---

## Liquidation Mechanics

### What Triggers Liquidation?

Liquidation occurs when: `Margin Fraction < Maintenance Margin Requirement`

Each market has its own maintenance margin:
- BTC/ETH/SOL: 5%
- Altcoins: 10%

### The Liquidation Process

```
1. Account margin fraction drops below maintenance requirement
2. Liquidation engine identifies the account
3. Engine closes positions at market price
4. Liquidation fee charged (typically higher than normal fees)
5. Remaining margin returned to account
```

### Liquidation Price Calculation

```javascript
function calculateLiquidationPrice(position, account, market) {
  const maintenanceMargin = market.maintenanceMargin; // e.g., 0.05 for 5%
  
  if (position.side === 'long') {
    // For longs: price drops to this level
    return position.entryPrice * (1 - (account.marginFraction - maintenanceMargin));
  } else {
    // For shorts: price rises to this level
    return position.entryPrice * (1 + (account.marginFraction - maintenanceMargin));
  }
}

// Example: Long position
const longPosition = {
  entryPrice: 150,
  size: 100,
  side: 'long'
};
const account = {
  marginFraction: 0.10  // 10%
};
const market = {
  maintenanceMargin: 0.05  // 5%
};

// Distance to liquidation: 10% - 5% = 5%
// Liquidation price: $150 * (1 - 0.05) = $142.50
```

### Liquidation Buffer

Always maintain a buffer above the minimum:

| Recommendation | Buffer Above Maintenance | Why |
|----------------|-------------------------|-----|
| **Conservative** | 15% | Volatility protection |
| **Moderate** | 10% | Normal market conditions |
| **Aggressive** | 5% | Tight risk, requires active monitoring |

**Formula:**
```
Minimum Safe Margin Fraction = Maintenance Margin + Buffer

Example (BTC):
Maintenance: 5%
Buffer: 10%
Minimum Safe: 15%
```

### Estimating Time to Liquidation

```javascript
function estimateTimeToLiquidation(position, account, market, volatilityMetrics) {
  const currentPrice = market.markPrice;
  const liquidationPrice = calculateLiquidationPrice(position, account, market);
  const distanceToLiquidation = Math.abs(currentPrice - liquidationPrice) / currentPrice;
  
  // Using average 24h volatility
  const avgMovePerHour = volatilityMetrics.hourlyVolatility || 0.02; // 2%
  
  const hoursToLiquidation = distanceToLiquidation / avgMovePerHour;
  
  return {
    distance: (distanceToLiquidation * 100).toFixed(2) + '%',
    liquidationPrice: liquidationPrice.toFixed(2),
    estimatedHours: Math.floor(hoursToLiquidation),
    riskLevel: hoursToLiquidation < 1 ? 'CRITICAL' : 
               hoursToLiquidation < 4 ? 'HIGH' :
               hoursToLiquidation < 24 ? 'MODERATE' : 'LOW'
  };
}
```

---

## Funding Rate Impact

### Funding Rate Mechanics

Funding rates keep perpetuals aligned with spot prices:

```
Every 8 hours (00:00, 08:00, 16:00 UTC):
- Funding Payment = Position Size × Mark Price × Funding Rate

If funding rate = +0.01%:
- Longs pay shorts: 0.01% of position value
If funding rate = -0.01%:
- Shorts pay longs: 0.01% of position value
```

### Annualized Funding Cost

```javascript
function calculateAnnualizedFunding(rates) {
  // Daily rates paid 3 times per day
  const dailyRate = rates.reduce((sum, r) => sum + r, 0);
  return dailyRate * 365;
}

// Example: Last 30 funding periods
const rates = [0.0001, 0.0002, 0.00015, 0.00008, /* ... */];
const annualized = calculateAnnualizedFunding(rates);

console.log(`Current funding trend: ${(annualized * 100).toFixed(2)}% APR`);

// Position impact
const positionSize = 100; // SOL
const markPrice = 150;
const annualCost = positionSize * markPrice * annualized;
console.log(`Annual funding cost: $${annualCost.toFixed(2)}`);
```

### Funding Rate Arbitrage

When funding rates are extreme, consider:

| Strategy | Conditions | Execution |
|----------|-----------|-----------|
| **Receive Funding** | Very positive rate | Open small short, collect funding |
| **Pay to Hedge** | Very negative rate | Accept funding cost to hedge spot |
| **Avoid** | Rate > 0.1% per 8h | Too expensive to hold position |

---

## Position Sizing Guidelines

### The 2% Rule (Conservative)

Never risk more than 2% of total capital on a single trade:

```javascript
function calculatePositionSize(account, entryPrice, stopLossPrice, riskPercent = 2) {
  const capital = account.totalCollateral;
  const riskAmount = capital * (riskPercent / 100);
  
  const priceDistance = Math.abs(entryPrice - stopLossPrice);
  const positionSize = riskAmount / priceDistance;
  
  return {
    maxPositionSize: positionSize,
    riskAmount: riskAmount,
    riskPercent: riskPercent + '%'
  };
}

// Example
const account = { totalCollateral: 100000 }; // $100k
const entryPrice = 150;
const stopLoss = 140;

const sizing = calculatePositionSize(account, entryPrice, stopLoss, 2);
// Result: Can buy ~20 SOL max (risk $2000 if stopped out)
```

### Kelly Criterion (Advanced)

For positive-expectancy strategies:

```javascript
function kellyFraction(winProbability, winRate, lossRate) {
  // Kelly = (p × b - q) / b
  // Where: p = win probability, q = loss probability (1-p), b = win/loss ratio
  const q = 1 - winProbability;
  const b = winRate / lossRate;
  return (winProbability * b - q) / b;
}

// Example: 60% win rate, 2:1 reward/risk
const kelly = kellyFraction(0.6, 2, 1); // 0.4 or 40%

// Use fractional Kelly for safety
const halfKelly = kelly / 2; // 20% of account per trade
```

### Maximum Leverage by Experience

| Experience Level | Max Leverage | Rationale |
|------------------|--------------|-----------|
| **Beginner** | 2-3x | Room for mistakes, learning |
| **Intermediate** | 5-10x | Comfort with mechanics |
| **Advanced** | 10-20x | Full understanding of risks |

### Position Sizing Checklist

☐ **Entry planned** — Know your entry price  
☐ **Stop-loss set** — Know your maximum loss  
☐ **Risk calculated** — Position size appropriate for account  
☐ **Leverage checked** — Within safe limits  
☐ **Funding considered** — Holding period factored  
☐ **Catalyst timing** — Avoiding high-impact events initially  

---

## Circuit Breakers

### Automated Safety Limits

Circuit breakers automatically stop trading when risk thresholds are breached.

### Tier 1: Soft Limits (Warnings)

```javascript
const softLimits = {
  maxDrawdown: 0.10,        // 10% daily drawdown
  maxPositionSize: 50000,   // $50k per position
  maxLeverage: 10,          // 10x maximum
  minMarginFraction: 0.25   // 25% margin fraction
};

function checkSoftLimits(account, positions) {
  const violations = [];
  
  if (account.dailyDrawdown > softLimits.maxDrawdown) {
    violations.push('Daily drawdown exceeded');
  }
  
  const leverage = calculateLeverage(account, positions);
  if (leverage > softLimits.maxLeverage) {
    violations.push(`Leverage ${leverage.toFixed(1)}x exceeds ${softLimits.maxLeverage}x`);
  }
  
  if (account.marginFraction < softLimits.minMarginFraction) {
    violations.push('Margin fraction below safe threshold');
  }
  
  return violations;
}
```

### Tier 2: Hard Limits (Trading Halt)

```javascript
const hardLimits = {
  maxDrawdown: 0.20,        // 20% drawdown = stop trading
  minMarginFraction: 0.10,  // 10% = liquidation danger
  maxDailyTrades: 50,       // Prevent overtrading
  maxLossPerTrade: 5000     // $5k max loss per trade
};

function enforceHardLimits(account, positions, todayStats) {
  const mustStop = [];
  
  if (todayStats.drawdown > hardLimits.maxDrawdown) {
    mustStop.push('Trading suspended: 20% drawdown reached');
    // Close all positions, require manual restart
  }
  
  if (account.marginFraction < hardLimits.minMarginFraction) {
    mustStop.push('Trading suspended: Critical margin level');
    // Emergency margin add or position reduction required
  }
  
  if (todayStats.tradeCount > hardLimits.maxDailyTrades) {
    mustStop.push('Trading suspended: Daily trade limit reached');
  }
  
  return mustStop;
}
```

### Manual Kill Switch

Always have a way to stop everything immediately:

```javascript
class EmergencyKillSwitch {
  constructor(nordClient) {
    this.nord = nordClient;
    this.armed = true;
    this.lastHeartbeat = Date.now();
  }
  
  async trigger(reason) {
    if (!this.armed) return;
    
    console.log(`🚨 EMERGENCY KILL SWITCH ACTIVATED: ${reason}`);
    
    try {
      // 1. Cancel all pending orders
      await this.nord.cancelAllOrders();
      console.log('✅ All orders cancelled');
      
      // 2. Close all positions
      const account = await this.nord.getAccount();
      for (const position of account.positions) {
        await this.nord.closePosition(position.marketId);
        console.log(`✅ Closed position: ${position.marketId}`);
      }
      
      // 3. Log and notify
      await this.logEmergency(reason);
      
      // 4. Disable trading
      this.armed = false;
      
    } catch (error) {
      console.error('Kill switch failed:', error);
      // Fallback to notifications
      await this.sendEmergencyAlert(error);
    }
  }
  
  disarm() {
    console.log('⚠️ Kill switch disarmed — trading resumed');
    this.armed = false;
  }
}

// Usage
const killSwitch = new EmergencyKillSwitch(nord);

// Bind to signals
process.on('SIGINT', () => killSwitch.trigger('Manual interrupt'));

// Bind to risk triggers
checkAccountHealth().then(health => {
  if (health.status === 'LIQUIDATION') {
    killSwitch.trigger('Liquidation imminent');
  }
});
```

---

## Risk Monitoring System

### Complete Risk Monitor

```javascript
class RiskMonitor {
  constructor(nord, config) {
    this.nord = nord;
    this.config = config;
    this.alerts = [];
    this.running = false;
  }
  
  async start() {
    this.running = true;
    console.log('Risk monitoring started...');
    
    while (this.running) {
      await this.checkAll();
      await this.sleep(this.config.checkInterval || 5000);
    }
  }
  
  async checkAll() {
    try {
      const account = await this.nord.getAccount();
      const markets = await this.nord.getMarkets();
      
      // 1. Check margin fraction
      await this.checkMarginFraction(account);
      
      // 2. Check position concentrations
      await this.checkConcentration(account, markets);
      
      // 3. Check funding exposure
      await this.checkFundingExposure(account, markets);
      
      // 4. Check drawdown
      await this.checkDrawdown(account);
      
      // 5. Report status
      this.reportStatus(account);
      
    } catch (error) {
      console.error('Risk check failed:', error);
    }
  }
  
  async checkMarginFraction(account) {
    const mf = account.marginFraction * 100;
    
    if (mf < 10) {
      await this.alert('CRITICAL', `Margin fraction ${mf.toFixed(2)}% — Liquidation imminent!`);
    } else if (mf < 15) {
      await this.alert('WARNING', `Margin fraction ${mf.toFixed(2)}% — Add margin or reduce positions`);
    } else if (mf < 20) {
      console.log(`⚠️ Margin fraction low: ${mf.toFixed(2)}%`);
    }
  }
  
  async checkConcentration(account, markets) {
    const totalValue = account.positions.reduce((sum, p) => {
      const m = markets.find(x => x.id === p.marketId);
      return sum + Math.abs(p.size * m.markPrice);
    }, 0);
    
    for (const position of account.positions) {
      const market = markets.find(m => m.id === position.marketId);
      const value = Math.abs(position.size * market.markPrice);
      const concentration = value / totalValue;
      
      if (concentration > 0.50) {
        await this.alert('WARNING', `${market.symbol} is ${(concentration*100).toFixed(0)}% of portfolio — over-concentrated`);
      }
    }
  }
  
  async checkFundingExposure(account, markets) {
    let totalDailyFunding = 0;
    
    for (const position of account.positions) {
      const market = markets.find(m => m.id === position.marketId);
      const stats = await this.nord.getMarketStats(position.marketId);
      const fundingCost = position.size * market.markPrice * stats.fundingRate * 3;
      totalDailyFunding += fundingCost;
    }
    
    if (Math.abs(totalDailyFunding) > account.totalCollateral * 0.001) {
      await this.alert('INFO', `Daily funding impact: $${totalDailyFunding.toFixed(2)}`);
    }
  }
  
  async checkDrawdown(account) {
    const peakValue = this.getPeakValue(); // Track highest account value
    const currentValue = account.totalAccountValue;
    const drawdown = (peakValue - currentValue) / peakValue;
    
    if (drawdown > 0.10) {
      await this.alert('WARNING', `Drawdown: ${(drawdown*100).toFixed(2)}%`);
    }
    if (drawdown > 0.20) {
      await this.alert('CRITICAL', `Severe drawdown: ${(drawdown*100).toFixed(2)}% — Consider reducing exposure`);
    }
  }
  
  async alert(level, message) {
    const alert = { level, message, time: new Date() };
    this.alerts.push(alert);
    
    // Log to console
    const emoji = level === 'CRITICAL' ? '🚨' : level === 'WARNING' ? '⚠️' : 'ℹ️';
    console.log(`${emoji} [${level}] ${message}`);
    
    // Send notification (implement your own)
    await this.sendNotification(alert);
  }
  
  reportStatus(account) {
    const mf = (account.marginFraction * 100).toFixed(2);
    const leverage = (account.totalPositionValue / account.totalAccountValue).toFixed(2);
    
    console.log(`[Monitor] Margin: ${mf}% | Leverage: ${leverage}x | Positions: ${account.positions.length}`);
  }
  
  sleep(ms) {
    return new Promise(resolve => setTimeout(resolve, ms));
  }
}
```

### Emergency Response Playbook

| Scenario | Immediate Action | Follow-up |
|----------|-----------------|-----------|
| **Margin < 10%** | Add collateral OR reduce 50% position | Review risk model |
| **Single position > 60%** | Trim to <40% | Diversify strategy |
| **Funding cost > 1%/day** | Close or hedge | Review hold time |
| **Tech issues** | Kill switch, manual check | Debug, document |
| **Extreme volatility** | Reduce leverage, widen stops | Monitor correlation |

---

## Summary

### The Risk Management Hierarchy

```
1. POSITION SIZING (what you control)
   ↓ 2% rule, Kelly sizing, max leverage limits
2. CIRCUIT BREAKERS (automated protection)
   ↓ Soft warnings, hard limits, kill switches  
3. MONITORING (constant vigilance)
   ↓ Margin fraction, concentration, funding, drawdown
4. EMERGENCY PROCEDURES (last resort)
   ↓ Close all, add margin, manual intervention
```

### Key Ratios to Watch

| Metric | Good | Warning | Danger |
|--------|------|---------|--------|
| Margin Fraction | > 25% | 10-25% | < 10% |
| Leverage | < 5x | 5-10x | > 10x |
| Concentration | < 40% | 40-60% | > 60% |
| Daily Drawdown | < 5% | 5-15% | > 15% |

---

*Next: Read [trading-basics.md](trading-basics.md) for order placement mechanics.*

### 01xyz-developer-safety-first.md

# Safety First: Non-Custodial Trading Reality Check

> ⚠️ **MANDATORY READING** — Read this entire file before proceeding with any trading or account management operations.

## Table of Contents

1. [The Non-Custodial Model](#the-non-custodial-model)
2. [What AI Can and Cannot Do](#what-ai-can-and-cannot-do)
3. [Risk Acknowledgment](#risk-acknowledgment)
4. [Testnet Before Mainnet](#testnet-before-mainnet)
5. [Emergency Procedures](#emergency-procedures)
6. [Security Checklist](#security-checklist)

---

## The Non-Custodial Model

### Understanding 01.xyz Architecture

01.xyz operates on a **non-custodial** model that differs fundamentally from centralized exchanges (CEX):

| Aspect | Centralized Exchange (CEX) | 01.xyz (Non-Custodial) |
|--------|---------------------------|------------------------|
| **Key Custody** | Exchange holds your keys | You hold your keys |
| **Signing** | Exchange signs transactions | You sign via local API |
| **Withdrawals** | Request withdrawal, wait for approval | Instant, you control funds |
| **Counterparty Risk** | High (exchange can freeze/lose funds) | Minimal (smart contract risk only) |
| **Responsibility** | Exchange responsible for security | You are responsible |

### What This Means for You

**You are fully responsible for:**
- ✅ Private key security
- ✅ Transaction verification
- ✅ Local API configuration
- ✅ All trading decisions
- ✅ Understanding risks and liquidation mechanics

**You never have to trust:**
- ✅ The exchange with your private keys
- ✅ Third parties with fund custody
- ✅ AI systems with spending authority

---

## What AI Can and Cannot Do

### What AI CAN Do

✅ **Read public market data** — Prices, orderbooks, funding rates (safe, no auth)  
✅ **Read your positions** — When you provide wallet address  
✅ **Calculate health metrics** — Margin fraction, liquidation prices  
✅ **Suggest strategies** — Based on market conditions and risk parameters  
✅ **Monitor and alert** — Funding payments, liquidations, price movements  
✅ **Generate code** — SDK integration, automation scripts  
✅ **Explain concepts** — Order types, margin mechanics, N1 protocol  

### What AI CANNOT Do

❌ **Access your private keys** — We never have them  
❌ **Sign transactions** — Only your local API can sign  
❌ **Move your funds** — Impossible without your keys  
❌ **Place orders without confirmation** — Safety guardrails prevent this  
❌ **Guarantee profits** — No financial advice, all trading is risky  
❌ **Prevent liquidation** — We can warn, but you must act  
❌ **Reverse transactions** — Blockchain transactions are final  

### The Human-in-the-Loop Requirement

Every trading action **requires explicit human confirmation**:

```
AI Suggestion: Buy 0.5 SOL at $145.00 limit

User Confirmation Required:
☐ Yes, execute this order
☐ No, cancel
☐ Modify parameters first
```

**Never automate trading without:**
1. Extensive paper trading
2. Circuit breakers
3. Stop-losses
4. Position size limits
5. Manual kill switch

---

## Risk Acknowledgment

### Perpetual Futures Are High-Risk

Trading perpetual futures involves **substantial risk of loss**:

| Risk Type | Description | Mitigation |
|-----------|-------------|------------|
| **Liquidation Risk** | Position forcibly closed if margin < maintenance | Monitor margin fraction, use stop-losses |
| **Funding Rate Risk** | Periodic payments can erode PnL | Watch funding rates, consider direction |
| **Smart Contract Risk** | Bugs in N1 protocol or 01 contracts | Use testnet, monitor audits |
| **Oracle Risk** | Price feed manipulation | 01 uses robust oracle network |
| **Volatility Risk** | Crypto markets are highly volatile | Position sizing, don't overleverage |
| **Technical Risk** | API failures, network issues | Redundancy, manual backup plans |

### Required Acknowledgment

Before proceeding to trading operations, you must acknowledge:

> **I understand that:**
> 1. Trading perpetual futures carries substantial risk of loss
> 2. I could lose part or all of my margin
> 3. Liquidation may result in total position loss
> 4. AI cannot prevent losses or guarantee profits
> 5. I am solely responsible for my trading decisions
> 6. I have read and understood 01.xyz documentation

**Type "I understand and accept these risks" to proceed.**

---

## Testnet Before Mainnet

### The Golden Rule

```
🔴 NEVER deploy untested code to mainnet with real funds
🟡 ALWAYS test thoroughly on devnet first
🟢 ONLY proceed to mainnet after successful devnet validation
```

### Devnet vs Mainnet

| Feature | Devnet | Mainnet |
|---------|--------|---------|
| **URL** | `https://zo-devnet.n1.xyz` | `https://zo-mainnet.n1.xyz` |
| **Funds** | Fake/test tokens | Real SOL/USDC |
| **Purpose** | Development, testing | Live trading |
| **Risk** | Zero financial risk | Real financial risk |
| **Availability** | May be reset | Permanent |

### Testing Checklist

Before using mainnet:

☐ **SDK Integration** — Can connect to devnet  
☐ **Market Data** — Can fetch prices, orderbooks  
☐ **Account Query** — Can read account state  
☐ **Order Placement** — Can place and cancel orders  
☐ **Error Handling** — Graceful handling of failures  
☐ **Position Management** — Can monitor and adjust positions  
☐ **Emergency Flow** — Can close positions quickly  

### Testnet Workflow

```javascript
// Step 1: Connect to devnet
const nord = await Nord.new({
  app: 'zoau54n5U24GHNKqyoziVaVxgsiQYnPMx33fKmLLCT5',
  webServerUrl: 'https://zo-devnet.n1.xyz', // DEVNET!
  // ...
});

// Step 2: Test all operations
// - Get market data
// - Read account (use test wallet)
// - Place small orders
// - Cancel orders
// - Close positions

// Step 3: Only then switch to mainnet
// webServerUrl: 'https://zo-mainnet.n1.xyz'
```

---

## Emergency Procedures

### Scenario 1: Approaching Liquidation

**Symptoms:**
- Margin fraction dropping below 15%
- Liquidation price approaching current price
- Position showing high unrealized loss

**Immediate Actions:**
1. **Assess the situation** — How close to liquidation?
2. **Option A: Add margin** — Deposit more collateral
3. **Option B: Reduce position** — Close part of position
4. **Option C: Full exit** — Close entire position to preserve capital
5. **Never** — Wait and hope, add more leverage

### Scenario 2: API Unresponsive

**Symptoms:**
- Orders not going through
- Cannot read account data
- Connection timeouts

**Troubleshooting:**
1. Check local API status: `curl http://localhost:3000/health`
2. Check network connectivity
3. Restart local API service
4. Check N1 network status
5. Have backup plan for manual trading via UI

### Scenario 3: Unexpected Order Fills

**Symptoms:**
- Orders filling at unexpected prices
- Duplicate orders executed
- Orders you don't remember placing

**Investigation:**
1. Check order history
2. Look for stale orders from previous sessions
3. Verify no other bots/scripts running
4. Check for API key compromise
5. Cancel all pending orders immediately

### Emergency Contacts

- **01.xyz Support**: https://01.xyz/support
- **N1 Discord**: Community support channel
- **Status Page**: Check N1 network health

---

## Security Checklist

### Pre-Trading Security

☐ **Secure your private key** — Hardware wallet recommended (Ledger/Trezor)  
☐ **Secure your server** — Local API on encrypted machine  
☐ **Enable 2FA everywhere** — Email, exchange accounts  
☐ **Use dedicated trading wallet** — Don't mix with personal funds  
☐ **Test withdrawals** — Verify you can withdraw funds  
☐ **Document configurations** — Save API endpoints, market IDs  

### Ongoing Security

☐ **Monitor for unusual activity** — Set up alerts  
☐ **Keep software updated** — SDK, local API, OS  
☐ **Review access logs** — Check for unauthorized access  
☐ **Backup configurations** — API keys, settings  
☐ **Use rate limiting** — Don't overwhelm API  
☐ **Log out when done** — Clear sessions  

### What NOT To Do

❌ **Never share private keys** — With anyone, including "support"  
❌ **Never commit keys to git** — Use environment variables  
❌ **Never run local API on public server** — Local machine only  
❌ **Never ignore liquidation warnings** — Act immediately  
❌ **Never trade more than you can afford to lose** — Risk management first  

---

## Summary

**Remember the three pillars of safe trading:**

1. **Non-custodial = You are responsible** — No exchange to call for help
2. **Test everything first** — Devnet before mainnet, always
3. **Never give AI spending authority** — Human confirmation required

**When in doubt:**
- Ask questions
- Test on devnet
- Start small
- Keep learning

---

*Read [monitoring-guide.md](monitoring-guide.md) next for safe, read-only operations.*

### 01xyz-developer-sdk-reference.md

# SDK Reference: Nord.ts

> Complete reference for the @n1xyz/nord-ts TypeScript SDK.

The Nord SDK provides type-safe, ergonomic access to the 01.xyz trading infrastructure.

## Table of Contents

1. [Installation](#installation)
2. [Basic Initialization](#basic-initialization)
3. [Configuration](#configuration)
4. [Core Operations](#core-operations)
5. [Streaming Data](#streaming-data)
6. [Error Handling](#error-handling)
7. [Advanced Patterns](#advanced-patterns)

---

## Installation

### npm

```bash
npm install @n1xyz/nord-ts
```

### yarn

```bash
yarn add @n1xyz/nord-ts
```

### pnpm

```bash
pnpm install @n1xyz/nord-ts
```

### Peer Dependencies

```bash
npm install @solana/web3.js
```

---

## Basic Initialization

### Quick Start

```typescript
import { Nord } from '@n1xyz/nord-ts';
import { Connection } from '@solana/web3.js';

// 1. Create Solana connection
const connection = new Connection('https://api.mainnet-beta.solana.com');

// 2. Initialize Nord
const nord = await Nord.new({
  app: 'zoau54n5U24GHNKqyoziVaVxgsiQYnPMx33fKmLLCT5', // 01 Exchange App ID
  solanaConnection: connection,
  webServerUrl: 'https://zo-mainnet.n1.xyz',
});

console.log('✅ Nord initialized');

// 3. Fetch market data
const markets = await nord.getMarkets();
console.log(`Loaded ${markets.length} markets`);
```

### Devnet Initialization

```typescript
const nord = await Nord.new({
  app: 'zoau54n5U24GHNKqyoziVaVxgsiQYnPMx33fKmLLCT5',
  solanaConnection: new Connection('https://api.devnet.solana.com'),
  webServerUrl: 'https://zo-devnet.n1.xyz', // Devnet URL
});
```

### With Custom Local API

```typescript
const nord = await Nord.new({
  app: 'zoau54n5U24GHNKqyoziVaVxgsiQYnPMx33fKmLLCT5',
  solanaConnection: connection,
  webServerUrl: 'https://zo-mainnet.n1.xyz',
  localApiUrl: 'http://localhost:3000', // Your local API
});
```

---

## Configuration

### NordConfig Interface

```typescript
interface NordConfig {
  // Required
  app: string;                      // 01 Exchange App ID
  solanaConnection: Connection;     // Solana web3.js connection
  
  // Optional
  webServerUrl?: string;            // Default: mainnet
  localApiUrl?: string;             // Default: http://localhost:3000
  timeout?: number;                 // Request timeout (ms)
  retryAttempts?: number;           // Retry failed requests
}
```

### Environment-based Configuration

```typescript
// config.ts
import { Nord } from '@n1xyz/nord-ts';
import { Connection } from '@solana/web3.js';

const IS_DEV = process.env.NODE_ENV === 'development';

export const config = {
  app: process.env.NORD_APP_ID || 'zoau54n5U24GHNKqyoziVaVxgsiQYnPMx33fKmLLCT5',
  solanaRpc: IS_DEV 
    ? 'https://api.devnet.solana.com'
    : process.env.SOLANA_RPC || 'https://api.mainnet-beta.solana.com',
  webServerUrl: IS_DEV
    ? 'https://zo-devnet.n1.xyz'
    : process.env.NORD_WEBSERVER || 'https://zo-mainnet.n1.xyz',
  localApiUrl: process.env.LOCAL_API_URL || 'http://localhost:3000',
};

export async function createNordClient() {
  return Nord.new({
    app: config.app,
    solanaConnection: new Connection(config.solanaRpc),
    webServerUrl: config.webServerUrl,
    localApiUrl: config.localApiUrl,
  });
}
```

---

## Core Operations

### Markets

#### Get All Markets

```typescript
const markets = await nord.getMarkets();

// Market structure
interface Market {
  id: number;              // Numeric market ID
  symbol: string;          // e.g., "SOLUSD"
  name: string;            // e.g., "Solana"
  baseAsset: string;       // e.g., "SOL"
  quoteAsset: string;      // e.g., "USD"
  maxLeverage: number;     // e.g., 20
  minOrderSize: number;    // Minimum order quantity
  tickSize: number;        // Price increment
  maintenanceMargin: number; // Liquidation threshold
}
```

#### Get Single Market

```typescript
const market = await nord.getMarket(2); // SOLUSD
console.log(market.symbol, market.maxLeverage);
```

### Market Data

#### Get Orderbook

```typescript
const orderbook = await nord.getOrderbook(2);

interface Orderbook {
  marketId: number;
  symbol: string;
  bids: Array<[number, number]>;  // [[price, size], ...]
  asks: Array<[number, number]>;
  timestamp: number;
}

// Access best bid/ask
const bestBid = orderbook.bids[0];   // [price, size]
const bestAsk = orderbook.asks[0];
const spread = bestAsk[0] - bestBid[0];
```

#### Get Market Stats

```typescript
const stats = await nord.getMarketStats(2);

interface MarketStats {
  marketId: number;
  symbol: string;
  perpStats: {
    mark_price: number;
    index_price: number;
    funding_rate: number;      // Per 8-hour period
    volume_24h: number;        // USD volume
    open_interest: number;     // USD OI
    change_24h: number;        // 24h return
    high_24h: number;
    low_24h: number;
  };
  timestamp: number;
}
```

### Account Operations

#### Get Account (requires local API)

```typescript
const account = await nord.getAccount(walletAddress);

interface Account {
  address: string;
  totalCollateral: number;
  freeCollateral: number;
  totalPositionValue: number;
  totalAccountValue: number;
  marginFraction: number;
  maintenanceMarginRequired: number;
  positions: Position[];
  openOrders: Order[];
}

interface Position {
  marketId: number;
  side: 'long' | 'short';
  size: number;              // Positive for long, negative for short
  entryPrice: number;
  markPrice: number;
  unrealizedPnl: number;
  realizedPnl: number;
  liquidationPrice: number;
  cumulativeFunding: number;
}
```

#### Get Account Summary

```typescript
const summary = await nord.getAccountSummary(walletAddress);
// Quick overview without full position details
```

### Orders

#### Place Order

```typescript
const order = await nord.placeOrder({
  marketId: 2,              // SOLUSD
  side: 'buy',              // 'buy' or 'sell'
  size: 10.0,               // Size in base asset
  price: 145.00,            // Limit price (omit for market)
  
  // Optional
  orderType: 'limit',       // 'limit' | 'market' | 'ioc'
  postOnly: false,          // Maker-only order
  reduceOnly: false,        // Can only reduce position
  clientId: 'my-id-123',    // Custom ID for tracking
});

interface Order {
  id: string;
  clientId?: string;
  marketId: number;
  side: 'buy' | 'sell';
  size: number;
  price: number;
  orderType: string;
  status: 'open' | 'filled' | 'partially_filled' | 'cancelled';
  filledSize: number;
  remainingSize: number;
  avgPrice: number;
  createdAt: number;
}
```

#### Market Order

```typescript
const order = await nord.placeOrder({
  marketId: 2,
  side: 'buy',
  size: 10.0,
  orderType: 'market',
});
```

#### Stop-Loss / Take-Profit

```typescript
// Stop-loss limit
const stopLoss = await nord.placeOrder({
  marketId: 2,
  side: 'sell',
  size: 10.0,
  orderType: 'stopLimit',
  triggerPrice: 140.00,     // Trigger when price <= 140
  price: 139.50,            // Execute at this price
  reduceOnly: true,
});

// Take-profit limit
const takeProfit = await nord.placeOrder({
  marketId: 2,
  side: 'sell',
  size: 10.0,
  orderType: 'takeProfitLimit',
  triggerPrice: 160.00,     // Trigger when price >= 160
  price: 159.50,
  reduceOnly: true,
});
```

#### Cancel Orders

```typescript
// Cancel by ID
await nord.cancelOrder(orderId);

// Cancel all in market
await nord.cancelAllOrders(2);

// Cancel all globally
await nord.cancelAllOrders();

// Cancel by client ID
await nord.cancelByClientId('my-id-123');
```

#### Get Orders

```typescript
// Get all open orders
const openOrders = await nord.getOpenOrders();

// Get order by ID
const order = await nord.getOrder(orderId);

// Get order history
const history = await nord.getOrderHistory({ 
  limit: 100,
  startTime: Date.now() - 86400000, // Last 24h
});
```

### Fills

```typescript
// Get recent fills
const fills = await nord.getFills({ 
  limit: 50,
  marketId: 2,
});

interface Fill {
  id: string;
  orderId: string;
  marketId: number;
  side: 'buy' | 'sell';
  size: number;
  price: number;
  fee: number;
  feeRate: number;
  realizedPnl?: number;
  time: number;
}
```

### Position Management

```typescript
// Close specific position
await nord.closePosition(2); // Close SOL position

// Close all positions
await nord.closeAllPositions();

// Modify position (reduce only)
await nord.reducePosition({
  marketId: 2,
  targetSize: 5.0,  // Reduce to 5 SOL
});
```

### Deposits/Withdrawals

```typescript
// Deposit collateral
declare const deposit: (params: { token: string; amount: number }) => Promise<{
  signature: string;
  status: string;
}>;

await nord.deposit({
  token: 'USDC',
  amount: 10000.00,
});

// Withdraw
declare const withdraw: (params: { token: string; amount: number }) => Promise<{
  signature: string;
  status: string;
}>;

await nord.withdraw({
  token: 'USDC',
  amount: 5000.00,
});
```

---

## Streaming Data

### WebSocket Connection (if supported)

```typescript
// Subscribe to orderbook updates
const unsubscribe = nord.subscribeOrderbook(2, (update) => {
  console.log('Orderbook update:', update);
});

// Subscribe to trades
nord.subscribeTrades(2, (trade) => {
  console.log('Trade:', trade.price, trade.size);
});

// Subscribe to account updates
nord.subscribeAccount(walletAddress, (account) => {
  console.log('Account update:', account.marginFraction);
});

// Cleanup
unsubscribe();
```

### Polling Fallback

```typescript
class DataPoller {
  constructor(nord, interval = 5000) {
    this.nord = nord;
    this.interval = interval;
    this.subscribers = new Map();
  }
  
  subscribe(key, fetchFn, callback) {
    this.subscribers.set(key, { fetchFn, callback, lastData: null });
  }
  
  start() {
    this.timer = setInterval(async () => {
      for (const [key, sub] of this.subscribers) {
        try {
          const data = await sub.fetchFn();
          if (JSON.stringify(data) !== JSON.stringify(sub.lastData)) {
            sub.callback(data);
            sub.lastData = data;
          }
        } catch (err) {
          console.error(`Poll error for ${key}:`, err);
        }
      }
    }, this.interval);
  }
  
  stop() {
    clearInterval(this.timer);
  }
}

// Usage
const poller = new DataPoller(nord);

poller.subscribe('sol-ob', 
  () => nord.getOrderbook(2),
  (ob) => console.log('SOL orderbook updated')
);

poller.subscribe('account', 
  () => nord.getAccount(wallet),
  (acc) => console.log('Account updated')
);

poller.start();
```

---

## Error Handling

### NordError Types

```typescript
import { NordError, NordValidationError, NordNetworkError, NordAuthError } from '@n1xyz/nord-ts';

try {
  const order = await nord.placeOrder({...});
} catch (error) {
  if (error instanceof NordValidationError) {
    console.error('Validation failed:', error.field, error.message);
    // Fix and retry
  } else if (error instanceof NordNetworkError) {
    console.error('Network issue:', error.code);
    // Retry with backoff
  } else if (error instanceof NordAuthError) {
    console.error('Authentication failed - check local API');
    // Check local API status
  } else {
    console.error('Unknown error:', error);
  }
}
```

### Common Error Codes

| Error | Cause | Solution |
|-------|-------|----------|
| `INSUFFICIENT_MARGIN` | Not enough collateral | Add margin or reduce size |
| `INVALID_MARKET` | Wrong market ID | Check market list |
| `ORDER_TOO_SMALL` | Below min order size | Increase order size |
| `PRICE_TICK` | Price not aligned | Round to tick size |
| `RATE_LIMIT` | Too many requests | Slow down, add backoff |
| `LOCAL_API_ERROR` | Local API unreachable | Check connection |

### Retry Logic

```typescript
async function withRetry(operation, maxRetries = 3) {
  for (let i = 0; i < maxRetries; i++) {
    try {
      return await operation();
    } catch (error) {
      if (i === maxRetries - 1) throw error;
      
      // Only retry network errors
      if (error.code === 'NETWORK_ERROR' || error.code === 'TIMEOUT') {
        const delay = Math.pow(2, i) * 1000;
        console.log(`Retry ${i + 1}/${maxRetries} in ${delay}ms...`);
        await new Promise(r => setTimeout(r, delay));
      } else {
        throw error; // Don't retry validation errors
      }
    }
  }
}

// Usage
const order = await withRetry(() => 
  nord.placeOrder({ marketId: 2, side: 'buy', size: 10, orderType: 'market' })
);
```

---

## Advanced Patterns

### Batch Operations

```typescript
// Place multiple orders atomically
const orders = await nord.placeOrders([
  { marketId: 2, side: 'buy', size: 10, price: 140, orderType: 'limit' },
  { marketId: 2, side: 'sell', size: 10, price: 160, orderType: 'limit' },
  { marketId: 1, side: 'buy', size: 1, price: 3500, orderType: 'limit' },
]);

// All succeed or all fail (atomic)
```

### Bracket Orders

```typescript
async function placeBracketOrder(nord, params) {
  const { marketId, side, size, entryPrice, stopLoss, takeProfit } = params;
  
  // 1. Entry order
  const entry = await nord.placeOrder({
    marketId,
    side,
    size,
    price: entryPrice,
    orderType: 'limit',
  });
  
  // 2. Stop-loss (triggered when entry fills)
  const stopSide = side === 'buy' ? 'sell' : 'buy';
  const stop = await nord.placeOrder({
    marketId,
    side: stopSide,
    size,
    orderType: 'stopLimit',
    triggerPrice: stopLoss,
    price: stopSide === 'sell' ? stopLoss * 0.995 : stopLoss * 1.005,
    reduceOnly: true,
  });
  
  // 3. Take-profit
  const profit = await nord.placeOrder({
    marketId,
    side: stopSide,
    size,
    orderType: 'takeProfitLimit',
    triggerPrice: takeProfit,
    price: stopSide === 'sell' ? takeProfit * 0.995 : takeProfit * 1.005,
    reduceOnly: true,
  });
  
  return { entry, stop, profit };
}

// Usage
const bracket = await placeBracketOrder(nord, {
  marketId: 2,
  side: 'buy',
  size: 10,
  entryPrice: 145,
  stopLoss: 140,
  takeProfit: 155,
});
```

### Position Builder

```typescript
class PositionBuilder {
  constructor(nord) {
    this.nord = nord;
    this.intendedPositions = [];
  }
  
  add(marketId, side, size, leverage = 1) {
    this.intendedPositions.push({ marketId, side, size, leverage });
    return this;
  }
  
  async validate(account, markets) {
    const totalValue = account.totalCollateral;
    let requiredMargin = 0;
    
    for (const pos of this.intendedPositions) {
      const market = markets.find(m => m.id === pos.marketId);
      const notional = pos.size * market.markPrice;
      const margin = notional / pos.leverage;
      requiredMargin += margin;
      
      if (pos.leverage > market.maxLeverage) {
        throw new Error(`${market.symbol} exceeds max leverage ${market.maxLeverage}`);
      }
    }
    
    if (requiredMargin > totalValue * 0.8) {
      throw new Error(`Required margin $${requiredMargin} exceeds 80% of collateral`);
    }
    
    return { valid: true, requiredMargin };
  }
  
  async execute() {
    const account = await this.nord.getAccount();
    const markets = await this.nord.getMarkets();
    
    await this.validate(account, markets);
    
    const orders = this.intendedPositions.map(pos => ({
      marketId: pos.marketId,
      side: pos.side,
      size: pos.size,
      orderType: 'market', // Or use limit for precise entry
    }));
    
    return await this.nord.placeOrders(orders);
  }
}

// Usage
const builder = new PositionBuilder(nord);
const result = await builder
  .add(2, 'buy', 10, 5)    // 10 SOL at 5x
  .add(1, 'sell', 2, 3)    // Short 2 ETH at 3x
  .execute();
```

---

## Summary

### Quick Command Reference

| Operation | Method |
|-----------|--------|
| Initialize | `Nord.new(config)` |
| Markets | `nord.getMarkets()` |
| Orderbook | `nord.getOrderbook(id)` |
| Stats | `nord.getMarketStats(id)` |
| Account | `nord.getAccount(address)` |
| Place Order | `nord.placeOrder(params)` |
| Cancel Order | `nord.cancelOrder(id)` |
| Close Position | `nord.closePosition(marketId)` |
| Deposits | `nord.deposit({token, amount})` |

### TypeScript Tips

1. **Enable strict mode** in tsconfig.json for best type safety
2. **Use discriminated unions** for order status handling
3. **Define custom types** for your specific strategies
4. **Add runtime validation** with zod or io-ts

### Resources

- [npm Package](https://www.npmjs.com/package/@n1xyz/nord-ts)
- [01.xyz Docs](https://docs.01.xyz)
- [GitHub](https://github.com/n1-exchange)

---

*Next: See [examples/](examples/) for working code samples.*

### 01xyz-developer-trading-basics.md

# Trading Basics

> ⚠️ **GATED SECTION** — Trading operations require running a local API and understanding risk. Read [safety-first.md](safety-first.md) first.

This guide covers the fundamentals of placing orders, managing positions, and understanding the 01.xyz trading mechanics. **Only proceed after setting up your local API and completing testnet validation.**

## Prerequisites Checklist

☐ Read [safety-first.md](safety-first.md) and acknowledged risks  
☐ Set up local API following [sdk-reference.md](sdk-reference.md)  
☐ Tested on devnet with fake funds  
☐ Understand margin requirements and liquidation mechanics  
☐ Have stop-loss strategy in place  

---

## Table of Contents

1. [Market IDs Reference](#market-ids-reference)
2. [Order Types](#order-types)
3. [Position Lifecycle](#position-lifecycle)
4. [Margin Requirements](#margin-requirements)
5. [Order Placement](#order-placement)
6. [Post-Order Monitoring](#post-order-monitoring)

---

## Market IDs Reference

01.xyz uses **numeric market IDs** in all API calls. Symbols are for display only.

### Common Markets

| ID | Symbol | Name | Max Leverage | Min Size | Tick Size | Maint. Margin |
|----|--------|------|--------------|----------|-----------|---------------|
| 0 | BTCUSD | Bitcoin | 20x | 0.001 BTC | $0.50 | 5% |
| 1 | ETHUSD | Ethereum | 20x | 0.01 ETH | $0.10 | 5% |
| 2 | SOLUSD | Solana | 20x | 0.1 SOL | $0.01 | 5% |
| 3 | HYPEUSD | Hyperliquid | 10x | 1 HYPE | $0.001 | 10% |
| 4 | JUPUSD | Jupiter | 10x | 1 JUP | $0.0001 | 10% |
| 5 | JTOUSD | Jito | 10x | 0.1 JTO | $0.01 | 10% |

### Getting Full Market List

```javascript
const markets = await fetch('https://zo-mainnet.n1.xyz/info').json();
console.table(markets.markets.map(m => ({
  id: m.id,
  symbol: m.symbol,
  maxLeverage: m.maxLeverage,
  tickSize: m.tickSize
})));
```

**Important:**
- Always verify the market ID before placing orders
- IDs can change; fetch from `/info` periodically
- Trading with wrong ID = trading wrong asset!

---

## Order Types

01.xyz supports multiple order types for different trading strategies.

### Limit Order

**Purpose**: Buy/sell at specific price or better  
**Use When**: You want control over entry price

```javascript
{
  marketId: 2,
  side: 'buy',        // 'buy' or 'sell'
  size: 10.0,         // In base asset (SOL)
  price: 145.00,      // Limit price
  orderType: 'limit',
  postOnly: false,    // true = maker only, rejects if would fill
  reduceOnly: false   // true = can only close positions
}
```

### Market Order

**Purpose**: Immediate fill at best available price  
**Use When**: Speed matters more than price precision  
**Warning**: Can have significant slippage in thin markets

```javascript
{
  marketId: 2,
  side: 'buy',
  size: 10.0,
  orderType: 'market'
}
```

### IOC (Immediate-or-Cancel)

**Purpose**: Fill immediately or cancel unfilled portion  
**Use When**: You don't want resting orders

```javascript
{
  marketId: 2,
  side: 'buy',
  size: 10.0,
  price: 145.50,
  orderType: 'ioc'
}
```

### Post-Only

**Purpose**: Ensure maker rebate (limit order that can't fill as taker)  
**Use When**: Providing liquidity, want lower fees  

```javascript
{
  marketId: 2,
  side: 'buy',
  size: 10.0,
  price: 144.80,      // Below best ask
  orderType: 'limit',
  postOnly: true
}
```

### Reduce-Only

**Purpose**: Only close/reduce existing position, never increase  
**Use When**: Closing positions, taking profit, stop-losses  

```javascript
{
  marketId: 2,
  side: 'sell',
  size: 100.0,
  price: 150.00,
  orderType: 'limit',
  reduceOnly: true    // Won't open new short if no long position
}
```

### Trigger Orders (Stop-Loss / Take-Profit)

**Purpose**: Execute when price reaches trigger level  
**Use When**: Setting stop-losses, take-profit levels

```typescript
// Stop-loss: trigger when price falls below $140
{
  marketId: 2,
  side: 'sell',
  size: 10.0,
  orderType: 'stopLimit',
  triggerPrice: 140.00,
  price: 139.50,      // Execution price after trigger
  reduceOnly: true
}

// Take-profit: trigger when price rises above $160
{
  marketId: 2,
  side: 'sell',
  size: 10.0,
  orderType: 'takeProfitLimit',
  triggerPrice: 160.00,
  price: 159.50,
  reduceOnly: true
}
```

### Order Type Summary

| Type | Time Priority | Partial Fills | Resting | Typical Use |
|------|---------------|---------------|---------|-------------|
| **Limit** | Price-time | Yes | Yes | Entry orders, maker orders |
| **Market** | Immediate | Yes | No | Quick entry/exit |
| **IOC** | Immediate | Yes | No | Quick fill, no resting |
| **Post-Only** | Price-time | Yes | Yes | Guaranteed maker |
| **Reduce-Only** | Any | Yes | Varies | Closing positions |
| **Stop Market** | Trigger-based | Yes | No | Stop-loss |
| **Stop Limit** | Trigger-based | Yes | Yes | Controlled stop-loss |

---

## Position Lifecycle

### Opening a Position

```
1. Check account status
   ↓
2. Calculate margin requirement
   ↓
3. Place order (limit/market)
   ↓
4. Monitor fills
   ↓
5. Position opened
```

### Position States

| State | Description | PnL Realized? |
|-------|-------------|---------------|
| **Open** | Active position, subject to funding | No |
| **Closing** | Order placed to close, pending fill | No |
| **Closed** | Position fully closed | Yes |
| **Liquidated** | Forcibly closed by system | Yes (loss) |

### Monitoring Open Positions

```javascript
async function monitorPosition(walletAddress) {
  const account = await nord.getAccount(walletAddress);
  
  for (const position of account.positions) {
    const market = await nord.getMarket(position.marketId);
    const stats = await nord.getMarketStats(position.marketId);
    
    const unrealizedPnl = position.size * (stats.mark_price - position.entryPrice);
    const fundingPaid = position.cumulativeFunding;
    const netPnl = unrealizedPnl - fundingPaid;
    
    console.log(`${market.symbol} Position:`);
    console.log(`  Size: ${position.size} (${position.side})`);
    console.log(`  Entry: $${position.entryPrice}`);
    console.log(`  Mark: $${stats.mark_price}`);
    console.log(`  Unrealized PnL: $${unrealizedPnl.toFixed(2)}`);
    console.log(`  Funding Paid: $${fundingPaid.toFixed(2)}`);
    console.log(`  Net PnL: $${netPnl.toFixed(2)}`);
    console.log(`  Liquidation: $${position.liquidationPrice}`);
  }
}
```

### Closing Positions

```javascript
// Method 1: Market close (quick exit)
await nord.placeOrder({
  marketId: 2,
  side: 'sell',       // Opposite of position
  size: 10.0,         // Full position size
  orderType: 'market',
  reduceOnly: true
});

// Method 2: Limit close (target exit price)
await nord.placeOrder({
  marketId: 2,
  side: 'sell',
  size: 10.0,
  price: 150.00,
  orderType: 'limit',
  reduceOnly: true
});
```

---

## Margin Requirements

### Key Metrics

| Metric | Formula | Safe Zone | Danger Zone |
|--------|---------|-----------|-------------|
| **Margin Fraction** | `Account Value / Total Position Notional` | > 20% | < 10% |
| **Maintenance Margin** | Market-specific (5-10%) | N/A | < Required |
| **Leverage** | `Position Size / Collateral` | < 10x | > 20x |

### Margin Fraction Explained

```
Margin Fraction = (Collateral + Unrealized PnL) / Position Notional

Example:
- Collateral: $10,000
- Position: 100 SOL @ $150 = $15,000 notional
- Unrealized PnL: -$500

Margin Fraction = ($10,000 - $500) / $15,000 = 63.3%
Leverage = $15,000 / $9,500 = 1.58x
```

### Checking Account Health

```javascript
async function checkHealth(walletAddress) {
  const account = await nord.getAccount(walletAddress);
  
  const health = {
    marginFraction: account.marginFraction,
    totalCollateral: account.totalCollateral,
    freeCollateral: account.freeCollateral,
    totalPositionValue: account.totalPositionValue,
    maintenanceMargin: account.maintenanceMarginRequired,
    liquidationRisk: 'NONE'
  };
  
  if (health.marginFraction < 0.10) {
    health.liquidationRisk = 'CRITICAL';
  } else if (health.marginFraction < 0.15) {
    health.liquidationRisk = 'HIGH';
  } else if (health.marginFraction < 0.20) {
    health.liquidationRisk = 'MODERATE';
  }
  
  return health;
}
```

### Adding Collateral

If margin fraction drops too low, add collateral:

```javascript
// Depositing USDC as collateral
await nord.deposit({
  token: 'USDC',
  amount: 5000.00
});
```

---

## Order Placement

### Using Nord SDK

```typescript
import { Nord } from '@n1xyz/nord-ts';

// Initialize with local API connection
const nord = await Nord.new({
  app: 'zoau54n5U24GHNKqyoziVaVxgsiQYnPMx33fKmLLCT5',
  solanaConnection: connection,
  webServerUrl: 'https://zo-mainnet.n1.xyz',
  // Local API handles signing
});

// Place a limit buy order
const order = await nord.placeOrder({
  marketId: 2,          // SOLUSD
  side: 'buy',
  size: 10.0,
  price: 140.00,
  orderType: 'limit',
  postOnly: false,
  reduceOnly: false
});

console.log('Order placed:', order.id);
```

### Order Validation

Before placing any order, validate:

```javascript
function validateOrder(order, account, market) {
  const errors = [];
  
  // 1. Check market exists
  if (!market) errors.push('Invalid market ID');
  
  // 2. Check size >= min
  if (order.size < market.minOrderSize) {
    errors.push(`Size below minimum (${market.minOrderSize})`);
  }
  
  // 3. Check price tick alignment
  if (order.price % market.tickSize !== 0) {
    errors.push(`Price not aligned to tick size (${market.tickSize})`);
  }
  
  // 4. Check free collateral (if not reduceOnly)
  if (!order.reduceOnly) {
    const marginRequired = order.size * order.price / market.maxLeverage;
    if (marginRequired > account.freeCollateral) {
      errors.push(`Insufficient free collateral (need $${marginRequired.toFixed(2)})`);
    }
  }
  
  // 5. Check position limit
  const totalPosition = account.positions
    .filter(p => p.marketId === order.marketId)
    .reduce((sum, p) => sum + Math.abs(p.size), 0);
  
  if (totalPosition + order.size > market.maxPositionSize) {
    errors.push('Position would exceed maximum allowed');
  }
  
  return {
    valid: errors.length === 0,
    errors
  };
}
```

### Cancelling Orders

```javascript
// Cancel specific order
await nord.cancelOrder(orderId);

// Cancel all orders in market
await nord.cancelAllOrders(marketId);

// Cancel all orders across all markets
await nord.cancelAllOrders();
```

---

## Post-Order Monitoring

### Tracking Order Status

```javascript
async function monitorOrder(orderId) {
  const order = await nord.getOrder(orderId);
  
  switch (order.status) {
    case 'open':
      console.log(`Order ${orderId} resting at ${order.price}`);
      break;
    case 'filled':
      console.log(`Order ${orderId} filled: ${order.filledSize} @ ${order.avgPrice}`);
      break;
    case 'partially_filled':
      console.log(`Order ${orderId} partially filled: ${order.filledSize}/${order.size}`);
      break;
    case 'cancelled':
      console.log(`Order ${orderId} cancelled`);
      break;
    default:
      console.log(`Order ${orderId} status: ${order.status}`);
  }
  
  return order;
}
```

### Fill Notifications

```javascript
// Poll for fills
setInterval(async () => {
  const fills = await nord.getFills({ since: lastCheckTime });
  
  for (const fill of fills) {
    console.log(`💰 Fill: ${fill.size} ${fill.symbol} @ $${fill.price}`);
    console.log(`   Fee: $${fill.fee} | PnL: $${fill.realizedPnl || 0}`);
  }
  
  lastCheckTime = Date.now();
}, 5000);
```

---

## Local API Setup Required Note

⚠️ **Important**: All trading operations require running the 01.xyz local API.

### Why Local API?

| Feature | Local API | Direct HTTP |
|---------|-----------|-------------|
| Signing transactions | ✅ Yes | ❌ No |
| Private key access | ✅ Secure (local) | ❌ Impossible |
| Account data | ✅ Yes | ❌ No |
| Public market data | ✅ Yes | ✅ Yes |

### Quick Setup

```bash
# Install local API (check 01.xyz docs for latest)
npm install -g @n1xyz/local-api

# Configure (requires your Solana wallet)
nord-local-api config

# Start server
nord-local-api start --port 3000

# Test connection
curl http://localhost:3000/health
```

### Environment Variables

```bash
# .env
LOCAL_API_URL=http://localhost:3000
SOLANA_RPC_URL=https://api.mainnet-beta.solana.com
WALLET_ADDRESS=YourAddressHere
```

---

## Summary

### Key Takeaways

1. **Market IDs** — Always verify numeric IDs, not symbols
2. **Order types** — Choose appropriate type for your strategy
3. **Reduce-only** — Use when closing positions to avoid accidents
4. **Margin health** — Monitor margin fraction, add collateral if needed
5. **Test on devnet** — Always validate before mainnet

### Safety Checklist (Before Every Trade)

☐ Double-check market ID  
☐ Verify order size and price  
☐ Confirm order type (limit/market/ioc)  
☐ Check margin impact  
☐ Set reduceOnly if closing  
☐ Have stop-loss planned  
☐ Tested same logic on devnet  

---

*Next: Read [risk-management.md](risk-management.md) for comprehensive risk strategies.*


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "bouncyknighter",
  "slug": "01-exchange-kill",
  "displayName": "01-exchange-skill(not official)",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770209823759,
    "commit": "https://github.com/clawdbot/skills/commit/7389b296051adbc3f3961bb2924d5f4acd683fc9"
  },
  "history": []
}
```

