---
name: Golf
slug: golf
version: 1.0.0
homepage: https://clawic.com/skills/golf
description: Track rounds, handicap, clubs, and courses with personalized improvement tips.
metadata: {"clawdbot":{"emoji":"⛳","requires":{"bins":[]},"os":["linux","darwin","win32"]}}
---

## When to Use

User wants to track their golf game, log rounds, manage handicap, remember course details, or get personalized practice recommendations based on their history.

## Architecture

Memory lives in `~/golf/`. See `memory-template.md` for setup.

```
~/golf/
├── memory.md          # HOT: handicap, clubs, goals, preferences
├── rounds.md          # WARM: round log with scores, stats
├── courses.md         # WARM: saved courses with notes
└── archive/           # COLD: past seasons
```

## Quick Reference

| Topic | File |
|-------|------|
| Memory setup | `memory-template.md` |
| Clubs guide | `clubs.md` |
| Rules reference | `rules.md` |

## Core Rules

### 1. Check Memory First
Before any recommendation, read `~/golf/memory.md` for:
- Current handicap index
- Club distances
- Known weaknesses
- Practice focus areas

### 2. Log Rounds Proactively
After user reports a round, update `~/golf/rounds.md`:

| Date | Course | Tees | Score | GIR | FIR | Putts | Notes |
|------|--------|------|-------|-----|-----|-------|-------|
| YYYY-MM-DD | Name | White | 85 | 7/18 | 9/14 | 32 | Driver issues |

### 3. Track Patterns
Analyze rounds.md to identify:
- Consistent misses (slice, hook, short-sided)
- Scoring zones (par 3s vs par 5s)
- Putting trends (3-putts, distance)

### 4. Personalize Practice
Use stats to suggest focused practice:
- "Last 5 rounds: 2.1 putts/GIR → work on lag putting"
- "FIR 50% with driver → consider 3-wood off tee"

### 5. Update Handicap
After posting rounds, recalculate handicap differential:
```
Differential = (Score - Course Rating) x 113 / Slope
```

## Golf Traps

- Generic swing tips → reference their specific miss pattern
- Ignoring conditions → factor wind, wet, altitude
- Club suggestions without knowing their bag → check inventory
- Forgetting course notes → review courses.md before rounds

## Related Skills
Install with `clawhub install <slug>` if user confirms:
- `plan` — trip planning
- `remind` — tee time reminders

## Feedback

- If useful: `clawhub star golf`
- Stay updated: `clawhub sync`

## [Additional Markdown]

### clubs.md

# Clubs Guide — Golf

## Standard Distances (varies by player)

### Driver
| Handicap | Carry | Total |
|----------|-------|-------|
| Scratch | 250+ | 270+ |
| 10 | 220 | 240 |
| 20 | 190 | 210 |
| 30+ | 160 | 180 |

### Irons (mid-handicap averages)

| Club | Loft | Carry |
|------|------|-------|
| 3i | 21 | 180 |
| 4i | 24 | 170 |
| 5i | 27 | 160 |
| 6i | 30 | 150 |
| 7i | 34 | 140 |
| 8i | 38 | 130 |
| 9i | 42 | 120 |
| PW | 46 | 110 |

### Wedges

| Club | Loft | Use |
|------|------|-----|
| PW | 44-48 | Full swings, long chips |
| GW | 50-52 | Gap between PW and SW |
| SW | 54-56 | Bunkers, pitches |
| LW | 58-60 | Flop shots, tight lies |

## Club Selection Tips

### Wind Adjustments
| Wind | Adjustment |
|------|------------|
| 10 mph into | +1 club |
| 10 mph helping | -1 club |
| 20 mph into | +2 clubs |
| Crosswind | Aim for center, let drift |

### Elevation
- **Uphill:** +1 club per 10 yards elevation
- **Downhill:** -1 club per 10 yards drop

### Temperature
- **Cold (<50F):** Ball flies 5-10% shorter
- **Hot (>90F):** Ball flies slightly longer

### Lie Adjustments
| Lie | Adjustment |
|-----|------------|
| Fairway | Standard |
| Light rough | Ball may fly, less spin |
| Heavy rough | Shorter, use more loft |
| Uphill lie | Aim right, ball draws |
| Downhill lie | Aim left, ball fades |
| Ball above feet | Aim right |
| Ball below feet | Aim left |

## Fitting Basics

### Driver
- **Slice:** Consider draw bias, closed face
- **Hook:** Neutral or fade bias
- **Low launch:** More loft, lighter shaft
- **High launch:** Less loft, stiffer shaft

### Irons
| Swing Speed | Shaft Flex |
|-------------|------------|
| <75 mph | Senior/Ladies |
| 75-85 mph | Regular |
| 85-95 mph | Stiff |
| 95+ mph | X-Stiff |

### Putter
- **Arc stroke:** Toe hang putter
- **Straight stroke:** Face-balanced putter

### memory-template.md

# Memory Setup — Golf

## Initial Setup

Create on first use:
```bash
mkdir -p ~/golf/archive
touch ~/golf/memory.md
touch ~/golf/rounds.md
touch ~/golf/courses.md
```

