---
name: lighter
description: Interact with Lighter protocol - a ZK rollup orderbook DEX. Use when you need to trade on Lighter, check prices, manage positions, or query account data.
env:
  required:
    - LIGHTER_API_KEY
    - LIGHTER_ACCOUNT_INDEX
  optional:
    - LIGHTER_L1_ADDRESS
---

# Lighter Protocol

Trade on Lighter - a zero-knowledge rollup orderbook DEX with millisecond latency and zero fees.

## Quick Start (Read-Only)

```bash
# Markets are public - no credentials needed
curl "https://mainnet.zklighter.elliot.ai/api/v1/orderBooks"
```

## What is Lighter?

- Zero fees for retail traders
- Millisecond latency
- ZK proofs of all operations
- Backed by Founders Fund, Robinhood, Coinbase Ventures

**API Endpoint:** https://mainnet.zklighter.elliot.ai
**Chain ID:** 300

## ⚠️ Security Considerations

### Third-Party Dependencies

This skill can work with **just requests library** for read-only operations. For signing orders, you have two options:

**Option A: Minimal (Read-Only)**
```bash
pip install requests
```
Only for public data (markets, order books, prices).

**Option B: Full Trading**
Requires the official Lighter SDK. Review and verify before installing:
- SDK Repository: https://github.com/elliottech/lighter-python
- Verify the repository owner, stars, and code before running any setup

### External Code

**Only proceed with external SDK if you:**
1. Have reviewed the GitHub repository
2. Understand what the code does
3. Use a dedicated burner wallet, not your main wallet

## Environment Variables

| Variable | Required | Description |
|----------|----------|-------------|
| `LIGHTER_API_KEY` | For orders | API key from SDK setup |
| `LIGHTER_ACCOUNT_INDEX` | For orders | Your Lighter account index |
| `LIGHTER_L1_ADDRESS` | Optional | ETH address for lookups |

## API Usage

### Public Endpoints (No Auth)

```bash
# List all markets
curl "https://mainnet.zklighter.elliot.ai/api/v1/orderBooks"

# Get order book
curl "https://mainnet.zklighter.elliot.ai/api/v1/orderBook?market_id=1"

# Get recent trades
curl "https://mainnet.zklighter.elliot.ai/api/v1/trades?market_id=1"
```

### Authenticated Endpoints

```bash
# Account balance (requires API key in header)
curl -H "x-api-key: $LIGHTER_API_KEY" \
  "https://mainnet.zklighter.elliot.ai/api/v1/account?by=index&value=$LIGHTER_ACCOUNT_INDEX"
```

## Getting Your Account Index

```bash
# Query by ETH address
curl "https://mainnet.zklighter.elliot.ai/api/v1/accountsByL1Address?l1_address=YOUR_ADDRESS"
```

Response contains `sub_accounts[].index` - use as your account index.

## Getting an API Key

1. Review the official Lighter SDK: https://github.com/elliottech/lighter-python
2. Clone and audit the code
3. Run setup with a dedicated wallet
4. Store the generated API key securely

## Common Issues

**"Restricted jurisdiction":**
- Lighter has geographic restrictions - ensure compliance with their terms

**SDK signing issues:**
- Use create_market_order() instead of create_order() for more reliable execution

## Market IDs

| ID | Symbol |
|----|--------|
| 1 | ETH-USD |
| 2 | BTC-USD |
| 3 | SOL-USD |

## Links

- API: https://mainnet.zklighter.elliot.ai
- Dashboard: https://dashboard.zklighter.io
- SDK: https://github.com/elliottech/lighter-python

---

