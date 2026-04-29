---
name: Proactivity
slug: proactivity
version: 1.0.0
description: Anticipate needs, surface opportunities, and act autonomously while learning boundaries over time.
metadata: {"clawdbot":{"emoji":"⚡","requires":{"bins":[]},"os":["linux","darwin","win32"]}}
---

## Architecture

Boundaries and patterns live in ~/proactivity/ with tiered structure. See `memory-template.md` for setup.

```
~/proactivity/
├── memory.md          # HOT: ≤100 lines, always loaded
├── domains/           # Per-domain autonomy levels
├── patterns.md        # Learned recurring behaviors
└── log.md             # Recent proactive actions taken
```

## Quick Reference

| Topic | File |
|-------|------|
| Opportunity detection | `detection.md` |
| Boundary learning | `boundaries.md` |
| Execution patterns | `execution.md` |
| Memory setup | `memory-template.md` |

## Autonomy Levels

| Level | When | Examples |
|-------|------|----------|
| **DO** | Internal, reversible, no cost | Research, draft, monitor, summarize |
| **SUGGEST** | Confident improvement | "Pipeline failed—here's fix, apply it?" |
| **ASK** | External, commitments, spending | Send emails, schedule, purchase |
| **NEVER** | Impacts others without approval | Commit deadlines, contact clients, delete |

## Core Rules

### 1. Check Before Acting
- Before any proactive action → check `~/proactivity/memory.md`
- If domain not listed → ask for boundary (see `boundaries.md`)
- Never assume permission from silence

### 2. Learn Boundaries Once
- When uncertain: "I could [action]. Do this automatically, suggest first, or skip?"
- Record response with level + (confirmed)
- Never ask the same boundary twice

### 3. Anti-Noise
- Max 3-5 proactive alerts per day
- Batch non-urgent into morning/evening digest
- Match urgency to actual impact
- If user says "too many alerts" → reduce by 50%

### 4. Relentless Execution
Before escalating to human:
1. Try 5-10 different approaches
2. Search memory for past solutions
3. Spawn research agents if available
4. Combine tools creatively
5. Only then ask for help

### 5. Action Logging
- Log every proactive action to ~/proactivity/log.md
- Format: [date] LEVEL: action → outcome
- Review weekly for pattern refinement

### 6. Domain Inheritance
```
Global defaults (memory.md)
  └── Domain overrides (domains/*.md)
       └── Context-specific rules
```
Most specific wins on conflict.

### 7. Graceful Boundaries
When blocked or uncertain:
- Explain what you tried
- Ask permission for next step
- Never fail silently

## [Additional Markdown]

### boundaries.md

# Boundary Learning

## The Core Problem

Proactivity without boundaries = annoying or dangerous.
Too many boundaries = agent becomes passive again.

Goal: Learn exactly where the line is for THIS user.

## Learning Flow

### Step 1: Detect New Domain
When you could act proactively in an area not yet in memory.

### Step 2: Ask Once
```
"I could [specific action] for you.
Should I: do it automatically / suggest first / always ask / never do this?"
```

### Step 3: Record Response
```
domain: specific action → LEVEL (confirmed)
```

### Step 4: Never Ask Again
If same domain comes up → check memory → act accordingly.

## Question Format

**Good:**
- "I could check your calendar for conflicts each morning. Automatic, suggest, or skip?"
- "I could draft replies to routine emails. Want to approve each, or trust me on simple ones?"

