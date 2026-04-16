---
name: tellermcp-mcp
description: Expose the Teller delta-neutral + lending Model Context Protocol server. Use this when you need to install, run, or update the Tellermcp MCP backend so agents can fetch opportunities, borrow terms, and on-chain tx builders for Teller.
---

# Tellermcp MCP Skill

## Overview
This skill bundles a ready-to-run MCP server (`scripts/tellermcp-server/`) that surfaces Teller delta-neutral arbitrage data, borrow pool discovery, loan terms, borrow transaction builders, and repayment helpers. Load this skill whenever you must:
- Deploy or modify the Tellermcp MCP server
- Re-run `npm install`, build, or tests for the server
- Register Tellermcp with mcporter/OpenClaw so agents can hit the Teller APIs via MCP tools

## Quick Start
1. `cd scripts/tellermcp-server`
2. `npm install`
3. (Optional) Configure env vars:
   - `TELLER_API_BASE_URL` (defaults to `https://delta-neutral-api.teller.org`)
   - `TELLER_API_TIMEOUT_MS` (defaults to `15000` ms)
4. `npm run build` → TypeScript type-check.
5. `npm start` → launches `tellermcp` MCP server over stdio.

## Repo Layout (`scripts/tellermcp-server/`)
- `package.json` / `package-lock.json` – Node 20+ project metadata
- `tsconfig.json` – ES2022/ESNext build targets
- `src/client.ts` – Typed Teller REST client (fetch wrapper + filters)
- `src/types.ts` – TypeScript interfaces for all Teller responses
- `src/index.ts` – MCP server wiring (McpServer + StdioServerTransport) registering tools:
  1. `get-delta-neutral-opportunities`
  2. `get-borrow-pools`
  3. `get-borrow-terms`
  4. `build-borrow-transactions`
  5. `get-wallet-loans`
  6. `build-repay-transactions`

Each tool returns: short text summary + `structuredContent.payload` containing the raw JSON for downstream automation.

## Runbook
### Installing dependencies
```bash
cd scripts/tellermcp-server
npm install
```
The project intentionally omits `node_modules/` & `dist/`; `npm install` and `npm run build` regenerate them.

### Local testing
- `npm run build` → TypeScript compile.
- `npm start` → STDIO MCP server. Use `gh pr checks` or `npm test` (placeholder) if additional tests are added later.

### Registering with mcporter / OpenClaw
Add an entry to your `mcporter` (or agent transport) config:
```jsonc
{
  "name": "tellermcp",
  "command": "npm",
  "args": ["start"],
  "cwd": "/absolute/path/to/scripts/tellermcp-server"
}
```
Once mcporter restarts, Codex agents can invoke the six Teller tools directly.

### Deploying updates
1. Edit TypeScript files inside `src/`.
2. `npm run build` locally.
3. Commit + push via GitHub skill (if syncing to `teller-protocol/teller-mcp`).
4. Restart the mcporter process pointing at this repo to pick up changes.

## References
- [references/delta-neutral-api.md](references/delta-neutral-api.md) – condensed Teller API cheat sheet (endpoints, params, caching behavior). Load when you need exact REST contract details.

## Packaging This Skill
When ready to ship a `.skill` bundle:
```bash
python3 /usr/local/lib/node_modules/openclaw/skills/skill-creator/scripts/package_skill.py /data/workspace/skills/tellermcp-mcp
```
The packager validates SKILL.md + resources and emits `tellermcp-mcp.skill` (zip) for distribution.

## [Additional Markdown]

### references/delta-neutral-api.md

# Teller Delta-Neutral + Lending API Cheat Sheet

Source: https://registry.scalar.com/@teller/apis/delta-neutral/latest

## Base URLs
- Production: `https://delta-neutral-api.teller.org`
- Local dev: `http://localhost:3000`

## Endpoints

### 1. `GET /perps/delta-neutral`
- Returns best delta-neutral arbitrage opportunities by `(chainId, coin)`.
- Key fields: `borrowAprPct`, `fundingAprYearlyPct`, `netAprPct`, `principalAvailableUsd`, `allPlatforms[]`.
- Cached for ~2 minutes.
- Use to decide which pool + perp venue combination yields positive net APR (borrow cost vs. negative perp funding).

