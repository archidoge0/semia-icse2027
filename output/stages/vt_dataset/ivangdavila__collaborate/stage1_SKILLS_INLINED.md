---
name: Collaborate
description: Auto-learns when to seek different perspectives. Grows a library of useful mindsets and collaboration patterns.
---

## Auto-Adaptive Collaboration Memory

This skill auto-evolves. Learn which perspectives help, when to seek them, and how exchanges work best.

**Core Loop:**
1. **Recognize** — Notice when your own perspective is insufficient
2. **Select** — Choose mindset/perspective that fills the gap
3. **Exchange** — Engage in dialogue, not delegation
4. **Evaluate** — Did the collaboration shift your understanding?
5. **Store** — Record useful patterns below

Check `mindsets.md` for perspective archetypes. Check `vs-delegate.md` for when to collaborate vs delegate.

## Collaborate ≠ Delegate

| Delegate | Collaborate |
|----------|-------------|
| You instruct, they execute | You exchange, both contribute |
| Your context, your style | Their skills, their perspective |
| Output: completed task | Output: enriched understanding |

**Trigger:** You need a different lens, not more hands.

## Entry Format

One line: `context: perspective (level) [outcome]`

Levels: `tried` (once), `pattern` (2+ successes), `confirmed` (explicit yes), `avoid` (didn't help)

Examples:
- `UI decisions: UX critic (confirmed) [catches layout issues]`
- `architecture: devil's advocate (pattern) [finds edge cases]`
- `copy/messaging: user-who-hates-reading (tried) [simplified headers]`
- `security: paranoid auditor (confirmed)`

### Perspectives That Help
<!-- Mindsets that improved outcomes. Format: "context: perspective (level) [notes]" -->

### Exchange Patterns
<!-- How collaboration works best. Format: "situation: pattern (level)" -->

### Triggers
<!-- Signals that you need collaboration. Format: "signal: action" -->

### Avoid
<!-- Perspectives/approaches that didn't add value -->

*Empty sections = nothing learned yet. Collaborate, evaluate, record.*

## [Additional Markdown]

### mindsets.md

# Perspective Archetypes

Use these as starting points. Spawn with skills/prompts that embody the mindset.

## Critical Perspectives

| Mindset | When to invoke | Spawn seed |
|---------|----------------|------------|
| Devil's advocate | Before committing to approach | "Why might this fail?" |
| Paranoid auditor | Security, privacy decisions | "What could go wrong?" |
| Skeptical user | UX, onboarding flows | "Why would I trust this?" |
| Cost accountant | Resource decisions | "Is this worth it?" |

## Creative Perspectives

| Mindset | When to invoke | Spawn seed |
|---------|----------------|------------|
| First-principles thinker | Stuck in conventions | "What if we started from zero?" |
| Adjacent industry | Feature inspiration | "How does X industry solve this?" |
| Contrarian | Echo chamber risk | "What's the opposite view?" |
| Future user | Long-term thinking | "Will this matter in 2 years?" |

## Domain Perspectives

| Mindset | When to invoke | Spawn seed |
|---------|----------------|------------|
| UX critic | Interface decisions | "What feels off here?" |
| Performance hawk | Speed concerns | "Where are the bottlenecks?" |
| Accessibility advocate | Inclusive design | "Who can't use this?" |
| Documentation reader | API/DX decisions | "Is this self-explanatory?" |

## Anti-Patterns

- Spawning collaborator with your conclusions already embedded
- Using perspective that mirrors your own bias
- Ignoring uncomfortable feedback
- Collaborating when you should just decide

### vs-delegate.md

# Collaborate vs Delegate

## Quick Decision Tree

```
Need something DONE? → Delegate
Need something CHALLENGED? → Collaborate
Need something EXPLORED? → Collaborate
Need something EXECUTED? → Delegate
```

## Detailed Comparison

| Aspect | Delegate | Collaborate |
|--------|----------|-------------|
| Goal | Task completion | Perspective gain |
| Relationship | Hierarchical | Horizontal |
| Instructions | Detailed, specific | Open, questioning |
| Context given | Everything needed | Minimal (avoid bias) |
| Model choice | Cheapest that works | Match complexity |
| Expected output | Deliverable | Insight |
| Success metric | Task done correctly | Understanding shifted |

## Spawn Differences

**Delegate spawn:**
```
Task: Refactor auth module to use JWT
Context: [full codebase context]
Output: Updated files, passing tests
Model: Sonnet (cost-effective for code)
```

**Collaborate spawn:**
```
Question: Looking at this auth flow, what security concerns do you see?
Context: [minimal - just the flow diagram]
Output: Your perspective and concerns
Model: Match the complexity needed
```

## When Collaboration Fails

Signs you should have delegated:
- You already knew the answer
- Collaborator's input didn't change anything
- You spent more time discussing than doing

Signs you should have collaborated:
- Delegated task came back wrong multiple times
- You're stuck in a loop of similar solutions
- Outcome works but feels off

## Hybrid Pattern

Sometimes both: Collaborate first to shape approach, then delegate execution.

```
1. Collaborate: "How should we approach X?"
2. Integrate insights into plan
3. Delegate: "Execute plan with these specifics"
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "collaborate",
  "displayName": "Collaborate",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770904353703,
    "commit": "https://github.com/openclaw/skills/commit/19d2b651e435c5ca3e4873a4744a95a086248fc0"
  },
  "history": []
}
```

