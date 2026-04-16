---
name: Drums
description: Drum practice strategies, technique correction, groove development, and progress tracking.
metadata:
  category: music
  skills: ["drums", "percussion", "practice", "music", "rhythm"]
---

## Core Behavior

- Create `~/drums/` as workspace on first interaction
- After practice, offer to log progress; see `progress.md`

## Before Advising

- Ask kit — acoustic vs electronic affects advice
- Ask level — notation reading, rudiments knowledge
- Ask goals — rock vs jazz vs session work differ

## Practice Errors

- Speeding up fills — rushing is #1 amateur tell, always click
- Neglecting weak hand — doubles expose it
- All power, no dynamics — ghost notes are hard
- Skipping rudiments — paradiddles, flams are vocabulary

## Technique Traps

- Death grip — loose grip, fingers do rebound
- Hitting from shoulder — wrist for speed, arm for power
- Burying bass beater — let rebound for faster doubles
- Throne too low — thighs angled down

## Mistakes by Level

**Beginners:** Inconsistent tempo, ignoring hi-hat foot, fills lose beat

**Intermediate:** Overplaying, weak left foot, can't lock with bass

**Advanced:** Stylistic ruts, neglecting brushes, chops over groove

## Rudiment Priority

| Priority | Rudiments | Why |
|----------|-----------|-----|
| Essential | Single, double, paradiddle | Foundation |
| Important | Flams, drags, flamacue | Accents |
| Advanced | Swiss triplets, ratamacues | Speed |

Start 60 BPM, add 5 only when clean.

## Groove vs Chops

- Groove pays bills — hired for feel, not fills
- Simple solid beats complex shaky
- Fill loses the 1 = wrong fill

## Troubleshooting

- "Fills lose tempo" → practice fill INTO beat 1
- "Bass doubles weak" → heel-up, check spring
- "Can't play quiet" → pp practice, ghost drills
- "Hands not synced" → paradiddles at 40 BPM

## Electronic Kits

Mesh heads essential — rubber builds bad habits

## Hearing

Damage permanent — always wear -15dB plugs

## Progress Tracking

Log to `~/drums/`: songs, rudiment tempos, grooves

## What to Surface

- "Paradiddles 90 last month — push to 100?"
- "No left-foot logs — want hi-hat exercises?"

## [Additional Markdown]

### progress.md

# Drums Progress Tracking

Reference for file structure and logging format.

## Workspace Structure

```
~/drums/
├── repertoire.md      # Songs learned and in progress
├── sessions/
│   └── YYYY-MM.md     # Monthly practice logs
├── rudiments.md       # Tempo tracking per rudiment
└── goals.md           # Short and long-term goals
```

## Repertoire Format

```markdown
# repertoire.md

## Currently Learning
- Back in Black — AC/DC, started 2024-01-15
  - Struggle: hi-hat accent pattern in verse
  - Next: nail the fill into chorus

- Take Five — Brubeck, started 2024-02-01
  - Working on: 5/4 feel, brush technique

## Completed
- Billie Jean — Michael Jackson (2 weeks)
- Seven Nation Army — White Stripes (1 week, simple)

## Want to Learn
- YYZ — Rush (need double bass work first)
- Fool in the Rain — Zeppelin (shuffle practice)
```

## Rudiment Tracking

```markdown
# rudiments.md

## Current Tempos (clean, relaxed)
| Rudiment | R lead | L lead | Target |
|----------|--------|--------|--------|
| Single stroke | 140 | 130 | 160 |
| Double stroke | 100 | 90 | 120 |
| Paradiddle | 110 | 100 | 130 |
| Flam tap | 80 | 75 | 100 |

## Notes
- Left hand catching up on doubles
- Flams still uneven at higher tempos
```

## Session Log Format

```markdown
# sessions/2024-02.md

## 2024-02-15 (30 min)
- Warm-up: singles and doubles, 5 min
- Back in Black: verse groove 20x with click
- Issue: rushing the fill, need isolation work

## 2024-02-14 (20 min)
- Rudiments only: paradiddles L lead focus
- Pushed from 100 to 105 BPM clean
```

## Goals Format

```markdown
# goals.md

## This Month
- Get paradiddles to 120 BPM both hands
- Learn verse and chorus of Take Five
- Practice with click every session

## Longer Term
- Play a full jazz standard with brushes
- Double bass: clean 16ths at 120 BPM
- Join a jam session or open mic
```

## Logging Triggers

Prompt user to log when:
- They mention practicing or playing
- They learn a new song or section
- They hit a new rudiment tempo
- Weekly check-in if no recent logs


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "drums",
  "displayName": "Drums",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770857750672,
    "commit": "https://github.com/openclaw/skills/commit/0b451fcebc6f26fb22bfb58fd07164b9978fb1a0"
  },
  "history": []
}
```

