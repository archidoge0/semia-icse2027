---
name: B2C Strategy
slug: b2c
version: 1.0.0
description: Build consumer apps with validated demand, sustainable unit economics, and growth loops that compound.
metadata: {"clawdbot":{"emoji":"📱","requires":{"bins":[]},"os":["linux","darwin","win32"]}}
---

## Quick Reference

| Topic | File |
|-------|------|
| Monetization models & paywall design | `monetization.md` |
| Unit economics (CAC, LTV, payback) | `economics.md` |
| Growth loops & acquisition channels | `growth.md` |
| Retention benchmarks by category | `benchmarks.md` |

## Core Framework

### Stage-Aware Priorities
| Stage | Focus | Key Metric |
|-------|-------|------------|
| Pre-PMF | Activation + Retention | D7 retention > 20% |
| Post-PMF | Acquisition + Conversion | CAC payback < 6 months |
| Scaling | LTV optimization + Loops | LTV:CAC > 3:1 |

### The 30-Second Rule
Consumer products win or lose in the first 30 seconds:
1. Is there a hook? (emotional trigger, curiosity, benefit)
2. How many taps to value? (target: ≤3)
3. Is signup deferred until after value shown?

### Critical Metrics
- **Activation**: % reaching "aha moment" in first session
- **Retention**: D1/D7/D30 by acquisition cohort
- **Monetization**: Conversion rate, ARPU, payback period
- **Referral**: Viral coefficient (K-factor), organic vs paid ratio

## Anti-Patterns (Common B2C Mistakes)

1. **Building for power users** — The 80% casual users pay the bills
2. **Generous freemium** — If free tier solves the problem, why upgrade?
3. **Vanity metrics** — MAU without defining "active" hides churn
4. **B2B thinking** — Long onboarding, feature demos, rational appeals
5. **Ignoring emotions** — Status, FOMO, delight drive consumer behavior
6. **Late paywall** — Users habituate to free before seeing upgrade value

## Decision Support

For any B2C decision, apply this framework:
1. **Validate demand first** — Search Reddit/Twitter/forums for complaints about the problem
2. **Design monetization early** — Model matters more than price initially
3. **Define activation moment** — What must happen for user to "get it"?
4. **Plan growth loop** — Paid-only doesn't scale; what compounds?
5. **Set kill metrics** — Below what retention do you pivot?

## [Additional Markdown]

### benchmarks.md

# Retention Benchmarks by Category

## Mobile App Retention

### Day 1 (D1) — "Did they come back?"
| Category | Poor | Average | Good | Great |
|----------|------|---------|------|-------|
| Gaming (casual) | <30% | 30-40% | 40-50% | >50% |
| Gaming (mid-core) | <25% | 25-35% | 35-45% | >45% |
| Social | <35% | 35-45% | 45-55% | >55% |
| Productivity | <25% | 25-35% | 35-45% | >45% |
| Health/Fitness | <20% | 20-30% | 30-40% | >40% |
| Finance | <20% | 20-30% | 30-40% | >40% |
| E-commerce | <15% | 15-25% | 25-35% | >35% |

### Day 7 (D7) — "Did they form a habit?"
| Category | Poor | Average | Good | Great |
|----------|------|---------|------|-------|
| Gaming (casual) | <10% | 10-15% | 15-20% | >20% |
| Gaming (mid-core) | <8% | 8-12% | 12-18% | >18% |
| Social | <15% | 15-25% | 25-35% | >35% |
| Productivity | <10% | 10-18% | 18-25% | >25% |
| Health/Fitness | <8% | 8-15% | 15-22% | >22% |
| Finance | <12% | 12-20% | 20-28% | >28% |

### Day 30 (D30) — "Are they retained?"
| Category | Poor | Average | Good | Great |
|----------|------|---------|------|-------|
| Gaming (casual) | <3% | 3-7% | 7-12% | >12% |
| Social | <8% | 8-15% | 15-22% | >22% |
| Productivity | <5% | 5-10% | 10-15% | >15% |
| Health/Fitness | <4% | 4-8% | 8-14% | >14% |

## Conversion Benchmarks

### Free to Paid
| Model | Poor | Average | Good | Great |
|-------|------|---------|------|-------|
| Freemium | <1% | 1-2% | 2-4% | >4% |
| Free trial (7d) | <10% | 10-20% | 20-30% | >30% |
| Free trial (14d) | <8% | 8-15% | 15-25% | >25% |
| Reverse trial | <5% | 5-10% | 10-18% | >18% |

### Onboarding
| Metric | Poor | Average | Good |
|--------|------|---------|------|
| Signup completion | <40% | 40-60% | >60% |
| Activation rate | <20% | 20-40% | >40% |
| Time to value | >5 min | 2-5 min | <2 min |

## SaaS-Specific (B2C SaaS)

### Monthly Churn
| Price Point | Poor | Average | Good |
|-------------|------|---------|------|
| <$10/mo | >10% | 6-10% | <6% |
| $10-50/mo | >8% | 4-8% | <4% |
| >$50/mo | >5% | 3-5% | <3% |

### Net Revenue Retention (NRR)
| Rating | Range |
|--------|-------|
| Poor | <90% |
| Average | 90-100% |
| Good | 100-110% |
| Great | >110% |

### economics.md

# Unit Economics (CAC, LTV, Payback)

## Core Formulas

### Customer Acquisition Cost (CAC)
```
CAC = Total Marketing Spend / New Paying Customers
```
- Include ALL costs: ads, content, tools, salaries
- Segment by channel: CAC(organic), CAC(paid), CAC(referral)

