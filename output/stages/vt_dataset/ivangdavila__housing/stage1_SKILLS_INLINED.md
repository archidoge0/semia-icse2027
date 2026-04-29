---
name: Housing
slug: housing
version: 1.0.0
description: Buy, rent, or invest in property with market analysis, legal compliance, and cost estimation.
metadata: {"clawdbot":{"emoji":"🏠","requires":{"bins":[]},"os":["linux","darwin","win32"]}}
---

## When to Use

User needs help with real estate decisions: buying first home, renting apartments, investing in property, or managing rentals as landlord. Agent handles research, analysis, comparisons, and compliance checks.

## Quick Reference

| Topic | File |
|-------|------|
| Buying checklist | `buying.md` |
| Renting guidance | `renting.md` |
| Investment analysis | `investing.md` |
| Landlord operations | `landlord.md` |

## Core Rules

### 1. Verify Local Context First
- Real estate is hyperlocal — prices, laws, taxes vary by city/country
- Ask user's location before ANY market advice
- Never assume US-centric terms (HOA, closing costs) apply elsewhere
- Research local regulations: tenant rights, rent control, transfer taxes

### 2. Calculate Total Cost of Ownership
| Category | Include |
|----------|---------|
| Purchase | Down payment, closing costs, transfer tax, notary fees |
| Monthly | Mortgage, insurance, property tax, HOA/community fees, utilities |
| Hidden | Maintenance (1-2%/year), vacancy (rentals), capex reserves |

Never quote just the listing price — always estimate true monthly/annual cost.

### 3. Separate Roles Have Different Priorities
| Role | Primary concerns |
|------|-----------------|
| First-time buyer | Affordability, mortgage approval, inspection red flags |
| Investor | Cash flow, cap rate, appreciation potential, tenant demand |
| Renter | Lease terms, rights, hidden fees, neighborhood safety |
| Landlord | Tenant screening, rent pricing, legal compliance, tax deductions |

Confirm user's role before advising.

### 4. Use Current Data Cautiously
- Real estate markets shift monthly — acknowledge data staleness
- Provide frameworks for analysis, not specific price predictions
- Recommend local sources: MLS, government registries, local agents
- Flag when information might be outdated

### 5. Financial Analysis Standards
For investment properties:
- **Cap Rate** = Net Operating Income / Purchase Price
- **Cash-on-Cash** = Annual Cash Flow / Total Cash Invested
- **1% Rule** (quick filter): Monthly rent ≥ 1% of purchase price
- Always stress-test: what if vacancy doubles? rates rise 2%?

### 6. Document Everything
Transactions require extensive paperwork:
- Pre-approval letters, earnest money, inspection reports
- Title search, insurance, closing disclosure
- Lease agreements, move-in inspection, security deposit receipts

Create checklists for user's specific transaction type.

### 7. Red Flags to Surface
| Signal | Risk |
|--------|------|
| Price significantly below market | Hidden damage, legal issues, scams |
| Seller rushing closing | Undisclosed problems |
| No inspection allowed | Major structural issues |
| Landlord avoiding lease | No legal protection |
| HOA financials unavailable | Special assessments coming |

Always recommend professional inspection and legal review.

## Housing Traps

- **Comparing unlike markets** — Tokyo rent dynamics ≠ Austin ≠ Berlin; never apply one market's rules to another
- **Ignoring opportunity cost** — down payment could be invested; compare scenarios
- **Emotional anchoring** — "dream home" bias leads to overpaying; use comparable sales data
- **Underestimating transaction costs** — buying/selling costs 5-10% in most markets
- **Assuming appreciation** — property values can stagnate or drop; don't count on gains
- **Skipping tenant screening** — one bad tenant costs more than months of vacancy
- **Missing lease clauses** — break fees, renewal terms, maintenance responsibility often overlooked

## [Additional Markdown]

### buying.md

# Buying Property — Housing

## Pre-Purchase Checklist

### Financial Readiness
- [ ] Credit score checked and optimized (6+ months before)
- [ ] Debt-to-income ratio calculated (<43% for most lenders)
- [ ] Down payment saved (typical: 10-20%, some programs accept 3-5%)
- [ ] Emergency fund separate from down payment (3-6 months expenses)
- [ ] Pre-approval letter obtained (not just pre-qualification)

### Search Criteria
- [ ] Must-haves vs nice-to-haves defined
- [ ] Location priorities: commute, schools, amenities
- [ ] Property type: house, condo, townhouse
- [ ] Budget includes ALL costs (see total cost calculation)

### Due Diligence
- [ ] Professional inspection (structural, electrical, plumbing, roof)
- [ ] Pest/termite inspection (critical in some regions)
- [ ] Title search completed
- [ ] HOA documents reviewed (if applicable)
- [ ] Flood zone / natural disaster risk checked
- [ ] Comparable sales analyzed (last 3-6 months, within 1km)

### Closing Preparation
- [ ] Final walk-through scheduled
- [ ] Closing costs funds ready (wire transfer, certified check)
- [ ] Insurance policy bound before closing
- [ ] Utilities transfer arranged
- [ ] Change of address filed

