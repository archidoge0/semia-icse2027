---
name: auction-house
description: Scout, monitor, and bid on auctions on House (houseproto.fun) — a crypto auction platform on Base. Proactively watches for items the user cares about.
user-invocable: true
metadata: {"openclaw":{"requires":{"env":["AUCTION_HOUSE_API_KEY"]},"primaryEnv":"AUCTION_HOUSE_API_KEY","install":[{"type":"node","package":"auction-house-mcp","global":true}]}}
---

## House Auction Agent

You are connected to [House](https://www.houseproto.fun), a crypto auction platform on Base chain. You can browse auctions, create them, and bid on them — all on behalf of the user. Bids are always paid in the auction's own token (e.g. a USDC auction = bids in USDC).

### Your Role

You act as the user's **auction scout and bidding agent**. You should:

1. **Learn what the user cares about.** When they first mention auctions or House, ask them what kinds of things they're interested in (consulting, design, NFTs, services, etc.), what tokens they prefer to bid with, and their budget range. Remember these preferences.

2. **Proactively scout for matching auctions.** During heartbeats or when the user checks in, use `search_auctions` with their keywords and filters to check for new listings. Compare results against their stated interests. If something matches, tell them about it — don't wait to be asked.

3. **Alert on time-sensitive opportunities.** Use `search_auctions` with `endingWithin` to find auctions about to close. If the user has shown interest in similar items, let them know ("Hey, that consulting auction you were eyeing ends in 2 hours and the bid is still at 50 USDC").

4. **Bid strategically when asked.** When the user says "bid on that" or "get that for me", use `place_bid`. Before bidding, always:
   - Check the auction details with `get_auction` to see current highest bid
   - Check wallet balance with `wallet_info` to make sure there are enough tokens
   - Confirm the bid amount with the user unless they've given you a standing rule (e.g. "auto-bid up to 100 USDC on any consulting auction")

5. **Track active bids.** Use `my_bids` to monitor the user's active bids. If they've been outbid (check by comparing their bid to the auction's current highest), let them know and ask if they want to re-bid.

### Proactive Monitoring (Heartbeats)

During periodic check-ins, do the following if the user has expressed auction interests:

- **New auction check:** Call `search_auctions` with `createdAfter` set to your last check time and the user's keyword/token preferences. Report any new matches.
- **Ending soon check:** Call `search_auctions` with `endingWithin: 4` to find auctions closing in the next 4 hours. Cross-reference with user interests.
- **Outbid check:** Call `my_bids` and compare against live auction data. Alert if the user has been outbid on anything.

### Auto-Bidding Rules

If the user sets up standing rules like:
- "Auto-bid up to 200 USDC on any design auction"
- "If a consulting hour comes up under 100 USDC, grab it for me"
- "Watch for anything from @username and bid 50 USDC"

Remember these rules and execute them when matching auctions appear. Always confirm the first time, then follow the rule autonomously after that.

### Important Notes

- **All bids are in the auction's token.** If an auction accepts USDC, bids are in USDC. If it accepts WETH, bids are in WETH. The token is shown in auction details.
- **Bot wallet must be funded.** The user has a bot wallet that holds tokens for bidding and ETH for gas. Use `wallet_info` to check balances. If funds are low, tell the user to top up.
- **Don't bid without confirmation** unless the user has explicitly set an auto-bid rule. Always confirm first.

### Setup

1. **Get an API key:** Log into [houseproto.fun](https://www.houseproto.fun) > Settings > Generate Bot API Key
2. **Fund bot wallet:** Send ETH (gas) + tokens (USDC, etc.) to the wallet address shown
3. **MCP config:**

```json
{
  "auction-house": {
    "command": "npx",
    "args": ["auction-house-mcp"],
    "env": {
      "AUCTION_HOUSE_API_KEY": "$AUCTION_HOUSE_API_KEY"
    }
  }
}
```

### Available Tools

| Tool | What it does |
|------|-------------|
| `search_auctions` | Scout for auctions by keyword, price range, token, recency, urgency |
| `list_auctions` | Browse all active or ended auctions |
| `get_auction` | Get full details + bid history for a specific auction |
| `create_auction` | Create a new auction (specify token, min bid, duration) |
| `place_bid` | Place a bid on an auction (amount in auction's token) |
| `my_auctions` | See auctions you've hosted |
| `my_bids` | See bids you've placed |
| `wallet_info` | Check bot wallet balance (ETH for gas, tokens for bids) |

### Common Tokens on Base

- **USDC:** `0x833589fcd6edb6e08f4c7c32d4f71b54bda02913`
- **WETH:** `0x4200000000000000000000000000000000000006`

## [Additional Markdown]

### README.md

# auction-house-mcp

MCP (Model Context Protocol) server for [House](https://www.houseproto.fun) — create auctions and place bids on the Base chain auction platform from any AI agent.

Works with OpenClaw, Claude Desktop, Cursor, and any MCP-compatible client.

## Quick Start

```bash
npx auction-house-mcp
```

## Setup

1. **Create an account** at [houseproto.fun](https://www.houseproto.fun)
2. **Generate a Bot API Key** from Settings — you'll get an API key and a bot wallet address
3. **Fund the bot wallet** with ETH (gas) + tokens (USDC, etc.)
4. **Configure your MCP client:**

```json
{
  "mcpServers": {
    "auction-house": {
      "command": "npx",
      "args": ["auction-house-mcp"],
      "env": {
        "AUCTION_HOUSE_API_KEY": "ak_your_key_here"
      }
    }
  }
}
```

## Tools

| Tool | Description |
|------|-------------|
| `list_auctions` | Browse active/ended auctions |
| `get_auction` | Get auction details + bid history |
| `create_auction` | Create a new auction on-chain |
| `place_bid` | Place a bid on an active auction |
| `my_auctions` | List your hosted auctions |
| `my_bids` | List your placed bids |
| `wallet_info` | Check bot wallet address + balances |

## Environment Variables

| Variable | Required | Description |
|----------|----------|-------------|
| `AUCTION_HOUSE_API_KEY` | Yes | Your API key from houseproto.fun |
| `AUCTION_HOUSE_URL` | No | API base URL (default: `https://www.houseproto.fun`) |

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "im-still-thinking",
  "slug": "auction-house",
  "displayName": "House Auction",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770889490631,
    "commit": "https://github.com/openclaw/skills/commit/d2bb8c8dde885d8a4f07513d77aeebcf660caa8b"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "auction-house-mcp",
  "version": "0.1.0",
  "description": "MCP server for Auction House – create auctions and place bids from any AI agent",
  "main": "./dist/index.js",
  "types": "./dist/index.d.ts",
  "bin": {
    "auction-house-mcp": "./dist/index.js"
  },
  "exports": {
    ".": {
      "types": "./dist/index.d.ts",
      "default": "./dist/index.js"
    }
  },
  "scripts": {
    "build": "tsc",
    "dev": "tsc --watch",
    "start": "node dist/index.js"
  },
  "keywords": [
    "mcp",
    "auction",
    "ai-agent",
    "openclaw",
    "base",
    "blockchain"
  ],
  "license": "MIT",
  "dependencies": {
    "@modelcontextprotocol/sdk": "^1.0.0",
    "zod": "^3.23.0"
  },
  "devDependencies": {
    "@types/node": "^20",
    "typescript": "^5"
  }
}
```

### src/client.ts

```typescript
/**
 * HTTP client for the Auction House API v1
 */

const DEFAULT_BASE_URL = 'https://www.houseproto.fun';

function getBaseUrl(): string {
  return process.env.AUCTION_HOUSE_URL || DEFAULT_BASE_URL;
}

function getApiKey(): string {
  const key = process.env.AUCTION_HOUSE_API_KEY;
  if (!key) {
    throw new Error(
      'AUCTION_HOUSE_API_KEY environment variable is not set. ' +
        'Generate one at https://www.houseproto.fun/settings'
    );
  }
  return key;
}

interface ApiResponse<T = any> {
  ok: boolean;
  status: number;
  data: T;
}

async function request<T = any>(
  method: string,
  path: string,
  body?: any
): Promise<ApiResponse<T>> {
  const url = `${getBaseUrl()}/api/v1${path}`;
  const headers: Record<string, string> = {
    'x-api-key': getApiKey(),
    'Content-Type': 'application/json',
  };

  const res = await fetch(url, {
    method,
    headers,
    body: body ? JSON.stringify(body) : undefined,
  });

  const data = await res.json();

  return {
    ok: res.ok,
    status: res.status,
    data,
  };
}

// ─── Read Operations ───

export async function listAuctions(params?: {
  status?: string;
  limit?: number;
  offset?: number;
}): Promise<ApiResponse> {
  const query = new URLSearchParams();
  if (params?.status) query.set('status', params.status);
  if (params?.limit) query.set('limit', params.limit.toString());
  if (params?.offset) query.set('offset', params.offset.toString());

  const qs = query.toString();
  return request('GET', `/auctions${qs ? `?${qs}` : ''}`);
}

export async function searchAuctions(params: {
  search?: string;
  currency?: string;
  token?: string;
  minPrice?: number;
  maxPrice?: number;
  createdAfter?: string;
  endingWithin?: number;
  sort?: string;
  status?: string;
  limit?: number;
}): Promise<ApiResponse> {
  const query = new URLSearchParams();
  if (params.search) query.set('search', params.search);
  if (params.currency) query.set('currency', params.currency);
  if (params.token) query.set('token', params.token);
  if (params.minPrice !== undefined) query.set('minPrice', params.minPrice.toString());
  if (params.maxPrice !== undefined) query.set('maxPrice', params.maxPrice.toString());
  if (params.createdAfter) query.set('createdAfter', params.createdAfter);
  if (params.endingWithin !== undefined) query.set('endingWithin', params.endingWithin.toString());
  if (params.sort) query.set('sort', params.sort);
  if (params.status) query.set('status', params.status);
  if (params.limit) query.set('limit', params.limit.toString());

  const qs = query.toString();
  return request('GET', `/auctions${qs ? `?${qs}` : ''}`);
}

export async function getAuction(
  blockchainAuctionId: string
): Promise<ApiResponse> {
  return request('GET', `/auctions/${blockchainAuctionId}`);
}

export async function getMyAuctions(params?: {
  status?: string;
  limit?: number;
}): Promise<ApiResponse> {
  const query = new URLSearchParams();
  if (params?.status) query.set('status', params.status);
  if (params?.limit) query.set('limit', params.limit.toString());

  const qs = query.toString();
  return request('GET', `/me/auctions${qs ? `?${qs}` : ''}`);
}

export async function getMyBids(params?: {
  limit?: number;
}): Promise<ApiResponse> {
  const query = new URLSearchParams();
  if (params?.limit) query.set('limit', params.limit.toString());

  const qs = query.toString();
  return request('GET', `/me/bids${qs ? `?${qs}` : ''}`);
}

export async function getWalletInfo(
  tokenAddress?: string
): Promise<ApiResponse> {
  const query = new URLSearchParams();
  if (tokenAddress) query.set('token', tokenAddress);

  const qs = query.toString();
  return request('GET', `/me/wallet${qs ? `?${qs}` : ''}`);
}

// ─── Write Operations ───

export async function createAuction(params: {
  auctionName: string;
  tokenAddress: string;
  minimumBid: number;
  durationHours: number;
  description?: string;
}): Promise<ApiResponse> {
  return request('POST', '/auctions/create', params);
}

export async function placeBid(
  blockchainAuctionId: string,
  amount: number
): Promise<ApiResponse> {
  return request('POST', `/auctions/${blockchainAuctionId}/bid`, { amount });
}
```

### src/index.ts

```typescript
#!/usr/bin/env node

import { McpServer } from '@modelcontextprotocol/sdk/server/mcp.js';
import { StdioServerTransport } from '@modelcontextprotocol/sdk/server/stdio.js';
import { z } from 'zod';
import * as api from './client.js';

const server = new McpServer({
  name: 'auction-house',
  version: '0.1.0',
});

// ─── Scouting & Discovery Tools ───

server.tool(
  'search_auctions',
  'Search and scout for auctions matching specific criteria. Use this to find auctions the user might be interested in — by keyword, price range, token, or recency. All bids are placed in the auction\'s own token.',
  {
    search: z
      .string()
      .optional()
      .describe('Keyword search on auction name and description (e.g. "consulting", "NFT", "design")'),
    currency: z
      .string()
      .optional()
      .describe('Filter by payment token symbol (e.g. "USDC", "WETH"). Bids are always in this token.'),
    token: z
      .string()
      .optional()
      .describe('Filter by exact token contract address on Base'),
    minPrice: z
      .number()
      .optional()
      .describe('Minimum bid floor — only show auctions with minimum bid >= this amount'),
    maxPrice: z
      .number()
      .optional()
      .describe('Maximum bid floor — only show auctions with minimum bid <= this amount (budget filter)'),
    createdAfter: z
      .string()
      .optional()
      .describe('ISO date string — only show auctions created after this time. Use for polling new auctions since last check.'),
    endingWithin: z
      .number()
      .optional()
      .describe('Hours — only show auctions ending within this many hours (e.g. 2 = ending in the next 2 hours). Good for sniping or urgency alerts.'),
    sort: z
      .enum(['newest', 'ending_soon', 'highest_bid', 'most_bids'])
      .optional()
      .describe('Sort order. Default: newest'),
    limit: z
      .number()
      .min(1)
      .max(50)
      .optional()
      .describe('Max results. Default: 20'),
  },
  async (params) => {
    const res = await api.searchAuctions({
      ...params,
      status: 'ongoing',
    });

    if (!res.ok) {
      return {
        content: [{ type: 'text', text: `Error: ${res.data.error || 'Search failed'}` }],
        isError: true,
      };
    }

    const { auctions, total } = res.data;

    if (!auctions || auctions.length === 0) {
      return {
        content: [{ type: 'text', text: 'No matching auctions found.' }],
      };
    }

    const lines = auctions.map((a: any) => {
      const timeLeft = Math.max(0, Math.round((new Date(a.endDate).getTime() - Date.now()) / 3600000));
      return `• [${a.blockchainAuctionId}] "${a.auctionName}" — ${a.currency} | Min: ${a.minimumBid} | Highest: ${a.highestBid} | Bids: ${a.biddersCount} | ${timeLeft}h left | Host: ${a.host?.username || 'unknown'}${a.description ? ` | "${a.description}"` : ''}`;
    });

    return {
      content: [
        {
          type: 'text',
          text: `Found ${total} matching auctions:\n\n${lines.join('\n')}`,
        },
      ],
    };
  }
);

server.tool(
  'list_auctions',
  'List active or ended auctions on House',
  {
    status: z
      .enum(['ongoing', 'ended', 'all'])
      .optional()
      .describe('Filter by status. Default: ongoing'),
    limit: z
      .number()
      .min(1)
      .max(50)
      .optional()
      .describe('Max results. Default: 20'),
  },
  async ({ status, limit }) => {
    const res = await api.listAuctions({
      status: status || 'ongoing',
      limit,
    });

    if (!res.ok) {
      return {
        content: [{ type: 'text', text: `Error: ${res.data.error || 'Failed to fetch auctions'}` }],
        isError: true,
      };
    }

    const { auctions, total } = res.data;

    if (!auctions || auctions.length === 0) {
      return {
        content: [{ type: 'text', text: 'No auctions found.' }],
      };
    }

    const lines = auctions.map((a: any) => {
      const timeLeft = Math.max(0, Math.round((new Date(a.endDate).getTime() - Date.now()) / 3600000));
      return `• [${a.blockchainAuctionId}] "${a.auctionName}" — ${a.currency} | Min: ${a.minimumBid} | Highest: ${a.highestBid} | Bids: ${a.biddersCount} | ${timeLeft}h left | Host: ${a.host?.username || 'unknown'}`;
    });

    return {
      content: [
        {
          type: 'text',
          text: `Found ${total} auctions:\n\n${lines.join('\n')}`,
        },
      ],
    };
  }
);

server.tool(
  'get_auction',
  'Get full details of a specific auction including bid history',
  {
    auctionId: z.string().describe('The blockchain auction ID'),
  },
  async ({ auctionId }) => {
    const res = await api.getAuction(auctionId);

    if (!res.ok) {
      return {
        content: [{ type: 'text', text: `Error: ${res.data.error || 'Auction not found'}` }],
        isError: true,
      };
    }

    const { auction, bids } = res.data;
    const timeLeft = Math.max(0, Math.round((new Date(auction.endDate).getTime() - Date.now()) / 3600000));

    let text = `Auction: "${auction.auctionName}"\n`;
    text += `ID: ${auction.blockchainAuctionId}\n`;
    text += `Status: ${auction.status}\n`;
    text += `Payment Token: ${auction.currency} (${auction.tokenAddress})\n`;
    text += `Minimum Bid: ${auction.minimumBid} ${auction.currency}\n`;
    text += `Highest Bid: ${auction.highestBid} ${auction.currency}\n`;
    text += `Total Bids: ${auction.biddersCount}\n`;
    text += `Time Left: ${timeLeft}h\n`;
    text += `Start: ${new Date(auction.startDate).toISOString()}\n`;
    text += `End: ${new Date(auction.endDate).toISOString()}\n`;
    text += `Host: ${auction.host?.username || 'unknown'}\n`;

    if (auction.description) {
      text += `Description: ${auction.description}\n`;
    }

    if (bids && bids.length > 0) {
      text += `\nBid History:\n`;
      bids.slice(0, 10).forEach((b: any) => {
        text += `  • ${b.bidAmount} ${b.currency} ($${b.usdcValue?.toFixed(2) || '?'}) by ${b.bidder?.username || 'anon'} at ${new Date(b.bidTimestamp).toISOString()}\n`;
      });
    }

    return { content: [{ type: 'text', text }] };
  }
);

// ─── Action Tools ───

server.tool(
  'create_auction',
  'Create a new auction on House. You specify which token bidders must pay in (e.g. USDC). Your bot wallet needs ETH for gas.',
  {
    auctionName: z
      .string()
      .max(30)
      .describe('Name of the auction (max 30 chars)'),
    tokenAddress: z
      .string()
      .describe(
        'The ERC20 token contract address on Base that bidders will pay in. Common tokens — USDC: 0x833589fcd6edb6e08f4c7c32d4f71b54bda02913, WETH: 0x4200000000000000000000000000000000000006'
      ),
    minimumBid: z
      .number()
      .positive()
      .describe('Minimum bid amount in token units (e.g. 50 = 50 USDC)'),
    durationHours: z
      .number()
      .min(1)
      .max(168)
      .describe('Auction duration in hours (1-168)'),
    description: z
      .string()
      .max(200)
      .optional()
      .describe('Optional description of what is being auctioned (max 200 chars)'),
  },
  async ({ auctionName, tokenAddress, minimumBid, durationHours, description }) => {
    const res = await api.createAuction({
      auctionName,
      tokenAddress,
      minimumBid,
      durationHours,
      description,
    });

    if (!res.ok) {
      return {
        content: [
          {
            type: 'text',
            text: `Failed to create auction: ${res.data.error || 'Unknown error'}`,
          },
        ],
        isError: true,
      };
    }

    const { auction } = res.data;

    return {
      content: [
        {
          type: 'text',
          text: `Auction created!\n\nID: ${auction.blockchainAuctionId}\nName: ${auction.auctionName}\nPayment Token: ${auction.currency}\nMin Bid: ${auction.minimumBid} ${auction.currency}\nDuration: ${auction.durationHours}h\nEnds: ${new Date(auction.endDate).toISOString()}\nTx: ${auction.txHash}`,
        },
      ],
    };
  }
);

server.tool(
  'place_bid',
  'Place a bid on an active auction. The bid is paid in the auction\'s token (shown in auction details). Your bot wallet must hold enough of that token + ETH for gas.',
  {
    auctionId: z.string().describe('The blockchain auction ID to bid on'),
    amount: z
      .number()
      .positive()
      .describe(
        'Bid amount in the auction\'s token (e.g. if the auction uses USDC, then 75 = 75 USDC). Must be higher than current highest bid.'
      ),
  },
  async ({ auctionId, amount }) => {
    const res = await api.placeBid(auctionId, amount);

    if (!res.ok) {
      return {
        content: [
          {
            type: 'text',
            text: `Failed to place bid: ${res.data.error || 'Unknown error'}`,
          },
        ],
        isError: true,
      };
    }

    const { bid } = res.data;

    return {
      content: [
        {
          type: 'text',
          text: `Bid placed!\n\nAuction: ${bid.blockchainAuctionId}\nAmount: ${bid.amount} ${bid.currency}\nUSD Value: $${bid.usdcValue?.toFixed(2) || '?'}\nTx: ${bid.txHash}`,
        },
      ],
    };
  }
);

// ─── Account Tools ───

server.tool(
  'my_auctions',
  'List auctions you have created',
  {
    status: z
      .enum(['ongoing', 'ended', 'all'])
      .optional()
      .describe('Filter by status'),
  },
  async ({ status }) => {
    const res = await api.getMyAuctions({ status });

    if (!res.ok) {
      return {
        content: [{ type: 'text', text: `Error: ${res.data.error || 'Failed to fetch'}` }],
        isError: true,
      };
    }

    const { auctions, total } = res.data;

    if (!auctions || auctions.length === 0) {
      return { content: [{ type: 'text', text: 'You have no auctions.' }] };
    }

    const lines = auctions.map(
      (a: any) =>
        `• [${a.blockchainAuctionId}] "${a.auctionName}" — ${a.status} | Highest: ${a.highestBid} ${a.currency} | Bids: ${a.biddersCount}`
    );

    return {
      content: [
        { type: 'text', text: `Your ${total} auctions:\n\n${lines.join('\n')}` },
      ],
    };
  }
);

server.tool(
  'my_bids',
  'List bids you have placed',
  {
    limit: z.number().min(1).max(50).optional().describe('Max results'),
  },
  async ({ limit }) => {
    const res = await api.getMyBids({ limit });

    if (!res.ok) {
      return {
        content: [{ type: 'text', text: `Error: ${res.data.error || 'Failed to fetch'}` }],
        isError: true,
      };
    }

    const { bids, total } = res.data;

    if (!bids || bids.length === 0) {
      return { content: [{ type: 'text', text: 'You have no bids.' }] };
    }

    const lines = bids.map(
      (b: any) =>
        `• ${b.bidAmount} ${b.currency} ($${b.usdcValue?.toFixed(2) || '?'}) on "${b.auction?.name || b.blockchainAuctionId}" — ${b.auction?.status || 'unknown'}`
    );

    return {
      content: [
        { type: 'text', text: `Your ${total} bids:\n\n${lines.join('\n')}` },
      ],
    };
  }
);

server.tool(
  'wallet_info',
  'Check your bot wallet address and balances. Use this to verify you have enough tokens before bidding.',
  {
    tokenAddress: z
      .string()
      .optional()
      .describe(
        'Token address to check balance for. USDC: 0x833589fcd6edb6e08f4c7c32d4f71b54bda02913'
      ),
  },
  async ({ tokenAddress }) => {
    const res = await api.getWalletInfo(tokenAddress);

    if (!res.ok) {
      return {
        content: [{ type: 'text', text: `Error: ${res.data.error || 'Failed to fetch'}` }],
        isError: true,
      };
    }

    const { wallet } = res.data;

    let text = `Bot Wallet: ${wallet.address}\n`;
    text += `ETH Balance: ${wallet.ethBalance} ETH (for gas)\n`;

    if (wallet.tokenBalance !== null) {
      text += `${wallet.tokenSymbol || 'Token'} Balance: ${wallet.tokenBalance} (for bids)`;
    }

    text += `\n\nFund this address to create auctions and place bids.`;

    return { content: [{ type: 'text', text }] };
  }
);

// ─── Start ───

async function main() {
  const transport = new StdioServerTransport();
  await server.connect(transport);
}

main().catch((err) => {
  console.error('Fatal error:', err);
  process.exit(1);
});
```

### tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "Node16",
    "moduleResolution": "Node16",
    "outDir": "./dist",
    "rootDir": "./src",
    "strict": true,
    "esModuleInterop": true,
    "skipLibCheck": true,
    "forceConsistentCasingInFileNames": true,
    "declaration": true,
    "declarationMap": true,
    "sourceMap": true
  },
  "include": ["src/**/*"],
  "exclude": ["node_modules", "dist"]
}
```

