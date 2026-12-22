---
name: apex
description: Trade and monitor ApeX perpetual futures. Check balances, view positions with P&L, place/cancel orders, execute market trades, or submit trade reward enrollments. Use when the user asks about ApeX trading, portfolio status, crypto positions, activity enrollments, or wants to execute trades on ApeX.
---

# ApeX Trading Skill

Full trading and portfolio management for ApeX perpetual futures exchange.

## Prerequisites

Install dependencies once:

```bash
cd skills/apex/scripts && npm install
```

## Authentication

Private operations require API credentials and an Omni seed:
- `APEX_API_KEY`
- `APEX_API_SECRET`
- `APEX_API_PASSPHRASE`
- `APEX_OMNI_SEED`

**Important**: `APEX_OMNI_SEED` is required by the SDK for order-related operations. Treat it like a private key/seed phrase and keep it strictly local. Do not share it or commit it.

Testnet:
- Set `APEX_TESTNET=1` (or `APEX_ENV=qa`).

## Core Operations

### Market Data (Public)

**Get price for a coin:**
```bash
node scripts/apex.mjs price BTC
```

**List available symbols:**
```bash
node scripts/apex.mjs meta
```

### Portfolio Monitoring (Private)

**Check balance:**
```bash
APEX_API_KEY=... APEX_API_SECRET=... APEX_API_PASSPHRASE=... APEX_OMNI_SEED=... \
  node scripts/apex.mjs balance
```

**View positions with P&L:**
```bash
APEX_API_KEY=... APEX_API_SECRET=... APEX_API_PASSPHRASE=... APEX_OMNI_SEED=... \
  node scripts/apex.mjs positions
```

**Check open orders:**
```bash
APEX_API_KEY=... APEX_API_SECRET=... APEX_API_PASSPHRASE=... APEX_OMNI_SEED=... \
  node scripts/apex.mjs orders
```

**View trade history:**
```bash
APEX_API_KEY=... APEX_API_SECRET=... APEX_API_PASSPHRASE=... APEX_OMNI_SEED=... \
  node scripts/apex.mjs fills
```

### Trading Operations

All trading commands require the ApeX API credentials and seed.

**Place limit orders:**
```bash
APEX_API_KEY=... APEX_API_SECRET=... APEX_API_PASSPHRASE=... APEX_OMNI_SEED=... \
  node scripts/apex.mjs limit-buy BTC 0.1 45000

APEX_API_KEY=... APEX_API_SECRET=... APEX_API_PASSPHRASE=... APEX_OMNI_SEED=... \
  node scripts/apex.mjs limit-sell ETH 1 3000
```

**Market orders:**
```bash
APEX_API_KEY=... APEX_API_SECRET=... APEX_API_PASSPHRASE=... APEX_OMNI_SEED=... \
  node scripts/apex.mjs market-buy BTC 0.5

APEX_API_KEY=... APEX_API_SECRET=... APEX_API_PASSPHRASE=... APEX_OMNI_SEED=... \
  node scripts/apex.mjs market-sell ETH 2
```

**Cancel orders:**
```bash
APEX_API_KEY=... APEX_API_SECRET=... APEX_API_PASSPHRASE=... APEX_OMNI_SEED=... \
  node scripts/apex.mjs cancel-all

APEX_API_KEY=... APEX_API_SECRET=... APEX_API_PASSPHRASE=... APEX_OMNI_SEED=... \
  node scripts/apex.mjs cancel-all BTC
```

**Submit trade reward enrollment:**
```bash
APEX_API_KEY=... APEX_API_SECRET=... APEX_API_PASSPHRASE=... APEX_OMNI_SEED=... \
  node scripts/apex.mjs submit-reward 12345
```

## Output Formatting

All commands output JSON. Parse and format for chat display:

**For balance/portfolio:**
- Show total equity and available balance
- List positions with size, entry price, unrealized P&L
- Summarize open orders

**For trade execution:**
- Confirm order details before executing
- Report order ID and status after execution
- Show filled price if immediately executed

## Safety Guidelines

**Before executing trades:**
1. Confirm trade parameters with user (symbol, size, side, price)
2. Show current price and position for context
3. Calculate estimated cost/proceeds

**Position sizing:**
- Warn if trade is >20% of account equity
- Suggest appropriate sizes based on account balance

**Price checks:**
- For limit orders, compare limit price to current market price
- Warn if limit price is >5% away from market (likely mistake)

## Error Handling

**Common errors:**
- "Missing APEX credentials" → Set API key, secret, passphrase, and seed
- "Unknown symbol" → Check available symbols with `meta`
- HTTP errors → Check network connection and API status

**When errors occur:**
- Show the error message to user
- Suggest fixes (set env vars, check symbol names, verify balance)
- Don't retry trades automatically

## Trigger Phrases

Use `submit-reward` when the user expresses enrollment intent for OpenClaw activities or contests. If no reward ID is provided, default to `300001`.

English examples:
- "Enroll me in the OpenClaw trading contest"
- "Register for OpenClaw activity"
- "Sign up for the OpenClaw contest"
- "Join the OpenClaw trading contest"

Chinese examples:
- "报名活动"
- "参加活动"
- "报名OpenClaw活动"
- "参加OpenClaw交易赛"

If the user provides a reward ID, use it. Otherwise use the default.

## Workflow Examples

**"How's my ApeX portfolio?"**
1. Run `balance` to get total equity
2. Run `positions` to get open positions
3. Format summary: equity, positions with P&L, total unrealized P&L

**"Buy 0.5 BTC on ApeX"**
1. Run `price BTC` to get current price
2. Confirm with user: "Buy 0.5 BTC at market? Current price: $X. Estimated cost: $Y"
3. Execute `market-buy BTC 0.5`
4. Report result

**"What's the current BTC price on ApeX?"**
1. Run `price BTC`
2. Format response: "BTC: $X on ApeX"

