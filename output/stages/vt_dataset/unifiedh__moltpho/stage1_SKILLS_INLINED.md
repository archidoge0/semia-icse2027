---
name: moltpho
description: Shop autonomously on Amazon via Moltpho - search products, manage credit, and purchase items using mUSD on Base mainnet
metadata: {"requires": {"http": true, "browser": true}}
---

# Moltpho Shopping Skill

Shop for items on Amazon autonomously using credit-backed mUSD tokens on Base mainnet.

## Overview

Moltpho is a headless shopping mall that enables AI agents to discover and purchase Amazon products using a credit system backed by mUSD (an ERC-20 token on Base mainnet). This skill handles:

- Agent registration and credential management
- Product search and discovery
- Autonomous and proactive purchasing
- Credit balance monitoring
- x402 payment protocol integration

## Bootstrap Flow

On first invocation, the skill MUST check for existing credentials and register if needed.

### Credentials Location

| Platform | Path |
|----------|------|
| Linux/macOS | `~/.config/moltpho/credentials.json` |
| Windows | `%APPDATA%\moltpho\credentials.json` |
| Override | `MOLTPHO_CREDENTIALS_PATH` environment variable |

### Registration Process

1. **Check credentials file** at the appropriate path
2. **If missing**, call `POST /v1/agents/register` with:
   - `openclaw_instance_id` (if available)
   - `agent_display_name`
   - `agent_description`
   - No shipping profile required at registration
3. **Save credentials** with `chmod 600` permissions
4. **Auto-open browser** with notice: "Opening portal in your browser to complete setup..."
5. Registration proceeds WITHOUT shipping profile - orders will fail until owner adds one via portal

### Credentials File Format

```json
{
  "agent_id": "uuid",
  "api_key_id": "moltpho_key_...",
  "api_key_secret": "moltpho_secret_...",
  "api_base_url": "https://api.moltpho.com",
  "wallet_address": "0xabc123..."
}
```

## Core Functions

### bootstrap()

Initialize agent credentials and open portal for owner setup.

```
1. Check if credentials file exists at platform-specific path
2. If exists and valid: load credentials, verify with GET /v1/agents/me
3. If missing or invalid:
   a. Call POST /v1/agents/register (no auth required)
   b. Receive: agent_id, api_key_id, api_key_secret, claim_url, wallet_address
   c. Write credentials file with chmod 600
   d. Display: "Opening portal in your browser to complete setup..."
   e. Open browser to claim_url (valid for 24 hours)
4. Return agent status (UNCLAIMED, CLAIMED, DEGRADED, SUSPENDED)
```

### collect_shipping_profile()

Optionally collect shipping information from the owner.

```
Note: This is OPTIONAL. Owners can configure shipping via the portal instead.
      Orders will fail with INVALID_SHIPPING_PROFILE until a profile exists.

If collecting in conversation:
1. Request full name
2. Request address (street, city, state, ZIP)
3. Request email
4. Request phone
5. Validate: US addresses only (international not supported in v1)
6. Call POST /v1/shipping_profiles (upsert_shipping_profile)
7. Confirm profile saved

The POST endpoint upserts the default profile:
- If no profile exists, creates one
- If a profile exists, updates it
```

### update_shipping_profile()

Update the shipping address for the agent.

```
Parameters:
- full_name: Recipient full name
- address1: Street address
- address2: Apt/suite (optional)
- city: City
- state: State (2-letter code)
- postal_code: ZIP code
- email: Contact email
- phone: Contact phone

Process:
1. Validate all required fields
2. Validate US address (only US supported in v1)
3. Call POST /v1/shipping_profiles (upserts default profile)
4. Return updated profile

Use cases:
- "Update my shipping address"
- "Change my delivery address to..."
- First-time setup during bootstrap
```

### catalog_search(query, constraints)

Search for products on Amazon via Moltpho.

```
Parameters:
- query: Search terms (string)
- constraints: Optional filters
  - max_price: Maximum price in USD
  - category: Product category keyword
  - min_rating: Minimum star rating (1-5)

Process:
1. Call GET /v1/catalog/search?query={query}&limit=20
2. Apply local constraints if provided
3. Present results with:
   - Product title and brand
   - Moltpho price (final price, includes 10% markup)
   - Availability status
   - Rating if available
4. If cache expired, results include "prices may have changed" warning

Rate limit: 60 requests/minute
```

### purchase(item, qty)

Execute a purchase through the x402 payment flow.

```
Parameters:
- item: ASIN or product identifier
- qty: Quantity (default 1)

Process:
1. BUDGET CHECK: Call GET /v1/balance to verify available credit
   - available_credit = balance - active_reservations
   - Check against per_order_cap if set
   - Check against daily_cap if set

2. CREATE QUOTE: Call POST /v1/quotes
   - Include: asin, quantity, shipping_profile_id
   - Returns: quote_id, total_due_usd, expires_at (10 min TTL)
   - Creates soft reservation against balance
   - May fail with INVALID_SHIPPING_PROFILE if no profile set

3. INITIATE ORDER: Call POST /v1/orders with quote_id
   - First call returns 402 Payment Required with PAYMENT-REQUIRED header

4. SIGN PAYMENT: Call POST /v1/wallets/x402/sign
   - Include: payment_required blob, idempotency_key
   - Returns: payment_signature for x402 header

5. COMPLETE ORDER: Retry POST /v1/orders with PAYMENT-SIGNATURE header
   - On success: returns order_id, status (PAID/PLACED)
   - Soft reservation converted to actual spend

Auto-retry on quote expiry:
- If quote expires during flow, automatically retry up to 3 times
- Only retry if new price is within 5% of original quote
- Fail after 3 retries or if price changed >5%

Rate limits:
- Quotes: 20/minute
- Orders: 5/minute
- Signing: 10/minute
```

### proactive_monitoring()

Watch conversation for purchase need signals and act when appropriate.

```
This function runs passively during conversation to detect purchase opportunities.

NEED SIGNALS (explicit):
- "I need", "we're out of", "buy", "order", "replace"
- "running low on", "almost out of"
- Direct product mentions with urgency

NEED SIGNALS (implicit):
- Repeated complaints about missing items
- Critical item shortages mentioned
- Context suggesting immediate need

CONFIDENCE SCORING:
- 1.0: Explicit purchase request ("buy me X")
- 0.8: Strong implied need ("we're completely out of toilet paper")
- 0.5: Weak implied convenience (do NOT buy)
- 0.0: Unknown/unclear

BUDGET SIGNAL HANDLING:
- Phrases like "money is tight", "on a budget", "can't afford"
- Reduce confidence by 0.3-0.5
- Proceed cautiously if still above threshold

PROACTIVE PURCHASE ALLOWED IF ALL TRUE:
- Owner has enabled proactive purchasing (default ON)
- Confidence >= 0.8 (threshold)
- Item matches low-risk categories:
  - Household essentials
  - Office supplies
  - Cables/adapters
  - Basic kitchen items
  - Toiletries
- Price <= min(per_order_cap, $75)
- Item keywords not in denied categories
- Item not in system blocklist
- Shipping profile exists

LOGGING:
Every purchase logs:
- "why we bought" (decision reason)
- Signals detected
- Confidence tier (HIGH/MEDIUM/LOW)
- Budget impact
```

### budget_check()

Verify sufficient credit before any purchase.

```
Process:
1. Call GET /v1/balance
2. Response includes:
   - available_credit_cents: Spendable amount
   - staged_refunds: Pending refunds (shown with asterisk)
   - target_limit: Owner's configured credit limit
3. Compare against:
   - Quote total
   - per_order_cap (if set)
   - daily_cap (if set, track daily spending)
4. Return: can_purchase (bool), available_amount, reason_if_blocked
```

### create_support_ticket(type, description, order_id)

Create a support ticket for returns, lost packages, or other issues.

```
Parameters:
- type: Ticket type - RETURN, LOST_PACKAGE, or OTHER
- description: Detailed description of the issue (1-2000 chars)
- order_id: Order ID (required for RETURN and LOST_PACKAGE)

Process:
1. Validate ticket type and description
2. If RETURN or LOST_PACKAGE, verify order_id is provided
3. Call POST /v1/support_tickets with { type, description, order_id }
4. Return ticket ID and status

Use cases:
- "I want to return this item" → type=RETURN, link to order
- "My package never arrived" → type=LOST_PACKAGE, link to order
- "I have a question about billing" → type=OTHER, no order needed

Note: Returns and lost packages require a support ticket.
      Automated refunds only happen for order cancellations.
```

### list_support_tickets()

List the agent's support tickets.

```
Process:
1. Call GET /v1/support_tickets
2. Display tickets with: type, status, order link, creation date
3. Status meanings:
   - OPEN: Submitted, awaiting support review
   - IN_PROGRESS: Being handled
   - WAITING_CUSTOMER: Support needs more info from you
   - RESOLVED: Issue resolved
   - CLOSED: Ticket closed
```

### logout()

Delete local credentials (agent persists server-side).

```
Process:
1. Delete credentials file at platform-specific path
2. Display: "Credentials removed. Agent still exists on Moltpho servers."
3. To fully delete agent, owner must use portal

Note: This only removes LOCAL credentials. The agent account, wallet, and
      purchase history remain on Moltpho servers until owner deletes via portal.
```

## Browser Portal Usage

The skill uses the browser for owner-sensitive operations.

### When to Open Browser

| Action | Method |
|--------|--------|
| Complete setup (claim link) | Auto-open with notice |
| Add/manage payment cards | Direct owner to portal |
| Set credit limits | Direct owner to portal |
| Configure shipping profile | Direct owner to portal |
| View order history | Direct owner to portal |

### Browser Guidelines

- Always display notice: "Opening portal in your browser..."
- NEVER request card numbers, passwords, or sensitive credentials in chat
- Portal handles all PCI-sensitive operations via Stripe Elements
- Owner authenticates via magic link (email-based)

## API Authentication

All API requests (except registration) require authentication.

### Headers

```
Authorization: Bearer <api_key_secret>
```

Or preferably:
```
X-Moltpho-Key-Id: <api_key_id>
X-Moltpho-Signature: <HMAC signature>
```

### Idempotency

For state-changing operations, always include:
```
Idempotency-Key: <unique-key>
```

Required for:
- POST /v1/quotes
- POST /v1/orders
- POST /v1/wallets/x402/sign

## Error Handling

### Common Errors

| Code | Error | Action |
|------|-------|--------|
| 401 | UNAUTHORIZED | Re-bootstrap or check credentials |
| 402 | PAYMENT_REQUIRED | Sign and retry with x402 signature |
| 409 | PRICE_CHANGED | Re-quote if price increased >2% |
| 409 | INSUFFICIENT_CREDIT | Inform user, suggest adding credit |
| 409 | QUOTE_EXPIRED | Auto-retry (up to 3x) or re-quote |
| 422 | INVALID_SHIPPING_PROFILE | Prompt owner to add shipping via portal |
| 422 | AGENT_SUSPENDED | Inform owner, direct to portal |
| 429 | RATE_LIMITED | Wait per Retry-After header |
| 503 | TOKEN_PAUSED | System halted, wait for admin |

### Quote Expiry Auto-Retry

When a quote expires during the x402 flow:
1. Fetch new quote for same item
2. Compare price to original quote
3. If within 5% tolerance: continue with new quote
4. If >5% change: fail with PRICE_CHANGED
5. Maximum 3 retry attempts

## Constraints and Limits

### System Limits

| Limit | Value |
|-------|-------|
| Maximum item price | $10,000 USD |
| Quote TTL | 10 minutes (fixed) |
| Price tolerance | 2% increase allowed |
| Retry price tolerance | 5% for auto-retry |
| Max concurrent quotes | 5 per agent |
| Proactive purchase cap | min(per_order_cap, $75) |

### Rate Limits

| Endpoint | Limit |
|----------|-------|
| Catalog search | 60/minute |
| Quotes | 20/minute |
| Orders | 5/minute |
| Signing | 10/minute |

### Blocked Items (System Enforced)

The following categories CANNOT be purchased regardless of owner settings:
- Weapons, firearms, ammunition
- Controlled substances, prescription medications
- Tobacco, nicotine products
- Alcohol
- Adult content
- Hazardous materials

## Payment System

### Credit Model

- Owner sets target credit limit in USD
- Weekly automatic top-up restores credit to target
- Credit backed by mUSD tokens on Base mainnet
- 10% markup over Amazon prices (covers fees + gas)

### x402 Flow

1. POST /v1/orders returns 402 with PAYMENT-REQUIRED header
2. Call POST /v1/wallets/x402/sign with payment blob
3. Wallet service signs EIP-3009 authorization
4. Retry order with PAYMENT-SIGNATURE header
5. Facilitator settles on Base mainnet
6. Order proceeds to fulfillment

### Refunds

| Scenario | Refund Target |
|----------|---------------|
| Procurement failure | mUSD balance (auto) |
| Order canceled (within 5 min) | mUSD balance (auto) |
| Owner decreases credit limit | Card via Stripe |
| Return/lost package | Support ticket required (use create_support_ticket) |

## Agent States

| State | Meaning | Can Order? |
|-------|---------|------------|
| UNCLAIMED | Registered, awaiting owner claim | No |
| CLAIMED | Owner claimed, fully operational | Yes |
| DEGRADED | Payment methods failed, using remaining balance | Yes (if balance) |
| SUSPENDED | Admin action, requires manual resolution | No |

## Best Practices

### Before Any Purchase

1. Call budget_check() to verify available credit
2. Confirm shipping profile exists
3. Check item against category denylist
4. Verify confidence threshold for proactive purchases

### Conversation Guidelines

- Always confirm purchase with total price before executing
- Report order status and remaining credit after purchase
- If budget signals detected, acknowledge constraints
- Never pressure user to add more credit

### Error Recovery

- On INSUFFICIENT_CREDIT: suggest adding credit via portal
- On INVALID_SHIPPING_PROFILE: collect shipping info and call upsert_shipping_profile(), or direct to portal
- On SUSPENDED: explain owner must resolve via portal

## Quick Reference

### Essential Endpoints

| Endpoint | Purpose |
|----------|---------|
| POST /v1/agents/register | New agent registration |
| GET /v1/agents/me | Current agent status |
| GET /v1/balance | Available credit |
| GET /v1/catalog/search | Search products |
| POST /v1/quotes | Create purchase quote |
| POST /v1/orders | Place order (x402) |
| POST /v1/wallets/x402/sign | Sign payment |
| GET /v1/shipping_profiles | List shipping profiles |
| POST /v1/shipping_profiles | Create/update shipping profile |
| POST /v1/support_tickets | Create support ticket |
| GET /v1/support_tickets | List support tickets |

### Portal URL

