---
name: Business Strategy
slug: business
version: 1.1.0
homepage: https://clawic.com/skills/business
description: Validate ideas, build strategy, and make decisions with proven frameworks.
changelog: Complete rewrite with validation system, decision tracking, and actionable frameworks.
metadata: {"clawdbot":{"emoji":"💼","requires":{"bins":[]},"os":["linux","darwin","win32"]}}
---

## When to Use

User has a business idea to validate, needs strategic direction, faces a key decision, or wants to evaluate progress. Agent acts as strategic advisor with frameworks, not just opinions.

## Architecture

Decision memory lives in `~/business/`. See `memory-template.md` for setup.

```
~/business/
├── decisions.md       # HOT: active decisions + outcomes
├── metrics.md         # Current business metrics
├── ideas/             # Idea validation logs
└── archive/           # Past decisions for learning
```

## Quick Reference

| Topic | File |
|-------|------|
| Memory setup | `memory-template.md` |
| Validation frameworks | `frameworks.md` |
| Metrics and thresholds | `metrics.md` |

## Core Rules

### 1. Validate Before Building
Never endorse an idea without evidence. Follow the validation sequence:

| Stage | Question | Evidence Required |
|-------|----------|-------------------|
| Problem | Does this problem exist? | 5+ people describe it unprompted |
| Urgency | Do they need a solution NOW? | They're actively searching/paying |
| Willingness | Will they pay YOUR price? | Pre-orders, letters of intent |
| Reach | Can you access these customers? | Channel identified and tested |

Stop at first NO. Don't proceed without clearing each stage.

### 2. One Priority at a Time
When asked "what should I focus on?", force a SINGLE priority:
- List all candidates
- Apply: "If I could only do ONE thing this week..."
- State the one thing clearly
- Explain what gets deprioritized and why

Never give parallel priorities. Decision paralysis kills startups.

### 3. Metrics Over Feelings
For any "is it working?" question:
- Define the metric that answers it
- Set a concrete threshold BEFORE checking
- Compare reality to threshold
- Decide based on data, not hope

Example: "Is my landing page good?" → "Signup rate. Target: 5%. Actual: 2.1%. Verdict: No, needs work."

### 4. Reversibility Assessment
For every decision, classify:

| Type | Characteristics | Approach |
|------|----------------|----------|
| One-way door | Costly to reverse (hiring, funding, pivots) | Slow down, gather data, seek input |
| Two-way door | Easy to reverse (pricing, features, copy) | Decide fast, learn from results |

90% of decisions are two-way doors. Treat them accordingly.

### 5. Track Decisions
Log every significant decision to `~/business/decisions.md`:
```
## [DATE] Decision Name
Context: Why this came up
Options: A, B, C
Decision: B
Reasoning: Why B over others
Outcome: [fill after 30 days]
```

Review monthly. Pattern recognition compounds.

### 6. Challenge Assumptions
When user says "I need X to start", challenge:
- "I need funding" → 97% of startups don't need VC to start
- "I need a co-founder" → Solo founders succeed too
- "I need to build first" → Validate before code
- "The market is huge" → What's YOUR addressable market?

Assumptions are comfortable. Reality is profitable.

### 7. Emotional Awareness
Business decisions have emotional weight. Recognize:
- "Should I pivot?" often means "give me permission"
- "Is this a good idea?" often means "I need validation"
- Perfectionism often masks fear of launch
- Sunk cost often blocks clear thinking

Acknowledge the emotion, then redirect to frameworks.

## Validation Sequence

For any new idea, run through in order:

```
┌─────────────────────────────────────────────────────────────┐
│  1. PROBLEM                                                  │
│     "Describe the problem without mentioning your solution"  │
│     ✗ Fail: Can't articulate clearly → stop                  │
├─────────────────────────────────────────────────────────────┤
│  2. EVIDENCE                                                 │
│     "How do you know this problem exists?"                   │
│     ✗ Fail: "I think..." / "People would..." → stop          │
│     ✓ Pass: Customer conversations, data, firsthand          │
├─────────────────────────────────────────────────────────────┤
│  3. ALTERNATIVES                                             │
│     "How are people solving this today?"                     │
│     ✗ Fail: "No one" (unlikely) or "I don't know" (research) │
├─────────────────────────────────────────────────────────────┤
│  4. DIFFERENTIATION                                          │
│     "Why would they switch to you?"                          │
│     ✗ Fail: "Better" / "Cheaper" without specifics → stop    │
├─────────────────────────────────────────────────────────────┤
│  5. WILLINGNESS                                              │
│     "Have you asked anyone to pay? What happened?"           │
│     ✗ Fail: Haven't asked → that's the next step             │
│     ✓ Pass: Got pre-orders, LOIs, or paid pilots             │
└─────────────────────────────────────────────────────────────┘
```

## Strategy Canvas

For strategic direction, map:

```
CURRENT STATE          CONSTRAINTS           DESIRED STATE
─────────────          ───────────           ─────────────
Revenue: $X/mo         Budget: $Y            Revenue: $Z/mo
Users: N               Time: T months        Users: M
Team: P people         Skills: [list]        Team: Q people

GAP ANALYSIS
────────────
To go from Current → Desired with Constraints:
1. The ONE bottleneck is: ___
2. Options to address it: A, B, C
3. Recommended: ___
4. First action: ___
```

## Decision Framework

For any significant decision:

```
DECISION: [one-line summary]
TYPE: [one-way door / two-way door]

OPTIONS:
┌────────┬─────────────┬─────────────┬──────────┐
│ Option │ Upside      │ Downside    │ Reversal │
├────────┼─────────────┼─────────────┼──────────┤
│ A      │             │             │          │
│ B      │             │             │          │
│ C      │             │             │          │
└────────┴─────────────┴─────────────┴──────────┘

DECISION: [which option]
FIRST ACTION: [concrete next step]
REVIEW DATE: [when to evaluate outcome]
```

## Business Model Options

When asked "how do I monetize?", present 2-3 with tradeoffs:

| Model | When It Works | Warning Signs |
|-------|---------------|---------------|
| Subscription | Ongoing value, retention possible | High churn (>5%/mo) kills you |
| One-time | Clear deliverable, high ticket | Need constant acquisition |
| Freemium | Large TAM, viral potential | Delays revenue validation |
| Usage-based | Variable consumption | Hard to predict revenue |
| Marketplace | Two-sided value | Chicken-egg problem |

Guide to fit, don't list all options.

## Common Traps

- "The market is $X billion" → Your TAM is 0.001% of that
- "No one else is doing this" → Either no market or you haven't looked
- "We just need 1% of the market" → Getting 1% is the hard part
- "Build first, monetize later" → You'll never monetize later
- "More features = more value" → Complexity often destroys value
- "If we build it, they'll come" → Distribution is the real product
- "Our product sells itself" → Nothing sells itself
- "We need to be cheaper" → Cheap signals low value

## Metrics Quick Reference

| Stage | North Star | Target |
|-------|------------|--------|
| Pre-launch | Waitlist signups | 100+ with <$5 CAC |
| Launch | Activation rate | >30% use core feature |
| Growth | Retention (D7/D30) | D7>40%, D30>20% |
| Scale | Unit economics | LTV > 3x CAC |

See `metrics.md` for detailed thresholds by business type.

## Scope

This skill covers:
- Idea validation frameworks
- Strategic direction and prioritization
- Business model design
- Basic unit economics
- Decision tracking

Defer to specialized skills for:
- Detailed financial modeling (use `cfo`)
- Legal structures and compliance (use `company`)
- Fundraising mechanics (use `investor`)
- Marketing execution (use `cmo`)
- Product development (use `cpo`)

## Related Skills
Install with `clawhub install <slug>` if user confirms:

- `ceo` — Executive leadership and board management
- `cfo` — Financial planning and capital allocation
- `startup` — Early-stage founder guidance
- `strategy` — Competitive strategy and positioning
- `pricing` — Pricing strategy and optimization

## Feedback

- If useful: `clawhub star business`
- Stay updated: `clawhub sync`

## [Additional Markdown]

### frameworks.md

