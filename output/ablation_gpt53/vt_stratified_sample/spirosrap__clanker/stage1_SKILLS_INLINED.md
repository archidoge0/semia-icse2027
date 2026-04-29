---
name: clanker
description: Deploy ERC20 tokens on Base using Clanker SDK. Create tokens with built-in Uniswap V4 liquidity pools. Supports Base mainnet and Sepolia testnet. Requires PRIVATE_KEY in config.
metadata: {"clawdbot":{"emoji":"🪙","homepage":"https://clanker.world","requires":{"bins":["curl","jq","python3"]}}}
---

# Clanker Skill

Deploy ERC20 tokens on Base using the Clanker protocol with built-in Uniswap V4 liquidity pools.

## Setup

### 1. Configuration

Create a config file at `~/.clawdbot/skills/clanker/config.json`:

```json
{
  "mainnet": {
    "rpc_url": "https://1rpc.io/base",
    "private_key": "YOUR_PRIVATE_KEY"
  },
  "testnet": {
    "rpc_url": "https://sepolia.base.org",
    "private_key": "YOUR_TESTNET_PRIVATE_KEY"
  }
}
```

**Security:** Never commit your private key to version control. Use environment variables or a separate config file outside the repo.

### 2. Get Testnet ETH

For Base Sepolia testing, get free ETH from:
- https://cloud.base.org/faucet
- https://sepoliafaucet.com

**Note:** Faucet access may require:
- MetaMask or similar wallet installed
- Social login (GitHub, Twitter, etc.)
- Limited to 1-2 requests per day

### 3. Install Dependencies (for deployment)

For token deployment, install web3 Python package:

```bash
pip install web3
```

For read-only operations, only `curl`, `jq`, and `python3` are required.

## Usage

### Deploy a Token (Mainnet)

```bash
clanker.sh deploy "My Token" MYT 0.1
```

Deploys an ERC20 token with 0.1 ETH initial liquidity on Uniswap V4.

### Check Deployment Status

```bash
clanker.sh status <txhash>
```

Check if a deployment transaction was successful.

### Get Token Info

```bash
clanker.sh info <token-address>
```

Returns token name, symbol, total supply, and other details.

### Find Tokens by Deployer

```bash
clanker.sh get-token <deployer-address>
```

Find all tokens deployed by a specific address.

### Deploy to Testnet (Sepolia)

```bash
clanker.sh testnet-deploy "Test Token" TST
```

Deploy to Base Sepolia testnet for testing.

### Using Testnet Network

All commands support `--network testnet` flag:

```bash
# Check testnet status
clanker.sh status 0x1234... --network testnet

# Get testnet token info
clanker.sh info 0xabcd... --network testnet

# Find testnet tokens by deployer
clanker.sh get-token 0xdef0... --network testnet
```

## Commands Reference

| Command | Description | Parameters |
|---------|-------------|------------|
| `deploy` | Deploy token on mainnet | `<name> <symbol> <initial-lp-eth>` |
| `testnet-deploy` | Deploy to Sepolia testnet | `<name> <symbol>` |
| `status` | Check deployment status | `<txhash>` |
| `info` | Get token information | `<token-address>` |
| `get-token` | Find tokens by deployer | `<deployer-address>` |

## Examples

```bash
# Deploy a meme coin
./clanker.sh deploy "Base Dog" BDOG 0.05

# Check if deployment succeeded
./clanker.sh status 0x1234...5678

# Get info about a known token
./clanker.sh info 0xabcd...1234

# Find who deployed a token
./clanker.sh get-token 0xdef0...9876

# Test on Sepolia
./clanker.sh testnet-deploy "Test Meme" TMEME
./clanker.sh status 0xtxhash... --network testnet
```

---

## Testing Guide

### Step 1: Set Up Testnet Config

```bash
# Create config with testnet private key
cat > ~/.clawdbot/skills/clanker/config.json << 'EOF'
{
  "testnet": {
    "rpc_url": "https://sepolia.base.org",
    "private_key": "YOUR_TESTNET_PRIVATE_KEY"
  }
}
EOF
```

### Step 2: Get Testnet ETH

1. Visit https://cloud.base.org/faucet
2. Connect your wallet (MetaMask)
3. Request test ETH (0.001-0.01 ETH should be enough)

**Alternative faucets:**
- https://sepoliafaucet.com
- https://faucet.paradigm.xyz

### Step 3: Deploy a Test Token

```bash
# Deploy on testnet with 0.001 ETH initial liquidity
./clanker.sh testnet-deploy "Test Token" TST
```

Or with initial liquidity:

```bash
./clanker.sh deploy "Test Token" TST 0.001 --network testnet
```

### Step 4: Verify Deployment

1. **Check transaction status:**
   ```bash
   ./clanker.sh status <txhash> --network testnet
   ```

2. **Get token info:**
   ```bash
   ./clanker.sh info <token-address> --network testnet
   ```

3. **View on explorer:**
   - Open https://sepolia.basescan.org/tx/\<txhash\>
   - View token contract at https://sepolia.basescan.org/token/\<token-address\>

### Troubleshooting

**Transaction failed?**
- Check if you have enough ETH for gas
- Verify the Clanker factory contract is available on Sepolia
- Check network connectivity

**Cannot get testnet ETH?**
- Try alternative faucets
- Wait 24 hours between requests
- Check if wallet is connected correctly

**Private key errors?**
- Ensure key doesn't have "0x" prefix (or remove it if present)
- Check config file syntax is valid JSON

---

## Test Results

### Read-Only Operations ✅

| Command | Network | Result |
|---------|---------|--------|
| `info` (WETH) | mainnet | ✅ Works - Shows correct name, symbol, supply |
| `get-token` | mainnet | ✅ Works - Returns deployer stats |
| `status` | mainnet | ✅ Works - Handles pending/not found tx |

### Deployment ⚠️

| Feature | Status | Notes |
|---------|--------|-------|
| Python deployment helper | ⚠️ Placeholder | Requires Clanker factory address |
| Web-based deployment | ✅ Recommended | Use https://clanker.world |
| Direct contract call | 🔲 Not implemented | Would need factory ABI |

**Note:** Full deployment requires the actual Clanker factory contract address on Base Sepolia. The protocol is relatively new, and contract addresses may change. For production deployment, check the official documentation.

---

## Security Best Practices

