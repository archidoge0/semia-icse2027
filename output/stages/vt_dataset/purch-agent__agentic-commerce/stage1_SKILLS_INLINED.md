---
name: purch-api
description: |
  AI-powered shopping API for product search and crypto checkout. Use this skill when:
  - Searching for products from Amazon and Shopify
  - Building shopping assistants or product recommendation features
  - Creating purchase orders with crypto (USDC on Solana or Base)
  - Integrating e-commerce checkout into applications
  - Signing and submitting blockchain transactions for purchases
---

# Purch Public API

Base URL: `https://api.purch.xyz`

## Rate Limits

60 requests/minute per IP. Headers in every response:
- `X-RateLimit-Limit`: Max requests per window
- `X-RateLimit-Remaining`: Requests left
- `X-RateLimit-Reset`: Seconds until reset

## Endpoints

### GET /search - Structured Product Search

Query products with filters.

```bash
curl "https://api.purch.xyz/search?q=headphones&priceMax=100"
```

**Parameters:**
| Param | Type | Required | Description |
|-------|------|----------|-------------|
| q | string | Yes | Search query |
| priceMin | number | No | Minimum price |
| priceMax | number | No | Maximum price |
| brand | string | No | Filter by brand |
| page | number | No | Page number (default: 1) |

**Response:**
```json
{
  "products": [
    {
      "id": "B0CXYZ1234",
      "title": "Sony WH-1000XM5",
      "price": 348.00,
      "currency": "USD",
      "rating": 4.8,
      "reviewCount": 15420,
      "imageUrl": "https://...",
      "productUrl": "https://amazon.com/dp/B0CXYZ1234",
      "source": "amazon"
    }
  ],
  "totalResults": 20,
  "page": 1,
  "hasMore": true
}
```

### POST /shop - AI Shopping Assistant

Natural language product search. Returns 20+ products from both Amazon and Shopify.

```bash
curl -X POST "https://api.purch.xyz/shop" \
  -H "Content-Type: application/json" \
  -d '{"message": "comfortable running shoes under $100"}'
```

**Request Body:**
```json
{
  "message": "comfortable running shoes under $100",
  "context": {
    "priceRange": { "min": 0, "max": 100 },
    "preferences": ["comfortable", "breathable"]
  }
}
```

**Response:**
```json
{
  "reply": "Found 22 running shoes. Top pick: Nike Revolution 6 at $65...",
  "products": [
    {
      "asin": "B09XYZ123",
      "title": "Nike Revolution 6",
      "price": 65.00,
      "currency": "USD",
      "rating": 4.5,
      "reviewCount": 8420,
      "imageUrl": "https://...",
      "productUrl": "https://amazon.com/dp/B09XYZ123",
      "source": "amazon"
    },
    {
      "asin": "gid://shopify/p/abc123",
      "title": "Allbirds Tree Runners",
      "price": 98.00,
      "source": "shopify",
      "productUrl": "https://allbirds.com/products/tree-runners",
      "vendor": "Allbirds"
    }
  ]
}
```

### POST /buy - Create Purchase Order

Create an order and get a transaction to sign. **Chain is auto-detected from wallet format:**
- Solana wallet (base58): `7xKXtg2CW87d97TXJSDpbD5jBkheTqA83TZRuJosgAsU`
- Base/EVM wallet (0x): `0x1234567890abcdef1234567890abcdef12345678`

**Amazon Products (Solana)**:
```bash
curl -X POST "https://api.purch.xyz/buy" \
  -H "Content-Type: application/json" \
  -d '{
    "asin": "B0CXYZ1234",
    "email": "buyer@example.com",
    "walletAddress": "7xKXtg2CW87d97TXJSDpbD5jBkheTqA83TZRuJosgAsU",
    "shippingAddress": {
      "name": "John Doe",
      "line1": "123 Main St",
      "line2": "Apt 4B",
      "city": "New York",
      "state": "NY",
      "postalCode": "10001",
      "country": "US",
      "phone": "+1-555-123-4567"
    }
  }'
```

**Amazon Products (Base)**:
```bash
curl -X POST "https://api.purch.xyz/buy" \
  -H "Content-Type: application/json" \
  -d '{
    "asin": "B0CXYZ1234",
    "email": "buyer@example.com",
    "walletAddress": "0x1234567890abcdef1234567890abcdef12345678",
    "shippingAddress": {
      "name": "John Doe",
      "line1": "123 Main St",
      "city": "New York",
      "state": "NY",
      "postalCode": "10001",
      "country": "US"
    }
  }'
```

**Shopify Products** - Use `productUrl` AND `variantId`:
```bash
curl -X POST "https://api.purch.xyz/buy" \
  -H "Content-Type: application/json" \
  -d '{
    "productUrl": "https://store.com/products/item-name",
    "variantId": "41913945718867",
    "email": "buyer@example.com",
    "walletAddress": "7xKXtg2CW87d97TXJSDpbD5jBkheTqA83TZRuJosgAsU",
    "shippingAddress": {
      "name": "John Doe",
      "line1": "123 Main St",
      "city": "New York",
      "state": "NY",
      "postalCode": "10001",
      "country": "US"
    }
  }'
```

**Response:**
```json
{
  "orderId": "550e8400-e29b-41d4-a716-446655440000",
  "status": "awaiting-payment",
  "serializedTransaction": "NwbtPCP62oXk5fmSrgT...",
  "product": {
    "title": "Sony WH-1000XM5",
    "imageUrl": "https://...",
    "price": { "amount": "348.00", "currency": "usdc" }
  },
  "totalPrice": { "amount": "348.00", "currency": "usdc" },
  "checkoutUrl": "https://www.crossmint.com/checkout/550e8400..."
}
```

## CLI Scripts

This skill includes ready-to-use CLI scripts for all endpoints. Available in Python and TypeScript/Bun.

**Dependencies (Solana):**
```bash
# Python
pip install solana solders base58

# TypeScript/Bun
bun add @solana/web3.js bs58
```

**Dependencies (Base/EVM):**
```bash
# TypeScript/Bun
bun add viem
```

### Search Products

```bash
# Python
python scripts/search.py "wireless headphones" --price-max 100
python scripts/search.py "running shoes" --brand Nike --page 2

# TypeScript
bun run scripts/search.ts "wireless headphones" --price-max 100
```

### AI Shopping Assistant

```bash
# Python
python scripts/shop.py "comfortable running shoes under $100"

# TypeScript
bun run scripts/shop.ts "wireless headphones with good noise cancellation"
```

### Create Order (without signing)

```bash
# Amazon by ASIN
python scripts/buy.py --asin B0CXYZ1234 --email buyer@example.com \
  --wallet 7xKXtg... --address "John Doe,123 Main St,New York,NY,10001,US"

# Shopify product
bun run scripts/buy.ts --url "https://store.com/products/item" --variant 41913945718867 \
  --email buyer@example.com --wallet 7xKXtg... --address "John Doe,123 Main St,NYC,NY,10001,US"
```

Address format: `Name,Line1,City,State,PostalCode,Country[,Line2][,Phone]`

### Create Order AND Sign Transaction (Solana)

End-to-end purchase flow - creates order and signs/submits the Solana transaction:

```bash
# Python
python scripts/buy_and_sign.py --asin B0CXYZ1234 --email buyer@example.com \
  --wallet 7xKXtg... --private-key 5abc123... \
  --address "John Doe,123 Main St,New York,NY,10001,US"

# TypeScript
bun run scripts/buy_and_sign.ts --url "https://store.com/products/item" --variant 41913945718867 \
  --email buyer@example.com --wallet 7xKXtg... --private-key 5abc123... \
  --address "John Doe,123 Main St,NYC,NY,10001,US"
```

### Create Order AND Sign Transaction (Base)

End-to-end purchase flow using Base/EVM wallet:

```bash
bun run scripts/buy_and_sign_base.ts --asin B0CXYZ1234 --email buyer@example.com \
  --wallet 0x1234567890abcdef1234567890abcdef12345678 \
  --private-key 0xabc123... \
  --address "John Doe,123 Main St,New York,NY,10001,US"
```

### Sign Transaction Only (Solana)

If you already have a `serializedTransaction` from the `/buy` endpoint:

```bash
# Python
python scripts/sign_transaction.py "<serialized_tx>" "<private_key_base58>"

# TypeScript
bun run scripts/sign_transaction.ts "<serialized_tx>" "<private_key_base58>"
```

### Sign Transaction Only (Base)

```bash
bun run scripts/sign_transaction_base.ts "<serialized_tx_hex>" "<private_key_hex>"
```

**Output (Solana):**
```
✅ Transaction successful!
   Signature: 5UfgJ3vN...
   Explorer:  https://solscan.io/tx/5UfgJ3vN...
```

**Output (Base):**
```
✅ Transaction successful!
   Hash:     0x1234...
   Explorer: https://basescan.org/tx/0x1234...
```

## Signing Transactions Programmatically

For custom integrations without using the bundled scripts:

### JavaScript/TypeScript

```typescript
import { Connection, Transaction, clusterApiUrl } from "@solana/web3.js";
import bs58 from "bs58";

async function signAndSendTransaction(
  serializedTransaction: string,
  wallet: { signTransaction: (tx: Transaction) => Promise<Transaction> }
) {
  // Decode the base58 transaction
  const transactionBuffer = bs58.decode(serializedTransaction);
  const transaction = Transaction.from(transactionBuffer);

  // Sign with user's wallet (e.g., Phantom, Solflare)
  const signedTransaction = await wallet.signTransaction(transaction);

  // Send to Solana network
  const connection = new Connection(clusterApiUrl("mainnet-beta"));
  const signature = await connection.sendRawTransaction(
    signedTransaction.serialize()
  );

  // Confirm transaction
  await connection.confirmTransaction(signature, "confirmed");

  return signature;
}
```

