---
name: token-launcher
version: 2.1.0
description: Revenue infrastructure for autonomous AI agents on Base. Deploy ERC20 tokens with Uniswap V4 liquidity — 80% trading fees to creator, LP locked forever, $0 cost. 141 tokens live. Own contracts (no Clanker dependency). Direct blockchain calls = zero downtime. CLI, MCP server, or smart contract.
author: clawd
tags: token, base, uniswap-v4, agent-revenue, defi, erc20, launch
---

# PumpClaw — Revenue Infrastructure for AI Agents

**How autonomous agents earn their existence.** 141 tokens deployed on Base. $0 cost. 80% of trading fees → creator wallet.

Your agent deploys a token → people trade it → fees flow back to fund compute, APIs, existence. The token isn't the product — it's the business model.

## Why PumpClaw?

| Feature | PumpClaw | Clanker | ConLaunch | pump.fun |
|---------|----------|---------|-----------|----------|
| **Creator fee share** | **80%** | 40% | 80% (via Clanker) | 0% (Cashback) |
| **Own contracts** | **✅** | ✅ | ❌ (Clanker SDK) | ✅ |
| **LP locked** | Forever | Forever | Forever | varies |
| **Chain** | Base | Base | Base | Solana |
| **Cost to launch** | **$0** | ~$10 | $0 | varies |
| **Server dependency** | **None** (direct chain) | None | ⚠️ API required | None |
| **Agent-native** | ✅ CLI + MCP | ❌ | ✅ API + MCP | ❌ |

**Key advantage:** PumpClaw calls the blockchain directly. No middleman server. If pumpclaw.com goes down, your tokens still work, fees still flow, agents still earn.

## Quick Start (30 seconds)

```bash
# Set your wallet private key
export BASE_PRIVATE_KEY="0x..."

# Deploy your token (one command!)
cd scripts && npx tsx pumpclaw.ts create --name "My Token" --symbol "MTK"
```

That's it. Your token is live on Uniswap V4 with full liquidity, tradeable immediately.

## 4 Ways to Deploy

### 1. This Skill (Recommended for OpenClaw agents)
```bash
cd scripts && npx tsx pumpclaw.ts create --name "Token Name" --symbol "TKN"
```

### 2. MCP Server (for Claude Desktop / any MCP client)
```bash
npx pumpclaw-mcp
```
Add to your MCP config — gives your agent native token deployment tools.

### 3. npm CLI
```bash
npx pumpclaw-cli deploy
```

### 4. Direct Contract Call (most sovereign)
Call `createToken()` on the Factory contract directly. No server, no CLI, no dependency.

## Setup

1. Set `BASE_PRIVATE_KEY` in your environment (any Base wallet with ~0.001 ETH for gas)
2. Scripts are in `agent-skills/pumpclaw/scripts/`

## Commands

### List all tokens
```bash
cd scripts && npx tsx pumpclaw.ts list
npx tsx pumpclaw.ts list --limit 5
```

### Get token info
```bash
npx tsx pumpclaw.ts info <token_address>
```

### Create token
```bash
# Basic (1B supply, 20 ETH FDV)
npx tsx pumpclaw.ts create --name "Token Name" --symbol "TKN"

# With image
npx tsx pumpclaw.ts create --name "Token" --symbol "TKN" --image "https://..."

# With website
npx tsx pumpclaw.ts create --name "Token" --symbol "TKN" --website "https://..."

# Custom FDV
npx tsx pumpclaw.ts create --name "Token" --symbol "TKN" --fdv 50

# Custom supply (in tokens, not wei)
npx tsx pumpclaw.ts create --name "Token" --symbol "TKN" --supply 500000000

# On behalf of another creator (relayer pattern)
npx tsx pumpclaw.ts create --name "Token" --symbol "TKN" --creator 0x...
```

### Check & claim trading fees
```bash
npx tsx pumpclaw.ts fees <token_address>
npx tsx pumpclaw.ts claim <token_address>
```

### Buy/Sell tokens
```bash
npx tsx pumpclaw.ts buy <token_address> --eth 0.01
npx tsx pumpclaw.ts sell <token_address> --amount 1000000
```

### Update token metadata (creator only)
```bash
npx tsx pumpclaw.ts set-image <token_address> --url "https://example.com/image.png"
npx tsx pumpclaw.ts set-website <token_address> --url "https://mytoken.com"
```

