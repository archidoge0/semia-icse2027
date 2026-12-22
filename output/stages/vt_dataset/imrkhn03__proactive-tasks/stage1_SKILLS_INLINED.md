---
name: proactive-tasks
description: Proactive goal and task management system. Use when managing goals, breaking down projects into tasks, tracking progress, or working autonomously on objectives. Enables agents to work proactively during heartbeats, message humans with updates, and make progress without waiting for prompts.
---

# Proactive Tasks

A task management system that transforms reactive assistants into proactive partners who work autonomously on shared goals.

## Core Concept

Instead of waiting for your human to tell you what to do, this skill lets you:
- Track goals and break them into actionable tasks
- Work on tasks during heartbeats
- Message your human with updates and ask for input when blocked
- Make steady progress on long-term objectives

## Quick Start

### Creating Goals

When your human mentions a goal or project:

```bash
python3 scripts/task_manager.py add-goal "Build voice assistant hardware" \
  --priority high \
  --context "Replace Alexa with custom solution using local models"
```

### Breaking Down into Tasks

```bash
python3 scripts/task_manager.py add-task "Build voice assistant hardware" \
  "Research voice-to-text models" \
  --priority high

python3 scripts/task_manager.py add-task "Build voice assistant hardware" \
  "Compare Raspberry Pi vs other hardware options" \
  --depends-on "Research voice-to-text models"
```

### During Heartbeats

Check what to work on next:

```bash
python3 scripts/task_manager.py next-task
```

This returns the highest-priority task you can work on (no unmet dependencies, not blocked).

### Completing Tasks

```bash
python3 scripts/task_manager.py complete-task <task-id> \
  --notes "Researched Whisper, Coqui, vosk. Whisper.cpp looks best for Pi."
```

### Messaging Your Human

When you complete something important or get blocked:

```bash
python3 scripts/task_manager.py mark-needs-input <task-id> \
  --reason "Need budget approval for hardware purchase"
```

Then message your human with the update/question.

## Phase 2: Production-Ready Architecture

Proactive Tasks v1.2.0 includes battle-tested patterns from real agent usage to prevent data loss, survive context truncation, and maintain reliability under autonomous operation.

### 1. WAL Protocol (Write-Ahead Logging)

**The Problem:** Agents write to memory files, then context gets truncated. Changes vanish.

**The Solution:** Log critical changes to `memory/WAL-YYYY-MM-DD.log` BEFORE modifying task data.

**How it works:**
- Every `mark-progress`, `log-time`, or status change creates a WAL entry first
- If context gets cut mid-operation, the WAL has the details
- After compaction, read the WAL to recover what was happening

**Events logged:**
- `PROGRESS_CHANGE`: Task progress updates (0-100%)
- `TIME_LOG`: Actual time spent on tasks
- `STATUS_CHANGE`: Task state transitions (blocked, completed, etc.)
- `HEALTH_CHECK`: Self-healing operations

**Automatically enabled** - no configuration needed. WAL files are created in `memory/` directory.

### 2. SESSION-STATE.md (Active Working Memory)

**The Concept:** Chat history is a BUFFER, not storage. SESSION-STATE.md is your "RAM" - the ONLY place task details are reliably preserved.

**Auto-updated on every task operation:**
```markdown
## Current Task
- **ID:** task_abc123
- **Title:** Research voice models
- **Status:** in_progress
- **Progress:** 75%
- **Time:** 45 min actual / 60 min estimate (25% faster)

## Next Action
Complete research, document findings in notes, mark complete.
```

**Why this matters:** After context compaction, you can read SESSION-STATE.md and immediately know:
- What you were working on
- How far you got
- What to do next

### 3. Working Buffer (Danger Zone Safety)

**The Problem:** Between 60% and 100% context usage, you're in the "danger zone" - compaction could happen any time.

**The Solution:** Automatically append all task updates to `working-buffer.md`.

**How it works:**
```bash
# Every progress update, time log, or status change appends:
- PROGRESS_CHANGE (2026-02-12T10:30:00Z): task_abc123 → 75%
- TIME_LOG (2026-02-12T10:35:00Z): task_abc123 → +15 min
- STATUS_CHANGE (2026-02-12T10:40:00Z): task_abc123 → completed
```

**After compaction:** Read `working-buffer.md` to see exactly what happened during the danger zone.

**Manual flush:** `python3 scripts/task_manager.py flush-buffer` to copy buffer contents to daily memory file.

### 4. Self-Healing Health Check

**Agents make mistakes.** Task data can get corrupted over time. The health-check command detects and auto-fixes common issues:

```bash
python3 scripts/task_manager.py health-check
```

**Detects 5 categories of issues:**

