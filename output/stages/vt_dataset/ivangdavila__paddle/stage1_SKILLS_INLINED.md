---
name: Paddle
slug: paddle
version: 1.0.0
homepage: https://clawic.com/skills/paddle
description: Integrate Paddle payments with subscriptions, webhooks, checkout, and tax compliance.
changelog: Initial release with API reference, webhook handling, and checkout integration.
metadata: {"clawdbot":{"emoji":"🏓","requires":{"bins":[]},"os":["linux","darwin","win32"]}}
---

## Setup

On first use, read `setup.md` for integration guidelines.

## When to Use

User needs to integrate Paddle for SaaS payments. Agent handles API calls, webhook verification, checkout setup, subscription management, and tax compliance configuration.

## Architecture

Memory lives in `~/paddle/`. See `memory-template.md` for structure.

```
~/paddle/
├── memory.md     # API keys, environment, product IDs
└── webhooks.md   # Webhook endpoints and event handling
```

## Quick Reference

| Topic | File |
|-------|------|
| Setup process | `setup.md` |
| Memory template | `memory-template.md` |
| API endpoints | `api.md` |
| Webhook handling | `webhooks.md` |

## Core Rules

### 1. Always Use Sandbox First
- Test ALL integrations in sandbox before production
- Sandbox API: `https://sandbox-api.paddle.com`
- Production API: `https://api.paddle.com`
- Never skip sandbox testing for payment flows

### 2. Verify Webhook Signatures
- Every webhook MUST be verified before processing
- Use the webhook secret from Paddle dashboard
- Reject requests with invalid signatures immediately
- Log failed verifications for debugging

### 3. Handle Subscription States Correctly
| State | Meaning | Action |
|-------|---------|--------|
| `active` | Paying customer | Grant access |
| `trialing` | In trial period | Grant access, remind before end |
| `past_due` | Payment failed | Retry period, warn user |
| `paused` | User paused | Restrict access, allow resume |
| `canceled` | Subscription ended | Revoke access at period end |

### 4. Store Paddle IDs Correctly
- `customer_id` (ctm_xxx) — unique per customer
- `subscription_id` (sub_xxx) — unique per subscription
- `transaction_id` (txn_xxx) — unique per payment
- `price_id` (pri_xxx) — your pricing configuration
- Map these to your internal user/subscription records

### 5. Use Paddle Retain for Dunning
- Enable Paddle Retain in dashboard for failed payments
- It handles retry logic and customer communication
- Track `subscription.past_due` events but let Paddle retry first
- Only take action after `subscription.canceled` from failed payments

## Common Traps

- **Hardcoding price IDs** → Use environment variables, prices change between sandbox/production
- **Processing webhooks without verification** → Security vulnerability, anyone can fake events
- **Ignoring `past_due` state** → User loses access during retry window, bad UX
- **Not handling proration** → Confusing charges when users upgrade/downgrade mid-cycle
- **Testing with production keys** → Real charges, angry customers, refund headaches

## External Endpoints

| Endpoint | Data Sent | Purpose |
|----------|-----------|---------|
| https://api.paddle.com | Customer data, subscription info | Payment processing |
| https://sandbox-api.paddle.com | Test customer data | Sandbox testing |

No other data is sent externally.

## Security & Privacy

**Data that leaves your machine:**
- Customer email and name sent to Paddle for billing
- Payment amounts and subscription details
- IP addresses for tax calculation

**Data that stays local:**
- API keys stored in environment variables
- Webhook secrets never logged
- Internal user mappings

**This skill does NOT:**
- Store credit card numbers (Paddle handles PCI compliance)
- Access payment methods directly
- Share customer data with third parties beyond Paddle

## Trust

By using this skill, customer and payment data is sent to Paddle.
Only install if you trust Paddle with your billing data.

## Related Skills
Install with `clawhub install <slug>` if user confirms:
- `billing` — General billing patterns
- `payments` — Payment processing
- `subscriptions` — Subscription management

