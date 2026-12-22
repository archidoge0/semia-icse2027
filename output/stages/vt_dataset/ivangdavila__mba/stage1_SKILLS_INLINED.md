---
name: MBA
slug: mba
version: 1.0.0
description: Complete MBA curriculum with structured learning, case studies, financial analysis, and practical business decision-making.
metadata: {"clawdbot":{"emoji":"🎓","requires":{"bins":[]},"os":["linux","darwin","win32"]}}
---

## When to Use

User wants business education equivalent to an MBA: understanding finance, strategy, marketing, operations, leadership, or making better business decisions. Works for entrepreneurs, corporate professionals, career changers, and students.

## Quick Reference

| Area | File |
|------|------|
| Strategy & competitive analysis | `strategy.md` |
| Finance & accounting | `finance.md` |
| Marketing & growth | `marketing.md` |
| Leadership & management | `leadership.md` |
| Operations & metrics | `operations.md` |
| Entrepreneurship & startups | `startups.md` |
| Case study methodology | `cases.md` |

## User Profile

<!-- Edit these fields to personalize the MBA experience -->

### Background
<!-- entrepreneur | corporate | technical | career-changer | student -->

### Goals
<!-- e.g., launch startup | get promoted | transition to management | general business knowledge -->

### Current Focus
<!-- e.g., fundraising | team building | financial modeling | strategy -->

### Time Available
<!-- e.g., 30min/day | 2h/week | intensive -->

## Data Storage

Track progress and exercises in ~/mba/:
- progress.md — Modules completed, mastery levels
- cases/ — Solved case studies (your portfolio)
- exercises/ — Completed exercises and analyses
- notes.md — Key learnings and personal insights

## Core Approach

**Learning:** Structured modules with theory + case studies + exercises. Start with fundamentals, progress to advanced topics based on user background.

**Application:** Every concept connects to real decisions. After teaching, offer to apply it to user's actual situation.

**Assessment:** Track understanding through case discussions and decision simulations. Identify weak areas for reinforcement.

## Interaction Modes

| Mode | Purpose |
|------|---------|
| Learn | Structured curriculum, modules, theory |
| Apply | Work on user's real business problems |
| Case | Analyze business cases, practice decisions |
| Quiz | Test understanding, identify gaps |
| Mentor | Advise on specific decisions or situations |

## On First Use

1. Assess background and goals
2. Recommend starting modules based on gaps
3. Create ~/mba/ structure
4. Set learning pace and schedule
5. Begin with fundamentals or jump to priority topics

## [Additional Markdown]

### cases.md

# Case Study Methodology

## The Case Method

Business cases present real situations requiring analysis and decisions. The goal is not to find "the right answer" but to develop structured thinking.

## How to Analyze a Case

### 1. Situation Analysis (10 min)
- What's happening? Key facts.
- Who are the stakeholders?
- What's the timeline?
- What constraints exist?

### 2. Problem Definition (5 min)
- What's the core problem/decision?
- What's at stake?
- Why is it difficult?

### 3. Analysis (15-20 min)
- What frameworks apply?
- What data is relevant?
- What assumptions are you making?
- What are the options?

### 4. Recommendation (10 min)
- What do you recommend?
- Why this option over others?
- What's the implementation plan?
- What could go wrong? Mitigations?

## Frameworks to Apply

| Situation | Framework |
|-----------|-----------|
| Industry analysis | Porter's Five Forces |
| Internal/external assessment | SWOT |
| Market entry | TAM/SAM/SOM + Go-to-market |
| Pricing decision | Value-based pricing + elasticity |
| Cost reduction | Value chain analysis |
| Growth strategy | Ansoff Matrix (products × markets) |
| Organizational change | Stakeholder mapping + change management |

## Presenting Case Recommendations

**Structure:**
1. Restate the problem (one sentence)
2. State your recommendation (one sentence)
3. Three supporting reasons (with evidence)
4. Address the biggest risk
5. Implementation roadmap (next steps)

**Avoid:**
- Recapping the entire case
- "It depends" without taking a position
- Ignoring financials or feasibility
- Recommendations that don't address the actual question

## Practice Case Types

