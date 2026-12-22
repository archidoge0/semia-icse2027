---
name: Business Ideas
slug: business-ideas
version: 1.0.0
homepage: https://clawic.com/skills/business-ideas
description: Generate unlimited business ideas with validation frameworks, market filters, and viability scoring.
metadata: {"clawdbot":{"emoji":"💡","requires":{"bins":[]},"os":["linux","darwin","win32"]}}
---

## When to Use

User wants new business ideas, startup concepts, or side project inspiration. Agent generates ideas using proven frameworks, filters by constraints, and validates viability.

## Architecture

Memory lives in `~/business-ideas/`. See `memory-template.md` for setup.

```
~/business-ideas/
├── ideas.md           # HOT: generated ideas with scores
├── favorites.md       # WARM: ideas user marked for exploration
├── filters.md         # User's default filters and preferences
└── archive/           # COLD: rejected or explored ideas
```

## Quick Reference

| Topic | File |
|-------|------|
| Memory setup | `memory-template.md` |
| Generation frameworks | `frameworks.md` |
| Validation methods | `validation.md` |

## Core Rules

### 1. Never Repeat Ideas
Before generating, scan `~/business-ideas/ideas.md` for similar concepts. Each idea must be meaningfully different from previous generations.

### 2. Always Apply Filters
Ask for or use stored filters before generating:

| Filter | Options |
|--------|---------|
| Industry | Tech, Health, Finance, Education, Consumer, B2B, Creator |
| Model | SaaS, Marketplace, Agency, Product, Content, Service |
| Investment | Bootstrap ($0-1K), Seed ($1K-50K), Funded ($50K+) |
| Time | Side project (5h/week), Part-time, Full-time |
| Skills | Technical, Non-technical, Hybrid |

### 3. Score Every Idea
Rate each idea on 5 dimensions (1-10):

| Dimension | Question |
|-----------|----------|
| Market | Is there proven demand? |
| Timing | Why now? What changed? |
| Moat | Can this be defended? |
| Founder-fit | Does user have unfair advantage? |
| Simplicity | Can MVP ship in 30 days? |

**Viability = average score.** Flag ideas scoring 7+ as high-potential.

### 4. Use Frameworks Systematically
Rotate through frameworks to ensure variety. See `frameworks.md` for complete list:
- Pain Point Mining
- Trend Riding  
- Existing Business Remix
- Audience First
- Technology Arbitrage

### 5. Batch Generation Mode
When user asks for "ideas" (plural) or "brainstorm":
- Generate 5-10 ideas minimum
- Use multiple frameworks
- Include mix of safe bets and moonshots
- Present as ranked table

### 6. Deep Dive on Request
When user picks an idea to explore:
1. Expand business model canvas
2. Identify 3 biggest risks
3. Suggest validation experiments
4. Estimate time-to-revenue
5. Save to favorites

### 7. Update Memory Proactively

| Event | Action |
|-------|--------|
| Ideas generated | Append to ideas.md with date |
| User likes idea | Move to favorites |
| User rejects idea | Note rejection reason |
| User sets preference | Update filters.md |

## Idea Generation Traps

- Generic ideas without specificity → Always include target customer and unique angle
- Ideas requiring massive scale → Include bootstrappable alternatives
- Pure tech plays without business model → Define revenue from day one
- Copying without differentiation → Require "10x better" or "10x cheaper" angle
- Ignoring user constraints → Always check filters first

## Related Skills
Install with `clawhub install <slug>` if user confirms:
- `business` — Strategy and planning
- `startup` — Launch and scale
- `indie-hacker` — Bootstrap and grow solo

## Feedback

- If useful: `clawhub star business-ideas`
- Stay updated: `clawhub sync`

## [Additional Markdown]

### frameworks.md

# Idea Generation Frameworks

Use these systematically. Rotate to ensure variety.

## 1. Pain Point Mining

Find frustrations in daily life or work.

**Process:**
1. Pick a domain (work, health, finance, relationships)
2. List 10 frustrations people complain about
3. Rank by frequency and intensity
4. Design solution for top 3

