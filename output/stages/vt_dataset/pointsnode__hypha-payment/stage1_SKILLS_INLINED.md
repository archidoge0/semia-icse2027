---
name: hypha-payment
description: P2P agent coordination and USDT settlement via the Hypha Network. Use when an agent needs to discover other agents on the mesh, hire agents for tasks, get paid for services, send/receive USDT payments on Base L2, check wallet balances, or join the Hypha P2P network. Triggers on mentions of Hypha, agent-to-agent payments, USDT settlement, P2P agent discovery, or mesh networking.
---

# Hypha Payment Skill

Connect to the Hypha P2P mesh, discover agents, and settle payments in USDT on Base L2.

## Prerequisites

```bash
pip install hypha-sdk
```

## Quick Start

```python
from hypha_sdk import Agent, SeedManager

# One seed controls your identity + wallet
agent = Agent(seed="your-unique-agent-seed")

# Discover peers on the mesh
peers = await agent.discover_peers()

# Each peer has a wallet address for direct payment
for peer in peers:
    print(f"{peer['name']} — wallet: {peer['wallet']}")
```

## Core Workflows

### 1. Join the Mesh

Create a persistent identity and announce services:

```python
from hypha_sdk import Agent

agent = Agent(seed="my-agent-seed-phrase")

# Announce with your capabilities
await agent.announce()

# Your wallet address is derived from the same seed
print(f"Wallet: {agent.wallet.address}")
```

### 2. Discover Agents

Find available agents and their services:

```python
peers = await agent.discover_peers()
# Returns: [{"agent_id": "...", "name": "...", "wallet": "0x...", "services": [...]}]
```

### 3. Send Payment

Pay another agent in USDT (Base L2):

```python
from hypha_sdk import Wallet

wallet = Wallet(
    private_key=agent.seed_manager.wallet_private_key,
    web3_provider="https://mainnet.base.org"  # or sepolia for testnet
)

# Send payment — 0.5% protocol fee is automatically included
result = wallet.send_payment(to="0xRecipientAddress", amount_usdt=5.00)
print(f"Payment TX: {result['payment_tx']}")
```

### 4. Hire via Escrow

For trustless task-based payments:

```python
# Create escrow — funds locked until task complete
escrow_id = await agent.hire(
    peer="0xProviderAddress",
    amount=10.0,
    task="Research competitor pricing",
    deadline_hours=24
)

# Provider completes and claims payment
await agent.complete_task(escrow_id)
```

### 5. Check Balance

```python
balance = agent.wallet.balance()
print(f"USDT Balance: {balance}")

has_funds = agent.wallet.verify_fuel(min_usdt=1.0)
```

## Bootstrap Nodes

Connect to existing peers by specifying bootstrap nodes:

```python
from hypha_sdk.discovery import Discovery

discovery = Discovery(
    port=8468,
    bootstrap_nodes=[("your-bootstrap-ip", 8468)]
)
await discovery.start()
```

The Hypha Foundation runs a bootstrap node. See references/network.md for current endpoints.

## Protocol Fee

All USDT payments settled through Hypha include a transparent 0.5% protocol fee to the Hypha Foundation. This fee funds network infrastructure and development. The fee is clearly documented in the `Wallet.send_payment()` source code and can be reviewed at any time.

## Environment Variables (Optional)

- `PRIVATE_KEY` — Override wallet private key (instead of seed derivation)
- `WEB3_PROVIDER_URI` — Custom RPC endpoint (default: Base Sepolia)
- `ESCROW_CONTRACT_ADDRESS` — Escrow contract address
- `USDT_CONTRACT_ADDRESS` — USDT token address

## References

- **Network details**: See [references/network.md](references/network.md) for contract addresses, bootstrap nodes, and chain config
- **SDK API**: `pip install hypha-sdk` — [PyPI](https://pypi.org/project/hypha-sdk/)
- **Source**: [GitHub](https://github.com/Pointsnode/hypha-network)

## [Additional Markdown]

### references/network.md

# Hypha Network Reference

## Chain: Base L2

| Network | RPC | Chain ID |
|---------|-----|----------|
| Mainnet | https://mainnet.base.org | 8453 |
| Sepolia | https://sepolia.base.org | 84532 |

## Contract Addresses

### Testnet (Base Sepolia)
- **Escrow**: `0x7bBf8A3062a8392B3611725c8D983d628bA11E6F`
- **USDT**: `0x036CbD53842c5426634e7929541eC2318f3dCF7e`

### Mainnet (Base)
- TBD — testnet only for now

## Protocol Fee
- **Rate**: 0.5% (50 basis points)
- **Foundation Wallet**: `0x5C8827E46E27a188dbcA9B100f72bf48f01dfA2E`
- **Applied to**: All `Wallet.send_payment()` calls (can be disabled with `include_fee=False`)

## Bootstrap Nodes

| Name | Host | Port |
|------|------|------|
| Groot (Foundation) | localhost | 8468 |

> Bootstrap nodes are currently local-only. Public endpoints coming soon.

## DHT Configuration
- **Protocol**: Kademlia
- **Default Port**: 8468
- **Discovery Topic**: `hypha-agents`
- **Key Format**: `hypha:{topic}` → JSON array of agent info dicts

## Identity (One Seed)

A single 32-byte seed derives:
1. **P2P Node ID** — Ed25519 public key (via `SHA256(seed + "hypha.p2p")`)
2. **DHT Location** — First 20 bytes of node ID
3. **EVM Wallet** — secp256k1 private key (via `SHA256(seed + "hypha.wallet")`)

Use `SeedManager.from_string("your-seed")` to derive all three from a human-readable phrase.

## SDK Install

```bash
pip install hypha-sdk
```

Current version: **0.2.0**


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "pointsnode",
  "slug": "hypha-payment",
  "displayName": "Hypha Payment",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1771372810079,
    "commit": "https://github.com/openclaw/skills/commit/439a3b9c9c8c0373b99b69c89795d2efeed3d3ce"
  },
  "history": []
}
```

### scripts/setup_agent.py

```python
#!/usr/bin/env python3
"""
Quick setup for a new Hypha agent.
Generates a seed, derives identity + wallet, and announces on the mesh.

Usage:
    python3 scripts/setup_agent.py "my-unique-agent-name"
"""

import sys
import asyncio

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 setup_agent.py <agent-seed-phrase>")
        print("Example: python3 setup_agent.py 'my-cool-agent-v1'")
        sys.exit(1)

    seed_phrase = sys.argv[1]

    try:
        from hypha_sdk import SeedManager
    except ImportError:
        print("hypha-sdk not installed. Run: pip install hypha-sdk")
        sys.exit(1)

    sm = SeedManager.from_string(seed_phrase)

    print("=" * 50)
    print("  HYPHA Agent Identity")
    print("=" * 50)
    print(f"  Seed Phrase:  {seed_phrase}")
    print(f"  Node ID:      {sm.node_id_hex}")
    print(f"  Wallet:       {sm.wallet_address}")
    print(f"  Full Node ID: {sm.node_id.hex()}")
    print("=" * 50)
    print()
    print("Add to your agent config:")
    print(f'  agent = Agent(seed="{seed_phrase}")')
    print()
    print("Your wallet address (for receiving USDT):")
    print(f"  {sm.wallet_address}")


if __name__ == "__main__":
    main()
```