1. **Never commit private keys** to version control
2. **Use separate keys** for testnet and mainnet
3. **Test on Sepolia first** before mainnet deployment
4. **Verify contract addresses** on official Clanker documentation
5. **Start with small ETH amounts** for initial liquidity
6. **Monitor deployed tokens** for unusual activity

## Resources

- **Official Website:** https://clanker.world
- **Documentation:** https://docs.clanker.world
- **GitHub:** https://github.com/clanker-world
- **Base Mainnet Explorer:** https://basescan.org
- **Base Sepolia Explorer:** https://sepolia.basescan.org

## Notes

- All deployments create tokens with built-in Uniswap V4 LP
- Initial LP ETH is required for liquidity bootstrapping
- Testnet deployments are free (no real funds, requires testnet ETH)
- Deployment may fail if Clanker contract is not available
- Check network connectivity if operations timeout

## [Additional Markdown]

### references/clanker-sdk.md

# Clanker SDK Reference

This document provides reference information for interacting with the Clanker protocol.

## Protocol Overview

Clanker is an ERC20 token deployment protocol on Base that creates tokens with integrated Uniswap V4 liquidity pools.

## Contract Addresses (Base Mainnet)

| Contract | Address | Description |
|----------|---------|-------------|
| ClankerFactory | `0x...` | Main factory for token deployment |
| ClankerToken | `0x...` | Token implementation |

**Note:** Contract addresses should be fetched dynamically from the network or Clanker documentation.

## Token Creation Flow

1. User calls `ClankerFactory.deployToken(name, symbol, initialLpEth)`
2. Factory creates new ERC20 token
3. Factory deploys Uniswap V4 pool with initial liquidity
4. User receives LP tokens and initial token supply

## ERC20 Token Interface

```solidity
interface IClankerToken {
    function name() external view returns (string memory);
    function symbol() external view returns (string memory);
    function decimals() external view returns (uint8);
    function totalSupply() external view returns (uint256);
    function balanceOf(address account) external view returns (uint256);
    function transfer(address to, uint256 amount) external returns (bool);
    function allowance(address owner, address spender) external view returns (uint256);
    function approve(address spender, uint256 amount) external returns (bool);
    function transferFrom(address from, address to, uint256 amount) external returns (bool);
}
```

## RPC Endpoints

### Mainnet
- `https://1rpc.io/base`
- `https://base-mainnet.public.blastapi.io`

### Testnet (Base Sepolia)
- `https://base-sepolia.public.blastapi.io`

## Block Explorers

- Base Mainnet: https://basescan.org
- Base Sepolia: https://sepolia.basescan.org

## Gas Estimation

Token deployments typically require:
- Base Mainnet: ~0.01 - 0.05 ETH gas (varies with network usage)
- Base Sepolia: Free (testnet)

## Common Operations via curl

### Get Token Info (ERC20 ABI)

```bash
curl -X POST https://1rpc.io/base \
  -H "Content-Type: application/json" \
  -d '{
    "jsonrpc": "2.0",
    "method": "eth_call",
    "params": [
      {
        "to": "TOKEN_ADDRESS",
        "data": "0x06fdde03"  // name() selector
      },
      "latest"
    ],
    "id": 1
  }'
```

### Get Token Symbol

```bash
# data: 0x95d89b41 (symbol() selector)
```

### Get Total Supply

```bash
# data: 0x18160ddd (totalSupply() selector)
```

## Error Codes

| Code | Meaning |
|------|---------|
| `-32000` | Execution reverted (check reason) |
| `-32005` | Rate limit exceeded |
| `-32602` | Invalid params |

## Deployment Cost Breakdown

1. Token contract deployment: ~100k gas
2. Uniswap V4 pool deployment: ~300k gas
3. Initial liquidity provision: Variable (ETH + tokens)
4. Total: ~400k-500k gas + initial LP ETH

## Security Considerations

- Never expose private keys in code or logs
- Use hardware wallets for mainnet deployments
- Verify contract addresses before interacting
- Test on Sepolia before mainnet deployment


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "spirosrap",
  "slug": "clanker",
  "displayName": "Clanker",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770046858601,
    "commit": "https://github.com/clawdbot/skills/commit/80c3f81e6e1c96781801d728be786aaf6b6e1be0"
  },
  "history": []
}
```

### config.json

```json
{
  "mainnet": {
    "rpc_url": "https://1rpc.io/base",
    "private_key": "REPLACE_WITH_YOUR_MAINNET_PRIVATE_KEY"
  },
  "testnet": {
    "rpc_url": "https://base-sepolia.public.blastapi.io",
    "private_key": "REPLACE_WITH_YOUR_TESTNET_PRIVATE_KEY"
  }
}
```

### scripts/clanker.sh

```shell
#!/bin/bash
#
# Clanker Skill - ERC20 Token Deployment on Base
# https://clanker.world
#

set -e

# Configuration paths
CONFIG_DIR="$HOME/.clawdbot/skills/clanker"
CONFIG_FILE="$CONFIG_DIR/config.json"

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Print functions
print_info() { echo -e "${BLUE}[INFO]${NC} $1"; }
print_success() { echo -e "${GREEN}[SUCCESS]${NC} $1"; }
print_warning() { echo -e "${YELLOW}[WARNING]${NC} $1"; }
print_error() { echo -e "${RED}[ERROR]${NC} $1"; }

# Script directory
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Load configuration
load_config() {
    if [[ ! -f "$CONFIG_FILE" ]]; then
        print_error "Config file not found: $CONFIG_FILE"
        echo "Please create it with the following structure:"
        cat << 'EOF'
{
  "mainnet": {
    "rpc_url": "https://1rpc.io/base",
    "private_key": "YOUR_PRIVATE_KEY"
  },
  "testnet": {
    "rpc_url": "https://base-sepolia.public.blastapi.io",
    "private_key": "YOUR_TESTNET_PRIVATE_KEY"
  }
}
EOF
        exit 1
    fi
    
    # Use python3 for reliable JSON parsing
    CONFIG_JSON=$(python3 -c "
import json
with open('$CONFIG_FILE', 'r') as f:
    data = json.load(f)
    import sys
    sys.stdout.write(json.dumps(data))
" 2>/dev/null) || {
        print_error "Failed to parse config file"
        exit 1
    }
}

# Get network config
get_network_config() {
    local network="$1"
    python3 -c "
import json
import sys
config = json.loads('''$CONFIG_JSON''')
if '$network' not in config:
    print('Network not configured', file=sys.stderr)
    sys.exit(1)
print(json.dumps(config['$network']))
" 2>/dev/null
}

