---
name: portfolio-tracker
description: An investment portfolio tracker that runs entirely locally. All data stays in ~/.portfolio-tracker/.
---

# Portfolio Tracker Skill

An investment portfolio tracker that runs entirely locally. All data stays in `~/.portfolio-tracker/`.

## Architecture

- **Data**: `~/.portfolio-tracker/data.json` (portfolios, assets, prices)
- **Config**: `~/.portfolio-tracker/config.json` (API keys, wallet addresses, user profile)
- **Scripts**: TypeScript CLI tools in `<skill-path>/scripts/`, run via `npx tsx`

## First-Time Setup

Before running any script, ensure dependencies are installed:

```bash
npm install --prefix <skill-path>/scripts
```

Replace `<skill-path>` with the actual installed path of this skill.

## How Scripts Work

Each script is a standalone CLI tool. Run them with:

```bash
npx tsx <skill-path>/scripts/<script>.ts <command> [args]
```

Scripts read from stdin when needed and output JSON to stdout.

### data-store.ts
- `load` — Read portfolio data (creates default if missing)
- `save` — Write portfolio data (JSON from stdin)
- `load-config` — Read config
- `save-config` — Write config (JSON from stdin)

### fetch-prices.ts
- `crypto <symbol>` — Get crypto price (Binance → CoinGecko)
- `stock <symbol>` — Get stock price (Yahoo Finance)
- `fx` — Get USD/CNY/HKD exchange rates
- `historical <symbol>` — Get 3yr monthly historical data
- `search <query>` — Search for assets by name/symbol
- `refresh` — Batch refresh prices (assets JSON from stdin)

### binance-sync.ts
- `sync <apiKey> <apiSecret>` — Fetch all Binance balances (6 account types)
- `validate <apiKey> <apiSecret>` — Validate API credentials

### ibkr-sync.ts
- `sync <token> <queryId>` — Fetch IBKR positions via Flex Query
- `validate <token> <queryId>` — Validate IBKR credentials

### blockchain-sync.ts
- `sync <address> [chain]` — Fetch wallet balances (single chain or all 5 EVM chains)
- `validate <address>` — Validate EVM address

## Data Types

### Asset
```json
{
  "id": "unique-id",
  "type": "CRYPTO | USSTOCK | HKSTOCK | ASHARE | CASH",
  "symbol": "BTC",
  "name": "Bitcoin",
  "quantity": 1.5,
  "avgPrice": 40000,
  "currentPrice": 50000,
  "currency": "USD | CNY | HKD",
  "transactions": [],
  "source": { "type": "manual | binance | wallet | ibkr" }
}
```

### Portfolio
```json
{
  "id": "unique-id",
  "name": "Main",
  "assets": [...]
}
```

## Workflow Patterns

### Viewing Portfolio
1. Load data via `data-store.ts load`
2. Find current portfolio by `currentPortfolioId`
3. Calculate total value using `quantity * currentPrice` per asset
4. Convert to display currency using `exchangeRates`
5. Present as a formatted table

### Adding Assets
1. Load data
2. Search for the asset using `fetch-prices.ts search <query>`
3. Get current price via `fetch-prices.ts crypto/stock <symbol>`
4. Add asset to current portfolio with a generated unique ID
5. Save data

### Refreshing Prices
1. Load data
2. Pipe current portfolio assets to `fetch-prices.ts refresh` via stdin
3. Also run `fetch-prices.ts fx` for exchange rates
4. Update each asset's `currentPrice` and the `exchangeRates`
5. Set `lastPriceRefresh` to current ISO timestamp
6. Save data

### Syncing from Exchange/Wallet
1. Load config to get credentials
2. Run the appropriate sync script
3. Merge results: update existing assets (match by symbol+source), add new ones
4. Save data

## Commands

Available user commands:
- `/portfolio` — View and manage portfolios
- `/prices` — Refresh all prices
- `/setup` — Configure API keys and wallets
- `/sync-binance` — Sync from Binance
- `/sync-ibkr` — Sync from Interactive Brokers
- `/sync-wallet` — Sync from blockchain wallet
- `/advise` — Get AI investment advice

## [Additional Markdown]

### README.md

# Portfolio Tracker — Claude Code Skill

A local-first investment portfolio tracker that runs as a Claude Code skill. All data stays on your machine — no backend, no cloud, no account needed.

## Features

- Track stocks (US, HK, A-shares), crypto, and cash across multiple portfolios
- Sync from **Binance**, **Interactive Brokers**, and **EVM blockchain wallets**
- Real-time prices from Binance, CoinGecko, and Yahoo Finance
- Multi-currency support (USD, CNY, HKD)
- AI investment advice powered by Claude (no API key needed)

## Installation

```bash
npx @anthropic-ai/claude-code skills add <github-url>
```

## Quick Start

```
/setup              # Configure API keys and wallets
/portfolio          # View your portfolio
/portfolio add BTC  # Add an asset
/prices             # Refresh all prices
/sync-binance       # Sync from Binance
/sync-ibkr          # Sync from Interactive Brokers
/sync-wallet        # Sync from blockchain wallet
/advise             # Get AI investment advice
```

## Commands

| Command | Description |
|---------|-------------|
| `/portfolio` | View current portfolio, add/remove/edit assets, manage portfolios |
| `/prices` | Refresh all asset prices and FX rates |
| `/setup` | Configure exchange API keys, wallet addresses, risk profile |
| `/sync-binance` | Sync balances from Binance (spot, funding, earn, futures) |
| `/sync-ibkr` | Sync positions from Interactive Brokers via Flex Query |
| `/sync-wallet` | Sync EVM wallet balances (ETH, BSC, Polygon, Arbitrum, Optimism) |
| `/advise` | Get personalized investment advice from Claude |

## Data Storage

All data is stored locally:

- `~/.portfolio-tracker/data.json` — Portfolios, assets, prices, settings
- `~/.portfolio-tracker/config.json` — API keys, wallet addresses, user profile

## Supported Asset Types

| Type | Examples | Price Source |
|------|----------|-------------|
| CRYPTO | BTC, ETH, SOL | Binance → CoinGecko |
| USSTOCK | AAPL, SPY, QQQ | Yahoo Finance |
| HKSTOCK | 0700.HK, 9988.HK | Yahoo Finance |
| ASHARE | 600519.SS, 000001.SZ | Yahoo Finance |
| CASH | USD, CNY, HKD | Fixed at 1 |

## Exchange Setup

