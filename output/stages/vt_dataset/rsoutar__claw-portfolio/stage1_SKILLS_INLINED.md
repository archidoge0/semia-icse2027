---
name: claw-portfolio
description: Track stock and crypto portfolios with CLI - real-time prices, P&L, dividend tracking, multiple portfolios
homepage: https://github.com/rsoutar/claw-portfolio
metadata:
  clawdbot:
    emoji: "💰"
    requires:
      env: []
      files:
        - portfolio.ts
---

# Portfolio Tracker

A CLI tool for tracking stock and crypto portfolios with real-time prices, P&L, and dividend tracking.

## When to Use This Skill

Use this skill when you need to:
- Track stock and crypto holdings locally
- Get real-time prices and P&L
- Track dividend yields, Yield on Cost, and projected income
- View upcoming ex-dividend dates
- Manage multiple portfolios
- Export portfolio data to CSV

## Tools

This skill provides the following capabilities:

### 1. List Holdings
Show all holdings with current values and P&L.

**Command:**
```
npx tsx portfolio.ts list
```

### 2. Add Holding
Add a new stock or crypto holding.

**Command:**
```
npx tsx portfolio.ts add <symbol> <quantity> <price> <name> [type]
```

**Examples:**
```
npx tsx portfolio.ts add AAPL 10 150 "Apple Inc." stock
npx tsx portfolio.ts add BTC 0.5 45000 Bitcoin crypto
```

### 3. Sell Holding
Sell shares using FIFO (First-In-First-Out) cost basis method.

**Command:**
```
npx tsx portfolio.ts sell <symbol> <quantity> <price> [date]
```

**Examples:**
```
npx tsx portfolio.ts sell AAPL 5 180 2025-06-01
npx tsx portfolio.ts sell BTC 0.25 50000
```

### 4. Transaction History
View sell history for all holdings or a specific symbol.

**Command:**
```
npx tsx portfolio.ts history [symbol]
```

**Examples:**
```
npx tsx portfolio.ts history
npx tsx portfolio.ts history AAPL
```

### 5. P&L Summary
Show both realized and unrealized profit/loss.

**Command:**
```
npx tsx portfolio.ts pnl
```

### 6. Dividend Tracking
View detailed dividend information for stock holdings including yield, Yield on Cost (YOC), and projected annual income.

**Command:**
```
npx tsx portfolio.ts dividends
```

### 7. Dividend Summary
Show portfolio-level dividend summary: total projected income, weighted average yield, and Yield on Cost.

**Command:**
```
npx tsx portfolio.ts dividend-summary
```

**Output includes:**
- Total projected annual income
- Monthly/quarterly income estimates
- Weighted average yield across all holdings
- Portfolio Yield on Cost
- Count of dividend-paying stocks

### 8. Dividend Calendar
View upcoming ex-dividend dates for your holdings.

**Command:**
```
npx tsx portfolio.ts calendar [days]
```

**Examples:**
```
npx tsx portfolio.ts calendar       # Next 30 days
npx tsx portfolio.ts calendar 60    # Next 60 days
```

### 9. List with Dividends
The `list` command automatically fetches dividend data. Use `--no-dividends` flag to skip.

**Commands:**
```
npx tsx portfolio.ts list           # With dividend info
npx tsx portfolio.ts list --no-dividends  # Skip dividends
```

### 10. Remove Holding
Remove a holding by symbol.

**Command:**
```
npx tsx portfolio.ts remove <symbol>
```

### 11. Portfolio Value
Show total portfolio value and P&L.

**Command:**
```
npx tsx portfolio.ts value
```

### 12. Manage Portfolios
List, switch, or create portfolios.

**Commands:**
```
npx tsx portfolio.ts portfolios
npx tsx portfolio.ts switch "Portfolio Name"
npx tsx portfolio.ts create "New Portfolio"
```

**Tip:** After running `npm link`, you can use the shorter `portfolio` command instead of `npx tsx portfolio.ts`.

## Installation

First, install the required dependencies:

```bash
npm install
```

This will install all necessary packages including TypeScript runtime (tsx), Next.js, React, and other dependencies listed in package.json.

**Optional:** Link the CLI globally for easier access:
```bash
npm link
```

After linking, you can use `portfolio <command>` instead of `npx tsx portfolio.ts <command>`.

## NPM Scripts

```bash
npm run dev        # Start web UI (optional)
npm run build      # Build for production
```

## Web UI (Optional)

You can also run an optional web interface with full dividend tracking support:

```bash
npm run dev
```

Then open http://localhost:3000

**Web UI Features:**
- Real-time portfolio value and P&L tracking
- Dividend summary cards (annual income, weighted yield, YOC, upcoming dates)
- Detailed dividend breakdown table per stock
- Visual calendar of upcoming ex-dividend dates
- Interactive pie chart for portfolio allocation

## Data Storage

Portfolio data is stored locally in `data/portfolio.json`. The data file is created automatically on first run with an empty portfolio.

## Features

- Real-time stock prices via Yahoo Finance API
- Real-time crypto prices via CoinGecko API
- Multiple portfolio support
- P&L tracking per holding
- Dividend tracking (yield, YOC, projected income, ex-dates)
- CLI and optional web interface

## [Additional Markdown]

### README.md

# Portfolio Tracker

A CLI tool for tracking stock and crypto portfolios with real-time prices, P&L, and multiple portfolios.

## Quick Start

```bash
# Install dependencies
npm install

# Link for global CLI use (optional)
npm link
```

## CLI Commands

```bash
# List holdings with live prices
portfolio list

# Add a stock
portfolio add AAPL 10 150 "Apple Inc." stock

# Add crypto
portfolio add BTC 0.5 45000 Bitcoin crypto

# Remove a holding
portfolio remove AAPL

# Sell shares (FIFO cost basis)
portfolio sell AAPL 5 180

# Show transaction history
portfolio history

# Show P&L (realized + unrealized)
portfolio pnl

# Show total value
portfolio value

# Show dividend details
portfolio dividends

# Show dividend summary
portfolio dividend-summary

# Show upcoming ex-dividend dates (default 30 days)
portfolio calendar
portfolio calendar 60

# List all portfolios
portfolio portfolios

# Switch portfolio
portfolio switch "Crypto"

# Create new portfolio
portfolio create "My Portfolio"
```

## Web UI (Optional)

Run the optional web interface:

```bash
npm run dev
```

Then open http://localhost:3000

## Data Location

Portfolio data: `data/portfolio.json`

## Features

- **Real-time prices** - Stocks via Yahoo Finance, crypto via CoinGecko
- **Multiple portfolios** - Create, switch, delete portfolios
- **P&L tracking** - Per-asset profit/loss with percentages
- **Dividend tracking** - Yield on Cost, projected income, ex-dividend dates
- **CLI-first** - Designed for OpenClaw integration
- **Web UI** - Optional browser interface

## Tech Stack

- TypeScript CLI (runtime via `tsx`)
- Zod validation
- Node.js (ESM)
- Yahoo Finance API
- CoinGecko API
- Next.js 16 (optional web UI)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "rsoutar",
  "slug": "claw-portfolio",
  "displayName": "Claw Portfolio",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1771415005106,
    "commit": "https://github.com/openclaw/skills/commit/fa41698fa557e1802ae583a498dc6b8b2a9b2bf3"
  },
  "history": []
}
```

### eslint.config.mjs

```
import { defineConfig, globalIgnores } from "eslint/config";
import nextVitals from "eslint-config-next/core-web-vitals";
import nextTs from "eslint-config-next/typescript";

const eslintConfig = defineConfig([
  ...nextVitals,
  ...nextTs,
  // Override default ignores of eslint-config-next.
  globalIgnores([
    // Default ignores of eslint-config-next:
    ".next/**",
    "out/**",
    "build/**",
    "next-env.d.ts",
  ]),
  {
    rules: {
      "react-hooks/rules-of-hooks": "error",
      "react-hooks/exhaustive-deps": "warn",
    },
  },
]);

export default eslintConfig;
```

### next.config.ts

```typescript
import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  /* config options here */
};

export default nextConfig;
```

### package.json

```json
{
  "name": "claw-portfolio",
  "version": "0.1.0",
  "description": "Track stock and crypto portfolios with CLI and web UI",
  "private": true,
  "type": "module",
  "bin": {
    "portfolio": "./portfolio.ts"
  },
  "scripts": {
    "dev": "next dev",
    "build": "next build",
    "start": "next start",
    "lint": "eslint"
  },
  "dependencies": {
    "lucide-react": "^0.574.0",
    "next": "16.1.6",
    "react": "19.2.3",
    "react-dom": "19.2.3",
    "recharts": "^3.7.0",
    "tsx": "^4.21.0",
    "yfinance": "^0.0.6",
    "zod": "^4.3.6"
  },
  "devDependencies": {
    "@tailwindcss/postcss": "^4",
    "@types/node": "^20",
    "@types/react": "^19",
    "@types/react-dom": "^19",
    "eslint": "^9",
    "eslint-config-next": "16.1.6",
    "tailwindcss": "^4",
    "typescript": "^5"
  }
}
```

### portfolio.ts

```typescript
#!/usr/bin/env node

import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { z } from 'zod';
import { fetchDividendData, calculateDividendMetrics, getPortfolioDividendSummary, filterUpcomingDividends } from './src/lib/dividends.ts';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);

const DATA_DIR = path.join(__dirname, 'data');
const PORTFOLIO_FILE = path.join(DATA_DIR, 'portfolio.json');

const isoDateSchema = z.string().regex(/^\d{4}-\d{2}-\d{2}$/);
const assetTypeSchema = z.enum(['stock', 'crypto']);

const soldLotSchema = z.object({
  holdingId: z.string().min(1),
  quantity: z.number().positive(),
  costBasis: z.number(),
  realizedPL: z.number(),
});

const sellRecordSchema = z.object({
  id: z.string().min(1),
  symbol: z.string().min(1),
  quantity: z.number().positive(),
  sellPrice: z.number().positive(),
  sellDate: isoDateSchema,
  lotsSold: z.array(soldLotSchema),
  totalRealizedPL: z.number(),
});

const holdingSchema = z.object({
  id: z.string().min(1),
  symbol: z.string().min(1),
  name: z.string().min(1),
  type: assetTypeSchema,
  quantity: z.number().positive(),
  purchasePrice: z.number().positive(),
  purchaseDate: isoDateSchema,
});

const portfolioSchema = z.object({
  id: z.string().min(1),
  name: z.string().min(1),
  holdings: z.array(holdingSchema),
  sellHistory: z.array(sellRecordSchema).default([]),
  createdAt: z.string().min(1),
  lastUpdated: z.string().min(1),
});

const stateSchema = z.object({
  portfolios: z.array(portfolioSchema).min(1),
  activePortfolioId: z.string().nullable().default(null),
});

type AssetType = z.infer<typeof assetTypeSchema>;
type Holding = z.infer<typeof holdingSchema>;
type SoldLot = z.infer<typeof soldLotSchema>;
type SellRecord = z.infer<typeof sellRecordSchema>;
type Portfolio = z.infer<typeof portfolioSchema>;
type PortfolioState = z.infer<typeof stateSchema>;

type PriceResult = {
  price: number;
  change: number;
};

type DividendData = {
  trailingYield: number;
  forwardYield: number;
  annualDividendRate: number;
  exDividendDate: string | null;
  currency: string;
  lastUpdated: string;
};

type HoldingWithDividends = Holding & {
  dividendData?: DividendData;
  yoc?: number;
  projectedIncome?: number;
};

type DividendSummary = {
  totalProjectedIncome: number;
  weightedAvgYield: number;
  totalYOC: number;
  upcomingExDates: Array<{
    symbol: string;
    name: string;
    date: string;
    daysUntil: number;
  }>;
};

const symbolArgSchema = z.string().trim().min(1).transform((value) => value.toUpperCase());
const positiveNumberArgSchema = z.coerce.number().refine(
  (value) => Number.isFinite(value) && value > 0,
  'Value must be a positive number',
);
const nonEmptyArgSchema = z.string().trim().min(1);
const assetTypeArgSchema = z.preprocess(
  (value) => (typeof value === 'string' ? value.trim().toLowerCase() : value),
  assetTypeSchema,
);

function ensureDataDir(): void {
  if (!fs.existsSync(DATA_DIR)) {
    fs.mkdirSync(DATA_DIR, { recursive: true });
  }
}

function todayIsoDate(): string {
  return new Date().toISOString().split('T')[0];
}

function createDefaultPortfolio(name = 'Main Portfolio'): Portfolio {
  return {
    id: crypto.randomUUID(),
    name,
    holdings: [],
    sellHistory: [],
    createdAt: new Date().toISOString(),
    lastUpdated: new Date().toISOString(),
  };
}

function createDefaultState(): PortfolioState {
  const defaultPortfolio = createDefaultPortfolio();
  return {
    portfolios: [defaultPortfolio],
    activePortfolioId: defaultPortfolio.id,
  };
}

