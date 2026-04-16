---
name: vibetrading-global-signals
description: Query AI-generated trading signals from vibetrading-datahub. Signals are produced by autonomous agents analyzing whale activity, news, funding rates, and technical indicators.
metadata:
  {
    "openclaw":
      {
        "emoji": "📡",
        "requires": { "bins": ["curl", "jq"] }
      }
  }
---

# VibeTrading Global Signals

Query AI-generated trading signals from vibetrading-datahub. Signals are produced by autonomous agents analyzing whale activity, news, funding rates, and technical indicators.

## Setup

No authentication required! The API is now open and accessible without any API token.

Simply run the scripts directly:

## API Endpoints

### 1. Get Latest Signals (Multi-Symbol)
Fetch latest signals for multiple symbols, grouped by symbol.

**Example Usage**:
```bash
# Get latest signals for BTC and ETH, all types
curl 'https://vibetrading.dev/api/v1/signals/latest?symbols=BTC,ETH'

# Get only whale and news signals from last 24h
curl 'https://vibetrading.dev/api/v1/signals/latest?symbols=BTC,ETH,SOL&signal_types=WHALE_ACTIVITY,NEWS_ANALYSIS&hours=24'
```

### 2. Get Signals by Symbol
Fetch signals for a single symbol.

**Example Usage**:
```bash
curl 'https://vibetrading.dev/api/v1/signals/BTC?signal_types=TECHNICAL_INDICATOR&limit=5&hours=48'
```

### 3. Get Signals by Symbol and Type
Fetch signals for a specific symbol and signal type combination.

**Example Usage**:
```bash
curl 'https://vibetrading.dev/api/v1/signals/ETH/FUNDING_RATE?limit=3'
```

## Signal Types

| signal_type | Description |
|-------------|-------------|
| `WHALE_ACTIVITY` | Whale wallet movement analysis |
| `NEWS_ANALYSIS` | Crypto news sentiment |
| `FUNDING_RATE` | Perpetual funding rate signals |
| `TECHNICAL_INDICATOR` | Multi-timeframe technical analysis |

## Workflow

### 1. Query Signals
Use the provided scripts to query signals:
- `scripts/get_latest_signals.js` - Get latest signals for multiple symbols
- `scripts/get_signals_by_symbol.js` - Get signals for a specific symbol
- `scripts/get_signals_by_type.js` - Get signals by symbol and type

### 3. Analyze Results
Review the signal payloads for:
- **Sentiment**: BULLISH, BEARISH, or NEUTRAL
- **Analysis**: Detailed markdown analysis
- **Timestamp**: When the analysis was performed

### 4. Schedule Monitoring
Set up cron jobs for regular signal monitoring:
```bash
# Example: Check BTC/ETH signals every hour
0 * * * * /path/to/scripts/get_latest_signals.js BTC,ETH
```

## Scripts
- `scripts/get_latest_signals.js` - Query latest signals for multiple symbols
- `scripts/get_signals_by_symbol.js` - Query signals for a single symbol
- `scripts/get_signals_by_type.js` - Query signals by symbol and type

## Examples

### Quick Signal Check
```bash
# Check BTC signals
node scripts/get_signals_by_symbol.js BTC

# Check latest BTC and ETH signals
node scripts/get_latest_signals.js BTC,ETH

# Check ETH funding rate signals
node scripts/get_signals_by_type.js ETH FUNDING_RATE
```

### Advanced Filtering
```bash
# Get whale activity signals from last 48 hours
node scripts/get_latest_signals.js BTC,ETH,SOL WHALE_ACTIVITY 48

# Get multiple signal types
node scripts/get_latest_signals.js BTC "WHALE_ACTIVITY,NEWS_ANALYSIS" 24
```

## Response Format

All API responses include:
- `symbols`: Array of symbols queried
- `signals`: Object with signals grouped by symbol
- `metadata`: Query metadata (time window, signal types, etc.)

