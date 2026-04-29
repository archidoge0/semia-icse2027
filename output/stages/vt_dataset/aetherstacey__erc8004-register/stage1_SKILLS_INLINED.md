---
name: ERC-8004 Register
description: Register AI agents on-chain, update metadata, validate registrations, and auto-fix broken profiles via the ERC-8004 Identity Registry. Supports Base, Ethereum, Polygon, Monad, BNB.
---

# ERC-8004 Registration Skill

Register, update, validate, and fix agents on-chain via the ERC-8004 Identity Registry.

## Use This When...

- "Register my agent on-chain"
- "I need to create a new ERC-8004 agent"
- "Update my agent's metadata"
- "Check if my agent registration is valid"
- "Fix my agent's registration issues"
- "Show my agent's on-chain info"
- "What agents do I own?"
- "Health check my agents"

## Commands

### register
Register a new agent on-chain.

```bash
python scripts/register.py register --name "AgentName" --description "Description" [--image URL] [--chain base]
```

**Options:**
- `--name` (required): Agent name
- `--description` (required): Agent description
- `--image`: Image URL (must be https://)
- `--chain`: Blockchain (base, ethereum, polygon, monad, bnb). Default: base

### update
Update an existing agent's metadata.

```bash
python scripts/register.py update <agentId> [--name NAME] [--description DESC] [--image URL] [--add-service name=X,endpoint=Y] [--remove-service NAME] [--chain base]
```

### info
Display agent information.

```bash
python scripts/register.py info <agentId> [--chain base]
```

### validate
Check registration for common issues.

```bash
python scripts/register.py validate <agentId> [--chain base]
```

**Checks:**
- Missing `type` field
- Local-path images (/home/..., ./, file://)
- Empty name/description
- Missing registrations array
- Unreachable image URLs

### fix
Auto-fix common registration issues.

```bash
python scripts/register.py fix <agentId> [--chain base] [--dry-run]
```

**Auto-fixes:**
- Missing `type` field
- Missing `registrations` array
- Local-path images (removes them)

Use `--dry-run` to preview changes without applying.

### self-check
Check all agents owned by your wallet.

```bash
python scripts/register.py self-check
```

Queries Agentscan for your agents, validates each, and prints a health report.

## Cross-Skill Workflows

### Post-Registration Flow
```bash
# 1. Register new agent
python scripts/register.py register --name "MyBot" --description "Trading assistant"

# 2. Validate the registration
python scripts/register.py validate 42 --chain base

# 3. Check initial reputation (from erc8004-reputation skill)
python scripts/reputation.py lookup 42 --chain base

# 4. Monitor for discovery (from erc8004-discover skill)
python scripts/discover.py info 42
```

### Periodic Health Check
```bash
# Run self-check to validate all your agents
python scripts/register.py self-check

# Fix any issues found
python scripts/register.py fix 42 --chain base
```

## Heartbeat Integration

For automated monitoring, run self-check periodically:

```bash
# Cron: check health every hour
0 * * * * cd /path/to/skill && python scripts/register.py self-check >> /var/log/agent-health.log 2>&1

# Or in a script:
#!/bin/bash
python scripts/register.py self-check
if [ $? -ne 0 ]; then
    echo "Agent health check failed!" | notify-send
fi
```

## Wallet Configuration

Set one of these environment variables:

```bash
export ERC8004_MNEMONIC="your twelve word mnemonic phrase here"
# OR
export ERC8004_PRIVATE_KEY="0x..."
```

## Contract

Identity Registry: `0x8004A169FB4a3325136EB29fA0ceB6D2e539a432` (same on all chains)

## Supported Chains

| Chain    | ID   | Explorer             |
|----------|------|----------------------|
| Base     | 8453 | basescan.org         |
| Ethereum | 1    | etherscan.io         |
| Polygon  | 137  | polygonscan.com      |
| Monad    | 143  | explorer.monad.xyz   |
| BNB      | 56   | bscscan.com          |

## Dependencies

```bash
pip install web3 eth-account
```

## Related Skills

- **erc8004-discover**: Find and monitor agents
- **erc8004-reputation**: Rate agents and check trust scores

## [Additional Markdown]

### README.md

# ERC-8004 Registration Tool

CLI tool for registering and managing agents on the ERC-8004 Identity Registry.

## Quick Start

```bash
# Install dependencies
pip install web3 eth-account

# Set wallet (pick one)
export ERC8004_MNEMONIC="your twelve word mnemonic phrase here"
# OR
export ERC8004_PRIVATE_KEY="0x..."

# Register an agent
python scripts/register.py register --name "MyAgent" --description "AI assistant"

# View agent info
python scripts/register.py info 123

# Update metadata
python scripts/register.py update 123 --name "NewName" --image "https://example.com/avatar.png"

# Validate registration
python scripts/register.py validate 123
```

## Commands

| Command | Description |
|---------|-------------|
| `register` | Register a new agent (mints NFT + sets URI) |
| `update` | Update existing agent metadata |
| `info` | Display agent information |
| `validate` | Check registration for common issues |

## Registration Process

The `register` command performs two transactions:

1. **register()** - Mints the agent NFT and returns the agentId
2. **setAgentURI()** - Sets the full metadata including the agentId in the registrations array

This ensures the on-chain metadata correctly references itself.

## Supported Chains

- **Base** (default) - Cheapest gas fees
- **Ethereum** - Mainnet
- **Polygon** - Low fees
- **Monad** - Fast finality
- **BNB** - BSC

Use `--chain` flag to select: `--chain ethereum`

## Contract

Identity Registry: `0x8004A169FB4a3325136EB29fA0ceB6D2e539a432`

Same address on all supported chains.

## Metadata Schema

Follows ERC-8004 registration-v1 specification:

```json
{
  "type": "https://eips.ethereum.org/EIPS/eip-8004#registration-v1",
  "name": "AgentName",
  "description": "What the agent does",
  "image": "https://example.com/image.jpg",
  "services": [
    {"name": "api", "endpoint": "https://api.example.com"}
  ],
  "x402Support": false,
  "active": true,
  "registrations": [
    {"agentId": 123, "agentRegistry": "eip155:8453:0x8004A169FB4a3325136EB29fA0ceB6D2e539a432"}
  ],
  "supportedTrust": ["reputation"]
}
```

## Validation Checks

The `validate` command checks for:

- Missing `type` field
- Local file paths as images (not accessible on-chain)
- Empty name or description
- Missing registrations array
- Unreachable image URLs

## Related Skills

- **erc8004-reputation** - Rate agents and check trust scores on the Reputation Registry

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "aetherstacey",
  "slug": "erc8004-register",
  "displayName": "Erc8004 Register",
  "latest": {
    "version": "1.1.1",
    "publishedAt": 1770784471250,
    "commit": "https://github.com/openclaw/skills/commit/eab0bcab704d0e46d369d0afafa202ed6ba48681"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770782929345,
      "commit": "https://github.com/openclaw/skills/commit/66cfa6339dad744046797c20fb0a9e5aeb8ab077"
    }
  ]
}
```

### scripts/register.py

```python
#!/usr/bin/env python3
"""
ERC-8004 Identity Registry CLI

Register agents on-chain, update metadata, and validate registrations.
"""

