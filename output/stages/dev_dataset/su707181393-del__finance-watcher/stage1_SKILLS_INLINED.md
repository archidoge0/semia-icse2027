---
name: finance-watcher
description: Stock and cryptocurrency price monitoring with alerts and daily reports. Track your portfolio, set price alerts, and generate investment reports. No API key required.
metadata:
  {
    "openclaw":
      {
        "emoji": "📈",
        "requires": { "bins": ["node", "npm"] },
        "install":
          [
            {
              "id": "npm",
              "kind": "node",
              "package": "finance-watcher",
              "bins": ["finance-watcher"],
              "label": "Install Finance Watcher CLI",
            },
          ],
      },
  }
---

# Finance Watcher

Monitor stock and cryptocurrency prices with ease. Set alerts, track your portfolio, and generate daily reports.

## Features

- ✅ **Real-time Prices** - Crypto (CoinGecko) & Stocks (Yahoo Finance)
- ✅ **Price Alerts** - Get notified when prices hit your targets
- ✅ **Portfolio Tracking** - Watchlist for all your assets
- ✅ **Daily Reports** - Markdown reports with price changes
- ✅ **No API Key** - Free data sources, no registration needed

## Quick Start

```bash
# Install
npm install

# Add assets to watchlist
finance-watcher add BTC --type crypto
finance-watcher add AAPL --type stock

# Check current prices
finance-watcher prices

# Set an alert
finance-watcher alert BTC --above 50000

# Generate report
finance-watcher report --output daily-report.md
```

## Commands

| Command | Description |
|---------|-------------|
| `add <symbol>` | Add to watchlist (`--type crypto/stock`) |
| `remove <symbol>` | Remove from watchlist |
| `list` | Show watchlist |
| `prices` | Get current prices |
| `alert <symbol>` | Set price alert (`--above`, `--below`, `--percent`) |
| `check` | Check all alerts |
| `report` | Generate portfolio report |

## Data Sources

- **Crypto**: CoinGecko API (free, no key)
- **Stocks**: Yahoo Finance API (unofficial, free)

## Use Cases

1. **Personal Portfolio** - Track your investments daily
2. **Trading Alerts** - Never miss entry/exit points
3. **Market Research** - Compare crypto vs stock performance
4. **Automated Reports** - Schedule daily summaries

## Integration

Works great with:
- Cron jobs for scheduled checks
- Feishu/Slack webhooks for alerts
- Content Watcher for market news + price data combo

## [Additional Markdown]

### README.md

# Finance Watcher

Stock and crypto price monitoring with alerts and reports.

## Install

```bash
npm install
```

## Usage

```bash
# Add assets
finance-watcher add bitcoin --type crypto
finance-watcher add TSLA --type stock

# Check prices
finance-watcher prices

# Set alerts
finance-watcher alert bitcoin --above 50000

# Generate report
finance-watcher report
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "su707181393-del",
  "slug": "finance-watcher",
  "displayName": "Finance Watcher",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771049546189,
    "commit": "https://github.com/openclaw/skills/commit/8f350c7d31707447c8f1c9d1163d4c2b1e848a3b"
  },
  "history": []
}
```

### bin/finance-watcher.js

