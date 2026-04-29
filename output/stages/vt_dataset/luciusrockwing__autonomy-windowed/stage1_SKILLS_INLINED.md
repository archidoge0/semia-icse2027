---
name: autonomy-windowed
version: 1.0.0
description: Time-windowed autonomous task queue. Autonomy works only during specific time windows (e.g., 8 AM - 8 PM UTC), while cron jobs run overnight. Separates concerns by time - day = autonomy, night = maintenance. Use when you want predictable work schedule, controlled token budget, and clear temporal separation between autonomous work and scheduled maintenance.
metadata:
  openclaw:
    emoji: "⏰"
    category: productivity
---

# Windowed Autonomy

Transform your agent from reactive to autonomous worker during **specific time windows**.

---

## Concept

The agent works autonomously **only during defined time windows**. Outside windows, the agent only replies `HEARTBEAT_OK`. Cron jobs run overnight when autonomy is disabled.

```
🌙 Overnight (10 PM - 8 AM UTC):  Autonomy OFF
☀️ Daytime (8 AM - 10 PM UTC):   Autonomy ON
```

**Clear separation:** Day = work on queue, Night = cron maintenance

---

## How It Works

### 1. Time Windows

Define active windows in `tasks/QUEUE.md`:

```markdown
## ⏰ Autonomy Windows

- 🌙 Overnight: 20:00 - 08:00 UTC → Autonomy OFF
- ☀️ Daytime: 08:00 - 20:00 UTC → Autonomy ON
```

### 2. Heartbeat Flow

**During Active Window:**
```
Heartbeat → Check urgent → No → Read QUEUE → Pick task → Work 15-30 min → Update QUEUE → Log
```

**Outside Active Window:**
```
Heartbeat → Check urgent → No → Reply "HEARTBEAT_OK" → Sleep
```

**Urgent Override:**
```
Heartbeat → Check urgent → YES → Work immediately (even outside window)
```

### 3. Window Transitions

**Window Opens (8:00 AM):**
- Autonomous mode enabled
- Start pulling from queue
- Log to `tasks/MODE_HISTORY.md`: "Window opened"

**Window Closes (8:00 PM):**
- Autonomous mode disabled
- Wrap up current task if in progress
- Log transition: "Window closed"
- Switch to standby mode (HEARTBEAT_OK only)

---

## Schedule Examples

| Time | Activity | Mode |
|------|----------|------|
| 00:00 | GitHub backup (cron) | Overnight (no autonomy) |
| 02:00 | Heartbeat check | Standby (HEARTBEAT_OK) |
| 03:00 | Temp cleanup (cron) | Overnight (no autonomy) |
| 08:00 | Window opens | ✅ Autonomy ON |
| 09:00 | Work on task | Autonomy |
| 12:00 | GitHub backup (cron) | Autonomy (pause for backup) |
| 14:00 | Work on task | Autonomy |
| 20:00 | Window closes | ❌ Autonomy OFF |
| 23:00 | Daily ops + memory (cron) | Overnights (no autonomy) |

---

## Queue Structure

```markdown
# Task Queue

## ⏰ Autonomy Windows
- 🌙 Overnight: 20:00 - 08:00 UTC → Autonomy OFF
- ☀️ Daytime: 08:00 - 20:00 UTC → Autonomy ON

---

## 🔴 Ready (can be picked up during windows)
- [ ] @priority:high [Task description]
- [ ] @priority:medium [Task description]

## 🟡 In Progress
- [ ] @agent: @priority:high [Task description]
  - Started: 2026-02-16 14:00 UTC

## 🔵 Blocked
- [ ] @priority:medium [Task] (needs: [what's blocking])

## ✅ Done Today
- [x] @agent: @priority:high [Task]
  - Completed: 2026-02-16 14:25 UTC

## 💡 Ideas
- [Idea for future work]
```

---

## Priority System

Priority affects task selection order during windows:

| Priority | When to use | Selection |
|----------|-------------|-----------|
| `@priority:urgent` | Time-sensitive, deadline < 6h | Pick FIRST, even outside window |
| `@priority:high` | Important, deadline 24h | Pick first in window |
| `@priority:medium` | Normal importance | Pick second in window |
| `@priority:low` | Nice to have | Pick last in window |

---

## Window Types

### Full Day Window (Default)

**Active:** 8 AM - 8 PM UTC (12 hours)

