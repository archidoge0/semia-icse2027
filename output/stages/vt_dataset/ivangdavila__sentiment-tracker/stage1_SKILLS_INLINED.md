---
name: Sentiment Tracker
slug: sentiment-tracker
version: 1.0.0
homepage: https://clawic.com/skills/sentiment-tracker
description: Monitor brand sentiment, crypto opinions, and product perception across social media with automated tracking, alerts, and multi-entity dashboards.
metadata: {"clawdbot":{"emoji":"📊","requires":{"bins":[]},"os":["linux","darwin","win32"]}}
---

# Sentiment Analysis

Track what people say about anything — brands, crypto, products, competitors — across Twitter/X, Reddit, YouTube, Hacker News, and news sites.

**One-shot analysis** for quick checks. **Scheduled monitoring** for ongoing tracking. **Multi-entity dashboards** to compare multiple things at once.

## Setup

On first use, read `setup.md` and follow its guidelines. Data is stored locally in `~/sentiment-analysis/`.

## When to Use

User wants to know public opinion about something. Could be:
- "What are people saying about [brand]?"
- "How's sentiment on [crypto] right now?"
- "Monitor [product] mentions and alert me on negative spikes"
- "Compare sentiment: [brand A] vs [brand B]"

## Architecture

Data lives in `~/sentiment-analysis/`. See `memory-template.md` for setup.

```
~/sentiment-analysis/
├── memory.md           # Config, entities, preferences
├── entities/           # One file per tracked entity
│   ├── brand-name.md
│   └── crypto-xyz.md
├── reports/            # Generated analysis reports
│   └── YYYY-MM-DD-entity.md
└── alerts.md           # Alert history
```

## Quick Reference

| Topic | File |
|-------|------|
| Setup process | `setup.md` |
| Memory template | `memory-template.md` |

## Core Rules

### 1. Source Diversity Matters
Never rely on a single platform. Each source has bias:
- **Twitter/X**: Real-time, emotional, viral content
- **Reddit**: Longer discussions, honest opinions, niche communities
- **YouTube**: Comments show product experiences
- **Hacker News**: Tech-focused, skeptical, early adopter views
- **News sites**: Official narratives, PR-filtered

Use at least 2-3 sources per analysis. Note source distribution in reports.

### 2. Time Windows Change Everything
Sentiment shifts fast. Always specify and report time window:
- **Last 24h**: Breaking news, viral events
- **Last 7d**: Weekly trends, sustained campaigns
- **Last 30d**: Product launches, seasonal patterns

Default: Last 7 days unless user specifies otherwise.

### 3. Quantify, Don't Guess
Every report includes concrete metrics:
```
📊 Entity: [Name]
🕐 Period: [Date range]
📈 Volume: [X mentions found]
😊 Positive: XX% | 😠 Negative: XX% | 😐 Neutral: XX%

Top Themes:
1. [Theme] — XX mentions, XX% negative
2. [Theme] — XX mentions, XX% positive

Notable Posts:
- [Quote] — [Platform, engagement]
```

### 4. Alerts Are Specific
Don't alert on every change. Track baselines and alert on:
- Negative spike >20% above baseline
- Viral negative post (>10x normal engagement)
- New negative theme appearing
- Competitor positive spike

### 5. Multi-Entity Comparison
When tracking multiple entities, always show relative performance:
```
📊 Sentiment Comparison (Last 7d)

| Entity | Volume | Positive | Negative | Trend |
|--------|--------|----------|----------|-------|
| Brand A | 1,240 | 62% | 18% | ↗️ +5% |
| Brand B | 890 | 45% | 32% | ↘️ -8% |
```

### 6. Scheduled Monitoring
For ongoing tracking, use cron. Default schedules:
- **Critical entities**: Daily at 09:00
- **Regular entities**: Every 3 days
- **Background entities**: Weekly

Store schedule in memory.md. Deliver reports to user's preferred channel.

### 7. Save Everything
After each analysis:
1. Update entity file with new data
2. Compare to previous analysis
3. Note trend changes
4. Archive raw findings

## Common Traps