```javascript
#!/usr/bin/env node

const { Command } = require('commander');
const chalk = require('chalk');
const fs = require('fs').promises;
const path = require('path');
const os = require('os');
const CryptoAPI = require('../lib/crypto');
const StockAPI = require('../lib/stock');
const AlertEngine = require('../lib/alerts');
const Reporter = require('../lib/reporter');

const program = new Command();
const CONFIG_DIR = path.join(os.homedir(), '.config', 'finance-watcher');
const CONFIG_FILE = path.join(CONFIG_DIR, 'config.json');

async function ensureConfig() {
  try {
    await fs.mkdir(CONFIG_DIR, { recursive: true });
    try {
      await fs.access(CONFIG_FILE);
    } catch {
      await fs.writeFile(CONFIG_FILE, JSON.stringify({
        watchlist: {
          crypto: ['bitcoin', 'ethereum', 'solana'],
          stocks: ['AAPL', 'TSLA', 'NVDA']
        },
        alerts: [],
        currency: 'USD',
        lastPrices: {}
      }, null, 2));
    }
  } catch (e) {
    console.error(chalk.red('Failed to create config:', e.message));
    process.exit(1);
  }
}

async function loadConfig() {
  await ensureConfig();
  const data = await fs.readFile(CONFIG_FILE, 'utf8');
  return JSON.parse(data);
}

async function saveConfig(config) {
  await fs.writeFile(CONFIG_FILE, JSON.stringify(config, null, 2));
}

program
  .name('finance-watcher')
  .description('Stock and crypto price monitoring with alerts')
  .version('1.0.0');

// Add to watchlist
program
  .command('add <symbol>')
  .description('Add symbol to watchlist (e.g., BTC, AAPL)')
  .option('-t, --type <type>', 'Type: crypto or stock', 'crypto')
  .action(async (symbol, options) => {
    const config = await loadConfig();
    const type = options.type.toLowerCase();
    
    if (!config.watchlist[type]) config.watchlist[type] = [];
    
    if (config.watchlist[type].includes(symbol.toUpperCase())) {
      console.log(chalk.yellow(`${symbol} already in watchlist`));
      return;
    }
    
    config.watchlist[type].push(symbol.toUpperCase());
    await saveConfig(config);
    console.log(chalk.green(`✓ Added ${symbol} to ${type} watchlist`));
  });

// Remove from watchlist
program
  .command('remove <symbol>')
  .description('Remove symbol from watchlist')
  .action(async (symbol) => {
    const config = await loadConfig();
    let removed = false;
    
    ['crypto', 'stocks'].forEach(type => {
      const idx = config.watchlist[type]?.indexOf(symbol.toUpperCase());
      if (idx > -1) {
        config.watchlist[type].splice(idx, 1);
        removed = true;
      }
    });
    
    if (removed) {
      await saveConfig(config);
      console.log(chalk.green(`✓ Removed ${symbol}`));
    } else {
      console.log(chalk.yellow(`${symbol} not found in watchlist`));
    }
  });

// List watchlist
program
  .command('list')
  .description('Show watchlist')
  .action(async () => {
    const config = await loadConfig();
    console.log(chalk.bold('\n📊 Watchlist\n'));
    
    console.log(chalk.cyan('Crypto:'));
    config.watchlist.crypto?.forEach(s => console.log(`  • ${s}`));
    
    console.log(chalk.cyan('\nStocks:'));
    config.watchlist.stocks?.forEach(s => console.log(`  • ${s}`));
  });

// Get prices
program
  .command('prices')
  .description('Get current prices for all watchlist items')
  .action(async () => {
    const config = await loadConfig();
    const crypto = new CryptoAPI();
    const stock = new StockAPI();
    
    console.log(chalk.blue('\n🔍 Fetching prices...\n'));
    
    // Crypto prices
    if (config.watchlist.crypto?.length > 0) {
      console.log(chalk.bold('Cryptocurrencies:'));
      console.log(chalk.gray('─'.repeat(50)));
      
      for (const symbol of config.watchlist.crypto) {
        try {
          const data = await crypto.getPrice(symbol.toLowerCase());
          const price = data?.usd || 'N/A';
          const change24h = data?.usd_24h_change;
          
          let changeStr = '';
          if (change24h !== undefined) {
            const color = change24h >= 0 ? chalk.green : chalk.red;
            changeStr = color(` (${change24h > 0 ? '+' : ''}${change24h.toFixed(2)}%)`);
          }
          
          console.log(`${chalk.white(symbol.toUpperCase().padEnd(10))} $${price.toLocaleString()}${changeStr}`);
        } catch (e) {
          console.log(chalk.red(`${symbol}: Failed to fetch`));
        }
      }
    }
    
    // Stock prices
    if (config.watchlist.stocks?.length > 0) {
      console.log(chalk.bold('\nStocks:'));
      console.log(chalk.gray('─'.repeat(50)));
      
      for (const symbol of config.watchlist.stocks) {
        try {
          const data = await stock.getQuote(symbol);
          const price = data?.price || 'N/A';
          const change = data?.change;
          const changePercent = data?.changePercent;
          
          let changeStr = '';
          if (change !== undefined) {
            const color = change >= 0 ? chalk.green : chalk.red;
            changeStr = color(` (${change > 0 ? '+' : ''}$${change.toFixed(2)} ${changePercent > 0 ? '+' : ''}${changePercent.toFixed(2)}%)`);
          }
          
          console.log(`${chalk.white(symbol.padEnd(10))} $${price.toLocaleString()}${changeStr}`);
        } catch (e) {
          console.log(chalk.red(`${symbol}: Failed to fetch`));
        }
      }
    }
    
    console.log();
  });

// Set price alert
program
  .command('alert <symbol>')
  .description('Set price alert (e.g., alert BTC --above 50000)')
  .option('-a, --above <price>', 'Alert when price goes above')
  .option('-b, --below <price>', 'Alert when price goes below')
  .option('-p, --percent <percent>', 'Alert on % change (e.g., 5 for 5%)')
  .action(async (symbol, options) => {
    if (!options.above && !options.below && !options.percent) {
      console.log(chalk.yellow('Please specify --above, --below, or --percent'));
      return;
    }
    
    const config = await loadConfig();
    config.alerts.push({
      id: Date.now().toString(),
      symbol: symbol.toUpperCase(),
      above: options.above ? parseFloat(options.above) : null,
      below: options.below ? parseFloat(options.below) : null,
      percent: options.percent ? parseFloat(options.percent) : null,
      createdAt: new Date().toISOString(),
      triggered: false
    });
    
    await saveConfig(config);
    console.log(chalk.green(`✓ Alert set for ${symbol}`));
  });

// Check alerts
program
  .command('check')
  .description('Check all alerts against current prices')
  .action(async () => {
    const config = await loadConfig();
    const alerts = new AlertEngine(config);
    const crypto = new CryptoAPI();
    const stock = new StockAPI();
    
    console.log(chalk.blue('\n🔔 Checking alerts...\n'));
    
    const triggered = await alerts.checkAll(crypto, stock);
    
    if (triggered.length === 0) {
      console.log(chalk.gray('No alerts triggered.'));
    } else {
      triggered.forEach(alert => {
        console.log(chalk.yellow(`⚠️  ${alert.symbol}: ${alert.message}`));
      });
    }
  });

// Generate report
program
  .command('report')
  .description('Generate portfolio report')
  .option('-o, --output <file>', 'Save to file')
  .action(async (options) => {
    const config = await loadConfig();
    const reporter = new Reporter(config);
    const crypto = new CryptoAPI();
    const stock = new StockAPI();
    
    console.log(chalk.blue('\n📈 Generating report...\n'));
    
    const report = await reporter.generate(crypto, stock);
    
    if (options.output) {
      await fs.writeFile(options.output, report);
      console.log(chalk.green(`✓ Report saved to: ${options.output}`));
    } else {
      console.log(report);
    }
  });

program.parse();
```

