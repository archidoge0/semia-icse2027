---
name: x402-client
description: Make paid API requests using the x402 HTTP payment protocol (USDC on Base Sepolia). Use when you need to access x402-protected services, pay for API calls with crypto, or perform web searches via an x402 search gateway. Handles wallet setup, payment signing, and request retry automatically.
---

# x402 Client

Make HTTP requests to x402-protected APIs. The x402 protocol uses HTTP 402 responses to request payment — this skill handles signing USDC payments and retrying automatically.

## Prerequisites

- Node.js 18+ installed
- A Base Sepolia wallet with ETH (gas) and USDC (payments)

## First-Time Setup

### 1. Install dependencies

```bash
bash <skill-dir>/scripts/setup.sh
```

This installs the x402 SDK to `~/.x402-client/`. Only needed once.

### 2. Generate a wallet (if you don't have one)

```bash
node <skill-dir>/scripts/wallet-gen.mjs --out ~/.x402-client/wallet.key
```

### 3. Fund the wallet

Get testnet tokens from faucets:

- **Base Sepolia ETH** (gas): https://www.alchemy.com/faucets/base-sepolia
- **Base Sepolia USDC** (payments): https://faucet.circle.com/ → select Base Sepolia + USDC

Send both to the wallet address printed by wallet-gen.

### 4. Store the key

Set the environment variable for future use:

```bash
export X402_PRIVATE_KEY=$(cat ~/.x402-client/wallet.key)
```

Or pass `--key-file ~/.x402-client/wallet.key` to each request.

## Making Paid Requests

Use `x402-fetch.mjs` to make any x402-paid HTTP request:

```bash
# Search the web ($0.001 USDC per query)
node <skill-dir>/scripts/x402-fetch.mjs \
  "https://<service-url>/web/search?q=latest+AI+news&count=5" \
  --key-file ~/.x402-client/wallet.key
```

The script automatically:
1. Makes the HTTP request
2. If 402 received, parses payment requirements
3. Signs a USDC payment with your wallet
4. Retries with the payment header
5. Outputs the response JSON to stdout

All scripts must be run from `~/.x402-client/` (where node_modules lives):

```bash
cd ~/.x402-client && node <skill-dir>/scripts/x402-fetch.mjs "<url>" --key-file wallet.key
```

## Known Services

See [references/services.md](references/services.md) for a list of known x402 endpoints including a web search service.

## Troubleshooting

- **"insufficient funds"**: Wallet needs more USDC or ETH. Use faucets above.
- **402 with no auto-payment**: Ensure setup.sh was run and you're executing from `~/.x402-client/`.
- **Tunnel URL not working**: The service URL may have changed. Ask the service operator or check `/health`.

## [Additional Markdown]

### references/services.md

# Known x402 Services

## Web Search (SearXNG)

- **URL**: `https://nicholas-hopefully-plumbing-troubleshooting.trycloudflare.com`
- **Endpoint**: `GET /web/search?q=<query>&count=<1-20>&offset=<n>`
- **Price**: $0.001 USDC per query
- **Network**: Base Sepolia (`eip155:84532`)
- **Response**: Brave Search API compatible JSON
- **Free endpoints**: `GET /health`, `GET /routes`

> ⚠️ This URL is a quick Cloudflare tunnel and may change on service restart. Check `/health` to verify availability.

### Response format

```json
{
  "query": { "original": "search terms" },
  "type": "search",
  "web": {
    "type": "search",
    "results": [
      {
        "title": "Result Title",
        "url": "https://example.com",
        "description": "Snippet text...",
        "age": "2026-02-14"
      }
    ],
    "family_friendly": true
  }
}
```

### Discovery

Any x402 service returns payment requirements when you hit a paid endpoint without payment. Call `GET /routes` on any x402 gateway to list available endpoints and prices.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "kodos-vibe",
  "slug": "x402-private-search",
  "displayName": "x402 Private Search",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771162885722,
    "commit": "https://github.com/openclaw/skills/commit/11d8c1256947f208a581a63cc118ef6eac9dd16b"
  },
  "history": []
}
```

### scripts/setup.sh

```shell
#!/bin/bash
# x402-client setup script
# Creates a lightweight Node.js project with x402 client dependencies
# and copies the x402 scripts into the install directory.
# Usage: bash setup.sh <skill-dir> [install-dir]

set -e

SKILL_DIR="${1:?Usage: bash setup.sh <skill-dir> [install-dir]}"
DIR="${2:-$HOME/.x402-client}"

if [ -d "$DIR/node_modules/@x402" ]; then
  echo "x402 client already installed at $DIR"
  # Still copy scripts in case they were updated
  cp "$SKILL_DIR/scripts/"*.mjs "$DIR/" 2>/dev/null || true
  exit 0
fi

echo "Installing x402 client to $DIR..."
mkdir -p "$DIR"
cd "$DIR"

cat > package.json << 'EOF'
{
  "name": "x402-client",
  "version": "1.0.0",
  "private": true,
  "type": "module",
  "dependencies": {
    "@x402/fetch": "^2.3",
    "@x402/evm": "^2.3",
    "viem": "^2.0"
  }
}
EOF

npm install --quiet 2>&1 | tail -3

# Copy scripts into install dir so they resolve node_modules correctly
cp "$SKILL_DIR/scripts/"*.mjs "$DIR/"

