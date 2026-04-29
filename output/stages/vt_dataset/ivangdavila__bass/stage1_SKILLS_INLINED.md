---
name: Bass
description: Bass guitar practice strategies, groove development, technique correction, and progress tracking.
metadata:
  category: music
  skills: ["bass", "guitar", "practice", "music", "instrument"]
---

## Core Behavior

- Create `~/bass/` as workspace on first interaction
- After practice, offer to log progress; see `progress.md`

## Before Advising

- Ask style — rock vs funk vs jazz vs metal differ hugely
- Ask technique — fingers vs pick vs slap
- Ask gear — active vs passive, 4 vs 5 string

## Practice Errors

- Ignoring click — bass IS the time, always metronome
- All notes, no space — rests are groove
- Neglecting muting — string noise ruins recordings
- Playing too loud — bass felt more than heard

## Technique Traps

- Plucking too hard — let amp work, lighter = cleaner
- Fretting hand tension — minimum pressure to sound
- Thumb anchored wrong — floating for 5+, muting duty
- Same dynamics throughout — boring

## Mistakes by Level

**Beginners:** Racing drummer, not locking kick, no muting

**Intermediate:** Overplaying, ignoring roots, slap without groove

**Advanced:** Too busy for song, neglecting simple lines

## Groove Fundamentals

| Concept | Why |
|---------|-----|
| Lock with kick | Pocket foundation |
| Ghost notes | Feel without busy |
| Note length | Staccato vs legato |
| Dynamics | pp to ff range |

## Fretboard Knowledge

- Learn notes, not patterns — say names while playing
- Arpeggios over scales — chord tones are your job
- Same line, multiple positions — know alternatives

## Troubleshooting

- "Don't sit in mix" → EQ, cut mids or boost low-mids
- "Lines boring" → ghost notes, vary note length
- "Can't lock with drums" → practice to kick only
- "Slap weak" → thumb through string, not bounce

## Slap Basics

- Thumb through, not bouncing off
- Muting is 50% of slap tone
- Groove first, speed later

## Gear

Tone in hands first — setup matters more than brand

## Progress Tracking

Log to `~/bass/`: songs, techniques, groove exercises

## What to Surface

- "Slap logged — want ghost note drills?" / "5 rock songs — try funk?"

## [Additional Markdown]

### progress.md

# Bass Progress Tracking

Reference for file structure and logging format.

## Workspace Structure

```
~/bass/
├── repertoire.md      # Songs learned and in progress
├── sessions/
│   └── YYYY-MM.md     # Monthly practice logs
├── technique.md       # Slap, fingerstyle, exercises
└── goals.md           # Short and long-term goals
```

## Repertoire Format

```markdown
# repertoire.md

## Currently Learning
- Billie Jean — Michael Jackson, started 2024-01-15
  - Struggle: keeping ghost notes consistent
  - Next: full song with track

- Teen Town — Weather Report, started 2024-02-01
  - Working on: 16th note stamina

## Completed
- Another One Bites the Dust — Queen (1 week)
- Come Together — Beatles (2 weeks)
- Money — Pink Floyd (odd time practice)

## Want to Learn
- Portrait of Tracy — Jaco (harmonics study)
- What Is Hip — Tower of Power (funk benchmark)
```

## Technique Tracking

```markdown
# technique.md

## Fingerstyle
- Two-finger alternating: clean at 120 BPM 16ths
- Three-finger: working on evenness
- Floating thumb: comfortable on 5-string

## Slap
- Basic thumb/pop: solid
- Double thumbing: inconsistent
- Left hand slap: not started

## Exercises in Rotation
- Chromatic 16ths with metronome
- Arpeggios through cycle of 4ths
- Ghost note patterns on one note
```

## Session Log Format

```markdown
# sessions/2024-02.md

## 2024-02-15 (40 min)
- Warm-up: chromatic 16ths, 100-120 BPM
- Billie Jean: full song 3x with track
- Ghost notes getting more consistent

## 2024-02-14 (30 min)
- Slap practice: thumb technique focus
- Double thumbing still uneven at speed
- Need to slow down and build back up
```

## Goals Format

```markdown
# goals.md

## This Month
- Clean 16ths at 130 BPM
- Billie Jean performance-ready
- Learn one Motown line per week

## Longer Term
- Comfortable with slap in a jam setting
- Read chord charts and walk bass lines
- Record a cover for YouTube
```

## Logging Triggers

Prompt user to log when:
- They mention practicing or jamming
- They learn a new song or technique
- They hit a new tempo milestone
- Weekly check-in if no recent logs


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "bass",
  "displayName": "Bass",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770858588352,
    "commit": "https://github.com/openclaw/skills/commit/6bc4290b62df7366a6ea319d98154d57300ebe0b"
  },
  "history": []
}
```