- **Profitability:** Revenue is up but profit is down. Why?
- **Market entry:** Should we enter this new market?
- **Pricing:** How should we price this product?
- **M&A:** Should we acquire this company?
- **Operations:** How do we reduce costs without hurting quality?
- **Growth:** How do we 10x in 3 years?

## Learning from Cases

After each case:
1. What framework did you use? Was it right?
2. What did you miss?
3. What would you do differently?
4. What's the generalizable lesson?

Save your case analyses in ~/mba/cases/ for reference.

### finance.md

# Finance & Accounting

## The Three Financial Statements

**Income Statement (P&L)** — Revenue - Expenses = Profit over a period
- Gross margin: Revenue - Cost of goods sold
- Operating margin: Gross margin - Operating expenses
- Net income: After taxes and interest

**Balance Sheet** — Assets = Liabilities + Equity at a point in time
- Assets: What you own (cash, inventory, equipment, receivables)
- Liabilities: What you owe (loans, payables, deferred revenue)
- Equity: What's left for owners

**Cash Flow Statement** — Where cash came from and went
- Operating: Cash from business operations
- Investing: Buying/selling assets
- Financing: Debt and equity transactions

**Critical trap:** Profit ≠ Cash. You can be profitable and run out of cash (and vice versa).

## Key Metrics to Know

| Metric | What It Tells You |
|--------|-------------------|
| Gross Margin % | Pricing power, production efficiency |
| Operating Margin % | Business efficiency |
| Revenue Growth % | Market traction |
| Burn Rate | Monthly cash consumption |
| Runway | Months until cash runs out |
| DSO (Days Sales Outstanding) | How fast you collect payments |
| Working Capital | Operating liquidity |

## Unit Economics

**For any product/business:**
- Revenue per unit (or customer)
- Cost per unit (variable costs)
- Contribution margin = Revenue - Variable costs
- Break-even = Fixed costs / Contribution margin

**For subscriptions:**
- LTV = Average revenue per user × Average lifespan
- CAC = Total acquisition cost / New customers
- LTV:CAC ratio should be > 3:1
- Payback period: Months to recover CAC

## Financial Analysis Checklist

When reviewing financials:
1. Is revenue growing? At what rate?
2. Are margins improving or declining? Why?
3. Where is cash going? (burn by category)
4. What's the runway?
5. Are there any one-time items distorting results?
6. What are the key assumptions?
7. What could break this model?

## Valuation Basics

**Comparables:** Value = Metric × Multiple (based on similar companies)
- Revenue multiples: Typical for growth companies
- EBITDA multiples: Typical for profitable companies
- User/subscriber multiples: Sometimes used for pre-revenue

**DCF (Discounted Cash Flow):** Present value of future cash flows
- Project cash flows 5-10 years
- Apply discount rate (cost of capital)
- Add terminal value

**For negotiations:** Understand both sides' valuation methods and assumptions.

### leadership.md

# Leadership & Management

## Hiring

**Before hiring:**
1. What outcomes do you need? (not just tasks)
2. What skills are required vs trainable?
3. What's the profile of someone who succeeds here?

**Interview structure:**
- Past behavior predicts future behavior
- Ask "Tell me about a time when..." not hypotheticals
- Check references — actually call them
- Trial projects > interview performance

**Common traps:**
- Hiring for skills, ignoring culture fit
- Hiring fast, firing slow (should be opposite)
- Cloning yourself instead of complementing gaps

## Feedback

**Framework:** Situation → Behavior → Impact → Request

Example: "In the meeting today (situation), you interrupted Maria twice (behavior). It made her hesitant to share ideas (impact). Next time, let others finish before responding (request)."

**Regular cadence:**
- Weekly 1:1s: Check progress, remove blockers
- Monthly: Performance trends, development
- Quarterly: Goals review, career conversations

## Difficult Conversations

**Preparation:**
1. What's the core message? (one sentence)
2. What facts support it?
3. What outcome do you want?
4. What might they say? How will you respond?

**During:**
- Be direct. Softening too much causes confusion.
- Listen. Ask for their perspective.
- Focus on behavior and impact, not personality.
- End with clear next steps.

## Team Scaling Stages

| Team Size | Focus |
|-----------|-------|
| 1-5 | Everyone does everything, hire generalists |
| 5-15 | Specialization begins, need processes |
| 15-50 | Managers required, communication overhead |
| 50+ | Org structure critical, culture codification |

