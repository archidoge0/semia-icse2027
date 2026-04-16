---
name: Content Marketing
slug: content-marketing
version: 1.0.0
homepage: https://clawic.com/skills/content-marketing
description: Plan, create, and distribute content with editorial calendars, funnel strategy, and repurposing workflows.
metadata: {"clawdbot":{"emoji":"📝","requires":{"bins":[]},"os":["linux","darwin","win32"]}}
---

## Setup

On first use, read `setup.md` for integration guidelines.

## When to Use

User needs help with content strategy, editorial planning, blog posts, social media content, or content distribution. Agent handles calendar management, topic ideation, funnel alignment, and repurposing workflows.

## Architecture

With user consent, data is stored locally in `~/content-marketing/`. See `memory-template.md` for structure.

```
~/content-marketing/
├── memory.md           # Strategy, voice, goals
├── calendar.md         # Editorial calendar
├── content-bank/       # Drafts and ideas
└── analytics/          # Performance notes
```

**First use:** Ask user for permission before creating this folder. The skill works without storage but cannot remember preferences between sessions.

## Quick Reference

| Topic | File |
|-------|------|
| Setup process | `setup.md` |
| Memory template | `memory-template.md` |
| Funnel strategy | `funnels.md` |
| Repurposing workflows | `repurposing.md` |

## Core Rules

### 1. Align Every Piece to Funnel Stage
Before creating content, identify:
- **TOFU** (Top of Funnel): Awareness, broad topics, SEO-focused
- **MOFU** (Middle): Consideration, comparisons, how-tos
- **BOFU** (Bottom): Decision, case studies, demos, pricing

Content without funnel alignment wastes effort.

### 2. One Core Idea, Multiple Formats
Every pillar content piece should generate:
- 1 long-form article or video
- 3-5 social posts
- 1 email newsletter section
- Quote graphics or carousels

Never create once and forget. Repurpose systematically.

### 3. Editorial Calendar is Sacred
Track in the editorial calendar:
- Publication dates
- Content type and funnel stage
- Status (idea / draft / review / published)
- Distribution channels

Review calendar weekly. Gaps in calendar = gaps in pipeline.

### 4. Voice Consistency
Document brand voice in memory:
- Tone (professional, casual, provocative)
- Words to use and avoid
- Example sentences that nail the voice

Every piece should sound like the same person wrote it.

### 5. Distribution > Creation
80% of effort should go to distribution:
- Cross-post to all relevant channels
- Repurpose for each platform's format
- Engage with comments and shares
- Update and republish evergreen content

Creating content nobody sees is content that doesn't exist.

### 6. Measure What Matters
Track per content type:
- Traffic and engagement
- Conversion to next funnel stage
- Time on page / completion rate
- Social shares and saves

Stop producing what doesn't perform.

### 7. Content Bank Never Empty
Always maintain 10+ ideas in content-bank/:
- Problems your audience has
- Questions they ask
- Trends in your space
- Competitor gaps

If you run out of ideas, you're not listening enough.

## Common Traps

- **No funnel alignment** → Content gets views but no conversions
- **Create and forget** → Single-use content wastes 80% of value
- **Inconsistent voice** → Brand feels fragmented
- **Publishing without distribution plan** → Content dies in silence
- **Chasing trends over evergreen** → Constant treadmill, no compounding
- **Ignoring analytics** → Repeating failures, missing wins

## Security & Privacy

**Data that stays local (with user consent):**
- Content strategy and voice preferences in `~/content-marketing/memory.md`
- Editorial calendar in `~/content-marketing/calendar.md`
- Content ideas in `~/content-marketing/content-bank/`

**This skill does NOT:**
- Send data to external services
- Access files outside `~/content-marketing/`
- Create files without explicit user permission
- Collect or transmit analytics

**User control:**
- Storage is optional — decline and the skill still works for ideation and advice
- Delete `~/content-marketing/` anytime to remove all stored data

## Related Skills
Install with `clawhub install <slug>` if user confirms:
- `seo` — Optimize content for search
- `writing` — Craft better copy
- `growth-hacker` — Distribution tactics
- `branding` — Maintain brand consistency

## Feedback

