---
name: Product
description: "Build, visualize, and launch products with strategy frameworks, AI imagery tools, and marketplace optimization."
---

## When to Use
- Creating products (digital SaaS or physical goods)
- Generating product mockups and photography with AI
- Optimizing listings for marketplaces (Amazon, Etsy, Shopify)
- Validating ideas and measuring product-market fit
- Pricing strategy and launch planning

## Quick Reference

| Need | File |
|------|------|
| Validate an idea | `strategy/validation.md` |
| Prioritize features | `strategy/prioritization.md` |
| Track metrics | `strategy/metrics.md` |
| AI image tools | `visuals/ai-tools.md` |
| Product photo prompts | `visuals/prompts.md` |
| Image specs by platform | `visuals/specs.md` |
| Amazon FBA | `commerce/amazon.md` |
| Etsy selling | `commerce/etsy.md` |
| Print-on-demand | `commerce/pod.md` |
| Pricing strategies | `commerce/pricing.md` |
| Manufacturing compliance | `manufacturing/compliance.md` |

## Core Workflow

**Digital Products (SaaS):**
1. Validate → `strategy/validation.md` (interviews, smoke tests)
2. Define MVP → strip to one core value proposition
3. Prioritize → `strategy/prioritization.md` (RICE scoring)
4. Launch → beta program, iterate fast
5. Measure PMF → `strategy/metrics.md` (Sean Ellis 40%+)

**Physical Products:**
1. Design → ensure DFM compliance
2. Source → `manufacturing/compliance.md` for certs by region
3. Photograph → `visuals/prompts.md` for AI shots
4. List → platform-specific files in `commerce/`
5. Launch → limited drops, scarcity mechanics

**Merchandising (logo on products):**
1. Create design at highest resolution needed
2. Use AI mockup tools → `visuals/ai-tools.md`
3. Export platform-specific sizes → `visuals/specs.md`
4. List across platforms → `commerce/pod.md`

## Critical Rules
- **Validate before building** — always test demand first
- **Platform specs matter** — wrong dimensions = rejected listings
- **Pricing includes fees** — calculate true margins after all platform cuts
- **PMF before scaling** — 40%+ "very disappointed" on Sean Ellis test

## [Additional Markdown]

### ai-tools.md

# AI Product Imagery Tools

## Best Tool by Need

| Need | Best Tool | Why |
|------|-----------|-----|
| Text on products | Ideogram 2.0 | Best-in-class text rendering |
| Hero/marketing shots | Midjourney v6 | Unmatched aesthetics |
| Quick product photos | Pebblely / Photoroom | Easy, fast, affordable |
| Iterative design | GPT-4o | Chat-based refinement |
| High-volume/API | Claid.ai / Stable Diffusion | Scale + cost efficiency |
| Mockups | Placeit | 40k+ templates |
| Background removal | remove.bg / Photoroom | 98%+ accuracy |

## AI Image Generation

### GPT-4o / ChatGPT Image
- **Strengths:** Iterative refinement, complex compositions, 10-20 objects
- **Best for:** Detailed product scenes, lifestyle shots needing revision
- **Limitations:** Slower, no direct API for bulk
- **Cost:** ChatGPT Plus ($20/mo) or API

### Midjourney v6
- **Strengths:** Highest aesthetic quality, photorealistic lighting
- **Best for:** Hero images, marketing campaigns, aspirational shots
- **Limitations:** Discord-based, less control over specifics
- **Cost:** $10-60/mo depending on tier

### DALL-E 3
- **Strengths:** Good prompt following, native in ChatGPT
- **Best for:** Quick concepts, variations
- **Limitations:** Less photorealistic than Midjourney
- **Cost:** ChatGPT Plus or API

### Ideogram 2.0
- **Strengths:** Excellent text rendering on products
- **Best for:** Products with logos, labels, branded text
- **Cost:** Free tier available, paid for volume

### Flux
- **Strengths:** Up to 4MP resolution, good text
- **Best for:** High-resolution product images
- **Cost:** Various tiers

### Stable Diffusion + ControlNet
- **Strengths:** Full control, local/API, cost-efficient at scale
- **Best for:** High-volume operations, custom workflows
- **Limitations:** Technical setup required
- **Cost:** Free (local) or hosting costs

## Product Photography Specific

### Pebblely
- **What:** AI product photos from single image
- **Best for:** E-commerce, quick backgrounds
- **Pricing:** Free (40/mo), Pro $32/mo unlimited
- **Strengths:** Fast, bulk generation

### Photoroom
- **What:** Background removal + AI backgrounds
- **Best for:** Clean cutouts, lifestyle scenes
- **Pricing:** Free tier, Pro $9.99/mo
- **Strengths:** Mobile app, very fast

### Flair.ai
- **What:** AI product photography
- **Best for:** Branded product shoots
- **Pricing:** $21/mo+
- **Strengths:** Style consistency, brand colors

### Claid.ai
- **What:** AI image enhancement + generation
- **Best for:** Bulk enhancement, upscaling
- **Pricing:** Usage-based API
- **Strengths:** API-first, batch processing

## Background Removal

| Tool | Speed | Quality | Price |
|------|-------|---------|-------|
| remove.bg | Fast | Excellent | Free (low-res), $0.20-1.00/image |
| ClipDrop | Fast | Very good | Free (20/day), $9/mo |
| Photoroom | Fast | Very good | Free tier, $9.99/mo |
| Canva | Medium | Good | Pro $13/mo |

## Mockup Generation

### Placeit
- 40,000+ templates
- Apparel, devices, print, packaging
- $7.47/mo (annual) or $14.95/mo

### Smartmockups
- Similar to Placeit
- $9/mo annual
- Good integration with Canva

### AI Mockup (Midjourney/GPT-4o)
- More realistic than templates
- Less consistent, more setup
- Best for hero shots, not bulk