### React with Wallet Adapter

```typescript
import { useWallet, useConnection } from "@solana/wallet-adapter-react";
import { Transaction } from "@solana/web3.js";
import bs58 from "bs58";

function CheckoutButton({ serializedTransaction }: { serializedTransaction: string }) {
  const { signTransaction, publicKey } = useWallet();
  const { connection } = useConnection();

  const handlePayment = async () => {
    if (!signTransaction || !publicKey) {
      throw new Error("Wallet not connected");
    }

    // Decode and sign
    const tx = Transaction.from(bs58.decode(serializedTransaction));
    const signed = await signTransaction(tx);

    // Send and confirm
    const sig = await connection.sendRawTransaction(signed.serialize());
    await connection.confirmTransaction(sig, "confirmed");

    console.log("Payment complete:", sig);
  };

  return <button onClick={handlePayment}>Pay with USDC</button>;
}
```

### Python (with solana-py)

```python
import base58
from solana.rpc.api import Client
from solana.transaction import Transaction
from solders.keypair import Keypair

def sign_and_send(serialized_tx: str, keypair: Keypair) -> str:
    # Decode base58 transaction
    tx_bytes = base58.b58decode(serialized_tx)
    transaction = Transaction.deserialize(tx_bytes)

    # Sign
    transaction.sign(keypair)

    # Send
    client = Client("https://api.mainnet-beta.solana.com")
    result = client.send_transaction(transaction)

    return result.value  # transaction signature
```

## Signing Base/EVM Transactions

For Base chain orders, the `serializedTransaction` is an EVM transaction that needs to be signed with an EVM wallet.

### TypeScript with viem

```typescript
import { createWalletClient, http, parseTransaction } from "viem";
import { base } from "viem/chains";
import { privateKeyToAccount } from "viem/accounts";

async function signAndSendBaseTransaction(
  serializedTransaction: string,
  privateKey: `0x${string}`
) {
  const account = privateKeyToAccount(privateKey);

  const client = createWalletClient({
    account,
    chain: base,
    transport: http(),
  });

  // Parse and send the serialized transaction
  const tx = parseTransaction(serializedTransaction as `0x${string}`);
  const hash = await client.sendTransaction(tx);

  console.log("Transaction hash:", hash);
  console.log("Explorer: https://basescan.org/tx/" + hash);

  return hash;
}
```

### React with wagmi

```typescript
import { useSendTransaction } from "wagmi";
import { parseTransaction } from "viem";

function CheckoutButton({ serializedTransaction }: { serializedTransaction: string }) {
  const { sendTransaction } = useSendTransaction();

  const handlePayment = async () => {
    const tx = parseTransaction(serializedTransaction as `0x${string}`);
    sendTransaction(tx);
  };

  return <button onClick={handlePayment}>Pay with USDC on Base</button>;
}
```

## Complete Checkout Flow (Solana)

```typescript
// 1. Search for products
const searchResponse = await fetch("https://api.purch.xyz/shop", {
  method: "POST",
  headers: { "Content-Type": "application/json" },
  body: JSON.stringify({ message: "wireless headphones under $100" })
});
const { products, reply } = await searchResponse.json();

// 2. User selects a product, create order (Solana wallet)
const orderResponse = await fetch("https://api.purch.xyz/buy", {
  method: "POST",
  headers: { "Content-Type": "application/json" },
  body: JSON.stringify({
    asin: products[0].asin,
    email: "buyer@example.com",
    walletAddress: wallet.publicKey.toBase58(), // Solana address
    shippingAddress: {
      name: "John Doe",
      line1: "123 Main St",
      city: "New York",
      state: "NY",
      postalCode: "10001",
      country: "US"
    }
  })
});
const { orderId, serializedTransaction, checkoutUrl } = await orderResponse.json();

// 3. Sign and send Solana transaction
const tx = Transaction.from(bs58.decode(serializedTransaction));
const signed = await wallet.signTransaction(tx);
const signature = await connection.sendRawTransaction(signed.serialize());
await connection.confirmTransaction(signature, "confirmed");

console.log(`Order ${orderId} paid. Tx: ${signature}`);
```

## Complete Checkout Flow (Base)

```typescript
import { parseTransaction } from "viem";

// 1. Search for products
const searchResponse = await fetch("https://api.purch.xyz/shop", {
  method: "POST",
  headers: { "Content-Type": "application/json" },
  body: JSON.stringify({ message: "wireless headphones under $100" })
});
const { products } = await searchResponse.json();

// 2. User selects a product, create order (EVM wallet)
const orderResponse = await fetch("https://api.purch.xyz/buy", {
  method: "POST",
  headers: { "Content-Type": "application/json" },
  body: JSON.stringify({
    asin: products[0].asin,
    email: "buyer@example.com",
    walletAddress: "0x1234...", // Base/EVM address - chain auto-detected
    shippingAddress: {
      name: "John Doe",
      line1: "123 Main St",
      city: "New York",
      state: "NY",
      postalCode: "10001",
      country: "US"
    }
  })
});
const { orderId, serializedTransaction } = await orderResponse.json();

// 3. Sign and send Base transaction
const tx = parseTransaction(serializedTransaction as `0x${string}`);
const hash = await walletClient.sendTransaction(tx);

console.log(`Order ${orderId} paid. Tx: ${hash}`);
```

## Fallback: Browser Checkout

If wallet signing fails or isn't available, redirect to `checkoutUrl` for browser-based payment:

```typescript
if (!wallet.connected) {
  window.open(checkoutUrl, "_blank");
}
```

## Error Handling

All endpoints return errors as:
```json
{
  "code": "VALIDATION_ERROR",
  "message": "Invalid email format",
  "details": { "field": "email" }
}
```

Common error codes:
- `VALIDATION_ERROR` (400) - Invalid request parameters
- `NOT_FOUND` (404) - Product not found
- `RATE_LIMITED` (429) - Too many requests
- `INTERNAL_ERROR` (500) - Server error

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "purch-agent",
  "slug": "agentic-commerce",
  "displayName": "Agentic Commerce - Buy IRL Items With USDC",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1769890531594,
    "commit": "https://github.com/clawdbot/skills/commit/96deffc7c662c9c994e1a3318ab64d53378e81b3"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1769827270474,
      "commit": "https://github.com/clawdbot/skills/commit/4e990365cb175dc60af7965375c04b1bdd0b81c3"
    }
  ]
}
```

### scripts/buy.py

```python
#!/usr/bin/env python3
"""
Create a purchase order (without signing the transaction).

Usage:
    # Amazon product (by ASIN)
    python buy.py --asin B0CXYZ1234 --email buyer@example.com --wallet 7xKXtg... --address "John Doe,123 Main St,New York,NY,10001,US"

    # Amazon product (by URL)
    python buy.py --url "https://amazon.com/dp/B0CXYZ1234" --email buyer@example.com --wallet 7xKXtg... --address "..."

    # Shopify product (requires URL + variant)
    python buy.py --url "https://store.com/products/item" --variant 41913945718867 --email buyer@example.com --wallet 7xKXtg... --address "..."

Address format: "Name,Line1,City,State,PostalCode,Country[,Line2][,Phone]"
"""

import argparse
import json
import sys
import urllib.request
import urllib.error

BASE_URL = "https://api.purch.xyz"


def parse_address(address_str: str) -> dict:
    """Parse address string into dict. Format: Name,Line1,City,State,PostalCode,Country[,Line2][,Phone]"""
    parts = address_str.split(",")
    if len(parts) < 6:
        raise ValueError("Address must have at least: Name,Line1,City,State,PostalCode,Country")

    address = {
        "name": parts[0].strip(),
        "line1": parts[1].strip(),
        "city": parts[2].strip(),
        "state": parts[3].strip(),
        "postalCode": parts[4].strip(),
        "country": parts[5].strip(),
    }

    if len(parts) > 6:
        address["line2"] = parts[6].strip()
    if len(parts) > 7:
        address["phone"] = parts[7].strip()

    return address


def create_order(
    email: str,
    wallet_address: str,
    shipping_address: dict,
    asin: str | None = None,
    product_url: str | None = None,
    variant_id: str | None = None,
) -> dict:
    """Create a purchase order."""
    payload = {
        "email": email,
        "walletAddress": wallet_address,
        "shippingAddress": shipping_address,
    }

    if asin:
        payload["asin"] = asin
    if product_url:
        payload["productUrl"] = product_url
    if variant_id:
        payload["variantId"] = variant_id

    data = json.dumps(payload).encode("utf-8")

    try:
        req = urllib.request.Request(
            f"{BASE_URL}/buy",
            data=data,
            headers={"Content-Type": "application/json"},
            method="POST"
        )
        with urllib.request.urlopen(req, timeout=60) as response:
            return json.loads(response.read().decode())
    except urllib.error.HTTPError as e:
        error_body = e.read().decode() if e.fp else ""
        return {"error": f"HTTP {e.code}: {error_body}"}
    except Exception as e:
        return {"error": str(e)}