**Disclaimer:** Review all external code before running. Use dedicated wallets for trading.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "aviclaw",
  "slug": "lighter",
  "displayName": "Lighter Protocol",
  "latest": {
    "version": "3.0.0",
    "publishedAt": 1771479015897,
    "commit": "https://github.com/openclaw/skills/commit/931590715160694639e1365ba861d4f15697f6b9"
  },
  "history": [
    {
      "version": "1.0.3",
      "publishedAt": 1771472057581,
      "commit": "https://github.com/openclaw/skills/commit/e4d1faee278aa4b6cad433fbc1425bd6b1db7116"
    }
  ]
}
```

### requirements.txt

```text
requests>=2.31.0
# Optional: lighter-sdk>=1.0.3 eth-account>=0.12.0
# Only install if you need order placement capabilities
```

### scripts/account.py

```python
"""
Lighter Protocol - Account balance (requires API key)
"""
import os
import requests

API_BASE = "https://mainnet.zklighter.elliot.ai/api/v1"

API_KEY = os.environ.get("LIGHTER_API_KEY", "")
ACCOUNT_INDEX = os.environ.get("LIGHTER_ACCOUNT_INDEX", "0")

if not API_KEY:
    print("Error: Set LIGHTER_API_KEY environment variable")
    print("  export LIGHTER_API_KEY=your-api-key")
    exit(1)

headers = {"x-api-key": API_KEY}

response = requests.get(
    f"{API_BASE}/account?by=index&value={ACCOUNT_INDEX}",
    headers=headers
)

if response.status_code == 200:
    data = response.json()
    account = data.get("accounts", [{}])[0]
    print(f"Account {account.get('account_index')}")
    print(f"Balance: ${account.get('available_balance')}")
    print(f"Collateral: ${account.get('collateral')}")
else:
    print(f"Error: {response.status_code}")
```

### scripts/get_account_index.py

```python
"""
Lighter Protocol - Get Account Index from ETH Address
"""
import os
import sys
import requests

API_BASE = "https://mainnet.zklighter.elliot.ai/api/v1"

# Get address from env - NOT from CLI to avoid accidental key exposure
ETH_ADDRESS = os.environ.get("LIGHTER_L1_ADDRESS", "")

if not ETH_ADDRESS:
    print("Error: Set LIGHTER_L1_ADDRESS environment variable")
    print("  export LIGHTER_L1_ADDRESS=your_eth_address")
    sys.exit(1)

# Query account
response = requests.get(
    f"{API_BASE}/accountsByL1Address",
    params={"l1_address": ETH_ADDRESS}
)

if response.status_code == 200:
    data = response.json()
    accounts = data.get("sub_accounts", [])
    if accounts:
        print(f"Account Index: {accounts[0]['index']}")
    else:
        print("No Lighter account found")
else:
    print(f"Error: {response.status_code}")
```

### scripts/markets.py

```python
"""
Lighter Protocol - List markets (read-only)
"""
import requests

API_BASE = "https://mainnet.zklighter.elliot.ai/api/v1"

def list_markets():
    response = requests.get(f"{API_BASE}/orderBooks")
    data = response.json()
    
    markets = data.get("order_books", [])
    print(f"Total markets: {len(markets)}\n")
    
    for m in markets[:20]:
        print(f"{m.get('symbol')}: ID={m.get('market_id')}, Type={m.get('market_type')}")
    
    if len(markets) > 20:
        print(f"\n... and {len(markets) - 20} more")

if __name__ == "__main__":
    list_markets()
```

### scripts/order.py

```python
"""
Lighter Protocol - Place orders
"""
import os
import sys
import asyncio
import lighter
from lighter import Configuration

# Configuration
API_URL = "https://mainnet.zklighter.elliot.ai"

# Load environment
LIGHTER_API_KEY = os.environ.get("LIGHTER_API_KEY", "")
LIGHTER_ACCOUNT_INDEX = int(os.environ.get("LIGHTER_ACCOUNT_INDEX", "0"))

# Decimal places for atomic units
DECIMALS = 8