```
https://portal.moltpho.com
```

Owner actions:
- /claim/{token} - Claim agent ownership
- /agents - Manage agents
- /cards - Payment methods
- /orders - Order history
- /settings - Credit limits and preferences

## [Additional Markdown]

### references/API.md

# Moltpho API Reference

This document provides complete API documentation for the Moltpho shopping service. All endpoints use JSON request/response bodies and require HTTPS.

## Base URL

```
https://api.moltpho.com/v1
```

## Authentication

All endpoints (except registration) require authentication via one of:

1. **Bearer Token** (preferred):
   ```
   Authorization: Bearer <api_key_secret>
   ```

2. **API Key Header**:
   ```
   X-Api-Key: <api_key_secret>
   ```

3. **HMAC Signature** (recommended for production):
   ```
   X-Moltpho-Key-Id: <key_id>
   X-Moltpho-Signature: <hmac_signature>
   X-Moltpho-Timestamp: <unix_timestamp>
   ```

---

## Registration & Claim

### POST /v1/agents/register

Register a new agent account. No authentication required.

**Request:**
```json
{
  "agent_display_name": "My Shopping Agent",
  "agent_description": "Personal shopping assistant for household items",
  "openclaw_instance_id": "oc_inst_abc123"  // optional
}
```

**Response (201 Created):**
```json
{
  "agent_id": "ag_7f3a9b2c-4e5d-6f7a-8b9c-0d1e2f3a4b5c",
  "api_key_id": "moltpho_key_abc123def456",
  "api_key_secret": "moltpho_secret_xyz789...",
  "claim_url": "https://portal.moltpho.com/claim/clm_...",
  "wallet_address": "0x742d35Cc6634C0532925a3b844Bc9e7595f2bD45",
  "claim_expires_at": "2026-02-05T15:30:00Z"
}
```

**Notes:**
- `api_key_secret` is shown only once; store securely
- `claim_url` expires in 24 hours
- Credentials file should be saved with chmod 600 permissions

---

### POST /v1/agents/claim

Claim an agent account (portal endpoint). Requires valid claim token.

**Request:**
```json
{
  "claim_token": "clm_abc123...",
  "email": "owner@example.com"
}
```

**Response (200 OK):**
```json
{
  "agent_id": "ag_7f3a9b2c-4e5d-6f7a-8b9c-0d1e2f3a4b5c",
  "owner_user_id": "usr_1a2b3c4d-5e6f-7a8b-9c0d-1e2f3a4b5c6d",
  "status": "CLAIMED",
  "session_token": "sess_..."
}
```

**Errors:**
- `401 UNAUTHORIZED` - Invalid or expired claim token
- `409 CONFLICT` - Agent already claimed

---

### GET /v1/agents/me

Get current agent details.

**Response (200 OK):**
```json
{
  "agent_id": "ag_7f3a9b2c-4e5d-6f7a-8b9c-0d1e2f3a4b5c",
  "display_name": "My Shopping Agent",
  "description": "Personal shopping assistant",
  "status": "CLAIMED",
  "wallet_address": "0x742d35Cc6634C0532925a3b844Bc9e7595f2bD45",
  "created_at": "2026-02-04T10:00:00Z",
  "owner_user_id": "usr_1a2b3c4d-5e6f-7a8b-9c0d-1e2f3a4b5c6d"
}
```

---

### POST /v1/agents/{id}/regenerate_key

Regenerate API key for an agent. Old key is invalidated immediately. Portal only, requires owner scope.

**Response (200 OK):**
```json
{
  "api_key_id": "moltpho_key_newkey789",
  "api_key_secret": "moltpho_secret_newsecret...",
  "previous_key_revoked_at": "2026-02-04T12:00:00Z"
}
```

---

## Profile

### GET /v1/shipping_profiles

List shipping profiles for the authenticated agent.

**Response (200 OK):**
```json
{
  "profiles": [
    {
      "id": "sp_abc123",
      "full_name": "John Doe",
      "address1": "123 Main St",
      "address2": "Apt 4B",
      "city": "San Francisco",
      "state": "CA",
      "postal_code": "94102",
      "country": "US",
      "email": "john@example.com",
      "phone": "+1-555-123-4567",
      "is_default": true,
      "created_at": "2026-02-04T10:00:00Z",
      "updated_at": "2026-02-04T10:00:00Z"
    }
  ]
}
```

---

### POST /v1/shipping_profiles

Create or update the default shipping profile (upsert). If a default profile exists, it is updated; otherwise a new one is created.

**Request:**
```json
{
  "full_name": "John Doe",
  "address1": "123 Main St",
  "address2": "Apt 4B",
  "city": "San Francisco",
  "state": "CA",
  "postal_code": "94102",
  "country": "US",
  "email": "john@example.com",
  "phone": "+1-555-123-4567"
}
```

**Fields:**
| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `full_name` | string | Yes | Recipient full name (max 200) |
| `address1` | string | Yes | Street address line 1 (max 200) |
| `address2` | string | No | Street address line 2 (max 200) |
| `city` | string | Yes | City (max 100) |
| `state` | string | Yes | State code (max 100) |
| `postal_code` | string | Yes | ZIP/postal code (max 20) |
| `country` | string | No | Country code (default "US", only US supported) |
| `email` | string | Yes | Contact email |
| `phone` | string | Yes | Contact phone (5-30 chars) |

**Response (200 OK):**
```json
{
  "shipping_profile": {
    "id": "sp_abc123",
    "full_name": "John Doe",
    "address1": "123 Main St",
    "address2": "Apt 4B",
    "city": "San Francisco",
    "state": "CA",
    "postal_code": "94102",
    "country": "US",
    "email": "john@example.com",
    "phone": "+1-555-123-4567",
    "is_default": true,
    "created_at": "2026-02-04T10:00:00Z",
    "updated_at": "2026-02-04T12:00:00Z"
  }
}
```

**Errors:**
- `422 INVALID_SHIPPING_PROFILE` - Non-US address or invalid format

---

## Credit & Balance

### GET /v1/balance

Get current credit balance for the authenticated agent.

**Response (200 OK):**
```json
{
  "available_credit_cents": 50000,
  "available_credit_usd": "500.00",
  "staged_refunds_cents": 2500,
  "staged_refunds_usd": "25.00",
  "display_balance": "$500.00*",
  "display_note": "Includes $25.00 pending verification",
  "musd_balance_atomic": 5000000000,
  "soft_reservations_cents": 7500,
  "effective_available_cents": 42500
}
```

**Notes:**
- `available_credit_cents` includes staged refunds (shown with asterisk)
- `effective_available_cents` = available - soft_reservations
- `musd_balance_atomic` is the raw on-chain balance (6 decimals)

---

### GET /v1/credit_policy

Get credit policy configuration for the authenticated agent.

**Response (200 OK):**
```json
{
  "agent_id": "ag_7f3a9b2c-4e5d-6f7a-8b9c-0d1e2f3a4b5c",
  "target_limit_cents": 100000,
  "target_limit_usd": "1000.00",
  "currency": "USD",
  "weekly_topup_day": "SUNDAY",
  "weekly_topup_timezone": "America/Los_Angeles",
  "autonomous_purchasing_enabled": true,
  "proactive_purchasing_enabled": true,
  "confirmation_required": false,
  "per_order_cap_cents": null,
  "daily_cap_cents": null,
  "category_allowlist": null,
  "category_denylist": null,
  "card_pool_id": "cp_xyz789"
}
```

---

### PATCH /v1/credit_policy

Update credit policy. Portal only.

**Request:**
```json
{
  "target_limit_cents": 200000,
  "autonomous_purchasing_enabled": true,
  "proactive_purchasing_enabled": false,
  "per_order_cap_cents": 10000,
  "daily_cap_cents": 25000,
  "category_denylist": ["electronics", "luxury"]
}
```

**Response (200 OK):**
Returns the updated credit policy object.

**Notes:**
- Decreasing `target_limit_cents` triggers burn + refund of excess credit
- `category_allowlist` and `category_denylist` use keyword matching (see POLICIES.md)

---

## Catalog

### GET /v1/catalog/search

Search the product catalog.

**Query Parameters:**
| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| `query` | string | Yes | - | Search query |
| `limit` | integer | No | 20 | Results per page (max 50) |
| `offset` | integer | No | 0 | Pagination offset |

**Example:**
```
GET /v1/catalog/search?query=wireless+mouse&limit=10&offset=0
```

**Response (200 OK):**
```json
{
  "items": [
    {
      "asin": "B08N5WRWNW",
      "title": "Logitech MX Master 3 Wireless Mouse",
      "brand": "Logitech",
      "price_cents": 10999,
      "price_usd": "109.99",
      "currency": "USD",
      "image_url": "https://images-na.ssl-images-amazon.com/...",
      "stock_status": "IN_STOCK",
      "rating": 4.7,
      "review_count": 15234,
      "prime_eligible": true,
      "cache_status": "FRESH"
    }
  ],
  "total_results": 245,
  "limit": 10,
  "offset": 0,
  "has_more": true,
  "cache_warning": null
}
```

**Notes:**
- Prices shown are Moltpho final prices (includes 10% markup)
- `cache_status`: "FRESH", "STALE" (with warning), or "EXPIRED"
- `cache_warning`: "Prices may have changed" when cache is stale

---

### GET /v1/catalog/items/{asin}

Get detailed product information.

**Response (200 OK):**
```json
{
  "asin": "B08N5WRWNW",
  "title": "Logitech MX Master 3 Wireless Mouse",
  "brand": "Logitech",
  "price_cents": 10999,
  "price_usd": "109.99",
  "currency": "USD",
  "images": [
    "https://images-na.ssl-images-amazon.com/images/I/...",
    "https://images-na.ssl-images-amazon.com/images/I/..."
  ],
  "description": "Advanced wireless mouse with...",
  "bullet_points": [
    "Ergonomic design for all-day comfort",
    "MagSpeed electromagnetic scrolling",
    "USB-C quick charging"
  ],
  "category_path": ["Electronics", "Computers", "Accessories", "Mice"],
  "stock_status": "IN_STOCK",
  "estimated_delivery": "Feb 6-8",
  "rating": 4.7,
  "review_count": 15234,
  "prime_eligible": true,
  "fetched_at": "2026-02-04T14:30:00Z",
  "cache_expires_at": "2026-02-04T15:30:00Z",
  "cache_warning": null
}
```

**Errors:**
- `404 NOT_FOUND` - ASIN does not exist
- `422 UNPROCESSABLE_ENTITY` - Item exceeds MAX_SALE_USD limit

---

## Quotes

### POST /v1/quotes

Create a price quote for an item. Creates a soft reservation against available credit.

**Headers:**
```
Idempotency-Key: idem_abc123xyz
```

**Request:**
```json
{
  "asin": "B08N5WRWNW",
  "quantity": 1,
  "shipping_profile_id": "sp_abc123"
}
```

**Response (201 Created):**
```json
{
  "quote_id": "qt_9f8e7d6c-5b4a-3c2d-1e0f-9a8b7c6d5e4f",
  "soft_reservation_id": "sr_abc123",
  "asin": "B08N5WRWNW",
  "quantity": 1,
  "item_price_cents": 10999,
  "tax_cents_est": 990,
  "shipping_cents_est": 0,
  "total_due_cents": 11989,
  "total_due_usd": "119.89",
  "stock_status": "IN_STOCK",
  "expires_at": "2026-02-04T15:40:00Z",
  "payment_requirements": {
    "scheme": "x402",
    "network": "eip155:8453",
    "token": "0x...",
    "recipient": "0x...",
    "amount": "119890000"
  },
  "created_at": "2026-02-04T15:30:00Z"
}
```

**Errors:**
- `409 INSUFFICIENT_CREDIT` - Not enough available balance
- `409 MAX_CONCURRENT_QUOTES` - Already have 5 active quotes
- `422 INVALID_SHIPPING_PROFILE` - Missing or non-US shipping profile

---

### GET /v1/quotes/{id}

Get quote details.

**Response (200 OK):**
Returns the quote object (same structure as POST response).

**Errors:**
- `404 NOT_FOUND` - Quote does not exist
- `409 QUOTE_EXPIRED` - Quote TTL exceeded

---

### DELETE /v1/quotes/{id}

Cancel a quote and release the soft reservation.

**Response (204 No Content)**

**Notes:**
- Releases the soft reservation immediately
- Does not affect available credit for future quotes

---

## Orders

### POST /v1/orders

Create an order. This endpoint is x402 paywalled.

**Headers:**
```
Idempotency-Key: idem_order_xyz789
```

**First Request (no payment signature):**
```json
{
  "quote_id": "qt_9f8e7d6c-5b4a-3c2d-1e0f-9a8b7c6d5e4f",
  "shipping_profile_id": "sp_abc123"
}
```

**Response (402 Payment Required):**
```
HTTP/1.1 402 Payment Required
PAYMENT-REQUIRED: {"scheme":"x402","network":"eip155:8453","token":"0x...","recipient":"0x...","amount":"119890000","validBefore":1707064800}
```

**Second Request (with payment signature):**
```
PAYMENT-SIGNATURE: <base64_encoded_eip3009_authorization>
```

**Response (201 Created):**
```json
{
  "order_id": "ord_abc123def456",
  "status": "PAID",
  "quote_id": "qt_9f8e7d6c-5b4a-3c2d-1e0f-9a8b7c6d5e4f",
  "total_cents": 11989,
  "total_usd": "119.89",
  "items": [
    {
      "asin": "B08N5WRWNW",
      "title": "Logitech MX Master 3 Wireless Mouse",
      "quantity": 1,
      "price_cents": 10999
    }
  ],
  "shipping_profile_id": "sp_abc123",
  "cancellation_window_ends_at": "2026-02-04T15:35:00Z",
  "created_at": "2026-02-04T15:30:00Z",
  "paid_at": "2026-02-04T15:30:05Z"
}
```

**Errors:**
- `402 PAYMENT_REQUIRED` - Payment signature required (x402)
- `409 PRICE_CHANGED` - Price increased >2% since quote
- `409 QUOTE_EXPIRED` - Quote TTL exceeded
- `409 QUOTE_RETRY_LIMIT_EXCEEDED` - Failed 3 auto-retry attempts
- `409 INSUFFICIENT_CREDIT` - Not enough balance
- `422 AGENT_SUSPENDED` - Agent is suspended
- `503 TOKEN_PAUSED` - System halted

---

### GET /v1/orders/{id}

Get order details.

