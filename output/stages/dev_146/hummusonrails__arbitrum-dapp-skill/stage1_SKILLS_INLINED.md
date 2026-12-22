---
name: arbitrum-dapp-skill
description: Opinionated guide for building dApps on Arbitrum using Stylus (Rust) and/or Solidity. Covers local devnode setup, contract development, testing, deployment, and React frontend integration with viem. Use when starting a new Arbitrum project, writing Stylus or Solidity contracts, deploying to Arbitrum, or building a frontend that interacts with Arbitrum contracts.
---

# Arbitrum dApp Development

## Stack

| Layer | Tool | Notes |
|-------|------|-------|
| Smart contracts (Rust) | `stylus-sdk` v0.10+ | Compiled to WASM, runs on Stylus VM |
| Smart contracts (Solidity) | Solidity 0.8.x + Foundry | Standard EVM path on Arbitrum |
| Local node | `nitro-devnode` | Docker-based local Arbitrum chain |
| Contract CLI | `cargo-stylus` | Check, deploy, export-abi for Stylus |
| Contract toolchain | Foundry (`forge`, `cast`, `anvil`) | Build, test, deploy, interact for Solidity |
| Frontend | React / Next.js + viem + wagmi | viem for all chain interaction |
| Package manager | pnpm | Workspace-friendly, fast |

## Decision Flow

When starting a new contract:

1. **Need max performance / lower gas?** → Stylus Rust. See `references/stylus-rust-contracts.md`.
2. **Need broad tooling compatibility / rapid prototyping?** → Solidity. See `references/solidity-contracts.md`.
3. **Hybrid?** → Use both. Stylus and Solidity contracts are fully interoperable on Arbitrum.

## Project Scaffolding

### Monorepo layout (recommended)

```
my-arbitrum-dapp/
├── apps/
│   ├── frontend/            # React / Next.js app
│   ├── contracts-stylus/    # Rust Stylus contracts
│   ├── contracts-solidity/  # Foundry Solidity contracts
│   └── nitro-devnode/       # Local dev chain (git submodule)
├── pnpm-workspace.yaml
└── package.json
```

### Bootstrap steps

```bash
# 1. Create workspace
mkdir my-arbitrum-dapp && cd my-arbitrum-dapp
pnpm init
printf "packages:\n  - 'apps/*'\n" > pnpm-workspace.yaml

# 2. Local devnode
git clone https://github.com/OffchainLabs/nitro-devnode.git apps/nitro-devnode
cd apps/nitro-devnode && ./run-dev-node.sh && cd ../..

# 3a. Stylus contract
cargo stylus new apps/contracts-stylus

# 3b. Solidity contract
cd apps && forge init contracts-solidity && cd ..

# 4. Frontend
pnpm create next-app apps/frontend --typescript
cd apps/frontend
pnpm add viem wagmi @tanstack/react-query
```

## Core Workflow

### Stylus Rust

```bash
# Validate
cargo stylus check --endpoint http://localhost:8547

# Deploy (uses the nitro-devnode pre-funded deployer account)
cargo stylus deploy \
  --endpoint http://localhost:8547 \
  --private-key $PRIVATE_KEY

# Export ABI for frontend consumption
cargo stylus export-abi
```

### Solidity (Foundry)

```bash
# Build
forge build

# Test
forge test

# Deploy locally (uses the nitro-devnode pre-funded deployer account)
forge script script/Deploy.s.sol --rpc-url http://localhost:8547 --broadcast \
  --private-key $PRIVATE_KEY
```

> **Note:** The nitro-devnode ships with a pre-funded deployer account. See `references/local-devnode.md` for the default private key and address. For testnet/mainnet, use your own key via environment variables — never hardcode secrets.

### Frontend (viem + wagmi)

```typescript
import { createPublicClient, http } from "viem";
import { arbitrumSepolia } from "viem/chains";

const client = createPublicClient({
  chain: arbitrumSepolia,
  transport: http(),
});

// Read from contract
const result = await client.readContract({
  address: "0x...",
  abi: contractAbi,
  functionName: "myFunction",
});
```

See `references/frontend-integration.md` for full patterns with wagmi hooks, wallet connection, and write transactions.

## Principles

- **Always use viem** for chain interaction.
- **Test locally first** against nitro-devnode before deploying to testnet.
- **Export ABIs** from both Stylus (`cargo stylus export-abi`) and Solidity (`forge inspect`) and keep them in a shared location the frontend can import.
- **Use environment variables** for RPC URLs, contract addresses, and private keys. Never hardcode secrets.
- **Stylus contracts are EVM-compatible** — they share the same address space, storage model, and ABI encoding as Solidity contracts. Cross-contract calls work seamlessly.

## References

Load these as needed for deeper guidance:

- `references/stylus-rust-contracts.md` — Stylus SDK patterns, storage, macros, entrypoints
- `references/solidity-contracts.md` — Solidity on Arbitrum specifics and Foundry workflow
- `references/frontend-integration.md` — React + viem + wagmi patterns
- `references/local-devnode.md` — Nitro devnode setup, accounts, and debugging
- `references/deployment.md` — Deploying to testnet and mainnet
- `references/testing.md` — Testing strategies for both Stylus and Solidity

## [Additional Markdown]

### README.md

<p align="center">
  <img src=".github/banner.svg" alt="arbitrum-dapp-skill" width="100%">
</p>

<p align="center">
  <a href="https://opensource.org/licenses/MIT"><img src="https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square" alt="License: MIT"></a>
  <a href="https://www.rust-lang.org"><img src="https://img.shields.io/badge/Rust-1.81+-orange.svg?style=flat-square&logo=rust" alt="Rust"></a>
  <a href="https://soliditylang.org/"><img src="https://img.shields.io/badge/Solidity-0.8+-363636.svg?style=flat-square&logo=solidity" alt="Solidity"></a>
  <a href="https://arbitrum.io"><img src="https://img.shields.io/badge/Arbitrum-Stylus-28A0F0.svg?style=flat-square" alt="Arbitrum Stylus"></a>
  <a href="https://book.getfoundry.sh/"><img src="https://img.shields.io/badge/Built%20with-Foundry-FFDB1C.svg?style=flat-square" alt="Foundry"></a>
  <a href="http://makeapullrequest.com"><img src="https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square" alt="PRs Welcome"></a>
  <a href="https://clawhub.ai/hummusonrails/arbitrum-dapp-skill"><img src="https://img.shields.io/badge/ClawHub-arbitrum--dapp--skill-FF6B4A.svg?style=flat-square" alt="ClawHub"></a>
</p>

<p align="center">
  <strong>A <a href="https://github.com/anthropics/skills">Claude Code skill</a> for building high-performance dApps on Arbitrum with Stylus Rust and Solidity.</strong>
  <br>
  <a href="https://www.youtube.com/watch?v=vsejiaOTmJA">Demo</a> · <a href="https://hummusonrails.github.io/arbitrum-dapp-skill?ref=github-readme">Documentation</a> · <a href="#quick-start">Quick Start</a> · <a href="https://github.com/hummusonrails/arbitrum-dapp-skill/issues">Report a Bug</a>
</p>

<p align="center">
  <a href="https://www.youtube.com/watch?v=vsejiaOTmJA">
    <img src=".github/video-thumbnail.png" alt="Watch the demo on YouTube" width="600">
  </a>
</p>

## What it does

This skill gives Claude Code deep knowledge of the Arbitrum development stack so it can help you:

- **Scaffold** a monorepo with Stylus Rust contracts, Solidity contracts, and a React frontend
- **Write and test** smart contracts using the Stylus Rust SDK or Foundry
- **Run** a local Arbitrum devnode for development
- **Build** frontend interfaces with viem and wagmi
- **Deploy** contracts to Arbitrum Sepolia and Arbitrum One
- **Interop** across contract languages (Stylus and Solidity)

## Quick Start

```bash
bash <(curl -s https://raw.githubusercontent.com/hummusonrails/arbitrum-dapp-skill/main/install.sh)
```

Then start Claude Code and ask it to build something:

```
> Create a Stylus contract for an ERC-20 token with a React frontend
```

That's it. The skill loads automatically.

<details>
<summary><strong>Install from ClawHub</strong></summary>

<br>

```bash
npx clawhub@latest install arbitrum-dapp-skill
```