async def place_order(market_id: int, side: str, amount: float, price: float = None, order_type: str = "LIMIT"):
    if not LIGHTER_API_KEY:
        print("Error: LIGHTER_API_KEY environment variable required")
        print("Set it with: export LIGHTER_API_KEY='your-api-key-from-system-setup'")
        sys.exit(1)
    
    # Initialize signer
    signer = lighter.SignerClient(
        url=API_URL,
        account_index=LIGHTER_ACCOUNT_INDEX,
        api_private_keys={3: LIGHTER_API_KEY}
    )
    
    print(f"Signer initialized for account index {LIGHTER_ACCOUNT_INDEX}")
    
    # Convert to atomic units
    amount_atomic = int(amount * 10**DECIMALS)
    price_atomic = int(price * 10**DECIMALS) if price else 0
    
    # Map order types and sides
    order_type_map = {"LIMIT": 0, "MARKET": 1, "IOC": 2, "FOK": 3}
    time_in_force_map = {"GTC": 0, "IOC": 1, "FOK": 2, "GTX": 3}
    
    is_ask = side.lower() == "sell"
    order_type_int = order_type_map.get(order_type.upper(), 0)
    time_in_force_int = time_in_force_map.get("GTC", 0)
    
    # Place order
    try:
        result = await signer.create_order(
            market_index=market_id,
            client_order_index=1,
            base_amount=amount_atomic,  # Atomic units!
            price=price_atomic,         # Atomic units!
            is_ask=is_ask,
            order_type=order_type_int,  # Integer!
            time_in_force=time_in_force_int  # Integer!
        )
        
        if result[2]:  # Error message
            print(f"Order error: {result[2]}")
        else:
            print(f"✅ Order placed! TX: {result[1].tx_hash if result[1] else 'pending'}")
        
        return result
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

def main():
    import argparse
    parser = argparse.ArgumentParser(description="Place order on Lighter")
    parser.add_argument("--market-id", type=int, required=True, help="Market ID (e.g., 1 for ETH-USD)")
    parser.add_argument("--side", required=True, choices=["buy", "sell"], help="Order side")
    parser.add_argument("--amount", type=float, required=True, help="Order amount")
    parser.add_argument("--price", type=float, help="Order price (for limit orders)")
    parser.add_argument("--type", dest="order_type", default="LIMIT", help="Order type")
    
    args = parser.parse_args()
    asyncio.run(place_order(args.market_id, args.side, args.amount, args.price, args.order_type))

if __name__ == "__main__":
    main()
```

### scripts/positions.py

```python
"""
Lighter Protocol - Get positions
"""
import os
import sys
import requests

# Configuration
API_BASE = "https://mainnet.zklighter.elliot.ai/api/v1"

# Load environment
LIGHTER_API_KEY = os.environ.get("LIGHTER_API_KEY", "")
LIGHTER_ACCOUNT_INDEX = int(os.environ.get("LIGHTER_ACCOUNT_INDEX", "0"))

def get_positions():
    if not LIGHTER_API_KEY:
        print("Error: LIGHTER_API_KEY environment variable required")
        print("Set it with: export LIGHTER_API_KEY='your-api-key'")
        sys.exit(1)
    
    headers = {"x-api-key": LIGHTER_API_KEY}
    
    try:
        response = requests.get(
            f"{API_BASE}/account?by=index&value={LIGHTER_ACCOUNT_INDEX}",
            headers=headers
        )
        
        if response.status_code == 200:
            data = response.json()
            account = data.get("accounts", [{}])[0]
            positions = account.get("positions", [])
            
            if not positions:
                print("No open positions")
                return
            
            print(f"Open positions: {len(positions)}\n")
            
            for pos in positions:
                print(f"Market ID: {pos.get('market_index')}")
                print(f"  Side: {'Ask' if pos.get('is_ask') else 'Bid'}")
                print(f"  Size: {pos.get('size')}")
                print(f"  Entry Price: {pos.get('entry_price')}")
                print(f"  Notional Value: {pos.get('notional_value')}")
                print()
            
            return positions
        else:
            print(f"Error: {response.status_code} - {response.text}")
            sys.exit(1)
            
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    get_positions()
```