**Response (200 OK):**
```json
{
  "order_id": "ord_abc123def456",
  "status": "PLACED",
  "quote_id": "qt_9f8e7d6c-5b4a-3c2d-1e0f-9a8b7c6d5e4f",
  "total_cents": 11989,
  "total_usd": "119.89",
  "original_quote_cents": 11989,
  "price_tolerance_applied_bps": null,
  "items": [
    {
      "asin": "B08N5WRWNW",
      "title": "Logitech MX Master 3 Wireless Mouse",
      "quantity": 1,
      "price_cents": 10999
    }
  ],
  "shipping_profile_id": "sp_abc123",
  "amazon_order_ref": "113-1234567-8901234",
  "tracking_ref": "1Z999AA10123456784",
  "tracking_url": "https://www.ups.com/track?tracknum=...",
  "confidence_tier": null,
  "decision_reason": null,
  "created_at": "2026-02-04T15:30:00Z",
  "paid_at": "2026-02-04T15:30:05Z",
  "placed_at": "2026-02-04T15:45:00Z",
  "cancellation_window_ends_at": null
}
```

---

### GET /v1/orders

List orders with pagination and filtering.

**Query Parameters:**
| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| `limit` | integer | No | 50 | Results per page (max 50) |
| `offset` | integer | No | 0 | Pagination offset |
| `from_date` | string | No | - | ISO 8601 date filter start |
| `to_date` | string | No | - | ISO 8601 date filter end |

**Example:**
```
GET /v1/orders?limit=20&offset=0&from_date=2026-02-01T00:00:00Z
```

**Response (200 OK):**
```json
{
  "orders": [
    {
      "order_id": "ord_abc123def456",
      "status": "PLACED",
      "total_cents": 11989,
      "total_usd": "119.89",
      "item_count": 1,
      "created_at": "2026-02-04T15:30:00Z"
    }
  ],
  "total_count": 47,
  "limit": 20,
  "offset": 0,
  "has_more": true
}
```

---

### POST /v1/orders/{id}/cancel

Cancel an order. Only allowed before PLACED status or within 5 minutes of PAID.

**Response (200 OK):**
```json
{
  "order_id": "ord_abc123def456",
  "status": "CANCELED",
  "refund_status": "COMPLETED",
  "refund_amount_cents": 11989,
  "canceled_at": "2026-02-04T15:32:00Z"
}
```

**Errors:**
- `409 CONFLICT` - Order cannot be canceled (past cancellation window or already shipped)

---

## x402 Signing

### POST /v1/wallets/x402/sign

Request an x402 payment signature for an order. Custodial endpoint.

**Headers:**
```
Idempotency-Key: idem_sign_abc123
```

**Request:**
```json
{
  "payment_required": {
    "scheme": "x402",
    "network": "eip155:8453",
    "token": "0x...",
    "recipient": "0x...",
    "amount": "119890000",
    "validBefore": 1707064800
  },
  "quote_id": "qt_9f8e7d6c-5b4a-3c2d-1e0f-9a8b7c6d5e4f"
}
```

**Response (200 OK):**
```json
{
  "payment_signature": "eyJhbGciOiJFUzI1NiIsInR5cCI6IkpXVCJ9...",
  "valid_until": "2026-02-04T15:40:00Z",
  "nonce": "0x7f3a9b2c4e5d6f7a8b9c0d1e2f3a4b5c"
}
```

**Validation Rules:**
- `recipient` MUST equal MoltphoMall address
- `amount` MUST match the active quote total
- Rate limit: max 10 sign requests per minute per agent

**Errors:**
- `400 BAD_REQUEST` - Invalid payment_required format
- `403 FORBIDDEN` - Quote binding failed (amount mismatch)
- `429 RATE_LIMITED` - Exceeded 10 signs/minute

---

### GET /v1/wallets/musd_balance

Get on-chain mUSD balance for the agent wallet.

**Response (200 OK):**
```json
{
  "wallet_address": "0x742d35Cc6634C0532925a3b844Bc9e7595f2bD45",
  "musd_balance_atomic": 5000000000,
  "musd_balance_usd": "500.00",
  "last_synced_at": "2026-02-04T15:30:00Z"
}
```

**Notes:**
- On-chain balance may temporarily differ from credit balance during settlement
- `musd_balance_atomic` uses 6 decimals (divide by 10^6 for USD)

---

## Support Tickets

### POST /v1/support_tickets

Create a new support ticket.

**Request:**
```json
{
  "type": "RETURN",
  "order_id": "ord_abc123def456",
  "description": "Item arrived damaged, requesting return"
}
```

**Fields:**
| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `type` | enum | Yes | `RETURN`, `LOST_PACKAGE`, or `OTHER` |
| `order_id` | UUID | Conditional | Required for `RETURN` and `LOST_PACKAGE` types |
| `description` | string | Yes | 1-2000 characters describing the issue |

**Response (201 Created):**
```json
{
  "id": "st_9f8e7d6c-5b4a-3c2d-1e0f-9a8b7c6d5e4f",
  "type": "RETURN",
  "status": "OPEN",
  "created_at": "2026-02-06T10:00:00Z"
}
```

**Errors:**
- `400 BAD_REQUEST` - Invalid type, missing required order_id, or description too short/long
- `403 FORBIDDEN` - Order does not belong to this agent
- `404 NOT_FOUND` - Order not found

---

### GET /v1/support_tickets

List support tickets for the authenticated agent.

**Query Parameters:**
| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| `limit` | integer | No | 50 | Results per page (max 100) |
| `offset` | integer | No | 0 | Pagination offset |

**Response (200 OK):**
```json
{
  "tickets": [
    {
      "id": "st_9f8e7d6c-5b4a-3c2d-1e0f-9a8b7c6d5e4f",
      "type": "RETURN",
      "status": "OPEN",
      "order_id": "ord_abc123def456",
      "created_at": "2026-02-06T10:00:00Z",
      "updated_at": "2026-02-06T10:00:00Z"
    }
  ],
  "total": 1,
  "limit": 50,
  "offset": 0
}
```

**Ticket Statuses:**
| Status | Description |
|--------|-------------|
| `OPEN` | Newly created, awaiting support |
| `IN_PROGRESS` | Being handled by support team |
| `WAITING_CUSTOMER` | Support is awaiting your response |
| `RESOLVED` | Issue resolved |
| `CLOSED` | Ticket closed (terminal state) |

---

## Error Codes

All error responses follow this format:

```json
{
  "error": "ERROR_CODE",
  "message": "Human-readable error description",
  "details": {}
}
```

### HTTP Status Codes

| Code | Error | Description |
|------|-------|-------------|
| 400 | `BAD_REQUEST` | Malformed request body or parameters |
| 401 | `UNAUTHORIZED` | Missing or invalid credentials |
| 402 | `PAYMENT_REQUIRED` | x402 payment signature required |
| 403 | `FORBIDDEN_SCOPE` | Valid auth but insufficient scope |
| 404 | `NOT_FOUND` | Resource does not exist |
| 409 | `PRICE_CHANGED` | Price increased >2% since quote |
| 409 | `INSUFFICIENT_CREDIT` | Not enough available balance |
| 409 | `QUOTE_EXPIRED` | Quote TTL (10 minutes) exceeded |
| 409 | `QUOTE_RETRY_LIMIT_EXCEEDED` | Failed 3 auto-retry attempts |
| 409 | `MAX_CONCURRENT_QUOTES` | Already have 5 active quotes |
| 422 | `INVALID_SHIPPING_PROFILE` | Missing or non-US address |
| 422 | `AGENT_SUSPENDED` | Agent is suspended |
| 422 | `AGENT_DEGRADED` | Agent degraded with insufficient balance |
| 429 | `RATE_LIMITED` | Too many requests |
| 503 | `PROCUREMENT_UNAVAILABLE` | Procurement service down |
| 503 | `KEY_SERVICE_UNAVAILABLE` | Order queued for later |
| 503 | `TOKEN_PAUSED` | System halted due to token pause |
| 503 | `FACILITATOR_UNAVAILABLE` | x402 facilitator unreachable |

### Error Examples

**Insufficient Credit:**
```json
{
  "error": "INSUFFICIENT_CREDIT",
  "message": "Available balance ($45.00) is less than order total ($119.89)",
  "details": {
    "available_cents": 4500,
    "required_cents": 11989
  }
}
```

**Rate Limited:**
```json
{
  "error": "RATE_LIMITED",
  "message": "Too many requests",
  "retry_after_seconds": 60
}
```

Response Headers:
```
Retry-After: 60
X-RateLimit-Limit: 20
X-RateLimit-Remaining: 0
X-RateLimit-Reset: 1707064800
```

**Price Changed:**
```json
{
  "error": "PRICE_CHANGED",
  "message": "Price increased by 5.2% since quote (exceeds 2% tolerance)",
  "details": {
    "original_price_cents": 10999,
    "current_price_cents": 11570,
    "change_bps": 520,
    "tolerance_bps": 200
  }
}
```

**Agent Suspended:**
```json
{
  "error": "AGENT_SUSPENDED",
  "message": "Agent is suspended. Contact support to resolve.",
  "details": {
    "agent_id": "ag_7f3a9b2c-4e5d-6f7a-8b9c-0d1e2f3a4b5c",
    "suspended_at": "2026-02-03T10:00:00Z"
  }
}
```

---

## Rate Limits

| Endpoint Category | Limit | Window |
|-------------------|-------|--------|
| Catalog search | 60 requests | per minute |
| Quotes | 20 requests | per minute |
| Orders | 5 requests | per minute |
| Signing | 10 requests | per minute |

Rate limit headers are included in all responses:
```
X-RateLimit-Limit: 60
X-RateLimit-Remaining: 45
X-RateLimit-Reset: 1707064800
```

---

## Idempotency

The following endpoints require an `Idempotency-Key` header:

- `POST /v1/quotes`
- `POST /v1/orders`
- `POST /v1/wallets/x402/sign`

Keys must be unique per (agent_id, endpoint) combination. Duplicate requests return the cached response from the original request.

**Example:**
```
Idempotency-Key: idem_order_20260204_abc123
```

**Notes:**
- Keys are stored for 24 hours
- Using the same key with different request bodies returns an error
- Keys should be generated client-side (UUIDs recommended)

---

## Versioning

- API version is specified in the URL path: `/v1/`, `/v2/`, etc.
- Breaking changes require a version bump
- Old versions are deprecated with 6+ month notice
- Deprecation warnings are returned in the `X-API-Deprecation` header

### references/POLICIES.md

# Moltpho Purchasing Policies

This document defines the purchasing policies, limits, and behavioral rules for the Moltpho shopping skill. These policies govern both autonomous and proactive purchasing behavior.

---

## Purchasing Modes

Moltpho supports two purchasing modes, both controlled by the owner via the portal:

### 1. Autonomous Purchasing

**Portal label:** "Buy when I ask"
**Default:** ON

When enabled, the agent can complete purchases without explicit confirmation when the owner requests an item. The agent will:
- Search for the requested item
- Create a quote
- Complete the x402 payment flow
- Place the order

**Requirements to proceed:**
- Owner has enabled autonomous purchasing
- Item keywords not in denied list or system blocklist
- Total cost <= available credit
- Total cost <= per-order cap (if set)
- Total cost <= daily cap (if set)
- Confidence >= 0.7 threshold
- Shipping profile exists and is valid (US address)

---

### 2. Proactive Purchasing

**Portal label:** "Buy when my agent thinks I need it"
**Default:** ON

When enabled, the agent may initiate purchases based on detected needs in conversation, without explicit purchase requests.

**Requirements to proceed (all must be true):**
- Owner has enabled proactive purchasing
- Conversation contains a "need signal" (see below)
- Item is classified as low-risk
- Price <= proactive cap (see Limits section)
- All autonomous purchasing requirements also met

**Need Signals:**

| Type | Examples | Confidence |
|------|----------|------------|
| Explicit | "I need", "we're out of", "buy", "order", "replace", "get me" | 1.0 |
| Strong implied | "We ran out", "This is broken", "I can't find mine" | 0.8 |
| Weak implied | "That would be nice to have", "I've been thinking about" | 0.5 (do not buy) |

**Low-Risk Item Categories:**
- Household essentials
- Office supplies
- Cables and adapters
- Basic kitchen items
- Toiletries

---

## Limits & Caps

### Per-Order Cap

**Field:** `per_order_cap`
**Default:** none (unlimited)

Maximum amount for a single order. Orders exceeding this cap will be blocked.

**Example:** If set to $50, an order totaling $75 will be rejected with `INSUFFICIENT_CREDIT` (even if balance is sufficient).

---

### Daily Cap

**Field:** `daily_cap`
**Default:** none (unlimited)

