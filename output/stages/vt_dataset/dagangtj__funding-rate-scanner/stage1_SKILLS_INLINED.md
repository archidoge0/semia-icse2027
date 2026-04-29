---
name: funding-rate-scanner
version: 1.0.1
description: Scan crypto funding rates and find arbitrage opportunities. No API key needed.
---

# Funding Rate Scanner

Scan all crypto perpetual futures funding rates and find high-yield arbitrage opportunities.

## Features

- Scan 500+ coins on Binance Futures
- Find extreme negative funding rates (earn by going long)
- Calculate annualized returns at different leverage levels
- Track rate changes over time

## Usage

```bash
# Scan top opportunities
node scripts/scan.js

# Monitor specific coins
node scripts/monitor.js DUSK DASH AXS

# Get detailed analysis
node scripts/analyze.js DUSK
```

## Output Example

```
=== Funding Rate Opportunities ===

Rank  Coin    Rate      Annual(5x)  Volume
1     DUSK    -0.38%    2071%       $30M
2     AXS     -0.12%    655%        $46M
3     DASH    -0.12%    649%        $50M

Next settlement: 03:00 UTC (2h away)
```

## Strategy

Negative funding rate = shorts pay longs every 8 hours.

1. Open long position on high negative rate coin
2. Collect funding every 8 hours (3x daily)
3. Set stop-loss to limit downside
4. Profit from both rate + potential price appreciation

## Risk Warning

- High leverage = high risk
- Rates can change
- Always use stop-loss
- Only risk what you can afford to lose

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "dagangtj",
  "slug": "funding-rate-scanner",
  "displayName": "Funding Rate Scanner",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771910585844,
    "commit": "https://github.com/openclaw/skills/commit/5e6410346cd2d199ba7739a91564f6798adde0c9"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "funding-rate-scanner",
  "version": "1.0.0",
  "description": "Scan crypto funding rates and find arbitrage opportunities. No API key needed.",
  "author": "GuanJia",
  "license": "MIT",
  "keywords": ["crypto", "funding", "arbitrage", "trading", "binance"],
  "repository": {
    "type": "git",
    "url": "https://github.com/openclaw/funding-rate-scanner"
  }
}
```

### scripts/analyze.js

```javascript
#!/usr/bin/env node
// Detailed analysis for a specific coin
const https = require('https');

const coin = process.argv[2];
if (!coin) {
  console.log('Usage: node analyze.js COIN');
  console.log('Example: node analyze.js DUSK');
  process.exit(1);
}

const symbol = coin.toUpperCase() + 'USDT';

Promise.all([
  fetch(`https://fapi.binance.com/fapi/v1/premiumIndex?symbol=${symbol}`),
  fetch(`https://fapi.binance.com/fapi/v1/fundingRate?symbol=${symbol}&limit=10`),
  fetch(`https://fapi.binance.com/fapi/v1/ticker/24hr?symbol=${symbol}`)
]).then(async ([idx, history, ticker]) => {
  const current = await idx.json();
  const rates = await history.json();
  const stats = await ticker.json();
  
  const rate = parseFloat(current.lastFundingRate) * 100;
  
  console.log(`=== ${coin.toUpperCase()} Analysis ===`);
  console.log('');
  console.log('Current Rate:', rate.toFixed(4) + '%');
  console.log('Annual (5x):', (rate * 3 * 365 * 5).toFixed(0) + '%');
  console.log('');
  console.log('24h Stats:');
  console.log('  Price:', parseFloat(stats.lastPrice).toFixed(4));
  console.log('  Change:', parseFloat(stats.priceChangePercent).toFixed(2) + '%');
  console.log('  Volume:', (parseFloat(stats.quoteVolume) / 1e6).toFixed(1) + 'M');
  console.log('');
  console.log('Recent Rates:');
  rates.slice(-5).forEach(r => {
    const rt = parseFloat(r.fundingRate) * 100;
    const time = new Date(r.fundingTime).toISOString().slice(5,16).replace('T',' ');
    console.log(' ', time, rt.toFixed(4) + '%');
  });
});

function fetch(url) {
  return new Promise((resolve, reject) => {
    https.get(url, res => {
      let data = '';
      res.on('data', chunk => data += chunk);
      res.on('end', () => resolve({ json: () => JSON.parse(data) }));
    }).on('error', reject);
  });
}
```

### scripts/monitor.js

```javascript
#!/usr/bin/env node
// Monitor specific coins funding rates
const https = require('https');

const coins = process.argv.slice(2);
if (coins.length === 0) {
  console.log('Usage: node monitor.js COIN1 COIN2 ...');
  console.log('Example: node monitor.js DUSK DASH AXS');
  process.exit(1);
}

const symbols = coins.map(c => c.toUpperCase() + 'USDT');

https.get('https://fapi.binance.com/fapi/v1/premiumIndex', res => {
  let data = '';
  res.on('data', chunk => data += chunk);
  res.on('end', () => {
    const rates = JSON.parse(data);
    console.log('=== Funding Rate Monitor ===');
    console.log('Coin'.padEnd(10), 'Rate'.padEnd(10), 'Annual(5x)');
    console.log('-'.repeat(35));
    
    for (const sym of symbols) {
      const r = rates.find(x => x.symbol === sym);
      if (r) {
        const rate = parseFloat(r.lastFundingRate) * 100;
        const annual = rate * 3 * 365 * 5;
        console.log(
          sym.replace('USDT','').padEnd(10),
          (rate.toFixed(3) + '%').padEnd(10),
          annual.toFixed(0) + '%'
        );
      }
    }
  });
});
```

### scripts/scan.js

```javascript
#!/usr/bin/env node
/**
 * Funding Rate Scanner - Find arbitrage opportunities
 */
const https = require('https');

const TOP_N = 10;

function fetch(url) {
  return new Promise((resolve, reject) => {
    https.get(url, res => {
      let data = '';
      res.on('data', chunk => data += chunk);
      res.on('end', () => resolve(JSON.parse(data)));
    }).on('error', reject);
  });
}

async function main() {
  console.log('Scanning Binance Futures funding rates...\n');
  
  const data = await fetch('https://fapi.binance.com/fapi/v1/premiumIndex');
  
  const rates = data
    .filter(d => d.symbol.endsWith('USDT'))
    .map(d => ({
      symbol: d.symbol.replace('USDT', ''),
      rate: parseFloat(d.lastFundingRate) * 100,
      price: parseFloat(d.markPrice)
    }))
    .sort((a, b) => a.rate - b.rate);
  
  console.log('=== Top Negative Funding Rates ===\n');
  console.log('Rank  Coin      Rate      Annual(5x)');
  console.log('─'.repeat(40));
  
  rates.slice(0, TOP_N).forEach((r, i) => {
    const annual = (r.rate * 3 * 365 * 5).toFixed(0);
    console.log(
      String(i + 1).padStart(2) + '    ' +
      r.symbol.padEnd(8) + '  ' +
      r.rate.toFixed(4).padStart(8) + '%  ' +
      (annual + '%').padStart(8)
    );
  });
  
  console.log('\n💡 Negative rate = longs earn from shorts');
  console.log('⚠️  Always use stop-loss!');
}

main().catch(console.error);
```

