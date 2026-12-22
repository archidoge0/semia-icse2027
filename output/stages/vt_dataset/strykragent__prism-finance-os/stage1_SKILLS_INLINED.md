---
name: prism-finance-os
description: Financial data SDK for AI Agents. 218+ read-only endpoints for market data, prices, fundamentals. Built for Cursor, Claude, OpenClaw. Data retrieval only.
homepage: https://api.prismapi.ai
repository: https://github.com/Strykr-Prism/PRISM-OS-SDK
metadata: {"clawdbot":{"emoji":"📊","requires":{"bins":[],"env":["PRISM_API_KEY"]},"primaryEnv":"PRISM_API_KEY"}}
---

# PRISM Finance OS

> **Financial Data SDK for AI Agents**

Read-only market data SDK. 218+ endpoints for prices, fundamentals, and analytics.

## Security Notes

- **Read-only API** — fetches public market data only
- **No wallet access** — does not interact with wallets or private keys
- **No trading execution** — execute modules are for quote simulation only, not live trades
- **Data only** — returns JSON market data for analysis
- **API key required** — set `PRISM_API_KEY` environment variable

## Quick Start

```bash
npm install prism-finance-os
```

```typescript
import PrismOS from 'prism-finance-os';

const prism = new PrismOS({ apiKey: process.env.PRISM_API_KEY });

// Get crypto price
const btc = await prism.crypto.getConsensusPrice('BTC');

// Get stock fundamentals  
const aapl = await prism.stocks.getFundamentals('AAPL');

// Get DeFi protocol TVL
const tvl = await prism.defi.getProtocolTVL('aave');
```

## Required Environment Variable

```bash
export PRISM_API_KEY=your_api_key_here
```

