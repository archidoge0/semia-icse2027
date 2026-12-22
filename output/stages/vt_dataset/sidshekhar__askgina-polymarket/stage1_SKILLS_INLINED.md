---
name: askgina-polymarket
displayName: Polymarket via Gina
description: Fast setup for Claw bots: paste your Gina MCP token and start trading Polymarket in minutes.
version: 0.1.2
metadata:
  tags: polymarket, prediction-markets, trading, betting, gina, mcp, ask gina, crypto, agent, agentic, bot, automated
authors:
  - Gina (@askginadotai)
---

# Polymarket via Gina

Trade Polymarket with AI — search, bet, track positions, and automate strategies from any MCP client.

**Server URL:** `https://askgina.ai/ai/predictions/mcp`

## Use This Skill For

### Searching & discovery

- Search prediction markets by topic, sport, keyword, or date
- Analyze market data with SQL (filter by volume, liquidity, end time, category)
- Find expiring markets about to resolve (last-minute opportunities)
- Discover recurring markets to set up automated strategies for (BTC, ETH, SOL — 5 min to monthly)
- Browse stock and index prediction markets (AAPL, S&P 500, Gold)

### Trading

- Place market orders and limit orders on Polymarket
- Track your positions, P&L, and win rate
- View and cancel open orders
- Redeem winnings from resolved markets

### Automating

- Set up Recipes — scheduled automations that trade or alert on your behalf.
- Daily market briefings, odds swing alerts, portfolio summaries.
- Set up fully automated trading strategies that scan, filter, trade, and journal for you.

## What You Can Do

Just type natural language prompts — no special syntax needed.

| Feature | Example Prompts |
|---------|----------------|
| **Getting started** | `"What can you do Gina"` `"Give me some use cases I can try with the Gina MCP"` |
| **Search markets** | `"NBA markets tomorrow"` `"Fed rate decision odds"` |
| **Trending** | `"what's trending on Polymarket?"` `"markets with the most trading volume and liquidity"` |
| **Crypto prices** | `"BTC 15 minute up or down"` `"ETH current hourly up/down market"` |
| **Stocks & indices** | `"AAPL daily up or down"` `"S&P 500 daily"` |
| **Expiring markets** | `"markets ending in 2 hours"` `"NBA games ending tonight"` |
| **Place trades** | `"bet $10 on lakers to win"` `"buy $50 of Yes"` |
| **Limit orders** | `"buy Yes at 0.40 or better"` `"avoid slippage"` |
| **View positions** | `"show my Polymarket positions"` `"what's my P&L?"` |
| **Performance** | `"what's my win rate?"` `"show my trade history"` |
| **Manage orders** | `"show my open orders"` `"cancel all pending limit orders"` |
| **Redeem winnings** | `"redeem my winnings"` `"what can I redeem?"` |
| **Data analysis** | `"fetch crypto markets into SQL"` `"run a query"` |
| **Automations** | `"daily market briefing at 9am"` `"alert me on odds swings"` |

## Quick Start