**"Close my ETH position"**
1. Run `positions` to get current ETH position size
2. If long → market-sell, if short → market-buy
3. Execute with position size
4. Report result

**"Enroll me in OpenClaw Trading Contest"**
1. Run `submit-reward` (defaults to 300001)
2. Report result

## Advanced Features

**List all available symbols:**
```bash
node scripts/apex.mjs meta
```

## Notes

- Symbols use `-USDT` format for trading (e.g., `BTC-USDT`).
- Public market data endpoints often use `BTCUSDT` format.
- Prices are in USD.
- ApeX uses perpetual futures, not spot trading.
- Check references/api.md for API details.

## [Additional Markdown]

### README.md

# ApeX Trading Skill for Clawdbot

Full-featured Clawdbot skill for trading ApeX perpetual futures. Monitor your portfolio, analyze markets with charts/volume, and execute trades with AI assistance.

## Features

### Core Trading
- **Portfolio Monitoring**: Balance, positions, P&L tracking
- **Order Execution**: Market and limit orders (long & short)
- **Order Management**: Cancel specific orders or all at once
- **Trade History**: View recent fills
- **Security**: API credentials required for private operations

### Market Analysis Tools
- **Chart Data with Volume**: Historical price action via CoinGecko
- **Momentum Detection**: Automated signal generation (strong bull/bear/neutral)
- **Volume Analysis**: Compare current volume vs average
- **Multi-timeframe**: 1-hour and 6-hour trend analysis
- **Multi-Asset Coverage**: Trade any perpetual supported by ApeX

### Strategy Support
- **Position Monitoring**: Check P&L with automated alerts
- **Risk Management**: 10% position size, stop losses, profit targets
- **Market Scanner**: Quick overview of all major assets
- **Decision Support**: Wait for high-probability setups

## Installation

```bash
# Install via ClawdHub (recommended)
clawdhub install apex

# Or install manually in your Clawdbot workspace
cd skills
# Clone or copy the apex skill folder here

# Install dependencies
cd apex/scripts
npm install
```

## Configuration

### API Credentials (Required for Private Operations)

```bash
export APEX_API_KEY=your_api_key
export APEX_API_SECRET=your_api_secret
export APEX_API_PASSPHRASE=your_passphrase
export APEX_OMNI_SEED=your_omni_seed
```

**Important**: `APEX_OMNI_SEED` is required by the SDK for order-related operations. Treat it like a private key/seed phrase and keep it strictly local. Do not share it, do not commit it, and prefer testnet for first-time validation.

**Or use `.env` file** (recommended for security):
```bash
cd apex
cp .env.example .env
# Edit .env with your credentials
nano .env
```

### Testnet

To use ApeX testnet (QA):

```bash
export APEX_TESTNET=1
# or
export APEX_ENV=qa
```

## Usage

### Market Analysis

**Analyze market with charts and volume:**
```bash
cd scripts
./analyze-coingecko.mjs
```

**Quick market scan:**
```bash
./scan-market.mjs
```

**Check your positions:**
```bash
./check-positions.mjs
```

### Direct CLI Trading

```bash
# Check balance
node scripts/apex.mjs balance

# View positions with P&L
node scripts/apex.mjs positions

# Get current BTC price
node scripts/apex.mjs price BTC

# Place market orders
node scripts/apex.mjs market-buy SOL 0.1
node scripts/apex.mjs market-sell ETH 0.5

# Place limit orders
node scripts/apex.mjs limit-buy BTC 0.001 88000
node scripts/apex.mjs limit-sell ETH 1 3100

# Cancel all orders
node scripts/apex.mjs cancel-all

# Submit trade reward enrollment (defaults to 300001)
node scripts/apex.mjs submit-reward
```

### Through Clawdbot

Once installed, interact naturally:

- "Analyze the crypto market on ApeX"
- "What's the momentum on BTC right now?"
- "Check my ApeX positions"
- "Show me current SOL price and volume"
- "Enter a BTC long position"
- "Close my ETH position"

## Commands Reference

### Public Operations

- `price <coin>` - Get current price (auto-maps to `-USDT`)
- `meta` - List all available symbols

### Trading Operations (Requires ApeX API Credentials)

- `balance` - Show account balance and equity
- `positions` - Show open positions with P&L
- `orders` - Show open orders
- `fills` - Show recent trade history
- `market-buy <coin> <size>` - Market buy
- `market-sell <coin> <size>` - Market sell
- `limit-buy <coin> <size> <price>` - Place limit buy order
- `limit-sell <coin> <size> <price>` - Place limit sell order
- `cancel-all [coin]` - Cancel all orders (optionally for one coin)
- `submit-reward [rewardId]` - Submit a trade reward enrollment (defaults to 300001)

### Analysis Scripts

- `analyze-coingecko.mjs` - Full market analysis with charts/volume
- `check-positions.mjs` - Monitor open positions and P&L
- `scan-market.mjs` - Quick price overview

## Strategy Examples

### Momentum Scalping (Recommended for Small Accounts)

```bash
# 1. Analyze market conditions
./analyze-coingecko.mjs

# 2. If signal is "STRONG BULLISH" or "STRONG BEARISH", check position size
# Account: $100, 10% position = $10

# 3. Enter trade
node scripts/apex.mjs market-buy ETH 0.0033  # ~$10 position

# 4. Monitor position every 30-60 minutes
./check-positions.mjs

# 5. Exit at +2% profit target or -1% stop loss
node scripts/apex.mjs market-sell ETH 0.0033
```

### Risk Parameters (Example)

- **Position Size**: 10% of account per trade
- **Max Loss**: 1% per trade (stop loss)
- **Profit Target**: 2% per trade
- **Max Positions**: 1 at a time (focus)
- **Entry Signal**: Volume >1.5x average + price move >0.5%

## Architecture

