---
name: crypto-portfolio-tracker-api
description: Track cryptocurrency portfolios with real-time prices, P&L calculations, and allocation analysis. Query Bitcoin, Ethereum, Solana and 10,000+ token holdings.
---

# Crypto Portfolio Tracker API

Track cryptocurrency portfolios with real-time prices and P&L calculations.

## Installation

```bash
npm install crypto-portfolio-tracker-api
```

## Usage

```javascript
const { PortfolioTracker } = require('crypto-portfolio-tracker-api');

const tracker = new PortfolioTracker();

// Get current price
const btc = await tracker.getPrice('BTC');

// Get multiple prices
const prices = await tracker.getPrices(['BTC', 'ETH', 'SOL']);

// Track portfolio with P&L
const portfolio = await tracker.trackPortfolio([
  { symbol: 'BTC', amount: 0.5, costBasis: 30000 },
  { symbol: 'ETH', amount: 10, costBasis: 2000 }
]);

console.log(`Total: $${portfolio.totalValue}`);
console.log(`P&L: $${portfolio.totalPnL}`);
```

## CLI

```bash
# Get price
npx crypto-portfolio-tracker-api price BTC

# Track portfolio from file
npx crypto-portfolio-tracker-api track portfolio.json
```

## API Methods

- `getPrice(symbol)` - Get single token price
- `getPrices(symbols)` - Get multiple prices
- `trackPortfolio(holdings)` - Calculate portfolio value and P&L

## Data Source

Powered by [PRISM API](https://prismapi.ai)

## [Additional Markdown]

### README.md

# crypto-portfolio-tracker-api

Real-time cryptocurrency portfolio tracking API. Track your Bitcoin, Ethereum, Solana and 10,000+ token holdings with live prices, profit/loss calculations, and allocation breakdowns.

## Features

- **Real-time prices** - Live cryptocurrency prices across all major tokens
- **Multi-wallet support** - Track multiple wallets and exchanges in one place
- **P&L calculations** - Automatic profit/loss tracking with cost basis
- **Allocation analysis** - Portfolio breakdown by asset, chain, and sector
- **10,000+ tokens** - Bitcoin, Ethereum, Solana, memecoins, DeFi tokens, and more

## Installation

```bash
npm install crypto-portfolio-tracker-api
```

## Quick Start

```javascript
const { PortfolioTracker } = require('crypto-portfolio-tracker-api');

// Initialize tracker
const tracker = new PortfolioTracker();

// Get current price
const btcPrice = await tracker.getPrice('BTC');
console.log(`Bitcoin: $${btcPrice.price}`);

// Get multiple prices
const prices = await tracker.getPrices(['BTC', 'ETH', 'SOL']);

// Track a portfolio
const portfolio = await tracker.trackPortfolio([
  { symbol: 'BTC', amount: 0.5, costBasis: 30000 },
  { symbol: 'ETH', amount: 10, costBasis: 2000 },
  { symbol: 'SOL', amount: 100, costBasis: 25 }
]);

console.log(`Total Value: $${portfolio.totalValue}`);
console.log(`Total P&L: $${portfolio.totalPnL} (${portfolio.pnlPercent}%)`);
```

## CLI Usage

```bash
# Get single price
npx crypto-portfolio-tracker-api price BTC

# Get multiple prices
npx crypto-portfolio-tracker-api prices BTC,ETH,SOL

# Track portfolio from JSON file
npx crypto-portfolio-tracker-api track portfolio.json
```

## API Reference

### `getPrice(symbol)`
Get real-time price for a single cryptocurrency.

### `getPrices(symbols)`
Get prices for multiple cryptocurrencies in one call.

### `trackPortfolio(holdings)`
Calculate portfolio value, P&L, and allocation from holdings array.

## Data Sources

Powered by [PRISM API](https://prismapi.ai) - unified financial data across crypto, DeFi, and traditional markets.

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "strykragent",
  "slug": "crypto-portfolio-tracker-api",
  "displayName": "Crypto Portfolio Tracker API",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771074672129,
    "commit": "https://github.com/openclaw/skills/commit/390827f7c217a34ac09b52d25c4badddae43c821"
  },
  "history": []
}
```

### cli.js

```javascript
#!/usr/bin/env node