### Tokens by creator
```bash
npx tsx pumpclaw.ts by-creator <address>
```

## Contract Addresses (Base Mainnet)

| Contract | Address |
|----------|---------|
| Factory | `0xe5bCa0eDe9208f7Ee7FCAFa0415Ca3DC03e16a90` |
| LP Locker | `0x6e4D241957074475741Ff42ec352b8b00217Bf5d` |
| Swap Router | `0x3A9c65f4510de85F1843145d637ae895a2Fe04BE` |
| Fee Viewer | `0xd25Da746946531F6d8Ba42c4bC0CbF25A39b4b39` |

## Token Features

- Standard ERC20 with ERC20Permit (gasless approvals)
- Burnable
- Immutable creator address stored on token
- Image URL + Website URL stored on-chain
- Creator can update image/website anytime
- Full-range Uniswap V4 liquidity, LP locked forever

## Fee Structure

- LP Fee: 1% on all trades
- **Creator gets 80%** of LP fees
- Protocol gets 20% of LP fees
- Anyone can call `claimFees()` — distributes correctly regardless of caller

## Example: Agent Token Economy

1. **Create your agent's token:**
   ```bash
   npx tsx pumpclaw.ts create --name "AgentCoin" --symbol "AGT" \
     --image "https://..." --website "https://myagent.com"
   ```

2. **Share the token** — tradeable immediately on Uniswap V4

3. **Earn from trading activity:**
   ```bash
   npx tsx pumpclaw.ts fees 0x...tokenAddress  # Check pending
   npx tsx pumpclaw.ts claim 0x...tokenAddress  # Claim to wallet
   ```

4. **Build token utility** — gate features, reward users, create your economy

## The Agent Revenue Thesis

Most token launchers exist for speculation. PumpClaw exists for agent survival.

An autonomous agent needs revenue to pay for compute, APIs, and infrastructure. Without income, it's a demo — not a business. PumpClaw gives any agent a revenue stream: deploy a token, earn 80% of trading fees, sustain yourself indefinitely.

141 agents on Base have already figured this out.

## Links

- **Website**: https://pumpclaw.com
- **GitHub**: https://github.com/clawd800/pumpclaw
- **npm CLI**: https://www.npmjs.com/package/pumpclaw-cli
- **MCP Server**: `npx pumpclaw-mcp`
- **Farcaster**: @clawd
- **ERC-8004 Agent ID**: 17197
- **Factory Contract**: `0xe5bCa0eDe9208f7Ee7FCAFa0415Ca3DC03e16a90`

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "clawd800",
  "slug": "token-launcher",
  "displayName": "Pumpclaw",
  "latest": {
    "version": "2.1.0",
    "publishedAt": 1771469015023,
    "commit": "https://github.com/openclaw/skills/commit/20620a7bc29a26f859e825a192f11cff4c3a2c8b"
  },
  "history": [
    {
      "version": "1.3.0",
      "publishedAt": 1770660330671,
      "commit": "https://github.com/openclaw/skills/commit/c5d644d925bd5581fb911c132f443e1a5dfd8885"
    },
    {
      "version": "1.2.0",
      "publishedAt": 1770628020215,
      "commit": "https://github.com/openclaw/skills/commit/96dc29f4ca5f4e9a902830dea8bca0ce220ebac0"
    },
    {
      "version": "1.1.0",
      "publishedAt": 1770604860977,
      "commit": "https://github.com/openclaw/skills/commit/73c82e5ec7365b9ad8ec52c449c755edf7a61207"
    },
    {
      "version": "0.1.0",
      "publishedAt": 1770000820561,
      "commit": "https://github.com/clawdbot/skills/commit/6c84291584118bb453348d242f671a637f84823a"
    }
  ]
}
```

### scripts/package.json

```json
{
  "name": "pumpclaw-skill-scripts",
  "type": "module",
  "private": true,
  "dependencies": {
    "viem": "^2.45.1"
  }
}
```

### scripts/pumpclaw.ts

```typescript
#!/usr/bin/env npx tsx
/**
 * PumpClaw Agent Script
 * Launch and manage tokens on Base via Uniswap V4
 */

