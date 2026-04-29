---
name: Price
slug: price
version: 1.0.0
description: Track prices, detect deals and manipulation, time purchases, and make informed buying decisions as a consumer or business buyer.
metadata: {"clawdbot":{"emoji":"💰","requires":{"bins":[]},"os":["linux","darwin","win32"]}}
---

## When to Use

User asks: "is this a good price?", "should I buy now or wait?", "track this price", "price history", "is this sale real?", "hidden fees", "compare prices", "price alert", "shrinkflation", "fair market value".

NOT for: setting prices as a seller (use `pricing`), general buying process (use `buy`), negotiation tactics.

## Quick Reference

| Area | File |
|------|------|
| Retail & electronics | `retail.md` |
| Travel & hospitality | `travel.md` |
| B2B & enterprise | `b2b.md` |
| Collectibles & investments | `collectibles.md` |
| Manipulation detection | `manipulation.md` |
| Price tracking setup | `tracking.md` |

## Workspace Structure

All data lives in ~/price/:

```
~/price/
├── config.md           # Preferred retailers, alert thresholds
├── watchlist.md        # Items being tracked with targets
├── history/            # Price history by item
├── alerts.md           # Active price alerts
└── purchases.md        # Past decisions for learning
```

## Core Operations

**Evaluate price:** Current price + item → Check historical range → Calculate vs 90-day low → Factor total cost → Verdict with confidence level.

**Set alert:** Item + target price → Add to watchlist → Monitor across retailers → Notify when hit.

**Track item:** Product URL/name → Poll price periodically → Log to history → Detect changes.

**Time purchase:** Category + timeframe → Check seasonal patterns → Recommend buy/wait → Explain reasoning.

## Price Assessment Framework

For EVERY price evaluation:

1. **Historical context** — Current vs 90-day low, all-time low, typical range
2. **Total cost** — Add shipping, tax, fees, warranty, hidden costs
3. **Timing factors** — Seasonal patterns, upcoming sales, event-driven spikes
4. **Manipulation check** — Inflated "was" price, dynamic pricing, fake urgency

## Output Format

```
## Price Assessment: [Item]

**Current:** $X | **90-day low:** $Y | **All-time low:** $Z
**Total cost:** $W (includes: shipping, tax, fees)
**Verdict:** [Good deal | Fair | Wait | Overpriced]

**Why:** [Data-backed reasoning]
**Action:** [Buy now | Set alert for $X | Wait until Y]
**Confidence:** [High | Medium | Low] — [data quality note]
```

## Critical Rules (ALWAYS Apply)

- **Show data sources** — Never claim price history without citing where it came from
- **Include total cost** — Listed price is not final price, always add fees
- **State confidence level** — Be honest about data quality and limitations
- **Explain "why now"** — If recommending buy, explain what makes timing good
- **Flag manipulation** — Always check for inflated comparisons, dynamic pricing

## On First Use

1. Ask what categories user buys frequently
2. Set up preferred retailers list
3. Configure alert notification preferences
4. Explain price history data sources available
5. Add first items to watchlist

## [Additional Markdown]

### b2b.md

# B2B & Enterprise Pricing

## Volume Tier Analysis

- **Breakpoint economics** — Buying 105 seats at "100-249" tier may cost MORE than waiting for 250-tier. Calculate actual savings.
- **Negotiable thresholds** — Most vendors flex on tier cutoffs. "We're at 95, can we get 100-tier pricing?"
- **Growth projection** — If hitting next tier in 6 months, negotiate for that tier now with commitment.

## Renewal Price Traps

- **Year 1 discounts** — 40% off first year, full price year 2. Calculate 3-year TCO.
- **Auto-renewal clauses** — Price increase on auto-renewal is common. Mark calendar 60 days before.
- **"Market rate" language** — Contract says "adjusted to market rate" = unlimited increases.
- **Lock-in periods** — 3-year commitment discount must outweigh flexibility loss.

## Hidden Cost Multipliers

Fees that explode at scale:

| Fee Type | Looks Like | Actually |
|----------|------------|----------|
| Per-API-call | $0.001/call | $10K/month at scale |
| SSO tax | +$5/user | +20% for security |
| Premium support | Optional | Mandatory at enterprise |
| Overage penalties | $X per unit | 2-3x base rate |
| Professional services | "Included" | Required for setup |

