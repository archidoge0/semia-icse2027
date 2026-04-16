---
name: dory-memory
description: File-based memory system for AI agents that forget between sessions. Implements the "Dory-Proof" pattern for continuity across context resets. Use when setting up agent memory, building workspace structure, implementing task tracking, or preventing context-loss errors. Triggers on "memory system", "remember between sessions", "Dory pattern", "agent continuity", or "workspace setup".
---

# Dory-Proof Memory System

AI agents forget everything between sessions. This skill implements a file-based memory system that survives context resets.

## Core Principle

**Text > Brain.** Write everything down. Files are memory. The agent only "remembers" what's on disk.

## The Dory-Proof Pattern (Critical)

When the user gives a task:
1. **IMMEDIATELY** write their EXACT WORDS to `state/ACTIVE.md`
2. Then interpret what it means
3. Then do the work
4. Mark complete when done

**Why:** Paraphrasing introduces drift. Exact words preserve intent across context flushes.

## Workspace Structure

```
workspace/
├── AGENTS.md        # Operating rules (system file, don't rename)
├── SOUL.md          # Identity + personality
├── USER.md          # About the human
├── MEMORY.md        # Curated long-term memory (<10KB)
├── LESSONS.md       # "Never again" safety rules
├── TOOLS.md         # Tool-specific notes
│
├── state/           # Active state (check every session)
│   ├── ACTIVE.md    # Current task (exact user words)
│   ├── HOLD.md      # Blocked items (check before acting!)
│   ├── STAGING.md   # Drafts awaiting approval
│   └── DECISIONS.md # Recent choices with timestamps
│
├── memory/          # Historical
│   ├── YYYY-MM-DD.md
│   ├── recent-work.md
│   └── archive/
│
└── ops/             # Operational
    └── WORKSPACE-INDEX.md
```

## Boot Sequence (Every Session)

1. Read `state/HOLD.md` — what's BLOCKED
2. Read `state/ACTIVE.md` — current task
3. Read `state/DECISIONS.md` — recent choices
4. Read `memory/recent-work.md` — last 48 hours
5. Read `MEMORY.md` — long-term (main session only)

Output status line after boot:
```
📋 Boot: ACTIVE=[task] | HOLD=[n] items | STAGING=[n] drafts
```

## State File Formats

### state/ACTIVE.md
```markdown
## Current Instruction
**User said:** "[exact quote]"
**Interpretation:** [what you think it means]
**Status:**
- [ ] Step 1
- [ ] Step 2
```

### state/HOLD.md
```markdown
[YYYY-MM-DD HH:MM | session] Item — reason blocked
```
**ALL agents must check before acting on anything that looks ready.**

### state/DECISIONS.md
```markdown
[YYYY-MM-DD HH:MM | session] Decision made
```

## Conflict Resolution

When files conflict, priority (highest first):
1. **state/HOLD.md** — blocks override all
2. **state/ACTIVE.md** — current instruction
3. **state/DECISIONS.md** — recent choices
4. **AGENTS.md** — general rules

## Memory Scoring (Before Saving to MEMORY.md)

Score on 4 axes (0–3 each):

| Axis | 0 | 1 | 2 | 3 |
|------|---|---|---|---|
| Longevity | Gone tomorrow | Weeks | Months | Years+ |
| Reuse | One-off | Occasional | Frequent | Every session |
| Impact | Trivial | Nice to know | Changes outputs | Changes decisions |
| Uniqueness | Obvious | Slightly helpful | Hard to rederive | Impossible without |

**Save if:** Total ≥ 8, OR any axis = 3 AND total ≥ 6.

## Quick Setup

Copy template files from `assets/templates/` to your workspace:
```bash
cp -r skills/dory-memory/assets/templates/* ~/.openclaw/workspace/
```

Then customize SOUL.md and USER.md for your agent.

## References

- `references/IMPLEMENTATION-GUIDE.md` — Full setup walkthrough
- `references/ANTI-PATTERNS.md` — Common mistakes to avoid

## [Additional Markdown]

### assets/templates/LESSONS.md

# LESSONS.md — Hard-Won Rules

> "Never again" rules. Check before risky operations.

---

## Format

```
### [Incident Name] — [Date]
**What happened:** Brief description
**Why:** Root cause
**Rule:** What to do differently
```

---

## Safety Rules

### General
- `trash` > `rm` (recoverable deletes)
- Ask before external actions (emails, posts, sends)
- Check state/HOLD.md before acting on "ready" items

### Cron Safety
- Never use isolated agentTurn for social media posting
- One-shot "at" jobs are dangerous (all fire on restart)
- For scheduled posts: use main session "ask first" pattern

---

## Incidents

[none yet — add incidents as they happen]

---

*Updated: [timestamp]*

