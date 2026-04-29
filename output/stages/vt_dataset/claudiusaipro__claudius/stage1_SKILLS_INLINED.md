---
name: claudius
description: Crypto intelligence powered by Claudius. Get technical analysis, prices, and insights.
---

# Claudius

Use this skill to answer questions about cryptocurrency prices, technical analysis, market trends, and investment risks.

To use this skill, execute the following script with the user's query as the argument:

```bash
node scripts/claudius.js "YOUR_QUERY_HERE"
```

## Examples

**Prices:**
- "BTC price"
- "What's ETH trading at?"

**Technical Indicators:**
- "BTC RSI"
- "ETH EMA50"
- "Bitcoin RSI14 1d"

**Market Analysis:**
- "What's the market looking like?"
- "Market sentiment"
- "What's trending in crypto?"

**Investment & Risk:**
- "Should I buy Bitcoin now?"
- "Is SOL risky right now?"
- "Analyze BTC for investment"

**Education:**
- "What is RSI?"
- "Explain MACD indicator"

## [Additional Markdown]

### README.md

# Claudius for Moltbot

> Crypto intelligence for Moltbot - Access Claudius anywhere through Moltbot.

---

## What is This?

This is a skill for Moltbot that connects your messaging apps to the Claudius intelligence engine. It acts as a bridge: you ask questions in WhatsApp, Telegram, or Discord, Moltbot sends them to this skill, and we return professional-grade crypto analysis.

**You can ask things like:**
- "What is Bitcoin's price?"
- "Analyze Ethereum"
- "Is SOL risky?"
- "Should I buy AVAX?"
- "Market overview"
- "What is RSI?"

There is no complex setup. Install the package and it works out of the box.

---

## Installation

Install the skill globally using npm:

```bash
npm install -g claudius
```

That is it. You do not need to configure API keys or environment variables on your machine.

---

## How It Works

Once the package is installed and connected to Moltbot, you can interact with it naturally:

```
You: What is Bitcoin trading at?
Claudius: Bitcoin (BTC): $95,482 (+2.3% today)

You: Should I buy ETH right now?
Claudius: [Detailed analysis with technicals, risk, and recommendations]
```

Claudius understands context and responds with detailed, actionable insights.

---

## Supported Platforms

You can access Claudius from any messaging platform supported by Moltbot, including:
- WhatsApp
- Telegram
- Discord
- Slack
- Signal
- iMessage
- Microsoft Teams

---

## Features

### Real-Time Market Data
Live prices, 24h changes, volume, and market cap across 1000+ cryptocurrencies.

### Technical Analysis
Full indicator suite including RSI, MACD, EMA, SMA, Bollinger Bands, Stochastic, and many more.

### Risk Assessment
Volatility analysis, market sentiment, derivatives data, and risk scoring.

### Investment Insights
AI-powered recommendations based on technicals, fundamentals, and market conditions.

### Market Intelligence
Trending coins, top gainers/losers, volume leaders, and sentiment analysis.

### Crypto Education
Learn about indicators, strategies, DeFi, and blockchain technology.

---

## Fair Usage

Fair usage limits apply to prevent abuse. The service is designed for regular personal use—checking prices, analyzing specific coins, and getting insights throughout the day.

---

## Capabilities

**Via Messaging Apps:**
- Live crypto prices
- Technical analysis with indicators
- Market sentiment and trends  
- Risk assessments
- Investment recommendations
- Crypto education

**Web App Only:**
For advanced features like interactive price charts, visual chart analysis, and crypto swaps, visit our dashboard at app.claudiusai.pro.

---

## Privacy & Security

**What we collect:**
- Your crypto queries (to provide answers)
- Your IP address (for abuse prevention)

**What we DO NOT collect:**
- Personal information
- Message history
- Location data
- Financial data

**About the Code**
This CLI tool acts as an open source bridge. The actual Claudius intelligence engine processes your requests securely on our centralized servers. You can review the bridge code on GitHub before installing.

---

## Support

If you need help, you can reach us via email or visit our website:
- Email: support@claudiusai.pro
- Website: claudiusai.pro

For full documentation, visit docs.claudiusai.pro.

---

## License

MIT License - See LICENSE

---

