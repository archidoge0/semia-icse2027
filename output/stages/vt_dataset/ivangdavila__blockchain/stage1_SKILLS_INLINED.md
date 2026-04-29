---
name: "Blockchain"
description: "Understand blockchain technology, interact with smart contracts, and evaluate when distributed ledgers solve real problems."
---

## What This Covers

Blockchain fundamentals and practical interaction — the technology, not the speculation.

**In scope:** Distributed ledgers, consensus, transactions, smart contract interaction, wallets, token standards.
**Out of scope:** Trading strategies, price analysis, specific DeFi protocols, Solidity development (see dedicated skills).

## Core Concepts

| Concept | One-liner |
|---------|-----------|
| Distributed ledger | Shared database synchronized across nodes, no single owner |
| Consensus | How strangers agree on truth without trusting each other |
| Immutability | Changing history requires re-doing all subsequent work |
| Smart contract | Code that executes automatically when conditions are met |
| Gas | Fee paid to network for computation |

For mental models and analogies, see `concepts.md`.

## Developer Quick Reference

```typescript
// Read contract (viem)
const balance = await client.readContract({
  address: TOKEN, abi: erc20Abi,
  functionName: 'balanceOf', args: [wallet]
})

// Write requires wallet + confirmation wait
const hash = await walletClient.writeContract({...})
const receipt = await client.waitForTransactionReceipt({ hash })
```

Common traps: missing allowance checks, wrong decimals (ETH=18, USDC=6), not awaiting confirmations.

For full patterns, see `dev.md`.

## When to Use Blockchain

✅ **Use when:** Multiple parties need shared truth, no trusted authority exists, immutability is critical, settlement costs are high.

❌ **Don't use when:** Single org controls data, you trust a central authority, data needs deletion (GDPR), or a database solves it.

> **The Database Test:** Would PostgreSQL with audit logs solve this? If yes, skip blockchain.

For decision framework and enterprise platforms, see `evaluation.md`.

## Security Essentials

- Seed phrase = master key — never share, never screenshot
- Hardware wallet > software wallet > exchange
- Test transactions before large transfers
- Verify URLs obsessively — phishing clones are sophisticated

For wallet security and scam patterns, see `security.md`.

## [Additional Markdown]

### concepts.md

# Blockchain Concepts

## Mental Models

| Concept | Analogy |
|---------|---------|
| Blockchain | Google Doc everyone sees, no one can delete, changes are permanent |
| Hashing | Fingerprint — unique to input, impossible to reverse |
| Consensus | Classroom vote where everyone shows answers simultaneously |
| Mining/Validation | Solving Sudoku to earn right to write next page |
| Smart contracts | Vending machine — automatic when conditions met |

## Learning Path

### Level 1: Foundation
- **Trust problem:** Why do we need middlemen (banks, notaries)?
- **Distributed systems:** Multiple computers sharing information
- **Ledger:** A record of transactions

### Level 2: Core Mechanics
- **Hash functions:** Input → fixed-size output (one-way, deterministic)
- **Blocks:** Containers of data + metadata + previous hash
- **Chain:** Blocks linked by hashes = tamper-evident structure
- **Nodes:** Participants that store and validate

### Level 3: Network Dynamics
- **Proof of Work:** Computational puzzle-solving (energy-intensive)
- **Proof of Stake:** Validator selection by economic stake
- **Byzantine Fault Tolerance:** Handling malicious actors

### Level 4: Applications
- **Cryptocurrencies:** Digital money (Bitcoin model)
- **Smart contracts:** Programmable agreements (Ethereum model)
- **Tokens:** Digital assets on existing chains

## Common Misconceptions

1. **"Blockchain = Bitcoin"** → Bitcoin is ONE application
2. **"Unhackable"** → Chain is tamper-resistant; endpoints are not
3. **"All public/anonymous"** → Private chains exist; public = pseudonymous
4. **"Immutable = correct"** → Garbage in, garbage out
5. **"Decentralized = no governance"** → Governance is just distributed differently
6. **"Always the right solution"** → Most cases better served by databases
7. **"Instant transactions"** → Confirmation takes seconds to minutes
8. **"Smart contracts are legal contracts"** → They're code; legal status varies

### dev.md

# Blockchain Developer Patterns

## Libraries (2024+)

| Layer | Primary | Notes |
|-------|---------|-------|
| JS/TS | viem | Replacing ethers.js — lighter, typed |
| Python | web3.py | Standard choice |
| Testing | Foundry (forge) | Fastest, Solidity-native |
| Indexing | The Graph | Subgraph queries |

## Core Patterns

### Provider Setup
```typescript
import { createPublicClient, http } from 'viem'
import { mainnet } from 'viem/chains'

const client = createPublicClient({
  chain: mainnet,
  transport: http(process.env.RPC_URL)
})
```

### Contract Read
```typescript
const balance = await client.readContract({
  address: TOKEN_ADDRESS,
  abi: erc20Abi,
  functionName: 'balanceOf',
  args: [walletAddress]
})
```

### Contract Write
```typescript
const hash = await walletClient.writeContract({
  address: CONTRACT,
  abi,
  functionName: 'transfer',
  args: [to, amount]
})
const receipt = await client.waitForTransactionReceipt({ hash })
```

### Event Listening
```typescript
const logs = await client.getLogs({
  address: CONTRACT,
  event: parseAbiItem('event Transfer(address,address,uint256)'),
  fromBlock: 'earliest'
})
```

## Token Standards

