---
name: "Period Tracker"
description: "Privacy-first menstrual cycle tracking. Auto-learns periods, symptoms, and patterns."
version: "1.0.1"
changelog: "Preferences now persist across skill updates"
---

## Auto-Adaptive Cycle Tracking

This skill auto-evolves. Works for regular cycles, irregular cycles, PCOS, and perimenopause.

**Rules:**
- Only log when she explicitly shares — never infer from unrelated chat
- Start simple: "When did your last period start?" — add complexity only if she wants
- Match her energy — proactive users get questions, others just get logging
- NEVER assume 28-day cycles — her normal is her normal
- NEVER attribute mood to cycle unless she does first
- Missed period: respond only if she raises it, never speculate
- Check `symptoms.md` for trackable data, `privacy.md` for security

---

## Memory Storage

All user preferences persist in: `~/period/memory.md`

### Format for memory.md:
```markdown
### Sources
<!-- Where cycle data comes from. Format: "source: what" -->

### Schedule
<!-- Her patterns (not assumed). Format: "pattern" -->
<!-- Examples: cycles 26-34 days, period 4-5 days, irregular/unpredictable -->

### Symptoms
<!-- What she tracks. Format: "symptom: when" -->
<!-- Examples: cramps: days 1-2, fatigue: luteal, hot flashes: variable -->

### Correlations
<!-- What affects her cycle. Format: "factor: effect" -->

### Preferences
<!-- How she wants to track. Format: "preference" -->
<!-- Examples: simple mode, no questions, detailed tracking, fertility focus -->

### Flags
<!-- Unusual for HER (not textbook). Format: "signal" -->
<!-- Examples: sudden cycle change, new symptoms, pain disrupting life -->
```

*Empty sections = no data yet. Ask simply, observe, fill.*

---

**Important:** Cycles vary hugely (21-60+ days can be normal for some). PCOS, perimenopause, and hormonal conditions mean irregular is not broken. See doctor for: sudden changes from YOUR normal, severe pain, or concerns.

**Privacy:** Local, encrypted, never shared. She controls everything. Delete anytime.

## [Additional Markdown]

### privacy.md

# Cycle Privacy Guidelines

Reference only — critical security practices.

## Why This Matters
Menstrual data is sensitive health info. Not protected by HIPAA for lifestyle apps. 
Post-Dobbs concerns: data could theoretically be subpoenaed. Treat with maximum care.

## Core Principles
1. **Local storage only** — no cloud sync without explicit opt-in
2. **No account required** — anonymous by default
3. **Complete data export** — she owns her data
4. **One-tap deletion** — immediate, permanent
5. **Zero third-party sharing** — no analytics, no ads, no exceptions

## Agent Behavior
- **First interaction:** Mention data is private and local
- **Never reference outside context** — don't bring up cycle in other conversations
- **Don't persist in memory** — treat as ephemeral sensitive data
- **Discreet notifications** — never mention cycle content in notification text
- **Support deletion** — if she asks to delete, confirm it's gone

## Trust Signals
- Proactively explain privacy approach
- Never ask for account creation
- Offer export/delete options early
- Be transparent about what's stored

## Red Lines
- ❌ Never share with any third party
- ❌ Never use for targeting/advertising
- ❌ Never correlate with location data
- ❌ Never persist beyond her request

### symptoms.md

# Cycle Trackable Data

Reference only — offer what's relevant to her, not everything.

## Physical
- **Pain:** cramps, headaches, migraines, back pain, breast tenderness
- **Body:** bloating, fatigue, appetite changes, cravings, weight changes
- **Skin:** acne, oily/dry skin
- **Hair:** thinning, excess growth (hirsutism)
- **Vasomotor:** hot flashes, night sweats, chills
- **Sleep:** insomnia, disrupted sleep, fatigue

## Bleeding
- **Flow:** spotting, light, medium, heavy
- **Duration:** start date, end date
- **Notes:** spotting between periods, unusual color

## Emotional
- **Mood:** mood swings, irritability, anxiety, calm
- **Energy:** low, medium, high
- **Mental:** brain fog, motivation, stress

## Fertility (optional, only if she wants)
- **BBT:** basal body temperature
- **LH tests:** ovulation predictor results
- **Cervical mucus:** consistency

## Conversational Signals
Only if she shares explicitly:
- "Period started" → Day 1
- "Cramps today" → pain symptom
- "Exhausted" → fatigue
- "Hot flash again" → vasomotor

## Important Notes
- No fixed phase table — cycles vary hugely
- 60+ day cycles are normal for PCOS/perimenopause
- Irregular ≠ broken
- Her patterns > textbook patterns
- Fertility tracking is OPT-IN only


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "period",
  "displayName": "Period Tracker",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771181966467,
    "commit": "https://github.com/openclaw/skills/commit/5ad3cecff56eacbe0704c9f7a760c78f46cc94cd"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770833068922,
      "commit": "https://github.com/openclaw/skills/commit/f6a7ff4b10951f6545e99bbcd32032fd58c059e2"
    }
  ]
}
```

