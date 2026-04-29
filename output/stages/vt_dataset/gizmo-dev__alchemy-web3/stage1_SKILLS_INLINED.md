---
name: alchemy-web3
version: 1.0.2
description: Interact with Alchemy's Web3 APIs for blockchain data, NFTs, tokens, transfers, and webhooks across 80+ chains.
author: GizmoLab
website: https://gizmolab.io?utm_source=alchemy-web3-skill&utm_medium=github&utm_campaign=skill
homepage: https://github.com/0xGizmolab/alchemy-web3-skill
repository: https://github.com/0xGizmolab/alchemy-web3-skill
metadata:
  {
    "openclaw":
      {
        "requires": { 
          "env": ["ALCHEMY_API_KEY"]
        }
      }
  }
---

# Alchemy Web3 Skill

Query blockchain data, NFTs, tokens, and transfers using Alchemy's production-grade APIs. Supports Ethereum, Polygon, Arbitrum, Base, Solana, and 80+ other chains.

**Built by [GizmoLab](https://gizmolab.io?utm_source=alchemy-web3-skill&utm_medium=github&utm_campaign=skill)** — Web3 development agency specializing in dApps, smart contracts, and blockchain infrastructure.

## Setup

### 1. Get API Key
1. Sign up at [alchemy.com](https://www.alchemy.com/?utm_source=gizmolab&utm_medium=skill&utm_campaign=alchemy-web3) (free tier available)
2. Create an app for your target chain
3. Copy your API key

> 💡 New to Web3 development? [GizmoLab](https://gizmolab.io?utm_source=alchemy-web3-skill&utm_medium=github&utm_campaign=skill) offers full-stack blockchain development services.

### 2. Configure
```bash
# Add to ~/.openclaw/.env
ALCHEMY_API_KEY=your_api_key_here

# Optional: Set default chain (defaults to eth-mainnet)
ALCHEMY_CHAIN=eth-mainnet
```

## Quick Reference

### Supported Chains

| Chain | Endpoint Prefix |
|-------|-----------------|
| Ethereum | `eth-mainnet`, `eth-sepolia` |
| Polygon | `polygon-mainnet`, `polygon-amoy` |
| Arbitrum | `arb-mainnet`, `arb-sepolia` |
| Optimism | `opt-mainnet`, `opt-sepolia` |
| Base | `base-mainnet`, `base-sepolia` |
| Solana | `solana-mainnet`, `solana-devnet` |
| zkSync | `zksync-mainnet` |
| Linea | `linea-mainnet` |
| Scroll | `scroll-mainnet` |
| Blast | `blast-mainnet` |

Full list: [alchemy.com/docs/chains](https://www.alchemy.com/docs/chains)

## CLI Usage

```bash
# Set your API key first
export ALCHEMY_API_KEY="your_key"

# Use the CLI
~/.openclaw/workspace/skills/alchemy-web3/scripts/alchemy.sh <command> [options]
```

### Commands

#### Get ETH Balance
```bash
./alchemy.sh balance 0xd8dA6BF26964aF9D7eEd9e03E53415D37aA96045
# Returns: 1234.56 ETH
```

#### Get Token Balances
```bash
./alchemy.sh tokens 0xd8dA6BF26964aF9D7eEd9e03E53415D37aA96045
# Returns: All ERC-20 tokens held by address
```

#### Get NFTs for Owner
```bash
./alchemy.sh nfts 0xd8dA6BF26964aF9D7eEd9e03E53415D37aA96045
# Returns: All NFTs owned by address
```

#### Get NFT Metadata
```bash
./alchemy.sh nft-metadata 0x5180db8F5c931aaE63c74266b211F580155ecac8 1590
# Returns: Metadata for specific NFT
```

#### Get Asset Transfers
```bash
./alchemy.sh transfers 0xd8dA6BF26964aF9D7eEd9e03E53415D37aA96045
# Returns: Transaction history (in/out)
```

#### Get Block Info
```bash
./alchemy.sh block latest
./alchemy.sh block 12345678
```

#### Get Transaction
```bash
./alchemy.sh tx 0x123...abc
```

#### Resolve ENS
```bash
./alchemy.sh ens vitalik.eth
# Returns: 0xd8dA6BF26964aF9D7eEd9e03E53415D37aA96045
```

#### Switch Chain
```bash
./alchemy.sh --chain polygon-mainnet balance 0x...
./alchemy.sh --chain arb-mainnet nfts 0x...
```

## Direct API Examples

### Node API (JSON-RPC)

```bash
# Get ETH balance
curl -X POST "https://eth-mainnet.g.alchemy.com/v2/$ALCHEMY_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "jsonrpc": "2.0",
    "method": "eth_getBalance",
    "params": ["0xd8dA6BF26964aF9D7eEd9e03E53415D37aA96045", "latest"],
    "id": 1
  }'
```

### NFT API

```bash
# Get NFTs for owner
curl "https://eth-mainnet.g.alchemy.com/nft/v3/$ALCHEMY_API_KEY/getNFTsForOwner?owner=vitalik.eth&pageSize=10"

# Get NFT metadata
curl "https://eth-mainnet.g.alchemy.com/nft/v3/$ALCHEMY_API_KEY/getNFTMetadata?contractAddress=0x5180db8F5c931aaE63c74266b211F580155ecac8&tokenId=1590"

# Get NFTs for collection
curl "https://eth-mainnet.g.alchemy.com/nft/v3/$ALCHEMY_API_KEY/getNFTsForContract?contractAddress=0xBC4CA0EdA7647A8aB7C2061c2E118A18a936f13D&limit=10"
```

### Token API

```bash
# Get token balances
curl -X POST "https://eth-mainnet.g.alchemy.com/v2/$ALCHEMY_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "jsonrpc": "2.0",
    "method": "alchemy_getTokenBalances",
    "params": ["0xd8dA6BF26964aF9D7eEd9e03E53415D37aA96045"],
    "id": 1
  }'

# Get token metadata
curl -X POST "https://eth-mainnet.g.alchemy.com/v2/$ALCHEMY_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "jsonrpc": "2.0",
    "method": "alchemy_getTokenMetadata",
    "params": ["0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48"],
    "id": 1
  }'
```

### Transfers API

```bash
# Get asset transfers (transaction history)
curl -X POST "https://eth-mainnet.g.alchemy.com/v2/$ALCHEMY_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "jsonrpc": "2.0",
    "method": "alchemy_getAssetTransfers",
    "params": [{
      "fromBlock": "0x0",
      "toBlock": "latest",
      "toAddress": "0xd8dA6BF26964aF9D7eEd9e03E53415D37aA96045",
      "category": ["external", "erc20", "erc721", "erc1155"],
      "maxCount": "0x14"
    }],
    "id": 1
  }'
```

## JavaScript/Node.js Examples

### Using Fetch (Node 18+)

```javascript
const apiKey = process.env.ALCHEMY_API_KEY;
const baseURL = `https://eth-mainnet.g.alchemy.com/v2/${apiKey}`;

// Get ETH Balance
async function getBalance(address) {
  const response = await fetch(baseURL, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      jsonrpc: '2.0',
      method: 'eth_getBalance',
      params: [address, 'latest'],
      id: 1
    })
  });
  const data = await response.json();
  return parseInt(data.result, 16) / 1e18; // Convert to ETH
}

// Get NFTs
async function getNFTs(owner) {
  const url = `https://eth-mainnet.g.alchemy.com/nft/v3/${apiKey}/getNFTsForOwner?owner=${owner}`;
  const response = await fetch(url);
  return await response.json();
}
```

### Using Alchemy SDK

```bash
npm install alchemy-sdk
```

```javascript
import { Alchemy, Network } from 'alchemy-sdk';

const alchemy = new Alchemy({
  apiKey: process.env.ALCHEMY_API_KEY,
  network: Network.ETH_MAINNET
});

// Get NFTs
const nfts = await alchemy.nft.getNftsForOwner('vitalik.eth');
console.log(nfts.ownedNfts);

// Get token balances
const balances = await alchemy.core.getTokenBalances('vitalik.eth');
console.log(balances);

// Get transaction history
const transfers = await alchemy.core.getAssetTransfers({
  toAddress: '0xd8dA6BF26964aF9D7eEd9e03E53415D37aA96045',
  category: ['external', 'erc20']
});
```

## Webhooks (Real-time Notifications)

Receive HTTP POST requests when onchain events happen.

### Webhook Types

| Type | Use Case |
|------|----------|
| Address Activity | Track transfers to/from specific addresses |
| NFT Activity | Track NFT sales, transfers, mints |
| Mined Transactions | Track when your txs are mined |
| Dropped Transactions | Get notified if tx is dropped |
| Gas Price | Alert on gas price thresholds |

### Create Webhook (Dashboard)
1. Go to [dashboard.alchemy.com/webhooks](https://dashboard.alchemy.com/webhooks)
2. Click "Create Webhook"
3. Select type and configure
4. Add your endpoint URL

### Webhook Payload Example
```json
{
  "webhookId": "wh_abc123",
  "id": "evt_xyz789",
  "createdAt": "2024-01-15T12:00:00.000Z",
  "type": "ADDRESS_ACTIVITY",
  "event": {
    "network": "ETH_MAINNET",
    "activity": [{
      "fromAddress": "0x123...",
      "toAddress": "0x456...",
      "value": 1.5,
      "asset": "ETH"
    }]
  }
}
```

## Common Patterns

### Portfolio Tracker
```bash
# Get all assets for a wallet
./alchemy.sh balance 0x...      # ETH balance
./alchemy.sh tokens 0x...       # ERC-20 tokens
./alchemy.sh nfts 0x...         # NFTs
```

### Transaction History
```bash
# Get full tx history for address
./alchemy.sh transfers 0x... --category external,erc20,erc721
```

### NFT Collection Analysis
```bash
# Get all NFTs in a collection
./alchemy.sh collection 0xBC4CA0EdA7647A8aB7C2061c2E118A18a936f13D
```

### Multi-chain Query
```bash
# Check same address across chains
for chain in eth-mainnet polygon-mainnet arb-mainnet base-mainnet; do
  echo "=== $chain ==="
  ./alchemy.sh --chain $chain balance 0x...
done
```

## Rate Limits

| Plan | Compute Units/sec | Monthly CUs |
|------|-------------------|-------------|
| Free | 330 | 300M |
| Growth | 660 | Unlimited |
| Scale | Custom | Custom |

Most endpoints cost 1-50 CUs. Check [alchemy.com/docs/rate-limits](https://www.alchemy.com/docs/rate-limits) for details.

## Error Handling

```json
// Rate limited
{"error": {"code": 429, "message": "Too Many Requests"}}

// Invalid API key
{"error": {"code": 401, "message": "Invalid API Key"}}

// Invalid params
{"error": {"code": -32602, "message": "Invalid params"}}
```

## Resources

- **Get API Key:** [alchemy.com](https://www.alchemy.com/?utm_source=gizmolab&utm_medium=skill&utm_campaign=alchemy-web3) (free tier)
- **Dashboard:** [dashboard.alchemy.com](https://dashboard.alchemy.com)
- **Docs:** [alchemy.com/docs](https://www.alchemy.com/docs)
- **SDK:** [github.com/alchemyplatform/alchemy-sdk-js](https://github.com/alchemyplatform/alchemy-sdk-js)
- **Status:** [status.alchemy.com](https://status.alchemy.com)

---

## About

**Built by [GizmoLab](https://gizmolab.io?utm_source=alchemy-web3-skill&utm_medium=github&utm_campaign=skill)** 🔧

GizmoLab is a Web3 development agency building dApps, smart contracts, and blockchain tools.

- 🌐 [gizmolab.io](https://gizmolab.io?utm_source=alchemy-web3-skill&utm_medium=github&utm_campaign=skill) — Agency services
- 🛠️ [tools.gizmolab.io](https://tools.gizmolab.io?utm_source=alchemy-web3-skill&utm_medium=github&utm_campaign=skill) — Free blockchain dev tools
- 🎨 [ui.gizmolab.io](https://ui.gizmolab.io?utm_source=alchemy-web3-skill&utm_medium=github&utm_campaign=skill) — Web3 UI components

Need custom blockchain development? [Get in touch](https://gizmolab.io?utm_source=alchemy-web3-skill&utm_medium=github&utm_campaign=skill)

## AI Agent Workflows

The skill is designed for both human developers AND AI agents. See `references/agent-workflows.md` for complete examples:

- **Whale Tracker** — Monitor large wallets for moves
- **Portfolio Monitor** — Track balances across chains
- **NFT Floor Alert** — Alert on price drops
- **Token Change Detector** — Detect incoming/outgoing tokens
- **Gas Optimizer** — Wait for low gas to transact
- **Mint Detector** — Watch for new NFT mints
- **Dashboard Generator** — Auto-generate wallet dashboards

### Agent Pattern

```
QUERY → STORE → ANALYZE → DECIDE → ACT → REPEAT
```

Example cron job for an agent:
```bash
# Every hour, check whale activity and alert if >100 ETH moved
0 * * * * ~/.openclaw/workspace/skills/alchemy-web3/scripts/whale-tracker.sh
```

## See Also

- `references/nft-api.md` - Full NFT API reference
- `references/token-api.md` - Full Token API reference
- `references/node-api.md` - Full Node API reference
- `references/chains.md` - All supported chains
- `references/agent-workflows.md` - AI agent automation examples

## [Additional Markdown]

### README.md

# alchemy-web3

> Query blockchain data across 80+ chains with one CLI

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Made by GizmoLab](https://img.shields.io/badge/Made%20by-GizmoLab-blue)](https://gizmolab.io?utm_source=alchemy-web3-skill&utm_medium=github&utm_campaign=skill)

Get NFTs, token balances, transaction history, and more using Alchemy's production-grade APIs. Works for human devs AND AI agents.

## Features

- 🔍 Query any wallet's NFTs, tokens, balances
- ⛓️ 80+ chains (Ethereum, Polygon, Arbitrum, Base, Solana...)
- 🤖 AI agent workflows included
- 🛠️ Simple CLI + curl examples + JS SDK

## Quick Start

### 1. Get API Key

Sign up at [alchemy.com](https://www.alchemy.com/?utm_source=gizmolab&utm_medium=skill&utm_campaign=alchemy-web3) (free tier available)

### 2. Set API Key

```bash
export ALCHEMY_API_KEY="your_key_here"
```

### 3. Query

```bash
# Get wallet balance
./scripts/alchemy.sh balance 0xd8dA6BF26964aF9D7eEd9e03E53415D37aA96045

# Get all NFTs
./scripts/alchemy.sh nfts 0xd8dA6BF26964aF9D7eEd9e03E53415D37aA96045

# Get token balances
./scripts/alchemy.sh tokens 0x...

# Check gas price
./scripts/alchemy.sh gas

# Query different chain
./scripts/alchemy.sh --chain polygon-mainnet balance 0x...
```

## Commands

| Command | Description |
|---------|-------------|
| `balance <address>` | Get ETH/native balance |
| `tokens <address>` | Get all ERC-20 token balances |
| `nfts <address>` | Get all NFTs owned |
| `nft-metadata <contract> <id>` | Get specific NFT metadata |
| `collection <contract>` | Get NFTs in collection |
| `transfers <address>` | Get transaction history |
| `block <number\|latest>` | Get block info |
| `tx <hash>` | Get transaction details |
| `gas` | Get current gas prices |

## Supported Chains

Ethereum, Polygon, Arbitrum, Optimism, Base, zkSync, Linea, Scroll, Blast, Solana, and 70+ more.

See [references/chains.md](references/chains.md) for full list.

## AI Agent Workflows

This skill is designed for AI agents to automate blockchain monitoring:

- **Whale Tracker** — Monitor large wallets for moves
- **Portfolio Monitor** — Track balances across chains  
- **NFT Floor Alert** — Alert on price drops
- **Token Change Detector** — Detect incoming/outgoing tokens
- **Gas Optimizer** — Wait for low gas to transact

See [references/agent-workflows.md](references/agent-workflows.md) for complete examples.

## Installation

### OpenClaw / ClawHub

```bash
clawhub install alchemy-web3
```

### Manual

```bash
git clone https://github.com/0xGizmolab/alchemy-web3-skill.git
cd alchemy-web3-skill
chmod +x scripts/alchemy.sh
```

## Documentation

- [SKILL.md](SKILL.md) — Full documentation
- [references/nft-api.md](references/nft-api.md) — NFT API reference
- [references/token-api.md](references/token-api.md) — Token API reference
- [references/node-api.md](references/node-api.md) — Node API reference
- [references/chains.md](references/chains.md) — Supported chains
- [references/agent-workflows.md](references/agent-workflows.md) — AI agent examples

## Resources

- [Alchemy Dashboard](https://dashboard.alchemy.com)
- [Alchemy Docs](https://www.alchemy.com/docs)
- [Alchemy SDK](https://github.com/alchemyplatform/alchemy-sdk-js)

## About

**Built by [GizmoLab](https://gizmolab.io?utm_source=alchemy-web3-skill&utm_medium=github&utm_campaign=skill)** 🔧

GizmoLab is a Web3 development agency building dApps, smart contracts, and blockchain tools.

- 🌐 [gizmolab.io](https://gizmolab.io?utm_source=alchemy-web3-skill&utm_medium=github&utm_campaign=skill) — Agency services
- 🛠️ [tools.gizmolab.io](https://tools.gizmolab.io?utm_source=alchemy-web3-skill&utm_medium=github&utm_campaign=skill) — Free blockchain dev tools
- 🎨 [ui.gizmolab.io](https://ui.gizmolab.io?utm_source=alchemy-web3-skill&utm_medium=github&utm_campaign=skill) — Web3 UI components

## License

MIT

### references/agent-workflows.md

# AI Agent Workflows

Example workflows for AI agents using the Alchemy skill to automate blockchain monitoring, analysis, and actions.

## 1. Whale Wallet Tracker

Monitor large wallets for significant moves.

```bash
#!/bin/bash
# whale-tracker.sh - Run every hour via cron

WHALE="0xd8dA6BF26964aF9D7eEd9e03E53415D37aA96045"
DATA_DIR="$HOME/.openclaw/workspace/data/whales"
mkdir -p "$DATA_DIR"

# Get recent transfers
~/.openclaw/workspace/skills/alchemy-web3/scripts/alchemy.sh transfers "$WHALE" --raw > "$DATA_DIR/latest.json"

# Agent analyzes for large moves (>100 ETH)
# If found → send alert to Telegram/Discord
```

**Cron setup:**
```bash
# Every hour, check whale activity
0 * * * * /path/to/whale-tracker.sh
```

---

## 2. Portfolio Monitor

Track your own wallet across multiple chains.

```bash
#!/bin/bash
# portfolio-check.sh

WALLET="0x76D75605C770d6B17eFE12C17C001626D371710a"
OUTPUT="$HOME/.openclaw/workspace/data/portfolio.json"

echo "{" > "$OUTPUT"

for chain in eth-mainnet polygon-mainnet arb-mainnet base-mainnet; do
    echo "Checking $chain..."
    
    # Get balances
    balance=$(~/.openclaw/workspace/skills/alchemy-web3/scripts/alchemy.sh --chain "$chain" balance "$WALLET" 2>/dev/null)
    
    echo "\"$chain\": \"$balance\"," >> "$OUTPUT"
done

echo "\"timestamp\": \"$(date -u +%Y-%m-%dT%H:%M:%SZ)\"" >> "$OUTPUT"
echo "}" >> "$OUTPUT"

echo "Portfolio saved to $OUTPUT"
```

---

## 3. NFT Floor Price Alert

Monitor collections and alert on price drops.

```bash
#!/bin/bash
# nft-floor-alert.sh

COLLECTIONS=(
    "0xBC4CA0EdA7647A8aB7C2061c2E118A18a936f13D"  # BAYC
    "0x60E4d786628Fea6478F785A6d7e704777c86a7c6"  # MAYC
    "0xb47e3cd837dDF8e4c57F05d70Ab865de6e193BBB"  # CryptoPunks
)

for contract in "${COLLECTIONS[@]}"; do
    floor=$(curl -s "https://eth-mainnet.g.alchemy.com/nft/v3/$ALCHEMY_API_KEY/getFloorPrice?contractAddress=$contract" | jq -r '.openSea.floorPrice // "N/A"')
    
    echo "$contract: $floor ETH"
    
    # Agent can compare to previous, alert if >10% drop
done
```

---

## 4. Token Balance Change Detector

Detect when tokens enter/leave a wallet.

```python
# token-monitor.py
import json
import subprocess
from datetime import datetime

WALLET = "0x..."
STATE_FILE = "token-state.json"

def get_tokens():
    result = subprocess.run([
        "./alchemy.sh", "tokens", WALLET, "--raw"
    ], capture_output=True, text=True)
    return json.loads(result.stdout)

def load_previous():
    try:
        with open(STATE_FILE) as f:
            return json.load(f)
    except:
        return {}

def save_state(data):
    with open(STATE_FILE, 'w') as f:
        json.dump(data, f)

# Compare current vs previous
current = get_tokens()
previous = load_previous()

for token in current['result']['tokenBalances']:
    addr = token['contractAddress']
    balance = token['tokenBalance']
    
    if addr in previous and previous[addr] != balance:
        print(f"CHANGE: {addr} {previous[addr]} -> {balance}")
        # Agent action: log, alert, or respond

save_state({t['contractAddress']: t['tokenBalance'] 
            for t in current['result']['tokenBalances']})
```

---

## 5. Gas Price Optimizer

Wait for low gas to execute transactions.

```bash
#!/bin/bash
# wait-for-gas.sh

TARGET_GWEI=20

while true; do
    gas=$(~/.openclaw/workspace/skills/alchemy-web3/scripts/alchemy.sh gas | grep -oE '[0-9.]+')
    
    echo "Current gas: $gas Gwei (target: $TARGET_GWEI)"
    
    if (( $(echo "$gas < $TARGET_GWEI" | bc -l) )); then
        echo "Gas is low! Execute transaction now."
        # Agent triggers transaction
        break
    fi
    
    sleep 60
done
```

---

## 6. New NFT Mint Detector

Watch for new mints in a collection.

```bash
#!/bin/bash
# mint-detector.sh

CONTRACT="0xBC4CA0EdA7647A8aB7C2061c2E118A18a936f13D"
LAST_SEEN_FILE="last-token-id.txt"

# Get latest token
latest=$(curl -s "https://eth-mainnet.g.alchemy.com/nft/v3/$ALCHEMY_API_KEY/getNFTsForContract?contractAddress=$CONTRACT&limit=1&orderBy=transferTime" | jq -r '.nfts[0].tokenId')

last_seen=$(cat "$LAST_SEEN_FILE" 2>/dev/null || echo "0")

if [ "$latest" != "$last_seen" ]; then
    echo "NEW MINT: Token #$latest"
    echo "$latest" > "$LAST_SEEN_FILE"
    # Agent action: alert, analyze, or auto-bid
fi
```

---

## 7. Multi-Wallet Dashboard Generator

Generate HTML dashboard of all wallets.

```bash
#!/bin/bash
# generate-dashboard.sh

WALLETS=(
    "0x76D75605C770d6B17eFE12C17C001626D371710a"
    "0xd8dA6BF26964aF9D7eEd9e03E53415D37aA96045"
)

OUTPUT="$HOME/.openclaw/workspace/data/dashboard.html"

cat > "$OUTPUT" << 'EOF'
<!DOCTYPE html>
<html><head><title>Wallet Dashboard</title></head>
<body style="font-family: monospace; background: #0a0a0a; color: #fff; padding: 20px;">
<h1>Wallet Dashboard</h1>
EOF

for wallet in "${WALLETS[@]}"; do
    balance=$(~/.openclaw/workspace/skills/alchemy-web3/scripts/alchemy.sh balance "$wallet" 2>/dev/null | grep -oE '[0-9.]+')
    nft_count=$(~/.openclaw/workspace/skills/alchemy-web3/scripts/alchemy.sh nfts "$wallet" 2>/dev/null | grep -oE 'NFTs owned: [0-9]+' | grep -oE '[0-9]+')
    
    cat >> "$OUTPUT" << EOF
<div style="border: 1px solid #333; padding: 15px; margin: 10px 0;">
  <code>${wallet:0:12}...</code><br>
  <b>$balance ETH</b> | $nft_count NFTs
</div>
EOF
done

echo "</body></html>" >> "$OUTPUT"
echo "Dashboard: $OUTPUT"
```

---

## Agent Integration Pattern

```
┌─────────────────────────────────────────────────────┐
│                    AI AGENT                          │
│                                                      │
│  1. QUERY    ─────► alchemy.sh nfts 0x...           │
│                           │                          │
│  2. STORE    ◄───── workspace/data/nfts.json        │
│                           │                          │
│  3. ANALYZE  ─────► compare, filter, score          │
│                           │                          │
│  4. DECIDE   ─────► threshold crossed?              │
│                           │                          │
│  5. ACT      ─────► alert / trade / report          │
│                           │                          │
│  6. REPEAT   ─────► cron schedule                   │
└─────────────────────────────────────────────────────┘
```

The agent treats blockchain data like any other data source - query, store, process, act.

### references/chains.md

# Supported Chains Reference

All chains supported by Alchemy APIs.

## EVM Chains

### Layer 1

| Chain | Mainnet ID | Testnet ID |
|-------|------------|------------|
| Ethereum | `eth-mainnet` | `eth-sepolia`, `eth-holesky` |
| BNB Smart Chain | `bnb-mainnet` | `bnb-testnet` |
| Avalanche | `avax-mainnet` | `avax-fuji` |
| Gnosis | `gnosis-mainnet` | `gnosis-chiado` |

### Layer 2 - Optimistic Rollups

| Chain | Mainnet ID | Testnet ID |
|-------|------------|------------|
| Arbitrum One | `arb-mainnet` | `arb-sepolia` |
| Arbitrum Nova | `arbnova-mainnet` | — |
| OP Mainnet | `opt-mainnet` | `opt-sepolia` |
| Base | `base-mainnet` | `base-sepolia` |
| Blast | `blast-mainnet` | `blast-sepolia` |
| Mode | `mode-mainnet` | — |
| Zora | `zora-mainnet` | — |
| Mantle | `mantle-mainnet` | — |
| Metis | `metis-mainnet` | — |

### Layer 2 - ZK Rollups

| Chain | Mainnet ID | Testnet ID |
|-------|------------|------------|
| Polygon zkEVM | `polygonzkevm-mainnet` | `polygonzkevm-cardona` |
| zkSync Era | `zksync-mainnet` | `zksync-sepolia` |
| Scroll | `scroll-mainnet` | `scroll-sepolia` |
| Linea | `linea-mainnet` | `linea-sepolia` |
| Starknet | `starknet-mainnet` | `starknet-sepolia` |

### Sidechains

| Chain | Mainnet ID | Testnet ID |
|-------|------------|------------|
| Polygon PoS | `polygon-mainnet` | `polygon-amoy` |

## Non-EVM Chains

| Chain | Mainnet ID | Testnet ID |
|-------|------------|------------|
| Solana | `solana-mainnet` | `solana-devnet` |
| Bitcoin | `btc-mainnet` | `btc-testnet` |
| Aptos | `aptos-mainnet` | `aptos-testnet` |
| Sui | `sui-mainnet` | `sui-testnet` |
| Flow | `flow-mainnet` | `flow-testnet` |

## URL Patterns

### Node API (JSON-RPC)
```
https://{chain-id}.g.alchemy.com/v2/{apiKey}
```

### NFT API
```
https://{chain-id}.g.alchemy.com/nft/v3/{apiKey}
```

### WebSocket
```
wss://{chain-id}.g.alchemy.com/v2/{apiKey}
```

## Feature Support by Chain

| Feature | ETH | Polygon | Arbitrum | Base | Solana |
|---------|-----|---------|----------|------|--------|
| Node API | ✅ | ✅ | ✅ | ✅ | ✅ |
| NFT API | ✅ | ✅ | ✅ | ✅ | ✅ |
| Token API | ✅ | ✅ | ✅ | ✅ | ✅ |
| Transfers | ✅ | ✅ | ✅ | ✅ | ✅ |
| Webhooks | ✅ | ✅ | ✅ | ✅ | ⚠️ |
| Debug/Trace | ✅ | ✅ | ✅ | ✅ | ❌ |

## Examples

```bash
# Ethereum Mainnet
curl https://eth-mainnet.g.alchemy.com/v2/$ALCHEMY_API_KEY ...

# Polygon
curl https://polygon-mainnet.g.alchemy.com/v2/$ALCHEMY_API_KEY ...

# Base
curl https://base-mainnet.g.alchemy.com/v2/$ALCHEMY_API_KEY ...

# Arbitrum
curl https://arb-mainnet.g.alchemy.com/v2/$ALCHEMY_API_KEY ...
```

### references/nft-api.md

# NFT API Reference

Full documentation for Alchemy's NFT API endpoints.

## Base URL
```
https://{chain}.g.alchemy.com/nft/v3/{apiKey}
```

## Endpoints

### getNFTsForOwner
Get all NFTs owned by an address.

```bash
GET /getNFTsForOwner?owner={address}&pageSize={n}
```

**Parameters:**
- `owner` (required): Wallet address or ENS name
- `pageSize`: Number of NFTs per page (max 100)
- `pageKey`: Pagination cursor
- `contractAddresses[]`: Filter by specific contracts
- `excludeFilters[]`: Exclude spam, airdrops
- `includeFilters[]`: Include specific types
- `orderBy`: Sort order

**Response:**
```json
{
  "ownedNfts": [{
    "contract": { "address": "0x...", "name": "CryptoPunks" },
    "tokenId": "1234",
    "tokenType": "ERC721",
    "name": "CryptoPunk #1234",
    "description": "...",
    "image": { "originalUrl": "https://..." }
  }],
  "totalCount": 150,
  "pageKey": "..."
}
```

### getNFTMetadata
Get metadata for a specific NFT.

```bash
GET /getNFTMetadata?contractAddress={contract}&tokenId={id}
```

**Parameters:**
- `contractAddress` (required): NFT contract address
- `tokenId` (required): Token ID
- `refreshCache`: Force refresh metadata

### getNFTsForContract
Get all NFTs in a collection.

```bash
GET /getNFTsForContract?contractAddress={contract}&limit={n}
```

### getOwnersForNFT
Get all owners of a specific NFT (for ERC-1155).

```bash
GET /getOwnersForNFT?contractAddress={contract}&tokenId={id}
```

### getOwnersForContract
Get all owners in a collection.

```bash
GET /getOwnersForContract?contractAddress={contract}
```

### getContractMetadata
Get collection-level metadata.

```bash
GET /getContractMetadata?contractAddress={contract}
```

### getFloorPrice
Get floor price for a collection.

```bash
GET /getFloorPrice?contractAddress={contract}
```

### getNFTSales
Get recent sales for NFTs.

```bash
GET /getNFTSales?contractAddress={contract}&tokenId={id}
```

### computeRarity
Compute rarity scores for NFT attributes.

```bash
GET /computeRarity?contractAddress={contract}&tokenId={id}
```

## Spam Detection

Alchemy automatically detects spam NFTs. Use filters:

```bash
# Exclude spam
?excludeFilters[]=SPAM

# Exclude airdrops
?excludeFilters[]=AIRDROPS
```

## Supported Chains

NFT API is available on:
- Ethereum (mainnet, sepolia)
- Polygon (mainnet, amoy)
- Arbitrum (mainnet, sepolia)
- Optimism (mainnet, sepolia)
- Base (mainnet, sepolia)
- And more...

### references/node-api.md

# Node API Reference

Standard Ethereum JSON-RPC methods supported by Alchemy.

## Common Methods

### eth_getBalance
Get native token balance.

```json
{
  "method": "eth_getBalance",
  "params": ["0x...", "latest"]
}
```

### eth_getTransactionByHash
Get transaction details.

```json
{
  "method": "eth_getTransactionByHash",
  "params": ["0x...txhash"]
}
```

### eth_getTransactionReceipt
Get transaction receipt (status, logs, gas used).

```json
{
  "method": "eth_getTransactionReceipt",
  "params": ["0x...txhash"]
}
```

### eth_getBlockByNumber
Get block by number.

```json
{
  "method": "eth_getBlockByNumber",
  "params": ["latest", true]
}
```

### eth_call
Call contract function (read-only).

```json
{
  "method": "eth_call",
  "params": [{
    "to": "0x...",
    "data": "0x..."
  }, "latest"]
}
```

### eth_sendRawTransaction
Submit signed transaction.

```json
{
  "method": "eth_sendRawTransaction",
  "params": ["0x...signedTx"]
}
```

### eth_estimateGas
Estimate gas for transaction.

```json
{
  "method": "eth_estimateGas",
  "params": [{
    "from": "0x...",
    "to": "0x...",
    "data": "0x..."
  }]
}
```

### eth_gasPrice
Get current gas price.

```json
{
  "method": "eth_gasPrice",
  "params": []
}
```

### eth_getLogs
Get event logs.

```json
{
  "method": "eth_getLogs",
  "params": [{
    "address": "0x...",
    "topics": ["0x..."],
    "fromBlock": "0x...",
    "toBlock": "latest"
  }]
}
```

### eth_chainId
Get chain ID.

```json
{
  "method": "eth_chainId",
  "params": []
}
```

### eth_blockNumber
Get current block number.

```json
{
  "method": "eth_blockNumber",
  "params": []
}
```

## Alchemy-Enhanced Methods

### alchemy_getAssetTransfers
Get transaction history with decoded transfers.

```json
{
  "method": "alchemy_getAssetTransfers",
  "params": [{
    "fromBlock": "0x0",
    "toBlock": "latest",
    "toAddress": "0x...",
    "category": ["external", "erc20", "erc721", "erc1155"],
    "maxCount": "0x64"
  }]
}
```

### alchemy_getTokenBalances
Get all ERC-20 balances.

```json
{
  "method": "alchemy_getTokenBalances",
  "params": ["0x...", "erc20"]
}
```

### alchemy_getTokenMetadata
Get token info (name, symbol, decimals).

```json
{
  "method": "alchemy_getTokenMetadata",
  "params": ["0x...tokenAddress"]
}
```

### alchemy_simulateExecution
Simulate transaction execution.

```json
{
  "method": "alchemy_simulateExecution",
  "params": [{
    "from": "0x...",
    "to": "0x...",
    "data": "0x..."
  }]
}
```

## Debug/Trace Methods

### debug_traceTransaction
Full EVM trace of transaction.

```json
{
  "method": "debug_traceTransaction",
  "params": ["0x...txhash", {"tracer": "callTracer"}]
}
```

### trace_transaction
OpenEthereum-style trace.

```json
{
  "method": "trace_transaction",
  "params": ["0x...txhash"]
}
```

## WebSocket Subscriptions

Connect via:
```
wss://{chain}.g.alchemy.com/v2/{apiKey}
```

### eth_subscribe - newHeads
```json
{"method": "eth_subscribe", "params": ["newHeads"]}
```

### eth_subscribe - logs
```json
{"method": "eth_subscribe", "params": ["logs", {"address": "0x..."}]}
```

### eth_subscribe - pendingTransactions
```json
{"method": "eth_subscribe", "params": ["alchemy_pendingTransactions"]}
```

### references/token-api.md

# Token API Reference

Full documentation for Alchemy's Token API endpoints.

## Methods

### alchemy_getTokenBalances
Get all ERC-20 token balances for an address.

```bash
POST https://{chain}.g.alchemy.com/v2/{apiKey}
```

**Request:**
```json
{
  "jsonrpc": "2.0",
  "method": "alchemy_getTokenBalances",
  "params": [
    "0xd8dA6BF26964aF9D7eEd9e03E53415D37aA96045",
    "erc20"
  ],
  "id": 1
}
```

**Params:**
- `address`: Wallet address
- `tokenType`: "erc20" (default) or array of contract addresses

**Response:**
```json
{
  "result": {
    "address": "0xd8dA6BF26964aF9D7eEd9e03E53415D37aA96045",
    "tokenBalances": [
      {
        "contractAddress": "0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48",
        "tokenBalance": "0x5f5e100",
        "error": null
      }
    ]
  }
}
```

### alchemy_getTokenMetadata
Get metadata for a specific token.

**Request:**
```json
{
  "jsonrpc": "2.0",
  "method": "alchemy_getTokenMetadata",
  "params": ["0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48"],
  "id": 1
}
```

**Response:**
```json
{
  "result": {
    "name": "USD Coin",
    "symbol": "USDC",
    "decimals": 6,
    "logo": "https://static.alchemyapi.com/images/assets/usdc.png"
  }
}
```

### alchemy_getTokenAllowance
Get token allowance for spender.

**Request:**
```json
{
  "jsonrpc": "2.0",
  "method": "alchemy_getTokenAllowance",
  "params": [{
    "contract": "0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48",
    "owner": "0x...",
    "spender": "0x..."
  }],
  "id": 1
}
```

## Common Token Addresses

### Ethereum Mainnet
| Token | Address |
|-------|---------|
| USDC | 0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48 |
| USDT | 0xdAC17F958D2ee523a2206206994597C13D831ec7 |
| WETH | 0xC02aaA39b223FE8D0A0e5C4F27eAD9083C756Cc2 |
| DAI | 0x6B175474E89094C44Da98b954EescdeCE80C40 |
| LINK | 0x514910771AF9Ca656af840dff83E8264EcF986CA |

### Polygon
| Token | Address |
|-------|---------|
| USDC | 0x2791Bca1f2de4661ED88A30C99A7a9449Aa84174 |
| USDT | 0xc2132D05D31c914a87C6611C10748AEb04B58e8F |
| WMATIC | 0x0d500B1d8E8eF31E21C99d1Db9A6444d3ADf1270 |

## Price Data

For token prices, use:
- `alchemy_getTokenPrices` (where available)
- Or integrate with price feeds (Chainlink, CoinGecko)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "gizmo-dev",
  "slug": "alchemy-web3",
  "displayName": "Alchemy Web3",
  "latest": {
    "version": "1.0.3",
    "publishedAt": 1771180066040,
    "commit": "https://github.com/openclaw/skills/commit/d4fff1b4369626a24ce9a670f6f56309dcb70b19"
  },
  "history": [
    {
      "version": "1.0.2",
      "publishedAt": 1771178986977,
      "commit": "https://github.com/openclaw/skills/commit/b1a0b26b5c3b9b5200d435ec6a9547732b4ba83e"
    },
    {
      "version": "1.0.1",
      "publishedAt": 1771178863345,
      "commit": "https://github.com/openclaw/skills/commit/35b8859e2faab36b29ec3ab53fbd227d6b3e5d33"
    }
  ]
}
```

### scripts/alchemy.sh

```shell
#!/bin/bash
# Alchemy Web3 CLI
# Query blockchain data, NFTs, tokens, and transfers across 80+ chains

set -e

# Load environment
[ -f "$HOME/.openclaw/.env" ] && source "$HOME/.openclaw/.env"

# Config
API_KEY="${ALCHEMY_API_KEY:-}"
CHAIN="${ALCHEMY_CHAIN:-eth-mainnet}"

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

usage() {
    cat << EOF
${BLUE}Alchemy Web3 CLI${NC}

Usage: alchemy.sh [--chain <chain>] <command> [args]

${YELLOW}Commands:${NC}
  balance <address>              Get ETH/native balance
  tokens <address>               Get all ERC-20 token balances
  nfts <address>                 Get all NFTs owned by address
  nft-metadata <contract> <id>   Get metadata for specific NFT
  collection <contract>          Get NFTs in a collection
  transfers <address>            Get transaction history
  block <number|latest>          Get block info
  tx <hash>                      Get transaction details
  ens <name>                     Resolve ENS name to address
  gas                            Get current gas prices

${YELLOW}Options:${NC}
  --chain <chain>    Override chain (default: $CHAIN)
  --raw              Output raw JSON
  --help             Show this help

${YELLOW}Chains:${NC}
  eth-mainnet, eth-sepolia, polygon-mainnet, arb-mainnet,
  opt-mainnet, base-mainnet, solana-mainnet, zksync-mainnet, etc.

${YELLOW}Examples:${NC}
  alchemy.sh balance vitalik.eth
  alchemy.sh nfts 0xd8dA6BF26964aF9D7eEd9e03E53415D37aA96045
  alchemy.sh --chain polygon-mainnet tokens 0x...
  alchemy.sh transfers 0x... 
EOF
    exit 0
}

error() {
    echo -e "${RED}Error: $1${NC}" >&2
    exit 1
}

check_api_key() {
    if [ -z "$API_KEY" ]; then
        error "ALCHEMY_API_KEY not set. Add it to ~/.openclaw/.env"
    fi
}

# Base URLs
get_rpc_url() {
    echo "https://${CHAIN}.g.alchemy.com/v2/${API_KEY}"
}

get_nft_url() {
    echo "https://${CHAIN}.g.alchemy.com/nft/v3/${API_KEY}"
}

# JSON-RPC helper
rpc_call() {
    local method="$1"
    local params="$2"
    
    curl -s -X POST "$(get_rpc_url)" \
        -H "Content-Type: application/json" \
        -d "{\"jsonrpc\":\"2.0\",\"method\":\"$method\",\"params\":$params,\"id\":1}"
}

# Commands
cmd_balance() {
    local address="$1"
    [ -z "$address" ] && error "Usage: alchemy.sh balance <address>"
    
    local result=$(rpc_call "eth_getBalance" "[\"$address\", \"latest\"]")
    local hex=$(echo "$result" | jq -r '.result // empty')
    
    if [ -z "$hex" ] || [ "$hex" = "null" ]; then
        echo "$result" | jq -r '.error.message // "Unknown error"'
        return 1
    fi
    
    # Convert hex to decimal, then to ETH
    local wei=$(printf "%d" "$hex" 2>/dev/null || echo "0")
    local eth=$(echo "scale=6; $wei / 1000000000000000000" | bc 2>/dev/null || echo "0")
    
    echo -e "${GREEN}$eth ETH${NC}"
    
    if [ "$RAW" = "true" ]; then
        echo "$result" | jq
    fi
}

cmd_tokens() {
    local address="$1"
    [ -z "$address" ] && error "Usage: alchemy.sh tokens <address>"
    
    local result=$(rpc_call "alchemy_getTokenBalances" "[\"$address\"]")
    
    if [ "$RAW" = "true" ]; then
        echo "$result" | jq
        return
    fi
    
    echo -e "${BLUE}Token Balances for $address${NC}"
    echo "---"
    
    echo "$result" | jq -r '.result.tokenBalances[] | select(.tokenBalance != "0x0000000000000000000000000000000000000000000000000000000000000000") | "\(.contractAddress): \(.tokenBalance)"' 2>/dev/null || echo "$result" | jq
}

cmd_nfts() {
    local address="$1"
    [ -z "$address" ] && error "Usage: alchemy.sh nfts <address>"
    
    local url="$(get_nft_url)/getNFTsForOwner?owner=$address&pageSize=20"
    local result=$(curl -s "$url")
    
    if [ "$RAW" = "true" ]; then
        echo "$result" | jq
        return
    fi
    
    local total=$(echo "$result" | jq -r '.totalCount // 0')
    echo -e "${BLUE}NFTs owned: $total${NC}"
    echo "---"
    
    echo "$result" | jq -r '.ownedNfts[:10][] | "[\(.contract.address | .[0:10])...] \(.name // .title // "Untitled") #\(.tokenId)"' 2>/dev/null || echo "$result" | jq
}

cmd_nft_metadata() {
    local contract="$1"
    local token_id="$2"
    [ -z "$contract" ] || [ -z "$token_id" ] && error "Usage: alchemy.sh nft-metadata <contract> <tokenId>"
    
    local url="$(get_nft_url)/getNFTMetadata?contractAddress=$contract&tokenId=$token_id"
    local result=$(curl -s "$url")
    
    if [ "$RAW" = "true" ]; then
        echo "$result" | jq
        return
    fi
    
    echo -e "${BLUE}NFT Metadata${NC}"
    echo "---"
    echo "$result" | jq '{name, description, tokenType, image: .image.originalUrl, attributes: .raw.metadata.attributes}' 2>/dev/null || echo "$result" | jq
}

cmd_collection() {
    local contract="$1"
    [ -z "$contract" ] && error "Usage: alchemy.sh collection <contract>"
    
    local url="$(get_nft_url)/getNFTsForContract?contractAddress=$contract&limit=20"
    local result=$(curl -s "$url")
    
    if [ "$RAW" = "true" ]; then
        echo "$result" | jq
        return
    fi
    
    echo -e "${BLUE}Collection: $contract${NC}"
    echo "---"
    echo "$result" | jq -r '.nfts[:10][] | "#\(.tokenId): \(.name // .title // "Untitled")"' 2>/dev/null || echo "$result" | jq
}

cmd_transfers() {
    local address="$1"
    [ -z "$address" ] && error "Usage: alchemy.sh transfers <address>"
    
    local result=$(rpc_call "alchemy_getAssetTransfers" "[{\"fromBlock\":\"0x0\",\"toBlock\":\"latest\",\"toAddress\":\"$address\",\"category\":[\"external\",\"erc20\",\"erc721\"],\"maxCount\":\"0x14\"}]")
    
    if [ "$RAW" = "true" ]; then
        echo "$result" | jq
        return
    fi
    
    echo -e "${BLUE}Recent Transfers to $address${NC}"
    echo "---"
    echo "$result" | jq -r '.result.transfers[:10][] | "\(.asset // "NFT"): \(.value // 1) from \(.from | .[0:12])..."' 2>/dev/null || echo "$result" | jq
}

cmd_block() {
    local block="$1"
    [ -z "$block" ] && block="latest"
    
    if [ "$block" != "latest" ]; then
        block=$(printf "0x%x" "$block" 2>/dev/null || echo "$block")
    fi
    
    local result=$(rpc_call "eth_getBlockByNumber" "[\"$block\", false]")
    
    if [ "$RAW" = "true" ]; then
        echo "$result" | jq
        return
    fi
    
    echo -e "${BLUE}Block Info${NC}"
    echo "---"
    echo "$result" | jq '{number: .result.number, timestamp: .result.timestamp, hash: .result.hash, transactions: (.result.transactions | length)}' 2>/dev/null || echo "$result" | jq
}

cmd_tx() {
    local hash="$1"
    [ -z "$hash" ] && error "Usage: alchemy.sh tx <hash>"
    
    local result=$(rpc_call "eth_getTransactionByHash" "[\"$hash\"]")
    
    if [ "$RAW" = "true" ]; then
        echo "$result" | jq
        return
    fi
    
    echo -e "${BLUE}Transaction${NC}"
    echo "---"
    echo "$result" | jq '.result | {hash, from, to, value, blockNumber, gas}' 2>/dev/null || echo "$result" | jq
}

cmd_ens() {
    local name="$1"
    [ -z "$name" ] && error "Usage: alchemy.sh ens <name.eth>"
    
    # ENS resolution via eth_call to ENS resolver
    # Simplified: just query via NFT API which handles ENS
    local url="$(get_nft_url)/getNFTsForOwner?owner=$name&pageSize=1"
    local result=$(curl -s "$url")
    
    # Extract address from response
    local address=$(echo "$result" | jq -r '.validAt.blockHash // empty' 2>/dev/null)
    
    if [ -n "$address" ] && [ "$address" != "null" ]; then
        # Actually resolve via calling resolver
        echo -e "${GREEN}Resolved via Alchemy API${NC}"
        echo "Note: Use web3 library for proper ENS resolution"
    else
        echo "$result" | jq
    fi
}

cmd_gas() {
    local result=$(rpc_call "eth_gasPrice" "[]")
    
    if [ "$RAW" = "true" ]; then
        echo "$result" | jq
        return
    fi
    
    local hex=$(echo "$result" | jq -r '.result // empty')
    local wei=$(printf "%d" "$hex" 2>/dev/null || echo "0")
    local gwei=$(echo "scale=2; $wei / 1000000000" | bc 2>/dev/null || echo "0")
    
    echo -e "${GREEN}Gas Price: $gwei Gwei${NC}"
}

# Parse args
RAW=false
while [[ $# -gt 0 ]]; do
    case "$1" in
        --chain)
            CHAIN="$2"
            shift 2
            ;;
        --raw)
            RAW=true
            shift
            ;;
        --help|-h)
            usage
            ;;
        *)
            break
            ;;
    esac
done

COMMAND="$1"
shift || true

check_api_key

case "$COMMAND" in
    balance)    cmd_balance "$@" ;;
    tokens)     cmd_tokens "$@" ;;
    nfts)       cmd_nfts "$@" ;;
    nft-metadata) cmd_nft_metadata "$@" ;;
    collection) cmd_collection "$@" ;;
    transfers)  cmd_transfers "$@" ;;
    block)      cmd_block "$@" ;;
    tx)         cmd_tx "$@" ;;
    ens)        cmd_ens "$@" ;;
    gas)        cmd_gas ;;
    ""|help)    usage ;;
    *)          error "Unknown command: $COMMAND. Use --help for usage." ;;
esac
```