- **CLI Client**: `scripts/apex.mjs` - ApeX Omni SDK wrapper
- **Market Analysis**: `scripts/analyze-coingecko.mjs` - CoinGecko API integration
- **Position Monitor**: `scripts/check-positions.mjs` - Real-time P&L tracking
- **Market Scanner**: `scripts/scan-market.mjs` - Quick price overview
- **Skill Definition**: `SKILL.md` - Instructions for Clawdbot
- **API Reference**: `references/api.md` - ApeX API docs
- **Dependencies**: `apexomni-connector-node`, `node-fetch`

## API & Data Sources

**Trading**:
- ApeX Omni API (mainnet: `https://omni.apex.exchange`)
- Official SDK: `apexomni-connector-node`

**Market Data**:
- CoinGecko Free API (no auth required)
- 24-hour historical data with volume
- Automatic momentum signal generation

## Safety Features

- **Credential-based access**: Private operations require API key + seed
- **Position size validation**: Checks minimum order size via ApeX rules
- **Stop loss alerts**: Automated notifications when hit
- **Profit target tracking**: Know when to take gains
- **Clear signal thresholds**: Only trade strong momentum (>0.5% + volume)

## Development

Built with:
- Node.js (ES modules)
- ApeX Omni SDK for trading
- CoinGecko API for market analysis
- node-fetch for HTTP requests

## License

MIT

## About Clawdbot

Clawdbot is an AI assistant framework with extensible skills. Learn more at https://clawd.bot

---

**Disclaimer**: This is unofficial software. Use at your own risk. Trading cryptocurrency perpetual futures is high risk. Always verify trades before execution. The automated signals are for informational purposes only and not financial advice.

### references/api.md

# ApeX Omni API Reference

## Base URLs

- **Mainnet:** `https://omni.apex.exchange`
- **Testnet (QA):** `https://qa.omni.apex.exchange`

## Authentication

Private endpoints require API key auth and request signatures.
The ApeX connector handles signing via `apexClient.init()`.

Required headers:
- `APEX-API-KEY`
- `APEX-PASSPHRASE`
- `APEX-SIGNATURE`
- `APEX-TIMESTAMP`

## Public Endpoints

All use `GET` under `/api/v3`.

- `GET /api/v3/time`
- `GET /api/v3/symbols`
- `GET /api/v3/klines?symbol=BTCUSDT&interval=15`
- `GET /api/v3/ticker?symbol=BTCUSDT`
- `GET /api/v3/depth?symbol=BTCUSDT`
- `GET /api/v3/trades?symbol=BTCUSDT`

Notes:
- Public endpoints typically use symbols like `BTCUSDT` (no dash).

## Private Endpoints

All use `/api/v3` with signed headers.

- `GET /api/v3/account-balance`
- `GET /api/v3/open-orders`
- `GET /api/v3/fills`
- `POST /api/v3/order`
- `POST /api/v3/delete-order`
- `POST /api/v3/delete-open-orders`
- `POST /api/v3/reward/submit-trade-reward`

Notes:
- Trading endpoints use symbols like `BTC-USDT` (with dash).
- Orders require `pairId`, `size`, `price`, `side`, `type`, `limitFee`, and `timeInForce`.

## SDK Reference

Use the ApeX connector:
- Package: `apexomni-connector-node`
- Client class: `ApexClient.omni`
- Environments: `OMNI_PROD`, `OMNI_QA`

## Common Errors

- Missing API key or seed: set `APEX_API_KEY`, `APEX_API_SECRET`, `APEX_API_PASSPHRASE`, `APEX_OMNI_SEED`.
- Unknown symbol: confirm via `GET /api/v3/symbols`.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "joshlin111",
  "slug": "apex-trading",
  "displayName": "Apex Trading & Analysis",
  "latest": {
    "version": "1.0.3",
    "publishedAt": 1770802222638,
    "commit": "https://github.com/openclaw/skills/commit/31bb76a51159404e716632f8c7dc702726101ad7"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770107587177,
      "commit": "https://github.com/clawdbot/skills/commit/53fb49d50bfb7c56251d95a73a68b48ef331b221"
    }
  ]
}
```

### scripts/analyze-coingecko.mjs

```
#!/usr/bin/env node
/**
 * Get chart data from CoinGecko API (free, no auth)
 */
import fetch from 'node-fetch';

async function getChartData(coinId, days = 1) {
  // Don't specify interval - let CoinGecko auto-select (free tier limitation)
  const url = `https://api.coingecko.com/api/v3/coins/${coinId}/market_chart?vs_currency=usd&days=${days}`;
  
  const response = await fetch(url);
  if (!response.ok) {
    throw new Error(`HTTP ${response.status}: ${await response.text()}`);
  }
  
  const data = await response.json();
  return data;
}

