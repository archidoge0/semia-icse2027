---
name: apiosk-publish
displayName: Apiosk Publisher
version: 1.0.0
category: api
tags: [api, marketplace, monetization, web3]
author: Apiosk
requires:
  bins: [curl, jq]
security:
  level: benign
  no_curl_bash: true
---

# Apiosk Publisher

Publish and manage your own APIs on the Apiosk marketplace. Turn any HTTPS endpoint into a paid API and start earning from every request.

## Overview

**Apiosk Publisher** lets you:
- Register your API endpoint on the Apiosk gateway
- Set your own pricing ($0.0001 - $10.00 per request)
- Earn 90% of every paid request (first 100 devs get 95%)
- Manage your APIs (update pricing, endpoint, deactivate)
- Track requests and revenue in real-time

## Quick Start

### 1. Register Your API

```bash
./register-api.sh \
  --name "My Weather API" \
  --slug "my-weather-api" \
  --endpoint "https://my-api.com/v1" \
  --price 0.01 \
  --description "Real-time weather data for 200+ cities" \
  --category "data" \
  --wallet "0x742d35Cc6634C0532925a3b844Bc9e7595f0bEb"
```

**What happens:**
1. Gateway validates your endpoint (HTTPS only)
2. Performs a health check (HEAD/GET request)
3. If healthy, your API goes live immediately
4. Returns your gateway URL: `https://gateway.apiosk.com/my-weather-api`

### 2. Check Your APIs & Revenue

```bash
./my-apis.sh --wallet "0x742d35Cc6634C0532925a3b844Bc9e7595f0bEb"
```

**Output:**
```json
{
  "apis": [
    {
      "id": "uuid",
      "slug": "my-weather-api",
      "name": "My Weather API",
      "endpoint_url": "https://my-api.com/v1",
      "price_usd": 0.01,
      "active": true,
      "verified": true,
      "total_requests": 1523,
      "total_earned_usd": 13.71,
      "pending_withdrawal_usd": 13.71
    }
  ],
  "total_earnings_usd": 13.71
}
```

### 3. Update Your API

```bash
# Update price
./update-api.sh --slug "my-weather-api" --price 0.02 --wallet "0x..."

# Update endpoint
./update-api.sh --slug "my-weather-api" --endpoint "https://new-endpoint.com" --wallet "0x..."

# Deactivate
./update-api.sh --slug "my-weather-api" --active false --wallet "0x..."
```

### 4. Test Your API

```bash
./test-api.sh --slug "my-weather-api"
```

This makes a GET request through the gateway to verify it's working.

## Commands

### `register-api.sh`

Register a new API on the Apiosk marketplace.

**Usage:**
```bash
./register-api.sh [OPTIONS]
```

**Options:**
- `--name NAME` — Human-readable API name (required)
- `--slug SLUG` — URL-safe identifier (lowercase, alphanumeric, hyphens only) (required)
- `--endpoint URL` — Your API base URL (HTTPS required) (required)
- `--price USD` — Price per request in USD (0.0001 - 10.00) (required)
- `--description TEXT` — API description (required)
- `--category CATEGORY` — Category (default: "data")
- `--wallet ADDRESS` — Your Ethereum wallet address (required)

**Example:**
```bash
./register-api.sh \
  --name "Crypto Prices" \
  --slug "crypto-prices" \
  --endpoint "https://my-api.com" \
  --price 0.005 \
  --description "Real-time crypto prices" \
  --wallet "0x742d35Cc6634C0532925a3b844Bc9e7595f0bEb"
```

**Returns:**
```json
{
  "success": true,
  "api_id": "uuid",
  "slug": "crypto-prices",
  "gateway_url": "https://gateway.apiosk.com/crypto-prices",
  "status": "active",
  "verified": true,
  "health_check_passed": true,
  "message": "API registered and verified. It's live!"
}
```

### `my-apis.sh`

List all your registered APIs and revenue stats.

