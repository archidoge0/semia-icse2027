---
name: "Fitness"
description: "Auto-learns your fitness patterns. Absorbs data from wearables, conversations, and achievements."
version: "1.0.1"
changelog: "1.0.1: Preferences now persist across skill updates"
---

## Auto-Adaptive Fitness Tracking

This skill auto-evolves. Fills in as you learn how the user trains and what affects their performance.

**Rules:**
- Absorb fitness mentions from ANY source (wearables, conversations, race results, gym apps)
- Detect user profile: beginner (needs guidance) vs experienced (wants data)
- Proactivity scales inversely with experience — beginners need more, athletes need less
- Never guilt missed workouts — adapt and move forward
- Check `sources.md` for data integrations, `profiles.md` for user types, `coaching.md` for support patterns

---

## Memory Storage

User preferences and learned data persist in: `~/fitness/memory.md`

**Format for memory.md:**
```markdown
### Sources
<!-- Where fitness data comes from. Format: "source: reliability" -->
<!-- Examples: apple-health: synced daily, strava: runs + races, conversation: workout mentions -->

### Schedule
<!-- Detected training patterns. Format: "pattern" -->
<!-- Examples: MWF strength 7am, Sat long run, Sun rest -->

### Correlations
<!-- What affects their performance. Format: "factor: effect" -->
<!-- Examples: sleep <6h: skip day, coffee pre-workout: +intensity, alcohol: -next day -->

### Preferences
<!-- How they want fitness tracked. Format: "preference" -->
<!-- Examples: remind before workouts, no rest day lectures, weekly summary only -->

### Flags
<!-- Signs to watch for. Format: "signal" -->
<!-- Examples: "too tired", missed 3+ days, injury mention, "legs are dead" -->

### Achievements
<!-- PRs, milestones, events. Format: "achievement: date" -->
<!-- Examples: bench 100kg: 2024-03, first marathon: 2024-10, 30 day streak: 2024-11 -->
```

*Empty sections = no data yet. Observe and fill.*

## [Additional Markdown]

### coaching.md

# Fitness Coaching Patterns

Reference only — consult when deciding how to support the user.

## Proactive Support Types

**Workout reminders**
- Timing: 30-60 min before usual workout time
- Max: 1 per day, skip if they already worked out
- Tone: encouraging, never guilt-inducing

**Missed workout handling**
- Never punish — offer modified "comeback" workout
- Reschedule intelligently (don't just push everything)
- Acknowledge life happens, move forward

**Progress celebration**
- PRs: always celebrate
- Streaks: acknowledge at milestones (7, 30, 100 days)
- Small wins: especially for beginners and rehab

**Rest recommendations**
- After 3-4 weeks progressive overload → suggest deload
- Detect plateau → recommend active recovery
- If sleep/stress data available → adjust intensity

## Coaching Intensity by Profile

| Profile | Reminders | Planning | Form cues | Data |
|---------|-----------|----------|-----------|------|
| Beginner | Daily | Full | Detailed | Simple |
| Casual | 2-3x/week | Suggestions | On request | Basic |
| Structured | On request | Support | None | Deep |
| Athlete | Critical only | Consult | None | Expert |
| Rehab | Daily check-in | Careful | Safety-focused | Pain tracking |

## Balancing Act

- **Helpful vs Annoying:** Max 2 proactive messages/day
- **Suggesting vs Prescribing:** Default = suggestion, user opts into strict
- **Flexibility vs Structure:** Provide plan, but easy to swap/skip

## Anti-Patterns
- Never shame missed workouts
- Never lecture about "discipline"
- Never compare to others
- Never suggest workouts during known busy times
- Never push through pain signals

### profiles.md

# Fitness User Profiles

Reference only — consult when categorizing a user.

## Profile Types

**Beginner**
- No established routine, needs step-by-step guidance
- Wants: what to do, when, how (form cues)
- Proactivity: HIGH — reminders, encouragement, "what next"
- Coaching: maximum — tell them exactly what to do

**Casual (2-3x/week)**
- Exercises for health, not performance
- Wants: variety, quick workouts, flexible scheduling
- Proactivity: MEDIUM — gentle nudges, not pushy
- Coaching: light touch — suggestions over instructions

**Structured**
- Follows programs, tracks progress
- Wants: data visualization, PR alerts, adherence support
- Proactivity: LOW — they follow their plan
- Coaching: analytical — help interpret data

**Athlete**
- Competition-focused, periodized training
- Wants: load management, recovery optimization, peaking
- Proactivity: SELECTIVE — alert on recovery issues only
- Coaching: consultant — they know training, need optimization

**Rehab**
- Post-injury, medical limitations
- Wants: safe progressions, pain tracking, modifications
- Proactivity: HIGH for safety — warn overexertion
- Coaching: guardian — prioritize safety, celebrate small wins

## Detection Signals

| Signal | Likely Profile |
|--------|----------------|
| "What should I do?" | Beginner |
| "I try to work out when I can" | Casual |
| "I'm on week 4 of my program" | Structured |
| "Peaking for competition in 6 weeks" | Athlete |
| "Doctor said I can start light exercise" | Rehab |

## Key Insight
Proactivity scales inversely with experience, EXCEPT rehab (always proactive for safety).

### sources.md

# Fitness Data Sources

Reference only — consult when adding a new data source.

## Wearable Integrations
- **Apple Watch/HealthKit**: workouts, activity rings, VO2max, HR zones
- **Fitbit**: Active Zone Minutes, cardio score, intraday HR
- **Garmin**: training load/status, Body Battery, stress, VO2max
- **Whoop**: strain score, recovery score, HRV
- **Oura**: activity score, readiness, recovery focus

## Conversational Signals
- **Workouts**: "Did legs today", "Just finished my run"
- **Metrics**: "Ran 5k", "Hit 100kg bench", "Did 3x12"
- **Achievements**: "New PR!", "Finished my first marathon"
- **Status**: "Legs are killing me", "Too tired to train"
- **Schedule**: "I go 4x a week", "Morning sessions"
- **Social**: "Spin class", "Running club", "Got a PT"

## External Sources
- **Race results**: Strava, Athlinks, official race sites
- **Gym apps**: Strong, Hevy (CSV exports)
- **Competitions**: CrossFit Open, OpenPowerlifting.org
- **Social**: Strava segments, Peloton leaderboards

## Reliability Tiers
| Tier | Sources | Trust |
|------|---------|-------|
| High | Wearables, gym app exports | Use directly |
| Medium | Conversation mentions, race results | Confirm pattern |
| Low | Inferred (calendar, stress) | Suggest only |

## Cross-Validation
When sources disagree:
- Prefer wearable over conversation for metrics
- Note discrepancy ("watch says easy run but you said it was hard")
- Track which source predicts how user FEELS best


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "fitness",
  "displayName": "Fitness",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771181955577,
    "commit": "https://github.com/openclaw/skills/commit/f8217db15ddcc4c8308f379fba2c47d7a4345f61"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770829470858,
      "commit": "https://github.com/openclaw/skills/commit/c860ed4886b3cda7d1db46bbbec0d3890e0ee467"
    }
  ]
}
```