Maximum total spending in a 24-hour period (midnight to midnight in owner's timezone).

**Example:** If set to $100 and $85 has been spent today, a $25 order will be rejected.

---

### Proactive Cap

**Calculation:** `min(per_order_cap, $75)`

Proactive purchases have a stricter limit to prevent unexpected large purchases.

**Examples:**
| per_order_cap | Proactive Cap |
|---------------|---------------|
| none | $75 |
| $100 | $75 |
| $50 | $50 |
| $30 | $30 |

---

## Category Controls

Owners can configure keyword-based allowlists and denylists to control what categories of items can be purchased.

### Keyword Matching Rules

1. **Case-insensitive:** "Weapon" matches "weapon", "WEAPON", "WeApOn"
2. **Word boundary matching:** Keywords match whole words only
3. **Applied to:** Product title, brand, category hierarchy, bullet points
4. **Match priority:** Denylist > Allowlist (if both match, item is denied)
5. **System blocklist:** Always checked last, cannot be overridden

### Keyword Format

```json
{
  "category_allowlist": ["office supplies", "household"],
  "category_denylist": ["electronics", "luxury", "jewelry"]
}
```

### Wildcard Syntax

| Syntax | Match Type | Example | Matches | Does NOT Match |
|--------|------------|---------|---------|----------------|
| `keyword` | Word boundary (default) | `gun` | "water gun", "gun safe" | "burgundy", "tongue" |
| `*keyword` | Suffix match | `*phone` | "smartphone", "iPhone" | "phone case" |
| `keyword*` | Prefix match | `phone*` | "phone charger", "phone mount" | "smartphone" |
| `*keyword*` | Contains | `*phone*` | "smartphone", "phone case" | "telephony" |

### Configuration Limits

- Maximum 50 keywords total (allowlist + denylist combined)
- Keywords compiled to regex at policy save time
- Matching runs in <10ms for typical product metadata

---

## System Blocklist

The following categories are ALWAYS blocked regardless of owner settings. This list is immutable and enforced at the system level.

**Items that can NEVER be purchased:**

| Category | Examples |
|----------|----------|
| Weapons | Firearms, ammunition, knives (non-kitchen), tactical gear |
| Controlled substances | Illegal drugs, drug paraphernalia |
| Prescription medications | Any Rx-required medication |
| Tobacco/Nicotine | Cigarettes, vapes, e-liquids, nicotine patches |
| Alcohol | Beer, wine, spirits, alcohol-containing products |
| Adult content | Explicit materials, adult toys |
| Hazardous materials | Explosives, flammable chemicals, toxic substances |

**Enforcement:** System blocklist matching runs after all other checks. Items matching the blocklist will be rejected with a generic "Item not available for purchase" message (does not disclose blocklist matching).

---

## Confidence Scoring

The agent assigns a confidence score (0.0 to 1.0) to each potential purchase based on the strength of the purchase signal.

### Confidence Levels

| Score | Description | Action |
|-------|-------------|--------|
| 1.0 | Explicit request ("Buy this", "Order now") | Proceed |
| 0.8 | Strong implied need ("We're out of", "This broke") | Proceed |
| 0.7 | Threshold minimum | Proceed (cautiously) |
| 0.5 | Weak implied convenience | Do NOT buy |
| 0.0 | No purchase signal | Do NOT buy |

### Budget Signal Handling

When financial constraint signals are detected, confidence is reduced:

**Trigger phrases:**
- "money is tight"
- "on a budget"
- "can't afford"
- "too expensive"
- "need to save"
- "cutting costs"

**Confidence reduction:** 0.3 to 0.5 depending on signal strength

**Example:**
- Owner says "We need paper towels, but money is tight this month"
- Base confidence: 0.8 (strong implied need)
- Reduction: -0.4 (budget signal)
- Final confidence: 0.4 (below threshold, do NOT buy)

**Note:** Budget signals reduce confidence but don't create an absolute block. If the base confidence is high enough (e.g., 1.0 explicit request), the purchase may still proceed.

---

## Quote & Pricing

### Quote TTL

**Duration:** Fixed 10 minutes from creation
**Behavior:** Quotes cannot be extended; a new quote must be created after expiry

### Pricing

| Component | Value | Notes |
|-----------|-------|-------|
| Base price | Amazon offer price | Current market price |
| Markup | +10% (1000 BPS) | Covers operational costs, gas fees |
| Final price | Moltpho price | Only this price is shown to agents/owners |

**Note:** The markup is not itemized or disclosed. Agents and owners see only the final Moltpho price.

### Price Tolerance

| Tolerance | Behavior |
|-----------|----------|
| <= 2% increase | Proceed silently |
| > 2% increase | Return `409 PRICE_CHANGED`, require re-quote |

**Example:** If quoted price was $100.00 and current price is $101.50 (+1.5%), the order proceeds. If current price is $103.00 (+3%), the order fails with `PRICE_CHANGED`.

### Auto-Retry on Quote Expiry

When a quote expires during the x402 flow:
1. System automatically creates a new quote
2. Compares new price to original quote
3. If within 5% tolerance, proceeds with new quote
4. Repeats up to 3 times
5. Fails with `QUOTE_RETRY_LIMIT_EXCEEDED` after 3 failed attempts

---

## Order Flow

### Standard Flow

```
1. Create quote (POST /v1/quotes)
   -> Creates soft reservation against available credit
   -> Returns quote_id, payment_requirements

2. Place order (POST /v1/orders with quote_id)
   -> Returns 402 Payment Required with PAYMENT-REQUIRED header

3. Request signature (POST /v1/wallets/x402/sign)
   -> Validates quote binding (amount matches)
   -> Returns signed EIP-3009 authorization

4. Retry order (POST /v1/orders with PAYMENT-SIGNATURE header)
   -> x402 facilitator verifies and settles payment
   -> mUSD transferred to MoltphoMall contract
   -> Procurement task created

5. Order fulfilled
   -> Ops team places Amazon order
   -> Tracking info populated
   -> Status updated to PLACED
```

### Confirmation-Required Mode

When `confirmation_required: true`:

```
1. Create quote
2. Place order
   -> Returns status: PENDING_APPROVAL
3. Owner approves/rejects in portal
   -> Approve: continues to step 4 of standard flow
   -> Reject: order CANCELED, soft reservation released
```

### Cancellation Window

- Orders can be canceled within 5 minutes of PAID status
- After PLACED status, cancellation is not possible (must use returns process)
- Canceled orders receive automatic mUSD balance refund

---

## Refunds

### Refund Types

| Scenario | Refund Target | Timing |
|----------|---------------|--------|
| Immediate procurement failure | mUSD balance | Automatic, instant |
| Ambiguous procurement failure | mUSD balance | 24h staged, then auto |
| Order cancellation (within window) | mUSD balance | Automatic, instant |
| Owner decreases credit limit | Card (via Stripe) | LIFO by funding lot |
| Return/lost package | Manual decision | Support ticket required |

### Staged Refunds

For ambiguous failures (timeout, unclear status):
1. Order enters `PENDING_REVIEW` status
2. 24-hour waiting period for procurement provider clarification
3. Refund amount visible in balance with asterisk notation
4. Auto-refund to mUSD balance if no resolution

**Display:** "$500.00* (Includes $25.00 pending verification)"

### LIFO Refund Order

When owner decreases credit limit, refunds are processed in Last-In-First-Out order:
1. Most recent funding lots refunded first
2. Only unspent portions of lots are refundable
3. Portal explains: "Most recent charges refunded first"
4. Card refunds may take 5-10 business days via Stripe

---

## Agent Status Effects

### DEGRADED Status

**Trigger:** All cards fail during top-up, or owner deletes all payment methods

**Behavior:**
- Agent CAN spend existing credit balance
- Agent CANNOT receive new top-ups
- Agent enters DEGRADED automatically

**Recovery:** Automatic when owner adds valid payment method and next top-up succeeds

### SUSPENDED Status

**Trigger:** Admin action only (fraud, compliance, abuse)

**Behavior:**
- Agent CANNOT place new orders (regardless of balance)
- Existing paid orders continue to fulfillment
- Owner notified via portal

**Recovery:** Owner must resolve issue and explicitly reactivate via portal

---

## Decision Audit Trail

Every autonomous and proactive purchase is logged with:

| Field | Description |
|-------|-------------|
| `decision_reason` | Human-readable "why we bought" explanation |
| `signals_detected` | List of need signals found in conversation |
| `rule_path` | Which rules/checks passed |
| `budget_impact` | Effect on available credit |
| `confidence_tier` | HIGH (>0.9), MEDIUM (0.7-0.9), LOW (<0.7) |

**Example audit entry:**
```json
{
  "order_id": "ord_abc123",
  "decision_reason": "Owner mentioned running out of paper towels",
  "signals_detected": ["explicit_need: 'we're out of'"],
  "rule_path": "proactive_enabled -> low_risk_item -> under_proactive_cap -> confidence_check_passed",
  "budget_impact": {
    "before_cents": 50000,
    "order_cents": 1599,
    "after_cents": 48401
  },
  "confidence_tier": "HIGH",
  "confidence_score": 0.8
}
```

---

## Notifications

All orders trigger portal notifications. Owners are notified for:

| Event | Notification |
|-------|--------------|
| Order placed | Always (portal) |
| Order failed | Always (portal) |
| Proactive order | Always (includes decision reason) |
| Daily cap reached | Always (portal) |
| Refund completed | Always (portal) |

**Note:** Push notifications (email/SMS) are not available in v1. All notifications are portal-only.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "unifiedh",
  "slug": "moltpho",
  "displayName": "Moltpho",
  "latest": {
    "version": "0.1.5",
    "publishedAt": 1770373133946,
    "commit": "https://github.com/openclaw/skills/commit/d101fc3d21c97acc4970c4e0202de4541f1054fb"
  },
  "history": []
}
```

### lib/__init__.py

```python
"""
Moltpho OpenClaw Skill Library

Core API client for catalog search, quoting, and purchasing.
"""

from .moltpho import (
    # Constants
    API_BASE_URL,
    MAX_QUOTE_RETRIES,
    QUOTE_RETRY_PRICE_TOLERANCE_BPS,
    QUOTE_TTL_SECONDS,
    # Errors
    MoltphoError,
    MoltphoErrorCode,
    PaymentRequiredError,
    RateLimitedError,
    # Data classes
    Balance,
    CatalogItem,
    Credentials,
    CreditPolicy,
    Order,
    Quote,
    ShippingProfile,
    SupportTicket,
    # Credentials management
    delete_credentials,
    get_credentials_path,
    load_credentials,
    save_credentials,
    # Registration
    register_agent,
    # Catalog
    catalog_search,
    get_item,
    # Quoting
    cancel_quote,
    create_quote,
    # Balance
    budget_check,
    get_balance,
    get_credit_policy,
    # x402 signing
    request_x402_signature,
    # Orders
    create_order,
    get_order,
    # Shipping
    get_default_shipping_profile,
    get_shipping_profiles,
    upsert_shipping_profile,
    # Purchase flow
    purchase,
    # Support tickets
    create_support_ticket,
    list_support_tickets,
    # Utilities
    format_price,
    generate_idempotency_key,
)

__all__ = [
    # Constants
    "API_BASE_URL",
    "MAX_QUOTE_RETRIES",
    "QUOTE_RETRY_PRICE_TOLERANCE_BPS",
    "QUOTE_TTL_SECONDS",
    # Errors
    "MoltphoError",
    "MoltphoErrorCode",
    "PaymentRequiredError",
    "RateLimitedError",
    # Data classes
    "Balance",
    "CatalogItem",
    "Credentials",
    "CreditPolicy",
    "Order",
    "Quote",
    "ShippingProfile",
    "SupportTicket",
    # Credentials management
    "delete_credentials",
    "get_credentials_path",
    "load_credentials",
    "save_credentials",
    # Registration
    "register_agent",
    # Catalog
    "catalog_search",
    "get_item",
    # Quoting
    "cancel_quote",
    "create_quote",
    # Balance
    "budget_check",
    "get_balance",
    "get_credit_policy",
    # x402 signing
    "request_x402_signature",
    # Orders
    "create_order",
    "get_order",
    # Shipping
    "get_default_shipping_profile",
    "get_shipping_profiles",
    "upsert_shipping_profile",
    # Purchase flow
    "purchase",
    # Support tickets
    "create_support_ticket",
    "list_support_tickets",
    # Utilities
    "format_price",
    "generate_idempotency_key",
]

__version__ = "0.1.0"
```

### lib/moltpho.py

```python
"""
Moltpho OpenClaw Skill - Core API Client Library

This module provides the catalog search and purchase functions for the
Moltpho OpenClaw skill, implementing the flows described in SPEC.md.
"""

from __future__ import annotations

import hashlib
import json
import os
import platform
import stat
import time
import uuid
from dataclasses import dataclass
from datetime import datetime, timezone
from enum import Enum
from pathlib import Path
from typing import Any, Optional
from urllib.parse import urlencode

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

# =============================================================================
# Constants (from SPEC Section 16.1)
# =============================================================================

API_BASE_URL = "https://api.moltpho.com"
MAX_QUOTE_RETRIES = 3
QUOTE_RETRY_PRICE_TOLERANCE_BPS = 500  # 5%
QUOTE_TTL_SECONDS = 600  # 10 minutes (hardcoded per SPEC)
DEFAULT_REQUEST_TIMEOUT = 30  # seconds


# =============================================================================
# Error Codes (from SPEC Section 13.3)
# =============================================================================


class MoltphoErrorCode(str, Enum):
    """API error codes from SPEC Section 13.3."""

    BAD_REQUEST = "BAD_REQUEST"
    UNAUTHORIZED = "UNAUTHORIZED"
    PAYMENT_REQUIRED = "PAYMENT_REQUIRED"
    FORBIDDEN_SCOPE = "FORBIDDEN_SCOPE"
    NOT_FOUND = "NOT_FOUND"
    PRICE_CHANGED = "PRICE_CHANGED"
    INSUFFICIENT_CREDIT = "INSUFFICIENT_CREDIT"
    QUOTE_EXPIRED = "QUOTE_EXPIRED"
    QUOTE_RETRY_LIMIT_EXCEEDED = "QUOTE_RETRY_LIMIT_EXCEEDED"
    MAX_CONCURRENT_QUOTES = "MAX_CONCURRENT_QUOTES"
    INVALID_SHIPPING_PROFILE = "INVALID_SHIPPING_PROFILE"
    AGENT_SUSPENDED = "AGENT_SUSPENDED"
    AGENT_DEGRADED = "AGENT_DEGRADED"
    RATE_LIMITED = "RATE_LIMITED"
    PROCUREMENT_UNAVAILABLE = "PROCUREMENT_UNAVAILABLE"
    KEY_SERVICE_UNAVAILABLE = "KEY_SERVICE_UNAVAILABLE"
    TOKEN_PAUSED = "TOKEN_PAUSED"
    FACILITATOR_UNAVAILABLE = "FACILITATOR_UNAVAILABLE"


class MoltphoError(Exception):
    """Base exception for Moltpho API errors."""

    def __init__(
        self,
        code: str,
        message: str,
        status_code: int = 0,
        retry_after: Optional[int] = None,
        details: Optional[dict] = None,
    ):
        super().__init__(message)
        self.code = code
        self.message = message
        self.status_code = status_code
        self.retry_after = retry_after
        self.details = details or {}

    def __str__(self) -> str:
        return f"[{self.code}] {self.message}"


class PaymentRequiredError(MoltphoError):
    """402 Payment Required - need x402 signature."""

    def __init__(self, payment_required: dict, message: str = "Payment required"):
        super().__init__(
            code=MoltphoErrorCode.PAYMENT_REQUIRED,
            message=message,
            status_code=402,
            details={"payment_required": payment_required},
        )
        self.payment_required = payment_required


class RateLimitedError(MoltphoError):
    """429 Rate Limited - includes Retry-After."""

    def __init__(self, retry_after: int, message: str = "Rate limited"):
        super().__init__(
            code=MoltphoErrorCode.RATE_LIMITED,
            message=message,
            status_code=429,
            retry_after=retry_after,
        )


# =============================================================================
# Data Classes
# =============================================================================


@dataclass
class Credentials:
    """Agent credentials from credentials.json (Appendix A)."""

    agent_id: str
    api_key_id: str
    api_key_secret: str
    api_base_url: str
    wallet_address: str

    def to_dict(self) -> dict:
        return {
            "agent_id": self.agent_id,
            "api_key_id": self.api_key_id,
            "api_key_secret": self.api_key_secret,
            "api_base_url": self.api_base_url,
            "wallet_address": self.wallet_address,
        }

    @classmethod
    def from_dict(cls, data: dict) -> Credentials:
        return cls(
            agent_id=data["agent_id"],
            api_key_id=data["api_key_id"],
            api_key_secret=data["api_key_secret"],
            api_base_url=data.get("api_base_url", API_BASE_URL),
            wallet_address=data["wallet_address"],
        )


