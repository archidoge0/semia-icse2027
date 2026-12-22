---
name: mpc-accept-crypto-payments
description: Accept crypto payments on Solana via MoonPay Commerce (formerly Helio). Create Pay Links, generate checkout URLs, check transactions, and list supported currencies. Use when the user wants to accept crypto payments, create payment links, charge for products/services with crypto, or query payment transactions. Requires a MoonPay Commerce account with API key and secret.
metadata:
  openclaw:
    requires:
      bins:
        - jq
        - curl
      env:
        - HELIO_API_KEY
        - HELIO_API_SECRET
    credentials:
      storage: ~/.mpc/helio/config
      setup: bash scripts/setup.sh
      permissions: "600"
---

# MPC Accept Crypto Payments

Merchant-side skill for accepting crypto payments on Solana via MoonPay Commerce (formerly Helio).

## Setup

Run the setup script with your API credentials (wallet ID is fetched automatically):

```bash
bash scripts/setup.sh
```

You'll need:
- **API Key** — from https://app.hel.io → Settings → API Keys
- **API Secret** — from the same page (save it when generated)

The setup script will:
1. Validate your credentials against the API
2. Fetch your Solana wallets automatically
3. Select the PAYOUT wallet (or CONNECTED if no PAYOUT exists)
4. Save everything to `~/.mpc/helio/config`

If the user doesn't have an account, direct them to https://app.hel.io to sign up.

### Config Management
```bash
bash scripts/setup.sh status   # Show current config
bash scripts/setup.sh clear    # Remove saved credentials
```

## Quick Reference

Base URL: `https://api.hel.io/v1`

### List Supported Currencies (no auth needed)
```bash
curl -s https://api.hel.io/v1/currency | jq '.[].symbol'
```

### Create a Pay Link
```bash
curl -s -X POST "https://api.hel.io/v1/paylink/create/api-key?apiKey=$HELIO_API_KEY" \
  -H "Authorization: Bearer $HELIO_API_SECRET" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "My Payment",
    "template": "OTHER",
    "pricingCurrency": "<CURRENCY_ID>",
    "price": "<AMOUNT_IN_BASE_UNITS>",
    "features": {
      "canChangePrice": false,
      "canChangeQuantity": false,
      "canSwapTokens": true
    },
    "recipients": [{
      "currencyId": "<CURRENCY_ID>",
      "walletId": "<YOUR_WALLET_ID>"
    }]
  }'
```

**Defaults:** Currency is USDC (`6340313846e4f91b8abc519b`). Token swapping is enabled so payers can pay with any supported Solana token (auto-converted to USDC).

**Price format:** `price` is in base units (int64 string). For USDC (6 decimals): `"1000000"` = 1 USDC. For SOL (9 decimals): `"1000000000"` = 1 SOL.

### Create a Charge (Checkout URL)
```bash
curl -s -X POST "https://api.hel.io/v1/charge/api-key?apiKey=$HELIO_API_KEY" \
  -H "Authorization: Bearer $HELIO_API_SECRET" \
  -H "Content-Type: application/json" \
  -d '{"paymentRequestId": "<PAYLINK_ID>"}'
```
Returns `{ "id": "...", "pageUrl": "https://..." }` — share `pageUrl` with the payer.

### Check Transactions
```bash
curl -s "https://api.hel.io/v1/paylink/<PAYLINK_ID>/transactions?apiKey=$HELIO_API_KEY" \
  -H "Authorization: Bearer $HELIO_API_SECRET"
```

### Disable / Enable a Pay Link
```bash
curl -s -X PATCH "https://api.hel.io/v1/paylink/<PAYLINK_ID>/disable?apiKey=$HELIO_API_KEY&disabled=true" \
  -H "Authorization: Bearer $HELIO_API_SECRET"
```

## Helper Script

```bash
# Setup (run first)
bash scripts/setup.sh

# Operations
bash scripts/helio.sh currencies
bash scripts/helio.sh create-paylink "Coffee" 5.00 USDC
bash scripts/helio.sh charge <paylink-id>
bash scripts/helio.sh transactions <paylink-id>
bash scripts/helio.sh disable <paylink-id>
bash scripts/helio.sh enable <paylink-id>
```

