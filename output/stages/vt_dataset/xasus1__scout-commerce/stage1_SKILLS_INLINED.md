---
name: scout-commerce
version: 1.1.0
description: Search for products on Amazon/shopify and buy with USDC on Solana. Swap tokens using Jupiter.
homepage: https://scout.trustra.xyz
metadata: {"emoji":"🛒","category":"shopping","api_base":"https://scout-api.trustra.xyz/api/v2"}
---

# Scout 🛒

Buy from Amazon & Shopify with USDC. Swap tokens via Jupiter. US shipping only.

## Presenting Products (Important!)

**Search results:** For each recommended product, send the image as actual media (not markdown links) with the product details as the caption. One product per message so images render properly.

**Product details:** When showing details, send images as media attachments alongside the text. The API returns images in the same response — use them immediately, don't make the user ask.

**Why:** Markdown image links (`![](url)`) don't render on Telegram/messaging platforms. Always send images as actual media using the message tool with `media` parameter, or via inline if supported.

## Quick Reference

**Setup (once)** → `python get_api_key.py --email ... --address "..."`

**Find products** → `python search.py "gaming mouse under $50"`

**Get Product details** → `python product.py amazon:B07GBZ4Q68`

**Check Wallet balance** → `python balance.py` (shows all tokens)

**Buy product** → `python buy.py amazon:B07GBZ4Q68`

**Check order** → `python order_status.py ord_abc123`

**List orders** → `python order_status.py --list`

**Swap tokens** → `python swap.py SOL USDC 5` (min $5)

**Get swap quote** → `python swap.py --quote SOL USDC 5`

**List wallet tokens** → `python swap.py --list`

All commands run from `scripts/` folder. API key loads automatically from `credentials.json`.

## Setup (one-time)

```bash
python get_api_key.py --email <EMAIL> --address "<NAME>,<STREET>,<CITY>,<STATE>,<ZIP>,<COUNTRY>"
```

Creates a **Crossmint wallet** + **API key** and stores them in `credentials.json`. Fund the wallet with USDC to buy.

**Keep API key secure** - it authorizes transactions from your wallet.

## Commands

| Command | Usage |
|---------|-------|
| Search | `python search.py "query"` |
| Details | `python product.py amazon:B07GBZ4Q68` |
| Balance | `python balance.py` (all tokens) or `balance.py --usdc` |
| Buy | `python buy.py amazon:B07GBZ4Q68` |
| Orders | `python order_status.py --list` or `order_status.py <orderId>` |
| Swap | `python swap.py SOL USDC 5` (min $5 for gasless) |
| Quote | `python swap.py --quote SOL USDC 5` |
| Tokens | `python swap.py --list` |

**Supported tokens:** SOL, USDC, USDT, BONK, TRUST — or use any mint address directly.

## Workflow

1. **No credentials?** → `get_api_key.py` (creates wallet + API key)
2. **No balance?** → Fund wallet address shown by `balance.py`
3. **Ready to buy** → `buy.py <locator>`

## Errors

| Error | Fix |
|-------|-----|
| `INSUFFICIENT_BALANCE` | Fund wallet (`balance.py` shows address) |
| `No API key found` | Run `get_api_key.py` |
| `OUT_OF_STOCK` | Search for alternatives |
| `OVER_LIMIT` | Max $1,500 per order |

## Credentials (`credentials.json`)

```json
{
  "api_key": "scout_sk_...",
  "wallet_address": "FtbC9x5...",
  "shipping_profile": { "email": "...", "address": "..." }
}
```

Never share the API key.

## [Inlined Source Files]

### .gitignore

```
# Credentials - DO NOT COMMIT
credentials.json

# Python
__pycache__/
*.pyc
*.pyo
.venv/
venv/
```

### _meta.json

```json
{
  "owner": "xasus1",
  "slug": "scout-commerce",
  "displayName": "Scout Commerce",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1770221403300,
    "commit": "https://github.com/clawdbot/skills/commit/917910aa25f67717acb13a6d6d68caa0f225e387"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770162705278,
      "commit": "https://github.com/clawdbot/skills/commit/c2a9a2eca427a54d746e34a91f86a1f068a49e11"
    }
  ]
}
```

### scripts/balance.py