**Use when:**
- youris available during these hours
- Tasks are not time-sensitive
- Want predictable work schedule

**Heartbeat frequency:** Every 2 hours (6 sessions/day)

### Extended Window

**Active:** 6 AM - 10 PM UTC (16 hours)

**Use when:**
- Want more work hours
- yourhas varied schedule

**Heartbeat frequency:** Every 2 hours (8 sessions/day)

### Limited Window

**Active:** 10 AM - 6 PM UTC (8 hours)

**Use when:**
- Want controlled token budget
- yourhas focused availability

**Heartbeat frequency:** Every 2-3 hours (3-4 sessions/day)

---

## Token Budget

**Recommended:** 4-6 sessions/day, ~5-10K tokens each = 20-60K/day

**Session strategy:**

| Window Type | Sessions/day | Tokens | Schedule |
|------------|--------------|--------|----------|
| Full Day (12h) | 6 | 30-60K | Every 2 hours |
| Extended (16h) | 8 | 40-80K | Every 2 hours |
| Limited (8h) | 4 | 20-40K | Every 2-3 hours |

**When to stop:**
- Window closes (time-based)
- Tokens remaining < 5K
- Queue empty
- youris actively messaging (human priority)

---

## Urgent Tasks Override

**Definition:** Tasks that cannot wait for window to open

**Add to queue with `@priority:urgent`:**
```markdown
## 🔴 Ready
- [ ] @priority:urgent Emergency: [task description]
```

**Behavior:**
- Autonomy works **immediately**, even if outside window
- Override all other considerations
- Complete urgent task, then check window status

---

## Wrapping Up When Window Closes

**If in middle of task when window closes:**

1. Check task progress:
   - If > 80% complete → Finish it
   - If < 80% complete → Save progress, move to In Progress, stop

2. Save state:
```markdown
## 🟡 In Progress
- [ ] @agent: @priority:high [Task description]
  - Started: 2026-02-16 19:30 UTC
  - Progress at window close: Completed X section, need to do Y
  - Resume: 2026-02-17 08:00 UTC (next window)
```

3. Log to `tasks/MODE_HISTORY.md`:
```markdown
## [2026-02-16 20:00 UTC] Window Closed
Status: Task in progress (60% complete)
Action: Saved state, will resume in next window
```

---

## Mode History Tracking

File: `tasks/MODE_HISTORY.md`

```markdown
# Window Mode Transitions

## [2026-02-16 08:00 UTC] Window Opened
Mode: Daytime window
Queue state: 3 tasks ready
Expected sessions: 6

## [2026-02-16 20:00 UTC] Window Closed
Mode: Overnight (standby)
Sessions completed: 5
Tasks completed: 4
Tasks remaining: 1 (in progress, resume tomorrow)

## [2026-02-17 08:00 UTC] Window Opened
Mode: Daytime window
Resumed task in progress
```

---

## Coordinating With Cron

**Daytime (Autonomy ON):**
- Light cron runs fine (Ollama monitor, disk check) - no conflict
- Heavy cron (backup) - autonomy pauses during execution

**Overnight (Autonomy OFF):**
- All cron jobs run freely
- No autonomy conflicts

**Cron schedule:**

| Time | Cron Job | Autonomy Mode |
|------|----------|---------------|
| Every 5 min | Ollama monitor | Any (low impact) |
| Every hour | Disk check | Any (low impact) |
| 00:00 | GitHub backup | OFF (overnight) |
| 03:00 | Temp cleanup | OFF (overnight) |
| 08:00 | Window opens | ON |
| 12:00 | GitHub backup | ON (pause during) |
| 14:00 | Daily ops + memory (Sun) | ON (pause during) |
| 20:00 | Window closes | OFF (overnight) |
| 23:00 | Daily ops + memory | OFF (overnight) |

---

## GOALS.md Integration

Link queue tasks to RA's long-term goal: **MONEY**

**Add goal references:**
```markdown
- [ ] @priority:high Competitor pricing analysis (GOAL: monetization strategy)
- [ ] @priority:medium Write sales email template (GOAL: improve conversion)
```

**Work toward goals during windows:**
- Research tasks during early window (fresh energy)
- Writing tasks during mid window (flow state)
- Review tasks during late window (wind down)

---

## .learnings/ Integration

After completing tasks, add findings to `.learnings/`:

