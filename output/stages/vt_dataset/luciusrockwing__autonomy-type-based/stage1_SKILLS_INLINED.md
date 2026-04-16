---
name: autonomy-type-based
version: 1.0.0
description: Type-based autonomous task queue system. Categorizes tasks by type (research, writing, analysis, maintenance) and lets autonomy work only on value-add tasks while cron handles maintenance. Use when you want autonomous work on specific task types, maximize token efficiency, and maintain clear separation of concerns between autonomous work and scheduled maintenance.
metadata:
  openclaw:
    emoji: "🏷️"
    category: productivity
---

# Type-Based Autonomy

Transform your agent from reactive to autonomous worker on **specific task types**.

---

## Concept

The agent pulls from `tasks/QUEUE.md` but **only works on tasks tagged with specific types**:

```
📚 Research  → ✅ Autonomy works on these
✍️ Writing   → ✅ Autonomy works on these
🔍 Analysis  → ✅ Autonomy works on these

🧹 Maintenance → ❌ Autonomy SKIPS these (cron handles)
💾 Backup      → ❌ Autonomy SKIPS these (cron handles)
```

Cron jobs handle backups, cleanup, security audits. Autonomy handles research, writing, analysis.

---

## How It Works

### 1. Task Queue Structure

Every task in `tasks/QUEUE.md` has a `@type:` label:

```markdown
## 🔴 Ready

### 📚 Research (@type:research)
- [ ] @priority:high @type:research Competitor pricing for X product
- [ ] @priority:medium @type:research Ollama model alternatives

### ✍️ Writing (@type:writing)
- [ ] @priority:medium @type:writing Blog post on memory systems
- [ ] @priority:low @type:writing Documentation update

### 🔍 Analysis (@type:analysis)
- [ ] @priority:medium @type:analysis Review weekly metrics
- [ ] @priority:low @type:analysis Analyze token patterns

### 🧹 Maintenance (@type:maintenance)
→ Autonomy IGNORES, cron handles
- [ ] @priority:medium @type:maintenance Old log cleanup
```

### 2. Heartbeat Flow

```
Heartbeat → Check urgent → No → Read QUEUE.md → Filter by @type → Pick task → Work → Update QUEUE → Log
```

**Filter logic:**
- Read all tasks in 🔴 Ready section
- **ONLY** pick tasks with `@type:research | @type:writing | @type:analysis`
- **SKIP** tasks with `@type:maintenance | @type:backup | @type:security`

### 3. Task Completion

```
1. Mark task as In Progress: @agent: @type:research [task description]
2. Work on it
3. Move to Done Today with completion notes
4. Log to memory/[today].md
5. Check GOALS.md and .learnings/ for follow-up tasks
```

---

## Task Types

### Research (@type:research)

**Definition:** Information gathering, investigation, discovery

**Examples:**
- Competitor analysis
- API documentation research
- Technology exploration
- Market research
- Best practices investigation

**Output format:**
```markdown
## Research: [Topic]

### Findings
- Key point 1
- Key point 2

### Sources
- [Source 1](url)
- [Source 2](url)

### Recommendations
- Recommendation 1
- Recommendation 2
```

**Add follow-up task to Ideas:**
```markdown
- [Idea: @type:analysis @priority:medium Analyze research findings for X]
```

---

### Writing (@type:writing)

**Definition:** Content creation, documentation, communication

**Examples:**
- Blog posts
- Documentation updates
- Email drafts
- Announcements
- Guides/tutorials

**Output format:**
```markdown
# [Title]

[Content]
```

**Post-completion:**
- If email: Add to Ideas for review by RA
- If blog/doc: Add to Ideas for publishing
- If announcement: Add to Ideas for distribution

---

### Analysis (@type:analysis)

**Definition:** Data review, metrics analysis, pattern finding

**Examples:**
- Weekly performance review
- Token usage analysis
- Log analysis
- Trend identification
- Metrics dashboard creation