### Binance
1. Create API keys at [Binance API Management](https://www.binance.com/en/my/settings/api-management)
2. Enable **read-only** permissions (no trading needed)
3. Run `/setup` and select Binance

### Interactive Brokers
1. Log into IBKR Account Management
2. Go to Reports → Flex Queries → Create a new query
3. Include sections: Open Positions, Cash Report, Trades
4. Note your Token and Query ID
5. Run `/setup` and select IBKR

### Blockchain Wallets
1. Have your EVM wallet address ready (0x...)
2. Run `/setup` and select blockchain wallet
3. Choose which chains to monitor

## Security

- API keys are stored locally in `~/.portfolio-tracker/config.json`
- Only **read-only** API access is needed for exchanges
- No data is sent to any server — all processing happens locally
- Recommend setting `chmod 600 ~/.portfolio-tracker/config.json`

## Development

```bash
cd skill/scripts
npm install
npm test          # Run all tests
npx vitest        # Watch mode
```

## License

MIT

### commands/advise.md

# /advise — AI Investment Advice

Analyze the current portfolio and provide personalized investment advice using Claude's built-in capabilities. No external API key needed.

## Behavior

1. Run `npx tsx <skill-path>/scripts/data-store.ts load` to get portfolio data
2. Run `npx tsx <skill-path>/scripts/data-store.ts load-config` to get user profile
3. If no user profile configured, ask the user for:
   - Age
   - Risk tolerance: Conservative, Moderate, Aggressive, or Growth
   - Monthly investable cash flow (USD)
   - Investment goal (e.g., "Retirement in 20 years", "Wealth preservation")
   - Maximum acceptable drawdown percentage
4. Prepare the portfolio summary from current data
5. Use the following analysis framework:

## Analysis Framework

Using the portfolio data and user profile, provide:

### 1. Portfolio Analysis
- Current allocation breakdown by asset type (CRYPTO, USSTOCK, HKSTOCK, ASHARE, CASH)
- Concentration risk (any single asset > 20% of portfolio?)
- Currency exposure breakdown
- Comparison against the user's stated risk tolerance
- Total portfolio value in display currency

### 2. Target Asset Allocation
Based on the user's profile, suggest target percentages:
- For **Conservative**: Heavy bonds/cash (60%+), limited equity (30%), minimal crypto (0-5%)
- For **Moderate**: Balanced equity (50-60%), some bonds (20-30%), moderate crypto (5-10%), cash reserve (10%)
- For **Aggressive**: Heavy equity (60-70%), meaningful crypto (10-20%), minimal bonds/cash (10-20%)
- For **Growth**: Maximum equity/crypto (80%+), minimal cash buffer (5-10%)

Present as a table:
```
| Category   | Current | Target | Action   |
|------------|---------|--------|----------|
| US Stock   | 25%     | 40%    | Increase |
| Crypto     | 45%     | 15%    | Decrease |
| Cash       | 30%     | 10%    | Deploy   |
```

### 3. Rebalancing Plan
Specific, actionable steps:
- What to sell (and approximate amounts)
- What to buy (specific tickers if possible)
- Order of operations (sell first, then buy)
- Consider tax implications (suggest tax-loss harvesting if applicable)
- Monthly DCA suggestions based on cash flow

## Prompt Template

```
Role: You are an expert financial advisor using modern portfolio theory.

Client Profile:
- Age: {age}
- Risk Tolerance: {riskTolerance}
- Monthly Cash Flow: ${monthlyCashFlow}
- Goal: {investmentGoal}
- Max Acceptable Drawdown: {maxDrawdown}%

Current Portfolio (Total Value approx: {totalValue} {displayCurrency}):
{portfolioSummary}

-- portfolioSummary format per asset:
-- "- {symbol} ({type}): Quantity {quantity}, Value {value} {currency}"

Task:
1. Analyze the current portfolio structure against the client's profile.
2. Suggest a Target Asset Allocation (percentages by category).
3. Create a Rebalancing Plan with specific actionable steps.
```

## Notes

- This command uses Claude's own reasoning — no external AI API needed
- If prices are stale (lastPriceRefresh > 24 hours), suggest running `/prices` first
- Always include a disclaimer: "This is not financial advice. Please consult a licensed financial advisor."
- Convert all values to `displayCurrency` for consistent comparison
- If user profile is missing, collect it interactively and save to config for future use

### commands/portfolio.md

# /portfolio — View & Manage Portfolio

Manage investment portfolios stored locally in `~/.portfolio-tracker/data.json`.

## Behavior

When invoked without arguments, show the current portfolio summary.

### Default: Show Portfolio Summary

1. Run `npx tsx <skill-path>/scripts/data-store.ts load` to get data
2. Find the current portfolio (by `currentPortfolioId`)
3. For each asset, calculate:
   - **Value** = `quantity × currentPrice`
   - **P&L** = `(currentPrice - avgPrice) × quantity`
   - **P&L %** = `(currentPrice - avgPrice) / avgPrice × 100`
4. Convert all values to `displayCurrency` using `exchangeRates`
5. Group assets by type (CRYPTO, USSTOCK, HKSTOCK, ASHARE, CASH)
6. Show a summary table:

```
Portfolio: Main (USD)
Last refreshed: 2024-01-15T10:30:00Z

| Symbol | Type    | Qty    | Price    | Value      | P&L       | P&L %  |
|--------|---------|--------|----------|------------|-----------|--------|
| BTC    | CRYPTO  | 1.500  | $67,500  | $101,250   | +$11,250  | +12.5% |
| AAPL   | USSTOCK | 100    | $175.50  | $17,550    | +$2,550   | +17.0% |
| ...    |         |        |          |            |           |        |

Total: $118,800
```

7. Show allocation breakdown by asset type (percentage of total)

### Sub-commands

Users may ask to:

- **"add [symbol]"** — Search for an asset, confirm details, ask for quantity and avg price, then add it
- **"remove [symbol or id]"** — Remove an asset from the portfolio
- **"edit [symbol or id]"** — Edit quantity, avg price, or other fields
- **"list portfolios"** — Show all portfolios with their asset counts
- **"create [name]"** — Create a new portfolio
- **"switch [name or id]"** — Switch active portfolio
- **"delete [name or id]"** — Delete a portfolio (cannot delete the last one)
- **"currency [USD/CNY/HKD]"** — Change display currency

### Adding an Asset

1. Use `fetch-prices.ts search <query>` to find matching symbols
2. Present results and ask user to confirm the right one
3. Ask for quantity and average purchase price (or use current price as default)
4. Fetch current price via `fetch-prices.ts crypto/stock <symbol>`
5. Generate a unique ID and add to the portfolio
6. Save data

### Removing/Editing

1. Load data
2. Find the asset by symbol (case-insensitive) or by ID
3. If multiple matches, ask user to disambiguate
4. Apply changes and save

## Notes

- Always save data after modifications using `data-store.ts save` (pipe JSON to stdin)
- When displaying values, respect the `displayCurrency` setting
- Treat SGOV as a cash equivalent for grouping and display purposes

### commands/prices.md

# /prices — Refresh All Prices

Batch-refresh current prices for all assets in the active portfolio.

## Behavior

1. Run `npx tsx <skill-path>/scripts/data-store.ts load` to get data
2. Get the current portfolio's assets
3. Pipe the assets JSON to `npx tsx <skill-path>/scripts/fetch-prices.ts refresh` via stdin
4. Simultaneously run `npx tsx <skill-path>/scripts/fetch-prices.ts fx` for exchange rates
5. For each asset, update `currentPrice` from the returned price map
6. Update `exchangeRates` in data
7. Set `lastPriceRefresh` to current ISO timestamp
8. Save data via `data-store.ts save`
9. Show a summary of updated prices:

```
Prices refreshed at 2024-01-15T10:30:00Z

Updated:
  BTC:  $67,500 (was $65,000, +3.8%)
  AAPL: $175.50 (was $170.00, +3.2%)
  ...

FX Rates: 1 USD = 7.25 CNY = 7.81 HKD

Failed (no price found):
  OBSCURE_TOKEN
```

## Notes

- CASH assets (USD, CNY, HKD) are always priced at 1 in their native currency — skip them
- If an asset's price fetch fails, keep the existing `currentPrice` unchanged
- Show which assets failed to update
- The `refresh` command deduplicates symbols automatically

### commands/setup.md

# /setup — Configure API Keys & Wallets

Interactive setup wizard for configuring exchange connections and user profile.

## Behavior

1. Run `npx tsx <skill-path>/scripts/data-store.ts load-config` to get current config
2. Show current configuration status:

```
Portfolio Tracker Setup

Configured wallets:
  1. Binance "My Binance" ✓
  2. IBKR "My IBKR" ✓
  3. Wallet "0x1234...5678" (ETH, BSC) ✓

User Profile: Configured ✓ (Age: 30, Risk: Moderate)

What would you like to configure?
  a) Add Binance API keys
  b) Add IBKR Flex Query credentials
  c) Add blockchain wallet
  d) Set up user profile (for /advise)
  e) Edit existing wallet
  f) Remove a wallet
```

3. Based on user choice, gather the required information:

### Binance Setup
- Ask for API Key and API Secret
- Validate via `npx tsx <skill-path>/scripts/binance-sync.ts validate <apiKey> <apiSecret>`
- Ask for a display name (default: "My Binance")
- Save to config

### IBKR Setup
- Ask for Flex Query Token and Query ID
- Explain: "You can create a Flex Query at IBKR's Account Management > Reports > Flex Queries"
- Validate via `npx tsx <skill-path>/scripts/ibkr-sync.ts validate <token> <queryId>`
- Ask for a display name (default: "My IBKR")
- Save to config

### Blockchain Wallet Setup
- Ask for EVM wallet address
- Validate via `npx tsx <skill-path>/scripts/blockchain-sync.ts validate <address>`
- Ask which chains to monitor (ETH, BSC, POLYGON, ARBITRUM, OPTIMISM) — default: all
- Ask for a display name (default: truncated address)
- Save to config

### User Profile Setup (for /advise)
- Ask for: age, risk tolerance (Conservative/Moderate/Aggressive/Growth), monthly cash flow, investment goal, max acceptable drawdown %
- Save to config under `userProfile`

## Security Notes

- API keys are stored locally in `~/.portfolio-tracker/config.json`
- Never log or display full API keys — always truncate
- Recommend read-only API keys for exchanges
- Config file permissions: suggest `chmod 600 ~/.portfolio-tracker/config.json`

## Notes

- After saving config, remind users they can now use `/sync-binance`, `/sync-ibkr`, or `/sync-wallet`
- If validation fails, show the error and ask if they want to retry or save anyway

### commands/sync-binance.md

# /sync-binance — Sync from Binance

Fetch all balances from a configured Binance account and update the portfolio.

## Behavior

1. Run `npx tsx <skill-path>/scripts/data-store.ts load-config` to get config
2. Find the Binance wallet config. If none configured, tell the user to run `/setup` first
3. Run `npx tsx <skill-path>/scripts/binance-sync.ts sync <apiKey> <apiSecret>`
4. Load portfolio data via `data-store.ts load`
5. Merge results into current portfolio:
   - For each returned asset, find existing asset with same `symbol` and `source.type === 'binance'`
   - If found: update `quantity` (replace, not add)
   - If not found: create new asset with `source: { type: 'binance', walletName: <config name> }`
   - Remove assets that were previously synced from this Binance account but no longer appear (quantity dropped to 0)
6. Save data
7. Show summary:

```
Synced from Binance "My Binance":

Updated:
  BTC: 1.500 (was 1.200)
  ETH: 10.000 (was 8.500)

New:
  SOL: 50.000

Removed:
  DOGE (no longer held)

Total: 15 assets synced
```

## Notes

- Stablecoins (USDT, USDC, etc.) are classified as CASH type
- New assets get `currentPrice: 0` — remind user to run `/prices` after sync
- The `avgPrice` for synced assets is set to 0 (Binance doesn't provide cost basis)
- All Binance assets have `currency: 'USD'`
- If multiple Binance accounts are configured, ask which one to sync

### commands/sync-ibkr.md

# /sync-ibkr — Sync from Interactive Brokers

Fetch positions and cash balances from IBKR via Flex Query.

## Behavior

1. Run `npx tsx <skill-path>/scripts/data-store.ts load-config` to get config
2. Find the IBKR wallet config. If none configured, tell the user to run `/setup` first
3. Run `npx tsx <skill-path>/scripts/ibkr-sync.ts sync <token> <queryId>`
   - This may take 10-30 seconds (Flex Query generation + polling)
   - Inform the user it's in progress
4. Load portfolio data via `data-store.ts load`
5. Merge results into current portfolio:
   - Match by `symbol` and `source.type === 'ibkr'`
   - Update existing: `quantity`, `avgPrice`, `currentPrice`
   - Add new assets with `source: { type: 'ibkr', walletName: <config name> }`
   - Cash balances are added as CASH type assets
   - Remove assets no longer present in IBKR
6. Save data
7. Show summary:

```
Synced from IBKR "My IBKR":

Positions:
  AAPL: 150 shares @ $153.67 avg (mark: $175.00) — USSTOCK
  0700.HK: 200 shares @ $350.00 avg (mark: $380.00) — HKSTOCK

Cash:
  USD: $5,000.50
  HKD: HK$12,000.00

Trades (recent):
  2024-06-15 BUY AAPL × 100 @ $170.50
  2024-06-10 SELL 0700.HK × 50 @ $375.00

Total: 4 assets synced
```

## Notes

- IBKR provides cost basis (`avgPrice`) and mark price (`currentPrice`)
- HK stocks from SEHK are padded to 4 digits with .HK suffix (e.g., 700 → 0700.HK)
- The Flex Query must include: OpenPositions, CashReport, and Trades sections
- If the query times out (error 1019), the script retries automatically up to 10 times

### commands/sync-wallet.md

# /sync-wallet — Sync from Blockchain Wallet

Fetch token balances from EVM blockchain wallets.

## Behavior

1. Run `npx tsx <skill-path>/scripts/data-store.ts load-config` to get config
2. Find wallet configs with `type === 'wallet'`. If none configured, tell user to run `/setup`
3. For each wallet config (or the one user specifies):
   - If specific chains configured: sync only those chains
   - Otherwise: sync all 5 EVM chains
   - Run `npx tsx <skill-path>/scripts/blockchain-sync.ts sync <address> [chain]`
4. Load portfolio data
5. Merge results:
   - Match by `symbol` + `source.type === 'wallet'` + `source.chain`
   - Update quantities for existing assets
   - Add new assets with `source: { type: 'wallet', walletConfigId, walletName, chain }`
   - Remove assets no longer present
6. Save data
7. Show summary:

```
Synced wallet "0x1234...5678":

ETH chain:
  ETH: 2.500
  USDT: 1,000.00
  USDC: 500.00

BSC chain:
  BNB: 5.000

Total: 4 assets across 2 chains
```

## Supported Chains

- **ETH** — Ethereum (native: ETH)
- **BSC** — BNB Smart Chain (native: BNB)
- **POLYGON** — Polygon (native: MATIC)
- **ARBITRUM** — Arbitrum (native: ETH)
- **OPTIMISM** — Optimism (native: ETH)

## Notes

- All blockchain assets are classified as `type: 'CRYPTO'`, `currency: 'USD'`
- Dust amounts are filtered: native < 0.0001, ERC20 < 0.01
- Only checks common tokens (USDT, USDC, DAI, WBTC, LINK, etc.)
- Uses public RPCs — may be rate-limited on heavy use
- New assets get `currentPrice: 0` — remind user to run `/prices`
- If multiple wallets configured, ask which one to sync (or sync all)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "aigeneralstore",
  "slug": "portfolio-tracking-skill",
  "displayName": "portfolio tracking",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771837200604,
    "commit": "https://github.com/openclaw/skills/commit/de33478f6ba3248bcccd13f1dc71a91954cf50cb"
  },
  "history": []
}
```

### scripts/binance-sync.ts

```typescript
import crypto from 'node:crypto';
import { STABLECOINS } from './utils.js';

const BINANCE_API_URL = 'https://api.binance.com';
const BINANCE_FAPI_URL = 'https://fapi.binance.com';
const BINANCE_DAPI_URL = 'https://dapi.binance.com';

export interface WalletAsset {
  symbol: string;
  name: string;
  quantity: number;
  type: 'CRYPTO' | 'CASH';
  currency: 'USD';
}

// ─── Signature ──────────────────────────────────────────────────────

export function createSignature(queryString: string, apiSecret: string): string {
  return crypto.createHmac('sha256', apiSecret).update(queryString).digest('hex');
}

async function signedRequest(
  baseUrl: string,
  path: string,
  apiKey: string,
  apiSecret: string,
  method: 'GET' | 'POST' = 'GET',
  extraParams: Record<string, string> = {},
): Promise<Response> {
  const timestamp = Date.now();
  const params = new URLSearchParams({ ...extraParams, timestamp: String(timestamp) });
  const queryString = params.toString();
  const signature = createSignature(queryString, apiSecret);

  const url = `${baseUrl}${path}?${queryString}&signature=${signature}`;
  return fetch(url, { method, headers: { 'X-MBX-APIKEY': apiKey } });
}

// ─── Account Fetchers ───────────────────────────────────────────────

async function fetchSpotBalances(apiKey: string, apiSecret: string): Promise<Map<string, number>> {
  const balances = new Map<string, number>();
  const response = await signedRequest(BINANCE_API_URL, '/api/v3/account', apiKey, apiSecret);

  if (!response.ok) {
    const error = await response.text();
    throw new Error(`Binance Spot API error: ${response.status} - ${error}`);
  }

  const data: { balances: Array<{ asset: string; free: string; locked: string }> } = await response.json();

  for (const b of data.balances) {
    const total = parseFloat(b.free) + parseFloat(b.locked);
    if (total > 0 && !b.asset.startsWith('LD')) {
      balances.set(b.asset, (balances.get(b.asset) ?? 0) + total);
    }
  }

  return balances;
}

async function fetchFundingBalances(apiKey: string, apiSecret: string): Promise<Map<string, number>> {
  const balances = new Map<string, number>();
  try {
    const response = await signedRequest(BINANCE_API_URL, '/sapi/v1/asset/get-funding-asset', apiKey, apiSecret, 'POST');
    if (!response.ok) return balances;

    const data: Array<{ asset: string; free: string; locked: string; freeze: string }> = await response.json();
    for (const b of data) {
      const total = parseFloat(b.free) + parseFloat(b.locked) + parseFloat(b.freeze);
      if (total > 0) balances.set(b.asset, (balances.get(b.asset) ?? 0) + total);
    }
  } catch { /* best-effort */ }
  return balances;
}

async function fetchEarnFlexibleBalances(apiKey: string, apiSecret: string): Promise<Map<string, number>> {
  const balances = new Map<string, number>();
  try {
    let current = 1;
    const size = 100;
    while (true) {
      const response = await signedRequest(
        BINANCE_API_URL, '/sapi/v1/simple-earn/flexible/position',
        apiKey, apiSecret, 'GET',
        { current: String(current), size: String(size) },
      );
      if (!response.ok) break;

      const data: { rows: Array<{ asset: string; totalAmount: string }>; total: number } = await response.json();
      for (const row of data.rows) {
        const amount = parseFloat(row.totalAmount);
        if (amount > 0) balances.set(row.asset, (balances.get(row.asset) ?? 0) + amount);
      }
      if (current * size >= data.total) break;
      current++;
    }
  } catch { /* best-effort */ }
  return balances;
}

async function fetchEarnLockedBalances(apiKey: string, apiSecret: string): Promise<Map<string, number>> {
  const balances = new Map<string, number>();
  try {
    let current = 1;
    const size = 100;
    while (true) {
      const response = await signedRequest(
        BINANCE_API_URL, '/sapi/v1/simple-earn/locked/position',
        apiKey, apiSecret, 'GET',
        { current: String(current), size: String(size) },
      );
      if (!response.ok) break;

      const data: { rows: Array<{ asset: string; amount: string }>; total: number } = await response.json();
      for (const row of data.rows) {
        const amount = parseFloat(row.amount);
        if (amount > 0) balances.set(row.asset, (balances.get(row.asset) ?? 0) + amount);
      }
      if (current * size >= data.total) break;
      current++;
    }
  } catch { /* best-effort */ }
  return balances;
}

async function fetchFuturesUsdtBalances(apiKey: string, apiSecret: string): Promise<Map<string, number>> {
  const balances = new Map<string, number>();
  try {
    const response = await signedRequest(BINANCE_FAPI_URL, '/fapi/v2/account', apiKey, apiSecret);
    if (!response.ok) return balances;

    const data: { assets: Array<{ asset: string; walletBalance: string }> } = await response.json();
    for (const a of data.assets) {
      const amount = parseFloat(a.walletBalance);
      if (amount > 0) balances.set(a.asset, (balances.get(a.asset) ?? 0) + amount);
    }
  } catch { /* best-effort */ }
  return balances;
}

async function fetchFuturesCoinBalances(apiKey: string, apiSecret: string): Promise<Map<string, number>> {
  const balances = new Map<string, number>();
  try {
    const response = await signedRequest(BINANCE_DAPI_URL, '/dapi/v1/account', apiKey, apiSecret);
    if (!response.ok) return balances;

    const data: { assets: Array<{ asset: string; walletBalance: string }> } = await response.json();
    for (const a of data.assets) {
      const amount = parseFloat(a.walletBalance);
      if (amount > 0) balances.set(a.asset, (balances.get(a.asset) ?? 0) + amount);
    }
  } catch { /* best-effort */ }
  return balances;
}