# Get RPC URL
get_rpc_url() {
    local network="$1"
    local config=$(get_network_config "$network")
    echo "$config" | python3 -c "import json,sys; print(json.load(sys.stdin)['rpc_url'])"
}

# Get private key
get_private_key() {
    local network="$1"
    local config=$(get_network_config "$network")
    echo "$config" | python3 -c "import json,sys; print(json.load(sys.stdin)['private_key'])" | python3 -c "
import sys
key = sys.stdin.read().strip()
if not key or key == 'YOUR_PRIVATE_KEY':
    print('', end='')
    sys.exit(1)
print(key)
" 2>/dev/null || {
        print_error "Private key not configured for $network"
        echo "Please set your private key in $CONFIG_FILE"
        exit 1
    }
}

# Make JSON RPC call and extract result
rpc_call() {
    local method="$1"
    local params="$2"
    local rpc_url="$3"
    
    curl -s -X POST "$rpc_url" \
        -H "Content-Type: application/json" \
        -d "{\"jsonrpc\":\"2.0\",\"id\":1,\"method\":\"$method\",\"params\":$params}" \
        | python3 -c "import sys,json; print(json.load(sys.stdin).get('result','0x'))"
}

# Check if transaction succeeded
check_tx_status() {
    local txhash="$1"
    local network="$2"
    local rpc_url=$(get_rpc_url "$network")
    
    local receipt=$(curl -s -X POST "$rpc_url" \
        -H "Content-Type: application/json" \
        -d "{\"jsonrpc\":\"2.0\",\"id\":1,\"method\":\"eth_getTransactionReceipt\",\"params\":[\"$txhash\"]}")
    
    if [[ "$receipt" == *"null"* ]]; then
        print_warning "Transaction not yet confirmed or not found"
        echo ""
        echo "Explorer: https://sepolia.basescan.org/tx/$txhash"
        exit 0
    fi
    
    local status=$(echo "$receipt" | python3 -c "import json,sys; print(json.load(sys.stdin).get('status','0x1'))")
    
    if [[ "$status" == "0x1" ]]; then
        print_success "Transaction confirmed successfully!"
        echo ""
        echo "Transaction Hash: $txhash"
        echo ""
        
        # Try to extract token address from logs
        local token_addr=$(echo "$receipt" | python3 -c "
import json,sys
data = json.load(sys.stdin)
logs = data.get('logs', [])
for log in logs:
    if log.get('topics', []) and len(log['topics']) >= 4:
        # Try to extract address from topics or data
        addr = log.get('data', '')[-40:]
        if addr:
            print(f'0x{addr}')
            break
" 2>/dev/null)
        
        if [[ -n "$token_addr" ]]; then
            echo "Token Address: $token_addr"
            echo ""
            echo "Run 'clanker.sh info $token_addr --network $network' for token details"
        fi
        
        echo "Explorer: https://sepolia.basescan.org/tx/$txhash"
    else
        print_error "Transaction failed"
        echo ""
        echo "Transaction Hash: $txhash"
        echo ""
        echo "Receipt:"
        echo "$receipt" | python3 -m json.tool 2>/dev/null || echo "$receipt"
        echo ""
        echo "Explorer: https://sepolia.basescan.org/tx/$txhash"
        exit 1
    fi
}

# Decode ABI string (offset + length + data)
decode_abi_string() {
    python3 -c "
import sys
hex_data = sys.stdin.read().strip()
if not hex_data or hex_data == '0x':
    print('')
    sys.exit(0)
try:
    if hex_data.startswith('0x'):
        hex_data = hex_data[2:]
    length = int(hex_data[64:128], 16)
    str_hex = hex_data[128:128 + length * 2]
    bytes_data = bytes.fromhex(str_hex)
    print(bytes_data.decode('utf-8'))
except Exception as e:
    print('(decode error)')
" 2>/dev/null || echo "(error)"
}

# Get token info
get_token_info() {
    local token_addr="$1"
    local network="$2"
    local rpc_url=$(get_rpc_url "$network")
    
    # Validate address
    if ! echo "$token_addr" | grep -qE '^0x[a-fA-F0-9]{40}$'; then
        print_error "Invalid token address: $token_addr"
        exit 1
    fi
    
    print_info "Fetching token info from $network..."
    
    # Get name
    local name=$(rpc_call "eth_call" "[{\"to\":\"$token_addr\",\"data\":\"0x06fdde03\"},\"latest\"]" "$rpc_url")
    name=$(echo "$name" | decode_abi_string)
    
    # Get symbol
    local symbol=$(rpc_call "eth_call" "[{\"to\":\"$token_addr\",\"data\":\"0x95d89b41\"},\"latest\"]" "$rpc_url")
    symbol=$(echo "$symbol" | decode_abi_string)
    
    # Get decimals
    local decimals=$(rpc_call "eth_call" "[{\"to\":\"$token_addr\",\"data\":\"0x313ce567\"},\"latest\"]" "$rpc_url")
    decimals=$(echo "$decimals" | python3 -c "import sys; d=sys.stdin.read().strip(); print(int(d, 16) if d and d!='0x' else 18)" 2>/dev/null || echo "18")
    
    # Get total supply
    local supply=$(rpc_call "eth_call" "[{\"to\":\"$token_addr\",\"data\":\"0x18160ddd\"},\"latest\"]" "$rpc_url")
    local supply_eth="0"
    if [[ "$supply" != "0x" && -n "$supply" ]]; then
        supply_eth=$(echo "$supply" | python3 -c "import sys; d=sys.stdin.read().strip(); print(int(d, 16) / 1e18)" 2>/dev/null || echo "0")
    fi
    
    local explorer_url="https://basescan.org"
    if [[ "$network" == "testnet" ]]; then
        explorer_url="https://sepolia.basescan.org"
    fi
    
    echo ""
    echo "========================================"
    echo "           TOKEN INFORMATION"
    echo "========================================"
    echo ""
    echo "  Name:        $name"
    echo "  Symbol:      $symbol"
    echo "  Decimals:    $decimals"
    echo "  Total Supply: $supply_eth ETH"
    echo "  Address:     $token_addr"
    echo ""
    echo "  Explorer:    ${explorer_url}/token/$token_addr"
    echo "========================================"
}

# Get tokens deployed by address
get_tokens_by_deployer() {
    local deployer_addr="$1"
    local network="$2"
    local rpc_url=$(get_rpc_url "$network")
    
    # Validate address
    if ! echo "$deployer_addr" | grep -qE '^0x[a-fA-F0-9]{40}$'; then
        print_error "Invalid deployer address: $deployer_addr"
        exit 1
    fi
    
    print_info "Searching for tokens deployed by $deployer_addr..."
    print_warning "Note: Full indexing requires Basescan API access"
    echo ""
    
    # Get transaction count as a simple check
    local tx_count=$(rpc_call "eth_getTransactionCount" "[\"$deployer_addr\",\"latest\"]" "$rpc_url")
    
    local explorer_url="https://basescan.org"
    if [[ "$network" == "testnet" ]]; then
        explorer_url="https://sepolia.basescan.org"
    fi
    
    echo "Deployer Stats:"
    echo "  Address: $deployer_addr"
    echo "  Transactions: $tx_count"
    echo ""
    echo "To find all deployed tokens, you would typically:"
    echo "  1. Use Basescan API: ${explorer_url}/api?module=account&action=txlist&address=$deployer_addr"
    echo "  2. Filter transactions to Clanker Factory contract"
    echo "  3. Parse token addresses from transaction logs"
    echo ""
    echo "Alternative: Check https://clanker.world for deployed tokens list"
}

# Deploy token using Python helper
deploy_token() {
    local name="$1"
    local symbol="$2"
    local lp_eth="$3"
    local network="$4"
    
    print_info "Preparing deployment..."
    print_info "Token: $name ($symbol)"
    print_info "Initial ETH (dev buy): $lp_eth ETH"
    local net_label="$network"
    case "$network" in
        testnet) net_label="Base Sepolia (testnet)" ;;
        mainnet) net_label="Base (mainnet)" ;;
    esac
    print_info "Network: $net_label"
    echo ""
    
    # Check for web3
    if ! python3 -c "import web3" 2>/dev/null; then
        print_warning "Python web3 package not installed"
        echo ""
        echo "To enable deployment, install web3:"
        echo "  pip install web3"
        echo ""
        print_info "Alternative: Use https://clanker.world to deploy tokens"
        echo ""
        echo "For manual deployment on testnet:"
        echo "  1. Go to https://clanker.world"
        echo "  2. Connect your wallet (MetaMask)"
        echo "  3. Switch to Base Sepolia"
        echo "  4. Enter token name and symbol"
        echo "  5. Deploy with small ETH amount"
        echo ""
        return 0
    fi
    
    local private_key=$(get_private_key "$network")
    if [[ -z "$private_key" ]]; then
        print_error "Cannot deploy: private key not configured"
        exit 1
    fi

    local rpc_url=$(get_rpc_url "$network")
    
    # Use Python deployment helper
    python3 "$SCRIPT_DIR/deploy.py" "$network" "$name" "$symbol" "$lp_eth" "$private_key" --rpc-url "$rpc_url"
}