function saveState(state: PortfolioState): void {
  ensureDataDir();
  const validatedState = stateSchema.parse(state);
  fs.writeFileSync(PORTFOLIO_FILE, JSON.stringify(validatedState, null, 2));
}

function loadState(): PortfolioState {
  ensureDataDir();

  if (!fs.existsSync(PORTFOLIO_FILE)) {
    const initialState = createDefaultState();
    saveState(initialState);
    return initialState;
  }

  try {
    const content = fs.readFileSync(PORTFOLIO_FILE, 'utf-8');
    const parsedJson = JSON.parse(content) as unknown;
    const parsedState = stateSchema.parse(parsedJson);

    if (!parsedState.activePortfolioId || !parsedState.portfolios.some((p) => p.id === parsedState.activePortfolioId)) {
      parsedState.activePortfolioId = parsedState.portfolios[0].id;
      saveState(parsedState);
    }

    return parsedState;
  } catch (error) {
    const backupPath = `${PORTFOLIO_FILE}.invalid.${Date.now()}.bak`;
    try {
      fs.copyFileSync(PORTFOLIO_FILE, backupPath);
    } catch {
      // Best effort backup only.
    }

    const fallbackState = createDefaultState();
    saveState(fallbackState);

    const message = error instanceof Error ? error.message : 'Unknown validation error';
    console.error(`Portfolio data was invalid and has been reset. Backup: ${backupPath}`);
    console.error(`Validation error: ${message}`);
    return fallbackState;
  }
}

function getActivePortfolio(state: PortfolioState): Portfolio {
  return state.portfolios.find((portfolio) => portfolio.id === state.activePortfolioId) ?? state.portfolios[0];
}

function parseOrExit<T>(schema: z.ZodType<T>, value: unknown, usage: string[]): T {
  const parsed = schema.safeParse(value);
  if (parsed.success) {
    return parsed.data;
  }

  const message = parsed.error.issues[0]?.message ?? 'Invalid arguments';
  console.error(`Error: ${message}`);
  for (const line of usage) {
    console.error(line);
  }
  process.exit(1);
}

async function fetchPrice(symbol: string, type: AssetType): Promise<PriceResult | null> {
  try {
    if (type === 'crypto') {
      const coinId = symbol.toLowerCase().replace('-usdt', '').replace('-usd', '');
      const response = await fetch(
        `https://api.coingecko.com/api/v3/simple/price?ids=${encodeURIComponent(coinId)}&vs_currencies=usd&include_24hr_change=true`,
      );

      if (!response.ok) {
        return null;
      }

      const data = (await response.json()) as Record<string, { usd?: number; usd_24h_change?: number }>;
      const coinData = data[coinId];
      if (coinData && typeof coinData.usd === 'number') {
        return {
          price: coinData.usd,
          change: coinData.usd_24h_change ?? 0,
        };
      }
      return null;
    }

    const response = await fetch(
      `https://query1.finance.yahoo.com/v8/finance/chart/${encodeURIComponent(symbol)}?interval=1d&range=1d`,
    );
    if (!response.ok) {
      return null;
    }

    const data = (await response.json()) as {
      chart?: {
        result?: Array<{
          meta?: {
            regularMarketPrice?: number;
            chartPreviousClose?: number;
            previousClose?: number;
          };
        }>;
      };
    };

    const result = data.chart?.result?.[0];
    const price = result?.meta?.regularMarketPrice;
    if (typeof price !== 'number') {
      return null;
    }

    const previous = result?.meta?.chartPreviousClose ?? result?.meta?.previousClose;
    const change = typeof previous === 'number' && previous !== 0 ? ((price - previous) / previous) * 100 : 0;

    return { price, change };
  } catch (error) {
    const message = error instanceof Error ? error.message : 'Unknown error';
    console.error(`Error fetching ${symbol}: ${message}`);
    return null;
  }
}

function printHelp(): void {
  console.log(`
Portfolio Tracker CLI

Usage: portfolio <command> [options]

Commands:
  list, ls [--no-dividends]   List all holdings with values and dividend info
  add <sym> <qty> <price> <name> [date] [type]
                              Add a holding
  sell <sym> <qty> <price> [date]
                              Sell shares (FIFO)
  history, hist [symbol]      Show transaction history
  pnl                         Show realized + unrealized P/L
  dividends, div              Show detailed dividend information
  dividend-summary, divsum    Show portfolio dividend summary
  calendar, cal [days]        Show upcoming ex-dividend dates (default 30 days)
  remove, rm <symbol>         Remove a holding
  value, val                  Show portfolio total value
  portfolios, pf              List all portfolios
  switch <name>               Switch to another portfolio
  create <name>               Create a new portfolio
  help                        Show this help

Examples:
  portfolio add AAPL 10 150 "Apple Inc." 2025-01-15 stock
  portfolio add BTC 0.5 45000 "Bitcoin" crypto
  portfolio sell AAPL 5 180 2025-06-01
  portfolio history AAPL
  portfolio pnl
  portfolio dividends
  portfolio dividend-summary
  portfolio calendar 60
  portfolio remove AAPL
  portfolio switch "Crypto"
  portfolio create "My Portfolio"
`);
}

function formatSignedCurrency(value: number): string {
  return `${value >= 0 ? '+' : '-'}$${Math.abs(value).toFixed(2)}`;
}

function parseAddArgs(args: string[]): {
  symbol: string;
  quantity: number;
  price: number;
  name: string;
  purchaseDate: string;
  type: AssetType;
} {
  const usage = [
    'Usage: portfolio add <symbol> <quantity> <price> <name> [date] [type]',
    'Example: portfolio add AAPL 10 150 "Apple Inc." 2025-01-15 stock',
    '         portfolio add BTC 0.5 45000 "Bitcoin" crypto',
  ];

  const values = parseOrExit(z.array(z.string()).min(4).max(6), args, usage);
  const [symbolArg, quantityArg, priceArg, nameArg, arg4, arg5] = values;

  const symbol = parseOrExit(symbolArgSchema, symbolArg, usage);
  const quantity = parseOrExit(positiveNumberArgSchema, quantityArg, usage);
  const price = parseOrExit(positiveNumberArgSchema, priceArg, usage);
  const name = parseOrExit(nonEmptyArgSchema, nameArg, usage);

  let purchaseDate = todayIsoDate();
  let type: AssetType = 'stock';

  if (arg4) {
    const maybeDate = isoDateSchema.safeParse(arg4);
    if (maybeDate.success) {
      purchaseDate = maybeDate.data;
      if (arg5) {
        type = parseOrExit(assetTypeArgSchema, arg5, usage);
      }
    } else {
      type = parseOrExit(assetTypeArgSchema, arg4, usage);
    }
  }

  return { symbol, quantity, price, name, purchaseDate, type };
}

function parseSellArgs(args: string[]): {
  symbol: string;
  quantity: number;
  price: number;
  sellDate: string;
} {
  const usage = [
    'Usage: portfolio sell <symbol> <quantity> <price> [date]',
    'Example: portfolio sell AAPL 5 180 2025-06-01',
  ];

  const values = parseOrExit(z.array(z.string()).min(3).max(4), args, usage);
  const [symbolArg, quantityArg, priceArg, dateArg] = values;

  const symbol = parseOrExit(symbolArgSchema, symbolArg, usage);
  const quantity = parseOrExit(positiveNumberArgSchema, quantityArg, usage);
  const price = parseOrExit(positiveNumberArgSchema, priceArg, usage);
  const sellDate = dateArg ? parseOrExit(isoDateSchema, dateArg, usage) : todayIsoDate();

  return { symbol, quantity, price, sellDate };
}