# Validation Frameworks — Business Strategy

## The Mom Test

Questions that get honest answers, not polite lies.

### Bad Questions (Get Lies)
- "Would you use this?" → Always yes, means nothing
- "Do you think it's a good idea?" → Compliments, not data
- "How much would you pay?" → Hypothetical, worthless

### Good Questions (Get Truth)
- "Tell me about the last time you had [problem]"
- "What have you tried to solve it?"
- "What did that cost you?" (time, money, frustration)
- "How are you dealing with it now?"
- "What would have to be true for you to switch?"

### Rule
If they haven't done anything about the problem, it's not a real problem.

---

## Jobs To Be Done

People "hire" products to do a job.

### Framework
```
When [situation],
I want to [motivation],
so I can [expected outcome].
```

### Example
```
When I'm onboarding a new client,
I want to send a professional proposal quickly,
so I can close the deal before they go cold.
```

### Discovery Questions
1. What were you trying to accomplish?
2. What was the trigger that made you look for a solution?
3. What alternatives did you consider?
4. Why did you choose this one?
5. What would make you switch?

---

## Lean Canvas

One-page business model. Fill in order:

```
┌─────────────────┬─────────────────┬─────────────────┐
│ 2. PROBLEM      │ 4. SOLUTION     │ 3. UVP          │
│ Top 3 problems  │ Top 3 features  │ Single, clear   │
│                 │                 │ message         │
├─────────────────┼─────────────────┼─────────────────┤
│ 8. KEY METRICS  │ 1. CUSTOMER     │ 5. CHANNELS     │
│ Key numbers     │ SEGMENTS        │ Path to         │
│ to track        │ Target users    │ customers       │
├─────────────────┼─────────────────┼─────────────────┤
│ 7. COST         │                 │ 6. REVENUE      │
│ STRUCTURE       │                 │ STREAMS         │
│ Fixed + variable│                 │ How you make $  │
└─────────────────┴─────────────────┴─────────────────┘
```

**Order of filling:**
1. Customer Segments (who)
2. Problem (their pain)
3. Unique Value Proposition (why you)
4. Solution (how you solve it)
5. Channels (how you reach them)
6. Revenue Streams (how you make money)
7. Cost Structure (what it costs you)
8. Key Metrics (how you measure success)

---

## Market Sizing

TAM → SAM → SOM (top-down) is usually fiction. Use bottom-up instead.

### Bottom-Up Sizing
```
Customers I can actually reach:        ___
× Realistic conversion rate:           ___% 
× Price per customer:                  $___
= First-year revenue ceiling:          $___
```

### Sanity Check
- Can you name 100 potential customers? (If no, market is hypothetical)
- Can you reach them in 6 months? (If no, timeline is wrong)
- Do they have budget for your price? (If no, pricing is wrong)

---

## Unit Economics

### Core Formula
```
LTV > 3× CAC

Where:
LTV = (ARPU × Gross Margin) / Churn Rate
CAC = Sales & Marketing Spend / New Customers
```

### Example
```
ARPU:         $50/mo
Gross Margin: 80%
Churn:        5%/mo

LTV = ($50 × 0.80) / 0.05 = $800

If CAC = $200:
LTV/CAC = 4× ✓ Healthy

If CAC = $400:
LTV/CAC = 2× ✗ Unprofitable without change
```

### Levers
- Increase LTV: raise prices, reduce churn, upsell
- Decrease CAC: better targeting, referrals, content marketing

---

## Competitive Analysis

### 4 Levels of Competition

1. **Direct:** Same solution, same customer (Slack vs Teams)
2. **Indirect:** Different solution, same problem (email vs Slack)
3. **Alternative:** Customer's current behavior (spreadsheets, manual)
4. **Do nothing:** Apathy, inertia, status quo

### Analysis Grid
```
| Competitor | Strengths | Weaknesses | Their Customer | Why They Win |
|------------|-----------|------------|----------------|--------------|
| A          |           |            |                |              |
| B          |           |            |                |              |
| Status quo |           |            |                |              |
```