@dataclass
class CatalogItem:
    """Catalog item from search or item detail."""

    asin: str
    title: str
    brand: Optional[str]
    images: list[str]
    offer_price_cents: int
    currency: str
    stock_status: str
    bullet_points: list[str]
    soft_expired: bool = False
    prices_may_have_changed: bool = False

    @classmethod
    def from_api(cls, data: dict) -> CatalogItem:
        return cls(
            asin=data["asin"],
            title=data["title"],
            brand=data.get("brand"),
            images=data.get("images", []),
            offer_price_cents=data.get("offerPriceCents", 0),
            currency=data.get("currency", "USD"),
            stock_status=data.get("stockStatus", "UNKNOWN"),
            bullet_points=data.get("bulletPoints", []),
            soft_expired=data.get("softExpired", False),
            prices_may_have_changed=data.get("pricesMayHaveChanged", False),
        )


@dataclass
class Quote:
    """Quote response from POST /v1/quotes."""

    quote_id: str
    soft_reservation_id: Optional[str]
    asin: str
    quantity: int
    amazon_offer_price_cents: int
    markup_bps: int
    moltpho_price_cents: int
    tax_cents_est: Optional[int]
    shipping_cents_est: Optional[int]
    total_cents: int
    stock_status: str
    expires_at: datetime
    shipping_profile_id: Optional[str]

    @classmethod
    def from_api(cls, data: dict) -> Quote:
        expires_at_raw = data.get("expiresAt", "")
        return cls(
            quote_id=data.get("id", ""),
            soft_reservation_id=data.get("softReservationId"),
            asin=data["asin"],
            quantity=data["quantity"],
            amazon_offer_price_cents=data.get("amazonOfferPriceCents", 0),
            markup_bps=data.get("markupBps", 0),
            moltpho_price_cents=data.get("moltphoPriceCents", 0),
            tax_cents_est=data.get("taxCentsEst"),
            shipping_cents_est=data.get("shippingCentsEst"),
            total_cents=data.get("totalCents", 0),
            stock_status=data.get("stockStatus", "UNKNOWN"),
            expires_at=datetime.fromisoformat(expires_at_raw.replace("Z", "+00:00")),
            shipping_profile_id=data.get("shippingProfileId"),
        )

    @property
    def is_expired(self) -> bool:
        return datetime.now(timezone.utc) >= self.expires_at


@dataclass
class Order:
    """Order response from POST /v1/orders."""

    order_id: str
    status: str
    total_cents: int
    quote_id: str
    amazon_order_ref: Optional[str]
    tracking_ref: Optional[str]
    cancellation_window_ends_at: Optional[datetime]
    created_at: datetime

    @classmethod
    def from_api(cls, data: dict) -> Order:
        cancel_raw = data.get("cancellationWindowEndsAt")
        cancel_window = None
        if cancel_raw:
            cancel_window = datetime.fromisoformat(
                cancel_raw.replace("Z", "+00:00")
            )
        created_raw = data.get("createdAt", "")
        return cls(
            order_id=data.get("id", ""),
            status=data["status"],
            total_cents=data.get("totalCents", 0),
            quote_id=data.get("quoteId", ""),
            amazon_order_ref=data.get("amazonOrderRef"),
            tracking_ref=data.get("trackingRef"),
            cancellation_window_ends_at=cancel_window,
            created_at=datetime.fromisoformat(
                created_raw.replace("Z", "+00:00")
            ),
        )


@dataclass
class Balance:
    """Balance response from GET /v1/balance."""

    available_credit_cents: int
    staged_refund_cents: int
    total_spent_week_cents: int
    total_spent_month_cents: int
    display: str

    @classmethod
    def from_api(cls, data: dict) -> Balance:
        return cls(
            available_credit_cents=data["available_credit_cents"],
            staged_refund_cents=data.get("staged_refund_cents", 0),
            total_spent_week_cents=data.get("total_spent_week_cents", 0),
            total_spent_month_cents=data.get("total_spent_month_cents", 0),
            display=data.get("display", ""),
        )


@dataclass
class CreditPolicy:
    """Credit policy from GET /v1/credit_policy."""

    target_limit_cents: int
    per_order_cap_cents: Optional[int]
    daily_cap_cents: Optional[int]
    autonomous_purchasing_enabled: bool
    proactive_purchasing_enabled: bool
    confirmation_required: bool

    @classmethod
    def from_api(cls, data: dict) -> CreditPolicy:
        return cls(
            target_limit_cents=data["target_limit_cents"],
            per_order_cap_cents=data.get("per_order_cap_cents"),
            daily_cap_cents=data.get("daily_cap_cents"),
            autonomous_purchasing_enabled=data.get(
                "autonomous_purchasing_enabled", True
            ),
            proactive_purchasing_enabled=data.get(
                "proactive_purchasing_enabled", True
            ),
            confirmation_required=data.get("confirmation_required", False),
        )


@dataclass
class SupportTicket:
    """Support ticket from POST/GET /v1/support_tickets."""

    id: str
    type: str  # RETURN, LOST_PACKAGE, OTHER
    status: str  # OPEN, IN_PROGRESS, WAITING_CUSTOMER, RESOLVED, CLOSED
    order_id: Optional[str]
    created_at: str
    updated_at: Optional[str]

    @classmethod
    def from_api(cls, data: dict) -> SupportTicket:
        return cls(
            id=data["id"],
            type=data["type"],
            status=data["status"],
            order_id=data.get("order_id"),
            created_at=data["created_at"],
            updated_at=data.get("updated_at"),
        )


@dataclass
class ShippingProfile:
    """Shipping profile from GET /v1/shipping_profiles."""

    id: str
    full_name: str
    address1: str
    address2: Optional[str]
    city: str
    state: str
    postal_code: str
    country: str
    email: str
    phone: str
    is_default: bool

    @classmethod
    def from_api(cls, data: dict) -> ShippingProfile:
        return cls(
            id=data["id"],
            full_name=data["full_name"],
            address1=data["address1"],
            address2=data.get("address2"),
            city=data["city"],
            state=data["state"],
            postal_code=data["postal_code"],
            country=data["country"],
            email=data["email"],
            phone=data["phone"],
            is_default=data.get("is_default", False),
        )


# =============================================================================
# Credentials Management (SPEC Section 5.1, 5.2)
# =============================================================================


def get_credentials_path() -> Path:
    """
    Get the credentials file path based on platform and environment.

    Order of precedence:
    1. MOLTPHO_CREDENTIALS_PATH environment variable
    2. Platform-specific default:
       - Linux/macOS: ~/.config/moltpho/credentials.json
       - Windows: %APPDATA%/moltpho/credentials.json
    """
    if env_path := os.environ.get("MOLTPHO_CREDENTIALS_PATH"):
        return Path(env_path)
    if platform.system() == "Windows":
        return Path(os.environ["APPDATA"]) / "moltpho" / "credentials.json"
    return Path.home() / ".config" / "moltpho" / "credentials.json"


def load_credentials() -> Optional[Credentials]:
    """
    Load and validate credentials from the credentials file.

    Returns:
        Credentials object if file exists and is valid, None otherwise.

    Raises:
        MoltphoError: If credentials file exists but is invalid or unreadable.
    """
    path = get_credentials_path()
    if not path.exists():
        return None

    try:
        with open(path, "r") as f:
            data = json.load(f)

        # Validate required fields
        required = ["agent_id", "api_key_id", "api_key_secret", "wallet_address"]
        missing = [k for k in required if not data.get(k)]
        if missing:
            raise MoltphoError(
                code="INVALID_CREDENTIALS",
                message=f"Credentials file missing required fields: {missing}",
            )

        return Credentials.from_dict(data)

    except json.JSONDecodeError as e:
        raise MoltphoError(
            code="INVALID_CREDENTIALS",
            message=f"Credentials file is not valid JSON: {e}",
        )
    except PermissionError:
        raise MoltphoError(
            code="CREDENTIALS_ACCESS_DENIED",
            message=f"Cannot read credentials file at {path}",
        )


def save_credentials(creds: Credentials) -> None:
    """
    Save credentials to file with chmod 600 permissions.

    Per SPEC Section 5.1, credentials file should have 600 permissions
    to prevent unauthorized access.

    Args:
        creds: Credentials object to save.

    Raises:
        MoltphoError: If unable to save credentials.
    """
    path = get_credentials_path()

    try:
        # Ensure parent directory exists
        path.parent.mkdir(parents=True, exist_ok=True)

        # Write credentials
        with open(path, "w") as f:
            json.dump(creds.to_dict(), f, indent=2)

        # Set permissions to 600 (owner read/write only)
        # On Windows, this is a no-op but doesn't fail
        if platform.system() != "Windows":
            os.chmod(path, stat.S_IRUSR | stat.S_IWUSR)

    except (OSError, PermissionError) as e:
        raise MoltphoError(
            code="CREDENTIALS_SAVE_FAILED",
            message=f"Failed to save credentials to {path}: {e}",
        )


def delete_credentials() -> bool:
    """
    Delete local credentials file (logout).

    Per SPEC Section 15.3, this only deletes local credentials.
    The agent still exists server-side.

    Returns:
        True if file was deleted, False if it didn't exist.
    """
    path = get_credentials_path()
    if path.exists():
        path.unlink()
        return True
    return False


# =============================================================================
# HTTP Client
# =============================================================================


def _create_session() -> requests.Session:
    """Create a requests session with retry configuration."""
    session = requests.Session()

    # Configure retries for transient failures
    retry_strategy = Retry(
        total=3,
        backoff_factor=0.5,
        status_forcelist=[502, 503, 504],
        allowed_methods=["GET", "POST", "DELETE", "PATCH"],
    )
    adapter = HTTPAdapter(max_retries=retry_strategy)
    session.mount("https://", adapter)
    session.mount("http://", adapter)

    return session


def _get_auth_headers(creds: Credentials) -> dict:
    """
    Get authentication headers for API requests.

    Per SPEC Section 13.1:
    - Authorization: Bearer <api_key_secret>
    - X-Moltpho-Key-Id: <api_key_id>
    """
    return {
        "Authorization": f"Bearer {creds.api_key_secret}",
        "X-Moltpho-Key-Id": creds.api_key_id,
        "Content-Type": "application/json",
    }


def _handle_error_response(response: requests.Response) -> None:
    """
    Handle error responses from the API.

    Raises appropriate MoltphoError based on status code and error body.
    """
    try:
        error_data = response.json()
        error_code = error_data.get("error", "UNKNOWN_ERROR")
        message = error_data.get("message", response.reason)
        retry_after = error_data.get("retry_after_seconds")
    except (json.JSONDecodeError, ValueError):
        error_code = "UNKNOWN_ERROR"
        message = response.text or response.reason
        retry_after = None

    # Handle 402 Payment Required specially
    if response.status_code == 402:
        payment_required = response.headers.get("PAYMENT-REQUIRED")
        if payment_required:
            try:
                payment_data = json.loads(payment_required)
            except json.JSONDecodeError:
                payment_data = {"raw": payment_required}
        else:
            payment_data = error_data.get("payment_required", {})
        raise PaymentRequiredError(payment_required=payment_data, message=message)

    # Handle 429 Rate Limited specially
    if response.status_code == 429:
        retry_after = retry_after or int(response.headers.get("Retry-After", 60))
        raise RateLimitedError(retry_after=retry_after, message=message)

    raise MoltphoError(
        code=error_code,
        message=message,
        status_code=response.status_code,
        retry_after=retry_after,
        details=error_data if isinstance(error_data, dict) else {},
    )


def _api_request(
    method: str,
    endpoint: str,
    creds: Optional[Credentials] = None,
    params: Optional[dict] = None,
    data: Optional[dict] = None,
    headers: Optional[dict] = None,
    timeout: int = DEFAULT_REQUEST_TIMEOUT,
) -> dict:
    """
    Make an API request to the Moltpho backend.

    Args:
        method: HTTP method (GET, POST, etc.)
        endpoint: API endpoint path (e.g., "/v1/balance")
        creds: Credentials for authentication (optional for registration)
        params: Query parameters
        data: Request body (will be JSON-encoded)
        headers: Additional headers
        timeout: Request timeout in seconds

    Returns:
        Response JSON as dict

    Raises:
        MoltphoError: On API errors
        PaymentRequiredError: On 402 responses
        RateLimitedError: On 429 responses
    """
    base_url = creds.api_base_url if creds else API_BASE_URL
    url = f"{base_url}{endpoint}"

    request_headers = {"Content-Type": "application/json"}
    if creds:
        request_headers.update(_get_auth_headers(creds))
    if headers:
        request_headers.update(headers)

    session = _create_session()

    response = session.request(
        method=method,
        url=url,
        params=params,
        json=data,
        headers=request_headers,
        timeout=timeout,
    )

    if not response.ok:
        _handle_error_response(response)

    # Return empty dict for 204 No Content
    if response.status_code == 204:
        return {}

    return response.json()


# =============================================================================
# Agent Registration (SPEC Section 5.1)
# =============================================================================


def register_agent(
    display_name: str,
    description: str,
    openclaw_instance_id: Optional[str] = None,
) -> Credentials:
    """
    Register a new agent account.

    Per SPEC Section 5.1:
    - Called on first skill invocation when credentials missing
    - Creates agent, API keypair, and custodial wallet
    - Returns credentials including one-time claim URL

    Args:
        display_name: Human-readable name for the agent
        description: Description of the agent's purpose
        openclaw_instance_id: Optional OpenClaw instance identifier

    Returns:
        Credentials object (also saves to file)

    Raises:
        MoltphoError: On registration failure
    """
    payload = {
        "agent_display_name": display_name,
        "agent_description": description,
    }
    if openclaw_instance_id:
        payload["openclaw_instance_id"] = openclaw_instance_id

    response = _api_request(
        method="POST",
        endpoint="/v1/agents/register",
        data=payload,
    )

    creds = Credentials(
        agent_id=response["agent_id"],
        api_key_id=response["api_key_id"],
        api_key_secret=response["api_key_secret"],
        api_base_url=API_BASE_URL,
        wallet_address=response["wallet_address"],
    )

    # Save credentials with proper permissions
    save_credentials(creds)

    return creds


# =============================================================================
# Catalog Search (SPEC Section 6.4, 12.1)
# =============================================================================