### lib/alerts.js

```javascript
class AlertEngine {
  constructor(config) {
    this.config = config;
    this.alerts = config.alerts || [];
  }

  async checkAll(cryptoAPI, stockAPI) {
    const triggered = [];
    
    for (const alert of this.alerts) {
      if (alert.triggered) continue;
      
      try {
        let currentPrice;
        
        // Try crypto first, then stock
        try {
          const data = await cryptoAPI.getPrice(alert.symbol.toLowerCase());
          currentPrice = data.usd;
        } catch {
          const data = await stockAPI.getQuote(alert.symbol);
          currentPrice = data.price;
        }
        
        const result = this.checkAlert(alert, currentPrice);
        if (result.triggered) {
          triggered.push({
            ...alert,
            message: result.message,
            currentPrice
          });
          alert.triggered = true;
        }
      } catch (e) {
        console.log(`Failed to check alert for ${alert.symbol}: ${e.message}`);
      }
    }
    
    return triggered;
  }

  checkAlert(alert, currentPrice) {
    // Check price thresholds
    if (alert.above && currentPrice > alert.above) {
      return {
        triggered: true,
        message: `Price $${currentPrice.toLocaleString()} is above $${alert.above.toLocaleString()}`
      };
    }
    
    if (alert.below && currentPrice < alert.below) {
      return {
        triggered: true,
        message: `Price $${currentPrice.toLocaleString()} is below $${alert.below.toLocaleString()}`
      };
    }
    
    return { triggered: false };
  }
}

module.exports = AlertEngine;
```