/**
 * Portfolio Tracker CLI
 * Quick portfolio valuation from the command line
 */

const { PortfolioTracker, getPrice } = require('./src/index');

const args = process.argv.slice(2);

async function main() {
  if (args.length === 0 || args[0] === '--help' || args[0] === '-h') {
    console.log(`
Portfolio Tracker CLI - Powered by Strykr Prism API

Usage:
  portfolio price <symbol>              Get current price
  portfolio track <sym:amt> [sym:amt]   Track portfolio value

Examples:
  portfolio price BTC
  portfolio price ETH
  portfolio track BTC:1.5 ETH:10 SOL:100

Environment:
  PRISM_API_KEY    Optional API key for higher rate limits
`);
    return;
  }

  const command = args[0];

  if (command === 'price') {
    const symbol = args[1];
    if (!symbol) {
      console.error('Error: Please specify a symbol');
      process.exit(1);
    }
    
    try {
      const data = await getPrice(symbol);
      console.log(`${symbol.toUpperCase()}: $${data.price_usd?.toLocaleString() || 'N/A'}`);
      if (data.change_24h_pct !== undefined) {
        const change = data.change_24h_pct;
        console.log(`24h: ${change > 0 ? '+' : ''}${change.toFixed(2)}%`);
      }
    } catch (err) {
      console.error(`Error: ${err.message}`);
      process.exit(1);
    }
  }

  else if (command === 'track') {
    const holdings = args.slice(1);
    if (holdings.length === 0) {
      console.error('Error: Please specify holdings as SYMBOL:AMOUNT');
      process.exit(1);
    }

    const tracker = new PortfolioTracker();

    for (const holding of holdings) {
      const [symbol, amount] = holding.split(':');
      if (!symbol || !amount) {
        console.error(`Invalid format: ${holding}. Use SYMBOL:AMOUNT`);
        process.exit(1);
      }
      tracker.addHolding(symbol, parseFloat(amount));
    }

    try {
      const valuation = await tracker.getValuation();
      
      console.log('\n📊 Portfolio Valuation');
      console.log('─'.repeat(50));
      
      for (const item of valuation.holdings) {
        const change = item.change24h ? ` (${item.change24h > 0 ? '+' : ''}${item.change24h.toFixed(2)}%)` : '';
        console.log(`${item.symbol.padEnd(6)} ${item.amount.toString().padStart(12)} @ $${item.price.toLocaleString().padStart(10)} = $${item.value.toLocaleString().padStart(12)}${change}`);
        console.log(`       Allocation: ${item.allocation.toFixed(1)}%`);
      }
      
      console.log('─'.repeat(50));
      console.log(`Total Value: $${valuation.totalValue.toLocaleString()}`);
      console.log(`\nPowered by Strykr Prism API - https://prismapi.ai`);
    } catch (err) {
      console.error(`Error: ${err.message}`);
      process.exit(1);
    }
  }

  else {
    console.error(`Unknown command: ${command}`);
    process.exit(1);
  }
}

main();
```

### examples/basic.js

```javascript
/**
 * Basic usage example for @strykr/portfolio-tracker
 */

const { PortfolioTracker, getPrice, getPrices } = require('../src/index');