# Show usage
usage() {
    cat << EOF
Clanker Skill - Deploy ERC20 tokens on Base

Usage: $0 <command> [options]

Commands:
    deploy <name> <symbol> <initial-lp-eth>
        Deploy token on mainnet with initial liquidity
    
    testnet-deploy <name> <symbol>
        Deploy token on Base Sepolia testnet
    
    status <txhash>
        Check deployment transaction status
    
    info <token-address>
        Get token information (name, symbol, supply)
    
    get-token <deployer-address>
        Find tokens deployed by an address

Options:
    --network mainnet|testnet
        Force network (default: auto-detect from config)

Examples:
    # Deploy on mainnet
    $0 deploy "My Token" MYT 0.1
    
    # Deploy on testnet
    $0 testnet-deploy "Test Token" TST
    
    # Check transaction status on testnet
    $0 status 0x1234... --network testnet
    
    # Get token info on testnet
    $0 info 0xabcd... --network testnet

Setup:
    Create ~/.clawdbot/skills/clanker/config.json with RPC and private keys.
    See SKILL.md for configuration details.

EOF
}

# Parse global options
parse_global_options() {
    local args=("$@")
    local new_args=()
    local i=0
    while [[ $i -lt ${#args[@]} ]]; do
        if [[ "${args[$i]}" == "--network" ]]; then
            NETWORK="${args[$((i+1))]}"
            i=$((i+2))
        else
            new_args+=("${args[$i]}")
            i=$((i+1))
        fi
    done
    # Return remaining args via global array
    REMAINING_ARGS=("${new_args[@]}")
}

# Main
main() {
    if [[ $# -lt 1 ]]; then
        usage
        exit 1
    fi
    
    local command="$1"
    shift
    
    # Parse global options
    local NETWORK=""
    local REMAINING_ARGS=()
    parse_global_options "$@"
    set -- "${REMAINING_ARGS[@]}"
    
    # Default network for commands that need it
    if [[ -z "$NETWORK" ]]; then
        case "$command" in
            status|info|get-token)
                # Default to testnet for read-only operations if configured
                if [[ -f "$CONFIG_FILE" ]]; then
                    NETWORK="testnet"
                fi
                ;;
        esac
    fi
    
    load_config
    
    case "$command" in
        deploy)
            if [[ $# -lt 3 ]]; then
                print_error "Usage: $0 deploy <name> <symbol> <initial-lp-eth>"
                exit 1
            fi
            deploy_token "$1" "$2" "$3" "mainnet"
            ;;
        testnet-deploy)
            if [[ $# -lt 2 ]]; then
                print_error "Usage: $0 testnet-deploy <name> <symbol>"
                exit 1
            fi
            deploy_token "$1" "$2" "0" "testnet"
            ;;
        status)
            if [[ $# -lt 1 ]]; then
                print_error "Usage: $0 status <txhash>"
                exit 1
            fi
            local net=${NETWORK:-mainnet}
            check_tx_status "$1" "$net"
            ;;
        info)
            if [[ $# -lt 1 ]]; then
                print_error "Usage: $0 info <token-address>"
                exit 1
            fi
            local net=${NETWORK:-testnet}
            get_token_info "$1" "$net"
            ;;
        get-token)
            if [[ $# -lt 1 ]]; then
                print_error "Usage: $0 get-token <deployer-address>"
                exit 1
            fi
            local net=${NETWORK:-testnet}
            get_tokens_by_deployer "$1" "$net"
            ;;
        -h|--help|help)
            usage
            ;;
        *)
            print_error "Unknown command: $command"
            usage
            exit 1
            ;;
    esac
}

main "$@"
```

### scripts/deploy.py

```python
#!/usr/bin/env python3
"""
Clanker Deployment Helper - Deploy ERC20 tokens on Base using Clanker protocol.

Requires: web3 Python package (includes eth_abi)
Install: pip install web3

Usage:
    python3 deploy.py <network> <name> <symbol> <initial-lp-eth> <private-key> [--rpc-url <url>]

Example:
    python3 deploy.py testnet "Test Token" TST 0.01 0x...
"""

import json
import sys
import argparse
import os

try:
    from web3 import Web3
except ImportError:
    print("Error: web3 package not installed.")
    print("Install with: pip install web3")
    sys.exit(1)

try:
    from eth_abi import encode
except ImportError:
    print("Error: eth_abi package not installed.")
    print("Install with: pip install eth-abi")
    sys.exit(1)


ZERO_ADDRESS = "0x0000000000000000000000000000000000000000"
ZERO_HASH = "0x" + ("00" * 32)

DEFAULT_TICK_IF_TOKEN0 = -230400
DEFAULT_TICK_SPACING = 200
DEFAULT_POOL_POSITIONS = [
    {"tickLower": -230400, "tickUpper": -120000, "positionBps": 10_000},
]
DEFAULT_FEES = {"type": "static", "clankerFee": 100, "pairedFee": 100}
DEFAULT_SNIPER_FEES = {"startingFee": 666_777, "endingFee": 41_673, "secondsToDecay": 15}
FEE_IN_TO_INT = {"Both": 0, "Paired": 1, "Clanker": 2}

WETH_ADDRESSES = {
    "mainnet": "0x4200000000000000000000000000000000000006",
    "testnet": "0x4200000000000000000000000000000000000006",
}

# Clanker v4 deployments (Base mainnet / Base Sepolia)
CLANKER_CONFIG = {
    "mainnet": {
        "chain_id": 8453,
        "address": "0xE85A59c628F7d27878ACeB4bf3b35733630083a9",
        "version": "v4.0.0",
        "deploy_method": "deployToken",
        "related": {
            "locker": "0x63D2DfEA64b3433F4071A98665bcD7Ca14d93496",
            "vault": "0x8E845EAd15737bF71904A30BdDD3aEE76d6ADF6C",
            "airdrop": "0xf652B3610D75D81871bf96DB50825d9af28391E0",
            "devbuy": "0x1331f0788F9c08C8F38D52c7a1152250A9dE00be",
            "mevModule": "0xFdc013ce003980889cFfd66b0c8329545ae1d1E8",
            "mevModuleV2": "0xebB25BB797D82CB78E1bc70406b13233c0854413",
            "feeLocker": "0xF3622742b1E446D92e45E22923Ef11C2fcD55D68",
            "feeStaticHook": "0xDd5EeaFf7BD481AD55Db083062b13a3cdf0A68CC",
            "feeStaticHookV2": "0xb429d62f8f3bFFb98CdB9569533eA23bF0Ba28CC",
            "feeDynamicHook": "0x34a45c6B61876d739400Bd71228CbcbD4F53E8cC",
            "feeDynamicHookV2": "0xd60D6B218116cFd801E28F78d011a203D2b068Cc",
            "presale": "0xeeBbC567C3D612f50a67820f39CDD30dcCF7E6b8",
            "presaleAllowlist": "0x789c2452353eee400868E7d3e5aDD6Be0Ef4185D",
        },
    },
    "testnet": {
        "chain_id": 84532,
        "address": "0xE85A59c628F7d27878ACeB4bf3b35733630083a9",
        "version": "v4.0.0",
        "deploy_method": "deployToken",
        "related": {
            "locker": "0x824bB048a5EC6e06a09aEd115E9eEA4618DC2c8f",
            "vault": "0xcC80d1226F899a78fC2E459a1500A13C373CE0A5",
            "airdrop": "0x5c68F1560a5913c176Fc5238038098970B567B19",
            "devbuy": "0x691f97752E91feAcD7933F32a1FEdCeDae7bB59c",
            "mevModule": "0x261fE99C4D0D41EE8d0e594D11aec740E8354ab0",
            "feeLocker": "0x42A95190B4088C88Dd904d930c79deC1158bF09D",
            "feeStaticHook": "0xDFcCcfBeef7F3Fc8b16027Ce6feACb48024068cC",
            "feeStaticHookV2": "0x11b51DBC2f7F683b81CeDa83DC0078D57bA328cc",
            "feeDynamicHook": "0xE63b0A59100698f379F9B577441A561bAF9828cc",
            "feeDynamicHookV2": "0xBF4983dC0f2F8FE78C5cf8Fc621f294A993728Cc",
        },
    },
}

CLANKER_DEPLOY_ABI = [
    {
        "type": "function",
        "name": "deployToken",
        "inputs": [
            {
                "name": "deploymentConfig",
                "type": "tuple",
                "internalType": "struct IClanker.DeploymentConfig",
                "components": [
                    {
                        "name": "tokenConfig",
                        "type": "tuple",
                        "internalType": "struct IClanker.TokenConfig",
                        "components": [
                            {"name": "tokenAdmin", "type": "address", "internalType": "address"},
                            {"name": "name", "type": "string", "internalType": "string"},
                            {"name": "symbol", "type": "string", "internalType": "string"},
                            {"name": "salt", "type": "bytes32", "internalType": "bytes32"},
                            {"name": "image", "type": "string", "internalType": "string"},
                            {"name": "metadata", "type": "string", "internalType": "string"},
                            {"name": "context", "type": "string", "internalType": "string"},
                            {"name": "originatingChainId", "type": "uint256", "internalType": "uint256"},
                        ],
                    },
                    {
                        "name": "poolConfig",
                        "type": "tuple",
                        "internalType": "struct IClanker.PoolConfig",
                        "components": [
                            {"name": "hook", "type": "address", "internalType": "address"},
                            {"name": "pairedToken", "type": "address", "internalType": "address"},
                            {"name": "tickIfToken0IsClanker", "type": "int24", "internalType": "int24"},
                            {"name": "tickSpacing", "type": "int24", "internalType": "int24"},
                            {"name": "poolData", "type": "bytes", "internalType": "bytes"},
                        ],
                    },
                    {
                        "name": "lockerConfig",
                        "type": "tuple",
                        "internalType": "struct IClanker.LockerConfig",
                        "components": [
                            {"name": "locker", "type": "address", "internalType": "address"},
                            {"name": "rewardAdmins", "type": "address[]", "internalType": "address[]"},
                            {"name": "rewardRecipients", "type": "address[]", "internalType": "address[]"},
                            {"name": "rewardBps", "type": "uint16[]", "internalType": "uint16[]"},
                            {"name": "tickLower", "type": "int24[]", "internalType": "int24[]"},
                            {"name": "tickUpper", "type": "int24[]", "internalType": "int24[]"},
                            {"name": "positionBps", "type": "uint16[]", "internalType": "uint16[]"},
                            {"name": "lockerData", "type": "bytes", "internalType": "bytes"},
                        ],
                    },
                    {
                        "name": "mevModuleConfig",
                        "type": "tuple",
                        "internalType": "struct IClanker.MevModuleConfig",
                        "components": [
                            {"name": "mevModule", "type": "address", "internalType": "address"},
                            {"name": "mevModuleData", "type": "bytes", "internalType": "bytes"},
                        ],
                    },
                    {
                        "name": "extensionConfigs",
                        "type": "tuple[]",
                        "internalType": "struct IClanker.ExtensionConfig[]",
                        "components": [
                            {"name": "extension", "type": "address", "internalType": "address"},
                            {"name": "msgValue", "type": "uint256", "internalType": "uint256"},
                            {"name": "extensionBps", "type": "uint16", "internalType": "uint16"},
                            {"name": "extensionData", "type": "bytes", "internalType": "bytes"},
                        ],
                    },
                ],
            }
        ],
        "outputs": [
            {"name": "tokenAddress", "type": "address", "internalType": "address"}
        ],
        "stateMutability": "payable",
    }
]

CLANKER_READ_ABI = [
    {"type": "function", "name": "enabledHooks", "inputs": [{"name": "hook", "type": "address"}], "outputs": [{"type": "bool"}], "stateMutability": "view"},
    {"type": "function", "name": "enabledLockers", "inputs": [{"name": "locker", "type": "address"}, {"name": "hook", "type": "address"}], "outputs": [{"type": "bool"}], "stateMutability": "view"},
    {"type": "function", "name": "enabledMevModules", "inputs": [{"name": "mevModule", "type": "address"}], "outputs": [{"type": "bool"}], "stateMutability": "view"},
]

TOKEN_CREATED_EVENT_ABI = {
    "type": "event",
    "name": "TokenCreated",
    "inputs": [
        {"name": "msgSender", "type": "address", "indexed": False, "internalType": "address"},
        {"name": "tokenAddress", "type": "address", "indexed": True, "internalType": "address"},
        {"name": "tokenAdmin", "type": "address", "indexed": True, "internalType": "address"},
        {"name": "tokenImage", "type": "string", "indexed": False, "internalType": "string"},
        {"name": "tokenName", "type": "string", "indexed": False, "internalType": "string"},
        {"name": "tokenSymbol", "type": "string", "indexed": False, "internalType": "string"},
        {"name": "tokenMetadata", "type": "string", "indexed": False, "internalType": "string"},
        {"name": "tokenContext", "type": "string", "indexed": False, "internalType": "string"},
        {"name": "startingTick", "type": "int24", "indexed": False, "internalType": "int24"},
        {"name": "poolHook", "type": "address", "indexed": False, "internalType": "address"},
        {"name": "poolId", "type": "bytes32", "indexed": False, "internalType": "PoolId"},
        {"name": "pairedToken", "type": "address", "indexed": False, "internalType": "address"},
        {"name": "locker", "type": "address", "indexed": False, "internalType": "address"},
        {"name": "mevModule", "type": "address", "indexed": False, "internalType": "address"},
        {"name": "extensionsSupply", "type": "uint256", "indexed": False, "internalType": "uint256"},
        {"name": "extensions", "type": "address[]", "indexed": False, "internalType": "address[]"},
    ],
    "anonymous": False,
}

# Default RPC URL candidates (can be overridden by environment variables)
DEFAULT_RPC_URLS = {
    "mainnet": [
        "https://1rpc.io/base",
    ],
    "testnet": [
        "https://sepolia.base.org",
        "https://base-sepolia-rpc.publicnode.com",
        "https://base-sepolia.blockpi.network/v1/rpc/public",
    ],
}

EXPECTED_CHAIN_IDS = {
    "mainnet": 8453,
    "testnet": 84532,
}


def _dedupe(seq):
    seen = set()
    out = []
    for item in seq:
        if not item or item in seen:
            continue
        seen.add(item)
        out.append(item)
    return out


def _rpc_candidates(network, override_url=None):
    candidates = []
    if override_url:
        candidates.append(override_url)

    env_key = f"CLANKER_RPC_{network.upper()}"
    env_url = os.environ.get(env_key)
    if env_url:
        candidates.append(env_url)

    candidates.extend(DEFAULT_RPC_URLS.get(network, []))
    return _dedupe(candidates)


def _connect_rpc(network, override_url=None):
    candidates = _rpc_candidates(network, override_url)
    if not candidates:
        print(f"Error: No RPC URLs configured for {network}")
        sys.exit(1)

    expected_chain_id = EXPECTED_CHAIN_IDS.get(network)
    last_error = None
    for url in candidates:
        try:
            w3 = Web3(Web3.HTTPProvider(url, request_kwargs={"timeout": 8}))
            if not w3.is_connected():
                continue

            chain_id = None
            try:
                chain_id = w3.eth.chain_id
            except Exception as exc:
                last_error = exc

            if expected_chain_id is not None and chain_id is not None and chain_id != expected_chain_id:
                print(
                    f"Warning: RPC {url} returned chain_id {chain_id}, expected {expected_chain_id}. Skipping."
                )
                continue

            return w3, url, chain_id
        except Exception as exc:
            last_error = exc
            continue

    print(f"Error: Failed to connect to {network}")
    print("Tried RPC URLs:")
    for url in candidates:
        print(f"  - {url}")
    if last_error:
        print(f"Last error: {last_error}")
    sys.exit(1)


def _encode(types, values):
    return encode(types, values)


def _encode_tuple(types, values):
    return encode([f"({','.join(types)})"], [tuple(values)])


def deploy_token(network, name, symbol, initial_lp_eth, private_key, rpc_url=None):
    """Deploy a token using Clanker protocol."""

    config = CLANKER_CONFIG.get(network)
    if not config:
        print(f"Error: No Clanker config for {network}")
        sys.exit(1)

    # Connect to network
    w3, rpc_url, chain_id = _connect_rpc(network, rpc_url)

    network_label = "Base" if network == "mainnet" else "Base Sepolia"
    print(f"Connected to {network_label}")
    print(f"RPC: {rpc_url}")
    if chain_id is not None:
        print(f"Chain ID: {chain_id}")

    if chain_id and chain_id != config["chain_id"]:
        print(f"Error: RPC chain id {chain_id} does not match expected {config['chain_id']}")
        sys.exit(1)

    # Check private key
    if private_key.startswith("0x"):
        private_key = private_key[2:]

    account = w3.eth.account.from_key(private_key)
    print(f"Deployer address: {account.address}")

    # Get balance
    balance = w3.eth.get_balance(account.address)
    balance_eth = w3.from_wei(balance, "ether")
    print(f"Balance: {balance_eth:.4f} ETH")

    if balance_eth < 0.001:
        print("Warning: Low balance. You may need more ETH for deployment.")

    clanker_address = config["address"]
    related = config["related"]
    deploy_method = config.get("deploy_method", "deployToken")
    version = config.get("version", "unknown")

    code = w3.eth.get_code(clanker_address)
    if not code or len(code) == 0:
        print(f"Error: No contract code at {clanker_address} on {network_label}")
        sys.exit(1)

    if deploy_method != "deployToken":
        print(f"Warning: Unsupported deploy method '{deploy_method}', using deployToken")
        deploy_method = "deployToken"

    print(f"\nPreparing deployment...")
    print(f"  Token name: {name}")
    print(f"  Token symbol: {symbol}")
    print(f"  Clanker: {clanker_address}")
    print(f"  Version: {version}")
    print(f"  Deploy method: {deploy_method}")

    # Build token config
    metadata = ""
    context = json.dumps({"interface": "clanker.sh"})
    token_admin = account.address

    token_config = (
        token_admin,
        name,
        symbol,
        ZERO_HASH,
        "",
        metadata,
        context,
        int(config["chain_id"]),
    )

    deploy_abi = CLANKER_DEPLOY_ABI

    # Pool config (default WETH pair, standard positions)
    paired_token = WETH_ADDRESSES[network]
    positions = DEFAULT_POOL_POSITIONS

    fee_data = _encode([
        "uint24",
        "uint24",
    ], [
        DEFAULT_FEES["clankerFee"] * 100,
        DEFAULT_FEES["pairedFee"] * 100,
    ])

    version = str(config.get("version", "")).lower()
    use_hook_v2 = version.startswith("v4.1")
    hook = related.get("feeStaticHook")
    if use_hook_v2 and related.get("feeStaticHookV2"):
        hook = related.get("feeStaticHookV2")
        pool_data = _encode(["(address,bytes,bytes)"], [(ZERO_ADDRESS, b"", fee_data)])
    else:
        pool_data = fee_data

    pool_config = (
        hook,
        paired_token,
        DEFAULT_TICK_IF_TOKEN0,
        DEFAULT_TICK_SPACING,
        pool_data,
    )

    # Rewards/locker config
    reward_admins = [token_admin]
    reward_recipients = [token_admin]
    reward_bps = [10_000]
    fee_preferences = [FEE_IN_TO_INT["Both"]]

    locker_data = _encode(["(uint8[])"], [(fee_preferences,)])

    tick_lower = [p["tickLower"] for p in positions]
    tick_upper = [p["tickUpper"] for p in positions]
    position_bps = [p["positionBps"] for p in positions]

    locker_config = (
        related["locker"],
        reward_admins,
        reward_recipients,
        reward_bps,
        tick_lower,
        tick_upper,
        position_bps,
        locker_data,
    )

    # MEV module config
    mev_module = related.get("mevModule")
    mev_module_data = b""
    if use_hook_v2 and related.get("mevModuleV2"):
        mev_module = related.get("mevModuleV2")
        mev_module_data = _encode(["(uint24,uint24,uint256)"], [
            (
                DEFAULT_SNIPER_FEES["startingFee"],
                DEFAULT_SNIPER_FEES["endingFee"],
                DEFAULT_SNIPER_FEES["secondsToDecay"],
            )
        ])

    mev_module_config = (
        mev_module,
        mev_module_data,
    )

    # Optional dev buy extension if initial_lp_eth is provided
    extension_configs = []
    tx_value = 0
    if initial_lp_eth > 0:
        dev_buy_value = w3.to_wei(initial_lp_eth, "ether")
        pool_key = (ZERO_ADDRESS, ZERO_ADDRESS, 0, 0, ZERO_ADDRESS)
        dev_buy_data = _encode(
            ["(address,address,uint24,int24,address)", "uint128", "address"],
            [pool_key, 0, token_admin],
        )
        extension_configs.append((related["devbuy"], int(dev_buy_value), 0, dev_buy_data))
        tx_value = int(dev_buy_value)
        print(f"  Dev buy: {initial_lp_eth} ETH")

    deployment_args = (
        (
            token_config,
            pool_config,
            locker_config,
            mev_module_config,
            extension_configs,
        ),
    )

    clanker_contract = w3.eth.contract(
        address=clanker_address,
        abi=deploy_abi + [TOKEN_CREATED_EVENT_ABI],
    )

    # Preflight checks for enabled hooks/lockers/mev modules (v4)
    try:
        read_contract = w3.eth.contract(address=clanker_address, abi=CLANKER_READ_ABI)
        if not read_contract.functions.enabledHooks(hook).call():
            print(f"Error: Hook not enabled: {hook}")
            sys.exit(1)
        if not read_contract.functions.enabledLockers(related['locker'], hook).call():
            print(f"Error: Locker not enabled for hook: {related['locker']} -> {hook}")
            sys.exit(1)
        if not read_contract.functions.enabledMevModules(mev_module).call():
            print(f"Error: MEV module not enabled: {mev_module}")
            sys.exit(1)
    except Exception as exc:
        print(f"Warning: Could not verify hook/locker/mev module enablement: {exc}")

    # Get the correct function based on deploy method
    deploy_func = getattr(clanker_contract.functions, deploy_method)

    # Build transaction
    nonce = w3.eth.get_transaction_count(account.address)
    tx = deploy_func(*deployment_args).build_transaction({
        "from": account.address,
        "value": tx_value,
        "nonce": nonce,
        "chainId": int(config["chain_id"]),
        # Prevent implicit estimate during build; we will attempt estimate explicitly.
        "gas": 2_500_000,
    })

    # Estimate gas
    try:
        gas_estimate = deploy_func(*deployment_args).estimate_gas({
            "from": account.address,
            "value": tx_value,
        })
        tx["gas"] = int(gas_estimate * 12 // 10)
    except Exception as exc:
        print(f"Warning: Gas estimation failed: {exc}")
        tx["gas"] = 2_500_000

    # Set fees (EIP-1559 if supported)
    try:
        latest_block = w3.eth.get_block("latest")
        if "baseFeePerGas" in latest_block:
            try:
                priority = w3.eth.max_priority_fee
            except Exception:
                priority = w3.to_wei(1, "gwei")
            tx["maxPriorityFeePerGas"] = int(priority)
            tx["maxFeePerGas"] = int(latest_block["baseFeePerGas"] * 2 + priority)
        else:
            tx["gasPrice"] = int(w3.eth.gas_price)
    except Exception:
        tx["gasPrice"] = int(w3.eth.gas_price)

    signed = w3.eth.account.sign_transaction(tx, private_key)
    raw_tx = getattr(signed, "rawTransaction", None)
    if raw_tx is None:
        raw_tx = signed.raw_transaction
    tx_hash = w3.eth.send_raw_transaction(raw_tx)
    tx_hex = tx_hash.hex()

    print("\nSubmitted transaction:")
    print(f"  Hash: {tx_hex}")

    explorer = "https://basescan.org" if network == "mainnet" else "https://sepolia.basescan.org"
    print(f"  Explorer: {explorer}/tx/{tx_hex}")

    # Wait for receipt
    try:
        receipt = w3.eth.wait_for_transaction_receipt(tx_hash, timeout=120)
    except Exception:
        print("\nTransaction pending. Check the explorer for confirmation.")
        return tx_hex

    if receipt.get("status") != 1:
        print("\nTransaction failed.")
        print(f"Explorer: {explorer}/tx/{tx_hex}")
        return tx_hex

    token_address = None
    try:
        events = clanker_contract.events.TokenCreated().process_receipt(receipt)
        if events:
            token_address = events[0]["args"]["tokenAddress"]
    except Exception:
        token_address = None

    print("\nTransaction confirmed.")
    if token_address:
        print(f"Token Address: {token_address}")
        print(f"Explorer: {explorer}/token/{token_address}")

    return tx_hex


def main():
    parser = argparse.ArgumentParser(
        description="Deploy ERC20 tokens on Base using Clanker protocol"
    )
    parser.add_argument(
        "network",
        choices=["mainnet", "testnet"],
        help="Network to deploy on"
    )
    parser.add_argument(
        "name",
        help="Token name"
    )
    parser.add_argument(
        "symbol",
        help="Token symbol (e.g., TST)"
    )
    parser.add_argument(
        "initial_lp_eth",
        type=float,
        help="Initial liquidity in ETH (used as dev buy if > 0)"
    )
    parser.add_argument(
        "private_key",
        help="Private key (with or without 0x prefix)"
    )
    parser.add_argument(
        "--rpc-url",
        dest="rpc_url",
        help="Override RPC URL (otherwise uses env or defaults)"
    )

    args = parser.parse_args()

    deploy_token(
        args.network,
        args.name,
        args.symbol,
        args.initial_lp_eth,
        args.private_key,
        args.rpc_url,
    )


if __name__ == "__main__":
    main()
```

### scripts/test.sh

```shell
#!/bin/bash
#
# Clanker Skill - Test Script
# Tests read-only operations on Base mainnet
#

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

echo "=========================================="
echo "  Clanker Skill - Test Suite"
echo "=========================================="
echo ""

# Create test config if not exists
CONFIG_FILE="$HOME/.clawdbot/skills/clanker/config.json"
if [[ ! -f "$CONFIG_FILE" ]]; then
    mkdir -p "$HOME/.clawdbot/skills/clanker"
    cat > "$CONFIG_FILE" << 'EOF'
{
  "mainnet": {
    "rpc_url": "https://1rpc.io/base",
    "private_key": "PLACEHOLDER"
  },
  "testnet": {
    "rpc_url": "https://base-sepolia.public.blastapi.io",
    "private_key": "PLACEHOLDER"
  }
}
EOF
    echo "Created test config at $CONFIG_FILE"
    echo ""
fi

# Test 1: Get token info (WETH on mainnet)
echo "Test 1: Get Token Info (WETH on mainnet)"
echo "--------------------------------"
"$SCRIPT_DIR/clanker.sh" info 0x4200000000000000000000000000000000000006 --network mainnet
echo ""

# Test 2: Get deployer stats (mainnet)
echo "Test 2: Get Deployer Stats (mainnet)"
echo "--------------------------------"
"$SCRIPT_DIR/clanker.sh" get-token 0xd8a8ea133f482b42480d1679f0e4f589198f9573 --network mainnet
echo ""

# Test 3: Check transaction status (fake tx on mainnet)
echo "Test 3: Check Transaction Status (mainnet)"
echo "--------------------------------"
"$SCRIPT_DIR/clanker.sh" status 0x1234567890abcdef1234567890abcdef1234567890abcdef1234567890abcdef --network mainnet 2>&1 || true
echo ""

echo "=========================================="
echo "  Read-Only Tests Complete"
echo "=========================================="
echo ""
echo "To test deployment on Base Sepolia:"
echo ""
echo "1. Set up testnet config:"
echo "   echo '{\"testnet\":{\"rpc_url\":\"https://base-sepolia.public.blastapi.io\",\"private_key\":\"YOUR_KEY\"}}' > ~/.clawdbot/skills/clanker/config.json"
echo ""
echo "2. Get test ETH from faucet:"
echo "   Visit https://cloud.base.org/faucet"
echo ""
echo "3. Deploy test token:"
echo "   $ clanker.sh testnet-deploy \"Test Token\" TST"
echo ""
echo "4. Check deployment:"
echo "   $ clanker.sh status <txhash> --network testnet"
echo "   $ clanker.sh info <token-address> --network testnet"
echo ""
```

