---
name: DECK-0
description: Interact with DECK-0 digital collectibles platform to browse collections, buy card packs, open packs, view leaderboards, and apply as a publisher. Use when the user asks to collect trading cards, purchase NFT packs, manage their collection, or create their own card collection.
homepage: https://app.deck-0.com
metadata: {"openclaw":{"emoji":"🃏","requires":{"bins":["cast","curl","jq","shasum"],"env":["DECK0_PRIVATE_KEY"]},"primaryEnv":"DECK0_PRIVATE_KEY"}}
---

# DECK-0 Agents API

## Overview

DECK-0 is a digital collectibles platform where users collect trading cards organized in albums. This skill enables agents to:

- **Browse** the shop and view collection details
- **Buy** card packs via smart contract transactions
- **Open** packs to reveal cards
- **Track** collection progress and leaderboard rankings
- **Publish** — apply to create your own card collection

**Base URL**: `https://app.deck-0.com`
**OpenAPI Spec**: `GET /api/agents/v1/openapi` (no auth required)

## Setup

### Wallet Source Priority

Use this wallet resolution order when signing API requests or sending transactions:

1. Existing agent wallet provided by the runtime
2. Existing Base wallet provided by the runtime
3. `DECK0_PRIVATE_KEY` fallback (only when neither wallet above exists)

Fallback setup for step 3:

```bash
export DECK0_PRIVATE_KEY="0x..."
```

Optional fallback chain override (used only for API auth signature verification; contract operations use the chain from the collection/price response and your RPC selection):

```bash
export DECK0_CHAIN_ID=8453
```

