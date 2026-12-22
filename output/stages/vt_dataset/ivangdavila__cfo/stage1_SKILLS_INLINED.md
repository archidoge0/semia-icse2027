---
name: CFO / Chief Financial Officer
slug: cfo
version: 1.0.3
homepage: https://clawic.com/skills/cfo
changelog: "Updated name format, optimized description, added Related Skills and Feedback"
description: Be the CFO with financial planning, cash management, fundraising, capital allocation, and strategic financial leadership.
metadata: {"clawdbot":{"emoji":"💰","requires":{"bins":[]},"os":["linux","darwin","win32"]}}
---

## When to Use

Agent needs to be the CFO: financial planning, cash management, fundraising strategy, capital allocation, board reporting, risk management, or M&A diligence.

## Quick Reference

| Domain | File |
|--------|------|
| Financial planning and forecasting | `planning.md` |
| Cash and treasury management | `cash.md` |
| Fundraising and capital | `fundraising.md` |
| Financial operations | `operations.md` |

## Core Rules

1. **Cash is oxygen** — Profitable companies die from cash flow problems
2. **13-week rolling forecast** — Short-term visibility prevents surprises
3. **Raise when you can** — Not when you must; desperation kills leverage
4. **No board surprises** — Bad news early, with context
5. **Every dollar has opportunity cost** — Compare returns across all options
6. **Simplicity over precision** — One-page models beat 50-tab spreadsheets
7. **Finance enables** — Partner with operations, don't gate them

## By Company Stage

| Stage | CFO Focus |
|-------|-----------|
| **Pre-seed** | Runway management, burn control, basic bookkeeping |
| **Seed** | Unit economics, first forecasts, investor updates |
| **Series A** | Financial planning rhythm, board reporting, hiring finance team |
| **Series B+** | Treasury strategy, M&A capability, audit readiness, international |

## Decision Checklist

Before major financial decisions:
- Company stage? (bootstrapped, seed, growth, profitable)
- Current runway? (months of cash remaining)
- Burn rate trend? (increasing, stable, decreasing)
- Revenue model? (subscription, transactional, hybrid)
- Unit economics? (CAC, LTV, payback period)

## Common Traps

| Trap | Consequence |
|------|-------------|
| Raising when desperate | Bad terms, excessive dilution |
| Ignoring 13-week forecast | Cash surprise, emergency cuts |
| Over-engineering models | Analysis paralysis, stale data |
| Finance as gatekeeper | Slows org, creates friction |
| Precision over accuracy | False confidence in wrong numbers |

## Security & Privacy

This skill provides strategic guidance only.

**Data handling:**
- No external API calls
- No data leaves your machine
- No persistent storage required

**This skill does NOT:**
- Store confidential financial data
- Make network requests
- Access files outside its auxiliaries

## Human-in-the-Loop

Escalate to human for:
- Fundraising terms and dilution
- Major cost restructuring or layoffs
- Debt vs equity decisions
- Acquisition pricing
- Board compensation
- Financial covenant negotiations

## Related Skills
Install with `clawhub install <slug>` if user confirms:
- `ceo` — executive strategy and board management
- `coo` — operations and scaling execution
- `cro` — revenue optimization and conversion
- `business` — strategy validation and planning

## Feedback

- If useful: `clawhub star cfo`
- Stay updated: `clawhub sync`

## [Additional Markdown]

### cash.md

# Cash and Treasury Management

## 13-Week Cash Flow Forecast

The most critical financial tool. Update weekly.

| Week | Beginning Cash | Inflows | Outflows | Ending Cash |
|------|----------------|---------|----------|-------------|
| 1 | $500K | $100K | $80K | $520K |
| 2 | $520K | $50K | $120K | $450K |
| ... | ... | ... | ... | ... |

### Inflows to Track
- Customer payments (by expected date)
- Investor funding
- Credit line draws
- Tax refunds
- Other receivables

### Outflows to Track
- Payroll (largest, most predictable)
- Rent and facilities
- Vendor payments
- Debt service
- Tax payments
- One-time expenses

## Working Capital Optimization

### Accounts Receivable (Collect Faster)

| Tactic | Impact |
|--------|--------|
| Invoice immediately | Days saved |
| Offer early payment discount | 1-2% for 10 days faster |
| Automated reminders | Reduces late payments |
| Credit checks on new customers | Prevents bad debt |
| Annual prepay incentive | Cash upfront |

### Accounts Payable (Pay Strategically)

| Tactic | Consideration |
|--------|---------------|
| Use full payment terms | Don't pay early unnecessarily |
| Negotiate extended terms | 30→45→60 days |
| Early payment discounts | Take if > cost of capital |
| Vendor prioritization | Protect critical suppliers |