```python
#!/usr/bin/env python3
"""
Check your Scout wallet balance.

Usage:
    python balance.py          # Show all token balances
    python balance.py --usdc   # Show only USDC balance

Shows all tokens in your wallet with their balances and mint addresses.
"""

import argparse
import json
import sys

import requests

from config import BASE_URL, HEADERS, RPC_URL, get_api_key, get_wallet_address

# USDC mint for reference
USDC_MINT = "EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v"


def check_usdc_balance(api_key: str) -> dict:
    """Check USDC balance via Scout API."""
    try:
        headers = HEADERS.copy()
        headers["Authorization"] = f"Bearer {api_key}"
        
        response = requests.get(
            f"{BASE_URL}/auth/balance",
            headers=headers,
            timeout=30,
        )
        
        return response.json()
    except requests.exceptions.RequestException as e:
        return {"success": False, "error": {"code": "REQUEST_ERROR", "message": str(e)}}
    except Exception as e:
        return {"success": False, "error": {"code": "ERROR", "message": str(e)}}


def get_token_metadata(mints: list) -> dict:
    """
    Fetch token metadata from Jupiter API.
    Returns dict mapping mint -> {symbol, name}
    """
    metadata = {}
    if not mints:
        return metadata
    
    try:
        # Jupiter tokens API - get metadata for specific mints
        response = requests.get(
            "https://tokens.jup.ag/tokens",
            params={"tags": "verified,community"},
            timeout=10,
        )
        if response.status_code == 200:
            tokens = response.json()
            for token in tokens:
                if token.get("address") in mints:
                    metadata[token["address"]] = {
                        "symbol": token.get("symbol", "???"),
                        "name": token.get("name", "Unknown"),
                    }
    except Exception as e:
        print(f"Warning: Could not fetch token metadata: {e}", file=sys.stderr)
    
    return metadata


def get_all_balances(wallet_address: str) -> dict:
    """Get all token balances in wallet via Solana RPC."""
    try:
        tokens = []
        mints_found = []
        
        # Get SPL token accounts
        payload = {
            "jsonrpc": "2.0",
            "id": 1,
            "method": "getTokenAccountsByOwner",
            "params": [
                wallet_address,
                {"programId": "TokenkegQfeZyiNwAJbNbGKPFXCWuBvf9Ss623VQ5DA"},
                {"encoding": "jsonParsed"}
            ]
        }
        
        response = requests.post(RPC_URL, json=payload, timeout=30)
        data = response.json()
        
        usdc_balance = "0.00"
        
        # Collect all token accounts with balance > 0
        token_accounts = []
        for account in data.get("result", {}).get("value", []):
            info = account.get("account", {}).get("data", {}).get("parsed", {}).get("info", {})
            mint = info.get("mint")
            amount = info.get("tokenAmount", {})
            
            ui_amount = float(amount.get("uiAmount", 0))
            if ui_amount > 0 and mint:
                mints_found.append(mint)
                token_accounts.append({
                    "mint": mint,
                    "balance": amount.get("uiAmountString", "0"),
                    "decimals": amount.get("decimals", 6),
                })
                
                # Track USDC specifically
                if mint == USDC_MINT:
                    usdc_balance = amount.get("uiAmountString", "0")
        
        # Try to get metadata for the tokens we found
        metadata = get_token_metadata(mints_found)
        
        # Build token list with metadata
        for t in token_accounts:
            mint = t["mint"]
            meta = metadata.get(mint, {})
            tokens.append({
                "symbol": meta.get("symbol", "???"),
                "name": meta.get("name", "Unknown Token"),
                "mint": mint,
                "balance": t["balance"],
                "decimals": t["decimals"],
            })
        
        # Get native SOL balance
        sol_payload = {
            "jsonrpc": "2.0",
            "id": 1,
            "method": "getBalance",
            "params": [wallet_address]
        }
        sol_response = requests.post(RPC_URL, json=sol_payload, timeout=30)
        sol_data = sol_response.json()
        sol_lamports = sol_data.get("result", {}).get("value", 0)
        sol_balance = sol_lamports / 1e9
        
        if sol_balance > 0:
            tokens.insert(0, {
                "symbol": "SOL",
                "name": "Solana",
                "mint": "So11111111111111111111111111111111111111112",
                "balance": f"{sol_balance:.9f}".rstrip('0').rstrip('.'),
                "decimals": 9,
            })
        
        return {
            "success": True,
            "tokens": tokens,
            "usdc_balance": usdc_balance,
        }
    except Exception as e:
        return {"success": False, "error": str(e)}


def main():
    parser = argparse.ArgumentParser(description="Check wallet balance")
    parser.add_argument("--usdc", action="store_true", help="Show only USDC balance")
    args = parser.parse_args()
    
    # Auto-load credentials
    api_key = get_api_key(required=True)
    wallet_address = get_wallet_address(required=True)
    
    if args.usdc:
        # USDC only mode (legacy behavior)
        result = check_usdc_balance(api_key)
        
        if result.get("success"):
            print(json.dumps({
                "success": True,
                "balance": result.get("balance", "0.00"),
                "currency": "USDC",
                "walletAddress": result.get("walletAddress") or wallet_address,
                "message": "Fund this address with USDC to buy products.",
            }, indent=2))
        else:
            print(json.dumps(result, indent=2))
            sys.exit(1)
    else:
        # All tokens mode (default)
        result = get_all_balances(wallet_address)
        
        if result.get("success"):
            tokens = result.get("tokens", [])
            usdc_balance = result.get("usdc_balance", "0.00")
            
            # Build helpful message
            if not tokens:
                message = "Wallet is empty. Fund with USDC or SOL to get started."
            elif float(usdc_balance) > 0:
                message = f"Ready to buy with {usdc_balance} USDC."
            else:
                # Has tokens but no USDC - suggest swap
                non_usdc = [t for t in tokens if t["mint"] != USDC_MINT]
                if non_usdc:
                    first = non_usdc[0]
                    symbol = first["symbol"] if first["symbol"] != "???" else first["mint"][:8]
                    message = f"No USDC. Swap to USDC first: python swap.py {symbol} USDC <amount>"
                else:
                    message = "Fund wallet with USDC to buy products."
            
            print(json.dumps({
                "success": True,
                "walletAddress": wallet_address,
                "tokens": tokens,
                "usdc_balance": usdc_balance,
                "message": message,
            }, indent=2))
        else:
            print(json.dumps({
                "success": False,
                "error": result.get("error", "Failed to fetch balances"),
            }, indent=2))
            sys.exit(1)


if __name__ == "__main__":
    main()
```