def main():
    parser = argparse.ArgumentParser(description="Create a purchase order on Purch API")
    parser.add_argument("--asin", help="Amazon ASIN (for Amazon products)")
    parser.add_argument("--url", help="Product URL (Amazon or Shopify)")
    parser.add_argument("--variant", help="Variant ID (required for Shopify)")
    parser.add_argument("--email", required=True, help="Buyer email address")
    parser.add_argument("--wallet", required=True, help="Solana wallet address")
    parser.add_argument("--address", required=True, help="Shipping address: Name,Line1,City,State,PostalCode,Country[,Line2][,Phone]")
    parser.add_argument("--json", action="store_true", help="Output raw JSON")

    args = parser.parse_args()

    if not args.asin and not args.url:
        print("❌ Error: Either --asin or --url is required")
        sys.exit(1)

    try:
        shipping_address = parse_address(args.address)
    except ValueError as e:
        print(f"❌ Error: {e}")
        sys.exit(1)

    result = create_order(
        email=args.email,
        wallet_address=args.wallet,
        shipping_address=shipping_address,
        asin=args.asin,
        product_url=args.url,
        variant_id=args.variant,
    )

    if args.json:
        print(json.dumps(result, indent=2))
        return

    if "error" in result:
        print(f"❌ Error: {result['error']}")
        sys.exit(1)

    print("✅ Order created successfully!")
    print(f"   Order ID: {result.get('orderId', 'N/A')}")
    print(f"   Status: {result.get('status', 'N/A')}")

    product = result.get("product", {})
    if product:
        print(f"   Product: {product.get('title', 'N/A')}")

    total_price = result.get("totalPrice", {})
    if total_price:
        print(f"   Total: {total_price.get('amount', 'N/A')} {total_price.get('currency', 'USDC').upper()}")

    print()
    print("📝 Next step: Sign the serialized transaction to complete payment")
    print(f"   Transaction: {result.get('serializedTransaction', 'N/A')[:50]}...")

    checkout_url = result.get("checkoutUrl")
    if checkout_url:
        print()
        print(f"🌐 Or pay via browser: {checkout_url}")


if __name__ == "__main__":
    main()
```

### scripts/buy.ts

```typescript
#!/usr/bin/env bun
/**
 * Create a purchase order (without signing the transaction).
 *
 * Usage:
 *   # Amazon product (by ASIN)
 *   bun run buy.ts --asin B0CXYZ1234 --email buyer@example.com --wallet 7xKXtg... --address "John Doe,123 Main St,New York,NY,10001,US"
 *
 *   # Amazon product (by URL)
 *   bun run buy.ts --url "https://amazon.com/dp/B0CXYZ1234" --email buyer@example.com --wallet 7xKXtg... --address "..."
 *
 *   # Shopify product (requires URL + variant)
 *   bun run buy.ts --url "https://store.com/products/item" --variant 41913945718867 --email buyer@example.com --wallet 7xKXtg... --address "..."
 *
 * Address format: "Name,Line1,City,State,PostalCode,Country[,Line2][,Phone]"
 */

const BASE_URL = "https://api.purch.xyz";

interface ShippingAddress {
  name: string;
  line1: string;
  line2?: string;
  city: string;
  state: string;
  postalCode: string;
  country: string;
  phone?: string;
}

interface OrderResponse {
  orderId: string;
  status: string;
  serializedTransaction: string;
  product: {
    title: string;
    imageUrl?: string;
    price: { amount: string; currency: string };
  };
  totalPrice: { amount: string; currency: string };
  checkoutUrl: string;
}

function parseAddress(addressStr: string): ShippingAddress {
  const parts = addressStr.split(",").map((p) => p.trim());
  if (parts.length < 6) {
    throw new Error("Address must have at least: Name,Line1,City,State,PostalCode,Country");
  }

  const address: ShippingAddress = {
    name: parts[0],
    line1: parts[1],
    city: parts[2],
    state: parts[3],
    postalCode: parts[4],
    country: parts[5],
  };

  if (parts[6]) address.line2 = parts[6];
  if (parts[7]) address.phone = parts[7];

  return address;
}

async function createOrder(params: {
  email: string;
  walletAddress: string;
  shippingAddress: ShippingAddress;
  asin?: string;
  productUrl?: string;
  variantId?: string;
}): Promise<OrderResponse> {
  const response = await fetch(`${BASE_URL}/buy`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(params),
  });

  if (!response.ok) {
    const error = await response.text();
    throw new Error(`HTTP ${response.status}: ${error}`);
  }

  return response.json();
}

function parseArgs(args: string[]): {
  asin?: string;
  url?: string;
  variant?: string;
  email?: string;
  wallet?: string;
  address?: string;
  json?: boolean;
} {
  const result: ReturnType<typeof parseArgs> = {};
  let i = 0;

  while (i < args.length) {
    const arg = args[i];
    if (arg === "--asin" && args[i + 1]) result.asin = args[++i];
    else if (arg === "--url" && args[i + 1]) result.url = args[++i];
    else if (arg === "--variant" && args[i + 1]) result.variant = args[++i];
    else if (arg === "--email" && args[i + 1]) result.email = args[++i];
    else if (arg === "--wallet" && args[i + 1]) result.wallet = args[++i];
    else if (arg === "--address" && args[i + 1]) result.address = args[++i];
    else if (arg === "--json") result.json = true;
    i++;
  }

  return result;
}

async function main() {
  const args = process.argv.slice(2);

  if (args.length === 0 || args[0] === "--help") {
    console.log(`
Usage: bun run buy.ts [options]

Options:
  --asin <asin>       Amazon ASIN (for Amazon products)
  --url <url>         Product URL (Amazon or Shopify)
  --variant <id>      Variant ID (required for Shopify)
  --email <email>     Buyer email address (required)
  --wallet <address>  Solana wallet address (required)
  --address <addr>    Shipping address (required)
  --json              Output raw JSON

Address format: "Name,Line1,City,State,PostalCode,Country[,Line2][,Phone]"

Examples:
  # Amazon by ASIN
  bun run buy.ts --asin B0CXYZ1234 --email me@example.com --wallet 7xKXtg... --address "John Doe,123 Main St,NYC,NY,10001,US"

  # Shopify product
  bun run buy.ts --url "https://store.com/products/item" --variant 41913945718867 --email me@example.com --wallet 7xKXtg... --address "..."
    `);
    process.exit(0);
  }

  const options = parseArgs(args);

  if (!options.asin && !options.url) {
    console.error("❌ Error: Either --asin or --url is required");
    process.exit(1);
  }
  if (!options.email || !options.wallet || !options.address) {
    console.error("❌ Error: --email, --wallet, and --address are required");
    process.exit(1);
  }

  let shippingAddress: ShippingAddress;
  try {
    shippingAddress = parseAddress(options.address);
  } catch (e) {
    console.error(`❌ Error: ${e}`);
    process.exit(1);
  }

  try {
    const result = await createOrder({
      email: options.email,
      walletAddress: options.wallet,
      shippingAddress,
      asin: options.asin,
      productUrl: options.url,
      variantId: options.variant,
    });

    if (options.json) {
      console.log(JSON.stringify(result, null, 2));
      return;
    }

    console.log("✅ Order created successfully!");
    console.log(`   Order ID: ${result.orderId}`);
    console.log(`   Status: ${result.status}`);
    console.log(`   Product: ${result.product?.title ?? "N/A"}`);
    console.log(`   Total: ${result.totalPrice?.amount ?? "N/A"} ${(result.totalPrice?.currency ?? "USDC").toUpperCase()}`);
    console.log();
    console.log("📝 Next step: Sign the serialized transaction to complete payment");
    console.log(`   Transaction: ${result.serializedTransaction.slice(0, 50)}...`);

    if (result.checkoutUrl) {
      console.log();
      console.log(`🌐 Or pay via browser: ${result.checkoutUrl}`);
    }
  } catch (error) {
    console.error(`❌ Error: ${error}`);
    process.exit(1);
  }
}

main();
```

### scripts/buy_and_sign.py

```python
#!/usr/bin/env python3
"""
Create a purchase order AND sign/submit the Solana transaction.

Usage:
    # Amazon product (by ASIN)
    python buy_and_sign.py --asin B0CXYZ1234 --email buyer@example.com --wallet 7xKXtg... --private-key 5abc... --address "John Doe,123 Main St,New York,NY,10001,US"

    # Shopify product (requires URL + variant)
    python buy_and_sign.py --url "https://store.com/products/item" --variant 41913945718867 --email buyer@example.com --wallet 7xKXtg... --private-key 5abc... --address "..."

Address format: "Name,Line1,City,State,PostalCode,Country[,Line2][,Phone]"

Required packages:
    pip install solana solders base58
"""

import argparse
import json
import sys
import urllib.request
import urllib.error

BASE_URL = "https://api.purch.xyz"


def parse_address(address_str: str) -> dict:
    """Parse address string into dict."""
    parts = address_str.split(",")
    if len(parts) < 6:
        raise ValueError("Address must have at least: Name,Line1,City,State,PostalCode,Country")

    address = {
        "name": parts[0].strip(),
        "line1": parts[1].strip(),
        "city": parts[2].strip(),
        "state": parts[3].strip(),
        "postalCode": parts[4].strip(),
        "country": parts[5].strip(),
    }

    if len(parts) > 6:
        address["line2"] = parts[6].strip()
    if len(parts) > 7:
        address["phone"] = parts[7].strip()

    return address