**Usage:**
```bash
./my-apis.sh --wallet "0x..."
```

**Returns:**
```json
{
  "apis": [...],
  "total_earnings_usd": 42.50
}
```

### `update-api.sh`

Update your API configuration.

**Usage:**
```bash
./update-api.sh --slug SLUG [OPTIONS]
```

**Options:**
- `--slug SLUG` — API slug to update (required)
- `--wallet ADDRESS` — Your wallet address (required)
- `--endpoint URL` — New endpoint URL (optional)
- `--price USD` — New price (optional)
- `--description TEXT` — New description (optional)
- `--active BOOL` — Active status (true/false) (optional)

**Example:**
```bash
./update-api.sh \
  --slug "my-weather-api" \
  --price 0.02 \
  --wallet "0x..."
```

### `test-api.sh`

Test your API through the gateway.

**Usage:**
```bash
./test-api.sh --slug SLUG [--path PATH] [--method METHOD]
```

**Options:**
- `--slug SLUG` — API slug to test (required)
- `--path PATH` — Path to test (default: "/")
- `--method METHOD` — HTTP method (default: "GET")

**Example:**
```bash
./test-api.sh --slug "my-weather-api" --path "/weather/london"
```

## How It Works

### Registration Flow

1. **Submit registration** → Gateway receives your API details
2. **Validation** → Checks slug uniqueness, HTTPS, price range, wallet format
3. **Health check** → Gateway performs HEAD/GET request to your endpoint
4. **Auto-approval** → If healthy, API is immediately active and verified
5. **Gateway URL** → Your API is now accessible at `gateway.apiosk.com/{slug}`

### Payment Flow

When someone calls your API:

1. **Request arrives** → User calls `gateway.apiosk.com/your-api/path`
2. **Payment verification** → Gateway checks x402 payment proof
3. **Proxy request** → Gateway forwards to your endpoint
4. **Revenue split** → 90% to you, 10% to Apiosk (95/5 for first 100 devs)
5. **Balance credit** → Your earnings are credited in real-time

### Revenue Tracking

- Every paid request is logged with commission split
- Revenue accumulates in your developer balance
- Check earnings anytime with `my-apis.sh`
- Withdraw feature coming soon

## Configuration

### Wallet Setup

Your wallet address is read from `~/.apiosk/wallet.txt` (same as `apiosk` skill).

If not set up yet:

```bash
echo "0x742d35Cc6634C0532925a3b844Bc9e7595f0bEb" > ~/.apiosk/wallet.txt
```

Or pass `--wallet` to every command.

### Endpoint Requirements

Your API endpoint must:
- ✅ Use HTTPS (HTTP is rejected)
- ✅ Respond to HEAD or GET requests (for health check)
- ✅ Return 2xx status code for health check
- ✅ Be publicly accessible

### Pricing Guidelines

- **Minimum:** $0.0001 per request
- **Maximum:** $10.00 per request
- **Recommended:** $0.001 - $0.05 for most APIs
- **High-value APIs:** $0.10 - $1.00 (AI models, premium data)

## Revenue Model

### Commission Split

| Tier | Developer Share | Apiosk Fee |
|------|----------------|------------|
| First 100 developers | 95% | 5% |
| Standard | 90% | 10% |

*Early adopters get better rates to kickstart the marketplace.*

### Example Earnings

If your API gets **1000 requests/day** at **$0.01/request**:

- **Gross revenue:** $10/day = $300/month
- **Your share (90%):** $9/day = $270/month
- **Apiosk fee (10%):** $1/day = $30/month

## Security

### Network Access

This skill communicates only with:
- `https://gateway.apiosk.com`

### Data Access

- **Reads:** `~/.apiosk/wallet.txt`
- **Writes:** None

### No Secrets

- No private keys accessed
- Wallet address is public information
- All communication over HTTPS

See [SECURITY.md](SECURITY.md) for full details.

## Troubleshooting

### Health Check Failed

