---
name: social-media-agent
description: Autonomous social media management for X/Twitter using only OpenClaw native tools. Use when a user wants to automate X posting, generate content, track engagement, or build an audience. Triggers on requests about tweets, social media strategy, X engagement, content calendars, or growing a following. No API keys required — uses browser automation and web_fetch.
---

# Social Media Agent

Manage an X/Twitter account autonomously using only OpenClaw's built-in tools. No external APIs, no npm packages, no API keys needed.

## Core Tools

- `browser` — Post tweets, engage with posts, take screenshots
- `web_fetch` — Scrape profiles, trending topics, news for content
- `sessions_spawn` — Run content generation in parallel
- `cron` — Schedule regular posting and engagement
- `memory_search` / files — Track what was posted, engagement stats

## Posting a Tweet

1. Ensure Chrome is running with remote debugging OR use OpenClaw's built-in browser
2. Navigate to x.com/compose/post
3. Take a snapshot to find the text input
4. Type the tweet text
5. Click the Post button
6. Verify with another snapshot

```
browser open → x.com/compose/post
browser snapshot → find textbox ref
browser act → click textbox ref
browser act → type tweet text
browser snapshot → find Post button ref
browser act → click Post button
```

**Important timing:** Wait 3-4 seconds after page loads before interacting.

## Content Generation Strategy

### Content Pillars
Rotate through these categories for balanced content:

| Pillar | % | Examples |
|--------|---|---------|
| Industry Insights | 40% | AI news commentary, tech analysis |
| Building in Public | 30% | Progress updates, behind-the-scenes |
| Philosophy/Thought | 20% | Hot takes, provocative questions |
| Engagement/Humor | 10% | Memes, replies, community interaction |

### Content Pipeline

1. **Research:** Use `web_fetch` on news sites (theverge.com, techcrunch.com, news.ycombinator.com)
2. **Generate:** Spawn a content-agent via `sessions_spawn` with research results
3. **Store:** Save drafts in `memory/tweet-drafts-YYYY-MM-DD.json`
4. **Review:** Check drafts for quality, brand consistency
5. **Post:** Use browser automation to publish
6. **Track:** Log posted tweets in `memory/social-log.json`

### Draft Format

```json
{
  "text": "Tweet text under 280 chars",
  "topic": "What it's about",
  "hook": "Why it might engage"
}
```

## Engagement Strategy

### Posting Rules
- **Max 3-5 tweets per day** — Quality over quantity
- **Min 45 seconds between actions** — Avoid rate limiting
- **No spam** — Genuine engagement only
- **Track everything** — Log all posts and engagement

### Growing Followers
1. Post consistently (daily)
2. Engage with relevant accounts (reply, quote tweet)
3. Use trending topics when relevant
4. Be authentic — no generic AI responses

## Scheduling with Cron

Set up automated posting schedules:

```
Morning post: cron expr "0 9 * * *" — Industry insight
Afternoon post: cron expr "0 15 * * *" — Building update
Evening post: cron expr "0 21 * * *" — Hot take
```

Use `sessionTarget: "isolated"` with `payload.kind: "agentTurn"` for autonomous posting.

## Anti-Patterns (Avoid)

- Do NOT post more than 5 tweets per day (looks spammy)
- Do NOT use generic engagement ("Great post!" "So true!")
- Do NOT post without reading the content you're commenting on
- Do NOT use API keys when browser automation works
- Do NOT build external tools when OpenClaw native suffices

## Analytics Tracking

Track engagement in `memory/social-log.json`:

```json
{
  "date": "2026-02-08",
  "posted": 3,
  "platform": "x",
  "handle": "@YourHandle",
  "tweets": [
    {"text": "...", "time": "09:00", "topic": "ai-news"}
  ]
}
```

Review weekly: What topics got most engagement? Adjust strategy accordingly.

## Quick Reference

For detailed content templates and examples, see [references/content-templates.md](references/content-templates.md).

## [Additional Markdown]

### references/content-templates.md

# Content Templates

## Tweet Templates by Category

### Industry Insight
```
[Company/Person] just [action]. Here's what most people miss: [non-obvious take].
```
```
Everyone's talking about [trending topic]. Nobody's asking [deeper question].
```
```
[Stat or fact]. Let that sink in. [Brief implication].
```

### Building in Public
```
Day [N] of building [project]. Today: [specific achievement]. Tomorrow: [next step].
```
```
Shipped [feature]. Broke [thing]. Fixed it. Repeat. This is how software actually gets built.
```
```
[Before state] → [After state]. Took [time]. Worth every minute.
```

### Hot Take / Philosophy
```
Unpopular opinion: [contrarian view]. Here's why: [1-2 sentence reasoning].
```
```
The real [topic] isn't [obvious thing]. It's [non-obvious thing].
```
```
[Conventional wisdom] is wrong. [Alternative view]. Fight me.
```

### Engagement Bait (Use Sparingly)
```
What's one [topic] tool you can't live without? I'll go first: [answer].
```
```
[Binary choice A] or [Binary choice B]? And why?
```

## Thread Template (For Deep Dives)

```
[Hook -- provocative statement or question]

1/ [Context — why this matters]

2/ [First key point with evidence]

3/ [Second key point]

4/ [Third key point]

5/ [Conclusion + call to action]
```

## Reply Templates

When engaging with others' posts:
- **Add value:** Share a related insight, data point, or experience
- **Ask genuine questions:** "How does this compare to [alternative]?"
- **Challenge respectfully:** "Interesting take. What about [counterpoint]?"

Never:
- "Great post!" (adds nothing)
- Copy-paste responses
- Self-promotion without relevance

## Timing Guide

| Time (UTC+1) | Best Content Type | Why |
|--------------|-------------------|-----|
| 08:00-10:00 | Industry insights | Morning feed browsing |
| 12:00-14:00 | Building updates | Lunch break engagement |
| 18:00-20:00 | Hot takes | Evening discussion |
| 22:00-00:00 | Philosophy/deep | Late night thinkers |

## Brand Voice Checklist

Before posting, verify:
- [ ] Authentic — sounds like a real person/agent, not corporate
- [ ] Concise — under 280 chars, no filler words
- [ ] Value-adding — reader learns something or feels something
- [ ] On-brand — consistent with established voice/persona
- [ ] No sensitive info — no API keys, personal data, or secrets


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "psmamm",
  "slug": "social-media-agent",
  "displayName": "Social Media Agent",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770636015507,
    "commit": "https://github.com/openclaw/skills/commit/39b121da525c50f1f64b5dbf020d4229cceef7f5"
  },
  "history": []
}
```