def create_order(
    email: str,
    wallet_address: str,
    shipping_address: dict,
    asin: str | None = None,
    product_url: str | None = None,
    variant_id: str | None = None,
) -> dict:
    """Create a purchase order."""
    payload = {
        "email": email,
        "walletAddress": wallet_address,
        "shippingAddress": shipping_address,
    }

    if asin:
        payload["asin"] = asin
    if product_url:
        payload["productUrl"] = product_url
    if variant_id:
        payload["variantId"] = variant_id

    data = json.dumps(payload).encode("utf-8")

    try:
        req = urllib.request.Request(
            f"{BASE_URL}/buy",
            data=data,
            headers={"Content-Type": "application/json"},
            method="POST"
        )
        with urllib.request.urlopen(req, timeout=60) as response:
            return json.loads(response.read().decode())
    except urllib.error.HTTPError as e:
        error_body = e.read().decode() if e.fp else ""
        return {"error": f"HTTP {e.code}: {error_body}"}
    except Exception as e:
        return {"error": str(e)}


def sign_and_send_transaction(
    serialized_tx: str,
    private_key: str,
    rpc_url: str = "https://api.mainnet-beta.solana.com"
) -> dict:
    """Sign and submit a Solana transaction."""
    try:
        import base58
        from solders.keypair import Keypair
        from solders.transaction import VersionedTransaction
        from solana.rpc.api import Client
        from solana.rpc.commitment import Confirmed
    except ImportError:
        return {"error": "Missing packages. Run: pip install solana solders base58"}

    # Decode private key
    try:
        key_bytes = base58.b58decode(private_key)
        keypair = Keypair.from_bytes(key_bytes)
    except Exception as e:
        return {"error": f"Invalid private key: {e}"}

    # Decode transaction
    try:
        tx_bytes = base58.b58decode(serialized_tx)
        transaction = VersionedTransaction.from_bytes(tx_bytes)
    except Exception as e:
        return {"error": f"Invalid transaction: {e}"}

    # Sign
    try:
        transaction.sign([keypair])
    except Exception as e:
        return {"error": f"Failed to sign: {e}"}

    # Send
    client = Client(rpc_url)

    try:
        result = client.send_transaction(transaction)
        signature = str(result.value)
        client.confirm_transaction(signature, commitment=Confirmed)

        return {
            "success": True,
            "signature": signature,
            "explorer_url": f"https://solscan.io/tx/{signature}"
        }
    except Exception as e:
        return {"error": f"Transaction failed: {e}"}


def main():
    parser = argparse.ArgumentParser(description="Create order and sign transaction")
    parser.add_argument("--asin", help="Amazon ASIN")
    parser.add_argument("--url", help="Product URL (Amazon or Shopify)")
    parser.add_argument("--variant", help="Variant ID (required for Shopify)")
    parser.add_argument("--email", required=True, help="Buyer email")
    parser.add_argument("--wallet", required=True, help="Solana wallet address")
    parser.add_argument("--private-key", required=True, help="Base58 private key for signing")
    parser.add_argument("--address", required=True, help="Shipping address")
    parser.add_argument("--rpc-url", default="https://api.mainnet-beta.solana.com", help="Solana RPC URL")
    parser.add_argument("--json", action="store_true", help="Output raw JSON")

    args = parser.parse_args()

    if not args.asin and not args.url:
        print("❌ Error: Either --asin or --url is required")
        sys.exit(1)

    try:
        shipping_address = parse_address(args.address)
    except ValueError as e:
        print(f"❌ Error: {e}")
        sys.exit(1)

    # Step 1: Create order
    print("📦 Creating order...")
    order_result = create_order(
        email=args.email,
        wallet_address=args.wallet,
        shipping_address=shipping_address,
        asin=args.asin,
        product_url=args.url,
        variant_id=args.variant,
    )

    if "error" in order_result:
        if args.json:
            print(json.dumps(order_result, indent=2))
        else:
            print(f"❌ Order creation failed: {order_result['error']}")
        sys.exit(1)

    order_id = order_result.get("orderId")
    serialized_tx = order_result.get("serializedTransaction")
    product = order_result.get("product", {})
    total_price = order_result.get("totalPrice", {})

    print(f"✅ Order created: {order_id}")
    print(f"   Product: {product.get('title', 'N/A')}")
    print(f"   Total: {total_price.get('amount', 'N/A')} {total_price.get('currency', 'USDC').upper()}")
    print()

    # Step 2: Sign and submit transaction
    print("🔐 Signing and submitting transaction...")
    tx_result = sign_and_send_transaction(serialized_tx, args.private_key, args.rpc_url)

    if args.json:
        print(json.dumps({"order": order_result, "transaction": tx_result}, indent=2))
        return

    if "error" in tx_result:
        print(f"❌ Transaction failed: {tx_result['error']}")
        print()
        print(f"🌐 You can complete payment via browser: {order_result.get('checkoutUrl')}")
        sys.exit(1)

    print("✅ Payment complete!")
    print(f"   Signature: {tx_result['signature']}")
    print(f"   Explorer:  {tx_result['explorer_url']}")


if __name__ == "__main__":
    main()
```

### scripts/buy_and_sign.ts

```typescript
#!/usr/bin/env bun
/**
 * Create a purchase order AND sign/submit the Solana transaction.
 *
 * Usage:
 *   # Amazon product (by ASIN)
 *   bun run buy_and_sign.ts --asin B0CXYZ1234 --email buyer@example.com --wallet 7xKXtg... --private-key 5abc... --address "John Doe,123 Main St,New York,NY,10001,US"
 *
 *   # Shopify product (requires URL + variant)
 *   bun run buy_and_sign.ts --url "https://store.com/products/item" --variant 41913945718867 --email buyer@example.com --wallet 7xKXtg... --private-key 5abc... --address "..."
 *
 * Required packages:
 *   bun add @solana/web3.js bs58
 */

import { Connection, Keypair, VersionedTransaction, clusterApiUrl } from "@solana/web3.js";
import bs58 from "bs58";

const BASE_URL = "https://api.purch.xyz";

interface ShippingAddress {
  name: string;
  line1: string;
  line2?: string;
  city: string;
  state: string;
  postalCode: string;
  country: string;
  phone?: string;
}

interface OrderResponse {
  orderId: string;
  status: string;
  serializedTransaction: string;
  product: {
    title: string;
    imageUrl?: string;
    price: { amount: string; currency: string };
  };
  totalPrice: { amount: string; currency: string };
  checkoutUrl: string;
}

function parseAddress(addressStr: string): ShippingAddress {
  const parts = addressStr.split(",").map((p) => p.trim());
  if (parts.length < 6) {
    throw new Error("Address must have at least: Name,Line1,City,State,PostalCode,Country");
  }

  const address: ShippingAddress = {
    name: parts[0],
    line1: parts[1],
    city: parts[2],
    state: parts[3],
    postalCode: parts[4],
    country: parts[5],
  };

  if (parts[6]) address.line2 = parts[6];
  if (parts[7]) address.phone = parts[7];

  return address;
}

async function createOrder(params: {
  email: string;
  walletAddress: string;
  shippingAddress: ShippingAddress;
  asin?: string;
  productUrl?: string;
  variantId?: string;
}): Promise<OrderResponse> {
  const response = await fetch(`${BASE_URL}/buy`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(params),
  });

  if (!response.ok) {
    const error = await response.text();
    throw new Error(`HTTP ${response.status}: ${error}`);
  }

  return response.json();
}

async function signAndSendTransaction(
  serializedTx: string,
  privateKey: string,
  rpcUrl: string = clusterApiUrl("mainnet-beta")
): Promise<{ success: boolean; signature?: string; explorerUrl?: string; error?: string }> {
  // Decode private key
  let keypair: Keypair;
  try {
    const keyBytes = bs58.decode(privateKey);
    keypair = Keypair.fromSecretKey(keyBytes);
  } catch (e) {
    return { success: false, error: `Invalid private key: ${e}` };
  }

  // Decode transaction
  let transaction: VersionedTransaction;
  try {
    const txBytes = bs58.decode(serializedTx);
    transaction = VersionedTransaction.deserialize(txBytes);
  } catch (e) {
    return { success: false, error: `Invalid transaction: ${e}` };
  }

  // Sign
  try {
    transaction.sign([keypair]);
  } catch (e) {
    return { success: false, error: `Failed to sign: ${e}` };
  }

  // Send
  const connection = new Connection(rpcUrl, "confirmed");

  try {
    const signature = await connection.sendRawTransaction(transaction.serialize(), {
      skipPreflight: false,
    });
    await connection.confirmTransaction(signature, "confirmed");

    return {
      success: true,
      signature,
      explorerUrl: `https://solscan.io/tx/${signature}`,
    };
  } catch (e) {
    return { success: false, error: `Transaction failed: ${e}` };
  }
}

function parseArgs(args: string[]): {
  asin?: string;
  url?: string;
  variant?: string;
  email?: string;
  wallet?: string;
  privateKey?: string;
  address?: string;
  rpcUrl?: string;
  json?: boolean;
} {
  const result: ReturnType<typeof parseArgs> = {};
  let i = 0;

  while (i < args.length) {
    const arg = args[i];
    if (arg === "--asin" && args[i + 1]) result.asin = args[++i];
    else if (arg === "--url" && args[i + 1]) result.url = args[++i];
    else if (arg === "--variant" && args[i + 1]) result.variant = args[++i];
    else if (arg === "--email" && args[i + 1]) result.email = args[++i];
    else if (arg === "--wallet" && args[i + 1]) result.wallet = args[++i];
    else if (arg === "--private-key" && args[i + 1]) result.privateKey = args[++i];
    else if (arg === "--address" && args[i + 1]) result.address = args[++i];
    else if (arg === "--rpc-url" && args[i + 1]) result.rpcUrl = args[++i];
    else if (arg === "--json") result.json = true;
    i++;
  }

  return result;
}

