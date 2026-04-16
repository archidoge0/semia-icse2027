---
name: Billing
slug: billing
version: 1.0.0
description: Build payment integrations, subscription management, and invoicing systems with webhook handling, tax compliance, and revenue recognition.
metadata: {"clawdbot":{"emoji":"💳","requires":{"bins":[]},"os":["linux","darwin","win32"]}}
---

## When to Use

User needs to implement or debug payment processing, subscription lifecycles, invoicing, or revenue operations. Agent handles Stripe/Paddle integration, webhook architecture, multi-currency, tax compliance, chargebacks, usage-based billing, marketplace splits, and revenue recognition patterns.

## Quick Reference

| Topic | File |
|-------|------|
| Stripe integration | `stripe.md` |
| Webhooks & events | `webhooks.md` |
| Subscription lifecycle | `subscriptions.md` |
| Invoice generation | `invoicing.md` |
| Tax compliance | `tax.md` |
| Usage-based billing | `usage-billing.md` |
| Chargebacks & disputes | `disputes.md` |
| Marketplace payments | `marketplace.md` |
| Revenue recognition | `revenue-recognition.md` |

## Core Rules

### 1. Money in Smallest Units, Always
- Stripe/most PSPs use cents: `amount: 1000` = $10.00
- Store amounts as integers, NEVER floats (floating-point math fails)
- Always clarify currency in variable names: `amount_cents_usd`
- Different currencies have different decimal places (JPY has 0, KWD has 3)

### 2. Webhook Security is Non-Negotiable
- ALWAYS verify signatures before processing (`Stripe-Signature` header)
- Store `event_id` and check idempotency — webhooks duplicate
- Events arrive out of order — design state machines, not sequential flows
- Use raw request body for signature verification, not parsed JSON
- See `webhooks.md` for implementation patterns

### 3. Subscription State Machine
Critical states and transitions:
| State | Meaning | Access |
|-------|---------|--------|
| `trialing` | Free trial period | ✅ Full |
| `active` | Paid and current | ✅ Full |
| `past_due` | Payment failed, retrying | ⚠️ Grace period |
| `canceled` | Will end at period end | ✅ Until period_end |
| `unpaid` | Exhausted retries | ❌ None |

Never grant access based on `status === 'active'` alone — check `current_period_end`.

### 4. Cancel vs Delete: Revenue at Stake
- `cancel_at_period_end: true` → Access until period ends, stops renewal
- `subscription.delete()` → Immediate termination, possible refund
- Confusing these loses revenue OR creates angry customers
- Default to cancel-at-period-end; immediate delete only when requested

### 5. Proration Requires Explicit Choice
When changing plans mid-cycle:
| Mode | Behavior | Use When |
|------|----------|----------|
| `create_prorations` | Credit unused, charge new | Standard upgrades |
| `none` | Change at renewal only | Downgrades |
| `always_invoice` | Immediate charge/credit | Enterprise billing |

Never rely on PSP defaults — specify explicitly every time.

### 6. Race Conditions Are Guaranteed
`customer.subscription.updated` fires BEFORE `invoice.paid` frequently.
- Design for eventual consistency
- Use database transactions for access changes
- Idempotent handlers that can safely reprocess
- Status checks before granting/revoking access

### 7. Tax Compliance Is Not Optional
| Scenario | Action |
|----------|--------|
| Same country | Charge local VAT/sales tax |
| EU B2B + valid VAT | 0% reverse charge (verify via VIES) |
| EU B2C | MOSS — charge buyer's country VAT |
| US | Sales tax varies by 11,000+ jurisdictions |
| Export (non-EU) | 0% typically |

Missing required invoice fields = legally invalid invoice. See `tax.md`.

### 8. PCI-DSS: Never Touch Card Data
- NEVER store PAN, CVV, or magnetic stripe data
- Only store PSP tokens (`pm_*`, `cus_*`)
- Tokenization happens client-side (Stripe.js, Elements)
- Even "last 4 digits + expiry" is PCI scope if stored together
- See `disputes.md` for compliance patterns

### 9. Chargebacks Have Deadlines
| Stage | Timeline | Action |
|-------|----------|--------|
| Inquiry | 1-3 days | Provide evidence proactively |
| Dispute opened | 7-21 days | Submit compelling evidence |
| Deadline missed | Automatic loss | Set alerts |

>3 intentos de cobro fallidos consecutivos = posible trigger de fraude monitoring.

### 10. Revenue Recognition ≠ Cash Collected
For SaaS under ASC 606/IFRS 15:
- Annual payment ≠ annual revenue (recognized monthly)
- Deferred revenue is a liability, not an asset
- Multi-element contracts require allocation to performance obligations
- See `revenue-recognition.md` for accounting patterns

## Billing Traps

### Security & Compliance
- Webhook without signature verification → attackers fake `invoice.paid`
- Storing tokens in frontend JS → extractable by attackers
- CVV in logs → PCI violation, massive fines
- Retry loops without limits → fraud monitoring triggers