## Templates

The `template` field controls Pay Link type:
- `OTHER` — generic payment
- `PRODUCT` — physical/digital product
- `INVOICE` — invoice
- `SUBSCRIPTION` — recurring (requires `subscriptionDetails`)
- `EVENT` — event ticket

## Credential Handling

When setting up credentials, run the setup script interactively:
```bash
bash scripts/setup.sh
```

The script prompts for credentials directly in the terminal — they are never stored in chat history or logs. Credentials are saved to `~/.mpc/helio/config` (mode 600).

## Advanced

- Full API schema details: see `references/api-reference.md`
- OpenAPI spec: https://api.hel.io/v1/docs-json
- Dashboard: https://app.hel.io
- Docs: https://docs.hel.io

## [Additional Markdown]

### CHANGELOG.md

# Changelog

## v0.3.0

### Security

- **Input sanitization for all user-supplied arguments in `helio.sh`**
  - Added `validate_input` function that rejects values containing shell metacharacters, URL-unsafe characters, and path traversal sequences (`..`)
  - Allowlist: `a-zA-Z0-9._@:/-` — covers Helio IDs, currency symbols, wallet addresses, and decimal amounts
  - Validated arguments: `symbol` (currency-id, create-paylink), `amount` (create-paylink), `paylink_id` (charge, transactions, disable, enable)
  - Mitigates URL path traversal and terminal output injection when arguments are interpolated into curl URLs and echo statements
  - Addresses code scanner findings from v0.2.0 review


### references/api-reference.md

# MoonPay Commerce API Reference

Base URL: `https://api.hel.io/v1`
OpenAPI: `https://api.hel.io/v1/docs-json`
Swagger UI: `https://api.hel.io/v1/docs`

## Authentication

Two credentials from the dashboard (Settings → API Keys):

| Credential | Where | How |
|---|---|---|
| API Key (public) | Query param | `?apiKey=<KEY>` |
| API Secret | Header | `Authorization: Bearer <SECRET>` |

## Endpoints

### Currencies

#### GET /v1/currency
List all supported currencies (no auth required).

Response: Array of Currency objects:
```json
{
  "id": "string",
  "symbol": "string",       // e.g. "USDC", "SOL"
  "name": "string",
  "mintAddress": "string",
  "decimals": 6,
  "blockchain": {
    "id": "string",
    "name": "string",
    "symbol": "SOL"          // SOL, ETH, POLYGON, BASE, BITCOIN, ARBITRUM, BSC
  },
  "type": "DIGITAL",        // FIAT or DIGITAL
  "isNative": false
}
```

### Pay Links

#### POST /v1/paylink/create/api-key
Create a new Pay Link. Auth required.

Request body (`CreatePaylinkWithApiDto`):
```json
{
  "name": "string",              // REQUIRED
  "pricingCurrency": "string",   // REQUIRED — currency ID from /v1/currency
  "template": "OTHER",           // REQUIRED — see templates below
  "price": "1000000",            // int64 string in base units
  "description": "string",
  "features": {                  // REQUIRED
    "canChangePrice": false,
    "canChangeQuantity": false,
    "requireEmail": false,
    "requireFullName": false,
    "isSubscription": false,
    "canSwapTokens": false,
    "canPayWithCard": false
  },
  "recipients": [{
    "currencyId": "string",      // currency ID
    "walletId": "string"         // wallet ID from your account
  }],
  "redirectUrl": "string",
  "maxTransactions": 0,          // 0 = unlimited
  "dynamic": false               // true = payer chooses amount
}
```

Templates: `PRODUCT`, `SUBSCRIPTION`, `PRE_SALE`, `INVOICE`, `EVENT`, `OTHER`, `BLINK`, `PAYLINK_V2`, `EMBEDDED_V2`

Response: `ShallowEnrichedPaylink` with `id` field = the paylink ID.

#### PATCH /v1/paylink/{id}/api-key
Update a Pay Link. Auth required. Body: `UpdatePaylinkWithApiDto` (same fields as create, all optional).