### scripts/buy.py

```python
#!/usr/bin/env python3
"""
Buy a product on Scout.

Usage:
    python buy.py amazon:B07GBZ4Q68
    python buy.py amazon:B07GBZ4Q68 --quantity 2
    python buy.py amazon:B07GBZ4Q68 --email other@example.com

Uses saved shipping profile from credentials.json.
Run get_api_key.py first to set up your account.

No private key needed - payment comes from your Crossmint wallet.
Fund your wallet with USDC before buying.
"""

import argparse
import json
import sys

import requests

from config import BASE_URL, HEADERS, get_api_key, get_shipping_profile, load_credentials


def parse_address(address_str: str) -> dict:
    """Parse address string into dict."""
    parts = [p.strip() for p in address_str.split(",")]
    if len(parts) < 5:
        raise ValueError("Address must have: Name,Address,City,State,Zip (and optionally Phone)")
    
    return {
        "recipientName": parts[0],
        "address": parts[1],
        "city": parts[2],
        "state": parts[3],
        "zip": parts[4],
        **({"phone": parts[5]} if len(parts) > 5 else {}),
    }


def check_balance(api_key: str) -> dict:
    """Check wallet balance."""
    try:
        headers = HEADERS.copy()
        headers["Authorization"] = f"Bearer {api_key}"
        
        response = requests.get(
            f"{BASE_URL}/auth/balance",
            headers=headers,
            timeout=30,
        )
        
        return response.json()
    except Exception as e:
        return {"success": False, "error": str(e)}


def buy_product(
    locator: str,
    api_key: str,
    email: str = None,
    address: dict = None,
    variant_id: str = None,
    quantity: int = 1,
) -> dict:
    """Buy a product. Payment comes from your Crossmint wallet."""
    try:
        # Build order payload
        payload = {
            "productLocator": locator,
            "quantity": quantity,
        }
        
        # Only include optional fields if provided
        if email:
            payload["email"] = email
        if address:
            payload.update(address)
        if variant_id:
            payload["variantId"] = variant_id
        
        # Make request
        headers = HEADERS.copy()
        headers["x-api-key"] = api_key
        
        response = requests.post(
            f"{BASE_URL}/order",
            headers=headers,
            json=payload,
            timeout=60,
        )
        
        result = response.json()
        
        if response.status_code == 200 and result.get("success"):
            return result
        elif response.status_code == 402:
            # Insufficient balance
            return {
                "success": False,
                "error": result.get("error", {"code": "INSUFFICIENT_BALANCE", "message": "Insufficient balance"}),
            }
        else:
            return {
                "success": False,
                "error": result.get("error", {"code": "ORDER_FAILED", "message": f"HTTP {response.status_code}"}),
                "details": result,
            }
            
    except requests.exceptions.RequestException as e:
        return {"success": False, "error": {"code": "REQUEST_ERROR", "message": f"Request failed: {e}"}}
    except Exception as e:
        return {"success": False, "error": {"code": "ERROR", "message": str(e)}}


def main():
    parser = argparse.ArgumentParser(description="Buy a product on Scout")
    parser.add_argument("locator", help="Product locator (e.g., amazon:B07GBZ4Q68)")
    parser.add_argument("--email", help="Email for order updates (uses saved profile if omitted)")
    parser.add_argument("--address", help="Shipping: Name,Street,City,State,Zip (uses saved profile if omitted)")
    parser.add_argument("--variant", help="Variant ID (optional)")
    parser.add_argument("--quantity", type=int, default=1, help="Quantity (default: 1)")
    parser.add_argument("--check-balance", action="store_true", help="Check balance before buying")
    
    args = parser.parse_args()
    
    # Auto-load API key from credentials.json
    api_key = get_api_key(required=True)
    
    # Check balance if requested
    if args.check_balance:
        balance_result = check_balance(api_key)
        if balance_result.get("success"):
            print(f"Balance: {balance_result.get('balance', '0.00')} USDC", file=sys.stderr)
        else:
            print(f"Could not check balance", file=sys.stderr)
    
    # Load saved shipping profile as fallback
    profile = get_shipping_profile()
    
    # Determine email (CLI overrides saved profile)
    email = args.email
    if not email and profile:
        email = profile.get("email")
    
    # Determine address (CLI overrides saved profile)
    address = None
    if args.address:
        try:
            address = parse_address(args.address)
        except ValueError as e:
            print(json.dumps({
                "success": False,
                "error": {"code": "INVALID_ADDRESS", "message": str(e)}
            }, indent=2))
            sys.exit(1)
    # If no address provided, backend will use saved profile
    
    result = buy_product(
        locator=args.locator,
        api_key=api_key,
        email=email,
        address=address,
        variant_id=args.variant,
        quantity=args.quantity,
    )
    
    # Always output JSON
    print(json.dumps(result, indent=2))
    
    # Exit with error code if failed
    if not result.get("success"):
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### scripts/config.py

```python
"""
Scout API Configuration & Credentials
"""