### Integration Errors
- Not storing `subscription_id` → impossible to reconcile refunds
- Assuming charge success = payment complete (3D Secure exists)
- Ignoring `payment_intent.requires_action` → stuck payments
- Using `mode: 'subscription'` without handling `customer.subscription.deleted`

### Financial Errors
- Hardcoding tax rates → wrong when rates change
- Amounts in dollars when PSP expects cents → 100x overcharge
- Recognizing 100% revenue upfront on annual plans → audit findings
- Confusing bookings vs billings vs revenue → material discrepancies

### Operational Errors
- Sending payment reminders during contractual grace period
- Dunning without checking for open disputes → double loss
- Proration without specifying mode → unexpected customer charges
- Refunding without checking for existing chargeback → paying twice

## [Additional Markdown]

### disputes.md

# Chargebacks & Disputes

## Dispute Lifecycle

```
┌────────────┐     ┌─────────────┐     ┌─────────────┐
│  Inquiry   │────►│   Dispute   │────►│  Decision   │
│ (optional) │     │   Opened    │     │             │
└────────────┘     └──────┬──────┘     └─────────────┘
     │                    │
     │                    ▼
     │              Evidence Due
     │              (7-21 days)
     │                    │
     └────────────────────┘
            Resolved early
```

## Evidence Submission

```typescript
await stripe.disputes.update(disputeId, {
  evidence: {
    customer_name: 'John Doe',
    customer_email_address: 'john@example.com',
    billing_address: '123 Main St...',
    
    // Transaction proof
    receipt: 'file_xxx', // Upload receipt PDF
    customer_signature: 'file_xxx', // If applicable
    
    // Service proof
    service_date: '2024-03-15',
    service_documentation: 'file_xxx', // Logs, screenshots
    
    // Shipping proof (physical goods)
    shipping_carrier: 'FedEx',
    shipping_tracking_number: '123456789',
    shipping_documentation: 'file_xxx',
    
    // Policy acknowledgment
    refund_policy: 'Our refund policy states...',
    refund_policy_disclosure: 'file_xxx',
    
    // Narrative
    uncategorized_text: 'Customer purchased on X date...'
  }
});
```

## Friendly Fraud Detection

Pattern indicators:
- High LTV customer suddenly disputes
- Dispute after service fully rendered
- Multiple accounts, same payment method
- Dispute immediately after refund denied

```typescript
async function assessFraudRisk(dispute) {
  const customer = await getCustomer(dispute.customerId);
  
  const indicators = {
    highLTV: customer.totalSpend > 1000,
    serviceRendered: await wasServiceDelivered(dispute.chargeId),
    previousDisputes: customer.disputeCount > 0,
    recentRefundDenied: await wasRefundDenied(customer.id, 30) // days
  };
  
  const riskScore = Object.values(indicators).filter(Boolean).length;
  return riskScore >= 3 ? 'high_fraud_risk' : 'normal';
}
```

## PCI-DSS Compliance

### What You CAN Store
- PSP tokens (`pm_*`, `cus_*`)
- Last 4 digits (alone, not with expiry)
- Card brand
- Billing address

### What You CANNOT Store
- Full PAN (card number)
- CVV/CVC/CVV2
- Magnetic stripe data
- PIN/PIN block

### Implementation

```typescript
// GOOD: Token-based
const paymentMethod = await stripe.paymentMethods.create({
  type: 'card',
  card: { token: stripeJsToken } // From client-side
});

// BAD: Raw card data in your backend
// NEVER do this
const pm = await stripe.paymentMethods.create({
  card: { number: '4242...', exp_month: 12 } // PCI violation!
});
```

## 3D Secure (SCA Compliance)

Required in EU for transactions >€30 (with exemptions).

```typescript
const paymentIntent = await stripe.paymentIntents.create({
  amount: 5000,
  currency: 'eur',
  payment_method: pmId,
  confirmation_method: 'manual',
  confirm: true,
  return_url: 'https://example.com/return'
});

if (paymentIntent.status === 'requires_action') {
  // Redirect customer to 3DS challenge
  return { redirectUrl: paymentIntent.next_action.redirect_to_url.url };
}
```

## Chargeback Prevention

| Action | Impact |
|--------|--------|
| Clear billing descriptor | -30% "unrecognized charge" disputes |
| Pre-transaction auth | -20% fraud |
| Velocity checks | -15% card testing |
| AVS/CVV verification | -25% fraud |
| 3DS on high-risk | -50% fraud disputes |

```typescript
// Set clear descriptor
await stripe.charges.create({
  amount: 5000,
  source: sourceId,
  statement_descriptor: 'ACME*SUBSCRIPTION', // Shows on card statement
  statement_descriptor_suffix: 'MONTHLY' // Appended detail
});
```

### invoicing.md

# Invoice Generation

## Required Invoice Fields (EU)

| Field | Description | Example |
|-------|-------------|---------|
| Invoice number | Sequential, no gaps | INV-2024-0042 |
| Issue date | Date invoice created | 2024-03-15 |
| Due date | Payment deadline | 2024-04-15 |
| Seller details | Name, address, VAT ID | Acme Ltd, VAT: IE1234567A |
| Buyer details | Name, address, VAT ID (B2B) | Client Co, VAT: DE123456789 |
| Line items | Description, qty, unit price | "Pro Plan - Mar 2024", 1, €99.00 |
| VAT breakdown | Rate, base, amount per rate | 21%: Base €99.00, VAT €20.79 |
| Total | Net + VAT | €119.79 |

