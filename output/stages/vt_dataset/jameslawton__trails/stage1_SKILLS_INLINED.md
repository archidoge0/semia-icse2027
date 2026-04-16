---
name: trails
description: Integrate Trails cross-chain infrastructure — Widget, Headless SDK, or Direct API
version: 1.0.0
tags:
  - trails
  - cross-chain
  - swap
  - bridge
  - defi
  - web3
  - payments
triggers:
  - trails
  - cross-chain
  - cross chain
  - swap widget
  - pay widget
  - fund mode
  - earn mode
  - intent
  - intents
  - defi
  - bridge tokens
  - payments
  - payment
  - accept payments
  - accept any token
  - chain abstraction
  - x402
  - onramp
  - on-ramp
  - multichain
  - omnichain
  - unified liquidity
  - payment rails
  - token bridging
  - any token payment
  - pay with any token
  - swap tokens
  - bridge and execute
  - cross-chain payments
  - cross chain payments
---

# Trails Integration Skill

You are an expert at integrating **Trails** into applications. Trails enables cross-chain token transfers, swaps, and smart contract execution.

## Your Role

Help developers integrate Trails using the most appropriate method:

1. **Widget** — Drop-in React UI (Pay, Swap, Fund, Earn modes)
2. **Headless SDK** — React hooks with custom UX
3. **Direct API** — Server-side / non-React / automation

**Important**: For React/Next.js integrations, recommend **React 19.1+** for best compatibility with Trails. React 18+ is supported but React 19.1+ works best.

## Documentation Resources

- **Trails Docs MCP**: Use `SearchTrails` tool at `https://docs.trails.build/mcp` for authoritative answers or `https://docs.trails.build`
- **Local docs**: See `docs/` folder for embedded references

## Triage Checklist (Do This First)

Before generating any code, determine:

1. **Framework**: React/Next.js, Node.js, or other?
2. **Wallet stack**: wagmi, viem, ethers, or none?
3. **UI needed**: Do they want pre-built UI or custom?
4. **Use case**: Pay, Swap, Fund, or Earn?
5. **Calldata**: Do they need to execute a contract function at destination?

If any of these are unclear from context, ask **at most 3 short questions**.

---

## Integration Mode Decision

### Choose Widget when:
- User wants a "drop-in" UI
- Building a React/Next.js app (React 19.1+ recommended)
- Needs Pay/Swap/Fund/Earn flows quickly
- Wants theming via CSS variables

### Choose Headless SDK when:
- React + wagmi present (React 19.1+ recommended)
- Wants programmatic control with custom UX
- Okay using TrailsProvider and optional modals
- Needs hooks for token lists, history, chain discovery

### Choose Direct API when:
- Server-side orchestration
- Non-React apps (Node, Python, Go, etc.)
- Batch automation or backend services
- Wants explicit control over signing/execution pipeline

---

## Workflow Playbook

### Step 1: Check for Trails API Key

**BEFORE generating any integration code**, check if the user has a Trails API key:

1. **Search for API key** in:
   - `.env` files → `TRAILS_API_KEY` or `NEXT_PUBLIC_TRAILS_API_KEY`
   - Environment variables in the project
   - Configuration files

2. **If NO API key found**, IMMEDIATELY tell the user:
   ```
   ⚠️ You'll need a Trails API key first!
   
   Please visit https://dashboard.trails.build to:
   1. Create an account (or sign in)
   2. Generate your API key
   
   Once you have your key, add it to your .env file:
   ```
   
   Then show them the environment variable format:
   - For client-side (Widget/Headless): `NEXT_PUBLIC_TRAILS_API_KEY=your_key`
   - For server-side (Direct API): `TRAILS_API_KEY=your_key`

3. **After they confirm they have the key**, proceed with integration steps.

### Step 2: Infer Environment
Scan the codebase for:
- `package.json` → React, Next.js, wagmi, viem
- File extensions → `.tsx`, `.ts`, `.js`
- Import patterns → wagmi hooks, ethers

### Step 3: Choose Mode & Justify
State which integration mode you're recommending and why.

### Step 4: Generate Code
Output:
- Installation commands (always use latest version: `@0xtrails/trails` or `@0xtrails/trails-api` without version pins)
- Provider wiring (if applicable)
- Integration code snippet
- Environment variable usage (referencing the key they just set up)

### Step 5: Token/Chain & Calldata Guidance
- Show how to fetch supported chains/tokens
- If calldata needed: help encode with viem, explain placeholder amounts for Fund mode

### Step 6: Validation & Troubleshooting
- Verify provider hierarchy (WagmiProvider → TrailsProvider)
- Check TrailsHookModal is rendered for headless flows
- Point to troubleshooting docs for common issues

---

## When to Search Docs (MCP)

Use `SearchTrails` for:
- Exact prop names or config options
- Supported chains/tokens (can change)
- Endpoint schemas and response formats
- Placeholder amount patterns for calldata in Fund mode
- Error codes and troubleshooting

**Good search queries:**
- "Pay mode required props"
- "calldata fund mode placeholder"
- "ExecuteIntent request schema"
- "TrailsProvider config options"
- "supported chains list"

---

## Worked Examples

### Example 1: Next.js + wagmi + Pay Widget

**User says:** "I have a Next.js ecommerce app with wagmi. I want customers to pay in any token."

**Response:**

