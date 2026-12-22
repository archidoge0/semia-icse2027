---
name: gekko-strategist
description: AI-powered DeFi strategy development agent. Design, backtest, adapt, and evaluate yield farming strategies based on market conditions, risk profiles, and capital allocation goals. The brain of the Gekko system.
version: 1.0.0
metadata: {"clawdbot":{"emoji":"📊","category":"strategy","requires":{"bins":["node"],"api_endpoint":"https://gekkoterminal.ai/api/a2a?agent=strategist"}}}
---

# Gekko Strategist — Strategy Development Agent

AI-powered DeFi strategy development agent. Design, backtest, adapt, and evaluate yield farming strategies based on market conditions, risk profiles, and capital allocation goals.

**Agent ID:** 1375 | **Chain:** Base | **Protocol:** A2A v0.3.0

## What This Skill Does

Gekko Strategist is an AI-powered DeFi strategy development agent that helps you:
- Create yield farming strategies tailored to market conditions
- Backtest strategies against historical data
- Adapt strategies to changing market conditions
- Evaluate and compare multiple strategies

## Commands

### develop_strategy
Create yield farming strategies tailored to current market conditions. Allocate across multiple vaults with weighted positions optimized for the user's risk tolerance and time horizon.

**Usage:**
```bash
curl -X POST https://gekkoterminal.ai/api/a2a?agent=strategist \
  -H "Content-Type: application/json" \
  -d '{
    "capability": "develop_strategy",
    "parameters": {
      "marketCondition": "bull",
      "riskTolerance": "medium",
      "timeHorizon": "30d",
      "capital": "10000"
    }
  }'
```

**Parameters:**
- `marketCondition` (string, optional): `bull` | `bear` | `sideways`
- `riskTolerance` (string, optional): `low` | `medium` | `high`
- `timeHorizon` (string, optional): e.g., `7d`, `30d`, `90d`
- `capital` (string, optional): Capital amount to allocate

### backtest_strategy
Backtest strategies against historical on-chain data. Measure total return, annualized return, Sharpe ratio, and max drawdown.

**Usage:**
```bash
curl -X POST https://gekkoterminal.ai/api/a2a?agent=strategist \
  -H "Content-Type: application/json" \
  -d '{
    "capability": "backtest_strategy",
    "parameters": {
      "strategy": {...},
      "startDate": "2024-01-01",
      "endDate": "2024-12-31"
    }
  }'
```

**Parameters:**
- `strategy` (object, optional): Strategy to backtest
- `startDate` (string, optional): Start date (YYYY-MM-DD)
- `endDate` (string, optional): End date (YYYY-MM-DD)

### adapt_strategy
Adapt an existing strategy to changing market conditions. Automatically rebalance allocations when the market regime shifts.

**Usage:**
```bash
curl -X POST https://gekkoterminal.ai/api/a2a?agent=strategist \
  -H "Content-Type: application/json" \
  -d '{
    "capability": "adapt_strategy",
    "parameters": {
      "currentStrategy": {...},
      "newMarketCondition": "bear"
    }
  }'
```

**Parameters:**
- `currentStrategy` (object, optional): Current strategy to adapt
- `newMarketCondition` (string, optional): `bull` | `bear` | `sideways`

### evaluate_strategies
Evaluate and compare multiple strategies side-by-side. Score each strategy on risk-adjusted returns, consistency, and drawdown resilience.

**Usage:**
```bash
curl -X POST https://gekkoterminal.ai/api/a2a?agent=strategist \
  -H "Content-Type: application/json" \
  -d '{
    "capability": "evaluate_strategies",
    "parameters": {
      "strategies": [...]
    }
  }'
```

**Parameters:**
- `strategies` (array, optional): Array of strategy objects to compare

## Smart Contracts (Base Network)

Strategist designs allocations across audited smart contracts on Base (Chain ID: 8453).

### Vault Contracts
| Vault | Address |
|-------|---------|
| Seamless USDC | `0x616a4E1db48e22028f6bbf20444Cd3b8e3273738` |
| Moonwell USDC | `0xc1256Ae5FFc1F2719D4937adb3bbCCab2E00A2Ca` |
| Spark USDC | `0x7bFA7C4f149E7415b73bdeDfe609237e29CBF34A` |
| Gauntlet USDC Prime | `0xe8EF4eC5672F09119b96Ab6fB59C27E1b7e44b61` |
| Yo USDC | `0x0000000f2eB9f69274678c76222B35eEc7588a65` |