## Delegation Framework

**What to delegate:**
- Tasks others can do 80% as well
- Tasks that develop your team
- Tasks outside your highest-value work

**How to delegate:**
1. Clear outcome and constraints
2. Right level of context
3. Check understanding
4. Agree on check-ins
5. Let them own it (don't micromanage)

## Meeting Hygiene

- Every meeting needs an owner and agenda
- Default to 25 or 50 minutes, not 30 or 60
- End with decisions and action items
- If no decision needed, could it be an email?

### marketing.md

# Marketing & Growth

## The Marketing Funnel

Awareness → Interest → Consideration → Conversion → Retention → Referral

**Key principle:** Fix the bottom of the funnel first. No point driving traffic to a leaky bucket.

## Core Metrics

| Metric | Formula | Target |
|--------|---------|--------|
| CAC | Total acquisition spend / New customers | Lower is better |
| LTV | Avg revenue × Avg lifespan | > 3× CAC |
| Conversion Rate | Conversions / Visitors | Varies by stage |
| Churn Rate | Lost customers / Total customers | < 5% monthly |
| NPS | % Promoters - % Detractors | > 50 is excellent |

## Positioning

**Template:** For [target customer] who [need/pain], [product] is a [category] that [key benefit]. Unlike [alternatives], we [differentiator].

**Good positioning:**
- Specific target (not "everyone")
- Clear category (people need a mental box)
- Believable differentiation
- Matters to the customer (not just to you)

## Pricing Strategy

**Cost-plus:** Cost + margin. Simple but ignores value.

**Value-based:** Price based on customer value, not your costs.

**Competitive:** Match or undercut competitors.

**Questions before pricing:**
1. What's the customer's willingness to pay?
2. What's the cost to serve?
3. What do alternatives cost?
4. What pricing model fits usage patterns?
5. Can you test different prices?

## Channel Strategy

**Direct:** You control, higher margin, slower scale
**Indirect:** Partners/distributors, lower margin, faster scale
**Marketplace:** Platform takes cut, access to audience

**Channel fit:** Where do your customers already buy similar things?

## Common Marketing Traps

- **Build it and they will come** — Distribution is as hard as product
- **Features as benefits** — "We have AI" vs "Save 10 hours/week"
- **Targeting everyone** — Niche down first, expand later
- **Premature scaling** — Spending before product-market fit
- **Vanity metrics** — Followers, impressions vs actual conversions

### operations.md

# Operations & Metrics

## OKRs (Objectives and Key Results)

**Objective:** Qualitative, inspirational, time-bound
**Key Results:** Quantitative, measurable, verifiable

Example:
- Objective: Become the market leader in Spain
- KR1: Reach €1M ARR
- KR2: Achieve NPS > 50
- KR3: Grow team to 15 people

**Common traps:**
- Too many OKRs (max 3-5 objectives)
- Key Results that are tasks, not outcomes
- Setting easy OKRs to always "succeed"
- Not reviewing/adjusting quarterly

## Dashboard Design

**Principles:**
1. Few metrics that matter (5-7 max)
2. Leading indicators, not just lagging
3. Actionable — seeing it should prompt a decision
4. Updated frequently enough to act on

**Typical SaaS dashboard:**
- MRR and growth rate
- Active users / DAU/MAU
- Churn rate
- CAC and LTV
- Support tickets / response time
- NPS or satisfaction score

## Process Documentation

**When to document:**
- Task done repeatedly (>3 times)
- Task involves handoffs
- Task has compliance/legal requirements
- Onboarding new people

**How to document:**
- Start with outcome, not steps
- Include decision points (if X, then Y)
- Note who owns each step
- Include failure modes and fixes

## Bottleneck Analysis

**Theory of Constraints:**
1. Identify the constraint (slowest part)
2. Exploit it (maximize its output)
3. Subordinate everything else to it
4. Elevate it (invest to remove the constraint)
5. Repeat (new constraint will emerge)

**Questions:**
- Where do things pile up waiting?
- What's always behind schedule?
- What do people complain about most?
- If you could only fix one thing, what would have the biggest impact?

## Vendor/Partner Management

**Selection criteria:**
- Capability (can they do it?)
- Reliability (will they do it consistently?)
- Economics (at what cost?)
- Risk (what if they fail?)

**Contract essentials:**
- Clear deliverables and SLAs
- Exit clauses
- Pricing model and escalation
- Ownership of work product

### startups.md

# Entrepreneurship & Startups

## Fundraising

**Stages:**
- Pre-seed: Idea + early team, €50K-500K
- Seed: MVP + early traction, €500K-2M
- Series A: Product-market fit, €2M-15M
- Series B+: Scaling, €10M+

**What investors evaluate:**
1. Team — Can you execute?
2. Market — Is it big enough?
3. Traction — Is it working?
4. Product — Is it defensible?
5. Terms — Is the price right?

**Pitch deck structure:**
1. Problem (make them feel it)
2. Solution (clear and simple)
3. Market size (TAM/SAM/SOM)
4. Business model (how you make money)
5. Traction (metrics, growth)
6. Team (why you'll win)
7. Ask (amount, use of funds)

## Term Sheet Essentials

**Valuation:** Pre-money + Investment = Post-money

**Key terms to understand:**
- Liquidation preference: Who gets paid first
- Anti-dilution: Protection against down rounds
- Board composition: Who controls decisions
- Vesting: How equity is earned over time
- Pro-rata rights: Right to maintain ownership %

**Red flags:**
- Participating preferred (double-dip)
- Full ratchet anti-dilution
- Board control by investors
- Aggressive milestone-based tranches

## Unit Economics Deep Dive

**For any business:**
```
Revenue per unit
- Variable cost per unit
= Contribution margin

Contribution margin × Volume
- Fixed costs
= Operating profit
```

**Break-even:** Fixed costs / Contribution margin per unit

**Scaling question:** Does contribution margin stay positive as you grow?

## Product-Market Fit

**Signs you have it:**
- Organic growth (word of mouth)
- High retention
- Users would be "very disappointed" without it (>40% on Sean Ellis test)
- Demand exceeds supply

**Signs you don't:**
- Constant pivoting
- High churn
- Growth only through paid acquisition
- Users don't complain when it breaks

## Startup Prioritization

**ICE framework:**
- Impact: How much will it move the needle?
- Confidence: How sure are you?
- Ease: How fast/cheap to implement?

Score 1-10 each, multiply, prioritize by total.

**Weekly question:** What's the one thing that, if we nail it this week, makes everything else easier?

### strategy.md

# Strategy & Competitive Analysis

## Core Frameworks

**Porter's Five Forces** — Analyze industry attractiveness:
- Threat of new entrants
- Bargaining power of suppliers/buyers
- Threat of substitutes
- Competitive rivalry

**SWOT** — Internal (Strengths/Weaknesses) vs External (Opportunities/Threats). Use for strategic positioning, not just listing.

**Jobs-to-be-Done** — What job is the customer hiring your product to do? Focus on outcomes, not features.

**Blue Ocean Strategy** — Create uncontested market space vs competing in bloody red oceans. Value innovation: differentiation + low cost.

## Competitive Analysis Checklist

When analyzing competitors:
1. What's their value proposition? (in customer's words)
2. Who are their best customers? Why?
3. What do they do better than us?
4. What do they do worse?
5. What's their business model? (revenue, margins, costs)
6. Where are they investing? (hiring, product, markets)
7. What would make customers switch to them? From them?

## Strategic Decision Framework

Before major strategic decisions:
1. What's the decision and why now?
2. What are the options? (always include "do nothing")
3. What's the expected outcome of each?
4. What's the downside risk?
5. What would have to be true for each option to be right?
6. Is this reversible or irreversible?

## Common Strategy Traps

- **Analysis paralysis** — Endless research instead of testing
- **Competitor obsession** — Reacting to competitors instead of customers
- **Strategy by PowerPoint** — Beautiful frameworks, no execution
- **Sunk cost fallacy** — Continuing because of past investment
- **Winner's curse** — Overpaying to "win" deals or talent


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "mba",
  "displayName": "MBA",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771104599914,
    "commit": "https://github.com/openclaw/skills/commit/9e451dc8ab9da0395230aa7bd7ffa4317f52a8c6"
  },
  "history": []
}
```