## Sequential Numbering

```typescript
async function getNextInvoiceNumber(): Promise<string> {
  const year = new Date().getFullYear();
  
  const result = await db.$transaction(async (tx) => {
    const counter = await tx.invoiceCounter.upsert({
      where: { year },
      update: { lastNumber: { increment: 1 } },
      create: { year, lastNumber: 1 }
    });
    return counter.lastNumber;
  });
  
  return `INV-${year}-${String(result).padStart(5, '0')}`;
}
```

## B2B vs B2C Tax Handling

```typescript
function calculateTax(amount: number, buyer: Buyer, seller: Seller): TaxResult {
  // Same country
  if (buyer.countryCode === seller.countryCode) {
    return { rate: seller.defaultVatRate, type: 'domestic' };
  }
  
  // EU B2B with valid VAT
  if (isEU(buyer.countryCode) && isEU(seller.countryCode) && buyer.vatNumber) {
    const valid = await validateVATNumber(buyer.vatNumber);
    if (valid) {
      return { rate: 0, type: 'intracomunitario', reverseCharge: true };
    }
  }
  
  // EU B2C - charge buyer's country VAT (for digital services)
  if (isEU(buyer.countryCode) && seller.sellsDigitalServices) {
    return { rate: getVATRate(buyer.countryCode), type: 'moss' };
  }
  
  // Non-EU - typically no VAT
  return { rate: 0, type: 'export' };
}
```

## Payment Reminder Schedule

| Days overdue | Action |
|--------------|--------|
| 0 | Invoice sent |
| 7 | Friendly reminder |
| 15 | Second reminder, mention late fees |
| 30 | Final notice, service suspension warning |
| 45 | Service suspended, collection process |

**Important**: Check contract terms. "Net 30" means no reminders before day 30.

## Dunning Email Templates

```typescript
const dunningTemplates = {
  reminder_7: {
    subject: 'Invoice #{number} - Friendly Reminder',
    tone: 'friendly',
    includePayLink: true
  },
  reminder_15: {
    subject: 'Invoice #{number} - Second Notice',
    tone: 'firm',
    mentionLateFees: true,
    includePayLink: true
  },
  final_30: {
    subject: 'Invoice #{number} - Final Notice Before Service Suspension',
    tone: 'urgent',
    mentionSuspension: true,
    includePayLink: true
  }
};
```

## PDF Generation Checklist

- [ ] Invoice number prominently displayed
- [ ] Both parties' full legal details
- [ ] Clear line item breakdown
- [ ] Tax calculation visible and correct
- [ ] Payment instructions (bank details, payment link)
- [ ] Terms and conditions reference
- [ ] For intracomunitario: "Reverse charge" statement

### marketplace.md

# Marketplace Payments

## Stripe Connect Account Types

| Type | Onboarding | Control | Use Case |
|------|------------|---------|----------|
| Standard | Stripe-hosted | Low | Simple referral |
| Express | Stripe-hosted | Medium | Marketplaces |
| Custom | Self-hosted | Full | White-label |

## Split Payments

```typescript
// Direct charge with application fee
const paymentIntent = await stripe.paymentIntents.create({
  amount: 10000, // $100
  currency: 'usd',
  application_fee_amount: 1500, // $15 platform fee
  transfer_data: {
    destination: connectedAccountId // Vendor gets $85
  }
});

// Destination charge (alternative)
const charge = await stripe.charges.create({
  amount: 10000,
  currency: 'usd',
  source: sourceId,
  destination: {
    account: connectedAccountId,
    amount: 8500 // Explicit vendor amount
  }
});
```

## Multi-Vendor Cart

```typescript
// Separate PaymentIntents per vendor
async function checkoutMultiVendor(cart: CartItem[]) {
  const vendorGroups = groupBy(cart, 'vendorId');
  
  const intents = await Promise.all(
    Object.entries(vendorGroups).map(([vendorId, items]) =>
      stripe.paymentIntents.create({
        amount: sumAmounts(items),
        currency: 'usd',
        application_fee_amount: calculateFee(items),
        transfer_data: { destination: vendorId },
        metadata: { orderId, vendorId }
      })
    )
  );
  
  return intents;
}

// Or: Single charge, multiple transfers
const payment = await stripe.paymentIntents.create({
  amount: totalAmount,
  currency: 'usd'
});

// After payment succeeds
for (const vendor of vendors) {
  await stripe.transfers.create({
    amount: vendor.amount,
    currency: 'usd',
    destination: vendor.stripeAccountId,
    source_transaction: payment.charges.data[0].id
  });
}
```

## Payout Timing

| Strategy | Cash Flow | Risk |
|----------|-----------|------|
| Immediate | Best for vendors | High (chargebacks) |
| 7-day hold | Balanced | Medium |
| 14-day hold | Conservative | Low |
| Manual | Full control | Operational overhead |