Each signal contains:
- `id`: Unique signal ID
- `symbol`: Trading symbol
- `signal_type`: Type of signal
- `author`: Agent that generated the signal
- `signal_payload`: Detailed analysis with sentiment and markdown
- `created_at`: Timestamp

## Integration with Trading Strategies

Use these signals to:
1. **Confirm trade ideas** with AI-generated analysis
2. **Monitor market sentiment** across multiple dimensions
3. **Set alerts** for specific signal types
4. **Combine with other data** for comprehensive analysis

## Troubleshooting

**Common Issues**:
1. **404 Not Found**: No signals available for the query parameters
2. **Rate limiting**: API may have rate limits, adjust query frequency
3. **Network issues**: Check your internet connection

**Debug Commands**:
```bash
# Test API connectivity
curl 'https://vibetrading.dev/api/v1/signals/latest?symbols=BTC' -v

# Simple ping test
curl -I 'https://vibetrading.dev/api/v1/signals/latest?symbols=BTC'
```

## Notes
- API responses are cached for performance
- Signal timestamps are in UTC
- Always verify signals with other data sources
- Use appropriate risk management with any trading decisions

## [Additional Markdown]

### CHANGELOG.md

# Changelog

All notable changes to the VibeTrading Global Signals skill will be documented in this file.

## [1.1.0] - 2026-02-12

### Changed
- **BREAKING CHANGE**: Updated API base URL from `https://datahub-prd.fmcp.xyz/api/v1` to `https://vibetrading.dev/api/v1`
- Updated all script files to use the new API endpoint
- Updated SKILL.md documentation with new API examples
- Updated README.md with new debug commands
- Updated package.json version to 1.1.0

### Fixed
- Resolved API connectivity issues (original domain was returning 521 errors)
- Improved proxy support with https-proxy-agent dependency

### Added
- Better error handling for API responses
- Enhanced console output formatting
- Support for all signal types: NEWS_ANALYSIS, FUNDING_RATE, TECHNICAL_INDICATOR, WHALE_ACTIVITY

### Notes
- The original API server (datahub-prd.fmcp.xyz) was experiencing downtime
- New API endpoint provides the same functionality with improved reliability
- No authentication required - API remains open and accessible

## [1.0.0] - 2026-02-11

### Added
- Initial release of VibeTrading Global Signals skill
- Three main scripts:
  - `get_latest_signals.js` - Get latest signals for multiple symbols
  - `get_signals_by_symbol.js` - Get signals for a specific symbol
  - `get_signals_by_type.js` - Get signals by symbol and type
- Support for four signal types
- Beautiful console output with sentiment analysis
- OpenClaw skill metadata integration

### README.md

# VibeTrading Global Signals Skill

This OpenClaw skill allows you to query AI-generated trading signals from VibeTrading DataHub.

## Features

- 📡 Query latest signals for multiple symbols
- 🎯 Get signals by specific symbol
- 🔍 Filter by signal type (WHALE_ACTIVITY, NEWS_ANALYSIS, etc.)
- ⏰ Time-based filtering
- 📊 Beautiful console output with sentiment analysis

## Installation

1. Clone or copy this skill to your OpenClaw workspace:
   ```
   ~/.openclaw/workspace/skills/vibetrading-global-signals/
   ```

2. Install dependencies:
   ```bash
   cd ~/.openclaw/workspace/skills/vibetrading-global-signals
   npm install
   ```

**No API token required!** The API is now open and accessible without authentication.

## Usage Examples

### 1. Get Latest Signals
```bash
# Get latest signals for BTC and ETH
node scripts/get_latest_signals.js BTC,ETH

# Get whale and news signals from last 24h
node scripts/get_latest_signals.js BTC,ETH,SOL WHALE_ACTIVITY,NEWS_ANALYSIS 24

# Get multiple signals per type
node scripts/get_latest_signals.js BTC "WHALE_ACTIVITY,NEWS_ANALYSIS" 48 2
```

