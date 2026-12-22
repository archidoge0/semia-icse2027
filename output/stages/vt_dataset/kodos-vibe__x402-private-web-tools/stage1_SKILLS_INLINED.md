---
name: x402-private-web-tools
description: Private web tools for AI agents — search, scrape, and screenshot the web with x402 micropayments (USDC on Base). Zero logging, no API keys, no accounts. Pay per use.
---

# x402 Private Web Tools

Search, scrape, and screenshot the web privately. Uses the x402 payment protocol — your agent pays per request with USDC on Base mainnet. No API keys, no accounts, no logging.

**Services:**
- 🔍 **Web Search** — Multi-engine private search ($0.002/query)
- 🕸️ **Web Scrape** — Extract clean markdown from any URL ($0.005/page)
- 📸 **Screenshot** — Capture any URL as PNG/JPEG ($0.002/shot)

**Gateway:** `https://search.reversesandbox.com`

## Prerequisites

- Node.js 18+
- A Base mainnet wallet with ETH (gas) and USDC (payments)

## First-Time Setup

### 1. Install dependencies

```bash
bash <skill-dir>/scripts/setup.sh
```

Installs the x402 SDK to `~/.x402-client/`. Only needed once.

### 2. Generate a wallet (if you don't have one)

```bash
node <skill-dir>/scripts/wallet-gen.mjs --out ~/.x402-client/wallet.key
```

### 3. Fund the wallet

Send USDC and a small amount of ETH (for gas) on **Base mainnet** to the wallet address printed by wallet-gen.

- **USDC on Base**: Bridge from any chain or buy on an exchange
- **ETH on Base**: ~$0.50 is enough for thousands of requests

### 4. Store the key

```bash
export X402_PRIVATE_KEY=$(cat ~/.x402-client/wallet.key)
```

Or pass `--key-file ~/.x402-client/wallet.key` to each request.

## Usage

All commands run from `~/.x402-client/`:

```bash
cd ~/.x402-client && node <skill-dir>/scripts/x402-fetch.mjs "<url>" --key-file wallet.key
```

### Web Search ($0.002/query)

```bash
node <skill-dir>/scripts/x402-fetch.mjs \
  "https://search.reversesandbox.com/web/search?q=latest+AI+news&count=10" \
  --key-file ~/.x402-client/wallet.key
```

**Parameters:** `q` (required), `count` (1-20, default 10), `offset` (default 0)

**Response:**
```json
{
  "query": { "original": "latest AI news" },
  "web": {
    "results": [
      { "title": "...", "url": "...", "description": "..." }
    ]
  }
}
```

### Web Scrape ($0.005/page)

```bash
node <skill-dir>/scripts/x402-fetch.mjs \
  "https://search.reversesandbox.com/scrape/extract" \
  --method POST \
  --body '{"url": "https://example.com", "format": "markdown"}' \
  --key-file ~/.x402-client/wallet.key
```

**Body (JSON):** `url` (required), `format` ("markdown"|"text", default "markdown"), `includeLinks` (bool), `timeout` (ms)

**Response:**
```json
{
  "title": "Example Domain",
  "content": "# Example Domain\nThis domain is for use in...",
  "url": "https://example.com",
  "timestamp": "2026-02-16T09:00:00.000Z",
  "format": "markdown"
}
```

### Screenshot ($0.002/shot)

```bash
node <skill-dir>/scripts/x402-fetch.mjs \
  "https://search.reversesandbox.com/screenshot/?url=https://example.com&width=1280&height=720" \
  --key-file ~/.x402-client/wallet.key \
  --save screenshot.png
```

**Parameters:** `url` (required), `format` (png|jpeg, default png), `width` (320-3840), `height` (200-2160), `fullPage` (true|false), `quality` (1-100, jpeg only)

**Returns:** Binary PNG or JPEG image. Use `--save <file>` to write to disk.

## MCP Server

For MCP-compatible agents (Claude, etc.), use the MCP server:

```bash
# Install
npm install -g x402-tools-mcp

# Run (set your wallet key)
X402_PRIVATE_KEY=0x... x402-tools-mcp
```

**GitHub:** https://github.com/kodos-vibe/x402-tools-mcp

Provides tools: `web_search`, `web_scrape`, `screenshot`

## Free Endpoints (no payment required)

- `GET /health` — Service status
- `GET /routes` — List all endpoints with prices

## Troubleshooting

- **"insufficient funds"**: Wallet needs more USDC or ETH on Base mainnet.
- **402 with no auto-payment**: Ensure setup.sh was run and you're in `~/.x402-client/`.
- **Slow scrape (10s+)**: Complex JS-heavy pages take longer. Use the `timeout` parameter.
- **Empty search results**: Try different query terms. Some niche queries may return fewer results.

## [Additional Markdown]

### references/services.md

# x402 Private Web Tools — Service Reference

**Gateway:** `https://search.reversesandbox.com`
**Network:** Base mainnet (`eip155:8453`)
**Payment:** USDC

## Endpoints

### Web Search
- **Method:** `GET /web/search`
- **Price:** $0.002 USDC per query
- **Params:** `q` (required), `count` (1-20), `offset`
- **Response:** JSON — Brave Search API compatible format

### Web Scrape
- **Method:** `POST /scrape/extract`
- **Price:** $0.005 USDC per page
- **Body:** `{ url, format?, includeLinks?, timeout? }`
- **Response:** JSON — `{ title, content, url, timestamp, format }`

### Screenshot
- **Method:** `GET /screenshot/`
- **Price:** $0.002 USDC per shot
- **Params:** `url` (required), `format` (png|jpeg), `width`, `height`, `fullPage`, `quality`
- **Response:** Binary image (PNG or JPEG)

## Free Endpoints
- `GET /health` — `{ status: "ok", providers: [...] }`
- `GET /routes` — List all paid endpoints with prices and descriptions

## Discovery
Any x402 service returns payment requirements (HTTP 402) when you hit a paid endpoint without payment. The response includes price, network, and payment address. The x402 SDK handles this automatically.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "kodos-vibe",
  "slug": "x402-private-web-tools",
  "displayName": "x402 Private Web Tools",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771306395497,
    "commit": "https://github.com/openclaw/skills/commit/e7ffc4f09b478a78a5a9ea9a5c7a36d0dc6c51f2"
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
let saveTo = null;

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
    case "--save": saveTo = args[++i]; break;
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

  const contentType = response.headers.get("content-type") || "";
  if (contentType.startsWith("image/") || saveTo) {
    const { writeFileSync } = await import("fs");
    const buf = Buffer.from(await response.arrayBuffer());
    if (saveTo) {
      writeFileSync(saveTo, buf);
      if (!quiet) console.error(`Saved ${buf.length} bytes to ${saveTo}`);
    } else {
      process.stdout.write(buf);
    }
  } else {
    const text = await response.text();
    // Try to pretty-print JSON
    try {
      const json = JSON.parse(text);
      console.log(JSON.stringify(json, null, 2));
    } catch {
      console.log(text);
    }
  }

  process.exit(response.ok ? 0 : 1);
} catch (err) {
  console.error(`Error: ${err.message}`);
  process.exit(1);
}
```