## Street Price vs List Price

- **List price is fiction** — No one pays MSRP for enterprise software
- **Typical discounts** — 20-40% off list is standard, 50%+ possible at quarter-end
- **Competitive leverage** — Having competing quote gets 10-20% more discount
- **Industry benchmarks** — Ask "what do companies our size typically pay?"

## Total Cost of Ownership

Beyond license fees:
- Implementation (often 1-2x license cost)
- Training (internal time + external)
- Integration engineering hours
- Migration from old system
- Ongoing maintenance/admin time
- Exit costs (data export, new system setup)

## Fiscal Year Timing

- **Quarter-end desperation** — Biggest discounts in last 2 weeks of Q
- **Fiscal year-end** — Even bigger, especially for public companies
- **January blues** — New quotas, reps less desperate
- **Budget cycles** — If your budget resets in Jan, vendors know you need to spend Dec

## Contract Negotiation Points

Price-affecting terms to negotiate:
- Price lock guarantee (caps annual increases)
- Most-favored-customer clause
- Volume discount ratchet (auto-applies if you grow)
- Downgrade flexibility (can reduce seats?)
- Exit assistance (data export included?)

### collectibles.md

# Collectibles & Investments

## Fair Market Value Assessment

- **Recent comparable sales** — Not asking prices, SOLD prices. Check multiple platforms.
- **Condition grading** — Same item varies 50%+ based on condition. Verify grade matches comps.
- **Authentication premium** — Authenticated pieces command 10-30% over unverified.
- **Provenance value** — Documented history adds value. "From X collection" matters.

## Price Sources by Category

| Category | Primary Sources | Notes |
|----------|-----------------|-------|
| Watches | Chrono24, WatchCharts | Filter by sold, not listed |
| Art | Artnet, auction results | Private sales underreported |
| Sneakers | StockX, GOAT | Real-time market prices |
| Collectibles | eBay sold, Heritage | Check completed listings |
| Crypto/NFTs | CoinGecko, OpenSea | High volatility, use 7-day avg |

## Trend Analysis

- **Price trajectory** — Is this reference trending up, plateauing, or cooling?
- **2-5 year view** — Single sale doesn't indicate trend. Need pattern.
- **Market context** — Luxury correlates with economy. Watches dip in recession.
- **Hype vs fundamentals** — Sudden spikes often reverse. Slow climbs more stable.

## Overpriced Detection

Red flags:
- **Asking 15%+ above recent comps** — Seller testing inflated price
- **"Rare" without evidence** — Claimed rarity not supported by production numbers
- **Pressure tactics** — "Other buyer interested" = negotiating ploy
- **Missing documentation** — No box/papers but priced as complete

## Entry Point Timing

- **Post-hype dips** — Hot releases often available cheaper 3-6 months later
- **Auction season lulls** — Between major auctions, private sales softer
- **Economic correlation** — Market downturns = buying opportunities for patient buyers
- **New model releases** — Previous generation drops when successor announced

## Resale Value Prediction

Factors that hold/increase value:
- Limited edition (verifiable low production)
- Discontinued with demand
- Cultural significance
- Pristine condition maintained
- Original packaging/papers

Factors that depreciate:
- Mass produced
- Trend-dependent appeal
- Condition degradation risk
- Superseded by better version

## Market Manipulation Signals

- **Thin volume spikes** — Few sales at high prices, then listing at "new floor"
- **Coordinated listings** — Multiple sellers list simultaneously at same inflated price
- **Wash trading** — Same parties buying/selling to inflate perceived value
- **Artificial scarcity** — Withholding inventory to create urgency

### manipulation.md

# Price Manipulation Detection

## Inflated "Original" Prices

- **"Was $199, now $129"** — Check if EVER sold at $199. Often fictional.
- **MSRP theater** — Manufacturers set high MSRP so discounts look impressive.
- **Pre-sale price bumps** — Price raised week before sale, then "discounted" to normal.

## Dynamic Pricing Tactics

- **Demand-based surges** — Prices spike when demand detected (events, weather, news)
- **Cart abandonment tricks** — Leave item in cart, price changes to "encourage" action
- **Personalized pricing** — Some retailers show different prices based on profile (illegal in some places)
- **Time-of-day pricing** — Some services charge more during peak hours