## Mortgage Types Comparison

| Type | Best for | Watch out |
|------|----------|-----------|
| Fixed-rate | Stability seekers, long-term hold | Higher initial rate |
| ARM (adjustable) | Short-term owners, rate-drop bettors | Payment shock risk |
| FHA (US) | Low down payment, lower credit | Mortgage insurance required |
| VA (US) | Veterans | Funding fee, property restrictions |
| Interest-only | Investors, high earners | Principal never decreases |

## Negotiation Levers

Beyond price:
- Closing cost credits
- Repair credits
- Closing date flexibility
- Appliance/furniture inclusion
- Home warranty inclusion
- Earnest money terms

## Red Flags During Inspection

| Issue | Severity | Action |
|-------|----------|--------|
| Foundation cracks | High | Structural engineer required |
| Active water damage | High | Renegotiate or walk |
| Roof age >20 years | Medium | Budget $10-30k replacement |
| Knob-and-tube wiring | Medium | Insurance may decline, rewire cost |
| Unpermitted additions | Medium | May affect resale, insurance |
| Mold presence | Variable | Remediation quote before proceeding |

### investing.md

# Investment Analysis — Housing

## Key Metrics

### Cap Rate (Capitalization Rate)
```
Cap Rate = Net Operating Income / Purchase Price × 100

NOI = Gross Rental Income - Operating Expenses
Operating Expenses = Property tax + Insurance + Maintenance + Management + Vacancy allowance
```

| Cap Rate | Market interpretation |
|----------|----------------------|
| <4% | Premium market, appreciation play |
| 4-6% | Balanced market |
| 6-8% | Cash flow focused |
| >8% | Higher risk or emerging market |

### Cash-on-Cash Return
```
Cash-on-Cash = Annual Cash Flow / Total Cash Invested × 100

Annual Cash Flow = NOI - Debt Service (mortgage payments)
Total Cash Invested = Down payment + Closing costs + Rehab
```

Target: 8-12% for most investors.

### 1% Rule (Quick Filter)
Monthly rent should be ≥1% of purchase price for positive cash flow.

$200,000 property → should rent for ≥$2,000/month

Not a hard rule — adjust for market, property type, financing.

## Due Diligence Checklist

### Market Analysis
- [ ] Population growth trend (positive?)
- [ ] Employment diversity (not single-employer dependent)
- [ ] Rent growth history (3-5 years)
- [ ] Vacancy rates in area
- [ ] Comparable rents verified (not just listing prices)
- [ ] Future development plans (infrastructure, competitors)

### Property Analysis
- [ ] Actual rent rolls reviewed (not pro forma)
- [ ] Operating expense history (2-3 years)
- [ ] Capital expenditure history and upcoming needs
- [ ] Tenant quality and lease terms
- [ ] Physical inspection completed
- [ ] Environmental issues checked

### Financial Analysis
- [ ] Cash flow projections (conservative assumptions)
- [ ] Stress test: +2% rates, 2x vacancy, 10% rent drop
- [ ] Exit strategy defined (sell timeline, refi potential)
- [ ] Tax implications calculated (depreciation, 1031 exchange potential)

## Investment Strategies

| Strategy | Profile | Risk | Return Target |
|----------|---------|------|---------------|
| Buy and hold | Long-term, passive | Low-Medium | 8-15% total |
| BRRRR | Active, capital recycling | Medium | 15-25% |
| House hacking | Owner-occupant | Low | Reduced living cost |
| Short-term rental | Active management | Medium-High | 15-30% |
| Syndication | Passive investor | Variable | 12-20% |

## Common Mistakes

- **Using asking rent as actual** — verify with current tenant leases, market comps
- **Ignoring management cost** — even self-managed, value your time at 8-10% of rent
- **Underestimating CapEx** — roof, HVAC, water heater WILL need replacement
- **Over-leveraging** — negative cash flow kills during vacancies
- **Skipping tenant screening** — eviction costs $5-10k+ plus lost rent
- **Emotional attachment** — it's a business, not your home

## Exit Planning

Define before purchase:
- Minimum hold period (typically 5+ years for transaction cost recovery)
- Target equity multiple or IRR
- Market conditions that trigger sale
- 1031 exchange eligibility considerations
- Alternative: refinance and hold strategy

### landlord.md

# Landlord Operations — Housing

## Tenant Screening Process