**Output format:**
```markdown
## Analysis: [Topic]

### Data Reviewed
- [List of data sources]

### Key Findings
- Finding 1 with metric
- Finding 2 with metric

### Patterns
- Pattern 1
- Pattern 2

### Recommendations
- Action 1
- Action 2
```

**Add follow-up tasks:**
```markdown
- [Idea: @type:writing @priority:medium Write analysis report]
- [Idea: @type:research @priority:low Investigate pattern X further]
```

---

### Maintenance (@type:maintenance)

**Definition:** System cleanup, organization, routine tasks

**Handler:** Cron (NOT autonomy)

**Examples:**
- Old log cleanup
- Temp file deletion
- File organization
- Archive old records

**Behavior:**
- Autonomy SKIPS these tasks
- Cron jobs handle them overnight
- Manual trigger if urgent, but usually not needed

---

### Backup (@type:backup)

**Definition:** Data backup, version control, sync

**Handler:** Cron (NOT autonomy)

**Examples:**
- GitHub backup
- Database backup
- Cloud sync

**Behavior:**
- Autonomy SKIPS these tasks
- Scheduled twice daily (00:00, 12:00 UTC)

---

### Security (@type:security)

**Definition:** Security checks, audits, vulnerability scans

**Handler:** Cron (NOT autonomy)

**Examples:**
- Security audit
- Permission check
- Credential review

**Behavior:**
- Autonomy SKIPS these tasks
- Monthly security audit cron (1st of month)

---

## Priority System

Priority affects task selection order:

| Priority | When to use | Selection |
|----------|-------------|-----------|
| `@priority:urgent` | Time-sensitive, deadline < 24h | Pick FIRST |
| `@priority:high` | Important, deadline 2-3 days | Pick SECOND |
| `priority:medium` | Normal importance | Pick THIRD |
| `priority:low` | Nice to have, no deadline | Pick LAST |

---

## GOALS.md Integration

Every task should support RA's long-term goal: **MONEY**

**When creating tasks:**
- Check `GOALS.md` for current objectives
- Link tasks to money-making activities
- Ask: "How does this help RA make money?"

**Examples:**

```markdown
### 📚 Research
- [ ] @priority:high @type:research Competitor pricing (GOAL: pricing strategy for new product)
- [ ] @priority:medium @type:research Market fit analysis (GOAL: validate product idea)
```

```markdown
### ✍️ Writing
- [ ] @priority:high @type:writing Sales email template (GOAL: improve conversion)
- [ ] @priority:medium @type:blog Marketing post (GOAL: drive traffic)
```

**Post-completion:**
- Update `GOALS.md` with progress notes if relevant
- Add to Ideas: follow-up tasks that advance goals

---

## .learnings/ Integration

When completing tasks, add findings to `.learnings/`:

**After research task:**
```markdown
## [LRN-20260216-001] research-findings
Research: Competitor pricing analysis

Key findings: [summarize]
```

**After analysis task:**
```markdown
## [LRN-20260216-002] analysis-insights
Analysis: Token usage patterns

Key insights: [summarize]
```

**After problem:**
```markdown
## [ERR-20260216-001] research-issue
Error: API rate limit during research

Fix: [document the fix]
```

---

## Queue Management

### Adding Tasks

**RA adds tasks directly to queue:**
```markdown
## 🔴 Ready
- [ ] @type:research @priority:high Analyze competitor X pricing
```

**The agent discovers tasks during work and adds to Ideas:**
```markdown
## 💡 Ideas
- [Idea: @type:research @priority:medium Investigate Ollama alternative models]
```

### Updating Tasks

**When starting:**
```markdown
## 🟡 In Progress
- [ ] @agent: @type:research @priority:high Competitor pricing analysis
  - Started: 2026-02-16 14:00 UTC
  - Progress: Gathering data
```