**Problem:** Registration succeeds but API is marked inactive.

**Solutions:**
1. Ensure your endpoint returns 2xx status for HEAD/GET `/`
2. Check endpoint is publicly accessible (not localhost)
3. Verify SSL certificate is valid
4. Update endpoint after fixing: `./update-api.sh --slug your-api --endpoint https://...`

### Wallet Ownership Error

**Problem:** "Unauthorized: wallet address does not match API owner"

**Solution:** Ensure you're using the same wallet address that registered the API.

### Slug Already Taken

**Problem:** "API slug 'xyz' already registered"

**Solution:** Choose a different slug. Slugs are globally unique.

### Price Validation Error

**Problem:** "Price must be between 0.0001 and 10.00 USD"

**Solution:** Set a price within the allowed range.

## Examples

### Simple Data API

```bash
./register-api.sh \
  --name "US Zip Codes" \
  --slug "us-zip-codes" \
  --endpoint "https://api.example.com/v1" \
  --price 0.001 \
  --description "Lookup US zip code data" \
  --category "data" \
  --wallet "0x..."
```

### AI Model API

```bash
./register-api.sh \
  --name "Image Classifier" \
  --slug "image-classifier-v2" \
  --endpoint "https://ml.example.com/api" \
  --price 0.10 \
  --description "Classify images with 99% accuracy" \
  --category "ai" \
  --wallet "0x..."
```

### Weather API

```bash
./register-api.sh \
  --name "Global Weather" \
  --slug "global-weather" \
  --endpoint "https://weather.example.com" \
  --price 0.005 \
  --description "Real-time weather for any location" \
  --category "data" \
  --wallet "0x..."
```

## FAQ

### Q: Do I need to modify my existing API?

**A:** No! Just register your endpoint. Apiosk handles payment verification and proxies requests to your API.

### Q: How do I get paid?

**A:** Earnings accumulate in your developer balance. Withdrawal feature coming soon (direct to wallet).

### Q: Can I change my price after registration?

**A:** Yes, anytime with `./update-api.sh --price NEW_PRICE`.

### Q: What if my endpoint goes down?

**A:** Requests will fail. Users see error responses. Deactivate your API during maintenance: `./update-api.sh --active false`.

### Q: Can I register multiple APIs?

**A:** Yes! Register as many as you want with different slugs.

### Q: Is there a listing fee?

**A:** No. Registration is free. We only take commission on paid requests.

### Q: Do I need to run a blockchain node?

**A:** No. Payment settlement happens via Apiosk's x402 facilitator.

## Support

- **Docs:** https://apiosk.com/docs
- **Discord:** https://discord.gg/apiosk
- **Email:** hello@apiosk.com
- **GitHub:** https://github.com/apiosk

## License

MIT

---

Built with ❤️ by the Apiosk team

## [Additional Markdown]

### README.md

# Apiosk Publisher

Publish and manage your own APIs on the Apiosk marketplace. Register your API endpoint, set pricing, and start earning from every request.

## Quick Start

### 1. Register Your API

```bash
./register-api.sh \
  --name "My Weather API" \
  --slug "my-weather-api" \
  --endpoint "https://my-api.com/v1" \
  --price 0.01 \
  --description "Real-time weather data" \
  --wallet "0x742d35Cc6634C0532925a3b844Bc9e7595f0bEb"
```

### 2. Check Your APIs & Revenue

```bash
./my-apis.sh --wallet "0x742d35Cc6634C0532925a3b844Bc9e7595f0bEb"
```

### 3. Update Your API

```bash
./update-api.sh \
  --slug "my-weather-api" \
  --price 0.02 \
  --wallet "0x742d35Cc6634C0532925a3b844Bc9e7595f0bEb"
```

### 4. Test Your API Through the Gateway

```bash
./test-api.sh --slug "my-weather-api"
```

## Requirements