async function run(): Promise<void> {
  const command = process.argv[2] ?? 'help';
  const args = process.argv.slice(3);

  const state = loadState();
  const portfolio = getActivePortfolio(state);

  switch (command) {
    case 'list':
    case 'ls': {
      const skipDividends = args.includes('--no-dividends');
      console.log(`\n${portfolio.name}\n`);
      if (portfolio.holdings.length === 0) {
        console.log('  No holdings yet.\n');
        return;
      }

      if (skipDividends) {
        console.log('  Symbol    Type      Qty     Cost      Value     P&L');
        console.log(`  ${'-'.repeat(60)}`);
      } else {
        console.log('  Symbol    Type      Qty     Cost      Value     P&L        Yield%   YOC%   Income/Yr');
        console.log(`  ${'-'.repeat(85)}`);
      }

      let totalCost = 0;
      let totalValue = 0;
      const holdingsWithDividends: HoldingWithDividends[] = [];
      const currentPrices = new Map<string, number>();

      for (const holding of portfolio.holdings) {
        const priceData = await fetchPrice(holding.symbol, holding.type);
        const livePrice = priceData?.price ?? holding.purchasePrice;
        const value = livePrice * holding.quantity;
        const cost = holding.purchasePrice * holding.quantity;
        const pnl = value - cost;

        totalCost += cost;
        totalValue += value;
        currentPrices.set(holding.symbol, livePrice);

        let holdingWithDividends: HoldingWithDividends = { ...holding };

        if (!skipDividends && holding.type === 'stock') {
          const dividendData = await fetchDividendData(holding.symbol);
          if (dividendData) {
            holdingWithDividends = calculateDividendMetrics(holding, dividendData, livePrice);
          }
        }

        holdingsWithDividends.push(holdingWithDividends);

        const pnlString = pnl >= 0 ? `+$${pnl.toFixed(2)}` : `-$${Math.abs(pnl).toFixed(2)}`;

        if (skipDividends) {
          console.log(
            `  ${holding.symbol.padEnd(8)} ${holding.type.padEnd(8)} ${holding.quantity
              .toString()
              .padEnd(7)} $${cost.toFixed(2).padStart(8)} $${value.toFixed(2).padStart(9)} ${pnlString.padStart(10)}`,
          );
        } else {
          const yieldStr = holdingWithDividends.dividendData
            ? `${holdingWithDividends.dividendData.trailingYield.toFixed(2)}%`
            : 'N/A';
          const yocStr = holdingWithDividends.yoc !== undefined
            ? `${holdingWithDividends.yoc.toFixed(2)}%`
            : 'N/A';
          const incomeStr = holdingWithDividends.projectedIncome !== undefined
            ? `$${holdingWithDividends.projectedIncome.toFixed(2)}`
            : 'N/A';

          console.log(
            `  ${holding.symbol.padEnd(8)} ${holding.type.padEnd(8)} ${holding.quantity
              .toString()
              .padEnd(7)} $${cost.toFixed(2).padStart(8)} $${value.toFixed(2).padStart(9)} ${pnlString.padStart(10)} ${yieldStr.padStart(8)} ${yocStr.padStart(6)} ${incomeStr.padStart(11)}`,
          );
        }
      }

      if (skipDividends) {
        console.log(`  ${'-'.repeat(60)}`);
      } else {
        console.log(`  ${'-'.repeat(85)}`);
      }

      const totalPnl = totalValue - totalCost;
      console.log(`\n  Total Cost:  $${totalCost.toFixed(2)}`);
      console.log(`  Total Value: $${totalValue.toFixed(2)}`);
      console.log(`  Total P&L:   ${totalPnl >= 0 ? '+' : ''}$${totalPnl.toFixed(2)}`);

      if (!skipDividends) {
        const dividendSummary = getPortfolioDividendSummary(holdingsWithDividends, currentPrices);
        console.log(`\n  Dividend Summary:`);
        console.log(`    Total Projected Income: $${dividendSummary.totalProjectedIncome.toFixed(2)}/year`);
        console.log(`    Weighted Avg Yield:     ${dividendSummary.weightedAvgYield.toFixed(2)}%`);
        console.log(`    Portfolio YOC:          ${dividendSummary.totalYOC.toFixed(2)}%`);
      }

      console.log('');
      return;
    }

    case 'add': {
      const parsed = parseAddArgs(args);
      const newHolding: Holding = {
        id: crypto.randomUUID(),
        symbol: parsed.symbol,
        name: parsed.name,
        type: parsed.type,
        quantity: parsed.quantity,
        purchasePrice: parsed.price,
        purchaseDate: parsed.purchaseDate,
      };

      portfolio.holdings.push(newHolding);
      portfolio.lastUpdated = new Date().toISOString();
      saveState(state);

      console.log(`Added ${parsed.quantity} ${parsed.symbol} to ${portfolio.name} (${parsed.purchaseDate})`);
      return;
    }

    case 'remove':
    case 'rm': {
      const usage = ['Usage: portfolio remove <symbol>'];
      const [symbolArg] = parseOrExit(z.array(z.string()).length(1), args, usage);
      const symbol = parseOrExit(symbolArgSchema, symbolArg, usage);

      const index = portfolio.holdings.findIndex((holding) => holding.symbol === symbol);
      if (index === -1) {
        console.error(`${symbol} not found in portfolio`);
        process.exit(1);
      }

      portfolio.holdings.splice(index, 1);
      portfolio.lastUpdated = new Date().toISOString();
      saveState(state);

      console.log(`Removed ${symbol} from ${portfolio.name}`);
      return;
    }

    case 'portfolios':
    case 'pf': {
      parseOrExit(z.array(z.string()).max(0), args, ['Usage: portfolio portfolios']);
      console.log('\nPortfolios:\n');
      for (const item of state.portfolios) {
        const activeSuffix = item.id === state.activePortfolioId ? ' (active)' : '';
        console.log(`  - ${item.name}${activeSuffix} (${item.holdings.length} holdings)`);
      }
      console.log('');
      return;
    }

    case 'switch': {
      const usage = ['Usage: portfolio switch <portfolio-name>'];
      const values = parseOrExit(z.array(z.string()).min(1), args, usage);
      const name = parseOrExit(nonEmptyArgSchema, values.join(' '), usage);

      const nextPortfolio = state.portfolios.find(
        (candidate) => candidate.name.toLowerCase() === name.toLowerCase(),
      );

      if (!nextPortfolio) {
        console.error(`Portfolio "${name}" not found`);
        process.exit(1);
      }

      state.activePortfolioId = nextPortfolio.id;
      saveState(state);

      console.log(`Switched to "${nextPortfolio.name}"`);
      return;
    }

    case 'create': {
      const usage = ['Usage: portfolio create <name>'];
      const values = parseOrExit(z.array(z.string()).min(1), args, usage);
      const name = parseOrExit(nonEmptyArgSchema, values.join(' '), usage);

      const newPortfolio = createDefaultPortfolio(name);
      state.portfolios.push(newPortfolio);
      state.activePortfolioId = newPortfolio.id;
      saveState(state);

      console.log(`Created and switched to "${name}"`);
      return;
    }

    case 'value':
    case 'val': {
      parseOrExit(z.array(z.string()).max(0), args, ['Usage: portfolio value']);
      let totalValue = 0;
      let totalCost = 0;

      for (const holding of portfolio.holdings) {
        const priceData = await fetchPrice(holding.symbol, holding.type);
        const livePrice = priceData?.price ?? holding.purchasePrice;
        totalValue += livePrice * holding.quantity;
        totalCost += holding.purchasePrice * holding.quantity;
      }

      const pnl = totalValue - totalCost;
      const pnlPercent = totalCost === 0 ? 0 : (pnl / totalCost) * 100;

      console.log(`\n${portfolio.name}`);
      console.log(`   Value: $${totalValue.toFixed(2)}`);
      console.log(`   Cost:  $${totalCost.toFixed(2)}`);
      console.log(`   P&L:   ${pnl >= 0 ? '+' : ''}$${pnl.toFixed(2)} (${pnlPercent.toFixed(2)}%)\n`);
      return;
    }

    case 'sell': {
      const parsed = parseSellArgs(args);
      const holdingsToSell = portfolio.holdings
        .filter((holding) => holding.symbol === parsed.symbol)
        .sort((a, b) => new Date(a.purchaseDate).getTime() - new Date(b.purchaseDate).getTime());

      const totalAvailable = holdingsToSell.reduce((sum, holding) => sum + holding.quantity, 0);
      if (parsed.quantity > totalAvailable) {
        console.error(`Not enough ${parsed.symbol} to sell. Available: ${totalAvailable}`);
        process.exit(1);
      }

      const lotsSold: SoldLot[] = [];
      let remainingToSell = parsed.quantity;
      let totalRealizedPL = 0;

      for (const holding of holdingsToSell) {
        if (remainingToSell <= 0) {
          break;
        }

        const quantityFromLot = Math.min(holding.quantity, remainingToSell);
        const costBasis = quantityFromLot * holding.purchasePrice;
        const proceeds = quantityFromLot * parsed.price;
        const realizedPL = proceeds - costBasis;

        totalRealizedPL += realizedPL;
        lotsSold.push({
          holdingId: holding.id,
          quantity: quantityFromLot,
          costBasis,
          realizedPL,
        });

        holding.quantity -= quantityFromLot;
        remainingToSell -= quantityFromLot;

        if (holding.quantity <= 0) {
          const index = portfolio.holdings.findIndex((candidate) => candidate.id === holding.id);
          if (index !== -1) {
            portfolio.holdings.splice(index, 1);
          }
        }
      }

      const sellRecord: SellRecord = {
        id: crypto.randomUUID(),
        symbol: parsed.symbol,
        quantity: parsed.quantity,
        sellPrice: parsed.price,
        sellDate: parsed.sellDate,
        lotsSold,
        totalRealizedPL,
      };

      portfolio.sellHistory.push(sellRecord);
      portfolio.lastUpdated = new Date().toISOString();
      saveState(state);

      console.log(`Sold ${parsed.quantity} ${parsed.symbol} @ $${parsed.price} (${parsed.sellDate})`);
      console.log(`   Realized P/L: ${formatSignedCurrency(totalRealizedPL)}`);
      return;
    }

    case 'history':
    case 'hist': {
      const usage = ['Usage: portfolio history [symbol]'];
      const values = parseOrExit(z.array(z.string()).max(1), args, usage);
      const filterSymbol = values[0] ? parseOrExit(symbolArgSchema, values[0], usage) : null;

      const records = filterSymbol
        ? portfolio.sellHistory.filter((record) => record.symbol === filterSymbol)
        : portfolio.sellHistory;

      console.log(`\nTransaction History${filterSymbol ? ` (${filterSymbol})` : ''}\n`);
      if (records.length === 0) {
        console.log('  No transactions yet.\n');
        return;
      }

      console.log('  Date       Symbol    Qty     Price    P/L');
      console.log(`  ${'-'.repeat(50)}`);

      let totalRealized = 0;
      for (const record of records) {
        totalRealized += record.totalRealizedPL;
        const pnlString = record.totalRealizedPL >= 0
          ? `+$${record.totalRealizedPL.toFixed(2)}`
          : `-$${Math.abs(record.totalRealizedPL).toFixed(2)}`;

        console.log(
          `  ${record.sellDate}  ${record.symbol.padEnd(8)} ${record.quantity
            .toString()
            .padEnd(7)} $${record.sellPrice.toFixed(2).padStart(7)} ${pnlString.padStart(10)}`,
        );
      }

      console.log(`  ${'-'.repeat(50)}`);
      console.log(`\n  Total Realized P/L: ${formatSignedCurrency(totalRealized)}\n`);
      return;
    }

    case 'pnl': {
      parseOrExit(z.array(z.string()).max(0), args, ['Usage: portfolio pnl']);
      let unrealizedValue = 0;
      let unrealizedCost = 0;

      for (const holding of portfolio.holdings) {
        const priceData = await fetchPrice(holding.symbol, holding.type);
        const livePrice = priceData?.price ?? holding.purchasePrice;
        unrealizedValue += livePrice * holding.quantity;
        unrealizedCost += holding.purchasePrice * holding.quantity;
      }

      const unrealizedPL = unrealizedValue - unrealizedCost;
      const realizedPL = portfolio.sellHistory.reduce((sum, record) => sum + record.totalRealizedPL, 0);
      const totalPL = unrealizedPL + realizedPL;

      console.log(`\nP/L Summary - ${portfolio.name}\n`);
      console.log(`  Unrealized P/L: ${formatSignedCurrency(unrealizedPL)}`);
      console.log(`  Realized P/L:   ${formatSignedCurrency(realizedPL)}`);
      console.log(`  ${'-'.repeat(30)}`);
      console.log(`  Total P/L:      ${formatSignedCurrency(totalPL)}\n`);
      return;
    }

    case 'dividends':
    case 'div': {
      parseOrExit(z.array(z.string()).max(0), args, ['Usage: portfolio dividends']);
      console.log(`\nDividend Details - ${portfolio.name}\n`);

      if (portfolio.holdings.length === 0) {
        console.log('  No holdings yet.\n');
        return;
      }

      const stockHoldings = portfolio.holdings.filter(h => h.type === 'stock');
      if (stockHoldings.length === 0) {
        console.log('  No stock holdings.\n');
        return;
      }

      console.log('  Symbol    Name                    Yield%   Fwd%   YOC%    Income/Yr   Ex-Date');
      console.log(`  ${'-'.repeat(80)}`);

      const holdingsWithDividends: HoldingWithDividends[] = [];
      const currentPrices = new Map<string, number>();

      for (const holding of stockHoldings) {
        const priceData = await fetchPrice(holding.symbol, holding.type);
        const livePrice = priceData?.price ?? holding.purchasePrice;
        currentPrices.set(holding.symbol, livePrice);

        const dividendData = await fetchDividendData(holding.symbol);
        const holdingWithDividends = dividendData
          ? calculateDividendMetrics(holding, dividendData, livePrice)
          : { ...holding };

        holdingsWithDividends.push(holdingWithDividends);

        const name = holding.name.length > 20 ? holding.name.substring(0, 17) + '...' : holding.name;
        const yieldStr = holdingWithDividends.dividendData
          ? `${holdingWithDividends.dividendData.trailingYield.toFixed(2)}%`
          : 'N/A';
        const fwdStr = holdingWithDividends.dividendData
          ? `${holdingWithDividends.dividendData.forwardYield.toFixed(2)}%`
          : 'N/A';
        const yocStr = holdingWithDividends.yoc !== undefined
          ? `${holdingWithDividends.yoc.toFixed(2)}%`
          : 'N/A';
        const incomeStr = holdingWithDividends.projectedIncome !== undefined
          ? `$${holdingWithDividends.projectedIncome.toFixed(2)}`
          : 'N/A';
        const exDateStr = holdingWithDividends.dividendData?.exDividendDate
          ? holdingWithDividends.dividendData.exDividendDate
          : 'N/A';

        console.log(
          `  ${holding.symbol.padEnd(8)} ${name.padEnd(22)} ${yieldStr.padStart(6)} ${fwdStr.padStart(6)} ${yocStr.padStart(6)} ${incomeStr.padStart(11)}  ${exDateStr}`,
        );
      }

      console.log(`  ${'-'.repeat(80)}`);

      const dividendSummary = getPortfolioDividendSummary(holdingsWithDividends, currentPrices);
      console.log(`\n  Portfolio Totals:`);
      console.log(`    Total Projected Income: $${dividendSummary.totalProjectedIncome.toFixed(2)}/year`);
      console.log(`    Monthly Estimate:       $${(dividendSummary.totalProjectedIncome / 12).toFixed(2)}`);
      console.log(`    Weighted Avg Yield:     ${dividendSummary.weightedAvgYield.toFixed(2)}%`);
      console.log(`    Portfolio YOC:          ${dividendSummary.totalYOC.toFixed(2)}%\n`);
      return;
    }

    case 'dividend-summary':
    case 'divsum': {
      parseOrExit(z.array(z.string()).max(0), args, ['Usage: portfolio dividend-summary']);
      console.log(`\nDividend Summary - ${portfolio.name}\n`);

      if (portfolio.holdings.length === 0) {
        console.log('  No holdings yet.\n');
        return;
      }

      const stockHoldings = portfolio.holdings.filter(h => h.type === 'stock');
      if (stockHoldings.length === 0) {
        console.log('  No stock holdings.\n');
        return;
      }

      const holdingsWithDividends: HoldingWithDividends[] = [];
      const currentPrices = new Map<string, number>();

      for (const holding of stockHoldings) {
        const priceData = await fetchPrice(holding.symbol, holding.type);
        const livePrice = priceData?.price ?? holding.purchasePrice;
        currentPrices.set(holding.symbol, livePrice);

        const dividendData = await fetchDividendData(holding.symbol);
        const holdingWithDividends = dividendData
          ? calculateDividendMetrics(holding, dividendData, livePrice)
          : { ...holding };

        holdingsWithDividends.push(holdingWithDividends);
      }

      const dividendSummary = getPortfolioDividendSummary(holdingsWithDividends, currentPrices);

      console.log('  Portfolio Dividend Metrics\n');
      console.log(`    Total Projected Income:   $${dividendSummary.totalProjectedIncome.toFixed(2)}/year`);
      console.log(`    Monthly Estimate:         $${(dividendSummary.totalProjectedIncome / 12).toFixed(2)}`);
      console.log(`    Quarterly Estimate:       $${(dividendSummary.totalProjectedIncome / 4).toFixed(2)}`);
      console.log(`    Weighted Average Yield:   ${dividendSummary.weightedAvgYield.toFixed(2)}%`);
      console.log(`    Portfolio Yield on Cost:  ${dividendSummary.totalYOC.toFixed(2)}%`);
      console.log(`    Dividend-Paying Stocks:   ${holdingsWithDividends.filter(h => h.dividendData && h.dividendData.trailingYield > 0).length}/${stockHoldings.length}\n`);
      return;
    }

    case 'calendar':
    case 'cal': {
      const daysArg = args[0] ? parseInt(args[0]) : 30;
      const maxDays = isNaN(daysArg) || daysArg <= 0 ? 30 : daysArg;

      console.log(`\nDividend Calendar - Next ${maxDays} Days - ${portfolio.name}\n`);

      if (portfolio.holdings.length === 0) {
        console.log('  No holdings yet.\n');
        return;
      }

      const stockHoldings = portfolio.holdings.filter(h => h.type === 'stock');
      if (stockHoldings.length === 0) {
        console.log('  No stock holdings.\n');
        return;
      }

      const holdingsWithDividends: HoldingWithDividends[] = [];
      const currentPrices = new Map<string, number>();

      for (const holding of stockHoldings) {
        const priceData = await fetchPrice(holding.symbol, holding.type);
        const livePrice = priceData?.price ?? holding.purchasePrice;
        currentPrices.set(holding.symbol, livePrice);

        const dividendData = await fetchDividendData(holding.symbol);
        const holdingWithDividends = dividendData
          ? calculateDividendMetrics(holding, dividendData, livePrice)
          : { ...holding };

        holdingsWithDividends.push(holdingWithDividends);
      }

      const dividendSummary = getPortfolioDividendSummary(holdingsWithDividends, currentPrices);
      const upcoming = filterUpcomingDividends(dividendSummary, maxDays);

      if (upcoming.length === 0) {
        console.log('  No upcoming ex-dividend dates in the specified period.\n');
        return;
      }

      console.log('  Date       Symbol    Name                    Days Until');
      console.log(`  ${'-'.repeat(60)}`);

      for (const item of upcoming) {
        const name = item.name.length > 20 ? item.name.substring(0, 17) + '...' : item.name;
        const daysLabel = item.daysUntil === 0 ? 'TODAY' : item.daysUntil === 1 ? 'tomorrow' : `${item.daysUntil} days`;
        console.log(`  ${item.date}  ${item.symbol.padEnd(8)} ${name.padEnd(22)} ${daysLabel}`);
      }

      console.log(`  ${'-'.repeat(60)}\n`);
      return;
    }

    case 'help':
    default:
      printHelp();
      return;
  }
}