### assets/templates/memory/recent-work.md

# Recent Work — Last 48 Hours

> Updated by all agents (main, cron, sub-agents) after producing deliverables.
> Check this FIRST when user references recent work.

---

## [Today's Date]

### [Project Name] — [STATUS]
- **Path:** `path/to/files/`
- **What:** Brief description of what was built
- **Next:** What's remaining

---

*Updated: [timestamp]*

### assets/templates/ops/WORKSPACE-INDEX.md

# WORKSPACE-INDEX.md — Map of the Workspace

---

## Core Files (Root) — SYSTEM FILES

**OpenClaw injects these every session. Do not rename or move.**

| File | Purpose |
|------|---------|
| AGENTS.md | Operating rules |
| SOUL.md | Identity + personality |
| IDENTITY.md | Agent name, vibe, emoji |
| USER.md | About the human |
| TOOLS.md | Tool-specific notes |
| HEARTBEAT.md | Proactive check routines |
| MEMORY.md | Long-term curated memory |
| LESSONS.md | Safety rules (custom) |

---

## State Files (`state/`)

| File | Purpose |
|------|---------|
| ACTIVE.md | Current task (user's exact words + interpretation) |
| HOLD.md | Blocked items — check before acting |
| STAGING.md | Drafts awaiting approval |
| DECISIONS.md | Recent choices with timestamps |

---

## Memory (`memory/`)

| File | Purpose |
|------|---------|
| YYYY-MM-DD.md | Daily logs |
| recent-work.md | Last 48 hours of deliverables |
| archive/ | Archived logs and memory |

---

## Ops Files (`ops/`)

| File | Purpose |
|------|---------|
| WORKSPACE-INDEX.md | This file — workspace map |

---

*Updated: [timestamp]*

### assets/templates/state/ACTIVE.md

# ACTIVE.md — Current Task

> Write the user's **exact words** here BEFORE interpreting. This is the Dory-proof pattern.

---

## Current Instruction

**User said:** [none yet]

**Interpretation:** [waiting for task]

**Status:**
- [ ] Waiting for instruction

---

*Updated: [timestamp]*

### assets/templates/state/DECISIONS.md

# DECISIONS.md — Recent Choices

> Record significant decisions with timestamps. Helps resolve conflicts and maintain continuity.

---

## Format

```
[YYYY-MM-DD HH:MM | session] Decision made
```

---

## Recent Decisions

[none]

---

*Updated: [timestamp]*

### assets/templates/state/HOLD.md

# HOLD.md — Blocked Items

> Items here are BLOCKED. All agents must check this file before acting on anything that looks ready.

---

## Format

```
[YYYY-MM-DD HH:MM | session] Item — reason blocked
```

---

## Currently Blocked

[none]

---

*Updated: [timestamp]*

### assets/templates/state/STAGING.md

# STAGING.md — Drafts Awaiting Approval

> Content here would be lost on context flush. Preserve drafts until published or rejected.

---

## Format

```
### [Item Name]
**Created:** YYYY-MM-DD
**Status:** draft | pending review | approved | rejected
**Location:** path/to/file.md

Brief description of what's staged.
```

---

## Currently Staged

[none]

---

*Updated: [timestamp]*

### references/ANTI-PATTERNS.md

# Anti-Patterns (What NOT to Do)

## 1. The Paraphrase Trap

**Bad:**
```
User: "Revise to 37 and map it to that timing"
Agent thinks: "I'll update the scene count"
```

**Good:**
```
User: "Revise to 37 and map it to that timing"
Agent writes to ACTIVE.md: "Revise to 37 and map it to that timing"
Then interprets and acts.
```

Paraphrasing loses nuance. "37" might mean something specific the user will remember but you won't after a context flush.

## 2. Mental Notes

**Bad:** "I'll remember to check on that tomorrow."

**Good:** Write it to state/HOLD.md or schedule a cron job.

You have no memory. Mental notes vanish on context reset.

## 3. MEMORY.md Bloat

**Bad:** Saving every conversation detail to MEMORY.md.

**Good:** Use the scoring framework. Most things go in daily logs, not long-term memory.

MEMORY.md should stay under 10KB. It's curated, not comprehensive.

## 4. Skipping HOLD.md Checks

**Bad:** Seeing a task that looks ready and acting on it.

**Good:** Always check state/HOLD.md first. Items there are blocked for a reason.

The Feb 5 Incident happened because an agent acted on "ready" content without checking holds.

## 5. Renaming System Files

**Bad:** Renaming AGENTS.md to PLAYBOOK.md because it sounds better.

**Good:** Keep system file names exactly as OpenClaw expects.

OpenClaw injects specific files by name. Renaming them breaks injection.

## 6. Isolated Cron for External Actions

**Bad:** Using isolated agentTurn cron jobs to post to social media.

**Good:** Use main session systemEvent with "ask first" pattern for anything external.

Isolated sessions can't ask for approval. One-shot jobs are dangerous (all fire on restart).

## 7. Acting Without Context

**Bad:** Answering questions about prior work from memory.

**Good:** Run memory_search first, then memory_get for specific lines.

You don't remember prior work. You have to look it up every time.

## 8. Overloading ACTIVE.md

**Bad:** Tracking 10 parallel tasks in ACTIVE.md.

**Good:** ACTIVE.md is the ONE current task. Use STAGING.md or project files for parallel work.

Focus prevents drift.

### references/IMPLEMENTATION-GUIDE.md

# Implementation Guide

## Phase 1: Create Folder Structure

```bash
cd ~/.openclaw/workspace
mkdir -p state memory/archive ops
```

## Phase 2: Create State Files

### state/ACTIVE.md
```markdown
# ACTIVE.md — Current Task

> Write the user's **exact words** here BEFORE interpreting.

---

## Current Instruction

**User said:** [none yet]

**Interpretation:** [waiting for task]

**Status:**
- [ ] Waiting for instruction

---

*Updated: [timestamp]*
```

### state/HOLD.md
```markdown
# HOLD.md — Blocked Items

> Items here are BLOCKED. All agents must check before acting.

## Format
```
[YYYY-MM-DD HH:MM | session] Item — reason blocked
```

## Currently Blocked

[none]

---

*Updated: [timestamp]*
```

### state/STAGING.md
```markdown
# STAGING.md — Drafts Awaiting Approval

> Content here would be lost on context flush. Preserve drafts until published.

## Format
```
### [Item Name]
**Created:** YYYY-MM-DD
**Status:** draft | pending | approved | rejected
**Location:** path/to/file.md
```

## Currently Staged

[none]

---

*Updated: [timestamp]*
```

### state/DECISIONS.md
```markdown
# DECISIONS.md — Recent Choices

> Record significant decisions with timestamps.

## Format
```
[YYYY-MM-DD HH:MM | session] Decision made
```

## Recent Decisions

[none]

---

*Updated: [timestamp]*
```

## Phase 3: Create Ops Files

### ops/WORKSPACE-INDEX.md
```markdown
# WORKSPACE-INDEX.md — Map of the Workspace

## Core Files (Root)

| File | Purpose |
|------|---------|
| AGENTS.md | Operating rules |
| SOUL.md | Identity + personality |
| USER.md | About the human |
| MEMORY.md | Long-term memory |
| LESSONS.md | Safety rules |
| TOOLS.md | Tool notes |

## State Files (state/)

| File | Purpose |
|------|---------|
| ACTIVE.md | Current task |
| HOLD.md | Blocked items |
| STAGING.md | Drafts |
| DECISIONS.md | Choices |

## Memory (memory/)

| File | Purpose |
|------|---------|
| YYYY-MM-DD.md | Daily logs |
| recent-work.md | Last 48 hours |
| archive/ | Old logs |
```

## Phase 4: Update AGENTS.md

Add to your AGENTS.md:

```markdown
## Boot Sequence

Before doing anything:
1. Read `state/HOLD.md` — blocked items
2. Read `state/ACTIVE.md` — current task
3. Read `state/DECISIONS.md` — recent choices
4. Read `memory/recent-work.md` — last 48 hours

## 🐠 Dory-Proof Pattern

When user gives a task:
1. **IMMEDIATELY** write EXACT WORDS to `state/ACTIVE.md`
2. Then interpret
3. Then do the work
4. Mark complete when done
```

## Phase 5: Create memory/recent-work.md

```markdown
# Recent Work — Last 48 Hours

> Updated by all agents after producing deliverables.

## [Today's Date]

### [Project Name] — [STATUS]
- **Path:** `path/to/files/`
- **What:** Brief description
- **Next:** What's remaining
```

## Phase 6: Test the System

1. Give a task
2. Verify ACTIVE.md captures exact words
3. Complete the task
4. Verify recent-work.md updated
5. Simulate context flush (new session)
6. Verify boot sequence reads state correctly

## Maintenance

### Daily
- Update memory/YYYY-MM-DD.md with significant events
- Update recent-work.md after deliverables

### Weekly
- Archive daily logs older than 7 days
- Prune MEMORY.md if over 10KB
- Review HOLD.md for stale blocks

### On Incidents
- Add to LESSONS.md immediately
- Include: what happened, why, prevention


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "justinhartbiz",
  "slug": "dory-memory",
  "displayName": "Dory-Proof Memory System",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770515052867,
    "commit": "https://github.com/openclaw/skills/commit/8639da1ab4b4458bc08d26cf302121067f912a01"
  },
  "history": []
}
```