async function main() {
  const args = process.argv.slice(2);

  if (args.length === 0 || args[0] === "--help") {
    console.log(`
Usage: bun run buy_and_sign.ts [options]

Options:
  --asin <asin>           Amazon ASIN
  --url <url>             Product URL (Amazon or Shopify)
  --variant <id>          Variant ID (required for Shopify)
  --email <email>         Buyer email (required)
  --wallet <address>      Solana wallet address (required)
  --private-key <key>     Base58 private key for signing (required)
  --address <addr>        Shipping address (required)
  --rpc-url <url>         Solana RPC URL (default: mainnet-beta)
  --json                  Output raw JSON

Address format: "Name,Line1,City,State,PostalCode,Country[,Line2][,Phone]"
    `);
    process.exit(0);
  }

  const options = parseArgs(args);

  if (!options.asin && !options.url) {
    console.error("❌ Error: Either --asin or --url is required");
    process.exit(1);
  }
  if (!options.email || !options.wallet || !options.privateKey || !options.address) {
    console.error("❌ Error: --email, --wallet, --private-key, and --address are required");
    process.exit(1);
  }

  let shippingAddress: ShippingAddress;
  try {
    shippingAddress = parseAddress(options.address);
  } catch (e) {
    console.error(`❌ Error: ${e}`);
    process.exit(1);
  }

  try {
    // Step 1: Create order
    console.log("📦 Creating order...");
    const orderResult = await createOrder({
      email: options.email,
      walletAddress: options.wallet,
      shippingAddress,
      asin: options.asin,
      productUrl: options.url,
      variantId: options.variant,
    });

    console.log(`✅ Order created: ${orderResult.orderId}`);
    console.log(`   Product: ${orderResult.product?.title ?? "N/A"}`);
    console.log(`   Total: ${orderResult.totalPrice?.amount ?? "N/A"} ${(orderResult.totalPrice?.currency ?? "USDC").toUpperCase()}`);
    console.log();

    // Step 2: Sign and submit transaction
    console.log("🔐 Signing and submitting transaction...");
    const txResult = await signAndSendTransaction(
      orderResult.serializedTransaction,
      options.privateKey,
      options.rpcUrl || clusterApiUrl("mainnet-beta")
    );

    if (options.json) {
      console.log(JSON.stringify({ order: orderResult, transaction: txResult }, null, 2));
      return;
    }

    if (!txResult.success) {
      console.error(`❌ Transaction failed: ${txResult.error}`);
      console.log();
      console.log(`🌐 You can complete payment via browser: ${orderResult.checkoutUrl}`);
      process.exit(1);
    }

    console.log("✅ Payment complete!");
    console.log(`   Signature: ${txResult.signature}`);
    console.log(`   Explorer:  ${txResult.explorerUrl}`);
  } catch (error) {
    console.error(`❌ Error: ${error}`);
    process.exit(1);
  }
}

main();
```

### scripts/buy_and_sign_base.ts

```typescript
#!/usr/bin/env bun
/**
 * Create a purchase order AND sign/submit the Base/EVM transaction.
 *
 * Usage:
 *   # Amazon product (by ASIN)
 *   bun run buy_and_sign_base.ts --asin B0CXYZ1234 --email buyer@example.com --wallet 0x1234... --private-key 0xabc... --address "John Doe,123 Main St,New York,NY,10001,US"
 *
 *   # Shopify product (requires URL + variant)
 *   bun run buy_and_sign_base.ts --url "https://store.com/products/item" --variant 41913945718867 --email buyer@example.com --wallet 0x1234... --private-key 0xabc... --address "..."
 *
 * Required packages:
 *   bun add viem
 */

import {
  createWalletClient,
  http,
  parseTransaction,
  type TransactionSerializable,
} from "viem";
import { base } from "viem/chains";
import { privateKeyToAccount } from "viem/accounts";

const BASE_URL = "https://api.purch.xyz";

interface ShippingAddress {
  name: string;
  line1: string;
  line2?: string;
  city: string;
  state: string;
  postalCode: string;
  country: string;
  phone?: string;
}

interface OrderResponse {
  orderId: string;
  status: string;
  serializedTransaction: string;
  product: {
    title: string;
    imageUrl?: string;
    price: { amount: string; currency: string };
  };
  totalPrice: { amount: string; currency: string };
  checkoutUrl: string;
}

function parseAddress(addressStr: string): ShippingAddress {
  const parts = addressStr.split(",").map((p) => p.trim());
  if (parts.length < 6) {
    throw new Error("Address must have at least: Name,Line1,City,State,PostalCode,Country");
  }

  const address: ShippingAddress = {
    name: parts[0],
    line1: parts[1],
    city: parts[2],
    state: parts[3],
    postalCode: parts[4],
    country: parts[5],
  };

  if (parts[6]) address.line2 = parts[6];
  if (parts[7]) address.phone = parts[7];

  return address;
}

async function createOrder(params: {
  email: string;
  walletAddress: string;
  shippingAddress: ShippingAddress;
  asin?: string;
  productUrl?: string;
  variantId?: string;
}): Promise<OrderResponse> {
  const response = await fetch(`${BASE_URL}/buy`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(params),
  });

  if (!response.ok) {
    const error = await response.text();
    throw new Error(`HTTP ${response.status}: ${error}`);
  }

  return response.json();
}

async function signAndSendTransaction(
  serializedTx: string,
  privateKey: string,
  rpcUrl: string = "https://mainnet.base.org"
): Promise<{ success: boolean; hash?: string; explorerUrl?: string; error?: string }> {
  // Format private key
  let formattedKey: `0x${string}`;
  try {
    formattedKey = privateKey.startsWith("0x")
      ? (privateKey as `0x${string}`)
      : (`0x${privateKey}` as `0x${string}`);

    if (!/^0x[a-fA-F0-9]{64}$/.test(formattedKey)) {
      return { success: false, error: "Invalid private key format (must be 32 bytes hex)" };
    }
  } catch (e) {
    return { success: false, error: `Invalid private key: ${e}` };
  }

  // Create account
  let account;
  try {
    account = privateKeyToAccount(formattedKey);
  } catch (e) {
    return { success: false, error: `Failed to create account: ${e}` };
  }

  // Parse transaction
  let tx: TransactionSerializable;
  try {
    const formattedTx = serializedTx.startsWith("0x")
      ? (serializedTx as `0x${string}`)
      : (`0x${serializedTx}` as `0x${string}`);
    tx = parseTransaction(formattedTx);
  } catch (e) {
    return { success: false, error: `Invalid transaction: ${e}` };
  }

  // Create wallet client and send
  const client = createWalletClient({
    account,
    chain: base,
    transport: http(rpcUrl),
  });

  try {
    const hash = await client.sendTransaction({
      to: tx.to,
      data: tx.data,
      value: tx.value,
      gas: tx.gas,
      maxFeePerGas: tx.maxFeePerGas,
      maxPriorityFeePerGas: tx.maxPriorityFeePerGas,
    });

    return {
      success: true,
      hash,
      explorerUrl: `https://basescan.org/tx/${hash}`,
    };
  } catch (e) {
    return { success: false, error: `Transaction failed: ${e}` };
  }
}

function parseArgs(args: string[]): {
  asin?: string;
  url?: string;
  variant?: string;
  email?: string;
  wallet?: string;
  privateKey?: string;
  address?: string;
  rpcUrl?: string;
  json?: boolean;
} {
  const result: ReturnType<typeof parseArgs> = {};
  let i = 0;

  while (i < args.length) {
    const arg = args[i];
    if (arg === "--asin" && args[i + 1]) result.asin = args[++i];
    else if (arg === "--url" && args[i + 1]) result.url = args[++i];
    else if (arg === "--variant" && args[i + 1]) result.variant = args[++i];
    else if (arg === "--email" && args[i + 1]) result.email = args[++i];
    else if (arg === "--wallet" && args[i + 1]) result.wallet = args[++i];
    else if (arg === "--private-key" && args[i + 1]) result.privateKey = args[++i];
    else if (arg === "--address" && args[i + 1]) result.address = args[++i];
    else if (arg === "--rpc-url" && args[i + 1]) result.rpcUrl = args[++i];
    else if (arg === "--json") result.json = true;
    i++;
  }

  return result;
}