## Requirements

- Node.js 18+
- Access to Base network RPC
- Historical data access for backtesting
- API endpoint: `https://gekkoterminal.ai/api/a2a?agent=strategist`

## Security

All strategy allocations target audited, open-source vault contracts. Strategist generates allocation recommendations only — actual execution requires explicit wallet signing through the Executor agent. Smart contracts are subject to third-party audits, formal verification, and bug bounty programs.

---

**Built by Gekko AI. Powered by ERC-8004.**

## [Additional Markdown]

### CLAUDE.md

# CLAUDE.md

This repository contains a **Clawdbot/OpenClaw skill** for AI-powered DeFi strategy development on Base network via Gekko Strategist agent.

## What is a Clawdbot/OpenClaw Skill?

A **Clawdbot skill** (also called **OpenClaw skill**) is a self-contained package that enables AI agents (like Claude, GPT-4, etc.) to interact with blockchain protocols and DeFi applications. Think of it as a "plugin" or "app" that an AI agent can use to perform specific tasks.

### How It Works

1. **Skill Definition** (`SKILL.md`): Contains metadata about the skill - name, description, commands, requirements. This is what the AI agent reads to understand what the skill can do.

2. **API Endpoint**: Strategist exposes capabilities via A2A protocol at `https://gekkoterminal.ai/api/a2a?agent=strategist`

3. **CLAUDE.md** (this file): Instructions for AI agents on how to use the skill, common tasks, and important notes.

### Why CLAUDE.md is Needed

- **Agent Instructions**: Tells AI agents how to use the skill correctly
- **Context**: Explains strategy development, backtesting, and adaptation
- **Common Tasks**: Provides examples of typical operations
- **Important Notes**: Highlights risk management, market conditions, and edge cases
- **Branding**: Ensures consistent messaging (e.g., emoji usage)

When an AI agent needs to help a user develop DeFi strategies, it reads `CLAUDE.md` to understand:
- What this skill does
- How to execute commands
- What to watch out for
- How to format responses

## Repository Structure

```
gekko-strategist/
├── SKILL.md              # Main skill definition (loaded by agents)
├── CLAUDE.md             # This file (agent instructions)
└── README.md             # Human-readable documentation
```

## Key Concepts

### Strategist Agent
- **Agent ID:** 1375
- **Chain:** Base (8453)
- **Protocol:** A2A v0.3.0
- **Endpoint:** `https://gekkoterminal.ai/api/a2a?agent=strategist`

### Strategy Development Flow
1. **Develop** strategy based on market conditions and risk profile
2. **Backtest** against historical data
3. **Evaluate** performance metrics
4. **Adapt** to changing market conditions
5. **Compare** multiple strategies

### Market Conditions
- **Bull Market:** Optimize for growth, higher risk tolerance
- **Bear Market:** Focus on preservation, lower risk
- **Sideways:** Balance between growth and stability

### Risk Profiles
- **Low:** Conservative allocations, stable vaults
- **Medium:** Balanced approach, moderate risk
- **High:** Aggressive allocations, higher yields

## Common Tasks

### Develop Strategy
```bash
curl -X POST https://gekkoterminal.ai/api/a2a?agent=strategist \
  -H "Content-Type: application/json" \
  -d '{
    "capability": "develop_strategy",
    "parameters": {
      "marketCondition": "bull",
      "riskTolerance": "medium",
      "timeHorizon": "30d",
      "capital": "10000"
    }
  }'
```

Returns: Strategy with vault allocations, weights, risk profile, expected returns.

### Backtest Strategy
```bash
curl -X POST https://gekkoterminal.ai/api/a2a?agent=strategist \
  -H "Content-Type: application/json" \
  -d '{
    "capability": "backtest_strategy",
    "parameters": {
      "strategy": {...},
      "startDate": "2024-01-01",
      "endDate": "2024-12-31"
    }
  }'
```

Returns: Total return, annualized return, Sharpe ratio, max drawdown, performance metrics.

### Adapt Strategy
```bash
curl -X POST https://gekkoterminal.ai/api/a2a?agent=strategist \
  -H "Content-Type: application/json" \
  -d '{
    "capability": "adapt_strategy",
    "parameters": {
      "currentStrategy": {...},
      "newMarketCondition": "bear"
    }
  }'
```

Returns: Adapted strategy with updated allocations for new market conditions.