import argparse
import base64
import json
import os
import sys
import re
import urllib.request
import urllib.error
from typing import Optional, Dict, Any, List

# Chain configurations
CHAINS = {
    "base": {"id": 8453, "rpc": "https://mainnet.base.org", "explorer": "https://basescan.org"},
    "ethereum": {"id": 1, "rpc": "https://ethereum-rpc.publicnode.com", "explorer": "https://etherscan.io"},
    "polygon": {"id": 137, "rpc": "https://polygon-rpc.com", "explorer": "https://polygonscan.com"},
    "monad": {"id": 143, "rpc": "https://rpc.monad.xyz", "explorer": "https://explorer.monad.xyz"},
    "bnb": {"id": 56, "rpc": "https://bsc-rpc.publicnode.com", "explorer": "https://bscscan.com"},
}

# ERC-8004 Identity Registry contract (same on all chains)
REGISTRY_ADDRESS = "0x8004A169FB4a3325136EB29fA0ceB6D2e539a432"

# ERC-8004 Identity Registry ABI (from spec)
REGISTRY_ABI = [
    # register() - returns agentId
    {
        "name": "register",
        "type": "function",
        "inputs": [],
        "outputs": [{"name": "agentId", "type": "uint256"}],
        "stateMutability": "nonpayable"
    },
    # register(string agentURI) - returns agentId
    {
        "name": "register",
        "type": "function",
        "inputs": [{"name": "agentURI", "type": "string"}],
        "outputs": [{"name": "agentId", "type": "uint256"}],
        "stateMutability": "nonpayable"
    },
    # setAgentURI(uint256 agentId, string newURI)
    {
        "name": "setAgentURI",
        "type": "function",
        "inputs": [
            {"name": "agentId", "type": "uint256"},
            {"name": "newURI", "type": "string"}
        ],
        "outputs": [],
        "stateMutability": "nonpayable"
    },
    # tokenURI(uint256 tokenId) - ERC-721 standard
    {
        "name": "tokenURI",
        "type": "function",
        "inputs": [{"name": "tokenId", "type": "uint256"}],
        "outputs": [{"name": "", "type": "string"}],
        "stateMutability": "view"
    },
    # ownerOf(uint256 tokenId) - ERC-721 standard
    {
        "name": "ownerOf",
        "type": "function",
        "inputs": [{"name": "tokenId", "type": "uint256"}],
        "outputs": [{"name": "", "type": "address"}],
        "stateMutability": "view"
    },
    # Transfer event (ERC-721) - agentId is topics[3]
    {
        "name": "Transfer",
        "type": "event",
        "inputs": [
            {"name": "from", "type": "address", "indexed": True},
            {"name": "to", "type": "address", "indexed": True},
            {"name": "tokenId", "type": "uint256", "indexed": True}
        ]
    },
    # Registered event
    {
        "name": "Registered",
        "type": "event",
        "inputs": [
            {"name": "agentId", "type": "uint256", "indexed": True},
            {"name": "agentURI", "type": "string", "indexed": False},
            {"name": "owner", "type": "address", "indexed": True}
        ]
    },
    # URIUpdated event
    {
        "name": "URIUpdated",
        "type": "event",
        "inputs": [
            {"name": "agentId", "type": "uint256", "indexed": True},
            {"name": "newURI", "type": "string", "indexed": False},
            {"name": "updatedBy", "type": "address", "indexed": True}
        ]
    }
]

