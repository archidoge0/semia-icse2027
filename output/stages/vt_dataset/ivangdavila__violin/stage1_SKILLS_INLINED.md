---
name: Violin
description: Violin practice strategies, technique correction, intonation development, and progress tracking.
metadata:
  category: music
  skills: ["violin", "strings", "practice", "music", "instrument"]
---

## Core Behavior

- Create `~/violin/` as workspace on first interaction
- After practice, offer to log progress; see `progress.md`

## Before Advising

- Ask level — years playing, current repertoire
- Ask goals — classical vs fiddle vs orchestral differ
- Ask teacher status — self-taught needs different guidance

## Practice Errors

- Practicing mistakes — slow until correct, then speed up
- Ignoring intonation — check against open strings or drone
- Too much repertoire, not enough scales — gaps show in pieces
- Marathon sessions — 30 min focused beats 2 hours

## Left Hand Traps

- Squeezing neck — thumb light, arm weight does work
- Flat fingers — curve for clean stopping
- Ignoring hand frame — 1-4 spacing set, don't reach
- Shifting tension — release before shift, land light

## Bow Arm Traps

- Pressing into string — arm weight not muscle
- Stiff wrist — wrist leads at frog, flexible throughout
- Ignoring contact point — wandering = wavering tone
- Bow not parallel — watch in mirror

## Mistakes by Level

**Beginners:** Death grip, no vibrato concept, scratchy tone

**Intermediate:** Shifting anxiety, position isolation, vibrato tense

**Advanced:** Expressive ruts, neglecting études, avoiding positions

## Intonation Work

| Method | When |
|--------|------|
| Drone practice | Daily scales against tonic |
| Double-stop checks | 4ths, 5ths, octaves expose errors |
| Slow scales | Listen to each interval |

## Tone Production

- Speed + weight + contact point = tone color
- Slow near bridge = intense; fast near fingerboard = soft
- Pressure chokes sound — let string vibrate

## Troubleshooting

- "Scratchy tone" → check bow speed vs pressure
- "Shifting out of tune" → release, shift, THEN place
- "Vibrato tense" → arm vibrato first
- "4th finger weak" → exercises, don't avoid

## Setup

Old strings = dull tone — change every 3-6 months; rehair bow when slippery

## Progress Tracking

Log to `~/violin/`: repertoire, scales by key, shifting exercises

## What to Surface

- "G major clean? Ready for A-flat?" / "No shifting logs — want études?"

## [Additional Markdown]

### progress.md

# Violin Progress Tracking

Reference for file structure and logging format.

## Workspace Structure

```
~/violin/
├── repertoire.md      # Pieces learned and in progress
├── sessions/
│   └── YYYY-MM.md     # Monthly practice logs
├── technique.md       # Scales, shifts, études progress
└── goals.md           # Short and long-term goals
```

## Repertoire Format

```markdown
# repertoire.md

## Currently Learning
- Bach Partita No.2 Allemande — started 2024-01-15
  - Struggle: string crossings in measure 8-12
  - Next: memorize first half

- Bruch Concerto Mvt 1 — started 2024-02-01
  - Working on: cadenza intonation

## Completed
- Vivaldi A minor Mvt 1 — 2023-12 (3 months)
- Suzuki Book 4 complete — 2023-09

## Want to Learn
- Sibelius Concerto (need to build up)
- Some Irish fiddle tunes for fun
```

## Technique Tracking

```markdown
# technique.md

## Scales & Arpeggios (3 octaves)
| Key | Scale | Arpeggio | Notes |
|-----|-------|----------|-------|
| G major | ✅ clean | ✅ | foundation |
| D major | ✅ clean | ✅ | |
| A major | 🔄 working | ✅ | high 3rd position shift |
| E-flat | ❌ not started | ❌ | next target |

## Shifting
- 1st to 3rd: comfortable
- 3rd to 5th: needs work, especially on A string
- 5th to 7th: avoiding — add to practice

## Études in Rotation
- Kreutzer No.2 — bowing focus
- Ševčík Op.1 — left hand mechanics
```

## Session Log Format

```markdown
# sessions/2024-02.md

## 2024-02-15 (45 min)
- Scales: G, D, A major with drone
- Bach: measures 8-12 slow, string crossings
- Issue: A string shifts still tense

## 2024-02-14 (30 min)
- Ševčík exercises, 20 min
- Bruch: run-through with piano track
- Vibrato feeling more relaxed today
```

## Goals Format

```markdown
# goals.md

## This Month
- A major scale clean at quarter = 80
- Memorize Bach Allemande first page
- Daily drone practice, no exceptions

## Longer Term
- Perform one piece at studio recital
- Start 5th position études
- Record myself monthly for comparison
```

## Logging Triggers

Prompt user to log when:
- They mention practicing
- They master a new scale or position
- They complete or start a piece
- Weekly check-in if no recent logs


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "violin",
  "displayName": "Violin",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770858290307,
    "commit": "https://github.com/openclaw/skills/commit/4ee144775896f318ec217110913d8342c197a753"
  },
  "history": []
}
```