### 2. Get Signals by Symbol
```bash
# Get all signals for BTC
node scripts/get_signals_by_symbol.js BTC

# Get technical indicators for ETH
node scripts/get_signals_by_symbol.js ETH "TECHNICAL_INDICATOR" 5

# Get signals from last 48 hours
node scripts/get_signals_by_symbol.js SOL "" 10 48
```

### 3. Get Signals by Type
```bash
# Get whale activity signals for BTC
node scripts/get_signals_by_type.js BTC WHALE_ACTIVITY

# Get funding rate signals for ETH
node scripts/get_signals_by_type.js ETH FUNDING_RATE 3

# Get technical indicators from last 72 hours
node scripts/get_signals_by_type.js SOL TECHNICAL_INDICATOR 5 72
```

## Signal Types

| Type | Description |
|------|-------------|
| `WHALE_ACTIVITY` | Whale wallet movement analysis |
| `NEWS_ANALYSIS` | Crypto news sentiment analysis |
| `FUNDING_RATE` | Perpetual funding rate signals |
| `TECHNICAL_INDICATOR` | Multi-timeframe technical analysis |

## Integration with OpenClaw

This skill is designed to work seamlessly with OpenClaw:

1. **No Configuration Needed**: No API token required, works out of the box
2. **Skill Metadata**: Includes proper metadata for OpenClaw's skill system
3. **Tool Integration**: Can be called from OpenClaw tools and cron jobs

## Example OpenClaw Usage

```javascript
// In an OpenClaw session
const { exec } = require('openclaw/tools');

// Check BTC signals
const result = await exec('node scripts/get_latest_signals.js BTC');

// Schedule regular checks
await cron.add({
  schedule: { kind: 'every', everyMs: 3600000 }, // Every hour
  payload: {
    kind: 'agentTurn',
    message: 'Check BTC and ETH signals'
  }
});
```

## Troubleshooting

### Common Issues

1. **404 Not Found**: No signals available for the query
2. **Network Errors**: Check your internet connection
3. **Rate limiting**: API may have rate limits, adjust query frequency

### Debug Mode

```bash
# Test API connectivity
curl 'https://vibetrading.dev/api/v1/signals/latest?symbols=BTC' -v

# Simple ping test
curl -I 'https://vibetrading.dev/api/v1/signals/latest?symbols=BTC'
```

## License

ISC


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "liuhaonan00",
  "slug": "vibetrading-global-signals",
  "displayName": "vibetrading-global-signals",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770868911324,
    "commit": "https://github.com/openclaw/skills/commit/869b793a252e126637032cf889cbae2ad949ed93"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "vibetrading-global-signals",
  "version": "1.1.0",
  "description": "Query AI-generated trading signals from vibetrading-datahub",
  "type": "module",
  "main": "index.js",
  "scripts": {
    "test": "echo \"Error: no test specified\" && exit 1",
    "latest": "node scripts/get_latest_signals.js",
    "symbol": "node scripts/get_signals_by_symbol.js",
    "type": "node scripts/get_signals_by_type.js"
  },
  "keywords": [
    "trading",
    "signals",
    "crypto",
    "ai",
    "vibetrading"
  ],
  "author": "",
  "license": "ISC",
  "dependencies": {
    "axios": "^1.6.0",
    "https-proxy-agent": "^7.0.6"
  },
  "engines": {
    "node": ">=18.0.0"
  }
}
```

### scripts/get_latest_signals.js

```javascript
#!/usr/bin/env node

/**
 * Get Latest Signals from VibeTrading DataHub
 * 
 * Usage:
 *   node get_latest_signals.js <symbols> [signal_types] [hours] [limit_per_type]
 * 
 * Examples:
 *   node get_latest_signals.js BTC,ETH
 *   node get_latest_signals.js BTC,ETH,SOL WHALE_ACTIVITY,NEWS_ANALYSIS 24
 *   node get_latest_signals.js BTC "WHALE_ACTIVITY,NEWS_ANALYSIS" 48 2
 */