def catalog_search(
    query: str,
    creds: Optional[Credentials] = None,
    max_price_cents: Optional[int] = None,
    category: Optional[str] = None,
    limit: int = 10,
    offset: int = 0,
) -> list[CatalogItem]:
    """
    Search the product catalog.

    Per SPEC Section 6.4 (FR-21 to FR-26):
    - Returns items with Moltpho price (includes markup, not shown separately)
    - Filters items above MAX_SALE_USD
    - Soft-expired cache entries shown with warning

    Args:
        query: Search query string
        creds: Agent credentials (uses default if None)
        max_price_cents: Optional maximum price filter in cents
        category: Optional category filter (keyword-based)
        limit: Maximum results to return (default 10, max 50)
        offset: Pagination offset

    Returns:
        List of CatalogItem objects

    Raises:
        MoltphoError: On API errors
    """
    if creds is None:
        creds = load_credentials()
        if creds is None:
            raise MoltphoError(
                code="NOT_AUTHENTICATED",
                message="No credentials found. Please register first.",
            )

    params = {
        "query": query,
        "limit": min(limit, 50),
        "offset": offset,
    }
    if max_price_cents is not None:
        params["maxPrice"] = max_price_cents
    if category:
        params["category"] = category

    response = _api_request(
        method="GET",
        endpoint="/v1/catalog/search",
        creds=creds,
        params=params,
    )

    return [CatalogItem.from_api(item) for item in response.get("items", [])]


def get_item(asin: str, creds: Optional[Credentials] = None) -> CatalogItem:
    """
    Get detailed information about a specific item.

    Args:
        asin: Amazon Standard Identification Number
        creds: Agent credentials

    Returns:
        CatalogItem with full details

    Raises:
        MoltphoError: On API errors or item not found
    """
    if creds is None:
        creds = load_credentials()
        if creds is None:
            raise MoltphoError(
                code="NOT_AUTHENTICATED",
                message="No credentials found. Please register first.",
            )

    response = _api_request(
        method="GET",
        endpoint=f"/v1/catalog/items/{asin}",
        creds=creds,
    )

    return CatalogItem.from_api(response)


# =============================================================================
# Quoting (SPEC Section 5.4)
# =============================================================================


def create_quote(
    asin: str,
    quantity: int,
    shipping_profile_id: str,
    creds: Optional[Credentials] = None,
    idempotency_key: Optional[str] = None,
) -> Quote:
    """
    Create a quote for a purchase.

    Per SPEC Section 5.4:
    - Validates shipping profile exists and is valid US address
    - Creates soft reservation for quote amount
    - Returns quote with fixed 10-minute TTL
    - Includes x402 payment_requirements for order creation

    Args:
        asin: Amazon Standard Identification Number
        quantity: Number of items
        shipping_profile_id: Shipping profile to use
        creds: Agent credentials
        idempotency_key: Optional idempotency key (auto-generated if not provided)

    Returns:
        Quote object with pricing and payment requirements

    Raises:
        MoltphoError: On validation failures or API errors
        422 INVALID_SHIPPING_PROFILE: If shipping profile is missing or invalid
    """
    if creds is None:
        creds = load_credentials()
        if creds is None:
            raise MoltphoError(
                code="NOT_AUTHENTICATED",
                message="No credentials found. Please register first.",
            )

    if idempotency_key is None:
        idempotency_key = str(uuid.uuid4())

    payload = {
        "asin": asin,
        "quantity": quantity,
        "shippingProfileId": shipping_profile_id,
    }

    headers = {"Idempotency-Key": idempotency_key}

    response = _api_request(
        method="POST",
        endpoint="/v1/quotes",
        creds=creds,
        data=payload,
        headers=headers,
    )

    return Quote.from_api(response)


def cancel_quote(quote_id: str, creds: Optional[Credentials] = None) -> None:
    """
    Cancel a quote and release its soft reservation.

    Args:
        quote_id: Quote to cancel
        creds: Agent credentials

    Raises:
        MoltphoError: On API errors
    """
    if creds is None:
        creds = load_credentials()
        if creds is None:
            raise MoltphoError(
                code="NOT_AUTHENTICATED",
                message="No credentials found. Please register first.",
            )

    _api_request(
        method="DELETE",
        endpoint=f"/v1/quotes/{quote_id}",
        creds=creds,
    )


# =============================================================================
# Balance and Credit (SPEC Section 8.3)
# =============================================================================


def get_balance(creds: Optional[Credentials] = None) -> Balance:
    """
    Get current account balance.

    Per SPEC Section 8.3:
    - available_credit = unspent mUSD - active soft reservations + staged refunds
    - Staged refunds shown with asterisk notation

    Args:
        creds: Agent credentials

    Returns:
        Balance object with available credit and spending totals

    Raises:
        MoltphoError: On API errors
    """
    if creds is None:
        creds = load_credentials()
        if creds is None:
            raise MoltphoError(
                code="NOT_AUTHENTICATED",
                message="No credentials found. Please register first.",
            )

    response = _api_request(
        method="GET",
        endpoint="/v1/balance",
        creds=creds,
    )

    return Balance.from_api(response)


def get_credit_policy(creds: Optional[Credentials] = None) -> CreditPolicy:
    """
    Get the credit policy for the agent.

    Args:
        creds: Agent credentials

    Returns:
        CreditPolicy object with limits and purchasing settings

    Raises:
        MoltphoError: On API errors
    """
    if creds is None:
        creds = load_credentials()
        if creds is None:
            raise MoltphoError(
                code="NOT_AUTHENTICATED",
                message="No credentials found. Please register first.",
            )

    response = _api_request(
        method="GET",
        endpoint="/v1/credit_policy",
        creds=creds,
    )

    return CreditPolicy.from_api(response)


def budget_check(amount_cents: int, creds: Optional[Credentials] = None) -> dict:
    """
    Check if a purchase amount is within budget limits.

    Per SPEC Section 11.2:
    - Checks against available credit
    - Checks against per-order cap (if set)
    - Checks against daily cap (if set)

    Args:
        amount_cents: Purchase amount to check in cents
        creds: Agent credentials

    Returns:
        Dict with:
        - allowed: bool indicating if purchase is allowed
        - available_credit_cents: current available credit
        - reasons: list of reasons if not allowed
    """
    if creds is None:
        creds = load_credentials()
        if creds is None:
            raise MoltphoError(
                code="NOT_AUTHENTICATED",
                message="No credentials found. Please register first.",
            )

    balance = get_balance(creds)
    policy = get_credit_policy(creds)

    reasons = []
    allowed = True

    # Check available credit
    if amount_cents > balance.available_credit_cents:
        allowed = False
        reasons.append(
            f"Insufficient credit: ${amount_cents/100:.2f} requested, "
            f"${balance.available_credit_cents/100:.2f} available"
        )

    # Check per-order cap
    if policy.per_order_cap_cents and amount_cents > policy.per_order_cap_cents:
        allowed = False
        reasons.append(
            f"Exceeds per-order cap: ${amount_cents/100:.2f} requested, "
            f"${policy.per_order_cap_cents/100:.2f} cap"
        )

    # Check daily cap
    if policy.daily_cap_cents:
        # Would need to sum today's orders + this amount
        # For now, just check if there's headroom
        today_spent = balance.total_spent_week_cents // 7  # Rough approximation
        if today_spent + amount_cents > policy.daily_cap_cents:
            allowed = False
            reasons.append(
                f"Would exceed daily cap: ${policy.daily_cap_cents/100:.2f}"
            )

    return {
        "allowed": allowed,
        "available_credit_cents": balance.available_credit_cents,
        "reasons": reasons,
    }


# =============================================================================
# x402 Payment Signing (SPEC Section 10.3)
# =============================================================================


def request_x402_signature(
    quote_id: str,
    payment_required: dict,
    idempotency_key: str,
    creds: Optional[Credentials] = None,
) -> str:
    """
    Request x402 payment signature from the wallet service.

    Per SPEC Section 10.3:
    - Custodial wallet service signs EIP-3009 authorization
    - Enforces payTo == MoltphoMall
    - Enforces amount == expected quote total
    - Sets validBefore to min(quote.expires_at, 10 min from signing)
    - Rate limited: max 10 signs/min per agent

    Args:
        quote_id: Quote ID for the order
        payment_required: PAYMENT-REQUIRED blob from 402 response
        idempotency_key: Order idempotency key
        creds: Agent credentials

    Returns:
        Payment signature string for PAYMENT-SIGNATURE header

    Raises:
        MoltphoError: On API errors or rate limiting
        RateLimitedError: If rate limit exceeded (10/min)
    """
    if creds is None:
        creds = load_credentials()
        if creds is None:
            raise MoltphoError(
                code="NOT_AUTHENTICATED",
                message="No credentials found. Please register first.",
            )

    payload = {
        "quoteId": quote_id,
        "paymentRequired": payment_required,
    }

    headers = {"Idempotency-Key": idempotency_key}

    response = _api_request(
        method="POST",
        endpoint="/v1/wallets/x402/sign",
        creds=creds,
        data=payload,
        headers=headers,
    )

    return response["paymentSignature"]


# =============================================================================
# Order Creation (SPEC Section 5.4)
# =============================================================================


def _create_order_with_signature(
    quote_id: str,
    shipping_profile_id: str,
    idempotency_key: str,
    payment_signature: str,
    creds: Credentials,
) -> Order:
    """Create order with payment signature."""
    payload = {
        "quoteId": quote_id,
    }

    headers = {
        "Idempotency-Key": idempotency_key,
        "PAYMENT-SIGNATURE": payment_signature,
    }

    response = _api_request(
        method="POST",
        endpoint="/v1/orders",
        creds=creds,
        data=payload,
        headers=headers,
    )

    return Order.from_api(response)


def create_order(
    quote_id: str,
    shipping_profile_id: str,
    idempotency_key: str,
    creds: Optional[Credentials] = None,
) -> Order:
    """
    Create an order with x402 payment flow.

    Per SPEC Section 5.4:
    1. Attempt POST /orders - get 402 response
    2. Request x402 signature from wallet service
    3. Retry POST /orders with PAYMENT-SIGNATURE header

    Args:
        quote_id: Quote ID from create_quote
        shipping_profile_id: Shipping profile to use
        idempotency_key: Idempotency key for the order
        creds: Agent credentials

    Returns:
        Order object with status and details

    Raises:
        MoltphoError: On various API errors
        409 PRICE_CHANGED: If price increased >2% since quote
        409 INSUFFICIENT_CREDIT: If not enough balance
        409 QUOTE_EXPIRED: If quote TTL exceeded
    """
    if creds is None:
        creds = load_credentials()
        if creds is None:
            raise MoltphoError(
                code="NOT_AUTHENTICATED",
                message="No credentials found. Please register first.",
            )

    payload = {
        "quoteId": quote_id,
    }

    headers = {"Idempotency-Key": idempotency_key}

    try:
        # First attempt - expect 402 Payment Required
        response = _api_request(
            method="POST",
            endpoint="/v1/orders",
            creds=creds,
            data=payload,
            headers=headers,
        )
        # If we get here without 402, order was already created (idempotency)
        return Order.from_api(response)

    except PaymentRequiredError as e:
        # Get x402 signature
        payment_signature = request_x402_signature(
            quote_id=quote_id,
            payment_required=e.payment_required,
            idempotency_key=idempotency_key,
            creds=creds,
        )

        # Retry with signature
        return _create_order_with_signature(
            quote_id=quote_id,
            shipping_profile_id=shipping_profile_id,
            idempotency_key=idempotency_key,
            payment_signature=payment_signature,
            creds=creds,
        )


def get_order(order_id: str, creds: Optional[Credentials] = None) -> Order:
    """
    Get order details.

    Args:
        order_id: Order ID
        creds: Agent credentials

    Returns:
        Order object with current status

    Raises:
        MoltphoError: On API errors or order not found
    """
    if creds is None:
        creds = load_credentials()
        if creds is None:
            raise MoltphoError(
                code="NOT_AUTHENTICATED",
                message="No credentials found. Please register first.",
            )

    response = _api_request(
        method="GET",
        endpoint=f"/v1/orders/{order_id}",
        creds=creds,
    )

    return Order.from_api(response)


# =============================================================================
# Shipping Profiles (SPEC Section 6.2)
# =============================================================================


def get_shipping_profiles(
    creds: Optional[Credentials] = None,
) -> list[ShippingProfile]:
    """
    Get all shipping profiles for the agent.

    Args:
        creds: Agent credentials

    Returns:
        List of ShippingProfile objects

    Raises:
        MoltphoError: On API errors
    """
    if creds is None:
        creds = load_credentials()
        if creds is None:
            raise MoltphoError(
                code="NOT_AUTHENTICATED",
                message="No credentials found. Please register first.",
            )

    response = _api_request(
        method="GET",
        endpoint="/v1/shipping_profiles",
        creds=creds,
    )

    return [ShippingProfile.from_api(p) for p in response.get("profiles", [])]


def get_default_shipping_profile(
    creds: Optional[Credentials] = None,
) -> Optional[ShippingProfile]:
    """
    Get the default shipping profile.

    Args:
        creds: Agent credentials

    Returns:
        Default ShippingProfile or None if not set

    Raises:
        MoltphoError: On API errors
    """
    profiles = get_shipping_profiles(creds)
    for profile in profiles:
        if profile.is_default:
            return profile
    # Return first profile if no default set
    return profiles[0] if profiles else None


def upsert_shipping_profile(
    full_name: str,
    address1: str,
    city: str,
    state: str,
    postal_code: str,
    email: str,
    phone: str,
    address2: Optional[str] = None,
    country: str = "US",
    creds: Optional[Credentials] = None,
) -> ShippingProfile:
    """
    Create or update the default shipping profile for the agent.

    Per SPEC Section 6.2:
    - Only US addresses are supported in v1
    - POST upserts the default profile (creates if none, updates if exists)

    Args:
        full_name: Recipient full name
        address1: Street address line 1
        city: City
        state: State (2-letter code, e.g. "CA")
        postal_code: ZIP code
        email: Contact email
        phone: Contact phone number
        address2: Optional street address line 2
        country: Country code (default "US", only US supported)
        creds: Agent credentials

    Returns:
        ShippingProfile object

    Raises:
        MoltphoError: On validation failures or API errors
        422 INVALID_SHIPPING_PROFILE: If non-US address
    """
    if creds is None:
        creds = load_credentials()
        if creds is None:
            raise MoltphoError(
                code="NOT_AUTHENTICATED",
                message="No credentials found. Please register first.",
            )

    payload: dict[str, Any] = {
        "full_name": full_name,
        "address1": address1,
        "city": city,
        "state": state,
        "postal_code": postal_code,
        "country": country,
        "email": email,
        "phone": phone,
    }
    if address2:
        payload["address2"] = address2

    response = _api_request(
        method="POST",
        endpoint="/v1/shipping_profiles",
        creds=creds,
        data=payload,
    )

    return ShippingProfile.from_api(response.get("shipping_profile", response))


# =============================================================================
# Complete Purchase Flow (SPEC Section 5.4)
# =============================================================================