| Standard | Type | Key Functions |
|----------|------|---------------|
| ERC-20 | Fungible | balanceOf, transfer, approve, allowance |
| ERC-721 | NFT | ownerOf, tokenURI, safeTransferFrom |
| ERC-1155 | Multi | balanceOfBatch, safeBatchTransferFrom |

## Common Mistakes

1. **Hardcoded private keys** — Use env/signers, NEVER in code
2. **Missing allowance** — Must approve before transferFrom
3. **Not awaiting confirmations** — Pending ≠ confirmed
4. **Integer overflow** — Use BigInt for token amounts
5. **Wrong decimals** — ETH=18, USDC=6, always check
6. **Ignoring nonces** — Can cause stuck transactions
7. **Unvalidated addresses** — Always checksum validate
8. **Sync/async mixing** — All blockchain ops are async

## Gas Strategies

- **EIP-1559:** Set maxFeePerGas + maxPriorityFeePerGas
- **Estimation:** Always estimateGas before sending
- **Batching:** Use multicall to reduce RPC calls
- **Simulation:** simulateContract before write

### evaluation.md

# Blockchain Evaluation Framework

## When to Use Blockchain

### ✅ USE When:
- **Multiple parties** need shared truth (≥3 organizations)
- **No single trusted authority** exists or is acceptable
- **Immutability** is critical (audit, compliance, legal)
- **Transparency between competitors** creates value
- **Settlement/reconciliation** currently costs millions

### ❌ DON'T USE When:
- Single organization controls all data → **Use a database**
- You trust a central authority → **Traditional SaaS**
- High-frequency, low-value transactions → **Standard infra**
- Data needs deletion (GDPR) → **Conflicts with immutability**
- Internal process problem → **ERP/workflow tools**
- "Because competitors are doing it" → **Wrong reason**

## The Database Test

> *"Would a well-designed PostgreSQL database with proper access controls solve this?"*
> If yes → Don't use blockchain.

## Enterprise Platforms

| Platform | Best For | Key Feature |
|----------|----------|-------------|
| Hyperledger Fabric | General enterprise | Private channels, modular |
| R3 Corda | Financial services | Transaction privacy |
| Enterprise Ethereum | Tokenization | Smart contracts |
| Hedera Hashgraph | High throughput | Fast finality |

## Proven Use Cases (Real ROI)

1. **Supply chain traceability** — Provenance, fraud reduction
2. **Cross-border payments** — Settlement time: days → minutes
3. **Asset tokenization** — Real estate, securities access
4. **Digital identity/KYC** — W3C DIDs, verifiable credentials
5. **Audit-ready data sharing** — Healthcare, insurance, multi-party

## Common Pitfalls

1. **No clear business case** — "Blockchain for blockchain's sake"
2. **Technology before problem** — Platform chosen before workflow defined
3. **Insufficient consortium buy-in** — One company ≠ network effects
4. **Ignoring governance** — Who updates rules? Who resolves disputes?
5. **Underestimating integration** — Legacy systems don't magically connect
6. **Regulatory blind spots** — Compliance isn't optional
7. **Expecting immediate ROI** — 18-36 months typical timeline

## Evaluation Questions

Ask vendors:
- "What problem does this solve that a shared database with audit logs cannot?"
- "How many partners are committed to the consortium?"
- "What's the governance model for rule changes?"
- "What's the realistic timeline to production value?"

If unclear answers → Walk away.

### security.md

# Blockchain Security

## Wallet Security Hierarchy

1. **Hardware wallet** (Ledger, Trezor) — Best for significant holdings
2. **Software wallet** (MetaMask, Rabby) — Convenient, higher risk
3. **Exchange custody** — Not your keys, not your coins

## Seed Phrase Rules

**NON-NEGOTIABLE:**
- Never share with anyone, ever
- Never screenshot or store digitally
- Never enter on any website
- Write on paper/metal, store offline
- Consider splitting across locations

**If compromised:** All funds at risk, forever. No recovery.

## Transaction Safety

- **Test transactions first** — Send small amount before large
- **Verify addresses** — Copy-paste, then verify first/last characters
- **Check network** — Wrong chain = lost funds
- **Understand irreversibility** — No chargebacks, no undo

## Common Scams

| Scam Type | How It Works | Defense |
|-----------|--------------|---------|
| Phishing | Fake sites clone real ones | Verify URL obsessively, bookmark real sites |
| Fake giveaways | "Send 1 ETH, get 2 back" | No one gives free money |
| Recovery scams | "We can recover lost crypto" | Impossible, always scam |
| Rug pulls | Project disappears with funds | Research team, audit status |
| Romance scams | Fake relationship → "invest" | Never mix dating and crypto |
| Approval scams | Malicious approve() calls | Review what you're signing |

## Smart Contract Risks

- **Audits don't guarantee safety** — Many audited contracts exploited
- **Unlimited approvals** — Revoke unused approvals regularly
- **New protocols** — Higher risk, start small
- **Fork/clone projects** — Often have hidden modifications

## Red Flags

🚩 Promises of guaranteed returns
🚩 Pressure to act quickly
🚩 Requests for seed phrase
🚩 "Support" contacts you first
🚩 Too-good-to-be-true APY
🚩 Anonymous team on new project
🚩 No audit on DeFi protocol

## If Something Goes Wrong

1. **Revoke approvals immediately** — revoke.cash
2. **Move remaining funds** — To new wallet if seed compromised
3. **Document everything** — For potential reporting
4. **Don't trust "recovery services"** — They're scams too


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "blockchain",
  "displayName": "Blockchain",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770904828459,
    "commit": "https://github.com/openclaw/skills/commit/56e20091e0d1822d37d55bf7890437755db9b16e"
  },
  "history": []
}
```