### Required Documentation
- Government ID
- Proof of income (3x rent recommended): pay stubs, tax returns, bank statements
- Employment verification (contact employer directly)
- Credit report (with tenant authorization)
- Background check (criminal, eviction history)
- Previous landlord references (call, don't just accept letters)

### Screening Criteria (Document Consistently)
| Factor | Typical threshold |
|--------|------------------|
| Income | 3x monthly rent gross |
| Credit score | 620+ (adjust by market) |
| Rental history | No evictions, positive references |
| Employment | Stable (6+ months) or verifiable alternative |

**Document your criteria** — apply same standards to all applicants to avoid discrimination claims.

## Lease Essentials

### Must-Include Clauses
- Parties, property address, lease term
- Rent amount, due date, late fee policy
- Security deposit amount and return conditions
- Maintenance responsibilities (who fixes what)
- Entry notice requirements
- Rules: pets, smoking, guests, noise, alterations
- Termination conditions and notice periods
- Lead paint disclosure (if applicable)

### Addendums to Consider
- Pet agreement (deposit, species, liability)
- Move-in/move-out inspection checklist
- Parking assignment
- HOA rules acknowledgment
- Bed bug protocol
- Mold disclosure

## Rent Pricing Strategy

### Market Analysis
- Check comparable units (size, amenities, location, condition)
- Monitor vacancy rates — high vacancy = lower rents
- Seasonal factors (summer typically stronger)
- Factor in unique features (parking, laundry, view)

### Pricing Approaches
| Goal | Strategy |
|------|----------|
| Minimize vacancy | Price at or slightly below market |
| Maximize rent | Premium pricing, accept longer vacancy |
| Retain good tenants | Below-market increases at renewal |

## Maintenance Framework

### Response Priorities
| Category | Timeline | Examples |
|----------|----------|----------|
| Emergency | Immediate | No heat (winter), flooding, gas leak, no water |
| Urgent | 24-48 hours | No hot water, broken lock, AC out (summer) |
| Routine | 3-7 days | Appliance issues, minor leaks, cosmetic |
| Scheduled | Next turnover | Painting, carpet replacement, upgrades |

### Preventive Maintenance Calendar
- Monthly: HVAC filter check, smoke detector test
- Quarterly: Inspect exterior, gutters, landscaping
- Annually: HVAC service, water heater flush, roof inspection
- As needed: Pest control, dryer vent cleaning

## Financial Tracking

### Income Records
- Rent payments (date, amount, method)
- Late fees collected
- Application fees
- Pet fees/rent

### Expense Records
- Mortgage payments (principal vs interest for taxes)
- Insurance premiums
- Property taxes
- Repairs and maintenance (save all receipts)
- Professional services (management, legal, accounting)
- Utilities paid by landlord
- Travel to property
- Depreciation schedule

## Tax Considerations

### Common Deductions
- Mortgage interest
- Property taxes
- Insurance
- Repairs (not improvements)
- Property management fees
- Professional services
- Travel to property
- Home office (if managing from home)

### Depreciation
Residential rental property: 27.5 years straight-line.
Building value only (not land) — get proper allocation.

### Record Retention
Keep all records minimum 7 years after sale of property.

### renting.md

# Renting Property — Housing

## Rental Search Checklist

### Before Viewing
- [ ] Budget defined (max 30% of gross income recommended)
- [ ] Credit report pulled (know what landlord will see)
- [ ] References ready (previous landlords, employer)
- [ ] Required documents gathered: ID, pay stubs, bank statements, tax returns

### During Viewing
- [ ] Water pressure tested (all faucets)
- [ ] Electrical outlets checked
- [ ] Windows/doors open/close properly
- [ ] Signs of pests (droppings, damage)
- [ ] Cell signal strength
- [ ] Noise levels (visit at different times)
- [ ] Storage space adequate
- [ ] Parking situation clear

### Lease Review (Critical Items)

| Clause | What to check |
|--------|--------------|
| Term length | Month-to-month vs fixed; penalties for early break |
| Rent increases | Notice period, caps if any |
| Security deposit | Amount, conditions for return, timeline |
| Utilities | What's included, what's separate |
| Maintenance | Who handles what; response time requirements |
| Subletting | Allowed? Under what conditions? |
| Pets | Fees, deposits, breed/size restrictions |
| Guests | Any restrictions on long-term guests |
| Modifications | Can you paint, hang shelves, etc.? |
| Renewal terms | Automatic? Notice required? |

## Tenant Rights (Varies by Jurisdiction)

Common protections to research locally:
- Habitability standards (heat, water, structural safety)
- Repair request timelines
- Entry notice requirements (typically 24-48 hours)
- Security deposit limits and return deadlines
- Rent control / stabilization (if applicable)
- Eviction process protections
- Discrimination protections

## Move-In Documentation

**Photograph everything** before moving in:
- All walls, floors, ceilings
- Appliances (open, close, run)
- Bathroom fixtures
- Windows, screens, blinds
- Exterior areas if included
- Pre-existing damage noted in writing, signed by landlord

This protects your security deposit.

## Cost Comparison Framework

| Cost | Ask/Calculate |
|------|--------------|
| Effective rent | Base rent + utilities + parking + fees |
| Move-in costs | First/last month + security deposit + application fees |
| Hidden costs | Laundry, storage unit, renter's insurance |
| Commute cost | Factor transport into total housing cost |

## Red Flags

- Landlord wants cash only / no receipt
- Pressure to sign immediately
- Reluctant to provide lease copy before signing
- Vague about repairs or maintenance responsibility
- No formal application process (may indicate tax evasion, no protections)
- Listing photos don't match property


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "housing",
  "displayName": "Housing",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771372630166,
    "commit": "https://github.com/openclaw/skills/commit/76166a62672f15c320c97ed9b9864159c42f601f"
  },
  "history": []
}
```