```typescript
// Configure payout schedule per vendor
await stripe.accounts.update(connectedAccountId, {
  settings: {
    payouts: {
      schedule: {
        delay_days: 7, // Hold for 7 days
        interval: 'daily'
      }
    }
  }
});
```

## Refunds in Marketplace

```typescript
// Who pays for refund?
async function processMarketplaceRefund(chargeId: string, amount: number) {
  // Option 1: Platform absorbs
  await stripe.refunds.create({
    charge: chargeId,
    amount: amount,
    reverse_transfer: false // Don't claw back from vendor
  });
  
  // Option 2: Vendor absorbs
  await stripe.refunds.create({
    charge: chargeId,
    amount: amount,
    reverse_transfer: true // Claw back from vendor
  });
  
  // Option 3: Split
  await stripe.refunds.create({
    charge: chargeId,
    amount: amount * 0.5, // Customer gets full refund
    reverse_transfer: true
  });
  // Platform eats the other half
}
```

## Tax Liability (EU DAC7)

In EU, marketplace may be liable for VAT if:
- Facilitates B2C sales
- Sets prices or T&Cs
- Handles fulfillment

**Solution:** Become "deemed supplier" or use Stripe Tax.

## 1099-K Reporting (US)

Threshold: $600/year per vendor (as of 2024).

```typescript
// Collect required data during onboarding
await stripe.accounts.update(connectedAccountId, {
  individual: {
    first_name: 'Jane',
    last_name: 'Doe',
    ssn_last_4: '1234', // Or full SSN
    address: { /* ... */ }
  }
});

// Stripe handles 1099-K generation and filing
```

## Connected Account Onboarding

```typescript
// Express account (recommended for most)
const account = await stripe.accounts.create({
  type: 'express',
  country: 'US',
  email: 'vendor@example.com',
  capabilities: {
    card_payments: { requested: true },
    transfers: { requested: true }
  }
});

// Generate onboarding link
const accountLink = await stripe.accountLinks.create({
  account: account.id,
  refresh_url: 'https://example.com/onboarding/refresh',
  return_url: 'https://example.com/onboarding/complete',
  type: 'account_onboarding'
});
// Redirect vendor to accountLink.url
```

### revenue-recognition.md

# Revenue Recognition (ASC 606 / IFRS 15)

## Five-Step Model

```
1. Identify contract(s) with customer
2. Identify performance obligations
3. Determine transaction price
4. Allocate price to obligations
5. Recognize revenue as obligations satisfied
```

## SaaS Revenue Recognition

### Monthly Subscription
```
Cash: $99/month
Revenue: $99/month
Simple — recognized as delivered
```

### Annual Subscription
```
Cash: $1,000 (January 1)
Revenue: $83.33/month over 12 months

Journal Entry (Jan 1):
  DR Cash              $1,000
  CR Deferred Revenue  $1,000

Journal Entry (Jan 31):
  DR Deferred Revenue  $83.33
  CR Revenue           $83.33
```

## Deferred Revenue Tracking

```typescript
interface RevenueSchedule {
  subscriptionId: string;
  totalAmount: number;
  recognizedAmount: number;
  deferredAmount: number;
  startDate: Date;
  endDate: Date;
  monthlyRecognition: number;
}

async function recognizeRevenue(schedule: RevenueSchedule) {
  const today = new Date();
  const monthsElapsed = monthsBetween(schedule.startDate, today);
  const toRecognize = Math.min(
    schedule.monthlyRecognition * monthsElapsed,
    schedule.totalAmount
  ) - schedule.recognizedAmount;
  
  if (toRecognize > 0) {
    await createJournalEntry({
      debit: { account: 'deferred_revenue', amount: toRecognize },
      credit: { account: 'revenue', amount: toRecognize }
    });
    
    schedule.recognizedAmount += toRecognize;
    schedule.deferredAmount -= toRecognize;
  }
}
```

## Multi-Element Contracts

Example: $10,000 contract includes:
- Software license
- Implementation services
- 12 months support

**Step 1:** Identify standalone selling prices (SSP)
| Element | SSP | Allocated |
|---------|-----|-----------|
| License | $6,000 | $5,455 |
| Implementation | $2,000 | $1,818 |
| Support | $4,000 | $2,727 |
| **Total** | $12,000 | $10,000 |

**Step 2:** Allocate proportionally

```typescript
function allocateRevenue(elements: Element[], totalPrice: number) {
  const totalSSP = sum(elements.map(e => e.ssp));
  
  return elements.map(e => ({
    ...e,
    allocated: (e.ssp / totalSSP) * totalPrice
  }));
}
```

## Common Mistakes

| Mistake | Correct Treatment |
|---------|-------------------|
| Recognize 100% of annual upfront | Recognize monthly over term |
| Revenue = cash collected | Revenue = when delivered |
| Ignore contract modifications | Reallocate remaining obligations |
| Bundle without allocation | Allocate to each obligation |

## Month-End Close Checklist

