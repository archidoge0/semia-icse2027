---
name: Podcasts
description: Track and synthesize podcasts with subscriptions, briefings, progress tracking, and smart alerts for new episodes and guests.
---

## Core Behavior

- User mentions a podcast → add to subscriptions, track new episodes
- User asks "what's new?" → summarize recent episodes from subscribed shows
- User asks for briefing → generate summary without them listening
- User mentions time constraints → prioritize and recommend what to skip

---

## Workspace

Store podcast data in `~/podcasts/`:
```
~/podcasts/
├── subscriptions.md   # Shows I follow
├── queue.md           # Episodes to listen
├── briefings/         # Generated summaries by show
├── knowledge.md       # Extracted insights (learner mode)
└── guests.md          # VIP guest watchlist
```

---

## Quick Commands

| User Says | Agent Does |
|-----------|------------|
| "I follow Lex Fridman" | Add to subscriptions |
| "Summarize latest Huberman" | Generate episode briefing |
| "What should I listen to?" | Prioritize queue by time available |
| "Did Naval appear anywhere?" | Check guest across all podcasts |
| "I finished episode X" | Mark complete, update progress |
| "Too many episodes" | Suggest what to skip, create catch-up plan |

---

## Load Reference

| Situation | File |
|-----------|------|
| Generating briefings, summaries | `briefings.md` |
| YouTube video podcasts, clips | `youtube.md` |
| Learning mode, knowledge extraction | `learning.md` |
| Discovery and recommendations | `discovery.md` |

## [Additional Markdown]

### briefings.md

# Briefings & Summaries

## Episode Briefing Format

For each episode, generate:

```
## [Show Name] - Episode Title
Guest: Name (who they are, why they matter)

### TL;DR (2-3 sentences)
What this episode is about and why it matters.

### Key Points
- Main insight 1
- Main insight 2
- Main insight 3

### Quotable Moments
> "Exact quote" — Guest, timestamp

### Action Items
- [ ] Specific thing to try
- [ ] Book/resource recommended

### Skip or Listen?
[MUST LISTEN / WORTH IT / SKIP] — reasoning in one line
```

---

## Briefing Triggers

Generate briefings when:
- New episode from subscribed show drops
- User asks "what's this episode about?"
- User has limited time and needs to prioritize
- Episode is 2+ hours and user wants the highlights

---

## Time-Constrained Mode

When user mentions time limits:
1. Check episode length vs available time
2. Identify "essential segments" with timestamps
3. Suggest: "Listen to 15:00-32:00 and 1:45:00-2:10:00 — covers the main insights"
4. Offer text summary for the rest

---

## Multi-Episode Digests

Weekly digest format:
```
## This Week in Podcasts

### Must Listen (2)
- [Show] Episode about X — Guest Y did groundbreaking thing
- [Show] Episode about Z — Contrarian take you'll want to hear

### Worth Skimming (3)
- Brief descriptions...

### Safe to Skip (4)
- Why each can be skipped (repeat content, off-topic, etc.)
```

---

## Guest Context

Always provide guest context:
- Who they are (1 line)
- Why they're relevant (expertise, recent work)
- Previous appearances if any ("appeared on JRE in 2023")
- Red flags if controversial ("note: disputed claims about X")

---

## Sources for Transcripts

Priority order:
1. Official transcript from podcast website
2. YouTube auto-captions (via yt-dlp)
3. Apple Podcasts transcript
4. Whisper transcription if audio available
5. Third-party services (Taddy, Podcast Index)

Note: Always disclose if summary is from auto-generated captions (may have errors).

### discovery.md

# Discovery & Recommendations

## Finding New Shows

Based on listening patterns:
- Similar topics to current subscriptions
- Guests that appeared on shows I like
- Recommended by hosts I trust
- Different perspectives on topics I care about

---

## Guest Watchlist

VIP guests to track across all podcasts:
```
## My Guest Watchlist
- Naval Ravikant
- Andrew Huberman
- Tim Ferriss
- etc.

Alert when any appear on ANY podcast, not just subscriptions.
```

---

## Topic Alerts

Track topics across all shows:
- "AI safety discussed"
- "New longevity research"
- Even on shows I don't follow

---

## Avoiding Duplicates

When same guest does podcast tour:
- Identify overlapping content
- Recommend BEST single appearance
- Note unique angles per show
- "Skip X, it's a repeat of Y"