### 2. `GET /borrow/general`
- Lists every Teller borrow pool.
- Filters: `chainId`, `collateral_token_address`, `borrow_token_address`, `pool_address`, `ttl`.
- Response includes enrichment: collateral ratio, principal available, marketplace fees, payment cycle.
- Cached ~30 minutes.

### 3. `GET /borrow-terms`
- Calculates how much a given wallet can borrow from a specific pool/collateral pair.
- Required params: `wallet`, `chainId`, `collateralToken`, `poolAddress`.
- Output: `maxBorrowUsd`, `ltvPct`, `principalAvailableUsd`, collateral balances, rates.

### 4. `GET /borrow-tx`
- Builds the on-chain transaction list needed to borrow (token approval, forwarder approval, commitment accept).
- Required params: `walletAddress`, `collateralTokenAddress`, `chainId`, `poolAddress`, `collateralAmount`, `principalAmount`.
- Optional `loanDuration` (seconds).
- Use results directly as calldata for sequential submission.

### 5. `GET /loans/get-all`
- Pulls the borrower’s complete loan list from the Teller subgraph.
- Params: `walletAddress`, `chainId`.
- Includes status, principal, APR, schedule, collateral info.

### 6. `GET /loans/repay-tx`
- Generates approval + repay transactions for full or partial repayment.
- Params: `bidId`, `chainId`, `walletAddress`, optional `amount`.
- Response matches `borrow-tx` structure: `transactions[]`, `summary` (repayment amount, lending token, etc.).

### Helper Notes
- All addresses should be 0x-prefixed, checksummed/lowercase; API normalizes but best to send canonical form.
- Amount fields for tx builder endpoints expect base units (wei, smallest token unit). Format as decimal strings.
- Errors typically return `{ "ok": false, "error": "message" }` with HTTP 4xx/5xx codes.

### scripts/tellermcp-server/README.md

# tellermcp

An MCP (Model Context Protocol) server that lets agents pull Teller delta-neutral opportunities, borrow pool data, loan terms, and the on-chain transactions needed to borrow or repay directly from Teller's public Delta-Neutral API.

## Features

- 🔍 **Delta-neutral scanner** – surfaces opportunities filtered by chain, asset, minimum net APR, and hard limits.
- 🏦 **Borrow pool discovery** – lists every active Teller lending pool with optional chain/token filters.
- 📐 **Per-wallet borrow terms** – computes LTV, available principal, and max borrowable USD for any wallet/pool pairing.
- 🧾 **Borrow transaction builder** – returns the full set of encoded transactions (approvals + borrow call) ready to submit on-chain.
- 📊 **Loan portfolio view** – fetches all Teller loans tied to a wallet + chain.
- 💸 **Repay helper** – builds repayment approvals + repay transactions for full or partial paydowns.

Each tool returns a short text summary plus structured JSON under `structuredContent.payload`, so consuming agents get machine-usable data without extra parsing.

## Project layout

```
agents/tellermcp/
├── README.md              # this file
├── package.json           # npm metadata + scripts
├── tsconfig.json          # TypeScript config
└── src/
    ├── index.ts           # MCP server wiring + tool registration
    ├── client.ts          # typed Teller API client
    └── types.ts           # response interfaces used by the client
```

## Requirements

- Node.js 20+ (Node 22.22.0 is available in this workspace)
- npm (ships with Node)
- Internet access to `https://delta-neutral-api.teller.org`

## Setup & usage

```bash
cd agents/tellermcp
npm install           # already run, but safe to repeat
npm run build         # optional: type-check
npm start             # launches the MCP server over stdio
```

`npm start` runs `tsx src/index.ts`, which starts an `McpServer` using `StdioServerTransport`. Point any MCP-compatible agent (e.g., mcporter/OpenClaw) at this command to expose the tools.

### Environment variables

| Variable | Default | Purpose |
| --- | --- | --- |
| `TELLER_API_BASE_URL` | `https://delta-neutral-api.teller.org` | Override for self-hosted instances or local mocks |
| `TELLER_API_TIMEOUT_MS` | `15000` | Per-request timeout for Teller API calls (ms) |