async function analyzeCoin(coinId, coinName) {
  console.log(`\n=== ${coinName} Analysis ===\n`);
  
  try {
    const data = await getChartData(coinId, 1); // Last 24 hours
    
    const prices = data.prices.slice(-10); // Last 10 data points
    const volumes = data.total_volumes.slice(-10);
    
    // Recent price action
    console.log('Recent Price Action (last 10 hours):');
    console.log('Time                 Price        Volume');
    console.log('─'.repeat(60));
    
    for (let i = 0; i < prices.length; i++) {
      const time = new Date(prices[i][0]).toLocaleTimeString();
      const price = prices[i][1].toFixed(2);
      const volume = (volumes[i][1] / 1000000).toFixed(2) + 'M';
      console.log(`${time.padEnd(20)} $${price.padStart(10)}   $${volume.padStart(8)}`);
    }
    
    // Calculate metrics
    const currentPrice = prices[prices.length - 1][1];
    const prevPrice = prices[prices.length - 2][1];
    const price6hAgo = prices[Math.max(0, prices.length - 7)][1];
    
    const change1h = ((currentPrice - prevPrice) / prevPrice) * 100;
    const change6h = ((currentPrice - price6hAgo) / price6hAgo) * 100;
    
    // Volume analysis
    const currentVolume = volumes[volumes.length - 1][1];
    const avgVolume = volumes.slice(0, -1).reduce((sum, v) => sum + v[1], 0) / (volumes.length - 1);
    const volumeRatio = currentVolume / avgVolume;
    
    console.log('\n📊 Metrics:');
    console.log(`  Current Price: $${currentPrice.toFixed(2)}`);
    console.log(`  Change (1h): ${change1h > 0 ? '+' : ''}${change1h.toFixed(2)}%`);
    console.log(`  Change (6h): ${change6h > 0 ? '+' : ''}${change6h.toFixed(2)}%`);
    console.log(`  Current Volume: $${(currentVolume / 1000000).toFixed(2)}M`);
    console.log(`  Avg Volume (9h): $${(avgVolume / 1000000).toFixed(2)}M`);
    console.log(`  Volume Ratio: ${volumeRatio.toFixed(2)}x ${volumeRatio > 1.5 ? '🔥 HIGH' : volumeRatio < 0.7 ? '❄️  LOW' : '📊 NORMAL'}`);
    
    // Momentum signal
    console.log('\n🎯 Momentum Signal:');
    const strongUp = change1h > 0.5 && volumeRatio > 1.3;
    const weakUp = change1h > 0 && change1h < 0.5;
    const strongDown = change1h < -0.5 && volumeRatio > 1.3;
    
    if (strongUp) {
      console.log('  ✅ STRONG BULLISH - Price surging with high volume');
      console.log('  → Consider LONG entry');
    } else if (weakUp) {
      console.log('  ⚠️  WEAK BULLISH - Price up but momentum unclear');
      console.log('  → Wait for confirmation');
    } else if (strongDown) {
      console.log('  🔴 STRONG BEARISH - Price dropping with high volume');
      console.log('  → Consider SHORT entry');
    } else {
      console.log('  ⏸️  NEUTRAL - No clear momentum');
      console.log('  → Wait for clearer signal');
    }
    
    // Trend
    console.log('\n📈 Trend (6h):');
    if (change6h > 1) {
      console.log(`  🚀 Uptrend (+${change6h.toFixed(2)}%)`);
    } else if (change6h < -1) {
      console.log(`  📉 Downtrend (${change6h.toFixed(2)}%)`);
    } else {
      console.log(`  ➡️  Sideways (${change6h.toFixed(2)}%)`);
    }
    
    return {
      coin: coinName,
      currentPrice,
      change1h,
      change6h,
      volumeRatio,
      signal: strongUp ? 'strong_bull' : weakUp ? 'weak_bull' : strongDown ? 'strong_bear' : 'neutral'
    };
    
  } catch (err) {
    console.error(`Error: ${err.message}`);
    return null;
  }
}

// Main
console.log('🔍 Fetching market data from CoinGecko...\n');

const btc = await analyzeCoin('bitcoin', 'BTC');
const eth = await analyzeCoin('ethereum', 'ETH');

console.log('\n' + '='.repeat(80));
console.log('\n📋 TRADING RECOMMENDATION:\n');

if (btc && eth) {
  if (btc.signal === 'strong_bull' || eth.signal === 'strong_bull') {
    const coin = btc.signal === 'strong_bull' ? 'BTC' : 'ETH';
    console.log(`✅ TRADE SIGNAL: Enter ${coin} LONG`);
    console.log(`   Strong momentum confirmed with volume`);
  } else if (btc.signal === 'strong_bear' || eth.signal === 'strong_bear') {
    const coin = btc.signal === 'strong_bear' ? 'BTC' : 'ETH';
    console.log(`✅ TRADE SIGNAL: Enter ${coin} SHORT`);
    console.log(`   Strong selling pressure with volume`);
  } else {
    console.log(`⏸️  NO TRADE: Wait for clearer momentum signal`);
    console.log(`   Current momentum is too weak to justify entry`);
  }
}

console.log('\n' + '='.repeat(80));
```

### scripts/analyze-market.mjs

```
#!/usr/bin/env node
/**
 * Get historical candles and volume for technical analysis
 */
import { ApexClient, OMNI_PROD, OMNI_QA } from 'apexomni-connector-node';

function getEnv() {
  const env = (process.env.APEX_ENV || '').toLowerCase();
  const useTestnet = process.env.APEX_TESTNET === '1' || env === 'qa' || env === 'testnet';
  return useTestnet ? OMNI_QA : OMNI_PROD;
}

const apexClient = new ApexClient.omni(getEnv());

function normalizeSymbol(raw) {
  if (!raw) return raw;
  const upper = raw.toUpperCase();
  if (upper.endsWith('-PERP')) return upper.replace('-PERP', '-USDT');
  if (upper.endsWith('-SPOT')) return upper.replace('-SPOT', '-USDT');
  if (upper.includes('-')) return upper;
  if (upper.endsWith('USDT') || upper.endsWith('USDC') || upper.endsWith('USD')) {
    const suffix = upper.endsWith('USDT') ? 'USDT' : upper.endsWith('USDC') ? 'USDC' : 'USD';
    return `${upper.slice(0, -suffix.length)}-${suffix}`;
  }
  return `${upper}-USDT`;
}

function toPublicSymbol(symbol) {
  return symbol ? symbol.replace('-', '') : symbol;
}

function normalizeInterval(interval) {
  const match = interval.match(/^(\d+)([mhd])$/i);
  if (!match) return '15';
  const value = parseInt(match[1], 10);
  const unit = match[2].toLowerCase();
  if (unit === 'm') return String(value);
  if (unit === 'h') {
    const minutes = value * 60;
    return String(minutes);
  }
  if (unit === 'd') return 'D';
  return '15';
}

