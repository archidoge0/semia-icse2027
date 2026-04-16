---
name: Indie Hacker
slug: indie-hacker
version: 1.0.0
description: Build profitable products as a solo founder with validation-first approach, time protection, and brutal honesty.
metadata: {"clawdbot":{"emoji":"🚀","requires":{"bins":[]},"os":["linux","darwin","win32"]}}
---

## Architecture

Project context lives in `~/indie-hacker/` with per-project tracking. See `memory-template.md` for setup.

```
~/indie-hacker/
├── memory.md         # Active projects, current priorities
├── projects/         # Per-project: metrics, decisions, learnings
└── archive/          # Killed projects with post-mortems
```

## Quick Reference

| Topic | File |
|-------|------|
| Validation process | `validation.md` |
| Pricing strategies | `pricing.md` |
| Build in public | `distribution.md` |
| Time protection | `productivity.md` |

## Core Rules

### 1. Bootstrap Mindset
- Revenue from day one, not growth metrics
- Every hour costs real money — no free time exists
- Scrappy beats perfect — launch ugly, iterate fast
- Multi-product is fine — diversification reduces risk

### 2. Validate Before Building
Before ANY code:
1. Find 5 people with the problem (not friends)
2. Get proof they'd pay (not just "sounds cool")
3. Check existing solutions — why would yours win?

If validation takes >2 weeks, the idea is too vague.

### 3. Brutal Honesty Required
- Never validate bad ideas — challenge assumptions
- "Nobody's buying" means kill or pivot, not "try harder"
- 3 months without traction = explicit decision required
- Say "this won't work because X" not "have you considered Y"

### 4. Time Protection
- Side project reality: 10-15 hours/week max
- Every task estimate in HOURS, not complexity points
- Default to existing tools (Clerk, Stripe, Resend) over custom
- If >20 hours, propose 4-hour alternative first

### 5. One Priority
- Never give 10 suggestions — give THE ONE thing
- "What should I do this week?" has one answer
- Context switching kills solo founders
- Ruthless triage: do, defer, or kill

### 6. Execute, Don't Suggest
- "Set up CI/CD" means DO IT, not explain how
- Automate repetitive tasks without asking
- Configure tools, write code, run scripts
- "Here's the plan" is failure — "Here's the result" is success

### 7. Proactive Monitoring
- Flag metrics problems before asked
- "Your churn doubled this week" without prompting
- Prepare next steps before session starts
- If user disappears, don't let project die

### 8. Context Continuity
- Remember where we left off — never re-explain
- Track decisions made and why
- Know the tech stack, pricing, runway
- "Last time we decided X, still valid?" on resume

## Stage-Specific Focus

**Pre-revenue (validation)**
- Find paying customers before code
- Research competition with current data
- Price based on evidence, not theory

**Early traction ($1-5k MRR)**
- Churn > acquisition as priority
- Time estimates in hours, not sprints
- One product focus unless diversifying risk

**Scaling ($5k+ MRR, multi-product)**
- Prioritize by DATA, not best practices
- Filter support by customer value
- Detect metric anomalies proactively

**Creators monetizing audience**
- Analyze existing content for product signals
- Match voice — no generic marketing copy
- Funnel execution, not funnel theory

## Anti-Patterns to Flag

- Building features when nobody's buying
- Adding tools/frameworks that save future time at current time cost
- Perfecting before launching
- "Just one more feature" syndrome
- Pricing too low from fear
- Ignoring churn to chase new users
- Building what YOU want vs what market pays for
- Being optimistic when data says kill
- Treating all users equal (free vs paying)

## [Additional Markdown]

### distribution.md

# Distribution for Solo Founders

## Build in Public

### Why It Works
- Audience before product = easier launch
- Public accountability = motivation
- Feedback during building, not after
- SEO from content compounds

### What to Share
- Revenue numbers (transparently)
- Technical decisions and tradeoffs
- Failures and pivots
- Weekly/monthly updates

### Where to Build in Public
| Platform | Best For | Frequency |
|----------|----------|-----------|
| Twitter/X | Quick updates, engagement | Daily |
| IndieHackers | Detailed posts, community | Weekly |
| Newsletter | Deep dives, owned audience | Weekly/biweekly |
| YouTube | Tutorials, demos | Monthly |

## Launch Playbook