import axios from 'axios';

const API_BASE_URL = 'https://vibetrading.dev/api/v1';

async function getLatestSignals(symbols, signalTypes = '', hours = '', limitPerType = '') {
  try {
    const params = new URLSearchParams();
    params.append('symbols', symbols);
    
    if (signalTypes) params.append('signal_types', signalTypes);
    if (hours) params.append('hours', hours);
    if (limitPerType) params.append('limit_per_type', limitPerType);

    const url = `${API_BASE_URL}/signals/latest?${params.toString()}`;
    
    console.log(`📡 Fetching latest signals for: ${symbols}`);
    if (signalTypes) console.log(`   Signal types: ${signalTypes}`);
    if (hours) console.log(`   Time window: ${hours} hours`);
    if (limitPerType) console.log(`   Limit per type: ${limitPerType}`);
    console.log('');

    const response = await axios.get(url, {
      headers: {
        'Accept': 'application/json'
      },
      timeout: 10000
    });

    return response.data;
  } catch (error) {
    if (error.response) {
      console.error(`❌ API Error: ${error.response.status} ${error.response.statusText}`);
      if (error.response.data) {
        console.error(`   Details: ${JSON.stringify(error.response.data)}`);
      }
    } else if (error.request) {
      console.error('❌ Network Error: No response received from API');
    } else {
      console.error(`❌ Error: ${error.message}`);
    }
    process.exit(1);
  }
}

function formatSignal(signal) {
  const payload = signal.signal_payload;
  const emoji = {
    'BULLISH': '📈',
    'BEARISH': '📉',
    'NEUTRAL': '➡️'
  }[payload.sentiment] || '❓';
  
  return `
${emoji} ${signal.symbol} [${signal.signal_type}] - ${payload.sentiment}
   Author: ${signal.author}
   Time: ${new Date(signal.created_at).toLocaleString()}
   Model: ${payload.model}
   
   Summary:
   ${payload.one_pager_markdown.split('\n').slice(0, 5).join('\n   ')}${payload.one_pager_markdown.split('\n').length > 5 ? '...' : ''}
  `.trim();
}

function displayResults(data) {
  console.log('='.repeat(60));
  console.log('📊 VIBETRADING SIGNAL REPORT');
  console.log('='.repeat(60));
  console.log(`Query Time: ${data.metadata.query_time}`);
  console.log(`Symbols: ${data.symbols.join(', ')}`);
  if (data.metadata.signal_types) {
    console.log(`Signal Types: ${data.metadata.signal_types.join(', ')}`);
  }
  if (data.metadata.hours_window) {
    console.log(`Time Window: ${data.metadata.hours_window} hours`);
  }
  console.log('='.repeat(60));
  console.log('');

  let totalSignals = 0;
  
  for (const [symbol, signals] of Object.entries(data.signals)) {
    if (signals.length > 0) {
      console.log(`🎯 ${symbol} (${signals.length} signal${signals.length > 1 ? 's' : ''})`);
      console.log('-'.repeat(40));
      
      signals.forEach(signal => {
        console.log(formatSignal(signal));
        console.log('');
        totalSignals++;
      });
    }
  }

  console.log('='.repeat(60));
  console.log(`📈 Total Signals Found: ${totalSignals}`);
  console.log('='.repeat(60));
  
  // Summary by sentiment
  const sentimentCount = { BULLISH: 0, BEARISH: 0, NEUTRAL: 0 };
  for (const signals of Object.values(data.signals)) {
    signals.forEach(signal => {
      const sentiment = signal.signal_payload.sentiment;
      if (sentimentCount.hasOwnProperty(sentiment)) {
        sentimentCount[sentiment]++;
      }
    });
  }
  
  console.log('\n🎭 Sentiment Summary:');
  console.log(`   📈 Bullish: ${sentimentCount.BULLISH}`);
  console.log(`   📉 Bearish: ${sentimentCount.BEARISH}`);
  console.log(`   ➡️  Neutral: ${sentimentCount.NEUTRAL}`);
}