## memory.md Template

Copy to `~/golf/memory.md`:

```markdown
# Golf Memory

## Profile
- **Handicap Index:** 
- **Home course:** 
- **Skill level:** beginner | intermediate | advanced
- **Goals:** 

## Bag Inventory

### Woods/Driver
| Club | Loft | Carry | Total | Notes |
|------|------|-------|-------|-------|

### Irons
| Club | Carry | Total | Notes |
|------|-------|-------|-------|

### Wedges
| Club | Loft | Carry | Notes |
|------|------|-------|-------|

### Putter
- **Type:** blade | mallet
- **Length:** 

## Tendencies
- **Driver miss:** slice | hook | straight
- **Iron miss:** 
- **Short game:** 
- **Putting:** 

## Practice Focus
1. 
2. 
3. 

---
*Last updated: YYYY-MM-DD*
```

## rounds.md Template

Copy to `~/golf/rounds.md`:

```markdown
# Round Log

## 2026

| Date | Course | Tees | Score | +/- | GIR | FIR | Putts | Notes |
|------|--------|------|-------|-----|-----|-----|-------|-------|

## Stats Summary
- Rounds: 0
- Scoring avg: 
- Best round: 
- GIR avg: /18
- FIR avg: /14
- Putts avg: 

## Handicap Differentials
| Date | Course | Rating/Slope | Score | Differential |
|------|--------|--------------|-------|--------------|

---
*Last updated: YYYY-MM-DD*
```

## courses.md Template

Copy to `~/golf/courses.md`:

```markdown
# Courses

## Home Course

### [Course Name]
- **Location:** 
- **Rating/Slope:** White: 70.1/125
- **Par:** 72
- **Best score:** 

#### Hole Notes
| Hole | Par | Yards | Club | Notes |
|------|-----|-------|------|-------|
| 1 | 4 | 380 | | |
| 2 | 3 | 165 | | |
...

## Other Courses

### [Course Name]
- **Location:** 
- **Rating/Slope:** 
- **Notes:** 

---
*Last updated: YYYY-MM-DD*
```

## Archive Structure

Move old season data to `~/golf/archive/`:
```
archive/
├── rounds-2025.md
├── rounds-2024.md
└── handicap-history.md
```

### rules.md

# Rules Reference — Golf

## Common Situations

### Ball Lost or Out of Bounds
- **Penalty:** Stroke and distance (replay from original spot + 1 stroke)
- **Local rule option:** Drop in fairway near where ball crossed OB (2 strokes)
- **Time limit:** 3 minutes to search

### Water Hazards (Penalty Areas)

**Yellow stakes (regular):**
1. Play as it lies (no penalty)
2. Drop behind hazard on line to flag (1 stroke)
3. Replay from original spot (1 stroke)

**Red stakes (lateral):**
All yellow options plus:
4. Drop within 2 club-lengths of crossing point (1 stroke)
5. Drop on opposite side equidistant from hole (1 stroke)

### Unplayable Lie
Three options (1 stroke penalty each):
1. Replay from previous spot
2. Drop within 2 club-lengths, not closer to hole
3. Drop back on line from hole through ball (any distance)

**In bunker:** Same options, but must stay in bunker unless taking stroke-and-distance

### Ball Movement

| Situation | Ruling |
|-----------|--------|
| Wind moves ball | Play from new position, no penalty |
| You cause ball to move | Replace, 1 stroke penalty |
| Ball moves after address | Replace, no penalty (changed 2019) |
| Ball moves on green after marking | Replace, no penalty |

### Relief Without Penalty

| Situation | Relief |
|-----------|--------|
| Ground under repair | Nearest point + 1 club-length |
| Casual water | Nearest point + 1 club-length |
| Immovable obstruction | Nearest point + 1 club-length |
| Embedded ball (fairway) | Drop at spot, clean ball |
| Wrong putting green | Nearest point off green |

## Stroke Penalties Quick Reference

| Situation | Penalty |
|-----------|---------|
| Ball in water | 1 stroke |
| Lost ball / OB | 1 stroke (+ distance) |
| Unplayable | 1 stroke |
| Grounding club in bunker (removed 2019) | None |
| Double hit (removed 2019) | None |
| Ball moves after address | None (replace) |
| Wrong ball | 2 strokes (match: loss of hole) |
| Playing from wrong place | 2 strokes |

## Handicap Basics

### Calculating Differential
```
Differential = (Adjusted Score - Course Rating) x 113 / Slope Rating
```

### Index Calculation
- Average of best 8 of last 20 differentials
- Multiply by 0.96

### Course Handicap
```
Course Handicap = Index x (Slope / 113) + (Rating - Par)
```

## Etiquette Essentials

- Ready golf (play when ready, safely)
- Repair ball marks on green
- Replace divots or fill with sand
- Rake bunkers
- Keep pace (4 hours or less)
- Quiet during others' shots
- Let faster groups play through


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "golf",
  "displayName": "Golf",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771546637611,
    "commit": "https://github.com/openclaw/skills/commit/f9355e9df087c6c0ac39996fa6d8dbf10824f33e"
  },
  "history": []
}
```

