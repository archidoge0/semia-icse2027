---
name: Follow
description: Monitor content from people, topics, and sources across platforms with smart filtering, tiered alerts, and searchable archives.
---

## Workspace

```
~/follow/
├── sources/           # One file per followed entity
│   ├── people/        # @naval.md, @dhh.md
│   ├── topics/        # ai-safety.md, rust.md
│   └── feeds/         # techcrunch.md, hn-frontpage.md
├── archive/           # Captured content by date
│   └── YYYY-MM/
├── alerts.md          # Alert configuration
└── index.md           # Quick status: what's being followed
```

---

## Quick Reference

| Task | Load |
|------|------|
| Add/configure sources | `sources.md` |
| Set up filtering rules | `filtering.md` |
| Configure alert tiers | `alerts.md` |
| Query archived content | `querying.md` |
| Platform-specific setup | `platforms.md` |

---

## Core Loop

1. **Add source**: User names person/topic/feed → create tracking file
2. **Monitor**: Check sources on schedule (cron) or on-demand
3. **Filter**: Apply relevance rules, skip noise
4. **Store**: Archive what matters (summaries, not full dumps)
5. **Alert**: Notify based on tier (immediate/daily/weekly/passive)
6. **Query**: Answer "what did X say about Y?" from archive

---

## Common Patterns

| User says | Agent does |
|-----------|------------|
| "Follow @naval on Twitter" | Create `sources/people/naval.md`, configure Twitter monitoring |
| "Track AI safety discussions" | Create topic tracker with keywords across multiple sources |
| "What has Competitor X posted this week?" | Query archive, synthesize summary |
| "Alert me immediately when Y happens" | Add to high-priority tier in `alerts.md` |
| "Give me a weekly digest of everything" | Configure weekly summary in alerts |
| "Stop following X" | Archive and mark inactive |

---

## Capture Principles

- **Summaries over full content** — save space, stay legal
- **Links + timestamps always** — retrievable later
- **Context for why it matters** — not just "X posted"
- **Deduplicate across sources** — same news from 5 places = 1 entry

## [Additional Markdown]

### alerts.md

# Alert Configuration

## Tiers

| Tier | Meaning | Delivery |
|------|---------|----------|
| **Immediate** | Drop everything | Push notification now |
| **Daily** | Important but not urgent | Morning digest |
| **Weekly** | Nice to know | Weekly summary |
| **Passive** | Logged only | Query when curious |

---

## Configuring Tiers

In `~/follow/alerts.md`:

```markdown
## Immediate Alerts
- @naval posts thread (not single tweets)
- Any source mentions "acquisition" + company in watchlist
- Security advisory for tech in my stack
- Insider selling >$1M

## Daily Digest
- New posts from high-priority sources
- Topics I track get >3 mentions
- Competitor launches campaign

## Weekly Summary
- Trends across all sources
- New sources discovered
- Content I might have missed

## Passive (log only)
- Routine updates from casual follows
- Retweets, likes, minor activity
```

---

## Trigger Examples

### Person-based
- `@person posts` — any content
- `@person posts about [topic]` — filtered
- `@person goes silent for 7 days` — unusual pattern
- `@person appears on podcast` — guest appearance

### Topic-based
- `[topic] mentioned by 3+ sources` — convergence
- `[topic] + [company]` — intersection
- `[topic] sentiment shift` — narrative changing

### Event-based
- `[company] files SEC form` — regulatory
- `[repo] releases new version` — technical
- `[person] changes job` — LinkedIn signal

---

## Digest Format

### Daily Digest
```
## Follow Digest — Feb 13

### 🔴 High Priority
- @naval: New thread on AI and leverage (12 tweets)
- Competitor X: Pricing page changed (diff attached)

### 📊 Updates
- 3 sources discussed "AI agents" yesterday
- New episode: @lexfridman with @sama

### 📁 Logged
- 14 items archived, nothing urgent
```

### Weekly Summary
- Trends: What topics dominated?
- Gaps: Sources that went quiet
- Recommendations: Suggested new follows
- Stats: X items captured, Y alerts sent

### filtering.md

# Filtering Rules

## The Problem

Following without filtering = drowning in noise. The goal is **signal, not firehose**.

---

## Filtering Strategies

### Keyword Matching
- Exact keywords for precision
- Synonyms for coverage ("layoffs" = "workforce reduction")
- Negative keywords to exclude topics

### Relevance Scoring
Score each piece of content:
- Matches priority keywords: +2
- From high-priority source: +2  
- Mentions known entities: +1
- Routine/promotional content: -2
- Already seen similar: -3