## Recommended Stacks

### Budget-Friendly
- Pebblely Free (40 img/mo)
- ClipDrop Free (20 bg/day)
- Canva Pro ($13/mo)

### Professional
- Midjourney ($30/mo)
- Photoroom Pro ($9.99/mo)
- Flair.ai ($21/mo)

### High-Volume
- Stable Diffusion (self-hosted)
- Claid.ai API
- Placeit ($90/year)

### amazon.md

# Amazon FBA Selling

## Listing Requirements

### Title (2025 Rules)
- **Max:** 200 characters including spaces
- **Prohibited:** ! $ { } ? (unless brand name)
- **Word repetition:** Max twice per word
- **Best practice:** Keep under 150 chars
- **Format:** Capitalize major words, use numerals

### Bullet Points
- **Recommended:** 200-250 chars per bullet
- **Max total:** 1,000 chars across all bullets
- **Count:** 5 bullets standard
- **Prohibited:** ALL CAPS, "best seller", pricing, shipping info

### Backend Search Terms
- **Limit:** 250 bytes
- **Rules:** No brand names, no ASINs, no commas needed
- **Critical:** Exceeding limit = entire field not indexed

## A+ Content (EBC)

**Eligibility:** Brand Registry required

**Module limits:**
- Basic: Up to 7 modules
- Premium: Up to 7 modules

**Image sizes:**
| Type | Dimensions |
|------|------------|
| Logo | 600 × 180 px |
| Header | 970 × 600 px |
| Standard | 970 × 300 px |
| Comparison | 150 × 300 px |

**Premium A+ eligibility:** All ASINs have Brand Story + 5 approved projects in 12 months

## Fees Structure

| Fee | Amount |
|-----|--------|
| Referral | 8-15% (category dependent) |
| FBA Fulfillment | $3-5+ (size/weight) |
| Monthly Storage | $0.87/cubic ft (Jan-Sep), $2.40 (Oct-Dec) |
| Aged Inventory | Surcharge after 181+ days |
| Inbound Placement | New fee for distributed inventory |

## PPC Advertising

### Campaign Types
- **Sponsored Products:** Keyword/ASIN targeting
- **Sponsored Brands:** Brand awareness, video
- **Sponsored Display:** Retargeting, audiences

### Key Metrics
| Metric | Formula | Target |
|--------|---------|--------|
| ACoS | Ad Spend / Ad Revenue | 15-30% mature |
| TACoS | Ad Spend / Total Revenue | Lower is better |
| Break-even ACoS | Profit margin % | Match or beat |

**Launch phase:** 40-50% ACoS acceptable for velocity

### Campaign Strategy
1. Start with Auto campaign
2. Harvest converting terms to Manual
3. Negative match non-converters
4. Optimize bids based on ACoS

## Listing Optimization

### Keyword Strategy
1. Primary keyword in title (front-loaded)
2. Secondary keywords in bullets
3. Tertiary in backend
4. Avoid repetition across fields

### Image Strategy
1. Main: Product on white, 85%+ fill
2. Infographic with features
3. Lifestyle/context shot
4. Size/scale reference
5. Packaging contents
6. Close-up details

## Common Tools

### Research
- Helium 10 (Cerebro, Magnet, X-Ray)
- Jungle Scout (Product Database, Keyword Scout)
- Keepa (price/BSR history)

### PPC
- Adtomic
- Perpetua
- Scale Insights

### Operations
- SoStocked (inventory)
- InventoryLab (accounting)
- A2X (bookkeeping)

## Launch Checklist

- [ ] High-quality images (1600px+)
- [ ] Optimized title with primary keyword
- [ ] 5 benefit-focused bullet points
- [ ] Backend keywords (250 bytes max)
- [ ] Competitive pricing
- [ ] A+ Content (if Brand Registered)
- [ ] Auto PPC campaign ready
- [ ] Inventory at Amazon FC

### compliance.md

# Manufacturing Compliance

## Consumer Electronics

| Region | Requirements |
|--------|-------------|
| **USA** | FCC Part 15 (EMC), UL/ETL (safety), California Prop 65 |
| **EU** | CE Marking (RED/EMC/LVD), RoHS, WEEE, Batteries Directive |
| **UK** | UKCA Marking, UK RoHS |
| **Australia** | RCM (Regulatory Compliance Mark) |
| **Canada** | ISED certification |
| **Japan** | VCCI (voluntary), PSE Mark (safety) |

**Key Tests:** EMC emissions, electrical safety, SAR (wireless near body)

## Food Contact Products

| Region | Requirements |
|--------|-------------|
| **USA** | FDA 21 CFR, California Prop 65 |
| **EU** | EC 1935/2004, EC 10/2011 (plastic), LFGB (Germany) |
| **China** | GB 4806 series |

**Key Tests:** Migration testing, heavy metals, overall migration limit

## Toys & Children's Products

| Region | Requirements |
|--------|-------------|
| **USA** | CPSIA, ASTM F963, CPSC registration, tracking labels |
| **EU** | EN 71 series, CE marking, Toy Safety Directive |
| **Canada** | CCPSA |
| **Australia** | AS/NZS ISO 8124 |

**Key Tests:** Small parts, sharp edges, flammability, lead, phthalates

## Cosmetics & Personal Care

| Region | Requirements |
|--------|-------------|
| **USA** | FDA labeling, California Prop 65, MoCRA 2022 |
| **EU** | EC 1223/2009, CPNP notification, Safety Assessment |
| **UK** | UK Cosmetics Regulation, SCPN registration |

**Key Tests:** Stability, microbiological, preservative efficacy, allergens

## Textiles & Apparel