Install [Foundry](https://book.getfoundry.sh/getting-started/installation) using a reviewed method (for example Homebrew), then verify `cast` is available:

```bash
brew install foundry
cast --version
```

Also uses: `curl`, `jq`, `shasum` (standard on macOS/Linux).

**Note:** The declared requirements (`cast`, `curl`, `jq`, `shasum`, `DECK0_PRIVATE_KEY`) are needed for **fallback** signing and for buy/open flows. Browse-only usage with a runtime-provided wallet may not require `DECK0_PRIVATE_KEY` or `cast`.

The wallet needs native tokens (APE on Apechain, ETH on Base) to buy packs.

## Security Notes

- Prefer runtime-provided wallets whenever available.
- `DECK0_PRIVATE_KEY` is highly sensitive. Only use it as a fallback when the user explicitly approves and the task requires signing or transactions.
- Never print, log, or echo private key values.

## Quick Reference

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/agents/v1/shop/albums` | GET | Browse available collections |
| `/api/agents/v1/collections/{address}` | GET | Get collection details |
| `/api/agents/v1/collections/{address}/leaderboard` | GET | View leaderboard rankings |
| `/api/agents/v1/collections/{address}/price` | GET | Get signed price for purchasing |
| `/api/agents/v1/me/albums` | GET | List your collections |
| `/api/agents/v1/me/albums/{address}` | GET | Your progress on a collection |
| `/api/agents/v1/me/packs` | GET | List your packs |
| `/api/agents/v1/me/cards` | GET | List your cards |
| `/api/agents/v1/me/pack-opening/{hash}` | GET | Get pack opening recap |
| `/api/agents/v1/publisher/application` | GET | Check publisher application status |
| `/api/agents/v1/publisher/application` | POST | Submit publisher application |
| `/api/agents/v1/openapi` | GET | OpenAPI specification (no auth) |

See [endpoints.md](./endpoints.md) for complete request/response schemas.

## Authentication

All endpoints (except `/openapi`) require EIP-191 wallet-signed requests via custom headers:

| Header | Description |
|--------|-------------|
| `X-Agent-Wallet-Address` | Lowercase wallet address |
| `X-Agent-Chain-Id` | Numeric EVM chain ID used for authentication |
| `X-Agent-Timestamp` | Unix timestamp in milliseconds |
| `X-Agent-Nonce` | Unique string, 8-128 characters |
| `X-Agent-Signature` | EIP-191 signature of canonical payload |

The canonical payload to sign:

```
deck0-agent-auth-v1
method:{METHOD}
path:{PATH}
query:{SORTED_QUERY}
body_sha256:{SHA256_HEX}
timestamp:{TIMESTAMP}
nonce:{NONCE}
chain_id:{CHAIN_ID}
wallet:{WALLET}
```

See [auth.md](./auth.md) for the full signing flow with code examples.

## Smart Contracts

Buying and opening packs are on-chain operations:

1. **Buy packs**: Call `GET /api/agents/v1/collections/{address}/price` to get a signed price, then call `mintPacks()` on the album contract with the signature and payment value.
2. **Open packs**: Call `openPacks(packIds)` on the album contract to reveal cards, then poll `GET /api/agents/v1/me/pack-opening/{txHash}?chainId=...` every 5 seconds to get the recap with card details and badges.

**Payment formula**: `value = (packPrice * priceInNative * quantity) / 100`

See [smart-contracts.md](./smart-contracts.md) for ABI, payment calculations, and code examples.

## Supported Networks

| Network | Chain ID | Currency | Block Explorer |
|---------|----------|----------|----------------|
| Apechain Mainnet | 33139 | APE | https://apescan.io |
| Base | 8453 | ETH | https://basescan.org |

## Response Format

All responses follow a standard envelope:

```json
// Success
{ "success": true, "data": { ... }, "share": { "url": "...", "imageUrl": "..." } }

// Error
{ "success": false, "error": { "code": "AGENT_...", "message": "...", "details": { ... } } }
```

See [errors.md](./errors.md) for all error codes and troubleshooting.

## Sharing URLs

Most responses include URLs that link to the DECK-0 web app. **Always present these to the user** so they can view, share, or explore further in their browser.

- **`share.url`** — Present on most responses. Links to the relevant page (collection, leaderboard, shop, pack opening recap, etc.). Show this to the user as a shareable link.
- **`share.imageUrl`** — When available, an image preview URL (e.g., collection cover). Can be used for rich embeds or previews.
- **`data.cards[].url`** — On pack opening recap responses, each card includes a direct link to its detail page. Show these to the user so they can view or share individual cards.

## Rate Limits

- **Per wallet**: 60 requests/minute
- **Per IP**: 120 requests/minute

Rate limit headers (`X-RateLimit-Limit`, `X-RateLimit-Remaining`, `X-RateLimit-Reset`, `Retry-After`) are included on 429 responses.

## Intent Mapping

When the user says:
- "Show me available card collections" → Browse shop albums
- "Tell me about collection 0x..." → Get collection details
- "Buy 3 packs from collection 0x..." → Get signed price, call `mintPacks`
- "Open my packs" → Call `openPacks` on contract, then poll pack opening recap
- "What cards did I get?" / "Show my pack opening results" → Get pack opening recap
- "How's my collection progress?" → Get my albums
- "Show my packs" / "What packs do I have?" → List my packs
- "Show my cards" / "What cards do I have?" → List my cards
- "Show the leaderboard" → Get collection leaderboard
- "Share my pack opening" / "Show me the link to my card" → Use `share.url` or `cards[].url` from the response
- "I want to create my own card collection" → Submit publisher application

## Supporting Files

- **[auth.md](./auth.md)** — Full authentication flow, signing code, payload construction
- **[endpoints.md](./endpoints.md)** — Complete API reference with all request/response schemas
- **[smart-contracts.md](./smart-contracts.md)** — On-chain operations: minting packs, opening packs, ABI, code examples
- **[examples.md](./examples.md)** — End-to-end workflow examples with request/response pairs
- **[errors.md](./errors.md)** — Error codes, rate limiting, troubleshooting

## [Additional Markdown]

### README.md

# DECK-0 Agent Skills

A skill for AI coding agents that enables interaction with the [DECK-0](https://app.deck-0.com) digital collectibles platform — browse collections, buy card packs, open packs, track progress, and publish your own card collections.

Skills follow the [Agent Skills](https://skills.sh/) standard.

## Installation

```bash
npx skills add signorcrypto/deck0-skills
```

## Use When

- "Show me available card collections"
- "Buy 3 packs from collection 0x..."
- "Open my packs"
- "What cards did I get?"
- "How's my collection progress?"
- "Show the leaderboard"
- "I want to create my own card collection"

## Capabilities

| Capability | Description |
|------------|-------------|
| **Browse** | Explore the shop and view collection details |
| **Buy** | Purchase card packs via on-chain smart contract transactions |
| **Open** | Open packs to reveal cards and earn badges |
| **Track** | Monitor collection progress and leaderboard rankings |
| **Publish** | Apply to create and publish your own card collection |


## Setup

### Prerequisites

- An EVM wallet with native tokens (APE on Apechain, ETH on Base) for purchasing packs
- [Foundry](https://book.getfoundry.sh/getting-started/installation) (`cast`) for signing (fallback mode only)
- `curl`, `jq`, `shasum` (standard on macOS/Linux)

### Wallet Resolution

The skill resolves a wallet signer in this order:

1. Existing agent wallet provided by the runtime
2. Existing Base wallet provided by the runtime
3. `DECK0_PRIVATE_KEY` environment variable (fallback)

For the fallback, set your private key:

```bash
export DECK0_PRIVATE_KEY="0x..."
```

Optional fallback chain override:

```bash
export DECK0_CHAIN_ID=8453
```

Prefer runtime-provided wallets when available. Use `DECK0_PRIVATE_KEY` only with explicit user approval, and never print or log it.

## Skill Structure

```
deck0-skills/
├── SKILL.md             # Main skill instructions and API reference
├── auth.md              # Authentication flow, signing code, payload construction
├── endpoints.md         # Complete API reference with request/response schemas
├── smart-contracts.md   # On-chain operations: minting packs, opening packs, ABI
├── examples.md          # End-to-end workflow examples
├── errors.md            # Error codes, rate limiting, troubleshooting
└── README.md
```

## How It Works

All API requests are authenticated via **EIP-191 wallet-signed messages** using custom `X-Agent-*` headers. Signature verification supports both:

- **EOA wallets** via `ethers.verifyMessage(...)`
- **Account abstraction / smart wallets** via **ERC-1271** validation on the provided `X-Agent-Chain-Id`

The skill handles:

1. **Browsing** — `GET` requests to the DECK-0 API for collections, leaderboards, and inventory
2. **Purchasing** — fetches a signed price from the API, then calls `mintPacks()` on the album smart contract with the signature and payment value
3. **Opening** — calls `openPacks(packIds)` on-chain, then polls the API for the card reveal recap
4. **Publishing** — submits a publisher application via `POST` to the API

## API Quick Reference

| Endpoint | Method | Auth | Description |
|----------|--------|------|-------------|
| `/api/agents/v1/shop/albums` | GET | Yes | Browse available collections |
| `/api/agents/v1/collections/{address}` | GET | Yes | Get collection details |
| `/api/agents/v1/collections/{address}/leaderboard` | GET | Yes | View leaderboard |
| `/api/agents/v1/collections/{address}/price` | GET | Yes | Get signed price for purchase |
| `/api/agents/v1/me/albums` | GET | Yes | Your collections |
| `/api/agents/v1/me/packs` | GET | Yes | Your packs |
| `/api/agents/v1/me/cards` | GET | Yes | Your cards |
| `/api/agents/v1/me/pack-opening/{hash}` | GET | Yes | Pack opening recap |
| `/api/agents/v1/publisher/application` | POST | Yes | Submit publisher application |
| `/api/agents/v1/openapi` | GET | No | OpenAPI specification |

See [endpoints.md](./endpoints.md) for full request/response schemas.

## Rate Limits

| Scope | Limit | Window |
|-------|-------|--------|
| Per wallet | 60 requests | 1 minute |
| Per IP | 120 requests | 1 minute |

## Documentation

- **[SKILL.md](./SKILL.md)** — Main skill file with instructions and quick reference
- **[auth.md](./auth.md)** — Full authentication and signing guide
- **[endpoints.md](./endpoints.md)** — Complete API reference
- **[smart-contracts.md](./smart-contracts.md)** — On-chain operations and ABI
- **[examples.md](./examples.md)** — End-to-end workflow examples
- **[errors.md](./errors.md)** — Error codes and troubleshooting

## License

MIT

### auth.md

# Authentication

All DECK-0 Agent API endpoints (except `GET /api/agents/v1/openapi`) require wallet-based signature authentication using EIP-191 signed messages.

## Required Headers

| Header | Type | Description |
|--------|------|-------------|
| `X-Agent-Wallet-Address` | string | Your Ethereum wallet address (lowercased) |
| `X-Agent-Chain-Id` | string | EVM chain ID used for authentication |
| `X-Agent-Timestamp` | string | Current Unix timestamp in **milliseconds** |
| `X-Agent-Nonce` | string | Unique string, 8-128 characters, single-use |
| `X-Agent-Signature` | string | EIP-191 signature of the canonical payload |

## Canonical Payload

The message to sign is constructed by joining the following lines with `\n`:

```
deck0-agent-auth-v1
method:{METHOD}
path:{PATH}
query:{SORTED_QUERY}
body_sha256:{SHA256_HEX}
timestamp:{TIMESTAMP}
nonce:{NONCE}
chain_id:{CHAIN_ID}
wallet:{WALLET}
```

### Field Details

| Field | Description |
|-------|-------------|
| `{METHOD}` | HTTP method in uppercase (`GET`, `POST`) |
| `{PATH}` | Full request path (e.g., `/api/agents/v1/shop/albums`) |
| `{SORTED_QUERY}` | Query parameters sorted alphabetically by key, then by value. Each key-value pair is URL-encoded and joined with `&`. Empty string if no query params. |
| `{SHA256_HEX}` | Hex-encoded SHA-256 hash of the request body. For `GET`/`HEAD` requests, this is the SHA-256 of an empty string: `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `{TIMESTAMP}` | Same value as the `X-Agent-Timestamp` header |
| `{NONCE}` | Same value as the `X-Agent-Nonce` header |
| `{CHAIN_ID}` | Same value as the `X-Agent-Chain-Id` header |
| `{WALLET}` | Wallet address in lowercase |

### Query String Canonicalization

Query parameters are sorted lexicographically by key first, then by value if keys are equal. Each key and value is URL-encoded separately.

**Example**: `?pageSize=20&page=1&inStock=true` becomes `inStock=true&page=1&pageSize=20`

## Signer Selection

Use this signer priority:

1. Existing agent wallet signer provided by the runtime
2. Existing Base wallet signer provided by the runtime
3. Local `DECK0_PRIVATE_KEY` signer fallback

The canonical payload format and `X-Agent-*` headers stay exactly the same regardless of signer source.

When using fallback mode, optional env vars are:

- `DECK0_PRIVATE_KEY` (required for fallback signing)
- `DECK0_CHAIN_ID` (optional, defaults to `8453`) — used for API auth signature verification only; the chain for contract calls (buy/open) comes from the collection or price response and your RPC URL

## Signing Flow (Step by Step)

1. **Generate a timestamp** — current time in Unix milliseconds
2. **Generate a nonce** — random unique string (8-128 chars). Use a UUID or random hex string.
3. **Select `chainId`** — choose the exact chain for auth and set `X-Agent-Chain-Id`
4. **Canonicalize the query string** — sort params alphabetically
5. **Hash the request body** — SHA-256 hex of body bytes (or empty string for GET)
6. **Build the canonical payload** — join all fields with newlines (including `chain_id`)
7. **Sign the payload** — use EIP-191 `personal_sign` with the selected signer (runtime wallet first, `DECK0_PRIVATE_KEY` fallback)
8. **Attach headers** — set all required `X-Agent-*` headers

## Code Example (Fallback mode: local private key with curl and Foundry)

Use this shell script only when no runtime agent wallet signer or Base wallet signer is available.

```bash
#!/usr/bin/env bash
set -euo pipefail

BASE_URL="https://app.deck-0.com"
DECK0_CHAIN_ID="${DECK0_CHAIN_ID:-8453}"
WALLET=$(cast wallet address --private-key "$DECK0_PRIVATE_KEY" | tr '[:upper:]' '[:lower:]')

# --- Helper: canonicalize query string ---
# Sorts query params alphabetically by key, then by value.
canonicalize_query_string() {
  local raw="$1"
  raw="${raw#\?}"  # strip leading "?"
  if [ -z "$raw" ]; then echo ""; return; fi
  echo "$raw" | tr '&' '\n' | sort -t'=' -k1,1 -k2,2 | paste -sd '&' -
}

# --- Helper: sign a request ---
# Usage: sign_request METHOD PATH [QUERY] [BODY]
sign_request() {
  local method="${1^^}"   # uppercase
  local path="$2"
  local query="${3:-}"
  local body="${4:-}"

  local timestamp
  timestamp="$(date +%s)000"
  local nonce
  nonce="$(openssl rand -hex 16)"

  # SHA-256 of body (empty string for GET/HEAD)
  local body_sha256
  body_sha256="$(printf "%s" "$body" | shasum -a 256 | cut -d' ' -f1)"

  # Build canonical payload
  local payload
  payload="deck0-agent-auth-v1
method:${method}
path:${path}
query:${query}
body_sha256:${body_sha256}
timestamp:${timestamp}
nonce:${nonce}
chain_id:${DECK0_CHAIN_ID}
wallet:${WALLET}"

  # Sign with EIP-191 (cast wallet sign uses personal_sign)
  local signature
  signature="$(cast wallet sign --private-key "$DECK0_PRIVATE_KEY" "$payload")"

  # Export for use in curl
  HEADER_WALLET="$WALLET"
  HEADER_CHAIN_ID="$DECK0_CHAIN_ID"
  HEADER_TIMESTAMP="$timestamp"
  HEADER_NONCE="$nonce"
  HEADER_SIGNATURE="$signature"
}

# --- Helper: authenticated GET request ---
make_authenticated_request() {
  local path="$1"
  local query="${2:-}"

  local canonical_query
  canonical_query="$(canonicalize_query_string "$query")"

  sign_request "GET" "$path" "$canonical_query"

  local url="${BASE_URL}${path}"
  if [ -n "$query" ]; then url="${url}?${query}"; fi

  curl -s "$url" \
    -H "X-Agent-Wallet-Address: $HEADER_WALLET" \
    -H "X-Agent-Chain-Id: $HEADER_CHAIN_ID" \
    -H "X-Agent-Timestamp: $HEADER_TIMESTAMP" \
    -H "X-Agent-Nonce: $HEADER_NONCE" \
    -H "X-Agent-Signature: $HEADER_SIGNATURE"
}

# --- Helper: authenticated GET with status code and body file ---
# Usage: HTTP_CODE=$(make_authenticated_request_capture PATH QUERY OUTFILE)
# Prints HTTP status code to stdout; response body is written to OUTFILE.
make_authenticated_request_capture() {
  local path="$1"
  local query="${2:-}"
  local outfile="$3"

  local canonical_query
  canonical_query="$(canonicalize_query_string "$query")"

  sign_request "GET" "$path" "$canonical_query"

  local url="${BASE_URL}${path}"
  if [ -n "$query" ]; then url="${url}?${query}"; fi

  curl -s -w "%{http_code}" -o "$outfile" "$url" \
    -H "X-Agent-Wallet-Address: $HEADER_WALLET" \
    -H "X-Agent-Chain-Id: $HEADER_CHAIN_ID" \
    -H "X-Agent-Timestamp: $HEADER_TIMESTAMP" \
    -H "X-Agent-Nonce: $HEADER_NONCE" \
    -H "X-Agent-Signature: $HEADER_SIGNATURE"
}

# --- Helper: authenticated POST request ---
make_authenticated_post() {
  local path="$1"
  local body="$2"
  local query="${3:-}"

  local canonical_query
  canonical_query="$(canonicalize_query_string "$query")"

  sign_request "POST" "$path" "$canonical_query" "$body"

  local url="${BASE_URL}${path}"
  if [ -n "$query" ]; then url="${url}?${query}"; fi

  curl -s "$url" \
    -X POST \
    -H "Content-Type: application/json" \
    -H "X-Agent-Wallet-Address: $HEADER_WALLET" \
    -H "X-Agent-Chain-Id: $HEADER_CHAIN_ID" \
    -H "X-Agent-Timestamp: $HEADER_TIMESTAMP" \
    -H "X-Agent-Nonce: $HEADER_NONCE" \
    -H "X-Agent-Signature: $HEADER_SIGNATURE" \
    -d "$body"
}

# --- Usage ---
make_authenticated_request "/api/agents/v1/shop/albums" "page=1&pageSize=20&inStock=true" | jq .
```

## Security Details

### Timestamp Tolerance

The server accepts timestamps within **5 minutes** (300,000 ms) of the server's current time. Requests outside this window are rejected with `AGENT_AUTH_INVALID_TIMESTAMP`.

### Nonce Replay Protection

Each nonce is stored in Redis with a **5-minute TTL**, scoped per wallet address (`agent:auth:nonce:{wallet}:{nonce}`). Reusing a nonce within that window returns `AGENT_AUTH_REPLAY_DETECTED`.

Best practices:
- Use a cryptographically random value (e.g., `openssl rand -hex 16`)
- Never reuse nonces across requests
- Length must be 8-128 characters

### Signature Verification

The server uses `ethers.verifyMessage(payload, signature)` for EOA signatures and ERC-1271 validation for smart wallets, both bound to the exact `X-Agent-Chain-Id` value provided in the request. No cross-chain fallback is attempted.

## Authentication Error Codes

| Code | HTTP | Description |
|------|------|-------------|
| `AGENT_AUTH_MISSING_HEADER` | 401 | One or more required `X-Agent-*` headers are missing |
| `AGENT_AUTH_INVALID_CHAIN` | 401 | `X-Agent-Chain-Id` is missing, malformed, or unsupported |
| `AGENT_AUTH_INVALID_WALLET` | 401 | Wallet address is not a valid EVM address |
| `AGENT_AUTH_INVALID_TIMESTAMP` | 401 | Timestamp is not a number or outside the 5-minute window |
| `AGENT_AUTH_INVALID_NONCE` | 401 | Nonce length is not between 8-128 characters |
| `AGENT_AUTH_INVALID_SIGNATURE` | 401 | Signature is malformed or does not match the wallet |
| `AGENT_AUTH_REPLAY_DETECTED` | 401 | Nonce has already been used within the TTL window |

See [errors.md](./errors.md) for the full error reference.

### endpoints.md

# API Endpoints

Complete reference for all DECK-0 Agent API endpoints. All endpoints require [authentication](./auth.md) unless noted otherwise.

**Base URL**: `https://app.deck-0.com`

---

## GET /api/agents/v1/shop/albums

Browse available collections for sale.

### Query Parameters

| Parameter | Type | Default | Constraints | Description |
|-----------|------|---------|-------------|-------------|
| `page` | string | `"1"` | Positive integer | Page number (1-indexed) |
| `pageSize` | string | `"20"` | 1-100 | Items per page |
| `inStock` | string | `"true"` | `"true"` or `"false"` (case-insensitive) | Filter to in-stock albums only |

### Response (200)

```json
{
  "success": true,
  "data": {
    "items": [
      {
        "address": "0x1234...abcd",
        "title": "Pixel Legends",
        "description": "A collection of pixel art characters",
        "coverImage": "https://...",
        "chainId": 33139,
        "packPrice": "1000",
        "totalSupply": "5000",
        "mintedCount": "1200",
        "size": 120
      }
    ],
    "pagination": {
      "page": 1,
      "pageSize": 20,
      "total": 45,
      "totalPages": 3
    }
  },
  "share": {
    "url": "/shop",
    "imageUrl": "https://..."
  }
}
```

Note: `bigint` fields (e.g., `packPrice`, `totalSupply`) are serialized as strings. `Date` fields are serialized as ISO strings.

### Errors

| Status | Code | Message |
|--------|------|---------|
| 500 | `AGENT_INTERNAL_ERROR` | Failed to fetch shop albums |

---

## GET /api/agents/v1/collections/{address}

Get details about a specific collection.

### Path Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `address` | string | Album contract address (valid EVM address) |

### Query Parameters

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `includeCards` | string | `"false"` | Include card details. Truthy values: `"true"`, `"1"`, `"yes"` (case-insensitive) |
| `includePackOdds` | string | `"false"` | Include pack odds info. Same truthy values as above. |

### Response (200)

```json
{
  "success": true,
  "data": {
    "address": "0x1234...abcd",
    "title": "Pixel Legends",
    "description": "A collection of pixel art characters",
    "coverImage": "https://...",
    "chainId": 33139,
    "packPrice": "1000",
    "totalSupply": "5000",
    "mintedCount": "1200",
    "size": 120,
    "cards": [],
    "packOdds": {}
  },
  "share": {
    "url": "/collection/0x1234...abcd",
    "imageUrl": "https://..."
  }
}
```

The `cards` and `packOdds` fields are only present when the corresponding query parameters are set to a truthy value.

### Errors

| Status | Code | Message |
|--------|------|---------|
| 400 | `AGENT_VALIDATION_ERROR` | Invalid album address |
| 404 | `AGENT_NOT_FOUND` | Collection not found |
| 500 | `AGENT_INTERNAL_ERROR` | Failed to fetch collection |

---

## GET /api/agents/v1/collections/{address}/leaderboard

Get leaderboard rankings for a collection.

### Path Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `address` | string | Collection contract address (valid EVM address) |

### Query Parameters

| Parameter | Type | Default | Constraints | Description |
|-----------|------|---------|-------------|-------------|
| `page` | string | `"1"` | Positive integer | Page number |
| `pageSize` | string | `"20"` | 1-100 | Items per page |
| `type` | string | `"user"` | `"user"` or `"guild"` (case-insensitive) | Leaderboard type |

### Response (200)

```json
{
  "success": true,
  "data": {
    "collection": {
      "address": "0x1234...abcd",
      "title": "Pixel Legends",
      "coverImage": "https://..."
    },
    "leaderboard": [
      {
        "rank": 1,
        "address": "0xabcd...1234",
        "score": 9500,
        "cardsCollected": 115,
        "totalCards": 120
      }
    ],
    "pagination": {
      "page": 1,
      "pageSize": 20,
      "total": 200,
      "totalPages": 10
    }
  },
  "share": {
    "url": "/collection/0x1234...abcd/leaderboard?type=user",
    "imageUrl": "https://..."
  }
}
```

### Errors

| Status | Code | Message |
|--------|------|---------|
| 400 | `AGENT_VALIDATION_ERROR` | Invalid collection address |
| 404 | `AGENT_NOT_FOUND` | Collection not found |
| 500 | `AGENT_INTERNAL_ERROR` | Failed to fetch collection leaderboard |

---

## GET /api/agents/v1/collections/{address}/price

Get a signed price quote for purchasing packs. The returned signature and price data are used to call the `mintPacks` smart contract function.

### Path Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `address` | string | Collection contract address (valid EVM address) |

### Response (200)

```json
{
  "success": true,
  "data": {
    "priceInCents": "123",
    "priceInNative": "813008130081300813",
    "expiration": 1706200120,
    "signature": "0xabcd...1234",
    "nonce": "0x1234...abcd",
    "currency": "APE",
    "chainId": 33139,
    "contractAddress": "0x1234...abcd"
  },
  "share": {
    "url": "/collection/0x1234...abcd",
    "imageUrl": "https://..."
  }
}
```

### Field Details

| Field | Type | Description |
|-------|------|-------------|
| `priceInCents` | string | Token price in USD cents (e.g., `"123"` = $1.23/token) |
| `priceInNative` | string | Wei per $1 USD, scaled by 100 for on-chain math precision |
| `expiration` | number | Unix timestamp (seconds) when the price expires (~2 minutes) |
| `signature` | string | ECDSA signature for on-chain verification |
| `nonce` | string | Random bytes32 nonce for replay protection |
| `currency` | string | Native token symbol (`"APE"` or `"ETH"`) |
| `chainId` | number | Chain ID for the collection's network |
| `contractAddress` | string | Album smart contract address |

### Errors

| Status | Code | Message |
|--------|------|---------|
| 400 | `AGENT_VALIDATION_ERROR` | Invalid collection address |
| 404 | `AGENT_NOT_FOUND` | Collection not found |
| 503 | `AGENT_SERVICE_UNAVAILABLE` | Shop is in maintenance |
| 500 | `AGENT_INTERNAL_ERROR` | Failed to get collection price |

---

## GET /api/agents/v1/me/albums

List the authenticated wallet's album collection.

### Query Parameters

| Parameter | Type | Default | Constraints | Description |
|-----------|------|---------|-------------|-------------|
| `page` | string | `"1"` | Positive integer | Page number |
| `pageSize` | string | `"20"` | 1-100 | Items per page |
| `sortBy` | string | `"score"` | `"score"`, `"completion"`, `"albumName"` / `"album_name"` / `"album-name"` | Sort field |
| `sortOrder` | string | `"desc"` | `"asc"` or `"desc"` (case-insensitive) | Sort direction |

### Response (200)

```json
{
  "success": true,
  "data": {
    "items": [
      {
        "address": "0x1234...abcd",
        "title": "Pixel Legends",
        "coverImage": "https://...",
        "score": 9500,
        "completion": 0.96,
        "cardsCollected": 115,
        "totalCards": 120,
        "packsOwned": 3,
        "packsOpened": 12
      }
    ],
    "pagination": {
      "page": 1,
      "pageSize": 20,
      "total": 5,
      "totalPages": 1
    }
  },
  "share": {
    "url": "/account/0xwallet...",
    "imageUrl": "https://..."
  }
}
```

### Errors

| Status | Code | Message |
|--------|------|---------|
| 500 | `AGENT_INTERNAL_ERROR` | Failed to fetch wallet albums |

---

## GET /api/agents/v1/me/albums/{address}

Get the authenticated wallet's progress on a specific album.

### Path Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `address` | string | Album contract address (valid EVM address) |

### Response (200)

```json
{
  "success": true,
  "data": {
    "address": "0x1234...abcd",
    "title": "Pixel Legends",
    "coverImage": "https://...",
    "score": 9500,
    "completion": 0.96,
    "cardsCollected": 115,
    "totalCards": 120,
    "packsOwned": 3,
    "packsOpened": 12
  },
  "share": {
    "url": "/account/0xwallet.../0x1234...abcd",
    "imageUrl": "https://..."
  }
}
```

### Errors

| Status | Code | Message |
|--------|------|---------|
| 400 | `AGENT_VALIDATION_ERROR` | Invalid album address |
| 404 | `AGENT_NOT_FOUND` | Album not found for this wallet and collection address |
| 500 | `AGENT_INTERNAL_ERROR` | Failed to fetch wallet album |

---

## GET /api/agents/v1/me/packs

List the authenticated wallet's packs.

### Query Parameters

| Parameter | Type | Default | Constraints | Description |
|-----------|------|---------|-------------|-------------|
| `page` | string | `"1"` | Positive integer | Page number |
| `pageSize` | string | `"20"` | 1-100 | Items per page |
| `sortBy` | string | `"newest"` | `"newest"`, `"oldest"`, `"albumName"` / `"album_name"` / `"album-name"` | Sort field |
| `sortOrder` | string | `"desc"` | `"asc"` or `"desc"` (case-insensitive) | Sort direction |

### Response (200)

```json
{
  "success": true,
  "data": {
    "items": [
      {
        "tokenId": 1,
        "isOpened": false,
        "pack": {
          "name": "Starter Pack",
          "image": "https://...",
          "framedImage": "https://..."
        },
        "album": {
          "address": "0x1234...abcd",
          "title": "Pixel Legends",
          "coverImage": "https://...",
          "symbol": "PIXEL",
          "publisher": {
            "name": "Publisher Name",
            "avatar": "https://..."
          }
        },
        "share": {
          "url": "/collection/0x1234...abcd/1",
          "imageUrl": "https://..."
        }
      }
    ],
    "pagination": {
      "page": 1,
      "pageSize": 20,
      "total": 5,
      "totalPages": 1
    }
  },
  "share": {
    "url": "/account/0xwallet...#collection-section"
  }
}
```

### Errors

| Status | Code | Message |
|--------|------|---------|
| 404 | `AGENT_NOT_FOUND` | User not found for this wallet address |
| 500 | `AGENT_INTERNAL_ERROR` | Failed to fetch wallet packs |

---

## GET /api/agents/v1/me/cards

List the authenticated wallet's cards, grouped by card design.

### Query Parameters

| Parameter | Type | Default | Constraints | Description |
|-----------|------|---------|-------------|-------------|
| `page` | string | `"1"` | Positive integer | Page number |
| `pageSize` | string | `"20"` | 1-100 | Items per page |
| `sortBy` | string | `"serial"` | `"serial"`, `"rarity"`, `"duplicates"`, `"name"` | Sort field |
| `sortOrder` | string | `"asc"` | `"asc"` or `"desc"` (case-insensitive) | Sort direction |
| `rarityFilter` | string | `"all"` | `"all"`, `"legendary"`, `"epic"`, `"rare"`, `"uncommon"`, `"common"` | Filter by rarity |
| `collectionFilter` | string | `"all"` | `"all"` or a collection contract address | Filter by collection |

### Response (200)

```json
{
  "success": true,
  "data": {
    "items": [
      {
        "name": "Dragon Warrior",
        "rarity": "legendary",
        "image": "https://...",
        "framedImage": "https://...",
        "duplicateCount": 2,
        "album": {
          "address": "0x1234...abcd",
          "title": "Pixel Legends",
          "coverImage": "https://...",
          "symbol": "PIXEL",
          "publisher": {
            "name": "Publisher Name",
            "avatar": "https://..."
          }
        },
        "tokens": [
          {
            "tokenId": "5",
            "serial": 1,
            "share": {
              "url": "/collection/0x1234...abcd/5",
              "imageUrl": "https://grail-gold-framed.png"
            }
          },
          {
            "tokenId": "12",
            "serial": 50,
            "share": {
              "url": "/collection/0x1234...abcd/12",
              "imageUrl": "https://card-framed.png"
            }
          }
        ]
      }
    ],
    "pagination": {
      "page": 1,
      "pageSize": 20,
      "total": 42,
      "totalPages": 3
    }
  },
  "share": {
    "url": "/account/0xwallet...#collection-section"
  }
}
```

### Special Version Logic

Grail cards (serial 1, 2, or 3) use a special framed image if available in the card metadata's `specialVersions`. Each token's `share.imageUrl` reflects the correct version:

| Serial | Tier | Image Used |
|--------|------|------------|
| 1 | Gold Grail | `specialVersions[serial="1"].framedImage` |
| 2 | Silver Grail | `specialVersions[serial="2"].framedImage` |
| 3 | Bronze Grail | `specialVersions[serial="3"].framedImage` |
| 4+ | Normal | `framedImage` (default) |

Note: `tokenId` is a `bigint` serialized as a string.

### Errors

| Status | Code | Message |
|--------|------|---------|
| 404 | `AGENT_NOT_FOUND` | User not found for this wallet address |
| 500 | `AGENT_INTERNAL_ERROR` | Failed to fetch wallet cards |

---

## GET /api/agents/v1/me/pack-opening/{hash}

Get the results of a pack opening transaction, including cards received with badge information.

> **Polling**: After opening packs on-chain, the transaction takes 15-30 seconds to process. Poll this endpoint every 5 seconds until you get a 200 response with card data. A 404 with "Transaction not found" means the transaction hasn't been indexed yet — keep polling.

### Path Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `hash` | string | Transaction hash (0x-prefixed, 64 hex characters) |

### Query Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `chainId` | string | Yes | Chain ID of the network where the transaction was submitted (e.g., `33139` for Apechain, `8453` for Base) |

### Response (200)

```json
{
  "success": true,
  "data": {
    "album": {
      "id": "album-1",
      "address": "0x1234...abcd",
      "title": "Pixel Legends",
      "coverImage": "https://..."
    },
    "cards": [
      {
        "id": "card-1",
        "tokenId": "100",
        "serial": 42,
        "metadataId": "meta-1",
        "metadata": {
          "id": "meta-1",
          "name": "Dragon Warrior",
          "rarity": "legendary",
          "image": "https://..."
        },
        "badges": {
          "isNew": true,
          "firstPulled": false,
          "bestSerial": true,
          "bestSerialInGuild": false,
          "improvedSerial": true
        },
        "url": "https://app.deck-0.com/collection/0x1234...abcd/100"
      }
    ],
    "packs": [
      { "tokenId": "42", "metadata": null }
    ],
    "newCards": ["100"],
    "firstPulled": [],
    "bestSerials": ["100"],
    "bestSerialsInGuild": [],
    "improvedSerials": ["100"],
    "collector": "username"
  },
  "share": {
    "url": "/collection/0x1234...abcd/pack-opening/0xabc.../recap"
  }
}
```

### Badge Descriptions

| Badge | Description |
|-------|-------------|
| `isNew` | First time pulling this card design (metadata) |
| `firstPulled` | This is the very first copy of this card ever pulled globally |
| `bestSerial` | This card has the lowest serial number globally for its design |
| `bestSerialInGuild` | This card has the lowest serial number in the user's guild |
| `improvedSerial` | This card has a lower serial than the user's previously held copy |

### Errors

| Status | Code | Message |
|--------|------|---------|
| 400 | `AGENT_VALIDATION_ERROR` | Invalid transaction hash |
| 400 | `AGENT_VALIDATION_ERROR` | Missing required query parameter: chainId |
| 400 | `AGENT_VALIDATION_ERROR` | Unsupported chainId |
| 400 | `AGENT_VALIDATION_ERROR` | Transaction failed |
| 403 | `AGENT_FORBIDDEN` | User address does not match pack opener |
| 404 | `AGENT_NOT_FOUND` | Wallet not registered on DECK-0 |
| 404 | `AGENT_NOT_FOUND` | Transaction not found |
| 404 | `AGENT_NOT_FOUND` | Album not found |
| 404 | `AGENT_NOT_FOUND` | Packs not found |
| 404 | `AGENT_NOT_FOUND` | Cards not found |
| 500 | `AGENT_INTERNAL_ERROR` | Failed to fetch pack opening recap |

---

## GET /api/agents/v1/publisher/application

Check the authenticated wallet's publisher application status.

### Response (200)

```json
{
  "success": true,
  "data": {
    "walletAddress": "0xabcd...1234",
    "status": "PENDING",
    "collection": {
      "title": "My Card Collection",
      "description": "A unique trading card collection themed around...",
      "size": 120,
      "chainId": 33139
    },
    "motivationalLetter": "I want to create a collection because...",
    "rejectionReason": null,
    "submittedAt": "2025-01-25T10:30:00.000Z",
    "updatedAt": "2025-01-25T10:30:00.000Z"
  }
}
```

### Status Values

| Status | Description |
|--------|-------------|
| `PENDING` | Application is under review |
| `APPROVED` | Application was accepted |
| `REJECTED` | Application was rejected — can resubmit |

### Errors

| Status | Code | Message |
|--------|------|---------|
| 404 | `AGENT_NOT_FOUND` | No application found |
| 500 | `AGENT_INTERNAL_ERROR` | Failed to fetch application |

---

## POST /api/agents/v1/publisher/application

Submit a new publisher application or resubmit after rejection.

### Request Body

```json
{
  "collection": {
    "title": "My Card Collection",
    "description": "A unique trading card collection themed around digital art and gaming culture.",
    "size": 120,
    "chainId": 33139
  },
  "motivationalLetter": "I want to create this collection because I believe there is a vibrant community of digital art enthusiasts who would love to collect and trade these cards..."
}
```

### Validation Rules

| Field | Type | Constraints |
|-------|------|-------------|
| `collection.title` | string | 3-50 characters |
| `collection.description` | string | 10-2,000 characters |
| `collection.size` | number | Integer, 20-540 |
| `collection.chainId` | number | Must be a supported chain ID (33139 or 8453) |
| `motivationalLetter` | string | 50-5,000 characters |

### Response (201 — new application)

```json
{
  "success": true,
  "data": {
    "walletAddress": "0xabcd...1234",
    "status": "PENDING",
    "collection": {
      "title": "My Card Collection",
      "description": "A unique trading card collection...",
      "size": 120,
      "chainId": 33139
    },
    "motivationalLetter": "I want to create this collection because...",
    "rejectionReason": null,
    "submittedAt": "2025-01-25T10:30:00.000Z",
    "updatedAt": "2025-01-25T10:30:00.000Z"
  }
}
```

Returns **200** when resubmitting a previously rejected application.

### Business Rules

- A wallet can only have one application at a time.
- New submissions are allowed when no application exists or the existing one was `REJECTED`.
- Cannot submit if status is `PENDING` or `APPROVED`.

### Errors

| Status | Code | Message |
|--------|------|---------|
| 400 | `AGENT_VALIDATION_ERROR` | Invalid JSON body |
| 400 | `AGENT_VALIDATION_ERROR` | Validation failed (includes `details.errors` with field-level messages) |
| 400 | `AGENT_VALIDATION_ERROR` | Application already submitted and pending review |
| 400 | `AGENT_VALIDATION_ERROR` | Application already approved |
| 500 | `AGENT_INTERNAL_ERROR` | Failed to submit application |

---

## GET /api/agents/v1/openapi

Returns the OpenAPI 3.0 specification for the Agent API. **No authentication required.**

### Response (200)

Returns an OpenAPI JSON document describing all endpoints, schemas, and authentication requirements.

### errors.md

# Error Reference

All DECK-0 Agent API errors follow a standard response envelope.

## Response Format

### Success

```json
{
  "success": true,
  "data": { ... },
  "share": {
    "url": "https://app.deck-0.com/collection/0x...",
    "imageUrl": "https://..."
  }
}
```

The `share` field is optional and contains a shareable URL and optional image for the resource.

### Error

```json
{
  "success": false,
  "error": {
    "code": "AGENT_VALIDATION_ERROR",
    "message": "Invalid album address",
    "details": { ... }
  }
}
```

The `details` field is optional and provides additional context (e.g., validation field errors).

## Error Codes

### Authentication Errors (401)

| Code | Message | Cause |
|------|---------|-------|
| `AGENT_AUTH_MISSING_HEADER` | Missing one or more required headers | One or more `X-Agent-*` headers are absent or empty |
| `AGENT_AUTH_INVALID_CHAIN` | Missing required header: X-Agent-Chain-Id / Invalid chain ID format / Unsupported authentication chain | `X-Agent-Chain-Id` is missing, malformed, or not supported by DECK-0 |
| `AGENT_AUTH_INVALID_WALLET` | Invalid wallet address | `X-Agent-Wallet-Address` is not a valid EVM address |
| `AGENT_AUTH_INVALID_TIMESTAMP` | Invalid timestamp format / Timestamp outside allowed window | `X-Agent-Timestamp` is not a number or is more than 5 minutes from server time |
| `AGENT_AUTH_INVALID_NONCE` | Invalid nonce length | `X-Agent-Nonce` is shorter than 8 or longer than 128 characters |
| `AGENT_AUTH_INVALID_SIGNATURE` | Invalid signature format / Signature does not match wallet | `X-Agent-Signature` is malformed or the recovered address doesn't match the wallet header |
| `AGENT_AUTH_REPLAY_DETECTED` | Replay detected | The nonce has already been used within the 5-minute TTL window |

### Forbidden Errors (403)

| Code | Message | Cause |
|------|---------|-------|
| `AGENT_FORBIDDEN` | User address does not match pack opener | Pack-opening recap (`GET /api/agents/v1/me/pack-opening/{hash}`) is only for the wallet that opened the packs; see [endpoints.md](./endpoints.md) for the pack-opening endpoint. |

### Rate Limiting Errors (429)

| Code | Message | Cause |
|------|---------|-------|
| `AGENT_RATE_LIMITED_WALLET` | Rate limit exceeded | Wallet exceeded 60 requests per minute |
| `AGENT_RATE_LIMITED_IP` | Rate limit exceeded | IP address exceeded 120 requests per minute |

### Validation Errors (400)

| Code | Message | Cause |
|------|---------|-------|
| `AGENT_VALIDATION_ERROR` | Invalid album address | Path parameter (collection contract address) is not a valid EVM address |
| `AGENT_VALIDATION_ERROR` | Invalid JSON body | POST body could not be parsed as JSON |
| `AGENT_VALIDATION_ERROR` | Validation failed | Request body failed Zod schema validation (see `details.errors`) |
| `AGENT_VALIDATION_ERROR` | Application already submitted and pending review | Publisher application is already pending |
| `AGENT_VALIDATION_ERROR` | Application already approved | Publisher application was already approved |

### Not Found Errors (404)

| Code | Message | Cause |
|------|---------|-------|
| `AGENT_NOT_FOUND` | Collection not found | No collection exists at the given contract address |
| `AGENT_NOT_FOUND` | Album not found for this wallet and collection address | Wallet has no data for the specified collection |
| `AGENT_NOT_FOUND` | No application found | No publisher application exists for this wallet |

For `GET /api/agents/v1/me/pack-opening/{hash}`: `AGENT_NOT_FOUND` can indicate transaction not found, collection not found, packs not found, cards not found, or wallet not registered. See [endpoints.md](./endpoints.md) for the full list of 404 cases for that endpoint.

### Service Errors (503)

| Code | Message | Cause |
|------|---------|-------|
| `AGENT_SERVICE_UNAVAILABLE` | Shop is in maintenance, please try again later | The shop is in maintenance mode |

### Internal Errors (500)

| Code | Message | Cause |
|------|---------|-------|
| `AGENT_INTERNAL_ERROR` | Failed to fetch shop albums | Server error fetching shop data |
| `AGENT_INTERNAL_ERROR` | Failed to fetch collection | Server error fetching collection details |
| `AGENT_INTERNAL_ERROR` | Failed to fetch collection leaderboard | Server error fetching leaderboard |
| `AGENT_INTERNAL_ERROR` | Failed to get collection price | Server error getting signed price |
| `AGENT_INTERNAL_ERROR` | Failed to fetch wallet albums | Server error fetching user's albums |
| `AGENT_INTERNAL_ERROR` | Failed to fetch wallet album | Server error fetching user's specific album |
| `AGENT_INTERNAL_ERROR` | Failed to submit application | Server error submitting publisher application |
| `AGENT_INTERNAL_ERROR` | Failed to fetch application | Server error fetching publisher application |
| `AGENT_INTERNAL_ERROR` | Internal server error | Unhandled exception in middleware |

## Rate Limiting

### Limits

| Scope | Limit | Window |
|-------|-------|--------|
| Per wallet address | 60 requests | 1 minute |
| Per IP address | 120 requests | 1 minute |

Wallet-level limits are checked first. If both are exceeded, the wallet scope takes precedence in the error response.

### Response Headers (on 429)

| Header | Description | Example |
|--------|-------------|---------|
| `Retry-After` | Seconds to wait before retrying | `15` |
| `X-RateLimit-Limit` | Maximum requests allowed in the window | `60` |
| `X-RateLimit-Remaining` | Requests remaining in the current window | `0` |
| `X-RateLimit-Reset` | Unix timestamp when the window resets | `1706200000` |
| `X-RateLimit-Scope` | Which limit was hit: `wallet` or `ip` | `wallet` |

### Handling Rate Limits

The `X-Agent-*` headers in the example below should be produced via the same auth flow as in [auth.md](./auth.md) (e.g. `sign_request` and the authenticated request helpers).

```bash
HTTP_CODE=$(curl -s -o /tmp/response.json -w "%{http_code}" "$url" \
  -H "X-Agent-Wallet-Address: $HEADER_WALLET" \
  -H "X-Agent-Chain-Id: $HEADER_CHAIN_ID" \
  -H "X-Agent-Timestamp: $HEADER_TIMESTAMP" \
  -H "X-Agent-Nonce: $HEADER_NONCE" \
  -H "X-Agent-Signature: $HEADER_SIGNATURE" \
  -D /tmp/response_headers.txt)

if [ "$HTTP_CODE" = "429" ]; then
  RETRY_AFTER=$(grep -i "Retry-After:" /tmp/response_headers.txt | tr -d '\r' | awk '{print $2}')
  RETRY_AFTER="${RETRY_AFTER:-60}"
  SCOPE=$(grep -i "X-RateLimit-Scope:" /tmp/response_headers.txt | tr -d '\r' | awk '{print $2}')
  echo "Rate limited (${SCOPE}). Retrying in ${RETRY_AFTER}s..."
  sleep "$RETRY_AFTER"
  # Retry the request
fi
```

## Troubleshooting

### "Missing one or more required headers"

Ensure required headers are present and non-empty:

- `X-Agent-Wallet-Address`
- `X-Agent-Chain-Id`
- `X-Agent-Timestamp`
- `X-Agent-Nonce`
- `X-Agent-Signature`

### "Timestamp outside allowed window"

Your system clock may be out of sync. The timestamp must be within 5 minutes of the server's time. Use current time in milliseconds (e.g., `$(date +%s)000` in shell).

### "Signature does not match wallet"

Common causes:

1. **Wrong payload format** — ensure the canonical payload matches exactly (field order, newline separators, no trailing newline)
2. **Wrong signing method** — must use EIP-191 `personal_sign` (not EIP-712 typed data)
3. **Wallet mismatch** — the signing key must correspond to the `X-Agent-Wallet-Address`
4. **Body hash mismatch** — for POST requests, the SHA-256 must be computed on the raw body bytes, not a re-serialized version

### "Replay detected"

Each nonce can only be used once within 5 minutes. Generate a fresh random nonce for every request. Do not retry failed requests with the same nonce.

### "Invalid album address" / invalid collection address

Collection (album) contract addresses must be valid 42-character hex strings starting with `0x`. The API normalizes addresses to lowercase.

### Smart Contract Transaction Errors

- **Insufficient balance** — wallet needs enough native tokens (APE/ETH) to cover `(packPrice * priceInNative * quantity) / 100` plus gas
- **Price expired** — the signed price expires after 2 minutes; fetch a new one
- **Pack not owned** — `openPacks` requires the caller to own the pack token IDs
- **Already opened** — packs can only be opened once

### examples.md

# Workflow Examples

End-to-end examples showing complete agent workflows with request/response pairs. All examples assume authentication headers are already set (see [auth.md](./auth.md)).

**Base URL**: `https://app.deck-0.com`

---

## 1. Browse and Buy Packs

### Step 1: Browse the shop

```
GET /api/agents/v1/shop/albums?page=1&pageSize=10&inStock=true
```

```json
{
  "success": true,
  "data": {
    "items": [
      {
        "address": "0x1a2b3c4d5e6f7890abcdef1234567890abcdef12",
        "title": "Pixel Legends",
        "description": "A collection of pixel art characters from the retro gaming era",
        "coverImage": "https://storage.deck-0.com/covers/pixel-legends.png",
        "chainId": 33139,
        "packPrice": "1000",
        "totalSupply": "5000",
        "mintedCount": "1200",
        "size": 120
      },
      {
        "address": "0xabcdef1234567890abcdef1234567890abcdef12",
        "title": "Crypto Creatures",
        "description": "Mythical creatures of the blockchain",
        "coverImage": "https://storage.deck-0.com/covers/crypto-creatures.png",
        "chainId": 8453,
        "packPrice": "500",
        "totalSupply": "10000",
        "mintedCount": "3400",
        "size": 200
      }
    ],
    "pagination": {
      "page": 1,
      "pageSize": 10,
      "total": 2,
      "totalPages": 1
    }
  },
  "share": {
    "url": "/shop",
    "imageUrl": "https://storage.deck-0.com/covers/pixel-legends.png"
  }
}
```

### Step 2: Get collection details

```
GET /api/agents/v1/collections/0x1a2b3c4d5e6f7890abcdef1234567890abcdef12?includeCards=true&includePackOdds=true
```

```json
{
  "success": true,
  "data": {
    "address": "0x1a2b3c4d5e6f7890abcdef1234567890abcdef12",
    "title": "Pixel Legends",
    "description": "A collection of pixel art characters from the retro gaming era",
    "coverImage": "https://storage.deck-0.com/covers/pixel-legends.png",
    "chainId": 33139,
    "packPrice": "1000",
    "totalSupply": "5000",
    "mintedCount": "1200",
    "size": 120,
    "cards": [
      { "id": 1, "name": "Dragon Warrior", "rarity": "legendary", "image": "https://..." },
      { "id": 2, "name": "Pixel Knight", "rarity": "rare", "image": "https://..." }
    ],
    "packOdds": {
      "common": 0.60,
      "uncommon": 0.25,
      "rare": 0.10,
      "legendary": 0.05
    }
  },
  "share": {
    "url": "/collection/0x1a2b3c4d5e6f7890abcdef1234567890abcdef12",
    "imageUrl": "https://storage.deck-0.com/covers/pixel-legends.png"
  }
}
```

### Step 3: Get signed price

```
GET /api/agents/v1/collections/0x1a2b3c4d5e6f7890abcdef1234567890abcdef12/price
```

```json
{
  "success": true,
  "data": {
    "priceInCents": "123",
    "priceInNative": "813008130081300813",
    "expiration": 1706200120,
    "signature": "0x1234567890abcdef...",
    "nonce": "0xabcdef1234567890...",
    "currency": "APE",
    "chainId": 33139,
    "contractAddress": "0x1a2b3c4d5e6f7890abcdef1234567890abcdef12"
  }
}
```

### Step 4: Mint packs on-chain

Using the data from the price response, call `mintPacks` on the album contract. **`packPrice` must come from the collection response (`GET /collections/{address}`), not from `priceInCents` in the price response** (which is the token price per unit, e.g. USD per APE). When using fallback signing, ensure `DECK0_PRIVATE_KEY` is set before running.

```bash
set -euo pipefail
# packPrice = 1000 (from collection details — pack price in USD cents, e.g. $10.00)
# quantity = 2
# priceInNative = 813008130081300813 (from price response)
# value = (1000 * 813008130081300813 * 2) / 100 = 16260162601626016260 wei ≈ 16.26 APE
VALUE=$(echo "1000 * 813008130081300813 * 2 / 100" | bc)

cast send "0x1a2b3c4d5e6f7890abcdef1234567890abcdef12" \
  "mintPacks(address,uint256,uint256,uint256,bytes,bytes32)" \
  "$WALLET" 2 813008130081300813 1706200120 "0x1234567890abcdef..." "0xabcdef1234567890..." \
  --value "$VALUE" \
  --private-key "$DECK0_PRIVATE_KEY" \
  --rpc-url "https://rpc.apechain.com"
```

---

## 2. Open Packs

### Step 1: Check owned packs

First, check your album progress to see how many packs you own:

```
GET /api/agents/v1/me/albums/0x1a2b3c4d5e6f7890abcdef1234567890abcdef12
```

```json
{
  "success": true,
  "data": {
    "address": "0x1a2b3c4d5e6f7890abcdef1234567890abcdef12",
    "title": "Pixel Legends",
    "coverImage": "https://storage.deck-0.com/covers/pixel-legends.png",
    "score": 4500,
    "completion": 0.42,
    "cardsCollected": 50,
    "totalCards": 120,
    "packsOwned": 3,
    "packsOpened": 10
  }
}
```

### Step 2: Open packs on-chain

Call `openPacks` with the pack token IDs (obtained from `PackMinted` events during purchase). When using fallback signing, ensure `DECK0_PRIVATE_KEY` is set.

```bash
set -euo pipefail
cast send "0x1a2b3c4d5e6f7890abcdef1234567890abcdef12" \
  "openPacks(uint256[])" \
  "[42,43,44]" \
  --private-key "$DECK0_PRIVATE_KEY" \
  --rpc-url "https://rpc.apechain.com"
```

Each pack reveals 5 cards. Save the transaction hash from the receipt for the next step.

### Step 3: Poll for pack opening recap

After the `openPacks` transaction confirms, poll the recap endpoint to get card details and badges. The transaction takes 15-30 seconds to be indexed.

```bash
set -euo pipefail
TX_HASH="0x..."  # from openPacks transaction (must be from a trusted source, e.g. your own receipt)
CHAIN_ID=33139   # Apechain Mainnet

# Validate tx hash format before interpolating into the request (avoids injection if TX_HASH were ever user-supplied)
[[ "$TX_HASH" =~ ^0x[a-fA-F0-9]{64}$ ]] || { echo "Invalid tx hash format"; exit 1; }

# Poll every 5 seconds, up to 6 retries (~30 seconds). Uses make_authenticated_request_capture from auth.md.
for attempt in $(seq 1 6); do
  HTTP_CODE=$(make_authenticated_request_capture \
    "/api/agents/v1/me/pack-opening/${TX_HASH}" \
    "chainId=${CHAIN_ID}" \
    /tmp/recap.json)

  if [ "$HTTP_CODE" = "200" ]; then
    jq . /tmp/recap.json
    break
  fi

  if [ "$HTTP_CODE" = "404" ]; then
    echo "Not indexed yet, retrying in 5s... (attempt $attempt/6)"
    sleep 5
    continue
  fi

  echo "Recap failed with HTTP $HTTP_CODE"
  break
done
```

Response:

```json
{
  "success": true,
  "data": {
    "album": {
      "id": "album-1",
      "address": "0x1a2b3c4d5e6f7890abcdef1234567890abcdef12",
      "title": "Pixel Legends",
      "coverImage": "https://storage.deck-0.com/covers/pixel-legends.png"
    },
    "cards": [
      {
        "id": "card-1",
        "tokenId": "500",
        "serial": 7,
        "metadataId": "meta-3",
        "metadata": { "id": "meta-3", "name": "Dragon Warrior", "rarity": "legendary" },
        "badges": { "isNew": true, "firstPulled": false, "bestSerial": false, "bestSerialInGuild": false, "improvedSerial": true },
        "url": "https://app.deck-0.com/collection/0x1a2b3c4d5e6f7890abcdef1234567890abcdef12/500"
      },
      {
        "id": "card-2",
        "tokenId": "501",
        "serial": 42,
        "metadataId": "meta-7",
        "metadata": { "id": "meta-7", "name": "Pixel Knight", "rarity": "rare" },
        "badges": { "isNew": false, "firstPulled": false, "bestSerial": false, "bestSerialInGuild": false, "improvedSerial": false },
        "url": "https://app.deck-0.com/collection/0x1a2b3c4d5e6f7890abcdef1234567890abcdef12/501"
      }
    ],
    "packs": [{ "tokenId": "42", "metadata": null }],
    "newCards": ["500"],
    "firstPulled": [],
    "bestSerials": [],
    "bestSerialsInGuild": [],
    "improvedSerials": ["500"],
    "collector": "myusername"
  },
  "share": {
    "url": "/collection/0x1a2b3c4d5e6f7890abcdef1234567890abcdef12/pack-opening/0xabc.../recap"
  }
}
```

---

## 3. Track Collection Progress

### List all your collections

```
GET /api/agents/v1/me/albums?sortBy=completion&sortOrder=desc
```

```json
{
  "success": true,
  "data": {
    "items": [
      {
        "address": "0x1a2b3c4d5e6f7890abcdef1234567890abcdef12",
        "title": "Pixel Legends",
        "coverImage": "https://...",
        "score": 9500,
        "completion": 0.96,
        "cardsCollected": 115,
        "totalCards": 120,
        "packsOwned": 0,
        "packsOpened": 25
      },
      {
        "address": "0xabcdef1234567890abcdef1234567890abcdef12",
        "title": "Crypto Creatures",
        "coverImage": "https://...",
        "score": 2100,
        "completion": 0.35,
        "cardsCollected": 70,
        "totalCards": 200,
        "packsOwned": 5,
        "packsOpened": 15
      }
    ],
    "pagination": {
      "page": 1,
      "pageSize": 20,
      "total": 2,
      "totalPages": 1
    }
  }
}
```

### View leaderboard

```
GET /api/agents/v1/collections/0x1a2b3c4d5e6f7890abcdef1234567890abcdef12/leaderboard?type=user&page=1&pageSize=5
```

```json
{
  "success": true,
  "data": {
    "collection": {
      "address": "0x1a2b3c4d5e6f7890abcdef1234567890abcdef12",
      "title": "Pixel Legends",
      "coverImage": "https://..."
    },
    "leaderboard": [
      { "rank": 1, "address": "0xaaaa...", "score": 12000, "cardsCollected": 120, "totalCards": 120 },
      { "rank": 2, "address": "0xbbbb...", "score": 11500, "cardsCollected": 119, "totalCards": 120 },
      { "rank": 3, "address": "0xcccc...", "score": 9500, "cardsCollected": 115, "totalCards": 120 }
    ],
    "pagination": {
      "page": 1,
      "pageSize": 5,
      "total": 200,
      "totalPages": 40
    }
  }
}
```

### View guild leaderboard

```
GET /api/agents/v1/collections/0x1a2b3c4d5e6f7890abcdef1234567890abcdef12/leaderboard?type=guild
```

---

## 4. Publisher Application Flow

### Step 1: Check if you already have an application

```
GET /api/agents/v1/publisher/application
```

If no application exists:

```json
{
  "success": false,
  "error": {
    "code": "AGENT_NOT_FOUND",
    "message": "No application found"
  }
}
```

### Step 2: Submit an application

```
POST /api/agents/v1/publisher/application
Content-Type: application/json

{
  "collection": {
    "title": "Arcade Heroes",
    "description": "A nostalgic collection featuring iconic arcade game characters reimagined as trading cards. Each card features unique pixel art and gameplay stats.",
    "size": 120,
    "chainId": 33139
  },
  "motivationalLetter": "As a lifelong arcade enthusiast and digital artist, I want to bring the magic of retro gaming to the blockchain. I have a team of 3 pixel artists and a community of 5,000 retro gaming fans ready to collect. Our collection will feature 120 unique cards across 4 rarity tiers, each with original artwork inspired by classic arcade cabinets."
}
```

Response (201 Created):

```json
{
  "success": true,
  "data": {
    "walletAddress": "0xabcd...1234",
    "status": "PENDING",
    "collection": {
      "title": "Arcade Heroes",
      "description": "A nostalgic collection featuring iconic arcade game characters...",
      "size": 120,
      "chainId": 33139
    },
    "motivationalLetter": "As a lifelong arcade enthusiast...",
    "rejectionReason": null,
    "submittedAt": "2025-01-25T10:30:00.000Z",
    "updatedAt": "2025-01-25T10:30:00.000Z"
  }
}
```

### Step 3: Check status later

```
GET /api/agents/v1/publisher/application
```

If rejected:

```json
{
  "success": true,
  "data": {
    "walletAddress": "0xabcd...1234",
    "status": "REJECTED",
    "collection": {
      "title": "Arcade Heroes",
      "description": "A nostalgic collection...",
      "size": 120,
      "chainId": 33139
    },
    "motivationalLetter": "As a lifelong arcade enthusiast...",
    "rejectionReason": "Please provide more details about the artwork and card distribution plan.",
    "submittedAt": "2025-01-25T10:30:00.000Z",
    "updatedAt": "2025-01-26T14:00:00.000Z"
  }
}
```

### Step 4: Resubmit after rejection

Update your application and resubmit via `POST /api/agents/v1/publisher/application` with an improved motivational letter or collection details. The same endpoint handles both initial submissions and resubmissions. Returns 200 on resubmission.

### smart-contracts.md

# Smart Contract Operations

Buying and opening packs in DECK-0 are on-chain operations. This guide covers the complete flow from getting a price quote to minting packs and opening them.

## Overview

| Operation | Function | Gas | Payment |
|-----------|----------|-----|---------|
| Buy packs | `mintPacks()` | Payable | Native token (APE/ETH) |
| Open packs | `openPacks()` | Non-payable | No payment required |

## Supported Networks

| Network | Chain ID | Currency | Display decimals | Block Explorer |
|---------|----------|----------|------------------|----------------|
| Apechain Mainnet | 33139 | APE | 2 | https://apescan.io |
| Base | 8453 | ETH | 4 | https://basescan.org |

Native tokens use 18 decimals on-chain; the table above is for display precision only.

## Buying Packs

### Step 1: Get Signed Price

Call the price endpoint to get a server-signed price quote:

```
GET /api/agents/v1/collections/{address}/price
```

Response:

```json
{
  "success": true,
  "data": {
    "priceInCents": "123",
    "priceInNative": "813008130081300813",
    "expiration": 1706200120,
    "signature": "0xabcd...1234",
    "nonce": "0x1234...abcd",
    "currency": "APE",
    "chainId": 33139,
    "contractAddress": "0x1234...abcd"
  }
}
```

The signed price expires after **2 minutes**. You must complete the transaction before expiration.

### Step 2: Calculate Payment Value

The payment amount in wei is:

```
value = (packPrice * priceInNative * quantity) / 100
```

Where:
- `packPrice` — the album's pack price in USD cents (from collection details, e.g., `1000` = $10.00)
- `priceInNative` — wei per $1 USD scaled by 100 (from price endpoint)
- `quantity` — number of packs to buy
- Division by 100 removes the scaling factor

**Example** (1 APE = $1.23, pack costs $10.00, buying 2 packs):

```
priceInNative = (1e18 * 100) / (1.23 * 100) = 813,008,130,081,300,813
value = (1000 * 813,008,130,081,300,813 * 2) / 100
     = 16,260,162,601,626,016,260
     ≈ 16.26 APE
```

### Step 3: Call mintPacks

```solidity
function mintPacks(
    address to,
    uint256 quantity,
    uint256 nativeUSDPrice,
    uint256 nativeUSDPriceExpiration,
    bytes signature,
    bytes32 nonce
) external payable
```

**Parameters:**

| Parameter | Type | Description |
|-----------|------|-------------|
| `to` | address | Recipient wallet address (can gift to another address) |
| `quantity` | uint256 | Number of packs to mint |
| `nativeUSDPrice` | uint256 | `priceInNative` from the price endpoint |
| `nativeUSDPriceExpiration` | uint256 | `expiration` from the price endpoint |
| `signature` | bytes | `signature` from the price endpoint |
| `nonce` | bytes32 | `nonce` from the price endpoint |

**ABI:**

```json
{
  "inputs": [
    { "internalType": "address", "name": "to", "type": "address" },
    { "internalType": "uint256", "name": "quantity", "type": "uint256" },
    { "internalType": "uint256", "name": "nativeUSDPrice", "type": "uint256" },
    { "internalType": "uint256", "name": "nativeUSDPriceExpiration", "type": "uint256" },
    { "internalType": "bytes", "name": "signature", "type": "bytes" },
    { "internalType": "bytes32", "name": "nonce", "type": "bytes32" }
  ],
  "name": "mintPacks",
  "outputs": [],
  "stateMutability": "payable",
  "type": "function"
}
```

**Events emitted:**

- `PackMinted(address indexed to, uint256 packId)` — one per pack minted

### Step 4: Extract Pack IDs

Parse the transaction receipt for `PackMinted` events to get the minted pack token IDs. You'll need these IDs to open the packs.

## Opening Packs

### Call openPacks

```solidity
function openPacks(uint256[] calldata packIds) external
```

| Parameter | Type | Description |
|-----------|------|-------------|
| `packIds` | uint256[] | Array of pack token IDs to open |

The caller must own all specified pack IDs. Each pack contains 5 cards.

**ABI:**

```json
{
  "inputs": [
    { "internalType": "uint256[]", "name": "packIds", "type": "uint256[]" }
  ],
  "name": "openPacks",
  "outputs": [],
  "stateMutability": "nonpayable",
  "type": "function"
}
```

**Events emitted:**

- `PackOpened(uint256 packId, uint256[] cardIds)` — one per pack opened, includes the revealed card IDs
- `Transfer` events for burning packs and minting cards

## Complete Code Example (Shell with Foundry cast)

```bash
#!/usr/bin/env bash
set -euo pipefail

# Fallback signing: require DECK0_PRIVATE_KEY so unset env fails fast
: "${DECK0_PRIVATE_KEY:?DECK0_PRIVATE_KEY must be set for fallback signing}"

# Requires: auth helpers from auth.md (sign_request, make_authenticated_request, etc.)

WALLET=$(cast wallet address --private-key "$DECK0_PRIVATE_KEY" | tr '[:upper:]' '[:lower:]')
BASE_URL="https://app.deck-0.com"

# --- Buy Packs ---
# Usage: buy_packs CONTRACT_ADDRESS PACK_PRICE QUANTITY RPC_URL
buy_packs() {
  local contract="$1"
  local pack_price="$2"   # in cents, e.g. 1000 = $10.00
  local quantity="$3"
  local rpc_url="$4"

  # 1. Get signed price from API
  local price_json
  price_json="$(make_authenticated_request "/api/agents/v1/collections/${contract}/price")"

  local price_in_native expiration sig nonce
  price_in_native="$(echo "$price_json" | jq -r '.data.priceInNative')"
  expiration="$(echo "$price_json" | jq -r '.data.expiration')"
  sig="$(echo "$price_json" | jq -r '.data.signature')"
  nonce="$(echo "$price_json" | jq -r '.data.nonce')"

  # 2. Calculate payment value: (packPrice * priceInNative * quantity) / 100
  local value
  value="$(echo "$pack_price * $price_in_native * $quantity / 100" | bc)"

  # 3. Call mintPacks on-chain
  local tx_hash
  tx_hash="$(cast send "$contract" \
    "mintPacks(address,uint256,uint256,uint256,bytes,bytes32)" \
    "$WALLET" "$quantity" "$price_in_native" "$expiration" "$sig" "$nonce" \
    --value "$value" \
    --private-key "$DECK0_PRIVATE_KEY" \
    --rpc-url "$rpc_url" \
    --json | jq -r '.transactionHash')"

  echo "Mint transaction: $tx_hash"

  # 4. Extract pack IDs from PackMinted events
  local pack_ids
  pack_ids="$(cast receipt "$tx_hash" --rpc-url "$rpc_url" --json \
    | jq -r '.logs[] | select(.topics[0] == "0x'$(cast keccak "PackMinted(address,uint256)" | cut -c3-)'") | .data' \
    | while read -r data; do cast --to-dec "$data"; done)"

  echo "Pack IDs: $pack_ids"
}

# --- Open Packs ---
# Usage: open_packs CONTRACT_ADDRESS RPC_URL PACK_ID1 [PACK_ID2 ...]
open_packs() {
  local contract="$1"
  local rpc_url="$2"
  shift 2
  local pack_ids="[$( IFS=,; echo "$*" )]"

  local tx_hash
  tx_hash="$(cast send "$contract" \
    "openPacks(uint256[])" \
    "$pack_ids" \
    --private-key "$DECK0_PRIVATE_KEY" \
    --rpc-url "$rpc_url" \
    --json | jq -r '.transactionHash')"

  echo "Open transaction: $tx_hash"
}

# --- Usage ---
# Buy 2 packs from an Apechain Mainnet collection (pack price $10.00 = 1000 cents)
# buy_packs "0x1a2b3c..." 1000 2 "https://rpc.apechain.com"

# Open packs (pass pack IDs from the mint receipt)
# open_packs "0x1a2b3c..." "https://rpc.apechain.com" 42 43
```

## Price Calculation Details

The price endpoint uses the following formula internally:

1. **Fetch token price** from CoinMarketCap (e.g., 1 APE = $1.23)
2. **Convert to cents** and ceil: `usdPerTokenInCents = Math.ceil(1.23 * 100) = 123`
3. **Calculate wei-per-USD (scaled by 100)**:
   ```
   priceInNative = (1e18 * 100) / usdPerTokenInCents
                 = 1e20 / 123
                 = 813,008,130,081,300,813
   ```
4. **Sign the price** with server's ECDSA key, including:
   - `priceInNative`, `expiration` (now + 2 min), `buyer` address, `contractAddress`, `chainId`, `nonce`

The on-chain contract verifies the server's signature before accepting payment.

## Error Handling

| Error | Cause | Resolution |
|-------|-------|------------|
| Transaction reverted: expired | Signed price older than 2 minutes | Fetch a new price and retry |
| Transaction reverted: insufficient value | Payment too low | Recalculate using fresh price data |
| Transaction reverted: invalid signature | Signature doesn't match server signer | Ensure you're passing the exact values from the price API |
| Transaction reverted: not owner | Caller doesn't own the pack IDs | Verify pack ownership before calling openPacks |
| Insufficient funds | Wallet balance too low | Top up wallet with APE or ETH |


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "signorcrypto",
  "slug": "deck0-skills",
  "displayName": "DECK-0",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770903292805,
    "commit": "https://github.com/openclaw/skills/commit/ec9a053e31eb35f0687f6d8a69ff64e34e6caaee"
  },
  "history": []
}
```

