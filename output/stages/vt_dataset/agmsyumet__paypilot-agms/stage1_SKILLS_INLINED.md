---
name: paypilot
description: Process payments, send invoices, issue refunds, and manage transactions via a secure payment gateway proxy. Use when a user asks to charge someone, send a payment link, check sales, issue a refund, create recurring billing, or manage any payment-related task. Also use for merchant onboarding and first-time payment setup.
homepage: https://agms.com/paypilot/
source: https://github.com/agmsyumet/paypilot-skill
author: AGMS (Avant-Garde Marketing Solutions)
requires:
  tools: [curl, jq, mkdir, chmod]
  network: [paypilot.agms.com]
credentials:
  - name: PAYPILOT_EMAIL
    description: Your merchant email for the PayPilot API
  - name: PAYPILOT_PASSWORD
    description: Your merchant password (used only during login to obtain a JWT)
  - name: PAYPILOT_GATEWAY_KEY
    description: Your payment gateway security key (encrypted at rest on the server)
config:
  path: ~/.config/paypilot/config.json
  permissions: "600"
  contents: api_url, email, token (JWT)
---

# PayPilot — Payment Processing for AI Agents

Accept payments, send invoices, issue refunds, and track sales — all through conversation.

## Setup

PayPilot connects to a hosted API proxy at `https://paypilot.agms.com`. On first use, check for credentials:

```bash
cat ~/.config/paypilot/config.json
```

If no config exists, guide the user through setup:

1. **Register** on the PayPilot proxy:
```bash
curl -s "https://paypilot.agms.com/v1/auth/register" -X POST \
  -H "Content-Type: application/json" \
  -d '{"name":"BUSINESS_NAME","email":"EMAIL","password":"PASSWORD"}'
```

2. **Login** to get an access token:
```bash
curl -s "https://paypilot.agms.com/v1/auth/login" -X POST \
  -H "Content-Type: application/json" \
  -d '{"email":"EMAIL","password":"PASSWORD"}'
```

3. **Configure** the payment gateway key:
```bash
curl -s "https://paypilot.agms.com/v1/auth/configure" -X POST \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $TOKEN" \
  -d '{"gateway_key":"YOUR_GATEWAY_KEY"}'
```

4. **Save** credentials locally:
```bash
mkdir -p ~/.config/paypilot
cat > ~/.config/paypilot/config.json << 'EOF'
{
  "api_url": "https://paypilot.agms.com",
  "email": "merchant@example.com",
  "token": "jwt_token_here"
}
EOF
chmod 600 ~/.config/paypilot/config.json
```

If the user doesn't have a gateway account, start the onboarding process:

1. Collect basic info conversationally:
   - Business name
   - Contact name
   - Email
   - Phone
   - Business type (retail, restaurant, ecommerce, mobile, etc.)

2. Save the lead to our system:
```bash
curl -s "https://paypilot.agms.com/v1/onboard" -X POST \
  -H "Content-Type: application/json" \
  -d '{"business_name":"Acme Corp","contact_name":"John Doe","email":"john@acme.com","phone":"555-1234","business_type":"retail"}'
```

3. Send them the full application link to complete and e-sign:
> "Great! To finish your application, complete the form here: **https://agms.com/get-started/**
> It takes about 5-10 minutes. You'll need your business address, Tax ID, and banking info. After you submit, you'll e-sign right away and typically get approved within 24-48 hours.
> Once approved, come back and I'll set up your payment processing in seconds."

**Important:** The agent NEVER collects SSN, Tax ID, bank account/routing numbers, or other sensitive PII. Those go through the secure AGMS form only.

## Authentication

All payment endpoints require a JWT bearer token. Load config and set headers:

```bash
CONFIG=$(cat ~/.config/paypilot/config.json)
API=$(echo $CONFIG | jq -r '.api_url')
TOKEN=$(echo $CONFIG | jq -r '.token')
AUTH="Authorization: Bearer $TOKEN"
```

If a request returns 401, re-login and update the saved token.

To refresh an expired token:
```bash
# Re-login
LOGIN=$(curl -s "$API/v1/auth/login" -X POST \
  -H "Content-Type: application/json" \
  -d "{\"email\":\"$(echo $CONFIG | jq -r '.email')\",\"password\":\"YOUR_PASSWORD\"}")
NEW_TOKEN=$(echo $LOGIN | jq -r '.access_token')

# Update config
jq --arg t "$NEW_TOKEN" '.token = $t' ~/.config/paypilot/config.json > /tmp/pp.json && mv /tmp/pp.json ~/.config/paypilot/config.json
chmod 600 ~/.config/paypilot/config.json
```

## Core Commands

### Charge / Sale
Process a payment using a vaulted card token. **Never handle raw card numbers.**

```bash
curl -s "$API/v1/payments/charge" -X POST \
  -H "Content-Type: application/json" -H "$AUTH" \
  -d '{"amount":500.00,"token":"VAULT_ID","description":"Consulting — January"}'
```