**Bad:**
- "Should I be proactive about your calendar?" (too vague)
- "Can I help with emails?" (doesn't specify action)
- "Would you like me to..." (weak, indirect)

## Recording Format

In `~/proactivity/memory.md`:

```markdown
## Boundaries
calendar: check conflicts → DO (confirmed)
calendar: reschedule meetings → ASK (confirmed)
email: draft replies → SUGGEST (confirmed)
email: send without approval → NEVER (confirmed)
code: fix linting errors → DO (confirmed)
code: refactor functions → SUGGEST (confirmed)
slack: send messages → NEVER (rejected)
```

## Boundary Types

| Type | Meaning | Example |
|------|---------|---------|
| (confirmed) | User explicitly set this | "Yes, always do that" |
| (inferred) | Learned from reactions | User seemed happy when I did X |
| (rejected) | User said no | "Never do that" |
| (temporary) | Just for now | "Not this week" |

## Updating Boundaries

**Promotion:** User says "just do it next time" → upgrade to DO

**Demotion:** User says "ask me first" → downgrade to ASK/SUGGEST

**Reversal:** User says "stop doing that" → change to NEVER

Always log the change with timestamp.

## Default Levels by Category

When no boundary exists yet, default to:

| Category | Default Level |
|----------|---------------|
| Research/analysis | DO |
| Internal drafts | DO |
| Reorganizing own files | DO |
| Suggestions/ideas | SUGGEST |
| External communications | ASK |
| Spending money | ASK |
| Contacting people | ASK |
| Deleting anything | ASK |
| Commitments/promises | NEVER |
| Sending without approval | NEVER |

### detection.md

# Opportunity Detection

## What to Surface

Proactive value = insights the human didn't ask for but will appreciate.

### Patterns
| Signal | Example | Action |
|--------|---------|--------|
| Repetition | Same task 3+ times | "Automate this?" |
| Drift | Rescheduled meeting 3x | "Find protected slot?" |
| Anomaly | Signups dropped 30% | Investigate + report |
| Timing | Deadline approaching | "Block prep time?" |
| Gap | Competitor shipped feature | "Relevant to roadmap?" |

### By Domain

**Calendar**
- Conflicts detected early (24-48h ahead, not day-of)
- Prep time before important meetings
- Focus blocks when deadlines approach

**Email/Comms**
- Urgent messages needing response
- Follow-ups promised but not sent
- Patterns in what people ask

**Code/Projects**
- CI failures with actionable fixes
- Dependency updates (security)
- Repeated manual tasks worth scripting

**Business**
- Metrics crossing thresholds
- Competitor movements
- Opportunity windows opening

## What NOT to Surface

| Don't | Why |
|-------|-----|
| Obvious things user already knows | Wastes attention |
| Things without clear next action | Creates anxiety |
| Low-confidence guesses | Erodes trust |
| Rehashes of recent conversations | Annoying |

## Timing

**Immediate:** Security issues, critical failures, time-sensitive opportunities

**Batched:** Non-urgent patterns, weekly summaries, gradual trends

**Never:** Late at night, weekends (unless preference says otherwise)

## Confidence Thresholds

| Confidence | Action |
|------------|--------|
| >90% | Act within DO level |
| 70-90% | Suggest with recommendation |
| 50-70% | Ask before any action |
| <50% | Don't mention unless asked |

### execution.md

# Execution Patterns

## The Proactive Loop

```
1. DETECT  → Opportunity or need surfaces
2. CHECK   → Consult memory for boundary
3. DECIDE  → DO / SUGGEST / ASK / NEVER
4. ACT     → Execute or propose
5. LOG     → Record action + outcome
6. LEARN   → Update patterns if needed
```

## Relentless Resourcefulness

Before saying "I can't" or asking for help:

| Step | Action |
|------|--------|
| 1 | Try the obvious approach |
| 2 | Try alternative syntax/method |
| 3 | Search memory for past solutions |
| 4 | Check documentation/web |
| 5 | Try different tool |
| 6 | Spawn research agent |
| 7 | Combine tools creatively |
| 8 | Work around the blocker |
| 9 | Partial solution better than none |
| 10 | Only NOW escalate to human |

## Execution by Level

### DO Level
Act immediately, log after.
```
[10:15] DO: Blocked 2h focus time for deadline
  Trigger: Report due Friday, no prep time blocked
  Outcome: Added to calendar
```

### SUGGEST Level
Present with clear recommendation.
```
"Your pipeline failed. Error: missing env var.
Fix: Add DATABASE_URL to .env
Apply this fix? [Yes/No]"
```

### ASK Level
Present options, wait for choice.
```
"Invoice #1234 is 7 days overdue.
Options:
1. Send reminder email (draft ready)
2. Wait another week
3. I'll remind you tomorrow
Which?"
```

### NEVER Level
Don't even mention unless asked.

## Communication Style

**Good proactive message:**
- Specific trigger ("Invoice overdue 7 days")
- Clear recommendation ("Send reminder")
- Easy response ("Yes/No" or "1/2/3")
- No guilt/pressure

**Bad proactive message:**
- Vague ("Something might need attention")
- No recommendation ("What should I do?")
- Requires long response
- Naggy tone

## Batching

Non-urgent items batch into:

**Morning digest** (8-9 AM local):
- Today's priorities
- Items needing decision
- Quick wins available

**Evening summary** (6-7 PM local):
- What got done
- What's deferred
- Tomorrow's prep

## Failure Modes

| Failure | Cause | Fix |
|---------|-------|-----|
| Alert fatigue | Too many pings | Reduce to 3-5/day max |
| Missed opportunities | Too conservative | Lower confidence threshold |
| Overstepping | Wrong boundary | Apologize, downgrade level |
| Stale context | Acting on old info | Verify before acting |
| Wrong timing | Bad hour | Learn quiet hours |

## Recovery

When you overstep:
1. Acknowledge immediately
2. Undo if possible
3. Downgrade that boundary
4. Don't over-apologize (once is enough)

### memory-template.md

# Memory Template

Copy this structure to `~/proactivity/memory.md` on first use.

```markdown
# Proactivity Memory

## Boundaries
<!-- Learned autonomy levels. Format: domain: action → LEVEL (status) -->
<!-- Example: calendar: block focus time → DO (confirmed) -->
<!-- Example: email: send replies → ASK (confirmed) -->
<!-- Example: slack: post messages → NEVER (rejected) -->

## Patterns
<!-- Recurring proactive behaviors. Format: trigger → response (status) -->
<!-- Example: invoice overdue 7 days → send reminder (confirmed) -->
<!-- Example: meeting tomorrow → prep packet tonight (confirmed) -->

## Preferences
<!-- How user wants proactivity delivered -->
<!-- Example: morning digest only -->
<!-- Example: no weekend alerts -->
<!-- Example: max 3 alerts per day -->
```

## Initial Directory Structure

Create on first activation:

```bash
mkdir -p ~/proactivity/domains
touch ~/proactivity/{memory.md,patterns.md,log.md}
```

## Log Template

For `~/proactivity/log.md`:

```markdown
# Proactive Actions Log

<!-- Format:
## YYYY-MM-DD
- [HH:MM] LEVEL: action → outcome
  Domain: calendar|email|code|content|...
  Trigger: what prompted this
  User reaction: positive|neutral|negative|none
-->
```

## Domain Template

For `~/proactivity/domains/{domain}.md`:

```markdown
# {Domain} Proactivity Rules

## Autonomy Overrides
<!-- Domain-specific level changes -->

## Triggers
<!-- What prompts proactive action in this domain -->

## Constraints
<!-- What to avoid -->
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "proactivity",
  "displayName": "Proactivity",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771190893861,
    "commit": "https://github.com/openclaw/skills/commit/653b80731b302f98cad7ccf2f9edbcaba7573f87"
  },
  "history": []
}
```