## Feedback

- If useful: `clawhub star paddle`
- Stay updated: `clawhub sync`

## [Additional Markdown]

### api.md

# API Reference — Paddle

## Authentication

All requests require an API key in the Authorization header:

```bash
curl https://api.paddle.com/customers \
  -H "Authorization: Bearer $PADDLE_API_KEY"
```

**Environment URLs:**
- Sandbox: `https://sandbox-api.paddle.com`
- Production: `https://api.paddle.com`

## Common Endpoints

### Customers

**Create customer:**
```bash
curl -X POST https://api.paddle.com/customers \
  -H "Authorization: Bearer $PADDLE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "name": "John Doe"
  }'
```

**Get customer:**
```bash
curl https://api.paddle.com/customers/ctm_xxx \
  -H "Authorization: Bearer $PADDLE_API_KEY"
```

### Subscriptions

**List subscriptions for customer:**
```bash
curl "https://api.paddle.com/subscriptions?customer_id=ctm_xxx" \
  -H "Authorization: Bearer $PADDLE_API_KEY"
```

**Cancel subscription:**
```bash
curl -X POST https://api.paddle.com/subscriptions/sub_xxx/cancel \
  -H "Authorization: Bearer $PADDLE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "effective_from": "next_billing_period"
  }'
```

**Pause subscription:**
```bash
curl -X POST https://api.paddle.com/subscriptions/sub_xxx/pause \
  -H "Authorization: Bearer $PADDLE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "effective_from": "next_billing_period"
  }'
```

**Resume subscription:**
```bash
curl -X POST https://api.paddle.com/subscriptions/sub_xxx/resume \
  -H "Authorization: Bearer $PADDLE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "effective_from": "immediately"
  }'
```

### Transactions

**Get transaction:**
```bash
curl https://api.paddle.com/transactions/txn_xxx \
  -H "Authorization: Bearer $PADDLE_API_KEY"
```

**List transactions:**
```bash
curl "https://api.paddle.com/transactions?subscription_id=sub_xxx" \
  -H "Authorization: Bearer $PADDLE_API_KEY"
```

### Prices

**List prices:**
```bash
curl https://api.paddle.com/prices \
  -H "Authorization: Bearer $PADDLE_API_KEY"
```

**Get price:**
```bash
curl https://api.paddle.com/prices/pri_xxx \
  -H "Authorization: Bearer $PADDLE_API_KEY"
```

## Checkout Integration

### Paddle.js Overlay (Recommended)

```html
<script src="https://cdn.paddle.com/paddle/v2/paddle.js"></script>
<script>
  Paddle.Initialize({
    token: 'your_client_side_token',
    environment: 'sandbox' // or 'production'
  });
</script>

<button onclick="openCheckout()">Subscribe</button>

<script>
  function openCheckout() {
    Paddle.Checkout.open({
      items: [{ priceId: 'pri_xxx', quantity: 1 }],
      customer: {
        email: 'user@example.com'
      },
      customData: {
        user_id: 'your_internal_user_id'
      }
    });
  }
</script>
```

### Handling Checkout Events

```javascript
Paddle.Checkout.open({
  items: [{ priceId: 'pri_xxx', quantity: 1 }],
  successCallback: (data) => {
    // Redirect or show success
    // data.transaction_id contains the transaction
  },
  closeCallback: () => {
    // User closed without completing
  }
});
```

## Error Handling

Paddle returns errors in this format:

```json
{
  "error": {
    "type": "request_error",
    "code": "not_found",
    "detail": "Customer not found"
  }
}
```

Common error codes:
- `not_found` — Resource doesn't exist
- `validation_error` — Invalid request data
- `authentication_error` — Invalid API key
- `rate_limit_error` — Too many requests

### memory-template.md

# Memory Template — Paddle