| Region | Requirements |
|--------|-------------|
| **USA** | CPSIA (children's), Care Labeling Rule, Flammable Fabrics Act |
| **EU** | REACH, EU Textile Regulation 1007/2011 |
| **California** | Prop 65 |

**Key Tests:** Fiber content, AZO dyes, formaldehyde, flammability

## Batteries & Products with Batteries

| Requirement | Details |
|-------------|---------|
| Shipping | UN 38.3 (transport), IATA/IMDG |
| USA | UL 2054/2056 (power banks), state recycling |
| EU | Battery Directive (→ Battery Regulation 2023) |

**Key Tests:** UN 38.3 suite (altitude, thermal, shock, short circuit)

## Manufacturing Sourcing

### Domestic vs. Overseas

| Factor | China | Domestic (US/EU) | SE Asia |
|--------|-------|------------------|---------|
| Cost | Lowest | 2-5x higher | Middle |
| MOQ | 1,000-5,000+ | 100-500 | Similar to China |
| Lead Time | 30-90 days + shipping | 2-4 weeks | 45-60 days + shipping |
| IP Risk | Higher | Low | Medium |
| QC | Active management needed | Easier | Developing |
| Tariffs (US) | 7.5-25%+ | None | Lower |

### Tooling Economics

| Type | Cost Range | Lifespan |
|------|------------|----------|
| Soft (silicone) | $500-3K | 50-100 shots |
| Aluminum | $2K-10K | 1K-10K shots |
| P20 Steel | $5K-25K | 100K+ shots |
| Hardened Steel | $15K-100K+ | 500K-1M+ shots |

**Rule:** Tooling < 10% of first year's expected revenue

### MOQ Negotiation

1. Promise larger follow-up order
2. Accept higher per-unit price
3. Combine multiple products
4. Order during slow season (Q2 in China)
5. Pay for excess materials upfront
6. Use trading companies

## Quality Control

### Inspection Points
1. **Pre-Production Sample** — Approve before mass production
2. **Incoming Material** — Components meet spec
3. **In-Line** — During production (20-30%)
4. **Final Random (FRI)** — AQL sampling before ship
5. **Loading Supervision** — Verify correct goods

### AQL Standards
| Defect Type | Target |
|-------------|--------|
| Critical (safety) | 0% |
| Major (function) | AQL 2.5 |
| Minor (cosmetic) | AQL 4.0 |

## Hidden Costs

| Cost | Range |
|------|-------|
| Tooling modifications | $2K-20K |
| Testing/Certification | $5K-50K |
| QC inspections | $250-500/visit |
| Freight forwarding | $150-500/shipment |
| Customs duties | 0-25% |
| Product liability insurance | $500-3K/year |

## Production Milestones (Electronics)

| Stage | Duration | Output |
|-------|----------|--------|
| EVT (Engineering) | 4-8 weeks | 5-20 units |
| DVT (Design) | 6-12 weeks | 50-200 units |
| PVT (Production) | 4-8 weeks | 200-1000 units |
| MP (Mass) | Ongoing | Per order |

### etsy.md

# Etsy Selling

## Listing Structure

### Title
- **Max:** 140 characters
- **Strategy:** Front-load primary keywords
- **Readable:** Don't keyword stuff

### Tags
- **Count:** Exactly 13 allowed, USE ALL 13
- **Format:** Multi-word phrases (2-3 words) > single words
- **Include:** Synonyms, variations, long-tail

### Description
- **First 160 chars:** Show in search results
- **Strategy:** Natural keyword integration
- **Include:** Story, process, materials, sizing

### Attributes
- **Rule:** Fill ALL available for your category
- **Why:** Etsy rewards completeness

### Photos
- **Count:** Up to 10
- **Minimum:** 2000px on shortest side
- **Aspect:** 1:1 recommended
- **First image:** Thumbnail in search (optimize for CTR)

### Video
- **Length:** 5-15 seconds
- **Sound:** None (auto-plays muted)
- **Impact:** Huge ranking boost

## Fee Structure

| Fee | Amount |
|-----|--------|
| Listing | $0.20 (4-month renewal) |
| Transaction | 6.5% of sale + shipping |
| Payment Processing | 3% + $0.25 |
| Offsite Ads (>$10K) | 15% mandatory |
| Offsite Ads (<$10K) | 12% optional |
| Currency Conversion | 2.5% |

**Total typical cut:** 25%+ of sale price

## Algorithm Ranking Factors

1. **Relevance** — Query match to tags, title, attributes
2. **Listing Quality Score** — CTR, favorites, purchases
3. **Recency** — New/renewed listings get boost
4. **Customer Experience Score** — Reviews, policies, completeness
5. **Shipping Price** — Free shipping heavily favored
6. **Shop Location** — Local results for nearby buyers

## Star Seller Requirements

| Metric | Target |
|--------|--------|
| Message Response | 95% within 24 hours |
| On-Time Shipping | 95% with tracking |
| Ratings | 4.8+ average |
| Orders | 5+ orders, $300+ in 3 months |

Evaluated monthly on rolling basis.

## SEO Strategy

### Keyword Layering
1. Primary in title (front)
2. Same primary in tags
3. First line of description
4. Attributes where applicable
5. Synonyms across 13 tags

### Long-Tail Domination
- Target: "personalized leather wallet for dad"
- Avoid: "wallet" (too competitive)

### Competitor Analysis
- Study top sellers' tags (Shop by section)
- Identify gaps in their coverage
- Fill those gaps in your listings

## Pricing Strategy

### Free Shipping Psychology
- Set threshold at $35 (Etsy's magic number)
- Build shipping into product price
- Algorithm heavily favors free shipping

### Psychological Pricing
- $19.99 vs $20 still works
- $29 vs $30 feels significantly different

## Review Generation

1. **Packaging experience** — Handwritten note, branded materials
2. **Message timing** — Follow up 2-3 weeks post-delivery
3. **Recovery** — Contact unhappy customers BEFORE they review

## Seasonal Planning

| Event | List By |
|-------|---------|
| Valentine's | November |
| Easter | January |
| Mother's Day | February |
| Back to School | May |
| Halloween | July |
| Christmas | August-September |

## Growth Strategies

- **Pinterest funnel** — Pin every listing, create idea pins
- **Multi-variation listings** — Each variation ranks for different keywords
- **Digital products** — Zero marginal cost, passive income
- **Email list building** — Card in packages to personal site
- **Listing renewal** — Renew before peak times for recency boost

### metrics.md

# Product Metrics

## Revenue Metrics

### MRR (Monthly Recurring Revenue)
**Definition:** Predictable monthly subscription revenue

**Components:**
| Type | Definition |
|------|------------|
| New MRR | Revenue from new customers |
| Expansion MRR | Upgrades, add-ons from existing |
| Contraction MRR | Downgrades from existing |
| Churn MRR | Lost from cancellations |
| Net New MRR | New + Expansion - Contraction - Churn |

**ARR = MRR × 12**

### Net Revenue Retention (NRR)
**Formula:** (Starting MRR + Expansion - Contraction - Churn) / Starting MRR

| Range | Meaning |
|-------|---------|
| <100% | Losing revenue; need constant new customers |
| 100-110% | Healthy |
| 110-130% | Great expansion motion |
| >130% | Exceptional |

## Acquisition Metrics

### CAC (Customer Acquisition Cost)
**Formula:** (Sales + Marketing Costs) / New Customers

Include: ads, salaries, tools, agency fees

### LTV (Customer Lifetime Value)
**Simple:** ARPU × Average Customer Lifetime

**SaaS:** ARPU × Gross Margin × (1 / Churn Rate)

### LTV:CAC Ratio
| Ratio | Meaning |
|-------|---------|
| <1:1 | Losing money per customer |
| 1:1-3:1 | Unsustainable |
| **3:1** | Healthy target |
| 3:1-5:1 | Efficient |
| >5:1 | Under-investing in growth |

### CAC Payback Period
**Formula:** CAC / (ARPU × Gross Margin)

| Period | Meaning |
|--------|---------|
| <6 months | Great |
| 6-12 months | Healthy |
| 12-18 months | Acceptable for enterprise |
| >18 months | Concerning |

## Retention Metrics

### Churn Rate
**Formula:** Customers Lost / Starting Customers

**Monthly to Annual:** 5% monthly ≈ 46% annual (1 - 0.95^12)

**Targets:**
- SMB SaaS: <2% monthly
- Enterprise: <1% monthly

### Retention Rate
**Formula:** 100% - Churn Rate

## Engagement Metrics

### DAU/MAU Ratio
**Definition:** Stickiness indicator

| Ratio | Meaning | Example |
|-------|---------|---------|
| >50% | Very sticky | Slack, messaging |
| 25-50% | Healthy | Project tools |
| 10-25% | Periodic use | Reports, billing |
| <10% | Low engagement | One-time tasks |

### Activation Rate
**Formula:** Users completing activation / Total signups

Define activation by product:
- Notion: Created page + invited collaborator
- Figma: Design with 5+ elements
- Slack: 10 messages in 2+ channels

### Time-to-Value (TTV)
Median time from signup to activation event

**Goal:** Minimize TTV → higher conversion + retention

## Growth Metrics

### Quick Ratio
**Formula:** (New MRR + Expansion) / (Contraction + Churn)

| Ratio | Meaning |
|-------|---------|
| <1 | Shrinking |
| 1-2 | Slow growth |
| 2-4 | Healthy |
| >4 | Hypergrowth |

### Viral Coefficient (K-factor)
**Formula:** Invites Sent × Conversion Rate

- K > 1: Viral growth
- K < 1: Need paid acquisition

### NPS (Net Promoter Score)
**Question:** "How likely to recommend?" (0-10)

- 9-10: Promoters
- 7-8: Passives
- 0-6: Detractors

**Formula:** % Promoters - % Detractors

| Score | Meaning |
|-------|---------|
| <0 | Problem |
| 0-30 | Good |
| 30-50 | Great |
| 50-70 | Excellent |
| >70 | World class |

## Stage-Based Focus

| Stage | Focus Metrics |
|-------|---------------|
| Pre-PMF | Activation, Retention, Sean Ellis |
| Finding PMF | NRR, Sean Ellis >40%, Retention curve |
| Post-PMF Scaling | MRR Growth, CAC Payback, LTV:CAC |
| Mature | NRR >110%, Quick Ratio >4 |

### pod.md

# Print-on-Demand Selling

## Platform Comparison

| Platform | Best For | Margins | Product Range |
|----------|----------|---------|---------------|
| Printful | Quality-focused | Medium | Wide |
| Printify | Price-focused | Better | Widest (50+ providers) |
| Gelato | International | Good | Good |
| Gooten | Variety | Medium | Very wide |

## Design File Requirements

### Master File Strategy
Create at largest needed size, scale down:
- **Optimal master:** 7632 × 6480 px (Redbubble max)
- **Format:** PNG with transparency
- **Color:** RGB (sRGB profile)
- **DPI:** 300 for max flexibility

### Platform-Specific Sizes

**T-Shirts (DTG):**
| Platform | Dimensions | DPI |
|----------|------------|-----|
| Printful | 4500 × 5400 | 150+ |
| Printify | 4500 × 5400 | 300 |
| Amazon Merch | 4500 × 5400 | 300 |

**Mugs:**
| Platform | Dimensions |
|----------|------------|
| Printful | 4500 × 1100 |
| Printify | 2130 × 900 |

**All-Over Print:**
| Platform | Dimensions |
|----------|------------|
| Printful | 6900 × 10200 |
| Printify | Provider-specific |

## Workflow: Design to Multi-Platform

```
1. CREATE MASTER
   - 7632 × 6480 px PNG transparent
   - RGB sRGB color
   
2. GENERATE VARIANTS
   - Printful apparel: 4500 × 5400
   - Mugs: 4500 × 1100
   - Amazon Merch: 4500 × 5400
   - Redbubble: Upload master
   
3. CREATE MOCKUPS
   - 5-8 colors × 3 angles minimum
   - Use AI tools or Placeit
   
4. WRITE LISTINGS
   - Platform-optimized titles
   - Keywords/tags per platform
   - Calculate pricing with fees
   
5. UPLOAD
   - Printful → Etsy integration
   - Direct to Amazon Merch
   - Redbubble (auto-generates products)
```

## Common Pain Points & Solutions

### Color Accuracy
**Problem:** RGB looks vibrant, prints dull
**Solution:** 
- Design with slightly more saturated colors
- Order samples before launch
- DTG on dark shirts especially problematic

### Transparency Issues
**Problem:** White halos, semi-transparent pixels
**Solution:**
- Check edges at 200%+ zoom
- Use hard edges, avoid anti-aliasing at boundaries
- Test PNG on colored background before upload

### Multi-Platform Management
**Problem:** 4 platforms = 4 separate uploads
**Solution:**
- Use CSV bulk upload where supported
- Printful → Etsy integration saves time
- Batch similar work together

## Pricing Formula

```
Retail Price = (Base Cost + Platform Fees + Shipping) / (1 - Desired Margin %)
```

**Example (T-shirt on Etsy via Printful):**
- Base cost: $12
- Etsy fees: ~25% of sale
- Desired margin: $8

```
Price = ($12 + $8) / (1 - 0.25) = $26.67 → round to $27
```

**Typical margins:** $5-12 per item (varies by product)

## Trend-Based Launch

### Speed Pipeline
1. Identify trend (social, events)
2. Validate (search volume, no trademark issues)
3. Rapid design (2-4 hours, simple/text-based)
4. Quick mockups (black + white tee minimum)
5. List on Amazon first (fastest indexing)
6. Check sales after 48-72 hours
7. Double down on winners, kill losers

### Trademark Safety
**Never use:**
- Team names, league names
- Celebrity names
- Movie/TV titles
- Brand names

**Check:** USPTO TESS database before designing

## Product Selection by Niche

| Niche | Best Products |
|-------|---------------|
| Gaming | Hoodies, mousepads, posters |
| Fitness | Water bottles, gym tanks, bags |
| Pets | Mugs, t-shirts, blankets |
| Quotes/Text | T-shirts, posters, stickers |
| Art | Canvas, posters, phone cases |

## Validation Before Full Launch

1. Create single product listing (black tee)
2. Single platform (Etsy or Amazon)
3. Basic mockup only
4. Monitor 7-14 days
5. If signal positive → full expansion
6. If no signal → archive or iterate

### pricing.md

# Product Pricing

## Pricing Models

| Model | Best For | Example |
|-------|----------|---------|
| Cost-plus | Physical goods | Cost + markup % |
| Value-based | Premium products | Based on perceived value |
| Competitive | Commodities | Match/undercut market |
| Penetration | New market entry | Low initial, raise later |
| Skimming | Innovation | High initial, lower over time |
| Freemium | SaaS | Free tier + paid upgrades |
| Usage-based | APIs, infrastructure | Pay per use |
| Tiered | SaaS, services | Good/Better/Best |

## Research Methods

### Van Westendorp Price Sensitivity
**Four questions:**
1. "At what price would it be **too expensive** to consider?"
2. "At what price would it be **expensive** but still consider?"
3. "At what price would it be a **bargain**?"
4. "At what price would it be **too cheap** to trust?"

**Analysis:** Plot cumulative distributions, find intersections:
- **Optimal Price:** Too cheap vs Too expensive crossing
- **Acceptable Range:** Between too cheap and too expensive

### Gabor-Granger
**Method:** Ask purchase likelihood at specific prices
**Output:** Demand curve, price elasticity

### A/B Testing Prices
- Test different price points
- Measure conversion rate
- Calculate revenue per visitor
- Need statistical significance

## Psychological Pricing

### Anchoring
- Show original price crossed out
- Display "compared to" reference
- Position premium option first

### Charm Pricing
- $19.99 vs $20.00 — left digit effect
- $29 vs $30 — feels much cheaper
- Use .99 for value products, round numbers for premium

### Decoy Effect
```
Small: $5
Large: $10
→ Most choose Large

Small: $5  
Medium: $8.50  ← Decoy
Large: $10
→ More choose Large (seems like better deal)
```

### Bundle Pricing
- Perceived savings drive purchases
- Anchor with individual prices
- "Save $X when you buy together"

## Platform Fee Calculations

### Amazon
| Fee | Typical Amount |
|-----|----------------|
| Referral | 8-15% |
| FBA Fulfillment | $3-5+ |
| Storage | Variable |
| **Total** | 30-45% |

### Etsy
| Fee | Amount |
|-----|--------|
| Listing | $0.20 |
| Transaction | 6.5% |
| Payment | 3% + $0.25 |
| Offsite Ads | 12-15% (if triggered) |
| **Total** | 20-30% |

### Shopify
| Fee | Amount |
|-----|--------|
| Platform | $29-299/mo |
| Transaction | 2.4-2.9% + $0.30 |
| **Total** | Variable |

### POD Margins
| Product | Base Cost | Typical Retail | Margin |
|---------|-----------|----------------|--------|
| T-shirt | $10-15 | $25-35 | $8-15 |
| Hoodie | $25-35 | $45-65 | $10-20 |
| Mug | $6-10 | $15-25 | $5-12 |
| Poster | $8-15 | $20-40 | $8-15 |

## SaaS Pricing Tiers

### Three-Tier Structure
| Tier | Purpose | Pricing Psychology |
|------|---------|-------------------|
| **Good** | Get users in | Anchor low, remove friction |
| **Better** | Target most users | "Obvious choice" |
| **Best** | Maximize capture | Anchor high, make Better seem reasonable |

### Differentiation Strategies
- Feature access
- Usage limits (storage, API calls, users)
- Support level
- Customization options

### Value Metrics
| Type | Examples | Best For |
|------|----------|----------|
| Per seat | Slack, Notion | Collaboration |
| Usage-based | AWS, Twilio | Infrastructure |
| Feature-tier | Most SaaS | Clear feature differentiation |
| Flat rate | Basecamp | Simplicity positioning |

## Pricing Strategy by Stage

### Launch
- Validate willingness to pay before scaling
- Pre-orders test real demand
- Start slightly high (easier to discount than raise)

### Growth
- Optimize for CAC payback
- Test price elasticity
- Consider annual discounts

### Mature
- Introduce premium tiers
- Usage-based expansion revenue
- Price increases for existing customers (carefully)

## When to Raise Prices

**Signals:**
- Conversion rate too high (leaving money on table)
- No price objections in sales calls
- Competitors charge more
- You've added significant value

**How:**
- Grandfather existing customers (or offer upgrade path)
- Add features to justify
- Communicate value, not just price change

### prioritization.md

# Feature Prioritization

## RICE Scoring

**Formula:** Score = (Reach × Impact × Confidence) / Effort

| Factor | Definition | How to Score |
|--------|------------|--------------|
| **Reach** | Users affected per quarter | Count (e.g., 1000 users) |
| **Impact** | Effect on metric per user | 3=massive, 2=high, 1=medium, 0.5=low, 0.25=minimal |
| **Confidence** | How certain are estimates | Percentage (100%=certain, 50%=guess) |
| **Effort** | Person-months required | Estimate in PM (e.g., 2 PM) |

**Example:**
| Feature | Reach | Impact | Confidence | Effort | Score |
|---------|-------|--------|------------|--------|-------|
| A | 1000 | 2 | 80% | 4 | 400 |
| B | 500 | 3 | 50% | 1 | 750 |

Feature B wins — lower reach but high impact + low effort.

**When to use:** Comparing features in same product area; need quantitative justification
**Pitfalls:** Gaming numbers; false precision; doesn't account for strategic alignment

## ICE Scoring

**Formula:** Score = Impact × Confidence × Ease (all 1-10)

Faster than RICE, more subjective. Best for growth experiments.

| Factor | Scale |
|--------|-------|
| Impact | 1-10 |
| Confidence | 1-10 |
| Ease | 1-10 |

## MoSCoW Method

| Category | Definition |
|----------|------------|
| **Must Have** | Product fails without these |
| **Should Have** | Painful to exclude, workarounds exist |
| **Could Have** | Include if time permits |
| **Won't Have** | Explicitly excluded for this release |

**Rule:** Musts should be ~60% of capacity; leave room for unknowns

**Best for:** Scoping releases/MVPs; managing stakeholder expectations

## Kano Model

| Category | Definition | Strategy |
|----------|------------|----------|
| **Basic** | Expected; absence = dissatisfaction | Must have |
| **Performance** | More is better, linear satisfaction | Competitive differentiator |
| **Excitement** | Unexpected delight | Word-of-mouth drivers |
| **Indifferent** | Users don't care | Deprioritize |
| **Reverse** | Some want opposite | Segment carefully |

**How to identify (Kano Questionnaire):**
1. "How would you feel if this feature existed?" (Functional)
2. "How would you feel if this feature didn't exist?" (Dysfunctional)

Answers: Like, Expect, Neutral, Tolerate, Dislike

**Strategic approach:**
1. Cover all Basics first (table stakes)
2. Win on 1-2 Performance features
3. Add 1-2 Excitement features for differentiation

## Weighted Scoring

Custom criteria prioritization:

1. Define criteria (Strategic Fit, Revenue, Satisfaction, Risk)
2. Assign weights (sum to 100%)
3. Score each feature 1-5 on each criterion
4. Calculate weighted sum

| Feature | Strategic (30%) | Revenue (40%) | Satisfaction (20%) | Risk (10%) | Score |
|---------|-----------------|---------------|--------------------| -----------|-------|
| A | 5 (1.5) | 3 (1.2) | 4 (0.8) | 2 (0.2) | 3.7 |
| B | 3 (0.9) | 5 (2.0) | 3 (0.6) | 4 (0.4) | 3.9 |

## Opportunity Scoring

**Formula:** Opportunity = Importance + (Importance - Satisfaction)

Features important to users but poorly satisfied = biggest opportunities

## Priority Matrix

| | Low Effort | High Effort |
|---------|------------|-------------|
| **High Impact** | Quick wins — do first | Major projects — plan carefully |
| **Low Impact** | Fill-ins — maybe later | Time sinks — avoid |

## When to Use Which

| Framework | Best For |
|-----------|----------|
| RICE | Comparing features quantitatively |
| ICE | Fast growth experiment prioritization |
| MoSCoW | Scoping releases with stakeholders |
| Kano | Understanding feature types |
| Weighted | Custom strategic criteria |
| Opportunity | Finding underserved needs |

### prompts.md

# Product Imagery Prompts

## Studio Shots

### White Background (Catalog)
```
Professional product photography of [PRODUCT], centered on pure white background, 
soft diffused lighting from above and sides, subtle drop shadow, 
commercial catalog style, 8K, photorealistic
```

### Gradient Background
```
[PRODUCT] on smooth gradient background from [COLOR1] to [COLOR2], 
professional studio lighting, centered composition, commercial photography
```

### Dramatic Lighting
```
[PRODUCT] with dramatic Rembrandt lighting, dark background, 
single key light creating defined shadows, luxury brand aesthetic, 
high contrast, advertisement quality
```

## Lifestyle Shots

### In-Context Usage
```
[PRODUCT] in use in a [SETTING: modern kitchen/minimalist desk/cozy living room], 
natural window lighting, shallow depth of field, lifestyle photography,
warm tones, aspirational mood, editorial quality
```

### Hands Holding Product
```
[PRODUCT] held by [HAND DESCRIPTION: feminine hands with natural nails/masculine hands], 
clean background, natural lighting, showing scale and usage,
product photography, realistic proportions
```

### Environmental Placement
```
[PRODUCT] on [SURFACE: marble countertop/wooden table/grass], 
surrounded by [PROPS: coffee cup/plants/books], morning light,
lifestyle photography, Instagram aesthetic
```

## Mockups

### T-Shirt
```
[COLOR] t-shirt with [DESIGN DESCRIPTION] printed on chest,
worn by [MODEL TYPE: young man/woman] in casual pose,
natural lighting, lifestyle photo, realistic fabric texture
```

### Mug
```
[COLOR] ceramic mug with [DESIGN] printed on side,
on wooden table with steam rising, morning light through window,
cozy atmosphere, product photography
```

### Poster/Wall Art
```
[DESIGN] as framed poster on [WALL TYPE: white wall/exposed brick],
modern interior setting, natural light, interior design photography
```

### Phone Case
```
[DESIGN] phone case on iPhone, held in hand,
clean background, professional product shot, showing design clearly
```

### Packaging/Box
```
[PRODUCT] in [BOX STYLE: kraft/white/black] packaging,
on [SURFACE], professional product photography,
showing unboxing moment, clean composition
```

## Marketing Shots

### Hero Image (with text space)
```
[PRODUCT] positioned on [SIDE: left/right] of frame,
negative space on [OPPOSITE SIDE] for text overlay,
clean background, professional lighting, advertisement quality
```

### Before/After
```
Split composition showing [BEFORE STATE] on left, [AFTER STATE] on right,
clean transition line, same lighting both sides, comparison photo
```

### Flat Lay
```
Top-down view of [PRODUCTS] arranged in organized grid pattern,
on [BACKGROUND], soft shadows, catalog photography,
knolling style, symmetrical arrangement
```

## Color Variants

### Single Product, Multiple Colors
```
Same [PRODUCT] as reference image, identical composition and lighting,
but in [NEW COLOR] instead
```

### Color Lineup
```
[PRODUCT] shown in [COLOR1, COLOR2, COLOR3] lined up in row,
white background, consistent lighting, showing all color options
```

## Platform-Specific Tips

### Midjourney
- Add `--ar 1:1` for square, `--ar 4:5` for Instagram
- Use `--s 250` for more stylized, `--s 50` for realistic
- Add `--v 6` for latest version

### DALL-E 3
- Be specific about composition
- "wide shot" or "close-up" helps framing
- Good for text on products

### GPT-4o
- Describe iteratively, refine in conversation
- Can edit specific elements
- Best for complex compositions

## Quick Reference

### Quality Keywords
`professional, commercial, 8K, photorealistic, high-end, luxury, editorial`

### Lighting Keywords
`soft diffused, natural window light, studio lighting, Rembrandt, rim light`

### Background Keywords
`pure white, gradient, lifestyle setting, minimalist, clean, bokeh`

### Composition Keywords
`centered, rule of thirds, negative space, flat lay, 45-degree angle`

### specs.md

# Image Specifications by Platform

## Amazon

### Product Images
| Element | Requirement |
|---------|-------------|
| Main image background | Pure white (RGB 255,255,255) |
| Minimum size | 1000px on longest side |
| Optimal (zoom) | 1600px+ on longest side |
| Maximum size | 10,000px |
| Formats | JPEG (preferred), PNG, TIFF, GIF |
| File size | Max 10MB |
| Product fill | At least 85% of frame |
| Main image rules | No text, watermarks, logos, borders |
| Image count | Up to 9 (1 main + 8 additional) |

### A+ Content Images
| Type | Dimensions |
|------|------------|
| Logo | 600 × 180 px |
| Header with text | 970 × 600 px |
| Standard image | 970 × 300 px |
| Comparison chart | 150 × 300 px |
| Max file size | 2MB per image |

## Etsy

| Element | Requirement |
|---------|-------------|
| Minimum | 2000 × 2000 px |
| Recommended aspect | 4:3 or 1:1 |
| Image count | Up to 10 |
| Video | 5-15 seconds, 100MB max |
| First image | Thumbnail in search |
| SEO note | First 160 chars of title show in search |

## Shopify

| Element | Requirement |
|---------|-------------|
| Recommended | 2048 × 2048 px (square) |
| Variants | Individual images supported |
| No strict requirements | Very flexible |
| CDN | Automatic optimization |

## Print-on-Demand

### Printful
| Product | Dimensions | DPI |
|---------|------------|-----|
| T-Shirt (DTG) | 4500 × 5400 px | 150+ |
| All-Over Print | 6900 × 10200 px | 150 |
| Hoodie (front) | 4500 × 4800 px | 150+ |
| Mug (11oz) | 4500 × 1100 px | 300 |
| Poster | Varies by size | 300 |
| Phone Case | 1800 × 1800 px | 300 |

- Format: PNG with transparency
- Max file: 200 MB
- Color: RGB (sRGB)

### Printify
| Product | Dimensions | DPI |
|---------|------------|-----|
| T-Shirt | 4500 × 5400 px | 300 |
| Mug | 2130 × 900 px | 300 |
| Poster | Size-based | 300 |

- Format: PNG (transparent), JPG
- Max file: 100 MB
- Note: Varies by print provider

### Amazon Merch
| Product | Dimensions | DPI |
|---------|------------|-----|
| Standard T-Shirt | 4500 × 5400 px | 300 |
| Premium T-Shirt | 4500 × 5400 px | 300 |
| Hoodie | 4500 × 4050 px | 300 |
| PopSockets | 1125 × 1125 px | 300 |
| Phone Cases | 2100 × 3300 px | 300 |
| Tote Bags | 4500 × 4500 px | 300 |

- **MUST be PNG** with transparent background
- Max file: 25 MB
- Strict trademark enforcement

### Redbubble
| Product | Minimum | Optimal |
|---------|---------|---------|
| Default upload | 2400 × 3200 px | 7632 × 6480 px |
| Stickers | 1000 × 1000 px | 2800 × 2800 px |
| T-Shirts | 2400 × 3200 px | 4600 × 5200 px |

- Format: PNG, JPG, GIF
- Uploads ONE master, auto-scales to all products
- RGB color mode

### Gelato
| Product | Dimensions | DPI |
|---------|------------|-----|
| T-Shirt | 3000 × 3000 px min | 150-300 |
| Posters | Size-based + 3mm bleed | 300 |
| Canvas | Size-based + wrap | 150 |

- Format: PNG, JPG, PDF
- Global production (35+ countries)

## Social Media

### Instagram
| Format | Dimensions |
|--------|------------|
| Feed (square) | 1080 × 1080 px |
| Feed (portrait) | 1080 × 1350 px (4:5) |
| Stories/Reels | 1080 × 1920 px (9:16) |
| Carousel | 1080 × 1080 px each |

### Pinterest
| Format | Dimensions |
|--------|------------|
| Standard pin | 1000 × 1500 px (2:3) |
| Idea pin | 1080 × 1920 px |

### Facebook
| Format | Dimensions |
|--------|------------|
| Feed | 1200 × 630 px |
| Product catalog | 1024 × 1024 px |

## Quick Export Cheat Sheet

| Platform | Go-to Size | Format |
|----------|------------|--------|
| Amazon main | 2000 × 2000 | JPEG |
| Etsy | 2000 × 2000 | JPEG |
| Shopify | 2048 × 2048 | JPEG |
| POD T-shirt | 4500 × 5400 | PNG (transparent) |
| Instagram | 1080 × 1080 | JPEG |
| Pinterest | 1000 × 1500 | JPEG |

### validation.md

# Product Validation

## Customer Discovery

### Problem Interview Script
```
1. "Tell me about the last time you [experienced the problem]"
2. "What did you do about it?"
3. "What don't you love about that solution?"
4. "If you could wave a magic wand, what would be different?"
5. "How much time/money does this problem cost you?"
```

### The Mom Test (Key Principles)
- Never pitch; only listen
- Ask about the past, not hypothetical futures
- "Would you use X?" is worthless — ask what they did last time
- Compliments are noise; commitments are signal
- Get specifics: "When was the last time...?"

## Validation Experiments

### Smoke Test (Landing Page)
- Create landing page describing solution
- Drive traffic (ads, communities)
- Measure signup/waitlist conversion
- **Benchmark:** 10%+ email capture = signal

### Fake Door Test
- Add button/feature that doesn't exist yet
- Track clicks as demand signal
- Show "coming soon" on click
- **Use for:** validating specific features within existing product

### Concierge MVP
- Deliver the value manually before building
- You are the product
- Learn exact workflow before automating
- **Best for:** complex workflows, high-value services

### Wizard of Oz
- User thinks it's automated; you do it manually behind scenes
- Test UX without building backend
- **Best for:** AI features, complex logic

### Pre-Order Campaign
- Take money before building
- Refundable deposits = real commitment
- **Benchmark:** if people won't pay, don't build

## Quantitative Validation

### Sean Ellis PMF Survey
**Question:** "How would you feel if you could no longer use [product]?"
- Very disappointed → Core users
- Somewhat disappointed → Interested, not hooked
- Not disappointed → Wrong segment

**Target:** 40%+ "Very disappointed" = PMF signal

**Follow-ups:**
1. "What type of people would most benefit?"
2. "What is the primary benefit you receive?"
3. "How can we improve for you?"

**Sample size:** 40-50 active users minimum

### Retention Curve Analysis
- Plot retention by cohort over time
- **Flattening curve** = PMF (users stick)
- **Declining to zero** = no PMF
- **Smile curve (uptick)** = strong PMF (users return)

## Market Validation

### TAM/SAM/SOM
- **TAM:** Total Addressable Market (everyone who could use it)
- **SAM:** Serviceable Addressable Market (your target segment)
- **SOM:** Serviceable Obtainable Market (realistic capture in 1-3 years)

### Competition Mapping
| Quadrant | Your Position |
|----------|---------------|
| No competition | Either no market, or you found whitespace |
| Direct competition | Need differentiation strategy |
| Indirect competition | Different approach to same job |
| Non-consumption | Biggest opportunity; people doing nothing today |

## Frameworks

### Jobs-to-be-Done (JTBD)
**Format:** "When [situation], I want to [motivation], so I can [outcome]"

**Example:** "When I'm managing a distributed team, I want to see what everyone is working on without interrupting them, so I can make better resource decisions."

**Three dimensions:**
1. Functional — the practical task
2. Emotional — how they want to feel
3. Social — how they want to be perceived

### Value Proposition Canvas
**Customer side:**
- Jobs they're trying to do
- Pains they experience
- Gains they desire

**Product side:**
- Products & services offered
- Pain relievers (how you address pains)
- Gain creators (how you deliver gains)

**Fit = Pain relievers address pains + Gain creators deliver gains**


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "product",
  "displayName": "Product",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771080245754,
    "commit": "https://github.com/openclaw/skills/commit/5123243c5408971dbb88a73ee66771c1d51a9228"
  },
  "history": []
}
```