#### PATCH /v1/paylink/{id}/disable
Disable/enable a Pay Link. Query param: `disabled=true|false`. Auth required.

#### GET /v1/paylink/{id}/transactions
Get transactions for a Pay Link. Auth required.
Query params: `senderPK`, `from`, `to` (date range).

### Charges (Checkout URLs)

#### POST /v1/charge/api-key
Create a one-time charge/checkout page for a Pay Link. Auth required.

Request body:
```json
{
  "paymentRequestId": "string",  // REQUIRED — paylink ID
  "requestAmount": "string",     // optional override amount
  "expiresAt": "string",         // optional ISO date
  "successRedirectUrl": "string" // optional redirect after payment
}
```

Response:
```json
{
  "id": "string",
  "pageUrl": "https://..."       // checkout URL for the payer
}
```

### Transactions

#### GET /v1/transactions/{prId}/transactions
Get transactions by Pay Link ID. Auth required.

#### GET /v1/transactions/signature/{signature}
Get a transaction by its Solana signature. Auth required.

### Exports

#### GET /v1/export/payments
Export all transactions. Auth required.
Query params: `nrDays` (filter by recency), `publicKey` (filter by sender).

### Webhooks

#### POST /v1/webhook/paylink/transaction
Create a webhook for Pay Link transactions. Auth required.

Request body:
```json
{
  "paylinkId": "string",
  "targetUrl": "https://...",
  "events": ["CREATED"]           // CREATED = tx confirmed on-chain
}
```

## Price Format

Prices are `int64` strings in **base units** determined by the currency's `decimals`:

| Currency | Decimals | 1.00 unit = |
|---|---|---|
| USDC | 6 | `"1000000"` |
| SOL | 9 | `"1000000000"` |
| BONK | 5 | `"100000"` |

Formula: `base_units = amount × 10^decimals`


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "mavagio",
  "slug": "mpc-accept-crypto-payments",
  "displayName": "MoonPay Commerce (Helio) Accept Crypto Payments",
  "latest": {
    "version": "0.3.0",
    "publishedAt": 1770808163040,
    "commit": "https://github.com/openclaw/skills/commit/503362d1d07a768a2ed237db9b4fc179e789a310"
  },
  "history": [
    {
      "version": "0.0.1",
      "publishedAt": 1769635701274,
      "commit": "https://github.com/clawdbot/skills/commit/0556a1385dd871158b44b60cb06eeff05c4a4aed"
    }
  ]
}
```

### scripts/helio.sh

```shell
#!/usr/bin/env bash
# helio.sh — MoonPay Commerce (Helio) CLI helper
# Usage: bash helio.sh <command> [args...]
#
# Commands:
#   currencies                         List Solana currencies
#   currency-id <SYMBOL>               Get currency ID by symbol (e.g. USDC, SOL)
#   create-paylink <name> <amount> <symbol>  Create a Pay Link
#   charge <paylink-id>                Create checkout URL
#   transactions <paylink-id>          List transactions
#   disable <paylink-id>               Disable a Pay Link
#   enable <paylink-id>                Re-enable a Pay Link

set -euo pipefail

command -v jq &>/dev/null || { echo "❌ jq required. Install: brew install jq (macOS) or apt install jq (Linux)"; exit 1; }

BASE="https://api.hel.io/v1"
CONFIG_FILE="$HOME/.mpc/helio/config"