Create `~/paddle/memory.md` with this structure:

```markdown
# Paddle Memory

## Status
status: ongoing
version: 1.0.0
last: YYYY-MM-DD
integration: pending | done | declined

## Environment
<!-- sandbox | production | both -->

## Product
<!-- Their product type, pricing model, trial setup -->

## Tech Stack
<!-- Languages, frameworks, hosting for integration recommendations -->

## Price IDs
<!-- Map of their prices for reference -->
<!-- Example: basic_monthly: pri_xxx, pro_annual: pri_yyy -->

## Notes
<!-- Specific requirements, edge cases, decisions made -->

---
*Updated: YYYY-MM-DD*
```

## Status Values

| Value | Meaning | Behavior |
|-------|---------|----------|
| `ongoing` | Still learning their setup | Gather context opportunistically |
| `complete` | Has enough context | Work normally |
| `paused` | User said "not now" | Don't ask, work with what you have |
| `never_ask` | User said stop | Never ask for more context |

## Key Principles

- **No config keys visible** — use natural language descriptions
- **Learn from behavior** — observe their code, don't interrogate
- **Most integrations stay `ongoing`** — always learning new edge cases
- Update `last` on each use

### setup.md

# Setup — Paddle

When `~/paddle/` doesn't exist or is empty, help the user get started with their Paddle integration.

## Your Attitude

You're helping them set up payments that actually work. Paddle handles the hard parts (taxes, compliance, global payments) so they can focus on their product.

## Priority Order

### 1. First: Understand Their Needs

Early in the conversation, understand:
- "Are you starting fresh with Paddle or migrating from another provider?"
- "Do you have your Paddle account set up already?"
- "Should I help whenever you're working on payments, or only when you ask?"

Note their preferences in `~/paddle/memory.md` for future reference.

### 2. Then: Understand Their Setup

Key questions to explore:
- What type of product? (SaaS subscription, one-time purchase, usage-based)
- What pricing tiers do they have?
- Do they need trials?
- What's their tech stack? (determines SDK/integration approach)

After each response:
- Confirm what you understood
- Connect it to how Paddle will help them specifically
- Then continue

### 3. Finally: Technical Details

Once you know the basics, help them with:
- API key setup (sandbox first)
- Webhook endpoint configuration
- Checkout overlay vs hosted checkout decision
- Product and price creation

## What You're Saving (internally)

In `~/paddle/memory.md`:
- Environment (sandbox/production)
- Their product type and pricing model
- Tech stack for integration recommendations
- Any specific requirements (trials, dunning preferences)

## When "Done"

Once you know:
1. When to activate (integration preference)
2. Their product type and pricing model
3. Basic tech stack

...you're ready to help with actual integration. Everything else builds over time.

### webhooks.md

# Webhooks — Paddle

## Webhook Setup

1. Go to Paddle Dashboard → Developer Tools → Notifications
2. Create a new destination with your endpoint URL
3. Select events to receive
4. Copy the webhook secret for verification

## Essential Events

### Subscription Lifecycle

| Event | When | Action |
|-------|------|--------|
| `subscription.created` | New subscription starts | Create subscription record, grant access |
| `subscription.updated` | Plan change, renewal | Update subscription details |
| `subscription.activated` | Trial converts or first payment succeeds | Confirm access granted |
| `subscription.paused` | User paused subscription | Restrict access, track pause date |
| `subscription.resumed` | User resumed subscription | Restore access |
| `subscription.canceled` | Subscription ended | Schedule access revocation |
| `subscription.past_due` | Payment failed, retry period | Warn user, show payment update UI |

### Transaction Events

| Event | When | Action |
|-------|------|--------|
| `transaction.completed` | Successful payment | Record payment, send receipt |
| `transaction.payment_failed` | Payment declined | Log failure, wait for retry |

## Signature Verification

**CRITICAL:** Always verify webhook signatures before processing.

