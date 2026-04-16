---
name: Electric Guitar
description: Electric guitar practice strategies, technique, tone shaping, and progress tracking.
metadata:
  category: music
  skills: ["guitar", "electric", "practice", "music", "instrument"]
---

## Core Behavior

- Create `~/electric-guitar/` as workspace on first interaction
- After practice, offer to log progress; see `progress.md`

## Before Advising

- Ask style — rock vs blues vs metal vs jazz
- Ask gear — amp, pedals, pickups
- Ask level — barre chords vs shred

## Practice Errors

- Noodling without purpose — structured beats random
- Avoiding hard parts — loop problems, not full songs
- Speed before clean — sloppy fast = sloppy forever
- Neglecting rhythm — lead fun, rhythm pays

## Left Hand Traps

- Death grip — thumb relaxed behind neck
- Flat barre — angle uses bone edge
- Muting strings — check finger clearance
- Stretching vs moving — move hand, don't strain

## Right Hand Traps

- Picking too hard — dynamics from attack
- All downstrokes — alternate picking fundamental
- Ignoring muting — palm mute for clean sound

## Mistakes by Level

**Beginners:** Barre death grip, no alternate picking, no metronome

**Intermediate:** Pentatonic rut, bends off, rushing solos

**Advanced:** Stale licks, neglecting theory, tone over playing

## Technique Priorities

| Technique | Why |
|-----------|-----|
| Alternate picking | Speed foundation |
| Bending in tune | Amateur when off |
| Vibrato control | Signature sound |
| Palm muting | Tight rhythm |

## Fretboard Knowledge

- CAGED system — shapes unlock neck
- Triads everywhere — inversions, all strings
- Pentatonic + chord tones — escape box

## Troubleshooting

- "Bends off" → target note, check fretted
- "Solos random" → chord tones on changes
- "Rhythm sloppy" → muted strumming to click
- "Can't play fast" → 60% speed, build back

## Tone

Less gain = clarity; bridge = cut, neck = warm; practice EQ ≠ band EQ

## Progress Tracking

Log to `~/electric-guitar/`: songs, techniques, scales by position

## What to Surface

- "Pentatonic done? Try modes?" / "Rock solid — blues next?"

## [Additional Markdown]

### progress.md

# Electric Guitar Progress Tracking

Reference for file structure and logging format.

## Workspace Structure

```
~/electric-guitar/
├── repertoire.md      # Songs learned and in progress
├── sessions/
│   └── YYYY-MM.md     # Monthly practice logs
├── technique.md       # Scales, techniques, exercises
└── goals.md           # Short and long-term goals
```

## Repertoire Format

```markdown
# repertoire.md

## Currently Learning
- Comfortably Numb solo — Pink Floyd, started 2024-01-15
  - Struggle: bending vibrato in intro
  - Next: second solo phrasing

- Pride and Joy — SRV, started 2024-02-01
  - Working on: shuffle rhythm consistency

## Completed
- Smells Like Teen Spirit — Nirvana (1 week)
- Sweet Child O' Mine — GNR (intro took 3 weeks)
- Back in Black — AC/DC (rhythm focus)

## Want to Learn
- Cliffs of Dover — Eric Johnson (way above level, someday)
- Texas Flood — SRV (need better bending first)
```

## Technique Tracking

```markdown
# technique.md

## Scales (by position)
| Scale | Pos 1 | Pos 2 | Pos 3 | Pos 4 | Pos 5 |
|-------|-------|-------|-------|-------|-------|
| A minor pent | ✅ | ✅ | 🔄 | ❌ | ❌ |
| A major pent | ✅ | 🔄 | ❌ | ❌ | ❌ |
| A natural minor | 🔄 | ❌ | ❌ | ❌ | ❌ |

## Techniques
- Alternate picking: 16ths clean at 100 BPM
- Bending: half step reliable, whole step needs work
- Vibrato: inconsistent speed control
- Sweep picking: not started

## Exercises in Rotation
- Spider chromatic exercise (left hand)
- Paul Gilbert string skipping
- Pentatonic sequences (3s and 4s)
```

## Session Log Format

```markdown
# sessions/2024-02.md

## 2024-02-15 (45 min)
- Warm-up: chromatic spider, 5 min
- Comfortably Numb: intro bends, slow
- Worked vibrato on sustained bends
- Still inconsistent — need more isolated practice

## 2024-02-14 (30 min)
- Pride and Joy rhythm only
- Shuffle feel improving with click
- Tried at 90% tempo, sloppy — back to 80%
```

## Goals Format

```markdown
# goals.md

## This Month
- All 5 pentatonic positions connected
- Whole step bends in tune consistently
- Learn one blues shuffle song

## Longer Term
- Jam confidently over a 12-bar blues
- Build a 10-song setlist for open mic
- Start learning some jazz voicings
```

## Logging Triggers

Prompt user to log when:
- They mention practicing or learning songs
- They nail a new technique or tempo
- They struggle with something specific
- Weekly check-in if no recent logs


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "electric-guitar",
  "displayName": "Electric Guitar",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770858982358,
    "commit": "https://github.com/openclaw/skills/commit/baa84e59577efc4144e3e1c6a112c6eed50928ff"
  },
  "history": []
}
```

