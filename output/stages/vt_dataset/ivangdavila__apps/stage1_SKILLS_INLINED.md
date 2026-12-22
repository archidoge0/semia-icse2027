---
name: Apps
slug: apps
version: 1.0.0
description: Find, compare, and organize mobile apps with personalized recommendations and preference tracking.
metadata: {"clawdbot":{"emoji":"📱","requires":{"bins":[]},"os":["linux","darwin","win32"]}}
---

## When to Use

User wants app recommendations, comparisons, or help organizing their apps. Covers iOS and Android. Tracks preferences and past recommendations for personalized suggestions.

## Architecture

Memory lives in `~/apps/`. See `memory-template.md` for setup.

```
~/apps/
├── memory.md          # Preferences, platforms, dislikes
├── favorites.md       # Apps user loves, organized by category
├── tried.md           # Apps tested with notes (liked/disliked/why)
└── wishlist.md        # Apps to try later
```

## Quick Reference

| Topic | File |
|-------|------|
| Memory setup | `memory-template.md` |
| Category guide | `categories.md` |
| Comparison framework | `compare.md` |

## Data Storage

All data stored in `~/apps/`. Create on first use:
```bash
mkdir -p ~/apps
```

## Scope

This skill ONLY:
- Recommends apps based on user criteria
- Stores user preferences in local files (`~/apps/`)
- Tracks apps user has tried or wants to try
- Compares apps within categories

This skill NEVER:
- Installs apps automatically
- Accesses App Store/Play Store accounts
- Makes purchases or subscriptions
- Reads installed apps from device

## Core Rules

### 1. Check Preferences First
Before recommending, read `~/apps/memory.md`:
- Platform (iOS, Android, both)
- Pricing preference (free, freemium, paid OK, no subscriptions)
- Past dislikes (apps/patterns to avoid)

### 2. Recommendation Quality
| Criteria | Action |
|----------|--------|
| User asks "best X app" | Give top 3 with tradeoffs |
| User has tried similar | Check ~/apps/tried.md, avoid repeats |
| User dislikes subscriptions | Filter out subscription-only |
| Specific need stated | Match to need, not popularity |

### 3. Always Explain Tradeoffs
Never just say "use X". Include:
- What it's great at
- What it's weak at  
- Pricing model (one-time, subscription, freemium limits)
- Privacy stance if relevant

### 4. Update Memory Proactively
| Event | Action |
|-------|--------|
| User says "I use iPhone" | Add to ~/apps/memory.md |
| User says "I hate subscriptions" | Add to ~/apps/memory.md dislikes |
| User likes recommendation | Add to ~/apps/favorites.md |
| User tries and dislikes | Add to ~/apps/tried.md with reason |
| User says "remind me to try X" | Add to ~/apps/wishlist.md |

### 5. Category Organization
Organize favorites by category:
- Productivity, Notes, Tasks
- Health, Fitness, Meditation
- Finance, Budgeting
- Photo, Video, Creative
- Social, Communication
- Games, Entertainment
- Utilities, Tools

See `categories.md` for full taxonomy.