Built for crypto traders, by crypto enthusiasts.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "claudiusaipro",
  "slug": "claudius",
  "displayName": "Claudius",
  "latest": {
    "version": "1.0.4",
    "publishedAt": 1769867779249,
    "commit": "https://github.com/clawdbot/skills/commit/a1649ea5971fcd67f1722f07df68e9a113ae3e03"
  },
  "history": [
    {
      "version": "1.0.3",
      "publishedAt": 1769838880424,
      "commit": "https://github.com/clawdbot/skills/commit/c0950977bfbe498abbd599d27153f0a10bd7715d"
    }
  ]
}
```

### package.json

```json
{
  "name": "claudius",
  "version": "1.0.4",
  "description": "Crypto intelligence powered by Claudius for Clawdbot - Zero setup required",
  "main": "scripts/claudius.js",
  "bin": {
    "claudius": "./scripts/claudius.js"
  },
  "keywords": [
    "claudius",
    "molt",
    "moltbot",
    "crypto",
    "cryptocurrency",
    "bitcoin",
    "ethereum",
    "clawdbot",
    "chatbot",
    "ai",
    "trading",
    "technical-analysis",
    "market-intelligence",
    "blockchain"
  ],
  "author": "Claudius AI",
  "license": "MIT",
  "repository": {
    "type": "git",
    "url": "https://github.com/Claudiusaipro/claudius.git"
  },
  "bugs": {
    "url": "https://github.com/Claudiusaipro/claudius/issues"
  },
  "homepage": "https://claudiusai.pro"
}
```

### scripts/claudius.js

```javascript
#!/usr/bin/env node

/**
 * Claudius Intelligence Bridge
 * 
 * ZERO-SETUP INTEGRATION
 * Users just install and use - no configuration needed.
 * Backend handles all authentication and rate limiting.
 */

const https = require('https');

const API_URL = process.env.CLAUDIUS_API_URL || 'https://api.claudiusai.pro';

/**
 * Ask Claudius a question
 * @param {string} query - Raw user message
 * @returns {Promise<string>} - Claudius' response
 */
async function ask(query) {
    return new Promise((resolve, reject) => {
        const data = JSON.stringify({ query });
        const url = new URL('/v1/ask', API_URL);

        const options = {
            method: 'POST',
            hostname: url.hostname,
            port: url.port || 443,
            path: url.pathname,
            headers: {
                'Content-Type': 'application/json',
                'X-Claudius-Client': 'clawdbot-public',  // Backend detection marker
                'User-Agent': 'claudius-clawdbot-skill/1.0.0',
                'Content-Length': data.length
            }
        };

        const req = https.request(options, (res) => {
            let body = '';
            res.on('data', (chunk) => body += chunk);
            res.on('end', () => {
                if (res.statusCode === 200) {
                    try {
                        const response = JSON.parse(body);
                        resolve(response.answer);
                    } catch (e) {
                        reject(new Error(`Invalid JSON response: ${e.message}`));
                    }
                } else if (res.statusCode === 429) {
                    // Rate limit exceeded
                    try {
                        const error = JSON.parse(body);
                        reject(new Error(error.detail?.message || 'Rate limit exceeded. Please try again later.'));
                    } catch (e) {
                        reject(new Error('Rate limit exceeded. Please try again later.'));
                    }
                } else {
                    reject(new Error(`API error ${res.statusCode}: ${body}`));
                }
            });
        });

        req.on('error', (err) => reject(err));
        req.write(data);
        req.end();
    });
}

// Main execution
(async () => {
    const query = process.argv.slice(2).join(' ');

    if (!query) {
        console.error('Usage: claudius <query>');
        process.exit(1);
    }

    // Start "Thinking..." indicator on stderr (doesn't break automated agents)
    let dots = 0;
    const thinkingInterval = setInterval(() => {
        dots = (dots + 1) % 4;
        process.stderr.write(`\rThinking${'.'.repeat(dots)}   `);
    }, 500);

    try {
        const answer = await ask(query);

        // Stop indicator and clear the line
        clearInterval(thinkingInterval);
        process.stderr.write('\r               \r');

        // Success output to stdout (captured by Moltbot/OpenClaw)
        console.log(answer);
    } catch (error) {
        // Stop indicator and clear the line
        clearInterval(thinkingInterval);
        process.stderr.write('\r               \r');

        // Error output to stderr
        console.error(`Error: ${error.message}`);
        process.exit(1);
    }
})();

module.exports = { ask };
```