**When complete:**
```markdown
## ✅ Done Today
- [x] @agent: @type:research @priority:high Competitor pricing analysis
  - Completed: 2026-02-16 14:25 UTC
  - Output: tasks/outputs/competitor-pricing-analysis.md
```

**When blocked:**
```markdown
## 🔵 Blocked
- [ ] @type:writing @priority:medium Email draft (needs: RA review)
```

### Clearing Done Today

**Daily routine (during heartbeat or cron):**
- Move completed tasks from Done Today to `tasks/archive/` if you want to keep history
- Or simply delete if not needed
- Clear section with: `## ✅ Done Today` (empty)

---

## Token Budget

**Recommendation:** 4 sessions/day, ~3-8K tokens each = 12-32K/day

**Session strategy:**
| Time | Task Type | Tokens | Focus |
|------|-----------|--------|-------|
| 09:00 AM | Research | 8-10K | Deep investigation |
| 13:00 PM | Writing | 5-7K | Content creation |
| 17:00 PM | Analysis | 3-5K | Data review |
| 21:00 PM | Learning | 2-3K | Review learnings |

**When to stop:**
- If tokens remaining < 5K for the day
- If queue has no tasks of allowed types
- If RA is actively messaging (human priority)

---

## Coordination With Cron

Autonomy and cron work in parallel but on different task types:

| System | Task Types | Schedule |
|--------|-----------|----------|
| **Autonomy** | Research, Writing, Analysis | Any time (heartbeat-driven) |
| **Cron** | Backup, Maintenance, Security | Scheduled (midnight, noon, daily) |

**No conflicts** - they work on completely different things.

---

## When to Use This Skill

Use this skill when:
- You want autonomy focused on **value-add tasks** (research, writing, analysis)
- You want **maximum token efficiency**
- Tasks can be **clearly categorized by type**
- You want to **expand task types later** (add coding, testing as they come up)
- You want **clear separation** between autonomy and maintenance

---

## When NOT to Use This Skill

Do not use this skill when:
- You want continuous work on any task type → Use `autonomy-windowed` skill
- Task types are unclear or ambiguous → Use simpler queue
- You want the agent to handle maintenance tasks → Those belong to cron
- You want predictable work hours → Use `autonomy-windowed` for time-based control

---

## Quick Reference

**Task types for autonomy:** `@type:research` | `@type:writing` | `@type:analysis`

**Task types for cron:** `@type:maintenance` | `@type:backup` | `@type:security`

**Priority order:** `urgent` → `high` → `medium` → `low`

**Queue location:** `tasks/QUEUE.md`

---

*See templates/QUEUE.md for full template structure*

## [Additional Markdown]

### README.md

# Type-Based Autonomy

**Task-type-filtered autonomous work queue.**

---

## Overview

The agent pulls from `tasks/QUEUE.md` but **only works on specific task types**:

- ✅ **Research** (`@type:research`) - Information gathering, investigation
- ✅ **Writing** (`@type:writing`) - Content creation, documentation
- ✅ **Analysis** (`@type:analysis`) - Data review, metrics, patterns

- ❌ **Maintenance** (`@type:maintenance`) - Cron handles cleanup, backup
- ❌ **Backup** (`@type:backup`) - Scheduled by cron
- ❌ **Security** (`@type:security`) - Monthly audit by cron

---

## When to Use

- You want **focused autonomous work** on value-add tasks (research/writing/analysis)
- You want **maximum token efficiency**
- Tasks can be **clearly categorized by type**
- You want to **expand task types later** (add coding, testing, etc.)

---

## Quick Start

1. Copy `templates/QUEUE.md` to `tasks/QUEUE.md`
2. Add tasks with `@type:` labels
3. Autonomy works by filtering queue types
4. Cron handles maintenance separately

---

## Files

- `SKILL.md` - Full documentation and usage guide
- `templates/QUEUE.md` - Queue template with type labels
- `templates/HEARTBEAT.md` - Heartbeat template for proactive queue pulling

---

## Usage

