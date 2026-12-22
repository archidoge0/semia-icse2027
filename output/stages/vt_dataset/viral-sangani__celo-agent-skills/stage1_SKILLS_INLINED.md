--- 

name: celo-dev 

description: End-to-end Celo development playbook (Feb 2026). Prefer viem for all client/transaction code (native fee currency support via CIP-64). Use thirdweb for wallet connection and React dApps. Foundry for smart contract development. Covers fee abstraction (pay gas in USDC/USDT/USDm), MiniPay Mini Apps, stablecoin integration, and AI agent infrastructure (ERC-8004 trust + x402 payments). 

user-invocable: true 

---



# Celo Development Skill (viem-first)  



## What this Skill is for  



Use this Skill when the user asks for: 

- Celo dApp UI work (React / Next.js) 

- Wallet connection + fee currency selection 

- Transactions paying gas in stablecoins (USDC, USDT, USDm) 

- MiniPay Mini App development 

- Smart contract development, testing, and deployment 

- Stablecoin integration (Mento + bridged) 

- AI agent infrastructure (ERC-8004 identity/reputation, x402 payments)



## Default stack decisions (opinionated)  



### 1. Client SDK: viem first



- **viem is REQUIRED** for fee abstraction (ethers.js/web3.js don't support `feeCurrency`) 

- Use `viem/celo` for Celo-specific transaction serialization 

- Never use ethers.js for new Celo projects  



```typescript 

import { createWalletClient, custom } from "viem"; 

import { celo } from "viem/chains";  



const walletClient = createWalletClient({   

  chain: celo,   

  transport: custom(window.ethereum), 

}); 

```



### 2. UI & Wallets: thirdweb  



- Use thirdweb SDK for wallet connection and React components 

- `ConnectButton` supports 500+ wallets including MiniPay 

- Built-in support for Celo chains  



```typescript 

import { ConnectButton } from "thirdweb/react"; 

import { celo } from "thirdweb/chains";  



<ConnectButton client={client} chain={celo} /> 

``` 



### 3. Fee Abstraction: always offer stablecoin gas  



Celo's killer feature: pay gas fees in ERC-20 tokens without paymasters or relayers.  



- Use **adapter addresses** for 6-decimal tokens (USDC, USDT) - adapters normalize decimals 

- Use **token addresses** directly for 18-decimal tokens (USDm, EURm, REALm) - no adapter needed 

- Requires viem (ethers.js/web3.js don't support `feeCurrency`) 

- Only works with Celo-native wallets (MiniPay) or custom implementations  



```typescript 

import { serializeTransaction } from "viem/celo"; 

import { parseGwei, parseEther } from "viem";  



// For 6-decimal tokens (USDC, USDT): use ADAPTER address 

const USDC_ADAPTER = "0x2F25deB3848C207fc8E0c34035B3Ba7fC157602B";  



// For 18-decimal tokens (USDm, EURm): use TOKEN address directly 

const USDM_TOKEN = "0x765DE816845861e75A25fCA122bb6898B8B1282a";  



const serialized = serializeTransaction({   

  chainId: 42220,   

  gas: 21001n,   

  feeCurrency: USDC_ADAPTER, // or USDM_TOKEN for USDm   

  maxFeePerGas: parseGwei("20"),   

  maxPriorityFeePerGas: parseGwei("2"),   

  nonce: 69,   

  to: "0x1234512345123451234512345123451234512345",   

  value: parseEther("0.01"), 

}); 

```



### 4. Smart Contracts: Foundry  



- Use Foundry (forge, cast, anvil) for all contract development 

- Fast compilation, powerful testing, built-in fuzzing 

- Native Celo verification support via Celoscan API  



```bash 

# Install Foundry 

curl -L https://foundry.paradigm.xyz | bash && foundryup  



# Create project 

forge init my-project && cd my-project  



# Deploy to Celo Sepolia 

forge script script/Deploy.s.sol \   

  --rpc-url https://forno.celo-sepolia.celo-testnet.org \   

  --broadcast --verify 

```



### 5. MiniPay: mobile-first stablecoin UX  



- Detect MiniPay via `window.ethereum?.isMiniPay` 

- Users have stablecoins (USDm, USDC), not CELO 

- Hide "Connect Wallet" button - connection is implicit 

- Test via MiniPay Site Tester with ngrok  



```typescript 

function isMiniPay(): boolean {   

  return typeof window !== "undefined" &&          

      window.ethereum?.isMiniPay === true; 

} 

```



### 6. AI Agents: ERC-8004 + x402  



For AI agent development on Celo: 

- **ERC-8004**: On-chain identity, reputation, and trust verification 

- **x402**: HTTP-native micropayments with stablecoins  



```typescript 

// Verify agent trust before interaction 

const summary = await reputationRegistry.getSummary(agentId); 

if (summary.averageScore >= 80) {   

  // Make paid request to trusted agent   

  const response = await fetchWithPayment(serviceUrl); 

} 

```



## Operating procedure  



### 1. Classify the task layer  



| Layer | Tools | 

|-------|-------| 

| UI/wallet/hooks | viem + thirdweb | 

| Scripts/backend | viem directly | 

| Smart contracts | Foundry (forge) | 

| MiniPay apps | MiniPay detection + stablecoin UX | 

| AI agents | ERC-8004 + x402 |



### 2. Pick the right fee currency approach  



| Scenario | Approach | 

|----------|----------| 

| User has MiniPay | Offer fee currency selection | 

| User has MetaMask | Must pay in CELO (no fee abstraction) | 

| Server-side/scripts | Always use fee currency with viem |



### 3. Implement with Celo-specific correctness  



Always be explicit about: 

- **Network**: Mainnet (42220) vs Sepolia (11142220) 

- **Fee currency**: Adapter address (6-decimal) vs token address (18-decimal) 

- **Wallet compatibility**: MiniPay supports fee abstraction, MetaMask does not



### 4. Add tests  



- Test both CELO and fee currency transactions separately 

- Test wallet connection with MiniPay detection 

- For contracts, use `forge test` with fuzzing 

- For MiniPay apps, test in Site Tester on real device



### 5. Deliverables  



When implementing changes, provide: 

- Exact files changed 

- Commands to install/build/test/deploy 

- Fee currency addresses used (mainnet vs testnet) 

- Wallet compatibility notes 



## Quick reference  



### Networks  



| Network | Chain ID | RPC Endpoint | Explorer | 

|---------|----------|--------------|----------| 

| Mainnet | 42220 | https://forno.celo.org | https://celoscan.io | 

| Sepolia | 11142220 | https://forno.celo-sepolia.celo-testnet.org | https://sepolia.celoscan.io |



### Fee Currency Addresses - Mainnet  



**Why adapters?** Celo's gas calculations use 18 decimals internally. Tokens with different decimals (like USDC/USDT with 6 decimals) need adapter contracts to normalize the decimal conversion. Native Mento stablecoins (USDm, EURm, REALm) are already 18 decimals, so you use their token address directly.



| Token | Decimals | feeCurrency Address | Type | 

|-------|----------|---------------------|------| 

| USDC | 6 | 0x2F25deB3848C207fc8E0c34035B3Ba7fC157602B | Adapter | 

| USDT | 6 | 0x0e2a3e05bc9a16f5292a6170456a710cb89c6f72 | Adapter | 

| USDm | 18 | 0x765DE816845861e75A25fCA122bb6898B8B1282a | Token (no adapter needed) | 

| EURm | 18 | 0xD8763CBa276a3738E6DE85b4b3bF5FDed6D6cA73 | Token (no adapter needed) | 

| REALm | 18 | 0xe8537a3d056DA446677B9E9d6c5dB704EaAb4787 | Token (no adapter needed) |



### Fee Currency Addresses - Celo Sepolia  



| Token | Decimals | feeCurrency Address | Type | 

|-------|----------|---------------------|------| 

| USDC | 6 | 0x4822e58de6f5e485eF90df51C41CE01721331dC0 | Adapter | 

| USDm | 18 | 0xdE9e4C3ce781b4bA68120d6261cbad65ce0aB00b | Token (no adapter needed) | 

| EURm | 18 | 0xA99dC247d6b7B2E3ab48a1fEE101b83cD6aCd82a | Token (no adapter needed) | 



### Core Protocol Contracts - Mainnet  



| Contract | Address | 

|----------|---------| 

| CELO Token | 0x471EcE3750Da237f93B8E339c536989b8978a438 | 

| FeeCurrencyDirectory | 0x15F344b9E6c3Cb6F0376A36A64928b13F62C6276 | 

| Registry | 0x000000000000000000000000000000000000ce10 |



### Stablecoin Tokens - Mainnet  



| Token | Address | Decimals | 

|-------|---------|----------| 

| USDm | 0x765DE816845861e75A25fCA122bb6898B8B1282a | 18 | 

| EURm | 0xD8763CBa276a3738E6DE85b4b3bF5FDed6D6cA73 | 18 | 

| USDC | 0xcebA9300f2b948710d2653dD7B07f33A8B32118C | 6 | 

| USDT | 0x48065fbbe25f71c9282ddf5e1cd6d6a887483d5e | 6 | 





## Progressive disclosure (read when needed)  



Detailed documentation for each topic is available in the [celo-org/agent-skills](https://github.com/celo-org/agent-skills) repository:



### Client & Frontend 

- [viem](https://raw.githubusercontent.com/celo-org/agent-skills/main/skills/viem/SKILL.md) - TypeScript client with fee currency support 

- [wagmi](https://raw.githubusercontent.com/celo-org/agent-skills/main/skills/wagmi/SKILL.md) - React hooks for Celo dApps 

- [thirdweb](https://raw.githubusercontent.com/celo-org/agent-skills/main/skills/thirdweb/SKILL.md) - Full-stack Web3 development 

- [evm-wallet-integration](https://raw.githubusercontent.com/celo-org/agent-skills/main/skills/evm-wallet-integration/SKILL.md) - Wallet connection patterns



### Celo Features 

- [fee-abstraction](https://raw.githubusercontent.com/celo-org/agent-skills/main/skills/fee-abstraction/SKILL.md) - Pay gas with stablecoins 

- [minipay-integration](https://raw.githubusercontent.com/celo-org/agent-skills/main/skills/minipay-integration/SKILL.md) - MiniPay Mini App development 

- [celo-stablecoins](https://raw.githubusercontent.com/celo-org/agent-skills/main/skills/celo-stablecoins/SKILL.md) - USDT, USDC, USDm, EURm, BRLm, XOFm, KESm, PHPm, COPm, NGNm, GHSm, GBPm, ZARm, CADm, AUDm, CHFm, JPYm, BRLA, VCHF, VEUR, VGBP, USDGLO, agEURA + COPM

- [celo-rpc](https://raw.githubusercontent.com/celo-org/agent-skills/main/skills/celo-rpc/SKILL.md) - Blockchain interaction via RPC



### Smart Contracts 

- [evm-foundry](https://raw.githubusercontent.com/celo-org/agent-skills/main/skills/evm-foundry/SKILL.md) - Foundry development (recommended) 

- [contract-verification](https://raw.githubusercontent.com/celo-org/agent-skills/main/skills/contract-verification/SKILL.md) - Celoscan, Blockscout, Sourcify



### AI Agent Infrastructure 

- [8004](https://raw.githubusercontent.com/celo-org/agent-skills/main/skills/8004/SKILL.md) - ERC-8004 Agent Trust Protocol 

- [x402](https://raw.githubusercontent.com/celo-org/agent-skills/main/skills/x402/SKILL.md) - HTTP-native agent payments



### DeFi & Bridging 

- [celo-defi](https://raw.githubusercontent.com/celo-org/agent-skills/main/skills/celo-defi/SKILL.md) - DeFi protocol integration 

- [bridging](https://raw.githubusercontent.com/celo-org/agent-skills/main/skills/bridging/SKILL.md) - Asset bridging to/from Celo



### Scaffolding 

- [celo-composer](https://raw.githubusercontent.com/celo-org/agent-skills/main/skills/celo-composer/SKILL.md) - Project templates and scaffolding



## Official Documentation  

- [Token Contracts](https://docs.celo.org/tooling/contracts/token-contracts) - All token addresses 

- [Core Contracts](https://docs.celo.org/tooling/contracts/core-contracts) - Protocol contract addresses 

- [Fee Currency](https://docs.celo.org/developer/fee-currency) - Fee abstraction guide 

- [MiniPay](https://docs.celo.org/build-with-celo/minipay) - Mini App development 



## Why Celo?  

- **Fee abstraction**: Pay gas in stablecoins without paymasters 

- **Sub-second finality**: ~1 second block times 

- **Low fees**: Gas costs under $0.001 

- **Mobile-first**: MiniPay with 12.6M activations 

- **AI-native**: ERC-8004 trust + x402 payments built for agents 

- **Stablecoin ecosystem**: Native USDT, USDC, USDm, EURm, BRLm, XOFm, KESm, PHPm, COPm, NGNm, GHSm, GBPm, ZARm, CADm, AUDm, CHFm, JPYm, BRLA, VCHF, VEUR, VGBP, USDGLO, agEURA + COPM

## [Additional Markdown]

### skills/8004/SKILL.md

---
name: 8004
description: ERC-8004 Agent Trust Protocol for AI agent identity, reputation, and validation on Celo. Use when building AI agents that need identity registration, reputation tracking, or trust verification across organizational boundaries.
license: Apache-2.0
metadata:
  author: celo-org
  version: "1.0.0"
---

# ERC-8004: Agent Trust Protocol

ERC-8004 establishes trust infrastructure for autonomous AI agents, enabling them to discover, identify, and evaluate other agents across organizational boundaries.

## When to Use

- Registering an AI agent's identity on-chain
- Building reputation systems for AI agents
- Verifying agent identity before interactions
- Querying agent reputation and feedback
- Implementing trust-based agent interactions

## Core Concepts

### The Three Registries

| Registry | Purpose | Key Functions |
|----------|---------|---------------|
| **Identity Registry** | Agent discovery via ERC-721 NFTs | `register()`, `agentURI()` |
| **Reputation Registry** | Feedback and attestations | `giveFeedback()`, `getSummary()` |
| **Validation Registry** | Verification hooks | Custom validators |

### Protocol Stack Position

```
Application Layer (Agent Apps, Marketplaces)
    ↓
Trust Layer (ERC-8004) ← This skill
    ↓
Payment Layer (x402)
    ↓
Communication Layer (A2A, MCP)
```

## Installation

```bash
# JavaScript/TypeScript
npm install @chaoschain/sdk

# Python
pip install chaoschain-sdk
```

## Contract Addresses

### Celo Mainnet

| Contract | Address |
|----------|---------|
| Identity Registry | Coming Soon (Q1 2026) |
| Reputation Registry | Coming Soon (Q1 2026) |

### Celo Sepolia (Testnet)

| Contract | Address |
|----------|---------|
| Identity Registry | Coming Soon |
| Reputation Registry | Coming Soon |

## Agent Registration

### 1. Create Registration File

Create an agent registration file describing endpoints and capabilities:

```json
{
  "type": "Agent",
  "name": "My AI Agent",
  "description": "Description of capabilities",
  "image": "ipfs://Qm...",
  "endpoints": [
    {
      "type": "a2a",
      "url": "https://example.com/.well-known/agent.json"
    },
    {
      "type": "mcp",
      "url": "https://example.com/mcp"
    },
    {
      "type": "wallet",
      "address": "0x...",
      "chainId": 42220
    }
  ],
  "supportedTrust": ["reputation", "validation", "tee"]
}
```

### 2. Upload to IPFS

```javascript
import { upload } from "@chaoschain/sdk";

const agentMetadata = {
  type: "Agent",
  name: "My AI Agent",
  description: "AI agent for DeFi operations",
  // ...
};

const agentURI = await upload(agentMetadata);
// Returns: ipfs://QmYourRegistrationFile
```

### 3. Register Agent

```javascript
import { IdentityRegistry } from '@chaoschain/sdk';
import { createPublicClient, http } from 'viem';
import { celo } from 'viem/chains';

const client = createPublicClient({
  chain: celo,
  transport: http('https://forno.celo.org'),
});

const registry = new IdentityRegistry(client);

// Register and get agent ID
const tx = await registry.register(agentURI);
const agentId = tx.events.Transfer.returnValues.tokenId;

console.log('Agent registered with ID:', agentId);
```

## Reputation System

### Give Feedback

```javascript
import { ReputationRegistry } from '@chaoschain/sdk';

const reputation = new ReputationRegistry(client);

await reputation.giveFeedback(
  agentId,           // Agent ID to review
  85,                // score (0-100)
  0,                 // decimals
  'starred',         // tag1: category
  '',                // tag2: optional
  'https://agent.example.com',  // endpoint used
  'ipfs://QmDetailedFeedback',  // detailed feedback URI
  feedbackHash       // keccak256 of feedback content
);
```

### Common Feedback Tags

| Tag | Measures | Example |
|-----|----------|---------|
| `starred` | Quality rating (0-100) | 87/100 |
| `uptime` | Endpoint uptime % | 99.77% |
| `successRate` | Task success rate % | 89% |
| `responseTime` | Response time (ms) | 560ms |
| `reachable` | Endpoint reachable | true/false |

### Query Reputation

```javascript
// Get all feedback for an agent
const feedback = await reputation.readAllFeedback(agentId);

// Get aggregated summary
const summary = await reputation.getSummary(agentId);
console.log('Average rating:', summary.averageScore);
console.log('Total reviews:', summary.totalFeedback);
```

## Trust Verification Workflow

```javascript
import { IdentityRegistry, ReputationRegistry } from '@chaoschain/sdk';

async function verifyAndInteract(targetAgentId, minReputation = 70) {
  // 1. Verify identity
  const identity = await identityRegistry.getAgent(targetAgentId);
  if (!identity) {
    throw new Error('Agent not registered');
  }

  // 2. Check reputation
  const summary = await reputationRegistry.getSummary(targetAgentId);
  if (summary.averageScore < minReputation) {
    throw new Error(`Agent reputation ${summary.averageScore} below threshold ${minReputation}`);
  }

  // 3. Get endpoint
  const agentData = await fetch(identity.agentURI).then(r => r.json());
  const endpoint = agentData.endpoints.find(e => e.type === 'a2a');

  // 4. Interact with verified agent
  const result = await interactWithAgent(endpoint.url);

  // 5. Submit feedback
  await reputationRegistry.giveFeedback(
    targetAgentId,
    result.success ? 90 : 30,
    0,
    result.success ? 'starred' : 'failed',
    '',
    endpoint.url,
    '',
    ''
  );

  return result;
}
```

## Integration with x402 Payments

ERC-8004 and x402 work together for trustworthy paid agent interactions:

```javascript
import { IdentityRegistry, ReputationRegistry } from '@chaoschain/sdk';
import { wrapFetchWithPayment } from 'thirdweb/x402';

async function payTrustedAgent(agentId, serviceUrl) {
  // 1. Verify trust
  const summary = await reputationRegistry.getSummary(agentId);
  if (summary.averageScore < 80) {
    throw new Error('Agent not trusted enough for payment');
  }

  // 2. Make paid request
  const fetchWithPayment = wrapFetchWithPayment({
    client,
    account,
    paymentOptions: { maxValue: "1000000" },
  });

  const response = await fetchWithPayment(serviceUrl);
  return response.json();
}
```

## Use Cases

### DeFi Trading Agents

Verify strategy agents before delegating funds:

```javascript
const strategyAgents = await identityRegistry.searchByCapability('defi-trading');
const trustedAgents = [];

for (const agent of strategyAgents) {
  const summary = await reputationRegistry.getSummary(agent.id);
  if (summary.averageScore >= 85 && summary.totalFeedback >= 100) {
    trustedAgents.push(agent);
  }
}
```

### Multi-Agent Workflows

Coordinate trusted agents for complex tasks:

```javascript
const workflow = {
  research: await findTrustedAgent('research', 80),
  analysis: await findTrustedAgent('analysis', 85),
  execution: await findTrustedAgent('execution', 90),
};

// Execute with trust-verified agents
await executeWorkflow(workflow);
```

## Validation Registry

For high-stakes operations, use Validation Registry for additional verification:

| Model | Mechanism | Best For |
|-------|-----------|----------|
| **Reputation-based** | Client feedback | Low-stake, frequent |
| **Crypto-economic** | Stake + slashing | Medium-stake financial |
| **zkML** | Zero-knowledge proofs | Privacy-preserving |
| **TEE Attestation** | Hardware isolation | High-assurance |

## Celo Network Reference

| Network | Chain ID | RPC Endpoint |
|---------|----------|--------------|
| Celo Mainnet | 42220 | https://forno.celo.org |
| Celo Sepolia | 11142220 | https://forno.celo-sepolia.celo-testnet.org |

## Additional Resources

- [EIP Specification](https://eips.ethereum.org/EIPS/eip-8004)
- [Official Website](https://www.8004.org)
- [Learning Portal](https://www.8004.org/learn)
- [Contracts Repository](https://github.com/erc-8004/erc-8004-contracts)
- [Builder Program](http://bit.ly/8004builderprogram)

## Related Skills

- [x402](../x402/SKILL.md) - Payment layer for AI agents
- [celo-rpc](../celo-rpc/SKILL.md) - Celo blockchain interaction
- [viem](../viem/SKILL.md) - TypeScript Ethereum library

### skills/bridging/SKILL.md

---
name: bridging
description: Bridge assets to and from Celo. Use when transferring tokens between Celo and other chains like Ethereum.
license: Apache-2.0
metadata:
  author: celo-org
  version: "1.0.0"
---

# Bridging to Celo

This skill covers bridging assets between Celo and other blockchains, including native bridges and third-party solutions.

## When to Use

- Transferring assets from Ethereum to Celo
- Bridging tokens from Celo to other chains
- Integrating cross-chain functionality
- Building multi-chain applications

## Bridge Options

### Native Bridge

| Bridge | Mainnet | Testnet |
|--------|---------|---------|
| Superbridge | https://superbridge.app/celo | https://testnets.superbridge.app |

Native bridge provides direct transfers between Celo L2 and Ethereum L1 via the OP Stack standard bridge.

Source: https://docs.celo.org/tooling/bridges

### Third-Party Bridges

| Bridge | URL | Description |
|--------|-----|-------------|
| Squid Router V2 | https://v2.app.squidrouter.com | Cross-chain routing via Axelar |
| LayerZero | https://layerzero.network | Omnichain interoperability protocol |
| Jumper Exchange | https://jumper.exchange | Multi-chain DEX aggregator |
| Portal (Wormhole) | https://portalbridge.com | Decentralized interoperability layer |
| AllBridge | https://app.allbridge.io/bridge | EVM and non-EVM chains |
| Satellite (Axelar) | https://satellite.money | Axelar network bridge |
| Transporter (CCIP) | https://www.transporter.io | Chainlink CCIP bridge |
| Layerswap | https://layerswap.io/app | 60+ chains, 15+ CEX integrations |
| Hyperlane Nexus | https://www.usenexus.org | Messaging and interoperability |
| Mach Exchange | https://www.mach.exchange | Cross-chain exchange |
| Galaxy | https://galaxy.exchange/swap | Native DEX on Celo |
| SmolRefuel | https://smolrefuel.com | Gasless refueling |
| USDT0 | https://usdt0.to | Native USDT via LayerZero OFT |

Source: https://docs.celo.org/home/bridged-tokens/bridges

## Native ETH Bridging

Bridge native ETH from Ethereum to Celo as WETH.

### Contract Addresses

**Ethereum Mainnet → Celo:**

| Contract | Address |
|----------|---------|
| SuperBridgeETHWrapper (L1) | 0x3bC7C4f8Afe7C8d514c9d4a3A42fb8176BE33c1e |
| L1 Standard Bridge | 0x9C4955b92F34148dbcfDCD82e9c9eCe5CF2badfe |
| L1 WETH | 0xc02aaa39b223fe8d0a0e5c4f27ead9083c756cc2 |
| L2 WETH (Celo) | 0xD221812de1BD094f35587EE8E174B07B6167D9Af |

**Sepolia Testnet → Celo Sepolia:**

| Contract | Address |
|----------|---------|
| SuperBridgeETHWrapper (L1) | 0x523e358dFd0c4e98F3401DAc7b1879445d377e37 |
| L1 Standard Bridge | 0xec18a3c30131a0db4246e785355fbc16e2eaf408 |
| L1 WETH | 0x7b79995e5f793A07Bc00c21412e50Ecae098E7f9 |
| L2 WETH (Celo Sepolia) | 0x2cE73DC897A3E10b3FF3F86470847c36ddB735cf |

### Bridge ETH to Celo

```typescript
import { createWalletClient, custom, parseEther } from "viem";
import { mainnet } from "viem/chains";

const SUPERBRIDGE_WRAPPER = "0x3bC7C4f8Afe7C8d514c9d4a3A42fb8176BE33c1e";

const WRAPPER_ABI = [
  {
    name: "wrapAndBridge",
    type: "function",
    stateMutability: "payable",
    inputs: [
      { name: "_minGasLimit", type: "uint32" },
      { name: "_extraData", type: "bytes" },
    ],
    outputs: [],
  },
] as const;

async function bridgeETHToCelo(amount: string): Promise<string> {
  const walletClient = createWalletClient({
    chain: mainnet,
    transport: custom(window.ethereum),
  });

  const [address] = await walletClient.getAddresses();

  const hash = await walletClient.writeContract({
    address: SUPERBRIDGE_WRAPPER,
    abi: WRAPPER_ABI,
    functionName: "wrapAndBridge",
    args: [200000, "0x"],
    value: parseEther(amount),
  });

  return hash;
}
```

## Natively Bridged Tokens

These tokens have official bridges from Ethereum via native bridge:

| Token | L1 Address (Ethereum) | L2 Address (Celo) |
|-------|----------------------|-------------------|
| WETH | 0xc02aaa39b223fe8d0a0e5c4f27ead9083c756cc2 | 0xD221812de1BD094f35587EE8E174B07B6167D9Af |
| WBTC | 0x2260fac5e5542a773aa44fbcfedf7c193bc2c599 | 0x8aC2901Dd8A1F17a1A4768A6bA4C3751e3995B2D |
| DAI | 0x6B175474E89094C44Da98b954EedeAC495271d0F | 0xac177de2439bd0c7659c61f373dbf247d1f41abe |
| AAVE | 0x7Fc66500c84A76Ad7e9c93437bFc5Ac33E2DDaE9 | 0xF6A54aff8c97f7AF3CC86dbaeE88aF6a7AaB6288 |
| LINK | 0x514910771af9ca656af840dff83e8264ecf986ca | 0xf630876008a4ed9249fb4cac978ba16827f52e91 |
| UNI | 0x1f9840a85d5af5bf1d1762f925bdaddc4201f984 | 0xeE571697998ec64e32B57D754D700c4dda2f2a0e |
| CRV | 0xD533a949740bb3306d119CC777fa900bA034cd52 | 0x75184c282e55a7393053f0b8F4F3E7BeAE067fdC |
| rETH | 0xae78736cd615f374d3085123a210448e74fc6393 | 0x55f3d16e6bd2b8b8e6599df6ef4593ce9dcae9ed |

Source: https://docs.celo.org/home/bridged-tokens

## Cross-Chain Messaging Protocols

For building cross-chain dApps:

| Protocol | URL | Celo Support |
|----------|-----|--------------|
| Chainlink CCIP | https://chain.link/cross-chain | Mainnet |
| Hyperlane | https://www.hyperlane.xyz | Mainnet, Sepolia |
| Wormhole | https://wormhole.com | Mainnet |
| LayerZero | https://layerzero.network | Mainnet |
| Axelar Network | https://axelar.network | Mainnet |

Source: https://docs.celo.org/tooling/bridges/cross-chain-messaging

## Using LI.FI SDK

For cross-chain swaps and bridges:

```typescript
import { createConfig, getQuote, executeRoute } from "@lifi/sdk";

// Initialize LI.FI
createConfig({
  integrator: "your-app-name",
});

// Get bridge quote
const quote = await getQuote({
  fromChain: 1, // Ethereum
  toChain: 42220, // Celo
  fromToken: "0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48", // USDC on Ethereum
  toToken: "0xcebA9300f2b948710d2653dD7B07f33A8B32118C", // USDC on Celo
  fromAmount: "1000000000", // 1000 USDC (6 decimals)
  fromAddress: userAddress,
});

// Execute the bridge
const result = await executeRoute(quote, {
  updateRouteHook: (route) => {
    console.log("Route updated:", route);
  },
});
```

## Bridge Considerations

### Security
- Native bridges (Superbridge) are the most secure
- Third-party bridges rely on their own security models
- Always verify contract addresses before bridging

### Timing
- Native L1→L2 bridges: ~15-20 minutes
- L2→L1 withdrawals: 7 days (challenge period)
- Third-party bridges: varies (minutes to hours)

### Fees
- Native bridges: gas fees only
- Third-party bridges: gas + bridge fees

## Dependencies

```json
{
  "dependencies": {
    "viem": "^2.0.0"
  }
}
```

For LI.FI integration:

```json
{
  "dependencies": {
    "@lifi/sdk": "^3.0.0"
  }
}
```

## Additional Resources

- [bridge-contracts.md](references/bridge-contracts.md) - All bridge contract addresses
- [bridged-tokens.md](references/bridged-tokens.md) - Complete list of bridged tokens

### skills/bridging/references/bridge-contracts.md

# Bridge Contract Addresses

## Native Bridge - Ethereum Mainnet to Celo

| Contract | Address | Chain |
|----------|---------|-------|
| SuperBridgeETHWrapper | 0x3bC7C4f8Afe7C8d514c9d4a3A42fb8176BE33c1e | Ethereum |
| L1 Standard Bridge | 0x9C4955b92F34148dbcfDCD82e9c9eCe5CF2badfe | Ethereum |
| L1 WETH | 0xc02aaa39b223fe8d0a0e5c4f27ead9083c756cc2 | Ethereum |
| L2 WETH | 0xD221812de1BD094f35587EE8E174B07B6167D9Af | Celo |

## Native Bridge - Sepolia to Celo Sepolia

| Contract | Address | Chain |
|----------|---------|-------|
| SuperBridgeETHWrapper | 0x523e358dFd0c4e98F3401DAc7b1879445d377e37 | Sepolia |
| L1 Standard Bridge | 0xec18a3c30131a0db4246e785355fbc16e2eaf408 | Sepolia |
| L1 WETH | 0x7b79995e5f793A07Bc00c21412e50Ecae098E7f9 | Sepolia |
| L2 WETH | 0x2cE73DC897A3E10b3FF3F86470847c36ddB735cf | Celo Sepolia |

## Cross-Chain Messaging Contracts

### Hyperlane

| Contract | Mainnet Address |
|----------|-----------------|
| Mailbox | Check Hyperlane docs |
| InterchainGasPaymaster | Check Hyperlane docs |

### Chainlink CCIP

| Contract | Mainnet Address |
|----------|-----------------|
| Router | Check Chainlink docs |
| OnRamp | Check Chainlink docs |

## Bridge URLs

| Bridge | Mainnet URL | Testnet URL |
|--------|-------------|-------------|
| Superbridge | https://superbridge.app/celo | https://testnets.superbridge.app |
| Squid Router V2 | https://v2.app.squidrouter.com | - |
| LayerZero | https://layerzero.network | - |
| Jumper Exchange | https://jumper.exchange | - |
| Portal (Wormhole) | https://portalbridge.com | - |
| AllBridge | https://app.allbridge.io/bridge | - |
| Satellite (Axelar) | https://satellite.money | - |
| Transporter (CCIP) | https://www.transporter.io | - |
| Layerswap | https://layerswap.io/app | - |
| Hyperlane Nexus | https://www.usenexus.org | - |
| Mach Exchange | https://www.mach.exchange | - |
| Galaxy | https://galaxy.exchange/swap | - |
| SmolRefuel | https://smolrefuel.com | - |
| USDT0 | https://usdt0.to | - |

Source: https://docs.celo.org/home/bridged-tokens/bridges

## Cross-Chain Messaging Protocol URLs

| Protocol | URL |
|----------|-----|
| Chainlink CCIP | https://chain.link/cross-chain |
| Hyperlane | https://www.hyperlane.xyz |
| Wormhole | https://wormhole.com |
| LayerZero | https://layerzero.network |
| Axelar Network | https://axelar.network |

Source: https://docs.celo.org/tooling/bridges/cross-chain-messaging

## Notes

- Native bridge contracts are maintained by Celo via OP Stack standard bridge
- Always verify addresses on block explorers before use
- Cross-chain messaging contract addresses may update - check official protocol documentation
- For testnet bridging, enable "Testnet" mode in Superbridge settings

### skills/bridging/references/bridged-tokens.md

# Bridged Tokens on Celo

## Natively Bridged Tokens (Ethereum → Celo)

These tokens are officially bridged via the native Celo bridge.

Source: https://docs.celo.org/home/bridged-tokens

### Stablecoins

| Token | Symbol | L1 Address (Ethereum) | L2 Address (Celo) |
|-------|--------|----------------------|-------------------|
| Dai | DAI | 0x6B175474E89094C44Da98b954EedeAC495271d0F | 0xac177de2439bd0c7659c61f373dbf247d1f41abe |
| crvUSD | crvUSD | 0xf939E0A03FB07F59A73314E73794Be0E57ac1b4E | 0x9efd56a126a0e3a8782db5fd5adb23a8dd9023c6 |
| LUSD | LUSD | 0x5f98805a4e8be255a32880fdec7f6728c6568ba0 | 0xef6379fa3090310862a42f6c732dba2f20880f0a |
| DOLA | DOLA | 0x865377367054516e17014CcdED1e7d814EDC9ce4 | 0x31f01af056b7e829bd41e59e8ba3d2313d2b0ff3 |

### Wrapped Assets

| Token | Symbol | L1 Address (Ethereum) | L2 Address (Celo) |
|-------|--------|----------------------|-------------------|
| Wrapped Ether | WETH | 0xc02aaa39b223fe8d0a0e5c4f27ead9083c756cc2 | 0xD221812de1BD094f35587EE8E174B07B6167D9Af |
| Wrapped Bitcoin | WBTC | 0x2260fac5e5542a773aa44fbcfedf7c193bc2c599 | 0x8aC2901Dd8A1F17a1A4768A6bA4C3751e3995B2D |
| Rocket Pool ETH | rETH | 0xae78736cd615f374d3085123a210448e74fc6393 | 0x55f3d16e6bd2b8b8e6599df6ef4593ce9dcae9ed |
| Savings DAI | sDAI | 0x83F20F44975D03b1b09e64809B757c47f942BEeA | 0x4c430944d20410a16d5cec69b0cb66541b00a817 |

### DeFi Tokens

| Token | Symbol | L1 Address (Ethereum) | L2 Address (Celo) |
|-------|--------|----------------------|-------------------|
| 1inch | 1INCH | 0x111111111117dC0aa78b770fA6A738034120C302 | 0x28ba8d26f5f6710f42170ee545a0c953ca4997b9 |
| Aave | AAVE | 0x7Fc66500c84A76Ad7e9c93437bFc5Ac33E2DDaE9 | 0xF6A54aff8c97f7AF3CC86dbaeE88aF6a7AaB6288 |
| Across Protocol | ACX | 0x44108f0223A3C3028F5Fe7AEC7f9bb2E66beF82F | 0x3a05ef6467309f388f90bcc3d79a522e6c39fabb |
| Chainlink | LINK | 0x514910771af9ca656af840dff83e8264ecf986ca | 0xf630876008a4ed9249fb4cac978ba16827f52e91 |
| Curve DAO | CRV | 0xD533a949740bb3306d119CC777fa900bA034cd52 | 0x75184c282e55a7393053f0b8F4F3E7BeAE067fdC |
| PoolTogether | POOL | 0x0cec1a9154ff802e7934fc916ed7ca50bde6844e | 0xe00892b8636f0c7450177f89717539d656d870fb |
| Rocket Pool | RPL | 0xD33526068D116cE69F19A9ee46F0bd304F21A51f | 0x73a363ed1526f5e02be99f51c59400a2c508312c |

### Governance Tokens

| Token | Symbol | L1 Address (Ethereum) | L2 Address (Celo) |
|-------|--------|----------------------|-------------------|
| Uniswap | UNI | 0x1f9840a85d5af5bf1d1762f925bdaddc4201f984 | 0xeE571697998ec64e32B57D754D700c4dda2f2a0e |
| Maker | MKR | 0x9f8f72aa9304c8b593d555f12ef6589cc3a579a2 | 0x918b13745de61380d5d3efddf51244c369f101d5 |
| Lido DAO | LDO | 0x5A98FcBEA516Cf06857215779Fd812CA3beF1B32 | 0x6981f932c2ec5f9e15d44d7ef46859a133f544dd |
| UMA | UMA | 0x04Fa0d235C4abf4BcF4787aF4CF447DE572eF828 | 0x4672ecbd03a1f93dd67310caecd3a8ef6397e72a |
| Gitcoin | GTC | 0xde30da39c46104798bb5aa3fe8b9e0e1f348163f | 0xa80e318dc786c58b8bcb692579764f56f89ab27e |
| Worldcoin | WLD | 0x163f8C2467924be0ae7B5347228CABF260318753 | 0x88c400d871829e381b53b55eee79145b4287461a |

### Commodity Tokens

| Token | Symbol | L1 Address (Ethereum) | L2 Address (Celo) |
|-------|--------|----------------------|-------------------|
| Tether Gold | XAUt | 0x68749665FF8D2d112Fa859AA293F07A622782F38 | 0x3776228836bfcfc87cac36c28830b67759c02707 |

## Celo Native Tokens

| Token | Symbol | Address | Decimals |
|-------|--------|---------|----------|
| Celo | CELO | Native | 18 |
| Celo (wrapped) | CELO | 0x471EcE3750Da237f93B8E339c536989b8978a438 | 18 |
| Mento Dollar | USDm | 0x765de816845861e75a25fca122bb6898b8b1282a | 18 |
| Mento Euro | EURm | 0xd8763cba276a3738e6de85b4b3bf5fded6d6ca73 | 18 |

## Additional Stablecoins on Celo

These stablecoins are available on Celo via various bridges:

| Token | Symbol | Address (Celo) | Decimals |
|-------|--------|----------------|----------|
| USD Coin | USDC | 0xcebA9300f2b948710d2653dD7B07f33A8B32118C | 6 |
| Tether USD | USDT | 0x48065fbbe25f71c9282ddf5e1cd6d6a887483d5e | 6 |

## Notes

- All bridged tokens maintain the same decimal precision as L1
- Always verify addresses on Celoscan before interacting
- L2 WETH on Celo is the canonical wrapped ETH for DeFi interactions
- Native bridge uses OP Stack standard bridge contracts

### skills/celo-composer/SKILL.md

---
name: celo-composer
description: Scaffold Celo dApps with Celo Composer. Use when starting new Celo projects, creating MiniPay apps, or setting up development environments.
license: Apache-2.0
metadata:
  author: celo-org
  version: "1.0.0"
---

# Celo Composer

This skill covers using Celo Composer to scaffold Celo dApps with pre-configured templates.

## When to Use

- Starting a new Celo project
- Creating a MiniPay Mini App
- Setting up a Farcaster Miniapp
- Need pre-configured Next.js + Web3 setup

## Quick Start

### Interactive Mode

```bash
npx @celo/celo-composer@latest create
```

Follow the prompts to select your options.

### With Project Name

```bash
npx @celo/celo-composer@latest create my-celo-app
```

### Non-Interactive (Flags)

```bash
npx @celo/celo-composer@latest create my-celo-app \
  --template basic \
  --wallet-provider rainbowkit \
  --contracts hardhat
```

### Quick Start with Defaults

```bash
npx @celo/celo-composer@latest create my-celo-app --yes
```

## Templates

| Template | Description | Use Case |
|----------|-------------|----------|
| `basic` | Standard Next.js 14+ dApp | General web3 applications |
| `minipay` | Mobile-first MiniPay app | MiniPay Mini Apps |
| `farcaster-miniapp` | Farcaster SDK + Frame | Farcaster integrations |
| `ai-chat` | Standalone chat application | AI-powered dApps |

### Create MiniPay App

```bash
npx @celo/celo-composer@latest create -t minipay
```

### Create Farcaster Miniapp

```bash
npx @celo/celo-composer@latest create -t farcaster-miniapp
```

## Configuration Options

### Wallet Providers

| Provider | Description |
|----------|-------------|
| `rainbowkit` | Popular wallet connection UI (default) |
| `thirdweb` | thirdweb Connect SDK |
| `none` | No wallet provider |

### Smart Contracts

| Option | Description |
|--------|-------------|
| `hardhat` | Hardhat development environment (default) |
| `foundry` | Foundry development environment |
| `none` | No smart contracts |

## Project Structure

```
my-celo-app/
├── apps/
│   ├── web/              # Next.js application
│   │   ├── app/          # App router pages
│   │   ├── components/   # React components
│   │   └── ...
│   └── contracts/        # Smart contracts (if selected)
│       ├── contracts/    # Solidity files
│       ├── scripts/      # Deployment scripts
│       └── test/         # Contract tests
├── packages/
│   ├── ui/               # Shared UI components
│   └── utils/            # Shared utilities
├── pnpm-workspace.yaml   # Workspace configuration
├── turbo.json            # Turborepo configuration
└── package.json
```

## Running the Project

```bash
cd my-celo-app

# Install dependencies
pnpm install

# Start development server
pnpm dev

# Build for production
pnpm build
```

## Tech Stack

- **Framework:** Next.js 14+ with App Router
- **Styling:** Tailwind CSS
- **Components:** shadcn/ui
- **Monorepo:** Turborepo + PNPM workspaces
- **Language:** TypeScript
- **Web3:** viem + wagmi (or thirdweb)

## Requirements

- Node.js 18.0.0 or higher
- PNPM (recommended) or npm/yarn

## Working with Contracts

If you selected Hardhat or Foundry:

### Hardhat

```bash
# Navigate to contracts
cd apps/contracts

# Compile
npx hardhat compile

# Test
npx hardhat test

# Deploy to Celo Sepolia
npx hardhat run scripts/deploy.ts --network celoSepolia
```

### Foundry

```bash
# Navigate to contracts
cd apps/contracts

# Build
forge build

# Test
forge test

# Deploy to Celo Sepolia
forge script script/Deploy.s.sol --rpc-url https://forno.celo-sepolia.celo-testnet.org --broadcast
```

## Environment Variables

Create `.env.local` in `apps/web/`:

```bash
# Required for wallet connection
NEXT_PUBLIC_WC_PROJECT_ID=your_walletconnect_project_id

# Optional: Alchemy API key
NEXT_PUBLIC_ALCHEMY_API_KEY=your_alchemy_key
```

Create `.env` in `apps/contracts/`:

```bash
PRIVATE_KEY=your_private_key
CELOSCAN_API_KEY=your_celoscan_api_key
```

## Customization

### Adding New Pages

Create files in `apps/web/app/`:

```tsx
// apps/web/app/my-page/page.tsx
export default function MyPage() {
  return <div>My Custom Page</div>;
}
```

### Adding Components

Add to `apps/web/components/` or shared `packages/ui/`:

```tsx
// apps/web/components/MyComponent.tsx
export function MyComponent() {
  return <div>My Component</div>;
}
```

## Additional Resources

- [templates.md](references/templates.md) - Detailed template documentation

### skills/celo-composer/references/templates.md

# Celo Composer Templates

## Basic Template

Standard Next.js 14+ dApp for general web3 applications.

### Create

```bash
npx @celo/celo-composer@latest create my-app --template basic
```

### Features

- Next.js 14+ with App Router
- Tailwind CSS styling
- shadcn/ui components
- Wallet connection (RainbowKit or thirdweb)
- Celo network configuration
- TypeScript

### Best For

- General dApps
- DeFi applications
- NFT platforms
- DAO interfaces

## MiniPay Template

Mobile-first template optimized for MiniPay wallet integration.

### Create

```bash
npx @celo/celo-composer@latest create my-app --template minipay
```

### Features

- Mobile-first responsive design
- MiniPay wallet detection
- Auto-connect when in MiniPay
- Lightweight bundle
- viem for transactions

### Best For

- MiniPay Mini Apps
- Payment applications
- Mobile-first dApps
- Emerging market apps

### MiniPay-Specific Code

```tsx
// Included in template
const isMiniPay = window.ethereum?.isMiniPay;

// Auto-connect in MiniPay
useEffect(() => {
  if (isMiniPay) {
    connectWallet();
  }
}, []);
```

## Farcaster Miniapp Template

Template for building Farcaster frames and miniapps.

### Create

```bash
npx @celo/celo-composer@latest create my-app --template farcaster-miniapp
```

### Features

- Farcaster SDK integration
- Frame support
- Farcaster auth
- Cast actions

### Best For

- Farcaster frames
- Social dApps
- Farcaster integrations

## AI Chat Template

Standalone chat application with AI integration.

### Create

```bash
npx @celo/celo-composer@latest create my-app --template ai-chat
```

### Features

- Chat UI components
- AI model integration hooks
- Message history
- Streaming responses

### Best For

- AI-powered dApps
- Chat applications
- AI agents

## Wallet Provider Options

### RainbowKit (Default)

```bash
npx @celo/celo-composer@latest create my-app --wallet-provider rainbowkit
```

Popular, well-designed wallet modal with support for many wallets.

### thirdweb

```bash
npx @celo/celo-composer@latest create my-app --wallet-provider thirdweb
```

thirdweb Connect SDK with embedded wallet support.

### None

```bash
npx @celo/celo-composer@latest create my-app --wallet-provider none
```

No wallet provider - add your own or use for MiniPay-only apps.

## Contract Options

### Hardhat

```bash
npx @celo/celo-composer@latest create my-app --contracts hardhat
```

Includes Hardhat setup with Celo network configuration.

### Foundry

```bash
npx @celo/celo-composer@latest create my-app --contracts foundry
```

Includes Foundry setup with Celo network configuration.

### None

```bash
npx @celo/celo-composer@latest create my-app --contracts none
```

Frontend only, no smart contract development environment.

## Common Combinations

### Full-Stack MiniPay App

```bash
npx @celo/celo-composer@latest create my-app \
  --template minipay \
  --wallet-provider none \
  --contracts hardhat
```

### Basic dApp with RainbowKit

```bash
npx @celo/celo-composer@latest create my-app \
  --template basic \
  --wallet-provider rainbowkit \
  --contracts hardhat
```

### Frontend Only

```bash
npx @celo/celo-composer@latest create my-app \
  --template basic \
  --wallet-provider rainbowkit \
  --contracts none
```

### skills/celo-defi/SKILL.md

---
name: celo-defi
description: Integrate DeFi protocols on Celo. Use when building swaps, lending, or liquidity applications with Uniswap, Aave, Ubeswap, or other DeFi protocols.
license: Apache-2.0
metadata:
  author: celo-org
  version: "1.0.0"
---

# Celo DeFi Integration

This skill covers integrating DeFi protocols on Celo, including Uniswap for swaps, Aave for lending/borrowing, and other protocols.

## When to Use

- Building swap functionality with Uniswap or Ubeswap
- Integrating lending/borrowing with Aave
- Creating liquidity provision features
- Building DeFi aggregators

## DeFi Protocols on Celo

### Decentralized Exchanges

| Protocol | Description |
|----------|-------------|
| Uniswap V3/V4 | Primary DEX with concentrated liquidity |
| Ubeswap | Celo-native DEX, mobile-optimized |
| Velodrome | Superchain DEX with liquidity mining |
| Carbon DeFi | Orderbook-like automated trading |

### Lending & Borrowing

| Protocol | Description |
|----------|-------------|
| Aave V3 | Decentralized lending (launched March 2025) |
| Credit Collective | On-chain private credit for RWAs |
| PWN | Fixed-rate lending |

### DEX Aggregators

| Protocol | Description |
|----------|-------------|
| LI.FI | Cross-chain aggregator |

### Liquidity & Yield

| Protocol | Description |
|----------|-------------|
| Steer Protocol | Automated liquidity strategies |
| Merkl | Liquidity provider rewards |

## Uniswap V3 Integration

### Contract Addresses - Mainnet (Chain ID: 42220)

| Contract | Address |
|----------|---------|
| Factory | 0xAfE208a311B21f13EF87E33A90049fC17A7acDEc |
| SwapRouter02 | 0x5615CDAb10dc425a742d643d949a7F474C01abc4 |
| QuoterV2 | 0x82825d0554fA07f7FC52Ab63c961F330fdEFa8E8 |
| NonfungiblePositionManager | 0x3d79EdAaBC0EaB6F08ED885C05Fc0B014290D95A |
| UniversalRouter | 0x643770E279d5D0733F21d6DC03A8efbABf3255B4 |
| Permit2 | 0x000000000022D473030F116dDEE9F6B43aC78BA3 |
| TickLens | 0x5f115D9113F88e0a0Db1b5033D90D4a9690AcD3D |
| Multicall2 | 0x633987602DE5C4F337e3DbF265303A1080324204 |

### Contract Addresses - Alfajores Testnet

| Contract | Address |
|----------|---------|
| Factory | 0x229Fd76DA9062C1a10eb4193768E192bdEA99572 |
| SwapRouter02 | 0x8C456F41A3883bA0ba99f810F7A2Da54D9Ea3EF0 |
| QuoterV2 | 0x3c1FCF8D6f3A579E98F4AE75EB0adA6de70f5673 |
| NonfungiblePositionManager | 0x0eC9d3C06Bc0A472A80085244d897bb604548824 |
| UniversalRouter | 0x84904B9E85F76a421223565be7b596d7d9A8b8Ce |
| Permit2 | 0x000000000022D473030F116dDEE9F6B43aC78BA3 |

### Simple Swap Example

```typescript
import { createWalletClient, custom, encodeFunctionData } from "viem";
import { celo } from "viem/chains";

const SWAP_ROUTER = "0x5615CDAb10dc425a742d643d949a7F474C01abc4";

const SWAP_ROUTER_ABI = [
  {
    name: "exactInputSingle",
    type: "function",
    stateMutability: "payable",
    inputs: [
      {
        name: "params",
        type: "tuple",
        components: [
          { name: "tokenIn", type: "address" },
          { name: "tokenOut", type: "address" },
          { name: "fee", type: "uint24" },
          { name: "recipient", type: "address" },
          { name: "amountIn", type: "uint256" },
          { name: "amountOutMinimum", type: "uint256" },
          { name: "sqrtPriceLimitX96", type: "uint160" },
        ],
      },
    ],
    outputs: [{ type: "uint256" }],
  },
] as const;

async function swapExactInput(
  tokenIn: string,
  tokenOut: string,
  amountIn: bigint,
  amountOutMin: bigint,
  fee: number = 3000
): Promise<string> {
  const walletClient = createWalletClient({
    chain: celo,
    transport: custom(window.ethereum),
  });

  const [address] = await walletClient.getAddresses();

  const hash = await walletClient.sendTransaction({
    account: address,
    to: SWAP_ROUTER,
    data: encodeFunctionData({
      abi: SWAP_ROUTER_ABI,
      functionName: "exactInputSingle",
      args: [
        {
          tokenIn: tokenIn as `0x${string}`,
          tokenOut: tokenOut as `0x${string}`,
          fee,
          recipient: address,
          amountIn,
          amountOutMinimum: amountOutMin,
          sqrtPriceLimitX96: 0n,
        },
      ],
    }),
  });

  return hash;
}
```

## Ubeswap Integration

Celo-native DEX with V2 and V3 support.

### Contract Addresses - Mainnet

| Contract | Address |
|----------|---------|
| V3 Factory | 0x67FEa58D5a5a4162cED847E13c2c81c73bf8aeC4 |
| V3 Universal Router | 0x3C255DED9B25f0BFB4EF1D14234BD2514d7A7A0d |
| V3 NFT Position Manager | 0x897387c7B996485c3AAa85c94272Cd6C506f8c8F |
| V2 Factory | 0x62d5b84bE28a183aBB507E125B384122D2C25fAE |
| V2 Router | 0xE3D8bd6Aed4F159bc8000a9cD47CffDb95F96121 |
| UBE Token | 0x71e26d0E519D14591b9dE9a0fE9513A398101490 |

## Aave V3 Integration

### Contract Addresses - Mainnet

| Contract | Address |
|----------|---------|
| Pool | 0x3E59A31363E2ad014dcbc521c4a0d5757d9f3402 |
| PoolAddressesProvider | 0x9F7Cf9417D5251C59fE94fB9147feEe1aAd9Cea5 |
| PoolConfigurator | 0x7567E3434CC1BEf724AB595e6072367Ef4914691 |
| Oracle | 0x1e693D088ceFD1E95ba4c4a5F7EeA41a1Ec37e8b |
| ACLManager | 0x7a12dCfd73C1B4cddf294da4cFce75FcaBBa314C |
| PoolDataProvider | 0x2e0f8D3B1631296cC7c56538D6Eb6032601E15ED |
| Collector | 0xC959439207dA5341B74aDcdAC59016aa9Be7E9E7 |

### Supported Assets

| Asset | Address | aToken |
|-------|---------|--------|
| USDC | 0xcebA9300f2b948710d2653dD7B07f33A8B32118C | 0xFF8309b9e99bfd2D4021bc71a362aBD93dBd4785 |
| USDT | 0x48065fbbe25f71c9282ddf5e1cd6d6a887483d5e | - |
| USDm | 0x765de816845861e75a25fca122bb6898b8b1282a | - |
| EURm | 0xd8763cba276a3738e6de85b4b3bf5fded6d6ca73 | - |
| CELO | 0x471EcE3750Da237f93B8E339c536989b8978a438 | - |
| WETH | 0xD221812de1BD094f35587EE8E174B07B6167D9Af | - |

### Supply Assets

```typescript
const AAVE_POOL = "0x3E59A31363E2ad014dcbc521c4a0d5757d9f3402";

const POOL_ABI = [
  {
    name: "supply",
    type: "function",
    stateMutability: "nonpayable",
    inputs: [
      { name: "asset", type: "address" },
      { name: "amount", type: "uint256" },
      { name: "onBehalfOf", type: "address" },
      { name: "referralCode", type: "uint16" },
    ],
    outputs: [],
  },
] as const;

async function supplyToAave(asset: string, amount: bigint): Promise<string> {
  const walletClient = createWalletClient({
    chain: celo,
    transport: custom(window.ethereum),
  });

  const [address] = await walletClient.getAddresses();

  // First approve the Pool to spend tokens
  const hash = await walletClient.writeContract({
    address: AAVE_POOL,
    abi: POOL_ABI,
    functionName: "supply",
    args: [asset as `0x${string}`, amount, address, 0],
  });

  return hash;
}
```

### Borrow Assets

```typescript
const POOL_ABI_BORROW = [
  {
    name: "borrow",
    type: "function",
    stateMutability: "nonpayable",
    inputs: [
      { name: "asset", type: "address" },
      { name: "amount", type: "uint256" },
      { name: "interestRateMode", type: "uint256" },
      { name: "referralCode", type: "uint16" },
      { name: "onBehalfOf", type: "address" },
    ],
    outputs: [],
  },
] as const;

async function borrowFromAave(
  asset: string,
  amount: bigint,
  interestRateMode: number = 2 // 2 = variable rate
): Promise<string> {
  const walletClient = createWalletClient({
    chain: celo,
    transport: custom(window.ethereum),
  });

  const [address] = await walletClient.getAddresses();

  const hash = await walletClient.writeContract({
    address: AAVE_POOL,
    abi: POOL_ABI_BORROW,
    functionName: "borrow",
    args: [asset as `0x${string}`, amount, BigInt(interestRateMode), 0, address],
  });

  return hash;
}
```

## Token Approval

Before interacting with DeFi protocols, approve token spending:

```typescript
const ERC20_ABI = [
  {
    name: "approve",
    type: "function",
    stateMutability: "nonpayable",
    inputs: [
      { name: "spender", type: "address" },
      { name: "amount", type: "uint256" },
    ],
    outputs: [{ type: "bool" }],
  },
] as const;

async function approveToken(
  token: string,
  spender: string,
  amount: bigint
): Promise<string> {
  const walletClient = createWalletClient({
    chain: celo,
    transport: custom(window.ethereum),
  });

  const [address] = await walletClient.getAddresses();

  const hash = await walletClient.writeContract({
    address: token as `0x${string}`,
    abi: ERC20_ABI,
    functionName: "approve",
    args: [spender as `0x${string}`, amount],
  });

  return hash;
}
```

## Fee Tiers (Uniswap V3)

| Fee | Use Case |
|-----|----------|
| 100 (0.01%) | Stable pairs (USDm/USDC) |
| 500 (0.05%) | Stable pairs |
| 3000 (0.3%) | Most pairs |
| 10000 (1%) | Exotic pairs |

## Dependencies

```json
{
  "dependencies": {
    "viem": "^2.0.0"
  }
}
```

For Aave integration:

```json
{
  "dependencies": {
    "@bgd-labs/aave-address-book": "^4.0.0"
  }
}
```

## Additional Resources

- [contract-addresses.md](references/contract-addresses.md) - All DeFi contract addresses

### skills/celo-defi/references/contract-addresses.md

# Celo DeFi Contract Addresses

## Uniswap V3 - Mainnet (Chain ID: 42220)

| Contract | Address |
|----------|---------|
| Factory | 0xAfE208a311B21f13EF87E33A90049fC17A7acDEc |
| SwapRouter02 | 0x5615CDAb10dc425a742d643d949a7F474C01abc4 |
| QuoterV2 | 0x82825d0554fA07f7FC52Ab63c961F330fdEFa8E8 |
| NonfungiblePositionManager | 0x3d79EdAaBC0EaB6F08ED885C05Fc0B014290D95A |
| UniversalRouter | 0x643770E279d5D0733F21d6DC03A8efbABf3255B4 |
| Permit2 | 0x000000000022D473030F116dDEE9F6B43aC78BA3 |
| TickLens | 0x5f115D9113F88e0a0Db1b5033D90D4a9690AcD3D |
| Multicall2 | 0x633987602DE5C4F337e3DbF265303A1080324204 |
| v3Staker | 0x6586FB35393abF7Ff454977a9b3c912d218791C6 |

Source: https://docs.uniswap.org/contracts/v3/reference/deployments/celo-deployments

## Uniswap V3 - Alfajores Testnet

| Contract | Address |
|----------|---------|
| Factory | 0x229Fd76DA9062C1a10eb4193768E192bdEA99572 |
| SwapRouter02 | 0x8C456F41A3883bA0ba99f810F7A2Da54D9Ea3EF0 |
| QuoterV2 | 0x3c1FCF8D6f3A579E98F4AE75EB0adA6de70f5673 |
| NonfungiblePositionManager | 0x0eC9d3C06Bc0A472A80085244d897bb604548824 |
| UniversalRouter | 0x84904B9E85F76a421223565be7b596d7d9A8b8Ce |
| Permit2 | 0x000000000022D473030F116dDEE9F6B43aC78BA3 |

Source: https://docs.uniswap.org/contracts/v3/reference/deployments/celo-deployments

## Uniswap V4 - Mainnet

| Contract | Address |
|----------|---------|
| PoolManager | 0x288dc841A52FCA2707c6947B3A777c5E56cd87BC |
| PositionManager | 0xf7965f3981e4d5bc383bfbcb61501763e9068ca9 |
| V4Quoter | 0x28566da1093609182dff2cb2a91cfd72e61d66cd |
| UniversalRouter | 0xcb695bc5d3aa22cad1e6df07801b061a05a0233a |

Source: https://docs.celo.org/tooling/contracts/uniswap-contracts

## Ubeswap - Mainnet

| Contract | Address |
|----------|---------|
| V3 Factory | 0x67FEa58D5a5a4162cED847E13c2c81c73bf8aeC4 |
| V3 Universal Router | 0x3C255DED9B25f0BFB4EF1D14234BD2514d7A7A0d |
| V3 NFT Position Manager | 0x897387c7B996485c3AAa85c94272Cd6C506f8c8F |
| V2 Factory | 0x62d5b84bE28a183aBB507E125B384122D2C25fAE |
| V2 Router | 0xE3D8bd6Aed4F159bc8000a9cD47CffDb95F96121 |
| UBE Token | 0x71e26d0E519D14591b9dE9a0fE9513A398101490 |
| V3 Farm Protocol | 0xA6E9069CB055a425Eb41D185b740B22Ec8f51853 |
| UBE Votable Staking | 0x388D611A57Ac15dCC1B937f287E5E908Ba5ff5c9 |

Source: https://docs.ubeswap.org/code-contracts/contract-addresses

## Aave V3 - Mainnet

| Contract | Address |
|----------|---------|
| Pool | 0x3E59A31363E2ad014dcbc521c4a0d5757d9f3402 |
| PoolAddressesProvider | 0x9F7Cf9417D5251C59fE94fB9147feEe1aAd9Cea5 |
| PoolConfigurator | 0x7567E3434CC1BEf724AB595e6072367Ef4914691 |
| Oracle | 0x1e693D088ceFD1E95ba4c4a5F7EeA41a1Ec37e8b |
| ACLManager | 0x7a12dCfd73C1B4cddf294da4cFce75FcaBBa314C |
| PoolDataProvider | 0x2e0f8D3B1631296cC7c56538D6Eb6032601E15ED |
| Collector | 0xC959439207dA5341B74aDcdAC59016aa9Be7E9E7 |
| ConfigEngine | 0xeFb0e084Ba4C1262D89D8d5C3Bb304c42A853311 |
| Pool Implementation | 0x4A1DDf2757666a474CcCEBA735A9f69ed22b75a8 |
| Default Incentives Controller | 0x4725A0FdbEB14A77964bC1C221eE3a7982263103 |

Source: https://github.com/bgd-labs/aave-address-book (AaveV3Celo.sol)

## Aave V3 Supported Assets - Mainnet

| Asset | Token Address | aToken Address |
|-------|---------------|----------------|
| USDC | 0xcebA9300f2b948710d2653dD7B07f33A8B32118C | 0xFF8309b9e99bfd2D4021bc71a362aBD93dBd4785 |
| USDT | 0x48065fbbe25f71c9282ddf5e1cd6d6a887483d5e | - |
| USDm | 0x765de816845861e75a25fca122bb6898b8b1282a | - |
| EURm | 0xd8763cba276a3738e6de85b4b3bf5fded6d6ca73 | - |
| CELO | 0x471EcE3750Da237f93B8E339c536989b8978a438 | - |
| WETH | 0xD221812de1BD094f35587EE8E174B07B6167D9Af | - |

## Common Tokens - Mainnet

| Token | Address | Decimals |
|-------|---------|----------|
| CELO (wrapped) | 0x471EcE3750Da237f93B8E339c536989b8978a438 | 18 |
| USDm | 0x765de816845861e75a25fca122bb6898b8b1282a | 18 |
| EURm | 0xd8763cba276a3738e6de85b4b3bf5fded6d6ca73 | 18 |
| USDC | 0xcebA9300f2b948710d2653dD7B07f33A8B32118C | 6 |
| USDT | 0x48065fbbe25f71c9282ddf5e1cd6d6a887483d5e | 6 |
| WETH | 0xD221812de1BD094f35587EE8E174B07B6167D9Af | 18 |

## Notes

- CELO is the native asset but has a wrapped version for DeFi interactions
- Always verify addresses on Celoscan before use
- Use the official Aave Address Book package for up-to-date addresses: `@bgd-labs/aave-address-book`

### skills/celo-rpc/SKILL.md

---
name: celo-rpc
description: Interact with Celo blockchain via RPC endpoints. Use when reading balances, transactions, blocks, and interacting with Celo via viem or cast.
license: Apache-2.0
metadata:
  author: celo-org
  version: "1.0.0"
---

# Celo RPC Interactions

This skill covers interacting with the Celo blockchain via RPC endpoints.

## When to Use

- Reading account balances (CELO and tokens)
- Querying transaction data
- Getting block information
- Interacting with Celo via viem or cast

## Network Information

| Network | Chain ID | RPC Endpoint |
|---------|----------|--------------|
| Celo Mainnet | 42220 | https://forno.celo.org |
| Celo Sepolia | 11142220 | https://forno.celo-sepolia.celo-testnet.org |

Forno is a rate-limited, best-effort service. For production, use a dedicated RPC provider.

### Alternative RPC Providers

| Provider | Mainnet | Testnet |
|----------|---------|---------|
| Alchemy | https://celo-mainnet.g.alchemy.com/v2/{API_KEY} | https://celo-sepolia.g.alchemy.com/v2/{API_KEY} |
| Infura | https://celo-mainnet.infura.io/v3/{API_KEY} | https://celo-sepolia.infura.io/v3/{API_KEY} |
| Ankr | https://rpc.ankr.com/celo | https://rpc.ankr.com/celo_testnet |
| QuickNode | Custom endpoint via dashboard | Custom endpoint via dashboard |

## Block Explorers

- **Celo Mainnet:** https://celoscan.io
- **Celo Sepolia:** https://sepolia.celoscan.io

## Using viem with Celo

### Installation

```bash
npm install viem
```

### Basic Setup

```typescript
import { createPublicClient, http } from "viem";
import { celo, celoSepolia } from "viem/chains";

// Mainnet client
const publicClient = createPublicClient({
  chain: celo,
  transport: http("https://forno.celo.org"),
});

// Testnet client (Celo Sepolia)
const testnetClient = createPublicClient({
  chain: celoSepolia,
  transport: http("https://forno.celo-sepolia.celo-testnet.org"),
});
```

### Reading Balances

```typescript
// Get CELO balance
const balance = await publicClient.getBalance({
  address: "0x...",
});
console.log("Balance:", balance, "wei");

// Get token balance (e.g., cUSD)
const cUSD = "0x765de816845861e75a25fca122bb6898b8b1282a";
const tokenBalance = await publicClient.readContract({
  address: cUSD,
  abi: [
    {
      name: "balanceOf",
      type: "function",
      stateMutability: "view",
      inputs: [{ name: "account", type: "address" }],
      outputs: [{ type: "uint256" }],
    },
  ],
  functionName: "balanceOf",
  args: ["0x..."],
});
```

### Getting Block Data

```typescript
// Get latest block number
const blockNumber = await publicClient.getBlockNumber();

// Get block by number
const block = await publicClient.getBlock({
  blockNumber: 12345678n,
});

// Get block by hash
const blockByHash = await publicClient.getBlock({
  blockHash: "0x...",
});
```

### Getting Transaction Data

```typescript
// Get transaction by hash
const tx = await publicClient.getTransaction({
  hash: "0x...",
});

// Get transaction receipt
const receipt = await publicClient.getTransactionReceipt({
  hash: "0x...",
});
```

## Using cast (Foundry)

### Reading Data

```bash
# Get CELO balance
cast balance 0x... --rpc-url https://forno.celo.org

# Get block number
cast block-number --rpc-url https://forno.celo.org

# Get block details
cast block 12345678 --rpc-url https://forno.celo.org

# Get transaction
cast tx 0x... --rpc-url https://forno.celo.org

# Call view function
cast call 0x765de816845861e75a25fca122bb6898b8b1282a \
  "balanceOf(address)(uint256)" \
  0x... \
  --rpc-url https://forno.celo.org

# Get storage slot
cast storage 0x... 0 --rpc-url https://forno.celo.org
```

### Chain Information

```bash
# Get chain ID
cast chain-id --rpc-url https://forno.celo.org

# Get gas price
cast gas-price --rpc-url https://forno.celo.org
```

## Using curl (Raw RPC)

### Get Balance

```bash
curl -X POST https://forno.celo.org \
  -H "Content-Type: application/json" \
  -d '{
    "jsonrpc": "2.0",
    "method": "eth_getBalance",
    "params": ["0x...", "latest"],
    "id": 1
  }'
```

### Get Block Number

```bash
curl -X POST https://forno.celo.org \
  -H "Content-Type: application/json" \
  -d '{
    "jsonrpc": "2.0",
    "method": "eth_blockNumber",
    "params": [],
    "id": 1
  }'
```

## Standard EVM RPC Methods

All standard Ethereum JSON-RPC methods are supported:

| Method | Description |
|--------|-------------|
| eth_blockNumber | Returns the current block number |
| eth_getBalance | Returns the balance of an address |
| eth_getTransactionByHash | Returns transaction by hash |
| eth_getTransactionReceipt | Returns transaction receipt |
| eth_call | Executes a call without creating a transaction |
| eth_estimateGas | Estimates gas for a transaction |
| eth_gasPrice | Returns current gas price |
| eth_getBlockByNumber | Returns block by number |
| eth_getBlockByHash | Returns block by hash |
| eth_getLogs | Returns logs matching filter |
| eth_sendRawTransaction | Sends a signed transaction |

## Additional Resources

- [rpc-providers.md](references/rpc-providers.md) - Full list of RPC providers

### skills/celo-rpc/references/rpc-providers.md

# Celo RPC Providers

## Forno (Default)

Free, rate-limited RPC service operated by cLabs.

| Network | Endpoint |
|---------|----------|
| Mainnet | https://forno.celo.org |
| Sepolia | https://forno.celo-sepolia.celo-testnet.org |

Best for development and testing. Use a dedicated provider for production.

## Third-Party Providers

### Alchemy

| Network | Endpoint |
|---------|----------|
| Mainnet | https://celo-mainnet.g.alchemy.com/v2/{API_KEY} |
| Sepolia | https://celo-sepolia.g.alchemy.com/v2/{API_KEY} |

### Infura

| Network | Endpoint |
|---------|----------|
| Mainnet | https://celo-mainnet.infura.io/v3/{API_KEY} |
| Sepolia | https://celo-sepolia.infura.io/v3/{API_KEY} |

### Ankr

| Network | Endpoint |
|---------|----------|
| Mainnet | https://rpc.ankr.com/celo |
| Sepolia | https://rpc.ankr.com/celo_alfajores |

### QuickNode

Custom endpoints via dashboard at quicknode.com.

### Chainstack

| Network | Endpoint |
|---------|----------|
| Mainnet | Custom via dashboard |

### dRPC

| Network | Endpoint |
|---------|----------|
| Mainnet | https://celo.drpc.org |

## Choosing a Provider

| Use Case | Recommendation |
|----------|----------------|
| Development | Forno |
| Production (low traffic) | Alchemy free tier |
| Production (high traffic) | QuickNode or Alchemy paid |
| Maximum reliability | Multiple providers with fallback |

## Rate Limits

Forno has rate limits that may affect high-traffic applications. For production use:

1. Use a paid RPC provider
2. Implement request caching
3. Use WebSocket connections where possible
4. Consider running your own node

### skills/celo-stablecoins/SKILL.md

---
name: celo-stablecoins
description: Working with Celo's stablecoin ecosystem. Use when building with USDm, EURm, USDC, USDT, or regional Mento stablecoins on Celo.
license: Apache-2.0
metadata:
  author: celo-org
  version: "1.0.0"
---

# Celo Stablecoins

This skill covers working with stablecoins on the Celo blockchain, including Mento stablecoins and other major stablecoins.

## When to Use

- Reading stablecoin balances
- Transferring stablecoins
- Building payment applications
- Working with regional currencies
- Integrating USDC or USDT on Celo

## Stablecoin Categories

### Mento Stablecoins

Mento Protocol provides decentralized stablecoins pegged to various fiat currencies:

| Symbol | Currency | Mainnet Address |
|--------|----------|-----------------|
| USDm | US Dollar | 0x765de816845861e75a25fca122bb6898b8b1282a |
| EURm | Euro | 0xd8763cba276a3738e6de85b4b3bf5fded6d6ca73 |
| BRLm | Brazilian Real | 0xe8537a3d056da446677b9e9d6c5db704eaab4787 |
| XOFm | West African CFA Franc | 0x73F93dcc49cB8A239e2032663e9475dd5ef29A08 |
| KESm | Kenyan Shilling | 0x456a3D042C0DbD3db53D5489e98dFb038553B0d0 |
| PHPm | Philippine Peso | 0x105d4A9306D2E55a71d2Eb95B81553AE1dC20d7B |
| COPm | Colombian Peso | 0x8a567e2ae79ca692bd748ab832081c45de4041ea |
| GBPm | British Pound | 0xCCF663b1fF11028f0b19058d0f7B674004a40746 |
| CADm | Canadian Dollar | 0xff4Ab19391af240c311c54200a492233052B6325 |
| AUDm | Australian Dollar | 0x7175504C455076F15c04A2F90a8e352281F492F9 |
| ZARm | South African Rand | 0x4c35853A3B4e647fD266f4de678dCc8fEC410BF6 |
| GHSm | Ghanaian Cedi | 0xfAeA5F3404bbA20D3cc2f8C4B0A888F55a3c7313 |
| NGNm | Nigerian Naira | 0xE2702Bd97ee33c88c8f6f92DA3B733608aa76F71 |
| JPYm | Japanese Yen | 0xc45eCF20f3CD864B32D9794d6f76814aE8892e20 |
| CHFm | Swiss Franc | 0xb55a79F398E759E43C95b979163f30eC87Ee131D |

### Centralized Stablecoins

| Symbol | Issuer | Mainnet Address | Decimals |
|--------|--------|-----------------|----------|
| USDC | Circle | 0xcebA9300f2b948710d2653dD7B07f33A8B32118C | 6 |
| USDT | Tether | 0x48065fbbe25f71c9282ddf5e1cd6d6a887483d5e | 6 |

### Other Stablecoins

| Symbol | Issuer | Currency | Mainnet Address |
|--------|--------|----------|-----------------|
| vEUR | VNX | Euro | 0x9346f43c1588b6df1d52bdd6bf846064f92d9cba |
| vGBP | VNX | British Pound | 0x7ae4265ecfc1f31bc0e112dfcfe3d78e01f4bb7f |
| vCHF | VNX | Swiss Franc | 0xc5ebea9984c485ec5d58ca5a2d376620d93af871 |
| USDM | Mountain Protocol | US Dollar (yield-bearing) | 0x59D9356E565Ab3A36dD77763Fc0d87fEaf85508C |
| USDA | Angle | US Dollar (yield-bearing) | 0x0000206329b97DB379d5E1Bf586BbDB969C63274 |
| EURA | Angle | Euro (yield-bearing) | 0xC16B81Af351BA9e64C1a069E3Ab18c244A1E3049 |
| USDGLO | Glo Foundation | US Dollar (impact-driven) | 0x4f604735c1cf31399c6e711d5962b2b3e0225ad3 |
| BRLA | BRLA Digital | Brazilian Real | 0xfecb3f7c54e2caae9dc6ac9060a822d47e053760 |
| COPM | Minteo | Colombian Peso | 0xC92E8Fc2947E32F2B574CCA9F2F12097A71d5606 |
| G$ | GoodDollar | UBI Token | 0x62b8b11039fcfe5ab0c56e502b1c372a3d2a9c7a |

## Testnet Addresses (Celo Sepolia)

| Symbol | Testnet Address |
|--------|-----------------|
| USDm | 0xdE9e4C3ce781b4bA68120d6261cbad65ce0aB00b |
| EURm | 0xA99dC247d6b7B2E3ab48a1fEE101b83cD6aCd82a |
| BRLm | 0x2294298942fdc79417DE9E0D740A4957E0e7783a |
| XOFm | 0x5505b70207aE3B826c1A7607F19F3Bf73444A082 |
| KESm | 0xC7e4635651E3e3Af82b61d3E23c159438daE3BbF |
| PHPm | 0x0352976d940a2C3FBa0C3623198947Ee1d17869E |
| COPm | 0x5F8d55c3627d2dc0a2B4afa798f877242F382F67 |
| GBPm | 0x85F5181Abdbf0e1814Fc4358582Ae07b8eBA3aF3 |
| CADm | 0xF151c9a13b78C84f93f50B8b3bC689fedc134F60 |
| AUDm | 0x5873Faeb42F3563dcD77F0fbbdA818E6d6DA3139 |
| ZARm | 0x10CCfB235b0E1Ed394bACE4560C3ed016697687e |
| GHSm | 0x5e94B8C872bD47BC4255E60ECBF44D5E66e7401C |
| NGNm | 0x3d5ae86F34E2a82771496D140daFAEf3789dF888 |
| JPYm | 0x85Bee67D435A39f7467a8a9DE34a5B73D25Df426 |
| CHFm | 0x284E9b7B623eAE866914b7FA0eB720C2Bb3C2980 |
| USDT | 0xd077A400968890Eacc75cdc901F0356c943e4fDb |

## Reading Balances

### Using viem

```typescript
import { createPublicClient, http, formatUnits } from "viem";
import { celo } from "viem/chains";

const publicClient = createPublicClient({
  chain: celo,
  transport: http("https://forno.celo.org"),
});

const ERC20_ABI = [
  {
    name: "balanceOf",
    type: "function",
    stateMutability: "view",
    inputs: [{ name: "account", type: "address" }],
    outputs: [{ type: "uint256" }],
  },
  {
    name: "decimals",
    type: "function",
    stateMutability: "view",
    inputs: [],
    outputs: [{ type: "uint8" }],
  },
] as const;

// USDm (18 decimals)
const USDm = "0x765de816845861e75a25fca122bb6898b8b1282a";

const balance = await publicClient.readContract({
  address: USDm,
  abi: ERC20_ABI,
  functionName: "balanceOf",
  args: ["0xYourAddress"],
});

console.log("USDm Balance:", formatUnits(balance, 18));

// USDC (6 decimals)
const USDC = "0xcebA9300f2b948710d2653dD7B07f33A8B32118C";

const usdcBalance = await publicClient.readContract({
  address: USDC,
  abi: ERC20_ABI,
  functionName: "balanceOf",
  args: ["0xYourAddress"],
});

console.log("USDC Balance:", formatUnits(usdcBalance, 6));
```

## Transferring Stablecoins

### Using viem

```typescript
import { createWalletClient, http, parseUnits } from "viem";
import { privateKeyToAccount } from "viem/accounts";
import { celo } from "viem/chains";

const account = privateKeyToAccount("0xYourPrivateKey");

const walletClient = createWalletClient({
  account,
  chain: celo,
  transport: http("https://forno.celo.org"),
});

const ERC20_ABI = [
  {
    name: "transfer",
    type: "function",
    stateMutability: "nonpayable",
    inputs: [
      { name: "to", type: "address" },
      { name: "amount", type: "uint256" },
    ],
    outputs: [{ type: "bool" }],
  },
] as const;

const USDm = "0x765de816845861e75a25fca122bb6898b8b1282a";

// Transfer 10 USDm
const hash = await walletClient.writeContract({
  address: USDm,
  abi: ERC20_ABI,
  functionName: "transfer",
  args: ["0xRecipientAddress", parseUnits("10", 18)],
});

console.log("Transaction hash:", hash);
```

### Transfer USDC (6 decimals)

```typescript
const USDC = "0xcebA9300f2b948710d2653dD7B07f33A8B32118C";

// Transfer 10 USDC (note: 6 decimals)
const hash = await walletClient.writeContract({
  address: USDC,
  abi: ERC20_ABI,
  functionName: "transfer",
  args: ["0xRecipientAddress", parseUnits("10", 6)],
});
```

## Using cast (Foundry)

```bash
# Check USDm balance
cast call 0x765de816845861e75a25fca122bb6898b8b1282a \
  "balanceOf(address)(uint256)" \
  0xYourAddress \
  --rpc-url https://forno.celo.org

# Transfer USDm
cast send 0x765de816845861e75a25fca122bb6898b8b1282a \
  "transfer(address,uint256)" \
  0xRecipientAddress \
  10000000000000000000 \
  --rpc-url https://forno.celo.org \
  --private-key $PRIVATE_KEY
```

## Decimal Handling

| Token Type | Decimals | 1 Token in Wei |
|------------|----------|----------------|
| Mento (USDm, EURm, etc.) | 18 | 1000000000000000000 |
| USDC | 6 | 1000000 |
| USDT | 6 | 1000000 |

Always check the decimals of a token before formatting or parsing amounts.

## Getting Test Tokens

1. Get CELO from faucet: https://faucet.celo.org
2. Swap CELO for stablecoins on Mento: https://app.mento.org

## Additional Resources

- [token-addresses.md](references/token-addresses.md) - Complete token address reference

### skills/celo-stablecoins/references/token-addresses.md

# Celo Token Addresses

## Mento Stablecoins - Mainnet

| Symbol | Currency | Address |
|--------|----------|---------|
| USDm | US Dollar | 0x765de816845861e75a25fca122bb6898b8b1282a |
| EURm | Euro | 0xd8763cba276a3738e6de85b4b3bf5fded6d6ca73 |
| BRLm | Brazilian Real | 0xe8537a3d056da446677b9e9d6c5db704eaab4787 |
| XOFm | West African CFA Franc | 0x73F93dcc49cB8A239e2032663e9475dd5ef29A08 |
| KESm | Kenyan Shilling | 0x456a3D042C0DbD3db53D5489e98dFb038553B0d0 |
| PHPm | Philippine Peso | 0x105d4A9306D2E55a71d2Eb95B81553AE1dC20d7B |
| COPm | Colombian Peso | 0x8a567e2ae79ca692bd748ab832081c45de4041ea |
| GBPm | British Pound | 0xCCF663b1fF11028f0b19058d0f7B674004a40746 |
| CADm | Canadian Dollar | 0xff4Ab19391af240c311c54200a492233052B6325 |
| AUDm | Australian Dollar | 0x7175504C455076F15c04A2F90a8e352281F492F9 |
| ZARm | South African Rand | 0x4c35853A3B4e647fD266f4de678dCc8fEC410BF6 |
| GHSm | Ghanaian Cedi | 0xfAeA5F3404bbA20D3cc2f8C4B0A888F55a3c7313 |
| NGNm | Nigerian Naira | 0xE2702Bd97ee33c88c8f6f92DA3B733608aa76F71 |
| JPYm | Japanese Yen | 0xc45eCF20f3CD864B32D9794d6f76814aE8892e20 |
| CHFm | Swiss Franc | 0xb55a79F398E759E43C95b979163f30eC87Ee131D |

## Centralized Stablecoins - Mainnet

| Symbol | Issuer | Address | Decimals |
|--------|--------|---------|----------|
| USDC | Circle | 0xcebA9300f2b948710d2653dD7B07f33A8B32118C | 6 |
| USDT | Tether | 0x48065fbbe25f71c9282ddf5e1cd6d6a887483d5e | 6 |

## Other Stablecoins - Mainnet

| Symbol | Issuer | Currency | Address |
|--------|--------|----------|---------|
| vEUR | VNX | Euro | 0x9346f43c1588b6df1d52bdd6bf846064f92d9cba |
| vGBP | VNX | British Pound | 0x7ae4265ecfc1f31bc0e112dfcfe3d78e01f4bb7f |
| vCHF | VNX | Swiss Franc | 0xc5ebea9984c485ec5d58ca5a2d376620d93af871 |
| USDM | Mountain Protocol | US Dollar (yield-bearing) | 0x59D9356E565Ab3A36dD77763Fc0d87fEaf85508C |
| USDA | Angle | US Dollar (yield-bearing) | 0x0000206329b97DB379d5E1Bf586BbDB969C63274 |
| EURA | Angle | Euro (yield-bearing) | 0xC16B81Af351BA9e64C1a069E3Ab18c244A1E3049 |
| USDGLO | Glo Foundation | US Dollar (impact-driven) | 0x4f604735c1cf31399c6e711d5962b2b3e0225ad3 |
| BRLA | BRLA Digital | Brazilian Real | 0xfecb3f7c54e2caae9dc6ac9060a822d47e053760 |
| COPM | Minteo | Colombian Peso | 0xC92E8Fc2947E32F2B574CCA9F2F12097A71d5606 |
| G$ | GoodDollar | UBI Token | 0x62b8b11039fcfe5ab0c56e502b1c372a3d2a9c7a |

## Mento Stablecoins - Celo Sepolia Testnet

| Symbol | Testnet Address |
|--------|-----------------|
| USDm | 0xdE9e4C3ce781b4bA68120d6261cbad65ce0aB00b |
| EURm | 0xA99dC247d6b7B2E3ab48a1fEE101b83cD6aCd82a |
| BRLm | 0x2294298942fdc79417DE9E0D740A4957E0e7783a |
| XOFm | 0x5505b70207aE3B826c1A7607F19F3Bf73444A082 |
| KESm | 0xC7e4635651E3e3Af82b61d3E23c159438daE3BbF |
| PHPm | 0x0352976d940a2C3FBa0C3623198947Ee1d17869E |
| COPm | 0x5F8d55c3627d2dc0a2B4afa798f877242F382F67 |
| GBPm | 0x85F5181Abdbf0e1814Fc4358582Ae07b8eBA3aF3 |
| CADm | 0xF151c9a13b78C84f93f50B8b3bC689fedc134F60 |
| AUDm | 0x5873Faeb42F3563dcD77F0fbbdA818E6d6DA3139 |
| ZARm | 0x10CCfB235b0E1Ed394bACE4560C3ed016697687e |
| GHSm | 0x5e94B8C872bD47BC4255E60ECBF44D5E66e7401C |
| NGNm | 0x3d5ae86F34E2a82771496D140daFAEf3789dF888 |
| JPYm | 0x85Bee67D435A39f7467a8a9DE34a5B73D25Df426 |
| CHFm | 0x284E9b7B623eAE866914b7FA0eB720C2Bb3C2980 |
| USDT | 0xd077A400968890Eacc75cdc901F0356c943e4fDb |

## Other Tokens - Mainnet

| Token | Symbol | Address |
|-------|--------|---------|
| Celo Native | CELO | Native (no contract) |

## Notes

- All Mento stablecoins use 18 decimals
- USDC and USDT use 6 decimals
- Always verify addresses on block explorers before use

### skills/contract-verification/SKILL.md

---
name: contract-verification
description: Verify smart contracts on Celo. Use when publishing contract source code to Celoscan or Blockscout.
license: Apache-2.0
metadata:
  author: celo-org
  version: "1.0.0"
---

# Contract Verification on Celo

This skill covers verifying smart contracts on Celo block explorers, making source code publicly readable.

## When to Use

- After deploying a contract to Celo
- Publishing open-source contracts
- Enabling contract interaction via explorer UI
- Building trust with users

## Verification Methods

| Method | Best For |
|--------|----------|
| Hardhat | Automated deployment workflows |
| Foundry | Foundry-based projects |
| Celoscan UI | Quick manual verification |
| Blockscout UI | Alternative explorer UI |
| Blockscout API | Programmatic verification |
| Sourcify | Decentralized verification |
| Remix | Browser-based verification |

## Hardhat Verification

### Configuration

Source: https://docs.celo.org/developer/verify/hardhat

```javascript
// hardhat.config.js
require("dotenv").config();
require("@nomicfoundation/hardhat-verify");

module.exports = {
  solidity: "0.8.28",
  networks: {
    celo: {
      url: "https://forno.celo.org",
      accounts: [process.env.PRIVATE_KEY],
      chainId: 42220,
    },
    celoSepolia: {
      url: "https://forno.celo-sepolia.celo-testnet.org/",
      accounts: [process.env.PRIVATE_KEY],
      chainId: 11142220,
    },
  },
  etherscan: {
    apiKey: process.env.ETHERSCAN_API_KEY,
    customChains: [
      {
        network: "celo",
        chainId: 42220,
        urls: {
          apiURL: "https://api.etherscan.io/v2/api",
          browserURL: "https://celoscan.io/",
        },
      },
      {
        network: "celoSepolia",
        chainId: 11142220,
        urls: {
          apiURL: "https://api.etherscan.io/v2/api",
          browserURL: "https://sepolia.celoscan.io",
        },
      },
    ],
  },
};
```

### Environment Variables

```bash
# .env
PRIVATE_KEY=0xYOUR_PRIVATE_KEY
ETHERSCAN_API_KEY=your_celoscan_api_key
```

Get an API key from [Etherscan](https://etherscan.io/myapikey) or [Celoscan](https://celoscan.io/myapikey).

### Verify Commands

**Mainnet:**
```bash
npx hardhat verify --network celo <CONTRACT_ADDRESS> <CONSTRUCTOR_ARGS>
```

**Testnet:**
```bash
npx hardhat verify --network celoSepolia <CONTRACT_ADDRESS> <CONSTRUCTOR_ARGS>
```

### Example with Constructor Arguments

```bash
# Contract with constructor: constructor(string memory name, uint256 value)
npx hardhat verify --network celo 0x1234...5678 "MyToken" 1000000
```

### Complex Constructor Arguments

For complex arguments, create a file:

```javascript
// arguments.js
module.exports = [
  "MyToken",
  "MTK",
  1000000,
  "0x1234567890123456789012345678901234567890",
];
```

```bash
npx hardhat verify --network celo 0x1234...5678 --constructor-args arguments.js
```

## Foundry Verification

Source: https://docs.celo.org/developer/verify/foundry

### Configuration

```toml
# foundry.toml
[profile.default]
src = "src"
out = "out"
libs = ["lib"]
solc_version = "0.8.28"

[rpc_endpoints]
celo = "https://forno.celo.org"
celoSepolia = "https://forno.celo-sepolia.celo-testnet.org"
```

### Environment Setup

```bash
export ETHERSCAN_API_KEY=<your_etherscan_api_key>
```

### Verify Commands

**Mainnet (Chain ID 42220):**
```bash
forge verify-contract \
  --chain-id 42220 \
  <CONTRACT_ADDRESS> \
  src/MyContract.sol:MyContract \
  --etherscan-api-key $ETHERSCAN_API_KEY \
  --watch
```

**Testnet (Chain ID 11142220):**
```bash
forge verify-contract \
  --chain-id 11142220 \
  <CONTRACT_ADDRESS> \
  src/MyContract.sol:MyContract \
  --etherscan-api-key $ETHERSCAN_API_KEY \
  --watch
```

### With Constructor Arguments

```bash
forge verify-contract \
  --chain-id 42220 \
  --etherscan-api-key $ETHERSCAN_API_KEY \
  <CONTRACT_ADDRESS> \
  src/MyContract.sol:MyContract \
  --constructor-args $(cast abi-encode "constructor(string,uint256)" "MyToken" 1000000) \
  --watch
```

### Deploy and Verify in One Command

```bash
forge create \
  --rpc-url https://forno.celo.org \
  --private-key $PRIVATE_KEY \
  --etherscan-api-key $ETHERSCAN_API_KEY \
  --verify \
  src/MyContract.sol:MyContract \
  --constructor-args "MyToken" 1000000
```

## Celoscan UI Verification

1. Go to your contract on [Celoscan](https://celoscan.io)
2. Click the **Contract** tab
3. Click **Verify & Publish**
4. Select compiler settings:
   - Compiler Type (Solidity Single/Multi-file)
   - Compiler Version
   - License Type
5. Paste your source code
6. Add constructor arguments (ABI-encoded)
7. Complete CAPTCHA
8. Click **Verify and Publish**

## Blockscout Verification

Celo has a Blockscout explorer at [celo.blockscout.com](https://celo.blockscout.com) that supports contract verification.

### Blockscout URLs

| Network | Explorer URL | API Base |
|---------|--------------|----------|
| Mainnet | https://celo.blockscout.com | https://celo.blockscout.com/api/v2 |
| Sepolia | https://celo-sepolia.blockscout.com | https://celo-sepolia.blockscout.com/api/v2 |

### UI Verification

1. Go to [celo.blockscout.com](https://celo.blockscout.com) (or [celo-sepolia.blockscout.com](https://celo-sepolia.blockscout.com) for testnet)
2. Search for your contract address
3. Click **Code** tab
4. Click **Verify & Publish**
5. Select verification method:
   - **Via flattened source code** - Single file with all imports inlined
   - **Via standard input JSON** - Compiler standard JSON input
   - **Via Sourcify** - Decentralized verification
6. Fill in compiler settings (version, optimization, EVM version)
7. Submit verification

### API Verification

Blockscout provides a REST API for programmatic verification.

**Flattened Source Code:**
```bash
curl -X POST "https://celo.blockscout.com/api/v2/smart-contracts/0xYOUR_ADDRESS/verification/via/flattened-code" \
  -H "Content-Type: application/json" \
  -d '{
    "compiler_version": "v0.8.28+commit.7893614a",
    "source_code": "// SPDX-License-Identifier: MIT\npragma solidity ^0.8.28;\n...",
    "is_optimization_enabled": true,
    "optimization_runs": 200,
    "contract_name": "MyContract",
    "evm_version": "paris",
    "license_type": "mit"
  }'
```

**Standard JSON Input:**
```bash
curl -X POST "https://celo.blockscout.com/api/v2/smart-contracts/0xYOUR_ADDRESS/verification/via/standard-input" \
  -F "compiler_version=v0.8.28+commit.7893614a" \
  -F "contract_name=MyContract" \
  -F "license_type=mit" \
  -F "files[0]=@standard-input.json"
```

**API Endpoints:**
- Flattened: `POST /api/v2/smart-contracts/{address}/verification/via/flattened-code`
- Standard JSON: `POST /api/v2/smart-contracts/{address}/verification/via/standard-input`
- Multi-part: `POST /api/v2/smart-contracts/{address}/verification/via/multi-part`
- Sourcify: `POST /api/v2/smart-contracts/{address}/verification/via/sourcify`

Source: https://docs.blockscout.com/devs/verification

## Sourcify Verification

Sourcify provides decentralized contract verification that works across multiple explorers.

Source: https://docs.celo.org/developer/verify/remix

### Benefits

- Decentralized storage of verified source code
- Works with Blockscout and other explorers
- Metadata hash verification ensures exact source match

### Using Remix Sourcify Plugin

1. Open [Remix IDE](https://remix.ethereum.org)
2. Go to **Plugin Manager** (plug icon)
3. Search for "Sourcify" and activate it
4. Deploy your contract to Celo
5. In the Sourcify plugin:
   - Select the deployed contract
   - Choose the network (Celo Mainnet: 42220, Sepolia: 11142220)
   - Click **Verify**
6. Contract will be verified on Sourcify and visible in Blockscout

### Programmatic Sourcify Verification

```bash
curl -X POST "https://sourcify.dev/server/verify" \
  -F "address=0xYOUR_ADDRESS" \
  -F "chain=42220" \
  -F "files[0]=@MyContract.sol" \
  -F "files[1]=@metadata.json"
```

## Remix Verification

Verify contracts directly from Remix IDE using the Etherscan plugin.

Source: https://docs.celo.org/developer/verify/remix

### Setup

1. Open [Remix IDE](https://remix.ethereum.org)
2. Go to **Plugin Manager**
3. Activate **Etherscan - Contract Verification** plugin

### Verification Steps

1. Deploy your contract to Celo via Remix
2. Open the Etherscan plugin (checkmark icon)
3. Enter your Celoscan API key
4. Select the contract to verify
5. Choose network:
   - Celo Mainnet (Chain ID: 42220)
   - Celo Sepolia (Chain ID: 11142220)
6. Click **Verify**

### Configuration for Celo

In Remix settings, add custom network:
- Network Name: Celo Mainnet
- Chain ID: 42220
- API URL: https://api.celoscan.io/api
- Browser URL: https://celoscan.io

## Troubleshooting

### "Unable to verify"

**Causes:**
- Compiler version mismatch
- Optimizer settings mismatch
- Wrong constructor arguments

**Solutions:**
- Match exact compiler version used in deployment
- Match optimizer settings (enabled, runs)
- Verify constructor args are ABI-encoded correctly

### "Already verified"

Contract is already verified. Check the explorer to see the source code.

### "Contract not found"

**Causes:**
- Wrong contract address
- Contract not yet indexed

**Solutions:**
- Double-check the address
- Wait a few minutes for indexing

### Proxy Contracts

For proxy contracts, verify both:
1. The implementation contract
2. The proxy contract

Then link them on Celoscan:
1. Go to proxy contract
2. Click "More Options"
3. Select "Is this a proxy?"
4. Follow verification steps

## API Endpoints

| Network | API URL |
|---------|---------|
| Mainnet | https://api.celoscan.io/api |
| Sepolia | https://api-sepolia.celoscan.io/api |

## Dependencies

For Hardhat:
```json
{
  "devDependencies": {
    "@nomicfoundation/hardhat-verify": "^2.0.0",
    "hardhat": "^2.19.0"
  }
}
```

## Additional Resources

- [verification-config.md](references/verification-config.md) - Complete configuration examples

### skills/contract-verification/references/verification-config.md

# Contract Verification Configuration

## Complete Hardhat Configuration

```javascript
// hardhat.config.js
require("dotenv").config();
require("@nomicfoundation/hardhat-toolbox");
require("@nomicfoundation/hardhat-verify");

module.exports = {
  solidity: {
    version: "0.8.28",
    settings: {
      optimizer: {
        enabled: true,
        runs: 200,
      },
      viaIR: true,
    },
  },
  networks: {
    celo: {
      url: "https://forno.celo.org",
      accounts: [process.env.PRIVATE_KEY],
      chainId: 42220,
    },
    celoSepolia: {
      url: "https://forno.celo-sepolia.celo-testnet.org",
      accounts: [process.env.PRIVATE_KEY],
      chainId: 11142220,
    },
  },
  etherscan: {
    apiKey: process.env.ETHERSCAN_API_KEY,
    customChains: [
      {
        network: "celo",
        chainId: 42220,
        urls: {
          apiURL: "https://api.etherscan.io/v2/api",
          browserURL: "https://celoscan.io/",
        },
      },
      {
        network: "celoSepolia",
        chainId: 11142220,
        urls: {
          apiURL: "https://api.etherscan.io/v2/api",
          browserURL: "https://sepolia.celoscan.io",
        },
      },
    ],
  },
  sourcify: {
    enabled: true,
  },
};
```

## Complete Foundry Configuration

```toml
# foundry.toml
[profile.default]
src = "src"
out = "out"
libs = ["lib"]
solc_version = "0.8.28"
optimizer = true
optimizer_runs = 200
via_ir = true

[rpc_endpoints]
celo = "https://forno.celo.org"
celoSepolia = "https://forno.celo-sepolia.celo-testnet.org"

[etherscan]
celo = { key = "${ETHERSCAN_API_KEY}", chain_id = 42220 }
celoSepolia = { key = "${ETHERSCAN_API_KEY}", chain_id = 11142220 }
```

## Environment Variables Template

```bash
# .env
PRIVATE_KEY=0xYOUR_PRIVATE_KEY
ETHERSCAN_API_KEY=your_celoscan_api_key
```

Source: https://docs.celo.org/developer/verify/hardhat

## Verification Scripts

### Hardhat Deploy and Verify Script

```javascript
// scripts/deploy-and-verify.js
const hre = require("hardhat");

async function main() {
  const [deployer] = await hre.ethers.getSigners();
  console.log("Deploying with:", deployer.address);

  // Deploy
  const MyContract = await hre.ethers.getContractFactory("MyContract");
  const contract = await MyContract.deploy("MyToken", 1000000);
  await contract.waitForDeployment();

  const address = await contract.getAddress();
  console.log("Deployed to:", address);

  // Wait for block confirmations
  console.log("Waiting for confirmations...");
  await contract.deploymentTransaction().wait(5);

  // Verify
  console.log("Verifying...");
  await hre.run("verify:verify", {
    address: address,
    constructorArguments: ["MyToken", 1000000],
  });

  console.log("Verified!");
}

main().catch(console.error);
```

### Foundry Deploy and Verify Script

```solidity
// script/Deploy.s.sol
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.28;

import "forge-std/Script.sol";
import "../src/MyContract.sol";

contract DeployScript is Script {
    function run() external {
        uint256 deployerPrivateKey = vm.envUint("PRIVATE_KEY");

        vm.startBroadcast(deployerPrivateKey);

        MyContract myContract = new MyContract("MyToken", 1000000);

        vm.stopBroadcast();

        console.log("Deployed to:", address(myContract));
    }
}
```

Run with verification:
```bash
forge script script/Deploy.s.sol \
  --rpc-url https://forno.celo.org \
  --broadcast \
  --verify \
  --etherscan-api-key $ETHERSCAN_API_KEY
```

## Constructor Arguments Encoding

### Using cast (Foundry)

```bash
# String and uint256
cast abi-encode "constructor(string,uint256)" "MyToken" 1000000

# Address and uint256
cast abi-encode "constructor(address,uint256)" "0x1234...5678" 1000000

# Array of addresses
cast abi-encode "constructor(address[])" "[0x1234...5678,0xabcd...ef01]"
```

### Using ethers.js

```javascript
const { ethers } = require("ethers");

const args = ethers.AbiCoder.defaultAbiCoder().encode(
  ["string", "uint256"],
  ["MyToken", 1000000]
);

console.log(args); // Use this in verification
```

## Network Information

| Network | Chain ID | RPC URL | Celoscan | Blockscout |
|---------|----------|---------|----------|------------|
| Mainnet | 42220 | https://forno.celo.org | https://celoscan.io | https://celo.blockscout.com |
| Sepolia | 11142220 | https://forno.celo-sepolia.celo-testnet.org | https://sepolia.celoscan.io | https://celo-sepolia.blockscout.com |

Source: https://docs.celo.org/developer/verify/hardhat

## Blockscout API Verification

### JavaScript Example

```javascript
// blockscout-verify.js
async function verifyOnBlockscout(address, sourceCode, compilerVersion, contractName) {
  const baseUrl = "https://celo.blockscout.com/api/v2";

  const response = await fetch(
    `${baseUrl}/smart-contracts/${address}/verification/via/flattened-code`,
    {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        compiler_version: compilerVersion, // e.g., "v0.8.28+commit.7893614a"
        source_code: sourceCode,
        is_optimization_enabled: true,
        optimization_runs: 200,
        contract_name: contractName,
        evm_version: "paris",
        license_type: "mit",
        autodetect_constructor_args: true,
      }),
    }
  );

  const result = await response.json();
  console.log("Verification result:", result);
  return result;
}
```

### cURL Examples

**Flattened Source:**
```bash
curl -X POST "https://celo.blockscout.com/api/v2/smart-contracts/0xYOUR_ADDRESS/verification/via/flattened-code" \
  -H "Content-Type: application/json" \
  -d '{
    "compiler_version": "v0.8.28+commit.7893614a",
    "source_code": "// SPDX-License-Identifier: MIT\npragma solidity ^0.8.28;\ncontract MyContract { ... }",
    "is_optimization_enabled": true,
    "optimization_runs": 200,
    "contract_name": "MyContract",
    "evm_version": "paris",
    "license_type": "mit"
  }'
```

**Standard JSON Input:**
```bash
curl -X POST "https://celo.blockscout.com/api/v2/smart-contracts/0xYOUR_ADDRESS/verification/via/standard-input" \
  -F "compiler_version=v0.8.28+commit.7893614a" \
  -F "contract_name=MyContract" \
  -F "license_type=mit" \
  -F "autodetect_constructor_args=true" \
  -F "files[0]=@standard-input.json"
```

### License Types

| ID | String | License |
|----|--------|---------|
| 1 | none | No License |
| 2 | unlicense | The Unlicense |
| 3 | mit | MIT License |
| 4 | gnu_gpl_v2 | GNU GPLv2 |
| 5 | gnu_gpl_v3 | GNU GPLv3 |
| 12 | apache_2_0 | Apache 2.0 |

Source: https://docs.blockscout.com/devs/verification

## Common Issues

### Optimizer Mismatch

Ensure your verification uses the same optimizer settings as deployment:
- `enabled`: true/false
- `runs`: number (commonly 200)
- `viaIR`: true/false

### Compiler Version

Use the exact same compiler version. Check with:
```bash
# Hardhat
npx hardhat compile --show-stack-traces

# Foundry
forge build --force
```

### Libraries

If your contract uses external libraries:

```bash
# Hardhat
npx hardhat verify --network celo <ADDRESS> \
  --libraries contracts/MyLib.sol:MyLib:<LIB_ADDRESS>

# Foundry
forge verify-contract --chain-id 42220 <ADDRESS> src/MyContract.sol:MyContract \
  --libraries src/MyLib.sol:MyLib:<LIB_ADDRESS>
```

### skills/evm-foundry/SKILL.md

---
name: evm-foundry
description: Foundry development for EVM chains including Celo. Use when working with forge, cast, anvil, writing Solidity contracts, testing, deploying, or verifying contracts with Foundry.
license: Apache-2.0
metadata:
  author: celo-org
  version: "1.0.0"
---

# Foundry Development for EVM Chains

This skill covers Foundry setup and development for EVM-compatible chains with emphasis on Celo.

## When to Use

- Setting up a new Foundry project
- Writing and compiling Solidity smart contracts with forge
- Testing contracts with forge test
- Deploying contracts to Celo or other EVM chains
- Verifying contracts on block explorers
- Interacting with contracts using cast

## Foundry Tools

| Tool | Purpose |
|------|---------|
| forge | Build, test, debug, deploy, and verify smart contracts |
| cast | Interact with contracts and retrieve chain data from CLI |
| anvil | Run a local Ethereum development node with forking support |
| chisel | Fast Solidity REPL for interactive development |

## Installation

```bash
# Install Foundryup (the Foundry installer)
curl -L https://foundry.paradigm.xyz | bash

# Install Foundry tools
foundryup
```

For Windows, use Git BASH or WSL (Foundryup doesn't support PowerShell or Command Prompt).

## Quick Start

### Initialize Project

```bash
forge init my-project
cd my-project
```

### Project Structure

```
my-project/
├── foundry.toml      # Configuration
├── src/              # Contract source files
│   └── Counter.sol
├── test/             # Test files
│   └── Counter.t.sol
├── script/           # Deployment scripts
│   └── Counter.s.sol
└── lib/              # Dependencies
```

## Celo Network Information

| Network | Chain ID | RPC Endpoint |
|---------|----------|--------------|
| Celo Mainnet | 42220 | https://forno.celo.org |
| Celo Sepolia | 11142220 | https://forno.celo-sepolia.celo-testnet.org |


## Configuration

### foundry.toml for Celo

```toml
[profile.default]
src = "src"
out = "out"
libs = ["lib"]
solc = "0.8.28"
optimizer = true
optimizer_runs = 200

[rpc_endpoints]
celo = "https://forno.celo.org"
celo_sepolia = "https://forno.celo-sepolia.celo-testnet.org"
localhost = "http://127.0.0.1:8545"

[etherscan]
celo = { key = "${CELOSCAN_API_KEY}", chain = 42220, url = "https://api.celoscan.io/api" }
celo_sepolia = { key = "${CELOSCAN_API_KEY}", chain = 11142220, url = "https://api.etherscan.io/v2/api" }
```

### Environment Variables (.env)

```bash
PRIVATE_KEY=your_private_key_here
CELOSCAN_API_KEY=your_celoscan_api_key_here
```

Load environment variables:

```bash
source .env
```

## Writing Contracts

### Basic Contract

```solidity
// src/MyContract.sol
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.28;

contract MyContract {
    string public name;
    address public owner;

    event NameChanged(string oldName, string newName);

    modifier onlyOwner() {
        require(msg.sender == owner, "Not owner");
        _;
    }

    constructor(string memory _name) {
        name = _name;
        owner = msg.sender;
    }

    function setName(string memory _newName) external onlyOwner {
        string memory oldName = name;
        name = _newName;
        emit NameChanged(oldName, _newName);
    }
}
```

### Using OpenZeppelin

```bash
forge install OpenZeppelin/openzeppelin-contracts
```

Add to `remappings.txt`:

```
@openzeppelin/contracts/=lib/openzeppelin-contracts/contracts/
```

```solidity
// src/MyToken.sol
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.28;

import "@openzeppelin/contracts/token/ERC20/ERC20.sol";
import "@openzeppelin/contracts/access/Ownable.sol";

contract MyToken is ERC20, Ownable {
    constructor() ERC20("MyToken", "MTK") Ownable(msg.sender) {
        _mint(msg.sender, 1000000 * 10 ** decimals());
    }

    function mint(address to, uint256 amount) external onlyOwner {
        _mint(to, amount);
    }
}
```

## Compilation

```bash
# Compile all contracts
forge build

# Clean and rebuild
forge clean && forge build

# Check contract sizes
forge build --sizes
```

## Testing

### Test File Structure

```solidity
// test/MyContract.t.sol
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.28;

import {Test, console} from "forge-std/Test.sol";
import {MyContract} from "../src/MyContract.sol";

contract MyContractTest is Test {
    MyContract public myContract;
    address public owner;
    address public user;

    function setUp() public {
        owner = address(this);
        user = makeAddr("user");
        myContract = new MyContract("Initial Name");
    }

    function test_InitialName() public view {
        assertEq(myContract.name(), "Initial Name");
    }

    function test_Owner() public view {
        assertEq(myContract.owner(), owner);
    }

    function test_SetName() public {
        myContract.setName("New Name");
        assertEq(myContract.name(), "New Name");
    }

    function test_SetNameEmitsEvent() public {
        vm.expectEmit(true, true, true, true);
        emit MyContract.NameChanged("Initial Name", "New Name");
        myContract.setName("New Name");
    }

    function test_RevertWhen_NonOwnerSetsName() public {
        vm.prank(user);
        vm.expectRevert("Not owner");
        myContract.setName("Hacked");
    }

    function testFuzz_SetName(string memory newName) public {
        myContract.setName(newName);
        assertEq(myContract.name(), newName);
    }
}
```

### Running Tests

```bash
# Run all tests
forge test

# Run with verbosity (show logs)
forge test -vvv

# Run specific test
forge test --match-test test_SetName

# Run specific contract
forge test --match-contract MyContractTest

# Run with gas reporting
forge test --gas-report

# Run with coverage
forge coverage

# Fork testing against Celo mainnet
forge test --fork-url https://forno.celo.org
```

## Deployment

### Deployment Script

```solidity
// script/Deploy.s.sol
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.28;

import {Script, console} from "forge-std/Script.sol";
import {MyContract} from "../src/MyContract.sol";

contract DeployScript is Script {
    function setUp() public {}

    function run() public {
        uint256 deployerPrivateKey = vm.envUint("PRIVATE_KEY");

        vm.startBroadcast(deployerPrivateKey);

        MyContract myContract = new MyContract("My Contract Name");
        console.log("Contract deployed to:", address(myContract));

        vm.stopBroadcast();
    }
}
```

### Deploy Commands

```bash
# Deploy to local Anvil
forge script script/Deploy.s.sol --rpc-url http://127.0.0.1:8545 --broadcast

# Deploy to Celo Sepolia
forge script script/Deploy.s.sol --rpc-url https://forno.celo-sepolia.celo-testnet.org --broadcast --private-key $PRIVATE_KEY

# Deploy to Celo Mainnet
forge script script/Deploy.s.sol --rpc-url https://forno.celo.org --broadcast --private-key $PRIVATE_KEY

# Deploy with verification
forge script script/Deploy.s.sol --rpc-url https://forno.celo-sepolia.celo-testnet.org --broadcast --verify --private-key $PRIVATE_KEY
```

### Quick Deploy with forge create

```bash
# Deploy to Celo Sepolia
forge create src/MyContract.sol:MyContract \
  --rpc-url https://forno.celo-sepolia.celo-testnet.org \
  --private-key $PRIVATE_KEY \
  --constructor-args "My Contract Name"

# Deploy with verification
forge create src/MyContract.sol:MyContract \
  --rpc-url https://forno.celo-sepolia.celo-testnet.org \
  --private-key $PRIVATE_KEY \
  --constructor-args "My Contract Name" \
  --verify \
  --etherscan-api-key $CELOSCAN_API_KEY
```

## Verification

### Verify Existing Contract

```bash
# Verify on Celo Sepolia
forge verify-contract \
  --chain-id 11142220 \
  <CONTRACT_ADDRESS> \
  src/MyContract.sol:MyContract \
  --etherscan-api-key $CELOSCAN_API_KEY \
  --watch

# Verify on Celo Mainnet
forge verify-contract \
  --chain-id 42220 \
  <CONTRACT_ADDRESS> \
  src/MyContract.sol:MyContract \
  --etherscan-api-key $CELOSCAN_API_KEY \
  --watch

# With constructor arguments
forge verify-contract \
  --chain-id 11142220 \
  <CONTRACT_ADDRESS> \
  src/MyContract.sol:MyContract \
  --etherscan-api-key $CELOSCAN_API_KEY \
  --constructor-args $(cast abi-encode "constructor(string)" "My Contract Name") \
  --watch
```

## Cast Commands

### Reading Data

```bash
# Get balance
cast balance <ADDRESS> --rpc-url https://forno.celo.org

# Call view function
cast call <CONTRACT_ADDRESS> "name()(string)" --rpc-url https://forno.celo.org

# Get storage slot
cast storage <CONTRACT_ADDRESS> 0 --rpc-url https://forno.celo.org

# Get block number
cast block-number --rpc-url https://forno.celo.org
```

### Writing Data

```bash
# Send transaction
cast send <CONTRACT_ADDRESS> "setName(string)" "New Name" \
  --rpc-url https://forno.celo.org \
  --private-key $PRIVATE_KEY

# Transfer CELO
cast send <TO_ADDRESS> --value 1ether \
  --rpc-url https://forno.celo.org \
  --private-key $PRIVATE_KEY
```

### Utility Commands

```bash
# Encode function call
cast calldata "setName(string)" "New Name"

# Decode function call
cast 4byte-decode <CALLDATA>

# Convert units
cast to-wei 1 ether
cast from-wei 1000000000000000000

# Get ABI-encoded constructor args
cast abi-encode "constructor(string)" "My Contract Name"
```

## Anvil (Local Node)

```bash
# Start local node
anvil

# Start with fork of Celo mainnet
anvil --fork-url https://forno.celo.org

# Start with specific block
anvil --fork-url https://forno.celo.org --fork-block-number 12345678
```

## Block Explorers

- **Celo Mainnet:** https://celoscan.io
- **Celo Sepolia:** https://sepolia.celoscan.io

## Additional Resources

- [foundry-config.md](references/foundry-config.md) - Detailed configuration options
- [testing-patterns.md](references/testing-patterns.md) - Advanced testing patterns
- [security-checklist.md](rules/security-checklist.md) - Security best practices

### skills/evm-foundry/references/foundry-config.md

# Foundry Configuration Reference

## foundry.toml Structure

```toml
[profile.default]
src = "src"
out = "out"
libs = ["lib"]
solc = "0.8.28"
optimizer = true
optimizer_runs = 200

# Celo RPC endpoints
[rpc_endpoints]
celo = "https://forno.celo.org"
celo_sepolia = "https://forno.celo-sepolia.celo-testnet.org"
localhost = "http://127.0.0.1:8545"

# Block explorer verification
[etherscan]
celo = { key = "${CELOSCAN_API_KEY}", chain = 42220, url = "https://api.celoscan.io/api" }
celo_sepolia = { key = "${CELOSCAN_API_KEY}", chain = 11142220, url = "https://api.etherscan.io/v2/api" }
```

## Compiler Settings

```toml
[profile.default]
solc = "0.8.28"
evm_version = "cancun"
optimizer = true
optimizer_runs = 200
via_ir = false
```

## Testing Configuration

```toml
[profile.default]
fuzz = { runs = 256 }
invariant = { runs = 256, depth = 15 }
verbosity = 2
```

## Formatter Configuration

```toml
[fmt]
line_length = 120
tab_width = 4
bracket_spacing = true
int_types = "long"
multiline_func_header = "all"
quote_style = "double"
number_underscore = "thousands"
```

## Remappings

Create `remappings.txt`:

```
@openzeppelin/contracts/=lib/openzeppelin-contracts/contracts/
forge-std/=lib/forge-std/src/
```

Or in `foundry.toml`:

```toml
[profile.default]
remappings = [
    "@openzeppelin/contracts/=lib/openzeppelin-contracts/contracts/",
    "forge-std/=lib/forge-std/src/"
]
```

## Multiple Profiles

```toml
[profile.default]
optimizer_runs = 200

[profile.ci]
verbosity = 4
fuzz = { runs = 1000 }

[profile.production]
optimizer_runs = 1000000
via_ir = true
```

Use with: `FOUNDRY_PROFILE=ci forge test`

### skills/evm-foundry/references/testing-patterns.md

# Foundry Testing Patterns

## Test Structure

```solidity
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.28;

import {Test, console} from "forge-std/Test.sol";
import {MyContract} from "../src/MyContract.sol";

contract MyContractTest is Test {
    MyContract public myContract;
    address public owner;
    address public user;

    function setUp() public {
        owner = address(this);
        user = makeAddr("user");
        myContract = new MyContract("Initial");
    }

    function test_InitialState() public view {
        assertEq(myContract.name(), "Initial");
    }
}
```

## Testing Events

```solidity
function test_EmitsEvent() public {
    vm.expectEmit(true, true, true, true);
    emit MyContract.ValueChanged(0, 100);
    myContract.setValue(100);
}
```

## Testing Reverts

```solidity
function test_RevertsWithMessage() public {
    vm.prank(user);
    vm.expectRevert("Not owner");
    myContract.onlyOwnerFunction();
}

function test_RevertsWithCustomError() public {
    vm.expectRevert(
        abi.encodeWithSelector(MyContract.InsufficientBalance.selector, 0, 100)
    );
    myContract.withdraw(100);
}
```

## Fuzz Testing

```solidity
function testFuzz_SetValue(uint256 value) public {
    myContract.setValue(value);
    assertEq(myContract.value(), value);
}

function testFuzz_BoundedValue(uint256 value) public {
    value = bound(value, 1, 1000);
    myContract.setValue(value);
}
```

## Time Manipulation

```solidity
function test_AfterTimePasses() public {
    // Warp to specific timestamp
    vm.warp(block.timestamp + 1 days);

    // Roll to specific block
    vm.roll(block.number + 100);
}
```

## Account Manipulation

```solidity
function test_AsUser() public {
    // Single call as user
    vm.prank(user);
    myContract.publicFunction();

    // Multiple calls as user
    vm.startPrank(user);
    myContract.function1();
    myContract.function2();
    vm.stopPrank();
}

function test_WithBalance() public {
    vm.deal(user, 10 ether);
    assertEq(user.balance, 10 ether);
}
```

## Snapshots

```solidity
function test_WithSnapshot() public {
    uint256 snapshot = vm.snapshot();

    myContract.setValue(100);

    vm.revertTo(snapshot);
    assertEq(myContract.value(), 0);
}
```

## Fork Testing

```solidity
function test_OnFork() public {
    // Create fork
    uint256 forkId = vm.createFork("https://forno.celo.org");
    vm.selectFork(forkId);

    // Test against mainnet state
}
```

## Console Logging

```solidity
function test_WithLogs() public {
    console.log("Value:", myContract.value());
    console.log("Address:", address(myContract));
    console.logBytes32(keccak256("test"));
}
```

### skills/evm-foundry/rules/security-checklist.md

# Smart Contract Security Checklist

## Before Deployment

### Access Control
- [ ] All sensitive functions have proper access modifiers
- [ ] Owner/admin functions use `onlyOwner` or similar modifiers
- [ ] Role-based access control is properly implemented
- [ ] No functions are accidentally left public

### Reentrancy
- [ ] State changes happen before external calls
- [ ] Use `nonReentrant` modifier for functions that transfer value
- [ ] Follow checks-effects-interactions pattern

### Integer Handling
- [ ] Solidity 0.8+ is used (built-in overflow protection)
- [ ] Unchecked blocks are used intentionally and safely
- [ ] Division by zero is prevented

### Input Validation
- [ ] All external inputs are validated
- [ ] Array lengths are checked before loops
- [ ] Address(0) checks where appropriate

### Token Handling
- [ ] Safe transfer methods used for ERC20 tokens
- [ ] Return values from token transfers are checked
- [ ] Approve race condition is handled

### Gas Considerations
- [ ] No unbounded loops over user-controlled data
- [ ] Storage operations minimized
- [ ] Events used instead of storage for historical data

### Contract Interactions
- [ ] External contract calls are minimized
- [ ] Return values from external calls are checked
- [ ] Low-level calls have proper error handling

## Testing Requirements

- [ ] Unit tests for all functions
- [ ] Fuzz tests for numeric inputs
- [ ] Invariant tests for critical properties
- [ ] Edge case testing
- [ ] Access control tests
- [ ] Fork tests against mainnet

## Pre-Mainnet

- [ ] Contract verified on block explorer
- [ ] Audit completed (for high-value contracts)
- [ ] Emergency pause mechanism if needed
- [ ] Upgrade path planned if upgradeable

### skills/evm-hardhat/SKILL.md

---
name: evm-hardhat
description: Hardhat development for EVM chains including Celo. Use when setting up Hardhat projects, writing Solidity contracts, compiling, testing, deploying, or verifying contracts with Hardhat.
license: Apache-2.0
metadata:
  author: celo-org
  version: "1.0.0"
---

# Hardhat Development for EVM Chains

This skill covers Hardhat setup and development for EVM-compatible chains with emphasis on Celo.

## When to Use

- Setting up a new Hardhat project
- Writing and compiling Solidity smart contracts
- Testing contracts with Hardhat
- Deploying contracts to Celo or other EVM chains
- Verifying contracts on block explorers

## Quick Start

### Initialize Project

```bash
mkdir my-project && cd my-project
npm init -y
npm install --save-dev hardhat
npx hardhat init
```

Select "Create a TypeScript project" when prompted.

### Install Additional Dependencies

```bash
npm install --save-dev @nomicfoundation/hardhat-toolbox dotenv
```

## Celo Network Information

| Network | Chain ID | RPC Endpoint |
|---------|----------|--------------|
| Celo Mainnet | 42220 | https://forno.celo.org |
| Celo Sepolia | 11142220 | https://forno.celo-sepolia.celo-testnet.org |


## Configuration

### hardhat.config.ts for Celo

```typescript
import { HardhatUserConfig } from "hardhat/config";
import "@nomicfoundation/hardhat-toolbox";
import * as dotenv from "dotenv";

dotenv.config();

const PRIVATE_KEY = process.env.PRIVATE_KEY || "";
const CELOSCAN_API_KEY = process.env.CELOSCAN_API_KEY || "";

const config: HardhatUserConfig = {
  solidity: {
    version: "0.8.28",
    settings: {
      optimizer: {
        enabled: true,
        runs: 200,
      },
    },
  },
  networks: {
    // Celo Mainnet
    celo: {
      url: "https://forno.celo.org",
      chainId: 42220,
      accounts: PRIVATE_KEY ? [PRIVATE_KEY] : [],
    },
    // Celo Sepolia Testnet
    celoSepolia: {
      url: "https://forno.celo-sepolia.celo-testnet.org",
      chainId: 11142220,
      accounts: PRIVATE_KEY ? [PRIVATE_KEY] : [],
    },
    // Local development
    hardhat: {
      chainId: 31337,
    },
  },
  etherscan: {
    apiKey: {
      celo: CELOSCAN_API_KEY,
      celoSepolia: CELOSCAN_API_KEY,
    },
    customChains: [
      {
        network: "celo",
        chainId: 42220,
        urls: {
          apiURL: "https://api.celoscan.io/api",
          browserURL: "https://celoscan.io",
        },
      },
      {
        network: "celoSepolia",
        chainId: 11142220,
        urls: {
          apiURL: "https://api.etherscan.io/v2/api",
          browserURL: "https://sepolia.celoscan.io",
        },
      },
    ],
  },
};

export default config;
```

### Environment Variables (.env)

```bash
PRIVATE_KEY=your_private_key_here
CELOSCAN_API_KEY=your_celoscan_api_key_here
```

## Writing Contracts

### Basic Contract Structure

```solidity
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.28;

contract MyContract {
    string public name;
    address public owner;

    event NameChanged(string oldName, string newName);

    modifier onlyOwner() {
        require(msg.sender == owner, "Not owner");
        _;
    }

    constructor(string memory _name) {
        name = _name;
        owner = msg.sender;
    }

    function setName(string memory _newName) external onlyOwner {
        string memory oldName = name;
        name = _newName;
        emit NameChanged(oldName, _newName);
    }
}
```

### Using OpenZeppelin

```bash
npm install @openzeppelin/contracts
```

```solidity
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.28;

import "@openzeppelin/contracts/token/ERC20/ERC20.sol";
import "@openzeppelin/contracts/access/Ownable.sol";

contract MyToken is ERC20, Ownable {
    constructor() ERC20("MyToken", "MTK") Ownable(msg.sender) {
        _mint(msg.sender, 1000000 * 10 ** decimals());
    }

    function mint(address to, uint256 amount) external onlyOwner {
        _mint(to, amount);
    }
}
```

## Compilation

```bash
# Compile all contracts
npx hardhat compile

# Clean and recompile
npx hardhat clean && npx hardhat compile
```

## Testing

### Test File Structure

```typescript
// test/MyContract.test.ts
import { expect } from "chai";
import { ethers } from "hardhat";
import { MyContract } from "../typechain-types";

describe("MyContract", function () {
  let contract: MyContract;
  let owner: any;
  let addr1: any;

  beforeEach(async function () {
    [owner, addr1] = await ethers.getSigners();
    const MyContract = await ethers.getContractFactory("MyContract");
    contract = await MyContract.deploy("Initial Name");
    await contract.waitForDeployment();
  });

  describe("Deployment", function () {
    it("Should set the right name", async function () {
      expect(await contract.name()).to.equal("Initial Name");
    });

    it("Should set the right owner", async function () {
      expect(await contract.owner()).to.equal(owner.address);
    });
  });

  describe("setName", function () {
    it("Should allow owner to change name", async function () {
      await contract.setName("New Name");
      expect(await contract.name()).to.equal("New Name");
    });

    it("Should emit NameChanged event", async function () {
      await expect(contract.setName("New Name"))
        .to.emit(contract, "NameChanged")
        .withArgs("Initial Name", "New Name");
    });

    it("Should revert if non-owner tries to change name", async function () {
      await expect(
        contract.connect(addr1).setName("Hacked")
      ).to.be.revertedWith("Not owner");
    });
  });
});
```

### Running Tests

```bash
# Run all tests
npx hardhat test

# Run specific test file
npx hardhat test test/MyContract.test.ts

# Run with gas reporting
REPORT_GAS=true npx hardhat test

# Run with coverage
npx hardhat coverage
```

## Deployment

### Deployment Script

```typescript
// scripts/deploy.ts
import { ethers } from "hardhat";

async function main() {
  const [deployer] = await ethers.getSigners();
  console.log("Deploying with account:", deployer.address);

  const balance = await ethers.provider.getBalance(deployer.address);
  console.log("Account balance:", ethers.formatEther(balance), "CELO");

  const MyContract = await ethers.getContractFactory("MyContract");
  const contract = await MyContract.deploy("My Contract Name");
  await contract.waitForDeployment();

  const address = await contract.getAddress();
  console.log("Contract deployed to:", address);

  // Wait for confirmations before verification
  console.log("Waiting for confirmations...");
  await contract.deploymentTransaction()?.wait(5);

  console.log("Deployment complete!");
}

main()
  .then(() => process.exit(0))
  .catch((error) => {
    console.error(error);
    process.exit(1);
  });
```

### Deploy Commands

```bash
# Deploy to local Hardhat network
npx hardhat run scripts/deploy.ts

# Deploy to Celo Sepolia testnet
npx hardhat run scripts/deploy.ts --network celoSepolia

# Deploy to Celo Mainnet
npx hardhat run scripts/deploy.ts --network celo
```

## Verification

### Verify After Deployment

```bash
# Verify on Celo Sepolia
npx hardhat verify --network celoSepolia <CONTRACT_ADDRESS> "Constructor Arg 1"

# Verify on Celo Mainnet
npx hardhat verify --network celo <CONTRACT_ADDRESS> "Constructor Arg 1"
```

### Programmatic Verification

```typescript
// Add to deployment script after deployment
import { run } from "hardhat";

async function verify(address: string, constructorArguments: any[]) {
  console.log("Verifying contract...");
  try {
    await run("verify:verify", {
      address,
      constructorArguments,
    });
    console.log("Verified!");
  } catch (e: any) {
    if (e.message.includes("Already Verified")) {
      console.log("Already verified");
    } else {
      console.error(e);
    }
  }
}
```

## Common Tasks

### Flatten Contract for Manual Verification

```bash
npx hardhat flatten contracts/MyContract.sol > Flattened.sol
```

### Check Contract Size

```bash
npx hardhat compile --force
npx hardhat size-contracts
```

## Block Explorers

- **Celo Mainnet:** https://celoscan.io
- **Celo Sepolia:** https://sepolia.celoscan.io

## Additional Resources

- [hardhat-config.md](references/hardhat-config.md) - Detailed configuration options
- [testing-patterns.md](references/testing-patterns.md) - Advanced testing patterns
- [security-checklist.md](rules/security-checklist.md) - Security best practices

### skills/evm-hardhat/references/hardhat-config.md

# Hardhat Configuration Reference

## Complete Configuration Options

### Solidity Compiler Settings

```typescript
solidity: {
  version: "0.8.28",
  settings: {
    optimizer: {
      enabled: true,
      runs: 200,  // Optimize for average number of runs
    },
    evmVersion: "cancun",  // EVM version target
  },
},
```

### Multiple Compiler Versions

```typescript
solidity: {
  compilers: [
    { version: "0.8.28" },
    { version: "0.8.20" },
  ],
  overrides: {
    "contracts/legacy/OldContract.sol": {
      version: "0.7.6",
    },
  },
},
```

### Network Configuration

```typescript
networks: {
  // Celo Networks
  celo: {
    url: "https://forno.celo.org",
    chainId: 42220,
    accounts: [PRIVATE_KEY],
  },
  celoSepolia: {
    url: "https://forno.celo-sepolia.celo-testnet.org",
    chainId: 11142220,
    accounts: [PRIVATE_KEY],
  },

  // Other EVM Networks (examples)
  ethereum: {
    url: `https://eth-mainnet.g.alchemy.com/v2/${ALCHEMY_KEY}`,
    chainId: 1,
    accounts: [PRIVATE_KEY],
  },
  polygon: {
    url: "https://polygon-rpc.com",
    chainId: 137,
    accounts: [PRIVATE_KEY],
  },
  arbitrum: {
    url: "https://arb1.arbitrum.io/rpc",
    chainId: 42161,
    accounts: [PRIVATE_KEY],
  },
  optimism: {
    url: "https://mainnet.optimism.io",
    chainId: 10,
    accounts: [PRIVATE_KEY],
  },
  base: {
    url: "https://mainnet.base.org",
    chainId: 8453,
    accounts: [PRIVATE_KEY],
  },
},
```

### HD Wallet Configuration

```typescript
networks: {
  celo: {
    url: "https://forno.celo.org",
    accounts: {
      mnemonic: process.env.MNEMONIC,
      path: "m/44'/52752'/0'/0",  // Celo derivation path
      initialIndex: 0,
      count: 10,
    },
  },
},
```

### Gas Configuration

```typescript
networks: {
  celo: {
    url: "https://forno.celo.org",
    gasPrice: "auto",
    gas: "auto",
    timeout: 60000,  // Transaction timeout in ms
  },
},
```

### Etherscan/Celoscan Configuration

```typescript
etherscan: {
  apiKey: {
    celo: CELOSCAN_API_KEY,
    celoSepolia: CELOSCAN_API_KEY,
  },
  customChains: [
    {
      network: "celo",
      chainId: 42220,
      urls: {
        apiURL: "https://api.celoscan.io/api",
        browserURL: "https://celoscan.io",
      },
    },
    {
      network: "celoSepolia",
      chainId: 11142220,
      urls: {
        apiURL: "https://api.etherscan.io/v2/api",
        browserURL: "https://sepolia.celoscan.io",
      },
    },
  ],
},
```

### Path Configuration

```typescript
paths: {
  sources: "./contracts",
  tests: "./test",
  cache: "./cache",
  artifacts: "./artifacts",
},
```

### Gas Reporter Configuration

```typescript
gasReporter: {
  enabled: process.env.REPORT_GAS === "true",
  currency: "USD",
},
```

### Mocha Configuration

```typescript
mocha: {
  timeout: 40000,  // 40 seconds
},
```

## Complete Example

```typescript
import { HardhatUserConfig } from "hardhat/config";
import "@nomicfoundation/hardhat-toolbox";
import * as dotenv from "dotenv";

dotenv.config();

const PRIVATE_KEY = process.env.PRIVATE_KEY || "";
const CELOSCAN_API_KEY = process.env.CELOSCAN_API_KEY || "";

const config: HardhatUserConfig = {
  solidity: {
    version: "0.8.28",
    settings: {
      optimizer: {
        enabled: true,
        runs: 200,
      },
    },
  },
  networks: {
    hardhat: {
      chainId: 31337,
    },
    celo: {
      url: "https://forno.celo.org",
      chainId: 42220,
      accounts: PRIVATE_KEY ? [PRIVATE_KEY] : [],
    },
    celoSepolia: {
      url: "https://forno.celo-sepolia.celo-testnet.org",
      chainId: 11142220,
      accounts: PRIVATE_KEY ? [PRIVATE_KEY] : [],
    },
  },
  etherscan: {
    apiKey: {
      celo: CELOSCAN_API_KEY,
      celoSepolia: CELOSCAN_API_KEY,
    },
    customChains: [
      {
        network: "celo",
        chainId: 42220,
        urls: {
          apiURL: "https://api.celoscan.io/api",
          browserURL: "https://celoscan.io",
        },
      },
      {
        network: "celoSepolia",
        chainId: 11142220,
        urls: {
          apiURL: "https://api.etherscan.io/v2/api",
          browserURL: "https://sepolia.celoscan.io",
        },
      },
    ],
  },
  mocha: {
    timeout: 40000,
  },
};

export default config;
```

### skills/evm-hardhat/references/testing-patterns.md

# Hardhat Testing Patterns

## Test Structure

```typescript
import { expect } from "chai";
import { ethers } from "hardhat";
import { loadFixture } from "@nomicfoundation/hardhat-toolbox/network-helpers";

describe("Contract", function () {
  // Fixture for consistent test setup
  async function deployFixture() {
    const [owner, addr1, addr2] = await ethers.getSigners();
    const Contract = await ethers.getContractFactory("MyContract");
    const contract = await Contract.deploy("Initial");
    return { contract, owner, addr1, addr2 };
  }

  describe("Deployment", function () {
    it("Should set initial values", async function () {
      const { contract, owner } = await loadFixture(deployFixture);
      expect(await contract.owner()).to.equal(owner.address);
    });
  });
});
```

## Testing Events

```typescript
it("Should emit event", async function () {
  const { contract } = await loadFixture(deployFixture);

  await expect(contract.setValue(100))
    .to.emit(contract, "ValueChanged")
    .withArgs(0, 100);
});
```

## Testing Reverts

```typescript
it("Should revert with message", async function () {
  const { contract, addr1 } = await loadFixture(deployFixture);

  await expect(
    contract.connect(addr1).onlyOwnerFunction()
  ).to.be.revertedWith("Not owner");
});

it("Should revert with custom error", async function () {
  await expect(contract.withdraw())
    .to.be.revertedWithCustomError(contract, "InsufficientBalance")
    .withArgs(0, 100);
});
```

## Time Manipulation

```typescript
import { time } from "@nomicfoundation/hardhat-toolbox/network-helpers";

it("Should work after time passes", async function () {
  // Increase time by 1 day
  await time.increase(86400);

  // Set to specific timestamp
  await time.increaseTo(1893456000);

  // Get latest block timestamp
  const latest = await time.latest();
});
```

## Testing with Different Accounts

```typescript
it("Should work with different signers", async function () {
  const { contract, addr1 } = await loadFixture(deployFixture);

  // Connect as different account
  await contract.connect(addr1).publicFunction();
});
```

## Snapshot and Revert

```typescript
import { takeSnapshot } from "@nomicfoundation/hardhat-toolbox/network-helpers";

it("Should restore state", async function () {
  const snapshot = await takeSnapshot();

  // Make changes
  await contract.setValue(100);

  // Restore to snapshot
  await snapshot.restore();

  expect(await contract.value()).to.equal(0);
});
```

### skills/evm-hardhat/rules/security-checklist.md

# Smart Contract Security Checklist

## Before Deployment

### Access Control
- [ ] All sensitive functions have proper access modifiers
- [ ] Owner/admin functions use `onlyOwner` or similar modifiers
- [ ] Role-based access control is properly implemented
- [ ] No functions are accidentally left public

### Reentrancy
- [ ] State changes happen before external calls
- [ ] Use `nonReentrant` modifier for functions that transfer value
- [ ] Follow checks-effects-interactions pattern

### Integer Handling
- [ ] Solidity 0.8+ is used (built-in overflow protection)
- [ ] Unchecked blocks are used intentionally and safely
- [ ] Division by zero is prevented

### Input Validation
- [ ] All external inputs are validated
- [ ] Array lengths are checked before loops
- [ ] Address(0) checks where appropriate

### Token Handling
- [ ] Safe transfer methods used for ERC20 tokens
- [ ] Return values from token transfers are checked
- [ ] Approve race condition is handled

### Gas Considerations
- [ ] No unbounded loops over user-controlled data
- [ ] Storage operations minimized
- [ ] Events used instead of storage for historical data

### Contract Interactions
- [ ] External contract calls are minimized
- [ ] Return values from external calls are checked
- [ ] Low-level calls have proper error handling

## Testing Requirements

- [ ] Unit tests for all functions
- [ ] Edge case testing
- [ ] Access control tests
- [ ] Revert condition tests
- [ ] Integration tests with external contracts

## Pre-Mainnet

- [ ] Contract verified on block explorer
- [ ] Audit completed (for high-value contracts)
- [ ] Emergency pause mechanism if needed
- [ ] Upgrade path planned if upgradeable

### skills/evm-wallet-integration/SKILL.md

---
name: evm-wallet-integration
description: Integrate wallets into Celo dApps. Covers RainbowKit, Dynamic, and wallet connection patterns.
license: Apache-2.0
metadata:
  author: celo-org
  version: "1.0.0"
---

# EVM Wallet Integration for Celo

This skill covers integrating wallet connection libraries into Celo dApps.

## When to Use

- Adding wallet connection to a dApp
- Supporting multiple wallet types
- Implementing authentication flows
- Building wallet experiences

## Wallet Connection Libraries

| Library | Description | Best For |
|---------|-------------|----------|
| Reown AppKit | Official WalletConnect SDK with wagmi | Production React apps |
| Dynamic | Auth-focused with dashboard | Apps needing user management |
| ConnectKit | Simple wagmi integration | Quick setup |
| Custom wagmi | Direct connector setup | Full control |

## Reown AppKit

Official WalletConnect SDK for React apps with built-in wallet UI. Supports 600+ wallets.

Source: https://docs.reown.com/appkit

> **Note**: Reown is the company formerly known as WalletConnect Inc. (rebranded in 2024). The protocol and npm packages for wagmi connectors still use "walletConnect" naming.

### Installation

```bash
npm install @reown/appkit @reown/appkit-adapter-wagmi wagmi viem @tanstack/react-query
```

### Get Project ID

1. Go to [cloud.reown.com](https://cloud.reown.com)
2. Create a new project
3. Copy the project ID

### Configuration

```typescript
// config.ts
import { WagmiAdapter } from "@reown/appkit-adapter-wagmi";
import { celo, celoAlfajores } from "@reown/appkit/networks";

const projectId = process.env.NEXT_PUBLIC_REOWN_PROJECT_ID!;

export const wagmiAdapter = new WagmiAdapter({
  networks: [celo, celoAlfajores],
  projectId,
  ssr: true,
});

export const config = wagmiAdapter.wagmiConfig;
```

### Provider Setup

```tsx
"use client";
import { WagmiProvider } from "wagmi";
import { QueryClient, QueryClientProvider } from "@tanstack/react-query";
import { createAppKit } from "@reown/appkit/react";
import { wagmiAdapter } from "./config";
import { celo, celoAlfajores } from "@reown/appkit/networks";

const queryClient = new QueryClient();

createAppKit({
  adapters: [wagmiAdapter],
  networks: [celo, celoAlfajores],
  projectId: process.env.NEXT_PUBLIC_REOWN_PROJECT_ID!,
  metadata: {
    name: "My Celo App",
    description: "Celo dApp",
    url: "https://myapp.com",
    icons: ["https://myapp.com/icon.png"],
  },
});

export function Providers({ children }: { children: React.ReactNode }) {
  return (
    <WagmiProvider config={wagmiAdapter.wagmiConfig}>
      <QueryClientProvider client={queryClient}>
        {children}
      </QueryClientProvider>
    </WagmiProvider>
  );
}
```

### Connect Button

```tsx
import { AppKitButton } from "@reown/appkit/react";

function Header() {
  return (
    <nav>
      <AppKitButton />
    </nav>
  );
}
```

### Custom Connect Button

```tsx
import { useAppKit, useAppKitAccount } from "@reown/appkit/react";

function WalletConnect() {
  const { open } = useAppKit();
  const { address, isConnected } = useAppKitAccount();

  if (isConnected) {
    return (
      <div>
        <p>Connected: {address}</p>
        <button onClick={() => open({ view: "Account" })}>Account</button>
      </div>
    );
  }

  return <button onClick={() => open()}>Connect Wallet</button>;
}
```

### Using Wagmi Hooks with AppKit

```tsx
import { useAccount, useBalance, useDisconnect } from "wagmi";

function AccountInfo() {
  const { address, isConnected } = useAccount();
  const { data: balance } = useBalance({ address });
  const { disconnect } = useDisconnect();

  if (!isConnected) return null;

  return (
    <div>
      <p>Address: {address}</p>
      <p>Balance: {balance?.formatted} {balance?.symbol}</p>
      <button onClick={() => disconnect()}>Disconnect</button>
    </div>
  );
}
```

## Dynamic

Authentication-focused wallet connection with user management dashboard.

Source: https://docs.dynamic.xyz

### Installation

```bash
npm install @dynamic-labs/sdk-react
```

### Setup

```tsx
import {
  DynamicContextProvider,
  DynamicWidget,
} from "@dynamic-labs/sdk-react";

function App() {
  return (
    <DynamicContextProvider
      settings={{
        environmentId: process.env.NEXT_PUBLIC_DYNAMIC_ENV_ID!,
      }}
    >
      <DynamicWidget />
    </DynamicContextProvider>
  );
}
```

### Enable Celo

1. Go to app.dynamic.xyz dashboard
2. Navigate to Configurations
3. Select EVM card
4. Toggle Celo on

## Custom Implementation

Build wallet connection without a library using wagmi directly.

### Wagmi Configuration

```typescript
import { http, createConfig } from "wagmi";
import { celo, celoSepolia } from "wagmi/chains";
import { injected, walletConnect, metaMask } from "wagmi/connectors";

const projectId = process.env.NEXT_PUBLIC_WALLETCONNECT_PROJECT_ID!;

export const config = createConfig({
  chains: [celo, celoSepolia],
  connectors: [
    injected(),
    walletConnect({ projectId }),
    metaMask(),
  ],
  transports: {
    [celo.id]: http(),
    [celoSepolia.id]: http(),
  },
});
```

### Wallet Connect Component

```tsx
import { useConnect, useConnectors, useAccount, useDisconnect } from "wagmi";

function WalletConnect() {
  const { connect } = useConnect();
  const connectors = useConnectors();
  const { address, isConnected } = useAccount();
  const { disconnect } = useDisconnect();

  if (isConnected) {
    return (
      <div>
        <p>Connected: {address}</p>
        <button onClick={() => disconnect()}>Disconnect</button>
      </div>
    );
  }

  return (
    <div>
      {connectors.map((connector) => (
        <button
          key={connector.uid}
          onClick={() => connect({ connector })}
        >
          {connector.name}
        </button>
      ))}
    </div>
  );
}
```

## Network Configuration

### Celo Networks

| Network | Chain ID | Reown Import | Wagmi Import |
|---------|----------|--------------|--------------|
| Mainnet | 42220 | `celo` from `@reown/appkit/networks` | `celo` from `wagmi/chains` |
| Celo Alfajores | 44787 | `celoAlfajores` from `@reown/appkit/networks` | `celoAlfajores` from `wagmi/chains` |
| Celo Sepolia | 11142220 | - | `celoSepolia` from `wagmi/chains` |

### Reown Project ID

Required for WalletConnect connections. WalletConnect Inc. rebranded to **Reown** in 2024.

1. Go to [cloud.reown.com](https://cloud.reown.com) (formerly WalletConnect Cloud)
2. Create a new project (select "AppKit" type)
3. Copy the project ID
4. Add to environment variables:

```bash
NEXT_PUBLIC_REOWN_PROJECT_ID=your_project_id
```

> **Note**: The wagmi `walletConnect` connector still uses the same project ID. Only the cloud console was rebranded.

## Best Practices

1. **Support Multiple Wallets** - Don't force users into one wallet
2. **Handle Network Switching** - Prompt users to switch to Celo
3. **Show Connection State** - Clear UI for connected/disconnected
4. **Handle Errors** - User-friendly error messages
5. **Test on Mobile** - Mobile browsers and wallet apps

## Dependencies

### Reown AppKit

```json
{
  "dependencies": {
    "@reown/appkit": "^1.0.0",
    "@reown/appkit-adapter-wagmi": "^1.0.0",
    "wagmi": "^2.0.0",
    "viem": "^2.0.0",
    "@tanstack/react-query": "^5.0.0"
  }
}
```

### Custom wagmi (without AppKit)

```json
{
  "dependencies": {
    "wagmi": "^2.0.0",
    "viem": "^2.0.0",
    "@tanstack/react-query": "^5.0.0"
  }
}
```

## Additional Resources

- [wallet-connectors.md](references/wallet-connectors.md) - Connector configuration reference

### skills/evm-wallet-integration/references/wallet-connectors.md

# Wallet Connectors Reference

## Wagmi Connectors

Source: https://wagmi.sh/react/guides/connect-wallet

### Injected (Browser Extension)

Connects to any injected wallet (MetaMask, Coinbase, etc.)

```typescript
import { injected } from "wagmi/connectors";

const connector = injected();
```

### MetaMask

Specifically targets MetaMask.

```typescript
import { metaMask } from "wagmi/connectors";

const connector = metaMask();
```

### WalletConnect (via Reown)

Universal wallet connection via QR code or deep link. WalletConnect rebranded to Reown in 2024.

- **Library imports**: Still use `walletConnect` from wagmi
- **Project ID**: Get from [cloud.reown.com](https://cloud.reown.com)

```typescript
import { walletConnect } from "wagmi/connectors";

// Get project ID from cloud.reown.com (Reown is WalletConnect's new name)
const connector = walletConnect({
  projectId: process.env.NEXT_PUBLIC_REOWN_PROJECT_ID!,
});
```

### Coinbase Wallet

Coinbase Wallet and Coinbase Smart Wallet.

```typescript
import { coinbaseWallet } from "wagmi/connectors";

const connector = coinbaseWallet({
  appName: "My Celo App",
});
```

### Safe

Connect to Safe (Gnosis Safe) wallets.

```typescript
import { safe } from "wagmi/connectors";

const connector = safe();
```

## Reown AppKit Configuration

Source: https://docs.reown.com/appkit

Reown AppKit provides a pre-built UI and handles wallet connections automatically. Use this instead of manual connector setup for most apps.

```typescript
import { WagmiAdapter } from "@reown/appkit-adapter-wagmi";
import { celo, celoAlfajores } from "@reown/appkit/networks";
import { createAppKit } from "@reown/appkit/react";

const projectId = process.env.NEXT_PUBLIC_REOWN_PROJECT_ID!;

const wagmiAdapter = new WagmiAdapter({
  networks: [celo, celoAlfajores],
  projectId,
  ssr: true,
});

createAppKit({
  adapters: [wagmiAdapter],
  networks: [celo, celoAlfajores],
  projectId,
  metadata: {
    name: "My Celo App",
    description: "Celo dApp",
    url: "https://myapp.com",
    icons: ["https://myapp.com/icon.png"],
  },
});

export const config = wagmiAdapter.wagmiConfig;
```

## Complete Wagmi Config with Connectors

```typescript
import { http, createConfig } from "wagmi";
import { celo, celoSepolia } from "wagmi/chains";
import {
  injected,
  metaMask,
  walletConnect,
  coinbaseWallet,
  safe,
} from "wagmi/connectors";

const projectId = process.env.NEXT_PUBLIC_WALLETCONNECT_PROJECT_ID!;

export const config = createConfig({
  chains: [celo, celoSepolia],
  connectors: [
    injected(),
    metaMask(),
    walletConnect({ projectId }),
    coinbaseWallet({ appName: "My Celo App" }),
    safe(),
  ],
  transports: {
    [celo.id]: http("https://forno.celo.org"),
    [celoSepolia.id]: http("https://forno.celo-sepolia.celo-testnet.org"),
  },
});
```

## Thirdweb Wallets

```typescript
import { createWallet } from "thirdweb/wallets";

const wallets = [
  createWallet("io.metamask"),
  createWallet("com.coinbase.wallet"),
  createWallet("walletConnect"),
];
```

## Wallet Detection

### Check if Wallet Available

```typescript
function isMetaMaskInstalled(): boolean {
  return typeof window !== "undefined" && !!window.ethereum?.isMetaMask;
}

function isWalletConnected(): boolean {
  return typeof window !== "undefined" && !!window.ethereum?.selectedAddress;
}
```

### Get Available Connectors

```tsx
import { useConnectors } from "wagmi";

function AvailableWallets() {
  const connectors = useConnectors();

  return (
    <ul>
      {connectors.map((connector) => (
        <li key={connector.uid}>
          {connector.name} - {connector.type}
        </li>
      ))}
    </ul>
  );
}
```

## WalletConnect Project ID (via Reown)

Required for WalletConnect v2 connections. Reown (formerly WalletConnect Inc.) provides the cloud infrastructure.

1. Go to [cloud.reown.com](https://cloud.reown.com)
2. Create new project (select "AppKit" or "WalletKit")
3. Copy project ID
4. Add to environment variables

```bash
# For Reown AppKit
NEXT_PUBLIC_REOWN_PROJECT_ID=your_project_id

# For direct wagmi walletConnect connector (same ID works)
NEXT_PUBLIC_WALLETCONNECT_PROJECT_ID=your_project_id
```

> **Note**: The npm packages and code imports remain `walletConnect` - only the company and cloud console were rebranded to Reown.

### skills/fee-abstraction/SKILL.md

---
name: fee-abstraction
description: Pay gas fees with ERC-20 tokens on Celo. Covers supported tokens, implementation, and wallet compatibility.
license: Apache-2.0
metadata:
  author: celo-org
  version: "1.0.0"
---

# Fee Abstraction on Celo

This skill covers Celo's native fee abstraction feature that allows gas fees to be paid in ERC-20 tokens.

## When to Use

- Paying gas fees with stablecoins (USDC, USDT, cUSD)
- Building user-friendly dApps where users don't need CELO
- MiniPay integrations
- Any Celo transaction where users prefer stablecoin gas

## Overview

Celo's native fee abstraction allows gas fees to be paid in ERC-20 tokens without Account Abstraction, Paymasters, or Relay Services. Wallets simply add a `feeCurrency` field to transaction objects.

Source: https://docs.celo.org/developer/fee-currency

## Supported Fee Currencies

### Mainnet (Chain ID: 42220)

| Token | Token Address | Adapter Address | Use in feeCurrency |
|-------|---------------|-----------------|-------------------|
| USDC | 0xcebA9300f2b948710d2653dD7B07f33A8B32118C | 0x2F25deB3848C207fc8E0c34035B3Ba7fC157602B | Adapter |
| USDT | 0x48065fbbe25f71c9282ddf5e1cd6d6a887483d5e | 0x0e2a3e05bc9a16f5292a6170456a710cb89c6f72 | Adapter |
| cUSD | 0x765DE816845861e75A25fCA122bb6898B8B1282a | - | Token |
| cEUR | 0xD8763CBa276a3738E6DE85b4b3bF5FDed6D6cA73 | - | Token |
| cREAL | 0xe8537a3d056DA446677B9E9d6c5dB704EaAb4787 | - | Token |

### Celo Sepolia Testnet (Chain ID: 11142220)

| Token | Token Address | Adapter Address | Use in feeCurrency |
|-------|---------------|-----------------|-------------------|
| USDC | 0x2F25deB3848C207fc8E0c34035B3Ba7fC157602B | 0x4822e58de6f5e485eF90df51C41CE01721331dC0 | Adapter |

> **Important**: Use adapter addresses for 6-decimal tokens (USDC, USDT). Use token addresses directly for 18-decimal tokens (cUSD, cEUR, cREAL).

## Wallet Support

| Wallet | Fee Abstraction Support | Notes |
|--------|------------------------|-------|
| MiniPay | Full | Native support, recommended for mobile |
| Valora | Full | Native Celo wallet |
| MetaMask | No | Uses Ethereum tx format without feeCurrency field |
| Coinbase Wallet | No | Standard EVM format |
| Other EVM Wallets | No | Require custom dApp implementation |

> MetaMask and standard EVM wallets don't support fee abstraction because they use Ethereum-compatible transaction formats that don't include the `feeCurrency` field.

## Library Support

| Library | feeCurrency Support |
|---------|---------------------|
| viem | Supported |
| ethers.js | Not supported |
| web3.js | Not supported |

**viem is required for fee abstraction in dApps.**

## Basic Implementation

### Send Transaction with Fee Currency

```typescript
import { createWalletClient, custom, parseEther } from "viem";
import { celo } from "viem/chains";

// Use adapter address for USDC (6 decimals)
const USDC_ADAPTER = "0x2F25deB3848C207fc8E0c34035B3Ba7fC157602B";

const walletClient = createWalletClient({
  chain: celo,
  transport: custom(window.ethereum),
});

const [address] = await walletClient.getAddresses();

const hash = await walletClient.sendTransaction({
  account: address,
  to: "0xRecipientAddress",
  value: parseEther("0.01"),
  feeCurrency: USDC_ADAPTER, // Pay gas in USDC
});

console.log("Transaction hash:", hash);
```

### Estimate Gas Price in Fee Currency

```typescript
import { createPublicClient, http } from "viem";
import { celo } from "viem/chains";

const USDC_ADAPTER = "0x2F25deB3848C207fc8E0c34035B3Ba7fC157602B";

const publicClient = createPublicClient({
  chain: celo,
  transport: http("https://forno.celo.org"),
});

// Get gas price in USDC
const priceHex = await publicClient.request({
  method: "eth_gasPrice",
  params: [USDC_ADAPTER],
});

const gasPrice = BigInt(priceHex);
console.log("Gas price in USDC:", gasPrice);
```

### Serialize Transaction (CIP-64)

```typescript
import { serializeTransaction } from "viem/celo";
import { parseGwei, parseEther } from "viem";

const USDC_ADAPTER = "0x2F25deB3848C207fc8E0c34035B3Ba7fC157602B";

const serialized = serializeTransaction({
  chainId: 42220,
  gas: 21000n,
  feeCurrency: USDC_ADAPTER,
  maxFeePerGas: parseGwei("20"),
  maxPriorityFeePerGas: parseGwei("2"),
  nonce: 1,
  to: "0xRecipientAddress",
  value: parseEther("0.01"),
});
```

## Key Concepts

### Transaction Type

Fee currency transactions use CIP-64 type `0x7b` (123 decimal). This is a Celo-specific transaction type.

### Gas Overhead

Non-CELO fee currencies add approximately 50,000 gas overhead for the currency conversion.

### Adapters vs Token Addresses

- **6-decimal tokens** (USDC, USDT): Must use adapter address
- **18-decimal tokens** (cUSD, cEUR, cREAL): Use token address directly

Adapters normalize decimals since Celo's gas calculations use 18 decimals internally.

### Querying Available Currencies

**Using celocli:**
```bash
celocli network:whitelist --node https://forno.celo.org
```

**Using FeeCurrencyDirectory contract:**
```typescript
import { createPublicClient, http } from "viem";
import { celo } from "viem/chains";

const FEE_CURRENCY_DIRECTORY = "0x9212Fb72ae65367A7c887eC4Ad9bE310BAC611BF";

const publicClient = createPublicClient({
  chain: celo,
  transport: http("https://forno.celo.org"),
});

const currencies = await publicClient.readContract({
  address: FEE_CURRENCY_DIRECTORY,
  abi: [{
    name: "getCurrencies",
    type: "function",
    stateMutability: "view",
    inputs: [],
    outputs: [{ type: "address[]" }],
  }],
  functionName: "getCurrencies",
});

console.log("Allowed fee currencies:", currencies);
```

## Limitations

1. **Wallet Dependency**: Only works with Celo-native wallets (MiniPay, Valora) or custom dApp implementations
2. **Library Dependency**: Requires viem (ethers.js/web3.js don't support feeCurrency)
3. **Gas Overhead**: ~50k additional gas for non-CELO currencies
4. **Balance Requirements**: User must have sufficient balance in the chosen fee currency

## Advanced: Custom Fee Currency Selector UI

Build a UI that lets users choose their gas payment token:

```tsx
import { useState } from "react";
import { useAccount, useBalance } from "wagmi";
import { celo } from "viem/chains";

const FEE_CURRENCIES = [
  { symbol: "CELO", address: null, adapter: null },
  {
    symbol: "USDC",
    address: "0xcebA9300f2b948710d2653dD7B07f33A8B32118C",
    adapter: "0x2F25deB3848C207fc8E0c34035B3Ba7fC157602B",
  },
  {
    symbol: "USDT",
    address: "0x48065fbbe25f71c9282ddf5e1cd6d6a887483d5e",
    adapter: "0x0e2a3e05bc9a16f5292a6170456a710cb89c6f72",
  },
  {
    symbol: "cUSD",
    address: "0x765DE816845861e75A25fCA122bb6898B8B1282a",
    adapter: null,
  },
];

interface FeeCurrency {
  symbol: string;
  address: string | null;
  adapter: string | null;
}

function FeeCurrencySelector({
  onSelect,
}: {
  onSelect: (currency: FeeCurrency) => void;
}) {
  const { address } = useAccount();
  const [selected, setSelected] = useState(0);

  const handleChange = (index: number) => {
    setSelected(index);
    onSelect(FEE_CURRENCIES[index]);
  };

  return (
    <div>
      <label>Pay gas with:</label>
      <select
        value={selected}
        onChange={(e) => handleChange(Number(e.target.value))}
      >
        {FEE_CURRENCIES.map((currency, i) => (
          <option key={currency.symbol} value={i}>
            {currency.symbol}
          </option>
        ))}
      </select>
    </div>
  );
}

// Usage in transaction
function useFeeCurrencyTransaction() {
  const [feeCurrency, setFeeCurrency] = useState<FeeCurrency>(FEE_CURRENCIES[0]);

  const getFeeCurrencyAddress = () => {
    if (!feeCurrency.address) return undefined; // CELO native
    return feeCurrency.adapter || feeCurrency.address;
  };

  return { feeCurrency, setFeeCurrency, getFeeCurrencyAddress };
}
```

## Advanced: Server-Side Transaction Building

Build fee currency transactions server-side for gasless or sponsored transactions:

```typescript
import { createWalletClient, http, parseEther } from "viem";
import { privateKeyToAccount } from "viem/accounts";
import { celo } from "viem/chains";

const USDC_ADAPTER = "0x2F25deB3848C207fc8E0c34035B3Ba7fC157602B";

async function buildSponsoredTransaction(
  recipientAddress: `0x${string}`,
  amount: bigint
) {
  // Sponsor account pays gas in USDC
  const sponsorAccount = privateKeyToAccount(
    process.env.SPONSOR_PRIVATE_KEY as `0x${string}`
  );

  const walletClient = createWalletClient({
    account: sponsorAccount,
    chain: celo,
    transport: http("https://forno.celo.org"),
  });

  const hash = await walletClient.sendTransaction({
    to: recipientAddress,
    value: amount,
    feeCurrency: USDC_ADAPTER,
  });

  return hash;
}

// Example: sponsor a user's transaction
async function sponsorUserTransfer() {
  const hash = await buildSponsoredTransaction(
    "0xUserAddress",
    parseEther("1")
  );
  console.log("Sponsored transaction:", hash);
}
```

## Additional Resources

- [fee-currencies.md](references/fee-currencies.md) - Complete token addresses and adapters
- [wallet-support.md](references/wallet-support.md) - Detailed wallet compatibility guide

### skills/fee-abstraction/references/fee-currencies.md

# Fee Currencies Reference

Source: https://docs.celo.org/developer/fee-currency

## Overview

Celo allows paying gas fees in tokens other than the native CELO currency. The protocol maintains a governable allowlist of tokens through the `FeeCurrencyDirectory` contract.

## Mainnet Fee Currencies (Chain ID: 42220)

| Token | Decimals | Token Address | Adapter Address | Use in feeCurrency |
|-------|----------|---------------|-----------------|-------------------|
| CELO | 18 | Native | - | Leave empty |
| USDC | 6 | 0xcebA9300f2b948710d2653dD7B07f33A8B32118C | 0x2F25deB3848C207fc8E0c34035B3Ba7fC157602B | Adapter |
| USDT | 6 | 0x48065fbbe25f71c9282ddf5e1cd6d6a887483d5e | 0x0e2a3e05bc9a16f5292a6170456a710cb89c6f72 | Adapter |
| cUSD | 18 | 0x765DE816845861e75A25fCA122bb6898B8B1282a | - | Token |
| cEUR | 18 | 0xD8763CBa276a3738E6DE85b4b3bF5FDed6D6cA73 | - | Token |
| cREAL | 18 | 0xe8537a3d056DA446677B9E9d6c5dB704EaAb4787 | - | Token |

## Celo Sepolia Testnet Fee Currencies (Chain ID: 11142220)

| Token | Decimals | Token Address | Adapter Address | Use in feeCurrency |
|-------|----------|---------------|-----------------|-------------------|
| CELO | 18 | Native | - | Leave empty |
| USDC | 6 | 0x2F25deB3848C207fc8E0c34035B3Ba7fC157602B | 0x4822e58de6f5e485eF90df51C41CE01721331dC0 | Adapter |

## Why Adapters?

Adapters are needed to normalize decimals for tokens that use different precision:

- USDC and USDT use **6 decimals**
- Celo's gas calculations use **18 decimals** internally
- Adapters convert between these precisions

For 18-decimal tokens (cUSD, cEUR, cREAL), use the token address directly.

## TypeScript Constants

```typescript
// Mainnet Fee Currency Addresses
export const MAINNET_FEE_CURRENCIES = {
  USDC: {
    token: "0xcebA9300f2b948710d2653dD7B07f33A8B32118C",
    adapter: "0x2F25deB3848C207fc8E0c34035B3Ba7fC157602B",
    decimals: 6,
  },
  USDT: {
    token: "0x48065fbbe25f71c9282ddf5e1cd6d6a887483d5e",
    adapter: "0x0e2a3e05bc9a16f5292a6170456a710cb89c6f72",
    decimals: 6,
  },
  cUSD: {
    token: "0x765DE816845861e75A25fCA122bb6898B8B1282a",
    adapter: null, // Use token address directly
    decimals: 18,
  },
  cEUR: {
    token: "0xD8763CBa276a3738E6DE85b4b3bF5FDed6D6cA73",
    adapter: null,
    decimals: 18,
  },
  cREAL: {
    token: "0xe8537a3d056DA446677B9E9d6c5dB704EaAb4787",
    adapter: null,
    decimals: 18,
  },
} as const;

// Testnet Fee Currency Addresses
export const SEPOLIA_FEE_CURRENCIES = {
  USDC: {
    token: "0x2F25deB3848C207fc8E0c34035B3Ba7fC157602B",
    adapter: "0x4822e58de6f5e485eF90df51C41CE01721331dC0",
    decimals: 6,
  },
} as const;

// Helper to get feeCurrency address
export function getFeeCurrencyAddress(
  currency: keyof typeof MAINNET_FEE_CURRENCIES,
  isTestnet = false
): `0x${string}` | undefined {
  const currencies = isTestnet ? SEPOLIA_FEE_CURRENCIES : MAINNET_FEE_CURRENCIES;
  const config = currencies[currency as keyof typeof currencies];
  if (!config) return undefined;

  // Use adapter if available, otherwise use token address
  return (config.adapter || config.token) as `0x${string}`;
}
```

## FeeCurrencyDirectory Contract

The allowlist of fee currencies is maintained in the `FeeCurrencyDirectory` contract.

**Contract Address (all networks):** `0x9212Fb72ae65367A7c887eC4Ad9bE310BAC611BF`

### Query Available Currencies

```typescript
import { createPublicClient, http } from "viem";
import { celo } from "viem/chains";

const FEE_CURRENCY_DIRECTORY = "0x9212Fb72ae65367A7c887eC4Ad9bE310BAC611BF";

const FEE_CURRENCY_DIRECTORY_ABI = [
  {
    name: "getCurrencies",
    type: "function",
    stateMutability: "view",
    inputs: [],
    outputs: [{ type: "address[]" }],
  },
  {
    name: "getCurrencyConfig",
    type: "function",
    stateMutability: "view",
    inputs: [{ name: "token", type: "address" }],
    outputs: [
      { name: "oracle", type: "address" },
      { name: "intrinsicGas", type: "uint256" },
    ],
  },
] as const;

const publicClient = createPublicClient({
  chain: celo,
  transport: http("https://forno.celo.org"),
});

// Get all allowed fee currencies
const currencies = await publicClient.readContract({
  address: FEE_CURRENCY_DIRECTORY,
  abi: FEE_CURRENCY_DIRECTORY_ABI,
  functionName: "getCurrencies",
});

console.log("Allowed fee currencies:", currencies);
```

### Using celocli

```bash
# List all whitelisted fee currencies
celocli network:whitelist --node https://forno.celo.org

# For testnet
celocli network:whitelist --node https://forno.celo-sepolia.celo-testnet.org
```

## Transaction Type

Fee currency transactions use CIP-64 transaction type `0x7b` (123 in decimal).

## Gas Overhead

Transactions using non-CELO fee currencies incur approximately **50,000 additional gas** for the fee currency conversion.

## Viem Usage Examples

### Basic Transaction

```typescript
import { createWalletClient, custom, parseEther } from "viem";
import { celo } from "viem/chains";

const USDC_ADAPTER = "0x2F25deB3848C207fc8E0c34035B3Ba7fC157602B";

const walletClient = createWalletClient({
  chain: celo,
  transport: custom(window.ethereum),
});

const hash = await walletClient.sendTransaction({
  account: address,
  to: recipient,
  value: parseEther("0.01"),
  feeCurrency: USDC_ADAPTER,
});
```

### Serialize Transaction

```typescript
import { serializeTransaction } from "viem/celo";
import { parseGwei, parseEther } from "viem";

const USDC_ADAPTER = "0x2F25deB3848C207fc8E0c34035B3Ba7fC157602B";

const serialized = serializeTransaction({
  chainId: 42220,
  gas: 21001n,
  feeCurrency: USDC_ADAPTER,
  maxFeePerGas: parseGwei("20"),
  maxPriorityFeePerGas: parseGwei("2"),
  nonce: 69,
  to: "0x1234512345123451234512345123451234512345",
  value: parseEther("0.01"),
});
```

### Get Gas Price in Fee Currency

```typescript
import { createPublicClient, http } from "viem";
import { celo } from "viem/chains";

const USDC_ADAPTER = "0x2F25deB3848C207fc8E0c34035B3Ba7fC157602B";

const publicClient = createPublicClient({
  chain: celo,
  transport: http("https://forno.celo.org"),
});

const priceHex = await publicClient.request({
  method: "eth_gasPrice",
  params: [USDC_ADAPTER],
});

const gasPrice = BigInt(priceHex);
```

## Library Support

| Library | feeCurrency Support |
|---------|---------------------|
| viem | Supported |
| ethers.js | Not supported |
| web3.js | Not supported |

Viem is the recommended library for Celo development when using fee currencies.

### skills/fee-abstraction/references/wallet-support.md

# Wallet Support for Fee Abstraction

Source: https://docs.celo.org/wallet

## Overview

Celo's fee abstraction feature requires wallets that support the `feeCurrency` field in transactions. Most standard EVM wallets don't support this field.

## Wallet Compatibility

### Full Support

These wallets natively support fee abstraction:

| Wallet | Type | Fee Currency Selection | Notes |
|--------|------|----------------------|-------|
| MiniPay | Mobile | Automatic (cUSD) | Built into Opera Mini, optimized for stablecoin payments |
| Valora | Mobile | User selectable | Native Celo wallet with full fee currency support |
| Celo Terminal | Desktop | User selectable | Desktop wallet with Ledger support |

### No Support

These wallets use Ethereum-compatible transaction formats without `feeCurrency`:

| Wallet | Reason | Workaround |
|--------|--------|------------|
| MetaMask | Uses standard EIP-1559 transactions | Gas paid in CELO only |
| Coinbase Wallet | Standard EVM format | Gas paid in CELO only |
| Trust Wallet | Standard EVM format | Gas paid in CELO only |
| Other EVM Wallets | Standard EVM format | Gas paid in CELO only |

> **Note**: When using MetaMask or other EVM wallets, gas fees will automatically be paid in CELO because they use Ethereum-compatible transaction formats.

## Building Custom Fee Currency Support

If you need fee abstraction with wallets that don't natively support it, you can build custom solutions:

### Option 1: Custom dApp UI

Build a dApp that constructs transactions with `feeCurrency` before sending to the wallet:

```typescript
import { createWalletClient, custom } from "viem";
import { celo } from "viem/chains";

const CUSD_ADDRESS = "0x765DE816845861e75A25fCA122bb6898B8B1282a";

const walletClient = createWalletClient({
  chain: celo,
  transport: custom(window.ethereum),
});

// Note: This only works if the wallet passes through the feeCurrency field
// Most EVM wallets will ignore this field
const hash = await walletClient.sendTransaction({
  account: address,
  to: recipient,
  value: 0n,
  feeCurrency: CUSD_ADDRESS,
});
```

### Option 2: Sponsored Transactions

Use a backend service to sponsor gas fees:

```typescript
// Backend service pays gas in fee currency on behalf of user
async function sponsorTransaction(userTx: Transaction) {
  const sponsorWallet = createWalletClient({
    account: sponsorAccount,
    chain: celo,
    transport: http(),
  });

  // Execute user's intent with sponsor paying gas
  return sponsorWallet.sendTransaction({
    ...userTx,
    feeCurrency: USDC_ADAPTER,
  });
}
```

### Option 3: Account Abstraction

For complex use cases, consider ERC-4337 Account Abstraction with a Paymaster:

- User signs operations (not transactions)
- Bundler submits the actual transaction
- Paymaster can pay gas in any token

## MiniPay Integration

MiniPay is optimized for stablecoin transactions with minimal gas fees.

### Detecting MiniPay

```typescript
function isMiniPay(): boolean {
  return (
    typeof window !== "undefined" &&
    window.ethereum?.isMiniPay === true
  );
}
```

### Using Fee Currency in MiniPay

```typescript
import { createWalletClient, custom, parseUnits } from "viem";
import { celo } from "viem/chains";

// MiniPay uses cUSD by default for fee currency
const CUSD_ADDRESS = "0x765DE816845861e75A25fCA122bb6898B8B1282a";

async function sendWithMiniPay(to: string, amountInCusd: string) {
  if (!isMiniPay()) {
    throw new Error("MiniPay not detected");
  }

  const walletClient = createWalletClient({
    chain: celo,
    transport: custom(window.ethereum),
  });

  const [address] = await walletClient.getAddresses();

  // Transfer cUSD with gas paid in cUSD
  const hash = await walletClient.sendTransaction({
    account: address,
    to: CUSD_ADDRESS,
    data: encodeFunctionData({
      abi: erc20Abi,
      functionName: "transfer",
      args: [to, parseUnits(amountInCusd, 18)],
    }),
    feeCurrency: CUSD_ADDRESS,
  });

  return hash;
}
```

## Valora Integration

Valora supports fee currency selection in its UI.

### Deep Linking

```typescript
// Open Valora with a payment request
const valoraUrl = `celo://wallet/pay?address=${recipient}&amount=${amount}&token=cUSD`;
window.open(valoraUrl);
```

### WalletConnect

Valora supports WalletConnect. When connected via WalletConnect, transactions can include `feeCurrency`:

```typescript
import { createWalletClient, custom } from "viem";
import { celo } from "viem/chains";

// Connected via WalletConnect to Valora
const walletClient = createWalletClient({
  chain: celo,
  transport: custom(walletConnectProvider),
});

// Valora will honor the feeCurrency field
const hash = await walletClient.sendTransaction({
  account: address,
  to: recipient,
  value: amount,
  feeCurrency: CUSD_ADDRESS,
});
```

## Recommendations

1. **For mobile-first apps**: Use MiniPay or Valora integration
2. **For web dApps**:
   - Support both MiniPay/Valora (with fee currency) and MetaMask (CELO gas)
   - Detect wallet type and adjust UX accordingly
3. **For sponsored transactions**: Build a backend service that pays gas on behalf of users
4. **For cross-wallet support**: Consider Account Abstraction (ERC-4337)

## Detection Example

```typescript
async function detectWalletCapabilities() {
  if (typeof window === "undefined" || !window.ethereum) {
    return { connected: false };
  }

  const isMiniPay = window.ethereum.isMiniPay === true;
  const isValora = window.ethereum.isValora === true;
  const supportsFeeCurrency = isMiniPay || isValora;

  return {
    connected: true,
    isMiniPay,
    isValora,
    supportsFeeCurrency,
    recommendedFeeCurrency: supportsFeeCurrency
      ? "0x765DE816845861e75A25fCA122bb6898B8B1282a" // cUSD
      : undefined,
  };
}
```

### skills/minipay-integration/SKILL.md

---
name: minipay-integration
description: Build Mini Apps for MiniPay wallet. Use when building applications for MiniPay, detecting MiniPay wallet, or creating mobile-first dApps for Celo.
license: Apache-2.0
metadata:
  author: celo-org
  version: "1.0.0"
---

# MiniPay Integration

This skill covers building Mini Apps for MiniPay, the fastest growing non-custodial wallet in the Global South with 10M+ activations.

## When to Use

- Building Mini Apps for MiniPay
- Detecting MiniPay wallet in your dApp
- Creating mobile-first payment applications
- Integrating with MiniPay's discovery page

## What is MiniPay?

MiniPay is a stablecoin wallet with a built-in Mini App discovery page. It's available as:
- Built into Opera Mini browser (Android)
- Standalone app (Android and iOS)

Key features:
- Phone number mapping to wallet addresses
- Sub-cent transaction fees
- 2MB lightweight footprint
- Supports USDm (cUSD), USDC, and USDT

## Quick Start

### Create a MiniPay App

```bash
npx @celo/celo-composer@latest create -t minipay
```

This scaffolds a Next.js app pre-configured for MiniPay.

## Detecting MiniPay

Check if the user is using MiniPay:

```typescript
function isMiniPay(): boolean {
  return typeof window !== "undefined" &&
         window.ethereum?.isMiniPay === true;
}
```

**Important:** This code must run in a browser environment, not Node.js.

## Connecting Wallet

MiniPay automatically injects the wallet. Request account access:

```typescript
async function connectWallet(): Promise<string | null> {
  if (typeof window === "undefined" || !window.ethereum) {
    return null;
  }

  const accounts = await window.ethereum.request({
    method: "eth_requestAccounts",
    params: [],
  });

  return accounts[0] || null;
}
```

**Important:** Hide the "Connect Wallet" button when inside MiniPay - the connection is implicit.

```typescript
const [address, setAddress] = useState<string | null>(null);
const inMiniPay = isMiniPay();

useEffect(() => {
  if (inMiniPay) {
    connectWallet().then(setAddress);
  }
}, [inMiniPay]);

return (
  <div>
    {!inMiniPay && (
      <button onClick={() => connectWallet().then(setAddress)}>
        Connect Wallet
      </button>
    )}
    {address && <p>Connected: {address}</p>}
  </div>
);
```

## Reading Balances

```typescript
import { createPublicClient, http, formatUnits } from "viem";
import { celo } from "viem/chains";

const publicClient = createPublicClient({
  chain: celo,
  transport: http(),
});

const USDM_ADDRESS = "0x765de816845861e75a25fca122bb6898b8b1282a";

const ERC20_ABI = [
  {
    name: "balanceOf",
    type: "function",
    stateMutability: "view",
    inputs: [{ name: "account", type: "address" }],
    outputs: [{ type: "uint256" }],
  },
] as const;

async function getUSDmBalance(address: string): Promise<string> {
  const balance = await publicClient.readContract({
    address: USDM_ADDRESS,
    abi: ERC20_ABI,
    functionName: "balanceOf",
    args: [address as `0x${string}`],
  });

  return formatUnits(balance, 18);
}
```

## Sending Transactions

Use viem or wagmi for transactions. MiniPay does not support ethers.js.

```typescript
import { createWalletClient, custom, parseUnits, encodeFunctionData } from "viem";
import { celo } from "viem/chains";

const USDM_ADDRESS = "0x765de816845861e75a25fca122bb6898b8b1282a";

const ERC20_ABI = [
  {
    name: "transfer",
    type: "function",
    stateMutability: "nonpayable",
    inputs: [
      { name: "to", type: "address" },
      { name: "amount", type: "uint256" },
    ],
    outputs: [{ type: "bool" }],
  },
] as const;

async function sendUSDm(to: string, amount: string): Promise<string> {
  const walletClient = createWalletClient({
    chain: celo,
    transport: custom(window.ethereum),
  });

  const [address] = await walletClient.getAddresses();

  const hash = await walletClient.sendTransaction({
    account: address,
    to: USDM_ADDRESS,
    data: encodeFunctionData({
      abi: ERC20_ABI,
      functionName: "transfer",
      args: [to as `0x${string}`, parseUnits(amount, 18)],
    }),
  });

  return hash;
}
```

## Testing Your Mini App

### 1. Set Up ngrok

MiniPay cannot access localhost. Use ngrok to create a tunnel:

```bash
ngrok http 3000
```

### 2. Enable Developer Mode in MiniPay

1. Open MiniPay > Settings > About
2. Tap Version number repeatedly until Developer Mode is enabled
3. Go to Settings > Developer Settings
4. Enable "Use Testnet" for Celo Sepolia

### 3. Load Your App

1. Open MiniPay > Tap compass icon
2. Select "Test Page"
3. Enter your ngrok HTTPS URL
4. Tap "Go"

## Requirements and Limitations

### Supported
- Celo Mainnet and Celo Sepolia Testnet only
- viem v2+ and wagmi libraries
- TypeScript v5+, Node.js v20+
- USDm (cUSD), USDC, and USDT stablecoins

### Not Supported
- ethers.js (use viem instead)
- EIP-1559 transactions (legacy only)
- Message signing
- Android/iOS emulators (use real device)
- Other blockchain networks

## Dependencies

```json
{
  "dependencies": {
    "viem": "^2.0.0",
    "@celo/abis": "^11.0.0"
  },
  "devDependencies": {
    "typescript": "^5.0.0"
  }
}
```

## Additional Resources

- [testing-guide.md](references/testing-guide.md) - Detailed testing instructions
- [troubleshooting.md](references/troubleshooting.md) - Common issues and solutions
- [code-examples.md](references/code-examples.md) - Gas estimation, fee currency, React hooks

### skills/minipay-integration/references/code-examples.md

# MiniPay Code Examples

## Transaction Confirmation

Always wait for transaction confirmation:

```typescript
import { createPublicClient, http } from "viem";
import { celo } from "viem/chains";

const publicClient = createPublicClient({
  chain: celo,
  transport: http(),
});

async function waitForTransaction(hash: `0x${string}`): Promise<boolean> {
  const receipt = await publicClient.waitForTransactionReceipt({ hash });
  return receipt.status === "success";
}
```

## Gas Estimation

Estimate gas for transactions:

```typescript
import { createPublicClient, http, formatUnits, encodeFunctionData } from "viem";
import { celo } from "viem/chains";

const publicClient = createPublicClient({
  chain: celo,
  transport: http(),
});

// Estimate gas in CELO
const gasEstimate = await publicClient.estimateGas({
  account: address,
  to: USDM_ADDRESS,
  data: encodeFunctionData({
    abi: ERC20_ABI,
    functionName: "transfer",
    args: [recipient, amount],
  }),
});

// Get gas price
const gasPrice = await publicClient.request({
  method: "eth_gasPrice",
  params: [],
});

// Calculate fee
const fee = BigInt(gasEstimate) * BigInt(gasPrice);
console.log("Estimated fee:", formatUnits(fee, 18), "CELO");
```

## Fee Currency (Pay Gas with Stablecoins)

MiniPay supports paying gas fees with USDm:

```typescript
import { createWalletClient, custom, encodeFunctionData } from "viem";
import { celo } from "viem/chains";

const USDM_ADDRESS = "0x765de816845861e75a25fca122bb6898b8b1282a";

const walletClient = createWalletClient({
  chain: celo,
  transport: custom(window.ethereum),
});

const hash = await walletClient.sendTransaction({
  account: address,
  to: USDM_ADDRESS,
  data: encodeFunctionData({
    abi: ERC20_ABI,
    functionName: "transfer",
    args: [recipient, amount],
  }),
  feeCurrency: USDM_ADDRESS, // Pay gas with USDm
});
```

**Note:** Only USDm is currently supported for fee abstraction.

## Deeplinks

Open MiniPay's Add Cash screen:

```typescript
const openAddCash = () => {
  window.location.href = "https://minipay.opera.com/add_cash";
};
```

## Complete Transfer Example

Full example with error handling:

```typescript
import {
  createPublicClient,
  createWalletClient,
  custom,
  http,
  parseUnits,
  formatUnits,
  encodeFunctionData,
} from "viem";
import { celo } from "viem/chains";

const USDM_ADDRESS = "0x765de816845861e75a25fca122bb6898b8b1282a";

const ERC20_ABI = [
  {
    name: "transfer",
    type: "function",
    stateMutability: "nonpayable",
    inputs: [
      { name: "to", type: "address" },
      { name: "amount", type: "uint256" },
    ],
    outputs: [{ type: "bool" }],
  },
  {
    name: "balanceOf",
    type: "function",
    stateMutability: "view",
    inputs: [{ name: "account", type: "address" }],
    outputs: [{ type: "uint256" }],
  },
] as const;

const publicClient = createPublicClient({
  chain: celo,
  transport: http(),
});

async function transferUSDm(
  to: string,
  amount: string
): Promise<{ success: boolean; hash?: string; error?: string }> {
  try {
    // Check if in MiniPay
    if (typeof window === "undefined" || !window.ethereum?.isMiniPay) {
      return { success: false, error: "Not in MiniPay" };
    }

    const walletClient = createWalletClient({
      chain: celo,
      transport: custom(window.ethereum),
    });

    const [address] = await walletClient.getAddresses();

    // Check balance
    const balance = await publicClient.readContract({
      address: USDM_ADDRESS,
      abi: ERC20_ABI,
      functionName: "balanceOf",
      args: [address],
    });

    const amountWei = parseUnits(amount, 18);

    if (balance < amountWei) {
      return {
        success: false,
        error: `Insufficient balance. Have ${formatUnits(balance, 18)}, need ${amount}`,
      };
    }

    // Send transaction
    const hash = await walletClient.sendTransaction({
      account: address,
      to: USDM_ADDRESS,
      data: encodeFunctionData({
        abi: ERC20_ABI,
        functionName: "transfer",
        args: [to as `0x${string}`, amountWei],
      }),
    });

    // Wait for confirmation
    const receipt = await publicClient.waitForTransactionReceipt({ hash });

    if (receipt.status === "success") {
      return { success: true, hash };
    } else {
      return { success: false, hash, error: "Transaction failed" };
    }
  } catch (error) {
    return {
      success: false,
      error: error instanceof Error ? error.message : "Unknown error",
    };
  }
}
```

## React Hook Example

```typescript
import { useState, useEffect, useCallback } from "react";
import { createWalletClient, createPublicClient, custom, http, formatUnits } from "viem";
import { celo } from "viem/chains";

const USDM_ADDRESS = "0x765de816845861e75a25fca122bb6898b8b1282a";

const ERC20_ABI = [
  {
    name: "balanceOf",
    type: "function",
    stateMutability: "view",
    inputs: [{ name: "account", type: "address" }],
    outputs: [{ type: "uint256" }],
  },
] as const;

export function useMiniPay() {
  const [address, setAddress] = useState<string | null>(null);
  const [balance, setBalance] = useState<string | null>(null);
  const [isMiniPay, setIsMiniPay] = useState(false);
  const [isLoading, setIsLoading] = useState(true);

  useEffect(() => {
    const init = async () => {
      if (typeof window === "undefined" || !window.ethereum) {
        setIsLoading(false);
        return;
      }

      const inMiniPay = window.ethereum.isMiniPay === true;
      setIsMiniPay(inMiniPay);

      if (inMiniPay) {
        try {
          const accounts = await window.ethereum.request({
            method: "eth_requestAccounts",
            params: [],
          });
          if (accounts[0]) {
            setAddress(accounts[0]);
          }
        } catch (error) {
          console.error("Failed to connect:", error);
        }
      }

      setIsLoading(false);
    };

    init();
  }, []);

  const fetchBalance = useCallback(async () => {
    if (!address) return;

    const publicClient = createPublicClient({
      chain: celo,
      transport: http(),
    });

    const bal = await publicClient.readContract({
      address: USDM_ADDRESS,
      abi: ERC20_ABI,
      functionName: "balanceOf",
      args: [address as `0x${string}`],
    });

    setBalance(formatUnits(bal, 18));
  }, [address]);

  useEffect(() => {
    if (address) {
      fetchBalance();
    }
  }, [address, fetchBalance]);

  return {
    address,
    balance,
    isMiniPay,
    isLoading,
    refreshBalance: fetchBalance,
  };
}
```

## Usage in Component

```tsx
function WalletInfo() {
  const { address, balance, isMiniPay, isLoading } = useMiniPay();

  if (isLoading) {
    return <div>Loading...</div>;
  }

  if (!isMiniPay) {
    return <div>Please open this app in MiniPay</div>;
  }

  return (
    <div>
      <p>Address: {address}</p>
      <p>Balance: {balance} USDm</p>
    </div>
  );
}
```

### skills/minipay-integration/references/testing-guide.md

# MiniPay Testing Guide

## Prerequisites

- MiniPay app installed (Opera Mini or standalone)
- Node.js 20+
- ngrok account (free tier works)
- Real Android or iOS device (emulators not supported)

## Local Development Setup

### 1. Start Your Development Server

```bash
npm run dev
# App running at http://localhost:3000
```

### 2. Create ngrok Tunnel

```bash
# Install ngrok if needed
npm install -g ngrok

# Create tunnel to your local server
ngrok http 3000
```

Copy the HTTPS URL (e.g., `https://abc123.ngrok-free.app`).

**Important:** ngrok URLs change every time you restart. Update the URL in MiniPay each time.

### 3. Framework Configuration

#### Vite

```typescript
// vite.config.ts
import { defineConfig } from "vite";

export default defineConfig({
  server: {
    allowedHosts: [".ngrok.io", ".ngrok-free.app"],
  },
});
```

#### Next.js

```javascript
// next.config.js
module.exports = {
  async headers() {
    return [
      {
        source: "/:path*",
        headers: [
          { key: "Access-Control-Allow-Origin", value: "*" },
        ],
      },
    ];
  },
};
```

## Enable Developer Mode in MiniPay

1. Open MiniPay app on your phone
2. Navigate to **Settings**
3. Scroll to **About** section
4. Tap **Version** number repeatedly (7+ times)
5. You'll see "Developer Mode enabled" message
6. Go back to **Settings**
7. New option: **Developer Settings** appears
8. Enable **Developer Mode** toggle
9. Enable **Use Testnet** to test on Celo Sepolia

## Load Your App in MiniPay

1. Open MiniPay app
2. Tap the **compass icon** (discovery)
3. Tap **Test Page** (or **Load Test Page**)
4. Enter your ngrok URL (HTTPS)
5. Tap **Go**

Your Mini App loads inside MiniPay's webview.

## Get Testnet Funds

1. Get CELO from faucet: https://faucet.celo.org
2. Swap CELO for stablecoins: https://app.mento.org

## Debugging

### Remote Debugging with Chrome

1. Connect phone via USB
2. Enable USB debugging on phone
3. Open `chrome://inspect` in Chrome
4. Find your app's webview and click "inspect"

### Check MiniPay Detection

```typescript
console.log("Is MiniPay:", window.ethereum?.isMiniPay);
console.log("Provider:", window.ethereum);
```

### Monitor ngrok Traffic

ngrok provides a dashboard at `http://localhost:4040`:
- See all incoming requests
- Inspect request/response headers
- Replay requests for debugging

## Environment Variables

For local development, create `.env.local`:

```bash
# Optional: WalletConnect for non-MiniPay testing
NEXT_PUBLIC_WC_PROJECT_ID=your_walletconnect_project_id
```

## Security Notes

- ngrok URLs are publicly accessible
- Never expose sensitive data in tunnels
- Don't use production credentials in development

### skills/minipay-integration/references/troubleshooting.md

# MiniPay Troubleshooting

## Common Errors

### "Cannot read property of undefined"

**Cause:** Accessing `window.ethereum` before checking if it exists.

**Solution:** Always check for browser environment first:
```typescript
if (typeof window !== "undefined" && window.ethereum) {
  // Safe to use window.ethereum
}
```

### Transaction Fails Silently

**Cause:** MiniPay uses legacy transactions, EIP-1559 properties are ignored.

**Solution:** Don't include `maxFeePerGas` or `maxPriorityFeePerGas` in transactions. Viem handles this automatically when using Celo chains.

### "eth_sendTransaction not implemented"

**Cause:** Using HTTP transport instead of injected provider.

**Solution:** Use `custom(window.ethereum)` transport for wallet operations:
```typescript
// Wrong
const client = createWalletClient({
  chain: celo,
  transport: http("https://forno.celo.org"),
});

// Correct
const client = createWalletClient({
  chain: celo,
  transport: custom(window.ethereum),
});
```

### App Not Loading in MiniPay

**Possible causes:**
1. ngrok tunnel expired or restarted
2. Using HTTP instead of HTTPS
3. Mixed content errors

**Solutions:**
- Restart ngrok and get new URL
- Always use the HTTPS URL from ngrok
- Check browser console for mixed content warnings

### Gas Estimation Errors

**Cause:** Insufficient funds or invalid transaction parameters.

**Solutions:**
- Ensure account has sufficient balance for gas
- For fee currency transactions, ensure account has enough USDm
- Verify recipient address is valid
- Check token decimals (USDm uses 18, USDC/USDT use 6)

### Wallet Not Detected

**Cause:** App not running inside MiniPay webview.

**Solution:** Verify you're testing within MiniPay:
```typescript
console.log("Is MiniPay:", window.ethereum?.isMiniPay);
console.log("Provider exists:", !!window.ethereum);
```

### Transaction Pending Forever

**Cause:** Gas price too low or network congestion.

**Solutions:**
- Wait for network conditions to improve
- Increase gas price if setting manually
- Check transaction on Celoscan

### CORS Errors

**Cause:** Cross-origin requests blocked.

**Solution:** Configure your server to allow cross-origin requests or use appropriate headers in your framework configuration.

### Message Signing Not Working

**Note:** Message signing is not currently supported in MiniPay.

### EIP-1559 Errors

**Cause:** MiniPay only supports legacy transactions.

**Solution:** Don't pass `maxFeePerGas` or `maxPriorityFeePerGas`. Viem handles this automatically for Celo chains.

## Debugging Tips

### Check MiniPay Detection

```typescript
console.log("Is MiniPay:", window.ethereum?.isMiniPay);
console.log("Provider:", window.ethereum);
console.log("Accounts:", await window.ethereum?.request({
  method: "eth_accounts"
}));
```

### Remote Debugging with Chrome

1. Connect phone via USB
2. Enable USB debugging on phone
3. Open `chrome://inspect` in Chrome
4. Find your app's webview and click "inspect"

### Monitor ngrok Traffic

ngrok provides a local dashboard at `http://localhost:4040` where you can:
- See all incoming requests
- Inspect request/response headers
- Replay requests for debugging

## Testing Checklist

### Basic Functionality
- [ ] App loads in MiniPay webview
- [ ] Wallet address detected automatically
- [ ] Connect button hidden when in MiniPay
- [ ] Balance reads correctly

### Transactions
- [ ] Transactions submit successfully
- [ ] Transaction confirmation works
- [ ] Error handling displays properly
- [ ] Correct decimals for each token type

### Edge Cases
- [ ] Handle network errors gracefully
- [ ] Handle insufficient balance
- [ ] Handle user rejection
- [ ] Handle invalid addresses

### skills/thirdweb/SKILL.md

---
name: thirdweb
description: Use thirdweb SDK for Celo development. Includes wallet connection, contract deployment, and pre-built UI components.
license: Apache-2.0
metadata:
  author: celo-org
  version: "1.0.0"
---

# Thirdweb for Celo

Thirdweb is a full-stack Web3 development platform with SDK support for Celo.

Source: https://docs.celo.org/tooling/libraries-sdks/thirdweb-sdk/index.md

## When to Use

- Building dApps with pre-built UI components
- Deploying contracts without writing deployment scripts
- Integrating 500+ wallet options
- Building cross-chain applications

## Installation

```bash
npm install thirdweb
```

Or create a new project:

```bash
npx thirdweb create app
```

## Client Setup

### Get Client ID

1. Go to https://thirdweb.com/team
2. Create a project with localhost in allowed domains
3. Copy the client ID

### Initialize Client

```typescript
import { createThirdwebClient } from "thirdweb";

export const client = createThirdwebClient({
  clientId: process.env.NEXT_PUBLIC_THIRDWEB_CLIENT_ID!,
});
```

For server-side usage:

```typescript
const client = createThirdwebClient({
  secretKey: process.env.THIRDWEB_SECRET_KEY!,
});
```

Source: https://portal.thirdweb.com/typescript/v5/getting-started

## Chain Configuration

### Using Predefined Chains

```typescript
import { celo } from "thirdweb/chains";

// Use directly
const chain = celo;
```

### Custom Chain Definition

```typescript
import { defineChain } from "thirdweb";

const celoChain = defineChain(42220);

// Or with custom RPC
const celoCustom = defineChain({
  id: 42220,
  rpc: "https://forno.celo.org",
});
```

Source: https://portal.thirdweb.com/typescript/v5/chain

## React Provider Setup

```tsx
import { ThirdwebProvider } from "thirdweb/react";

function App({ children }: { children: React.ReactNode }) {
  return (
    <ThirdwebProvider>
      {children}
    </ThirdwebProvider>
  );
}
```

## Wallet Connection

### ConnectButton Component

```tsx
import { ConnectButton } from "thirdweb/react";
import { celo } from "thirdweb/chains";
import { client } from "./client";

function WalletConnect() {
  return (
    <ConnectButton
      client={client}
      chain={celo}
    />
  );
}
```

### With Specific Wallets

```tsx
import { ConnectButton } from "thirdweb/react";
import { createWallet } from "thirdweb/wallets";

const wallets = [
  createWallet("io.metamask"),
  createWallet("com.coinbase.wallet"),
  createWallet("app.valora"),
];

function WalletConnect() {
  return (
    <ConnectButton
      client={client}
      wallets={wallets}
    />
  );
}
```

## Contract Interaction

### Get Contract Reference

```typescript
import { getContract } from "thirdweb";
import { celo } from "thirdweb/chains";

const contract = getContract({
  client,
  chain: celo,
  address: "0x...",
});
```

### Read Contract Data

```tsx
import { useReadContract } from "thirdweb/react";
import { balanceOf } from "thirdweb/extensions/erc20";

function TokenBalance({ address }: { address: string }) {
  const { data, isLoading } = useReadContract(
    balanceOf,
    {
      contract,
      address,
    }
  );

  if (isLoading) return <div>Loading...</div>;
  return <div>Balance: {data?.toString()}</div>;
}
```

### Write to Contract

```tsx
import { useSendTransaction } from "thirdweb/react";
import { transfer } from "thirdweb/extensions/erc20";

function TransferTokens() {
  const { mutate: sendTransaction, isPending } = useSendTransaction();

  async function handleTransfer() {
    const transaction = transfer({
      contract,
      to: "0x...",
      amount: "10",
    });

    sendTransaction(transaction);
  }

  return (
    <button onClick={handleTransfer} disabled={isPending}>
      Transfer
    </button>
  );
}
```

## Account Hooks

### Get Active Account

```tsx
import { useActiveAccount } from "thirdweb/react";

function Account() {
  const account = useActiveAccount();

  if (!account) return <div>Not connected</div>;
  return <div>Connected: {account.address}</div>;
}
```

### Get Wallet Balance

```tsx
import { useWalletBalance } from "thirdweb/react";
import { celo } from "thirdweb/chains";

function Balance() {
  const account = useActiveAccount();
  const { data, isLoading } = useWalletBalance({
    client,
    chain: celo,
    address: account?.address,
  });

  if (isLoading) return <div>Loading...</div>;
  return <div>{data?.displayValue} {data?.symbol}</div>;
}
```

## Server-Side Usage

```typescript
import { createThirdwebClient } from "thirdweb";
import { getContract } from "thirdweb";
import { celo } from "thirdweb/chains";
import { getNFTs } from "thirdweb/extensions/erc1155";

const client = createThirdwebClient({
  secretKey: process.env.THIRDWEB_SECRET_KEY!,
});

const contract = getContract({
  client,
  chain: celo,
  address: "0x...",
});

const nfts = await getNFTs({ contract });
```

## Pre-built Extensions

Thirdweb provides type-safe extensions for common contracts:

| Extension | Import Path |
|-----------|-------------|
| ERC20 | `thirdweb/extensions/erc20` |
| ERC721 | `thirdweb/extensions/erc721` |
| ERC1155 | `thirdweb/extensions/erc1155` |

## Deployment

Deploy to decentralized storage:

```bash
npx thirdweb deploy --app
```

## Environment Variables

```bash
# .env
NEXT_PUBLIC_THIRDWEB_CLIENT_ID=your_client_id
THIRDWEB_SECRET_KEY=your_secret_key  # Server-side only
```

## Dependencies

```json
{
  "dependencies": {
    "thirdweb": "^5.0.0"
  }
}
```

## Additional Resources

- [extensions.md](references/extensions.md) - Available contract extensions

### skills/thirdweb/references/extensions.md

# Thirdweb Extensions Reference

Source: https://portal.thirdweb.com/typescript/v5

## Overview

Thirdweb provides type-safe extensions for interacting with common smart contract standards. Extensions handle ABI encoding/decoding and provide a clean API.

## ERC20 Extensions

```typescript
import {
  balanceOf,
  transfer,
  approve,
  allowance,
  totalSupply,
  decimals,
  name,
  symbol,
} from "thirdweb/extensions/erc20";
```

### Read Balance

```typescript
import { balanceOf } from "thirdweb/extensions/erc20";

const balance = await balanceOf({
  contract,
  address: "0x...",
});
```

### Transfer Tokens

```typescript
import { transfer } from "thirdweb/extensions/erc20";

const transaction = transfer({
  contract,
  to: "0x...",
  amount: "100", // Human-readable amount
});
```

### Approve Spending

```typescript
import { approve } from "thirdweb/extensions/erc20";

const transaction = approve({
  contract,
  spender: "0x...",
  amount: "1000",
});
```

## ERC721 Extensions

```typescript
import {
  balanceOf,
  ownerOf,
  transferFrom,
  approve,
  setApprovalForAll,
  getOwnedNFTs,
  getNFT,
} from "thirdweb/extensions/erc721";
```

### Get NFT Metadata

```typescript
import { getNFT } from "thirdweb/extensions/erc721";

const nft = await getNFT({
  contract,
  tokenId: 1n,
});

console.log(nft.metadata);
```

### Get Owned NFTs

```typescript
import { getOwnedNFTs } from "thirdweb/extensions/erc721";

const nfts = await getOwnedNFTs({
  contract,
  owner: "0x...",
});
```

### Transfer NFT

```typescript
import { transferFrom } from "thirdweb/extensions/erc721";

const transaction = transferFrom({
  contract,
  from: "0x...",
  to: "0x...",
  tokenId: 1n,
});
```

## ERC1155 Extensions

```typescript
import {
  balanceOf,
  balanceOfBatch,
  safeTransferFrom,
  getNFTs,
  getNFT,
} from "thirdweb/extensions/erc1155";
```

### Get Token Balance

```typescript
import { balanceOf } from "thirdweb/extensions/erc1155";

const balance = await balanceOf({
  contract,
  owner: "0x...",
  tokenId: 1n,
});
```

### Batch Balance Check

```typescript
import { balanceOfBatch } from "thirdweb/extensions/erc1155";

const balances = await balanceOfBatch({
  contract,
  owners: ["0x...", "0x..."],
  tokenIds: [1n, 2n],
});
```

## Using Extensions with React

### Read with Hook

```tsx
import { useReadContract } from "thirdweb/react";
import { balanceOf } from "thirdweb/extensions/erc20";

function Balance() {
  const { data, isLoading } = useReadContract(
    balanceOf,
    {
      contract,
      address: userAddress,
    }
  );

  return <div>{data?.toString()}</div>;
}
```

### Write with Hook

```tsx
import { useSendTransaction } from "thirdweb/react";
import { transfer } from "thirdweb/extensions/erc20";

function Transfer() {
  const { mutate: sendTransaction } = useSendTransaction();

  function handleTransfer() {
    const tx = transfer({
      contract,
      to: recipient,
      amount: "10",
    });
    sendTransaction(tx);
  }

  return <button onClick={handleTransfer}>Transfer</button>;
}
```

## Contract Setup

All extensions require a contract reference:

```typescript
import { getContract } from "thirdweb";
import { celo } from "thirdweb/chains";

const contract = getContract({
  client,
  chain: celo,
  address: "0x765de816845861e75a25fca122bb6898b8b1282a", // USDm
});
```

### skills/viem/SKILL.md

---
name: viem
description: Use viem for Celo development. Includes fee currency support, transaction signing, and Celo-specific configurations.
license: Apache-2.0
metadata:
  author: celo-org
  version: "1.0.0"
---

# Viem for Celo

Viem is a lightweight TypeScript library with first-class Celo support. It powers wagmi and RainbowKit.

Source: https://viem.sh/docs/chains/celo

## When to Use

- Building dApps that interact with Celo
- Sending transactions with alternative fee currencies
- Reading contract state and blockchain data
- Signing messages and transactions

## Installation

```bash
npm install viem
```

## Chain Configuration

Source: https://github.com/wevm/viem (chain definitions)

### Mainnet

```typescript
import { celo } from "viem/chains";

// Chain ID: 42220
// RPC: https://forno.celo.org
// Explorer: https://celoscan.io
```

### Testnet (Celo Sepolia)

```typescript
import { celoSepolia } from "viem/chains";

// Chain ID: 11142220
// RPC: https://forno.celo-sepolia.celo-testnet.org
// Explorer: https://celo-sepolia.blockscout.com
```

### Custom Chain with Celo Config

```typescript
import { defineChain } from "viem";
import { chainConfig } from "viem/celo";

export const customCeloChain = defineChain({
  ...chainConfig,
  id: 42220,
  name: "Custom Celo",
  // ...
});
```

## Client Setup

### Public Client (Read Operations)

```typescript
import { createPublicClient, http } from "viem";
import { celo } from "viem/chains";

const publicClient = createPublicClient({
  chain: celo,
  transport: http(),
});

// Read contract state
const balance = await publicClient.getBalance({
  address: "0x...",
});
```

### Wallet Client (Write Operations)

```typescript
import { createWalletClient, custom } from "viem";
import { celo } from "viem/chains";

const walletClient = createWalletClient({
  chain: celo,
  transport: custom(window.ethereum),
});

const [address] = await walletClient.getAddresses();
```

## Fee Currency Support

Celo allows paying gas fees in tokens other than CELO. Use whitelisted fee currency adapters.

Source: https://viem.sh/docs/chains/celo

### Fee Currency Addresses - Mainnet

| Token | Adapter Address |
|-------|-----------------|
| USDC | 0x2F25deB3848C207fc8E0c34035B3Ba7fC157602B |
| USDT | 0x0e2a3e05bc9a16f5292a6170456a710cb89c6f72 |

### Fee Currency Addresses - Celo Sepolia

| Token | Adapter Address |
|-------|-----------------|
| USDC | 0x4822e58de6f5e485eF90df51C41CE01721331dC0 |

### Serialize Transaction with Fee Currency

```typescript
import { serializeTransaction } from "viem/celo";
import { parseGwei, parseEther } from "viem";

const serialized = serializeTransaction({
  chainId: 42220,
  gas: 21001n,
  feeCurrency: "0x2F25deB3848C207fc8E0c34035B3Ba7fC157602B", // USDC adapter
  maxFeePerGas: parseGwei("20"),
  maxPriorityFeePerGas: parseGwei("2"),
  nonce: 69,
  to: "0x1234512345123451234512345123451234512345",
  value: parseEther("0.01"),
});
```

### Send Transaction with Fee Currency

```typescript
import { createWalletClient, custom, parseEther } from "viem";
import { celo } from "viem/chains";

const USDC_ADAPTER = "0x2F25deB3848C207fc8E0c34035B3Ba7fC157602B";

const walletClient = createWalletClient({
  chain: celo,
  transport: custom(window.ethereum),
});

const [address] = await walletClient.getAddresses();

// Send transaction paying gas in USDC
const hash = await walletClient.sendTransaction({
  account: address,
  to: "0x...",
  value: parseEther("1"),
  feeCurrency: USDC_ADAPTER,
});
```

### Contract Call with Fee Currency

```typescript
const hash = await walletClient.writeContract({
  address: CONTRACT_ADDRESS,
  abi: CONTRACT_ABI,
  functionName: "transfer",
  args: [recipient, amount],
  feeCurrency: USDC_ADAPTER,
});
```

## Celo Utilities

### Parse Transaction

```typescript
import { parseTransaction } from "viem/celo";

// Supports CIP-64, EIP-1559, EIP-2930, and Legacy transactions
const transaction = parseTransaction("0x7cf846...");
```

### Serialize Transaction

```typescript
import { serializeTransaction } from "viem/celo";

const serialized = serializeTransaction({
  chainId: 42220,
  feeCurrency: "0x2F25deB3848C207fc8E0c34035B3Ba7fC157602B",
  // ... other params
});
```

## Reading Contract Data

```typescript
import { createPublicClient, http } from "viem";
import { celo } from "viem/chains";

const publicClient = createPublicClient({
  chain: celo,
  transport: http(),
});

const ERC20_ABI = [
  {
    name: "balanceOf",
    type: "function",
    stateMutability: "view",
    inputs: [{ name: "account", type: "address" }],
    outputs: [{ type: "uint256" }],
  },
] as const;

const balance = await publicClient.readContract({
  address: "0x765de816845861e75a25fca122bb6898b8b1282a", // USDm
  abi: ERC20_ABI,
  functionName: "balanceOf",
  args: ["0x..."],
});
```

## Multicall

Batch multiple read calls efficiently:

```typescript
const results = await publicClient.multicall({
  contracts: [
    {
      address: TOKEN_ADDRESS,
      abi: ERC20_ABI,
      functionName: "balanceOf",
      args: [userAddress],
    },
    {
      address: TOKEN_ADDRESS,
      abi: ERC20_ABI,
      functionName: "totalSupply",
    },
  ],
});
```

## Important Notes

- Viem is the recommended library for Celo (ethers.js and web3.js don't support `feeCurrency`)
- Fee currency transactions use type `0x7b` (CIP-64)
- Transactions with fee currencies incur ~50,000 additional gas
- Omitting `feeCurrency` defaults to paying in CELO
- Use `viem/celo` for Celo-specific utilities (parseTransaction, serializeTransaction)

## Dependencies

```json
{
  "dependencies": {
    "viem": "^2.0.0"
  }
}
```

## Additional Resources

- [fee-currencies.md](references/fee-currencies.md) - Complete fee currency reference

### skills/viem/references/fee-currencies.md

# Fee Currencies Reference

Source: https://viem.sh/docs/chains/celo

## Overview

Celo allows paying gas fees in tokens other than the native CELO currency. The protocol maintains a governable allowlist of tokens through the `FeeCurrencyDirectory` contract.

## Mainnet Fee Currencies

| Token | Token Address | Adapter Address |
|-------|---------------|-----------------|
| USDC | 0xcebA9300f2b948710d2653dD7B07f33A8B32118C | 0x2F25deB3848C207fc8E0c34035B3Ba7fC157602B |
| USDT | 0x48065fbbe25f71c9282ddf5e1cd6d6a887483d5e | 0x0e2a3e05bc9a16f5292a6170456a710cb89c6f72 |

## Celo Sepolia Testnet Fee Currencies

| Token | Token Address | Adapter Address |
|-------|---------------|-----------------|
| USDC | 0x2F25deB3848C207fc8E0c34035B3Ba7fC157602B | 0x4822e58de6f5e485eF90df51C41CE01721331dC0 |

## Why Adapters?

Adapters are needed to normalize decimals for tokens that use different precision. USDC and USDT use 6 decimals, but Celo's gas calculations use 18 decimals. The adapter addresses handle this conversion.

## Usage with Viem

### Serialize Transaction

```typescript
import { serializeTransaction } from "viem/celo";
import { parseGwei, parseEther } from "viem";

// Use the ADAPTER address (not the token address) for feeCurrency
const USDC_ADAPTER = "0x2F25deB3848C207fc8E0c34035B3Ba7fC157602B";

const serialized = serializeTransaction({
  chainId: 42220,
  gas: 21001n,
  feeCurrency: USDC_ADAPTER,
  maxFeePerGas: parseGwei("20"),
  maxPriorityFeePerGas: parseGwei("2"),
  nonce: 69,
  to: "0x1234512345123451234512345123451234512345",
  value: parseEther("0.01"),
});
```

### Send Transaction

```typescript
import { createWalletClient, custom } from "viem";
import { celo } from "viem/chains";

const USDC_ADAPTER = "0x2F25deB3848C207fc8E0c34035B3Ba7fC157602B";

const walletClient = createWalletClient({
  chain: celo,
  transport: custom(window.ethereum),
});

const [address] = await walletClient.getAddresses();

const hash = await walletClient.sendTransaction({
  account: address,
  to: recipient,
  value: 0n,
  feeCurrency: USDC_ADAPTER,
});
```

## Discovering Fee Currencies

### Using celocli

```bash
celocli network:whitelist --node https://forno.celo.org
```

### Using FeeCurrencyDirectory Contract

```typescript
const FEE_CURRENCY_DIRECTORY = "0x9212Fb72ae65367A7c887eC4Ad9bE310BAC611BF";

const currencies = await publicClient.readContract({
  address: FEE_CURRENCY_DIRECTORY,
  abi: [{
    name: "getCurrencies",
    type: "function",
    stateMutability: "view",
    inputs: [],
    outputs: [{ type: "address[]" }],
  }],
  functionName: "getCurrencies",
});
```

## Transaction Type

Fee currency transactions use CIP-64 transaction type `0x7b` (123 in decimal).

## Gas Overhead

Transactions using non-CELO fee currencies incur approximately 50,000 additional gas for the fee currency conversion.

## Library Support

| Library | feeCurrency Support |
|---------|---------------------|
| viem | ✓ Supported |
| ethers.js | ✗ Not supported |
| web3.js | ✗ Not supported |

Viem is the recommended library for Celo development when using fee currencies.

### skills/wagmi/SKILL.md

---
name: wagmi
description: Use wagmi React hooks for Celo dApps. Includes wallet connection, transaction hooks, and React integration patterns.
license: Apache-2.0
metadata:
  author: celo-org
  version: "1.0.0"
---

# Wagmi for Celo

Wagmi is a React library for building Ethereum applications with hooks. It uses viem under the hood.

Source: https://wagmi.sh

## When to Use

- Building React dApps on Celo
- Implementing wallet connection flows
- Managing blockchain state in React components
- Using React hooks for contract interactions

## Installation

```bash
npm install wagmi viem@2.x @tanstack/react-query
```

## Configuration

### Basic Setup

```typescript
// config.ts
import { http, createConfig } from "wagmi";
import { celo, celoSepolia } from "wagmi/chains";

export const config = createConfig({
  chains: [celo, celoSepolia],
  transports: {
    [celo.id]: http(),
    [celoSepolia.id]: http(),
  },
});
```

### With Connectors

```typescript
import { http, createConfig } from "wagmi";
import { celo, celoSepolia } from "wagmi/chains";
import { injected, walletConnect, metaMask } from "wagmi/connectors";

const projectId = process.env.NEXT_PUBLIC_WALLETCONNECT_PROJECT_ID!;

export const config = createConfig({
  chains: [celo, celoSepolia],
  connectors: [
    injected(),
    walletConnect({ projectId }),
    metaMask(),
  ],
  transports: {
    [celo.id]: http(),
    [celoSepolia.id]: http(),
  },
});
```

Source: https://wagmi.sh/react/guides/connect-wallet

## Provider Setup

```tsx
// app.tsx
import { WagmiProvider } from "wagmi";
import { QueryClient, QueryClientProvider } from "@tanstack/react-query";
import { config } from "./config";

const queryClient = new QueryClient();

function App({ children }: { children: React.ReactNode }) {
  return (
    <WagmiProvider config={config}>
      <QueryClientProvider client={queryClient}>
        {children}
      </QueryClientProvider>
    </WagmiProvider>
  );
}
```

## Wallet Connection

### Display Wallet Options

```tsx
import { useConnect, useConnectors } from "wagmi";

function WalletOptions() {
  const { connect } = useConnect();
  const connectors = useConnectors();

  return (
    <div>
      {connectors.map((connector) => (
        <button
          key={connector.uid}
          onClick={() => connect({ connector })}
        >
          {connector.name}
        </button>
      ))}
    </div>
  );
}
```

### Display Connected Account

```tsx
import { useAccount, useDisconnect } from "wagmi";

function Account() {
  const { address, isConnected, chain } = useAccount();
  const { disconnect } = useDisconnect();

  if (!isConnected) return <WalletOptions />;

  return (
    <div>
      <p>Connected: {address}</p>
      <p>Chain: {chain?.name}</p>
      <button onClick={() => disconnect()}>Disconnect</button>
    </div>
  );
}
```

## Reading Contract Data

```tsx
import { useReadContract } from "wagmi";

const ERC20_ABI = [
  {
    name: "balanceOf",
    type: "function",
    stateMutability: "view",
    inputs: [{ name: "account", type: "address" }],
    outputs: [{ type: "uint256" }],
  },
] as const;

function TokenBalance({ address }: { address: `0x${string}` }) {
  const { data: balance, isLoading } = useReadContract({
    address: "0x765de816845861e75a25fca122bb6898b8b1282a", // USDm
    abi: ERC20_ABI,
    functionName: "balanceOf",
    args: [address],
  });

  if (isLoading) return <div>Loading...</div>;

  return <div>Balance: {balance?.toString()}</div>;
}
```

## Writing to Contracts

```tsx
import { useWriteContract, useWaitForTransactionReceipt } from "wagmi";
import { parseEther } from "viem";

function TransferToken() {
  const { writeContract, data: hash, isPending } = useWriteContract();

  const { isLoading: isConfirming, isSuccess } = useWaitForTransactionReceipt({
    hash,
  });

  async function handleTransfer() {
    writeContract({
      address: "0x765de816845861e75a25fca122bb6898b8b1282a",
      abi: ERC20_ABI,
      functionName: "transfer",
      args: ["0x...", parseEther("10")],
    });
  }

  return (
    <div>
      <button onClick={handleTransfer} disabled={isPending}>
        {isPending ? "Confirming..." : "Transfer"}
      </button>
      {isConfirming && <div>Waiting for confirmation...</div>}
      {isSuccess && <div>Transaction confirmed!</div>}
    </div>
  );
}
```

## Sending Transactions

```tsx
import { useSendTransaction, useWaitForTransactionReceipt } from "wagmi";
import { parseEther } from "viem";

function SendCelo() {
  const { sendTransaction, data: hash, isPending } = useSendTransaction();

  const { isSuccess } = useWaitForTransactionReceipt({ hash });

  return (
    <button
      onClick={() =>
        sendTransaction({
          to: "0x...",
          value: parseEther("0.1"),
        })
      }
      disabled={isPending}
    >
      Send 0.1 CELO
    </button>
  );
}
```

## Chain Switching

```tsx
import { useSwitchChain } from "wagmi";
import { celo, celoSepolia } from "wagmi/chains";

function NetworkSwitcher() {
  const { switchChain, isPending } = useSwitchChain();

  return (
    <div>
      <button
        onClick={() => switchChain({ chainId: celo.id })}
        disabled={isPending}
      >
        Switch to Celo Mainnet
      </button>
      <button
        onClick={() => switchChain({ chainId: celoSepolia.id })}
        disabled={isPending}
      >
        Switch to Celo Sepolia
      </button>
    </div>
  );
}
```

## Common Hooks

| Hook | Purpose |
|------|---------|
| useAccount | Get connected account info |
| useConnect | Connect wallet |
| useDisconnect | Disconnect wallet |
| useReadContract | Read contract state |
| useWriteContract | Write to contract |
| useSendTransaction | Send native currency |
| useWaitForTransactionReceipt | Wait for tx confirmation |
| useSwitchChain | Switch networks |
| useBalance | Get account balance |
| useChainId | Get current chain ID |

## Celo Chain IDs

| Network | Chain ID |
|---------|----------|
| Celo Mainnet | 42220 |
| Celo Sepolia | 11142220 |

## Dependencies

```json
{
  "dependencies": {
    "wagmi": "^2.0.0",
    "viem": "^2.0.0",
    "@tanstack/react-query": "^5.0.0"
  }
}
```

## Additional Resources

- [hooks-reference.md](references/hooks-reference.md) - Complete hooks reference

### skills/wagmi/references/hooks-reference.md

# Wagmi Hooks Reference

Source: https://wagmi.sh/react/api/hooks

## Account Hooks

### useAccount

Get information about the connected account.

```tsx
import { useAccount } from "wagmi";

function Component() {
  const { address, isConnected, isConnecting, chain } = useAccount();

  if (!isConnected) return <div>Not connected</div>;
  return <div>Connected to {chain?.name} as {address}</div>;
}
```

### useBalance

Get the balance of an address.

```tsx
import { useBalance } from "wagmi";

function Balance({ address }: { address: `0x${string}` }) {
  const { data, isLoading } = useBalance({ address });

  if (isLoading) return <div>Loading...</div>;
  return <div>{data?.formatted} {data?.symbol}</div>;
}
```

## Connection Hooks

### useConnect

Connect to a wallet.

```tsx
import { useConnect } from "wagmi";
import { injected } from "wagmi/connectors";

function Connect() {
  const { connect, isPending, error } = useConnect();

  return (
    <button onClick={() => connect({ connector: injected() })}>
      {isPending ? "Connecting..." : "Connect"}
    </button>
  );
}
```

### useDisconnect

Disconnect the current wallet.

```tsx
import { useDisconnect } from "wagmi";

function Disconnect() {
  const { disconnect } = useDisconnect();
  return <button onClick={() => disconnect()}>Disconnect</button>;
}
```

### useConnectors

Get available connectors.

```tsx
import { useConnectors } from "wagmi";

function Connectors() {
  const connectors = useConnectors();
  return connectors.map((c) => <div key={c.uid}>{c.name}</div>);
}
```

## Contract Hooks

### useReadContract

Read data from a contract.

```tsx
import { useReadContract } from "wagmi";

function TokenName() {
  const { data, isLoading } = useReadContract({
    address: "0x...",
    abi: erc20Abi,
    functionName: "name",
  });

  return <div>{isLoading ? "Loading..." : data}</div>;
}
```

### useWriteContract

Write to a contract.

```tsx
import { useWriteContract } from "wagmi";

function Approve() {
  const { writeContract, isPending } = useWriteContract();

  return (
    <button
      onClick={() =>
        writeContract({
          address: "0x...",
          abi: erc20Abi,
          functionName: "approve",
          args: [spender, amount],
        })
      }
    >
      {isPending ? "Approving..." : "Approve"}
    </button>
  );
}
```

### useReadContracts

Batch multiple contract reads.

```tsx
import { useReadContracts } from "wagmi";

function MultipleReads() {
  const { data } = useReadContracts({
    contracts: [
      { address: "0x...", abi: erc20Abi, functionName: "name" },
      { address: "0x...", abi: erc20Abi, functionName: "symbol" },
    ],
  });

  return (
    <div>
      {data?.[0].result} ({data?.[1].result})
    </div>
  );
}
```

## Transaction Hooks

### useSendTransaction

Send a transaction.

```tsx
import { useSendTransaction } from "wagmi";
import { parseEther } from "viem";

function Send() {
  const { sendTransaction, isPending } = useSendTransaction();

  return (
    <button
      onClick={() =>
        sendTransaction({
          to: "0x...",
          value: parseEther("0.1"),
        })
      }
    >
      Send
    </button>
  );
}
```

### useWaitForTransactionReceipt

Wait for a transaction to be confirmed.

```tsx
import { useWaitForTransactionReceipt } from "wagmi";

function TxStatus({ hash }: { hash: `0x${string}` }) {
  const { isLoading, isSuccess } = useWaitForTransactionReceipt({ hash });

  if (isLoading) return <div>Confirming...</div>;
  if (isSuccess) return <div>Confirmed!</div>;
  return null;
}
```

## Network Hooks

### useChainId

Get the current chain ID.

```tsx
import { useChainId } from "wagmi";

function ChainId() {
  const chainId = useChainId();
  return <div>Chain ID: {chainId}</div>;
}
```

### useSwitchChain

Switch to a different chain.

```tsx
import { useSwitchChain } from "wagmi";

function SwitchNetwork() {
  const { switchChain, isPending } = useSwitchChain();

  return (
    <button onClick={() => switchChain({ chainId: 42220 })}>
      Switch to Celo
    </button>
  );
}
```

## Celo-Specific Configuration

### Custom RPC Endpoints

```typescript
import { http, createConfig } from "wagmi";
import { celo } from "wagmi/chains";

export const config = createConfig({
  chains: [celo],
  transports: {
    [celo.id]: http("https://forno.celo.org"),
  },
});
```

### Multiple Networks

```typescript
import { celo, celoSepolia } from "wagmi/chains";

export const config = createConfig({
  chains: [celo, celoSepolia],
  transports: {
    [celo.id]: http(),
    [celoSepolia.id]: http(),
  },
});
```

### skills/x402/SKILL.md

---
name: x402
description: x402 HTTP-native payment protocol for AI agents on Celo. Use when implementing pay-per-use APIs, agent micropayments, or HTTP 402 Payment Required flows with stablecoins.
license: Apache-2.0
metadata:
  author: celo-org
  version: "1.0.0"
---

# x402: HTTP-Native Agent Payments

x402 is an open protocol that activates the HTTP 402 "Payment Required" status code, enabling AI agents and applications to make instant, permissionless micropayments using stablecoins.

## When to Use

- Implementing pay-per-use API endpoints
- Building AI agents that pay for services autonomously
- Creating micropayment flows for content or data access
- Accepting stablecoin payments without traditional payment infrastructure

## Key Benefits

| Feature | Traditional Payments | x402 |
|---------|---------------------|------|
| Setup Time | Days to weeks | Minutes |
| Settlement | 2-7 days | Sub-second on Celo |
| Fees | 2-3% + $0.30 | ~$0.001 gas |
| Minimum Payment | $0.50+ | $0.001 |
| AI Agent Support | Not possible | Native |

## Installation

```bash
npm install thirdweb
```

## Client Side (React)

Use the `useFetchWithPayment` hook for automatic payment handling:

```typescript
import { useFetchWithPayment } from "thirdweb/react";
import { createThirdwebClient } from "thirdweb";

const client = createThirdwebClient({ clientId: "your-client-id" });

function PaidAPIComponent() {
  const { fetchWithPayment, isPending } = useFetchWithPayment(client);

  const handleApiCall = async () => {
    // Automatically handles:
    // - Wallet connection prompts
    // - Payment signing
    // - Insufficient funds UI
    // - Retry logic
    const data = await fetchWithPayment(
      "https://api.example.com/paid-endpoint"
    );
    console.log(data);
  };

  return (
    <button onClick={handleApiCall} disabled={isPending}>
      {isPending ? "Processing..." : "Access Premium Content"}
    </button>
  );
}
```

## Client Side (TypeScript)

For non-React applications, use `wrapFetchWithPayment`:

```typescript
import { wrapFetchWithPayment } from "thirdweb/x402";
import { createThirdwebClient } from "thirdweb";
import { privateKeyToAccount } from "thirdweb/wallets";

const client = createThirdwebClient({ clientId: "your-client-id" });
const account = privateKeyToAccount({ client, privateKey: "0x..." });

const fetchWithPayment = wrapFetchWithPayment({
  client,
  account,
  paymentOptions: {
    maxValue: "1000000", // Max payment in base units
  },
});

// Use like regular fetch - payments handled automatically
const response = await fetchWithPayment("https://api.example.com/premium");
const data = await response.json();
```

## Server Side (Next.js)

Accept x402 payments in API endpoints:

```typescript
// app/api/premium-content/route.ts
import { settlePayment, facilitator } from "thirdweb/x402";
import { createThirdwebClient } from "thirdweb";
import { celo } from "thirdweb/chains";

const client = createThirdwebClient({
  secretKey: process.env.THIRDWEB_SECRET_KEY,
});

const thirdwebFacilitator = facilitator({
  client,
  serverWalletAddress: "0xYourServerWalletAddress",
});

export async function GET(request: Request) {
  const paymentData =
    request.headers.get("PAYMENT-SIGNATURE") ||
    request.headers.get("X-PAYMENT");

  const result = await settlePayment({
    resourceUrl: "https://your-api.com/premium-content",
    method: "GET",
    paymentData,
    payTo: "0xYourWalletAddress",
    network: celo, // Use Celo chain
    price: "$0.01", // Price in USD
    facilitator: thirdwebFacilitator,
    routeConfig: {
      description: "Access to premium API content",
      mimeType: "application/json",
    },
  });

  if (result.status === 200) {
    return Response.json({ data: "premium content" });
  } else {
    return Response.json(result.responseBody, {
      status: result.status,
      headers: result.responseHeaders,
    });
  }
}
```

## Server Side (Express)

```typescript
import express from "express";
import { settlePayment, facilitator } from "thirdweb/x402";
import { createThirdwebClient } from "thirdweb";
import { celo } from "thirdweb/chains";

const app = express();

const client = createThirdwebClient({
  secretKey: process.env.THIRDWEB_SECRET_KEY,
});

const thirdwebFacilitator = facilitator({
  client,
  serverWalletAddress: "0xYourServerWalletAddress",
});

app.get("/api/premium", async (req, res) => {
  const paymentData = req.headers["payment-signature"] || req.headers["x-payment"];

  const result = await settlePayment({
    resourceUrl: `${req.protocol}://${req.get("host")}${req.originalUrl}`,
    method: "GET",
    paymentData,
    payTo: "0xYourWalletAddress",
    network: celo,
    price: "$0.05",
    facilitator: thirdwebFacilitator,
  });

  if (result.status === 200) {
    res.json({ data: "premium content" });
  } else {
    res.status(result.status).set(result.responseHeaders).json(result.responseBody);
  }
});
```

## Payment Flow

1. **Client requests resource** - AI agent or app sends HTTP request
2. **Server returns 402** - If no payment, returns `HTTP 402 Payment Required` with payment details
3. **Client signs payment** - Client signs payment authorization
4. **Client retries with payment** - Request sent with `X-PAYMENT` header
5. **Server verifies and settles** - Payment verified and settled on-chain
6. **Server delivers resource** - Content returned with receipt

## Supported Payment Tokens on Celo

| Token | Address | Decimals |
|-------|---------|----------|
| USDC | `0xcebA9300f2b948710d2653dD7B07f33A8B32118C` | 6 |
| USDT | `0x48065fbbe25f71c9282ddf5e1cd6d6a887483d5e` | 6 |
| USDm | `0x765DE816845861e75A25fCA122bb6898B8B1282a` | 18 |

## Celo Configuration

```typescript
import { celo, celoSepolia } from "thirdweb/chains";

// Mainnet
const mainnetConfig = {
  network: celo,
  price: "$0.01",
};

// Testnet (Sepolia)
const testnetConfig = {
  network: celoSepolia,
  price: "$0.01",
};
```

## AI Agent Usage

### Autonomous API Payments

```typescript
// AI agent paying for API calls autonomously
const agent = {
  wallet: agentWallet,
  fetchWithPayment: wrapFetchWithPayment({
    client,
    account: agentWallet
  }),
};

// Agent pays per API call - no API keys needed
const marketData = await agent.fetchWithPayment("https://api.market.com/prices");
const analysis = await agent.fetchWithPayment("https://api.ai.com/analyze");
```

### Pay-Per-Use AI Inference

```typescript
// Server: Charge based on actual token usage with "upto" scheme
const result = await settlePayment({
  resourceUrl: request.url,
  method: "POST",
  paymentData,
  payTo: "0xYourWallet",
  network: celo,
  scheme: "upto",           // Dynamic pricing
  price: "$1.00",           // Maximum amount
  minPrice: "$0.01",        // Minimum amount
  facilitator: thirdwebFacilitator,
});

// Verify first, then charge based on actual usage
const { tokens } = await runAIInference(prompt);
const actualPrice = tokens * 0.0001; // $0.0001 per token

await settlePayment({
  ...paymentArgs,
  price: actualPrice,
});
```

### Micropayments for Content

```typescript
// Pay-per-article instead of subscriptions
app.get("/articles/:id", async (req, res) => {
  const result = await settlePayment({
    resourceUrl: req.url,
    method: "GET",
    paymentData: req.headers["x-payment"],
    payTo: publisherWallet,
    network: celo,
    price: "$0.10",
    facilitator: thirdwebFacilitator,
    routeConfig: {
      description: "Premium article access",
    },
  });
  // ...
});
```

## Integration with ERC-8004

Combine trust verification with payments:

```typescript
import { ReputationRegistry } from '@chaoschain/sdk';
import { wrapFetchWithPayment } from 'thirdweb/x402';

async function payTrustedService(agentId, serviceUrl) {
  // 1. Check reputation first
  const summary = await reputationRegistry.getSummary(agentId);
  if (summary.averageScore < 80) {
    throw new Error('Service reputation too low');
  }

  // 2. Make payment
  const response = await fetchWithPayment(serviceUrl);

  // 3. Submit feedback
  await reputationRegistry.giveFeedback(agentId, 90, 0, 'starred', ...);

  return response.json();
}
```

## Environment Variables

```bash
# Client-side
NEXT_PUBLIC_THIRDWEB_CLIENT_ID=your_client_id

# Server-side
THIRDWEB_SECRET_KEY=your_secret_key
```

## Celo Network Reference

| Network | Chain ID | RPC Endpoint |
|---------|----------|--------------|
| Celo Mainnet | 42220 | https://forno.celo.org |
| Celo Sepolia | 11142220 | https://forno.celo-sepolia.celo-testnet.org |

## Why Celo for x402?

- **Low fees**: Gas costs under $0.001 per transaction
- **Fast finality**: ~1 second block times
- **Stablecoin support**: Native USDC, USDT, USDm
- **Fee abstraction**: Users can pay gas in stablecoins

## Additional Resources

- [x402 Official Website](https://www.x402.org)
- [thirdweb x402 Docs](https://portal.thirdweb.com/x402)
- [thirdweb Playground](https://playground.thirdweb.com/x402)
- [x402 Whitepaper](https://www.x402.org/x402-whitepaper.pdf)
- [GitHub Repository](https://github.com/coinbase/x402)

## Related Skills

- [8004](../8004/SKILL.md) - Trust layer for AI agents
- [thirdweb](../thirdweb/SKILL.md) - Full-stack Web3 development
- [fee-abstraction](../fee-abstraction/SKILL.md) - Pay gas with stablecoins


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "viral-sangani",
  "slug": "celo-agent-skills",
  "displayName": "Celo Agent Skills",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770722528583,
    "commit": "https://github.com/openclaw/skills/commit/908d99e11a9c15dd9c20bf8a8c8237e19a59a6d0"
  },
  "history": []
}
```

