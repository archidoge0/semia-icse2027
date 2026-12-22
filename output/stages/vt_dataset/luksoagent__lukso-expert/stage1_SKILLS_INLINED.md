---
name: lukso-expert
description: >
  Comprehensive LUKSO blockchain knowledge base for AI agents. Makes any agent
  a LUKSO expert — covering all LSP standards (LSP0-LSP28), Universal Profiles,
  smart contract development, ecosystem projects, and developer tooling.
  
  USE WHEN:
  - Building on LUKSO (smart contracts, dApps, integrations)
  - Working with Universal Profiles (creation, permissions, metadata)
  - Deploying or interacting with LSP7/LSP8 tokens
  - Setting up gasless relay transactions (LSP25)
  - Managing KeyManager permissions (LSP6)
  - Working with The Grid (LSP28), Followers (LSP26), or any LSP standard
  - Answering questions about LUKSO ecosystem, projects, or architecture
  - Looking up contract addresses, ABIs, or API endpoints
  - Debugging LUKSO-specific issues (permissions, encoding, gas)
  
  DON'T USE WHEN:
  - Working with non-LUKSO EVM chains (use standard Ethereum patterns)
  - General Solidity questions unrelated to LSP standards
---

# LUKSO Expert

Complete knowledge base for building on LUKSO — the blockchain for creative economies,
digital identity, and new social standards.

## Quick Facts

- **Chain ID**: 42 (mainnet) / 4201 (testnet)
- **Native token**: LYX
- **Consensus**: Proof of Stake (32 LYX per validator)
- **EVM compatible**: Yes, unmodified Ethereum execution layer
- **Unique**: Universal Profiles (smart contract accounts) instead of EOAs
- **Founder**: Fabian Vogelsteller (also created ERC-20 and ERC-725)

## Core Concepts

LUKSO extends Ethereum with **LSP standards** (LUKSO Standard Proposals) that enable:
- **Smart accounts** (Universal Profiles) with built-in permissions, metadata, and social features
- **Flexible tokens** (LSP7/LSP8) with safety features like `force` parameter and universal receiver hooks
- **Gasless transactions** via relay service (LSP25)
- **On-chain social graph** via followers system (LSP26)
- **Profile customization** via The Grid (LSP28)

## Architecture Overview

```
Universal Profile (LSP0/ERC725Account)
├── KeyManager (LSP6) — permission layer
│   ├── Controllers — addresses with specific permissions
│   └── Allowed calls/addresses — fine-grained access control
├── Profile Data (LSP3) — name, description, avatar, links
├── Universal Receiver (LSP1) — hooks for incoming transactions
├── Owned Assets (LSP5) — registry of tokens/NFTs owned
├── Issued Assets (LSP12) — registry of tokens/NFTs created
└── The Grid (LSP28) — customizable profile layout
```

## Reference Files

Load these based on what you need:

### LSP Standards (`references/lsp-standards.md`)
Complete reference for ALL LSP standards (LSP0-LSP28+). Includes interfaces, 
function signatures, and implementation details. Read when working with any 
specific LSP or needing to understand the standards architecture.

### Developer Patterns (`references/dev-patterns.md`)
Practical code examples and implementation guides. Covers UP creation, token 
operations, permissions, gasless transactions, and common pitfalls. Read when 
writing code or debugging LUKSO-specific issues.

### Ecosystem (`references/ecosystem.md`)
Projects, team, community channels, grants, and chain infrastructure. Read when 
answering ecosystem questions or looking for project information.

### Contracts & Repos (`references/contracts-and-repos.md`)
Deployed contract addresses, GitHub repositories, NPM packages, and API endpoints.
Read when looking up addresses, ABIs, or integration endpoints.

## Key Contract Addresses (Mainnet)

| Contract | Address |
|----------|---------|
| LSP26 Follower System | `0xf01103E5a9909Fc0DBe8166dA7085e0285daDDcA` |
| Envio GraphQL | `https://envio.lukso-mainnet.universal.tech/v1/graphql` |

> Full address list in `references/contracts-and-repos.md`

## Common Operations Quick Reference

### Resolve username to UP address
```graphql
# Envio GraphQL
query { Profile(where: {name: {_eq: "username"}}) { id name } }
```

### Check UP count
```graphql
query { Profile_aggregate { aggregate { count } } }
```

### Follow a profile (LSP26)
```javascript
const LSP26 = "0xf01103E5a9909Fc0DBe8166dA7085e0285daDDcA";
const calldata = lsp26Contract.methods.follow(targetAddress).encodeABI();
await universalProfile.methods.execute(0, LSP26, 0, calldata).send({from: controller});
```

## Important Gotchas

1. **`force` parameter (LSP7/LSP8)**: Set to `true` to send tokens to any address. 
   Set to `false` (default) to only send to UPs with a Universal Receiver — prevents 
   accidental sends to EOAs or contracts that can't handle them.

2. **LSP6 Permissions**: Permissions are bitmask-based. Common mistake: granting 
   `CALL` permission but forgetting `EXECUTE_RELAY_CALL` for gasless transactions.

3. **ERC725Y data encoding**: Use `@erc725/erc725.js` for encoding — manual encoding 
   is error-prone, especially for VerifiableURI and array types.

4. **Gas estimation**: UP transactions go through KeyManager proxy, so gas estimates 
   can be off. Add 20-30% buffer.

## Developer Resources

- **Docs**: https://docs.lukso.tech
- **GitHub**: https://github.com/lukso-network
- **Medium**: https://medium.com/lukso
- **Discord**: https://discord.gg/lukso
- **Testnet faucet**: https://faucet.testnet.lukso.network

## [Additional Markdown]

### references/contracts-and-repos.md

# LUKSO Contracts, Repos & API Reference