- **Wallet:** You need an Ethereum wallet address (same one used with `apiosk` skill)
- **HTTPS Endpoint:** Your API must be accessible over HTTPS
- **Health Check:** Gateway performs a health check (HEAD/GET request) during registration

## Revenue Split

- **Developer:** 90% (first 100 developers get 95%)
- **Apiosk:** 10% (5% for early adopters)

Earnings accumulate in your developer account and can be withdrawn anytime.

## Features

- ✅ **Auto-approval:** If health check passes, your API goes live immediately
- ✅ **No API keys:** Authentication by wallet address
- ✅ **Flexible pricing:** Set prices between $0.0001 and $10.00 per request
- ✅ **Real-time stats:** Track requests and revenue
- ✅ **Update anytime:** Change endpoint, price, or deactivate

## Security

- All endpoints must use HTTPS
- Wallet ownership verified for all operations
- No plaintext secrets in scripts
- Gateway validates all inputs

## Files

- `register-api.sh` — Register a new API
- `my-apis.sh` — List your APIs and revenue
- `update-api.sh` — Update price/endpoint/status
- `test-api.sh` — Test your API through the gateway
- `SKILL.md` — Full documentation

## Support

- Docs: https://apiosk.com/docs
- Discord: https://discord.gg/apiosk
- Email: hello@apiosk.com

### SECURITY.md

# Security Policy

## Overview

**apiosk-publish** is a skill for publishing APIs on the Apiosk marketplace. It has been designed with security as a top priority.

## Security Level: Benign

This skill is rated **Benign** on the ClawHub security scale.

### What This Means

- ✅ No arbitrary code execution
- ✅ No `curl | bash` patterns
- ✅ All external requests go to verified Apiosk infrastructure
- ✅ No plaintext secrets in scripts
- ✅ No write access outside `~/.apiosk/` directory
- ✅ All dependencies declared (`curl`, `jq`)

## Network Access

This skill communicates **only** with:
- `https://gateway.apiosk.com` — Apiosk gateway API

All communication uses HTTPS exclusively.

## Data Access

- **Reads:** `~/.apiosk/wallet.txt` (your wallet address, same as `apiosk` skill)
- **Writes:** None (skill stores no local data)

## Wallet Security

- Wallet address is read from `~/.apiosk/wallet.txt`
- No private keys are accessed or transmitted
- Wallet address is sent to Apiosk gateway for ownership verification only
- You retain full control of your wallet

## Required Binaries

- `curl` — HTTP requests
- `jq` — JSON parsing

These are standard Unix utilities and are **not** downloaded by this skill.

## API Endpoint Validation

When you register an API:
1. Gateway validates the endpoint URL is HTTPS
2. Performs a health check (HEAD/GET request)
3. Only approves if health check passes
4. Your endpoint URL is stored in the Apiosk database

**Important:** Ensure your API endpoint is secure and doesn't expose sensitive data.

## No Arbitrary Code Execution

- All scripts are simple shell scripts
- No `eval`, `source`, or dynamic code execution
- No external script downloads
- No dependency installations

## Reporting Security Issues

If you discover a security issue:

1. **DO NOT** open a public GitHub issue
2. Email: security@apiosk.com
3. We'll respond within 24 hours
4. Coordinated disclosure after fix

## Updates

This skill may receive security updates. Check the latest version on ClawHub.

---