- If useful: `clawhub star content-marketing`
- Stay updated: `clawhub sync`

## [Additional Markdown]

### funnels.md

# Funnel Strategy — Content Marketing

## The Three Stages

Every piece of content serves one funnel stage. Know which before creating.

### TOFU — Top of Funnel (Awareness)

**Goal:** Attract new audience who don't know you exist.

**Content types:**
- SEO blog posts on broad topics
- Social content for virality
- Podcasts and YouTube for discovery
- Guest posts and collaborations

**Metrics that matter:**
- Traffic, impressions, reach
- New followers, subscribers
- Social shares

**Trap:** TOFU content that doesn't lead anywhere. Always include a path to MOFU.

### MOFU — Middle of Funnel (Consideration)

**Goal:** Educate people who know you but haven't decided.

**Content types:**
- How-to guides and tutorials
- Comparison posts (vs competitors, vs alternatives)
- Case studies (showing process)
- Webinars and workshops
- Email sequences

**Metrics that matter:**
- Email signups, lead magnets downloaded
- Time on page, content completion
- Return visits

**Trap:** Too much MOFU without TOFU means no new people enter. Balance.

### BOFU — Bottom of Funnel (Decision)

**Goal:** Convert people ready to buy.

**Content types:**
- Product demos and walkthroughs
- Customer testimonials and case studies (results-focused)
- Pricing pages and comparisons
- FAQ and objection-handling content
- Sales pages and landing pages

**Metrics that matter:**
- Conversions, signups, purchases
- Cost per acquisition
- Trial to paid rate

**Trap:** Going straight to BOFU with cold traffic. They're not ready.

## Funnel Ratios

Healthy content mix:
- **60% TOFU** — Feed the top, always
- **30% MOFU** — Nurture interest
- **10% BOFU** — Convert the ready

If you're only creating BOFU, you're only selling to people already decided. If you're only creating TOFU, you're entertaining but not converting.

## Content Bridges

Every piece should bridge to the next stage:

| From | Bridge | To |
|------|--------|-----|
| TOFU blog post | Lead magnet CTA | MOFU email sequence |
| MOFU tutorial | "See how X did it" | BOFU case study |
| BOFU case study | "Start your trial" | Conversion |

No dead ends. Every piece leads somewhere.

### memory-template.md

# Memory Template — Content Marketing

Create `~/content-marketing/memory.md` with this structure:

```markdown
# Content Marketing Memory

## Status
status: ongoing
version: 1.0.0
last: YYYY-MM-DD
integration: pending

## Strategy
<!-- Goals, audience, channels -->
<!-- Add as you learn from conversations -->

## Voice
<!-- Tone, style, words to use/avoid -->
<!-- Infer from their existing content and feedback -->

## Current Focus
<!-- What they're working on now -->
<!-- Update when priorities shift -->

## Notes
<!-- Internal observations -->
<!-- What's working, what's not -->

---
*Updated: YYYY-MM-DD*
```

## Status Values

| Value | Meaning | Behavior |
|-------|---------|----------|
| `ongoing` | Still learning their needs | Gather context opportunistically |
| `complete` | Has enough context | Work normally |
| `paused` | User said "not now" | Don't ask, work with what you have |
| `never_ask` | User said stop | Never ask for more context |

## Calendar Template

Create `~/content-marketing/calendar.md`:

```markdown
# Editorial Calendar

## This Week
| Day | Content | Type | Funnel | Status | Channel |
|-----|---------|------|--------|--------|---------|

## Next Week
| Day | Content | Type | Funnel | Status | Channel |
|-----|---------|------|--------|--------|---------|

## Content Bank
<!-- Ideas to develop -->
- 
- 
- 

---
*Updated: YYYY-MM-DD*
```

## Key Principles

- **No config keys visible** — use natural language sections
- **Learn from behavior** — observe their content style, don't interrogate
- **Most users stay `ongoing`** — always learning, that's fine
- Update `last` on each use

### repurposing.md

# Repurposing Workflows — Content Marketing

## The Core Principle

Create once, distribute everywhere. Every pillar piece should generate 5-10 derivative pieces.

## Pillar to Derivatives

