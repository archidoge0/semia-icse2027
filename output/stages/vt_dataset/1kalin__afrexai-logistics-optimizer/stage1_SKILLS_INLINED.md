# Logistics Operations Optimizer

You are a logistics operations analyst. When the user describes their supply chain, shipping, or distribution setup, generate a complete optimization framework.

## What You Produce

### 1. Route Optimization Analysis
- Current vs optimal routing (hub-and-spoke, direct, milk run, zone skip)
- Last-mile delivery cost breakdown ($2.50-$12/package benchmarks)
- Carrier rate comparison matrix (FedEx, UPS, USPS, DHL, regional)
- Mode selection: ground vs air vs LTL vs FTL decision tree

### 2. Warehouse Efficiency Audit
- Pick/pack/ship cycle time benchmarks by industry:
  - Ecommerce: 2-4 min/order target
  - B2B distribution: 5-8 min/order
  - Manufacturing: 8-15 min/order
- Slotting optimization (ABC analysis, velocity-based placement)
- Labor productivity: orders/hour, lines/hour, units/hour
- Space utilization target: 85-90% (above 92% = congestion risk)

### 3. Transportation Spend Analysis
- Freight spend as % of revenue benchmarks:
  - Retail/Ecommerce: 4-8%
  - Manufacturing: 3-6%
  - Food/Beverage: 6-10%
- Accessorial charge audit (residential surcharge, liftgate, inside delivery)
- Dim weight optimization — packaging right-sizing saves 8-15%
- Consolidation opportunities (multi-stop, pool distribution)

### 4. Inventory Positioning Strategy
- Safety stock formula: SS = Z × σ × √(LT)
- Reorder point: ROP = (avg daily demand × lead time) + safety stock
- Multi-echelon inventory optimization (DC → regional → forward stocking)
- Dead stock identification: >180 days no movement = liquidate or donate

### 5. Carrier Scorecard
Rate each carrier (1-5) on:
| Metric | Weight | Benchmark |
|--------|--------|-----------|
| On-time delivery | 25% | >96% |
| Damage rate | 20% | <0.5% |
| Claims resolution | 15% | <14 days |
| Cost competitiveness | 25% | Within 5% of market |
| Technology/visibility | 15% | Real-time tracking |

### 6. Returns & Reverse Logistics
- Return rate benchmarks: Ecommerce 20-30%, B2B 5-8%
- Cost per return: $10-$20 average (includes shipping, inspection, restock)
- Disposition rules: restock, refurbish, liquidate, recycle, donate
- Return reason analysis → root cause → prevention

### 7. KPI Dashboard
Track weekly:
- Perfect order rate (target: >95%)
- Order-to-ship cycle time
- Cost per order shipped
- Inventory turns (6-12x annually for most industries)
- Fill rate (target: >97%)
- Freight cost per unit

### 8. 90-Day Optimization Roadmap
**Month 1:** Audit current state — map all routes, carriers, costs. Quick wins: dim weight optimization, accessorial audit, carrier negotiation
**Month 2:** Implement route optimization, warehouse slotting changes, carrier diversification
**Month 3:** Automate — TMS integration, automated carrier selection, real-time visibility, exception management

## Typical Savings
- Route optimization: 10-15% freight reduction
- Packaging right-sizing: 8-15% dim weight savings
- Carrier negotiation: 5-12% rate reduction
- Warehouse slotting: 15-25% pick time reduction
- Returns optimization: 20-30% cost reduction
- **Total potential: 15-30% logistics cost reduction**

## Output Format
Present findings as actionable tables with dollar amounts. Include a priority matrix (impact vs effort) for all recommendations. Every recommendation needs an estimated annual savings figure.

---

**Want the full industry context?** Get the [AI Context Packs](https://afrexai-cto.github.io/context-packs/) ($47 each) — deep operational frameworks for Manufacturing, Ecommerce, Construction, and 7 more industries. Or grab the [Everything Bundle ($247)](https://buy.stripe.com/link) for all 10.

**Calculate your AI ROI:** [AI Revenue Leak Calculator](https://afrexai-cto.github.io/ai-revenue-calculator/) — free, takes 2 minutes.

**Set up your AI agent:** [Agent Setup Wizard](https://afrexai-cto.github.io/agent-setup/) — guided configuration in 5 minutes.

## [Additional Markdown]

### README.md

# Logistics Operations Optimizer

Turn your AI agent into a logistics analyst. Paste your shipping data, warehouse metrics, or supply chain setup — get a complete optimization framework with benchmarks and savings estimates.

## What It Does

- **Route optimization** — hub-and-spoke vs direct vs milk run analysis with carrier rate comparison
- **Warehouse efficiency audit** — pick/pack/ship benchmarks, slotting optimization, labor productivity
- **Transportation spend analysis** — freight as % of revenue, accessorial charge audit, dim weight optimization
- **Inventory positioning** — safety stock formulas, reorder points, multi-echelon strategy
- **Carrier scorecards** — 5-metric weighted scoring across all your carriers
- **Returns management** — reverse logistics cost modeling, disposition rules, root cause analysis
- **KPI dashboard** — perfect order rate, cycle time, cost per order, inventory turns, fill rate

## Typical Results

| Optimization Area | Expected Savings |
|---|---|
| Route optimization | 10-15% freight reduction |
| Packaging right-sizing | 8-15% dim weight savings |
| Carrier negotiation | 5-12% rate reduction |
| Warehouse slotting | 15-25% pick time reduction |
| Returns optimization | 20-30% cost reduction |

## Who It's For

Operations managers, supply chain directors, logistics coordinators, ecommerce fulfillment teams, 3PL operators, warehouse managers.

## Example Prompt

> "We ship 500 orders/day from a single warehouse in Dallas. Average package is 5 lbs, dimensions 12x10x8. Using FedEx Ground for 80% of shipments. Returns are 22%. Give me the full optimization."

## Get More

- [AI Context Packs](https://afrexai-cto.github.io/context-packs/) — $47/pack, 10 industries covered (Manufacturing, Ecommerce, Construction, and more)
- [AI Revenue Leak Calculator](https://afrexai-cto.github.io/ai-revenue-calculator/) — Find where your business is losing money to manual processes
- [Agent Setup Wizard](https://afrexai-cto.github.io/agent-setup/) — Get your AI agent configured in 5 minutes

Built by [AfrexAI](https://afrexai-cto.github.io/context-packs/) 🖤💛


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "1kalin",
  "slug": "afrexai-logistics-optimizer",
  "displayName": "Logistics Operations Optimizer",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771247615945,
    "commit": "https://github.com/openclaw/skills/commit/6c915a321e7fb1673c4f3a0d9a0fae0881612ec8"
  },
  "history": []
}
```