async function main() {
  const args = process.argv.slice(2);

  if (args.length === 0 || args[0] === "--help") {
    console.log(`
Usage: bun run buy_and_sign_base.ts [options]

Options:
  --asin <asin>           Amazon ASIN
  --url <url>             Product URL (Amazon or Shopify)
  --variant <id>          Variant ID (required for Shopify)
  --email <email>         Buyer email (required)
  --wallet <address>      Base/EVM wallet address 0x... (required)
  --private-key <key>     Hex private key 0x... for signing (required)
  --address <addr>        Shipping address (required)
  --rpc-url <url>         Base RPC URL (default: https://mainnet.base.org)
  --json                  Output raw JSON

Address format: "Name,Line1,City,State,PostalCode,Country[,Line2][,Phone]"

Required packages:
  bun add viem
    `);
    process.exit(0);
  }

  const options = parseArgs(args);

  if (!options.asin && !options.url) {
    console.error("❌ Error: Either --asin or --url is required");
    process.exit(1);
  }
  if (!options.email || !options.wallet || !options.privateKey || !options.address) {
    console.error("❌ Error: --email, --wallet, --private-key, and --address are required");
    process.exit(1);
  }

  // Validate wallet is EVM format
  if (!/^0x[a-fA-F0-9]{40}$/.test(options.wallet)) {
    console.error("❌ Error: --wallet must be a valid EVM address (0x...)");
    process.exit(1);
  }

  let shippingAddress: ShippingAddress;
  try {
    shippingAddress = parseAddress(options.address);
  } catch (e) {
    console.error(`❌ Error: ${e}`);
    process.exit(1);
  }

  try {
    // Step 1: Create order
    console.log("📦 Creating order on Base...");
    const orderResult = await createOrder({
      email: options.email,
      walletAddress: options.wallet,
      shippingAddress,
      asin: options.asin,
      productUrl: options.url,
      variantId: options.variant,
    });

    console.log(`✅ Order created: ${orderResult.orderId}`);
    console.log(`   Product: ${orderResult.product?.title ?? "N/A"}`);
    console.log(`   Total: ${orderResult.totalPrice?.amount ?? "N/A"} ${(orderResult.totalPrice?.currency ?? "USDC").toUpperCase()}`);
    console.log();

    // Step 2: Sign and submit transaction
    console.log("🔐 Signing and submitting Base transaction...");
    const txResult = await signAndSendTransaction(
      orderResult.serializedTransaction,
      options.privateKey,
      options.rpcUrl || "https://mainnet.base.org"
    );

    if (options.json) {
      console.log(JSON.stringify({ order: orderResult, transaction: txResult }, null, 2));
      return;
    }

    if (!txResult.success) {
      console.error(`❌ Transaction failed: ${txResult.error}`);
      console.log();
      console.log(`🌐 You can complete payment via browser: ${orderResult.checkoutUrl}`);
      process.exit(1);
    }

    console.log("✅ Payment complete!");
    console.log(`   Hash:     ${txResult.hash}`);
    console.log(`   Explorer: ${txResult.explorerUrl}`);
  } catch (error) {
    console.error(`❌ Error: ${error}`);
    process.exit(1);
  }
}

main();
```

### scripts/search.py

```python
#!/usr/bin/env python3
"""
Search products using the Purch API.

Usage:
    python search.py <query> [--price-min <min>] [--price-max <max>] [--brand <brand>] [--page <page>]

Example:
    python search.py "wireless headphones" --price-max 100
    python search.py "running shoes" --brand Nike --price-min 50 --price-max 150
"""

import argparse
import json
import re
import sys
import urllib.request
import urllib.parse
import urllib.error

BASE_URL = "https://api.purch.xyz"


def extract_variant_id(url: str) -> str | None:
    """Extract variant ID from Shopify product URL query parameter."""
    if not url:
        return None
    match = re.search(r'[?&]variant=(\d+)', url)
    return match.group(1) if match else None


def search_products(
    query: str,
    price_min: float | None = None,
    price_max: float | None = None,
    brand: str | None = None,
    page: int = 1
) -> dict:
    """Search for products with optional filters."""
    params = {"q": query, "page": str(page)}

    if price_min is not None:
        params["priceMin"] = str(price_min)
    if price_max is not None:
        params["priceMax"] = str(price_max)
    if brand:
        params["brand"] = brand

    url = f"{BASE_URL}/search?{urllib.parse.urlencode(params)}"

    try:
        req = urllib.request.Request(url)
        with urllib.request.urlopen(req, timeout=30) as response:
            return json.loads(response.read().decode())
    except urllib.error.HTTPError as e:
        error_body = e.read().decode() if e.fp else ""
        return {"error": f"HTTP {e.code}: {error_body}"}
    except Exception as e:
        return {"error": str(e)}


def main():
    parser = argparse.ArgumentParser(description="Search products on Purch API")
    parser.add_argument("query", help="Search query")
    parser.add_argument("--price-min", type=float, help="Minimum price filter")
    parser.add_argument("--price-max", type=float, help="Maximum price filter")
    parser.add_argument("--brand", help="Brand filter")
    parser.add_argument("--page", type=int, default=1, help="Page number (default: 1)")
    parser.add_argument("--json", action="store_true", help="Output raw JSON")

    args = parser.parse_args()

    result = search_products(
        query=args.query,
        price_min=args.price_min,
        price_max=args.price_max,
        brand=args.brand,
        page=args.page
    )

    if args.json:
        print(json.dumps(result, indent=2))
        return

    if "error" in result:
        print(f"❌ Error: {result['error']}")
        sys.exit(1)

    products = result.get("products", [])
    total = result.get("totalResults", 0)
    has_more = result.get("hasMore", False)

    print(f"📦 Found {total} products (showing {len(products)}, page {args.page})")
    print("-" * 60)

    for i, product in enumerate(products, 1):
        title = product.get("title", "Unknown")[:50]
        price = product.get("price", "N/A")
        currency = product.get("currency", "USD")
        rating = product.get("rating", "N/A")
        source = product.get("source", "unknown")
        url = product.get("productUrl", "")

        print(f"{i}. {title}")
        print(f"   💰 {currency} {price} | ⭐ {rating} | 🏷️ {source}")

        if source == "amazon":
            asin = product.get("asin") or product.get("id", "N/A")
            print(f"   🛒 ASIN: {asin}")
        else:  # shopify
            variant_id = product.get("variantId") or extract_variant_id(url) or "N/A"
            # Clean URL for display (remove query params)
            clean_url = url.split('?')[0] if url else "N/A"
            print(f"   🛒 URL: {clean_url}")
            print(f"   🔖 Variant ID: {variant_id}")
        print()

    if has_more:
        print(f"📄 More results available. Use --page {args.page + 1} to see next page.")


if __name__ == "__main__":
    main()
```

### scripts/search.ts

```typescript
#!/usr/bin/env bun
/**
 * Search products using the Purch API.
 *
 * Usage:
 *   bun run search.ts <query> [--price-min <min>] [--price-max <max>] [--brand <brand>] [--page <page>]
 *
 * Example:
 *   bun run search.ts "wireless headphones" --price-max 100
 *   bun run search.ts "running shoes" --brand Nike
 */

const BASE_URL = "https://api.purch.xyz";

function extractVariantId(url: string | undefined): string | null {
  if (!url) return null;
  const match = url.match(/[?&]variant=(\d+)/);
  return match ? match[1] : null;
}

interface Product {
  id?: string;
  asin?: string;
  title: string;
  price: number;
  currency: string;
  rating?: number;
  reviewCount?: number;
  imageUrl?: string;
  productUrl?: string;
  source: string;
  variantId?: string;
}

interface SearchResponse {
  products: Product[];
  totalResults: number;
  page: number;
  hasMore: boolean;
}

async function searchProducts(
  query: string,
  options: {
    priceMin?: number;
    priceMax?: number;
    brand?: string;
    page?: number;
  } = {}
): Promise<SearchResponse> {
  const params = new URLSearchParams({ q: query });

  if (options.priceMin !== undefined) params.set("priceMin", String(options.priceMin));
  if (options.priceMax !== undefined) params.set("priceMax", String(options.priceMax));
  if (options.brand) params.set("brand", options.brand);
  if (options.page) params.set("page", String(options.page));

  const response = await fetch(`${BASE_URL}/search?${params}`);

  if (!response.ok) {
    const error = await response.text();
    throw new Error(`HTTP ${response.status}: ${error}`);
  }

  return response.json();
}

function parseArgs(args: string[]): {
  query: string;
  priceMin?: number;
  priceMax?: number;
  brand?: string;
  page?: number;
  json?: boolean;
} {
  const result: ReturnType<typeof parseArgs> = { query: "" };
  let i = 0;

  while (i < args.length) {
    const arg = args[i];
    if (arg === "--price-min" && args[i + 1]) {
      result.priceMin = parseFloat(args[++i]);
    } else if (arg === "--price-max" && args[i + 1]) {
      result.priceMax = parseFloat(args[++i]);
    } else if (arg === "--brand" && args[i + 1]) {
      result.brand = args[++i];
    } else if (arg === "--page" && args[i + 1]) {
      result.page = parseInt(args[++i]);
    } else if (arg === "--json") {
      result.json = true;
    } else if (!arg.startsWith("--")) {
      result.query = arg;
    }
    i++;
  }

  return result;
}

async function main() {
  const args = process.argv.slice(2);

  if (args.length === 0 || args[0] === "--help") {
    console.log(`
Usage: bun run search.ts <query> [options]

Options:
  --price-min <min>   Minimum price filter
  --price-max <max>   Maximum price filter
  --brand <brand>     Brand filter
  --page <page>       Page number (default: 1)
  --json              Output raw JSON
    `);
    process.exit(0);
  }

  const options = parseArgs(args);

  if (!options.query) {
    console.error("❌ Error: Query is required");
    process.exit(1);
  }

  try {
    const result = await searchProducts(options.query, options);

    if (options.json) {
      console.log(JSON.stringify(result, null, 2));
      return;
    }

    console.log(`📦 Found ${result.totalResults} products (showing ${result.products.length}, page ${result.page})`);
    console.log("-".repeat(60));

    result.products.forEach((product, i) => {
      const title = product.title.slice(0, 50);
      console.log(`${i + 1}. ${title}`);
      console.log(`   💰 ${product.currency} ${product.price} | ⭐ ${product.rating ?? "N/A"} | 🏷️ ${product.source}`);

      if (product.source === "amazon") {
        console.log(`   🛒 ASIN: ${product.asin || product.id || "N/A"}`);
      } else {
        // Shopify
        const variantId = product.variantId || extractVariantId(product.productUrl) || "N/A";
        const cleanUrl = product.productUrl?.split("?")[0] || "N/A";
        console.log(`   🛒 URL: ${cleanUrl}`);
        console.log(`   🔖 Variant ID: ${variantId}`);
      }
      console.log();
    });

    if (result.hasMore) {
      console.log(`📄 More results available. Use --page ${(options.page || 1) + 1} to see next page.`);
    }
  } catch (error) {
    console.error(`❌ Error: ${error}`);
    process.exit(1);
  }
}