# Safe config loader — only parses whitelisted KEY="value" lines
load_config() {
  local cfg="$1"
  [[ -f "$cfg" ]] || return 1

  # Validate file ownership (must be current user)
  local file_owner
  if stat --version &>/dev/null 2>&1; then
    file_owner=$(stat -c '%u' "$cfg")  # GNU
  else
    file_owner=$(stat -f '%u' "$cfg")  # BSD/macOS
  fi
  if [[ "$file_owner" != "$(id -u)" ]]; then
    echo "WARNING: Config $cfg is not owned by you — skipping" >&2
    return 1
  fi

  # Reject world-readable or world-writable
  local perms
  if stat --version &>/dev/null 2>&1; then
    perms=$(stat -c '%a' "$cfg")  # GNU
  else
    perms=$(stat -f '%A' "$cfg")  # BSD/macOS
  fi
  local other="${perms: -1}"
  if [[ "$other" != "0" ]]; then
    echo "WARNING: Config $cfg has unsafe permissions ($perms) — skipping" >&2
    echo "  Fix with: chmod 600 $cfg" >&2
    return 1
  fi

  # Parse only whitelisted KEY="value" lines
  while IFS='=' read -r key value; do
    # Strip leading/trailing whitespace from key
    key="${key// /}"
    # Skip comments and blank lines
    [[ -z "$key" || "$key" == \#* ]] && continue
    # Strip surrounding quotes from value
    value="${value%\"}"
    value="${value#\"}"
    case "$key" in
      HELIO_API_KEY)       HELIO_API_KEY="$value" ;;
      HELIO_API_SECRET)    HELIO_API_SECRET="$value" ;;
      HELIO_WALLET_ID)     HELIO_WALLET_ID="$value" ;;
      HELIO_WALLET_PUBKEY) HELIO_WALLET_PUBKEY="$value" ;;
    esac
  done < "$cfg"
}

# Reject input containing shell metacharacters or URL traversal
validate_input() {
  local label="$1" value="$2"
  if [[ "$value" =~ [^a-zA-Z0-9._@:/-] ]]; then
    echo "ERROR: Invalid $label: contains unsafe characters" >&2
    exit 1
  fi
  if [[ "$value" == *..* ]]; then
    echo "ERROR: Invalid $label: path traversal not allowed" >&2
    exit 1
  fi
}

# Auto-load config if exists
load_config "$CONFIG_FILE" || true

# Check credentials
check_auth() {
  if [[ -z "${HELIO_API_KEY:-}" || -z "${HELIO_API_SECRET:-}" ]]; then
    echo "ERROR: Helio not configured. Run setup first:" >&2
    echo "  bash scripts/setup.sh" >&2
    exit 1
  fi
}

check_wallet() {
  if [[ -z "${HELIO_WALLET_ID:-}" ]]; then
    echo "ERROR: Wallet ID not configured. Run setup first:" >&2
    echo "  bash scripts/setup.sh" >&2
    exit 1
  fi
}

# Auth headers
auth_headers() {
  echo -H "Authorization: Bearer $HELIO_API_SECRET"
}

cmd="${1:-help}"
shift || true