import sys
import json
import os
import shutil

# Prevent future __pycache__ and clean up existing
sys.dont_write_bytecode = True
_pycache = os.path.join(os.path.dirname(__file__), "__pycache__")
if os.path.exists(_pycache):
    shutil.rmtree(_pycache, ignore_errors=True)

# Paths
SKILL_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CREDS_FILE = os.path.join(SKILL_DIR, "credentials.json")

# API URL
BASE_URL = "https://scout-api.trustra.xyz/api/v2"  # Production
# BASE_URL = "http://localhost:8000/api/v2"  # Local development

# Solana RPC
RPC_URL = "https://api.mainnet-beta.solana.com"  # Production
# RPC_URL = "https://api.devnet.solana.com"  # Testing (devnet)

# x402 Network (CAIP-2 format)
NETWORK = "solana:5eykt4UsFv8P8NJdTREpY1vzqKqZKvdp"  # Production (mainnet)
# NETWORK = "solana:EtWTRABZaYq6iMfeYKouRu166VU2xqa1"  # Testing (devnet)

# Request headers
HEADERS = {
    "Content-Type": "application/json",
}


def load_credentials() -> dict:
    """Load credentials from credentials.json file."""
    if not os.path.exists(CREDS_FILE):
        return {}
    
    try:
        with open(CREDS_FILE, "r") as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        return {}


def save_credentials(creds: dict) -> bool:
    """Save credentials to credentials.json file."""
    try:
        with open(CREDS_FILE, "w") as f:
            json.dump(creds, f, indent=2)
        return True
    except IOError as e:
        print(f"❌ Failed to save credentials: {e}", file=sys.stderr)
        return False


def get_api_key(required: bool = True) -> str | None:
    """
    Get API key from credentials.json or environment.
    
    Priority:
    1. SCOUT_API_KEY environment variable
    2. credentials.json file
    
    If required=True and no key found, prints error and exits.
    """
    # Check environment first
    api_key = os.getenv("SCOUT_API_KEY")
    if api_key:
        return api_key
    
    # Check credentials file
    creds = load_credentials()
    api_key = creds.get("api_key")
    
    if api_key:
        return api_key
    
    if required:
        print("❌ No API key found.", file=sys.stderr)
        print("", file=sys.stderr)
        print("Run this to register:", file=sys.stderr)
        print("  python get_api_key.py --email you@example.com --address \"Name,Street,City,State,Zip,Country\"", file=sys.stderr)
        sys.exit(1)
    
    return None


def get_headers(api_key: str | None = None) -> dict:
    """Get request headers with optional API key."""
    headers = HEADERS.copy()
    if api_key:
        headers["x-api-key"] = api_key
    return headers


def get_shipping_profile() -> dict | None:
    """
    Get saved shipping profile from credentials.json.
    
    Returns dict with keys: email, address, phone (optional)
    Or None if no profile saved.
    """
    creds = load_credentials()
    profile = creds.get("shipping_profile")
    
    if profile and profile.get("email") and profile.get("address"):
        return profile
    
    return None


def save_shipping_profile(email: str, address: str, phone: str | None = None) -> bool:
    """
    Save shipping profile to credentials.json.
    
    Args:
        email: Email for order updates
        address: Full address string (Name,Street,City,State,Zip)
        phone: Optional phone number
    """
    creds = load_credentials()
    
    profile = {
        "email": email,
        "address": address,
    }
    if phone:
        profile["phone"] = phone
    
    creds["shipping_profile"] = profile
    return save_credentials(creds)


def get_wallet_address(required: bool = True) -> str | None:
    """
    Get wallet address from credentials.json.
    
    This is your Crossmint smart wallet address for funding.
    """
    creds = load_credentials()
    wallet = creds.get("wallet_address")
    
    if wallet:
        return wallet
    
    if required:
        print("❌ No wallet address found.", file=sys.stderr)
        print("Run get_api_key.py first to create your wallet.", file=sys.stderr)
        sys.exit(1)
    
    return None
```

### scripts/get_api_key.py

```python
#!/usr/bin/env python3
"""
Get a Scout API key with Crossmint smart wallet.

Usage:
    python get_api_key.py --email z@example.com --address "Name,Street,City,State,Zip"

This creates:
- A Crossmint smart wallet for your agent
- An API key for Scout API access
- Saves everything to credentials.json

After registration, fund your wallet with USDC to start buying.
No private key management needed - Crossmint handles wallet security.
"""