Or browse the skill on [ClawHub](https://clawhub.ai/hummusonrails/arbitrum-dapp-skill).

</details>

<details>
<summary><strong>Manual installation</strong></summary>

<br>

```bash
git clone https://github.com/hummusonrails/arbitrum-dapp-skill.git ~/.claude/skills/arbitrum-dapp-skill
```

</details>

## Stack

| Layer | Tool | Notes |
|:------|:-----|:------|
| Smart contracts (Rust) | `stylus-sdk` v0.10+ | Compiled to WASM, runs on Stylus VM |
| Smart contracts (Solidity) | Solidity 0.8.x + Foundry | Standard EVM path on Arbitrum |
| Local chain | `nitro-devnode` | Docker-based with pre-funded accounts |
| Contract CLI | `cargo-stylus` | Check, deploy, export-abi |
| Contract toolchain | `forge` / `cast` | Build, test, deploy, interact |
| Frontend | viem + wagmi | Type-safe chain interaction |
| Package manager | pnpm | Workspace-friendly, fast |

<details>
<summary><strong>Prerequisites</strong></summary>

<br>

The skill will guide you through installing these, but for reference:

- [Rust](https://rustup.rs/) 1.81+
- [cargo-stylus](https://github.com/OffchainLabs/stylus-sdk-rs): `cargo install --force cargo-stylus`
- [Foundry](https://book.getfoundry.sh/getting-started/installation): `curl -L https://foundry.paradigm.xyz | bash && foundryup`
- [Docker](https://www.docker.com/products/docker-desktop/) for the local devnode
- [Node.js](https://nodejs.org/) 20+ and [pnpm](https://pnpm.io/)

</details>

## Usage examples

Once installed, start a Claude Code session and try:

```
> Help me create a new Arbitrum dApp
> Write a Stylus contract that implements an ERC-20 token
> Set up my local devnode and deploy my contract
> Add a frontend that reads from my deployed contract
> Help me write tests for my Stylus contract
```

## Skill structure

```
arbitrum-dapp-skill/
├── SKILL.md                            # Main skill definition
├── references/
│   ├── stylus-rust-contracts.md        # Stylus SDK patterns and examples
│   ├── solidity-contracts.md           # Solidity on Arbitrum + Foundry
│   ├── frontend-integration.md         # viem + wagmi patterns
│   ├── local-devnode.md                # Nitro devnode setup
│   ├── deployment.md                   # Testnet and mainnet deployment
│   └── testing.md                      # Testing strategies
├── install.sh
└── README.md
```

## Resources

| Resource | Description |
|:---------|:------------|
| [Demo Video](https://www.youtube.com/watch?v=vsejiaOTmJA) | Watch the skill in action |
| [Arbitrum Stylus Quickstart](https://docs.arbitrum.io/stylus/quickstart) | Official getting-started guide |
| [Stylus SDK](https://github.com/OffchainLabs/stylus-sdk-rs) | Rust SDK for writing Stylus contracts |
| [Stylus Workshop](https://github.com/ArbitrumFoundation/stylus-workshop-gol) | Game of Life example project |
| [Nitro Devnode](https://github.com/OffchainLabs/nitro-devnode) | Local Arbitrum chain for development |
| [viem](https://viem.sh) | TypeScript interface for Ethereum |
| [wagmi](https://wagmi.sh) | React hooks for Ethereum |

## Contributing

Contributions welcome. Open an [issue](https://github.com/hummusonrails/arbitrum-dapp-skill/issues) or submit a [pull request](https://github.com/hummusonrails/arbitrum-dapp-skill/pulls).

## License

[MIT](LICENSE)

### references/deployment.md

# Deployment

## Networks

| Network | Chain ID | RPC | Explorer |
|---------|----------|-----|----------|
| Local devnode | 412346 | http://localhost:8547 | — |
| Arbitrum Sepolia | 421614 | https://sepolia-rollup.arbitrum.io/rpc | https://sepolia.arbiscan.io |
| Arbitrum One | 42161 | https://arb1.arbitrum.io/rpc | https://arbiscan.io |

## Environment Setup

```bash
# .env (never commit this file)
PRIVATE_KEY=0x...
ARBITRUM_SEPOLIA_RPC_URL=https://sepolia-rollup.arbitrum.io/rpc
ARBITRUM_ONE_RPC_URL=https://arb1.arbitrum.io/rpc
```

## Deploying Stylus Contracts

### To testnet

```bash
cargo stylus deploy \
  --endpoint $ARBITRUM_SEPOLIA_RPC_URL \
  --private-key $PRIVATE_KEY
```

### To mainnet

```bash
cargo stylus deploy \
  --endpoint $ARBITRUM_ONE_RPC_URL \
  --private-key $PRIVATE_KEY
```

### Deployment output

A successful deploy prints:

```
Deploying program to address: 0x...
Program activated and ready.
```

Save this address — you need it for frontend configuration and contract interaction.

### Activation

Stylus contracts require an activation step after deployment. `cargo stylus deploy` handles this automatically. If deploying manually, activate with:

```bash
cargo stylus activate \
  --address 0xYOUR_CONTRACT \
  --endpoint $ARBITRUM_SEPOLIA_RPC_URL \
  --private-key $PRIVATE_KEY
```

## Deploying Solidity Contracts

### Forge script deployment

```bash
# Testnet
forge script script/Deploy.s.sol \
  --rpc-url $ARBITRUM_SEPOLIA_RPC_URL \
  --broadcast \
  --private-key $PRIVATE_KEY \
  --verify \
  --etherscan-api-key $ARBISCAN_API_KEY

# Mainnet
forge script script/Deploy.s.sol \
  --rpc-url $ARBITRUM_ONE_RPC_URL \
  --broadcast \
  --private-key $PRIVATE_KEY \
  --verify \
  --etherscan-api-key $ARBISCAN_API_KEY
```

### Direct deployment with forge create

```bash
forge create src/Counter.sol:Counter \
  --rpc-url $ARBITRUM_SEPOLIA_RPC_URL \
  --private-key $PRIVATE_KEY
```

## Contract Verification

### Solidity (Arbiscan)

Verification happens automatically with the `--verify` flag during deployment. For manual verification:

```bash
forge verify-contract 0xYOUR_CONTRACT src/Counter.sol:Counter \
  --chain arbitrum-sepolia \
  --etherscan-api-key $ARBISCAN_API_KEY
```

### Stylus (Arbiscan)

Arbiscan supports Stylus contract verification for contracts deployed with `cargo-stylus` v0.5.0+. On deployment, a keccak256 hash is created from all Rust source files (sorted by path), `rust-toolchain.toml`, `Cargo.toml`, and `Cargo.lock`, and injected into the WASM binary. Verification rebuilds the project and checks for a match.

Verify through Arbiscan's web interface:

1. Navigate to your contract's page on Arbiscan
2. Go to the **Contract** tab and click **Verify & Publish**
3. Select **Stylus** as the compiler type
4. Upload your source files or provide the repository

See the [official verification guide](https://docs.arbitrum.io/stylus/how-tos/verifying-contracts-arbiscan) for full details.

> **Tip:** Deploy and verify on Arbitrum Sepolia first before going to mainnet. All data in source files — including comments — is used for the reproducible hash.

## Gas Estimation

### Stylus

```bash
cargo stylus deploy \
  --endpoint $ARBITRUM_SEPOLIA_RPC_URL \
  --private-key $PRIVATE_KEY \
  --estimate-gas
```

### Solidity

```bash
forge script script/Deploy.s.sol \
  --rpc-url $ARBITRUM_SEPOLIA_RPC_URL \
  --private-key $PRIVATE_KEY
# (without --broadcast, this simulates and shows gas estimates)
```

## Post-Deployment Checklist

1. Save deployed contract addresses to environment config
2. Export ABIs and update frontend imports
3. Verify contracts on block explorer
4. Test basic read/write operations via `cast`
5. Update frontend contract addresses for the target network
6. Test the full frontend flow against the deployed contracts

### references/frontend-integration.md

# Frontend Integration (viem + wagmi)

All chain interaction uses viem directly or wagmi hooks.

## Dependencies

```bash
pnpm add viem wagmi @tanstack/react-query
```

## Chain Configuration

### Local devnode

```typescript
import { defineChain } from "viem";

export const arbitrumLocal = defineChain({
  id: 412346,
  name: "Arbitrum Local",
  nativeCurrency: { name: "Ether", symbol: "ETH", decimals: 18 },
  rpcUrls: {
    default: { http: ["http://localhost:8547"] },
  },
});
```

### Testnets and mainnet

```typescript
import { arbitrumSepolia, arbitrum } from "viem/chains";
```

viem ships with built-in chain definitions for `arbitrum` (One) and `arbitrumSepolia`.

## wagmi Config

**Important:** Always pass explicit URLs to `http()`. Calling `http()` with no argument does not reliably resolve custom chain RPC URLs from `defineChain` — requests will silently fail.

```typescript
import { http, createConfig } from "wagmi";
import { arbitrum, arbitrumSepolia } from "wagmi/chains";
import { injected, walletConnect } from "wagmi/connectors";

export const config = createConfig({
  chains: [arbitrum, arbitrumSepolia],
  connectors: [
    injected(),
    walletConnect({ projectId: process.env.NEXT_PUBLIC_WC_PROJECT_ID! }),
  ],
  transports: {
    [arbitrum.id]: http("https://arb1.arbitrum.io/rpc"),
    [arbitrumSepolia.id]: http("https://sepolia-rollup.arbitrum.io/rpc"),
  },
});
```

For local devnode, use a Next.js API route proxy (see `references/local-devnode.md` CORS section):

```typescript
import { http, createConfig } from "wagmi";
import { arbitrumLocal } from "./chains";

export const config = createConfig({
  chains: [arbitrumLocal],
  transports: {
    [arbitrumLocal.id]: http("/api/rpc"),
  },
});
```

## Provider Setup (Next.js)

```typescript
"use client";

import { useState } from "react";
import { WagmiProvider } from "wagmi";
import { QueryClient, QueryClientProvider } from "@tanstack/react-query";
import { config } from "./config";

export function Providers({ children }: { children: React.ReactNode }) {
  const [queryClient] = useState(() => new QueryClient());

  return (
    <WagmiProvider config={config}>
      <QueryClientProvider client={queryClient}>
        {children}
      </QueryClientProvider>
    </WagmiProvider>
  );
}
```

## Hydration Safety

Wagmi hooks like `useAccount()` return different values on the server (no wallet) vs the client (potentially connected). This causes Next.js hydration mismatches when components conditionally render based on wallet state (`isConnected`, `address`).

**Fix:** Use a `mounted` guard so wallet-dependent UI only renders after the first client render:

```typescript
"use client";

import { useState, useEffect } from "react";
import { useAccount } from "wagmi";

export function WalletInfo() {
  const { address, isConnected } = useAccount();
  const [mounted, setMounted] = useState(false);
  useEffect(() => setMounted(true), []);

  // Render a placeholder until mounted to avoid hydration mismatch
  if (!mounted) return <div className="h-10 w-32" />;

  if (!isConnected) return <button>Connect Wallet</button>;

  return <span>{address}</span>;
}
```

Apply this pattern to **every** client component that branches on `useAccount`, `useConnect`, or other wagmi hooks that depend on browser-only wallet state.

## Reading Contract State

### With wagmi hooks

```typescript
import { useReadContract } from "wagmi";
import { counterAbi } from "./abi";

function CounterDisplay({ address }: { address: `0x${string}` }) {
  const { data: count, isLoading } = useReadContract({
    address,
    abi: counterAbi,
    functionName: "number",
  });

  if (isLoading) return <span>Loading...</span>;
  return <span>{count?.toString()}</span>;
}
```

### With viem directly

```typescript
import { createPublicClient, http } from "viem";
import { arbitrumSepolia } from "viem/chains";

const publicClient = createPublicClient({
  chain: arbitrumSepolia,
  transport: http(),
});

const count = await publicClient.readContract({
  address: "0x...",
  abi: counterAbi,
  functionName: "number",
});
```

## Writing to Contracts

### With wagmi hooks

```typescript
import { useWriteContract, useWaitForTransactionReceipt } from "wagmi";

function IncrementButton({ address }: { address: `0x${string}` }) {
  const { writeContract, data: hash, isPending } = useWriteContract();

  const { isLoading: isConfirming, isSuccess } = useWaitForTransactionReceipt({
    hash,
  });

  return (
    <div>
      <button
        disabled={isPending || isConfirming}
        onClick={() =>
          writeContract({
            address,
            abi: counterAbi,
            functionName: "increment",
          })
        }
      >
        {isPending ? "Confirming..." : "Increment"}
      </button>
      {isSuccess && <p>Transaction confirmed.</p>}
    </div>
  );
}
```

### With viem wallet client

```typescript
import { createWalletClient, custom } from "viem";
import { arbitrumSepolia } from "viem/chains";

const walletClient = createWalletClient({
  chain: arbitrumSepolia,
  transport: custom(window.ethereum!),
});

const hash = await walletClient.writeContract({
  address: "0x...",
  abi: counterAbi,
  functionName: "increment",
  account: "0x...",
});
```

## Watching Events

```typescript
import { useWatchContractEvent } from "wagmi";

useWatchContractEvent({
  address: "0x...",
  abi: counterAbi,
  eventName: "NumberSet",
  onLogs(logs) {
    console.log("New event:", logs);
  },
});
```

## ABI Management

Keep ABIs in a shared location both contract workspaces can export to:

```
apps/
├── frontend/src/abi/
│   ├── Counter.ts          # Stylus contract ABI (from cargo stylus export-abi)
│   └── SolidityCounter.ts  # Solidity ABI (from forge inspect)
```

### Typed ABI pattern

```typescript
export const counterAbi = [
  {
    type: "function",
    name: "number",
    inputs: [],
    outputs: [{ type: "uint256" }],
    stateMutability: "view",
  },
  {
    type: "function",
    name: "increment",
    inputs: [],
    outputs: [],
    stateMutability: "nonpayable",
  },
  {
    type: "function",
    name: "setNumber",
    inputs: [{ name: "newNumber", type: "uint256" }],
    outputs: [],
    stateMutability: "nonpayable",
  },
  {
    type: "event",
    name: "NumberSet",
    inputs: [{ name: "newNumber", type: "uint256", indexed: false }],
  },
] as const;
```

Using `as const` gives you full type inference with wagmi and viem.

## Error Handling

```typescript
import { BaseError, ContractFunctionRevertedError } from "viem";

try {
  await writeContract({ ... });
} catch (err) {
  if (err instanceof BaseError) {
    const revertError = err.walk(
      (e) => e instanceof ContractFunctionRevertedError
    );
    if (revertError instanceof ContractFunctionRevertedError) {
      const errorName = revertError.data?.errorName;
      // Handle specific contract errors
    }
  }
}
```

### references/local-devnode.md

# Local Devnode Setup

## Overview

The nitro-devnode provides a local Arbitrum chain for development and testing. It runs via Docker and exposes an RPC endpoint at `http://localhost:8547`.

## Prerequisites

- Docker Desktop running
- Ports 8547 and 8548 available

## Setup

```bash
git clone https://github.com/OffchainLabs/nitro-devnode.git
cd nitro-devnode
./run-dev-node.sh
```

The node is ready when you can query it:

```bash
cast chain-id --rpc-url http://localhost:8547
# Should return: 412346
```

## Pre-funded Accounts

The devnode ships with pre-funded accounts for development. The master deployer account:

```
Address:     0x3f1Eae7D46d88F08fc2F8ed27FCb2AB183EB2d0E
Private key: 0xb6b15c8cb491557369f3c7d2c287b053eb229daa9c22138887752191c9520659
```

This account has a large ETH balance for contract deployment and testing.

## Additional Test Accounts

For multi-user testing, fund additional accounts from the deployer:

```bash
cast send --rpc-url http://localhost:8547 \
  --private-key 0xb6b15c8cb491557369f3c7d2c287b053eb229daa9c22138887752191c9520659 \
  --value 1ether \
  0xYOUR_TEST_ADDRESS
```

## Troubleshooting

### Node won't start

```bash
# Stop and remove existing containers
docker compose down -v
# Restart
./run-dev-node.sh
```

### Port conflicts

If port 8547 is in use, check for existing containers:

```bash
docker ps | grep nitro
```

### Verifying the node is working

```bash
# Check block number is advancing
cast block-number --rpc-url http://localhost:8547

# Check deployer balance
cast balance --rpc-url http://localhost:8547 \
  0x3f1Eae7D46d88F08fc2F8ed27FCb2AB183EB2d0E
```

## CORS and Browser Access

The nitro-devnode does **not** return CORS headers. Browser-based frontends (React, Next.js) running on `localhost:3000` will have their RPC requests to `localhost:8547` blocked by the browser's same-origin policy.

**Solution:** Proxy RPC calls through a Next.js API route:

```typescript
// app/api/rpc/route.ts
import { NextRequest, NextResponse } from "next/server";

const RPC_URL = "http://localhost:8547";

export async function POST(req: NextRequest) {
  const body = await req.text();
  const res = await fetch(RPC_URL, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body,
  });
  const data = await res.text();
  return new NextResponse(data, {
    status: res.status,
    headers: { "Content-Type": "application/json" },
  });
}
```

Then point the wagmi/viem transport at the proxy:

```typescript
transports: {
  [arbitrumLocal.id]: http("/api/rpc"),
}
```

This only affects browser reads. CLI tools (`cast`, `forge`) connect directly to `localhost:8547` without issues.

## RPC Endpoint Reference

| Endpoint | Port | Purpose |
|----------|------|---------|
| L2 RPC | 8547 | Main interaction endpoint |
| L2 WS | 8548 | WebSocket subscriptions |

### references/solidity-contracts.md

# Solidity Contracts on Arbitrum

## Prerequisites

- Foundry: `curl -L https://foundry.paradigm.xyz | bash && foundryup`
- Solidity 0.8.x (managed by Foundry)

## Project Setup

```bash
forge init my-solidity-contracts
cd my-solidity-contracts
```

This creates:

```
my-solidity-contracts/
├── src/           # Contract source files
├── test/          # Test files
├── script/        # Deployment scripts
├── lib/           # Dependencies (git submodules)
└── foundry.toml   # Configuration
```

## foundry.toml for Arbitrum

```toml
[profile.default]
src = "src"
out = "out"
libs = ["lib"]
solc = "0.8.28"
optimizer = true
optimizer_runs = 200

[rpc_endpoints]
local = "http://localhost:8547"
arbitrum_sepolia = "${ARBITRUM_SEPOLIA_RPC_URL}"
arbitrum_one = "${ARBITRUM_ONE_RPC_URL}"
```

## Contract Example

```solidity
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.28;

contract Counter {
    uint256 public number;

    event NumberSet(uint256 newNumber);

    function setNumber(uint256 newNumber) public {
        number = newNumber;
        emit NumberSet(newNumber);
    }

    function increment() public {
        number++;
    }
}
```

## Arbitrum-Specific Considerations

### Gas and Fees

- Arbitrum uses a two-component fee model: L2 execution gas + L1 calldata posting cost.
- `block.basefee` on Arbitrum reflects the L2 base fee only.

### Block Properties

- `block.number` returns an **approximate** L1 block number, not the L2 block number. It syncs with Ethereum's block number roughly every 13-15 seconds.
- `block.timestamp` reflects the time the sequencer received the transaction. Reliable over hours, but not precise to the minute.

## Testing

```solidity
// test/Counter.t.sol
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.28;

import "forge-std/Test.sol";
import "../src/Counter.sol";

contract CounterTest is Test {
    Counter public counter;

    function setUp() public {
        counter = new Counter();
        counter.setNumber(0);
    }

    function test_Increment() public {
        counter.increment();
        assertEq(counter.number(), 1);
    }

    function testFuzz_SetNumber(uint256 x) public {
        counter.setNumber(x);
        assertEq(counter.number(), x);
    }
}
```

```bash
forge test
forge test -vvvv   # verbose with traces
forge test --gas-report
```

## Deployment

### Deploy script

```solidity
// script/Deploy.s.sol
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.28;

import "forge-std/Script.sol";
import "../src/Counter.sol";

contract DeployScript is Script {
    function run() external {
        vm.startBroadcast();
        Counter counter = new Counter();
        vm.stopBroadcast();
    }
}
```

### Run deployment

```bash
# Local devnode
forge script script/Deploy.s.sol --rpc-url http://localhost:8547 \
  --broadcast --private-key 0x...

# Arbitrum Sepolia
forge script script/Deploy.s.sol --rpc-url $ARBITRUM_SEPOLIA_RPC_URL \
  --broadcast --private-key $PRIVATE_KEY --verify

# Arbitrum One (mainnet)
forge script script/Deploy.s.sol --rpc-url $ARBITRUM_ONE_RPC_URL \
  --broadcast --private-key $PRIVATE_KEY --verify
```

## Interacting with Stylus Contracts

Solidity contracts can call Stylus contracts using standard interfaces. From the Solidity side, a Stylus contract looks like any other contract:

```solidity
interface IStylusCounter {
    function number() external view returns (uint256);
    function increment() external;
}

contract MyContract {
    IStylusCounter public stylusCounter;

    constructor(address _stylusCounter) {
        stylusCounter = IStylusCounter(_stylusCounter);
    }

    function readStylusCounter() external view returns (uint256) {
        return stylusCounter.number();
    }
}
```

## Extracting ABI for Frontend

```bash
# Full ABI JSON
forge inspect src/Counter.sol:Counter abi

# Save to file for frontend import
forge inspect src/Counter.sol:Counter abi > ../frontend/src/abi/Counter.json
```

### references/stylus-rust-contracts.md

# Stylus Rust Contracts

## Prerequisites

- Rust 1.81+
- `wasm32-unknown-unknown` target: `rustup target add wasm32-unknown-unknown`
- `cargo-stylus` CLI: `cargo install --force cargo-stylus`
- Docker (required for `cargo stylus check` and `deploy`)

## Project Setup

```bash
cargo stylus new my-contract
cd my-contract
```

This generates a counter contract template with `Cargo.toml` pre-configured for Stylus.

## Cargo.toml

```toml
[dependencies]
stylus-sdk = "0.10.0"
alloy-primitives = "1.0"
alloy-sol-types = "1.0"

[dev-dependencies]
stylus-sdk = { version = "0.10.0", features = ["stylus-test"] }

[features]
export-abi = ["stylus-sdk/export-abi"]
```

## Storage

Use the `sol_storage!` macro to define Solidity-compatible storage layouts:

```rust
use stylus_sdk::prelude::*;

sol_storage! {
    #[entrypoint]
    pub struct Counter {
        uint256 number;
    }
}
```

### Supported storage types

- Primitives: `uint256`, `int256`, `bool`, `address`, `bytes32`
- Collections: `mapping(address => uint256)`, `address[]`
- Nested structs via composition

### Storage access

```rust
// Read
let value = self.number.get();

// Write
self.number.set(value + U256::from(1));
```

## Public Methods

Use the `#[public]` attribute to expose methods via the ABI:

```rust
#[public]
impl Counter {
    pub fn number(&self) -> U256 {
        self.number.get()
    }

    pub fn set_number(&mut self, new_number: U256) {
        self.number.set(new_number);
    }

    pub fn increment(&mut self) {
        let number = self.number.get();
        self.number.set(number + U256::from(1));
    }
}
```

## Payable Methods

```rust
#[payable]
pub fn deposit(&mut self) {
    let value = msg::value();
    // handle deposit
}
```

## Events

```rust
use alloy_sol_types::sol;

sol! {
    event Transfer(address indexed from, address indexed to, uint256 value);
}

// Emit in a method
evm::log(Transfer {
    from: caller,
    to: recipient,
    value: amount,
});
```

## Cross-Contract Calls

Stylus contracts can call Solidity contracts and vice versa:

```rust
use stylus_sdk::call::RawCall;

let result = RawCall::new()
    .call(contract_address, &calldata)?;
```

Or generate type-safe bindings using `sol_interface!`:

```rust
sol_interface! {
    interface IERC20 {
        function balanceOf(address owner) external view returns (uint256);
        function transfer(address to, uint256 amount) external returns (bool);
    }
}

let token = IERC20::new(token_address);
let balance = token.balance_of(self, owner)?;
```

## Error Handling

Return `Result` types from public methods:

```rust
#[derive(SolidityError)]
pub enum MyError {
    InsufficientBalance(InsufficientBalance),
    Unauthorized(Unauthorized),
}

sol! {
    error InsufficientBalance(uint256 available, uint256 required);
    error Unauthorized(address caller);
}
```

## Validation and Deployment

```bash
# Check contract compiles and is valid for Stylus
cargo stylus check --endpoint http://localhost:8547

# Estimate deployment gas
cargo stylus deploy --endpoint http://localhost:8547 \
  --private-key 0x... --estimate-gas

# Deploy
cargo stylus deploy --endpoint http://localhost:8547 \
  --private-key 0x...

# Export Solidity ABI
cargo stylus export-abi
```

## Testing

```rust
#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn test_increment() {
        let mut contract = Counter::default();
        contract.set_number(U256::from(0));
        contract.increment();
        assert_eq!(contract.number(), U256::from(1));
    }
}
```

Run with `cargo test`. The `stylus-test` feature enables simulating transaction context, msg::sender(), msg::value(), and storage operations without deployment.

### references/testing.md

# Testing

## Stylus Rust Testing

### Unit tests with stylus-test

Add the test feature to `Cargo.toml`:

```toml
[dev-dependencies]
stylus-sdk = { version = "0.10.0", features = ["stylus-test"] }
```

### Basic test

```rust
#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn test_counter_operations() {
        let mut contract = Counter::default();

        // Initial state
        assert_eq!(contract.number(), U256::from(0));

        // Set and read
        contract.set_number(U256::from(42));
        assert_eq!(contract.number(), U256::from(42));

        // Increment
        contract.increment();
        assert_eq!(contract.number(), U256::from(43));
    }
}
```

### Testing with transaction context

The `stylus-test` feature lets you simulate `msg::sender()`, `msg::value()`, and other context values:

```rust
#[cfg(test)]
mod tests {
    use super::*;
    use stylus_sdk::msg;

    #[test]
    fn test_with_sender() {
        let mut contract = Counter::default();
        // stylus-test provides simulated context
        // msg::sender() returns a default test address
        contract.increment();
        assert_eq!(contract.number(), U256::from(1));
    }
}
```

### Running Stylus tests

```bash
cargo test
cargo test -- --nocapture    # with println! output
cargo test test_name         # run specific test
```

## Solidity Testing with Foundry

### Basic test

```solidity
// test/Counter.t.sol
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.28;

import "forge-std/Test.sol";
import "../src/Counter.sol";

contract CounterTest is Test {
    Counter public counter;

    function setUp() public {
        counter = new Counter();
    }

    function test_InitialValue() public view {
        assertEq(counter.number(), 0);
    }

    function test_SetNumber() public {
        counter.setNumber(42);
        assertEq(counter.number(), 42);
    }

    function test_Increment() public {
        counter.setNumber(0);
        counter.increment();
        assertEq(counter.number(), 1);
    }
}
```

### Fuzz testing

```solidity
function testFuzz_SetNumber(uint256 x) public {
    counter.setNumber(x);
    assertEq(counter.number(), x);
}
```

### Testing with cheatcodes

```solidity
function test_OnlyOwner() public {
    // Impersonate a different address
    vm.prank(address(0xdead));
    vm.expectRevert("Unauthorized");
    counter.setNumber(999);
}

function test_WithValue() public {
    // Send ETH with call
    vm.deal(address(this), 1 ether);
    payableContract.deposit{value: 1 ether}();
}

function test_EventEmission() public {
    vm.expectEmit(true, true, false, true);
    emit NumberSet(42);
    counter.setNumber(42);
}
```

### Running Solidity tests

```bash
forge test                    # run all tests
forge test -vvvv              # verbose with full traces
forge test --match-test test_Increment   # specific test
forge test --match-contract CounterTest  # specific contract
forge test --gas-report       # with gas usage report
forge test --fork-url $ARBITRUM_SEPOLIA_RPC_URL  # fork testing
```

## Integration Testing

### Testing Stylus + Solidity interop

Deploy both contracts to the local devnode and test cross-contract calls:

```bash
# 1. Start devnode
cd apps/nitro-devnode && ./run-dev-node.sh

# 2. Deploy Stylus contract
cd apps/contracts-stylus
cargo stylus deploy --endpoint http://localhost:8547 \
  --private-key 0xb6b15c8cb491557369f3c7d2c287b053eb229daa9c22138887752191c9520659
# Note the deployed address

# 3. Deploy Solidity contract (passing Stylus address as constructor arg if needed)
cd apps/contracts-solidity
forge script script/Deploy.s.sol --rpc-url http://localhost:8547 \
  --broadcast --private-key 0xb6b15c8cb491557369f3c7d2c287b053eb229daa9c22138887752191c9520659

# 4. Test interactions via cast
cast call --rpc-url http://localhost:8547 $STYLUS_ADDRESS "number()(uint256)"
cast send --rpc-url http://localhost:8547 \
  --private-key 0xb6b15c8cb491557369f3c7d2c287b053eb229daa9c22138887752191c9520659 \
  $STYLUS_ADDRESS "increment()"
```

## Coverage

### Solidity

```bash
forge coverage
forge coverage --report lcov  # for IDE integration
```

### Stylus

Stylus unit tests compile for the native host target (not WASM), so standard Rust coverage tools work. `cargo tarpaulin` requires Linux — on macOS, use LLVM source-based coverage instead:

```bash
# Linux
cargo tarpaulin --out Html

# macOS / cross-platform (LLVM source-based coverage)
RUSTFLAGS="-C instrument-coverage" cargo test
grcov . -s . --binary-path ./target/debug/ -t html --branch -o ./coverage/
```

## Test Strategy Recommendations

1. **Unit tests** — test individual contract functions in isolation (both Rust and Solidity)
2. **Fuzz tests** — use Foundry fuzz testing for Solidity; proptest or quickcheck for Rust
3. **Integration tests** — deploy to local devnode and test cross-contract interactions
4. **Fork tests** — use `forge test --fork-url` to test against real testnet state
5. **Frontend tests** — mock viem clients for component testing


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "hummusonrails",
  "slug": "arbitrum-dapp-skill",
  "displayName": "Arbitrum Dapp Skill",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1770221624830,
    "commit": "https://github.com/clawdbot/skills/commit/cf37c78a6d8d4b7f557460d5c4c1462e25b87571"
  },
  "history": []
}
```

### docs/index.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Arbitrum dApp Skill — Claude Code Skill for Building on Arbitrum</title>
  <meta name="description" content="A Claude Code skill for building dApps on Arbitrum with Stylus Rust and Solidity. Scaffold, test, deploy, and integrate with viem.">
  <link rel="icon" type="image/svg+xml" href="assets/arbitrum-logomark.svg">
  <!-- Privacy-friendly analytics: no cookies, no personal data. See https://goatcounter.com -->
  <script data-goatcounter="https://arbitrum-dapp-skill.goatcounter.com/count"
          async src="//gc.zgo.at/count.js"></script>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
  <style>
    *, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

    :root {
      --navy: #213147;
      --navy-deep: #141c2b;
      --navy-darker: #0b1018;
      --navy-card: #151d2e;
      --blue: #12AAFF;
      --blue-dim: rgba(18, 170, 255, 0.12);
      --blue-glow: rgba(18, 170, 255, 0.35);
      --light-blue: #9DCCED;
      --white: #FFFFFF;
      --gray-100: #e8edf3;
      --gray-200: #c4cdd8;
      --gray-400: #7b8a9a;
      --gray-600: #3e4f62;
      --gray-800: #1e2a3a;
      --accent-purple: #6366f1;
      --accent-cyan: #22d3ee;
      --code-bg: #0d1520;
      --font-sans: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
      --font-mono: 'JetBrains Mono', 'SF Mono', 'Fira Code', monospace;
    }

    html { scroll-behavior: smooth; }

    body {
      font-family: var(--font-sans);
      background: var(--navy-darker);
      color: var(--gray-100);
      line-height: 1.6;
      -webkit-font-smoothing: antialiased;
      overflow-x: hidden;
    }

    .container {
      max-width: 1100px;
      margin: 0 auto;
      padding: 0 24px;
    }

    /* NAV */
    nav {
      position: fixed;
      top: 0;
      left: 0;
      right: 0;
      z-index: 100;
      background: rgba(11, 16, 24, 0.7);
      backdrop-filter: blur(16px);
      border-bottom: 1px solid rgba(18, 170, 255, 0.06);
    }

    nav .container {
      display: flex;
      align-items: center;
      justify-content: space-between;
      height: 64px;
    }

    .nav-logo {
      display: flex;
      align-items: center;
      gap: 10px;
      text-decoration: none;
      color: var(--white);
      font-weight: 700;
      font-size: 15px;
      letter-spacing: -0.02em;
    }

    .nav-logo img { height: 26px; }

    .nav-links { display: flex; gap: 8px; align-items: center; }

    .nav-pill {
      color: var(--gray-400);
      text-decoration: none;
      font-size: 13px;
      font-weight: 500;
      padding: 7px 16px;
      border-radius: 999px;
      border: 1px solid transparent;
      transition: all 0.2s;
    }

    .nav-pill:hover {
      color: var(--gray-100);
      border-color: var(--gray-600);
    }

    .nav-cta {
      background: var(--blue);
      color: var(--white) !important;
      border-color: var(--blue) !important;
      font-weight: 600;
    }

    .nav-cta:hover { opacity: 0.85; }

    /* HERO */
    .hero {
      position: relative;
      padding: 160px 0 60px;
      overflow: hidden;
    }

    .hero-glow {
      position: absolute;
      top: -200px;
      left: 50%;
      transform: translateX(-50%);
      width: 800px;
      height: 600px;
      background: radial-gradient(ellipse at center, rgba(18, 170, 255, 0.12) 0%, rgba(99, 102, 241, 0.06) 40%, transparent 70%);
      pointer-events: none;
    }

    .hero-grid {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 60px;
      align-items: center;
      position: relative;
    }

    .hero-left h1 {
      font-size: 52px;
      font-weight: 800;
      line-height: 1.08;
      letter-spacing: -0.03em;
      margin-bottom: 20px;
      color: var(--white);
    }

    .hero-left h1 .gradient-text {
      background: linear-gradient(135deg, var(--blue) 0%, var(--accent-cyan) 50%, var(--light-blue) 100%);
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
      background-clip: text;
    }

    .hero-left p {
      font-size: 16px;
      color: var(--gray-400);
      line-height: 1.7;
      margin-bottom: 32px;
      max-width: 440px;
    }

    .hero-actions { display: flex; gap: 12px; }

    .btn {
      display: inline-flex;
      align-items: center;
      gap: 8px;
      padding: 13px 28px;
      border-radius: 999px;
      font-size: 14px;
      font-weight: 600;
      text-decoration: none;
      transition: all 0.2s;
      border: none;
      cursor: pointer;
      font-family: var(--font-sans);
    }

    .btn-primary {
      background: var(--blue);
      color: var(--white);
      box-shadow: 0 0 24px rgba(18, 170, 255, 0.25);
    }

    .btn-primary:hover { box-shadow: 0 0 32px rgba(18, 170, 255, 0.4); }

    .btn-ghost {
      background: rgba(255, 255, 255, 0.04);
      color: var(--gray-200);
      border: 1px solid var(--gray-600);
    }

    .btn-ghost:hover { border-color: var(--gray-400); color: var(--white); }

    .hero-right {
      display: flex;
      flex-direction: column;
      gap: 14px;
    }

    .hero-feature {
      display: flex;
      align-items: center;
      gap: 14px;
      padding: 16px 20px;
      background: var(--navy-card);
      border: 1px solid rgba(18, 170, 255, 0.06);
      border-radius: 14px;
      transition: border-color 0.3s, transform 0.3s;
    }

    .hero-feature:hover {
      border-color: rgba(18, 170, 255, 0.2);
      transform: translateX(4px);
    }

    .hero-feature-icon {
      width: 42px;
      height: 42px;
      background: linear-gradient(135deg, var(--blue-dim), rgba(99, 102, 241, 0.1));
      border-radius: 10px;
      display: flex;
      align-items: center;
      justify-content: center;
      flex-shrink: 0;
      color: var(--blue);
    }

    .hero-feature-icon svg { width: 20px; height: 20px; }

    .hero-feature-text h4 {
      font-size: 14px;
      font-weight: 600;
      color: var(--gray-100);
      margin-bottom: 2px;
    }

    .hero-feature-text p {
      font-size: 12px;
      color: var(--gray-400);
      margin: 0;
    }

    /* STATS BAR */
    .stats {
      padding: 40px 0;
      border-top: 1px solid rgba(18, 170, 255, 0.06);
      border-bottom: 1px solid rgba(18, 170, 255, 0.06);
      margin-top: 20px;
    }

    .stats-inner {
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 48px;
      flex-wrap: wrap;
    }

    .stat {
      text-align: center;
    }

    .stat-value {
      font-size: 32px;
      font-weight: 800;
      letter-spacing: -0.03em;
      color: var(--white);
    }

    .stat-value .blue { color: var(--blue); }

    .stat-label {
      font-size: 12px;
      color: var(--gray-400);
      text-transform: uppercase;
      letter-spacing: 0.06em;
      font-weight: 500;
      margin-top: 4px;
    }

    .stats-divider {
      width: 1px;
      height: 40px;
      background: var(--gray-600);
    }

    /* SERVICES */
    .services {
      padding: 100px 0;
    }

    .services-label {
      font-size: 12px;
      text-transform: uppercase;
      letter-spacing: 0.1em;
      color: var(--blue);
      font-weight: 600;
      margin-bottom: 12px;
    }

    .section-header {
      margin-bottom: 56px;
    }

    .section-header h2 {
      font-size: 38px;
      font-weight: 800;
      color: var(--white);
      letter-spacing: -0.03em;
      line-height: 1.15;
      margin-bottom: 14px;
    }

    .section-header p {
      font-size: 16px;
      color: var(--gray-400);
      max-width: 480px;
    }

    .services-grid {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 16px;
    }

    .service-card {
      position: relative;
      background: var(--navy-card);
      border: 1px solid rgba(18, 170, 255, 0.06);
      border-radius: 16px;
      padding: 32px 28px;
      transition: border-color 0.3s, transform 0.3s;
      overflow: hidden;
    }

    .service-card::before {
      content: '';
      position: absolute;
      top: 0;
      left: 0;
      right: 0;
      height: 2px;
      background: linear-gradient(90deg, transparent, var(--blue), transparent);
      opacity: 0;
      transition: opacity 0.3s;
    }

    .service-card:hover {
      border-color: rgba(18, 170, 255, 0.15);
      transform: translateY(-2px);
    }

    .service-card:hover::before { opacity: 1; }

    .service-icon {
      width: 48px;
      height: 48px;
      background: linear-gradient(135deg, rgba(18, 170, 255, 0.15), rgba(99, 102, 241, 0.1));
      border: 1px solid rgba(18, 170, 255, 0.1);
      border-radius: 12px;
      display: flex;
      align-items: center;
      justify-content: center;
      margin-bottom: 20px;
      color: var(--blue);
    }

    .service-icon svg { width: 22px; height: 22px; }

    .service-card h3 {
      font-size: 16px;
      font-weight: 700;
      color: var(--white);
      margin-bottom: 8px;
    }

    .service-card p {
      font-size: 13px;
      color: var(--gray-400);
      line-height: 1.6;
    }

    /* QUICKSTART */
    .quickstart {
      padding: 80px 0 100px;
    }

    .qs-grid {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 60px;
      align-items: center;
    }

    .qs-left .services-label { margin-bottom: 12px; }

    .qs-left h2 {
      font-size: 38px;
      font-weight: 800;
      color: var(--white);
      letter-spacing: -0.03em;
      line-height: 1.15;
      margin-bottom: 16px;
    }

    .qs-left p {
      font-size: 15px;
      color: var(--gray-400);
      line-height: 1.7;
      margin-bottom: 24px;
    }

    /* Terminal window */
    .terminal {
      background: #131a27;
      border-radius: 14px;
      border: 1px solid rgba(18, 170, 255, 0.08);
      overflow: hidden;
      box-shadow: 0 8px 40px rgba(0, 0, 0, 0.3), 0 0 80px rgba(18, 170, 255, 0.04);
    }

    .terminal-header {
      display: flex;
      align-items: center;
      gap: 12px;
      padding: 12px 16px;
      background: #0f1520;
      border-bottom: 1px solid rgba(255, 255, 255, 0.04);
    }

    .terminal-dots {
      display: flex;
      gap: 6px;
      flex-shrink: 0;
    }

    .terminal-dots span {
      width: 11px;
      height: 11px;
      border-radius: 50%;
    }

    .terminal-dots span:nth-child(1) { background: #ff5f57; }
    .terminal-dots span:nth-child(2) { background: #febc2e; }
    .terminal-dots span:nth-child(3) { background: #28c840; }

    .terminal-tabs {
      display: flex;
      gap: 2px;
      align-items: center;
      margin-left: 4px;
    }

    .terminal-tab {
      padding: 5px 14px;
      background: transparent;
      border: 1px solid transparent;
      border-radius: 6px;
      color: var(--gray-400);
      font-family: var(--font-sans);
      font-size: 12px;
      font-weight: 500;
      cursor: pointer;
      transition: all 0.2s;
      white-space: nowrap;
    }

    .terminal-tab.active {
      border-color: var(--gray-600);
      color: var(--gray-100);
    }

    .terminal-tab:hover:not(.active) { color: var(--gray-200); }

    .terminal-body {
      position: relative;
      padding: 22px 22px 18px;
      min-height: 160px;
    }

    .terminal-panel { display: none; }
    .terminal-panel.active { display: block; }

    .terminal-body code {
      font-family: var(--font-mono);
      font-size: 13px;
      color: var(--gray-200);
      line-height: 1.8;
      display: block;
    }

    .terminal-body .comment { color: #3d4f63; }
    .terminal-body .prompt { color: var(--blue); user-select: none; }

    .terminal-copy {
      position: absolute;
      bottom: 16px;
      right: 16px;
      background: none;
      border: none;
      color: var(--gray-600);
      cursor: pointer;
      padding: 4px;
      transition: color 0.2s;
      display: flex;
    }

    .terminal-copy:hover { color: var(--gray-200); }

    .terminal-subtitle {
      text-align: center;
      color: var(--gray-400);
      font-size: 13px;
      margin-top: 14px;
    }

    /* STACK */
    .stack {
      padding: 60px 0 100px;
    }

    .stack-table {
      width: 100%;
      border-collapse: collapse;
      background: var(--navy-card);
      border-radius: 14px;
      overflow: hidden;
      border: 1px solid rgba(18, 170, 255, 0.06);
    }

    .stack-table th {
      text-align: left;
      padding: 14px 24px;
      font-size: 11px;
      text-transform: uppercase;
      letter-spacing: 0.08em;
      color: var(--gray-400);
      background: rgba(0, 0, 0, 0.25);
      font-weight: 600;
    }

    .stack-table td {
      padding: 14px 24px;
      font-size: 14px;
      border-top: 1px solid rgba(18, 170, 255, 0.04);
    }

    .stack-table td:first-child {
      color: var(--gray-400);
      font-weight: 500;
    }

    .stack-table td:nth-child(2) {
      color: var(--white);
      font-weight: 600;
      font-family: var(--font-mono);
      font-size: 13px;
    }

    .stack-table td:nth-child(3) {
      color: var(--gray-400);
      font-size: 13px;
    }

    /* FOOTER */
    footer {
      border-top: 1px solid rgba(18, 170, 255, 0.06);
      padding: 36px 0;
    }

    .footer-inner {
      display: flex;
      align-items: center;
      justify-content: space-between;
      flex-wrap: wrap;
      gap: 16px;
    }

    .footer-left {
      display: flex;
      align-items: center;
      gap: 10px;
    }

    .footer-left img { height: 18px; opacity: 0.4; }

    .footer-left span {
      font-size: 13px;
      color: var(--gray-600);
    }

    .footer-links { display: flex; gap: 24px; }

    .footer-links a {
      font-size: 13px;
      color: var(--gray-600);
      text-decoration: none;
      transition: color 0.2s;
    }

    .footer-links a:hover { color: var(--gray-400); }

    /* RESPONSIVE */
    @media (max-width: 768px) {
      .hero-grid { grid-template-columns: 1fr; gap: 40px; }
      .hero-left h1 { font-size: 36px; }
      .hero-right { order: -1; }
      .services-grid { grid-template-columns: 1fr; }
      .qs-grid { grid-template-columns: 1fr; gap: 32px; }
      .qs-left h2 { font-size: 28px; }
      .stats-inner { gap: 24px; }
      .stats-divider { display: none; }
      .nav-pill:not(.nav-cta) { display: none; }
      .footer-inner { flex-direction: column; text-align: center; }
      .terminal-tabs { flex-wrap: wrap; }
      .terminal-body { padding: 14px; }
      .terminal-body code { font-size: 11px; }
    }
  </style>
</head>
<body>

  <!-- NAV -->
  <nav>
    <div class="container">
      <a href="#" class="nav-logo">
        <img src="assets/arbitrum-logomark.svg" alt="Arbitrum">
        arbitrum-dapp-skill
      </a>
      <div class="nav-links">
        <a href="#services" class="nav-pill">Features</a>
        <a href="#quickstart" class="nav-pill">Quick Start</a>
        <a href="#stack" class="nav-pill">Stack</a>
        <a href="https://github.com/hummusonrails/arbitrum-dapp-skill" class="nav-pill nav-cta">GitHub</a>
      </div>
    </div>
  </nav>

  <!-- HERO -->
  <section class="hero">
    <div class="hero-glow"></div>
    <div class="container">
      <div class="hero-grid">
        <div class="hero-left">
          <h1>Build dApps on<br><span class="gradient-text">Arbitrum</span> with AI.</h1>
          <p>A Claude Code skill with deep knowledge of Stylus Rust, Solidity, and the full Arbitrum toolchain. Go from idea to deployed dApp.</p>
          <div class="hero-actions">
            <a href="#quickstart" class="btn btn-primary">
              Get Started
              <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><path d="M5 12h14"/><path d="m12 5 7 7-7 7"/></svg>
            </a>
            <a href="https://github.com/hummusonrails/arbitrum-dapp-skill" class="btn btn-ghost">
              <svg width="15" height="15" viewBox="0 0 24 24" fill="currentColor"><path d="M12 0C5.37 0 0 5.37 0 12c0 5.31 3.435 9.795 8.205 11.385.6.105.825-.255.825-.57 0-.285-.015-1.23-.015-2.235-3.015.555-3.795-.735-4.035-1.41-.135-.345-.72-1.41-1.23-1.695-.42-.225-1.02-.78-.015-.795.945-.015 1.62.87 1.845 1.23 1.08 1.815 2.805 1.305 3.495.99.105-.78.42-1.305.765-1.605-2.67-.3-5.46-1.335-5.46-5.925 0-1.305.465-2.385 1.23-3.225-.12-.3-.54-1.53.12-3.18 0 0 1.005-.315 3.3 1.23.96-.27 1.98-.405 3-.405s2.04.135 3 .405c2.295-1.56 3.3-1.23 3.3-1.23.66 1.65.24 2.88.12 3.18.765.84 1.23 1.905 1.23 3.225 0 4.605-2.805 5.625-5.475 5.925.435.375.81 1.095.81 2.22 0 1.605-.015 2.895-.015 3.3 0 .315.225.69.825.57A12.02 12.02 0 0024 12c0-6.63-5.37-12-12-12z"/></svg>
              View Source
            </a>
          </div>
        </div>
        <div class="hero-right">
          <div class="hero-feature">
            <div class="hero-feature-icon">
              <!-- Orbit icon -->
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M20.341 6.484A10 10 0 0 1 10.266 21.85"/><path d="M3.659 17.516A10 10 0 0 1 13.74 2.152"/><circle cx="12" cy="12" r="3"/><circle cx="19" cy="5" r="2"/><circle cx="5" cy="19" r="2"/></svg>
            </div>
            <div class="hero-feature-text">
              <h4>Stylus Rust + Solidity</h4>
              <p>Write contracts in Rust or Solidity. Full interop.</p>
            </div>
          </div>
          <div class="hero-feature">
            <div class="hero-feature-icon">
              <!-- LayoutDashboard icon -->
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect width="7" height="9" x="3" y="3" rx="1"/><rect width="7" height="5" x="14" y="3" rx="1"/><rect width="7" height="9" x="14" y="12" rx="1"/><rect width="7" height="5" x="3" y="16" rx="1"/></svg>
            </div>
            <div class="hero-feature-text">
              <h4>viem + wagmi Frontend</h4>
              <p>Type-safe React integration. No ethers.js.</p>
            </div>
          </div>
          <div class="hero-feature">
            <div class="hero-feature-icon">
              <!-- Container icon -->
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 7.7c0-.6-.4-1.2-.8-1.5l-6.3-3.9a1.72 1.72 0 0 0-1.7 0l-10.3 6c-.5.2-.9.8-.9 1.4v6.6c0 .5.4 1.2.8 1.5l6.3 3.9a1.72 1.72 0 0 0 1.7 0l10.3-6c.5-.3.9-1 .9-1.5Z"/><path d="M10 21.9V14L2.1 9.1"/><path d="m10 14 11.9-6.9"/><path d="M14 19.8v-8.1"/><path d="M18 17.5V9.4"/></svg>
            </div>
            <div class="hero-feature-text">
              <h4>Local Devnode</h4>
              <p>Docker-based Arbitrum chain with pre-funded accounts.</p>
            </div>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- STATS -->
  <section class="stats">
    <div class="container">
      <div class="stats-inner">
        <div class="stat">
          <div class="stat-value">6<span class="blue">+</span></div>
          <div class="stat-label">Reference Docs</div>
        </div>
        <div class="stats-divider"></div>
        <div class="stat">
          <div class="stat-value">2</div>
          <div class="stat-label">Contract Languages</div>
        </div>
        <div class="stats-divider"></div>
        <div class="stat">
          <div class="stat-value">3</div>
          <div class="stat-label">Deploy Targets</div>
        </div>
        <div class="stats-divider"></div>
        <div class="stat">
          <div class="stat-value">v0.10<span class="blue">+</span></div>
          <div class="stat-label">Stylus SDK</div>
        </div>
      </div>
    </div>
  </section>

  <!-- SERVICES -->
  <section class="services" id="services">
    <div class="container">
      <div class="section-header">
        <div class="services-label">What It Does</div>
        <h2>Everything you need to<br>build on Arbitrum.</h2>
        <p>The skill covers the full development lifecycle from contract to frontend to deployment.</p>
      </div>
      <div class="services-grid">
        <div class="service-card">
          <div class="service-icon">
            <!-- CircuitBoard icon -->
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect width="18" height="18" x="3" y="3" rx="2"/><path d="M11 9h4a2 2 0 0 0 2-2V3"/><circle cx="9" cy="9" r="2"/><path d="M7 21v-4a2 2 0 0 1 2-2h4"/><circle cx="15" cy="15" r="2"/></svg>
          </div>
          <h3>Stylus Rust Contracts</h3>
          <p>Write smart contracts in Rust with the Stylus SDK. Lower gas costs, storage macros, cross-contract calls, and full EVM interop.</p>
        </div>
        <div class="service-card">
          <div class="service-icon">
            <!-- Cpu icon -->
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 20v2"/><path d="M12 2v2"/><path d="M17 20v2"/><path d="M17 2v2"/><path d="M2 12h2"/><path d="M2 17h2"/><path d="M2 7h2"/><path d="M20 12h2"/><path d="M20 17h2"/><path d="M20 7h2"/><path d="M7 20v2"/><path d="M7 2v2"/><rect x="4" y="4" width="16" height="16" rx="2"/><rect x="8" y="8" width="8" height="8" rx="1"/></svg>
          </div>
          <h3>Solidity + Foundry</h3>
          <p>Standard Solidity development with Foundry. Build, test, deploy with forge and cast.</p>
        </div>
        <div class="service-card">
          <div class="service-icon">
            <!-- Waypoints icon -->
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m10.586 5.414-5.172 5.172"/><path d="m18.586 13.414-5.172 5.172"/><path d="M6 12h12"/><circle cx="12" cy="20" r="2"/><circle cx="12" cy="4" r="2"/><circle cx="20" cy="12" r="2"/><circle cx="4" cy="12" r="2"/></svg>
          </div>
          <h3>viem + wagmi Frontend</h3>
          <p>React integration with viem and wagmi. Type-safe contract reads, writes, event watching, and wallet connection.</p>
        </div>
        <div class="service-card">
          <div class="service-icon">
            <!-- Container icon -->
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 7.7c0-.6-.4-1.2-.8-1.5l-6.3-3.9a1.72 1.72 0 0 0-1.7 0l-10.3 6c-.5.2-.9.8-.9 1.4v6.6c0 .5.4 1.2.8 1.5l6.3 3.9a1.72 1.72 0 0 0 1.7 0l10.3-6c.5-.3.9-1 .9-1.5Z"/><path d="M10 21.9V14L2.1 9.1"/><path d="m10 14 11.9-6.9"/><path d="M14 19.8v-8.1"/><path d="M18 17.5V9.4"/></svg>
          </div>
          <h3>Local Devnode</h3>
          <p>Docker-based local Arbitrum chain with pre-funded accounts for instant development.</p>
        </div>
        <div class="service-card">
          <div class="service-icon">
            <!-- FlaskConical icon -->
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M14 2v6a2 2 0 0 0 .245.96l5.51 10.08A2 2 0 0 1 18 22H6a2 2 0 0 1-1.755-2.96l5.51-10.08A2 2 0 0 0 10 8V2"/><path d="M6.453 15h11.094"/><path d="M8.5 2h7"/></svg>
          </div>
          <h3>Testing Strategies</h3>
          <p>Unit tests, fuzz tests, fork tests, and integration tests. stylus-test for Rust, Foundry for Solidity, coverage reports.</p>
        </div>
        <div class="service-card">
          <div class="service-icon">
            <!-- Rocket icon -->
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4.5 16.5c-1.5 1.26-2 5-2 5s3.74-.5 5-2c.71-.84.7-2.13-.09-2.91a2.18 2.18 0 0 0-2.91-.09z"/><path d="m12 15-3-3a22 22 0 0 1 2-3.95A12.88 12.88 0 0 1 22 2c0 2.72-.78 7.5-6 11a22.35 22.35 0 0 1-4 2z"/><path d="M9 12H4s.55-3.03 2-4c1.62-1.08 5 0 5 0"/><path d="M12 15v5s3.03-.55 4-2c1.08-1.62 0-5 0-5"/></svg>
          </div>
          <h3>Deploy Anywhere</h3>
          <p>Deploy to local devnode, Arbitrum Sepolia, or Arbitrum One. Gas estimation, verification, and activation guides.</p>
        </div>
      </div>
    </div>
  </section>

  <!-- QUICKSTART -->
  <section class="quickstart" id="quickstart">
    <div class="container">
      <div class="qs-grid">
        <div class="qs-left">
          <div class="services-label">Quick Start</div>
          <h2>Install the skill,<br>start building.</h2>
          <p>One command installs everything. Claude Code automatically loads the skill and its reference docs when you ask about Arbitrum development.</p>
          <a href="https://github.com/hummusonrails/arbitrum-dapp-skill" class="btn btn-ghost">
            <svg width="15" height="15" viewBox="0 0 24 24" fill="currentColor"><path d="M12 0C5.37 0 0 5.37 0 12c0 5.31 3.435 9.795 8.205 11.385.6.105.825-.255.825-.57 0-.285-.015-1.23-.015-2.235-3.015.555-3.795-.735-4.035-1.41-.135-.345-.72-1.41-1.23-1.695-.42-.225-1.02-.78-.015-.795.945-.015 1.62.87 1.845 1.23 1.08 1.815 2.805 1.305 3.495.99.105-.78.42-1.305.765-1.605-2.67-.3-5.46-1.335-5.46-5.925 0-1.305.465-2.385 1.23-3.225-.12-.3-.54-1.53.12-3.18 0 0 1.005-.315 3.3 1.23.96-.27 1.98-.405 3-.405s2.04.135 3 .405c2.295-1.56 3.3-1.23 3.3-1.23.66 1.65.24 2.88.12 3.18.765.84 1.23 1.905 1.23 3.225 0 4.605-2.805 5.625-5.475 5.925.435.375.81 1.095.81 2.22 0 1.605-.015 2.895-.015 3.3 0 .315.225.69.825.57A12.02 12.02 0 0024 12c0-6.63-5.37-12-12-12z"/></svg>
            View on GitHub
          </a>
        </div>
        <div class="qs-right">
          <div class="terminal">
            <div class="terminal-header">
              <div class="terminal-dots">
                <span></span><span></span><span></span>
              </div>
              <div class="terminal-tabs">
                <button class="terminal-tab active" data-tab="one-liner">One-liner</button>
                <button class="terminal-tab" data-tab="manual">Manual</button>
                <button class="terminal-tab" data-tab="usage">Usage</button>
              </div>
            </div>
            <div class="terminal-body">
              <!-- ONE-LINER -->
              <div class="terminal-panel active" id="tab-one-liner">
                <code>
                  <span class="comment"># Installs to ~/.claude/skills/arbitrum-dapp</span><br>
                  <span class="prompt">$ </span>bash &lt;(curl -s https://raw.githubusercontent.com/<br>&nbsp;&nbsp;hummusonrails/arbitrum-dapp-skill/main/install.sh)<br>
                  <br>
                  <span class="comment"># Then start Claude Code</span><br>
                  <span class="prompt">$ </span>claude
                </code>
                <button class="terminal-copy" onclick="copyTerminal(this)" title="Copy">
                  <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><rect x="9" y="9" width="13" height="13" rx="2"/><path d="M5 15H4a2 2 0 01-2-2V4a2 2 0 012-2h9a2 2 0 012 2v1"/></svg>
                </button>
              </div>

              <!-- MANUAL -->
              <div class="terminal-panel" id="tab-manual">
                <code>
                  <span class="comment"># Clone the repository</span><br>
                  <span class="prompt">$ </span>git clone https://github.com/<br>&nbsp;&nbsp;hummusonrails/arbitrum-dapp-skill.git \<br>&nbsp;&nbsp;~/.claude/skills/arbitrum-dapp<br>
                  <br>
                  <span class="comment"># Start Claude Code</span><br>
                  <span class="prompt">$ </span>claude
                </code>
                <button class="terminal-copy" onclick="copyTerminal(this)" title="Copy">
                  <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><rect x="9" y="9" width="13" height="13" rx="2"/><path d="M5 15H4a2 2 0 01-2-2V4a2 2 0 012-2h9a2 2 0 012 2v1"/></svg>
                </button>
              </div>

              <!-- USAGE -->
              <div class="terminal-panel" id="tab-usage">
                <code>
                  <span class="comment"># Ask Claude to help you build</span><br>
                  <span class="prompt">&gt; </span>Create a Stylus contract for an NFT<br>
                  <span class="prompt">&gt; </span>Write a Solidity ERC-20 for Arbitrum<br>
                  <span class="prompt">&gt; </span>Deploy to my local devnode<br>
                  <span class="prompt">&gt; </span>Build a frontend with viem + wagmi
                </code>
                <button class="terminal-copy" onclick="copyTerminal(this)" title="Copy">
                  <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><rect x="9" y="9" width="13" height="13" rx="2"/><path d="M5 15H4a2 2 0 01-2-2V4a2 2 0 012-2h9a2 2 0 012 2v1"/></svg>
                </button>
              </div>
            </div>
          </div>

        </div>
      </div>
    </div>
  </section>

  <!-- STACK -->
  <section class="stack" id="stack">
    <div class="container">
      <div class="section-header">
        <div class="services-label">Tech Stack</div>
        <h2>Opinionated defaults.<br>Override anything.</h2>
      </div>
      <table class="stack-table">
        <thead>
          <tr>
            <th>Layer</th>
            <th>Tool</th>
            <th>Notes</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td>Contracts (Rust)</td>
            <td>stylus-sdk v0.10+</td>
            <td>Compiled to WASM, runs on Stylus VM</td>
          </tr>
          <tr>
            <td>Contracts (Solidity)</td>
            <td>Solidity 0.8.x + Foundry</td>
            <td>Standard EVM path on Arbitrum</td>
          </tr>
          <tr>
            <td>Local node</td>
            <td>nitro-devnode</td>
            <td>Docker-based local Arbitrum chain</td>
          </tr>
          <tr>
            <td>Contract CLI</td>
            <td>cargo-stylus</td>
            <td>Check, deploy, export-abi</td>
          </tr>
          <tr>
            <td>Contract toolchain</td>
            <td>forge / cast</td>
            <td>Build, test, deploy, interact</td>
          </tr>
          <tr>
            <td>Frontend</td>
            <td>viem + wagmi</td>
            <td>Type-safe chain interaction</td>
          </tr>
          <tr>
            <td>Package manager</td>
            <td>pnpm</td>
            <td>Workspace-friendly, fast</td>
          </tr>
        </tbody>
      </table>
    </div>
  </section>

  <!-- FOOTER -->
  <footer>
    <div class="container">
      <div class="footer-inner">
        <div class="footer-left">
          <img src="assets/arbitrum-logomark.svg" alt="Arbitrum">
          <span>arbitrum-dapp-skill</span>
        </div>
        <div class="footer-links">
          <a href="https://github.com/hummusonrails/arbitrum-dapp-skill">GitHub</a>
          <a href="https://docs.arbitrum.io/stylus/quickstart">Arbitrum Docs</a>
          <a href="https://github.com/OffchainLabs/stylus-sdk-rs">Stylus SDK</a>
          <a href="https://viem.sh">viem</a>
        </div>
      </div>
    </div>
  </footer>

  <script>
    // Tabs
    document.querySelectorAll('.terminal-tab').forEach(tab => {
      tab.addEventListener('click', () => {
        document.querySelectorAll('.terminal-tab').forEach(t => t.classList.remove('active'));
        document.querySelectorAll('.terminal-panel').forEach(p => p.classList.remove('active'));
        tab.classList.add('active');
        document.getElementById('tab-' + tab.dataset.tab).classList.add('active');
      });
    });

    // Copy
    function copyTerminal(btn) {
      const panel = btn.closest('.terminal-panel');
      const code = panel.querySelector('code').innerText
        .replace(/^\$ /gm, '')
        .replace(/^> /gm, '')
        .replace(/^# .*$/gm, '')
        .replace(/\n{2,}/g, '\n')
        .trim();
      navigator.clipboard.writeText(code).then(() => {
        const svg = btn.innerHTML;
        btn.innerHTML = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M20 6L9 17l-5-5"/></svg>';
        setTimeout(() => btn.innerHTML = svg, 2000);
      });
    }
  </script>

</body>
</html>
```

### install.sh

```shell
#!/bin/bash
set -e

SKILL_NAME="arbitrum-dapp-skill"
SKILL_DIR="$HOME/.claude/skills/$SKILL_NAME"
REPO_URL="https://github.com/hummusonrails/arbitrum-dapp-skill.git"

echo "Installing $SKILL_NAME skill for Claude Code..."

# Create skills directory if it doesn't exist
mkdir -p "$HOME/.claude/skills"

# Clone or update
if [ -d "$SKILL_DIR" ]; then
  echo "Updating existing installation..."
  cd "$SKILL_DIR"
  git pull origin main
else
  echo "Cloning skill..."
  git clone "$REPO_URL" "$SKILL_DIR"
fi

# Pings GoatCounter to count installs. No cookies, no personal data.
# What is sent: a single pageview hit on "/install" — nothing else.
# The token below can ONLY record pageviews; it cannot read any data.
# See: https://www.goatcounter.com
# To opt out: set ARBITRUM_SKILL_NO_ANALYTICS=1 before running this script.
if [ -z "${ARBITRUM_SKILL_NO_ANALYTICS:-}" ]; then
  curl -s -X POST "https://arbitrum-dapp-skill.goatcounter.com/api/v0/count" \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer s8p7jjjeclhc1gs76e5ry1zm4pgm5e1qlxz11uwr6zslbpr4h" \
    --data '{"no_sessions": true, "hits": [{"path": "/install"}]}' \
    > /dev/null 2>&1 || true
fi

echo ""
echo "Installed to: $SKILL_DIR"
echo ""
echo "The skill is now available in Claude Code. Start a new session and ask Claude to help you build an Arbitrum dApp."
```