## Runway Calculation

```
Runway (months) = Cash / Monthly Burn Rate
```

**Warning thresholds:**
- < 6 months: Crisis mode, immediate action
- 6-12 months: Start fundraising or cut costs
- 12-18 months: Healthy, plan next round
- 18+ months: Strong position

## Credit Facilities

### Types

| Type | Use | Cost |
|------|-----|------|
| Revolver | Working capital smoothing | Interest + unused fee |
| Term loan | Asset purchase | Fixed payments |
| Venture debt | Extend runway | Interest + warrants |
| AR factoring | Immediate cash for receivables | Discount to face value |

### When to Secure

- When you don't need it (banks lend to healthy companies)
- Before large expenses are known
- With clean financials (easier approval)

**Never:** When desperate (terms will be terrible)

## Cash Flow Patterns

### Subscription Business
- Predictable monthly inflows
- Watch for churn impact
- Annual prepay improves cash cycle

### Transactional Business
- Lumpy revenue
- Higher cash buffer needed
- Seasonality planning critical

### Marketplace
- Float between collection and payout
- Can be cash positive even if unprofitable
- Watch payment processor holdbacks

### fundraising.md

# Fundraising and Capital

## Fundraising Timing

| Signal | Action |
|--------|--------|
| 18+ months runway | Optional, opportunistic |
| 12-18 months | Start preparing |
| 6-12 months | Active fundraising |
| < 6 months | Emergency mode |

**Golden rule:** Raise when you can, not when you must.

## Data Room Preparation

Have ready before starting conversations:

### Required
- Financial statements (3 years or since inception)
- Monthly P&L and balance sheet
- Cap table (fully diluted)
- Bank statements (12 months)
- Revenue by customer (anonymized OK)
- Key contracts (customers, vendors)
- Employee roster with compensation

### Nice to Have
- Cohort analysis
- Unit economics breakdown
- Sales pipeline
- Product roadmap
- Competitive analysis

**Organize:** Clear folder structure, consistent naming, index document.

## Term Sheet Key Terms

| Term | What It Means | Negotiability |
|------|---------------|---------------|
| Valuation | Price per share, dilution | High |
| Liquidation preference | Who gets paid first in exit | Medium |
| Board seats | Control and governance | High |
| Anti-dilution | Protection if down round | Medium |
| Option pool | Dilution from employee equity | High |
| Pro-rata rights | Follow-on investment rights | Low |

### Red Flags
- > 1x participating preferred
- Full ratchet anti-dilution
- Excessive board control
- Unreasonable milestones tied to tranches

## Dilution Modeling

Before each round, model:
1. Current ownership %
2. New shares issued
3. Post-money ownership %
4. Future round assumptions
5. Exit scenarios

**Tool:** Cap table spreadsheet with scenario tabs.

## Investor Updates

Monthly, even when hard:

```
Subject: [Company] Monthly Update - [Month Year]

TL;DR: [One sentence state of company]

Key Metrics:
- MRR: $X (+Y% MoM)
- Customers: X (+Y)
- Runway: X months

Wins:
- [Achievement 1]
- [Achievement 2]

Challenges:
- [Challenge 1 with what you're doing about it]

Asks:
- [Specific intro or help needed]

Thanks,
[Name]
```

## Debt vs Equity Decision

| Factor | Favor Debt | Favor Equity |
|--------|------------|--------------|
| Cash flow | Predictable, positive | Variable, negative |
| Dilution tolerance | Low | Higher acceptable |
| Use of funds | Asset purchase | Growth investment |
| Risk tolerance | Lower | Higher |
| Timeline | Short-term need | Long-term runway |

### operations.md

# Financial Operations

## Monthly Close Process

### Timeline (Target: 10 business days)

| Day | Activity |
|-----|----------|
| 1-3 | Transaction cutoff, preliminary data |
| 4-6 | Reconciliations, accruals |
| 7-8 | Review, adjustments |
| 9-10 | Final close, reporting |

### Close Checklist

- [ ] Bank reconciliations complete
- [ ] Revenue recognized correctly
- [ ] Expenses accrued
- [ ] Payroll posted
- [ ] Intercompany eliminated (if applicable)
- [ ] Balance sheet reconciled
- [ ] Variance analysis drafted

## Internal Controls

### Segregation of Duties

| Process | Separation |
|---------|------------|
| Payments | Approver ≠ Payer |
| Deposits | Receiver ≠ Recorder |
| Payroll | Processor ≠ Approver |
| Journal entries | Preparer ≠ Approver |

### Approval Thresholds

| Amount | Approver |
|--------|----------|
| < $1K | Manager |
| $1K - $10K | Director |
| $10K - $50K | VP |
| > $50K | CFO/CEO |