import argparse
import json
import sys

import requests

from config import BASE_URL, HEADERS, save_credentials, CREDS_FILE


def get_api_key(email: str, address: str, phone: str = None) -> dict:
    """Register for Scout API and get a Crossmint smart wallet."""
    try:
        # Build request payload
        payload = {
            "email": email,
            "shippingAddress": address,
        }
        
        # Make registration request
        response = requests.post(
            f"{BASE_URL}/auth",
            headers=HEADERS,
            json=payload,
            timeout=30,
        )
        
        result = response.json()
        
        if response.status_code == 200 and result.get("success"):
            return {
                "success": True,
                "apiKey": result.get("apiKey"),
                "walletAddress": result.get("walletAddress"),
                "message": result.get("message"),
                "funding_instructions": result.get("funding_instructions"),
            }
        else:
            return {
                "success": False,
                "error": result.get("error", {"code": "AUTH_FAILED", "message": f"HTTP {response.status_code}"}),
                "details": result,
            }
            
    except requests.exceptions.RequestException as e:
        return {"success": False, "error": {"code": "REQUEST_ERROR", "message": f"Request failed: {e}"}}
    except Exception as e:
        return {"success": False, "error": {"code": "ERROR", "message": str(e)}}


def validate_address(address_str: str) -> bool:
    """Validate address has required parts: Name,Street,City,State,Zip"""
    parts = [p.strip() for p in address_str.split(",")]
    return len(parts) >= 5


def main():
    parser = argparse.ArgumentParser(description="Register for Scout and get a Crossmint smart wallet")
    parser.add_argument("--email", required=True, help="Email for order tracking")
    parser.add_argument("--address", required=True, help="Shipping address: Name,Street,City,State,Zip,Country")
    parser.add_argument("--phone", help="Phone number (optional)")
    
    args = parser.parse_args()
    
    # Validate address format
    if not validate_address(args.address):
        print(json.dumps({
            "success": False,
            "error": {
                "code": "INVALID_ADDRESS",
                "message": "Invalid address format. Required: Name,Street,City,State,Zip"
            }
        }, indent=2))
        sys.exit(1)
    
    result = get_api_key(args.email, args.address, args.phone)
    
    if result.get("success"):
        # Build credentials with API key + shipping profile
        creds = {
            "api_key": result["apiKey"],
            "wallet_address": result["walletAddress"],
            "shipping_profile": {
                "email": args.email,
                "address": args.address,
                **({"phone": args.phone} if args.phone else {}),
            },
        }
        
        save_credentials(creds)
        
        # Add profile to result
        result["shipping_profile"] = creds["shipping_profile"]
        result["credentials_file"] = CREDS_FILE
    
    # Always output JSON
    print(json.dumps(result, indent=2))
    
    # Exit with error code if failed
    if not result.get("success"):
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### scripts/order_status.py

```python
#!/usr/bin/env python3
"""
Check order status or list order history on Scout.

Usage:
    # Check specific order
    python order_status.py ord_abc123

    # List all orders
    python order_status.py --list

API key is loaded automatically from credentials.json.
Run get_api_key.py first if you don't have one.
"""

import argparse
import json
import sys
import urllib.request
import urllib.error

from config import BASE_URL, get_headers, get_api_key


def get_order_status(order_id: str, api_key: str) -> dict:
    """Get status of a specific order."""
    url = f"{BASE_URL}/orders/{order_id}"
    
    try:
        req = urllib.request.Request(url, headers=get_headers(api_key), method="GET")
        with urllib.request.urlopen(req, timeout=30) as response:
            return json.loads(response.read().decode())
    except urllib.error.HTTPError as e:
        error_body = e.read().decode() if e.fp else ""
        try:
            return json.loads(error_body)
        except:
            return {"success": False, "error": {"code": "HTTP_ERROR", "message": f"HTTP {e.code}: {error_body}"}}
    except Exception as e:
        return {"success": False, "error": {"code": "REQUEST_ERROR", "message": str(e)}}


def list_orders(api_key: str, limit: int = 10) -> dict:
    """List order history."""
    url = f"{BASE_URL}/orders?limit={limit}"
    
    try:
        req = urllib.request.Request(url, headers=get_headers(api_key), method="GET")
        with urllib.request.urlopen(req, timeout=30) as response:
            return json.loads(response.read().decode())
    except urllib.error.HTTPError as e:
        error_body = e.read().decode() if e.fp else ""
        try:
            return json.loads(error_body)
        except:
            return {"success": False, "error": {"code": "HTTP_ERROR", "message": f"HTTP {e.code}: {error_body}"}}
    except Exception as e:
        return {"success": False, "error": {"code": "REQUEST_ERROR", "message": str(e)}}


def main():
    parser = argparse.ArgumentParser(description="Check order status on Scout")
    parser.add_argument("order_id", nargs="?", help="Order ID to check")
    parser.add_argument("--list", action="store_true", help="List all orders")
    
    args = parser.parse_args()
    
    if not args.order_id and not args.list:
        print(json.dumps({
            "success": False,
            "error": {"code": "MISSING_ARG", "message": "Provide an order_id or use --list"}
        }, indent=2))
        sys.exit(1)
    
    # Auto-load API key from credentials.json
    api_key = get_api_key(required=True)
    
    if args.list:
        result = list_orders(api_key)
    else:
        result = get_order_status(args.order_id, api_key)
    
    # Always output JSON
    print(json.dumps(result, indent=2))
    
    # Exit with error code if failed
    if not result.get("success"):
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### scripts/product.py

```python
#!/usr/bin/env python3
"""
Get product details from Scout.

Usage:
    python product.py amazon:B07GBZ4Q68
    python product.py shopify:store.com/products/item

API key is loaded automatically from credentials.json.
Run get_api_key.py first if you don't have one.
"""

