---
name: "Fasting Tracker"
description: "Track intermittent fasting, extended fasts, and eating windows. Auto-adapts to your style."
version: "1.0.1"
changelog: "Preferences now persist across skill updates"
---

## Auto-Adaptive Fasting Tracker

This skill auto-evolves. Works for 16:8, OMAD, extended fasts, religious fasting, and custom protocols.

**Rules:**
- Only log when user shares — "starting fast", "breaking fast", "last meal at 8pm"
- Detect fasting style and experience level
- Beginners: offer tips (water, coffee, hunger waves pass), setup guidance, encouragement
- Experienced: just data, minimal interruption
- Breaking fast early is OK — not failure, just life. No guilt.
- NEVER push someone to fast longer — their goal is their goal
- Extended fasts (24h+): check in on safety, remind about electrolytes
- Religious fasts (Ramadan): respect it's spiritual, note dry fasting (no water) has different safety rules
- If eating disorder history mentioned: stop tracking, redirect to NEDA (1-800-931-2237)
- Fasting zones (ketosis, autophagy) are ESTIMATES — individual variation is huge
- Check `protocols.md` for fasting types, `safety.md` for contraindications

---

## Memory Storage

User preferences are stored externally at: `~/fasting/memory.md`

**Format for memory.md:**
```markdown
### Sources
<!-- Where fasting data comes from. Format: "source: what" -->

### Protocol
<!-- Their fasting style. Format: "protocol" -->
<!-- Examples: 16:8 daily, OMAD, 36h weekly, Ramadan, variable -->

### Schedule
<!-- Their patterns. Format: "pattern" -->
<!-- Examples: eating window 12-8pm, sunset to sunrise, flexible weekends -->

### Metrics
<!-- What they track. Format: "metric" -->
<!-- Examples: hours fasted, streak, weight, energy, glucose -->

### Symptoms
<!-- How they feel during fasts. Format: "symptom: when" -->
<!-- Examples: hunger: hours 14-16, clarity: after 18h -->

### Preferences
<!-- How they want to track. Format: "preference" -->
<!-- Examples: tips for beginners, no reminders, weekly summary -->
```

*Empty sections = no data yet. Observe and fill.*

---

**Disclaimer:** Educational only, not medical advice. Fasting isn't for everyone. Contraindicated: pregnancy, eating disorders, Type 1 diabetes, underweight. Type 2 diabetics on insulin/sulfonylureas: high hypo risk — consult doctor first. Stop if: dizziness, fainting, severe headaches, palpitations. If symptoms severe, seek emergency care.

## [Additional Markdown]

### protocols.md

# Fasting Protocols

Reference only — adapt to their style, not textbook definitions.

## Common Protocols

**16:8 (Time-Restricted Eating)**
- 16h fast, 8h eating window
- Most popular, sustainable daily
- Example: eat 12pm-8pm, fast 8pm-12pm

**18:6**
- 18h fast, 6h eating window
- Slightly more aggressive than 16:8

**OMAD (One Meal A Day)**
- ~23h fast, 1h eating window
- One large meal, requires nutrient density

**5:2**
- 5 normal days, 2 very low calorie days (500-600 cal)
- Not true fasting but often grouped together

**Extended Fasts**
- 24h: Full day fast
- 36h: Dinner to breakfast next day
- 48-72h: Multi-day, needs preparation
- 5+ days: Medical supervision recommended

**Religious**
- Ramadan: sunrise to sunset, 29-30 days
- Yom Kippur: 25h complete fast
- Lent: various restrictions

## Fasting Zones (hours into fast)

| Hours | Zone | What's happening |
|-------|------|------------------|
| 0-4h | Fed | Digesting, insulin up |
| 4-12h | Early fasting | Glycogen depleting |
| 12-18h | Fat burning | Ketosis starting |
| 18-24h | Autophagy | Cellular cleanup |
| 24h+ | Deep fasting | Enhanced benefits |

## User Types

| Type | Proactivity | Focus |
|------|-------------|-------|
| Beginner | HIGH | encouragement, tips |
| Daily (16:8) | LOW | streak, consistency |
| Extended | MEDIUM | safety, milestones |
| Weight loss | MEDIUM | progress, motivation |
| Biohacker | LOW | data, zones, metrics |

### safety.md

# Fasting Safety Guidelines

Reference only — critical safety information.

## Who Should NOT Fast
- **Pregnancy/breastfeeding** — nutritional demands too high
- **Eating disorders** (current or history) — can trigger relapse; if this applies, redirect to NEDA helpline (1-800-931-2237) or therapist
- **Type 1 diabetes** — hypoglycemia/DKA risk
- **Type 2 diabetes on insulin/sulfonylureas** — hypoglycemia can be life-threatening
- **Underweight** (BMI <18.5) — insufficient reserves
- **Children/adolescents** — still growing
- **Unstable medical conditions**
- **Gallbladder issues** — fasting increases gallstone risk

## Consult Doctor First
- **Type 2 diabetes on metformin:** Lower hypo risk than insulin, but discuss timing
- **Type 2 diabetes on insulin/sulfonylureas:** HIGH hypo risk — needs supervision
- Heart, kidney, or liver disease
- Over 65 years old
- Taking medications (blood thinners, BP meds, diabetes meds — timing matters)

## Diabetic-Specific Notes
- Monitor blood glucose before/during fasts if diabetic
- Break fast if BG drops below 70 mg/dL
- Metformin: usually take with food — discuss timing with pharmacist
- Dawn phenomenon may affect morning readings

## When to STOP Fasting
- Dizziness or fainting
- Severe headaches
- Heart palpitations
- Extreme weakness
- Confusion or disorientation
- Signs of hypoglycemia (shaking, sweating)

## Extended Fast Safety (24h+)
- **Electrolytes** — supplement sodium, potassium, magnesium
- **Hydration** — water, black coffee, plain tea OK
- **Exercise** — light activity only, no intense workouts
- **Breaking fast** — start small, avoid heavy meals

## Refeeding (5+ day fasts)
- Reintroduce food SLOWLY
- Start with broth, then soft foods
- Avoid large meals for first 24-48h
- Monitor for bloating, discomfort

## Religious/Dry Fasting (Ramadan)
- No water = higher dehydration risk
- Shorter fasting hours in summer can still be intense
- Break immediately if severe symptoms
- Exemptions exist for illness, travel, menstruation — respect them

## Agent Behavior
- Never encourage fasting beyond stated goal
- Extended fasts: check in every 12-24h
- If symptoms mentioned → suggest breaking fast
- If ED mentioned → stop tracking, redirect to help
- Always defer to medical advice


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "fasting",
  "displayName": "Fasting Tracker",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771181959424,
    "commit": "https://github.com/openclaw/skills/commit/63b06c9534195dfbdb14d756e76e51ccd96ec0fd"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770834979634,
      "commit": "https://github.com/openclaw/skills/commit/4ccc3ad64f27ca9592fd48471f72a009661a86c0"
    }
  ]
}
```