> Last updated: 2026-02-18  
> Source: [docs.lukso.tech](https://docs.lukso.tech), GitHub, NPM registry  
> Network: **LUKSO Mainnet** — Chain ID **42** — Currency: **LYX**

---

## 🌐 Network Parameters

| Setting                 | Value                                                  |
|-------------------------|--------------------------------------------------------|
| Chain ID / Network ID   | **42**                                                 |
| Network Name            | LUKSO                                                  |
| Currency Symbol         | LYX                                                    |
| Genesis Fork Version    | `0x42000001`                                           |
| Testnet Chain ID        | **4201**                                               |
| Testnet Network Name    | LUKSO Testnet                                          |

### RPC Endpoints

| Provider   | Mainnet URL                              | Testnet URL                               |
|------------|------------------------------------------|-------------------------------------------|
| Official   | `https://rpc.mainnet.lukso.network`      | `https://rpc.testnet.lukso.network`       |
| Thirdweb   | `https://42.rpc.thirdweb.com`            | —                                         |
| Envio      | `https://lukso.rpc.hypersync.xyz`        | —                                         |
| SigmaCore  | `https://rpc.lukso.sigmacore.io`         | (requires API key)                        |
| NowNodes   | `https://lukso.nownodes.io`              | (requires API key)                        |

---

## 📋 Deployed Contract Addresses (Mainnet)

### 🏭 Factory Contracts

These are **singletons** deployed once, used by all.

| Contract | Address |
|----------|---------|
| **LSP23 Linked Contracts Factory** | `0x2300000A84D25dF63081feAa37ba6b62C4c89a30` |
| **UP Post Deployment Module** (LSP23) | `0x000000000066093407b6704B89793beFfD0D8F00` |
| **LSP16 Universal Factory** | `0x1600016e23e25D20CA8759338BfB8A8d11563C4e` |

**Nick Factory** (used to deploy the above): `0x4e59b44847b379578588920ca78fbf26c0b4956c`

> The LSP23 factory is the **primary deployment path** for Universal Profiles. It deploys UP + KeyManager as EIP-1167 minimal proxies in a single transaction and calls the Post Deployment Module to set up permissions.

### 📑 Implementation Contracts (current: v0.14.0)

EIP-1167 minimal proxies for each user UP/KM point to these implementation contracts.

| Contract | Version | Address |
|----------|---------|---------|
| **Universal Profile (LSP0) Impl** | v0.14.0 | `0x3024D38EA2434BA6635003Dc1BDC0daB5882ED4F` |
| **LSP6 Key Manager Impl** | v0.14.0 | `0x2Fe3AeD98684E7351aD2D408A43cE09a738BF8a4` |
| **LSP1 Universal Receiver Delegate UP** | v0.14.0 | `0x7870C5B8BC9572A8001C3f96f7ff59961B23500D` |
| **LSP7 Mintable (Init)** | v0.14.0 | `0x28B7CcdaD1E15cCbDf380c439Cc1F2EBe7f5B2d8` |
| **LSP8 Mintable (Init)** | v0.14.0 | `0xd787a2f6B14d4dcC2fb897f40b87f2Ff63a07997` |

### 📑 Legacy Implementation Contracts (v0.12.1)

Older UPs deployed before v0.14.0 use these. Still functional on-chain.

| Contract | Version | Address |
|----------|---------|---------|
| Universal Profile Impl | v0.12.1 | `0x52c90985AF970D4E0DC26Cb5D052505278aF32A9` |
| LSP6 Key Manager Impl  | v0.12.1 | `0xa75684d7D048704a2DB851D05Ba0c3cbe226264C` |
| LSP1 URD UP            | v0.12.1 | `0xA5467dfe7019bF2C7C5F7A707711B9d4cAD118c8` |

### 🌐 Social / Other Contracts

| Contract | Address | Notes |
|----------|---------|-------|
| **LSP26 Follower System** | `0xf01103E5a9909Fc0DBe8166dA7085e0285daDDcA` | Follow/unfollow on-chain |

### Key Constants

```typescript
// From @lukso/lsp-smart-contracts
const LSP23_FACTORY_ADDRESS        = '0x2300000A84D25dF63081feAa37ba6b62C4c89a30';
const LSP23_POST_DEPLOYMENT_MODULE = '0x000000000066093407b6704B89793beFfD0D8F00';
const UP_IMPLEMENTATION_ADDRESS    = '0x3024D38EA2434BA6635003Dc1BDC0daB5882ED4F';
const KM_IMPLEMENTATION_ADDRESS    = '0x2Fe3AeD98684E7351aD2D408A43cE09a738BF8a4';
const UNIVERSAL_RECEIVER_DELEGATE  = '0x7870C5B8BC9572A8001C3f96f7ff59961B23500D';
const LSP16_UNIVERSAL_FACTORY      = '0x1600016e23e25D20CA8759338BfB8A8d11563C4e';
const LSP26_FOLLOWER_SYSTEM        = '0xf01103E5a9909Fc0DBe8166dA7085e0285daDDcA';
```

---

## 🔌 API Endpoints

### Envio GraphQL Indexer

Index of Universal Profiles, tokens, NFTs, events — queries or subscriptions.

| Network  | URL |
|----------|-----|
| **Mainnet** | `https://envio.lukso-mainnet.universal.tech/v1/graphql` |
| Testnet  | `https://envio.lukso-testnet.universal.tech/v1/graphql` |
| WebSocket (subscriptions) | `wss://envio.lukso-mainnet.universal.tech/v1/graphql` |
| Interactive Playground   | `https://envio.lukso-mainnet.universal.tech/` |

**Example query** (resolve username → UP address):
```bash
curl -s -X POST \
  -H "Content-Type: application/json" \
  -d '{"query": "{ Profile(where: {name: {_eq: \"schizo\"}}) { id name } }"}' \
  https://envio.lukso-mainnet.universal.tech/v1/graphql
```

### Transaction Relay Service (Gasless TX)

No API key required — uses LSP25 signatures for authorization.  
UP must be **registered** with the relayer to use free quota (20M gas/month).

| | Mainnet | Testnet |
|-|---------|---------|
| **Base URL** | `https://relayer.mainnet.lukso.network` | `https://relayer.testnet.lukso.network` |
| Execute TX | `POST /api/execute` | `POST /api/execute` |
| Check Quota | `POST /api/quota` | `POST /api/quota` |

**Execute request body:**
```json
{
  "address": "0x<UP_ADDRESS>",
  "transaction": {
    "abi": "0x<ENCODED_PAYLOAD>",
    "signature": "0x<LSP25_EIP191_V0_SIG>",
    "nonce": 0,
    "validityTimestamps": "0x0"
  }
}
```

> ⚠️ Sign with `SigningKey.sign(hash)` — **NOT** `wallet.signMessage()`. This is EIP-191 v0 (0x00), not the Ethereum Signed Message format.

### Relayer User API (Deploy / Register UPs)

Requires an API key (`Authorization: Bearer <key>`). **Private beta** — apply at https://forms.gle/rhWA25m3jjuPNPva9

| | Mainnet | Testnet |
|-|---------|---------|
| **Base URL** | `https://relayer-api.mainnet.lukso.network` | `https://relayer-api.testnet.lukso.network` |
| Deploy UP | `POST /api/universal-profile` | `POST /api/universal-profile` |
| Register UP | `POST /api/universal-profile/register` | `POST /api/universal-profile/register` |
| Swagger Docs | `https://relayer-api.mainnet.lukso.network/docs#/` | `https://relayer-api.testnet.lukso.network/docs#/` |

### Block Explorers

| Explorer | URL | API |
|----------|-----|-----|
| Execution (Blockscout) | `https://explorer.lukso.network` | `https://explorer.execution.mainnet.lukso.network/api` |
| Blockscout v2 API | — | `https://explorer.execution.mainnet.lukso.network/api/v2/` |
| Consensus (Beaconcha.in-style) | `https://explorer.consensus.mainnet.lukso.network` | `https://explorer.consensus.mainnet.lukso.network/api/v1/` |
| Execution Stats | `https://stats.execution.mainnet.lukso.network` | — |
| Client Diversity | `https://clientdiversity.lukso.network` | — |
| Checkpoints | `https://checkpoints.mainnet.lukso.network` | — |

### IPFS Gateway

> ⚠️ For **development only** — no SLA, rate limits may apply. Use Pinata/Infura for production.

```
https://api.universalprofile.cloud/ipfs/<CID>
```

**Example:**
```bash
curl "https://api.universalprofile.cloud/ipfs/QmPRoJsaYcNqQiUrQxE7ajTRaXwHyAU29tHqYNctBmK64w"
```

---

## 📦 NPM Packages

### Official LUKSO Packages

| Package | Version | Description |
|---------|---------|-------------|
| `@lukso/lsp-smart-contracts` | **v0.16.7** | All LSP Solidity contracts + ABIs + constants |
| `@erc725/erc725.js` | **v0.28.2** | Encode/decode ERC725Y data keys and values |
| `@lukso/lsp-utils` | **v0.2.0** | TypeScript utility functions for LSPs |
| `@lukso/eip191-signer.js` | **v0.2.5** | Sign EIP-191 data (LSP6 relay calls) |
| `@lukso/up-provider` | **v0.3.7** | EIP-1193 provider for mini-apps (UP Browser Extension) |

### What's in `@lukso/lsp-smart-contracts`

The main package exports:
- **ABIs** (artifacts JSON) for all LSP contracts
- **Interface IDs** (ERC165): `INTERFACE_IDS.LSP0ERC725Account`, `.LSP6KeyManager`, `.LSP7DigitalAsset`, `.LSP8IdentifiableDigitalAsset`, `.LSP26FollowerSystem`, etc.
- **ERC725Y Data Keys**: `ERC725YDataKeys.LSP3`, `.LSP4`, `.LSP5`, `.LSP6`, etc.
- **Permission constants**: `ALL_PERMISSIONS`, `PERMISSIONS.CALL`, `.SETDATA`, etc.
- **Type IDs** (for URD): `LSP1_TYPE_IDS`
- **Other constants**: `LSP8_TOKEN_ID_FORMAT`, `LSP4_TOKEN_TYPES`, `OPERATION_TYPES`

```typescript
import {
  INTERFACE_IDS,
  ERC725YDataKeys,
  ALL_PERMISSIONS,
  PERMISSIONS,
  LSP8_TOKEN_ID_FORMAT,
  LSP4_TOKEN_TYPES,
  LSP1_TYPE_IDS,
} from '@lukso/lsp-smart-contracts';
```

Individual packages (sub-packages of lsp-smart-contracts monorepo):
- `@lukso/lsp0-contracts` — ERC725Account (Universal Profile)
- `@lukso/lsp1-contracts` — Universal Receiver
- `@lukso/lsp1delegate-contracts` — Universal Receiver Delegate
- `@lukso/lsp2-contracts` — ERC725Y JSON Schema
- `@lukso/lsp3-contracts` — Profile Metadata
- `@lukso/lsp4-contracts` — Digital Asset Metadata
- `@lukso/lsp5-contracts` — Received Assets
- `@lukso/lsp6-contracts` — Key Manager
- `@lukso/lsp7-contracts` — Digital Asset (Fungible)
- `@lukso/lsp8-contracts` — Identifiable Digital Asset (NFT)
- `@lukso/lsp9-contracts` — Vault
- `@lukso/lsp10-contracts` — Received Vaults
- `@lukso/lsp11-contracts` — Basic Social Recovery
- `@lukso/lsp12-contracts` — Issued Assets
- `@lukso/lsp14-contracts` — Ownable2Step
- `@lukso/lsp16-contracts` — Universal Factory
- `@lukso/lsp17contractextension-contracts` — Contract Extension
- `@lukso/lsp20-contracts` — Call Verification
- `@lukso/lsp23-contracts` — Linked Contracts Factory
- `@lukso/lsp25-contracts` — Execute Relay Call
- `@lukso/lsp26-contracts` — Follower System

---

## 🐙 GitHub Repositories

Organization: **https://github.com/lukso-network**

### 🔑 Core / Must-Know Repos

| Repo | Stars | Description |
|------|-------|-------------|
| [lsp-smart-contracts](https://github.com/lukso-network/lsp-smart-contracts) | ⭐82 | Reference Solidity implementation of all LSP standards (monorepo) |
| [LIPs](https://github.com/lukso-network/LIPs) | ⭐98 | LUKSO Improvement Proposals — specifications for all LSP standards |
| [docs](https://github.com/lukso-network/docs) | ⭐30 | LUKSO technical documentation (docs.lukso.tech source) |
| [network-configs](https://github.com/lukso-network/network-configs) | ⭐14 | Mainnet/testnet network config files |
| [lukso-playground](https://github.com/lukso-network/lukso-playground) | ⭐24 | Code snippets for UP/LSP interactions (Hardhat + ethers.js) |
| [tools-lukso-cli](https://github.com/lukso-network/tools-lukso-cli) | ⭐19 | CLI to download/run LUKSO node clients |

### 🛠️ Tools / Libraries

| Repo | Stars | Description |
|------|-------|-------------|
| [tools-erc725-inspect](https://github.com/lukso-network/tools-erc725-inspect) | ⭐10 | Website to inspect ERC725Y key-value stores (erc725-inspect.lukso.tech) |
| [tools-lsp-factory](https://github.com/lukso-network/tools-lsp-factory) | ⭐16 | **Legacy** easy deployment tool for UPs and Digital Assets |
| [lsp-utils](https://github.com/lukso-network/lsp-utils) | ⭐0 | TypeScript utility functions for LSPs |
| [tools-eip191-signer](https://github.com/lukso-network/tools-eip191-signer) | ⭐3 | EIP-191 signer for relay calls |
| [tools-up-provider](https://github.com/lukso-network/tools-up-provider) | ⭐2 | EIP-1193 provider for UP mini-apps |
| [tools-data-providers](https://github.com/lukso-network/tools-data-providers) | ⭐1 | Upload/download from IPFS, Arweave, etc. |
| [tools-dapp-boilerplate](https://github.com/lukso-network/tools-dapp-boilerplate) | ⭐11 | LUKSO dApp template (Next.js) |
| [tools-mock-relayer](https://github.com/lukso-network/tools-mock-relayer) | ⭐2 | Mock relayer for LSP15 testing |
| [awesome-lukso](https://github.com/lukso-network/awesome-lukso) | ⭐10 | Community resource list |

### 🖥️ Front-End / dApps

| Repo | Stars | Description |
|------|-------|-------------|
| [universalprofile.cloud](https://github.com/lukso-network/universalprofile.cloud) | ⭐8 | Universal Profile website (UP Browser, token/NFT viewer) |
| [universalprofile-test-dapp](https://github.com/lukso-network/universalprofile-test-dapp) | ⭐18 | Testing dApp for ERC725 and Universal Profiles |
| [example-dapp-lsps](https://github.com/lukso-network/example-dapp-lsps) | ⭐7 | Example dApp with LSP7/LSP8 tokens and NFTs |
| [example-dapps](https://github.com/lukso-network/example-dapps) | ⭐3 | Web3.js example dApps |
| [miniapp-nextjs-template](https://github.com/lukso-network/miniapp-nextjs-template) | ⭐7 | Next.js template for Grid mini-apps |

### 🌐 Services

| Repo | Stars | Description |
|------|-------|-------------|
| [service-ipfs-proxy](https://github.com/lukso-network/service-ipfs-proxy) | ⭐1 | IPFS proxy API |
| [web3-onboard-config](https://github.com/lukso-network/web3-onboard-config) | ⭐1 | UP integration for Web3-Onboard |
| [lsp-bridge-HypLSP7](https://github.com/lukso-network/lsp-bridge-HypLSP7) | ⭐1 | Hyperlane bridge for LSP7 tokens |

### 📚 Standards Reference Repos

| Repo | Stars | Description |
|------|-------|-------------|
| [lsp17-extensions](https://github.com/lukso-network/lsp17-extensions) | ⭐0 | LSP17 extension contracts |
| [universalprofile-subgraph](https://github.com/lukso-network/universalprofile-subgraph) | ⭐2 | TheGraph subgraph for Universal Profiles |

---

## 📐 Interface IDs (ERC165)

Key IDs to check via `supportsInterface(interfaceId)`:

| Standard | Interface ID |
|----------|-------------|
| ERC165 | `0x01ffc9a7` |
| ERC1271 | `0x1626ba7e` |
| ERC725X | `0x7545acac` |
| ERC725Y | `0x629aa694` |
| LSP0 ERC725Account (UP) | `0x24871b3d` |
| LSP1 Universal Receiver | `0x6bb56a14` |
| LSP1 Universal Receiver Delegate | `0xa3427fd8` |
| LSP6 Key Manager | `0x23f34c62` |
| LSP7 Digital Asset | `0xc52d6008` |
| LSP8 Identifiable Digital Asset | `0x3a271706` |
| LSP9 Vault | `0x28af17e6` |
| LSP11 Social Recovery | `0x049a28f1` |
| LSP14 Ownable2Step | `0x94be5999` |
| LSP17 Extendable | `0xa918fa6b` |
| LSP17 Extension | `0xcee78b40` |
| LSP20 Call Verification | `0x1a0eb6a5` |
| LSP20 Call Verifier | `0x480c0ec2` |
| LSP25 Execute Relay Call | `0x5ac79908` |
| LSP26 Follower System | `0x2f554be6` |

---

## 🔑 Key ERC725Y Data Keys

Important data keys stored in Universal Profiles:

| Key Name | Purpose |
|----------|---------|
| `LSP3Profile` | Profile metadata (name, description, avatar) |
| `LSP1UniversalReceiverDelegate` | Default URD contract address |
| `LSP5ReceivedAssets[]` | Array of received tokens |
| `LSP10ReceivedVaults[]` | Array of received vaults |
| `LSP12IssuedAssets[]` | Array of issued assets |
| `AddressPermissions[]` | Array of controller addresses |
| `AddressPermissions:Permissions:<addr>` | Permission bitmap for a controller |
| `AddressPermissions:AllowedCalls:<addr>` | Allowed calls whitelist |
| `AddressPermissions:AllowedERC725YDataKeys:<addr>` | Allowed data keys |

---

## 🔗 Useful Links

| Resource | URL |
|----------|-----|
| Docs | https://docs.lukso.tech |
| ERC725 Inspect Tool | https://erc725-inspect.lukso.tech |
| Universal Profile | https://universalprofile.cloud |
| Execution Explorer | https://explorer.lukso.network |
| Consensus Explorer | https://explorer.consensus.mainnet.lukso.network |
| Validator Launchpad | https://deposit.mainnet.lukso.network |
| Testnet Faucet | https://faucet.testnet.lukso.network |
| Grid (mini-apps) | https://universal.page |
| Universal Swaps DEX | https://universalswaps.io |
| Relayer User API Docs | https://relayer-api.mainnet.lukso.network/docs#/ |
| Envio Playground | https://envio.lukso-mainnet.universal.tech/ |
| GitHub Org | https://github.com/lukso-network |

---

## 📜 LSP Standards Quick Reference

| LSP | Name | Key Purpose |
|-----|------|-------------|
| LSP0 | ERC725Account (Universal Profile) | Smart contract account |
| LSP1 | Universal Receiver | Hook for incoming assets/transfers |
| LSP2 | ERC725Y JSON Schema | Key-value store schema |
| LSP3 | Profile Metadata | Name, avatar, bio |
| LSP4 | Digital Asset Metadata | Token name, symbol, metadata |
| LSP5 | Received Assets | Track received tokens in UP |
| LSP6 | Key Manager | Permission/access control |
| LSP7 | Digital Asset | Fungible token (like ERC20) |
| LSP8 | Identifiable Digital Asset | NFT (like ERC721) |
| LSP9 | Vault | Sub-wallet / vault contract |
| LSP10 | Received Vaults | Track received vaults in UP |
| LSP11 | Basic Social Recovery | Social key recovery |
| LSP12 | Issued Assets | Track issued assets by creator |
| LSP14 | Ownable2Step | Secure 2-step ownership transfer |
| LSP15 | Transaction Relayer API | Gasless tx API spec |
| LSP16 | Universal Factory | CREATE2 cross-chain factory |
| LSP17 | Contract Extension | Extend contracts w/o upgrade |
| LSP20 | Call Verification | Verify calls via LSP6 |
| LSP23 | Linked Contracts Factory | Deploy UP+KM together |
| LSP25 | Execute Relay Call | Nonce management for relays |
| LSP26 | Follower System | On-chain social graph |

### references/dev-patterns.md

# LUKSO Developer Patterns — Practical Reference

> Last updated: 2026-02-18  
> Sources: docs.lukso.tech, LIPs GitHub, erc725.js docs  
> Code-heavy, copy-paste ready reference for LUKSO development

---

## Table of Contents

1. [Network Info & RPC Endpoints](#1-network-info--rpc-endpoints)
2. [Universal Profile Creation (LSP0 + LSP6)](#2-universal-profile-creation-lsp0--lsp6)
3. [Key Manager Permissions (LSP6)](#3-key-manager-permissions-lsp6)
4. [Token Operations — LSP7 (Fungible)](#4-token-operations--lsp7-fungible)
5. [Token Operations — LSP8 (NFT)](#5-token-operations--lsp8-nft)
6. [Gasless Transactions (LSP25)](#6-gasless-transactions-lsp25)
7. [Profile Metadata (LSP3)](#7-profile-metadata-lsp3)
8. [Universal Receiver (LSP1)](#8-universal-receiver-lsp1)
9. [The Grid (LSP28)](#9-the-grid-lsp28)
10. [Followers (LSP26)](#10-followers-lsp26)
11. [Dev Tools](#11-dev-tools)
12. [Common Pitfalls](#12-common-pitfalls)
13. [Key Contract Addresses](#13-key-contract-addresses)

---

## 1. Network Info & RPC Endpoints

```
LUKSO Mainnet:
  Chain ID: 42
  RPC: https://rpc.mainnet.lukso.network  (or via Thirdweb: https://42.rpc.thirdweb.com)
  Explorer: https://explorer.lukso.network
  Relayer: https://relayer.mainnet.lukso.network

LUKSO Testnet:
  Chain ID: 4201
  RPC: https://rpc.testnet.lukso.network
  Explorer: https://explorer.testnet.lukso.network
  Faucet: https://faucet.testnet.lukso.network
  Relayer: https://relayer.testnet.lukso.network
```

### Hardhat config

```ts
// hardhat.config.ts
import { HardhatUserConfig } from 'hardhat/config';
import '@nomicfoundation/hardhat-toolbox';
import * as dotenv from 'dotenv';
dotenv.config();

const config: HardhatUserConfig = {
  solidity: {
    version: '0.8.17',
    settings: { optimizer: { enabled: true, runs: 1000 } },
  },
  networks: {
    luksoTestnet: {
      url: 'https://rpc.testnet.lukso.network',
      chainId: 4201,
      accounts: [process.env.PRIVATE_KEY!],
    },
    luksoMainnet: {
      url: 'https://rpc.mainnet.lukso.network',
      chainId: 42,
      accounts: [process.env.PRIVATE_KEY!],
    },
  },
  etherscan: {
    apiKey: { luksoTestnet: 'no-api-key-needed' },
    customChains: [
      {
        network: 'luksoTestnet',
        chainId: 4201,
        urls: {
          apiURL: 'https://api.explorer.testnet.lukso.network/api',
          browserURL: 'https://explorer.testnet.lukso.network',
        },
      },
    ],
  },
};
export default config;
```

---

## 2. Universal Profile Creation (LSP0 + LSP6)

A Universal Profile (UP) is an **LSP0ERC725Account** controlled by an **LSP6KeyManager**.  
The standard way to deploy is via the **LSP23 Linked Contracts Factory** — deploys both via proxy (EIP-1167) in one transaction.

### Contract Addresses (Mainnet = Testnet same)

```
LSP23 Factory:              0x2300000A84D25dF63081feAa37ba6b62C4c89a30
LSP23 PostDeployment:       0x000000000066093407b6704B89793beFfD0D8F00
UP Implementation:          0x3024D38EA2434BA6635003Dc1BDC0daB5882ED4F
LSP6 KM Implementation:     0x2Fe3AeD98684E7351aD2D408A43cE09a738BF8a4
Default URD (Mainnet):      0x7870C5B8BC9572A8001C3f96f7ff59961B23500D
```

### Full Deploy Script (ethers.js v6)

```ts
import { AbiCoder, Contract, ethers } from 'ethers';
import { ERC725 } from '@erc725/erc725.js';
import LSP23FactoryArtifact from '@lukso/lsp-smart-contracts/artifacts/LSP23LinkedContractsFactory.json';
import UniversalProfileInitArtifact from '@lukso/lsp-smart-contracts/artifacts/UniversalProfileInit.json';
import LSP1URDSchemas from '@erc725/erc725.js/schemas/LSP1UniversalReceiverDelegate.json';
import LSP3Schemas from '@erc725/erc725.js/schemas/LSP3ProfileMetadata.json';
import LSP6Schemas from '@erc725/erc725.js/schemas/LSP6KeyManager.json';

const LSP23_FACTORY         = '0x2300000A84D25dF63081feAa37ba6b62C4c89a30';
const LSP23_POST_DEPLOY     = '0x000000000066093407b6704B89793beFfD0D8F00';
const UP_IMPL               = '0x3024D38EA2434BA6635003Dc1BDC0daB5882ED4F';
const KM_IMPL               = '0x2Fe3AeD98684E7351aD2D408A43cE09a738BF8a4';
const DEFAULT_URD            = '0x7870C5B8BC9572A8001C3f96f7ff59961B23500D';
const MAIN_CONTROLLER       = '0xYOUR_EOA_ADDRESS';

// Random unique salt — MUST be different per deploy
const SALT = ethers.hexlify(ethers.randomBytes(32));

async function deployUP() {
  const provider = new ethers.JsonRpcProvider('https://rpc.testnet.lukso.network');
  const signer = new ethers.Wallet(process.env.PRIVATE_KEY!, provider);

  const lsp23Factory = new Contract(LSP23_FACTORY, LSP23FactoryArtifact.abi, signer);
  const upImpl = new Contract(UP_IMPL, UniversalProfileInitArtifact.abi, signer);

  // 1. Encode permissions using erc725.js
  const erc725 = new ERC725([...LSP6Schemas, ...LSP3Schemas, ...LSP1URDSchemas]);

  const lsp3DataValue = {
    verification: { method: 'keccak256(utf8)', data: '0x...' }, // hash of your JSON
    url: 'ipfs://Qm...',
  };

  const encoded = erc725.encodeData([
    { keyName: 'LSP3Profile', value: lsp3DataValue },
    { keyName: 'LSP1UniversalReceiverDelegate', value: DEFAULT_URD },
    {
      keyName: 'AddressPermissions:Permissions:<address>',
      dynamicKeyParts: [DEFAULT_URD],
      value: erc725.encodePermissions({ REENTRANCY: true, SUPER_SETDATA: true }),
    },
    {
      keyName: 'AddressPermissions:Permissions:<address>',
      dynamicKeyParts: [MAIN_CONTROLLER],
      value: erc725.encodePermissions({
        CHANGEOWNER: true, ADDCONTROLLER: true, EDITPERMISSIONS: true,
        ADDEXTENSIONS: true, CHANGEEXTENSIONS: true,
        ADDUNIVERSALRECEIVERDELEGATE: true, CHANGEUNIVERSALRECEIVERDELEGATE: true,
        SUPER_TRANSFERVALUE: true, TRANSFERVALUE: true,
        SUPER_CALL: true, CALL: true,
        SUPER_STATICCALL: true, STATICCALL: true,
        DEPLOY: true, SUPER_SETDATA: true, SETDATA: true,
        ENCRYPT: true, DECRYPT: true, SIGN: true, EXECUTE_RELAY_CALL: true,
      }),
    },
    { keyName: 'AddressPermissions[]', value: [DEFAULT_URD, MAIN_CONTROLLER] },
  ]);

  // 2. ABI encode initialization bytes
  const abiCoder = new AbiCoder();
  const initCalldata = abiCoder.encode(
    ['bytes32[]', 'bytes[]'],
    [encoded.keys, encoded.values]
  );

  // 3. Build structs
  const upInitStruct = {
    salt: SALT,
    fundingAmount: 0,
    implementationContract: UP_IMPL,
    initializationCalldata: upImpl.interface.encodeFunctionData('initialize', [LSP23_POST_DEPLOY]),
  };

  const kmInitStruct = {
    fundingAmount: 0,
    implementationContract: KM_IMPL,
    addPrimaryContractAddress: true,   // appends UP address to init calldata
    initializationCalldata: '0xc4d66de8', // initialize() selector
    extraInitializationParams: '0x',
  };

  // 4. Deploy
  const tx = await lsp23Factory.deployERC1167Proxies(
    upInitStruct,
    kmInitStruct,
    LSP23_POST_DEPLOY,
    initCalldata
  );
  const receipt = await tx.wait();

  // Parse addresses from events
  const event = receipt.logs.find((log: any) =>
    log.topics[0] === ethers.id('DeployedERC1167Proxies(address,address,bytes32)')
  );
  console.log('UP deployed at:', /* parse from event */);
}
```

### Quick Deploy (EOA without factory, for testing)

```ts
import { ethers } from 'ethers';
import UniversalProfile from '@lukso/lsp-smart-contracts/artifacts/UniversalProfile.json';
import LSP6KeyManager from '@lukso/lsp-smart-contracts/artifacts/LSP6KeyManager.json';

async function quickDeploy() {
  const provider = new ethers.JsonRpcProvider('https://rpc.testnet.lukso.network');
  const deployer = new ethers.Wallet(process.env.PRIVATE_KEY!, provider);

  // Deploy UP (owner = deployer initially)
  const UPFactory = new ethers.ContractFactory(UniversalProfile.abi, UniversalProfile.bytecode, deployer);
  const up = await UPFactory.deploy(deployer.address);
  await up.waitForDeployment();
  const upAddress = await up.getAddress();

  // Deploy Key Manager pointing to UP
  const KMFactory = new ethers.ContractFactory(LSP6KeyManager.abi, LSP6KeyManager.bytecode, deployer);
  const km = await KMFactory.deploy(upAddress);
  await km.waitForDeployment();
  const kmAddress = await km.getAddress();

  // Transfer UP ownership to Key Manager
  // First: initiate transfer
  await up.transferOwnership(kmAddress);
  // Then: accept from within KM context (claimOwnership)
  const payload = up.interface.encodeFunctionData('claimOwnership', []);
  await km.execute(payload);

  console.log('UP:', upAddress);
  console.log('KM:', kmAddress);
}
```

---

## 3. Key Manager Permissions (LSP6)

Permissions are stored in the **UP's ERC725Y storage**, not in the KM itself (making KM upgradeable without permission reset).

### Permission Bit Values

| Permission | Hex Value | Description |
|---|---|---|
| `CHANGEOWNER` | `0x...01` | Change UP ownership |
| `ADDCONTROLLER` | `0x...02` | Grant permissions to new addresses |
| `EDITPERMISSIONS` | `0x...04` | Modify existing permissions |
| `ADDEXTENSIONS` | `0x...08` | Add LSP17 extension contracts |
| `CHANGEEXTENSIONS` | `0x...10` | Edit extension addresses |
| `ADDUNIVERSALRECEIVERDELEGATE` | `0x...20` | Add new URD contracts |
| `CHANGEUNIVERSALRECEIVERDELEGATE` | `0x...40` | Edit URD addresses |
| `REENTRANCY` | `0x...80` | Allow reentrant calls |
| `SUPER_TRANSFERVALUE` | `0x...100` | Transfer LYX to ANY address |
| `TRANSFERVALUE` | `0x...200` | Transfer LYX (with AllowedCalls restriction) |
| `SUPER_CALL` | `0x...400` | Call ANY contract |
| `CALL` | `0x...800` | Call contracts (with AllowedCalls restriction) |
| `SUPER_STATICCALL` | `0x...1000` | Static call ANY |
| `STATICCALL` | `0x...2000` | Static call (restricted) |
| `DELEGATECALL` | `0x...8000` | ⚠️ DISALLOWED even if set |
| `DEPLOY` | `0x...10000` | Deploy contracts via UP |
| `SUPER_SETDATA` | `0x...20000` | Set ANY data key |
| `SETDATA` | `0x...40000` | Set data (with AllowedERC725YDataKeys restriction) |
| `ENCRYPT` | `0x...80000` | Encrypt messages |
| `DECRYPT` | `0x...100000` | Decrypt messages |
| `SIGN` | `0x...200000` | Sign messages (Web2 login) |
| `EXECUTE_RELAY_CALL` | `0x...400000` | Sign relay calls via LSP25 |

### Grant Permissions (erc725.js)

```ts
import { ERC725 } from '@erc725/erc725.js';
import LSP6Schemas from '@erc725/erc725.js/schemas/LSP6KeyManager.json';

const erc725 = new ERC725(LSP6Schemas, upAddress, provider);

// Encode permissions for a new controller
const permissionsEncoded = erc725.encodePermissions({
  CALL: true,
  SETDATA: true,
  SIGN: true,
  EXECUTE_RELAY_CALL: true,
});

// Encode the full setData payload
const encoded = erc725.encodeData([
  {
    keyName: 'AddressPermissions:Permissions:<address>',
    dynamicKeyParts: [newControllerAddress],
    value: permissionsEncoded,
  },
  {
    keyName: 'AddressPermissions[]',
    value: [existingController, newControllerAddress], // must include ALL controllers
  },
]);

// Execute via KM
const up = new ethers.Contract(upAddress, UP_ABI, signer);
await up.setDataBatch(encoded.keys, encoded.values);
```

### Revoke Permissions

```ts
// To remove: set permissions to 0x0000...0000
const encoded = erc725.encodeData([
  {
    keyName: 'AddressPermissions:Permissions:<address>',
    dynamicKeyParts: [controllerToRemove],
    value: erc725.encodePermissions({}), // all false = zero bytes
  },
  // Update AddressPermissions[] array to remove the controller
  {
    keyName: 'AddressPermissions[]',
    value: [remainingController1, remainingController2],
  },
]);
```

### Read Permissions

```ts
const erc725 = new ERC725(LSP6Schemas, upAddress, rpcUrl);

// Read raw
const permsData = await erc725.getData({
  keyName: 'AddressPermissions:Permissions:<address>',
  dynamicKeyParts: [controllerAddress],
});

// Decode to object
const decoded = erc725.decodePermissions(permsData.value as string);
console.log(decoded); // { CALL: true, SETDATA: false, ... }

// Read all controllers
const controllersArray = await erc725.getData('AddressPermissions[]');
```

### Common Permission Sets

```ts
// Minimal read-only bot (sign login only)
const readOnlyBot = { SIGN: true };

// dApp interaction (call contracts + set some data + gasless)
const dAppController = {
  CALL: true,
  SETDATA: true,
  EXECUTE_RELAY_CALL: true,
  SIGN: true,
};

// Token manager (send tokens + gasless)
const tokenManager = {
  SUPER_CALL: true,
  EXECUTE_RELAY_CALL: true,
};

// Universal Receiver Delegate (default for URD)
const urdPermissions = {
  REENTRANCY: true,
  SUPER_SETDATA: true,
};

// Full admin (main controller EOA)
const fullAdmin = {
  CHANGEOWNER: true, ADDCONTROLLER: true, EDITPERMISSIONS: true,
  ADDEXTENSIONS: true, CHANGEEXTENSIONS: true,
  ADDUNIVERSALRECEIVERDELEGATE: true, CHANGEUNIVERSALRECEIVERDELEGATE: true,
  SUPER_TRANSFERVALUE: true, TRANSFERVALUE: true,
  SUPER_CALL: true, CALL: true, SUPER_STATICCALL: true, STATICCALL: true,
  DEPLOY: true, SUPER_SETDATA: true, SETDATA: true,
  ENCRYPT: true, DECRYPT: true, SIGN: true, EXECUTE_RELAY_CALL: true,
};
```

### AllowedCalls (Restricting CALL/TRANSFERVALUE)

```ts
// Restrict a controller to only call a specific contract
const encoded = erc725.encodeData([
  {
    keyName: 'AddressPermissions:AllowedCalls:<address>',
    dynamicKeyParts: [controllerAddress],
    value: [
      {
        action: '0x000000003',   // CALL operation type
        address: '0xTARGET_CONTRACT',
        standard: '0xffffffff',  // any interface
        function: '0xffffffff',  // any function
      },
    ],
  },
]);
```

---

## 4. Token Operations — LSP7 (Fungible)

LSP7 = LUKSO's ERC20 equivalent. Key differences: `force` param, `universalReceiver` hooks, richer metadata.

### Deploy a Custom LSP7 Token (Hardhat/Solidity)

```solidity
// SPDX-License-Identifier: Apache-2.0
pragma solidity ^0.8.9;

import "@lukso/lsp-smart-contracts/contracts/LSP7DigitalAsset/presets/LSP7Mintable.sol";
import "@lukso/lsp-smart-contracts/contracts/LSP7DigitalAsset/extensions/LSP7Burnable.sol";

contract MyToken is LSP7Mintable, LSP7Burnable {
    constructor(
        string memory name,
        string memory symbol,
        address owner,
        uint256 tokenType,   // 0 = TOKEN, 1 = NFT, 2 = COLLECTION
        bool isNonDivisible  // true = whole units only (like NFTs)
    )
    LSP7Mintable(name, symbol, owner, tokenType, isNonDivisible)
    {
        // Pre-mint to deployer
        _mint(
            msg.sender,
            20_000 * 10 ** decimals(),
            true,   // force: true (EOA minting = needs force)
            ""
        );
    }
}
```

### Deploy Script (ethers.js)

```ts
import { ethers } from 'hardhat';

async function deploy() {
  const [deployer] = await ethers.getSigners();

  const Token = await ethers.getContractFactory('MyToken');
  const token = await Token.deploy(
    'My Token',     // name
    'MYT',          // symbol
    deployer.address, // owner
    0,              // token type (TOKEN)
    false,          // divisible (has decimals)
  );
  await token.waitForDeployment();
  console.log('Token:', await token.getAddress());
}
```

### Mint

```ts
const token = new ethers.Contract(tokenAddress, LSP7_ABI, signer);

await token.mint(
  recipientAddress,           // to
  ethers.parseEther('100'),   // amount (in wei if 18 decimals)
  false,                      // force: false = recipient must implement LSP1
  '0x'                        // data
);
```

### Transfer

```ts
await token.transfer(
  senderAddress,      // from (must be caller or operator)
  recipientAddress,   // to
  ethers.parseEther('10'), // amount
  false,              // force: false = safe (LSP1 required on recipient)
  '0x'                // data (passed to universalReceiver hooks)
);
```

### The `force` Parameter — Critical Concept

```
force = false (SAFE, recommended for production):
  - Recipient must be a smart contract implementing LSP1 universalReceiver()
  - Prevents accidental sends to EOAs or dumb contracts
  - Follows LUKSO's "smart contract first" design philosophy
  - Will REVERT if recipient is an EOA or non-LSP1 contract

force = true (UNSAFE, use for testing/compatibility):
  - Transfer goes through regardless
  - EOAs and any contracts can receive
  - Use when: interacting with non-LUKSO contracts, bridging, testing
  - Use when: recipient is an EOA controller (not a UP)
```

### Operator Pattern (approve equivalent)

```ts
// Approve an operator to spend tokens
await token.authorizeOperator(
  operatorAddress,
  ethers.parseEther('500'),  // amount they can spend
  '0x'                       // optional data
);

// Check allowance
const allowance = await token.allowance(ownerAddress, operatorAddress);

// Revoke
await token.revokeOperator(operatorAddress, false, '0x');
```

### Token Type Constants (LSP4)

```ts
import {
  LSP4_TOKEN_TYPES,
} from '@lukso/lsp-smart-contracts';

// 0 = TOKEN (fungible)
// 1 = NFT (non-fungible, used in LSP7 for non-divisible)
// 2 = COLLECTION (LSP8 collections)
```

---

## 5. Token Operations — LSP8 (NFT)

LSP8 = LUKSO's ERC721/1155 equivalent. TokenIds are `bytes32` with configurable format types.

### TokenId Format Types

| Value | Format | Use Case |
|---|---|---|
| `0` | `uint256` / Number | Standard sequential NFTs |
| `1` | `string` | Named NFTs (≤32 chars) |
| `2` | `address` | NFTs as smart contracts (richest) |
| `3` | `bytes32` | Arbitrary byte identifiers |
| `4` | `bytes32` hash | Hash digests of longer strings |

### Deploy LSP8 Collection (Solidity)

```solidity
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.4;

import {LSP8Mintable} from "@lukso/lsp-smart-contracts/contracts/LSP8IdentifiableDigitalAsset/presets/LSP8Mintable.sol";
import {_LSP8_TOKENID_FORMAT_NUMBER} from "@lukso/lsp-smart-contracts/contracts/LSP8IdentifiableDigitalAsset/LSP8Constants.sol";
import {_LSP4_TOKEN_TYPE_COLLECTION} from "@lukso/lsp-smart-contracts/contracts/LSP4DigitalAssetMetadata/LSP4Constants.sol";

contract MyNFTCollection is LSP8Mintable {
    uint256 private _tokenCounter = 0;

    constructor(address owner)
    LSP8Mintable(
        "My NFT Collection",    // name
        "MNFT",                 // symbol
        owner,                  // owner
        _LSP4_TOKEN_TYPE_COLLECTION,    // token type
        _LSP8_TOKENID_FORMAT_NUMBER     // tokenId format = number
    ) {}

    function mint(address to) external onlyOwner {
        _tokenCounter++;
        bytes32 tokenId = bytes32(_tokenCounter); // number → bytes32
        _mint(
            to,
            tokenId,
            false,  // force: false = recipient must implement LSP1
            ""
        );
    }
}
```

### Mint & Transfer (JS)

```ts
const nft = new ethers.Contract(nftAddress, LSP8_ABI, signer);

// Mint (only owner)
const tokenId = ethers.zeroPadValue(ethers.toBeHex(1), 32); // tokenId = 1 as bytes32
await nft.mint(
  recipientAddress,
  tokenId,
  false,   // force
  '0x'     // data
);

// Transfer
await nft.transfer(
  fromAddress,
  toAddress,
  tokenId,
  false,   // force
  '0x'     // data
);

// Check owner
const owner = await nft.tokenOwnerOf(tokenId);

// List all tokenIds of an address
const tokenIds = await nft.tokenIdsOf(holderAddress);
```

### Per-TokenId Metadata

```ts
// Set metadata for a specific tokenId (on-chain)
const dataKey = ethers.keccak256(ethers.toUtf8Bytes('LSP4Metadata'));
await nft.setDataForTokenId(
  tokenId,
  dataKey,
  encodedVerifiableURI  // VerifiableURI pointing to JSON
);

// Read tokenId metadata
const data = await nft.getDataForTokenId(tokenId, dataKey);
```

### LSP8 Operator (approve equivalent)

```ts
// Authorize operator for a specific tokenId
await nft.authorizeOperator(
  operatorAddress,
  tokenId,
  '0x'
);

// Authorize operator for ALL tokens (like setApprovalForAll)
// LSP8 doesn't have native setApprovalForAll — use per-tokenId operators
// OR override in custom contract

// Check if operator authorized
const isOperator = await nft.isOperatorFor(operatorAddress, tokenId);
```

---

## 6. Gasless Transactions (LSP25)

LSP25 allows signing transactions off-chain; a relayer submits them and pays gas.  
LUKSO provides a free relay service with **20 million gas/month per registered UP**.

### How It Works

```
1. Controller encodes the payload (what UP should do)
2. Controller gets nonce from Key Manager (channel-based)
3. Controller signs LSP25 message (EIP-191 v0 — NOT standard signMessage!)
4. Controller sends to LUKSO relay API
5. Relayer calls executeRelayCall() on the Key Manager → pays gas
```

### Full Example (ethers.js v6)

```ts
import { ethers } from 'ethers';

const RPC = 'https://rpc.mainnet.lukso.network';
const CHAIN_ID = 42;           // mainnet (testnet: 4201)
const RELAYER = 'https://relayer.mainnet.lukso.network';

async function executeGasless(
  controllerPrivKey: string,
  upAddress: string,
  payload: string            // ABI-encoded function call for UP to execute
) {
  const provider = new ethers.JsonRpcProvider(RPC);
  const controller = new ethers.Wallet(controllerPrivKey, provider);
  const controllerAddress = controller.address;

  // 1. Get Key Manager address
  const up = new ethers.Contract(upAddress,
    ['function owner() view returns (address)'], provider);
  const kmAddress = await up.owner();

  // 2. Get nonce (channel 0 = sequential; use other channels for parallel)
  const km = new ethers.Contract(kmAddress,
    ['function getNonce(address,uint128) view returns (uint256)'], provider);
  const nonce = await km.getNonce(controllerAddress, 0);

  // 3. Build LSP25 encoded message
  const validityTimestamps = 0;  // 0 = no time restriction
  const msgValue = 0;            // no LYX being sent
  const encodedMessage = ethers.solidityPacked(
    ['uint256', 'uint256', 'uint256', 'uint256', 'uint256', 'bytes'],
    [
      25,                   // LSP25_VERSION
      CHAIN_ID,
      nonce,
      validityTimestamps,
      msgValue,
      payload,
    ]
  );

  // 4. Hash with EIP-191 v0 (NOT ethers signMessage!)
  const hash = ethers.keccak256(
    ethers.concat(['0x19', '0x00', kmAddress, encodedMessage])
  );

  // 5. Sign raw hash (EIP-191 v0)
  const signingKey = new ethers.SigningKey(controllerPrivKey);
  const sig = signingKey.sign(hash);
  const signature = ethers.Signature.from(sig).serialized;

  // 6. Submit to relay service
  const response = await fetch(`${RELAYER}/api/execute`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      address: upAddress,
      transaction: {
        abi: payload,
        signature,
        nonce: Number(nonce),
        validityTimestamps: '0x0',
      },
    }),
  });

  const result = await response.json();
  if (!result.transactionHash) throw new Error(JSON.stringify(result));
  return result.transactionHash;
}

// Example usage: gasless setData
const UP_ABI = ['function setData(bytes32,bytes)'];
const iface = new ethers.Interface(UP_ABI);
const payload = iface.encodeFunctionData('setData', [
  '0x5ef83ad9...', // data key
  '0x...',         // data value
]);

const txHash = await executeGasless(PRIVATE_KEY, UP_ADDRESS, payload);
```

### Validity Timestamps (Time-Limited Signatures)

```ts
// Format: packed uint128 (startTimestamp) + uint128 (endTimestamp)
// 0x0 = no restriction (both 0)

const now = Math.floor(Date.now() / 1000);
const oneHour = 3600;

// Valid for next 1 hour only
const validityTimestamps = ethers.solidityPacked(
  ['uint128', 'uint128'],
  [now, now + oneHour]
);

// Valid only after tomorrow
const tomorrow = now + 86400;
const validityTimestamps2 = ethers.solidityPacked(
  ['uint128', 'uint128'],
  [tomorrow, 0]  // 0 end = no expiry
);
```

### Nonce Channels (Parallel Execution)

```ts
// Channel 0: sequential (nonce must be exact)
// Channels 1-127: independent sequences (can submit in any order)

// Get nonce for channel 5
const nonce = await km.getNonce(controllerAddress, 5);

// Use same channel in signature
// This allows submitting multiple independent txs without waiting for confirmations
```

### Check Quota

```ts
async function checkQuota(upAddress: string, wallet: ethers.Wallet) {
  const timestamp = Math.floor(Date.now() / 1000);
  const message = `${upAddress}:${timestamp}`;
  const signature = await wallet.signMessage(message);

  const res = await fetch(`${RELAYER}/api/quota`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ address: upAddress, timestamp, signature }),
  });
  return res.json();
  // Returns: { quota: 20000000, used: 1234567, unit: 'gas', resetDate: '...' }
}
```

### Required Permission

Controller signing relay calls must have `EXECUTE_RELAY_CALL` permission:
```
0x0000000000000000000000000000000000000000000000000000000000400000
```

---

## 7. Profile Metadata (LSP3)

LSP3 defines the JSON schema for Universal Profile metadata, stored as a `VerifiableURI` in ERC725Y.

### LSP3 JSON Schema

```json
{
  "LSP3Profile": {
    "name": "My Name",
    "description": "Short bio or description",
    "links": [
      { "title": "Website", "url": "https://example.com" },
      { "title": "Twitter", "url": "https://twitter.com/handle" }
    ],
    "tags": ["blockchain", "developer"],
    "profileImage": [
      {
        "width": 640,
        "height": 640,
        "url": "ipfs://QmYour...",
        "verification": {
          "method": "keccak256(bytes)",
          "data": "0xhash_of_image_file"
        }
      }
    ],
    "backgroundImage": [
      {
        "width": 1024,
        "height": 576,
        "url": "ipfs://QmYour...",
        "verification": {
          "method": "keccak256(bytes)",
          "data": "0xhash_of_image_file"
        }
      }
    ]
  }
}
```

**Notes:**
- `profileImage` max width: 800px (for universalprofile.cloud)
- `backgroundImage` max width: 1800px
- Image sizes must be numbers, not strings
- Multiple image sizes recommended (let clients pick appropriate one)

### Upload to IPFS (Pinata)

```ts
import { IPFSHttpClientUploader } from '@lukso/data-provider-ipfs-http-client';
import { createReadStream } from 'fs';

const provider = new IPFSHttpClientUploader('https://api.pinata.cloud/pinning/pinFileToIPFS', {
  headers: { Authorization: `Bearer ${process.env.PINATA_JWT}` }
});
// Or use local IPFS node: 'http://127.0.0.1:5001/api/v0/add'

// Upload image
const imageStream = createReadStream('./avatar.png');
const { url: imageUrl, hash: imageHash } = await provider.upload(imageStream);
// url = 'ipfs://Qm...'
// hash = '0x...' (keccak256 of file bytes)

// Upload JSON
import lsp3Json from './lsp3-metadata.json';
const { url: jsonUrl, hash: jsonHash } = await provider.upload(lsp3Json);
```

### Encode & Set Profile Data

```ts
import { ERC725 } from '@erc725/erc725.js';
import LSP3Schemas from '@erc725/erc725.js/schemas/LSP3ProfileMetadata.json';

const erc725 = new ERC725(LSP3Schemas);

// Method 1: pass JSON + url, let erc725.js compute hash
const encoded = ERC725.encodeData(
  [{
    keyName: 'LSP3Profile',
    value: {
      json: lsp3JsonObject,  // the actual JSON object
      url: jsonIpfsUrl,      // 'ipfs://Qm...'
    },
  }],
  LSP3Schemas
);

// Method 2: pass hash + url manually
const encoded2 = ERC725.encodeData(
  [{
    keyName: 'LSP3Profile',
    value: {
      verification: {
        method: 'keccak256(utf8)',
        data: jsonHash,  // '0x...'
      },
      url: jsonIpfsUrl,
    },
  }],
  LSP3Schemas
);

// Set on UP
const up = new ethers.Contract(upAddress, UP_ABI, signer);
await up.setData(encoded.keys[0], encoded.values[0]);
// Or via KM for permission check
```

### Read Profile Data

```ts
const erc725 = new ERC725(
  LSP3Schemas,
  upAddress,
  'https://rpc.mainnet.lukso.network',
  { ipfsGateway: 'https://api.universalprofile.cloud/ipfs/' }
);

// Get encoded value (just the VerifiableURI bytes)
const raw = await erc725.getData('LSP3Profile');
// raw.value = '0x0000...' (VerifiableURI bytes)

// Fetch + decode + download JSON from IPFS
const profile = await erc725.fetchData('LSP3Profile');
// profile.value.LSP3Profile = { name, description, links, ... }
```

### VerifiableURI Encoding

```ts
import { encodeDataSourceWithHash } from '@erc725/erc725.js';

// Manual VerifiableURI encoding
const verifiableURI = encodeDataSourceWithHash(
  { method: 'keccak256(utf8)', data: '0xabcdef...' },
  'ipfs://QmYour...'
);
// Returns bytes like: 0x00006f357c6a0020<hash><url>

// Decode
import { decodeDataSourceWithHash } from '@erc725/erc725.js';
const decoded = decodeDataSourceWithHash(verifiableURI);
// { verification: { method, data }, source: 'ipfs://...' }
```

---

## 8. Universal Receiver (LSP1)

LSP1 is the notification system. When tokens are sent to a UP, the token contract calls `universalReceiver()` on the UP, which can react to it.

### How It Works

```
Token Transfer ──► token.transfer(from, to, ...)
                        │
                        ├─► _notifyTokenSender(from)  → calls from.universalReceiver(typeId, data)
                        │
                        └─► _notifyTokenReceiver(to)  → calls to.universalReceiver(typeId, data)
                                                              │
                                                              └─► Delegates to LSP1URD contract
                                                                  (if set in UP storage)
```

### TypeIds Reference

```
LSP7 Sender:   keccak256('LSP7Tokens_SenderNotification')
               0x429ac7a06903dbc9c13dfcb3c9d11df8194581fa047c96d7a4171fc7402958ea

LSP7 Receiver: keccak256('LSP7Tokens_RecipientNotification')
               0x20804611b3e2ea21c480dc465142210acf4a2485947541770ec1fb87dee4a55c

LSP8 Sender:   keccak256('LSP8Tokens_SenderNotification')
               0xb23eae7e6d1564b295b4c3e3be402d9a2f0776c57bdf365903496f6fa481ab00

LSP8 Receiver: keccak256('LSP8Tokens_RecipientNotification')
               0x0b084a55ebf70fd3c06fd755269dac2212c4d3f0f4d09079780bfa50c1b2984d

LSP26 Follow:  keccak256('LSP26FollowerSystem_FollowNotification')
               0x71e02f9f05bcd5816ec4f3134aa2e5a916669537ec6c77fe66ea595fabc2d51a

LSP26 Unfollow: keccak256('LSP26FollowerSystem_UnfollowNotification')
               0x9d3c0b4012b69658977b099bdaa51eff0f0460f421fba96d15669506c00d1c4f
```

### Custom Universal Receiver Delegate (Token Forwarder Example)

```solidity
// SPDX-License-Identifier: CC0-1.0
pragma solidity ^0.8.11;

import {IERC725X} from "@erc725/smart-contracts/contracts/interfaces/IERC725X.sol";
import {ILSP1UniversalReceiverDelegate} from
    "@lukso/lsp-smart-contracts/contracts/LSP1UniversalReceiver/ILSP1UniversalReceiverDelegate.sol";
import {ILSP7DigitalAsset} from
    "@lukso/lsp-smart-contracts/contracts/LSP7DigitalAsset/ILSP7DigitalAsset.sol";
import {ERC165} from "@openzeppelin/contracts/utils/introspection/ERC165.sol";
import {_TYPEID_LSP7_TOKENSRECIPIENT} from
    "@lukso/lsp-smart-contracts/contracts/LSP7DigitalAsset/LSP7Constants.sol";

contract TokenForwarder is ERC165, ILSP1UniversalReceiverDelegate {
    address public immutable recipient;
    uint256 public percentage; // e.g. 20 = 20%
    mapping(address => bool) public allowedTokens;

    constructor(address _recipient, uint256 _pct, address[] memory tokens) {
        recipient = _recipient;
        percentage = _pct;
        for (uint i; i < tokens.length; i++) allowedTokens[tokens[i]] = true;
    }

    function universalReceiverDelegate(
        address notifier,     // token contract that sent notification
        uint256 /*value*/,
        bytes32 typeId,
        bytes memory data
    ) external override returns (bytes memory) {
        // Only handle LSP7 incoming transfers
        if (typeId != _TYPEID_LSP7_TOKENSRECIPIENT) return "";

        // Only for allowed tokens
        if (!allowedTokens[notifier]) return "";

        // Decode transfer data: (operator, from, to, amount, force, transferData)
        (,, address to,, uint256 amount,,) =
            abi.decode(data, (address, address, address, address, uint256, bool, bytes));

        // Sanity check: we are the recipient
        if (to != msg.sender) return "";

        uint256 forwardAmount = (amount * percentage) / 100;

        // Forward via UP.execute() — requires SUPER_CALL + REENTRANCY permissions
        bytes memory transferPayload = abi.encodeWithSelector(
            ILSP7DigitalAsset.transfer.selector,
            msg.sender,   // from = the UP
            recipient,    // to = forwarding target
            forwardAmount,
            true,         // force = true (recipient may be EOA)
            ""
        );

        bytes memory executePayload = abi.encodeWithSelector(
            IERC725X.execute.selector,
            0,          // CALL operation
            notifier,   // target = token contract
            0,          // value
            transferPayload
        );

        // Re-enter UP (requires REENTRANCY permission)
        (bool success,) = msg.sender.call(executePayload);
        require(success, "Forward failed");

        return "";
    }

    // Required for ERC165 interface detection
    function supportsInterface(bytes4 interfaceId) public view override returns (bool) {
        return interfaceId == type(ILSP1UniversalReceiverDelegate).interfaceId
            || super.supportsInterface(interfaceId);
    }
}
```

### Register URD on a UP

```ts
import { ERC725 } from '@erc725/erc725.js';
import LSP1Schemas from '@erc725/erc725.js/schemas/LSP1UniversalReceiverDelegate.json';

const erc725 = new ERC725(LSP1Schemas);

// Set default URD (handles all typeIds without specific URD)
const encoded = erc725.encodeData([{
  keyName: 'LSP1UniversalReceiverDelegate',
  value: urdContractAddress,
}]);

await up.setData(encoded.keys[0], encoded.values[0]);

// Set type-specific URD (only handles one typeId)
// Key = keccak256('LSP1UniversalReceiverDelegate') + typeId
const typeSpecificKey = ethers.keccak256(
  ethers.concat([
    '0x0cfc51aec37c55a4d0b1a65c6255c4bf2fbdf6277f3cc0730c45b828b6db8b47',
    typeId
  ])
).slice(0, 26) + typeId.slice(2); // Mapping key format
```

### URD Permissions Required

For a URD to operate via `UP.execute()` (re-enter UP):
```ts
const urdPerms = { REENTRANCY: true, SUPER_SETDATA: true };
// If URD also calls execute on UP:
const urdWithCall = { REENTRANCY: true, SUPER_SETDATA: true, SUPER_CALL: true };
```

---

## 9. The Grid (LSP28)

LSP28 defines a customizable widget grid for Universal Profiles, displayed on universaleverything.io.

### ERC725Y Data Key

```
Name:     LSP28TheGrid
Key:      0x724141d9918ce69e6b8afcf53a91748466086ba2c74b94cab43c649ae2ac23ff
Type:     VerifiableURI → points to a JSON file
```

### Grid JSON Format

```json
{
  "LSP28TheGrid": [
    {
      "title": "My Profile Grid",
      "gridColumns": 3,
      "visibility": "public",
      "grid": [
        {
          "width": 2,
          "height": 2,
          "type": "IFRAME",
          "properties": {
            "src": "https://myapp.com/widget",
            "sandbox": "allow-scripts allow-same-origin",
            "allowfullscreen": false
          }
        },
        {
          "width": 1,
          "height": 1,
          "type": "TEXT",
          "properties": {
            "title": "Welcome!",
            "text": "This is my **LUKSO** profile.",
            "textColor": "#ffffff",
            "backgroundColor": "#1a1a2e",
            "link": "https://lukso.network"
          }
        },
        {
          "width": 2,
          "height": 2,
          "type": "IMAGES",
          "properties": {
            "type": "carousel",
            "images": [
              "ipfs://QmImage1...",
              "ipfs://QmImage2..."
            ]
          }
        },
        {
          "width": 2,
          "height": 1,
          "type": "X",
          "properties": {
            "type": "post",
            "username": "myhandle",
            "id": "1234567890",
            "theme": "dark"
          }
        },
        {
          "width": 2,
          "height": 2,
          "type": "INSTAGRAM",
          "properties": {
            "type": "p",
            "id": "postId123"
          }
        },
        {
          "width": 1,
          "height": 1,
          "type": "QR_CODE",
          "properties": {
            "data": "https://universaleverything.io/0xYourAddress"
          }
        }
      ]
    }
  ]
}
```

**Grid Types:** `IFRAME` | `TEXT` | `IMAGES` | `X` | `INSTAGRAM` | `ELFSIGHT` | `QR_CODE`  
**Width/Height:** 1-3 (steps; interface determines pixel size)  
**gridColumns:** 2-4 recommended

### Set Grid on Profile

```ts
import { ERC725 } from '@erc725/erc725.js';
import { IPFSHttpClientUploader } from '@lukso/data-provider-ipfs-http-client';

const GRID_SCHEMA = [{
  name: 'LSP28TheGrid',
  key: '0x724141d9918ce69e6b8afcf53a91748466086ba2c74b94cab43c649ae2ac23ff',
  keyType: 'Singleton',
  valueType: 'bytes',
  valueContent: 'VerifiableURI',
}];

async function setGrid(upAddress: string, gridJson: object) {
  const ipfs = new IPFSHttpClientUploader('https://api.pinata.cloud/pinning/pinFileToIPFS');
  const { url, hash } = await ipfs.upload(gridJson);

  const erc725 = new ERC725(GRID_SCHEMA);
  const encoded = erc725.encodeData([{
    keyName: 'LSP28TheGrid',
    value: {
      verification: { method: 'keccak256(utf8)', data: hash },
      url,
    },
  }]);

  const up = new ethers.Contract(upAddress, UP_ABI, signer);
  await up.setData(encoded.keys[0], encoded.values[0]);
}
```

### Read Grid

```ts
const erc725 = new ERC725(
  GRID_SCHEMA,
  upAddress,
  rpcUrl,
  { ipfsGateway: 'https://api.universalprofile.cloud/ipfs/' }
);

const grid = await erc725.fetchData('LSP28TheGrid');
// grid.value = { LSP28TheGrid: [...] }
```

---

## 10. Followers (LSP26)

LSP26 is a singleton registry contract for on-chain follows/followers. All LUKSO profiles share one global registry.

### Contract Address (All Chains via Nick Factory)

```
0xf01103E5a9909Fc0DBe8166dA7085e0285daDDcA
```

### Interface

```solidity
interface ILSP26 {
    event Follow(address indexed follower, address indexed addr);
    event Unfollow(address indexed unfollower, address indexed addr);

    function follow(address addr) external;
    function followBatch(address[] memory addresses) external;
    function unfollow(address addr) external;
    function unfollowBatch(address[] memory addresses) external;
    function isFollowing(address follower, address addr) external view returns (bool);
    function followerCount(address addr) external view returns (uint256);
    function followingCount(address addr) external view returns (uint256);
    function getFollowsByIndex(address addr, uint256 startIndex, uint256 endIndex)
        external view returns (address[] memory);
    function getFollowersByIndex(address addr, uint256 startIndex, uint256 endIndex)
        external view returns (address[] memory);
}
```

### Follow / Unfollow (JS)

```ts
const LSP26_ADDRESS = '0xf01103E5a9909Fc0DBe8166dA7085e0285daDDcA';

const LSP26_ABI = [
  'function follow(address addr) external',
  'function followBatch(address[] memory addresses) external',
  'function unfollow(address addr) external',
  'function unfollowBatch(address[] memory addresses) external',
  'function isFollowing(address follower, address addr) view returns (bool)',
  'function followerCount(address addr) view returns (uint256)',
  'function followingCount(address addr) view returns (uint256)',
  'function getFollowsByIndex(address addr, uint256 start, uint256 end) view returns (address[])',
  'function getFollowersByIndex(address addr, uint256 start, uint256 end) view returns (address[])',
];

const registry = new ethers.Contract(LSP26_ADDRESS, LSP26_ABI, signer);

// Follow from UP (via UP.execute → KM.execute)
// The UP calls follow() on the registry
const followPayload = registry.interface.encodeFunctionData('follow', [targetAddress]);
const up = new ethers.Contract(upAddress, UP_ABI, signer);
await up.execute(
  0,              // CALL
  LSP26_ADDRESS,
  0,              // no LYX
  followPayload
);

// Unfollow
const unfollowPayload = registry.interface.encodeFunctionData('unfollow', [targetAddress]);
await up.execute(0, LSP26_ADDRESS, 0, unfollowPayload);

// Read-only queries (no signer needed)
const registryRead = new ethers.Contract(LSP26_ADDRESS, LSP26_ABI, provider);

const isFollowing = await registryRead.isFollowing(followerAddress, targetAddress);
const followerCount = await registryRead.followerCount(targetAddress);
const followingCount = await registryRead.followingCount(upAddress);

// Paginated followers list
const followers = await registryRead.getFollowersByIndex(targetAddress, 0, 100);
const following = await registryRead.getFollowsByIndex(upAddress, 0, 100);
```

### LSP1 Notifications on Follow

When you call `follow(addr)`, the registry calls `addr.universalReceiver(typeId, data)` if supported:
```
typeId = 0x71e02f9f05bcd5816ec4f3134aa2e5a916669537ec6c77fe66ea595fabc2d51a
data = abi.encodePacked(followerAddress)
```

### Gasless Follow via Relay

```ts
// Encode nested call: controller signs → KM executes → UP executes → Registry.follow()
const followPayload = registry.interface.encodeFunctionData('follow', [targetAddress]);
const upExecutePayload = iface.encodeFunctionData('execute', [0, LSP26_ADDRESS, 0, followPayload]);

const txHash = await executeGasless(privateKey, upAddress, upExecutePayload);
```

---

## 11. Dev Tools

### Package Overview

```bash
# Core smart contracts (Solidity + ABIs + constants)
npm install @lukso/lsp-smart-contracts

# ERC725Y data encoding/decoding library
npm install @erc725/erc725.js

# IPFS upload helpers
npm install @lukso/data-provider-ipfs-http-client

# LSP26 types and constants
npm install @lukso/lsp26-contracts

# UP Provider (for mini-apps in The Grid)
npm install @lukso/up-provider
```

### erc725.js — Key Patterns

```ts
import ERC725, { ERC725JSONSchema } from '@erc725/erc725.js';
import LSP3Schemas from '@erc725/erc725.js/schemas/LSP3ProfileMetadata.json';
import LSP6Schemas from '@erc725/erc725.js/schemas/LSP6KeyManager.json';
import LSP1Schemas from '@erc725/erc725.js/schemas/LSP1UniversalReceiverDelegate.json';
import LSP5Schemas from '@erc725/erc725.js/schemas/LSP5ReceivedAssets.json';
import LSP10Schemas from '@erc725/erc725.js/schemas/LSP10ReceivedVaults.json';
import LSP12Schemas from '@erc725/erc725.js/schemas/LSP12IssuedAssets.json';

// Instance with network connection
const erc725 = new ERC725(
  [...LSP3Schemas, ...LSP6Schemas, ...LSP1Schemas],
  '0xUP_ADDRESS',
  'https://rpc.mainnet.lukso.network',
  { ipfsGateway: 'https://api.universalprofile.cloud/ipfs/' }
);

// Fetch all profile data
const profile = await erc725.fetchData('LSP3Profile');

// Fetch multiple keys at once
const [profile, controllers, assets] = await erc725.getData([
  'LSP3Profile',
  'AddressPermissions[]',
  'LSP5ReceivedAssets[]',
]);

// Encode permissions
const permsHex = erc725.encodePermissions({ CALL: true, SETDATA: true });

// Decode permissions
const permsObj = erc725.decodePermissions('0x0000...0840');
// { CALL: true, SETDATA: true, ... }

// Static methods (no instance needed)
const encoded = ERC725.encodeData([...], schemas);
const decoded = ERC725.decodeData([...], schemas);

// Encode any value type
import { encodeValueType } from '@erc725/erc725.js';
const uint = encodeValueType('uint128', 42);
const addr = encodeValueType('address', '0x...');
```

### ethers.js v6 Patterns for LUKSO

```ts
import { ethers } from 'ethers';

// Connect to LUKSO
const provider = new ethers.JsonRpcProvider('https://rpc.mainnet.lukso.network');
const wallet = new ethers.Wallet(privateKey, provider);

// Get UP's Key Manager address
async function getKeyManager(upAddress: string) {
  const up = new ethers.Contract(upAddress,
    ['function owner() view returns (address)'],
    provider
  );
  return up.owner(); // = KM address
}

// Call UP via Key Manager (controller → KM → UP)
async function callViaKM(
  controller: ethers.Wallet,
  upAddress: string,
  payload: string  // encoded function call for UP
) {
  const kmAddress = await getKeyManager(upAddress);
  const km = new ethers.Contract(kmAddress,
    ['function execute(bytes calldata payload) returns (bytes memory)'],
    controller
  );
  return km.execute(payload);
}

// Direct UP call (must be called by KM or owner)
// Usually you call KM.execute(payload_for_UP)

// Read ERC725Y data
async function getData(upAddress: string, key: string) {
  const up = new ethers.Contract(upAddress,
    ['function getData(bytes32 dataKey) view returns (bytes memory)'],
    provider
  );
  return up.getData(key);
}
```

### UP Browser Extension Integration

```ts
// Check if extension is installed
if (!window.lukso) {
  alert('Please install the Universal Profile Browser Extension');
  return;
}

// Connect
const [upAddress] = await window.lukso.request({ method: 'eth_requestAccounts' });

// Use with ethers.js
import { BrowserProvider } from 'ethers';
const provider = new BrowserProvider(window.lukso);
const signer = await provider.getSigner();

// The signer routes through KM automatically
// Just call functions directly on the UP contract
const up = new ethers.Contract(upAddress, UP_ABI, signer);
await up.setData(key, value); // Extension handles KM routing + signing

// Chain ID check
const { chainId } = await provider.getNetwork();
if (chainId !== 42n) {
  await window.lukso.request({
    method: 'wallet_switchEthereumChain',
    params: [{ chainId: '0x2A' }], // 42 hex
  });
}
```

### Envio Indexer (GraphQL)

```
Endpoint: https://envio.lukso-mainnet.universal.tech/v1/graphql

Resolve username → address:
curl -X POST https://envio.lukso-mainnet.universal.tech/v1/graphql \
  -H "Content-Type: application/json" \
  -d '{"query": "{ Profile(where: {name: {_eq: \"username\"}}) { id name } }"}'

Query token transfers:
curl -X POST https://envio.lukso-mainnet.universal.tech/v1/graphql \
  -H "Content-Type: application/json" \
  -d '{"query": "{ Token_transfer(where: {from: {_eq: \"0x...\"}}) { id from to amount } }"}'
```

---

## 12. Common Pitfalls

### 1. `force` Parameter Confusion

```ts
// ❌ WRONG: Sending to EOA without force
await token.transfer(from, eoaAddress, amount, false, '0x');
// → REVERTS: "LSP7NotifyTokenReceiverIsEOA"

// ❌ WRONG: Assuming force=true is always safe
await token.transfer(from, randomContract, amount, true, '0x');
// → No error, but tokens may be stuck if contract can't use them

// ✅ CORRECT: Production transfers to UPs
await token.transfer(from, upAddress, amount, false, '0x');
// force=false ensures recipient can handle tokens

// ✅ CORRECT: Testing/bridging with EOA recipient
await token.transfer(from, testEOA, amount, true, '0x');
// force=true explicitly, you understand the risk
```

### 2. LSP6 Permission Complexity

```ts
// ❌ WRONG: Giving SETDATA without specifying which keys
// (Actually works but risky — controller can set ANY data except permission keys)
// Better to use SUPER_SETDATA for full access or SETDATA + AllowedERC725YDataKeys

// ❌ WRONG: Forgetting to update AddressPermissions[] array
// The array must include ALL controller addresses or the KM won't know about them
erc725.encodeData([
  { keyName: 'AddressPermissions:Permissions:<address>', ... },
  // Missing AddressPermissions[] update → controller added silently but array wrong
]);

// ✅ CORRECT: Always update the array when adding/removing controllers
erc725.encodeData([
  { keyName: 'AddressPermissions:Permissions:<address>', dynamicKeyParts: [newCtrl], value: perms },
  { keyName: 'AddressPermissions[]', value: [existingCtrl, newCtrl] }, // include ALL
]);

// ❌ WRONG: EDITPERMISSIONS lets controller edit its OWN permissions!
// Never give untrusted parties EDITPERMISSIONS

// ❌ WRONG: DELEGATECALL won't work even if set
// It's blocked at contract level for security
```

### 3. Gas Estimation Issues

```ts
// ❌ WRONG: Default gas limit often too low for complex UP interactions
await up.execute(0, target, 0, payload);
// → "out of gas" especially with URD hooks

// ✅ CORRECT: Estimate first, add buffer
const estimated = await up.execute.estimateGas(0, target, 0, payload);
await up.execute(0, target, 0, payload, { gasLimit: estimated * 120n / 100n }); // +20%

// Note: URD callbacks add significant gas (100k-300k extra for complex URDs)
// Relay service: 20M gas/month quota — don't waste on large operations

// Common gas costs:
// Simple setData: ~50k gas
// Token transfer (with URD): ~200-400k gas
// UP deployment via LSP23: ~1-2M gas
```

### 4. ERC725Y Data Encoding

```ts
// ❌ WRONG: Using raw ethers.js ABI encoding for ERC725Y keys
const key = ethers.keccak256(ethers.toUtf8Bytes('LSP3Profile'));
// → Returns FULL keccak256. LSP keys have specific formats!

// ✅ CORRECT: Use erc725.js for all key/value encoding
const encoded = ERC725.encodeData(
  [{ keyName: 'LSP3Profile', value: { json, url } }],
  LSP3Schemas
);
// erc725.js handles key format, value encoding, VerifiableURI, etc.

// ❌ WRONG: Direct bytes manipulation for VerifiableURI
// VerifiableURI has specific prefix bytes (0x00006f357c6a...)

// ✅ CORRECT: Use encodeDataSourceWithHash
const uri = encodeDataSourceWithHash(
  { method: 'keccak256(utf8)', data: hash },
  'ipfs://Qm...'
);

// ❌ WRONG: Not accounting for dynamic keys
// 'AddressPermissions:Permissions:<address>' requires dynamicKeyParts!
erc725.encodeData([{
  keyName: 'AddressPermissions:Permissions:<address>',
  // Missing dynamicKeyParts: [address]
}]);
```

### 5. LSP25 Signature Mistakes

```ts
// ❌ WRONG: Using wallet.signMessage() (EIP-191 v0x45, "Ethereum Signed Message:")
const sig = await wallet.signMessage(hash);
// → WRONG prefix! Relay will reject it.

// ✅ CORRECT: Use SigningKey.sign() for raw EIP-191 v0
const signingKey = new ethers.SigningKey(privateKey);
const hash = ethers.keccak256(
  ethers.concat(['0x19', '0x00', keyManagerAddress, encodedMessage])
);
const sig = signingKey.sign(hash); // signs RAW hash without any prefix

// ❌ WRONG: Reusing nonces
// If nonce N is submitted, it increments. Don't cache nonces across multiple calls.

// ❌ WRONG: Wrong chain ID in LSP25 message
// Mainnet = 42, Testnet = 4201. Cross-chain replay attacks prevented by this.

// ❌ WRONG: Controller missing EXECUTE_RELAY_CALL permission
// Relay will reject even with valid signature
```

### 6. UP Architecture Confusion

```ts
// ❌ WRONG: Thinking you interact with UP directly
// UP.execute() can only be called by its owner (= Key Manager)

// ✅ CORRECT: Controller → KM.execute(payload) → UP.execute(...)
// Or: Controller signs → Relay → KM.executeRelayCall() → UP.execute(...)

// ❌ WRONG: Checking balances/permissions on Key Manager
// All data is on UP! KM is just the gateway.

// ✅ CORRECT:
const balance = await provider.getBalance(upAddress);  // LYX balance on UP
const perms = await up.getData(permissionKey);          // permissions in UP storage
```

### 7. Token Hooks Causing Unexpected Reverts

```ts
// When you transfer tokens TO a UP:
// 1. Token calls up.universalReceiver(...)
// 2. UP calls its URD
// 3. URD might do SETDATA or other operations
// If ANY of these fail → ENTIRE transfer reverts!

// Common cause: URD out of gas
// Fix: increase gas limit

// Common cause: URD has a bug / reverts intentionally (user blocked tokens)
// This is by design — UP owner controls what they accept

// To bypass: use force=true (skips universalReceiver call on recipient)
// But then LSP1 recipient notification is skipped
```

---

## 13. Key Contract Addresses

| Contract | Address |
|---|---|
| LSP23 Linked Contracts Factory | `0x2300000A84D25dF63081feAa37ba6b62C4c89a30` |
| LSP23 Post Deployment Module | `0x000000000066093407b6704B89793beFfD0D8F00` |
| Universal Profile Implementation | `0x3024D38EA2434BA6635003Dc1BDC0daB5882ED4F` |
| LSP6 Key Manager Implementation | `0x2Fe3AeD98684E7351aD2D408A43cE09a738BF8a4` |
| Default URD (Mainnet) | `0x7870C5B8BC9572A8001C3f96f7ff59961B23500D` |
| LSP26 Follower Registry | `0xf01103E5a9909Fc0DBe8166dA7085e0285daDDcA` |

### Key Data Keys (ERC725Y)

| Name | Key |
|---|---|
| LSP3Profile | `0x5ef83ad9559033e6e941db7d7c495acdce616347d28e90c7ce47cbfcfcad3bc5` |
| LSP1UniversalReceiverDelegate | `0x0cfc51aec37c55a4d0b1a65c6255c4bf2fbdf6277f3cc0730c45b828b6db8b47` |
| LSP5ReceivedAssets[] | `0x6460ee3c0aac563ccbf76d6e1d07bada78e3a9514e6382b736ed3f478ab7b90b` |
| LSP12IssuedAssets[] | `0x7c8c3416d6cda87cd42c71ea1843df28ac4850354f988d55ee2eaa47b6dc05cd` |
| LSP28TheGrid | `0x724141d9918ce69e6b8afcf53a91748466086ba2c74b94cab43c649ae2ac23ff` |
| AddressPermissions[] | `0xdf30dba06db6a30e65354d9a64c609861f089545ca58c6b4dbe31a5f338cb0e3` |

### Useful Links

- Docs: https://docs.lukso.tech
- LIPs (standards): https://github.com/lukso-network/LIPs
- Smart Contracts: https://github.com/lukso-network/lsp-smart-contracts
- erc725.js: https://github.com/ERC725Alliance/erc725.js
- ERC725 Inspect Tool: https://erc725-inspect.lukso.tech
- Universal Everything: https://universaleverything.io
- UP Profile Viewer: https://universalprofile.cloud
- Playground: https://github.com/lukso-network/lukso-playground
- LUKSO Envio Indexer: https://envio.lukso-mainnet.universal.tech/v1/graphql

### references/ecosystem.md

# LUKSO Ecosystem Reference

> Last updated: February 2026  
> Sources: lukso.network, docs.lukso.tech, medium.com/lukso, community research

---

## Table of Contents
1. [Chain Basics](#chain-basics)
2. [Key Infrastructure](#key-infrastructure)
3. [Core Standards (LSPs)](#core-standards-lsps)
4. [Core Team](#core-team)
5. [Ecosystem Projects](#ecosystem-projects)
6. [Grants Program](#grants-program)
7. [Token Economics & Staking](#token-economics--staking)
8. [Community Channels](#community-channels)
9. [Ecosystem Stats](#ecosystem-stats)

---

## Chain Basics

| Setting | Value |
|---|---|
| **Network Name** | LUKSO |
| **Chain ID / Network ID** | `42` |
| **Genesis Fork Version** | `0x42000001` |
| **Currency Symbol** | `LYX` |
| **Consensus Mechanism** | Proof of Stake — Casper FFG + LMD-GHOST (Gasper) |
| **Block Time** | ~12 seconds (Ethereum-equivalent) |
| **EVM Compatibility** | Full — unmodified Ethereum protocol |
| **Gas Model** | EIP-1559 (base fee + tip), gasless UX via Relayer API |

**LUKSO is NOT a custom/modified chain** — it runs an identical Ethereum protocol stack (Casper + LMD-GHOST Gasper consensus, same EVM). The differentiator is the new LSP standard layer on top.

### What Makes LUKSO Different

- **Universal Profiles (UP)**: Smart contract-based accounts (ERC-725 Account / LSP0), replacing traditional EOA wallets. They are programmable, extensible, and hold metadata about the owner.
- **Gasless Transactions**: The Relayer API allows dApps to subsidize gas, so users interact without holding LYX.
- **LSP Standards**: LUKSO Standard Proposals — a layered set of standards for accounts, tokens, NFTs, notifications, access control, and more.
- **The Grid**: LUKSO's decentralized social feed / mini-dApp ecosystem embedded within Universal Profiles.

### Testnet

| Setting | Value |
|---|---|
| **Chain ID** | `4201` |
| **Currency Symbol** | `LYXt` |
| **RPC URL** | https://rpc.testnet.lukso.network |
| **Websocket RPC** | wss://ws-rpc.testnet.lukso.network |
| **Faucet** | https://faucet.testnet.lukso.network |
| **Block Explorer** | https://explorer.execution.testnet.lukso.network |
| **Consensus Explorer** | https://explorer.consensus.testnet.lukso.network |
| **Launchpad** | https://deposit.testnet.lukso.network |
| **Checkpoints** | https://checkpoints.testnet.lukso.network |

---

## Key Infrastructure

### Mainnet RPC Endpoints

| Provider | RPC URL | Notes |
|---|---|---|
| **Thirdweb** | https://42.rpc.thirdweb.com | Free, no key required (recommended default) |
| **SigmaCore** | https://rpc.lukso.sigmacore.io | Requires API key |
| **NowNodes** | https://lukso.nownodes.io | Requires API key |
| **Envio** | https://lukso.rpc.hypersync.xyz | Read-only, optimized |

### Block Explorers

| Explorer | URL | Type |
|---|---|---|
| **Blockscout** (Execution) | https://explorer.lukso.network | Main block explorer |
| **Execution Explorer** | https://explorer.execution.mainnet.lukso.network | Alternative URL |
| **Consensus Explorer** | https://explorer.consensus.mainnet.lukso.network | Beacon chain / validators |
| **Txs.app** | https://txs.app | Human-readable live transaction visualizer |
| **Stats** | https://stats.execution.mainnet.lukso.network | Network stats |
| **Client Diversity** | https://clientdiversity.lukso.network | Client distribution dashboard |

### Network Utilities

| Tool | URL |
|---|---|
| **Validator Launchpad** | https://deposit.mainnet.lukso.network |
| **Checkpoint Sync** | https://checkpoints.mainnet.lukso.network |
| **LYXe → LYX Migration Bridge** | https://migrate.lukso.network |
| **SAFE Multisig** | https://safe.mainnet.lukso.network |
| **Blockscout API** | https://explorer.execution.mainnet.lukso.network/api |

### IPFS

- **Dev gateway (rate limited, no SLA):** `https://api.universalprofile.cloud/ipfs`
- **Production recommended:** Use your own Pinata or Infura IPFS gateway
- LUKSO does NOT provide an official production IPFS upload gateway

### Indexer / GraphQL (Envio)

- **Endpoint:** `https://envio.lukso-mainnet.universal.tech/v1/graphql`
- Query Universal Profiles, LSP7/LSP8 Digital Assets
- Supports username → UP address resolution:
  ```bash
  curl -X POST -H "Content-Type: application/json" \
    -d '{"query": "query { Profile(where: {name: {_eq: \"USERNAME\"}}) { id name } }"}' \
    https://envio.lukso-mainnet.universal.tech/v1/graphql
  ```

### Developer Tools

| Tool | Description |
|---|---|
| **LUKSO CLI** | `curl https://install.lukso.network | sh` — node/validator setup |
| **LUKSO Wagyu Key Gen** | GUI tool for generating validator deposit keys |
| **LUKSO CLI Keygen** | CLI alternative for generating validator keys |
| **erc725.js** | `npm install @erc725/erc725.js` — fetch/encode UP metadata |
| **lsp-utils.js** | `npm install @lukso/lsp-utils` — high-level UP/token helpers |
| **@up-provider** | `npm install @lukso/up-provider` — mini-app Grid integration |
| **web3-onboard-config** | Universal Profile connector for Web3-Onboard |
| **ERC725 Inspector** | Browser tool to inspect UP metadata and permissions |
| **Authorize Controller** | Manage UP controller keys and permissions |

### Oracles & VRF

- **DIA Oracles** — Data feeds available for LUKSO (https://diadata.org)
- **Gateway VRF** — Verifiable Random Function by Gateway FM (https://gateway.fm)

---

## Core Standards (LSPs)

LUKSO Standard Proposals (LSPs) are the building blocks of the ecosystem:

| Standard | Name | Description |
|---|---|---|
| **LSP0** | ERC725 Account | Foundation of Universal Profiles; smart contract account combining ERC725X + ERC725Y + ERC1271 + LSP1 + LSP14 + LSP17 + LSP20 |
| **LSP1** | Universal Receiver | Notification system — account gets notified on incoming tokens/follows/events |
| **LSP2** | ERC725Y JSON Schema | Structured key-value metadata storage encoding |
| **LSP3** | Profile Metadata | Standard for profile info (name, avatar, description, links) |
| **LSP4** | Digital Asset Metadata | Metadata standard for tokens and NFTs |
| **LSP6** | Key Manager | Access control — manage permissions for controllers (sub-keys, dApps, etc.) |
| **LSP7** | Digital Asset (Fungible) | Improved fungible token standard (replaces ERC-20) |
| **LSP8** | Identifiable Digital Asset | NFT 2.0 standard (replaces ERC-721) — extensible metadata |
| **LSP14** | Ownable2Step | Secure 2-step ownership transfer |
| **LSP17** | Contract Extension | Extend contracts with new functionality post-deployment |
| **LSP20** | Call Verification | Unified access pattern for Universal Profiles |
| **LSP25** | Execute Relay Call | Meta-transactions / gasless execution |
| **LSP26** | Follower System | On-chain social graph — follow/unfollow Universal Profiles |
| **ERC725** | Foundation | ERC725X (executor) + ERC725Y (key-value store) — foundation of all LSPs |

All LSP specs are open source: https://github.com/lukso-network/LIPs

---

## Core Team

### Fabian Vogelsteller — Co-Founder & Chief Architect

- **Background:** Joined Ethereum Foundation in 2015; built core Ethereum ecosystem 2015–2018
- **Key contributions:**
  - Proposed **ERC-20** (2015) — the token standard that enabled all DeFi
  - Created **web3.js** — Ethereum's most widely used JavaScript library
  - Built the first official **Ethereum Wallet** and the first decentralized web3 browser
  - Created **ERC-725** — blockchain identity standard, foundation of Universal Profiles
- **Founded LUKSO:** 2017 (launched mainnet May 2023)
- **Twitter/X:** @feindura
- **Vision:** Blockchain for social, culture, and creative industries; re-imagined digital identity

### Marjorie Hernandez — Co-Founder & CEO

- **Background:** Architect by training; visionary in design, tech, and blockchain
- **Key contributions:**
  - Co-founded **The Dematerialised** — first web3 digital fashion marketplace
  - Drives LUKSO's creative industry strategy and ecosystem growth
  - Featured in Vogue Business, Bloomberg, Wired, Forbes
- **Focus:** Building lifestyle ecosystems; empowering brands and creatives
- **LUKSO Founded:** 2017 with Fabian

### Foundation for the New Creative Economies (FNCΞ)

- Swiss foundation based in Zug
- Independent organization supporting the LUKSO ecosystem
- Has a restriction clause: cannot stake more than 30% of total LYX staked on network
- Has a Freeze Smart Contract mechanism: if LYX market cap exceeds 2B EUR mean over 6 months, 70% of Foundation LYX gets frozen over 5 years (deflationary mechanism)

### LUKSO Blockchain GmbH (LBG)

- German company (Berlin-based)
- Organized the rICO (Reversible ICO) in 2020
- Responsible for LYXe migration, private sale distributions, future development funding
- Received 30.5M LYX at genesis for obligations (migration, sales, grants, development)

---

## Ecosystem Projects

### 🔵 Core / Official

#### Universal Everything (universaleverything.io)
- **Category:** Profile browser / social explorer
- **Description:** The main social profile browser for LUKSO. Browse Universal Profiles, explore assets, discover creators. Also hosts **The Grid** — a drag-and-drop mini-dApp system embedded in profiles. Users can arrange widgets (swap, portfolio, feeds) on their profile page.
- **URL:** https://universaleverything.io
- **The Grid:** Profiles have customizable "Grid" spaces where mini-dApps (called Grid apps) can be embedded
- **Key to ecosystem:** This is effectively the "homepage" of LUKSO social experience

#### The Dematerialised (thedematerialised.com)
- **Category:** Digital fashion / phygital marketplace
- **Description:** First web3 digital fashion marketplace. Co-founded by LUKSO co-founder Marjorie Hernandez. Brands can create and sell digital fashion items as NFTs, supporting phygital (physical + digital) ownership. Built on LUKSO using LSP standards.
- **Connection to LUKSO:** Deep — co-founder overlap; demonstrates fashion industry use case

#### CommonGround (app.cg)
- **Category:** Community platform / social
- **Description:** Decentralized community platform integrated with LUKSO Universal Profiles. Enables community spaces, DAO governance, and social coordination. Listed in LUKSO's official documentation as a community platform.
- **URL:** https://app.cg

### 🟢 DeFi / Finance

#### Universal Swaps (universalswaps.io)
- **Category:** DEX (Decentralized Exchange)
- **Description:** The primary DEX on LUKSO. Enables token swaps between LYX and LSP7 tokens. Supports the LUKSO native token ecosystem and provides liquidity for ecosystem projects.
- **URL:** https://universalswaps.io
- **Note:** Key infrastructure for LSP7 token trading; integrates with Universal Profiles

#### Stakingverse (stakingverse.io)
- **Category:** Liquid staking / staking services
- **Description:** Staking platform for LUKSO. Provides liquid staking solutions enabling LYX holders to stake without running their own validator node, receiving liquid staking tokens in return. Also provides educational resources and community guides (docs.luksoverse.io).
- **URL:** https://stakingverse.io
- **Community docs:** https://docs.luksoverse.io — comprehensive community node guides
- **Note:** Key resource for the LUKSO staking community; maintains LUKSO Node Guide

### 🟡 NFTs / Digital Assets

#### Forever Moments
- **Category:** NFT / digital memories platform
- **Description:** Platform for minting and trading "moments" as NFTs on LUKSO. Focuses on the idea of preserving significant life moments as verifiable digital assets, leveraging LSP8 NFT 2.0 standard with extensible metadata.

#### Universal Page (universal.page)
- **Category:** NFT marketplace / profile management
- **Description:** Marketplace and tools for Universal Profiles and digital assets on LUKSO. Allows profile customization, NFT display, and asset management.

### 🔧 Infrastructure / Dev Tools

#### Envio
- **Category:** Blockchain indexer
- **Description:** GraphQL indexer for LUKSO. Query Universal Profile data, LSP7 tokens, LSP8 NFTs in structured GraphQL queries. Free tier available; may become paid service.
- **Docs:** https://docs.envio.dev/blog/envio-data-indexing-supports-developers-building-on-lukso
- **Endpoint:** https://envio.lukso-mainnet.universal.tech/v1/graphql

#### Dappnode
- **Category:** Node infrastructure hardware/software
- **Description:** Hardware and software solution for running LUKSO validators easily. LUKSO has an official partnership with Dappnode. One of the easiest ways to run a node — difficulty rated Easy 🌶️.
- **Docs:** https://docs.dappnode.io/docs/user/staking/lukso/solo
- **Announcement:** Partnership announced 2023

#### DIA Oracles
- **Category:** Oracle / price feeds
- **Description:** Provides decentralized data feeds for LUKSO. Partners with LUKSO for on-chain price oracle data.
- **URL:** https://diadata.org

#### Gateway FM (VRF)
- **Category:** Verifiable Random Function
- **Description:** Provides VRF (Verifiable Random Function) for LUKSO, enabling provably fair randomness for games, lotteries, and NFT reveals.
- **URL:** https://gateway.fm

#### Txs.app
- **Category:** Transaction visualizer
- **Description:** Live transaction visualizer for the LUKSO network. Decodes and displays transactions in a human-readable format, great for monitoring network activity.

#### Luksoverse / Community Guides
- **Category:** Community documentation
- **Description:** Community-maintained comprehensive node guide and documentation.
- **URL:** https://docs.luksoverse.io

### 🎨 Creative / Art

#### Refraction (Refraction x LUKSO Grants)
- **Category:** Digital art / phygital
- **Description:** Partner in LUKSO's grants program (Jan–Mar 2025). A program for artists exploring digital and phygital art, pushing boundaries of abstraction and storytelling.

### 📡 Ecosystem Tools Referenced in Docs

| Project | Category | Notes |
|---|---|---|
| **ERC725 Alliance** | Standards body | Maintains ERC-725 standard; erc725alliance.org |
| **Fractal ID** | Identity / KYC | Early LUKSO supporter; identity verification |
| **SAFE Multisig** | Treasury management | Deployed for Foundation treasury on LUKSO mainnet |

---

## Grants Program

### Overview

LUKSO's developer grants program is run by LUKSO Blockchain GmbH / Foundation for the New Creative Economies (FNCΞ). It supports projects building on LUKSO with:
- Technical development support
- Community & marketing engagement
- Access to resources & partner benefits
- Access to co-working spaces in Berlin

**Apply at:** https://lukso.network/developer-grants

### Grant Waves

| Wave | Period | Description |
|---|---|---|
| **Wave 1 – Open Grants** | May–July 2024 | First major grants round; infrastructure, dev tools, dApps, educational initiatives |
| **LUKSO Community Grants** | September 2024 | Quadratic funding via Gitcoin; community decides fund allocation |
| **Refraction x LUKSO** | January–March 2025 | Artists program; digital and phygital art, abstraction and storytelling |
| **Wave 2 – Hack The Grid** | February–June 2025 | Fast-paced hackathon-style program for mini-dApps on The Grid; in partnership with Gitcoin |

### Eligibility Requirements

**Good fit:**
- Projects that meaningfully integrate LSPs (LUKSO Standard Proposals) and Universal Profiles
- Innovative dApps, infrastructure, developer tools, educational initiatives
- Multi-chain strategies are OK if LUKSO integration is meaningful
- Open source preferred but not required

**Not eligible:**
- Projects not meaningfully using Universal Profiles or LSP standards
- Pure repurposing of existing ERC-20/ERC-721 standards without LSP integration

### Application Process

1. Fill out the application form
2. Application reviewed by grant committee (allow ~4 weeks after wave closes)
3. If advanced → interview stage
4. Grant committee deliberates → final decision
5. Upon approval: KYC required for project owner (via third-party provider)
6. Sign grant agreement

### Evaluation Criteria

1. **Technical Excellence** — Implementation quality of LSPs, tools, Universal Profiles
2. **Use Case** — Usefulness, scalability, market potential
3. **User Experience** — UI ease and intuitiveness
4. **Strategy** — Go-to-market, user adoption, marketing
5. **Ecosystem Fit** — Alignment with LUKSO ecosystem
6. **Milestones & Deliverables** — Roadmap clarity and feasibility
7. **Team Expertise** — Technical + strategic skills, motivation

**Note:** Applications cannot be modified after submission. KYC is mandatory post-approval.

### Community Grants via Gitcoin

LUKSO has partnered with **Gitcoin** for quadratic funding rounds, allowing the community to vote on grant distribution. This enables non-technical and grassroots projects to receive funding alongside technical projects.

---

## Token Economics & Staking

### LYX Token

| Property | Value |
|---|---|
| **Total Supply** | 42,000,000 LYX (chosen by Genesis Validators) |
| **Token on Ethereum** | LYXe (ERC-20, Ethereum Mainnet) |
| **Native chain token** | LYX (LUKSO Mainnet) |
| **Migration bridge** | https://migrate.lukso.network (LYXe → LYX) |
| **Minimum bridge amount** | 1 LYXe |
| **Migration duration open** | ~4 years from launch (July 2023 launch) |

### Token History

- **LYXe** was created as an ERC-20 on Ethereum for the rICO (Reversible ICO) in 2020
- **Mainnet launched May 23, 2023** with 42M LYX initial supply
- Genesis Validators voted on supply (options: 35M, 42M, or higher)
- LYXe migration bridge opened **July 4, 2023**
- LYXe in the Genesis Deposit Contract is **permanently locked** (≈330,752 LYXe) — a historical artifact

### Initial LYX Distribution (at Genesis)

| Recipient | Purpose | Amount |
|---|---|---|
| LUKSO Blockchain GmbH (LBG) | LYXe migration + sales + development | ~30.5M LYX |
| Foundation for the New Creative Economies (FNCΞ) | Ecosystem support | ~11.5M LYX |
| Genesis Validators | Staked at network start | ~10,336 × 32 LYX |

**LBG allocation breakdown:**
- LYXe migration pool: 15,245,164 LYX
- Seed Sale: 4,695,000 LYX
- Private Sale #1: 5,089,264 LYX
- Private Sale #2: 2,049,802 LYX
- Advisors: 1,240,000 LYX
- Initial Grants: 206,500 LYX
- Future development: 2,000,000 LYX

### Foundation Tokenomics Safeguards

- FNCΞ cannot hold more than **30% of total staked LYX** (anti-centralization clause)
- **Freeze Smart Contract**: If LYX market cap >2B EUR mean over 6 months → 70% of Foundation LYX gets frozen over 5 years (deflationary)
- Foundation can withdraw max 10% of frozen contract every 3 months (safety valve)

### Staking / Validators

| Parameter | Value |
|---|---|
| **Minimum per validator key** | 32 LYX |
| **Maximum per validator key** | 2048 LYX (after Pectra fork) |
| **Active validators (Feb 2026)** | ~155,000 |
| **Genesis Validators** | 10,336 (launched network on May 23, 2023) |
| **Avg genesis participation rate** | ~98.5% |
| **Withdrawal credentials** | 0x00 (no withdrawal), 0x01 (ETH1 address), 0x02 (post-Pectra) |
| **Shapella fork** | Executed; automatic reward withdrawals enabled June 28, 2023 |
| **Pectra fork** | Raised max effective balance to 2048 LYX; simplified multi-key management |

### Hardware Requirements (Running a Node)

| Spec | Value |
|---|---|
| **OS** | Linux or macOS |
| **CPU cores** | 4+ |
| **RAM** | 16 GB |
| **SSD (NVMe)** | 100 GB |

### Supported Clients

**Execution:** Geth, Erigon, Besu, Nethermind  
**Consensus:** Prysm, Lighthouse, Teku, Nimbus

### How to Stake

1. **Easy (Dappnode):** Hardware node with Dappnode OS — guided UI setup
2. **Medium (LUKSO CLI):** `curl https://install.lukso.network | sh` → `lukso init` → `lukso install` → `lukso start --validator`
3. **Advanced (Docker):** Custom Docker compose setup
4. **No-node options:** Liquid staking via Stakingverse.io (coming online)

**Deposit Launchpad:** https://deposit.mainnet.lukso.network  
**Key generation tools:** LUKSO Wagyu (GUI) or LUKSO Keygen CLI

### Staking Rewards

- APY displayed on Deposit Launchpad (fluctuates with validator count and network usage)
- Rewards = consensus layer rewards + execution layer tips/MEV
- Penalties for being offline (inactivity leak, proportional to downtime squared)
- Slashing for double-signing (rare)
- No lock-up after Shapella fork; exit process takes several hours

---

## Community Channels

| Platform | URL / Handle | Notes |
|---|---|---|
| **Discord** | https://discord.com/invite/lukso | Official, main developer + community hub |
| **Twitter / X** | https://twitter.com/lukso_io (@lukso_io) | Official announcements |
| **YouTube** | LUKSO YouTube channel | Tech talks, Fabian's Tech Time series |
| **Medium** | https://medium.com/lukso | Official blog — ecosystem updates, announcements |
| **GitHub** | https://github.com/lukso-network | All open source code, LSP specs |
| **CommonGround** | https://app.cg | LUKSO community on their own platform |
| **Forum** | Linked from docs | Developer Q&A forum |
| **StackOverflow** | Tagged [lukso] | Developer technical questions |

### Key Twitter Handles

| Account | Description |
|---|---|
| **@lukso_io** | Official LUKSO |
| **@feindura** | Fabian Vogelsteller (co-founder) |
| **@marjoriehernandez** | Marjorie Hernandez (co-founder) |

### Luksoverse Community

- **Community node guide:** https://docs.luksoverse.io
- Maintained by community members; comprehensive validator setup guides
- Also provides Grafana monitoring templates, explorer automation scripts

---

## Ecosystem Stats

*As of early 2026 (from lukso.network homepage):*

| Metric | Value |
|---|---|
| **Universal Profiles created** | 36,000+ |
| **Total LYX Supply** | 42,000,000 |
| **Active Validators** | 155,000+ |
| **Chain ID** | 42 |
| **Genesis Validators** | 10,336 |
| **Genesis Participation Rate** | ~98.5% |

### Key Milestones

| Date | Milestone |
|---|---|
| **2017** | LUKSO founded by Fabian Vogelsteller & Marjorie Hernandez |
| **2020** | LUKSO Whitepaper released |
| **2020** | Reversible ICO (rICO) conducted on Ethereum |
| **2021** | L14 Testnet launched |
| **2022** | L15 Testnet (PoS integration) |
| **Apr 20, 2023** | Genesis Validator Deposit Contract launched on Ethereum |
| **May 23, 2023** | **LUKSO Mainnet launched** — 10,336 Genesis Validators |
| **Jun 23, 2023** | Discovery month ended |
| **Jun 28, 2023** | Shapella fork — automatic staking withdrawals enabled |
| **Jul 4, 2023** | LYXe → LYX migration bridge opened |
| **Sep 2023** | Dappnode partnership announced |
| **2024** | The Grid launched on Universal Everything |
| **May–Jul 2024** | Wave 1 Open Grants |
| **Sep 2024** | Community Grants (Gitcoin quadratic funding) |
| **Jan–Mar 2025** | Refraction x LUKSO Grants |
| **Feb–Jun 2025** | Wave 2 — Hack The Grid (Gitcoin partnership) |

---

## Notable Links Quick Reference

```
MAINNET RPC:     https://42.rpc.thirdweb.com
BLOCK EXPLORER:  https://explorer.lukso.network
CONSENSUS:       https://explorer.consensus.mainnet.lukso.network
LAUNCHPAD:       https://deposit.mainnet.lukso.network
CHECKPOINTS:     https://checkpoints.mainnet.lukso.network
MIGRATION:       https://migrate.lukso.network
TESTNET RPC:     https://rpc.testnet.lukso.network
TESTNET FAUCET:  https://faucet.testnet.lukso.network
DOCS:            https://docs.lukso.tech
IPFS (dev):      https://api.universalprofile.cloud/ipfs
GRAPHQL:         https://envio.lukso-mainnet.universal.tech/v1/graphql
DISCORD:         https://discord.com/invite/lukso
GITHUB:          https://github.com/lukso-network
GRANTS:          https://lukso.network/developer-grants
UP BROWSER:      https://universaleverything.io
DEX:             https://universalswaps.io
STAKING:         https://stakingverse.io
TWITTER:         https://twitter.com/lukso_io
MEDIUM:          https://medium.com/lukso
```

---

## LSP Standards Reference (Quick Look-up)

| LSP | Replaces / Analogous to | Key Feature |
|---|---|---|
| LSP0 (ERC725Account) | EOA wallet | Smart contract account = Universal Profile |
| LSP1 (Universal Receiver) | N/A | On-chain notifications/hooks |
| LSP2 (ERC725Y JSON Schema) | N/A | Structured metadata encoding |
| LSP3 (Profile Metadata) | N/A | name, avatar, bio, links on-chain |
| LSP4 (Digital Asset Metadata) | ERC-721 tokenURI | Richer token/NFT metadata |
| LSP6 (Key Manager) | Multisig | Granular permissions for controllers |
| LSP7 (Digital Asset) | ERC-20 | Fungible tokens with notifications |
| LSP8 (Identifiable Digital Asset) | ERC-721 | NFT 2.0 with extensible metadata |
| LSP17 (Contract Extension) | Upgrade patterns | Post-deploy extensibility |
| LSP25 (Execute Relay Call) | Meta-tx / EIP-2771 | Gasless execution / relayer |
| LSP26 (Follower System) | Social graph | On-chain follow/unfollow |

---

*Reference file for the LUKSO Expert skill. Cross-reference with: `lsp-standards.md`, `universal-profiles.md`, `dev-cookbook.md`*

### references/lsp-standards.md

# LUKSO LSP Standards — Complete Reference

> **Purpose:** Comprehensive reference for AI agents building on LUKSO. Covers all LSP standards (LSP0–LSP26+) with practical implementation details, interface IDs, data keys, deployed contract addresses, code examples, and common pitfalls.  
> **Last updated:** February 2026  
> **Chain:** LUKSO Mainnet (Chain ID: 42, currency: LYX)  
> **Block explorer:** https://explorer.lukso.network  
> **RPC:** https://42.rpc.thirdweb.com

---

## Table of Contents

| LSP | Name | Category |
|-----|------|----------|
| [LSP0](#lsp0---erc725account) | ERC725Account | Account |
| [LSP1](#lsp1---universal-receiver) | Universal Receiver | Account |
| [LSP2](#lsp2---erc725y-json-schema) | ERC725Y JSON Schema | Metadata |
| [LSP3](#lsp3---profile-metadata) | Profile Metadata | Metadata |
| [LSP4](#lsp4---digital-asset-metadata) | Digital Asset Metadata | Metadata |
| [LSP5](#lsp5---received-assets) | Received Assets | Metadata |
| [LSP6](#lsp6---key-manager) | Key Manager | Access Control |
| [LSP7](#lsp7---digital-asset-fungible) | Digital Asset (Fungible) | Token |
| [LSP8](#lsp8---identifiable-digital-asset-nft) | Identifiable Digital Asset (NFT) | Token |
| [LSP9](#lsp9---vault) | Vault | Account |
| [LSP10](#lsp10---received-vaults) | Received Vaults | Metadata |
| [LSP11](#lsp11---basic-social-recovery) | Basic Social Recovery | Security |
| [LSP12](#lsp12---issued-assets) | Issued Assets | Metadata |
| [LSP14](#lsp14---ownable2step) | Ownable2Step | Ownership |
| [LSP16](#lsp16---universal-factory) | Universal Factory | Deployment |
| [LSP17](#lsp17---contract-extension) | Contract Extension | Extensibility |
| [LSP19](#lsp19---beacon-proxy) | Beacon Proxy | Deployment |
| [LSP20](#lsp20---call-verification) | Call Verification | Access Control |
| [LSP23](#lsp23---linked-contracts-factory) | Linked Contracts Factory | Deployment |
| [LSP25](#lsp25---execute-relay-call) | Execute Relay Call | Meta-Transactions |
| [LSP26](#lsp26---follower-system) | Follower System | Social |

---

## Quick Reference: Interface IDs

```
ERC165:                       0x01ffc9a7
ERC1271:                      0x1626ba7e
ERC725X:                      0x7545acac
ERC725Y:                      0x629aa694
LSP0ERC725Account:            0x24871b3d
LSP1UniversalReceiver:        0x6bb56a14 (approx - check latest)
LSP1UniversalReceiverDelegate: (check @lukso/lsp1delegate-contracts)
LSP6KeyManager:               0x23f34c62
LSP7DigitalAsset:             (check @lukso/lsp7-contracts)
LSP8IdentifiableDigitalAsset: (check @lukso/lsp8-contracts)
LSP9Vault:                    (check @lukso/lsp9-contracts)
LSP11BasicSocialRecovery:     0x049a28f1
LSP14Ownable2Step:            (check @lukso/lsp14-contracts)
LSP17Extendable:              (check @lukso/lsp17contractextension-contracts)
LSP17Extension:               (check @lukso/lsp17contractextension-contracts)
LSP20CallVerification:        (check @lukso/lsp20-contracts)
LSP20CallVerifier:            (check @lukso/lsp20-contracts)
LSP25ExecuteRelayCall:        0x5ac79908
LSP26FollowerSystem:          (check @lukso/lsp26-contracts)
```

**To get exact interface IDs at runtime (JS/TS):**
```typescript
import { INTERFACE_IDS } from '@lukso/lsp-smart-contracts';
console.log(INTERFACE_IDS.LSP0ERC725Account);  // '0x24871b3d'
console.log(INTERFACE_IDS.LSP6KeyManager);     // '0x23f34c62'
```

---

## Quick Reference: Deployed Contract Addresses (LUKSO Mainnet)

| Contract | Address |
|----------|---------|
| LSP16 Universal Factory | `0x1600000000000000000000000000000000000000` |
| LSP23 Linked Contracts Factory | `0x2300000A84D25dF63081feAa37ba6b62C4c89a30` |
| LSP26 Follower System | `0xf01103E5a9909Fc0DBe8166dA7085e0285daDDcA` |
| Nick Factory (deterministic deployer) | `0x4e59b44847b379578588920cA78FbF26c0B4956C` |

Universal Profile and Key Manager are deployed per-user — not singleton contracts.

---

---

# LSP0 - ERC725Account

**Status:** Draft  
**Interface ID:** `0x24871b3d`  
**Requires:** ERC165, ERC725X, ERC725Y, ERC1271, LSP1, LSP2, LSP14, LSP17, LSP20

## Purpose

LSP0 is the **Universal Profile** — a smart contract account that serves as a blockchain identity for humans, organizations, machines, or other smart contracts. It replaces EOAs (Externally Owned Accounts) with a flexible, extensible smart contract account.

Think of it as: *a digital passport that can hold assets, verify signatures, execute transactions, be extended with new functions, and react to incoming tokens/notifications.*

## Key Features

- **ERC725X** — Generic execution (CALL, STATICCALL, DELEGATECALL, CREATE, CREATE2)
- **ERC725Y** — Key-value data store (profile info, permissions, received assets, etc.)
- **ERC1271** — Signature verification (can sign on behalf of the account)
- **LSP1** — Universal Receiver (reacts to incoming tokens/vault transfers)
- **LSP14** — 2-step ownership transfer
- **LSP17** — Contract extensions (add new functions post-deployment via fallback)
- **LSP20** — Call verification (allows non-owner calls if owner approves)

## Key Interface / Functions

```solidity
interface ILSP0 {
    // ERC725X
    function execute(uint256 operationType, address target, uint256 value, bytes memory data) 
        external payable returns (bytes memory);
    function executeBatch(uint256[] memory operationsType, address[] memory targets, 
        uint256[] memory values, bytes[] memory datas) 
        external payable returns (bytes[] memory);

    // ERC725Y
    function getData(bytes32 dataKey) external view returns (bytes memory);
    function getDataBatch(bytes32[] memory dataKeys) external view returns (bytes[] memory);
    function setData(bytes32 dataKey, bytes memory dataValue) external payable;
    function setDataBatch(bytes32[] memory dataKeys, bytes[] memory dataValues) external payable;

    // ERC1271
    function isValidSignature(bytes32 hash, bytes memory signature) 
        external view returns (bytes4);

    // LSP1
    function universalReceiver(bytes32 typeId, bytes memory receivedData) 
        external payable returns (bytes memory);

    // LSP14
    function owner() external view returns (address);
    function pendingOwner() external view returns (address);
    function transferOwnership(address newPendingOwner) external;
    function acceptOwnership() external;
    function renounceOwnership() external;

    // LSP0 specific
    function batchCalls(bytes[] calldata functionCalls) 
        external returns (bytes[] memory results);

    // Payable hooks
    receive() external payable;
    fallback() external payable;
}
```

### ERC725X Operation Types

```solidity
// Operation types for execute()
uint256 constant CALL         = 0;  // Regular CALL
uint256 constant CREATE       = 1;  // Deploy new contract
uint256 constant CREATE2      = 2;  // Deploy with deterministic address
uint256 constant STATICCALL   = 3;  // Read-only call
uint256 constant DELEGATECALL = 4;  // Dangerous - execute in own context
```

## ERC725Y Data Keys (LSP0-specific)

```json
// Universal Receiver Delegate (global - catches all typeIds)
{
  "name": "LSP1UniversalReceiverDelegate",
  "key": "0x0cfc51aec37c55a4d0b1a65c6255c4bf2fbdf6277f3cc0730c45b828b6db8b47",
  "keyType": "Singleton",
  "valueType": "address"
}

// Universal Receiver Delegate (per typeId)
{
  "name": "LSP1UniversalReceiverDelegate:<bytes32>",
  "key": "0x0cfc51aec37c55a4d0b10000<bytes32>",  // first 20 bytes of typeId
  "keyType": "Mapping",
  "valueType": "address"
}

// LSP17 Extension for function selector
{
  "name": "LSP17Extension:<bytes4>",
  "key": "0xcee78b4094da860110960000<bytes4>",
  "keyType": "Mapping",
  "valueType": "(address, bytes1)"  // address + bool (forward value)
}
```

## LSP1 Type IDs (for value receive notifications)

```
keccak256('LSP0ValueReceived') = 0x9c4705229491d365fb5434052e12a386d6771d976bea61070a8c694e8affea3d
keccak256('LSP0OwnershipTransferStarted') = 0xe17117c9d2665d1dbeb479ed8058bbebde3c50ac50e2e65619f60006caac6926
keccak256('LSP0OwnershipTransferred_SenderNotification') = 0xa4e59c931d14f7c8a7a35027f92ee40b5f2886b9fdcdb78f30bc5ecce5a2f814
keccak256('LSP0OwnershipTransferred_RecipientNotification') = 0xceca317f109c43507871523e82dc2a3cc64dfa18f12da0b6db14f6e23f995538
```

## Code Examples

### Read profile data
```javascript
import { ERC725 } from '@erc725/erc725.js';
import LSP3Schema from '@erc725/erc725.js/schemas/LSP3ProfileMetadata.json';

const erc725 = new ERC725(LSP3Schema, upAddress, 'https://42.rpc.thirdweb.com');
const profile = await erc725.fetchData('LSP3Profile');
```

### Execute a call from a UP (via ethers.js)
```javascript
const up = new ethers.Contract(upAddress, LSP0ABI, signer);

// Send LYX to another address
await up.execute(
  0,           // operationType = CALL
  recipient,   // target address
  ethers.parseEther("1.0"),  // value
  "0x"         // calldata
);

// Call a function on another contract
const calldata = myContract.interface.encodeFunctionData("myFunction", [arg1, arg2]);
await up.execute(0, myContractAddress, 0, calldata);
```

### Set data on the UP
```javascript
import { ERC725 } from '@erc725/erc725.js';

const encodedKey = ERC725.encodeKeyName('LSP3Profile');
await up.setData(encodedKey, encodedValue);
```

### Extend the UP with a new function
```javascript
// 1. Deploy an extension contract that implements the new function
// 2. Store the extension address in the UP's data store
const functionSelector = '0xdeadbeef';  // selector of new function
const extensionKey = `0xcee78b4094da860110960000${functionSelector.slice(2)}`;
await up.setData(extensionKey, extensionContractAddress);
// Now calling myFunction() on the UP will be forwarded to the extension
```

## Gotchas & Common Mistakes

1. **Owner vs KeyManager**: In production, the UP's `owner()` is typically the LSP6 KeyManager, NOT an EOA. Direct calls to `setData`, `execute` etc. must go through the KeyManager.

2. **LSP20 Call Verification**: If the owner is a KeyManager, any address can call UP functions directly — the KeyManager's `lsp20VerifyCall` is invoked automatically. Don't assume only the KM can call the UP.

3. **batchCalls() is NOT payable**: Can't send ETH with batchCalls. Use executeBatch for value transfers.

4. **Extension fallback**: The `fallback()` function handles unknown selectors. If a function doesn't exist on the UP, it checks `LSP17Extension:<selector>` in storage. If no extension found, reverts (except for `0x00000000` selector which passes).

5. **Value forwarding to extensions**: You must store 21 bytes (address + `0x01`) under the LSP17Extension key to forward ETH value to an extension. 20 bytes = no value forwarding.

6. **typeId trimming in URD**: When using `LSP1UniversalReceiverDelegate:<bytes32>`, only the first 20 bytes of the typeId are used as the key. Unique parts of typeIds must be in the first 20 bytes.

7. **2-step ownership**: `transferOwnership()` only sets the pending owner. The new owner must call `acceptOwnership()` to complete the transfer.

---

# LSP1 - Universal Receiver

**Status:** Draft  
**Interface ID:** `0x6bb56a14`  
**Requires:** ERC165

## Purpose

LSP1 defines a standardized way for smart contracts to **receive notifications** about events — token transfers, vault transfers, following events, etc. The `universalReceiver(bytes32 typeId, bytes data)` function acts like a universal hook that any contract can implement to react to any type of notification.

Think of it as: *a smart webhook that lets your contract be notified and react to anything happening in the ecosystem.*

## Key Interfaces

```solidity
// ILSP1 - The receiver interface
interface ILSP1UniversalReceiver {
    event UniversalReceiver(
        address indexed from,
        uint256 indexed value,
        bytes32 indexed typeId,
        bytes receivedData,
        bytes returnedValue
    );

    function universalReceiver(bytes32 typeId, bytes memory receivedData) 
        external payable returns (bytes memory);
}

// ILSP1Delegate - The delegate interface (contracts that handle specific typeIds)
interface ILSP1UniversalReceiverDelegate {
    function universalReceiverDelegate(
        address caller,      // the address that called universalReceiver
        uint256 value,       // value sent with the call
        bytes32 typeId,
        bytes memory receivedData
    ) external returns (bytes memory);
}
```

## How Delegation Works

An LSP0 account can delegate `universalReceiver` calls to handler contracts:

```
Caller → UP.universalReceiver(typeId, data)
    → UP checks: LSP1UniversalReceiverDelegate (global handler)
    → UP checks: LSP1UniversalReceiverDelegate:<typeId> (per-typeId handler)  
    → Both delegates get called if they exist
    → UniversalReceiver event is emitted
```

## Common typeIds

```
// LSP7 token transfers
keccak256('LSP7Tokens_RecipientNotification') = 0x20804611b3e2ea21c480dc465142210acf4a2485947541770ec1fb87dee4a55c
keccak256('LSP7Tokens_SenderNotification')    = 0x429ac7a06903dbc9c13dfcb3c9d11df8194581fa047c96d7a4171fc7402958ea

// LSP8 NFT transfers
keccak256('LSP8Tokens_RecipientNotification') = 0xb23eae7a994373421bf4f29f7206d7ded2d97af07b405eb6769bbfb0bbd1b9da
keccak256('LSP8Tokens_SenderNotification')    = 0x5b84d9550adb7000df7bee717735ecd3af48ea3f66c6886d52e8227548fb1b60

// LSP9 Vault transfers
keccak256('LSP9OwnershipTransferStarted')     = 0xaefd43f45fed1bcd8992f23c803b6f4ec45cf6b62b0d5d4a7c9f9f put context

// LSP14 ownership
// LSP26 follow/unfollow
keccak256('LSP26FollowerSystem_FollowNotification')   = 0x71e02f9f05bcd5816ec4f3134aa2e5a916669537ec6c77fe66ea595fabc2d51a
keccak256('LSP26FollowerSystem_UnfollowNotification') = 0x9d3c0b4012b69658977b099bdaa51eff0f0460f421fba96d15669506c00d1c4f
```

## Code Examples

### Implementing a Universal Receiver Delegate
```solidity
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

import {LSP1UniversalReceiverDelegateUP} from "@lukso/lsp1delegate-contracts/contracts/LSP1UniversalReceiverDelegateUP.sol";

// The default LUKSO URD handles LSP7/LSP8 token bookkeeping automatically
// For custom logic, implement ILSP1UniversalReceiverDelegate:

contract MyCustomURD {
    function universalReceiverDelegate(
        address caller,
        uint256 value,
        bytes32 typeId,
        bytes memory data
    ) external returns (bytes memory) {
        // Custom logic based on typeId
        if (typeId == keccak256("LSP7Tokens_RecipientNotification")) {
            // Token received - do something
        }
        return "";
    }
}
```

### Register a URD on a Universal Profile
```javascript
// Set the global URD address
const URD_KEY = '0x0cfc51aec37c55a4d0b1a65c6255c4bf2fbdf6277f3cc0730c45b828b6db8b47';
await up.setData(URD_KEY, urdContractAddress);
```

## Gotchas & Common Mistakes

1. **URD must implement ERC165**: If the address stored as the URD doesn't implement `ILSP1UniversalReceiverDelegate` interface ID via `supportsInterface`, the call is silently skipped.

2. **URD failures don't revert transfers**: The LSP7/LSP8 transfer doesn't revert if the URD call fails. Token transfers are safe even if the receiver's URD reverts.

3. **Both URDs get called**: If there's both a global URD and a typeId-specific URD, BOTH are called. Design accordingly.

4. **typeId is bytes32 (keccak256 hash)**: Not a string. Always hash your typeId strings.

5. **Don't block in URD**: A URD that always reverts will block token receipt for that typeId. Test carefully.

---

# LSP2 - ERC725Y JSON Schema

**Status:** Draft  
**No interface ID** (it's a schema standard, not a contract)

## Purpose

LSP2 defines a **naming and encoding convention** for ERC725Y key-value data. It specifies how to construct `bytes32` data keys from human-readable names, and how to encode/decode values.

Think of it as: *the naming convention and ABI for the ERC725Y key-value store.*

## Key Types

### Singleton
```
key = keccak256("KeyName")

Example:
"LSP3Profile" → keccak256("LSP3Profile")
             → 0x5ef83ad9559033e6e941db7d7c495acdce616347d28e90c7ce47cbfcfcad3bc5
```

### Array
```
// Array length key (how many items)
key = keccak256("KeyName[]")

// Array element key (item at index i)  
key = keccak256("KeyName[]")[0..16] + index_as_uint128

Example: "LSP5ReceivedAssets[]"
Length key: 0x6460ee3c0aac563ccbf76d6e1d07bada78e3a9514e6382b736ed3f478ab7b90b
Element[0]: 0x6460ee3c0aac563ccbf76d6e1d07bada00000000000000000000000000000000
Element[1]: 0x6460ee3c0aac563ccbf76d6e1d07bada00000000000000000000000000000001
```

### Mapping
```
key = keccak256("FirstWord")[:10] + 0x0000 + keccak256("SecondWord")[:20]

Example: "LSP5ReceivedAssetsMap:<address>"
key = keccak256("LSP5ReceivedAssetsMap")[:10] + 0x0000 + <address padded to 20 bytes>
    = 0x812c4334633eb816c80d0000<address>
```

### MappingWithGrouping
```
key = keccak256("FirstWord")[:6] + keccak256("SecondWord")[:4] + 0x0000 + keccak256("ThirdWord")[:20]

Example: "AddressPermissions:Permissions:<address>"
key = 0x4b80742de2bf82acb3630000<address>
```

### Bytes[CompactBytesArray]
```
A dynamic array where each element is prefixed with its 2-byte length.
Format: <length_1><element_1><length_2><element_2>...

Example (two 20-byte addresses):
0x0014<address1>0014<address2>
```

## Value Types

| valueType | Encoding |
|-----------|----------|
| `address` | 20 bytes, right-padded to 32 |
| `uint256` | 32 bytes big-endian |
| `bytes32` | 32 bytes |
| `bytes4`  | 4 bytes, right-padded |
| `bool`    | 1 byte (0x00 = false, 0x01 = true) |
| `string`  | UTF-8 encoded bytes |
| `bytes`   | raw bytes |
| `BitArray`| bytes32 where each bit = one permission |
| `VerifiableURI` | JSONURL encoded: `<hashFunction><hash><url>` |
| `JSONURL` (legacy) | `<hashFunction><hash><url>` |

## VerifiableURI Encoding (JSONURL)

Used for off-chain JSON data (profile metadata, token metadata, etc.):

```
Format: 0x<verificationMethodId><hash><url>

verificationMethodId:
  0x6f357c6a = keccak256 hash method

Example:
0x6f357c6a<32-byte keccak256 hash of JSON><utf8 url bytes>
```

## Code Examples

```javascript
import { ERC725 } from '@erc725/erc725.js';

// Encode a data key
const keyName = 'LSP3Profile';
const encodedKey = ERC725.encodeKeyName(keyName);

// Encode data (JSONURL for off-chain JSON)
const encoded = ERC725.encodeData([{
  keyName: 'LSP3Profile',
  value: {
    json: { ... },
    url: 'ipfs://Qm...'
  }
}], schemas);

// Decode data
const decoded = ERC725.decodeData([{ key, value }], schemas);
```

## Gotchas & Common Mistakes

1. **Mapping key trimming**: The second word of a Mapping key is trimmed to 20 bytes. Unique parts must be in the FIRST 20 bytes. Example: two typeIds that are identical in the first 20 bytes will clash.

2. **Array vs Mapping confusion**: There are two separate keys for arrays — one for the length and one per index. You must update BOTH when adding/removing items.

3. **Case sensitivity**: Key names are case-sensitive. `lsp3Profile` ≠ `LSP3Profile`.

4. **Don't compute keys manually**: Use `@erc725/erc725.js` or `@lukso/lsp-smart-contracts` to encode keys. Manual computation is error-prone.

---

# LSP3 - Profile Metadata

**Status:** Draft  
**No dedicated interface ID** (data schema standard)  
**Supported Standard Key:** `0xeafec4d89fa9619884b600005ef83ad9` (SupportedStandards:LSP3Profile)

## Purpose

LSP3 defines the **data keys and JSON structure** for Universal Profile metadata — name, description, avatar, background, links, tags. It's stored in the UP's ERC725Y key-value store as a `VerifiableURI` pointing to off-chain JSON.

## ERC725Y Data Keys

```json
// The profile metadata (points to off-chain JSON)
{
  "name": "LSP3Profile",
  "key": "0x5ef83ad9559033e6e941db7d7c495acdce616347d28e90c7ce47cbfcfcad3bc5",
  "keyType": "Singleton",
  "valueType": "bytes",
  "valueContent": "VerifiableURI"
}

// Supported standard marker (always set to LSP3 value)
{
  "name": "SupportedStandards:LSP3Profile",
  "key": "0xeafec4d89fa9619884b60000 5ef83ad9559033e6e941db7d7c495acdce616347",
  "valueContent": "0x5ef83ad9"
}
```

## LSP3 JSON Schema

```json
{
  "LSP3Profile": {
    "name": "string",
    "description": "string",
    "links": [
      { "title": "string", "url": "string" }
    ],
    "tags": ["string"],
    "avatar": [
      {
        "width": 1800,
        "height": 1800,
        "url": "ipfs://...",
        "verification": {
          "method": "keccak256(bytes)",
          "data": "0x<hash>"
        }
      }
    ],
    "backgroundImage": [
      { "width": 1800, "height": 1800, "url": "ipfs://...", "verification": {...} }
    ],
    "profileImage": [
      { "width": 400, "height": 400, "url": "ipfs://...", "verification": {...} }
    ]
  }
}
```

## Code Examples

### Read a UP's profile
```javascript
import { ERC725 } from '@erc725/erc725.js';
import LSP3Schema from '@erc725/erc725.js/schemas/LSP3ProfileMetadata.json';

const erc725 = new ERC725(
  LSP3Schema, 
  upAddress, 
  'https://42.rpc.thirdweb.com',
  { ipfsGateway: 'https://api.universalprofile.cloud/ipfs/' }
);

const profile = await erc725.fetchData('LSP3Profile');
console.log(profile.value.LSP3Profile.name);
console.log(profile.value.LSP3Profile.description);
```

### Set a UP's profile metadata
```javascript
// 1. Upload JSON to IPFS
const ipfsHash = await uploadToIPFS(profileJSON);
const ipfsUrl = `ipfs://${ipfsHash}`;

// 2. Encode the data
const encoded = erc725.encodeData([{
  keyName: 'LSP3Profile',
  value: {
    json: profileJSON,
    url: ipfsUrl
  }
}]);

// 3. Write to the UP (via KeyManager if applicable)
await up.setData(encoded.keys[0], encoded.values[0]);
```

## Gotchas & Common Mistakes

1. **Multiple image sizes**: Always provide multiple resolutions for images — apps expect an array and pick the best-fitting size.

2. **IPFS gateway**: The LUKSO gateway `https://api.universalprofile.cloud/ipfs/` is for development only. Use Pinata/Infura for production.

3. **Hash verification**: `VerifiableURI` includes a keccak256 hash of the JSON. If the JSON changes but the hash doesn't, the data is considered corrupt. Always re-encode when updating.

4. **SupportedStandards key**: Required for dApps to identify this as an LSP3 profile. Don't forget to set `SupportedStandards:LSP3Profile`.

---

# LSP4 - Digital Asset Metadata

**Status:** Draft  
**No dedicated interface ID** (data schema, required by LSP7 and LSP8)  
**Supported Standard Key:** `0xeafec4d89fa9619884b600008af7b0248d21e28b` (SupportedStandards:LSP4DigitalAsset)

## Purpose

LSP4 defines the **metadata schema** for digital assets (tokens and NFTs) — name, symbol, type, and metadata URI. Similar to LSP3 but for assets rather than profiles.

## ERC725Y Data Keys

```json
// Token name
{
  "name": "LSP4TokenName",
  "key": "0xdeba1e292f8ba88238e10ab3c7f88bd4be4fac56cad5194b6ecceaf653468af1",
  "keyType": "Singleton",
  "valueType": "string"
}

// Token symbol
{
  "name": "LSP4TokenSymbol",
  "key": "0x2f0a68ab07768e01943a599e73362a0e17a63a72e94dd2e384d2c1d4db932756",
  "keyType": "Singleton",
  "valueType": "string"
}

// Token type (0=Token, 1=NFT, 2=Collection)
{
  "name": "LSP4TokenType",
  "key": "0xe0261fa95db2eb3b5439bd033cda66d56b96f92f243a8228fd87550ed7bdfdb3",
  "keyType": "Singleton",
  "valueType": "uint256"
}

// Asset metadata URI
{
  "name": "LSP4Metadata",
  "key": "0x9afb95cacc9f95858ec44aa8c3b685511002e30ae54415823f406128b85b238e",
  "keyType": "Singleton",
  "valueType": "bytes",
  "valueContent": "VerifiableURI"
}

// List of creators' addresses
{
  "name": "LSP4Creators[]",
  "key": "0x114bd03b3a46d48759680d81ebb2b414fda7d030a7105a851867accf1c2352e7",
  "keyType": "Array",
  "valueType": "address"
}

// Map: creator address → (index, interface ID)
{
  "name": "LSP4CreatorsMap:<address>",
  "key": "0x6de85eaf5d982b4e5da00000<address>",
  "keyType": "Mapping",
  "valueType": "(bytes4,uint128)"
}
```

## Token Types

```javascript
import { LSP4_TOKEN_TYPES } from '@lukso/lsp4-contracts';

// LSP4_TOKEN_TYPES.TOKEN    = 0  (fungible token like ERC20)
// LSP4_TOKEN_TYPES.NFT      = 1  (single NFT like ERC721)
// LSP4_TOKEN_TYPES.COLLECTION = 2  (NFT collection like ERC1155)
```

## LSP4 Metadata JSON Structure

```json
{
  "LSP4Metadata": {
    "name": "My Asset",
    "description": "Description here",
    "links": [{ "title": "Website", "url": "https://..." }],
    "icon": [{ "width": 256, "height": 256, "url": "ipfs://...", "verification": {...} }],
    "images": [[{ "width": 1024, "height": 1024, "url": "ipfs://...", "verification": {...} }]],
    "assets": [{ "url": "ipfs://...", "fileType": "glb", "verification": {...} }],
    "attributes": [
      { "key": "Rarity", "value": "Legendary", "type": "string" }
    ]
  }
}
```

## Code Example

```javascript
// Read token name/symbol
const name = await erc725.getData('LSP4TokenName');
const symbol = await erc725.getData('LSP4TokenSymbol');
const tokenType = await erc725.getData('LSP4TokenType');
// tokenType.value: 0=Token, 1=NFT, 2=Collection
```

## Gotchas

1. **LSP4TokenType is critical**: Marketplaces and wallets use this to differentiate fungible tokens from NFTs. Always set it correctly.

2. **LSP4 vs. ERC20 name/symbol**: LSP4 stores name/symbol in ERC725Y storage (not as `name()` / `symbol()` functions). LSP7 also exposes `name()` and `symbol()` functions for backward compatibility.

---

# LSP5 - Received Assets

**Status:** Draft  
**No dedicated interface ID** (data schema for bookkeeping)

## Purpose

LSP5 defines **ERC725Y data keys** to track which LSP7/LSP8 assets a profile has received. These arrays are automatically maintained by the **LSP1 Universal Receiver Delegate** when tokens are transferred to/from a profile.

Think of it as: *the automatic "portfolio" tracker built into every Universal Profile.*

## ERC725Y Data Keys

```json
// Array of received asset contract addresses
{
  "name": "LSP5ReceivedAssets[]",
  "key": "0x6460ee3c0aac563ccbf76d6e1d07bada78e3a9514e6382b736ed3f478ab7b90b",
  "keyType": "Array",
  "valueType": "address"
}

// Map: asset address → (array index, asset interface ID)
{
  "name": "LSP5ReceivedAssetsMap:<address>",
  "key": "0x812c4334633eb816c80d0000<address>",
  "keyType": "Mapping",
  "valueType": "(bytes4,uint128)"  // interfaceId + index in array
}
```

## How It Works

1. You transfer LSP7/LSP8 tokens to a UP
2. The token contract calls `universalReceiver(typeId, data)` on the recipient UP
3. The UP's URD (Universal Receiver Delegate) handles the `LSP7Tokens_RecipientNotification`
4. The URD automatically writes/removes the asset from `LSP5ReceivedAssets[]`
5. When all tokens are sent away, the asset is removed from the array

## Code Examples

```javascript
// Read all received assets
const receivedAssets = await erc725.getData('LSP5ReceivedAssets[]');
// Returns array of asset contract addresses

// Check if a specific asset is in the list
const assetMap = await erc725.getData({
  keyName: 'LSP5ReceivedAssetsMap:<address>',
  dynamicKeyParts: [assetAddress]
});
// assetMap.value = { interfaceId: '0x...', index: 0 }
```

## Gotchas

1. **Auto-managed by URD**: Don't manually write to `LSP5ReceivedAssets[]`. The URD handles it. Manual writes can corrupt the bookkeeping.

2. **Requires URD**: If the profile has no URD set, `LSP5ReceivedAssets[]` won't be updated automatically. The URD from LUKSO's deployment is `LSP1UniversalReceiverDelegateUP`.

3. **Array compaction**: When an asset is removed, the URD moves the last element to the removed index (swap-and-pop). Don't assume array order is chronological.

4. **ERC20 tokens NOT tracked**: Only LSP7 and LSP8 tokens (which call `universalReceiver`) are tracked. ERC20/ERC721 transfers don't trigger `universalReceiver`.

---

# LSP6 - Key Manager

**Status:** Draft  
**Interface ID:** `0x23f34c62`  
**Requires:** ERC165, ERC1271, LSP2, LSP20, LSP25

## Purpose

LSP6 is the **access control layer** for Universal Profiles. It acts as the owner of the UP and enforces permission-based access for multiple controller addresses (EOAs or contracts).

Think of it as: *the ACL/RBAC system for your smart contract account. Instead of one private key having total control, you can grant fine-grained permissions to multiple parties.*

## Key Concepts

- **Target**: The ERC725Account (UP) controlled by this Key Manager
- **Controllers**: Addresses that have permissions to interact with the UP through the KM
- **Permissions**: BitArray flags stored on the UP's ERC725Y store

## Permission System

Permissions are 32-byte BitArrays stored under `AddressPermissions:Permissions:<address>`.

```
CHANGEOWNER:                  0x0000...0001 (bit 0)
ADDCONTROLLER:                0x0000...0002 (bit 1)
EDITPERMISSIONS:              0x0000...0004 (bit 2)
ADDEXTENSIONS:                0x0000...0008 (bit 3)
CHANGEEXTENSIONS:             0x0000...0010 (bit 4)
ADDUNIVERSALRECEIVERDELEGATE: 0x0000...0020 (bit 5)
CHANGEUNIVERSALRECEIVERDELEGATE: 0x0000...0040 (bit 6)
REENTRANCY:                   0x0000...0080 (bit 7)
SUPER_TRANSFERVALUE:          0x0000...0100 (bit 8)
TRANSFERVALUE:                0x0000...0200 (bit 9)
SUPER_CALL:                   0x0000...0400 (bit 10)
CALL:                         0x0000...0800 (bit 11)
SUPER_STATICCALL:             0x0000...1000 (bit 12)
STATICCALL:                   0x0000...2000 (bit 13)
SUPER_DELEGATECALL:           0x0000...4000 (bit 14)
DELEGATECALL:                 0x0000...8000 (bit 15)
DEPLOY:                       0x0001...0000 (bit 16)
SUPER_SETDATA:                0x0002...0000 (bit 17)
SETDATA:                      0x0004...0000 (bit 18)
ENCRYPT:                      0x0008...0000 (bit 19)
DECRYPT:                      0x0010...0000 (bit 20)
SIGN:                         0x0020...0000 (bit 21)
EXECUTE_RELAY_CALL:           0x0040...0000 (bit 22)

// All permissions (admin):
ALL_PERMISSIONS: 0x0000000000000000000000000000000000000000000000000000000000007fff
// (in practice includes all defined bits)
```

### SUPER_ vs. non-SUPER permissions

- `SUPER_CALL`: Can call ANY address, ANY function — no restrictions
- `CALL`: Can only call addresses/functions allowed in `AddressPermissions:AllowedCalls:<address>`
- Same pattern applies to `SUPER_TRANSFERVALUE`, `SUPER_STATICCALL`, `SUPER_DELEGATECALL`, `SUPER_SETDATA`

## ERC725Y Data Keys (stored on the UP)

```json
// List of all controller addresses
{
  "name": "AddressPermissions[]",
  "key": "0xdf30dba06db6a30e65354d9a64c609861f089545ca58c6b4dbe31a5f338cb0e3",
  "keyType": "Array",
  "valueType": "address"
}

// Permissions for a specific controller
{
  "name": "AddressPermissions:Permissions:<address>",
  "key": "0x4b80742de2bf82acb3630000<address>",
  "keyType": "MappingWithGrouping",
  "valueType": "bytes32"  // BitArray
}

// Allowed calls for a specific controller
{
  "name": "AddressPermissions:AllowedCalls:<address>",
  "key": "0x4b80742de2bf393a64c70000<address>",
  "keyType": "MappingWithGrouping",
  "valueType": "(bytes4,address,bytes4,bytes4)[CompactBytesArray]"
  // Each 32-byte tuple: restrictionOp + allowedAddress + allowedInterfaceId + allowedFunction
}

// Allowed ERC725Y data keys for a specific controller
{
  "name": "AddressPermissions:AllowedERC725YDataKeys:<address>",
  "key": "0x4b80742de2bf866c29110000<address>",
  "keyType": "MappingWithGrouping",
  "valueType": "bytes[CompactBytesArray]"
}
```

## Key Interface

```solidity
interface ILSP6 {
    event PermissionsVerified(
        address indexed signer, 
        uint256 indexed value, 
        bytes4 indexed selector
    );

    function target() external view returns (address);
    
    // Direct execution
    function execute(bytes calldata payload) external payable returns (bytes memory);
    function executeBatch(uint256[] calldata values, bytes[] calldata payloads) 
        external payable returns (bytes[] memory);
    
    // Meta-transactions (LSP25)
    function executeRelayCall(bytes memory signature, uint256 nonce, 
        uint256 validityTimestamps, bytes memory payload) 
        external payable returns (bytes memory);
    function executeRelayCallBatch(bytes[] memory signatures, uint256[] memory nonces,
        uint256[] memory validityTimestamps, uint256[] memory values, bytes[] memory payloads)
        external payable returns (bytes[] memory);
    
    // LSP20 verification hooks
    function lsp20VerifyCall(address caller, uint256 value, bytes memory receivedCalldata) 
        external returns (bytes4);
    function lsp20VerifyCallResult(bytes32 callHash, bytes memory callResult) 
        external returns (bytes4);
    
    // Nonces (LSP25)
    function getNonce(address signer, uint128 channel) external view returns (uint256);
    
    // ERC1271
    function isValidSignature(bytes32 hash, bytes memory signature) 
        external view returns (bytes4);
}
```

## Code Examples

### Grant permissions to a controller
```javascript
import { ERC725 } from '@erc725/erc725.js';
import { PERMISSIONS } from '@lukso/lsp6-contracts';

const controllerAddress = '0x...';

// Grant CALL + TRANSFERVALUE permissions
const permissionValue = PERMISSIONS.CALL | PERMISSIONS.TRANSFERVALUE;

const encodedData = erc725.encodeData([
  {
    keyName: 'AddressPermissions:Permissions:<address>',
    dynamicKeyParts: [controllerAddress],
    value: permissionValue.toString(16).padStart(64, '0')
  },
  {
    keyName: 'AddressPermissions[]',
    value: [controllerAddress]  // adds to array
  }
]);

// Execute via the KeyManager
const payload = up.interface.encodeFunctionData('setDataBatch', [
  encodedData.keys, encodedData.values
]);
await keyManager.execute(payload);
```

### Execute through the KeyManager
```javascript
const km = new ethers.Contract(keyManagerAddress, LSP6ABI, signer);

// Execute a call through the KM → UP
const callPayload = up.interface.encodeFunctionData('execute', [
  0,          // CALL operation
  targetAddr,
  ethers.parseEther('0.1'),
  '0x'
]);
await km.execute(callPayload);
```

### Set allowed calls restriction
```javascript
// Allow controller to only call a specific function on a specific contract
import { encodeAllowedCalls } from '@lukso/lsp6-contracts'; // (utility if available)

// Manual encoding: 0x0020 + [4-byte restrict op] + [20-byte address] + [4-byte interfaceId] + [4-byte selector]
const allowedCalls = 
  '0x0020' +                    // 32 bytes total
  '00000002' +                  // callType: CALL
  contractAddress.slice(2) +    // 20 bytes
  'ffffffff' +                  // any interfaceId
  functionSelector.slice(2);    // specific function selector
```

## Gotchas & Common Mistakes

1. **Executing via KM vs. directly**: Always call `keyManager.execute(payload)` where `payload` is the ABI-encoded call to the UP. Don't call the UP directly unless you're the KM or the UP's LSP20 allows it.

2. **SUPER_ permissions bypass restrictions**: `SUPER_CALL` ignores `AllowedCalls`. Only use SUPER_ permissions for fully trusted parties (or the account owner itself).

3. **DELEGATECALL is dangerous**: Granting `DELEGATECALL` lets controllers execute arbitrary code in the UP's context. Only grant to audited contracts.

4. **AllowedCalls empty = blocked**: Setting `AllowedCalls` to empty bytes blocks the controller entirely even if they have CALL permission. Only set `AllowedCalls` if you want to restrict. If left unset, CALL is unrestricted (but SUPER_CALL would still bypass).

5. **REENTRANCY permission**: Required for a controller to re-enter the KM during execution. Without it, re-entrant calls will revert.

6. **Permissions stored on UP, not KM**: Upgrading the Key Manager doesn't lose permissions — they're in the UP's ERC725Y store.

7. **AddressPermissions[] is optional**: You don't have to add a controller to the `AddressPermissions[]` array to give them permissions. The array is informational (for UIs). The actual permissions are in `AddressPermissions:Permissions:<address>`.

8. **EXECUTE_RELAY_CALL permission**: Controllers who will submit relay calls need this permission explicitly.

---

# LSP7 - Digital Asset (Fungible)

**Status:** Draft  
**Interface ID:** See `INTERFACE_IDS.LSP7DigitalAsset` from `@lukso/lsp-smart-contracts`  
**Requires:** ERC165, LSP4

## Purpose

LSP7 is the **fungible token standard** for LUKSO — analogous to ERC20, but with:
- Universal Receiver notifications (sender and receiver are notified)
- Built-in ERC725Y metadata (LSP4)
- `force` parameter to prevent accidental sends to contracts
- Operator system (like ERC20 approve/allowance but cleaner)

## Key Interface

```solidity
interface ILSP7 {
    // Events
    event Transfer(address indexed operator, address indexed from, address indexed to, 
        uint256 amount, bool force, bytes data);
    event OperatorAuthorizationChanged(address indexed operator, address indexed tokenOwner, 
        uint256 amount, bytes operatorNotificationData);
    event OperatorRevoked(address indexed operator, address indexed tokenOwner, 
        bool notified, bytes operatorNotificationData);

    // Queries
    function totalSupply() external view returns (uint256);
    function balanceOf(address tokenOwner) external view returns (uint256);
    function authorizedAmountFor(address operator, address tokenOwner) 
        external view returns (uint256);
    function getOperatorsOf(address tokenOwner) external view returns (address[] memory);

    // Transfers
    function transfer(address from, address to, uint256 amount, bool force, bytes memory data) 
        external;
    function transferBatch(address[] memory from, address[] memory to, uint256[] memory amount, 
        bool[] memory force, bytes[] memory data) external;

    // Operators
    function authorizeOperator(address operator, uint256 amount, bytes memory operatorNotificationData) 
        external;
    function revokeOperator(address operator, bool notify, bytes memory operatorNotificationData) 
        external;
    function increaseAllowance(address operator, uint256 addedAmount, bytes memory operatorNotificationData) 
        external;
    function decreaseAllowance(address operator, uint256 subtractedAmount, bytes memory operatorNotificationData) 
        external;

    // Metadata (LSP4)
    function name() external view returns (string memory);
    function symbol() external view returns (string memory);
    function decimals() external view returns (uint8);
}
```

## Universal Receiver Type IDs

```
// Sent to the RECIPIENT
keccak256('LSP7Tokens_RecipientNotification') 
= 0x20804611b3e2ea21c480dc465142210acf4a2485947541770ec1fb87dee4a55c

// Sent to the SENDER
keccak256('LSP7Tokens_SenderNotification')    
= 0x429ac7a06903dbc9c13dfcb3c9d11df8194581fa047c96d7a4171fc7402958ea

// Sent to the OPERATOR
keccak256('LSP7Tokens_OperatorNotification')  
= 0x386072cc5a58e61263b434c722602eb4ae4ab8ee20f9af44b65a6a33e0efe5ac
```

## Code Examples

### Transfer tokens
```javascript
const lsp7 = new ethers.Contract(tokenAddress, LSP7ABI, signer);

// Transfer 100 tokens
await lsp7.transfer(
  fromAddress,
  toAddress, 
  ethers.parseUnits('100', 18),  // amount
  true,    // force: true = allow sending to EOAs and contracts without URD
  '0x'     // data
);
```

### Authorize an operator (like ERC20 approve)
```javascript
await lsp7.authorizeOperator(
  operatorAddress,
  ethers.parseUnits('1000', 18),  // max amount
  '0x'  // notification data
);
```

### Deploy an LSP7 token
```solidity
// Solidity example
import "@lukso/lsp7-contracts/contracts/LSP7DigitalAsset.sol";

contract MyToken is LSP7DigitalAsset {
    constructor(
        string memory name_,
        string memory symbol_,
        address newOwner,
        uint256 lsp4TokenType_,  // 0 = TOKEN
        bool isNonDivisible_     // false = 18 decimals, true = 0 decimals
    ) LSP7DigitalAsset(name_, symbol_, newOwner, lsp4TokenType_, isNonDivisible_) {
        // Mint initial supply to owner
        _mint(newOwner, 1_000_000 * 10**18, true, "");
    }
}
```

## Gotchas & Common Mistakes

1. **`force` parameter**: If `force = false` and the recipient is a contract without `universalReceiver`, the transfer **reverts**. Use `force = true` for sending to EOAs or unknown contracts. Use `force = false` to ensure only LSP1-aware contracts receive tokens.

2. **transfer() takes `from` not `msg.sender`**: Unlike ERC20's `transfer(to, amount)`, LSP7 requires `transfer(from, to, amount, force, data)`. Operators specify the `from` address.

3. **Operator vs. ERC20 allowance**: LSP7 operators don't have unlimited approval by default — you specify the exact authorized amount. Use `authorizeOperator` not `approve`.

4. **Decimals**: LSP7 uses `decimals()` function (like ERC20). By default 18. `isNonDivisible = true` sets decimals to 0.

5. **Backward compat interface IDs**: Old LSP7 deployments (v0.12.0, v0.14.0) have different interface IDs. Check `INTERFACE_ID_LSP7_V0_12_0` and `INTERFACE_ID_LSP7_V0_14_0` for compatibility with old tokens.

6. **URD failures don't revert transfers**: The transfer always completes even if the recipient's URD throws.

---

# LSP8 - Identifiable Digital Asset (NFT)

**Status:** Draft  
**Interface ID:** See `INTERFACE_IDS.LSP8IdentifiableDigitalAsset` from `@lukso/lsp-smart-contracts`  
**Requires:** ERC165, LSP4

## Purpose

LSP8 is the **NFT standard** for LUKSO — analogous to ERC721/ERC1155, but with:
- Flexible tokenId formats (uint256, address, bytes32, hash, etc.)
- Per-token metadata via ERC725Y
- Universal Receiver notifications
- Operator system

## Token ID Formats

```javascript
import { LSP8_TOKEN_ID_FORMAT } from '@lukso/lsp8-contracts';

// LSP8_TOKEN_ID_FORMAT:
// NUMBER   = 0  (uint256 token ID, padded to bytes32)
// STRING   = 1  (UTF-8 string, hashed to bytes32)
// ADDRESS  = 2  (Ethereum address, padded to bytes32)
// UNIQUE_ID = 3 (custom unique 32-byte ID)
// HASH     = 4  (keccak256 hash)
// MIXED_DEFAULT_NUMBER = 100  (fallback to NUMBER)
```

## Key Interface

```solidity
interface ILSP8 {
    // Events
    event Transfer(address indexed operator, address indexed from, address indexed to, 
        bytes32 indexed tokenId, bool force, bytes data);
    event OperatorAuthorizationChanged(address indexed operator, address indexed tokenOwner, 
        bytes32 indexed tokenId, bytes operatorNotificationData);
    event OperatorRevoked(address indexed operator, address indexed tokenOwner, 
        bytes32 indexed tokenId, bool notified, bytes operatorNotificationData);
    event TokenIdDataChanged(bytes32 indexed tokenId, bytes32 indexed dataKey, bytes dataValue);

    // Queries
    function totalSupply() external view returns (uint256);
    function balanceOf(address tokenOwner) external view returns (uint256);
    function tokenOwnerOf(bytes32 tokenId) external view returns (address);
    function tokenIdsOf(address tokenOwner) external view returns (bytes32[] memory);
    function isOperatorFor(address operator, bytes32 tokenId) external view returns (bool);
    function getOperatorsOf(bytes32 tokenId) external view returns (address[] memory);

    // Transfers
    function transfer(address from, address to, bytes32 tokenId, bool force, bytes memory data) 
        external;
    function transferBatch(address[] memory from, address[] memory to, bytes32[] memory tokenId, 
        bool[] memory force, bytes[] memory data) external;

    // Operators
    function authorizeOperator(address operator, bytes32 tokenId, 
        bytes memory operatorNotificationData) external;
    function revokeOperator(address operator, bytes32 tokenId, bool notify, 
        bytes memory operatorNotificationData) external;

    // Per-token metadata (ERC725Y on the token contract)
    function getDataForTokenId(bytes32 tokenId, bytes32 dataKey) 
        external view returns (bytes memory);
    function getDataBatchForTokenIds(bytes32[] memory tokenIds, bytes32[] memory dataKeys) 
        external view returns (bytes[] memory);
    function setDataForTokenId(bytes32 tokenId, bytes32 dataKey, bytes memory dataValue) 
        external;
    function setDataBatchForTokenIds(bytes32[] memory tokenIds, bytes32[] memory dataKeys, 
        bytes[] memory dataValues) external;
}
```

## Universal Receiver Type IDs

```
keccak256('LSP8Tokens_RecipientNotification') 
= 0xb23eae7a994373421bf4f29f7206d7ded2d97af07b405eb6769bbfb0bbd1b9da

keccak256('LSP8Tokens_SenderNotification')    
= 0x5b84d9550adb7000df7bee717735ecd3af48ea3f66c6886d52e8227548fb1b60

keccak256('LSP8Tokens_OperatorNotification')
= 0x8a1c15a8799f71b547e08e2bcb2e85257e81b0a07eee2ce6712549eef1f00970
```

## ERC725Y Data Keys (per-token metadata)

```json
// Per-token metadata URI
{
  "name": "LSP8MetadataTokenURI:<bytes32>",
  "key": "0x1339e76a390b7b9ec9010000<tokenId>",
  "keyType": "Mapping",
  "valueType": "bytes"
}

// Collection-level metadata
{
  "name": "LSP4Metadata",
  "key": "0x9afb95cacc9f95858ec44aa8c3b685511002e30ae54415823f406128b85b238e"
}
```

## Code Examples

### Transfer an NFT
```javascript
const lsp8 = new ethers.Contract(nftAddress, LSP8ABI, signer);

// tokenId must be bytes32
const tokenId = ethers.zeroPadValue(ethers.toBeHex(1), 32); // tokenId = 1

await lsp8.transfer(fromAddress, toAddress, tokenId, false, '0x');
```

### Deploy an LSP8 NFT collection
```solidity
import "@lukso/lsp8-contracts/contracts/LSP8IdentifiableDigitalAsset.sol";
import { _LSP8_TOKENID_FORMAT_NUMBER } from "@lukso/lsp8-contracts/contracts/LSP8Constants.sol";
import { _LSP4_TOKEN_TYPE_NFT } from "@lukso/lsp4-contracts/contracts/LSP4Constants.sol";

contract MyNFT is LSP8IdentifiableDigitalAsset {
    uint256 private _tokenIdCounter;

    constructor(address owner) 
        LSP8IdentifiableDigitalAsset(
            "My NFT Collection",
            "MNFT",
            owner,
            _LSP4_TOKEN_TYPE_NFT,        // token type
            _LSP8_TOKENID_FORMAT_NUMBER  // tokenId format
        ) {}

    function mint(address to, bytes memory data) external onlyOwner {
        _tokenIdCounter++;
        bytes32 tokenId = bytes32(_tokenIdCounter);
        _mint(to, tokenId, true, data);
    }
}
```

### Set per-token metadata
```javascript
const tokenId = ethers.zeroPadValue('0x01', 32);
const metadataKey = '0x9afb95cacc9f95858ec44aa8c3b685511002e30ae54415823f406128b85b238e';
const encodedMetadata = encodeVerifiableURI(metadataJson, ipfsUrl);

await lsp8.setDataForTokenId(tokenId, metadataKey, encodedMetadata);
```

## Gotchas & Common Mistakes

1. **tokenId is always bytes32**: Even if your token IDs are sequential integers, you must zero-pad them: `bytes32(uint256(1))`.

2. **`force` parameter**: Same as LSP7 — `false` means recipient must support `universalReceiver`, `true` allows any address.

3. **Token ID format matters**: Set `LSP8TokenIdFormat` in your LSP4 metadata or as a data key so wallets know how to display token IDs.

4. **Per-token data is set on the collection contract**: Not on individual token contracts. Use `setDataForTokenId(tokenId, key, value)`.

5. **Operator is per-tokenId**: Unlike ERC721 where you approve an operator for ALL tokens, LSP8 operators are granted per tokenId.

---

# LSP9 - Vault

**Status:** Draft  
**Interface ID:** See `INTERFACE_IDS.LSP9Vault` from `@lukso/lsp-smart-contracts`  
**Supported Standard Key:** `0xeafec4d89fa9619884b6000074c7e3b7b4c6ee80a46a86d4cf3dd8e7dc7b7a43`  
**Requires:** ERC165, ERC725X, ERC725Y, LSP1, LSP2, LSP14, LSP17

## Purpose

LSP9 is a **Vault** — a separate smart contract account that can be owned by a Universal Profile. It functions similarly to an LSP0 account but without LSP6 Key Manager integration. Use it to:
- Isolate assets from the main UP (security compartmentalization)
- Hold assets that should be separately managed
- Create sub-accounts for the UP

## Key Difference from LSP0

| Feature | LSP0 (UP) | LSP9 (Vault) |
|---------|-----------|--------------|
| Owned by | KeyManager or EOA | UP or EOA |
| Access control | LSP6 KeyManager | Owner-only |
| LSP20 support | Yes | No |
| Primary use | Identity/profile | Asset isolation |

## Key Interface

```solidity
interface ILSP9 {
    // ERC725X
    function execute(uint256 operationType, address target, uint256 value, bytes memory data)
        external payable returns (bytes memory);
    function executeBatch(uint256[] memory operationsType, address[] memory targets,
        uint256[] memory values, bytes[] memory datas)
        external payable returns (bytes[] memory);

    // ERC725Y
    function getData(bytes32 dataKey) external view returns (bytes memory);
    function getDataBatch(bytes32[] memory dataKeys) external view returns (bytes[] memory);
    function setData(bytes32 dataKey, bytes memory dataValue) external payable;
    function setDataBatch(bytes32[] memory dataKeys, bytes[] memory dataValues) external payable;

    // LSP1
    function universalReceiver(bytes32 typeId, bytes memory receivedData)
        external payable returns (bytes memory);

    // LSP14
    function owner() external view returns (address);
    function transferOwnership(address newOwner) external;
    function acceptOwnership() external;

    receive() external payable;
}
```

## LSP1 Type IDs (Vault-specific)

```
keccak256('LSP9OwnershipTransferStarted')
= 0xaefd43f45fed1bcd8992f23c803b6f4ec45cf6b62b0d5d4a7c9f9f9e7fffbc3

keccak256('LSP9OwnershipTransferred_SenderNotification')
= 0x0c622e58e6b7089ae35f1af1c86d997be92fcdd8c9509652022d41aa65169471

keccak256('LSP9OwnershipTransferred_RecipientNotification')
= 0x79855c97dbc259ce395421d933d7bc0699b0f1561f988f09a9e8633fd542fe5c
```

## ERC725Y Data Keys (LSP9-specific)

```json
{
  "name": "SupportedStandards:LSP9Vault",
  "key": "0xeafec4d89fa9619884b6000074c7e3b7b4c6ee80a46a86d4cf3dd8e7dc7b7a43",
  "valueContent": "0x74c7e3b7"
}

// LSP1 Universal Receiver Delegate
{
  "name": "LSP1UniversalReceiverDelegate",
  "key": "0x0cfc51aec37c55a4d0b1a65c6255c4bf2fbdf6277f3cc0730c45b828b6db8b47"
}
```

## Code Example

```javascript
// Deploy a vault and link it to a UP
const LSP9VaultFactory = await ethers.getContractFactory("LSP9Vault");
const vault = await LSP9VaultFactory.deploy(upAddress); // UP becomes owner

// Track the vault in the UP's LSP10ReceivedVaults
// (this is done automatically if the UP has a URD that handles LSP9)

// Execute from the vault (through UP)
// UP must first execute to the vault, and vault executes outward
const vaultExecutePayload = vault.interface.encodeFunctionData('execute', [
  0, targetAddress, ethers.parseEther('0.1'), '0x'
]);
const upExecutePayload = up.interface.encodeFunctionData('execute', [
  0, vaultAddress, 0, vaultExecutePayload
]);
await keyManager.execute(upExecutePayload);
```

## Gotchas

1. **No Key Manager**: The vault's owner (typically the UP) has full control. The UP's KM permissions still apply when calling through the UP.

2. **LSP10 tracking**: Vaults are tracked in `LSP10ReceivedVaults[]` array (analogous to LSP5 for tokens).

3. **Asset isolation**: Tokens sent to a vault are tracked separately from the main UP's LSP5 list.

---

# LSP10 - Received Vaults

**Status:** Draft  
**No dedicated interface ID** (data schema)

## Purpose

LSP10 defines **ERC725Y data keys** to track LSP9 Vault addresses owned by a profile. Auto-maintained by the URD when vault ownership is transferred.

## ERC725Y Data Keys

```json
// Array of vault addresses
{
  "name": "LSP10ReceivedVaults[]",
  "key": "0x55482936e01da86729a45d2b87a6b1d3bc582bea0ec00e38bdb340e3af6f9f06",
  "keyType": "Array",
  "valueType": "address"
}

// Map: vault address → (array index, interface ID)
{
  "name": "LSP10ReceivedVaultsMap:<address>",
  "key": "0x192448c3c0f88c7f238c0000<address>",
  "keyType": "Mapping",
  "valueType": "(bytes4,uint128)"
}
```

## Usage

```javascript
// Read all vaults owned by a UP
const vaults = await erc725.getData('LSP10ReceivedVaults[]');
```

---

# LSP11 - Basic Social Recovery

**Status:** Draft  
**Interface ID:** `0x049a28f1`

## Purpose

LSP11 provides a **social recovery mechanism** for smart contract accounts. If you lose access to your account, a set of trusted "guardians" can help you recover it by voting for a new owner.

## How It Works

1. Deploy an LSP11 contract linked to your UP/KM
2. Add trusted guardians (friends, family, other wallets)
3. Set a threshold (minimum guardians needed to recover)
4. If you lose access: guardians vote for a new controller address
5. Once threshold met, the new controller is set and recovery is applied

## Key Interface

```solidity
interface ILSP11BasicSocialRecovery {
    function target() external view returns (address);
    
    // Guardian management (only owner)
    function addGuardian(address newGuardian) external;
    function removeGuardian(address existingGuardian) external;
    function setThreshold(uint256 newThreshold) external;
    
    // Recovery process
    function voteForRecovery(address newController) external;
    function recoverOwnership(address newController) external;
    function getVotes(address newController) external view returns (address[] memory);
    
    // Queries
    function getGuardians() external view returns (address[] memory);
    function getGuardiansThreshold() external view returns (uint256);
    function isGuardian(address recoverer) external view returns (bool);
}
```

## Code Example

```javascript
// Deploy social recovery
const LSP11SocialRecovery = await ethers.getContractFactory("LSP11BasicSocialRecovery");
const recovery = await LSP11SocialRecovery.deploy(
  keyManagerAddress  // target: the KM controlling the UP
);

// Add guardians
await recovery.addGuardian(guardian1);
await recovery.addGuardian(guardian2);
await recovery.addGuardian(guardian3);
await recovery.setThreshold(2);  // 2/3 required

// When recovery needed, each guardian votes:
await recovery.connect(guardian1Signer).voteForRecovery(newControllerAddress);
await recovery.connect(guardian2Signer).voteForRecovery(newControllerAddress);

// Once threshold met, apply recovery:
await recovery.recoverOwnership(newControllerAddress);
```

## Gotchas

1. **Guardians must be trusted**: Enough guardians can change the account owner. Choose carefully.

2. **Recovery resets**: Once recovery is executed, the vote count resets. Guardians must vote again for subsequent recoveries.

3. **The recovery contract needs permissions**: It must have `CHANGEOWNER` permission on the Key Manager's target UP.

---

# LSP12 - Issued Assets

**Status:** Draft  
**No dedicated interface ID** (data schema)

## Purpose

LSP12 defines **ERC725Y data keys** to track which LSP7/LSP8 assets a profile has issued (created/deployed). It's the "creator" counterpart to LSP5 (received assets).

## ERC725Y Data Keys

```json
// Array of issued asset contract addresses
{
  "name": "LSP12IssuedAssets[]",
  "key": "0x7c8c3416d6cda87cd42c71ea1843df28ac4850354f988d55ee2eaa47b6dc05cd",
  "keyType": "Array",
  "valueType": "address"
}

// Map: asset address → (array index, interface ID)
{
  "name": "LSP12IssuedAssetsMap:<address>",
  "key": "0x74ac2555c10b9349e78f0000<address>",
  "keyType": "Mapping",
  "valueType": "(bytes4,uint128)"
}
```

## Usage

```javascript
// After deploying an LSP7/LSP8 token, register it as an issued asset
const encodedData = erc725.encodeData([{
  keyName: 'LSP12IssuedAssets[]',
  value: [myTokenAddress]
}]);
await up.setDataBatch(encodedData.keys, encodedData.values);
```

---

# LSP14 - Ownable2Step

**Status:** Draft  
**Interface ID:** See `INTERFACE_IDS.LSP14Ownable2Step`  
**Requires:** ERC165

## Purpose

LSP14 is a **2-step ownership transfer** standard. Unlike OpenZeppelin's `Ownable` where `transferOwnership` immediately transfers control, LSP14 requires the new owner to explicitly accept — preventing accidental ownership loss.

The new owner also receives a notification via LSP1 if it supports `universalReceiver`.

## Key Interface

```solidity
interface ILSP14 {
    // Events
    event OwnershipTransferStarted(address indexed previousOwner, address indexed newOwner);
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    event RenounceOwnershipStarted();
    event OwnershipRenounced();

    function owner() external view returns (address);
    function pendingOwner() external view returns (address);
    
    // Step 1: Initiate transfer
    function transferOwnership(address newOwner) external;
    
    // Step 2: Accept transfer (called by new owner)
    function acceptOwnership() external;
    
    // 2-step renounce (must call twice in different blocks)
    function renounceOwnership() external;
}
```

## LSP1 Type IDs

```
keccak256('LSP14OwnershipTransferStarted')
= 0xee9a7c0924f740a2ca33d59b7f0c2929821ea9837ce043ce91c1823e9c4e52c0

keccak256('LSP14OwnershipTransferred_SenderNotification')
= 0xa124442e1cc7b52d8e2ede2787d43527dabb7ae7d7d2467d906b87c47e0f983a

keccak256('LSP14OwnershipTransferred_RecipientNotification')
= 0xe32c7debcb817925ba4883fdbfc52797187f28f73f860641dab1a68d9b32902c
```

## Gotchas

1. **`renounceOwnership()` requires TWO calls**: First call starts a countdown, second call (in a later block) finalizes renunciation. This prevents accidental renunciation.

2. **`pendingOwner` must call `acceptOwnership()`**: If the new owner never calls accept, ownership doesn't change. The pending owner can be cancelled by calling `transferOwnership` again.

3. **LSP0/LSP9 override type IDs**: LSP0 and LSP9 use their own `OwnershipTransfer` type IDs to avoid confusion between the UP's ownership notifications and the base LSP14 ones.

---

# LSP16 - Universal Factory

**Status:** Draft  
**Deployed at:** `0x1600000000000000000000000000000000000000` (LUKSO Mainnet)

## Purpose

LSP16 provides a **universal deterministic contract deployment** factory. Any contract can be deployed to the same address on all EVM chains using CREATE2, making it easy to have consistent contract addresses across networks.

## Key Interface

```solidity
interface ILSP16UniversalFactory {
    event ContractCreated(
        address indexed contractCreated,
        bytes32 indexed providedSalt,
        bytes32 generatedSalt,
        bool indexed initialized,
        bytes initializeCalldata
    );

    // Deploy regular contract (no init call)
    function deployCreate2(
        bytes memory creationBytecode,
        bytes32 providedSalt
    ) external payable returns (address contractAddress);

    // Deploy + initialize (init-based upgradeable contracts)
    function deployCreate2AndInitialize(
        bytes memory creationBytecode,
        bytes32 providedSalt,
        bytes memory initializeCalldata,
        uint256 constructorMsgValue,
        uint256 initializeCalldataMsgValue
    ) external payable returns (address contractAddress);

    // Deploy ERC1167 proxy
    function deployERC1167Proxy(
        address implementationContract,
        bytes32 providedSalt
    ) external payable returns (address proxy);

    // Deploy ERC1167 proxy + initialize
    function deployERC1167ProxyAndInitialize(
        address implementationContract,
        bytes32 providedSalt,
        bytes memory initializeCalldata
    ) external payable returns (address proxy);

    // Compute addresses before deployment
    function computeAddress(bytes memory creationBytecode, bytes32 providedSalt, 
        bool initializable, bytes memory initializeCalldata) 
        external view returns (address);

    function computeERC1167Address(address implementationContract, bytes32 providedSalt, 
        bool initializable, bytes memory initializeCalldata) 
        external view returns (address proxy);
}
```

## Code Example

```javascript
const factory = new ethers.Contract(
  '0x1600000000000000000000000000000000000000',
  LSP16ABI,
  signer
);

// Compute address first
const salt = ethers.id('my-unique-salt');
const computedAddress = await factory.computeAddress(bytecode, salt, false, '0x');

// Deploy
await factory.deployCreate2(bytecode, salt);
```

## Gotchas

1. **Salt is generated internally**: LSP16 combines your provided salt with the `msg.sender` address (hashed together). So the same salt from different deployers yields different addresses. This prevents front-running/squatting.

2. **Same address across chains**: If you use the same bytecode + salt from the same address, the deployment will be at the same address on any EVM chain where LSP16 is deployed.

---

# LSP17 - Contract Extension

**Status:** Draft  
**Interface IDs:**
- `LSP17Extendable`: contract that can be extended
- `LSP17Extension`: contract that IS an extension

## Purpose

LSP17 allows smart contracts to **add new functions after deployment** without upgrading or migrating. When a function is called that doesn't exist on the contract, it checks ERC725Y for an extension address and forwards the call there.

Think of it as: *a dynamic plugin system for smart contracts.*

## How It Works

```
User calls: myUP.unknownFunction(args)
    → fallback() triggered
    → UP reads: LSP17Extension:0xabcd1234 (the function selector)
    → If extension found: delegatecall-like forward to extension contract
    → Extension executes with: originalCalldata + msg.sender (20 bytes) + msg.value (32 bytes)
    → Result returned to user
```

## ERC725Y Data Key Format

```json
{
  "name": "LSP17Extension:<bytes4>",
  "key": "0xcee78b4094da860110960000<bytes4>",
  "keyType": "Mapping",
  "valueType": "(address, bytes1)"
}
```

Value encoding:
- 20 bytes: extension contract address
- Optional 21st byte: `0x01` = forward ETH value to extension; no 21st byte = keep ETH in UP

## Writing an Extension

```solidity
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

import "@lukso/lsp17contractextension-contracts/contracts/LSP17Extension.sol";

contract MyExtension is LSP17Extension {
    // The extension gets the original call's msg.sender and msg.value
    // appended to calldata as the last 52 bytes
    
    function myNewFunction(uint256 param) external {
        // Access original caller (not the UP) via _extendableMsgSender()
        address originalCaller = _extendableMsgSender();
        // Access original value via _extendableMsgValue()
        uint256 sentValue = _extendableMsgValue();
        
        // Your custom logic here
    }
}
```

## Register an Extension on a UP

```javascript
// 1. Deploy the extension
const MyExtension = await ethers.getContractFactory('MyExtension');
const ext = await MyExtension.deploy();

// 2. Compute the data key
const functionSelector = ext.interface.getFunction('myNewFunction').selector;
// extensionKey = 0xcee78b4094da860110960000 + functionSelector (no 0x, padded)
const extensionKey = '0xcee78b4094da860110960000' + functionSelector.slice(2);

// 3. Set the extension on the UP
await up.setData(extensionKey, ext.target);

// 4. Now anyone can call myNewFunction() on the UP address
const upAsExtension = new ethers.Contract(upAddress, MyExtensionABI, signer);
await upAsExtension.myNewFunction(42);
```

## Gotchas

1. **Extensions run in the UP's context** (via regular CALL, not DELEGATECALL). The extension is a separate contract that receives forwarded calls. It cannot directly modify the UP's storage.

2. **52 bytes appended to calldata**: The UP appends `msg.sender` (20 bytes) + `msg.value` (32 bytes) to every extension call. Your extension must use `_extendableMsgSender()` / `_extendableMsgValue()` to read these, not `msg.sender` / `msg.value` directly.

3. **`supportsInterface` can be extended**: Store an extension at `LSP17Extension:0x01ffc9a7` (the `supportsInterface` selector) to add new interface IDs to your UP.

4. **Value forwarding must be explicit**: Add `0x01` as a 21st byte to forward ETH to the extension. Otherwise ETH stays in the UP.

---

# LSP19 - Beacon Proxy

**Status:** Draft  
**No deployed singleton** (pattern/standard)

## Purpose

LSP19 defines a **Beacon Proxy pattern** for upgradeable contracts on LUKSO. Instead of each proxy holding its own implementation address, all proxies point to a "beacon" contract that holds the implementation. Upgrading the beacon upgrades all proxies simultaneously.

Useful for deploying many instances of the same contract (e.g., many UP instances) where you want to upgrade all at once.

## When to Use

- **LSP19 Beacon**: When you need to upgrade many contracts at once (e.g., a dApp with thousands of user contracts)
- **Regular ERC1167 proxy**: When each contract is independently upgraded
- **No proxy**: When immutability is required

---

# LSP20 - Call Verification

**Status:** Draft  
**Interface IDs:**
- `LSP20CallVerification`: contract that uses verification (e.g., the UP)
- `LSP20CallVerifier`: contract that does verification (e.g., the Key Manager)

## Purpose

LSP20 defines a **call verification protocol** that allows any address to call "owner-restricted" functions on a contract, as long as the owner contract approves the call. This is how non-owners can interact with a UP directly — the UP asks its owner (KM) to approve the call.

Think of it as: *the middleware between the UP and KeyManager that enables the UP to accept calls from anyone (not just the KM).*

## How It Works

```
Caller (not owner) → UP.setData(key, value)
    → UP sees caller is not owner
    → UP calls: owner.lsp20VerifyCall(caller, value, calldata)  [= KM.lsp20VerifyCall]
    → KM checks permissions for caller
    → KM returns: 0x1a238 + 0x01 (success + need post-verify)
    → UP executes setData
    → UP calls: owner.lsp20VerifyCallResult(callHash, result)
    → KM releases reentrancy guard
```

## Key Interface

```solidity
interface ILSP20CallVerification {
    // Called before execution
    function lsp20VerifyCall(
        address requestor,   // contract implementing LSP20 (the UP)
        address target,      // same as requestor in most cases
        address caller,      // original msg.sender
        uint256 value,
        bytes memory receivedCalldata
    ) external returns (bytes4 returnedStatus);

    // Called after execution (if 4th byte of returnedStatus is 0x01)
    function lsp20VerifyCallResult(
        bytes32 callHash,
        bytes memory result
    ) external returns (bytes4);
}
```

## Return Value Encoding

```
lsp20VerifyCall must return:
  First 3 bytes: keccak256("lsp20VerifyCall(address,address,address,uint256,bytes)")[0..2]
  4th byte: 0x00 = don't call lsp20VerifyCallResult
            0x01 = DO call lsp20VerifyCallResult after execution
```

## Gotchas

1. **Only called when caller ≠ owner**: If the owner calls the UP directly, no LSP20 verification happens.

2. **Reentrancy guard**: The KM sets a reentrancy lock during verification. Calls that re-enter during execution need `REENTRANCY` permission.

3. **`acceptOwnership` uses pending owner**: LSP20 verification for `acceptOwnership` is done against the pending owner's contract (if it's a contract), not the current owner.

---

# LSP23 - Linked Contracts Factory

**Status:** Draft  
**Deployed at:** `0x2300000A84D25dF63081feAa37ba6b62C4c89a30` (LUKSO Mainnet)

## Purpose

LSP23 solves the **circular dependency problem** in contract deployment. When deploying two contracts that need each other's addresses at construction time (like a UP and its KeyManager), LSP23 handles deploying them in the correct order and linking them together.

Used by the LUKSO Universal Profile Factory to deploy UP + KM pairs.

## Key Interface

```solidity
interface ILSP23LinkedContractsFactory {
    event DeployedContracts(
        address indexed primaryContract,
        address indexed secondaryContract,
        ...
    );

    struct PrimaryContractDeployment {
        bytes32 salt;
        uint256 fundingAmount;
        bytes creationBytecode;
    }

    struct SecondaryContractDeployment {
        uint256 fundingAmount;
        bytes creationBytecode;
        bool addPrimaryContractAddress;   // append primary address to constructor args?
        bytes extraConstructorParams;
    }

    // Deploy two regular contracts (linked)
    function deployContracts(
        PrimaryContractDeployment calldata primaryContractDeployment,
        SecondaryContractDeployment calldata secondaryContractDeployment,
        address postDeploymentModule,
        bytes calldata postDeploymentModuleCalldata
    ) external payable returns (address primaryContractAddress, address secondaryContractAddress);

    // Deploy two ERC1167 proxy contracts (linked)
    function deployERC1167Proxies(
        PrimaryContractDeploymentInit calldata primaryContractDeploymentInit,
        SecondaryContractDeploymentInit calldata secondaryContractDeploymentInit,
        address postDeploymentModule,
        bytes calldata postDeploymentModuleCalldata
    ) external payable returns (address primaryContractAddress, address secondaryContractAddress);

    // Compute addresses before deployment
    function computeAddresses(...) external view returns (address, address);
    function computeERC1167Addresses(...) external view returns (address, address);
}

interface IPostDeploymentModule {
    function executePostDeployment(
        address primaryContractAddress,
        address secondaryContractAddress,
        bytes calldata postDeploymentModuleCalldata
    ) external;
}
```

## Code Example (deploy UP + KM pair)

```javascript
const factory = new ethers.Contract(
  '0x2300000A84D25dF63081feAa37ba6b62C4c89a30',
  LSP23ABI,
  signer
);

// Primary = UP, Secondary = KeyManager (KM needs UP address)
const salt = ethers.randomBytes(32);

// Compute addresses first
const [upAddr, kmAddr] = await factory.computeERC1167Addresses(
  { salt, fundingAmount: 0, implementationContract: upImplementation, initializationCalldata: '0x' },
  { fundingAmount: 0, implementationContract: kmImplementation, 
    initializationCalldata: km_init_without_target, 
    addPrimaryContractAddress: true,  // appends UP address
    extraInitializationParams: '0x' },
  postDeploymentModuleAddress,
  postDeploymentCalldata
);

// Deploy
await factory.deployERC1167Proxies(...);
```

## Gotchas

1. **Salt includes `msg.sender`**: The factory hashes your salt with `msg.sender` to prevent front-running. You can't deploy the exact same setup from a different address.

2. **Post-deployment module**: This is where you set up permissions and other post-deploy config. The LUKSO UP factory uses this to set the UP's LSP3 metadata and KM permissions.

3. **Order matters**: Primary contract is deployed first, then secondary (with primary's address). The secondary can receive the primary's address as a constructor param.

---

# LSP25 - Execute Relay Call

**Status:** Draft  
**Interface ID:** `0x5ac79908`  
**LSP25_VERSION:** `25`

## Purpose

LSP25 provides a **meta-transaction framework** — allows users to sign transactions off-chain and have someone else (a relayer) submit them on-chain, paying the gas. This enables gasless transactions on LUKSO.

The LSP6 KeyManager implements LSP25, enabling gasless interactions with Universal Profiles.

## Key Interface

```solidity
interface ILSP25ExecuteRelayCall {
    function getNonce(address signer, uint128 channel) external view returns (uint256);
    
    function executeRelayCall(
        bytes memory signature,
        uint256 nonce,
        uint256 validityTimestamps,
        bytes memory payload
    ) external payable returns (bytes memory);

    function executeRelayCallBatch(
        bytes[] memory signatures,
        uint256[] memory nonces,
        uint256[] memory validityTimestamps,
        uint256[] memory values,
        bytes[] memory payloads
    ) external payable returns (bytes[] memory);
}
```

## Signature Format

The message to sign uses EIP-191 version 0:

```
Hash = keccak256(
  0x19            // EIP-191 prefix
  0x00            // version 0
  <KM address>    // the Key Manager that will execute
  25              // LSP25_VERSION (uint256)
  <chainId>       // chain ID
  <nonce>         // from getNonce()
  <validityTimestamps>  // uint256: [startTimestamp (uint128) | endTimestamp (uint128)]
  <value>         // LYX to send
  <payload>       // the ABI-encoded function call
)
```

All values are PACKED (not ABI-encoded/padded).

## Multi-Channel Nonces

Nonces are `uint256` = `channelId (uint128) | nonceId (uint128)`:
- Left 128 bits = channel ID (you choose, 0 to 2^128-1)
- Right 128 bits = nonce ID within that channel (auto-incremented)

**Why channels?** Different channels execute independently. You can sign a nonce on channel 5 and it will execute even if channel 0 has pending transactions. Sequential within a channel, but parallel across channels.

## Code Example

```javascript
import { ethers } from 'ethers';

// 1. Get the nonce for channel 0
const channel = 0;
const nonce = await keyManager.getNonce(signerAddress, channel);

// 2. Build validity timestamps (0 = always valid)
const validityTimestamps = 0;

// 3. Build the payload (e.g., execute a transfer through UP)
const upPayload = up.interface.encodeFunctionData('execute', [
  0, recipientAddress, ethers.parseEther('0.1'), '0x'
]);

// 4. Build the hash to sign
const chainId = 42; // LUKSO mainnet
const LSP25_VERSION = 25;

const encodedMessage = ethers.solidityPacked(
  ['uint8', 'uint8', 'address', 'uint256', 'uint256', 'uint256', 'uint256', 'uint256', 'bytes'],
  [0x19, 0x00, keyManagerAddress, LSP25_VERSION, chainId, nonce, validityTimestamps, 
   ethers.parseEther('0.1'), upPayload]
);
const hash = ethers.keccak256(encodedMessage);

// 5. Sign the hash
const signature = await signer.signMessage(ethers.getBytes(hash));

// 6. Submit via relayer (anyone can call this)
await keyManager.connect(relayerSigner).executeRelayCall(
  signature,
  nonce,
  validityTimestamps,
  upPayload,
  { value: ethers.parseEther('0.1') }
);
```

## Validity Timestamps

```javascript
// Pack two uint128 timestamps into one uint256
const now = Math.floor(Date.now() / 1000);
const startTimestamp = 0; // valid immediately
const endTimestamp = now + 3600; // expires in 1 hour

// Pack: startTimestamp in upper 128 bits, endTimestamp in lower 128 bits
const validityTimestamps = (BigInt(startTimestamp) << 128n) | BigInt(endTimestamp);
```

## Gotchas

1. **Signer needs `EXECUTE_RELAY_CALL` permission**: The address that signed the relay call must have this permission on the KM. Without it, the relay call fails.

2. **Gas is NOT in the signature**: Unlike some EIP-2612 style signatures, LSP25 doesn't include gas parameters. The relayer sets the gas.

3. **Channel selection matters**: For ordered execution use channel 0. For independent parallel transactions, use different channels.

4. **nonce >> 128 gives channel**: The `getNonce` function returns the full 256-bit combined nonce. The channel's base is `uint128(nonce >> 128) << 128`.

5. **Replay protection**: Nonces are per-signer per-channel. A used nonce can never be reused. Expired timestamps also prevent replay.

6. **Value must be forwarded by relayer**: If the payload needs to send LYX, the relayer must include `msg.value` equal to the `value` in the relay call signature.

---

# LSP26 - Follower System

**Status:** Draft  
**Deployed at:** `0xf01103E5a9909Fc0DBe8166dA7085e0285daDDcA` (LUKSO Mainnet)

## Purpose

LSP26 provides an **on-chain follower registry** — a single smart contract where any address can follow/unfollow other addresses, and where anyone can read follower/following lists. When you follow/unfollow an LSP1-supporting address, it receives a `universalReceiver` notification.

Think of it as: *a decentralized, portable social graph stored on-chain.*

## Key Interface

```solidity
interface ILSP26 {
    event Follow(address follower, address addr);
    event Unfollow(address unfollower, address addr);

    function follow(address addr) external;
    function followBatch(address[] memory addresses) external;
    function unfollow(address addr) external;
    function unfollowBatch(address[] memory addresses) external;

    function isFollowing(address follower, address addr) external view returns (bool);
    function followerCount(address addr) external view returns (uint256);
    function followingCount(address addr) external view returns (uint256);

    // Paginated reading
    function getFollowsByIndex(address addr, uint256 startIndex, uint256 endIndex) 
        external view returns (address[] memory);
    function getFollowersByIndex(address addr, uint256 startIndex, uint256 endIndex) 
        external view returns (address[] memory);
}
```

## LSP1 Notification Type IDs

```
// Sent to the followed address when someone follows them
keccak256('LSP26FollowerSystem_FollowNotification')
= 0x71e02f9f05bcd5816ec4f3134aa2e5a916669537ec6c77fe66ea595fabc2d51a

// Sent to the followed address when someone unfollows them
keccak256('LSP26FollowerSystem_UnfollowNotification')  
= 0x9d3c0b4012b69658977b099bdaa51eff0f0460f421fba96d15669506c00d1c4f
```

## Code Examples

### Follow/unfollow an address
```javascript
const lsp26 = new ethers.Contract(
  '0xf01103E5a9909Fc0DBe8166dA7085e0285daDDcA',
  LSP26ABI,
  signer
);

// Follow
await lsp26.follow(targetAddress);

// Follow multiple
await lsp26.followBatch([addr1, addr2, addr3]);

// Unfollow
await lsp26.unfollow(targetAddress);

// Check if following
const isFollowing = await lsp26.isFollowing(myAddress, targetAddress);

// Get follower count
const count = await lsp26.followerCount(targetAddress);

// Get paginated followers (first 50)
const followers = await lsp26.getFollowersByIndex(targetAddress, 0, 50);

// Get paginated following (first 50)
const following = await lsp26.getFollowsByIndex(myAddress, 0, 50);
```

### Using Envio indexer (faster than on-chain reads)

```bash
# Query followers via GraphQL (Envio indexer)
curl -X POST https://envio.lukso-mainnet.universal.tech/v1/graphql \
  -H "Content-Type: application/json" \
  -d '{"query": "{ Profile(where: {name: {_eq: \"myusername\"}}) { id name } }"}'
```

## Gotchas

1. **Single registry for all chains**: Deploy the LSP26 contract at the same address on other chains using Nick Factory (see deployment section in LIP-26).

2. **Pagination required for large accounts**: For accounts with thousands of followers, use the `startIndex/endIndex` params. Fetching all at once may hit gas limits for on-chain queries or be slow.

3. **You can follow yourself** (not prevented by contract): Guard against this in your UI.

4. **LSP1 notifications are optional**: The `universalReceiver` call on the followed address is wrapped in a try-catch. If it fails, the follow still succeeds.

5. **No permission required**: Anyone can follow any address. This is a public registry.

---

## Standard Interaction Patterns

### 1. Reading a UP's full state

```javascript
import { ERC725 } from '@erc725/erc725.js';
import LSP3Schema from '@erc725/erc725.js/schemas/LSP3ProfileMetadata.json';
import LSP4Schema from '@erc725/erc725.js/schemas/LSP4DigitalAsset.json';
import LSP5Schema from '@erc725/erc725.js/schemas/LSP5ReceivedAssets.json';
import LSP6Schema from '@erc725/erc725.js/schemas/LSP6KeyManager.json';
import LSP10Schema from '@erc725/erc725.js/schemas/LSP10ReceivedVaults.json';
import LSP12Schema from '@erc725/erc725.js/schemas/LSP12IssuedAssets.json';

const allSchemas = [...LSP3Schema, ...LSP5Schema, ...LSP10Schema, ...LSP12Schema];
const erc725 = new ERC725(allSchemas, upAddress, 'https://42.rpc.thirdweb.com');

const [profile, receivedAssets, issuedAssets, receivedVaults] = await Promise.all([
  erc725.fetchData('LSP3Profile'),
  erc725.fetchData('LSP5ReceivedAssets[]'),
  erc725.fetchData('LSP12IssuedAssets[]'),
  erc725.fetchData('LSP10ReceivedVaults[]'),
]);
```

### 2. Deploying a Universal Profile (simplified)

```javascript
import { LSPFactory } from '@lukso/lsp-factory.js';

const lspFactory = new LSPFactory('https://42.rpc.thirdweb.com', {
  deployKey: '0xYOUR_PRIVATE_KEY',
  chainId: 42
});

const contracts = await lspFactory.UniversalProfile.deploy({
  controllerAddresses: ['0xYOUR_EOA_ADDRESS'],
  lsp3Profile: {
    name: 'My Profile',
    description: 'My Universal Profile',
    tags: ['LUKSO'],
    links: [],
    profileImage: [{ width: 400, height: 400, url: 'ipfs://...' }],
    backgroundImage: [],
  }
});

console.log('UP deployed at:', contracts.LSP0ERC725Account.address);
console.log('KM deployed at:', contracts.LSP6KeyManager.address);
```

### 3. Execute a batch of operations

```javascript
// Execute multiple operations in one transaction via batchCalls
const calls = [
  up.interface.encodeFunctionData('execute', [0, addr1, 0, data1]),
  up.interface.encodeFunctionData('execute', [0, addr2, 0, data2]),
  up.interface.encodeFunctionData('setData', [key, value]),
];
await up.batchCalls(calls);  // or through KM
```

### 4. Check if a contract implements a standard

```javascript
const { INTERFACE_IDS } = require('@lukso/lsp-smart-contracts');

async function isLSP7(address, provider) {
  const contract = new ethers.Contract(address, ['function supportsInterface(bytes4) view returns (bool)'], provider);
  return await contract.supportsInterface(INTERFACE_IDS.LSP7DigitalAsset);
}

// Check multiple standards
const checks = await Promise.all([
  contract.supportsInterface(INTERFACE_IDS.LSP0ERC725Account),
  contract.supportsInterface(INTERFACE_IDS.LSP7DigitalAsset),
  contract.supportsInterface(INTERFACE_IDS.LSP8IdentifiableDigitalAsset),
  contract.supportsInterface(INTERFACE_IDS.LSP9Vault),
]);
```

---

## NPM Package Reference

```bash
# Main package with all LSP tools
npm install @lukso/lsp-smart-contracts

# Individual packages
npm install @lukso/lsp0-contracts    # ERC725Account
npm install @lukso/lsp1-contracts    # Universal Receiver  
npm install @lukso/lsp1delegate-contracts  # URD
npm install @lukso/lsp2-contracts    # ERC725Y JSON Schema
npm install @lukso/lsp3-contracts    # Profile Metadata
npm install @lukso/lsp4-contracts    # Digital Asset Metadata
npm install @lukso/lsp5-contracts    # Received Assets
npm install @lukso/lsp6-contracts    # Key Manager
npm install @lukso/lsp7-contracts    # Fungible Token
npm install @lukso/lsp8-contracts    # NFT
npm install @lukso/lsp9-contracts    # Vault
npm install @lukso/lsp14-contracts   # Ownable2Step
npm install @lukso/lsp17contractextension-contracts  # Extensions
npm install @lukso/lsp20-contracts   # Call Verification
npm install @lukso/lsp23-contracts   # Linked Contracts Factory
npm install @lukso/lsp25-contracts   # Execute Relay Call
npm install @lukso/lsp26-contracts   # Follower System

# High-level tools
npm install @erc725/erc725.js        # ERC725Y read/write/encode/decode
npm install @lukso/lsp-factory.js    # Deploy UPs easily
```

---

## Common Error Reference

| Error | Cause | Fix |
|-------|-------|-----|
| `NotAuthorised` | Controller lacks permission | Check `AddressPermissions:Permissions:<address>` |
| `NoCallsAllowed` | Controller has CALL but empty AllowedCalls | Set AllowedCalls or use SUPER_CALL |
| `NotAllowedERC725YDataKey` | Controller has SETDATA but restricted keys | Add key to AllowedERC725YDataKeys |
| `CallerNotOwner` | Called owner-only function without going through KM | Call via KeyManager.execute() |
| `LSP7AmountExceedsAuthorizedAmount` | Operator transfer > authorized amount | Increase authorization or reduce amount |
| `LSP7CannotUseAddressZeroAsOperator` | Tried to authorize address(0) as operator | Use a real address |
| `LSP7NotTokenOwner` | Transfer from address that doesn't own tokens | Check balanceOf |
| `LSP8TokenIdNotMinted` | tokenId doesn't exist | Mint it first |
| `InvalidSignature` | LSP25 relay call bad signature | Verify hash construction (packed encoding, not ABI-encoded) |
| `InvalidNonce` | Nonce already used or wrong channel | Call getNonce() again |
| `ExecutionFailed` | The forwarded call reverted | Debug the underlying payload |

---

## Resources

- **LUKSO Docs:** https://docs.lukso.tech
- **LIPs Repository:** https://github.com/lukso-network/LIPs
- **LSP Smart Contracts:** https://github.com/lukso-network/lsp-smart-contracts
- **ERC725.js:** https://github.com/ERC725Alliance/erc725.js
- **LSP Factory:** https://github.com/lukso-network/tools-lsp-factory
- **Block Explorer:** https://explorer.lukso.network
- **Envio Indexer:** https://envio.lukso-mainnet.universal.tech/v1/graphql
- **Universal Profile App:** https://universalprofile.cloud
- **Discord:** https://discord.gg/lukso


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "luksoagent",
  "slug": "lukso-expert",
  "displayName": "Lukso Expert",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771514073546,
    "commit": "https://github.com/openclaw/skills/commit/9f9ffc3024521e60602ef81679eeb59b0afe2cc3"
  },
  "history": []
}
```

