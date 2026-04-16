---
name: eBay
slug: ebay
version: 1.0.1
changelog: Minor refinements for consistency
description: Buy, sell, and flip on eBay with listing optimization, pricing research, shipping calculations, and scam detection.
metadata: {"clawdbot":{"emoji":"🛒","requires":{"bins":[]},"os":["linux","darwin","win32"]}}
---

## When to Use

User wants to buy, sell, or flip items on eBay. Agent helps with listing creation, pricing strategy, shipping, and avoiding common pitfalls.

## Quick Reference

| Topic | File |
|-------|------|
| Listing strategies | `listing.md` |
| Pricing research | `pricing.md` |
| Shipping guide | `shipping.md` |

## Core Rules

### 1. Research Sold Listings First
Before pricing: search eBay sold listings (filter: Sold Items).
- Use exact model numbers, not generic terms
- Note condition, included accessories, shipping method
- Price range matters more than single data points

### 2. Title Optimization (80 chars max)
```
[Brand] [Model] [Specs] [Condition] [Key Features] [Accessories]
```
- Front-load searchable terms
- No filler words (WOW, LOOK, L@@K)
- Include model numbers, not just names
- Color and size if applicable

### 3. Fee Calculation
eBay fees structure:
| Category | Final Value Fee |
|----------|-----------------|
| Most categories | 13.25% |
| Clothing | 12% |
| Guitars | 6% |
| Heavy Equipment | 3% |

Plus: $0.30 per order. PayPal/managed payments: ~2.9% + $0.30.
**Quick estimate:** Take 15-17% off sale price for net profit.

### 4. Auction vs Buy It Now
| Use Auction When | Use BIN When |
|------------------|--------------|
| Rare/collectible items | Common items with clear market price |
| Uncertain market value | Need guaranteed price |
| Time-sensitive (holiday) | High-value items (>$500) |
| Building feedback | Consistent inventory |

### 5. Shipping Strategy
- **Free shipping** converts better but price it in
- **Calculated shipping** for heavy/bulky items
- Always add handling time buffer (1 day minimum)
- Pack BEFORE listing to know exact dimensions

### 6. Scam Detection (Seller Side)
Red flags from buyers:
- Requests to ship to different address than PayPal
- "Can you end listing early for $X?"
- Overpayment + request to wire difference
- Pressure for tracking before payment clears
- New account with shipping to freight forwarder

### 7. Scam Detection (Buyer Side)
Red flags from sellers:
- Price too good to be true (50%+ below market)
- Stock photos only
- Ships from different country than stated
- No returns, vague description, low feedback
- Requests payment outside eBay

### 8. Return Policy Impact
| Policy | Effect |
|--------|--------|
| 30-day free returns | Higher search ranking, more sales |
| No returns | Lower visibility, buyers more cautious |
| Restocking fee | Legal but reduces conversions |

Recommendation: 30-day returns for most items (rarely actually used).

## Common Traps

- **Underestimating shipping** → eat costs on heavy items; weigh and measure BEFORE listing
- **Ignoring item specifics** → listings without specs get buried in search
- **Accepting PayPal without verification** → chargebacks on high-value items; require signature for >$750
- **Pricing from asking, not sold** → unsold listings don't reflect market; filter by SOLD
- **Shipping before payment clears** → "Item Not Received" claims; wait for funds

## [Additional Markdown]

### listing.md

# Listing Strategies — eBay

## Photo Requirements

### Minimum Standards
- 12 photos per listing (eBay allows 24)
- First photo = hero shot on white/neutral background
- Natural lighting or lightbox
- No watermarks, no text overlays
- 1600px minimum on longest edge

### Photo Sequence
1. Front full item
2. Back full item
3. All sides
4. Close-ups of features/specs
5. Defects/wear (CRITICAL for used)
6. Accessories included
7. Serial number/authenticity markers
8. Size reference if applicable

## Description Structure

```
WHAT'S INCLUDED:
- [Item]
- [Accessories]
- [Manuals/documentation]

CONDITION:
[Honest description with specific defects noted]

SPECIFICATIONS:
[Key specs in bullet points]

SHIPPING:
[Method, handling time, international policy]
```

- Plain text or minimal HTML
- Mobile-first (most buyers browse on phone)
- No walls of text
- Specifics matter more than marketing language

## Item Specifics

FILL ALL OF THEM. eBay search heavily weights item specifics.

Critical fields:
- Brand
- Model
- MPN (Manufacturer Part Number)
- UPC/EAN if available
- Condition
- Color
- Size/Capacity