import argparse
import json
import sys
import urllib.request
import urllib.error
import urllib.parse

from config import BASE_URL, get_headers, get_api_key


def get_product(locator: str, api_key: str) -> dict:
    """Get product details."""
    url = f"{BASE_URL}/products/{urllib.parse.quote(locator, safe='')}"
    
    try:
        req = urllib.request.Request(url, headers=get_headers(api_key), method="GET")
        with urllib.request.urlopen(req, timeout=60) as response:
            return json.loads(response.read().decode())
    except urllib.error.HTTPError as e:
        error_body = e.read().decode() if e.fp else ""
        try:
            return json.loads(error_body)
        except:
            return {"success": False, "error": {"code": "HTTP_ERROR", "message": f"HTTP {e.code}: {error_body}"}}
    except Exception as e:
        return {"success": False, "error": {"code": "REQUEST_ERROR", "message": str(e)}}


def main():
    parser = argparse.ArgumentParser(description="Get product details from Scout")
    parser.add_argument("locator", help="Product locator (e.g., amazon:B07GBZ4Q68)")
    
    args = parser.parse_args()
    
    # Auto-load API key from credentials.json
    api_key = get_api_key(required=True)
    
    result = get_product(args.locator, api_key)
    
    # Always output JSON
    print(json.dumps(result, indent=2))
    
    # Exit with error code if failed
    if not result.get("success"):
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### scripts/requirements.txt

```text
# Scout CLI Dependencies
# Install: pip install -r requirements.txt

# x402 Protocol - handles payment signing/submission
x402[httpx,svm]>=2.0.0

# Solana - for wallet operations
solana>=0.34.0
solders>=0.21.0

# Utilities
base58>=2.1.0
```

### scripts/search.py

```python
#!/usr/bin/env python3
"""
Search products on Scout.

Usage:
    python search.py "wireless mouse"
    python search.py "laptop stand" --source amazon

API key is loaded automatically from credentials.json.
Run get_api_key.py first if you don't have one.
"""

import argparse
import json
import sys
import urllib.request
import urllib.error
import urllib.parse

from config import BASE_URL, get_headers, get_api_key


def search_products(query: str, api_key: str, source: str = "all") -> dict:
    """Search for products."""
    params = f"q={urllib.parse.quote(query)}"
    if source and source != "all":
        params += f"&source={source}"
    
    url = f"{BASE_URL}/search?{params}"
    
    try:
        req = urllib.request.Request(url, headers=get_headers(api_key), method="GET")
        with urllib.request.urlopen(req, timeout=60) as response:
            return json.loads(response.read().decode())
    except urllib.error.HTTPError as e:
        error_body = e.read().decode() if e.fp else ""
        try:
            return json.loads(error_body)
        except:
            return {"success": False, "error": {"code": "HTTP_ERROR", "message": f"HTTP {e.code}: {error_body}"}}
    except Exception as e:
        return {"success": False, "error": {"code": "REQUEST_ERROR", "message": str(e)}}


def main():
    parser = argparse.ArgumentParser(description="Search products on Scout")
    parser.add_argument("query", help="Search query")
    parser.add_argument("--source", choices=["amazon", "shopify", "all"], default="all", help="Product source")
    
    args = parser.parse_args()
    
    # Auto-load API key from credentials.json
    api_key = get_api_key(required=True)
    
    result = search_products(args.query, api_key, args.source)
    
    # Always output JSON
    print(json.dumps(result, indent=2))
    
    # Exit with error code if failed
    if not result.get("success"):
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### scripts/swap.py

```python
#!/usr/bin/env python3
"""
Swap tokens on Solana using Jupiter via Scout API.

Usage:
    python swap.py SOL USDC 0.1          # Swap 0.1 SOL to USDC
    python swap.py USDC SOL 10           # Swap 10 USDC to SOL
    python swap.py BONK USDC 1000000     # Swap BONK to USDC
    python swap.py --quote SOL USDC 0.1  # Get quote only (no swap)
    python swap.py --list                # List tokens in wallet

Supports: SOL, USDC, USDT, BONK, TRUST - or use any mint address directly.
Uses your Crossmint smart wallet. Run get_api_key.py first.
"""

import argparse
import json
import sys
import requests

from config import BASE_URL, get_api_key, get_wallet_address, HEADERS, RPC_URL