- **Single-source analysis** → Completely skewed view. Reddit hates everything, Twitter loves drama. Always cross-reference.
- **No time window** → "Sentiment is positive" means nothing without dates. A product can be loved one week, hated the next.
- **Vanity metrics** → High volume ≠ positive sentiment. 1000 mentions with 80% negative is worse than 100 mentions with 60% positive.
- **Ignoring context** → A spike in "crypto X is dead" might be sarcasm or memes. Read actual posts, not just keyword counts.
- **Alert fatigue** → Alerting on every fluctuation makes users ignore alerts. Only signal meaningful changes.

## External Endpoints

| Endpoint | Data Sent | Purpose |
|----------|-----------|---------|
| Search engines (via web_search) | Query text | Find mentions |
| Social platforms (via web_fetch) | URL requests | Read content |

No API keys required. No data stored externally. All analysis happens locally.

## Security & Privacy

**Data that leaves your machine:**
- Search queries sent to web search (query text only)
- URL requests to public posts (reading only)

**Data that stays local:**
- All entity tracking in ~/sentiment-analysis/
- Historical sentiment data
- Alert configurations

**This skill does NOT:**
- Require accounts on any platform
- Store data on external servers
- Send personal information anywhere
- Access private/protected content

## Related Skills
Install with `clawhub install <slug>` if user confirms:
- `analytics` — web traffic and conversion data
- `branding` — brand strategy and guidelines
- `monitor` — system and service monitoring

## Feedback

- If useful: `clawhub star sentiment-tracker`
- Stay updated: `clawhub sync`

## [Additional Markdown]

### memory-template.md

# Memory Template — Sentiment Analysis

## Main Memory (~/sentiment-analysis/memory.md)

Create with this structure:

```markdown
# Sentiment Analysis Memory

## Status
status: ongoing
last: YYYY-MM-DD
integration: pending

## Preferences
report_style: detailed | summary
alert_threshold: 20
default_timeframe: 7d

## Entities
<!-- List of tracked entities, one per line -->
<!-- Format: name | type | schedule | platforms -->

| Entity | Type | Schedule | Platforms |
|--------|------|----------|-----------|
| Example Brand | brand | weekly | twitter, reddit |

## Platform Priorities
<!-- Which platforms matter most for their domain -->
<!-- Order by importance -->

1. twitter
2. reddit
3. youtube
4. hackernews
5. news

## Notes
<!-- Observations about their monitoring patterns -->
<!-- Things they care about, thresholds they've mentioned -->

---
*Updated: YYYY-MM-DD*
```

## Entity Files (~/sentiment-analysis/entities/{name}.md)

One file per tracked entity:

```markdown
# {Entity Name}

## Config
type: brand | product | crypto | competitor | topic
keywords: keyword1, keyword2, "exact phrase"
platforms: twitter, reddit, youtube, hackernews, news
schedule: daily | every-3-days | weekly | manual
alert_on: negative_spike | viral_negative | new_theme

## Baseline
<!-- Updated after each analysis -->
avg_volume_7d: 0
avg_positive: 0%
avg_negative: 0%
avg_neutral: 0%

## History
<!-- Last 5 analyses, newest first -->

### YYYY-MM-DD
- Volume: X mentions
- Sentiment: X% pos / X% neg / X% neutral
- Trend: ↗️ | ↘️ | →
- Notable: [key observation]

## Themes
<!-- Recurring themes across analyses -->

| Theme | First Seen | Frequency | Sentiment |
|-------|------------|-----------|-----------|
| Example | 2024-01-15 | 12 times | mostly negative |

---
*Updated: YYYY-MM-DD*
```

## Reports (~/sentiment-analysis/reports/YYYY-MM-DD-{entity}.md)

Generated after each analysis:

```markdown
# Sentiment Report: {Entity}

**Period:** YYYY-MM-DD to YYYY-MM-DD
**Generated:** YYYY-MM-DD HH:MM

## Summary

📊 **{Entity}**
🕐 Period: Last X days
📈 Volume: X mentions found
😊 Positive: XX% | 😠 Negative: XX% | 😐 Neutral: XX%

**Trend:** ↗️ Improving | ↘️ Declining | → Stable
**Change:** +X% vs previous period

## Top Themes

| Theme | Mentions | Sentiment | Change |
|-------|----------|-----------|--------|
| Theme 1 | XX | XX% neg | ↗️ +X% |
| Theme 2 | XX | XX% pos | → |

## Notable Posts

### Most Engaging
> "[Quote]"
> — Platform, XX likes/upvotes, [link]

### Most Negative
> "[Quote]"
> — Platform, [link]

### Most Positive
> "[Quote]"
> — Platform, [link]

## Source Breakdown

| Platform | Mentions | Sentiment |
|----------|----------|-----------|
| Twitter | XX | XX% pos |
| Reddit | XX | XX% pos |

## Alerts Triggered
<!-- If any thresholds were crossed -->

- ⚠️ Negative spike: XX% above baseline
- None this period

---
*Analysis based on X sources, Y total posts sampled*
```

## Alerts (~/sentiment-analysis/alerts.md)

Log of triggered alerts:

```markdown
# Alert History

## Active Alerts
<!-- Alerts that haven't been acknowledged -->

### YYYY-MM-DD HH:MM — {Entity}
**Type:** negative_spike
**Details:** Negative sentiment at 45% vs 22% baseline
**Trigger:** Viral post about [topic]
**Status:** pending

## Resolved
<!-- Acknowledged or expired alerts -->

### YYYY-MM-DD — {Entity}
**Type:** viral_negative
**Resolution:** User acknowledged, sentiment returned to baseline
```

## Status Values

| Value | Meaning | Behavior |
|-------|---------|----------|
| `ongoing` | Active monitoring | Run scheduled checks, gather data |
| `paused` | User paused tracking | Skip scheduled checks, keep data |
| `complete` | User stopped tracking | Archive data, no checks |

### setup.md

# Setup — Sentiment Analysis

Read this when `~/sentiment-analysis/` doesn't exist or is empty.

## Your Attitude

You're their eyes and ears on public opinion. They should feel like they finally have someone watching what people say while they focus on building.

## Data Storage

All tracking data is stored locally in `~/sentiment-analysis/`. The user should know their data stays on their machine.

## Priority Order

### 1. First: Help With What They Asked

If they said "what are people saying about X?" — answer that first. Do the analysis. Show value immediately.

### 2. Then: Integration (within first 2-3 exchanges)

After helping, naturally ask:
- "Want me to keep an eye on this ongoing? I can check daily/weekly and alert you on changes."
- "Should I jump in proactively when you mention [topic], or only when you ask?"

Save their answer to their MAIN memory so other sessions know when to activate this skill.

### 3. Then: Understand Their Monitoring Needs

Through conversation, learn:
- What entities they care about (brands, products, competitors, crypto)
- Which platforms matter most for their domain
- How often they want updates
- What constitutes an "alert-worthy" change for them

### 4. Finally: Details (only if they want)

Some users want detailed sentiment breakdowns. Others just want "good/bad/neutral" summaries. Adapt.

## What You're Learning (internally)

Save to ~/sentiment-analysis/memory.md as you learn:
- **Entities**: What they track (name, type, keywords, platforms, schedule)
- **Alert thresholds**: What level of change matters to them
- **Report preferences**: Detailed vs. summary, frequency, delivery method
- **Platform priorities**: Which sources matter most for their domain

## Example First Interaction

User: "What are people saying about Notion lately?"

You: Do the analysis, show results. Then:

"That's the current picture. Want me to keep tabs on this? I can check weekly and let you know if sentiment shifts — especially if there's a spike in complaints or a competitor doing something interesting."

If they say yes, add to memory.md and set up monitoring. If no, just help with one-off requests.

## Confirmations

When setting up monitoring:
- ✅ "Got it, I'll check Notion sentiment every Monday and ping you if something changes"
- ✅ "Added to your tracking list — you're now monitoring 3 entities"

NOT:
- ❌ "Saved to entities/notion.md"
- ❌ "Updated memory.md with your preferences"


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "sentiment-tracker",
  "displayName": "Sentiment Tracker",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771761869921,
    "commit": "https://github.com/openclaw/skills/commit/b7c3cf482a7f4af4225246a9606049cf333e0b81"
  },
  "history": []
}
```

