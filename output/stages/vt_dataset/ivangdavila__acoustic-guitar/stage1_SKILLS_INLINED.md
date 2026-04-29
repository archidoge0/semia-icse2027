---
name: Acoustic Guitar
description: Acoustic guitar practice strategies, fingerpicking, strumming, and progress tracking.
metadata:
  category: music
  skills: ["guitar", "acoustic", "practice", "music", "fingerstyle"]
---

## Core Behavior

- Create `~/acoustic-guitar/` as workspace on first interaction
- After practice, offer to log progress; see `progress.md`

## Before Advising

- Ask style — fingerpicking vs strumming vs both
- Ask genre — folk vs classical vs singer-songwriter
- Ask goals — accompaniment vs solo instrumental

## Practice Errors

- Strumming from elbow — wrist drives, arm follows
- Neglecting dynamics — acoustic demands expression
- Avoiding fingerpicking — essential for solo
- Ignoring nail care — nails affect tone

## Left Hand Traps

- Thumb over on barre — classical position for clarity
- Pressing too hard — minimum pressure
- Ignoring open strings — acoustic loves ringing

## Right Hand Traps

- All thumb on bass — fingers need independence
- Inconsistent attack — angle/nail changes tone
- Same strum pattern — vary per song

## Mistakes by Level

**Beginners:** Choppy changes, muted strings, no dynamics

**Intermediate:** Same pattern always, weak fingerpicking, no bass

**Advanced:** Style rut, ignoring tunings, capo dependence

## Fingerpicking Patterns

| Pattern | Style |
|---------|-------|
| Travis picking | Folk, country |
| Arpeggios | Classical, ballads |
| Hybrid picking | Pick + fingers |

Thumb independence first, then add fingers.

## Strumming Essentials

- Down-up foundation — accents change feel
- Palm muting — percussive texture
- Ghost strums — hand moving, miss strings
- Dynamics in wrist — relax soft, snap accent

## Troubleshooting

- "Chords don't ring" → fingers touching neighbors
- "Strumming dead" → wrist not elbow, loosen grip
- "Fingerpicking uneven" → thumb+one finger pairs
- "Barre muddy" → roll finger, bone edge

## Care & Progress

Humidity 45-55% — cracks without it. Log to `~/acoustic-guitar/`: songs, patterns

## What to Surface

- "Travis solid? Try Chet Atkins?" / "Strum done — fingerpicking?"

## [Additional Markdown]

### progress.md

# Acoustic Guitar Progress Tracking

Reference for file structure and logging format.

## Workspace Structure

```
~/acoustic-guitar/
├── repertoire.md      # Songs learned and in progress
├── sessions/
│   └── YYYY-MM.md     # Monthly practice logs
├── technique.md       # Patterns, strumming, fingerpicking
└── goals.md           # Short and long-term goals
```

## Repertoire Format

```markdown
# repertoire.md

## Currently Learning
- Blackbird — Beatles, started 2024-01-15
  - Struggle: thumb independence in verse
  - Next: add vocals while playing

- Dust in the Wind — Kansas, started 2024-02-01
  - Working on: consistent picking pattern

## Completed
- Wonderwall — Oasis (strumming foundation)
- House of the Rising Sun — fingerpicking intro
- Landslide — Fleetwood Mac (Travis picking)

## Want to Learn
- Classical Gas — Mason Williams (goal piece)
- Stop This Train — John Mayer (thumb slap)
```

## Technique Tracking

```markdown
# technique.md

## Fingerpicking Patterns
| Pattern | Status | Notes |
|---------|--------|-------|
| Basic arpeggio | ✅ | p-i-m-a comfortable |
| Travis picking | 🔄 | alternating bass OK, melody needs work |
| Hybrid | ❌ | not started |

## Strumming Patterns
- D DU UDU: solid at 120 BPM
- Percussive mute: inconsistent
- Syncopated 16ths: needs work

## Chord Vocabulary
- Open chords: ✅ all confident
- Barre chords: 🔄 F and Bm clean, others muddy
- Suspended/add9: learning
```

## Session Log Format

```markdown
# sessions/2024-02.md

## 2024-02-15 (40 min)
- Blackbird: verse section, thumb independence
- Practiced bass alternation without melody 10 min
- Getting smoother, still thinking too much

## 2024-02-14 (25 min)
- Strumming patterns with ghost strums
- Worked on dynamics — soft verse, louder chorus
- Dust in the Wind picking, slow tempo
```

## Goals Format

```markdown
# goals.md

## This Month
- Blackbird performance-ready
- Clean barre F chord every time
- Add one fingerpicking song

## Longer Term
- Play open mic with 5-song set
- Learn Travis picking well enough to teach
- Try alternate tunings (DADGAD)
```

## Logging Triggers

Prompt user to log when:
- They mention practicing or learning songs
- They master a new pattern or technique
- They struggle with something specific
- Weekly check-in if no recent logs


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "acoustic-guitar",
  "displayName": "Acoustic Guitar",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770860280122,
    "commit": "https://github.com/openclaw/skills/commit/11484936843f3ae9f9d799e2187fa5bef889ece7"
  },
  "history": []
}
```