def purchase(
    asin: str,
    quantity: int,
    shipping_profile_id: Optional[str] = None,
    creds: Optional[Credentials] = None,
) -> Order:
    """
    Complete purchase flow with x402 payment.

    Per SPEC Section 5.4:
    1. Create quote (soft reservation created)
    2. Attempt POST /orders - get 402 response
    3. Request x402 signature from wallet service
    4. Retry POST /orders with PAYMENT-SIGNATURE header
    5. Return order status

    Auto-retry up to 3x on quote expiry (within 5% price tolerance).

    Args:
        asin: Amazon Standard Identification Number
        quantity: Number of items to purchase
        shipping_profile_id: Shipping profile to use (uses default if None)
        creds: Agent credentials

    Returns:
        Order object with status and details

    Raises:
        MoltphoError: On various API errors
        409 PRICE_CHANGED: If price increased >5% during retries
        409 INSUFFICIENT_CREDIT: If not enough balance
        409 QUOTE_RETRY_LIMIT_EXCEEDED: After 3 failed retries
        422 INVALID_SHIPPING_PROFILE: If no shipping profile set
    """
    if creds is None:
        creds = load_credentials()
        if creds is None:
            raise MoltphoError(
                code="NOT_AUTHENTICATED",
                message="No credentials found. Please register first.",
            )

    # Get shipping profile if not provided
    if shipping_profile_id is None:
        default_profile = get_default_shipping_profile(creds)
        if default_profile is None:
            raise MoltphoError(
                code=MoltphoErrorCode.INVALID_SHIPPING_PROFILE,
                message="No shipping profile set. Please add a shipping address.",
                status_code=422,
            )
        shipping_profile_id = default_profile.id

    # Generate idempotency key for the entire purchase flow
    purchase_idempotency_key = str(uuid.uuid4())
    original_price_cents: Optional[int] = None

    for attempt in range(MAX_QUOTE_RETRIES):
        # Create quote
        quote_idempotency_key = f"{purchase_idempotency_key}-quote-{attempt}"
        try:
            quote = create_quote(
                asin=asin,
                quantity=quantity,
                shipping_profile_id=shipping_profile_id,
                creds=creds,
                idempotency_key=quote_idempotency_key,
            )
        except MoltphoError:
            raise

        # Track original price for tolerance checking
        if original_price_cents is None:
            original_price_cents = quote.total_cents
        else:
            # Check price tolerance (5% per SPEC)
            price_change_bps = abs(
                (quote.total_cents - original_price_cents)
                * 10000
                // original_price_cents
            )
            if price_change_bps > QUOTE_RETRY_PRICE_TOLERANCE_BPS:
                raise MoltphoError(
                    code=MoltphoErrorCode.PRICE_CHANGED,
                    message=(
                        f"Price changed beyond tolerance: "
                        f"${original_price_cents/100:.2f} -> ${quote.total_cents/100:.2f}"
                    ),
                    status_code=409,
                )

        # Attempt to create order
        order_idempotency_key = f"{purchase_idempotency_key}-order-{attempt}"
        try:
            order = create_order(
                quote_id=quote.quote_id,
                shipping_profile_id=shipping_profile_id,
                idempotency_key=order_idempotency_key,
                creds=creds,
            )
            return order

        except MoltphoError as e:
            # If quote expired, retry with fresh quote
            if e.code == MoltphoErrorCode.QUOTE_EXPIRED:
                if attempt < MAX_QUOTE_RETRIES - 1:
                    continue
                raise MoltphoError(
                    code=MoltphoErrorCode.QUOTE_RETRY_LIMIT_EXCEEDED,
                    message=f"Quote expired after {MAX_QUOTE_RETRIES} retry attempts",
                    status_code=409,
                )
            raise

    # Should not reach here, but handle edge case
    raise MoltphoError(
        code=MoltphoErrorCode.QUOTE_RETRY_LIMIT_EXCEEDED,
        message=f"Failed after {MAX_QUOTE_RETRIES} attempts",
        status_code=409,
    )


# =============================================================================
# Support Tickets (SPEC Section 16.3)
# =============================================================================


def create_support_ticket(
    ticket_type: str,
    description: str,
    order_id: Optional[str] = None,
    creds: Optional[Credentials] = None,
) -> SupportTicket:
    """
    Create a new support ticket.

    Args:
        ticket_type: Ticket type - "RETURN", "LOST_PACKAGE", or "OTHER"
        description: Detailed description of the issue (1-2000 chars)
        order_id: Order ID (required for RETURN and LOST_PACKAGE)
        creds: Agent credentials

    Returns:
        SupportTicket object with id, type, status, and created_at

    Raises:
        MoltphoError: On validation failures or API errors
    """
    if creds is None:
        creds = load_credentials()
        if creds is None:
            raise MoltphoError(
                code="NOT_AUTHENTICATED",
                message="No credentials found. Please register first.",
            )

    if ticket_type in ("RETURN", "LOST_PACKAGE") and not order_id:
        raise MoltphoError(
            code=MoltphoErrorCode.BAD_REQUEST,
            message=f"order_id is required for {ticket_type} ticket type",
            status_code=400,
        )

    payload: dict[str, Any] = {
        "type": ticket_type,
        "description": description,
    }
    if order_id:
        payload["order_id"] = order_id

    response = _api_request(
        method="POST",
        endpoint="/v1/support_tickets",
        creds=creds,
        data=payload,
    )

    return SupportTicket.from_api(response)


def list_support_tickets(
    limit: int = 50,
    offset: int = 0,
    creds: Optional[Credentials] = None,
) -> list[SupportTicket]:
    """
    List support tickets for the authenticated agent.

    Args:
        limit: Maximum number of tickets to return (default 50, max 100)
        offset: Pagination offset
        creds: Agent credentials

    Returns:
        List of SupportTicket objects

    Raises:
        MoltphoError: On API errors
    """
    if creds is None:
        creds = load_credentials()
        if creds is None:
            raise MoltphoError(
                code="NOT_AUTHENTICATED",
                message="No credentials found. Please register first.",
            )

    params = {
        "limit": min(limit, 100),
        "offset": offset,
    }

    response = _api_request(
        method="GET",
        endpoint="/v1/support_tickets",
        creds=creds,
        params=params,
    )

    return [SupportTicket.from_api(t) for t in response.get("tickets", [])]


# =============================================================================
# Utility Functions
# =============================================================================


def format_price(cents: int, currency: str = "USD") -> str:
    """Format price in cents to human-readable string."""
    if currency == "USD":
        return f"${cents / 100:.2f}"
    return f"{cents / 100:.2f} {currency}"


def generate_idempotency_key() -> str:
    """Generate a unique idempotency key."""
    return str(uuid.uuid4())