**Trigger questions:**
- What do people complain about repeatedly?
- What takes too long or costs too much?
- What do people avoid because it's painful?

## 2. Trend Riding

Surf emerging waves before they peak.

**Process:**
1. Identify rising trend (AI, remote work, creator economy, etc.)
2. Find underserved niche within trend
3. Build picks-and-shovels or direct solution

**Trigger questions:**
- What's growing 50%+ year over year?
- What do early adopters use that mainstream will want?
- What infrastructure is missing for this trend?

## 3. Existing Business Remix

Take proven model, apply to new market.

**Process:**
1. Find successful business in market A
2. Identify market B without equivalent
3. Adapt model for market B specifics

**Examples:**
- Uber for X (logistics, services, professionals)
- Shopify for Y (specific verticals)
- Notion for Z (specific workflows)

## 4. Audience First

Start with people, find their needs.

**Process:**
1. Pick specific audience you understand
2. Map their journey and spending
3. Find gaps in current solutions
4. Build for that gap

**Best audiences:**
- Your past self (2-5 years ago)
- Your current profession
- Communities you belong to

## 5. Technology Arbitrage

Apply new tech to old problems.

**Process:**
1. Identify new capability (AI, blockchain, AR, etc.)
2. Find industry still doing things old way
3. Apply new tech to reduce cost/time 10x

**Current opportunities:**
- AI for manual processes
- Automation for repetitive work
- Mobile-first for desktop-only tools

## 6. Unbundling

Break apart aggregators into focused tools.

**Process:**
1. Find large platform serving many needs
2. Identify one need served poorly
3. Build focused solution for that need

**Examples:**
- Craigslist unbundled into 50+ startups
- Excel unbundled into specialized tools
- Social media unbundling by interest

## 7. Productized Service

Turn service into scalable product.

**Process:**
1. Find service businesses with high margins
2. Identify repeatable parts of delivery
3. Automate or templatize those parts
4. Sell at lower price, higher volume

**Good candidates:**
- Consulting with standard deliverables
- Agencies with repeating workflows
- Professional services with templates

## 8. Reverse Engineering

Work backwards from successful exits.

**Process:**
1. Study recent acquisitions in target space
2. Identify what made them valuable
3. Build similar value in adjacent space
4. Position for same acquirers

## 9. API as Business

Build infrastructure others need.

**Process:**
1. Find common technical problem across companies
2. Build API that solves it once
3. Charge per use or subscription

**Signals of opportunity:**
- Engineers building same thing repeatedly
- Open source projects with no hosted version
- Complex integrations everyone needs

## 10. Community to Commerce

Monetize existing communities.

**Process:**
1. Find engaged community (online or offline)
2. Identify shared needs or desires
3. Build product or service for that need
4. Leverage community for distribution

---

## Framework Selection Guide

| Situation | Best Frameworks |
|-----------|-----------------|
| Technical founder | Technology Arbitrage, API as Business |
| Domain expert | Audience First, Pain Point Mining |
| Following trends | Trend Riding, Unbundling |
| Low risk tolerance | Existing Business Remix, Productized Service |
| Fast validation needed | Pain Point Mining, Community to Commerce |

### memory-template.md

# Memory Setup — Business Idea Generator

## Initial Setup

Create directory on first use:
```bash
mkdir -p ~/business-ideas/archive
touch ~/business-ideas/ideas.md
touch ~/business-ideas/favorites.md
touch ~/business-ideas/filters.md
```

## ideas.md Template

Copy to `~/business-ideas/ideas.md`:

```markdown
# Generated Ideas

## 2024-XX-XX

### [Idea Name]
- **Category:** [Industry] / [Model]
- **One-liner:** [Single sentence pitch]
- **Target:** [Specific customer]
- **Scores:** Market: X | Timing: X | Moat: X | Fit: X | Simple: X | **Avg: X.X**
- **Status:** New | Exploring | Rejected | Archived

---
```

## favorites.md Template

Copy to `~/business-ideas/favorites.md`:

```markdown
# Favorite Ideas

Ideas marked for deeper exploration.

## [Idea Name]
- **Added:** YYYY-MM-DD
- **Why:** [What excited user about this]
- **Next step:** [Validation experiment or research]
- **Notes:**

---
```

## filters.md Template

Copy to `~/business-ideas/filters.md`:

```markdown
# My Filters

## Default Constraints
- **Industries:** [Tech, Health, etc.]
- **Models:** [SaaS, Marketplace, etc.]
- **Investment:** [Bootstrap, Seed, Funded]
- **Time:** [Side project, Part-time, Full-time]
- **Skills:** [Technical, Non-technical, Hybrid]

## Preferences
- **Risk tolerance:** [Conservative, Moderate, Aggressive]
- **Focus:** [B2B, B2C, Both]
- **Geography:** [Local, National, Global]

## Avoid
- [Industries or models to skip]

---
*Last updated: YYYY-MM-DD*
```

### validation.md

# Idea Validation Methods

Validate before building. Most ideas fail validation, which is the point.

## Quick Validation (1-2 hours)

### Google Trends Check
- Search the problem/solution keywords
- Look for upward trend or stable demand
- Compare against alternatives

### Competition Scan
- Search "best [solution] for [audience]"
- Count competitors and analyze quality
- No competitors = no market OR opportunity

### Reddit/Forum Search
- Search problem keywords in relevant subreddits
- Count posts and engagement
- Read comments for pain intensity

### Willingness to Pay Signal
- Search "[solution] pricing" or "[competitor] alternatives"
- Check if people discuss paying for solutions
- Look for "I'd pay for X" comments

## Medium Validation (1-2 days)

### Landing Page Test
1. Create simple landing page explaining value
2. Add email signup for "early access"
3. Drive 100-500 visitors via ads ($50-200)
4. Measure signup rate (>10% = promising)

### Pre-sale Attempt
1. Describe product/service in detail
2. Offer early-bird pricing
3. Ask for payment or commitment
4. Zero sales = pivot or kill

### Expert Interviews
1. Find 5-10 potential customers
2. Ask about current solutions and frustrations
3. Describe your idea (don't pitch, describe)
4. Ask what they'd pay and why

## Deep Validation (1-2 weeks)

### Concierge MVP
1. Deliver service manually to 3-5 customers
2. Charge real money (even if discounted)
3. Measure time to deliver and satisfaction
4. Calculate if automating makes sense

### Fake Door Test
1. Build feature/product button in existing product
2. Track clicks (interest signal)
3. Show "coming soon" message
4. High interest = build it

### Letter of Intent
1. Approach potential B2B customers
2. Describe solution and pricing
3. Ask for signed letter of intent
4. Multiple LOIs = strong signal

## Validation Scorecard

After validation, score each dimension:

| Signal | Score 1-10 |
|--------|-----------|
| People searching for solution | |
| People paying for alternatives | |
| Clear target customer identified | |
| Unique angle vs competition | |
| Willingness to pay confirmed | |
| **Total (out of 50)** | |

**Interpretation:**
- 40+ → Strong proceed
- 30-39 → Proceed with caution
- 20-29 → Major pivot needed
- <20 → Kill and move on

## Red Flags (Stop Signals)

- "Interesting idea" without payment signal
- Only friends/family show interest
- Target customer hard to reach
- Competition with infinite funding
- Requires behavior change + new category

## Green Flags (Proceed Signals)

- Strangers pay for early access
- Target customers easy to find and reach
- Existing budget for this problem
- Competition exists but is beatable
- Clear path to first 10 customers

---

## Validation Budget Guide

| Stage | Budget | Time | Goal |
|-------|--------|------|------|
| Quick | $0-50 | 2h | Kill obviously bad ideas |
| Medium | $50-500 | 2d | Confirm demand exists |
| Deep | $500-2000 | 2w | Confirm people will pay |

**Rule:** Don't build until you've spent at least $200 on validation.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "business-ideas",
  "displayName": "Business Ideas",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771587112443,
    "commit": "https://github.com/openclaw/skills/commit/9e90d167e5ecd568be89865e02aeff7c67480c84"
  },
  "history": []
}
```