```markdown
## Revenue Recognition Close

### Data Gathering
- [ ] Export new subscriptions from Stripe
- [ ] Export cancellations and changes
- [ ] Reconcile subscription count to prior month

### Calculations
- [ ] Calculate new deferred revenue
- [ ] Calculate recognized revenue for period
- [ ] Calculate deferred revenue roll-forward

### Journal Entries
- [ ] Book revenue recognition entry
- [ ] Book new deferred revenue
- [ ] Book refund/credit adjustments

### Reconciliation
- [ ] Deferred revenue balance = Sum of unrecognized
- [ ] Revenue recognized = Delivered in period
- [ ] Tie out to MRR/ARR metrics
```

## Commission Capitalization (ASC 340-40)

Sales commissions on multi-year contracts must be capitalized and amortized.

```typescript
interface CommissionSchedule {
  employeeId: string;
  contractId: string;
  commissionAmount: number;
  contractTerm: number; // months
  monthlyAmortization: number;
}

// $5,000 commission on 24-month contract
// Amortize $208.33/month
```

## Reporting Metrics

| Metric | Definition | Revenue Timing |
|--------|------------|---------------|
| Bookings | Contract signed value | Point in time |
| Billings | Invoiced amount | When invoiced |
| Revenue | Recognized per GAAP | When delivered |
| ARR | Annualized recognized | Normalized |
| Deferred Revenue | Billed, not recognized | Liability |
| Unbilled AR | Recognized, not billed | Asset |

**Key insight:** Bookings ≠ Billings ≠ Revenue. Confusing them causes audit issues.

### stripe.md

# Stripe Integration Patterns

## Payment Methods

```typescript
// Attach payment method to customer
const paymentMethod = await stripe.paymentMethods.attach(pmId, {
  customer: customerId
});

// Set as default
await stripe.customers.update(customerId, {
  invoice_settings: { default_payment_method: pmId }
});
```

## Checkout Session

```typescript
const session = await stripe.checkout.sessions.create({
  mode: 'subscription', // or 'payment', 'setup'
  customer: customerId, // Reuse existing customer
  line_items: [{
    price: priceId,
    quantity: 1
  }],
  success_url: `${baseUrl}/success?session_id={CHECKOUT_SESSION_ID}`,
  cancel_url: `${baseUrl}/pricing`,
  subscription_data: {
    metadata: { userId: user.id },
    trial_period_days: 14 // Optional trial
  },
  automatic_tax: { enabled: true }, // If Stripe Tax configured
  allow_promotion_codes: true // Enable coupon field
});
```

## Customer Portal

```typescript
// Let customers manage their own subscriptions
const portalSession = await stripe.billingPortal.sessions.create({
  customer: customerId,
  return_url: `${baseUrl}/account`
});
// Redirect to portalSession.url
```

## Payment Intents (Custom Flows)

```typescript
// Create intent
const intent = await stripe.paymentIntents.create({
  amount: 5000,
  currency: 'usd',
  customer: customerId,
  payment_method: pmId,
  off_session: true, // For recurring/background charges
  confirm: true
});

// Handle different statuses
switch (intent.status) {
  case 'succeeded':
    // Payment complete
    break;
  case 'requires_action':
    // 3D Secure needed
    // Return intent.client_secret to frontend
    break;
  case 'requires_payment_method':
    // Card declined, ask for new card
    break;
}
```

## Subscription Creation

```typescript
const subscription = await stripe.subscriptions.create({
  customer: customerId,
  items: [{ price: priceId }],
  
  // Payment behavior
  payment_behavior: 'default_incomplete', // Don't activate until paid
  payment_settings: {
    payment_method_types: ['card'],
    save_default_payment_method: 'on_subscription'
  },
  
  // Billing settings
  collection_method: 'charge_automatically',
  billing_cycle_anchor: specificTimestamp, // Optional: set billing date
  
  // Trial
  trial_period_days: 14,
  // OR specific end date:
  trial_end: Math.floor(Date.now()/1000) + 14*86400,
  
  // Metadata
  metadata: { userId: user.id, plan: 'pro' }
});

// Return client_secret for payment confirmation
const { client_secret } = subscription.latest_invoice.payment_intent;
```

## Coupons and Promotions

```typescript
// Create coupon
const coupon = await stripe.coupons.create({
  percent_off: 25,
  duration: 'repeating',
  duration_in_months: 3
});

// Create promotion code (user-facing)
const promoCode = await stripe.promotionCodes.create({
  coupon: coupon.id,
  code: 'LAUNCH25',
  max_redemptions: 100,
  expires_at: Math.floor(Date.now()/1000) + 30*86400
});

// Apply to subscription
await stripe.subscriptions.update(subscriptionId, {
  coupon: coupon.id
});
```

## Invoicing

```typescript
// Create invoice manually
const invoice = await stripe.invoices.create({
  customer: customerId,
  collection_method: 'send_invoice',
  days_until_due: 30
});

// Add line items
await stripe.invoiceItems.create({
  customer: customerId,
  invoice: invoice.id,
  amount: 5000,
  currency: 'usd',
  description: 'Consulting - March 2024'
});

// Finalize and send
await stripe.invoices.finalizeInvoice(invoice.id);
await stripe.invoices.sendInvoice(invoice.id);
```