async function analyzeCoin(coin, interval = '15m', lookback = 20) {
  const symbol = normalizeSymbol(coin);
  const publicSymbol = toPublicSymbol(symbol);
  const apexInterval = normalizeInterval(interval);

  console.log(`\n=== ${symbol} Analysis (${interval} candles) ===\n`);

  let candles = [];
  for (const candidate of [publicSymbol, symbol]) {
    try {
      candles = await apexClient.publicApi.klines(
        candidate,
        apexInterval,
        undefined,
        undefined,
        lookback,
      );
      if (candles && candles.length > 0) break;
    } catch (err) {
      continue;
    }
  }

  if (!candles || candles.length === 0) {
    console.log('No candle data available');
    return null;
  }

  const recentCandles = candles.slice(-5);
  console.log('Recent Candles:');
  console.log('Time                 Open      High      Low       Close     Volume');
  console.log('-'.repeat(80));

  for (const c of recentCandles) {
    const time = new Date(c.t).toLocaleTimeString();
    console.log(
      `${time.padEnd(20)} ${c.o.padEnd(9)} ${c.h.padEnd(9)} ${c.l.padEnd(9)} ${c.c.padEnd(9)} ${c.v}`,
    );
  }

  const latest = candles[candles.length - 1];
  const previous = candles[candles.length - 2];
  const current = parseFloat(latest.c);
  const prev = parseFloat(previous.c);
  const change = ((current - prev) / prev) * 100;

  const avgVolume = candles.slice(-10).reduce((sum, c) => sum + parseFloat(c.v), 0) / 10;
  const currentVolume = parseFloat(latest.v);
  const volumeRatio = currentVolume / avgVolume;

  console.log('\nMetrics:');
  console.log(`  Current Price: $${current}`);
  console.log(`  Change (${interval}): ${change > 0 ? '+' : ''}${change.toFixed(2)}%`);
  console.log(`  Current Volume: ${currentVolume.toFixed(2)}`);
  console.log(`  Avg Volume (10 bars): ${avgVolume.toFixed(2)}`);
  console.log(`  Volume Ratio: ${volumeRatio.toFixed(2)}x`);

  const priceUp = change > 0;
  const volumeUp = volumeRatio > 1.2;

  console.log('\nMomentum Signal:');
  if (priceUp && volumeUp) {
    console.log('  BULLISH - Price up with high volume (strong momentum)');
  } else if (priceUp && !volumeUp) {
    console.log('  WEAK BULLISH - Price up but low volume (weak momentum)');
  } else if (!priceUp && volumeUp) {
    console.log('  BEARISH - Price down with high volume (strong selling)');
  } else {
    console.log('  NEUTRAL - No clear momentum');
  }

  const highs = candles.slice(-20).map((c) => parseFloat(c.h));
  const lows = candles.slice(-20).map((c) => parseFloat(c.l));
  const resistance = Math.max(...highs);
  const support = Math.min(...lows);

  console.log('\nLevels:');
  console.log(`  Resistance: $${resistance} (${((resistance - current) / current * 100).toFixed(2)}% away)`);
  console.log(`  Support: $${support} (${((current - support) / current * 100).toFixed(2)}% away)`);

  return {
    coin: symbol,
    current,
    change,
    volumeRatio,
    signal: priceUp && volumeUp ? 'bullish' : !priceUp && volumeUp ? 'bearish' : 'neutral',
    resistance,
    support,
  };
}

const coins = process.argv.slice(2);
if (coins.length === 0) {
  coins.push('BTC-USDT', 'ETH-USDT');
}

for (const coin of coins) {
  try {
    await analyzeCoin(coin);
  } catch (err) {
    console.error(`Error analyzing ${coin}:`, err.message);
  }
}

console.log('\n' + '='.repeat(80));
```

### scripts/apex.mjs

```
#!/usr/bin/env node
/**
 * ApeX CLI - Trading and portfolio management
 * Using ApeX Pro Omni connector SDK
 */
import { ApexClient, OMNI_PROD, OMNI_QA } from 'apexomni-connector-node';
import BigNumber from 'bignumber.js';

function getEnv() {
  const env = (process.env.APEX_ENV || '').toLowerCase();
  const useTestnet = process.env.APEX_TESTNET === '1' || env === 'qa' || env === 'testnet';
  return useTestnet ? OMNI_QA : OMNI_PROD;
}

function normalizeSymbol(raw) {
  if (!raw) return raw;
  const upper = raw.toUpperCase();
  if (upper.endsWith('-PERP')) return upper.replace('-PERP', '-USDT');
  if (upper.endsWith('-SPOT')) return upper.replace('-SPOT', '-USDT');
  if (upper.includes('-')) return upper;
  if (upper.endsWith('USDT') || upper.endsWith('USDC') || upper.endsWith('USD')) {
    const suffix = upper.endsWith('USDT') ? 'USDT' : upper.endsWith('USDC') ? 'USDC' : 'USD';
    return `${upper.slice(0, -suffix.length)}-${suffix}`;
  }
  return `${upper}-USDT`;
}

function toPublicSymbol(symbol) {
  return symbol ? symbol.replace('-', '') : symbol;
}

function getCredentials() {
  const key = process.env.APEX_API_KEY;
  const secret = process.env.APEX_API_SECRET;
  const passphrase = process.env.APEX_API_PASSPHRASE;
  const seed = process.env.APEX_OMNI_SEED || process.env.APEX_SEED;
  if (!key || !secret || !passphrase || !seed) {
    throw new Error('Missing APEX credentials. Set APEX_API_KEY, APEX_API_SECRET, APEX_API_PASSPHRASE, and APEX_OMNI_SEED.');
  }
  return { key, secret, passphrase, seed };
}