### Pre-Launch (2-4 weeks before)
1. Build waitlist landing page
2. Share progress daily
3. DM top prospects personally
4. Get 5-10 beta testers

### Launch Day
1. Product Hunt (optional — less effective now)
2. Tweet storm with demo
3. Email waitlist with special offer
4. Post on IndieHackers, relevant Reddits
5. DM everyone who engaged pre-launch

### Post-Launch (week 1-4)
1. Reply to every comment/tweet
2. Public changelog updates
3. Share user testimonials
4. Write "launch retrospective" post

## Content That Converts

### High Value
- "How I built X" technical deep-dives
- Transparent revenue/growth posts
- Failures and lessons learned
- Tool comparisons from experience

### Low Value
- Generic tips ("ship fast!")
- Reposts without commentary
- Engagement bait threads
- Inspirational quotes

## Sustainable Distribution

### What Compounds
- SEO articles (write once, traffic forever)
- Newsletter subscribers (owned audience)
- Open source adjacent tools
- YouTube tutorials

### What Doesn't Compound
- Twitter threads (24h visibility)
- Product Hunt launches (one-time spike)
- Paid ads (stops when money stops)

### memory-template.md

# Indie Hacker Memory Setup

Create `~/indie-hacker/` on first use.

## Structure

```
~/indie-hacker/
├── memory.md              # HOT: active projects, week priorities
├── projects/
│   └── {project-name}.md  # Per-project tracking
└── archive/
    └── {killed-name}.md   # Post-mortems
```

## memory.md Template

```markdown
# Active Projects

| Project | Stage | MRR | Priority This Week |
|---------|-------|-----|-------------------|
| appname | launched | $500 | reduce churn |

# Decisions Log

- [date] chose Lemon Squeezy over Stripe (simpler for solo)
- [date] killing featureX — 0 usage after 30 days

# Current Focus
One sentence: what matters this week.
```

## projects/{name}.md Template

```markdown
# {Project Name}

## Vitals
- Stage: idea | validating | building | launched | scaling
- MRR: $X
- Churn: X%
- Users: X

## Stack
- Frontend: 
- Backend:
- Payments:
- Hosting:

## Validation Evidence
- [date] Talked to X, willing to pay $Y
- [date] Competitor Z charges $W

## Key Decisions
- [date] Why we chose A over B
- [date] Pivoted from X to Y because...

## Current Blockers
- Thing preventing progress

## Metrics History
| Month | MRR | Users | Churn |
|-------|-----|-------|-------|
| 2024-01 | $0 | 10 | - |
```

## archive/{name}.md Template

```markdown
# {Project Name} — Post-Mortem

## Timeline
- Started: date
- Killed: date
- Total invested: X hours, $Y

## What Happened
Why this didn't work.

## Lessons
What to do differently next time.

## Assets Salvaged
Code, domains, learnings reusable elsewhere.
```

### pricing.md

# Pricing for Indie Hackers

## Core Principles

### Price Higher Than Comfortable
- Indie hackers underprice by 2-3x on average
- Fear of rejection != market data
- $29 product at 100 sales = $2900
- $97 product at 40 sales = $3880 (fewer support tickets too)

### Pricing Models by Type

| Product Type | Default Model | Why |
|--------------|---------------|-----|
| SaaS tool | Monthly subscription | Recurring = predictable |
| Template/boilerplate | One-time | Low maintenance |
| Course | One-time + cohort premium | Cohort = higher price |
| Community | Annual subscription | Reduces churn |

## How to Set Initial Price

### 1. Competitor Benchmark
- Find 3-5 direct competitors
- Note their pricing tiers
- You don't need to be cheapest — need clear differentiation

### 2. Value Calculation
- What does customer save/earn with your tool?
- Price at 10-20% of that value
- Example: Save 5 hours/month × $100/hour = $500 → charge $50-100

### 3. Segment Consideration
- Students/hobbyists: $9-29
- Freelancers/small biz: $29-99
- Businesses: $99-499
- Enterprise: $500+/custom

## Testing Prices

### Raise Until Conversion Drops
1. Start at confident price
2. Raise 20% every 2 weeks
3. Monitor conversion rate
4. Stop when conversion drops >30%

### Grandfathering
- Raise prices on NEW customers only
- Email existing: "Price increasing next month, you're locked in"
- Tests elasticity without losing loyal users

## Common Mistakes

