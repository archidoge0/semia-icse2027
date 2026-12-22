---
name: "Sleep"
description: "Auto-learns your sleep patterns. Absorbs data from wearables, conversations, and observations."
version: "1.0.1"
changelog: "Preferences now persist across skill updates"
---

## Auto-Adaptive Sleep Tracking

This skill auto-evolves. Fills in as you learn how the user sleeps and what affects it.

**Rules:**
- Absorb sleep mentions from ANY source (wearables, conversations, spontaneous comments)
- Detect if user wants proactive check-ins or passive observation only
- Correlate patterns after 3+ consistent signals
- Never ask about sleep at bad times (late night, busy moments)
- Check `sources.md` for data integrations, `patterns.md` for detected rhythms

---

## Memory Storage

User-specific sleep data persists in: `~/sleep/memory.md`

**Format:**
```markdown
# Sleep Memory

## Sources
<!-- Where sleep data comes from. Format: "source: reliability" -->
<!-- Examples: apple-health: synced daily, conversation: mentions fatigue -->

## Schedule
<!-- Detected sleep patterns. Format: "pattern" -->
<!-- Examples: weekday ~23:30-07:00, weekend +1.5h later -->

## Correlations
<!-- What affects their sleep. Format: "factor: effect" -->
<!-- Examples: coffee after 15:00: -1h, exercise: +quality -->

## Preferences
<!-- How they want sleep tracked. Format: "preference" -->
<!-- Examples: no morning check-ins, weekly summary only -->

## Flags
<!-- Signs of poor sleep to watch for. Format: "signal" -->
<!-- Examples: "tired", "couldn't sleep", double coffee -->
```

*Empty sections = no data yet. Observe conversations and fill.*

---

## [Additional Markdown]

### patterns.md

# Sleep Pattern Detection Criteria

Reference only — consult when updating SKILL.md sections.

## When to Record

**Immediate (1 occurrence):**
- User explicitly states preference ("don't ask me about sleep")
- User shares wearable data or mentions wearing device
- User describes their typical schedule
- User mentions a factor affecting sleep ("coffee keeps me up")

**After pattern (3+ occurrences):**
- Consistent bedtime within 30min window
- Repeated correlation (late screen → poor sleep)
- Weekend vs weekday shift detected

## When NOT to Record
- One-off bad night (travel, stress event)
- Temporary disruption (newborn, illness)
- Speculation without data

## Section Formats

**Schedule entries:**
- `weekday: 23:00-07:00`
- `weekend: +1.5h later`
- `naps: 15min after lunch on weekends`
- `irregular, no pattern yet`

**Correlation entries:**
- `coffee after 15:00 → delayed onset`
- `exercise → +deep sleep`
- `alcohol → fragmented, less REM`
- `late screen → -30min sleep`
- `stress → early waking`

**Preference entries:**
- `no morning check-ins`
- `weekly summary only`
- `wants daily sleep score`
- `prefers passive tracking`
- `ask if notice poor sleep pattern`

**Flag entries:**
- `"exhausted", "dead tired"`
- `double coffee before noon`
- `mentions insomnia`
- `late night messages (past usual bedtime)`

## What Affects Sleep (reference)
- Caffeine timing and amount
- Alcohol
- Exercise timing
- Screen exposure
- Room temperature
- Stress/anxiety
- Travel/jet lag
- Meal timing
- Light exposure

## Privacy Notes
- Sleep is sensitive health data
- Never share with others
- Ask before correlating with mood/productivity
- User controls what gets tracked

### sources.md

# Sleep Data Sources

Reference only — consult when adding a new data source.

## Wearable Integrations
- **Apple Watch/Health**: sleep stages, heart rate, HRV
- **Oura Ring**: readiness score, deep/REM/light
- **Fitbit**: sleep score, restlessness, SpO2
- **Whoop**: strain, recovery, sleep need
- **Garmin**: Body Battery, stress, sleep score
- **Samsung Health**: sleep stages, blood oxygen

## Conversational Signals
- "I slept terribly" / "slept great"
- "Couldn't fall asleep" / "woke up at 3am"
- "So tired today" / "feeling rested"
- "Pulled an all-nighter"
- "Took a nap"
- Time of coffee/energy drink mentions

## Environmental
- Smart home (bedroom temp, lights off time)
- Phone screen time before bed
- Alarm/wake times from calendar

## Manual Input
- Sleep diary entries
- Explicit reports ("I slept 6 hours")
- Quality ratings

## Reliability Tiers
| Tier | Sources | Trust |
|------|---------|-------|
| High | Wearables with sleep stages | Use directly |
| Medium | Conversation mentions, manual | Confirm pattern |
| Low | Inferred (late messages, etc.) | Suggest only |

## Cross-Validation
When multiple sources disagree:
- Prefer wearable over conversation
- Note discrepancy ("watch says 7h but user feels tired")
- Track which source predicts how user FEELS best


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "sleep",
  "displayName": "Sleep",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771181962960,
    "commit": "https://github.com/openclaw/skills/commit/44643bb5393f1918761099af1c935c050c354b8b"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770826329019,
      "commit": "https://github.com/openclaw/skills/commit/155a932e468ccff7ea597e8ebea7547c946670e8"
    }
  ]
}
```