// ─── Public API ─────────────────────────────────────────────────────

export async function fetchBinanceBalances(apiKey: string, apiSecret: string): Promise<WalletAsset[]> {
  const [spotResult, ...optionalResults] = await Promise.allSettled([
    fetchSpotBalances(apiKey, apiSecret),
    fetchFundingBalances(apiKey, apiSecret),
    fetchEarnFlexibleBalances(apiKey, apiSecret),
    fetchEarnLockedBalances(apiKey, apiSecret),
    fetchFuturesUsdtBalances(apiKey, apiSecret),
    fetchFuturesCoinBalances(apiKey, apiSecret),
  ]);

  if (spotResult.status === 'rejected') throw spotResult.reason;

  const merged = new Map<string, number>(spotResult.value);
  for (const result of optionalResults) {
    if (result.status === 'fulfilled') {
      for (const [asset, qty] of result.value) {
        merged.set(asset, (merged.get(asset) ?? 0) + qty);
      }
    }
  }

  return Array.from(merged.entries()).map(([symbol, quantity]) => ({
    symbol,
    name: symbol,
    quantity,
    type: STABLECOINS.has(symbol) ? 'CASH' as const : 'CRYPTO' as const,
    currency: 'USD' as const,
  }));
}

export async function validateBinanceCredentials(apiKey: string, apiSecret: string): Promise<{ valid: boolean; error?: string }> {
  try {
    const timestamp = Date.now();
    const queryString = `timestamp=${timestamp}`;
    const signature = createSignature(queryString, apiSecret);

    const url = `${BINANCE_API_URL}/api/v3/account?${queryString}&signature=${signature}`;
    const response = await fetch(url, { method: 'GET', headers: { 'X-MBX-APIKEY': apiKey } });

    if (response.ok) return { valid: true };

    const errorText = await response.text();
    return { valid: false, error: `${response.status}: ${errorText}` };
  } catch (err: any) {
    return { valid: false, error: err.message };
  }
}

// ─── CLI Entry Point ────────────────────────────────────────────────

const command = process.argv[2];

if (command) {
  try {
    let result: unknown;

    switch (command) {
      case 'sync': {
        const apiKey = process.argv[3];
        const apiSecret = process.argv[4];
        if (!apiKey || !apiSecret) throw new Error('Usage: sync <apiKey> <apiSecret>');
        result = await fetchBinanceBalances(apiKey, apiSecret);
        break;
      }
      case 'validate': {
        const apiKey = process.argv[3];
        const apiSecret = process.argv[4];
        if (!apiKey || !apiSecret) throw new Error('Usage: validate <apiKey> <apiSecret>');
        result = await validateBinanceCredentials(apiKey, apiSecret);
        break;
      }
      default:
        result = { error: `Unknown command: ${command}` };
    }

    console.log(JSON.stringify(result));
  } catch (err: any) {
    console.log(JSON.stringify({ error: err.message }));
    process.exit(1);
  }
}
```

### scripts/blockchain-sync.ts

```typescript
import { ethers } from 'ethers';

// ─── Types ──────────────────────────────────────────────────────────

export type ChainType = 'ETH' | 'BSC' | 'POLYGON' | 'ARBITRUM' | 'OPTIMISM';

interface ChainConfig {
  name: string;
  rpcUrl: string;
  nativeSymbol: string;
  nativeName: string;
  explorerUrl: string;
}

export interface WalletAsset {
  symbol: string;
  name: string;
  quantity: number;
  type: 'CRYPTO';
  currency: 'USD';
  chain: string;
}

// ─── Chain Configs ──────────────────────────────────────────────────

export const CHAIN_CONFIGS: Record<ChainType, ChainConfig> = {
  ETH: {
    name: 'Ethereum',
    rpcUrl: 'https://eth.llamarpc.com',
    nativeSymbol: 'ETH',
    nativeName: 'Ethereum',
    explorerUrl: 'https://etherscan.io',
  },
  BSC: {
    name: 'BNB Smart Chain',
    rpcUrl: 'https://bsc-dataseed.binance.org',
    nativeSymbol: 'BNB',
    nativeName: 'BNB',
    explorerUrl: 'https://bscscan.com',
  },
  POLYGON: {
    name: 'Polygon',
    rpcUrl: 'https://polygon-rpc.com',
    nativeSymbol: 'MATIC',
    nativeName: 'Polygon',
    explorerUrl: 'https://polygonscan.com',
  },
  ARBITRUM: {
    name: 'Arbitrum',
    rpcUrl: 'https://arb1.arbitrum.io/rpc',
    nativeSymbol: 'ETH',
    nativeName: 'Ethereum',
    explorerUrl: 'https://arbiscan.io',
  },
  OPTIMISM: {
    name: 'Optimism',
    rpcUrl: 'https://mainnet.optimism.io',
    nativeSymbol: 'ETH',
    nativeName: 'Ethereum',
    explorerUrl: 'https://optimistic.etherscan.io',
  },
};

const COMMON_TOKENS: Record<ChainType, Array<{ address: string; symbol: string; name: string; decimals: number }>> = {
  ETH: [
    { address: '0xdAC17F958D2ee523a2206206994597C13D831ec7', symbol: 'USDT', name: 'Tether USD', decimals: 6 },
    { address: '0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48', symbol: 'USDC', name: 'USD Coin', decimals: 6 },
    { address: '0x6B175474E89094C44Da98b954EedeAC495271d0F', symbol: 'DAI', name: 'Dai Stablecoin', decimals: 18 },
    { address: '0x2260FAC5E5542a773Aa44fBCfeDf7C193bc2C599', symbol: 'WBTC', name: 'Wrapped BTC', decimals: 8 },
    { address: '0x514910771AF9Ca656af840dff83E8264EcF986CA', symbol: 'LINK', name: 'ChainLink Token', decimals: 18 },
  ],
  BSC: [
    { address: '0x55d398326f99059fF775485246999027B3197955', symbol: 'USDT', name: 'Tether USD', decimals: 18 },
    { address: '0x8AC76a51cc950d9822D68b83fE1Ad97B32Cd580d', symbol: 'USDC', name: 'USD Coin', decimals: 18 },
    { address: '0xe9e7CEA3DedcA5984780Bafc599bD69ADd087D56', symbol: 'BUSD', name: 'Binance USD', decimals: 18 },
    { address: '0x7130d2A12B9BCbFAe4f2634d864A1Ee1Ce3Ead9c', symbol: 'BTCB', name: 'Binance BTC', decimals: 18 },
  ],
  POLYGON: [
    { address: '0xc2132D05D31c914a87C6611C10748AEb04B58e8F', symbol: 'USDT', name: 'Tether USD', decimals: 6 },
    { address: '0x2791Bca1f2de4661ED88A30C99A7a9449Aa84174', symbol: 'USDC', name: 'USD Coin', decimals: 6 },
    { address: '0x8f3Cf7ad23Cd3CaDbD9735AFf958023239c6A063', symbol: 'DAI', name: 'Dai Stablecoin', decimals: 18 },
  ],
  ARBITRUM: [
    { address: '0xFd086bC7CD5C481DCC9C85ebE478A1C0b69FCbb9', symbol: 'USDT', name: 'Tether USD', decimals: 6 },
    { address: '0xaf88d065e77c8cC2239327C5EDb3A432268e5831', symbol: 'USDC', name: 'USD Coin', decimals: 6 },
  ],
  OPTIMISM: [
    { address: '0x94b008aA00579c1307B0EF2c499aD98a8ce58e58', symbol: 'USDT', name: 'Tether USD', decimals: 6 },
    { address: '0x0b2C639c533813f4Aa9D7837CAf62653d097Ff85', symbol: 'USDC', name: 'USD Coin', decimals: 6 },
  ],
};

const ERC20_ABI = [
  'function balanceOf(address owner) view returns (uint256)',
  'function decimals() view returns (uint8)',
  'function symbol() view returns (string)',
];

// ─── Fetch Functions ────────────────────────────────────────────────

export async function fetchWalletBalances(address: string, chainType: ChainType): Promise<WalletAsset[]> {
  const config = CHAIN_CONFIGS[chainType];
  if (!config) throw new Error(`Unsupported chain type: ${chainType}`);
  if (!ethers.isAddress(address)) throw new Error('Invalid wallet address');

  const provider = new ethers.JsonRpcProvider(config.rpcUrl);
  const assets: WalletAsset[] = [];

  try {
    // Native token balance
    const nativeBalance = await provider.getBalance(address);
    const nativeAmount = parseFloat(ethers.formatEther(nativeBalance));

    if (nativeAmount > 0.0001) {
      assets.push({
        symbol: config.nativeSymbol,
        name: config.nativeName,
        quantity: nativeAmount,
        type: 'CRYPTO',
        currency: 'USD',
        chain: chainType,
      });
    }

    // ERC20 balances
    const tokens = COMMON_TOKENS[chainType] || [];
    const tokenPromises = tokens.map(async (token) => {
      try {
        const contract = new ethers.Contract(token.address, ERC20_ABI, provider);
        const balance = await contract.balanceOf(address);
        const amount = parseFloat(ethers.formatUnits(balance, token.decimals));

        if (amount > 0.01) {
          return {
            symbol: token.symbol,
            name: token.name,
            quantity: amount,
            type: 'CRYPTO' as const,
            currency: 'USD' as const,
            chain: chainType,
          };
        }
      } catch { /* skip failed token */ }
      return null;
    });

    const results = await Promise.all(tokenPromises);
    for (const r of results) {
      if (r) assets.push(r);
    }
  } catch (error) {
    throw new Error(`Failed to fetch wallet balances on ${chainType}: ${error}`);
  }

  return assets;
}

export async function fetchAllChainBalances(address: string): Promise<WalletAsset[]> {
  const chains = Object.keys(CHAIN_CONFIGS) as ChainType[];
  const results = await Promise.allSettled(
    chains.map(chain => fetchWalletBalances(address, chain)),
  );

  const allAssets: WalletAsset[] = [];
  for (const result of results) {
    if (result.status === 'fulfilled') {
      allAssets.push(...result.value);
    }
  }
  return allAssets;
}

export function isValidEvmAddress(address: string): boolean {
  return ethers.isAddress(address);
}

// ─── CLI Entry Point ────────────────────────────────────────────────

const command = process.argv[2];

if (command) {
  try {
    let result: unknown;

    switch (command) {
      case 'sync': {
        const address = process.argv[3];
        const chain = process.argv[4] as ChainType | undefined;
        if (!address) throw new Error('Usage: sync <address> [chain]');

        if (chain) {
          result = await fetchWalletBalances(address, chain);
        } else {
          result = await fetchAllChainBalances(address);
        }
        break;
      }
      case 'validate': {
        const address = process.argv[3];
        if (!address) throw new Error('Usage: validate <address>');
        result = { valid: isValidEvmAddress(address) };
        break;
      }
      default:
        result = { error: `Unknown command: ${command}` };
    }

    console.log(JSON.stringify(result));
  } catch (err: any) {
    console.log(JSON.stringify({ error: err.message }));
    process.exit(1);
  }
}
```

### scripts/data-store.ts

```typescript
import fs from 'node:fs';
import path from 'node:path';
import type { DataFile, ConfigFile, Portfolio, Asset, Currency, ExchangeRates } from './utils.js';
import { DEFAULT_FX_RATES, generateId } from './utils.js';

const DATA_DIR = path.join(process.env.HOME || '~', '.portfolio-tracker');
const DATA_FILE = path.join(DATA_DIR, 'data.json');
const CONFIG_FILE = path.join(DATA_DIR, 'config.json');

function ensureDir(): void {
  if (!fs.existsSync(DATA_DIR)) {
    fs.mkdirSync(DATA_DIR, { recursive: true });
  }
}

function createDefaultData(): DataFile {
  const defaultPortfolioId = generateId();
  return {
    version: 1,
    currentPortfolioId: defaultPortfolioId,
    displayCurrency: 'USD',
    exchangeRates: { ...DEFAULT_FX_RATES },
    lastPriceRefresh: null,
    portfolios: [
      { id: defaultPortfolioId, name: 'Main', assets: [] },
    ],
  };
}

function createDefaultConfig(): ConfigFile {
  return { wallets: [] };
}

// ─── Data File Operations ───────────────────────────────────────────

export function loadData(): DataFile {
  ensureDir();
  if (!fs.existsSync(DATA_FILE)) {
    const data = createDefaultData();
    saveData(data);
    return data;
  }
  const raw = fs.readFileSync(DATA_FILE, 'utf-8');
  return JSON.parse(raw) as DataFile;
}

export function saveData(data: DataFile): void {
  ensureDir();
  fs.writeFileSync(DATA_FILE, JSON.stringify(data, null, 2), 'utf-8');
}

// ─── Config File Operations ─────────────────────────────────────────

export function loadConfig(): ConfigFile {
  ensureDir();
  if (!fs.existsSync(CONFIG_FILE)) {
    const config = createDefaultConfig();
    saveConfig(config);
    return config;
  }
  const raw = fs.readFileSync(CONFIG_FILE, 'utf-8');
  return JSON.parse(raw) as ConfigFile;
}

export function saveConfig(config: ConfigFile): void {
  ensureDir();
  fs.writeFileSync(CONFIG_FILE, JSON.stringify(config, null, 2), 'utf-8');
}

// ─── Portfolio Helpers ──────────────────────────────────────────────

export function getCurrentPortfolio(data: DataFile): Portfolio {
  const p = data.portfolios.find(p => p.id === data.currentPortfolioId);
  if (!p) {
    if (data.portfolios.length > 0) {
      data.currentPortfolioId = data.portfolios[0].id;
      return data.portfolios[0];
    }
    throw new Error('No portfolios found');
  }
  return p;
}