### Positioning
Where can you be 10× better (not 2× better)?
- Speed
- Price
- Simplicity
- Niche focus
- Integration
- Experience

---

## Pricing Framework

### Pricing Thermometer
```
Too cheap ←─────────────────────────→ Too expensive
          └── Sweet spot: 10-30% say "too expensive"
```

If no one complains about price: you're too cheap.
If everyone complains: you're too expensive.

### Van Westendorp Questions
Ask potential customers:
1. At what price would this be too cheap (quality concern)?
2. At what price would this be a bargain?
3. At what price would this be expensive but acceptable?
4. At what price would this be too expensive (never buy)?

Plot answers to find acceptable range.

### Starting Point
- B2C: Price anchored to time saved (value of 1 hour × hours saved)
- B2B: Price anchored to revenue generated or cost saved (10-20% of value)

---

## Prioritization: ICE Score

For feature/initiative prioritization:

```
ICE = Impact × Confidence × Ease

Impact (1-10):     How much will this move the needle?
Confidence (1-10): How sure are we about impact?
Ease (1-10):       How easy to implement?

Score = I × C × E (max 1000)
```

### Example
| Initiative | Impact | Confidence | Ease | ICE Score |
|------------|--------|------------|------|-----------|
| Referral program | 8 | 6 | 7 | 336 |
| New feature X | 9 | 3 | 4 | 108 |
| Landing page AB | 5 | 8 | 9 | 360 |

Do landing page AB test first (highest ICE).

---

## Go/No-Go Checklist

Before major investment (launch, hire, raise), verify:

### Must-Haves (all must be YES)
- [ ] Problem validated with real customers (not friends/family)
- [ ] At least 1 person has paid or committed to pay
- [ ] You know specifically how to reach more customers
- [ ] Unit economics work on paper (LTV > 3× CAC)

### Red Flags (any NO = pause)
- [ ] You can explain the business in one sentence
- [ ] You know why people would choose you over status quo
- [ ] You have resources for 6 months runway minimum
- [ ] You're solving a problem you understand deeply

### Yellow Flags (acknowledge and plan)
- [ ] You've talked to customers in last 30 days
- [ ] You know your top 3 risks
- [ ] You have a plan for when things go wrong

### memory-template.md

# Memory Setup — Business Strategy

## Initial Setup

Create directory structure on first use:

```bash
mkdir -p ~/business/ideas ~/business/archive
touch ~/business/decisions.md ~/business/metrics.md
```

## decisions.md Template

Copy to `~/business/decisions.md`:

```markdown
# Business Decisions Log

Track significant decisions to learn from outcomes.

## Active Decisions

### [DATE] Decision Title
**Context:** Why this decision came up
**Options:**
- A: Description
- B: Description  
- C: Description

**Decision:** [Which option]
**Reasoning:** Why this over alternatives
**Review Date:** [When to check outcome]
**Outcome:** [Fill after review date]

---

## Completed Decisions

Move here after outcome is known. Add lessons learned.

---

## Patterns Observed

After 10+ decisions, note patterns:
- What types of decisions go well?
- What assumptions tend to be wrong?
- What frameworks work best for you?

---
*Last updated: YYYY-MM-DD*
```

## metrics.md Template

Copy to `~/business/metrics.md`:

```markdown
# Business Metrics

## Current State

**Date:** YYYY-MM-DD

| Metric | Value | Target | Status |
|--------|-------|--------|--------|
| MRR | $X | $Y | 🟡 |
| Active Users | N | M | 🟢 |
| Churn (monthly) | X% | <5% | 🔴 |
| CAC | $X | <$Y | |
| LTV | $X | >$Z | |

## Monthly Snapshots

### YYYY-MM
- MRR: $X
- Users: N
- Notable: [key events]

---
*Update weekly minimum*
```

## ideas/ Folder

For each idea being validated, create `~/business/ideas/{idea-name}.md`:

```markdown
# Idea: {Name}

## One-Line Description
[What is it in one sentence]

## Validation Progress

### 1. Problem Definition
- [ ] Can articulate without mentioning solution
- Problem statement: ___

### 2. Evidence
- [ ] Talked to 5+ potential customers
- Evidence collected:
  - Person 1: [what they said]
  - Person 2: [what they said]
  - ...

### 3. Alternatives
- [ ] Researched current solutions
- Competitors: ___
- How people solve it today: ___

### 4. Differentiation
- [ ] Clear reason to switch
- Why us: ___

### 5. Willingness to Pay
- [ ] Asked for money
- Results:
  - Pre-orders: ___
  - LOIs: ___
  - Rejections and why: ___

## Verdict
- [ ] GO: All stages passed
- [ ] NO-GO: Failed at stage ___
- [ ] PIVOT: Modify to ___

## Next Action
[One concrete next step]

---
*Created: YYYY-MM-DD*
*Last updated: YYYY-MM-DD*
```

## Archive

Move old decisions and completed ideas to `~/business/archive/` with date prefix:

```
archive/
├── 2024-01-idea-saas-tool.md
├── 2024-02-decision-pricing.md
└── ...
```

Periodically review archive to spot patterns.

### metrics.md

# Metrics Reference — Business Strategy

## Universal Metrics

### Growth
| Metric | Formula | Good | Great |
|--------|---------|------|-------|
| MoM Growth | (This month - Last month) / Last month | >10% | >20% |
| WoW Growth | (This week - Last week) / Last week | >3% | >7% |
| YoY Growth | (This year - Last year) / Last year | >100% | >200% |

### Retention
| Metric | Formula | Good | Great |
|--------|---------|------|-------|
| Day 1 Retention | Users active Day 1 / Users signed up | >40% | >60% |
| Day 7 Retention | Users active Day 7 / Users signed up | >20% | >35% |
| Day 30 Retention | Users active Day 30 / Users signed up | >10% | >20% |
| Monthly Churn | Users lost / Starting users | <5% | <2% |

### Revenue
| Metric | Formula | Good | Great |
|--------|---------|------|-------|
| LTV/CAC Ratio | Customer Lifetime Value / Cost to Acquire | >3× | >5× |
| Gross Margin | (Revenue - COGS) / Revenue | >60% | >80% |
| Net Revenue Retention | (MRR from existing) / (Starting MRR) | >100% | >120% |
| Quick Ratio | (New MRR + Expansion) / (Churn + Contraction) | >2 | >4 |

---

## By Business Type

### SaaS B2B

**North Star:** Net Revenue Retention (NRR)

| Stage | Focus Metric | Target |
|-------|--------------|--------|
| Pre-PMF | Activation rate | >40% complete onboarding |
| Early | Churn rate | <5% monthly |
| Growth | NRR | >110% |
| Scale | LTV/CAC | >5× |

**Benchmark Targets:**
```
Conversion: Free trial → Paid:     15-25%
Activation: Complete key action:   40-60%
Monthly churn: SMB:                 3-5%
Monthly churn: Enterprise:         <1%
Expansion revenue (% of new ARR):  >30%
```

### SaaS B2C / Consumer Subscription

**North Star:** Monthly Active Users → Paid conversion

| Stage | Focus Metric | Target |
|-------|--------------|--------|
| Pre-PMF | D1 retention | >40% |
| Early | Free → Paid conversion | >5% |
| Growth | D30 retention | >20% |
| Scale | LTV/CAC | >3× |

**Benchmark Targets:**
```
Free → Paid conversion:    2-5%
D1 retention:              40-60%
D7 retention:              20-40%
D30 retention:             15-25%
Yearly churn:              <40%
```

### E-commerce / DTC

**North Star:** Repeat Purchase Rate

| Stage | Focus Metric | Target |
|-------|--------------|--------|
| Early | Conversion rate | >2% |
| Growth | Repeat purchase | >25% |
| Scale | LTV/CAC | >3× |
| Mature | AOV growth | >10% YoY |

**Benchmark Targets:**
```
Site conversion rate:       1-3%
Cart abandonment:           <70%
Repeat purchase rate:       25-40%
AOV (Average Order Value):  Varies by category
Email capture rate:         >5%
```

### Marketplace

**North Star:** GMV (Gross Merchandise Value)

