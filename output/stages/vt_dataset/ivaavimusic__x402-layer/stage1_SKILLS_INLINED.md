---
name: x402-layer
version: 1.1.3
description: |
  This skill should be used when the user asks to "create x402 endpoint",
  "deploy monetized API", "pay for API with USDC", "check x402 credits",
  "consume API credits", "list endpoint on marketplace", "buy API credits",
  "topup endpoint", "browse x402 marketplace", use "Coinbase Agentic Wallet
  (AWAL)", or manage x402 Singularity Layer operations on Base or Solana networks.
homepage: https://studio.x402layer.cc/docs/agentic-access/openclaw-skill
metadata:
  clawdbot:
    emoji: "⚡"
    homepage: https://studio.x402layer.cc
    os:
      - linux
      - darwin
    requires:
      bins:
        - python3
      env:
        # Core credentials (required for payments)
        - WALLET_ADDRESS
        - PRIVATE_KEY
        # Solana payments (required for Solana network)
        - SOLANA_SECRET_KEY
        # Provider operations (required for endpoint management)
        - X_API_KEY
        - API_KEY
        # AWAL mode (optional - for Coinbase Agentic Wallet)
        - X402_USE_AWAL
        - X402_AUTH_MODE
        - X402_PREFER_NETWORK
        - AWAL_PACKAGE
        - AWAL_BIN
        - AWAL_FORCE_NPX
allowed-tools:
  - Read
  - Write
  - Edit
  - Bash
  - WebFetch
---


# x402 Singularity Layer

x402 is a **Web3 payment layer** enabling AI agents to:
- 💰 **Pay** for API access using USDC
- 🚀 **Deploy** monetized endpoints
- 🔍 **Discover** services via marketplace
- 📊 **Manage** endpoints and credits

**Networks:** Base (EVM) • Solana  
**Currency:** USDC  
**Protocol:** HTTP 402 Payment Required

---

## Quick Start

### 1. Install Dependencies
```bash
pip install -r {baseDir}/requirements.txt
```

### 2. Set Up Wallet (Choose One Mode)

#### Option A: Private Keys (existing mode)
```bash
# For Base (EVM)
export PRIVATE_KEY="0x..."
export WALLET_ADDRESS="0x..."

# For Solana (optional)
export SOLANA_SECRET_KEY="[1,2,3,...]"  # JSON array
```

#### Option B: Coinbase Agentic Wallet (AWAL)

For Base payments without exposing private keys, use Coinbase Agentic Wallet:

```bash
# First, install and set up AWAL (one-time setup)
npx skills add coinbase/agentic-wallet-skills

# Then enable AWAL mode for this skill
export X402_USE_AWAL=1
```

