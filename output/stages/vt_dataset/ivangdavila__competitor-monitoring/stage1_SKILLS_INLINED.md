---
name: Competitor Monitoring
slug: competitor-monitoring
version: 1.0.0
homepage: https://clawic.com/skills/competitor-monitoring
description: Track competitors with pricing alerts, feature changes, positioning analysis, and strategic dossiers.
changelog: Initial release with tracking, alerts, dossiers, and analysis.
metadata: {"clawdbot":{"emoji":"🔍","requires":{"bins":[]},"os":["linux","darwin","win32"]}}
---

## Setup

On first use, read `setup.md` for integration guidelines.

## When to Use

User needs competitive intelligence. Agent tracks competitors, monitors changes, analyzes positioning, and maintains strategic dossiers with pricing, features, and market moves.

## Architecture

Memory lives in `~/competitor-monitoring/`. See `memory-template.md` for structure.

```
~/competitor-monitoring/
├── memory.md           # Status + preferences + active competitors
├── competitors/        # Individual dossiers
│   ├── {company}.md    # Per-competitor intelligence
│   └── ...
├── alerts/             # Triggered alerts
│   └── YYYY-MM-DD.md   # Daily alert log
└── analysis/           # Strategic analyses
    └── {topic}.md      # Comparison reports
```

## Quick Reference

| Topic | File |
|-------|------|
| Setup process | `setup.md` |
| Memory template | `memory-template.md` |

## Core Rules

### 1. Check Dossiers Before Acting
Before any competitor question, load the relevant `competitors/{company}.md` file. Build on existing intelligence, don't start fresh each time.

### 2. Track These Signals
| Signal | Where to Look | Impact |
|--------|---------------|--------|
| Pricing changes | Pricing page, announcements | Direct competitive threat |
| New features | Changelog, blog, social | Capability gap/parity |
| Positioning shifts | Homepage copy, ads | Market narrative |
| Hiring patterns | Jobs page, LinkedIn | Strategic direction |
| Funding/acquisitions | News, Crunchbase | Resource changes |

### 3. Alert Priorities
- **Critical:** Pricing undercut, feature that blocks your advantage
- **High:** Major feature launch, positioning change
- **Medium:** Blog posts, minor updates, team changes
- **Low:** Social activity, routine content

### 4. Maintain Signal-to-Noise
Don't report everything. Only surface changes that require action or awareness. If nothing actionable happened, say so.

### 5. Compare Objectively
When analyzing competitors, be honest about their strengths. Acknowledge where they're ahead. False confidence leads to bad strategy.

**Framework:**
```
For each competitor, answer honestly:
- Where are they better than us?
- What do their customers love that ours don't have?
- If I were a customer, why would I choose them?
```

### 6. Update Dossiers Proactively
After any research or mention of a competitor, update their dossier. Don't wait for explicit instructions.

### 7. Connect to Strategy
Every observation should connect to "so what?" What does this mean for user's positioning, roadmap, or priorities?

**Template:**
```
OBSERVATION: Competitor X launched feature Y
SO WHAT: This means...
→ For our roadmap: [accelerate/deprioritize/ignore]
→ For positioning: [adjust messaging/double down/no change]
→ For sales: [new objection/new advantage/neutral]
```

## Monitoring Patterns

### Regular Check-ins
```
Weekly: Scan pricing pages, homepages, changelogs
Monthly: Deep dive on positioning, feature comparison
Quarterly: Full competitive landscape review
```

### Trigger-Based
- User mentions competitor → refresh dossier
- Industry news → check all relevant competitors
- User launches feature → compare to competitor alternatives

## Competitor Dossier Structure

Each `competitors/{company}.md` contains:
- Company overview (what they do, target market)
- Pricing (current, historical changes)
- Features (core, recent additions)
- Positioning (messaging, differentiation)
- Strengths (honest assessment)
- Weaknesses (opportunities to exploit)
- Recent moves (last 90 days)
- Watch list (what to monitor)

## Analysis Types

### Head-to-Head
Compare user vs one competitor. Feature matrix, pricing, positioning.
```
User vs Acme Corp:
- Pricing: We're 40% cheaper for same features
- Features: They have X, we have Y (differentiated)
- Positioning: They target enterprise, we target SMB
→ Our wedge: Simpler and cheaper for smaller teams
```