### Lifetime Value (LTV)
```
LTV = ARPU × Average Lifetime (months)
LTV = ARPU / Monthly Churn Rate
```

### Payback Period
```
Payback = CAC / Monthly ARPU
```
- Target: < 6 months for venture-backed
- Target: < 3 months for bootstrapped

### LTV:CAC Ratio
| Ratio | Interpretation |
|-------|----------------|
| < 1:1 | Losing money, fix immediately |
| 1:1 - 2:1 | Unprofitable, optimize |
| 3:1 | Healthy target |
| > 5:1 | Under-investing in growth |

## By-Channel Analysis

### Calculation Template
| Channel | Spend | Customers | CAC | D30 Retention | Est. LTV | LTV:CAC |
|---------|-------|-----------|-----|---------------|----------|---------|
| Facebook | $X | Y | $Z | A% | $B | C:1 |
| Google | ... | ... | ... | ... | ... | ... |

### Warning Signs
- Paid CAC > 2x organic CAC → paid quality problem
- High variance in LTV by channel → segmentation needed
- Payback > 12 months → unsustainable without funding

## Churn Analysis

### Types of Churn
| Type | Formula | Insight |
|------|---------|---------|
| User churn | Lost users / Start users | Volume problem |
| Revenue churn | Lost MRR / Start MRR | Value problem |
| Net revenue churn | (Lost - Expansion) / Start | Growth health |

### Churn Benchmarks
| Category | Good D7 | Good D30 | Good M3 |
|----------|---------|----------|---------|
| Gaming | 30% | 10% | 5% |
| Productivity | 40% | 20% | 12% |
| Social | 50% | 25% | 15% |
| Fitness | 35% | 15% | 8% |

### growth.md

# Growth Loops & Acquisition Channels

## Growth Loop Types

### 1. Viral Loop
```
User → Invites friend → Friend converts → Repeat
```
- **K-factor** = Invites sent × Conversion rate
- K > 1 = exponential growth
- Best for: social products, multiplayer, collaboration

### 2. Content Loop
```
Product creates content → Content gets indexed/shared → Discovery → User
```
- Examples: Canva (designs), Notion (templates), TikTok (videos)
- Requires: shareable output, SEO value

### 3. Paid Loop
```
$ spent → Users acquired → Revenue → Reinvest $
```
- Sustainable when: LTV > CAC with margin for reinvestment
- Doesn't compound, but scales linearly

### 4. Data Loop
```
Users → Data → Better product → More users
```
- Examples: Waze (traffic), Spotify (recommendations)
- Defensible moat when it works

## Channel Selection

### Discovery Questions
1. Where does your audience already spend time?
2. What do they search for when they have the problem?
3. Who do they trust for recommendations?
4. Is the problem talked about publicly?

### Channel Matrix
| Channel | CAC Range | Volume | Time to Scale |
|---------|-----------|--------|---------------|
| Organic social | Low | Medium | 6-12 months |
| SEO | Low | High | 12-24 months |
| Paid social | Medium-High | High | 1-3 months |
| Influencers | Variable | Medium | 3-6 months |
| App Store | Medium | Medium | 6-12 months |
| Referral | Low | Low-Medium | 3-6 months |

## First 100 Users Tactics

1. **Launch where they are** — Post in relevant communities (Reddit, Discord, Slack)
2. **Solve one person's problem** — DM people complaining about the problem
3. **Build in public** — Share progress, get early believers
4. **Leverage your network** — Personal asks convert better than ads
5. **Create a waitlist** — Scarcity + anticipation

## Anti-Patterns

- **Premature paid ads** — Before knowing LTV, you'll burn money
- **Feature launches as growth** — Users don't care about features
- **Ignoring organic** — Paid-only doesn't compound
- **Copy competitor channels** — Their economics aren't yours

### monetization.md

# Monetization Models & Paywall Design

## Model Selection Matrix

| Model | Best When | Avoid When |
|-------|-----------|------------|
| **Freemium** | Product has natural limits (storage, features) | Core value is one action |
| **Free Trial** | Value compounds over time | Value is instant |
| **Subscription** | Ongoing value delivery | One-time purchase mindset |
| **One-Time** | Complete solution, no maintenance | Costs scale with usage |
| **Ads** | Massive scale, low willingness to pay | Premium positioning |
| **Hybrid** | Multiple user segments | Confusion kills conversion |

## Paywall Placement

### Hard vs Soft Paywall
| Type | Description | Use When |
|------|-------------|----------|
| **Hard** | Block after X uses/time | Strong activation, proven value |
| **Soft** | Limit features, not access | Building habit, viral potential |
| **Metered** | Pay per usage | Variable value per user |

### Placement Rules
1. **After aha moment** — User must feel value before seeing price
2. **At natural limit** — Storage full, exports needed, features unlocked
3. **Not during onboarding** — Never interrupt first session
4. **With clear upgrade path** — Show what they get, not what's blocked

## Pricing Psychology

### Anchoring
- Show annual price as monthly equivalent
- Display "most popular" on target tier
- Use crossed-out "original" prices sparingly

### Price Points
| Segment | Monthly Range | Annual Discount |
|---------|--------------|-----------------|
| Casual consumer | $2-5 | 15-20% |
| Power user | $8-15 | 25-35% |
| Prosumer | $20-50 | 40-50% |

### Red Flags
- Pricing below $5/mo often signals low LTV
- Heavy discounts attract churny users
- Free tier that solves the problem = no upgrades


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "b2c",
  "displayName": "B2C Strategy",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771287487927,
    "commit": "https://github.com/openclaw/skills/commit/cfd0bc6998771d5594dc35f7db099894b70111da"
  },
  "history": []
}
```