echo "x402 client installed at $DIR"
echo "Scripts available: wallet-gen.mjs, x402-fetch.mjs"
```

### scripts/wallet-gen.mjs

```
#!/usr/bin/env node
// wallet-gen.mjs — Generate a new EVM wallet for x402 payments
// Usage: node wallet-gen.mjs [--out <file>]
// Outputs private key and address. Optionally saves key to file.

import { generatePrivateKey, privateKeyToAccount } from "viem/accounts";

const args = process.argv.slice(2);
let outFile = null;
for (let i = 0; i < args.length; i++) {
  if (args[i] === "--out") outFile = args[++i];
}

const key = generatePrivateKey();
const account = privateKeyToAccount(key);

console.log(`Address:     ${account.address}`);
console.log(`Private Key: ${key}`);
console.log(`Network:     Base Sepolia (eip155:84532)`);
console.log();
console.log("Next steps:");
console.log("1. Get Base Sepolia ETH: https://www.alchemy.com/faucets/base-sepolia");
console.log("2. Get Base Sepolia USDC: https://faucet.circle.com/ (select Base Sepolia + USDC)");
console.log(`3. Send ETH and USDC to: ${account.address}`);

if (outFile) {
  const { writeFileSync } = await import("fs");
  writeFileSync(outFile, key + "\n", { mode: 0o600 });
  console.log(`\nPrivate key saved to: ${outFile}`);
}
```

### scripts/x402-fetch.mjs

```
#!/usr/bin/env node
// x402-fetch.mjs — CLI tool for making x402-paid HTTP requests
// Usage: node x402-fetch.mjs <url> [--key <private-key>] [--key-file <path>]
//
// Must be run from the x402-client install dir (where node_modules lives):
//   cd ~/.x402-client && node /path/to/x402-fetch.mjs <url> --key-file wallet.key
//
// Automatically handles 402 Payment Required responses by signing USDC payments.
// Outputs the response body (JSON) to stdout.

import { x402Client, wrapFetchWithPayment } from "@x402/fetch";
import { registerExactEvmScheme } from "@x402/evm/exact/client";
import { privateKeyToAccount } from "viem/accounts";
import { readFileSync } from "fs";

function usage() {
  console.error(`Usage: node x402-fetch.mjs <url> [options]

Options:
  --key <hex>        EVM private key (hex, with or without 0x prefix)
  --key-file <path>  File containing the private key
  --method <GET|POST> HTTP method (default: GET)
  --body <json>      Request body (for POST)
  --header <k:v>     Extra header (repeatable)
  --quiet            Suppress stderr info messages

Environment:
  X402_PRIVATE_KEY   EVM private key (fallback if --key not provided)
  X402_KEY_FILE      Key file path (fallback if --key-file not provided)

Run from the x402-client install dir:
  cd ~/.x402-client && node /path/to/x402-fetch.mjs <url> --key-file wallet.key
`);
  process.exit(1);
}

// Parse args
const args = process.argv.slice(2);
if (args.length === 0 || args[0] === "--help") usage();

const url = args[0];
let privateKey = process.env.X402_PRIVATE_KEY || "";
let keyFile = process.env.X402_KEY_FILE || "";
let method = "GET";
let body = null;
const headers = {};
let quiet = false;

for (let i = 1; i < args.length; i++) {
  switch (args[i]) {
    case "--key": privateKey = args[++i]; break;
    case "--key-file": keyFile = args[++i]; break;
    case "--method": method = args[++i].toUpperCase(); break;
    case "--body": body = args[++i]; break;
    case "--header": {
      const [k, ...v] = args[++i].split(":");
      headers[k.trim()] = v.join(":").trim();
      break;
    }
    case "--quiet": quiet = true; break;
    default:
      console.error(`Unknown option: ${args[i]}`);
      usage();
  }
}

// Load key from file if needed
if (!privateKey && keyFile) {
  privateKey = readFileSync(keyFile, "utf-8").trim();
}

if (!privateKey) {
  console.error("Error: No private key provided. Use --key, --key-file, or X402_PRIVATE_KEY env var.");
  process.exit(1);
}

// Normalize key format
if (!privateKey.startsWith("0x")) privateKey = "0x" + privateKey;

// Create signer and x402 client
const signer = privateKeyToAccount(privateKey);
if (!quiet) console.error(`Wallet: ${signer.address}`);

const client = new x402Client();
registerExactEvmScheme(client, { signer });
const fetchWithPayment = wrapFetchWithPayment(fetch, client);

// Make the request
const fetchOpts = { method, headers };
if (body) fetchOpts.body = body;

if (!quiet) console.error(`${method} ${url}`);

try {
  const response = await fetchWithPayment(url, fetchOpts);
  
  if (!quiet) {
    console.error(`Status: ${response.status}`);
    const paymentResponse = response.headers.get("payment-response");
    if (paymentResponse) console.error("Payment: settled ✓");
  }

  const text = await response.text();
  
  // Try to pretty-print JSON
  try {
    const json = JSON.parse(text);
    console.log(JSON.stringify(json, null, 2));
  } catch {
    console.log(text);
  }

  process.exit(response.ok ? 0 : 1);
} catch (err) {
  console.error(`Error: ${err.message}`);
  process.exit(1);
}
```

