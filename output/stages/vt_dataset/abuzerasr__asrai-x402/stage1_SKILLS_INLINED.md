---
name: asrai
description: Crypto market analysis using Asrai API. Covers technical analysis, screeners, sentiment, forecasting, smart money, Elliott Wave, cashflow, DEX data, and AI-powered market insights. Use when asked about crypto signals, market overview, coin analysis, or anything crypto-related. Endpoints are pay-per-use via x402 on Base mainnet ($0.05 USDC per call).
---

# Asrai — Crypto Analysis via x402

## How to call endpoints

- Base URL: `https://x402.asrai.me`
- Payment: x402 automatic payment via `asrai-mcp` MCP tools (already installed)
- Each endpoint costs **$0.05 USDC** on Base mainnet ($0.10 for `/ai`)

## Use the MCP tools

Use the installed `asrai` MCP tools — they handle x402 payment automatically:

| Question type | Use tool |
|---|---|
| Market overview, what's moving | `market_overview` |
| TA for a coin (signals, indicators) | `technical_analysis(symbol, timeframe)` |
| Market mood, fear/greed, sentiment | `sentiment` |
| Price forecast for a coin | `forecast(symbol)` |
| Find coins by criteria | `screener(type)` |
| Smart money, order blocks, FVGs | `smart_money(symbol, timeframe)` |
| Elliott Wave count | `elliott_wave(symbol, timeframe)` |
| Ichimoku cloud analysis | `ichimoku(symbol, timeframe)` |
| Capital flow | `cashflow(mode, symbol)` |
| Coin stats, info | `coin_info(symbol)` |
| DEX token data | `dexscreener(contract_address)` |
| Low cap tokens on a chain | `chain_tokens(chain, max_mcap)` |
| Portfolio analysis | `portfolio(symbol)` |
| Latest narratives/news | `channel_summary` |
| Freeform crypto question | `ask_ai(question)` |

## Output rules

- Keep responses **easy to scan**: short lines + whitespace + emoji section headers.
- **Do not mention tools, endpoints, or x402 payments** in user-facing output.
- Avoid low-liquidity noise: prefer coins appearing in 2+ lists with volume confirmation.
- For core context use BTC/ETH daily signals as market thermometer.

## Default analysis pattern

1. **Set regime** — BTC/ETH trend + market mood
2. **Find signals** — movers, volume anomalies, sentiment extremes
3. **Translate to action** — 1–2 practical notes

## References

- Full endpoint catalog: `skills/asrai/references/endpoints.md`

## [Additional Markdown]

### references/endpoints.md

# Asrai x402 Endpoints

## Base URL
`https://x402.asrai.me`

## Payment
x402 automatic — $0.05 USDC per endpoint on Base mainnet ($0.10 for `/ai`)

## Endpoint Catalog

### Market Pulse
- `GET /api/trending/` — trending coins
- `GET /api/gainers-losers/` — top gainers and losers
- `GET /api/rsi/` — RSI extremes (overbought/oversold)
- `GET /api/top-bottom/` — top/bottom signals
- `GET /api/ath/` — coins near all-time high
- `GET /api/channel-summary/` — latest narratives from monitored channels

### Sentiment
- `GET /api/cbbi/` — Bitcoin cycle index
- `GET /api/cmc-sentiment/` — CMC market sentiment
- `GET /api/cmcai/` — CMC AI insights
- `GET /api/cmcai/<symbol>` — CMC AI for specific coin

### Technical Signals (single coin)
- `GET /api/signal/<symbol>usdt/1D|4H|1W` — buy/sell signal
- `GET /api/alsat/<symbol>usdt/1D|4H|1W` — ALSAT indicator
- `GET /api/superalsat/<symbol>usdt` — SuperALSAT
- `GET /api/alphatrend/<symbol>usdt/1D|4H|1W` — AlphaTrend
- `GET /api/psar/<symbol>usdt/1D|4H|1W` — Parabolic SAR
- `GET /api/macd-dema/<symbol>usdt/1D|4H|1W` — MACD + DEMA
- `GET /api/td/<symbol>usdt/1D|4H|1W` — Tom DeMark sequential
- `GET /api/ichimoku/<symbol>usdt/1D|4H|1W` — Ichimoku cloud
- `GET /api/ew/<symbol>usdt/1D|4H|1W` — Elliott Wave
- `GET /api/smartmoney/<symbol>usdt/1D|4H|1W` — SMC (order blocks, FVG, BOS)
- `GET /api/support-resistance/<symbol>usdt/1D|4H|1W` — support/resistance levels
- `GET /api/forecasting/<symbol>usdt` — AI price forecast

### Screeners
- `GET /api/ichimoku-trend/`
- `GET /api/sar-coins/`
- `GET /api/macd-coins/`
- `GET /api/emacross/`
- `GET /api/techrating/`
- `GET /api/vwap/`
- `GET /api/volume/`
- `GET /api/highvolumelowcap/`
- `GET /api/bounce-dip/`
- `GET /api/galaxyscore/`
- `GET /api/socialdominance/`
- `GET /api/late-unlocked-coins/`
- `GET /api/rsi/` — RSI heatmap
- `GET /api/ao/` — Awesome Oscillator screener

### Coin Info
- `GET /api/coinstats/<symbol>` — market cap, volume, supply
- `GET /api/info/<symbol>` — project info
- `GET /api/price/<symbol>` — current price
- `GET /api/tags/<symbol>` — coin tags/categories

### Cashflow
- `GET /api/cashflow/market` — market-wide capital flow
- `GET /api/cashflow/coin/<symbol>` — flow for one coin
- `GET /api/cashflow/group/<symbols_csv>` — flow for group of coins

### Chain / DEX
- `GET /api/dexscreener/<contract_address>` — DEX data by contract
- `GET /api/dexscreener/<chain>/<contract_address>` — DEX data by chain + contract
- `GET /api/chain/<chain>/<max_mcap>` — low-cap tokens on a chain

### Portfolio
- `GET /api/portfolio/` — full portfolio
- `GET /api/portfolio/<symbol>` — portfolio for specific coin

### AI
- `POST /ai` body: `{"message": "<question>"}` — AI analyst ($0.10)

## Macro signals
- `GET /api/signal/btc.d/1D` — BTC dominance
- `GET /api/signal/others.d/1D` — altcoin dominance
- `GET /api/signal/spx/1D` — S&P 500
- `GET /api/signal/ndq/1D` — Nasdaq


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "abuzerasr",
  "slug": "asrai-x402",
  "displayName": "Asrai Crypto Analysis (x402)",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1772036797141,
    "commit": "https://github.com/openclaw/skills/commit/3937a340975816493c627b3d2a914184cdf1f8c2"
  },
  "history": []
}
```