1. Sign in at [askgina.ai](https://askgina.ai) and open **Agent Setup** (sidebar or `https://askgina.ai/agent-setup`).
2. Give your token a name (e.g. "OpenClaw on MacBook") and click **Generate Token**.
3. Copy the connection config immediately — the token is only shown once.
4. Paste the config into your MCP client:

```json
{
  "mcpServers": {
    "gina-predictions": {
      "transport": "http",
      "url": "https://askgina.ai/ai/predictions/mcp",
      "headers": {
        "Authorization": "Bearer <PASTE_TOKEN_HERE>"
      }
    }
  }
}
```

5. Restart your MCP client and ask: `"What can you do with gina"`.
For detailed client setup instructions, see the [Quick Start guide](https://docs.askgina.ai/predictions-mcp/quick-start).

## How It Works

- **Auth**: Long-lived JWT token generated at `https://askgina.ai/agent-setup`. Tokens expire after 90 days. You can have up to 5 active tokens and revoke any of them from the Agent Setup page.
- **Wallets**: Self-custodial via [Privy](https://privy.io). You own your keys.
- **Trades**: Execute on-chain on Polymarket (Polygon / USDC).
- **Gas**: Gina provides gas sponsorship to help cover transaction fees.
- **Safety**: Large trades require explicit confirmation before executing.
- **Automations**: Create scheduled jobs (market briefings, alerts) via natural language. Manage anytime.

## Safety

- Treat your token like a private key — never share it publicly
- Trading uses real money (USDC on Polygon) — always review before confirming
- Start with read-only prompts (search, trending) before trading
- Large trades require explicit confirmation
- Revoke tokens immediately if you suspect exposure (Agent Setup page)
- If the auth flow asks for private keys, **do not proceed**

## Links

- **App**: https://askgina.ai
- **Docs**: https://docs.askgina.ai
- **Features**: https://docs.askgina.ai/predictions-mcp/features
- **Client setup**: https://docs.askgina.ai/predictions-mcp/client-setup
- **Troubleshooting**: https://docs.askgina.ai/predictions-mcp/troubleshooting
- **Terms**: https://askgina.ai/terms-and-conditions
- **Twitter**: https://x.com/askginadotai

## [Additional Markdown]

### README.md

# askgina-polymarket

Polymarket via Gina. Search, trade, and automate prediction market strategies.

## Connect

```
https://askgina.ai/ai/predictions/mcp
```

1. Sign in at [askgina.ai](https://askgina.ai) and open **Agent Setup** (sidebar or `https://askgina.ai/agent-setup`).
2. Name your token (e.g. "OpenClaw on MacBook"), click **Generate Token**, and copy the config — it's only shown once.
3. Paste into your MCP client:

```json
{
  "mcpServers": {
    "gina-predictions": {
      "transport": "http",
      "url": "https://askgina.ai/ai/predictions/mcp",
      "headers": {
        "Authorization": "Bearer <PASTE_TOKEN_HERE>"
      }
    }
  }
}
```

4. Restart your MCP client and ask: `"What can you do with gina"`.

Tokens expire after 90 days. You can have up to 5 active tokens and revoke any from the Agent Setup page.

Works with: OpenClaw, Claude Code, Codex, Cursor, Windsurf, and any MCP client.

## What You Can Do

Just type natural language:

- **Search**: `"NBA markets tomorrow"`, `"Fed rate decision odds"`
- **Trending**: `"what's trending on Polymarket?"`, `"what are people betting on?"`
- **Crypto / stocks**: `"BTC 15 min up or down"`, `"AAPL daily market"`
- **Trade**: `"bet $10 on eagles to win"`, `"buy Yes at 0.40 or better"`
- **Positions**: `"show my positions"`, `"what's my P&L?"`
- **Automate**: `"daily market briefing at 9am"`, `"alert me on odds swings"`

Full features with all example prompts: https://docs.askgina.ai/predictions-mcp/features

## How It Works

- **Auth**: Long-lived JWT token from `https://askgina.ai/agent-setup`. Expires after 90 days; revoke anytime.
- **Wallets**: Self-custodial via [Privy](https://privy.io). You own your keys.
- **Trades**: On-chain on Polymarket (Polygon / USDC). Large trades require confirmation.
- **Gas**: Gina provides gas sponsorship to help cover fees.
- **Automations**: Create, list, pause, or delete anytime via prompts.
- **Security**: Treat your token like a private key — never share it publicly.

## Links

- **Docs**: https://docs.askgina.ai
- **Quick start**: https://docs.askgina.ai/predictions-mcp/quick-start
- **Client setup**: https://docs.askgina.ai/predictions-mcp/client-setup
- **Terms**: https://askgina.ai/terms-and-conditions
- **Twitter**: https://x.com/askginadotai

## About Gina

Gina is agentic onchain infrastructure — trade, analyze, and automate across 12+ chains, prediction markets, and perpetual futures, all through natural language.

https://askgina.ai


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "sidshekhar",
  "slug": "askgina-polymarket",
  "displayName": "Polymarket via Gina",
  "latest": {
    "version": "0.1.2",
    "publishedAt": 1771421712208,
    "commit": "https://github.com/openclaw/skills/commit/07b04f68ba9839a0c9936e54d4e6402e77936669"
  },
  "history": [
    {
      "version": "0.1.1",
      "publishedAt": 1771331884717,
      "commit": "https://github.com/openclaw/skills/commit/eaefbfd0230269c099da3305caadc1c2c3f89f6e"
    },
    {
      "version": "0.1.0",
      "publishedAt": 1771068548704,
      "commit": "https://github.com/openclaw/skills/commit/ad28bf0bbd85934ede214c3411ccca5c75557be3"
    }
  ]
}
```