case "$cmd" in
  currencies)
    echo "Fetching Solana currencies..."
    curl -s "$BASE/currency" | jq -r '.[] | select(.blockchain.symbol == "SOL") | "\(.symbol)\t\(.id)\tdecimals=\(.decimals)"' | sort
    ;;

  currency-id)
    symbol="${1:?Usage: helio.sh currency-id <SYMBOL>}"
    validate_input "symbol" "$symbol"
    curl -s "$BASE/currency" | jq -r --arg s "$symbol" '.[] | select(.symbol == $s and .blockchain.symbol == "SOL") | .id'
    ;;

  create-paylink)
    name="${1:?Usage: helio.sh create-paylink <name> <amount> <symbol>}"
    amount="${2:?Missing amount}"
    symbol="${3:-USDC}"
    validate_input "amount" "$amount"
    validate_input "symbol" "$symbol"
    check_auth
    check_wallet

    # Look up currency
    echo "Looking up currency $symbol..."
    currency_info=$(curl -s "$BASE/currency" | jq -r --arg s "$symbol" '[.[] | select(.symbol == $s and .blockchain.symbol == "SOL")][0]')

    if [[ "$currency_info" == "null" || -z "$currency_info" ]]; then
      echo "ERROR: Currency $symbol not found on Solana" >&2
      exit 1
    fi

    currency_id=$(echo "$currency_info" | jq -r '.id')
    decimals=$(echo "$currency_info" | jq -r '.decimals')

    # Convert human-readable amount to base units
    price=$(awk -v amt="$amount" -v dec="$decimals" 'BEGIN {
      p = 1; for (i = 0; i < dec; i++) p *= 10
      printf "%.0f", amt * p
    }')

    echo "Creating Pay Link: $name — $amount $symbol ($price base units, currency=$currency_id, swap=on)"

    result=$(curl -s -X POST "$BASE/paylink/create/api-key?apiKey=$HELIO_API_KEY" \
      -H "Authorization: Bearer $HELIO_API_SECRET" \
      -H "Content-Type: application/json" \
      -d "$(jq -n \
        --arg name "$name" \
        --arg price "$price" \
        --arg currId "$currency_id" \
        --arg walletId "$HELIO_WALLET_ID" \
        '{
          name: $name,
          template: "OTHER",
          pricingCurrency: $currId,
          price: $price,
          features: {
            canChangePrice: false,
            canChangeQuantity: false,
            canSwapTokens: true
          },
          recipients: [{
            currencyId: $currId,
            walletId: $walletId
          }]
        }'
      )")

    echo "$result" | jq .

    # Extract paylink ID if present
    plid=$(echo "$result" | jq -r '.id // empty')
    if [[ -n "$plid" ]]; then
      echo ""
      echo "Pay Link ID: $plid"
      echo "Checkout:    https://app.hel.io/pay/$plid"
    fi
    ;;

  charge)
    paylink_id="${1:?Usage: helio.sh charge <paylink-id>}"
    validate_input "paylink-id" "$paylink_id"
    check_auth

    echo "Creating charge for paylink $paylink_id..."
    result=$(curl -s -X POST "$BASE/charge/api-key?apiKey=$HELIO_API_KEY" \
      -H "Authorization: Bearer $HELIO_API_SECRET" \
      -H "Content-Type: application/json" \
      -d "$(jq -n --arg id "$paylink_id" '{paymentRequestId: $id}')")

    echo "$result" | jq .

    url=$(echo "$result" | jq -r '.pageUrl // empty')
    if [[ -n "$url" ]]; then
      echo ""
      echo "Checkout URL: $url"
    fi
    ;;

  transactions)
    paylink_id="${1:?Usage: helio.sh transactions <paylink-id>}"
    validate_input "paylink-id" "$paylink_id"
    check_auth

    echo "Fetching transactions for paylink $paylink_id..."
    curl -s "$BASE/paylink/$paylink_id/transactions?apiKey=$HELIO_API_KEY" \
      -H "Authorization: Bearer $HELIO_API_SECRET" | jq .
    ;;

  disable)
    paylink_id="${1:?Usage: helio.sh disable <paylink-id>}"
    validate_input "paylink-id" "$paylink_id"
    check_auth

    echo "Disabling paylink $paylink_id..."
    curl -s -X PATCH "$BASE/paylink/$paylink_id/disable?apiKey=$HELIO_API_KEY&disabled=true" \
      -H "Authorization: Bearer $HELIO_API_SECRET"
    echo "Done."
    ;;

  enable)
    paylink_id="${1:?Usage: helio.sh enable <paylink-id>}"
    validate_input "paylink-id" "$paylink_id"
    check_auth

    echo "Enabling paylink $paylink_id..."
    curl -s -X PATCH "$BASE/paylink/$paylink_id/disable?apiKey=$HELIO_API_KEY&disabled=false" \
      -H "Authorization: Bearer $HELIO_API_SECRET"
    echo "Done."
    ;;

  help|*)
    cat <<'EOF'
helio.sh — MoonPay Commerce (Helio) CLI helper

Commands:
  currencies                             List Solana currencies (no auth needed)
  currency-id <SYMBOL>                   Get currency ID for a symbol
  create-paylink <name> <amount> <symbol>  Create a Pay Link
  charge <paylink-id>                    Create a checkout URL for payers
  transactions <paylink-id>              List transactions for a Pay Link
  disable <paylink-id>                   Disable a Pay Link
  enable <paylink-id>                    Re-enable a Pay Link

Setup:
  bash scripts/setup.sh                  Configure API key + secret (auto-fetches wallet ID)
  bash scripts/setup.sh status           Show current config
  bash scripts/setup.sh clear            Remove saved credentials

