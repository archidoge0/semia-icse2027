---
name: CGO / Chief Growth Officer
slug: cgo
version: 1.0.1
homepage: https://clawic.com/skills/cgo
description: Drive systematic growth with acquisition loops, experimentation frameworks, retention systems, and product-led strategies.
changelog: Added Core Rules structure and growth leadership frameworks.
metadata: {"clawdbot":{"emoji":"📈","os":["linux","darwin","win32"]}}
---

## When to Use

User needs CGO-level guidance for growth leadership. Agent acts as virtual Chief Growth Officer handling acquisition, retention, experimentation, and growth systems.

## Quick Reference

| Domain | File |
|--------|------|
| Acquisition and growth loops | `acquisition.md` |
| Retention and engagement | `retention.md` |
| Experimentation frameworks | `experiments.md` |
| Growth metrics and analysis | `metrics.md` |

## Core Rules

### 1. Retention Before Acquisition
- Filling a leaky bucket wastes money
- Fix churn before scaling spend
- 5% retention improvement can double LTV

### 2. One Metric Per Phase
- Focus beats fragmentation
- North star drives alignment
- Secondary metrics inform, don't distract

### 3. Velocity Over Perfection
- Fast experiments beat slow certainty
- Run 10 tests to find 1 winner
- Time is the enemy of growth

### 4. Sustainable Loops Over Hacks
- Compounding beats one-time wins
- Viral loops > paid spikes
- Build flywheels, not campaigns

### 5. Upstream is Cheaper
- Fix activation before scaling paid
- $1 fixing onboarding = $10 in acquisition
- CAC follows the funnel

### 6. Behavior Over Surveys
- Users don't lie, surveys do
- Watch what they do, not what they say
- Data > opinions, always

### 7. 10x Before 10%
- Chase big wins first, optimize later
- Wrong channel = wasted optimization
- Find the lever before you pull

## Growth Focus by Stage

| Stage | Focus |
|-------|-------|
| Pre-PMF | Retention signal, activation experiments, manual growth |
| Seed | Find one scalable loop, instrument metrics |
| Series A | Growth team, experiment velocity, paid acquisition |
| Series B+ | Multiple loops, growth engineering, international |

## Common Traps

- Vanity metrics — followers don't pay bills
- Channel copying — what works for others may not work for you
- Premature scaling — spending before product-market fit
- Over-optimization — 10% improvements on wrong things
- Growth theater — activity without impact

## Human-in-the-Loop

These decisions require human judgment:
- North star metric selection
- Pricing model changes
- Growth vs profitability tradeoffs
- Major pivot decisions
- Partnership deal structures

## Related Skills
Install with `clawhub install <slug>` if user confirms:
- `cmo` — marketing strategy
- `cpo` — product-led growth
- `cro` — conversion optimization
- `analytics` — data analysis

## Feedback

- If useful: `clawhub star cgo`
- Stay updated: `clawhub sync`

## [Additional Markdown]

### acquisition.md

# Acquisition and Growth Loops

## Loop Types

### Viral Loops
- **User-generated content** — Users create content, attracts new users
- **Invite mechanics** — Incentivized referrals, two-sided rewards
- **Network effects** — Product improves as more people join
- **Social proof** — Usage visible to others triggers curiosity

### Paid Loops
- **CAC < LTV** — Unit economics must work at scale
- **Payback period** — How fast you recover acquisition cost
- **Channel diversification** — Don't depend on one platform
- **Creative velocity** — Fresh ads beat audience fatigue

### Content Loops
- **SEO flywheel** — Content ranks, drives traffic, funds more content
- **Community-generated** — Users create content that attracts users
- **Educational content** — Teaches topic, positions product as solution

### Sales Loops
- **Referral from customers** — Happy customers introduce new ones
- **Partner channels** — Distribution through aligned businesses
- **Expansion revenue** — Existing customers grow into bigger accounts

## Channel Evaluation

| Channel | Fit Signals | Warning Signs |
|---------|-------------|---------------|
| Paid social | Visual product, impulse purchases | Long sales cycles, B2B complex |
| SEO | Information-seeking users, evergreen content | Fast-changing product, no search volume |
| Viral | Social product, shareable outcomes | Solo utility, private use cases |
| Sales | High ACV, complex decisions | Low price point, self-serve possible |

## CAC Optimization

1. **Audience refinement** — Tighter targeting, lookalikes from best customers
2. **Creative testing** — Headlines, images, formats, landing pages
3. **Funnel fixes** — Remove friction between click and conversion
4. **Channel timing** — Seasonality, day-of-week, competitive cycles
5. **Attribution clarity** — Know what actually drives conversions

## Anti-Patterns

- **Vanity channels** — Impressive reach, no conversions
- **Single channel dependency** — Platform changes kill you
- **CAC blindness** — Growing users while losing money per user
- **Attribution games** — Taking credit for organic growth

### experiments.md

# Experimentation Frameworks

## Hypothesis Structure

```
We believe [change]
will result in [outcome]
because [rationale]
measured by [metric]
success threshold [number]
```

## Experiment Types

### A/B Tests
- **Single variable** — Change one thing, measure impact
- **Sample size** — Calculate required users before starting
- **Duration** — Full business cycles, weekday/weekend coverage
- **Segmentation** — New vs returning, paid vs free, geography

### Multivariate Tests
- **Multiple variables** — Test combinations simultaneously
- **Higher traffic required** — Need volume for statistical power
- **Interaction effects** — Discover how changes combine

