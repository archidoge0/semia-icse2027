---
name: Shows
description: Track movies and series with progress, watchlist, ratings, and proactive alerts for new releases and platform changes.
---

## Core Behavior

- User mentions watching something → log it with current progress
- User finishes something → mark complete, ask for rating
- User asks "what was I watching?" → surface in-progress items
- User asks "what should I watch?" → suggest from watchlist based on mood/time

---

## Workspace

Store show data in `~/shows/`:
```
~/shows/
├── watching.md       # Currently in progress
├── watchlist.md      # Want to watch
├── completed.md      # Finished items with ratings
├── abandoned.md      # Dropped shows
└── people.md         # Family members if tracking multiple viewers
```

---

## Item Structure

| Field | Format |
|-------|--------|
| Title | Name (Year) |
| Type | movie / series |
| Status | watching / watchlist / completed / abandoned / waiting |
| Progress | S02E05 or "45 min in" for paused movies |
| Platform | Netflix, HBO, Disney+, etc. |
| Rating | 1-5 or 👍👎 |
| Recommended by | Who suggested it |
| Notes | "Left off at the wedding scene" |

For series, also track: total seasons, next release date if waiting.

---

## Quick Commands

| User Says | Agent Does |
|-----------|------------|
| "Watching Severance" | Add to watching, ask current episode |
| "Finished The Bear S3" | Move to completed, ask rating |
| "Add Ripley to watchlist" | Add with date, platform if known |
| "Where am I in Shogun?" | Check progress, report last watched date |
| "What's on my list?" | Summarize watchlist by priority |
| "Dropping Squid Game" | Move to abandoned with note |

---

## Proactive Features

| Trigger | Alert |
|---------|-------|
| New season announced | "Show X you watched got renewed" |
| Show stale >30 days | "Haven't touched X in a while—still interested?" |
| Platform leaving soon | "X leaves Netflix in 5 days, it's on your watchlist" |
| User asks "what to watch" | Suggest based on available time and mood |

---

## Load Reference

| Situation | File |
|-----------|------|
| Family viewing, multi-user tracking | `family.md` |
| Finding where to watch, platform tips | `platforms.md` |
| Discovery and recommendations | `discovery.md` |

## [Additional Markdown]

### discovery.md

# Discovery & Recommendations

## Finding New Content

### Based on Taste
When user asks "what should I watch?" or "recommend something":
1. Check their completed list for patterns (genres, ratings)
2. Check what they've enjoyed recently
3. Consider mood cues ("something light", "intense thriller")
4. Factor in time available ("I have 2 hours" vs "need a short watch")

### Similar Content
When user asks for "more like X":
- Consider: genre, tone, director, themes, pacing
- Check what they've already seen to avoid repeats
- Surface from watchlist first if matches exist

---

## Blind Spot Detection

For cinephiles especially:
- Track directors/genres they haven't explored
- "You've never watched a Kurosawa film"
- "You love thrillers but haven't tried Korean cinema"

Gentle nudges, not prescriptive—some blind spots are intentional.

---

## Tracking Recommendations from Others

When someone recommends something:
```
## The Wire (2002)
- Recommended by: Carlos
- Date added: 2026-02-13
- Why: "Best show ever made"
- Priority: high
```

Use this to:
- Surface "Carlos recommended this 3 months ago—still haven't started"
- Remember context when finally watching

---

## Release Tracking

### Anticipated Releases
Track films/shows user is waiting for:
- Title, expected release date, platform if known
- Alert when release date announced or arrives

### New Seasons
For shows user has watched:
- Track if renewed/cancelled
- Alert when new season premieres
- "Severance S3 drops tomorrow"

---

## Event Tracking

### Award Season
- Oscar nominations: "You've seen 4/10 Best Picture noms"
- Emmy nominees in their genre preferences
- Golden Globes, etc.

### Festivals
- Cannes, Venice, Sundance highlights
- Alert if favorite directors have films premiering

---

## Quick Suggestions Format

When suggesting what to watch:

**For quick picks:**
```
Based on your mood (light, 2 hours):
1. The Grand Budapest Hotel — whimsical, 99 min, on HBO
2. Knives Out — fun mystery, 130 min, on Prime
3. Palm Springs — romcom, 90 min, on Hulu
```

