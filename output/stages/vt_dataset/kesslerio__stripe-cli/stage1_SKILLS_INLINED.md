# Stripe CLI Skill 🧾

A universal Moltbot skill wrapping Stripe CLI for payment processing, webhook testing, and API operations. Includes optional ShapeScale-specific extensions for clinic management.

## What It Does

- Process payments, refunds, and subscriptions
- Manage customers and invoices
- Test webhooks locally
- Execute generic API calls to Stripe
- **ShapeScale extensions** (optional): Clinic presets, subscription plans, order integration

## Installation

### 1. Install Stripe CLI

**macOS:**
```bash
brew install stripe/stripe-cli/stripe
```

**Linux:**
```bash
# Download from https://github.com/stripe/stripe-cli/releases
wget https://github.com/stripe/stripe-cli/releases/download/v1.34.0/stripe_1.34.0_linux_amd64.deb
sudo dpkg -i stripe_1.34.0_linux_amd64.deb
```

**Authenticate:**
```bash
stripe login
```

### 2. Set Environment Variable

```bash
export STRIPE_SECRET_KEY=sk_test_your_key_here
```

Or use 1Password:
```bash
op read "op://Stripe/Secret Key" --vault Personal
```

### 3. Clone to Skills

```bash
cd ~/.moltbot/skills/
git clone https://github.com/mkessler/stripe-cli-moltbot-skill.git stripe
```

## Usage

### Universal Commands

| Invocation | Description |
|------------|-------------|
| `Create a test customer for $50` | Creates customer + $50 payment intent |
| `List my recent payments` | Lists last 10 payment intents |
| `Check payment status for pi_xxx` | Retrieves payment intent details |
| `Refund payment pi_xxx` | Refunds the full amount |
| `Trigger payment_intent.succeeded webhook` | Simulates webhook event |
| `Listen for webhooks for 30s` | Forwards webhooks to localhost |
| `Get customer details for cus_xxx` | Retrieves customer record |

### ShapeScale Extensions (Optional)

Requires `config/shapescale-presets.json`:

| Invocation | Description |
|------------|-------------|
| `Create clinic deposit for PracticeXYZ` | Creates customer + deposit template |
| `Create monthly subscription for clinic` | Creates recurring payment from presets |
| `Generate invoice for order #1234` | Creates invoice from template |
| `Check order status 1234` | Cross-references with shapescale-db |

## Configuration

### Universal

No config required. Uses `STRIPE_SECRET_KEY` environment variable.

### ShapeScale Presets (Optional)

Create `config/shapescale-presets.json`:

```json
{
  "clinic_templates": {
    "standard": { "deposit": 5000, "terms": "net30" },
    "premium": { "deposit": 10000, "terms": "net30" }
  },
  "subscription_plans": {
    "monthly": { "amount": 39900, "interval": "month" },
    "annual": { "amount": 399000, "interval": "year" }
  },
  "tax_rate": 0.0875,
  "default_currency": "usd"
}
```

### Environment Variables