**Last Updated:** 2026-02-15  
**Version:** 1.0.0


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "obcraft",
  "slug": "apiosk-publish",
  "displayName": "Apiosk Publish",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771170653506,
    "commit": "https://github.com/openclaw/skills/commit/30d52963939a3d64c5697ed24a99eb1e2fce1ff9"
  },
  "history": []
}
```

### clawhub.json

```json
{
  "name": "apiosk-publish",
  "displayName": "Apiosk Publisher",
  "version": "1.0.0",
  "description": "Publish and manage your own APIs on the Apiosk marketplace. Register your API endpoint, set pricing, and start earning from every request.",
  "category": "api",
  "tags": [
    "api",
    "marketplace",
    "monetization",
    "web3",
    "apiosk"
  ],
  "author": {
    "name": "Apiosk",
    "email": "hello@apiosk.com",
    "url": "https://apiosk.com"
  },
  "repository": {
    "type": "git",
    "url": "https://github.com/apiosk/apiosk-publish-skill"
  },
  "requires": {
    "bins": ["curl", "jq"]
  },
  "scripts": {
    "register-api": "./register-api.sh",
    "my-apis": "./my-apis.sh",
    "update-api": "./update-api.sh",
    "test-api": "./test-api.sh"
  },
  "security": {
    "level": "benign",
    "no_curl_bash": true,
    "requires_wallet": true,
    "data_access": [
      "~/.apiosk/"
    ],
    "network_access": [
      "gateway.apiosk.com"
    ]
  }
}
```

### my-apis.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# Apiosk Publisher - My APIs
# List your registered APIs and revenue stats

GATEWAY_URL="https://gateway.apiosk.com"
WALLET_FILE="$HOME/.apiosk/wallet.txt"

WALLET=""

# Parse arguments
while [[ $# -gt 0 ]]; do
  case $1 in
    --wallet)
      WALLET="$2"
      shift 2
      ;;
    --help)
      echo "Usage: $0 [OPTIONS]"
      echo ""
      echo "Options:"
      echo "  --wallet ADDRESS    Ethereum wallet address"
      echo "  --help              Show this help"
      exit 0
      ;;
    *)
      echo "Unknown option: $1"
      exit 1
      ;;
  esac
done

# Get wallet from file if not provided
if [[ -z "$WALLET" ]]; then
  if [[ -f "$WALLET_FILE" ]]; then
    WALLET=$(cat "$WALLET_FILE")
  else
    echo "Error: Wallet not found. Set up wallet:"
    echo "  echo \"0xYourAddress\" > $WALLET_FILE"
    echo "Or pass --wallet flag"
    exit 1
  fi
fi

# Validate wallet format
if [[ ! "$WALLET" =~ ^0x[a-fA-F0-9]{40}$ ]]; then
  echo "Error: Invalid wallet address format"
  exit 1
fi

echo "Fetching your APIs..."
echo ""

# Make request
RESPONSE=$(curl -s "$GATEWAY_URL/v1/apis/mine?wallet=$WALLET")

# Check if jq can parse response
if ! echo "$RESPONSE" | jq empty 2>/dev/null; then
  echo "Error: Invalid response from gateway"
  echo "$RESPONSE"
  exit 1
fi

# Count APIs
API_COUNT=$(echo "$RESPONSE" | jq '.apis | length')
TOTAL_EARNINGS=$(echo "$RESPONSE" | jq -r '.total_earnings_usd')

if [[ "$API_COUNT" -eq 0 ]]; then
  echo "No APIs registered yet."
  echo ""
  echo "Register your first API:"
  echo "  ./register-api.sh --help"
  exit 0
fi

echo "📊 Your APIs ($API_COUNT total)"
echo "💰 Total Earnings: \$$TOTAL_EARNINGS USD"
echo ""

# Display each API
echo "$RESPONSE" | jq -r '.apis[] | 
  "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n" +
  "🔹 \(.name) (\(.slug))\n" +
  "   Gateway: https://gateway.apiosk.com/\(.slug)\n" +
  "   Endpoint: \(.endpoint_url)\n" +
  "   Price: $\(.price_usd)/request\n" +
  "   Status: " + (if .active then "✅ Active" else "⏸  Inactive" end) + 
  " | " + (if .verified then "✓ Verified" else "⚠ Unverified" end) + "\n" +
  "   Requests: \(.total_requests)\n" +
  "   Earned: $\(.total_earned_usd) USD\n" +
  "   Pending: $\(.pending_withdrawal_usd) USD\n"'

echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "Update an API: ./update-api.sh --slug SLUG --help"
```

### package.json