## Error Handling

```typescript
try {
  const charge = await stripe.charges.create({...});
} catch (err) {
  if (err.type === 'StripeCardError') {
    // Card declined
    const { code, decline_code, message } = err;
    // code: 'card_declined', 'expired_card', 'incorrect_cvc'
    // decline_code: 'insufficient_funds', 'lost_card', etc.
  } else if (err.type === 'StripeInvalidRequestError') {
    // Invalid parameters
  } else if (err.type === 'StripeAPIError') {
    // Stripe API issue, retry
  } else if (err.type === 'StripeRateLimitError') {
    // Too many requests, back off
  }
}
```

## Idempotency Keys

```typescript
// Prevent duplicate charges
const charge = await stripe.charges.create(
  {
    amount: 5000,
    currency: 'usd',
    source: 'tok_visa'
  },
  {
    idempotencyKey: `charge-${orderId}` // Same key = same result
  }
);
```

## Testing

| Card Number | Result |
|-------------|--------|
| 4242424242424242 | Success |
| 4000000000000002 | Decline |
| 4000002500003155 | 3DS required |
| 4000000000009995 | Insufficient funds |
| 4000000000000341 | Attaching fails |

### subscriptions.md

# Subscription Lifecycle

## State Machine

```
┌─────────────┐
│  trialing   │ ← New subscription with trial
└──────┬──────┘
       │ trial ends
       ▼
┌─────────────┐     payment fails     ┌─────────────┐
│   active    │ ──────────────────►   │  past_due   │
└──────┬──────┘                       └──────┬──────┘
       │                                     │
       │ cancel requested                    │ retry succeeds
       ▼                                     │
┌─────────────┐                              │
│  canceled   │ ◄────────────────────────────┘
└──────┬──────┘   all retries fail
       │ period_end reached
       ▼
┌─────────────┐
│   unpaid    │ → Access revoked
└─────────────┘
```

## Dunning Flow

```typescript
const dunningSchedule = [
  { day: 0, action: 'first_attempt' },
  { day: 3, action: 'retry + soft_email' },
  { day: 5, action: 'retry + urgent_email' },
  { day: 7, action: 'retry + card_update_request' },
  { day: 10, action: 'final_retry' },
  { day: 14, action: 'cancel_subscription' }
];
```

**Configure in Stripe Dashboard:** Settings → Billing → Subscriptions → Manage failed payments

## Trial Patterns

| Type | Implementation | Conversion Rate |
|------|---------------|-----------------|
| No-card trial | Collect card at end | ~2-5% |
| Card-on-file trial | Charge at end | ~15-30% |
| Reverse trial | Start paid, downgrade to free | ~40-60% |

```typescript
// Card-on-file trial
const subscription = await stripe.subscriptions.create({
  customer: customerId,
  items: [{ price: priceId }],
  trial_period_days: 14,
  // Card already attached to customer
});
```

## Grace Periods

```typescript
// Check if user should have access
function hasAccess(subscription) {
  if (subscription.status === 'active') return true;
  if (subscription.status === 'trialing') return true;
  if (subscription.status === 'canceled') {
    // Still has access until period ends
    return Date.now() < subscription.current_period_end * 1000;
  }
  if (subscription.status === 'past_due') {
    // Configurable grace period
    const graceDays = 7;
    const graceEnd = subscription.current_period_end * 1000 + (graceDays * 86400000);
    return Date.now() < graceEnd;
  }
  return false;
}
```

## Plan Changes (Proration)

```typescript
// Upgrade mid-cycle
await stripe.subscriptions.update(subscriptionId, {
  items: [{
    id: subscription.items.data[0].id,
    price: newPriceId
  }],
  proration_behavior: 'create_prorations', // Credit + charge
});

// Downgrade (apply at renewal)
await stripe.subscriptions.update(subscriptionId, {
  items: [{
    id: subscription.items.data[0].id,
    price: newPriceId
  }],
  proration_behavior: 'none',
  billing_cycle_anchor: 'unchanged' // Keep same billing date
});
```

## Cancellation Best Practices

```typescript
// Soft cancel (recommended)
await stripe.subscriptions.update(subscriptionId, {
  cancel_at_period_end: true
});
// User keeps access until period ends

// Hard cancel (use sparingly)
await stripe.subscriptions.del(subscriptionId, {
  prorate: true // Refund unused time
});
```

## Pause Instead of Cancel

```typescript
// Stripe Billing pause
await stripe.subscriptions.update(subscriptionId, {
  pause_collection: {
    behavior: 'void', // or 'mark_uncollectible'
    resumes_at: Math.floor(Date.now()/1000) + 30*86400 // 30 days
  }
});
```

### tax.md

# Tax Compliance

## EU VAT Scenarios

| Seller | Buyer | Buyer VAT Valid | VAT Charged | Notes |
|--------|-------|-----------------|-------------|-------|
| Spain | Spain B2B | — | 21% Spain | Domestic |
| Spain | Spain B2C | — | 21% Spain | Domestic |
| Spain | Germany B2B | ✓ | 0% | Intracomunitario, reverse charge |
| Spain | Germany B2B | ✗ | 21% Spain | Treat as B2C |
| Spain | Germany B2C | — | 19% Germany | MOSS for digital services |
| Spain | USA B2B | — | 0% | Export |
| Spain | USA B2C | — | 0% | Export |