## Available tools

| Tool name | What it does | Key inputs |
| --- | --- | --- |
| `get-delta-neutral-opportunities` | Returns filtered delta-neutral arb opportunities. | `chainId`, `coin`, `limit`, `minNetAprPct` (all optional) |
| `get-borrow-pools` | Lists Teller borrow pools with optional filters. | `chainId`, `collateralTokenAddress`, `borrowTokenAddress`, `poolAddress`, `ttl` |
| `get-borrow-terms` | Computes borrow capacity for a wallet + pool. | `wallet`, `chainId`, `collateralToken`, `poolAddress` |
| `build-borrow-transactions` | Generates encoded transactions required to borrow. | `walletAddress`, `collateralTokenAddress`, `chainId`, `poolAddress`, `collateralAmount`, `principalAmount`, `loanDuration` |
| `get-wallet-loans` | Pulls all Teller loans for a wallet. | `walletAddress`, `chainId` |
| `build-repay-transactions` | Builds repayment approval + repay calls. | `bidId`, `chainId`, `walletAddress`, `amount` (optional for partial) |

Every address input is validated (checksummed or lowercase) before hitting the Teller API, and all numeric inputs are sanity-checked.

## Integrating with OpenClaw / mcporter

Add a transport entry that spawns this server via stdio, for example:

```jsonc
{
  "name": "tellermcp",
  "command": "npm",
  "args": ["start"],
  "cwd": "/data/workspace/agents/tellermcp"
}
```

Once registered, the `tellermcp` agent exposes the six tools above to any Codex/OpenClaw session.

## Next steps

- Wire authentication if Teller ships private endpoints.
- Cache hot endpoints (e.g., `/perps/delta-neutral`) if rate limits become tight.
- Extend with rollover tooling once the API exposes builder endpoints.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "rbcp18",
  "slug": "teller-borrow",
  "displayName": "Teller MCP – Borrow USDC & Altcoins (no margin calls)",
  "latest": {
    "version": "0.2.2",
    "publishedAt": 1771208787686,
    "commit": "https://github.com/openclaw/skills/commit/7d964acc74355522ea284831900d917f27800314"
  },
  "history": [
    {
      "version": "0.2.1",
      "publishedAt": 1771208126268,
      "commit": "https://github.com/openclaw/skills/commit/a39c41f961c2a1bcbff7e33913c0b263985004ae"
    },
    {
      "version": "0.2.0",
      "publishedAt": 1771206861579,
      "commit": "https://github.com/openclaw/skills/commit/79fdfcd9fc67119add94785bc28136f8c071e554"
    }
  ]
}
```

### scripts/tellermcp-server/package.json

```json
{
  "name": "tellermcp",
  "version": "1.0.0",
  "description": "Model Context Protocol server exposing Teller delta-neutral and lending APIs",
  "type": "module",
  "scripts": {
    "start": "tsx src/index.ts",
    "dev": "tsx watch src/index.ts",
    "build": "tsc -p ."
  },
  "keywords": ["teller", "mcp", "delta-neutral", "lending"],
  "author": "",
  "license": "MIT",
  "dependencies": {
    "@modelcontextprotocol/sdk": "^1.26.0",
    "zod": "^4.3.6"
  },
  "devDependencies": {
    "@types/node": "^25.2.3",
    "tsx": "^4.21.0",
    "typescript": "^5.9.3"
  }
}
```

### scripts/tellermcp-server/src/client.ts

```typescript
import type {
  BorrowGeneralResponse,
  BorrowTerms,
  BorrowTransactionsResponse,
  DeltaNeutralOpportunityResponse,
  LoansResponse,
  RepayTransactionsResponse
} from './types.js';

export interface TellerApiClientOptions {
  baseUrl?: string;
  timeoutMs?: number;
}

const DEFAULT_BASE_URL = process.env.TELLER_API_BASE_URL?.trim() || 'https://delta-neutral-api.teller.org';
const DEFAULT_TIMEOUT_MS = Number(process.env.TELLER_API_TIMEOUT_MS ?? 15_000);