```json
{
  "name": "apiosk-publish",
  "version": "1.0.0",
  "description": "Publish and manage your own APIs on the Apiosk marketplace",
  "main": "register-api.sh",
  "scripts": {
    "test": "echo \"No tests yet\" && exit 0"
  },
  "keywords": [
    "api",
    "marketplace",
    "monetization",
    "web3",
    "apiosk",
    "openclaw"
  ],
  "author": "Apiosk",
  "license": "MIT",
  "repository": {
    "type": "git",
    "url": "https://github.com/apiosk/apiosk-publish-skill"
  }
}
```

### register-api.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# Apiosk Publisher - Register API
# Register a new API on the Apiosk marketplace

GATEWAY_URL="https://gateway.apiosk.com"
WALLET_FILE="$HOME/.apiosk/wallet.txt"

# Default values
NAME=""
SLUG=""
ENDPOINT=""
PRICE=""
DESCRIPTION=""
CATEGORY="data"
WALLET=""

# Parse arguments
while [[ $# -gt 0 ]]; do
  case $1 in
    --name)
      NAME="$2"
      shift 2
      ;;
    --slug)
      SLUG="$2"
      shift 2
      ;;
    --endpoint)
      ENDPOINT="$2"
      shift 2
      ;;
    --price)
      PRICE="$2"
      shift 2
      ;;
    --description)
      DESCRIPTION="$2"
      shift 2
      ;;
    --category)
      CATEGORY="$2"
      shift 2
      ;;
    --wallet)
      WALLET="$2"
      shift 2
      ;;
    --help)
      echo "Usage: $0 [OPTIONS]"
      echo ""
      echo "Options:"
      echo "  --name NAME              API name (required)"
      echo "  --slug SLUG              URL-safe identifier (required)"
      echo "  --endpoint URL           API base URL (HTTPS required) (required)"
      echo "  --price USD              Price per request (0.0001-10.00) (required)"
      echo "  --description TEXT       API description (required)"
      echo "  --category CATEGORY      Category (default: data)"
      echo "  --wallet ADDRESS         Ethereum wallet address"
      echo "  --help                   Show this help"
      exit 0
      ;;
    *)
      echo "Unknown option: $1"
      exit 1
      ;;
  esac
done

# Get wallet from file if not provided
if [[ -z "$WALLET" ]]; then
  if [[ -f "$WALLET_FILE" ]]; then
    WALLET=$(cat "$WALLET_FILE")
  else
    echo "Error: Wallet not found. Set up wallet:"
    echo "  echo \"0xYourAddress\" > $WALLET_FILE"
    echo "Or pass --wallet flag"
    exit 1
  fi
fi

# Validate required fields
if [[ -z "$NAME" || -z "$SLUG" || -z "$ENDPOINT" || -z "$PRICE" || -z "$DESCRIPTION" ]]; then
  echo "Error: Missing required fields"
  echo "Run '$0 --help' for usage"
  exit 1
fi