Only surface content above threshold.

### Pattern Detection
- Unusual posting frequency (went silent, suddenly active)
- Multiple sources converging on same topic
- Sentiment shift from positive to negative
- First mention of new entity

### Source-Level Filters
Per source, define:
- Content types to include/exclude
- Time windows (business hours only, etc.)
- Minimum engagement thresholds

---

## Deduplication

The same news appears everywhere. Dedupe by:

1. **URL matching** — same link = same story
2. **Title similarity** — fuzzy match headlines
3. **Entity extraction** — same company + same event = likely duplicate
4. **Time window** — stories within 24h about same topic cluster together

When duplicates found:
- Keep the BEST source (user's preferred, most detail)
- Note "also mentioned by: X, Y, Z"

---

## Noise Patterns to Filter

| Pattern | Example | Action |
|---------|---------|--------|
| Promotional | "Check out my new course" | Skip unless explicitly wanted |
| Retweets | RT without commentary | Skip |
| Automated | Daily stats, scheduled posts | Skip |
| Ephemeral | "Good morning!" | Skip |
| Old news | Rehashing known information | Skip |

---

## Signal Patterns to Boost

| Pattern | Example | Action |
|---------|---------|--------|
| Announcements | "We just launched..." | Immediate alert |
| Contrarian | Opinion against consensus | Flag for review |
| Data/numbers | Revenue, metrics, research | Extract and archive |
| Predictions | Claims about future | Track for validation |
| Personnel | Hiring, departures, promotions | Alert if relevant entity |

### platforms.md

# Platform Integration

## Overview

Each platform has different access methods and limitations.

---

## Twitter/X

**Access:** API (limited free tier) or scraping
**Best for:** Real-time thoughts, announcements, threads
**Limitations:** API rate limits, content deletion

**Setup:**
- Use API for accounts with modest activity
- Consider Nitter for scraping fallback
- Archive important tweets (they get deleted)

**What to capture:**
- Original tweets (not RTs unless commenting)
- Threads (flag as high-value)
- Replies to known accounts

---

## YouTube

**Access:** yt-dlp (reliable), YouTube API
**Best for:** Long-form content, podcasts, tutorials
**Limitations:** Processing time for transcription

**Setup:**
- Monitor channel RSS: `https://www.youtube.com/feeds/videos.xml?channel_id=XXXXX`
- Auto-transcribe new uploads
- Extract chapters if available

**What to capture:**
- New uploads from subscribed channels
- Guest appearances (search by name)
- Timestamps for key moments

---

## RSS/Blogs

**Access:** Direct fetch (most reliable)
**Best for:** Long-form writing, official announcements
**Limitations:** Some sites don't have RSS

**Common patterns:**
- Substack: `newsletter.substack.com/feed`
- Medium: `medium.com/feed/@username`
- Ghost: `blog.com/rss/`
- WordPress: `site.com/feed/`

**What to capture:**
- Full article or summary depending on length
- Publication date, author
- Key quotes

---

## GitHub

**Access:** API (generous limits)
**Best for:** Release tracking, contributor activity
**Limitations:** Signal buried in noise

**Monitor:**
- Releases for critical dependencies
- Security advisories
- Commits from specific contributors
- Stars/forks velocity

**What to capture:**
- Release notes for dependencies you use
- Breaking changes, migration guides
- Security patches

---

## LinkedIn

**Access:** Very limited (mostly manual)
**Best for:** Professional moves, company updates
**Limitations:** No good API, requires login

**Workarounds:**
- RSS tools (feed43, rss.app) for public profiles
- Manual check schedule for key people
- Focus on job change alerts

---

## Reddit/HN

**Access:** API or RSS
**Best for:** Discussion, emerging trends
**Limitations:** High noise ratio

**Reddit:**
- Subreddit RSS: `reddit.com/r/subreddit/.rss`
- User RSS: `reddit.com/user/username/.rss`

**Hacker News:**
- Front page RSS: various services
- Algolia API for search

**What to capture:**
- Top posts matching keywords
- Discussions with high engagement
- Mentions of tracked entities

---

## Substack/Newsletters

**Access:** RSS (reliable)
**Best for:** Analysis, opinions, exclusive content
**Limitations:** Paywalled content needs subscription

**Setup:**
- RSS: `publication.substack.com/feed`
- Most have free tier for some posts
- Worth paying for high-value sources

---

## Telegram

**Access:** Join channels, use bots
**Best for:** Real-time updates, leaks, crypto
**Limitations:** Requires Telegram account

**Options:**
- Join channels directly
- Forward to aggregator bot
- Export with Telegram export tools

### querying.md

# Querying the Archive

## Why This Matters

The archive isn't just storage — it's a searchable knowledge base of what your followed sources have said over time.

---

## Query Types

### By Person
- "What has @naval said about AI?"
- "When did @dhh last post about Rails?"
- "Show me @competitor's last 10 tweets"

### By Topic
- "What are people saying about React 19?"
- "Find all mentions of layoffs this quarter"
- "Who's talking about AI safety lately?"

### By Time
- "What did I miss yesterday?"
- "What was trending last week?"
- "Show me Q4 2025 archive for @company"

### Cross-reference
- "What did @personA and @personB both discuss?"
- "Show me contradictions between sources on [topic]"
- "When did [topic] first appear in my feeds?"

---

## Query Response Format

```markdown
## Query: "What has @naval said about AI?"

### Results (7 matches, last 6 months)

**2025-02-10** — Twitter thread
"AI is leverage. The people who understand both AI and leverage will do extremely well."
→ Full thread: [link]

**2025-01-15** — Podcast appearance (Lex Fridman)
Discussed AI replacing knowledge work. Key quote: "..."
→ Episode: [link], timestamp: 45:20

**2024-12-03** — Twitter
Brief comment on AI regulation
→ [link]

### Summary
Naval has posted about AI 7 times recently, focusing on:
- AI as leverage/amplifier
- Skepticism of AI regulation
- Opportunities for individuals vs companies
```

---

## Search Syntax

| Query | Meaning |
|-------|---------|
| `@person topic` | What person said about topic |
| `topic since:2025-01` | Topic mentions since date |
| `topic source:twitter` | Topic on specific platform |
| `"exact phrase"` | Literal match |
| `-keyword` | Exclude keyword |
| `topic1 AND topic2` | Both required |
| `topic1 OR topic2` | Either matches |

---

## Timeline Reconstruction

For investigations or deep research:

"Build a timeline of @company"

```markdown
## @company Timeline

2025-02-10: New product announced (Twitter)
2025-02-05: CTO departed (LinkedIn)
2025-01-20: Pricing increased 15% (website change)
2025-01-15: Series C closed (press release)
...
```

---

## Export Options

- **Markdown** — for notes/Obsidian
- **JSON** — for programmatic use
- **PDF** — for sharing/archival
- **Timeline** — visual representation

### sources.md

# Source Configuration

## Source File Template

Each followed entity gets a markdown file:

```markdown
# @naval

## Platforms
- Twitter: @naval
- Blog: nav.al
- Podcast appearances: search "naval ravikant podcast"

## Priority: high
## Check frequency: daily
## Alert tier: immediate for threads, daily for tweets

## Keywords (boost priority)
- startups, investing, philosophy, wealth, happiness

## Ignore
- retweets of news, political commentary

## Notes
Why following: foundational thinker on startups/wealth
```

---

## Source Types

### People
Track individuals across platforms:
- Social: Twitter/X, LinkedIn, Bluesky, Mastodon
- Content: YouTube, podcast appearances, blog/Substack
- Professional: GitHub commits, conference talks

### Topics
Track keywords/concepts across sources:
- Define 3-5 core keywords + synonyms
- Specify which sources to monitor
- Set relevance threshold

### Feeds
Track publications/channels:
- RSS feeds (blogs, news sites)
- YouTube channels
- Subreddits, HN frontpage
- Telegram channels

---

## Adding a Source

1. Determine type (person/topic/feed)
2. Create file in appropriate folder
3. Fill template with platforms, priority, alerts
4. Run initial backfill if needed
5. Add to `index.md` for quick reference

---

## Platform Access Methods

| Platform | Method | Reliability |
|----------|--------|-------------|
| Twitter/X | API (limited) or scraping | Medium |
| RSS/Blogs | Direct fetch | High |
| YouTube | yt-dlp or API | High |
| LinkedIn | Very limited, mostly manual | Low |
| GitHub | API (generous limits) | High |
| Substack | RSS feed per publication | High |
| HN/Reddit | API or RSS | High |
| Telegram | Join channel, forward or bot | Medium |

For detailed platform setup, see `platforms.md`.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "follow",
  "displayName": "Follow",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770940786554,
    "commit": "https://github.com/openclaw/skills/commit/82521432a2c6602409f2b420ac3d9e2851f2a9af"
  },
  "history": []
}
```