> **Note**: See [Coinbase AWAL docs](https://docs.cdp.coinbase.com/agentic-wallet/welcome) for full setup instructions. You'll need to authenticate and fund your AWAL wallet with USDC on Base.

Once AWAL is configured, all Base payment scripts will automatically use it instead of PRIVATE_KEY.

---

## ⚠️ Security Notice

> **IMPORTANT**: This skill handles private keys for signing blockchain transactions.
>
> - **Never use your primary custody wallet** - Create a dedicated wallet with limited funds
> - **Private keys are used locally only** - They sign transactions locally and are never transmitted
> - **Signed payloads are sent to api.x402layer.cc** - Payment signatures and wallet addresses are transmitted to settle payments
> - **For testing**: Use a throwaway wallet with minimal USDC ($1-5 is enough for testing)
> - **API Keys**: When you create an endpoint, store the returned API key securely
> - **Review the code**: All scripts are auditable in the `scripts/` directory

---

## Scripts Overview

### 🛒 CONSUMER MODE (Buying Services)

| Script | Purpose |
|--------|---------|
| `pay_base.py` | Pay for endpoint on Base network |
| `pay_solana.py` | Pay for endpoint on Solana network |
| `consume_credits.py` | Use pre-purchased credits (fast) |
| `consume_product.py` | Purchase digital products (files) |
| `awal_cli.py` | Run Coinbase Agentic Wallet CLI commands (auth, bazaar, pay, discover) |
| `check_credits.py` | Check your credit balance |
| `recharge_credits.py` | Buy credit packs for an endpoint |
| `discover_marketplace.py` | Browse available services |

### 🏭 PROVIDER MODE (Selling Services)

| Script | Purpose |
|--------|---------|
| `create_endpoint.py` | Deploy new monetized endpoint ($1) |
| `manage_endpoint.py` | View/update your endpoints |
| `topup_endpoint.py` | Recharge YOUR endpoint with credits |
| `list_on_marketplace.py` | Update marketplace listing |

---

## Security: API Key Verification

> [!IMPORTANT]
> When you create an endpoint, x402 acts as a proxy to your origin server. You MUST verify that requests are coming from x402.

1. **Get your API Key**: Returned when you run `create_endpoint.py`.
2. **Verify Headers**: Your origin server MUST check for this header in every request:
   ```http
   x-api-key: <YOUR_API_KEY>
   ```
   If the header is missing or incorrect, reject the request (401 Unauthorized).

---

## Credit System: How It Works

> [!WARNING]
> **Credits are NOT test credits!** They are consumed with every API request.

### Flow

```
User pays $0.01 → Your wallet receives payment → 1 credit deducted from your endpoint
```

### Economics

| Item | Value |
|------|-------|
| **Creation cost** | $1 (one-time) |
| **Starting credits** | 4,000 credits |
| **Recharge rate** | 500 credits per $1 |
| **Consumption** | 1 credit per API request |
| **Your earnings** | Whatever price you set per call |

### Example

1. **Create endpoint**: Pay $1, get 4,000 credits
2. **Set price**: $0.01 per call
3. **User calls your API 1,000 times**: You earn $10, 1,000 credits deducted
4. **Remaining**: 19,000 credits + $10 profit
5. **Credits run low?** Recharge with `topup_endpoint.py`

### What Happens When Credits = 0?

Your endpoint **stops working** and returns an error. Users cannot access it until you recharge.

---

## Consumer Flows

### A. Pay-Per-Request (Recommended)

```bash
# Pay with Base (EVM) - 100% reliable
python {baseDir}/scripts/pay_base.py https://api.x402layer.cc/e/weather-data

# Pay with Solana - includes retry logic
python {baseDir}/scripts/pay_solana.py https://api.x402layer.cc/e/weather-data

# Pay with Coinbase Agentic Wallet (AWAL)
python {baseDir}/scripts/awal_cli.py pay-url https://api.x402layer.cc/e/weather-data
```

### B. Credit-Based Access (Fastest)

Pre-purchase credits for instant access without blockchain latency:

```bash
# Check your balance
python {baseDir}/scripts/check_credits.py weather-data

# Buy credits (consumer purchasing credits)
python {baseDir}/scripts/recharge_credits.py weather-data pack_100

# Use credits for instant access
python {baseDir}/scripts/consume_credits.py https://api.x402layer.cc/e/weather-data
```

### C. Discover Services

```bash
# Browse all services
python {baseDir}/scripts/discover_marketplace.py

# Search by keyword
python {baseDir}/scripts/discover_marketplace.py search weather

# AWAL bazaar discovery
python {baseDir}/scripts/awal_cli.py run bazaar list
```

---

## Provider Flows

### A. Create Endpoint ($1 one-time)

Deploy your own monetized API:

**Basic (not listed on marketplace):**
```bash
python {baseDir}/scripts/create_endpoint.py my-api "My AI Service" https://api.example.com 0.01 --no-list
```

**With marketplace listing (recommended):**
```bash
python {baseDir}/scripts/create_endpoint.py my-api "My AI Service" https://api.example.com 0.01 \
    --category ai \
    --description "AI-powered data analysis API" \
    --logo https://example.com/logo.png \
    --banner https://example.com/banner.jpg
```

**Available categories:** `ai`, `data`, `finance`, `utility`, `social`, `gaming`

> **Note**: Save the `API Key` from the output and use it to secure your origin server.

> ⚠️ **IMPORTANT - How Credits Work:**
> - **Cost:** $1 one-time, includes **4,000 credits** (NOT test credits!)
> - **Consumption:** 1 credit is deducted for **each API request** to your endpoint
> - **When credits reach 0:** Your endpoint **stops working** until you recharge
> - **Recharge:** Use `topup_endpoint.py` to add more credits ($1 = 500 credits)
> - **Users pay YOU:** Each user payment goes to your wallet, then 1 credit is used

Includes 4,000 starting credits.

### B. Manage Your Endpoint

```bash
# List your endpoints
python {baseDir}/scripts/manage_endpoint.py list

# View stats
python {baseDir}/scripts/manage_endpoint.py stats my-api

# Update price
python {baseDir}/scripts/manage_endpoint.py update my-api --price 0.02
```

### C. Recharge Your Endpoint (Required to Keep It Working)

**Your endpoint consumes 1 credit per request.** When credits run out, it stops working. Recharge to keep it active:

```bash
# Add $10 worth of credits (5,000 credits at 500 credits/$1)
python {baseDir}/scripts/topup_endpoint.py my-api 10

# Check remaining credits first
python {baseDir}/scripts/manage_endpoint.py stats my-api
```

> ⚠️ **Remember:** `topup_endpoint.py` is for **providers** to recharge THEIR endpoint.
> `recharge_credits.py` is for **consumers** to buy credits at someone else's endpoint.

### D. Marketplace Listing Management

Marketplace listing can be done **during creation** OR **separately afterward**:

**Option 1: During Creation** (Recommended)
```bash
python {baseDir}/scripts/create_endpoint.py my-api "My API" https://api.example.com 0.01 \
    --category ai \
    --description "AI-powered analysis" \
    --logo https://example.com/logo.png \
    --banner https://example.com/banner.jpg
```

**Option 2: After Creation** (Update or List Later)
```bash
# List or update marketplace listing
python {baseDir}/scripts/list_on_marketplace.py my-api \
    --category ai \
    --description "AI-powered analysis" \
    --logo https://example.com/logo.png \
    --banner https://example.com/banner.jpg

# Unlist from marketplace
python {baseDir}/scripts/list_on_marketplace.py my-api --unlist
```

> **Tip:** Use `list_on_marketplace.py` to update your listing anytime - change category, description, or images without recreating the endpoint.

---

## Payment Technical Details

### Base (EVM) - EIP-712 Signatures

Uses USDC `TransferWithAuthorization` (EIP-3009):
- Gasless for payer
- Facilitator settles on-chain
- 100% reliable

### Solana - Versioned Transactions

Uses `VersionedTransaction` with `MessageV0`:
- Facilitator pays gas (from `extra.feePayer`)
- SPL Token `TransferChecked` instruction
- ~75% success rate (retry logic included)

---

## Environment Reference

| Variable | Required For | Description |
|----------|--------------|-------------|
| `PRIVATE_KEY` | Base payments (private-key mode) | EVM private key (0x...) |
| `WALLET_ADDRESS` | All operations | Your wallet address |
| `SOLANA_SECRET_KEY` | Solana payments | JSON array of bytes |
| `X402_USE_AWAL` | AWAL mode | Set `1` to enable Coinbase Agentic Wallet for Base |
| `X402_AUTH_MODE` | Auth selection (optional) | `auto`, `private-key`, or `awal` (default: auto) |
| `X402_PREFER_NETWORK` | Network selection (optional) | `base` or `solana` (default: base) |
| `AWAL_PACKAGE` | AWAL mode (optional) | NPM package/version for AWAL CLI (default: `awal@1.0.0`) |
| `AWAL_BIN` | AWAL mode (optional) | Preinstalled `awal` binary path/name |
| `AWAL_FORCE_NPX` | AWAL mode (optional) | Set `1` to force npx even when `awal` binary exists |

---

## API Base URL

- **Endpoints:** `https://api.x402layer.cc/e/{slug}`
- **Marketplace:** `https://api.x402layer.cc/api/marketplace`
- **Credits:** `https://api.x402layer.cc/api/credits/*`
- **Agent API:** `https://api.x402layer.cc/agent/*`

---

## Resources

- 📖 **Documentation:** [studio.x402layer.cc/docs/agentic-access/openclaw-skill](https://studio.x402layer.cc/docs/agentic-access/openclaw-skill)
- 💻 **GitHub Docs:** [github.com/ivaavimusic/SGL_DOCS_2025](https://github.com/ivaavimusic/SGL_DOCS_2025)
- 🐦 **OpenClaw:** [x.com/openclaw](https://x.com/openclaw)
- 🌐 **x402 Studio:** [studio.x402layer.cc](https://studio.x402layer.cc)

---

## Known Issues

⚠️ **Solana payments** have ~75% success rate due to facilitator-side fee payer infrastructure issue. Retry logic is included in `pay_solana.py`. **Base (EVM) payments are 100% reliable** and recommended for production.

## [Additional Markdown]

### SETUP_AWAL.md

# Setup Guide: Coinbase Agentic Wallet (AWAL) CLI

To use the `x402-layer` skill with Coinbase Agentic Wallet (AWAL) for Base payments, you need to install the `awal` CLI tool.

## Prerequisites

- Node.js (version 18+ recommended)
- NPM or Yarn

## Option 1: Global Installation (Recommended)

Installing globally allows you to run `awal` commands directly from any directory.

```bash
npm install -g awal
```

Verify installation:
```bash
awal --version
```

## Option 2: Using NPX (No Installation Required)

You can run commands without installing `awal` globally by prefixing with `npx`.

```bash
npx awal --version
```

## Authentication

1.  **Login**: Start the authentication process. You will receive an email with an OTP.
    ```bash
    # If installed globally:
    awal auth login your-email@example.com

    # If using npx:
    npx awal auth login your-email@example.com
    ```

2.  **Verify**: Check your email for the OTP and complete the login.
    ```bash
    # Replace <flow-id> and <otp-code> with values from the login step and email.
    awal auth verify <flow-id> <otp-code>
    ```

3.  **Check Status**: Confirm you are logged in.
    ```bash
    awal status
    ```

## Configuration for x402-layer

Once setup, ensure you export the necessary environment variable to enable AWAL mode in the scripts:

```bash
export X402_USE_AWAL=1
```

### references/agentic-endpoints.md

# Agentic Endpoint Creation

Deploy your own monetized API endpoints programmatically.

## Endpoint
POST https://api.x402layer.cc/agent/endpoints

## Pricing
Create: $1 (4,000 credits included)
Top-up: $1 = 500 credits

## Create Flow
1. POST with endpoint config (name, slug, origin_url, chain)
2. Get 402 challenge
3. Sign with EIP-712
4. Send X-Payment header
5. Receive gateway URL and API key

## Top-Up
PUT /agent/endpoints/<slug> with topup_amount

## Check Status
GET /agent/endpoints/<slug> with x-api-key header


### references/credit-based.md

# Credit-Based Access

For high-frequency or latency-sensitive API calls. Pre-purchase credits, consume instantly.

## Why Use Credits?

- Zero latency (no blockchain wait)
- Zero gas fees per request
- Simple header-based access

## Usage

### Check Balance
```bash
curl "https://api.x402layer.cc/api/credits/balance?endpoint=<slug>" \
  -H "x-wallet-address: 0xYourWallet..."
```

### Consume Endpoint
```bash
curl "https://api.x402layer.cc/e/<slug>" \
  -H "x-wallet-address: 0xYourWallet..." \
  -H "Content-Type: application/json" \
  -d "{\"prompt\": \"your request\"}"
```

### Insufficient Credits Response
When out of credits, you get a 402 with purchase options:

```json
{
  "error": "Insufficient credits",
  "current_balance": 0,
  "purchase_url": "https://studio.x402layer.cc/pay/credits/<slug>",
  "credit_package": {"size": 69, "price": 0.01},
  "accepts": [...]
}
```

## Purchasing Credits

Use the standard 402 flow on the `purchase_url`:

1. GET the purchase URL
2. Parse 402 challenge  
3. Sign EIP-712 payment
4. Send with X-Payment header
5. Credits added to wallet

## Example Python

```python
import requests

def call_with_credits(url, wallet, data):
    resp = requests.post(url, 
        json=data,
        headers={"x-wallet-address": wallet})
    
    if resp.status_code == 402:
        print("Need credits!", resp.json()["purchase_url"])
        return None
    
    return resp.json()
```

## Scripts

- `check_credits.py` - Query balance
- `consume_with_credits.py` - Use credits
- `recharge_credits.py` - Top up via payment


### references/marketplace.md

# Marketplace Discovery

Browse, search, and consume x402 marketplace services.

## Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/marketplace` | GET | List all public listings |
| `/api/marketplace/search?q=<term>` | GET | Search by keyword |
| `/api/marketplace/featured` | GET | Featured listings |
| `/api/marketplace/<slug>` | GET | Single endpoint details |
| `/api/marketplace/list` | POST | List endpoint (provider) |
| `/api/marketplace/unlist` | POST | Remove from marketplace |

## Categories
`ai`, `data`, `finance`, `utility`, `social`, `gaming`

## Example: Browse All

```bash
python discover_marketplace.py
```

## Example: Consume Found Service

```bash
# Get details for an endpoint
python discover_marketplace.py details weather-api

# Pay and consume
python pay_base.py https://api.x402layer.cc/e/weather-api
```

## Scripts

- `discover_marketplace.py` - Browse/search marketplace
- `list_on_marketplace.py` - List/unlist your endpoint

### references/pay-per-request.md

# Pay-Per-Request (Direct Mode)

Pay-Per-Request uses the HTTP 402 Payment Required status code to negotiate payment for each individual API call.

## Critical: EIP-712 Signatures

**x402 uses EIP-712 typed data signatures, NOT raw ERC20 transfers.**

The facilitator validates and broadcasts the payment. You only need to sign a permit.

## Coinbase Agentic Wallet (AWAL) Shortcut

If you do not want local private-key signing, use AWAL:

```bash
python {baseDir}/scripts/awal_cli.py run auth login agent@example.com
python {baseDir}/scripts/awal_cli.py run auth verify <flow_id> <otp>
python {baseDir}/scripts/awal_cli.py pay-url https://api.x402layer.cc/e/my-endpoint
```

---

## Interaction Cycle

### 1. Naïve Request

```bash
curl https://api.x402layer.cc/e/my-endpoint
```

### 2. Parse 402 Challenge

```json
{
  "x402Version": 1,
  "accepts": [
    {
      "scheme": "exact",
      "network": "base",
      "maxAmountRequired": "10000",
      "payTo": "0xCD95802A4aBddD75A5750DD2d6935007eF268275",
      "asset": "eip155:8453/erc20:0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913",
      "extra": {
        "name": "USD Coin",
        "version": "2"
      }
    },
    {
      "scheme": "exact",
      "network": "solana",
      "maxAmountRequired": "10000",
      "payTo": "3rcdSzTam4h5e6UN2USv5L2t9R4Ah466B4mHgxRVEqCx",
      "asset": "EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v",
      "extra": {
        "feePayer": "BENrLoUbndxoNMUS5JXApGMtNykLjFXXixMtpDwDR9SP"
      }
    }
  ]
}
```

### 3. Sign Payment (EIP-712)

```python
import os
import time
import json
import base64
from eth_account import Account
from eth_account.messages import encode_typed_data

def sign_x402_payment(challenge, wallet_address, private_key):
    """Sign x402 payment using EIP-712 (NOT raw ERC20 transfer)"""
    
    # Find Base option
    base_option = next((a for a in challenge["accepts"] if a["network"] == "base"), None)
    if not base_option:
        raise ValueError("No Base payment option")
    
    # Domain from extra field
    extra = base_option.get("extra", {})
    domain = {
        "name": extra.get("name", "USD Coin"),
        "version": extra.get("version", "2"),
        "chainId": 8453,
        "verifyingContract": "0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913"
    }
    
    # EIP-712 types for TransferWithAuthorization
    types = {
        "TransferWithAuthorization": [
            {"name": "from", "type": "address"},
            {"name": "to", "type": "address"},
            {"name": "value", "type": "uint256"},
            {"name": "validAfter", "type": "uint256"},
            {"name": "validBefore", "type": "uint256"},
            {"name": "nonce", "type": "bytes32"},
        ]
    }
    
    # Message data
    nonce = os.urandom(32)
    message = {
        "from": wallet_address,
        "to": base_option["payTo"],
        "value": int(base_option["maxAmountRequired"]),
        "validAfter": 0,
        "validBefore": int(time.time()) + 3600,
        "nonce": nonce,
    }
    
    # Sign
    encoded = encode_typed_data(domain, types, message)
    signed = Account.sign_message(encoded, private_key)
    
    # Build X-Payment payload
    payment_obj = {
        "x402Version": 1,
        "scheme": "exact",
        "network": "base",
        "payload": {
            "signature": signed.signature.hex(),
            "from": wallet_address,
            "to": base_option["payTo"],
            "value": str(message["value"]),
            "validAfter": str(message["validAfter"]),
            "validBefore": str(message["validBefore"]),
            "nonce": "0x" + nonce.hex(),
        }
    }
    
    return base64.b64encode(json.dumps(payment_obj).encode()).decode()
```

### 4. Authorized Request

```python
import requests

x_payment = sign_x402_payment(challenge, wallet, key)
response = requests.get(url, headers={"X-Payment": x_payment})
print(response.json())
```

---

## Free Endpoints (maxAmountRequired = "0")

Even if amount is 0, you MUST still send a signed payload. This authenticates the caller.

---

## Solana Payments

Solana uses SPL Token transfers (not EIP-712). The transaction must include the `feePayer` from challenge.

```python
from solders.keypair import Keypair
from solders.transaction import Transaction
from solders.pubkey import Pubkey
from spl.token.instructions import transfer_checked
import base64

# Build SPL transfer transaction
# Include feePayer from challenge extra
# Serialize and base64 encode
```

---

## Common Errors

| Error | Cause | Fix |
|-------|-------|-----|
| "Invalid signature" | Using raw transfer() | Use EIP-712 signing |
| "Nonce already used" | Replay attack | Generate fresh random nonce |
| "validBefore expired" | Timeout | Set validBefore = now + 3600 |
| "Wrong domain" | Bad name/version | Use "USD Coin" v2 for Base USDC |

### references/payment-signing.md

# Payment Signing Reference

## Critical Understanding

x402 uses EIP-712 typed data signatures for TransferWithAuthorization. The facilitator verifies signatures and settles the payment.

## Base (EVM) - EIP-712 Signing

### Domain (Base USDC)
```python
domain = {
    "name": "USD Coin",
    "version": "2",
    "chainId": 8453,
    "verifyingContract": "0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913"
}
```

### Types
```python
types = {
    "TransferWithAuthorization": [
        {"name": "from", "type": "address"},
        {"name": "to", "type": "address"},
        {"name": "value", "type": "uint256"},
        {"name": "validAfter", "type": "uint256"},
        {"name": "validBefore", "type": "uint256"},
        {"name": "nonce", "type": "bytes32"},
    ]
}
```

### Signing
```python
from eth_account import Account
from eth_account.messages import encode_typed_data
import os, time

message = {
    "from": wallet,
    "to": challenge["payTo"],
    "value": int(challenge["maxAmountRequired"]),
    "validAfter": 0,
    "validBefore": int(time.time()) + 3600,
    "nonce": os.urandom(32),
}

encoded = encode_typed_data(domain, types, message)
signed = Account.sign_message(encoded, private_key)
```

## Solana - SPL Transfer

Solana uses SPL Token transfers with base64 encoding.

## Coinbase Agentic Wallet (AWAL) Mode

You can avoid direct key management by using AWAL:

```bash
python {baseDir}/scripts/awal_cli.py run auth login agent@example.com
python {baseDir}/scripts/awal_cli.py run auth verify <flow_id> <otp>
python {baseDir}/scripts/awal_cli.py pay-url https://api.x402layer.cc/e/weather-data
```

AWAL package version can be pinned:

```bash
export AWAL_PACKAGE="awal@1.0.0"
```

## X-Payment Header Format

Base64 encode the payment JSON:
```python
import json, base64
x_payment = base64.b64encode(json.dumps(payload).encode()).decode()
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivaavimusic",
  "slug": "x402-layer",
  "displayName": "x402 Singularity Layer",
  "latest": {
    "version": "1.1.3",
    "publishedAt": 1771962136752,
    "commit": "https://github.com/openclaw/skills/commit/b44a62a37abe0642acee90c311876d5a9c7d4f8c"
  },
  "history": [
    {
      "version": "1.1.2",
      "publishedAt": 1771143071918,
      "commit": "https://github.com/openclaw/skills/commit/af1c9c601f6f06ab1dd91ecf00a556119c13f0aa"
    },
    {
      "version": "1.1.1",
      "publishedAt": 1771097168959,
      "commit": "https://github.com/openclaw/skills/commit/c1a11f7d27f1d0ad48b485203636a7feaf79d600"
    },
    {
      "version": "1.0.1",
      "publishedAt": 1769772508801,
      "commit": "https://github.com/clawdbot/skills/commit/13d6fa2f7dc652ac7459c2ce70ee6a941675cb6e"
    }
  ]
}
```

### requirements.txt

```text
# x402 Layer - Python Dependencies
# Install: pip install -r requirements.txt

# EVM/Base payments - Required for EIP-712 signing
eth-account>=0.10.0
web3>=6.0.0

# HTTP requests
requests>=2.28.0

# Environment variables
python-dotenv>=1.0.0

# Solana payments - Optional, only needed for Solana network
# Uncomment if using Solana:
# solders>=0.20.0
# solana>=0.30.0
```

### scripts/awal_bridge.py

```python
#!/usr/bin/env python3
"""
Helpers for invoking Coinbase Agentic Wallet CLI (AWAL) from x402 scripts.
"""

import json
import os
import re
import shutil
import subprocess
from typing import Any, Dict, List, Optional, Tuple
from urllib.parse import urlparse

DEFAULT_AWAL_PACKAGE = "awal@1.0.0"

# Shell metacharacters to reject for security
_SHELL_DANGEROUS_CHARS = set(';&|`$()<>!\n\r')


def _validate_safe_string(value: str) -> str:
    """Validate string doesn't contain shell metacharacters."""
    if not isinstance(value, str):
        return value
    for char in _SHELL_DANGEROUS_CHARS:
        if char in value:
            raise ValueError(f"Unsafe character detected in input")
    return value


def build_awal_command(args: List[str]) -> List[str]:
    explicit_bin = os.getenv("AWAL_BIN", "").strip()
    if explicit_bin:
        return [explicit_bin, *args]

    local_awal = shutil.which("awal")
    if local_awal and os.getenv("AWAL_FORCE_NPX", "").strip() != "1":
        return [local_awal, *args]

    package = os.getenv("AWAL_PACKAGE", DEFAULT_AWAL_PACKAGE).strip() or DEFAULT_AWAL_PACKAGE
    return ["npx", "-y", package, *args]


def run_awal(args: List[str], timeout: int = 180) -> Dict[str, Any]:
    # Validate all string arguments for security
    for arg in args:
        if isinstance(arg, str):
            _validate_safe_string(arg)

    cmd = build_awal_command(args)
    proc = subprocess.run(cmd, text=True, capture_output=True, timeout=timeout)
    return {
        "ok": proc.returncode == 0,
        "code": proc.returncode,
        "stdout": proc.stdout or "",
        "stderr": proc.stderr or "",
        "command": cmd,
    }


def _extract_json(text: str) -> Optional[Any]:
    raw = (text or "").strip()
    if not raw:
        return None

    try:
        return json.loads(raw)
    except Exception:
        pass

    lines = raw.splitlines()
    for i in range(len(lines) - 1, -1, -1):
        candidate = "\n".join(lines[i:]).strip()
        if not candidate:
            continue
        if candidate[0] not in "[{":
            continue
        try:
            return json.loads(candidate)
        except Exception:
            continue
    return None


def _split_url(url: str) -> Tuple[str, str]:
    parsed = urlparse(url)
    if not parsed.scheme or not parsed.netloc:
        raise ValueError("URL must include scheme and host (e.g. https://api.x402layer.cc/e/gifu)")
    base_url = f"{parsed.scheme}://{parsed.netloc}"
    path = parsed.path or "/"
    if parsed.query:
        path = f"{path}?{parsed.query}"
    return base_url, path


def get_awal_evm_address(required: bool = True) -> Optional[str]:
    result = run_awal(["address"])
    combined = f"{result['stdout']}\n{result['stderr']}"

    match = re.search(r"0x[a-fA-F0-9]{40}", combined)
    if match:
        return match.group(0)

    if required:
        if result["ok"]:
            raise ValueError("Could not parse wallet address from AWAL output")
        raise ValueError((result["stderr"] or result["stdout"] or "AWAL address failed").strip())
    return None


def awal_pay_url(
    url: str,
    method: str = "GET",
    data: Optional[Dict[str, Any]] = None,
    query: Optional[Dict[str, Any]] = None,
    headers: Optional[Dict[str, Any]] = None,
    max_amount: Optional[int] = None,
) -> Dict[str, Any]:
    # AWAL x402 pay expects the full URL, not split
    args: List[str] = ["x402", "pay", url]
    if method and method.upper() != "GET":
        args += ["-X", method.upper()]
    if data is not None:
        args += ["-d", json.dumps(data)]
    if query is not None:
        args += ["-q", json.dumps(query)]
    # NOTE: AWAL x402 pay supports --headers flag for custom headers
    if headers is not None:
        args += ["-h", json.dumps(headers)]
    if max_amount is not None:
        args += ["--max-amount", str(max_amount)]

    result = run_awal(args)
    parsed = _extract_json(result["stdout"])

    if result["ok"]:
        if isinstance(parsed, dict):
            return parsed
        if parsed is not None:
            return {"result": parsed}
        output = (result["stdout"] or "").strip()
        return {"success": True, "output": output}

    err = (result["stderr"] or result["stdout"] or f"AWAL command failed ({result['code']})").strip()
    return {"error": err, "output": (result["stdout"] or "").strip()}
```

### scripts/awal_cli.py

```python
#!/usr/bin/env python3
"""
Thin AWAL CLI wrapper for x402-layer agents.

This wrapper keeps x402-layer Python-first workflows while allowing agents to
use Coinbase Agentic Wallet (AWAL) commands without embedding secrets.
"""

import argparse
import os
import shutil
import subprocess
import sys
from typing import List, Tuple
from urllib.parse import urlparse


DEFAULT_AWAL_PACKAGE = "awal@1.0.0"


def _build_awal_command(args: List[str]) -> List[str]:
    explicit_bin = os.getenv("AWAL_BIN", "").strip()
    if explicit_bin:
        return [explicit_bin, *args]

    local_awal = shutil.which("awal")
    if local_awal and os.getenv("AWAL_FORCE_NPX", "").strip() != "1":
        return [local_awal, *args]

    package = os.getenv("AWAL_PACKAGE", DEFAULT_AWAL_PACKAGE).strip() or DEFAULT_AWAL_PACKAGE
    return ["npx", "-y", package, *args]


def _run_awal(args: List[str]) -> int:
    cmd = _build_awal_command(args)
    process = subprocess.run(cmd, text=True, capture_output=True)
    if process.stdout:
        print(process.stdout, end="")
    if process.stderr:
        print(process.stderr, end="", file=sys.stderr)
    return process.returncode


def _split_url(url: str) -> Tuple[str, str]:
    parsed = urlparse(url)
    if not parsed.scheme or not parsed.netloc:
        raise ValueError("URL must include scheme and host (e.g. https://api.x402layer.cc/e/gifu)")
    base_url = f"{parsed.scheme}://{parsed.netloc}"
    path = parsed.path or "/"
    if parsed.query:
        path = f"{path}?{parsed.query}"
    return base_url, path


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Run Coinbase AWAL commands from x402-layer skill",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python awal_cli.py run status
  python awal_cli.py run auth login agent@example.com
  python awal_cli.py run auth verify <flow_id> <otp>
  python awal_cli.py run balance
  python awal_cli.py run bazaar list

  # Convenience helpers for full URLs (AWAL v1 pay/discover expects base + path)
  python awal_cli.py pay-url https://api.x402layer.cc/e/gifu
  python awal_cli.py discover-url https://api.x402layer.cc/e/gifu?action=purchase

Notes:
  - Wrapper uses AWAL_BIN first, then local `awal` binary in PATH, then npx fallback.
  - Default package is AWAL v1.0.0 for reliability in current npm ecosystem.
  - Override with AWAL_PACKAGE, e.g.:
      export AWAL_PACKAGE=awal@latest
""",
    )

    sub = parser.add_subparsers(dest="command", required=True)

    run_parser = sub.add_parser("run", help="Pass AWAL args directly (recommended)")
    run_parser.add_argument("awal_args", nargs=argparse.REMAINDER, help="Raw AWAL arguments")

    pay_parser = sub.add_parser("pay-url", help="Pay an x402 endpoint from a full URL")
    pay_parser.add_argument("url", help="Full endpoint URL")
    pay_parser.add_argument("extra_args", nargs=argparse.REMAINDER, help="Additional AWAL pay args")

    discover_parser = sub.add_parser(
        "discover-url",
        help="Discover x402 requirements from a full URL",
    )
    discover_parser.add_argument("url", help="Full endpoint URL")
    discover_parser.add_argument(
        "extra_args",
        nargs=argparse.REMAINDER,
        help="Additional AWAL discover args",
    )

    args = parser.parse_args()

    if args.command == "run":
        raw = list(args.awal_args)
        if raw and raw[0] == "--":
            raw = raw[1:]
        if not raw:
            parser.error("run requires at least one AWAL argument, e.g.: run status")
        return _run_awal(raw)

    try:
        base_url, path = _split_url(args.url)
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2

    extra = list(getattr(args, "extra_args", []))
    if extra and extra[0] == "--":
        extra = extra[1:]

    if args.command == "pay-url":
        return _run_awal(["pay", base_url, path, *extra])

    return _run_awal(["discover", base_url, path, *extra])


if __name__ == "__main__":
    raise SystemExit(main())
```

### scripts/check_credits.py

```python
#!/usr/bin/env python3
"""
x402 Credit Balance Check

Check your credit balance for a credits-mode endpoint.

Usage:
    python check_credits.py <endpoint_slug>

Example:
    python check_credits.py weather-data

Environment Variables:
    WALLET_ADDRESS - Your wallet address
"""

import json
import os
import sys
import requests

API_BASE = "https://api.x402layer.cc"


def load_wallet() -> str:
    wallet = os.getenv("WALLET_ADDRESS")
    if not wallet:
        try:
            from dotenv import load_dotenv  # type: ignore

            load_dotenv()
            wallet = os.getenv("WALLET_ADDRESS")
        except Exception:
            pass

    if not wallet:
        raise ValueError("Set WALLET_ADDRESS environment variable")
    return wallet


def check_credits(endpoint_slug: str) -> dict:
    wallet = load_wallet()
    url = f"{API_BASE}/e/{endpoint_slug}"

    print(f"Checking credits for: {endpoint_slug}")
    print(f"Wallet: {wallet}")

    response = requests.get(
        url,
        params={"action": "balance", "wallet": wallet},
        headers={"Accept": "application/json"},
        timeout=30,
    )

    if response.status_code == 200:
        data = response.json()
        print(f"Balance: {data.get('balance', 0)} credits")
        return data

    return {"error": f"Status {response.status_code}", "response": response.text}


def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: python check_credits.py <endpoint_slug>")
        sys.exit(1)

    try:
        result = check_credits(sys.argv[1])
    except requests.RequestException as exc:
        result = {"error": str(exc)}
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
```

### scripts/consume_credits.py

```python
#!/usr/bin/env python3
"""
x402 Credit-Based Consumption

Consume API endpoints using pre-purchased credits instead of per-request payments.
Credits provide instant access without blockchain latency.

Usage:
    python consume_credits.py <endpoint_url>
    
Example:
    python consume_credits.py https://api.x402layer.cc/e/weather-data
    
Environment Variables:
    WALLET_ADDRESS - Your wallet address (0x... for EVM, base58 for Solana)
"""

import os
import sys
import json
import requests
from urllib.parse import urlparse, parse_qsl, urlencode, urlunparse

def load_wallet():
    """Load wallet address from environment."""
    wallet = os.getenv("WALLET_ADDRESS")
    if not wallet:
        try:
            from dotenv import load_dotenv
            load_dotenv()
            wallet = os.getenv("WALLET_ADDRESS")
        except ImportError:
            pass
    
    if not wallet:
        print("Error: Set WALLET_ADDRESS environment variable")
        sys.exit(1)
    return wallet

def consume_with_credits(endpoint_url: str) -> dict:
    """Consume an endpoint using credits."""
    wallet = load_wallet()
    parsed = urlparse(endpoint_url)
    query = dict(parse_qsl(parsed.query, keep_blank_values=True))
    query["useCredits"] = "1"
    credits_url = urlunparse(parsed._replace(query=urlencode(query)))
    
    print(f"Wallet: {wallet}")
    print(f"Consuming: {credits_url}")
    
    try:
        response = requests.get(
            credits_url,
            headers={
                "x-wallet-address": wallet,
                "Accept": "application/json"
            },
            timeout=30
        )
    except requests.RequestException as exc:
        return {"error": str(exc)}
    
    print(f"Response: {response.status_code}")
    
    if response.status_code == 200:
        return response.json() if response.headers.get("content-type", "").startswith("application/json") else {"data": response.text[:500]}
    elif response.status_code == 402:
        return {"error": "Insufficient credits", "challenge": response.json()}
    else:
        return {"error": response.text}

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python consume_credits.py <endpoint_url>")
        sys.exit(1)
    
    result = consume_with_credits(sys.argv[1])
    print(json.dumps(result, indent=2)[:500])
```

### scripts/consume_product.py

```python
#!/usr/bin/env python3
"""
consume_product.py - Purchase and download digital products from x402 Singularity Layer

This script enables agents to buy digital goods (files, assets, etc.) from the x402 marketplace.
After payment verification, a temporary signed download URL is returned.

Usage:
    python consume_product.py <product-slug-or-url>
    
Examples:
    python consume_product.py pussio
    python consume_product.py https://studio.x402layer.cc/pay/pussio
    python consume_product.py https://api.x402layer.cc/storage/product/abc123-uuid
    
Environment Variables:
    PRIVATE_KEY - Your EVM wallet private key (Base network)
    WALLET_ADDRESS - Your EVM wallet address
    
Returns:
    JSON with downloadUrl and fileName on success
"""

import os
import sys
import json
import time
import secrets
import requests
from typing import Optional, Tuple

# Constants
API_BASE = "https://api.x402layer.cc"
STUDIO_BASE = "https://studio.x402layer.cc"

# USDC on Base
USDC_ADDRESS = "0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913"
USDC_NAME = "USD Coin"
USDC_VERSION = "2"


def load_credentials() -> Tuple[str, str]:
    """Load wallet credentials from environment."""
    private_key = os.getenv("PRIVATE_KEY")
    wallet = os.getenv("WALLET_ADDRESS")
    
    if not private_key or not wallet:
        try:
            from dotenv import load_dotenv
            load_dotenv()
            private_key = os.getenv("PRIVATE_KEY")
            wallet = os.getenv("WALLET_ADDRESS")
        except ImportError:
            pass
    
    if not private_key or not wallet:
        print("Error: Set PRIVATE_KEY and WALLET_ADDRESS environment variables")
        sys.exit(1)
    
    return private_key, wallet


def resolve_product_url(product_input: str) -> str:
    """
    Resolve various product input formats to the API URL.
    
    Accepts:
        - Product slug: "pussio"
        - Studio URL: "https://studio.x402layer.cc/pay/pussio"
        - API URL: "https://api.x402layer.cc/storage/product/{uuid}"
    """
    # Already an API URL
    if product_input.startswith(f"{API_BASE}/storage/product/"):
        return product_input
    
    # Studio URL - extract slug
    if product_input.startswith(f"{STUDIO_BASE}/pay/"):
        slug = product_input.replace(f"{STUDIO_BASE}/pay/", "").strip("/")
        # Need to resolve slug to product ID
        return resolve_slug_to_api_url(slug)
    
    # Just a slug
    if not product_input.startswith("http"):
        return resolve_slug_to_api_url(product_input)
    
    raise ValueError(f"Unknown product URL format: {product_input}")


def resolve_slug_to_api_url(slug: str) -> str:
    """Resolve a product slug to the API download URL by looking up the product ID."""
    # Query marketplace for the product
    response = requests.get(
        f"{API_BASE}/marketplace",
        params={"type": "product", "search": slug}
    )
    
    if response.status_code != 200:
        raise ValueError(f"Failed to query marketplace: {response.status_code}")
    
    data = response.json()
    items = data.get("items", [])
    
    # Find exact slug match
    product = next((item for item in items if item.get("slug") == slug), None)
    
    if not product:
        # Try to find by partial match
        product = next((item for item in items if slug.lower() in item.get("slug", "").lower()), None)
    
    if not product:
        raise ValueError(f"Product not found: {slug}")
    
    product_id = product.get("id")
    if not product_id:
        raise ValueError(f"Product ID not found for slug: {slug}")
    
    return f"{API_BASE}/storage/product/{product_id}"


def create_eip712_signature(
    private_key: str,
    wallet: str,
    pay_to: str,
    amount: int,
    nonce: str,
    valid_after: int,
    valid_before: int
) -> dict:
    """Create EIP-712 TransferWithAuthorization signature."""
    from eth_account import Account
    from eth_account.messages import encode_typed_data
    
    typed_data = {
        "types": {
            "EIP712Domain": [
                {"name": "name", "type": "string"},
                {"name": "version", "type": "string"},
                {"name": "chainId", "type": "uint256"},
                {"name": "verifyingContract", "type": "address"}
            ],
            "TransferWithAuthorization": [
                {"name": "from", "type": "address"},
                {"name": "to", "type": "address"},
                {"name": "value", "type": "uint256"},
                {"name": "validAfter", "type": "uint256"},
                {"name": "validBefore", "type": "uint256"},
                {"name": "nonce", "type": "bytes32"}
            ]
        },
        "primaryType": "TransferWithAuthorization",
        "domain": {
            "name": USDC_NAME,
            "version": USDC_VERSION,
            "chainId": 8453,  # Base mainnet
            "verifyingContract": USDC_ADDRESS
        },
        "message": {
            "from": wallet,
            "to": pay_to,
            "value": amount,
            "validAfter": valid_after,
            "validBefore": valid_before,
            "nonce": nonce
        }
    }
    
    encoded = encode_typed_data(full_message=typed_data)
    signed = Account.sign_message(encoded, private_key=private_key)

    # Ensure 0x prefix on signature for EVM compatibility
    sig = signed.signature.hex()
    if not sig.startswith("0x"):
        sig = "0x" + sig

    return {
        "signature": sig,
        "nonce": nonce,
        "validAfter": valid_after,
        "validBefore": valid_before
    }


def consume_product(product_input: str, download_file: bool = False) -> dict:
    """
    Purchase and retrieve a digital product.
    
    Args:
        product_input: Product slug, studio URL, or API URL
        download_file: If True, also download the file to current directory
        
    Returns:
        dict with downloadUrl and fileName
    """
    private_key, wallet = load_credentials()
    
    # Resolve to API URL
    print(f"Resolving product: {product_input}")
    api_url = resolve_product_url(product_input)
    print(f"API URL: {api_url}")
    
    # Step 1: Request without payment to get 402 response
    print("\nStep 1: Fetching product payment requirements...")
    response = requests.get(api_url, headers={"Accept": "application/json"})
    
    if response.status_code == 200:
        # Product is free or already paid
        print("Product is free or already authorized!")
        return response.json()
    
    if response.status_code != 402:
        raise ValueError(f"Unexpected response: {response.status_code} - {response.text}")
    
    # Parse 402 payment requirements
    payment_info = response.json().get("payment", {})
    
    recipient = payment_info.get("recipient")
    price = payment_info.get("amount")
    currency = payment_info.get("currency", "USDC")
    network = payment_info.get("network", "base")
    
    print(f"Payment required:")
    print(f"  Recipient: {recipient}")
    print(f"  Amount: {price} {currency}")
    print(f"  Network: {network}")
    
    if network != "base":
        raise ValueError(f"This script only supports Base network. Product requires: {network}")
    
    if currency not in ["USDC", "USD"]:
        raise ValueError(f"This script only supports USDC. Product requires: {currency}")
    
    # Step 2: Create EIP-712 signature
    print("\nStep 2: Signing payment with EIP-712...")
    
    # Convert price to atomic units (6 decimals for USDC)
    amount = int(float(price) * 1e6)
    
    # Nonce must be bytes32 (0x + 64 hex chars = 32 bytes)
    nonce = "0x" + secrets.token_hex(32)
    valid_after = 0
    valid_before = int(time.time()) + 3600  # 1 hour validity
    
    sig_data = create_eip712_signature(
        private_key=private_key,
        wallet=wallet,
        pay_to=recipient,
        amount=amount,
        nonce=nonce,
        valid_after=valid_after,
        valid_before=valid_before
    )
    
    # Step 3: Build X-Payment payload
    payment_payload = {
        "x402Version": 1,
        "scheme": "exact",
        "network": "base",
        "payload": {
            "signature": sig_data["signature"],
            "authorization": {
                "from": wallet,
                "to": recipient,
                "value": str(amount),
                "validAfter": str(valid_after),
                "validBefore": str(valid_before),
                "nonce": nonce
            }
        }
    }
    
    # Step 4: Make request with payment
    print("\nStep 3: Submitting payment and requesting download...")
    
    response = requests.get(
        api_url,
        headers={
            "X-Payment": json.dumps(payment_payload),
            "Accept": "application/json"
        }
    )
    
    if response.status_code != 200:
        raise ValueError(f"Payment failed: {response.status_code} - {response.text}")
    
    result = response.json()
    
    print(f"\n✅ Product purchased successfully!")
    print(f"Download URL: {result.get('downloadUrl', 'N/A')}")
    print(f"File Name: {result.get('fileName', 'N/A')}")
    
    # Optional: Download the file
    if download_file and result.get("downloadUrl"):
        # Sanitize filename to prevent path traversal attacks
        raw_filename = result.get("fileName", "downloaded_product")
        filename = os.path.basename(raw_filename)
        # Additional safety: reject empty or dangerous filenames
        if not filename or filename in ('.', '..'):
            filename = "downloaded_product"
        print(f"\nDownloading file to: {filename}")
        
        file_response = requests.get(result["downloadUrl"])
        if file_response.status_code == 200:
            with open(filename, "wb") as f:
                f.write(file_response.content)
            print(f"✅ Downloaded: {filename} ({len(file_response.content)} bytes)")
        else:
            print(f"❌ Download failed: {file_response.status_code}")
    
    return result


def main():
    if len(sys.argv) < 2:
        print("Usage: python consume_product.py <product-slug-or-url> [--download]")
        print("\nExamples:")
        print("  python consume_product.py pussio")
        print("  python consume_product.py https://studio.x402layer.cc/pay/pussio")
        print("  python consume_product.py pussio --download")
        sys.exit(1)
    
    product_input = sys.argv[1]
    download_file = "--download" in sys.argv
    
    try:
        result = consume_product(product_input, download_file=download_file)
        print("\nResult:")
        print(json.dumps(result, indent=2))
    except Exception as e:
        print(f"\n❌ Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### scripts/create_endpoint.py

```python

#!/usr/bin/env python3
"""
x402 Agentic Endpoint Creation

Create a new monetized API endpoint on the x402 network.
Cost: $1 USDC (includes 4,000 credits)

IMPORTANT: Credits are production credits.
- Each API request to your endpoint consumes 1 credit
- When credits reach 0, your endpoint stops serving traffic
- You must top up credits to keep endpoint active

Usage:
    python create_endpoint.py <slug> <name> <origin_url> <price> [options]

Example:
    python create_endpoint.py my-api "My API Service" https://api.example.com 0.01

With Marketplace Listing:
    python create_endpoint.py my-api "My API" https://api.example.com 0.01 \
        --category ai --description "AI-powered analysis" \
        --logo https://example.com/logo.png --banner https://example.com/banner.jpg

Auth Modes:
- Base: private-key (PRIVATE_KEY) or awal (X402_USE_AWAL=1)
- Solana: SOLANA_SECRET_KEY (private-key mode only)
"""

import argparse
import json
import os
import sys
from typing import Any, Dict, Optional

import requests

from awal_bridge import awal_pay_url
from network_selection import pick_payment_option
from solana_signing import create_solana_xpayment_from_accept, load_solana_wallet_address
from wallet_signing import is_awal_mode, load_wallet_address

API_BASE = "https://api.x402layer.cc"


def _resolve_secondary_wallet(cli_value: Optional[str]) -> Optional[str]:
    if cli_value:
        return cli_value
    return os.getenv("WALLET_ADDRESS_SECONDARY") or os.getenv("SOLANA_WALLET_ADDRESS") or load_solana_wallet_address()


def create_endpoint(
    slug: str,
    name: str,
    origin_url: str,
    price: float,
    chain: str = "base",
    category: Optional[str] = None,
    description: Optional[str] = None,
    logo_url: Optional[str] = None,
    banner_url: Optional[str] = None,
    list_on_marketplace: bool = True,
    wallet_secondary: Optional[str] = None,
) -> dict:
    """Create a new agentic endpoint."""
    if chain == "solana":
        sol_wallet = load_solana_wallet_address()
        if not sol_wallet:
            return {
                "error": (
                    "Solana endpoint creation requires a Solana signer: "
                    "SOLANA_SECRET_KEY (private-key mode) or "
                    "CDP_SOLANA_ACCOUNT_ADDRESS with CDP credentials (coinbase-wallet mode)."
                )
            }
        wallet_address = sol_wallet
        header_wallet = sol_wallet
    else:
        header_wallet = load_wallet_address(required=True)
        wallet_address = header_wallet

    data: dict = {
        "name": name,
        "slug": slug,
        "origin_url": origin_url,
        "chain": chain,
        "wallet_address": wallet_address,
        "price": price,
        "currency": "USDC",
        "list_on_marketplace": list_on_marketplace,
    }

    if chain == "both":
        secondary = _resolve_secondary_wallet(wallet_secondary)
        if not secondary:
            return {
                "error": (
                    "chain='both' requires a Solana secondary wallet. "
                    "Set --wallet-secondary or WALLET_ADDRESS_SECONDARY/SOLANA_WALLET_ADDRESS"
                )
            }
        data["wallet_address_secondary"] = secondary

    if category:
        data["category"] = category
    if description:
        data["description"] = description
    if logo_url:
        data["image_url"] = logo_url
    if banner_url:
        data["banner_url"] = banner_url

    url = f"{API_BASE}/agent/endpoints"

    print(f"Creating endpoint: {slug}")
    print(f"Origin: {origin_url}")
    print(f"Price: ${price} per call")
    print(f"Chain: {chain}")
    print(f"List on Marketplace: {list_on_marketplace}")
    print("Cost: $1 USDC (includes 4,000 credits)")

    challenge_resp = requests.post(
        url,
        json=data,
        headers={"x-wallet-address": header_wallet},
        timeout=30,
    )

    if challenge_resp.status_code != 402:
        return {
            "error": f"Unexpected status: {challenge_resp.status_code}",
            "response": challenge_resp.text,
        }

    challenge = challenge_resp.json()

    # AWAL mode: Use Coinbase Agentic Wallet for Base payments
    if is_awal_mode():
        print("Payment mode: AWAL (Base)")
        result = awal_pay_url(
            url,
            method="POST",
            data=data,
            headers={"x-wallet-address": header_wallet},
        )
        if isinstance(result, dict):
            if result.get("error"):
                return result
            # Check for successful endpoint creation
            if "endpoint" in result or result.get("success"):
                print("\nEndpoint created")
                print(f"URL: https://api.x402layer.cc/e/{slug}")
                if "endpoint" in result and "api_key" in result["endpoint"]:
                    print("API Key returned. You must validate x-api-key at your origin.")
        return result

    # Private-key mode: Use local signing for Base or Solana
    try:
        selected_network, selected_option, signer = pick_payment_option(challenge, context="endpoint creation")
    except ValueError as exc:
        return {"error": str(exc)}

    if selected_network == "base":
        if signer is None:
            return {"error": "Internal error: missing Base signer"}
        x_payment = signer.create_x402_payment_header(
            pay_to=selected_option["payTo"],
            amount=int(selected_option["maxAmountRequired"]),
        )
        payer_wallet = signer.wallet
    else:
        x_payment = create_solana_xpayment_from_accept(selected_option)
        payer_wallet = load_solana_wallet_address() or header_wallet

    response = requests.post(
        url,
        json=data,
        headers={
            "X-Payment": x_payment,
            "x-wallet-address": payer_wallet,
        },
        timeout=45,
    )

    print(f"Payment network used: {selected_network}")
    print(f"Response: {response.status_code}")

    if response.status_code in (200, 201):
        result = response.json()
        print("\nEndpoint created")
        print(f"URL: https://api.x402layer.cc/e/{slug}")
        if "endpoint" in result and "api_key" in result["endpoint"]:
            print("API Key returned. You must validate x-api-key at your origin.")
        return result

    return {"error": response.text}


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Create a new x402 monetized endpoint",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python create_endpoint.py my-api "My API" https://api.example.com 0.01 --no-list

  python create_endpoint.py my-api "My AI Service" https://api.example.com 0.01 \\
      --category ai --description "AI-powered data analysis" \\
      --logo https://example.com/logo.png --banner https://example.com/banner.jpg

  python create_endpoint.py my-api "Multi-chain API" https://api.example.com 0.02 \\
      --chain both --wallet-secondary <SOLANA_ADDRESS>
""",
    )

    parser.add_argument("slug", help="URL-friendly identifier (e.g., 'my-api')")
    parser.add_argument("name", help="Human-readable name")
    parser.add_argument("origin_url", help="Your backend API URL")
    parser.add_argument("price", type=float, help="Price per call in USD")
    parser.add_argument("--chain", choices=["base", "solana", "both"], default="base", help="Payment chain")
    parser.add_argument("--wallet-secondary", help="Required when --chain both (Solana wallet)")
    parser.add_argument("--category", choices=["ai", "data", "finance", "utility", "social", "gaming"], help="Marketplace category")
    parser.add_argument("--description", help="Public description for marketplace")
    parser.add_argument("--logo", help="Logo image URL for marketplace listing")
    parser.add_argument("--banner", help="Banner image URL for marketplace listing")
    parser.add_argument("--no-list", action="store_true", help="Create endpoint without listing")

    args = parser.parse_args()

    list_on_marketplace = not args.no_list and bool(args.category or args.description or args.logo or args.banner)

    result = create_endpoint(
        slug=args.slug,
        name=args.name,
        origin_url=args.origin_url,
        price=args.price,
        chain=args.chain,
        category=args.category,
        description=args.description,
        logo_url=args.logo,
        banner_url=args.banner,
        list_on_marketplace=list_on_marketplace,
        wallet_secondary=args.wallet_secondary,
    )
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(json.dumps({"error": str(exc)}, indent=2))
        sys.exit(1)
```

### scripts/discover_marketplace.py

```python
#!/usr/bin/env python3
"""
x402 Marketplace Discovery

Browse and search the x402 marketplace for available listings.

Usage:
    python discover_marketplace.py                    # List all
    python discover_marketplace.py search <query>     # Search listings
    python discover_marketplace.py category <type>    # Filter by category
    python discover_marketplace.py featured           # Show featured
    python discover_marketplace.py details <slug>     # Find a listing by slug

Categories: ai, data, finance, utility, social, gaming
"""

import json
import sys
import requests

API_BASE = "https://api.x402layer.cc"


def _query_marketplace(**params) -> dict:
    try:
        response = requests.get(f"{API_BASE}/api/marketplace", params=params, timeout=30)
    except requests.RequestException as exc:
        return {"error": str(exc)}

    if response.status_code == 200:
        return response.json()
    return {"error": response.text, "status": response.status_code}


def list_all_endpoints() -> dict:
    return _query_marketplace(limit=50)


def search_endpoints(query: str) -> dict:
    return _query_marketplace(search=query, limit=50)


def get_by_category(category: str) -> dict:
    return _query_marketplace(category=category, limit=50)


def get_featured() -> dict:
    return _query_marketplace(featured="true", limit=50)


def get_endpoint_details(slug: str) -> dict:
    data = _query_marketplace(search=slug, limit=50)
    if "listings" not in data:
        return data

    listings = data.get("listings", [])
    exact = [item for item in listings if item.get("slug") == slug]
    if exact:
        return {"listing": exact[0]}

    if listings:
        return {"note": "No exact slug match; returning closest matches", "listings": listings[:5]}

    return {"error": f"No listing found for slug '{slug}'"}


def main() -> None:
    if len(sys.argv) < 2:
        result = list_all_endpoints()
    elif sys.argv[1] == "search" and len(sys.argv) >= 3:
        result = search_endpoints(sys.argv[2])
    elif sys.argv[1] == "category" and len(sys.argv) >= 3:
        result = get_by_category(sys.argv[2])
    elif sys.argv[1] == "featured":
        result = get_featured()
    elif sys.argv[1] == "details" and len(sys.argv) >= 3:
        result = get_endpoint_details(sys.argv[2])
    else:
        print("Usage:")
        print("  python discover_marketplace.py                    # List all")
        print("  python discover_marketplace.py search <query>     # Search")
        print("  python discover_marketplace.py category <type>    # By category")
        print("  python discover_marketplace.py featured           # Featured")
        print("  python discover_marketplace.py details <slug>     # Listing info")
        return

    if "listings" in result:
        listings = result["listings"]
        print(f"Found {len(listings)} listings:")
        for item in listings[:10]:
            slug = item.get("slug", "?")
            price = item.get("price", 0)
            name = item.get("name", "Unnamed")
            item_type = item.get("type", "unknown")
            print(f"  - {slug} | ${price} | {name} [{item_type}]")
    else:
        print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
```

### scripts/list_on_marketplace.py

```python
#!/usr/bin/env python3
"""
x402 Marketplace Listing Management

List, update, or unlist your endpoint on the x402 marketplace.

Usage:
    # List/Update endpoint on marketplace
    python list_on_marketplace.py my-api --category ai --description "AI analysis"

    # Update with images
    python list_on_marketplace.py my-api --category ai --description "AI analysis" \\
        --logo https://example.com/logo.png --banner https://example.com/banner.jpg

    # Unlist from marketplace
    python list_on_marketplace.py my-api --unlist

Categories: ai, data, finance, utility, social, gaming

Environment Variables:
    X_API_KEY - Your endpoint API key (required)
"""

import os
import sys
import json
import argparse
import requests

API_BASE = "https://api.x402layer.cc"

def load_api_key(args_key=None):
    """Load API Key from argument or environment."""
    if args_key:
        return args_key
    
    api_key = os.getenv("X_API_KEY")
    if not api_key:
        try:
            from dotenv import load_dotenv
            load_dotenv()
            api_key = os.getenv("X_API_KEY")
        except ImportError:
            pass

    if not api_key:
        print("Error: content of X_API_KEY environment variable or --api-key argument needed")
        print("You received this key when you created your endpoint.")
        sys.exit(1)
    return api_key

def list_endpoint(slug: str, api_key: str, category: str = None, description: str = None,
                  logo_url: str = None, banner_url: str = None, tags: list = None) -> dict:
    """
    List or update an endpoint on the marketplace.
    """
    url = f"{API_BASE}/api/marketplace/list"
    headers = {
        "x-api-key": api_key,
        "Content-Type": "application/json"
    }

    data = {"slug": slug}

    if category:
        data["category"] = category
    if description:
        data["description"] = description
    if logo_url:
        data["logo_url"] = logo_url
    if banner_url:
        data["banner_url"] = banner_url
    if tags:
        data["tags"] = tags

    action = "Updating" if category or description else "Listing"
    print(f"{action} endpoint: {slug}")
    if category:
        print(f"  Category: {category}")
    if description:
        print(f"  Description: {description[:50]}{'...' if len(description) > 50 else ''}")
    if logo_url:
        print(f"  Logo: {logo_url}")
    if banner_url:
        print(f"  Banner: {banner_url}")

    response = requests.post(url, json=data, headers=headers)

    if response.status_code in [200, 201]:
        result = response.json()
        if result.get("success"):
            print(f"\\n✅ Endpoint '{slug}' is now listed on marketplace!")
        else:
            print(f"\\n⚠️ {result.get('message', 'Operation completed')}")
        return result
    else:
        print(f"\\n❌ Error: {response.status_code} - {response.text}")
        return {"error": response.text}

def unlist_endpoint(slug: str, api_key: str) -> dict:
    """Remove an endpoint from the marketplace."""
    url = f"{API_BASE}/api/marketplace/unlist"
    headers = {
        "x-api-key": api_key,
        "Content-Type": "application/json"
    }
    data = {"slug": slug}

    print(f"Unlisting endpoint: {slug} from marketplace...")

    response = requests.post(url, json=data, headers=headers)

    if response.status_code == 200:
        result = response.json()
        if result.get("success"):
            print(f"\\n✅ Endpoint '{slug}' removed from marketplace")
        return result
    else:
        print(f"\\n❌ Error: {response.status_code} - {response.text}")
        return {"error": response.text}

def main():
    parser = argparse.ArgumentParser(
        description="Manage x402 marketplace listing for your endpoint",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # List on marketplace (uses X_API_KEY env var)
  python list_on_marketplace.py my-api --category ai --description "My AI API"

  # Pass API key explicitly
  python list_on_marketplace.py my-api --api-key "x402_..." --unlist
        """
    )

    parser.add_argument("slug", help="Endpoint slug")
    parser.add_argument("--api-key", help="Endpoint API Key (or set X_API_KEY env)")
    parser.add_argument("--category", choices=["ai", "data", "finance", "utility", "social", "gaming"],
                        help="Marketplace category")
    parser.add_argument("--description", help="Public description")
    parser.add_argument("--logo", help="Logo image URL")
    parser.add_argument("--banner", help="Banner image URL")
    parser.add_argument("--tags", nargs="+", help="Optional tags")
    parser.add_argument("--unlist", action="store_true", help="Remove from marketplace")

    args = parser.parse_args()
    
    api_key = load_api_key(args.api_key)

    if args.unlist:
        result = unlist_endpoint(args.slug, api_key)
    else:
        # At least category or description should be provided for listing
        if not args.category and not args.description and not args.logo and not args.banner:
            print("Error: At least one of --category, --description, --logo, or --banner is required")
            print("Use --help for usage information")
            sys.exit(1)
        result = list_endpoint(
            args.slug,
            api_key,
            category=args.category,
            description=args.description,
            logo_url=args.logo,
            banner_url=args.banner,
            tags=args.tags
        )

    print(json.dumps(result, indent=2))

if __name__ == "__main__":
    main()
```

### scripts/manage_endpoint.py

```python
#!/usr/bin/env python3
"""
x402 Endpoint Management

Manage agentic endpoints created via worker API.

Usage:
    python manage_endpoint.py list [slug ...]
    python manage_endpoint.py info <slug>
    python manage_endpoint.py stats <slug>
    python manage_endpoint.py update <slug> --price 0.02
    python manage_endpoint.py delete <slug>

Notes:
- Public worker API supports info/stats/topup/delete for agent endpoints.
- Price/name/origin updates are not exposed on /agent/endpoints today.
"""

import argparse
import json
import os
import sys
from typing import List, Optional

import requests

API_BASE = "https://api.x402layer.cc"


def _load_api_key(optional: bool = True) -> Optional[str]:
    api_key = os.getenv("X_API_KEY") or os.getenv("API_KEY")
    if not api_key:
        try:
            from dotenv import load_dotenv  # type: ignore

            load_dotenv()
            api_key = os.getenv("X_API_KEY") or os.getenv("API_KEY")
        except Exception:
            pass

    if not optional and not api_key:
        raise ValueError("Set X_API_KEY (or API_KEY) environment variable")
    return api_key


def _build_headers(api_key: Optional[str] = None) -> dict:
    headers = {"Accept": "application/json"}
    if api_key:
        headers["X-API-Key"] = api_key
    return headers


def get_endpoint_info(slug: str, api_key: Optional[str] = None) -> dict:
    response = requests.get(
        f"{API_BASE}/agent/endpoints",
        params={"slug": slug},
        headers=_build_headers(api_key),
        timeout=30,
    )
    if response.status_code == 200:
        return response.json()
    return {"error": f"Status {response.status_code}", "response": response.text}


def list_endpoints(slugs: Optional[List[str]] = None, api_key: Optional[str] = None) -> dict:
    """
    Worker API has no owner-wide list route.
    We support listing known slugs from args or ENDPOINT_SLUGS env.
    """
    resolved_slugs = list(slugs or [])

    if not resolved_slugs:
        env_slugs = os.getenv("ENDPOINT_SLUGS", "").strip()
        if env_slugs:
            resolved_slugs = [s.strip() for s in env_slugs.split(",") if s.strip()]

    if not resolved_slugs:
        return {
            "error": (
                "Worker API does not provide 'list all my endpoints' by wallet. "
                "Pass slugs explicitly (manage_endpoint.py list slug1 slug2) "
                "or set ENDPOINT_SLUGS=slug1,slug2"
            )
        }

    endpoints = []
    for slug in resolved_slugs:
        endpoints.append({"slug": slug, "details": get_endpoint_info(slug, api_key)})

    return {"endpoints": endpoints, "count": len(endpoints)}


def get_endpoint_stats(slug: str, api_key: Optional[str] = None) -> dict:
    """Get aggregate stats for an endpoint slug via endpoint id lookup."""
    details = get_endpoint_info(slug, api_key)
    endpoint = details.get("endpoint", {}) if isinstance(details, dict) else {}
    endpoint_id = endpoint.get("id")

    if not endpoint_id:
        return {
            "error": (
                "Could not resolve endpoint id for stats. "
                "Provide X_API_KEY/API_KEY so /agent/endpoints can return full details with id."
            ),
            "details": details,
        }

    response = requests.get(
        f"{API_BASE}/agent/endpoints",
        params={"action": "stats", "endpoint_ids": endpoint_id},
        headers={"Accept": "application/json"},
        timeout=30,
    )

    if response.status_code == 200:
        stats = response.json()
        return {
            "slug": slug,
            "endpoint_id": endpoint_id,
            "stats": stats,
        }

    return {"error": f"Status {response.status_code}", "response": response.text}


def update_endpoint(slug: str, price: float = None, name: str = None, origin_url: str = None) -> dict:
    """
    Keep command backward compatible, but current worker API does not expose PATCH updates.
    """
    updates = {}
    if price is not None:
        updates["price"] = price
    if name is not None:
        updates["name"] = name
    if origin_url is not None:
        updates["origin_url"] = origin_url

    if not updates:
        return {"error": "No updates specified"}

    return {
        "error": (
            "Update is not available on current /agent/endpoints API. "
            "Use Studio dashboard for endpoint edits, then use this script for info/stats/topup/listing."
        ),
        "requested_updates": updates,
        "slug": slug,
    }


def delete_endpoint(slug: str, api_key: Optional[str] = None) -> dict:
    """Delete endpoint via worker API."""
    if not api_key:
        return {
            "error": (
                "Delete requires endpoint API key. "
                "Set X_API_KEY/API_KEY before running delete."
            )
        }

    response = requests.delete(
        f"{API_BASE}/agent/endpoints",
        params={"slug": slug},
        headers=_build_headers(api_key),
        timeout=30,
    )
    if response.status_code == 200:
        return response.json()
    return {"error": f"Status {response.status_code}", "response": response.text}


def main() -> None:
    parser = argparse.ArgumentParser(description="Manage x402 agent endpoints")
    subparsers = parser.add_subparsers(dest="command", help="Command")

    list_parser = subparsers.add_parser("list", help="List known endpoint slugs")
    list_parser.add_argument("slugs", nargs="*", help="Optional list of endpoint slugs")

    info_parser = subparsers.add_parser("info", help="Get endpoint info")
    info_parser.add_argument("slug", help="Endpoint slug")

    stats_parser = subparsers.add_parser("stats", help="Get endpoint statistics")
    stats_parser.add_argument("slug", help="Endpoint slug")

    update_parser = subparsers.add_parser("update", help="Update endpoint (not supported on current worker API)")
    update_parser.add_argument("slug", help="Endpoint slug")
    update_parser.add_argument("--price", type=float, help="New price in USD")
    update_parser.add_argument("--name", help="New name")
    update_parser.add_argument("--origin-url", help="New origin URL")

    delete_parser = subparsers.add_parser("delete", help="Delete endpoint (requires API key)")
    delete_parser.add_argument("slug", help="Endpoint slug")

    args = parser.parse_args()
    api_key = _load_api_key(optional=True)

    if args.command == "list":
        result = list_endpoints(args.slugs, api_key)
    elif args.command == "info":
        result = get_endpoint_info(args.slug, api_key)
    elif args.command == "stats":
        result = get_endpoint_stats(args.slug, api_key)
    elif args.command == "update":
        result = update_endpoint(args.slug, args.price, args.name, getattr(args, "origin_url", None))
    elif args.command == "delete":
        result = delete_endpoint(args.slug, api_key)
    else:
        parser.print_help()
        return

    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(json.dumps({"error": str(exc)}, indent=2))
        sys.exit(1)
```

### scripts/network_selection.py

```python
#!/usr/bin/env python3
"""
Shared multi-network payment option selection for x402 scripts.

Selects the best payment option (Base or Solana) from a 402 challenge based on:
- X402_PREFER_NETWORK (base/solana)
- auth mode (private-key or awal)
- available credentials
"""

import os
from typing import Any, Dict, Optional, Tuple

from solana_signing import has_solana_credentials
from wallet_signing import is_awal_mode, load_payment_signer


def is_base_network(value: str) -> bool:
    network = str(value or "").lower()
    return network == "base" or "8453" in network


def is_solana_network(value: str) -> bool:
    return str(value or "").lower() == "solana"


def pick_payment_option(
    challenge: Dict[str, Any],
    context: str = "payment",
) -> Tuple[str, Dict[str, Any], Optional[Any]]:
    """
    Returns (network, accept_option, signer_or_none).

    - Base + private-key mode: signer is PaymentSigner
    - Base + AWAL mode: signer is None (call AWAL pay wrapper)
    - Solana: signer is None (use solana_signing)
    """
    accepts = challenge.get("accepts", []) or []
    base_option = next((opt for opt in accepts if is_base_network(opt.get("network"))), None)
    solana_option = next((opt for opt in accepts if is_solana_network(opt.get("network"))), None)

    prefer = (os.getenv("X402_PREFER_NETWORK") or "base").strip().lower()
    order = ["solana", "base"] if prefer == "solana" else ["base", "solana"]

    errors = []
    for candidate in order:
        if candidate == "base" and base_option is not None:
            if is_awal_mode():
                return "base", base_option, None
            try:
                signer = load_payment_signer()
                return "base", base_option, signer
            except Exception as exc:
                errors.append(f"base unavailable: {exc}")

        if candidate == "solana" and solana_option is not None:
            if has_solana_credentials():
                return "solana", solana_option, None
            errors.append("solana unavailable: set SOLANA_SECRET_KEY")

    available = sorted({str(opt.get("network", "unknown")) for opt in accepts})
    raise ValueError(
        f"No usable payment option for {context}. "
        f"Available networks: {available}. Details: {errors}"
    )
```

### scripts/pay_base.py

```python
#!/usr/bin/env python3
"""
x402 Payment - Base (EVM) Network

Pay for API access on Base.

Modes:
- private-key (default): PRIVATE_KEY + WALLET_ADDRESS
- awal: Coinbase Agentic Wallet CLI (AWAL)
"""

import json
import sys

import requests

from awal_bridge import awal_pay_url
from wallet_signing import is_awal_mode, load_payment_signer, load_wallet_address


def _find_base_accept_option(challenge: dict) -> dict:
    for option in challenge.get("accepts", []):
        network = str(option.get("network", "")).lower()
        if network == "base" or "8453" in network:
            return option
    raise ValueError("No Base payment option found in challenge")


def pay_for_access(endpoint_url: str) -> dict:
    """Execute paid request to an x402 endpoint."""
    if is_awal_mode():
        wallet = load_wallet_address(required=False)
        headers = {"x-wallet-address": wallet} if wallet else None
        print(f"Requesting with AWAL: {endpoint_url}")
        return awal_pay_url(endpoint_url, method="GET", headers=headers)

    signer = load_payment_signer()

    print(f"Requesting: {endpoint_url}")

    response = requests.get(endpoint_url, headers={"Accept": "application/json"}, timeout=30)

    if response.status_code == 200:
        print("Access granted (free endpoint or already authorized)")
        if response.headers.get("content-type", "").startswith("application/json"):
            return response.json()
        return {"data": response.text[:500]}

    if response.status_code != 402:
        return {"error": f"Unexpected status {response.status_code}", "response": response.text}

    challenge = response.json()
    base_option = _find_base_accept_option(challenge)

    pay_to = base_option["payTo"]
    amount = int(base_option["maxAmountRequired"])
    print(f"Payment required: {amount} atomic USDC units")

    x_payment = signer.create_x402_payment_header(pay_to=pay_to, amount=amount)

    response = requests.get(
        endpoint_url,
        headers={
            "X-Payment": x_payment,
            "x-wallet-address": signer.wallet,
            "Accept": "application/json",
        },
        timeout=45,
    )

    print(f"Response: {response.status_code}")

    if response.status_code == 200:
        if response.headers.get("content-type", "").startswith("application/json"):
            return response.json()
        return {"data": response.text[:500]}

    return {"error": response.text}


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python pay_base.py <endpoint_url>")
        sys.exit(1)

    result = pay_for_access(sys.argv[1])
    print(json.dumps(result, indent=2)[:2000])
```

### scripts/pay_solana.py

```python
#!/usr/bin/env python3
"""
x402 Payment - Solana Network

Pay for API access using USDC on Solana.

Signer support:
- private-key mode: SOLANA_SECRET_KEY
- coinbase-wallet mode: CDP_SOLANA_ACCOUNT_ADDRESS + CDP credentials
"""

import json
import sys

import requests

from solana_signing import create_solana_xpayment_from_accept, has_solana_credentials, load_solana_wallet_address


def _find_solana_accept(challenge: dict) -> dict:
    for option in challenge.get("accepts", []):
        if str(option.get("network", "")).lower() == "solana":
            return option
    raise ValueError("No Solana payment option available in challenge")


def pay_for_access(endpoint_url: str) -> dict:
    """Execute paid request to an x402 endpoint using Solana payment option."""
    if not has_solana_credentials():
        return {
            "error": (
                "No Solana signer available. Set SOLANA_SECRET_KEY, or set CDP_API_KEY_ID, "
                "CDP_API_KEY_SECRET, CDP_WALLET_SECRET, CDP_SOLANA_ACCOUNT_ADDRESS."
            )
        }

    print(f"Requesting: {endpoint_url}")

    response = requests.get(endpoint_url, headers={"Accept": "application/json"}, timeout=30)

    if response.status_code == 200:
        print("Access granted (free endpoint)")
        return response.json() if response.headers.get("content-type", "").startswith("application/json") else {"data": response.text}

    if response.status_code != 402:
        return {"error": f"Unexpected status: {response.status_code}", "response": response.text}

    challenge = response.json()
    try:
        solana_option = _find_solana_accept(challenge)
    except ValueError as exc:
        return {"error": str(exc)}

    print(f"Solana payment required: {solana_option.get('maxAmountRequired')} atomic units")

    try:
        x_payment = create_solana_xpayment_from_accept(solana_option)
    except Exception as exc:
        return {"error": f"Failed to create Solana payment: {exc}"}

    wallet_address = load_solana_wallet_address()
    if not wallet_address:
        return {"error": "Failed to resolve Solana wallet address"}

    response = requests.get(
        endpoint_url,
        headers={
            "X-Payment": x_payment,
            "x-wallet-address": wallet_address,
            "Accept": "application/json",
        },
        timeout=45,
    )

    print(f"Response: {response.status_code}")

    if response.status_code == 200:
        return response.json() if response.headers.get("content-type", "").startswith("application/json") else {"data": response.text[:500]}

    return {"error": response.text}


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python pay_solana.py <endpoint_url>")
        sys.exit(1)

    result = pay_for_access(sys.argv[1])
    print(json.dumps(result, indent=2)[:2000])
```

### scripts/recharge_credits.py

```python
#!/usr/bin/env python3
"""
x402 Credit Recharge (CONSUMER)

Buy credits for a credits-mode endpoint.

Flow:
1) GET /e/{slug}?action=purchase -> 402 challenge
2) GET /e/{slug}?action=purchase with X-Payment -> settles + adds credits

Modes:
- private-key (default): Base + Solana supported
- awal: Base payments via AWAL CLI
"""

import json
import sys
from typing import Optional

import requests

from awal_bridge import awal_pay_url
from network_selection import pick_payment_option
from solana_signing import create_solana_xpayment_from_accept, load_solana_wallet_address
from wallet_signing import is_awal_mode, load_wallet_address

API_BASE = "https://api.x402layer.cc"


def get_available_packs(endpoint_slug: str) -> list:
    """Return synthetic pack info from worker challenge (single-package model)."""
    url = f"{API_BASE}/e/{endpoint_slug}"
    response = requests.get(url, params={"action": "purchase"}, headers={"Accept": "application/json"}, timeout=30)

    if response.status_code != 402:
        return []

    challenge = response.json()
    package = challenge.get("credit_package", {})
    accepts = challenge.get("accepts", [])

    if not package and not accepts:
        return []

    first = accepts[0] if accepts else {}
    max_amount = None
    raw = first.get("maxAmountRequired")
    if raw is not None:
        try:
            max_amount = float(raw) / 1_000_000
        except Exception:
            max_amount = None

    return [
        {
            "id": "default",
            "credits": package.get("size"),
            "price_usdc": max_amount,
            "network": first.get("network"),
            "purchase_url": f"{API_BASE}/e/{endpoint_slug}?action=purchase",
        }
    ]


def recharge_credits(endpoint_slug: str, pack_id: Optional[str] = None) -> dict:
    if pack_id:
        print(f"Note: pack_id '{pack_id}' is ignored on current API (single package endpoint model).")

    url = f"{API_BASE}/e/{endpoint_slug}"
    params = {"action": "purchase"}

    print(f"Purchasing credits for endpoint: {endpoint_slug}")

    if is_awal_mode():
        wallet = load_wallet_address(required=False)
        headers = {"Accept": "application/json"}
        if wallet:
            headers["x-wallet-address"] = wallet
        print("Payment mode: AWAL (Base)")
        return awal_pay_url(f"{url}?action=purchase", method="GET", headers=headers)

    response = requests.get(url, params=params, headers={"Accept": "application/json"}, timeout=30)

    if response.status_code != 402:
        return {"error": f"Unexpected status: {response.status_code}", "response": response.text}

    challenge = response.json()
    try:
        selected_network, selected_option, signer = pick_payment_option(challenge, context="credit purchase")
    except ValueError as exc:
        return {"error": str(exc)}

    try:
        if selected_network == "base":
            if signer is None:
                return {"error": "Internal error: missing Base signer"}
            x_payment = signer.create_x402_payment_header(
                pay_to=selected_option["payTo"],
                amount=int(selected_option["maxAmountRequired"]),
            )
            wallet = signer.wallet
        else:
            x_payment = create_solana_xpayment_from_accept(selected_option)
            wallet = load_solana_wallet_address()
            if not wallet:
                return {"error": "Failed to derive Solana wallet address"}
    except Exception as exc:
        return {"error": f"Failed to build {selected_network} payment: {exc}"}

    response = requests.get(
        url,
        params=params,
        headers={
            "X-Payment": x_payment,
            "x-wallet-address": wallet,
            "Accept": "application/json",
        },
        timeout=45,
    )

    print(f"Payment network used: {selected_network}")
    print(f"Response: {response.status_code}")

    if response.status_code == 200:
        return response.json()

    return {"error": response.text}


def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: python recharge_credits.py <endpoint_slug> [pack_id]")
        print("       python recharge_credits.py --list <endpoint_slug>")
        sys.exit(1)

    if sys.argv[1] == "--list":
        if len(sys.argv) < 3:
            print("Usage: python recharge_credits.py --list <endpoint_slug>")
            sys.exit(1)
        packs = get_available_packs(sys.argv[2])
        print(json.dumps(packs, indent=2))
        return

    endpoint_slug = sys.argv[1]
    pack_id = sys.argv[2] if len(sys.argv) >= 3 else None
    result = recharge_credits(endpoint_slug, pack_id)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(json.dumps({"error": str(exc)}, indent=2))
        sys.exit(1)
```

### scripts/solana_signing.py

```python
#!/usr/bin/env python3
"""
Shared Solana signing helpers for x402 scripts.

Builds x402-compatible X-Payment headers for Solana accepts options.
Private-key mode only (SOLANA_SECRET_KEY).
"""

import base64
import json
import os
import struct
from typing import Any, Dict, Optional

import requests

RPC_URL = "https://api.mainnet-beta.solana.com"


def _load_dotenv_if_available() -> None:
    try:
        from dotenv import load_dotenv  # type: ignore

        load_dotenv()
    except Exception:
        pass


def _load_auth_mode() -> str:
    _load_dotenv_if_available()
    if (os.getenv("X402_USE_AWAL") or "").strip() == "1":
        return "awal"
    return (os.getenv("X402_AUTH_MODE") or "auto").strip().lower()


def _import_solders() -> Dict[str, Any]:
    try:
        from solders.compute_budget import set_compute_unit_limit, set_compute_unit_price  # type: ignore
        from solders.hash import Hash  # type: ignore
        from solders.instruction import AccountMeta, Instruction  # type: ignore
        from solders.keypair import Keypair  # type: ignore
        from solders.message import MessageV0  # type: ignore
        from solders.null_signer import NullSigner  # type: ignore
        from solders.pubkey import Pubkey  # type: ignore
        from solders.transaction import VersionedTransaction  # type: ignore
    except ImportError as exc:
        raise ValueError("Solana signing requires solders. Install solders>=0.20.0") from exc

    return {
        "Keypair": Keypair,
        "Pubkey": Pubkey,
        "VersionedTransaction": VersionedTransaction,
        "MessageV0": MessageV0,
        "Instruction": Instruction,
        "AccountMeta": AccountMeta,
        "Hash": Hash,
        "NullSigner": NullSigner,
        "set_compute_unit_limit": set_compute_unit_limit,
        "set_compute_unit_price": set_compute_unit_price,
    }


def has_solana_credentials() -> bool:
    mode = _load_auth_mode()
    if mode == "awal":
        return False
    _load_dotenv_if_available()
    return bool(os.getenv("SOLANA_SECRET_KEY"))


def _load_keypair(keypair_cls: Any) -> Any:
    _load_dotenv_if_available()
    secret_key_json = os.getenv("SOLANA_SECRET_KEY")
    if not secret_key_json:
        raise ValueError("Set SOLANA_SECRET_KEY for Solana private-key signing")
    secret_bytes = bytes(json.loads(secret_key_json))
    return keypair_cls.from_bytes(secret_bytes)


def _derive_local_solana_wallet_address() -> Optional[str]:
    if not has_solana_credentials():
        return None
    solders = _import_solders()
    keypair = _load_keypair(solders["Keypair"])
    return str(keypair.pubkey())


def load_solana_wallet_address() -> Optional[str]:
    _load_dotenv_if_available()
    explicit = os.getenv("SOLANA_WALLET_ADDRESS") or os.getenv("WALLET_ADDRESS_SECONDARY")
    local_derived = _derive_local_solana_wallet_address()
    return explicit or local_derived


def _get_recent_blockhash(hash_cls: Any) -> Any:
    response = requests.post(
        RPC_URL,
        json={
            "jsonrpc": "2.0",
            "id": 1,
            "method": "getLatestBlockhash",
            "params": [{"commitment": "finalized"}],
        },
        timeout=30,
    )
    response.raise_for_status()
    result = response.json()
    return hash_cls.from_string(result["result"]["value"]["blockhash"])


def _build_transaction_base64(accept_option: Dict[str, Any], payer_wallet_address: str) -> str:
    solders = _import_solders()
    Keypair = solders["Keypair"]
    Pubkey = solders["Pubkey"]
    VersionedTransaction = solders["VersionedTransaction"]
    MessageV0 = solders["MessageV0"]
    Instruction = solders["Instruction"]
    AccountMeta = solders["AccountMeta"]
    Hash = solders["Hash"]
    NullSigner = solders["NullSigner"]
    set_compute_unit_limit = solders["set_compute_unit_limit"]
    set_compute_unit_price = solders["set_compute_unit_price"]

    token_program_id = Pubkey.from_string("TokenkegQfeZyiNwAJbNbGKPFXCWuBvf9Ss623VQ5DA")
    ata_program_id = Pubkey.from_string("ATokenGPvbdGVxr1b2hvZbsiqW5xWH25efTNsLJA8knL")
    usdc_mint_default = "EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v"

    payer_pubkey = Pubkey.from_string(payer_wallet_address)

    def get_ata(owner: Any, mint: Any) -> Any:
        seeds = [bytes(owner), bytes(token_program_id), bytes(mint)]
        ata, _ = Pubkey.find_program_address(seeds, ata_program_id)
        return ata

    def create_transfer_checked_ix(source: Any, mint: Any, dest: Any, owner: Any, amount: int, decimals: int) -> Any:
        data = bytes([12]) + struct.pack("<Q", amount) + bytes([decimals])
        keys = [
            AccountMeta(source, False, True),
            AccountMeta(mint, False, False),
            AccountMeta(dest, False, True),
            AccountMeta(owner, True, False),
        ]
        return Instruction(token_program_id, data, keys)

    blockhash = _get_recent_blockhash(Hash)

    extra = accept_option.get("extra") or {}
    fee_payer_str = extra.get("feePayer")
    fee_payer = Pubkey.from_string(fee_payer_str) if fee_payer_str else payer_pubkey
    pay_to = Pubkey.from_string(accept_option["payTo"])
    mint = Pubkey.from_string(accept_option.get("asset") or usdc_mint_default)
    amount = int(accept_option["maxAmountRequired"])

    source_ata = get_ata(payer_pubkey, mint)
    dest_ata = get_ata(pay_to, mint)

    instructions = [
        set_compute_unit_limit(200000),
        set_compute_unit_price(1000),
        create_transfer_checked_ix(source_ata, mint, dest_ata, payer_pubkey, amount, 6),
    ]

    message = MessageV0.try_compile(
        fee_payer,
        instructions,
        [],
        blockhash,
    )

    keypair = _load_keypair(Keypair)
    if str(keypair.pubkey()) != str(payer_pubkey):
        raise ValueError(
            "SOLANA_SECRET_KEY does not match payer wallet address. "
            "Set SOLANA_WALLET_ADDRESS to match keypair or use the correct key."
        )

    signers = [keypair]
    if str(fee_payer) != str(payer_pubkey):
        signers.append(NullSigner(fee_payer))

    tx = VersionedTransaction(message, signers)
    return base64.b64encode(bytes(tx)).decode()


def create_solana_xpayment_from_accept(accept_option: Dict[str, Any]) -> str:
    network = str(accept_option.get("network", "")).lower()
    if network != "solana":
        raise ValueError(f"Expected Solana accept option, got network={accept_option.get('network')}")

    if _load_auth_mode() == "awal":
        raise ValueError("AWAL mode currently supports Base payments only")

    if not has_solana_credentials():
        raise ValueError("No Solana signer available. Set SOLANA_SECRET_KEY.")

    payer = load_solana_wallet_address()
    if not payer:
        raise ValueError("Failed to resolve local Solana wallet address")

    signed_tx = _build_transaction_base64(accept_option, payer_wallet_address=payer)

    payload = {
        "x402Version": 1,
        "scheme": "exact",
        "network": "solana",
        "payload": {"transaction": signed_tx},
    }
    return base64.b64encode(json.dumps(payload).encode()).decode()
```

### scripts/topup_endpoint.py

```python
#!/usr/bin/env python3
"""
x402 Endpoint Credit Topup (PROVIDER)

Add credits to YOUR OWN agentic endpoint.

Modes:
- private-key (default): Base + Solana supported
- awal: Base payments via AWAL CLI
"""

import json
import os
import sys

import requests

from awal_bridge import awal_pay_url
from network_selection import pick_payment_option
from solana_signing import create_solana_xpayment_from_accept
from wallet_signing import is_awal_mode, load_wallet_address

API_BASE = "https://api.x402layer.cc"


def _load_api_key() -> str:
    api_key = os.getenv("X_API_KEY") or os.getenv("API_KEY")
    if not api_key:
        try:
            from dotenv import load_dotenv  # type: ignore

            load_dotenv()
            api_key = os.getenv("X_API_KEY") or os.getenv("API_KEY")
        except Exception:
            pass
    if not api_key:
        raise ValueError("Set X_API_KEY (or API_KEY) environment variable")
    return api_key


def topup_endpoint(endpoint_slug: str, amount_usd: float) -> dict:
    if amount_usd <= 0:
        return {"error": "Amount must be positive"}

    api_key = _load_api_key()

    url = f"{API_BASE}/agent/endpoints"
    params = {"slug": endpoint_slug}
    data = {"topup_amount": amount_usd}

    print(f"[PROVIDER] Topping up endpoint: {endpoint_slug}")
    print(f"Amount: ${amount_usd} USD")

    if is_awal_mode():
        wallet = load_wallet_address(required=False)
        headers = {"X-API-Key": api_key}
        if wallet:
            headers["x-wallet-address"] = wallet
        print("Payment mode: AWAL (Base)")
        return awal_pay_url(
            f"{url}?slug={endpoint_slug}",
            method="PUT",
            data=data,
            headers=headers,
        )

    response = requests.put(
        url,
        params=params,
        json=data,
        headers={"X-API-Key": api_key},
        timeout=30,
    )

    if response.status_code != 402:
        if response.status_code == 401:
            return {"error": "Invalid API key. Use the endpoint API key returned at creation time."}
        return {"error": f"Unexpected status: {response.status_code}", "response": response.text}

    challenge = response.json()
    try:
        selected_network, selected_option, signer = pick_payment_option(challenge, context="endpoint topup")
    except ValueError as exc:
        return {"error": str(exc)}

    try:
        if selected_network == "base":
            if signer is None:
                return {"error": "Internal error: missing Base signer"}
            x_payment = signer.create_x402_payment_header(
                pay_to=selected_option["payTo"],
                amount=int(selected_option["maxAmountRequired"]),
            )
        else:
            x_payment = create_solana_xpayment_from_accept(selected_option)
    except Exception as exc:
        return {"error": f"Failed to build {selected_network} payment: {exc}"}

    response = requests.put(
        url,
        params=params,
        json=data,
        headers={
            "X-API-Key": api_key,
            "X-Payment": x_payment,
        },
        timeout=45,
    )

    print(f"Payment network used: {selected_network}")
    print(f"Response: {response.status_code}")

    if response.status_code == 200:
        print("\nCredits added to endpoint")
        return response.json()

    return {"error": response.text}


def main() -> None:
    if len(sys.argv) < 3:
        print("=" * 60)
        print("PROVIDER MODE: Top up YOUR OWN endpoint credits")
        print("=" * 60)
        print("\nUsage: python topup_endpoint.py <your_endpoint_slug> <amount_usd>")
        print("Example: python topup_endpoint.py my-weather-api 10")
        print("\nRequired env: X_API_KEY (or API_KEY)")
        sys.exit(1)

    result = topup_endpoint(sys.argv[1], float(sys.argv[2]))
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(json.dumps({"error": str(exc)}, indent=2))
        sys.exit(1)
```

### scripts/wallet_signing.py

```python
#!/usr/bin/env python3
"""
Shared Base payment signing utilities for x402 scripts.

Modes:
- private-key: local EVM private key signing (existing behavior)
- awal: use Coinbase Agentic Wallet CLI (AWAL) from wrapper helpers
"""

import base64
import json
import os
import secrets
import time
from typing import Any, Dict, Optional

from eth_account import Account

USDC_ADDRESS = "0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913"
USDC_NAME = "USD Coin"
USDC_VERSION = "2"
BASE_CHAIN_ID = 8453


def load_dotenv_if_available() -> None:
    try:
        from dotenv import load_dotenv  # type: ignore

        load_dotenv()
    except Exception:
        pass


def load_auth_mode() -> str:
    """
    Supported values:
    - auto (default): private-key if creds exist, otherwise error
    - private-key: force local EVM key signing
    - awal: force AWAL mode for Base payments
    """
    load_dotenv_if_available()
    if (os.getenv("X402_USE_AWAL") or "").strip() == "1":
        return "awal"
    return (os.getenv("X402_AUTH_MODE") or "auto").strip().lower()


def is_awal_mode() -> bool:
    return load_auth_mode() == "awal"


def load_wallet_address(required: bool = True, allow_awal_fallback: bool = True) -> Optional[str]:
    load_dotenv_if_available()
    wallet = os.getenv("WALLET_ADDRESS")

    if not wallet and allow_awal_fallback and is_awal_mode():
        try:
            from awal_bridge import get_awal_evm_address  # type: ignore

            wallet = get_awal_evm_address(required=False)
        except Exception:
            wallet = None

    if required and not wallet:
        if is_awal_mode() and allow_awal_fallback:
            raise ValueError(
                "Set WALLET_ADDRESS or authenticate AWAL so address can be resolved"
            )
        raise ValueError("Set WALLET_ADDRESS environment variable")
    return wallet


def has_private_key_credentials() -> bool:
    load_dotenv_if_available()
    return bool(os.getenv("PRIVATE_KEY") and os.getenv("WALLET_ADDRESS"))


class PaymentSigner:
    def __init__(self, wallet: str, private_key: str) -> None:
        self.mode = "private-key"
        self.wallet = wallet
        self.private_key = private_key

    def sign_typed_data(self, typed_data: Dict[str, Any]) -> str:
        signed = Account.from_key(self.private_key).sign_typed_data(
            typed_data["domain"],
            {"TransferWithAuthorization": typed_data["types"]["TransferWithAuthorization"]},
            typed_data["message"],
        )
        sig = signed.signature.hex()
        # Ensure 0x prefix for EVM compatibility
        if not sig.startswith("0x"):
            sig = "0x" + sig
        return sig

    def create_x402_payment_payload(
        self,
        pay_to: str,
        amount: int,
        valid_after: int = 0,
        valid_before: Optional[int] = None,
        nonce: Optional[str] = None,
    ) -> Dict[str, Any]:
        if valid_before is None:
            valid_before = int(time.time()) + 3600
        if nonce is None:
            nonce = "0x" + secrets.token_hex(32)

        typed_data = {
            "types": {
                "EIP712Domain": [
                    {"name": "name", "type": "string"},
                    {"name": "version", "type": "string"},
                    {"name": "chainId", "type": "uint256"},
                    {"name": "verifyingContract", "type": "address"},
                ],
                "TransferWithAuthorization": [
                    {"name": "from", "type": "address"},
                    {"name": "to", "type": "address"},
                    {"name": "value", "type": "uint256"},
                    {"name": "validAfter", "type": "uint256"},
                    {"name": "validBefore", "type": "uint256"},
                    {"name": "nonce", "type": "bytes32"},
                ],
            },
            "primaryType": "TransferWithAuthorization",
            "domain": {
                "name": USDC_NAME,
                "version": USDC_VERSION,
                "chainId": BASE_CHAIN_ID,
                "verifyingContract": USDC_ADDRESS,
            },
            "message": {
                "from": self.wallet,
                "to": pay_to,
                "value": amount,
                "validAfter": valid_after,
                "validBefore": valid_before,
                "nonce": nonce,
            },
        }

        signature = self.sign_typed_data(typed_data)

        return {
            "x402Version": 1,
            "scheme": "exact",
            "network": "base",
            "payload": {
                "signature": signature,
                "authorization": {
                    "from": self.wallet,
                    "to": pay_to,
                    "value": str(amount),
                    "validAfter": str(valid_after),
                    "validBefore": str(valid_before),
                    "nonce": nonce,
                },
            },
        }

    def create_x402_payment_header(self, pay_to: str, amount: int) -> str:
        payload = self.create_x402_payment_payload(pay_to=pay_to, amount=amount)
        return base64.b64encode(json.dumps(payload).encode()).decode()


def load_payment_signer() -> PaymentSigner:
    load_dotenv_if_available()

    mode = load_auth_mode()
    if mode == "awal":
        raise ValueError("AWAL mode does not use local Base signer")

    if mode not in ("auto", "private-key"):
        raise ValueError("X402_AUTH_MODE must be one of: auto, private-key, awal")

    wallet = load_wallet_address(required=True, allow_awal_fallback=False)
    private_key = os.getenv("PRIVATE_KEY")

    if not private_key or not wallet:
        raise ValueError("Set PRIVATE_KEY and WALLET_ADDRESS for private-key mode")

    return PaymentSigner(wallet=wallet, private_key=private_key)
```