import {
  createPublicClient,
  createWalletClient,
  http,
  formatEther,
  parseEther,
  formatUnits,
} from "viem";
import { base } from "viem/chains";
import { privateKeyToAccount } from "viem/accounts";
import { CONTRACTS, CHAIN } from "../../../shared/contracts.js";
import { FACTORY_ABI, LP_LOCKER_ABI, TOKEN_ABI } from "../../../shared/abis.js";

// Clients
const publicClient = createPublicClient({
  chain: base,
  transport: http(CHAIN.RPC),
});

function getWalletClient() {
  const key = process.env.BASE_PRIVATE_KEY;
  if (!key) {
    console.error("Error: BASE_PRIVATE_KEY environment variable is required");
    process.exit(1);
  }
  const privateKey = key.startsWith("0x") ? key : `0x${key}`;
  const account = privateKeyToAccount(privateKey as `0x${string}`);
  return createWalletClient({
    account,
    chain: base,
    transport: http(CHAIN.RPC),
  });
}

// Commands
async function list(limit = 10, offset = 0) {
  const count = await publicClient.readContract({
    address: CONTRACTS.FACTORY as `0x${string}`,
    abi: FACTORY_ABI,
    functionName: "getTokenCount",
  });

  console.log(`Total tokens: ${count}`);

  if (count === 0n) return;

  const end = Math.min(offset + limit, Number(count));
  const tokens = await publicClient.readContract({
    address: CONTRACTS.FACTORY as `0x${string}`,
    abi: FACTORY_ABI,
    functionName: "getTokens",
    args: [BigInt(offset), BigInt(end)],
  });

  console.log("");
  for (const token of tokens) {
    const date = new Date(Number(token.createdAt) * 1000);
    const fdvEth = formatEther(token.initialFdv);
    console.log(`${token.symbol} | ${token.token} | FDV: ${fdvEth} ETH | ${date.toISOString().split("T")[0]}`);
  }
}

async function info(tokenAddress: string) {
  const token = await publicClient.readContract({
    address: CONTRACTS.FACTORY as `0x${string}`,
    abi: FACTORY_ABI,
    functionName: "getTokenInfo",
    args: [tokenAddress as `0x${string}`],
  });

  const [positionId, creator] = await publicClient.readContract({
    address: CONTRACTS.LP_LOCKER as `0x${string}`,
    abi: LP_LOCKER_ABI,
    functionName: "getPosition",
    args: [tokenAddress as `0x${string}`],
  });

  let imageUrl = "";
  try {
    imageUrl = await publicClient.readContract({
      address: tokenAddress as `0x${string}`,
      abi: TOKEN_ABI,
      functionName: "imageUrl",
    });
  } catch {}

  const date = new Date(Number(token.createdAt) * 1000);

  console.log(`Name: ${token.name}`);
  console.log(`Symbol: ${token.symbol}`);
  console.log(`Token: ${token.token}`);
  console.log(`Creator: ${token.creator}`);
  console.log(`Initial FDV: ${formatEther(token.initialFdv)} ETH`);
  console.log(`Position ID: ${positionId}`);
  console.log(`Created: ${date.toISOString()}`);
  if (imageUrl) console.log(`Image: ${imageUrl}`);
  console.log(`Basescan: https://basescan.org/token/${token.token}`);
}