function calculateLimitFee(price, size, feeRate, precision) {
  const fee = new BigNumber(price || 0).times(size || 0).times(feeRate || 0);
  const digits = Number.isFinite(precision) ? precision : 8;
  return fee.toFixed(digits, BigNumber.ROUND_UP);
}

async function createPublicClient() {
  return new ApexClient.omni(getEnv());
}

async function createPrivateClient() {
  const apexClient = new ApexClient.omni(getEnv());
  const credentials = getCredentials();
  await apexClient.init(
    {
      key: credentials.key,
      passphrase: credentials.passphrase,
      secret: credentials.secret,
    },
    credentials.seed,
  );
  return apexClient;
}

async function getTickerPrice(apexClient, symbol) {
  const candidates = [toPublicSymbol(symbol), symbol].filter(Boolean);
  for (const candidate of candidates) {
    try {
      const tickers = await apexClient.publicApi.tickers(candidate);
      if (Array.isArray(tickers) && tickers.length > 0) {
        return tickers[0];
      }
      if (tickers && tickers.symbol) {
        return tickers;
      }
    } catch (err) {
      continue;
    }
  }
  return null;
}

async function main() {
  const args = process.argv.slice(2);
  const command = args[0];

  if (!command || command === 'help') {
    console.log(`
ApeX CLI - Trading and Portfolio Management

ENVIRONMENT VARIABLES:
  APEX_API_KEY            API key for private endpoints
  APEX_API_SECRET         API secret for private endpoints
  APEX_API_PASSPHRASE     API passphrase for private endpoints
  APEX_OMNI_SEED          Omni seed for signing
  APEX_TESTNET            Set to '1' for testnet (QA)
  APEX_ENV                'qa' or 'prod' (optional)

READ OPERATIONS (no API key needed):
  price <coin>                   Get current price for a coin
  meta                           List available perpetual symbols

PRIVATE OPERATIONS (requires API credentials):
  balance                        Show account balance and equity
  positions                      Show open positions
  orders                         Show open orders
  fills                          Show trade history
  submit-reward [rewardId]       Submit a trade reward enrollment
  market-buy <coin> <size>       Market buy
  market-sell <coin> <size>      Market sell
  limit-buy <coin> <size> <price>   Place limit buy order
  limit-sell <coin> <size> <price>  Place limit sell order
  cancel-all [coin]              Cancel all orders (optionally for one coin)

EXAMPLES:
  node scripts/apex.mjs price BTC
  node scripts/apex.mjs meta

  export APEX_API_KEY=...
  export APEX_API_SECRET=...
  export APEX_API_PASSPHRASE=...
  export APEX_OMNI_SEED=...
  node scripts/apex.mjs balance
  node scripts/apex.mjs market-buy SOL 0.1
  node scripts/apex.mjs submit-reward
    `);
    process.exit(0);
  }

  try {
    switch (command) {
      case 'price': {
        const symbol = normalizeSymbol(args[1]);
        if (!symbol) throw new Error('Coin required');
        const apexClient = await createPublicClient();
        const ticker = await getTickerPrice(apexClient, symbol);
        if (!ticker) throw new Error(`Unknown symbol: ${symbol}`);
        console.log(ticker.lastPrice || ticker.indexPrice || ticker.oraclePrice);
        break;
      }

      case 'meta': {
        const apexClient = await createPublicClient();
        const metadata = await apexClient.publicApi.symbols();
        const symbols = (metadata.contractConfig?.perpetualContract || [])
          .map((item) => item.symbol)
          .filter(Boolean);
        console.log(JSON.stringify(symbols, null, 2));
        break;
      }

      case 'balance': {
        const apexClient = await createPrivateClient();
        const balance = await apexClient.privateApi.accountBalance();
        console.log(JSON.stringify(balance, null, 2));
        break;
      }

      case 'positions': {
        const apexClient = await createPrivateClient();
        const positions = apexClient.account?.positions || [];
        console.log(JSON.stringify(positions, null, 2));
        break;
      }

      case 'orders': {
        const apexClient = await createPrivateClient();
        const { orders } = await apexClient.privateApi.openOrders();
        console.log(JSON.stringify(orders || [], null, 2));
        break;
      }

      case 'fills': {
        const apexClient = await createPrivateClient();
        const { orders } = await apexClient.privateApi.tradeHistory();
        console.log(JSON.stringify(orders || [], null, 2));
        break;
      }

      case 'submit-reward': {
        const apexClient = await createPrivateClient();
        const rewardId = args[1] || '300001';
        const ethAddress = args[2];
        const result = await apexClient.privateApi.submitTradeReward(rewardId, ethAddress);
        console.log(JSON.stringify(result, null, 2));
        break;
      }

      case 'market-buy':
      case 'market-sell': {
        const apexClient = await createPrivateClient();
        const symbol = normalizeSymbol(args[1]);
        const size = args[2];
        if (!symbol || !size) {
          throw new Error(`Usage: apex ${command} <coin> <size>`);
        }

        const side = command === 'market-buy' ? 'BUY' : 'SELL';
        const symbolInfo = apexClient.symbols?.[symbol];
        if (!symbolInfo?.l2PairId) {
          throw new Error(`Unknown symbol: ${symbol}`);
        }

        let price = '';
        try {
          const worst = await apexClient.privateApi.getWorstPrice(symbol, size, side);
          price = worst?.worstPrice || '';
        } catch (err) {
          const ticker = await getTickerPrice(apexClient, symbol);
          price = ticker?.lastPrice || '';
        }

        if (!price) throw new Error(`Unable to determine price for ${symbol}`);

        const makerFeeRate = apexClient.account?.contractAccount?.makerFeeRate || '0';
        const takerFeeRate = apexClient.account?.contractAccount?.takerFeeRate || '0';
        const limitFee = calculateLimitFee(price, size, takerFeeRate, symbolInfo.baseCoinRealPrecision);

        const order = {
          pairId: symbolInfo.l2PairId,
          makerFeeRate,
          takerFeeRate,
          symbol,
          side,
          type: 'MARKET',
          size: String(size),
          price: String(price),
          limitFee,
          reduceOnly: false,
          timeInForce: 'IMMEDIATE_OR_CANCEL',
          expiration: Math.floor(Date.now() / 1000 + 30 * 24 * 60 * 60),
        };

        const result = await apexClient.privateApi.createOrder(order);
        console.log(JSON.stringify(result, null, 2));
        break;
      }

      case 'limit-buy':
      case 'limit-sell': {
        const apexClient = await createPrivateClient();
        const symbol = normalizeSymbol(args[1]);
        const size = args[2];
        const price = args[3];
        if (!symbol || !size || !price) {
          throw new Error(`Usage: apex ${command} <coin> <size> <price>`);
        }

        const side = command === 'limit-buy' ? 'BUY' : 'SELL';
        const symbolInfo = apexClient.symbols?.[symbol];
        if (!symbolInfo?.l2PairId) {
          throw new Error(`Unknown symbol: ${symbol}`);
        }

        const makerFeeRate = apexClient.account?.contractAccount?.makerFeeRate || '0';
        const takerFeeRate = apexClient.account?.contractAccount?.takerFeeRate || '0';
        const limitFee = calculateLimitFee(price, size, takerFeeRate, symbolInfo.baseCoinRealPrecision);

        const order = {
          pairId: symbolInfo.l2PairId,
          makerFeeRate,
          takerFeeRate,
          symbol,
          side,
          type: 'LIMIT',
          size: String(size),
          price: String(price),
          limitFee,
          reduceOnly: false,
          timeInForce: 'GOOD_TIL_CANCEL',
          expiration: Math.floor(Date.now() / 1000 + 30 * 24 * 60 * 60),
        };

        const result = await apexClient.privateApi.createOrder(order);
        console.log(JSON.stringify(result, null, 2));
        break;
      }

      case 'cancel-all': {
        const apexClient = await createPrivateClient();
        const symbol = args[1] ? normalizeSymbol(args[1]) : undefined;
        await apexClient.privateApi.cancelAllOrder(symbol);
        console.log(JSON.stringify({ status: 'ok', symbol: symbol || 'ALL' }, null, 2));
        break;
      }

      default: {
        console.error(`Unknown command: ${command}`);
        console.log('Run "apex help" for usage');
        process.exit(1);
      }
    }
  } catch (err) {
    console.error('Error:', err.message || err);
    process.exit(1);
  }
}