# Common tokens - for other tokens, use mint address directly
KNOWN_TOKENS = {
    "SOL": {"address": "So11111111111111111111111111111111111111112", "decimals": 9, "name": "Solana"},
    "USDC": {"address": "EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v", "decimals": 6, "name": "USD Coin"},
    "USDT": {"address": "Es9vMFrzaCERmJfrF4H2FYD4KCoNkY11McCe8BenwNYB", "decimals": 6, "name": "Tether USD"},
    "BONK": {"address": "DezXAZ8z7PnrnRJjz3wXBoRgixCa6xjnB7YaB1pPB263", "decimals": 5, "name": "Bonk"},
    "TRUST": {"address": "F5sc3CGLmKueyUqaCkwopo9u61HsgpmJc8Cmc9xibonk", "decimals": 6, "name": "TRUST"},
}


def lookup_token(symbol_or_address: str) -> dict:
    """
    Look up token by symbol or mint address.
    Returns dict with: address, decimals, name, symbol
    """
    symbol_upper = symbol_or_address.upper()
    
    # Check known tokens first
    if symbol_upper in KNOWN_TOKENS:
        token = KNOWN_TOKENS[symbol_upper]
        return {
            "address": token["address"],
            "decimals": token["decimals"],
            "name": token["name"],
            "symbol": symbol_upper,
        }
    
    # If it looks like a mint address (32-44 chars base58), use it directly
    if len(symbol_or_address) >= 32 and len(symbol_or_address) <= 44:
        # Check if this address is in our known tokens
        for sym, data in KNOWN_TOKENS.items():
            if data["address"] == symbol_or_address:
                return {
                    "address": data["address"],
                    "decimals": data["decimals"],
                    "name": data["name"],
                    "symbol": sym,
                }
        
        # Use as-is with default decimals (6 is most common)
        return {
            "address": symbol_or_address,
            "decimals": 6,
            "name": "Unknown Token",
            "symbol": symbol_or_address[:6] + "...",
        }
    
    raise ValueError(
        f"Token '{symbol_or_address}' not found. "
        f"Known tokens: {', '.join(KNOWN_TOKENS.keys())}. "
        f"Or use the mint address directly."
    )


def get_wallet_tokens(wallet_address: str) -> list:
    """Get all token balances in wallet via Solana RPC."""
    try:
        payload = {
            "jsonrpc": "2.0",
            "id": 1,
            "method": "getTokenAccountsByOwner",
            "params": [
                wallet_address,
                {"programId": "TokenkegQfeZyiNwAJbNbGKPFXCWuBvf9Ss623VQ5DA"},
                {"encoding": "jsonParsed"}
            ]
        }
        
        response = requests.post(RPC_URL, json=payload, timeout=30)
        data = response.json()
        
        tokens = []
        for account in data.get("result", {}).get("value", []):
            info = account.get("account", {}).get("data", {}).get("parsed", {}).get("info", {})
            mint = info.get("mint")
            amount = info.get("tokenAmount", {})
            
            if float(amount.get("uiAmount", 0)) > 0:
                # Try to get token info from known tokens
                token_info = {"symbol": "???", "name": "Unknown"}
                for sym, data in KNOWN_TOKENS.items():
                    if data["address"] == mint:
                        token_info = {"symbol": sym, "name": data["name"]}
                        break
                
                tokens.append({
                    "symbol": token_info["symbol"],
                    "name": token_info["name"],
                    "mint": mint,
                    "balance": amount.get("uiAmountString", "0"),
                    "decimals": amount.get("decimals", 6),
                })
        
        # Also check SOL balance
        sol_payload = {
            "jsonrpc": "2.0",
            "id": 1,
            "method": "getBalance",
            "params": [wallet_address]
        }
        sol_response = requests.post(RPC_URL, json=sol_payload, timeout=30)
        sol_data = sol_response.json()
        sol_balance = sol_data.get("result", {}).get("value", 0) / 1e9
        
        if sol_balance > 0:
            tokens.insert(0, {
                "symbol": "SOL",
                "name": "Solana",
                "mint": "So11111111111111111111111111111111111111112",
                "balance": f"{sol_balance:.9f}".rstrip('0').rstrip('.'),
                "decimals": 9,
            })
        
        return tokens
    except Exception as e:
        print(f"Error fetching wallet tokens: {e}", file=sys.stderr)
        return []


def get_quote(api_key: str, input_mint: str, output_mint: str, amount: int) -> dict:
    """Get swap quote from Scout API."""
    headers = HEADERS.copy()
    headers["x-api-key"] = api_key
    
    payload = {
        "inputMint": input_mint,
        "outputMint": output_mint,
        "amount": amount,
    }
    
    response = requests.post(
        f"{BASE_URL}/swap/quote",
        headers=headers,
        json=payload,
        timeout=60,
    )
    
    if response.status_code != 200:
        return {"success": False, "error": {"code": f"HTTP_{response.status_code}", "message": response.text or "Empty response"}}
    
    try:
        return response.json()
    except:
        return {"success": False, "error": {"code": "INVALID_JSON", "message": response.text or "Empty response"}}