run().catch((error) => {
  const message = error instanceof Error ? error.message : String(error);
  console.error(`Unexpected error: ${message}`);
  process.exit(1);
});
```

### postcss.config.mjs

```
const config = {
  plugins: {
    "@tailwindcss/postcss": {},
  },
};

export default config;
```

### src/app/api/dividends/route.ts

```typescript
import { NextResponse } from 'next/server';
import { getActivePortfolio } from '@/lib/storage';
import { fetchDividendData, calculateDividendMetrics, getPortfolioDividendSummary, filterUpcomingDividends } from '@/lib/dividends';
import { fetchPrice } from '@/lib/prices';

export async function GET(request: Request) {
  try {
    const { searchParams } = new URL(request.url);
    const daysParam = searchParams.get('days');
    const maxDays = daysParam ? parseInt(daysParam) : 30;

    const portfolio = getActivePortfolio();
    const stockHoldings = portfolio.holdings.filter(h => h.type === 'stock');

    if (stockHoldings.length === 0) {
      return NextResponse.json({
        holdings: [],
        summary: {
          totalProjectedIncome: 0,
          weightedAvgYield: 0,
          totalYOC: 0,
          upcomingExDates: [],
        },
      });
    }

    const holdingsWithDividends = [];
    const currentPrices = new Map<string, number>();

    for (const holding of stockHoldings) {
      const priceData = await fetchPrice(holding.symbol, holding.type);
      const livePrice = priceData?.price ?? holding.purchasePrice;
      currentPrices.set(holding.symbol, livePrice);

      const dividendData = await fetchDividendData(holding.symbol);
      const holdingWithDividends = dividendData
        ? calculateDividendMetrics(holding, dividendData, livePrice)
        : { ...holding };

      holdingsWithDividends.push(holdingWithDividends);
    }

    const summary = getPortfolioDividendSummary(holdingsWithDividends, currentPrices);
    const upcomingDates = filterUpcomingDividends(summary, maxDays);

    return NextResponse.json({
      holdings: holdingsWithDividends,
      summary: {
        ...summary,
        upcomingExDates: upcomingDates,
      },
    });
  } catch (error) {
    console.error('Error fetching dividend data:', error);
    return NextResponse.json(
      { error: 'Failed to fetch dividend data' },
      { status: 500 }
    );
  }
}
```

### src/app/api/export/route.ts

```typescript
import { NextResponse } from 'next/server';
import { exportToCsv } from '@/lib/storage';

export async function GET() {
  try {
    const csv = exportToCsv();
    return new NextResponse(csv, {
      headers: {
        'Content-Type': 'text/csv',
        'Content-Disposition': 'attachment; filename="portfolio.csv"',
      },
    });
  } catch (error) {
    return NextResponse.json({ error: 'Failed to export CSV' }, { status: 500 });
  }
}
```

### src/app/api/portfolio/route.ts

```typescript
import { NextResponse } from 'next/server';
import { 
  getActivePortfolio, 
  createPortfolio, 
  deletePortfolio, 
  setActivePortfolio, 
  loadPortfolio,
  addHolding, 
  updateHolding, 
  removeHolding,
  exportToCsv,
  getSellHistory,
  addSellRecord
} from '@/lib/storage';
import { Holding, Portfolio, SellRecord } from '@/lib/types';

export async function GET() {
  const portfolio = getActivePortfolio();
  const state = loadPortfolio();
  
  const sellHistory = getSellHistory();
  const realizedPL = sellHistory.reduce((sum, s) => sum + s.totalRealizedPL, 0);
  
  return NextResponse.json({
    portfolio,
    portfolios: state.portfolios,
    activePortfolioId: state.activePortfolioId,
    realizedPL,
    sellHistory,
  });
}

export async function POST(request: Request) {
  try {
    const body = await request.json();
    
    if (body.action === 'createPortfolio') {
      const portfolio = createPortfolio(body.name);
      return NextResponse.json(portfolio, { status: 201 });
    }
    
    if (body.action === 'setActive') {
      const portfolio = setActivePortfolio(body.id);
      if (!portfolio) {
        return NextResponse.json({ error: 'Portfolio not found' }, { status: 404 });
      }
      return NextResponse.json(portfolio);
    }
    
    if (body.action === 'deletePortfolio') {
      const success = deletePortfolio(body.id);
      if (!success) {
        return NextResponse.json({ error: 'Cannot delete last portfolio' }, { status: 400 });
      }
      return NextResponse.json({ success: true });
    }
    
    if (body.action === 'sell') {
      const portfolio = getActivePortfolio();
      const symbol = body.symbol.toUpperCase();
      const sellQty = parseFloat(body.quantity);
      const sellPrice = parseFloat(body.sellPrice);
      const sellDate = body.sellDate || new Date().toISOString().split('T')[0];
      
      const holdingsToSell = portfolio.holdings
        .filter(h => h.symbol === symbol)
        .sort((a, b) => new Date(a.purchaseDate).getTime() - new Date(b.purchaseDate).getTime());
      
      const totalAvailable = holdingsToSell.reduce((sum, h) => sum + h.quantity, 0);
      if (sellQty > totalAvailable) {
        return NextResponse.json({ error: `Not enough ${symbol} to sell. Available: ${totalAvailable}` }, { status: 400 });
      }
      
      const lotsSold = [];
      let remainingToSell = sellQty;
      let totalRealizedPL = 0;
      const state = loadPortfolio();
      const activePortfolio = state.portfolios.find(p => p.id === state.activePortfolioId);
      
      if (!activePortfolio) {
        return NextResponse.json({ error: 'Active portfolio not found' }, { status: 500 });
      }
      
      for (const holding of holdingsToSell) {
        if (remainingToSell <= 0) break;
        const qtyFromThisLot = Math.min(holding.quantity, remainingToSell);
        const costBasis = qtyFromThisLot * holding.purchasePrice;
        const proceeds = qtyFromThisLot * sellPrice;
        const realizedPL = proceeds - costBasis;
        totalRealizedPL += realizedPL;
        
        lotsSold.push({
          holdingId: holding.id,
          quantity: qtyFromThisLot,
          costBasis,
          realizedPL,
        });
        
        holding.quantity -= qtyFromThisLot;
        remainingToSell -= qtyFromThisLot;
        
        if (holding.quantity <= 0) {
          const idx = activePortfolio.holdings.findIndex(h => h.id === holding.id);
          if (idx !== -1) activePortfolio.holdings.splice(idx, 1);
        }
      }
      
      const sellRecord: Omit<SellRecord, 'id'> = {
        symbol,
        quantity: sellQty,
        sellPrice,
        sellDate,
        lotsSold,
        totalRealizedPL,
      };
      
      const savedRecord = addSellRecord(sellRecord);
      return NextResponse.json(savedRecord, { status: 201 });
    }
    
    const holding = addHolding({
      symbol: body.symbol,
      name: body.name,
      type: body.type,
      quantity: body.quantity,
      purchasePrice: body.purchasePrice,
      purchaseDate: body.purchaseDate || new Date().toISOString().split('T')[0],
    });
    return NextResponse.json(holding, { status: 201 });
  } catch (error) {
    return NextResponse.json({ error: 'Failed to process request' }, { status: 500 });
  }
}

export async function PUT(request: Request) {
  try {
    const { id, updates } = await request.json();
    const holding = updateHolding(id, updates);
    if (!holding) {
      return NextResponse.json({ error: 'Holding not found' }, { status: 404 });
    }
    return NextResponse.json(holding);
  } catch (error) {
    return NextResponse.json({ error: 'Failed to update holding' }, { status: 500 });
  }
}

export async function DELETE(request: Request) {
  try {
    const { id } = await request.json();
    const success = removeHolding(id);
    if (!success) {
      return NextResponse.json({ error: 'Holding not found' }, { status: 404 });
    }
    return NextResponse.json({ success: true });
  } catch (error) {
    return NextResponse.json({ error: 'Failed to remove holding' }, { status: 500 });
  }
}
```

### src/app/api/prices/route.ts

```typescript
import { NextResponse } from 'next/server';
import { PriceData } from '@/lib/types';

const COINGECKO_API = 'https://api.coingecko.com/api/v3';

async function fetchStockPrice(symbol: string): Promise<PriceData | null> {
  try {
    const response = await fetch(
      `https://query1.finance.yahoo.com/v8/finance/chart/${symbol}?interval=1d&range=1d`
    );
    
    if (!response.ok) return null;
    
    const data = await response.json();
    const result = data.chart?.result?.[0];
    
    if (!result) return null;
    
    const meta = result.meta;
    const price = meta.regularMarketPrice || meta.previousClose;
    const previousClose = meta.chartPreviousClose || meta.previousClose;
    
    if (!price) return null;
    
    const change = price - (previousClose || price);
    const changePercent = previousClose ? (change / previousClose) * 100 : 0;
    
    return {
      symbol,
      price,
      change,
      changePercent,
      lastUpdated: new Date().toISOString(),
    };
  } catch (error) {
    console.error(`Error fetching stock price for ${symbol}:`, error);
    return null;
  }
}

async function fetchCryptoPrice(symbol: string): Promise<PriceData | null> {
  try {
    const coinId = symbol.toLowerCase().replace('-usdt', '').replace('-usd', '');
    
    const response = await fetch(
      `${COINGECKO_API}/simple/price?ids=${coinId}&vs_currencies=usd&include_24hr_change=true`
    );
    
    if (!response.ok) return null;
    
    const data = await response.json();
    const coinData = data[coinId];
    
    if (!coinData) return null;
    
    const price = coinData.usd;
    const changePercent = coinData.usd_24h_change || 0;
    const change = price * (changePercent / 100);
    
    return {
      symbol,
      price,
      change,
      changePercent,
      lastUpdated: new Date().toISOString(),
    };
  } catch (error) {
    console.error(`Error fetching crypto price for ${symbol}:`, error);
    return null;
  }
}

export async function POST(request: Request) {
  try {
    const { symbols, types } = await request.json();
    
    const results: Record<string, PriceData> = {};
    
    for (let i = 0; i < symbols.length; i++) {
      const symbol = symbols[i];
      const type = types[i];
      
      const priceData = type === 'crypto' 
        ? await fetchCryptoPrice(symbol)
        : await fetchStockPrice(symbol);
      
      if (priceData) {
        results[symbol] = priceData;
      }
    }
    
    return NextResponse.json(results);
  } catch (error) {
    console.error('Error fetching prices:', error);
    return NextResponse.json({ error: 'Failed to fetch prices' }, { status: 500 });
  }
}
```

### src/app/globals.css

```css
@import "tailwindcss";

:root {
  --background: #ffffff;
  --foreground: #171717;
}

@theme inline {
  --color-background: var(--background);
  --color-foreground: var(--foreground);
  --font-sans: var(--font-geist-sans);
  --font-mono: var(--font-geist-mono);
}

@media (prefers-color-scheme: dark) {
  :root {
    --background: #0a0a0a;
    --foreground: #ededed;
  }
}

body {
  background: var(--background);
  color: var(--foreground);
  font-family: Arial, Helvetica, sans-serif;
}
```

### src/app/layout.tsx

```typescript
import type { Metadata } from "next";
import { Geist, Geist_Mono } from "next/font/google";
import "./globals.css";

const geistSans = Geist({
  variable: "--font-geist-sans",
  subsets: ["latin"],
});