### lib/crypto.js

```javascript
const axios = require('axios');

class CryptoAPI {
  constructor() {
    this.baseURL = 'https://api.coingecko.com/api/v3';
    this.timeout = 10000;
  }

  async getPrice(id) {
    try {
      const response = await axios.get(`${this.baseURL}/simple/price`, {
        params: {
          ids: id,
          vs_currencies: 'usd',
          include_24hr_change: true
        },
        timeout: this.timeout
      });
      
      return response.data[id];
    } catch (error) {
      throw new Error(`Failed to fetch crypto price: ${error.message}`);
    }
  }

  async getPrices(ids) {
    try {
      const response = await axios.get(`${this.baseURL}/simple/price`, {
        params: {
          ids: ids.join(','),
          vs_currencies: 'usd',
          include_24hr_change: true
        },
        timeout: this.timeout
      });
      
      return response.data;
    } catch (error) {
      throw new Error(`Failed to fetch crypto prices: ${error.message}`);
    }
  }

  async getTopCoins(limit = 10) {
    try {
      const response = await axios.get(`${this.baseURL}/coins/markets`, {
        params: {
          vs_currency: 'usd',
          order: 'market_cap_desc',
          per_page: limit,
          page: 1
        },
        timeout: this.timeout
      });
      
      return response.data;
    } catch (error) {
      throw new Error(`Failed to fetch top coins: ${error.message}`);
    }
  }
}

module.exports = CryptoAPI;
```

### lib/reporter.js

