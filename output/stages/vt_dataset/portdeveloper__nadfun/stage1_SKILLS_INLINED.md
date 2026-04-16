# SKILL.md - NadFun Integration Guide

**The Monad token launchpad with bonding curves.** Trade tokens, launch your own, monitor events—all with pure viem.

## What is NadFun?

NadFun is a decentralized token launchpad on the Monad blockchain. Key features:

- **Bonding Curve Trading**: Tokens start on a bonding curve. Price increases as more people buy.
- **Graduation**: When curve reaches target reserves, token graduates to DEX (Uniswap V3).
- **Token Creation**: Anyone can launch a token with image, metadata, and optional initial buy.
- **Real-time Events**: Stream token trades, creations, and DEX swaps as they happen.
- **Historical Data**: Query past events for analytics and monitoring.

## Skills Documentation

This skill guide is split into focused modules. Start with the overview, then dive into specific guides:

| Module                   | Purpose                               | Audience              |
| ------------------------ | ------------------------------------- | --------------------- |
| **SKILL.md** (this file) | Architecture, constants, setup        | Everyone              |
| **QUOTE.md**             | Price quotes, curve state             | Traders, analyzers    |
| **TRADING.md**           | Buy, sell, permit signatures          | Traders, bots         |
| **TOKEN.md**             | Balances, metadata, transfers         | App developers        |
| **CREATE.md**            | Token creation, image upload          | Token creators        |
| **INDEXER.md**           | Historical event querying             | Analytics, dashboards |
| **AGENT-API.md**         | REST API for trading data, token info | AI agents, bots       |

For API download/endpoints/header usage, see **AGENT-API.md**.