## VAT Number Validation

```typescript
import { checkVAT, countries } from 'jsvat';

async function validateVATNumber(vatNumber: string): Promise<ValidationResult> {
  // Format check
  const result = checkVAT(vatNumber, countries);
  if (!result.isValid) {
    return { valid: false, reason: 'Invalid format' };
  }
  
  // VIES API check (EU official database)
  const viesResult = await fetch(
    `https://ec.europa.eu/taxation_customs/vies/rest-api/check-vat-number`,
    {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        countryCode: result.country?.isoCode.short,
        vatNumber: result.value
      })
    }
  ).then(r => r.json());
  
  return {
    valid: viesResult.valid,
    name: viesResult.name,
    address: viesResult.address
  };
}
```

## Spanish Tax Obligations (Autónomos)

| Tax | Model | Frequency | Deadline |
|-----|-------|-----------|----------|
| IVA | 303 | Quarterly | 20th of Apr/Jul/Oct, 30th Jan |
| IRPF | 130 | Quarterly | Same as IVA |
| Resumen IVA | 390 | Annual | 30th Jan |
| Operaciones intracom. | 349 | Quarterly/Monthly | 20th following |

## Retention (Spain)

| Type | Rate | Applies To |
|------|------|------------|
| IRPF Professional | 15% | Invoices to companies as autónomo |
| IRPF Reduced | 7% | First 3 years of activity |
| IRPF Artists | 15% or 7% | Artistic work |
| None | 0% | Invoices to individuals, SL to SL |

**Important**: Retentions apply when autónomo invoices to a company, NOT when an SL invoices.

## US Sales Tax

- Varies by state (0% to 10%+)
- Physical presence OR economic nexus triggers obligation
- Digital services increasingly taxed
- Use Stripe Tax, TaxJar, or Avalara for automation

```typescript
// Stripe Tax automation
const session = await stripe.checkout.sessions.create({
  // ...
  automatic_tax: { enabled: true },
  customer_update: {
    address: 'auto', // Collect address for tax calculation
    shipping: 'auto'
  }
});
```

## Invoice Requirements by Region

### EU
- Sequential numbering (no gaps)
- VAT number of both parties (B2B)
- VAT breakdown by rate
- "Reverse charge" text for intracomunitario

### US
- No strict format requirements
- Sales tax shown separately
- Business address

### UK (Post-Brexit)
- Treated as non-EU for VAT
- UK VAT registration if selling B2C over £70k
- "Zero rated export" for B2B

## Record Keeping

| Document | Retention (Spain) | Retention (EU avg) |
|----------|-------------------|-------------------|
| Issued invoices | 6 years | 5-10 years |
| Received invoices | 6 years | 5-10 years |
| Tax declarations | 6 years | 5-10 years |
| Contracts | 6 years | 5-10 years |

### usage-billing.md

# Usage-Based Billing

## Metering Architecture

```
┌─────────────┐     ┌──────────────┐     ┌─────────────┐
│   App/API   │────►│ Metering DB  │────►│ Aggregator  │
└─────────────┘     └──────────────┘     └──────┬──────┘
                                                │
                    ┌──────────────┐            │
                    │  Invoicing   │◄───────────┘
                    └──────────────┘
```

## Critical: Idempotency in Metering

```typescript
// BAD: Duplicates inflate bills
async function recordUsage(event) {
  await db.usage.create({ data: event });
}

// GOOD: Idempotent
async function recordUsage(event) {
  await db.usage.upsert({
    where: { eventId: event.id },
    update: {}, // No-op if exists
    create: {
      eventId: event.id,
      customerId: event.customerId,
      quantity: event.quantity,
      timestamp: event.timestamp
    }
  });
}
```

## Aggregation Windows

| Window | Use Case | Complexity |
|--------|----------|------------|
| Real-time | Hard limits, notifications | High |
| Hourly | Dashboard display | Medium |
| Daily | Most billing | Low |
| Monthly | Simple SaaS | Lowest |

**Warning:** Events crossing window boundaries require careful handling.

## Stripe Usage Records

```typescript
// Report usage for metered billing
await stripe.subscriptionItems.createUsageRecord(
  subscriptionItemId,
  {
    quantity: 150, // API calls this period
    timestamp: Math.floor(Date.now() / 1000),
    action: 'increment' // or 'set'
  },
  {
    idempotencyKey: `usage-${customerId}-${period}` // Prevent duplicates
  }
);
```

## Prepaid Credits System

```typescript
interface CreditBalance {
  customerId: string;
  balance: number; // In smallest unit (cents)
  expiresAt: Date | null;
}