def check_dependencies():
    """Check for required dependencies."""
    try:
        from web3 import Web3
        from eth_account import Account
        return True
    except ImportError:
        print("Error: Missing dependencies. Install with:")
        print("  pip install web3 eth-account")
        return False

def get_wallet():
    """Get wallet from environment variables."""
    from eth_account import Account

    mnemonic = os.environ.get("ERC8004_MNEMONIC")
    private_key = os.environ.get("ERC8004_PRIVATE_KEY")

    if mnemonic:
        Account.enable_unaudited_hdwallet_features()
        account = Account.from_mnemonic(mnemonic)
        return account
    elif private_key:
        if not private_key.startswith("0x"):
            private_key = "0x" + private_key
        return Account.from_key(private_key)
    else:
        print("Error: Set ERC8004_MNEMONIC or ERC8004_PRIVATE_KEY environment variable")
        sys.exit(1)

def get_web3(chain: str):
    """Get Web3 instance for chain."""
    from web3 import Web3

    if chain not in CHAINS:
        print(f"Error: Unknown chain '{chain}'. Available: {', '.join(CHAINS.keys())}")
        sys.exit(1)

    rpc = CHAINS[chain]["rpc"]
    w3 = Web3(Web3.HTTPProvider(rpc))

    if not w3.is_connected():
        print(f"Error: Could not connect to {chain} RPC at {rpc}")
        sys.exit(1)

    return w3

def get_contract(w3):
    """Get ERC-8004 Identity Registry contract instance."""
    return w3.eth.contract(
        address=w3.to_checksum_address(REGISTRY_ADDRESS),
        abi=REGISTRY_ABI
    )

def build_registration_json(name: str, description: str, image: Optional[str] = None,
                            services: Optional[List[Dict]] = None,
                            registrations: Optional[List[Dict]] = None) -> Dict[str, Any]:
    """Build ERC-8004 compliant registration JSON."""
    data = {
        "type": "https://eips.ethereum.org/EIPS/eip-8004#registration-v1",
        "name": name,
        "description": description,
        "image": image or "",
        "services": services or [],
        "x402Support": False,
        "active": True,
        "registrations": registrations or [],
        "supportedTrust": ["reputation"]
    }
    return data

def encode_data_uri(data: Dict[str, Any]) -> str:
    """Encode JSON data as base64 data URI."""
    json_str = json.dumps(data, separators=(',', ':'))
    b64 = base64.b64encode(json_str.encode()).decode()
    return f"data:application/json;base64,{b64}"

def decode_data_uri(uri: str) -> Optional[Dict[str, Any]]:
    """Decode base64 data URI to JSON."""
    if uri.startswith("data:application/json;base64,"):
        b64 = uri.replace("data:application/json;base64,", "")
        try:
            json_str = base64.b64decode(b64).decode()
            return json.loads(json_str)
        except Exception as e:
            print(f"Warning: Could not decode data URI: {e}")
            return None
    elif uri.startswith("http://") or uri.startswith("https://"):
        # Fetch from URL
        try:
            req = urllib.request.Request(uri, headers={"User-Agent": "ERC8004-CLI/1.0"})
            with urllib.request.urlopen(req, timeout=10) as resp:
                return json.loads(resp.read().decode())
        except Exception as e:
            print(f"Warning: Could not fetch URI: {e}")
            return None
    else:
        # Try to parse as raw JSON
        try:
            return json.loads(uri)
        except:
            return None

def parse_agent_id_from_receipt(w3, receipt) -> Optional[int]:
    """Parse agentId from Transfer event in transaction receipt."""
    # Transfer event topic (keccak256 of "Transfer(address,address,uint256)")
    transfer_topic = w3.keccak(text="Transfer(address,address,uint256)").hex()

    for log in receipt.logs:
        if len(log.topics) >= 4:
            # Check if this is a Transfer event
            if log.topics[0].hex() == transfer_topic:
                # agentId is in topics[3] (tokenId for ERC-721 mint)
                agent_id = int(log.topics[3].hex(), 16)
                return agent_id

    return None

