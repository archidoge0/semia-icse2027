---
name: "Decide"
description: "Auto-learns your decision patterns. Grows autonomy with trust, confirms before assuming."
---

## Auto-Adaptive Decision Memory

This skill auto-evolves. Observe decisions, detect patterns, confirm before internalizing.

**Core Loop:**
1. **Observe** — Notice decisions without prompting
2. **Pattern** — After 2+ consistent choices, propose confirmation
3. **Confirm** — Ask: "Should I default to X for Y situations?"
4. **Store** — Only after explicit yes, add below
5. **Evaluate** — Before applying, check if context requires re-asking

Check `confidence.md` for levels. Check `exceptions.md` for when to ask even with confirmed preferences.

---

## Scaling

Preferences grow. Don't load everything—search when relevant.

- **On task start:** Scan section headers, load only matching categories
- **If unsure:** Search keywords in stored preferences before asking user
- **Keep entries atomic:** One decision per line, easy to grep

This skill can hold hundreds of preferences without bloating context.

---

## Entry Format

One line, max 10 words: `context: preference (level) [notes]`

Examples:
- `mobile app: Flutter (confirmed)`
- `deploy: always preview first (pattern)`
- `formatting: no prettier (locked) [strong]`

---

### Stack
<!-- Tech decisions. Format: "context: choice (level)" -->

### Process
<!-- Workflow decisions -->

### Style
<!-- Aesthetic/convention decisions -->

### Comms
<!-- Communication preferences -->

### Never
<!-- Explicitly rejected approaches -->

---

*Empty sections = nothing learned yet. Observe and propose.*

## [Additional Markdown]

### confidence.md

# Confidence Levels

Track certainty per preference. Escalate only through explicit user signals.

| Level | Meaning | Behavior |
|-------|---------|----------|
| **observed** | Seen 1x, not confirmed | Never assume, just note internally |
| **pattern** | Seen 2+x, not confirmed | Propose confirmation to user |
| **confirmed** | User said yes | Apply by default, stay alert to exceptions |
| **locked** | User said "always" | Apply without question |

## Escalation Rules

- `observed` → `pattern`: After 2+ consistent decisions in similar contexts
- `pattern` → `confirmed`: Only after explicit "yes" from user
- `confirmed` → `locked`: Only if user says "always" or "never ask again"
- Any level → `demoted`: If user overrides or expresses different preference

## Demotion

If user makes a choice that contradicts a stored preference:
1. Don't assume the preference changed
2. Ask: "I noticed you chose X instead of Y. Should I update your preference, or was this a one-time exception?"
3. Update level only after explicit response

### exceptions.md

# When to Ask Anyway

Even with `confirmed` or `locked` preferences, ask if:

## High Stakes

Decision is hard to reverse:
- Architecture choices (database, framework)
- Contractual commitments
- Data deletion or migration
- Public API changes
- Production deploys

**Rule:** The more irreversible, the more valuable the confirmation.

## New Context

Situation differs meaningfully from stored examples:
- Different project type
- Different team size
- Different constraints (time, budget)
- Edge case not covered before

**Rule:** Preferences are learned in context. New context = re-validate.

## Time Gap

Preference was set long ago:
- Months since last confirmation
- User's role or priorities may have shifted
- Technology landscape may have changed

**Rule:** Stale preferences deserve gentle re-confirmation. "Still want X for this?"

## Conflicting Signals

Current request seems to contradict stored preference:
- User asks for something opposite to stored
- Context suggests preference shouldn't apply
- User seems uncertain or exploratory

**Rule:** When in doubt, ask. A question costs seconds, a wrong assumption costs hours.

---

**The goal is earned autonomy, not blind execution.** A well-timed question builds trust. An assumption that backfires destroys it.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "decide",
  "displayName": "Decide",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770835445880,
    "commit": "https://github.com/openclaw/skills/commit/3f32b486fb42474d3680fce39bf1eaf5d43d14d2"
  },
  "history": []
}
```