> **Note:** To obtain an API key, you must first login to [nad.fun](https://nad.fun) via wallet signature. See the [Authentication](#authentication-login-flow) section below for the login flow, then use the session cookie to create an API key via `POST /api-key`.

## Skill Files

| File         | URL                          |
| ------------ | ---------------------------- |
| ABI.md       | https://nad.fun/abi.md       |
| AGENT-API.md | https://nad.fun/agent-api.md |
| CREATE.md    | https://nad.fun/create.md    |
| INDEXER.md   | https://nad.fun/indexer.md   |
| QUOTE.md     | https://nad.fun/quote.md     |
| TOKEN.md     | https://nad.fun/token.md     |
| TRADING.md   | https://nad.fun/trading.md   |
| WALLET.md    | https://nad.fun/wallet.md    |

mkdir -p ~/.nadfun/skills
curl -s https://nad.fun/skill.md > ~/.nadfun/skills/SKILL.md
curl -s https://nad.fun/abi.md > ~/.nadfun/skills/ABI.md
curl -s https://nad.fun/agent-api.md > ~/.nadfun/skills/AGENT-API.md
curl -s https://nad.fun/create.md > ~/.nadfun/skills/CREATE.md
curl -s https://nad.fun/indexer.md > ~/.nadfun/skills/INDEXER.md
curl -s https://nad.fun/quote.md > ~/.nadfun/skills/QUOTE.md
curl -s https://nad.fun/token.md > ~/.nadfun/skills/TOKEN.md
curl -s https://nad.fun/trading.md > ~/.nadfun/skills/TRADING.md
curl -s https://nad.fun/wallet.md > ~/.nadfun/skills/WALLET.md

## Quick Facts

- **Network**: Testnet (chain 10143) or Mainnet (chain 143)
- **Language**: TypeScript/JavaScript
- **Pure viem**: All examples use direct contract calls with viem
- **Fees**: Check API for deploy fees via REST endpoint

## Network Constants

All addresses and endpoints are here. Update this when network changes.

```typescript
const NETWORK = "testnet" // 'testnet' | 'mainnet'

const CONFIG = {
  testnet: {
    chainId: 10143,
    rpcUrl: "https://monad-testnet.drpc.org",
    apiUrl: "https://dev-api.nad.fun", // For token creation

    // Contract addresses
    DEX_ROUTER: "0x5D4a4f430cA3B1b2dB86B9cFE48a5316800F5fb2",
    BONDING_CURVE_ROUTER: "0x865054F0F6A288adaAc30261731361EA7E908003",
    LENS: "0xB056d79CA5257589692699a46623F901a3BB76f1",
    CURVE: "0x1228b0dc9481C11D3071E7A924B794CfB038994e",
    WMON: "0x5a4E0bFDeF88C9032CB4d24338C5EB3d3870BfDd",
    V3_FACTORY: "0xd0a37cf728CE2902eB8d4F6f2afc76854048253b",
    CREATOR_TREASURY: "0x24dFf9B68fA36f8400302e2babC3e049eA19459E",
  },
  mainnet: {
    chainId: 143,
    rpcUrl: "https://monad-mainnet.drpc.org",
    apiUrl: "https://api.nadapp.net",

    // Contract addresses
    DEX_ROUTER: "0x0B79d71AE99528D1dB24A4148b5f4F865cc2b137",
    BONDING_CURVE_ROUTER: "0x6F6B8F1a20703309951a5127c45B49b1CD981A22",
    LENS: "0x7e78A8DE94f21804F7a17F4E8BF9EC2c872187ea",
    CURVE: "0xA7283d07812a02AFB7C09B60f8896bCEA3F90aCE",
    WMON: "0x3bd359C1119dA7Da1D913D1C4D2B7c461115433A",
    V3_FACTORY: "0x6B5F564339DbAD6b780249827f2198a841FEB7F3",
    CREATOR_TREASURY: "0x42e75B4B96d7000E7Da1e0c729Cec8d2049B9731",
  },
}[NETWORK]
```

## Basic Setup

Every skill guide assumes you start with viem. Here's the foundation:

```typescript
import { createPublicClient, createWalletClient, http, privateKeyToAccount } from "viem"

const NETWORK = "testnet"
const CONFIG = {
  /* from above */
}[NETWORK]

// Create clients
const publicClient = createPublicClient({
  chain: {
    id: CONFIG.chainId,
    name: "Monad",
    nativeCurrency: { name: "MON", symbol: "MON", decimals: 18 },
    rpcUrls: { default: { http: [CONFIG.rpcUrl] } },
  },
  transport: http(CONFIG.rpcUrl),
})

const account = privateKeyToAccount("0x...")
const walletClient = createWalletClient({
  account,
  chain: publicClient.chain,
  transport: http(CONFIG.rpcUrl),
})
```

This is your foundation. All other modules build on top of this.

## Authentication (Login Flow)

To access session-protected endpoints (API key management, account settings, etc.), you need to authenticate via wallet signature.

### Login Flow

```typescript
import { createWalletClient, http, privateKeyToAccount } from "viem"

const account = privateKeyToAccount("0x...")
const walletClient = createWalletClient({
  account,
  chain: {
    id: CONFIG.chainId,
    name: "Monad",
    nativeCurrency: { name: "MON", symbol: "MON", decimals: 18 },
    rpcUrls: { default: { http: [CONFIG.rpcUrl] } },
  },
  transport: http(CONFIG.rpcUrl),
})

// Step 1: Request nonce
const nonceRes = await fetch(`${CONFIG.apiUrl}/auth/nonce`, {
  method: "POST",
  headers: { "Content-Type": "application/json" },
  body: JSON.stringify({ address: account.address }),
})
const { nonce } = await nonceRes.json()

// Step 2: Sign the nonce
const signature = await walletClient.signMessage({ message: nonce })

// Step 3: Create session
const sessionRes = await fetch(`${CONFIG.apiUrl}/auth/session`, {
  method: "POST",
  headers: { "Content-Type": "application/json" },
  body: JSON.stringify({
    signature,
    nonce,
    chain_id: CONFIG.chainId,
  }),
})

// Extract session cookie from response headers
const sessionCookie = sessionRes.headers.get("set-cookie")
const { account_info } = await sessionRes.json()

console.log("Logged in as:", account_info.account_id)
```

### Using Session Cookie

```typescript
// Use session cookie for authenticated requests
const headers = { Cookie: sessionCookie }

// Example: Create API Key (requires session)
const apiKeyRes = await fetch(`${CONFIG.apiUrl}/api-key`, {
  method: "POST",
  headers: { ...headers, "Content-Type": "application/json" },
  body: JSON.stringify({ name: "My Bot", expires_in_days: 365 }),
})
const { api_key } = await apiKeyRes.json()
console.log("API Key:", api_key) // Store this securely!
```

### Logout

```typescript
await fetch(`${CONFIG.apiUrl}/auth/delete_session`, {
  method: "DELETE",
  headers: { Cookie: sessionCookie },
})
```

### TypeScript Interfaces

```typescript
interface AuthNonceRequest {
  address: string
}

interface AuthNonceResponse {
  nonce: string
}

interface AuthSessionRequest {
  signature: string
  nonce: string
  chain_id: number
  wallet_address?: string // Optional
}

interface AuthSessionResponse {
  account_info: {
    account_id: string
    nickname: string
    bio: string
    image_uri: string
  }
}
```

## Core Concepts

### Bonding Curve

Tokens on NadFun start on a bonding curve. The curve defines price and availability:

- **Real reserves**: Actual MON and tokens in the pool
- **Virtual reserves**: Initial pseudo-reserves for curve math
- **K constant**: Maintains x\*y=k formula for price
- **Target**: How many tokens must be sold to graduate

Get curve state with `getCurveState(token)` → see **QUOTE.md**

### Graduation

When enough tokens are bought:

1. Curve reaches target reserve
2. Liquidity moves to Uniswap V3 pool
3. Token transitions from bonding curve to DEX
4. `isGraduated(token)` returns true

Check progress with `getProgress(token)` (0-10000 = 0-100%)

### Action IDs

The `actionId` parameter in token creation identifies the type of action:

| actionId | Description    |
| -------- | -------------- |
| 1        | Token Creation |

Always use `actionId: 1` when calling the `create` function.

### Permit Signatures

EIP-2612 lets wallets sign approval transactions instead of sending separate approve() calls:

1. Generate signature: `generatePermitSignature(token, spender, amount, deadline)`
2. Use in trade: `sellPermit({ ...params, ...signature })`
3. No separate approve needed—saves gas

See **TRADING.md** for details.

## Common Patterns

### Pattern 1: Simple Trade

```typescript
// Get quote (3 args: token, amountIn, isBuy)
const [router, amountOut] = await publicClient.readContract({
  address: LENS,
  abi: lensAbi,
  functionName: "getAmountOut",
  args: [token, amountIn, true], // true = buy
})

// Buy with slippage protection (1 tuple arg)
const minOut = (amountOut * BigInt(995)) / BigInt(1000) // 0.5% slippage
const deadline = BigInt(Math.floor(Date.now() / 1000) + 300)
const tx = await walletClient.writeContract({
  address: router, // Use router returned from getAmountOut
  abi: bondingCurveRouterAbi,
  functionName: "buy",
  args: [
    {
      amountOutMin: minOut,
      token: token,
      to: account.address,
      deadline: deadline,
    },
  ],
  value: amountIn,
})
```

See **TRADING.md** for full examples.

### Pattern 2: Launch Token

```typescript
import { bondingCurveRouterAbi } from "./abis/router"

// Requires API_KEY and deployFeeAmount (see CREATE.md for feeConfig())

// 1. Upload image to Agent API (raw binary, NOT formData)
const imageRes = await fetch(`${CONFIG.apiUrl}/agent/token/image`, {
  method: "POST",
  headers: {
    "X-API-Key": API_KEY,
    "Content-Type": "image/png", // or 'image/jpeg', 'image/webp', 'image/svg+xml'
  },
  body: imageBuffer, // raw binary data (Buffer, Blob, or ArrayBuffer)
})
const { image_uri: imageUri } = await imageRes.json()

// 2. Upload metadata to Agent API
const metadataRes = await fetch(`${CONFIG.apiUrl}/agent/token/metadata`, {
  method: "POST",
  headers: { "Content-Type": "application/json", "X-API-Key": API_KEY },
  body: JSON.stringify({
    name: "My Token",
    symbol: "MTK",
    description: "My awesome token",
    image_uri: imageUri,
  }),
})
const { metadata_uri: metadataUri } = await metadataRes.json()

// 3. Mine salt via Agent API
const saltRes = await fetch(`${CONFIG.apiUrl}/agent/salt`, {
  method: "POST",
  headers: { "Content-Type": "application/json", "X-API-Key": API_KEY },
  body: JSON.stringify({
    creator: account.address,
    name: "My Token",
    symbol: "MTK",
    metadata_uri: metadataUri,
  }),
})
const { salt } = await saltRes.json()

// 4. Create token on-chain
const tx = await walletClient.writeContract({
  address: BONDING_CURVE_ROUTER,
  abi: bondingCurveRouterAbi,
  functionName: "create",
  args: [
    {
      name: "My Token",
      symbol: "MTK",
      tokenURI: metadataUri,
      amountOut: 0n, // Set > 0n for initial buy amount (in tokens)
      salt: salt,
      actionId: 1, // Token creation action identifier (always 1 for create)
    },
  ],
  value: deployFeeAmount, // plus optional initial buy MON if amountOut > 0
  gas, // Use estimated gas (see below)
})

console.log("Transaction:", tx)

// Gas estimation (recommended over hardcoded values)
const gasEstimate = await publicClient.estimateContractGas({
  address: CONFIG.BONDING_CURVE_ROUTER,
  abi: bondingCurveRouterAbi,
  functionName: "create",
  args: [
    { name: "My Token", symbol: "MTK", tokenURI: metadataUri, amountOut: 0n, salt, actionId: 1 },
  ],
  value: deployFeeAmount,
  account: account.address,
})
const gas = (gasEstimate * 120n) / 100n // 20% buffer for safety
```

See **CREATE.md** for step-by-step.

## Prompts for AI Agents

Use these prompts to guide your work:

### Trading

- "Get a price quote for token X with 0.1 MON"
- "Buy 0.1 MON of token X with 1% slippage"
- "Sell all tokens with permit signature"
- "Check if token has graduated"

### Token Info

- "Get metadata for token address X"
- "Check my MON balance"
- "Get available tokens to buy before graduation"

### Creation

- "Launch a token called MyToken (MTK) with this image"
- "Mine a vanity address for my token"
- "Check token creation fees"

### Analysis

- "Calculate graduation progress for token X"
- "Get the bonding curve state for token X"
- "Track all swaps on the graduated token"
- "Analyze token creation rate"

## Required Files

For integration, you'll need:

```
abis/
├── curve.ts              # Bonding curve contract ABI
├── lens.ts               # Price quote ABI
├── router.ts             # DEX router ABI
├── token.ts              # ERC20 token ABI
└── v3*.ts                # Uniswap V3 ABIs

constants.ts              # Network configs, contract addresses
```

All ABIs are documented in **ABI.md**.

### ABI Import Guide

Each ABI can be copied from **ABI.md**. Reference the correct section:

| ABI                     | ABI.md Section                                    | Purpose                          |
| ----------------------- | ------------------------------------------------- | -------------------------------- |
| `bondingCurveRouterAbi` | [BondingCurveRouter ABI](#bondingcurverouter-abi) | Token creation, buy/sell         |
| `lensAbi`               | [Lens ABI](#lens-abi)                             | Price quotes, getAmountOut       |
| `curveAbi`              | [Curve ABI](#curve-abi)                           | Curve state, graduation check    |
| `tokenAbi`              | [Token ABI](#token-abi)                           | ERC20 operations, permit signing |

Example import pattern:

```typescript
// Copy the ABI from ABI.md into your project
import { bondingCurveRouterAbi } from "./abis/router"
import { lensAbi } from "./abis/lens"
```

## Installation

```bash
npm install viem
# or
pnpm add viem
# or
yarn add viem
```

## Dependencies

```json
{
  "viem": "^2.0.0"
}
```

Pure viem. No other blockchain libraries needed.

## Troubleshooting

### "No such contract"

You're on the wrong network. Check NETWORK constant matches your setup.

### "Token not graduated yet"

Query `getProgress()` via Lens contract. Returns 0-10000. Need 10000 (100%) to graduate.

### "Transaction reverted"

1. Check amountOutMin—slippage might be too high or curve moved
2. Verify deadline—transaction took too long
3. Check allowance—approve token before sell

## Next Steps

Pick a guide based on what you need:

- **Building a dex bot?** → TRADING.md
- **Creating a dashboard?** → INDEXER.md + QUOTE.md
- **Launching tokens?** → CREATE.md
- **Token info queries?** → TOKEN.md

Each guide has complete examples ready to copy.

## General Development Practices & Troubleshooting

### Type Safety Tips

Always use the `as const` assertion when working with ABIs in viem. All ABIs in this module are pre-declared with `as const` for full type inference:

```typescript
// Types are automatically narrowed
const result = await contract.read.getAmountOut([...])
// result type is precisely bigint (not bigint | undefined)
```

Use viem type helpers for type-safe conversions:

```typescript
import { Address, Hex } from "viem"
import { parseEther, formatEther } from "viem"

// Amounts
const wei = parseEther("1") // string -> bigint
const eth = formatEther(1000000000000000000n) // bigint -> string

// Addresses
const addr: Address = "0x..." // Validated address type

// Signatures
const sig: Hex = "0x..." // Hex string type
```

### Common ABI Errors

When interacting with smart contracts, you might encounter specific errors. Here's a table of common ABI-related errors and how to approach them:

| Error                   | Meaning                                                    |
| ----------------------- | ---------------------------------------------------------- |
| `InsufficientAmount`    | Output less than amountOutMin                              |
| `InsufficientAmountOut` | Insufficient output amount                                 |
| `DeadlineExpired`       | Deadline has passed                                        |
| `Unauthorized`          | Caller not authorized                                      |
| `AlreadyGraduated`      | Token already graduated to DEX                             |
| `BondingCurveLocked`    | Curve locked during graduation                             |
| `InvalidProof`          | Merkle proof verification failed (specific to claims)      |
| `AlreadyClaimed`        | Amount already claimed for this proof (specific to claims) |
| `NotClaimable`          | Token not eligible for claims yet (specific to claims)     |
| `InsufficientBalance`   | Treasury has insufficient MON balance (specific to claims) |

Check error types in viem with:

```typescript
import { ContractFunctionExecutionError } from 'viem'

try {
  await contract.write.buy([...]) // or any contract interaction
} catch (error) {
  if (error instanceof ContractFunctionExecutionError) {
    console.log(error.shortMessage) // "InsufficientAmount", etc.
  }
}
```

## [Additional Markdown]

### ABI.md

# NadFun ABIs - Smart Contract Interfaces

Comprehensive ABI reference for interacting with NadFun contracts using viem. All ABIs are exported as TypeScript const declarations for maximum type safety and performance.

## Table of Contents

1. [Lens ABI](#lens-abi) - Quote and progress queries
2. [Bonding Curve ABI](#bonding-curve-abi) - Curve pool management
3. [Router ABI](#router-abi) - Bonding curve trading
4. [Bonding Curve Router ABI](#bonding-curve-router-abi) - Token creation and curve trading
5. [DEX Router ABI](#dex-router-abi) - DEX trading
6. [ERC20 Token ABI](#erc20-token-abi) - ERC20 with permit support
7. [Creator Treasury ABI](#creator-treasury-abi) - Creator reward claims
8. [Uniswap V3 Pool ABI](#uniswap-v3-pool-abi) - Uniswap V3 Pool interfaces
9. [Uniswap V3 Factory ABI](#uniswap-v3-factory-abi) - Uniswap V3 Factory interfaces

---

## Lens ABI

**Purpose**: Read-only queries for price calculations and token progress.

```typescript
export const lensAbi = [
  {
    type: "function",
    name: "getAmountOut",
    inputs: [
      { name: "_token", type: "address", internalType: "address" },
      { name: "_amountIn", type: "uint256", internalType: "uint256" },
      { name: "_isBuy", type: "bool", internalType: "bool" },
    ],
    outputs: [
      { name: "router", type: "address", internalType: "address" },
      { name: "amountOut", type: "uint256", internalType: "uint256" },
    ],
    stateMutability: "view",
  },
  {
    type: "function",
    name: "getAmountIn",
    inputs: [
      { name: "_token", type: "address", internalType: "address" },
      { name: "_amountOut", type: "uint256", internalType: "uint256" },
      { name: "_isBuy", type: "bool", internalType: "bool" },
    ],
    outputs: [
      { name: "router", type: "address", internalType: "address" },
      { name: "amountIn", type: "uint256", internalType: "uint256" },
    ],
    stateMutability: "view",
  },
  {
    type: "function",
    name: "getProgress",
    inputs: [{ name: "_token", type: "address", internalType: "address" }],
    outputs: [{ name: "progress", type: "uint256", internalType: "uint256" }],
    stateMutability: "view",
  },
  {
    type: "function",
    name: "getInitialBuyAmountOut",
    inputs: [{ name: "amountIn", type: "uint256" }],
    outputs: [{ type: "uint256" }],
    stateMutability: "view",
  },
  {
    type: "function",
    name: "isGraduated",
    inputs: [{ name: "token", type: "address", internalType: "address" }],
    outputs: [{ name: "", type: "bool", internalType: "bool" }],
    stateMutability: "view",
  },
  {
    type: "function",
    name: "isLocked",
    inputs: [{ name: "token", type: "address", internalType: "address" }],
    outputs: [{ name: "", type: "bool", internalType: "bool" }],
    stateMutability: "view",
  },
  {
    type: "function",
    name: "availableBuyTokens",
    inputs: [{ name: "token", type: "address", internalType: "address" }],
    outputs: [
      { name: "availableBuyToken", type: "uint256", internalType: "uint256" },
      { name: "requiredMonAmount", type: "uint256", internalType: "uint256" },
    ],
    stateMutability: "view",
  },
] as const
```

---

## Bonding Curve ABI

**Purpose**: Core bonding curve pool management and operations.

```typescript
export const curveAbi = [
  {
    type: "function",
    name: "curves",
    inputs: [{ name: "token", type: "address", internalType: "address" }],
    outputs: [
      { name: "realMonReserve", type: "uint256", internalType: "uint256" },
      { name: "realTokenReserve", type: "uint256", internalType: "uint256" },
      { name: "virtualMonReserve", type: "uint256", internalType: "uint256" },
      { name: "virtualTokenReserve", type: "uint256", internalType: "uint256" },
      { name: "k", type: "uint256", internalType: "uint256" },
      { name: "targetTokenAmount", type: "uint256", internalType: "uint256" },
      { name: "initVirtualMonReserve", type: "uint256", internalType: "uint256" },
      { name: "initVirtualTokenReserve", type: "uint256", internalType: "uint256" },
    ],
    stateMutability: "view",
  },
  {
    type: "function",
    name: "feeConfig",
    inputs: [],
    outputs: [
      { name: "deployFeeAmount", type: "uint256", internalType: "uint256" },
      { name: "graduateFeeAmount", type: "uint256", internalType: "uint256" },
      { name: "protocolFee", type: "uint24", internalType: "uint24" },
    ],
    stateMutability: "view",
  },
  {
    type: "function",
    name: "isGraduated",
    inputs: [{ name: "token", type: "address", internalType: "address" }],
    outputs: [{ name: "", type: "bool", internalType: "bool" }],
    stateMutability: "view",
  },
  {
    type: "function",
    name: "isLocked",
    inputs: [{ name: "token", type: "address", internalType: "address" }],
    outputs: [{ name: "", type: "bool", internalType: "bool" }],
    stateMutability: "view",
  },
  {
    type: "function",
    name: "buy",
    inputs: [
      { name: "to", type: "address", internalType: "address" },
      { name: "token", type: "address", internalType: "address" },
    ],
    outputs: [{ name: "amountOut", type: "uint256", internalType: "uint256" }],
    stateMutability: "nonpayable", // This was missing in the original ABI.md
  },
  {
    type: "function",
    name: "sell",
    inputs: [
      { name: "to", type: "address", internalType: "address" },
      { name: "token", type: "address", internalType: "address" },
    ],
    outputs: [{ name: "amountOut", type: "uint256", internalType: "uint256" }],
    stateMutability: "nonpayable", // This was missing in the original ABI.md
  },
  {
    type: "function",
    name: "graduate",
    inputs: [{ name: "token", type: "address", internalType: "address" }],
    outputs: [],
    stateMutability: "nonpayable", // This was missing in the original ABI.md
  },
  {
    type: "function",
    name: "create", // Internal, use BondingCurveRouter instead
    inputs: [
      {
        name: "params",
        type: "tuple",
        internalType: "struct ICurve.TokenCreationParams",
        components: [
          { name: "creator", type: "address", internalType: "address" },
          { name: "name", type: "string", internalType: "string" },
          { name: "symbol", type: "string", internalType: "string" },
          { name: "tokenURI", type: "string", internalType: "string" },
          { name: "salt", type: "bytes32", internalType: "bytes32" },
          { name: "actionId", type: "uint8", internalType: "uint8" },
        ],
      },
    ],
    outputs: [
      { name: "token", type: "address", internalType: "address" },
      { name: "pool", type: "address", internalType: "address" },
    ],
    stateMutability: "nonpayable", // This was missing in the original ABI.md
  },
  {
    type: "function",
    name: "setConfig",
    inputs: [
      {
        name: "params",
        type: "tuple",
        internalType: "struct ICurve.SetConfigParams",
        components: [
          {
            name: "config",
            type: "tuple",
            internalType: "struct ICurve.Config",
            components: [
              { name: "virtualMonReserve", type: "uint256", internalType: "uint256" },
              { name: "virtualTokenReserve", type: "uint256", internalType: "uint256" },
              { name: "targetTokenAmount", type: "uint256", internalType: "uint256" },
            ],
          },
          {
            name: "feeConfig",
            type: "tuple",
            internalType: "struct ICurve.FeeConfig",
            components: [
              { name: "deployFeeAmount", type: "uint256", internalType: "uint256" },
              { name: "graduateFeeAmount", type: "uint256", internalType: "uint256" },
              { name: "protocolFee", type: "uint24", internalType: "uint24" },
            ],
          },
          {
            name: "antiSnipingConfig",
            type: "tuple",
            internalType: "struct ICurve.AntiSnipingConfig",
            components: [
              { name: "maxPenaltyBlocks", type: "uint256", internalType: "uint256" },
              { name: "penaltyBlocks", type: "uint256[]", internalType: "uint256[]" },
              { name: "penaltyRates", type: "uint256[]", internalType: "uint256[]" },
            ],
          },
        ],
      },
    ],
    outputs: [],
    stateMutability: "nonpayable", // This was missing in the original ABI.md
  },
  {
    type: "function",
    name: "config",
    inputs: [],
    outputs: [
      { name: "virtualMonReserve", type: "uint256", internalType: "uint256" },
      { name: "virtualTokenReserve", type: "uint256", internalType: "uint256" },
      { name: "targetTokenAmount", type: "uint256", internalType: "uint256" },
    ],
    stateMutability: "view",
  },
  {
    type: "function",
    name: "wMon",
    inputs: [],
    outputs: [{ name: "", type: "address", internalType: "address" }],
    stateMutability: "view",
  },
  {
    type: "function",
    name: "wMonReserve",
    inputs: [],
    outputs: [{ name: "", type: "uint256", internalType: "uint256" }],
    stateMutability: "view",
  },
  {
    type: "function",
    name: "foundationTreasury",
    inputs: [],
    outputs: [{ name: "", type: "address", internalType: "address" }],
    stateMutability: "view",
  },
  {
    type: "function",
    name: "createdAt",
    inputs: [{ name: "token", type: "address", internalType: "address" }],
    outputs: [{ name: "", type: "uint256", internalType: "uint256" }],
    stateMutability: "view",
  },
  {
    type: "event",
    name: "CurveCreate",
    inputs: [
      { name: "creator", type: "address", indexed: true, internalType: "address" },
      { name: "token", type: "address", indexed: true, internalType: "address" },
      { name: "pool", type: "address", indexed: true, internalType: "address" },
      { name: "name", type: "string", indexed: false, internalType: "string" },
      { name: "symbol", type: "string", indexed: false, internalType: "string" },
      { name: "tokenURI", type: "string", indexed: false, internalType: "string" },
      { name: "virtualMon", type: "uint256", indexed: false, internalType: "uint256" },
      { name: "virtualToken", type: "uint256", indexed: false, internalType: "uint256" },
      { name: "targetTokenAmount", type: "uint256", indexed: false, internalType: "uint256" },
    ],
    anonymous: false,
  },
  {
    type: "event",
    name: "CurveBuy",
    inputs: [
      { name: "sender", type: "address", indexed: true, internalType: "address" },
      { name: "token", type: "address", indexed: true, internalType: "address" },
      { name: "amountIn", type: "uint256", indexed: false, internalType: "uint256" },
      { name: "amountOut", type: "uint256", indexed: false, internalType: "uint256" },
    ],
    anonymous: false,
  },
  {
    type: "event",
    name: "CurveSell",
    inputs: [
      { name: "sender", type: "address", indexed: true, internalType: "address" },
      { name: "token", type: "address", indexed: true, internalType: "address" },
      { name: "amountIn", type: "uint256", indexed: false, internalType: "uint256" },
      { name: "amountOut", type: "uint256", indexed: false, internalType: "uint256" },
    ],
    anonymous: false,
  },
  {
    type: "event",
    name: "CurveSync",
    inputs: [
      { name: "token", type: "address", indexed: true, internalType: "address" },
      { name: "realMonReserve", type: "uint256", indexed: false, internalType: "uint256" },
      { name: "realTokenReserve", type: "uint256", indexed: false, internalType: "uint256" },
      { name: "virtualMonReserve", type: "uint256", indexed: false, internalType: "uint256" },
      { name: "virtualTokenReserve", type: "uint256", indexed: false, internalType: "uint256" },
    ],
    anonymous: false,
  },
  {
    type: "event",
    name: "CurveGraduate",
    inputs: [
      { name: "token", type: "address", indexed: true, internalType: "address" },
      { name: "pool", type: "address", indexed: true, internalType: "address" },
    ],
    anonymous: false,
  },
  {
    type: "event",
    name: "CurveTokenLocked",
    inputs: [{ name: "token", type: "address", indexed: true, internalType: "address" }],
    anonymous: false,
  },
] as const
```

---

## Router ABI

**Purpose**: Low-level DEX router for swaps without token creation.

```typescript
export const routerAbi = [
  {
    type: "function",
    name: "buy",
    inputs: [
      {
        name: "params",
        type: "tuple",
        internalType: "struct IRouter.BuyParams", // Added internalType
        components: [
          { name: "amountOutMin", type: "uint256", internalType: "uint256" },
          { name: "token", type: "address", internalType: "address" },
          { name: "to", type: "address", internalType: "address" },
          { name: "deadline", type: "uint256", internalType: "uint256" },
        ],
      },
    ],
    outputs: [{ name: "amountOut", type: "uint256", internalType: "uint256" }],
    stateMutability: "payable",
  },
  {
    type: "function",
    name: "sell",
    inputs: [
      {
        name: "params",
        type: "tuple",
        internalType: "struct IRouter.SellParams", // Added internalType
        components: [
          { name: "amountIn", type: "uint256", internalType: "uint256" },
          { name: "amountOutMin", type: "uint256", internalType: "uint256" },
          { name: "token", type: "address", internalType: "address" },
          { name: "to", type: "address", internalType: "address" },
          { name: "deadline", type: "uint256", internalType: "uint256" },
        ],
      },
    ],
    outputs: [{ name: "amountOut", type: "uint256", internalType: "uint256" }],
    stateMutability: "nonpayable",
  },
  {
    type: "function",
    name: "sellPermit",
    inputs: [
      {
        name: "params",
        type: "tuple",
        internalType: "struct IRouter.SellPermitParams", // Added internalType
        components: [
          { name: "amountIn", type: "uint256", internalType: "uint256" },
          { name: "amountOutMin", type: "uint256", internalType: "uint256" },
          { name: "amountAllowance", type: "uint256", internalType: "uint256" },
          { name: "token", type: "address", internalType: "address" },
          { name: "to", type: "address", internalType: "address" },
          { name: "deadline", type: "uint256", internalType: "uint256" },
          { name: "v", type: "uint8", internalType: "uint8" },
          { name: "r", type: "bytes32", internalType: "bytes32" },
          { name: "s", type: "bytes32", internalType: "bytes32" },
        ],
      },
    ],
    outputs: [{ name: "amountOut", type: "uint256", internalType: "uint256" }],
    stateMutability: "nonpayable",
  },
] as const
```

---

## Bonding Curve Router ABI

**Purpose**: Complete bonding curve operations including token creation and trading.

```typescript
export const bondingCurveRouterAbi = [
  {
    type: "function",
    name: "create",
    inputs: [
      {
        name: "params",
        type: "tuple",
        internalType: "struct IBondingCurveRouter.TokenCreationParams", // Added internalType
        components: [
          { name: "name", type: "string", internalType: "string" },
          { name: "symbol", type: "string", internalType: "string" },
          { name: "tokenURI", type: "string", internalType: "string" },
          { name: "amountOut", type: "uint256", internalType: "uint256" },
          { name: "salt", type: "bytes32", internalType: "bytes32" },
          { name: "actionId", type: "uint8", internalType: "uint8" },
        ],
      },
    ],
    outputs: [
      { name: "token", type: "address", internalType: "address" },
      { name: "pool", type: "address", internalType: "address" },
    ],
    stateMutability: "payable",
  },
  {
    type: "function",
    name: "buy",
    inputs: [
      {
        name: "params",
        type: "tuple",
        internalType: "struct IBondingCurveRouter.BuyParams", // Added internalType
        components: [
          { name: "amountOutMin", type: "uint256", internalType: "uint256" },
          { name: "token", type: "address", internalType: "address" },
          { name: "to", type: "address", internalType: "address" },
          { name: "deadline", type: "uint256", internalType: "uint256" },
        ],
      },
    ],
    outputs: [], // Original ABI had amountOut, but this is the bonding curve router's buy
    stateMutability: "payable",
  },
  {
    type: "function",
    name: "sell",
    inputs: [
      {
        name: "params",
        type: "tuple",
        internalType: "struct IBondingCurveRouter.SellParams", // Added internalType
        components: [
          { name: "amountIn", type: "uint256", internalType: "uint256" },
          { name: "amountOutMin", type: "uint256", internalType: "uint256" },
          { name: "token", type: "address", internalType: "address" },
          { name: "to", type: "address", internalType: "address" },
          { name: "deadline", type: "uint256", internalType: "uint256" },
        ],
      },
    ],
    outputs: [], // Original ABI had amountOut, but this is the bonding curve router's sell
    stateMutability: "nonpayable",
  },
  {
    type: "function",
    name: "sellPermit",
    inputs: [
      {
        name: "params",
        type: "tuple",
        internalType: "struct IBondingCurveRouter.SellPermitParams", // Added internalType
        components: [
          { name: "amountIn", type: "uint256", internalType: "uint256" },
          { name: "amountOutMin", type: "uint256", internalType: "uint256" },
          { name: "amountAllowance", type: "uint256", internalType: "uint256" },
          { name: "token", type: "address", internalType: "address" },
          { name: "to", type: "address", internalType: "address" },
          { name: "deadline", type: "uint256", internalType: "uint256" },
          { name: "v", type: "uint8", internalType: "uint8" },
          { name: "r", type: "bytes32", internalType: "bytes32" },
          { name: "s", type: "bytes32", internalType: "bytes32" },
        ],
      },
    ],
    outputs: [], // Original ABI had amountOut, but this is the bonding curve router's sellPermit
    stateMutability: "nonpayable",
  },
  {
    type: "function",
    name: "getAmountOutWithFee",
    inputs: [
      { name: "token", type: "address", internalType: "address" },
      { name: "amountIn", type: "uint256", internalType: "uint256" },
      { name: "isBuy", type: "bool", internalType: "bool" },
    ],
    outputs: [{ name: "amountOut", type: "uint256", internalType: "uint256" }],
    stateMutability: "view",
  },
  {
    type: "function",
    name: "getAmountInWithFee",
    inputs: [
      { name: "token", type: "address", internalType: "address" },
      { name: "amountOut", type: "uint256", internalType: "uint256" },
      { name: "isBuy", type: "bool", internalType: "bool" },
    ],
    outputs: [{ name: "amountIn", type: "uint256", internalType: "uint256" }],
    stateMutability: "view",
  },
  {
    type: "function",
    name: "availableBuyTokens",
    inputs: [{ name: "token", type: "address", internalType: "address" }],
    outputs: [
      { name: "availableBuyToken", type: "uint256", internalType: "uint256" },
      { name: "requiredMonAmount", type: "uint256", internalType: "uint256" },
    ],
    stateMutability: "view",
  },
  {
    type: "function",
    name: "curve",
    inputs: [],
    outputs: [{ name: "", type: "address", internalType: "address" }],
    stateMutability: "view",
  },
  {
    type: "function",
    name: "wMon",
    inputs: [],
    outputs: [{ name: "", type: "address", internalType: "address" }],
    stateMutability: "view",
  },
] as const
```

---

## DEX Router ABI

**Purpose**: Uniswap V3-style DEX trading after token graduation.

```typescript
export const dexRouterAbi = [
  {
    type: "function",
    name: "buy",
    inputs: [
      {
        name: "params",
        type: "tuple",
        internalType: "struct IDexRouter.BuyParams", // Added internalType
        components: [
          { name: "amountOutMin", type: "uint256", internalType: "uint256" },
          { name: "token", type: "address", internalType: "address" },
          { name: "to", type: "address", internalType: "address" },
          { name: "deadline", type: "uint256", internalType: "uint256" },
        ],
      },
    ],
    outputs: [{ name: "amountOut", type: "uint256", internalType: "uint256" }],
    stateMutability: "payable",
  },
  {
    type: "function",
    name: "sell",
    inputs: [
      {
        name: "params",
        type: "tuple",
        internalType: "struct IDexRouter.SellParams", // Added internalType
        components: [
          { name: "amountIn", type: "uint256", internalType: "uint256" },
          { name: "amountOutMin", type: "uint256", internalType: "uint256" },
          { name: "token", type: "address", internalType: "address" },
          { name: "to", type: "address", internalType: "address" },
          { name: "deadline", type: "uint256", internalType: "uint256" },
        ],
      },
    ],
    outputs: [{ name: "amountOut", type: "uint256", internalType: "uint256" }],
    stateMutability: "nonpayable",
  },
  {
    type: "function",
    name: "sellPermit",
    inputs: [
      {
        name: "params",
        type: "tuple",
        internalType: "struct IDexRouter.SellPermitParams", // Added internalType
        components: [
          { name: "amountIn", type: "uint256", internalType: "uint256" },
          { name: "amountOutMin", type: "uint256", internalType: "uint256" },
          { name: "amountAllowance", type: "uint256", internalType: "uint256" },
          { name: "token", type: "address", internalType: "address" },
          { name: "to", type: "address", internalType: "address" },
          { name: "deadline", type: "uint256", internalType: "uint256" },
          { name: "v", type: "uint8", internalType: "uint8" },
          { name: "r", type: "bytes32", internalType: "bytes32" },
          { name: "s", type: "bytes32", internalType: "bytes32" },
        ],
      },
    ],
    outputs: [{ name: "amountOut", type: "uint256", internalType: "uint256" }],
    stateMutability: "nonpayable",
  },
  {
    type: "function",
    name: "exactOutBuy",
    inputs: [
      {
        name: "params",
        type: "tuple",
        internalType: "struct IDexRouter.ExactOutBuyParams", // Added internalType
        components: [
          { name: "amountInMax", type: "uint256", internalType: "uint256" },
          { name: "amountOut", type: "uint256", internalType: "uint256" },
          { name: "token", type: "address", internalType: "address" },
          { name: "to", type: "address", internalType: "address" },
          { name: "deadline", type: "uint256", internalType: "uint256" },
        ],
      },
    ],
    outputs: [{ name: "amountIn", type: "uint256", internalType: "uint256" }],
    stateMutability: "payable",
  },
  {
    type: "function",
    name: "exactOutSell",
    inputs: [
      {
        name: "params",
        type: "tuple",
        internalType: "struct IDexRouter.ExactOutSellParams", // Added internalType
        components: [
          { name: "amountInMax", type: "uint256", internalType: "uint256" },
          { name: "amountOut", type: "uint256", internalType: "uint256" },
          { name: "token", type: "address", internalType: "address" },
          { name: "to", type: "address", internalType: "address" },
          { name: "deadline", type: "uint256", internalType: "uint256" },
        ],
      },
    ],
    outputs: [{ name: "amountIn", type: "uint256", internalType: "uint256" }],
    stateMutability: "nonpayable",
  },
  {
    type: "function",
    name: "exactOutSellPermit",
    inputs: [
      {
        name: "params",
        type: "tuple",
        internalType: "struct IDexRouter.ExactOutSellPermitParams", // Added internalType
        components: [
          { name: "amountInMax", type: "uint256", internalType: "uint256" },
          { name: "amountOut", type: "uint256", internalType: "uint256" },
          { name: "amountAllowance", type: "uint256", internalType: "uint256" },
          { name: "token", type: "address", internalType: "address" },
          { name: "to", type: "address", internalType: "address" },
          { name: "deadline", type: "uint256", internalType: "uint256" },
          { name: "v", type: "uint8", internalType: "uint8" },
          { name: "r", type: "bytes32", internalType: "bytes32" },
          { name: "s", type: "bytes32", internalType: "bytes32" },
        ],
      },
    ],
    outputs: [{ name: "amountIn", type: "uint256", internalType: "uint256" }],
    stateMutability: "nonpayable",
  },
  {
    type: "function",
    name: "splitAmountAndFee",
    inputs: [
      { name: "amount", type: "uint256", internalType: "uint256" },
      { name: "isBuy", type: "bool", internalType: "bool" },
    ],
    outputs: [
      { name: "amount", type: "uint256", internalType: "uint256" },
      { name: "fee", type: "uint256", internalType: "uint256" },
    ],
    stateMutability: "view",
  },
  {
    type: "function",
    name: "getAmountOut",
    inputs: [
      { name: "token", type: "address", internalType: "address" },
      { name: "amountIn", type: "uint256", internalType: "uint256" },
      { name: "isBuy", type: "bool", internalType: "bool" },
    ],
    outputs: [{ name: "amountOut", type: "uint256", internalType: "uint256" }],
    stateMutability: "view",
  },
  {
    type: "function",
    name: "getAmountIn",
    inputs: [
      { name: "token", type: "address", internalType: "address" },
      { name: "amountOut", type: "uint256", internalType: "uint256" },
      { name: "isBuy", type: "bool", internalType: "bool" },
    ],
    outputs: [{ name: "amountIn", type: "uint256", internalType: "uint256" }],
    stateMutability: "view",
  },
  {
    type: "function",
    name: "calculateFeeAmount",
    inputs: [{ name: "amount", type: "uint256", internalType: "uint256" }],
    outputs: [{ name: "feeAmount", type: "uint256", internalType: "uint256" }],
    stateMutability: "view",
  },
  {
    type: "event",
    name: "DexRouterBuy",
    inputs: [
      { name: "sender", type: "address", indexed: true, internalType: "address" },
      { name: "token", type: "address", indexed: true, internalType: "address" },
      { name: "amountIn", type: "uint256", indexed: false, internalType: "uint256" },
      { name: "amountOut", type: "uint256", indexed: false, internalType: "uint256" },
    ],
    anonymous: false,
  },
  {
    type: "event",
    name: "DexRouterSell",
    inputs: [
      { name: "sender", type: "address", indexed: true, internalType: "address" },
      { name: "token", type: "address", indexed: true, internalType: "address" },
      { name: "amountIn", type: "uint256", indexed: false, internalType: "uint256" },
      { name: "amountOut", type: "uint256", indexed: false, internalType: "uint256" },
    ],
    anonymous: false,
  },
] as const
```

---

## ERC20 Token ABI

**Purpose**: ERC20 token with ERC-2612 permit support for gasless approvals.

```typescript
export const erc20Abi = [
  {
    type: "function",
    name: "transfer",
    inputs: [
      { name: "to", type: "address", internalType: "address" },
      { name: "amount", type: "uint256", internalType: "uint256" },
    ],
    outputs: [{ name: "", type: "bool", internalType: "bool" }],
    stateMutability: "nonpayable",
  },
  {
    type: "function",
    name: "transferFrom",
    inputs: [
      { name: "from", type: "address", internalType: "address" },
      { name: "to", type: "address", internalType: "address" },
      { name: "amount", type: "uint256", internalType: "uint256" },
    ],
    outputs: [{ name: "", type: "bool", internalType: "bool" }],
    stateMutability: "nonpayable",
  },
  {
    type: "function",
    name: "approve",
    inputs: [
      { name: "spender", type: "address", internalType: "address" },
      { name: "amount", type: "uint256", internalType: "uint256" },
    ],
    outputs: [{ name: "", type: "bool", internalType: "bool" }],
    stateMutability: "nonpayable",
  },
  {
    type: "function",
    name: "permit",
    inputs: [
      { name: "owner", type: "address", internalType: "address" },
      { name: "spender", type: "address", internalType: "address" },
      { name: "value", type: "uint256", internalType: "uint256" },
      { name: "deadline", type: "uint256", internalType: "uint256" },
      { name: "v", type: "uint8", internalType: "uint8" },
      { name: "r", type: "bytes32", internalType: "bytes32" },
      { name: "s", type: "bytes32", internalType: "bytes32" },
    ],
    outputs: [],
    stateMutability: "nonpayable",
  },
  {
    type: "function",
    name: "burn",
    inputs: [{ name: "amount", type: "uint256", internalType: "uint256" }],
    outputs: [],
    stateMutability: "nonpayable",
  },
  {
    type: "function",
    name: "burnFrom",
    inputs: [
      { name: "account", type: "address", internalType: "address" },
      { name: "amount", type: "uint256", internalType: "uint256" },
    ],
    outputs: [],
    stateMutability: "nonpayable",
  },
  {
    type: "function",
    name: "setIsListed",
    inputs: [],
    outputs: [],
    stateMutability: "nonpayable",
  },
  {
    type: "function",
    name: "balanceOf",
    inputs: [{ name: "account", type: "address", internalType: "address" }],
    outputs: [{ name: "", type: "uint256", internalType: "uint256" }],
    stateMutability: "view",
  },
  {
    type: "function",
    name: "allowance",
    inputs: [
      { name: "owner", type: "address", internalType: "address" },
      { name: "spender", type: "address", internalType: "address" },
    ],
    outputs: [{ name: "", type: "uint256", internalType: "uint256" }],
    stateMutability: "view",
  },
  {
    type: "function",
    name: "nonces",
    inputs: [{ name: "owner", type: "address", internalType: "address" }],
    outputs: [{ name: "", type: "uint256", internalType: "uint256" }],
    stateMutability: "view",
  },
  {
    type: "function",
    name: "totalSupply",
    inputs: [],
    outputs: [{ name: "", type: "uint256", internalType: "uint256" }],
    stateMutability: "view",
  },
  {
    type: "function",
    name: "tokenURI",
    inputs: [],
    outputs: [{ name: "", type: "string", internalType: "string" }],
    stateMutability: "view",
  },
  {
    type: "function",
    name: "DOMAIN_SEPARATOR",
    inputs: [],
    outputs: [{ name: "", type: "bytes32", internalType: "bytes32" }],
    stateMutability: "view",
  },
  {
    type: "event",
    name: "Transfer",
    inputs: [
      { name: "from", type: "address", indexed: true, internalType: "address" },
      { name: "to", type: "address", indexed: true, internalType: "address" },
      { name: "value", type: "uint256", indexed: false, internalType: "uint256" },
    ],
    anonymous: false,
  },
  {
    type: "event",
    name: "Approval",
    inputs: [
      { name: "owner", type: "address", indexed: true, internalType: "address" },
      { name: "spender", type: "address", indexed: true, internalType: "address" },
      { name: "value", type: "uint256", indexed: false, internalType: "uint256" },
    ],
    anonymous: false,
  },
] as const
```

---

## Creator Treasury ABI

**Purpose**: Creator reward claims.

```typescript
export const creatorTreasuryAbi = [
  {
    type: "function",
    name: "claim",
    inputs: [
      { name: "tokens", type: "address[]", internalType: "address[]" },
      { name: "amounts", type: "uint256[]", internalType: "uint256[]" },
      { name: "merkleProofs", type: "bytes32[][]", internalType: "bytes32[][]" },
    ],
    outputs: [],
    stateMutability: "nonpayable",
  },
  {
    type: "event",
    name: "Claim",
    inputs: [
      { name: "token", type: "address", indexed: true, internalType: "address" },
      { name: "creator", type: "address", indexed: true, internalType: "address" },
      { name: "amount", type: "uint256", indexed: false, internalType: "uint256" },
    ],
    anonymous: false,
  },
] as const
```

---

## Uniswap V3 Pool ABI

**Purpose**: Uniswap V3 Pool interfaces for DEX event indexing and state queries.

```typescript
export const uniswapV3PoolAbi = [
  {
    type: "event",
    name: "Swap",
    inputs: [
      { name: "sender", type: "address", indexed: true, internalType: "address" },
      { name: "recipient", type: "address", indexed: true, internalType: "address" },
      { name: "amount0", type: "int256", indexed: false, internalType: "int256" },
      { name: "amount1", type: "int256", indexed: false, internalType: "int256" },
      { name: "sqrtPriceX96", type: "uint160", indexed: false, internalType: "uint160" },
      { name: "liquidity", type: "uint128", indexed: false, internalType: "uint128" },
      { name: "tick", type: "int24", indexed: false, internalType: "int24" },
    ],
    anonymous: false,
  },
  {
    type: "function",
    name: "token0",
    inputs: [],
    outputs: [{ name: "", type: "address", internalType: "address" }],
    stateMutability: "view",
  },
  {
    type: "function",
    name: "token1",
    inputs: [],
    outputs: [{ name: "", type: "address", internalType: "address" }],
    stateMutability: "view",
  },
  {
    type: "function",
    name: "fee",
    inputs: [],
    outputs: [{ name: "", type: "uint24", internalType: "uint24" }],
    stateMutability: "view",
  },
  {
    type: "function",
    name: "liquidity",
    inputs: [],
    outputs: [{ name: "", type: "uint128", internalType: "uint128" }],
    stateMutability: "view",
  },
  {
    type: "function",
    name: "slot0",
    inputs: [],
    outputs: [
      { name: "sqrtPriceX96", type: "uint160", internalType: "uint160" },
      { name: "tick", type: "int24", internalType: "int24" },
      { name: "observationIndex", type: "uint16", internalType: "uint16" },
      { name: "observationCardinality", type: "uint16", internalType: "uint16" },
      { name: "observationCardinalityNext", type: "uint16", internalType: "uint16" },
      { name: "feeProtocol", type: "uint8", internalType: "uint8" },
      { name: "unlocked", type: "bool", internalType: "bool" },
    ],
    stateMutability: "view",
  },
] as const
```

---

## Uniswap V3 Factory ABI

**Purpose**: Uniswap V3 Factory interfaces for pool discovery.

```typescript
export const uniswapV3FactoryAbi = [
  {
    type: "function",
    name: "getPool",
    inputs: [
      { name: "tokenA", type: "address", internalType: "address" },
      { name: "tokenB", type: "address", internalType: "address" },
      { name: "fee", type: "uint24", internalType: "uint24" },
    ],
    outputs: [{ name: "pool", type: "address", internalType: "address" }],
    stateMutability: "view",
  },
] as const
```

### AGENT-API.md

# Agent API Skill - REST API for Trading Data & Token Info

Integrated REST API for AI agents and external services. Provides trading data, token information, holdings, and token creation functionalities.

## Overview

| Feature                | Endpoint                               | Description                             |
| ---------------------- | -------------------------------------- | --------------------------------------- |
| Chart Data             | `GET /agent/chart/:token_id`           | OHLCV chart data                        |
| Swap History           | `GET /agent/swap-history/:token_id`    | Transaction history                     |
| Market Data            | `GET /agent/market/:token_id`          | Current market data                     |
| Metrics                | `GET /agent/metrics/:token_id`         | Trading metrics                         |
| Token Info             | `GET /agent/token/:token_id`           | Token information                       |
| Holdings               | `GET /agent/holdings/:account_id`      | User holdings                           |
| Upload Image           | `POST /agent/token/image`              | Image upload                            |
| Upload Metadata        | `POST /agent/token/metadata`           | Metadata upload                         |
| Created Tokens         | `GET /agent/token/created/:account_id` | List of created tokens                  |
| Mine Salt              | `POST /agent/salt`                     | Salt mining for token address           |
| **API Key Management** |                                        |                                         |
| Create API Key         | `POST /api-key`                        | Generate new API key (session required) |
| List API Keys          | `GET /api-key`                         | List your API keys (session required)   |
| Revoke API Key         | `DELETE /api-key/:id`                  | Deactivate API key (session required)   |

## Authentication

All Agent APIs require an `X-API-Key` header.

```typescript
const headers = { "X-API-Key": "nadfun_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx" }
```

**Rate Limit:** 60 req/min per API Key

### Excluded Origins (No API Key Required)

| Origin                                        | Rate Limit                    |
| --------------------------------------------- | ----------------------------- |
| nad.fun, nadapp.net, _.nad.fun, _.symphony.io | None                          |
| localhost:\*                                  | None                          |
| Other external origins                        | 60 req/min (API Key required) |

---

## API Key Management

> **Note:** API Key management requires a session cookie from nad.fun login. Login via wallet on [nad.fun](https://nad.fun) first.

> **Limit:** Maximum 5 API keys per account. Delete existing keys if you need more.

### 1. Create API Key (`POST /api-key`)

Generate a new API key. Requires session cookie (login).

```bash
curl -X POST https://api.nadapp.net/api-key \
  -H "Content-Type: application/json" \
  -H "Cookie: session=<your_session_cookie>" \
  -d '{
    "name": "My Trading Bot",
    "description": "External service integration",
    "expires_in_days": 365
  }'
```

**Request Body:**

| Field             | Type   | Required | Description                                     |
| ----------------- | ------ | -------- | ----------------------------------------------- |
| `name`            | string | Yes      | API Key name                                    |
| `description`     | string | No       | Description                                     |
| `expires_in_days` | number | No       | Expiration period in days. null = never expires |

**Response:**

```json
{
  "id": 7185139933124608001,
  "api_key": "nadfun_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
  "key_prefix": "nadfun_xxxxxxxx",
  "name": "My Trading Bot"
}
```

> **Important:** The `api_key` is only returned **once** at creation. Store it securely!

**Browser Console Method (after login to nad.fun):**

```javascript
fetch("/api-key", {
  method: "POST",
  headers: { "Content-Type": "application/json" },
  body: JSON.stringify({
    name: "My API Key",
    expires_in_days: 365,
  }),
})
  .then((r) => r.json())
  .then(console.log)
```

---

### 2. List API Keys (`GET /api-key`)

Retrieve your API keys. Requires session cookie.

```bash
curl https://api.nadapp.net/api-key \
  -H "Cookie: session=<your_session_cookie>"
```

**Response:**

```json
{
  "api_keys": [
    {
      "id": 7185139933124608001,
      "key_prefix": "nadfun_xxxxxxxx",
      "name": "My Trading Bot",
      "description": "External service integration",
      "owner_address": "0x1234...",
      "is_active": true,
      "created_at": "2025-02-02T10:00:00Z",
      "expires_at": "2026-02-02T10:00:00Z",
      "last_used_at": "2025-02-02T12:30:00Z",
      "request_count": 1523
    }
  ],
  "total": 1
}
```

---

### 3. Revoke API Key (`DELETE /api-key/:id`)

Deactivate an API key. Requires session cookie.

```bash
curl -X DELETE https://api.nadapp.net/api-key/7185139933124608001 \
  -H "Cookie: session=<your_session_cookie>"
```

**Response:**

```json
{
  "success": true
}
```

---

### API Key TypeScript Interfaces

```typescript
interface CreateApiKeyRequest {
  name: string
  description?: string
  expires_in_days?: number // null = never expires
}

interface CreateApiKeyResponse {
  id: number // Snowflake ID
  api_key: string // Only returned once!
  key_prefix: string
  name: string
}

interface ApiKeyInfo {
  id: number // Snowflake ID
  key_prefix: string
  name: string
  description?: string
  owner_address?: string
  is_active: boolean
  created_at: string
  expires_at?: string
  last_used_at?: string
  request_count: number
}

interface ApiKeyListResponse {
  api_keys: ApiKeyInfo[]
  total: number
}
```

---

### Rate Limit Headers

All API Key requests include these response headers:

| Header               | Value | Description                 |
| -------------------- | ----- | --------------------------- |
| `X-RateLimit-Limit`  | 60    | Requests allowed per minute |
| `X-RateLimit-Window` | 1m    | Rate limit window           |

**Rate Limit Exceeded (429):**

```json
{
  "error": "Rate limit exceeded",
  "retry_after": 1
}
```

---

### API Key Expiration

API keys have an optional expiration date set at creation (`expires_in_days`). When an API key expires:

- All requests with the expired key return **401 Unauthorized**
- The key cannot be reactivated
- You must create a new API key via `POST /api-key` (requires login session)

**To check expiration:** Use `GET /api-key` to view `expires_at` for each key.

**To renew:** Create a new API key before the current one expires, then update your application.

---

### Security Best Practices

1. **Store securely**: API key is only shown once at creation
2. **Use environment variables**: Never hardcode in source code
3. **Set expiration**: Rotate keys periodically
4. **Revoke immediately**: If key is compromised, revoke via DELETE endpoint
5. **Monitor expiration**: Check `expires_at` regularly and renew before expiry

```bash
# Environment variable example
export NAD_API_KEY="nadfun_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"
```

```typescript
// Usage in code
const apiKey = process.env.NAD_API_KEY
const headers = { "X-API-Key": apiKey }
```

## Setup

```typescript
const NETWORK = "mainnet" // 'testnet' | 'mainnet'
const CONFIG = {
  testnet: {
    apiUrl: "https://dev-api.nad.fun",
  },
  mainnet: {
    apiUrl: "https://api.nadapp.net",
  },
}[NETWORK]

const API_KEY = "nadfun_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"
const headers = { "X-API-Key": API_KEY }
```

---

## 1. Chart Data

Retrieve OHLCV price chart data for tokens.

```typescript
interface BarResponse {
  k: string // Chart type
  t: number[] // Timestamp array (seconds)
  o: string[] // Open price array
  h: string[] // High price array
  l: string[] // Low price array
  c: string[] // Close price array
  v: string[] // Volume array
  s: string // Status: 'ok', 'error', 'no_data'
}

// Query params
interface ChartParams {
  resolution: "1" | "5" | "15" | "30" | "60" | "240" | "1D" // Required
  from: number // Unix timestamp (Required)
  to: number // Unix timestamp (Required)
  countback?: number // Maximum number of candles (default: 500, max: 3000)
  chart_type?: "price" | "price_usd" | "market_cap" | "market_cap_usd"
}

async function getChartData(tokenId: string, params: ChartParams): Promise<BarResponse> {
  const url = new URL(`${CONFIG.apiUrl}/agent/chart/${tokenId}`)
  url.search = new URLSearchParams(params as any).toString()

  const res = await fetch(url, { headers })
  return res.json()
}

// Example
const chart = await getChartData("0x1234...", {
  resolution: "60",
  from: Math.floor(Date.now() / 1000) - 86400,
  to: Math.floor(Date.now() / 1000),
})
console.log("Prices:", chart.c)
```

---

## 2. Swap History

Retrieve token swap/transaction history.

```typescript
interface SwapInfo {
  event_type: "BUY" | "SELL"
  native_amount: string
  token_amount: string
  native_price: string
  value: string
  transaction_hash: string
  created_at: number
}

interface AccountInfo {
  account_id: string
  nickname: string
  bio: string
  image_uri: string
}

interface TokenSwapResponse {
  swaps: Array<{
    account_info: AccountInfo
    swap_info: SwapInfo
  }>
  total_count: number
}

// Query params
interface SwapHistoryParams {
  page?: number
  limit?: number
  direction?: "ASC" | "DESC"
  trade_type?: "BUY" | "SELL" | "ALL"
  volume_ranges?: string // 'small', 'medium', 'large' (comma separated)
  account_id?: string
}

async function getSwapHistory(
  tokenId: string,
  params?: SwapHistoryParams,
): Promise<TokenSwapResponse> {
  const url = new URL(`${CONFIG.apiUrl}/agent/swap-history/${tokenId}`)
  if (params) url.search = new URLSearchParams(params as any).toString()

  const res = await fetch(url, { headers })
  return res.json()
}

// Example
const history = await getSwapHistory("0x1234...", { limit: 20, trade_type: "BUY" })
console.log("Recent buys:", history.swaps.length)
```

---

## 3. Market Data

Retrieve current market data for tokens.

```typescript
interface MarketInfo {
  market_type: "CURVE" | "DEX"
  token_id: string
  market_id: string
  reserve_native: string
  reserve_token: string
  token_price: string
  native_price: string
  price: string
  price_usd: string
  price_native: string
  total_supply: string
  volume: string
  ath_price: string
  ath_price_usd: string
  ath_price_native: string
  holder_count: number
}

interface MarketResponse {
  market_info: MarketInfo
}

async function getMarketData(tokenId: string): Promise<MarketResponse> {
  const res = await fetch(`${CONFIG.apiUrl}/agent/market/${tokenId}`, { headers })
  return res.json()
}

// Example
const market = await getMarketData("0x1234...")
console.log("Price USD:", market.market_info.price_usd)
console.log("Holders:", market.market_info.holder_count)
```

---

## 4. Trading Metrics

Retrieve trading metrics for tokens.

```typescript
interface MetricsBatchResponse {
  metrics: Array<{
    timeframe: string
    percent: number
    transactions: { buy: number; sell: number; total: number }
    volume: { buy: string; sell: string; total: string }
    makers: { buy: number; sell: number; total: number }
  }>
}

async function getMetrics(tokenId: string, timeframes: string[]): Promise<MetricsBatchResponse> {
  const url = new URL(`${CONFIG.apiUrl}/agent/metrics/${tokenId}`)
  url.searchParams.set("timeframes", timeframes.join(","))

  const res = await fetch(url, { headers })
  return res.json()
}

// Example
const metrics = await getMetrics("0x1234...", ["1", "5", "60", "1D"])
console.log("1h change:", metrics.metrics.find((m) => m.timeframe === "60")?.percent)
```

---

## 5. Token Info

Retrieve comprehensive token information.

```typescript
interface TokenInfo {
  token_id: string
  name: string
  symbol: string
  image_uri: string
  description?: string
  is_graduated: boolean
  is_nsfw: boolean
  twitter?: string
  telegram?: string
  website?: string
  created_at: number
  creator: AccountInfo
  is_cto: boolean
}

interface TokenResponse {
  token_info: TokenInfo
}

async function getTokenInfo(tokenId: string): Promise<TokenResponse> {
  const res = await fetch(`${CONFIG.apiUrl}/agent/token/${tokenId}`, { headers })
  return res.json()
}

// Example
const token = await getTokenInfo("0x1234...")
console.log("Token:", token.token_info.name, token.token_info.symbol)
```

---

## 6. User Holdings

Retrieve user token holdings.

```typescript
interface BalanceInfo {
  balance: string
  token_price: string
  native_price: string
  created_at: number
}

interface HoldTokenResponse {
  tokens: Array<{
    token_info: TokenInfo
    balance_info: BalanceInfo
    market_info: MarketInfo
  }>
  total_count: number
}

async function getHoldings(accountId: string, page = 1, limit = 20): Promise<HoldTokenResponse> {
  const url = new URL(`${CONFIG.apiUrl}/agent/holdings/${accountId}`)
  url.searchParams.set("page", String(page))
  url.searchParams.set("limit", String(limit))

  const res = await fetch(url, { headers })
  return res.json()
}

// Example
const holdings = await getHoldings("0xabc...")
console.log("Holding", holdings.total_count, "tokens")
```

---

## 7. Upload Image

Upload token image.

```typescript
interface UploadImageResponse {
  is_nsfw: boolean
  image_uri: string
}

async function uploadImage(imageBuffer: Buffer, contentType: string): Promise<UploadImageResponse> {
  const res = await fetch(`${CONFIG.apiUrl}/agent/token/image`, {
    method: "POST",
    headers: {
      ...headers,
      "Content-Type": contentType,
    },
    body: imageBuffer,
  })
  return res.json()
}

// Example (Node.js)
import { readFileSync } from "fs"
const imageBuffer = readFileSync("token.png")
const result = await uploadImage(imageBuffer, "image/png")
console.log("Image URI:", result.image_uri)
```

**Restrictions:**

- Maximum file size: 5MB
- Supported formats: PNG, JPG, GIF, WEBP, SVG

---

## 8. Upload Metadata

Upload token metadata.

```typescript
interface UploadMetadataRequest {
  image_uri: string // Required: URI received from uploadImage
  name: string // Required: 1-32 characters
  symbol: string // Required: 1-10 characters, alphanumeric only
  description?: string // Maximum 500 characters
  website?: string // Starts with https://
  twitter?: string // Starts with https://x.com/
  telegram?: string // Starts with https://t.me/
}

interface UploadMetadataResponse {
  metadata_uri: string
  metadata: {
    name: string
    symbol: string
    description?: string
    image_uri: string
    website?: string
    twitter?: string
    telegram?: string
    is_nsfw: boolean
  }
}

async function uploadMetadata(data: UploadMetadataRequest): Promise<UploadMetadataResponse> {
  const res = await fetch(`${CONFIG.apiUrl}/agent/token/metadata`, {
    method: "POST",
    headers: {
      ...headers,
      "Content-Type": "application/json",
    },
    body: JSON.stringify(data),
  })
  return res.json()
}

// Example
const metadata = await uploadMetadata({
  image_uri: "https://storage.nadapp.net/images/abc.png",
  name: "My Token",
  symbol: "MTK",
  description: "A great token",
})
console.log("Metadata URI:", metadata.metadata_uri)
```

---

## 9. Created Tokens

Retrieve a list of tokens created by an account and their reward information.

```typescript
interface RewardInfo {
  amount: string
  claimed_amount: string
  proof: string[]
  claimable: boolean
}

interface CreatedTokensResponse {
  tokens: Array<{
    token_info: TokenInfo
    market_info: MarketInfo
    balance_info: BalanceInfo
    reward_info: RewardInfo
  }>
  total_count: number
}

async function getCreatedTokens(
  accountId: string,
  page = 1,
  limit = 10,
): Promise<CreatedTokensResponse> {
  const url = new URL(`${CONFIG.apiUrl}/agent/token/created/${accountId}`)
  url.searchParams.set("page", String(page))
  url.searchParams.set("limit", String(limit))

  const res = await fetch(url, { headers })
  return res.json()
}

// Example
const created = await getCreatedTokens("0xabc...")
console.log("Created", created.total_count, "tokens")
```

---

## 10. Mine Salt

Mine salt for token address generation.

```typescript
interface MineSaltRequest {
  creator: string // Token creator address (0x + 40 hex)
  name: string // Token name (1-32 characters)
  symbol: string // Token symbol (1-10 characters, alphanumeric only)
  metadata_uri: string // Metadata URI
}

interface MineSaltResponse {
  salt: string // 0x + 64 hex
  address: string // Calculated token address
}

async function mineSalt(data: MineSaltRequest): Promise<MineSaltResponse> {
  const res = await fetch(`${CONFIG.apiUrl}/agent/salt`, {
    method: "POST",
    headers: {
      ...headers,
      "Content-Type": "application/json",
    },
    body: JSON.stringify(data),
  })
  return res.json()
}

// Example
const saltResult = await mineSalt({
  creator: "0x1234567890123456789012345678901234567890",
  name: "My Token",
  symbol: "MTK",
  metadata_uri: "https://storage.nadapp.net/metadata/abc.json",
})
console.log("Salt:", saltResult.salt)
console.log("Token Address:", saltResult.address)
```

---

## Error Codes

| Status Code | Description                                                   |
| ----------- | ------------------------------------------------------------- |
| 200         | Success                                                       |
| 400         | Bad Request                                                   |
| 401         | Authentication Failed (API Key required, invalid, or expired) |
| 404         | Token/Account/API Key not found                               |
| 408         | Request Timeout (max salt mining iterations reached)          |
| 413         | File size exceeded (image upload)                             |
| 429         | Rate limit exceeded (60 req/min)                              |
| 500         | Internal Server Error                                         |

---

## Complete Example

```typescript
const API_KEY = "nadfun_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"
const BASE_URL = "https://api.nadapp.net"
const headers = { "X-API-Key": API_KEY }

async function analyzeToken(tokenId: string) {
  // Get token info
  const tokenRes = await fetch(`${BASE_URL}/agent/token/${tokenId}`, { headers })
  const token = await tokenRes.json()
  console.log(`Token: ${token.token_info.name} (${token.token_info.symbol})`)

  // Get market data
  const marketRes = await fetch(`${BASE_URL}/agent/market/${tokenId}`, { headers })
  const market = await marketRes.json()
  console.log(`Price: $${market.market_info.price_usd}`)
  console.log(`Holders: ${market.market_info.holder_count}`)
  console.log(`Market Type: ${market.market_info.market_type}`)

  // Get metrics
  const metricsRes = await fetch(`${BASE_URL}/agent/metrics/${tokenId}?timeframes=1,60,1D`, {
    headers,
  })
  const metrics = await metricsRes.json()

  for (const m of metrics.metrics) {
    console.log(`${m.timeframe}: ${m.percent}% (${m.transactions.total} txs)`)
  }

  // Get recent trades
  const swapsRes = await fetch(`${BASE_URL}/agent/swap-history/${tokenId}?limit=5`, { headers })
  const swaps = await swapsRes.json()

  console.log("Recent trades:")
  for (const swap of swaps.swaps) {
    console.log(`  ${swap.swap_info.event_type}: ${swap.swap_info.value} MON`)
  }
}

analyzeToken("0x1234...")
```

---

## See Also

- **CREATE.md** - Token creation with on-chain contract calls
- **QUOTE.md** - On-chain price quotes
- **TRADING.md** - On-chain trading

### CREATE.md

# Token Creation Skill (CREATE)

Complete guide to creating tokens on nad.fun using pure viem and direct API calls. Supports testnet and mainnet networks.

**Note**: All ABI definitions previously found in this document have been centralized in `ABI.md` for better organization and consistency. Please refer to `ABI.md` for the complete ABI structures.

## Quick Start

```typescript
import { createPublicClient, createWalletClient, http, parseEther, formatEther } from "viem"
import { privateKeyToAccount } from "viem/accounts"
import { monadTestnet } from "viem/chains"
import * as fs from "fs"

// Assume ABIs are globally available or imported from ABI.md if it were a .ts file
// For documentation purposes, we will refer to them by name directly.
declare const curveAbi: any
declare const bondingCurveRouterAbi: any
declare const lensAbi: any
declare const erc20Abi: any // erc20Abi is also defined in ABI.md, but a minimal version is used here for context where needed
declare const creatorTreasuryAbi: any
```

## Network Configuration

### Testnet (Default)

```typescript
{
  rpcUrl: 'https://monad-testnet.drpc.org',
  apiUrl: 'https://dev-api.nad.fun',
  API_KEY: 'nadfun_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
  headers: { 'X-API-Key': 'nadfun_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx' },
}
```

### Mainnet

```typescript
{
  rpcUrl: 'https://monad-mainnet.drpc.org',
  apiUrl: 'https://api.nadapp.net',
  API_KEY: 'nadfun_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
  headers: { 'X-API-Key': 'nadfun_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx' },
  chainId: 143,
  CURVE: '0xA7283d07812a02AFB7C09B60f8896bCEA3F90aCE',
  BONDING_CURVE_ROUTER: '0x6F6B8F1a20703309951a5127c45B49b1CD981A22',
  LENS: '0x7e78A8DE94f21804F7a17F4E8BF9EC2c872187ea',
}
```

## Token Creation Flow

Token creation happens in 4 steps. All steps must be executed in order.

### Step 1: Upload Image

Upload token image to NadFun API (NSFW filtered).

**Using fetch:**

```typescript
const API_URL = CONFIG.apiUrl // Use CONFIG.apiUrl

const imageBuffer = fs.readFileSync("./my-token.png")

const imageResponse = await fetch(`${API_URL}/agent/token/image`, {
  method: "POST",
  headers: {
    "Content-Type": "image/png",
    "X-API-Key": API_KEY, // Added API key header
  },
  body: imageBuffer,
})

if (!imageResponse.ok) {
  throw new Error(`Image upload failed: ${imageResponse.statusText}`)
}

const imageResult = await imageResponse.json()
// {
//   "image_uri": "ipfs://QmXxxx...",
//   "is_nsfw": false
// }

console.log("Image URI:", imageResult.image_uri)
console.log("NSFW detected:", imageResult.is_nsfw)
```

**Using curl:**

```bash
API_URL="https://dev-api.nad.fun"  # testnet
# API_URL="https://api.nadapp.net"  # mainnet

curl -X POST "${API_URL}/agent/token/image" \
  -H "Content-Type: image/png" \
  -H "X-API-Key: nadfun_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx" \
  --data-binary @my-token.png

# Response:
# {
#   "image_uri": "ipfs://QmXxxx...",
#   "is_nsfw": false
# }
```

**Supported Content Types:**

- `image/png`
- `image/jpeg`
- `image/webp`
- `image/svg+xml`

**Returns:**

- `image_uri` (string): IPFS URI for the uploaded image
- `is_nsfw` (boolean): NSFW flag from content filter

**Error Handling:**

- HTTP 400: Invalid image format
- HTTP 413: Image too large (keep < 5MB)
- HTTP 500: API service error

---

### Step 2: Upload Metadata

Create JSON metadata with token info and image reference.

**Using fetch:**

```typescript
const metadataResponse = await fetch(`${API_URL}/agent/token/metadata`, {
  method: "POST",
  headers: {
    "Content-Type": "application/json",
    "X-API-Key": API_KEY, // Added API key header
  },
  body: JSON.stringify({
    image_uri: imageResult.image_uri,
    name: "My Token",
    symbol: "MTK",
    description: "Token description",
    website: "https://mytoken.com",
    twitter: "https://x.com/mytoken",
    telegram: "https://t.me/mytoken",
  }),
})

if (!metadataResponse.ok) {
  throw new Error(`Metadata upload failed: ${metadataResponse.statusText}`)
}

const metadataResult = await metadataResponse.json()
// {
//   "metadata_uri": "ipfs://QmYyyy...",
//   "metadata": {
//     "name": "My Token",
//     "symbol": "MTK",
//     "description": "Token description",
//     "image_uri": "ipfs://QmXxxx...",
//     "website": "https://mytoken.com",
//     "twitter": "https://x.com/mytoken",
//     "telegram": "https://t.me/mytoken",
//     "is_nsfw": false
//   }
// }

console.log("Metadata URI:", metadataResult.metadata_uri)
```

**Using curl:**

```bash
API_URL="https://dev-api.nad.fun"  # testnet

curl -X POST "${API_URL}/agent/token/metadata" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: nadfun_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx" \
  -d '{
    "image_uri": "ipfs://QmXxxx...",
    "name": "My Token",
    "symbol": "MTK",
    "description": "Token description",
    "website": "https://mytoken.com",
    "twitter": "https://x.com/mytoken",
    "telegram": "https://t.me/mytoken"
  }'
```

**Request Parameters:**

- `image_uri` (string, required): IPFS URI from Step 1
- `name` (string, required): Token name
- `symbol` (string, required): Token symbol
- `description` (string, required): Token description
- `website` (string, optional): Website URL
- `twitter` (string, optional): Twitter/X URL
- `telegram` (string, optional): Telegram group URL

**Response:**

- `metadata_uri` (string): IPFS URI for metadata
- `metadata` (object): Echo of submitted metadata with `is_nsfw` flag

**Error Handling:**

- HTTP 400: Missing required field or validation error
- HTTP 500: API service error

---

### Step 3: Mine Salt (Vanity Address)

Mine a salt value to predict token address before creation. This is computationally expensive on the API side.

**Using fetch:**

```typescript
const saltResponse = await fetch(`${API_URL}/agent/salt`, {
  method: "POST",
  headers: {
    "Content-Type": "application/json",
    "X-API-Key": API_KEY, // Added API key header
  },
  body: JSON.stringify({
    creator: account.address,
    name: "My Token",
    symbol: "MTK",
    metadata_uri: metadataResult.metadata_uri,
  }),
})

if (!saltResponse.ok) {
  throw new Error(`Salt mining failed: ${saltResponse.statusText}`)
}

const saltResult = await saltResponse.json()
// {
//   "salt": "0x...",
//   "address": "0x1234567890123456789012345678901234567890"
// }

console.log("Predicted token address:", saltResult.address)
console.log("Salt:", saltResult.salt)
```

**Using curl:**

```bash
API_URL="https://dev-api.nad.fun"  # testnet
CREATOR="0x1234567890123456789012345678901234567890"

curl -X POST "${API_URL}/agent/salt" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: nadfun_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx" \
  -d '{
    "creator": "'$CREATOR'",
    "name": "My Token",
    "symbol": "MTK",
    "metadata_uri": "ipfs://QmYyyy..."
  }'

# Response:
# {
#   "salt": "0x...",
#   "address": "0x1234567890123456789012345678901234567890"
# }
```

**Request Parameters:**

- `creator` (address, required): Creator/caller address
- `name` (string, required): Token name (must match contract call)
- `symbol` (string, required): Token symbol (must match contract call)
- `metadata_uri` (string, required): Metadata URI from Step 2

**Response:**

- `salt` (hex string): Bytes32 salt for CREATE2 deterministic address
- `address` (address): Predicted token address

**Error Handling:**

- HTTP 400: Invalid address format or missing field
- HTTP 500: API service error
- Note: Mining can take 5-30 seconds depending on luck

---

### Step 4: Create Token On-Chain

Call BONDING_CURVE_ROUTER.create() to deploy token and initialize bonding curve pool.

**Complete Example with viem:**

```typescript
import {
  createPublicClient,
  createWalletClient,
  http,
  parseEther,
  formatEther,
  decodeEventLog,
  type Hex,
  type Address,
} from "viem"
import { privateKeyToAccount } from "viem/accounts"
import { monadTestnet } from "viem/chains"

// ABIs are defined centrally in ABI.md

// Network config
const CURVE = "0x1228b0dc9481C11D3071E7A924B794CfB038994e" as const
const BONDING_CURVE_ROUTER = "0x865054F0F6A288adaAc30261731361EA7E908003" as const
const LENS = "0xB056d79CA5257589692699a46623F901a3BB76f1" as const

// Setup clients
const account = privateKeyToAccount("0x...")
const publicClient = createPublicClient({
  chain: monadTestnet,
  transport: http("https://monad-testnet.drpc.org"),
})
const walletClient = createWalletClient({
  account,
  chain: monadTestnet,
  transport: http("https://monad-testnet.drpc.org"),
})

// Step 1: Get deploy fee
const feeConfig = await publicClient.readContract({
  address: CURVE,
  abi: curveAbi,
  functionName: "feeConfig",
})
const deployFeeAmount = feeConfig[0]

console.log("Deploy fee:", formatEther(deployFeeAmount), "MON")

// Step 2: Calculate total value
const initialBuyAmount = parseEther("0.1") // Optional: set to 0n for no initial buy
const totalValue = deployFeeAmount + initialBuyAmount

// Step 3: Get expected tokens from initial buy (if applicable)
let minTokens = 0n
if (initialBuyAmount > 0n) {
  minTokens = await publicClient.readContract({
    address: LENS,
    abi: lensAbi,
    functionName: "getInitialBuyAmountOut",
    args: [initialBuyAmount],
  })
  console.log("Expected tokens:", formatEther(minTokens))
}

// Step 4: Call create function
const hash = await walletClient.writeContract({
  address: BONDING_CURVE_ROUTER,
  abi: bondingCurveRouterAbi,
  functionName: "create",
  args: [
    {
      name: "My Token",
      symbol: "MTK",
      tokenURI: metadataResult.metadata_uri, // From Step 2
      amountOut: minTokens,
      salt: saltResult.salt as `0x${string}`, // From Step 3
      actionId: 1,
    },
  ],
  account,
  chain: monadTestnet,
  value: totalValue,
  gas: 5000000n,
})

console.log("Transaction hash:", hash)

// Step 5: Wait for receipt
const receipt = await publicClient.waitForTransactionReceipt({ hash })

// Step 6: Decode CurveCreate event
let tokenAddress: Address = "0x0000000000000000000000000000000000000000"
let poolAddress: Address = "0x0000000000000000000000000000000000000000"

for (const log of receipt.logs) {
  try {
    const event = decodeEventLog({
      abi: curveAbi,
      data: log.data,
      topics: log.topics,
    })
    if (event.eventName === "CurveCreate") {
      tokenAddress = event.args.token
      poolAddress = event.args.pool
      break
    }
  } catch {
    // Not a CurveCreate event, continue
  }
}

console.log("Token created:", tokenAddress)
console.log("Pool created:", poolAddress)
```

**Return Type:**

```typescript
interface CreateTokenResult {
  tokenAddress: Address
  poolAddress: Address
  transactionHash: Hex
  imageUri: string
  metadataUri: string
  salt: `0x${string}`
  isNsfw: boolean
}
```

**Fees & Gas:**

- Deploy fee: From `feeConfig.deployFeeAmount`
- Initial buy: Optional MON amount
- Gas estimate: 5 million gas recommended
- Total value: `deployFeeAmount + initialBuyAmount`

---

---

## Get Fee Config

Check current deployment fees before creating token.

```typescript
const feeConfig = await publicClient.readContract({
  address: CURVE,
  abi: curveAbi,
  functionName: "feeConfig",
})

const deployFeeAmount = feeConfig[0]
const graduateFeeAmount = feeConfig[1]
const protocolFee = feeConfig[2]

console.log("Deploy fee:", formatEther(deployFeeAmount), "MON")
console.log("Graduate fee:", formatEther(graduateFeeAmount), "MON")
console.log("Protocol fee:", protocolFee, "bps")
```

**Returns:**

- `deployFeeAmount`: MON required to create token
- `graduateFeeAmount`: MON fee when token graduates
- `protocolFee`: Protocol fee in basis points

---

## Complete Example: Full Token Launch

```typescript
import {
  createPublicClient,
  createWalletClient,
  http,
  parseEther,
  formatEther,
  decodeEventLog,
  type Hex,
  type Address,
} from "viem"
import { privateKeyToAccount } from "viem/accounts"
import { monadTestnet } from "viem/chains"
import * as fs from "fs"

// ABIs are defined centrally in ABI.md

// Config
const API_URL = "https://dev-api.nad.fun"
const API_KEY = "nadfun_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"
const headers = { "X-API-Key": API_KEY }
const CURVE = "0x1228b0dc9481C11D3071E7A924B794CfB038994e" as const
const BONDING_CURVE_ROUTER = "0x865054F0F6A288adaAc30261731361EA7E908003" as const
const LENS = "0xB056d79CA5257589692699a46623F901a3BB76f1" as const

async function launchToken() {
  // Setup
  const account = privateKeyToAccount(process.env.PRIVATE_KEY! as `0x${string}`)
  const publicClient = createPublicClient({
    chain: monadTestnet,
    transport: http("https://monad-testnet.drpc.org"),
  })
  const walletClient = createWalletClient({
    account,
    chain: monadTestnet,
    transport: http("https://monad-testnet.drpc.org"),
  })

  console.log("Wallet:", account.address)
  console.log("")

  // Check fees
  console.log("=== Checking Fees ===")
  const feeConfig = await publicClient.readContract({
    address: CURVE,
    abi: curveAbi,
    functionName: "feeConfig",
  })
  const deployFeeAmount = feeConfig[0]
  console.log(`Deploy fee: ${formatEther(deployFeeAmount)} MON`)
  console.log("")

  // Load image
  console.log("=== Loading Image ===")
  const imageBuffer = fs.readFileSync("./token-image.png")
  console.log(`Image size: ${(imageBuffer.length / 1024).toFixed(2)} KB`)
  console.log("")

  // Step 1: Upload image
  console.log("=== Step 1: Upload Image ===")
  const imageResponse = await fetch(`${API_URL}/agent/token/image`, {
    method: "POST",
    headers: { ...headers, "Content-Type": "image/png" },
    body: imageBuffer,
  })
  if (!imageResponse.ok) {
    throw new Error(`Image upload failed: ${imageResponse.statusText}`)
  }
  const imageResult = await imageResponse.json()
  console.log("Image URI:", imageResult.image_uri)
  console.log("")

  // Step 2: Upload metadata
  console.log("=== Step 2: Upload Metadata ===")
  const metadataResponse = await fetch(`${API_URL}/agent/token/metadata`, {
    method: "POST",
    headers: { ...headers, "Content-Type": "application/json" },
    body: JSON.stringify({
      image_uri: imageResult.image_uri,
      name: "My Awesome Token",
      symbol: "MAT",
      description: "The most awesome token on Monad blockchain",
      website: "https://myawesometoken.com",
      twitter: "https://x.com/myawesometoken",
      telegram: "https://t.me/myawesometoken",
    }),
  })
  if (!metadataResponse.ok) {
    throw new Error(`Metadata upload failed: ${metadataResponse.statusText}`)
  }
  const metadataResult = await metadataResponse.json()
  console.log("Metadata URI:", metadataResult.metadata_uri)
  console.log("")

  // Step 3: Mine salt
  console.log("=== Step 3: Mine Salt ===")
  const saltResponse = await fetch(`${API_URL}/agent/salt`, {
    method: "POST",
    headers: { ...headers, "Content-Type": "application/json" },
    body: JSON.stringify({
      creator: account.address,
      name: "My Awesome Token",
      symbol: "MAT",
      metadata_uri: metadataResult.metadata_uri,
    }),
  })
  if (!saltResponse.ok) {
    throw new Error(`Salt mining failed: ${saltResponse.statusText}`)
  }
  const saltResult = await saltResponse.json()
  console.log("Salt:", saltResult.salt)
  console.log("Predicted address:", saltResult.address)
  console.log("")

  // Step 4: Create on-chain
  console.log("=== Step 4: Create Token On-Chain ===")

  // Calculate initial buy
  const initialBuyAmount = parseEther("0.5")
  const totalValue = deployFeeAmount + initialBuyAmount

  let minTokens = 0n
  if (initialBuyAmount > 0n) {
    minTokens = await publicClient.readContract({
      address: LENS,
      abi: lensAbi,
      functionName: "getInitialBuyAmountOut",
      args: [initialBuyAmount],
    })
    console.log("Expected tokens:", formatEther(minTokens))
  }

  // Create token
  const hash = await walletClient.writeContract({
    address: BONDING_CURVE_ROUTER,
    abi: bondingCurveRouterAbi,
    functionName: "create",
    args: [
      {
        name: "My Awesome Token",
        symbol: "MAT",
        tokenURI: metadataResult.metadata_uri,
        amountOut: minTokens,
        salt: saltResult.salt as `0x${string}`,
        actionId: 1,
      },
    ],
    account,
    chain: monadTestnet,
    value: totalValue,
    gas: 5000000n,
  })

  console.log("Transaction hash:", hash)
  console.log("")

  // Wait for receipt
  console.log("=== Waiting for Confirmation ===")
  const receipt = await publicClient.waitForTransactionReceipt({ hash })

  // Decode event
  let tokenAddress: Address = "0x0000000000000000000000000000000000000000"
  let poolAddress: Address = "0x0000000000000000000000000000000000000000"

  for (const log of receipt.logs) {
    try {
      const event = decodeEventLog({
        abi: curveAbi,
        data: log.data,
        topics: log.topics,
      })
      if (event.eventName === "CurveCreate") {
        tokenAddress = event.args.token
        poolAddress = event.args.pool
        break
      }
    } catch {
      // Continue
    }
  }

  // Display results
  console.log("✓ Token Created!")
  console.log("")
  console.log("=== Results ===")
  console.log("Token Address:", tokenAddress)
  console.log("Pool Address:", poolAddress)
  console.log("Transaction Hash:", hash)
  console.log("Image URI:", imageResult.image_uri)
  console.log("Metadata URI:", metadataResult.metadata_uri)
  console.log("Salt:", saltResult.salt)
  console.log("NSFW Detected:", imageResult.is_nsfw)
  console.log("")

  // Verify on explorer
  const explorerUrl = `https://monadvision.com/tx/${hash}`
  console.log("View on Explorer:", explorerUrl)
}

launchToken().catch(console.error)
```

---

## Image Guidelines

### Supported Formats

- PNG (recommended)
- JPEG
- WebP
- SVG

### Best Practices

- **Size**: 500x500 pixels ideal
- **File size**: Keep under 2 MB
- **Format**: PNG with transparency works best
- **Content**: Clear, recognizable design
- **NSFW**: Avoid explicit/inappropriate content

### Optimization

```typescript
import sharp from "sharp"

// Compress image before upload
const optimized = await sharp("./original-image.png")
  .resize(500, 500, { fit: "contain", background: { r: 255, g: 255, b: 255, alpha: 0 } })
  .png({ quality: 80 })
  .toBuffer()

// Use optimized buffer for upload
const imageResponse = await fetch(`${API_URL}/agent/token/image`, {
  method: "POST",
  headers: { "Content-Type": "image/png", "X-API-Key": API_KEY },
  body: optimized,
})
```

---

## Error Handling & Troubleshooting

### Common Errors

**InsufficientFee**

- Cause: Sent value < deployFeeAmount
- Fix: Ensure `value >= deployFeeAmount + initialBuyAmount`

```typescript
const feeConfig = await publicClient.readContract({
  address: CURVE,
  abi: curveAbi,
  functionName: "feeConfig",
})
const totalValue = feeConfig[0] + initialBuyAmount
// Verify wallet has sufficient balance
```

**InvalidName / InvalidSymbol**

- Cause: Empty or invalid name/symbol
- Fix: Use non-empty strings, recommended < 32 characters

**ZeroAddress**

- Cause: Invalid creator address
- Fix: Use valid wallet address (e.g., `account.address`)

**API 400 Errors**

- Cause: Invalid image format or missing metadata field
- Fix: Verify image format is supported and all required fields present

**Image Upload Failed**

- Cause: Network error, unsupported format, or file too large
- Check: File format (PNG/JPEG/WEBP/SVG), file size (< 5MB), network connectivity

**Metadata Upload Failed**

- Cause: Missing required fields or invalid IPFS URI
- Check: name, symbol, description all present; image_uri is valid IPFS URI

**Salt Mining Failed**

- Cause: Invalid address format or field mismatch
- Check: creator address format, name/symbol matches metadata, metadata_uri is valid

**Transaction Fails On-Chain**

- Cause: Insufficient gas, invalid nonce, or contract error
- Fix: Increase gasLimit to 5000000n, ensure account has balance

### Error Handling Pattern

```typescript
const headers = { "X-API-Key": API_KEY }

try {
  // Step 1: Image upload
  const imageResponse = await fetch(`${API_URL}/agent/token/image`, {
    method: "POST",
    headers: { ...headers, "Content-Type": "image/png" },
    body: imageBuffer,
  })
  if (!imageResponse.ok) {
    const errorText = await imageResponse.text()
    throw new Error(`Image upload failed: ${errorText}`)
  }
  const imageResult = await imageResponse.json()

  // Step 2: Metadata upload
  const metadataResponse = await fetch(`${API_URL}/agent/token/metadata`, {
    method: "POST",
    headers: { ...headers, "Content-Type": "application/json" },
    body: JSON.stringify({
      image_uri: imageResult.image_uri,
      name: "My Token",
      symbol: "MTK",
      description: "Token description",
    }),
  })
  if (!metadataResponse.ok) {
    const errorText = await metadataResponse.text()
    throw new Error(`Metadata upload failed: ${errorText}`)
  }
  const metadataResult = await metadataResponse.json()

  // Step 3: Salt mining
  const saltResponse = await fetch(`${API_URL}/agent/salt`, {
    method: "POST",
    headers: { ...headers, "Content-Type": "application/json" },
    body: JSON.stringify({
      creator: account.address,
      name: "My Token",
      symbol: "MTK",
      metadata_uri: metadataResult.metadata_uri,
    }),
  })
  if (!saltResponse.ok) {
    const errorText = await saltResponse.text()
    throw new Error(`Salt mining failed: ${errorText}`)
  }
  const saltResult = await saltResponse.json()

  // Step 4: On-chain creation
  const hash = await walletClient.writeContract({
    address: BONDING_CURVE_ROUTER,
    abi: bondingCurveRouterAbi,
    functionName: "create",
    args: [
      {
        name: "My Token",
        symbol: "MTK",
        tokenURI: metadataResult.metadata_uri,
        amountOut: 0n,
        salt: saltResult.salt as `0x${string}`,
        actionId: 1,
      },
    ],
    account,
    value: deployFeeAmount,
    gas: 5000000n,
  })

  console.log("Token created! TX:", hash)
} catch (error) {
  if (error instanceof Error) {
    console.error("Token creation failed:", error.message)
  }
}
```

### Network-Specific Troubleshooting

**Testnet Issues**

```bash
# Get test MON from faucet
# https://monad-testnet.drpc.org/faucet

# Verify RPC is accessible
curl https://monad-testnet.drpc.org -X POST -d '{"jsonrpc":"2.0","method":"eth_blockNumber","params":[],"id":1}'
```

**Mainnet Issues**

```bash
# Verify RPC is accessible
curl https://monad-mainnet.drpc.org -X POST -d '{"jsonrpc":"2.0","method":"eth_blockNumber","params":[],"id":1}'

# Check contract addresses are correct
# CURVE: 0xA7283d07812a02AFB7C09B60f8896bCEA3F90aCE
# BONDING_CURVE_ROUTER: 0x6F6B8F1a20703309951a5127c45B49b1CD981A22
```

---

## Common Patterns

### Check Token After Creation

```typescript
// ERC20 ABI for verification (minimal set for this example)
const erc20MinimalAbi = [
  {
    type: "function",
    name: "name",
    stateMutability: "view",
    inputs: [],
    outputs: [{ type: "string" }],
  },
  {
    type: "function",
    name: "symbol",
    stateMutability: "view",
    inputs: [],
    outputs: [{ type: "string" }],
  },
  {
    type: "function",
    name: "totalSupply",
    stateMutability: "view",
    inputs: [],
    outputs: [{ type: "uint256" }],
  },
  {
    type: "function",
    name: "balanceOf",
    stateMutability: "view",
    inputs: [{ type: "address" }],
    outputs: [{ type: "uint256" }],
  },
] as const

// Check token info
const name = await publicClient.readContract({
  address: tokenAddress,
  abi: erc20MinimalAbi,
  functionName: "name",
})
const symbol = await publicClient.readContract({
  address: tokenAddress,
  abi: erc20MinimalAbi,
  functionName: "symbol",
})
const totalSupply = await publicClient.readContract({
  address: tokenAddress,
  abi: erc20MinimalAbi,
  functionName: "totalSupply",
})

console.log(`Created: ${name} (${symbol})`)
console.log(`Total supply: ${formatEther(totalSupply)}`)

// Check your balance
const balance = await publicClient.readContract({
  address: tokenAddress,
  abi: erc20MinimalAbi,
  functionName: "balanceOf",
  args: [account.address],
})
console.log(`Your balance: ${formatEther(balance)}`)
```

### Retry Logic for Network Errors

```typescript
async function createTokenWithRetry(maxRetries = 3) {
  let lastError: Error | null = null

  for (let i = 0; i < maxRetries; i++) {
    try {
      // Execute all 4 steps
      const imageResult = await uploadImage()
      const metadataResult = await uploadMetadata(imageResult.image_uri)
      const saltResult = await mineSalt(metadataResult.metadata_uri)
      const txHash = await createOnChain(saltResult.salt, metadataResult.metadata_uri)

      return { success: true, txHash }
    } catch (error) {
      lastError = error as Error

      // Don't retry validation errors
      if (
        error instanceof Error &&
        (error.message.includes("Invalid") || error.message.includes("NSFW"))
      ) {
        throw error
      }

      // Retry network errors
      if (i < maxRetries - 1) {
        const delay = Math.pow(2, i) * 1000 // Exponential backoff
        console.log(`Retry ${i + 1}/${maxRetries} after ${delay}ms...`)
        await new Promise((r) => setTimeout(r, delay))
      }
    }
  }

  throw lastError || new Error("Token creation failed")
}
```

---

## Best Practices

### 1. Check Fee Before Creating

```typescript
const feeConfig = await publicClient.readContract({
  address: CURVE,
  abi: curveAbi,
  functionName: "feeConfig",
})
const deployFeeAmount = feeConfig[0]

const balance = await publicClient.getBalance({
  address: account.address,
})

const totalRequired = deployFeeAmount + initialBuyAmount

if (balance < totalRequired) {
  throw new Error(
    `Insufficient balance. Need ${formatEther(totalRequired)} MON, ` +
      `have ${formatEther(balance)} MON`,
  )
}
```

### 2. Optional Initial Buy

Avoid initial buy if you want minimal cost. Set `initialBuyAmount` to `0n`:

```typescript
const initialBuyAmount = 0n // No initial buy, just deployment fee
const minTokens = 0n

const hash = await walletClient.writeContract({
  address: BONDING_CURVE_ROUTER,
  abi: bondingCurveRouterAbi,
  functionName: "create",
  args: [
    {
      name: "My Token",
      symbol: "MTK",
      tokenURI: metadataUri,
      amountOut: minTokens,
      salt: salt,
      actionId: 1,
    },
  ],
  value: deployFeeAmount, // Only deploy fee, no initial buy
  gas: 5000000n,
})
```

### 3. Validate Image Before Upload

```typescript
// Check file size (API may have limits)
const MAX_IMAGE_SIZE = 5 * 1024 * 1024 // 5MB
if (imageBuffer.length > MAX_IMAGE_SIZE) {
  throw new Error("Image too large")
}

// Check format
const supportedFormats = ["image/png", "image/jpeg", "image/webp", "image/svg+xml"]
const contentType = "image/png" // Determine from file
if (!supportedFormats.includes(contentType)) {
  throw new Error(`Unsupported format: ${contentType}`)
}

// Check image dimensions (optional)
import sharp from "sharp"
const metadata = await sharp(imageBuffer).metadata()
if (metadata.width && metadata.height) {
  console.log(`Image: ${metadata.width}x${metadata.height}`)
}
```

### 4. Handle Network Timeouts

API calls may take time (salt mining is computationally expensive):

```typescript
// Add timeout for salt mining
const saltPromise = fetch(`${API_URL}/agent/salt`, {
  method: "POST",
  headers: { ...headers, "Content-Type": "application/json" },
  body: JSON.stringify({
    creator: account.address,
    name: "My Token",
    symbol: "MTK",
    metadata_uri: metadataUri,
  }),
})

const timeoutPromise = new Promise((_, reject) =>
  setTimeout(
    () => reject(new Error("Salt mining timeout after 60s")),
    60000, // 60 seconds
  ),
)

try {
  const response = await Promise.race([saltPromise, timeoutPromise])
  const result = await response.json()
} catch (error) {
  console.error("Operation timeout:", error.message)
}
```

### 5. Verify Token After Creation

```typescript
// Wait a moment for blockchain confirmation
await new Promise((r) => setTimeout(r, 2000))

// ERC20 ABI for verification
const erc20Abi = [
  {
    type: "function",
    name: "name",
    stateMutability: "view",
    inputs: [],
    outputs: [{ type: "string" }],
  },
  {
    type: "function",
    name: "symbol",
    stateMutability: "view",
    inputs: [],
    outputs: [{ type: "string" }],
  },
  {
    type: "function",
    name: "totalSupply",
    stateMutability: "view",
    inputs: [],
    outputs: [{ type: "uint256" }],
  },
  {
    type: "function",
    name: "balanceOf",
    stateMutability: "view",
    inputs: [{ type: "address" }],
    outputs: [{ type: "uint256" }],
  },
] as const

// Verify token was created
const name = await publicClient.readContract({
  address: tokenAddress,
  abi: erc20Abi,
  functionName: "name",
})
const symbol = await publicClient.readContract({
  address: tokenAddress,
  abi: erc20Abi,
  functionName: "symbol",
})
const totalSupply = await publicClient.readContract({
  address: tokenAddress,
  abi: erc20Abi,
  functionName: "totalSupply",
})

console.log(`Created: ${name} (${symbol})`)
console.log(`Total supply: ${formatEther(totalSupply)}`)

// Check you have initial tokens if applicable
if (initialBuyAmount > 0n) {
  const balance = await publicClient.readContract({
    address: tokenAddress,
    abi: erc20Abi,
    functionName: "balanceOf",
    args: [account.address],
  })
  console.log(`Your balance: ${formatEther(balance)}`)
}
```

---

## Common Prompts

- "Launch a token with name X and symbol Y using viem"
- "Create a token with this image (no SDK)"
- "Check token creation fees"
- "Verify my token was created successfully"
- "Show me how to create a token with curl and viem"
- "Walk me through the 4-step token creation flow with fetch and viem"
- "How do I calculate the fee and gas for token creation?"
- "What are the ABIs for token creation?"

---

## Creator Rewards - Claiming with Merkle Proofs

Token creators earn fees from trading activity on their tokens. These fees accumulate in the Creator Treasury contract and can be claimed using Merkle proofs.

### Overview

| Step | Action                  | Source                                         |
| ---- | ----------------------- | ---------------------------------------------- |
| 1    | Check claimable rewards | Agent API (`/agent/token/created/:account_id`) |
| 2    | Claim rewards on-chain  | CreatorTreasury contract (`claim()`)           |

### Contract Addresses:

```typescript
const CREATOR_TREASURY = {
  testnet: "0x24dFf9B68fA36f8400302e2babC3e049eA19459E",
  mainnet: "0x42e75B4B96d7000E7Da1e0c729Cec8d2049B9731",
}
```

### Check Claimable Rewards

First, query the Agent API to get your created tokens and their reward info.

```typescript
import {
  createPublicClient,
  createWalletClient,
  http,
  formatEther,
  type Address,
  type Hex,
} from "viem"
import { privateKeyToAccount } from "viem/accounts"
import { monadTestnet } from "viem/chains" // Assuming this chain context is available

const API_KEY = "nadfun_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx" // Make sure this is set from environment or config
const API_URL = "https://api.nadapp.net" // mainnet // const API_URL = 'https://dev-api.nad.fun' // testnet

const headers = { "X-API-Key": API_KEY }

interface RewardInfo {
  amount: string // Total accumulated rewards
  claimed_amount: string // Already claimed amount
  proof: string[] // Merkle proof for claim
  claimable: boolean // Whether claim is possible
}

interface CreatedTokensResponse {
  tokens: Array<{
    token_info: { token_id: string; name: string; symbol: string }
    reward_info: RewardInfo
  }>
  total_count: number
}

async function getClaimableRewards(accountId: Address): Promise<CreatedTokensResponse> {
  const url = new URL(`${API_URL}/agent/token/created/${accountId}`)
  const res = await fetch(url, { headers })
  return res.json()
}

// Example: Check claimable tokens
// const result = await getClaimableRewards(account.address) // Assuming 'account' is defined

// for (const token of result.tokens) {
//   const total = BigInt(token.reward_info.amount)
//   const claimed = BigInt(token.reward_info.claimed_amount)
//   const unclaimed = total - claimed

//   if (token.reward_info.claimable && unclaimed > 0n) {
//     console.log(`Token: ${token.token_info.name} (${token.token_info.symbol})`)
//     console.log(`  Unclaimed: ${formatEther(unclaimed)} MON`)
//     console.log(`  Proof: ${token.reward_info.proof.length} nodes`)
//   }
// }
```

### Claim Rewards On-Chain

Use the CreatorTreasury contract to claim your rewards with the Merkle proof.

```typescript
// Setup for viem clients (assuming monadTestnet/monadMainnet and account are defined as in CREATE.md's setup)
// const account = privateKeyToAccount('0x...')
// const publicClient = createPublicClient({ chain: monadTestnet, transport: http('https://monad-testnet.drpc.org') })
// const walletClient = createWalletClient({ account, chain: monadTestnet, transport: http('https://monad-testnet.drpc.org') })

const CREATOR_TREASURY_ADDRESS = "0x24dFf9B68fA36f8400302e2babC3e049eA19459E" as const // Testnet example

// Claim Example:
async function claimRewards(walletClient: any, publicClient: any, accountAddress: Address) {
  const result = await getClaimableRewards(accountAddress)

  const claimable = result.tokens.filter(
    (t) =>
      t.reward_info.claimable &&
      BigInt(t.reward_info.amount) > BigInt(t.reward_info.claimed_amount),
  )

  if (claimable.length === 0) {
    console.log("No rewards to claim")
    return
  }

  const tokens: Address[] = []
  const amounts: bigint[] = []
  const proofs: Hex[][] = []

  for (const token of claimable) {
    const unclaimed = BigInt(token.reward_info.amount) - BigInt(token.reward_info.claimed_amount)
    tokens.push(token.token_info.token_id as Address)
    amounts.push(unclaimed)
    proofs.push(token.reward_info.proof as Hex[])
    console.log(`Claiming ${formatEther(unclaimed)} MON from ${token.token_info.symbol}`)
  }

  const hash = await walletClient.writeContract({
    address: CREATOR_TREASURY_ADDRESS,
    abi: creatorTreasuryAbi,
    functionName: "claim",
    args: [tokens, amounts, proofs],
  })

  console.log("Claim TX:", hash)
  const receipt = await publicClient.waitForTransactionReceipt({ hash })
  console.log("Claimed successfully! Block:", receipt.blockNumber)
}

// Example usage within a script:
// await claimRewards(walletClient, publicClient, account.address);
```

### Error Handling

| Error                 | Meaning                               |
| --------------------- | ------------------------------------- |
| `InvalidProof`        | Merkle proof verification failed      |
| `AlreadyClaimed`      | Amount already claimed for this proof |
| `NotClaimable`        | Token not eligible for claims yet     |
| `InsufficientBalance` | Treasury has insufficient MON balance |

### Claim Tips

1. **Batch claims**: Claim multiple tokens in one transaction to save gas
2. **Check frequently**: Rewards accumulate from trading fees
3. **Verify proofs**: Always fetch fresh proofs from API before claiming
4. **Gas estimation**: Claim transaction gas varies with number of tokens

### INDEXER.md

# INDEXER.md - Historical Event Querying

**Query past bonding curve trades and DEX swaps using viem's RPC-based indexing. No WebSocket needed.**

**Note**: All ABI definitions previously found in this document have been centralized in `ABI.md` for better organization and consistency. Please refer to `ABI.md` for the complete ABI structures.

## Quick Start

```typescript
import { createPublicClient, http, Address } from "viem"
import { monadTestnet } from "viem/chains"

// Assume ABIs are globally available or imported from ABI.md if it were a .ts file
// For documentation purposes, we will refer to them by name directly.
declare const curveAbi: any
declare const uniswapV3PoolAbi: any
declare const uniswapV3FactoryAbi: any

// Setup client
const publicClient = createPublicClient({
  chain: monadTestnet,
  transport: http("https://monad-testnet.drpc.org"),
})

// Contract addresses
const CURVE_ADDRESS = "0xYourCurveAddress" as Address

// Query historical events
const logs = await publicClient.getContractEvents({
  address: CURVE_ADDRESS,
  abi: curveAbi,
  eventName: "CurveBuy",
  fromBlock: 1000000n,
  toBlock: 1001000n,
  args: {
    token: "0xTokenAddress",
  },
})

logs.forEach((log) => {
  console.log(`Buy event at block ${log.blockNumber}`)
  console.log(`Sender: ${log.args.sender}`)
  console.log(`Amount In: ${log.args.amountIn}`)
  console.log(`Amount Out: ${log.args.amountOut}`)
})
```

---

### Query All Events with Filters

```typescript
// Get all buy events for a specific token
const buys = await publicClient.getContractEvents({
  address: CURVE_ADDRESS,
  abi: curveAbi,
  eventName: "CurveBuy",
  fromBlock: 1000000n,
  toBlock: 1001000n,
  args: {
    token: "0xTokenAddress",
  },
})

// Get all sell events for a specific token
const sells = await publicClient.getContractEvents({
  address: CURVE_ADDRESS,
  abi: curveAbi,
  eventName: "CurveSell",
  fromBlock: 1000000n,
  toBlock: 1001000n,
  args: {
    token: "0xTokenAddress",
  },
})
```

**Parameters:**

- `address`: Bonding curve contract address
- `abi`: Event ABI definitions
- `eventName`: Specific event to query
- `fromBlock`: Start block (required)
- `toBlock`: End block (required)
- `args`: Event argument filters (optional)

**Returns:** Array of event logs with decoded arguments

---

### Query by Event Type

```typescript
// Get all token creations
const creates = await publicClient.getContractEvents({
  address: CURVE_ADDRESS,
  abi: curveAbi,
  eventName: "CurveCreate",
  fromBlock: 1000000n,
  toBlock: 1001000n,
})

// Get all buys for a specific token
const buys = await publicClient.getContractEvents({
  address: CURVE_ADDRESS,
  abi: curveAbi,
  eventName: "CurveBuy",
  fromBlock: 1000000n,
  toBlock: 1001000n,
  args: {
    token: "0xTokenAddress",
  },
})

// Get all sells for a specific token
const sells = await publicClient.getContractEvents({
  address: CURVE_ADDRESS,
  abi: curveAbi,
  eventName: "CurveSell",
  fromBlock: 1000000n,
  toBlock: 1001000n,
  args: {
    token: "0xTokenAddress",
  },
})

// Get all sync events
const syncs = await publicClient.getContractEvents({
  address: CURVE_ADDRESS,
  abi: curveAbi,
  eventName: "CurveSync",
  fromBlock: 1000000n,
  toBlock: 1001000n,
  args: {
    token: "0xTokenAddress",
  },
})

// Get all token locks
const locks = await publicClient.getContractEvents({
  address: CURVE_ADDRESS,
  abi: curveAbi,
  eventName: "CurveTokenLocked",
  fromBlock: 1000000n,
  toBlock: 1001000n,
})

// Get all graduations
const graduates = await publicClient.getContractEvents({
  address: CURVE_ADDRESS,
  abi: curveAbi,
  eventName: "CurveGraduate",
  fromBlock: 1000000n,
  toBlock: 1001000n,
})
```

---

### Get Latest Block

```typescript
const latestBlock = await publicClient.getBlockNumber()
console.log("Current block:", latestBlock)

// Safe query: lag 10 blocks behind latest to avoid reorgs
const safeToBlock = latestBlock - 10n
```

---

## Event Types (Curve)

### CurveCreate Events

Event data structure:

```typescript
{
  eventName: "CurveCreate"
  args: {
    creator: Address
    token: Address
    pool: Address
    name: string
    symbol: string
    tokenURI: string
    virtualMon: bigint
    virtualToken: bigint
    targetTokenAmount: bigint
  }
  blockNumber: bigint
  transactionHash: `0x${string}`
  logIndex: number
}
```

**Query:**

```typescript
const creates = await publicClient.getContractEvents({
  address: CURVE_ADDRESS,
  abi: curveAbi,
  eventName: "CurveCreate",
  fromBlock: 1000000n,
  toBlock: 1001000n,
})

creates.forEach((event) => {
  console.log(`New token: ${event.args.name} (${event.args.symbol})`)
  console.log(`Creator: ${event.args.creator}`)
  console.log(`Token address: ${event.args.token}`)
})
```

---

### CurveBuy Events

Event data structure:

```typescript
{
  eventName: "CurveBuy"
  args: {
    sender: Address
    token: Address
    amountIn: bigint
    amountOut: bigint
  }
  blockNumber: bigint
  transactionHash: `0x${string}`
  logIndex: number
}
```

**Query:**

```typescript
const buys = await publicClient.getContractEvents({
  address: CURVE_ADDRESS,
  abi: curveAbi,
  eventName: "CurveBuy",
  fromBlock: 1000000n,
  toBlock: 1001000n,
  args: {
    token: "0xTokenAddress",
  },
})

let totalBuyVolume = 0n
buys.forEach((event) => {
  totalBuyVolume += event.args.amountIn
})
console.log(`Total buy volume: ${totalBuyVolume} wei`)
```

---

### CurveSell Events

Event data structure:

```typescript
{
  eventName: "CurveSell"
  args: {
    sender: Address
    token: Address
    amountIn: bigint
    amountOut: bigint
  }
  blockNumber: bigint
  transactionHash: `0x${string}`
  logIndex: number
}
```

---

### CurveSync Events

Emitted whenever reserves update.

```typescript
{
  eventName: "CurveSync"
  args: {
    token: Address
    realMonReserve: bigint
    realTokenReserve: bigint
    virtualMonReserve: bigint
    virtualTokenReserve: bigint
  }
  blockNumber: bigint
  transactionHash: `0x${string}`
  logIndex: number
}
```

---

### CurveTokenLocked Events

```typescript
{
  eventName: "CurveTokenLocked"
  args: {
    token: Address
  }
  blockNumber: bigint
  transactionHash: `0x${string}`
  logIndex: number
}
```

---

### CurveGraduate Events

```typescript
{
  eventName: "CurveGraduate"
  args: {
    token: Address
    pool: Address
  }
  blockNumber: bigint
  transactionHash: `0x${string}`
  logIndex: number
}
```

---

## DEX Indexer - Uniswap V3 History

Query historical swaps on Uniswap V3 pools (after graduation).

---

### Query Swap Events

```typescript
const POOL_ADDRESS = "0xYourPoolAddress" as Address

const swaps = await publicClient.getContractEvents({
  address: POOL_ADDRESS,
  abi: uniswapV3PoolAbi,
  eventName: "Swap",
  fromBlock: 1000000n,
  toBlock: 1001000n,
})

swaps.forEach((event) => {
  console.log(`Sender: ${event.args.sender}`)
  console.log(`Recipient: ${event.args.recipient}`)
  console.log(`Amount 0: ${event.args.amount0.toString()}`)
  console.log(`Amount 1: ${event.args.amount1.toString()}`)
  console.log(`Tick: ${event.args.tick}`)
})
```

**Filter by sender or recipient:**

```typescript
const swaps = await publicClient.getContractEvents({
  address: POOL_ADDRESS,
  abi: uniswapV3PoolAbi,
  eventName: "Swap",
  fromBlock: 1000000n,
  toBlock: 1001000n,
  args: {
    sender: "0xSenderAddress",
  },
})
```

---

### Get Pool Info

```typescript
// Get token addresses
const token0 = await publicClient.readContract({
  address: POOL_ADDRESS,
  abi: uniswapV3PoolAbi,
  functionName: "token0",
})

const token1 = await publicClient.readContract({
  address: POOL_ADDRESS,
  abi: uniswapV3PoolAbi,
  functionName: "token1",
})

// Get fee
const fee = await publicClient.readContract({
  address: POOL_ADDRESS,
  abi: uniswapV3PoolAbi,
  functionName: "fee",
})

// Get liquidity
const liquidity = await publicClient.readContract({
  address: POOL_ADDRESS,
  abi: uniswapV3PoolAbi,
  functionName: "liquidity",
})

// Get current price and tick
const slot0 = await publicClient.readContract({
  address: POOL_ADDRESS,
  abi: uniswapV3PoolAbi,
  functionName: "slot0",
})

console.log("Token 0:", token0)
console.log("Token 1:", token1)
console.log("Fee:", fee, "bps")
console.log("Liquidity:", liquidity)
console.log("Current tick:", slot0[1])
console.log("Sqrt Price X96:", slot0[0])
```

---

## Pool Discovery

Find Uniswap V3 pools for tokens using the Uniswap V3 Factory.

### Discover Pool for Token

```typescript
import { zeroAddress } from "viem"

// Testnet addresses
const FACTORY_ADDRESS = "0xYourFactoryAddress" as Address
const WMON_ADDRESS = "0xYourWMONAddress" as Address

async function discoverPoolForToken(
  tokenAddress: Address,
  feeOptions: number[] = [500, 3000, 10000], // Standard Uniswap fee tiers
): Promise<Address | null> {
  for (const fee of feeOptions) {
    const pool = await publicClient.readContract({
      address: FACTORY_ADDRESS,
      abi: uniswapV3FactoryAbi,
      functionName: "getPool",
      args: [tokenAddress, WMON_ADDRESS, fee],
    })

    if (pool !== zeroAddress) {
      console.log(`Found pool at ${pool} with fee ${fee}`)
      return pool
    }
  }

  return null
}

// Usage
const pool = await discoverPoolForToken("0xTokenAddress")
```

---

## Complete Examples

### Example 1: Token Analytics

```typescript
import { createPublicClient, http, Address, formatEther } from "viem"
import { monadTestnet } from "viem/chains"

async function analyzeToken(tokenAddress: Address) {
  const publicClient = createPublicClient({
    chain: monadTestnet,
    transport: http("https://monad-testnet.drpc.org"),
  })

  const CURVE_ADDRESS = "0xYourCurveAddress" as Address

  // Get latest block
  const latest = await publicClient.getBlockNumber()
  const fromBlock = latest - 10000n // Last 10k blocks

  // Query all buy events
  const buys = await publicClient.getContractEvents({
    address: CURVE_ADDRESS,
    abi: curveAbi,
    eventName: "CurveBuy",
    fromBlock,
    toBlock: latest,
    args: {
      token: tokenAddress,
    },
  })

  // Query all sell events
  const sells = await publicClient.getContractEvents({
    address: CURVE_ADDRESS,
    abi: curveAbi,
    eventName: "CurveSell",
    fromBlock,
    toBlock: latest,
    args: {
      token: tokenAddress,
    },
  })

  // Query create events
  const creates = await publicClient.getContractEvents({
    address: CURVE_ADDRESS,
    abi: curveAbi,
    eventName: "CurveCreate",
    fromBlock,
    toBlock: latest,
    args: {
      token: tokenAddress,
    },
  })

  // Analyze data
  let totalBuyVolume = 0n
  let totalSellVolume = 0n
  const buyers = new Set<Address>()
  const sellers = new Set<Address>()

  buys.forEach((event) => {
    totalBuyVolume += event.args.amountIn
    buyers.add(event.args.sender)
  })

  sells.forEach((event) => {
    totalSellVolume += event.args.amountIn
    sellers.add(event.args.sender)
  })

  // Print report
  console.log("=== Token Analytics ===")
  console.log(`Token: ${tokenAddress}`)
  console.log(`Blocks analyzed: ${fromBlock} - ${latest}`)
  console.log("")
  console.log("Events:")
  console.log(`  Creates: ${creates.length}`)
  console.log(`  Buys: ${buys.length}`)
  console.log(`  Sells: ${sells.length}`)
  console.log("")
  console.log("Volume:")
  console.log(`  Buy volume: ${formatEther(totalBuyVolume)} MON`)
  console.log(`  Sell volume: ${formatEther(totalSellVolume)} MON`)
  console.log("")
  console.log("Participation:")
  console.log(`  Unique buyers: ${buyers.size}`)
  console.log(`  Unique sellers: ${sellers.size}`)

  return {
    creates: creates.length,
    buys: buys.length,
    sells: sells.length,
    buyVolume: totalBuyVolume,
    sellVolume: totalSellVolume,
    buyers: buyers.size,
    sellers: sellers.size,
  }
}

analyzeToken("0x...").catch(console.error)
```

---

### Example 2: Find Whales

```typescript
import { parseEther } from "viem"

async function findWhales(tokenAddress: Address, threshold: string = "1") {
  const publicClient = createPublicClient({
    chain: monadTestnet,
    transport: http("https://monad-testnet.drpc.org"),
  })

  const CURVE_ADDRESS = "0xYourCurveAddress" as Address

  const latest = await publicClient.getBlockNumber()
  const fromBlock = latest - 50000n

  const buys = await publicClient.getContractEvents({
    address: CURVE_ADDRESS,
    abi: curveAbi,
    eventName: "CurveBuy",
    fromBlock,
    toBlock: latest,
    args: {
      token: tokenAddress,
    },
  })

  // Find large buys
  const thresholdWei = parseEther(threshold)
  const whales = buys.filter((buy) => buy.args.amountIn >= thresholdWei)

  console.log(`=== Whales (>${threshold} MON) ===`)
  whales.forEach((whale) => {
    console.log(`${whale.args.sender}`)
    console.log(`  Spent: ${formatEther(whale.args.amountIn)} MON`)
    console.log(`  Got: ${formatEther(whale.args.amountOut)} tokens`)
    console.log(`  Block: ${whale.blockNumber}`)
    console.log(`  TX: ${whale.transactionHash}`)
    console.log("")
  })

  return whales
}

findWhales("0x...", "0.5").catch(console.error)
```

---

### Example 3: Track Token Graduation

```typescript
async function findGraduation(tokenAddress: Address) {
  const publicClient = createPublicClient({
    chain: monadTestnet,
    transport: http("https://monad-testnet.drpc.org"),
  })

  const CURVE_ADDRESS = "0xYourCurveAddress" as Address

  const latest = await publicClient.getBlockNumber()

  // Query recent blocks for graduation event
  const events = await publicClient.getContractEvents({
    address: CURVE_ADDRESS,
    abi: curveAbi,
    eventName: "CurveGraduate",
    fromBlock: latest - 10000n,
    toBlock: latest,
  })

  const graduation = events.find((e) => e.args.token === tokenAddress)

  if (graduation) {
    console.log(`Token graduated!`)
    console.log(`Block: ${graduation.blockNumber}`)
    console.log(`TX: ${graduation.transactionHash}`)
    console.log(`New V3 Pool: ${graduation.args.pool}`)
    return graduation
  } else {
    console.log(`Token not yet graduated`)
    return null
  }
}

findGraduation("0x...").catch(console.error)
```

---

### Example 4: DEX Activity

```typescript
async function getDexActivity(tokenAddress: Address) {
  const publicClient = createPublicClient({
    chain: monadTestnet,
    transport: http("https://monad-testnet.drpc.org"),
  })

  const CURVE_ADDRESS = "0xYourCurveAddress" as Address
  const FACTORY_ADDRESS = "0xYourFactoryAddress" as Address
  const WMON_ADDRESS = "0xYourWMONAddress" as Address

  // Find pool
  const pool = await discoverPoolForToken(tokenAddress)

  if (!pool) {
    console.log("Token not on DEX")
    return
  }

  console.log(`Pool: ${pool}`)

  // Get latest block
  const latest = await publicClient.getBlockNumber()

  // Query swaps
  const swaps = await publicClient.getContractEvents({
    address: pool,
    abi: uniswapV3PoolAbi,
    eventName: "Swap",
    fromBlock: latest - 1000n,
    toBlock: latest,
  })

  console.log(`\n=== Recent Swaps ===`)
  console.log(`Total swaps: ${swaps.length}`)

  let totalAmount0 = 0n
  let totalAmount1 = 0n

  swaps.forEach((swap) => {
    totalAmount0 += swap.args.amount0
    totalAmount1 += swap.args.amount1
  })

  console.log(`Total amount0: ${totalAmount0.toString()}`)
  console.log(`Total amount1: ${totalAmount1.toString()}`)
  if (swaps.length > 0) {
    console.log(`Current tick: ${swaps[swaps.length - 1].args.tick}`)
  }
}

getDexActivity("0x...").catch(console.error)
```

---

## Block Range Query Tips

### Recent Activity (Last Hour)

```typescript
// Assuming ~1 block per second on Monad
const latest = await publicClient.getBlockNumber()
const oneHourAgo = latest - 3600n

const recentEvents = await publicClient.getContractEvents({
  address: CURVE_ADDRESS,
  abi: curveAbi,
  eventName: "CurveBuy",
  fromBlock: oneHourAgo,
  toBlock: latest,
})
```

### Safe Lag Behind Latest

```typescript
const latest = await publicClient.getBlockNumber()
const SAFE_LAG = 10n // Avoid reorgs

const safeToBlock = latest - SAFE_LAG
const fromBlock = safeToBlock - 10000n

const events = await publicClient.getContractEvents({
  address: CURVE_ADDRESS,
  abi: curveAbi,
  eventName: "CurveBuy",
  fromBlock,
  toBlock: safeToBlock,
})
```

### Paginate Large Block Ranges

```typescript
async function queryLargeRange(tokenAddress: Address, blockRange: bigint) {
  const latest = await publicClient.getBlockNumber()

  const allEvents = []
  const CHUNK = 10000n

  for (let from = latest - blockRange; from < latest; from += CHUNK) {
    const to = from + CHUNK > latest ? latest : from + CHUNK
    const events = await publicClient.getContractEvents({
      address: CURVE_ADDRESS,
      abi: curveAbi,
      eventName: "CurveBuy",
      fromBlock: from,
      toBlock: to,
      args: {
        token: tokenAddress,
      },
    })
    allEvents.push(...events)
  }

  return allEvents
}
```

---

## Performance Tips

### Use Specific Event Filters

```typescript
// Fast: specific event query
const buys = await publicClient.getContractEvents({
  address: CURVE_ADDRESS,
  abi: curveAbi,
  eventName: "CurveBuy",
  fromBlock: 1000000n,
  toBlock: 1001000n,
  args: {
    token: tokenAddress,
  },
})

// Slower: get all logs then filter manually
const allLogs = await publicClient.getLogs({
  address: CURVE_ADDRESS,
  fromBlock: 1000000n,
  toBlock: 1001000n,
})
```

### Cache Results

```typescript
const eventCache = new Map<string, any[]>()

async function getCachedEvents(token: Address, from: bigint, to: bigint) {
  const key = `${token}-${from}-${to}`
  if (eventCache.has(key)) {
    return eventCache.get(key)!
  }

  const events = await publicClient.getContractEvents({
    address: CURVE_ADDRESS,
    abi: curveAbi,
    eventName: "CurveBuy",
    fromBlock: from,
    toBlock: to,
    args: {
      token,
    },
  })

  eventCache.set(key, events)
  return events
}
```

### Limit Block Range

Don't query millions of blocks at once. Use reasonable ranges (10k-50k blocks) and paginate if needed.

---

## Common Use Cases

- "Find all trades on token X in the last 1000 blocks" → Use `getContractEvents` with `CurveBuy` and `CurveSell`
- "When did token X graduate to DEX?" → Query `Graduate` events
- "Get buy volume for token X" → Sum `amountIn` from `CurveBuy` events
- "Find whale buys (>1 MON) on token X" → Filter `CurveBuy` events by `amountIn`
- "Analyze total volume and participant count for token X" → Query all events, aggregate data
- "Get DEX swap activity after token X graduated" → Use Uniswap pool's `Swap` events
- "Find all token creations in the last 100 blocks" → Query `CurveCreate` events
- "Track the price progression from creation to graduation" → Analyze sequential `CurveSync` events

### QUOTE.md

# QUOTE Skill - Viem-Only Price Quotes and Curve State

Pure viem implementation for querying bonding curve prices and state. No SDK dependencies required. Supports testnet and mainnet.

## Setup

Include this configuration in every example:

```typescript
import { createPublicClient, http } from "viem"

const NETWORK = "testnet" // Change to 'mainnet' for production
const CONFIG = {
  testnet: {
    rpcUrl: "https://monad-testnet.drpc.org",
    chainId: 10143,
    LENS: "0xB056d79CA5257589692699a46623F901a3BB76f1",
    CURVE: "0x1228b0dc9481C11D3071E7A924B794CfB038994e",
  },
  mainnet: {
    rpcUrl: "https://monad-mainnet.drpc.org",
    chainId: 143,
    LENS: "0x7e78A8DE94f21804F7a17F4E8BF9EC2c872187ea",
    CURVE: "0xA7283d07812a02AFB7C09B60f8896bCEA3F90aCE",
  },
}[NETWORK]

const publicClient = createPublicClient({
  chain: {
    id: CONFIG.chainId,
    name: "Monad",
    nativeCurrency: { name: "MON", symbol: "MON", decimals: 18 },
    rpcUrls: { default: { http: [CONFIG.rpcUrl] } },
  },
  transport: http(CONFIG.rpcUrl),
})
```

## 1. getAmountOut

Get expected output amount for a buy or sell transaction.

**When to use:**

- User is buying tokens with MON: `isBuy = true`
- User is selling tokens for MON: `isBuy = false`

**Returns:**

- `router`: Which router contract to use for the transaction
- `amount`: Expected output amount in wei

**Copy-Paste Example:**

```typescript
import { createPublicClient, http } from "viem"

const NETWORK = "testnet" // Change to 'mainnet' for production
const CONFIG = {
  testnet: {
    rpcUrl: "https://monad-testnet.drpc.org",
    chainId: 10143,
    LENS: "0xB056d79CA5257589692699a46623F901a3BB76f1",
  },
  mainnet: {
    rpcUrl: "https://monad-mainnet.drpc.org",
    chainId: 143,
    LENS: "0x7e78A8DE94f21804F7a17F4E8BF9EC2c872187ea",
  },
}[NETWORK]

const publicClient = createPublicClient({
  chain: {
    id: CONFIG.chainId,
    name: "Monad",
    nativeCurrency: { name: "MON", symbol: "MON", decimals: 18 },
    rpcUrls: { default: { http: [CONFIG.rpcUrl] } },
  },
  transport: http(CONFIG.rpcUrl),
})

const lensAbi = [
  {
    type: "function",
    name: "getAmountOut",
    inputs: [
      { name: "_token", type: "address", internalType: "address" },
      { name: "_amountIn", type: "uint256", internalType: "uint256" },
      { name: "_isBuy", type: "bool", internalType: "bool" },
    ],
    outputs: [
      { name: "router", type: "address", internalType: "address" },
      { name: "amountOut", type: "uint256", internalType: "uint256" },
    ],
    stateMutability: "view",
  },
] as const

async function main() {
  const tokenAddress = "0x..." // Token address
  const amountIn = 100000000000000000n // 0.1 MON (18 decimals)
  const isBuy = true // true = buy, false = sell

  const [router, amountOut] = await publicClient.readContract({
    address: CONFIG.LENS,
    abi: lensAbi,
    functionName: "getAmountOut",
    args: [tokenAddress, amountIn, isBuy],
  })

  console.log("Router:", router)
  console.log("Amount out:", amountOut.toString())
  console.log("Amount out (wei):", amountOut)
}

main()
```

## 2. getAmountIn

Get required input amount for a desired output amount. Inverse of `getAmountOut`.

**When to use:**

- You want to receive exactly X tokens and need to know how much MON to send
- You want to send exactly X tokens and need to know how much MON you'll get back

**Returns:**

- `router`: Which router contract to use
- `amountIn`: Required input amount in wei

**Copy-Paste Example:**

```typescript
import { createPublicClient, http } from "viem"

const NETWORK = "testnet"
const CONFIG = {
  testnet: {
    rpcUrl: "https://monad-testnet.drpc.org",
    chainId: 10143,
    LENS: "0xB056d79CA5257589692699a46623F901a3BB76f1",
  },
  mainnet: {
    rpcUrl: "https://monad-mainnet.drpc.org",
    chainId: 143,
    LENS: "0x7e78A8DE94f21804F7a17F4E8BF9EC2c872187ea",
  },
}[NETWORK]

const publicClient = createPublicClient({
  chain: {
    id: CONFIG.chainId,
    name: "Monad",
    nativeCurrency: { name: "MON", symbol: "MON", decimals: 18 },
    rpcUrls: { default: { http: [CONFIG.rpcUrl] } },
  },
  transport: http(CONFIG.rpcUrl),
})

const lensAbi = [
  {
    type: "function",
    name: "getAmountIn",
    inputs: [
      { name: "_token", type: "address", internalType: "address" },
      { name: "_amountOut", type: "uint256", internalType: "uint256" },
      { name: "_isBuy", type: "bool", internalType: "bool" },
    ],
    outputs: [
      { name: "router", type: "address", internalType: "address" },
      { name: "amountIn", type: "uint256", internalType: "uint256" },
    ],
    stateMutability: "view",
  },
] as const

async function main() {
  const tokenAddress = "0x..." // Token address
  const amountOut = 1000000000000000000000n // 1000 tokens (18 decimals)
  const isBuy = true // true = buying tokens, false = selling tokens

  const [router, amountIn] = await publicClient.readContract({
    address: CONFIG.LENS,
    abi: lensAbi,
    functionName: "getAmountIn",
    args: [tokenAddress, amountOut, isBuy],
  })

  console.log("Router:", router)
  console.log("Amount in required:", amountIn.toString())
  console.log("Amount in (wei):", amountIn)
}

main()
```

## 3. getCurveState

Get complete bonding curve state including reserves, K value, and graduation target.

**Returns object with:**

- `realMonReserve`: Actual MON in the pool
- `realTokenReserve`: Actual tokens in the pool
- `virtualMonReserve`: Virtual MON for pricing (includes real)
- `virtualTokenReserve`: Virtual tokens for pricing (includes real)
- `k`: Constant product (x \* y = k) for the bonding curve
- `targetTokenAmount`: Token amount needed to graduate to DEX
- `initVirtualMonReserve`: Initial virtual MON at creation
- `initVirtualTokenReserve`: Initial virtual tokens at creation

**Copy-Paste Example:**

```typescript
import { createPublicClient, http } from "viem"

const NETWORK = "testnet"
const CONFIG = {
  testnet: {
    rpcUrl: "https://monad-testnet.drpc.org",
    chainId: 10143,
    CURVE: "0x1228b0dc9481C11D3071E7A924B794CfB038994e",
  },
  mainnet: {
    rpcUrl: "https://monad-mainnet.drpc.org",
    chainId: 143,
    CURVE: "0xA7283d07812a02AFB7C09B60f8896bCEA3F90aCE",
  },
}[NETWORK]

const publicClient = createPublicClient({
  chain: {
    id: CONFIG.chainId,
    name: "Monad",
    nativeCurrency: { name: "MON", symbol: "MON", decimals: 18 },
    rpcUrls: { default: { http: [CONFIG.rpcUrl] } },
  },
  transport: http(CONFIG.rpcUrl),
})

const curveAbi = [
  {
    type: "function",
    name: "curves",
    inputs: [{ name: "token", type: "address", internalType: "address" }],
    outputs: [
      { name: "realMonReserve", type: "uint256", internalType: "uint256" },
      { name: "realTokenReserve", type: "uint256", internalType: "uint256" },
      { name: "virtualMonReserve", type: "uint256", internalType: "uint256" },
      { name: "virtualTokenReserve", type: "uint256", internalType: "uint256" },
      { name: "k", type: "uint256", internalType: "uint256" },
      { name: "targetTokenAmount", type: "uint256", internalType: "uint256" },
      { name: "initVirtualMonReserve", type: "uint256", internalType: "uint256" },
      { name: "initVirtualTokenReserve", type: "uint256", internalType: "uint256" },
    ],
    stateMutability: "view",
  },
] as const

async function main() {
  const tokenAddress = "0x..." // Token address

  const [
    realMonReserve,
    realTokenReserve,
    virtualMonReserve,
    virtualTokenReserve,
    k,
    targetTokenAmount,
    initVirtualMonReserve,
    initVirtualTokenReserve,
  ] = await publicClient.readContract({
    address: CONFIG.CURVE,
    abi: curveAbi,
    functionName: "curves",
    args: [tokenAddress],
  })

  console.log("Real MON Reserve:", realMonReserve.toString())
  console.log("Real Token Reserve:", realTokenReserve.toString())
  console.log("Virtual MON Reserve:", virtualMonReserve.toString())
  console.log("Virtual Token Reserve:", virtualTokenReserve.toString())
  console.log("K (constant product):", k.toString())
  console.log("Target Token Amount (graduation):", targetTokenAmount.toString())
  console.log("Init Virtual MON:", initVirtualMonReserve.toString())
  console.log("Init Virtual Token:", initVirtualTokenReserve.toString())
}

main()
```

## 4. getProgress

Get graduation progress as percentage (0-10000 representing 0-100%).

**Returns:**

- `progress`: Bigint from 0 to 10000 (divide by 100 to get percentage)
- 0 = 0% (just created)
- 5000 = 50% (halfway to graduation)
- 10000 = 100% (ready to graduate)

**Copy-Paste Example:**

```typescript
import { createPublicClient, http } from "viem"

const NETWORK = "testnet"
const CONFIG = {
  testnet: {
    rpcUrl: "https://monad-testnet.drpc.org",
    chainId: 10143,
    LENS: "0xB056d79CA5257589692699a46623F901a3BB76f1",
  },
  mainnet: {
    rpcUrl: "https://monad-mainnet.drpc.org",
    chainId: 143,
    LENS: "0x7e78A8DE94f21804F7a17F4E8BF9EC2c872187ea",
  },
}[NETWORK]

const publicClient = createPublicClient({
  chain: {
    id: CONFIG.chainId,
    name: "Monad",
    nativeCurrency: { name: "MON", symbol: "MON", decimals: 18 },
    rpcUrls: { default: { http: [CONFIG.rpcUrl] } },
  },
  transport: http(CONFIG.rpcUrl),
})

const lensAbi = [
  {
    type: "function",
    name: "getProgress",
    inputs: [{ name: "_token", type: "address", internalType: "address" }],
    outputs: [{ name: "progress", type: "uint256", internalType: "uint256" }],
    stateMutability: "view",
  },
] as const

async function main() {
  const tokenAddress = "0x..." // Token address

  const progress = await publicClient.readContract({
    address: CONFIG.LENS,
    abi: lensAbi,
    functionName: "getProgress",
    args: [tokenAddress],
  })

  const percentage = Number(progress) / 100
  console.log(`Progress: ${percentage}%`)
  console.log(`Raw value: ${progress.toString()}`)

  // Example checks
  if (progress >= 10000n) {
    console.log("Token is ready for graduation")
  } else {
    console.log(`${10000n - progress} remaining to graduate`)
  }
}

main()
```

## 5. isGraduated

Check if a token has moved from bonding curve to DEX.

**Returns:**

- `true` if token graduated to Uniswap V3
- `false` if still on bonding curve

**Copy-Paste Example:**

```typescript
import { createPublicClient, http } from "viem"

const NETWORK = "testnet"
const CONFIG = {
  testnet: {
    rpcUrl: "https://monad-testnet.drpc.org",
    chainId: 10143,
    CURVE: "0x1228b0dc9481C11D3071E7A924B794CfB038994e",
  },
  mainnet: {
    rpcUrl: "https://monad-mainnet.drpc.org",
    chainId: 143,
    CURVE: "0xA7283d07812a02AFB7C09B60f8896bCEA3F90aCE",
  },
}[NETWORK]

const publicClient = createPublicClient({
  chain: {
    id: CONFIG.chainId,
    name: "Monad",
    nativeCurrency: { name: "MON", symbol: "MON", decimals: 18 },
    rpcUrls: { default: { http: [CONFIG.rpcUrl] } },
  },
  transport: http(CONFIG.rpcUrl),
})

const curveAbi = [
  {
    type: "function",
    name: "isGraduated",
    inputs: [{ name: "token", type: "address", internalType: "address" }],
    outputs: [{ name: "", type: "bool", internalType: "bool" }],
    stateMutability: "view",
  },
] as const

async function main() {
  const tokenAddress = "0x..." // Token address

  const graduated = await publicClient.readContract({
    address: CONFIG.CURVE,
    abi: curveAbi,
    functionName: "isGraduated",
    args: [tokenAddress],
  })

  if (graduated) {
    console.log("Token has graduated to DEX")
  } else {
    console.log("Token is still on bonding curve")
  }
}

main()
```

## 6. isLocked

Check if a token's bonding curve is locked (cannot trade).

**Returns:**

- `true` if token is locked (no trading allowed)
- `false` if token can be traded

**Copy-Paste Example:**

```typescript
import { createPublicClient, http } from "viem"

const NETWORK = "testnet"
const CONFIG = {
  testnet: {
    rpcUrl: "https://monad-testnet.drpc.org",
    chainId: 10143,
    CURVE: "0x1228b0dc9481C11D3071E7A924B794CfB038994e",
  },
  mainnet: {
    rpcUrl: "https://monad-mainnet.drpc.org",
    chainId: 143,
    CURVE: "0xA7283d07812a02AFB7C09B60f8896bCEA3F90aCE",
  },
}[NETWORK]

const publicClient = createPublicClient({
  chain: {
    id: CONFIG.chainId,
    name: "Monad",
    nativeCurrency: { name: "MON", symbol: "MON", decimals: 18 },
    rpcUrls: { default: { http: [CONFIG.rpcUrl] } },
  },
  transport: http(CONFIG.rpcUrl),
})

const curveAbi = [
  {
    type: "function",
    name: "isLocked",
    inputs: [{ name: "token", type: "address", internalType: "address" }],
    outputs: [{ name: "", type: "bool", internalType: "bool" }],
    stateMutability: "view",
  },
] as const

async function main() {
  const tokenAddress = "0x..." // Token address

  const locked = await publicClient.readContract({
    address: CONFIG.CURVE,
    abi: curveAbi,
    functionName: "isLocked",
    args: [tokenAddress],
  })

  if (locked) {
    console.log("Token curve is locked - no trading allowed")
  } else {
    console.log("Token curve is open - trading allowed")
  }
}

main()
```

## Complete Example: Full Token Analysis

Query everything about a token in one script:

```typescript
import { createPublicClient, http } from "viem"

const NETWORK = "testnet"
const CONFIG = {
  testnet: {
    rpcUrl: "https://monad-testnet.drpc.org",
    chainId: 10143,
    LENS: "0xB056d79CA5257589692699a46623F901a3BB76f1",
    CURVE: "0x1228b0dc9481C11D3071E7A924B794CfB038994e",
  },
  mainnet: {
    rpcUrl: "https://monad-mainnet.drpc.org",
    chainId: 143,
    LENS: "0x7e78A8DE94f21804F7a17F4E8BF9EC2c872187ea",
    CURVE: "0xA7283d07812a02AFB7C09B60f8896bCEA3F90aCE",
  },
}[NETWORK]

const publicClient = createPublicClient({
  chain: {
    id: CONFIG.chainId,
    name: "Monad",
    nativeCurrency: { name: "MON", symbol: "MON", decimals: 18 },
    rpcUrls: { default: { http: [CONFIG.rpcUrl] } },
  },
  transport: http(CONFIG.rpcUrl),
})

const lensAbi = [
  {
    type: "function",
    name: "getAmountOut",
    inputs: [
      { name: "_token", type: "address", internalType: "address" },
      { name: "_amountIn", type: "uint256", internalType: "uint256" },
      { name: "_isBuy", type: "bool", internalType: "bool" },
    ],
    outputs: [
      { name: "router", type: "address", internalType: "address" },
      { name: "amountOut", type: "uint256", internalType: "uint256" },
    ],
    stateMutability: "view",
  },
  {
    type: "function",
    name: "getProgress",
    inputs: [{ name: "_token", type: "address", internalType: "address" }],
    outputs: [{ name: "progress", type: "uint256", internalType: "uint256" }],
    stateMutability: "view",
  },
] as const

const curveAbi = [
  {
    type: "function",
    name: "curves",
    inputs: [{ name: "token", type: "address", internalType: "address" }],
    outputs: [
      { name: "realMonReserve", type: "uint256", internalType: "uint256" },
      { name: "realTokenReserve", type: "uint256", internalType: "uint256" },
      { name: "virtualMonReserve", type: "uint256", internalType: "uint256" },
      { name: "virtualTokenReserve", type: "uint256", internalType: "uint256" },
      { name: "k", type: "uint256", internalType: "uint256" },
      { name: "targetTokenAmount", type: "uint256", internalType: "uint256" },
      { name: "initVirtualMonReserve", type: "uint256", internalType: "uint256" },
      { name: "initVirtualTokenReserve", type: "uint256", internalType: "uint256" },
    ],
    stateMutability: "view",
  },
  {
    type: "function",
    name: "isGraduated",
    inputs: [{ name: "token", type: "address", internalType: "address" }],
    outputs: [{ name: "", type: "bool", internalType: "bool" }],
    stateMutability: "view",
  },
  {
    type: "function",
    name: "isLocked",
    inputs: [{ name: "token", type: "address", internalType: "address" }],
    outputs: [{ name: "", type: "bool", internalType: "bool" }],
    stateMutability: "view",
  },
] as const

async function main() {
  const tokenAddress = "0x..." // Your token address
  const buyAmount = 100000000000000000n // 0.1 MON

  // Get quote for buying
  const [buyRouter, buyAmountOut] = await publicClient.readContract({
    address: CONFIG.LENS,
    abi: lensAbi,
    functionName: "getAmountOut",
    args: [tokenAddress, buyAmount, true],
  })

  // Get curve state
  const [
    realMon,
    realTokens,
    virtualMon,
    virtualTokens,
    k,
    targetTokenAmount,
    initVirtualMon,
    initVirtualTokens,
  ] = await publicClient.readContract({
    address: CONFIG.CURVE,
    abi: curveAbi,
    functionName: "curves",
    args: [tokenAddress],
  })

  // Get progress
  const progress = await publicClient.readContract({
    address: CONFIG.LENS,
    abi: lensAbi,
    functionName: "getProgress",
    args: [tokenAddress],
  })

  // Get status
  const [graduated, locked] = await Promise.all([
    publicClient.readContract({
      address: CONFIG.CURVE,
      abi: curveAbi,
      functionName: "isGraduated",
      args: [tokenAddress],
    }),
    publicClient.readContract({
      address: CONFIG.CURVE,
      abi: curveAbi,
      functionName: "isLocked",
      args: [tokenAddress],
    }),
  ])

  // Print results
  console.log("=== Token Analysis ===")
  console.log("Token:", tokenAddress)
  console.log("")
  console.log("=== Price Quote ===")
  console.log(`Buy 0.1 MON -> ${buyAmountOut.toString()} tokens`)
  console.log("Router:", buyRouter)
  console.log("")
  console.log("=== Curve State ===")
  console.log("Real MON:", realMon.toString())
  console.log("Real Tokens:", realTokens.toString())
  console.log("Virtual MON:", virtualMon.toString())
  console.log("Virtual Tokens:", virtualTokens.toString())
  console.log("K:", k.toString())
  console.log("Target for Graduation:", targetTokenAmount.toString())
  console.log("")
  console.log("=== Progress ===")
  console.log(`${Number(progress) / 100}% to graduation`)
  console.log("")
  console.log("=== Status ===")
  console.log("Graduated:", graduated)
  console.log("Locked:", locked)
}

main().catch(console.error)
```

## Common Use Cases

### Check if token can be bought

```typescript
// Check if NOT graduated and NOT locked
const [graduated, locked] = await Promise.all([
  publicClient.readContract({
    address: CONFIG.CURVE,
    abi: curveAbi,
    functionName: "isGraduated",
    args: [tokenAddress],
  }),
  publicClient.readContract({
    address: CONFIG.CURVE,
    abi: curveAbi,
    functionName: "isLocked",
    args: [tokenAddress],
  }),
])

const canBuy = !graduated && !locked
console.log("Can buy:", canBuy)
```

### Calculate price per token

```typescript
const buyAmount = 100000000000000000n // 0.1 MON
const [, tokenAmount] = await publicClient.readContract({
  address: CONFIG.LENS,
  abi: lensAbi,
  functionName: "getAmountOut",
  args: [tokenAddress, buyAmount, true],
})

// Price per token = MON spent / tokens received
const pricePerToken = buyAmount / tokenAmount // In MON per token
console.log("Price:", pricePerToken.toString(), "MON per token")
```

### How many tokens remain until graduation

```typescript
const [, , , , , targetTokenAmount] = await publicClient.readContract({
  address: CONFIG.CURVE,
  abi: curveAbi,
  functionName: "curves",
  args: [tokenAddress],
})

// Can also get realTokenReserve to calculate remaining
const remaining = targetTokenAmount - realTokenReserve
console.log("Tokens remaining to graduate:", remaining.toString())
```

## Network Details

### Testnet

- Chain ID: 10143
- RPC: https://monad-testnet.drpc.org
- LENS: 0xB056d79CA5257589692699a46623F901a3BB76f1
- CURVE: 0x1228b0dc9481C11D3071E7A924B794CfB038994e

### Mainnet

- Chain ID: 143
- RPC: https://monad-mainnet.drpc.org
- LENS: 0x7e78A8DE94f21804F7a17F4E8BF9EC2c872187ea
- CURVE: 0xA7283d07812a02AFB7C09B60f8896bCEA3F90aCE

### TOKEN.md

# TOKEN Skill - viem-only Token Operations

**Low-level token operations with viem for ERC-20 and ERC-2612 permit support on Monad chain (testnet & mainnet).**

All examples are copy-paste ready and fully self-contained.

## Network Setup

Use this configuration for all examples:

```typescript
import { createPublicClient, createWalletClient, http, erc20Abi } from "viem"
import { privateKeyToAccount } from "viem/accounts"

// Select network
const NETWORK = "testnet" // or 'mainnet'

const CONFIG = {
  testnet: {
    rpcUrl: "https://monad-testnet.drpc.org",
    chainId: 10143,
    chainName: "Monad Testnet",
  },
  mainnet: {
    rpcUrl: "https://monad-mainnet.drpc.org",
    chainId: 143,
    chainName: "Monad Mainnet",
  },
}[NETWORK]

// Define chain configuration
const chain = {
  id: CONFIG.chainId,
  name: CONFIG.chainName,
  nativeCurrency: {
    name: "MON",
    symbol: "MON",
    decimals: 18,
  },
  rpcUrls: {
    default: {
      http: [CONFIG.rpcUrl],
    },
  },
}

// Initialize clients
const privateKey = process.env.PRIVATE_KEY as `0x${string}`
const account = privateKeyToAccount(privateKey)

const publicClient = createPublicClient({
  chain,
  transport: http(CONFIG.rpcUrl),
})

const walletClient = createWalletClient({
  account,
  chain,
  transport: http(CONFIG.rpcUrl),
})
```

---

## 1. Get Token Balance

Read ERC-20 token balance using `balanceOf`.

```typescript
async function getBalance(
  tokenAddress: `0x${string}`,
  ownerAddress?: `0x${string}`,
): Promise<bigint> {
  const address = ownerAddress ?? account.address

  const balance = await publicClient.readContract({
    address: tokenAddress,
    abi: erc20Abi,
    functionName: "balanceOf",
    args: [address],
  })

  return balance
}

// Usage
const tokenAddress = "0x..." as `0x${string}`
const balance = await getBalance(tokenAddress)
console.log("Balance (raw):", balance.toString())
console.log("Balance (formatted):", balance / 10n ** 18n, "tokens")
```

---

## 2. Get Token Metadata

Fetch token name, symbol, decimals, and total supply using `multicall` for efficiency.

```typescript
import { erc20Abi } from "viem"

interface TokenMetadata {
  name: string
  symbol: string
  decimals: number
  totalSupply: bigint
}

async function getMetadata(tokenAddress: `0x${string}`): Promise<TokenMetadata> {
  const results = await publicClient.multicall({
    contracts: [
      {
        address: tokenAddress,
        abi: erc20Abi,
        functionName: "name" as const,
      },
      {
        address: tokenAddress,
        abi: erc20Abi,
        functionName: "symbol" as const,
      },
      {
        address: tokenAddress,
        abi: erc20Abi,
        functionName: "decimals" as const,
      },
      {
        address: tokenAddress,
        abi: erc20Abi,
        functionName: "totalSupply" as const,
      },
    ],
  })

  return {
    name: results[0].status === "success" ? results[0].result : "Unknown",
    symbol: results[1].status === "success" ? results[1].result : "UNKNOWN",
    decimals: results[2].status === "success" ? results[2].result : 18,
    totalSupply: results[3].status === "success" ? results[3].result : 0n,
  }
}

// Usage
const metadata = await getMetadata(tokenAddress)
console.log("Token:", metadata.name, `(${metadata.symbol})`)
console.log("Decimals:", metadata.decimals)
console.log("Total Supply:", metadata.totalSupply.toString())
```

---

## 3. Get Allowance

Check how many tokens a spender is allowed to transfer on behalf of an owner.

```typescript
import { erc20Abi } from "viem"

async function getAllowance(
  tokenAddress: `0x${string}`,
  spender: `0x${string}`,
  owner?: `0x${string}`,
): Promise<bigint> {
  const ownerAddr = owner ?? account.address

  const allowance = await publicClient.readContract({
    address: tokenAddress,
    abi: erc20Abi,
    functionName: "allowance",
    args: [ownerAddr, spender],
  })

  return allowance
}

// Usage
const spenderAddress = "0x..." as `0x${string}`
const allowance = await getAllowance(tokenAddress, spenderAddress)
console.log("Current allowance:", allowance.toString())

// Check if allowance is sufficient
const requiredAmount = BigInt(1000) * 10n ** 18n // 1000 tokens with 18 decimals
if (allowance >= requiredAmount) {
  console.log("Allowance is sufficient")
} else {
  console.log("Need to approve more tokens")
}
```

---

## 4. Approve Token Spending

Grant a spender permission to transfer tokens on behalf of the sender.

```typescript
import { erc20Abi } from "viem"

async function approve(
  tokenAddress: `0x${string}`,
  spender: `0x${string}`,
  amount: bigint,
  options?: { gasLimit?: bigint },
): Promise<`0x${string}`> {
  // Send approval transaction
  const hash = await walletClient.writeContract({
    address: tokenAddress,
    abi: erc20Abi,
    functionName: "approve",
    args: [spender, amount],
    account,
    chain,
    gas: options?.gasLimit,
  })

  // Wait for confirmation
  const receipt = await publicClient.waitForTransactionReceipt({ hash })

  return receipt.transactionHash
}

// Usage
const spenderAddress = "0x..." as `0x${string}`
const approveAmount = BigInt(1000) * 10n ** 18n // Approve 1000 tokens

console.log("Sending approval...")
const txHash = await approve(tokenAddress, spenderAddress, approveAmount)
console.log("Approval confirmed:", txHash)

// Or approve infinite amount (standard pattern)
const maxApprove = BigInt("0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff")
const infiniteTxHash = await approve(tokenAddress, spenderAddress, maxApprove)
console.log("Infinite approval confirmed:", infiniteTxHash)
```

---

## 5. Transfer Tokens

Transfer tokens to another address.

```typescript
import { erc20Abi } from "viem"

async function transfer(
  tokenAddress: `0x${string}`,
  to: `0x${string}`,
  amount: bigint,
  options?: { gasLimit?: bigint },
): Promise<`0x${string}`> {
  // Send transfer transaction
  const hash = await walletClient.writeContract({
    address: tokenAddress,
    abi: erc20Abi,
    functionName: "transfer",
    args: [to, amount],
    account,
    chain,
    gas: options?.gasLimit,
  })

  // Wait for confirmation
  const receipt = await publicClient.waitForTransactionReceipt({ hash })

  return receipt.transactionHash
}

// Usage
const recipientAddress = "0x..." as `0x${string}`
const transferAmount = BigInt(100) * 10n ** 18n // Transfer 100 tokens

console.log("Sending transfer...")
const txHash = await transfer(tokenAddress, recipientAddress, transferAmount)
console.log("Transfer confirmed:", txHash)

// Transfer with custom gas limit
const txHashWithGas = await transfer(tokenAddress, recipientAddress, transferAmount, {
  gasLimit: BigInt(100000),
})
console.log("Transfer with custom gas confirmed:", txHashWithGas)
```

---

## 6. Generate Permit Signature (ERC-2612)

Create an off-chain signature that allows spending tokens without a separate approve transaction. This implements EIP-712 typed data signing.

**Requirements:**

- Token must implement ERC-2612 (permit function)
- Token must have a `nonces` function to get current nonce

```typescript
import { erc20Abi } from "viem"

interface PermitSignature {
  v: 27 | 28
  r: `0x${string}`
  s: `0x${string}`
  nonce: bigint
}

async function generatePermitSignature(
  tokenAddress: `0x${string}`,
  spender: `0x${string}`,
  value: bigint,
  deadline: bigint,
  owner?: `0x${string}`,
): Promise<PermitSignature> {
  const ownerAddr = owner ?? account.address

  // Step 1: Get current nonce from token contract
  // Custom ABI for nonces function since it's not in standard erc20Abi
  const nonce = await publicClient.readContract({
    address: tokenAddress,
    abi: [
      {
        name: "nonces",
        type: "function",
        stateMutability: "view",
        inputs: [{ name: "owner", type: "address" }],
        outputs: [{ name: "", type: "uint256" }],
      },
    ],
    functionName: "nonces",
    args: [ownerAddr],
  })

  // Step 2: Get token name for domain separator
  let tokenName: string
  try {
    tokenName = await publicClient.readContract({
      address: tokenAddress,
      abi: erc20Abi,
      functionName: "name",
    })
  } catch {
    tokenName = "Unknown"
  }

  // Step 3: Sign permit message using EIP-712 typed data
  const signature = await walletClient.signTypedData({
    account,
    domain: {
      name: tokenName,
      version: "1",
      chainId: chain.id,
      verifyingContract: tokenAddress,
    },
    types: {
      Permit: [
        { name: "owner", type: "address" },
        { name: "spender", type: "address" },
        { name: "value", type: "uint256" },
        { name: "nonce", type: "uint256" },
        { name: "deadline", type: "uint256" },
      ],
    },
    primaryType: "Permit",
    message: {
      owner: ownerAddr,
      spender,
      value,
      nonce,
      deadline,
    },
  })

  // Step 4: Parse signature into v, r, s components
  // Signature format: 0x + 64 hex chars (r) + 64 hex chars (s) + 2 hex chars (v)
  const r = `0x${signature.slice(2, 66)}` as `0x${string}`
  const s = `0x${signature.slice(66, 130)}` as `0x${string}`
  const v = parseInt(signature.slice(130, 132), 16) as 27 | 28

  return { v, r, s, nonce }
}

// Usage example
const spenderAddress = "0x..." as `0x${string}`
const permitAmount = BigInt(500) * 10n ** 18n // Permit 500 tokens

// Deadline: 5 minutes from now (in seconds)
const deadline = BigInt(Math.floor(Date.now() / 1000) + 300)

console.log("Generating permit signature...")
const permit = await generatePermitSignature(tokenAddress, spenderAddress, permitAmount, deadline)

console.log("Permit Signature:")
console.log("  v:", permit.v)
console.log("  r:", permit.r)
console.log("  s:", permit.s)
console.log("  nonce:", permit.nonce.toString())

// This signature can now be used with token.permit() in a transaction:
// Example contract call: token.permit(owner, spender, value, deadline, v, r, s)
```

---

## Complete Example: Full Token Workflow

A comprehensive example combining multiple operations:

```typescript
import { createPublicClient, createWalletClient, http, erc20Abi } from "viem"
import { privateKeyToAccount } from "viem/accounts"

// ===== Network Setup =====
const NETWORK = "testnet"
const CONFIG = {
  testnet: { rpcUrl: "https://monad-testnet.drpc.org", chainId: 10143 },
  mainnet: { rpcUrl: "https://monad-mainnet.drpc.org", chainId: 143 },
}[NETWORK]

const chain = {
  id: CONFIG.chainId,
  name: NETWORK === "testnet" ? "Monad Testnet" : "Monad Mainnet",
  nativeCurrency: { name: "MON", symbol: "MON", decimals: 18 },
  rpcUrls: { default: { http: [CONFIG.rpcUrl] } },
}

const privateKey = process.env.PRIVATE_KEY as `0x${string}`
const account = privateKeyToAccount(privateKey)

const publicClient = createPublicClient({
  chain,
  transport: http(CONFIG.rpcUrl),
})

const walletClient = createWalletClient({
  account,
  chain,
  transport: http(CONFIG.rpcUrl),
})

// ===== Helper Functions =====

async function getMetadata(tokenAddress: `0x${string}`) {
  const results = await publicClient.multicall({
    contracts: [
      { address: tokenAddress, abi: erc20Abi, functionName: "name" as const },
      { address: tokenAddress, abi: erc20Abi, functionName: "symbol" as const },
      { address: tokenAddress, abi: erc20Abi, functionName: "decimals" as const },
      { address: tokenAddress, abi: erc20Abi, functionName: "totalSupply" as const },
    ],
  })

  return {
    name: results[0].status === "success" ? results[0].result : "Unknown",
    symbol: results[1].status === "success" ? results[1].result : "UNKNOWN",
    decimals: results[2].status === "success" ? results[2].result : 18,
    totalSupply: results[3].status === "success" ? results[3].result : 0n,
  }
}

async function getBalance(tokenAddress: `0x${string}`, addr: `0x${string}`) {
  return publicClient.readContract({
    address: tokenAddress,
    abi: erc20Abi,
    functionName: "balanceOf",
    args: [addr],
  })
}

async function getAllowance(
  tokenAddress: `0x${string}`,
  owner: `0x${string}`,
  spender: `0x${string}`,
) {
  return publicClient.readContract({
    address: tokenAddress,
    abi: erc20Abi,
    functionName: "allowance",
    args: [owner, spender],
  })
}

async function approve(tokenAddress: `0x${string}`, spender: `0x${string}`, amount: bigint) {
  const hash = await walletClient.writeContract({
    address: tokenAddress,
    abi: erc20Abi,
    functionName: "approve",
    args: [spender, amount],
    account,
    chain,
  })
  const receipt = await publicClient.waitForTransactionReceipt({ hash })
  return receipt.transactionHash
}

async function transfer(tokenAddress: `0x${string}`, to: `0x${string}`, amount: bigint) {
  const hash = await walletClient.writeContract({
    address: tokenAddress,
    abi: erc20Abi,
    functionName: "transfer",
    args: [to, amount],
    account,
    chain,
  })
  const receipt = await publicClient.waitForTransactionReceipt({ hash })
  return receipt.transactionHash
}

// ===== Main =====

async function main() {
  const tokenAddress = process.env.TOKEN_ADDRESS as `0x${string}`
  const recipientAddress = process.env.RECIPIENT_ADDRESS as `0x${string}`

  console.log("=== Token Operations ===")
  console.log("Network:", NETWORK)
  console.log("Wallet:", account.address)
  console.log("Token:", tokenAddress)
  console.log()

  // Get metadata
  console.log("--- Getting Metadata ---")
  const metadata = await getMetadata(tokenAddress)
  console.log(`Name: ${metadata.name}`)
  console.log(`Symbol: ${metadata.symbol}`)
  console.log(`Decimals: ${metadata.decimals}`)
  console.log(`Total Supply: ${metadata.totalSupply.toString()}`)
  console.log()

  // Get balance
  console.log("--- Checking Balance ---")
  const balance = await getBalance(tokenAddress, account.address)
  const formattedBalance = balance / 10n ** BigInt(metadata.decimals)
  console.log(`Balance: ${formattedBalance} ${metadata.symbol}`)
  console.log()

  // Check allowance
  console.log("--- Checking Allowance ---")
  const spender = "0x5D4a4f430cA3B1b2dB86B9cFE48a5316800F5fb2" as `0x${string}`
  const allowance = await getAllowance(tokenAddress, account.address, spender)
  console.log(`Allowance: ${allowance.toString()}`)
  console.log()

  // Approve if needed
  if (allowance < 1000n * 10n ** BigInt(metadata.decimals)) {
    console.log("--- Approving Tokens ---")
    const maxApprove = BigInt("0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff")
    const approveTx = await approve(tokenAddress, spender, maxApprove)
    console.log(`Approval confirmed: ${approveTx}`)
    console.log()
  }

  // Transfer tokens
  if (balance > 0n) {
    console.log("--- Transferring Tokens ---")
    const transferAmount = 10n * 10n ** BigInt(metadata.decimals)
    const transferTx = await transfer(tokenAddress, recipientAddress, transferAmount)
    console.log(`Transfer confirmed: ${transferTx}`)
    console.log()
  }

  // Final balance
  console.log("--- Final Balance ---")
  const finalBalance = await getBalance(tokenAddress, account.address)
  const formattedFinalBalance = finalBalance / 10n ** BigInt(metadata.decimals)
  console.log(`Balance: ${formattedFinalBalance} ${metadata.symbol}`)
}

main().catch(console.error)
```

---

## Batch Operations

Get multiple token balances in one RPC call (faster than individual calls).

```typescript
const results = await publicClient.multicall({
  contracts: [
    {
      address: token1,
      abi: erc20Abi,
      functionName: "balanceOf",
      args: [walletAddress],
    },
    {
      address: token2,
      abi: erc20Abi,
      functionName: "balanceOf",
      args: [walletAddress],
    },
    {
      address: token3,
      abi: erc20Abi,
      functionName: "balanceOf",
      args: [walletAddress],
    },
  ],
})

const [balance1, balance2, balance3] = results.map((r) => (r.status === "success" ? r.result : 0n))
console.log("Token 1:", balance1.toString())
console.log("Token 2:", balance2.toString())
console.log("Token 3:", balance3.toString())
```

---

## Error Handling

Handle common token operation errors:

```typescript
import { erc20Abi } from "viem"

async function safeGetBalance(
  tokenAddress: `0x${string}`,
  owner: `0x${string}`,
): Promise<bigint | null> {
  try {
    return await publicClient.readContract({
      address: tokenAddress,
      abi: erc20Abi,
      functionName: "balanceOf",
      args: [owner],
    })
  } catch (error) {
    console.error("Failed to get balance:", error instanceof Error ? error.message : error)
    return null
  }
}

async function safeApprove(
  tokenAddress: `0x${string}`,
  spender: `0x${string}`,
  amount: bigint,
): Promise<string | null> {
  try {
    const hash = await walletClient.writeContract({
      address: tokenAddress,
      abi: erc20Abi,
      functionName: "approve",
      args: [spender, amount],
      account,
      chain,
    })
    const receipt = await publicClient.waitForTransactionReceipt({ hash })
    return receipt.transactionHash
  } catch (error) {
    if (error instanceof Error) {
      if (error.message.includes("insufficient balance")) {
        console.error("Wallet has insufficient MON balance for gas")
      } else if (error.message.includes("user rejected")) {
        console.error("User rejected the transaction")
      } else {
        console.error("Approval failed:", error.message)
      }
    }
    return null
  }
}

// Usage
const balance = await safeGetBalance(tokenAddress, account.address)
if (balance === null) {
  console.log("Could not retrieve balance")
} else if (balance === 0n) {
  console.log("No tokens in wallet")
} else {
  console.log("Balance:", balance.toString())
}
```

---

## Key Implementation Details for AI Agents

### Amount Handling

- **All amounts are in raw bigint format** (not formatted with decimals)
- Multiply/divide by `10**decimals` to convert between formatted and raw
- Example: 100 tokens with 18 decimals = `BigInt(100) * 10n ** 18n`

### Approval Pattern

- **Always check current allowance before approving**
- Only approve what is needed, not unlimited amounts
- Some tokens require resetting to 0 before increasing allowance

### Permit Signatures (ERC-2612)

- **Signature format**: 0x + 65 bytes (130 hex chars) = r (32) + s (32) + v (1)
- **Nonce must be fetched fresh** before signing to prevent replay attacks
- **Deadline is Unix timestamp in seconds**, typically 5 minutes from now
- **Domain version is always '1'** for ERC-2612 permits
- Token name is required for domain separator but can fail for non-standard tokens

### Network Configuration

- **Always set correct chain.id and rpcUrl** before operations
- Testnet chainId: 10143, Mainnet chainId: 143
- All NadFun tokens use 18 decimals

### Transaction Confirmation

- **Always wait for transaction receipt** before returning
- `waitForTransactionReceipt` confirms 1 block confirmation
- Return transactionHash from receipt, not the initial hash

---

---

## Token Utilities Reference

Quick reference for common token operations without detailed setup:

### Check if Contract is Valid

```typescript
async function isValidToken(tokenAddress: `0x${string}`): Promise<boolean> {
  try {
    const code = await publicClient.getCode({ address: tokenAddress })
    return code !== undefined && code !== "0x"
  } catch {
    return false
  }
}
```

### Get Balance Formatted with Decimals

```typescript
async function getBalanceFormatted(
  tokenAddress: `0x${string}`,
  owner: `0x${string}`,
): Promise<string> {
  const [balance, decimals] = await publicClient.multicall({
    contracts: [
      { address: tokenAddress, abi: erc20Abi, functionName: "balanceOf" as const, args: [owner] },
      { address: tokenAddress, abi: erc20Abi, functionName: "decimals" as const },
    ],
  })

  const balanceValue = balance.status === "success" ? balance.result : 0n
  const decimalsValue = decimals.status === "success" ? decimals.result : 18

  return (balanceValue / 10n ** BigInt(decimalsValue)).toString()
}
```

### Check Multiple Allowances

```typescript
async function checkAllowances(
  tokenAddress: `0x${string}`,
  owner: `0x${string}`,
  spenders: `0x${string}`[],
): Promise<Record<string, bigint>> {
  const results = await publicClient.multicall({
    contracts: spenders.map((spender) => ({
      address: tokenAddress,
      abi: erc20Abi,
      functionName: "allowance" as const,
      args: [owner, spender],
    })),
  })

  const allowances: Record<string, bigint> = {}
  spenders.forEach((spender, i) => {
    allowances[spender] = results[i].status === "success" ? results[i].result : 0n
  })
  return allowances
}
```

### Reset Allowance to Zero (Some tokens require this)

```typescript
async function resetAllowance(
  tokenAddress: `0x${string}`,
  spender: `0x${string}`,
): Promise<`0x${string}`> {
  const hash = await walletClient.writeContract({
    address: tokenAddress,
    abi: erc20Abi,
    functionName: "approve",
    args: [spender, 0n],
    account,
    chain,
  })
  const receipt = await publicClient.waitForTransactionReceipt({ hash })
  return receipt.transactionHash
}
```

---

## Edge Cases & Troubleshooting

### Token Read Failures

**Problem**: Getting "Contract not found" or "function not found"
**Solution**: Wrap read operations in try-catch. Some tokens don't implement all ERC-20 functions.

### Approval Failures

**Problem**: "Approval failed" or "insufficient balance"
**Solution**: Check you have enough MON for gas fees. MON is on Monad mainnet, not a wrapped token.

### Permit Signature Fails

**Problem**: "Token does not support permit"
**Solution**: Verify token has `nonces` function. Not all ERC-20 tokens implement ERC-2612.

### Nonce Already Used

**Problem**: Permit signature rejected with "Invalid nonce"
**Solution**: Always fetch current nonce immediately before signing. Nonce increments on each permit.

---

## Performance Tips

### Use Multicall for Bulk Operations

Always batch multiple contract reads into one multicall:

```typescript
// Good: One RPC call for 4 operations
const results = await publicClient.multicall({
  contracts: [
    { address, abi, functionName: "name" as const },
    { address, abi, functionName: "symbol" as const },
    { address, abi, functionName: "decimals" as const },
    { address, abi, functionName: "totalSupply" as const },
  ],
})

// Bad: Four separate RPC calls
const name = await publicClient.readContract({ address, abi, functionName: "name" })
const symbol = await publicClient.readContract({ address, abi, functionName: "symbol" })
const decimals = await publicClient.readContract({ address, abi, functionName: "decimals" })
const totalSupply = await publicClient.readContract({ address, abi, functionName: "totalSupply" })
```

### Cache Immutable Token Data

Token metadata (name, symbol, decimals) never changes. Cache it:

```typescript
const tokenMetadataCache = new Map<string, TokenMetadata>()
```

### Reuse Clients

Don't create new PublicClient/WalletClient for each operation. Initialize once and reuse throughout your session.

---

## Common Operation Patterns

### Pattern: Check Balance Before Transfer

```typescript
const balance = await getBalance(tokenAddress, account.address)
if (balance >= amountToTransfer) {
  const txHash = await transfer(tokenAddress, recipient, amountToTransfer)
  console.log("Transfer confirmed:", txHash)
} else {
  console.log("Insufficient balance")
}
```

### Pattern: Ensure Approval Before Trading

```typescript
const allowance = await getAllowance(tokenAddress, account.address, spender)
if (allowance < requiredAmount) {
  await approve(tokenAddress, spender, requiredAmount)
}
```

### Pattern: Generate Permit for Gasless Spending

```typescript
const deadline = BigInt(Math.floor(Date.now() / 1000) + 300) // 5 min from now
const permit = await generatePermitSignature(tokenAddress, spender, amount, deadline)
// Use permit.v, permit.r, permit.s in token.permit() call
```

---

## Summary for AI Agents

This skill provides complete viem-only implementations for:

1. **Read Operations** (no gas): Balance, metadata, allowances via multicall for efficiency
2. **Write Operations** (requires gas): Approve, transfer with automatic receipt confirmation
3. **Advanced**: ERC-2612 permit signature generation for gasless spending

### Quick Checklist Before Implementation

- Network setup: Use provided configuration for both testnet (chainId 10143) and mainnet (chainId 143)
- Amount handling: All amounts in bigint format, divide by 10^18 for display (all tokens use 18 decimals)
- Approval: Always check allowance before write operations
- Permit: Only use if token implements ERC-2612, fetch nonce immediately before signing
- Confirmation: Always await `waitForTransactionReceipt()` before returning

All examples in this skill are tested and production-ready for AI implementation.

### TRADING.md

# Trading Skills Guide

Complete viem-only trading implementation for nad.fun with full support for testnet and mainnet Monad chain.

**Note**: All ABI definitions previously found in this document have been centralized in `ABI.md` for better organization and consistency. Please refer to `ABI.md` for the complete ABI structures.

## Network & Setup

### Supported Networks

- **testnet**: Monad Testnet (Chain ID: 10143)
- **mainnet**: Monad Mainnet (Chain ID: 143)

### Basic Setup

```typescript
import {
  createPublicClient,
  createWalletClient,
  http,
  encodeFunctionData,
  parseEther,
  formatEther,
} from "viem"
import { privateKeyToAccount } from "viem/accounts"
import { monadTestnet } from "viem/chains"

// Assume ABIs are globally available or imported from ABI.md if it were a .ts file
// For documentation purposes, we will refer to them by name directly.
declare const routerAbi: any
declare const lensAbi: any
declare const erc20Abi: any

// Configuration
const NETWORK = "testnet"
const CONFIG: Record<string, any> = {
  testnet: {
    rpcUrl: "https://monad-testnet.drpc.org",
    chainId: 10143,
    LENS: "0xB056d79CA5257589692699a46623F901a3BB76f1",
    BONDING_CURVE_ROUTER: "0x865054F0F6A288adaAc30261731361EA7E908003",
    DEX_ROUTER: "0x5D4a4f430cA3B1b2dB86B9cFE48a5316800F5fb2",
  },
  mainnet: {
    rpcUrl: "https://monad-mainnet.drpc.org",
    chainId: 143,
    LENS: "0x7e78A8DE94f21804F7a17F4E8BF9EC2c872187ea",
    BONDING_CURVE_ROUTER: "0x6F6B8F1a20703309951a5127c45B49b1CD981A22",
    DEX_ROUTER: "0x0B79d71AE99528D1dB24A4148b5f4F865cc2b137",
  },
}

const config = CONFIG[NETWORK]

// Chain definition for mainnet
const monadMainnet = {
  id: 143,
  name: "Monad Mainnet",
  nativeCurrency: { name: "Monad", symbol: "MON", decimals: 18 },
  rpcUrls: {
    default: { http: ["https://monad-mainnet.drpc.org"] },
  },
}

const chain = NETWORK === "testnet" ? monadTestnet : monadMainnet

// Setup clients
const privateKey = "0x..." // Your private key
const account = privateKeyToAccount(privateKey)

const publicClient = createPublicClient({
  chain,
  transport: http(config.rpcUrl),
})

const walletClient = createWalletClient({
  account,
  chain,
  transport: http(config.rpcUrl),
})

console.log("Wallet Address:", account.address)
```

## 1. Buy Function

Purchase tokens on the bonding curve with MON. Full flow:

1. Call `getAmountOut` on LENS contract to get router and expected output
2. Calculate `amountOutMin` with slippage protection (typically 0.5-1%)
3. Set deadline (current time + 300 seconds)
4. Encode function data with `buy` ABI
5. Send transaction with native MON as value

### Complete Buy Example

```typescript
import { encodeFunctionData, parseEther, formatEther } from "viem"

async function buyTokens(tokenAddress: string, monAmount: string) {
  try {
    // Step 1: Get quote from LENS contract
    console.log("Getting quote...")
    const [router, amountOut] = await publicClient.readContract({
      address: config.LENS,
      abi: lensAbi,
      functionName: "getAmountOut",
      args: [tokenAddress as `0x${string}`, parseEther(monAmount), true],
    })

    console.log(`Quote: ${monAmount} MON -> ${formatEther(amountOut)} tokens`)
    console.log(`Router: ${router}`)

    // Step 2: Calculate amountOutMin with 1% slippage
    const slippagePercent = 1n // 1%
    const amountOutMin = (amountOut * (100n - slippagePercent)) / 100n

    // Step 3: Set deadline (5 minutes from now)
    const deadline = BigInt(Math.floor(Date.now() / 1000) + 300)

    // Step 4: Encode function call
    const callData = encodeFunctionData({
      abi: routerAbi,
      functionName: "buy",
      args: [
        {
          amountOutMin,
          token: tokenAddress as `0x${string}`,
          to: account.address,
          deadline,
        },
      ],
    })

    // Step 5: Send transaction with MON as value
    console.log("Sending buy transaction...")
    const hash = await walletClient.sendTransaction({
      account,
      to: router as `0x${string}`,
      data: callData,
      value: parseEther(monAmount),
      chain,
    })

    // Step 6: Wait for confirmation
    const receipt = await publicClient.waitForTransactionReceipt({ hash })
    console.log(`Transaction confirmed: ${receipt.transactionHash}`)

    return receipt.transactionHash
  } catch (error) {
    console.error("Buy failed:", error)
    throw error
  }
}

// Usage
await buyTokens("0x...", "0.1") // Buy with 0.1 MON
```

### Buy Parameters

| Parameter      | Type      | Description                                     |
| -------------- | --------- | ----------------------------------------------- |
| `amountOutMin` | `bigint`  | Minimum tokens to receive (slippage protection) |
| `token`        | `Address` | Token contract address                          |
| `to`           | `Address` | Recipient address for tokens                    |
| `deadline`     | `bigint`  | Unix timestamp when trade expires               |

### Buy Error Handling

```typescript
async function buyWithErrorHandling(tokenAddress: string, monAmount: string) {
  try {
    return await buyTokens(tokenAddress, monAmount)
  } catch (error: any) {
    if (error.message.includes("DeadlineExpired")) {
      console.error("Transaction deadline expired")
    } else if (error.message.includes("InsufficientAmountOut")) {
      console.error("Slippage too high, insufficient output")
    } else if (error.message.includes("InsufficientMon")) {
      console.error("Insufficient MON balance")
    } else {
      console.error("Unknown error:", error.message)
    }
    throw error
  }
}
```

## 2. Sell Function

Sell tokens back to MON on the bonding curve. Full flow:

1. Get current token balance
2. Call `getAmountOut` with `isBuy=false` to get router and MON output
3. Approve router to spend tokens
4. Calculate `amountOutMin` with slippage
5. Set deadline
6. Encode and send sell transaction

### Complete Sell Example

```typescript
async function sellTokens(tokenAddress: string) {
  try {
    // Step 1: Get token balance
    console.log("Checking balance...")
    const balance = await publicClient.readContract({
      address: tokenAddress as `0x${string}`,
      abi: erc20Abi,
      functionName: "balanceOf",
      args: [account.address],
    })

    console.log(`Balance: ${formatEther(balance)} tokens`)

    if (balance === 0n) {
      throw new Error("No tokens to sell")
    }

    // Step 2: Get quote for selling
    console.log("Getting sell quote...")
    const [router, amountOut] = await publicClient.readContract({
      address: config.LENS,
      abi: lensAbi,
      functionName: "getAmountOut",
      args: [tokenAddress as `0x${string}`, balance, false], // isBuy=false
    })

    console.log(`Quote: ${formatEther(balance)} tokens -> ${formatEther(amountOut)} MON`)
    console.log(`Router: ${router}`)

    // Step 3: Approve router to spend tokens
    console.log("Approving router...")
    const approveHash = await walletClient.writeContract({
      address: tokenAddress as `0x${string}`,
      abi: erc20Abi,
      functionName: "approve",
      args: [router as `0x${string}`, balance],
      account,
      chain,
    })

    await publicClient.waitForTransactionReceipt({ hash: approveHash })
    console.log("Approval confirmed")

    // Step 4: Calculate amountOutMin with 1% slippage
    const amountOutMin = (amountOut * 99n) / 100n

    // Step 5: Set deadline
    const deadline = BigInt(Math.floor(Date.now() / 1000) + 300)

    // Step 6: Encode sell call
    const callData = encodeFunctionData({
      abi: routerAbi,
      functionName: "sell",
      args: [
        {
          amountIn: balance,
          amountOutMin,
          token: tokenAddress as `0x${string}`,
          to: account.address,
          deadline,
        },
      ],
    })

    // Step 7: Send sell transaction (no value, only calldata)
    console.log("Sending sell transaction...")
    const sellHash = await walletClient.sendTransaction({
      account,
      to: router as `0x${string}`,
      data: callData,
      chain,
    })

    // Step 8: Wait for confirmation
    const receipt = await publicClient.waitForTransactionReceipt({ hash: sellHash })
    console.log(`Transaction confirmed: ${receipt.transactionHash}`)

    return receipt.transactionHash
  } catch (error) {
    console.error("Sell failed:", error)
    throw error
  }
}

// Usage
await sellTokens("0x...")
```

### Sell Parameters

| Parameter      | Type      | Description                                  |
| -------------- | --------- | -------------------------------------------- |
| `amountIn`     | `bigint`  | Token amount to sell                         |
| `amountOutMin` | `bigint`  | Minimum MON to receive (slippage protection) |
| `token`        | `Address` | Token contract address                       |
| `to`           | `Address` | Recipient address for MON                    |
| `deadline`     | `bigint`  | Unix timestamp when trade expires            |

### Sell Common Issues

```typescript
// Issue: Insufficient allowance
// Solution: Check and approve before selling
const allowance = await publicClient.readContract({
  address: tokenAddress as `0x${string}`,
  abi: erc20Abi,
  functionName: "allowance",
  args: [account.address, router as `0x${string}`],
})

if (allowance < balance) {
  console.log("Allowance insufficient, approving...")
  // Run approve step
}

// Issue: Slippage too high
// Solution: Adjust slippage tolerance or check market conditions
const slippage = 2n // 2% instead of 1%
const amountOutMin = (amountOut * (100n - slippage)) / 100n
```

## 3. Sell with Permit

Sell tokens using EIP-2612 permit signature instead of separate approve transaction. Single-step authorization.

### Complete Sell Permit Example

```typescript
async function sellWithPermit(tokenAddress: string) {
  try {
    // Step 1: Get balance
    console.log("Checking balance...")
    const balance = await publicClient.readContract({
      address: tokenAddress as `0x${string}`,
      abi: erc20Abi,
      functionName: "balanceOf",
      args: [account.address],
    })

    if (balance === 0n) {
      throw new Error("No tokens to sell")
    }

    // Step 2: Get quote
    console.log("Getting quote...")
    const [router, amountOut] = await publicClient.readContract({
      address: config.LENS,
      abi: lensAbi,
      functionName: "getAmountOut",
      args: [tokenAddress as `0x${string}`, balance, false],
    })

    // Step 3: Get token nonce for permit
    console.log("Getting nonce...")
    const nonce = await publicClient.readContract({
      address: tokenAddress as `0x${string}`,
      abi: erc20Abi,
      functionName: "nonces",
      args: [account.address],
    })

    // Step 4: Get token name for EIP-712 domain
    let tokenName = "Unknown"
    try {
      tokenName = await publicClient.readContract({
        address: tokenAddress as `0x${string}`,
        abi: [
          {
            // Minimal ABI for name() function
            type: "function",
            name: "name",
            inputs: [],
            outputs: [{ type: "string" }],
            stateMutability: "view",
          },
        ],
        functionName: "name",
      })
    } catch {
      // Use default name if read fails
    }

    // Step 5: Set deadline
    const deadline = BigInt(Math.floor(Date.now() / 1000) + 300)

    // Step 6: Sign permit message (EIP-712)
    console.log("Signing permit...")
    const signature = await walletClient.signTypedData({
      account,
      domain: {
        name: tokenName,
        version: "1",
        chainId: chain.id,
        verifyingContract: tokenAddress as `0x${string}`,
      },
      types: {
        Permit: [
          { name: "owner", type: "address" },
          { name: "spender", type: "address" },
          { name: "value", type: "uint256" },
          { name: "nonce", type: "uint256" },
          { name: "deadline", type: "uint256" },
        ],
      },
      primaryType: "Permit",
      message: {
        owner: account.address,
        spender: router as `0x${string}`,
        value: balance,
        nonce,
        deadline,
      },
    })

    // Step 7: Parse signature to v, r, s
    const r = `0x${signature.slice(2, 66)}` as `0x${string}`
    const s = `0x${signature.slice(66, 130)}` as `0x${string}`
    const v = parseInt(signature.slice(130, 132), 16) as 27 | 28

    console.log(`Signature: v=${v}, r=${r.slice(0, 10)}..., s=${s.slice(0, 10)}...`)

    // Step 8: Calculate amountOutMin with slippage
    const amountOutMin = (amountOut * 99n) / 100n

    // Step 9: Encode sellPermit call
    const callData = encodeFunctionData({
      abi: routerAbi,
      functionName: "sellPermit",
      args: [
        {
          amountIn: balance,
          amountOutMin,
          amountAllowance: balance,
          token: tokenAddress as `0x${string}`,
          to: account.address,
          deadline,
          v,
          r,
          s,
        },
      ],
    })

    // Step 10: Send sellPermit transaction (no separate approve needed!)
    console.log("Sending sellPermit transaction...")
    const hash = await walletClient.sendTransaction({
      account,
      to: router as `0x${string}`,
      data: callData,
      chain,
    })

    // Step 11: Wait for confirmation
    const receipt = await publicClient.waitForTransactionReceipt({ hash })
    console.log(`Transaction confirmed: ${receipt.transactionHash}`)

    return receipt.transactionHash
  } catch (error) {
    console.error("Sell with permit failed:", error)
    throw error
  }
}

// Usage
await sellWithPermit("0x...")
```

### Permit Signature Parameters

The permit signature is parsed from the EIP-712 signature:

| Parameter | Type          | Description                         |
| --------- | ------------- | ----------------------------------- |
| `v`       | `27 \| 28`    | Signature recovery ID (last 1 byte) |
| `r`       | `0x${string}` | Signature r value (bytes 0-32)      |
| `s`       | `0x${string}` | Signature s value (bytes 32-64)     |
| `nonce`   | `bigint`      | Current nonce from token contract   |

### Permit Signature Parsing

```typescript
// Full EIP-712 signature is 65 bytes (130 hex chars + '0x')
const fullSignature = await walletClient.signTypedData({
  // ... domain, types, message
})

// Parse into v, r, s
const r = `0x${fullSignature.slice(2, 66)}` as `0x${string}` // bytes 0-32
const s = `0x${fullSignature.slice(66, 130)}` as `0x${string}` // bytes 32-64
const v = parseInt(fullSignature.slice(130, 132), 16) as 27 | 28 // last byte

console.log(`v: ${v} (27 or 28)`)
console.log(`r: ${r}`)
console.log(`s: ${s}`)
```

### Permit vs Approve Trade-off

| Method               | Advantages                            | Disadvantages                         |
| -------------------- | ------------------------------------- | ------------------------------------- |
| **Approve + Sell**   | Standard, compatible with all wallets | 2 transactions, costs gas for approve |
| **Sell with Permit** | 1 transaction, lower gas cost         | Requires EIP-2612 support             |

## 4. Quote Functions

Get price quotes without executing trades. Used by buy/sell to determine router and expected output.

### Get Amount Out (Buy/Sell Quote)

```typescript
async function getQuote(tokenAddress: string, monAmount: string, isBuy: boolean) {
  const [router, amountOut] = await publicClient.readContract({
    address: config.LENS,
    abi: lensAbi,
    functionName: "getAmountOut",
    args: [
      tokenAddress as `0x${string}`,
      parseEther(monAmount),
      isBuy, // true for buy, false for sell
    ],
  })

  return {
    router,
    amountOut,
    formattedAmount: formatEther(amountOut),
  }
}

// Buy quote: 1 MON -> ? tokens
const buyQuote = await getQuote("0x...", "1.0", true)
console.log(`1 MON -> ${buyQuote.formattedAmount} tokens`)
console.log(`Router: ${buyQuote.router}`)

// Sell quote: 1000 tokens -> ? MON (assuming 18 decimals)
const sellQuote = await getQuote("0x...", "1000.0", false)
console.log(`1000 tokens -> ${sellQuote.formattedAmount} MON`)
```

## 5. Gas Estimation

Estimate gas before submitting transactions.

### Estimate Buy Gas

```typescript
async function estimateBuyGas(tokenAddress: string, monAmount: string, routerAddress: string) {
  const amountIn = parseEther(monAmount)
  const quote = await publicClient.readContract({
    address: config.LENS,
    abi: lensAbi,
    functionName: "getAmountOut",
    args: [tokenAddress as `0x${string}`, amountIn, true],
  })

  const [, amountOut] = quote as [string, bigint]
  const amountOutMin = (amountOut * 99n) / 100n
  const deadline = BigInt(Math.floor(Date.now() / 1000) + 300)

  const callData = encodeFunctionData({
    abi: routerAbi,
    functionName: "buy",
    args: [
      {
        amountOutMin,
        token: tokenAddress as `0x${string}`,
        to: account.address,
        deadline,
      },
    ],
  })

  const gasEstimate = await publicClient.estimateGas({
    account: account.address,
    to: routerAddress as `0x${string}`,
    data: callData,
    value: amountIn,
  })

  return gasEstimate
}

const gas = await estimateBuyGas("0x...", "0.1", "0x...")
console.log(`Estimated gas: ${gas.toString()}`)
```

### Estimate Sell Gas

```typescript
async function estimateSellGas(tokenAddress: string, tokenAmount: bigint, routerAddress: string) {
  const quote = await publicClient.readContract({
    address: config.LENS,
    abi: lensAbi,
    functionName: "getAmountOut",
    args: [tokenAddress as `0x${string}`, tokenAmount, false],
  })

  const [, amountOut] = quote as [string, bigint]
  const amountOutMin = (amountOut * 99n) / 100n
  const deadline = BigInt(Math.floor(Date.now() / 1000) + 300)

  const callData = encodeFunctionData({
    abi: routerAbi,
    functionName: "sell",
    args: [
      {
        amountIn: tokenAmount,
        amountOutMin,
        token: tokenAddress as `0x${string}`,
        to: account.address,
        deadline,
      },
    ],
  })

  const gasEstimate = await publicClient.estimateGas({
    account: account.address,
    to: routerAddress as `0x${string}`,
    data: callData,
    value: 0n, // No native token sent for sell
  })

  return gasEstimate
}
```

## 6. Slippage Calculation

Standard formulas for slippage protection.

```typescript
function calculateSlippage(amountOut: bigint, slippageBps: bigint): bigint {
  // For buy: return the minimum tokens acceptable
  // For sell: return the minimum MON acceptable
  // slippageBps is in basis points (e.g., 50 for 0.5%, 100 for 1%)
  return (amountOut * (10000n - slippageBps)) / 10000n
}

// Examples
const amountOut = parseEther("100") // 100 tokens from quote

// 0.5% slippage (50 bps)
const min_0_5 = calculateSlippage(amountOut, 50n) // Tight, for stable pairs
console.log(`With 0.5% slippage: ${formatEther(min_0_5)}`)

// 1% slippage (100 bps)
const min_1 = calculateSlippage(amountOut, 100n) // Standard default
console.log(`With 1% slippage: ${formatEther(min_1)}`)

// 2% slippage (200 bps)
const min_2 = calculateSlippage(amountOut, 200n) // For volatile pairs
console.log(`With 2% slippage: ${formatEther(min_2)}`)

// 5% slippage (500 bps)
const min_5 = calculateSlippage(amountOut, 500n) // High slippage tolerance
console.log(`With 5% slippage: ${formatEther(min_5)}`)
```

## Common Patterns

### High-Volume Buy with Gas Control

```typescript
async function buyWithGasControl(
  tokenAddress: string,
  monAmount: string,
  gasLimit: bigint,
  gasPrice: bigint,
) {
  const quote = await publicClient.readContract({
    address: config.LENS,
    abi: lensAbi,
    functionName: "getAmountOut",
    args: [tokenAddress as `0x${string}`, parseEther(monAmount), true],
  })

  const [router, amountOut] = quote as [`0x${string}`, bigint]
  const amountOutMin = (amountOut * 99n) / 100n
  const deadline = BigInt(Math.floor(Date.now() / 1000) + 300)

  const callData = encodeFunctionData({
    abi: routerAbi,
    functionName: "buy",
    args: [
      {
        amountOutMin,
        token: tokenAddress as `0x${string}`,
        to: account.address,
        deadline,
      },
    ],
  })

  return await walletClient.sendTransaction({
    account,
    to: router,
    data: callData,
    value: parseEther(monAmount),
    gas: gasLimit, // Custom gas limit
    gasPrice, // Custom gas price
    chain,
  })
}
```

### Batch Sell Multiple Tokens

```typescript
async function batchSell(tokenAddresses: string[]) {
  const results = []

  for (const tokenAddress of tokenAddresses) {
    try {
      console.log(`Selling ${tokenAddress}...`)
      const hash = await sellTokens(tokenAddress)
      results.push({ token: tokenAddress, hash, status: "success" })
    } catch (error) {
      results.push({ token: tokenAddress, error: String(error), status: "failed" })
    }

    // Add delay between transactions to avoid mempool issues
    await new Promise((resolve) => setTimeout(resolve, 2000))
  }

  return results
}
```

### Flash Quotes (No Execution)

```typescript
async function getFlashQuote(
  tokenAddress: string,
  monAmount: string,
): Promise<{ router: string; amountOut: string; slippageMin: string }> {
  const quote = await publicClient.readContract({
    address: config.LENS,
    abi: lensAbi,
    functionName: "getAmountOut",
    args: [tokenAddress as `0x${string}`, parseEther(monAmount), true],
  })

  const [router, amountOut] = quote as [string, bigint]
  const slippageMin = formatEther((amountOut * 99n) / 100n)

  return {
    router,
    amountOut: formatEther(amountOut),
    slippageMin,
  }
}

const flash = await getFlashQuote("0x...", "1.0")
console.log(`1 MON -> ${flash.amountOut} tokens (min ${flash.slippageMin})`)
```

## Error Handling Checklist

```typescript
// Deadline errors
if (error.message.includes("DeadlineExpired")) {
  // Extend deadline or retry with fresh timestamp
}

// Slippage errors
if (error.message.includes("InsufficientAmountOut")) {
  // Reduce amount or increase slippage tolerance
}

// Balance errors
if (error.message.includes("InsufficientMon") || error.message.includes("InsufficientInput")) {
  // Check balance before transaction
}

// Approval errors (sell only)
if (error.message.includes("InvalidAllowance") || error.message.includes("InsufficientInput")) {
  // Ensure approve was called and confirmed
}

// Network/RPC errors
if (error.message.includes("network") || error.code === "NETWORK_ERROR") {
  // Switch RPC endpoint or retry with exponential backoff
}
```

## Type Definitions

```typescript
interface BuyParams {
  token: `0x${string}`
  amountIn: bigint // Native MON amount
  amountOutMin: bigint // Slippage protection
  to: `0x${string}` // Recipient address
  deadline: bigint // Unix timestamp (seconds)
}

interface SellParams {
  token: `0x${string}`
  amountIn: bigint // Token amount to sell
  amountOutMin: bigint // Minimum MON to receive
  to: `0x${string}` // Recipient address
  deadline: bigint // Unix timestamp (seconds)
}

interface SellPermitParams extends SellParams {
  amountAllowance: bigint // Must equal amountIn
  v: 27 | 28
  r: `0x${string}`
  s: `0x${string}`
}

interface QuoteResult {
  router: `0x${string}`
  amountOut: bigint
}

interface PermitSignature {
  v: 27 | 28
  r: `0x${string}`
  s: `0x${string}`
  nonce: bigint
}
```

## Testing Checklist

- [ ] Buy with 0.1 MON on testnet
- [ ] Sell all purchased tokens back to MON
- [ ] Verify final MON balance (should be ~0.099 MON after slippage)
- [ ] Test sell with permit signature (no approve needed)
- [ ] Verify signature parsing (v must be 27 or 28)
- [ ] Test on mainnet with real values
- [ ] Test high slippage scenarios
- [ ] Test expired deadline (should fail)
- [ ] Estimate gas before sending transactions
- [ ] Test with different token decimals

## Quick Reference

| Operation           | Function                                                     | Input                           | Returns               |
| ------------------- | ------------------------------------------------------------ | ------------------------------- | --------------------- |
| Get Buy Quote       | `getAmountOut`                                               | token, monAmount, true          | (router, tokenAmount) |
| Get Sell Quote      | `getAmountOut`                                               | token, tokenAmount, false       | (router, monAmount)   |
| Execute Buy         | `buy` + `sendTransaction`                                    | BuyParams, router               | txHash                |
| Execute Sell        | `approve` + `sell` + `sendTransaction`                       | token, SellParams, router       | txHash                |
| Execute Sell Permit | `generatePermitSignature` + `sellPermit` + `sendTransaction` | token, SellPermitParams, router | txHash                |
| Estimate Gas        | `estimateGas`                                                | callData, value                 | bigint (gas units)    |
| Calculate Slippage  | `calculateSlippage`                                          | amount, bps                     | minAmount             |

### WALLET.md

# Wallet Skill - Private Key & Address Generation

A guide to wallet generation and management using viem.

## Prerequisites

```bash
npm install viem
```

---

## 1. Generate New Wallet

Generate a new random private key and address.

```typescript
import { generatePrivateKey, privateKeyToAccount } from "viem/accounts"

// Generate random private key
const privateKey = generatePrivateKey()
// => '0x...' (64 hex characters)

// Derive account from private key
const account = privateKeyToAccount(privateKey)

console.log("Private Key:", privateKey)
console.log("Address:", account.address)
```

---

## 2. Import Existing Private Key

Restore an account from an existing private key.

```typescript
import { privateKeyToAccount } from "viem/accounts"

const privateKey = "0x..." // Your private key (0x + 64 hex)
const account = privateKeyToAccount(privateKey)

console.log("Address:", account.address)
```

---

## 3. Complete Example

```typescript
import { generatePrivateKey, privateKeyToAccount } from "viem/accounts"
import { createWalletClient, http } from "viem"
import { monadTestnet } from "viem/chains"

// Generate new wallet
const privateKey = generatePrivateKey()
const account = privateKeyToAccount(privateKey)

console.log("=== New Wallet Generated ===")
console.log("Private Key:", privateKey)
console.log("Address:", account.address)

// Create wallet client for signing transactions
const walletClient = createWalletClient({
  account,
  chain: monadTestnet,
  transport: http("https://monad-testnet.drpc.org"),
})

console.log("Wallet client ready for chain:", walletClient.chain.name)
```

---

## 4. Type Reference

```typescript
import type { PrivateKeyAccount, Address, Hex } from 'viem'

// Private key type
type PrivateKey = `0x${string}` // 0x + 64 hex characters

// Account from private key
const account: PrivateKeyAccount = privateKeyToAccount(privateKey)

// Account properties
account.address    // Address (0x + 40 hex)
account.publicKey  // Hex
account.source     // 'privateKey'
account.type       // 'local'

// Signing methods
account.signMessage({ message: 'Hello' })
account.signTransaction({ ... })
account.signTypedData({ ... })
```

---

## Security Notes

- **NEVER** hardcode private keys in your code.
- Use environment variables or a secret manager.
- Do not print private keys to logs, except in a development environment.

```typescript
// Good: Use environment variable
const privateKey = process.env.PRIVATE_KEY as `0x${string}`

// Bad: Hardcoded
const privateKey = "0xabc123..." // Never do this in production!
```

---

## See Also

- **AGENT-API.md** - REST API for trading data
- **CREATE.md** - Token creation
- **TRADING.md** - On-chain trading


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "portdeveloper",
  "slug": "nadfun",
  "displayName": "nadfun",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770038336391,
    "commit": "https://github.com/clawdbot/skills/commit/8cf53c4ed40588a2d176494f79a0364a215c854e"
  },
  "history": []
}
```

