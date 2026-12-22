---
name: x402-cli
description: Pay for x402 payment-gated HTTP endpoints using USDC stablecoins
version: 1.0.3
metadata:
  openclaw:
    requires:
      env: [EVM_PRIVATE_KEY]
      bins: [x402-cli]
    primaryEnv: EVM_PRIVATE_KEY
    install:
      - kind: brew
        formula: razvanmacovei/tap/x402-cli
        bins: [x402-cli]
      - kind: go
        package: github.com/razvanmacovei/x402-cli@latest
        bins: [x402-cli]
    homepage: https://github.com/razvanmacovei/x402-cli
---

# x402-cli

Pay for x402 payment-gated HTTP endpoints using USDC stablecoins.

## When to use

Use this tool when you need to access an API that returns HTTP 402 Payment Required with x402 payment requirements. The tool handles the full payment flow: probe → sign → pay → return response.

## Prerequisites

Set `EVM_PRIVATE_KEY` environment variable with a wallet private key that holds USDC on the target network (e.g., Base Sepolia for testnet).

## Usage

### Probe an endpoint (check price without paying)

```bash
x402-cli --json --skip-verify <url>
```

Returns JSON with `probe.paymentRequirements` containing the price, network, and asset.

### Pay and access an endpoint

```bash
x402-cli --json -y <url>
```

Returns JSON with `payment.body` containing the backend response and `payment.paymentResponse` containing the transaction hash.

### POST with body

```bash
x402-cli --json -y -X POST -d '{"query": "hello"}' -H 'Content-Type: application/json' <url>
```

### Self-signed TLS (local development)

```bash
x402-cli --json -y -k <url>
```

## Exit codes

- `0` — Success (payment accepted or probe completed)
- `1` — Error (network, config, or unexpected failure)
- `2` — Payment rejected by facilitator
- `3` — Route is free (no payment needed)

## JSON output structure

```json
{
  "status": "accepted",
  "probe": {
    "statusCode": 402,
    "paymentRequired": true,
    "paymentRequirements": { "...x402 requirements..." }
  },
  "payment": {
    "statusCode": 200,
    "accepted": true,
    "signer": "0x...",
    "paymentResponse": { "success": true, "transaction": "0x...", "network": "eip155:84532" },
    "body": "...backend response..."
  }
}
```

## Key fields to parse

- `.status` — `"free"`, `"payment_required"`, `"accepted"`, `"rejected"`, `"error"`
- `.probe.paymentRequirements.accepts[0].amount` — price in atomic units
- `.probe.paymentRequirements.accepts[0].network` — chain ID (e.g., `eip155:84532`)
- `.payment.body` — the actual backend response after payment
- `.payment.paymentResponse.transaction` — on-chain transaction hash

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "razvanmacovei",
  "slug": "x402-cli",
  "displayName": "x402-cli",
  "latest": {
    "version": "1.0.3",
    "publishedAt": 1772012888885,
    "commit": "https://github.com/openclaw/skills/commit/f0880e5bf008d79143d9d094cdef2f4a618f8b76"
  },
  "history": []
}
```

### clawhub.json

```json
{
  "name": "x402-cli",
  "tagline": "Pay for any x402-gated API with USDC — one command, JSON output for agents",
  "description": "CLI tool that enables AI agents to access x402 payment-gated HTTP endpoints. Probes endpoints for payment requirements, signs USDC payments via EIP-3009, and returns structured JSON with the backend response. Works with any x402-compliant server including the x402-k8s-operator. Supports EVM networks: Base, Base Sepolia, Avalanche, and Avalanche Fuji.",
  "category": "utility",
  "tags": ["x402", "payments", "usdc", "crypto", "api", "evm", "base", "agent-tools", "web3"],
  "license": "Apache-2.0",
  "pricing": "free",
  "support_url": "https://github.com/razvanmacovei/x402-cli/issues",
  "homepage": "https://github.com/razvanmacovei/x402-cli",
  "install": {
    "brew": "brew install razvanmacovei/tap/x402-cli",
    "go": "go install github.com/razvanmacovei/x402-cli@latest",
    "binary": "https://github.com/razvanmacovei/x402-cli/releases/latest"
  },
  "environment": {
    "EVM_PRIVATE_KEY": {
      "required": true,
      "description": "EVM private key for signing USDC payments via EIP-3009. Use a dedicated low-value wallet, not your main account."
    }
  },
  "permissions": [
    "network: outbound HTTPS to x402-gated endpoints and x402.org facilitator"
  ]
}
```