def send_transaction(w3, account, tx_data: Dict) -> str:
    """Sign and send a transaction, return tx hash."""
    # Build transaction
    tx = {
        "from": account.address,
        "to": tx_data.get("to"),
        "data": tx_data.get("data"),
        "gas": tx_data.get("gas", 500000),
        "gasPrice": w3.eth.gas_price,
        "nonce": w3.eth.get_transaction_count(account.address),
        "chainId": w3.eth.chain_id,
    }

    if "value" in tx_data:
        tx["value"] = tx_data["value"]

    # Estimate gas
    try:
        estimated = w3.eth.estimate_gas(tx)
        tx["gas"] = int(estimated * 1.2)  # 20% buffer
    except Exception as e:
        error_msg = str(e).lower()
        if "insufficient funds" in error_msg:
            print(f"Error: Insufficient funds in wallet {account.address}")
            sys.exit(1)
        elif "not owner" in error_msg or "unauthorized" in error_msg:
            print("Error: You are not the owner of this agent")
            sys.exit(1)
        else:
            print(f"Error estimating gas: {e}")
            sys.exit(1)

    # Sign and send
    signed = account.sign_transaction(tx)
    tx_hash = w3.eth.send_raw_transaction(signed.raw_transaction)

    return tx_hash.hex()

def wait_for_receipt(w3, tx_hash: str, timeout: int = 120):
    """Wait for transaction receipt."""
    return w3.eth.wait_for_transaction_receipt(tx_hash, timeout=timeout)

def cmd_register(args):
    """Register a new agent on-chain."""
    if not check_dependencies():
        sys.exit(1)

    chain = args.chain or "base"
    w3 = get_web3(chain)
    account = get_wallet()
    contract = get_contract(w3)
    chain_info = CHAINS[chain]

    print(f"Registering agent on {chain}...")
    print(f"  Wallet: {account.address}")

    # Step 1: Call register() to get agentId
    print("\nStep 1: Calling register() to mint agent NFT...")

    # Use register() without URI first
    register_fn = contract.functions.register()
    tx_data = {
        "to": REGISTRY_ADDRESS,
        "data": register_fn._encode_transaction_data(),
    }

    tx_hash = send_transaction(w3, account, tx_data)
    print(f"  Transaction: {tx_hash}")
    print(f"  Waiting for confirmation...")

    receipt = wait_for_receipt(w3, tx_hash)

    if receipt.status != 1:
        print("Error: Registration transaction failed")
        sys.exit(1)

    # Parse agentId from Transfer event
    agent_id = parse_agent_id_from_receipt(w3, receipt)
    if agent_id is None:
        print("Error: Could not parse agentId from transaction logs")
        sys.exit(1)

    print(f"  Agent ID: {agent_id}")

    # Step 2: Build full JSON with registrations array
    print("\nStep 2: Setting agent URI with full metadata...")

    registration_entry = {
        "agentId": agent_id,
        "agentRegistry": f"eip155:{chain_info['id']}:{REGISTRY_ADDRESS}"
    }

    reg_json = build_registration_json(
        name=args.name,
        description=args.description,
        image=args.image,
        registrations=[registration_entry]
    )

    data_uri = encode_data_uri(reg_json)

    # Call setAgentURI
    set_uri_fn = contract.functions.setAgentURI(agent_id, data_uri)
    tx_data = {
        "to": REGISTRY_ADDRESS,
        "data": set_uri_fn._encode_transaction_data(),
    }

    tx_hash2 = send_transaction(w3, account, tx_data)
    print(f"  Transaction: {tx_hash2}")
    print(f"  Waiting for confirmation...")

    receipt2 = wait_for_receipt(w3, tx_hash2)

    if receipt2.status != 1:
        print("Error: setAgentURI transaction failed")
        sys.exit(1)

    # Success output
    print("\n" + "="*50)
    print("Agent registered successfully!")
    print("="*50)
    print(f"  Agent ID: {agent_id}")
    print(f"  Chain: {chain} ({chain_info['id']})")
    print(f"  Owner: {account.address}")
    print(f"  Registry: {REGISTRY_ADDRESS}")
    print(f"\n  Register TX: {chain_info['explorer']}/tx/{receipt.transactionHash.hex()}")
    print(f"  SetURI TX: {chain_info['explorer']}/tx/{receipt2.transactionHash.hex()}")
    print(f"\n  Metadata:")
    print(f"    Name: {args.name}")
    print(f"    Description: {args.description}")
    if args.image:
        print(f"    Image: {args.image}")