export function addAsset(data: DataFile, asset: Asset): DataFile {
  const portfolio = getCurrentPortfolio(data);
  portfolio.assets.push(asset);
  return data;
}

export function removeAsset(data: DataFile, assetId: string): DataFile {
  const portfolio = getCurrentPortfolio(data);
  portfolio.assets = portfolio.assets.filter(a => a.id !== assetId);
  return data;
}

export function updateAsset(data: DataFile, assetId: string, updates: Partial<Asset>): DataFile {
  const portfolio = getCurrentPortfolio(data);
  const idx = portfolio.assets.findIndex(a => a.id === assetId);
  if (idx === -1) throw new Error(`Asset ${assetId} not found`);
  portfolio.assets[idx] = { ...portfolio.assets[idx], ...updates };
  return data;
}

export function setDisplayCurrency(data: DataFile, currency: Currency): DataFile {
  data.displayCurrency = currency;
  return data;
}

export function updateExchangeRates(data: DataFile, rates: ExchangeRates): DataFile {
  data.exchangeRates = rates;
  return data;
}

export function createPortfolio(data: DataFile, name: string): DataFile {
  const id = generateId();
  data.portfolios.push({ id, name, assets: [] });
  return data;
}

export function switchPortfolio(data: DataFile, portfolioId: string): DataFile {
  const p = data.portfolios.find(p => p.id === portfolioId);
  if (!p) throw new Error(`Portfolio ${portfolioId} not found`);
  data.currentPortfolioId = portfolioId;
  return data;
}

export function deletePortfolio(data: DataFile, portfolioId: string): DataFile {
  if (data.portfolios.length <= 1) throw new Error('Cannot delete the last portfolio');
  data.portfolios = data.portfolios.filter(p => p.id !== portfolioId);
  if (data.currentPortfolioId === portfolioId) {
    data.currentPortfolioId = data.portfolios[0].id;
  }
  return data;
}

// ─── CLI Entry Point ────────────────────────────────────────────────

const command = process.argv[2];

if (command) {
  try {
    let result: unknown;

    switch (command) {
      case 'load': {
        result = loadData();
        break;
      }
      case 'save': {
        const input = fs.readFileSync(0, 'utf-8'); // stdin
        const data = JSON.parse(input) as DataFile;
        saveData(data);
        result = { success: true };
        break;
      }
      case 'load-config': {
        result = loadConfig();
        break;
      }
      case 'save-config': {
        const input = fs.readFileSync(0, 'utf-8');
        const config = JSON.parse(input) as ConfigFile;
        saveConfig(config);
        result = { success: true };
        break;
      }
      default:
        result = { error: `Unknown command: ${command}` };
    }

    console.log(JSON.stringify(result));
  } catch (err: any) {
    console.log(JSON.stringify({ error: err.message }));
    process.exit(1);
  }
}
```

### scripts/fetch-prices.ts

```typescript
import type { Asset, ExchangeRates, AssetType, Currency } from './utils.js';
import { COINGECKO_MAP, DEFAULT_FX_RATES, STABLECOINS, detectAssetDetails } from './utils.js';

// ─── Crypto Price (Binance → CoinGecko fallback) ───────────────────

export async function fetchCryptoPrice(symbol: string): Promise<number | null> {
  const baseSymbol = symbol.split('-')[0].toUpperCase();

  // Attempt 1: Binance
  try {
    const url = `https://api.binance.com/api/v3/ticker/price?symbol=${baseSymbol}USDT`;
    const response = await fetch(url);
    if (response.ok) {
      const data = await response.json();
      if (data.price) return parseFloat(data.price);
    }
  } catch { /* fallback */ }

  // Attempt 2: CoinGecko
  const cgId = COINGECKO_MAP[baseSymbol];
  if (cgId) {
    try {
      const url = `https://api.coingecko.com/api/v3/simple/price?ids=${cgId}&vs_currencies=usd`;
      const response = await fetch(url);
      if (response.ok) {
        const data = await response.json();
        if (data[cgId]?.usd) return data[cgId].usd;
      }
    } catch { /* give up */ }
  }

  return null;
}

// ─── Stock Price (Yahoo Finance) ────────────────────────────────────

export async function fetchStockPrice(symbol: string): Promise<number | null> {
  try {
    const url = `https://query1.finance.yahoo.com/v8/finance/chart/${encodeURIComponent(symbol)}?interval=1d&range=1d`;
    const response = await fetch(url);
    if (!response.ok) return null;

    const data = await response.json();
    const result = data.chart?.result?.[0];
    return result?.meta?.regularMarketPrice ?? null;
  } catch {
    return null;
  }
}

// ─── FX Rates ───────────────────────────────────────────────────────

export async function fetchFXRates(): Promise<ExchangeRates> {
  const rates: ExchangeRates = { USD: 1, CNY: 0, HKD: 0 };
  const symbols = ['CNY=X', 'HKD=X'] as const;

  await Promise.all(symbols.map(async (symbol) => {
    try {
      const url = `https://query1.finance.yahoo.com/v8/finance/chart/${symbol}?interval=1d&range=1d`;
      const response = await fetch(url);
      if (response.ok) {
        const data = await response.json();
        const price = data.chart?.result?.[0]?.meta?.regularMarketPrice;
        if (price) {
          if (symbol === 'CNY=X') rates.CNY = price;
          if (symbol === 'HKD=X') rates.HKD = price;
        }
      }
    } catch { /* fallback */ }
  }));

  // Fallback values
  if (!rates.CNY) rates.CNY = DEFAULT_FX_RATES.CNY;
  if (!rates.HKD) rates.HKD = DEFAULT_FX_RATES.HKD;

  return rates;
}

// ─── Historical Data (3yr monthly) ──────────────────────────────────

export async function fetchHistoricalData(symbol: string): Promise<{ start: number; end: number; count: number } | null> {
  try {
    const threeYearsAgo = Math.floor(Date.now() / 1000) - (3 * 365 * 24 * 60 * 60);
    const now = Math.floor(Date.now() / 1000);
    const url = `https://query1.finance.yahoo.com/v8/finance/chart/${encodeURIComponent(symbol)}?period1=${threeYearsAgo}&period2=${now}&interval=1mo`;

    const response = await fetch(url);
    if (!response.ok) return null;

    const data = await response.json();
    const result = data.chart?.result?.[0];
    const adjCloses = result?.indicators?.adjclose?.[0]?.adjclose as (number | null)[] | undefined;
    if (!adjCloses) return null;

    const valid = adjCloses.filter((c): c is number => c !== null);
    if (valid.length < 2) return null;

    return { start: valid[0], end: valid[valid.length - 1], count: valid.length };
  } catch {
    return null;
  }
}

// ─── Symbol Search ──────────────────────────────────────────────────

export interface SearchResult {
  symbol: string;
  shortname: string;
  quoteType: string;
  exchange: string;
  type: AssetType;
  currency: Currency;
}

export async function searchSymbols(query: string): Promise<SearchResult[]> {
  try {
    const url = `https://query2.finance.yahoo.com/v1/finance/search?q=${encodeURIComponent(query)}&quotesCount=10`;
    const response = await fetch(url);
    if (!response.ok) return [];

    const data = await response.json();
    return (data.quotes || [])
      .map((q: any) => {
        const details = detectAssetDetails(q.quoteType, q.exchange, q.symbol);
        if (!details) return null;
        return {
          symbol: q.symbol,
          shortname: q.shortname || q.longname || q.symbol,
          quoteType: q.quoteType,
          exchange: q.exchange,
          ...details,
        };
      })
      .filter((q: any): q is SearchResult => q !== null);
  } catch {
    return [];
  }
}

// ─── Batch Price Refresh ────────────────────────────────────────────

export async function refreshAllPrices(assets: Asset[]): Promise<Map<string, number>> {
  const prices = new Map<string, number>();
  const seen = new Set<string>();

  const tasks = assets
    .filter(a => {
      if (a.type === 'CASH' || seen.has(a.symbol)) return false;
      seen.add(a.symbol);
      return true;
    })
    .map(async (a) => {
      if (STABLECOINS.has(a.symbol)) {
        prices.set(a.symbol, 1);
        return;
      }
      let price: number | null = null;
      if (a.type === 'CRYPTO') {
        price = await fetchCryptoPrice(a.symbol);
      } else {
        price = await fetchStockPrice(a.symbol);
      }
      if (price !== null) {
        prices.set(a.symbol, price);
      }
    });

  await Promise.allSettled(tasks);
  return prices;
}

// ─── CLI Entry Point ────────────────────────────────────────────────

const command = process.argv[2];

if (command) {
  try {
    let result: unknown;

    switch (command) {
      case 'crypto': {
        const symbol = process.argv[3];
        if (!symbol) throw new Error('Symbol required');
        const price = await fetchCryptoPrice(symbol);
        result = price !== null ? { price } : { error: 'Price not found' };
        break;
      }
      case 'stock': {
        const symbol = process.argv[3];
        if (!symbol) throw new Error('Symbol required');
        const price = await fetchStockPrice(symbol);
        result = price !== null ? { price } : { error: 'Price not found' };
        break;
      }
      case 'fx': {
        result = await fetchFXRates();
        break;
      }
      case 'historical': {
        const symbol = process.argv[3];
        if (!symbol) throw new Error('Symbol required');
        result = await fetchHistoricalData(symbol);
        if (!result) result = { error: 'Historical data not found' };
        break;
      }
      case 'search': {
        const query = process.argv[3];
        if (!query) throw new Error('Query required');
        result = await searchSymbols(query);
        break;
      }
      case 'refresh': {
        // Read assets from stdin
        const input = await new Promise<string>((resolve) => {
          let data = '';
          process.stdin.on('data', chunk => data += chunk);
          process.stdin.on('end', () => resolve(data));
        });
        const assets = JSON.parse(input) as Asset[];
        const prices = await refreshAllPrices(assets);
        result = Object.fromEntries(prices);
        break;
      }
      default:
        result = { error: `Unknown command: ${command}` };
    }

    console.log(JSON.stringify(result));
  } catch (err: any) {
    console.log(JSON.stringify({ error: err.message }));
    process.exit(1);
  }
}
```

### scripts/ibkr-sync.ts

```typescript
import { XMLParser } from 'fast-xml-parser';

const FLEX_BASE_URL = 'https://gdcdyn.interactivebrokers.com/Universal/servlet/FlexStatementService';

// ─── Types ──────────────────────────────────────────────────────────

export interface IbkrPosition {
  symbol: string;
  name: string;
  quantity: number;
  avgPrice: number;
  currentPrice: number;
  type: 'USSTOCK' | 'HKSTOCK';
  currency: 'USD' | 'HKD';
}

export interface IbkrCashBalance {
  currency: string;
  amount: number;
}

export interface IbkrTrade {
  symbol: string;
  name: string;
  dateTime: string; // ISO string for JSON serialization
  quantity: number;
  tradePrice: number;
  currency: string;
  buySell: 'BUY' | 'SELL';
  type: 'USSTOCK' | 'HKSTOCK';
}

export interface FlexResponse {
  status: string;
  referenceCode?: string;
  errorCode?: string;
  errorMessage?: string;
}

export interface ImportableAsset {
  symbol: string;
  name: string;
  quantity: number;
  type: 'USSTOCK' | 'HKSTOCK' | 'CASH';
  currency: 'USD' | 'HKD';
  avgPrice?: number;
  currentPrice?: number;
}

// ─── Symbol & Type Mapping ──────────────────────────────────────────

export function mapIbkrSymbol(symbol: string, exchange: string): string {
  if (exchange === 'SEHK') {
    return `${symbol.padStart(4, '0')}.HK`;
  }
  return symbol;
}

export function mapIbkrAssetType(exchange: string): 'USSTOCK' | 'HKSTOCK' {
  return exchange === 'SEHK' ? 'HKSTOCK' : 'USSTOCK';
}

function mapCurrency(exchange: string): 'USD' | 'HKD' {
  return exchange === 'SEHK' ? 'HKD' : 'USD';
}

// ─── XML Parsing ────────────────────────────────────────────────────

const parser = new XMLParser({
  ignoreAttributes: false,
  attributeNamePrefix: '',
  parseAttributeValue: false,
});

function ensureArray<T>(val: T | T[] | undefined | null): T[] {
  if (!val) return [];
  return Array.isArray(val) ? val : [val];
}

function getFlexStatement(parsed: any): any {
  return parsed?.FlexQueryResponse?.FlexStatements?.FlexStatement;
}

export function parseOpenPositions(xml: string): IbkrPosition[] {
  const parsed = parser.parse(xml);
  const statement = getFlexStatement(parsed);
  if (!statement) return [];

  const rawPositions = ensureArray(statement.OpenPositions?.OpenPosition);
  if (rawPositions.length === 0) return [];

  const aggregated = new Map<string, {
    symbol: string;
    name: string;
    totalQuantity: number;
    totalCost: number;
    markPrice: number;
    type: 'USSTOCK' | 'HKSTOCK';
    currency: 'USD' | 'HKD';
  }>();

  for (const pos of rawPositions) {
    const quantity = parseFloat(pos.position ?? pos.quantity);
    if (quantity === 0 || isNaN(quantity)) continue;

    const exchange = pos.listingExchange;
    const symbol = mapIbkrSymbol(pos.symbol, exchange);
    const costBasis = parseFloat(pos.costBasisPrice);
    const markPrice = parseFloat(pos.markPrice);

    const existing = aggregated.get(symbol);
    if (existing) {
      existing.totalCost += quantity * costBasis;
      existing.totalQuantity += quantity;
      existing.markPrice = markPrice;
    } else {
      aggregated.set(symbol, {
        symbol,
        name: pos.description,
        totalQuantity: quantity,
        totalCost: quantity * costBasis,
        markPrice,
        type: mapIbkrAssetType(exchange),
        currency: mapCurrency(exchange),
      });
    }
  }

  return Array.from(aggregated.values()).map(p => ({
    symbol: p.symbol,
    name: p.name,
    quantity: p.totalQuantity,
    avgPrice: p.totalQuantity > 0 ? p.totalCost / p.totalQuantity : 0,
    currentPrice: p.markPrice,
    type: p.type,
    currency: p.currency,
  }));
}