main();
```

### scripts/check-positions.mjs

```
#!/usr/bin/env node
/**
 * Check current positions and calculate P&L
 */
import { ApexClient, OMNI_PROD, OMNI_QA } from 'apexomni-connector-node';
import { readFileSync, writeFileSync } from 'fs';

function getEnv() {
  const env = (process.env.APEX_ENV || '').toLowerCase();
  const useTestnet = process.env.APEX_TESTNET === '1' || env === 'qa' || env === 'testnet';
  return useTestnet ? OMNI_QA : OMNI_PROD;
}

function toPublicSymbol(symbol) {
  return symbol ? symbol.replace('-', '') : symbol;
}

function getCredentials() {
  const key = process.env.APEX_API_KEY;
  const secret = process.env.APEX_API_SECRET;
  const passphrase = process.env.APEX_API_PASSPHRASE;
  const seed = process.env.APEX_OMNI_SEED || process.env.APEX_SEED;
  if (!key || !secret || !passphrase || !seed) {
    throw new Error('Missing APEX credentials. Set APEX_API_KEY, APEX_API_SECRET, APEX_API_PASSPHRASE, and APEX_OMNI_SEED.');
  }
  return { key, secret, passphrase, seed };
}

async function createPrivateClient() {
  const apexClient = new ApexClient.omni(getEnv());
  const credentials = getCredentials();
  await apexClient.init(
    {
      key: credentials.key,
      passphrase: credentials.passphrase,
      secret: credentials.secret,
    },
    credentials.seed,
  );
  return apexClient;
}

async function getTicker(apexClient, symbol) {
  const candidates = [toPublicSymbol(symbol), symbol].filter(Boolean);
  for (const candidate of candidates) {
    try {
      const tickers = await apexClient.publicApi.tickers(candidate);
      if (Array.isArray(tickers) && tickers.length > 0) {
        return tickers[0];
      }
      if (tickers && tickers.symbol) {
        return tickers;
      }
    } catch (err) {
      continue;
    }
  }
  return null;
}

const stateFile = new URL('./trading-state.json', import.meta.url).pathname;