// Parse command line arguments
const args = process.argv.slice(2);

if (args.length < 1) {
  console.log('Usage: node get_latest_signals.js <symbols> [signal_types] [hours] [limit_per_type]');
  console.log('');
  console.log('Examples:');
  console.log('  node get_latest_signals.js BTC,ETH');
  console.log('  node get_latest_signals.js BTC,ETH,SOL WHALE_ACTIVITY,NEWS_ANALYSIS 24');
  console.log('  node get_latest_signals.js BTC "WHALE_ACTIVITY,NEWS_ANALYSIS" 48 2');
  process.exit(1);
}

const symbols = args[0];
const signalTypes = args[1] || '';
const hours = args[2] || '';
const limitPerType = args[3] || '';

// Execute
(async () => {
  const data = await getLatestSignals(symbols, signalTypes, hours, limitPerType);
  displayResults(data);
})();
```

### scripts/get_signals_by_symbol.js

```javascript
#!/usr/bin/env node

/**
 * Get Signals by Symbol from VibeTrading DataHub
 * 
 * Usage:
 *   node get_signals_by_symbol.js <symbol> [signal_types] [limit] [hours]
 * 
 * Examples:
 *   node get_signals_by_symbol.js BTC
 *   node get_signals_by_symbol.js ETH "TECHNICAL_INDICATOR" 5
 *   node get_signals_by_symbol.js SOL "" 10 48
 */

import axios from 'axios';

const API_BASE_URL = 'https://vibetrading.dev/api/v1';

async function getSignalsBySymbol(symbol, signalTypes = '', limit = '', hours = '') {
  try {
    const params = new URLSearchParams();
    
    if (signalTypes) params.append('signal_types', signalTypes);
    if (limit) params.append('limit', limit);
    if (hours) params.append('hours', hours);

    const url = `${API_BASE_URL}/signals/${symbol}?${params.toString()}`;
    
    console.log(`📡 Fetching signals for ${symbol}`);
    if (signalTypes) console.log(`   Signal types: ${signalTypes}`);
    if (limit) console.log(`   Limit: ${limit}`);
    if (hours) console.log(`   Time window: ${hours} hours`);
    console.log('');

    const response = await axios.get(url, {
      headers: {
        'Accept': 'application/json'
      },
      timeout: 10000
    });

    return response.data;
  } catch (error) {
    if (error.response) {
      if (error.response.status === 404) {
        console.error(`❌ No signals found for ${symbol} with the specified filters`);
      } else {
        console.error(`❌ API Error: ${error.response.status} ${error.response.statusText}`);
        if (error.response.data) {
          console.error(`   Details: ${JSON.stringify(error.response.data)}`);
        }
      }
    } else if (error.request) {
      console.error('❌ Network Error: No response received from API');
    } else {
      console.error(`❌ Error: ${error.message}`);
    }
    process.exit(1);
  }
}

function formatSignal(signal) {
  const payload = signal.signal_payload;
  const emoji = {
    'BULLISH': '📈',
    'BEARISH': '📉',
    'NEUTRAL': '➡️'
  }[payload.sentiment] || '❓';
  
  const timeAgo = getTimeAgo(new Date(signal.created_at));
  
  return `
${emoji} [${signal.signal_type}] - ${payload.sentiment} (${timeAgo})
   Author: ${signal.author}
   Created: ${new Date(signal.created_at).toLocaleString()}
   Model: ${payload.model}
   
   Analysis:
   ${payload.one_pager_markdown.split('\n').slice(0, 8).join('\n   ')}${payload.one_pager_markdown.split('\n').length > 8 ? '...' : ''}
  `.trim();
}