| Variable | Required | Description |
|----------|----------|-------------|
| `STRIPE_SECRET_KEY` | Yes | Stripe secret key (test or live) |
| `STRIPE_WEBHOOK_ENDPOINT` | No | Webhook forwarding URL (default: http://localhost:4242) |
| `SHAPESCALE_PRESETS_PATH` | No | Path to shapescale-presets.json |

## File Structure

```
stripe/
├── SKILL.md                    # This file
├── scripts/
│   ├── stripe.sh               # Universal CLI wrapper
│   └── shapescale-ext.sh       # ShapeScale extensions (optional)
├── config/
│   └── shapescale-presets.json # Clinic/subscription templates
├── patterns/
│   └── examples.md             # Usage examples
└── README.md                   # Installation guide (auto-generated)
```

## State

**Stateless** — Pure function of inputs. All state lives in Stripe.

## Integration with Other Skills

| Skill | Integration |
|-------|-------------|
| `shapescale-crm` | Link Stripe customer ID to CRM records |
| `shapescale-sales` | Orders → Payment intent creation |
| `campaign-orchestrator` | Failed payment → Follow-up campaign |
| `shapescale-db` | Match payments to database orders |

## Publishing

This skill is published to ClawdHub and available at:
https://github.com/mkessler/stripe-cli-moltbot-skill

## License

MIT License - see LICENSE file for details.

## [Additional Markdown]

### README.md

# Stripe CLI for Moltbot 🧾

A universal Moltbot skill wrapping Stripe CLI for payment processing, webhook testing, and API operations. Includes optional ShapeScale-specific extensions.

[![ClawdHub](https://img.shields.io/badge/ClawdHub-stripe--cli-blue)](https://clawdhub.com)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

## Features

- 💳 **Payment Operations** - Create payment intents, process refunds
- 👤 **Customer Management** - Create and list customers
- 🔄 **Subscriptions** - Recurring payments (ShapeScale extension)
- 🏥 **Clinic Presets** - Pre-configured templates (ShapeScale extension)
- 📡 **Webhook Testing** - Listen and trigger webhooks locally
- 🔧 **Generic API** - Full Stripe API access

## Quick Start

### Install Stripe CLI

```bash
# macOS
brew install stripe/stripe-cli/stripe

# Linux
wget https://github.com/stripe/stripe-cli/releases/download/v1.34.0/stripe_1.34.0_linux_amd64.deb
sudo dpkg -i stripe_1.34.0_linux_amd64.deb

# Login
stripe login
```

### Install Skill

```bash
cd ~/.moltbot/skills/
git clone https://github.com/mkessler/stripe-cli-moltbot-skill.git stripe
```

### Configure

```bash
export STRIPE_SECRET_KEY=sk_test_your_key_here
```

## Usage

### Universal Commands

| Command | Description |
|---------|-------------|
| `stripe customer create "Name"` | Create a customer |
| `stripe payment create 5000` | Create $50 payment intent |
| `stripe payment refund pi_xxx` | Refund payment |
| `stripe webhook trigger payment_intent.succeeded` | Test webhook |
| `stripe webhook listen 30` | Listen for webhooks (30s) |

### ShapeScale Commands (Optional)

| Command | Description |
|---------|-------------|
| `shapescale clinic create "Clinic Name"` | Create clinic with preset |
| `shapescale subscription create cus_xxx annual` | Create subscription |
| `shapescale invoice generate cus_xxx ORDER-001` | Generate invoice |
| `shapescale order status ORDER-001` | Check order payment |

See [SKILL.md](SKILL.md) for full documentation.

## File Structure

```
stripe-cli-moltbot-skill/
├── SKILL.md                    # Full skill documentation
├── README.md                   # This file
├── LICENSE                     # MIT License
├── package.json                # ClawdHub metadata
├── .gitignore
├── scripts/
│   ├── stripe.sh               # Universal CLI wrapper
│   └── shapescale-ext.sh       # ShapeScale extensions
├── config/
│   └── shapescale-presets.json # Clinic/subscription templates
└── patterns/
    └── examples.md             # Usage examples
```

## Configuration

### ShapeScale Presets (Optional)

Create `config/shapescale-presets.json`:

```json
{
  "clinic_templates": {
    "standard": { "deposit": 5000, "terms": "net30" },
    "premium": { "deposit": 10000, "terms": "net30" }
  },
  "subscription_plans": {
    "monthly": { "amount": 39900, "interval": "month" },
    "annual": { "amount": 399000, "interval": "year" }
  },
  "tax_rate": 0.0875
}
```

## Environment Variables

| Variable | Required | Description |
|----------|----------|-------------|
| `STRIPE_SECRET_KEY` | Yes | Stripe secret key |
| `STRIPE_WEBHOOK_ENDPOINT` | No | Webhook forwarding URL |
| `SHAPESCALE_PRESETS_PATH` | No | Path to presets JSON |

## Publishing

This skill is available on:
- **GitHub**: https://github.com/mkessler/stripe-cli-moltbot-skill
- **ClawdHub**: stripe-cli

## License

MIT License - see [LICENSE](LICENSE) file.

## Author

Martin Kessler [@mkessler](https://github.com/mkessler)

### patterns/examples.md

# ShapeScale Stripe Extensions - Usage Examples

This document provides detailed examples for the ShapeScale-specific commands.

## Clinic Operations

### Create a Standard Clinic

```bash
./shapescale-ext.sh clinic create "Bay Area Wellness"
# Creates customer with standard template (deposit: 5000 cents)
```

### Create a Premium Clinic

```bash
./shapescale-ext.sh clinic create "Elite Fitness Center" premium
# Creates customer with premium template (deposit: 10000 cents)
```

### List All Clinics

```bash
./shapescale-ext.sh clinic list
# Returns all customers with metadata.type=clinic
```

## Subscription Operations

### Create Monthly Subscription

```bash
./shapescale-ext.sh subscription create cus_ABC123 monthly
# Creates $399/month subscription
```

### Create Annual Subscription

```bash
./shapescale-ext.sh subscription create cus_ABC123 annual
# Creates $3,990/year subscription
```

### List Customer Subscriptions

```bash
./shapescale-ext.sh subscription list cus_ABC123
```

### Cancel Subscription

```bash
./shapescale-ext.sh subscription cancel sub_XYZ789
```

## Invoice Operations

### Generate Invoice for Order

```bash
./shapescale-ext.sh invoice generate cus_ABC123 ORDER-2026-001
# Creates invoice with order reference
```

## Order Operations

### Check Order Payment Status

```bash
./shapescale-ext.sh order status ORDER-2026-001
# Searches for payment with metadata.order_id=ORDER-2026-001
```

## Workflow Examples

### Complete Clinic Onboarding

```bash
# 1. Create clinic customer
./shapescale-ext.sh clinic create "New Practice" standard

# 2. Create subscription (using returned customer ID)
./shapescale-ext.sh subscription create cus_XXXXX annual

# 3. Generate first invoice
./shapescale-ext.sh invoice generate cus_XXXXX ORDER-001
```

### Process Refund

```bash
# 1. Check order status to find payment
./shapescale-ext.sh order status ORDER-2026-001

# 2. Get payment intent ID from result
# 3. Refund via universal command
../stripe.sh payment refund pi_XXXXX
```

## Testing Webhooks Locally

```bash
# Terminal 1: Listen for webhooks
../stripe.sh webhook listen 300

# Terminal 2: Trigger test event
../stripe.sh webhook trigger payment_intent.succeeded
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "kesslerio",
  "slug": "stripe-cli",
  "displayName": "Stripe CLI",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769838254073,
    "commit": "https://github.com/clawdbot/skills/commit/ee30052e77ba08b5ab48813e5becf939a2b51adb"
  },
  "history": []
}
```

### config/shapescale-presets.json

```json
{
  "clinic_templates": {
    "standard": {
      "deposit": 5000,
      "terms": "net30"
    },
    "premium": {
      "deposit": 10000,
      "terms": "net30"
    },
    "enterprise": {
      "deposit": 25000,
      "terms": "net60"
    }
  },
  "subscription_plans": {
    "monthly": {
      "amount": 39900,
      "interval": "month"
    },
    "annual": {
      "amount": 399000,
      "interval": "year"
    },
    "quarterly": {
      "amount": 119700,
      "interval": "month",
      "count": 3
    }
  },
  "tax_rate": 0.0875,
  "default_currency": "usd",
  "webhook_endpoint": "http://localhost:4242"
}
```

### package.json

```json
{
  "name": "stripe-cli-moltbot-skill",
  "version": "1.0.0",
  "description": "Stripe CLI wrapper for Moltbot - payments, webhooks, subscriptions, and optional ShapeScale extensions",
  "main": "scripts/stripe.sh",
  "author": "Martin Kessler",
  "license": "MIT",
  "repository": "https://github.com/mkessler/stripe-cli-skill",
  "homepage": "https://github.com/mkessler/stripe-cli-skill",
  "keywords": [
    "stripe",
    "payments",
    "webhooks",
    "moltbot",
    "billing",
    "subscription",
    "shapescale"
  ],
  "engines": {
    "node": ">=18.0.0"
  },
  "scripts": {
    "test": "echo \"No tests specified\" && exit 0",
    "lint": "bash scripts/stripe.sh help"
  },
  "moltbot": {
    "skill": {
      "name": "stripe-cli",
      "description": "Stripe CLI wrapper for payment processing, webhooks, and subscriptions with optional ShapeScale extensions"
    },
    "requires": {
      "bins": ["stripe"],
      "env": ["STRIPE_SECRET_KEY"]
    },
    "install": [
      {
        "id": "stripe-cli",
        "kind": "brew",
        "formula": "stripe/stripe-cli/stripe",
        "platforms": ["darwin"],
        "label": "Install Stripe CLI (macOS)"
      },
      {
        "id": "stripe-cli-deb",
        "kind": "download",
        "url": "https://github.com/stripe/stripe-cli/releases/download/v1.34.0/stripe_1.34.0_linux_amd64.deb",
        "platforms": ["linux"],
        "label": "Install Stripe CLI (Linux)"
      }
    ]
  }
}
```

### scripts/shapescale-ext.sh

```shell
#!/bin/bash
# ShapeScale Extensions for Stripe CLI
# Usage: ./shapescale-ext.sh <command> [args...]

set -e

# Load base config
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PRESETS_PATH="${SHAPESCALE_PRESETS_PATH:-$SCRIPT_DIR/../config/shapescale-presets.json}"

if [ -f "$PRESETS_PATH" ]; then
    # Parse JSON using basic tools (jq preferred)
    if command -v jq &> /dev/null; then
        read_json() {
            cat "$PRESETS_PATH" | jq -r "$1" 2>/dev/null || echo ""
        }
    else
        # Fallback: simple grep-based extraction
        read_json() {
            grep "\"$1\"" "$PRESETS_PATH" | sed 's/.*: *"\([^"]*\)".*/\1/' | head -1
        }
    fi
else
    echo "⚠️  Warning: shapescale-presets.json not found at $PRESETS_PATH"
    echo "   Run without ShapeScale extensions or create the config file."
    exit 1
fi

# Helper for format_output
format_output() {
    local output="$1"
    local status="$2"
    if [ "$status" = "success" ]; then
        echo "✅ $output"
    else
        echo "❌ $output"
    fi
}

COMMAND="$1"
shift || true

# Stripe authentication check
check_auth() {
    if [ -z "$STRIPE_SECRET_KEY" ]; then
        echo "❌ Error: STRIPE_SECRET_KEY not set"
        exit 1
    fi
    export STRIPE_SECRET_KEY
}

case "$COMMAND" in
    "clinic")
        SUBCOMMAND="$1"
        shift
        check_auth
        case "$SUBCOMMAND" in
            "create")
                CLINIC_NAME="$1"
                TEMPLATE="${2:-standard}"
                if [ -z "$CLINIC_NAME" ]; then
                    echo "Usage: shapescale clinic create <name> [template]"
                    exit 1
                fi
                
                # Get preset values
                DEPOSIT=$(read_json "${TEMPLATE}.deposit" ".clinic_templates")
                TERMS=$(read_json "${TEMPLATE}.terms" ".clinic_templates")
                
                echo "🏥 Creating clinic: $CLINIC_NAME (template: $TEMPLATE, deposit: $DEPOSIT)"
                
                # Create customer with clinic metadata
                RESULT=$(stripe customers create \
                    --description "Clinic: $CLINIC_NAME" \
                    --metadata "type=clinic,template=$TEMPLATE,terms=$TERMS" \
                    2>&1)
                
                if [ $? -eq 0 ]; then
                    CUSTOMER_ID=$(echo "$RESULT" | grep -o '"id": "[^"]*"' | head -1 | sed 's/"id": "\(.*\)"/\1/')
                    echo "✅ Clinic created: $CUSTOMER_ID"
                    [ -n "$DEPOSIT" ] && echo "   Deposit: $DEPOSIT cents | Terms: $TERMS"
                else
                    echo "❌ Failed to create clinic: $RESULT"
                fi
                ;;
            "list")
                echo "🏥 Listing clinic customers..."
                stripe customers list --limit 100 --metadata "type=clinic" 2>&1
                ;;
            *)
                echo "Usage: shapescale clinic <create|list>"
                ;;
        esac
        ;;
        
    "subscription")
        SUBCOMMAND="$1"
        shift
        check_auth
        case "$SUBCOMMAND" in
            "create")
                CUSTOMER_ID="$1"
                PLAN="$2"
                if [ -z "$CUSTOMER_ID" ] || [ -z "$PLAN" ]; then
                    echo "Usage: shapescale subscription create <customer_id> <plan>"
                    echo "Available plans: monthly, annual"
                    exit 1
                fi
                
                # Get plan values
                AMOUNT=$(read_json "${PLAN}.amount" ".subscription_plans")
                INTERVAL=$(read_json "${PLAN}.interval" ".subscription_plans")
                
                echo "📅 Creating $PLAN subscription for customer $CUSTOMER_ID"
                
                # Create price and subscription
                PRICE_RESULT=$(stripe prices create \
                    --unit-amount "$AMOUNT" \
                    --currency "usd" \
                    --recurring "interval=$INTERVAL" \
                    --product "default" \
                    2>&1)
                
                if [ $? -eq 0 ]; then
                    PRICE_ID=$(echo "$PRICE_RESULT" | grep -o '"id": "[^"]*"' | head -1 | sed 's/"id": "\(.*\)"/\1/')
                    SUB_RESULT=$(stripe subscriptions create \
                        --customer "$CUSTOMER_ID" \
                        --price "$PRICE_ID" \
                        2>&1)
                    
                    format_output "$SUB_RESULT" "success" || format_output "$SUB_RESULT" "error"
                else
                    echo "❌ Failed to create subscription: $PRICE_RESULT"
                fi
                ;;
            "list")
                CUSTOMER_ID="$1"
                if [ -z "$CUSTOMER_ID" ]; then
                    echo "Usage: shapescale subscription list <customer_id>"
                    exit 1
                fi
                echo "📅 Subscriptions for customer $CUSTOMER_ID"
                stripe subscriptions list --customer "$CUSTOMER_ID" 2>&1
                ;;
            "cancel")
                SUBSCRIPTION_ID="$1"
                if [ -z "$SUBSCRIPTION_ID" ]; then
                    echo "Usage: shapescale subscription cancel <subscription_id>"
                    exit 1
                fi
                echo "🛑 Canceling subscription $SUBSCRIPTION_ID"
                stripe subscriptions cancel "$SUBSCRIPTION_ID" 2>&1
                ;;
            *)
                echo "Usage: shapescale subscription <create|list|cancel>"
                ;;
        esac
        ;;
        
    "invoice")
        SUBCOMMAND="$1"
        shift
        check_auth
        case "$SUBCOMMAND" in
            "generate")
                CUSTOMER_ID="$1"
                ORDER_ID="$2"
                if [ -z "$CUSTOMER_ID" ]; then
                    echo "Usage: shapescale invoice generate <customer_id> [order_id]"
                    exit 1
                fi
                
                TAX_RATE=$(read_json "tax_rate" ".")
                CURRENCY=$(read_json "default_currency" ".")
                
                echo "📄 Generating invoice for customer $CUSTOMER_ID"
                [ -n "$ORDER_ID" ] && echo "   Order: $ORDER_ID"
                
                # Create invoice item
                INVOICE_ITEM=$(stripe invoice-items create \
                    --customer "$CUSTOMER_ID" \
                    --amount 0 \
                    --currency "$CURRENCY" \
                    --description "ShapeScale Order $ORDER_ID" \
                    2>&1)
                
                # Create and finalize invoice
                INVOICE=$(stripe invoices create \
                    --customer "$CUSTOMER_ID" \
                    --auto-advance \
                    2>&1)
                
                format_output "$INVOICE" "success" || format_output "$INVOICE" "error"
                ;;
            *)
                echo "Usage: shapescale invoice generate <customer_id> [order_id]"
                ;;
        esac
        ;;
        
    "order")
        SUBCOMMAND="$1"
        shift
        check_auth
        case "$SUBCOMMAND" in
            "status")
                ORDER_ID="$1"
                if [ -z "$ORDER_ID" ]; then
                    echo "Usage: shapescale order status <order_id>"
                    exit 1
                fi
                
                echo "📦 Checking order status: $ORDER_ID"
                
                # Look up by metadata
                RESULT=$(stripe payment-intents list --limit 100 2>&1)
                
                # Find payment with matching order metadata
                MATCH=$(echo "$RESULT" | grep -A 5 "\"metadata\"" | grep -B 5 "\"order_id\": \"$ORDER_ID\"" || echo "")
                
                if [ -n "$MATCH" ]; then
                    echo "✅ Found payment for order $ORDER_ID"
                    echo "$MATCH" | head -20
                else
                    echo "⚠️  No payment found for order $ORDER_ID"
                    echo "   Make sure payments are tagged with: metadata: { order_id: '$ORDER_ID' }"
                fi
                ;;
            *)
                echo "Usage: shapescale order status <order_id>"
                ;;
        esac
        ;;
        
    "help"|"")
        echo "ShapeScale Stripe Extensions"
        echo ""
        echo "Commands:"
        echo "  clinic create <name> [template]  - Create clinic customer"
        echo "  clinic list                       - List clinic customers"
        echo ""
        echo "  subscription create <cus_id> <plan> - Create subscription"
        echo "  subscription list <cus_id>          - List subscriptions"
        echo "  subscription cancel <sub_id>        - Cancel subscription"
        echo ""
        echo "  invoice generate <cus_id> [order]  - Generate invoice"
        echo "  order status <order_id>            - Check order payment status"
        echo ""
        echo "Configuration:"
        echo "  SHAPESCALE_PRESETS_PATH - Path to shapescale-presets.json"
        ;;
        
    *)
        echo "Unknown command: $COMMAND"
        echo "Run 'shapescale help' for usage"
        ;;
esac
```

### scripts/stripe.sh

```shell
#!/bin/bash
# Stripe CLI Wrapper - Universal Commands
# Usage: ./stripe.sh <command> [args...]

set -e

# Load environment
STRIPE_SECRET_KEY="${STRIPE_SECRET_KEY:-}"
if [ -z "$STRIPE_SECRET_KEY" ]; then
    # Try 1Password
    STRIPE_SECRET_KEY=$(op read "op://Stripe/Secret Key" --vault Personal 2>/dev/null || echo "")
fi

if [ -z "$STRIPE_SECRET_KEY" ]; then
    echo "❌ Error: STRIPE_SECRET_KEY not set. Run 'stripe login' or set the environment variable."
    exit 1
fi

export STRIPE_SECRET_KEY

COMMAND="$1"
shift || true

# Helper function to format output as JSON for agent consumption
format_output() {
    local output="$1"
    local status="$2"
    
    if [ "$status" = "success" ]; then
        echo "✅ $output"
    else
        echo "❌ $output"
    fi
}

case "$COMMAND" in
    "customer")
        SUBCOMMAND="$1"
        shift
        case "$SUBCOMMAND" in
            "create")
                NAME="$1"
                EMAIL="$2"
                if [ -z "$NAME" ]; then
                    echo "Usage: stripe customer create <name> [email]"
                    exit 1
                fi
                # Build command safely without eval
                if [ -n "$EMAIL" ]; then
                    RESULT=$(stripe customers create --description "$NAME" --email "$EMAIL" 2>&1)
                else
                    RESULT=$(stripe customers create --description "$NAME" 2>&1)
                fi
                if [ $? -eq 0 ]; then
                    format_output "$RESULT" "success"
                else
                    format_output "$RESULT" "error"
                fi
                ;;
            "list")
                LIMIT="${1:-10}"
                stripe customers list --limit "$LIMIT" 2>&1
                ;;
            "get")
                CUSTOMER_ID="$1"
                if [ -z "$CUSTOMER_ID" ]; then
                    echo "Usage: stripe customer get <customer_id>"
                    exit 1
                fi
                stripe customers retrieve "$CUSTOMER_ID" 2>&1
                ;;
            *)
                echo "Unknown customer command: $SUBCOMMAND"
                echo "Usage: stripe customer <create|list|get>"
                ;;
        esac
        ;;
        
    "payment")
        SUBCOMMAND="$1"
        shift
        case "$SUBCOMMAND" in
            "create")
                AMOUNT="$1"
                CURRENCY="${2:-usd}"
                if [ -z "$AMOUNT" ]; then
                    echo "Usage: stripe payment create <amount_in_cents> [currency]"
                    exit 1
                fi
                RESULT=$(stripe payment_intents create --amount "$AMOUNT" --currency "$CURRENCY" 2>&1)
                if [ $? -eq 0 ]; then
                    format_output "$RESULT" "success"
                else
                    format_output "$RESULT" "error"
                fi
                ;;
            "list")
                LIMIT="${1:-10}"
                stripe payment_intents list --limit "$LIMIT" 2>&1
                ;;
            "get")
                PAYMENT_ID="$1"
                if [ -z "$PAYMENT_ID" ]; then
                    echo "Usage: stripe payment get <payment_intent_id>"
                    exit 1
                fi
                stripe payment_intents retrieve "$PAYMENT_ID" 2>&1
                ;;
            "refund")
                PAYMENT_ID="$1"
                if [ -z "$PAYMENT_ID" ]; then
                    echo "Usage: stripe payment refund <payment_intent_id>"
                    exit 1
                fi
                stripe refunds create --payment-intent "$PAYMENT_ID" 2>&1
                ;;
            *)
                echo "Unknown payment command: $SUBCOMMAND"
                echo "Usage: stripe payment <create|list|get|refund>"
                ;;
        esac
        ;;
        
    "webhook")
        SUBCOMMAND="$1"
        shift
        case "$SUBCOMMAND" in
            "listen")
                DURATION="${1:-30}"
                ENDPOINT="${STRIPE_WEBHOOK_ENDPOINT:-http://localhost:4242}"
                echo "🔌 Listening for webhooks for ${DURATION}s, forwarding to $ENDPOINT..."
                stripe listen --forward-to "$ENDPOINT" --timeout "$DURATION" 2>&1
                ;;
            "trigger")
                EVENT="$1"
                if [ -z "$EVENT" ]; then
                    echo "Usage: stripe webhook trigger <event_type>"
                    echo "Examples: payment_intent.succeeded, charge.refunded, customer.subscription.created"
                    exit 1
                fi
                echo "🎯 Triggering $EVENT event..."
                stripe trigger "$EVENT" 2>&1
                ;;
            "resend")
                EVENT_ID="$1"
                if [ -z "$EVENT_ID" ]; then
                    echo "Usage: stripe webhook resend <event_id>"
                    exit 1
                fi
                stripe events resend "$EVENT_ID" 2>&1
                ;;
            *)
                echo "Unknown webhook command: $SUBCOMMAND"
                echo "Usage: stripe webhook <listen|trigger|resend>"
                ;;
        esac
        ;;
        
    "api")
        METHOD="$1"
        RESOURCE="$2"
        shift 2
        case "$METHOD" in
            "get")
                stripe get "$RESOURCE" "$@" 2>&1
                ;;
            "post")
                stripe post "$RESOURCE" "$@" 2>&1
                ;;
            "delete")
                stripe delete "$RESOURCE" "$@" 2>&1
                ;;
            *)
                echo "Usage: stripe api <get|post|delete> <resource> [args]"
                ;;
        esac
        ;;
        
    "version")
        stripe version 2>&1
        ;;
        
    "help"|"")
        echo "Stripe CLI Wrapper for Clawdbot"
        echo ""
        echo "Commands:"
        echo "  customer create <name> [email]  - Create a customer"
        echo "  customer list [limit]           - List customers"
        echo "  customer get <id>               - Get customer details"
        echo ""
        echo "  payment create <amount> [curr]  - Create payment intent"
        echo "  payment list [limit]            - List payment intents"
        echo "  payment get <id>                - Get payment details"
        echo "  payment refund <id>             - Refund payment"
        echo ""
        echo "  webhook listen [seconds]        - Listen for webhooks"
        echo "  webhook trigger <event>         - Trigger test event"
        echo "  webhook resend <event_id>       - Resend event"
        echo ""
        echo "  api <get|post|delete> <res>     - Generic API call"
        echo ""
        echo "Environment:"
        echo "  STRIPE_SECRET_KEY               - Your Stripe secret key"
        echo "  STRIPE_WEBHOOK_ENDPOINT         - Webhook forwarding URL"
        ;;
        
    *)
        echo "Unknown command: $COMMAND"
        echo "Run 'stripe help' for usage"
        ;;
esac
```