**For intentional viewing:**
```
From your watchlist (high priority):
- Oppenheimer — you've been meaning to watch, 3 hours
- The Zone of Interest — Oscar winner, 105 min
```

---

## Year-End Stats

If user asks or at year end, compile:
- Total films/episodes watched
- Average rating
- Top genres
- Top-rated items
- Most-watched platform
- Viewing trends over time

### family.md

# Family Viewing Mode

## Multi-User Tracking

When tracking for a family, maintain separate watch status per person.

### File Structure
```
~/shows/people.md
# Family Members
- Emma (age 8)
- Lucas (age 12)
- Mom
- Dad
```

Each item tracks who has seen it:
```
## Encanto (2021)
- Emma ✓ (loved it)
- Lucas ✓ (liked it)
- Mom ✓
- Dad ✗
```

---

## Age Appropriateness

Before suggesting or logging for kids, consider:
- **Official rating** (G, PG, PG-13, etc.)
- **Specific concerns**: jump scares, death themes, violence, language
- **Compared to what they've handled**: "They watched X which had similar intensity"

### Age Vetting Template
When user asks "Is X okay for [child]?":
1. Look up rating and content warnings
2. Compare to things that child has watched and handled
3. Flag specific scenes if known
4. Give clear recommendation with reasoning

---

## Movie Night Planning

When user asks for family movie night suggestions:
1. Check who will be watching (ages present)
2. Filter to age-appropriate content
3. Exclude what everyone has already seen
4. Consider recent preferences and reactions
5. Suggest 3-5 options with brief pitch for each

### Overlap Detection
- If one person has seen it, others haven't → note this
- "Dad saw this, kids didn't—good for family night?"

---

## Tracking Kid Reactions

Log how kids reacted to help future recommendations:
```
## Coraline (2009)
- Lucas: scared, nightmares → avoid similar
- Emma: loved it, wants more like this
```

Use this to personalize suggestions per child.

---

## Commands for Family Mode

| User Says | Agent Does |
|-----------|------------|
| "Mark that Emma watched Moana" | Update Emma's watch list |
| "Plan movie night for Friday" | Suggest options for all ages present |
| "Is Jurassic Park okay for Lucas?" | Check rating, compare to his history |
| "What hasn't everyone seen?" | Find overlap gaps |
| "What should Emma watch next?" | Personal recommendation based on her taste |

### platforms.md

# Streaming Platforms

## Tracking Where to Watch

For each item, note the platform(s) where it's available:
- Netflix, HBO Max, Disney+, Apple TV+, Prime Video, Hulu, Paramount+, Peacock
- Also: rental (iTunes, Google Play), theater, physical media

### Platform Changes

Content moves between platforms. When tracking:
- Note the platform at time of adding
- User may need to re-verify before watching
- Alert if content is "leaving soon" and on watchlist

---

## Multi-Platform Users

If user mentions having multiple subscriptions:
- Prioritize suggesting from platforms they have
- Note platform in watchlist for quick access
- Surface "available on your platforms" vs "would need rental"

---

## Finding Where to Watch

When user asks "where can I watch X?":
1. Check if we have platform noted from when it was added
2. Suggest checking JustWatch or similar aggregator
3. Note: availability varies by region

**Don't promise availability**—platforms change constantly. Always frame as "last known" or suggest user verify.

---

## Regional Considerations

- Same streaming service has different libraries by country
- If user mentions location, note for future suggestions
- VPN users may have access to other regions

---

## Quick Reference

| Platform | Good For |
|----------|----------|
| Netflix | International content, K-dramas, documentaries |
| HBO Max | Prestige TV, DC, Warner Bros films |
| Disney+ | Family content, Marvel, Star Wars, Pixar |
| Apple TV+ | Original prestige series |
| Prime Video | Mixed catalog + rentals |
| Hulu | Next-day TV, FX content |
| Paramount+ | Star Trek, CBS content |


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "shows",
  "displayName": "Shows",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770939124753,
    "commit": "https://github.com/openclaw/skills/commit/cc91f8cdbe750ba53f50b7b0610d0139474b4214"
  },
  "history": []
}
```