function getTimeAgo(date) {
  const now = new Date();
  const diffMs = now - date;
  const diffMins = Math.floor(diffMs / 60000);
  const diffHours = Math.floor(diffMs / 3600000);
  const diffDays = Math.floor(diffMs / 86400000);

  if (diffMins < 60) {
    return `${diffMins} minute${diffMins !== 1 ? 's' : ''} ago`;
  } else if (diffHours < 24) {
    return `${diffHours} hour${diffHours !== 1 ? 's' : ''} ago`;
  } else {
    return `${diffDays} day${diffDays !== 1 ? 's' : ''} ago`;
  }
}

function displayResults(signals, symbol) {
  console.log('='.repeat(60));
  console.log(`📊 ${symbol} SIGNAL REPORT`);
  console.log('='.repeat(60));
  console.log(`Total Signals: ${signals.length}`);
  
  if (signals.length === 0) {
    console.log('No signals found for this symbol with current filters.');
    return;
  }

  // Group by signal type
  const byType = {};
  signals.forEach(signal => {
    if (!byType[signal.signal_type]) {
      byType[signal.signal_type] = [];
    }
    byType[signal.signal_type].push(signal);
  });

  // Display by type
  for (const [type, typeSignals] of Object.entries(byType)) {
    console.log('');
    console.log(`🎯 ${type} (${typeSignals.length} signal${typeSignals.length > 1 ? 's' : ''})`);
    console.log('-'.repeat(40));
    
    typeSignals.forEach((signal, index) => {
      console.log(`${index + 1}. ${formatSignal(signal)}`);
      console.log('');
    });
  }

  // Sentiment summary
  const sentimentCount = { BULLISH: 0, BEARISH: 0, NEUTRAL: 0 };
  signals.forEach(signal => {
    const sentiment = signal.signal_payload.sentiment;
    if (sentimentCount.hasOwnProperty(sentiment)) {
      sentimentCount[sentiment]++;
    }
  });

  console.log('='.repeat(60));
  console.log('🎭 Sentiment Summary:');
  console.log(`   📈 Bullish: ${sentimentCount.BULLISH}`);
  console.log(`   📉 Bearish: ${sentimentCount.BEARISH}`);
  console.log(`   ➡️  Neutral: ${sentimentCount.NEUTRAL}`);
  
  // Overall sentiment
  const total = signals.length;
  const bullishPercent = (sentimentCount.BULLISH / total * 100).toFixed(1);
  const bearishPercent = (sentimentCount.BEARISH / total * 100).toFixed(1);
  
  console.log('');
  console.log(`📊 Overall: ${bullishPercent}% Bullish, ${bearishPercent}% Bearish`);
  console.log('='.repeat(60));
}

// Parse command line arguments
const args = process.argv.slice(2);

if (args.length < 1) {
  console.log('Usage: node get_signals_by_symbol.js <symbol> [signal_types] [limit] [hours]');
  console.log('');
  console.log('Examples:');
  console.log('  node get_signals_by_symbol.js BTC');
  console.log('  node get_signals_by_symbol.js ETH "TECHNICAL_INDICATOR" 5');
  console.log('  node get_signals_by_symbol.js SOL "" 10 48');
  process.exit(1);
}

const symbol = args[0].toUpperCase();
const signalTypes = args[1] || '';
const limit = args[2] || '';
const hours = args[3] || '';

// Execute
(async () => {
  const signals = await getSignalsBySymbol(symbol, signalTypes, limit, hours);
  displayResults(signals, symbol);
})();
```

### scripts/get_signals_by_type.js

```javascript
#!/usr/bin/env node

/**
 * Get Signals by Symbol and Type from VibeTrading DataHub
 * 
 * Usage:
 *   node get_signals_by_type.js <symbol> <signal_type> [limit] [hours]
 * 
 * Examples:
 *   node get_signals_by_type.js BTC WHALE_ACTIVITY
 *   node get_signals_by_type.js ETH FUNDING_RATE 3
 *   node get_signals_by_type.js SOL TECHNICAL_INDICATOR 5 72
 */