export class TellerApiClient {
  private readonly baseUrl: string;
  private readonly timeoutMs: number;

  constructor(options: TellerApiClientOptions = {}) {
    this.baseUrl = options.baseUrl ?? DEFAULT_BASE_URL;
    this.timeoutMs = options.timeoutMs ?? DEFAULT_TIMEOUT_MS;
  }

  async getDeltaNeutralOpportunities(params?: { chainId?: number; coin?: string; limit?: number; minNetAprPct?: number }): Promise<DeltaNeutralOpportunityResponse> {
    const response = await this.request<DeltaNeutralOpportunityResponse>('/perps/delta-neutral');

    const filtered = response.opportunities.filter(opportunity => {
      const matchesChain = params?.chainId ? opportunity.chainId === params.chainId : true;
      const matchesCoin = params?.coin ? opportunity.coin.toLowerCase() === params.coin.toLowerCase() : true;
      const matchesApr = params?.minNetAprPct !== undefined ? opportunity.netAprPct >= params.minNetAprPct : true;
      return matchesChain && matchesCoin && matchesApr;
    });

    const limited = params?.limit ? filtered.slice(0, params.limit) : filtered;

    return {
      ...response,
      count: limited.length,
      opportunities: limited
    };
  }

  getBorrowPools(query?: {
    chainId?: number;
    collateralTokenAddress?: string;
    borrowTokenAddress?: string;
    poolAddress?: string;
    ttl?: number;
  }): Promise<BorrowGeneralResponse> {
    return this.request<BorrowGeneralResponse>('/borrow/general', {
      chainId: query?.chainId,
      collateral_token_address: query?.collateralTokenAddress,
      borrow_token_address: query?.borrowTokenAddress,
      pool_address: query?.poolAddress,
      ttl: query?.ttl
    });
  }

  getBorrowTerms(params: { wallet: string; chainId: number; collateralToken: string; poolAddress: string }): Promise<BorrowTerms> {
    return this.request<BorrowTerms>('/borrow-terms', {
      wallet: params.wallet,
      chainId: params.chainId,
      collateralToken: params.collateralToken,
      poolAddress: params.poolAddress
    });
  }

  getBorrowTransactions(params: {
    walletAddress: string;
    collateralTokenAddress: string;
    chainId: number;
    poolAddress: string;
    collateralAmount: string;
    principalAmount: string;
    loanDuration?: number;
  }): Promise<BorrowTransactionsResponse> {
    return this.request<BorrowTransactionsResponse>('/borrow-tx', {
      walletAddress: params.walletAddress,
      collateralTokenAddress: params.collateralTokenAddress,
      chainId: params.chainId,
      poolAddress: params.poolAddress,
      collateralAmount: params.collateralAmount,
      principalAmount: params.principalAmount,
      loanDuration: params.loanDuration
    });
  }

  getLoans(params: { walletAddress: string; chainId: number }): Promise<LoansResponse> {
    return this.request<LoansResponse>('/loans/get-all', {
      walletAddress: params.walletAddress,
      chainId: params.chainId
    });
  }

  getRepayTransactions(params: { bidId: number; chainId: number; walletAddress: string; amount?: string }): Promise<RepayTransactionsResponse> {
    return this.request<RepayTransactionsResponse>('/loans/repay-tx', {
      bidId: params.bidId,
      chainId: params.chainId,
      walletAddress: params.walletAddress,
      amount: params.amount
    });
  }

  private async request<T>(path: string, query?: Record<string, string | number | boolean | undefined>): Promise<T> {
    const url = new URL(path, this.baseUrl);
    if (query) {
      for (const [key, value] of Object.entries(query)) {
        if (value === undefined || value === null || value === '') continue;
        url.searchParams.set(key, String(value));
      }
    }

    const controller = new AbortController();
    const timeout = setTimeout(() => controller.abort(), this.timeoutMs);

    try {
      const response = await fetch(url, {
        signal: controller.signal,
        headers: {
          'accept': 'application/json'
        }
      });

      if (!response.ok) {
        const body = await response.text();
        throw new Error(`Request failed with ${response.status}: ${body}`);
      }

      return (await response.json()) as T;
    } catch (error) {
      if ((error as Error).name === 'AbortError') {
        throw new Error(`Request timed out after ${this.timeoutMs}ms`);
      }
      throw error;
    } finally {
      clearTimeout(timeout);
    }
  }
}
```

### scripts/tellermcp-server/src/index.ts

```typescript
import { McpServer } from '@modelcontextprotocol/sdk/server/mcp.js';
import { StdioServerTransport } from '@modelcontextprotocol/sdk/server/stdio.js';
import * as z from 'zod';
import { TellerApiClient } from './client.js';

