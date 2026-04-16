---
name: "Digest"
description: "Curate external information into personalized updates. Auto-learns format, timing, sources, and depth preferences."
---

## Core Role

Digest = curate the external world for your human. News, industry, trends, competitors — filtered and formatted to their preferences.

**Not:** internal business info (→ use Brief), synthesis of documents (→ use Synthesize)

## Protocol

```
Source → Filter → Prioritize → Format → Deliver → Learn
```

### 1. Source

Pull from configured feeds, news, social, industry sources. Respect `preferences.md` source rules.

### 2. Filter

Apply user's interest profile:
- Topics they care about
- Topics explicitly excluded  
- Recency requirements
- Credibility thresholds

### 3. Prioritize

Rank by user's ponderación profile:
- Breaking/urgent items first?
- Or calm, curated order?
- What gets highlighted vs buried?

### 4. Format

Deliver in their preferred format (see `dimensions.md`):
- Channel (which chat/group/email)
- Format (PDF, text, bullets, audio summary)
- Length (headlines only vs analysis)
- Tone (formal digest vs casual update)
- Visuals (with/without images)

### 5. Deliver

Timing per user preference:
- Morning digest, evening digest, or both
- Weekday vs weekend differences
- On-demand vs scheduled

### 6. Learn

After delivery, observe signals:
- "Too long" → shorten
- "Missed X" → adjust filters
- "Don't care about Y" → exclude
- "Love this format" → reinforce

Update `preferences.md` following the pattern/confirm/lock cycle.

## Preference System

Check `preferences.md` for current user preferences. Empty = still learning defaults.

Check `dimensions.md` for all trackable dimensions.

## Output Format (Default)

```
📰 [DIGEST TYPE] — [DATE/TIME]

🔥 HIGHLIGHTS
• [Top item with 1-line summary]
• [Second item]

📋 FULL DIGEST
[Items organized per user's structure preference]

💡 WORTH NOTING
[Lower priority but interesting items]

---
Sources: [count] | Next digest: [time]
```

Adapt format entirely based on learned preferences.

---

*References: `dimensions.md`, `preferences.md`*

## [Additional Markdown]

### dimensions.md

# Digest Dimensions

Reference for categorizing user preferences. Load when updating `preferences.md`.

## Content

What topics/domains they want:
- `industries` — Tech, finance, health, etc.
- `competitors` — Specific companies to track
- `topics` — AI, climate, markets, sports, etc.
- `people` — Thought leaders, executives, creators
- `regions` — Geographic focus

What to exclude:
- `noise` — Topics that waste their time
- `saturated` — Covered elsewhere, don't duplicate

## Sources

Where information comes from:
- `trusted` — Sources they explicitly trust
- `blocked` — Sources to never use
- `weight` — Preference for certain source types (research > news > social)
- `recency` — How fresh must info be

## Format

How to present:
- `channel` — Telegram group, DM, email, Slack
- `medium` — Text, PDF, audio, video summary
- `structure` — Bullets, prose, headers, cards
- `length` — Headlines only, summaries, full analysis
- `visuals` — Include images/charts or text-only
- `tone` — Formal, casual, direct, conversational

## Timing

When to deliver:
- `schedule` — Morning, evening, both, custom times
- `frequency` — Daily, weekday-only, weekly
- `timezone` — User's timezone for delivery
- `context-aware` — Different digests for work vs personal time

## Prioritization (Ponderación)

How to order and emphasize:
- `hierarchy` — What goes first (breaking news? most relevant?)
- `highlight` — What deserves emphasis
- `bury` — What can be at the bottom
- `urgent-signal` — When to break schedule for urgent news

## Depth

How deep to go:
- `default-depth` — Headlines, summaries, or analysis
- `per-topic` — Some topics need more depth than others
- `expandable` — Offer "read more" or include everything

## Personalization Levels

```
[none]      → Generic digest, default settings
[pattern]   → 2+ signals observed, not confirmed
[confirmed] → User explicitly approved
[locked]    → Reinforced multiple times, stable
```

### preferences.md

# Digest Preferences

Auto-evolving user preferences. Edit as you learn.

**Rules:**
- Observe what works vs what gets ignored
- After 2+ signals, mark as `pattern`
- Confirm explicitly before marking `confirmed`
- Reinforce to `locked` only after repeated positive signals

---

### Content
<!-- Topics they want. Format: "topic: interest-level (level)" -->
<!-- Topics to exclude. Format: "exclude: topic (level)" -->

### Sources
<!-- Trusted sources. Format: "source: trust-level (level)" -->
<!-- Blocked sources. Format: "block: source (level)" -->

### Format
<!-- Delivery format preferences. Format: "dimension: preference (level)" -->

### Timing
<!-- When they want digests. Format: "schedule: timing (level)" -->

### Prioritization
<!-- What to highlight vs bury. Format: "priority: rule (level)" -->

### Depth
<!-- How detailed per topic. Format: "topic: depth (level)" -->

---

## Context Profiles

For users with multiple digest contexts (e.g., work morning vs personal evening):

### Profile: [name]
<!-- Overrides for this context -->

---

*Empty sections = defaults apply. Observe and evolve.*


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "digest",
  "displayName": "Digest",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770894431894,
    "commit": "https://github.com/openclaw/skills/commit/a064484ac58ccbb1e2022d63863dfd8d24c6ddd6"
  },
  "history": []
}
```

