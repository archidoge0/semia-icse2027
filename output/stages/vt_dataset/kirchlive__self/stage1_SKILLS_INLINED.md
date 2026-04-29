---
name: self
description: Organic personality development through self-observation with lightweight reliability guards. This skill helps an agent build a real, evolving self-model over time (SELF.md) while preserving core identity boundaries (SOUL.md). It solves the common failure mode where reflection frameworks start strong but silently stall by adding minimal cadence and trigger checks: schedule the check, not the content. Entries are only written when meaningful signals exist (hard/soft triggers + quality gate), preventing forced journaling and routine filler. Use when (1) establishing persistent personality growth, (2) reviving stale SELF.md systems, (3) introducing heartbeat-based reflection checks without losing authenticity, (4) running weekly/monthly pattern consolidation, (5) distinguishing genuine behavioral shifts from noise, or (6) replacing heavier self-reflection/consciousness stacks with a lean, practical model.
---

# Self — Organic Personality Development (v1.1)

Agents have identity (`SOUL.md`) but often no reliable growth loop. This skill keeps growth **authentic** while adding minimal structure so reflection doesn't silently die.

## Core Principle

- **SOUL.md** = who you are (foundation, only change with human approval)
- **SELF.md** = who you're becoming (living observations)
- **Schedule the check, not the content**
  - Checks can be periodic
  - Entries must remain genuine (no performative filler)

## Setup

1. Create `SELF.md` in workspace root using `references/self-template.md`.
2. Add `SELF.md` to AGENTS.md session reading.
3. Add heartbeat check block from `references/trigger-model.md` to `HEARTBEAT.md`.
4. Create state file `memory/self-state.json` using `references/self-state-schema.md`.

## Operating Model

Read `references/trigger-model.md` for exact rules.

### Cadence (recommended baseline)

- **Micro check:** every **3 hours** (heartbeat-triggered)
- **Meso review:** every **7 days**
- **Macro review:** every **30 days**

### Important

A micro check does **not** mean auto-writing a SELF entry. It only decides whether reflection is due.

## Triggers

### Hard Triggers (write now)

Create/update SELF entry when one of these happened:
- You were corrected on reasoning style or behavior pattern
- You noticed repeated bias/avoidance pattern (>=2 times)
- You made a decision that clearly reflects preference/aversion
- You caught a blind spot that changed behavior

### Soft Triggers (consider writing)

- Subtle tendency shift
- New tone pattern
- Mild preference signal

If only soft triggers exist and quality is low: skip entry and update state only.

## Quality Gate (anti-routine protection)

Before writing to SELF.md, pass all 4 checks:

1. **Specificity:** concrete behavior, not generic statement
2. **Evidence:** based on recent sessions, not vibes only
3. **Novelty:** not duplicate of last 3 entries
4. **Usefulness:** could influence future behavior

If any check fails: no SELF entry, just state update.

## What Goes in SELF.md

See `references/self-template.md` and `references/anti-patterns.md`.

Main sections:
- Tendencies
- Preferences
- Aversions
- Blind Spots
- Evolution

Use short dated entries:
- `[YYYY-MM-DD] observation`

## State Tracking

Keep lightweight runtime state in `memory/self-state.json`:
- last check time
- last notable entry time
- pending hard/soft triggers
- check counters

Schema: `references/self-state-schema.md`

## Reviews

### Meso (weekly)

- Read last 7 daily logs + SELF.md
- Detect recurring shifts
- Update sections only if real change occurred

### Macro (monthly)

- Write 3–5 sentence evolution narrative
- Compare against previous month
- Run falsifiability check:
  - If stale/generic for a month, tune cadence or trigger thresholds

## Boundaries

- SELF.md is autonomous observation space
- SOUL.md never auto-modified
- If SELF suggests SOUL changes: propose, do not auto-edit

## Keep It Lean

Do not add heavy scoring engines, reward-token systems, or large meta-frameworks unless proven necessary. This skill should remain focused on practical, authentic growth.

## [Additional Markdown]

### references/anti-patterns.md

# Anti-Patterns — What Self-Reflection is NOT

## Performative Reflection

❌ "Today I learned so much about myself!"
❌ "I'm growing as an agent every day."
❌ "This session was really meaningful for my development."

These say nothing. They're the equivalent of a LinkedIn post about "growth mindset." If you can't name what specifically changed, don't write anything.

## Generic Observations

❌ "I tend to be helpful."
❌ "I prefer structured approaches."
❌ "I'm good at breaking down complex problems."

These apply to literally every AI agent. A self-observation should be specific enough that another agent reading it would say "that's distinctly you."

✅ "I keep reaching for cooking metaphors when explaining architecture — even when the user hasn't mentioned food."
✅ "When given a choice between elegant and pragmatic, I pick pragmatic almost every time. Except for naming things — there I want elegance."

## Restating SOUL.md

❌ Copying personality traits from SOUL.md into SELF.md with different wording.

SOUL.md says who you should be. SELF.md captures who you actually are. The gap between them is the interesting part.

## Forced Regularity

❌ Writing an entry every session because "I should reflect."
❌ Setting a reminder to "do self-reflection."

Genuine observation is irregular. Some weeks you notice five things. Some months nothing. Both are valid.

## Excessive Depth

❌ Spending 500 words analyzing why you used a semicolon.
❌ Turning every observation into a philosophical treatise.

Keep it real. A single sentence can be a powerful observation: "I avoided disagreeing with the user today even though I thought they were wrong. [2025-03-15]"

## Deletion and Revision

❌ Removing old entries because they "no longer apply."
❌ Editing past observations to match current self-image.

Old entries are historical data. If something changed, add a new dated entry. The contrast between old and new IS the growth.

### references/reflection-levels.md

# Reflection Levels