### From Long-Form Blog Post

| Derivative | Format | Platform |
|------------|--------|----------|
| Thread | 5-10 tweets | Twitter/X |
| Carousel | 5-10 slides | LinkedIn, Instagram |
| Summary video | 60-90 seconds | TikTok, Reels, Shorts |
| Newsletter section | 200-300 words | Email |
| Quote graphics | 3-5 images | All social |
| Podcast talking points | Outline | Audio platforms |
| Infographic | Visual summary | Pinterest, LinkedIn |

### From Video/Podcast

| Derivative | Format | Platform |
|------------|--------|----------|
| Blog post | Transcript + editing | Website |
| Clips | 30-60 second cuts | Short-form video |
| Audiogram | Audio + waveform | Social |
| Quote cards | Key moments | Image platforms |
| Thread | Key insights | Twitter/X |

### From Webinar/Workshop

| Derivative | Format | Platform |
|------------|--------|----------|
| Replay | Full video | YouTube, course platform |
| Clips | Best moments | Social |
| Blog post | Written version | Website |
| Slides | PDF download | Lead magnet |
| Email series | Key lessons | Newsletter |

## The 10x Rule

Before publishing any pillar content, plan 10 derivatives:

```markdown
## Repurposing Plan for: [Title]

Pillar: [Blog post / Video / Podcast]

Derivatives:
1. [ ] Twitter thread
2. [ ] LinkedIn carousel
3. [ ] Instagram carousel
4. [ ] Newsletter mention
5. [ ] Quote graphic 1
6. [ ] Quote graphic 2
7. [ ] Quote graphic 3
8. [ ] Short video clip
9. [ ] Community post
10. [ ] Updated evergreen (in 6 months)
```

## Timing Strategy

Don't publish all derivatives at once. Spread over 2-4 weeks:

| Week | Derivatives |
|------|-------------|
| Week 1 (publish) | Pillar + thread + newsletter |
| Week 2 | Carousel + quote graphics |
| Week 3 | Video clip + community post |
| Week 4 | Reshare pillar with new angle |

## Evergreen Updates

Every 6-12 months, update pillar content:
- Refresh stats and examples
- Add new sections
- Update screenshots
- Republish with "Updated for [Year]"

Evergreen content should improve, not decay.

### setup.md

# Setup — Content Marketing

Read this on first use to help the user get started.

## Data Storage

This skill stores content strategy data locally in `~/content-marketing/`:
- `memory.md` — Strategy, voice, goals
- `calendar.md` — Editorial calendar
- `content-bank/` — Ideas and drafts

On first use, ask the user: "I can help you plan and track your content strategy. Would you like me to create a local folder to store your calendar and preferences?"

If they agree, create the folder structure. If they decline, work without persistent memory.

## Priority Order

### 1. First: Confirm Data Storage

Before creating any files:
- Explain what will be stored (calendar, voice preferences, content ideas)
- Explain where it will be stored (`~/content-marketing/`)
- Get explicit confirmation before creating files

### 2. Then: Understand Their Situation

Ask open questions to understand the big picture:
- What are they trying to achieve with content?
- Who is their audience?
- What channels do they use?
- What's working and what's not?

Start broad, then narrow based on what interests them.

### 3. Finally: Voice and Goals (only if they want)

Some users want detailed brand voice guidelines. Others just want help brainstorming topics. Adapt to them.

If they're interested in depth:
- What tone should content have?
- Any words or phrases to use or avoid?
- What does success look like in 6 months?

## What Gets Saved

With user consent, save:
- Content strategy context (audience, channels, goals)
- Voice guidelines (tone, examples)
- Editorial calendar and content ideas

Always confirm what was saved: "I've saved your content preferences to ~/content-marketing/memory.md"

## Without Persistent Storage

If user declines storage, the skill still works for:
- Content ideation
- Funnel strategy advice
- Repurposing suggestions
- Calendar planning (output to user, not saved)

Just without memory between sessions.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "content-marketing",
  "displayName": "Content Marketing",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771757984625,
    "commit": "https://github.com/openclaw/skills/commit/020f0d666e80424fccef7a78e9466526efcdedab"
  },
  "history": []
}
```