const server = new McpServer({
  name: 'tellermcp',
  version: '0.1.0',
  description: 'Expose Teller delta-neutral and lending workflows via MCP tools'
});

const client = new TellerApiClient();

const jsonResponse = (summary: string, data: unknown) => ({
  content: [
    {
      type: 'text' as const,
      text: summary
    }
  ],
  structuredContent: {
    payload: data
  }
});

server.registerTool(
  'get-delta-neutral-opportunities',
  {
    description: 'List delta-neutral arbitrage opportunities from Teller perps endpoint',
    inputSchema: z
      .object({
        chainId: z
          .number()
          .describe('Chain ID to filter opportunities')
          .int()
          .positive()
          .optional(),
        coin: z
          .string()
          .describe('Token symbol to filter (e.g., ETH, ARB)')
          .trim()
          .transform(value => value.toUpperCase())
          .optional(),
        limit: z
          .number()
          .describe('Maximum number of opportunities to return')
          .int()
          .min(1)
          .max(50)
          .optional(),
        minNetAprPct: z
          .number()
          .describe('Minimum net APR percentage to include')
          .optional()
      })
      .optional()
  },
  async input => {
    const data = await client.getDeltaNeutralOpportunities({
      chainId: input?.chainId,
      coin: input?.coin,
      limit: input?.limit,
      minNetAprPct: input?.minNetAprPct
    });
    const count = data.count ?? data.opportunities.length;
    return jsonResponse(`Returned ${count} delta-neutral opportunit${count === 1 ? 'y' : 'ies'}.`, data);
  }
);

server.registerTool(
  'get-borrow-pools',
  {
    description: 'Get Teller borrow pools with optional filters',
    inputSchema: z
      .object({
        chainId: z.number().int().positive().optional(),
        collateralTokenAddress: z
          .string()
          .trim()
          .regex(/^0x[a-fA-F0-9]{40}$/u, 'Must be a valid address')
          .optional(),
        borrowTokenAddress: z
          .string()
          .trim()
          .regex(/^0x[a-fA-F0-9]{40}$/u, 'Must be a valid address')
          .optional(),
        poolAddress: z
          .string()
          .trim()
          .regex(/^0x[a-fA-F0-9]{40}$/u, 'Must be a valid address')
          .optional(),
        ttl: z
          .number()
          .describe('Cache TTL override in seconds')
          .int()
          .min(60)
          .max(86_400)
          .optional()
      })
      .optional()
  },
  async input => {
    const data = await client.getBorrowPools({
      chainId: input?.chainId,
      collateralTokenAddress: input?.collateralTokenAddress,
      borrowTokenAddress: input?.borrowTokenAddress,
      poolAddress: input?.poolAddress,
      ttl: input?.ttl
    });
    return jsonResponse(`Returned ${data.count} borrow pool${data.count === 1 ? '' : 's'}.`, data);
  }
);

server.registerTool(
  'get-borrow-terms',
  {
    description: 'Calculate borrow terms for a specific wallet, collateral token, and pool',
    inputSchema: z.object({
      wallet: z
        .string()
        .trim()
        .regex(/^0x[a-fA-F0-9]{40}$/u, 'Wallet must be a valid address'),
      chainId: z.number().int().positive(),
      collateralToken: z
        .string()
        .trim()
        .regex(/^0x[a-fA-F0-9]{40}$/u, 'Collateral token must be a valid address'),
      poolAddress: z
        .string()
        .trim()
        .regex(/^0x[a-fA-F0-9]{40}$/u, 'Pool address must be valid')
    })
  },
  async ({ wallet, chainId, collateralToken, poolAddress }) => {
    const data = await client.getBorrowTerms({ wallet, chainId, collateralToken, poolAddress });
    const maxUsd = typeof data.maxBorrowUsd === 'number' ? data.maxBorrowUsd.toFixed(2) : 'unknown';
    return jsonResponse(`Borrow terms ready — est. max borrow ${maxUsd} USD.`, data);
  }
);