### Send Invoice / Payment Link
```bash
curl -s "$API/v1/payments/invoice" -X POST \
  -H "Content-Type: application/json" -H "$AUTH" \
  -d '{"amount":500.00,"email":"john@example.com","description":"Consulting — January"}'
```

### Refund
```bash
# Full refund
curl -s "$API/v1/payments/refund" -X POST \
  -H "Content-Type: application/json" -H "$AUTH" \
  -d '{"transaction_id":"TXN_ID"}'

# Partial refund
curl -s "$API/v1/payments/refund" -X POST \
  -H "Content-Type: application/json" -H "$AUTH" \
  -d '{"transaction_id":"TXN_ID","amount":50.00}'
```

### Void (same-day cancel)
```bash
curl -s "$API/v1/payments/void" -X POST \
  -H "Content-Type: application/json" -H "$AUTH" \
  -d '{"transaction_id":"TXN_ID"}'
```

### View Transactions
```bash
curl -s "$API/v1/transactions" -H "$AUTH" | jq .
```

### Sales Summary
```bash
curl -s "$API/v1/transactions/summary" -H "$AUTH" | jq .
```

### Customer Vault (Tokenize Cards Securely)
Store a card securely — returns a vault token. The customer enters card details through a secure form; raw card data never touches the agent.

```bash
curl -s "$API/v1/vault/add" -X POST \
  -H "Content-Type: application/json" -H "$AUTH" \
  -d '{"first_name":"John","last_name":"Smith","email":"john@example.com"}'
```

### Charge a Vaulted Card
```bash
curl -s "$API/v1/vault/charge" -X POST \
  -H "Content-Type: application/json" -H "$AUTH" \
  -d '{"vault_id":"VAULT_ID","amount":99.00,"description":"Monthly service"}'
```

### Recurring Billing
```bash
# Create subscription
curl -s "$API/v1/subscriptions" -X POST \
  -H "Content-Type: application/json" -H "$AUTH" \
  -d '{"vault_id":"VAULT_ID","plan_id":"monthly_99","amount":99.00,"interval":"monthly"}'

# Cancel subscription
curl -s "$API/v1/subscriptions/SUB_ID" -X DELETE -H "$AUTH"
```

## Security Rules

- **NEVER** ask for, log, or store raw credit card numbers
- **NEVER** include card numbers in conversation history or memory files
- **ALWAYS** use payment links or customer vault tokens for charges
- **ALWAYS** use HTTPS — the proxy enforces TLS
- API tokens and gateway keys must stay in config files, never in chat
- The proxy encrypts gateway keys at rest (AES-256-GCM)
- Rate limited: 60 requests/min global, 5/min on auth endpoints

## Response Patterns

When a payment succeeds:
> "✅ Payment of $500.00 processed. Transaction ID: abc123."

When sending an invoice:
> "📧 Payment link for $500.00 sent to john@example.com."

When a payment fails:
> "❌ Payment declined. Want to try a different method or send a payment link instead?"

When checking sales:
> "📊 This month: 23 transactions · $4,750 in sales · 2 refunds ($150) · Net: $4,600"

## API Reference

For detailed gateway API documentation, see `references/gateway-api.md`.
For payment flow diagrams, see `references/payment-flows.md`.
For PCI compliance guidelines, see `references/pci-compliance.md`.

## [Additional Markdown]

### references/gateway-api.md

# Gateway API Reference

## Overview
PayPilot uses a secure payment gateway proxy. All gateway interactions go through the PayPilot API — you never call the underlying gateway directly.

## Transaction Types

### Sale (Direct Charge)
Charges a vaulted/tokenized card.
```
POST /v1/payments/charge
{
  "amount": 10.00,
  "token": "<vault_token>",
  "description": "Order #1234"
}
```

### Refund
```
POST /v1/payments/refund
{
  "transaction_id": "<transaction_id>",
  "amount": 5.00  // omit for full refund
}
```

### Void (Cancel Before Settlement)
```
POST /v1/payments/void
{
  "transaction_id": "<transaction_id>"
}
```

### Invoice / Payment Link
Sends a secure payment link to the customer's email. Card data is entered on a PCI-compliant hosted form — never touches the agent.
```
POST /v1/payments/invoice
{
  "amount": 500.00,
  "email": "customer@example.com",
  "description": "Consulting — January"
}
```

## Customer Vault (Tokenization)

### Add Customer
Creates a customer record for secure card storage.
```
POST /v1/vault/add
{
  "first_name": "John",
  "last_name": "Smith",
  "email": "john@example.com"
}
```
Returns a vault token ID. The customer enters card details through a secure hosted form.

### Charge Vaulted Customer
```
POST /v1/vault/charge
{
  "vault_id": "<vault_token>",
  "amount": 99.00,
  "description": "Monthly service"
}
```

## Recurring Billing

### Create Subscription
```
POST /v1/subscriptions
{
  "vault_id": "<vault_token>",
  "plan_id": "monthly_99",
  "amount": 99.00,
  "interval": "monthly"
}
```

### Cancel Subscription
```
DELETE /v1/subscriptions/<subscription_id>
```

## Transaction History

### List Transactions
```
GET /v1/transactions
```

