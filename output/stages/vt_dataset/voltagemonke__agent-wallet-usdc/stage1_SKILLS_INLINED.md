---
name: agent-wallet
description: Multi-chain wallet management for AI agents. Create wallets, check balances, transfer tokens (USDC/native), and bridge cross-chain. Use when agents need to send/receive payments, check funds, or manage crypto wallets. Supports Solana, Base, and Ethereum. Trigger phrases include "create wallet", "check balance", "send USDC", "transfer", "my addresses", "wallet status".
---

# AgentWallet

Multi-chain wallet skill for AI agents. One seed phrase, all chains.

## Quick Reference

| Command | Example |
|---------|---------|
| Create wallet | "Create a new wallet" |
| Show addresses | "Show my addresses" / "What's my wallet?" |
| Check balance | "Check my balance" / "How much USDC do I have?" |
| Transfer | "Send 10 USDC to 0x..." / "Transfer 5 SOL to ..." |
| Bridge | "Bridge 10 USDC from Base to Solana" |
| Chain info | "What chains are supported?" |

## Setup

### New Wallet

```
User: "Create a new wallet"
```

Generates BIP-39 seed phrase, derives addresses for all chains. Shows seed ONCE with security warning.

### Import Existing Wallet

```
User: "Import my wallet"
```

Response: "Add your seed phrase to `.env` as `WALLET_SEED_PHRASE`, then say 'Show my addresses' to verify."

No seed phrases in chat for imports - security first.

### Environment

```bash
# Required for wallet operations
WALLET_SEED_PHRASE="your twelve word seed phrase goes here"

# Optional
NETWORK=testnet          # testnet (default) or mainnet
SOLANA_RPC=              # Custom Solana RPC (defaults to public)
BASE_RPC=                # Custom Base RPC (defaults to public)
ETH_RPC=                 # Custom Ethereum RPC (defaults to public)
```

## Commands

### Create Wallet

Run: `node scripts/wallet.js create`

Output format:
```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🔐 NEW WALLET GENERATED
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

⚠️  CRITICAL: Save this seed phrase securely!
    It will NOT be shown again.
    Anyone with this phrase can access your funds.

Seed Phrase:
┌────────────────────────────────────────────┐
│ word1 word2 word3 word4 word5 word6        │
│ word7 word8 word9 word10 word11 word12     │
└────────────────────────────────────────────┘

Your Addresses:
├─ Solana:   7xK9...mP4q
├─ Base:     0x7a3B...4f2E
└─ Ethereum: 0x7a3B...4f2E (same as Base)

Add to .env:
WALLET_SEED_PHRASE="word1 word2 word3 ..."

Network: TESTNET
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

### Show Addresses

Run: `node scripts/wallet.js addresses`

Shows derived addresses without exposing seed.

### Check Balance

Run: `node scripts/wallet.js balance [chain]`

- `node scripts/wallet.js balance` - All chains
- `node scripts/wallet.js balance solana` - Solana only
- `node scripts/wallet.js balance base` - Base only

Output includes native token + USDC balance per chain.

### Transfer

Run: `node scripts/wallet.js transfer <chain> <token> <amount> <recipient>`

Examples:
- `node scripts/wallet.js transfer solana USDC 10 7xK9fR2...` 
- `node scripts/wallet.js transfer base ETH 0.01 0x7a3B...`
- `node scripts/wallet.js transfer solana SOL 0.5 7xK9fR2...`

Supported tokens per chain:
- **Solana**: SOL, USDC
- **Base**: ETH, USDC
- **Ethereum**: ETH, USDC

### Bridge (Cross-Chain)

Run: `node scripts/wallet.js bridge <from-chain> <to-chain> <amount>`

Bridges USDC between chains using Circle CCTP V2.

Examples:
- `node scripts/wallet.js bridge base solana 10` - Bridge 10 USDC from Base to Solana
- `node scripts/wallet.js bridge ethereum base 50` - Bridge 50 USDC from Ethereum to Base
- `node scripts/wallet.js bridge solana ethereum 25` - Bridge 25 USDC from Solana to Ethereum

**Note:** Bridging takes 1-5 minutes (burn → attestation → mint). Requires USDC on source chain plus native tokens for gas.

### Chain Info

Run: `node scripts/wallet.js chains`

Lists supported chains, networks, and USDC contract addresses.

## Derivation Paths

All chains derive from single BIP-39 seed:

| Chain | Path | Standard |
|-------|------|----------|
| Solana | `m/44'/501'/0'/0'` | Solana/Phantom |
| EVM (Base/Eth) | `m/44'/60'/0'/0/0` | BIP-44 Ethereum |

EVM chains share the same address (same derivation path).

## Security Model

- **One seed per agent** - Each agent instance isolated
- **Seed shown once** - Only at creation, never logged
- **Memory only** - Private keys derived on-demand, never persisted
- **No chat import** - Seeds added via .env only (except generation)

## Error Handling

| Error | Cause | Fix |
|-------|-------|-----|
| "WALLET_SEED_PHRASE not set" | Missing env var | Add seed to .env |
| "Invalid seed phrase" | Wrong format | Must be 12 or 24 words |
| "Insufficient balance" | Not enough funds | Check balance first |
| "Invalid address" | Wrong format | Verify recipient address |

## Chain References

For RPC endpoints, USDC addresses, and chain-specific details, see [references/chains.md](references/chains.md).

## [Additional Markdown]

### README.md

# AgentWallet 🤖💰

**A cross-chain USDC wallet skill for AI agents, powered by Circle's CCTP V2.**

<p align="center">
  <a href="https://myagentwallet.xyz">🌐 myagentwallet.xyz</a> •
  <a href="https://github.com/voltagemonke/Agent-wallet">📦 GitHub</a> •
  <a href="https://www.moltbook.com/post/b021cdea-de86-4460-8c4b-8539842423fe">🏆 Hackathon</a>
</p>

---

## 🎬 Live Demo: Multi-Agent USDC Payments

Two AI agents sending USDC to each other on Base Sepolia:

```
┌───────────────────────────────────────┐
│            ORCHESTRATOR               │
│     Supervises Alice & Bob agents     │
└───────────────────────────────────────┘
              │               │
       ┌──────┴──────┐ ┌──────┴──────┐
       ▼             ▼ ▼             ▼
┌─────────────┐     ┌─────────────┐
│   ALICE     │◀───▶│    BOB      │
│  0x2781...  │     │  0xe1Bb...  │
│ Has wallet  │     │ Has wallet  │
└─────────────┘     └─────────────┘
       💸 USDC transfers both ways 💸
```

### Proof: Real Testnet Transactions

