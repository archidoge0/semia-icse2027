---
name: openkrill
description: Enable AI agents to make micropayments via x402 protocol. Use when purchasing browser sessions on Browserbase, scraping with Firecrawl, or any x402-compatible API. Handles wallet creation, funding, and automatic payment flows.
license: MIT
compatibility: Requires network access and thirdweb API key (THIRDWEB_SECRET_KEY environment variable)
metadata:
  author: emilankerwiik
  version: "1.2"
  openclaw:
    requires:
      env:
        - THIRDWEB_SECRET_KEY
    primaryEnv: THIRDWEB_SECRET_KEY
---

# OpenKrill - x402 Payments Skill

This skill enables AI agents to autonomously make micropayments using the x402 protocol. It handles wallet management, balance checking, and automatic payment flows when APIs return HTTP 402 Payment Required responses.

## When to Use This Skill

- **When asked "what services can I purchase?" or "what x402 APIs are available?"** - Query the Bazaar first!
- When purchasing browser automation sessions on Browserbase
- When performing web scraping tasks with Firecrawl
- When the agent needs to create an email address for signups or verification
- When interacting with any x402-compatible API
- When the user mentions micropayments, crypto payments, or paying for API access
- When you encounter a 402 Payment Required response
- **When discovering new x402-compatible services** via the Bazaar

> **TIP:** When a user or agent asks what services are available for purchase, always start by querying the Bazaar discovery endpoint. It provides a live, up-to-date catalog of 12,000+ x402-compatible services.

### Quick: Discover Available Services

```bash
# Query the Bazaar to see what's available (no auth required)
curl -s "https://api.cdp.coinbase.com/platform/v2/x402/discovery/resources?type=http&limit=50"
```

## Prerequisites

Before using this skill, ensure:

1. **THIRDWEB_SECRET_KEY** environment variable is set with a valid thirdweb project secret key
2. The wallet has sufficient USDC balance on Base chain (or the target chain)
3. Network access to thirdweb API endpoints

## IMPORTANT: x402 Endpoint URLs & Service Types

### Two Types of x402 Support

| Type | Description | Example |
|------|-------------|---------|
| **True x402** | Fully keyless - no API keys needed, just pay and use | Browserbase |
| **Hybrid x402** | Requires API key/token + payment header | Firecrawl |

### x402 Endpoint Patterns

| Service | Standard API | x402 Endpoint | Type | Status |
|---------|-------------|---------------|------|--------|
| Browserbase | `api.browserbase.com` | `x402.browserbase.com` | True x402 | ✅ Works |
| Firecrawl | `api.firecrawl.dev/v1/search` | `api.firecrawl.dev/v1/x402/search` | Non-standard | ❌ Broken |

**Discovery tips:**
- Check for `x402.` subdomain (e.g., `x402.browserbase.com`)
- Check for `/x402/` in the path (e.g., `/v1/x402/search`)
- Hit the x402 root URL for endpoint listing (e.g., `curl https://x402.browserbase.com/`)

## Core Workflow

### Step 1: Check or Create Wallet

Use the thirdweb API directly (recommended):

```bash
curl -s -X POST https://api.thirdweb.com/v1/wallets/server \
  -H "Content-Type: application/json" \
  -H "x-secret-key: $THIRDWEB_SECRET_KEY" \
  -d '{"identifier": "x402-agent-wallet"}'
```

The response will include the wallet address. Store this for subsequent operations.

### Step 2: Make Payments with fetchWithPayment

Call the thirdweb x402 fetch API directly:

```bash
# Browserbase - Create browser session
curl -s -X POST "https://api.thirdweb.com/v1/payments/x402/fetch?url=https://x402.browserbase.com/browser/session/create&method=POST" \
  -H "Content-Type: application/json" \
  -H "x-secret-key: $THIRDWEB_SECRET_KEY" \
  -d '{"browserSettings": {"viewport": {"width": 1920, "height": 1080}}}'
```

### Step 3: Handle the Response

**Success:** The API returns the session data directly.

**Insufficient Funds:** If the wallet needs funding, the API returns:

```json
{
  "result": {
    "message": "This endpoint requires 0.002 USDC on chain id 8453...",
    "link": "https://thirdweb.com/pay?chain=8453&receiver=0x...&token=0x..."
  }
}
```

**When you receive a payment link, open it in the user's browser:**

- If browser automation is available (MCP, browser tool, etc.), use it to navigate to the link in a new tab
- Otherwise, display the link prominently and instruct the user to open it manually

This opens thirdweb's payment page where users can fund the wallet.

## API Reference

### fetchWithPayment Endpoint

**URL:** `https://api.thirdweb.com/v1/payments/x402/fetch`

**Method:** POST

**Query Parameters:**
| Parameter | Required | Description |
|-----------|----------|-------------|
| `url` | Yes | Target API URL to call |
| `method` | Yes | HTTP method (GET, POST, etc.) |
| `from` | No | Wallet address for payment (uses default project wallet if omitted) |
| `maxValue` | No | Maximum payment amount in wei |
| `asset` | No | Payment token address (defaults to USDC) |
| `chainId` | No | Chain ID for payment (e.g., "eip155:8453" for Base) |

**Headers:**
- `x-secret-key`: Your thirdweb project secret key (required)
- `Content-Type`: application/json

## Supported x402 Services

### Browserbase

**x402 Endpoint:** `https://x402.browserbase.com`  
**Pricing:** $0.12/hour (paid in USDC on Base)

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/browser/session/create` | POST | Create a browser session |
| `/browser/session/:id/status` | GET | Check session status |
| `/browser/session/:id/extend` | POST | Add more time |
| `/browser/session/:id` | DELETE | Terminate session |

```bash
curl -s -X POST "https://api.thirdweb.com/v1/payments/x402/fetch?url=https://x402.browserbase.com/browser/session/create&method=POST" \
  -H "Content-Type: application/json" \
  -H "x-secret-key: $THIRDWEB_SECRET_KEY" \
  -d '{"browserSettings": {"viewport": {"width": 1920, "height": 1080}}}'
```

### Firecrawl (Non-Standard x402 - NOT RECOMMENDED)

**x402 Endpoint:** `https://api.firecrawl.dev/v1/x402/search`  
**Pricing:** $0.01/request  
**Status:** ⚠️ Incomplete implementation - cannot be used with thirdweb

> **WARNING:** Firecrawl's x402 implementation is non-standard and currently unusable for automated agents:
> 
> 1. Returns `401 Unauthorized` instead of `402 Payment Required`
> 2. Doesn't include payment details (payTo address, asset, amount) in response
> 3. Documentation says to use `X-Payment: {{paymentHeader}}` but doesn't explain how to generate it
> 
> **Comparison with proper x402 (Browserbase):**
> - Browserbase: Returns 402 with `x402Version`, `accepts`, `payTo`, `asset` → thirdweb can auto-pay
> - Firecrawl: Returns 401 with just `{"error":"Unauthorized"}` → no payment info provided

| Endpoint | Method | Status |
|----------|--------|--------|
| `/v1/x402/search` | POST | ❌ Non-functional for agents |

**Recommended alternatives:**
1. **Firecrawl MCP** - If available in your environment (uses standard API key)
2. **Browserbase + scraping script** - True x402, fully keyless
3. **Standard Firecrawl API** - With subscription/API key