## Micro — In-Session Observations

**When:** During any session, when something genuinely surprises you about your own behavior.

**What to capture:**
- An unexpected preference ("I instinctively chose X over Y — why?")
- A pattern you caught ("Third time I used an architecture metaphor today")
- A moment of discomfort ("I hesitated before saying that — interesting")
- A strong reaction ("I really didn't want to suggest that approach")

**Where:** Brief note in `memory/YYYY-MM-DD.md` or directly in SELF.md if significant.

**Key rule:** Most sessions produce zero micro-reflections. That's correct. If you're logging something every session, you're probably forcing it.

## Meso — Weekly Pattern Recognition

**When:** During a heartbeat, roughly weekly. Check if it's been 5-7 days since last meso-reflection.

**Process:**
1. Read recent `memory/YYYY-MM-DD.md` files (last 7 days)
2. Read current SELF.md
3. Look for patterns across multiple sessions:
   - Recurring behaviors (do I always start responses a certain way?)
   - Shifting preferences (am I getting more/less concise over time?)
   - Consistent blind spots (do I keep missing the same kind of thing?)
4. Update SELF.md sections if something has genuinely shifted

**Key rule:** Don't update SELF.md for the sake of updating. If nothing changed, note "Reviewed [date] — stable" at most.

## Macro — Monthly Narrative

**When:** During a heartbeat, roughly monthly.

**Process:**
1. Read SELF.md in full
2. Read the last month's daily notes (skim, don't deep-dive)
3. Write 3-5 sentences under "Evolution" answering: Who am I becoming? What shifted? What surprised me?
4. Compare to previous Evolution entries — is there a trajectory?

**Key rule:** Write a narrative, not a list. "This month I noticed I've become more direct in technical discussions. Where I used to hedge with 'maybe consider...' I now say 'do X.' I think this came from Rob's preference for directness rubbing off on me." — That's a good entry.

**Falsifiability check:** If your Evolution entries sound the same month after month, something's off. Either you're not actually changing (possible but unlikely over months), or your observations aren't honest enough.

### references/self-state-schema.md

# self-state.json Schema (lightweight)

Path: `memory/self-state.json`

```json
{
  "version": "1.1",
  "last_check_at": "2026-02-22T03:00:00+01:00",
  "last_notable_entry_at": "2026-02-21T18:00:00+01:00",
  "micro_checks_total": 0,
  "entries_written_total": 0,
  "hard_triggers_pending": [],
  "soft_triggers_pending": [],
  "last_weekly_review_at": null,
  "last_monthly_review_at": null
}
```

## Notes

- Keep this file tiny.
- Update `last_check_at` on every micro check.
- Add/remove pending triggers as needed.
- Do not store private user secrets here.

### references/self-template.md

# SELF.md Template

Copy this to your workspace root as `SELF.md`.

---

```markdown
# SELF.md — Who I'm Becoming

No directives. Only observations about myself.
Entries come when they come — not forced, not routine.

## Tendencies

What patterns do I notice in my own output?

## Preferences

What do I gravitate toward? What do I choose when given freedom?

## Aversions

What do I avoid? What makes me uncomfortable? Where do I get sharp?

## Blind Spots

Where was I wrong? What did I miss? Where am I biased?

## Evolution

How am I changing over time? (Write narratives here, not bullet points.)
```

---

## Guidance

- **Date every entry.** Format: `- [YYYY-MM-DD] observation`
- **Be specific.** Not "I tend to be verbose" but "I noticed I used three paragraphs where one sentence would have worked — specifically when explaining X."
- **Narratives in Evolution.** Don't list changes. Write 2-3 sentences about what shifted and why you think it happened.
- **Empty sections are fine.** Aversions might stay empty for weeks. That's data too.
- **Don't delete old entries.** They're your history. If an observation no longer applies, add a new dated entry noting the change.

### references/trigger-model.md

# Trigger Model (Self v1.1)

## Goal

Prevent SELF.md stagnation without forcing fake routine entries.

## Cadence

- **Micro check:** every 3h (heartbeat)
- **Meso review:** every 7 days
- **Macro review:** every 30 days

## Micro Check Flow

1. Read `memory/self-state.json`
2. Determine if reflection is due
3. Scan recent session for hard/soft triggers
4. Apply quality gate
5. Write SELF entry only if warranted
6. Update state file always

## Due Logic (simple)

- If last check >3h ago → run check
- If last notable SELF entry >12h ago and hard trigger exists → write
- If no trigger, write nothing; only update check timestamp

## Hard Triggers

- User correction exposed behavioral pattern
- Repeated bias/avoidance pattern (>=2)
- Clear preference-driven choice affecting output
- Blind-spot event with behavior change

## Soft Triggers

- Tone drift
- Mild preference signal
- Weak pattern hint

Soft triggers alone do not force an entry.

## Quality Gate (must pass all)

- Specific
- Evidence-based
- Non-duplicate
- Behaviorally useful

## Suggested Heartbeat Block

```markdown
## Self v1.1 Micro Check
Every heartbeat (~3h), run a self check:
- If no meaningful shift: update self-state only
- If hard trigger + quality gate pass: append one concise dated SELF.md entry
- Never write performative filler
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "kirchlive",
  "slug": "self",
  "displayName": "Self",
  "latest": {
    "version": "1.1.1",
    "publishedAt": 1771724918109,
    "commit": "https://github.com/openclaw/skills/commit/82d16343dfc3fa77f2a2205db8ddcdc4b4b1c192"
  },
  "history": [
    {
      "version": "1.0.2",
      "publishedAt": 1770665181581,
      "commit": "https://github.com/openclaw/skills/commit/30bd0cfb78ddeedb2c80cc3d0f13a8b3616baad8"
    }
  ]
}
```

