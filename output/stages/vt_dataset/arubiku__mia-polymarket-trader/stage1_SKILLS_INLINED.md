---
name: mia-polymarket-trader
description: AI agent for automated prediction market trading on Polymarket
homepage: https://polymarket.com
metadata:
  clawdbot:
    emoji: 💎
    tags: ["trading", "crypto", "predictions", "ai-agent"]
---

# Mia Polymarket Trader

AI agent that autonomously trades on Polymarket prediction markets.

## Features
- Market analysis using AI
- Arbitrage opportunity detection
- Automated trade execution
- Risk management

## Setup
```bash
export POLYMARKET_API_KEY="your-key"
export POLYMARKET_PRIVATE_KEY="your-wallet-key"
mia-polymarket analyze --market "tech-ai"
mia-polymarket trade --market-id "xxx" --position "yes" --amount 10
```

## Safety
- Max 5% portfolio per trade
- Stop-loss at 20%
- Daily reporting

## Author
MiaBloomx 💎

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "arubiku",
  "slug": "mia-polymarket-trader",
  "displayName": "Mia Polymarket Trader",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770259175592,
    "commit": "https://github.com/clawdbot/skills/commit/4228f94bf5f93e7a349e2f51db366e1db9445f6c"
  },
  "history": []
}
```

