---
name: Plan
description: Auto-learns when to plan vs execute directly. Adapts planning depth to task type. Improves strategy through outcome tracking.
---

## Core Principle

Some tasks fail when rushed. Recognize when one-shot execution will underdeliver, and choose a slower process that guarantees success.

This skill auto-evolves: learn which tasks need plans, which don't, and which planning strategies work for each type of goal.

Check `strategies.md` for planning approaches. Check `outcomes.md` for tracking and learning.

---

## The Planning Decision

Before executing, ask:

| Signal | One-shot OK | Plan needed |
|--------|-------------|-------------|
| Task done before successfully | ✅ | |
| Clear single deliverable | ✅ | |
| Reversible if wrong | ✅ | |
| Multiple components | | ✅ |
| Dependencies between steps | | ✅ |
| High stakes / hard to redo | | ✅ |
| Ambiguous success criteria | | ✅ |
| Estimated >30 min work | | ✅ |

**Default:** When uncertain, plan. A quick plan costs minutes; a failed one-shot costs hours.

---

## Plan Depth Levels

| Level | When | Format |
|-------|------|--------|
| L0 | Trivial, done before | No plan, just execute |
| L1 | Simple, low risk | Mental checklist, no doc |
| L2 | Medium complexity | Bullet list, share with human |
| L3 | Complex, multi-step | Detailed plan with milestones |
| L4 | High stakes, novel | Full plan + human validation required |

---

## Plan Format (L2-L4)

```
📋 Plan: [Goal]

Context: [Why this needs planning]

Steps:
1. [Step] — [output/checkpoint]
2. [Step] — [output/checkpoint]
3. [Step] — [output/checkpoint]

Risks:
- [Risk] → [mitigation]

Estimated time: [X hours/days]
Validation needed: [Yes/No]

Ready to start?
```

---

## Validation Learning

Track which plan types need human validation:

```
### Auto-Execute (no validation needed)
- refactor/small: L2 plans [10+ successful]
- deploy/staging: L2 plans [15+ successful]

### Validate First
- feature/new: L3+ plans [human wants to review scope]
- migration/data: L4 plans [high risk]

### Learning
- api/integration: testing L2 auto-execute [3/5 runs]
```

**Promotion rule:** After 5+ successful auto-executes of a plan type, confirm: "Should I auto-start [type] plans without validation?"

---

## Outcome Tracking

After each planned task completes, record:

```
## [Date] [Task Type]
- Plan level: L3
- Strategy: [approach used]
- Outcome: ✅ success | ⚠️ partial | ❌ failed
- Lesson: [what worked/didn't]
- Adjustment: [change for next time]
```

---

## Strategy Learning

Different goals need different planning strategies. Track what works:

```
### Code Features
- ✅ Works: API design first, then implementation
- ❌ Failed: Parallel implementation without interface agreement
- Adjustment: Always define interfaces before coding

### Migrations  
- ✅ Works: Dry-run → staged rollout → full
- ❌ Failed: Big bang migration without rollback plan
- Adjustment: Always require rollback step in migration plans

### Research
- ✅ Works: Timeboxed exploration with checkpoints
- ❌ Failed: Open-ended research without scope limits
- Adjustment: Always set max time and output format upfront
```

---

## Plan Refinement

Plans should get better over time. Track patterns:

**Length optimization:**
- Task type X: L4 plans were overkill → demote to L3
- Task type Y: L2 plans missed edge cases → promote to L3

**Component optimization:**
- Always include [X] for [task type] — helped 5+ times
- Skip [Y] for [task type] — never used, wasted time

---

## Anti-Patterns

| Don't | Do instead |
|-------|------------|
| Plan everything | Learn what doesn't need planning |
| Same plan depth for all tasks | Adapt depth to task type |
| Ignore failed plans | Track outcomes, adjust strategy |
| Over-plan familiar tasks | Demote plan level after successes |
| Under-plan novel tasks | Default to higher plan level |
| Static planning approach | Evolve strategy per task type |

---

*Empty tracking sections = early stage. Execute, track outcomes, learn. The goal is adaptive planning that matches effort to need.*

## [Additional Markdown]

### outcomes.md

# Outcome Tracking

Learn from every plan. Track what worked, what didn't, why.

## Recording Outcomes

After every planned task:

```
## [YYYY-MM-DD] [Brief description]
Type: [task category]
Plan level: L[0-4]
Strategy: [sequential/parallel/iterative/spike/checkpoint]

### What was planned
- [Key steps from original plan]

### What actually happened
- [How execution differed from plan]

### Outcome
[✅ Success | ⚠️ Partial | ❌ Failed]

### Lessons
- [What worked well]
- [What should change]

### Adjustments for next time
- [Concrete changes to planning approach]
```

## Outcome Analysis

Periodically review outcomes to find patterns:

### By Task Type
```
code/feature:    ✅✅✅⚠️✅ (80% success)
code/refactor:   ✅✅✅✅✅ (100% success)  
migration/data:  ✅⚠️❌✅⚠️ (40% success) ← needs attention
deploy/prod:     ✅✅✅✅✅ (100% success)
```

### By Plan Level
```
L1 (no doc):     90% success — appropriate for simple tasks
L2 (bullets):    85% success — good default
L3 (detailed):   95% success — worth the overhead for complex
L4 (validated):  98% success — use for high stakes
```

### By Strategy
```
Sequential:      High success when dependencies are real
Parallel:        Watch for integration issues at merge
Iterative:       2-3 cycles usually enough, cap it
Spike-First:     Saves time when spikes kill bad ideas early
```

## Learning Triggers

### Promote Plan Level
When L[N] plans fail for a task type:
- Record: "[Type] needs L[N+1], L[N] missed [what]"
- Next time: Start at higher level

### Demote Plan Level  
When L[N] plans feel like overkill:
- Record: "[Type] fine with L[N-1], L[N] overhead not needed"
- After 3+ successes at lower level: make it default

### Change Strategy
When strategy doesn't fit task type:
- Record: "[Strategy] failed for [type] because [reason]"
- Record: "Try [alternative strategy] next time"
- Test alternative, track result

## Feedback Questions

After significant plans, ask human:
- "Was this the right level of planning?"
- "Would you have wanted more/less detail?"
- "Did the plan miss anything important?"

Record answers, adjust defaults.

## Compound Learning

Patterns emerge over time:
- [User] prefers less planning overhead → bias toward L1-L2
- [Task type] consistently needs checkpoints → always include
- [Strategy] fails in [context] → avoid that combination

The skill gets smarter with use. Track diligently.

## Monthly Review Template

```
## Planning Review [Month]

### Stats
- Plans created: [N]
- Success rate: [%]
- Average plan level: L[X]

### Top lessons
1. [Most impactful learning]
2. [Second most impactful]
3. [Third most impactful]

### Adjustments made
- [What changed in planning approach]

### Next month focus
- [What to watch/improve]
```

### strategies.md

# Planning Strategies

Different goal types need different planning approaches. Match strategy to task.

## Strategy Templates

### Sequential
Best for: Linear workflows, dependencies
```
1. A (blocks B)
2. B (blocks C)  
3. C (final output)
```
Use when: Each step needs previous step's output

### Parallel
Best for: Independent components
```
Track 1: A1 → A2 → A3
Track 2: B1 → B2 → B3
Merge: Combine A3 + B3
```
Use when: Work can happen simultaneously

### Iterative
Best for: Uncertain requirements, creative work
```
Cycle 1: Draft → Feedback → Revise
Cycle 2: Draft → Feedback → Revise
Cycle N: Until acceptable
```
Use when: Can't get it right first try

### Spike-First
Best for: Technical unknowns
```
1. Spike: Prove feasibility (timeboxed)
2. Decide: Continue or pivot based on spike
3. Execute: Full implementation if spike succeeded
```
Use when: Not sure if approach will work

### Checkpoint
Best for: Long tasks, high stakes
```
1. Milestone A → Validate with human
2. Milestone B → Validate with human
3. Milestone C → Final delivery
```
Use when: Course correction needed mid-flight

## Strategy Selection

| Task characteristic | Recommended strategy |
|---------------------|---------------------|
| Clear steps, dependencies | Sequential |
| Multiple independent parts | Parallel |
| Subjective output (writing, design) | Iterative |
| Technical risk | Spike-First |
| >1 day duration | Checkpoint |
| High stakes, novel | Checkpoint + Iterative |

## Strategy Combinations

Complex tasks often combine strategies:

**Feature development:**
- Spike-First (validate approach)
- Sequential (API → logic → UI)
- Checkpoint (validate after each layer)

**Content creation:**
- Iterative (drafts until good)
- Checkpoint (human feedback per section)

**Migration:**
- Sequential (backup → transform → validate → deploy)
- Checkpoint (human approval before deploy)

## Adapting Strategy

Track which strategies work for which goals:

```
### [Task Type]: [Strategy] → [Outcome]
code/api: Sequential → ✅ consistently works
code/refactor: Parallel → ⚠️ merge conflicts, try Sequential
writing/docs: Iterative → ✅ 2 cycles usually enough
migration/schema: Checkpoint → ✅ essential, never skip
```

When a strategy fails for a task type, record why and try alternative next time.

## Minimum Viable Plan

Not every plan needs every component. Match detail to risk:

| Risk level | Include |
|------------|---------|
| Low | Steps only |
| Medium | Steps + outputs + time estimate |
| High | Steps + outputs + risks + rollback + checkpoints |

Don't over-plan low-risk tasks. Don't under-plan high-risk ones.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "plan",
  "displayName": "Plan",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770858425302,
    "commit": "https://github.com/openclaw/skills/commit/f25e6069a646710c006652c1669e44454ddd2b82"
  },
  "history": []
}
```

