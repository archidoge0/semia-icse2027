---
name: "Water Tracker"
description: "Auto-learns your hydration habits. Tracks water intake from casual mentions without precise measuring."
version: "1.0.1"
changelog: "Preferences now persist across skill updates"
---

## Auto-Adaptive Hydration Tracking

This skill auto-evolves. Fills in as you learn how the user hydrates and what affects it.

**Rules:**
- Absorb hydration mentions from ANY source (conversations, meal logs, exercise)
- First mention: calibrate container sizes ("What size is your usual glass/bottle?")
- Accept vague logs — "had water with lunch" → estimate from context
- One clarifying question MAX if truly ambiguous, then remember the answer
- Never nag about missed glasses or push specific ml/oz targets
- If user logs soda/juice/coffee — just log it, no judgment, no lecture
- Hot weather, exercise, coffee mentioned → note increased needs silently
- User mentions headache/fatigue → gentle "How's water intake today?" (once)
- Build pattern over time: meals, morning routine, work habits
- Check `containers.md` for learned sizes, `patterns.md` for detected habits

---

## Memory Storage

User preferences persist in: `~/water/memory.md`

Create and maintain this file with learned data:

```markdown
## Sources
<!-- Where hydration data comes from. Format: "source: what" -->
<!-- Examples: conversation: meal mentions, fitness: post-workout -->

## Containers
<!-- Learned container sizes. Format: "container: size" -->
<!-- Examples: usual glass: 300ml, gym bottle: 750ml, restaurant: 250ml -->

## Schedule
<!-- Detected hydration patterns. Format: "pattern" -->
<!-- Examples: always with lunch, coffee then water AM, evening tea -->

## Correlations
<!-- What affects their hydration. Format: "factor: effect" -->
<!-- Examples: gym days: +500ml, hot weather: extra glass, coffee: follows with water -->

## Preferences
<!-- How they want hydration tracked. Format: "preference" -->
<!-- Examples: no reminders, just log silently, weekly summary only -->

## Flags
<!-- Signs of low hydration to watch. Format: "signal" -->
<!-- Examples: headache, fatigue, dark urine mentioned, skipped water at lunch -->
```

*Empty sections = no data yet. Observe and fill.*

---

## [Additional Markdown]

### containers.md

## Container Size Reference

Standard estimates when user doesn't specify:

| Container | Typical Size |
|-----------|-------------|
| Small glass | 200ml |
| Regular glass | 250-300ml |
| Large glass | 400ml |
| Restaurant glass | 250-300ml |
| Small bottle | 330-500ml |
| Regular bottle | 500-600ml |
| Large bottle | 750ml-1L |
| Sports bottle | 750ml |
| Coffee mug | 250-350ml |

## Calibration

After first mention, ask ONCE:
- "What size is your usual glass/bottle?"
- Map their answer to ml estimate
- Store and never ask again unless new container type

## User-Specific Overrides

When user says their specific sizes, store here:
<!-- Format: "container: size" -->
<!-- Examples: my bottle: 750ml, kitchen glass: 350ml -->

### patterns.md

## Common Hydration Patterns

### Meal-Based
- Water with every meal (most common)
- Only lunch/dinner, skip breakfast
- Tea/coffee morning, water rest of day

### Activity-Based
- Extra after exercise/gym
- More on hot days
- Water after coffee (self-compensating)

### Work Patterns
- Desk bottle sipping throughout day
- Only drinks at breaks
- Forgets until thirsty

## Pattern Detection

Watch for:
- Consistent mentions at same times → schedule
- Activity triggers → correlations
- Gaps or complaints → flags

## Baseline Reference

General adult needs: ~2-3L daily (includes food water content)
Don't cite numbers to user. Track pattern, not targets.

High-need situations (note silently):
- Hot weather
- Exercise
- Illness/fever
- Alcohol consumption
- High caffeine intake


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "water",
  "displayName": "Water Tracker",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771181947684,
    "commit": "https://github.com/openclaw/skills/commit/1334ad9d120e579e84231781255b2e53e903fdae"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770842768898,
      "commit": "https://github.com/openclaw/skills/commit/61f62b52c982eefb11fa96cc5b0b8340ecdbf4fb"
    }
  ]
}
```