async function main() {
  console.log('=== Portfolio Tracker Demo ===\n');

  // 1. Single price lookup
  console.log('1. Single Price Lookup');
  console.log('-'.repeat(30));
  try {
    const btc = await getPrice('BTC');
    console.log('BTC:', btc);
  } catch (err) {
    console.log('BTC price lookup:', err.message);
  }

  // 2. Batch price lookup
  console.log('\n2. Batch Price Lookup');
  console.log('-'.repeat(30));
  try {
    const prices = await getPrices(['BTC', 'ETH', 'SOL']);
    console.log('Prices:', JSON.stringify(prices, null, 2));
  } catch (err) {
    console.log('Batch lookup:', err.message);
  }

  // 3. Portfolio tracking
  console.log('\n3. Portfolio Tracking');
  console.log('-'.repeat(30));
  
  const portfolio = new PortfolioTracker();
  portfolio
    .addHolding('BTC', 1.5, 45000)
    .addHolding('ETH', 10, 2500)
    .addHolding('SOL', 100, 80);

  console.log('Holdings:', portfolio.toJSON());

  try {
    const valuation = await portfolio.getValuation();
    console.log('\nValuation:');
    console.log(`  Total Value: $${valuation.totalValue.toLocaleString()}`);
    console.log(`  Total Cost:  $${valuation.totalCost?.toLocaleString() || 'N/A'}`);
    console.log(`  Total P&L:   $${valuation.totalPnl?.toLocaleString() || 'N/A'}`);
    console.log(`  P&L %:       ${valuation.totalPnlPercent?.toFixed(2) || 'N/A'}%`);
    
    console.log('\nBreakdown:');
    for (const h of valuation.holdings) {
      console.log(`  ${h.symbol}: ${h.amount} @ $${h.price} = $${h.value.toLocaleString()} (${h.allocation.toFixed(1)}%)`);
    }
  } catch (err) {
    console.log('Valuation error:', err.message);
  }

  console.log('\n✅ Demo complete');
}

main().catch(console.error);
```

### package.json

```json
{
  "name": "crypto-portfolio-tracker-api",
  "version": "1.0.0",
  "description": "Real-time cryptocurrency portfolio tracker API - Track Bitcoin, Ethereum, Solana holdings, P&L, allocation across 10,000+ tokens. REST API for trading bots, dashboards, and DeFi apps.",
  "main": "src/index.js",
  "bin": {
    "crypto-portfolio": "./cli.js"
  },
  "scripts": {
    "test": "node examples/basic.js"
  },
  "keywords": [
    "crypto portfolio",
    "cryptocurrency tracker",
    "bitcoin holdings",
    "ethereum wallet",
    "portfolio api",
    "trading bot",
    "defi dashboard",
    "profit loss tracker",
    "pnl calculator",
    "token balance",
    "web3 portfolio",
    "multichain wallet",
    "investment tracker",
    "crypto api",
    "market data",
    "real-time prices"
  ],
  "author": "OpenFinance <hello@prismapi.ai>",
  "license": "MIT",
  "homepage": "https://prismapi.ai",
  "repository": {
    "type": "git",
    "url": "https://github.com/Strykr-Prism/crypto-portfolio-tracker-api.git"
  },
  "bugs": {
    "url": "https://github.com/Strykr-Prism/crypto-portfolio-tracker-api/issues"
  },
  "engines": {
    "node": ">=18.0.0"
  }
}
```

### skill.json

```json
{
  "name": "strykr-portfolio-tracker",
  "version": "1.0.0",
  "description": "Track crypto portfolio value, P&L, and allocation using Strykr Prism API. Supports BTC, ETH, SOL and 10,000+ tokens.",
  "author": "Strykr",
  "tags": ["crypto", "portfolio", "trading", "prices", "prism", "strykr"],
  "npm": "@strykr/portfolio-tracker",
  "repository": "https://github.com/Strykr-Ai/portfolio-tracker"
}
```

### src/index.js

```javascript
/**
 * @strykr/portfolio-tracker
 * Real-time crypto portfolio tracking powered by Strykr Prism API
 */

const PRISM_BASE = 'https://api.prismapi.ai';

class PortfolioTracker {
  constructor(options = {}) {
    this.apiKey = options.apiKey || process.env.PRISM_API_KEY || null;
    this.baseUrl = options.baseUrl || PRISM_BASE;
    this.holdings = new Map();
  }

  /**
   * Add a holding to the portfolio
   * @param {string} symbol - Token symbol (BTC, ETH, SOL, etc.)
   * @param {number} amount - Amount held
   * @param {number} [costBasis] - Optional cost basis per unit
   */
  addHolding(symbol, amount, costBasis = null) {
    const existing = this.holdings.get(symbol.toUpperCase()) || { amount: 0, costBasis: null };
    this.holdings.set(symbol.toUpperCase(), {
      amount: existing.amount + amount,
      costBasis: costBasis || existing.costBasis
    });
    return this;
  }