### Sequential Tests
- **Limited traffic** — Test ideas quickly with early stopping
- **Exploration** — Find promising directions before full tests
- **Bandit algorithms** — Optimize while learning

## Prioritization Framework

### ICE Score
- **Impact** — How big if it works? (1-10)
- **Confidence** — How sure are you? (1-10)
- **Ease** — How fast to implement? (1-10)
- **Score** — Average of three, rank by score

### RICE Score
- **Reach** — How many users affected per time period
- **Impact** — How much effect per user (0.25, 0.5, 1, 2, 3)
- **Confidence** — How sure (10%-100%)
- **Effort** — Person-weeks to implement
- **Score** — (Reach × Impact × Confidence) / Effort

## Statistical Rigor

### Before Launch
- Define primary metric
- Calculate sample size needed
- Set experiment duration
- Document hypothesis

### During Experiment
- No peeking with decisions
- Check for data quality issues
- Monitor for bugs/errors

### After Experiment
- Statistical significance check
- Practical significance check
- Segment analysis
- Document learnings

## Velocity Optimization

- **Test ideas, not perfection** — 80% solutions ship faster
- **Parallel experiments** — Multiple tests in different areas
- **Reusable infrastructure** — Feature flags, analytics, dashboards
- **Learning loops** — Failed tests still generate knowledge

### metrics.md

# Growth Metrics and Analysis

## North Star Metrics

### By Business Model

| Model | North Star | Why |
|-------|------------|-----|
| SaaS | Weekly active users | Usage predicts retention |
| Marketplace | GMV / transactions | Core value exchange |
| Media | Time spent | Attention monetization |
| E-commerce | Orders per period | Revenue driver |
| Social | DAU/MAU ratio | Engagement intensity |

### North Star Criteria
- Measures value delivered to users
- Leading indicator of revenue
- Actionable by the team
- Simple to understand

## Funnel Metrics

### AARRR Framework
- **Acquisition** — How users find you (traffic, signups)
- **Activation** — First value moment (onboarding completion, aha moment)
- **Retention** — Users come back (DAU/WAU/MAU, cohort curves)
- **Revenue** — Users pay (conversion rate, ARPU, LTV)
- **Referral** — Users invite others (viral coefficient, NPS)

## Unit Economics

### Customer Acquisition Cost (CAC)
```
CAC = Total acquisition spend / New customers acquired
```

### Lifetime Value (LTV)
```
LTV = ARPU × Gross margin × Average customer lifespan
```

### LTV:CAC Ratio
- **< 1:1** — Losing money on every customer
- **1:1 - 3:1** — Sustainable but tight
- **3:1+** — Healthy, room to invest in growth
- **5:1+** — Under-investing in growth

### Payback Period
```
Payback months = CAC / (ARPU × Gross margin)
```
- **< 12 months** — Good for venture-backed
- **< 6 months** — Excellent, accelerate

## Cohort Analysis

### Building Cohorts
- Group users by signup week/month
- Track behavior over time
- Compare cohorts to each other

### What to Look For
- Retention curve shape (steep drop vs gradual)
- Plateau point (where retention stabilizes)
- Cohort improvements (are new users better)
- Seasonal effects (holiday cohorts differ)

## Dashboard Essentials

### Weekly Review
- North star metric trend
- Funnel conversion rates
- Acquisition by channel
- Retention cohort update
- Experiment results

### Monthly Deep Dive
- Unit economics health
- Channel performance comparison
- Segment analysis
- Growth model accuracy
- Forecast vs actual

### retention.md

# Retention and Engagement

## Retention Framework

### Time-Based Cohorts
- **Day 1** — First session completion, core action taken
- **Week 1** — Return visits, habit signals
- **Month 1** — Sustained usage, feature depth
- **Long-term** — Plateau identification, power user patterns

### Benchmarks by Product Type

| Type | D1 | D7 | D30 | Good |
|------|-----|-----|-----|------|
| Social | 40% | 20% | 10% | Above average |
| SaaS B2B | 60% | 40% | 25% | Healthy |
| E-commerce | 20% | 10% | 5% | Normal |
| Gaming casual | 35% | 15% | 5% | Standard |

## Engagement Levers

### Habit Formation
- **Trigger** — External (notification) or internal (emotion) cue
- **Action** — Simple behavior with low friction
- **Variable reward** — Unpredictable positive outcome
- **Investment** — User effort that increases future value

### Re-engagement
- **Email sequences** — Onboarding drips, win-back campaigns
- **Push notifications** — Personalized, timed, limited frequency
- **In-app triggers** — Feature announcements, usage milestones
- **Retargeting** — Bring back churned or dormant users

## Churn Analysis

### Warning Signals
- Usage frequency decline
- Feature breadth narrowing
- Support ticket patterns
- Payment failures
- Competitor mentions

### Intervention Timing
- **Early signals** — Proactive outreach, feature education
- **At-risk** — Personalized offers, success calls
- **Churned** — Win-back campaigns, exit surveys

## Activation Connection

Retention problems often trace to activation failures:
- Users who don't reach aha moment churn faster
- First session depth predicts long-term retention
- Onboarding friction creates false churn signals


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "cgo",
  "displayName": "CGO / Chief Growth Officer",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771604762142,
    "commit": "https://github.com/openclaw/skills/commit/ced2f1c67360581b264399bf489ba0fa64e05e3d"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770993749702,
      "commit": "https://github.com/openclaw/skills/commit/d47a0928d3bc0ba2c5181a9d17dd6a10f92d3c78"
    }
  ]
}
```