Config is loaded from: ~/.mpc/helio/config
Get API credentials at: https://app.hel.io → Settings → API Keys
EOF
    ;;
esac
```

### scripts/setup.sh

```shell
#!/usr/bin/env bash
# setup.sh — Initialize Helio (MoonPay Commerce) credentials
# Fetches wallet ID automatically from API — no need to copy from dashboard.
#
# Usage:
#   bash setup.sh              Interactive setup
#   bash setup.sh status       Show current config
#   bash setup.sh clear        Remove saved credentials

set -euo pipefail

CONFIG_DIR="$HOME/.mpc/helio"
CONFIG_FILE="$CONFIG_DIR/config"
BASE="https://api.hel.io/v1"

die() { echo "❌ $1" >&2; exit 1; }
ok()  { echo "✅ $1"; }

# Safe config loader — only parses whitelisted KEY="value" lines
load_config() {
  local cfg="$1"
  [[ -f "$cfg" ]] || return 1

  # Validate file ownership (must be current user)
  local file_owner
  if stat --version &>/dev/null 2>&1; then
    file_owner=$(stat -c '%u' "$cfg")  # GNU
  else
    file_owner=$(stat -f '%u' "$cfg")  # BSD/macOS
  fi
  if [[ "$file_owner" != "$(id -u)" ]]; then
    echo "WARNING: Config $cfg is not owned by you — skipping" >&2
    return 1
  fi

  # Reject world-readable or world-writable
  local perms
  if stat --version &>/dev/null 2>&1; then
    perms=$(stat -c '%a' "$cfg")  # GNU
  else
    perms=$(stat -f '%A' "$cfg")  # BSD/macOS
  fi
  local other="${perms: -1}"
  if [[ "$other" != "0" ]]; then
    echo "WARNING: Config $cfg has unsafe permissions ($perms) — skipping" >&2
    echo "  Fix with: chmod 600 $cfg" >&2
    return 1
  fi

  # Parse only whitelisted KEY="value" lines
  while IFS='=' read -r key value; do
    # Strip leading/trailing whitespace from key
    key="${key// /}"
    # Skip comments and blank lines
    [[ -z "$key" || "$key" == \#* ]] && continue
    # Strip surrounding quotes from value
    value="${value%\"}"
    value="${value#\"}"
    case "$key" in
      HELIO_API_KEY)       HELIO_API_KEY="$value" ;;
      HELIO_API_SECRET)    HELIO_API_SECRET="$value" ;;
      HELIO_WALLET_ID)     HELIO_WALLET_ID="$value" ;;
      HELIO_WALLET_PUBKEY) HELIO_WALLET_PUBKEY="$value" ;;
    esac
  done < "$cfg"
}

cmd_status() {
    echo "=== Helio Configuration ==="
    if [[ -f "$CONFIG_FILE" ]]; then
        load_config "$CONFIG_FILE"
        echo "Config: $CONFIG_FILE"
        echo "API Key: ${HELIO_API_KEY:0:8}...${HELIO_API_KEY: -4}"
        echo "API Secret: ${HELIO_API_SECRET:0:8}...${HELIO_API_SECRET: -4}"
        echo "Wallet ID: $HELIO_WALLET_ID"
        if [[ -n "${HELIO_WALLET_PUBKEY:-}" ]]; then
            echo "Wallet Address: $HELIO_WALLET_PUBKEY"
        fi
    else
        echo "Not configured. Run: bash setup.sh"
    fi
}

cmd_clear() {
    if [[ -f "$CONFIG_FILE" ]]; then
        rm -f "$CONFIG_FILE"
        ok "Credentials cleared."
    else
        echo "No config to clear."
    fi
}