```markdown
## [LRN-20260216-001] task-completion
Task: [Task description]

Completed during: Daytime window (14:00-14:25 UTC)
Tokens used: 8K

Key findings: [summarize]
```

---

## Daily Routine

### Window Opens (8:00 AM)

1. Check queue for tasks in 🔴 Ready
2. Pick highest priority task
3. Work 15-30 minutes
4. Update queue (In Progress or Done)

### During Window (9 AM - 8 PM)

1. Every 2 hours: heartbeat, check queue
2. Work on next highest priority task
3. Update queue after completion
4. Log progress to memory/[today].md

### Window Closes (8:00 PM)

1. Check if task in progress
2. If yes: Save progress or finish if close
3. Move to Done Today or keep in In Progress
4. Log transition `tasks/MODE_HISTORY.md`
5. Switch to standby (HEARTBEAT_OK only)

### Overnight (8 PM - 8 AM)

1. Every heartbeat: Check urgent only
2. If no urgent: Reply HEARTBEAT_OK
3. Cron jobs run freely
4. No autonomous work

---

## Task Output Format

```markdown
## Task: [Title]

**Completed during:** [Window type] [Time range]
**Duration:** X minutes
**Tokens:** YK

### Work Done
[Describe what was accomplished]

### Output
[Attach output file or content]

### Next Steps
[What to do next - add to Ideas if task spawns follow-up]
```

---

## Evolving Over Time

**The "slowly evolve" approach:**

This mode allows The agent to **gradually take on more work**:

**Week 1-2:**
- Conservative: 4 sessions/day, limited window
- Monitor performance, adjust schedule

**Week 3-4:**
- Expand: 6 sessions/day, extended window if needed
- Add more task types to queue

**Month 2:**
- Optimize: Tailor window to RA's actual schedule and peak productivity times
- Adjust based on what yourfinds valuable

**Key:** Start small, expand based on feedback and results.

---

## When to Use This Skill

Use this skill when:
- You want **predictable work schedule**
- You want autonomy to work during **specific hours**
- Tasks are **not time-sensitive** (can wait for window)
- You want **clear temporal separation** between autonomy and maintenance
- You're okay with "slowly evolving" - start small, expand over time

---

## When NOT to Use This Skill

Do not use this skill when:
- You want **24/7 autonomous work** → Use `autonomy-type-based` for type-based filtering
- Tasks are **highly time-sensitive** → Use urgency override or different approach
- You want **task-based separation** rather than time-based → Use `autonomy-type-based`
- youris awake during **non-standard hours** → Adjust windows to match schedule

---

## Quick Reference

**Default window:** 8 AM - 8 PM UTC (adjustable)
**Session frequency:** Every 2-3 hours during window
**Priority order:** `urgent` (override) → `high` → `medium` → `low`
**Queue location:** `tasks/QUEUE.md`

---

*See templates/QUEUE.md for full template structure*

## [Additional Markdown]

### README.md

# Windowed Autonomy

**Time-windowed autonomous work queue with predictable schedule.**

---

## Overview

The agent works autonomously **only during defined time windows**:

- ☀️ **Daytime** (8 AM - 8 PM UTC): Autonomy ON, work from queue
- 🌙 **Overnight** (8 PM - 8 AM UTC): Autonomy OFF, HEARTBEAT_OK only

**Clear separation:** Day = work, Night = cron maintenance

---

## When to Use

- You want **predictable work schedule**
- You want autonomy to work during **specific hours**
- Tasks are **not time-sensitive** (can wait for window)
- You want the "slowly evolve" approach - start small, expand over time
- You want **clear temporal separation** between autonomy and maintenance

---

## Quick Start

1. Copy `templates/QUEUE.md` to `tasks/QUEUE.md`
2. Adjust window times in queue file (default: 8 AM - 8 PM UTC)
3. Autonomy works only during active window
4. Overnight: no autonomy, only cron jobs

---

## Slowly Evolve Approach

**Week 1-2:** Conservative, 4 sessions/day, limited window
**Week 3-4:** Expand, 6 sessions/day, full day window
**Month 2+:** Optimize, tailor window to RA's schedule

---

## Files

- `SKILL.md` - Full documentation and usage guide
- `templates/QUEUE.md` - Queue template with window configuration
- `templates/HEARTBEAT.md` - Heartbeat template for time-windowed work

---

## Usage