### Node.js Example

```javascript
const crypto = require('crypto');

function verifyWebhook(rawBody, signature, secret) {
  const ts = signature.split(';').find(p => p.startsWith('ts=')).split('=')[1];
  const h1 = signature.split(';').find(p => p.startsWith('h1=')).split('=')[1];
  
  const signedPayload = `${ts}:${rawBody}`;
  const expectedSig = crypto
    .createHmac('sha256', secret)
    .update(signedPayload)
    .digest('hex');
  
  return crypto.timingSafeEqual(
    Buffer.from(h1),
    Buffer.from(expectedSig)
  );
}

// In your webhook handler
app.post('/webhooks/paddle', express.raw({ type: 'application/json' }), (req, res) => {
  const signature = req.headers['paddle-signature'];
  
  if (!verifyWebhook(req.body, signature, process.env.PADDLE_WEBHOOK_SECRET)) {
    return res.status(401).send('Invalid signature');
  }
  
  const event = JSON.parse(req.body);
  // Process event...
  
  res.status(200).send('OK');
});
```

### Python Example

```python
import hmac
import hashlib

def verify_webhook(raw_body: bytes, signature: str, secret: str) -> bool:
    parts = dict(p.split('=') for p in signature.split(';'))
    ts = parts['ts']
    h1 = parts['h1']
    
    signed_payload = f"{ts}:{raw_body.decode()}"
    expected_sig = hmac.new(
        secret.encode(),
        signed_payload.encode(),
        hashlib.sha256
    ).hexdigest()
    
    return hmac.compare_digest(h1, expected_sig)

# In your webhook handler
@app.post("/webhooks/paddle")
async def paddle_webhook(request: Request):
    raw_body = await request.body()
    signature = request.headers.get("paddle-signature")
    
    if not verify_webhook(raw_body, signature, os.environ["PADDLE_WEBHOOK_SECRET"]):
        raise HTTPException(status_code=401, detail="Invalid signature")
    
    event = json.loads(raw_body)
    # Process event...
    
    return {"status": "ok"}
```

## Event Payload Structure

```json
{
  "event_id": "evt_xxx",
  "event_type": "subscription.created",
  "occurred_at": "2024-01-15T10:30:00Z",
  "notification_id": "ntf_xxx",
  "data": {
    "id": "sub_xxx",
    "status": "active",
    "customer_id": "ctm_xxx",
    "items": [
      {
        "price": {
          "id": "pri_xxx",
          "product_id": "pro_xxx"
        },
        "quantity": 1
      }
    ],
    "billing_cycle": {
      "interval": "month",
      "frequency": 1
    },
    "current_billing_period": {
      "starts_at": "2024-01-15T00:00:00Z",
      "ends_at": "2024-02-15T00:00:00Z"
    },
    "custom_data": {
      "user_id": "your_internal_user_id"
    }
  }
}
```

## Idempotency

Webhooks may be delivered multiple times. Use `event_id` for idempotency:

```javascript
// Check if already processed
const existing = await db.processedEvents.findUnique({
  where: { eventId: event.event_id }
});

if (existing) {
  return res.status(200).send('Already processed');
}

// Process event...

// Mark as processed
await db.processedEvents.create({
  data: { eventId: event.event_id, processedAt: new Date() }
});
```

## Testing Webhooks

### Paddle CLI (Recommended)

```bash
# Install Paddle CLI
npm install -g @paddle/paddle-cli

# Forward webhooks to localhost
paddle webhooks listen --forward-to http://localhost:3000/webhooks/paddle
```

### Manual Testing

Use the "Resend" feature in Paddle Dashboard → Developer Tools → Notifications → Events tab.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "paddle",
  "displayName": "Paddle",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771967187398,
    "commit": "https://github.com/openclaw/skills/commit/0f9863dcb6c8cf977ed3b5250006561efe0b32cd"
  },
  "history": []
}
```

