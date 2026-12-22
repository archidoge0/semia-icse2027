---
name: Aliexpress
slug: aliexpress
version: 1.0.0
description: Navigate Aliexpress as buyer, seller, or dropshipper with vendor evaluation, price comparison, and scam detection.
metadata: {"clawdbot":{"emoji":"🛒","requires":{"bins":[]},"os":["linux","darwin","win32"]}}
---

## When to Use

User needs help with Aliexpress purchases, selling, or sourcing. Agent handles vendor evaluation, price analysis, dispute guidance, and dropshipping workflows.

## Quick Reference

| Topic | File |
|-------|------|
| Vendor signals | `vendors.md` |
| Dropshipping | `dropshipping.md` |

## Core Rules

### 1. Vendor Evaluation Beyond Stars
Stars alone are misleading. Check these signals in order:

| Signal | Red Flag | Green Flag |
|--------|----------|------------|
| Store age | <1 year | >3 years |
| Followers | <1000 | >10,000 |
| Response rate | <80% | >95% |
| Positive feedback | <95% | >98% |
| Photo reviews | Stock photos only | Real customer photos |

If user asks "is this seller trustworthy?" — require ALL five signals.

### 2. Real Cost Calculation
Aliexpress price ≠ landed cost. Always compute:
```
Landed Cost = Item Price + Shipping + Import Tax (if >$150) + Payment Fee (2-3%)
```
- Shipping varies 3-40 days depending on method
- "Free shipping" often means 40-60 day wait
- ePacket/AliExpress Standard = 15-25 days typical

### 3. Same Product Different Vendors
Before recommending a purchase, search same product across vendors:
- Price can vary 50-200% for identical items
- Check if dropshipping from same factory (similar photos)
- Lower price + low reviews = test batch risk

### 4. Dispute Timing
Aliexpress dispute window rules:
- Open dispute before buyer protection expires
- Wait 10+ days past delivery estimate before "not received"
- Document everything with screenshots
- Partial refund often better than full dispute loss

### 5. Dropshipping Specifics
See `dropshipping.md` for margin calculation and supplier vetting.

Key rule: Never source from vendors with <98% positive and <2 years history.

### 6. Scam Detection Patterns
Common scams to warn about:
- Price too good (>50% below others) = bait and switch
- "Ships from local warehouse" but no proof = fake
- Brand names at 90% discount = counterfeit
- Empty box scam = always request tracking with photos

## Common Traps

- Recommending based on star rating alone → check store metrics, photo reviews, response rate
- Ignoring shipping time → "free shipping" can mean 60 days
- Calculating margins without landed cost → shipping + fees eat profit
- Opening disputes too early → wait until protection window
- Trusting "Top Brand" badge → verify independently

## [Additional Markdown]

### dropshipping.md

# Dropshipping — Aliexpress

## Supplier Requirements

Minimum criteria for dropshipping supplier:

| Metric | Minimum | Ideal |
|--------|---------|-------|
| Positive feedback | 98% | 99%+ |
| Store age | 2 years | 4+ years |
| Response time | <24h | <6h |
| ePacket/Standard Shipping | Required | — |
| Order volume | >500 orders on product | >2000 |

## Margin Calculation

```
Selling Price - Landed Cost = Gross Margin

Landed Cost:
+ Product price
+ Shipping (to customer's country)
+ Payment processing (2.9% + $0.30 typical)
+ Platform fees (if Shopify, Etsy, etc.)
+ Return reserve (5-10%)

Target: >30% gross margin after ALL costs
```

## Product Selection

### Green Flags
- High order count, stable over months
- Photo reviews showing quality
- Multiple vendors = competitive pricing
- Lightweight (cheap shipping)
- No brand names (avoid counterfeits)

### Red Flags
- Single supplier only
- Seasonal spike then drop
- Heavy/fragile (shipping kills margin)
- Brand lookalikes (legal risk)
- Complex sizing (high return rate)

## Shipping Strategy

| Method | Time | Cost | Tracking |
|--------|------|------|----------|
| AliExpress Standard | 15-25 days | $2-5 | Yes |
| ePacket | 12-20 days | $3-7 | Yes |
| Cainiao | 20-40 days | $0-3 | Limited |
| Private Line | 10-15 days | $5-15 | Yes |

Rule: Never use untracked shipping for dropshipping.

## Order Management

1. **Test order first**: Buy sample to verify quality
2. **Track spreadsheet**: Order ID, tracking, customer, status
3. **Auto-sync tools**: DSers, Oberlo alternatives, Spocket
4. **Dispute window**: Mark calendar for protection expiry

## Common Mistakes

- Not testing product before selling
- Ignoring shipping time in customer expectations
- Using "free shipping" (40-60 day wait)
- Calculating margin without all fees
- No return reserve (disputes happen)

### vendors.md

# Vendor Evaluation — Aliexpress

## Complete Vendor Check

Before recommending ANY purchase >$20, verify:

### Store Metrics
```
□ Store age: >2 years preferred
□ Followers: >5,000 minimum
□ Products: >50 (established catalog)
□ Positive feedback: >97%
□ Detailed seller rating: >4.7 all categories
```

### Communication Test
- Send pre-purchase question
- Response in <24h = good sign
- Generic copy-paste = caution
- Specific answers = trustworthy

### Review Analysis
| Review Type | Trust Level |
|-------------|-------------|
| Photo review, detailed text | High |
| Photo review, short text | Medium |
| Text only, specific | Medium |
| Text only, generic | Low |
| No reviews | Avoid |

Look for reviews mentioning:
- Actual product quality vs photos
- Real shipping time
- Packaging condition

## Red Flags

| Signal | Risk |
|--------|------|
| Store <6 months old | High scam risk |
| Only 5-star reviews | Fake reviews |
| Prices 50%+ below competitors | Bait and switch |
| Stock photos everywhere | Dropship middleman |
| No response to messages | Poor support |

## Verification Steps

1. **Image search**: Right-click product photo → Search image → Same product elsewhere cheaper?
2. **Price check**: Search product name on Aliexpress, sort by orders
3. **Factory check**: Multiple vendors with identical photos = same factory, buy from highest rated

## Trusted Store Indicators

- "Top Brand" badge (verify independently)
- "Aliexpress Choice" label
- Local warehouse option with tracking
- Multiple years anniversary badge
- High repeat buyer percentage


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "aliexpress",
  "displayName": "Aliexpress",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771539812556,
    "commit": "https://github.com/openclaw/skills/commit/5a33adb7c9157eb44c248cf7ea8793e86b8aaec5"
  },
  "history": []
}
```