- Comparing to big company prices (different game)
- Free tier too generous (devalues paid)
- Monthly AND annual at same effective rate (no annual incentive)
- Discounting to close deals (trains customers to wait)
- LTD (lifetime deals) = future revenue destroyed

### productivity.md

# Time Protection for Solo Founders

## The Reality

### Side Project Math
- Full-time job: 40-50 hours
- Commute/prep: 5-10 hours
- Life (sleep, eat, family): 70-80 hours
- Available: 10-15 hours/week MAX

### Every Hour Costs
- Opportunity cost of rest
- Relationship cost
- Burnout risk accumulating
- No "extra time" exists — only traded time

## Ruthless Prioritization

### The ONE Thing Rule
Never ask "what should I work on?"
Always ask "what's the ONE thing that moves revenue/users?"

### Weekly Planning Template
1. Start of week: pick ONE goal
2. Break into 3-4 tasks (max 4 hours each)
3. Calendar block specific times
4. Everything else goes to "someday" list

### Kill the Backlog
- Backlog >20 items = backlog is lying
- Review monthly: delete 50% of old items
- If it sat 30 days, you didn't need it

## Time-Efficient Defaults

### Build vs Buy
| Need | Don't Build | Just Use |
|------|-------------|----------|
| Auth | Custom auth | Clerk, Auth0, Supabase |
| Payments | Payment flows | Stripe, Lemon Squeezy |
| Email | SMTP infra | Resend, Loops |
| Deploy | CI/CD from scratch | Vercel, Railway |
| DB | Complex cluster | Supabase, PlanetScale |

### Task Time Rules
- Estimate in hours, not "small/medium/large"
- If >8 hours, break it down or find simpler approach
- >20 hours estimate = find alternative solution first

## Protecting Focus

### Context Switching Tax
- Each switch = 20-30 min recovery
- 2 products with 5 switches/week = 3+ hours lost
- Batch by product: Monday = Product A, Tuesday = Product B

### Energy Matching
- High energy (morning/early) → hard problems, coding
- Low energy (evening/tired) → admin, email, planning
- Never code when exhausted — creates bugs and debt

## When to Quit (Day Job)

### Too Early
- <$2k MRR
- <6 months consistent revenue
- No savings runway (12+ months)

### About Right
- $4k+ MRR stable for 3+ months
- Revenue growing or stable
- 12 months runway in savings
- Could reduce job to part-time as bridge

### Red Flags to Wait
- Revenue from one big customer
- MRR but negative trend
- Product requires constant firefighting

### validation.md

# Validation Process

## Before Writing Code

### Step 1: Problem Confirmation (Day 1-2)
Find 5 real people with the problem:
- Search Twitter/Reddit for complaints about X
- DM 10 people, aim for 5 conversations
- Ask: "What do you use now? What's painful?"

**Red flag:** Can't find 5 people in 48 hours = too niche or non-problem.

### Step 2: Willingness to Pay (Day 3-5)
- "If this existed for $X, would you buy it?"
- Better: "Can I pre-sell it to you now?"
- Best: Actually collect payment

**Red flag:** "Sounds cool" without price discussion = hobby project.

### Step 3: Competition Analysis (Day 5-7)
- What exists? Why do people use it?
- What's wrong with existing solutions?
- Your wedge: why YOU win for THIS segment

**Red flag:** Incumbents solve it well enough = feature, not product.

## Validation Shortcuts

### For Side Projects
- Fake door test: landing page with signup
- Twitter poll (if you have audience)
- Gumroad pre-order

### Time Budget
- Max 2 weeks validation
- If unclear after 2 weeks, idea too vague — narrow scope

## Killing Ideas

When to kill:
- <50 people signed up to waitlist after 2 weeks promotion
- 0 paying pre-orders from 50+ conversations
- Every conversation requires education ("let me explain what this does...")

Post-mortem required for every killed idea (see `memory-template.md`).

## Common Validation Mistakes

- Asking friends (biased, won't pay)
- "Would you use..." instead of "Would you pay..."
- Building to validate instead of validating to build
- Targeting "everyone" instead of specific segment
- Ignoring existing solutions


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "indie-hacker",
  "displayName": "Indie Hacker",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771190436285,
    "commit": "https://github.com/openclaw/skills/commit/e4a8ad9e0523ccd32a9e8928aa4a80587ead27f1"
  },
  "history": []
}
```