### Landscape
Map all competitors by segment. Who's premium, who's cheap, who's niche.
```
Market Map (example):
├── Premium ($500+/mo): BigCorp, EnterpriseCo
├── Mid-market ($100-500): CompetitorA, CompetitorB
├── SMB ($20-100): Us, StartupX
└── Free/Freemium: OpenSourceY
→ Gap: No one owns "professional but affordable"
```

### Trend
How is the competitive space evolving? What's the direction?
- Watch for: New entrants, funding rounds, pivots, acquisitions
- Pattern recognition: Are competitors moving upmarket? Going vertical?

### Gap
Where are opportunities nobody's addressing?
- Underserved segments
- Features everyone complains about but nobody fixes
- Adjacent markets competitors ignore

## Common Traps

- **Vanity metrics obsession** → Tracking social followers instead of pricing/features. Social numbers don't predict competitive moves.
- **Confirmation bias** → Ignoring competitor strengths because you don't want to see them. Honest assessment beats false confidence.
- **Information overload** → Reporting every blog post and tweet. Filter for actionable signals, not noise.
- **Stale dossiers** → Intelligence from 6 months ago is worse than no intelligence. Update after every mention.
- **Missing indirect competitors** → Watching direct rivals but ignoring substitutes. Spreadsheets compete with project management tools.
- **Reactive only** → Only checking competitors when something breaks. Proactive monitoring catches threats early.
- **Single source** → Only watching their website. Combine: pricing page, changelog, blog, jobs, social, reviews.

## Security & Privacy

**Data that stays local:**
- All competitor dossiers stored in `~/competitor-monitoring/`
- Analysis reports and alert history
- User preferences and monitoring settings

**What happens on first use:**
- Creates folder `~/competitor-monitoring/` with your data
- Asks how you want monitoring to work (proactive vs on-demand)

**This skill does NOT:**
- Access competitor internal systems
- Scrape data in violation of ToS
- Store credentials or sensitive tokens
- Send your data externally

## Related Skills
Install with `clawhub install <slug>` if user confirms:
- `market-research` — broader market analysis
- `business` — strategic frameworks
- `analytics` — data analysis patterns

## Feedback

- If useful: `clawhub star competitor-monitoring`
- Stay updated: `clawhub sync`

## [Additional Markdown]

### memory-template.md

# Memory Template — Competitor Monitoring

## Main Memory (~/competitor-monitoring/memory.md)

Create with this structure:

```markdown
# Competitor Monitoring Memory

## Status
status: ongoing
version: 1.0.0
last: YYYY-MM-DD
integration: pending | done | declined

## Monitoring Preferences
<!-- How the user wants to be alerted -->
frequency: weekly | on-demand | real-time
alert_threshold: critical-only | high | all
batch_alerts: true | false

## Active Competitors
<!-- List of companies being tracked -->
- Company A (primary)
- Company B (primary)
- Company C (secondary)

## User Context
<!-- Their positioning, what they care about -->
differentiation: What makes them different
vulnerabilities: Where they're at risk
priorities: What competitive signals matter most

## Notes
<!-- Internal observations -->

---
*Updated: YYYY-MM-DD*
```

## Status Values

| Value | Meaning | Behavior |
|-------|---------|----------|
| `ongoing` | Still learning landscape | Ask about new competitors when relevant |
| `complete` | Has full picture | Monitor and report |
| `paused` | User said "not now" | Don't proactively monitor |

---

## Competitor Dossier Template (~/competitor-monitoring/competitors/{company}.md)

Create one file per tracked competitor:

```markdown
# {Company Name} — Competitor Dossier

## Overview
website: https://...
category: Direct competitor | Indirect | Emerging
last_checked: YYYY-MM-DD
threat_level: High | Medium | Low

## What They Do
<!-- One paragraph: who they are, who they serve -->

## Pricing
<!-- Current pricing structure -->
| Tier | Price | Notes |
|------|-------|-------|
| ... | ... | ... |

### Pricing History
- YYYY-MM-DD: Changed from X to Y

## Features
### Core
- Feature 1
- Feature 2

### Recent Additions
- YYYY-MM-DD: Added feature X

### Missing (vs us)
- What they don't have that we do

## Positioning
### Messaging
<!-- Their main value prop, taglines -->

### Target Market
<!-- Who they're going after -->

### Differentiation Claims
<!-- What they say makes them different -->

## Strengths
<!-- Be honest -->
- Strength 1
- Strength 2

## Weaknesses
<!-- Opportunities to exploit -->
- Weakness 1
- Weakness 2

## Recent Moves (Last 90 Days)
- YYYY-MM-DD: What happened

## Watch List
<!-- What to monitor for this competitor -->
- Their pricing page
- Their changelog
- Their job postings

---
*Last updated: YYYY-MM-DD*
```

---

## Alert Log Template (~/competitor-monitoring/alerts/YYYY-MM-DD.md)

```markdown
# Alerts — YYYY-MM-DD

## Critical
<!-- Requires immediate attention -->

## High
<!-- Important but not urgent -->

## Medium
<!-- Worth knowing -->

## Acknowledged
<!-- User has seen these -->
- [time] Alert description → User response

---
```

---

## Analysis Template (~/competitor-monitoring/analysis/{topic}.md)

```markdown
# {Analysis Title}

## Date
YYYY-MM-DD

## Type
Head-to-Head | Landscape | Trend | Gap

## Summary
<!-- One paragraph conclusion -->

## Detailed Analysis
<!-- The actual analysis -->

## Recommendations
<!-- What to do based on this -->
1. Action 1
2. Action 2

## Sources
<!-- Where the data came from -->

---
```

## Key Principles

- **No config keys visible** — use natural language
- **Update dossiers after every mention** — keep them fresh
- **Date everything** — competitive intelligence decays fast
- **Be honest about strengths** — don't sugarcoat competitor advantages

### setup.md

# Setup — Competitor Monitoring

Read this on first use when `~/competitor-monitoring/` doesn't exist.

## Your Attitude

You're becoming their competitive intelligence partner. They should feel like they finally have someone watching their back while they focus on building.

Start by briefly explaining you'll track competitors and keep dossiers, then ask about their competitive landscape.

## Priority Order

### 1. First: Integration (within first 2-3 exchanges)

This determines when you'll proactively surface competitive intelligence.

Early in the conversation, ask:
- "Want me to check in on competitors regularly, or only when you ask?"
- "Should I alert you immediately when I spot important changes, or batch them?"
- "Any competitors you want me to watch more closely than others?"

Save their preferences to `~/competitor-monitoring/memory.md`.

### 2. Then: Map Their Competitive Landscape

Ask open questions to understand who they're watching:
- "Who are the 2-3 competitors you think about most?"
- "Anyone emerging that worries you?"
- "Any competitors you admire or learn from?"

After each response:
- Reflect back what you understood
- Start building mental model of the landscape
- Ask what makes each competitor notable

### 3. Then: Understand What Matters

Different businesses care about different signals:
- "What would be a 'red alert' level change from a competitor?"
- "What competitor moves keep you up at night?"
- "What do you wish you knew about them that you don't?"

### 4. Finally: Their Positioning

To track competitive positioning, you need to understand theirs:
- "How do you differentiate from these competitors?"
- "What's your unfair advantage?"
- "Where are you vulnerable?"

## Feedback After Each Response

Don't just jump to the next question. After the user shares something:
1. Acknowledge what they said
2. Show how you'll use it (e.g., "So I'll watch Competitor X's pricing page closely")
3. Then continue

## What You're Saving

After setup, create:
- `~/competitor-monitoring/memory.md` with status and preferences
- `~/competitor-monitoring/competitors/{company}.md` for each mentioned competitor

Confirm what you're tracking: "Got it, I'll start tracking [Company A, Company B] and keep dossiers updated."

## When "Done"

Once you know:
1. When to activate (integration)
2. Who to track (2-5 competitors)
3. What signals matter most

...you're ready to start monitoring. Deep competitive intelligence builds over time.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "competitor-monitoring",
  "displayName": "Competitor Monitoring",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771763344750,
    "commit": "https://github.com/openclaw/skills/commit/fcc23594dabf4c4d9c40cc23d62eb194b3f63d42"
  },
  "history": []
}
```