const geistMono = Geist_Mono({
  variable: "--font-geist-mono",
  subsets: ["latin"],
});

export const metadata: Metadata = {
  title: "Claw Portfolio Tracker",
  description: "Track your stock and crypto portfolio locally",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en">
      <body
        className={`${geistSans.variable} ${geistMono.variable} antialiased`}
      >
        {children}
      </body>
    </html>
  );
}
```

### src/app/page.tsx

```typescript
'use client';

import { useState, useEffect, useCallback } from 'react';
import { PieChart, Pie, Cell, ResponsiveContainer, Tooltip, Legend } from 'recharts';
import { TrendingUp, Plus, Download, RefreshCw, Trash2, Edit2, X, Wallet, BarChart3, DollarSign, ChevronDown, FolderPlus, Trash, Calendar, Percent } from 'lucide-react';
import { Holding, PriceData, PortfolioSummary, Portfolio, DividendSummary, HoldingWithDividends } from '@/lib/types';

const COLORS = ['#6366f1', '#22c55e', '#f59e0b', '#ef4444', '#8b5cf6', '#ec4899', '#14b8a6', '#f97316'];

export default function PortfolioPage() {
  const [portfolios, setPortfolios] = useState<Portfolio[]>([]);
  const [activePortfolioId, setActivePortfolioId] = useState<string | null>(null);
  const [holdings, setHoldings] = useState<Holding[]>([]);
  const [prices, setPrices] = useState<Record<string, PriceData>>({});
  const [loading, setLoading] = useState(true);
  const [showForm, setShowForm] = useState(false);
  const [showSellForm, setShowSellForm] = useState(false);
  const [editingId, setEditingId] = useState<string | null>(null);
  const [sellingHolding, setSellingHolding] = useState<Holding | null>(null);
  const [showPortfolioMenu, setShowPortfolioMenu] = useState(false);
  const [showNewPortfolio, setShowNewPortfolio] = useState(false);
  const [newPortfolioName, setNewPortfolioName] = useState('');
  const [realizedPL, setRealizedPL] = useState(0);
  const [dividendData, setDividendData] = useState<{
    holdings: HoldingWithDividends[];
    summary: DividendSummary;
  } | null>(null);
  const [showDividends, setShowDividends] = useState(false);

  const [formData, setFormData] = useState({
    symbol: '',
    name: '',
    type: 'stock' as 'stock' | 'crypto',
    quantity: '',
    purchasePrice: '',
    purchaseDate: new Date().toISOString().split('T')[0],
  });

  const [sellData, setSellData] = useState({
    quantity: '',
    sellPrice: '',
    sellDate: new Date().toISOString().split('T')[0],
  });

  const fetchPortfolio = useCallback(async () => {
    setLoading(true);
    try {
      const res = await fetch('/api/portfolio');
      const data = await res.json();
      setPortfolios(data.portfolios || []);
      setActivePortfolioId(data.activePortfolioId);
      setHoldings(data.portfolio?.holdings || []);
      setRealizedPL(data.realizedPL || 0);
      
      if (data.portfolio?.holdings?.length > 0) {
        const symbols = data.portfolio.holdings.map((h: Holding) => h.symbol);
        const types = data.portfolio.holdings.map((h: Holding) => h.type);
        
        const priceRes = await fetch('/api/prices', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ symbols, types }),
        });
        
        const priceData = await priceRes.json();
        setPrices(priceData);

        // Fetch dividend data
        const dividendRes = await fetch('/api/dividends');
        const dividendData = await dividendRes.json();
        setDividendData(dividendData);
      }
    } catch (error) {
      console.error('Error fetching portfolio:', error);
    }
    setLoading(false);
  }, []);

  // eslint-disable-next-line react-hooks/exhaustive-deps
  useEffect(() => {
    fetchPortfolio();
  }, []);

  async function createPortfolio() {
    if (!newPortfolioName.trim()) return;
    try {
      await fetch('/api/portfolio', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ action: 'createPortfolio', name: newPortfolioName }),
      });
      setNewPortfolioName('');
      setShowNewPortfolio(false);
      fetchPortfolio();
    } catch (error) {
      console.error('Error creating portfolio:', error);
    }
  }

  async function switchPortfolio(id: string) {
    try {
      await fetch('/api/portfolio', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ action: 'setActive', id }),
      });
      setShowPortfolioMenu(false);
      fetchPortfolio();
    } catch (error) {
      console.error('Error switching portfolio:', error);
    }
  }

  async function deletePortfolio(id: string) {
    if (!confirm('Delete this portfolio? This cannot be undone.')) return;
    try {
      await fetch('/api/portfolio', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ action: 'deletePortfolio', id }),
      });
      fetchPortfolio();
    } catch (error) {
      console.error('Error deleting portfolio:', error);
    }
  }

  async function handleSubmit(e: React.FormEvent) {
    e.preventDefault();
    
    const holdingData = {
      symbol: formData.symbol.toUpperCase(),
      name: formData.name,
      type: formData.type,
      quantity: parseFloat(formData.quantity),
      purchasePrice: parseFloat(formData.purchasePrice),
      purchaseDate: formData.purchaseDate,
    };

    try {
      if (editingId) {
        await fetch('/api/portfolio', {
          method: 'PUT',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ id: editingId, updates: holdingData }),
        });
      } else {
        await fetch('/api/portfolio', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify(holdingData),
        });
      }
      
      setFormData({
        symbol: '',
        name: '',
        type: 'stock',
        quantity: '',
        purchasePrice: '',
        purchaseDate: new Date().toISOString().split('T')[0],
      });
      setShowForm(false);
      setEditingId(null);
      fetchPortfolio();
    } catch (error) {
      console.error('Error saving holding:', error);
    }
  }

  async function handleDelete(id: string) {
    if (!confirm('Delete this holding?')) return;
    
    try {
      await fetch('/api/portfolio', {
        method: 'DELETE',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ id }),
      });
      fetchPortfolio();
    } catch (error) {
      console.error('Error deleting holding:', error);
    }
  }

  function handleEdit(holding: Holding) {
    setFormData({
      symbol: holding.symbol,
      name: holding.name,
      type: holding.type,
      quantity: holding.quantity.toString(),
      purchasePrice: holding.purchasePrice.toString(),
      purchaseDate: holding.purchaseDate,
    });
    setEditingId(holding.id);
    setShowForm(true);
  }

  function handleSellClick(holding: Holding) {
    setSellingHolding(holding);
    const currentPrice = prices[holding.symbol]?.price || holding.purchasePrice;
    setSellData({
      quantity: '',
      sellPrice: currentPrice.toString(),
      sellDate: new Date().toISOString().split('T')[0],
    });
    setShowSellForm(true);
  }

  async function handleSellSubmit(e: React.FormEvent) {
    e.preventDefault();
    if (!sellingHolding) return;
    
    try {
      const res = await fetch('/api/portfolio', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          action: 'sell',
          symbol: sellingHolding.symbol,
          quantity: sellData.quantity,
          sellPrice: sellData.sellPrice,
          sellDate: sellData.sellDate,
        }),
      });
      
      if (!res.ok) {
        const error = await res.json();
        alert(error.error || 'Failed to sell');
        return;
      }
      
      setShowSellForm(false);
      setSellingHolding(null);
      fetchPortfolio();
    } catch (error) {
      console.error('Error selling:', error);
    }
  }

  function exportCsv() {
    window.open('/api/export', '_blank');
  }

  const activePortfolio = portfolios.find(p => p.id === activePortfolioId);

  const summary: PortfolioSummary = holdings.reduce(
    (acc, h) => {
      const price = prices[h.symbol]?.price || h.purchasePrice;
      const value = price * h.quantity;
      const cost = h.purchasePrice * h.quantity;
      return {
        totalValue: acc.totalValue + value,
        totalCost: acc.totalCost + cost,
        totalGain: acc.totalGain + (value - cost),
        totalGainPercent: 0,
      };
    },
    { totalValue: 0, totalCost: 0, totalGain: 0, totalGainPercent: 0 }
  );
  summary.totalGainPercent = summary.totalCost > 0 
    ? (summary.totalGain / summary.totalCost) * 100 
    : 0;

  const allocationData = holdings.map((h, i) => {
    const value = (prices[h.symbol]?.price || h.purchasePrice) * h.quantity;
    return {
      name: h.symbol,
      value,
      color: COLORS[i % COLORS.length],
    };
  });

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-900 via-slate-800 to-slate-900 text-white">
      <div className="max-w-7xl mx-auto px-4 py-8">
        <div className="flex items-center justify-between mb-8">
          <div className="flex items-center gap-3">
            <div className="p-2 bg-indigo-600 rounded-xl">
              <Wallet size={28} />
            </div>
            <div>
              <div className="relative">
                <button 
                  onClick={() => setShowPortfolioMenu(!showPortfolioMenu)}
                  className="flex items-center gap-2 hover:text-indigo-400 transition-colors"
                >
                  <h1 className="text-2xl font-bold">{activePortfolio?.name || 'Portfolio'}</h1>
                  <ChevronDown size={18} />
                </button>
                {showPortfolioMenu && (
                  <div className="absolute top-full left-0 mt-2 w-56 bg-slate-800 border border-slate-700 rounded-xl shadow-xl z-50 overflow-hidden">
                    <div className="max-h-64 overflow-y-auto">
                      {portfolios.map(p => (
                        <div key={p.id} className="flex items-center justify-between px-4 py-2 hover:bg-slate-700/50">
                          <button 
                            onClick={() => switchPortfolio(p.id)}
                            className={`flex-1 text-left ${p.id === activePortfolioId ? 'text-indigo-400' : ''}`}
                          >
                            {p.name}
                          </button>
                          {portfolios.length > 1 && (
                            <button 
                              onClick={() => deletePortfolio(p.id)}
                              className="p-1 hover:bg-red-500/20 rounded"
                            >
                              <Trash size={14} className="text-red-400" />
                            </button>
                          )}
                        </div>
                      ))}
                    </div>
                    <div className="border-t border-slate-700">
                      <button 
                        onClick={() => { setShowNewPortfolio(true); setShowPortfolioMenu(false); }}
                        className="w-full flex items-center gap-2 px-4 py-3 hover:bg-slate-700/50 text-indigo-400"
                      >
                        <FolderPlus size={16} />
                        New Portfolio
                      </button>
                    </div>
                  </div>
                )}
              </div>
              <p className="text-slate-400 text-sm">Track your investments</p>
            </div>
          </div>
          <div className="flex gap-2">
            <button
              onClick={fetchPortfolio}
              className="flex items-center gap-2 px-4 py-2.5 bg-slate-700/50 hover:bg-slate-700 rounded-xl transition-colors"
            >
              <RefreshCw size={18} />
              <span className="hidden sm:inline">Refresh</span>
            </button>
            <button
              onClick={exportCsv}
              className="flex items-center gap-2 px-4 py-2.5 bg-slate-700/50 hover:bg-slate-700 rounded-xl transition-colors"
            >
              <Download size={18} />
              <span className="hidden sm:inline">Export</span>
            </button>
            <button
              onClick={() => { setShowForm(true); setEditingId(null); setFormData({
                symbol: '', name: '', type: 'stock', quantity: '',
                purchasePrice: '', purchaseDate: new Date().toISOString().split('T')[0],
              }); }}
              className="flex items-center gap-2 px-5 py-2.5 bg-indigo-600 hover:bg-indigo-500 rounded-xl transition-colors font-medium"
            >
              <Plus size={18} />
              <span className="hidden sm:inline">Add</span>
            </button>
          </div>
        </div>

        {loading ? (
          <div className="flex items-center justify-center h-64">
            <div className="animate-spin rounded-full h-12 w-12 border-t-2 border-b-2 border-indigo-500"></div>
          </div>
        ) : (
          <>
            <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-5 gap-4 mb-8">
              <div className="bg-slate-800/50 backdrop-blur-sm p-6 rounded-2xl border border-slate-700">
                <div className="flex items-center gap-2 mb-2">
                  <DollarSign size={18} className="text-indigo-400" />
                  <p className="text-slate-400 text-sm">Total Value</p>
                </div>
                <p className="text-2xl font-bold">${summary.totalValue.toLocaleString(undefined, { minimumFractionDigits: 2, maximumFractionDigits: 2 })}</p>
              </div>
              <div className="bg-slate-800/50 backdrop-blur-sm p-6 rounded-2xl border border-slate-700">
                <div className="flex items-center gap-2 mb-2">
                  <Wallet size={18} className="text-slate-400" />
                  <p className="text-slate-400 text-sm">Total Cost</p>
                </div>
                <p className="text-2xl font-bold">${summary.totalCost.toLocaleString(undefined, { minimumFractionDigits: 2, maximumFractionDigits: 2 })}</p>
              </div>
              <div className="bg-slate-800/50 backdrop-blur-sm p-6 rounded-2xl border border-slate-700">
                <div className="flex items-center gap-2 mb-2">
                  <BarChart3 size={18} className={realizedPL >= 0 ? 'text-green-400' : 'text-red-400'} />
                  <p className="text-slate-400 text-sm">Realized P&L</p>
                </div>
                <p className={`text-2xl font-bold ${realizedPL >= 0 ? 'text-green-400' : 'text-red-400'}`}>
                  {realizedPL >= 0 ? '+' : ''}{realizedPL.toLocaleString(undefined, { minimumFractionDigits: 2, maximumFractionDigits: 2 })}
                </p>
              </div>
              <div className="bg-slate-800/50 backdrop-blur-sm p-6 rounded-2xl border border-slate-700">
                <div className="flex items-center gap-2 mb-2">
                  <TrendingUp size={18} className={summary.totalGain >= 0 ? 'text-green-400' : 'text-red-400'} />
                  <p className="text-slate-400 text-sm">Unrealized P&L</p>
                </div>
                <p className={`text-2xl font-bold ${summary.totalGain >= 0 ? 'text-green-400' : 'text-red-400'}`}>
                  {summary.totalGain >= 0 ? '+' : ''}{summary.totalGain.toLocaleString(undefined, { minimumFractionDigits: 2, maximumFractionDigits: 2 })}
                </p>
              </div>
              <div className="bg-slate-800/50 backdrop-blur-sm p-6 rounded-2xl border border-slate-700">
                <div className="flex items-center gap-2 mb-2">
                  <TrendingUp size={18} className={(summary.totalGain + realizedPL) >= 0 ? 'text-green-400' : 'text-red-400'} />
                  <p className="text-slate-400 text-sm">Total P&L</p>
                </div>
                <p className={`text-2xl font-bold ${(summary.totalGain + realizedPL) >= 0 ? 'text-green-400' : 'text-red-400'}`}>
                  {(summary.totalGain + realizedPL) >= 0 ? '+' : ''}{(summary.totalGain + realizedPL).toLocaleString(undefined, { minimumFractionDigits: 2, maximumFractionDigits: 2 })}
                </p>
              </div>
            </div>

            {/* Dividend Summary Cards */}
            {dividendData && dividendData.summary.totalProjectedIncome > 0 && (
              <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4 mb-8">
                <div className="bg-gradient-to-br from-emerald-900/50 to-emerald-800/30 backdrop-blur-sm p-6 rounded-2xl border border-emerald-700/50">
                  <div className="flex items-center gap-2 mb-2">
                    <DollarSign size={18} className="text-emerald-400" />
                    <p className="text-slate-400 text-sm">Annual Dividend Income</p>
                  </div>
                  <p className="text-2xl font-bold text-emerald-400">
                    ${dividendData.summary.totalProjectedIncome.toLocaleString(undefined, { minimumFractionDigits: 2, maximumFractionDigits: 2 })}
                  </p>
                  <p className="text-sm text-slate-500 mt-1">
                    ${(dividendData.summary.totalProjectedIncome / 12).toFixed(2)}/mo
                  </p>
                </div>
                <div className="bg-gradient-to-br from-blue-900/50 to-blue-800/30 backdrop-blur-sm p-6 rounded-2xl border border-blue-700/50">
                  <div className="flex items-center gap-2 mb-2">
                    <Percent size={18} className="text-blue-400" />
                    <p className="text-slate-400 text-sm">Weighted Avg Yield</p>
                  </div>
                  <p className="text-2xl font-bold text-blue-400">
                    {dividendData.summary.weightedAvgYield.toFixed(2)}%
                  </p>
                </div>
                <div className="bg-gradient-to-br from-purple-900/50 to-purple-800/30 backdrop-blur-sm p-6 rounded-2xl border border-purple-700/50">
                  <div className="flex items-center gap-2 mb-2">
                    <TrendingUp size={18} className="text-purple-400" />
                    <p className="text-slate-400 text-sm">Yield on Cost</p>
                  </div>
                  <p className="text-2xl font-bold text-purple-400">
                    {dividendData.summary.totalYOC.toFixed(2)}%
                  </p>
                </div>
                <div className="bg-gradient-to-br from-amber-900/50 to-amber-800/30 backdrop-blur-sm p-6 rounded-2xl border border-amber-700/50">
                  <div className="flex items-center gap-2 mb-2">
                    <Calendar size={18} className="text-amber-400" />
                    <p className="text-slate-400 text-sm">Upcoming Ex-Dates</p>
                  </div>
                  <p className="text-2xl font-bold text-amber-400">
                    {dividendData.summary.upcomingExDates.length}
                  </p>
                  <p className="text-sm text-slate-500 mt-1">Next 30 days</p>
                </div>
              </div>
            )}

            {/* Toggle Dividends Button */}
            {dividendData && (
              <div className="mb-4">
                <button
                  onClick={() => setShowDividends(!showDividends)}
                  className="flex items-center gap-2 px-4 py-2.5 bg-emerald-600/20 hover:bg-emerald-600/30 border border-emerald-600/50 rounded-xl transition-colors text-emerald-400"
                >
                  <DollarSign size={18} />
                  <span>{showDividends ? 'Hide' : 'Show'} Dividend Details</span>
                </button>
              </div>
            )}

            {/* Dividends Section */}
            {showDividends && dividendData && (
              <div className="bg-slate-800/50 backdrop-blur-sm rounded-2xl border border-slate-700 overflow-hidden mb-8">
                <div className="p-6 border-b border-slate-700">
                  <h2 className="text-lg font-semibold flex items-center gap-2">
                    <DollarSign size={20} className="text-emerald-400" />
                    Dividend Details
                  </h2>
                </div>
                <div className="overflow-x-auto">
                  <table className="w-full">
                    <thead className="bg-slate-700/30">
                      <tr>
                        <th className="px-6 py-4 text-left text-xs font-medium text-slate-400 uppercase tracking-wider">Asset</th>
                        <th className="px-6 py-4 text-right text-xs font-medium text-slate-400 uppercase tracking-wider">Yield %</th>
                        <th className="px-6 py-4 text-right text-xs font-medium text-slate-400 uppercase tracking-wider">YOC %</th>
                        <th className="px-6 py-4 text-right text-xs font-medium text-slate-400 uppercase tracking-wider">Annual Income</th>
                        <th className="px-6 py-4 text-right text-xs font-medium text-slate-400 uppercase tracking-wider">Ex-Date</th>
                      </tr>
                    </thead>
                    <tbody className="divide-y divide-slate-700/50">
                      {dividendData.holdings
                        .filter(h => h.dividendData && h.dividendData.trailingYield > 0)
                        .map((h) => (
                          <tr key={h.id} className="hover:bg-slate-700/30 transition-colors">
                            <td className="px-6 py-4">
                              <div className="flex items-center gap-3">
                                <div className="w-10 h-10 rounded-full flex items-center justify-center text-sm font-bold bg-emerald-500/20 text-emerald-400">
                                  {h.symbol.slice(0, 2)}
                                </div>
                                <div>
                                  <div className="font-semibold">{h.symbol}</div>
                                  <div className="text-sm text-slate-400">{h.name}</div>
                                </div>
                              </div>
                            </td>
                            <td className="px-6 py-4 text-right">
                              <span className="text-emerald-400">
                                {h.dividendData?.trailingYield.toFixed(2)}%
                              </span>
                            </td>
                            <td className="px-6 py-4 text-right">
                              <span className="text-purple-400">
                                {h.yoc?.toFixed(2)}%
                              </span>
                            </td>
                            <td className="px-6 py-4 text-right font-semibold">
                              ${h.projectedIncome?.toLocaleString(undefined, { minimumFractionDigits: 2, maximumFractionDigits: 2 })}
                            </td>
                            <td className="px-6 py-4 text-right text-slate-400">
                              {h.dividendData?.exDividendDate || 'N/A'}
                            </td>
                          </tr>
                        ))}
                    </tbody>
                  </table>
                </div>
                {dividendData.summary.upcomingExDates.length > 0 && (
                  <div className="p-6 border-t border-slate-700">
                    <h3 className="text-sm font-medium text-slate-400 mb-4 flex items-center gap-2">
                      <Calendar size={16} className="text-amber-400" />
                      Upcoming Ex-Dividend Dates (Next 30 Days)
                    </h3>
                    <div className="flex flex-wrap gap-2">
                      {dividendData.summary.upcomingExDates.map((item) => (
                        <div
                          key={item.symbol}
                          className="px-3 py-2 bg-amber-500/10 border border-amber-500/30 rounded-lg text-sm"
                        >
                          <span className="font-semibold text-amber-400">{item.symbol}</span>
                          <span className="text-slate-400 ml-2">{item.date}</span>
                          <span className="text-slate-500 ml-1">
                            ({item.daysUntil === 0 ? 'Today' : `${item.daysUntil}d`})
                          </span>
                        </div>
                      ))}
                    </div>
                  </div>
                )}
              </div>
            )}

            {allocationData.length > 0 && (
              <div className="bg-slate-800/50 backdrop-blur-sm p-6 rounded-2xl border border-slate-700 mb-8">
                <h2 className="text-lg font-semibold mb-4">Allocation</h2>
                <div className="h-72">
                  <ResponsiveContainer width="100%" height="100%">
                    <PieChart>
                      <Pie
                        data={allocationData}
                        cx="50%"
                        cy="50%"
                        innerRadius={70}
                        outerRadius={110}
                        paddingAngle={3}
                        dataKey="value"
                      >
                        {allocationData.map((entry, index) => (
                          <Cell key={`cell-${index}`} fill={entry.color} stroke="transparent" />
                        ))}
                      </Pie>
                      <Tooltip 
                        formatter={(value) => `$${Number(value).toLocaleString(undefined, { minimumFractionDigits: 2, maximumFractionDigits: 2 })}`}
                        contentStyle={{ backgroundColor: '#1e293b', border: '1px solid #334155', borderRadius: '12px' }}
                        itemStyle={{ color: '#e2e8f0' }}
                      />
                      <Legend 
                        formatter={(value) => <span style={{ color: '#e2e8f0' }}>{value}</span>}
                      />
                    </PieChart>
                  </ResponsiveContainer>
                </div>
              </div>
            )}

            <div className="bg-slate-800/50 backdrop-blur-sm rounded-2xl border border-slate-700 overflow-hidden">
              <div className="overflow-x-auto">
                <table className="w-full">
                  <thead className="bg-slate-700/30">
                    <tr>
                      <th className="px-6 py-4 text-left text-xs font-medium text-slate-400 uppercase tracking-wider">Asset</th>
                      <th className="px-6 py-4 text-right text-xs font-medium text-slate-400 uppercase tracking-wider">Price</th>
                      <th className="px-6 py-4 text-right text-xs font-medium text-slate-400 uppercase tracking-wider">Qty</th>
                      <th className="px-6 py-4 text-right text-xs font-medium text-slate-400 uppercase tracking-wider">Value</th>
                      <th className="px-6 py-4 text-right text-xs font-medium text-slate-400 uppercase tracking-wider">Cost</th>
                      <th className="px-6 py-4 text-right text-xs font-medium text-slate-400 uppercase tracking-wider">P&L</th>
                      <th className="px-6 py-4 text-right text-xs font-medium text-slate-400 uppercase tracking-wider">Return</th>
                      <th className="px-6 py-4 text-right text-xs font-medium text-slate-400 uppercase tracking-wider"></th>
                    </tr>
                  </thead>
                  <tbody className="divide-y divide-slate-700/50">
                    {holdings.length === 0 ? (
                      <tr>
                        <td colSpan={8} className="px-6 py-16 text-center text-slate-500">
                          <div className="flex flex-col items-center gap-3">
                            <Wallet size={48} className="text-slate-600" />
                            <p>No holdings yet. Add your first asset!</p>
                          </div>
                        </td>
                      </tr>
                    ) : (
                      holdings.map((h) => {
                        const price = prices[h.symbol]?.price || h.purchasePrice;
                        const change = prices[h.symbol]?.changePercent || 0;
                        const value = price * h.quantity;
                        const cost = h.purchasePrice * h.quantity;
                        const gain = value - cost;
                        const gainPercent = cost > 0 ? (gain / cost) * 100 : 0;
                        
                        return (
                          <tr key={h.id} className="hover:bg-slate-700/30 transition-colors">
                            <td className="px-6 py-4">
                              <div className="flex items-center gap-3">
                                <div className={`w-10 h-10 rounded-full flex items-center justify-center text-sm font-bold ${h.type === 'crypto' ? 'bg-purple-500/20 text-purple-400' : 'bg-blue-500/20 text-blue-400'}`}>
                                  {h.symbol.slice(0, 2)}
                                </div>
                                <div>
                                  <div className="font-semibold">{h.symbol}</div>
                                  <div className="text-sm text-slate-400">{h.name}</div>
                                </div>
                              </div>
                            </td>
                            <td className="px-6 py-4 text-right">
                              <div>${price.toLocaleString(undefined, { minimumFractionDigits: 2, maximumFractionDigits: 2 })}</div>
                              <div className={`text-sm ${change >= 0 ? 'text-green-400' : 'text-red-400'}`}>
                                {change >= 0 ? '+' : ''}{change.toFixed(2)}%
                              </div>
                            </td>
                            <td className="px-6 py-4 text-right text-slate-300">{h.quantity}</td>
                            <td className="px-6 py-4 text-right font-semibold">${value.toLocaleString(undefined, { minimumFractionDigits: 2, maximumFractionDigits: 2 })}</td>
                            <td className="px-6 py-4 text-right text-slate-400">${cost.toLocaleString(undefined, { minimumFractionDigits: 2, maximumFractionDigits: 2 })}</td>
                            <td className={`px-6 py-4 text-right font-medium ${gain >= 0 ? 'text-green-400' : 'text-red-400'}`}>
                              {gain >= 0 ? '+' : ''}{gain.toLocaleString(undefined, { minimumFractionDigits: 2, maximumFractionDigits: 2 })}
                            </td>
                            <td className={`px-6 py-4 text-right ${gainPercent >= 0 ? 'text-green-400' : 'text-red-400'}`}>
                              {gainPercent >= 0 ? '+' : ''}{gainPercent.toFixed(2)}%
                            </td>
                            <td className="px-6 py-4">
                              <div className="flex justify-end gap-1">
                                <button onClick={() => handleSellClick(h)} className="p-2 hover:bg-green-500/20 rounded-lg transition-colors" title="Sell">
                                  <DollarSign size={16} className="text-green-400" />
                                </button>
                                <button onClick={() => handleEdit(h)} className="p-2 hover:bg-slate-600 rounded-lg transition-colors">
                                  <Edit2 size={16} className="text-slate-400" />
                                </button>
                                <button onClick={() => handleDelete(h.id)} className="p-2 hover:bg-red-500/20 rounded-lg transition-colors">
                                  <Trash2 size={16} className="text-red-400" />
                                </button>
                              </div>
                            </td>
                          </tr>
                        );
                      })
                    )}
                  </tbody>
                </table>
              </div>
            </div>
          </>
        )}

        {showForm && (
          <div className="fixed inset-0 bg-black/70 backdrop-blur-sm flex items-center justify-center p-4 z-50">
            <div className="bg-slate-800 rounded-2xl p-6 w-full max-w-md border border-slate-700">
              <div className="flex items-center justify-between mb-6">
                <h2 className="text-xl font-semibold">{editingId ? 'Edit' : 'Add'} Asset</h2>
                <button onClick={() => { setShowForm(false); setEditingId(null); }} className="p-2 hover:bg-slate-700 rounded-lg">
                  <X size={20} />
                </button>
              </div>
              <form onSubmit={handleSubmit} className="space-y-4">
                <div className="grid grid-cols-2 gap-4">
                  <div>
                    <label className="block text-sm font-medium text-slate-400 mb-2">Symbol</label>
                    <input
                      type="text"
                      value={formData.symbol}
                      onChange={(e) => setFormData({ ...formData, symbol: e.target.value })}
                      placeholder="AAPL"
                      className="w-full px-4 py-3 bg-slate-700 border border-slate-600 rounded-xl focus:outline-none focus:ring-2 focus:ring-indigo-500"
                      required
                    />
                  </div>
                  <div>
                    <label className="block text-sm font-medium text-slate-400 mb-2">Type</label>
                    <select
                      value={formData.type}
                      onChange={(e) => setFormData({ ...formData, type: e.target.value as 'stock' | 'crypto' })}
                      className="w-full px-4 py-3 bg-slate-700 border border-slate-600 rounded-xl focus:outline-none focus:ring-2 focus:ring-indigo-500"
                    >
                      <option value="stock">Stock</option>
                      <option value="crypto">Crypto</option>
                    </select>
                  </div>
                </div>
                <div>
                  <label className="block text-sm font-medium text-slate-400 mb-2">Name</label>
                  <input
                    type="text"
                    value={formData.name}
                    onChange={(e) => setFormData({ ...formData, name: e.target.value })}
                    placeholder="Apple Inc."
                    className="w-full px-4 py-3 bg-slate-700 border border-slate-600 rounded-xl focus:outline-none focus:ring-2 focus:ring-indigo-500"
                    required
                  />
                </div>
                <div className="grid grid-cols-2 gap-4">
                  <div>
                    <label className="block text-sm font-medium text-slate-400 mb-2">Quantity</label>
                    <input
                      type="number"
                      step="any"
                      value={formData.quantity}
                      onChange={(e) => setFormData({ ...formData, quantity: e.target.value })}
                      placeholder="10"
                      className="w-full px-4 py-3 bg-slate-700 border border-slate-600 rounded-xl focus:outline-none focus:ring-2 focus:ring-indigo-500"
                      required
                    />
                  </div>
                  <div>
                    <label className="block text-sm font-medium text-slate-400 mb-2">Purchase Price</label>
                    <input
                      type="number"
                      step="any"
                      value={formData.purchasePrice}
                      onChange={(e) => setFormData({ ...formData, purchasePrice: e.target.value })}
                      placeholder="150.00"
                      className="w-full px-4 py-3 bg-slate-700 border border-slate-600 rounded-xl focus:outline-none focus:ring-2 focus:ring-indigo-500"
                      required
                    />
                  </div>
                </div>
                <div>
                  <label className="block text-sm font-medium text-slate-400 mb-2">Purchase Date</label>
                  <input
                    type="date"
                    value={formData.purchaseDate}
                    onChange={(e) => setFormData({ ...formData, purchaseDate: e.target.value })}
                    className="w-full px-4 py-3 bg-slate-700 border border-slate-600 rounded-xl focus:outline-none focus:ring-2 focus:ring-indigo-500"
                    required
                  />
                </div>
                <div className="flex gap-3 pt-2">
                  <button
                    type="button"
                    onClick={() => { setShowForm(false); setEditingId(null); }}
                    className="flex-1 px-4 py-3 border border-slate-600 rounded-xl hover:bg-slate-700 transition-colors"
                  >
                    Cancel
                  </button>
                  <button type="submit" className="flex-1 px-4 py-3 bg-indigo-600 hover:bg-indigo-500 rounded-xl transition-colors font-medium">
                    {editingId ? 'Update' : 'Add Asset'}
                  </button>
                </div>
              </form>
            </div>
          </div>
        )}

        {showSellForm && sellingHolding && (
          <div className="fixed inset-0 bg-black/70 backdrop-blur-sm flex items-center justify-center p-4 z-50">
            <div className="bg-slate-800 rounded-2xl p-6 w-full max-w-md border border-slate-700">
              <div className="flex items-center justify-between mb-6">
                <h2 className="text-xl font-semibold">Sell {sellingHolding.symbol}</h2>
                <button onClick={() => { setShowSellForm(false); setSellingHolding(null); }} className="p-2 hover:bg-slate-700 rounded-lg">
                  <X size={20} />
                </button>
              </div>
              <div className="mb-4 p-3 bg-slate-700/50 rounded-xl">
                <p className="text-sm text-slate-400">Available: <span className="text-white font-semibold">{sellingHolding.quantity} {sellingHolding.symbol}</span></p>
              </div>
              <form onSubmit={handleSellSubmit} className="space-y-4">
                <div className="grid grid-cols-2 gap-4">
                  <div>
                    <label className="block text-sm font-medium text-slate-400 mb-2">Quantity</label>
                    <input
                      type="number"
                      step="any"
                      value={sellData.quantity}
                      onChange={(e) => setSellData({ ...sellData, quantity: e.target.value })}
                      placeholder="5"
                      max={sellingHolding.quantity}
                      className="w-full px-4 py-3 bg-slate-700 border border-slate-600 rounded-xl focus:outline-none focus:ring-2 focus:ring-green-500"
                      required
                    />
                  </div>
                  <div>
                    <label className="block text-sm font-medium text-slate-400 mb-2">Sell Price</label>
                    <input
                      type="number"
                      step="any"
                      value={sellData.sellPrice}
                      onChange={(e) => setSellData({ ...sellData, sellPrice: e.target.value })}
                      placeholder="180.00"
                      className="w-full px-4 py-3 bg-slate-700 border border-slate-600 rounded-xl focus:outline-none focus:ring-2 focus:ring-green-500"
                      required
                    />
                  </div>
                </div>
                <div>
                  <label className="block text-sm font-medium text-slate-400 mb-2">Sell Date</label>
                  <input
                    type="date"
                    value={sellData.sellDate}
                    onChange={(e) => setSellData({ ...sellData, sellDate: e.target.value })}
                    className="w-full px-4 py-3 bg-slate-700 border border-slate-600 rounded-xl focus:outline-none focus:ring-2 focus:ring-green-500"
                    required
                  />
                </div>
                <div className="flex gap-3 pt-2">
                  <button
                    type="button"
                    onClick={() => { setShowSellForm(false); setSellingHolding(null); }}
                    className="flex-1 px-4 py-3 border border-slate-600 rounded-xl hover:bg-slate-700 transition-colors"
                  >
                    Cancel
                  </button>
                  <button type="submit" className="flex-1 px-4 py-3 bg-green-600 hover:bg-green-500 rounded-xl transition-colors font-medium">
                    Sell
                  </button>
                </div>
              </form>
            </div>
          </div>
        )}

        {showNewPortfolio && (
          <div className="fixed inset-0 bg-black/70 backdrop-blur-sm flex items-center justify-center p-4 z-50">
            <div className="bg-slate-800 rounded-2xl p-6 w-full max-w-sm border border-slate-700">
              <div className="flex items-center justify-between mb-6">
                <h2 className="text-xl font-semibold">New Portfolio</h2>
                <button onClick={() => setShowNewPortfolio(false)} className="p-2 hover:bg-slate-700 rounded-lg">
                  <X size={20} />
                </button>
              </div>
              <div className="space-y-4">
                <div>
                  <label className="block text-sm font-medium text-slate-400 mb-2">Portfolio Name</label>
                  <input
                    type="text"
                    value={newPortfolioName}
                    onChange={(e) => setNewPortfolioName(e.target.value)}
                    placeholder="My Portfolio"
                    className="w-full px-4 py-3 bg-slate-700 border border-slate-600 rounded-xl focus:outline-none focus:ring-2 focus:ring-indigo-500"
                    autoFocus
                  />
                </div>
                <div className="flex gap-3">
                  <button
                    onClick={() => setShowNewPortfolio(false)}
                    className="flex-1 px-4 py-3 border border-slate-600 rounded-xl hover:bg-slate-700 transition-colors"
                  >
                    Cancel
                  </button>
                  <button 
                    onClick={createPortfolio}
                    className="flex-1 px-4 py-3 bg-indigo-600 hover:bg-indigo-500 rounded-xl transition-colors font-medium"
                  >
                    Create
                  </button>
                </div>
              </div>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}
```

### src/lib/dividends.ts

```typescript
import { DividendData, Holding, HoldingWithDividends, DividendSummary, UpcomingDividend } from './types';

export async function fetchDividendData(symbol: string): Promise<DividendData | null> {
  try {
    // Use the quoteSummary endpoint for comprehensive dividend data
    const summaryResponse = await fetch(
      `https://query2.finance.yahoo.com/v10/finance/quoteSummary/${encodeURIComponent(symbol)}?modules=summaryDetail`,
    );
    
    if (!summaryResponse.ok) {
      return null;
    }

    const summaryData = (await summaryResponse.json()) as {
      quoteSummary?: {
        result?: Array<{
          summaryDetail?: {
            trailingAnnualDividendYield?: number;
            forwardAnnualDividendYield?: number;
            dividendRate?: number;
            dividendYield?: number;
            exDividendDate?: number;
            currency?: string;
          };
        }>;
      };
    };

    const summaryDetail = summaryData.quoteSummary?.result?.[0]?.summaryDetail;
    if (!summaryDetail) {
      return null;
    }

    // Calculate yields - Yahoo returns yields as decimals (e.g., 0.0056 for 0.56%)
    const trailingYield = (summaryDetail.trailingAnnualDividendYield ?? summaryDetail.dividendYield ?? 0) * 100;
    const forwardYield = (summaryDetail.forwardAnnualDividendYield ?? 0) * 100;
    const annualDividendRate = summaryDetail.dividendRate ?? 0;

    // Parse ex-dividend date
    let exDividendDate: string | null = null;
    if (summaryDetail.exDividendDate && summaryDetail.exDividendDate > 0) {
      exDividendDate = new Date(summaryDetail.exDividendDate * 1000).toISOString().split('T')[0];
    }

    return {
      trailingYield,
      forwardYield,
      annualDividendRate,
      exDividendDate,
      currency: summaryDetail.currency ?? 'USD',
      lastUpdated: new Date().toISOString(),
    };
  } catch (error) {
    console.error(`Error fetching dividend data for ${symbol}:`, error);
    return null;
  }
}

export function calculateDividendMetrics(
  holding: Holding,
  dividendData: DividendData,
  currentPrice: number
): HoldingWithDividends {
  const yoc = holding.purchasePrice > 0
    ? (dividendData.annualDividendRate / holding.purchasePrice) * 100
    : 0;

  const projectedIncome = holding.quantity * dividendData.annualDividendRate;

  return {
    ...holding,
    dividendData,
    yoc,
    projectedIncome,
  };
}

export function getPortfolioDividendSummary(
  holdings: HoldingWithDividends[],
  currentPrices: Map<string, number>
): DividendSummary {
  let totalProjectedIncome = 0;
  let totalWeightedYield = 0;
  let totalPortfolioValue = 0;
  let totalYOC = 0;
  let totalCost = 0;

  const upcomingExDates: UpcomingDividend[] = [];
  const today = new Date();

  for (const holding of holdings) {
    if (holding.dividendData && holding.projectedIncome !== undefined) {
      totalProjectedIncome += holding.projectedIncome;

      const currentPrice = currentPrices.get(holding.symbol) ?? holding.purchasePrice;
      const positionValue = holding.quantity * currentPrice;
      totalPortfolioValue += positionValue;
      totalWeightedYield += positionValue * (holding.dividendData.trailingYield / 100);

      const costBasis = holding.quantity * holding.purchasePrice;
      totalCost += costBasis;
      totalYOC += costBasis * ((holding.yoc ?? 0) / 100);

      if (holding.dividendData.exDividendDate) {
        const exDate = new Date(holding.dividendData.exDividendDate);
        const daysUntil = Math.ceil((exDate.getTime() - today.getTime()) / (1000 * 60 * 60 * 24));
        if (daysUntil >= 0) {
          upcomingExDates.push({
            symbol: holding.symbol,
            name: holding.name,
            date: holding.dividendData.exDividendDate,
            daysUntil,
          });
        }
      }
    }
  }

  upcomingExDates.sort((a, b) => a.daysUntil - b.daysUntil);

  return {
    totalProjectedIncome,
    weightedAvgYield: totalPortfolioValue > 0 ? (totalWeightedYield / totalPortfolioValue) * 100 : 0,
    totalYOC: totalCost > 0 ? (totalYOC / totalCost) * 100 : 0,
    upcomingExDates: upcomingExDates.slice(0, 10),
  };
}

export function filterUpcomingDividends(
  summary: DividendSummary,
  maxDays: number = 30
): UpcomingDividend[] {
  return summary.upcomingExDates.filter(d => d.daysUntil <= maxDays);
}
```

### src/lib/prices.ts

```typescript
import { AssetType } from './types';

export interface PriceResult {
  price: number;
  change: number;
}

export async function fetchPrice(symbol: string, type: AssetType): Promise<PriceResult | null> {
  try {
    if (type === 'crypto') {
      const coinId = symbol.toLowerCase().replace('-usdt', '').replace('-usd', '');
      const response = await fetch(
        `https://api.coingecko.com/api/v3/simple/price?ids=${encodeURIComponent(coinId)}&vs_currencies=usd&include_24hr_change=true`,
      );

      if (!response.ok) {
        return null;
      }

      const data = (await response.json()) as Record<string, { usd?: number; usd_24h_change?: number }>;
      const coinData = data[coinId];
      if (coinData && typeof coinData.usd === 'number') {
        return {
          price: coinData.usd,
          change: coinData.usd_24h_change ?? 0,
        };
      }
      return null;
    }

    const response = await fetch(
      `https://query1.finance.yahoo.com/v8/finance/chart/${encodeURIComponent(symbol)}?interval=1d&range=1d`,
    );
    if (!response.ok) {
      return null;
    }

    const data = (await response.json()) as {
      chart?: {
        result?: Array<{
          meta?: {
            regularMarketPrice?: number;
            chartPreviousClose?: number;
            previousClose?: number;
          };
        }>;
      };
    };

    const result = data.chart?.result?.[0];
    const price = result?.meta?.regularMarketPrice;
    if (typeof price !== 'number') {
      return null;
    }

    const previous = result?.meta?.chartPreviousClose ?? result?.meta?.previousClose;
    const change = typeof previous === 'number' && previous !== 0 ? ((price - previous) / previous) * 100 : 0;

    return { price, change };
  } catch (error) {
    const message = error instanceof Error ? error.message : 'Unknown error';
    console.error(`Error fetching ${symbol}:`, message);
    return null;
  }
}
```

### src/lib/storage.ts

```typescript
import fs from 'fs';
import path from 'path';
import { PortfolioState, Portfolio, Holding, SellRecord } from './types';

const DATA_DIR = path.join(process.cwd(), 'data');
const PORTFOLIO_FILE = path.join(DATA_DIR, 'portfolio.json');

function ensureDataDir() {
  if (!fs.existsSync(DATA_DIR)) {
    fs.mkdirSync(DATA_DIR, { recursive: true });
  }
}

function createDefaultPortfolio(): Portfolio {
  return {
    id: crypto.randomUUID(),
    name: 'Main Portfolio',
    holdings: [],
    sellHistory: [],
    createdAt: new Date().toISOString(),
    lastUpdated: new Date().toISOString(),
  };
}

export function loadPortfolio(): PortfolioState {
  ensureDataDir();
  if (!fs.existsSync(PORTFOLIO_FILE)) {
    const defaultPortfolio = createDefaultPortfolio();
    const state: PortfolioState = {
      portfolios: [defaultPortfolio],
      activePortfolioId: defaultPortfolio.id,
    };
    savePortfolio(state);
    return state;
  }
  try {
    const data = fs.readFileSync(PORTFOLIO_FILE, 'utf-8');
    const state = JSON.parse(data);
    if (!state.portfolios || state.portfolios.length === 0) {
      const defaultPortfolio = createDefaultPortfolio();
      state.portfolios = [defaultPortfolio];
      state.activePortfolioId = defaultPortfolio.id;
      savePortfolio(state);
    }
    for (const portfolio of state.portfolios) {
      if (!portfolio.sellHistory) {
        portfolio.sellHistory = [];
      }
    }
    return state;
  } catch {
    const defaultPortfolio = createDefaultPortfolio();
    return { portfolios: [defaultPortfolio], activePortfolioId: defaultPortfolio.id };
  }
}

export function savePortfolio(state: PortfolioState): void {
  ensureDataDir();
  fs.writeFileSync(PORTFOLIO_FILE, JSON.stringify(state, null, 2));
}

export function getActivePortfolio(): Portfolio {
  const state = loadPortfolio();
  return state.portfolios.find(p => p.id === state.activePortfolioId) || state.portfolios[0];
}

export function setActivePortfolio(id: string): Portfolio | null {
  const state = loadPortfolio();
  const portfolio = state.portfolios.find(p => p.id === id);
  if (!portfolio) return null;
  state.activePortfolioId = id;
  savePortfolio(state);
  return portfolio;
}

export function createPortfolio(name: string): Portfolio {
  const state = loadPortfolio();
  const newPortfolio: Portfolio = {
    id: crypto.randomUUID(),
    name,
    holdings: [],
    sellHistory: [],
    createdAt: new Date().toISOString(),
    lastUpdated: new Date().toISOString(),
  };
  state.portfolios.push(newPortfolio);
  state.activePortfolioId = newPortfolio.id;
  savePortfolio(state);
  return newPortfolio;
}

export function deletePortfolio(id: string): boolean {
  const state = loadPortfolio();
  if (state.portfolios.length <= 1) return false;
  const index = state.portfolios.findIndex(p => p.id === id);
  if (index === -1) return false;
  state.portfolios.splice(index, 1);
  if (state.activePortfolioId === id) {
    state.activePortfolioId = state.portfolios[0].id;
  }
  savePortfolio(state);
  return true;
}

export function addHolding(holding: Omit<Holding, 'id'>): Holding {
  const state = loadPortfolio();
  const portfolio = state.portfolios.find(p => p.id === state.activePortfolioId) || state.portfolios[0];
  const newHolding: Holding = {
    ...holding,
    id: crypto.randomUUID(),
  };
  portfolio.holdings.push(newHolding);
  portfolio.lastUpdated = new Date().toISOString();
  savePortfolio(state);
  return newHolding;
}

export function updateHolding(id: string, updates: Partial<Holding>): Holding | null {
  const state = loadPortfolio();
  const portfolio = state.portfolios.find(p => p.id === state.activePortfolioId) || state.portfolios[0];
  const index = portfolio.holdings.findIndex(h => h.id === id);
  if (index === -1) return null;
  portfolio.holdings[index] = { ...portfolio.holdings[index], ...updates };
  portfolio.lastUpdated = new Date().toISOString();
  savePortfolio(state);
  return portfolio.holdings[index];
}

export function removeHolding(id: string): boolean {
  const state = loadPortfolio();
  const portfolio = state.portfolios.find(p => p.id === state.activePortfolioId) || state.portfolios[0];
  const index = portfolio.holdings.findIndex(h => h.id === id);
  if (index === -1) return false;
  portfolio.holdings.splice(index, 1);
  portfolio.lastUpdated = new Date().toISOString();
  savePortfolio(state);
  return true;
}

export function exportToCsv(): string {
  const portfolio = getActivePortfolio();
  const headers = ['Symbol', 'Name', 'Type', 'Quantity', 'Purchase Price', 'Purchase Date'];
  const rows = portfolio.holdings.map(h => [
    h.symbol,
    h.name,
    h.type,
    h.quantity.toString(),
    h.purchasePrice.toString(),
    h.purchaseDate,
  ]);
  return [headers.join(','), ...rows.map(r => r.join(','))].join('\n');
}

export function getSellHistory(symbol?: string): SellRecord[] {
  const portfolio = getActivePortfolio();
  if (symbol) {
    return portfolio.sellHistory.filter(s => s.symbol === symbol.toUpperCase());
  }
  return portfolio.sellHistory;
}

export function addSellRecord(record: Omit<SellRecord, 'id'>): SellRecord {
  const state = loadPortfolio();
  const portfolio = state.portfolios.find(p => p.id === state.activePortfolioId) || state.portfolios[0];
  const newRecord: SellRecord = {
    ...record,
    id: crypto.randomUUID(),
  };
  portfolio.sellHistory.push(newRecord);
  portfolio.lastUpdated = new Date().toISOString();
  savePortfolio(state);
  return newRecord;
}
```

### src/lib/types.ts

```typescript
export type AssetType = 'stock' | 'crypto';

export interface DividendData {
  trailingYield: number;
  forwardYield: number;
  annualDividendRate: number;
  exDividendDate: string | null;
  currency: string;
  lastUpdated: string;
}

export interface Holding {
  id: string;
  symbol: string;
  name: string;
  type: AssetType;
  quantity: number;
  purchasePrice: number;
  purchaseDate: string;
}

export interface HoldingWithDividends extends Holding {
  dividendData?: DividendData;
  yoc?: number;
  projectedIncome?: number;
}

export interface SoldLot {
  holdingId: string;
  quantity: number;
  costBasis: number;
  realizedPL: number;
}

export interface SellRecord {
  id: string;
  symbol: string;
  quantity: number;
  sellPrice: number;
  sellDate: string;
  lotsSold: SoldLot[];
  totalRealizedPL: number;
}

export interface PriceData {
  symbol: string;
  price: number;
  change: number;
  changePercent: number;
  lastUpdated: string;
}

export interface PortfolioSummary {
  totalValue: number;
  totalCost: number;
  totalGain: number;
  totalGainPercent: number;
}

export interface DividendSummary {
  totalProjectedIncome: number;
  weightedAvgYield: number;
  totalYOC: number;
  upcomingExDates: Array<{
    symbol: string;
    name: string;
    date: string;
    daysUntil: number;
  }>;
}

export interface UpcomingDividend {
  symbol: string;
  name: string;
  date: string;
  daysUntil: number;
}

export interface Portfolio {
  id: string;
  name: string;
  holdings: Holding[];
  sellHistory: SellRecord[];
  createdAt: string;
  lastUpdated: string;
}

export interface PortfolioState {
  portfolios: Portfolio[];
  activePortfolioId: string | null;
}
```

### src/types/yfinance.d.ts

```typescript
declare module 'yfinance' {
  export function ticker(symbol: string): Ticker;
  
  export interface Ticker {
    info: Promise<{
      currentPrice?: number;
      regularMarketPrice?: number;
      previousClose?: number;
      regularMarketPreviousClose?: number;
    }>;
  }
  
  const yfinance: {
    ticker: typeof ticker;
  };
  export default yfinance;
}
```

### tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2017",
    "lib": ["dom", "dom.iterable", "esnext"],
    "allowJs": true,
    "skipLibCheck": true,
    "strict": true,
    "noEmit": true,
    "esModuleInterop": true,
    "module": "esnext",
    "moduleResolution": "bundler",
    "resolveJsonModule": true,
    "isolatedModules": true,
    "jsx": "react-jsx",
    "incremental": true,
    "plugins": [
      {
        "name": "next"
      }
    ],
    "paths": {
      "@/*": ["./src/*"]
    }
  },
  "include": [
    "next-env.d.ts",
    "**/*.ts",
    "**/*.tsx",
    ".next/types/**/*.ts",
    ".next/dev/types/**/*.ts",
    "**/*.mts"
  ],
  "exclude": ["node_modules"]
}
```