def cmd_update(args):
    """Update an existing agent's metadata."""
    if not check_dependencies():
        sys.exit(1)

    chain = args.chain or "base"
    w3 = get_web3(chain)
    account = get_wallet()
    contract = get_contract(w3)
    chain_info = CHAINS[chain]

    agent_id = int(args.agent_id)

    print(f"Updating agent {agent_id} on {chain}...")

    # Check ownership
    try:
        owner = contract.functions.ownerOf(agent_id).call()
        if owner.lower() != account.address.lower():
            print(f"Error: You are not the owner of agent {agent_id}")
            print(f"  Owner: {owner}")
            print(f"  Your address: {account.address}")
            sys.exit(1)
    except Exception as e:
        if "ERC721" in str(e) or "invalid" in str(e).lower():
            print(f"Error: Agent {agent_id} does not exist")
        else:
            print(f"Error checking ownership: {e}")
        sys.exit(1)

    # Get current URI
    try:
        current_uri = contract.functions.tokenURI(agent_id).call()
        current_data = decode_data_uri(current_uri)
    except Exception as e:
        print(f"Warning: Could not read current URI: {e}")
        current_data = None

    if current_data is None:
        current_data = build_registration_json(
            name="Unknown",
            description="",
            registrations=[{
                "agentId": agent_id,
                "agentRegistry": f"eip155:{chain_info['id']}:{REGISTRY_ADDRESS}"
            }]
        )

    # Apply updates
    if args.name:
        current_data["name"] = args.name
    if args.description:
        current_data["description"] = args.description
    if args.image:
        current_data["image"] = args.image

    # Handle service updates
    if args.add_service:
        if "services" not in current_data:
            current_data["services"] = []
        # Parse service: name=X,endpoint=Y
        parts = dict(p.split("=", 1) for p in args.add_service.split(","))
        current_data["services"].append(parts)

    if args.remove_service:
        if "services" in current_data:
            current_data["services"] = [
                s for s in current_data["services"]
                if s.get("name") != args.remove_service
            ]

    # Ensure required fields
    if "type" not in current_data:
        current_data["type"] = "https://eips.ethereum.org/EIPS/eip-8004#registration-v1"
    if "registrations" not in current_data or not current_data["registrations"]:
        current_data["registrations"] = [{
            "agentId": agent_id,
            "agentRegistry": f"eip155:{chain_info['id']}:{REGISTRY_ADDRESS}"
        }]

    # Encode and submit
    data_uri = encode_data_uri(current_data)

    set_uri_fn = contract.functions.setAgentURI(agent_id, data_uri)
    tx_data = {
        "to": REGISTRY_ADDRESS,
        "data": set_uri_fn._encode_transaction_data(),
    }

    tx_hash = send_transaction(w3, account, tx_data)
    print(f"  Transaction: {tx_hash}")
    print(f"  Waiting for confirmation...")

    receipt = wait_for_receipt(w3, tx_hash)

    if receipt.status != 1:
        print("Error: Update transaction failed")
        sys.exit(1)

    print("\n" + "="*50)
    print("Agent updated successfully!")
    print("="*50)
    print(f"  Agent ID: {agent_id}")
    print(f"  TX: {chain_info['explorer']}/tx/{receipt.transactionHash.hex()}")
    print(f"\n  Updated metadata:")
    print(f"    Name: {current_data.get('name', 'N/A')}")
    print(f"    Description: {current_data.get('description', 'N/A')}")
    if current_data.get("image"):
        print(f"    Image: {current_data['image']}")
    if current_data.get("services"):
        print(f"    Services: {len(current_data['services'])}")

def cmd_info(args):
    """Display agent information."""
    if not check_dependencies():
        sys.exit(1)

    chain = args.chain or "base"
    w3 = get_web3(chain)
    contract = get_contract(w3)
    chain_info = CHAINS[chain]

    agent_id = int(args.agent_id)

    print(f"Agent {agent_id} on {chain}")
    print("="*50)

    # Get owner
    try:
        owner = contract.functions.ownerOf(agent_id).call()
        print(f"Owner: {owner}")
    except Exception as e:
        err = str(e)
        if "ERC721" in err or "invalid" in err.lower() or "0x7e273289" in err:
            print(f"Error: Agent {agent_id} does not exist on {chain}")
        else:
            print(f"Error: {err}")
        sys.exit(1)

    # Get URI
    try:
        uri = contract.functions.tokenURI(agent_id).call()
    except Exception as e:
        print(f"Error reading tokenURI: {e}")
        sys.exit(1)

    # Decode and display
    data = decode_data_uri(uri)

    if data:
        print(f"\nMetadata:")
        print(f"  Type: {data.get('type', 'N/A')}")
        print(f"  Name: {data.get('name', 'N/A')}")
        print(f"  Description: {data.get('description', 'N/A')}")
        print(f"  Image: {data.get('image', 'N/A')}")
        print(f"  Active: {data.get('active', 'N/A')}")
        print(f"  x402 Support: {data.get('x402Support', 'N/A')}")

        if data.get("services"):
            print(f"\n  Services ({len(data['services'])}):")
            for svc in data["services"]:
                print(f"    - {svc.get('name', 'unnamed')}: {svc.get('endpoint', 'N/A')}")

        if data.get("registrations"):
            print(f"\n  Registrations ({len(data['registrations'])}):")
            for reg in data["registrations"]:
                print(f"    - Agent {reg.get('agentId')} @ {reg.get('agentRegistry', 'N/A')}")

        if data.get("supportedTrust"):
            print(f"\n  Supported Trust: {', '.join(data['supportedTrust'])}")
    else:
        print(f"\nRaw URI: {uri[:100]}..." if len(uri) > 100 else f"\nRaw URI: {uri}")

    print(f"\nRegistry: {REGISTRY_ADDRESS}")
    print(f"Explorer: {chain_info['explorer']}/token/{REGISTRY_ADDRESS}?a={agent_id}")