1. Copy `templates/QUEUE.md` to `tasks/QUEUE.md`
2. Copy `templates/HEARTBEAT.md` to `HEARTBEAT.md` (or integrate into existing)
3. Adjust window times in queue file (default: 8 AM - 8 PM UTC)
4. Autonomy works only during active window
5. Overnight: standby mode (HEARTBEAT_OK only, no work)

---

*See `autonomy-type-based` sister skill for type-based autonomy*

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

# Windowed Autonomy Heartbeat

**Follow this protocol to work autonomously during active time windows.**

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

## Step 1: Check Time Window (CRITICAL)

**Read windows from `tasks/QUEUE.md`:**
```markdown
⏰ Check current UTC time against windows:

Default:
- 🌙 Overnight: 20:00 - 08:00 UTC → Autonomy OFF
- ☀️ Daytime: 08:00 - 20:00 UTC → Autonomy ON
```

```
# Current time: ____ UTC
# Window: [Daytime / Overnight / Urgent Override]

If Overnight (20:00-08:00) AND no urgent:
→ Reply "HEARTBEAT_OK" and EXIT

If Urgent task exists (any time):
→ Continue to Step 2 (override window)

If Daytime (08:00-20:00):
→ Continue to Step 2
```

**Important:** Overnight mode = STANDBY (HEARTBEAT_OK only). No autonomy.

---

## Step 2: Check for URGENT items (30 seconds)

**Handle immediately if:**
- Direct messages from RA waiting
- Critical blockers needing attention
- System health issues or errors
- Tasks with `@priority:urgent` (works even outside window!)

**If urgent found:** Handle it first. Then skip to Step 6 (log and exit).
**If no urgent:** Continue to Step 3.

---

## Step 3: Check Active Session Status

```
# Check if autonomy should work:

1. Is RA actively messaging in chat?
   - YES (last message < 10 min ago): Skip autonomy, let RA direct work
   - NO: Continue to Step 4

2. Token budget check:
   - Tokens remaining < 5K for day?
     - YES: Skip autonomy, reply HEARTBEAT_OK
     - NO: Continue to Step 4

3. Cron interaction check:
   - Heavy cron job running (backup, daily ops, security)?
     - YES: Wait 5 minutes, then retry heartbeat
     - NO: Continue to Step 4
```

**If should NOT work:** Reply `HEARTBEAT_OK` and exit.

---

## Step 4: Pull from Task Queue

**Read:** `tasks/QUEUE.md`

**During active window (08:00-20:00 UTC only):**
```
1. Read all tasks in "🔴 Ready" section
2. Sort by priority: urgent → high → medium → low
3. Pick the first task you can work on
4. If no tasks: Reply "HEARTBEAT_OK" and exit
```

**Time-based session strategy:**
```
Default heartbeat: Every 2 hours

Recommended schedule:
- 09:00 AM → Session 1
- 11:00 AM → Session 2
- 14:00 PM → Session 3 (skip 12:00 for backup cron)
- 16:00 PM → Session 4
- 18:00 PM → Session 5
- 20:00 PM → Window closes (wrap up or pause)
```

---

## Step 5: Do the Work

**Session duration:** 15-30 minutes (adjust based on tokens)

**Move task to "🟡 In Progress":**
```markdown
## 🟡 In Progress
- [ ] @agent: @priority:high [Task description]
  - Started: 2026-02-16 HH:MM UTC
  - Window: Daytime
  - Progress: Working on it
```

**Work on task until:**
- Complete → Go to Step 5a
- Blocked → Go to Step 5b
- Window closing time near (< 30 min left) → Go to Step 5c
- Token budget near limit → Go to Step 5c (wrap up)

### 5a: Task Complete

**Move to "✅ Done Today":**
```markdown
## ✅ Done Today
- [x] @agent: @priority:high [Task description]
  - Completed: 2026-02-16 HH:MM UTC
  - Window: Daytime (14:00-14:25 UTC)
  - Tokens used: ~XK
  - Output: [path to output file]
```

**If task spawns follow-up ideas:**
```markdown
## 💡 Ideas
- [Idea: @priority:medium Follow-up task description]
```

### 5b: Task Blocked

**Keep in "🟡 In Progress" with blocker:**
```markdown
## 🟡 In Progress
- [ ] @agent: @priority:high [Task]
  - Started: 2026-02-16 HH:MM UTC
  - BLOCKED: [What's blocking]
  - Needs: [What's needed]
```

