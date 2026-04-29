---
name: twit-mcp
description: Real-time X/Twitter data via x402 micropayments. Look up users, fetch tweets, search the full archive — pay per request in USDC on Base. No API keys required.
version: 1.0.0
homepage: https://twit.sh
metadata:
  openclaw:
    requires:
      env: [WALLET_PRIVATE_KEY]
      bins: [npx]
    primaryEnv: WALLET_PRIVATE_KEY
    emoji: 🐦
    install:
      - kind: node
        package: twit-mcp
        bins: [twit-mcp]
---

# twit-mcp

Real-time X/Twitter data for AI agents, powered by [x402](https://x402.org) micropayments. Each tool call costs $0.0025–$0.01 USDC, paid automatically from your wallet on Base. No API key required.

## Setup

Set your wallet private key in OpenClaw's environment settings:

```
WALLET_PRIVATE_KEY=0xYourPrivateKeyHere
```

> Use a dedicated wallet with minimal funds. Do not use your main wallet.

Then add to your `mcp.json`:

```json
{
  "mcpServers": {
    "twit": {
      "command": "npx",
      "args": ["-y", "twit-mcp"],
      "env": {
        "WALLET_PRIVATE_KEY": "${WALLET_PRIVATE_KEY}"
      }
    }
  }
}
```

## Available Tools

### Users

| Tool | Description | Price |
|------|-------------|-------|
| `get_user_by_username` | Get a user profile by username | $0.005 USDC |
| `get_user_by_id` | Get a user profile by numeric ID | $0.005 USDC |
| `search_users` | Search users by keyword (paginated) | $0.01 USDC |
| `get_user_followers` | Get a user's followers (paginated) | $0.01 USDC |
| `get_user_following` | Get accounts a user follows (paginated) | $0.01 USDC |
| `get_users` | Bulk lookup up to 50 users | $0.01 USDC |

### Tweets

| Tool | Description | Price |
|------|-------------|-------|
| `get_tweet_by_id` | Get a tweet by its ID | $0.0025 USDC |
| `get_user_tweets` | Get a user's recent tweets (paginated) | $0.01 USDC |
| `search_tweets` | Full-archive tweet search with filters | $0.01 USDC |
| `get_tweets` | Bulk lookup up to 50 tweets | $0.01 USDC |

## Usage Examples

```
Get me the latest tweets from @elonmusk about doge
```

```
Look up the Twitter profile of vitalik.eth
```

```
Search for tweets from @sama since 2025-01-01 mentioning Claude
```

```
How many followers does @jack have?
```

## How Payments Work

Each tool call makes an HTTP request to `x402.twit.sh`. The server responds with `402 Payment Required`. The MCP server signs a USDC payment locally using your `WALLET_PRIVATE_KEY` and retries — all automatically, in one round-trip. Your key never leaves your machine.

## Links

- [twit.sh](https://twit.sh) — API reference and pricing
- [npm: twit-mcp](https://www.npmjs.com/package/twit-mcp)
- [x402.org](https://x402.org) — payment protocol docs

## [Additional Markdown]

### README.md

# twit-mcp

An MCP server that gives AI agents real-time access to X/Twitter data through [twit.sh](https://twit.sh) — powered by [x402](https://x402.org) micropayments. No API keys, no sign-up. Agents pay per request in USDC on Base.

## Tools

| Tool | Description | Price |
|------|-------------|-------|
| `get_user_by_username` | Get a user profile by username | $0.005 USDC |
| `get_user_by_id` | Get a user profile by numeric ID | $0.005 USDC |
| `search_users` | Search users by keyword (paginated) | $0.01 USDC |
| `get_user_followers` | Get a user's followers (paginated) | $0.01 USDC |
| `get_user_following` | Get accounts a user follows (paginated) | $0.01 USDC |
| `get_users` | Bulk lookup up to 50 users by ID | $0.01 USDC |
| `get_tweet_by_id` | Get a tweet by its ID | $0.0025 USDC |
| `get_user_tweets` | Get a user's recent tweets (paginated) | $0.01 USDC |
| `search_tweets` | Full-archive tweet search with filters | $0.01 USDC |
| `get_tweets` | Bulk lookup up to 50 tweets by ID | $0.01 USDC |

## Requirements

- Node.js 20+
- A wallet with a small amount of USDC on Base Mainnet
- The wallet's private key (used locally to sign payments — never sent anywhere)

> **Use a dedicated wallet with minimal funds. Do not use your main wallet.**

## Setup

### Claude Desktop

Add to `~/Library/Application Support/Claude/claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "twit": {
      "command": "npx",
      "args": ["-y", "twit-mcp"],
      "env": {
        "WALLET_PRIVATE_KEY": "0xYourPrivateKeyHere"
      }
    }
  }
}
```

### Claude Code

```bash
claude mcp add -e WALLET_PRIVATE_KEY=0xYourPrivateKeyHere twit -- npx -y twit-mcp
```

### OpenClaw

In OpenClaw chat:

```
/install twit-mcp
```

Then set `WALLET_PRIVATE_KEY` in OpenClaw's environment settings.

### Cursor

Add to your Cursor MCP settings:

```json
{
  "mcpServers": {
    "twit": {
      "command": "npx",
      "args": ["-y", "twit-mcp"],
      "env": {
        "WALLET_PRIVATE_KEY": "0xYourPrivateKeyHere"
      }
    }
  }
}
```

## How It Works

1. Your agent calls a tool (e.g. `get_user_tweets`)
2. The MCP server requests the data from `x402.twit.sh`
3. The API responds with `402 Payment Required` and a USDC amount
4. The MCP server signs the payment locally using your private key
5. The API verifies the payment on Base and returns the data
6. Your agent gets the result — all in one round-trip

Your private key never leaves your machine. It is only used locally to sign EIP-712 typed data for x402 payments.

## Environment Variables

| Variable | Required | Description |
|----------|----------|-------------|
| `WALLET_PRIVATE_KEY` | Yes | Private key of the wallet that will pay for requests (hex, `0x`-prefixed) |
| `API_BASE` | No | Override the API base URL (default: `https://x402.twit.sh`) |

## Links

- [twit.sh](https://twit.sh) — API reference and pricing
- [x402.org](https://x402.org) — x402 protocol documentation
- [Base](https://base.org) — L2 network used for payments


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "etherlect",
  "slug": "twit-mcp",
  "displayName": "twit-mcp",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771859921155,
    "commit": "https://github.com/openclaw/skills/commit/0151e38f016c8ae17efbef84e4e39dff7346579a"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "twit-mcp",
  "version": "1.0.1",
  "description": "X/Twitter data MCP server powered by x402 micropayments. Pay per request in USDC on Base.",
  "type": "module",
  "main": "dist/index.js",
  "bin": "dist/index.js",
  "scripts": {
    "dev": "tsx src/index.ts",
    "build": "tsc",
    "start": "node dist/index.js",
    "prepublishOnly": "yarn build"
  },
  "keywords": [
    "mcp",
    "x402",
    "twitter",
    "x",
    "ai-agents",
    "usdc",
    "base"
  ],
  "license": "MIT",
  "engines": {
    "node": ">=20"
  },
  "dependencies": {
    "@modelcontextprotocol/sdk": "^1.12.1",
    "@x402/evm": "^2.3.1",
    "@x402/fetch": "^2.3.0",
    "dotenv": "^16.4.7",
    "ethers": "^6.16.0",
    "viem": "^2.45.3",
    "zod": "^3.24.2"
  },
  "devDependencies": {
    "@types/node": "^20",
    "tsx": "^4.21.0",
    "typescript": "^5.9.3"
  },
  "packageManager": "yarn@4.12.0+sha512.f45ab632439a67f8bc759bf32ead036a1f413287b9042726b7cc4818b7b49e14e9423ba49b18f9e06ea4941c1ad062385b1d8760a8d5091a1a31e5f6219afca8"
}
```

### src/index.ts

```typescript
#!/usr/bin/env node

import { McpServer } from '@modelcontextprotocol/sdk/server/mcp.js';
import { StdioServerTransport } from '@modelcontextprotocol/sdk/server/stdio.js';
import { x402Client, wrapFetchWithPayment } from '@x402/fetch';
import { registerExactEvmScheme } from '@x402/evm/exact/client';
import { toClientEvmSigner } from '@x402/evm';
import { privateKeyToAccount } from 'viem/accounts';
import { createPublicClient, http } from 'viem';
import { base } from 'viem/chains';
import { z } from 'zod';
import 'dotenv/config';

// ── Config ────────────────────────────────────────────────────────────────────

const API_BASE = process.env.API_BASE ?? 'https://x402.twit.sh';
const privateKey = process.env.WALLET_PRIVATE_KEY as `0x${string}` | undefined;

if (!privateKey) {
  process.stderr.write('Error: WALLET_PRIVATE_KEY environment variable is required.\n');
  process.stderr.write('Fund a wallet with a few USDC on Base and set its private key.\n');
  process.exit(1);
}

// ── x402 payment client ───────────────────────────────────────────────────────

const account = privateKeyToAccount(privateKey);
const publicClient = createPublicClient({ chain: base, transport: http() });
const signer = toClientEvmSigner(account, publicClient);
const client = new x402Client();
registerExactEvmScheme(client, { signer });
const fetchWithPayment = wrapFetchWithPayment(fetch, client);

async function call(path: string): Promise<unknown> {
  const res = await fetchWithPayment(`${API_BASE}${path}`);
  if (!res.ok) {
    const text = await res.text();
    throw new Error(`API error ${res.status}: ${text}`);
  }
  return res.json();
}

// ── MCP server ────────────────────────────────────────────────────────────────

const server = new McpServer({
  name: 'twit-mcp',
  version: '1.0.0',
  description: 'Real-time X/Twitter data via x402 micropayments. Pay per request in USDC on Base. No API keys required.',
});

// ── Users ─────────────────────────────────────────────────────────────────────

server.tool(
  'get_user_by_username',
  'Retrieve a Twitter/X user profile by username. Returns id, name, bio, follower count, verified status, and more.',
  {
    username: z.string().describe('Twitter/X username without the @ symbol (e.g. "elonmusk")'),
  },
  async ({ username }) => {
    const data = await call(`/users/by/username?username=${encodeURIComponent(username)}`);
    return { content: [{ type: 'text' as const, text: JSON.stringify(data, null, 2) }] };
  },
);

server.tool(
  'get_user_by_id',
  'Retrieve a Twitter/X user profile by their numeric ID.',
  {
    id: z.string().describe('Numeric Twitter/X user ID (e.g. "44196397")'),
  },
  async ({ id }) => {
    const data = await call(`/users/by/id?id=${id}`);
    return { content: [{ type: 'text' as const, text: JSON.stringify(data, null, 2) }] };
  },
);

server.tool(
  'search_users',
  'Search for Twitter/X users by keyword. Returns up to 20 users per page. Use next_token to paginate.',
  {
    query: z.string().describe('Search query (e.g. "bitcoin developer")'),
    next_token: z.string().optional().describe('Pagination cursor from a previous response meta.next_token'),
  },
  async ({ query, next_token }) => {
    let path = `/users/search?query=${encodeURIComponent(query)}`;
    if (next_token) path += `&next_token=${encodeURIComponent(next_token)}`;
    const data = await call(path);
    return { content: [{ type: 'text' as const, text: JSON.stringify(data, null, 2) }] };
  },
);

server.tool(
  'get_user_followers',
  'Retrieve the followers of a Twitter/X user. Returns ~50 users per page. Use next_token to paginate.',
  {
    id: z.string().describe('Numeric Twitter/X user ID'),
    next_token: z.string().optional().describe('Pagination cursor from a previous response meta.next_token'),
  },
  async ({ id, next_token }) => {
    let path = `/users/followers?id=${id}`;
    if (next_token) path += `&next_token=${encodeURIComponent(next_token)}`;
    const data = await call(path);
    return { content: [{ type: 'text' as const, text: JSON.stringify(data, null, 2) }] };
  },
);

server.tool(
  'get_user_following',
  'Retrieve the accounts a Twitter/X user follows. Returns ~50 users per page. Use next_token to paginate.',
  {
    id: z.string().describe('Numeric Twitter/X user ID'),
    next_token: z.string().optional().describe('Pagination cursor from a previous response meta.next_token'),
  },
  async ({ id, next_token }) => {
    let path = `/users/following?id=${id}`;
    if (next_token) path += `&next_token=${encodeURIComponent(next_token)}`;
    const data = await call(path);
    return { content: [{ type: 'text' as const, text: JSON.stringify(data, null, 2) }] };
  },
);

server.tool(
  'get_users',
  'Retrieve multiple Twitter/X user profiles in a single request (max 50 IDs).',
  {
    ids: z.string().describe('Comma-separated numeric Twitter/X user IDs (max 50, e.g. "44196397,12,783214")'),
  },
  async ({ ids }) => {
    const data = await call(`/users?ids=${encodeURIComponent(ids)}`);
    return { content: [{ type: 'text' as const, text: JSON.stringify(data, null, 2) }] };
  },
);

// ── Tweets ────────────────────────────────────────────────────────────────────

server.tool(
  'get_tweet_by_id',
  'Retrieve a single tweet/post by its ID. Includes author info, text, metrics, and metadata.',
  {
    id: z.string().describe('Numeric tweet ID (e.g. "1110302988")'),
  },
  async ({ id }) => {
    const data = await call(`/tweets/by/id?id=${id}`);
    return { content: [{ type: 'text' as const, text: JSON.stringify(data, null, 2) }] };
  },
);

server.tool(
  'get_user_tweets',
  "Retrieve a user's recent tweets/posts. Returns ~20 tweets per page. Use next_token to paginate.",
  {
    username: z.string().describe('Twitter/X username without the @ symbol'),
    next_token: z.string().optional().describe('Pagination cursor from a previous response meta.next_token'),
  },
  async ({ username, next_token }) => {
    let path = `/tweets/user?username=${encodeURIComponent(username)}`;
    if (next_token) path += `&next_token=${encodeURIComponent(next_token)}`;
    const data = await call(path);
    return { content: [{ type: 'text' as const, text: JSON.stringify(data, null, 2) }] };
  },
);

server.tool(
  'search_tweets',
  'Search the full Twitter/X archive with advanced filters. Returns ~20 tweets per page. At least one filter is required.',
  {
    words:      z.string().optional().describe('All of these words must appear in the tweet'),
    phrase:     z.string().optional().describe('This exact phrase must appear'),
    anyWords:   z.string().optional().describe('Any of these words (space-separated)'),
    noneWords:  z.string().optional().describe('None of these words (space-separated)'),
    hashtags:   z.string().optional().describe('These hashtags (without #, space-separated)'),
    from:       z.string().optional().describe('Tweets from this username (without @)'),
    to:         z.string().optional().describe('Tweets replying to this username (without @)'),
    mentioning: z.string().optional().describe('Tweets mentioning this username (without @)'),
    minReplies: z.number().optional().describe('Minimum reply count'),
    minLikes:   z.number().optional().describe('Minimum like count'),
    minReposts: z.number().optional().describe('Minimum retweet count'),
    since:      z.string().optional().describe('Start date inclusive (YYYY-MM-DD)'),
    until:      z.string().optional().describe('End date exclusive (YYYY-MM-DD)'),
    next_token: z.string().optional().describe('Pagination cursor from a previous response meta.next_token'),
  },
  async (params) => {
    const qs = Object.entries(params)
      .filter(([, v]) => v !== undefined)
      .map(([k, v]) => `${k}=${encodeURIComponent(String(v))}`)
      .join('&');
    const data = await call(`/tweets/search?${qs}`);
    return { content: [{ type: 'text' as const, text: JSON.stringify(data, null, 2) }] };
  },
);

server.tool(
  'get_tweets',
  'Retrieve multiple tweets/posts by their IDs in a single request (max 50 IDs).',
  {
    ids: z.string().describe('Comma-separated tweet IDs (max 50, e.g. "1110302988,1234567890")'),
  },
  async ({ ids }) => {
    const data = await call(`/tweets?ids=${encodeURIComponent(ids)}`);
    return { content: [{ type: 'text' as const, text: JSON.stringify(data, null, 2) }] };
  },
);

// ── Start ─────────────────────────────────────────────────────────────────────

const transport = new StdioServerTransport();
await server.connect(transport);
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
    "declaration": true
  },
  "include": ["src"],
  "exclude": ["node_modules", "dist"]
}
```