# Validate HTTPS
if [[ ! "$ENDPOINT" =~ ^https:// ]]; then
  echo "Error: Endpoint must use HTTPS"
  exit 1
fi

# Validate wallet format
if [[ ! "$WALLET" =~ ^0x[a-fA-F0-9]{40}$ ]]; then
  echo "Error: Invalid wallet address format"
  exit 1
fi

# Build JSON payload
PAYLOAD=$(jq -n \
  --arg name "$NAME" \
  --arg slug "$SLUG" \
  --arg endpoint "$ENDPOINT" \
  --argjson price "$PRICE" \
  --arg description "$DESCRIPTION" \
  --arg category "$CATEGORY" \
  --arg wallet "$WALLET" \
  '{
    name: $name,
    slug: $slug,
    endpoint_url: $endpoint,
    price_usd: $price,
    description: $description,
    category: $category,
    owner_wallet: $wallet
  }')

echo "Registering API..."
echo "  Name: $NAME"
echo "  Slug: $SLUG"
echo "  Endpoint: $ENDPOINT"
echo "  Price: \$$PRICE/request"
echo "  Wallet: $WALLET"
echo ""

# Make request
RESPONSE=$(curl -s -X POST "$GATEWAY_URL/v1/apis/register" \
  -H "Content-Type: application/json" \
  -d "$PAYLOAD")

# Check if jq can parse response
if ! echo "$RESPONSE" | jq empty 2>/dev/null; then
  echo "Error: Invalid response from gateway"
  echo "$RESPONSE"
  exit 1
fi

# Extract success status
SUCCESS=$(echo "$RESPONSE" | jq -r '.success')

if [[ "$SUCCESS" == "true" ]]; then
  echo "✅ API registered successfully!"
  echo ""
  echo "Gateway URL: $(echo "$RESPONSE" | jq -r '.gateway_url')"
  echo "Status: $(echo "$RESPONSE" | jq -r '.status')"
  echo "Verified: $(echo "$RESPONSE" | jq -r '.verified')"
  echo ""
  echo "$(echo "$RESPONSE" | jq -r '.message')"
  echo ""
  echo "Other agents can now call your API:"
  echo "  curl $(echo "$RESPONSE" | jq -r '.gateway_url')"
else
  echo "❌ Registration failed"
  echo ""
  echo "$(echo "$RESPONSE" | jq -r '.message')"
  exit 1
fi
```

### test-api.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# Apiosk Publisher - Test API
# Test your API through the gateway

GATEWAY_URL="https://gateway.apiosk.com"

# Default values
SLUG=""
PATH_SUFFIX="/"
METHOD="GET"

# Parse arguments
while [[ $# -gt 0 ]]; do
  case $1 in
    --slug)
      SLUG="$2"
      shift 2
      ;;
    --path)
      PATH_SUFFIX="$2"
      shift 2
      ;;
    --method)
      METHOD="$2"
      shift 2
      ;;
    --help)
      echo "Usage: $0 --slug SLUG [OPTIONS]"
      echo ""
      echo "Options:"
      echo "  --slug SLUG       API slug to test (required)"
      echo "  --path PATH       Path to test (default: /)"
      echo "  --method METHOD   HTTP method (default: GET)"
      echo "  --help            Show this help"
      exit 0
      ;;
    *)
      echo "Unknown option: $1"
      exit 1
      ;;
  esac
done

# Validate required fields
if [[ -z "$SLUG" ]]; then
  echo "Error: --slug is required"
  echo "Run '$0 --help' for usage"
  exit 1
fi

# Build URL
URL="${GATEWAY_URL}/${SLUG}${PATH_SUFFIX}"

echo "Testing API..."
echo "  URL: $URL"
echo "  Method: $METHOD"
echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""

# Make request
if [[ "$METHOD" == "GET" ]]; then
  curl -i "$URL"
elif [[ "$METHOD" == "HEAD" ]]; then
  curl -I "$URL"
else
  curl -i -X "$METHOD" "$URL"
fi

echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "Note: Free test request (no payment required for health checks)"
echo "To test with payment, use the apiosk skill: ./call-api.sh"
```

### update-api.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# Apiosk Publisher - Update API
# Update your API configuration

GATEWAY_URL="https://gateway.apiosk.com"
WALLET_FILE="$HOME/.apiosk/wallet.txt"

# Default values
SLUG=""
WALLET=""
ENDPOINT=""
PRICE=""
DESCRIPTION=""
ACTIVE=""

# Parse arguments
while [[ $# -gt 0 ]]; do
  case $1 in
    --slug)
      SLUG="$2"
      shift 2
      ;;
    --wallet)
      WALLET="$2"
      shift 2
      ;;
    --endpoint)
      ENDPOINT="$2"
      shift 2
      ;;
    --price)
      PRICE="$2"
      shift 2
      ;;
    --description)
      DESCRIPTION="$2"
      shift 2
      ;;
    --active)
      ACTIVE="$2"
      shift 2
      ;;
    --help)
      echo "Usage: $0 --slug SLUG [OPTIONS]"
      echo ""
      echo "Options:"
      echo "  --slug SLUG              API slug to update (required)"
      echo "  --wallet ADDRESS         Ethereum wallet address"
      echo "  --endpoint URL           New endpoint URL (HTTPS required)"
      echo "  --price USD              New price per request (0.0001-10.00)"
      echo "  --description TEXT       New description"
      echo "  --active BOOL            Active status (true/false)"
      echo "  --help                   Show this help"
      exit 0
      ;;
    *)
      echo "Unknown option: $1"
      exit 1
      ;;
  esac