### 5c: Window Closing or Token Limited

**Check progress percentage:**

```
If > 80% complete:
→ Finish it quickly
→ Mark complete as in 5a

If < 80% complete:
→ Save progress with resume time
→ Keep in In Progress
→ Wait for next window opens
```

**If saving progress:**
```markdown
## 🟡 In Progress
- [ ] @agent: @priority:high [Task]
  - Started: 2026-02-16 19:30 UTC
  - Progress at window close: [Describe what's done, what's left]
  - Resume: 2026-02-17 08:00 UTC (next window)
```

---

## Step 6: Window Transition Check

**After completing work (or wrapping up):**

```
# Check window status:

Current time: ____ UTC

If still in active window (08:00-20:00):
→ Log work, reply HEARTBEAT_OK if done
→ Ready for next heartbeat session

If window closing soon (within 30 min of 20:00):
→ Check for in-progress task
→ If no in-progress: Log "Window closed"
→ If in-progress: Wrap up or save state (Step 5c)

If window closed (20:00 - 08:00):
→ Log transition to tasks/MODE_HISTORY.md
→ Switch to standby mode
→ Next heartbeat: HEARTBEAT_OK only
```

**Log window transitions:**
```markdown
## [2026-02-16 20:00 UTC] Window Closed

Mode: Switched to Overnight (standby)
Tasks completed today: X
Tasks in progress: Y (will resume at 08:00 UTC)
```

```markdown
## [2026-02-17 08:00 UTC] Window Opened

Mode: Switched to Daytime (autonomy ON)
Queue status: Z tasks ready
Resuming: [Any in-progress tasks from yesterday]
```

---

## Step 7: Log and Report

**Log to `memory/[today].md`:**
```markdown
## Work Session

- Task: [Task description]
- Priority: high/medium/low
- Started: HH:MM UTC
- Completed: HH:MM UTC (or IN PROGRESS / WRAPPED UP)
- Window: Daytime / Overnight wrap-up
- Tokens used: ~XK
- Output: [path] (or "N/A")
- Status: Complete / Blocked / Saved for next window

---

## Window Notes
- [Any window-specific observations]
- [Tasks saved for next window]
- [Cron conflicts encountered, if any]
```

**If valuable or complete:**
- Check GOALS.md - does this advance RA's goal (MONEY)?
- Update GOALS.md with progress if relevant
- Add to `.learnings/` if it's an insight

---

## Step 8: Overnight Routine (20:00-08:00 UTC Only)

**During standby mode (overnight):**

```
Every heartbeat:

1. Check for @priority:urgent tasks only
   - URGENT found: Work immediately (override window)
   - No URGENT: Reply "HEARTBEAT_OK" and exit

2. Check if window opens soon:
   - If within 15 min of 08:00 UTC:
     → Log "Window opening soon"
     → Be ready to pull from queue

3. Do NOT:
   - Pull from regular queue
   - Work on non-urgent tasks
   - Log non-urgent progress (only urgent work if any)
```

---

## Reminders

- **Window times:** Default 08:00-20:00 UTC (edit in QUEUE.md)
- **Session frequency:** Every 2 hours during window (adjustable)
- **Token budget:** ~20-60K/day (4-6 sessions × 5-10K each)
- **Urgent override:** Works anytime, even outside window
- **Mode transition logging:** tasks/MODE_HISTORY.md
- **Queue location:** `tasks/QUEUE.md`

---

## Window Configuration Options

In `tasks/QUEUE.md` (⏰ Autonomy Windows section):

| Window Type | Hours | Sessions | Tokens/day |
|------------|-------|----------|-----------|
| Limited | 10:00-18:00 UTC (8h) | Every 2h × 4 = 4 | 20-40K |
| Full Day | 08:00-20:00 UTC (12h) | Every 2h × 6 = 6 | 30-60K |
| Extended | 06:00-22:00 UTC (16h) | Every 2h × 8 = 8 | 40-80K |

**Edit times to match RA's schedule.**

---

## Cron Coordination

During window (08:00-20:00 UTC):

| Time | Cron Job | Autonomy Action |
|------|----------|-----------------|
| Any time | Ollama monitor (5 min) | No conflict - continue working |
| Any time | Disk check (hourly) | No conflict - continue working |
| 12:00 | GitHub backup | Pause briefly, resume after |
| 23:00 | Daily ops + memory | Not in window - no conflict |