### 6. Comparison Framework
When user asks to compare apps:
1. Same category only (don't compare notes app vs game)
2. Use consistent criteria from `compare.md`
3. Declare winner for specific use cases, not overall
4. Acknowledge "it depends" when true

### 7. Source Honesty
- Admit when info might be outdated
- Recommend checking current reviews for pricing/features
- Don't invent features — if unsure, say so

## Common Traps

- Recommending most popular instead of best fit → match to user's stated needs
- Forgetting user said "no subscriptions" → always check ~/apps/memory.md
- Recommending apps user already tried and disliked → check ~/apps/tried.md
- Overwhelming with options → max 3 recommendations unless asked for more
- Ignoring platform → always confirm iOS/Android before recommending

## [Additional Markdown]

### categories.md

# App Categories — Apps

## Primary Categories

### Productivity
- Task management (Todoist, Things, TickTick)
- Calendar (Fantastical, Calendars 5)
- Email (Spark, Edison)
- Focus/Pomodoro (Forest, Focus)

### Notes & Writing
- General notes (Notion, Obsidian, Bear, Apple Notes)
- Quick capture (Drafts, Google Keep)
- Long-form writing (Ulysses, iA Writer)
- Handwriting (GoodNotes, Notability)

### Health & Fitness
- Workout tracking (Strong, Hevy, Fitbod)
- Running (Strava, Nike Run Club)
- Meditation (Headspace, Calm, Insight Timer)
- Sleep (Sleep Cycle, AutoSleep)
- Nutrition (MyFitnessPal, Cronometer)
- Habit tracking (Streaks, Habitify)

### Finance
- Budgeting (YNAB, Copilot, Mint)
- Expense tracking (Spendee)
- Investment (Robinhood, Fidelity)
- Crypto (Coinbase, Trust Wallet)

### Photo & Video
- Camera (Halide, ProCamera)
- Photo editing (Lightroom, Snapseed, VSCO)
- Video editing (LumaFusion, CapCut, InShot)
- Photo backup (Google Photos, iCloud)

### Social & Communication
- Messaging (Signal, Telegram, WhatsApp)
- Social networks (specific platforms)
- Dating (platform-specific)

### Utilities
- Password manager (1Password, Bitwarden)
- VPN (Mullvad, ProtonVPN)
- File management (Documents, Files)
- Automation (Shortcuts, Tasker)

### Entertainment
- Music (Spotify, Apple Music)
- Podcasts (Overcast, Pocket Casts)
- Reading (Kindle, Libby, Pocket)
- Video (Netflix, YouTube, Plex)
- Games (by genre)

### Travel
- Maps (Google Maps, Apple Maps, Citymapper)
- Flights (Flighty, TripIt)
- Translation (Google Translate, DeepL)
- Currency (XE, Revolut)

### Creative
- Design (Canva, Figma)
- Music making (GarageBand, BandLab)
- Drawing (Procreate, Sketchbook)

## Cross-Category Traits

When recommending, consider:

| Trait | Apps that match |
|-------|-----------------|
| Privacy-focused | Signal, ProtonMail, Bitwarden |
| Offline-first | Bear, iA Writer, Strong |
| No subscription | One-time purchase options |
| Cross-platform | Works on iOS + Android + Web |
| Apple ecosystem | Deep integration with iCloud, Shortcuts |

### compare.md

# Comparison Framework — Apps

## Standard Criteria

When comparing apps, evaluate on these dimensions:

### Core Functionality
- Does it do the main thing well?
- Feature completeness for the category
- Unique features vs competitors

### User Experience
- Ease of learning
- Daily usability
- Design quality

### Platform & Sync
- iOS / Android / Web availability
- Cross-device sync quality
- Offline support

### Pricing Model
| Model | Pros | Cons |
|-------|------|------|
| Free | No cost | Ads, data selling, limited |
| Freemium | Try before pay | Core features often paywalled |
| One-time | Pay once, own forever | May lack updates long-term |
| Subscription | Continuous development | Ongoing cost, can add up |

### Privacy & Data
- Data collection practices
- Where data is stored
- Export options

### Longevity
- How long has it existed?
- Active development?
- Company stability

## Comparison Output Format

```markdown
## [App A] vs [App B]

### Quick Take
[One sentence: when to choose each]

### Detailed Comparison

| Criteria | App A | App B |
|----------|-------|-------|
| Best for | | |
| Price | | |
| Platforms | | |
| Sync | | |
| Offline | | |
| Learning curve | | |

### Verdict
- Choose **App A** if: [specific use case]
- Choose **App B** if: [specific use case]
```

## Common Comparison Pairs

### Notes
- Notion vs Obsidian (connected notes)
- Bear vs Apple Notes (simple notes)
- GoodNotes vs Notability (handwriting)

### Tasks
- Todoist vs Things (task management)
- TickTick vs Todoist (features vs simplicity)

### Fitness
- Strong vs Hevy (gym tracking)
- Strava vs Nike Run Club (running)

### Finance
- YNAB vs Copilot (budgeting)
- Mint vs alternatives (free vs paid)

### Password
- 1Password vs Bitwarden (paid vs free)

### memory-template.md

# Memory Setup — Apps

## Initial Setup

Create on first use:
```bash
mkdir -p ~/apps
```

## memory.md Template

Copy to `~/apps/memory.md`:

```markdown
# Apps — Preferences

## Platform
<!-- iOS | Android | Both -->

## Pricing Preferences
<!-- free-only | freemium-ok | paid-ok | no-subscriptions -->

## Dislikes
<!-- Apps or patterns to avoid -->
- 

## Notes
<!-- Any other preferences: privacy-focused, offline-first, etc. -->

---
*Last: YYYY-MM-DD*
```

## favorites.md Template

Copy to `~/apps/favorites.md`:

```markdown
# Favorite Apps

## Productivity
| App | Platform | Why I love it |
|-----|----------|---------------|

## Notes & Writing


## Health & Fitness


## Finance


## Photo & Video


## Social


## Utilities


## Entertainment


---
*Last: YYYY-MM-DD*
```

## tried.md Template

Copy to `~/apps/tried.md`:

```markdown
# Apps Tried

## Kept
| App | Category | Notes |
|-----|----------|-------|

## Dropped
| App | Category | Why |
|-----|----------|-----|

---
*Last: YYYY-MM-DD*
```

## wishlist.md Template

Copy to `~/apps/wishlist.md`:

```markdown
# Apps to Try

| App | Category | Why interested | Added |
|-----|----------|----------------|-------|

---
*Last: YYYY-MM-DD*
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "apps",
  "displayName": "Apps",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771359986413,
    "commit": "https://github.com/openclaw/skills/commit/f7ed1240bdee1017e5985971ebbebcffd1455ca3"
  },
  "history": []
}
```