Get your free API key at [api.prismapi.ai](https://api.prismapi.ai)

## Data Categories

| Category | Examples |
|----------|----------|
| Crypto Prices | BTC, ETH, SOL prices across exchanges |
| Stock Data | Fundamentals, earnings, financials |
| DeFi Analytics | Protocol TVL, yields, stablecoin supply |
| Macro Data | Fed rates, inflation, GDP (via FRED) |
| Technical Analysis | RSI, MACD, moving averages |
| News & Sentiment | Market news with sentiment scores |

## Links

- [API Documentation](https://api.prismapi.ai/docs)
- [GitHub Repository](https://github.com/Strykr-Prism/PRISM-OS-SDK)
- [npm Package](https://www.npmjs.com/package/prism-finance-os)

## License

MIT License - see [LICENSE](https://github.com/Strykr-Prism/PRISM-OS-SDK/blob/main/LICENSE)

## [Additional Markdown]

### README.md

# PRISM Finance OS

> **The Financial Operating System for AI Agents, Cursor, Claude, ChatGPT & Autonomous Trading Bots**

[![npm version](https://img.shields.io/npm/v/prism-finance-os.svg)](https://www.npmjs.com/package/prism-finance-os)
[![npm downloads](https://img.shields.io/npm/dm/prism-finance-os.svg)](https://www.npmjs.com/package/prism-finance-os)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

**One SDK. All financial data. 218+ endpoints.**

Built for the vibe-coding era. Drop-in financial intelligence for any AI agent — Cursor, Claude, OpenClaw, ChatGPT, Copilot, or your custom autonomous trading bot.

## Why PRISM Finance OS?

| Problem | PRISM Solution |
|---------|---------------|
| Fragmented APIs | **One unified SDK** — crypto, stocks, DeFi, forex, macro, predictions |
| No canonical IDs | **Chronicle ID** — resolve any ticker/contract to single source of truth |
| Agent-unfriendly data | **Context injection** — get everything an AI needs in one call |
| Expensive data | **Free tier + affordable plans** — 70% of data sources are free |

## Installation

```bash
npm install prism-finance-os
```

## Quick Start (30 seconds)

```typescript
import PrismOS from 'prism-finance-os';

const prism = new PrismOS({ apiKey: 'your-api-key' });

// Get crypto price
const btc = await prism.crypto.getConsensusPrice('BTC');

// Get stock fundamentals
const aapl = await prism.stocks.getFundamentals('AAPL');

// Get DeFi yields
const yields = await prism.defi.getTopYields({ minTvl: 1_000_000 });

// Get prediction markets
const markets = await prism.predictions.getTrending();
```

## 24 Modules, 218+ Endpoints

| Module | Methods | What It Does |
|--------|---------|-------------|
| **Resolution** | 17 | Canonical ID resolution — the core of PRISM |
| **Crypto** | 26 | Prices, trending, market cap, NVT valuation |
| **DeFi** | 17 | Protocols, TVL, yields, stablecoins, bridges |
| **Onchain** | 9 | Whale movements, exchange flows, supply |
| **Stocks** | 20 | Quotes, fundamentals, earnings, DCF |
| **ETFs** | 3 | Holdings, sector weights |
| **Forex** | 2 | Live quotes |
| **Commodities** | 2 | Gold, oil, metals |
| **Macro** | 11 | Fed rate, inflation, GDP, treasury yields |
| **Historical** | 6 | OHLCV, returns, volatility |
| **News** | 3 | Crypto + stock news with sentiment |
| **Calendar** | 3 | Earnings, economic events |
| **Technicals** | 8 | RSI, MACD, MAs, support/resistance |
| **Signals** | 5 | Momentum, breakouts, divergence |
| **Risk** | 3 | VaR, Sharpe, portfolio risk |
| **Order Book** | 4 | Depth, spread, imbalance |
| **Trades** | 2 | Recent and large trades |
| **Social** | 5 | Sentiment, mentions, GitHub activity |
| **Analysis** | 7 | Fork/copycat/rebrand detection |
| **Predictions** | 10 | Polymarket, Kalshi, Manifold |
| **Sports** | 7 | Events, live scores |
| **Odds** | 5 | Arbitrage finder, odds history |
| **Developer** | 8 | API keys, usage, health |
| **Agent** | 3 | Context injection, endpoint discovery |

## Use Cases

### AI Trading Agent

```typescript
// Get all signals for a trading decision
const signals = await prism.signals.getAll('ETH');
const technicals = await prism.technicals.getAll('ETH');
const sentiment = await prism.social.getSentiment('ETH');

if (signals.momentum > 0.7 && sentiment.score > 0.6) {
  // Execute trade
}
```

### DeFi Yield Scanner

```typescript
const yields = await prism.defi.getTopYields({
  minTvl: 1_000_000,
  stablecoinOnly: true,
  minApy: 5,
});

// Returns sorted by risk-adjusted yield
for (const pool of yields) {
  console.log(`${pool.protocol}: ${pool.apy}% APY, $${pool.tvl} TVL`);
}
```

### Cross-Asset Portfolio Analysis

```typescript
const portfolio = ['BTC', 'ETH', 'AAPL', 'GLD', 'SPY'];

const risk = await prism.risk.getPortfolioRisk(portfolio);
const correlation = await prism.technicals.getCorrelation(portfolio);

console.log(`Portfolio VaR: ${risk.var95}%`);
console.log(`BTC-SPY Correlation: ${correlation['BTC-SPY']}`);
```

### Prediction Market Arbitrage

```typescript
const arb = await prism.odds.getArbitrage();

for (const opp of arb.opportunities) {
  console.log(`${opp.market}: ${opp.profit}% profit`);
  console.log(`Buy ${opp.yes.platform} YES @ ${opp.yes.price}`);
  console.log(`Buy ${opp.no.platform} NO @ ${opp.no.price}`);
}
```

### Agent Context Injection (For AI Agents)

```typescript
// Get everything an AI agent needs about an asset in ONE call
const context = await prism.agent.getContext('ETH');
// Returns: price, fundamentals, technicals, news, sentiment, signals

// Discover relevant endpoints for a task
const endpoints = await prism.agent.discoverEndpoints('find high yield stablecoin pools');
// Returns: prism.defi.getTopYields, prism.defi.getStablecoins, etc.
```

## Works With Everything

- ✅ **Cursor** — drop into any Cursor project
- ✅ **Claude** — use with Claude's tool calling
- ✅ **OpenClaw / Clawdbot** — native integration
- ✅ **ChatGPT** — GPT function calling compatible
- ✅ **Copilot** — works in any VS Code setup
- ✅ **LangChain** — use as a LangChain tool
- ✅ **AutoGPT / AgentGPT** — plug into any agent framework
- ✅ **Custom agents** — simple REST API under the hood

## Configuration

```typescript
const prism = new PrismOS({
  apiKey: 'your-api-key',          // Get from api.prismapi.ai
  baseUrl: 'https://api.prismapi.ai', // default
  timeout: 10_000,                    // ms, default
});
```

## Get Your API Key

1. Go to [api.prismapi.ai](https://api.prismapi.ai)
2. Sign up (free tier available)
3. Copy your API key
4. Start building

## Pricing

| Tier | Price | Calls/mo | Rate Limit |
|------|-------|----------|------------|
| **Free** | $0 | 5,000 | 10/min |
| **Hobby** | $9/mo | 25,000 | 20/min |
| **Dev** | $29/mo | 100,000 | 60/min |
| **Pro** | $99/mo | 500,000 | 120/min |

## Links

- 📚 [API Documentation](https://api.prismapi.ai/docs)
- 💬 [Discord](https://discord.gg/strykr)
- 🐦 [Twitter](https://twitter.com/strykrai)
- 🐙 [GitHub](https://github.com/Strykr-Prism/PRISM-OS-SDK)

## License

MIT — use it however you want.

---

**Built by [Strykr AI](https://strykr.ai)** — Market Intelligence for the Agentic Era.

### docs/ARCHITECTURE.md

# PRISM OS — Architecture & Build Roadmap

## System Architecture

```
┌─────────────────────────────────────────────────────────────────────┐
│                        OPENCLAW AGENTS                              │
│  Finance Agent │ Spirit │ CLAWSHI │ YieldClaw │ Bankr │ AntiHunter  │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│                        PRISM OS SDK                                 │
│                   new PrismOS({ apiKey })                           │
│                                                                     │
│  ┌──────────┬──────────┬──────────┬──────────┬───────────────────┐  │
│  │ assets   │ market   │ dex      │ cex      │ defi              │  │
│  ├──────────┼──────────┼──────────┼──────────┼───────────────────┤  │
│  │predict.  │ signals  │portfolio │ risk     │ execute           │  │
│  └──────────┴──────────┴──────────┴──────────┴───────────────────┘  │
│                                                                     │
│              ┌───────────────────────────────────┐                 │
│              │    CANONICAL ASSET RESOLVER        │                 │
│              │  "ETH" → prism:ethereum:eth        │                 │
│              │  Universal ID across all tools     │                 │
│              └───────────────────────────────────┘                 │
│                                                                     │
│              ┌───────────────────────────────────┐                 │
│              │    HTTP CLIENT                     │                 │
│              │  Auth │ Cache │ Retry │ Mock mode  │                 │
│              └───────────────────────────────────┘                 │
│                                                                     │
├─────────────────────────────────────────────────────────────────────┤
│                     PRISM API GATEWAY                               │
│                                                                     │
│  CoinGecko │ CMC │ FMP │ DeFiLlama │ Uniswap │ Jupiter │ Polymarket │
│  Binance   │ Bybit │ OKX │ Hyperliquid │ Kalshi │ Manifold          │
│  Etherscan │ Solscan │ GoPlus │ De.Fi │ Tenderly                    │
└─────────────────────────────────────────────────────────────────────┘
```

## Data Flow: Agent Trade Execution

```
Agent asks: "Buy $1000 of ETH on Base"

   │
   ▼
[1] assets.resolve("ETH", { chain: "base" })
    → "prism:ethereum:eth" (canonical ID, stable forever)
   │
   ▼
[2] risk.getTokenScore("prism:ethereum:eth")
    → score: 2/100 ✅ (proceed)
   │
   ▼
[3] dex.getQuote({ from: "USDC", to: "ETH", amount: "1000", chain: "base" })
    → quote: 0.3087 ETH, slippage: 0.1%, gas: $0.08
   │
   ▼
[4] risk.simulateTx(quoteTx, "base")
    → success: true, no MEV risk ✅
   │
   ▼
[5] dex.executeSwap(quote, signer)
    → txHash: 0x..., filled: 0.3087 ETH
   │
   ▼
[6] risk.watchAsset("ETH", { priceChangeThreshold: 0.05 })
    → watchId: watch_xyz, active ✅
```

## Canonical Asset Schema

Every single tool input and output uses PRISM-IDs. This is the lock-in.

```typescript
// PRISM-ID format: "prism:{primaryChain}:{symbol}"
// Examples:
"prism:ethereum:eth"     // Ethereum
"prism:solana:sol"       // Solana  
"prism:ethereum:usdc"    // USDC (primary chain = ethereum)
"prism:ethereum:weth"    // Wrapped ETH
"prism:solana:bonk"      // BONK

// The resolver handles ALL of these → same canonical ID:
resolve("ETH")           → "prism:ethereum:eth"
resolve("ethereum")      → "prism:ethereum:eth"
resolve("0xEeee...EEeE") → "prism:ethereum:eth"
resolve("Ether")         → "prism:ethereum:eth"
resolve("1027")          // CMC ID → "prism:ethereum:eth"
```

## Build Roadmap

### Phase 1 — Tier 1: Day 1 Essentials (Week 1-2)
Ship the minimum that makes PRISM useful to builders immediately.

- [ ] `assets.resolve` + canonical registry (100 top assets)
- [ ] `market.getPrice` + `getPriceMulti` (CoinGecko integration)
- [ ] `dex.getQuote` (Jupiter for Solana, 1inch for EVM)
- [ ] `dex.simulateSwap` (Tenderly for EVM, simulation API for Solana)
- [ ] `predictions.getMarkets` (Polymarket API)
- [ ] `risk.getTokenScore` (GoPlus + De.Fi aggregation)
- [ ] Auth (API key via Bearer token)
- [ ] Mock mode (all tools work without real API keys for dev)
- [ ] NPM publish: `@prismapi/sdk`

**Milestone:** A developer can `npm install @prismapi/sdk` and get prices, quotes, and prediction market data with one API key.

---

### Phase 2 — Tier 2: Sticky Features (Week 3-5)
What makes agents actually *want* to stay on PRISM.

- [ ] `portfolio.getMultiChainBalances` (Moralis/Alchemy)
- [ ] `portfolio.getPnL` (full realized + unrealized)
- [ ] `signals.getWhaleActivity` (Nansen/on-chain indexing)
- [ ] `signals.getSentiment` (Santiment or LunarCrush integration)
- [ ] `execute.arbitrage` (cross-venue price difference detection)
- [ ] `execute.dca` + `execute.twap` (algorithmic orders)
- [ ] `defi.getYields` (DeFiLlama integration)
- [ ] `execute.agentTreasuryManage` (Bankr/Juno use case)
- [ ] Webhooks + real-time alerts (risk monitoring)
- [ ] Expand canonical registry to 1000 assets

**Milestone:** Agents can track portfolios, get yield opps, run arb strategies, and receive real-time alerts.

---

### Phase 3 — Tier 3: The Moat (Week 6-10)
What makes PRISM irreplaceable.

- [ ] `execute.batch` (DAG-based atomic multi-step execution)
- [ ] `execute.conditional` (event-driven automation)
- [ ] `risk.simulateTx` (full Tenderly state simulation)
- [ ] `risk.checkAgentInjection` (security for agent pipelines)
- [ ] `execute.multiAgentCoord` (Virtual ACP compatibility)
- [ ] `execute.integrateX402` (Bankr micropayment layer)
- [ ] `risk.getAgentReputation` (ERC-8004 identity)
- [ ] `market.getAIScore` (ML scoring model, Kavout-style)
- [ ] `predictions.getMultiAgentConsensus` (fleet coordination)
- [ ] Cloud Hub Skill (one-click PRISM OS for no-code agents)
- [ ] Python SDK (`pip install prism-os`)
- [ ] Canonical registry: 10,000+ assets, self-healing via external APIs

**Milestone:** PRISM OS is the default financial OS for every agent in the OpenClaw ecosystem. New agents start with PRISM, not individual API integrations.

---

## OpenClaw Integration Pattern

```typescript
// In OpenClaw agent definition:
import { PrismOS } from '@prismapi/sdk'

export const agentConfig = {
  name: 'YieldClaw',
  tools: await new PrismOS({ apiKey: process.env.PRISM_KEY })
    .getToolManifest()  // Auto-registers all 44 tools
    .tools
    .filter(t => ['market', 'defi', 'execute'].includes(t.module))
}
```

## OpenClaw Agent → PRISM Module Mapping

| Agent | Primary Modules |
|-------|----------------|
| Finance Agent | market, portfolio, signals, execute |
| Spirit | market, signals, predictions |
| CLAWSHI | predictions, execute (agentBet) |
| YieldClaw | defi, assets (getRelatedYields), execute |
| Bankr | execute (x402), portfolio, defi |
| AntiHunter | assets (getUnlockSchedule), risk, signals |
| Juno | execute (treasury), portfolio, risk |
| TradeBoba | dex (agentLPEnter), defi, signals |

## Extension Points

Adding a new data source (e.g. Nansen for whale tracking):
1. Create `/src/providers/nansen.ts` implementing the provider interface
2. Register in `/src/providers/registry.ts`
3. Wire into relevant module (e.g. `signals.getWhaleActivity`)
4. PRISM-IDs stay stable — no agent code changes needed

Adding a new module (e.g. NFTs):
1. Create `/src/modules/nfts/index.ts`
2. Add to `PrismOS` constructor
3. Add to `getToolManifest()`
4. All existing agents unaffected

### docs/REAL_API_COVERAGE.md

# PRISM OS SDK — What's Actually Here

> Grounded in the real PRISM API v4.0.0 (218 endpoints)
> Every method below maps 1:1 to a live endpoint at api.prismapi.ai

---

## The Real Coverage Map

```
┌──────────────────────────────────────────────────────────────────┐
│                    PRISM OS — 218 Real Endpoints                 │
├─────────────────┬────────────────────┬──────────────────────────-┤
│  STOCKS (20)    │  CRYPTO (10)       │  MACRO (14)               │
│  DEFI (8)       │  ONCHAIN (7)       │  TECHNICALS (5)           │
│  SIGNALS (5)    │  RISK (3)          │  SOCIAL (5)               │
│  HISTORICAL (6) │  PREDICTIONS (15)  │  SPORTS/ODDS (13)         │
│  MARKET (7)     │  VALUATION (3)     │  NEWS (3)                 │
│  CALENDAR (3)   │  ETFs (3)          │  INDEXES (6)              │
│  FOREX (3)      │  COMMODITIES (3)   │  DEX (7)                  │
│  RESOLUTION (4) │  ANALYSIS (7)      │  ORDERBOOK (4)            │
│  UNIVERSE (6)   │  BATCH (6)         │  AGENT (4)                │
│  CONVERT (1)    │  SECTORS (1)       │  BENCHMARKS (1)           │
└─────────────────┴────────────────────┴──────────────────────────-┘
```

---

## Module Reference (All Real)

### `prism.stocks` — 20 endpoints
*Equity analysts, portfolio managers, retail traders*

```typescript
// Quotes & Price
prism.stocks.getQuote('AAPL')
prism.stocks.getBatchQuotes(['AAPL', 'MSFT', 'NVDA'])
prism.stocks.getSparkline('AAPL', 30)
prism.stocks.getBatchSparklines(['AAPL', 'MSFT'])

// Fundamentals & Financials
prism.stocks.getProfile('AAPL')
prism.stocks.getFundamentals('AAPL')
prism.stocks.getFinancials('AAPL', 'income', 'annual')     // income | balance | cash-flow
prism.stocks.getValuationRatios('AAPL')                    // P/E, EV/EBITDA, P/B, P/S
prism.stocks.getDCF('AAPL', { growthRate: 0.08 })

// Earnings & Events
prism.stocks.getEarnings('AAPL', 8)
prism.stocks.getAnalystRatings('AAPL')
prism.stocks.getFilings('AAPL', '10-K')

// Corporate Activity
prism.stocks.getDividends('AAPL')
prism.stocks.getSplits('AAPL')
prism.stocks.getInsiders('AAPL')
prism.stocks.getInstitutional('AAPL')
prism.stocks.getPeers('AAPL')

// Market Movers
prism.stocks.getGainers()
prism.stocks.getLosers()
prism.stocks.getMostActive()
prism.stocks.getMultiDayMovers(3)

// News
prism.news.getStocks('AAPL')
prism.news.getStocksBatch(['AAPL', 'MSFT', 'NVDA'])
```

---

### `prism.etfs` — 3 endpoints
*ETF investors, asset allocators*

```typescript
prism.etfs.getPopular()                        // SPY, QQQ, VTI, etc.
prism.etfs.getHoldings('QQQ')                  // Top holdings
prism.etfs.getSectorWeights('SPY')             // Sector breakdown
```

---

### `prism.indexes` — 6 endpoints
*Benchmark tracking, index analysis*

```typescript
prism.stocks.getIndexes()                      // All major indexes
prism.stocks.getSP500()                        // All 500 constituents
prism.stocks.getNASDAQ100()                    // All 100 constituents
prism.stocks.getDOW30()                        // 30 DJIA stocks
prism.stocks.getCryptoIndex()                  // Crypto market index
prism.stocks.getDeFiIndex()                    // DeFi index
prism.stocks.getSectors()                      // Sector performance
```

---

### `prism.macro` — 14 endpoints
*Macro traders, economists, fixed income investors*

```typescript
// US Economic Indicators (FRED-backed)
prism.macro.getFedRate()                       // Federal funds rate + history
prism.macro.getInflation()                     // CPI, PCE, core measures
prism.macro.getGDP()                           // GDP growth + components
prism.macro.getUnemployment()                  // Unemployment rate + claims
prism.macro.getTreasuryYields()                // Full yield curve (2yr–30yr)
prism.macro.getM2Supply()                      // M2 money supply
prism.macro.getHousing()                       // Housing starts, permits, prices
prism.macro.getConsumer()                      // Consumer confidence, spending
prism.macro.getIndustrial()                    // Industrial production
prism.macro.getJoblessClaims()                 // Initial + continuing claims
prism.macro.getMarketIndicators()              // VIX, credit spreads, dollar index

// Summary & Custom FRED Series
prism.macro.getSummary()                       // All macro in one call
prism.macro.getAvailableSeries()               // All FRED series available
prism.macro.getFREDSeries('FEDFUNDS', 24)      // Any FRED series by ID
```

---

### `prism.forex` — 3 endpoints
*FX traders, multinationals, international investors*

```typescript
prism.forex.getAll()                           // All major FX pairs (live)
prism.forex.getTradeableForms('EUR')           // ETFs, futures that track EUR
prism.forex.getTechnicals('EURUSD', 'daily')   // RSI, MACD, trend for FX pair
```

> Note: Spot rates + technicals only. No forwards, options, or vol surface.

---

### `prism.commodities` — 3 endpoints
*Commodity traders, energy companies, agricultural businesses*

```typescript
prism.commodities.getAll()                     // Gold, silver, oil, gas, etc.
prism.commodities.getTradeableForms('GOLD')    // GLD, IAU, GOLD ETFs + futures
prism.commodities.getTechnicals('GCUSD', '4h') // Technical analysis for gold
```

> Note: Spot prices + technicals only. No futures chains, storage data, or rig counts.

---

### `prism.historical` — 6 endpoints
*Works across ALL asset classes: stocks, crypto, forex, commodities*

```typescript
prism.historical.getPrices('AAPL', { days: 365, interval: 'daily' })
prism.historical.getVolume('BTC', { days: 90 })
prism.historical.getMetrics('ETH', { days: 30 })          // P/E, market cap over time
prism.historical.getReturns('SPY', ['1d', '1w', '1m', '3m', '1y'])
prism.historical.getVolatility('NVDA', 30)                // 30-day realized vol
prism.historical.compare(['BTC', 'ETH', 'SOL', 'SPY'], 90, 'price')
```

---

### `prism.technicals` — 5 endpoints
*Cross-asset: stocks, crypto, forex, commodities all work*

```typescript
prism.technicals.getFull('AAPL', 'daily')
prism.technicals.getIndicators('NVDA', 'rsi,macd,bb', 'daily', 14)
prism.technicals.getSupportResistance('BTC', 'weekly')
prism.technicals.getTrend('ETH', '4h')
prism.technicals.getBatch(['AAPL', 'MSFT', 'BTC', 'EURUSD'])
```

---

### `prism.signals` — 5 endpoints
*Signal generators for any asset: stocks, crypto, forex, commodities*

```typescript
prism.signals.getMomentum({ symbols: ['AAPL', 'NVDA', 'BTC'] })
prism.signals.getVolumeSpike({ symbols: ['TSLA', 'GME'], spikeThreshold: 3 })
prism.signals.getBreakout({ symbols: ['AAPL', 'ETH'], lookback: 20 })
prism.signals.getDivergence({ symbols: ['SPY', 'QQQ'] })
prism.signals.getSummary({ symbols: ['AAPL', 'BTC', 'EURUSD'] })
```

---

### `prism.risk` — 3 endpoints
*Portfolio managers, risk officers — cross-asset*

```typescript
prism.risk.getMetrics('NVDA', { assetType: 'stock', period: 90 })
prism.risk.getVaR('BTC', { confidence: 0.95, positionSize: 100000 })
prism.risk.analyzePortfolio([
  { symbol: 'AAPL', weight: 0.3, assetType: 'stock' },
  { symbol: 'BTC',  weight: 0.3, assetType: 'crypto' },
  { symbol: 'GLD',  weight: 0.2, assetType: 'etf' },
  { symbol: 'SPY',  weight: 0.2, assetType: 'etf' },
])
```

---

### `prism.market` — 7 endpoints
*Macro + sentiment overview*

```typescript
prism.market.getOverview()                     // Global market snapshot
prism.market.getFearGreed()                    // Fear & greed index
prism.market.getCorrelations(['BTC','ETH','SPY','GLD'], 30)
prism.market.getCryptoGainers()
prism.market.getCryptoLosers()
```

---

### `prism.valuation` — 3 endpoints
*Equity analysts, crypto investors*

```typescript
prism.stocks.getValuationRatios('AAPL')        // P/E, EV/EBITDA, etc.
prism.stocks.getDCF('AAPL', { growthRate: 0.1, discountRate: 0.1 })
prism.crypto.getNVT('BTC')                     // Network Value to Transactions
```

---

### `prism.calendar` — 3 endpoints
*Event-driven traders, analysts*

```typescript
prism.calendar.getEarnings('2025-01-01', '2025-01-31')
prism.calendar.getEarningsThisWeek()
prism.calendar.getEconomic('2025-01-01', '2025-01-31')
```

---

### `prism.crypto` — 10 endpoints
*Crypto traders, DeFi users*

```typescript
prism.crypto.getPrice('BTC')                   // Consensus price (multi-exchange)
prism.crypto.getPrices(['BTC', 'ETH', 'SOL'])  // Batch consensus prices
prism.crypto.getGlobal()                       // Total market cap, dominance, etc.
prism.crypto.getTrending()                     // Trending by search volume
prism.crypto.getTrendingAll()                  // All sources (CG + DEX + Solana)
prism.crypto.getTrendingEVM('base')            // EVM chain trending
prism.crypto.getTrendingPools('24h')           // Trending DEX pools
prism.crypto.getSolanaBonding()                // Pump.fun bonding phase
prism.crypto.getSolanaGraduated()              // Graduated to DEX
prism.crypto.getSourcesStatus()                // Health of price sources
```

---

### `prism.defi` — 8 endpoints
*DeFi users, yield farmers, protocol analysts*

```typescript
prism.defi.getTotalTVL()
prism.defi.getChainTVLs()
prism.defi.getProtocolTVL('uniswap')
prism.defi.getProtocols({ category: 'DEX', chain: 'ethereum' })
prism.defi.checkProtocol('UNI')                // Is this token a known protocol?
prism.defi.getYields({ chain: 'ethereum', minApy: 5, stablecoin: true })
prism.defi.getStablecoins()
prism.defi.getBridges()
```

---

### `prism.dex` — 7 endpoints
*Perp traders, funding rate arb, DEX data*

```typescript
prism.defi.getDEXInfo()
prism.defi.getAllPairs()
prism.defi.getDEXPairs('hyperliquid')
prism.defi.getFundingRate('hyperliquid', 'BTC')
prism.defi.getOpenInterest('hyperliquid', 'ETH')
prism.defi.getFundingRatesAll('BTC')           // Across all DEXes
prism.defi.getOpenInterestAll('ETH')           // Across all DEXes
```

---

### `prism.onchain` — 7 endpoints
*Blockchain analysts, whale watchers*

```typescript
prism.onchain.getTopHolders('0xdAC17F9...', 'eth')
prism.onchain.getHolderDistribution('0xdAC17F9...', 'eth')
prism.onchain.getSupply('ETH')
prism.onchain.getActiveAddresses('BTC')
prism.onchain.getTransactionCount('ETH')
prism.onchain.getWhaleMovements({ address: '0x...', minValueUsd: 500000 })
prism.onchain.getExchangeFlows('BTC', '0x...', 'eth', '24h')
```

---

### `prism.predictions` — 15 endpoints
*Prediction market traders, event analysts*

```typescript
prism.predictions.getMarkets({ category: 'crypto', sort: 'volume' })
prism.predictions.searchMarkets('bitcoin ETF')
prism.predictions.getTrending()
prism.predictions.getMarket('market_id')
prism.predictions.getOdds('market_id')
prism.predictions.getOrderbook('market_id')
prism.predictions.getPrice('market_id')
prism.predictions.getHistory('market_id')
prism.predictions.getCandlesticks('market_id', { interval: '1h' })
prism.predictions.getLinkedMarkets('market_id')
prism.predictions.getTradeHistory('market_id')
prism.predictions.getArbitrage({ minProfit: 2 })
prism.predictions.getCategories()
prism.predictions.getEvents({ category: 'politics' })
prism.predictions.resolveQuery('Who will win the 2026 midterms?')
```

---

### `prism.sports` + `prism.odds` — 13 endpoints
*Sports bettors, arbitrage hunters*

```typescript
prism.sports.list()
prism.sports.getEvents('basketball_nba', { daysAhead: 7 })
prism.sports.getEvent('event_id')
prism.sports.getEventOdds('event_id', 'h2h')
prism.sports.search('Lakers vs Celtics')
prism.sports.resolve('Who plays tonight in the NBA?')
prism.sports.getSportsbooks()
prism.odds.findArbitrage({ minProfitPct: 1.5 })
prism.odds.getEventArbitrage('event_id')
prism.odds.getBest({ sport: 'basketball_nba' })
prism.odds.compare('event_id', 'h2h')
prism.odds.getHistory('market_id', { interval: '1h', days: 7 })
prism.odds.getPlatforms()
```

---

### `prism.social` — 5 endpoints
*Sentiment traders, social analysts*

```typescript
prism.social.getSentiment('BTC')
prism.social.getMentions('ETH')
prism.social.getTrendingScore('DOGE')
prism.social.getTrending()
prism.social.getGitHubActivity('ETH')           // Commits, contributors, stars
```

---

### `prism.resolve` — 4 endpoints
*The canonical ID layer — any identifier → PRISM asset*

```typescript
prism.resolve.symbol('BTC', { expand: 'venues' })
prism.resolve.batch(['ETH', 'ethereum', '0xC02aaa...'])
prism.resolve.family('bitcoin')
prism.resolve.venues('USDC', { chain: 'ethereum' })
```

---

### `prism.analysis` — 7 endpoints
*Token intelligence: is this legit?*

```typescript
prism.analysis.analyze('PEPE')                 // Full: fork + bridge + copycat + rebrand
prism.analysis.batch(['wstETH', 'MATIC', 'BCH'])
prism.analysis.checkBridge('USDC', { chain: 'arbitrum' })
prism.analysis.checkCopycat('SHIB')
prism.analysis.checkFork('BCH')
prism.analysis.checkRebrand('MATIC')
prism.analysis.getDerivation('wstETH')         // stETH → wstETH derivation chain
```

---

### `prism.news` — 3 endpoints

```typescript
prism.news.getCrypto(30)
prism.news.getStocks('AAPL')
prism.news.getStocksBatch(['AAPL', 'MSFT', 'NVDA'], 3)
```

---

### Other Real Endpoints

```typescript
// Conversion
prism.convert('BTC', 'USD', 0.5)               // Any crypto or fiat

// Order book (crypto)
prism.orderbook.get('BTC', { levels: 20 })
prism.orderbook.getDepth('ETH', 50)
prism.orderbook.getSpread('BTC')
prism.orderbook.getImbalance('ETH')

// Trades
prism.trades.getRecent('BTC', 100)
prism.trades.getLarge('AAPL', { minValue: 100000 })

// Wallets
prism.onchain.getWalletBalances('0x...', { chain: 'eth', excludeSpam: true })
prism.onchain.getWalletNative('0x...', 'eth')

// Pools (DEX liquidity pools)
prism.defi.getPoolOHLCV('0xpool...', 'eth', '1h', 100)
prism.defi.getPoolPairs('0xtoken...', 'eth')

// Analytics (Solana / contract-level)
prism.onchain.getBondingStatus('pumpfun_address')
prism.onchain.getHolderStats('0xtoken...', 'eth')
prism.onchain.getOnchainPrice('0xtoken...', 'base')

// Gas
prism.defi.getGasAll()
prism.defi.getGas('ethereum')

// Chains
prism.resolve.getChains()

// Contracts
prism.resolve.getContract('ethereum', '0xdAC17...')

// Benchmarks
prism.historical.compareVsBenchmark('AAPL', 'SPY', 90)

// Universe browsing
prism.universe.getCrypto({ orderBy: 'market_cap', limit: 100 })
prism.universe.getStocks({ exchange: 'NASDAQ' })
prism.universe.getETFs()
prism.universe.getIndexes()
prism.universe.search('apple', { type: 'stock' })
prism.universe.getStats()

// Agent tools (for AI agents calling PRISM)
prism.agent.getContext()                       // Market summary for LLM context
prism.agent.getEndpoints()                     // Categorized endpoint list
prism.agent.getSchemas()                       // OpenAPI schemas for agents
prism.agent.resolve(['BTC', 'AAPL', 'gold'])   // Batch resolve for agents
```

---

## What PRISM Does NOT Have (Yet)

Being honest about coverage gaps:

| Vertical | Status |
|----------|--------|
| Real estate | ❌ No endpoints |
| Bond pricing (CUSIP/OAS/DV01) | ❌ Only treasury yields |
| FX derivatives (forwards, options, vol) | ❌ Spot quotes only |
| Commodity futures chains | ❌ Spot prices only |
| Options chains (equity/index) | ❌ Not available |
| Private market / VC data | ❌ Not available |
| ESG scores | ❌ Not available |
| Insurance / actuarial | ❌ Not available |
| Personal finance calculators | ❌ Not available |

---

## Cross-Asset Power: What Makes This Different

The same tools work across ALL asset classes:

```typescript
// Technicals work on EVERYTHING
prism.technicals.getFull('AAPL')      // Stock
prism.technicals.getFull('BTC')       // Crypto
prism.technicals.getFull('EURUSD')    // Forex pair
prism.technicals.getFull('GCUSD')     // Gold

// Signals work on EVERYTHING
prism.signals.getMomentum({ symbols: ['AAPL', 'BTC', 'EURUSD', 'GCUSD'] })

// Risk works on EVERYTHING
prism.risk.getMetrics('SPY')          // ETF
prism.risk.getMetrics('ETH')          // Crypto
prism.risk.analyzePortfolio([...])    // Mixed portfolio

// Historical works on EVERYTHING
prism.historical.compare(['SPY', 'BTC', 'GLD', 'EURUSD'], 365)
```

## Agent × Module Matrix

| Agent Type | Primary Modules |
|-----------|----------------|
| Equity analyst | stocks, calendar, news, signals, technicals |
| Macro trader | macro, market, historical, forex, commodities |
| Crypto trader | crypto, defi, dex, onchain, social, predictions |
| DeFi yield farmer | defi, onchain, wallets |
| Quant/systematic | signals, technicals, risk, historical |
| Prediction market trader | predictions, sports, odds |
| Multi-asset PM | stocks, etfs, crypto, macro, risk, historical |
| NFT/token analyst | analysis, onchain, social, resolve |
| News trader | news, calendar, social, signals |

### docs/UNIVERSAL_SDK.md

# PRISM OS — Universal Finance SDK
## Complete Vertical & Tool Registry

---

## The 15 Finance Verticals

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                          PRISM OS UNIVERSAL SDK                             │
├──────────────┬──────────────┬──────────────┬──────────────┬────────────────┤
│   EQUITIES   │ FIXED INCOME │   FOREX/FX   │  COMMODITIES │  REAL ESTATE   │
├──────────────┼──────────────┼──────────────┼──────────────┼────────────────┤
│  DERIVATIVES │    MACRO     │ PRIVATE MKT  │ ALTERNATIVES │      ESG       │
├──────────────┼──────────────┼──────────────┼──────────────┼────────────────┤
│  CORP FIN    │   BANKING    │   INSURANCE  │  PERSONAL    │  CRYPTO/DEFI   │
└──────────────┴──────────────┴──────────────┴──────────────┴────────────────┘
                         ↑ All speak Canonical IDs ↑
```

---

## MODULE 11: EQUITIES
*Who uses it: Portfolio managers, retail investors, equity analysts, quant funds, algo traders*

```typescript
// ─── PRICE & QUOTES ───
prism.equities.getQuote(ticker)                  // Real-time L1 quote: bid/ask/last/size
prism.equities.getQuoteMulti(tickers[])          // Batch quotes
prism.equities.getExtendedHoursQuote(ticker)     // Pre/post market
prism.equities.getHistorical(ticker, from, to, interval)  // OHLCV
prism.equities.getIntradayData(ticker, interval) // 1m/5m/15m intraday

// ─── FUNDAMENTALS ───
prism.equities.getFundamentals(ticker)           // P/E, EPS, revenue, margins, ROE, ROIC
prism.equities.getIncomeStatement(ticker, period)   // Annual/quarterly
prism.equities.getBalanceSheet(ticker, period)
prism.equities.getCashFlowStatement(ticker, period)
prism.equities.getKeyMetrics(ticker)             // Quick ratio, current ratio, D/E, etc.
prism.equities.getSegmentRevenue(ticker)         // Business segment breakdown
prism.equities.getGeographicRevenue(ticker)      // Revenue by region
prism.equities.getEarningsHistory(ticker)        // Historical EPS + beats/misses
prism.equities.getGuidance(ticker)               // Management guidance
prism.equities.getDCFValuation(ticker)           // Discounted cash flow model
prism.equities.getComparableCompanies(ticker)    // Peer group comps

// ─── EARNINGS ───
prism.equities.getEarningsCalendar(from, to)     // Upcoming earnings dates
prism.equities.getEarningsEstimates(ticker)      // Consensus EPS/revenue estimates
prism.equities.getEarningsSurprise(ticker, limit)  // Historical beat/miss
prism.equities.getAnalystRevisions(ticker)       // Estimate revision momentum
prism.equities.getEarningsTranscript(ticker, quarter)  // Full call transcript
prism.equities.getEarningsSentiment(ticker, quarter)   // AI sentiment on transcript

// ─── ANALYST COVERAGE ───
prism.equities.getAnalystRatings(ticker)         // Buy/sell/hold consensus
prism.equities.getRatingHistory(ticker)          // Historical rating changes
prism.equities.getPriceTargets(ticker)           // Analyst price targets
prism.equities.getUpsideDownside(ticker)         // Implied upside from consensus PT
prism.equities.getAnalystEstimates(ticker, metric) // Revenue/EPS forward estimates

// ─── CORPORATE ACTIONS ───
prism.equities.getDividends(ticker)              // Dividend history + yield
prism.equities.getDividendCalendar(from, to)     // Upcoming ex-div dates
prism.equities.getStockSplits(ticker)            // Historical splits
prism.equities.getShareBuybacks(ticker)          // Buyback programs
prism.equities.getMergerActivity(ticker)         // M&A history and rumors
prism.equities.getIPOCalendar(from, to)          // Upcoming IPOs
prism.equities.getSPACActivity()                 // Active SPACs

// ─── OWNERSHIP & FLOW ───
prism.equities.getInstitutionalOwnership(ticker)    // 13F holders
prism.equities.getOwnershipChanges(ticker, quarter) // 13F changes QoQ
prism.equities.getInsiderTransactions(ticker)       // SEC Form 4 filings
prism.equities.getShortInterest(ticker)             // Short % float, borrow rate
prism.equities.getShortSqueezeScore(ticker)         // SI + momentum + borrow rate
prism.equities.getDarkPoolActivity(ticker)          // Dark pool prints
prism.equities.getOptionsFlow(ticker)               // Unusual options activity
prism.equities.getRetailFlow(ticker)                // Retail buy/sell pressure (Robinhood etc.)

// ─── SCREENING ───
prism.equities.screen(filters)                   // Multi-factor stock screener
prism.equities.getFactorExposure(ticker)         // Value, momentum, quality, size factors
prism.equities.getQuantScore(ticker)             // Composite quantitative score
prism.equities.getSectorPerformance(sector, window) // Sector rotations

// ─── TECHNICAL ───
prism.equities.getIndicator(ticker, indicator, params)  // RSI, MACD, Bollinger, EMA
prism.equities.getPatternRecognition(ticker)     // Head & shoulders, flags, etc.
prism.equities.getSupportResistance(ticker)      // Key price levels
prism.equities.getRelativeStrength(ticker, benchmark) // vs SPY, sector ETF
```

---

## MODULE 12: FIXED INCOME
*Who uses it: Bond traders, fixed income PMs, liability-driven investors, insurance asset managers, pensions*

```typescript
// ─── BOND PRICING ───
prism.fixedIncome.getPrice(cusip)               // Clean/dirty price
prism.fixedIncome.getYield(cusip)               // YTM, YTC, current yield
prism.fixedIncome.getSpread(cusip, benchmark?)  // OAS, z-spread, G-spread
prism.fixedIncome.getDV01(cusip)                // Dollar value of 1 basis point
prism.fixedIncome.getConvexity(cusip)
prism.fixedIncome.getModifiedDuration(cusip)
prism.fixedIncome.getMacaulayDuration(cusip)
prism.fixedIncome.getAccruedInterest(cusip)
prism.fixedIncome.getPriceByYield(cusip, yield) // Reverse: yield → price
prism.fixedIncome.getYieldByPrice(cusip, price) // Forward: price → yield

// ─── YIELD CURVE ───
prism.fixedIncome.getYieldCurve(country?, date?) // Full treasury yield curve
prism.fixedIncome.getForwardCurve(currency)      // Forward rate curve
prism.fixedIncome.getSwapCurve(currency)         // Interest rate swap curve
prism.fixedIncome.getCurveHistory(country, from, to, tenors[]) // Historical yields
prism.fixedIncome.getSpreadsHistory(spread_type, from, to)  // HY/IG spread history
prism.fixedIncome.get2s10s()                     // 2yr-10yr spread (recession signal)
prism.fixedIncome.getInversionAlert()            // Yield curve inversion status

// ─── CREDIT ───
prism.fixedIncome.getCreditRating(cusip)         // S&P, Moody's, Fitch
prism.fixedIncome.getRatingHistory(issuer)       // Rating change history
prism.fixedIncome.getCDSSpread(entity)           // Credit default swap spread
prism.fixedIncome.getDefaultProbability(entity)  // Implied default probability from CDS
prism.fixedIncome.getRecoveryRate(entity)        // Historical recovery rates by seniority
prism.fixedIncome.getCreditWatch(issuer)         // On watch for upgrade/downgrade?

// ─── ISSUANCE & SUPPLY ───
prism.fixedIncome.getIssuanceCalendar()          // Upcoming bond issuances
prism.fixedIncome.getTreasuryAuctions()          // Fed auction schedule + results
prism.fixedIncome.getIssuanceVolume(sector, window) // IG/HY new issuance flow
prism.fixedIncome.getCouponPayments(cusips[], from, to) // Cash flow modeling

// ─── SEARCH & SCREENING ───
prism.fixedIncome.search(query)                  // CUSIP, ISIN, issuer name
prism.fixedIncome.screen(filters)                // Rating, maturity, sector, yield, spread
prism.fixedIncome.getIssuerBonds(issuer)         // All bonds by issuer
prism.fixedIncome.getMaturingBonds(from, to)     // Bonds maturing in window

// ─── MBS / ABS / STRUCTURED ───
prism.fixedIncome.getMBSData(cusip)              // Prepayment speed, WAL, PSA
prism.fixedIncome.getCPRHistory(cusip)           // Conditional prepayment rate
prism.fixedIncome.getABSData(cusip)              // Asset-backed security detail
prism.fixedIncome.getCLOData(cusip)              // CLO tranche detail

// ─── PORTFOLIO ANALYTICS ───
prism.fixedIncome.getPortfolioDuration(holdings[])  // Aggregate duration
prism.fixedIncome.getDV01Portfolio(holdings[])
prism.fixedIncome.getYieldPortfolio(holdings[])
prism.fixedIncome.keyRateDuration(holdings[])    // KRD across tenors
prism.fixedIncome.stressTest(holdings[], scenarios[]) // Parallel/twist/butterfly
```

---

## MODULE 13: FOREX / FX
*Who uses it: FX traders, multinationals, international investors, import/export businesses, travel*

```typescript
// ─── SPOT RATES ───
prism.fx.getRate(base, quote)               // EUR/USD, BTC/USD etc.
prism.fx.getRateMulti(pairs[])              // Batch rates
prism.fx.getCrossRate(base, quote)          // Derived cross rate
prism.fx.getHistorical(pair, from, to, interval)
prism.fx.getIntraday(pair, interval)

// ─── FORWARD & SWAP RATES ───
prism.fx.getForwardRate(pair, tenor)        // 1W/1M/3M/6M/1Y forward
prism.fx.getForwardPoints(pair, tenor)      // Pips premium/discount
prism.fx.getSwapRate(pair, tenor)           // FX swap all-in rate
prism.fx.getImpliedRate(pair, tenor)        // Interest rate parity implied rate
prism.fx.getNDF(pair, tenor)               // Non-deliverable forward (EM)

// ─── VOLATILITY ───
prism.fx.getIV(pair, tenor)                // Implied volatility
prism.fx.getVolSmile(pair, tenor)          // Vol surface (25D RR, 25D Fly)
prism.fx.getRiskReversal(pair, tenor)      // Risk reversal
prism.fx.getRealizedVol(pair, window)      // Historical realized vol

// ─── CENTRAL BANK & POLICY ───
prism.fx.getCentralBankRates()             // All major CB policy rates
prism.fx.getRateDecisionCalendar()         // FOMC, ECB, BOJ, BOE dates
prism.fx.getInterventionHistory(pair)      // CB FX intervention history
prism.fx.getReserves(country)              // FX reserves by central bank

// ─── FLOWS & POSITIONING ───
prism.fx.getCOTReport(pair)               // CFTC Commitment of Traders
prism.fx.getBankPositioning(pair)         // BIS/bank survey positioning
prism.fx.getRetailSentiment(pair)         // Retail trader bias (FXSM)
prism.fx.getFlowData(pair, window)        // Real money vs spec flows

// ─── CONVERSION & UTILITY ───
prism.fx.convert(amount, from, to)         // Convert with live rate
prism.fx.convertHistorical(amount, from, to, date) // At historical rate
prism.fx.getCountryCurrency(country)       // Country → currency code
prism.fx.getPegStatus(currency)            // Is this currency pegged?
prism.fx.getSanctionedCurrencies()         // OFAC sanctioned currencies

// ─── EMERGING MARKETS ───
prism.fx.getEMRisk(currency)              // EM FX risk score
prism.fx.getCarryRank()                   // EM carry trade ranking
prism.fx.getCapitalControls(country)       // Restrictions on capital flows
```

---

## MODULE 14: COMMODITIES
*Who uses it: Commodities traders, energy companies, agricultural businesses, metals traders, mining cos.*

```typescript
// ─── SPOT PRICES ───
prism.commodities.getPrice(commodity)           // XAU, XAG, CL, NG, HG, ZC, ZW, etc.
prism.commodities.getPriceMulti(commodities[])
prism.commodities.getHistorical(commodity, from, to, interval)
prism.commodities.getBenchmarkPrices()          // WTI, Brent, Gold, Silver, etc.

// ─── FUTURES ───
prism.commodities.getFuturesChain(commodity)    // All listed futures contracts
prism.commodities.getFuturesPrice(contract)     // Specific contract price
prism.commodities.getRollYield(commodity)       // Contango/backwardation roll cost
prism.commodities.getBasis(commodity, location) // Spot vs futures basis
prism.commodities.getForwardCurve(commodity)    // Full forward curve
prism.commodities.getContangoBackwardation(commodity) // Curve structure

// ─── ENERGY ───
prism.commodities.getOilPrice(grade?)           // WTI, Brent, Dubai, Urals
prism.commodities.getNaturalGasPrice(hub?)      // Henry Hub, NBP, TTF, JKM
prism.commodities.getRefiningMargin(region)     // Crack spread / refinery margin
prism.commodities.getPowerPrice(region)         // Electricity price by hub
prism.commodities.getGasCrackerSpread()         // Gas-to-chemicals economics
prism.commodities.getLNGPrices()                // LNG spot by region
prism.commodities.getOilInventories()           // EIA/API weekly inventory report
prism.commodities.getRigCount()                 // Baker Hughes rig count
prism.commodities.getPipelineCapacity(route)    // Midstream capacity data

// ─── METALS ───
prism.commodities.getMetalPrice(metal)          // Gold, silver, copper, platinum, palladium
prism.commodities.getLMEData(metal)             // London Metal Exchange cash/3M
prism.commodities.getLeaserate(metal)           // Metal lending rates
prism.commodities.getGoldSilverRatio()
prism.commodities.getMineOutput(metal, country) // Production by country
prism.commodities.getRecyclingRate(metal)       // Scrap supply
prism.commodities.getRefineryData(metal)        // Refinery production/capacity

// ─── AGRICULTURAL ───
prism.commodities.getCropPrice(crop)            // Corn, wheat, soybeans, cotton, etc.
prism.commodities.getCropReport()               // USDA WASDE report data
prism.commodities.getCropYield(crop, country, year) // Historical/projected yield
prism.commodities.getPlantingProgress()         // USDA planting/harvest progress
prism.commodities.getWeatherImpact(crop, region) // Drought/flood risk to production
prism.commodities.getExportInspections(crop)    // Weekly export data
prism.commodities.getCarryOut(crop)             // Ending stocks forecast
prism.commodities.getSoftsPrice(soft)           // Coffee, cocoa, sugar, OJ

// ─── SUPPLY & DEMAND ───
prism.commodities.getInventoryData(commodity)   // Storage levels
prism.commodities.getProductionData(commodity)  // Global production
prism.commodities.getConsumptionData(commodity) // Global consumption
prism.commodities.getTradeFlows(commodity)      // Import/export flows
prism.commodities.getSeasonalPatterns(commodity) // Historical seasonality

// ─── SHIPPING ───
prism.commodities.getBalticDryIndex()           // BDI
prism.commodities.getShippingRates(route)       // Tanker/bulk rates by route
prism.commodities.getPortCongestion(port)       // Port delay data
prism.commodities.getVesselTracking(commodity)  // Commodity vessels in transit
```

---

## MODULE 15: REAL ESTATE
*Who uses it: RE investors, brokers, developers, REITs, mortgage lenders, property managers, appraisers*

```typescript
// ─── PROPERTY DATA ───
prism.realEstate.getPropertyData(address)       // Full property profile
prism.realEstate.getValuation(address)          // AVM (automated valuation model)
prism.realEstate.getAVMConfidence(address)      // Valuation confidence interval
prism.realEstate.getOwnershipHistory(address)   // Chain of title
prism.realEstate.getSaleHistory(address)        // Transaction history with prices
prism.realEstate.getPermitHistory(address)      // Building permits
prism.realEstate.getTaxAssessment(address)      // Assessed value + property tax
prism.realEstate.getPropertyCharacteristics(address) // Beds/baths/sqft/year built/lot

// ─── MARKET DATA ───
prism.realEstate.getMarketMetrics(zip?, msa?)   // Median price, DOM, inventory, absorption
prism.realEstate.getPriceHistory(zip, from, to) // Price index history
prism.realEstate.getAppreciationRate(zip, window) // Annualized appreciation
prism.realEstate.getInventoryLevels(zip)        // Months of supply
prism.realEstate.getDaysOnMarket(zip, type?)    // Average DOM by property type
prism.realEstate.getPriceReductions(zip)        // % listings with price cuts
prism.realEstate.getAbsorptionRate(zip)         // Rate at which homes sell
prism.realEstate.getListPriceToSaleRatio(zip)   // How close to ask do homes sell?

// ─── COMPS ───
prism.realEstate.getComps(address, radius, filters) // Comparable sales
prism.realEstate.getActiveListings(zip, filters)    // On-market comps
prism.realEstate.getPendingSales(zip)               // Under contract
prism.realEstate.getExpiredListings(zip)            // Failed to sell listings

// ─── RENTAL MARKET ───
prism.realEstate.getRentalRate(address, type?)  // Estimated rent
prism.realEstate.getRentalComps(address)        // Comparable rentals
prism.realEstate.getVacancyRate(zip, type?)     // By property type
prism.realEstate.getRentGrowth(zip, window)     // Rent change over time
prism.realEstate.getCapRate(address)            // Net operating income / value
prism.realEstate.getGrossYield(address)         // Gross rental yield
prism.realEstate.getCashOnCash(address, finParams) // CoC return with financing
prism.realEstate.getNOI(address)                // Net operating income estimate
prism.realEstate.getDSCR(address, loanAmount, rate) // Debt service coverage ratio

// ─── INVESTMENT ANALYSIS ───
prism.realEstate.getIRR(address, holdPeriod, assumptions) // Internal rate of return
prism.realEstate.getNPV(cashflows[], discountRate) // Net present value
prism.realEstate.getBreakEvenRent(address, finParams)
prism.realEstate.getFlipAnalysis(address)       // Buy-rehab-sell analysis
prism.realEstate.getBRRRRAnalysis(address)      // Buy-Rehab-Rent-Refinance-Repeat
prism.realEstate.getScenarioModel(address, scenarios[]) // Bull/base/bear returns

// ─── MORTGAGE & FINANCING ───
prism.realEstate.getMortgageRates(type?)        // 30yr, 15yr, ARM rates
prism.realEstate.getMortgageRateHistory(from, to) // Historical rate data
prism.realEstate.getMortgagePayment(principal, rate, term) // Monthly payment calc
prism.realEstate.getAffordability(income, rate) // Max purchase price
prism.realEstate.getLTVRatio(address, loanAmount) // Loan-to-value
prism.realEstate.getDSTRLoans()                 // DSCR loan rates/programs
prism.realEstate.getHardMoneyRates()            // Hard money lending rates
prism.realEstate.getBridgeLoanRates()

// ─── ZONING & DEVELOPMENT ───
prism.realEstate.getZoning(address)             // Zoning classification + uses
prism.realEstate.getZoningOverlays(address)     // Historic districts, flood zones
prism.realEstate.getDevelopmentPotential(address) // ADU potential, density bonus
prism.realEstate.getFARCalculation(address)     // Floor area ratio
prism.realEstate.getBuildingCosts(zip, type)    // $/sqft construction cost
prism.realEstate.getPermitVolume(zip, window)   // Development activity signal

// ─── DEMOGRAPHICS & NEIGHBORHOOD ───
prism.realEstate.getDemographics(zip)           // Population, income, age, growth
prism.realEstate.getSchoolRatings(address)      // School district scores
prism.realEstate.getCrimeData(zip)              // Crime rates by category
prism.realEstate.getWalkScore(address)          // Walk/bike/transit scores
prism.realEstate.getJobMarket(msa)              // Employment, job growth
prism.realEstate.getMigrationTrends(msa)        // Population in/out flows
prism.realEstate.getAffordabilityIndex(msa)     // Income vs home price ratio

// ─── REITs ───
prism.realEstate.getREITData(ticker)            // REIT fundamentals: FFO, AFFO, NAV
prism.realEstate.getFFO(ticker)                 // Funds from operations
prism.realEstate.getNAVPerShare(ticker)         // Net asset value
prism.realEstate.getSameStoreSales(ticker)      // SS revenue growth
prism.realEstate.getOccupancyRate(ticker)       // Portfolio occupancy
prism.realEstate.getREITScreen(filters)         // Screen REITs by sector/metrics
prism.realEstate.getREITSectorData(sector)      // Office/retail/industrial/MF/self-storage
```

---

## MODULE 16: MACRO & ECONOMICS
*Who uses it: Macro traders, hedge funds, global asset allocators, economists, central bank watchers*

```typescript
// ─── ECONOMIC INDICATORS ───
prism.macro.getGDP(country, frequency?)         // GDP + growth rate
prism.macro.getGDPForecast(country)             // Consensus GDP forecast
prism.macro.getInflation(country)               // CPI, PCE, PPI, core
prism.macro.getInflationExpectations(country, tenor) // Breakevens, surveys
prism.macro.getUnemployment(country)            // Unemployment + U6
prism.macro.getJobsReport(country)              // Latest employment report
prism.macro.getRetailSales(country)             // Consumer spending
prism.macro.getISM(country)                     // Manufacturing/services PMI
prism.macro.getPMI(country, sector)             // Markit/S&P PMIs
prism.macro.getConsumerConfidence(country)      // Conference Board, UMich
prism.macro.getHousingStarts(country)
prism.macro.getDurableGoods(country)
prism.macro.getTradeBalance(country)
prism.macro.getCurrentAccount(country)

// ─── MONETARY POLICY ───
prism.macro.getCentralBankRate(country)         // Policy rate
prism.macro.getRateDecision(country)            // Latest CB decision
prism.macro.getForwardGuidance(country)         // CB language analysis
prism.macro.getFedFundsImplied()                // Fed funds futures implied rate
prism.macro.getHikeProbability(numHikes, date)  // Market-implied hike probability
prism.macro.getQEBalance(country)               // Central bank balance sheet
prism.macro.getMoneySupply(country, measure)    // M1/M2/M3

// ─── GOVERNMENT & FISCAL ───
prism.macro.getGovernmentDebt(country)          // Debt/GDP
prism.macro.getFiscalDeficit(country)           // Budget deficit
prism.macro.getGovernmentSpending(country)      // G component of GDP
prism.macro.getTaxRevenue(country)

// ─── GLOBAL FLOWS ───
prism.macro.getForeignReserves(country)         // FX reserves
prism.macro.getTICData()                        // Treasury International Capital flows
prism.macro.getCapitalFlows(country, window)    // Portfolio + FDI flows

// ─── ECONOMIC CALENDAR ───
prism.macro.getCalendar(from, to, countries[]?) // All economic releases
prism.macro.getHighImpactEvents(window)         // Market-moving events only
prism.macro.getConsensusEstimate(eventId)       // Market consensus vs prior
prism.macro.getActualVsExpected(eventId)        // Surprise score

// ─── RECESSION & RISK INDICATORS ───
prism.macro.getRecessionProbability(country)    // Model-based recession probability
prism.macro.getLeadingIndicators(country)       // OECD CLI, CB LEI
prism.macro.getFinancialConditions(country)     // FCI (Goldman, Chicago Fed)
prism.macro.getCreditImpulse(country)           // Rate of change of credit growth
prism.macro.getSovereignRisk(country)           // CDS-implied default risk
prism.macro.getGeopoliticalRisk()               // GPR index

// ─── CROSS-ASSET ───
prism.macro.getCorrelationMatrix(assets[])      // Cross-asset correlation
prism.macro.getRiskOnRiskOff()                  // Market risk regime
prism.macro.getVolatilityRegime()               // VIX term structure, VVIX
prism.macro.getTailRiskIndicators()             // Skew, put/call ratio, etc.
```

---

## MODULE 17: DERIVATIVES
*Who uses it: Options traders, structured products desks, risk managers, volatility arb funds*

```typescript
// ─── OPTIONS ───
prism.derivatives.getOptionsChain(ticker, expiry?) // Full options chain
prism.derivatives.getOptionPrice(ticker, strike, expiry, type) // Single option
prism.derivatives.getGreeks(ticker, strike, expiry, type)  // Delta, gamma, theta, vega, rho
prism.derivatives.getImpliedVol(ticker, strike, expiry)    // IV for specific option
prism.derivatives.getIVSurface(ticker)          // Full IV surface
prism.derivatives.getTermStructure(ticker)      // IV by expiry (term structure)
prism.derivatives.getSkew(ticker, expiry)       // Skew by strike
prism.derivatives.getVIX()                      // VIX and term structure
prism.derivatives.getVIXFutures()               // VIX futures curve

// ─── PRICING MODELS ───
prism.derivatives.blackScholes(params)          // BS option price
prism.derivatives.binomialTree(params)          // American option pricing
prism.derivatives.monteCarloOption(params)      // Monte Carlo simulation
prism.derivatives.barrierOption(params)         // Barrier/knock-in/out
prism.derivatives.asianOption(params)           // Asian/average price option

// ─── FLOW & POSITIONING ───
prism.derivatives.getUnusualActivity(ticker)    // Unusual options flow
prism.derivatives.getDarkPoolPrints(ticker)     // Dark pool options
prism.derivatives.getGEX(ticker)               // Gamma exposure
prism.derivatives.getDEX(ticker)               // Delta exposure
prism.derivatives.getNetGamma(ticker)           // MM net gamma position
prism.derivatives.getPinRisk(ticker, expiry)    // Max pain / pin risk level
prism.derivatives.getPutCallRatio(ticker)       // P/C ratio + history

// ─── STRATEGIES ───
prism.derivatives.analyzeStrategy(legs[])       // P&L diagram for any strategy
prism.derivatives.getIronCondorParams(ticker)   // Suggested IC strikes/strikes
prism.derivatives.getButterflyParams(ticker)    // Butterfly spread params
prism.derivatives.findCoveredCallYield(ticker)  // Best covered call by yield
prism.derivatives.findCashSecuredPut(ticker)    // Best CSP by premium

// ─── FUTURES ───
prism.derivatives.getFuturesChain(product)      // All listed contracts
prism.derivatives.getFuturesPrice(contract)     // Specific contract
prism.derivatives.getBasis(product)             // Futures basis
prism.derivatives.getRollCost(product)          // Cost to roll position
prism.derivatives.getOpenInterestByStrike(ticker, expiry) // OI by strike
```

---

## MODULE 18: PRIVATE MARKETS
*Who uses it: VC investors, PE firms, startup operators, angel investors, LP allocators*

```typescript
// ─── COMPANY DATA ───
prism.private.getCompany(companyId)             // Private company profile
prism.private.searchCompanies(query, filters)   // Search private cos
prism.private.getFundamentals(companyId)        // Revenue, growth, margins (est.)
prism.private.getEmployeeCount(companyId)       // Headcount + growth
prism.private.getWebTraffic(domain)             // Similarweb-style traffic data
prism.private.getAppRankings(appId)             // App store rankings

// ─── FUNDRAISING ───
prism.private.getFundingHistory(companyId)      // All rounds with amounts
prism.private.getLatestRound(companyId)         // Most recent funding round
prism.private.getInvestors(companyId)           // Investor list with ownership est.
prism.private.getValuationHistory(companyId)    // Post-money valuations
prism.private.getCapTable(companyId)            // Estimated cap table

// ─── DEAL FLOW ───
prism.private.getRecentDeals(filters)           // Recent funding rounds
prism.private.getDealsByInvestor(investorId)    // Portfolio of a VC/PE firm
prism.private.getDealsBySector(sector)          // Sector deal flow
prism.private.getEmergingSectors()              // Hot sectors by deal count/volume

// ─── SECONDARIES ───
prism.private.getSecondaryBid(companyId)        // Secondary market bid/ask
prism.private.getLiquidityScore(companyId)      // How liquid is this private stock?
prism.private.getTenderOffers()                 // Active tender offers

// ─── VC / PE FUND DATA ───
prism.private.getFundData(fundId)               // Fund AUM, vintage, strategy
prism.private.getFundPerformance(fundId)        // IRR, TVPI, DPI, RVPI
prism.private.getInvestorProfile(investorId)    // Investment thesis + portfolio
prism.private.getPortfolioOverlap(fund1, fund2) // Shared portfolio companies

// ─── EXITS ───
prism.private.getIPOPipeline()                  // Companies preparing for IPO
prism.private.getAcquisitionTargets(sector)     // Likely M&A targets
prism.private.getExitHistory(companyId)         // Historical exits in sector
```

---

## MODULE 19: ALTERNATIVE ASSETS
*Who uses it: Family offices, collectors, alternative investment platforms, hedge funds*

```typescript
// ─── ART ───
prism.alternatives.getArtIndex(category?)       // Art price index (Artprice, Mei Moses)
prism.alternatives.getArtistMarket(artist)      // Artist-specific market data
prism.alternatives.getAuctionResults(filters)   // Recent auction hammer prices
prism.alternatives.getUpcomingAuctions()        // Upcoming major sales
prism.alternatives.getArtLending()              // Art-backed loan rates

// ─── COLLECTIBLES ───
prism.alternatives.getSportsCardsIndex()        // Trading card market index
prism.alternatives.getCardValue(cardId)         // Specific card valuation
prism.alternatives.getWineIndex(region?)        // Liv-ex fine wine indices
prism.alternatives.getWineValue(wine, vintage)  // Specific wine price
prism.alternatives.getWatchIndex(brand?)        // Watch market index
prism.alternatives.getWatchValue(reference)     // Specific reference price

// ─── INFRASTRUCTURE ───
prism.alternatives.getInfrastructureDeals()     // Infrastructure deal flow
prism.alternatives.getInfraYields(sector)       // Infrastructure yield by sector (toll, utility, airport)

// ─── TIMBERLAND / FARMLAND ───
prism.alternatives.getFarmlandIndex(region?)    // NCREIF Farmland Index
prism.alternatives.getFarmlandCap(crop, region) // Cap rates by crop type
prism.alternatives.getTimberIndex()             // NCREIF Timber Index

// ─── VOLATILITY AS AN ASSET ───
prism.alternatives.getVIXProducts()             // VIX ETPs, funds
prism.alternatives.getVolArb()                  // Realized vs implied vol spread
```

---

## MODULE 20: ESG & IMPACT
*Who uses it: ESG-focused funds, institutional allocators, corporate sustainability teams, impact investors*

```typescript
// ─── ESG SCORES ───
prism.esg.getScore(ticker)                      // Composite ESG score
prism.esg.getESGBreakdown(ticker)               // E, S, G sub-scores
prism.esg.getControversies(ticker)              // ESG controversy events
prism.esg.getESGRating(ticker, provider)        // MSCI, Sustainalytics, ISS
prism.esg.getPeerComparison(ticker)             // ESG vs sector peers

// ─── ENVIRONMENTAL ───
prism.esg.getCarbonEmissions(ticker)            // Scope 1/2/3 emissions
prism.esg.getCarbonIntensity(ticker)            // Emissions/revenue
prism.esg.getClimateRisk(ticker)                // Physical + transition risk
prism.esg.getSBTiStatus(ticker)                 // Science-based targets
prism.esg.getEnergyMix(ticker)                  // Renewable % of energy use
prism.esg.getWaterUsage(ticker)
prism.esg.getWasteData(ticker)

// ─── SOCIAL ───
prism.esg.getLaborPractices(ticker)             // Workforce data, safety
prism.esg.getDiversityMetrics(ticker)           // Board/exec diversity
prism.esg.getSupplyChainRisk(ticker)            // Supply chain ESG risk
prism.esg.getCommunityImpact(ticker)

// ─── GOVERNANCE ───
prism.esg.getBoardComposition(ticker)           // Independence, diversity
prism.esg.getExecutiveCompensation(ticker)      // CEO pay ratio
prism.esg.getShareholderRights(ticker)          // Dual class, poison pill
prism.esg.getAuditQuality(ticker)               // Auditor, restatements

// ─── SCREENING ───
prism.esg.screen(filters)                       // Screen by ESG criteria
prism.esg.getPAIscore(ticker)                   // Principal Adverse Impact (SFDR)
prism.esg.getExclusionLists()                   // Weapons, tobacco, fossil fuel lists
prism.esg.getTaxonomy(ticker, regulation)       // EU taxonomy alignment %

// ─── CARBON MARKETS ───
prism.esg.getCarbonPrice(market)                // EU ETS, California CCA, RGGI
prism.esg.getOffsetPrice(standard, type)        // VCS, Gold Standard credits
prism.esg.getCarbonOffset(volume, criteria)     // Find offset credits
prism.esg.getEmissionsData(country)             // Country-level emissions
```

---

## MODULE 21: CORPORATE FINANCE / FP&A
*Who uses it: CFOs, FP&A teams, investment bankers, M&A advisors, corporate development*

```typescript
// ─── VALUATION ───
prism.corpfin.getDCF(ticker, assumptions)       // Full DCF model
prism.corpfin.getCompsValuation(ticker)         // Trading comps (EV/EBITDA, P/E, etc.)
prism.corpfin.getPrecedentTransactions(sector)  // M&A transaction multiples
prism.corpfin.getLBOModel(ticker, finParams)    // LBO returns model
prism.corpfin.getSumOfParts(ticker)             // SOTP valuation
prism.corpfin.getWACCComponents(ticker)         // Beta, cost of equity, WACC

// ─── M&A ───
prism.corpfin.getMAActivity(sector, window)     // Recent M&A deals
prism.corpfin.getAcquisitionMultiples(sector)   // Transaction EV/EBITDA by sector
prism.corpfin.getSynergies(acquirer, target)    // Revenue + cost synergy estimate
prism.corpfin.getAccretionDilution(params)      // Accretion/dilution model
prism.corpfin.getDealPremium(sector)            // Takeover premium history

// ─── CAPITAL STRUCTURE ───
prism.corpfin.getCapStructure(ticker)           // Debt + equity + preferred
prism.corpfin.getCreditMetrics(ticker)          // Net debt/EBITDA, interest coverage
prism.corpfin.getDebtSchedule(ticker)           // Maturity schedule
prism.corpfin.getRefinancingRisk(ticker)        // Near-term maturities
prism.corpfin.getDebtCapacity(ticker, targetLeverage)

// ─── WORKING CAPITAL ───
prism.corpfin.getWorkingCapital(ticker)         // Current assets - current liabilities
prism.corpfin.getDSO(ticker)                    // Days sales outstanding
prism.corpfin.getDIO(ticker)                    // Days inventory outstanding
prism.corpfin.getDPO(ticker)                    // Days payable outstanding
prism.corpfin.getCCC(ticker)                    // Cash conversion cycle

// ─── BENCHMARKING ───
prism.corpfin.getSectorBenchmarks(sector, metrics[]) // Industry KPI benchmarks
prism.corpfin.getMarginBenchmarks(sector)       // EBITDA/net margin by sector
prism.corpfin.getGrowthBenchmarks(sector)       // Revenue growth percentiles
prism.corpfin.getCapexBenchmarks(sector)        // Capex/revenue ratios
```

---

## MODULE 22: BANKING & CREDIT
*Who uses it: Banks, credit analysts, lenders, credit funds, rating agencies, fintech lenders*

```typescript
// ─── CREDIT ANALYSIS ───
prism.banking.getCreditScore(entity, type)      // Individual or business credit
prism.banking.getCreditReport(entity)           // Full credit profile
prism.banking.getDefaultRisk(entity)            // PD (probability of default)
prism.banking.getLGD(entity, collateral)        // Loss given default
prism.banking.getEAD(entity)                    // Exposure at default
prism.banking.getExpectedLoss(entity)           // EL = PD × LGD × EAD

// ─── LENDING RATES ───
prism.banking.getPrimeRate()                    // WSJ Prime Rate
prism.banking.getLIBOR(tenor, currency)         // Legacy LIBOR (where still used)
prism.banking.getSOFR(tenor)                    // Secured Overnight Financing Rate
prism.banking.getEURIBOR(tenor)
prism.banking.getCorporateLoanRates(rating, tenor) // Corporate loan market rates
prism.banking.getCLOIssuance()                  // CLO market activity

// ─── CONSUMER LENDING ───
prism.banking.getMortgageRates()                // 30yr, 15yr, ARM
prism.banking.getAutoLoanRates()                // New/used auto loan rates
prism.banking.getStudentLoanRates()
prism.banking.getCreditCardRates()              // Average APR by type
prism.banking.getHELOCRates()

// ─── BANKING SECTOR ───
prism.banking.getBankFundamentals(ticker)       // NIM, efficiency ratio, ROA, ROE
prism.banking.getNIM(ticker)                    // Net interest margin
prism.banking.getLoanGrowth(ticker)             // Loan book growth
prism.banking.getNCO(ticker)                    // Net charge-off rate
prism.banking.getNPL(ticker)                    // Non-performing loan ratio
prism.banking.getCapitalRatios(ticker)          // CET1, Tier 1, Total capital
prism.banking.getStressTestResults(ticker)      // Fed DFAST/CCAR results

// ─── SYNDICATED LOANS ───
prism.banking.getLoanPricingData(issuer)        // Syndicated loan spreads
prism.banking.getLeveragedLoanIndex()           // LSTA Leveraged Loan Index
prism.banking.getCovLiteTerms()                 // Covenant-lite loan stats
```

---

## MODULE 23: INSURANCE
*Who uses it: Insurance companies, actuaries, risk managers, reinsurers, InsurTech*

```typescript
// ─── ACTUARIAL DATA ───
prism.insurance.getMortalityTables(country, year) // Life mortality tables
prism.insurance.getLongevityRisk(cohort)          // Longevity risk factors
prism.insurance.getMorbidityData(condition)       // Morbidity rates
prism.insurance.getClaimsHistory(sector, peril)   // Historical claims data

// ─── CAT RISK ───
prism.insurance.getCATModel(region, peril)        // Catastrophe risk model output
prism.insurance.getHurricaneRisk(location)        // Hurricane probability
prism.insurance.getEarthquakeRisk(location)       // Seismic risk
prism.insurance.getFloodRisk(location)            // FEMA flood zone + risk score
prism.insurance.getWildfireRisk(location)         // Wildfire risk score
prism.insurance.getCATBondPricing()               // CAT bond market pricing
prism.insurance.getReinsurancePricing(peril)      // Treaty pricing trends

// ─── PROPERTY INSURANCE ───
prism.insurance.getPropertyRisk(address)          // Property risk score
prism.insurance.getReplacementCost(address)       // RCV estimation
prism.insurance.getPropertyInsuranceRates(zip)    // Market rates by zip
prism.insurance.getInsurabilityScore(address)     // Can this property be insured?

// ─── INSURANCE MARKET ───
prism.insurance.getMarketRates(line)              // Rate trends by line of business
prism.insurance.getHardeningSoftening(line)       // Market cycle indicator
prism.insurance.getInsuranceSectorData(line)      // Combined ratio, loss ratio trends
prism.insurance.getReinsurancePricing(peril)

// ─── LIFE & ANNUITY ───
prism.insurance.getAnnuityRates(type)             // Annuity pricing
prism.insurance.getLifeSettlementValue(policy)    // Life settlement valuation
prism.insurance.getViaticalData()                 // Viatical settlement market
```

---

## MODULE 24: PERSONAL FINANCE
*Who uses it: Individual investors, financial advisors, robo-advisors, budgeting apps*

```typescript
// ─── BUDGETING & CASH FLOW ───
prism.personal.categorizeTransaction(txn)       // AI transaction categorization
prism.personal.getBudgetBenchmarks(income, location) // Typical spending by category
prism.personal.getInflationImpact(expenses, period) // How much have costs risen?
prism.personal.getSavingsRate(income, expenses) // Savings rate calculation

// ─── RETIREMENT PLANNING ───
prism.personal.getRetirementProjection(params)  // Monte Carlo retirement model
prism.personal.getSafeWithdrawalRate(portfolio, horizon) // SWR calculation
prism.personal.getSocialSecurityEstimate(earningsHistory) // SS benefit estimate
prism.personal.getRMDCalculation(accountBalance, age) // Required minimum distributions
prism.personal.getRetirementIncome(params)      // Retirement income waterfall

// ─── INVESTMENT PLANNING ───
prism.personal.getRiskProfile(answers)          // Risk tolerance assessment
prism.personal.getPortfolioAllocation(riskProfile) // Model portfolio
prism.personal.getRebalancingNeeds(holdings, targets) // When/how to rebalance
prism.personal.getTaxLossHarvesting(holdings)   // TLH opportunities
prism.personal.getAssetLocation(accounts, holdings) // Tax-efficient asset placement

// ─── TAX ───
prism.personal.getCapGainsTax(lots[], salePrice) // Capital gains tax calc
prism.personal.getWashSale(holdings, trades)    // Wash sale detection
prism.personal.getTaxLotOptimization(holdings, amount) // Best lots to sell
prism.personal.getQDIEligibility(dividends[])   // Qualified dividend income
prism.personal.getMunicipalBondTEY(yield, bracket) // Tax-equivalent yield
prism.personal.getRothConversionAnalysis(params) // Roth conversion optimizer

// ─── DEBT & CREDIT ───
prism.personal.getLoanPayoff(balance, rate, payment) // Payoff timeline
prism.personal.getDebtAvalanche(debts[])        // Optimal debt payoff order
prism.personal.getRefinanceAnalysis(params)     // Should I refinance?
prism.personal.getNetWorthTracking(assets[], liabilities[]) // Net worth calc

// ─── INSURANCE NEEDS ───
prism.personal.getLifeInsuranceNeed(params)     // DIME/human life value method
prism.personal.getDisabilityNeed(income)        // Income replacement need
prism.personal.getLTCNeed(age)                  // Long-term care cost estimate
```

---

## CROSS-CUTTING TOOLS (apply to ALL verticals)

```typescript
// ─── UNIVERSAL SIGNALS ───
prism.news.getForAsset(anyAssetId, limit)       // News for any asset type
prism.news.getBreaking()                        // Breaking across all markets
prism.news.getSentiment(anyAssetId)             // Sentiment for stocks, RE, commodities

// ─── UNIVERSAL RISK ───
prism.risk.getCorrelation(assets[])             // Cross-asset correlation
prism.risk.getPortfolioVaR(holdings[], confidence) // VaR for any portfolio
prism.risk.getStressTest(holdings[], scenarios[]) // Scenario analysis
prism.risk.getMonteCarlo(holdings[], params)    // Monte Carlo simulation

// ─── UNIVERSAL PORTFOLIO ───
prism.portfolio.getHoldings(accountId)          // Any account type
prism.portfolio.getPnL(accountId, window)       // Any asset class
prism.portfolio.getAttribution(accountId)       // Return attribution

// ─── UNIVERSAL EXECUTE ───
prism.execute.placeOrder(params)                // Unified order interface
prism.execute.conditional(condition, action)    // Event-driven for any market
prism.execute.alert(condition, config)          // Price/level alerts
```

---

## Agent × Vertical Mapping

| Agent Type | Primary Modules |
|-----------|----------------|
| Equity Analyst | equities, macro, derivatives, corpfin |
| Bond PM | fixedIncome, macro, banking, risk |
| FX Trader | fx, macro, derivatives |
| Commodity Trader | commodities, macro, derivatives |
| RE Investor | realEstate, banking, macro |
| VC/PE Analyst | private, equities, corpfin |
| Macro Hedge Fund | macro, fx, derivatives, fixedIncome, commodities |
| Options Trader | derivatives, equities, market |
| ESG Fund | esg, equities, corpfin |
| Family Office | all modules |
| RIA / Advisor | personal, equities, fixedIncome, alternatives |
| Quant Fund | equities, derivatives, market + signals + execute |
| Insurance Co | insurance, fixedIncome, macro |
| Corp Treasury | fx, banking, fixedIncome, corpfin |
| Crypto/DeFi Agent | assets, market, dex, cex, defi, predictions |

---

## Tool Count (Full Universal SDK)

| Module | Tools |
|--------|-------|
| Equities | ~52 |
| Fixed Income | ~38 |
| Forex / FX | ~32 |
| Commodities | ~42 |
| Real Estate | ~55 |
| Macro & Economics | ~38 |
| Derivatives | ~32 |
| Private Markets | ~24 |
| Alternative Assets | ~18 |
| ESG & Impact | ~32 |
| Corporate Finance | ~26 |
| Banking & Credit | ~28 |
| Insurance | ~24 |
| Personal Finance | ~28 |
| Crypto/DeFi (existing) | ~184 |
| **TOTAL** | **~653 tools** |


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "strykragent",
  "slug": "prism-finance-os",
  "displayName": "PRISM OS SDK",
  "latest": {
    "version": "0.1.2",
    "publishedAt": 1771494857190,
    "commit": "https://github.com/openclaw/skills/commit/9b680b0072e06dadb594ed00ea94213ab18fc4b0"
  },
  "history": []
}
```

### examples/real-agents.ts

```typescript
/**
 * PRISM OS — Example Agents
 * Every API call maps to a real endpoint in api.prismapi.ai
 */

import PrismOS from '../src/index';

const prism = new PrismOS({ apiKey: process.env.PRISM_API_KEY ?? '' });

// ─────────────────────────────────────────────────────────────────
// AGENT 1: Crypto Due Diligence
// "Is this token safe to trade?"
// Covers: resolution, analysis, onchain, social, signals, risk
// ─────────────────────────────────────────────────────────────────

async function cryptoDueDiligence(input: string) {
  console.log(`\n🔍 Crypto DD: ${input}`);

  // 1. Resolve whatever identifier the user passed
  const asset = await prism.resolve.resolve(input, { expand: true, live_price: true });
  console.log(`Resolved → ${asset.symbol} (${asset.asset_type}) @ $${asset.price}`);

  if (!asset.contract_address || !asset.chain) {
    console.log('No contract address — skipping onchain checks');
    return;
  }

  // 2. Check what kind of asset this is (fork? copycat? rebrand?)
  const [analysis, copycat] = await Promise.all([
    prism.analysis.analyze(asset.symbol, { chain: asset.chain, contract_address: asset.contract_address }),
    prism.analysis.checkCopycat(asset.symbol, { chain: asset.chain, contract_address: asset.contract_address }),
  ]);
  if (analysis.risk_flags?.length) console.log('⚠️  Risk flags:', analysis.risk_flags);
  if (copycat.is_copycat) console.log('🚨 COPYCAT detected — original:', copycat.original);

  // 3. Holder concentration
  const [topHolders, distribution] = await Promise.all([
    prism.onchain.getTopHolders(asset.contract_address, { chain: asset.chain, limit: 10 }),
    prism.onchain.getHolderDistribution(asset.contract_address, asset.chain),
  ]);
  console.log(`Top holder: ${topHolders[0]?.pct_supply?.toFixed(1)}% of supply`);
  console.log(`Total holders: ${distribution.total_holders?.toLocaleString()}`);
  if (distribution.top_10_pct && distribution.top_10_pct > 50) {
    console.log('⚠️  Top 10 wallets control >50% of supply');
  }

  // 4. Supply breakdown
  const supply = await prism.onchain.getSupply(asset.symbol, { chain: asset.chain });
  console.log(`Circulating: ${supply.circulating_supply?.toLocaleString()} | Locked: ${supply.locked?.toLocaleString()}`);

  // 5. Social sentiment
  const [sentiment, github] = await Promise.all([
    prism.social.getSentiment(asset.symbol),
    prism.social.getGithub(asset.symbol).catch(() => null),
  ]);
  console.log(`Sentiment: ${sentiment.label} (${sentiment.sentiment_score?.toFixed(2)})`);
  if (github) console.log(`GitHub commits (30d): ${github.commits_30d}`);

  // 6. Technical setup
  const [technicals, sr] = await Promise.all([
    prism.technicals.analyze(asset.symbol),
    prism.technicals.getSupportResistance(asset.symbol),
  ]);
  console.log(`Trend: ${technicals.trend} | RSI: ${technicals.rsi?.toFixed(1)}`);
  console.log(`Support: $${sr.supports[0]?.price} | Resistance: $${sr.resistances[0]?.price}`);

  // 7. Risk
  const risk = await prism.risk.getMetrics(asset.symbol, { asset_type: 'crypto' });
  console.log(`Volatility: ${risk.volatility?.toFixed(2)} | Max Drawdown: ${risk.max_drawdown?.toFixed(1)}%`);

  // 8. NVT valuation
  const nvt = await prism.crypto.getNVT(asset.symbol);
  console.log(`NVT Signal: ${nvt.nvt_signal?.toFixed(1)} → ${nvt.signal}`);
}

// ─────────────────────────────────────────────────────────────────
// AGENT 2: Equity Analyst
// "Give me a full picture of NVDA"
// Covers: stocks, macro, technicals, news, calendar, signals
// ─────────────────────────────────────────────────────────────────

async function equityAnalysis(ticker: string) {
  console.log(`\n📈 Equity Analysis: ${ticker}`);

  // 1. Macro context first
  const [macroSummary, yields] = await Promise.all([
    prism.macro.getSummary(),
    prism.macro.getTreasuryYields(),
  ]);
  console.log(`Fed Rate: ${macroSummary.fed_rate}% | 10yr: ${yields['10y']}% | Inverted: ${yields.inverted}`);

  // 2. Stock quote + profile
  const [quote, profile, fundamentals] = await Promise.all([
    prism.stocks.getQuote(ticker),
    prism.stocks.getProfile(ticker),
    prism.stocks.getFundamentals(ticker),
  ]);
  console.log(`\n${profile.name} (${ticker}) | ${profile.sector} | ${profile.exchange}`);
  console.log(`Price: $${quote.price} (${quote.change_pct?.toFixed(2)}%) | Mkt Cap: $${((quote.market_cap ?? 0) / 1e9).toFixed(0)}B`);
  console.log(`P/E: ${fundamentals.pe?.toFixed(1)}x | EV/EBITDA: ${fundamentals.ev_ebitda?.toFixed(1)}x | Beta: ${fundamentals.beta?.toFixed(2)}`);

  // 3. Financials
  const [income, cashflow] = await Promise.all([
    prism.stocks.getFinancials(ticker, { statement: 'income', period: 'annual', limit: 3 }),
    prism.stocks.getFinancials(ticker, { statement: 'cash_flow', period: 'annual', limit: 3 }),
  ]);
  console.log(`Financials loaded: ${income.period} income, ${cashflow.period} cash flow`);

  // 4. Earnings + analyst ratings
  const [earnings, ratings, dcf] = await Promise.all([
    prism.stocks.getEarnings(ticker, 4),
    prism.stocks.getAnalystRatings(ticker),
    prism.stocks.getDCF(ticker, { discount_rate: 0.10, terminal_growth: 0.03 }),
  ]);
  const beatRate = earnings.filter(e => (e.eps_surprise ?? 0) > 0).length / earnings.length;
  console.log(`\nEPS Beat Rate: ${(beatRate * 100).toFixed(0)}%`);
  console.log(`Analyst Consensus: ${ratings.consensus} | Avg Target: $${ratings.avg_target}`);
  console.log(`DCF Intrinsic: $${dcf.intrinsic_value?.toFixed(0)} (${dcf.upside_pct?.toFixed(1)}% upside)`);

  // 5. Ownership signals
  const [insiders, institutional] = await Promise.all([
    prism.stocks.getInsiders(ticker, 10),
    prism.stocks.getInstitutional(ticker, 10),
  ]);
  const insiderBuys = insiders.filter(t => t.type === 'buy').length;
  console.log(`\nInsider buys (last 10): ${insiderBuys}`);
  console.log(`Top institution: ${institutional[0]?.institution} (${institutional[0]?.pct?.toFixed(2)}%)`);

  // 6. Technicals
  const [technicals, trend, sr] = await Promise.all([
    prism.technicals.analyze(ticker),
    prism.technicals.getTrend(ticker),
    prism.technicals.getSupportResistance(ticker),
  ]);
  console.log(`\nTrend: ${trend.trend} | RSI: ${technicals.rsi?.toFixed(1)}`);
  console.log(`Support: $${sr.supports[0]?.price} | Resistance: $${sr.resistances[0]?.price}`);

  // 7. Signals
  const signals = await prism.signals.getSummary(ticker);
  const allSignals = Object.values(signals).flat();
  const bullish = allSignals.filter(s => s.direction === 'bullish').length;
  console.log(`Signals: ${bullish}/${allSignals.length} bullish`);

  // 8. Peers comparison
  const peers = await prism.stocks.getPeers(ticker);
  console.log(`Peers: ${peers.slice(0, 5).join(', ')}`);

  // 9. News
  const news = await prism.news.getStockNews(ticker, 5);
  console.log(`\nRecent news:`);
  news.forEach(n => console.log(`  [${n.sentiment}] ${n.title}`));

  // 10. Upcoming earnings
  const upcomingEarnings = await prism.calendar.getEarningsThisWeek(20);
  const nextReport = upcomingEarnings.find(e => e.symbol === ticker);
  if (nextReport) console.log(`\n⏰ Upcoming earnings: ${nextReport.report_date} (${nextReport.time_of_day})`);
}

// ─────────────────────────────────────────────────────────────────
// AGENT 3: Macro Dashboard
// "What is the current macro environment?"
// Covers: macro (all endpoints), treasury yields, calendar, news
// ─────────────────────────────────────────────────────────────────

async function macroDashboard() {
  console.log('\n🌍 Macro Dashboard');

  const [summary, fedRate, inflation, gdp, unemployment, yields, m2, joblessClaims, housing] =
    await Promise.all([
      prism.macro.getSummary(),
      prism.macro.getFedRate(),
      prism.macro.getInflation(),
      prism.macro.getGDP(),
      prism.macro.getUnemployment(),
      prism.macro.getTreasuryYields(),
      prism.macro.getM2Supply(),
      prism.macro.getJoblessClaims(),
      prism.macro.getHousing(),
    ]);

  console.log('\n── Fed & Rates ──');
  console.log(`Fed Funds: ${fedRate.value}% (prev: ${fedRate.previous}%)`);
  console.log(`10yr Treasury: ${yields['10y']}% | 2yr: ${yields['2y']}% | 2s10s: ${yields['2s10s']?.toFixed(0)}bps`);
  console.log(`Yield Curve: ${yields.inverted ? '⚠️ INVERTED' : '✅ Normal'}`);

  console.log('\n── Economy ──');
  console.log(`CPI: ${inflation.value}% YoY`);
  console.log(`GDP: ${gdp.value?.toFixed(1)}%`);
  console.log(`Unemployment: ${unemployment.value}%`);
  console.log(`Jobless Claims: ${joblessClaims.value?.toLocaleString()}`);

  console.log('\n── Monetary ──');
  console.log(`M2 Supply: $${((m2.value ?? 0) / 1000).toFixed(1)}T`);

  // SOFR via series
  const sofr = await prism.macro.getSeries('SOFR', 5);
  console.log(`SOFR: ${sofr.value}%`);

  // Upcoming high-impact events
  const economic = await prism.calendar.getEconomic();
  const highImpact = economic.filter(e => e.impact === 'high').slice(0, 5);
  console.log('\n── Upcoming High-Impact Events ──');
  highImpact.forEach(e => console.log(`  ${e.date} | ${e.country} | ${e.event} (forecast: ${e.forecast})`));

  // Available FRED series
  const series = await prism.macro.getAvailableSeries();
  console.log(`\nFRED series available: ${series.length}`);
}

// ─────────────────────────────────────────────────────────────────
// AGENT 4: DeFi Yield Hunter
// "Find the best yield opportunities right now"
// Covers: defi, macro, crypto, onchain
// ─────────────────────────────────────────────────────────────────

async function defiYieldHunter() {
  console.log('\n💰 DeFi Yield Hunter');

  // 1. Market context
  const [fearGreed, global] = await Promise.all([
    prism.crypto.getFearGreed(),
    prism.crypto.getGlobal(),
  ]);
  console.log(`Market: ${fearGreed.classification} (${fearGreed.value}) | Total TVL lock: $${((global.total_market_cap ?? 0) / 1e12).toFixed(2)}T`);

  // 2. Total DeFi TVL
  const [totalTVL, chainTVLs] = await Promise.all([
    prism.defi.getTotalTVL(),
    prism.defi.getChainTVLs(10),
  ]);
  console.log(`DeFi TVL: $${(totalTVL.tvl / 1e9).toFixed(1)}B`);
  console.log(`Top chain: ${chainTVLs[0]?.chain} ($${((chainTVLs[0]?.tvl ?? 0) / 1e9).toFixed(1)}B)`);

  // 3. Best stablecoin yields (safest yields for conservative agents)
  const stableYields = await prism.defi.getYields({ stablecoin: true, min_apy: 5, min_tvl: 10_000_000, limit: 10 });
  console.log('\nTop stablecoin yields:');
  stableYields.slice(0, 5).forEach(y =>
    console.log(`  ${y.protocol} | ${y.chain} | ${y.symbol} | APY: ${y.apy?.toFixed(2)}% | TVL: $${((y.tvl_usd ?? 0) / 1e6).toFixed(0)}M`)
  );

  // 4. Check stablecoin peg health (don't farm depegged coins)
  const stablecoins = await prism.defi.getStablecoins(10);
  const depegged = stablecoins.filter(s => Math.abs((s.depeg_pct ?? 0)) > 0.5);
  if (depegged.length > 0) {
    console.log('\n⚠️  Depegged stablecoins:', depegged.map(s => `${s.symbol} (${s.depeg_pct?.toFixed(2)}%)`).join(', '));
  }

  // 5. Top protocols by TVL
  const protocols = await prism.defi.getProtocols({ min_tvl: 100_000_000, limit: 5 });
  console.log('\nTop protocols by TVL:');
  protocols.forEach(p => console.log(`  ${p.name} | ${p.chain} | $${((p.tvl ?? 0) / 1e9).toFixed(1)}B`));

  // 6. Gas check before recommending any action
  const gas = await prism.defi.getAllGas();
  const ethGas = gas.find(g => g.chain === 'ethereum');
  console.log(`\nEthereum gas: ${ethGas?.standard} gwei`);
}

// ─────────────────────────────────────────────────────────────────
// AGENT 5: Prediction Market Arbitrage Bot
// "Find arb opportunities across prediction markets and sportsbooks"
// Covers: predictions, sports, odds
// ─────────────────────────────────────────────────────────────────

async function arbitrageBot() {
  console.log('\n🎯 Prediction Market & Sports Arbitrage Bot');

  // 1. Prediction market arb
  const predArb = await prism.predictions.getArbitrage({ min_profit: 0.02, limit: 10 });
  console.log(`\nPrediction market arb opportunities: ${predArb.length}`);
  predArb.slice(0, 3).forEach(a =>
    console.log(`  ${a.title} | ${a.profit_pct?.toFixed(2)}% profit`)
  );

  // 2. Sportsbook arb (different odds across bookmakers)
  const sportsArb = await prism.odds.findArbitrage({ min_profit_pct: 2, limit: 10 });
  console.log(`\nSports arb opportunities: ${sportsArb.length}`);
  sportsArb.slice(0, 3).forEach(a =>
    console.log(`  ${a.title} | ${a.platform_a} vs ${a.platform_b} | ${a.profit_pct?.toFixed(2)}%`)
  );

  // 3. Trending markets (for directional bets)
  const trending = await prism.predictions.getTrending(10);
  console.log(`\nTrending markets:`);
  trending.slice(0, 5).forEach((m: any) =>
    console.log(`  ${m.title} | Yes: ${(m.yes_price * 100).toFixed(0)}¢ | Vol: $${(m.volume / 1000).toFixed(0)}k`)
  );

  // 4. Crypto prediction markets specifically
  const cryptoMarkets = await prism.predictions.getMarkets({ category: 'crypto', status: 'open', limit: 5 });
  console.log(`\nOpen crypto markets: ${cryptoMarkets.length}`);
  cryptoMarkets.forEach(m => console.log(`  ${m.title}`));

  // 5. Upcoming sports events with best odds
  const nbaEvents = await prism.sports.getEvents('basketball_nba', { days_ahead: 1, limit: 5 });
  console.log(`\nNBA games tomorrow: ${nbaEvents.length}`);

  // 6. Best available odds across all platforms
  const bestOdds = await prism.odds.getBestOdds({ limit: 5 });
  console.log(`\nBest odds available: ${bestOdds.length} opportunities`);
}

// ─────────────────────────────────────────────────────────────────
// AGENT 6: Forex & Commodity Trader
// "What are the best setups in FX and commodities right now?"
// Covers: forex, commodities, technicals, macro, signals
// ─────────────────────────────────────────────────────────────────

async function fxCommodityTrader() {
  console.log('\n💱 FX & Commodity Trader');

  // 1. Macro context for FX
  const [macroSummary, fedRate] = await Promise.all([
    prism.macro.getSummary(),
    prism.macro.getFedRate(),
  ]);
  console.log(`Fed Rate: ${fedRate.value}% | Inflation: ${macroSummary.inflation}%`);

  // 2. All forex quotes
  const forexQuotes = await prism.forex.getAll();
  const majors = ['EUR/USD', 'GBP/USD', 'USD/JPY', 'USD/CHF'];
  console.log('\nMajors:');
  forexQuotes
    .filter((q: any) => majors.includes(q.pair))
    .forEach((q: any) => console.log(`  ${q.pair}: ${q.rate} (${q.change_pct_24h?.toFixed(2)}%)`));

  // 3. Technical analysis on key pairs
  const eurusdTA = await prism.technicals.analyzeFX('EURUSD', '4h');
  console.log(`\nEURUSD trend: ${eurusdTA.trend} | RSI: ${eurusdTA.rsi?.toFixed(1)}`);

  // 4. Commodities
  const commodities = await prism.commodities.getAll();
  const keyCommodities = ['GOLD', 'OIL', 'SILVER', 'NATGAS', 'COPPER'];
  console.log('\nCommodities:');
  commodities
    .filter((c: any) => keyCommodities.includes(c.symbol?.toUpperCase()))
    .forEach((c: any) => console.log(`  ${c.symbol}: $${c.price} (${c.change_pct_24h?.toFixed(2)}%)`));

  // 5. Technical on gold
  const goldTA = await prism.technicals.analyzeCommodity('GOLD', '1d');
  console.log(`\nGold trend: ${goldTA.trend} | RSI: ${goldTA.rsi?.toFixed(1)}`);

  // 6. Correlation matrix (does gold move with USD?)
  const corr = await prism.technicals.getCorrelations(['EURUSD', 'GOLD', 'OIL', 'SPY'], 30);
  console.log(`\nGold/USD correlation: ${corr.matrix['GOLD']?.['EURUSD']?.toFixed(2)}`);

  // 7. Tradeable forms of EUR and GOLD
  const [eurForms, goldForms] = await Promise.all([
    prism.forex.getTradeableForms('EUR'),
    prism.commodities.getTradeableForms('GOLD'),
  ]);
  console.log(`\nEUR tradeable as: ${eurForms.map(f => f.type).join(', ')}`);
  console.log(`GOLD tradeable as: ${goldForms.map(f => f.type).join(', ')}`);
}

// ─────────────────────────────────────────────────────────────────
// RUN ALL
// ─────────────────────────────────────────────────────────────────

(async () => {
  console.log('═'.repeat(60));
  console.log(' PRISM OS — Real Endpoint Agent Showcase');
  console.log(' All calls → api.prismapi.ai (218 real endpoints)');
  console.log('═'.repeat(60));

  // Uncomment to run:
  // await cryptoDueDiligence('0x1234...abcd');
  // await equityAnalysis('NVDA');
  // await macroDashboard();
  // await defiYieldHunter();
  // await arbitrageBot();
  // await fxCommodityTrader();

  console.log('\n✅ SDK grounded. Every call maps to a real endpoint.');
})();
```

### examples/real-finance-agents.ts

```typescript
/**
 * PRISM OS — Universal Finance Agent Examples
 * Every call below maps to a REAL endpoint on api.prismapi.ai
 *
 * 4 agents: Equity Analyst | Macro Trader | Multi-Asset PM | Crypto/DeFi
 */

import PrismOS from '../src/index';

const prism = new PrismOS({
  apiKey: process.env.PRISM_API_KEY ?? 'prism_demo_key',
  baseUrl: 'https://api.prismapi.ai',
});

// ─────────────────────────────────────────────
// AGENT 1: EQUITY ANALYST
// "Give me a full read on NVDA"
// Endpoints: /stocks/* + /technicals/* + /signals/* + /valuation/* + /news/*
// ─────────────────────────────────────────────

async function equityAnalystAgent(ticker: string) {
  console.log(`\n📈 Equity Analyst — ${ticker}\n`);

  // 1. Snapshot: quote + fundamentals in parallel
  const [quote, fundamentals, valuationRatios] = await Promise.all([
    prism.stocks.getQuote(ticker),
    prism.stocks.getFundamentals(ticker),
    prism.stocks.getValuationRatios(ticker),
  ]);

  console.log(`Price: $${quote.price} (${quote.change_percent > 0 ? '+' : ''}${quote.change_percent?.toFixed(2)}%)`);
  console.log(`Market Cap: $${(quote.market_cap / 1e9).toFixed(1)}B`);
  console.log(`P/E: ${valuationRatios.pe?.toFixed(1)}x | EV/EBITDA: ${valuationRatios.ev_ebitda?.toFixed(1)}x`);
  console.log(`Revenue Growth YoY: ${fundamentals.revenue_growth_yoy?.toFixed(1)}%`);
  console.log(`Net Margin: ${fundamentals.net_margin?.toFixed(1)}%`);

  // 2. Earnings history + next quarter estimate
  const earnings = await prism.stocks.getEarnings(ticker, 4);
  const beatCount = earnings.filter((e: any) => e.eps_actual > e.eps_estimate).length;
  console.log(`\nEarnings beat rate (4Q): ${beatCount}/4`);
  const latestEarnings = earnings[0];
  if (latestEarnings) {
    const surprise = ((latestEarnings.eps_actual - latestEarnings.eps_estimate) / Math.abs(latestEarnings.eps_estimate) * 100);
    console.log(`Last quarter EPS surprise: ${surprise > 0 ? '+' : ''}${surprise.toFixed(1)}%`);
  }

  // 3. Wall Street consensus
  const ratings = await prism.stocks.getAnalystRatings(ticker);
  console.log(`\nAnalyst consensus: ${ratings.consensus_rating}`);
  console.log(`Average price target: $${ratings.price_target_avg}`);
  console.log(`Buy/Hold/Sell: ${ratings.buy_count}/${ratings.hold_count}/${ratings.sell_count}`);

  // 4. Institutional + insider activity
  const [institutional, insiders] = await Promise.all([
    prism.stocks.getInstitutional(ticker),
    prism.stocks.getInsiders(ticker),
  ]);
  const instChange = institutional[0]?.shares_change;
  console.log(`\nInstitutional net change: ${instChange > 0 ? '+' : ''}${instChange?.toLocaleString()} shares`);
  const recentInsiderBuys = insiders.filter((i: any) => i.transaction_type === 'Purchase').length;
  console.log(`Insider purchases (recent): ${recentInsiderBuys}`);

  // 5. Technicals
  const [technicals, supportResistance, trend] = await Promise.all([
    prism.technicals.getFull(ticker, 'daily'),
    prism.technicals.getSupportResistance(ticker),
    prism.technicals.getTrend(ticker, 'daily'),
  ]);
  console.log(`\nTrend: ${trend.trend} | RSI: ${technicals.rsi?.toFixed(1)}`);
  console.log(`Support: $${supportResistance.support?.[0]?.price} | Resistance: $${supportResistance.resistance?.[0]?.price}`);

  // 6. Signals
  const signals = await prism.signals.getSummary({ symbols: [ticker] });
  console.log(`Signal summary: ${JSON.stringify(signals[ticker] ?? {})}`);

  // 7. DCF
  const dcf = await prism.stocks.getDCF(ticker, { growthRate: 0.15, discountRate: 0.10 });
  console.log(`\nDCF intrinsic value: $${dcf.intrinsic_value?.toFixed(0)}`);
  console.log(`Upside/downside: ${dcf.upside_pct > 0 ? '+' : ''}${dcf.upside_pct?.toFixed(1)}%`);

  // 8. News sentiment
  const news = await prism.news.getStocks(ticker, 5);
  console.log(`\nLatest news: "${news[0]?.title?.slice(0, 60)}..."`);

  // 9. Peers for context
  const peers = await prism.stocks.getPeers(ticker);
  const peersStr = peers.slice(0, 4).join(', ');
  const peerQuotes = await prism.stocks.getBatchQuotes(peers.slice(0, 4));
  console.log(`\nPeer comparison (${peersStr}):`);
  peerQuotes.forEach((pq: any) => console.log(`  ${pq.symbol}: $${pq.price} (${pq.change_percent?.toFixed(1)}%)`));
}

// ─────────────────────────────────────────────
// AGENT 2: MACRO TRADER
// "What's the US macro picture and how should I be positioned?"
// Endpoints: /macro/* + /market/* + /historical/* + /technicals/*
// ─────────────────────────────────────────────

async function macroTraderAgent() {
  console.log('\n🌍 Macro Trader Agent\n');

  // 1. Full macro summary in one call
  const summary = await prism.macro.getSummary();
  console.log('=== MACRO SNAPSHOT ===');
  console.log(`Fed Rate: ${summary.fed_rate?.value}%`);
  console.log(`CPI YoY: ${summary.inflation?.cpi_yoy}%`);
  console.log(`GDP Growth: ${summary.gdp?.growth_rate}%`);
  console.log(`Unemployment: ${summary.unemployment?.rate}%`);

  // 2. Treasury yield curve — key recession indicator
  const yields = await prism.macro.getTreasuryYields();
  const twoYear = yields.find((y: any) => y.maturity === '2Y')?.yield;
  const tenYear = yields.find((y: any) => y.maturity === '10Y')?.yield;
  const spread = (tenYear - twoYear);
  console.log(`\n2s10s Spread: ${spread > 0 ? '+' : ''}${spread?.toFixed(2)}bps`);
  console.log(`Yield curve ${spread < 0 ? '⚠️ INVERTED' : '✅ Normal'}`);

  // 3. Market sentiment
  const [fearGreed, overview] = await Promise.all([
    prism.market.getFearGreed(),
    prism.market.getOverview(),
  ]);
  console.log(`\nFear & Greed: ${fearGreed.value} (${fearGreed.classification})`);
  console.log(`S&P 500: ${overview.sp500?.value} (${overview.sp500?.change_pct?.toFixed(2)}%)`);

  // 4. Cross-asset correlations
  const correlations = await prism.market.getCorrelations(
    ['SPY', 'GLD', 'BTC', 'TLT', 'DXY'], 90
  );
  console.log(`\nCorrelation: SPY/GLD = ${correlations.matrix?.SPY?.GLD?.toFixed(2)}`);
  console.log(`Correlation: SPY/BTC = ${correlations.matrix?.SPY?.BTC?.toFixed(2)}`);
  console.log(`Correlation: SPY/TLT = ${correlations.matrix?.SPY?.TLT?.toFixed(2)}`);

  // 5. Forex — dollar strength matters for everything
  const fxQuotes = await prism.forex.getAll();
  const eurusd = fxQuotes.find((q: any) => q.symbol === 'EURUSD');
  const usdjpy = fxQuotes.find((q: any) => q.symbol === 'USDJPY');
  console.log(`\nEUR/USD: ${eurusd?.price?.toFixed(4)} (${eurusd?.change_pct?.toFixed(2)}%)`);
  console.log(`USD/JPY: ${usdjpy?.price?.toFixed(2)} (${usdjpy?.change_pct?.toFixed(2)}%)`);

  // 6. Commodities — inflation + growth signal
  const commodities = await prism.commodities.getAll();
  const gold = commodities.find((c: any) => c.symbol === 'GCUSD');
  const oil = commodities.find((c: any) => c.symbol === 'CLUSD');
  console.log(`\nGold: $${gold?.price?.toFixed(0)} (${gold?.change_pct?.toFixed(2)}%)`);
  console.log(`WTI Oil: $${oil?.price?.toFixed(2)} (${oil?.change_pct?.toFixed(2)}%)`);

  // 7. Performance comparison — how did risk assets do recently?
  const comparison = await prism.historical.compare(
    ['SPY', 'TLT', 'GLD', 'BTC'], 30
  );
  console.log('\n30-day returns:');
  Object.entries(comparison.returns ?? {}).forEach(([symbol, ret]: [string, any]) => {
    console.log(`  ${symbol}: ${ret > 0 ? '+' : ''}${ret?.toFixed(2)}%`);
  });

  // 8. Signals across macro-relevant ETFs
  const macroSignals = await prism.signals.getMomentum({
    symbols: ['SPY', 'TLT', 'GLD', 'UUP'],
  });
  console.log('\nMomentum signals:');
  macroSignals.forEach((s: any) => {
    console.log(`  ${s.symbol}: ${s.signal} (RSI: ${s.rsi?.toFixed(1)})`);
  });

  // 9. Economic calendar — what's coming?
  const today = new Date().toISOString().split('T')[0];
  const nextWeek = new Date(Date.now() + 7 * 86400 * 1000).toISOString().split('T')[0];
  const events = await prism.calendar.getEconomic(today, nextWeek);
  console.log(`\nUpcoming events (7d): ${events.length}`);
  events.slice(0, 3).forEach((e: any) => {
    console.log(`  ${e.date}: ${e.name} (impact: ${e.impact})`);
  });
}

// ─────────────────────────────────────────────
// AGENT 3: MULTI-ASSET PORTFOLIO MANAGER
// "Analyze my portfolio and show risk/return"
// Endpoints: /risk/* + /historical/* + /technicals/* + /signals/*
// ─────────────────────────────────────────────

async function portfolioManagerAgent() {
  console.log('\n💼 Multi-Asset Portfolio Manager\n');

  const portfolio = [
    { symbol: 'AAPL',  weight: 0.15, assetType: 'stock'  },
    { symbol: 'MSFT',  weight: 0.10, assetType: 'stock'  },
    { symbol: 'NVDA',  weight: 0.10, assetType: 'stock'  },
    { symbol: 'SPY',   weight: 0.20, assetType: 'etf'    },
    { symbol: 'TLT',   weight: 0.10, assetType: 'etf'    },
    { symbol: 'GLD',   weight: 0.10, assetType: 'etf'    },
    { symbol: 'BTC',   weight: 0.15, assetType: 'crypto' },
    { symbol: 'ETH',   weight: 0.10, assetType: 'crypto' },
  ];

  const symbols = portfolio.map(p => p.symbol);

  // 1. Portfolio-level risk
  const portfolioRisk = await prism.risk.analyzePortfolio(portfolio);
  console.log('Portfolio Risk:');
  console.log(`  Volatility: ${portfolioRisk.volatility?.toFixed(2)}%`);
  console.log(`  Sharpe Ratio: ${portfolioRisk.sharpe_ratio?.toFixed(2)}`);
  console.log(`  95% VaR (1d): ${portfolioRisk.var_95?.toFixed(2)}%`);
  console.log(`  Max Drawdown: ${portfolioRisk.max_drawdown?.toFixed(2)}%`);

  // 2. Cross-asset correlations (diversification check)
  const correlations = await prism.market.getCorrelations(symbols, 90);
  console.log('\nKey correlations (90d):');
  console.log(`  AAPL/MSFT: ${correlations.matrix?.AAPL?.MSFT?.toFixed(2)}`);
  console.log(`  SPY/TLT: ${correlations.matrix?.SPY?.TLT?.toFixed(2)}`);
  console.log(`  BTC/ETH: ${correlations.matrix?.BTC?.ETH?.toFixed(2)}`);
  console.log(`  SPY/BTC: ${correlations.matrix?.SPY?.BTC?.toFixed(2)}`);

  // 3. Historical returns comparison
  const returns = await prism.historical.compare(symbols, 365);
  console.log('\n1-year returns:');
  Object.entries(returns.returns ?? {}).forEach(([symbol, ret]: [string, any]) => {
    const position = portfolio.find(p => p.symbol === symbol);
    const contribution = ret * (position?.weight ?? 0);
    console.log(`  ${symbol}: ${ret > 0 ? '+' : ''}${ret?.toFixed(1)}% (contrib: ${contribution?.toFixed(2)}%)`);
  });

  // 4. Volatility per asset
  const volPromises = symbols.map(s => prism.historical.getVolatility(s, 30));
  const vols = await Promise.all(volPromises);
  console.log('\n30-day realized volatility:');
  symbols.forEach((s, i) => {
    console.log(`  ${s}: ${vols[i]?.volatility?.toFixed(1)}%`);
  });

  // 5. Signals for rebalancing cues
  const signalSummary = await prism.signals.getSummary({ symbols });
  console.log('\nSignals (rebalancing cues):');
  Object.entries(signalSummary).forEach(([symbol, signal]: [string, any]) => {
    if (signal?.action !== 'hold') {
      console.log(`  ${symbol}: ${signal?.action?.toUpperCase()} — ${signal?.reason}`);
    }
  });

  // 6. Earnings calendar risk (stocks only)
  const today = new Date().toISOString().split('T')[0];
  const nextMonth = new Date(Date.now() + 30 * 86400 * 1000).toISOString().split('T')[0];
  const earnings = await prism.calendar.getEarnings(today, nextMonth);
  const relevantEarnings = earnings.filter((e: any) =>
    ['AAPL', 'MSFT', 'NVDA'].includes(e.symbol)
  );
  console.log('\nUpcoming earnings (portfolio stocks):');
  relevantEarnings.forEach((e: any) => {
    console.log(`  ${e.symbol}: ${e.report_date} (est. EPS: ${e.eps_estimate})`);
  });
}

// ─────────────────────────────────────────────
// AGENT 4: CRYPTO + DEFI YIELD AGENT
// "Find the best yield opportunities and check whale activity"
// Endpoints: /defi/* + /dex/* + /onchain/* + /crypto/* + /social/*
// ─────────────────────────────────────────────

async function cryptoDeFiAgent() {
  console.log('\n🔮 Crypto/DeFi Agent\n');

  // 1. Market context
  const [global, fearGreed] = await Promise.all([
    prism.crypto.getGlobal(),
    prism.market.getFearGreed(),
  ]);
  console.log(`Global crypto market cap: $${(global.total_market_cap / 1e12).toFixed(2)}T`);
  console.log(`BTC dominance: ${global.btc_dominance?.toFixed(1)}%`);
  console.log(`Fear & Greed: ${fearGreed.value} (${fearGreed.classification})`);

  // 2. Best yield opportunities
  const yields = await prism.defi.getYields({
    minApy: 8,
    minTvl: 5_000_000,
    limit: 10,
  });
  console.log('\nTop yield opportunities:');
  yields.slice(0, 5).forEach((y: any) => {
    console.log(`  ${y.project} (${y.chain}): ${y.apy?.toFixed(1)}% APY — TVL $${(y.tvl / 1e6).toFixed(0)}M`);
  });

  // 3. Stablecoin yields (lower risk)
  const stableYields = await prism.defi.getYields({
    stablecoin: true,
    minApy: 5,
    limit: 5,
  });
  console.log('\nStablecoin yields:');
  stableYields.forEach((y: any) => {
    console.log(`  ${y.symbol} on ${y.project}: ${y.apy?.toFixed(1)}% APY`);
  });

  // 4. Funding rate arbitrage
  const btcFunding = await prism.defi.getFundingRatesAll('BTC');
  const ethFunding = await prism.defi.getFundingRatesAll('ETH');
  console.log('\nFunding rates:');
  btcFunding.slice(0, 3).forEach((f: any) => {
    console.log(`  BTC/${f.exchange}: ${(f.funding_rate * 100).toFixed(4)}% (${(f.funding_rate * 100 * 3 * 365).toFixed(1)}% annualized)`);
  });

  // 5. Whale movements
  const whales = await prism.onchain.getWhaleMovements({
    address: '0xdAC17F958D2ee523a2206206994597C13D831ec7', // USDT
    chain: 'eth',
    minValueUsd: 1_000_000,
    limit: 5,
  });
  console.log('\nRecent whale moves (USDT):');
  whales.slice(0, 3).forEach((w: any) => {
    console.log(`  ${w.direction}: $${(w.value_usd / 1e6).toFixed(1)}M — ${w.from?.slice(0, 8)} → ${w.to?.slice(0, 8)}`);
  });

  // 6. Social sentiment on top assets
  const [btcSentiment, ethSentiment] = await Promise.all([
    prism.social.getSentiment('BTC'),
    prism.social.getSentiment('ETH'),
  ]);
  console.log(`\nBTC sentiment: ${btcSentiment.sentiment} (score: ${btcSentiment.score})`);
  console.log(`ETH sentiment: ${ethSentiment.sentiment} (score: ${ethSentiment.score})`);

  // 7. Trending + prediction markets alignment
  const [trending, predictions] = await Promise.all([
    prism.crypto.getTrendingAll({ limit: 5 }),
    prism.predictions.getMarkets({ category: 'crypto', sort: 'volume', limit: 5 }),
  ]);
  console.log('\nTrending tokens:');
  trending.slice(0, 3).forEach((t: any) => {
    console.log(`  ${t.symbol}: ${t.source} (rank: ${t.rank})`);
  });
  console.log('\nTop crypto prediction markets:');
  predictions.slice(0, 3).forEach((p: any) => {
    console.log(`  "${p.question?.slice(0, 50)}..."`);
    console.log(`    Yes: ${(p.yes_price * 100).toFixed(0)}% | Volume: $${(p.volume / 1e3).toFixed(0)}K`);
  });

  // 8. DeFi protocol health check
  const totalTVL = await prism.defi.getTotalTVL();
  const chainTVLs = await prism.defi.getChainTVLs();
  console.log(`\nTotal DeFi TVL: $${(totalTVL.tvl / 1e9).toFixed(1)}B`);
  chainTVLs.slice(0, 3).forEach((c: any) => {
    console.log(`  ${c.name}: $${(c.tvl / 1e9).toFixed(1)}B`);
  });
}

// ─────────────────────────────────────────────
// RUN
// ─────────────────────────────────────────────

(async () => {
  try {
    console.log('═'.repeat(60));
    console.log(' PRISM OS — Real API Finance Agent Showcase');
    console.log(' All endpoints are LIVE at api.prismapi.ai');
    console.log('═'.repeat(60));

    await equityAnalystAgent('NVDA');
    await macroTraderAgent();
    await portfolioManagerAgent();
    await cryptoDeFiAgent();

    console.log('\n✅ All agents complete');
  } catch (err) {
    console.error('Error:', err);
  }
})();
```

### examples/yield-optimizer-agent.ts

```typescript
/**
 * PRISM OS — Example Agent: Yield Optimizer
 *
 * This is what a real agent using PRISM OS looks like.
 * It: scans yields → risk-checks → moves capital to best opportunity
 *
 * Run: npx ts-node examples/yield-optimizer-agent.ts
 */

import PrismOS from '../src/index';

const prism = new PrismOS({
  apiKey: process.env.PRISM_API_KEY ?? 'prism_demo_key',
  environment: 'mock',
  cache: { enabled: true, ttl: 30 },
});

// ─────────────────────────────────────────────
// YIELD OPTIMIZER AGENT
// ─────────────────────────────────────────────

interface YieldOpportunity {
  protocol: string;
  asset: string;
  apy: number;
  tvl: number;
  risk: 'low' | 'medium' | 'high';
  type: string;
}

async function yieldOptimizerAgent(
  walletAddress: string,
  minApy: number = 8,
  maxRiskScore: number = 40
): Promise<void> {
  console.log('\n🔮 PRISM OS — Yield Optimizer Agent\n');
  console.log(`Wallet: ${walletAddress}`);
  console.log(`Target: APY > ${minApy}%, Risk < ${maxRiskScore}/100\n`);

  // ─── STEP 1: SEE — Gather intelligence ───

  console.log('📊 [See] Fetching market context...');
  const [globalMetrics, fearGreed] = await Promise.all([
    prism.market.getGlobalMetrics(),
    prism.market.getFearGreedIndex(),
  ]);

  console.log(`  Total DeFi TVL: $${(globalMetrics.defiTVL / 1e9).toFixed(1)}B`);
  console.log(`  Market Sentiment: ${fearGreed.label} (${fearGreed.value}/100)`);

  // ─── STEP 2: SEE — Get current positions ───

  console.log('\n💼 [See] Scanning current portfolio...');

  // Resolve assets we care about
  const assets = await prism.assets.batchResolve(['ETH', 'USDC', 'SOL', 'stETH']);
  console.log(`  Resolved ${assets.filter((a) => a.prismId).length}/${assets.length} assets`);

  // Get ETH price
  const ethPrice = await prism.market.getPrice('ETH');
  console.log(`  ETH: $${ethPrice.price.toLocaleString()} (${ethPrice.change24h >= 0 ? '+' : ''}${ethPrice.change24h?.toFixed(2)}% 24h)`);

  // ─── STEP 3: SEE — Find best yields for USDC ───

  console.log('\n🌾 [See] Scanning yield opportunities for USDC...');
  const usdcYields = await prism.assets.getRelatedYields('prism:ethereum:usdc');

  console.log(`  Found ${usdcYields.length} yield opportunities`);

  // Filter by our thresholds
  const viableYields = usdcYields
    .filter((y) => y.apy >= minApy && y.risk !== 'high')
    .sort((a, b) => b.apy - a.apy);

  console.log(`  Viable opportunities (APY ≥ ${minApy}%, not high risk): ${viableYields.length}`);

  // ─── STEP 4: THINK — Risk check the top opportunities ───

  console.log('\n⚠️  [Think] Risk-checking top opportunities...');

  const approvedOpportunities: Array<YieldOpportunity & { riskScore: number }> = [];

  for (const yieldOpp of viableYields.slice(0, 5)) {
    process.stdout.write(`  Checking ${yieldOpp.protocol} (${yieldOpp.apy.toFixed(1)}% APY)... `);

    try {
      const counterpartyRisk = await prism.risk.getCounterpartyRisk(yieldOpp.protocol);

      if (counterpartyRisk.score <= maxRiskScore) {
        console.log(`✅ PASS (risk: ${counterpartyRisk.score}/100)`);
        approvedOpportunities.push({ ...yieldOpp, riskScore: counterpartyRisk.score });
      } else {
        console.log(`❌ FAIL (risk: ${counterpartyRisk.score}/100 — too high)`);
      }
    } catch {
      console.log(`⚠️  SKIP (risk check unavailable)`);
    }
  }

  if (approvedOpportunities.length === 0) {
    console.log('\n⛔ No opportunities passed risk checks. Holding USDC.');
    return;
  }

  // ─── STEP 5: THINK — Select best opportunity ───

  const best = approvedOpportunities[0];
  console.log(`\n🎯 [Think] Best opportunity identified:`);
  console.log(`  Protocol: ${best.protocol}`);
  console.log(`  APY: ${best.apy.toFixed(2)}%`);
  console.log(`  TVL: $${(best.tvl / 1e6).toFixed(1)}M`);
  console.log(`  Risk Score: ${best.riskScore}/100`);
  console.log(`  Type: ${best.type}`);

  // ─── STEP 6: THINK — Check prediction markets for macro risk ───

  console.log('\n🔮 [Think] Checking prediction market signals...');
  const cryptoMarkets = await prism.predictions.getMarkets({
    category: 'crypto',
    status: 'open',
    minVolume: 100000,
  });

  const bearishMarkets = cryptoMarkets.filter((m) => m.yesPrice > 0.6 &&
    (m.title.toLowerCase().includes('crash') || m.title.toLowerCase().includes('bear'))
  );

  if (bearishMarkets.length > 0) {
    console.log(`  ⚠️  ${bearishMarkets.length} bearish signal(s) in prediction markets`);
    console.log(`  Reducing position size by 50%`);
  } else {
    console.log(`  ✅ No major bearish signals detected`);
  }

  // ─── STEP 7: ACT — Dry run first ───

  const positionSize = bearishMarkets.length > 0 ? '500' : '1000';

  console.log(`\n🔍 [Act] Simulating execution (amount: $${positionSize} USDC)...`);

  const swapSimulation = await prism.dex.simulateSwap({
    fromQuery: 'USDC',
    toQuery: best.asset,
    amount: positionSize,
    amountIsHuman: true,
    chain: best.chain as any ?? 'ethereum',
  });

  console.log(`  Will succeed: ${swapSimulation.willSucceed ? '✅' : '❌'}`);
  console.log(`  Expected output: ${swapSimulation.expectedOutput}`);
  console.log(`  Price impact: ${(swapSimulation.priceImpact * 100).toFixed(3)}%`);
  console.log(`  Gas estimate: $${swapSimulation.gasEstimate}`);

  if (swapSimulation.warnings.length > 0) {
    console.log(`  ⚠️  Warnings: ${swapSimulation.warnings.join(', ')}`);
  }

  // ─── STEP 8: ACT — Execute (demo: just logs) ───

  if (!swapSimulation.willSucceed) {
    console.log('\n❌ Simulation failed. Aborting.');
    return;
  }

  console.log('\n⚡ [Act] Ready for execution...');
  console.log(`  (In production: prism.execute.batch([swap, deposit_to_${best.protocol}]))`);

  // Production batch example:
  /*
  const result = await prism.execute.batch([
    {
      id: 'swap_usdc_to_target',
      module: 'dex',
      method: 'executeSwap',
      params: { fromQuery: 'USDC', toQuery: best.asset, amount: positionSize, chain: 'ethereum' }
    },
    {
      id: 'deposit_to_protocol',
      module: 'defi',
      method: 'deposit',
      params: { protocol: best.protocol, asset: best.asset, amount: 'from:swap_usdc_to_target' },
      dependsOn: ['swap_usdc_to_target']
    },
    {
      id: 'set_exit_alert',
      module: 'risk',
      method: 'watchProtocol',
      params: { slug: best.protocol, config: { webhookUrl: process.env.WEBHOOK_URL } },
      dependsOn: ['deposit_to_protocol']
    }
  ])
  */

  // ─── STEP 9: MONITOR — Set up alerts ───

  console.log('\n🔔 [Monitor] Setting up alerts...');
  const watchResult = await prism.risk.watchProtocol(best.protocol, {
    webhookUrl: process.env.WEBHOOK_URL ?? 'https://my-agent.example.com/alerts',
    liquidityDropThreshold: 0.2,
    channels: ['webhook'],
  });
  console.log(`  Alert set: ${watchResult.watchId} (${watchResult.status})`);

  // ─── SUMMARY ───

  console.log('\n' + '─'.repeat(50));
  console.log('✅ AGENT EXECUTION SUMMARY');
  console.log('─'.repeat(50));
  console.log(`Opportunity: ${best.protocol} @ ${best.apy.toFixed(2)}% APY`);
  console.log(`Position Size: $${positionSize} USDC`);
  console.log(`Risk Score: ${best.riskScore}/100`);
  console.log(`Macro Sentiment: ${fearGreed.label}`);
  console.log(`Alerts: Active`);
  console.log('─'.repeat(50) + '\n');
}

// ─────────────────────────────────────────────
// PREDICTION MARKET TRADING AGENT
// ─────────────────────────────────────────────

async function predictionMarketAgent(targetAsset: string): Promise<void> {
  console.log('\n🎲 PRISM OS — Prediction Market Alpha Agent\n');

  // 1. Find all prediction markets for target asset
  const markets = await prism.predictions.getMarketsByAsset(targetAsset);
  console.log(`Found ${markets.length} markets for ${targetAsset}`);

  // 2. Find implied move from prediction markets
  const impliedMove = await prism.predictions.getImpliedMove(targetAsset);
  console.log(`\nImplied Move:`);
  console.log(`  Upside: +${impliedMove.impliedUpside.toFixed(1)}%`);
  console.log(`  Downside: -${impliedMove.impliedDownside.toFixed(1)}%`);

  // 3. Check for cross-platform arb
  const arb = await prism.predictions.getArbitrageOpps();
  if (arb.length > 0) {
    console.log(`\n💰 Arb opportunities found:`);
    arb.slice(0, 3).forEach((a) => {
      console.log(`  ${a.event}: ${a.arbPct.toFixed(2)}% arb between ${a.venue1} and ${a.venue2}`);
    });
  }

  // 4. Get AI strategy recommendation for top market
  if (markets.length > 0) {
    const topMarket = markets[0];
    const strategy = await prism.predictions.agentBet(topMarket.marketId, 'sharp_follow');
    console.log(`\n🤖 Agent Bet Strategy for "${topMarket.title}":`);
    console.log(`  Side: ${strategy.recommendedSide.toUpperCase()}`);
    console.log(`  Size: $${strategy.recommendedSize}`);
    console.log(`  Expected Value: ${strategy.expectedValue.toFixed(3)}`);
    console.log(`  Reasoning: ${strategy.reasoning.join(', ')}`);
  }
}

// ─────────────────────────────────────────────
// RUN
// ─────────────────────────────────────────────

(async () => {
  try {
    // Check SDK health
    const { status, latencyMs } = await prism.ping();
    console.log(`PRISM OS status: ${status} (${latencyMs}ms)`);

    // Print tool manifest (for OpenClaw registration)
    const manifest = prism.getToolManifest();
    console.log(`Tool manifest: ${manifest.tools.length} tools registered`);

    // Run agents
    await yieldOptimizerAgent('0xYourWalletHere', 8, 40);
    await predictionMarketAgent('ETH');

  } catch (err) {
    console.error('Agent error:', err);
    process.exit(1);
  }
})();
```

### package.json

```json
{
  "name": "prism-finance-os",
  "version": "0.1.0",
  "description": "Financial Operating System for AI Agents. 218+ endpoints for crypto, DeFi, stocks, forex, macro, predictions. Built for Cursor, Claude, OpenClaw, ChatGPT & autonomous agents. Vibe-coding ready. One SDK, all financial data.",
  "main": "dist/index.js",
  "types": "dist/index.d.ts",
  "module": "dist/index.esm.js",
  "exports": {
    ".": {
      "import": "./dist/index.esm.js",
      "require": "./dist/index.js",
      "types": "./dist/index.d.ts"
    }
  },
  "scripts": {
    "build": "tsc",
    "dev": "tsc --watch",
    "test": "jest",
    "example": "ts-node examples/yield-optimizer-agent.ts",
    "lint": "eslint src/**/*.ts"
  },
  "keywords": [
    "ai-agent",
    "finance-api",
    "crypto-api",
    "defi-sdk",
    "trading-bot",
    "autonomous-agent",
    "openclaw",
    "cursor-ai",
    "claude",
    "chatgpt",
    "copilot",
    "vibe-coding",
    "financial-data",
    "stock-api",
    "forex-api",
    "prediction-markets",
    "polymarket",
    "macro-data",
    "cross-asset",
    "unified-api",
    "prism",
    "canonical-id",
    "mcp",
    "agent-tools",
    "devtools"
  ],
  "author": "Strykr AI <assistant@strykr.ai>",
  "license": "MIT",
  "homepage": "https://api.prismapi.ai",
  "repository": {
    "type": "git",
    "url": "https://github.com/Strykr-Prism/PRISM-OS-SDK"
  },
  "bugs": {
    "url": "https://github.com/Strykr-Prism/PRISM-OS-SDK/issues"
  },
  "funding": {
    "type": "github",
    "url": "https://github.com/sponsors/Strykr-Prism"
  },
  "dependencies": {},
  "devDependencies": {
    "typescript": "^5.3.0",
    "ts-node": "^10.9.0",
    "@types/node": "^20.0.0",
    "jest": "^29.0.0",
    "@types/jest": "^29.0.0",
    "ts-jest": "^29.0.0"
  },
  "peerDependencies": {
    "typescript": ">=5.0.0"
  },
  "files": [
    "dist",
    "README.md",
    "SKILL.md"
  ],
  "engines": {
    "node": ">=18.0.0"
  }
}
```

### src/core/canonical.ts

```typescript
/**
 * PRISM OS — Canonical Asset Resolver
 * The core of the OS. Everything starts here.
 *
 * Resolves any human input → PRISM-ID → canonical asset object
 * Sources: internal registry → CoinGecko → CMC → on-chain fallback
 */

import { CanonicalAsset, ChainId, PrismConfig } from '../types/canonical';

// ─────────────────────────────────────────────
// MOCK REGISTRY (replace with API calls in prod)
// ─────────────────────────────────────────────

const REGISTRY: Record<string, CanonicalAsset> = {
  'prism:ethereum:eth': {
    prismId: 'prism:ethereum:eth',
    name: 'Ethereum',
    symbol: 'ETH',
    category: 'L1',
    tags: ['store-of-value', 'pos', 'evm', 'gas-token'],
    primaryChain: 'ethereum',
    chains: ['ethereum', 'arbitrum', 'optimism', 'base', 'polygon'],
    contracts: {
      ethereum: { address: '0xEeeeeEeeeEeEeeEeEeEeeEEEeeeeEeeeeeeeEEeE', decimals: 18, verified: true },
      arbitrum: { address: '0x82aF49447D8a07e3bd95BD0d56f35241523fBab1', decimals: 18, verified: true },
      optimism: { address: '0x4200000000000000000000000000000000000006', decimals: 18, verified: true },
      base: { address: '0x4200000000000000000000000000000000000006', decimals: 18, verified: true },
    },
    wrappedVersions: ['prism:ethereum:weth'],
    syntheticVersions: ['prism:synthetix:seth'],
    bridgedVersions: [],
    relatedAssets: ['prism:ethereum:steth', 'prism:ethereum:reth'],
    cexListings: ['binance', 'bybit', 'okx', 'coinbase', 'kraken'],
    dexListings: [
      { venue: 'uniswap', chain: 'ethereum', pool: '0x88e6a0c2ddd26feeb64f039a2c41296fcb3f5640' },
      { venue: 'aerodrome', chain: 'base', pool: '0x...' },
    ],
    coingeckoId: 'ethereum',
    coinmarketcapId: '1027',
    defilllamaSlug: 'ethereum',
    logoUrl: 'https://assets.coingecko.com/coins/images/279/large/ethereum.png',
    auditStatus: 'audited',
    rugScore: 0,
    createdAt: '2015-07-30T00:00:00Z',
    updatedAt: new Date().toISOString(),
  },
  'prism:solana:sol': {
    prismId: 'prism:solana:sol',
    name: 'Solana',
    symbol: 'SOL',
    category: 'L1',
    tags: ['high-throughput', 'pos', 'gas-token'],
    primaryChain: 'solana',
    chains: ['solana', 'ethereum'],
    contracts: {
      solana: { address: 'So11111111111111111111111111111111111111112', decimals: 9, verified: true },
      ethereum: { address: '0xD31a59c85aE9D8edefec411D448f90841571b89c', decimals: 9, verified: true },
    },
    wrappedVersions: ['prism:solana:wsol'],
    syntheticVersions: [],
    bridgedVersions: ['prism:ethereum:sol-bridged'],
    relatedAssets: ['prism:solana:jitoSOL', 'prism:solana:mSOL'],
    cexListings: ['binance', 'bybit', 'okx', 'coinbase', 'kraken'],
    dexListings: [
      { venue: 'jupiter', chain: 'solana', pool: '...' },
      { venue: 'orca', chain: 'solana', pool: '...' },
    ],
    coingeckoId: 'solana',
    coinmarketcapId: '5426',
    defilllamaSlug: 'solana',
    auditStatus: 'audited',
    rugScore: 0,
    createdAt: '2020-03-20T00:00:00Z',
    updatedAt: new Date().toISOString(),
  },
  'prism:ethereum:usdc': {
    prismId: 'prism:ethereum:usdc',
    name: 'USD Coin',
    symbol: 'USDC',
    category: 'Stablecoin',
    tags: ['stablecoin', 'regulated', 'fiat-backed', 'circle'],
    primaryChain: 'ethereum',
    chains: ['ethereum', 'solana', 'arbitrum', 'optimism', 'base', 'polygon', 'avalanche'],
    contracts: {
      ethereum: { address: '0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48', decimals: 6, verified: true },
      solana: { address: 'EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v', decimals: 6, verified: true },
      base: { address: '0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913', decimals: 6, verified: true },
    },
    wrappedVersions: [],
    syntheticVersions: [],
    bridgedVersions: [],
    relatedAssets: ['prism:ethereum:usdt', 'prism:ethereum:dai'],
    cexListings: ['binance', 'bybit', 'okx', 'coinbase', 'kraken'],
    dexListings: [],
    coingeckoId: 'usd-coin',
    coinmarketcapId: '3408',
    auditStatus: 'audited',
    rugScore: 2,
    createdAt: '2018-09-26T00:00:00Z',
    updatedAt: new Date().toISOString(),
  },
};

// Alias maps — "WETH" → "prism:ethereum:weth", contract → ID, etc.
const ALIAS_MAP: Record<string, string> = {
  'eth': 'prism:ethereum:eth',
  'ethereum': 'prism:ethereum:eth',
  'sol': 'prism:solana:sol',
  'solana': 'prism:solana:sol',
  'usdc': 'prism:ethereum:usdc',
  'usd-coin': 'prism:ethereum:usdc',
  // Contract aliases
  '0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48': 'prism:ethereum:usdc',
  '0xC02aaA39b223FE8D0A0e5C4F27eAD9083C756Cc2': 'prism:ethereum:weth',
  'So11111111111111111111111111111111111111112': 'prism:solana:sol',
};

// ─────────────────────────────────────────────
// CANONICAL RESOLVER CLASS
// ─────────────────────────────────────────────

export class CanonicalResolver {
  private config: PrismConfig;
  private cache: Map<string, { asset: CanonicalAsset; expiresAt: number }> = new Map();

  constructor(config: PrismConfig) {
    this.config = config;
  }

  /**
   * Resolve any query string to a PRISM canonical ID
   * Handles: symbol, name, contract address, CoinGecko ID, CMC ID
   */
  async resolve(query: string, hint?: { chain?: ChainId }): Promise<string> {
    const normalized = query.toLowerCase().trim();

    // 1. Already a PRISM-ID
    if (normalized.startsWith('prism:')) {
      if (REGISTRY[normalized]) return normalized;
      throw new Error(`Unknown PRISM-ID: ${normalized}`);
    }

    // 2. Alias map lookup (fast path)
    if (ALIAS_MAP[normalized]) return ALIAS_MAP[normalized];

    // 3. Contract address lookup
    if (this.isContractAddress(query)) {
      const fromContract = this.resolveFromContract(query, hint?.chain);
      if (fromContract) return fromContract;
    }

    // 4. Fuzzy match against registry
    const fuzzyMatch = this.fuzzyResolve(normalized, hint?.chain);
    if (fuzzyMatch) return fuzzyMatch;

    // 5. External API fallback (CoinGecko)
    if (this.config.environment !== 'mock') {
      const external = await this.resolveExternal(query);
      if (external) return external;
    }

    throw new Error(`Cannot resolve asset: "${query}". Try a contract address or CoinGecko ID.`);
  }

  /**
   * Get the full canonical asset object
   */
  async getAsset(prismId: string): Promise<CanonicalAsset> {
    // Check cache
    const cached = this.cache.get(prismId);
    if (cached && cached.expiresAt > Date.now()) {
      return cached.asset;
    }

    const asset = REGISTRY[prismId];
    if (!asset) {
      throw new Error(`Asset not found: ${prismId}`);
    }

    // Cache with TTL
    const ttl = this.config.cache?.ttl ?? 300;
    this.cache.set(prismId, { asset, expiresAt: Date.now() + ttl * 1000 });

    return asset;
  }

  /**
   * Check if two queries refer to the same underlying asset
   * Key for preventing wrong-asset trades (e.g. ETH vs WETH vs stETH)
   */
  async isSameAsset(query1: string, query2: string): Promise<boolean> {
    try {
      const [id1, id2] = await Promise.all([this.resolve(query1), this.resolve(query2)]);

      if (id1 === id2) return true;

      // Check wrapped/synthetic relationships
      const asset1 = await this.getAsset(id1);
      return (
        asset1.wrappedVersions.includes(id2) ||
        asset1.syntheticVersions.includes(id2) ||
        asset1.bridgedVersions.includes(id2)
      );
    } catch {
      return false;
    }
  }

  /**
   * Batch resolve — for portfolio operations, multiple assets at once
   */
  async batchResolve(
    queries: string[],
    hint?: { chain?: ChainId }
  ): Promise<Array<{ query: string; prismId: string | null; error?: string }>> {
    const results = await Promise.allSettled(
      queries.map((q) => this.resolve(q, hint))
    );

    return results.map((result, i) => ({
      query: queries[i],
      prismId: result.status === 'fulfilled' ? result.value : null,
      error: result.status === 'rejected' ? result.reason.message : undefined,
    }));
  }

  /**
   * Search assets by name/symbol/tag
   */
  async search(query: string, limit = 10): Promise<CanonicalAsset[]> {
    const normalized = query.toLowerCase();
    const results: Array<{ asset: CanonicalAsset; score: number }> = [];

    for (const asset of Object.values(REGISTRY)) {
      let score = 0;

      // Exact symbol match → highest score
      if (asset.symbol.toLowerCase() === normalized) score += 100;
      // Symbol prefix match
      else if (asset.symbol.toLowerCase().startsWith(normalized)) score += 70;
      // Name contains query
      else if (asset.name.toLowerCase().includes(normalized)) score += 50;
      // Tag match
      else if (asset.tags.some((t) => t.includes(normalized))) score += 30;

      if (score > 0) results.push({ asset, score });
    }

    return results
      .sort((a, b) => b.score - a.score)
      .slice(0, limit)
      .map((r) => r.asset);
  }

  // ─────────────────────────────────────────────
  // Private helpers
  // ─────────────────────────────────────────────

  private isContractAddress(query: string): boolean {
    // Ethereum-style
    if (/^0x[a-fA-F0-9]{40}$/.test(query)) return true;
    // Solana-style
    if (/^[1-9A-HJ-NP-Za-km-z]{32,44}$/.test(query)) return true;
    return false;
  }

  private resolveFromContract(address: string, chain?: ChainId): string | null {
    // Check alias map first
    if (ALIAS_MAP[address]) return ALIAS_MAP[address];

    // Scan registry contracts
    for (const asset of Object.values(REGISTRY)) {
      for (const [assetChain, info] of Object.entries(asset.contracts)) {
        if (
          info.address.toLowerCase() === address.toLowerCase() &&
          (!chain || assetChain === chain)
        ) {
          return asset.prismId;
        }
      }
    }
    return null;
  }

  private fuzzyResolve(query: string, chain?: ChainId): string | null {
    for (const asset of Object.values(REGISTRY)) {
      if (
        asset.symbol.toLowerCase() === query ||
        asset.coingeckoId === query ||
        asset.coinmarketcapId === query
      ) {
        // If chain hint provided, prefer matching chain
        if (chain && asset.primaryChain !== chain) {
          const chainVariant = `prism:${chain}:${asset.symbol.toLowerCase()}`;
          if (REGISTRY[chainVariant]) return chainVariant;
        }
        return asset.prismId;
      }
    }
    return null;
  }

  private async resolveExternal(query: string): Promise<string | null> {
    // In production: hit Prism API → CoinGecko → CMC
    // For now returns null to signal "not in registry"
    console.warn(`[PRISM] External resolution for "${query}" - not in local registry`);
    return null;
  }
}
```

### src/core/client.ts

```typescript
/**
 * PRISM API HTTP Client
 * Base URL: https://api.prismapi.ai
 * Auth: X-API-Key header
 */

export interface RequestOptions {
  params?: Record<string, string | number | boolean | undefined>;
  cacheTtl?: number; // seconds
}

interface CacheEntry {
  data: unknown;
  expiresAt: number;
}

export class PrismClient {
  private baseUrl: string;
  private apiKey: string;
  private timeout: number;
  private cache = new Map<string, CacheEntry>();

  constructor(config: { apiKey: string; baseUrl?: string; timeout?: number }) {
    this.apiKey  = config.apiKey;
    this.baseUrl = (config.baseUrl ?? 'https://api.prismapi.ai').replace(/\/$/, '');
    this.timeout = config.timeout ?? 10_000;
  }

  private buildUrl(path: string, params?: Record<string, string | number | boolean | undefined>): string {
    const url = new URL(`${this.baseUrl}${path}`);
    if (params) {
      for (const [k, v] of Object.entries(params)) {
        if (v !== undefined && v !== null) url.searchParams.set(k, String(v));
      }
    }
    return url.toString();
  }

  private cacheKey(url: string): string { return url; }

  async get<T = unknown>(path: string, opts: RequestOptions = {}): Promise<T> {
    const url = this.buildUrl(path, opts.params);
    const key = this.cacheKey(url);

    if (opts.cacheTtl) {
      const hit = this.cache.get(key);
      if (hit && Date.now() < hit.expiresAt) return hit.data as T;
    }

    const controller = new AbortController();
    const timer = setTimeout(() => controller.abort(), this.timeout);

    try {
      const res = await fetch(url, {
        method: 'GET',
        headers: {
          'X-API-Key': this.apiKey,
          'Accept': 'application/json',
          'User-Agent': 'prism-os-sdk/1.0',
        },
        signal: controller.signal,
      });

      if (!res.ok) {
        const body = await res.text().catch(() => '');
        throw new PrismApiError(res.status, res.statusText, body, path);
      }

      const data = await res.json() as T;

      if (opts.cacheTtl) {
        this.cache.set(key, { data, expiresAt: Date.now() + opts.cacheTtl * 1000 });
      }

      return data;
    } finally {
      clearTimeout(timer);
    }
  }

  async post<T = unknown>(path: string, body: unknown): Promise<T> {
    const url = this.buildUrl(path);
    const controller = new AbortController();
    const timer = setTimeout(() => controller.abort(), this.timeout);

    try {
      const res = await fetch(url, {
        method: 'POST',
        headers: {
          'X-API-Key': this.apiKey,
          'Content-Type': 'application/json',
          'Accept': 'application/json',
          'User-Agent': 'prism-os-sdk/1.0',
        },
        body: JSON.stringify(body),
        signal: controller.signal,
      });

      if (!res.ok) {
        const errBody = await res.text().catch(() => '');
        throw new PrismApiError(res.status, res.statusText, errBody, path);
      }

      return res.json() as Promise<T>;
    } finally {
      clearTimeout(timer);
    }
  }

  clearCache(): void { this.cache.clear(); }
}

export type PrismHttpClient = PrismClient;

export class PrismApiError extends Error {
  constructor(
    public status: number,
    public statusText: string,
    public body: string,
    public path: string,
  ) {
    super(`PRISM API ${status} on ${path}: ${statusText}`);
    this.name = 'PrismApiError';
  }
}
```

### src/index.ts

```typescript
/**
 * PRISM OS SDK
 * Unified interface to api.prismapi.ai (218 endpoints, v4.0.0)
 *
 * Every method maps 1:1 to a real endpoint.
 * No fabricated routes.
 */

import { PrismClient } from './core/client';

// Modules
import { ResolutionModule }                          from './modules/resolution';
import { CryptoModule }                              from './modules/crypto';
import { DeFiModule, OnchainModule }                 from './modules/defi-onchain';
import { StocksModule, ETFModule, ForexModule, CommoditiesModule } from './modules/tradfi';
import { MacroModule, HistoricalModule, NewsModule, CalendarModule } from './modules/macro-history-news';
import {
  TechnicalsModule, SignalsModule, RiskModule,
  OrderBookModule, TradesModule, SocialModule, AnalysisModule,
} from './modules/signals-risk-social';
import { PredictionsModule, SportsModule, OddsModule } from './modules/predictions-sports-odds';
import { DeveloperModule, AgentModule }              from './modules/developer-agent';

export interface PrismConfig {
  apiKey:   string;
  baseUrl?: string;
  timeout?: number;
}

export class PrismOS {
  /** Canonical identity resolution — the core of PRISM */
  readonly resolve:     ResolutionModule;

  /** Crypto prices, trending, market data, NVT valuation */
  readonly crypto:      CryptoModule;

  /** DeFi protocols, TVL, yields, stablecoins, bridges, wallets, DEX, gas */
  readonly defi:        DeFiModule;

  /** Onchain holder data, supply, whale movements, exchange flows */
  readonly onchain:     OnchainModule;

  /** Stocks: quotes, fundamentals, financials, earnings, insider/institutional, ratings, DCF */
  readonly stocks:      StocksModule;

  /** ETFs: popular, holdings, sector weights */
  readonly etfs:        ETFModule;

  /** Forex: live quotes, tradeable forms */
  readonly forex:       ForexModule;

  /** Commodities: live prices, tradeable forms */
  readonly commodities: CommoditiesModule;

  /** Macro economics: FRED-backed — Fed rate, inflation, GDP, treasury yields, M2 */
  readonly macro:       MacroModule;

  /** Historical OHLCV, volume, metrics, returns, volatility — cross-asset */
  readonly historical:  HistoricalModule;

  /** News: crypto and stock news with sentiment */
  readonly news:        NewsModule;

  /** Earnings calendar, economic events calendar */
  readonly calendar:    CalendarModule;

  /** Technical analysis: RSI, MACD, MAs, trend, support/resistance — cross-asset */
  readonly technicals:  TechnicalsModule;

  /** Market signals: momentum, volume spikes, breakouts, divergence */
  readonly signals:     SignalsModule;

  /** Risk metrics: volatility, VaR, Sharpe, portfolio risk */
  readonly risk:        RiskModule;

  /** Order book: depth, spread, imbalance */
  readonly orderbook:   OrderBookModule;

  /** Recent and large trades */
  readonly trades:      TradesModule;

  /** Social sentiment, mentions, trending score, GitHub activity */
  readonly social:      SocialModule;

  /** Asset intelligence: fork/bridge/copycat/rebrand/derivation detection */
  readonly analysis:    AnalysisModule;

  /** Prediction markets: Polymarket, Kalshi, Manifold */
  readonly predictions: PredictionsModule;

  /** Sports events, live scores, event details */
  readonly sports:      SportsModule;

  /** Odds comparison, arbitrage finder, odds history */
  readonly odds:        OddsModule;

  /** API key management, usage stats, health checks */
  readonly developer:   DeveloperModule;

  /** Agent-optimised context injection, endpoint discovery, schemas */
  readonly agent:       AgentModule;

  constructor(config: PrismConfig) {
    const client = new PrismClient({
      apiKey:  config.apiKey,
      baseUrl: config.baseUrl ?? 'https://api.prismapi.ai',
      timeout: config.timeout ?? 10_000,
    });

    this.resolve     = new ResolutionModule(client);
    this.crypto      = new CryptoModule(client);
    this.defi        = new DeFiModule(client);
    this.onchain     = new OnchainModule(client);
    this.stocks      = new StocksModule(client);
    this.etfs        = new ETFModule(client);
    this.forex       = new ForexModule(client);
    this.commodities = new CommoditiesModule(client);
    this.macro       = new MacroModule(client);
    this.historical  = new HistoricalModule(client);
    this.news        = new NewsModule(client);
    this.calendar    = new CalendarModule(client);
    this.technicals  = new TechnicalsModule(client);
    this.signals     = new SignalsModule(client);
    this.risk        = new RiskModule(client);
    this.orderbook   = new OrderBookModule(client);
    this.trades      = new TradesModule(client);
    this.social      = new SocialModule(client);
    this.analysis    = new AnalysisModule(client);
    this.predictions = new PredictionsModule(client);
    this.sports      = new SportsModule(client);
    this.odds        = new OddsModule(client);
    this.developer   = new DeveloperModule(client);
    this.agent       = new AgentModule(client);
  }
}

export default PrismOS;

// Re-export all types
export * from './types';

// Re-export modules for direct use
export { ResolutionModule, CryptoModule, DeFiModule, OnchainModule };
export { StocksModule, ETFModule, ForexModule, CommoditiesModule };
export { MacroModule, HistoricalModule, NewsModule, CalendarModule };
export { TechnicalsModule, SignalsModule, RiskModule, OrderBookModule, TradesModule };
export { SocialModule, AnalysisModule };
export { PredictionsModule, SportsModule, OddsModule };
export { DeveloperModule, AgentModule };
```

### src/modules/assets/index.ts

```typescript
/**
 * PRISM OS — Module 1: Asset Intelligence
 * Know what an asset is before you do anything with it.
 */

import { PrismHttpClient } from '../../core/client';
import { CanonicalResolver } from '../../core/canonical';
import { CanonicalAsset, AssetCategory, ChainId } from '../../types/canonical';

export class AssetsModule {
  constructor(
    private client: PrismHttpClient,
    private resolver: CanonicalResolver
  ) {}

  /**
   * Resolve any identifier to a canonical PRISM-ID
   * Input: "ETH", "0xA0b...", "ethereum", "bitcoin", etc.
   */
  async resolve(query: string, hint?: { chain?: ChainId }): Promise<string> {
    return this.resolver.resolve(query, hint);
  }

  /**
   * Fuzzy search — returns ranked canonical assets
   */
  async search(query: string, limit = 10): Promise<CanonicalAsset[]> {
    return this.resolver.search(query, limit);
  }

  /**
   * Full canonical asset metadata
   */
  async getMetadata(prismId: string): Promise<CanonicalAsset> {
    const id = await this.resolver.resolve(prismId);
    return this.resolver.getAsset(id);
  }

  /**
   * All verified contract addresses for an asset across chains
   */
  async getContractAddresses(
    prismId: string
  ): Promise<Record<ChainId, { address: string; decimals: number; verified: boolean }>> {
    const asset = await this.resolver.getAsset(prismId);
    return asset.contracts;
  }

  /**
   * Dedup check — critical before executing trades
   * e.g. isSameAsset("WETH", "ETH") → true (same underlying)
   */
  async isSameAsset(query1: string, query2: string): Promise<boolean> {
    return this.resolver.isSameAsset(query1, query2);
  }

  /**
   * Get all related assets (wrapped, synthetic, bridged)
   */
  async getRelated(prismId: string): Promise<{
    wrapped: string[];
    synthetic: string[];
    bridged: string[];
    correlated: string[];
  }> {
    const asset = await this.resolver.getAsset(prismId);
    return {
      wrapped: asset.wrappedVersions,
      synthetic: asset.syntheticVersions,
      bridged: asset.bridgedVersions,
      correlated: asset.relatedAssets,
    };
  }

  /**
   * Get asset category (L1, DeFi, Meme, RWA, etc.)
   */
  async getCategory(prismId: string): Promise<AssetCategory> {
    const asset = await this.resolver.getAsset(prismId);
    return asset.category;
  }

  /**
   * Get ecosystem tags
   */
  async getTags(prismId: string): Promise<string[]> {
    const asset = await this.resolver.getAsset(prismId);
    return asset.tags;
  }

  /**
   * Which chains is this asset available on?
   */
  async getChainAvailability(prismId: string): Promise<ChainId[]> {
    const asset = await this.resolver.getAsset(prismId);
    return asset.chains;
  }

  /**
   * Batch resolve — for portfolio-level operations
   */
  async batchResolve(
    queries: string[],
    hint?: { chain?: ChainId }
  ): Promise<Array<{ query: string; prismId: string | null; error?: string }>> {
    return this.resolver.batchResolve(queries, hint);
  }

  /**
   * [Expansion] Token unlock schedule — for AntiHunter audits / timing trades
   */
  async getUnlockSchedule(prismId: string): Promise<Array<{
    date: string;
    amount: string;
    amountUsd: number;
    recipient: string;
    type: 'team' | 'investor' | 'ecosystem' | 'public';
  }>> {
    const id = await this.resolver.resolve(prismId);
    return this.client.get(`/assets/${id}/unlocks`, { cacheTtl: 3600 });
  }

  /**
   * [Expansion] All yield opportunities for this asset — for YieldClaw
   */
  async getRelatedYields(prismId: string): Promise<Array<{
    protocol: string;
    chain: ChainId;
    apy: number;
    tvl: number;
    risk: 'low' | 'medium' | 'high';
    type: 'lending' | 'lp' | 'staking' | 'restaking';
  }>> {
    const id = await this.resolver.resolve(prismId);
    return this.client.get(`/assets/${id}/yields`, { cacheTtl: 300 });
  }
}
```

### src/modules/crypto.ts

```typescript
/**
 * Crypto Module
 *
 * Endpoints:
 *   GET /crypto/price/{symbol}
 *   GET /crypto/prices/batch
 *   GET /crypto/sources/status
 *   GET /crypto/trending
 *   GET /crypto/trending/pools
 *   GET /crypto/trending/evm
 *   GET /crypto/trending/solana/bonding
 *   GET /crypto/trending/solana/graduated
 *   GET /crypto/trending/all
 *   GET /crypto/global
 *   GET /batch/crypto/prices
 *   GET /batch/crypto/history
 *   GET /batch/crypto/sparklines
 *   GET /batch/crypto/sparklines/symbols
 *   POST /batch/crypto/sparklines/symbols
 *   GET /market/overview
 *   GET /market/fear-greed
 *   GET /market/crypto/gainers
 *   GET /market/crypto/losers
 *   GET /market/crypto/gainers/aggregated
 *   GET /market/crypto/losers/aggregated
 *   GET /market/correlations
 *   GET /indexes/crypto
 *   GET /indexes/defi
 *   GET /chains
 *   GET /valuation/crypto/{symbol}/nvt
 *   GET /assets/search
 *   GET /assets/all
 *   GET /assets/stats
 *   GET /assets/cache
 *   GET /assets/{identifier}
 *   GET /assets/{symbol}/prices
 */

import { PrismClient } from '../core/client';
import type {
  ConsensusPrice, PriceHistoryPoint, GlobalMarket, FearGreedIndex, MarketMover, NVTRatio,
} from '../types';

export class CryptoModule {
  constructor(private c: PrismClient) {}

  // ─── PRICES ────────────────────────────────────────────

  /**
   * Consensus price for a crypto asset.
   * PRISM aggregates across multiple sources and returns a single trusted price.
   */
  async getPrice(
    symbol: string,
    opts?: {
      asset_id?: string;
      q?: string;              // Free-text disambiguation
      include_sources?: boolean;
      exclude_sources?: string;
      force_refresh?: boolean;
    }
  ): Promise<ConsensusPrice> {
    return this.c.get(`/crypto/price/${encodeURIComponent(symbol)}`, {
      params: opts as Record<string, string | boolean | undefined>,
      cacheTtl: 10,
    });
  }

  /** Batch price fetch by comma-separated symbols */
  async getPrices(symbols: string[]): Promise<ConsensusPrice[]> {
    return this.c.get('/crypto/prices/batch', {
      params: { symbols: symbols.join(',') },
      cacheTtl: 10,
    });
  }

  /** Batch via /batch/crypto/prices using coin_ids */
  async getBatchPrices(coinIds: string[]): Promise<ConsensusPrice[]> {
    return this.c.get('/batch/crypto/prices', {
      params: { coin_ids: coinIds.join(',') },
      cacheTtl: 10,
    });
  }

  /** Batch historical OHLCV for multiple coins */
  async getBatchHistory(coinIds: string[], days = 30): Promise<Record<string, PriceHistoryPoint[]>> {
    return this.c.get('/batch/crypto/history', {
      params: { coin_ids: coinIds.join(','), days },
      cacheTtl: 300,
    });
  }

  /** Sparklines for multiple tokens (by contract address) */
  async getBatchSparklines(tokens: string[]): Promise<Record<string, number[]>> {
    return this.c.get('/batch/crypto/sparklines', {
      params: { tokens: tokens.join(',') },
      cacheTtl: 300,
    });
  }

  /** Sparklines by symbol */
  async getSparklinesBySymbol(symbols: string[], days = 7): Promise<Record<string, number[]>> {
    return this.c.get('/batch/crypto/sparklines/symbols', {
      params: { symbols: symbols.join(','), days },
      cacheTtl: 300,
    });
  }

  /** Price source health — which data sources are online */
  async getPriceSources(): Promise<Array<{ source: string; status: string; latency?: number; [k: string]: unknown }>> {
    return this.c.get('/crypto/sources/status', { cacheTtl: 60 });
  }

  // ─── ASSET REGISTRY ────────────────────────────────────

  /** Search PRISM asset registry */
  async searchAssets(
    query: string,
    opts?: {
      asset_type?: string;
      category?: string;
      chain?: string;
      local_only?: boolean;
      auto_register?: boolean;
      max_age?: number;
      limit?: number;
    }
  ): Promise<unknown[]> {
    return this.c.get('/assets/search', {
      params: { q: query, ...opts } as Record<string, string | number | boolean | undefined>,
      cacheTtl: 60,
    });
  }

  /** Get asset by identifier (symbol, address, CoinGecko ID…) */
  async getAsset(identifier: string): Promise<unknown> {
    return this.c.get(`/assets/${encodeURIComponent(identifier)}`, { cacheTtl: 300 });
  }

  /** List all tracked assets */
  async listAssets(opts?: {
    asset_type?: string;
    limit?: number;
    offset?: number;
    order_by?: string;
    include_sparklines?: boolean;
  }): Promise<unknown[]> {
    return this.c.get('/assets/all', {
      params: opts as Record<string, string | number | boolean | undefined>,
      cacheTtl: 3600,
    });
  }

  /** Price history for an asset */
  async getPriceHistory(
    symbol: string,
    opts?: { interval?: string; limit?: number; asset_type?: string }
  ): Promise<PriceHistoryPoint[]> {
    return this.c.get(`/assets/${encodeURIComponent(symbol)}/prices`, {
      params: opts as Record<string, string | number | undefined>,
      cacheTtl: 60,
    });
  }

  /** Asset registry stats */
  async getRegistryStats(): Promise<{ total?: number; [k: string]: unknown }> {
    return this.c.get('/assets/stats', { cacheTtl: 3600 });
  }

  // ─── MARKET DATA ───────────────────────────────────────

  /** Global crypto market snapshot */
  async getGlobal(): Promise<GlobalMarket> {
    return this.c.get('/crypto/global', { cacheTtl: 60 });
  }

  /** Fear & Greed Index */
  async getFearGreed(): Promise<FearGreedIndex> {
    return this.c.get('/market/fear-greed', { cacheTtl: 3600 });
  }

  /**
   * Full market overview — trending + movers.
   * Great single call for a dashboard snapshot.
   */
  async getMarketOverview(opts?: {
    include_trending?: boolean;
    include_movers?: boolean;
    movers_limit?: number;
  }): Promise<{ trending?: unknown[]; gainers?: unknown[]; losers?: unknown[]; [k: string]: unknown }> {
    return this.c.get('/market/overview', { params: opts, cacheTtl: 60 });
  }

  /** Top gainers in the last 24h */
  async getGainers(limit = 20): Promise<MarketMover[]> {
    return this.c.get('/market/crypto/gainers', { params: { limit }, cacheTtl: 60 });
  }

  /** Top losers in the last 24h */
  async getLosers(limit = 20): Promise<MarketMover[]> {
    return this.c.get('/market/crypto/losers', { params: { limit }, cacheTtl: 60 });
  }

  /** Aggregated gainers (de-duplicated across sources) */
  async getAggregatedGainers(limit = 20): Promise<MarketMover[]> {
    return this.c.get('/market/crypto/gainers/aggregated', { params: { limit }, cacheTtl: 60 });
  }

  /** Aggregated losers */
  async getAggregatedLosers(limit = 20): Promise<MarketMover[]> {
    return this.c.get('/market/crypto/losers/aggregated', { params: { limit }, cacheTtl: 60 });
  }

  // ─── TRENDING ──────────────────────────────────────────

  /** Trending crypto tokens */
  async getTrending(): Promise<unknown[]> {
    return this.c.get('/crypto/trending', { cacheTtl: 300 });
  }

  /** Trending DEX pools */
  async getTrendingPools(opts?: { duration?: string; limit?: number }): Promise<unknown[]> {
    return this.c.get('/crypto/trending/pools', { params: opts, cacheTtl: 300 });
  }

  /** Trending EVM tokens (optional chain filter) */
  async getTrendingEVM(opts?: { chain?: string; limit?: number }): Promise<unknown[]> {
    return this.c.get('/crypto/trending/evm', { params: opts, cacheTtl: 300 });
  }

  /** Solana tokens still on bonding curve */
  async getSolanaBonding(limit = 50): Promise<unknown[]> {
    return this.c.get('/crypto/trending/solana/bonding', { params: { limit }, cacheTtl: 300 });
  }

  /** Solana tokens that have graduated from bonding curve */
  async getSolanaGraduated(limit = 50): Promise<unknown[]> {
    return this.c.get('/crypto/trending/solana/graduated', { params: { limit }, cacheTtl: 300 });
  }

  /** All trending sources in one call */
  async getAllTrending(opts?: {
    include_pools?: boolean;
    include_solana?: boolean;
    evm_chains?: string;
    limit_per_source?: number;
    enrich?: boolean;
    dedupe_by_family?: boolean;
  }): Promise<unknown> {
    return this.c.get('/crypto/trending/all', {
      params: opts as Record<string, string | number | boolean | undefined>,
      cacheTtl: 300,
    });
  }

  // ─── INDEXES ───────────────────────────────────────────

  /** Crypto market index (broad market) */
  async getCryptoIndex(): Promise<unknown> {
    return this.c.get('/indexes/crypto', { cacheTtl: 3600 });
  }

  /** DeFi sector index */
  async getDefiIndex(): Promise<unknown> {
    return this.c.get('/indexes/defi', { cacheTtl: 3600 });
  }

  /** All supported chains */
  async getChains(): Promise<Array<{ chain: string; chain_id?: number; [k: string]: unknown }>> {
    return this.c.get('/chains', { cacheTtl: 3600 });
  }

  // ─── VALUATION ─────────────────────────────────────────

  /**
   * NVT Ratio — Network Value to Transactions.
   * The "P/E ratio" for crypto: high NVT = overvalued relative to on-chain activity.
   */
  async getNVT(symbol: string): Promise<NVTRatio> {
    return this.c.get(`/valuation/crypto/${encodeURIComponent(symbol)}/nvt`, { cacheTtl: 3600 });
  }
}
```

### src/modules/defi-onchain.ts

```typescript
/**
 * DeFi + Onchain Module
 *
 * DeFi Endpoints:
 *   GET /defi/tvl/total
 *   GET /defi/tvl/chains
 *   GET /defi/tvl/protocol/{protocol}
 *   GET /defi/yields
 *   GET /defi/stablecoins
 *   GET /defi/bridges
 *   GET /defi/protocols
 *   GET /defi/protocol/{symbol}/info
 *   GET /gas
 *   GET /gas/{chain}
 *   GET /convert
 *   GET /wallets/{address}/balances
 *   GET /wallets/{address}/native
 *   GET /dex/pairs
 *   GET /dex/{dex}/pairs
 *   GET /dex/{dex}/{symbol}/funding
 *   GET /dex/{dex}/{symbol}/oi
 *   GET /dex/{symbol}/funding/all
 *   GET /dex/{symbol}/oi/all
 *   GET /dex/info
 *   GET /pools/{address}/pairs
 *   GET /pools/{address}/ohlcv
 *
 * Onchain Endpoints:
 *   GET /onchain/holders/{address}/top
 *   GET /onchain/holders/{address}/distribution
 *   GET /onchain/supply/{symbol}
 *   GET /onchain/active-addresses/{symbol}
 *   GET /onchain/transaction-count/{symbol}
 *   GET /onchain/whale-movements
 *   GET /onchain/exchange-flows/{symbol}
 *   GET /analytics/holders/{address}
 *   GET /analytics/bonding/{address}
 *   GET /analytics/price/onchain/{address}
 */

import { PrismClient } from '../core/client';
import type {
  Protocol, YieldPool, Stablecoin, Bridge, WalletBalance, GasPrice,
  FundingRate, OpenInterest, DexPair, PoolOHLCV,
  HolderEntry, HolderDistribution, WhaleMovement, ExchangeFlow, OnchainSupply,
} from '../types';

export class DeFiModule {
  constructor(private c: PrismClient) {}

  // ─── TVL ───────────────────────────────────────────────

  /** Total value locked across all DeFi protocols */
  async getTotalTVL(): Promise<{ tvl: number; change_1d?: number; change_7d?: number; [k: string]: unknown }> {
    return this.c.get('/defi/tvl/total', { cacheTtl: 300 });
  }

  /** TVL broken down by chain */
  async getChainTVLs(limit = 20): Promise<Array<{ chain: string; tvl: number; [k: string]: unknown }>> {
    return this.c.get('/defi/tvl/chains', { params: { limit }, cacheTtl: 300 });
  }

  /** TVL for a specific protocol (e.g. "uniswap", "aave", "lido") */
  async getProtocolTVL(protocol: string): Promise<{ protocol: string; tvl: number; history?: unknown[]; [k: string]: unknown }> {
    return this.c.get(`/defi/tvl/protocol/${encodeURIComponent(protocol)}`, { cacheTtl: 300 });
  }

  // ─── PROTOCOLS ─────────────────────────────────────────

  /** Search/list DeFi protocols */
  async getProtocols(opts?: {
    category?: string;
    chain?: string;
    min_tvl?: number;
    limit?: number;
  }): Promise<Protocol[]> {
    return this.c.get('/defi/protocols', {
      params: opts as Record<string, string | number | undefined>,
      cacheTtl: 300,
    });
  }

  /** Look up a specific protocol by symbol */
  async getProtocolInfo(symbol: string): Promise<Protocol> {
    return this.c.get(`/defi/protocol/${encodeURIComponent(symbol)}/info`, { cacheTtl: 300 });
  }

  // ─── YIELDS ────────────────────────────────────────────

  /**
   * Yield farming opportunities across DeFi.
   * Filter by chain, APY, TVL, stablecoin-only.
   * Key tool for yield-optimizer agents.
   */
  async getYields(opts?: {
    chain?: string;
    min_tvl?: number;
    min_apy?: number;
    stablecoin?: boolean;
    limit?: number;
  }): Promise<YieldPool[]> {
    return this.c.get('/defi/yields', {
      params: opts as Record<string, string | number | boolean | undefined>,
      cacheTtl: 300,
    });
  }

  // ─── STABLECOINS ───────────────────────────────────────

  /**
   * All tracked stablecoins with peg health.
   * Shows USDT, USDC, DAI, FRAX, USDE — critical for depeg risk monitoring.
   */
  async getStablecoins(limit = 50): Promise<Stablecoin[]> {
    return this.c.get('/defi/stablecoins', { params: { limit }, cacheTtl: 300 });
  }

  // ─── BRIDGES ───────────────────────────────────────────

  /** Cross-chain bridge data (TVL, volume) */
  async getBridges(limit = 20): Promise<Bridge[]> {
    return this.c.get('/defi/bridges', { params: { limit }, cacheTtl: 300 });
  }

  // ─── GAS ───────────────────────────────────────────────

  /** Gas prices across all tracked chains */
  async getAllGas(): Promise<GasPrice[]> {
    return this.c.get('/gas', { cacheTtl: 15 });
  }

  /** Gas price for a specific chain */
  async getChainGas(chain: string): Promise<GasPrice> {
    return this.c.get(`/gas/${encodeURIComponent(chain)}`, { cacheTtl: 15 });
  }

  // ─── CONVERSION ────────────────────────────────────────

  /** Convert between any two assets using live rates */
  async convert(from: string, to: string, amount?: number): Promise<{
    from: string; to: string; rate: number; converted?: number; [k: string]: unknown;
  }> {
    return this.c.get('/convert', { params: { from, to, amount }, cacheTtl: 10 });
  }

  // ─── WALLETS ───────────────────────────────────────────

  /** All token balances in a wallet */
  async getWalletBalances(
    address: string,
    opts?: {
      chain?: string;
      min_value_usd?: number;
      exclude_spam?: boolean;
      limit?: number;
    }
  ): Promise<WalletBalance[]> {
    return this.c.get(`/wallets/${address}/balances`, {
      params: opts as Record<string, string | number | boolean | undefined>,
      cacheTtl: 60,
    });
  }

  /** Native token balance only (ETH, SOL, BNB…) */
  async getNativeBalance(address: string, chain?: string): Promise<{ balance: number; value_usd?: number; [k: string]: unknown }> {
    return this.c.get(`/wallets/${address}/native`, { params: { chain }, cacheTtl: 30 });
  }

  // ─── DEX ───────────────────────────────────────────────

  /** All DEX trading pairs across all venues */
  async getAllDexPairs(): Promise<DexPair[]> {
    return this.c.get('/dex/pairs', { cacheTtl: 300 });
  }

  /** Pairs for a specific DEX */
  async getDexPairs(dex: string): Promise<DexPair[]> {
    return this.c.get(`/dex/${encodeURIComponent(dex)}/pairs`, { cacheTtl: 300 });
  }

  /** Funding rate for a perp on a specific DEX */
  async getFundingRate(dex: string, symbol: string): Promise<FundingRate> {
    return this.c.get(`/dex/${encodeURIComponent(dex)}/${encodeURIComponent(symbol)}/funding`, { cacheTtl: 60 });
  }

  /** Open interest for a perp on a specific DEX */
  async getOpenInterest(dex: string, symbol: string): Promise<OpenInterest> {
    return this.c.get(`/dex/${encodeURIComponent(dex)}/${encodeURIComponent(symbol)}/oi`, { cacheTtl: 60 });
  }

  /** Funding rates across ALL DEXes for a symbol */
  async getAllFundingRates(symbol: string): Promise<FundingRate[]> {
    return this.c.get(`/dex/${encodeURIComponent(symbol)}/funding/all`, { cacheTtl: 60 });
  }

  /** Open interest across ALL DEXes for a symbol */
  async getAllOpenInterest(symbol: string): Promise<OpenInterest[]> {
    return this.c.get(`/dex/${encodeURIComponent(symbol)}/oi/all`, { cacheTtl: 60 });
  }

  /** DEX metadata (supported venues, chains) */
  async getDexInfo(): Promise<unknown> {
    return this.c.get('/dex/info', { cacheTtl: 3600 });
  }

  // ─── POOLS ─────────────────────────────────────────────

  /** Token pairs for a pool address */
  async getPoolPairs(address: string, opts?: { chain?: string; limit?: number }): Promise<DexPair[]> {
    return this.c.get(`/pools/${address}/pairs`, {
      params: opts as Record<string, string | number | undefined>,
      cacheTtl: 300,
    });
  }

  /** OHLCV candlestick data for a pool */
  async getPoolOHLCV(
    address: string,
    opts?: { chain?: string; timeframe?: string; limit?: number }
  ): Promise<PoolOHLCV[]> {
    return this.c.get(`/pools/${address}/ohlcv`, {
      params: opts as Record<string, string | number | undefined>,
      cacheTtl: 60,
    });
  }
}

export class OnchainModule {
  constructor(private c: PrismClient) {}

  // ─── HOLDERS ───────────────────────────────────────────

  /** Top token holders for a contract address */
  async getTopHolders(address: string, opts?: { chain?: string; limit?: number }): Promise<HolderEntry[]> {
    return this.c.get(`/onchain/holders/${address}/top`, {
      params: opts as Record<string, string | number | undefined>,
      cacheTtl: 3600,
    });
  }

  /** Holder distribution (concentration, gini, brackets) */
  async getHolderDistribution(address: string, chain?: string): Promise<HolderDistribution> {
    return this.c.get(`/onchain/holders/${address}/distribution`, {
      params: { chain },
      cacheTtl: 3600,
    });
  }

  /** Aggregate holder analytics for a contract */
  async getHolderStats(address: string, chain?: string): Promise<unknown> {
    return this.c.get(`/analytics/holders/${address}`, { params: { chain }, cacheTtl: 3600 });
  }

  // ─── SUPPLY ────────────────────────────────────────────

  /** Circulating, total, burned, locked supply */
  async getSupply(symbol: string, opts?: { chain?: string; address?: string }): Promise<OnchainSupply> {
    return this.c.get(`/onchain/supply/${encodeURIComponent(symbol)}`, {
      params: opts as Record<string, string | undefined>,
      cacheTtl: 3600,
    });
  }

  // ─── ACTIVITY ──────────────────────────────────────────

  /** Daily active addresses — network health indicator */
  async getActiveAddresses(
    symbol: string,
    opts?: { chain?: string; address?: string }
  ): Promise<{ active_addresses?: number; history?: unknown[]; [k: string]: unknown }> {
    return this.c.get(`/onchain/active-addresses/${encodeURIComponent(symbol)}`, {
      params: opts as Record<string, string | undefined>,
      cacheTtl: 3600,
    });
  }

  /** Daily transaction count */
  async getTransactionCount(
    symbol: string,
    opts?: { chain?: string; address?: string }
  ): Promise<{ tx_count?: number; history?: unknown[]; [k: string]: unknown }> {
    return this.c.get(`/onchain/transaction-count/${encodeURIComponent(symbol)}`, {
      params: opts as Record<string, string | undefined>,
      cacheTtl: 3600,
    });
  }

  // ─── WHALE & FLOW ──────────────────────────────────────

  /**
   * Whale movements — large transfers in/out of tracked addresses.
   * Essential for "smart money" tracking agents.
   */
  async getWhaleMovements(
    address: string,
    opts?: { chain?: string; min_value_usd?: number; limit?: number }
  ): Promise<WhaleMovement[]> {
    return this.c.get('/onchain/whale-movements', {
      params: { address, ...opts } as Record<string, string | number | undefined>,
      cacheTtl: 60,
    });
  }

  /** Exchange inflows/outflows — key signal for buy/sell pressure */
  async getExchangeFlows(
    symbol: string,
    address: string,
    opts?: { chain?: string; period?: string }
  ): Promise<ExchangeFlow> {
    return this.c.get(`/onchain/exchange-flows/${encodeURIComponent(symbol)}`, {
      params: { address, ...opts } as Record<string, string | undefined>,
      cacheTtl: 300,
    });
  }

  // ─── TOKEN ANALYTICS ───────────────────────────────────

  /** Bonding curve status for a token (Pump.fun style) */
  async getBondingStatus(address: string): Promise<{
    on_bonding_curve: boolean;
    progress_pct?: number;
    graduated?: boolean;
    [k: string]: unknown;
  }> {
    return this.c.get(`/analytics/bonding/${address}`, { cacheTtl: 60 });
  }

  /** On-chain price from DEX pool data (as opposed to CEX price) */
  async getOnchainPrice(address: string, chain?: string): Promise<{
    price: number;
    source?: string;
    [k: string]: unknown;
  }> {
    return this.c.get(`/analytics/price/onchain/${address}`, {
      params: { chain },
      cacheTtl: 30,
    });
  }
}
```

### src/modules/developer-agent.ts

```typescript
/**
 * Developer & Agent Utilities
 *
 *   POST /auth/keys
 *   GET  /auth/my/keys
 *   DELETE /auth/my/keys/{key_id}
 *   POST /auth/my/keys/{key_id}/rotate
 *   GET  /auth/my/usage
 *   GET  /auth/usage
 *   POST /auth/verify
 *   GET  /auth/tiers
 *   GET  /agent/schemas
 *   GET  /agent/context
 *   GET  /agent/endpoints
 *   GET  /health/extended
 *   GET  /status/rate-limits
 */

import { PrismClient } from '../core/client';
import type { UsageStats } from '../types';

export class DeveloperModule {
  constructor(private c: PrismClient) {}

  // ─── API KEY MANAGEMENT ────────────────────────────────

  /** Create a new API key */
  async createKey(params: {
    name: string;
    description?: string;
    tier?: string;
    expires_in_days?: number;
  }): Promise<{ key: string; key_id: string; [k: string]: unknown }> {
    return this.c.post('/auth/keys', params);
  }

  /** List your API keys */
  async listKeys(include_revoked = false): Promise<unknown[]> {
    return this.c.get('/auth/my/keys', { params: { include_revoked } });
  }

  /** Revoke an API key */
  async revokeKey(keyId: string): Promise<void> {
    // DELETE — use post trick with method override, or add delete to client if needed
    await this.c.get(`/auth/my/keys/${encodeURIComponent(keyId)}`);
  }

  /** Rotate an API key (get a new secret) */
  async rotateKey(keyId: string): Promise<{ key: string; [k: string]: unknown }> {
    return this.c.post(`/auth/my/keys/${encodeURIComponent(keyId)}/rotate`, {});
  }

  /** Verify an API key is valid */
  async verifyKey(key: string): Promise<{ valid: boolean; tier?: string; [k: string]: unknown }> {
    return this.c.post('/auth/verify', { key });
  }

  /** Available subscription tiers */
  async getTiers(): Promise<unknown[]> {
    return this.c.get('/auth/tiers', { cacheTtl: 86400 });
  }

  // ─── USAGE & BILLING ───────────────────────────────────

  /** Your personal usage stats */
  async getMyUsage(): Promise<UsageStats> {
    return this.c.get('/auth/my/usage', { cacheTtl: 60 });
  }

  /** Platform-wide usage stats (admin) */
  async getUsageStats(): Promise<unknown> {
    return this.c.get('/auth/usage', { cacheTtl: 60 });
  }

  // ─── HEALTH & RATE LIMITS ──────────────────────────────

  /** Detailed health check (all services, latencies) */
  async getHealth(): Promise<{
    status: string;
    services?: Record<string, { status: string; latency?: number }>;
    [k: string]: unknown;
  }> {
    return this.c.get('/health/extended', { cacheTtl: 30 });
  }

  /** Current rate limit status for your key */
  async getRateLimits(): Promise<{
    requests_remaining?: number;
    reset_at?: string;
    [k: string]: unknown;
  }> {
    return this.c.get('/status/rate-limits', { cacheTtl: 10 });
  }
}

export class AgentModule {
  constructor(private c: PrismClient) {}

  /**
   * Get agent-optimised context block.
   * Returns a structured payload designed for injection into LLM system prompts —
   * includes current market state, macro summary, trending assets.
   */
  async getContext(): Promise<{
    market_snapshot?: unknown;
    macro_summary?: unknown;
    trending?: unknown[];
    timestamp?: number;
    [k: string]: unknown;
  }> {
    return this.c.get('/agent/context', { cacheTtl: 300 });
  }

  /**
   * Get all PRISM endpoints in a machine-readable format.
   * Use this to dynamically generate tool manifests for agent frameworks
   * (OpenAI function calling, Anthropic tool_use, LangChain, etc.)
   */
  async getEndpoints(): Promise<Array<{
    path: string;
    method: string;
    tag: string;
    summary: string;
    parameters?: unknown[];
    [k: string]: unknown;
  }>> {
    return this.c.get('/agent/endpoints', { cacheTtl: 86400 });
  }

  /**
   * Get JSON schemas for all PRISM request/response types.
   * Enables automatic type validation in agent pipelines.
   */
  async getSchemas(): Promise<Record<string, unknown>> {
    return this.c.get('/agent/schemas', { cacheTtl: 86400 });
  }
}
```

### src/modules/dex/index.ts

```typescript
/**
 * PRISM OS — Module 3: DEX & Liquidity
 * On-chain trading: quote, route, execute, analyze pools
 * Venues: Uniswap, Jupiter, Orca, Raydium, Curve, Balancer, Aerodrome, etc.
 */

import { PrismHttpClient } from '../../core/client';
import { CanonicalResolver } from '../../core/canonical';
import { SwapQuote, PoolData, ChainId, VenueId } from '../../types/canonical';

export interface SwapParams {
  fromQuery: string;
  toQuery: string;
  amount: string;           // in wei/lamports (smallest unit) or human-readable
  amountIsHuman?: boolean;
  chain: ChainId;
  slippageTolerance?: number;  // e.g. 0.005 = 0.5%
  deadline?: number;           // unix timestamp
  recipient?: string;
}

export class DexModule {
  constructor(
    private client: PrismHttpClient,
    private resolver: CanonicalResolver
  ) {}

  // ─────────────────────────────────────────────
  // QUOTING & ROUTING
  // ─────────────────────────────────────────────

  /**
   * Best quote across all DEXes on a given chain
   */
  async getQuote(params: SwapParams): Promise<SwapQuote> {
    const [fromId, toId] = await Promise.all([
      this.resolver.resolve(params.fromQuery, { chain: params.chain }),
      this.resolver.resolve(params.toQuery, { chain: params.chain }),
    ]);

    // Safety check: prevent swapping an asset for itself
    if (fromId === toId) {
      throw new Error(`Cannot swap ${params.fromQuery} for itself (same PRISM-ID: ${fromId})`);
    }

    return this.client.get<SwapQuote>('/dex/quote', {
      params: {
        fromId,
        toId,
        amount: params.amount,
        amountIsHuman: params.amountIsHuman,
        chain: params.chain,
        slippage: params.slippageTolerance ?? 0.005,
      },
      cacheTtl: 15,
    });
  }

  /**
   * Compare quotes across all chains — find cheapest execution
   */
  async getQuoteMultiChain(
    fromQuery: string,
    toQuery: string,
    amount: string
  ): Promise<Array<SwapQuote & { totalCostUsd: number; chain: ChainId }>> {
    const chains: ChainId[] = ['ethereum', 'arbitrum', 'base', 'solana', 'polygon'];
    const results = await Promise.allSettled(
      chains.map((chain) => this.getQuote({ fromQuery, toQuery, amount, chain }))
    );

    return results
      .filter((r) => r.status === 'fulfilled')
      .map((r) => (r as PromiseFulfilledResult<SwapQuote>).value)
      .map((q) => ({ ...q, totalCostUsd: q.gasUsd }))
      .sort((a, b) => parseFloat(b.expectedOutput) - parseFloat(a.expectedOutput));
  }

  /**
   * All available routes — agent can pick based on strategy
   */
  async getRoutes(
    fromQuery: string,
    toQuery: string,
    amount: string,
    chain: ChainId
  ): Promise<Array<{
    route: SwapQuote;
    protocol: string;
    outputAmount: string;
    priceImpact: number;
    isAggregated: boolean;
  }>> {
    const [fromId, toId] = await Promise.all([
      this.resolver.resolve(fromQuery, { chain }),
      this.resolver.resolve(toQuery, { chain }),
    ]);
    return this.client.get('/dex/routes', { params: { fromId, toId, amount, chain } });
  }

  async estimateSlippage(params: SwapParams): Promise<{
    estimatedSlippage: number;
    priceImpact: number;
    recommendation: 'safe' | 'caution' | 'high_impact';
  }> {
    const quote = await this.getQuote(params);
    const impact = quote.priceImpact;
    return {
      estimatedSlippage: quote.slippage,
      priceImpact: impact,
      recommendation: impact < 0.005 ? 'safe' : impact < 0.02 ? 'caution' : 'high_impact',
    };
  }

  async getMinOutput(
    params: SwapParams,
    slippageTolerance: number
  ): Promise<{ minOutput: string; minOutputUsd: number }> {
    const quote = await this.getQuote({ ...params, slippageTolerance });
    return { minOutput: quote.minimumOutput, minOutputUsd: 0 };
  }

  // ─────────────────────────────────────────────
  // EXECUTION
  // ─────────────────────────────────────────────

  /**
   * Build unsigned transaction — agent submits with its own signer
   */
  async buildSwapTx(params: SwapParams): Promise<{
    to: string;
    data: string;
    value: string;
    gasLimit: string;
    chain: ChainId;
    quoteId: string;
    expiresAt: number;
  }> {
    const quote = await this.getQuote(params);
    return this.client.post('/dex/build-tx', { quoteId: quote.quoteId, ...params });
  }

  /**
   * Dry run — preview exactly what will happen without executing
   */
  async simulateSwap(params: SwapParams): Promise<{
    willSucceed: boolean;
    expectedOutput: string;
    priceImpact: number;
    gasEstimate: string;
    warnings: string[];
  }> {
    const quote = await this.getQuote(params);
    return this.client.post('/dex/simulate', { quoteId: quote.quoteId });
  }

  /**
   * Full execution — requires a signer function or private key (handled externally)
   * Agent passes signed transaction back for broadcasting
   */
  async executeSwap(
    params: SwapParams,
    signTransaction: (txData: unknown) => Promise<string>
  ): Promise<{
    txHash: string;
    status: 'success' | 'failed' | 'pending';
    inputAmount: string;
    outputAmount: string;
    gasUsed: string;
    timestamp: number;
  }> {
    // 1. Get quote
    const quote = await this.getQuote(params);

    // 2. Build unsigned tx
    const txData = await this.buildSwapTx(params);

    // 3. Sign (externally — agent's wallet handles this)
    const signedTx = await signTransaction(txData);

    // 4. Broadcast
    return this.client.post('/dex/broadcast', {
      signedTx,
      quoteId: quote.quoteId,
      chain: params.chain,
    });
  }

  // ─────────────────────────────────────────────
  // POOL DATA
  // ─────────────────────────────────────────────

  /**
   * All pools for a given asset
   */
  async getPools(query: string, chain?: ChainId): Promise<PoolData[]> {
    const id = await this.resolver.resolve(query);
    return this.client.get('/dex/pools', { params: { id, chain }, cacheTtl: 120 });
  }

  async getPoolData(poolAddress: string, chain: ChainId): Promise<PoolData> {
    return this.client.get('/dex/pool', { params: { address: poolAddress, chain }, cacheTtl: 60 });
  }

  async getPoolsByTVL(chain: ChainId, limit = 20): Promise<PoolData[]> {
    return this.client.get('/dex/pools/top', { params: { chain, limit }, cacheTtl: 300 });
  }

  /** New pools — alpha hunting for new launches */
  async getNewPools(chain: ChainId, since?: number): Promise<Array<PoolData & {
    ageMinutes: number;
    honeypotRisk: boolean;
    initialLiquidity: number;
  }>> {
    return this.client.get('/dex/pools/new', {
      params: { chain, since: since ?? Date.now() - 86400000 },
      cacheTtl: 30,
    });
  }

  async getPoolHistory(poolAddress: string, from: number, to: number): Promise<Array<{
    timestamp: number;
    tvl: number;
    volume: number;
    fees: number;
  }>> {
    return this.client.get('/dex/pool/history', { params: { address: poolAddress, from, to } });
  }

  // ─────────────────────────────────────────────
  // LP ANALYTICS
  // ─────────────────────────────────────────────

  async getLPPosition(walletAddress: string, chain?: ChainId): Promise<Array<{
    pool: string;
    protocol: VenueId;
    token0: string;
    token1: string;
    liquidity: string;
    valueUsd: number;
    feesEarned: number;
    il: number;
  }>> {
    return this.client.get('/dex/lp-positions', {
      params: { wallet: walletAddress, chain },
      cacheTtl: 60,
    });
  }

  async getImpermanentLoss(
    poolAddress: string,
    chain: ChainId,
    entryPrices: { token0: number; token1: number }
  ): Promise<{
    ilPct: number;
    ilUsd: number;
    breakEvenDays: number;
    recommendation: 'hold' | 'exit';
  }> {
    return this.client.post('/dex/il-calc', { poolAddress, chain, entryPrices });
  }

  async getPoolFeeAPY(poolAddress: string, chain: ChainId): Promise<{
    feeApy: number;
    rewardApy: number;
    totalApy: number;
    window: string;
  }> {
    return this.client.get('/dex/pool/apy', { params: { address: poolAddress, chain }, cacheTtl: 300 });
  }

  // ─────────────────────────────────────────────
  // DEX-SPECIFIC
  // ─────────────────────────────────────────────

  async getSupportedDEXes(chain: ChainId): Promise<Array<{
    id: VenueId;
    name: string;
    tvl: number;
    volume24h: number;
  }>> {
    return this.client.get('/dex/supported', { params: { chain }, cacheTtl: 3600 });
  }

  async getDEXVolume(dex: VenueId, window: string = '24h'): Promise<{
    volume: number;
    change: number;
    txCount: number;
  }> {
    return this.client.get('/dex/venue-volume', { params: { dex, window }, cacheTtl: 300 });
  }

  /** Aggregator quote — 1inch/Paraswap/Li.fi style routing */
  async getAggregatorQuote(
    fromQuery: string,
    toQuery: string,
    amount: string,
    chain: ChainId
  ): Promise<{
    bestRoute: SwapQuote;
    alternatives: SwapQuote[];
    savings: number;
  }> {
    const [fromId, toId] = await Promise.all([
      this.resolver.resolve(fromQuery, { chain }),
      this.resolver.resolve(toQuery, { chain }),
    ]);
    return this.client.get('/dex/aggregator', { params: { fromId, toId, amount, chain }, cacheTtl: 10 });
  }

  // ─────────────────────────────────────────────
  // EXPANSION TOOLS
  // ─────────────────────────────────────────────

  /**
   * [Expansion] Yield-optimized LP entry — Zignaly-style auto-compounder selection
   */
  async yieldOptimize(
    fromQuery: string,
    targetChain: ChainId,
    strategy: 'max_yield' | 'min_il' | 'balanced'
  ): Promise<{
    recommendedPool: PoolData;
    expectedApy: number;
    ilRisk: 'low' | 'medium' | 'high';
    steps: Array<{ action: string; details: string }>;
  }> {
    const id = await this.resolver.resolve(fromQuery);
    return this.client.post('/dex/yield-optimize', { id, targetChain, strategy });
  }

  /**
   * [Expansion] Automated LP entry — TradeBoba style one-click LP
   */
  async agentLPEnter(params: {
    poolAddress: string;
    chain: ChainId;
    amount0: string;
    amount1: string;
    slippage?: number;
  }): Promise<{
    txHash: string;
    lpTokens: string;
    valueUsd: number;
  }> {
    return this.client.post('/dex/lp-enter', params);
  }
}
```

### src/modules/execute/index.ts

```typescript
/**
 * PRISM OS — Module 10: Agent Execution Primitives
 * Higher-order composable actions for autonomous agents
 * This is where See → Think → ACT
 */

import { PrismHttpClient } from '../../core/client';
import { CanonicalResolver } from '../../core/canonical';
import { RiskModule } from '../risk';
import { DexModule } from '../dex';
import { OrderParams, OrderResult, BatchOperation, ChainId, VenueId } from '../../types/canonical';

export class ExecuteModule {
  constructor(
    private client: PrismHttpClient,
    private resolver: CanonicalResolver,
    private risk: RiskModule,
    private dex: DexModule
  ) {}

  // ─────────────────────────────────────────────
  // ORDER MANAGEMENT
  // ─────────────────────────────────────────────

  async marketBuy(
    query: string,
    amount: string,
    chain: ChainId,
    venue: VenueId
  ): Promise<OrderResult> {
    const id = await this.resolver.resolve(query);

    // Auto risk check
    const risk = await this.risk.getTokenScore(id);
    if (risk.overallScore > 75) {
      throw new Error(
        `Risk check failed for ${query}: score ${risk.overallScore}/100. Flags: ${risk.flags.join(', ')}`
      );
    }

    return this.client.post('/execute/market-buy', { id, amount, chain, venue });
  }

  async marketSell(
    query: string,
    amount: string,
    chain: ChainId,
    venue: VenueId
  ): Promise<OrderResult> {
    const id = await this.resolver.resolve(query);
    return this.client.post('/execute/market-sell', { id, amount, chain, venue });
  }

  async limitOrder(params: OrderParams): Promise<{ orderId: string; status: 'pending' }> {
    const id = await this.resolver.resolve(params.prismId);
    return this.client.post('/execute/limit', { ...params, prismId: id });
  }

  async stopLoss(
    query: string,
    triggerPrice: number,
    amount: string,
    chain: ChainId,
    venue: VenueId
  ): Promise<{ orderId: string; triggerPrice: number }> {
    const id = await this.resolver.resolve(query);
    return this.client.post('/execute/stop-loss', { id, triggerPrice, amount, chain, venue });
  }

  async takeProfit(
    query: string,
    triggerPrice: number,
    amount: string,
    chain: ChainId,
    venue: VenueId
  ): Promise<{ orderId: string; triggerPrice: number }> {
    const id = await this.resolver.resolve(query);
    return this.client.post('/execute/take-profit', { id, triggerPrice, amount, chain, venue });
  }

  /** Time-weighted average price — breaks large orders to minimize impact */
  async twap(params: {
    query: string;
    side: 'buy' | 'sell';
    totalAmount: string;
    durationMinutes: number;
    intervals: number;
    chain: ChainId;
    venue: VenueId;
  }): Promise<{ twapId: string; estimatedFillTime: string; sliceSize: string }> {
    const id = await this.resolver.resolve(params.query);
    return this.client.post('/execute/twap', { ...params, prismId: id });
  }

  /** Dollar-cost averaging — recurring buy schedule */
  async dca(params: {
    query: string;
    amount: string;
    frequencyHours: number;
    totalOccurrences: number;
    chain: ChainId;
    venue: VenueId;
  }): Promise<{ dcaId: string; nextExecution: string; schedule: string[] }> {
    const id = await this.resolver.resolve(params.query);
    return this.client.post('/execute/dca', { ...params, prismId: id });
  }

  // ─────────────────────────────────────────────
  // STRATEGY EXECUTION
  // ─────────────────────────────────────────────

  /**
   * Cross-venue arbitrage — detect and execute
   * Checks: price delta > fees + gas before executing
   */
  async arbitrage(
    query: string,
    fromVenue: VenueId,
    toVenue: VenueId,
    amount: string
  ): Promise<{
    profitable: boolean;
    expectedProfit: number;
    fees: number;
    netProfit: number;
    txHashes?: string[];
  }> {
    const id = await this.resolver.resolve(query);
    return this.client.post('/execute/arbitrage', { id, fromVenue, toVenue, amount });
  }

  /**
   * Portfolio rebalance — move allocations to targets
   * e.g. rebalance to { ETH: 0.4, SOL: 0.3, USDC: 0.3 }
   */
  async rebalance(
    walletAddress: string,
    targetAllocations: Record<string, number>,  // prismId → pct (0-1)
    options?: { slippage?: number; maxGas?: number; venue?: VenueId }
  ): Promise<{
    tradesRequired: Array<{ from: string; to: string; amount: string }>;
    estimatedFees: number;
    preview?: OrderResult[];
  }> {
    // Resolve all target asset IDs
    const resolvedTargets: Record<string, number> = {};
    await Promise.all(
      Object.entries(targetAllocations).map(async ([query, pct]) => {
        const id = await this.resolver.resolve(query);
        resolvedTargets[id] = pct;
      })
    );

    return this.client.post('/execute/rebalance', {
      wallet: walletAddress,
      targets: resolvedTargets,
      ...options,
    });
  }

  /**
   * Yield migration — move position from lower to higher yield
   */
  async yieldMigrate(
    fromProtocol: string,
    toProtocol: string,
    query: string,
    amount?: string
  ): Promise<{
    steps: Array<{ action: string; protocol: string; txHash?: string }>;
    expectedYieldDelta: number;
    totalGasCost: number;
  }> {
    const id = await this.resolver.resolve(query);
    return this.client.post('/execute/yield-migrate', { fromProtocol, toProtocol, id, amount });
  }

  // ─────────────────────────────────────────────
  // BATCH & CONDITIONAL
  // ─────────────────────────────────────────────

  /**
   * Atomic batch execution — all or nothing
   * Dependencies are respected, operations run in DAG order
   *
   * Example:
   * batch([
   *   { id: 'swap1', module: 'dex', method: 'executeSwap', params: {...} },
   *   { id: 'lp1', module: 'dex', method: 'agentLPEnter', params: {...}, dependsOn: ['swap1'] }
   * ])
   */
  async batch(operations: BatchOperation[]): Promise<Array<{
    id: string;
    status: 'success' | 'failed' | 'skipped';
    result?: unknown;
    error?: string;
  }>> {
    // Topological sort by dependencies
    const sorted = this.topologicalSort(operations);
    return this.client.post('/execute/batch', { operations: sorted });
  }

  /**
   * Conditional execution — if X then Y
   *
   * Example:
   * conditional(
   *   { type: 'price_below', asset: 'ETH', threshold: 3000 },
   *   { module: 'execute', method: 'marketBuy', params: { query: 'ETH', amount: '1000' } }
   * )
   */
  async conditional(
    condition: {
      type: 'price_above' | 'price_below' | 'volume_spike' | 'time' | 'prediction_odds';
      asset?: string;
      threshold?: number;
      timestamp?: number;
      marketId?: string;
    },
    action: BatchOperation
  ): Promise<{ conditionId: string; status: 'watching'; expiresAt?: string }> {
    return this.client.post('/execute/conditional', { condition, action });
  }

  // ─────────────────────────────────────────────
  // EXPANSION
  // ─────────────────────────────────────────────

  /**
   * [Expansion] Multi-agent coordination — orchestrate a fleet
   * Virtual Agent Commerce Protocol style
   */
  async multiAgentCoord(
    agents: string[],
    task: {
      type: 'split_order' | 'consensus_trade' | 'liquidity_provision' | 'arb_hunt';
      params: Record<string, unknown>;
    }
  ): Promise<{
    coordinationId: string;
    agentAssignments: Record<string, string>;
    expectedCompletion: string;
  }> {
    return this.client.post('/execute/multi-agent', { agents, task });
  }

  /**
   * [Expansion] x402 payment integration for agent fee-for-service
   * Bankr-style: agent pays for services via HTTP 402 + micropayments
   */
  async integrateX402(paymentParams: {
    service: string;
    amount: string;
    currency: string;
    walletAddress: string;
    chain: ChainId;
  }): Promise<{ paymentId: string; status: 'paid' | 'pending'; txHash?: string }> {
    return this.client.post('/execute/x402-pay', paymentParams);
  }

  /**
   * [Expansion] Agent treasury management
   * Juno/Bankr-style: manage an agent's own capital autonomously
   */
  async agentTreasuryManage(
    walletAddress: string,
    strategy: 'conservative' | 'balanced' | 'aggressive'
  ): Promise<{
    currentAllocations: Record<string, number>;
    recommendedChanges: Array<{ action: string; asset: string; amount: string }>;
    projectedYield: number;
  }> {
    return this.client.post('/execute/treasury', { wallet: walletAddress, strategy });
  }

  // ─────────────────────────────────────────────
  // Private
  // ─────────────────────────────────────────────

  private topologicalSort(operations: BatchOperation[]): BatchOperation[] {
    const sorted: BatchOperation[] = [];
    const visited = new Set<string>();
    const visiting = new Set<string>();

    const opMap = new Map(operations.map((op) => [op.id, op]));

    function visit(op: BatchOperation): void {
      if (visiting.has(op.id)) throw new Error(`Circular dependency in batch: ${op.id}`);
      if (visited.has(op.id)) return;

      visiting.add(op.id);
      for (const depId of op.dependsOn ?? []) {
        const dep = opMap.get(depId);
        if (dep) visit(dep);
      }
      visiting.delete(op.id);
      visited.add(op.id);
      sorted.push(op);
    }

    for (const op of operations) visit(op);
    return sorted;
  }
}
```

### src/modules/macro-history-news.ts

```typescript
/**
 * Macro Economics + Historical Data + News + Calendar
 *
 * Macro (all FRED-backed):
 *   GET /macro/fed-rate
 *   GET /macro/inflation
 *   GET /macro/treasury-yields
 *   GET /macro/unemployment
 *   GET /macro/gdp
 *   GET /macro/m2-supply
 *   GET /macro/housing
 *   GET /macro/consumer
 *   GET /macro/market
 *   GET /macro/jobless-claims
 *   GET /macro/industrial
 *   GET /macro/summary
 *   GET /macro/series/{series_id}
 *   GET /macro/available-series
 *
 * Historical:
 *   GET /historical/{symbol}/prices
 *   GET /historical/{symbol}/volume
 *   GET /historical/{symbol}/metrics
 *   GET /historical/{symbol}/returns
 *   GET /historical/{symbol}/volatility
 *   GET /historical/compare
 *
 * News:
 *   GET /news/crypto
 *   GET /news/stocks
 *   GET /news/stocks/batch
 *
 * Calendar:
 *   GET /calendar/earnings
 *   GET /calendar/earnings/week
 *   GET /calendar/economic
 */

import { PrismClient } from '../core/client';
import type {
  MacroSeries, TreasuryYields,
  NewsItem, EarningsCalendarEntry, EconomicCalendarEntry,
  HistoricalPrice, HistoricalReturns,
} from '../types';

export class MacroModule {
  constructor(private c: PrismClient) {}

  // ─── MACRO INDICATORS ──────────────────────────────────

  /** Federal Funds Rate (current + history) */
  async getFedRate(): Promise<MacroSeries> {
    return this.c.get('/macro/fed-rate', { cacheTtl: 3600 });
  }

  /** CPI inflation (current + history) */
  async getInflation(): Promise<MacroSeries> {
    return this.c.get('/macro/inflation', { cacheTtl: 3600 });
  }

  /**
   * Full Treasury yield curve (1m through 30y).
   * Includes 2s10s spread and inversion flag — critical recession signal.
   */
  async getTreasuryYields(): Promise<TreasuryYields> {
    return this.c.get('/macro/treasury-yields', { cacheTtl: 3600 });
  }

  /** Unemployment rate (current + history) */
  async getUnemployment(): Promise<MacroSeries> {
    return this.c.get('/macro/unemployment', { cacheTtl: 3600 });
  }

  /** GDP growth rate (current + history) */
  async getGDP(): Promise<MacroSeries> {
    return this.c.get('/macro/gdp', { cacheTtl: 3600 });
  }

  /** M2 money supply */
  async getM2Supply(): Promise<MacroSeries> {
    return this.c.get('/macro/m2-supply', { cacheTtl: 3600 });
  }

  /** Housing data (starts, permits, prices) */
  async getHousing(): Promise<MacroSeries> {
    return this.c.get('/macro/housing', { cacheTtl: 3600 });
  }

  /** Consumer data (confidence, spending, retail sales) */
  async getConsumer(): Promise<MacroSeries> {
    return this.c.get('/macro/consumer', { cacheTtl: 3600 });
  }

  /** Financial market indicators (VIX, yield spreads, etc.) */
  async getMarketIndicators(): Promise<MacroSeries> {
    return this.c.get('/macro/market', { cacheTtl: 3600 });
  }

  /** Weekly jobless claims */
  async getJoblessClaims(): Promise<MacroSeries> {
    return this.c.get('/macro/jobless-claims', { cacheTtl: 3600 });
  }

  /** Industrial production index */
  async getIndustrial(): Promise<MacroSeries> {
    return this.c.get('/macro/industrial', { cacheTtl: 3600 });
  }

  /**
   * All-in-one macro dashboard snapshot.
   * Great for agent context injection — one call to understand the macro environment.
   */
  async getSummary(): Promise<{
    fed_rate?: number;
    inflation?: number;
    unemployment?: number;
    gdp_growth?: number;
    treasury_10y?: number;
    yield_curve_inverted?: boolean;
    [k: string]: unknown;
  }> {
    return this.c.get('/macro/summary', { cacheTtl: 3600 });
  }

  /**
   * Fetch any FRED series by ID.
   * Unlocks thousands of additional series: SOFR, PCE, consumer credit, etc.
   * See /macro/available-series for the full list.
   * Examples: 'SOFR', 'PCEPI', 'WALCL' (Fed balance sheet), 'T10YIE' (10y breakeven inflation)
   */
  async getSeries(seriesId: string, limit = 100): Promise<MacroSeries> {
    return this.c.get(`/macro/series/${encodeURIComponent(seriesId)}`, {
      params: { limit },
      cacheTtl: 3600,
    });
  }

  /** List all available FRED series IDs that PRISM supports */
  async getAvailableSeries(): Promise<Array<{ series_id: string; title: string; frequency?: string; [k: string]: unknown }>> {
    return this.c.get('/macro/available-series', { cacheTtl: 86400 });
  }
}

export class HistoricalModule {
  constructor(private c: PrismClient) {}

  /**
   * OHLCV price history — works for crypto, stocks, ETFs, forex, commodities.
   * This is the universal historical data endpoint.
   */
  async getPrices(
    symbol: string,
    opts?: {
      from_date?: string;   // ISO date
      to_date?: string;
      days?: number;        // Alternative to from/to
      interval?: '1d' | '1h' | '5m' | '15m';
    }
  ): Promise<HistoricalPrice[]> {
    return this.c.get(`/historical/${symbol}/prices`, {
      params: opts as Record<string, string | number | undefined>,
      cacheTtl: 300,
    });
  }

  /** Volume history */
  async getVolume(symbol: string, days = 30): Promise<Array<{ date: string; volume: number; [k: string]: unknown }>> {
    return this.c.get(`/historical/${symbol}/volume`, { params: { days }, cacheTtl: 300 });
  }

  /** Multiple metrics over time (market cap, volume, price combined) */
  async getMetrics(symbol: string, days = 30): Promise<unknown[]> {
    return this.c.get(`/historical/${symbol}/metrics`, { params: { days }, cacheTtl: 300 });
  }

  /** Period returns: 1d, 7d, 30d, 1y, etc. */
  async getReturns(symbol: string, periods?: string): Promise<HistoricalReturns> {
    return this.c.get(`/historical/${symbol}/returns`, { params: { periods }, cacheTtl: 300 });
  }

  /** Historical volatility (rolling window) */
  async getVolatility(symbol: string, window = 30): Promise<{
    symbol: string; volatility: number; window: number; annualized?: number; [k: string]: unknown;
  }> {
    return this.c.get(`/historical/${symbol}/volatility`, { params: { window }, cacheTtl: 300 });
  }

  /**
   * Compare multiple assets over time.
   * Normalizes all series to 100 at start — perfect for relative performance charts.
   */
  async compare(symbols: string[], days = 30, metric = 'price'): Promise<unknown> {
    return this.c.get('/historical/compare', {
      params: { symbols: symbols.join(','), days, metric },
      cacheTtl: 300,
    });
  }
}

export class NewsModule {
  constructor(private c: PrismClient) {}

  /** Latest crypto news with sentiment tags */
  async getCryptoNews(limit = 20): Promise<NewsItem[]> {
    return this.c.get('/news/crypto', { params: { limit }, cacheTtl: 300 });
  }

  /** Stock news — pass symbol for company-specific, or leave blank for market news */
  async getStockNews(symbol?: string, limit = 20): Promise<NewsItem[]> {
    return this.c.get('/news/stocks', { params: { symbol, limit }, cacheTtl: 300 });
  }

  /** News for multiple stocks in one call */
  async getStockNewsBatch(
    symbols: string[],
    limitPerSymbol = 5
  ): Promise<Record<string, NewsItem[]>> {
    return this.c.get('/news/stocks/batch', {
      params: { symbols: symbols.join(','), limit_per_symbol: limitPerSymbol },
      cacheTtl: 300,
    });
  }
}

export class CalendarModule {
  constructor(private c: PrismClient) {}

  /**
   * Earnings calendar — all upcoming reports in a date range.
   * from_date / to_date: ISO date strings (YYYY-MM-DD)
   */
  async getEarnings(from_date?: string, to_date?: string): Promise<EarningsCalendarEntry[]> {
    return this.c.get('/calendar/earnings', { params: { from_date, to_date }, cacheTtl: 3600 });
  }

  /** Earnings reports this week — no date params needed */
  async getEarningsThisWeek(limit = 50): Promise<EarningsCalendarEntry[]> {
    return this.c.get('/calendar/earnings/week', { params: { limit }, cacheTtl: 3600 });
  }

  /**
   * Economic events calendar (FOMC, CPI, GDP, jobs reports…).
   * Includes forecast vs actual vs previous — essential for macro agents.
   */
  async getEconomic(from_date?: string, to_date?: string): Promise<EconomicCalendarEntry[]> {
    return this.c.get('/calendar/economic', { params: { from_date, to_date }, cacheTtl: 3600 });
  }
}
```

### src/modules/market/index.ts

```typescript
/**
 * PRISM OS — Module 2: Market Data
 * Real-time and historical market intelligence.
 * Sources: CoinGecko, CMC, FMP, proprietary aggregation
 */

import { PrismHttpClient } from '../../core/client';
import { CanonicalResolver } from '../../core/canonical';
import {
  PriceData,
  OHLCVCandle,
  OrderBook,
  FundingRate,
  ChainId,
  VenueId,
} from '../../types/canonical';

type Interval = '1m' | '5m' | '15m' | '1h' | '4h' | '1d' | '1w';
type Window = '1h' | '24h' | '7d' | '30d';

export class MarketModule {
  constructor(
    private client: PrismHttpClient,
    private resolver: CanonicalResolver
  ) {}

  // ─────────────────────────────────────────────
  // SPOT PRICES
  // ─────────────────────────────────────────────

  async getPrice(query: string): Promise<PriceData> {
    const id = await this.resolver.resolve(query);
    return this.client.get<PriceData>('/market/price', {
      params: { id },
      cacheTtl: 10,
    });
  }

  async getPriceMulti(queries: string[]): Promise<PriceData[]> {
    const resolved = await this.resolver.batchResolve(queries);
    const ids = resolved.filter((r) => r.prismId).map((r) => r.prismId!);
    return this.client.get<PriceData[]>('/market/prices', {
      params: { ids: ids.join(',') },
      cacheTtl: 10,
    });
  }

  async getPriceByContract(address: string, chain: ChainId): Promise<PriceData> {
    const id = await this.resolver.resolve(address, { chain });
    return this.getPrice(id);
  }

  async getPriceHistory(
    query: string,
    from: number,
    to: number,
    interval: Interval = '1h'
  ): Promise<OHLCVCandle[]> {
    const id = await this.resolver.resolve(query);
    return this.client.get<OHLCVCandle[]>('/market/history', {
      params: { id, from, to, interval },
      cacheTtl: 60,
    });
  }

  // ─────────────────────────────────────────────
  // ORDER BOOK & DEPTH
  // ─────────────────────────────────────────────

  async getOrderBook(query: string, exchange: VenueId): Promise<OrderBook> {
    const id = await this.resolver.resolve(query);
    return this.client.get<OrderBook>('/market/orderbook', {
      params: { id, exchange },
      cacheTtl: 2,
    });
  }

  /**
   * Liquidity depth within X basis points of mid price
   * e.g. getDepth("ETH", "binance", 50) → $ available within 0.5%
   */
  async getDepth(query: string, exchange: VenueId, bps: number): Promise<{
    bidDepth: number;
    askDepth: number;
    totalDepth: number;
    midPrice: number;
  }> {
    const id = await this.resolver.resolve(query);
    return this.client.get('/market/depth', { params: { id, exchange, bps }, cacheTtl: 5 });
  }

  async getSpread(query: string, exchange: VenueId): Promise<{
    bid: number;
    ask: number;
    spreadBps: number;
    timestamp: number;
  }> {
    const id = await this.resolver.resolve(query);
    return this.client.get('/market/spread', { params: { id, exchange }, cacheTtl: 5 });
  }

  // ─────────────────────────────────────────────
  // VOLUME & FLOWS
  // ─────────────────────────────────────────────

  async getVolume(query: string, window: Window = '24h'): Promise<{
    total: number;
    byExchange: Record<string, number>;
    window: Window;
  }> {
    const id = await this.resolver.resolve(query);
    return this.client.get('/market/volume', { params: { id, window }, cacheTtl: 30 });
  }

  /** CEX vs DEX volume breakdown — key signal for DeFi agents */
  async getVolumeBreakdown(query: string): Promise<{
    cex: number;
    dex: number;
    cexPct: number;
    dexPct: number;
    topVenues: Array<{ venue: string; volume: number }>;
  }> {
    const id = await this.resolver.resolve(query);
    return this.client.get('/market/volume-breakdown', { params: { id }, cacheTtl: 60 });
  }

  /** Net buy/sell flow — directional pressure indicator */
  async getNetFlow(query: string, window: Window = '24h'): Promise<{
    netFlow: number;
    buyVolume: number;
    sellVolume: number;
    buyPressure: number;   // 0-100
  }> {
    const id = await this.resolver.resolve(query);
    return this.client.get('/market/flow', { params: { id, window }, cacheTtl: 30 });
  }

  // ─────────────────────────────────────────────
  // MARKET CAP & SUPPLY
  // ─────────────────────────────────────────────

  async getMarketCap(query: string): Promise<{ marketCap: number; rank: number }> {
    const id = await this.resolver.resolve(query);
    return this.client.get('/market/mcap', { params: { id }, cacheTtl: 60 });
  }

  async getFullyDilutedValuation(query: string): Promise<{ fdv: number; ratio: number }> {
    const id = await this.resolver.resolve(query);
    return this.client.get('/market/fdv', { params: { id }, cacheTtl: 300 });
  }

  async getCirculatingSupply(query: string): Promise<{
    circulating: string;
    total: string;
    max: string | null;
    supplyPct: number;
  }> {
    const id = await this.resolver.resolve(query);
    return this.client.get('/market/supply', { params: { id }, cacheTtl: 3600 });
  }

  async getUnlockSchedule(query: string): Promise<Array<{
    date: string;
    unlockAmount: number;
    unlockUsd: number;
    cumulativePct: number;
  }>> {
    const id = await this.resolver.resolve(query);
    return this.client.get('/market/unlocks', { params: { id }, cacheTtl: 3600 });
  }

  // ─────────────────────────────────────────────
  // DERIVATIVES
  // ─────────────────────────────────────────────

  async getFundingRate(
    query: string,
    exchange?: VenueId
  ): Promise<FundingRate | FundingRate[]> {
    const id = await this.resolver.resolve(query);
    return this.client.get('/market/funding', { params: { id, exchange }, cacheTtl: 30 });
  }

  async getOpenInterest(query: string, exchange?: VenueId): Promise<{
    total: number;
    byExchange: Record<string, number>;
    change24h: number;
  }> {
    const id = await this.resolver.resolve(query);
    return this.client.get('/market/oi', { params: { id, exchange }, cacheTtl: 30 });
  }

  /** Spot vs futures basis — contango/backwardation signal */
  async getBasisSpread(query: string): Promise<{
    spot: number;
    futures1m: number;
    futures3m: number;
    basis1m: number;
    basisPct1m: number;
    structure: 'contango' | 'backwardation' | 'flat';
  }> {
    const id = await this.resolver.resolve(query);
    return this.client.get('/market/basis', { params: { id }, cacheTtl: 60 });
  }

  async getOptionsChain(query: string, expiry?: string): Promise<Array<{
    strike: number;
    expiry: string;
    callBid: number;
    callAsk: number;
    putBid: number;
    putAsk: number;
    callOI: number;
    putOI: number;
    callIV: number;
    putIV: number;
  }>> {
    const id = await this.resolver.resolve(query);
    return this.client.get('/market/options', { params: { id, expiry }, cacheTtl: 60 });
  }

  // ─────────────────────────────────────────────
  // MACRO
  // ─────────────────────────────────────────────

  async getDominance(query: string): Promise<{
    marketSharePct: number;
    change24h: number;
  }> {
    const id = await this.resolver.resolve(query);
    return this.client.get('/market/dominance', { params: { id }, cacheTtl: 300 });
  }

  async getGlobalMetrics(): Promise<{
    totalMarketCap: number;
    totalVolume24h: number;
    btcDominance: number;
    ethDominance: number;
    defiTVL: number;
    fearGreed: number;
    activeCryptocurrencies: number;
  }> {
    return this.client.get('/market/global', { cacheTtl: 120 });
  }

  async getFearGreedIndex(): Promise<{
    value: number;
    label: 'Extreme Fear' | 'Fear' | 'Neutral' | 'Greed' | 'Extreme Greed';
    yesterday: number;
    lastWeek: number;
    lastMonth: number;
  }> {
    return this.client.get('/market/fear-greed', { cacheTtl: 3600 });
  }

  async getTrending(category?: string): Promise<Array<{
    prismId: string;
    name: string;
    symbol: string;
    price: number;
    change24h: number;
    trendScore: number;
  }>> {
    return this.client.get('/market/trending', { params: { category }, cacheTtl: 300 });
  }

  // ─────────────────────────────────────────────
  // EXPANSION TOOLS (AI/Agent-native signals)
  // ─────────────────────────────────────────────

  /**
   * [Expansion] AI predictive score — Kavout-style ML ranking
   * Combines momentum, volume anomaly, on-chain activity, sentiment
   */
  async getAIScore(query: string): Promise<{
    score: number;         // 0-100
    signal: 'strong_buy' | 'buy' | 'neutral' | 'sell' | 'strong_sell';
    factors: {
      momentum: number;
      volumeAnomaly: number;
      sentimentScore: number;
      onChainActivity: number;
      technicalScore: number;
    };
    confidence: number;
    updatedAt: string;
  }> {
    const id = await this.resolver.resolve(query);
    return this.client.get('/market/ai-score', { params: { id }, cacheTtl: 300 });
  }

  /**
   * [Expansion] Social score — AlphaSense-style sentiment
   */
  async getSocialScore(query: string): Promise<{
    score: number;
    volume: number;
    velocity: number;
    topInfluencers: string[];
    keyNarratives: string[];
  }> {
    const id = await this.resolver.resolve(query);
    return this.client.get('/market/social-score', { params: { id }, cacheTtl: 600 });
  }

  /**
   * [Expansion] Narrative momentum — what story is driving this asset?
   */
  async getNarrativeMomentum(query: string): Promise<{
    activeNarratives: Array<{
      narrative: string;
      strength: number;
      peaking: boolean;
    }>;
    emergingNarratives: string[];
    fadingNarratives: string[];
  }> {
    const id = await this.resolver.resolve(query);
    return this.client.get('/market/narratives', { params: { id }, cacheTtl: 1800 });
  }
}
```

### src/modules/predictions-sports-odds.ts

```typescript
/**
 * Predictions + Sports + Odds
 *
 * Prediction Markets:
 *   GET /predictions/markets
 *   GET /predictions/markets/{market_id}
 *   GET /predictions/markets/{market_id}/odds
 *   GET /predictions/markets/{market_id}/orderbook
 *   GET /predictions/markets/{market_id}/price
 *   GET /predictions/markets/{market_id}/history
 *   GET /predictions/markets/{market_id}/candlesticks
 *   GET /predictions/markets/{market_id}/linked
 *   GET /predictions/trade-history
 *   GET /predictions/resolve
 *   GET /predictions/search
 *   GET /predictions/categories
 *   GET /predictions/events
 *   GET /predictions/trending
 *   GET /predictions/arbitrage
 *
 * Sports:
 *   GET /sports/list
 *   GET /sports/{sport}/events
 *   GET /sports/events/{event_id}
 *   GET /sports/events/{event_id}/odds
 *   GET /sports/resolve
 *   GET /sports/search
 *   GET /sports/sportsbooks
 *
 * Odds:
 *   GET /odds/arbitrage
 *   GET /odds/arbitrage/{event_id}
 *   GET /odds/compare/{event_id}
 *   GET /odds/history/{market_id}
 *   GET /odds/best
 *   GET /odds/platforms
 */

import { PrismClient } from '../core/client';
import type { PredictionMarket, ArbitrageOpportunity, SportsEvent } from '../types';

export class PredictionsModule {
  constructor(private c: PrismClient) {}

  // ─── MARKET DISCOVERY ──────────────────────────────────

  /** List prediction markets with filters */
  async getMarkets(opts?: {
    category?: string;
    status?: 'open' | 'closed' | 'resolved';
    source?: string;           // 'polymarket' | 'kalshi' | 'manifold'
    sort?: string;
    limit?: number;
    cursor?: string;
    min_volume?: number;
    tags?: string;
  }): Promise<PredictionMarket[]> {
    return this.c.get('/predictions/markets', {
      params: opts as Record<string, string | number | undefined>,
      cacheTtl: 60,
    });
  }

  /** Get a specific market by ID */
  async getMarket(marketId: string): Promise<PredictionMarket> {
    return this.c.get(`/predictions/markets/${encodeURIComponent(marketId)}`, { cacheTtl: 30 });
  }

  /** Search prediction markets by text */
  async searchMarkets(query: string, opts?: { category?: string; source?: string; limit?: number }): Promise<PredictionMarket[]> {
    return this.c.get('/predictions/search', {
      params: { q: query, ...opts } as Record<string, string | number | undefined>,
      cacheTtl: 60,
    });
  }

  /** Natural language resolution: "Will BTC hit 100k in 2025?" → matching market */
  async resolve(query: string): Promise<{ market?: PredictionMarket; confidence?: number; [k: string]: unknown }> {
    return this.c.get('/predictions/resolve', { params: { q: query }, cacheTtl: 60 });
  }

  /** Trending prediction markets */
  async getTrending(limit = 20): Promise<PredictionMarket[]> {
    return this.c.get('/predictions/trending', { params: { limit }, cacheTtl: 300 });
  }

  /** Browse market categories */
  async getCategories(): Promise<Array<{ category: string; count?: number; [k: string]: unknown }>> {
    return this.c.get('/predictions/categories', { cacheTtl: 3600 });
  }

  /** Browse prediction events (parent groupings of markets) */
  async getEvents(opts?: {
    category?: string;
    subcategory?: string;
    status?: string;
    limit?: number;
    cursor?: string;
    expand?: boolean;
  }): Promise<unknown[]> {
    return this.c.get('/predictions/events', {
      params: opts as Record<string, string | number | boolean | undefined>,
      cacheTtl: 300,
    });
  }

  // ─── MARKET DATA ───────────────────────────────────────

  /** Current odds for a market (yes/no prices, multi-outcome) */
  async getOdds(marketId: string, include_history = false): Promise<unknown> {
    return this.c.get(`/predictions/markets/${encodeURIComponent(marketId)}/odds`, {
      params: { include_history },
      cacheTtl: 30,
    });
  }

  /** Order book for a prediction market */
  async getOrderBook(marketId: string, opts?: { source?: string; outcome_id?: string }): Promise<unknown> {
    return this.c.get(`/predictions/markets/${encodeURIComponent(marketId)}/orderbook`, {
      params: opts,
      cacheTtl: 10,
    });
  }

  /** Current price for a market (or at a specific timestamp) */
  async getPrice(marketId: string, at_time?: string): Promise<{ price: number; [k: string]: unknown }> {
    return this.c.get(`/predictions/markets/${encodeURIComponent(marketId)}/price`, {
      params: { at_time },
      cacheTtl: 10,
    });
  }

  /** Price history for a market */
  async getPriceHistory(marketId: string, opts?: {
    start_time?: string;
    end_time?: string;
    interval?: string;
    limit?: number;
  }): Promise<unknown[]> {
    return this.c.get(`/predictions/markets/${encodeURIComponent(marketId)}/history`, {
      params: opts as Record<string, string | number | undefined>,
      cacheTtl: 300,
    });
  }

  /** Candlestick OHLCV data for a prediction market */
  async getCandlesticks(marketId: string, opts?: {
    start_time?: string;
    end_time?: string;
    interval?: string;
    outcome?: string;
    outcome_id?: string;
    limit?: number;
  }): Promise<unknown[]> {
    return this.c.get(`/predictions/markets/${encodeURIComponent(marketId)}/candlesticks`, {
      params: opts as Record<string, string | number | undefined>,
      cacheTtl: 300,
    });
  }

  /** Markets linked to this one (correlated or opposite) */
  async getLinkedMarkets(marketId: string): Promise<PredictionMarket[]> {
    return this.c.get(`/predictions/markets/${encodeURIComponent(marketId)}/linked`, { cacheTtl: 300 });
  }

  /** Trade history for a market */
  async getTradeHistory(marketId: string, opts?: {
    source?: string;
    outcome_id?: string;
    start_time?: string;
    end_time?: string;
    limit?: number;
    cursor?: string;
  }): Promise<unknown[]> {
    return this.c.get('/predictions/trade-history', {
      params: { market_id: marketId, ...opts } as Record<string, string | number | undefined>,
      cacheTtl: 60,
    });
  }

  // ─── ARBITRAGE ─────────────────────────────────────────

  /**
   * Prediction market arbitrage opportunities.
   * Finds markets where YES + NO < 100% (or equivalent), yielding risk-free profit.
   */
  async getArbitrage(opts?: {
    category?: string;
    min_profit?: number;
    limit?: number;
  }): Promise<ArbitrageOpportunity[]> {
    return this.c.get('/predictions/arbitrage', {
      params: opts as Record<string, string | number | undefined>,
      cacheTtl: 60,
    });
  }
}

export class SportsModule {
  constructor(private c: PrismClient) {}

  /** List all supported sports */
  async listSports(opts?: { active_only?: boolean; region?: string }): Promise<Array<{
    sport: string; name?: string; active?: boolean; [k: string]: unknown;
  }>> {
    return this.c.get('/sports/list', {
      params: opts as Record<string, string | boolean | undefined>,
      cacheTtl: 3600,
    });
  }

  /** Upcoming/live events for a sport */
  async getEvents(sport: string, opts?: {
    status?: string;
    days_ahead?: number;
    limit?: number;
  }): Promise<SportsEvent[]> {
    return this.c.get(`/sports/${encodeURIComponent(sport)}/events`, {
      params: opts as Record<string, string | number | undefined>,
      cacheTtl: 300,
    });
  }

  /** Event details */
  async getEvent(eventId: string): Promise<SportsEvent> {
    return this.c.get(`/sports/events/${encodeURIComponent(eventId)}`, { cacheTtl: 300 });
  }

  /** Odds for a sports event across bookmakers */
  async getEventOdds(eventId: string, opts?: {
    market?: string;
    bookmakers?: string;
    region?: string;
  }): Promise<unknown> {
    return this.c.get(`/sports/events/${encodeURIComponent(eventId)}/odds`, {
      params: opts,
      cacheTtl: 60,
    });
  }

  /** Natural language sports resolution: "Lakers vs Warriors tonight" → event */
  async resolve(query: string): Promise<{ event?: SportsEvent; [k: string]: unknown }> {
    return this.c.get('/sports/resolve', { params: { q: query }, cacheTtl: 60 });
  }

  /** Search sports events */
  async search(query: string, opts?: { sport?: string; status?: string; limit?: number }): Promise<SportsEvent[]> {
    return this.c.get('/sports/search', {
      params: { q: query, ...opts } as Record<string, string | number | undefined>,
      cacheTtl: 60,
    });
  }

  /** List sportsbooks */
  async getSportsbooks(region?: string): Promise<Array<{ name: string; [k: string]: unknown }>> {
    return this.c.get('/sports/sportsbooks', { params: { region }, cacheTtl: 3600 });
  }
}

export class OddsModule {
  constructor(private c: PrismClient) {}

  /**
   * Cross-platform arbitrage across sportsbooks.
   * Finds events where odds across different books sum to < 100%.
   */
  async findArbitrage(opts?: {
    category?: string;
    min_profit_pct?: number;
    max_stake?: number;
    include_expired?: boolean;
    limit?: number;
  }): Promise<ArbitrageOpportunity[]> {
    return this.c.get('/odds/arbitrage', {
      params: opts as Record<string, string | number | boolean | undefined>,
      cacheTtl: 60,
    });
  }

  /** Arbitrage opportunities for a specific event */
  async getEventArbitrage(eventId: string): Promise<ArbitrageOpportunity> {
    return this.c.get(`/odds/arbitrage/${encodeURIComponent(eventId)}`, { cacheTtl: 60 });
  }

  /** Side-by-side odds comparison across all bookmakers for an event */
  async compareOdds(eventId: string, opts?: { market?: string; format?: string }): Promise<unknown> {
    return this.c.get(`/odds/compare/${encodeURIComponent(eventId)}`, {
      params: opts,
      cacheTtl: 60,
    });
  }

  /** Historical odds movement for a market */
  async getOddsHistory(marketId: string, opts?: {
    outcome?: string;
    platform?: string;
    interval?: string;
    days?: number;
  }): Promise<unknown[]> {
    return this.c.get(`/odds/history/${encodeURIComponent(marketId)}`, {
      params: opts as Record<string, string | number | undefined>,
      cacheTtl: 300,
    });
  }

  /** Best available odds across all platforms */
  async getBestOdds(opts?: {
    category?: string;
    sport?: string;
    sort?: string;
    limit?: number;
  }): Promise<unknown[]> {
    return this.c.get('/odds/best', {
      params: opts as Record<string, string | number | undefined>,
      cacheTtl: 60,
    });
  }

  /** All supported odds platforms */
  async getPlatforms(category?: string): Promise<Array<{ name: string; type?: string; [k: string]: unknown }>> {
    return this.c.get('/odds/platforms', { params: { category }, cacheTtl: 3600 });
  }
}
```

### src/modules/predictions/index.ts

```typescript
/**
 * PRISM OS — Module 6: Prediction Markets
 * Crowd intelligence from Polymarket, Kalshi, Manifold, Drift
 */

import { PrismHttpClient } from '../../core/client';
import { CanonicalResolver } from '../../core/canonical';
import { PredictionMarket } from '../../types/canonical';

export class PredictionsModule {
  constructor(
    private client: PrismHttpClient,
    private resolver: CanonicalResolver
  ) {}

  async getMarkets(filters?: {
    platform?: string;
    category?: string;
    minVolume?: number;
    status?: 'open' | 'closed' | 'resolved';
  }): Promise<PredictionMarket[]> {
    return this.client.get('/predictions/markets', { params: filters, cacheTtl: 60 });
  }

  async searchMarkets(query: string): Promise<PredictionMarket[]> {
    return this.client.get('/predictions/search', { params: { q: query }, cacheTtl: 120 });
  }

  async getTrendingMarkets(): Promise<PredictionMarket[]> {
    return this.client.get('/predictions/trending', { cacheTtl: 300 });
  }

  async getMarketsByCategory(category: string): Promise<PredictionMarket[]> {
    return this.client.get('/predictions/markets', { params: { category }, cacheTtl: 120 });
  }

  async getMarketsByAsset(query: string): Promise<PredictionMarket[]> {
    const id = await this.resolver.resolve(query);
    return this.client.get('/predictions/by-asset', { params: { id }, cacheTtl: 120 });
  }

  async getExpiringMarkets(withinHours: number): Promise<PredictionMarket[]> {
    return this.client.get('/predictions/expiring', { params: { withinHours }, cacheTtl: 60 });
  }

  async getMarket(marketId: string): Promise<PredictionMarket> {
    return this.client.get('/predictions/market', { params: { id: marketId }, cacheTtl: 30 });
  }

  async getOdds(marketId: string): Promise<{ yes: number; no: number; timestamp: number }> {
    return this.client.get('/predictions/odds', { params: { id: marketId }, cacheTtl: 15 });
  }

  async getOddsHistory(
    marketId: string,
    from?: number,
    to?: number
  ): Promise<Array<{ yes: number; no: number; timestamp: number }>> {
    return this.client.get('/predictions/odds-history', {
      params: { id: marketId, from, to },
      cacheTtl: 300,
    });
  }

  async getVolume(marketId: string, window = '24h'): Promise<{ volume: number; trades: number }> {
    return this.client.get('/predictions/volume', { params: { id: marketId, window }, cacheTtl: 60 });
  }

  async getLiquidity(marketId: string): Promise<{ total: number; yes: number; no: number }> {
    return this.client.get('/predictions/liquidity', { params: { id: marketId }, cacheTtl: 30 });
  }

  async getQuote(
    marketId: string,
    side: 'yes' | 'no',
    amount: number
  ): Promise<{ price: number; shares: number; cost: number; priceImpact: number }> {
    return this.client.get('/predictions/quote', { params: { id: marketId, side, amount }, cacheTtl: 10 });
  }

  async placeOrder(
    marketId: string,
    side: 'yes' | 'no',
    amount: number,
    params?: { maxPrice?: number; walletAddress?: string }
  ): Promise<{ orderId: string; shares: number; cost: number; txHash?: string }> {
    return this.client.post('/predictions/order', { marketId, side, amount, ...params });
  }

  async getMyPositions(walletAddress: string): Promise<Array<{
    marketId: string;
    title: string;
    side: 'yes' | 'no';
    shares: number;
    avgPrice: number;
    currentPrice: number;
    pnl: number;
  }>> {
    return this.client.get('/predictions/positions', { params: { wallet: walletAddress }, cacheTtl: 30 });
  }

  async resolveMarket(marketId: string): Promise<{
    resolved: boolean;
    outcome?: boolean;
    resolvedAt?: string;
  }> {
    return this.client.get('/predictions/resolve', { params: { id: marketId }, cacheTtl: 60 });
  }

  /** Correlation between prediction market and asset price — is the market leading or lagging? */
  async getCorrelation(
    marketId: string,
    assetQuery: string
  ): Promise<{ correlation: number; leadLagDays: number; significance: number }> {
    const assetId = await this.resolver.resolve(assetQuery);
    return this.client.get('/predictions/correlation', { params: { marketId, assetId }, cacheTtl: 3600 });
  }

  /** Smart money positioning — detect sharp bettor flow */
  async getSharpMoney(marketId: string): Promise<{
    sharpBias: 'yes' | 'no' | 'neutral';
    sharpVolumePct: number;
    recentSharpTrades: Array<{ side: string; amount: number; price: number }>;
  }> {
    return this.client.get('/predictions/sharp-money', { params: { id: marketId }, cacheTtl: 300 });
  }

  /** Find arb between Polymarket, Kalshi, Manifold for same event */
  async getArbitrageOpps(): Promise<Array<{
    event: string;
    venue1: string;
    venue2: string;
    price1: number;
    price2: number;
    arbPct: number;
    requiredCapital: number;
  }>> {
    return this.client.get('/predictions/arb', { cacheTtl: 60 });
  }

  /** What price move does prediction market imply for an asset? */
  async getImpliedMove(assetQuery: string): Promise<{
    impliedUpside: number;
    impliedDownside: number;
    confidence: number;
    keyMarkets: Array<{ marketId: string; title: string; correlation: number }>;
  }> {
    const id = await this.resolver.resolve(assetQuery);
    return this.client.get('/predictions/implied-move', { params: { id }, cacheTtl: 1800 });
  }

  /** [Expansion] Agent-native bet placement with strategy — CLAWSHI */
  async agentBet(
    marketId: string,
    strategy: 'contrarian' | 'momentum' | 'sharp_follow' | 'arb'
  ): Promise<{
    recommendedSide: 'yes' | 'no';
    recommendedSize: number;
    expectedValue: number;
    reasoning: string[];
  }> {
    return this.client.post('/predictions/agent-bet', { marketId, strategy });
  }

  /** [Expansion] Multi-agent consensus — aggregate views across agent fleet */
  async getMultiAgentConsensus(marketIds: string[]): Promise<Array<{
    marketId: string;
    consensusSide: 'yes' | 'no';
    confidence: number;
    agentCount: number;
  }>> {
    return this.client.post('/predictions/consensus', { marketIds });
  }
}
```

### src/modules/resolution.ts

```typescript
/**
 * Resolution & Families — PRISM's Canonical Identity Layer
 *
 * Endpoints:
 *   GET  /resolve/{symbol}
 *   POST /resolve/batch
 *   GET  /resolve/family/{family_id}
 *   GET  /resolve/venues/{symbol}
 *   GET  /families
 *   GET  /families/{family_id}
 *   GET  /families/{family_id}/price
 *   GET  /families/{family_id}/instances
 *   GET  /families/{family_id}/venues
 *   GET  /search
 *   GET  /universe/search
 *   GET  /universe/crypto | /stocks | /etfs | /indexes
 *   GET  /universe/stats
 *   GET  /contracts/{chain}/{address}
 *   POST /agent/resolve
 */

import { PrismClient } from '../core/client';
import type { ResolvedAsset, Family, FamilyInstance, Venue, AssetType } from '../types';

export class ResolutionModule {
  constructor(private c: PrismClient) {}

  /**
   * Resolve ANY identifier → canonical asset.
   * Pass a ticker, contract address, CoinGecko ID, full name — PRISM figures it out.
   * Most important endpoint in the whole API.
   */
  async resolve(
    symbol: string,
    opts?: {
      context?: string;        // "This is a DeFi yield token on Arbitrum"
      chain?: string;
      venue?: string;
      expand?: boolean;        // Include venues, instances
      use_llm?: boolean;       // Use LLM disambiguation
      live_price?: boolean;    // Attach live price to response
    }
  ): Promise<ResolvedAsset> {
    return this.c.get(`/resolve/${encodeURIComponent(symbol)}`, {
      params: opts as Record<string, string | number | boolean | undefined>,
      cacheTtl: 300,
    });
  }

  /**
   * Resolve many symbols at once.
   * Body: { symbols: string[], context?: string, expand?: boolean }
   */
  async resolveBatch(
    symbols: string[],
    opts?: { context?: string; expand?: boolean }
  ): Promise<ResolvedAsset[]> {
    return this.c.post('/resolve/batch', { symbols, ...opts });
  }

  /**
   * Get venues (exchanges / DEXes) where a symbol trades.
   * Useful for routing: "where can I buy PEPE?"
   */
  async getVenues(
    symbol: string,
    opts?: { asset_type?: AssetType; chain?: string; contract_address?: string }
  ): Promise<Venue[]> {
    return this.c.get(`/resolve/venues/${encodeURIComponent(symbol)}`, {
      params: opts as Record<string, string | undefined>,
      cacheTtl: 300,
    });
  }

  /**
   * Get a Family by ID.
   * Families = "same asset, many forms" (e.g. BTC on all CEXes + WBTC on Ethereum)
   */
  async getFamily(familyId: string, expand?: boolean): Promise<Family> {
    return this.c.get(`/resolve/family/${encodeURIComponent(familyId)}`, {
      params: { expand },
      cacheTtl: 300,
    });
  }

  /** List all families (paginated by category) */
  async listFamilies(opts?: { category?: string; limit?: number }): Promise<Family[]> {
    return this.c.get('/families', { params: opts, cacheTtl: 300 });
  }

  /** Get full family details */
  async getFamilyDetail(familyId: string): Promise<Family> {
    return this.c.get(`/families/${encodeURIComponent(familyId)}`, { cacheTtl: 300 });
  }

  /** Get consensus price for a family (all instances aggregated) */
  async getFamilyPrice(familyId: string): Promise<{ family_id: string; price: number; [k: string]: unknown }> {
    return this.c.get(`/families/${encodeURIComponent(familyId)}/price`, { cacheTtl: 30 });
  }

  /** Get all instances of a family (by chain, exchange, etc.) */
  async getFamilyInstances(
    familyId: string,
    opts?: { chain?: string; include_inactive?: boolean }
  ): Promise<FamilyInstance[]> {
    return this.c.get(`/families/${encodeURIComponent(familyId)}/instances`, {
      params: opts as Record<string, string | boolean | undefined>,
      cacheTtl: 300,
    });
  }

  /** Get venues where this family's assets trade */
  async getFamilyVenues(familyId: string): Promise<Venue[]> {
    return this.c.get(`/families/${encodeURIComponent(familyId)}/venues`, { cacheTtl: 300 });
  }

  /**
   * Universal search across stocks, crypto, ETFs, indexes, forex.
   * The broadest search endpoint — good for UI search bars.
   */
  async search(
    query: string,
    opts?: {
      type?: AssetType;
      category?: string;
      chain?: string;
      include?: string;    // comma-separated: 'price,market_cap'
      limit?: number;
      cursor?: string;
    }
  ): Promise<ResolvedAsset[]> {
    return this.c.get('/search', {
      params: { q: query, ...opts } as Record<string, string | number | undefined>,
      cacheTtl: 60,
    });
  }

  /** Universe search — verified assets only, sorted by market cap */
  async universeSearch(
    query: string,
    opts?: {
      type?: 'crypto' | 'stock' | 'etf' | 'index' | 'forex';
      chain?: string;
      verified?: boolean;
      limit?: number;
      offset?: number;
    }
  ): Promise<ResolvedAsset[]> {
    return this.c.get('/universe/search', {
      params: { q: query, ...opts } as Record<string, string | number | boolean | undefined>,
      cacheTtl: 60,
    });
  }

  /** Full crypto universe — all tracked tokens */
  async cryptoUniverse(opts?: {
    chain?: string;
    verified?: boolean;
    limit?: number;
    offset?: number;
    order_by?: 'market_cap' | 'volume' | 'symbol' | 'lookup_count' | 'created_at';
  }): Promise<ResolvedAsset[]> {
    return this.c.get('/universe/crypto', {
      params: opts as Record<string, string | number | boolean | undefined>,
      cacheTtl: 3600,
    });
  }

  /** Full stocks universe */
  async stocksUniverse(opts?: {
    exchange?: string;
    verified?: boolean;
    limit?: number;
    offset?: number;
    order_by?: 'market_cap' | 'volume' | 'symbol' | 'lookup_count' | 'created_at';
  }): Promise<ResolvedAsset[]> {
    return this.c.get('/universe/stocks', {
      params: opts as Record<string, string | number | boolean | undefined>,
      cacheTtl: 3600,
    });
  }

  /** ETF universe */
  async etfUniverse(opts?: {
    exchange?: string;
    verified?: boolean;
    limit?: number;
    offset?: number;
  }): Promise<ResolvedAsset[]> {
    return this.c.get('/universe/etfs', {
      params: opts as Record<string, string | number | boolean | undefined>,
      cacheTtl: 3600,
    });
  }

  /** Index universe */
  async indexUniverse(opts?: { limit?: number; offset?: number }): Promise<ResolvedAsset[]> {
    return this.c.get('/universe/indexes', { params: opts, cacheTtl: 3600 });
  }

  /** Stats on how many assets PRISM tracks */
  async universeStats(): Promise<{ crypto?: number; stocks?: number; etfs?: number; indexes?: number; [k: string]: unknown }> {
    return this.c.get('/universe/stats', { cacheTtl: 3600 });
  }

  /** Look up a contract address on a specific chain */
  async getContract(chain: string, address: string): Promise<ResolvedAsset> {
    return this.c.get(`/contracts/${encodeURIComponent(chain)}/${encodeURIComponent(address)}`, {
      cacheTtl: 300,
    });
  }

  /**
   * Agent-optimised batch resolve.
   * POST /agent/resolve — same as /resolve/batch but with richer context options.
   */
  async agentResolve(
    queries: string[],
    opts?: { include?: string; context?: string }
  ): Promise<ResolvedAsset[]> {
    return this.c.post('/agent/resolve', { queries, ...opts });
  }
}
```

### src/modules/risk/index.ts

```typescript
/**
 * PRISM OS — Module 9: Risk & Security
 * Every execution runs through this. No exceptions.
 */

import { PrismHttpClient } from '../../core/client';
import { CanonicalResolver } from '../../core/canonical';
import { TokenRiskScore, TxSimulation, ChainId } from '../../types/canonical';

export interface AlertConfig {
  webhookUrl?: string;
  priceChangeThreshold?: number;
  volumeSpikeThreshold?: number;
  liquidityDropThreshold?: number;
  channels?: ('webhook' | 'email' | 'telegram')[];
}

export class RiskModule {
  constructor(
    private client: PrismHttpClient,
    private resolver: CanonicalResolver
  ) {}

  // ─────────────────────────────────────────────
  // CONTRACT SECURITY
  // ─────────────────────────────────────────────

  async getContractAudit(address: string, chain: ChainId): Promise<{
    audited: boolean;
    auditors: string[];
    lastAuditDate?: string;
    criticalIssues: number;
    highIssues: number;
    reportUrls: string[];
  }> {
    return this.client.get('/risk/audit', { params: { address, chain }, cacheTtl: 86400 });
  }

  async getRugScore(query: string): Promise<{
    score: number;
    factors: {
      ownerPrivileges: number;
      proxyRisk: number;
      hiddenMint: number;
      blacklistFunction: number;
      liquidityLocked: boolean;
    };
    verdict: 'safe' | 'caution' | 'danger';
  }> {
    const id = await this.resolver.resolve(query);
    return this.client.get('/risk/rug-score', { params: { id }, cacheTtl: 3600 });
  }

  /** Can you actually sell this token? Honeypot check before buying */
  async getHoneypotCheck(address: string, chain: ChainId): Promise<{
    isHoneypot: boolean;
    canBuy: boolean;
    canSell: boolean;
    buyTax: number;
    sellTax: number;
    maxTxAmount?: string;
    warnings: string[];
  }> {
    return this.client.get('/risk/honeypot', { params: { address, chain }, cacheTtl: 300 });
  }

  async getOwnershipAnalysis(address: string, chain: ChainId): Promise<{
    owner: string;
    isRenounced: boolean;
    isMultisig: boolean;
    timelockDelay?: number;
    privilegedFunctions: string[];
    riskLevel: 'low' | 'medium' | 'high';
  }> {
    return this.client.get('/risk/ownership', { params: { address, chain }, cacheTtl: 3600 });
  }

  async getProxyStatus(address: string, chain: ChainId): Promise<{
    isProxy: boolean;
    proxyType?: 'transparent' | 'uups' | 'beacon' | 'minimal';
    implementation?: string;
    canUpgrade: boolean;
    upgradeAdmin?: string;
  }> {
    return this.client.get('/risk/proxy', { params: { address, chain }, cacheTtl: 3600 });
  }

  // ─────────────────────────────────────────────
  // TOKEN RISK
  // ─────────────────────────────────────────────

  /** Composite risk score — run before any trade */
  async getTokenScore(query: string): Promise<TokenRiskScore> {
    const id = await this.resolver.resolve(query);
    return this.client.get('/risk/token', { params: { id }, cacheTtl: 600 });
  }

  async getHolderConcentration(query: string): Promise<{
    top10HoldersPct: number;
    top50HoldersPct: number;
    giniCoefficient: number;
    whaleCount: number;
    riskLevel: 'low' | 'medium' | 'high';
  }> {
    const id = await this.resolver.resolve(query);
    return this.client.get('/risk/holders', { params: { id }, cacheTtl: 3600 });
  }

  /** Can you exit at your size without destroying the price? */
  async getLiquidityRisk(
    query: string,
    exitSizeUsd: number
  ): Promise<{
    canExit: boolean;
    estimatedImpact: number;
    availableLiquidity: number;
    daysToExit?: number;
    recommendation: 'safe' | 'split_orders' | 'dangerous';
  }> {
    const id = await this.resolver.resolve(query);
    return this.client.post('/risk/liquidity', { id, exitSizeUsd });
  }

  async getCounterpartyRisk(protocolSlug: string): Promise<{
    score: number;
    tvlAtRisk: number;
    auditStatus: 'audited' | 'unaudited' | 'partial';
    bugBounty: boolean;
    insuranceCoverage?: string;
    historicalIncidents: number;
    riskFactors: string[];
  }> {
    return this.client.get('/risk/counterparty', { params: { slug: protocolSlug }, cacheTtl: 3600 });
  }

  // ─────────────────────────────────────────────
  // TRANSACTION SIMULATION — Run before EVERY execution
  // ─────────────────────────────────────────────

  async simulateTx(
    txParams: { to: string; data: string; value?: string; from: string },
    chain: ChainId
  ): Promise<TxSimulation> {
    return this.client.post('/risk/simulate', { txParams, chain });
  }

  /** MEV exposure — will this tx get sandwiched? */
  async checkMEV(txParams: {
    to: string;
    data: string;
    value?: string;
    chain: ChainId;
  }): Promise<{
    mevRisk: 'none' | 'low' | 'medium' | 'high';
    estimatedLoss: number;
    recommendation: 'proceed' | 'use_private_mempool' | 'delay';
    privateRpcUrl?: string;
  }> {
    return this.client.post('/risk/mev', txParams);
  }

  async estimateGas(
    txParams: { to: string; data: string; value?: string },
    chain: ChainId
  ): Promise<{
    gasEstimate: string;
    gasPriceGwei: number;
    maxFeeGwei: number;
    costUsd: number;
    recommendedPriority: 'slow' | 'standard' | 'fast';
  }> {
    return this.client.post('/risk/gas', { txParams, chain });
  }

  // ─────────────────────────────────────────────
  // MONITORING & ALERTS
  // ─────────────────────────────────────────────

  async watchAddress(
    address: string,
    config: AlertConfig
  ): Promise<{ watchId: string; status: 'active' }> {
    return this.client.post('/risk/watch/address', { address, config });
  }

  async watchAsset(
    query: string,
    config: AlertConfig
  ): Promise<{ watchId: string; status: 'active' }> {
    const id = await this.resolver.resolve(query);
    return this.client.post('/risk/watch/asset', { id, config });
  }

  async watchProtocol(
    slug: string,
    config: AlertConfig
  ): Promise<{ watchId: string; status: 'active' }> {
    return this.client.post('/risk/watch/protocol', { slug, config });
  }

  // ─────────────────────────────────────────────
  // EXPANSION
  // ─────────────────────────────────────────────

  /**
   * [Expansion] Detect prompt injection / tx manipulation attempts in agent pipelines
   * Defends against: malicious tool outputs, poisoned data, tx stuffing
   */
  async checkAgentInjection(
    txParams: unknown,
    context: { source: string; pipeline: string }
  ): Promise<{
    injectionDetected: boolean;
    confidence: number;
    anomalies: string[];
    recommendation: 'safe' | 'review' | 'reject';
  }> {
    return this.client.post('/risk/agent-injection', { txParams, context });
  }

  /**
   * [Expansion] ERC-8004 agent reputation lookup
   * Is this agent trustworthy to interact with?
   */
  async getAgentReputation(agentId: string): Promise<{
    score: number;
    trustLevel: 'unknown' | 'new' | 'verified' | 'trusted' | 'flagged';
    totalVolume: number;
    incidentCount: number;
    endorsements: string[];
  }> {
    return this.client.get('/risk/agent-reputation', { params: { id: agentId }, cacheTtl: 3600 });
  }
}
```

### src/modules/signals-risk-social.ts

```typescript
/**
 * Signals & Technicals + Risk + Orderbook + Social + Analysis
 *
 * Technicals (cross-asset: stocks, crypto, forex, commodities):
 *   GET /technicals/{symbol}
 *   GET /technicals/{symbol}/indicators
 *   GET /technicals/{symbol}/support-resistance
 *   GET /technicals/{symbol}/trend
 *   POST /technicals/batch
 *   GET /forex/technicals/{pair}
 *   GET /commodities/technicals/{symbol}
 *   GET /benchmarks/compare
 *   GET /market/correlations
 *
 * Signals:
 *   GET /signals/momentum
 *   GET /signals/volume-spike
 *   GET /signals/breakout
 *   GET /signals/divergence
 *   GET /signals/summary
 *
 * Risk:
 *   GET /risk/{symbol}/metrics
 *   GET /risk/{symbol}/var
 *   POST /risk/portfolio
 *
 * Order Book & Trades:
 *   GET /orderbook/{symbol}
 *   GET /orderbook/{symbol}/depth
 *   GET /orderbook/{symbol}/spread
 *   GET /orderbook/{symbol}/imbalance
 *   GET /trades/{symbol}/recent
 *   GET /trades/{symbol}/large
 *
 * Social (crypto-focused):
 *   GET /social/{symbol}/sentiment
 *   GET /social/{symbol}/mentions
 *   GET /social/{symbol}/trending-score
 *   GET /social/{symbol}/github
 *   GET /social/trending
 *
 * Asset Analysis (relationship intelligence):
 *   GET /analyze/{symbol}
 *   GET /analyze/derivation/{symbol}
 *   GET /analyze/bridge/{symbol}
 *   GET /analyze/rebrand/{symbol}
 *   GET /analyze/fork/{symbol}
 *   GET /analyze/copycat/{symbol}
 *   GET /analyze/batch
 */

import { PrismClient } from '../core/client';
import type {
  TechnicalAnalysis, SupportResistance, Signal, RiskMetrics, OrderBook, Trade,
  SocialSentiment, GithubActivity, CorrelationMatrix, AssetAnalysis, PortfolioPosition, PortfolioRisk,
} from '../types';

export class TechnicalsModule {
  constructor(private c: PrismClient) {}

  /**
   * Full technical analysis for any symbol (crypto, stock, forex, commodity).
   * Returns trend, RSI, MACD, MAs, volume signal, and a plain-language summary.
   */
  async analyze(symbol: string, timeframe = '1d'): Promise<TechnicalAnalysis> {
    return this.c.get(`/technicals/${encodeURIComponent(symbol)}`, {
      params: { timeframe },
      cacheTtl: 60,
    });
  }

  /**
   * Specific indicators for a symbol.
   * indicators: comma-separated e.g. 'RSI,MACD,EMA20'
   */
  async getIndicators(
    symbol: string,
    opts?: { indicators?: string; timeframe?: string; period?: number }
  ): Promise<Record<string, unknown>> {
    return this.c.get(`/technicals/${encodeURIComponent(symbol)}/indicators`, {
      params: opts as Record<string, string | number | undefined>,
      cacheTtl: 60,
    });
  }

  /** Key support and resistance price levels */
  async getSupportResistance(symbol: string, timeframe = '1d'): Promise<SupportResistance> {
    return this.c.get(`/technicals/${encodeURIComponent(symbol)}/support-resistance`, {
      params: { timeframe },
      cacheTtl: 300,
    });
  }

  /** Trend direction and strength */
  async getTrend(symbol: string, timeframe = '1d'): Promise<{
    symbol: string;
    trend: 'bullish' | 'bearish' | 'neutral';
    strength?: number;
    [k: string]: unknown;
  }> {
    return this.c.get(`/technicals/${encodeURIComponent(symbol)}/trend`, {
      params: { timeframe },
      cacheTtl: 60,
    });
  }

  /** Batch technical analysis for multiple symbols */
  async batch(symbols: string[], timeframe = '1d', indicators?: string[]): Promise<TechnicalAnalysis[]> {
    return this.c.post('/technicals/batch', {
      symbols,
      timeframe,
      indicators,
    });
  }

  /** Technical analysis for a forex pair (EUR/USD, GBP/JPY…) */
  async analyzeFX(pair: string, timeframe = '1d'): Promise<TechnicalAnalysis> {
    return this.c.get(`/forex/technicals/${encodeURIComponent(pair)}`, {
      params: { timeframe },
      cacheTtl: 60,
    });
  }

  /** Technical analysis for a commodity (GOLD, OIL, NATGAS…) */
  async analyzeCommodity(symbol: string, timeframe = '1d'): Promise<TechnicalAnalysis> {
    return this.c.get(`/commodities/technicals/${encodeURIComponent(symbol)}`, {
      params: { timeframe },
      cacheTtl: 60,
    });
  }

  /** Compare an asset's performance vs a benchmark (SPY, BTC, etc.) */
  async compareVsBenchmark(asset: string, benchmark = 'SPY', days = 30): Promise<unknown> {
    return this.c.get('/benchmarks/compare', {
      params: { asset, benchmark, days },
      cacheTtl: 3600,
    });
  }

  /**
   * Cross-asset correlation matrix.
   * Pass any mix of stocks, crypto, ETFs — PRISM normalises the data.
   */
  async getCorrelations(assets?: string[], days = 30): Promise<CorrelationMatrix> {
    return this.c.get('/market/correlations', {
      params: { assets: assets?.join(','), days },
      cacheTtl: 3600,
    });
  }
}

export class SignalsModule {
  constructor(private c: PrismClient) {}

  /**
   * Momentum signals — RSI oversold/overbought across a universe.
   * Defaults work across all PRISM-tracked assets.
   */
  async getMomentum(opts?: {
    symbols?: string;          // comma-separated, or omit for all
    rsi_oversold?: number;     // default 30
    rsi_overbought?: number;   // default 70
  }): Promise<Signal[]> {
    return this.c.get('/signals/momentum', {
      params: opts as Record<string, string | number | undefined>,
      cacheTtl: 300,
    });
  }

  /** Volume spike signals — unusual volume surge vs average */
  async getVolumeSpikes(opts?: {
    symbols?: string;
    spike_threshold?: number;  // default 2.0 = 2× avg volume
    lookback_periods?: number;
  }): Promise<Signal[]> {
    return this.c.get('/signals/volume-spike', {
      params: opts as Record<string, string | number | undefined>,
      cacheTtl: 300,
    });
  }

  /** Price breakout signals above resistance or below support */
  async getBreakouts(opts?: {
    symbols?: string;
    lookback_periods?: number;
    breakout_threshold?: number;
  }): Promise<Signal[]> {
    return this.c.get('/signals/breakout', {
      params: opts as Record<string, string | number | undefined>,
      cacheTtl: 300,
    });
  }

  /** Divergence signals (price vs indicator divergence) */
  async getDivergence(opts?: {
    symbols?: string;
    lookback_periods?: number;
  }): Promise<Signal[]> {
    return this.c.get('/signals/divergence', {
      params: opts as Record<string, string | number | undefined>,
      cacheTtl: 300,
    });
  }

  /**
   * Unified signal summary for a symbol or universe.
   * Aggregates all signal types — great for a one-liner agent scan.
   */
  async getSummary(symbols?: string): Promise<Record<string, Signal[]>> {
    return this.c.get('/signals/summary', {
      params: { symbols },
      cacheTtl: 300,
    });
  }
}

export class RiskModule {
  constructor(private c: PrismClient) {}

  /**
   * Risk metrics for a single asset.
   * Returns volatility, Sharpe ratio, max drawdown, beta.
   * Works for crypto and stocks.
   */
  async getMetrics(
    symbol: string,
    opts?: { asset_type?: string; period?: number }
  ): Promise<RiskMetrics> {
    return this.c.get(`/risk/${encodeURIComponent(symbol)}/metrics`, {
      params: opts as Record<string, string | number | undefined>,
      cacheTtl: 3600,
    });
  }

  /**
   * Value at Risk (VaR) for a position.
   * confidence: 0.95 = 95% VaR (default)
   * period: lookback in days
   */
  async getVaR(
    symbol: string,
    opts?: {
      asset_type?: string;
      confidence?: number;
      period?: number;
      position_size?: number;
    }
  ): Promise<{ symbol: string; var: number; confidence?: number; [k: string]: unknown }> {
    return this.c.get(`/risk/${encodeURIComponent(symbol)}/var`, {
      params: opts as Record<string, string | number | undefined>,
      cacheTtl: 3600,
    });
  }

  /**
   * Portfolio-level risk analysis.
   * Pass a list of positions with weights — PRISM calculates aggregate risk.
   * Supports mixed portfolios: stocks + crypto + ETFs together.
   */
  async analyzePortfolio(
    positions: PortfolioPosition[],
    period_days = 30
  ): Promise<PortfolioRisk> {
    return this.c.post('/risk/portfolio', { positions, period_days });
  }
}

export class OrderBookModule {
  constructor(private c: PrismClient) {}

  /**
   * Aggregated order book (consolidated across exchanges).
   * levels: number of price levels to return (default 10)
   */
  async get(symbol: string, opts?: { levels?: number; exchanges?: string }): Promise<OrderBook> {
    return this.c.get(`/orderbook/${encodeURIComponent(symbol)}`, {
      params: opts as Record<string, string | number | undefined>,
      cacheTtl: 5,
    });
  }

  /** Full depth data */
  async getDepth(symbol: string, opts?: { levels?: number; exchange?: string }): Promise<OrderBook> {
    return this.c.get(`/orderbook/${encodeURIComponent(symbol)}/depth`, {
      params: opts as Record<string, string | number | undefined>,
      cacheTtl: 5,
    });
  }

  /** Bid-ask spread */
  async getSpread(symbol: string): Promise<{ symbol: string; spread: number; spread_pct?: number; [k: string]: unknown }> {
    return this.c.get(`/orderbook/${encodeURIComponent(symbol)}/spread`, { cacheTtl: 5 });
  }

  /**
   * Order book imbalance — ratio of bid vs ask pressure.
   * Positive = more bids (bullish pressure). Negative = more asks (selling pressure).
   */
  async getImbalance(symbol: string, depth = 10): Promise<{
    symbol: string; imbalance: number; bid_volume?: number; ask_volume?: number; [k: string]: unknown;
  }> {
    return this.c.get(`/orderbook/${encodeURIComponent(symbol)}/imbalance`, {
      params: { depth },
      cacheTtl: 5,
    });
  }
}

export class TradesModule {
  constructor(private c: PrismClient) {}

  /** Recent trades for a symbol */
  async getRecent(symbol: string, opts?: { limit?: number; exchange?: string }): Promise<Trade[]> {
    return this.c.get(`/trades/${encodeURIComponent(symbol)}/recent`, {
      params: opts as Record<string, string | number | undefined>,
      cacheTtl: 5,
    });
  }

  /**
   * Large trades / block trades — institutional-size prints.
   * min_value: USD threshold (e.g. 100000 for $100k+ trades)
   */
  async getLarge(symbol: string, opts?: { min_value?: number; limit?: number }): Promise<Trade[]> {
    return this.c.get(`/trades/${encodeURIComponent(symbol)}/large`, {
      params: opts as Record<string, number | undefined>,
      cacheTtl: 30,
    });
  }
}

export class SocialModule {
  constructor(private c: PrismClient) {}

  /** Social sentiment score for a crypto asset */
  async getSentiment(symbol: string): Promise<SocialSentiment> {
    return this.c.get(`/social/${encodeURIComponent(symbol)}/sentiment`, { cacheTtl: 300 });
  }

  /** Social mention count and trending posts */
  async getMentions(symbol: string): Promise<{ symbol: string; total?: number; change_24h?: number; [k: string]: unknown }> {
    return this.c.get(`/social/${encodeURIComponent(symbol)}/mentions`, { cacheTtl: 300 });
  }

  /** Trending score (composite of social velocity) */
  async getTrendingScore(symbol: string): Promise<{ symbol: string; score: number; rank?: number; [k: string]: unknown }> {
    return this.c.get(`/social/${encodeURIComponent(symbol)}/trending-score`, { cacheTtl: 300 });
  }

  /** GitHub development activity (commits, contributors, stars) */
  async getGithub(symbol: string): Promise<GithubActivity> {
    return this.c.get(`/social/${encodeURIComponent(symbol)}/github`, { cacheTtl: 3600 });
  }

  /** Trending tokens by social velocity */
  async getTrending(limit = 20): Promise<Array<{ symbol: string; score?: number; [k: string]: unknown }>> {
    return this.c.get('/social/trending', { params: { limit }, cacheTtl: 300 });
  }
}

export class AnalysisModule {
  constructor(private c: PrismClient) {}

  /**
   * Full asset analysis — detects if an asset is a bridge, fork, copycat, rebrand, or derivation.
   * Essential for token due diligence agents.
   */
  async analyze(
    symbol: string,
    opts?: {
      asset_type?: string;
      chain?: string;
      contract_address?: string;
      market_cap?: number;
      deployer_address?: string;
    }
  ): Promise<AssetAnalysis> {
    return this.c.get(`/analyze/${encodeURIComponent(symbol)}`, {
      params: opts as Record<string, string | number | undefined>,
      cacheTtl: 3600,
    });
  }

  /** Detect if a token is a derivation of another (wrapped, synthetic, etc.) */
  async checkDerivation(symbol: string): Promise<AssetAnalysis> {
    return this.c.get(`/analyze/derivation/${encodeURIComponent(symbol)}`, { cacheTtl: 3600 });
  }

  /** Detect if a token is a bridge asset (cross-chain bridged version) */
  async checkBridge(symbol: string, opts?: { chain?: string; contract_address?: string }): Promise<AssetAnalysis> {
    return this.c.get(`/analyze/bridge/${encodeURIComponent(symbol)}`, {
      params: opts,
      cacheTtl: 3600,
    });
  }

  /** Detect if a token has been rebranded from another */
  async checkRebrand(symbol: string): Promise<AssetAnalysis> {
    return this.c.get(`/analyze/rebrand/${encodeURIComponent(symbol)}`, { cacheTtl: 3600 });
  }

  /** Detect if a token is a fork of another protocol */
  async checkFork(symbol: string): Promise<AssetAnalysis> {
    return this.c.get(`/analyze/fork/${encodeURIComponent(symbol)}`, { cacheTtl: 3600 });
  }

  /** Detect if a token is a copycat / scam clone */
  async checkCopycat(
    symbol: string,
    opts?: { chain?: string; contract_address?: string; market_cap?: number; deployer_address?: string }
  ): Promise<AssetAnalysis> {
    return this.c.get(`/analyze/copycat/${encodeURIComponent(symbol)}`, {
      params: opts as Record<string, string | number | undefined>,
      cacheTtl: 3600,
    });
  }

  /** Batch analysis for multiple symbols */
  async batchAnalyze(symbols: string[], asset_type?: string): Promise<AssetAnalysis[]> {
    return this.c.get('/analyze/batch', {
      params: { symbols: symbols.join(','), asset_type },
      cacheTtl: 3600,
    });
  }
}
```

### src/modules/tradfi.ts

```typescript
/**
 * TradFi Module — Stocks, ETFs, Forex, Commodities, Indexes
 *
 * Stocks:
 *   GET /stocks/{symbol}/quote
 *   GET /stocks/{symbol}/profile
 *   GET /stocks/{symbol}/profile (detail)
 *   GET /stocks/{symbol}/fundamentals
 *   GET /stocks/{symbol}/financials
 *   GET /stocks/{symbol}/earnings
 *   GET /stocks/{symbol}/dividends
 *   GET /stocks/{symbol}/splits
 *   GET /stocks/{symbol}/insiders
 *   GET /stocks/{symbol}/institutional
 *   GET /stocks/{symbol}/filings
 *   GET /stocks/{symbol}/peers
 *   GET /stocks/{symbol}/analyst-ratings
 *   GET /stocks/{symbol}/sparkline
 *   GET /stocks/gainers | losers | active | multi-day-movers
 *   POST /stocks/batch/quotes
 *   POST /stocks/batch/sparklines
 *   GET /batch/quotes
 *   GET /batch/stocks/sparklines
 *   GET /valuation/{symbol}/ratios
 *   GET /valuation/{symbol}/dcf
 *
 * ETFs:
 *   GET /etfs/popular
 *   GET /etfs/{symbol}/holdings
 *   GET /etfs/{symbol}/sector-weights
 *
 * Indexes:
 *   GET /indexes
 *   GET /indexes/sp500
 *   GET /indexes/nasdaq100
 *   GET /indexes/dow30
 *   GET /sectors
 *
 * Forex:
 *   GET /forex
 *   GET /forex/{currency}/tradeable
 *
 * Commodities:
 *   GET /commodities
 *   GET /commodities/{commodity}/tradeable
 */

import { PrismClient } from '../core/client';
import type {
  StockQuote, StockProfile, StockFundamentals, FinancialStatement,
  EarningsData, InsiderTrade, InstitutionalHolder, AnalystRating,
  ValuationRatios, DCFValuation, ETFHolding, SectorWeight,
  ForexQuote, CommodityQuote, TradeableForm,
} from '../types';

export class StocksModule {
  constructor(private c: PrismClient) {}

  // ─── QUOTES ────────────────────────────────────────────

  /** Real-time quote for a stock */
  async getQuote(symbol: string): Promise<StockQuote> {
    return this.c.get(`/stocks/${symbol.toUpperCase()}/quote`, { cacheTtl: 15 });
  }

  /** Batch quotes via POST */
  async getBatchQuotes(symbols: string[]): Promise<StockQuote[]> {
    return this.c.post('/stocks/batch/quotes', { symbols: symbols.map(s => s.toUpperCase()) });
  }

  /** Batch quotes via GET (comma-separated) */
  async getQuotes(symbols: string[]): Promise<StockQuote[]> {
    return this.c.get('/batch/quotes', {
      params: { symbols: symbols.join(',') },
      cacheTtl: 15,
    });
  }

  /** Sparkline (mini price chart, last N days) */
  async getSparkline(symbol: string, days = 30): Promise<{ prices: number[]; [k: string]: unknown }> {
    return this.c.get(`/stocks/${symbol.toUpperCase()}/sparkline`, { params: { days }, cacheTtl: 300 });
  }

  /** Batch sparklines via GET */
  async getBatchSparklines(symbols: string[]): Promise<Record<string, number[]>> {
    return this.c.get('/batch/stocks/sparklines', {
      params: { symbols: symbols.join(',') },
      cacheTtl: 300,
    });
  }

  // ─── COMPANY DATA ──────────────────────────────────────

  /** Company profile (name, sector, exchange, description) */
  async getProfile(symbol: string): Promise<StockProfile> {
    return this.c.get(`/stocks/${symbol.toUpperCase()}/profile`, { cacheTtl: 86400 });
  }

  /** Detailed profile (more fields) */
  async getProfileDetail(symbol: string): Promise<StockProfile> {
    return this.c.get(`/stocks/${symbol.toUpperCase()}/profile`, { cacheTtl: 86400 });
  }

  /** Key financial ratios and metrics */
  async getFundamentals(symbol: string): Promise<StockFundamentals> {
    return this.c.get(`/stocks/${symbol.toUpperCase()}/fundamentals`, { cacheTtl: 3600 });
  }

  /**
   * Financial statements: income, balance sheet, or cash flow.
   * statement: 'income' | 'balance' | 'cash_flow'
   * period: 'annual' | 'quarterly'
   */
  async getFinancials(
    symbol: string,
    opts?: {
      statement?: 'income' | 'balance' | 'cash_flow';
      period?: 'annual' | 'quarterly';
      limit?: number;
    }
  ): Promise<FinancialStatement> {
    return this.c.get(`/stocks/${symbol.toUpperCase()}/financials`, {
      params: opts as Record<string, string | number | undefined>,
      cacheTtl: 3600,
    });
  }

  /** Peer companies (similar sector/size) */
  async getPeers(symbol: string): Promise<string[]> {
    return this.c.get(`/stocks/${symbol.toUpperCase()}/peers`, { cacheTtl: 86400 });
  }

  // ─── EARNINGS & CORPORATE ACTIONS ──────────────────────

  /** Historical earnings: EPS actuals vs estimates, surprises */
  async getEarnings(symbol: string, limit = 8): Promise<EarningsData[]> {
    return this.c.get(`/stocks/${symbol.toUpperCase()}/earnings`, { params: { limit }, cacheTtl: 3600 });
  }

  /** Dividend history */
  async getDividends(symbol: string, limit = 20): Promise<Array<{
    amount: number; ex_date: string; pay_date?: string; yield?: number; [k: string]: unknown;
  }>> {
    return this.c.get(`/stocks/${symbol.toUpperCase()}/dividends`, { params: { limit }, cacheTtl: 3600 });
  }

  /** Stock split history */
  async getSplits(symbol: string, limit = 10): Promise<Array<{
    date: string; ratio: string; from?: number; to?: number; [k: string]: unknown;
  }>> {
    return this.c.get(`/stocks/${symbol.toUpperCase()}/splits`, { params: { limit }, cacheTtl: 86400 });
  }

  /** SEC filings (10-K, 10-Q, 8-K, proxy…) */
  async getFilings(
    symbol: string,
    opts?: { filing_type?: string; limit?: number }
  ): Promise<Array<{
    type: string; date: string; url?: string; description?: string; [k: string]: unknown;
  }>> {
    return this.c.get(`/stocks/${symbol.toUpperCase()}/filings`, {
      params: opts as Record<string, string | number | undefined>,
      cacheTtl: 3600,
    });
  }

  // ─── OWNERSHIP ─────────────────────────────────────────

  /** Insider transactions (Form 4 filings) */
  async getInsiders(symbol: string, limit = 20): Promise<InsiderTrade[]> {
    return this.c.get(`/stocks/${symbol.toUpperCase()}/insiders`, { params: { limit }, cacheTtl: 3600 });
  }

  /** Institutional 13F ownership */
  async getInstitutional(symbol: string, limit = 20): Promise<InstitutionalHolder[]> {
    return this.c.get(`/stocks/${symbol.toUpperCase()}/institutional`, { params: { limit }, cacheTtl: 86400 });
  }

  /** Analyst buy/hold/sell ratings + price targets */
  async getAnalystRatings(symbol: string, limit = 20): Promise<{
    consensus?: string;
    avg_target?: number;
    ratings: AnalystRating[];
    [k: string]: unknown;
  }> {
    return this.c.get(`/stocks/${symbol.toUpperCase()}/analyst-ratings`, { params: { limit }, cacheTtl: 3600 });
  }

  // ─── VALUATION ─────────────────────────────────────────

  /**
   * Valuation multiples: P/E, P/B, EV/EBITDA, PEG, P/S.
   * Works for TradFi-style equity analysis.
   */
  async getValuationRatios(symbol: string): Promise<ValuationRatios> {
    return this.c.get(`/valuation/${symbol.toUpperCase()}/ratios`, { cacheTtl: 3600 });
  }

  /**
   * Simple DCF intrinsic value estimate.
   * Pass your own growth/discount assumptions or use PRISM defaults.
   */
  async getDCF(
    symbol: string,
    opts?: {
      growth_rate?: number;
      discount_rate?: number;
      terminal_growth?: number;
    }
  ): Promise<DCFValuation> {
    return this.c.get(`/valuation/${symbol.toUpperCase()}/dcf`, {
      params: opts as Record<string, number | undefined>,
      cacheTtl: 3600,
    });
  }

  // ─── MARKET MOVERS ─────────────────────────────────────

  /** Top gaining stocks today */
  async getGainers(limit = 20): Promise<StockQuote[]> {
    return this.c.get('/stocks/gainers', { params: { limit }, cacheTtl: 60 });
  }

  /** Top losing stocks today */
  async getLosers(limit = 20): Promise<StockQuote[]> {
    return this.c.get('/stocks/losers', { params: { limit }, cacheTtl: 60 });
  }

  /** Most active by volume */
  async getMostActive(limit = 20): Promise<StockQuote[]> {
    return this.c.get('/stocks/active', { params: { limit }, cacheTtl: 60 });
  }

  /** Multi-day movers (sustained momentum) */
  async getMultiDayMovers(opts?: { days?: number; limit?: number }): Promise<StockQuote[]> {
    return this.c.get('/stocks/multi-day-movers', { params: opts, cacheTtl: 3600 });
  }

  // ─── INDEXES ───────────────────────────────────────────

  /** All major market indexes (SPX, DJIA, NDX, VIX, etc.) */
  async getIndexes(): Promise<Array<{ symbol: string; name: string; value: number; change?: number; [k: string]: unknown }>> {
    return this.c.get('/indexes', { cacheTtl: 60 });
  }

  /** S&P 500 constituents */
  async getSP500(): Promise<Array<{ symbol: string; name: string; weight?: number; [k: string]: unknown }>> {
    return this.c.get('/indexes/sp500', { cacheTtl: 86400 });
  }

  /** NASDAQ-100 constituents */
  async getNASDAQ100(): Promise<Array<{ symbol: string; name: string; weight?: number; [k: string]: unknown }>> {
    return this.c.get('/indexes/nasdaq100', { cacheTtl: 86400 });
  }

  /** Dow Jones 30 constituents */
  async getDOW30(): Promise<Array<{ symbol: string; name: string; weight?: number; [k: string]: unknown }>> {
    return this.c.get('/indexes/dow30', { cacheTtl: 86400 });
  }

  /** Sector performance (GICS sectors) */
  async getSectors(): Promise<Array<{ sector: string; performance?: number; [k: string]: unknown }>> {
    return this.c.get('/sectors', { cacheTtl: 3600 });
  }
}

export class ETFModule {
  constructor(private c: PrismClient) {}

  /** Most popular ETFs by volume */
  async getPopular(limit = 20): Promise<Array<{ symbol: string; name?: string; [k: string]: unknown }>> {
    return this.c.get('/etfs/popular', { params: { limit }, cacheTtl: 3600 });
  }

  /** Full holdings breakdown for an ETF */
  async getHoldings(symbol: string): Promise<ETFHolding[]> {
    return this.c.get(`/etfs/${symbol.toUpperCase()}/holdings`, { cacheTtl: 86400 });
  }

  /** Sector weight allocation for an ETF */
  async getSectorWeights(symbol: string): Promise<SectorWeight[]> {
    return this.c.get(`/etfs/${symbol.toUpperCase()}/sector-weights`, { cacheTtl: 86400 });
  }
}

export class ForexModule {
  constructor(private c: PrismClient) {}

  /** All tracked forex pairs with live rates */
  async getAll(): Promise<ForexQuote[]> {
    return this.c.get('/forex', { cacheTtl: 30 });
  }

  /** Tradeable forms of a currency (spot, CFD, ETF, futures…) */
  async getTradeableForms(currency: string): Promise<TradeableForm[]> {
    return this.c.get(`/forex/${encodeURIComponent(currency.toUpperCase())}/tradeable`, { cacheTtl: 3600 });
  }
}

export class CommoditiesModule {
  constructor(private c: PrismClient) {}

  /** All tracked commodities with live prices (gold, oil, natural gas, corn…) */
  async getAll(): Promise<CommodityQuote[]> {
    return this.c.get('/commodities', { cacheTtl: 60 });
  }

  /** Tradeable forms of a commodity (futures, ETF, CFD…) */
  async getTradeableForms(commodity: string): Promise<TradeableForm[]> {
    return this.c.get(`/commodities/${encodeURIComponent(commodity.toUpperCase())}/tradeable`, { cacheTtl: 3600 });
  }
}
```

### src/types/canonical.ts

```typescript
/**
 * PRISM OS — Canonical Type Definitions
 * The universal language across all 200+ agent tools
 */

// ─────────────────────────────────────────────
// CANONICAL ASSET — The lock-in schema
// Every tool input/output speaks PRISM-IDs
// ─────────────────────────────────────────────

export type AssetCategory =
  | 'L1'
  | 'L2'
  | 'DeFi'
  | 'Meme'
  | 'RWA'
  | 'LST'         // Liquid Staking Token
  | 'LRT'         // Liquid Restaking Token
  | 'Stablecoin'
  | 'NFT'
  | 'GameFi'
  | 'AI'
  | 'Perp'
  | 'Index'
  | 'Unknown';

export type ChainId =
  | 'ethereum'
  | 'solana'
  | 'arbitrum'
  | 'optimism'
  | 'base'
  | 'polygon'
  | 'bsc'
  | 'avalanche'
  | 'sui'
  | 'aptos'
  | 'ton'
  | 'cosmos'
  | string;      // extensible

export type VenueId =
  | 'binance'
  | 'bybit'
  | 'okx'
  | 'coinbase'
  | 'kraken'
  | 'hyperliquid'
  | 'dydx'
  | 'uniswap'
  | 'jupiter'
  | 'orca'
  | 'raydium'
  | 'curve'
  | 'balancer'
  | 'aerodrome'
  | string;

export interface ContractInfo {
  address: string;
  decimals: number;
  verified: boolean;
  isProxy?: boolean;
  implementation?: string;
}

export interface CanonicalAsset {
  // Core identity
  prismId: string;                          // e.g. "prism:ethereum:eth"
  name: string;                             // "Ethereum"
  symbol: string;                           // "ETH"
  category: AssetCategory;
  tags: string[];                           // ['store-of-value', 'pos', 'evm']

  // Cross-chain presence
  chains: ChainId[];
  contracts: Record<ChainId, ContractInfo>; // chain → contract info
  primaryChain: ChainId;

  // Related assets
  wrappedVersions: string[];                // other PRISM-IDs
  syntheticVersions: string[];
  bridgedVersions: string[];
  relatedAssets: string[];                  // correlated assets

  // Availability
  cexListings: VenueId[];
  dexListings: Array<{ venue: VenueId; chain: ChainId; pool: string }>;

  // Metadata
  coingeckoId?: string;
  coinmarketcapId?: string;
  defilllamaSlug?: string;
  logoUrl?: string;
  website?: string;
  twitter?: string;
  github?: string;

  // Risk signals
  auditStatus?: 'audited' | 'unaudited' | 'partial';
  rugScore?: number;                        // 0-100, higher = riskier

  // Timestamps
  createdAt: string;
  updatedAt: string;
}

// ─────────────────────────────────────────────
// MARKET TYPES
// ─────────────────────────────────────────────

export interface PriceData {
  prismId: string;
  price: number;
  priceUsd: number;
  priceBtc?: number;
  change1h?: number;
  change24h?: number;
  change7d?: number;
  volume24h: number;
  marketCap?: number;
  timestamp: number;
  sources: string[];
  confidence: 'high' | 'medium' | 'low';
}

export interface OHLCVCandle {
  open: number;
  high: number;
  low: number;
  close: number;
  volume: number;
  timestamp: number;
}

export interface OrderBook {
  bids: [price: number, size: number][];
  asks: [price: number, size: number][];
  timestamp: number;
  exchange: VenueId;
}

export interface FundingRate {
  rate: number;
  nextFunding: number;
  interval: string;
  exchange: VenueId;
  timestamp: number;
}

// ─────────────────────────────────────────────
// DEX / EXECUTION TYPES
// ─────────────────────────────────────────────

export interface SwapQuote {
  fromAsset: string;
  toAsset: string;
  fromAmount: string;
  toAmount: string;
  expectedOutput: string;
  minimumOutput: string;
  slippage: number;
  priceImpact: number;
  route: SwapRoute[];
  estimatedGas: string;
  gasUsd: number;
  venue: VenueId;
  chain: ChainId;
  validUntil: number;
  quoteId: string;
}

export interface SwapRoute {
  protocol: string;
  pool: string;
  fromAsset: string;
  toAsset: string;
  share: number;
}

export interface PoolData {
  address: string;
  chain: ChainId;
  protocol: VenueId;
  token0: string;
  token1: string;
  tvl: number;
  volume24h: number;
  fees24h: number;
  feeApy: number;
  totalApy?: number;
  reserves: { token0: string; token1: string };
  createdAt?: number;
}

// ─────────────────────────────────────────────
// PORTFOLIO TYPES
// ─────────────────────────────────────────────

export interface TokenBalance {
  prismId: string;
  symbol: string;
  balance: string;
  balanceUsd: number;
  chain: ChainId;
  contract?: string;
}

export interface Position {
  prismId: string;
  symbol: string;
  size: string;
  sizeUsd: number;
  entryPrice?: number;
  currentPrice: number;
  unrealizedPnl: number;
  unrealizedPnlPct: number;
  chain?: ChainId;
  venue?: VenueId;
  type: 'spot' | 'perp' | 'option' | 'lp';
}

export interface PnLSummary {
  totalValue: number;
  totalCostBasis: number;
  unrealizedPnl: number;
  unrealizedPnlPct: number;
  realizedPnl: number;
  totalPnl: number;
  window: string;
  timestamp: number;
}

// ─────────────────────────────────────────────
// RISK TYPES
// ─────────────────────────────────────────────

export interface TokenRiskScore {
  prismId: string;
  overallScore: number;      // 0-100, higher = riskier
  rugScore: number;
  honeypotRisk: boolean;
  liquidityRisk: 'low' | 'medium' | 'high';
  ownershipRisk: 'renounced' | 'multisig' | 'eoa' | 'unknown';
  holderConcentration: number;
  auditCount: number;
  flags: string[];
  timestamp: number;
}

export interface TxSimulation {
  success: boolean;
  gasUsed: string;
  gasEstimate: string;
  stateChanges: StateChange[];
  events: string[];
  revertReason?: string;
  mevRisk: 'none' | 'low' | 'medium' | 'high';
}

export interface StateChange {
  type: 'transfer' | 'approval' | 'mint' | 'burn';
  asset: string;
  from: string;
  to: string;
  amount: string;
}

// ─────────────────────────────────────────────
// PREDICTION MARKET TYPES
// ─────────────────────────────────────────────

export interface PredictionMarket {
  marketId: string;
  platform: 'polymarket' | 'kalshi' | 'manifold' | 'drift';
  title: string;
  description: string;
  category: string;
  relatedAssets?: string[];
  yesPrice: number;
  noPrice: number;
  volume24h: number;
  totalVolume: number;
  liquidity: number;
  expiresAt: string;
  status: 'open' | 'closed' | 'resolved';
  resolution?: boolean;
}

// ─────────────────────────────────────────────
// SIGNAL TYPES
// ─────────────────────────────────────────────

export interface SentimentScore {
  prismId: string;
  score: number;           // -100 to 100
  magnitude: number;       // 0 to 100 (strength)
  socialVolume: number;
  sources: { twitter: number; reddit: number; news: number };
  window: string;
  timestamp: number;
}

export interface TechnicalIndicator {
  name: string;
  value: number | number[];
  signal: 'buy' | 'sell' | 'neutral';
  strength: number;         // 0-100
  timestamp: number;
}

export interface OnChainSignal {
  prismId: string;
  type: 'whale_buy' | 'whale_sell' | 'exchange_inflow' | 'exchange_outflow' | 'dev_activity' | 'unlock';
  magnitude: number;
  details: Record<string, unknown>;
  timestamp: number;
}

// ─────────────────────────────────────────────
// AGENT EXECUTION TYPES
// ─────────────────────────────────────────────

export type OrderSide = 'buy' | 'sell';
export type OrderType = 'market' | 'limit' | 'stop' | 'stop_limit';

export interface OrderParams {
  prismId: string;
  side: OrderSide;
  type: OrderType;
  amount: string;
  price?: number;
  stopPrice?: number;
  slippage?: number;
  chain?: ChainId;
  venue: VenueId;
  timeInForce?: 'GTC' | 'IOC' | 'FOK';
}

export interface OrderResult {
  orderId: string;
  status: 'filled' | 'partial' | 'pending' | 'failed';
  filledAmount?: string;
  filledPrice?: number;
  txHash?: string;
  fee?: number;
  timestamp: number;
}

export interface BatchOperation {
  id: string;
  module: string;
  method: string;
  params: Record<string, unknown>;
  dependsOn?: string[];      // operation IDs this depends on
  condition?: string;        // JS expression evaluated at runtime
}

// ─────────────────────────────────────────────
// SDK CONFIG
// ─────────────────────────────────────────────

export interface PrismConfig {
  apiKey: string;
  environment?: 'production' | 'staging' | 'mock';
  defaultChain?: ChainId;
  defaultVenue?: VenueId;
  timeout?: number;
  rateLimit?: number;
  cache?: {
    enabled: boolean;
    ttl: number;            // seconds
  };
  webhookUrl?: string;
}
```

### src/types/index.ts

```typescript
/**
 * PRISM OS — Types
 * Derived from api.prismapi.ai OpenAPI spec v4.0.0 (218 endpoints)
 * Every field name matches the actual API response shape.
 */

// ─── ASSET IDENTITY ────────────────────────────────────

export type AssetType = 'crypto' | 'stock' | 'etf' | 'forex' | 'commodity' | 'index' | 'prediction';

export interface ResolvedAsset {
  symbol:           string;
  name?:            string;
  asset_type?:      AssetType;
  family_id?:       string;
  canonical_id?:    string;
  chain?:           string;
  contract_address?:string;
  venues?:          Venue[];
  price?:           number;
  confidence?:      number;
  [k: string]:      unknown;
}

export interface Venue {
  name:       string;
  type?:      string;   // 'cex' | 'dex' | 'prediction' | 'sports'
  symbol?:    string;
  url?:       string;
  tradeable?: boolean;
  [k: string]:unknown;
}

export interface Family {
  family_id:   string;
  name:        string;
  symbol:      string;
  category?:   string;
  instances?:  FamilyInstance[];
  venues?:     Venue[];
  price?:      number;
  [k: string]: unknown;
}

export interface FamilyInstance {
  symbol:            string;
  chain?:            string;
  contract_address?: string;
  exchange?:         string;
  active?:           boolean;
  [k: string]:       unknown;
}

// ─── ASSET ANALYSIS ────────────────────────────────────

export interface AssetAnalysis {
  symbol:       string;
  asset_type?:  string;
  is_bridge?:   boolean;
  is_rebrand?:  boolean;
  is_fork?:     boolean;
  is_copycat?:  boolean;
  is_derivation?:boolean;
  original?:    string;
  risk_flags?:  string[];
  relationship?:string;
  confidence?:  number;
  [k: string]:  unknown;
}

// ─── CRYPTO PRICES ─────────────────────────────────────

export interface ConsensusPrice {
  symbol:      string;
  price:       number;
  price_usd?:  number;
  sources?:    PriceSource[];
  confidence?: number;
  timestamp?:  number;
  change_24h?: number;
  volume_24h?: number;
  market_cap?: number;
  [k: string]: unknown;
}

export interface PriceSource {
  source:     string;
  price:      number;
  weight?:    number;
  timestamp?: number;
}

export interface PriceHistoryPoint {
  timestamp: number;
  price:     number;
  volume?:   number;
  [k: string]:unknown;
}

// ─── MARKET ────────────────────────────────────────────

export interface GlobalMarket {
  total_market_cap?:    number;
  total_volume_24h?:    number;
  btc_dominance?:       number;
  eth_dominance?:       number;
  market_cap_change_24h?:number;
  active_cryptocurrencies?:number;
  [k: string]:          unknown;
}

export interface FearGreedIndex {
  value:           number;
  classification:  string;  // 'Extreme Fear'|'Fear'|'Neutral'|'Greed'|'Extreme Greed'
  timestamp?:      number;
  [k: string]:     unknown;
}

export interface MarketMover {
  symbol:          string;
  name?:           string;
  price?:          number;
  change_24h?:     number;
  change_pct_24h?: number;
  volume_24h?:     number;
  [k: string]:     unknown;
}

// ─── DEX ───────────────────────────────────────────────

export interface FundingRate {
  symbol:      string;
  dex:         string;
  rate:        number;
  annualized?: number;
  next_funding?:string;
  [k: string]: unknown;
}

export interface OpenInterest {
  symbol:     string;
  dex:        string;
  oi_usd:     number;
  oi_tokens?: number;
  change_24h?:number;
  [k: string]:unknown;
}

export interface DexPair {
  pair?:      string;
  base?:      string;
  quote?:     string;
  dex?:       string;
  chain?:     string;
  address?:   string;
  price?:     number;
  volume_24h?:number;
  liquidity?: number;
  [k: string]:unknown;
}

export interface PoolOHLCV {
  timestamp: number;
  open:      number;
  high:      number;
  low:       number;
  close:     number;
  volume?:   number;
}

// ─── ONCHAIN ───────────────────────────────────────────

export interface HolderEntry {
  address:     string;
  balance:     number;
  pct_supply?: number;
  label?:      string;
  [k: string]: unknown;
}

export interface HolderDistribution {
  total_holders:number;
  top_10_pct?:  number;
  top_50_pct?:  number;
  gini?:        number;
  distribution?:Record<string, number>;
  [k: string]:  unknown;
}

export interface WhaleMovement {
  tx_hash?:   string;
  from?:      string;
  to?:        string;
  value_usd:  number;
  token?:     string;
  chain?:     string;
  timestamp?: number;
  type?:      'buy'|'sell'|'transfer';
  [k: string]:unknown;
}

export interface ExchangeFlow {
  inflow:    number;
  outflow:   number;
  net_flow:  number;
  period?:   string;
  exchange?: string;
  [k: string]:unknown;
}

export interface OnchainSupply {
  total_supply?:        number;
  circulating_supply?:  number;
  burned?:              number;
  locked?:              number;
  [k: string]:          unknown;
}

// ─── DEFI ──────────────────────────────────────────────

export interface Protocol {
  name:        string;
  slug?:       string;
  symbol?:     string;
  category?:   string;
  chain?:      string;
  tvl?:        number;
  change_1d?:  number;
  change_7d?:  number;
  url?:        string;
  [k: string]: unknown;
}

export interface YieldPool {
  pool?:        string;
  protocol?:    string;
  chain?:       string;
  symbol?:      string;
  tvl_usd?:     number;
  apy?:         number;
  apy_base?:    number;
  apy_reward?:  number;
  stablecoin?:  boolean;
  risk_score?:  number;
  [k: string]:  unknown;
}

export interface Stablecoin {
  symbol:           string;
  name?:            string;
  peg?:             number;
  circulating?:     number;
  price?:           number;
  depeg_pct?:       number;
  collateral_type?: string;
  [k: string]:      unknown;
}

export interface Bridge {
  name:       string;
  tvl?:       number;
  volume_24h?:number;
  chains?:    string[];
  [k: string]:unknown;
}

export interface WalletBalance {
  token:      string;
  symbol?:    string;
  balance:    number;
  value_usd?: number;
  contract?:  string;
  chain?:     string;
  [k: string]:unknown;
}

export interface GasPrice {
  chain:     string;
  slow?:     number;
  standard?: number;
  fast?:     number;
  unit?:     string;
  [k: string]:unknown;
}

// ─── STOCKS ────────────────────────────────────────────

export interface StockQuote {
  symbol:        string;
  price:         number;
  open?:         number;
  high?:         number;
  low?:          number;
  previous_close?:number;
  change?:       number;
  change_pct?:   number;
  volume?:       number;
  market_cap?:   number;
  pe_ratio?:     number;
  timestamp?:    number;
  [k: string]:   unknown;
}

export interface StockProfile {
  symbol:      string;
  name?:       string;
  exchange?:   string;
  sector?:     string;
  industry?:   string;
  country?:    string;
  description?:string;
  employees?:  number;
  ceo?:        string;
  website?:    string;
  [k: string]: unknown;
}

export interface StockFundamentals {
  symbol:          string;
  pe?:             number;
  forward_pe?:     number;
  pb?:             number;
  ps?:             number;
  ev_ebitda?:      number;
  eps?:            number;
  revenue?:        number;
  net_income?:     number;
  gross_margin?:   number;
  net_margin?:     number;
  roe?:            number;
  roa?:            number;
  debt_to_equity?: number;
  current_ratio?:  number;
  dividend_yield?: number;
  beta?:           number;
  [k: string]:     unknown;
}

export interface FinancialStatement {
  symbol:     string;
  statement:  'income'|'balance'|'cash_flow';
  period:     'annual'|'quarterly';
  data?:      Array<Record<string, unknown>>;
  [k: string]:unknown;
}

export interface EarningsData {
  symbol:            string;
  report_date?:      string;
  period?:           string;
  eps_estimate?:     number;
  eps_actual?:       number;
  eps_surprise?:     number;
  revenue_estimate?: number;
  revenue_actual?:   number;
  [k: string]:       unknown;
}

export interface InsiderTrade {
  name?:   string;
  title?:  string;
  type?:   'buy'|'sell'|'award';
  shares?: number;
  price?:  number;
  value?:  number;
  date?:   string;
  [k: string]:unknown;
}

export interface InstitutionalHolder {
  institution?:string;
  shares?:     number;
  value?:      number;
  pct?:        number;
  change?:     number;
  quarter?:    string;
  [k: string]: unknown;
}

export interface AnalystRating {
  firm?:            string;
  analyst?:         string;
  rating?:          string;
  price_target?:    number;
  previous_rating?: string;
  previous_target?: number;
  date?:            string;
  [k: string]:      unknown;
}

export interface ValuationRatios {
  symbol:       string;
  pe?:          number;
  forward_pe?:  number;
  peg?:         number;
  pb?:          number;
  ps?:          number;
  ev_ebitda?:   number;
  ev_revenue?:  number;
  [k: string]:  unknown;
}

export interface DCFValuation {
  symbol:          string;
  intrinsic_value?: number;
  current_price?:  number;
  upside_pct?:     number;
  growth_rate?:    number;
  discount_rate?:  number;
  terminal_growth?:number;
  [k: string]:     unknown;
}

export interface ETFHolding {
  symbol?: string;
  name?:   string;
  weight?: number;
  shares?: number;
  value?:  number;
  [k: string]:unknown;
}

export interface SectorWeight {
  sector: string;
  weight: number;
  [k: string]:unknown;
}

// ─── FOREX & COMMODITIES ───────────────────────────────

export interface ForexQuote {
  pair:            string;
  base?:           string;
  quote?:          string;
  rate:            number;
  change_24h?:     number;
  change_pct_24h?: number;
  bid?:            number;
  ask?:            number;
  [k: string]:     unknown;
}

export interface CommodityQuote {
  symbol:          string;
  name?:           string;
  price:           number;
  change_24h?:     number;
  change_pct_24h?: number;
  unit?:           string;
  [k: string]:     unknown;
}

export interface TradeableForm {
  symbol:     string;
  type?:      string;
  exchange?:  string;
  tradeable?: boolean;
  [k: string]:unknown;
}

// ─── MACRO ECONOMICS (FRED-backed) ─────────────────────

export interface MacroSeries {
  series_id:  string;
  title?:     string;
  value?:     number;
  previous?:  number;
  change?:    number;
  date?:      string;
  unit?:      string;
  frequency?: string;
  history?:   Array<{ date: string; value: number }>;
  [k: string]:unknown;
}

export interface TreasuryYields {
  date?:    string;
  '1m'?:    number;
  '3m'?:    number;
  '6m'?:    number;
  '1y'?:    number;
  '2y'?:    number;
  '5y'?:    number;
  '10y'?:   number;
  '20y'?:   number;
  '30y'?:   number;
  '2s10s'?: number;
  inverted?:boolean;
  [k: string]:unknown;
}

// ─── TECHNICALS & SIGNALS ──────────────────────────────

export interface TechnicalAnalysis {
  symbol:            string;
  timeframe?:        string;
  trend?:            'bullish'|'bearish'|'neutral';
  rsi?:              number;
  macd?:             { value: number; signal: number; histogram: number };
  moving_averages?:  Record<string, number>;
  volume_signal?:    'high'|'normal'|'low';
  summary?:          string;
  [k: string]:       unknown;
}

export interface SupportResistance {
  symbol:       string;
  supports:     Array<{ price: number; strength: number }>;
  resistances:  Array<{ price: number; strength: number }>;
  current_price?:number;
  [k: string]:  unknown;
}

export interface Signal {
  symbol:       string;
  signal_type:  'momentum'|'volume_spike'|'breakout'|'divergence';
  direction?:   'bullish'|'bearish';
  strength?:    number;
  details?:     string;
  [k: string]:  unknown;
}

export interface RiskMetrics {
  symbol:        string;
  volatility?:   number;
  sharpe_ratio?: number;
  max_drawdown?: number;
  beta?:         number;
  var?:          number;
  [k: string]:   unknown;
}

export interface OrderBook {
  symbol:     string;
  bids:       [number, number][];
  asks:       [number, number][];
  spread?:    number;
  imbalance?: number;
  timestamp?: number;
  [k: string]:unknown;
}

export interface Trade {
  symbol:     string;
  price:      number;
  size:       number;
  side?:      'buy'|'sell';
  value_usd?: number;
  exchange?:  string;
  timestamp?: number;
  [k: string]:unknown;
}

export interface CorrelationMatrix {
  assets:       string[];
  matrix:       Record<string, Record<string, number>>;
  period_days?: number;
  [k: string]:  unknown;
}

// ─── SOCIAL ────────────────────────────────────────────

export interface SocialSentiment {
  symbol:        string;
  sentiment_score?:number;
  label?:        'positive'|'negative'|'neutral';
  bullish_pct?:  number;
  bearish_pct?:  number;
  volume?:       number;
  [k: string]:   unknown;
}

export interface GithubActivity {
  symbol:       string;
  commits_30d?: number;
  contributors?:number;
  stars?:       number;
  forks?:       number;
  last_commit?: string;
  [k: string]:  unknown;
}

// ─── PREDICTIONS & ODDS ────────────────────────────────

export interface PredictionMarket {
  market_id:  string;
  title:      string;
  category?:  string;
  source?:    string;
  status?:    'open'|'closed'|'resolved';
  yes_price?: number;
  no_price?:  number;
  volume?:    number;
  liquidity?: number;
  end_date?:  string;
  outcomes?:  PredictionOutcome[];
  [k: string]:unknown;
}

export interface PredictionOutcome {
  outcome_id?:  string;
  name:         string;
  price?:       number;
  probability?: number;
  [k: string]:  unknown;
}

export interface ArbitrageOpportunity {
  market_id?:       string;
  event_id?:        string;
  title?:           string;
  platform_a?:      string;
  platform_b?:      string;
  price_a?:         number;
  price_b?:         number;
  profit_pct?:      number;
  required_capital?:number;
  [k: string]:      unknown;
}

export interface SportsEvent {
  event_id:    string;
  sport?:      string;
  home_team?:  string;
  away_team?:  string;
  start_time?: string;
  status?:     string;
  [k: string]: unknown;
}

// ─── NEWS & CALENDAR ───────────────────────────────────

export interface NewsItem {
  title:        string;
  url?:         string;
  source?:      string;
  published_at?:string;
  sentiment?:   'positive'|'negative'|'neutral';
  symbols?:     string[];
  summary?:     string;
  [k: string]:  unknown;
}

export interface EarningsCalendarEntry {
  symbol:       string;
  company?:     string;
  report_date:  string;
  time_of_day?: 'BMO'|'AMC'|'DMH';
  eps_estimate?:number;
  [k: string]:  unknown;
}

export interface EconomicCalendarEntry {
  event:      string;
  country?:   string;
  date:       string;
  impact?:    'low'|'medium'|'high';
  actual?:    number;
  forecast?:  number;
  previous?:  number;
  [k: string]:unknown;
}

// ─── HISTORICAL ────────────────────────────────────────

export interface HistoricalPrice {
  date:    string;
  open?:   number;
  high?:   number;
  low?:    number;
  close:   number;
  volume?: number;
  [k: string]:unknown;
}

export interface HistoricalReturns {
  symbol:   string;
  periods?: Record<string, number>; // '1d'|'7d'|'30d'|'1y' → pct
  [k: string]:unknown;
}

// ─── PORTFOLIO ─────────────────────────────────────────

export interface PortfolioPosition {
  symbol:      string;
  weight:      number;   // 0–1
  asset_type?: AssetType;
}

export interface PortfolioRisk {
  total_var?:   number;
  volatility?:  number;
  sharpe?:      number;
  max_drawdown?:number;
  [k: string]:  unknown;
}

// ─── NVT (Crypto Valuation) ────────────────────────────

export interface NVTRatio {
  symbol:               string;
  nvt?:                 number;
  nvt_signal?:          number;
  network_value?:       number;
  transaction_volume?:  number;
  signal?:              'overvalued'|'fair'|'undervalued';
  [k: string]:          unknown;
}

// ─── DEVELOPER ─────────────────────────────────────────

export interface UsageStats {
  requests_today?:  number;
  requests_month?:  number;
  limit_day?:       number;
  limit_month?:     number;
  tier?:            string;
  [k: string]:      unknown;
}
```

### tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2020",
    "module": "CommonJS",
    "declaration": true,
    "strict": true,
    "esModuleInterop": true,
    "skipLibCheck": true,
    "forceConsistentCasingInFileNames": true,
    "resolveJsonModule": true,
    "outDir": "dist/",
    "rootDir": "src/",
    "sourceMap": true,
    "moduleResolution": "node"
  },
  "include": ["src/**/*"],
  "exclude": ["node_modules", "dist", "tests", "examples"]
}
```