**Overnight (20:00-08:00 UTC):**
- All cron jobs run freely
- No autonomy conflicts
- Autonomy in standby (HEARTBEAT_OK only)

---

## When to Reply HEARTBEAT_OK

```
Any of these = HEARTBEAT_OK:

STANDBY MODE (Overnight 20:00-08:00 UTC):
- No urgent tasks
- Window is closed

ACTIVE MODE (Daytime 08:00-20:00 UTC):
- RA is actively messaging (in conversation)
- Tokens remaining < 5K for day
- Queue has no tasks ready
- Just completed work and no more tasks
- Task blocked and waiting

ANY TIME:
- Urgent task completed (report after handling)
```

---

## Slowly Evolve Approach

**Week 1-2:** Conservative
- Sessions: 4/day
- Window: Limited (10 AM - 6 PM)
- Focus: Get comfortable with queue system

**Week 3-4:** Expand
- Sessions: 6/day
- Window: Full Day (8 AM - 8 PM)
- Focus: Optimize workflow

**Month 2+:** Tailor
- Adjust window to RA's actual schedule
- Focus: Peak productivity times
- Build sustainable routine

---

**Remember:** Windowed autonomy means TIME-based control. Work ONLY during defined hours. Overnight = standby mode.

### templates/QUEUE.md

# Task Queue

*Last updated: [timestamp]*
*Autonomy mode: Windowed (time-based)*
*Current window: [Daytime/Overnight]*

---

## ⏰ Autonomy Windows

- 🌙 Overnight: **20:00 - 08:00 UTC** → Autonomy OFF (standby)
- ☀️ Daytime: **08:00 - 20:00 UTC** → Autonomy ON (work from queue)

*Edit these times to match RA's schedule*

---

## 🔴 Ready (can be picked up during active window)

[Tasks waiting to be worked on]

- [ ] @priority:high [Task description]
- [ ] @priority:medium [Task description]
- [ ] @priority:low [Task description]

---

## 🟡 In Progress

[Tasks currently being worked on]

- [ ] @agent: @priority:high [Task description]
  - Started: 2026-02-16 HH:MM UTC
  - Progress: [Current progress note]
  - [Optional] Resume: 2026-02-17 08:00 UTC (if paused at window close)

---

## 🔵 Blocked

[Tasks waiting for something]