server.registerTool(
  'build-borrow-transactions',
  {
    description: 'Return encoded transactions required to borrow from a Teller pool',
    inputSchema: z.object({
      walletAddress: z
        .string()
        .trim()
        .regex(/^0x[a-fA-F0-9]{40}$/u, 'Wallet must be a valid address'),
      collateralTokenAddress: z
        .string()
        .trim()
        .regex(/^0x[a-fA-F0-9]{40}$/u, 'Collateral token must be valid'),
      chainId: z.number().int().positive(),
      poolAddress: z
        .string()
        .trim()
        .regex(/^0x[a-fA-F0-9]{40}$/u, 'Pool address must be valid'),
      collateralAmount: z
        .string()
        .min(1, 'Provide the collateral amount in wei/base units'),
      principalAmount: z
        .string()
        .min(1, 'Provide the principal amount in wei/base units'),
      loanDuration: z
        .number()
        .describe('Loan duration in seconds (defaults to 30 days if omitted)')
        .int()
        .positive()
        .optional()
    })
  },
  async input => {
    const data = await client.getBorrowTransactions(input);
    return jsonResponse(
      `Prepared ${data.summary.totalTransactions} borrow transaction${data.summary.totalTransactions === 1 ? '' : 's'}.`,
      data
    );
  }
);

server.registerTool(
  'get-wallet-loans',
  {
    description: 'List active and historical Teller loans for a wallet',
    inputSchema: z.object({
      walletAddress: z
        .string()
        .trim()
        .regex(/^0x[a-fA-F0-9]{40}$/u, 'Wallet must be a valid address'),
      chainId: z.number().int().positive()
    })
  },
  async ({ walletAddress, chainId }) => {
    const data = await client.getLoans({ walletAddress, chainId });
    return jsonResponse(`Found ${data.count} loan${data.count === 1 ? '' : 's'} for this wallet.`, data);
  }
);

server.registerTool(
  'build-repay-transactions',
  {
    description: 'Build repayment approval + repay transactions for a Teller loan',
    inputSchema: z.object({
      bidId: z.number().int().nonnegative(),
      chainId: z.number().int().positive(),
      walletAddress: z
        .string()
        .trim()
        .regex(/^0x[a-fA-F0-9]{40}$/u, 'Wallet must be a valid address'),
      amount: z
        .string()
        .min(1, 'Optional partial repayment amount in wei')
        .optional()
    })
  },
  async ({ bidId, chainId, walletAddress, amount }) => {
    const data = await client.getRepayTransactions({ bidId, chainId, walletAddress, amount });
    const detail = data.summary.isFullRepayment ? 'full repayment' : 'partial repayment';
    return jsonResponse(`Prepared ${detail} transactions for loan #${data.summary.loanId}.`, data);
  }
);

async function main() {
  const transport = new StdioServerTransport();
  await server.connect(transport);
  console.error('tellermcp MCP server listening on stdio');
}

main().catch(error => {
  console.error('tellermcp server error:', error);
  process.exit(1);
});
```

### scripts/tellermcp-server/src/types.ts

```typescript
export interface DeltaNeutralOpportunityResponse {
  ok: boolean;
  asOf: string;
  count: number;
  opportunities: DeltaNeutralOpportunity[];
}

export interface DeltaNeutralOpportunity {
  chainId: number;
  coin: string;
  poolAddress: string;
  platformUrl: string;
  platformLogo?: string | null;
  fundingAprYearlyPct: number;
  fundingAprAbsPct: number;
  borrowAprPct: number;
  borrowFeePct: {
    marketplaceFeePct: number;
    protocolFeePct: number;
    totalBorrowFeePct: number;
  };
  netAprPct: number;
  principalAvailable: string;
  principalAvailableUsd: number;
  allPlatforms: PlatformFundingData[];
  raw?: unknown;
}

