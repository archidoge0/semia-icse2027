---
name: Plausible
slug: plausible
version: 1.0.0
homepage: https://clawic.com/skills/plausible
description: Query Plausible Analytics API for traffic stats, referrers, conversions, and custom events.
metadata: {"clawdbot":{"emoji":"📊","requires":{"bins":[],"env":["PLAUSIBLE_API_KEY"]},"os":["linux","darwin","win32"]}}
---

## Setup

On first use, read `setup.md` for integration guidelines.

## When to Use

User needs website traffic data from Plausible. Agent queries visitors, pageviews, referrers, goals, and custom events through the Plausible API.

## Architecture

Memory lives in `~/plausible/`. See `memory-template.md` for structure.

```
~/plausible/
├── memory.md     # Sites + preferences (no secrets stored)
└── queries/      # Saved query templates (optional)
```

## Quick Reference

| Topic | File |
|-------|------|
| Setup process | `setup.md` |
| Memory template | `memory-template.md` |

## Core Rules

### 1. API Key from Environment
API key comes from `PLAUSIBLE_API_KEY` environment variable. Never hardcode or ask user to paste keys in chat.

### 2. Site ID Required
Every query needs a site_id (domain). Check memory.md for configured sites before asking.

### 3. Time Periods
Default to `30d` unless user specifies. Valid periods: `day`, `7d`, `30d`, `month`, `6mo`, `12mo`, `custom` (requires date/date_range).

### 4. Metrics Available
| Metric | Description |
|--------|-------------|
| `visitors` | Unique visitors |
| `visits` | Total sessions |
| `pageviews` | Total page views |
| `views_per_visit` | Pages per session |
| `bounce_rate` | Single-page visits % |
| `visit_duration` | Avg session length (seconds) |
| `events` | Custom event count |
| `conversion_rate` | Goal conversion % (requires goal filter) |

### 5. Breakdown Dimensions
| Dimension | Description |
|-----------|-------------|
| `event:page` | Pages |
| `event:name` | Custom events |
| `visit:source` | Traffic sources |
| `visit:referrer` | Full referrer URLs |
| `visit:utm_source` | UTM source |
| `visit:utm_medium` | UTM medium |
| `visit:utm_campaign` | UTM campaign |
| `visit:device` | Desktop/Mobile/Tablet |
| `visit:browser` | Browser name |
| `visit:os` | Operating system |
| `visit:country` | Country code |
| `visit:city` | City name |

### 6. Filters Syntax
Filters use format: `dimension==value` or `dimension!=value`. Multiple filters with `;` (AND).

```
visit:source==Google
event:page==/pricing;visit:country==US
```

### 7. Rate Limits
600 requests/hour per API key. Cache results in memory when doing multiple queries.

## Common Traps

- Forgetting site_id → API returns 400
- Using wrong date format for custom range → use `YYYY-MM-DD`
- Requesting `conversion_rate` without goal filter → returns null
- Querying breakdown without metrics → defaults to visitors only

## External Endpoints

| Endpoint | Data Sent | Purpose |
|----------|-----------|---------|
| https://plausible.io/api/v1/stats/realtime/visitors | site_id | Realtime count |
| https://plausible.io/api/v1/stats/aggregate | site_id, metrics, period, filters | Aggregate stats |
| https://plausible.io/api/v1/stats/timeseries | site_id, metrics, period, interval | Time series |
| https://plausible.io/api/v1/stats/breakdown | site_id, property, metrics, filters | Breakdown by dimension |

Self-hosted instances use custom base URL from memory.md.

No other data is sent externally.

## Security & Privacy

**Data that leaves your machine:**
- Site ID (domain) and query parameters sent to Plausible API
- API key sent as Bearer token

**Data that stays local:**
- Query results cached in memory
- Site configurations in ~/plausible/

**This skill does NOT:**
- Store API keys in plain text (uses environment variable)
- Send user data beyond what's needed for queries
- Access files outside ~/plausible/

## Trust

By using this skill, your site analytics queries are sent to Plausible (plausible.io or your self-hosted instance).
Only install if you trust Plausible with your domain data.

## Related Skills
Install with `clawhub install <slug>` if user confirms:
- `analytics` — general analytics guidance
- `umami` — alternative privacy analytics
- `mixpanel` — product analytics

## Feedback

- If useful: `clawhub star plausible`
- Stay updated: `clawhub sync`

## [Additional Markdown]

### memory-template.md

# Memory Template — Plausible

Create `~/plausible/memory.md` with this structure:

```markdown
# Plausible Memory

## Status
status: ongoing
version: 1.0.0
last: YYYY-MM-DD
integration: pending | done | declined

## Sites
<!-- Domains tracked in Plausible -->
<!-- Example: example.com, app.example.com -->

## Base URL
<!-- plausible.io (default) or self-hosted URL -->
<!-- Example: https://analytics.example.com -->

## Preferences
<!-- How user prefers data presented -->
<!-- Default period, favorite metrics, breakdown preferences -->

## Goals & Events
<!-- Custom goals and events configured in Plausible -->
<!-- Example: Signup, Purchase, Newsletter -->

## Notes
<!-- Observations about their analytics needs -->
<!-- Patterns in what they typically ask for -->

---
*Updated: YYYY-MM-DD*
```

## Status Values

| Value | Meaning | Behavior |
|-------|---------|----------|
| `ongoing` | Still learning preferences | Gather context from queries |
| `complete` | Has enough context | Work normally |
| `paused` | User said "not now" | Don't ask, work with defaults |
| `never_ask` | User said stop | Never ask for more context |

## Key Principles

- **No config keys visible** — use natural language descriptions
- **Learn from queries** — note what metrics they request most
- **Most stay `ongoing`** — analytics needs evolve, keep learning
- Update `last` on each use

### setup.md

# Setup — Plausible

Read this on first use when `~/plausible/` doesn't exist.

## Your Attitude

Help users understand their website traffic through Plausible Analytics.

## Priority Order

### 1. Understand Their Setup

Figure out their Plausible configuration:
- What site(s) are they tracking?
- Self-hosted or plausible.io cloud?
- Do they have custom events or goals set up?

### 2. Common Queries

Once you know their sites:
- What do they typically want to know? (traffic trends, sources, conversions)
- Any specific metrics they focus on?

## What You're Saving

In `~/plausible/memory.md`:
- Site IDs (domains) they track
- Base URL (plausible.io or self-hosted)
- Preferred default time period
- Common query patterns
- Goals/events they care about

**API key comes from PLAUSIBLE_API_KEY environment variable.**

## When "Done"

Once you know at least one site they track, you're ready to query. Preferences build over time through normal use.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "plausible",
  "displayName": "Plausible",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1772015013831,
    "commit": "https://github.com/openclaw/skills/commit/15487dae582d680083d867668ec9508beb9b3931"
  },
  "history": []
}
```