export function parseCashReport(xml: string): IbkrCashBalance[] {
  const parsed = parser.parse(xml);
  const statement = getFlexStatement(parsed);
  if (!statement) return [];

  const rawCash = ensureArray(statement.CashReport?.CashReportCurrency);
  if (rawCash.length === 0) return [];

  const EXCLUDED = new Set(['BASE_SUMMARY', 'TOTAL']);
  return rawCash
    .filter((c: any) => !EXCLUDED.has(c.currency) && parseFloat(c.endingCash) > 0)
    .map((c: any) => ({ currency: c.currency, amount: parseFloat(c.endingCash) }));
}

export function parseTrades(xml: string): IbkrTrade[] {
  const parsed = parser.parse(xml);
  const statement = getFlexStatement(parsed);
  if (!statement) return [];

  const rawTrades = ensureArray(statement.Trades?.Trade);
  if (rawTrades.length === 0) return [];

  return rawTrades.map((t: any) => {
    const exchange = t.listingExchange;
    const [datePart, timePart] = (t.dateTime as string).split(';');
    const dateStr = timePart
      ? `${datePart}T${timePart.slice(0, 2)}:${timePart.slice(2, 4)}:${timePart.slice(4, 6)}`
      : datePart;

    return {
      symbol: mapIbkrSymbol(t.symbol, exchange),
      name: t.description,
      dateTime: new Date(dateStr).toISOString(),
      quantity: Math.abs(parseFloat(t.quantity)),
      tradePrice: parseFloat(t.tradePrice),
      currency: t.currency,
      buySell: t.buySell as 'BUY' | 'SELL',
      type: mapIbkrAssetType(exchange),
    };
  });
}

export function parseFlexResponse(xml: string): FlexResponse {
  const parsed = parser.parse(xml);
  const resp = parsed.FlexStatementResponse;
  return {
    status: resp.Status,
    referenceCode: resp.ReferenceCode?.toString(),
    errorCode: resp.ErrorCode?.toString(),
    errorMessage: resp.ErrorMessage,
  };
}

// ─── API Calls ──────────────────────────────────────────────────────

async function requestFlexStatement(token: string, queryId: string): Promise<string> {
  const url = `${FLEX_BASE_URL}.SendRequest?t=${token}&q=${queryId}&v=3`;
  const res = await fetch(url);
  if (!res.ok) throw new Error(`IBKR SendRequest failed: HTTP ${res.status}`);

  const xml = await res.text();
  const parsed = parseFlexResponse(xml);

  if (parsed.status === 'Success' && parsed.referenceCode) return parsed.referenceCode;
  throw new Error(`IBKR SendRequest error: [${parsed.errorCode}] ${parsed.errorMessage}`);
}

async function fetchFlexStatement(token: string, referenceCode: string): Promise<string> {
  const MAX_RETRIES = 10;
  const RETRY_DELAY_MS = 3000;

  for (let attempt = 0; attempt < MAX_RETRIES; attempt++) {
    const url = `${FLEX_BASE_URL}.GetStatement?t=${token}&q=${referenceCode}&v=3`;
    const res = await fetch(url);
    if (!res.ok) throw new Error(`IBKR GetStatement failed: HTTP ${res.status}`);

    const text = await res.text();

    if (text.includes('<FlexStatementResponse') || text.includes('<ErrorCode>')) {
      const parsed = parseFlexResponse(text);
      if (parsed.errorCode === '1019') {
        await new Promise(resolve => setTimeout(resolve, RETRY_DELAY_MS));
        continue;
      }
      throw new Error(`IBKR GetStatement error: [${parsed.errorCode}] ${parsed.errorMessage}`);
    }

    return text;
  }

  throw new Error('IBKR statement generation timed out after maximum retries');
}

// ─── Public API ─────────────────────────────────────────────────────

export async function fetchIbkrPositions(token: string, queryId: string): Promise<{
  assets: ImportableAsset[];
  trades: IbkrTrade[];
}> {
  const referenceCode = await requestFlexStatement(token, queryId);
  const xml = await fetchFlexStatement(token, referenceCode);

  const positions = parseOpenPositions(xml);
  const cashBalances = parseCashReport(xml);
  const trades = parseTrades(xml);

  const assets: ImportableAsset[] = positions.map(p => ({
    symbol: p.symbol,
    name: p.name,
    quantity: p.quantity,
    type: p.type,
    currency: p.currency,
    avgPrice: p.avgPrice,
    currentPrice: p.currentPrice,
  }));

  for (const cash of cashBalances) {
    if (cash.currency === 'USD' || cash.currency === 'HKD') {
      assets.push({
        symbol: cash.currency,
        name: `${cash.currency} Cash`,
        quantity: cash.amount,
        type: 'CASH',
        currency: cash.currency as 'USD' | 'HKD',
        avgPrice: 1,
        currentPrice: 1,
      });
    }
  }

  return { assets, trades };
}

export async function validateIbkrCredentials(token: string, queryId: string): Promise<{ valid: boolean; error?: string }> {
  try {
    const referenceCode = await requestFlexStatement(token, queryId);
    return { valid: !!referenceCode };
  } catch (err: any) {
    return { valid: false, error: err.message };
  }
}

// ─── CLI Entry Point ────────────────────────────────────────────────

const command = process.argv[2];

if (command) {
  try {
    let result: unknown;

    switch (command) {
      case 'sync': {
        const token = process.argv[3];
        const queryId = process.argv[4];
        if (!token || !queryId) throw new Error('Usage: sync <token> <queryId>');
        result = await fetchIbkrPositions(token, queryId);
        break;
      }
      case 'validate': {
        const token = process.argv[3];
        const queryId = process.argv[4];
        if (!token || !queryId) throw new Error('Usage: validate <token> <queryId>');
        result = await validateIbkrCredentials(token, queryId);
        break;
      }
      default:
        result = { error: `Unknown command: ${command}` };
    }

    console.log(JSON.stringify(result));
  } catch (err: any) {
    console.log(JSON.stringify({ error: err.message }));
    process.exit(1);
  }
}
```

### scripts/package.json

```json
{
  "name": "portfolio-tracker-skill-scripts",
  "private": true,
  "type": "module",
  "scripts": {
    "test": "vitest run",
    "test:watch": "vitest"
  },
  "dependencies": {
    "ethers": "^6.13.0",
    "fast-xml-parser": "^4.5.0"
  },
  "devDependencies": {
    "typescript": "^5.5.0",
    "tsx": "^4.19.0",
    "vitest": "^2.1.0",
    "@types/node": "^22.0.0"
  }
}
```

### scripts/tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "ESNext",
    "moduleResolution": "bundler",
    "strict": true,
    "esModuleInterop": true,
    "skipLibCheck": true,
    "outDir": "dist",
    "rootDir": ".",
    "declaration": true,
    "sourceMap": true,
    "resolveJsonModule": true
  },
  "include": ["*.ts"],
  "exclude": ["node_modules", "dist"]
}
```

### scripts/utils.ts

```typescript
// ─── Asset Types (ported from src/types/asset.ts) ───────────────────

export type AssetType = 'CRYPTO' | 'ASHARE' | 'USSTOCK' | 'HKSTOCK' | 'CASH';
export type Currency = 'USD' | 'CNY' | 'HKD';

export interface AssetSource {
  type: 'manual' | 'binance' | 'wallet' | 'ibkr';
  walletConfigId?: string;
  walletName?: string;
  chain?: string;
}

export interface Transaction {
  id: string;
  date: number; // timestamp
  type: 'BUY' | 'SELL' | 'ADJUST';
  quantity: number;
  price: number;
  note?: string;
}

export interface Asset {
  id: string;
  type: AssetType;
  symbol: string;
  name: string;
  quantity: number;
  avgPrice: number;
  currentPrice: number;
  currency: Currency;
  transactions: Transaction[];
  source?: AssetSource;
}

export interface Portfolio {
  id: string;
  name: string;
  assets: Asset[];
}

export interface ExchangeRates {
  USD: number;
  CNY: number;
  HKD: number;
  BTC?: number;
}

export interface DataFile {
  version: number;
  currentPortfolioId: string;
  displayCurrency: Currency;
  exchangeRates: ExchangeRates;
  lastPriceRefresh: string | null;
  portfolios: Portfolio[];
}

export interface UserProfile {
  age: number;
  riskTolerance: 'Conservative' | 'Moderate' | 'Aggressive' | 'Growth';
  monthlyCashFlow: number;
  investmentGoal: string;
  maxDrawdown: number;
}

export interface WalletConfig {
  id: string;
  type: 'binance' | 'ibkr' | 'wallet';
  name: string;
  // binance
  apiKey?: string;
  apiSecret?: string;
  // ibkr
  token?: string;
  queryId?: string;
  // wallet
  address?: string;
  chains?: string[];
}

export interface ConfigFile {
  wallets: WalletConfig[];
  userProfile?: UserProfile;
}

// ─── Constants ──────────────────────────────────────────────────────

export const STABLECOINS = new Set([
  'USDT', 'USDC', 'BUSD', 'TUSD', 'USDP', 'DAI', 'FRAX',
  'FDUSD', 'PYUSD', 'USD1', 'USDD', 'GUSD', 'LUSD', 'SUSD',
  'USDS', 'U', 'RWUSD', 'BFUSD',
]);

export const COINGECKO_MAP: Record<string, string> = {
  'BTC': 'bitcoin',
  'ETH': 'ethereum',
  'SOL': 'solana',
  'BNB': 'binancecoin',
  'XRP': 'ripple',
  'ADA': 'cardano',
  'DOGE': 'dogecoin',
  'DOT': 'polkadot',
  'AVAX': 'avalanche-2',
  'LINK': 'chainlink',
  'MATIC': 'matic-network',
};

export const DEFAULT_FX_RATES: ExchangeRates = {
  USD: 1,
  CNY: 7.24,
  HKD: 7.8,
};

// ─── FX Helpers ─────────────────────────────────────────────────────

export function convertToDisplayCurrency(
  amount: number,
  fromCurrency: Currency,
  displayCurrency: Currency,
  rates: ExchangeRates,
): number {
  if (fromCurrency === displayCurrency) return amount;
  // Convert to USD first, then to display currency
  const amountInUsd = amount / rates[fromCurrency];
  return amountInUsd * rates[displayCurrency];
}

export function formatCurrency(amount: number, currency: Currency): string {
  const symbols: Record<Currency, string> = { USD: '$', CNY: '¥', HKD: 'HK$' };
  return `${symbols[currency]}${amount.toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 })}`;
}

export function generateId(): string {
  return Math.random().toString(36).substring(2, 10) + Date.now().toString(36);
}

// ─── Asset Detection (ported from priceController.ts) ───────────────

export function detectAssetDetails(
  quoteType: string,
  exchange: string,
  symbol: string,
): { type: AssetType; currency: Currency } | null {
  const q = quoteType?.toUpperCase();
  const ex = exchange?.toUpperCase();
  const s = symbol?.toUpperCase();

  if (s === 'USD' || s === 'CNY' || s === 'HKD') {
    return { type: 'CASH', currency: s as Currency };
  }
  if (q === 'CURRENCY') return null;
  if (q === 'CRYPTOCURRENCY' || s?.includes('-USD') || s?.includes('-BTC')) {
    return { type: 'CRYPTO', currency: 'USD' };
  }

  // A-Shares
  if (ex === 'SHG' || ex === 'SHE' || s.endsWith('.SS') || s.endsWith('.SZ')) {
    return { type: 'ASHARE', currency: 'CNY' };
  }
  // HK Stocks
  if (ex === 'HKG' || s.endsWith('.HK')) {
    return { type: 'HKSTOCK', currency: 'HKD' };
  }
  // US Stocks & ETFs
  const usExchanges = ['NYQ', 'NAS', 'NMS', 'NGM', 'ASE', 'PCX', 'BTS', 'NYS', 'BATS'];
  if (
    q === 'EQUITY' || q === 'ETF' || q === 'ETP' || q === 'INDEX' || q === 'MUTUALFUND' ||
    usExchanges.includes(ex) ||
    (!s.includes('.') && (q === 'EQUITY' || q === 'ETF'))
  ) {
    return { type: 'USSTOCK', currency: 'USD' };
  }
  return null;
}
```

### scripts/vitest.config.ts

```typescript
import { defineConfig } from 'vitest/config';

export default defineConfig({
  test: {
    root: '..',
    include: ['tests/**/*.test.ts'],
    globals: true,
  },
});
```

### tests/binance-sync.test.ts