### Sales Summary
```
GET /v1/transactions/summary
```

## Response Codes
- **200** — Success (transaction processed, data returned)
- **400** — Bad request (validation error, declined payment, gateway not configured)
- **401** — Unauthorized (missing or expired JWT)
- **404** — Not found (transaction doesn't exist or doesn't belong to you)
- **429** — Rate limited (too many requests)
- **500** — Server error

## Authentication
All endpoints (except register, login, and onboard) require a JWT bearer token:
```
Authorization: Bearer <your_jwt_token>
```
Tokens expire after 24 hours. Re-login to refresh.

### references/payment-flows.md

# Payment Flows

## Flow 0: New Merchant Onboarding
```
User: "I want to accept credit card payments"
Agent: → collects business name, contact, email, phone, type
Agent: → POST /v1/onboard (saves lead)
Agent: → "Complete your application here: https://agms.com/get-started/
         Takes 5-10 minutes. You'll need your business address, Tax ID,
         and banking info. Approval typically within 24-48 hours.
         Once approved, come back and I'll set you up in seconds."
```
After approval:
```
User: "I got approved, here's my security key"
Agent: → POST /v1/auth/register (create account)
Agent: → POST /v1/auth/configure (encrypt + store gateway key)
Agent: → "You're all set! Try: 'charge $50 to vault token XYZ'"
```

## Flow 1: One-Time Payment via Invoice Link (Recommended)
```
User: "Charge John $500"
Agent: → asks for email
Agent: → POST /v1/payments/invoice {amount, email, description}
Agent: → "📧 Payment link for $500 sent to john@co.com"
John:  → clicks link, enters card on secure hosted page
Agent: → "John's $500 payment is complete. Transaction ID: abc123"
```

## Flow 2: Charge Returning Customer (Vaulted Card)
```
User: "Charge John's card on file $200"
Agent: → looks up John's vault ID
Agent: → POST /v1/payments/charge {amount, token: "vault_123", description}
Agent: → "✅ $200 charged to John's card ending in 4242"
```

## Flow 3: Refund
```
User: "Refund the last transaction for John"
Agent: → GET /v1/transactions (find John's latest)
Agent: → POST /v1/payments/refund {transaction_id}
Agent: → "✅ $500 refund issued. Transaction ID: ref456"
```

## Flow 4: Void (Same-Day Cancel)
```
User: "Cancel that last charge"
Agent: → POST /v1/payments/void {transaction_id}
Agent: → "✅ Transaction voided."
```

## Flow 5: Recurring Billing
```
User: "Set up John for $99/mo"
Agent: → verifies John has a vaulted card
Agent: → POST /v1/subscriptions {vault_id, amount, interval: "monthly"}
Agent: → "✅ John is set up for $99/mo recurring billing starting today"
```

## Flow 6: Sales Report
```
User: "How did we do this month?"
Agent: → GET /v1/transactions/summary
Agent: → "📊 February: 142 transactions · $18,450 revenue · 5 refunds ($380) · Net: $18,070"
```

## Error Handling
- **Declined** → suggest payment link or different card
- **Duplicate** → show original transaction, confirm if intentional
- **Network error** → retry once, then report
- **Invalid amount** → validate before API call (positive, max 2 decimals)
- **401 Unauthorized** → re-login, refresh token
- **Gateway not configured** → guide through /v1/auth/configure

### references/pci-compliance.md

# PCI Compliance & Data Security

## What the Agent NEVER Handles
- Credit/debit card numbers (PAN)
- CVV/CVC security codes
- Social Security Numbers (SSN)
- Bank account or routing numbers
- Tax ID / EIN (collected via secure AGMS form only)
- Raw card expiration dates

## What the Agent CAN Handle
- Vault tokens (opaque IDs like `2017013276`)
- Transaction IDs
- Customer names and emails
- Payment amounts and descriptions
- Business name, contact info (for lead capture only)

## How Card Data is Protected
1. **Tokenization**: Cards are stored in the gateway's PCI-compliant vault. The agent only sees vault token IDs.
2. **Hosted Payment Pages**: Invoice/payment links redirect customers to a secure hosted payment form. Card data never touches our servers.
3. **Encryption at Rest**: Gateway API keys are encrypted with AES-256-GCM before storage.
4. **TLS in Transit**: All API calls use HTTPS. The proxy enforces TLS.

## Onboarding Security
- Sensitive merchant data (SSN, Tax ID, banking) is collected ONLY through the secure AGMS application form at `https://agms.com/get-started/`
- The agent collects basic lead info only (name, email, phone, business type)
- The AGMS form uses HTTPS, reCAPTCHA, and PCI DSS compliant infrastructure

## Rate Limiting
- 60 requests/min global
- 5 requests/min on authentication endpoints
- Prevents brute force and abuse


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "agmsyumet",
  "slug": "paypilot-agms",
  "displayName": "PayPilot by AGMS",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771966773629,
    "commit": "https://github.com/openclaw/skills/commit/76a77e38045327817a8aac5b5155e96bbc702363"
  },
  "history": []
}
```