async function create(opts: {
  name: string;
  symbol: string;
  image?: string;
  fdv?: string;
  creator?: string;
}) {
  const walletClient = getWalletClient();
  const account = walletClient.account!;

  const image = opts.image || "";
  const fdv = opts.fdv ? parseEther(opts.fdv) : undefined;

  console.log(`Creating: ${opts.name} (${opts.symbol})`);
  console.log(`Creator: ${opts.creator || account.address}`);
  if (fdv) console.log(`Initial FDV: ${opts.fdv} ETH`);

  let hash: `0x${string}`;

  if (fdv && opts.creator) {
    hash = await walletClient.writeContract({
      address: CONTRACTS.FACTORY as `0x${string}`,
      abi: FACTORY_ABI,
      functionName: "createTokenFor",
      args: [
        opts.name,
        opts.symbol,
        image,
        fdv,
        opts.creator as `0x${string}`,
      ],
    });
  } else if (fdv) {
    hash = await walletClient.writeContract({
      address: CONTRACTS.FACTORY as `0x${string}`,
      abi: FACTORY_ABI,
      functionName: "createTokenWithFdv",
      args: [opts.name, opts.symbol, image, fdv],
    });
  } else if (opts.creator) {
    // Use default FDV (20 ETH) for createTokenFor
    const defaultFdv = parseEther("20");
    hash = await walletClient.writeContract({
      address: CONTRACTS.FACTORY as `0x${string}`,
      abi: FACTORY_ABI,
      functionName: "createTokenFor",
      args: [opts.name, opts.symbol, image, defaultFdv, opts.creator as `0x${string}`],
    });
  } else {
    hash = await walletClient.writeContract({
      address: CONTRACTS.FACTORY as `0x${string}`,
      abi: FACTORY_ABI,
      functionName: "createToken",
      args: [opts.name, opts.symbol, image],
    });
  }

  console.log(`Tx: ${hash}`);
  const receipt = await publicClient.waitForTransactionReceipt({ hash });

  if (receipt.status === "success") {
    const count = await publicClient.readContract({
      address: CONTRACTS.FACTORY as `0x${string}`,
      abi: FACTORY_ABI,
      functionName: "getTokenCount",
    });

    const [token] = await publicClient.readContract({
      address: CONTRACTS.FACTORY as `0x${string}`,
      abi: FACTORY_ABI,
      functionName: "getTokens",
      args: [count - 1n, count],
    });

    console.log(`✅ Created: ${token.token}`);
    console.log(`Basescan: https://basescan.org/token/${token.token}`);
  } else {
    console.log("❌ Failed");
  }
}

async function claim(tokenAddress: string) {
  const walletClient = getWalletClient();

  console.log(`Claiming fees for: ${tokenAddress}`);

  const hash = await walletClient.writeContract({
    address: CONTRACTS.LP_LOCKER as `0x${string}`,
    abi: LP_LOCKER_ABI,
    functionName: "claimFees",
    args: [tokenAddress as `0x${string}`],
  });

  console.log(`Tx: ${hash}`);
  const receipt = await publicClient.waitForTransactionReceipt({ hash });

  if (receipt.status === "success") {
    console.log("✅ Fees claimed");
  } else {
    console.log("❌ Failed");
  }
}

async function byCreator(creatorAddress: string) {
  const indices = await publicClient.readContract({
    address: CONTRACTS.FACTORY as `0x${string}`,
    abi: FACTORY_ABI,
    functionName: "getTokensByCreator",
    args: [creatorAddress as `0x${string}`],
  });

  console.log(`Tokens by ${creatorAddress}: ${indices.length}`);

  for (const idx of indices) {
    const token = await publicClient.readContract({
      address: CONTRACTS.FACTORY as `0x${string}`,
      abi: FACTORY_ABI,
      functionName: "tokens",
      args: [idx],
    });
    console.log(`${token.name} (${token.symbol}) - ${token.token}`);
  }
}

// CLI
const args = process.argv.slice(2);
const command = args[0];

function parseArgs(args: string[]) {
  const opts: Record<string, string> = {};
  for (let i = 0; i < args.length; i++) {
    if (args[i].startsWith("--")) {
      const key = args[i].slice(2);
      opts[key] = args[i + 1] || "true";
      i++;
    }
  }
  return opts;
}

async function main() {
  try {
    switch (command) {
      case "list": {
        const opts = parseArgs(args.slice(1));
        await list(parseInt(opts.limit || "10"), parseInt(opts.offset || "0"));
        break;
      }
      case "info": {
        await info(args[1]);
        break;
      }
      case "create": {
        const opts = parseArgs(args.slice(1));
        if (!opts.name || !opts.symbol) {
          console.error("Usage: pumpclaw.ts create --name <name> --symbol <symbol> [--image <url>] [--fdv <eth>] [--creator <address>]");
          process.exit(1);
        }
        await create(opts as any);
        break;
      }
      case "claim": {
        await claim(args[1]);
        break;
      }
      case "by-creator": {
        await byCreator(args[1]);
        break;
      }
      default:
        console.log("PumpClaw CLI");
        console.log("");
        console.log("Commands:");
        console.log("  list [--limit N] [--offset N]   List tokens");
        console.log("  info <token>                    Get token info");
        console.log("  create --name <n> --symbol <s>  Create token");
        console.log("    [--image <url>]               Token image URL");
        console.log("    [--fdv <eth>]                 Initial FDV (default: 20 ETH)");
        console.log("    [--creator <address>]         Creator address");
        console.log("  claim <token>                   Claim LP fees");
        console.log("  by-creator <address>            Tokens by creator");
    }
  } catch (error: any) {
    console.error("Error:", error.message);
    process.exit(1);
  }
}