```typescript
import { describe, it, expect, vi, beforeEach } from 'vitest';
import { createSignature, fetchBinanceBalances, validateBinanceCredentials } from '../scripts/binance-sync.js';
import { STABLECOINS } from '../scripts/utils.js';

const mockFetch = vi.fn();
vi.stubGlobal('fetch', mockFetch);

beforeEach(() => {
  mockFetch.mockReset();
});

describe('createSignature', () => {
  it('should create a valid HMAC-SHA256 signature', () => {
    const sig = createSignature('timestamp=1234567890', 'secret123');
    expect(sig).toMatch(/^[a-f0-9]{64}$/);
  });

  it('should produce different signatures for different secrets', () => {
    const sig1 = createSignature('timestamp=1234567890', 'secret1');
    const sig2 = createSignature('timestamp=1234567890', 'secret2');
    expect(sig1).not.toBe(sig2);
  });

  it('should produce different signatures for different data', () => {
    const sig1 = createSignature('timestamp=1111111111', 'secret');
    const sig2 = createSignature('timestamp=2222222222', 'secret');
    expect(sig1).not.toBe(sig2);
  });
});

describe('STABLECOINS classification', () => {
  it('should classify USDT as CASH', () => {
    expect(STABLECOINS.has('USDT')).toBe(true);
  });

  it('should classify USDC as CASH', () => {
    expect(STABLECOINS.has('USDC')).toBe(true);
  });

  it('should classify FDUSD as CASH', () => {
    expect(STABLECOINS.has('FDUSD')).toBe(true);
  });

  it('should not classify BTC as CASH', () => {
    expect(STABLECOINS.has('BTC')).toBe(false);
  });

  it('should not classify ETH as CASH', () => {
    expect(STABLECOINS.has('ETH')).toBe(false);
  });
});

describe('fetchBinanceBalances', () => {
  function mockSpotResponse(balances: Array<{ asset: string; free: string; locked: string }>) {
    return {
      ok: true,
      json: () => Promise.resolve({ balances }),
    };
  }

  function mockOptionalFailure() {
    return { ok: false, status: 403 };
  }

  it('should fetch and merge balances from all accounts', async () => {
    mockFetch.mockImplementation(async (url: string) => {
      if (url.includes('/api/v3/account')) {
        return mockSpotResponse([
          { asset: 'BTC', free: '1.0', locked: '0.5' },
          { asset: 'USDT', free: '1000', locked: '0' },
          { asset: 'LDBTC', free: '0.1', locked: '0' }, // LD prefix, should be skipped
        ]);
      }
      // All optional accounts return empty/fail
      return mockOptionalFailure();
    });

    const assets = await fetchBinanceBalances('key', 'secret');

    expect(assets).toHaveLength(2);
    const btc = assets.find(a => a.symbol === 'BTC');
    expect(btc).toBeDefined();
    expect(btc!.quantity).toBe(1.5);
    expect(btc!.type).toBe('CRYPTO');

    const usdt = assets.find(a => a.symbol === 'USDT');
    expect(usdt).toBeDefined();
    expect(usdt!.type).toBe('CASH');
    expect(usdt!.currency).toBe('USD');
  });

  it('should merge spot + funding balances', async () => {
    mockFetch.mockImplementation(async (url: string) => {
      if (url.includes('/api/v3/account')) {
        return mockSpotResponse([{ asset: 'BTC', free: '1.0', locked: '0' }]);
      }
      if (url.includes('/sapi/v1/asset/get-funding-asset')) {
        return {
          ok: true,
          json: () => Promise.resolve([{ asset: 'BTC', free: '0.5', locked: '0', freeze: '0' }]),
        };
      }
      return mockOptionalFailure();
    });

    const assets = await fetchBinanceBalances('key', 'secret');
    const btc = assets.find(a => a.symbol === 'BTC');
    expect(btc!.quantity).toBe(1.5); // 1.0 spot + 0.5 funding
  });

  it('should throw when spot account fails', async () => {
    mockFetch.mockImplementation(async () => ({
      ok: false,
      status: 401,
      text: () => Promise.resolve('Unauthorized'),
    }));

    await expect(fetchBinanceBalances('bad-key', 'bad-secret')).rejects.toThrow('Binance Spot API error');
  });

  it('should skip zero balances', async () => {
    mockFetch.mockImplementation(async (url: string) => {
      if (url.includes('/api/v3/account')) {
        return mockSpotResponse([
          { asset: 'BTC', free: '0', locked: '0' },
          { asset: 'ETH', free: '0.001', locked: '0' },
        ]);
      }
      return mockOptionalFailure();
    });

    const assets = await fetchBinanceBalances('key', 'secret');
    expect(assets).toHaveLength(1);
    expect(assets[0].symbol).toBe('ETH');
  });
});

describe('validateBinanceCredentials', () => {
  it('should return valid for successful response', async () => {
    mockFetch.mockResolvedValueOnce({ ok: true });

    const result = await validateBinanceCredentials('good-key', 'good-secret');
    expect(result.valid).toBe(true);
  });

  it('should return invalid for failed response', async () => {
    mockFetch.mockResolvedValueOnce({
      ok: false,
      status: 401,
      text: () => Promise.resolve('{"code":-2015,"msg":"Invalid API-key"}'),
    });

    const result = await validateBinanceCredentials('bad-key', 'bad-secret');
    expect(result.valid).toBe(false);
    expect(result.error).toContain('401');
  });

  it('should handle network errors', async () => {
    mockFetch.mockRejectedValueOnce(new Error('Connection refused'));

    const result = await validateBinanceCredentials('key', 'secret');
    expect(result.valid).toBe(false);
    expect(result.error).toBe('Connection refused');
  });
});
```

### tests/blockchain-sync.test.ts

```typescript
import { describe, it, expect } from 'vitest';
import { CHAIN_CONFIGS, isValidEvmAddress } from '../scripts/blockchain-sync.js';
import type { ChainType } from '../scripts/blockchain-sync.js';

describe('CHAIN_CONFIGS', () => {
  it('should have 5 supported chains', () => {
    const chains = Object.keys(CHAIN_CONFIGS);
    expect(chains).toHaveLength(5);
    expect(chains).toContain('ETH');
    expect(chains).toContain('BSC');
    expect(chains).toContain('POLYGON');
    expect(chains).toContain('ARBITRUM');
    expect(chains).toContain('OPTIMISM');
  });

  it('should have valid RPC URLs', () => {
    for (const config of Object.values(CHAIN_CONFIGS)) {
      expect(config.rpcUrl).toMatch(/^https?:\/\//);
    }
  });

  it('should have native symbols for each chain', () => {
    expect(CHAIN_CONFIGS.ETH.nativeSymbol).toBe('ETH');
    expect(CHAIN_CONFIGS.BSC.nativeSymbol).toBe('BNB');
    expect(CHAIN_CONFIGS.POLYGON.nativeSymbol).toBe('MATIC');
    expect(CHAIN_CONFIGS.ARBITRUM.nativeSymbol).toBe('ETH');
    expect(CHAIN_CONFIGS.OPTIMISM.nativeSymbol).toBe('ETH');
  });
});

describe('isValidEvmAddress', () => {
  it('should validate correct EVM addresses', () => {
    expect(isValidEvmAddress('0xd8dA6BF26964aF9D7eEd9e03E53415D37aA96045')).toBe(true);
    expect(isValidEvmAddress('0x0000000000000000000000000000000000000000')).toBe(true);
  });

  it('should reject invalid addresses', () => {
    expect(isValidEvmAddress('not-an-address')).toBe(false);
    expect(isValidEvmAddress('0x123')).toBe(false);
    expect(isValidEvmAddress('')).toBe(false);
  });

  it('should handle checksummed and non-checksummed addresses', () => {
    // All lowercase (non-checksummed)
    expect(isValidEvmAddress('0xd8da6bf26964af9d7eed9e03e53415d37aa96045')).toBe(true);
    // Mixed case (checksummed)
    expect(isValidEvmAddress('0xd8dA6BF26964aF9D7eEd9e03E53415D37aA96045')).toBe(true);
  });
});

// Note: fetchWalletBalances and fetchAllChainBalances are not unit-tested here
// because they make real RPC calls to blockchain nodes. These should be tested
// in integration tests or with mocked ethers providers.
// The logic is straightforward and directly ported from the server version.
```

### tests/data-store.test.ts

```typescript
import { describe, it, expect, beforeEach, afterEach, vi } from 'vitest';
import fs from 'node:fs';
import path from 'node:path';
import os from 'node:os';

// We'll use a temp directory to avoid touching real ~/.portfolio-tracker
let tmpDir: string;
let originalHome: string | undefined;

beforeEach(() => {
  tmpDir = fs.mkdtempSync(path.join(os.tmpdir(), 'pt-test-'));
  originalHome = process.env.HOME;
  process.env.HOME = tmpDir;
});

afterEach(() => {
  process.env.HOME = originalHome;
  fs.rmSync(tmpDir, { recursive: true, force: true });
  // Clear module cache so data-store re-reads HOME
  vi.resetModules();
});

async function importDataStore() {
  return import('../scripts/data-store.js');
}

describe('loadData', () => {
  it('should create default data file when none exists', async () => {
    const { loadData } = await importDataStore();
    const data = loadData();

    expect(data.version).toBe(1);
    expect(data.displayCurrency).toBe('USD');
    expect(data.portfolios).toHaveLength(1);
    expect(data.portfolios[0].name).toBe('Main');
    expect(data.portfolios[0].assets).toEqual([]);
    expect(data.currentPortfolioId).toBe(data.portfolios[0].id);
    expect(data.lastPriceRefresh).toBeNull();

    // Verify file was written
    const filePath = path.join(tmpDir, '.portfolio-tracker', 'data.json');
    expect(fs.existsSync(filePath)).toBe(true);
  });

  it('should load existing data file', async () => {
    const dir = path.join(tmpDir, '.portfolio-tracker');
    fs.mkdirSync(dir, { recursive: true });
    const testData = {
      version: 1,
      currentPortfolioId: 'test-id',
      displayCurrency: 'CNY',
      exchangeRates: { USD: 1, CNY: 7.24, HKD: 7.8 },
      lastPriceRefresh: '2024-01-01',
      portfolios: [{ id: 'test-id', name: 'Test', assets: [] }],
    };
    fs.writeFileSync(path.join(dir, 'data.json'), JSON.stringify(testData));

    const { loadData } = await importDataStore();
    const data = loadData();

    expect(data.displayCurrency).toBe('CNY');
    expect(data.currentPortfolioId).toBe('test-id');
    expect(data.portfolios[0].name).toBe('Test');
  });
});

describe('saveData', () => {
  it('should write data to file', async () => {
    const { loadData, saveData } = await importDataStore();
    const data = loadData();
    data.displayCurrency = 'HKD';
    saveData(data);

    const filePath = path.join(tmpDir, '.portfolio-tracker', 'data.json');
    const raw = fs.readFileSync(filePath, 'utf-8');
    const parsed = JSON.parse(raw);
    expect(parsed.displayCurrency).toBe('HKD');
  });
});

describe('loadConfig', () => {
  it('should create default config when none exists', async () => {
    const { loadConfig } = await importDataStore();
    const config = loadConfig();

    expect(config.wallets).toEqual([]);
    expect(config.userProfile).toBeUndefined();
  });
});

describe('getCurrentPortfolio', () => {
  it('should return the current portfolio', async () => {
    const { loadData, getCurrentPortfolio } = await importDataStore();
    const data = loadData();
    const portfolio = getCurrentPortfolio(data);

    expect(portfolio.name).toBe('Main');
    expect(portfolio.id).toBe(data.currentPortfolioId);
  });

  it('should fallback to first portfolio if current ID is invalid', async () => {
    const { loadData, getCurrentPortfolio } = await importDataStore();
    const data = loadData();
    data.currentPortfolioId = 'nonexistent';
    const portfolio = getCurrentPortfolio(data);

    expect(portfolio.name).toBe('Main');
    expect(data.currentPortfolioId).toBe(data.portfolios[0].id);
  });
});

describe('addAsset / removeAsset / updateAsset', () => {
  it('should add an asset to current portfolio', async () => {
    const { loadData, addAsset, getCurrentPortfolio } = await importDataStore();
    const data = loadData();

    const asset = {
      id: 'test-asset-1',
      type: 'CRYPTO' as const,
      symbol: 'BTC',
      name: 'Bitcoin',
      quantity: 1.5,
      avgPrice: 40000,
      currentPrice: 50000,
      currency: 'USD' as const,
      transactions: [],
    };

    addAsset(data, asset);
    const portfolio = getCurrentPortfolio(data);
    expect(portfolio.assets).toHaveLength(1);
    expect(portfolio.assets[0].symbol).toBe('BTC');
  });

  it('should remove an asset', async () => {
    const { loadData, addAsset, removeAsset, getCurrentPortfolio } = await importDataStore();
    const data = loadData();

    addAsset(data, {
      id: 'rm-1', type: 'CRYPTO', symbol: 'ETH', name: 'Ethereum',
      quantity: 10, avgPrice: 3000, currentPrice: 3500, currency: 'USD', transactions: [],
    });

    removeAsset(data, 'rm-1');
    expect(getCurrentPortfolio(data).assets).toHaveLength(0);
  });

  it('should update an asset', async () => {
    const { loadData, addAsset, updateAsset, getCurrentPortfolio } = await importDataStore();
    const data = loadData();

    addAsset(data, {
      id: 'upd-1', type: 'USSTOCK', symbol: 'AAPL', name: 'Apple',
      quantity: 100, avgPrice: 150, currentPrice: 175, currency: 'USD', transactions: [],
    });

    updateAsset(data, 'upd-1', { currentPrice: 180, quantity: 110 });
    const asset = getCurrentPortfolio(data).assets[0];
    expect(asset.currentPrice).toBe(180);
    expect(asset.quantity).toBe(110);
  });

  it('should throw when updating non-existent asset', async () => {
    const { loadData, updateAsset } = await importDataStore();
    const data = loadData();
    expect(() => updateAsset(data, 'nope', { quantity: 1 })).toThrow('Asset nope not found');
  });
});

describe('portfolio management', () => {
  it('should create a new portfolio', async () => {
    const { loadData, createPortfolio } = await importDataStore();
    const data = loadData();
    createPortfolio(data, 'Second');
    expect(data.portfolios).toHaveLength(2);
    expect(data.portfolios[1].name).toBe('Second');
  });

  it('should switch portfolio', async () => {
    const { loadData, createPortfolio, switchPortfolio } = await importDataStore();
    const data = loadData();
    createPortfolio(data, 'Other');
    const otherId = data.portfolios[1].id;

    switchPortfolio(data, otherId);
    expect(data.currentPortfolioId).toBe(otherId);
  });

  it('should throw when switching to non-existent portfolio', async () => {
    const { loadData, switchPortfolio } = await importDataStore();
    const data = loadData();
    expect(() => switchPortfolio(data, 'bad-id')).toThrow('Portfolio bad-id not found');
  });

  it('should delete a portfolio', async () => {
    const { loadData, createPortfolio, deletePortfolio } = await importDataStore();
    const data = loadData();
    createPortfolio(data, 'ToDelete');
    const deleteId = data.portfolios[1].id;

    deletePortfolio(data, deleteId);
    expect(data.portfolios).toHaveLength(1);
  });

  it('should not delete the last portfolio', async () => {
    const { loadData, deletePortfolio } = await importDataStore();
    const data = loadData();
    expect(() => deletePortfolio(data, data.portfolios[0].id)).toThrow('Cannot delete the last portfolio');
  });

  it('should update currentPortfolioId when deleting current portfolio', async () => {
    const { loadData, createPortfolio, switchPortfolio, deletePortfolio } = await importDataStore();
    const data = loadData();
    const firstId = data.portfolios[0].id;
    createPortfolio(data, 'Second');
    const secondId = data.portfolios[1].id;

    switchPortfolio(data, secondId);
    deletePortfolio(data, secondId);
    expect(data.currentPortfolioId).toBe(firstId);
  });
});

describe('setDisplayCurrency / updateExchangeRates', () => {
  it('should set display currency', async () => {
    const { loadData, setDisplayCurrency } = await importDataStore();
    const data = loadData();
    setDisplayCurrency(data, 'CNY');
    expect(data.displayCurrency).toBe('CNY');
  });

  it('should update exchange rates', async () => {
    const { loadData, updateExchangeRates } = await importDataStore();
    const data = loadData();
    updateExchangeRates(data, { USD: 1, CNY: 7.3, HKD: 7.85 });
    expect(data.exchangeRates.CNY).toBe(7.3);
    expect(data.exchangeRates.HKD).toBe(7.85);
  });
});
```