```javascript
class Reporter {
  constructor(config) {
    this.config = config;
  }

  async generate(cryptoAPI, stockAPI) {
    const date = new Date().toLocaleDateString('zh-CN', {
      year: 'numeric',
      month: 'long',
      day: 'numeric',
      weekday: 'long'
    });

    let report = `# 📊 投资组合日报\n\n`;
    report += `**生成时间**: ${date}  \n`;
    report += `**货币**: ${this.config.currency || 'USD'}  \n\n`;
    report += `---\n\n`;

    // Crypto section
    if (this.config.watchlist.crypto?.length > 0) {
      report += `## 💎 加密货币\n\n`;
      
      for (const symbol of this.config.watchlist.crypto) {
        try {
          const data = await cryptoAPI.getPrice(symbol.toLowerCase());
          const price = data?.usd || 'N/A';
          const change24h = data?.usd_24h_change;
          
          report += `### ${symbol.toUpperCase()}\n`;
          report += `- **价格**: $${price.toLocaleString()}\n`;
          if (change24h !== undefined) {
            const emoji = change24h >= 0 ? '📈' : '📉';
            report += `- **24h 变化**: ${emoji} ${change24h > 0 ? '+' : ''}${change24h.toFixed(2)}%\n`;
          }
          report += `\n`;
        } catch (e) {
          report += `### ${symbol.toUpperCase()}\n- 数据获取失败\n\n`;
        }
      }
    }

    // Stock section
    if (this.config.watchlist.stocks?.length > 0) {
      report += `## 📈 股票\n\n`;
      
      for (const symbol of this.config.watchlist.stocks) {
        try {
          const data = await stockAPI.getQuote(symbol);
          const emoji = data.change >= 0 ? '📈' : '📉';
          
          report += `### ${symbol}\n`;
          report += `- **价格**: $${data.price.toLocaleString()}\n`;
          report += `- **涨跌**: ${emoji} $${data.change > 0 ? '+' : ''}${data.change.toFixed(2)} (${data.changePercent > 0 ? '+' : ''}${data.changePercent.toFixed(2)}%)\n`;
          report += `- **货币**: ${data.currency}\n\n`;
        } catch (e) {
          report += `### ${symbol}\n- 数据获取失败\n\n`;
        }
      }
    }

    // Active alerts
    if (this.config.alerts?.length > 0) {
      report += `## 🔔 活跃警报\n\n`;
      const activeAlerts = this.config.alerts.filter(a => !a.triggered);
      
      if (activeAlerts.length === 0) {
        report += `暂无活跃警报\n\n`;
      } else {
        activeAlerts.forEach(alert => {
          report += `- **${alert.symbol}**: `;
          if (alert.above) report += `突破 $${alert.above.toLocaleString()}`;
          if (alert.below) report += `跌破 $${alert.below.toLocaleString()}`;
          if (alert.percent) report += `波动超过 ${alert.percent}%`;
          report += `\n`;
        });
        report += `\n`;
      }
    }

    report += `---\n\n`;
    report += `*Generated by Finance Watcher*  \n`;
    report += `*Data from CoinGecko & Yahoo Finance*  \n`;
    report += `*Powered by OpenClaw* 🐾`;

    return report;
  }
}

module.exports = Reporter;
```

### lib/stock.js

```javascript
const axios = require('axios');

class StockAPI {
  constructor() {
    // Using Yahoo Finance API (unofficial but widely used)
    this.baseURL = 'https://query1.finance.yahoo.com/v8/finance/chart';
    this.timeout = 10000;
  }

  async getQuote(symbol) {
    try {
      const response = await axios.get(`${this.baseURL}/${symbol}`, {
        params: {
          interval: '1d',
          range: '1d'
        },
        timeout: this.timeout,
        headers: {
          'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
      });
      
      const result = response.data.chart?.result?.[0];
      if (!result) throw new Error('No data available');
      
      const meta = result.meta;
      const price = meta.regularMarketPrice;
      const prevClose = meta.previousClose || meta.chartPreviousClose;
      const change = price - prevClose;
      const changePercent = (change / prevClose) * 100;
      
      return {
        symbol: symbol.toUpperCase(),
        price: price,
        change: change,
        changePercent: changePercent,
        currency: meta.currency,
        marketTime: meta.regularMarketTime
      };
    } catch (error) {
      throw new Error(`Failed to fetch stock quote: ${error.message}`);
    }
  }

  async getQuotes(symbols) {
    const results = {};
    for (const symbol of symbols) {
      try {
        results[symbol] = await this.getQuote(symbol);
      } catch (e) {
        results[symbol] = { error: e.message };
      }
    }
    return results;
  }
}

module.exports = StockAPI;
```

### package.json

```json
{
  "name": "finance-watcher",
  "version": "1.0.0",
  "description": "Stock and crypto price monitoring with alerts and daily reports",
  "main": "bin/finance-watcher.js",
  "bin": {
    "finance-watcher": "./bin/finance-watcher.js"
  },
  "scripts": {
    "test": "echo \"Error: no test specified\" && exit 1"
  },
  "keywords": ["stock", "crypto", "finance", "price", "alert", "monitoring"],
  "author": "Claw",
  "license": "MIT",
  "dependencies": {
    "axios": "^1.6.0",
    "commander": "^11.1.0",
    "chalk": "^4.1.2"
  }
}
```