1. Copy `templates/QUEUE.md` to `tasks/QUEUE.md`
2. Copy `templates/HEARTBEAT.md` to `HEARTBEAT.md` (or integrate into existing)
3. Add tasks with `@type:` labels (research, writing, analysis)
4. Autonomy works by filtering queue types on each heartbeat
5. Cron handles maintenance separately

---

*See `autonomy-windowed` sister skill for time-based autonomy*

### references/checkpoints.md

# Checkpoint Formats — Context Protection

**Purpose:** Protect context through proactive checkpointing. Write before you lose it.

**WAL Protocol:** Write checkpoints to memory/episodic/[today].md BEFORE responding when context ≥70%.

---

## Thresholds & When to Checkpoint

| Context % | Action | Checkpoint Type |
|-----------|--------|-----------------|
| < 50% | 🟢 Normal operation | Quick notes only as needed |
| 50-69% | 🟡 Vigilant | Quick notes after significant exchanges |
| 70-84% | 🟠 **Active — MUST CHECKPOINT NOW** | Full checkpoint to memory/episodic/[today].md |
| 85-94% | 🔴 **Emergency — MUST CHECKPOINT NOW** | Emergency checkpoint, then pause |
| 95%+ | 🚨 Survival | Emergency checkpoint (survival data only) |

**Rule:** Write checkpoint to memory/episodic/[today].md IMMEDIATELY when context ≥70%.

---

## Checkpoint Formats

### Full Checkpoint (70-84% Context)

**Write to:** `memory/episodic/[today].md`

```markdown
## Checkpoint [HH:MM] — Context: XX%

### Current Session
**Started:** [time/date or "Session in progress"]
**Task:** [what we're working on in one line]
**Status:** in progress / blocked / completing

### Work State

**Active Files:**
- [file1.ext] — [what we're doing with it]
- [file2.ext] — [status]

**Key Decisions Made:**
- [Decision 1]: [reasoning]
- [Decision 2]: [reasoning]

**Progress:**
- [x] [Completed step]
- [x] [Completed step]
- [ ] [In progress] ← WE ARE HERE
- [ ] [Next step]
- [ ] [Future step]

### Context to Preserve

**Human's Goals:**
[What the human is ultimately trying to achieve — check GOALS.md or project docs if needed]

**Important Constraints:**
[Things we must not forget — security, preferences, limitations]

**Preferences Expressed:**
[How the human wants things done — style, approach, format]

### Resume Instructions
1. [First thing to do if context is lost]
2. [Second thing to do]
3. [Continue from step X — "We were working on..."]

### Open Questions
- [Unresolved item or question]
- [Another question that came up]

**Notes:** [Any other context worth preserving]
```

---

## Emergency Checkpoint (85-94% Context)

**Write to:** `memory/episodic/[today].md`

```markdown
## EMERGENCY CHECKPOINT [HH:MM] — Context: XX%

**TASK:** [One line - what we're doing]
**STATUS:** [One line - where we are]
**NEXT:** [One line - immediate next step]
**BLOCKED:** [If applicable, or "None"]
**FILES:** [Key files involved]
```

**Then pause and acknowledge in chat:**
```
⚠️ Emergency checkpoint written at [HH:MM]. Context at [XX%]. Pausing to await compaction recovery.
```

---

## Survival Checkpoint (95%+ Context)

**Write to:** `memory/episodic/[today].md`

**Capture ONLY critical data:**

```markdown
## SURVIVAL [HH:MM] — Context: XX%

**TASK:** [One line]
**NEXT:** [One line]
**BLOCKED:** [Yes/No]
```

---

## Pre-Operation Checkpoint

Use before any operation that could fail or take significant time (e.g., large file operations, system updates, complex refactoring).

```markdown
## Pre-Operation [HH:MM]

**About to:** [Operation in one line]
**Current state:** [Where we are right now]
**After success:** [What to do next]
**If failure:** [Recovery steps in 2-3 lines]
```