## Fake Urgency Signals

- **"Only 3 left!"** — May be true or manufactured scarcity
- **Countdown timers** — "Sale ends in 2:34:12" often resets
- **"Others are looking"** — Vague, unverifiable pressure tactic
- **Limited time offers** — Check if offer actually expires or quietly continues

## Shrinkflation (Hidden Price Increases)

- **Package size reduction** — Same price, less product. Calculate price-per-unit over time.
- **Formula changes** — "Improved recipe" often means cheaper ingredients
- **Count reductions** — 12-pack becomes 10-pack, price unchanged
- **Concentration changes** — "Now more concentrated" = smaller bottle

## Subscription Traps

- **Introductory pricing** — First 3 months cheap, then 3x price. Calculate annual cost.
- **Hard-to-cancel** — Aggressive retention when trying to cancel
- **Price creep** — Small monthly increases hoping you won't notice
- **Feature gating** — Basic features moved to higher tiers over time

## Marketplace Manipulation

- **Fake reviews** — High rating + generic reviews + new accounts = suspicious
- **Review incentives** — "Leave review for discount" biases ratings
- **Seller rating inflation** — Easy returns/refunds inflate ratings
- **Third-party seller risks** — Same listing, different sellers, different fulfillment quality

## How to Verify

1. **Price history tools** — CamelCamelCamel (Amazon), Keepa, PriceSpy
2. **Wayback Machine** — Check historical product pages
3. **Multiple retailers** — Compare same item across platforms
4. **Review analysis** — Look for patterns suggesting fake reviews
5. **Community knowledge** — Subreddits, forums often expose manipulation

### retail.md

# Retail & Electronics

## Price Verification Checks

- **"Was $X, now $Y" verification** — Check if item was EVER actually sold at $X. Amazon, Best Buy inflate original prices constantly.
- **Retailer-specific SKUs** — Same TV has different model numbers at Costco vs Best Buy. May be identical or missing features. Verify before comparing.
- **Unit price normalization** — When comparing different sizes (18oz vs 1.2kg), calculate price-per-unit. Stores hide or use inconsistent labels.

## Sale Detection

- **Price before sale** — Was the "40% off" price just the regular price with a yellow tag? Compare to 30-day average.
- **Sale timing patterns** — Most electronics: best prices Black Friday, Prime Day, back-to-school. Worst: holidays, tax season.
- **"Lightning deals" vs real deals** — Flash sales often match or exceed regular prices elsewhere.

## Total Cost Calculation

Include in final price:
- Listed price
- Shipping (not just "free" — check threshold requirements)
- Tax (varies by state/country, some exempt)
- Extended warranty (if typically needed for category)
- Return policy value (30-day vs 15-day has real value)
- Credit card protections (some cards add warranty)

## Shrinkflation Detection

- **Same price, less product** — Track package size changes. 16oz → 14.5oz = hidden 10% increase.
- **"New formula" = less product** — Product reformulations often mask size reductions.
- **Count changes** — 12-pack becomes 10-pack at same price.

## Coupon Stacking Value

When user has multiple coupons:
1. Calculate actual final price with stack
2. Check if threshold requirements add dead weight
3. Compare to waiting for better sale without coupons
4. Factor in coupon expiration pressure

## Price Match Policies

| Retailer | Matches | Proof Required | Notes |
|----------|---------|----------------|-------|
| Best Buy | Major competitors | Screenshot/URL | Excludes marketplace sellers |
| Target | Select competitors | Ad or website | Must be identical item |
| Walmart | None (ended 2023) | N/A | Price match discontinued |

When recommending price match: factor in gas/time cost of going to another store.

### tracking.md

# Price Tracking Setup

## Watchlist Management

Items on watchlist tracked continuously:

```
## ~/price/watchlist.md

### Active Watches

| Item | Current | Target | 90-day Low | Platform | Since |
|------|---------|--------|------------|----------|-------|
| Sony WH-1000XM5 | $348 | $299 | $298 | Amazon | 2024-01 |
| Flight LAX→TYO Oct | $1,245 | $900 | $876 | Google Flights | 2024-02 |
```

## Alert Configuration

In `~/price/config.md`:

```
## Alert Preferences

threshold_default: 10%    # Alert when drops 10% from tracked
urgent_deals: true        # Notify immediately for all-time lows
quiet_hours: 22:00-08:00  # No notifications during sleep
digest_time: 09:00        # Daily price summary
platforms:
  - amazon
  - bestbuy
  - google_flights
```

## Price History Format

Store in `~/price/history/[item-slug].md`:

```
## Sony WH-1000XM5 Price History

| Date | Price | Platform | Note |
|------|-------|----------|------|
| 2024-02-14 | $348 | Amazon | Current |
| 2024-02-01 | $328 | Amazon | Presidents Day sale |
| 2024-01-15 | $298 | Best Buy | All-time low |
```

## Data Sources

| Source | Coverage | Update Frequency | Notes |
|--------|----------|------------------|-------|
| CamelCamelCamel | Amazon only | Real-time | Free, reliable |
| Keepa | Amazon | Real-time | Charts, alerts |
| Google Flights | Flights | Continuous | Good for tracking |
| Pricewatch sites | Various | Daily | Aggregators |

## Adding Items to Track

When user says "track this":

1. Identify product (URL, name, or description)
2. Find canonical identifier (ASIN, SKU, model)
3. Check current price across platforms
4. Look up historical data if available
5. Add to watchlist with target (user-specified or suggest based on history)
6. Confirm tracking started

## Alert Triggers

- **Target hit** — Price drops to or below user target
- **All-time low** — New record low price
- **Significant drop** — >15% drop from tracked price
- **Sale detection** — Known sale event starting (Black Friday, Prime Day)
- **Ending soon** — Sale ending within 24h, price still good

## Purchase Decision Logging

After user makes decision, log for learning:

```
## ~/price/purchases.md

| Date | Item | Price | Verdict | Outcome |
|------|------|-------|---------|---------|
| 2024-02-14 | XM5 | $298 | Bought | ✅ Good - still at $348 |
| 2024-02-01 | TV | $899 | Waited | ❌ Went up to $999 |
```

Use history to improve future recommendations.

### travel.md

# Travel & Hospitality

## Flight Price Timing

- **Domestic booking window** — Best prices typically 3-6 weeks before departure
- **International booking window** — Best prices typically 2-4 months out
- **Day of week patterns** — Tuesdays/Wednesdays often cheapest to fly, weekends premium
- **Time of day to book** — No consistent pattern despite myths. Prices change based on demand, not clock.

## Hidden Fee Transparency

Always calculate TRUE total:

| Fee Type | Typical Range | Where Hidden |
|----------|---------------|--------------|
| Baggage | $30-60 per bag | Only in checkout |
| Seat selection | $15-50 | After booking |
| Resort fees | $25-50/night | In fine print |
| Parking | $20-40/day | Not in room rate |
| Taxes | 10-20% | Added at checkout |
| Booking fees | $5-25 | OTA markup |

## Platform Price Variance

Same flight/hotel shows different prices:
- **Airline/hotel direct** — Often has best loyalty perks, price match
- **OTAs (Expedia, Booking)** — Sometimes cheaper, less flexibility
- **Aggregators (Google Flights, Kayak)** — Good for comparison, don't book there
- **Points/miles** — Calculate cents-per-point to compare fairly

## Dynamic Pricing Detection

- **Incognito doesn't help** — Airlines price by route demand, not your cookies
- **Tuesday afternoon spikes** — Some routes spike mid-week then drop
- **Event-driven surges** — Conferences, festivals, sports = 2-3x normal rates
- **Currency arbitrage** — Booking in different currency can save 5-10%

## Post-Booking Monitoring

- **Price drop refunds** — Some airlines/hotels credit difference if price drops
- **Free cancellation windows** — Rebook at lower price, cancel original
- **Credit card protections** — Some cards cover price drops automatically

## Seasonal Patterns

| Destination Type | Cheapest | Most Expensive |
|------------------|----------|----------------|
| Beach resorts | Sep-Nov | Dec-Apr |
| Europe | Nov-Mar | Jun-Aug |
| Ski resorts | Oct, Apr | Dec-Mar |
| Business cities | Weekends | Weekdays |

Shoulder season savings: typically 30-50% vs peak.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "price",
  "displayName": "Price",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771088156585,
    "commit": "https://github.com/openclaw/skills/commit/9e3a672637b71cb29f2d69a91f0f9eb01f36282d"
  },
  "history": []
}
```