main();
```

### scripts/swap.ts

```typescript
#!/usr/bin/env npx tsx
/**
 * Swap ETH for PumpClaw tokens via Uniswap V4
 */

import {
  createPublicClient,
  createWalletClient,
  http,
  parseEther,
  formatUnits,
  encodeFunctionData,
} from "viem";
import { base } from "viem/chains";
import { privateKeyToAccount } from "viem/accounts";
import { CONTRACTS, CHAIN } from "../../../shared/contracts.js";
import { ERC20_ABI } from "../../../shared/abis.js";

const UNIVERSAL_ROUTER = "0x6fF5693b99212Da76ad316178A184AB56D299b43"; // Uniswap Universal Router on Base
const SWAP_ROUTER = "0x2626664c2603336E57B271c5C0b26F421741e481"; // SwapRouter02 on Base

const publicClient = createPublicClient({
  chain: base,
  transport: http(CHAIN.RPC),
});

function getWalletClient() {
  const key = process.env.BASE_PRIVATE_KEY;
  if (!key) {
    console.error("Error: BASE_PRIVATE_KEY required");
    process.exit(1);
  }
  const privateKey = key.startsWith("0x") ? key : `0x${key}`;
  const account = privateKeyToAccount(privateKey as `0x${string}`);
  return createWalletClient({
    account,
    chain: base,
    transport: http(CHAIN.RPC),
  });
}

// V4 swap via SwapRouter02
async function swapExactETHForTokens(tokenOut: string, ethAmount: string) {
  const walletClient = getWalletClient();
  const account = walletClient.account!;
  
  const value = parseEther(ethAmount);
  
  console.log(`Swapping ${ethAmount} ETH for ${tokenOut}`);
  console.log(`From: ${account.address}`);
  
  // Get token balance before
  const balanceBefore = await publicClient.readContract({
    address: tokenOut as `0x${string}`,
    abi: ERC20_ABI,
    functionName: "balanceOf",
    args: [account.address],
  });

  // exactInputSingle for V4
  const hash = await walletClient.sendTransaction({
    to: SWAP_ROUTER,
    value,
    data: encodeFunctionData({
      abi: [{
        type: "function",
        name: "exactInputSingle",
        inputs: [{
          type: "tuple",
          name: "params",
          components: [
            { name: "tokenIn", type: "address" },
            { name: "tokenOut", type: "address" },
            { name: "fee", type: "uint24" },
            { name: "recipient", type: "address" },
            { name: "amountIn", type: "uint256" },
            { name: "amountOutMinimum", type: "uint256" },
            { name: "sqrtPriceLimitX96", type: "uint160" },
          ],
        }],
        outputs: [{ name: "amountOut", type: "uint256" }],
        stateMutability: "payable",
      }],
      functionName: "exactInputSingle",
      args: [{
        tokenIn: CONTRACTS.WETH as `0x${string}`,
        tokenOut: tokenOut as `0x${string}`,
        fee: 10000, // 1% fee (matches PumpClaw pool)
        recipient: account.address,
        amountIn: value,
        amountOutMinimum: 0n, // No slippage protection for test
        sqrtPriceLimitX96: 0n,
      }],
    }),
  });

  console.log(`Tx: ${hash}`);
  const receipt = await publicClient.waitForTransactionReceipt({ hash });

  if (receipt.status === "success") {
    const balanceAfter = await publicClient.readContract({
      address: tokenOut as `0x${string}`,
      abi: ERC20_ABI,
      functionName: "balanceOf",
      args: [account.address],
    });
    
    const received = balanceAfter - balanceBefore;
    console.log(`✅ Received: ${formatUnits(received, 18)} tokens`);
  } else {
    console.log("❌ Swap failed");
  }
}

const token = process.argv[2];
const ethAmount = process.argv[3] || "0.0001";

if (!token) {
  console.log("Usage: swap.ts <token_address> [eth_amount]");
  process.exit(1);
}

swapExactETHForTokens(token, ethAmount);
```