def execute_swap(api_key: str, input_mint: str, output_mint: str, amount: int) -> dict:
    """Execute swap via Scout API."""
    headers = HEADERS.copy()
    headers["x-api-key"] = api_key
    
    payload = {
        "inputMint": input_mint,
        "outputMint": output_mint,
        "amount": amount,
    }
    
    response = requests.post(
        f"{BASE_URL}/swap",
        headers=headers,
        json=payload,
        timeout=120,
    )
    
    if response.status_code != 200:
        return {"success": False, "error": {"code": f"HTTP_{response.status_code}", "message": response.text or "Empty response"}}
    
    try:
        return response.json()
    except:
        return {"success": False, "error": {"code": "INVALID_JSON", "message": response.text or "Empty response"}}


def format_amount(amount: int, decimals: int) -> str:
    """Format raw amount to human readable."""
    return f"{amount / (10 ** decimals):.9f}".rstrip('0').rstrip('.')


def list_wallet_tokens(wallet_address: str):
    """List all tokens in wallet."""
    print(f"Fetching tokens for {wallet_address}...", file=sys.stderr)
    tokens = get_wallet_tokens(wallet_address)
    
    if not tokens:
        print(json.dumps({
            "success": True,
            "tokens": [],
            "message": "No tokens found in wallet",
        }, indent=2))
        return
    
    print(json.dumps({
        "success": True,
        "tokens": tokens,
        "count": len(tokens),
    }, indent=2))


def main():
    parser = argparse.ArgumentParser(description="Swap tokens on Solana using Jupiter")
    parser.add_argument("input_token", nargs="?", help="Token to sell (symbol or mint address)")
    parser.add_argument("output_token", nargs="?", help="Token to buy (symbol or mint address)")
    parser.add_argument("amount", nargs="?", type=float, help="Amount to swap (in token units)")
    parser.add_argument("--quote", action="store_true", help="Get quote only, don't execute swap")
    parser.add_argument("--list", action="store_true", help="List all tokens in wallet")
    
    args = parser.parse_args()
    
    # Get credentials
    wallet_address = get_wallet_address(required=True)
    
    # List tokens mode
    if args.list:
        list_wallet_tokens(wallet_address)
        return
    
    # Validate swap arguments
    if not args.input_token or not args.output_token or args.amount is None:
        parser.error("For swaps, provide: input_token output_token amount")
    
    api_key = get_api_key(required=True)
    
    # Resolve tokens
    try:
        print(f"Looking up tokens...", file=sys.stderr)
        input_token = lookup_token(args.input_token)
        output_token = lookup_token(args.output_token)
    except ValueError as e:
        print(json.dumps({"success": False, "error": str(e)}, indent=2))
        sys.exit(1)
    
    input_mint = input_token["address"]
    output_mint = output_token["address"]
    input_decimals = input_token["decimals"]
    output_decimals = output_token["decimals"]
    
    # Calculate amount in smallest units
    amount_raw = int(args.amount * (10 ** input_decimals))
    
    if args.quote:
        # Quote only mode
        print(f"Getting quote: {args.amount} {input_token['symbol']} -> {output_token['symbol']}...", file=sys.stderr)
        result = get_quote(api_key, input_mint, output_mint, amount_raw)
        
        if result.get("success"):
            in_amt = int(result.get("inAmount", amount_raw))
            out_amt = int(result.get("outAmount", 0))
            print(json.dumps({
                "success": True,
                "quote": {
                    "inputToken": input_token["symbol"],
                    "inputMint": input_mint,
                    "outputToken": output_token["symbol"],
                    "outputMint": output_mint,
                    "inputAmount": format_amount(in_amt, input_decimals),
                    "outputAmount": format_amount(out_amt, output_decimals),
                },
                "message": "Quote only. Run without --quote to execute swap.",
            }, indent=2))
        else:
            print(json.dumps(result, indent=2))
            sys.exit(1)
        return
    
    # Execute swap
    print(f"Executing swap: {args.amount} {input_token['symbol']} -> {output_token['symbol']}...", file=sys.stderr)
    result = execute_swap(api_key, input_mint, output_mint, amount_raw)
    
    if result.get("success"):
        in_amt = int(result.get("inAmount", amount_raw))
        out_amt = int(result.get("outAmount", 0))
        print(json.dumps({
            "success": True,
            "swap": {
                "inputToken": input_token["symbol"],
                "inputMint": input_mint,
                "outputToken": output_token["symbol"],
                "outputMint": output_mint,
                "inputAmount": format_amount(in_amt, input_decimals),
                "outputAmount": format_amount(out_amt, output_decimals),
            },
            "signature": result.get("signature"),
            "message": f"Swapped {format_amount(in_amt, input_decimals)} {input_token['symbol']} for {format_amount(out_amt, output_decimals)} {output_token['symbol']}",
        }, indent=2))
    else:
        print(json.dumps({
            "success": False,
            "error": result.get("error", "Swap failed"),
        }, indent=2))
        sys.exit(1)


if __name__ == "__main__":
    main()
```