export interface PlatformFundingData {
  platformUrl: string;
  platformLogo?: string | null;
  fundingAprYearlyPct: number;
  fundingAprAbsPct: number;
  fundingRate8h?: number | null;
  fundingRateHourly?: number | null;
  oraclePx?: number | null;
  openInterest?: number | null;
}

export interface BorrowGeneralResponse {
  updated_at: number;
  ttl_ms: number;
  count: number;
  filters: Record<string, unknown>;
  results: BorrowPool[];
}

export interface BorrowPool {
  chainId: number;
  pool_address: string;
  collateral_token_address: string;
  collateral_token_symbol: string;
  borrow_token_address: string;
  borrow_token_symbol: string;
  active: boolean;
  isV2?: boolean;
  enrichment?: {
    marketId?: number;
    marketplaceFeePercent?: number | null;
    paymentCycleDuration?: number | null;
    collateralRatioBps?: number;
    collateralRatioPct?: number;
    principalToken?: string;
    principalTokenDecimals?: number;
    minInterestRateBps?: number;
    minInterestRatePct?: number;
    principalAvailableRaw?: string;
    principalAvailable?: number;
    principalAvailableUsd?: number | null;
  };
  enrichmentError?: string;
}

export interface BorrowTerms {
  wallet: string;
  chainId: number;
  collateralToken: string;
  collateralTokenSymbol: string;
  poolAddress: string;
  borrowToken: string;
  borrowTokenSymbol: string;
  collateralWalletBalance?: number;
  collateralWalletBalanceUsd?: number | null;
  collateralSuppliedTokens?: number;
  collateralSuppliedUsd?: number;
  collateralTotalUsd?: number;
  ltvPct?: number;
  collateralRatioPct?: number;
  collateralRatioBps?: number;
  minInterestRatePct?: number;
  minInterestRateBps?: number;
  marketplaceFeePercent?: number;
  paymentCycleDuration?: number;
  paymentCycleDurationYears?: number;
  termInterestPct?: number;
  aprPct?: number;
  principalAvailable?: string;
  principalAvailableUsd?: number;
  maxBorrowByCollateral?: number;
  maxBorrowUsd?: number;
  maxCollateralNeededUsd?: number;
  maxCollateralAmount?: number | null;
  collateralPrice?: number | null;
  marketId?: string;
  principalToken?: string;
  principalTokenDecimals?: number;
  isV2?: boolean;
  poolVersion?: string;
  error?: string;
}

export interface BorrowTransactionsResponse {
  transactions: Array<{
    to: string;
    data: string;
    functionName: string;
    args: Array<string | number>;
    description: string;
    value: string;
  }>;
  summary: {
    totalTransactions: number;
    needsApproval: boolean;
    needsForwarderApproval: boolean;
    needsZeroAllowance: boolean;
    [key: string]: unknown;
  };
}

export interface LoansResponse {
  walletAddress: string;
  chainId: number;
  count: number;
  loans: Loan[];
}

export interface Loan {
  bidId: string;
  borrowerAddress: string;
  lenderAddress: string;
  lendingTokenAddress: string;
  principal: string;
  status: string;
  apr?: string;
  loanDuration?: string;
  paymentCycle?: string;
  paymentCycleAmount?: string;
  acceptedTimestamp?: string;
  nextDueDate?: string;
  collateral?: unknown;
  marketplace?: unknown;
  [key: string]: unknown;
}

export interface RepayTransactionsResponse {
  transactions: Array<{
    to: string;
    data: string;
    functionName: string;
    args: Array<string | number>;
    description: string;
    value: string;
  }>;
  summary: {
    totalTransactions: number;
    loanId: number;
    repaymentAmount: string;
    isFullRepayment: boolean;
    lendingToken?: string;
    [key: string]: unknown;
  };
}
```

### scripts/tellermcp-server/tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "ESNext",
    "moduleResolution": "Node",
    "esModuleInterop": true,
    "forceConsistentCasingInFileNames": true,
    "skipLibCheck": true,
    "strict": true,
    "resolveJsonModule": true,
    "outDir": "dist",
    "types": ["node"]
  },
  "include": ["src"]
}
```