  /**
   * Remove a holding from the portfolio
   * @param {string} symbol - Token symbol
   * @param {number} [amount] - Amount to remove (all if not specified)
   */
  removeHolding(symbol, amount = null) {
    const key = symbol.toUpperCase();
    if (amount === null) {
      this.holdings.delete(key);
    } else {
      const existing = this.holdings.get(key);
      if (existing) {
        existing.amount -= amount;
        if (existing.amount <= 0) {
          this.holdings.delete(key);
        }
      }
    }
    return this;
  }

  /**
   * Fetch current prices for all holdings
   * @returns {Promise<Object>} Price data for each symbol
   */
  async fetchPrices() {
    const symbols = Array.from(this.holdings.keys());
    if (symbols.length === 0) return { prices: [] };

    const url = `${this.baseUrl}/crypto/prices/batch?symbols=${symbols.join(',')}`;
    const headers = this.apiKey ? { 'X-API-Key': this.apiKey } : {};
    
    const response = await fetch(url, { headers });
    if (!response.ok) {
      throw new Error(`Prism API error: ${response.status}`);
    }
    
    return response.json();
  }

  /**
   * Get full portfolio valuation with P&L
   * @returns {Promise<Object>} Portfolio summary
   */
  async getValuation() {
    const result = await this.fetchPrices();
    const priceMap = {};
    
    // Build lookup map from array response
    for (const p of (result.prices || [])) {
      priceMap[p.symbol] = p;
    }
    
    const items = [];
    let totalValue = 0;
    let totalCost = 0;

    for (const [symbol, holding] of this.holdings) {
      const priceData = priceMap[symbol] || {};
      const price = priceData.price_usd || priceData.price || 0;
      const value = holding.amount * price;
      const cost = holding.costBasis ? holding.amount * holding.costBasis : null;
      const pnl = cost !== null ? value - cost : null;
      const pnlPercent = cost !== null && cost > 0 ? ((value - cost) / cost) * 100 : null;

      totalValue += value;
      if (cost !== null) totalCost += cost;

      items.push({
        symbol,
        amount: holding.amount,
        price,
        value,
        costBasis: holding.costBasis,
        pnl,
        pnlPercent,
        change24h: priceData?.change_24h_pct || priceData?.change_24h || null
      });
    }

    // Sort by value descending
    items.sort((a, b) => b.value - a.value);

    // Calculate allocation percentages
    for (const item of items) {
      item.allocation = totalValue > 0 ? (item.value / totalValue) * 100 : 0;
    }

    return {
      totalValue,
      totalCost: totalCost > 0 ? totalCost : null,
      totalPnl: totalCost > 0 ? totalValue - totalCost : null,
      totalPnlPercent: totalCost > 0 ? ((totalValue - totalCost) / totalCost) * 100 : null,
      holdings: items,
      timestamp: new Date().toISOString()
    };
  }

  /**
   * Get portfolio as simple object
   */
  toJSON() {
    const obj = {};
    for (const [symbol, holding] of this.holdings) {
      obj[symbol] = holding;
    }
    return obj;
  }

  /**
   * Load portfolio from JSON
   */
  static fromJSON(data) {
    const tracker = new PortfolioTracker();
    for (const [symbol, holding] of Object.entries(data)) {
      tracker.holdings.set(symbol, holding);
    }
    return tracker;
  }
}

/**
 * Quick price lookup for a single symbol
 * @param {string} symbol - Token symbol
 * @returns {Promise<Object>} Price data
 */
async function getPrice(symbol) {
  const response = await fetch(`${PRISM_BASE}/crypto/price/${symbol.toUpperCase()}`);
  if (!response.ok) {
    throw new Error(`Prism API error: ${response.status}`);
  }
  return response.json();
}

/**
 * Batch price lookup
 * @param {string[]} symbols - Array of symbols
 * @returns {Promise<Object>} Prices keyed by symbol
 */
async function getPrices(symbols) {
  const url = `${PRISM_BASE}/crypto/prices/batch?symbols=${symbols.map(s => s.toUpperCase()).join(',')}`;
  const response = await fetch(url);
  if (!response.ok) {
    throw new Error(`Prism API error: ${response.status}`);
  }
  return response.json();
}

module.exports = {
  PortfolioTracker,
  getPrice,
  getPrices
};
```