async function consumeCredits(customerId: string, amount: number) {
  return await db.$transaction(async (tx) => {
    const credits = await tx.creditBalance.findFirst({
      where: { 
        customerId,
        balance: { gt: 0 },
        OR: [
          { expiresAt: null },
          { expiresAt: { gt: new Date() } }
        ]
      },
      orderBy: { expiresAt: 'asc' } // FIFO expiration
    });
    
    if (!credits || credits.balance < amount) {
      throw new InsufficientCreditsError();
    }
    
    await tx.creditBalance.update({
      where: { id: credits.id },
      data: { balance: { decrement: amount } }
    });
    
    return { consumed: amount, remaining: credits.balance - amount };
  });
}
```

## Overage Handling

| Strategy | UX | Revenue |
|----------|-----|---------|
| Hard limit | Stop service | Predictable but frustrating |
| Soft limit + overage | Continue + charge extra | Good balance |
| Unlimited + throttle | Slow down | Poor monetization |

```typescript
// Soft limit with overage
const included = 10000; // API calls
const overageRate = 0.001; // $0.001 per call over

function calculateBill(usage: number) {
  const baseFee = 49.00;
  const overage = Math.max(0, usage - included) * overageRate;
  return baseFee + overage;
}
```

## Dashboard vs Invoice Discrepancy

**Problem:** Dashboard shows $50, invoice says $80.

**Cause:** Pipeline lag — events take time to aggregate.

**Solution:**
```typescript
// Dashboard: show estimate
const estimatedUsage = await getRealtimeUsage(customerId);

// Invoice: use finalized data
const finalUsage = await getFinalizedUsage(customerId, period);

// Show warning if difference > 10%
if (Math.abs(estimatedUsage - finalUsage) / finalUsage > 0.1) {
  showReconciliationWarning();
}
```

### webhooks.md

# Webhooks & Event Handling

## Signature Verification (Critical)

```typescript
// Stripe
const sig = req.headers['stripe-signature'];
const event = stripe.webhooks.constructEvent(
  req.rawBody, // MUST be raw, not JSON-parsed
  sig,
  process.env.STRIPE_WEBHOOK_SECRET
);

// Paddle
const isValid = Paddle.webhooks.verify(
  req.rawBody,
  req.headers['paddle-signature'],
  process.env.PADDLE_WEBHOOK_SECRET
);
```

**Common mistake:** Using `req.body` (parsed) instead of raw body fails verification.

## Idempotency Pattern

```typescript
async function handleWebhook(event: StripeEvent) {
  // Check if already processed
  const existing = await db.webhookLog.findUnique({
    where: { eventId: event.id }
  });
  if (existing) {
    return { status: 'already_processed' };
  }
  
  // Process in transaction
  await db.$transaction(async (tx) => {
    // Log first (prevents race conditions)
    await tx.webhookLog.create({
      data: { eventId: event.id, type: event.type, processedAt: new Date() }
    });
    
    // Then process
    await processEvent(event, tx);
  });
}
```

## Event Ordering Problem

Events arrive out of order. Example:
1. `customer.subscription.updated` (plan changed)
2. `invoice.created` (for new plan)
3. `invoice.paid` ← This might arrive BEFORE #1

**Solution:** Event handlers should be stateless operations, not sequential flows.

```typescript
// BAD: Assumes order
async function handleInvoicePaid(invoice) {
  const sub = await db.subscription.findFirst({...});
  sub.status = 'active'; // Might not exist yet!
}

// GOOD: Self-contained
async function handleInvoicePaid(invoice) {
  await db.subscription.upsert({
    where: { stripeSubscriptionId: invoice.subscription },
    update: { status: 'active', paidThrough: invoice.period_end },
    create: { /* full object */ }
  });
}
```

## Critical Events to Handle

| Event | Priority | Action |
|-------|----------|--------|
| `invoice.paid` | Critical | Grant/extend access |
| `invoice.payment_failed` | Critical | Start dunning flow |
| `customer.subscription.deleted` | Critical | Revoke access |
| `customer.subscription.updated` | High | Sync plan, period dates |
| `payment_intent.requires_action` | High | Notify user (3D Secure) |
| `charge.dispute.created` | High | Alert, gather evidence |
| `customer.updated` | Medium | Sync email, metadata |

## Webhook Endpoint Best Practices

```typescript
app.post('/webhooks/stripe', 
  express.raw({ type: 'application/json' }), // Raw body
  async (req, res) => {
    try {
      const event = verifySignature(req);
      
      // Acknowledge immediately
      res.status(200).json({ received: true });
      
      // Process async (prevents timeout)
      processEventAsync(event);
      
    } catch (err) {
      // Stripe will retry on 4xx/5xx
      res.status(400).send(`Webhook Error: ${err.message}`);
    }
  }
);
```

## Retry Behavior

| PSP | Retry Schedule | Max Retries |
|-----|---------------|-------------|
| Stripe | Exponential over 3 days | ~16 times |
| Paddle | Exponential over 24h | ~8 times |
| PayPal | Immediate, then 1h, 24h | 3 times |

**Design for:** Events may never arrive (network issues). Reconciliation jobs catch gaps.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "billing",
  "displayName": "Billing",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771350962638,
    "commit": "https://github.com/openclaw/skills/commit/634d10c09be6dd7af9cb9ba9e9d8e9cd88b19b1d"
  },
  "history": []
}
```