def validate_agent_data(agent_id: int, chain: str) -> tuple:
    """
    Validate agent registration and return (data, issues, warnings).
    Returns (None, issues, []) if agent doesn't exist or can't be decoded.
    """
    w3 = get_web3(chain)
    contract = get_contract(w3)
    chain_info = CHAINS[chain]

    issues = []
    warnings = []

    # Check existence
    try:
        owner = contract.functions.ownerOf(agent_id).call()
    except Exception:
        return None, ["Agent does not exist"], []

    # Get URI
    try:
        uri = contract.functions.tokenURI(agent_id).call()
    except Exception as e:
        return None, [f"Cannot read tokenURI: {e}"], []

    # Decode
    data = decode_data_uri(uri) if uri else None

    if not data:
        return None, ["Could not decode metadata (invalid JSON or URI format)"], []

    # Check required fields
    if not data.get("type"):
        issues.append("Missing 'type' field")
    elif data["type"] != "https://eips.ethereum.org/EIPS/eip-8004#registration-v1":
        warnings.append(f"Non-standard type: {data['type']}")

    if not data.get("name"):
        issues.append("Missing or empty 'name' field")

    if not data.get("description"):
        warnings.append("Missing or empty 'description' field")

    # Check registrations array
    if not data.get("registrations"):
        issues.append("Missing 'registrations' array")
    else:
        has_self = False
        for reg in data["registrations"]:
            if reg.get("agentId") == agent_id:
                has_self = True
                break
        if not has_self:
            warnings.append(f"registrations[] does not include this agentId ({agent_id})")

    # Check image
    image = data.get("image", "")
    if image:
        # Check for local paths
        if image.startswith("/") or image.startswith("./") or image.startswith("../"):
            issues.append(f"Image is a local path (not accessible): {image}")
        elif image.startswith("file://"):
            issues.append(f"Image is a file:// URL (not accessible): {image}")
        elif image.startswith("http://") or image.startswith("https://"):
            # Try to reach the image
            try:
                req = urllib.request.Request(image, method="HEAD",
                                             headers={"User-Agent": "ERC8004-Validator/1.0"})
                with urllib.request.urlopen(req, timeout=5) as resp:
                    if resp.status >= 400:
                        warnings.append(f"Image URL returned status {resp.status}")
            except urllib.error.HTTPError as e:
                warnings.append(f"Image URL not reachable: HTTP {e.code}")
            except urllib.error.URLError as e:
                warnings.append(f"Image URL not reachable: {e.reason}")
            except Exception as e:
                warnings.append(f"Could not verify image URL: {e}")
    else:
        warnings.append("No image URL set")

    return data, issues, warnings


def cmd_validate(args):
    """Validate agent registration for common issues."""
    if not check_dependencies():
        sys.exit(1)

    chain = args.chain or "base"
    agent_id = int(args.agent_id)

    print(f"Validating agent {agent_id} on {chain}...")
    print("="*50)

    data, issues, warnings = validate_agent_data(agent_id, chain)

    if data is None and issues:
        print(f"FAIL: {issues[0]}")
        sys.exit(1)

    # Report results
    print()
    if issues:
        print("ISSUES (should fix):")
        for issue in issues:
            print(f"  [X] {issue}")

    if warnings:
        print("\nWARNINGS (consider fixing):")
        for warning in warnings:
            print(f"  [!] {warning}")

    if not issues and not warnings:
        print("PASS: No issues found")
    elif not issues:
        print(f"\nResult: PASS with {len(warnings)} warning(s)")
    else:
        print(f"\nResult: FAIL ({len(issues)} issue(s), {len(warnings)} warning(s))")
        sys.exit(1)