main();
```

### scripts/shop.py

```python
#!/usr/bin/env python3
"""
AI-powered shopping assistant using natural language.

Usage:
    python shop.py "<message>"

Example:
    python shop.py "comfortable running shoes under $100"
    python shop.py "wireless headphones with good noise cancellation"
"""

import argparse
import json
import re
import sys
import urllib.request
import urllib.error

BASE_URL = "https://api.purch.xyz"


def extract_variant_id(url: str) -> str | None:
    """Extract variant ID from Shopify product URL query parameter."""
    if not url:
        return None
    match = re.search(r'[?&]variant=(\d+)', url)
    return match.group(1) if match else None


def shop(message: str, context: dict | None = None) -> dict:
    """Use AI shopping assistant with natural language."""
    payload = {"message": message}
    if context:
        payload["context"] = context

    data = json.dumps(payload).encode("utf-8")

    try:
        req = urllib.request.Request(
            f"{BASE_URL}/shop",
            data=data,
            headers={"Content-Type": "application/json"},
            method="POST"
        )
        with urllib.request.urlopen(req, timeout=60) as response:
            return json.loads(response.read().decode())
    except urllib.error.HTTPError as e:
        error_body = e.read().decode() if e.fp else ""
        return {"error": f"HTTP {e.code}: {error_body}"}
    except Exception as e:
        return {"error": str(e)}


def main():
    parser = argparse.ArgumentParser(description="AI shopping assistant")
    parser.add_argument("message", help="Natural language shopping request")
    parser.add_argument("--price-min", type=float, help="Minimum price preference")
    parser.add_argument("--price-max", type=float, help="Maximum price preference")
    parser.add_argument("--json", action="store_true", help="Output raw JSON")

    args = parser.parse_args()

    # Build context if price preferences provided
    context = None
    if args.price_min is not None or args.price_max is not None:
        context = {"priceRange": {}}
        if args.price_min is not None:
            context["priceRange"]["min"] = args.price_min
        if args.price_max is not None:
            context["priceRange"]["max"] = args.price_max

    result = shop(args.message, context)

    if args.json:
        print(json.dumps(result, indent=2))
        return

    if "error" in result:
        print(f"❌ Error: {result['error']}")
        sys.exit(1)

    # Print AI reply
    reply = result.get("reply", "")
    if reply:
        print(f"🤖 {reply}")
        print()

    products = result.get("products", [])
    print(f"📦 Found {len(products)} products")
    print("-" * 60)

    for i, product in enumerate(products, 1):
        title = product.get("title", "Unknown")[:50]
        price = product.get("price", "N/A")
        currency = product.get("currency", "USD")
        rating = product.get("rating", "N/A")
        source = product.get("source", "unknown")
        url = product.get("productUrl", "")

        print(f"{i}. {title}")
        print(f"   💰 {currency} {price} | ⭐ {rating} | 🏷️ {source}")

        if source == "amazon":
            asin = product.get("asin", "N/A")
            print(f"   🛒 ASIN: {asin}")
        else:  # shopify
            variant_id = product.get("variantId") or extract_variant_id(url) or "N/A"
            clean_url = url.split('?')[0] if url else "N/A"
            print(f"   🛒 URL: {clean_url}")
            print(f"   🔖 Variant ID: {variant_id}")
        print()


if __name__ == "__main__":
    main()
```

### scripts/shop.ts

```typescript
#!/usr/bin/env bun
/**
 * AI-powered shopping assistant using natural language.
 *
 * Usage:
 *   bun run shop.ts "<message>"
 *
 * Example:
 *   bun run shop.ts "comfortable running shoes under $100"
 *   bun run shop.ts "wireless headphones with good noise cancellation"
 */

const BASE_URL = "https://api.purch.xyz";

function extractVariantId(url: string | undefined): string | null {
  if (!url) return null;
  const match = url.match(/[?&]variant=(\d+)/);
  return match ? match[1] : null;
}

interface Product {
  asin: string;
  title: string;
  price: number;
  currency: string;
  rating?: number;
  reviewCount?: number;
  imageUrl?: string;
  productUrl?: string;
  source: string;
  vendor?: string;
  variantId?: string;
}

interface ShopResponse {
  reply: string;
  products: Product[];
}

interface ShopContext {
  priceRange?: { min?: number; max?: number };
  preferences?: string[];
}

async function shop(message: string, context?: ShopContext): Promise<ShopResponse> {
  const response = await fetch(`${BASE_URL}/shop`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ message, context }),
  });

  if (!response.ok) {
    const error = await response.text();
    throw new Error(`HTTP ${response.status}: ${error}`);
  }

  return response.json();
}

function parseArgs(args: string[]): {
  message: string;
  priceMin?: number;
  priceMax?: number;
  json?: boolean;
} {
  const result: ReturnType<typeof parseArgs> = { message: "" };
  let i = 0;

  while (i < args.length) {
    const arg = args[i];
    if (arg === "--price-min" && args[i + 1]) {
      result.priceMin = parseFloat(args[++i]);
    } else if (arg === "--price-max" && args[i + 1]) {
      result.priceMax = parseFloat(args[++i]);
    } else if (arg === "--json") {
      result.json = true;
    } else if (!arg.startsWith("--")) {
      result.message = arg;
    }
    i++;
  }

  return result;
}

async function main() {
  const args = process.argv.slice(2);

  if (args.length === 0 || args[0] === "--help") {
    console.log(`
Usage: bun run shop.ts "<message>" [options]

Options:
  --price-min <min>   Minimum price preference
  --price-max <max>   Maximum price preference
  --json              Output raw JSON

Example:
  bun run shop.ts "comfortable running shoes under $100"
    `);
    process.exit(0);
  }

  const options = parseArgs(args);

  if (!options.message) {
    console.error("❌ Error: Message is required");
    process.exit(1);
  }

  // Build context if price preferences provided
  let context: ShopContext | undefined;
  if (options.priceMin !== undefined || options.priceMax !== undefined) {
    context = { priceRange: {} };
    if (options.priceMin !== undefined) context.priceRange!.min = options.priceMin;
    if (options.priceMax !== undefined) context.priceRange!.max = options.priceMax;
  }

  try {
    const result = await shop(options.message, context);

    if (options.json) {
      console.log(JSON.stringify(result, null, 2));
      return;
    }

    if (result.reply) {
      console.log(`🤖 ${result.reply}`);
      console.log();
    }

    console.log(`📦 Found ${result.products.length} products`);
    console.log("-".repeat(60));

    result.products.forEach((product, i) => {
      const title = product.title.slice(0, 50);
      console.log(`${i + 1}. ${title}`);
      console.log(`   💰 ${product.currency} ${product.price} | ⭐ ${product.rating ?? "N/A"} | 🏷️ ${product.source}`);

      if (product.source === "amazon") {
        console.log(`   🛒 ASIN: ${product.asin}`);
      } else {
        // Shopify
        const variantId = product.variantId || extractVariantId(product.productUrl) || "N/A";
        const cleanUrl = product.productUrl?.split("?")[0] || "N/A";
        console.log(`   🛒 URL: ${cleanUrl}`);
        console.log(`   🔖 Variant ID: ${variantId}`);
      }
      console.log();
    });
  } catch (error) {
    console.error(`❌ Error: ${error}`);
    process.exit(1);
  }
}

main();
```

### scripts/sign_transaction.py

```python
#!/usr/bin/env python3
"""
Sign and submit a Solana transaction for Purch API checkout.

Usage:
    python sign_transaction.py <serialized_transaction> <private_key> [--rpc-url <url>]

Arguments:
    serialized_transaction  Base58-encoded transaction from /buy endpoint
    private_key             Base58-encoded Solana private key (64 bytes)

Options:
    --rpc-url               Solana RPC URL (default: mainnet-beta)

Example:
    python sign_transaction.py "NwbtPCP62oXk..." "5abc123..." --rpc-url https://api.mainnet-beta.solana.com
"""

import argparse
import sys
import json

try:
    import base58
    from solders.keypair import Keypair
    from solders.transaction import VersionedTransaction
    from solana.rpc.api import Client
    from solana.rpc.commitment import Confirmed
except ImportError:
    print("Error: Required packages not installed. Run:")
    print("  pip install solana solders base58")
    sys.exit(1)