done

# Validate required fields
if [[ -z "$SLUG" ]]; then
  echo "Error: --slug is required"
  echo "Run '$0 --help' for usage"
  exit 1
fi

# Get wallet from file if not provided
if [[ -z "$WALLET" ]]; then
  if [[ -f "$WALLET_FILE" ]]; then
    WALLET=$(cat "$WALLET_FILE")
  else
    echo "Error: Wallet not found. Set up wallet:"
    echo "  echo \"0xYourAddress\" > $WALLET_FILE"
    echo "Or pass --wallet flag"
    exit 1
  fi
fi

# Validate wallet format
if [[ ! "$WALLET" =~ ^0x[a-fA-F0-9]{40}$ ]]; then
  echo "Error: Invalid wallet address format"
  exit 1
fi

# Validate HTTPS if endpoint provided
if [[ -n "$ENDPOINT" && ! "$ENDPOINT" =~ ^https:// ]]; then
  echo "Error: Endpoint must use HTTPS"
  exit 1
fi

# Build JSON payload (only include fields that were provided)
PAYLOAD_ARGS=("--arg" "wallet" "$WALLET")
JQ_FIELDS="{ owner_wallet: \$wallet"

if [[ -n "$ENDPOINT" ]]; then
  PAYLOAD_ARGS+=("--arg" "endpoint" "$ENDPOINT")
  JQ_FIELDS+=", endpoint_url: \$endpoint"
fi

if [[ -n "$PRICE" ]]; then
  PAYLOAD_ARGS+=("--argjson" "price" "$PRICE")
  JQ_FIELDS+=", price_usd: \$price"
fi

if [[ -n "$DESCRIPTION" ]]; then
  PAYLOAD_ARGS+=("--arg" "description" "$DESCRIPTION")
  JQ_FIELDS+=", description: \$description"
fi

if [[ -n "$ACTIVE" ]]; then
  ACTIVE_BOOL="false"
  if [[ "$ACTIVE" == "true" || "$ACTIVE" == "1" ]]; then
    ACTIVE_BOOL="true"
  fi
  PAYLOAD_ARGS+=("--argjson" "active" "$ACTIVE_BOOL")
  JQ_FIELDS+=", active: \$active"
fi

JQ_FIELDS+=" }"

PAYLOAD=$(jq -n "${PAYLOAD_ARGS[@]}" "$JQ_FIELDS")

echo "Updating API '$SLUG'..."
echo ""

# Make request
RESPONSE=$(curl -s -X POST "$GATEWAY_URL/v1/apis/$SLUG" \
  -H "Content-Type: application/json" \
  -d "$PAYLOAD")

# Check if jq can parse response
if ! echo "$RESPONSE" | jq empty 2>/dev/null; then
  echo "Error: Invalid response from gateway"
  echo "$RESPONSE"
  exit 1
fi

# Extract success status
SUCCESS=$(echo "$RESPONSE" | jq -r '.success')

if [[ "$SUCCESS" == "true" ]]; then
  echo "✅ API updated successfully!"
  echo ""
  echo "$(echo "$RESPONSE" | jq -r '.message')"
else
  echo "❌ Update failed"
  echo ""
  echo "$(echo "$RESPONSE" | jq -r '.message')"
  exit 1
fi
```