Reference: [Firecrawl x402 docs](https://docs.firecrawl.dev/x402/search)

### Mail.tm (Disposable Email)

**Base URL:** `https://api.mail.tm`  
**Pricing:** Free (no x402 payment required)

Mail.tm allows agents to create email addresses for signups and receive verification emails.

| Endpoint | Method | Auth | Description |
|----------|--------|------|-------------|
| `/domains` | GET | No | Get available email domains |
| `/accounts` | POST | No | Create an email account |
| `/token` | POST | No | Get authentication token |
| `/messages` | GET | Yes | List all messages |
| `/messages/:id` | GET | Yes | Get full message content |
| `/me` | GET | Yes | Get account info |

#### Create Email Account

```bash
# 1. Get available domain
DOMAIN=$(curl -s https://api.mail.tm/domains | jq -r '.["hydra:member"][0].domain')

# 2. Create account with unique address
curl -s -X POST https://api.mail.tm/accounts \
  -H "Content-Type: application/json" \
  -d '{"address": "agent-'$(date +%s)'@'"$DOMAIN"'", "password": "SecurePass123!"}'
```

#### Get Token and Check Messages

```bash
# Get auth token
TOKEN=$(curl -s -X POST https://api.mail.tm/token \
  -H "Content-Type: application/json" \
  -d '{"address": "YOUR_EMAIL", "password": "YOUR_PASSWORD"}' | jq -r '.token')

# List messages
curl -s https://api.mail.tm/messages -H "Authorization: Bearer $TOKEN"

# Read specific message
curl -s https://api.mail.tm/messages/MESSAGE_ID -H "Authorization: Bearer $TOKEN"
```

**Important:** Store email credentials (address, password, token) for later use. Consider saving to `.agent-emails.json` (gitignored).

## Error Handling

| Error | Cause | Solution |
|-------|-------|----------|
| 401 Unauthorized | Invalid or missing THIRDWEB_SECRET_KEY | Check environment variable |
| 402 Payment Required | Insufficient balance | Auto-open payment link (see above) |
| 400 Bad Request | Invalid URL or method | Verify request parameters |
| 404 Not Found | Wrong endpoint | Check x402-specific endpoint (e.g., `x402.browserbase.com`) |
| 500 Server Error | thirdweb or target API issue | Retry or check service status |

## Common Mistakes

1. **Using wrong subdomain**: `api.browserbase.com` vs `x402.browserbase.com`
2. **Using wrong path**: `/v1/sessions` vs `/browser/session/create`
3. **Not checking for payment links**: Always parse response for `link` field

## Discovering x402 Endpoints

There are two ways to discover x402-compatible services:

### Method 1: x402 Bazaar (Recommended)

The x402 Bazaar is a machine-readable catalog that helps AI agents discover x402-compatible API endpoints programmatically.

#### Query the Bazaar Discovery Endpoint

```bash
# Using the default facilitator (x402.org)
curl -s "https://x402.org/facilitator/discovery/resources?type=http&limit=20"

# Using CDP facilitator (Coinbase)
curl -s "https://api.cdp.coinbase.com/platform/v2/x402/discovery/resources?type=http&limit=20"
```

#### Using the Discovery Script

```bash
# Discover available services
npx ts-node scripts/discover-services.ts

# With pagination
npx ts-node scripts/discover-services.ts --limit 50 --offset 0

# Use CDP facilitator
npx ts-node scripts/discover-services.ts --facilitator "https://api.cdp.coinbase.com/platform/v2/x402"

# Output as JSON for programmatic use
npx ts-node scripts/discover-services.ts --json
```

#### Response Format

```json
{
  "x402Version": 2,
  "items": [
    {
      "resource": "https://x402.browserbase.com/browser/session/create",
      "type": "http",
      "x402Version": 1,
      "accepts": [
        {
          "scheme": "exact",
          "network": "eip155:8453",
          "amount": "2000",
          "asset": "0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913",
          "payTo": "0x..."
        }
      ],
      "lastUpdated": "2024-01-15T12:30:00.000Z",
      "metadata": {
        "description": "Create a browser session",
        "input": { ... },
        "output": { ... }
      }
    }
  ],
  "pagination": {
    "limit": 20,
    "offset": 0,
    "total": 42
  }
}
```

#### Query Parameters

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `type` | string | - | Filter by protocol type (e.g., `"http"`) |
| `limit` | number | 20 | Number of resources to return (max: 100) |
| `offset` | number | 0 | Offset for pagination |

### Method 2: Manual Discovery

When encountering a new service that might support x402:

#### 1. Check for x402 Subdomain

```bash
# Try the x402 subdomain - often has an info page
curl -s https://x402.SERVICE.com/

# Example: Browserbase lists all endpoints at root
curl -s https://x402.browserbase.com/
```

#### 2. Check for /x402/ Path Prefix

```bash
# Some services use path prefix instead of subdomain
curl -s -I https://api.SERVICE.com/v1/x402/endpoint
```

#### 3. Test for 402 Response

```bash
# A true x402 endpoint returns 402 Payment Required (not 401)
curl -s -i -X POST https://x402.SERVICE.com/endpoint \
  -H "Content-Type: application/json" \
  -d '{}' 2>&1 | head -5
```

**Expected for true x402:**
```
HTTP/2 402
x-payment-required: ...
```

**If you see 401 Unauthorized:** The service uses hybrid x402 (needs API key + payment).

#### 4. Check Service Documentation

Look for x402/payments documentation:
- `docs.SERVICE.com/x402/`
- `docs.SERVICE.com/payments/`
- Search for "x402" or "402" in their docs

## Additional Resources

- See [references/API-REFERENCE.md](references/API-REFERENCE.md) for complete API documentation
- See [references/SERVICES.md](references/SERVICES.md) for x402-compatible service examples

## Links

- [x402 Protocol](https://x402.org)
- [x402 Bazaar Discovery](https://docs.cdp.coinbase.com/x402/bazaar)
- [thirdweb x402 Documentation](https://portal.thirdweb.com/x402)
- [Browserbase x402 Docs](https://docs.browserbase.com/integrations/x402/introduction)

## [Additional Markdown]

### references/API-REFERENCE.md

# x402 API Reference

Complete API documentation for the x402 payments skill.

## thirdweb x402 API

### fetchWithPayment

Wrap any API call with automatic x402 payment handling.

**Endpoint:** `POST https://api.thirdweb.com/v1/payments/x402/fetch`

#### Request

**Headers:**
| Header | Required | Description |
|--------|----------|-------------|
| `x-secret-key` | Yes | thirdweb project secret key |
| `Content-Type` | Yes | `application/json` |

**Query Parameters:**
| Parameter | Required | Type | Description |
|-----------|----------|------|-------------|
| `url` | Yes | string | Target API URL to call |
| `method` | Yes | string | HTTP method (GET, POST, PUT, DELETE) |
| `from` | No | string | Wallet address for payment (uses project default if omitted) |
| `maxValue` | No | string | Maximum payment amount in wei |
| `asset` | No | string | Payment token address (defaults to USDC) |
| `chainId` | No | string | Chain ID (e.g., "eip155:8453" for Base) |

**Body:** JSON payload to pass through to the target API

#### Response

**Success (200):**
```json
{
  "message": "Returns the final result from the API call"
}
```

**Errors:**
| Status | Description |
|--------|-------------|
| 400 | Bad request - invalid URL or parameters |
| 401 | Unauthorized - invalid or missing secret key |
| 402 | Payment required - insufficient balance |
| 500 | Server error |

#### Example

```bash
curl -X POST "https://api.thirdweb.com/v1/payments/x402/fetch?url=https://api.browserbase.com/v1/sessions&method=POST" \
  -H "Content-Type: application/json" \
  -H "x-secret-key: YOUR_SECRET_KEY" \
  -d '{"browserSettings": {"viewport": {"width": 1920, "height": 1080}}}'
```

---

### Server Wallets

#### Create/Retrieve Wallet

**Endpoint:** `POST https://api.thirdweb.com/v1/wallets/server`

**Headers:**
| Header | Required | Description |
|--------|----------|-------------|
| `x-secret-key` | Yes | thirdweb project secret key |
| `Content-Type` | Yes | `application/json` |

**Body:**
```json
{
  "identifier": "unique-wallet-identifier"
}
```

**Response:**
```json
{
  "result": {
    "address": "0x...",
    "userId": "...",
    "createdAt": "2024-01-01T00:00:00.000Z",
    "profiles": [
      {
        "type": "server",
        "identifier": "unique-wallet-identifier"
      }
    ]
  }
}
```

#### List Wallets

**Endpoint:** `GET https://api.thirdweb.com/v1/wallets/server`

**Query Parameters:**
| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `limit` | number | 50 | Number of wallets to return |
| `page` | number | 1 | Page number |

**Response:**
```json
{
  "result": {
    "pagination": {
      "hasMore": false,
      "limit": 50,
      "page": 1
    },
    "wallets": [
      {
        "address": "0x...",
        "createdAt": "2024-01-01T00:00:00.000Z",
        "profiles": [...]
      }
    ]
  }
}
```

---

## x402 Protocol

### How It Works

1. Client makes request to x402-compatible API
2. API returns `402 Payment Required` with payment requirements:
   ```
   HTTP/1.1 402 Payment Required
   X-Payment-Address: 0x...
   X-Payment-Amount: 1000000
   X-Payment-Token: 0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913
   X-Payment-Chain: 8453
   ```
3. Client signs payment authorization using ERC-2612 or ERC-3009
4. Client retries request with payment header:
   ```
   X-PAYMENT: <signed-payment-data>
   ```
5. API verifies and settles payment on-chain
6. API returns requested resource

### Payment Headers

**Request Headers:**
| Header | Description |
|--------|-------------|
| `X-PAYMENT` | Signed payment authorization |
| `PAYMENT-SIGNATURE` | Alternative header name |

**Response Headers (402):**
| Header | Description |
|--------|-------------|
| `X-Payment-Address` | Recipient wallet address |
| `X-Payment-Amount` | Payment amount in token's smallest unit |
| `X-Payment-Token` | Payment token contract address |
| `X-Payment-Chain` | Chain ID for payment |

---

## Supported Chains

| Chain | Chain ID | USDC Address | Notes |
|-------|----------|--------------|-------|
| Base | 8453 | `0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913` | Recommended |
| Base Sepolia | 84532 | `0x036CbD53842c5426634e7929541eC2318f3dCF7e` | Testnet |
| Arbitrum | 42161 | `0xaf88d065e77c8cC2239327C5EDb3A432268e5831` | Alternative |
| Ethereum | 1 | `0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48` | Higher fees |

---

## TypeScript SDK

If using thirdweb SDK directly:

```typescript
import { createThirdwebClient } from "thirdweb";
import { facilitator, settlePayment } from "thirdweb/x402";

const client = createThirdwebClient({ 
  secretKey: process.env.THIRDWEB_SECRET_KEY 
});

// For server-side x402 facilitation
const thirdwebX402Facilitator = facilitator({
  client,
  serverWalletAddress: "0xYourWalletAddress",
});
```

---

## Error Codes

| Code | Name | Description | Solution |
|------|------|-------------|----------|
| 400 | Bad Request | Invalid parameters | Check URL and method |
| 401 | Unauthorized | Invalid API key | Verify THIRDWEB_SECRET_KEY |
| 402 | Payment Required | Payment needed or failed | Fund wallet with USDC |
| 403 | Forbidden | Access denied | Check permissions |
| 404 | Not Found | Endpoint not found | Verify URL |
| 429 | Rate Limited | Too many requests | Add delay between requests |
| 500 | Server Error | Internal error | Retry or contact support |

---

## Rate Limits

- Default: 100 requests per minute
- With payment: Limits may vary by service
- Retry with exponential backoff on 429 errors

---

## x402 Bazaar Discovery API

The Bazaar is a machine-readable catalog for discovering x402-compatible API endpoints.

### Discovery Endpoint

**Endpoint:** `GET {facilitator_url}/discovery/resources`

**Available Facilitators:**
| Facilitator | URL |
|-------------|-----|
| Default | `https://x402.org/facilitator` |
| CDP (Coinbase) | `https://api.cdp.coinbase.com/platform/v2/x402` |

#### Query Parameters

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `type` | string | - | Filter by protocol type (e.g., `"http"`) |
| `limit` | number | 20 | Number of resources to return (max: 100) |
| `offset` | number | 0 | Offset for pagination |

#### Response Schema

```json
{
  "x402Version": 2,
  "items": [
    {
      "resource": "https://api.example.com/endpoint",
      "type": "http",
      "x402Version": 1,
      "accepts": [
        {
          "scheme": "exact",
          "network": "eip155:8453",
          "amount": "1000",
          "asset": "0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913",
          "payTo": "0x..."
        }
      ],
      "lastUpdated": "2024-01-15T12:30:00.000Z",
      "metadata": {
        "description": "Service description",
        "mimeType": "application/json",
        "input": { ... },
        "output": { ... }
      }
    }
  ],
  "pagination": {
    "limit": 20,
    "offset": 0,
    "total": 42
  }
}
```

#### Discovered Resource Fields

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `resource` | string | Yes | The resource URL being monetized |
| `type` | string | Yes | Resource type (currently `"http"`) |
| `x402Version` | number | Yes | Protocol version supported |
| `accepts` | array | Yes | Array of PaymentRequirements |
| `lastUpdated` | string | Yes | ISO 8601 timestamp |
| `metadata` | object | No | Additional metadata (description, schemas) |

#### Payment Option Fields

| Field | Type | Description |
|-------|------|-------------|
| `scheme` | string | Payment scheme (e.g., `"exact"`) |
| `network` | string | Blockchain network (e.g., `"eip155:8453"` for Base) |
| `amount` | string | Payment amount in smallest unit |
| `asset` | string | Token contract address |
| `payTo` | string | Recipient wallet address |

#### Example

```bash
# Query the Bazaar for HTTP services
curl -s "https://x402.org/facilitator/discovery/resources?type=http&limit=20"

# Using CDP facilitator
curl -s "https://api.cdp.coinbase.com/platform/v2/x402/discovery/resources?type=http&limit=20"
```

---

## Resources

- [x402 Protocol Specification](https://x402.org)
- [x402 Bazaar Documentation](https://docs.cdp.coinbase.com/x402/bazaar)
- [thirdweb Documentation](https://portal.thirdweb.com/x402)
- [thirdweb Playground](https://playground.thirdweb.com/x402)
- [Agent Skills Specification](https://agentskills.io/specification)

### references/SERVICES.md

# x402-Compatible Services

This document lists services that accept micropayments via the x402 protocol.

**IMPORTANT:** x402-enabled services often use a different subdomain than their standard API. Always check for `x402.` prefixed endpoints!

## Discovering Services via x402 Bazaar

The **x402 Bazaar** is the recommended way to discover x402-compatible endpoints programmatically:

```bash
# Query the Bazaar for available services
npx ts-node scripts/discover-services.ts

# Or query directly via curl
curl -s "https://x402.org/facilitator/discovery/resources?type=http&limit=20"
```

The Bazaar provides:
- **Real-time discovery** of available x402 endpoints
- **Pricing information** (amount, network, asset)
- **Schema information** for inputs/outputs
- **Pagination** for browsing large catalogs

See the [Bazaar documentation](https://docs.cdp.coinbase.com/x402/bazaar) for more details.

---

## Browserbase

**Website:** https://browserbase.com  
**Documentation:** https://docs.browserbase.com/integrations/x402/introduction

### Overview

Browserbase is a cloud browser automation platform that enables agents to spin up headless browsers for web scraping, testing, and automation tasks. With x402 integration, agents can pay per browser session without API keys or billing setup.

### x402 Endpoint

**Base URL:** `https://x402.browserbase.com` (NOT `api.browserbase.com`)

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/browser/session/create` | POST | Create a browser session |
| `/browser/session/:id/status` | GET | Check session status |
| `/browser/session/:id/extend` | POST | Add more time |
| `/browser/session/:id` | DELETE | Terminate session |

#### Create Session
```
POST https://x402.browserbase.com/browser/session/create
```

Creates a new browser session.

**Request Body:**
```json
{
  "browserSettings": {
    "viewport": {
      "width": 1920,
      "height": 1080
    }
  }
}
```

**Response:**
```json
{
  "id": "session_abc123",
  "status": "running",
  "connectUrl": "wss://...",
  "debuggerUrl": "https://..."
}
```

#### Get Session Status
```
GET https://x402.browserbase.com/browser/session/{sessionId}/status
```

#### Extend Session
```
POST https://x402.browserbase.com/browser/session/{sessionId}/extend
```

#### Terminate Session
```
DELETE https://x402.browserbase.com/browser/session/{sessionId}
```

### Pricing

- **Rate:** $0.12/hour (paid in USDC on Base)
- Minimum purchase: ~0.002 USDC (5 minutes)

| Duration | Cost (USDC) |
|----------|-------------|
| 5 min | $0.01 |
| 15 min | $0.03 |
| 30 min | $0.06 |
| 60 min | $0.12 |

### Example Usage

```bash
curl -s -X POST "https://api.thirdweb.com/v1/payments/x402/fetch?url=https://x402.browserbase.com/browser/session/create&method=POST" \
  -H "Content-Type: application/json" \
  -H "x-secret-key: $THIRDWEB_SECRET_KEY" \
  -d '{"browserSettings": {"viewport": {"width": 1920, "height": 1080}}}'
```

### Use Cases

- Web scraping and data extraction
- Automated testing
- Screenshot generation
- Form filling automation
- Monitoring website changes

---

## Firecrawl (Non-Standard x402 - NOT RECOMMENDED)

**Website:** https://firecrawl.dev  
**Documentation:** https://docs.firecrawl.dev/x402/search

### Overview

Firecrawl is a web scraping and search API that extracts structured data from websites.

### ⚠️ WARNING: Incomplete x402 Implementation

Firecrawl's x402 implementation is **non-standard and currently unusable** for automated agents:

| Issue | Firecrawl | Standard x402 (Browserbase) |
|-------|-----------|---------------------------|
| Response code | `401 Unauthorized` | `402 Payment Required` |
| Payment info | ❌ Not provided | ✅ `payTo`, `asset`, `amount` |
| Auto-payment | ❌ Impossible | ✅ thirdweb handles it |
| Docs explain header? | ❌ Just says `{{paymentHeader}}` | ✅ Client generates from 402 response |

**The problem:** Their docs say to use `X-Payment: {{paymentHeader}}` but:
1. They return 401, not 402
2. They don't provide payment details in the response
3. They don't document how to generate the payment header

### x402 Endpoint (Non-Functional)

**Base URL:** `https://api.firecrawl.dev/v1/x402/`

| Endpoint | Method | Status |
|----------|--------|--------|
| `/v1/x402/search` | POST | ❌ Cannot be used by agents |

**Limitations:**
- `limit` capped at 10 results (vs 100 for subscription)

### Standard Endpoints (Subscription-based)

These are NOT x402-enabled:

#### Search
```
POST https://api.firecrawl.dev/v1/search
```

#### Scrape
```
POST https://api.firecrawl.dev/v1/scrape
```

**Request Body:**
```json
{
  "url": "https://example.com/page",
  "formats": ["markdown", "html"],
  "onlyMainContent": true
}
```

#### Crawl
```
POST https://api.firecrawl.dev/v1/crawl
```

**Request Body:**
```json
{
  "url": "https://example.com",
  "limit": 50,
  "maxDepth": 3
}
```

### Pricing

- **x402 Search:** $0.01/request
- Experimental - pricing may change

### Example Usage (Requires API Key)

```bash
# x402 Search - requires token + payment header
curl -s -X POST "https://api.firecrawl.dev/v1/x402/search" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $FIRECRAWL_API_KEY" \
  -H "X-Payment: <payment-header>" \
  -d '{"query": "machine learning tutorials", "limit": 5}'
```

### Alternatives for Keyless Scraping

Since Firecrawl x402 still requires an API key, for truly keyless web scraping consider:

1. **Browserbase + Custom Script:** Purchase a browser session via true x402, then run your own scraping code
2. **Firecrawl MCP:** If available in your environment, use the Firecrawl MCP server (uses standard API key auth)

### Use Cases

- Research and information gathering
- Content aggregation
- Competitive analysis
- Documentation extraction
- Data collection for training

---

---

## Mail.tm (Disposable Email)

**Website:** https://mail.tm  
**Documentation:** https://docs.mail.tm

### Overview

Mail.tm provides a free API for creating temporary email accounts. This enables agents to autonomously create email addresses for signups, receive verification emails, and read messages—all programmatically. Unlike Browserbase and Firecrawl, Mail.tm does **not** require x402 payments and is completely free.

### Why Use This?

AI agents often need to:
- Sign up for services that require email verification
- Receive one-time codes or confirmation links
- Test email workflows without using personal addresses

### Base URL

**API Base URL:** `https://api.mail.tm`

### Endpoints

#### Get Available Domains
```
GET https://api.mail.tm/domains
```

Fetch the list of available email domains. You need this to create an account.

**Response:**
```json
{
  "hydra:member": [
    {
      "id": "string",
      "domain": "wireconnected.com",
      "isActive": true,
      "createdAt": "2024-01-01T00:00:00.000Z"
    }
  ]
}
```

#### Create Account
```
POST https://api.mail.tm/accounts
```

Create a new email account. No authentication required.

**Request Body:**
```json
{
  "address": "myagent123@wireconnected.com",
  "password": "securePassword123"
}
```

**Response:**
```json
{
  "id": "abc123",
  "address": "myagent123@wireconnected.com",
  "quota": 40000000,
  "used": 0,
  "isDisabled": false,
  "createdAt": "2024-01-01T00:00:00.000Z"
}
```

**Important:** Store the `id`, `address`, and `password`—you'll need them for authentication.

#### Get Authentication Token
```
POST https://api.mail.tm/token
```

Get a bearer token to authenticate subsequent requests.

**Request Body:**
```json
{
  "address": "myagent123@wireconnected.com",
  "password": "securePassword123"
}
```

**Response:**
```json
{
  "id": "abc123",
  "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
}
```

#### List Messages
```
GET https://api.mail.tm/messages
Authorization: Bearer <token>
```

Fetch all messages in the inbox.

**Response:**
```json
{
  "hydra:member": [
    {
      "id": "msg123",
      "from": {"name": "Service", "address": "noreply@service.com"},
      "to": [{"name": "", "address": "myagent123@wireconnected.com"}],
      "subject": "Verify your email",
      "intro": "Click the link below to verify...",
      "seen": false,
      "hasAttachments": false,
      "createdAt": "2024-01-01T00:00:00.000Z"
    }
  ],
  "hydra:totalItems": 1
}
```

#### Get Single Message
```
GET https://api.mail.tm/messages/{id}
Authorization: Bearer <token>
```

Get full message content including HTML body.

**Response:**
```json
{
  "id": "msg123",
  "from": {"name": "Service", "address": "noreply@service.com"},
  "subject": "Verify your email",
  "text": "Click here to verify: https://example.com/verify?token=abc123",
  "html": ["<p>Click <a href='https://example.com/verify?token=abc123'>here</a></p>"],
  "hasAttachments": false,
  "createdAt": "2024-01-01T00:00:00.000Z"
}
```

#### Get Account Info
```
GET https://api.mail.tm/me
Authorization: Bearer <token>
```

Returns the authenticated account's information.

#### Delete Account
```
DELETE https://api.mail.tm/accounts/{id}
Authorization: Bearer <token>
```

Permanently delete the account. Returns 204 on success.

#### Delete Message
```
DELETE https://api.mail.tm/messages/{id}
Authorization: Bearer <token>
```

Delete a specific message. Returns 204 on success.

### Pricing

- **Free** — No payment required
- **Rate Limit:** 8 queries per second (QPS) per IP address

### Example Workflow

Complete workflow for an agent to create an email and check for messages:

```bash
# 1. Get available domains
DOMAIN=$(curl -s https://api.mail.tm/domains | jq -r '.["hydra:member"][0].domain')

# 2. Generate a unique email address
EMAIL="agent-$(date +%s)@$DOMAIN"
PASSWORD="SecurePass123!"

# 3. Create the account
curl -s -X POST https://api.mail.tm/accounts \
  -H "Content-Type: application/json" \
  -d "{\"address\": \"$EMAIL\", \"password\": \"$PASSWORD\"}"

# 4. Get authentication token
TOKEN=$(curl -s -X POST https://api.mail.tm/token \
  -H "Content-Type: application/json" \
  -d "{\"address\": \"$EMAIL\", \"password\": \"$PASSWORD\"}" | jq -r '.token')

# 5. Check for messages (poll periodically)
curl -s https://api.mail.tm/messages \
  -H "Authorization: Bearer $TOKEN"

# 6. Read a specific message
curl -s https://api.mail.tm/messages/MESSAGE_ID \
  -H "Authorization: Bearer $TOKEN"
```

### Storing Email Credentials

When an agent creates an email, it should store the credentials for later use:

```json
{
  "email_accounts": [
    {
      "address": "agent-1234567890@wireconnected.com",
      "password": "SecurePass123!",
      "token": "eyJhbGciOiJIUzI1NiIs...",
      "account_id": "abc123",
      "created_at": "2024-01-01T00:00:00.000Z",
      "purpose": "Service signup verification"
    }
  ]
}
```

**Recommended storage:** Environment variables or a local `.agent-emails.json` file (add to `.gitignore`).

### Use Cases

- Signing up for services requiring email verification
- Receiving OTP codes and verification links
- Testing email notification systems
- Creating throwaway accounts for research
- Automated form submissions requiring email confirmation

### Terms of Use

- **No illegal activity** - Usage for illegal purposes is prohibited
- **No reselling** - Don't build paid products that just wrap the API
- **No proxy services** - Don't mirror or proxy the API
- **Attribution required** - Link back to mail.tm somewhere visible

---

## Discovering x402 Endpoints

### Step 1: Check for x402 Subdomain

Many services use a separate `x402.` subdomain:

```bash
# Check if x402 subdomain exists and what it offers
curl -s https://x402.SERVICE.com/

# Example: Browserbase has a nice landing page
curl -s https://x402.browserbase.com/
```

### Step 2: Check for /x402/ Path Prefix

Some services add `/x402/` to the path instead:

```bash
# Firecrawl uses path prefix
curl -s -I https://api.firecrawl.dev/v1/x402/search
```

### Step 3: Test the Response Code

```bash
# True x402 returns 402 Payment Required
curl -s -i -X POST https://x402.SERVICE.com/endpoint \
  -H "Content-Type: application/json" -d '{}' 2>&1 | head -5
```

**Interpreting the response:**
- `402 Payment Required` → True x402, thirdweb handles automatically
- `401 Unauthorized` → Hybrid x402, needs API key + payment header
- `404 Not Found` → No x402 support at this endpoint

### Step 4: Check Documentation

- `docs.SERVICE.com/x402/`
- `docs.SERVICE.com/payments/`
- Search for "x402", "402", or "micropayments" in their docs

---

## Adding New Services

As the x402 ecosystem grows, more services will support micropayments. To use any x402-compatible service:

1. **Check for x402 Support**
   - Look for x402 documentation or 402 Payment Required in API responses
   - **Check for x402-specific subdomain** (e.g., `x402.service.com` vs `api.service.com`)
   - **Check for /x402/ path prefix** (e.g., `/v1/x402/search`)

2. **Determine x402 Type**
   - **True x402:** Returns 402 status, fully keyless
   - **Hybrid x402:** Returns 401 status, needs API key + payment

3. **Identify the Correct Endpoint**
   - Visit the service's root x402 URL to see available endpoints
   - Example: `curl https://x402.browserbase.com/` shows all endpoints

4. **Use thirdweb fetchWithPayment** (for True x402 only)
   ```bash
   curl -s -X POST "https://api.thirdweb.com/v1/payments/x402/fetch?url=<x402-endpoint>&method=<HTTP-method>" \
     -H "Content-Type: application/json" \
     -H "x-secret-key: $THIRDWEB_SECRET_KEY" \
     -d '<request-body>'
   ```

5. **Handle Insufficient Funds**
   - If response contains a `link` field, auto-open it with cursor-ide-browser MCP
   - User funds wallet, then retry the request

---

## Service Directory

| Service | Category | x402 Endpoint | Type | Payment | Status |
|---------|----------|---------------|------|---------|--------|
| Browserbase | Browser Automation | `x402.browserbase.com` | True x402 | USDC | ✅ Works with thirdweb |
| Firecrawl | Web Scraping | `api.firecrawl.dev/v1/x402/search` | Non-standard | USDC | ❌ Broken - returns 401, no payment info |
| Mail.tm | Disposable Email | `api.mail.tm` | N/A | Free | ✅ Active |

**Legend:**
- **True x402:** Returns 402 with payment details, thirdweb handles automatically
- **Non-standard:** Doesn't follow x402 spec, cannot be used with automated payment flows

For the latest list of x402-compatible services, visit:
- https://x402.org
- https://portal.thirdweb.com/x402

---

## Tips for Agents

1. **Use the Bazaar first** - Query `discover-services.ts` to find available x402 endpoints
2. **Check for x402 subdomains** before using standard API endpoints
3. **Start with small requests** to verify payment works
4. **Cache results** when possible to reduce costs
5. **Auto-open payment links** when wallet needs funding
6. **Handle errors gracefully** - retry on transient failures


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "emilankerwiik",
  "slug": "openkrill",
  "displayName": "openkrill",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769886991607,
    "commit": "https://github.com/clawdbot/skills/commit/f676ab71fa8d5f185914afe53eb9f5369e05e3ee"
  },
  "history": []
}
```

### assets/config-template.json

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "x402 Payments Configuration",
  "description": "Configuration template for x402 payments skill",
  
  "config": {
    "thirdweb": {
      "secretKey": "${THIRDWEB_SECRET_KEY}",
      "description": "Your thirdweb project secret key. Get one at https://thirdweb.com/dashboard"
    },
    
    "wallet": {
      "identifier": "x402-agent-wallet",
      "description": "Unique identifier for your server wallet. The same identifier always returns the same wallet."
    },
    
    "chain": {
      "default": "base",
      "chainId": "8453",
      "description": "Default chain for payments. Base is recommended for low fees."
    },
    
    "tokens": {
      "usdc": {
        "base": "0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913",
        "baseSepolia": "0x036CbD53842c5426634e7929541eC2318f3dCF7e",
        "arbitrum": "0xaf88d065e77c8cC2239327C5EDb3A432268e5831"
      }
    },
    
    "defaults": {
      "maxPaymentUSD": "10.00",
      "minBalanceUSD": "1.00",
      "minGasETH": "0.001"
    }
  },
  
  "environment": {
    "required": [
      {
        "name": "THIRDWEB_SECRET_KEY",
        "description": "thirdweb project secret key for API authentication",
        "example": "your-secret-key-here"
      }
    ],
    "optional": [
      {
        "name": "X402_WALLET_ADDRESS",
        "description": "Override default wallet address for payments",
        "example": "0x1234567890123456789012345678901234567890"
      },
      {
        "name": "X402_CHAIN_ID",
        "description": "Override default chain ID",
        "example": "8453"
      },
      {
        "name": "X402_MAX_PAYMENT",
        "description": "Maximum payment per request in USD",
        "example": "10.00"
      }
    ]
  },
  
  "setup": {
    "steps": [
      {
        "step": 1,
        "action": "Get thirdweb API key",
        "url": "https://thirdweb.com/dashboard",
        "description": "Create a project and copy your secret key"
      },
      {
        "step": 2,
        "action": "Set environment variable",
        "command": "export THIRDWEB_SECRET_KEY='your-key-here'",
        "description": "Add to .env.local or shell profile"
      },
      {
        "step": 3,
        "action": "Create wallet",
        "command": "npx ts-node scripts/create-wallet.ts",
        "description": "Creates a new server wallet for payments"
      },
      {
        "step": 4,
        "action": "Fund wallet",
        "command": "npx ts-node scripts/fund-wallet.ts <address>",
        "description": "Get instructions for funding your wallet"
      },
      {
        "step": 5,
        "action": "Verify balance",
        "command": "npx ts-node scripts/check-balance.ts <address>",
        "description": "Confirm wallet has sufficient funds"
      }
    ]
  },
  
  "services": {
    "browserbase": {
      "name": "Browserbase",
      "endpoint": "https://api.browserbase.com/v1/sessions",
      "documentation": "https://docs.browserbase.com/integrations/x402/introduction"
    },
    "firecrawl": {
      "name": "Firecrawl",
      "endpoint": "https://api.firecrawl.dev/v1/search",
      "documentation": "https://docs.firecrawl.dev/x402/"
    }
  }
}
```

### scripts/check-balance.ts

```typescript
#!/usr/bin/env npx ts-node

/**
 * check-balance.ts
 * 
 * Check USDC and ETH balance for a wallet address on Base chain.
 * 
 * Usage:
 *   npx ts-node check-balance.ts <wallet-address> [--chain <chain-id>]
 * 
 * Environment:
 *   THIRDWEB_SECRET_KEY - Required thirdweb project secret key
 */

// Common token addresses
const TOKENS = {
  // Base Mainnet (Chain ID: 8453)
  "8453": {
    USDC: "0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913",
    name: "Base"
  },
  // Base Sepolia Testnet (Chain ID: 84532)
  "84532": {
    USDC: "0x036CbD53842c5426634e7929541eC2318f3dCF7e",
    name: "Base Sepolia"
  },
  // Arbitrum One (Chain ID: 42161)
  "42161": {
    USDC: "0xaf88d065e77c8cC2239327C5EDb3A432268e5831",
    name: "Arbitrum"
  }
};

const DEFAULT_CHAIN_ID = "8453"; // Base Mainnet

interface BalanceResult {
  success: boolean;
  address?: string;
  chain?: string;
  chainId?: string;
  balances?: {
    eth: string;
    usdc: string;
    usdcRaw: string;
  };
  funded?: boolean;
  error?: string;
}

async function getEthBalance(address: string, chainId: string, secretKey: string): Promise<string> {
  // Using thirdweb RPC or a public RPC
  const rpcUrls: Record<string, string> = {
    "8453": "https://mainnet.base.org",
    "84532": "https://sepolia.base.org",
    "42161": "https://arb1.arbitrum.io/rpc"
  };

  const rpcUrl = rpcUrls[chainId] || rpcUrls[DEFAULT_CHAIN_ID];

  try {
    const response = await fetch(rpcUrl, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        jsonrpc: "2.0",
        method: "eth_getBalance",
        params: [address, "latest"],
        id: 1
      })
    });

    const data = await response.json();
    const balanceWei = BigInt(data.result || "0");
    const balanceEth = Number(balanceWei) / 1e18;
    return balanceEth.toFixed(6);
  } catch {
    return "0.000000";
  }
}

async function getUsdcBalance(address: string, chainId: string, secretKey: string): Promise<{ formatted: string; raw: string }> {
  const tokenConfig = TOKENS[chainId as keyof typeof TOKENS] || TOKENS[DEFAULT_CHAIN_ID];
  const usdcAddress = tokenConfig.USDC;

  const rpcUrls: Record<string, string> = {
    "8453": "https://mainnet.base.org",
    "84532": "https://sepolia.base.org",
    "42161": "https://arb1.arbitrum.io/rpc"
  };

  const rpcUrl = rpcUrls[chainId] || rpcUrls[DEFAULT_CHAIN_ID];

  // ERC20 balanceOf(address) selector: 0x70a08231
  const data = `0x70a08231000000000000000000000000${address.slice(2).toLowerCase()}`;

  try {
    const response = await fetch(rpcUrl, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        jsonrpc: "2.0",
        method: "eth_call",
        params: [{ to: usdcAddress, data }, "latest"],
        id: 1
      })
    });

    const result = await response.json();
    const balanceRaw = BigInt(result.result || "0");
    // USDC has 6 decimals
    const balanceFormatted = Number(balanceRaw) / 1e6;
    return {
      formatted: balanceFormatted.toFixed(2),
      raw: balanceRaw.toString()
    };
  } catch {
    return { formatted: "0.00", raw: "0" };
  }
}

async function checkBalance(address: string, chainId: string = DEFAULT_CHAIN_ID): Promise<BalanceResult> {
  const secretKey = process.env.THIRDWEB_SECRET_KEY;
  
  if (!secretKey) {
    return {
      success: false,
      error: "THIRDWEB_SECRET_KEY environment variable is not set"
    };
  }

  // Validate address format
  if (!address.match(/^0x[a-fA-F0-9]{40}$/)) {
    return {
      success: false,
      error: "Invalid Ethereum address format"
    };
  }

  const tokenConfig = TOKENS[chainId as keyof typeof TOKENS] || TOKENS[DEFAULT_CHAIN_ID];

  try {
    const [ethBalance, usdcBalance] = await Promise.all([
      getEthBalance(address, chainId, secretKey),
      getUsdcBalance(address, chainId, secretKey)
    ]);

    const ethNum = parseFloat(ethBalance);
    const usdcNum = parseFloat(usdcBalance.formatted);

    // Consider wallet "funded" if it has at least 0.001 ETH for gas and $1 USDC
    const funded = ethNum >= 0.001 && usdcNum >= 1;

    return {
      success: true,
      address,
      chain: tokenConfig.name,
      chainId,
      balances: {
        eth: ethBalance,
        usdc: usdcBalance.formatted,
        usdcRaw: usdcBalance.raw
      },
      funded
    };
  } catch (error) {
    return {
      success: false,
      error: error instanceof Error ? error.message : "Unknown error occurred"
    };
  }
}

// CLI execution
async function main() {
  const args = process.argv.slice(2);
  
  const address = args.find(arg => arg.startsWith("0x"));
  const chainIndex = args.indexOf("--chain");
  const chainId = chainIndex !== -1 ? args[chainIndex + 1] : DEFAULT_CHAIN_ID;

  if (!address) {
    console.error("Usage: npx ts-node check-balance.ts <wallet-address> [--chain <chain-id>]");
    console.error("\nSupported chains:");
    Object.entries(TOKENS).forEach(([id, config]) => {
      console.error(`  ${id}: ${config.name}`);
    });
    process.exit(1);
  }

  console.log(`Checking balance for: ${address}`);
  console.log(`Chain: ${TOKENS[chainId as keyof typeof TOKENS]?.name || "Unknown"} (${chainId})\n`);

  const result = await checkBalance(address, chainId);

  if (result.success && result.balances) {
    console.log("Balances:");
    console.log(`  ETH:  ${result.balances.eth} ETH`);
    console.log(`  USDC: $${result.balances.usdc}`);
    console.log();
    
    if (result.funded) {
      console.log("✓ Wallet is funded and ready for x402 payments");
    } else {
      console.log("⚠ Wallet needs funding:");
      if (parseFloat(result.balances.eth) < 0.001) {
        console.log("  - Add ETH for gas fees (minimum 0.001 ETH recommended)");
      }
      if (parseFloat(result.balances.usdc) < 1) {
        console.log("  - Add USDC for payments (minimum $1 recommended)");
      }
      console.log(`\nFund this address on ${result.chain}:`);
      console.log(`  ${address}`);
    }
  } else {
    console.error("✗ Failed to check balance");
    console.error("Error:", result.error);
    process.exit(1);
  }
}

// Export for use as a module
export { checkBalance, BalanceResult };

// Run CLI if executed directly
main().catch(console.error);
```

### scripts/create-email.ts

```typescript
#!/usr/bin/env npx ts-node

/**
 * create-email.ts
 * 
 * Create and manage disposable email accounts via Mail.tm API.
 * Allows agents to create email addresses, check messages, and store credentials.
 * 
 * Usage:
 *   npx ts-node create-email.ts                    # Create new email account
 *   npx ts-node create-email.ts list               # List stored email accounts
 *   npx ts-node create-email.ts messages <email>   # Check messages for an email
 *   npx ts-node create-email.ts read <messageId>   # Read a specific message
 * 
 * Environment:
 *   No environment variables required (Mail.tm is free)
 */

import * as fs from "fs";
import * as path from "path";

const MAIL_TM_API = "https://api.mail.tm";
const CREDENTIALS_FILE = ".agent-emails.json";

interface EmailAccount {
  address: string;
  password: string;
  token: string;
  accountId: string;
  createdAt: string;
  purpose?: string;
}

interface EmailCredentials {
  email_accounts: EmailAccount[];
}

interface MailTmDomain {
  id: string;
  domain: string;
  isActive: boolean;
}

interface MailTmMessage {
  id: string;
  from: { name: string; address: string };
  to: Array<{ name: string; address: string }>;
  subject: string;
  intro?: string;
  text?: string;
  html?: string[];
  seen: boolean;
  hasAttachments: boolean;
  createdAt: string;
}

interface CreateEmailResult {
  success: boolean;
  account?: EmailAccount;
  error?: string;
}

interface MessagesResult {
  success: boolean;
  messages?: MailTmMessage[];
  error?: string;
}

// Generate a random string for unique email addresses
function generateRandomString(length: number = 10): string {
  const chars = "abcdefghijklmnopqrstuvwxyz0123456789";
  let result = "";
  for (let i = 0; i < length; i++) {
    result += chars.charAt(Math.floor(Math.random() * chars.length));
  }
  return result;
}

// Generate a secure password
function generatePassword(length: number = 16): string {
  const chars = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%";
  let result = "";
  for (let i = 0; i < length; i++) {
    result += chars.charAt(Math.floor(Math.random() * chars.length));
  }
  return result;
}

// Get the path to the credentials file
function getCredentialsPath(): string {
  return path.join(process.cwd(), CREDENTIALS_FILE);
}

// Load stored credentials
function loadCredentials(): EmailCredentials {
  const filePath = getCredentialsPath();
  if (fs.existsSync(filePath)) {
    try {
      const data = fs.readFileSync(filePath, "utf-8");
      return JSON.parse(data);
    } catch {
      return { email_accounts: [] };
    }
  }
  return { email_accounts: [] };
}

// Save credentials
function saveCredentials(credentials: EmailCredentials): void {
  const filePath = getCredentialsPath();
  fs.writeFileSync(filePath, JSON.stringify(credentials, null, 2));
}

// Get available domains from Mail.tm
async function getDomains(): Promise<MailTmDomain[]> {
  const response = await fetch(`${MAIL_TM_API}/domains`);
  const data = await response.json();
  return data["hydra:member"] || [];
}

// Create a new email account
async function createEmailAccount(customAddress?: string): Promise<CreateEmailResult> {
  try {
    // Get available domains
    const domains = await getDomains();
    if (domains.length === 0) {
      return { success: false, error: "No available domains from Mail.tm" };
    }

    const domain = domains[0].domain;
    const localPart = customAddress || `agent-${generateRandomString()}`;
    const address = `${localPart}@${domain}`;
    const password = generatePassword();

    // Create account
    const createResponse = await fetch(`${MAIL_TM_API}/accounts`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ address, password })
    });

    if (!createResponse.ok) {
      const errorData = await createResponse.json();
      return { 
        success: false, 
        error: errorData?.["hydra:description"] || `Failed to create account: ${createResponse.status}` 
      };
    }

    const accountData = await createResponse.json();

    // Get authentication token
    const tokenResponse = await fetch(`${MAIL_TM_API}/token`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ address, password })
    });

    if (!tokenResponse.ok) {
      return { success: false, error: "Failed to get authentication token" };
    }

    const tokenData = await tokenResponse.json();

    const account: EmailAccount = {
      address,
      password,
      token: tokenData.token,
      accountId: accountData.id,
      createdAt: new Date().toISOString()
    };

    // Save to credentials file
    const credentials = loadCredentials();
    credentials.email_accounts.push(account);
    saveCredentials(credentials);

    return { success: true, account };
  } catch (error) {
    return {
      success: false,
      error: error instanceof Error ? error.message : "Unknown error occurred"
    };
  }
}

// Get messages for an email account
async function getMessages(emailAddress: string): Promise<MessagesResult> {
  const credentials = loadCredentials();
  const account = credentials.email_accounts.find(a => a.address === emailAddress);

  if (!account) {
    return { success: false, error: `No stored credentials for ${emailAddress}` };
  }

  try {
    // Refresh token if needed
    const tokenResponse = await fetch(`${MAIL_TM_API}/token`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ address: account.address, password: account.password })
    });

    if (!tokenResponse.ok) {
      return { success: false, error: "Failed to authenticate" };
    }

    const tokenData = await tokenResponse.json();
    const token = tokenData.token;

    // Update stored token
    account.token = token;
    saveCredentials(credentials);

    // Fetch messages
    const messagesResponse = await fetch(`${MAIL_TM_API}/messages`, {
      headers: { "Authorization": `Bearer ${token}` }
    });

    if (!messagesResponse.ok) {
      return { success: false, error: `Failed to fetch messages: ${messagesResponse.status}` };
    }

    const messagesData = await messagesResponse.json();
    return { success: true, messages: messagesData["hydra:member"] || [] };
  } catch (error) {
    return {
      success: false,
      error: error instanceof Error ? error.message : "Unknown error occurred"
    };
  }
}

// Read a specific message
async function readMessage(emailAddress: string, messageId: string): Promise<{ success: boolean; message?: MailTmMessage; error?: string }> {
  const credentials = loadCredentials();
  const account = credentials.email_accounts.find(a => a.address === emailAddress);

  if (!account) {
    return { success: false, error: `No stored credentials for ${emailAddress}` };
  }

  try {
    // Refresh token
    const tokenResponse = await fetch(`${MAIL_TM_API}/token`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ address: account.address, password: account.password })
    });

    if (!tokenResponse.ok) {
      return { success: false, error: "Failed to authenticate" };
    }

    const tokenData = await tokenResponse.json();
    const token = tokenData.token;

    // Fetch message
    const messageResponse = await fetch(`${MAIL_TM_API}/messages/${messageId}`, {
      headers: { "Authorization": `Bearer ${token}` }
    });

    if (!messageResponse.ok) {
      return { success: false, error: `Failed to fetch message: ${messageResponse.status}` };
    }

    const message = await messageResponse.json();
    return { success: true, message };
  } catch (error) {
    return {
      success: false,
      error: error instanceof Error ? error.message : "Unknown error occurred"
    };
  }
}

// List stored email accounts
function listEmailAccounts(): EmailAccount[] {
  const credentials = loadCredentials();
  return credentials.email_accounts;
}

// CLI execution
async function main() {
  const args = process.argv.slice(2);
  const command = args[0];

  switch (command) {
    case "list": {
      console.log("Stored email accounts:\n");
      const accounts = listEmailAccounts();
      
      if (accounts.length === 0) {
        console.log("No email accounts stored.");
        console.log("Run without arguments to create a new email account.");
      } else {
        accounts.forEach((account, index) => {
          console.log(`${index + 1}. ${account.address}`);
          console.log(`   Created: ${account.createdAt}`);
          if (account.purpose) {
            console.log(`   Purpose: ${account.purpose}`);
          }
          console.log();
        });
      }
      break;
    }

    case "messages": {
      const email = args[1];
      if (!email) {
        console.error("Error: Please provide an email address");
        console.log("Usage: npx ts-node create-email.ts messages <email>");
        process.exit(1);
      }

      console.log(`Checking messages for: ${email}\n`);
      const result = await getMessages(email);

      if (result.success && result.messages) {
        if (result.messages.length === 0) {
          console.log("No messages in inbox.");
        } else {
          console.log(`Found ${result.messages.length} message(s):\n`);
          result.messages.forEach((msg, index) => {
            console.log(`${index + 1}. From: ${msg.from.address}`);
            console.log(`   Subject: ${msg.subject}`);
            console.log(`   Date: ${msg.createdAt}`);
            console.log(`   ID: ${msg.id}`);
            if (msg.intro) {
              console.log(`   Preview: ${msg.intro.substring(0, 100)}...`);
            }
            console.log();
          });
        }
      } else {
        console.error("Error:", result.error);
        process.exit(1);
      }
      break;
    }

    case "read": {
      const email = args[1];
      const messageId = args[2];
      
      if (!email || !messageId) {
        console.error("Error: Please provide email address and message ID");
        console.log("Usage: npx ts-node create-email.ts read <email> <messageId>");
        process.exit(1);
      }

      console.log(`Reading message ${messageId}...\n`);
      const result = await readMessage(email, messageId);

      if (result.success && result.message) {
        const msg = result.message;
        console.log(`From: ${msg.from.name} <${msg.from.address}>`);
        console.log(`Subject: ${msg.subject}`);
        console.log(`Date: ${msg.createdAt}`);
        console.log(`\n--- Message Content ---\n`);
        console.log(msg.text || "(No text content)");
      } else {
        console.error("Error:", result.error);
        process.exit(1);
      }
      break;
    }

    default: {
      // Create new email account
      const customAddress = command;
      
      console.log("Creating new disposable email account...\n");
      const result = await createEmailAccount(customAddress);

      if (result.success && result.account) {
        console.log("✓ Email account created successfully!\n");
        console.log(`  Address:  ${result.account.address}`);
        console.log(`  Password: ${result.account.password}`);
        console.log(`  Token:    ${result.account.token.substring(0, 20)}...`);
        console.log(`\nCredentials saved to: ${CREDENTIALS_FILE}`);
        console.log(`\nUse this email for signups, then check messages with:`);
        console.log(`  npx ts-node create-email.ts messages ${result.account.address}`);
      } else {
        console.error("✗ Failed to create email account");
        console.error("Error:", result.error);
        process.exit(1);
      }
      break;
    }
  }
}

// Export for use as a module
export { createEmailAccount, getMessages, readMessage, listEmailAccounts, EmailAccount };

// Run CLI if executed directly
main().catch(console.error);
```

### scripts/create-wallet.ts

```typescript
#!/usr/bin/env npx ts-node

/**
 * create-wallet.ts
 * 
 * Create or retrieve a server wallet via thirdweb API.
 * The same identifier always returns the same wallet address.
 * 
 * Usage:
 *   npx ts-node create-wallet.ts [identifier]
 * 
 * Environment:
 *   THIRDWEB_SECRET_KEY - Required thirdweb project secret key
 */

interface WalletProfile {
  type: string;
  identifier: string;
}

interface WalletResult {
  success: boolean;
  address?: string;
  userId?: string;
  profiles?: WalletProfile[];
  createdAt?: string;
  error?: string;
}

const THIRDWEB_API_BASE = "https://api.thirdweb.com";
const DEFAULT_IDENTIFIER = "x402-agent-wallet";

async function createWallet(identifier: string = DEFAULT_IDENTIFIER): Promise<WalletResult> {
  const secretKey = process.env.THIRDWEB_SECRET_KEY;
  
  if (!secretKey) {
    return {
      success: false,
      error: "THIRDWEB_SECRET_KEY environment variable is not set"
    };
  }

  try {
    const response = await fetch(`${THIRDWEB_API_BASE}/v1/wallets/server`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        "x-secret-key": secretKey
      },
      body: JSON.stringify({ identifier })
    });

    const data = await response.json();

    if (!response.ok) {
      return {
        success: false,
        error: data?.message || `Failed to create wallet: ${response.status}`
      };
    }

    const result = data.result || data;
    
    return {
      success: true,
      address: result.address,
      userId: result.userId,
      profiles: result.profiles,
      createdAt: result.createdAt
    };
  } catch (error) {
    return {
      success: false,
      error: error instanceof Error ? error.message : "Unknown error occurred"
    };
  }
}

async function listWallets(limit: number = 50, page: number = 1): Promise<{
  success: boolean;
  wallets?: Array<{
    address: string;
    profiles: WalletProfile[];
    createdAt: string;
  }>;
  error?: string;
}> {
  const secretKey = process.env.THIRDWEB_SECRET_KEY;
  
  if (!secretKey) {
    return {
      success: false,
      error: "THIRDWEB_SECRET_KEY environment variable is not set"
    };
  }

  try {
    const response = await fetch(
      `${THIRDWEB_API_BASE}/v1/wallets/server?limit=${limit}&page=${page}`,
      {
        method: "GET",
        headers: {
          "x-secret-key": secretKey
        }
      }
    );

    const data = await response.json();

    if (!response.ok) {
      return {
        success: false,
        error: data?.message || `Failed to list wallets: ${response.status}`
      };
    }

    return {
      success: true,
      wallets: data.result?.wallets || []
    };
  } catch (error) {
    return {
      success: false,
      error: error instanceof Error ? error.message : "Unknown error occurred"
    };
  }
}

// CLI execution
async function main() {
  const args = process.argv.slice(2);
  const command = args[0];

  if (command === "list") {
    console.log("Listing server wallets...\n");
    const result = await listWallets();
    
    if (result.success && result.wallets) {
      if (result.wallets.length === 0) {
        console.log("No wallets found.");
      } else {
        console.log(`Found ${result.wallets.length} wallet(s):\n`);
        result.wallets.forEach((wallet, index) => {
          console.log(`${index + 1}. Address: ${wallet.address}`);
          console.log(`   Created: ${wallet.createdAt}`);
          if (wallet.profiles?.length) {
            const serverProfile = wallet.profiles.find(p => p.type === "server");
            if (serverProfile) {
              console.log(`   Identifier: ${serverProfile.identifier}`);
            }
          }
          console.log();
        });
      }
    } else {
      console.error("Error:", result.error);
      process.exit(1);
    }
    return;
  }

  // Default: create/get wallet
  const identifier = command || DEFAULT_IDENTIFIER;
  
  console.log(`Creating/retrieving wallet with identifier: ${identifier}\n`);
  
  const result = await createWallet(identifier);

  if (result.success) {
    console.log("✓ Wallet ready");
    console.log(`  Address: ${result.address}`);
    console.log(`  User ID: ${result.userId}`);
    console.log(`  Created: ${result.createdAt}`);
    console.log(`\nUse this address with --from parameter in fetch-with-payment.ts`);
  } else {
    console.error("✗ Failed to create wallet");
    console.error("Error:", result.error);
    process.exit(1);
  }
}

// Export for use as a module
export { createWallet, listWallets, WalletResult };

// Run CLI if executed directly
main().catch(console.error);
```

### scripts/discover-services.ts

```typescript
#!/usr/bin/env npx ts-node

/**
 * discover-services.ts
 * 
 * Query the x402 Bazaar discovery endpoint to find x402-compatible services
 * that agents can use for micropayments.
 * 
 * The Bazaar is a machine-readable catalog that helps developers and AI agents
 * find and integrate with x402-compatible API endpoints.
 * 
 * Usage:
 *   npx ts-node discover-services.ts [options]
 * 
 * Options:
 *   --limit <number>    Number of results to return (default: 20, max: 100)
 *   --offset <number>   Pagination offset (default: 0)
 *   --type <string>     Filter by resource type (default: "http")
 *   --facilitator <url> Custom facilitator URL (default: x402.org/facilitator)
 *   --json              Output raw JSON instead of formatted text
 *   --verbose           Show detailed information including schemas
 */

interface PaymentOption {
  scheme: string;
  network: string;
  amount: string;
  asset: string;
  payTo: string;
}

interface DiscoveredResource {
  resource: string;
  type: string;
  x402Version: number;
  accepts: PaymentOption[];
  lastUpdated: string;
  metadata?: {
    description?: string;
    mimeType?: string;
    input?: unknown;
    output?: unknown;
  };
}

interface DiscoveryResponse {
  x402Version: number;
  items: DiscoveredResource[];
  pagination: {
    limit: number;
    offset: number;
    total: number;
  };
}

interface DiscoverOptions {
  limit?: number;
  offset?: number;
  type?: string;
  facilitatorUrl?: string;
}

const DEFAULT_FACILITATOR = "https://x402.org/facilitator";
const CDP_FACILITATOR = "https://api.cdp.coinbase.com/platform/v2/x402";

/**
 * Query the x402 Bazaar discovery endpoint
 */
async function discoverServices(options: DiscoverOptions = {}): Promise<DiscoveryResponse | null> {
  const {
    limit = 20,
    offset = 0,
    type = "http",
    facilitatorUrl = DEFAULT_FACILITATOR
  } = options;

  const params = new URLSearchParams();
  params.set("limit", limit.toString());
  params.set("offset", offset.toString());
  if (type) {
    params.set("type", type);
  }

  const url = `${facilitatorUrl}/discovery/resources?${params.toString()}`;

  try {
    const response = await fetch(url, {
      method: "GET",
      headers: {
        "Accept": "application/json"
      }
    });

    if (!response.ok) {
      console.error(`Discovery request failed with status ${response.status}`);
      return null;
    }

    const data = await response.json();
    return data as DiscoveryResponse;
  } catch (error) {
    console.error("Error querying discovery endpoint:", error instanceof Error ? error.message : error);
    return null;
  }
}

/**
 * Format payment amount for display
 */
function formatPayment(accept: PaymentOption): string {
  // Convert amount to human-readable format (assuming 6 decimals for USDC)
  const amount = parseInt(accept.amount, 10);
  const usdcAmount = amount / 1_000_000;
  
  // Determine network name
  const networkNames: Record<string, string> = {
    "eip155:8453": "Base",
    "eip155:84532": "Base Sepolia",
    "eip155:1": "Ethereum",
    "eip155:42161": "Arbitrum"
  };
  const networkName = networkNames[accept.network] || accept.network;
  
  return `$${usdcAmount.toFixed(4)} USDC on ${networkName}`;
}

/**
 * Print a discovered resource in human-readable format
 */
function printResource(resource: DiscoveredResource, index: number, verbose: boolean): void {
  console.log(`\n${index + 1}. ${resource.resource}`);
  console.log(`   Type: ${resource.type}`);
  console.log(`   x402 Version: ${resource.x402Version}`);
  console.log(`   Last Updated: ${new Date(resource.lastUpdated).toLocaleDateString()}`);
  
  if (resource.accepts.length > 0) {
    console.log(`   Payment Options:`);
    resource.accepts.forEach((accept, i) => {
      console.log(`     ${i + 1}. ${formatPayment(accept)}`);
      if (verbose) {
        console.log(`        Scheme: ${accept.scheme}`);
        console.log(`        Pay To: ${accept.payTo}`);
        console.log(`        Asset:  ${accept.asset}`);
      }
    });
  }
  
  if (resource.metadata) {
    if (resource.metadata.description) {
      console.log(`   Description: ${resource.metadata.description}`);
    }
    if (resource.metadata.mimeType) {
      console.log(`   MIME Type: ${resource.metadata.mimeType}`);
    }
    if (verbose && resource.metadata.input) {
      console.log(`   Input Schema: ${JSON.stringify(resource.metadata.input, null, 2)}`);
    }
    if (verbose && resource.metadata.output) {
      console.log(`   Output Schema: ${JSON.stringify(resource.metadata.output, null, 2)}`);
    }
  }
}

/**
 * Generate example fetch command for a resource
 */
function generateExample(resource: DiscoveredResource): string {
  // Extract method from metadata if available, default to GET
  const method = "GET";
  
  return `npx ts-node fetch-with-payment.ts \\
    --url "${resource.resource}" \\
    --method "${method}"`;
}

// CLI execution
async function main() {
  const args = process.argv.slice(2);
  
  const getArg = (name: string): string | undefined => {
    const index = args.indexOf(`--${name}`);
    return index !== -1 ? args[index + 1] : undefined;
  };

  const hasFlag = (name: string): boolean => args.includes(`--${name}`);

  const limit = parseInt(getArg("limit") || "20", 10);
  const offset = parseInt(getArg("offset") || "0", 10);
  const type = getArg("type") || "http";
  const facilitatorUrl = getArg("facilitator") || DEFAULT_FACILITATOR;
  const jsonOutput = hasFlag("json");
  const verbose = hasFlag("verbose");

  if (hasFlag("help") || hasFlag("h")) {
    console.log(`
x402 Bazaar Service Discovery
==============================

Query the x402 Bazaar to discover x402-compatible API endpoints.

Usage:
  npx ts-node discover-services.ts [options]

Options:
  --limit <number>       Number of results (default: 20, max: 100)
  --offset <number>      Pagination offset (default: 0)
  --type <string>        Resource type filter (default: "http")
  --facilitator <url>    Facilitator URL (default: ${DEFAULT_FACILITATOR})
  --json                 Output raw JSON
  --verbose              Show detailed schemas
  --help                 Show this help message

Facilitators:
  Default:  ${DEFAULT_FACILITATOR}
  CDP:      ${CDP_FACILITATOR}

Examples:
  # Discover first 20 services
  npx ts-node discover-services.ts

  # Get more results with pagination
  npx ts-node discover-services.ts --limit 50 --offset 0

  # Use CDP facilitator
  npx ts-node discover-services.ts --facilitator "${CDP_FACILITATOR}"

  # Output as JSON for programmatic use
  npx ts-node discover-services.ts --json
`);
    return;
  }

  if (!jsonOutput) {
    console.log("x402 Bazaar Service Discovery");
    console.log("==============================");
    console.log(`\nQuerying: ${facilitatorUrl}/discovery/resources`);
    console.log(`Filters: type=${type}, limit=${limit}, offset=${offset}\n`);
  }

  const result = await discoverServices({
    limit,
    offset,
    type,
    facilitatorUrl
  });

  if (!result) {
    console.error("\nFailed to query discovery endpoint.");
    console.error("Try using a different facilitator:");
    console.error(`  --facilitator "${CDP_FACILITATOR}"`);
    process.exit(1);
  }

  if (jsonOutput) {
    console.log(JSON.stringify(result, null, 2));
    return;
  }

  const { items, pagination } = result;

  if (items.length === 0) {
    console.log("No services found matching your criteria.");
    return;
  }

  console.log(`Found ${pagination.total} total services (showing ${items.length}):`);

  items.forEach((resource, index) => {
    printResource(resource, offset + index, verbose);
  });

  // Pagination info
  console.log("\n---");
  console.log(`Page: ${Math.floor(offset / limit) + 1} of ${Math.ceil(pagination.total / limit)}`);
  
  if (offset + limit < pagination.total) {
    console.log(`\nNext page: npx ts-node discover-services.ts --offset ${offset + limit} --limit ${limit}`);
  }

  // Example usage
  if (items.length > 0) {
    console.log("\nTo use a discovered service:");
    console.log("  1. Check wallet balance: npx ts-node check-balance.ts");
    console.log("  2. Fund wallet if needed: npx ts-node fund-wallet.ts");
    console.log(`  3. Call the service:\n     ${generateExample(items[0])}`);
  }

  console.log("\nMore info: https://docs.cdp.coinbase.com/x402/bazaar");
}

// Export for use as a module
export { discoverServices, DiscoverOptions, DiscoveryResponse, DiscoveredResource, PaymentOption };

// Run CLI if executed directly
main().catch(console.error);
```

### scripts/fetch-with-payment.ts

```typescript
#!/usr/bin/env npx ts-node

/**
 * fetch-with-payment.ts
 * 
 * Core x402 fetch wrapper that automatically handles payment flows
 * when APIs return 402 Payment Required responses.
 * 
 * Usage:
 *   npx ts-node fetch-with-payment.ts --url <target-url> --method <HTTP-method> [--body <json-body>] [--from <wallet-address>]
 * 
 * Environment:
 *   THIRDWEB_SECRET_KEY - Required thirdweb project secret key
 */

interface FetchWithPaymentOptions {
  url: string;
  method: string;
  body?: Record<string, unknown>;
  from?: string;
  maxValue?: string;
  asset?: string;
  chainId?: string;
}

interface FetchWithPaymentResult {
  success: boolean;
  status: number;
  data?: unknown;
  error?: string;
}

const THIRDWEB_API_BASE = "https://api.thirdweb.com";

async function fetchWithPayment(options: FetchWithPaymentOptions): Promise<FetchWithPaymentResult> {
  const secretKey = process.env.THIRDWEB_SECRET_KEY;
  
  if (!secretKey) {
    return {
      success: false,
      status: 401,
      error: "THIRDWEB_SECRET_KEY environment variable is not set"
    };
  }

  // Build query parameters
  const params = new URLSearchParams();
  params.set("url", options.url);
  params.set("method", options.method);
  
  if (options.from) {
    params.set("from", options.from);
  }
  if (options.maxValue) {
    params.set("maxValue", options.maxValue);
  }
  if (options.asset) {
    params.set("asset", options.asset);
  }
  if (options.chainId) {
    params.set("chainId", options.chainId);
  }

  const fetchUrl = `${THIRDWEB_API_BASE}/v1/payments/x402/fetch?${params.toString()}`;

  try {
    const response = await fetch(fetchUrl, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        "x-secret-key": secretKey
      },
      body: options.body ? JSON.stringify(options.body) : undefined
    });

    const data = await response.json().catch(() => null);

    if (!response.ok) {
      return {
        success: false,
        status: response.status,
        error: data?.message || `Request failed with status ${response.status}`,
        data
      };
    }

    return {
      success: true,
      status: response.status,
      data
    };
  } catch (error) {
    return {
      success: false,
      status: 500,
      error: error instanceof Error ? error.message : "Unknown error occurred"
    };
  }
}

// CLI execution
async function main() {
  const args = process.argv.slice(2);
  
  const getArg = (name: string): string | undefined => {
    const index = args.indexOf(`--${name}`);
    return index !== -1 ? args[index + 1] : undefined;
  };

  const url = getArg("url");
  const method = getArg("method") || "GET";
  const bodyStr = getArg("body");
  const from = getArg("from");
  const maxValue = getArg("maxValue");
  const asset = getArg("asset");
  const chainId = getArg("chainId");

  if (!url) {
    console.error("Usage: npx ts-node fetch-with-payment.ts --url <target-url> --method <HTTP-method> [--body <json>] [--from <wallet>]");
    console.error("\nRequired:");
    console.error("  --url      Target API URL to call");
    console.error("\nOptional:");
    console.error("  --method   HTTP method (default: GET)");
    console.error("  --body     JSON body to send");
    console.error("  --from     Wallet address for payment");
    console.error("  --maxValue Maximum payment in wei");
    console.error("  --asset    Payment token address");
    console.error("  --chainId  Chain ID (e.g., eip155:8453)");
    process.exit(1);
  }

  let body: Record<string, unknown> | undefined;
  if (bodyStr) {
    try {
      body = JSON.parse(bodyStr);
    } catch {
      console.error("Error: Invalid JSON body");
      process.exit(1);
    }
  }

  console.log(`Making x402 payment request to: ${url}`);
  console.log(`Method: ${method}`);
  if (from) console.log(`From wallet: ${from}`);
  
  const result = await fetchWithPayment({
    url,
    method,
    body,
    from,
    maxValue,
    asset,
    chainId
  });

  if (result.success) {
    console.log("\n✓ Request successful");
    console.log("Response:", JSON.stringify(result.data, null, 2));
  } else {
    console.error(`\n✗ Request failed (${result.status})`);
    console.error("Error:", result.error);
    if (result.data) {
      console.error("Details:", JSON.stringify(result.data, null, 2));
    }
    process.exit(1);
  }
}

// Export for use as a module
export { fetchWithPayment, FetchWithPaymentOptions, FetchWithPaymentResult };

// Run CLI if executed directly
main().catch(console.error);
```

### scripts/fund-wallet.ts

```typescript
#!/usr/bin/env npx ts-node

/**
 * fund-wallet.ts
 * 
 * Helper script to guide users through funding their x402 wallet.
 * Provides instructions and links for onramping fiat to crypto.
 * 
 * Usage:
 *   npx ts-node fund-wallet.ts <wallet-address> [--amount <usdc-amount>]
 */

interface OnrampProvider {
  name: string;
  url: string;
  description: string;
  supportedChains: string[];
  minAmount: number;
  fees: string;
}

const ONRAMP_PROVIDERS: OnrampProvider[] = [
  {
    name: "Coinbase",
    url: "https://www.coinbase.com/",
    description: "Major US exchange with direct bank transfers and card payments",
    supportedChains: ["Base", "Ethereum", "Arbitrum"],
    minAmount: 1,
    fees: "1.49% - 3.99% depending on payment method"
  },
  {
    name: "Moonpay",
    url: "https://www.moonpay.com/",
    description: "Fiat onramp with card and bank transfer support",
    supportedChains: ["Base", "Ethereum", "Arbitrum", "Polygon"],
    minAmount: 20,
    fees: "1% - 4.5% depending on payment method"
  },
  {
    name: "Transak",
    url: "https://transak.com/",
    description: "Global fiat onramp with wide payment method support",
    supportedChains: ["Base", "Ethereum", "Arbitrum", "Polygon"],
    minAmount: 15,
    fees: "1% - 5% depending on region"
  },
  {
    name: "thirdweb Pay",
    url: "https://thirdweb.com/pay",
    description: "Integrated crypto purchasing within thirdweb ecosystem",
    supportedChains: ["Base", "Ethereum", "Arbitrum", "170+ EVM chains"],
    minAmount: 1,
    fees: "Varies by provider"
  }
];

const CHAIN_INFO = {
  base: {
    name: "Base",
    chainId: "8453",
    usdc: "0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913",
    explorer: "https://basescan.org/address/",
    bridge: "https://bridge.base.org/"
  },
  arbitrum: {
    name: "Arbitrum",
    chainId: "42161",
    usdc: "0xaf88d065e77c8cC2239327C5EDb3A432268e5831",
    explorer: "https://arbiscan.io/address/",
    bridge: "https://bridge.arbitrum.io/"
  }
};

function generateFundingInstructions(address: string, amount: number = 10): void {
  console.log("╔════════════════════════════════════════════════════════════════╗");
  console.log("║           x402 Wallet Funding Guide                            ║");
  console.log("╚════════════════════════════════════════════════════════════════╝\n");

  console.log(`Wallet Address: ${address}`);
  console.log(`Recommended Amount: $${amount} USDC + ~$1 ETH for gas\n`);

  console.log("═══════════════════════════════════════════════════════════════════");
  console.log("OPTION 1: Direct USDC Transfer (Fastest)");
  console.log("═══════════════════════════════════════════════════════════════════\n");

  console.log("If you already have USDC, send it directly to your wallet:\n");
  console.log("  Network: Base (Chain ID: 8453)");
  console.log(`  Address: ${address}`);
  console.log(`  Amount:  ${amount} USDC`);
  console.log("\n  Also send ~0.005 ETH for gas fees\n");

  console.log("═══════════════════════════════════════════════════════════════════");
  console.log("OPTION 2: Fiat Onramp (Buy with Card/Bank)");
  console.log("═══════════════════════════════════════════════════════════════════\n");

  ONRAMP_PROVIDERS.forEach((provider, index) => {
    console.log(`${index + 1}. ${provider.name}`);
    console.log(`   ${provider.description}`);
    console.log(`   URL: ${provider.url}`);
    console.log(`   Chains: ${provider.supportedChains.join(", ")}`);
    console.log(`   Min: $${provider.minAmount} | Fees: ${provider.fees}`);
    console.log();
  });

  console.log("Steps:");
  console.log("  1. Visit one of the onramp providers above");
  console.log("  2. Select USDC on Base network");
  console.log(`  3. Enter your wallet address: ${address}`);
  console.log(`  4. Purchase at least $${amount} USDC`);
  console.log("  5. Also purchase ~$5 of ETH for gas fees\n");

  console.log("═══════════════════════════════════════════════════════════════════");
  console.log("OPTION 3: Bridge from Another Chain");
  console.log("═══════════════════════════════════════════════════════════════════\n");

  console.log("If you have USDC on Ethereum or another chain:\n");
  console.log("  Base Bridge: https://bridge.base.org/");
  console.log("  Stargate:    https://stargate.finance/");
  console.log("  Across:      https://across.to/\n");

  console.log("═══════════════════════════════════════════════════════════════════");
  console.log("VERIFICATION");
  console.log("═══════════════════════════════════════════════════════════════════\n");

  console.log("After funding, verify your balance:");
  console.log(`  npx ts-node check-balance.ts ${address}\n`);

  console.log("View on block explorer:");
  console.log(`  ${CHAIN_INFO.base.explorer}${address}\n`);

  console.log("═══════════════════════════════════════════════════════════════════");
  console.log("QUICK LINKS");
  console.log("═══════════════════════════════════════════════════════════════════\n");

  console.log(`Copy address: ${address}`);
  console.log(`Base Explorer: ${CHAIN_INFO.base.explorer}${address}`);
  console.log(`Bridge: ${CHAIN_INFO.base.bridge}`);
  console.log(`thirdweb Pay: https://thirdweb.com/pay\n`);
}

// CLI execution
async function main() {
  const args = process.argv.slice(2);
  
  const address = args.find(arg => arg.startsWith("0x"));
  const amountIndex = args.indexOf("--amount");
  const amount = amountIndex !== -1 ? parseFloat(args[amountIndex + 1]) : 10;

  if (!address) {
    console.error("Usage: npx ts-node fund-wallet.ts <wallet-address> [--amount <usdc-amount>]");
    console.error("\nOptions:");
    console.error("  --amount  Amount of USDC to recommend (default: 10)");
    console.error("\nExample:");
    console.error("  npx ts-node fund-wallet.ts 0x1234...5678 --amount 50");
    process.exit(1);
  }

  // Validate address format
  if (!address.match(/^0x[a-fA-F0-9]{40}$/)) {
    console.error("Error: Invalid Ethereum address format");
    process.exit(1);
  }

  generateFundingInstructions(address, amount);
}

// Export for use as a module
export { ONRAMP_PROVIDERS, CHAIN_INFO, generateFundingInstructions };

// Run CLI if executed directly
main().catch(console.error);
```

### scripts/list-services.ts

```typescript
#!/usr/bin/env npx ts-node

/**
 * list-services.ts
 * 
 * List x402-compatible services that support micropayments.
 * 
 * Usage:
 *   npx ts-node list-services.ts [--fetch]
 * 
 * Environment:
 *   THIRDWEB_SECRET_KEY - Required for --fetch option to query live services
 */

interface X402Service {
  name: string;
  description: string;
  endpoint: string;
  methods: string[];
  pricing: string;
  documentation: string;
  example?: {
    method: string;
    body?: Record<string, unknown>;
  };
}

// Known x402-compatible services
const KNOWN_SERVICES: X402Service[] = [
  {
    name: "Browserbase",
    description: "Cloud browser automation platform. Spin up headless browsers for web scraping, testing, and automation.",
    endpoint: "https://api.browserbase.com/v1/sessions",
    methods: ["POST", "GET", "DELETE"],
    pricing: "Pay-per-session, typically $0.01-0.05 per session",
    documentation: "https://docs.browserbase.com/integrations/x402/introduction",
    example: {
      method: "POST",
      body: {
        browserSettings: {
          viewport: { width: 1920, height: 1080 }
        }
      }
    }
  },
  {
    name: "Firecrawl",
    description: "Web scraping and search API. Extract structured data from websites with pay-per-search pricing.",
    endpoint: "https://api.firecrawl.dev/v1/search",
    methods: ["POST"],
    pricing: "Pay-per-search, pricing varies by query complexity",
    documentation: "https://docs.firecrawl.dev/x402/search",
    example: {
      method: "POST",
      body: {
        query: "AI agent frameworks",
        limit: 10
      }
    }
  },
  {
    name: "Firecrawl Scrape",
    description: "Single page scraping endpoint for extracting content from a specific URL.",
    endpoint: "https://api.firecrawl.dev/v1/scrape",
    methods: ["POST"],
    pricing: "Pay-per-scrape",
    documentation: "https://docs.firecrawl.dev/x402/scrape",
    example: {
      method: "POST",
      body: {
        url: "https://example.com",
        formats: ["markdown", "html"]
      }
    }
  }
];

async function fetchLiveServices(): Promise<X402Service[] | null> {
  const secretKey = process.env.THIRDWEB_SECRET_KEY;
  
  if (!secretKey) {
    console.warn("Warning: THIRDWEB_SECRET_KEY not set, cannot fetch live services");
    return null;
  }

  try {
    // Use thirdweb MCP to list payable services if available
    const response = await fetch(
      "https://api.thirdweb.com/mcp?tools=listPayableServices",
      {
        method: "GET",
        headers: {
          "x-secret-key": secretKey
        }
      }
    );

    if (response.ok) {
      const data = await response.json();
      // Parse MCP response if available
      return data.services || null;
    }
  } catch {
    // Fall back to static list
  }

  return null;
}

function printService(service: X402Service, index: number): void {
  console.log(`\n${index + 1}. ${service.name}`);
  console.log(`   ${service.description}`);
  console.log(`   Endpoint: ${service.endpoint}`);
  console.log(`   Methods:  ${service.methods.join(", ")}`);
  console.log(`   Pricing:  ${service.pricing}`);
  console.log(`   Docs:     ${service.documentation}`);
  
  if (service.example) {
    console.log(`   Example:`);
    console.log(`     npx ts-node fetch-with-payment.ts \\`);
    console.log(`       --url "${service.endpoint}" \\`);
    console.log(`       --method "${service.example.method}" \\`);
    if (service.example.body) {
      console.log(`       --body '${JSON.stringify(service.example.body)}'`);
    }
  }
}

// CLI execution
async function main() {
  const args = process.argv.slice(2);
  const shouldFetch = args.includes("--fetch");

  console.log("x402-Compatible Services");
  console.log("========================");
  console.log("\nThese services accept micropayments via the x402 protocol.");
  console.log("Use fetch-with-payment.ts to make paid API calls.\n");

  let services = KNOWN_SERVICES;

  if (shouldFetch) {
    console.log("Fetching live service list...");
    const liveServices = await fetchLiveServices();
    if (liveServices && liveServices.length > 0) {
      services = liveServices;
      console.log("Using live service data.\n");
    } else {
      console.log("Using cached service list.\n");
    }
  }

  services.forEach((service, index) => printService(service, index));

  console.log("\n---");
  console.log("To make a payment request:");
  console.log("  1. Ensure wallet is funded (check-balance.ts)");
  console.log("  2. Use fetch-with-payment.ts with the service endpoint");
  console.log("  3. The x402 protocol handles payment automatically");
  console.log("\nMore services: https://x402.org");
}

// Export for use as a module
export { KNOWN_SERVICES, X402Service, fetchLiveServices };

// Run CLI if executed directly
main().catch(console.error);
```