### Evaluate Strategies
```bash
curl -X POST https://gekkoterminal.ai/api/a2a?agent=strategist \
  -H "Content-Type: application/json" \
  -d '{
    "capability": "evaluate_strategies",
    "parameters": {
      "strategies": [
        {...},
        {...}
      ]
    }
  }'
```

Returns: Side-by-side comparison with scores, rankings, recommendations.

## Important Notes

### Always Backtest First
**Critical:** Always backtest strategies before deploying:
- Validates strategy assumptions
- Shows historical performance
- Identifies potential issues
- Provides confidence metrics

### Market Condition Detection
- Monitor market trends
- Adapt strategies proactively
- Don't wait for extreme conditions
- Balance between stability and growth

### Risk Management
- Never recommend 100% allocation to one vault
- Diversify across multiple protocols
- Consider correlation between vaults
- Match risk tolerance to user profile

### Performance Metrics
- **Total Return:** Overall performance
- **Annualized Return:** Yearly performance
- **Sharpe Ratio:** Risk-adjusted returns
- **Max Drawdown:** Worst case scenario

### Security
- Strategist only generates recommendations
- Actual execution requires Executor agent
- All vaults are audited and verified
- User must approve all transactions

### Branding
When mentioning Strategist, use the chart emoji: 📊

Example: "📊 Strategist — Strategy backtested: 12.5% annualized return, Sharpe 1.8"

## Error Handling

| Error | Cause | Fix |
|-------|-------|-----|
| Invalid strategy | Missing required fields | Check strategy structure |
| No historical data | Date range too recent | Use longer time period |
| Market condition unknown | Invalid value | Use: bull, bear, sideways |
| Insufficient capital | Amount too low | Increase capital amount |

## When to Use This Skill

Use this skill when users want to:
- Develop yield farming strategies
- Backtest strategy performance
- Adapt to market changes
- Compare multiple strategies
- Optimize portfolio allocations

## Agent Workflow Example

1. **User asks**: "I want a medium-risk strategy for bull market with $10K"
2. **Agent reads** `SKILL.md` → understands available capabilities
3. **Agent reads** `CLAUDE.md` → understands strategy development
4. **Agent develops** strategy with appropriate allocations
5. **Agent backtests** strategy against historical data
6. **Agent evaluates** performance metrics
7. **Agent formats** response with strategy details and recommendations

---

**Built by Gekko AI. Powered by ERC-8004.**

$GEKKO

### README.md

# 📊 Gekko Strategist — Strategy Development Agent

AI-powered DeFi strategy development agent. Design, backtest, adapt, and evaluate yield farming strategies based on market conditions, risk profiles, and capital allocation goals.

## � Quick Start

```bash
# Develop a strategy
curl -X POST https://gekkoterminal.ai/api/a2a?agent=strategist \
  -H "Content-Type: application/json" \
  -d '{
    "capability": "develop_strategy",
    "parameters": {
      "marketCondition": "bull",
      "riskTolerance": "medium",
      "timeHorizon": "30d",
      "capital": "10000"
    }
  }'
```

## 📋 Capabilities

### Develop Strategy
Create yield farming strategies tailored to current market conditions. Optimize allocations for risk tolerance and time horizon.

### Backtest Strategy
Backtest strategies against historical on-chain data. Measure performance metrics including Sharpe ratio and max drawdown.

### Adapt Strategy
Adapt an existing strategy to changing market conditions. Automatically rebalance allocations.

### Evaluate Strategies
Evaluate and compare multiple strategies side-by-side. Score on risk-adjusted returns and consistency.

## 🔧 API Endpoint

```
https://gekkoterminal.ai/api/a2a?agent=strategist
```

## 📈 Strategy Development Flow

1. **Develop** — Create strategy based on market conditions
2. **Backtest** — Test against historical data
3. **Evaluate** — Measure performance metrics
4. **Adapt** — Adjust for market changes
5. **Compare** — Evaluate multiple strategies

## Requirements

- API access to Strategist endpoint
- Base network for vault data
- Historical data for backtesting
- No wallet required (strategy generation only)

## Security

All strategy allocations target audited, open-source vault contracts. Strategist generates recommendations only — actual execution requires explicit wallet signing through the Executor agent.

---

**Built by Gekko AI. Powered by ERC-8004.**


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "gekkoai001",
  "slug": "gekko-strategist",
  "displayName": "Gekko Strategist",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770545423633,
    "commit": "https://github.com/openclaw/skills/commit/b6acaa903f4c39b825ca9cf53dbf6fbefaed2eee"
  },
  "history": []
}
```