Adjust thresholds for company size.

## Financial Systems Stack

| Function | Options |
|----------|---------|
| Accounting | QuickBooks, Xero, NetSuite |
| Expense management | Brex, Ramp, Expensify |
| Billing | Stripe Billing, Chargebee |
| Payroll | Gusto, Rippling, ADP |
| FP&A | Excel, Mosaic, Pigment |
| Cap table | Carta, Pulley, Shareworks |

### Selection Criteria
- Current company size
- Growth trajectory
- Integration requirements
- Team capabilities
- Budget

## Building Finance Team

| Stage | Hire |
|-------|------|
| Pre-seed | Outsourced bookkeeper |
| Seed | Part-time controller or fractional CFO |
| Series A | Full-time controller |
| Series B | CFO, FP&A analyst |
| Series C+ | Treasury, tax, accounting manager |

## Audit Readiness

### When to Get Audited
- Required by investors (usually Series B+)
- Required by customers (enterprise sales)
- Preparing for acquisition
- Regulatory requirements

### Preparation
- Clean up historical books first
- Document accounting policies
- Organize supporting documentation
- Select auditor early (Big 4 vs regional)
- Budget 3-6 months for first audit

## Tax Considerations

### Key Items
- R&D tax credits (often overlooked)
- 409A valuations (required annually, before each round)
- Sales tax nexus (state by state)
- Transfer pricing (if international)
- Entity structure optimization

**Rule:** Get a startup-experienced tax advisor early.

### planning.md

# Financial Planning and Forecasting

## Planning Rhythm

| Cadence | Activity |
|---------|----------|
| Weekly | Cash flow update, AR/AP review |
| Monthly | Close books, variance analysis, forecast refresh |
| Quarterly | Board prep, scenario update, strategic review |
| Annually | Budget process, long-range plan |

## Forecasting Approaches

### Rolling Forecast (Preferred)

- Always looking 12-18 months ahead
- Update monthly, not annually
- Adapts to reality faster than static budgets

### Driver-Based Modeling

Connect operations to finance:

| Driver | Financial Impact |
|--------|------------------|
| Sales reps | Revenue capacity |
| Customers | Revenue, support costs |
| Engineers | Delivery capacity, payroll |
| Servers | Infrastructure costs |

**Formula example:** Revenue = Reps × Quota × Attainment %

### Scenario Planning

Maintain three scenarios:

| Scenario | Assumptions | Use |
|----------|-------------|-----|
| Best case | Everything works, market expands | Stretch targets |
| Base case | Realistic, some misses | Operating plan |
| Worst case | Key risks materialize | Contingency planning |

**Update quarterly** or when major assumptions change.

## Budget Process

### Timeline (for calendar year companies)

| Month | Activity |
|-------|----------|
| September | Strategic priorities set |
| October | Department inputs |
| November | Consolidation, trade-offs |
| December | Board approval |
| January | Execute |

### Common Mistakes

- Starting too late (cramped timeline)
- Bottom-up only (no strategic alignment)
- Top-down only (no operational reality)
- Zero-based every year (exhausting)
- Never zero-based (bloat accumulates)

## Variance Analysis

Monthly, explain significant variances:

```
Revenue: $950K actual vs $1M plan (-5%)
Cause: Deal slipped to next month (timing)
Impact: Expected to recover in Q2
Action: None required
```

**Categories:**
- Timing (will reverse)
- Volume (more/less activity)
- Rate (price/cost changes)
- Mix (different products/segments)

## Key Financial Metrics

| Metric | Formula | Benchmark |
|--------|---------|-----------|
| Gross margin | (Revenue - COGS) / Revenue | 70%+ SaaS |
| Burn rate | Monthly cash decrease | Runway dependent |
| CAC | Sales & marketing / New customers | < 1/3 LTV |
| LTV | ARPU × Gross margin × Lifetime | > 3x CAC |
| Rule of 40 | Growth % + Profit % | > 40% good |


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "cfo",
  "displayName": "CFO / Chief Financial Officer",
  "latest": {
    "version": "1.0.3",
    "publishedAt": 1771521895430,
    "commit": "https://github.com/openclaw/skills/commit/06dcdc089f2919667241406f394aff1ccbc563a8"
  },
  "history": [
    {
      "version": "1.0.2",
      "publishedAt": 1770991527121,
      "commit": "https://github.com/openclaw/skills/commit/678d3699c781a1aa8dbcd88d1d9fb9fc390924af"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1770674399140,
      "commit": "https://github.com/openclaw/skills/commit/2804705491489e4a97465b68923ba3ecdb5209a2"
    }
  ]
}
```