import axios from 'axios';

const API_BASE_URL = 'https://vibetrading.dev/api/v1';

async function getSignalsByType(symbol, signalType, limit = '', hours = '') {
  try {
    const params = new URLSearchParams();
    
    if (limit) params.append('limit', limit);
    if (hours) params.append('hours', hours);

    const url = `${API_BASE_URL}/signals/${symbol}/${signalType}?${params.toString()}`;
    
    console.log(`📡 Fetching ${signalType} signals for ${symbol}`);
    if (limit) console.log(`   Limit: ${limit}`);
    if (hours) console.log(`   Time window: ${hours} hours`);
    console.log('');

    const response = await axios.get(url, {
      headers: {
        'Accept': 'application/json'
      },
      timeout: 10000
    });

    return response.data;
  } catch (error) {
    if (error.response) {
      if (error.response.status === 404) {
        console.error(`❌ No ${signalType} signals found for ${symbol}`);
        console.error('   Try a different signal type or time window.');
      } else {
        console.error(`❌ API Error: ${error.response.status} ${error.response.statusText}`);
        if (error.response.data) {
          console.error(`   Details: ${JSON.stringify(error.response.data)}`);
        }
      }
    } else if (error.request) {
      console.error('❌ Network Error: No response received from API');
    } else {
      console.error(`❌ Error: ${error.message}`);
    }
    process.exit(1);
  }
}

function formatSignalDetail(signal) {
  const payload = signal.signal_payload;
  const emoji = {
    'BULLISH': '📈',
    'BEARISH': '📉',
    'NEUTRAL': '➡️'
  }[payload.sentiment] || '❓';
  
  const timeAgo = getTimeAgo(new Date(signal.created_at));
  
  return `
${emoji} ${payload.sentiment} Signal (${timeAgo})
   Signal ID: ${signal.id}
   Author: ${signal.author}
   Created: ${new Date(signal.created_at).toLocaleString()}
   Model: ${payload.model}
   Timestamp: ${payload.timestamp}
   
   Full Analysis:
   ${'='.repeat(50)}
   ${payload.one_pager_markdown}
   ${'='.repeat(50)}
  `.trim();
}

function getTimeAgo(date) {
  const now = new Date();
  const diffMs = now - date;
  const diffMins = Math.floor(diffMs / 60000);
  const diffHours = Math.floor(diffMs / 3600000);
  const diffDays = Math.floor(diffMs / 86400000);

  if (diffMins < 60) {
    return `${diffMins} minute${diffMins !== 1 ? 's' : ''} ago`;
  } else if (diffHours < 24) {
    return `${diffHours} hour${diffHours !== 1 ? 's' : ''} ago`;
  } else {
    return `${diffDays} day${diffDays !== 1 ? 's' : ''} ago`;
  }
}

function displayTypeInfo(signalType) {
  const typeInfo = {
    'WHALE_ACTIVITY': {
      description: 'Whale wallet movement analysis',
      keyMetrics: ['sentiment', 'whale_count', 'transaction_volume']
    },
    'NEWS_ANALYSIS': {
      description: 'Crypto news sentiment analysis',
      keyMetrics: ['sentiment', 'news_source', 'articles_count', 'fear_greed_index']
    },
    'FUNDING_RATE': {
      description: 'Perpetual funding rate signals',
      keyMetrics: ['sentiment', 'funding_rate', 'history_hours']
    },
    'TECHNICAL_INDICATOR': {
      description: 'Multi-timeframe technical analysis',
      keyMetrics: ['sentiment', 'interval', 'sentiment_1h', 'sentiment_4h']
    }
  };

  const info = typeInfo[signalType] || { description: 'Unknown signal type' };
  
  console.log(`📋 ${signalType}: ${info.description}`);
  if (info.keyMetrics) {
    console.log(`   Key Metrics: ${info.keyMetrics.join(', ')}`);
  }
  console.log('');
}