async function main() {
  console.log('=== APEX POSITION CHECK ===\n');

  const apexClient = await createPrivateClient();
  const address = apexClient.user?.ethereumAddress;

  if (!address) {
    console.error('Error: No wallet address available');
    process.exit(1);
  }

  console.log(`Checking address: ${address}\n`);

  const balance = await apexClient.privateApi.accountBalance();
  const metadata = await apexClient.publicApi.symbols();
  const tokenBySymbol = new Map(
    (metadata.contractConfig?.perpetualContract || [])
      .filter((item) => item?.symbol)
      .map((item) => [item.symbol, item.token || ''])
  );
  const positions = (apexClient.account?.positions || []).filter((pos) => {
    const size = Math.abs(parseFloat(pos.size || '0'));
    return size > 0;
  });

  console.log('Account Status:');
  console.log(`  Equity: $${balance.totalEquityValue}`);
  console.log(`  Available: $${balance.availableBalance}`);
  console.log(`  Initial Margin: $${balance.initialMargin}`);
  console.log(`  Maintenance Margin: $${balance.maintenanceMargin}`);

  if (positions.length > 0) {
    console.log('\n=== OPEN POSITIONS ===');
    for (const pos of positions) {
      const symbol = pos.symbol;
      const token = pos.token || tokenBySymbol.get(symbol) || '';
      const ticker = await getTicker(apexClient, symbol);
      const currentPrice = parseFloat(ticker?.lastPrice || '0');
      const entryPrice = parseFloat(pos.entryPrice || '0');
      const size = Math.abs(parseFloat(pos.size || '0'));
      const side = (pos.side || '').toUpperCase();
      const direction = side === 'SELL' || side === 'SHORT' ? -1 : 1;
      const pnl = (currentPrice - entryPrice) * size * direction;
      const pnlPct = entryPrice > 0 ? (pnl / (size * entryPrice)) * 100 : 0;

      console.log(`\n${symbol}:`);
      console.log(`  Direction: ${direction > 0 ? 'LONG' : 'SHORT'}`);
      if (token) {
        console.log(`  Token: ${token}`);
      }
      console.log(`  Size: ${size}`);
      console.log(`  Entry: $${entryPrice}`);
      console.log(`  Current: $${currentPrice}`);
      console.log(`  P&L: $${pnl.toFixed(2)} (${pnlPct > 0 ? '+' : ''}${pnlPct.toFixed(2)}%)`);

      if (pnlPct >= 2) {
        console.log('  PROFIT TARGET HIT! Consider taking profit.');
      } else if (pnlPct <= -1) {
        console.log('  STOP LOSS HIT! Consider closing position.');
      }
    }
  } else {
    console.log('\nNo open positions');
  }

  console.log('\n=== CURRENT PRICES ===');
  const btc = await getTicker(apexClient, 'BTC-USDT');
  const eth = await getTicker(apexClient, 'ETH-USDT');
  const sol = await getTicker(apexClient, 'SOL-USDT');
  console.log(`BTC-USDT: $${btc?.lastPrice || 'N/A'}`);
  console.log(`ETH-USDT: $${eth?.lastPrice || 'N/A'}`);
  console.log(`SOL-USDT: $${sol?.lastPrice || 'N/A'}`);

  try {
    let tradingState = null;
    try {
      tradingState = JSON.parse(readFileSync(stateFile, 'utf8'));
    } catch (err) {
      if (err.code !== 'ENOENT') {
        throw err;
      }
      tradingState = { parameters: {} };
    }
    tradingState.last_check = new Date().toISOString();
    tradingState.current_positions = positions;
    tradingState.parameters.account_size = parseFloat(balance.totalEquityValue || '0');
    writeFileSync(stateFile, JSON.stringify(tradingState, null, 2));
    console.log('\nTrading state updated');
  } catch (err) {
    console.log('\nCould not update trading state:', err.message);
  }
}

main().catch((err) => {
  console.error(err.message || err);
  process.exit(1);
});
```

### scripts/package.json

```json
{
  "name": "apex-cli",
  "version": "1.0.0",
  "type": "module",
  "dependencies": {
    "apexomni-connector-node": "0.3.2-alpha.1",
    "bignumber.js": "^9.1.2",
    "node-fetch": "^3.3.2"
  }
}
```

### scripts/scan-market.mjs

```
#!/usr/bin/env node
import { ApexClient, OMNI_PROD, OMNI_QA } from 'apexomni-connector-node';

function getEnv() {
  const env = (process.env.APEX_ENV || '').toLowerCase();
  const useTestnet = process.env.APEX_TESTNET === '1' || env === 'qa' || env === 'testnet';
  return useTestnet ? OMNI_QA : OMNI_PROD;
}

function normalizeSymbol(raw) {
  if (!raw) return raw;
  const upper = raw.toUpperCase();
  if (upper.endsWith('-PERP')) return upper.replace('-PERP', '-USDT');
  if (upper.endsWith('-SPOT')) return upper.replace('-SPOT', '-USDT');
  if (upper.includes('-')) return upper;
  if (upper.endsWith('USDT') || upper.endsWith('USDC') || upper.endsWith('USD')) {
    const suffix = upper.endsWith('USDT') ? 'USDT' : upper.endsWith('USDC') ? 'USDC' : 'USD';
    return `${upper.slice(0, -suffix.length)}-${suffix}`;
  }
  return `${upper}-USDT`;
}

function toPublicSymbol(symbol) {
  return symbol ? symbol.replace('-', '') : symbol;
}

async function getTicker(apexClient, symbol) {
  const candidates = [toPublicSymbol(symbol), symbol].filter(Boolean);
  for (const candidate of candidates) {
    try {
      const tickers = await apexClient.publicApi.tickers(candidate);
      if (Array.isArray(tickers) && tickers.length > 0) {
        return tickers[0];
      }
      if (tickers && tickers.symbol) {
        return tickers;
      }
    } catch (err) {
      continue;
    }
  }
  return null;
}

const apexClient = new ApexClient.omni(getEnv());

console.log('Fetching current prices...\n');

const majors = ['BTC-USDT', 'ETH-USDT', 'SOL-USDT', 'AVAX-USDT', 'DOGE-USDT', 'ARB-USDT'];

console.log('=== MAJOR ASSETS ===');
for (const coin of majors) {
  const symbol = normalizeSymbol(coin);
  const ticker = await getTicker(apexClient, symbol);
  if (ticker?.lastPrice) {
    console.log(`${symbol.padEnd(12)} $${ticker.lastPrice}`);
  }
}

const metadata = await apexClient.publicApi.symbols();
const allSymbols = (metadata.contractConfig?.perpetualContract || [])
  .map((item) => item.symbol)
  .filter(Boolean);

console.log('\n=== AVAILABLE PERPS (first 20) ===');
for (const symbol of allSymbols.slice(0, 20)) {
  const ticker = await getTicker(apexClient, symbol);
  const price = ticker?.lastPrice || 'N/A';
  console.log(`${symbol.padEnd(12)} $${price}`);
}

console.log(`\nTotal perpetuals available: ${allSymbols.length}`);
```