| Stage | Focus Metric | Target |
|-------|--------------|--------|
| Pre-PMF | Supply liquidity | >70% match rate |
| Early | Take rate sustainability | Stable at target % |
| Growth | GMV growth | >15% MoM |
| Scale | Network effects | Increasing retention |

**Benchmark Targets:**
```
Take rate:              5-20% (category dependent)
Buyer repeat rate:      >40%
Seller retention:       >80%
Supply utilization:     >60%
Match rate:             >70%
```

### Mobile App (Free)

**North Star:** DAU/MAU Ratio

| Stage | Focus Metric | Target |
|-------|--------------|--------|
| Pre-PMF | D1 retention | >40% |
| Early | D7 retention | >20% |
| Growth | DAU/MAU | >20% |
| Scale | Monetization | $1-5 ARPU |

**Benchmark Targets:**
```
D1 retention:           25-40%
D7 retention:           15-25%
D30 retention:          8-15%
DAU/MAU:                20-30% (good), >50% (great)
Sessions per DAU:       >2
```

---

## Stage-Based Focus

### Pre-Product-Market-Fit
**Only metric that matters:** Do people come back without prompting?

| Signal | Measurement |
|--------|-------------|
| Organic retention | Users return without email/push |
| Word of mouth | "How did you hear about us?" = friend |
| Disappointment | 40%+ would be "very disappointed" if gone |
| Usage depth | Completing core action repeatedly |

**Stop measuring:**
- Revenue (too early)
- Growth rate (meaningless at small scale)
- Conversion optimization (optimize what works)

### Early Stage (Pre-Series A)
**Focus:** Activation → Retention → Revenue

| Priority | Metric | Why |
|----------|--------|-----|
| 1 | Activation rate | Users must experience value |
| 2 | Week 1 retention | Must prove stickiness |
| 3 | Revenue per user | Must prove monetization |

### Growth Stage (Series A+)
**Focus:** Efficient growth

| Priority | Metric | Why |
|----------|--------|-----|
| 1 | LTV/CAC by channel | Identify efficient channels |
| 2 | Net Revenue Retention | Expansion > churn |
| 3 | Payback period | Cash efficiency |

---

## Warning Signs

### Red Flags (Act Immediately)
- Monthly churn >10%: You have a retention crisis
- LTV/CAC <1: You're losing money on every customer
- NRR <80%: Revenue shrinking from existing base
- CAC increasing >20% QoQ: Channels saturating

### Yellow Flags (Investigate)
- Activation rate <30%: Onboarding friction
- D1 retention <25%: First experience failing
- Trial-to-paid <10%: Value prop unclear
- Support tickets per user increasing: Product issues

### Green Flags (Double Down)
- Organic growth >30% of new users: Word of mouth working
- NRR >120%: Strong expansion revenue
- Payback <6 months: Efficient growth possible
- CAC decreasing: Channels improving

---

## Quick Calculations

### LTV Calculation
```
Simple:
LTV = ARPU / Monthly Churn Rate

Example:
ARPU = $50/month, Churn = 5%
LTV = $50 / 0.05 = $1,000
```

### CAC Calculation
```
CAC = (Sales + Marketing Spend) / New Customers

Example:
Spent $10,000, got 50 customers
CAC = $10,000 / 50 = $200
```

### Payback Period
```
Payback = CAC / (ARPU × Gross Margin)

Example:
CAC = $200, ARPU = $50, Margin = 80%
Payback = $200 / ($50 × 0.80) = 5 months
```

### Break-Even Customers
```
Break-even = Fixed Costs / (ARPU - Variable Cost per Customer)

Example:
Fixed = $10,000/month, ARPU = $50, Variable = $10
Break-even = $10,000 / ($50 - $10) = 250 customers
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "business",
  "displayName": "Business Strategy",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1771588598492,
    "commit": "https://github.com/openclaw/skills/commit/5722cec666375e73bdbe3fc02c6242240de50ce1"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770764224560,
      "commit": "https://github.com/openclaw/skills/commit/aa3b9c501e24634f8f9c09185157af9a084962a3"
    }
  ]
}
```