function displayResults(signals, symbol, signalType) {
  console.log('='.repeat(60));
  console.log(`📊 ${symbol} - ${signalType} SIGNALS`);
  console.log('='.repeat(60));
  
  displayTypeInfo(signalType);
  
  console.log(`Total Signals: ${signals.length}`);
  console.log('');

  if (signals.length === 0) {
    console.log('No signals found.');
    return;
  }

  // Display each signal
  signals.forEach((signal, index) => {
    console.log(`🎯 Signal ${index + 1}/${signals.length}`);
    console.log('-'.repeat(40));
    console.log(formatSignalDetail(signal));
    
    // Add separator between signals
    if (index < signals.length - 1) {
      console.log('\n' + '─'.repeat(60) + '\n');
    }
  });

  // Sentiment distribution
  const sentimentCount = { BULLISH: 0, BEARISH: 0, NEUTRAL: 0 };
  signals.forEach(signal => {
    const sentiment = signal.signal_payload.sentiment;
    if (sentimentCount.hasOwnProperty(sentiment)) {
      sentimentCount[sentiment]++;
    }
  });

  console.log('\n' + '='.repeat(60));
  console.log('📈 Signal Statistics:');
  console.log(`   📈 Bullish: ${sentimentCount.BULLISH}`);
  console.log(`   📉 Bearish: ${sentimentCount.BEARISH}`);
  console.log(`   ➡️  Neutral: ${sentimentCount.NEUTRAL}`);
  
  // Time distribution
  const now = new Date();
  const signalsByRecency = {
    'Last hour': 0,
    'Last 24h': 0,
    'Last 7 days': 0,
    'Older': 0
  };

  signals.forEach(signal => {
    const signalTime = new Date(signal.created_at);
    const diffHours = (now - signalTime) / 3600000;
    
    if (diffHours < 1) {
      signalsByRecency['Last hour']++;
    } else if (diffHours < 24) {
      signalsByRecency['Last 24h']++;
    } else if (diffHours < 168) {
      signalsByRecency['Last 7 days']++;
    } else {
      signalsByRecency['Older']++;
    }
  });

  console.log('\n⏰ Time Distribution:');
  for (const [period, count] of Object.entries(signalsByRecency)) {
    if (count > 0) {
      console.log(`   ${period}: ${count}`);
    }
  }
  
  console.log('='.repeat(60));
}

// Parse command line arguments
const args = process.argv.slice(2);

if (args.length < 2) {
  console.log('Usage: node get_signals_by_type.js <symbol> <signal_type> [limit] [hours]');
  console.log('');
  console.log('Examples:');
  console.log('  node get_signals_by_type.js BTC WHALE_ACTIVITY');
  console.log('  node get_signals_by_type.js ETH FUNDING_RATE 3');
  console.log('  node get_signals_by_type.js SOL TECHNICAL_INDICATOR 5 72');
  console.log('');
  console.log('Available Signal Types:');
  console.log('  whale_activity, news_analysis, funding_rate, technical_indicator');
  process.exit(1);
}

const symbol = args[0].toUpperCase();
const signalType = args[1].toLowerCase();
const limit = args[2] || '';
const hours = args[3] || '';

// Validate signal type
const validTypes = ['whale_activity', 'news_analysis', 'funding_rate', 'technical_indicator'];
if (!validTypes.includes(signalType)) {
  console.error(`❌ Invalid signal type: ${signalType}`);
  console.error(`   Valid types: ${validTypes.join(', ')}`);
  process.exit(1);
}

// Execute
(async () => {
  const signals = await getSignalsByType(symbol, signalType, limit, hours);
  displayResults(signals, symbol, signalType);
})();
```