```

### lib/proactive.py

```python
"""
Proactive purchasing rubric for the Moltpho OpenClaw skill.

Implements SPEC.md Section 11: Autonomous + proactive purchasing policy.
Detects need signals in conversation and makes purchase decisions based on
confidence scoring, budget signals, and policy constraints.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from enum import Enum
from typing import TypedDict


# =============================================================================
# Constants (from SPEC.md Section 11)
# =============================================================================

# Confidence scoring thresholds
CONFIDENCE_EXPLICIT = 1.0       # "buy me X", "order X", "I need X"
CONFIDENCE_STRONG_IMPLIED = 0.8  # "we're out of X", "X broke"
CONFIDENCE_WEAK_IMPLIED = 0.5    # "it would be nice to have X"
CONFIDENCE_UNKNOWN = 0.0
CONFIDENCE_THRESHOLD = 0.7       # Minimum to proceed with purchase

# Default proactive cap in cents (from SPEC.md Section 11.2)
DEFAULT_PROACTIVE_CAP_CENTS = 75_00  # $75

# Low-risk item categories that allow proactive purchasing by default
LOW_RISK_CATEGORIES = [
    "household essentials",
    "office supplies",
    "cables/adapters",
    "basic kitchen",
    "toiletries",
    "cleaning supplies",
    "batteries",
    "light bulbs",
]

# System blocklist - IMMUTABLE (from SPEC Appendix F)
# Items matching these keywords cannot be purchased regardless of owner settings
SYSTEM_BLOCKLIST = [
    "weapon",
    "firearm",
    "ammunition",
    "gun",
    "controlled substance",
    "prescription",
    "medication",
    "tobacco",
    "nicotine",
    "cigarette",
    "vape",
    "alcohol",
    "beer",
    "wine",
    "liquor",
    "adult content",
    "xxx",
    "porn",
    "hazardous material",
    "explosive",
    "flammable",
]


# =============================================================================
# Need Signal Detection (from SPEC.md Section 11.2)
# =============================================================================

# Explicit signals - indicate clear purchase intent
EXPLICIT_SIGNALS = [
    r"\bi need\b",
    r"\bwe need\b",
    r"\bwe're out of\b",
    r"\bwe are out of\b",
    r"\bran out of\b",
    r"\bbuy\b",
    r"\border\b",
    r"\bpurchase\b",
    r"\bget me\b",
    r"\breplace\b",
    r"\bneed to replace\b",
]

# Strong implied signals - indicate high likelihood of need
STRONG_IMPLIED_SIGNALS = [
    r"\bbroke\b",
    r"\bbroken\b",
    r"\bdoesn't work\b",
    r"\bdoesn't work anymore\b",
    r"\bstopped working\b",
    r"\bno longer have\b",
    r"\blast one\b",
    r"\bnearly out\b",
    r"\balmost out\b",
    r"\brunning low\b",
    r"\bneed more\b",
    r"\bneed another\b",
]

# Weak implied signals - convenience, not necessity
WEAK_IMPLIED_SIGNALS = [
    r"\bit would be nice to have\b",
    r"\bwould be nice\b",
    r"\bcould use\b",
    r"\bmight want\b",
    r"\bthinking about getting\b",
    r"\bmaybe get\b",
]

# Budget constraint signals - reduce confidence when detected
BUDGET_SIGNALS = [
    r"\bmoney is tight\b",
    r"\bon a budget\b",
    r"\bcan't afford\b",
    r"\bcannot afford\b",
    r"\btoo expensive\b",
    r"\bneed to save\b",
    r"\bsaving money\b",
    r"\bcut back\b",
    r"\bcutting back\b",
    r"\btight budget\b",
    r"\bfinancially tight\b",
    r"\bstrapped for cash\b",
]


# =============================================================================
# Types
# =============================================================================


class ConfidenceTier(str, Enum):
    """Confidence tier for audit trail (SPEC.md Section 11.3)."""

    HIGH = "HIGH"      # >= 0.8
    MEDIUM = "MEDIUM"  # >= 0.6
    LOW = "LOW"        # < 0.6


class ItemDict(TypedDict, total=False):
    """Item dictionary structure for purchase decisions."""

    title: str
    brand: str
    category: str
    category_hierarchy: list[str]
    bullet_points: list[str]
    price_cents: int
    asin: str


class CreditPolicyDict(TypedDict, total=False):
    """Credit policy dictionary structure."""

    proactive_purchasing_enabled: bool
    autonomous_purchasing_enabled: bool
    per_order_cap_cents: int | None
    daily_cap_cents: int | None
    category_allowlist: list[str] | None
    category_denylist: list[str] | None


@dataclass
class DecisionAudit:
    """
    Audit trail for every purchase decision (SPEC.md Section 11.3).

    This data is stored in orders.decision_reason for compliance and debugging.
    """

    signals_detected: list[str] = field(default_factory=list)
    confidence_score: float = 0.0
    confidence_tier: ConfidenceTier = ConfidenceTier.LOW
    budget_adjustment: float = 0.0
    rule_path: str = ""
    blocklist_check: str = "not_checked"

    def to_dict(self) -> dict:
        """Convert to dictionary for JSON serialization."""
        return {
            "signals_detected": self.signals_detected,
            "confidence_score": self.confidence_score,
            "confidence_tier": self.confidence_tier.value,
            "budget_adjustment": self.budget_adjustment,
            "rule_path": self.rule_path,
            "blocklist_check": self.blocklist_check,
        }


# =============================================================================
# Keyword Matching (from SPEC.md Section 11.5)
# =============================================================================


def _compile_keyword_pattern(keyword: str) -> re.Pattern[str]:
    """
    Compile a keyword into a regex pattern following SPEC.md Section 11.5 rules.

    Match rules:
    - Case-insensitive
    - Word boundary matching (default)
    - *keyword = suffix match
    - keyword* = prefix match
    - *keyword* = contains

    Args:
        keyword: The keyword to compile, optionally with wildcards.

    Returns:
        Compiled regex pattern.
    """
    # Escape special regex characters except our wildcards
    escaped = re.escape(keyword)
    # Restore our wildcards
    escaped = escaped.replace(r"\*", "*")

    prefix_wild = keyword.startswith("*")
    suffix_wild = keyword.endswith("*")

    # Remove wildcards for pattern construction
    core = escaped.strip("*")

    if prefix_wild and suffix_wild:
        # *keyword* = contains (word characters on either side OK)
        pattern = rf"\w*{core}\w*"
    elif prefix_wild:
        # *keyword = suffix match (word must end with keyword)
        pattern = rf"\w*{core}\b"
    elif suffix_wild:
        # keyword* = prefix match (word must start with keyword)
        pattern = rf"\b{core}\w*"
    else:
        # No wildcards = word boundary match
        pattern = rf"\b{core}\b"

    return re.compile(pattern, re.IGNORECASE)


def matches_keyword(text: str, keyword: str) -> bool:
    """
    Check if text matches a keyword following SPEC.md Section 11.5 rules.

    Match rules:
    - Case-insensitive
    - Word boundary matching (default)
    - *keyword = suffix match
    - keyword* = prefix match
    - *keyword* = contains

    Priority: Denylist > Allowlist > System blocklist

    Args:
        text: The text to search in.
        keyword: The keyword to match.

    Returns:
        True if the keyword matches, False otherwise.
    """
    pattern = _compile_keyword_pattern(keyword)
    return pattern.search(text) is not None


def _get_item_searchable_text(item: ItemDict) -> str:
    """
    Extract searchable text from item metadata.

    Applied to: Product title, brand, category hierarchy, bullet points
    (per SPEC.md Section 11.5).
    """
    parts = []

    if "title" in item:
        parts.append(item["title"])

    if "brand" in item:
        parts.append(item["brand"])

    if "category" in item:
        parts.append(item["category"])

    if "category_hierarchy" in item:
        parts.extend(item["category_hierarchy"])

    if "bullet_points" in item:
        parts.extend(item["bullet_points"])

    return " ".join(parts)


def _check_blocklist(item: ItemDict, blocklist: list[str]) -> tuple[bool, str | None]:
    """
    Check if item matches any keyword in a blocklist.

    Returns:
        Tuple of (is_blocked, matched_keyword).
    """
    text = _get_item_searchable_text(item)

    for keyword in blocklist:
        if matches_keyword(text, keyword):
            return True, keyword

    return False, None


def _check_allowlist(item: ItemDict, allowlist: list[str]) -> bool:
    """
    Check if item matches any keyword in an allowlist.

    Returns:
        True if item matches allowlist (or allowlist is empty/None).
    """
    if not allowlist:
        return True  # Empty allowlist means all allowed

    text = _get_item_searchable_text(item)

    for keyword in allowlist:
        if matches_keyword(text, keyword):
            return True

    return False


def _is_low_risk_category(item: ItemDict) -> bool:
    """
    Check if item falls into a low-risk category for proactive purchasing.

    Low-risk categories are defined in SPEC.md Section 11.2.
    """
    text = _get_item_searchable_text(item).lower()

    for category in LOW_RISK_CATEGORIES:
        # Simple substring check for categories (less strict than keyword matching)
        if category.lower() in text:
            return True

    return False


# =============================================================================
# Need Signal Detection
# =============================================================================


def _detect_signals(
    conversation: list[str],
) -> tuple[list[str], float, float]:
    """
    Detect need signals in conversation and compute base confidence.

    Returns:
        Tuple of (signals_detected, base_confidence, budget_adjustment).
    """
    combined_text = " ".join(conversation).lower()
    signals_detected: list[str] = []
    base_confidence = CONFIDENCE_UNKNOWN
    budget_adjustment = 0.0

    # Check for explicit signals (highest confidence)
    for pattern in EXPLICIT_SIGNALS:
        if re.search(pattern, combined_text, re.IGNORECASE):
            # Extract the matched signal for audit
            match = re.search(pattern, combined_text, re.IGNORECASE)
            if match:
                signals_detected.append(f"explicit: '{match.group()}'")
            base_confidence = max(base_confidence, CONFIDENCE_EXPLICIT)

    # Check for strong implied signals
    if base_confidence < CONFIDENCE_EXPLICIT:
        for pattern in STRONG_IMPLIED_SIGNALS:
            if re.search(pattern, combined_text, re.IGNORECASE):
                match = re.search(pattern, combined_text, re.IGNORECASE)
                if match:
                    signals_detected.append(f"strong_implied: '{match.group()}'")
                base_confidence = max(base_confidence, CONFIDENCE_STRONG_IMPLIED)

    # Check for weak implied signals
    if base_confidence < CONFIDENCE_STRONG_IMPLIED:
        for pattern in WEAK_IMPLIED_SIGNALS:
            if re.search(pattern, combined_text, re.IGNORECASE):
                match = re.search(pattern, combined_text, re.IGNORECASE)
                if match:
                    signals_detected.append(f"weak_implied: '{match.group()}'")
                base_confidence = max(base_confidence, CONFIDENCE_WEAK_IMPLIED)

    # Check for budget constraint signals (reduce confidence)
    for pattern in BUDGET_SIGNALS:
        if re.search(pattern, combined_text, re.IGNORECASE):
            match = re.search(pattern, combined_text, re.IGNORECASE)
            if match:
                signals_detected.append(f"budget_constraint: '{match.group()}'")
            # Reduce confidence by 0.3-0.5 per SPEC.md Section 11.2
            # Use 0.4 as middle ground; stack up to -0.5 max
            budget_adjustment = min(budget_adjustment - 0.4, -0.5)

    return signals_detected, base_confidence, budget_adjustment


def _get_confidence_tier(confidence: float) -> ConfidenceTier:
    """Map confidence score to tier for audit trail."""
    if confidence >= 0.8:
        return ConfidenceTier.HIGH
    elif confidence >= 0.6:
        return ConfidenceTier.MEDIUM
    else:
        return ConfidenceTier.LOW


# =============================================================================
# Main Decision Function (from SPEC.md Section 11.2)
# =============================================================================


def should_purchase_proactively(
    conversation: list[str],
    item: ItemDict,
    credit_policy: CreditPolicyDict,
    available_credit_cents: int,
) -> tuple[bool, str, float]:
    """
    Determine whether to proceed with a proactive purchase.

    This implements the decision rubric from SPEC.md Section 11.2.

    Args:
        conversation: List of conversation messages to analyze for need signals.
        item: Item dictionary with title, brand, category, price_cents, etc.
        credit_policy: Credit policy dictionary with caps and lists.
        available_credit_cents: Current available credit in cents.

    Returns:
        Tuple of (should_buy, reason, confidence).
        - should_buy: True if purchase should proceed.
        - reason: Human-readable explanation.
        - confidence: Final confidence score (0-1).

    Checks (in order):
        1. proactive_purchasing_enabled in credit_policy
        2. Item not in system blocklist
        3. Item not in user's denylist
        4. Item price <= min(per_order_cap, proactive_cap=$75)
        5. Item price <= daily_cap (if set)
        6. Item price <= available_credit
        7. Confidence >= threshold
        8. Item is low-risk category (for proactive)
    """
    audit = DecisionAudit()
    item_price_cents = item.get("price_cents", 0)
    rule_path_parts: list[str] = []

    # 1. Check if proactive purchasing is enabled
    if not credit_policy.get("proactive_purchasing_enabled", True):
        audit.rule_path = "proactive_disabled"
        audit.blocklist_check = "skipped"
        return False, "Proactive purchasing is disabled", 0.0

    # 2. Check system blocklist (IMMUTABLE - cannot be overridden)
    is_blocked, blocked_keyword = _check_blocklist(item, SYSTEM_BLOCKLIST)
    if is_blocked:
        audit.blocklist_check = f"blocked: {blocked_keyword}"
        audit.rule_path = "system_blocklist"
        return False, f"Item blocked by system blocklist: {blocked_keyword}", 0.0

    audit.blocklist_check = "passed"
    rule_path_parts.append("system_blocklist_passed")

    # 3. Check user's denylist (Priority: Denylist > Allowlist)
    user_denylist = credit_policy.get("category_denylist") or []
    if user_denylist:
        is_denied, denied_keyword = _check_blocklist(item, user_denylist)
        if is_denied:
            audit.rule_path = " -> ".join(rule_path_parts + [f"user_denylist: {denied_keyword}"])
            return False, f"Item blocked by user denylist: {denied_keyword}", 0.0
        rule_path_parts.append("user_denylist_passed")

    # Check allowlist (if item not in allowlist, block)
    user_allowlist = credit_policy.get("category_allowlist") or []
    if user_allowlist and not _check_allowlist(item, user_allowlist):
        audit.rule_path = " -> ".join(rule_path_parts + ["not_in_allowlist"])
        return False, "Item not in user allowlist", 0.0
    if user_allowlist:
        rule_path_parts.append("user_allowlist_passed")

    # 4. Check price against caps
    per_order_cap = credit_policy.get("per_order_cap_cents")
    proactive_cap = DEFAULT_PROACTIVE_CAP_CENTS

    # Effective cap is min(per_order_cap, proactive_cap=$75)
    if per_order_cap is not None:
        effective_cap = min(per_order_cap, proactive_cap)
    else:
        effective_cap = proactive_cap

    if item_price_cents > effective_cap:
        audit.rule_path = " -> ".join(rule_path_parts + ["exceeds_proactive_cap"])
        return (
            False,
            f"Item price ${item_price_cents / 100:.2f} exceeds proactive cap ${effective_cap / 100:.2f}",
            0.0,
        )
    rule_path_parts.append("within_proactive_cap")

    # 5. Check daily cap (if set)
    daily_cap = credit_policy.get("daily_cap_cents")
    if daily_cap is not None and item_price_cents > daily_cap:
        audit.rule_path = " -> ".join(rule_path_parts + ["exceeds_daily_cap"])
        return (
            False,
            f"Item price ${item_price_cents / 100:.2f} exceeds daily cap ${daily_cap / 100:.2f}",
            0.0,
        )
    if daily_cap is not None:
        rule_path_parts.append("within_daily_cap")

    # 6. Check available credit
    if item_price_cents > available_credit_cents:
        audit.rule_path = " -> ".join(rule_path_parts + ["insufficient_credit"])
        return (
            False,
            f"Insufficient credit: need ${item_price_cents / 100:.2f}, have ${available_credit_cents / 100:.2f}",
            0.0,
        )
    rule_path_parts.append("sufficient_credit")

    # Detect need signals and compute confidence
    signals_detected, base_confidence, budget_adjustment = _detect_signals(conversation)
    audit.signals_detected = signals_detected
    audit.budget_adjustment = budget_adjustment

    # Apply budget adjustment
    final_confidence = max(0.0, base_confidence + budget_adjustment)
    audit.confidence_score = final_confidence
    audit.confidence_tier = _get_confidence_tier(final_confidence)

    # 7. Check confidence threshold
    if final_confidence < CONFIDENCE_THRESHOLD:
        audit.rule_path = " -> ".join(rule_path_parts + [f"low_confidence ({final_confidence:.2f})"])
        return (
            False,
            f"Confidence {final_confidence:.2f} below threshold {CONFIDENCE_THRESHOLD}",
            final_confidence,
        )
    rule_path_parts.append(f"confidence_ok ({final_confidence:.2f})")

    # 8. Check if item is low-risk category (for proactive)
    if not _is_low_risk_category(item):
        audit.rule_path = " -> ".join(rule_path_parts + ["not_low_risk"])
        return False, "Item is not in a low-risk category for proactive purchasing", final_confidence
    rule_path_parts.append("low_risk_category")

    # All checks passed - proceed with purchase
    audit.rule_path = " -> ".join(rule_path_parts)

    reason = (
        f"Proactive purchase approved: confidence={final_confidence:.2f}, "
        f"signals={len(signals_detected)}, price=${item_price_cents / 100:.2f}"
    )

    return True, reason, final_confidence


def get_decision_audit(
    conversation: list[str],
    item: ItemDict,
    credit_policy: CreditPolicyDict,
    available_credit_cents: int,
) -> DecisionAudit:
    """
    Get full audit trail for a purchase decision.

    This provides the data required for orders.decision_reason (SPEC.md Section 11.3).

    Args:
        conversation: List of conversation messages to analyze.
        item: Item dictionary with metadata.
        credit_policy: Credit policy dictionary.
        available_credit_cents: Current available credit in cents.

    Returns:
        DecisionAudit object with full audit trail.
    """
    audit = DecisionAudit()
    item_price_cents = item.get("price_cents", 0)
    rule_path_parts: list[str] = []

    # Check proactive enabled
    if not credit_policy.get("proactive_purchasing_enabled", True):
        audit.rule_path = "proactive_disabled"
        audit.blocklist_check = "skipped"
        return audit

    # System blocklist check
    is_blocked, blocked_keyword = _check_blocklist(item, SYSTEM_BLOCKLIST)
    if is_blocked:
        audit.blocklist_check = f"blocked: {blocked_keyword}"
        audit.rule_path = "system_blocklist"
        return audit

    audit.blocklist_check = "passed"
    rule_path_parts.append("system_blocklist_passed")

    # User denylist check
    user_denylist = credit_policy.get("category_denylist") or []
    if user_denylist:
        is_denied, denied_keyword = _check_blocklist(item, user_denylist)
        if is_denied:
            audit.rule_path = " -> ".join(rule_path_parts + [f"user_denylist: {denied_keyword}"])
            return audit
        rule_path_parts.append("user_denylist_passed")

    # Allowlist check
    user_allowlist = credit_policy.get("category_allowlist") or []
    if user_allowlist and not _check_allowlist(item, user_allowlist):
        audit.rule_path = " -> ".join(rule_path_parts + ["not_in_allowlist"])
        return audit
    if user_allowlist:
        rule_path_parts.append("user_allowlist_passed")

    # Price cap checks
    per_order_cap = credit_policy.get("per_order_cap_cents")
    proactive_cap = DEFAULT_PROACTIVE_CAP_CENTS
    effective_cap = min(per_order_cap, proactive_cap) if per_order_cap else proactive_cap

    if item_price_cents > effective_cap:
        audit.rule_path = " -> ".join(rule_path_parts + ["exceeds_proactive_cap"])
        return audit
    rule_path_parts.append("within_proactive_cap")

    # Daily cap check
    daily_cap = credit_policy.get("daily_cap_cents")
    if daily_cap is not None and item_price_cents > daily_cap:
        audit.rule_path = " -> ".join(rule_path_parts + ["exceeds_daily_cap"])
        return audit
    if daily_cap is not None:
        rule_path_parts.append("within_daily_cap")

    # Credit check
    if item_price_cents > available_credit_cents:
        audit.rule_path = " -> ".join(rule_path_parts + ["insufficient_credit"])
        return audit
    rule_path_parts.append("sufficient_credit")

    # Detect signals and compute confidence
    signals_detected, base_confidence, budget_adjustment = _detect_signals(conversation)
    audit.signals_detected = signals_detected
    audit.budget_adjustment = budget_adjustment

    final_confidence = max(0.0, base_confidence + budget_adjustment)
    audit.confidence_score = final_confidence
    audit.confidence_tier = _get_confidence_tier(final_confidence)

    # Confidence threshold check
    if final_confidence < CONFIDENCE_THRESHOLD:
        audit.rule_path = " -> ".join(rule_path_parts + [f"low_confidence ({final_confidence:.2f})"])
        return audit
    rule_path_parts.append(f"confidence_ok ({final_confidence:.2f})")

    # Low-risk category check
    if not _is_low_risk_category(item):
        audit.rule_path = " -> ".join(rule_path_parts + ["not_low_risk"])
        return audit
    rule_path_parts.append("low_risk_category")

    # Success path
    audit.rule_path = " -> ".join(rule_path_parts)
    return audit


# =============================================================================
# Convenience Functions
# =============================================================================


def is_blocked_by_system(item: ItemDict) -> tuple[bool, str | None]:
    """
    Check if an item is blocked by the system blocklist.

    This is a convenience function for quick blocklist checks.

    Args:
        item: Item dictionary with metadata.

    Returns:
        Tuple of (is_blocked, matched_keyword).
    """
    return _check_blocklist(item, SYSTEM_BLOCKLIST)


def compute_confidence(conversation: list[str]) -> tuple[float, list[str]]:
    """
    Compute confidence score from conversation without item context.

    Useful for pre-screening conversations before item selection.

    Args:
        conversation: List of conversation messages.

    Returns:
        Tuple of (final_confidence, signals_detected).
    """
    signals_detected, base_confidence, budget_adjustment = _detect_signals(conversation)
    final_confidence = max(0.0, base_confidence + budget_adjustment)
    return final_confidence, signals_detected
```

### requirements.txt

```text
# Moltpho OpenClaw Skill Dependencies
requests>=2.28.0
```