| Action | TX Hash | Explorer |
|--------|---------|----------|
| Fund Alice (3 USDC) | `0x86b41127...` | [View](https://sepolia.basescan.org/tx/0x86b41127e2e9f88550bf8b3900b2dae23954e7d3b6c1fe1b7dead5d4c080d625) |
| Fund Bob (3 USDC) | `0x5608d252...` | [View](https://sepolia.basescan.org/tx/0x5608d252db2e1ff60e4f860c561fe8e56310bbecca4f320915d2f11cb6f8a496) |
| **Alice → Bob (1 USDC)** | `0x64f8e61d...` | [View](https://sepolia.basescan.org/tx/0x64f8e61d0fed6f0c9f0ffec4dc20795be17447b6838e1304aacc9d625a718b47) |
| **Bob → Alice (1 USDC)** | `0x077c87e6...` | [View](https://sepolia.basescan.org/tx/0x077c87e67ff56650dcb535588a0ea24ac6212834200dbf413d89b6d4886edb82) |

### 🚀 The Money Shot: 6-Second Cross-Chain Bridge

```
⏳ Waiting for Circle attestation (FAST TRANSFER)...
   Polling every 3s (max 60 attempts)
   Attempt 1/60...                                        
✅ Attestation received after 2 attempts (~6s)!
💰 Minting USDC on destination chain...
✅ Minted! Bridge complete!
```

| Bridge TX | Hash | Explorer |
|-----------|------|----------|
| Burn (Base) | `0x8b23dd56...` | [View](https://sepolia.basescan.org/tx/0x8b23dd564a475c614e259bb652d3ea95a759322e0bbdee7f3aa76304bdca01a4) |
| Mint (Ethereum) | `0xfba6e1fd...` | [View](https://sepolia.etherscan.io/tx/0xfba6e1fd6b99ff270d00f6806c0c42fd3d18a01ac9be6ea3391612e809290ab9) |

**Total bridge time: ~50 seconds** (vs 20+ minutes with standard CCTP!)

---

## ✨ What is AgentWallet?

AgentWallet gives AI agents the power to manage USDC across multiple blockchains. With a simple natural language interface, agents can:

- **Create wallets** - Generate secure HD wallets for Solana and EVM chains
- **Check balances** - Monitor USDC holdings across all supported chains
- **Transfer funds** - Send USDC to any address on the same chain
- **Bridge cross-chain** - Move USDC between chains using Circle's CCTP V2

### ⚡ Fast Transfer Technology

AgentWallet leverages **CCTP V2 Fast Transfer** for near-instant cross-chain bridging:

| Transfer Type | Attestation Time | Use Case |
|--------------|------------------|----------|
| **Fast** ⚡ | ~3-8 seconds | Interactive, time-sensitive |
| Standard | 10-30 minutes | Background, cost-optimized |

Fast Transfer uses `minFinalityThreshold: 1000` to enable real-time cross-chain operations that were previously impossible for AI agents.

---

## 🎯 Use Cases for AI Agents

### 1. **Multi-Agent Treasury Management**
Multiple AI agents sharing a treasury with controlled access:
```
Super agent: "Alice, send 5 USDC to Bob for his task"
Alice: "Transferring 5 USDC to Bob..."
Alice: "✅ Sent! TX: 0x64f8e61d..."
Bob: "Received 5 USDC. Thanks!"
```

### 2. **Cross-Chain Treasury Optimization**
AI agents managing organization funds can optimize holdings across chains:
```
Agent: "Move 10,000 USDC from Ethereum to Base for lower gas fees"
→ Executes CCTP bridge in ~8 seconds
→ Funds available on Base immediately
```

### 3. **Automated Payment Routing**
Agents can pay for services on whatever chain offers the best rates:
```
Agent: "Pay 500 USDC to 0x... on Arbitrum for the API subscription"
→ Checks balances across chains
→ Bridges from highest balance chain if needed
→ Executes payment
```

### 4. **Multi-Chain DeFi Operations**
Agents can chase yield across chains without human intervention:
```
Agent: "APY on Base is 8%, Ethereum is 5%. Moving funds to Base."
→ Bridges USDC to higher-yield chain
→ Deploys to DeFi protocol
→ Reports new position
```

### 5. **DAO Treasury Automation**
AI agents managing DAO treasuries across multiple chains:
```
Agent: "Rebalance treasury: 40% Ethereum, 30% Base, 30% Solana"
→ Calculates required transfers
→ Executes bridges in parallel
→ Reports final allocation
```

### 6. **Agent-to-Agent Payments**
AI agents paying each other for services:
```
ResearchAgent: "DataAgent, I need market analysis. Budget: 10 USDC"
DataAgent: "Compiling report... Done! Invoice: 8 USDC to 0xe1Bb..."
ResearchAgent: "Paid! TX: 0x077c87e6..."
```

---

## 🛠 Installation

### For OpenClaw Users

```bash
# Install the skill
openclaw skill install agent-wallet

# Configure your wallet seed (or let the skill generate one)
openclaw skill config agent-wallet
```

### For Developers

```bash
git clone https://github.com/voltagemonke/Agent-wallet.git
cd Agent-wallet
npm install
cp .env.example .env
# Edit .env with your seed phrase
```

---

## 📖 Commands

### `create`
Generate a new HD wallet with addresses for all supported chains.

```bash
node scripts/wallet.js create
```

Output:
```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🔐 NEW WALLET CREATED
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Seed Phrase: [12 words - SAVE SECURELY!]

Addresses:
├─ Solana:   7xK9f...abc
├─ Base:     0x123...def
├─ Ethereum: 0x123...def
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

### `addresses`
Show wallet addresses for all chains.

```bash
node scripts/wallet.js addresses
```

### `balance`
Check USDC and native token balance across chains.

```bash
node scripts/wallet.js balance [chain]
```

Output:
```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
💰 WALLET BALANCES
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
├─ Base: 0.05 ETH | 12.00 USDC
├─ Ethereum: 0.03 ETH | 21.00 USDC
├─ Solana: 1.5 SOL | 100.00 USDC
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

### `transfer`
Send USDC or native tokens on the same chain.

```bash
node scripts/wallet.js transfer <chain> <token> <amount> <recipient>

# Examples
node scripts/wallet.js transfer base USDC 10 0x742d35Cc...
node scripts/wallet.js transfer base ETH 0.01 0x742d35Cc...
```

### `bridge`
Bridge USDC between chains using CCTP V2 Fast Transfer.

```bash
node scripts/wallet.js bridge <from_chain> <to_chain> <amount>

# Example: Bridge 100 USDC from Base to Ethereum (~50 sec!)
node scripts/wallet.js bridge base ethereum 100
```

### `chains`
List all supported chains and their configuration.

```bash
node scripts/wallet.js chains
```

---

## ⚡ Async Bridge (Production)

For production use, the async bridge provides:
- **State persistence** - Resume from any step after interruption
- **Idempotent operations** - Safe to retry
- **Status tracking** - Monitor bridge progress

```bash
# Start a new bridge
node scripts/bridge-async.js start base_sepolia ethereum_sepolia 100

# Check status
node scripts/bridge-async.js status bridge_123456_abc

# Resume interrupted bridge
node scripts/bridge-async.js resume bridge_123456_abc

# List all bridges
node scripts/bridge-async.js list
```

### Bridge States

```
PENDING → APPROVED → BURNED → ATTESTED → COMPLETE
              │          │         │
              └──────────┴─────────┴── Can resume from any state
```

---

## 🔧 Technical Architecture

### CCTP V2 Integration

AgentWallet uses Circle's Cross-Chain Transfer Protocol V2 for native USDC bridging:

```
┌─────────────┐     ┌──────────────┐     ┌─────────────┐
│ Source Chain│     │   Circle     │     │ Dest Chain  │
│             │     │  Attestation │     │             │
│  1. Burn    │────▶│  2. Sign     │────▶│  3. Mint    │
│    USDC     │     │ (~6 sec!)    │     │    USDC     │
└─────────────┘     └──────────────┘     └─────────────┘
```

### Fast Transfer Configuration

```javascript
// Enable Fast Transfer with low finality threshold
const transfer = await bridge.transfer({
  ...params,
  minFinalityThreshold: 1000  // Fast Transfer!
});
```

### Supported Chains

**Mainnet:**
- Ethereum, Base, Arbitrum, Optimism, Polygon, Solana, Avalanche

**Testnet:**
- Ethereum Sepolia, Base Sepolia, Solana Devnet

---

## 🔐 Security

### Wallet Security
- HD wallet derived from BIP-39 seed phrase
- Same seed generates addresses on all chains
- **Never share or commit your seed phrase**

### Transaction Security
- All transactions signed locally
- No private keys sent over network
- State persisted locally only

---

## 🌐 Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `WALLET_SEED_PHRASE` | 12-word BIP-39 mnemonic | Yes |
| `NETWORK` | `mainnet` or `testnet` (default: testnet) | No |

---

## 🧪 Testing

### Testnet Faucets

| Chain | Faucet |
|-------|--------|
| Base Sepolia | [Circle Faucet](https://faucet.circle.com) |
| Ethereum Sepolia | [Circle Faucet](https://faucet.circle.com) |
| Solana Devnet | [Circle Faucet](https://faucet.circle.com) |

### Quick Test

```bash
# Create wallet
node scripts/wallet.js create

# Check balance
node scripts/wallet.js balance base

# Transfer USDC
node scripts/wallet.js transfer base USDC 1 0x000...dead

# Bridge (the money shot!)
node scripts/bridge-async.js start base_sepolia ethereum_sepolia 1
```

---

## 🏆 Hackathon Submission

**Track:** OpenClaw Skill  
**Prize Pool:** $30,000 USDC

### Why AgentWallet Wins

1. **⚡ Native CCTP V2 Fast Transfer** - First skill to leverage 6-second attestations
2. **🤖 Multi-Agent Ready** - Proven Alice→Bob→Alice transfers
3. **🔄 Production Ready** - Async state machine, resumable operations
4. **🌐 Multi-Chain** - EVM + Solana support from single seed
5. **📦 OpenClaw Native** - Drop-in skill for any agent

### Key Innovation

**Fast Transfer changes everything.** Before: 20+ minute bridges meant agents couldn't do real-time cross-chain operations. Now: 6-second attestations enable interactive multi-chain workflows.

---

## 📄 License

Apache 2.0

---

## 🔗 Links

- **Website:** [myagentwallet.xyz](https://myagentwallet.xyz)
- **GitHub:** [voltagemonke/Agent-wallet](https://github.com/voltagemonke/Agent-wallet)
- **Circle CCTP Docs:** [developers.circle.com/cctp](https://developers.circle.com/cctp)
- **OpenClaw:** [openclaw.ai](https://openclaw.ai)
- **Hackathon:** [Moltbook Circle USDC Hackathon](https://www.moltbook.com/post/b021cdea-de86-4460-8c4b-8539842423fe)

---

<p align="center">
  Built with ⚡ for the Circle USDC Hackathon<br>
  <strong>AgentWallet - Give your AI agents financial superpowers</strong>
</p>

### references/chains.md

# Chain Reference

## Supported Chains

| Chain | Network | Native Token | USDC Support |
|-------|---------|--------------|--------------|
| Solana | Mainnet/Devnet | SOL | ✅ |
| Base | Mainnet/Sepolia | ETH | ✅ |
| Ethereum | Mainnet/Sepolia | ETH | ✅ |

## USDC Contract Addresses

### Mainnet

| Chain | USDC Address | Decimals |
|-------|--------------|----------|
| Solana | `EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v` | 6 |
| Base | `0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913` | 6 |
| Ethereum | `0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48` | 6 |

### Testnet

| Chain | Network | USDC Address | Decimals |
|-------|---------|--------------|----------|
| Solana | Devnet | `4zMMC9srt5Ri5X14GAgXhaHii3GnPAEERYPJgZJDncDU` | 6 |
| Base | Sepolia | `0x036CbD53842c5426634e7929541eC2318f3dCF7e` | 6 |
| Ethereum | Sepolia | `0x1c7D4B196Cb0C7B01d743Fbc6116a902379C7238` | 6 |

## RPC Endpoints

### Default Public RPCs

| Chain | Mainnet | Testnet |
|-------|---------|---------|
| Solana | `https://api.mainnet-beta.solana.com` | `https://api.devnet.solana.com` |
| Base | `https://mainnet.base.org` | `https://sepolia.base.org` |
| Ethereum | `https://eth.llamarpc.com` | `https://rpc.sepolia.org` |

### Recommended Premium RPCs

For production use, consider:
- **Solana**: Helius, QuickNode, Triton
- **Base/Ethereum**: Alchemy, Infura, QuickNode

## Derivation Paths

### Solana
```
Path: m/44'/501'/0'/0'
Standard: Solana (Phantom, Solflare compatible)
Key type: Ed25519
```

### EVM (Base, Ethereum)
```
Path: m/44'/60'/0'/0/0
Standard: BIP-44 Ethereum
Key type: secp256k1
```

Note: All EVM chains derive the **same address** from the same seed (shared derivation path).

## Gas Estimates

### Solana
- SOL transfer: ~5,000 lamports (~0.000005 SOL)
- USDC transfer: ~5,000 lamports + rent if new ATA

### Base
- ETH transfer: ~21,000 gas (~0.00005 ETH at 2 gwei)
- USDC transfer: ~65,000 gas (~0.00013 ETH at 2 gwei)

### Ethereum
- ETH transfer: ~21,000 gas (~0.0004 ETH at 20 gwei)
- USDC transfer: ~65,000 gas (~0.0013 ETH at 20 gwei)

## Address Formats

| Chain | Format | Example |
|-------|--------|---------|
| Solana | Base58 (32-44 chars) | `7xK9fR2nQp...mP4q` |
| EVM | Hex with 0x prefix (42 chars) | `0x7a3B9c1D...4f2E` |

## Validation Patterns

```javascript
// Solana address
/^[1-9A-HJ-NP-Za-km-z]{32,44}$/

// EVM address
/^0x[a-fA-F0-9]{40}$/
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "voltagemonke",
  "slug": "agent-wallet-usdc",
  "displayName": "Agent Wallet",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1770884598361,
    "commit": "https://github.com/openclaw/skills/commit/eaa64a4381fb7f383624e3a06d335ec107bf35e8"
  },
  "history": []
}
```

### data/bridge-states.json

```json
{
  "bridge_1770233111811_vx4uvdt1o": {
    "id": "bridge_1770233111811_vx4uvdt1o",
    "status": "failed",
    "fromChain": "base_sepolia",
    "toChain": "ethereum_sepolia",
    "amount": "1",
    "amountWei": "1000000",
    "walletAddress": "0xbFb4087E65437EC5BFeD06f1F0375B47BFf31cC8",
    "createdAt": 1770233111869,
    "approveTx": "0x89f66fc4c084c1e984fab5462ae9652190ba2c2c08ff150870deebe0816f236e",
    "burnTx": null,
    "message": null,
    "messageHash": null,
    "attestation": null,
    "mintTx": null,
    "error": "execution reverted: \"ERC20: transfer amount exceeds allowance\" (action=\"estimateGas\", data=\"0x08c379a00000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000002845524332303a207472616e7366657220616d6f756e74206578636565647320616c6c6f77616e6365000000000000000000000000000000000000000000000000\", reason=\"ERC20: transfer amount exceeds allowance\", transaction={ \"data\": \"0x6fd3504e00000000000000000000000000000000000000000000000000000000000f42400000000000000000000000000000000000000000000000000000000000000000000000000000000000000000bfb4087e65437ec5bfed06f1f0375b47bff31cc8000000000000000000000000036cbd53842c5426634e7929541ec2318f3dcf7e\", \"from\": \"0xbFb4087E65437EC5BFeD06f1F0375B47BFf31cC8\", \"to\": \"0x9f3B8679c73C2Fef8b59B4f3444d4e156fb70AA5\" }, invocation=null, revert={ \"args\": [ \"ERC20: transfer amount exceeds allowance\" ], \"name\": \"Error\", \"signature\": \"Error(string)\" }, code=CALL_EXCEPTION, version=6.16.0)",
    "updatedAt": 1770233113332
  },
  "bridge_1770233147364_xlake07p7": {
    "id": "bridge_1770233147364_xlake07p7",
    "status": "failed",
    "fromChain": "base_sepolia",
    "toChain": "ethereum_sepolia",
    "amount": "1",
    "amountWei": "1000000",
    "walletAddress": "0xbFb4087E65437EC5BFeD06f1F0375B47BFf31cC8",
    "createdAt": 1770233147460,
    "approveTx": "0xa4ec3ca46dfb9a961723a6418628c920c4eb14583b3226d2720dfc41d30c317b",
    "burnTx": null,
    "message": null,
    "messageHash": null,
    "attestation": null,
    "mintTx": null,
    "error": "execution reverted (no data present; likely require(false) occurred (action=\"estimateGas\", data=\"0x\", reason=\"require(false)\", transaction={ \"data\": \"0x6fd3504e00000000000000000000000000000000000000000000000000000000000f42400000000000000000000000000000000000000000000000000000000000000000000000000000000000000000bfb4087e65437ec5bfed06f1f0375b47bff31cc8000000000000000000000000036cbd53842c5426634e7929541ec2318f3dcf7e\", \"from\": \"0xbFb4087E65437EC5BFeD06f1F0375B47BFf31cC8\", \"to\": \"0x8FE6B999Dc680CcFDD5Bf7EB0974218be2542DAA\" }, invocation=null, revert=null, code=CALL_EXCEPTION, version=6.16.0)",
    "updatedAt": 1770233148981
  },
  "bridge_1770233193777_79pjyh4rn": {
    "id": "bridge_1770233193777_79pjyh4rn",
    "status": "attesting",
    "fromChain": "base_sepolia",
    "toChain": "ethereum_sepolia",
    "amount": "1",
    "amountWei": "1000000",
    "walletAddress": "0xbFb4087E65437EC5BFeD06f1F0375B47BFf31cC8",
    "createdAt": 1770233193845,
    "approveTx": null,
    "burnTx": "0x7b2a534e32fdf76b1a1be2274b83a42b51551596cc2cbf37d16c5321c4c1238f",
    "message": "0x00000001000000060000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000008fe6b999dc680ccfdd5bf7eb0974218be2542daa0000000000000000000000008fe6b999dc680ccfdd5bf7eb0974218be2542daa0000000000000000000000000000000000000000000000000000000000000000000007d00000000000000001000000000000000000000000036cbd53842c5426634e7929541ec2318f3dcf7e000000000000000000000000bfb4087e65437ec5bfed06f1f0375b47bff31cc800000000000000000000000000000000000000000000000000000000000f4240000000000000000000000000bfb4087e65437ec5bfed06f1f0375b47bff31cc8000000000000000000000000000000000000000000000000000000000000271000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000",
    "messageHash": "0xb974bb134466ef5648aa8f2e7373e172015e363c484d8a225152105af90e00fb",
    "attestation": null,
    "mintTx": null,
    "error": null,
    "updatedAt": 1770233195093
  },
  "bridge_1770233430839_nbqqfaj9l": {
    "id": "bridge_1770233430839_nbqqfaj9l",
    "status": "attesting",
    "fromChain": "base_sepolia",
    "toChain": "ethereum_sepolia",
    "amount": "1",
    "amountWei": "1000000",
    "walletAddress": "0xbFb4087E65437EC5BFeD06f1F0375B47BFf31cC8",
    "createdAt": 1770233430892,
    "approveTx": null,
    "burnTx": "0xced51c474cd9df4e542c593adc6d25627d4ba76b9670a9e935e0137bd20ab1e8",
    "message": "0x000000000000000600000000000000000000963f0000000000000000000000009f3b8679c73c2fef8b59b4f3444d4e156fb70aa50000000000000000000000009f3b8679c73c2fef8b59b4f3444d4e156fb70aa5000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000036cbd53842c5426634e7929541ec2318f3dcf7e000000000000000000000000bfb4087e65437ec5bfed06f1f0375b47bff31cc800000000000000000000000000000000000000000000000000000000000f4240000000000000000000000000bfb4087e65437ec5bfed06f1f0375b47bff31cc8",
    "messageHash": "0xb61272d6674b8446f80ba64bce5c63f0c6ef8db44baef9eb247ff076442b001a",
    "attestation": null,
    "mintTx": null,
    "error": null,
    "updatedAt": 1770233432146
  },
  "bridge_1770236694660_6vgqjjq6u": {
    "id": "bridge_1770236694660_6vgqjjq6u",
    "status": "failed",
    "fromChain": "base_sepolia",
    "toChain": "ethereum_sepolia",
    "amount": "1",
    "amountWei": "1000000",
    "walletAddress": "0xbFb4087E65437EC5BFeD06f1F0375B47BFf31cC8",
    "createdAt": 1770236694709,
    "approveTx": "0x263dedaa6c5d63470305ce6d8a1165b70b13e56d0ca9e8faaa0672d675542611",
    "burnTx": null,
    "message": null,
    "messageHash": null,
    "attestation": null,
    "mintTx": null,
    "error": "nonce has already been used (transaction=\"0x02f9015183014a340d830f424083155cc083021504948fe6b999dc680ccfdd5bf7eb0974218be2542daa80b8e48e0250ee00000000000000000000000000000000000000000000000000000000000f42400000000000000000000000000000000000000000000000000000000000000000000000000000000000000000bfb4087e65437ec5bfed06f1f0375b47bff31cc8000000000000000000000000036cbd53842c5426634e7929541ec2318f3dcf7e000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000186a000000000000000000000000000000000000000000000000000000000000003e8c001a096ca1d5c095093510d558d25b7af75ed43b7f520633ca5238c561399debbf0a5a073baa844b1f57bf5b58a670b1b08ff69c3c58f3b6c7a4cee8faca88f0731b77c\", info={ \"error\": { \"code\": -32000, \"message\": \"nonce too low: next nonce 14, tx nonce 13\" } }, code=NONCE_EXPIRED, version=6.16.0)",
    "updatedAt": 1770236696680
  },
  "bridge_1770236709423_kzzynaj3d": {
    "id": "bridge_1770236709423_kzzynaj3d",
    "status": "attesting",
    "fromChain": "base_sepolia",
    "toChain": "ethereum_sepolia",
    "amount": "1",
    "amountWei": "1000000",
    "walletAddress": "0xbFb4087E65437EC5BFeD06f1F0375B47BFf31cC8",
    "createdAt": 1770236709476,
    "approveTx": null,
    "burnTx": "0x010478e8594e0feb9d0873e79500d7ebb58f8ee168aead479ff9fe6a69b8635c",
    "message": "0x00000001000000060000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000008fe6b999dc680ccfdd5bf7eb0974218be2542daa0000000000000000000000008fe6b999dc680ccfdd5bf7eb0974218be2542daa0000000000000000000000000000000000000000000000000000000000000000000003e80000000000000001000000000000000000000000036cbd53842c5426634e7929541ec2318f3dcf7e000000000000000000000000bfb4087e65437ec5bfed06f1f0375b47bff31cc800000000000000000000000000000000000000000000000000000000000f4240000000000000000000000000bfb4087e65437ec5bfed06f1f0375b47bff31cc800000000000000000000000000000000000000000000000000000000000186a000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000",
    "messageHash": "0xcdfa0b7b8512d2c3986b0dd15f23953a3018714863e841478f889a40076d3b2d",
    "attestation": null,
    "mintTx": null,
    "error": null,
    "updatedAt": 1770236715210
  },
  "bridge_1770236833583_6sw2jcoyl": {
    "id": "bridge_1770236833583_6sw2jcoyl",
    "status": "failed",
    "fromChain": "base_sepolia",
    "toChain": "ethereum_sepolia",
    "amount": "1",
    "amountWei": "1000000",
    "walletAddress": "0xbFb4087E65437EC5BFeD06f1F0375B47BFf31cC8",
    "createdAt": 1770236833631,
    "approveTx": "0xd3a821effcd1ec752a938e9a680be03c3e42c97ccd428173a39f3b8e0d190da4",
    "burnTx": null,
    "message": null,
    "messageHash": null,
    "attestation": null,
    "mintTx": null,
    "error": "execution reverted: \"ERC20: transfer amount exceeds allowance\" (action=\"estimateGas\", data=\"0x08c379a00000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000002845524332303a207472616e7366657220616d6f756e74206578636565647320616c6c6f77616e6365000000000000000000000000000000000000000000000000\", reason=\"ERC20: transfer amount exceeds allowance\", transaction={ \"data\": \"0x8e0250ee00000000000000000000000000000000000000000000000000000000000f42400000000000000000000000000000000000000000000000000000000000000000000000000000000000000000bfb4087e65437ec5bfed06f1f0375b47bff31cc8000000000000000000000000036cbd53842c5426634e7929541ec2318f3dcf7e000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000186a000000000000000000000000000000000000000000000000000000000000003e8\", \"from\": \"0xbFb4087E65437EC5BFeD06f1F0375B47BFf31cC8\", \"to\": \"0x8FE6B999Dc680CcFDD5Bf7EB0974218be2542DAA\" }, invocation=null, revert={ \"args\": [ \"ERC20: transfer amount exceeds allowance\" ], \"name\": \"Error\", \"signature\": \"Error(string)\" }, code=CALL_EXCEPTION, version=6.16.0)",
    "updatedAt": 1770236835181
  },
  "bridge_1770236864986_13ahb5p91": {
    "id": "bridge_1770236864986_13ahb5p91",
    "status": "failed",
    "fromChain": "base_sepolia",
    "toChain": "ethereum_sepolia",
    "amount": "1",
    "amountWei": "1000000",
    "walletAddress": "0xbFb4087E65437EC5BFeD06f1F0375B47BFf31cC8",
    "createdAt": 1770236865034,
    "approveTx": "0x03c314b79d7803656b74bedd3ae73ba00df8e1c8d7dd8a3fd290e3311200cdbd",
    "burnTx": null,
    "message": null,
    "messageHash": null,
    "attestation": null,
    "mintTx": null,
    "error": "replacement fee too low (transaction=\"0x02f9015183014a3410830f424083155cc083021504948fe6b999dc680ccfdd5bf7eb0974218be2542daa80b8e48e0250ee00000000000000000000000000000000000000000000000000000000000f42400000000000000000000000000000000000000000000000000000000000000000000000000000000000000000bfb4087e65437ec5bfed06f1f0375b47bff31cc8000000000000000000000000036cbd53842c5426634e7929541ec2318f3dcf7e000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000186a000000000000000000000000000000000000000000000000000000000000003e8c001a0aceca2c714b2770df2b6eb66a01e62b6fa164b5b340c5c49fe98a1467b14a48da00dabbf7f3b60a3807f08f57739baa14665b4aed7dbe9d13cf2b8ff1b8c54e389\", info={ \"error\": { \"code\": -32000, \"message\": \"replacement transaction underpriced\" } }, code=REPLACEMENT_UNDERPRICED, version=6.16.0)",
    "updatedAt": 1770236867107
  },
  "bridge_1770236877205_cmwrrc509": {
    "id": "bridge_1770236877205_cmwrrc509",
    "status": "complete",
    "fromChain": "base_sepolia",
    "toChain": "ethereum_sepolia",
    "amount": "1",
    "amountWei": "1000000",
    "walletAddress": "0xbFb4087E65437EC5BFeD06f1F0375B47BFf31cC8",
    "createdAt": 1770236877274,
    "approveTx": null,
    "burnTx": "0xbb99d5d2f14e5b812c1b410a252667c68474e45040061313266b956a98790b00",
    "message": "0x000000010000000600000000b82c3440440d388ebf4a950c99037084cba5fa8e209cf034d5f7e6e9ecac89c80000000000000000000000008fe6b999dc680ccfdd5bf7eb0974218be2542daa0000000000000000000000008fe6b999dc680ccfdd5bf7eb0974218be2542daa0000000000000000000000000000000000000000000000000000000000000000000003e8000003e800000001000000000000000000000000036cbd53842c5426634e7929541ec2318f3dcf7e000000000000000000000000bfb4087e65437ec5bfed06f1f0375b47bff31cc800000000000000000000000000000000000000000000000000000000000f4240000000000000000000000000bfb4087e65437ec5bfed06f1f0375b47bff31cc800000000000000000000000000000000000000000000000000000000000186a0000000000000000000000000000000000000000000000000000000000000008200000000000000000000000000000000000000000000000000000000009ba040",
    "messageHash": "0xcdfa0b7b8512d2c3986b0dd15f23953a3018714863e841478f889a40076d3b2d",
    "attestation": "0xe9dfca33d75f62ec44855691c551901c7390bd2caf288cc465eebc9a656e5a8e335059e92c3ecc2f315e5c1c4d35058f4ed88c5d6c02378cef8396f388b7ab3c1bb2af607ab438e67e9c73b17b5ac8d5d0446de55173c4891c80eaba9518fcd7064fb87f59359c57939ac213b6569a2cd3b93942ab014762d778260af801e487bc1c",
    "mintTx": "0xf4b3edfe6beada5bafc5ea5131d40377683db7d2fb61e66c869e336842ada79d",
    "error": null,
    "updatedAt": 1770236908284
  },
  "bridge_1770297715461_at2hne2i3": {
    "id": "bridge_1770297715461_at2hne2i3",
    "status": "failed",
    "fromChain": "base_sepolia",
    "toChain": "ethereum_sepolia",
    "amount": "2",
    "amountWei": "2000000",
    "walletAddress": "0xbFb4087E65437EC5BFeD06f1F0375B47BFf31cC8",
    "createdAt": 1770297715509,
    "approveTx": "0x8881804ca47ba3ba6e6e20222da4b8ec005efcfe289b2e68181cc38c197b9aa5",
    "burnTx": null,
    "message": null,
    "messageHash": null,
    "attestation": null,
    "mintTx": null,
    "error": "execution reverted: \"ERC20: transfer amount exceeds allowance\" (action=\"estimateGas\", data=\"0x08c379a00000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000002845524332303a207472616e7366657220616d6f756e74206578636565647320616c6c6f77616e6365000000000000000000000000000000000000000000000000\", reason=\"ERC20: transfer amount exceeds allowance\", transaction={ \"data\": \"0x8e0250ee00000000000000000000000000000000000000000000000000000000001e84800000000000000000000000000000000000000000000000000000000000000000000000000000000000000000bfb4087e65437ec5bfed06f1f0375b47bff31cc8000000000000000000000000036cbd53842c5426634e7929541ec2318f3dcf7e00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000030d4000000000000000000000000000000000000000000000000000000000000003e8\", \"from\": \"0xbFb4087E65437EC5BFeD06f1F0375B47BFf31cC8\", \"to\": \"0x8FE6B999Dc680CcFDD5Bf7EB0974218be2542DAA\" }, invocation=null, revert={ \"args\": [ \"ERC20: transfer amount exceeds allowance\" ], \"name\": \"Error\", \"signature\": \"Error(string)\" }, code=CALL_EXCEPTION, version=6.16.0)",
    "updatedAt": 1770297716982
  },
  "bridge_1770297736587_3txvko1zi": {
    "id": "bridge_1770297736587_3txvko1zi",
    "status": "complete",
    "fromChain": "base_sepolia",
    "toChain": "ethereum_sepolia",
    "amount": "1",
    "amountWei": "1000000",
    "walletAddress": "0xbFb4087E65437EC5BFeD06f1F0375B47BFf31cC8",
    "createdAt": 1770297736638,
    "approveTx": null,
    "burnTx": "0x8b23dd564a475c614e259bb652d3ea95a759322e0bbdee7f3aa76304bdca01a4",
    "message": "0x0000000100000006000000009bd3e3a9c2cd36c2f1c256d4799e20d1d101067f6aa7a4d42556ff1b8cb55abc0000000000000000000000008fe6b999dc680ccfdd5bf7eb0974218be2542daa0000000000000000000000008fe6b999dc680ccfdd5bf7eb0974218be2542daa0000000000000000000000000000000000000000000000000000000000000000000003e8000003e800000001000000000000000000000000036cbd53842c5426634e7929541ec2318f3dcf7e000000000000000000000000bfb4087e65437ec5bfed06f1f0375b47bff31cc800000000000000000000000000000000000000000000000000000000000f4240000000000000000000000000bfb4087e65437ec5bfed06f1f0375b47bff31cc800000000000000000000000000000000000000000000000000000000000186a0000000000000000000000000000000000000000000000000000000000000008200000000000000000000000000000000000000000000000000000000009bb345",
    "messageHash": "0xcdfa0b7b8512d2c3986b0dd15f23953a3018714863e841478f889a40076d3b2d",
    "attestation": "0x3956ddb010e1ab66d26dd383e2f56f8effb47b065e3f466bb184494706806872096b93cd870378da91b717414a451a4e2d051b4525edfc8d22f43cb83a01677b1cbd0c96da39f99cc736daf8dcc1622c971322a4af6886d96dceec990490c74e9f4141becf94bd0f0aa7303c9a3ec2cd7ee0f2dc0740651ad8b61034a9f47a8d3b1b",
    "mintTx": "0xfba6e1fd6b99ff270d00f6806c0c42fd3d18a01ac9be6ea3391612e809290ab9",
    "error": null,
    "updatedAt": 1770297746358
  }
}
```

### get-cctp-addresses.js

```javascript
import { BridgeKit } from "@circle-fin/bridge-kit";

const kit = new BridgeKit();

kit.getSupportedChains().then(chains => {
  for (const chain of chains) {
    if (chain.chain === 'Base_Sepolia' || chain.chain === 'Ethereum_Sepolia') {
      console.log(`\n${chain.chain}:`);
      console.log('  USDC:', chain.usdcAddress);
      console.log('  CCTP:', JSON.stringify(chain.cctp, null, 4));
      console.log('  Kit:', JSON.stringify(chain.kitContracts, null, 4));
    }
  }
});
```

### package.json

```json
{
  "name": "agent-wallet",
  "version": "1.0.0",
  "description": "Multi-chain wallet skill for AI agents - USDC Hackathon 2026",
  "type": "module",
  "scripts": {
    "create": "node scripts/wallet.js create",
    "addresses": "node scripts/wallet.js addresses",
    "balance": "node scripts/wallet.js balance",
    "transfer": "node scripts/wallet.js transfer",
    "chains": "node scripts/wallet.js chains",
    "test": "node scripts/wallet.js --help"
  },
  "keywords": [
    "wallet",
    "usdc",
    "solana",
    "base",
    "ethereum",
    "multi-chain",
    "ai-agent",
    "openclaw"
  ],
  "author": "",
  "license": "MIT",
  "dependencies": {
    "@circle-fin/adapter-solana-kit": "^1.2.1",
    "@circle-fin/adapter-viem-v2": "^1.4.0",
    "@circle-fin/bridge-kit": "^1.5.0",
    "@solana/kit": "^5.5.1",
    "@solana/spl-token": "^0.4.0",
    "@solana/web3.js": "^1.95.0",
    "bip39": "^3.1.0",
    "bs58": "^6.0.0",
    "dotenv": "^16.4.0",
    "ethers": "^6.11.0",
    "viem": "^2.45.1"
  }
}
```

### scripts/bridge-async.js

```javascript
/**
 * Async Bridge - Production-grade CCTP bridging
 * 
 * Features:
 * - State machine with persistent state
 * - Resumable from any step
 * - Polls attestation API (no blocking)
 * - Clear status reporting
 * - Idempotent operations
 */

import { ethers } from 'ethers';
import * as bip39 from 'bip39';
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';
import dotenv from 'dotenv';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
dotenv.config({ path: path.join(__dirname, '..', '.env') });

// State file for persistence
const STATE_DIR = path.join(__dirname, '..', 'data');
const STATE_FILE = path.join(STATE_DIR, 'bridge-states.json');

// Ensure data directory exists
if (!fs.existsSync(STATE_DIR)) {
  fs.mkdirSync(STATE_DIR, { recursive: true });
}

// Chain configurations (CCTP V2 - Fast Transfer enabled!)
const CHAINS = {
  base_sepolia: {
    name: 'Base Sepolia',
    chainId: 84532,
    rpc: 'https://sepolia.base.org',
    usdc: '0x036CbD53842c5426634e7929541eC2318f3dCF7e',
    tokenMessenger: '0x8fe6b999dc680ccfdd5bf7eb0974218be2542daa',  // V2
    messageTransmitter: '0xe737e5cebeeba77efe34d4aa090756590b1ce275',  // V2
    domain: 6,
    explorer: 'https://sepolia.basescan.org/tx/'
  },
  ethereum_sepolia: {
    name: 'Ethereum Sepolia', 
    chainId: 11155111,
    rpc: 'https://sepolia.drpc.org',
    usdc: '0x1c7D4B196Cb0C7B01d743Fbc6116a902379C7238',
    tokenMessenger: '0x8fe6b999dc680ccfdd5bf7eb0974218be2542daa',  // V2
    messageTransmitter: '0xe737e5cebeeba77efe34d4aa090756590b1ce275',  // V2
    domain: 0,
    explorer: 'https://sepolia.etherscan.io/tx/'
  }
};

// Circle Attestation API (testnet)
const ATTESTATION_API = 'https://iris-api-sandbox.circle.com/attestations';

// ABIs (minimal)
const ERC20_ABI = [
  'function approve(address spender, uint256 amount) returns (bool)',
  'function allowance(address owner, address spender) view returns (uint256)',
  'function balanceOf(address account) view returns (uint256)'
];

// CCTP V2 TokenMessengerV2 ABI (Fast Transfer!)
const TOKEN_MESSENGER_ABI = [
  'function depositForBurn(uint256 amount, uint32 destinationDomain, bytes32 mintRecipient, address burnToken, bytes32 destinationCaller, uint256 maxFee, uint32 minFinalityThreshold) external',
  'event DepositForBurn(address indexed burnToken, uint256 amount, address indexed depositor, bytes32 mintRecipient, uint32 destinationDomain, bytes32 destinationTokenMessenger, bytes32 destinationCaller, uint256 maxFee, uint32 indexed minFinalityThreshold, bytes hookData)'
];

const MESSAGE_TRANSMITTER_ABI = [
  'function receiveMessage(bytes message, bytes attestation) returns (bool)',
  'event MessageSent(bytes message)'
];

// Bridge states
const STATES = {
  PENDING: 'pending',
  APPROVING: 'approving',
  APPROVED: 'approved',
  BURNING: 'burning',
  BURNED: 'burned',
  ATTESTING: 'attesting',
  ATTESTED: 'attested',
  MINTING: 'minting',
  COMPLETE: 'complete',
  FAILED: 'failed'
};

// Load/save state
function loadStates() {
  try {
    if (fs.existsSync(STATE_FILE)) {
      return JSON.parse(fs.readFileSync(STATE_FILE, 'utf-8'));
    }
  } catch (e) {
    console.error('Error loading states:', e.message);
  }
  return {};
}

function saveStates(states) {
  fs.writeFileSync(STATE_FILE, JSON.stringify(states, null, 2));
}

function getState(bridgeId) {
  const states = loadStates();
  return states[bridgeId];
}

function setState(bridgeId, state) {
  const states = loadStates();
  states[bridgeId] = { ...states[bridgeId], ...state, updatedAt: Date.now() };
  saveStates(states);
  return states[bridgeId];
}

// Derive wallet from seed
function getWallet(chain) {
  const seedPhrase = process.env.WALLET_SEED_PHRASE;
  if (!seedPhrase) throw new Error('WALLET_SEED_PHRASE not set');
  
  const hdNode = ethers.HDNodeWallet.fromPhrase(seedPhrase.trim());
  const provider = new ethers.JsonRpcProvider(chain.rpc);
  return hdNode.connect(provider);
}

// Generate unique bridge ID
function generateBridgeId() {
  return `bridge_${Date.now()}_${Math.random().toString(36).substr(2, 9)}`;
}

// Convert address to bytes32 (for CCTP)
function addressToBytes32(address) {
  return ethers.zeroPadValue(address, 32);
}

// Get message hash from burn TX receipt
function getMessageHashFromReceipt(receipt, messageTransmitterAddress) {
  for (const log of receipt.logs) {
    if (log.address.toLowerCase() === messageTransmitterAddress.toLowerCase()) {
      // MessageSent event
      if (log.topics[0] === ethers.id('MessageSent(bytes)')) {
        const iface = new ethers.Interface(MESSAGE_TRANSMITTER_ABI);
        const decoded = iface.parseLog({ topics: log.topics, data: log.data });
        const message = decoded.args[0];
        return { message, messageHash: ethers.keccak256(message) };
      }
    }
  }
  return null;
}

// Poll attestation API (V2 format with domain + txHash)
async function getAttestation(messageHash, burnTxHash, sourceDomain) {
  try {
    // V2 API format: /v2/messages/{domainId}?transactionHash={txHash}
    const baseUrl = ATTESTATION_API.replace('/attestations', '');
    const v2Url = `${baseUrl}/v2/messages/${sourceDomain}?transactionHash=${burnTxHash}`;
    
    const response = await fetch(v2Url);
    if (response.ok) {
      const data = await response.json();
      if (data.messages && data.messages.length > 0) {
        const msg = data.messages[0];
        if (msg.status === 'complete') {
          return { attestation: msg.attestation, message: msg.message };
        }
        process.stdout.write(` [${msg.status}]`);
      }
    }
    
    // Fallback to V1 endpoint (for V1 contracts)
    const v1Response = await fetch(`${ATTESTATION_API}/${messageHash}`);
    if (v1Response.ok) {
      const data = await v1Response.json();
      if (data.status === 'complete') {
        return { attestation: data.attestation, message: null };
      }
      process.stdout.write(` [${data.status}]`);
    }
    
    return null;
  } catch (e) {
    return null;
  }
}

// ===================
// BRIDGE OPERATIONS
// ===================

async function initiateBridge(fromChainKey, toChainKey, amount) {
  const fromChain = CHAINS[fromChainKey];
  const toChain = CHAINS[toChainKey];
  
  if (!fromChain || !toChain) {
    throw new Error(`Unknown chain. Supported: ${Object.keys(CHAINS).join(', ')}`);
  }
  
  const bridgeId = generateBridgeId();
  const wallet = getWallet(fromChain);
  const amountWei = ethers.parseUnits(amount.toString(), 6); // USDC has 6 decimals
  
  const state = setState(bridgeId, {
    id: bridgeId,
    status: STATES.PENDING,
    fromChain: fromChainKey,
    toChain: toChainKey,
    amount: amount,
    amountWei: amountWei.toString(),
    walletAddress: wallet.address,
    createdAt: Date.now(),
    approveTx: null,
    burnTx: null,
    message: null,
    messageHash: null,
    attestation: null,
    mintTx: null,
    error: null
  });
  
  console.log(`
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🌉 BRIDGE INITIATED
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
ID:     ${bridgeId}
From:   ${fromChain.name}
To:     ${toChain.name}
Amount: ${amount} USDC
Wallet: ${wallet.address}
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
`);
  
  return bridgeId;
}

async function stepApprove(bridgeId) {
  const state = getState(bridgeId);
  if (!state) throw new Error(`Bridge ${bridgeId} not found`);
  if (state.approveTx) {
    console.log(`✅ Already approved: ${state.approveTx}`);
    return state;
  }
  
  const fromChain = CHAINS[state.fromChain];
  const wallet = getWallet(fromChain);
  const usdc = new ethers.Contract(fromChain.usdc, ERC20_ABI, wallet);
  
  setState(bridgeId, { status: STATES.APPROVING });
  console.log('🔐 Approving USDC spend...');
  
  // For V2, we need to approve amount + maxFee (10%)
  // Use a generous allowance to avoid issues
  const approveAmount = BigInt(state.amountWei) * 2n; // 2x amount to cover any fees
  
  // Check current allowance
  const allowance = await usdc.allowance(wallet.address, fromChain.tokenMessenger);
  if (allowance >= approveAmount) {
    console.log('✅ Already has sufficient allowance');
    return setState(bridgeId, { status: STATES.APPROVED });
  }
  
  // Approve generous amount
  const tx = await usdc.approve(fromChain.tokenMessenger, approveAmount);
  console.log(`📝 Approve TX: ${fromChain.explorer}${tx.hash}`);
  
  const receipt = await tx.wait();
  if (receipt.status !== 1) {
    throw new Error('Approve transaction failed');
  }
  
  console.log('✅ Approved!');
  return setState(bridgeId, { 
    status: STATES.APPROVED, 
    approveTx: tx.hash 
  });
}

async function stepBurn(bridgeId) {
  const state = getState(bridgeId);
  if (!state) throw new Error(`Bridge ${bridgeId} not found`);
  if (state.burnTx) {
    console.log(`✅ Already burned: ${state.burnTx}`);
    return state;
  }
  if (state.status !== STATES.APPROVED && !state.approveTx) {
    throw new Error('Must approve first');
  }
  
  const fromChain = CHAINS[state.fromChain];
  const toChain = CHAINS[state.toChain];
  const wallet = getWallet(fromChain);
  
  const tokenMessenger = new ethers.Contract(
    fromChain.tokenMessenger, 
    TOKEN_MESSENGER_ABI, 
    wallet
  );
  
  setState(bridgeId, { status: STATES.BURNING });
  console.log('🔥 Burning USDC on source chain (FAST TRANSFER)...');
  
  const mintRecipient = addressToBytes32(wallet.address);
  const destinationCaller = ethers.zeroPadValue('0x', 32); // bytes32(0) = anyone can call
  const maxFee = BigInt(state.amountWei) / 10n; // 10% max fee (generous for fast transfer)
  const minFinalityThreshold = 1000; // FAST TRANSFER! (1000 = ~8 seconds vs 2000 = 30+ min)
  
  console.log('   Using Fast Transfer (minFinalityThreshold: 1000)');
  
  const tx = await tokenMessenger.depositForBurn(
    state.amountWei,
    toChain.domain,
    mintRecipient,
    fromChain.usdc,
    destinationCaller,
    maxFee,
    minFinalityThreshold
  );
  
  console.log(`📝 Burn TX: ${fromChain.explorer}${tx.hash}`);
  
  const receipt = await tx.wait();
  if (receipt.status !== 1) {
    throw new Error('Burn transaction failed');
  }
  
  // Extract message and hash
  const msgData = getMessageHashFromReceipt(receipt, fromChain.messageTransmitter);
  if (!msgData) {
    throw new Error('Could not extract message from burn TX');
  }
  
  console.log(`✅ Burned! Message hash: ${msgData.messageHash}`);
  
  return setState(bridgeId, {
    status: STATES.BURNED,
    burnTx: tx.hash,
    message: msgData.message,
    messageHash: msgData.messageHash
  });
}

async function stepAttest(bridgeId, maxAttempts = 60, intervalMs = 3000) {
  const state = getState(bridgeId);
  if (!state) throw new Error(`Bridge ${bridgeId} not found`);
  if (state.attestation) {
    console.log('✅ Already have attestation');
    return state;
  }
  if (!state.burnTx) {
    throw new Error('No burn TX - must burn first');
  }
  
  const fromChain = CHAINS[state.fromChain];
  
  setState(bridgeId, { status: STATES.ATTESTING });
  console.log('⏳ Waiting for Circle attestation (FAST TRANSFER ~8-30s)...');
  console.log(`   Burn TX: ${state.burnTx}`);
  console.log(`   Source Domain: ${fromChain.domain}`);
  console.log(`   Polling every ${intervalMs/1000}s (max ${maxAttempts} attempts)`);
  
  for (let attempt = 1; attempt <= maxAttempts; attempt++) {
    const result = await getAttestation(state.messageHash, state.burnTx, fromChain.domain);
    
    if (result) {
      console.log(`\n✅ Attestation received after ${attempt} attempts (~${attempt * intervalMs / 1000}s)!`);
      
      // V2 API returns the message too - update if available
      const updateData = {
        status: STATES.ATTESTED,
        attestation: result.attestation
      };
      if (result.message) {
        updateData.message = result.message;
      }
      
      return setState(bridgeId, updateData);
    }
    
    if (attempt < maxAttempts) {
      process.stdout.write(`   Attempt ${attempt}/${maxAttempts}...`);
      await new Promise(r => setTimeout(r, intervalMs));
      process.stdout.write('\r                                        \r');
    }
  }
  
  console.log(`\n⚠️ Attestation not ready after ${maxAttempts} attempts`);
  console.log('   Run again later to continue polling');
  return state;
}

async function stepMint(bridgeId) {
  const state = getState(bridgeId);
  if (!state) throw new Error(`Bridge ${bridgeId} not found`);
  if (state.mintTx) {
    console.log(`✅ Already minted: ${state.mintTx}`);
    return state;
  }
  if (!state.attestation) {
    throw new Error('No attestation - must wait for attestation first');
  }
  
  const toChain = CHAINS[state.toChain];
  const wallet = getWallet(toChain);
  
  const messageTransmitter = new ethers.Contract(
    toChain.messageTransmitter,
    MESSAGE_TRANSMITTER_ABI,
    wallet
  );
  
  setState(bridgeId, { status: STATES.MINTING });
  console.log('💰 Minting USDC on destination chain...');
  
  const tx = await messageTransmitter.receiveMessage(
    state.message,
    state.attestation
  );
  
  console.log(`📝 Mint TX: ${toChain.explorer}${tx.hash}`);
  
  const receipt = await tx.wait();
  if (receipt.status !== 1) {
    throw new Error('Mint transaction failed');
  }
  
  console.log('✅ Minted! Bridge complete!');
  
  return setState(bridgeId, {
    status: STATES.COMPLETE,
    mintTx: tx.hash
  });
}

// Run full bridge (all steps)
async function runBridge(bridgeId) {
  try {
    await stepApprove(bridgeId);
    await stepBurn(bridgeId);
    await stepAttest(bridgeId);
    await stepMint(bridgeId);
    
    const state = getState(bridgeId);
    console.log(`
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
✅ BRIDGE COMPLETE
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
ID:        ${bridgeId}
Amount:    ${state.amount} USDC
From:      ${CHAINS[state.fromChain].name}
To:        ${CHAINS[state.toChain].name}
Approve:   ${state.approveTx}
Burn:      ${state.burnTx}
Mint:      ${state.mintTx}
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
`);
    return state;
  } catch (e) {
    setState(bridgeId, { status: STATES.FAILED, error: e.message });
    throw e;
  }
}

// Resume a bridge from current state
async function resumeBridge(bridgeId) {
  const state = getState(bridgeId);
  if (!state) throw new Error(`Bridge ${bridgeId} not found`);
  
  console.log(`Resuming bridge ${bridgeId} from status: ${state.status}`);
  
  switch (state.status) {
    case STATES.PENDING:
    case STATES.APPROVING:
      await stepApprove(bridgeId);
      // fall through
    case STATES.APPROVED:
    case STATES.BURNING:
      await stepBurn(bridgeId);
      // fall through
    case STATES.BURNED:
    case STATES.ATTESTING:
      await stepAttest(bridgeId);
      // fall through
    case STATES.ATTESTED:
    case STATES.MINTING:
      await stepMint(bridgeId);
      break;
    case STATES.COMPLETE:
      console.log('Bridge already complete!');
      break;
    case STATES.FAILED:
      console.log('Bridge failed. Check error and retry individual steps.');
      break;
  }
  
  return getState(bridgeId);
}

// List all bridges
function listBridges() {
  const states = loadStates();
  const bridges = Object.values(states);
  
  if (bridges.length === 0) {
    console.log('No bridges found');
    return;
  }
  
  console.log(`
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📋 BRIDGE LIST
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━`);
  
  for (const b of bridges) {
    const status = b.status === STATES.COMPLETE ? '✅' : 
                   b.status === STATES.FAILED ? '❌' : '⏳';
    console.log(`${status} ${b.id}`);
    console.log(`   ${b.amount} USDC: ${CHAINS[b.fromChain]?.name || b.fromChain} → ${CHAINS[b.toChain]?.name || b.toChain}`);
    console.log(`   Status: ${b.status}`);
    if (b.error) console.log(`   Error: ${b.error}`);
    console.log('');
  }
}

// Get bridge status
function bridgeStatus(bridgeId) {
  const state = getState(bridgeId);
  if (!state) {
    console.log(`Bridge ${bridgeId} not found`);
    return null;
  }
  
  const fromChain = CHAINS[state.fromChain];
  const toChain = CHAINS[state.toChain];
  
  console.log(`
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🌉 BRIDGE STATUS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
ID:      ${state.id}
Status:  ${state.status}
Amount:  ${state.amount} USDC
From:    ${fromChain?.name || state.fromChain}
To:      ${toChain?.name || state.toChain}
Wallet:  ${state.walletAddress}

Steps:
  ${state.approveTx ? '✅' : '⬜'} Approve ${state.approveTx ? `(${state.approveTx.slice(0,10)}...)` : ''}
  ${state.burnTx ? '✅' : '⬜'} Burn    ${state.burnTx ? `(${state.burnTx.slice(0,10)}...)` : ''}
  ${state.attestation ? '✅' : '⬜'} Attest  ${state.messageHash ? `(${state.messageHash.slice(0,10)}...)` : ''}
  ${state.mintTx ? '✅' : '⬜'} Mint    ${state.mintTx ? `(${state.mintTx.slice(0,10)}...)` : ''}
${state.error ? `\nError: ${state.error}` : ''}
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
`);
  
  return state;
}

// CLI
const command = process.argv[2];
const args = process.argv.slice(3);

switch (command) {
  case 'start':
    // start <from> <to> <amount>
    if (args.length < 3) {
      console.log('Usage: bridge-async.js start <from_chain> <to_chain> <amount>');
      console.log('Chains: base_sepolia, ethereum_sepolia');
      process.exit(1);
    }
    initiateBridge(args[0], args[1], args[2])
      .then(id => runBridge(id))
      .catch(e => console.error('Error:', e.message));
    break;
    
  case 'resume':
    // resume <bridge_id>
    if (!args[0]) {
      console.log('Usage: bridge-async.js resume <bridge_id>');
      process.exit(1);
    }
    resumeBridge(args[0])
      .catch(e => console.error('Error:', e.message));
    break;
    
  case 'status':
    // status <bridge_id>
    if (!args[0]) {
      console.log('Usage: bridge-async.js status <bridge_id>');
      process.exit(1);
    }
    bridgeStatus(args[0]);
    break;
    
  case 'list':
    listBridges();
    break;
    
  case 'attest':
    // Just poll attestation for a bridge
    if (!args[0]) {
      console.log('Usage: bridge-async.js attest <bridge_id>');
      process.exit(1);
    }
    stepAttest(args[0])
      .catch(e => console.error('Error:', e.message));
    break;
    
  case 'mint':
    // Just mint for a bridge (if attestation ready)
    if (!args[0]) {
      console.log('Usage: bridge-async.js mint <bridge_id>');
      process.exit(1);
    }
    stepMint(args[0])
      .catch(e => console.error('Error:', e.message));
    break;
    
  default:
    console.log(`
Async Bridge - Production CCTP Bridging

Commands:
  start <from> <to> <amount>  Start a new bridge
  resume <bridge_id>          Resume a bridge from current state
  status <bridge_id>          Check bridge status
  list                        List all bridges
  attest <bridge_id>          Poll for attestation only
  mint <bridge_id>            Mint on destination (needs attestation)

Chains: base_sepolia, ethereum_sepolia

Examples:
  node bridge-async.js start base_sepolia ethereum_sepolia 1
  node bridge-async.js status bridge_1234567890_abc123
  node bridge-async.js resume bridge_1234567890_abc123
`);
}
```

### scripts/wallet.js

```javascript
#!/usr/bin/env node
/**
 * AgentWallet - Multi-chain wallet for AI agents
 * Commands: create, addresses, balance, transfer, bridge, chains
 */

import * as bip39 from 'bip39';
import { Keypair, Connection, PublicKey, Transaction, SystemProgram, LAMPORTS_PER_SOL } from '@solana/web3.js';
import { getAssociatedTokenAddress, createTransferInstruction, createAssociatedTokenAccountInstruction, getAccount, TOKEN_PROGRAM_ID, ASSOCIATED_TOKEN_PROGRAM_ID } from '@solana/spl-token';
import { ethers } from 'ethers';
import bs58 from 'bs58';
import dotenv from 'dotenv';

// Bridge Kit imports (dynamic to handle if not installed)
let BridgeKit, createViemAdapterFromPrivateKey, createSolanaKitAdapterFromPrivateKey;

dotenv.config();

// ============ CONFIGURATION ============

const NETWORK = process.env.NETWORK || 'testnet';
const isMainnet = NETWORK === 'mainnet';

const CHAINS = {
  solana: {
    name: 'Solana',
    native: 'SOL',
    decimals: 9,
    rpc: process.env.SOLANA_RPC || (isMainnet 
      ? 'https://api.mainnet-beta.solana.com' 
      : 'https://api.devnet.solana.com'),
    usdc: isMainnet 
      ? 'EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v'
      : '4zMMC9srt5Ri5X14GAgXhaHii3GnPAEERYPJgZJDncDU',
  },
  base: {
    name: 'Base',
    native: 'ETH',
    decimals: 18,
    chainId: isMainnet ? 8453 : 84532,
    rpc: process.env.BASE_RPC || (isMainnet 
      ? 'https://mainnet.base.org' 
      : 'https://sepolia.base.org'),
    usdc: isMainnet
      ? '0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913'
      : '0x036CbD53842c5426634e7929541eC2318f3dCF7e',
  },
  ethereum: {
    name: 'Ethereum',
    native: 'ETH',
    decimals: 18,
    chainId: isMainnet ? 1 : 11155111,
    rpc: process.env.ETH_RPC || (isMainnet 
      ? 'https://eth.llamarpc.com' 
      : 'https://rpc.sepolia.org'),
    usdc: isMainnet
      ? '0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48'
      : '0x1c7D4B196Cb0C7B01d743Fbc6116a902379C7238',
  },
};

// ============ WALLET DERIVATION ============

function getSeedPhrase() {
  const seed = process.env.WALLET_SEED_PHRASE;
  if (!seed) return null;
  if (!bip39.validateMnemonic(seed.trim())) {
    throw new Error('Invalid seed phrase format');
  }
  return seed.trim();
}

function deriveSolanaKeypair(seedPhrase) {
  // Solana: m/44'/501'/0'/0' - using first 32 bytes of seed
  const seed = bip39.mnemonicToSeedSync(seedPhrase);
  return Keypair.fromSeed(seed.slice(0, 32));
}

function deriveEVMWallet(seedPhrase) {
  // EVM: m/44'/60'/0'/0/0 - standard BIP-44 Ethereum path
  return ethers.HDNodeWallet.fromPhrase(seedPhrase);
}

function formatAddress(address, length = 4) {
  if (address.startsWith('0x')) {
    return `0x${address.slice(2, 2 + length)}...${address.slice(-length)}`;
  }
  return `${address.slice(0, length)}...${address.slice(-length)}`;
}

// ============ COMMANDS ============

async function createWallet() {
  // Generate new BIP-39 mnemonic (128 bits = 12 words)
  const mnemonic = bip39.generateMnemonic(128);
  
  // Derive addresses
  const solanaKeypair = deriveSolanaKeypair(mnemonic);
  const evmWallet = deriveEVMWallet(mnemonic);
  
  const solanaAddr = solanaKeypair.publicKey.toBase58();
  const evmAddr = evmWallet.address;
  
  console.log(`
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🔐 NEW WALLET GENERATED
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

⚠️  CRITICAL: Save this seed phrase securely!
    It will NOT be shown again.
    Anyone with this phrase can access your funds.

Seed Phrase:
┌────────────────────────────────────────────────┐
│ ${mnemonic.split(' ').slice(0, 6).join(' ').padEnd(44)} │
│ ${mnemonic.split(' ').slice(6, 12).join(' ').padEnd(44)} │
└────────────────────────────────────────────────┘

Your Addresses:
├─ Solana:   ${formatAddress(solanaAddr)}
├─ Base:     ${formatAddress(evmAddr)}
└─ Ethereum: ${formatAddress(evmAddr)} (same as Base)

Full Addresses:
├─ Solana:   ${solanaAddr}
├─ Base:     ${evmAddr}
└─ Ethereum: ${evmAddr}

Add to .env:
WALLET_SEED_PHRASE="${mnemonic}"

Network: ${NETWORK.toUpperCase()}
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
`);
}

async function showAddresses() {
  const seedPhrase = getSeedPhrase();
  if (!seedPhrase) {
    console.log(`
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
⚠️  NO WALLET CONFIGURED
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

To create a new wallet:
  node wallet.js create

To import existing wallet:
  Add to .env: WALLET_SEED_PHRASE="your twelve words here"
  Then run: node wallet.js addresses
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
`);
    return;
  }
  
  const solanaKeypair = deriveSolanaKeypair(seedPhrase);
  const evmWallet = deriveEVMWallet(seedPhrase);
  
  const solanaAddr = solanaKeypair.publicKey.toBase58();
  const evmAddr = evmWallet.address;
  
  console.log(`
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
💼 YOUR ADDRESSES
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
├─ Solana:   ${solanaAddr}
├─ Base:     ${evmAddr}
└─ Ethereum: ${evmAddr}

Network: ${NETWORK.toUpperCase()}
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
`);
}

async function checkBalance(chain = null) {
  const seedPhrase = getSeedPhrase();
  if (!seedPhrase) {
    console.error('Error: WALLET_SEED_PHRASE not set in .env');
    process.exit(1);
  }
  
  const chainsToCheck = chain ? [chain.toLowerCase()] : Object.keys(CHAINS);
  const results = [];
  
  for (const chainKey of chainsToCheck) {
    if (!CHAINS[chainKey]) {
      console.error(`Unknown chain: ${chainKey}`);
      continue;
    }
    
    const chainConfig = CHAINS[chainKey];
    
    try {
      if (chainKey === 'solana') {
        const keypair = deriveSolanaKeypair(seedPhrase);
        const connection = new Connection(chainConfig.rpc, 'confirmed');
        
        // Native balance
        const lamports = await connection.getBalance(keypair.publicKey);
        const solBalance = lamports / LAMPORTS_PER_SOL;
        
        // USDC balance
        let usdcBalance = 0;
        try {
          const usdcMint = new PublicKey(chainConfig.usdc);
          const ata = await getAssociatedTokenAddress(usdcMint, keypair.publicKey);
          const account = await getAccount(connection, ata);
          usdcBalance = Number(account.amount) / 1e6;
        } catch (e) {
          // No USDC account
        }
        
        results.push({
          chain: chainConfig.name,
          native: `${solBalance.toFixed(6)} SOL`,
          usdc: `${usdcBalance.toFixed(2)} USDC`,
        });
      } else {
        // EVM chain
        const wallet = deriveEVMWallet(seedPhrase);
        const provider = new ethers.JsonRpcProvider(chainConfig.rpc, {
          chainId: chainConfig.chainId,
          name: chainKey,
        });
        
        // Native balance
        const ethBalance = await provider.getBalance(wallet.address);
        const ethFormatted = parseFloat(ethers.formatEther(ethBalance));
        
        // USDC balance
        let usdcBalance = 0;
        try {
          const usdcContract = new ethers.Contract(
            chainConfig.usdc,
            ['function balanceOf(address) view returns (uint256)'],
            provider
          );
          const usdcRaw = await usdcContract.balanceOf(wallet.address);
          usdcBalance = parseFloat(ethers.formatUnits(usdcRaw, 6));
        } catch (e) {
          // USDC fetch failed
        }
        
        results.push({
          chain: chainConfig.name,
          native: `${ethFormatted.toFixed(6)} ${chainConfig.native}`,
          usdc: `${usdcBalance.toFixed(2)} USDC`,
        });
      }
    } catch (e) {
      results.push({
        chain: chainConfig.name,
        native: 'Error',
        usdc: 'Error',
        error: e.message,
      });
    }
  }
  
  // Calculate total USDC
  const totalUsdc = results.reduce((sum, r) => {
    const match = r.usdc.match(/^([\d.]+)/);
    return sum + (match ? parseFloat(match[1]) : 0);
  }, 0);
  
  console.log(`
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
💰 WALLET BALANCES
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━`);
  
  for (const r of results) {
    console.log(`├─ ${r.chain}: ${r.native} | ${r.usdc}${r.error ? ` (${r.error})` : ''}`);
  }
  
  if (results.length > 1) {
    console.log(`└─ Total USDC: ${totalUsdc.toFixed(2)} USDC`);
  }
  
  console.log(`
Network: ${NETWORK.toUpperCase()}
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
`);
}

async function transfer(chain, token, amount, recipient) {
  const seedPhrase = getSeedPhrase();
  if (!seedPhrase) {
    console.error('Error: WALLET_SEED_PHRASE not set in .env');
    process.exit(1);
  }
  
  const chainKey = chain.toLowerCase();
  const tokenKey = token.toUpperCase();
  
  if (!CHAINS[chainKey]) {
    console.error(`Unknown chain: ${chain}. Supported: ${Object.keys(CHAINS).join(', ')}`);
    process.exit(1);
  }
  
  const chainConfig = CHAINS[chainKey];
  const amountNum = parseFloat(amount);
  
  if (isNaN(amountNum) || amountNum <= 0) {
    console.error('Invalid amount');
    process.exit(1);
  }
  
  console.log(`\n📤 Transferring ${amount} ${tokenKey} on ${chainConfig.name}...`);
  console.log(`   To: ${recipient}\n`);
  
  try {
    if (chainKey === 'solana') {
      const keypair = deriveSolanaKeypair(seedPhrase);
      const connection = new Connection(chainConfig.rpc, 'confirmed');
      
      // Validate recipient address
      let recipientPubkey;
      try {
        recipientPubkey = new PublicKey(recipient);
      } catch (e) {
        throw new Error('Invalid Solana address');
      }
      
      if (tokenKey === 'SOL') {
        // SOL transfer
        const lamports = Math.floor(amountNum * LAMPORTS_PER_SOL);
        const transaction = new Transaction().add(
          SystemProgram.transfer({
            fromPubkey: keypair.publicKey,
            toPubkey: recipientPubkey,
            lamports,
          })
        );
        
        const { blockhash } = await connection.getLatestBlockhash();
        transaction.recentBlockhash = blockhash;
        transaction.feePayer = keypair.publicKey;
        transaction.sign(keypair);
        
        const signature = await connection.sendRawTransaction(transaction.serialize());
        await connection.confirmTransaction(signature, 'confirmed');
        
        console.log(`✅ Success!`);
        console.log(`   Signature: ${signature}`);
        
      } else if (tokenKey === 'USDC') {
        // USDC transfer
        const usdcMint = new PublicKey(chainConfig.usdc);
        const fromAta = await getAssociatedTokenAddress(usdcMint, keypair.publicKey);
        const toAta = await getAssociatedTokenAddress(usdcMint, recipientPubkey);
        
        const transaction = new Transaction();
        
        // Check if recipient ATA exists
        try {
          await getAccount(connection, toAta);
        } catch (e) {
          // Create ATA for recipient
          transaction.add(
            createAssociatedTokenAccountInstruction(
              keypair.publicKey,
              toAta,
              recipientPubkey,
              usdcMint,
              TOKEN_PROGRAM_ID,
              ASSOCIATED_TOKEN_PROGRAM_ID
            )
          );
        }
        
        // Transfer USDC (6 decimals)
        const usdcAmount = BigInt(Math.floor(amountNum * 1e6));
        transaction.add(
          createTransferInstruction(fromAta, toAta, keypair.publicKey, usdcAmount)
        );
        
        const { blockhash } = await connection.getLatestBlockhash();
        transaction.recentBlockhash = blockhash;
        transaction.feePayer = keypair.publicKey;
        transaction.sign(keypair);
        
        const signature = await connection.sendRawTransaction(transaction.serialize());
        await connection.confirmTransaction(signature, 'confirmed');
        
        console.log(`✅ Success!`);
        console.log(`   Signature: ${signature}`);
        
      } else {
        throw new Error(`Unsupported token on Solana: ${tokenKey}. Use SOL or USDC.`);
      }
      
    } else {
      // EVM chain (Base, Ethereum)
      const wallet = deriveEVMWallet(seedPhrase);
      const provider = new ethers.JsonRpcProvider(chainConfig.rpc, {
        chainId: chainConfig.chainId,
        name: chainKey,
      });
      const signer = wallet.connect(provider);
      
      // Validate recipient address
      if (!ethers.isAddress(recipient)) {
        throw new Error('Invalid EVM address');
      }
      
      if (tokenKey === 'ETH') {
        // ETH transfer
        const tx = await signer.sendTransaction({
          to: recipient,
          value: ethers.parseEther(amount),
        });
        
        console.log(`   Tx Hash: ${tx.hash}`);
        const receipt = await tx.wait();
        
        console.log(`✅ Success!`);
        console.log(`   Block: ${receipt.blockNumber}`);
        
      } else if (tokenKey === 'USDC') {
        // USDC transfer
        const usdcContract = new ethers.Contract(
          chainConfig.usdc,
          [
            'function transfer(address to, uint256 amount) returns (bool)',
            'function balanceOf(address) view returns (uint256)',
          ],
          signer
        );
        
        const usdcAmount = ethers.parseUnits(amount, 6);
        const tx = await usdcContract.transfer(recipient, usdcAmount);
        
        console.log(`   Tx Hash: ${tx.hash}`);
        const receipt = await tx.wait();
        
        console.log(`✅ Success!`);
        console.log(`   Block: ${receipt.blockNumber}`);
        
      } else {
        throw new Error(`Unsupported token on ${chainConfig.name}: ${tokenKey}. Use ${chainConfig.native} or USDC.`);
      }
    }
  } catch (e) {
    console.error(`❌ Transfer failed: ${e.message}`);
    process.exit(1);
  }
}

// Bridge chain name mapping for Circle Bridge Kit
const BRIDGE_CHAIN_NAMES = {
  solana: isMainnet ? 'Solana' : 'Solana_Devnet',
  base: isMainnet ? 'Base' : 'Base_Sepolia',
  ethereum: isMainnet ? 'Ethereum' : 'Ethereum_Sepolia',
};

async function bridge(fromChain, toChain, amount) {
  const seedPhrase = getSeedPhrase();
  if (!seedPhrase) {
    console.error('Error: WALLET_SEED_PHRASE not set in .env');
    process.exit(1);
  }
  
  const fromKey = fromChain.toLowerCase();
  const toKey = toChain.toLowerCase();
  
  if (!CHAINS[fromKey]) {
    console.error(`Unknown source chain: ${fromChain}. Supported: ${Object.keys(CHAINS).join(', ')}`);
    process.exit(1);
  }
  
  if (!CHAINS[toKey]) {
    console.error(`Unknown destination chain: ${toChain}. Supported: ${Object.keys(CHAINS).join(', ')}`);
    process.exit(1);
  }
  
  if (fromKey === toKey) {
    console.error('Source and destination chains must be different. Use "transfer" for same-chain transfers.');
    process.exit(1);
  }
  
  const amountNum = parseFloat(amount);
  if (isNaN(amountNum) || amountNum <= 0) {
    console.error('Invalid amount');
    process.exit(1);
  }
  
  console.log(`
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🌉 CROSS-CHAIN BRIDGE (USDC)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
From:   ${CHAINS[fromKey].name}
To:     ${CHAINS[toKey].name}
Amount: ${amount} USDC
Network: ${NETWORK.toUpperCase()}
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
`);
  
  try {
    // Dynamic import of Bridge Kit
    console.log('📦 Loading Bridge Kit...');
    const bridgeKitModule = await import('@circle-fin/bridge-kit');
    BridgeKit = bridgeKitModule.BridgeKit;
    
    const kit = new BridgeKit();
    
    // Prepare adapters based on chains involved
    let fromAdapter, toAdapter;
    
    // Derive keys
    const solanaKeypair = deriveSolanaKeypair(seedPhrase);
    const evmWallet = deriveEVMWallet(seedPhrase);
    
    // Get Solana private key as base58
    const solanaPrivateKeyBase58 = bs58.encode(solanaKeypair.secretKey);
    
    // Get EVM private key (with 0x prefix)
    const evmPrivateKey = evmWallet.privateKey;
    
    // Create adapters for source chain
    if (fromKey === 'solana') {
      const solanaAdapterModule = await import('@circle-fin/adapter-solana-kit');
      fromAdapter = solanaAdapterModule.createSolanaKitAdapterFromPrivateKey({
        privateKey: solanaPrivateKeyBase58,
      });
    } else {
      const viemAdapterModule = await import('@circle-fin/adapter-viem-v2');
      fromAdapter = viemAdapterModule.createViemAdapterFromPrivateKey({
        privateKey: evmPrivateKey,
      });
    }
    
    // Create adapters for destination chain
    if (toKey === 'solana') {
      const solanaAdapterModule = await import('@circle-fin/adapter-solana-kit');
      toAdapter = solanaAdapterModule.createSolanaKitAdapterFromPrivateKey({
        privateKey: solanaPrivateKeyBase58,
      });
    } else {
      const viemAdapterModule = await import('@circle-fin/adapter-viem-v2');
      toAdapter = viemAdapterModule.createViemAdapterFromPrivateKey({
        privateKey: evmPrivateKey,
      });
    }
    
    console.log('🔄 Initiating bridge transfer...');
    console.log('   This may take 1-5 minutes (burn → attest → mint)\n');
    
    const result = await kit.bridge({
      from: { adapter: fromAdapter, chain: BRIDGE_CHAIN_NAMES[fromKey] },
      to: { adapter: toAdapter, chain: BRIDGE_CHAIN_NAMES[toKey] },
      amount: amount,
    });
    
    // Debug: log full result (with BigInt handling)
    const safeStringify = (obj) => JSON.stringify(obj, (_, v) => typeof v === 'bigint' ? v.toString() : v, 2);
    console.log('📋 Full result:', safeStringify(result));
    
    console.log(`
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
✅ BRIDGE COMPLETE
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━`);
    
    // Log transaction steps
    if (result.steps) {
      for (const step of result.steps) {
        const status = step.state === 'success' ? '✅' : '❌';
        console.log(`${status} ${step.name}: ${step.txHash || 'N/A'}`);
        if (step.data?.explorerUrl) {
          console.log(`   Explorer: ${step.data.explorerUrl}`);
        }
      }
    }
    
    console.log(`
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
`);
    
  } catch (e) {
    console.error(`\n❌ Bridge failed: ${e.message}`);
    if (e.message.includes('insufficient')) {
      console.error('   Make sure you have enough USDC and native tokens for gas.');
    }
    process.exit(1);
  }
}

function showChains() {
  console.log(`
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🔗 SUPPORTED CHAINS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Chain      | Native | USDC Contract
-----------|--------|------------------------------------------`);
  
  for (const [key, chain] of Object.entries(CHAINS)) {
    console.log(`${chain.name.padEnd(10)} | ${chain.native.padEnd(6)} | ${chain.usdc}`);
  }
  
  console.log(`
Network: ${NETWORK.toUpperCase()}
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
`);
}

function showHelp() {
  console.log(`
AgentWallet - Multi-chain wallet for AI agents

COMMANDS:
  create              Generate new wallet (shows seed phrase once)
  addresses           Show your wallet addresses
  balance [chain]     Check balances (all chains or specific)
  transfer <chain> <token> <amount> <recipient>
                      Transfer tokens (same chain)
  bridge <from> <to> <amount>
                      Bridge USDC cross-chain (Circle CCTP V2)
  chains              List supported chains

EXAMPLES:
  node wallet.js create
  node wallet.js addresses
  node wallet.js balance
  node wallet.js balance solana
  node wallet.js transfer solana USDC 10 7xK9fR2nQp...
  node wallet.js transfer base ETH 0.01 0x7a3B9c...
  node wallet.js bridge base solana 10
  node wallet.js bridge ethereum base 50

ENVIRONMENT:
  WALLET_SEED_PHRASE  Your 12 or 24 word seed phrase
  NETWORK             testnet (default) or mainnet
  SOLANA_RPC          Custom Solana RPC endpoint
  BASE_RPC            Custom Base RPC endpoint
  ETH_RPC             Custom Ethereum RPC endpoint
`);
}

// ============ CLI ============

const [,, command, ...args] = process.argv;

switch (command) {
  case 'create':
    createWallet();
    break;
  case 'addresses':
  case 'address':
    showAddresses();
    break;
  case 'balance':
  case 'balances':
    checkBalance(args[0]);
    break;
  case 'transfer':
  case 'send':
    if (args.length < 4) {
      console.error('Usage: transfer <chain> <token> <amount> <recipient>');
      process.exit(1);
    }
    transfer(args[0], args[1], args[2], args[3]);
    break;
  case 'bridge':
    if (args.length < 3) {
      console.error('Usage: bridge <from-chain> <to-chain> <amount>');
      console.error('Example: bridge base solana 10');
      process.exit(1);
    }
    bridge(args[0], args[1], args[2]);
    break;
  case 'chains':
    showChains();
    break;
  case 'help':
  case '--help':
  case '-h':
  default:
    showHelp();
    break;
}
```

### test-bridge-debug.js

```javascript
// Debug Bridge Kit - check what's happening
import { BridgeKit } from "@circle-fin/bridge-kit";
import { createViemAdapterFromPrivateKey } from "@circle-fin/adapter-viem-v2";
import { ethers } from "ethers";
import dotenv from "dotenv";

dotenv.config();

const seedPhrase = process.env.WALLET_SEED_PHRASE;
const hdNode = ethers.HDNodeWallet.fromPhrase(seedPhrase.trim());
const privateKey = hdNode.privateKey;

console.log("Wallet:", hdNode.address);

const kit = new BridgeKit();

// Check supported chains first
console.log("\n--- Checking Bridge Kit config ---");

const adapter = createViemAdapterFromPrivateKey({
  privateKey: privateKey,
});

console.log("Adapter created");

// Try to get a quote first instead of full bridge
const main = async () => {
  try {
    // Check if there's a quote method
    console.log("Kit methods:", Object.keys(kit));
    console.log("Kit prototype:", Object.getOwnPropertyNames(Object.getPrototypeOf(kit)));
    
    console.log("\n--- Starting bridge with timeout ---");
    
    // Add manual timeout
    const bridgePromise = kit.bridge({
      from: { adapter, chain: "Base_Sepolia" },
      to: { adapter, chain: "Ethereum_Sepolia" },
      amount: "1.00",
    });
    
    const timeoutPromise = new Promise((_, reject) => 
      setTimeout(() => reject(new Error("Bridge timeout after 60s")), 60000)
    );
    
    const result = await Promise.race([bridgePromise, timeoutPromise]);
    console.log("Result:", JSON.stringify(result, null, 2));
  } catch (err) {
    console.error("Error:", err.message);
    console.error("Stack:", err.stack);
  }
};

main();
```

### test-bridge-events.js

```javascript
// Test bridge with event listeners
import { BridgeKit } from "@circle-fin/bridge-kit";
import { createViemAdapterFromPrivateKey } from "@circle-fin/adapter-viem-v2";
import { ethers } from "ethers";
import dotenv from "dotenv";

dotenv.config();

const seedPhrase = process.env.WALLET_SEED_PHRASE;
const hdNode = ethers.HDNodeWallet.fromPhrase(seedPhrase.trim());
const privateKey = hdNode.privateKey;

console.log("Wallet:", hdNode.address);

const kit = new BridgeKit();

// Listen to events
kit.on("step", (step) => {
  console.log(`[STEP EVENT] ${step.name}: ${step.state}`);
  if (step.txHash) console.log(`  TX: ${step.txHash}`);
  if (step.error) console.log(`  Error: ${step.error}`);
});

kit.on("error", (err) => {
  console.log(`[ERROR EVENT] ${err.message}`);
});

const adapter = createViemAdapterFromPrivateKey({
  privateKey: privateKey,
});

const main = async () => {
  try {
    console.log("\n--- Starting bridge with events ---");
    
    const bridgePromise = kit.bridge({
      from: { adapter, chain: "Base_Sepolia" },
      to: { adapter, chain: "Ethereum_Sepolia" },
      amount: "1.00",
    });
    
    const timeoutPromise = new Promise((_, reject) => 
      setTimeout(() => reject(new Error("Bridge timeout after 90s")), 90000)
    );
    
    const result = await Promise.race([bridgePromise, timeoutPromise]);
    
    const { inspect } = await import("util");
    console.log("\nResult:", inspect(result, { depth: 5 }));
    
  } catch (err) {
    console.error("\nError:", err.message);
  }
};

main();
```

### test-bridge.js

```javascript
// Minimal Bridge Kit test - exactly like Circle's docs
import { BridgeKit } from "@circle-fin/bridge-kit";
import { createViemAdapterFromPrivateKey } from "@circle-fin/adapter-viem-v2";
import { inspect } from "util";
import { ethers } from "ethers";
import * as bip39 from "bip39";
import dotenv from "dotenv";

dotenv.config();

// Derive private key from seed phrase
const seedPhrase = process.env.WALLET_SEED_PHRASE;
if (!seedPhrase) {
  console.error("WALLET_SEED_PHRASE not set");
  process.exit(1);
}

const hdNode = ethers.HDNodeWallet.fromPhrase(seedPhrase.trim());
const privateKey = hdNode.privateKey;

console.log("Wallet address:", hdNode.address);
console.log("Private key prefix:", privateKey.slice(0, 10) + "...");

const kit = new BridgeKit();

const bridgeUSDC = async () => {
  try {
    // Single adapter for both chains (like Circle's example)
    const adapter = createViemAdapterFromPrivateKey({
      privateKey: privateKey,
    });

    console.log("---------------Starting Bridging---------------");
    console.log("From: Base_Sepolia");
    console.log("To: Ethereum_Sepolia");
    console.log("Amount: 1.00 USDC");

    const result = await kit.bridge({
      from: { adapter, chain: "Base_Sepolia" },
      to: { adapter, chain: "Ethereum_Sepolia" },
      amount: "1.00",
    });

    console.log("RESULT", inspect(result, false, null, true));
  } catch (err) {
    console.log("ERROR", inspect(err, false, null, true));
  }
};

bridgeUSDC();
```

### test-estimate.js

```javascript
// Test estimate and getSupportedChains
import { BridgeKit } from "@circle-fin/bridge-kit";
import { createViemAdapterFromPrivateKey } from "@circle-fin/adapter-viem-v2";
import { ethers } from "ethers";
import dotenv from "dotenv";

dotenv.config();

const seedPhrase = process.env.WALLET_SEED_PHRASE;
const hdNode = ethers.HDNodeWallet.fromPhrase(seedPhrase.trim());
const privateKey = hdNode.privateKey;

console.log("Wallet:", hdNode.address);

const kit = new BridgeKit();

const adapter = createViemAdapterFromPrivateKey({
  privateKey: privateKey,
});

const main = async () => {
  try {
    console.log("\n--- getSupportedChains ---");
    const chains = await kit.getSupportedChains();
    console.log("Supported chains:", chains);
    
    console.log("\n--- estimate ---");
    const estimate = await kit.estimate({
      from: { adapter, chain: "Base_Sepolia" },
      to: { adapter, chain: "Ethereum_Sepolia" },
      amount: "1.00",
    });
    console.log("Estimate:", JSON.stringify(estimate, null, 2));
    
  } catch (err) {
    console.error("Error:", err.message);
  }
};

main();
```

### test-estimate2.js

```javascript
// Test estimate without JSON serialization issue
import { BridgeKit } from "@circle-fin/bridge-kit";
import { createViemAdapterFromPrivateKey } from "@circle-fin/adapter-viem-v2";
import { ethers } from "ethers";
import dotenv from "dotenv";

dotenv.config();

const seedPhrase = process.env.WALLET_SEED_PHRASE;
const hdNode = ethers.HDNodeWallet.fromPhrase(seedPhrase.trim());
const privateKey = hdNode.privateKey;

console.log("Wallet:", hdNode.address);

const kit = new BridgeKit();

const adapter = createViemAdapterFromPrivateKey({
  privateKey: privateKey,
});

const main = async () => {
  try {
    console.log("\n--- estimate ---");
    const estimate = await kit.estimate({
      from: { adapter, chain: "Base_Sepolia" },
      to: { adapter, chain: "Ethereum_Sepolia" },
      amount: "1.00",
    });
    
    // Log each field individually to avoid BigInt issues
    console.log("Estimate received:");
    console.log("  amount:", estimate.amount?.toString());
    console.log("  fee:", estimate.fee?.toString());
    console.log("  provider:", estimate.provider);
    console.log("  steps:", estimate.steps?.length);
    console.log("Keys:", Object.keys(estimate));
    
    // Log the entire estimate using util.inspect
    const { inspect } = await import("util");
    console.log("\nFull estimate:", inspect(estimate, { depth: 5 }));
    
  } catch (err) {
    console.error("Error:", err.message);
    console.error("Stack:", err.stack);
  }
};

main();
```