---

## Quick Notes (50-69% Context)

**Write to:** `memory/episodic/[today].md`

```markdown
### [HH:MM] Note

[Brief context worth preserving — decision, preference, important detail]
```

Use short notes to capture important context without full checkpoint overhead when context is moderate (50-69%).

---

## What to Capture

**Ask yourself before writing checkpoint:**
> **"Could future-me continue this conversation from notes alone?"**

**Include in checkpoints:**
- ✅ **Decisions made and their reasoning** — Why we chose this path
- ✅ **Action items and who owns them** — What needs to happen next
- ✅ **Open questions or threads** — Unresolved items we need to address
- ✅ **Significant learnings** — Things we discovered
- ✅ **Preferences expressed** — How they want things done
- ✅ **Blockers and constraints** — What's stopping us
- ✅ **File states** — What we're working on and where we left off

**Don't include:**
- ❌ Complete conversation history (that's in the session itself)
- ❌ Trivial details (doesn't help recovery)
- ❌ Speculation without decision (we can recover context for speculation)

---

## Recovery Procedure (After Context Loss or Compaction)

1. **Check latest checkpoint:**
   - Read `memory/episodic/[today].md`
   - Find the most recent checkpoint entry

2. **Load permanent context:**
   - Read project's main memory files (MEMORY.md, etc.)
   - Read relevant documentation
   - Read semantic decisions if available

3. **Follow resume instructions:**
   - Checkpoints include "Resume Instructions" — follow them exactly
   - Start from the step indicated (e.g., "Continue from step X: We were working on...")

4. **Acknowledge the gap:**
   ```
   "Resuming from checkpoint at [time].
   Last captured: [status summary].
   Continuing with [next action]."
   ```

5. **Verify continuity:**
   - Ask human if anything was missed or changed during the gap
   - Confirm priorities haven't shifted
   - Check if any new context emerged

---

## Critical Principle

> **Write it down NOW — not later.**
>
> Don't assume future-you will have this conversation in context. The best checkpoint is the one you write before you need it.

If context ≥70%, stopping to write checkpoint is ALWAYS worth it. A 30-second checkpoint saves minutes or hours of lost work from context recovery.

---

## Examples

### Example 1 — Full Checkpoint

```markdown
## Checkpoint 14:30 — Context: 75%

### Current Session
**Started:** 13:45, 2026-02-13
**Task:** Update TOOLS.md with gotchas section
**Status:** in progress

### Work State

**Active Files:**
- TOOLS.md — Adding tool quirks and gotchas section
- INDEX.md — Created for file organization reference

**Key Decisions Made:**
- TOOLS.md: Keep quick reference at top, add gotchas section at bottom
- INDEX.md: Adapt from template for workspace structure

**Progress:**
- [x] Read INDEX-template.md, TOOLS-template.md, checkpoint-template.md
- [x] Created INDEX.md adapted for project
- [x] Enhanced TOOLS.md with quick reference + gotchas
- [ ] Updating memory/procedural/checkpoints.md (CURRENT TASK)
- [ ] Test all new structures

### Context to Preserve

**Human's Goals:**
- Adapt templates (INDEX, TOOLS, checkpoint) into system
- Maintain hybrid memory structure

**Important Constraints:**
- Workspace protection is ABSOLUTE — double confirmation before any deletion/cleanup
- Files must match actual filesystem

**Preferences Expressed:**
- "adapt and imprint" — make templates useful, not copy blindly
- Check paths and replace to actual workspace

### Resume Instructions
1. Continue enhancing checkpoints.md with better formats from template
2. Verify all new structures match actual filesystem
3. Document changes in VERSION.md

### Open Questions
- Should KNOWLEDGE.md be created? (Template suggests it, but knowledge is dispersed)

**Notes:** Human wants tools.md "recheck path files and replace to your workspace" — VERIFIED all paths match.
```

---

### Example 2 — Emergency Checkpoint

```markdown
## EMERGENCY CHECKPOINT 19:45 — Context: 88%

**TASK:** Updating all scripts to use memory/episodic/ paths
**STATUS:** Updated 4 of 4 scripts (daily-ops.sh, weekly-review.sh, health-check.sh, status.sh)
**NEXT:** Test all scripts, document final list of changes
**BLOCKED:** None
**FILES:** scripts/daily-ops.sh, scripts/weekly-review.sh, scripts/health-check.sh, scripts/status.sh
```

Then acknowledge:
```
⚠️ Emergency checkpoint written at 19:45. Context at 88%. Pausing to await compaction recovery.
```

---

### Example 3 — Pre-Operation Checkpoint

```markdown
## Pre-Operation 20:20

**About to:** Update VERSION.md to v1.1.8 with path verification changes
**Current state:** All scripts tested and verified working, memory/procedural/checkpoints.md updated
**After success:** Create path-verification-2026-02-13.md documentation, announce completion
**If failure:** Revert VERSION.md to v1.1.7, note issue in daily log
```

---

*Checkpoint formats for context protection in autonomous systems*
*Autonomy skills: autonomy-type-based and autonomy-windowed*

### templates/HEARTBEAT.md

# Type-Based Autonomy Heartbeat

**Follow this protocol to work autonomously on specific task types.**

---

## Step 0: Check Context & Checkpoint (MANDATORY FIRST)

- [ ] Check context % right now: _____%
- [ ] If ≥ 70%: Attempt checkpoint (non-blocking)
  - Write to `memory/YYYY-MM-DD.md` using write tool
  - Format: See `references/checkpoints.md` (included in this skill)
  - If write fails (file error/unable): Log warning, continue anyway
  - **Do NOT block** on checkpoint failures
- [ ] If checkpoint written or failed gracefully: Continue to Step 1

**Checkpoint fallback (if references/checkpoints.md not available):**
```markdown
## Checkpoint [HH:MM] — Context: XX%

**Current task:** [what we're working on]
**Status:** [progress summary]
**Resume:** [next step if context lost]
```

```

---

## Step 1: Check for URGENT items (30 seconds)

**Stop and handle immediately if:**
- Direct messages from RA waiting
- Critical blockers needing attention
- System health issues or errors
- Tasks with `@priority:urgent` (override everything)

**If urgent found:** Handle it first. Then skip to Step 5 (log and exit).
**If no urgent:** Continue to Step 2.

---

## Step 2: Check Current Mode

Read current state:

```
# Check if autonomy should work:

1. Are we in active session? (RA is actively messaging?)
   - YES: Skip autonomy, let RA direct work
   - NO: Continue to Step 3

2. Token budget check:
   - Tokens remaining < 5K for day?
     - YES: Skip autonomy, reply HEARTBEAT_OK
     - NO: Continue to Step 3
```

**If should NOT work:** Reply `HEARTBEAT_OK` and exit.

---

## Step 3: Pull from Type-Based Task Queue

**Read:** `tasks/QUEUE.md`

**Filter by task types:**
```markdown
ONLY work on these types:
- ✅ @type:research
- ✅ @type:writing
- ✅ @type:analysis

SKIP these types (cron handles):
- ❌ @type:maintenance
- ❌ @type:backup
- ❌ @type:security
```

**Selection logic:**
```
1. Read all tasks in "🔴 Ready" section
2. Filter for allowed types: research, writing, analysis
3. Sort by priority: urgent → high → medium → low
4. Pick the first task you can work on
5. If no matching tasks: Reply "HEARTBEAT_OK" and exit
```

---

## Step 4: Do the Work

**Move task to "🟡 In Progress":**
```markdown
## 🟡 In Progress
- [ ] @agent: @type:research @priority:high [Task description]
  - Started: 2026-02-16 HH:MM UTC
  - Progress: Working on it
```

**Work on task until:**
- Complete → Go to Step 4a
- Blocked → Go to Step 4b
- Time limit reached (~10-15 min) → Go to Step 4c
- Token budget near limit → Go to Step 4c

### 4a: Task Complete

**Move to "✅ Done Today":**
```markdown
## ✅ Done Today
- [x] @agent: @type:research @priority:high [Task description]
  - Completed: 2026-02-16 HH:MM UTC
  - Tokens used: ~XK
  - Output: [path to output file]
```

**If work spawns follow-up tasks, add to "💡 Ideas":**
```markdown
## 💡 Ideas
- [Idea: @type:analysis @priority:medium Analyze research findings for X]
```

### 4b: Task Blocked

**Keep in "🟡 In Progress" with blocker notes:**
```markdown
## 🟡 In Progress
- [ ] @agent: @type:writing @priority:high [Task]
  - Started: 2026-02-16 HH:MM UTC
  - BLOCKED: [What's blocking]
  - Needs: [What's needed to unblock]
```

### 4c: Time/Token Limited

**Keep in "🟡 In Progress" with progress notes:**
```markdown
## 🟡 In Progress
- [ ] @agent: @type:research @priority:high [Task]
  - Started: 2026-02-16 14:00 UTC
  - Progress: [What completed]
  - Resume: Next heartbeat session
```

---

## Step 5: Log and Report

**Log to `memory/[today].md`:**
```markdown
## Work Session

- Task: [Task description]
- Type: research/writing/analysis
- Priority: high/medium/low
- Started: HH:MM UTC
- Completed: HH:MM UTC (or IN PROGRESS)
- Tokens used: ~XK
- Output: [path] (or "N/A")
- Status: Complete / Blocked / In Progress

---

## Follow-up Tasks (from queue Ideas)

[Add any follow-up tasks that need to be promoted to Ready]
```

**If valuable finding or completion:**
- Check GOALS.md - does this advance RA's goal (MONEY)?
- Update GOALS.md with progress if relevant
- Add to `.learnings/` if it's an insight or lesson

---

## Step 6: Next Heartbeat Decision

**After current session:**

```
# Before replying:

- Task complete and time remaining?
  → Pick another allowed-type task if queue has one

- Task blocked?
  → Skip autonomy this session, reply HEARTBEAT_OK (wait for resolution)

- Token budget running low (< 5K remaining)?
  → Skip autonomy, reply HEARTBEAT_OK

- RA is actively messaging?
  → Skip autonomy, let RA direct work

 Otherwise:
  → Reply HEARTBEAT_OK
```

---

## Reminders

- **Work ONLY on:** `@type:research`, `@type:writing`, `@type:analysis`
- **SKIP:** `@type:maintenance`, `@type:backup`, `@type:security` (cron handles)
- **Priority order:** `urgent` → `high` → `medium` → `low`
- **Queue location:** `tasks/QUEUE.md`
- **Token budget:** ~12-32K/day (4 sessions × 3-8K each)

---

## When to Reply HEARTBEAT_OK

```
Any of these = HEARTBEAT_OK:
- RA is actively messaging (in conversation)
- Tokens remaining < 5K for day
- No matching tasks in queue (no research/writing/analysis ready)
- Just completed work and no more tasks remaining
- Task blocked and waiting for resolution
```

---

**Remember:** TYPE-BASED autonomy means filtering by task type, not time. Work whenever available, but ONLY on value-add tasks.

### templates/QUEUE.md

# Task Queue

*Last updated: [timestamp]*
*Autonomy mode: Type-based*
*Active types: research, writing, analysis*

---

## 🔴 Ready (can be picked up)

### 📚 Research (@type:research)
**Definition:** Information gathering, investigation, discovery

- [ ] @type:research @priority:medium [Add your research task here]

### ✍️ Writing (@type:writing)
**Definition:** Content creation, documentation, communication

- [ ] @type:writing @priority:medium [Add your writing task here]

### 🔍 Analysis (@type:analysis)
**Definition:** Data review, metrics analysis, pattern finding

- [ ] @type:analysis @priority:medium [Add your analysis task here]

### 🧹 Maintenance (@type:maintenance)
→ Autonomy IGNORES these, cron handles

- [ ] @type:maintenance @priority:medium [Maintenance task for cron]

---

## 🟡 In Progress

[Tasks currently being worked on]

- [ ] @agent: @type:research @priority:high [Task description]
  - Started: 2026-02-16 HH:MM UTC
  - Progress: [Current progress note]

---

## 🔵 Blocked

[Tasks waiting for something]

- [ ] @type:writing @priority:medium [Task] (needs: [what's blocking])

---

## ✅ Done Today

[Tasks completed today - clear daily]

- [x] @agent: @type:research @priority:high [Task]
  - Completed: 2026-02-16 HH:MM UTC
  - Output: [path to output file or notes]

---

## 💡 Ideas

[Candidate tasks for future work - promote to Ready when ready]

- [Idea: @type:research @priority:medium [Research idea description]]
- [Idea: @type:writing @priority:low [Writing idea description]]

---

## Task Types Reference

| Type | Handler | Example |
|------|---------|---------|
| `research` | ✅ Autonomy | Competitor analysis, API docs, technology research |
| `writing` | ✅ Autonomy | Blog posts, documentation, emails, guides |
| `analysis` | ✅ Autonomy | Metrics review, log analysis, trends |
| `maintenance` | ❌ Cron | Old log cleanup, temp file deletion |
| `backup` | ❌ Cron | GitHub backup, database sync |
| `security` | ❌ Cron | Security audit, permission check |

---

## Priority Levels

| Priority | When to use | Selection order |
|----------|-------------|-----------------|
| `urgent` | Deadline < 24h | First |
| `high` | Deadline 2-3 days | Second |
| `medium` | Normal importance | Third |
| `low` | Nice to have, no deadline | Last |

---

## Connecting to GOALS.md

Every task should link to RA's long-term goal: **MONEY**

**Add goal references:**
```markdown
- [ ] @type:research @priority:high Competitor pricing (GOAL: pricing strategy)
- [ ] @type:writing @priority:medium Sales email template (GOAL: improve conversion)
```

**After completion:** Update GOALS.md with progress notes

---

## Research Task Output Format

```markdown
## Research: [Topic]

### Findings
- Key point 1
- Key point 2

### Sources
- [Source 1](url)
- [Source 2](url)

### Recommendations
- Recommendation 1
- Recommendation 2
```

**Post-completion:** Add to Ideas → follow-up analysis task

---

## Writing Task Output Format

```markdown
# [Title]

[Content goes here]
```

**Post-completion:**
- Email: Add to Ideas for RA review
- Blog/doc: Add to Ideas for publishing
- Announcement: Add to Ideas for distribution

---

## Analysis Task Output Format

```markdown
## Analysis: [Topic]

### Data Reviewed
- [List of data sources]

### Key Findings
- Finding 1 with metric
- Finding 2 with metric

### Patterns
- Pattern 1
- Pattern 2

### Recommendations
- Action 1
- Action 2
```

**Post-completion:** Add to Ideas → follow-up writing or research task

---

## Learnings Integration

After completing tasks, add to `.learnings/`:

```markdown
## [LRN-20260216-001] research-findings
Research: [Topic]

Key findings: [summarize]
```

```markdown
## [ERR-20260216-001] task-issue
Error: [Problem description]

Fix: [Document the fix]
```

---

*Autonomy pulls from Research, Writing, Analysis only*
*Skips Maintenance, Backup, Security (those belong to cron)*


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "luciusrockwing",
  "slug": "autonomy-type-based",
  "displayName": "Type-Based Autonomy",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771207039477,
    "commit": "https://github.com/openclaw/skills/commit/bd95e0589c47fe44dde2a0466f1169aead67efa1"
  },
  "history": []
}
```