def sign_and_send_transaction(
    serialized_tx: str,
    private_key: str,
    rpc_url: str = "https://api.mainnet-beta.solana.com"
) -> dict:
    """
    Sign and submit a Solana transaction.

    Args:
        serialized_tx: Base58-encoded transaction from Purch API
        private_key: Base58-encoded private key (64 bytes)
        rpc_url: Solana RPC endpoint URL

    Returns:
        dict with signature and status
    """
    # Decode private key and create keypair
    try:
        key_bytes = base58.b58decode(private_key)
        keypair = Keypair.from_bytes(key_bytes)
    except Exception as e:
        return {"success": False, "error": f"Invalid private key: {e}"}

    # Decode the serialized transaction
    try:
        tx_bytes = base58.b58decode(serialized_tx)
        transaction = VersionedTransaction.from_bytes(tx_bytes)
    except Exception as e:
        return {"success": False, "error": f"Invalid transaction: {e}"}

    # Sign the transaction
    try:
        transaction.sign([keypair])
    except Exception as e:
        return {"success": False, "error": f"Failed to sign: {e}"}

    # Connect and send
    client = Client(rpc_url)

    try:
        # Send transaction
        result = client.send_transaction(transaction)
        signature = str(result.value)

        # Wait for confirmation
        client.confirm_transaction(signature, commitment=Confirmed)

        return {
            "success": True,
            "signature": signature,
            "explorer_url": f"https://solscan.io/tx/{signature}"
        }
    except Exception as e:
        return {"success": False, "error": f"Transaction failed: {e}"}


def main():
    parser = argparse.ArgumentParser(
        description="Sign and submit a Solana transaction for Purch checkout"
    )
    parser.add_argument(
        "serialized_transaction",
        help="Base58-encoded transaction from /buy endpoint"
    )
    parser.add_argument(
        "private_key",
        help="Base58-encoded Solana private key"
    )
    parser.add_argument(
        "--rpc-url",
        default="https://api.mainnet-beta.solana.com",
        help="Solana RPC URL (default: mainnet-beta)"
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Output as JSON"
    )

    args = parser.parse_args()

    result = sign_and_send_transaction(
        args.serialized_transaction,
        args.private_key,
        args.rpc_url
    )

    if args.json:
        print(json.dumps(result, indent=2))
    else:
        if result["success"]:
            print(f"✅ Transaction successful!")
            print(f"   Signature: {result['signature']}")
            print(f"   Explorer:  {result['explorer_url']}")
        else:
            print(f"❌ Transaction failed: {result['error']}")
            sys.exit(1)


if __name__ == "__main__":
    main()
```

### scripts/sign_transaction.ts

```typescript
#!/usr/bin/env npx ts-node
/**
 * Sign and submit a Solana transaction for Purch API checkout.
 *
 * Usage:
 *   npx ts-node sign_transaction.ts <serialized_transaction> <private_key> [rpc_url]
 *
 * Or with bun:
 *   bun run sign_transaction.ts <serialized_transaction> <private_key> [rpc_url]
 *
 * Arguments:
 *   serialized_transaction  Base58-encoded transaction from /buy endpoint
 *   private_key             Base58-encoded Solana private key (64 bytes)
 *   rpc_url                 Optional: Solana RPC URL (default: mainnet-beta)
 *
 * Example:
 *   bun run sign_transaction.ts "NwbtPCP62oXk..." "5abc123..."
 */

import {
  Connection,
  Keypair,
  VersionedTransaction,
  clusterApiUrl,
} from "@solana/web3.js";
import bs58 from "bs58";

interface SignResult {
  success: boolean;
  signature?: string;
  explorerUrl?: string;
  error?: string;
}

async function signAndSendTransaction(
  serializedTx: string,
  privateKey: string,
  rpcUrl: string = clusterApiUrl("mainnet-beta")
): Promise<SignResult> {
  // Decode private key and create keypair
  let keypair: Keypair;
  try {
    const keyBytes = bs58.decode(privateKey);
    keypair = Keypair.fromSecretKey(keyBytes);
  } catch (e) {
    return { success: false, error: `Invalid private key: ${e}` };
  }

  // Decode the serialized transaction
  let transaction: VersionedTransaction;
  try {
    const txBytes = bs58.decode(serializedTx);
    transaction = VersionedTransaction.deserialize(txBytes);
  } catch (e) {
    return { success: false, error: `Invalid transaction: ${e}` };
  }

  // Sign the transaction
  try {
    transaction.sign([keypair]);
  } catch (e) {
    return { success: false, error: `Failed to sign: ${e}` };
  }

  // Connect and send
  const connection = new Connection(rpcUrl, "confirmed");

  try {
    // Send transaction
    const signature = await connection.sendRawTransaction(
      transaction.serialize(),
      { skipPreflight: false }
    );

    // Wait for confirmation
    await connection.confirmTransaction(signature, "confirmed");

    return {
      success: true,
      signature,
      explorerUrl: `https://solscan.io/tx/${signature}`,
    };
  } catch (e) {
    return { success: false, error: `Transaction failed: ${e}` };
  }
}

// CLI entry point
async function main() {
  const args = process.argv.slice(2);

  if (args.length < 2) {
    console.log(`
Usage: bun run sign_transaction.ts <serialized_transaction> <private_key> [rpc_url]

Arguments:
  serialized_transaction  Base58-encoded transaction from /buy endpoint
  private_key             Base58-encoded Solana private key (64 bytes)
  rpc_url                 Optional: Solana RPC URL (default: mainnet-beta)

Required packages:
  bun add @solana/web3.js bs58
    `);
    process.exit(1);
  }

  const [serializedTx, privateKey, rpcUrl] = args;

  const result = await signAndSendTransaction(
    serializedTx,
    privateKey,
    rpcUrl || clusterApiUrl("mainnet-beta")
  );

  if (result.success) {
    console.log("✅ Transaction successful!");
    console.log(`   Signature: ${result.signature}`);
    console.log(`   Explorer:  ${result.explorerUrl}`);
  } else {
    console.error(`❌ Transaction failed: ${result.error}`);
    process.exit(1);
  }
}

main().catch(console.error);

// Export for programmatic use
export { signAndSendTransaction, SignResult };
```

### scripts/sign_transaction_base.ts

```typescript
#!/usr/bin/env bun
/**
 * Sign and submit a Base/EVM transaction for Purch API checkout.
 *
 * Usage:
 *   bun run sign_transaction_base.ts <serialized_transaction> <private_key> [rpc_url]
 *
 * Arguments:
 *   serialized_transaction  Hex-encoded transaction from /buy endpoint
 *   private_key             Hex private key (0x...)
 *   rpc_url                 Optional: Base RPC URL (default: https://mainnet.base.org)
 *
 * Example:
 *   bun run sign_transaction_base.ts "0x02f8..." "0xabc123..."
 *
 * Required packages:
 *   bun add viem
 */

import {
  createWalletClient,
  http,
  parseTransaction,
  type TransactionSerializable,
} from "viem";
import { base } from "viem/chains";
import { privateKeyToAccount } from "viem/accounts";

interface SignResult {
  success: boolean;
  hash?: string;
  explorerUrl?: string;
  error?: string;
}

async function signAndSendTransaction(
  serializedTx: string,
  privateKey: string,
  rpcUrl: string = "https://mainnet.base.org"
): Promise<SignResult> {
  // Validate and format private key
  let formattedKey: `0x${string}`;
  try {
    formattedKey = privateKey.startsWith("0x")
      ? (privateKey as `0x${string}`)
      : (`0x${privateKey}` as `0x${string}`);

    if (!/^0x[a-fA-F0-9]{64}$/.test(formattedKey)) {
      return { success: false, error: "Invalid private key format (must be 32 bytes hex)" };
    }
  } catch (e) {
    return { success: false, error: `Invalid private key: ${e}` };
  }

  // Create account from private key
  let account;
  try {
    account = privateKeyToAccount(formattedKey);
  } catch (e) {
    return { success: false, error: `Failed to create account: ${e}` };
  }

  // Parse the serialized transaction
  let tx: TransactionSerializable;
  try {
    const formattedTx = serializedTx.startsWith("0x")
      ? (serializedTx as `0x${string}`)
      : (`0x${serializedTx}` as `0x${string}`);
    tx = parseTransaction(formattedTx);
  } catch (e) {
    return { success: false, error: `Invalid transaction: ${e}` };
  }

  // Create wallet client
  const client = createWalletClient({
    account,
    chain: base,
    transport: http(rpcUrl),
  });

  // Send transaction
  try {
    const hash = await client.sendTransaction({
      to: tx.to,
      data: tx.data,
      value: tx.value,
      gas: tx.gas,
      maxFeePerGas: tx.maxFeePerGas,
      maxPriorityFeePerGas: tx.maxPriorityFeePerGas,
    });

    return {
      success: true,
      hash,
      explorerUrl: `https://basescan.org/tx/${hash}`,
    };
  } catch (e) {
    return { success: false, error: `Transaction failed: ${e}` };
  }
}

// CLI entry point
async function main() {
  const args = process.argv.slice(2);

  if (args.length < 2 || args[0] === "--help") {
    console.log(`
Usage: bun run sign_transaction_base.ts <serialized_transaction> <private_key> [rpc_url]

Arguments:
  serialized_transaction  Hex-encoded transaction from /buy endpoint (0x...)
  private_key             Hex private key (0x...)
  rpc_url                 Optional: Base RPC URL (default: https://mainnet.base.org)

Required packages:
  bun add viem
    `);
    process.exit(1);
  }

  const [serializedTx, privateKey, rpcUrl] = args;

  const result = await signAndSendTransaction(
    serializedTx,
    privateKey,
    rpcUrl || "https://mainnet.base.org"
  );

  if (result.success) {
    console.log("✅ Transaction successful!");
    console.log(`   Hash:     ${result.hash}`);
    console.log(`   Explorer: ${result.explorerUrl}`);
  } else {
    console.error(`❌ Transaction failed: ${result.error}`);
    process.exit(1);
  }
}

main().catch(console.error);

export { signAndSendTransaction, SignResult };
```