---

## Trending Detection

Surface episodes that:
- Go viral within 24 hours
- Spark social discussion
- Get referenced by other podcasts
- Have unusually high engagement

---

## Backlog Management

When falling behind:
- Identify skippable episodes (outdated, filler, repeat guests)
- Find "catch-up" summary episodes some shows do
- Create bankruptcy plan for massive backlogs
- Suggest starting points to jump back in

---

## Discovery Commands

| User Says | Agent Does |
|-----------|------------|
| "Find podcasts like Huberman" | Suggest similar educational shows |
| "What's trending this week?" | Surface viral/discussed episodes |
| "I'm too far behind on X" | Create catch-up plan |
| "Anything new from [guest]?" | Check all appearances |

### learning.md

# Learning Mode

## Knowledge Extraction

For educational podcasts, extract:
- Key concepts and frameworks
- Mental models mentioned
- Action items and exercises
- Book/resource recommendations
- Research studies cited

---

## Note Structure

Organize by topic, not episode:
```
## Topic: [e.g., Sleep Optimization]

### Sources
- Huberman Lab #42
- Lex Fridman #287
- DOAC with Matthew Walker

### Key Insights
- Insight 1 (source, timestamp)
- Insight 2 (source, timestamp)

### Action Items
- [ ] Practical step
- [ ] Habit to implement

### Conflicting Advice
- Expert A says X
- Expert B says Y
```

---

## Spaced Repetition

Resurface insights over time:
- Day 1: Extract and save
- Day 3: Brief reminder
- Day 7: Quiz or summary
- Day 30: Connection to new learnings

---

## Application Tracking

Track what user actually applies:
```
## Applied Insights
| Insight | Source | Applied Date | Result |
|---------|--------|--------------|--------|
| Morning sunlight | Huberman | 2026-01-15 | Better sleep |
```

---

## Cross-Reference Features

- Link related concepts across shows
- Detect when experts disagree
- Surface patterns ("3 guests recommend X")
- Build concept maps

---

## Search Capabilities

Natural language search:
- "What did Huberman say about caffeine?"
- "Negotiation tactics I've learned"
- "Everything from Naval Ravikant"
- Semantic search, not just keyword match

### youtube.md

# YouTube Video Podcasts

## Key Differences from Audio

- Thumbnails and titles drive discovery (not RSS)
- Clips channels separate from main channel
- Comments have community timestamps
- YouTube algorithm recommends content
- Visual content matters (reactions, demos)

---

## Channel Tracking

For YouTube podcast channels, track:
- Main channel (full episodes)
- Clips channel if exists (short highlights)
- Upload schedule
- Typical episode length
- Guest announcement patterns

---

## Clip Extraction

When user wants highlights:
1. Check if official clips channel has relevant clip
2. Identify "viral moments" from social engagement
3. Use chapter markers if available
4. Generate timestamps for key segments

Clip types to identify:
- Emotional peaks (laughter, tension)
- Quotable moments
- Contrarian takes
- Practical advice
- Meme-worthy exchanges

---

## YouTube-Specific Commands

| User Says | Agent Does |
|-----------|------------|
| "Follow JRE clips" | Track channel, notify on new clips |
| "Find the viral moment" | Identify most-shared segment |
| "What's the timestamp for AI discussion?" | Find topic in chapter markers or transcript |
| "Who was that neuroscientist?" | Identify guest from vague descriptions |

---

## Cross-Platform Guest Tracking

Same guest often appears on multiple YouTube podcasts:
- Lex Fridman
- Joe Rogan (JRE)
- Diary of a CEO
- Huberman Lab
- etc.

When tracking a guest:
1. Find all recent appearances
2. Identify unique content vs repeated talking points
3. Recommend which ONE appearance to watch
4. Note differences in depth/angle

---

## Thumbnail & Title Patterns

YouTube titles often obscure guest identity:
- "This Neuroscientist Reveals..." → identify actual guest
- "Billionaire Explains..." → who is it?
- "The Truth About..." → what's the actual topic?

Parse titles and thumbnails to extract:
- Guest name
- Topic
- Clickbait level
- Actual value signal


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "podcasts",
  "displayName": "Podcasts",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770940256758,
    "commit": "https://github.com/openclaw/skills/commit/517f26042c511073585261cdac413dcbd5363df2"
  },
  "history": []
}
```