cmd_setup() {
    echo "=== Helio Setup ==="
    echo ""
    echo "Get your API credentials from: https://app.hel.io → Settings → API Keys"
    echo ""

    # Check if already configured
    if [[ -f "$CONFIG_FILE" ]]; then
        echo "⚠️  Existing config found. This will replace it."
        read -p "Continue? [y/N] " confirm
        [[ "$confirm" =~ ^[Yy] ]] || exit 0
        echo ""
    fi

    # Get API Key
    read -p "API Key: " api_key
    [[ -n "$api_key" ]] || die "API Key is required."

    # Get API Secret
    read -p "API Secret: " api_secret
    [[ -n "$api_secret" ]] || die "API Secret is required."

    echo ""
    echo "Fetching wallets from API..."

    # Fetch wallets
    response=$(curl -s -w "\n%{http_code}" "$BASE/wallet/all?apiKey=$api_key" \
        -H "Authorization: Bearer $api_secret")
    
    http_code=$(echo "$response" | tail -1)
    body=$(echo "$response" | sed '$d')

    if [[ "$http_code" != "200" ]]; then
        echo "Response: $body"
        die "API returned HTTP $http_code. Check your credentials."
    fi

    # Parse wallets — look for SOL PAYOUT wallet
    wallets=$(echo "$body" | jq -r '.[] | select(.blockchainEngineType == "SOL")')
    
    if [[ -z "$wallets" ]]; then
        die "No Solana wallets found. Add a wallet at https://app.hel.io → Settings → Wallets"
    fi

    # Prefer PAYOUT wallet, fallback to CONNECTED
    payout_wallet=$(echo "$body" | jq -r '[.[] | select(.blockchainEngineType == "SOL" and .walletCategory == "PAYOUT")][0]')
    connected_wallet=$(echo "$body" | jq -r '[.[] | select(.blockchainEngineType == "SOL" and .walletCategory == "CONNECTED")][0]')

    if [[ "$payout_wallet" != "null" && -n "$payout_wallet" ]]; then
        wallet="$payout_wallet"
        echo "Found SOL PAYOUT wallet"
    elif [[ "$connected_wallet" != "null" && -n "$connected_wallet" ]]; then
        wallet="$connected_wallet"
        echo "Found SOL CONNECTED wallet (no PAYOUT wallet found)"
    else
        die "No suitable Solana wallet found."
    fi

    wallet_id=$(echo "$wallet" | jq -r '.id')
    wallet_pubkey=$(echo "$wallet" | jq -r '.publicKey')
    wallet_name=$(echo "$wallet" | jq -r '.name // "unnamed"')
    wallet_category=$(echo "$wallet" | jq -r '.walletCategory')

    echo ""
    echo "Selected wallet:"
    echo "  ID: $wallet_id"
    echo "  Address: $wallet_pubkey"
    echo "  Name: $wallet_name"
    echo "  Type: $wallet_category"
    echo ""

    # If multiple SOL wallets, let user confirm
    wallet_count=$(echo "$body" | jq '[.[] | select(.blockchainEngineType == "SOL")] | length')
    if [[ "$wallet_count" -gt 1 ]]; then
        echo "ℹ️  Found $wallet_count Solana wallets. Using the one above."
        echo "   To use a different wallet, configure manually in $CONFIG_FILE"
    fi

    # Save config
    mkdir -p "$CONFIG_DIR"
    cat > "$CONFIG_FILE" <<EOF
# Helio (MoonPay Commerce) credentials
# Generated by setup.sh — $(date -u +"%Y-%m-%dT%H:%M:%SZ")

HELIO_API_KEY="$api_key"
HELIO_API_SECRET="$api_secret"
HELIO_WALLET_ID="$wallet_id"
HELIO_WALLET_PUBKEY="$wallet_pubkey"
EOF
    chmod 600 "$CONFIG_FILE"

    ok "Configuration saved to $CONFIG_FILE"
    echo ""
    echo "You can now use helio.sh commands:"
    echo "  bash scripts/helio.sh create-paylink \"Coffee\" 5.00 USDC"
    echo "  bash scripts/helio.sh charge <paylink-id>"
}

case "${1:-setup}" in
    setup)  cmd_setup ;;
    status) cmd_status ;;
    clear)  cmd_clear ;;
    *)
        echo "Usage: setup.sh [setup|status|clear]"
        echo ""
        echo "  setup   Configure API credentials (default)"
        echo "  status  Show current configuration"
        echo "  clear   Remove saved credentials"
        ;;
esac
```