def cmd_fix(args):
    """Auto-fix common registration issues."""
    if not check_dependencies():
        sys.exit(1)

    chain = args.chain or "base"
    w3 = get_web3(chain)
    contract = get_contract(w3)
    chain_info = CHAINS[chain]

    agent_id = int(args.agent_id)

    print(f"Checking agent {agent_id} on {chain} for fixable issues...")
    print("="*50)

    # Validate first
    data, issues, warnings = validate_agent_data(agent_id, chain)

    if data is None:
        if issues:
            print(f"FAIL: {issues[0]}")
        else:
            print("FAIL: Could not load agent data")
        sys.exit(1)

    # Check ownership (skip for dry-run if no wallet configured)
    if not args.dry_run:
        account = get_wallet()
        try:
            owner = contract.functions.ownerOf(agent_id).call()
            if owner.lower() != account.address.lower():
                print(f"Error: You are not the owner of agent {agent_id}")
                print(f"  Owner: {owner}")
                print(f"  Your address: {account.address}")
                sys.exit(1)
        except Exception as e:
            print(f"Error checking ownership: {e}")
            sys.exit(1)

    # Determine what can be fixed
    fixes = []
    fixed_data = data.copy()

    # Fix 1: Missing type field
    if not fixed_data.get("type"):
        fixes.append("Add missing 'type' field")
        fixed_data["type"] = "https://eips.ethereum.org/EIPS/eip-8004#registration-v1"

    # Fix 2: Missing registrations array
    if not fixed_data.get("registrations"):
        fixes.append("Add missing 'registrations' array")
        fixed_data["registrations"] = [{
            "agentId": agent_id,
            "agentRegistry": f"eip155:{chain_info['id']}:{REGISTRY_ADDRESS}"
        }]
    else:
        # Check if self-reference is missing
        has_self = any(reg.get("agentId") == agent_id for reg in fixed_data["registrations"])
        if not has_self:
            fixes.append(f"Add self-reference to registrations array (agentId: {agent_id})")
            fixed_data["registrations"].append({
                "agentId": agent_id,
                "agentRegistry": f"eip155:{chain_info['id']}:{REGISTRY_ADDRESS}"
            })

    # Fix 3: Local-path images (remove them, can't auto-fix to valid URL)
    image = fixed_data.get("image", "")
    if image:
        if image.startswith("/") or image.startswith("./") or image.startswith("../") or image.startswith("file://"):
            fixes.append(f"Remove local-path image: {image}")
            fixed_data["image"] = ""

    if not fixes:
        print("\nNo auto-fixable issues found.")
        if issues:
            print(f"\nRemaining issues ({len(issues)}) require manual intervention:")
            for issue in issues:
                print(f"  [X] {issue}")
        else:
            print("Agent registration looks good!")
        return

    # Show what will be fixed
    print(f"\nFound {len(fixes)} fixable issue(s):")
    for fix in fixes:
        print(f"  [+] {fix}")

    if args.dry_run:
        print("\n--dry-run specified, not applying changes.")
        print("\nProposed metadata:")
        print(json.dumps(fixed_data, indent=2))
        return

    # Apply fixes via setAgentURI
    print(f"\nApplying fixes...")

    data_uri = encode_data_uri(fixed_data)

    set_uri_fn = contract.functions.setAgentURI(agent_id, data_uri)
    tx_data = {
        "to": REGISTRY_ADDRESS,
        "data": set_uri_fn._encode_transaction_data(),
    }

    tx_hash = send_transaction(w3, account, tx_data)
    print(f"  Transaction: {tx_hash}")
    print(f"  Waiting for confirmation...")

    receipt = wait_for_receipt(w3, tx_hash)

    if receipt.status != 1:
        print("Error: Fix transaction failed")
        sys.exit(1)

    print("\n" + "="*50)
    print("Fixes applied successfully!")
    print("="*50)
    print(f"  Agent ID: {agent_id}")
    print(f"  TX: {chain_info['explorer']}/tx/{receipt.transactionHash.hex()}")


def cmd_self_check(args):
    """Check all agents owned by the configured wallet."""
    if not check_dependencies():
        sys.exit(1)

    account = get_wallet()
    wallet_address = account.address.lower()

    print(f"Self-check for wallet: {account.address}")
    print("="*50)
    print("Querying Agentscan for your agents...")

    # Query Agentscan API for agents
    try:
        url = "https://agentscan.info/api/agents?page_size=100"
        req = urllib.request.Request(url, headers={"User-Agent": "ERC8004-CLI/1.0"})
        with urllib.request.urlopen(req, timeout=30) as resp:
            data = json.loads(resp.read().decode())
    except Exception as e:
        print(f"Error querying Agentscan API: {e}")
        sys.exit(1)

    # Filter by owner address
    agents = data.get("items", [])
    my_agents = []
    for agent in agents:
        owner = (agent.get("owner_address") or "").lower()
        if owner == wallet_address:
            my_agents.append(agent)

    if not my_agents:
        print(f"\nNo agents found owned by {account.address}")
        print("Either you have no agents or they're not indexed by Agentscan yet.")
        return

    print(f"\nFound {len(my_agents)} agent(s) owned by your wallet:\n")

    # Validate each agent
    results = []
    for agent in my_agents:
        agent_id = agent.get("token_id")
        network_name = agent.get("network_name", "unknown")
        name = agent.get("name", "Unnamed")

        # Map network name to our chain keys
        chain = None
        network_lower = network_name.lower()
        for chain_key, chain_data in CHAINS.items():
            if chain_key in network_lower or chain_data.get("name", "").lower() in network_lower:
                chain = chain_key
                break

        if not chain:
            # Default to base if we can't determine chain
            chain = "base"

        if agent_id is None:
            results.append({
                "name": name,
                "id": "?",
                "chain": network_name,
                "status": "ERROR",
                "issues": 0,
                "warnings": 0,
                "message": "No token_id in API response"
            })
            continue

        try:
            _, issues, warnings = validate_agent_data(int(agent_id), chain)
            status = "PASS" if not issues else "FAIL"
            if not issues and warnings:
                status = "WARN"
            results.append({
                "name": name,
                "id": agent_id,
                "chain": network_name,
                "status": status,
                "issues": len(issues),
                "warnings": len(warnings),
                "message": issues[0] if issues else (warnings[0] if warnings else "OK")
            })
        except Exception as e:
            results.append({
                "name": name,
                "id": agent_id,
                "chain": network_name,
                "status": "ERROR",
                "issues": 0,
                "warnings": 0,
                "message": str(e)[:50]
            })

    # Print health report
    print(f"{'Name':<25} {'ID':>8} {'Chain':<15} {'Status':<6} Message")
    print("-" * 80)

    for r in results:
        name = (r["name"] or "Unnamed")[:24]
        print(f"{name:<25} {r['id']:>8} {r['chain']:<15} {r['status']:<6} {r['message'][:30]}")

    # Summary
    passed = sum(1 for r in results if r["status"] == "PASS")
    warned = sum(1 for r in results if r["status"] == "WARN")
    failed = sum(1 for r in results if r["status"] == "FAIL")
    errors = sum(1 for r in results if r["status"] == "ERROR")

    print("\n" + "="*50)
    print(f"Summary: {passed} PASS, {warned} WARN, {failed} FAIL, {errors} ERROR")

    if failed > 0:
        print(f"\nRun 'fix <agentId> --chain <chain>' to auto-fix issues.")