### tests/fetch-prices.test.ts

```typescript
import { describe, it, expect, vi, beforeEach, afterEach } from 'vitest';
import {
  fetchCryptoPrice,
  fetchStockPrice,
  fetchFXRates,
  fetchHistoricalData,
  searchSymbols,
  refreshAllPrices,
} from '../scripts/fetch-prices.js';
import type { Asset } from '../scripts/utils.js';

// Mock global fetch
const mockFetch = vi.fn();
vi.stubGlobal('fetch', mockFetch);

beforeEach(() => {
  mockFetch.mockReset();
});

describe('fetchCryptoPrice', () => {
  it('should fetch price from Binance', async () => {
    mockFetch.mockResolvedValueOnce({
      ok: true,
      json: () => Promise.resolve({ symbol: 'BTCUSDT', price: '67500.00' }),
    });

    const price = await fetchCryptoPrice('BTC');
    expect(price).toBe(67500);
    expect(mockFetch).toHaveBeenCalledWith(
      'https://api.binance.com/api/v3/ticker/price?symbol=BTCUSDT',
    );
  });

  it('should handle BTC-USD format symbols', async () => {
    mockFetch.mockResolvedValueOnce({
      ok: true,
      json: () => Promise.resolve({ price: '67500.00' }),
    });

    const price = await fetchCryptoPrice('BTC-USD');
    expect(price).toBe(67500);
    expect(mockFetch).toHaveBeenCalledWith(
      'https://api.binance.com/api/v3/ticker/price?symbol=BTCUSDT',
    );
  });

  it('should fallback to CoinGecko when Binance fails', async () => {
    mockFetch
      .mockResolvedValueOnce({ ok: false }) // Binance fails
      .mockResolvedValueOnce({
        ok: true,
        json: () => Promise.resolve({ bitcoin: { usd: 67000 } }),
      });

    const price = await fetchCryptoPrice('BTC');
    expect(price).toBe(67000);
    expect(mockFetch).toHaveBeenCalledTimes(2);
  });

  it('should return null when both sources fail', async () => {
    mockFetch
      .mockResolvedValueOnce({ ok: false })
      .mockResolvedValueOnce({ ok: false });

    const price = await fetchCryptoPrice('BTC');
    expect(price).toBeNull();
  });

  it('should return null for unknown crypto with no CoinGecko mapping', async () => {
    mockFetch.mockResolvedValueOnce({ ok: false });

    const price = await fetchCryptoPrice('UNKNOWNCOIN');
    expect(price).toBeNull();
    // Should only call Binance, no CoinGecko fallback for unknown
    expect(mockFetch).toHaveBeenCalledTimes(1);
  });
});

describe('fetchStockPrice', () => {
  it('should fetch stock price from Yahoo Finance', async () => {
    mockFetch.mockResolvedValueOnce({
      ok: true,
      json: () => Promise.resolve({
        chart: { result: [{ meta: { regularMarketPrice: 175.50 } }] },
      }),
    });

    const price = await fetchStockPrice('AAPL');
    expect(price).toBe(175.50);
  });

  it('should return null when Yahoo returns 404', async () => {
    mockFetch.mockResolvedValueOnce({ ok: false });

    const price = await fetchStockPrice('INVALID');
    expect(price).toBeNull();
  });

  it('should return null when data structure is unexpected', async () => {
    mockFetch.mockResolvedValueOnce({
      ok: true,
      json: () => Promise.resolve({ chart: { result: [{ meta: {} }] } }),
    });

    const price = await fetchStockPrice('AAPL');
    expect(price).toBeNull();
  });

  it('should handle network errors gracefully', async () => {
    mockFetch.mockRejectedValueOnce(new Error('Network error'));

    const price = await fetchStockPrice('AAPL');
    expect(price).toBeNull();
  });
});

describe('fetchFXRates', () => {
  it('should fetch FX rates from Yahoo Finance', async () => {
    mockFetch
      .mockResolvedValueOnce({
        ok: true,
        json: () => Promise.resolve({
          chart: { result: [{ meta: { regularMarketPrice: 7.25 } }] },
        }),
      })
      .mockResolvedValueOnce({
        ok: true,
        json: () => Promise.resolve({
          chart: { result: [{ meta: { regularMarketPrice: 7.81 } }] },
        }),
      });

    const rates = await fetchFXRates();
    expect(rates.USD).toBe(1);
    expect(rates.CNY).toBe(7.25);
    expect(rates.HKD).toBe(7.81);
  });

  it('should use fallback rates when Yahoo fails', async () => {
    mockFetch
      .mockResolvedValueOnce({ ok: false })
      .mockResolvedValueOnce({ ok: false });

    const rates = await fetchFXRates();
    expect(rates.USD).toBe(1);
    expect(rates.CNY).toBe(7.24);
    expect(rates.HKD).toBe(7.8);
  });

  it('should use partial fallback', async () => {
    mockFetch
      .mockResolvedValueOnce({
        ok: true,
        json: () => Promise.resolve({
          chart: { result: [{ meta: { regularMarketPrice: 7.3 } }] },
        }),
      })
      .mockResolvedValueOnce({ ok: false });

    const rates = await fetchFXRates();
    expect(rates.CNY).toBe(7.3);
    expect(rates.HKD).toBe(7.8); // fallback
  });
});

describe('fetchHistoricalData', () => {
  it('should fetch 3yr monthly data', async () => {
    mockFetch.mockResolvedValueOnce({
      ok: true,
      json: () => Promise.resolve({
        chart: {
          result: [{
            indicators: {
              adjclose: [{ adjclose: [100, 110, null, 120, 130] }],
            },
          }],
        },
      }),
    });

    const result = await fetchHistoricalData('AAPL');
    expect(result).toEqual({ start: 100, end: 130, count: 4 });
  });

  it('should return null when less than 2 data points', async () => {
    mockFetch.mockResolvedValueOnce({
      ok: true,
      json: () => Promise.resolve({
        chart: {
          result: [{
            indicators: { adjclose: [{ adjclose: [null, null, 100] }] },
          }],
        },
      }),
    });

    const result = await fetchHistoricalData('NEW');
    expect(result).toBeNull();
  });

  it('should return null on HTTP error', async () => {
    mockFetch.mockResolvedValueOnce({ ok: false });

    const result = await fetchHistoricalData('INVALID');
    expect(result).toBeNull();
  });
});

describe('searchSymbols', () => {
  it('should search and map results', async () => {
    mockFetch.mockResolvedValueOnce({
      ok: true,
      json: () => Promise.resolve({
        quotes: [
          { symbol: 'AAPL', shortname: 'Apple Inc.', quoteType: 'EQUITY', exchange: 'NAS' },
          { symbol: 'BTC-USD', shortname: 'Bitcoin USD', quoteType: 'CRYPTOCURRENCY', exchange: 'CCC' },
          { symbol: 'EURUSD=X', shortname: 'EUR/USD', quoteType: 'CURRENCY', exchange: 'CCY' },
        ],
      }),
    });

    const results = await searchSymbols('apple');
    expect(results).toHaveLength(2); // CURRENCY filtered out
    expect(results[0]).toEqual({
      symbol: 'AAPL',
      shortname: 'Apple Inc.',
      quoteType: 'EQUITY',
      exchange: 'NAS',
      type: 'USSTOCK',
      currency: 'USD',
    });
    expect(results[1].type).toBe('CRYPTO');
  });

  it('should return empty array on error', async () => {
    mockFetch.mockRejectedValueOnce(new Error('Network error'));

    const results = await searchSymbols('anything');
    expect(results).toEqual([]);
  });
});

describe('refreshAllPrices', () => {
  it('should skip CASH assets and deduplicate symbols', async () => {
    const assets: Asset[] = [
      { id: '1', type: 'CRYPTO', symbol: 'BTC', name: 'Bitcoin', quantity: 1, avgPrice: 60000, currentPrice: 60000, currency: 'USD', transactions: [] },
      { id: '2', type: 'CRYPTO', symbol: 'BTC', name: 'Bitcoin', quantity: 0.5, avgPrice: 65000, currentPrice: 60000, currency: 'USD', transactions: [] },
      { id: '3', type: 'CASH', symbol: 'USD', name: 'US Dollar', quantity: 10000, avgPrice: 1, currentPrice: 1, currency: 'USD', transactions: [] },
      { id: '4', type: 'USSTOCK', symbol: 'AAPL', name: 'Apple', quantity: 10, avgPrice: 150, currentPrice: 150, currency: 'USD', transactions: [] },
    ];

    mockFetch
      .mockResolvedValueOnce({ ok: true, json: () => Promise.resolve({ price: '70000.00' }) }) // BTC
      .mockResolvedValueOnce({
        ok: true, json: () => Promise.resolve({ chart: { result: [{ meta: { regularMarketPrice: 180 } }] } }),
      }); // AAPL

    const prices = await refreshAllPrices(assets);
    expect(prices.get('BTC')).toBe(70000);
    expect(prices.get('AAPL')).toBe(180);
    expect(prices.has('USD')).toBe(false);
    // BTC should only be fetched once (dedup)
    expect(mockFetch).toHaveBeenCalledTimes(2);
  });

  it('should set stablecoin price to 1 instead of fetching', async () => {
    const assets: Asset[] = [
      { id: '1', type: 'CRYPTO', symbol: 'RWUSD', name: 'RWUSD', quantity: 1000, avgPrice: 1, currentPrice: 1, currency: 'USD', transactions: [] },
      { id: '2', type: 'CRYPTO', symbol: 'BFUSD', name: 'BFUSD', quantity: 5000, avgPrice: 1, currentPrice: 1, currency: 'USD', transactions: [] },
      { id: '3', type: 'CRYPTO', symbol: 'FDUSD', name: 'FDUSD', quantity: 2000, avgPrice: 1, currentPrice: 1, currency: 'USD', transactions: [] },
      { id: '4', type: 'CRYPTO', symbol: 'BTC', name: 'Bitcoin', quantity: 1, avgPrice: 60000, currentPrice: 60000, currency: 'USD', transactions: [] },
    ];

    mockFetch.mockResolvedValueOnce({
      ok: true,
      json: () => Promise.resolve({ price: '70000.00' }),
    }); // only BTC should be fetched

    const prices = await refreshAllPrices(assets);
    expect(prices.get('RWUSD')).toBe(1);
    expect(prices.get('BFUSD')).toBe(1);
    expect(prices.get('FDUSD')).toBe(1);
    expect(prices.get('BTC')).toBe(70000);
    // stablecoins should not trigger any fetch
    expect(mockFetch).toHaveBeenCalledTimes(1);
  });

  it('should handle partial failures gracefully', async () => {
    const assets: Asset[] = [
      { id: '1', type: 'CRYPTO', symbol: 'BTC', name: 'Bitcoin', quantity: 1, avgPrice: 60000, currentPrice: 60000, currency: 'USD', transactions: [] },
      { id: '2', type: 'USSTOCK', symbol: 'AAPL', name: 'Apple', quantity: 10, avgPrice: 150, currentPrice: 150, currency: 'USD', transactions: [] },
    ];

    // Both tasks run concurrently via Promise.allSettled, so mock by URL
    mockFetch.mockImplementation(async (url: string) => {
      if (url.includes('binance.com')) throw new Error('Network error');
      if (url.includes('coingecko.com')) throw new Error('Network error');
      if (url.includes('yahoo.com')) {
        return { ok: true, json: () => Promise.resolve({ chart: { result: [{ meta: { regularMarketPrice: 180 } }] } }) };
      }
      return { ok: false };
    });

    const prices = await refreshAllPrices(assets);
    expect(prices.has('BTC')).toBe(false); // failed
    expect(prices.get('AAPL')).toBe(180); // succeeded
  });
});
```

### tests/ibkr-sync.test.ts