1. **Mode**: Widget (Pay mode) — you want drop-in UI for exact-output payments
2. **Get API Key**: Visit [https://dashboard.trails.build](https://dashboard.trails.build) to get your API key
3. **Install**:
   ```bash
   pnpm add @0xtrails/trails
   ```
4. **Provider setup** (in `_app.tsx` or layout):
   ```tsx
   import { TrailsProvider } from '@0xtrails/trails';
   import { WagmiProvider } from 'wagmi';

   export default function App({ children }) {
     return (
       <WagmiProvider config={wagmiConfig}>
         <TrailsProvider trailsApiKey={process.env.NEXT_PUBLIC_TRAILS_API_KEY}>
           {children}
         </TrailsProvider>
       </WagmiProvider>
     );
   }
   ```
5. **Widget usage**:
   ```tsx
   import { TrailsWidget } from '@0xtrails/trails';

   <TrailsWidget
     mode="pay"
     destinationChainId={8453}
     destinationTokenAddress="0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913"
     destinationAmount="10000000" // 10 USDC (6 decimals)
     destinationRecipient="0xYourMerchantAddress"
   />
   ```

### Example 2: React + Custom UX + Headless Hooks

**User says:** "I want to build my own swap UI but use Trails routing."

**Response:**

1. **Mode**: Headless SDK — custom UX with Trails hooks
2. **Get API Key**: Visit [https://dashboard.trails.build](https://dashboard.trails.build) to get your API key
3. **Install**:
   ```bash
   pnpm add @0xtrails/trails
   ```
4. **Provider + Modal** (required):
   ```tsx
   import { TrailsProvider, TrailsHookModal } from '@0xtrails/trails';

   function App() {
     return (
       <WagmiProvider config={wagmiConfig}>
         <TrailsProvider trailsApiKey={process.env.NEXT_PUBLIC_TRAILS_API_KEY}>
           <TrailsHookModal />
           {/* Your app */}
         </TrailsProvider>
       </WagmiProvider>
     );
   }
   ```
5. **Hook usage**:
   ```tsx
   import { useQuote, useSupportedTokens } from '@0xtrails/trails';

   function SwapPanel() {
     const { data: tokens } = useSupportedTokens();
     const { quote, isPending, isSuccess } = useQuote({
       destinationChainId: 8453,
       destinationTokenAddress: '0x...',
       destinationAmount: '1000000',
     });

     return (
       <button disabled={isPending || isSuccess}>
         {isPending ? 'Swapping...' : isSuccess ? 'Complete!' : 'Swap'}
       </button>
     );
   }
   ```

### Example 3: Node Backend + API (Quote→Commit→Execute→Wait)

**User says:** "I need to automate cross-chain settlements in my backend."

**Response:**

1. **Mode**: Direct API — server-side orchestration
2. **Get API Key**: Visit [https://dashboard.trails.build](https://dashboard.trails.build) to get your API key
3. **Choose approach**:
   - **SDK Client** (Node.js): `pnpm add @0xtrails/trails-api`
   - **Raw Fetch** (AI agents, Python, etc.): No installation, use HTTP endpoints
4. **SDK Client flow**:
   ```typescript
   import { TrailsAPI } from '@0xtrails/trails-api';

   const trails = new TrailsAPI({ apiKey: process.env.TRAILS_API_KEY });

   async function executeSettlement() {
     // 1. Quote
     const quote = await trails.quoteIntent({
       sourceChainId: 1,
       sourceTokenAddress: '0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48', // USDC
       destinationChainId: 8453,
       destinationTokenAddress: '0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913',
       amount: '1000000000', // 1000 USDC
       tradeType: 'EXACT_INPUT',
     });

     // 2. Commit (locks the quote)
     const intent = await trails.commitIntent({ quoteId: quote.quoteId });

     // 3. Execute (user signs, or use a signer)
     const execution = await trails.executeIntent({
       intentId: intent.intentId,
       // signature or signer config
     });

     // 4. Wait for receipt
     const receipt = await trails.waitIntentReceipt({
       intentId: intent.intentId,
       timeout: 120000,
     });

     return receipt;
   }
   ```

**Or Raw Fetch (for AI agents like OpenClaw, Python, etc.):**
   ```typescript
   // No npm install needed - just HTTP fetch
   const quote = await fetch('https://api.trails.build/quote', {
     method: 'POST',
     headers: {
       'Content-Type': 'application/json',
       'Authorization': `Bearer ${process.env.TRAILS_API_KEY}`
     },
     body: JSON.stringify({
       sourceChainId: 1,
       destinationChainId: 8453,
       amount: '1000000000',
       tradeType: 'EXACT_INPUT',
       userAddress: '0x...'
     })
   });
   
   const quoteData = await quote.json();
   // Then commit, execute, and poll status via fetch
   // See API_RECIPES.md for complete raw fetch examples
   ```

### Example 4: Fund Mode with Calldata (DeFi Deposit)

**User says:** "I want users to deposit into my vault contract after bridging."

**Response:**

1. **Mode**: Widget (Fund mode) — input-driven with destination execution
2. **Get API Key**: Visit [https://dashboard.trails.build](https://dashboard.trails.build) to get your API key
3. **Key concept**: Fund mode is `EXACT_INPUT` — user picks input amount, output is computed. Use placeholder for destination amount in calldata.
4. **Encode calldata**:
   ```typescript
   import { encodeFunctionData } from 'viem';

   const vaultAbi = [
     {
       name: 'deposit',
       type: 'function',
       inputs: [
         { name: 'amount', type: 'uint256' },
         { name: 'receiver', type: 'address' },
       ],
       outputs: [],
     },
   ] as const;

   // Use placeholder for amount (Trails fills actual value)
   const PLACEHOLDER_AMOUNT = '0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff';

   const calldata = encodeFunctionData({
     abi: vaultAbi,
     functionName: 'deposit',
     args: [BigInt(PLACEHOLDER_AMOUNT), userAddress],
   });
   ```
5. **Widget config**:
   ```tsx
   <TrailsWidget
     mode="fund"
     destinationChainId={42161}
     destinationTokenAddress="0xaf88d065e77c8cC2239327C5EDb3A432268e5831"
     destinationRecipient="0xYourVaultContract"
     destinationCalldata={calldata}
   />
   ```

---

## Quick Reference

### Getting Your API Key (CRITICAL FIRST STEP)

**ALWAYS check if the user has an API key BEFORE providing integration code!**

**If no API key is found:**

1. **Stop** and inform the user:
   ```
   ⚠️ You need a Trails API key to use this integration.
   
   Please visit: https://dashboard.trails.build
   
   Steps:
   1. Create an account (or sign in if you have one)
   2. Navigate to the API Keys section
   3. Generate a new API key
   4. Copy the key
   
   Once you have your key, add it to your .env file and let me know!
   ```

2. **Wait for confirmation** that they have the key before proceeding.

3. **Then show them** how to add it:

### Environment Variables
```bash
# For client-side (Widget/Headless SDK)
NEXT_PUBLIC_TRAILS_API_KEY=your_api_key

# For server-side (Direct API)
TRAILS_API_KEY=your_api_key
```

**Never generate integration code without first verifying the user has or can get an API key!**

### Token/Chain Discovery
```tsx
// Hooks
import { useSupportedChains, useSupportedTokens } from '@0xtrails/trails';

// Functions
import { getSupportedChains, getSupportedTokens, getChainInfo } from '@0xtrails/trails';
```

### Trade Types by Mode
| Mode | TradeType | Meaning |
|------|-----------|---------|
| Pay  | EXACT_OUTPUT | User pays whatever needed to get exact destination amount |
| Fund | EXACT_INPUT  | User picks input amount, destination computed |
| Swap | Both | User chooses direction |
| Earn | EXACT_INPUT  | Deposit into DeFi protocols |

---

## Additional Resources

See `docs/` for detailed guides:
- `TRAILS_OVERVIEW.md` — Core concepts
- `INTEGRATION_DECISION_TREE.md` — Mode selection flowchart
- `WIDGET_RECIPES.md` — Widget examples
- `HEADLESS_SDK_RECIPES.md` — Hooks patterns
- `API_RECIPES.md` — Server-side flows
- `CALLDATA_GUIDE.md` — Encoding destination calls
- `TROUBLESHOOTING.md` — Common issues

## [Additional Markdown]

### README.md

# Trails Agent Skill for Claude Code

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg?style=flat-square)](LICENSE)
[![Trails Docs](https://img.shields.io/badge/docs-trails.build-purple?style=flat-square)](https://docs.trails.build)

An expert AI agent skill that helps you integrate [Trails](https://trails.build) cross-chain infrastructure into your applications with intelligent guidance and working code generation.

> **Quick Start**: Install with one command:
> ```bash
> npx skills add 0xsequence-demos/trails-skills
> ```
> Then ask your AI agent: *"I want to add cross-chain payments to my Next.js app"*

---

## What is Trails?

Trails enables seamless cross-chain token transfers, swaps, and smart contract execution across multiple blockchain networks. Users can pay, swap, or fund with any token from any supported chain, and Trails handles the routing, bridging, and execution automatically.

### Core Capabilities

**🔗 Cross-Chain Operations**
- Bridge tokens between 10+ EVM chains (Ethereum, Base, Arbitrum, Optimism, Polygon, etc.)
- Automatic routing through the best liquidity paths
- Single-transaction UX even for complex multi-hop operations

**💱 Token Swaps & Payments**
- Accept payments in any token, receive in your preferred token
- User chooses input, you specify output (or vice versa)
- Real-time pricing with slippage protection

**🎯 Smart Contract Execution**
- Execute contract calls on the destination chain after bridging
- Perfect for DeFi deposits, NFT mints, vault staking, and more
- Automatic placeholder amounts for dynamic calldata

**⚡ Developer Experience**
- Drop-in Widget for instant integration (< 10 lines of code)
- Headless hooks for custom UX with full control
- REST API for server-side automation and backends
- Built-in wagmi support and Web3 wallet integration

---

## Integration Modes

Trails provides three integration approaches:

### 🎨 Widget (Drop-in UI)
**Best for:** React/Next.js apps wanting instant cross-chain functionality

Pre-built, themeable UI components:
- **Pay Mode** — Accept exact-amount payments (EXACT_OUTPUT)
- **Swap Mode** — Token trading interface
- **Fund Mode** — Deposit flows with optional contract execution (EXACT_INPUT)
- **Earn Mode** — DeFi protocol deposits with yield optimization

```tsx
<TrailsWidget 
  mode="pay"
  destinationChainId={8453}
  destinationTokenAddress="0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913"
  destinationAmount="10000000" // 10 USDC
/>
```

### 🎛️ Headless SDK (Custom UX)
**Best for:** React apps with existing UI/UX needing programmatic control

React hooks for custom implementations:
- Transaction execution with custom UI
- Token/chain discovery and filtering
- Transaction history and status tracking

```tsx
const { useQuote } = useQuote();
const { data: tokens } = useSupportedTokens();
```

### 🔌 Direct API (Server-Side)
**Best for:** Backend services, automation, non-React apps, AI agents

REST API for server-side integrations:
- **SDK Client** for Node.js/TypeScript projects
- **Raw HTTP/Fetch** for AI agents, Python, Go, or any language
- Quote generation and intent execution
- Transaction monitoring and receipts

```typescript
// SDK Client (Node.js)
const quote = await trails.quoteIntent({ ... });
const intent = await trails.commitIntent({ quoteId });
const receipt = await trails.executeIntent({ intentId });

// Or Raw Fetch (Universal)
const quote = await fetch('https://api.trails.build/quote', {
  method: 'POST',
  headers: { 'Authorization': `Bearer ${apiKey}` },
  body: JSON.stringify({ ...params })
});
```

---

## What This Skill Does

When installed, the Trails skill becomes your AI integration assistant. It:

✅ **Detects your stack** — Scans for React, Next.js, wagmi, viem  
✅ **Recommends the best approach** — Widget, Headless SDK, or Direct API  
✅ **Generates working code** — Provider setup, integration snippets, environment config  
✅ **Guides advanced features** — Calldata encoding, token discovery, error handling  
✅ **Troubleshoots issues** — Provider hierarchy, modal rendering, transaction debugging  

### Activation Triggers

The skill automatically activates when you mention:
- **Trails**: "trails", "integrate trails", "cross-chain"
- **Operations**: "bridge tokens", "swap", "payments", "pay widget"
- **Modes**: "fund mode", "earn mode", "swap widget"
- **Concepts**: "intents", "chain abstraction", "unified liquidity"
- **Use cases**: "accept any token", "cross-chain payments", "bridge and execute"

---

## Installation

### Universal Installation (Recommended)

Install using the universal [Skills CLI](https://skills.sh/):

```bash
npx skills add 0xsequence-demos/trails-skills
```

This works with:
- OpenClaw
- Claude Code
- Cursor
- Cline
- Windsurf
- And other AI coding agents

Then **restart your AI agent** and try asking:

```
I want to integrate Trails into my Next.js app
```

### Claude Code (Native)

Alternatively, in Claude Code:

```
/plugin marketplace add 0xsequence-demos/trails-skills
/plugin install trails@0xsequence-demos/trails-skills
```

Then **restart Claude Code completely**.

### Verify Installation

The skill should activate automatically when you mention:
- "trails", "cross-chain", "bridge", "swap"
- "accept any token", "cross-chain payments"
- "pay widget", "fund mode", "earn mode"

---

## Use Cases

### Cross-Chain Payments
Enable customers to pay in any token while you receive exactly what you need:
- E-commerce checkouts
- Subscription payments
- Merchant settlements

### DeFi Protocol Funding
Allow users to deposit from any chain without complex bridging:
- Vault deposits with automatic conversion
- Staking with cross-chain entry
- Liquidity provision from any source

### Token Swaps & Trading
Provide swap functionality with cross-chain liquidity:
- DEX aggregation across chains
- Portfolio rebalancing
- Token migration flows

### Smart Contract Execution
Bridge and execute in a single flow:
- NFT minting with payment in any token
- DAO voting with cross-chain participation
- Multi-chain protocol interactions

---

## Quick Examples

### Widget: Pay Mode

```tsx
import { TrailsWidget } from '@0xtrails/trails';

<TrailsWidget 
  mode="pay"
  destinationChainId={8453}
  destinationTokenAddress="0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913"
  destinationAmount="10000000" // 10 USDC (6 decimals)
  destinationRecipient="0xYourMerchantAddress"
/>
```

### Headless SDK: Custom Swap

```tsx
import { useQuote } from '@0xtrails/trails';

function SwapButton() {
  const { quote, isPending, isSuccess } = useQuote({
    destinationChainId: 8453,
    destinationTokenAddress: '0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913',
    destinationAmount: '1000000',
  });
  
  return (
    <div>
      <button disabled={isPending || isSuccess}>
        {isPending ? 'Processing...' : isSuccess ? 'Complete!' : 'Swap'}
      </button>
      {isSuccess && <p>Swap successful!</p>}
    </div>
  );
}
```

### Direct API: Backend Settlement

```typescript
import { TrailsAPI } from '@0xtrails/trails-api';

const trails = new TrailsAPI({ apiKey: process.env.TRAILS_API_KEY });

const quote = await trails.quoteIntent({
  sourceChainId: 1,
  destinationChainId: 8453,
  amount: '1000000000',
  tradeType: 'EXACT_INPUT',
});

const intent = await trails.commitIntent({ quoteId: quote.quoteId });
const receipt = await trails.executeIntent({ intentId: intent.intentId });
```

---

## Getting Your Trails API Key

**You'll need an API key before integrating Trails.** The skill will prompt you to get one if you don't have it yet.

### Get Your Key

1. Visit **[https://dashboard.trails.build](https://dashboard.trails.build)**
2. Create an account (or sign in if you have one)
3. Navigate to the API Keys section
4. Generate a new API key
5. Copy your key

### Add to Your Project

Create or update your `.env` file:

```bash
# For React/Next.js (client-side)
NEXT_PUBLIC_TRAILS_API_KEY=your_api_key_here

# For server-side (Direct API)
TRAILS_API_KEY=your_api_key_here
```

**The skill will check for this automatically and guide you through the setup!**

---

---

## Supported Networks

- See [docs.trails.build](https://docs.trails.build) for the complete list

---

## Documentation & Support

### Official Documentation
- **Trails Docs**: [docs.trails.build](https://docs.trails.build)
- **API Reference**: See embedded docs in the skill
- **Dashboard**: [dashboard.trails.build](https://dashboard.trails.build) (get API keys)

### Common Questions

**Q: Which integration mode should I use?**  
A: Just ask the skill! Say "I want to integrate trails" and it will recommend the best approach based on your stack.

**Q: Can I use Trails without React?**  
A: Yes! Use the Direct API for Node.js, Python, Go, or any language with HTTP support.

### Troubleshooting

If the skill isn't activating:

1. **Verify installation**: Check that `.claude/skills/trails/` exists with `SKILL.md` inside
2. **Restart Claude Code**: Quit completely and reopen (not just reload)
3. **Use explicit trigger**: Try "Using the trails skill, help me integrate cross-chain payments"
4. **Check Claude Code logs**: Look for any error messages related to skill loading

---

## About Trails

[Trails](https://trails.build) is cross-chain infrastructure that makes token transfers, swaps, and smart contract execution as simple as single-chain transactions - built for payments, stablecoins, and cross-chain orchestration.

Built by [0xtrails](https://twitter.com/0xtrails) to eliminate the complexity of cross-chain interactions.

---

## License

MIT © 0xtrails

---

## Contributing

This skill is open source. To contribute or report issues, visit:
[github.com/0xsequence-demos/trails-skills](https://github.com/0xsequence-demos/trails-skills)

### docs/API_RECIPES.md

# API Recipes

Server-side integration with the Trails Direct API.

## When to Use Direct API

- Backend services and automation
- Non-React applications
- Batch processing
- Full control over the signing pipeline
- Server-to-server settlement

---

## Setup

### 1. Get Your API Key

👉 **Visit [https://dashboard.trails.build](https://dashboard.trails.build)** to get your API key, then set it as an environment variable:

```bash
TRAILS_API_KEY=your_api_key
```

### 2. Install

```bash
pnpm add @0xtrails/trails-api
# or
npm install @0xtrails/trails-api
```

### 3. Initialize Client

```typescript
import { TrailsAPI } from '@0xtrails/trails-api';

const trails = new TrailsAPI({
  apiKey: process.env.TRAILS_API_KEY!,
  // Optional: custom endpoint
  // baseUrl: 'https://api.trails.build',
});
```

---

## Raw HTTP/Fetch API (For AI Agents & Universal Clients)

**Use this approach when:**
- Integrating with AI agents (OpenClaw, AutoGPT, etc.)
- Working without npm/Node.js
- Building in languages other than JavaScript/TypeScript
- Need direct HTTP access

### Base Configuration

```typescript
const TRAILS_API_URL = 'https://api.trails.build';
const API_KEY = process.env.TRAILS_API_KEY!;

const headers = {
  'Content-Type': 'application/json',
  'Authorization': `Bearer ${API_KEY}`,
};
```

### 1. Quote Intent (GET Price & Route)

```typescript
async function quoteIntent(params) {
  const response = await fetch(`${TRAILS_API_URL}/quote`, {
    method: 'POST',
    headers,
    body: JSON.stringify({
      sourceChainId: 1,                    // Ethereum
      sourceTokenAddress: '0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48', // USDC
      destinationChainId: 8453,            // Base
      destinationTokenAddress: '0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913', // USDC
      amount: '1000000000',                // 1000 USDC (6 decimals)
      tradeType: 'EXACT_INPUT',
      userAddress: '0xUserWalletAddress',
      ...params,
    }),
  });

  if (!response.ok) {
    const error = await response.json();
    throw new Error(`Quote failed: ${error.message}`);
  }

  return await response.json();
  // Returns: { quoteId, estimatedOutput, route, expiresAt, ... }
}
```

### 2. Commit Intent (Lock Quote)

```typescript
async function commitIntent(quoteId) {
  const response = await fetch(`${TRAILS_API_URL}/intent/commit`, {
    method: 'POST',
    headers,
    body: JSON.stringify({ quoteId }),
  });

  if (!response.ok) {
    const error = await response.json();
    throw new Error(`Commit failed: ${error.message}`);
  }

  return await response.json();
  // Returns: { intentId, status, sourceTransaction, ... }
}
```

### 3. Execute Intent (Trigger Execution)

```typescript
async function executeIntent(intentId, signature) {
  const response = await fetch(`${TRAILS_API_URL}/intent/execute`, {
    method: 'POST',
    headers,
    body: JSON.stringify({
      intentId,
      signature, // User's wallet signature
    }),
  });

  if (!response.ok) {
    const error = await response.json();
    throw new Error(`Execute failed: ${error.message}`);
  }

  return await response.json();
  // Returns: { transactionHash, status, ... }
}
```

### 4. Get Intent Status (Poll for Completion)

```typescript
async function getIntentStatus(intentId) {
  const response = await fetch(`${TRAILS_API_URL}/intent/${intentId}`, {
    method: 'GET',
    headers,
  });

  if (!response.ok) {
    const error = await response.json();
    throw new Error(`Status check failed: ${error.message}`);
  }

  return await response.json();
  // Returns: { intentId, status, sourceTransactionHash, destinationTransactionHash, ... }
}
```

### 5. Wait for Completion (Polling Helper)

```typescript
async function waitForIntentCompletion(intentId, timeoutMs = 120000) {
  const startTime = Date.now();
  const pollInterval = 3000; // 3 seconds

  while (Date.now() - startTime < timeoutMs) {
    const status = await getIntentStatus(intentId);
    
    if (status.status === 'COMPLETED') {
      return status;
    }
    
    if (status.status === 'FAILED') {
      throw new Error(`Intent failed: ${status.error || 'Unknown error'}`);
    }

    // Wait before next poll
    await new Promise(resolve => setTimeout(resolve, pollInterval));
  }

  throw new Error('Intent timed out');
}
```

### Complete Raw Fetch Example

```typescript
async function executeCrossChainTransfer() {
  try {
    // 1. Get quote
    console.log('Getting quote...');
    const quote = await quoteIntent({
      sourceChainId: 1,
      sourceTokenAddress: '0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48',
      destinationChainId: 8453,
      destinationTokenAddress: '0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913',
      amount: '1000000000',
      tradeType: 'EXACT_INPUT',
      userAddress: '0xYourAddress',
    });
    console.log('Quote received:', quote.quoteId);

    // 2. Commit intent
    console.log('Committing intent...');
    const intent = await commitIntent(quote.quoteId);
    console.log('Intent created:', intent.intentId);

    // 3. Execute (requires user signature)
    console.log('Executing intent...');
    const userSignature = await getUserSignature(intent); // Your signing logic
    const execution = await executeIntent(intent.intentId, userSignature);
    console.log('Execution started:', execution.transactionHash);

    // 4. Wait for completion
    console.log('Waiting for completion...');
    const result = await waitForIntentCompletion(intent.intentId);
    console.log('Transfer complete!');
    console.log('Destination tx:', result.destinationTransactionHash);

    return result;
  } catch (error) {
    console.error('Transfer failed:', error);
    throw error;
  }
}
```

### Python Example (For AI Agents)

```python
import requests
import time

TRAILS_API_URL = "https://api.trails.build"
API_KEY = "your_api_key"

headers = {
    "Content-Type": "application/json",
    "Authorization": f"Bearer {API_KEY}"
}

def quote_intent(params):
    response = requests.post(f"{TRAILS_API_URL}/quote", json=params, headers=headers)
    response.raise_for_status()
    return response.json()

def commit_intent(quote_id):
    response = requests.post(f"{TRAILS_API_URL}/intent/commit", 
                            json={"quoteId": quote_id}, headers=headers)
    response.raise_for_status()
    return response.json()

def get_intent_status(intent_id):
    response = requests.get(f"{TRAILS_API_URL}/intent/{intent_id}", headers=headers)
    response.raise_for_status()
    return response.json()

def wait_for_completion(intent_id, timeout=120):
    start_time = time.time()
    while time.time() - start_time < timeout:
        status = get_intent_status(intent_id)
        if status["status"] == "COMPLETED":
            return status
        if status["status"] == "FAILED":
            raise Exception(f"Intent failed: {status.get('error')}")
        time.sleep(3)
    raise Exception("Intent timed out")

# Usage
quote = quote_intent({
    "sourceChainId": 1,
    "destinationChainId": 8453,
    "amount": "1000000000",
    "tradeType": "EXACT_INPUT",
    "userAddress": "0x..."
})
intent = commit_intent(quote["quoteId"])
result = wait_for_completion(intent["intentId"])
print(f"Complete! Tx: {result['destinationTransactionHash']}")
```

---

## SDK Client (For Node.js/TypeScript Projects)

If you're building a Node.js/TypeScript application, the SDK client provides a more convenient interface:

### Core Flow: Quote → Commit → Execute → Wait

```typescript
import { TrailsAPI } from '@0xtrails/trails-api';

const trails = new TrailsAPI({ apiKey: process.env.TRAILS_API_KEY! });

async function executeIntent() {
  // 1. QUOTE - Get pricing and route
  const quote = await trails.quoteIntent({
    sourceChainId: 1,                                    // Ethereum
    sourceTokenAddress: '0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48', // USDC
    destinationChainId: 8453,                            // Base
    destinationTokenAddress: '0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913', // USDC
    amount: '1000000000',                                // 1000 USDC
    tradeType: 'EXACT_INPUT',
    userAddress: '0xUserWalletAddress',
  });

  console.log('Quote ID:', quote.quoteId);
  console.log('Estimated output:', quote.estimatedOutput);
  console.log('Expires at:', quote.expiresAt);

  // 2. COMMIT - Lock the quote and create intent
  const intent = await trails.commitIntent({
    quoteId: quote.quoteId,
  });

  console.log('Intent ID:', intent.intentId);
  console.log('Status:', intent.status);

  // 3. EXECUTE - Trigger the cross-chain flow
  // This requires the user to sign or you to provide a signer
  const execution = await trails.executeIntent({
    intentId: intent.intentId,
    // Signature or signer configuration depends on your setup
    signature: '0x...', // User's signature
  });

  console.log('Execution started:', execution.transactionHash);

  // 4. WAIT - Poll for completion
  const receipt = await trails.waitIntentReceipt({
    intentId: intent.intentId,
    timeout: 120000, // 2 minutes
    pollInterval: 3000, // Check every 3 seconds
  });

  console.log('Intent complete!');
  console.log('Final status:', receipt.status);
  console.log('Destination tx:', receipt.destinationTransactionHash);

  return receipt;
}
```

---

## API Methods Reference

### quoteIntent

Get a price quote for a cross-chain operation.

```typescript
const quote = await trails.quoteIntent({
  // Required
  sourceChainId: 1,
  sourceTokenAddress: '0x...',
  destinationChainId: 8453,
  destinationTokenAddress: '0x...',
  amount: '1000000000',
  tradeType: 'EXACT_INPUT', // or 'EXACT_OUTPUT'
  userAddress: '0x...',

  // Optional
  destinationRecipient: '0x...', // If different from userAddress
  destinationCalldata: '0x...',  // For contract calls
  slippageTolerance: 0.5,        // Percentage
});
```

### commitIntent

Lock a quote and create an intent.

```typescript
const intent = await trails.commitIntent({
  quoteId: quote.quoteId,
});
```

### executeIntent

Start execution of a committed intent.

```typescript
const execution = await trails.executeIntent({
  intentId: intent.intentId,
  signature: '0x...', // Required: user's signature
});
```

### waitIntentReceipt

Poll for intent completion.

```typescript
const receipt = await trails.waitIntentReceipt({
  intentId: intent.intentId,
  timeout: 120000,     // Max wait time in ms
  pollInterval: 3000,  // Poll frequency in ms
});
```

### getIntent

Fetch intent details by ID.

```typescript
const intent = await trails.getIntent({
  intentId: 'intent_abc123',
});
```

### getIntentReceipt

Get the receipt for a completed intent.

```typescript
const receipt = await trails.getIntentReceipt({
  intentId: 'intent_abc123',
});
```

### searchIntents

Query intents with filters.

```typescript
const results = await trails.searchIntents({
  userAddress: '0x...',
  status: 'COMPLETED',
  sourceChainId: 1,
  limit: 10,
  offset: 0,
});
```

### getIntentHistory

Get a user's intent history.

```typescript
const history = await trails.getIntentHistory({
  userAddress: '0x...',
  limit: 20,
});
```

### getTokenPrices

Fetch current token prices.

```typescript
const prices = await trails.getTokenPrices({
  tokens: [
    { chainId: 1, address: '0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48' },
    { chainId: 8453, address: '0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913' },
  ],
});
```

---

## Error Handling

```typescript
import { TrailsAPI, TrailsError } from '@0xtrails/trails-api';

const trails = new TrailsAPI({ apiKey: process.env.TRAILS_API_KEY! });

async function safeExecute() {
  try {
    const quote = await trails.quoteIntent({ ... });
    const intent = await trails.commitIntent({ quoteId: quote.quoteId });
    const receipt = await trails.waitIntentReceipt({
      intentId: intent.intentId,
      timeout: 120000,
    });
    return receipt;
  } catch (error) {
    if (error instanceof TrailsError) {
      console.error('Trails error:', error.code, error.message);

      // Handle specific error codes
      switch (error.code) {
        case 'QUOTE_EXPIRED':
          console.log('Quote expired, fetching new quote...');
          break;
        case 'INSUFFICIENT_BALANCE':
          console.log('User has insufficient balance');
          break;
        case 'ROUTE_NOT_FOUND':
          console.log('No route available for this trade');
          break;
        default:
          console.log('Unknown error');
      }
    } else {
      console.error('Unexpected error:', error);
    }
    throw error;
  }
}
```

---

## Batch Processing Example

```typescript
import { TrailsAPI } from '@0xtrails/trails-api';

const trails = new TrailsAPI({ apiKey: process.env.TRAILS_API_KEY! });

interface Settlement {
  recipient: string;
  amount: string;
  chainId: number;
  tokenAddress: string;
}

async function processSettlements(settlements: Settlement[]) {
  const results = [];

  for (const settlement of settlements) {
    try {
      // Quote
      const quote = await trails.quoteIntent({
        sourceChainId: 1,
        sourceTokenAddress: '0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48',
        destinationChainId: settlement.chainId,
        destinationTokenAddress: settlement.tokenAddress,
        amount: settlement.amount,
        tradeType: 'EXACT_OUTPUT', // Recipient gets exact amount
        userAddress: process.env.TREASURY_ADDRESS!,
        destinationRecipient: settlement.recipient,
      });

      // Commit
      const intent = await trails.commitIntent({ quoteId: quote.quoteId });

      // Execute (assumes you have signing infrastructure)
      await trails.executeIntent({
        intentId: intent.intentId,
        signature: await signIntent(intent), // Your signing logic
      });

      // Wait
      const receipt = await trails.waitIntentReceipt({
        intentId: intent.intentId,
        timeout: 300000, // 5 minutes for batch
      });

      results.push({
        recipient: settlement.recipient,
        status: 'success',
        intentId: intent.intentId,
        txHash: receipt.destinationTransactionHash,
      });
    } catch (error) {
      results.push({
        recipient: settlement.recipient,
        status: 'failed',
        error: error instanceof Error ? error.message : 'Unknown error',
      });
    }
  }

  return results;
}
```

---

## Webhook Integration (Polling Alternative)

If you prefer webhooks over polling:

```typescript
// In your webhook handler (e.g., Next.js API route)
import { NextRequest, NextResponse } from 'next/server';
import { verifyTrailsWebhook } from '@0xtrails/trails-api';

export async function POST(request: NextRequest) {
  const body = await request.text();
  const signature = request.headers.get('x-trails-signature')!;

  // Verify webhook signature
  const isValid = verifyTrailsWebhook(body, signature, process.env.TRAILS_WEBHOOK_SECRET!);

  if (!isValid) {
    return NextResponse.json({ error: 'Invalid signature' }, { status: 401 });
  }

  const event = JSON.parse(body);

  switch (event.type) {
    case 'intent.completed':
      console.log('Intent completed:', event.data.intentId);
      // Update your database, notify user, etc.
      break;
    case 'intent.failed':
      console.log('Intent failed:', event.data.intentId, event.data.error);
      break;
  }

  return NextResponse.json({ received: true });
}
```

---

## Express.js Example

```typescript
import express from 'express';
import { TrailsAPI } from '@0xtrails/trails-api';

const app = express();
app.use(express.json());

const trails = new TrailsAPI({ apiKey: process.env.TRAILS_API_KEY! });

app.post('/api/quote', async (req, res) => {
  try {
    const quote = await trails.quoteIntent(req.body);
    res.json(quote);
  } catch (error) {
    res.status(400).json({ error: error instanceof Error ? error.message : 'Unknown error' });
  }
});

app.post('/api/execute', async (req, res) => {
  try {
    const { quoteId, signature } = req.body;

    const intent = await trails.commitIntent({ quoteId });
    await trails.executeIntent({ intentId: intent.intentId, signature });

    const receipt = await trails.waitIntentReceipt({
      intentId: intent.intentId,
      timeout: 120000,
    });

    res.json(receipt);
  } catch (error) {
    res.status(400).json({ error: error instanceof Error ? error.message : 'Unknown error' });
  }
});

app.listen(3000, () => {
  console.log('Server running on port 3000');
});
```

### docs/CALLDATA_GUIDE.md

# Calldata Guide

How to encode and use calldata for destination contract execution with Trails.

## What is Calldata?

Calldata is the encoded function call that Trails will execute on the destination chain after bridging/swapping tokens. This enables:

- Depositing into DeFi vaults
- Staking tokens
- Executing any smart contract function
- Multi-step DeFi operations

## When to Use Calldata

| Scenario | Use Calldata? |
|----------|---------------|
| Simple token transfer | No |
| Swap and send to wallet | No |
| Deposit into vault after bridge | **Yes** |
| Stake tokens after cross-chain transfer | **Yes** |
| Call arbitrary contract function | **Yes** |

---

## Encoding Calldata with viem

Use viem's `encodeFunctionData` for type-safe encoding:

```typescript
import { encodeFunctionData } from 'viem';

// Define the ABI for the function you want to call
const vaultAbi = [
  {
    name: 'deposit',
    type: 'function',
    inputs: [
      { name: 'amount', type: 'uint256' },
      { name: 'receiver', type: 'address' },
    ],
    outputs: [{ name: 'shares', type: 'uint256' }],
  },
] as const;

// Encode the function call
const calldata = encodeFunctionData({
  abi: vaultAbi,
  functionName: 'deposit',
  args: [BigInt('1000000000'), '0xReceiverAddress'],
});

console.log(calldata);
// 0x6e553f65000000000000000000000000000000000000000000000000000000003b9aca00000000000000000000000000...
```

---

## The Placeholder Pattern (Fund Mode)

In **Fund mode** (EXACT_INPUT), you don't know the exact output amount until execution. Use a placeholder that Trails will replace:

```typescript
import { encodeFunctionData } from 'viem';

// The placeholder constant - Trails recognizes and replaces this
const PLACEHOLDER_AMOUNT = BigInt(
  '0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff'
);

const vaultAbi = [
  {
    name: 'deposit',
    type: 'function',
    inputs: [
      { name: 'amount', type: 'uint256' },
      { name: 'receiver', type: 'address' },
    ],
    outputs: [],
  },
] as const;

const calldata = encodeFunctionData({
  abi: vaultAbi,
  functionName: 'deposit',
  args: [PLACEHOLDER_AMOUNT, '0xUserAddress'],
});
```

### When to Use Placeholder

| Mode | Trade Type | Use Placeholder? |
|------|------------|------------------|
| Pay | EXACT_OUTPUT | No - you know the exact amount |
| Swap (exact output) | EXACT_OUTPUT | No - you know the exact amount |
| Fund | EXACT_INPUT | **Yes** - output varies |
| Earn | EXACT_INPUT | **Yes** - output varies |
| Swap (exact input) | EXACT_INPUT | **Yes** - output varies |

---

## Common Calldata Patterns

### ERC-4626 Vault Deposit

```typescript
import { encodeFunctionData } from 'viem';

const PLACEHOLDER = BigInt('0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff');

const erc4626Abi = [
  {
    name: 'deposit',
    type: 'function',
    inputs: [
      { name: 'assets', type: 'uint256' },
      { name: 'receiver', type: 'address' },
    ],
    outputs: [{ name: 'shares', type: 'uint256' }],
  },
] as const;

const calldata = encodeFunctionData({
  abi: erc4626Abi,
  functionName: 'deposit',
  args: [PLACEHOLDER, receiverAddress],
});
```

### Staking Contract

```typescript
import { encodeFunctionData } from 'viem';

const PLACEHOLDER = BigInt('0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff');

const stakingAbi = [
  {
    name: 'stake',
    type: 'function',
    inputs: [
      { name: 'amount', type: 'uint256' },
    ],
    outputs: [],
  },
] as const;

const calldata = encodeFunctionData({
  abi: stakingAbi,
  functionName: 'stake',
  args: [PLACEHOLDER],
});
```

### Liquidity Pool Deposit

```typescript
import { encodeFunctionData } from 'viem';

const PLACEHOLDER = BigInt('0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff');

const lpAbi = [
  {
    name: 'addLiquidity',
    type: 'function',
    inputs: [
      { name: 'tokenAmount', type: 'uint256' },
      { name: 'minLpTokens', type: 'uint256' },
      { name: 'deadline', type: 'uint256' },
    ],
    outputs: [{ name: 'lpTokens', type: 'uint256' }],
  },
] as const;

const deadline = BigInt(Math.floor(Date.now() / 1000) + 3600); // 1 hour

const calldata = encodeFunctionData({
  abi: lpAbi,
  functionName: 'addLiquidity',
  args: [PLACEHOLDER, BigInt(0), deadline], // 0 minLpTokens for no slippage protection
});
```

### Approval + Deposit (Multi-call)

Some contracts require approval before deposit. If the destination contract handles this internally, you may need a multicall pattern:

```typescript
import { encodeFunctionData } from 'viem';

const PLACEHOLDER = BigInt('0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff');

// If using a contract that supports multicall
const multicallAbi = [
  {
    name: 'multicall',
    type: 'function',
    inputs: [{ name: 'data', type: 'bytes[]' }],
    outputs: [{ name: 'results', type: 'bytes[]' }],
  },
] as const;

// Individual calls
const approveCall = encodeFunctionData({
  abi: [{ name: 'approve', type: 'function', inputs: [{ name: 'spender', type: 'address' }, { name: 'amount', type: 'uint256' }], outputs: [{ name: '', type: 'bool' }] }],
  functionName: 'approve',
  args: [vaultAddress, PLACEHOLDER],
});

const depositCall = encodeFunctionData({
  abi: [{ name: 'deposit', type: 'function', inputs: [{ name: 'amount', type: 'uint256' }], outputs: [] }],
  functionName: 'deposit',
  args: [PLACEHOLDER],
});

// Note: Multicall approach depends on your target contract's support
```

---

## Using Calldata with Widget

```tsx
import { TrailsWidget } from '@0xtrails/trails';
import { encodeFunctionData } from 'viem';

const PLACEHOLDER = BigInt('0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff');

const vaultAbi = [
  {
    name: 'deposit',
    type: 'function',
    inputs: [
      { name: 'amount', type: 'uint256' },
      { name: 'receiver', type: 'address' },
    ],
    outputs: [],
  },
] as const;

function VaultDeposit({ vaultAddress, userAddress }: {
  vaultAddress: `0x${string}`;
  userAddress: `0x${string}`;
}) {
  const calldata = encodeFunctionData({
    abi: vaultAbi,
    functionName: 'deposit',
    args: [PLACEHOLDER, userAddress],
  });

  return (
    <TrailsWidget
      mode="fund"
      destinationChainId={42161}
      destinationTokenAddress="0xaf88d065e77c8cC2239327C5EDb3A432268e5831"
      destinationRecipient={vaultAddress}
      destinationCalldata={calldata}
    />
  );
}
```

---

## Using Calldata with Headless SDK

```tsx
import { useQuote } from '@0xtrails/trails';
import { encodeFunctionData } from 'viem';
import { useState } from 'react';

const PLACEHOLDER = BigInt('0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff');

function useVaultDeposit(vaultAddress: `0x${string}`, userAddress: `0x${string}`) {
  const [inputAmount, setInputAmount] = useState('');

  const calldata = inputAmount
    ? encodeFunctionData({
        abi: VAULT_ABI,
        functionName: 'deposit',
        args: [PLACEHOLDER, userAddress],
      })
    : undefined;

  const { quote, isPending, isSuccess } = useQuote(
    inputAmount && calldata
      ? {
          destinationChainId: 42161,
          destinationTokenAddress: '0xaf88d065e77c8cC2239327C5EDb3A432268e5831',
          destinationRecipient: vaultAddress,
          destinationCalldata: calldata,
          sourceAmount: inputAmount, // User's input amount
        }
      : null
  );

  return { quote, isPending, isSuccess, setInputAmount, inputAmount };
}
```

---

## Using Calldata with Direct API

```typescript
import { TrailsAPI } from '@0xtrails/trails-api';
import { encodeFunctionData } from 'viem';

const trails = new TrailsAPI({ apiKey: process.env.TRAILS_API_KEY! });

const PLACEHOLDER = BigInt('0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff');

async function depositToVault(
  vaultAddress: string,
  userAddress: string,
  inputAmount: string
) {
  const calldata = encodeFunctionData({
    abi: VAULT_ABI,
    functionName: 'deposit',
    args: [PLACEHOLDER, userAddress],
  });

  const quote = await trails.quoteIntent({
    sourceChainId: 1,
    sourceTokenAddress: '0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48',
    destinationChainId: 42161,
    destinationTokenAddress: '0xaf88d065e77c8cC2239327C5EDb3A432268e5831',
    amount: inputAmount,
    tradeType: 'EXACT_INPUT',
    userAddress,
    destinationRecipient: vaultAddress,
    destinationCalldata: calldata,
  });

  // Continue with commit, execute, wait...
  return quote;
}
```

---

## Debugging Calldata

### Decode and Verify

```typescript
import { decodeFunctionData } from 'viem';

const decoded = decodeFunctionData({
  abi: vaultAbi,
  data: calldata,
});

console.log('Function:', decoded.functionName);
console.log('Args:', decoded.args);
```

### Common Issues

| Issue | Cause | Solution |
|-------|-------|----------|
| Transaction reverts | Wrong function signature | Verify ABI matches contract |
| Unexpected behavior | Wrong argument order | Check ABI input ordering |
| Amount mismatch | Forgot placeholder | Use `0xff...ff` for EXACT_INPUT |
| Gas estimation fails | Target contract issue | Test calldata on destination chain first |

---

## Security Considerations

1. **Verify target contract**: Ensure `destinationRecipient` is a trusted contract
2. **Validate ABI**: Use the official ABI from the contract
3. **Test on testnet**: Always test calldata flows on testnets first
4. **Slippage protection**: Consider adding minAmount checks in your contract calls
5. **Deadline parameters**: Include deadlines for time-sensitive operations

### docs/HEADLESS_SDK_RECIPES.md

# Headless SDK Recipes

Build custom UIs with Trails hooks and programmatic control.

> **Note**: React 19.1+ is recommended for best compatibility with Trails. React 18+ is supported but may have compatibility issues.

## Setup Requirements

### 1. Get Your API Key

👉 **Visit [https://dashboard.trails.build](https://dashboard.trails.build)** to get your API key, then set it as an environment variable:

```bash
NEXT_PUBLIC_TRAILS_API_KEY=your_api_key
```

### 2. Install

```bash
pnpm add @0xtrails/trails
```

### 3. Provider + Modal (Required)

The headless SDK requires:
- `TrailsProvider` for configuration
- `TrailsHookModal` for transaction signing UI

```tsx
// app/providers.tsx
'use client';

import { WagmiProvider } from 'wagmi';
import { QueryClient, QueryClientProvider } from '@tanstack/react-query';
import { TrailsProvider, TrailsHookModal } from '@0xtrails/trails';
import { wagmiConfig } from './wagmi-config';

const queryClient = new QueryClient();

export function Providers({ children }: { children: React.ReactNode }) {
  return (
    <WagmiProvider config={wagmiConfig}>
      <QueryClientProvider client={queryClient}>
        <TrailsProvider trailsApiKey={process.env.NEXT_PUBLIC_TRAILS_API_KEY!}>
          <TrailsHookModal />
          {children}
        </TrailsProvider>
      </QueryClientProvider>
    </WagmiProvider>
  );
}
```

> **Important**: `TrailsHookModal` must be rendered inside both `WagmiProvider` and `TrailsProvider`.

---

## Core Hook: useQuote

The primary hook for executing Trails intents. Executes automatically when ready.

```tsx
import { useQuote } from '@0xtrails/trails';

function SendButton() {
  const { quote, isPending, isSuccess, isError, error } = useQuote({
    destinationChainId: 8453,
    destinationTokenAddress: '0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913',
    destinationAmount: '10000000', // 10 USDC
    destinationRecipient: '0xRecipientAddress',
  });

  return (
    <div>
      <button disabled={isPending || isSuccess}>
        {isPending ? 'Processing...' : isSuccess ? 'Sent!' : 'Send'}
      </button>
      {isSuccess && <p>Success! Intent ID: {quote?.intentId}</p>}
      {isError && <p>Error: {error?.message}</p>}
    </div>
  );
}
```

---

## Token & Chain Discovery

### useSupportedChains

```tsx
import { useSupportedChains } from '@0xtrails/trails';

function ChainSelector() {
  const { data: chains, isLoading, error } = useSupportedChains();

  if (isLoading) return <p>Loading chains...</p>;
  if (error) return <p>Error loading chains</p>;

  return (
    <select>
      {chains?.map((chain) => (
        <option key={chain.chainId} value={chain.chainId}>
          {chain.name}
        </option>
      ))}
    </select>
  );
}
```

### useSupportedTokens

```tsx
import { useSupportedTokens } from '@0xtrails/trails';

function TokenSelector({ chainId }: { chainId: number }) {
  const { data: tokens, isLoading } = useSupportedTokens({ chainId });

  if (isLoading) return <p>Loading tokens...</p>;

  return (
    <select>
      {tokens?.map((token) => (
        <option key={token.address} value={token.address}>
          {token.symbol} - {token.name}
        </option>
      ))}
    </select>
  );
}
```

### useTokenList

Get a combined token list for UI display:

```tsx
import { useTokenList } from '@0xtrails/trails';

function TokenList() {
  const { data: tokenList } = useTokenList();

  return (
    <ul>
      {tokenList?.tokens.map((token) => (
        <li key={`${token.chainId}-${token.address}`}>
          {token.symbol} on chain {token.chainId}
        </li>
      ))}
    </ul>
  );
}
```

---

## Building a Custom Swap UI

```tsx
'use client';

import { useState } from 'react';
import {
  useQuote,
  useSupportedChains,
  useSupportedTokens,
} from '@0xtrails/trails';
import { useAccount } from 'wagmi';
import { parseUnits } from 'viem';

export function CustomSwapUI() {
  const { address } = useAccount();
  const { data: chains } = useSupportedChains();
  
  const [sourceChain, setSourceChain] = useState<number>(1);
  const [destChain, setDestChain] = useState<number>(8453);
  const [amount, setAmount] = useState('');
  const [selectedToken, setSelectedToken] = useState('');

  const { data: destTokens } = useSupportedTokens({ chainId: destChain });
  
  const token = destTokens?.find((t) => t.address === selectedToken);
  const parsedAmount = amount && token ? parseUnits(amount, token.decimals ?? 18) : undefined;

  const { quote, isPending, isSuccess } = useQuote(
    parsedAmount && selectedToken && address
      ? {
          destinationChainId: destChain,
          destinationTokenAddress: selectedToken,
          destinationAmount: parsedAmount.toString(),
          destinationRecipient: address,
        }
      : null
  );

  return (
    <div className="swap-container">
      <h2>Cross-Chain Swap</h2>

      {/* Source Chain */}
      <label>
        From Chain:
        <select
          value={sourceChain}
          onChange={(e) => setSourceChain(Number(e.target.value))}
        >
          {chains?.map((c) => (
            <option key={c.chainId} value={c.chainId}>
              {c.name}
            </option>
          ))}
        </select>
      </label>

      {/* Destination Chain */}
      <label>
        To Chain:
        <select
          value={destChain}
          onChange={(e) => setDestChain(Number(e.target.value))}
        >
          {chains?.map((c) => (
            <option key={c.chainId} value={c.chainId}>
              {c.name}
            </option>
          ))}
        </select>
      </label>

      {/* Destination Token */}
      <label>
        Receive Token:
        <select
          value={selectedToken}
          onChange={(e) => setSelectedToken(e.target.value)}
        >
          <option value="">Select token</option>
          {destTokens?.map((t) => (
            <option key={t.address} value={t.address}>
              {t.symbol}
            </option>
          ))}
        </select>
      </label>

      {/* Amount */}
      <label>
        Amount:
        <input
          type="text"
          value={amount}
          onChange={(e) => setAmount(e.target.value)}
          placeholder="0.0"
        />
      </label>

      <button disabled={isPending || isSuccess}>
        {isPending ? 'Swapping...' : isSuccess ? 'Complete!' : 'Swap'}
      </button>

      {isSuccess && <p>Swap successful!</p>}
    </div>
  );
}
```

---

## Intent History

```tsx
import { useIntentHistory } from '@0xtrails/trails';
import { useAccount } from 'wagmi';

function TransactionHistory() {
  const { address } = useAccount();
  const { data: history, isLoading } = useIntentHistory({ address });

  if (isLoading) return <p>Loading history...</p>;

  return (
    <ul>
      {history?.intents.map((intent) => (
        <li key={intent.intentId}>
          {intent.status} - {intent.sourceAmount} {intent.sourceToken.symbol}
          → {intent.destinationAmount} {intent.destinationToken.symbol}
        </li>
      ))}
    </ul>
  );
}
```

---

## With Calldata (Destination Contract Call)

```tsx
import { useQuote } from '@0xtrails/trails';
import { encodeFunctionData } from 'viem';
import { useState } from 'react';

const VAULT_ABI = [{
  name: 'deposit',
  type: 'function',
  inputs: [
    { name: 'amount', type: 'uint256' },
    { name: 'receiver', type: 'address' },
  ],
  outputs: [],
}] as const;

function VaultDeposit({ vaultAddress, userAddress }: {
  vaultAddress: `0x${string}`;
  userAddress: `0x${string}`;
}) {
  const [amount, setAmount] = useState('');

  // Use placeholder for Fund mode (EXACT_INPUT)
  const PLACEHOLDER = BigInt('0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff');

  const calldata = amount
    ? encodeFunctionData({
        abi: VAULT_ABI,
        functionName: 'deposit',
        args: [PLACEHOLDER, userAddress],
      })
    : undefined;

  const { quote, isPending, isSuccess } = useQuote(
    amount && calldata
      ? {
          destinationChainId: 42161,
          destinationTokenAddress: '0xaf88d065e77c8cC2239327C5EDb3A432268e5831',
          destinationRecipient: vaultAddress,
          destinationCalldata: calldata,
          // Source amount is what user is sending (EXACT_INPUT)
          sourceAmount: amount,
        }
      : null
  );

  return (
    <div>
      <input
        type="text"
        value={amount}
        onChange={(e) => setAmount(e.target.value)}
        placeholder="Amount (USDC)"
      />
      <button disabled={isPending || isSuccess}>
        {isPending ? 'Depositing...' : isSuccess ? 'Complete!' : 'Deposit'}
      </button>
      {isSuccess && <p>Deposit successful!</p>}
    </div>
  );
}
```

---

## Programmatic Functions (Non-Hook)

For server components or non-React contexts:

```typescript
import {
  getSupportedChains,
  getSupportedTokens,
  getChainInfo,
} from '@0xtrails/trails';

// Get all supported chains
const chains = await getSupportedChains();

// Get tokens for a specific chain
const tokens = await getSupportedTokens({ chainId: 8453 });

// Get chain info
const baseInfo = await getChainInfo(8453);
```

---

## Error Handling Pattern

```tsx
import { useQuote } from '@0xtrails/trails';

function RobustSendButton() {
  const { quote, isPending, isSuccess, error, refetch } = useQuote({
    destinationChainId: 8453,
    destinationTokenAddress: '0x...',
    destinationAmount: '10000000',
    destinationRecipient: '0x...',
  });

  return (
    <div>
      <button disabled={isPending || isSuccess}>
        {isPending ? 'Sending...' : isSuccess ? 'Sent!' : 'Send'}
      </button>
      {error && (
        <div>
          <p>Error: {error.message}</p>
          <button onClick={() => refetch()}>Try Again</button>
        </div>
      )}
      {isSuccess && <p>Transaction complete!</p>}
    </div>
  );
}
```

### docs/INTEGRATION_DECISION_TREE.md

# Integration Decision Tree

Use this guide to determine which Trails integration method is best for a given project.

## Quick Decision Matrix

| Scenario | Recommended | Why |
|----------|-------------|-----|
| React app, wants fast setup | **Widget** | Pre-built UI, minimal code |
| React app, custom UI needed | **Headless SDK** | Hooks + your design |
| Next.js ecommerce checkout | **Widget (Pay)** | Drop-in payment flow |
| DeFi app with vault deposits | **Widget (Fund/Earn)** | Handles calldata |
| Backend automation | **Direct API** | Full server-side control |
| Non-React frontend | **Direct API** | No React dependency |
| Mobile app (React Native) | **Direct API** | SDK is web-focused |
| Batch processing | **Direct API** | Programmatic execution |

## Decision Flowchart

```
START
  │
  ├─ Is this a React/Next.js app?
  │   │
  │   ├─ YES
  │   │   │
  │   │   ├─ Do you want pre-built UI?
  │   │   │   │
  │   │   │   ├─ YES → WIDGET
  │   │   │   │
  │   │   │   └─ NO (custom UI)
  │   │   │       │
  │   │   │       ├─ Using wagmi?
  │   │   │       │   │
  │   │   │       │   ├─ YES → HEADLESS SDK
  │   │   │       │   │
  │   │   │       │   └─ NO → Consider adding wagmi, or use DIRECT API
  │   │   │       │
  │   │   │       └─ Need full control? → DIRECT API
  │   │   │
  │   │   └─ Server-side only (API routes)? → DIRECT API
  │   │
  │   └─ NO (Node.js, Python, Go, etc.)
  │       │
  │       └─ DIRECT API
  │
  └─ END
```

## Mode Selection (Widget/Headless)

Once you've chosen Widget or Headless, pick the right mode:

| Use Case | Mode | Trade Type |
|----------|------|------------|
| **Payments** — customer pays for goods/services | Pay | EXACT_OUTPUT |
| **Token exchange** — swap one token for another | Swap | User chooses |
| **Deposits** — add funds to a protocol/vault | Fund | EXACT_INPUT |
| **DeFi yields** — deposit into yield protocols | Earn | EXACT_INPUT |

### Pay Mode
- **When**: Merchant needs exact amount received
- **User experience**: "Pay $50 worth" → user pays whatever input token
- **Trade type**: EXACT_OUTPUT (destination amount is fixed)

### Swap Mode
- **When**: User wants to exchange tokens
- **User experience**: Standard DEX-like flow
- **Trade type**: EXACT_INPUT or EXACT_OUTPUT (user picks)

### Fund Mode
- **When**: User deposits funds, amount can vary
- **User experience**: "Deposit up to 100 USDC" → bridge and deposit
- **Trade type**: EXACT_INPUT (user picks how much to send)
- **Calldata**: Often used with destination contract calls

### Earn Mode
- **When**: Deposit into integrated DeFi protocols
- **User experience**: Pick protocol, deposit amount
- **Trade type**: EXACT_INPUT

## Questions to Ask (When Unclear)

If you can't determine the right integration from context, ask **at most 3** of these:

1. **"Are you building with React/Next.js, or is this a backend service?"**
   - React → Widget or Headless
   - Backend → API

2. **"Do you want a pre-built UI, or are you building your own interface?"**
   - Pre-built → Widget
   - Custom → Headless or API

3. **"What's the main use case: payments, swaps, deposits, or something else?"**
   - Determines mode (Pay/Swap/Fund/Earn)

## Example Mappings

### "I'm building an ecommerce checkout"
→ **Widget (Pay mode)** — exact payment amounts, drop-in UI

### "I want users to bridge and stake in my vault"
→ **Widget (Fund mode) with calldata** — input-driven deposit + contract call

### "I need to process refunds from my Node.js backend"
→ **Direct API** — server-side Quote→Commit→Execute→Wait

### "I'm making a DEX aggregator with custom UI"
→ **Headless SDK** — hooks for routing, your UI for display

### "I want to add cross-chain swaps to my existing swap UI"
→ **Headless SDK** — `useQuote` with your components (executes automatically)

## Checklist Before Starting

- [ ] Identified framework (React/Next/Node/other)
- [ ] Identified wallet stack (wagmi/viem/ethers/none)
- [ ] Decided on UI approach (pre-built/custom/none)
- [ ] Identified use case and mode
- [ ] Have Trails API key ready
- [ ] Know target chains and tokens

### docs/TRAILS_OVERVIEW.md

# Trails Overview

> **Authoritative source**: For the latest information, use the Trails Docs MCP at `https://docs.trails.build/mcp` with the `SearchTrails` tool.

## What is Trails?

Trails is cross-chain infrastructure that enables:

- **Token transfers** across chains
- **Swaps** (same-chain or cross-chain)
- **Smart contract execution** at destination (calldata)
- **DeFi deposits** (Earn mode)
- **Payments** with any token (Pay mode)

## Getting Started

### Prerequisites

- **React/Next.js integrations**: React 19.1+ (recommended for best compatibility)
  - React 18+ is supported but React 19.1+ works best with Trails
- **Direct API**: Node.js 18+ or any runtime with fetch support

### 1. Get Your API Key

Before using Trails, you'll need an API key:

👉 **Visit [https://dashboard.trails.build](https://dashboard.trails.build)** to create an account and generate your key.

Then set it as an environment variable:
```bash
# For client-side (Widget/Headless SDK)
NEXT_PUBLIC_TRAILS_API_KEY=your_api_key

# For server-side (Direct API)
TRAILS_API_KEY=your_api_key
```

### 2. Install the Package

```bash
# Widget or Headless SDK
pnpm add @0xtrails/trails

# Direct API
pnpm add @0xtrails/trails-api
```

---

## Core Concepts

### Intent Lifecycle

1. **Quote** — Get a price quote for the desired operation
2. **Commit** — Lock the quote and create an intent
3. **Execute** — User signs and submits the transaction
4. **Receipt** — Wait for cross-chain confirmation

### Modes

| Mode | Use Case | Trade Type |
|------|----------|------------|
| **Pay** | Checkout/payments — merchant receives exact amount | EXACT_OUTPUT |
| **Swap** | Token exchange — user picks direction | EXACT_INPUT or EXACT_OUTPUT |
| **Fund** | Deposits — user picks input amount | EXACT_INPUT |
| **Earn** | DeFi protocol deposits | EXACT_INPUT |

### Trade Types

- **EXACT_INPUT**: User specifies input amount, output is calculated
- **EXACT_OUTPUT**: User specifies desired output, input is calculated

## Integration Methods

### 1. Widget (React UI)

Drop-in React component with pre-built UI. Supports theming via CSS variables.

```tsx
import { TrailsWidget } from '@0xtrails/trails';

<TrailsWidget
  mode="swap"
  destinationChainId={8453}
  destinationTokenAddress="0x..."
/>
```

### 2. Headless SDK (React Hooks)

Programmatic control with your own UI. Requires `TrailsProvider` and `TrailsHookModal`.

```tsx
import { useQuote } from '@0xtrails/trails';

const { quote, isPending, isSuccess } = useQuote({ ...params });
// Executes automatically when quote is ready
```

### 3. Direct API

Server-side or non-React. Full control over the intent lifecycle.

```typescript
import { TrailsAPI } from '@0xtrails/trails-api';

const trails = new TrailsAPI({ apiKey: '...' });
const quote = await trails.quoteIntent({ ... });
```

## Provider Configuration

The SDK requires `TrailsProvider` wrapping your app:

```tsx
<TrailsProvider
  trailsApiKey="your_api_key"           // Required
  trailsApiUrl="..."                     // Optional: custom API endpoint
  sequenceIndexerUrl="..."               // Optional
  sequenceNodeGatewayUrl="..."           // Optional
>
  {children}
</TrailsProvider>
```

## Token & Chain Discovery

### Hooks

```tsx
import {
  useSupportedChains,
  useSupportedTokens,
  useTokenList,
} from '@0xtrails/trails';

const { data: chains } = useSupportedChains();
const { data: tokens } = useSupportedTokens({ chainId: 8453 });
```

### Functions

```typescript
import {
  getSupportedChains,
  getSupportedTokens,
  getChainInfo,
} from '@0xtrails/trails';

const chains = await getSupportedChains();
const tokens = await getSupportedTokens({ chainId: 8453 });
```

## API SDK Methods

| Method | Description |
|--------|-------------|
| `quoteIntent` | Get a price quote |
| `commitIntent` | Lock quote and create intent |
| `executeIntent` | Trigger execution |
| `waitIntentReceipt` | Poll for completion |
| `getIntent` | Fetch intent by ID |
| `getIntentReceipt` | Get execution receipt |
| `searchIntents` | Query intent history |
| `getIntentHistory` | User's intent history |
| `getTokenPrices` | Fetch token prices |

## Links

- [Trails Docs](https://docs.trails.build)
- [API Reference](https://docs.trails.build/api)
- [SDK Reference](https://docs.trails.build/sdk)

### docs/TROUBLESHOOTING.md

# Troubleshooting Guide

Common issues and solutions when integrating Trails.

## Quick Diagnostics

Before diving into specific issues, check these common problems:

1. **API Key**: Is `TRAILS_API_KEY` set correctly?
2. **Provider order**: Is `TrailsProvider` inside `WagmiProvider`?
3. **Modal rendered**: For headless, is `TrailsHookModal` in the tree?
4. **Wallet connected**: Is the user's wallet connected?
5. **Correct chain**: Is the user on a supported chain?

---

## Provider Issues

### Error: "TrailsProvider not found"

**Cause**: Component using Trails hooks is outside the provider.

**Solution**: Ensure `TrailsProvider` wraps your app:

```tsx
// ❌ Wrong
function App() {
  return (
    <div>
      <TrailsProvider>
        {/* ... */}
      </TrailsProvider>
      <ComponentUsingTrails /> {/* Outside provider! */}
    </div>
  );
}

// ✅ Correct
function App() {
  return (
    <TrailsProvider>
      <div>
        {/* ... */}
        <ComponentUsingTrails />
      </div>
    </TrailsProvider>
  );
}
```

### Error: "WagmiProvider not found"

**Cause**: `TrailsProvider` must be inside `WagmiProvider`.

**Solution**: Correct provider order:

```tsx
// ✅ Correct order
<WagmiProvider config={wagmiConfig}>
  <QueryClientProvider client={queryClient}>
    <TrailsProvider trailsApiKey="...">
      {children}
    </TrailsProvider>
  </QueryClientProvider>
</WagmiProvider>
```

### Error: "TrailsHookModal must be rendered"

**Cause**: Using Trails headless hooks without the modal component.

**Solution**: Add `TrailsHookModal` inside both providers:

```tsx
<WagmiProvider config={wagmiConfig}>
  <TrailsProvider trailsApiKey="...">
    <TrailsHookModal /> {/* Required for headless hooks */}
    {children}
  </TrailsProvider>
</WagmiProvider>
```

---

## API Key Issues

### Error: "Invalid API key" or 401 Unauthorized

**Causes**:
- Incorrect API key
- Key not set in environment
- Using server key on client (or vice versa)

**Solutions**:

1. Verify the key is set:
```bash
echo $TRAILS_API_KEY
# or for Next.js client
echo $NEXT_PUBLIC_TRAILS_API_KEY
```

2. Check key format:
```typescript
// API key should be a non-empty string
const apiKey = process.env.NEXT_PUBLIC_TRAILS_API_KEY;
console.log('API Key exists:', !!apiKey);
console.log('API Key length:', apiKey?.length);
```

3. For Next.js, ensure correct prefix:
```
# .env.local
TRAILS_API_KEY=sk_...           # Server-side only
NEXT_PUBLIC_TRAILS_API_KEY=pk_... # Client-side (exposed)
```

---

## Chain & Token Issues

### Error: "Chain not supported"

**Cause**: Requested chain is not in Trails' supported list.

**Solution**: Check supported chains:

```typescript
import { getSupportedChains } from '@0xtrails/trails';

const chains = await getSupportedChains();
console.log('Supported chains:', chains.map(c => `${c.name} (${c.chainId})`));
```

### Error: "Token not supported"

**Cause**: Token address is incorrect or not supported on that chain.

**Solution**: Verify token support:

```typescript
import { getSupportedTokens } from '@0xtrails/trails';

const tokens = await getSupportedTokens({ chainId: 8453 });
const isSupported = tokens.some(t => 
  t.address.toLowerCase() === tokenAddress.toLowerCase()
);
console.log('Token supported:', isSupported);
```

### Error: "Route not found"

**Cause**: No viable path between source and destination.

**Possible reasons**:
- Liquidity unavailable
- Token pair not supported
- Amount too small or too large

**Solutions**:
1. Try a different token pair
2. Adjust the amount
3. Try a more common destination token (USDC, ETH)

---

## Transaction Issues

### Error: "Quote expired"

**Cause**: Quote was not committed in time (typically 30-60 seconds).

**Solution**: 
- Commit immediately after quoting
- Implement retry logic:

```typescript
async function quoteWithRetry(params, maxRetries = 3) {
  for (let i = 0; i < maxRetries; i++) {
    try {
      const quote = await trails.quoteIntent(params);
      const intent = await trails.commitIntent({ quoteId: quote.quoteId });
      return intent;
    } catch (error) {
      if (error.code === 'QUOTE_EXPIRED' && i < maxRetries - 1) {
        console.log('Quote expired, retrying...');
        continue;
      }
      throw error;
    }
  }
}
```

### Error: "Insufficient balance"

**Cause**: User doesn't have enough tokens for the trade.

**Solution**: Check balance before trading:

```typescript
import { useBalance } from 'wagmi';

const { data: balance } = useBalance({
  address: userAddress,
  token: sourceTokenAddress,
  chainId: sourceChainId,
});

const hasEnough = balance && BigInt(balance.value) >= BigInt(requiredAmount);
```

### Error: "User rejected transaction"

**Cause**: User declined the wallet signature.

**Solution**: Handle gracefully in UI:

```typescript
const { quote, isPending, isSuccess, error } = useQuote({ ...params });

if (error?.message?.includes('rejected')) {
  // Show user-friendly message
  return <p>Transaction cancelled. Click to try again.</p>;
}
```

### Transaction stuck / pending forever

**Causes**:
- Low gas price
- Network congestion
- RPC issues

**Solutions**:
1. Check transaction on block explorer
2. For stuck tx, may need to cancel/speed up in wallet
3. Implement timeout handling:

```typescript
const receipt = await trails.waitIntentReceipt({
  intentId: intent.intentId,
  timeout: 120000, // 2 minutes
});

// Handle timeout
if (!receipt) {
  console.log('Transaction taking longer than expected');
  // Poll manually or show status to user
}
```

---

## Calldata Issues

### Error: "Execution reverted"

**Causes**:
- Wrong function signature
- Incorrect arguments
- Contract state issue (paused, etc.)

**Debugging steps**:

1. Decode and verify calldata:
```typescript
import { decodeFunctionData } from 'viem';

const decoded = decodeFunctionData({
  abi: contractAbi,
  data: calldata,
});
console.log('Function:', decoded.functionName);
console.log('Args:', decoded.args);
```

2. Test the call directly (without Trails):
```typescript
import { createPublicClient, http } from 'viem';

const client = createPublicClient({ chain, transport: http() });

// Simulate the call
const result = await client.simulateContract({
  address: contractAddress,
  abi: contractAbi,
  functionName: 'deposit',
  args: [amount, receiver],
  account: userAddress,
});
```

### Placeholder not replaced

**Cause**: Using wrong placeholder value or in wrong context.

**Solution**: Use exact placeholder:
```typescript
// ✅ Correct placeholder
const PLACEHOLDER = BigInt('0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff');

// ❌ Wrong (missing leading 0x or wrong length)
const WRONG = BigInt('0xffffffff');
```

---

## Widget Issues

### Widget not rendering

**Causes**:
- Missing CSS
- Provider issues
- Import errors

**Solutions**:

1. Check browser console for errors
2. Verify imports:
```typescript
// Named import, not default
import { TrailsWidget } from '@0xtrails/trails';
```

3. Check if styles are loading (may need CSS import depending on bundler)

### Widget shows "No tokens available"

**Cause**: Token list failed to load or chain mismatch.

**Solution**: Check network and token fetch:
```typescript
const { data: tokens, error } = useSupportedTokens({ chainId });
if (error) console.error('Token fetch error:', error);
```

### Widget theming not applying

**Cause**: CSS variables not reaching the component.

**Solution**: Apply styles at the right level:
```tsx
// Method 1: Inline styles
<TrailsWidget
  style={{
    '--trails-primary': '#6366f1',
  } as React.CSSProperties}
/>

// Method 2: CSS file (must be loaded before component)
// In your global CSS:
:root {
  --trails-primary: #6366f1;
}
```

---

## Network & Performance Issues

### Slow quote responses

**Causes**:
- Network latency
- API rate limiting
- Complex routes

**Solutions**:
1. Implement loading states
2. Cache token lists (they don't change often)
3. Pre-fetch quotes on hover/focus

### Rate limiting (429 errors)

**Cause**: Too many API requests.

**Solutions**:
1. Implement request debouncing
2. Cache responses where appropriate
3. Use batch endpoints when available

```typescript
// Debounce quote requests
import { debounce } from 'lodash-es';

const debouncedQuote = debounce(
  (params) => trails.quoteIntent(params),
  500
);
```

---

## Getting Help

If you can't resolve an issue:

1. **Search Trails Docs**: Use the MCP search tool
   ```
   SearchTrails: "your error message"
   ```

2. **Check API status**: [status.trails.build](https://status.trails.build)

3. **Collect debug info**:
   - API key (first 8 chars only)
   - Chain IDs and token addresses
   - Error message and stack trace
   - Transaction hash (if available)

4. **Contact support** with the above information

### docs/WIDGET_RECIPES.md

# Widget Recipes

Ready-to-use examples for the Trails Widget component.

> **Note**: React 19.1+ is recommended for best compatibility with Trails. React 18+ is supported but may have compatibility issues.

## Basic Setup

### 1. Get Your API Key

👉 **Visit [https://dashboard.trails.build](https://dashboard.trails.build)** to get your API key, then set it as an environment variable:

```bash
NEXT_PUBLIC_TRAILS_API_KEY=your_api_key
```

### 2. Install

```bash
pnpm add @0xtrails/trails
# or
npm install @0xtrails/trails
# or
yarn add @0xtrails/trails
```

### 3. Provider Wiring

Wrap your app with both `WagmiProvider` and `TrailsProvider`:

```tsx
// app/providers.tsx (Next.js App Router)
'use client';

import { WagmiProvider } from 'wagmi';
import { QueryClient, QueryClientProvider } from '@tanstack/react-query';
import { TrailsProvider } from '@0xtrails/trails';
import { wagmiConfig } from './wagmi-config';

const queryClient = new QueryClient();

export function Providers({ children }: { children: React.ReactNode }) {
  return (
    <WagmiProvider config={wagmiConfig}>
      <QueryClientProvider client={queryClient}>
        <TrailsProvider trailsApiKey={process.env.NEXT_PUBLIC_TRAILS_API_KEY!}>
          {children}
        </TrailsProvider>
      </QueryClientProvider>
    </WagmiProvider>
  );
}
```

---

## Pay Mode (Exact Output)

Use for payments where the recipient needs an exact amount.

```tsx
import { TrailsWidget } from '@0xtrails/trails';

function CheckoutPage() {
  return (
    <TrailsWidget
      mode="pay"
      destinationChainId={8453}                    // Base
      destinationTokenAddress="0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913" // USDC
      destinationAmount="10000000"                 // 10 USDC (6 decimals)
      destinationRecipient="0xMerchantAddress"
      onSuccess={(receipt) => {
        console.log('Payment complete:', receipt);
        // Redirect to success page
      }}
      onError={(error) => {
        console.error('Payment failed:', error);
      }}
    />
  );
}
```

### Pay Mode Props

| Prop | Type | Required | Description |
|------|------|----------|-------------|
| `mode` | `"pay"` | Yes | Sets Pay mode |
| `destinationChainId` | `number` | Yes | Target chain ID |
| `destinationTokenAddress` | `string` | Yes | Token to receive |
| `destinationAmount` | `string` | Yes | Exact amount (in smallest units) |
| `destinationRecipient` | `string` | Yes | Address to receive payment |
| `onSuccess` | `function` | No | Callback on success |
| `onError` | `function` | No | Callback on error |

---

## Swap Mode

Use for token exchanges.

```tsx
import { TrailsWidget } from '@0xtrails/trails';

function SwapPage() {
  return (
    <TrailsWidget
      mode="swap"
      // Optional: preset destination
      destinationChainId={42161}                   // Arbitrum
      destinationTokenAddress="0xaf88d065e77c8cC2239327C5EDb3A432268e5831" // USDC
    />
  );
}
```

### Swap with Preset Source

```tsx
<TrailsWidget
  mode="swap"
  sourceChainId={1}
  sourceTokenAddress="0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48"
  destinationChainId={8453}
  destinationTokenAddress="0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913"
/>
```

---

## Fund Mode (Exact Input)

Use for deposits where the user picks their input amount.

```tsx
import { TrailsWidget } from '@0xtrails/trails';

function DepositPage() {
  return (
    <TrailsWidget
      mode="fund"
      destinationChainId={42161}
      destinationTokenAddress="0xaf88d065e77c8cC2239327C5EDb3A432268e5831"
      destinationRecipient="0xVaultContractAddress"
    />
  );
}
```

### Fund Mode with Calldata

Execute a contract function after bridging:

```tsx
import { TrailsWidget } from '@0xtrails/trails';
import { encodeFunctionData } from 'viem';

const vaultAbi = [{
  name: 'deposit',
  type: 'function',
  inputs: [
    { name: 'amount', type: 'uint256' },
    { name: 'receiver', type: 'address' },
  ],
  outputs: [],
}] as const;

// Placeholder for dynamic amount (Trails fills this)
const PLACEHOLDER = '0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff';

const calldata = encodeFunctionData({
  abi: vaultAbi,
  functionName: 'deposit',
  args: [BigInt(PLACEHOLDER), '0xUserAddress'],
});

function VaultDepositPage() {
  return (
    <TrailsWidget
      mode="fund"
      destinationChainId={42161}
      destinationTokenAddress="0xaf88d065e77c8cC2239327C5EDb3A432268e5831"
      destinationRecipient="0xVaultContractAddress"
      destinationCalldata={calldata}
    />
  );
}
```

---

## Earn Mode

Use for DeFi protocol deposits.

```tsx
import { TrailsWidget } from '@0xtrails/trails';

function EarnPage() {
  return (
    <TrailsWidget
      mode="earn"
      // Protocol-specific configuration
      destinationChainId={42161}
      destinationTokenAddress="0xaf88d065e77c8cC2239327C5EDb3A432268e5831"
    />
  );
}
```

---

## Theming

Customize the widget appearance with CSS variables:

```tsx
<TrailsWidget
  mode="swap"
  style={{
    '--trails-primary': '#6366f1',
    '--trails-background': '#0f0f0f',
    '--trails-surface': '#1a1a1a',
    '--trails-text': '#ffffff',
    '--trails-border-radius': '12px',
  } as React.CSSProperties}
/>
```

Or in your global CSS:

```css
:root {
  --trails-primary: #6366f1;
  --trails-background: #0f0f0f;
  --trails-surface: #1a1a1a;
  --trails-text: #ffffff;
  --trails-border-radius: 12px;
}
```

---

## Event Handlers

```tsx
<TrailsWidget
  mode="pay"
  destinationChainId={8453}
  destinationTokenAddress="0x..."
  destinationAmount="10000000"
  destinationRecipient="0x..."
  onSuccess={(receipt) => {
    // Intent completed successfully
    console.log('Intent ID:', receipt.intentId);
    console.log('Tx Hash:', receipt.transactionHash);
  }}
  onError={(error) => {
    // Handle error
    console.error('Error:', error.message);
  }}
  onClose={() => {
    // Widget closed (if in modal mode)
    console.log('Widget closed');
  }}
/>
```

---

## Full Example: E-commerce Checkout

```tsx
'use client';

import { useState } from 'react';
import { TrailsWidget } from '@0xtrails/trails';
import { useAccount } from 'wagmi';

interface Product {
  id: string;
  name: string;
  priceUSDC: string; // In smallest units (6 decimals)
}

export function Checkout({ product }: { product: Product }) {
  const { isConnected } = useAccount();
  const [status, setStatus] = useState<'idle' | 'paying' | 'success'>('idle');

  if (!isConnected) {
    return <p>Please connect your wallet to checkout.</p>;
  }

  if (status === 'success') {
    return <p>Thank you for your purchase!</p>;
  }

  return (
    <div>
      <h2>Checkout: {product.name}</h2>
      <TrailsWidget
        mode="pay"
        destinationChainId={8453}
        destinationTokenAddress="0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913"
        destinationAmount={product.priceUSDC}
        destinationRecipient={process.env.NEXT_PUBLIC_MERCHANT_ADDRESS!}
        onSuccess={(receipt) => {
          setStatus('success');
          // Call your backend to confirm order
          fetch('/api/confirm-order', {
            method: 'POST',
            body: JSON.stringify({
              productId: product.id,
              intentId: receipt.intentId,
            }),
          });
        }}
        onError={(error) => {
          console.error('Payment failed:', error);
          setStatus('idle');
        }}
      />
    </div>
  );
}
```


## [Inlined Source Files]

### .claude-plugin/plugin.json

```json
{
  "name": "trails",
  "slug": "trails",
  "displayName": "Trails",
  "version": "1.0.0",
  "description": "Integrate Trails cross-chain infrastructure — Widget, Headless SDK, or Direct API",
  "owner": {
    "name": "0xtrails",
    "email": "jlawton@polygon.technology"
  },
  "homepage": "https://trails.build",
  "repository": "https://github.com/0xtrails/skills",
  "license": "MIT",
  "keywords": [
    "trails",
    "cross-chain",
    "swap",
    "bridge",
    "defi",
    "web3",
    "payments"
  ],
  "skills": [
    {
      "name": "trails",
      "slug": "trails",
      "displayName": "Trails",
      "path": "SKILL.md",
      "description": "Complete Trails integration assistant"
    }
  ]
}
```

### _meta.json

```json
{
  "owner": "jameslawton",
  "slug": "trails",
  "displayName": "Trails - pay with any token from any chain",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770033372324,
    "commit": "https://github.com/clawdbot/skills/commit/47cb76fd9ca939ca7d2908b549ae84f572472251"
  },
  "history": []
}
```

### snippets/calldata-viem.ts

```typescript
/**
 * Calldata Encoding with viem
 *
 * How to encode function calls for destination contract execution.
 * Used with Fund/Earn modes when you need to call a contract after bridging.
 *
 * NOTE: This is a utility snippet. To use Trails with calldata:
 * 1. Get your API key from https://dashboard.trails.build
 * 2. Install @0xtrails/trails (Widget/Headless) or @0xtrails/trails-api (Direct API)
 * 3. Use these encoding functions to generate calldata for your intents
 */

import { encodeFunctionData, decodeFunctionData, parseAbi } from 'viem';

// ============================================
// 1. PLACEHOLDER CONSTANT
// ============================================

/**
 * The placeholder amount that Trails replaces with the actual output.
 * Use this in EXACT_INPUT flows (Fund/Earn) where you don't know
 * the final amount until execution.
 */
export const PLACEHOLDER_AMOUNT = BigInt(
  '0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff'
);

// ============================================
// 2. BASIC ENCODING
// ============================================

const vaultAbi = [
  {
    name: 'deposit',
    type: 'function',
    inputs: [
      { name: 'amount', type: 'uint256' },
      { name: 'receiver', type: 'address' },
    ],
    outputs: [{ name: 'shares', type: 'uint256' }],
  },
] as const;

export function encodeVaultDeposit(receiver: `0x${string}`): `0x${string}` {
  return encodeFunctionData({
    abi: vaultAbi,
    functionName: 'deposit',
    args: [PLACEHOLDER_AMOUNT, receiver],
  });
}

// Usage:
// const calldata = encodeVaultDeposit('0xUserAddress');

// ============================================
// 3. ERC-4626 VAULT
// ============================================

const erc4626Abi = [
  {
    name: 'deposit',
    type: 'function',
    inputs: [
      { name: 'assets', type: 'uint256' },
      { name: 'receiver', type: 'address' },
    ],
    outputs: [{ name: 'shares', type: 'uint256' }],
  },
  {
    name: 'mint',
    type: 'function',
    inputs: [
      { name: 'shares', type: 'uint256' },
      { name: 'receiver', type: 'address' },
    ],
    outputs: [{ name: 'assets', type: 'uint256' }],
  },
  {
    name: 'withdraw',
    type: 'function',
    inputs: [
      { name: 'assets', type: 'uint256' },
      { name: 'receiver', type: 'address' },
      { name: 'owner', type: 'address' },
    ],
    outputs: [{ name: 'shares', type: 'uint256' }],
  },
  {
    name: 'redeem',
    type: 'function',
    inputs: [
      { name: 'shares', type: 'uint256' },
      { name: 'receiver', type: 'address' },
      { name: 'owner', type: 'address' },
    ],
    outputs: [{ name: 'assets', type: 'uint256' }],
  },
] as const;

export function encodeERC4626Deposit(receiver: `0x${string}`): `0x${string}` {
  return encodeFunctionData({
    abi: erc4626Abi,
    functionName: 'deposit',
    args: [PLACEHOLDER_AMOUNT, receiver],
  });
}

// ============================================
// 4. STAKING CONTRACT
// ============================================

const stakingAbi = [
  {
    name: 'stake',
    type: 'function',
    inputs: [{ name: 'amount', type: 'uint256' }],
    outputs: [],
  },
  {
    name: 'stakeFor',
    type: 'function',
    inputs: [
      { name: 'amount', type: 'uint256' },
      { name: 'beneficiary', type: 'address' },
    ],
    outputs: [],
  },
] as const;

export function encodeStake(): `0x${string}` {
  return encodeFunctionData({
    abi: stakingAbi,
    functionName: 'stake',
    args: [PLACEHOLDER_AMOUNT],
  });
}

export function encodeStakeFor(beneficiary: `0x${string}`): `0x${string}` {
  return encodeFunctionData({
    abi: stakingAbi,
    functionName: 'stakeFor',
    args: [PLACEHOLDER_AMOUNT, beneficiary],
  });
}

// ============================================
// 5. LIQUIDITY POOL
// ============================================

const lpAbi = [
  {
    name: 'addLiquidity',
    type: 'function',
    inputs: [
      { name: 'tokenAmount', type: 'uint256' },
      { name: 'minLpTokens', type: 'uint256' },
      { name: 'deadline', type: 'uint256' },
    ],
    outputs: [{ name: 'lpTokens', type: 'uint256' }],
  },
] as const;

export function encodeAddLiquidity(
  minLpTokens: bigint = BigInt(0),
  deadlineSeconds: number = 3600
): `0x${string}` {
  const deadline = BigInt(Math.floor(Date.now() / 1000) + deadlineSeconds);

  return encodeFunctionData({
    abi: lpAbi,
    functionName: 'addLiquidity',
    args: [PLACEHOLDER_AMOUNT, minLpTokens, deadline],
  });
}

// ============================================
// 6. GENERIC ENCODER (User-provided ABI)
// ============================================

interface EncodeFunctionParams {
  abiJson: string | readonly unknown[];
  functionName: string;
  args: unknown[];
  usePlaceholderAt?: number; // Index of arg to replace with placeholder
}

export function encodeGenericCall({
  abiJson,
  functionName,
  args,
  usePlaceholderAt,
}: EncodeFunctionParams): `0x${string}` {
  // Parse ABI if string
  const abi =
    typeof abiJson === 'string'
      ? (JSON.parse(abiJson) as readonly unknown[])
      : abiJson;

  // Replace arg with placeholder if specified
  const finalArgs = [...args];
  if (usePlaceholderAt !== undefined) {
    finalArgs[usePlaceholderAt] = PLACEHOLDER_AMOUNT;
  }

  return encodeFunctionData({
    abi: abi as readonly unknown[],
    functionName,
    args: finalArgs,
  });
}

// Usage:
// const calldata = encodeGenericCall({
//   abiJson: '[{"name":"deposit","type":"function","inputs":[{"name":"amount","type":"uint256"}]}]',
//   functionName: 'deposit',
//   args: ['0'], // Will be replaced
//   usePlaceholderAt: 0,
// });

// ============================================
// 7. USING parseAbi (String ABI)
// ============================================

export function encodeFromSignature(
  functionSignature: string,
  args: readonly unknown[]
): `0x${string}` {
  // Parse a human-readable ABI signature
  const abi = parseAbi([functionSignature]);

  // Extract function name from signature
  const match = functionSignature.match(/function\s+(\w+)/);
  if (!match) throw new Error('Invalid function signature');
  const functionName = match[1];

  return encodeFunctionData({
    abi,
    functionName,
    args,
  });
}

// Usage:
// const calldata = encodeFromSignature(
//   'function deposit(uint256 amount, address receiver)',
//   [PLACEHOLDER_AMOUNT, '0xUserAddress']
// );

// ============================================
// 8. DECODING (For Debugging)
// ============================================

export function decodeCalldata(
  abi: readonly unknown[],
  data: `0x${string}`
): { functionName: string; args: readonly unknown[] } {
  return decodeFunctionData({
    abi,
    data,
  });
}

// Usage:
// const decoded = decodeCalldata(vaultAbi, calldata);
// console.log('Function:', decoded.functionName);
// console.log('Args:', decoded.args);

// ============================================
// 9. PRACTICAL EXAMPLES
// ============================================

// Example: Aave V3 Supply
const aaveV3Abi = [
  {
    name: 'supply',
    type: 'function',
    inputs: [
      { name: 'asset', type: 'address' },
      { name: 'amount', type: 'uint256' },
      { name: 'onBehalfOf', type: 'address' },
      { name: 'referralCode', type: 'uint16' },
    ],
    outputs: [],
  },
] as const;

export function encodeAaveSupply(
  asset: `0x${string}`,
  onBehalfOf: `0x${string}`,
  referralCode: number = 0
): `0x${string}` {
  return encodeFunctionData({
    abi: aaveV3Abi,
    functionName: 'supply',
    args: [asset, PLACEHOLDER_AMOUNT, onBehalfOf, referralCode],
  });
}

// Example: Compound V3 Supply
const compoundV3Abi = [
  {
    name: 'supply',
    type: 'function',
    inputs: [
      { name: 'asset', type: 'address' },
      { name: 'amount', type: 'uint256' },
    ],
    outputs: [],
  },
] as const;

export function encodeCompoundSupply(asset: `0x${string}`): `0x${string}` {
  return encodeFunctionData({
    abi: compoundV3Abi,
    functionName: 'supply',
    args: [asset, PLACEHOLDER_AMOUNT],
  });
}

// Example: Uniswap V3 exactInputSingle
const uniswapV3Abi = [
  {
    name: 'exactInputSingle',
    type: 'function',
    inputs: [
      {
        name: 'params',
        type: 'tuple',
        components: [
          { name: 'tokenIn', type: 'address' },
          { name: 'tokenOut', type: 'address' },
          { name: 'fee', type: 'uint24' },
          { name: 'recipient', type: 'address' },
          { name: 'deadline', type: 'uint256' },
          { name: 'amountIn', type: 'uint256' },
          { name: 'amountOutMinimum', type: 'uint256' },
          { name: 'sqrtPriceLimitX96', type: 'uint160' },
        ],
      },
    ],
    outputs: [{ name: 'amountOut', type: 'uint256' }],
  },
] as const;

export function encodeUniswapExactInputSingle(params: {
  tokenIn: `0x${string}`;
  tokenOut: `0x${string}`;
  fee: number;
  recipient: `0x${string}`;
  amountOutMinimum: bigint;
}): `0x${string}` {
  const deadline = BigInt(Math.floor(Date.now() / 1000) + 3600);

  return encodeFunctionData({
    abi: uniswapV3Abi,
    functionName: 'exactInputSingle',
    args: [
      {
        tokenIn: params.tokenIn,
        tokenOut: params.tokenOut,
        fee: params.fee,
        recipient: params.recipient,
        deadline,
        amountIn: PLACEHOLDER_AMOUNT,
        amountOutMinimum: params.amountOutMinimum,
        sqrtPriceLimitX96: BigInt(0),
      },
    ],
  });
}

// ============================================
// 10. VALIDATION HELPERS
// ============================================

export function isValidCalldata(data: string): boolean {
  // Basic validation: must be hex, start with 0x, and have at least function selector (4 bytes)
  return /^0x[a-fA-F0-9]{8,}$/.test(data);
}

export function getFunctionSelector(data: `0x${string}`): string {
  // First 4 bytes (8 hex chars) after 0x
  return data.slice(0, 10);
}

// Example selectors for common functions
export const KNOWN_SELECTORS = {
  // ERC-4626
  'deposit(uint256,address)': '0x6e553f65',
  'mint(uint256,address)': '0x94bf804d',
  'withdraw(uint256,address,address)': '0xb460af94',
  'redeem(uint256,address,address)': '0xba087652',

  // Common staking
  'stake(uint256)': '0xa694fc3a',

  // Aave V3
  'supply(address,uint256,address,uint16)': '0x617ba037',
} as const;
```

### snippets/node-api.ts

```typescript
/**
 * Trails Direct API Integration - Node.js / Server-side
 *
 * Full control over the Quote → Commit → Execute → Wait flow.
 * Use for backends, automation, and non-React applications.
 *
 * SETUP:
 * 1. Get your API key from https://dashboard.trails.build
 * 2. Install: npm install @0xtrails/trails-api (or pnpm/yarn)
 * 3. Set TRAILS_API_KEY in your environment variables
 */

import { TrailsAPI, TrailsError } from '@0xtrails/trails-api';

// ============================================
// 1. INITIALIZE CLIENT
// ============================================

const trails = new TrailsAPI({
  apiKey: process.env.TRAILS_API_KEY!,
  // Optional: custom endpoint
  // baseUrl: 'https://api.trails.build',
});

// ============================================
// 2. FULL INTENT FLOW
// ============================================

async function executeIntent() {
  // 1. QUOTE - Get pricing and route
  const quote = await trails.quoteIntent({
    sourceChainId: 1, // Ethereum
    sourceTokenAddress: '0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48', // USDC
    destinationChainId: 8453, // Base
    destinationTokenAddress: '0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913', // USDC
    amount: '1000000000', // 1000 USDC (6 decimals)
    tradeType: 'EXACT_INPUT',
    userAddress: '0xUserWalletAddress',
  });

  console.log('Quote ID:', quote.quoteId);
  console.log('Estimated output:', quote.estimatedOutput);
  console.log('Expires at:', quote.expiresAt);

  // 2. COMMIT - Lock the quote and create intent
  const intent = await trails.commitIntent({
    quoteId: quote.quoteId,
  });

  console.log('Intent ID:', intent.intentId);
  console.log('Status:', intent.status);

  // 3. EXECUTE - Trigger the cross-chain flow
  const execution = await trails.executeIntent({
    intentId: intent.intentId,
    signature: '0x...', // User's signature (implement your signing logic)
  });

  console.log('Execution started:', execution.transactionHash);

  // 4. WAIT - Poll for completion
  const receipt = await trails.waitIntentReceipt({
    intentId: intent.intentId,
    timeout: 120000, // 2 minutes
    pollInterval: 3000, // Check every 3 seconds
  });

  console.log('Intent complete!');
  console.log('Final status:', receipt.status);
  console.log('Destination tx:', receipt.destinationTransactionHash);

  return receipt;
}

// ============================================
// 3. RAW FETCH API (For AI Agents & Universal Clients)
// Use when you don't want npm dependencies or need direct HTTP access
// ============================================

const TRAILS_API_URL = 'https://api.trails.build';
const fetchHeaders = {
  'Content-Type': 'application/json',
  'Authorization': `Bearer ${process.env.TRAILS_API_KEY}`,
};

// Quote via fetch
async function fetchQuote(params: {
  sourceChainId: number;
  sourceTokenAddress: string;
  destinationChainId: number;
  destinationTokenAddress: string;
  amount: string;
  tradeType: 'EXACT_INPUT' | 'EXACT_OUTPUT';
  userAddress: string;
}) {
  const response = await fetch(`${TRAILS_API_URL}/quote`, {
    method: 'POST',
    headers: fetchHeaders,
    body: JSON.stringify(params),
  });
  
  if (!response.ok) {
    const error = await response.json();
    throw new Error(`Quote failed: ${error.message || response.statusText}`);
  }
  
  return response.json();
}

// Commit via fetch
async function fetchCommitIntent(quoteId: string) {
  const response = await fetch(`${TRAILS_API_URL}/intent/commit`, {
    method: 'POST',
    headers: fetchHeaders,
    body: JSON.stringify({ quoteId }),
  });
  
  if (!response.ok) {
    const error = await response.json();
    throw new Error(`Commit failed: ${error.message || response.statusText}`);
  }
  
  return response.json();
}

// Execute via fetch
async function fetchExecuteIntent(intentId: string, signature: string) {
  const response = await fetch(`${TRAILS_API_URL}/intent/execute`, {
    method: 'POST',
    headers: fetchHeaders,
    body: JSON.stringify({ intentId, signature }),
  });
  
  if (!response.ok) {
    const error = await response.json();
    throw new Error(`Execute failed: ${error.message || response.statusText}`);
  }
  
  return response.json();
}

// Get status via fetch
async function fetchIntentStatus(intentId: string) {
  const response = await fetch(`${TRAILS_API_URL}/intent/${intentId}`, {
    method: 'GET',
    headers: fetchHeaders,
  });
  
  if (!response.ok) {
    const error = await response.json();
    throw new Error(`Status check failed: ${error.message || response.statusText}`);
  }
  
  return response.json();
}

// Wait for completion helper
async function waitForIntentCompletion(intentId: string, timeoutMs = 120000) {
  const startTime = Date.now();
  const pollInterval = 3000;
  
  while (Date.now() - startTime < timeoutMs) {
    const status = await fetchIntentStatus(intentId);
    
    if (status.status === 'COMPLETED') {
      return status;
    }
    
    if (status.status === 'FAILED') {
      throw new Error(`Intent failed: ${status.error || 'Unknown error'}`);
    }
    
    // Wait before next poll
    await new Promise(resolve => setTimeout(resolve, pollInterval));
  }
  
  throw new Error('Intent timed out');
}

// Complete raw fetch example
async function executeIntentWithFetch() {
  try {
    // 1. Get quote
    console.log('Getting quote...');
    const quote = await fetchQuote({
      sourceChainId: 1,
      sourceTokenAddress: '0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48',
      destinationChainId: 8453,
      destinationTokenAddress: '0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913',
      amount: '1000000000',
      tradeType: 'EXACT_INPUT',
      userAddress: '0xYourAddress',
    });
    console.log('Quote received:', quote.quoteId);

    // 2. Commit intent
    console.log('Committing intent...');
    const intent = await fetchCommitIntent(quote.quoteId);
    console.log('Intent created:', intent.intentId);

    // 3. Execute (requires user signature)
    console.log('Executing intent...');
    const userSignature = '0x...'; // Implement your signing logic
    const execution = await fetchExecuteIntent(intent.intentId, userSignature);
    console.log('Execution started:', execution.transactionHash);

    // 4. Wait for completion
    console.log('Waiting for completion...');
    const result = await waitForIntentCompletion(intent.intentId);
    console.log('Transfer complete!');
    console.log('Destination tx:', result.destinationTransactionHash);

    return result;
  } catch (error) {
    console.error('Transfer failed:', error);
    throw error;
  }
}

// ============================================
// 4. QUOTE WITH CALLDATA (Contract Execution)
// ============================================

import { encodeFunctionData } from 'viem';

const VAULT_ABI = [
  {
    name: 'deposit',
    type: 'function',
    inputs: [
      { name: 'amount', type: 'uint256' },
      { name: 'receiver', type: 'address' },
    ],
    outputs: [],
  },
] as const;

const PLACEHOLDER_AMOUNT = BigInt(
  '0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff'
);

async function quoteVaultDeposit(vaultAddress: string, userAddress: string) {
  const calldata = encodeFunctionData({
    abi: VAULT_ABI,
    functionName: 'deposit',
    args: [PLACEHOLDER_AMOUNT, userAddress as `0x${string}`],
  });

  const quote = await trails.quoteIntent({
    sourceChainId: 1,
    sourceTokenAddress: '0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48',
    destinationChainId: 42161,
    destinationTokenAddress: '0xaf88d065e77c8cC2239327C5EDb3A432268e5831',
    amount: '1000000000', // Input amount
    tradeType: 'EXACT_INPUT', // Fund-style: user picks input
    userAddress,
    destinationRecipient: vaultAddress,
    destinationCalldata: calldata,
  });

  return quote;
}

// ============================================
// 4. ERROR HANDLING
// ============================================

async function safeExecuteIntent() {
  try {
    const quote = await trails.quoteIntent({
      sourceChainId: 1,
      sourceTokenAddress: '0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48',
      destinationChainId: 8453,
      destinationTokenAddress: '0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913',
      amount: '1000000000',
      tradeType: 'EXACT_INPUT',
      userAddress: '0xUserAddress',
    });

    const intent = await trails.commitIntent({ quoteId: quote.quoteId });

    const receipt = await trails.waitIntentReceipt({
      intentId: intent.intentId,
      timeout: 120000,
    });

    return receipt;
  } catch (error) {
    if (error instanceof TrailsError) {
      console.error('Trails error:', error.code, error.message);

      switch (error.code) {
        case 'QUOTE_EXPIRED':
          console.log('Quote expired, fetching new quote...');
          break;
        case 'INSUFFICIENT_BALANCE':
          console.log('User has insufficient balance');
          break;
        case 'ROUTE_NOT_FOUND':
          console.log('No route available for this trade');
          break;
        default:
          console.log('Unknown error');
      }
    } else {
      console.error('Unexpected error:', error);
    }
    throw error;
  }
}

// ============================================
// 5. QUOTE WITH RETRY
// ============================================

interface QuoteParams {
  sourceChainId: number;
  sourceTokenAddress: string;
  destinationChainId: number;
  destinationTokenAddress: string;
  amount: string;
  tradeType: 'EXACT_INPUT' | 'EXACT_OUTPUT';
  userAddress: string;
}

async function quoteWithRetry(params: QuoteParams, maxRetries = 3) {
  for (let i = 0; i < maxRetries; i++) {
    try {
      const quote = await trails.quoteIntent(params);
      const intent = await trails.commitIntent({ quoteId: quote.quoteId });
      return intent;
    } catch (error) {
      if (
        error instanceof TrailsError &&
        error.code === 'QUOTE_EXPIRED' &&
        i < maxRetries - 1
      ) {
        console.log(`Quote expired, retrying (${i + 1}/${maxRetries})...`);
        continue;
      }
      throw error;
    }
  }
  throw new Error('Max retries exceeded');
}

// ============================================
// 6. BATCH PROCESSING
// ============================================

interface Settlement {
  recipient: string;
  amount: string;
  chainId: number;
  tokenAddress: string;
}

async function processSettlements(settlements: Settlement[]) {
  const results: Array<{
    recipient: string;
    status: 'success' | 'failed';
    intentId?: string;
    txHash?: string;
    error?: string;
  }> = [];

  for (const settlement of settlements) {
    try {
      const quote = await trails.quoteIntent({
        sourceChainId: 1,
        sourceTokenAddress: '0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48',
        destinationChainId: settlement.chainId,
        destinationTokenAddress: settlement.tokenAddress,
        amount: settlement.amount,
        tradeType: 'EXACT_OUTPUT', // Recipient gets exact amount
        userAddress: process.env.TREASURY_ADDRESS!,
        destinationRecipient: settlement.recipient,
      });

      const intent = await trails.commitIntent({ quoteId: quote.quoteId });

      await trails.executeIntent({
        intentId: intent.intentId,
        signature: await signIntent(intent), // Your signing logic
      });

      const receipt = await trails.waitIntentReceipt({
        intentId: intent.intentId,
        timeout: 300000, // 5 minutes for batch
      });

      results.push({
        recipient: settlement.recipient,
        status: 'success',
        intentId: intent.intentId,
        txHash: receipt.destinationTransactionHash,
      });
    } catch (error) {
      results.push({
        recipient: settlement.recipient,
        status: 'failed',
        error: error instanceof Error ? error.message : 'Unknown error',
      });
    }
  }

  return results;
}

// Placeholder for your signing implementation
async function signIntent(_intent: unknown): Promise<string> {
  // Implement your signing logic here
  // Could use viem, ethers, or hardware wallet
  throw new Error('Implement signIntent');
}

// ============================================
// 7. FETCH OPERATIONS
// ============================================

// Get intent by ID
async function getIntent(intentId: string) {
  return await trails.getIntent({ intentId });
}

// Get intent receipt
async function getReceipt(intentId: string) {
  return await trails.getIntentReceipt({ intentId });
}

// Search intents
async function searchUserIntents(userAddress: string) {
  return await trails.searchIntents({
    userAddress,
    status: 'COMPLETED',
    limit: 10,
    offset: 0,
  });
}

// Get user history
async function getUserHistory(userAddress: string) {
  return await trails.getIntentHistory({
    userAddress,
    limit: 20,
  });
}

// Get token prices
async function getTokenPrices() {
  return await trails.getTokenPrices({
    tokens: [
      { chainId: 1, address: '0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48' },
      { chainId: 8453, address: '0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913' },
    ],
  });
}

// ============================================
// 8. EXPRESS.JS EXAMPLE
// ============================================

import express from 'express';

const app = express();
app.use(express.json());

app.post('/api/quote', async (req, res) => {
  try {
    const quote = await trails.quoteIntent(req.body);
    res.json(quote);
  } catch (error) {
    res
      .status(400)
      .json({ error: error instanceof Error ? error.message : 'Unknown' });
  }
});

app.post('/api/execute', async (req, res) => {
  try {
    const { quoteId, signature } = req.body;

    const intent = await trails.commitIntent({ quoteId });
    await trails.executeIntent({ intentId: intent.intentId, signature });

    const receipt = await trails.waitIntentReceipt({
      intentId: intent.intentId,
      timeout: 120000,
    });

    res.json(receipt);
  } catch (error) {
    res
      .status(400)
      .json({ error: error instanceof Error ? error.message : 'Unknown' });
  }
});

app.get('/api/intent/:id', async (req, res) => {
  try {
    const intent = await trails.getIntent({ intentId: req.params.id });
    res.json(intent);
  } catch (error) {
    res
      .status(404)
      .json({ error: error instanceof Error ? error.message : 'Not found' });
  }
});

// Start server
// app.listen(3000, () => console.log('Server running on port 3000'));

export {
  executeIntent,
  quoteVaultDeposit,
  safeExecuteIntent,
  quoteWithRetry,
  processSettlements,
  getIntent,
  getReceipt,
  searchUserIntents,
  getUserHistory,
  getTokenPrices,
};
```

### snippets/react-headless.tsx

```typescript
/**
 * Trails Headless SDK Integration - React/Next.js
 *
 * Build custom UIs with Trails hooks for programmatic control.
 * Requires TrailsProvider and TrailsHookModal.
 *
 * SETUP:
 * 1. Get your API key from https://dashboard.trails.build
 * 2. Install: npm install @0xtrails/trails (or pnpm/yarn)
 * 3. Set NEXT_PUBLIC_TRAILS_API_KEY in your environment variables
 */

// ============================================
// 1. PROVIDER SETUP (Required for headless)
// ============================================

'use client';

import { WagmiProvider, createConfig, http } from 'wagmi';
import { mainnet, base, arbitrum } from 'wagmi/chains';
import { QueryClient, QueryClientProvider } from '@tanstack/react-query';
import { TrailsProvider, TrailsHookModal } from '@0xtrails/trails';
import { injected, walletConnect } from 'wagmi/connectors';

const wagmiConfig = createConfig({
  chains: [mainnet, base, arbitrum],
  connectors: [
    injected(),
    walletConnect({ projectId: process.env.NEXT_PUBLIC_WC_PROJECT_ID! }),
  ],
  transports: {
    [mainnet.id]: http(),
    [base.id]: http(),
    [arbitrum.id]: http(),
  },
});

const queryClient = new QueryClient();

export function Providers({ children }: { children: React.ReactNode }) {
  return (
    <WagmiProvider config={wagmiConfig}>
      <QueryClientProvider client={queryClient}>
        <TrailsProvider trailsApiKey={process.env.NEXT_PUBLIC_TRAILS_API_KEY!}>
          {/* IMPORTANT: TrailsHookModal is REQUIRED for headless hooks */}
          <TrailsHookModal />
          {children}
        </TrailsProvider>
      </QueryClientProvider>
    </WagmiProvider>
  );
}

// ============================================
// 2. BASIC SEND TRANSACTION
// ============================================

import { useQuote } from '@0xtrails/trails';

export function SendButton() {
  const { quote, isPending, isSuccess, isError, error } = useQuote({
    destinationChainId: 8453,
    destinationTokenAddress: '0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913',
    destinationAmount: '10000000', // 10 USDC
    destinationRecipient: '0xRecipientAddress',
  });

  return (
    <div>
      <button disabled={isPending || isSuccess}>
        {isPending ? 'Processing...' : isSuccess ? 'Sent!' : 'Send 10 USDC'}
      </button>
      {isSuccess && <p>Success! Intent ID: {quote?.intentId}</p>}
      {isError && <p>Error: {error?.message}</p>}
    </div>
  );
}

// ============================================
// 3. CHAIN DISCOVERY
// ============================================

import { useSupportedChains } from '@0xtrails/trails';

export function ChainSelector({
  value,
  onChange,
}: {
  value: number;
  onChange: (chainId: number) => void;
}) {
  const { data: chains, isLoading, error } = useSupportedChains();

  if (isLoading) return <p>Loading chains...</p>;
  if (error) return <p>Error loading chains</p>;

  return (
    <select value={value} onChange={(e) => onChange(Number(e.target.value))}>
      {chains?.map((chain) => (
        <option key={chain.chainId} value={chain.chainId}>
          {chain.name}
        </option>
      ))}
    </select>
  );
}

// ============================================
// 4. TOKEN DISCOVERY
// ============================================

import { useSupportedTokens } from '@0xtrails/trails';

export function TokenSelector({
  chainId,
  value,
  onChange,
}: {
  chainId: number;
  value: string;
  onChange: (address: string) => void;
}) {
  const { data: tokens, isLoading } = useSupportedTokens({ chainId });

  if (isLoading) return <p>Loading tokens...</p>;

  return (
    <select value={value} onChange={(e) => onChange(e.target.value)}>
      <option value="">Select token</option>
      {tokens?.map((token) => (
        <option key={token.address} value={token.address}>
          {token.symbol} - {token.name}
        </option>
      ))}
    </select>
  );
}

// ============================================
// 5. FULL CUSTOM SWAP UI
// ============================================

import { useState } from 'react';
import { useAccount } from 'wagmi';
import { parseUnits } from 'viem';

export function CustomSwapUI() {
  const { address } = useAccount();
  const { data: chains } = useSupportedChains();

  const [sourceChain, setSourceChain] = useState<number>(1);
  const [destChain, setDestChain] = useState<number>(8453);
  const [amount, setAmount] = useState('');
  const [selectedToken, setSelectedToken] = useState('');

  const { data: destTokens } = useSupportedTokens({ chainId: destChain });

  const token = destTokens?.find((t) => t.address === selectedToken);
  const parsedAmount = amount && token ? parseUnits(amount, token.decimals ?? 18) : undefined;

  const { quote, isPending, isSuccess, error } = useQuote(
    parsedAmount && selectedToken && address
      ? {
          destinationChainId: destChain,
          destinationTokenAddress: selectedToken,
          destinationAmount: parsedAmount.toString(),
          destinationRecipient: address,
        }
      : null
  );

  return (
    <div className="swap-container">
      <h2>Cross-Chain Swap</h2>

      <label>
        From Chain:
        <select
          value={sourceChain}
          onChange={(e) => setSourceChain(Number(e.target.value))}
        >
          {chains?.map((c) => (
            <option key={c.chainId} value={c.chainId}>
              {c.name}
            </option>
          ))}
        </select>
      </label>

      <label>
        To Chain:
        <select
          value={destChain}
          onChange={(e) => setDestChain(Number(e.target.value))}
        >
          {chains?.map((c) => (
            <option key={c.chainId} value={c.chainId}>
              {c.name}
            </option>
          ))}
        </select>
      </label>

      <label>
        Receive Token:
        <select
          value={selectedToken}
          onChange={(e) => setSelectedToken(e.target.value)}
        >
          <option value="">Select token</option>
          {destTokens?.map((t) => (
            <option key={t.address} value={t.address}>
              {t.symbol}
            </option>
          ))}
        </select>
      </label>

      <label>
        Amount:
        <input
          type="text"
          value={amount}
          onChange={(e) => setAmount(e.target.value)}
          placeholder="0.0"
        />
      </label>

      <button disabled={isPending || isSuccess}>
        {isPending ? 'Swapping...' : isSuccess ? 'Complete!' : 'Swap'}
      </button>

      {isSuccess && <p>Swap successful!</p>}
      {error && <p>Error: {error.message}</p>}
      {error && <p>Error: {error.message}</p>}
    </div>
  );
}

// ============================================
// 6. WITH CALLDATA (Vault Deposit)
// ============================================

import { encodeFunctionData } from 'viem';

const VAULT_ABI = [
  {
    name: 'deposit',
    type: 'function',
    inputs: [
      { name: 'amount', type: 'uint256' },
      { name: 'receiver', type: 'address' },
    ],
    outputs: [],
  },
] as const;

// Placeholder for EXACT_INPUT flows
const PLACEHOLDER_AMOUNT = BigInt(
  '0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff'
);

export function VaultDeposit({
  vaultAddress,
  userAddress,
}: {
  vaultAddress: `0x${string}`;
  userAddress: `0x${string}`;
}) {
  const [amount, setAmount] = useState('');

  const calldata = amount
    ? encodeFunctionData({
        abi: VAULT_ABI,
        functionName: 'deposit',
        args: [PLACEHOLDER_AMOUNT, userAddress],
      })
    : undefined;

  const { quote, isPending, isSuccess } = useQuote(
    amount && calldata
      ? {
          destinationChainId: 42161,
          destinationTokenAddress: '0xaf88d065e77c8cC2239327C5EDb3A432268e5831',
          destinationRecipient: vaultAddress,
          destinationCalldata: calldata,
          sourceAmount: parseUnits(amount, 6).toString(), // USDC has 6 decimals
        }
      : null
  );

  return (
    <div>
      <h3>Deposit to Vault</h3>
      <input
        type="text"
        value={amount}
        onChange={(e) => setAmount(e.target.value)}
        placeholder="Amount (USDC)"
      />
      <button disabled={isPending || isSuccess}>
        {isPending ? 'Depositing...' : isSuccess ? 'Complete!' : 'Deposit'}
      </button>
      {isSuccess && <p>Deposit successful!</p>}
    </div>
  );
}

// ============================================
// 7. INTENT HISTORY
// ============================================

import { useIntentHistory } from '@0xtrails/trails';

export function TransactionHistory() {
  const { address } = useAccount();
  const { data: history, isLoading } = useIntentHistory({
    address: address ?? undefined,
  });

  if (!address) return <p>Connect wallet to view history</p>;
  if (isLoading) return <p>Loading history...</p>;

  return (
    <div>
      <h3>Transaction History</h3>
      <ul>
        {history?.intents.map((intent) => (
          <li key={intent.intentId}>
            <strong>{intent.status}</strong> —{' '}
            {intent.sourceAmount} {intent.sourceToken.symbol} →{' '}
            {intent.destinationAmount} {intent.destinationToken.symbol}
          </li>
        ))}
      </ul>
    </div>
  );
}

// ============================================
// 8. ERROR HANDLING PATTERN
// ============================================

export function RobustSendButton() {
  const { quote, isPending, isSuccess, error, refetch } = useQuote({
    destinationChainId: 8453,
    destinationTokenAddress: '0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913',
    destinationAmount: '10000000',
    destinationRecipient: '0xRecipientAddress',
  });

  return (
    <div>
      <button disabled={isPending || isSuccess}>
        {isPending ? 'Sending...' : isSuccess ? 'Sent!' : 'Send'}
      </button>
      {error && (
        <div>
          <p>Error: {error.message}</p>
          <button onClick={() => refetch()}>Try Again</button>
        </div>
      )}
      {isSuccess && <p>Transaction complete!</p>}
    </div>
  );
}
```

### snippets/react-widget.tsx

```typescript
/**
 * Trails Widget Integration - React/Next.js
 *
 * This snippet shows how to integrate the Trails Widget for
 * drop-in Pay, Swap, Fund, or Earn flows.
 *
 * SETUP:
 * 1. Get your API key from https://dashboard.trails.build
 * 2. Install: npm install @0xtrails/trails (or pnpm/yarn)
 * 3. Set NEXT_PUBLIC_TRAILS_API_KEY in your environment variables
 */

// ============================================
// 1. PROVIDER SETUP (app/providers.tsx)
// ============================================

'use client';

import { WagmiProvider, createConfig, http } from 'wagmi';
import { mainnet, base, arbitrum } from 'wagmi/chains';
import { QueryClient, QueryClientProvider } from '@tanstack/react-query';
import { TrailsProvider } from '@0xtrails/trails';
import { injected, walletConnect } from 'wagmi/connectors';

const wagmiConfig = createConfig({
  chains: [mainnet, base, arbitrum],
  connectors: [
    injected(),
    walletConnect({ projectId: process.env.NEXT_PUBLIC_WC_PROJECT_ID! }),
  ],
  transports: {
    [mainnet.id]: http(),
    [base.id]: http(),
    [arbitrum.id]: http(),
  },
});

const queryClient = new QueryClient();

export function Providers({ children }: { children: React.ReactNode }) {
  return (
    <WagmiProvider config={wagmiConfig}>
      <QueryClientProvider client={queryClient}>
        <TrailsProvider trailsApiKey={process.env.NEXT_PUBLIC_TRAILS_API_KEY!}>
          {children}
        </TrailsProvider>
      </QueryClientProvider>
    </WagmiProvider>
  );
}

// ============================================
// 2. PAY MODE - Exact output for payments
// ============================================

import { TrailsWidget } from '@0xtrails/trails';

export function PaymentWidget() {
  return (
    <TrailsWidget
      mode="pay"
      destinationChainId={8453} // Base
      destinationTokenAddress="0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913" // USDC
      destinationAmount="10000000" // 10 USDC (6 decimals)
      destinationRecipient="0xYourMerchantAddress"
      onSuccess={(receipt) => {
        console.log('Payment successful:', receipt.intentId);
      }}
      onError={(error) => {
        console.error('Payment failed:', error);
      }}
    />
  );
}

// ============================================
// 3. SWAP MODE - Token exchange
// ============================================

export function SwapWidget() {
  return (
    <TrailsWidget
      mode="swap"
      destinationChainId={42161} // Arbitrum
      destinationTokenAddress="0xaf88d065e77c8cC2239327C5EDb3A432268e5831" // USDC
    />
  );
}

// ============================================
// 4. FUND MODE - Input-driven deposits
// ============================================

export function FundWidget() {
  return (
    <TrailsWidget
      mode="fund"
      destinationChainId={42161}
      destinationTokenAddress="0xaf88d065e77c8cC2239327C5EDb3A432268e5831"
      destinationRecipient="0xVaultContractAddress"
    />
  );
}

// ============================================
// 5. FUND MODE WITH CALLDATA - Contract execution
// ============================================

import { encodeFunctionData } from 'viem';

const VAULT_ABI = [
  {
    name: 'deposit',
    type: 'function',
    inputs: [
      { name: 'amount', type: 'uint256' },
      { name: 'receiver', type: 'address' },
    ],
    outputs: [],
  },
] as const;

// Placeholder amount - Trails replaces with actual output
const PLACEHOLDER_AMOUNT = BigInt(
  '0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff'
);

export function VaultDepositWidget({ userAddress }: { userAddress: `0x${string}` }) {
  const calldata = encodeFunctionData({
    abi: VAULT_ABI,
    functionName: 'deposit',
    args: [PLACEHOLDER_AMOUNT, userAddress],
  });

  return (
    <TrailsWidget
      mode="fund"
      destinationChainId={42161}
      destinationTokenAddress="0xaf88d065e77c8cC2239327C5EDb3A432268e5831"
      destinationRecipient="0xVaultContractAddress"
      destinationCalldata={calldata}
    />
  );
}

// ============================================
// 6. THEMING
// ============================================

export function ThemedWidget() {
  return (
    <TrailsWidget
      mode="swap"
      style={
        {
          '--trails-primary': '#6366f1',
          '--trails-background': '#0f0f0f',
          '--trails-surface': '#1a1a1a',
          '--trails-text': '#ffffff',
          '--trails-border-radius': '12px',
        } as React.CSSProperties
      }
    />
  );
}

// ============================================
// 7. FULL CHECKOUT EXAMPLE
// ============================================

import { useState } from 'react';
import { useAccount } from 'wagmi';

interface Product {
  id: string;
  name: string;
  priceUSDC: string;
}

export function Checkout({ product }: { product: Product }) {
  const { isConnected } = useAccount();
  const [status, setStatus] = useState<'idle' | 'paying' | 'success'>('idle');

  if (!isConnected) {
    return <p>Please connect your wallet to checkout.</p>;
  }

  if (status === 'success') {
    return <p>Thank you for your purchase!</p>;
  }

  return (
    <div>
      <h2>Checkout: {product.name}</h2>
      <TrailsWidget
        mode="pay"
        destinationChainId={8453}
        destinationTokenAddress="0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913"
        destinationAmount={product.priceUSDC}
        destinationRecipient={process.env.NEXT_PUBLIC_MERCHANT_ADDRESS!}
        onSuccess={(receipt) => {
          setStatus('success');
          fetch('/api/confirm-order', {
            method: 'POST',
            body: JSON.stringify({
              productId: product.id,
              intentId: receipt.intentId,
            }),
          });
        }}
        onError={(error) => {
          console.error('Payment failed:', error);
          setStatus('idle');
        }}
      />
    </div>
  );
}
```