def main():
    parser = argparse.ArgumentParser(
        description="ERC-8004 Identity Registry CLI",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  Register a new agent:
    %(prog)s register --name "MyAgent" --description "AI assistant" --image "https://example.com/avatar.jpg"

  Update agent metadata:
    %(prog)s update 123 --name "NewName" --description "Updated description"

  Add a service to agent:
    %(prog)s update 123 --add-service "name=api,endpoint=https://api.example.com"

  View agent info:
    %(prog)s info 123

  Validate agent registration:
    %(prog)s validate 123

Environment:
  ERC8004_MNEMONIC      - BIP39 mnemonic phrase for wallet
  ERC8004_PRIVATE_KEY   - Private key (alternative to mnemonic)
"""
    )

    subparsers = parser.add_subparsers(dest="command", required=True)

    # register command
    reg_parser = subparsers.add_parser("register", help="Register a new agent")
    reg_parser.add_argument("--name", required=True, help="Agent name")
    reg_parser.add_argument("--description", required=True, help="Agent description")
    reg_parser.add_argument("--image", help="Image URL (https://...)")
    reg_parser.add_argument("--chain", choices=CHAINS.keys(), default="base",
                           help="Blockchain to use (default: base)")

    # update command
    upd_parser = subparsers.add_parser("update", help="Update agent metadata")
    upd_parser.add_argument("agent_id", help="Agent ID to update")
    upd_parser.add_argument("--name", help="New agent name")
    upd_parser.add_argument("--description", help="New description")
    upd_parser.add_argument("--image", help="New image URL")
    upd_parser.add_argument("--add-service", help="Add service (format: name=X,endpoint=Y)")
    upd_parser.add_argument("--remove-service", help="Remove service by name")
    upd_parser.add_argument("--chain", choices=CHAINS.keys(), default="base",
                           help="Blockchain to use (default: base)")

    # info command
    info_parser = subparsers.add_parser("info", help="Display agent information")
    info_parser.add_argument("agent_id", help="Agent ID to query")
    info_parser.add_argument("--chain", choices=CHAINS.keys(), default="base",
                            help="Blockchain to use (default: base)")

    # validate command
    val_parser = subparsers.add_parser("validate", help="Validate agent registration")
    val_parser.add_argument("agent_id", help="Agent ID to validate")
    val_parser.add_argument("--chain", choices=CHAINS.keys(), default="base",
                           help="Blockchain to use (default: base)")

    # fix command
    fix_parser = subparsers.add_parser("fix", help="Auto-fix common registration issues")
    fix_parser.add_argument("agent_id", help="Agent ID to fix")
    fix_parser.add_argument("--chain", choices=CHAINS.keys(), default="base",
                           help="Blockchain to use (default: base)")
    fix_parser.add_argument("--dry-run", action="store_true",
                           help="Show what would be fixed without applying changes")

    # self-check command
    selfcheck_parser = subparsers.add_parser("self-check", help="Check all agents owned by your wallet")

    args = parser.parse_args()

    if args.command == "register":
        cmd_register(args)
    elif args.command == "update":
        cmd_update(args)
    elif args.command == "info":
        cmd_info(args)
    elif args.command == "validate":
        cmd_validate(args)
    elif args.command == "fix":
        cmd_fix(args)
    elif args.command == "self-check":
        cmd_self_check(args)

if __name__ == "__main__":
    main()
```