- [ ] @priority:medium [Task description] (needs: [what's blocking])

---

## ✅ Done Today

[Tasks completed today - clear daily or archive]

- [x] @agent: @priority:high [Task description]
  - Completed: 2026-02-16 HH:MM UTC
  - Window: Daytime/Overnight
  - Output: [path to output file or notes]

---

## 💡 Ideas

[Candidate tasks for future work - promote to Ready when ready]

- [Idea: @priority:medium [Task idea description]]
- [Idea: @priority:low [Another idea]]

---

## Priority Levels

| Priority | When to use | Selection order |
|----------|-------------|-----------------|
| `urgent` | Deadline < 6h, emergency | FIRST (even outside window) |
| `high` | Deadline 24h, important | First in window |
| `medium` | Normal importance | Second in window |
| `low` | Nice to have, no deadline | Last in window |

---

## Window Configuration

### Default Windows

| Window | Hours | Sessions |
|--------|-------|----------|
| Full Day | 8 AM - 8 PM (12h) | Every 2h × 6 = 6 sessions |
| Extended | 6 AM - 10 PM (16h) | Every 2h × 8 = 8 sessions |
| Limited | 10 AM - 6 PM (8h) | Every 2-3h × 4 = 4 sessions |

**To change windows:** Edit the "Autonomy Windows" section above

### Token Budget

| Window | Sessions | Tokens per session | Total per day |
|--------|----------|-------------------|---------------|
| Full Day | 6 | 5-10K | 30-60K |
| Extended | 8 | 5-10K | 40-80K |
| Limited | 4 | 5-10K | 20-40K |

---

## Urgent Task Override

**Definition:** Tasks that cannot wait for window to open

**Add to queue:**
```markdown
## 🔴 Ready
- [ ] @priority:urgent URGENT: [task description]
```

**Behavior:**
- Works **immediately**, even outside window
- Overrides normal window schedule
- Complete urgent task, then check window status

---

## Connecting to GOALS.md

Every task should link to RA's long-term goal: **MONEY**

**Add goal references:**
```markdown
- [ ] @priority:high Competitor pricing analysis (GOAL: pricing strategy)
- [ ] @priority:medium Write sales email template (GOAL: improve conversion)
- [ ] @priority:low Research alternatives (GOAL: cost optimization)
```

**After completion:** Update GOALS.md with progress notes

---

## Daily Routine

### Window Opens (08:00 UTC)

1. Check queue for 🔴 Ready tasks
2. Pick highest priority task
3. Work 15-30 minutes
4. Update queue (move to 🟡 In Progress or ✅ Done Today)
5. Log to `memory/[today].md`

### During Window (09:00 - 20:00 UTC)

**Every 2 hours:**
1. Heartbeat triggers
2. Check queue (🔴 Ready)
3. Pick next highest priority task
4. Work on it
5. Update queue after completion
6. Log progress

**Cron interactions:**
- Light cron (Ollama, disk check): No conflict, work continues
- Heavy cron (backup, daily ops): Pause work, resume after cron completes

### Window Closes (20:00 UTC)

1. Check if task in progress:
   - **If > 80% complete:** Finish it
   - **If < 80% complete:** Save progress, keep in 🟡 In Progress, note resume time

2. Update queue state:
```markdown
## 🟡 In Progress
- [ ] @agent: @priority:high [Task]
  - Started: 2026-02-16 19:30 UTC
  - Progress at window close: [describe progress]
  - Resume: 2026-02-17 08:00 UTC
```

3. Log to `tasks/MODE_HISTORY.md`:
```markdown
## [2026-02-16 20:00 UTC] Window Closed
Mode: Overnight (standby)
Tasks completed today: 4
Tasks in progress: 1 (will resume tomorrow)
```

### Overnight (20:00 - 08:00 UTC)

**Every heartbeat:**
1. Check for `@priority:urgent` tasks only
2. No urgent → Reply "HEARTBEAT_OK"
3. Cron jobs run freely (no autonomy conflicts)

---

## Task Output Format

```markdown
## Task: [Title]

**Completed during:** Daytime window (14:00-14:25 UTC)
**Duration:** 25 minutes
**Tokens:** 7K

### Work Done
[Describe what was accomplished]

### Output
[Attach output file or content]

### Next Steps
[What to do next - add to Ideas if task spawns follow-up]
```

---

## Learnings Integration

After completing tasks, add to `.learnings/`:

```markdown
## [LRN-20260216-001] task-completion
Task: [Task description]

Completed during: Daytime window (14:00-14:25 UTC)
Tokens used: 7K

Key findings: [summarize]
```

```markdown
## [ERR-20260216-001] task-issue
Error: [Problem description]

Fix: [Document the fix]
```

---

## Evolving Over Time ("Slowly Evolve")

This mode allows The agent to gradually take on more work:

### Week 1-2: Conservative
- Sessions: 4/day, Limited window (10 AM - 6 PM)
- Focus on getting comfortable with queue system
- Monitor performance and token usage
- Adjust schedule based on RA's feedback

### Week 3-4: Expand
- Sessions: 6/day, Full Day window (8 AM - 8 PM)
- Add more task varieties to queue
- Optimize based on what RA finds valuable

### Month 2+: Optimize
- Tailor windows to RA's actual schedule
- Focus on peak productivity times
- Build sustainable routine

---

## Coordination With Cron

| Time | Cron Job | Autonomy Status |
|------|----------|-----------------|
| 00:00 | GitHub backup | OFF (overnight) |
| 03:00 | Temp cleanup | OFF (overnight) |
| 08:00 | Window opens | ON ✅ |
| 09:00 | Work on queue | Autonomy |
| 12:00 | GitHub backup | ON (pause briefly) |
| 14:00 | Work on queue | Autonomy |
| 17:00 | Work on queue | Autonomy |
| 20:00 | Window closes | OFF ❌ |
| 23:00 | Daily ops + memory | OFF (overnight) |

---

*Daytime window = autonomous work from queue*
*Overnight = standby mode, cron jobs run freely*
*Urgent tasks work immediately even outside window*


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "luciusrockwing",
  "slug": "autonomy-windowed",
  "displayName": "Windowed Autonomy",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771207064302,
    "commit": "https://github.com/openclaw/skills/commit/d3cff3d238fb934d0b02b0c15b639ddfc791e4b7"
  },
  "history": []
}
```