Missing specifics = invisible in filtered searches.

## Category Selection

- Use the most specific category available
- Check what successful similar listings use
- Wrong category = listing removed or demoted

## Timing

| Day | Auction End Quality |
|-----|-------------------|
| Sunday 6-9 PM | Best for most items |
| Monday-Thursday | Good for business items |
| Friday/Saturday | Worst (people out) |

List end time = when people browse, not when convenient for you.

### pricing.md

# Pricing Research — eBay

## Sold Listings Method

### Step-by-Step
1. Search exact item (model number)
2. Filter: Sold Items (left sidebar)
3. Filter by condition matching yours
4. Note price range over last 90 days
5. Price at median for quick sale, upper quartile for patience

### What to Compare
- Exact model, not similar models
- Same condition
- Same accessories included
- Same region/market

## Price Trend Analysis

| Trend | Action |
|-------|--------|
| Prices declining | List now at current market |
| Prices stable | Price at median |
| Prices rising | Consider holding/higher price |
| Seasonal item | Time listing for peak season |

## Competitive Pricing

Check current active listings:
- If yours is better condition → price 5-10% higher
- If saturated market → price 5% below average for visibility
- If rare/unique → price at top of range

## Quick Formulas

**Minimum viable price:**
```
(Purchase cost + shipping materials + your time) ÷ 0.83 = breakeven
```
The 0.83 accounts for ~17% total fees.

**Target profit margin:**
```
(Cost + desired profit) ÷ 0.83 = listing price
```

## Promotional Pricing

| Tool | Best Use |
|------|----------|
| Markdown Manager | Scheduled price drops |
| Promoted Listings | Boost visibility (1-20% fee) |
| Send Offer | Re-engage watchers |
| Best Offer | Negotiate without public drops |

## Regional Pricing

- US prices typically highest
- UK/EU factor in VAT
- International shipping affects perceived value
- Check regional eBay sites for true market

### shipping.md

# Shipping Guide — eBay

## Carrier Selection

| Carrier | Best For | Notes |
|---------|----------|-------|
| USPS Priority | <5 lbs, fast | Free boxes, good tracking |
| USPS First Class | <1 lb, cheap | Budget option |
| USPS Media Mail | Books/DVDs | Cheapest but slow, strict rules |
| UPS Ground | >5 lbs, bulky | Better for heavy items |
| FedEx Home | Fragile, valuable | Good insurance options |

## Packaging Rules

### Materials
- Double-wall boxes for heavy items
- Bubble wrap: 2" minimum around item
- Packing paper: fill ALL voids
- Tape: quality shipping tape, not masking

### Weight Calculation
```
Actual weight vs Dimensional weight = use higher

Dimensional = (L × W × H) ÷ 139 (USPS)
Dimensional = (L × W × H) ÷ 166 (UPS/FedEx)
```

## Insurance

| Value | Recommendation |
|-------|---------------|
| <$100 | Skip (carrier usually covers) |
| $100-500 | Consider for fragile items |
| >$500 | Always insure + signature required |
| >$750 | Signature MANDATORY for seller protection |

## International Shipping

### Global Shipping Program (GSP)
- Ship to Kentucky hub only
- eBay handles customs/duties
- Higher buyer cost but zero seller hassle
- Recommended for occasional international

### Direct International
- Lower buyer cost = more sales
- YOU handle customs forms
- Risk of returns, lost packages
- Exclude high-risk countries if needed

### Countries to Watch
High fraud/loss risk: Russia, Nigeria, Indonesia, Brazil
Consider excluding or requiring additional verification.

## Handling Time

| Setting | Meaning |
|---------|---------|
| Same day | Ship within 24h, high pressure |
| 1 day | Standard, gives buffer |
| 2-3 days | Safe for side sellers |
| 3+ days | Hurts search ranking |

**Tip:** Set 1 day handling, ship faster for positive feedback boost.

## Tracking and Proof

- Always upload tracking
- Screenshot delivery confirmation
- For valuable: require signature
- Keep shipping receipts 90+ days


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "ebay",
  "displayName": "eBay",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771412231380,
    "commit": "https://github.com/openclaw/skills/commit/93fb9e43d6d60d5aba91b5ed410e89fb374beb2c"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1771279956508,
      "commit": "https://github.com/openclaw/skills/commit/ff78aea03e90c88aaeffe158909c0ccb3b0d8445"
    }
  ]
}
```

