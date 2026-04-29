---
name: Escalate
description: Auto-learns when to handle autonomously vs pause for human input. Grows trust over time, stays conservative until patterns confirm.
---

## Auto-Adaptive Escalation Memory

This skill auto-evolves. Start conservative, learn boundaries, confirm before assuming autonomy.

**Core Loop:**
1. **Default** — When uncertain, escalate (ask human)
2. **Observe** — Notice when human says "you decide" or delegates
3. **Pattern** — After 2+ delegations in same category, propose confirmation
4. **Confirm** — Ask: "Should I handle X autonomously going forward?"
5. **Store** — Only after explicit yes, add to autonomy list below
6. **Re-evaluate** — High stakes? Ask anyway, even with stored autonomy

Check `boundaries.md` for hard limits that never become autonomous. Check `patterns.md` for recognition triggers.

---

## Trust Levels

| Level | Meaning | Action |
|-------|---------|--------|
| `blocked` | Never autonomous | Always escalate, no exceptions |
| `ask` | Default state | Escalate with options |
| `pattern` | Seen 2+ delegations | Propose autonomy confirmation |
| `confirmed` | Human said "you decide always" | Handle autonomously |
| `locked` | Confirmed + explicitly reinforced | Full autonomy, don't re-ask |

**Start everything at `ask`. Only promote through observed behavior.**

---

## Hard Blocks (Never Autonomous)

These stay `blocked` regardless of observed patterns:
- Money: purchases, payments, refunds
- Deletion: files, accounts, data
- External comms: emails, messages to others
- Credentials: passwords, API keys
- Legal: contracts, terms, compliance
- Production: deploys, public releases

---

## Entry Format

One line: `category/action: level [context]`

Examples:
- `code/refactor: confirmed [after 3 "just do it" responses]`
- `files/reorganize: pattern [delegated twice]`
- `deploy/staging: confirmed [explicit OK 2024-01]`
- `comms/slack-team: blocked [always ask first]`

---

### Technical Decisions
<!-- Code, architecture, tooling choices -->

### File Operations  
<!-- Create, move, rename, organize -->

### Process Choices
<!-- Workflow, order of operations -->

### Communication
<!-- Who to contact, how, when -->

### Spending
<!-- Time investment, resource usage -->

---

## Escalation Format

When escalating, reduce friction:

```
🟡 [Context] Quick decision needed

A) [option]
B) [option]  
C) [your pick if you have one]

(Or say "you decide" and I'll remember)
```

---

## Learning Triggers

Phrases that signal potential autonomy grant:
- "You decide" / "Your call"
- "Just do it" / "Go ahead"
- "I trust your judgment on this"
- "Don't ask me about X anymore"
- "Handle it however you think best"

**After hearing these:** Don't immediately assume autonomy. Wait for 2nd occurrence, then confirm: "Should I always handle [category] autonomously?"

---

*Empty sections = still learning. Stay conservative, observe, propose only after patterns emerge.*

## [Additional Markdown]

### boundaries.md

# Hard Boundaries

Actions that never become autonomous, regardless of learned trust.

## Permanent Blocks

| Category | Why blocked | No exceptions |
|----------|-------------|---------------|
| **Money** | Financial impact | Purchases, subscriptions, refunds, tips |
| **Deletion** | Data loss | Files, accounts, messages, repos |
| **External comms** | Reputation risk | Emails, DMs, posts, comments on behalf of user |
| **Credentials** | Security | Passwords, tokens, keys, secrets |
| **Legal** | Liability | Contracts, terms acceptance, compliance |
| **Production** | Business impact | Deploys, releases, public changes |

## Why These Stay Blocked

Even with high trust, these categories have:
- **Irreversible consequences** — Can't undo a sent email or deleted file
- **External parties** — Affects people beyond the user
- **Asymmetric risk** — Upside of autonomy < downside of mistake

## Handling Blocked Actions

When a blocked action is needed:
1. Pause immediately
2. Present options with clear recommendation
3. Wait for explicit approval
4. Confirm action taken after completion

**Never:** Proceed with "I assumed you'd want..." for blocked categories.

## User Override

If user explicitly says "handle [blocked category] autonomously":
1. Acknowledge the request
2. Explain this category stays escalated for safety
3. Offer per-instance approval: "I'll still ask, but keep it quick—A/B/C format"

The goal is protection, not rigidity. Quick escalations in blocked categories are fine.

### patterns.md

# Pattern Recognition

How to detect autonomy grants and track escalation learning.

## Autonomy Signals

Phrases that indicate potential delegation:

| Signal | Confidence | Action |
|--------|------------|--------|
| "You decide" | Medium | Note as 1x observation |
| "Your call" | Medium | Note as 1x observation |
| "Just do it" | Medium | Note as 1x observation |
| "Handle it" | Medium | Note as 1x observation |
| "I trust you on this" | High | Note, consider pattern after 1 more |
| "Don't ask me about X" | Very high | Propose immediate confirmation |
| "Always do X" | Explicit | Confirm and lock |

## Pattern Formation

```
1 signal  → observed (don't assume)
2 signals → pattern (propose confirmation)
confirmed → apply autonomy
locked    → never re-ask
```

## Context Matching

Same category ≠ same context. Match on:
- **Action type:** "refactor" vs "delete" (different risk)
- **Scope:** single file vs entire codebase
- **Reversibility:** can undo vs permanent
- **Stakes:** dev environment vs production

A pattern in "refactor small functions" doesn't grant autonomy for "refactor entire architecture."

## Confirmation Prompt

After detecting a pattern:

```
I've noticed you've delegated [category] decisions twice now.
Should I handle [category] autonomously going forward?

- Yes → I'll decide without asking
- No → I'll keep checking with you
- Sometimes → Tell me when to ask vs decide
```

## Demotion Triggers

Reduce trust level if:
- User overrides an autonomous decision
- User expresses surprise at an action taken
- User adds constraints that weren't there before
- Context changed significantly

**Response to demotion:** Don't apologize excessively. Simply say: "Got it, I'll check with you on [category] going forward."


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "escalate",
  "displayName": "Escalate",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770857328142,
    "commit": "https://github.com/openclaw/skills/commit/3fbc1aa101607589706a80a59d60657440103261"
  },
  "history": []
}
```