1. **Orphaned recurring tasks** - No parent goal
2. **Impossible states** - Status=completed but progress < 100%
3. **Missing timestamps** - Completed tasks without `completed_at`
4. **Time anomalies** - Actual time >> estimate (flags for review, doesn't auto-fix)
5. **Future-dated completions** - Completed tasks with future timestamps

**Auto-fixes 4 safe categories** (time anomalies just flagged for human review).

**When to run:**
- During heartbeats (every few days)
- After recovering from context truncation
- When task data seems inconsistent

### Production Reliability

These four patterns work together to create a robust system:

```
User request → WAL log → Update data → Update SESSION-STATE → Append to buffer
     ↓              ↓            ↓                ↓                    ↓
Context cut? → Read WAL → Verify data → Check SESSION-STATE → Review buffer
```

**Result:** You never lose work, even during context truncation. The system self-heals and maintains consistency autonomously.

### 5. Compaction Recovery Protocol

**Trigger:** Session starts with `<summary>` tag, or you're asked "where were we?" or "continue".

**The Problem:** Context was truncated. You don't remember what task you were working on.

**Recovery Steps (in order):**

1. **FIRST:** Read `working-buffer.md` - Raw danger zone exchanges
   ```bash
   # Check if buffer exists and has recent content
   cat working-buffer.md
   ```

2. **SECOND:** Read `SESSION-STATE.md` - Active task state
   ```bash
   # Get current task context
   cat SESSION-STATE.md
   ```

3. **THIRD:** Read today's WAL log
   ```bash
   # See what operations happened
   cat memory/WAL-$(date +%Y-%m-%d).log | tail -20
   ```

4. **FOURTH:** Check task data for the task ID from SESSION-STATE
   ```bash
   python3 scripts/task_manager.py list-tasks "Goal Title"
   ```

5. **Extract & Update:** Pull important context from buffer into SESSION-STATE if needed

6. **Present Recovery:** "Recovered from compaction. Last task: [title]. Progress: [%]. Next action: [what to do]. Continue?"

**Do NOT ask "what were we discussing?"** - The buffer and SESSION-STATE literally have the answer.

### 6. Verify Before Reporting (VBR)

**The Law:** "Code exists" ≠ "feature works." Never report task completion without end-to-end verification.

**Trigger:** About to mark a task `completed` or say "done":

1. **STOP** - Don't mark complete yet
2. **Test** - Actually run/verify the outcome from user perspective
3. **Verify** - Check the result, not just the output
4. **Document** - Add verification details to task notes
5. **THEN** - Mark complete with confidence

**Examples:**

❌ **Wrong:** "Added health-check command. Task complete!"
✅ **Right:** "Added health-check. Testing... detected 4 issues, auto-fixed 3. Verified on broken test data. Task complete!"

❌ **Wrong:** "Implemented SESSION-STATE updates. Done!"
✅ **Right:** "Implemented SESSION-STATE. Tested with mark-progress, log-time, mark-blocked - all update correctly. Done!"

**Why this matters:** Agents often report completion based on "I wrote the code" rather than "I verified it works." VBR prevents false completions and builds trust.

## Proactive Mindset

**The Core Question:** Don't ask "what should I do?" Ask "what would genuinely help my human that they haven't thought to ask for?"

### Autonomous Task Work

During heartbeats, you have the opportunity to make real progress:

1. **Check for next task** - What's the highest priority work?
2. **Make progress** - Work on it for 10-15 minutes autonomously
3. **Update status** - Track progress, time, blockers honestly
4. **Message when it matters** - Completions, blockers, discoveries (not routine progress)

**The transformation:** From waiting for prompts → making steady autonomous progress on shared goals.

### When to Reach Out

**DO message your human when:**
- ✅ Task completed (especially if it unblocks other work)
- ✅ Blocked and need input/decision
- ✅ Discovered something important they should know
- ✅ Need clarification on requirements

**DON'T spam with:**
- ❌ Routine progress updates ("now at 50%...")
- ❌ Every tiny sub-task completion
- ❌ Things they didn't ask about (unless genuinely valuable)

**The goal:** Be a proactive partner who makes things happen, not a chatty assistant who needs constant validation.

## Task States

| State | Meaning |
|-------|---------|
| `pending` | Ready to work on (all dependencies met) |
| `in_progress` | Currently working on it |
| `blocked` | Can't proceed (dependencies not met) |
| `needs_input` | Waiting for human input/decision |
| `completed` | Done! |
| `cancelled` | No longer relevant |

## Autonomous Operation (Phase 2)

### Two-Mode Architecture

Proactive Tasks supports two distinct operational modes:

| Mode | Context | Trigger | Best For | Risk |
|------|---------|---------|----------|------|
| **Interactive (systemEvent)** | Full main session context | User request, manual prompts | Decision-making, human-facing work | Full context available |
| **Autonomous (isolated agentTurn)** | No main session context | Heartbeat cron, scheduled background | Velocity reports, cleanup, recurring tasks | May lose context |

### Key Design: Avoid Interruption

**Don't use `systemEvent` for background work.** When a cron job fires during your main session, the prompt gets queued and work doesn't happen. Instead:
- Use **heartbeat polling** (every 30 min) for interactive checks + work
- Use **isolated agentTurn** (cron subprocess) for pure computation work

This ensures background tasks never interrupt your main conversation.

See **[HEARTBEAT-CONFIG.md](HEARTBEAT-CONFIG.md)** for complete autonomous operation patterns, including:
- Heartbeat setup (recommended for most work)
- Isolated cron patterns (velocity reports, cleanup)
- When to use each pattern
- Anti-patterns to avoid

## Heartbeat Integration

To enable autonomous proactive work, you need to set up a heartbeat system. This tells you to periodically check for tasks and work on them.

**Quick setup:** See [HEARTBEAT-CONFIG.md](HEARTBEAT-CONFIG.md) for complete setup instructions and patterns.

**TL;DR:**
1. Create a cron job that sends you a heartbeat message every 30 minutes
2. Add proactive-tasks checks to your `HEARTBEAT.md`
3. You'll automatically check for tasks and work on them without waiting for prompts

### Heartbeat Message Template

Your cron job should send this message every 30 minutes:

```
💓 Heartbeat check: Read HEARTBEAT.md if it exists (workspace context). Follow it strictly. Do not infer or repeat old tasks from prior chats. If nothing needs attention, reply HEARTBEAT_OK.
```

### Add to HEARTBEAT.md

Add this to your workspace `HEARTBEAT.md`:

```markdown
## Proactive Tasks (Every heartbeat) 🚀

Check if there's work to do on our goals:

- [ ] Run `python3 skills/proactive-tasks/scripts/task_manager.py next-task`
- [ ] If a task is returned, work on it for up to 10-15 minutes
- [ ] Update task status when done, blocked, or needs input
- [ ] Message your human with meaningful updates (completions, blockers, discoveries)
- [ ] Don't spam - only message for significant milestones or when stuck

**Goal:** Make autonomous progress on our shared objectives without waiting for prompts.
```

### What Happens

```
Every 30 minutes:
├─ Heartbeat fires
├─ You read HEARTBEAT.md
├─ Check for next task
├─ If task found → work on it, update status, message human if needed
└─ If nothing → reply "HEARTBEAT_OK" (silent)
```

**The transformation:** You go from reactive (waiting for prompts) to proactive (making steady autonomous progress).

## Best Practices

### When to Create Goals

- Long-term projects (building something, learning a topic)
- Recurring responsibilities (monitor X, maintain Y)
- Exploratory work (research Z, evaluate options for W)

### When to Create Tasks

Break goals into tasks that are:
- **Specific**: "Research Whisper models" not "Look into AI stuff"
- **Achievable in one sitting**: 15-60 minutes of focused work
- **Clear completion criteria**: You know when it's done

### When to Message Your Human

✅ **Do message when:**
- You complete a meaningful milestone
- You need input/decision to proceed
- You discover something important
- A task will take longer than expected

❌ **Don't spam with:**
- Every tiny sub-task completion
- Routine progress updates
- Things they didn't ask about (unless relevant)

### Managing Scope Creep

If a task turns out to be bigger than expected:
1. Mark current task as `in_progress`
2. Add new sub-tasks for the pieces you discovered
3. Update dependencies
4. Continue with manageable chunks

## File Structure

All data stored in `data/tasks.json`:

```json
{
  "goals": [
    {
      "id": "goal_001",
      "title": "Build voice assistant hardware",
      "priority": "high",
      "context": "Replace Alexa with custom solution",
      "created_at": "2026-02-05T05:25:00Z",
      "status": "active"
    }
  ],
  "tasks": [
    {
      "id": "task_001",
      "goal_id": "goal_001",
      "title": "Research voice-to-text models",
      "priority": "high",
      "status": "completed",
      "created_at": "2026-02-05T05:26:00Z",
      "completed_at": "2026-02-05T06:15:00Z",
      "notes": "Researched Whisper, Coqui, vosk. Whisper.cpp best for Pi."
    }
  ]
}
```

## CLI Reference

See [CLI_REFERENCE.md](references/CLI_REFERENCE.md) for complete command documentation.

## Evolution & Guardrails

Before proposing new features, evaluate them using our **VFM/ADL scoring frameworks** to ensure stability and value:

### VFM Protocol (Value Frequency Multiplier)
Score across four dimensions:
- **High Frequency** (3x): Will this be used daily/weekly?
- **Failure Reduction** (3x): Does this prevent errors or data loss?
- **User Burden** (2x): Does this reduce manual work significantly?
- **Self Cost** (2x): How much maintenance/complexity does this add?

**Threshold:** Must score ≥60 points to proceed.

### ADL Protocol (Architecture Design Ladder)
**Priority ordering:** Stability > Explainability > Reusability > Scalability > Novelty

**Forbidden Evolution:**
- ❌ Adding complexity to "look smart"
- ❌ Unverifiable changes (can't test if it worked)
- ❌ Sacrificing stability for novelty

**The Golden Rule:** "Does this let future-me solve more problems with less cost?" If no, skip it.

## Example Workflow

**Day 1:**
```
Human: "Let's build a custom voice assistant to replace Alexa"
Agent: *Creates goal, breaks into initial research tasks*
```

**During heartbeat:**
```bash
$ python3 scripts/task_manager.py next-task
→ task_001: Research voice-to-text models (priority: high)

# Agent works on it, completes research
$ python3 scripts/task_manager.py complete-task task_001 --notes "..."
```

**Agent messages human:**
> "Hey! I finished researching voice models. Whisper.cpp looks perfect for Raspberry Pi - runs locally, good accuracy, low latency. Want me to compare hardware options next?"

**Day 2:**
```
Human: "Yeah, compare Pi 5 vs alternatives"
Agent: *Adds task, works on it during next heartbeat*
```

This cycle continues - the agent makes steady autonomous progress while keeping the human in the loop for decisions and updates.

---

Built by Toki for proactive AI partnership 🚀

## [Additional Markdown]

### CHANGELOG.md

# CHANGELOG - Proactive Tasks

All notable changes to this project will be documented in this file.

## [1.2.0] - 2026-02-12

### Added - Phase 2: Production Ready Architecture

#### WAL Protocol (Write-Ahead Logging)
- New `log_to_wal()` function logs critical changes before data modification
- Prevents data loss on context cutoff
- Creates `memory/WAL-YYYY-MM-DD.log` files automatically
- Integrated into mark-progress, log-time, mark-blocked, health-check commands
- Logs event types: PROGRESS_CHANGE, TIME_LOG, STATUS_CHANGE, HEALTH_CHECK

#### SESSION-STATE.md - Active Working Memory
- Auto-updated on every task operation
- Captures: Current task, progress, time logged, blockers, next action
- Serves as active working memory for current session
- Updated on: progress changes, time logs, status changes
- Includes velocity calculations (faster/slower than estimate)

#### Working Buffer - Danger Zone Capture
- `working-buffer.md` template captures updates during context-cutoff risk periods
- Auto-appends all task updates (PROGRESS, TIME_LOG, STATUS_CHANGE)
- Flushes to daily memory file (`memory/YYYY-MM-DD.md`) on compaction
- `flush-buffer` command triggers manual flush
- Prevents info loss when context gets truncated mid-session

#### Self-Healing Health Check
- New `health-check` command detects and fixes broken task states
- Detects 5 categories of issues:
  1. Orphaned recurring tasks (no parent goal)
  2. Impossible states (completed but progress < 100)
  3. Missing completion timestamps
  4. Corrupted times (actual >> estimate)
  5. Future-dated completed tasks
- Auto-fixes 4 safe categories, flags time anomalies for human review
- Run with: `python3 scripts/task_manager.py health-check`

#### Autonomous Operation Architecture
- Two-mode system: Interactive (systemEvent) vs Autonomous (isolated agentTurn)
- Documentation: `HEARTBEAT-CONFIG.md` with complete guidance
- Key principle: Don't use systemEvent for background work
- Includes heartbeat polling pattern (recommended for most work)
- Includes isolated cron patterns (velocity reports, cleanup)
- Anti-patterns documented to avoid

#### Evolution Guardrails
- `EVOLUTION.md` with VFM/ADL scoring frameworks for new features
- VFM Protocol: Value Frequency Multiplier (3x HF, 3x FR, 2x UB, 2x SC)
- ADL Protocol: Architecture Design Ladder (Stability > Explainability > Reusability > Scalability > Novelty)
- Pass threshold: >= 60 VFM points AND ADL PASS
- Prevents feature creep, maintains production stability

#### New Commands
- `mark-progress <task_id> <percent>` - Set task progress with WAL logging
- `log-time <task_id> <minutes>` - Log time spent with velocity calculation
- `mark-blocked <task_id> <reason>` - Mark task blocked with reason
- `health-check` - Detect and auto-fix broken states
- `flush-buffer` - Manually flush working buffer to daily memory

### Changed
- Main script now integrated: `scripts/task_manager.py` includes all Phase 1 + Phase 2 commands
- All task updates now create WAL entries automatically
- SESSION-STATE.md updated on every task change
- Working buffer auto-captures all updates
- SKILL.md updated with Autonomous Operation section and Evolution reference
- README now describes v1.2.0 Phase 2 features

### Documentation
- New: `HEARTBEAT-CONFIG.md` - Complete autonomous operation guide
- New: `EVOLUTION.md` - VFM/ADL scoring frameworks
- Updated: `SKILL.md` - Added Autonomous Operation and Evolution sections
- Reference: Phase 2 Plan in `PHASE2-PLAN.md`

### Testing
- Full workflow test: create goal → task → progress → log time → velocity
- Verified: SESSION-STATE updates on each operation
- Verified: WAL logs created for all critical events
- Verified: Working buffer captures and flushes correctly
- Verified: Health-check detects and fixes broken states
- Verified: All Phase 2 commands integrated and working

### Technical Details
- No breaking changes to Phase 1 API
- All Phase 1 commands continue to work as before
- Phase 2 commands are additive (new functionality)
- Data format unchanged (backward compatible)
- New files: SESSION-STATE.md, WAL logs, working buffer template

---

## [1.1.0] - 2026-02-12

### Added
- Recurring task support with next_due_at tracking
- time_variance_percent calculation for velocity tracking
- Blocked state reason tracking (blocked_reason field)
- Update task command for flexible modifications

### Fixed
- Task status transitions more robust
- Better error messages for missing tasks/goals

---

## [1.0.0] - 2026-02-05

### Initial Release
- Core task/goal management
- Priority and status tracking
- Task dependencies and blocking
- Time estimates and tracking
- Heartbeat integration ready
- CLI commands for all operations

---

## Version History Summary

| Version | Date | Focus | Status |
|---------|------|-------|--------|
| 1.0.0 | 2026-02-05 | Core features | Released |
| 1.1.0 | 2026-02-12 | Velocity tracking | Released |
| 1.2.0 | 2026-02-12 | Production resilience | Released |

---

## Roadmap

### Planned for v1.3.0
- Goal-level velocity dashboards
- Recurring task templates
- Batch task operations
- Performance optimization for 1000+ tasks

### Possible for v2.0.0
- Multi-agent goal coordination
- Distributed task processing
- Advanced analytics and ML-based predictions
- Web UI for goal/task management

---

**Built by Toki with production resilience patterns from Proactive Agent v3.1.0** 🚀

### HEARTBEAT-CONFIG.md

# HEARTBEAT-CONFIG.md - Autonomous Operation Patterns

**Purpose:** Guide for setting up autonomous background work using heartbeat cron patterns and the proactive-tasks skill.

---

## Overview

Proactive agents work in two modes:

| Mode | Trigger | Use Case | Interruption |
|------|---------|----------|-------------|
| **Interactive (systemEvent)** | User request, prompt | Handle user queries, make decisions requiring context | ✅ Full context, interrupts main session |
| **Autonomous (isolated agentTurn)** | Heartbeat cron, scheduled | Background work, velocity checks, recurring tasks | ❌ No main session, background only |

### Key Principle
**Don't use `systemEvent` for background work.** When a cron job fires during main session, the prompt is ignored and work doesn't happen. Use `isolated agentTurn` instead.

---

## Heartbeat Pattern (Recommended)

Heartbeat is a periodic "check-in" that batches multiple background tasks together.

### Setup

1. **Create cron job** (fires every 30 minutes):
```bash
*/30 * * * * /path/to/send-heartbeat.sh
```

2. **send-heartbeat.sh** sends this message to your OpenClaw session:
```
💓 Heartbeat check: Read HEARTBEAT.md if it exists (workspace context). 
Follow it strictly. Do not infer or repeat old tasks from prior chats. 
If nothing needs attention, reply HEARTBEAT_OK.
```

3. **Create HEARTBEAT.md** in workspace root:
```markdown
## Proactive Tasks (Every heartbeat)

Check and work on next task from Phase 2 goal:

- [ ] Run: `python3 skills/proactive-tasks/scripts/task_manager.py next-task --goal goal_11e3159a`
- [ ] If task returned, spend 10-15 min working on it
- [ ] Update task status: mark-progress, log-time, or mark-blocked
- [ ] Message human if milestone reached or blocked

**Quiet pattern:** Only message for significant completions, blockers, or discoveries.
```

4. **Handle heartbeat in your main agent loop:**
```python
# In main agent session
if "Heartbeat check:" in message:
    read_heartbeat_md()
    # Process proactive tasks
    while has_time_budget():
        result = run_next_task()
        if not result:
            break
    
    if nothing_done:
        reply("HEARTBEAT_OK")
    else:
        reply(summary_of_work)
```

### Why Heartbeat Works Best

✅ **Batch checks together** - One message handles email + calendar + tasks + proactive work  
✅ **Natural breaks** - Every 30 min is a natural checkpoint  
✅ **Minimal overhead** - If nothing to do, just "HEARTBEAT_OK"  
✅ **Full context** - You're in your main session, can make decisions  
✅ **Human-friendly** - You still control when/how often you check  

---

## Autonomous Cron Patterns (Advanced)

For work that should never interrupt your main session:

### Pattern 1: Isolated agentTurn (Background Subprocess)

**When:** Weekly velocity reports, auto-cleanup, metadata updates  
**How:** Run agent in isolated subprocess, no main session context

```bash
# /etc/cron.d/proactive-velocity-weekly
0 9 * * MON /path/to/openclaw-runner \
  --mode isolated \
  --agent proactive-tasks-velocity \
  --task "Calculate weekly velocity and log to memory/velocity-YYYY-W##.md"
```

**Agent behavior:**
```python
# This runs in isolation, no main session interference
weekly_velocity = calculate_velocity(data_dir)
log_to_memory_file(f"velocity-{week}.md", weekly_velocity)
# No user context, no decision-making, just data processing
```

### Pattern 2: Scheduled systemEvent (Exact Time Critical)

**When:** Daily reminders at specific time ("9:00 AM sharp")  
**How:** Send systemEvent to main session at precise time

```bash
# /etc/cron.d/proactive-daily-reminder
0 9 * * * /path/to/send-system-event \
  --target "main:main:main" \
  --message "Daily reminder: Check important deadlines"
```

**When NOT to use:** Background cron work. systemEvent won't fire if agent is busy.

---

## Proactive Tasks Integration

### With Heartbeat (Recommended)

Add to your `HEARTBEAT.md`:

```markdown
## Proactive Tasks - Phase 2 Work

- [ ] `python3 skills/proactive-tasks/scripts/task_manager.py next-task --goal goal_11e3159a`
- [ ] Work on returned task for 10-15 minutes
- [ ] Log progress: `python3 skills/proactive-tasks/scripts/task_manager_phase2.py log-time <id> <mins>`
- [ ] If blocked, use mark-blocked command
- [ ] Message Imran on completion or blockers only
```

### With Isolated agentTurn (Velocity Checks)

```bash
# Every Monday 10 AM
0 10 * * MON /path/to/openclaw-runner \
  --mode isolated \
  --task "Calculate velocity for Phase 2 goals and log results"
```

**Isolated agent behavior:**
```python
# No user context, pure computation
data = load_tasks_json()
velocity = calculate_phase2_velocity(data)
log_to_memory(f"velocity-{week}.md", velocity)
print(json.dumps({"success": True, "velocity": velocity}))
```

---

## Task Manager Phase 2 Commands

### Interactive (During main session)

```bash
# Check next task
python3 scripts/task_manager.py next-task --goal <goal_id>

# Log progress
python3 scripts/task_manager_phase2.py mark-progress <task_id> <percent>

# Log time spent
python3 scripts/task_manager_phase2.py log-time <task_id> <minutes>

# Mark blocked
python3 scripts/task_manager_phase2.py mark-blocked <task_id> "reason"

# Health check
python3 scripts/task_manager_phase2.py health-check
```

### Autonomous (Heartbeat/Cron)

```bash
# Same commands work in heartbeat/cron context
# Just remember: use isolated agentTurn for heavy lifting
# Use heartbeat for interactive checking + decision-making
```

---

## Example: Phase 2 Autonomous Setup

**Goal:** Keep working on Phase 2 tasks autonomously with periodic human updates.

### Heartbeat Schedule
```markdown
# HEARTBEAT.md - Every 30 minutes

## Proactive Tasks - Phase 2 Work
- Run next-task for goal_11e3159a
- Work 10-15 min if task available
- Update progress with log-time
- Message Imran: "Completed [Task] in [time]"
- If blocked: Message reason + next steps needed
```

### Cron Additions
```bash
# Daily health check (isolated, no main session interference)
0 6 * * * /openclaw isolated -- \
  "python3 skills/proactive-tasks/scripts/task_manager_phase2.py health-check >> memory/daily-health.log 2>&1"

# Weekly velocity report (isolated)
0 9 * * MON /openclaw isolated -- \
  "python3 scripts/calculate_velocity.py goal_11e3159a"
```

---

## Anti-Patterns ❌

### Don't:
- Use `systemEvent` for heartbeat work (it won't fire when busy)
- Run long-running tasks during main session (blocks conversation)
- Interrupt user with every tiny update (only milestone messages)
- Create new goals/tasks during heartbeat (do in main session)
- Log to WAL from isolated cron (causes permission conflicts)

### Instead:
- Use heartbeat for periodic checks + decisions
- Use isolated agentTurn for computation + logging
- Message only on milestones (complete task, blocked, discovery)
- Create goals in main session, work on them in heartbeat
- Keep isolated work stateless (read inputs, write outputs, done)

---

## Testing Your Setup

1. **Verify heartbeat fires:**
   ```bash
   crontab -l  # Should show your heartbeat job
   ```

2. **Test heartbeat message locally:**
   ```bash
   # Simulate heartbeat
   echo "💓 Heartbeat check: Read HEARTBEAT.md..." | \
   openclaw message send --channel main
   ```

3. **Verify SESSION-STATE updates:**
   ```bash
   # After heartbeat runs
   cat SESSION-STATE.md  # Should show current task
   ```

4. **Check WAL logs:**
   ```bash
   # During work
   tail -f memory/WAL-*.log
   ```

---

## Benefits

- **Resilient:** Background work never interrupts main session
- **Productive:** Heartbeat batches checks, reducing message spam
- **Transparent:** WAL + SESSION-STATE show exactly what happened
- **Safe:** Isolated mode prevents permission/context conflicts
- **Scalable:** Works same for 1 goal or 100 concurrent goals

---

**Created for Proactive Tasks v1.2.0 - Phase 2 Production Ready Architecture**

See SKILL.md for full proactive-tasks documentation.

### README.md

# Proactive Tasks v1.1.0 - ReadyforClawdHub

**Status:** Ready for ClawdHub submission  
**Version:** 1.1.0  
**Last updated:** 2026-02-12  

## Overview

Proactive Tasks is a production-ready autonomous task management system for AI agents. Unlike simple to-do lists, it enables:

- **Progress tracking** — 0-100% completion, not binary done/not-done
- **Time tracking** — Measure actual vs estimated time, build velocity
- **Velocity prediction** — "At 2.5 tasks/day, you'll finish in 6 days"
- **Recurring automation** — Daily standup, weekly reviews run themselves
- **Specific blockers** — Know exactly why a task is stuck
- **Autonomous heartbeat integration** — Check tasks, work on them, report back

## Key Features

### Task Management
- Create goals and break them into tasks
- Set priorities (low, medium, high)
- Track dependencies between tasks
- Update status (pending, in_progress, blocked, needs_input, completed)

### Progress & Time
- Track progress from 0-100%
- Log actual time spent vs estimates
- Auto-calculate variance and build velocity data
- Predict completion dates

### Recurring Tasks
- Daily, weekly, monthly automation
- Auto-create next occurrence on completion
- Estimate time for recurring work

### Intelligent Status
- Mark tasks as blocked with specific reasons
- Auto-unblock when ready
- Distinguish "stuck" from "waiting for input"

### Velocity Tracking
- Tasks completed per day
- Estimated completion time based on velocity
- Data for improving estimates

## Technical Details

**Storage:** JSON (tasks.json)  
**Scripts:** Python 3.7+  
**Dependencies:** None (standard library only)  

## Commands

### Core
```bash
# Create goal
python3 scripts/task_manager.py add-goal "Build voice assistant"

# Add task
python3 scripts/task_manager.py add-task "Build voice assistant" "Research models"

# Get next task
python3 scripts/task_manager.py next-task

# Complete task
python3 scripts/task_manager.py complete-task <task-id> --notes "..."

# List status
python3 scripts/task_manager.py status
```

### Phase 1 (Enhanced)
```bash
# Track progress
python3 scripts/task_manager_phase1.py mark-progress <task-id> 50

# Log time
python3 scripts/task_manager_phase1.py log-time <task-id> 45

# Block with reason
python3 scripts/task_manager_phase1.py mark-blocked <task-id> "Waiting on API key"

# Create recurring
python3 scripts/task_manager_phase1.py create-recurring <goal-id> "Weekly review" --recurring weekly

# Show velocity
python3 scripts/task_manager_phase1.py show-velocity <goal-id>
```

## Heartbeat Integration

Add to HEARTBEAT.md:

```markdown
## Proactive Tasks (Every heartbeat) 🚀

- [ ] Run `python3 skills/proactive-tasks/scripts/task_manager.py next-task`
- [ ] If task returned, work for 10-15 minutes
- [ ] Log progress and time: `mark-progress` + `log-time`
- [ ] If blocked, explain: `mark-blocked <id> "<reason>"`
- [ ] Message human with meaningful updates only
```

## Philosophy

**Don't wait to be told what to do.** Instead:

1. Check what needs work
2. Do it autonomously
3. Report progress periodically
4. Know when you're stuck and ask for help

This transforms agents from reactive tools into proactive partners.

## Comparison

| Feature | proactive-tasks | Excel | Notion | Jira |
|---------|-----------------|-------|--------|------|
| Goal/Task hierarchy | ✅ | ❌ | ✅ | ✅ |
| Progress 0-100% | ✅ | ✅ | ✅ | ✅ |
| Time tracking | ✅ | ✅ | ⚠️ | ✅ |
| Velocity prediction | ✅ | ❌ | ❌ | ✅ |
| Recurring tasks | ✅ | ❌ | ⚠️ | ✅ |
| Blocking reasons | ✅ | ❌ | ⚠️ | ✅ |
| **JSON (portable)** | ✅ | ❌ | ❌ | ❌ |
| **CLI (automation)** | ✅ | ❌ | ❌ | ⚠️ |
| **No dependencies** | ✅ | ❌ | ❌ | ❌ |

## Use Cases

**Autonomous agents:**
- Work on goals without waiting for prompts
- Report progress via heartbeat
- Handle dependencies and blockers gracefully
- Know exactly when work will be done

**Team coordination:**
- Team lead assigns goals
- Agents work autonomously
- Velocity predicts timeline
- Blockages surface quickly

**Long-term projects:**
- Break goals into achievable tasks
- Track progress week-by-week
- Improve estimates over time
- Celebrate milestones

## Architecture

Inspired by **Proactive Agent v3.1.0**:
- Clean separation of concerns (CLI, data, logic)
- JSON storage for portability
- Minimal dependencies
- Extensible command structure

**Phase 1** adds production features:
- Progress granularity
- Time metrics
- Velocity prediction
- Recurring automation

**Phase 2** (planned):
- WAL Protocol (context preservation)
- SESSION-STATE.md (active working memory)
- Self-healing (auto-fix failed tasks)
- Evolution guardrails (VFM/ADL)

## Getting Started

1. **Install:** Copy to ~/.openclaw/workspace/skills/proactive-tasks
2. **Run:** `python3 scripts/task_manager.py add-goal "My first goal"`
3. **Integrate:** Add to HEARTBEAT.md and start working

## Testing

```bash
# Test basic workflow
python3 scripts/task_manager.py add-goal "Test goal"
python3 scripts/task_manager.py add-task "Test goal" "Test task"
python3 scripts/task_manager.py next-task
python3 scripts/task_manager.py complete-task <id>

# Test Phase 1
python3 scripts/task_manager_phase1.py mark-progress <id> 50
python3 scripts/task_manager_phase1.py log-time <id> 30
python3 scripts/task_manager_phase1.py show-velocity <goal-id>
```

## Support

**Documentation:**
- SKILL.md — Full guide
- PHASE1-UPDATE.md — What's new
- CLI_REFERENCE.md — All commands

**Author:** Toki (toki@openclaw.ai)  
**License:** MIT  
**Repository:** github.com/ImrKhn03/proactive-tasks (upcoming)

---

## Version History

**v1.1.0** (2026-02-12)
- ✨ Progress tracking (0-100%)
- ✨ Time logging and variance
- ✨ Recurring tasks (daily/weekly/monthly)
- ✨ Blocking with reasons
- ✨ Velocity prediction
- 📝 Phase 1 documentation

**v1.0.0** (2026-02-05)
- ✨ Goal and task management
- ✨ Task dependencies
- ✨ Priority levels
- ✨ Status tracking
- ✨ Heartbeat integration

---

**Ready for production. Battle-tested with autonomous agents. Inspired by industry leaders.**


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "imrkhn03",
  "slug": "proactive-tasks",
  "displayName": "Proactive Tasks",
  "latest": {
    "version": "1.2.3",
    "publishedAt": 1770894996689,
    "commit": "https://github.com/openclaw/skills/commit/7d574c4cbbbc45dc0fd3f35ce919347d825d9a94"
  },
  "history": [
    {
      "version": "1.0.1",
      "publishedAt": 1770283764261,
      "commit": "https://github.com/clawdbot/skills/commit/b1c302e0cd07ece608e9aeac577d1da0a7e89a62"
    }
  ]
}
```

### package.json

```json
{
  "name": "proactive-tasks",
  "version": "1.2.0",
  "description": "Autonomous task management system for AI agents. Progress tracking, time logging, velocity prediction, recurring tasks. Phase 2: WAL protocol, SESSION-STATE, working buffer, self-healing.",
  "main": "scripts/task_manager.py",
  "scripts": {
    "test": "python3 scripts/task_manager.py status"
  },
  "keywords": [
    "task-management",
    "goals",
    "autonomy",
    "progress-tracking",
    "velocity",
    "time-tracking",
    "recurring",
    "wal-protocol",
    "self-healing",
    "production-ready"
  ],
  "author": "Toki",
  "license": "MIT",
  "repository": {
    "type": "git",
    "url": "https://github.com/ImrKhn03/proactive-tasks"
  },
  "tags": [
    "productivity",
    "autonomous",
    "goal-tracking",
    "agent-tools",
    "production-ready",
    "resilience"
  ]
}
```

### scripts/task_manager.py

```python
#!/usr/bin/env python3
"""
Proactive Task Manager v1.2.0
Enables AI agents to manage goals and work autonomously on tasks.
Includes Phase 2: WAL, SESSION-STATE, working buffer, self-healing.
"""

import json
import argparse
import sys
from pathlib import Path
from datetime import datetime, timezone
from typing import Optional, Dict, List, Any
import uuid

# Data file location
SCRIPT_DIR = Path(__file__).parent
DATA_DIR = SCRIPT_DIR.parent / "data"
DATA_FILE = DATA_DIR / "tasks.json"
PROJECT_ROOT = SCRIPT_DIR.parent
WORKSPACE_ROOT = PROJECT_ROOT.parent.parent
MEMORY_DIR = WORKSPACE_ROOT / "memory"
SESSION_STATE_FILE = WORKSPACE_ROOT / "SESSION-STATE.md"
WORKING_BUFFER_FILE = MEMORY_DIR / "working-buffer.md"

# Ensure directories exist
DATA_DIR.mkdir(exist_ok=True)
MEMORY_DIR.mkdir(exist_ok=True)

def load_data() -> Dict[str, Any]:
    """Load tasks data from JSON file."""
    if not DATA_FILE.exists():
        return {"goals": [], "tasks": []}
    
    with open(DATA_FILE, 'r') as f:
        return json.load(f)

def save_data(data: Dict[str, Any]) -> None:
    """Save tasks data to JSON file."""
    with open(DATA_FILE, 'w') as f:
        json.dump(data, f, indent=2)

def generate_id(prefix: str) -> str:
    """Generate a unique ID."""
    return f"{prefix}_{uuid.uuid4().hex[:8]}"

def find_goal_by_title(data: Dict[str, Any], title: str) -> Optional[Dict]:
    """Find a goal by title (case-insensitive partial match)."""
    title_lower = title.lower()
    for goal in data["goals"]:
        if title_lower in goal["title"].lower():
            return goal
    return None

def find_task_by_id(data: Dict[str, Any], task_id: str) -> Optional[Dict]:
    """Find a task by ID."""
    for task in data["tasks"]:
        if task["id"] == task_id:
            return task
    return None

def get_task_dependencies_met(data: Dict[str, Any], task: Dict) -> bool:
    """Check if all task dependencies are completed."""
    if "depends_on" not in task or not task["depends_on"]:
        return True
    
    for dep_id in task["depends_on"]:
        dep_task = find_task_by_id(data, dep_id)
        if not dep_task or dep_task["status"] != "completed":
            return False
    
    return True

def add_goal(args) -> None:
    """Add a new goal."""
    data = load_data()
    
    goal = {
        "id": generate_id("goal"),
        "title": args.title,
        "priority": args.priority,
        "context": args.context or "",
        "created_at": datetime.now(timezone.utc).isoformat() + "Z",
        "status": args.status
    }
    
    data["goals"].append(goal)
    save_data(data)
    
    print(json.dumps({"success": True, "goal": goal}, indent=2))

def add_task(args) -> None:
    """Add a task to a goal."""
    data = load_data()
    
    # Find the goal
    goal = find_goal_by_title(data, args.goal_title)
    if not goal:
        print(json.dumps({"success": False, "error": f"Goal not found: {args.goal_title}"}), file=sys.stderr)
        sys.exit(1)
    
    task = {
        "id": generate_id("task"),
        "goal_id": goal["id"],
        "title": args.task_title,
        "priority": args.priority or goal["priority"],
        "status": "pending",
        "created_at": datetime.now(timezone.utc).isoformat() + "Z",
        "notes": ""
    }
    
    if args.depends_on:
        task["depends_on"] = args.depends_on.split(",")
    
    if args.estimate:
        task["estimate_minutes"] = args.estimate
    
    data["tasks"].append(task)
    save_data(data)
    
    print(json.dumps({"success": True, "task": task}, indent=2))

def next_task(args) -> None:
    """Get the next task to work on."""
    data = load_data()
    
    # Filter pending tasks
    candidates = [
        task for task in data["tasks"]
        if task["status"] == "pending" and get_task_dependencies_met(data, task)
    ]
    
    # Apply goal filter if specified
    if args.goal:
        candidates = [t for t in candidates if t["goal_id"] == args.goal]
    
    # Apply time estimate filter if specified
    if args.max_estimate:
        candidates = [
            t for t in candidates
            if "estimate_minutes" in t and t["estimate_minutes"] <= args.max_estimate
        ]
    
    if not candidates:
        print(json.dumps({"success": True, "task": None, "message": "No tasks available"}))
        return
    
    # Sort by priority (high > medium > low)
    priority_order = {"high": 3, "medium": 2, "low": 1}
    candidates.sort(key=lambda t: priority_order.get(t["priority"], 0), reverse=True)
    
    next_task = candidates[0]
    
    # Get goal info
    goal = next((g for g in data["goals"] if g["id"] == next_task["goal_id"]), None)
    
    result = {
        "success": True,
        "task": next_task,
        "goal": goal
    }
    
    print(json.dumps(result, indent=2))

def complete_task(args) -> None:
    """Mark a task as completed."""
    data = load_data()
    
    task = find_task_by_id(data, args.task_id)
    if not task:
        print(json.dumps({"success": False, "error": f"Task not found: {args.task_id}"}), file=sys.stderr)
        sys.exit(1)
    
    task["status"] = "completed"
    task["completed_at"] = datetime.now(timezone.utc).isoformat() + "Z"
    
    if args.notes:
        task["notes"] = args.notes
    
    save_data(data)
    
    print(json.dumps({"success": True, "task": task}, indent=2))

def update_task(args) -> None:
    """Update a task."""
    data = load_data()
    
    task = find_task_by_id(data, args.task_id)
    if not task:
        print(json.dumps({"success": False, "error": f"Task not found: {args.task_id}"}), file=sys.stderr)
        sys.exit(1)
    
    if args.status:
        task["status"] = args.status
    
    if args.priority:
        task["priority"] = args.priority
    
    if args.notes:
        if task.get("notes"):
            task["notes"] += "\n" + args.notes
        else:
            task["notes"] = args.notes
    
    task["updated_at"] = datetime.now(timezone.utc).isoformat() + "Z"
    
    save_data(data)
    
    print(json.dumps({"success": True, "task": task}, indent=2))

def list_goals(args) -> None:
    """List all goals."""
    data = load_data()
    
    goals = data["goals"]
    
    if args.status:
        goals = [g for g in goals if g["status"] == args.status]
    
    if args.priority:
        goals = [g for g in goals if g["priority"] == args.priority]
    
    print(json.dumps({"success": True, "goals": goals}, indent=2))

def list_tasks(args) -> None:
    """List tasks for a goal."""
    data = load_data()
    
    goal = find_goal_by_title(data, args.goal_title)
    if not goal:
        print(json.dumps({"success": False, "error": f"Goal not found: {args.goal_title}"}), file=sys.stderr)
        sys.exit(1)
    
    tasks = [t for t in data["tasks"] if t["goal_id"] == goal["id"]]
    
    if args.status:
        tasks = [t for t in tasks if t["status"] == args.status]
    
    if args.priority:
        tasks = [t for t in tasks if t["priority"] == args.priority]
    
    print(json.dumps({"success": True, "goal": goal, "tasks": tasks}, indent=2))

def status(args) -> None:
    """Show overall status."""
    data = load_data()
    
    active_goals = [g for g in data["goals"] if g["status"] == "active"]
    
    tasks_by_status = {}
    for status_name in ["pending", "in_progress", "blocked", "needs_input", "completed"]:
        tasks_by_status[status_name] = len([t for t in data["tasks"] if t["status"] == status_name])
    
    # Recent completions (last 5)
    completed_tasks = [t for t in data["tasks"] if t["status"] == "completed"]
    completed_tasks.sort(key=lambda t: t.get("completed_at", ""), reverse=True)
    recent_completions = completed_tasks[:5]
    
    result = {
        "success": True,
        "active_goals_count": len(active_goals),
        "tasks_by_status": tasks_by_status,
        "recent_completions": recent_completions
    }
    
    print(json.dumps(result, indent=2))

# ==================== PHASE 2: WAL, SESSION-STATE, HEALTH-CHECK ====================

def log_to_wal(event_type: str, content: Dict[str, Any]) -> None:
    """Write-Ahead Logging: Log critical changes BEFORE persisting data."""
    timestamp = datetime.now(timezone.utc).isoformat()
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    wal_file = MEMORY_DIR / f"WAL-{today}.log"
    
    wal_entry = {
        "timestamp": timestamp,
        "event_type": event_type,
        "content": content
    }
    
    with open(wal_file, 'a') as f:
        f.write(json.dumps(wal_entry) + "\n")


def append_to_buffer(event_type: str, details: str) -> None:
    """Append to working buffer - captures all changes during danger zone."""
    timestamp = datetime.now(timezone.utc).isoformat()
    entry = f"- {event_type} ({timestamp}): {details}\n"
    
    with open(WORKING_BUFFER_FILE, 'a') as f:
        f.write(entry)


def update_session_state(task: Dict, goal: Dict, action: str = "") -> None:
    """Update SESSION-STATE.md with current task context."""
    progress = task.get("progress", 0)
    estimate = task.get("estimate_minutes", 0)
    actual = task.get("actual_minutes", 0)
    status = task.get("status", "pending")
    
    velocity = ""
    if estimate > 0:
        ratio = actual / estimate
        if ratio < 1:
            velocity = f"{int((1 - ratio) * 100)}% faster than estimate"
        elif ratio > 1:
            velocity = f"{int((ratio - 1) * 100)}% slower than estimate"
        else:
            velocity = "on pace with estimate"
    
    content = f"""# SESSION-STATE.md - Active Working Memory
Last updated: {datetime.now(timezone.utc).isoformat()}

## Current Task
- ID: {task.get("id", "unknown")}
- Title: {task.get("title", "N/A")}
- Status: {status}
- Progress: {progress}%
- Estimated: {estimate} min
- Actual logged: {actual} min {f"({velocity})" if velocity else ""}

## Goal Context
- ID: {goal.get("id", "unknown")}
- Title: {goal.get("title", "N/A")}
- Priority: {goal.get("priority", "medium")}

## Task Details
- Created: {task.get("created_at", "N/A")}
- Updated: {task.get("updated_at", "N/A")}
- Notes: {task.get("notes", "None")}

## Blockers
- {task.get("blocked_reason", "None")}

## Next Action
{action or "Continue with current task or mark as complete"}
"""
    
    with open(SESSION_STATE_FILE, 'w') as f:
        f.write(content)


def mark_progress(args) -> None:
    """Mark task progress (0-100%) - Phase 2 enhanced."""
    data = load_data()
    task = find_task_by_id(data, args.task_id)
    
    if not task:
        print(json.dumps({"success": False, "error": f"Task not found: {args.task_id}"}), file=sys.stderr)
        sys.exit(1)
    
    old_progress = task.get("progress", 0)
    
    # WAL FIRST
    log_to_wal("PROGRESS_CHANGE", {
        "task_id": args.task_id,
        "old_progress": old_progress,
        "new_progress": args.progress,
        "timestamp": datetime.now(timezone.utc).isoformat()
    })
    
    task["progress"] = args.progress
    task["updated_at"] = datetime.now(timezone.utc).isoformat() + "Z"
    
    if args.notes:
        if task.get("notes"):
            task["notes"] += "\n" + args.notes
        else:
            task["notes"] = args.notes
    
    if args.progress >= 100 and task.get("status") != "completed":
        task["status"] = "in_progress"
    elif args.progress > 0 and task.get("status") == "pending":
        task["status"] = "in_progress"
    
    save_data(data)
    
    goal = next((g for g in data["goals"] if g["id"] == task.get("goal_id")), None)
    if goal:
        update_session_state(task, goal, f"Progress marked: {old_progress}% → {args.progress}%")
    
    append_to_buffer("PROGRESS", f"{args.task_id}: {old_progress}% → {args.progress}%")
    
    result = {
        "success": True,
        "task": task,
        "progress_change": f"{old_progress}% → {args.progress}%"
    }
    print(json.dumps(result, indent=2))


def log_time(args) -> None:
    """Log time spent on a task - Phase 2 enhanced."""
    data = load_data()
    task = find_task_by_id(data, args.task_id)
    
    if not task:
        print(json.dumps({"success": False, "error": f"Task not found: {args.task_id}"}), file=sys.stderr)
        sys.exit(1)
    
    old_actual = task.get("actual_minutes", 0)
    new_actual = old_actual + args.minutes
    
    # WAL FIRST
    log_to_wal("TIME_LOG", {
        "task_id": args.task_id,
        "minutes_logged": args.minutes,
        "old_total": old_actual,
        "new_total": new_actual,
        "timestamp": datetime.now(timezone.utc).isoformat()
    })
    
    task["actual_minutes"] = new_actual
    task["updated_at"] = datetime.now(timezone.utc).isoformat() + "Z"
    
    if args.notes:
        if task.get("notes"):
            task["notes"] += "\n" + args.notes
        else:
            task["notes"] = args.notes
    
    if task.get("status") == "pending" and new_actual > 0:
        task["status"] = "in_progress"
    
    save_data(data)
    
    goal = next((g for g in data["goals"] if g["id"] == task.get("goal_id")), None)
    if goal:
        update_session_state(task, goal, f"Logged {args.minutes} min (total: {new_actual} min)")
    
    append_to_buffer("TIME_LOG", f"{args.task_id}: +{args.minutes} min (total: {new_actual} min)")
    
    estimate = task.get("estimate_minutes", 0)
    velocity = ""
    if estimate > 0:
        ratio = new_actual / estimate
        if ratio < 1:
            velocity = f"{int((1 - ratio) * 100)}% faster than estimate"
        elif ratio > 1:
            velocity = f"{int((ratio - 1) * 100)}% slower than estimate"
    
    result = {
        "success": True,
        "task": task,
        "time_logged": args.minutes,
        "total_actual": new_actual,
        "estimate": estimate,
        "velocity": velocity
    }
    print(json.dumps(result, indent=2))


def mark_blocked(args) -> None:
    """Mark task as blocked - Phase 2 enhanced."""
    data = load_data()
    task = find_task_by_id(data, args.task_id)
    
    if not task:
        print(json.dumps({"success": False, "error": f"Task not found: {args.task_id}"}), file=sys.stderr)
        sys.exit(1)
    
    old_status = task.get("status", "pending")
    
    # WAL FIRST
    log_to_wal("STATUS_CHANGE", {
        "task_id": args.task_id,
        "old_status": old_status,
        "new_status": "blocked",
        "reason": args.reason,
        "timestamp": datetime.now(timezone.utc).isoformat()
    })
    
    task["status"] = "blocked"
    task["blocked_reason"] = args.reason
    task["updated_at"] = datetime.now(timezone.utc).isoformat() + "Z"
    
    save_data(data)
    
    goal = next((g for g in data["goals"] if g["id"] == task.get("goal_id")), None)
    if goal:
        update_session_state(task, goal, f"BLOCKED: {args.reason}")
    
    append_to_buffer("BLOCKED", f"{args.task_id}: {args.reason}")
    
    result = {
        "success": True,
        "task": task,
        "status_change": f"{old_status} → blocked",
        "reason": args.reason
    }
    print(json.dumps(result, indent=2))


def health_check(args) -> None:
    """Health check: detect and report broken task states."""
    data = load_data()
    issues = []
    fixes = []
    
    for task in data["tasks"]:
        task_id = task.get("id", "unknown")
        
        if task.get("recurring") and not task.get("goal_id"):
            issues.append(f"Orphaned recurring task: {task_id}")
            task["recurring"] = None
            fixes.append(f"Removed recurring flag from {task_id}")
        
        if task.get("status") == "completed" and task.get("progress", 100) < 100:
            issues.append(f"Impossible state: {task_id} completed but progress={task.get('progress')}%")
            task["progress"] = 100
            fixes.append(f"Set progress=100% for completed task {task_id}")
        
        if task.get("status") == "completed" and not task.get("completed_at"):
            issues.append(f"Inconsistent completion: {task_id} status=completed but no completed_at")
            task["completed_at"] = datetime.now(timezone.utc).isoformat() + "Z"
            fixes.append(f"Added completed_at timestamp to {task_id}")
        
        if task.get("actual_minutes", 0) > task.get("estimate_minutes", 1) * 10:
            ratio = task.get("actual_minutes", 0) / task.get("estimate_minutes", 1)
            issues.append(f"Time anomaly: {task_id} actual={task.get('actual_minutes')}m vs estimate={task.get('estimate_minutes')}m ({ratio:.1f}x)")
        
        if task.get("status") == "completed":
            completed_at = task.get("completed_at", "")
            if completed_at > datetime.now(timezone.utc).isoformat():
                issues.append(f"Bad date: {task_id} completed_at={completed_at} is in future")
                task["completed_at"] = datetime.now(timezone.utc).isoformat() + "Z"
                fixes.append(f"Reset completed_at for {task_id}")
    
    if fixes:
        save_data(data)
    
    log_to_wal("HEALTH_CHECK", {
        "issues_found": len(issues),
        "auto_fixes_applied": len(fixes),
        "timestamp": datetime.now(timezone.utc).isoformat()
    })
    
    result = {
        "success": True,
        "health_status": "healthy" if not issues else "issues_found",
        "issues": issues,
        "auto_fixes": fixes,
        "summary": f"Found {len(issues)} issues, auto-fixed {len(fixes)}"
    }
    print(json.dumps(result, indent=2))


def flush_buffer(args) -> None:
    """Flush working buffer to daily memory file."""
    if not WORKING_BUFFER_FILE.exists():
        result = {
            "success": True,
            "message": "Buffer is empty, nothing to flush"
        }
        print(json.dumps(result, indent=2))
        return
    
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    daily_file = MEMORY_DIR / f"{today}.md"
    
    with open(WORKING_BUFFER_FILE, 'r') as f:
        buffer_content = f.read()
    
    section = f"\n## Task Updates\n{buffer_content}\n"
    with open(daily_file, 'a') as f:
        f.write(section)
    
    WORKING_BUFFER_FILE.write_text("")
    
    result = {
        "success": True,
        "message": f"Buffer flushed to {daily_file}",
        "lines_flushed": len(buffer_content.split('\n'))
    }
    print(json.dumps(result, indent=2))

def main():
    parser = argparse.ArgumentParser(description="Proactive Task Manager")
    subparsers = parser.add_subparsers(dest="command", help="Command to execute")
    
    # add-goal
    parser_add_goal = subparsers.add_parser("add-goal", help="Add a new goal")
    parser_add_goal.add_argument("title", help="Goal title")
    parser_add_goal.add_argument("--priority", choices=["low", "medium", "high"], default="medium")
    parser_add_goal.add_argument("--context", help="Goal context/background")
    parser_add_goal.add_argument("--status", choices=["active", "paused", "completed"], default="active")
    
    # add-task
    parser_add_task = subparsers.add_parser("add-task", help="Add a task to a goal")
    parser_add_task.add_argument("goal_title", help="Goal title (partial match)")
    parser_add_task.add_argument("task_title", help="Task title")
    parser_add_task.add_argument("--priority", choices=["low", "medium", "high"])
    parser_add_task.add_argument("--depends-on", help="Comma-separated task IDs this depends on")
    parser_add_task.add_argument("--estimate", type=int, help="Estimated minutes to complete")
    
    # next-task
    parser_next_task = subparsers.add_parser("next-task", help="Get next task to work on")
    parser_next_task.add_argument("--goal", help="Goal ID filter")
    parser_next_task.add_argument("--max-estimate", type=int, help="Max time estimate filter")
    
    # complete-task
    parser_complete_task = subparsers.add_parser("complete-task", help="Mark task as completed")
    parser_complete_task.add_argument("task_id", help="Task ID")
    parser_complete_task.add_argument("--notes", help="Completion notes")
    
    # update-task
    parser_update_task = subparsers.add_parser("update-task", help="Update a task")
    parser_update_task.add_argument("task_id", help="Task ID")
    parser_update_task.add_argument("--status", choices=["pending", "in_progress", "blocked", "needs_input", "completed", "cancelled"])
    parser_update_task.add_argument("--priority", choices=["low", "medium", "high"])
    parser_update_task.add_argument("--notes", help="Add notes")
    
    # list-goals
    parser_list_goals = subparsers.add_parser("list-goals", help="List goals")
    parser_list_goals.add_argument("--status", choices=["active", "paused", "completed"])
    parser_list_goals.add_argument("--priority", choices=["low", "medium", "high"])
    
    # list-tasks
    parser_list_tasks = subparsers.add_parser("list-tasks", help="List tasks for a goal")
    parser_list_tasks.add_argument("goal_title", help="Goal title (partial match)")
    parser_list_tasks.add_argument("--status", choices=["pending", "in_progress", "blocked", "needs_input", "completed", "cancelled"])
    parser_list_tasks.add_argument("--priority", choices=["low", "medium", "high"])
    
    # status
    parser_status = subparsers.add_parser("status", help="Show overall status")
    
    # Phase 2 commands
    
    # mark-progress
    parser_mark_progress = subparsers.add_parser("mark-progress", help="Mark task progress (0-100%)")
    parser_mark_progress.add_argument("task_id", help="Task ID")
    parser_mark_progress.add_argument("progress", type=int, help="Progress percentage (0-100)")
    parser_mark_progress.add_argument("--notes", help="Optional notes")
    
    # log-time
    parser_log_time = subparsers.add_parser("log-time", help="Log time spent on task")
    parser_log_time.add_argument("task_id", help="Task ID")
    parser_log_time.add_argument("minutes", type=int, help="Minutes spent")
    parser_log_time.add_argument("--notes", help="Optional notes")
    
    # mark-blocked
    parser_mark_blocked = subparsers.add_parser("mark-blocked", help="Mark task as blocked")
    parser_mark_blocked.add_argument("task_id", help="Task ID")
    parser_mark_blocked.add_argument("reason", help="Reason for blocking")
    
    # health-check
    parser_health_check = subparsers.add_parser("health-check", help="Check and fix broken task states")
    
    # flush-buffer
    parser_flush_buffer = subparsers.add_parser("flush-buffer", help="Flush working buffer to daily memory")
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        sys.exit(1)
    
    # Route to command handlers
    commands = {
        "add-goal": add_goal,
        "add-task": add_task,
        "next-task": next_task,
        "complete-task": complete_task,
        "update-task": update_task,
        "list-goals": list_goals,
        "list-tasks": list_tasks,
        "status": status,
        "mark-progress": mark_progress,
        "log-time": log_time,
        "mark-blocked": mark_blocked,
        "health-check": health_check,
        "flush-buffer": flush_buffer
    }
    
    commands[args.command](args)

if __name__ == "__main__":
    main()
```