```typescript
import { describe, it, expect } from 'vitest';
import {
  mapIbkrSymbol,
  mapIbkrAssetType,
  parseOpenPositions,
  parseCashReport,
  parseTrades,
  parseFlexResponse,
} from '../scripts/ibkr-sync.js';

describe('mapIbkrSymbol', () => {
  it('should pad SEHK symbols to 4 digits with .HK suffix', () => {
    expect(mapIbkrSymbol('700', 'SEHK')).toBe('0700.HK');
    expect(mapIbkrSymbol('9988', 'SEHK')).toBe('9988.HK');
    expect(mapIbkrSymbol('3', 'SEHK')).toBe('0003.HK');
  });

  it('should return symbol unchanged for non-SEHK exchanges', () => {
    expect(mapIbkrSymbol('AAPL', 'NASDAQ')).toBe('AAPL');
    expect(mapIbkrSymbol('MSFT', 'NYSE')).toBe('MSFT');
  });
});

describe('mapIbkrAssetType', () => {
  it('should return HKSTOCK for SEHK', () => {
    expect(mapIbkrAssetType('SEHK')).toBe('HKSTOCK');
  });

  it('should return USSTOCK for other exchanges', () => {
    expect(mapIbkrAssetType('NASDAQ')).toBe('USSTOCK');
    expect(mapIbkrAssetType('NYSE')).toBe('USSTOCK');
    expect(mapIbkrAssetType('ARCA')).toBe('USSTOCK');
  });
});

const SAMPLE_FLEX_XML = `<?xml version="1.0" encoding="UTF-8"?>
<FlexQueryResponse queryName="Test" type="AF">
  <FlexStatements count="1">
    <FlexStatement accountId="U1234567" fromDate="2024-01-01" toDate="2024-06-15">
      <OpenPositions>
        <OpenPosition symbol="AAPL" description="APPLE INC" position="100" costBasisPrice="150.5" markPrice="175.0" listingExchange="NASDAQ" />
        <OpenPosition symbol="AAPL" description="APPLE INC" position="50" costBasisPrice="160.0" markPrice="175.0" listingExchange="NASDAQ" />
        <OpenPosition symbol="700" description="TENCENT" position="200" costBasisPrice="350.0" markPrice="380.0" listingExchange="SEHK" />
      </OpenPositions>
      <CashReport>
        <CashReportCurrency currency="USD" endingCash="5000.50" />
        <CashReportCurrency currency="HKD" endingCash="12000.00" />
        <CashReportCurrency currency="BASE_SUMMARY" endingCash="6500.00" />
        <CashReportCurrency currency="TOTAL" endingCash="6500.00" />
      </CashReport>
      <Trades>
        <Trade symbol="AAPL" description="APPLE INC" dateTime="2024-06-15;153000" quantity="100" tradePrice="170.5" currency="USD" buySell="BUY" listingExchange="NASDAQ" />
        <Trade symbol="700" description="TENCENT" dateTime="2024-06-10;100000" quantity="-50" tradePrice="375.0" currency="HKD" buySell="SELL" listingExchange="SEHK" />
      </Trades>
    </FlexStatement>
  </FlexStatements>
</FlexQueryResponse>`;

describe('parseOpenPositions', () => {
  it('should aggregate LOT-level positions by symbol', () => {
    const positions = parseOpenPositions(SAMPLE_FLEX_XML);

    expect(positions).toHaveLength(2);

    const aapl = positions.find(p => p.symbol === 'AAPL');
    expect(aapl).toBeDefined();
    expect(aapl!.quantity).toBe(150); // 100 + 50
    // Weighted avg: (100*150.5 + 50*160) / 150 = 23050/150 = 153.67
    expect(aapl!.avgPrice).toBeCloseTo(153.67, 1);
    expect(aapl!.currentPrice).toBe(175);
    expect(aapl!.type).toBe('USSTOCK');
    expect(aapl!.currency).toBe('USD');
  });

  it('should map SEHK symbols correctly', () => {
    const positions = parseOpenPositions(SAMPLE_FLEX_XML);
    const tencent = positions.find(p => p.symbol === '0700.HK');

    expect(tencent).toBeDefined();
    expect(tencent!.quantity).toBe(200);
    expect(tencent!.type).toBe('HKSTOCK');
    expect(tencent!.currency).toBe('HKD');
  });

  it('should return empty array for missing data', () => {
    const xml = '<?xml version="1.0"?><FlexQueryResponse><FlexStatements><FlexStatement></FlexStatement></FlexStatements></FlexQueryResponse>';
    expect(parseOpenPositions(xml)).toEqual([]);
  });

  it('should skip zero-quantity positions', () => {
    const xml = `<?xml version="1.0"?>
    <FlexQueryResponse><FlexStatements><FlexStatement>
      <OpenPositions>
        <OpenPosition symbol="AAPL" description="APPLE" position="0" costBasisPrice="150" markPrice="175" listingExchange="NASDAQ" />
      </OpenPositions>
    </FlexStatement></FlexStatements></FlexQueryResponse>`;

    expect(parseOpenPositions(xml)).toEqual([]);
  });
});

describe('parseCashReport', () => {
  it('should parse cash balances and filter summaries', () => {
    const cash = parseCashReport(SAMPLE_FLEX_XML);

    expect(cash).toHaveLength(2);
    expect(cash.find(c => c.currency === 'USD')?.amount).toBe(5000.5);
    expect(cash.find(c => c.currency === 'HKD')?.amount).toBe(12000);
    expect(cash.find(c => c.currency === 'BASE_SUMMARY')).toBeUndefined();
    expect(cash.find(c => c.currency === 'TOTAL')).toBeUndefined();
  });

  it('should filter zero/negative balances', () => {
    const xml = `<?xml version="1.0"?>
    <FlexQueryResponse><FlexStatements><FlexStatement>
      <CashReport>
        <CashReportCurrency currency="USD" endingCash="0" />
        <CashReportCurrency currency="HKD" endingCash="-100" />
      </CashReport>
    </FlexStatement></FlexStatements></FlexQueryResponse>`;

    expect(parseCashReport(xml)).toEqual([]);
  });
});

describe('parseTrades', () => {
  it('should parse trades with correct datetime', () => {
    const trades = parseTrades(SAMPLE_FLEX_XML);

    expect(trades).toHaveLength(2);

    const aaplTrade = trades.find(t => t.symbol === 'AAPL');
    expect(aaplTrade).toBeDefined();
    expect(aaplTrade!.quantity).toBe(100);
    expect(aaplTrade!.tradePrice).toBe(170.5);
    expect(aaplTrade!.buySell).toBe('BUY');
    expect(aaplTrade!.type).toBe('USSTOCK');
    // Verify dateTime parsing: "2024-06-15;153000" -> "2024-06-15T15:30:00"
    expect(aaplTrade!.dateTime).toContain('2024-06-15');
  });

  it('should normalize sell quantity to absolute value', () => {
    const trades = parseTrades(SAMPLE_FLEX_XML);
    const tencentTrade = trades.find(t => t.symbol === '0700.HK');

    expect(tencentTrade).toBeDefined();
    expect(tencentTrade!.quantity).toBe(50); // abs(-50)
    expect(tencentTrade!.buySell).toBe('SELL');
  });
});

describe('parseFlexResponse', () => {
  it('should parse success response', () => {
    const xml = `<FlexStatementResponse>
      <Status>Success</Status>
      <ReferenceCode>12345678</ReferenceCode>
    </FlexStatementResponse>`;

    const result = parseFlexResponse(xml);
    expect(result.status).toBe('Success');
    expect(result.referenceCode).toBe('12345678');
  });

  it('should parse error response', () => {
    const xml = `<FlexStatementResponse>
      <Status>Fail</Status>
      <ErrorCode>1018</ErrorCode>
      <ErrorMessage>Too many requests</ErrorMessage>
    </FlexStatementResponse>`;

    const result = parseFlexResponse(xml);
    expect(result.status).toBe('Fail');
    expect(result.errorCode).toBe('1018');
    expect(result.errorMessage).toBe('Too many requests');
  });

  it('should parse 1019 (statement generating) response', () => {
    const xml = `<FlexStatementResponse>
      <Status>Warn</Status>
      <ErrorCode>1019</ErrorCode>
      <ErrorMessage>Statement is being generated</ErrorMessage>
    </FlexStatementResponse>`;

    const result = parseFlexResponse(xml);
    expect(result.errorCode).toBe('1019');
  });
});
```

### tests/utils.test.ts

```typescript
import { describe, it, expect } from 'vitest';
import {
  STABLECOINS,
  COINGECKO_MAP,
  DEFAULT_FX_RATES,
  convertToDisplayCurrency,
  formatCurrency,
  generateId,
  detectAssetDetails,
} from '../scripts/utils.js';

describe('STABLECOINS', () => {
  it('should contain common stablecoins', () => {
    expect(STABLECOINS.has('USDT')).toBe(true);
    expect(STABLECOINS.has('USDC')).toBe(true);
    expect(STABLECOINS.has('BUSD')).toBe(true);
    expect(STABLECOINS.has('DAI')).toBe(true);
    expect(STABLECOINS.has('FDUSD')).toBe(true);
  });

  it('should contain BFUSD and RWUSD as stablecoins', () => {
    expect(STABLECOINS.has('BFUSD')).toBe(true);
    expect(STABLECOINS.has('RWUSD')).toBe(true);
  });

  it('should not contain non-stablecoins', () => {
    expect(STABLECOINS.has('BTC')).toBe(false);
    expect(STABLECOINS.has('ETH')).toBe(false);
    expect(STABLECOINS.has('SOL')).toBe(false);
  });
});

describe('COINGECKO_MAP', () => {
  it('should map common crypto symbols to CoinGecko IDs', () => {
    expect(COINGECKO_MAP['BTC']).toBe('bitcoin');
    expect(COINGECKO_MAP['ETH']).toBe('ethereum');
    expect(COINGECKO_MAP['SOL']).toBe('solana');
    expect(COINGECKO_MAP['MATIC']).toBe('matic-network');
  });
});

describe('convertToDisplayCurrency', () => {
  const rates = { USD: 1, CNY: 7.24, HKD: 7.8 };

  it('should return same amount when currencies match', () => {
    expect(convertToDisplayCurrency(100, 'USD', 'USD', rates)).toBe(100);
    expect(convertToDisplayCurrency(724, 'CNY', 'CNY', rates)).toBe(724);
  });

  it('should convert CNY to USD', () => {
    const result = convertToDisplayCurrency(724, 'CNY', 'USD', rates);
    expect(result).toBeCloseTo(100, 1);
  });

  it('should convert USD to CNY', () => {
    const result = convertToDisplayCurrency(100, 'USD', 'CNY', rates);
    expect(result).toBeCloseTo(724, 1);
  });

  it('should convert HKD to USD', () => {
    const result = convertToDisplayCurrency(780, 'HKD', 'USD', rates);
    expect(result).toBeCloseTo(100, 1);
  });

  it('should convert CNY to HKD', () => {
    const result = convertToDisplayCurrency(724, 'CNY', 'HKD', rates);
    expect(result).toBeCloseTo(780, 1);
  });
});

describe('formatCurrency', () => {
  it('should format USD', () => {
    expect(formatCurrency(1234.56, 'USD')).toBe('$1,234.56');
  });

  it('should format CNY', () => {
    expect(formatCurrency(1234.56, 'CNY')).toBe('¥1,234.56');
  });

  it('should format HKD', () => {
    expect(formatCurrency(1234.56, 'HKD')).toBe('HK$1,234.56');
  });

  it('should handle zero', () => {
    expect(formatCurrency(0, 'USD')).toBe('$0.00');
  });
});

describe('generateId', () => {
  it('should return a non-empty string', () => {
    const id = generateId();
    expect(id.length).toBeGreaterThan(0);
  });

  it('should return unique IDs', () => {
    const ids = new Set(Array.from({ length: 100 }, () => generateId()));
    expect(ids.size).toBe(100);
  });
});

describe('detectAssetDetails', () => {
  it('should detect cash currencies', () => {
    expect(detectAssetDetails('', '', 'USD')).toEqual({ type: 'CASH', currency: 'USD' });
    expect(detectAssetDetails('', '', 'CNY')).toEqual({ type: 'CASH', currency: 'CNY' });
    expect(detectAssetDetails('', '', 'HKD')).toEqual({ type: 'CASH', currency: 'HKD' });
  });

  it('should filter out currency quote types', () => {
    expect(detectAssetDetails('CURRENCY', 'CCY', 'EURUSD=X')).toBeNull();
  });

  it('should detect cryptocurrencies', () => {
    expect(detectAssetDetails('CRYPTOCURRENCY', '', 'BTC-USD')).toEqual({ type: 'CRYPTO', currency: 'USD' });
    expect(detectAssetDetails('EQUITY', '', 'ETH-USD')).toEqual({ type: 'CRYPTO', currency: 'USD' });
  });

  it('should detect A-Shares', () => {
    expect(detectAssetDetails('EQUITY', 'SHG', '600519.SS')).toEqual({ type: 'ASHARE', currency: 'CNY' });
    expect(detectAssetDetails('EQUITY', 'SHE', '000001.SZ')).toEqual({ type: 'ASHARE', currency: 'CNY' });
  });

  it('should detect HK Stocks', () => {
    expect(detectAssetDetails('EQUITY', 'HKG', '0700.HK')).toEqual({ type: 'HKSTOCK', currency: 'HKD' });
  });

  it('should detect US Stocks', () => {
    expect(detectAssetDetails('EQUITY', 'NAS', 'AAPL')).toEqual({ type: 'USSTOCK', currency: 'USD' });
    expect(detectAssetDetails('ETF', 'NYQ', 'SPY')).toEqual({ type: 'USSTOCK', currency: 'USD' });
    expect(detectAssetDetails('MUTUALFUND', 'NAS', 'VFIAX')).toEqual({ type: 'USSTOCK', currency: 'USD' });
  });

  it('should return null for unrecognized assets', () => {
    expect(detectAssetDetails('FUTURE', 'CME', 'CL=F')).toBeNull();
  });
});
```

